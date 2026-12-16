# -*- coding: utf-8 -*-
"""RIG_A000020 디네이블 리깅 검수 — 읽기 전용 검수 스크립트.

레시피 문서: ../recipes/RIG_A000020__DnableRigAudit.md

언리얼 에디터 안의 MCP 서버(http://127.0.0.1:8000/mcp)에 붙어 세트의 스켈레탈 메시와 애님 블루프린트를 읽는다.
에셋을 고치거나 저장하지 않는다. 파이썬 표준 라이브러리만 쓴다.

사용:
    python RIG_A000020_audit.py <세트> <아바타> [<아바타> ...] [--version v001] [--json]
    python RIG_A000020_audit.py Set010 CHN DHA LUN SIN TBM

종료 코드: 0 = 보고할 것 없음, 1 = 보고할 것 있음, 2 = 검수하지 못함 (서버에 닿지 않음 등)
"""
import argparse
import json
import re
import sys
import urllib.error
import urllib.request

MCP_URL = "http://127.0.0.1:8000/mcp"
CHARACTER_ROOT = "/Game/MANU/Character"

OBJECT_TOOLS = "editor_toolset.toolsets.object.ObjectTools"
BLUEPRINT_TOOLS = "editor_toolset.toolsets.blueprint.BlueprintTools"
ASSET_TOOLS = "editor_toolset.toolsets.asset.AssetTools"

TYPE_OUTPUT_POSE = "Misc.|OutputPose"
TYPE_COPY_POSE = "Animation|Misc.|CopyPoseFromMesh"
# 포즈 핀의 type_id 는 "Pose Link Structure" 또는 "Component Space Pose Link Structure" 다
POSE_PIN_SUFFIX = "Pose Link Structure"


class McpClient:
    """MCP(Streamable HTTP) 에 JSON-RPC 로 붙는 최소 클라이언트."""

    def __init__(self, url):
        self.url = url
        self.session_id = None
        self.request_id = 0

    def _post(self, method, params=None, notification=False):
        body = {"jsonrpc": "2.0", "method": method}
        if params is not None:
            body["params"] = params
        if not notification:
            self.request_id += 1
            body["id"] = self.request_id
        headers = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream"}
        if self.session_id:
            headers["Mcp-Session-Id"] = self.session_id
        request = urllib.request.Request(self.url, data=json.dumps(body).encode("utf-8"), headers=headers)
        with urllib.request.urlopen(request, timeout=300) as response:
            self.session_id = response.headers.get("Mcp-Session-Id") or self.session_id
            text = response.read().decode("utf-8")
        if notification or not text.strip():
            return None
        if text.lstrip().startswith(("event:", "data:")):
            text = [line[5:] for line in text.splitlines() if line.startswith("data:")][-1]
        return json.loads(text)

    def start(self):
        self._post("initialize", {
            "protocolVersion": "2025-03-26",
            "capabilities": {},
            "clientInfo": {"name": "jun-recipe-audit", "version": "1.0"},
        })
        try:
            self._post("notifications/initialized", notification=True)
        except urllib.error.HTTPError:
            pass

    def call(self, toolset_name, tool_name, arguments):
        """툴을 부르고 returnValue 를 돌려준다. 실패하면 RuntimeError."""
        result = self._post("tools/call", {
            "name": "call_tool",
            "arguments": {"toolset_name": toolset_name, "tool_name": tool_name, "arguments": arguments},
        })
        if "error" in result:
            raise RuntimeError(json.dumps(result["error"], ensure_ascii=False))
        text = "\n".join(content.get("text", "") for content in result["result"].get("content", []))
        if result["result"].get("isError"):
            raise RuntimeError(text)
        return json.loads(text).get("returnValue")


def object_name(path):
    """'/Game/A/B.B:Graph.Node' -> 'Node', '/Game/A/B' -> 'B'."""
    return re.split(r"[/.:]", path.rstrip("/"))[-1]


def normalize_set(text):
    digits = re.sub(r"\D", "", text)
    if not digits:
        raise ValueError("set number not found in '%s'" % text)
    return "Set%03d" % int(digits)


def find_version_folder(client, rig_folder, wanted_version):
    """Rig 아래에서 V/v + 숫자 세 자리 폴더만 버전으로 본다. wanted_version 이 없으면 가장 높은 것."""
    folders = client.call(ASSET_TOOLS, "list_folders", {"root_path": rig_folder, "recursive": False}) or []
    versions = {}
    for folder in folders:
        name = object_name(folder)
        if re.fullmatch(r"[Vv]\d{3}", name):
            versions[int(name[1:])] = folder.rstrip("/")
    if not versions:
        return None
    if wanted_version is None:
        return versions[max(versions)]
    return versions.get(int(re.sub(r"\D", "", wanted_version)))


def audit_anim_graph(client, graph_path):
    """메인 AnimGraph 를 Output Pose 에서 거꾸로 따라가 맨 앞 노드를 판정한다.

    돌려주는 값: (정상 여부, 설명, 맨 앞 노드 이름 목록)
    """
    nodes = client.call(BLUEPRINT_TOOLS, "find_nodes", {"graph": {"refPath": graph_path}, "title": ""}) or []
    infos = {info["node"]["refPath"]: info
             for info in client.call(BLUEPRINT_TOOLS, "get_node_infos", {"nodes": nodes})}
    roots = [path for path, info in infos.items() if info["type_id"] == TYPE_OUTPUT_POSE]
    if not roots:
        return False, "Output Pose node not found", []

    start_nodes, visited, pending = [], set(), list(roots)
    while pending:
        path = pending.pop()
        if path in visited:
            continue
        visited.add(path)
        sources = [connected["node"]["refPath"]
                   for pin in infos[path]["input_pins"] if pin["type_id"].endswith(POSE_PIN_SUFFIX)
                   for connected in pin["connected_pins"]]
        if sources:
            pending.extend(sources)
        else:
            start_nodes.append(path)

    start_names = [object_name(path) for path in start_nodes]
    if set(start_nodes) == set(roots):
        return False, "nothing is connected to Output Pose", start_names

    wrong = [path for path in start_nodes if infos[path]["type_id"] != TYPE_COPY_POSE]
    if wrong:
        description = ", ".join("%s (%s)" % (object_name(path), infos[path]["type_id"]) for path in wrong)
        return False, "start node is not Copy Pose From Mesh: " + description, start_names

    for path in start_nodes:
        properties = json.loads(client.call(OBJECT_TOOLS, "get_properties",
                                            {"instance": {"refPath": path}, "properties": ["node"]}))
        if not properties["node"].get("bUseAttachedParent"):
            return False, "Copy Pose From Mesh has Use Attached Parent unchecked", start_names
    return True, "Copy Pose From Mesh, Use Attached Parent checked", start_names


def audit_set(client, avatar, set_name, wanted_version):
    """세트 하나를 검수한다. 돌려주는 값은 JSON 으로 내보낼 수 있는 dict."""
    rig_folder = "%s/%s/%s/Rig" % (CHARACTER_ROOT, avatar, set_name)
    result = {"avatar": avatar, "set": set_name, "folder": None, "error": None, "meshes": []}
    if not client.call(ASSET_TOOLS, "exists", {"path": rig_folder}) and \
            not client.call(ASSET_TOOLS, "list_folders", {"root_path": rig_folder, "recursive": False}):
        result["error"] = "folder not found or no version folder: " + rig_folder
        return result
    folder = find_version_folder(client, rig_folder, wanted_version)
    if folder is None:
        result["error"] = "version folder not found under " + rig_folder
        return result
    result["folder"] = folder

    # 하위 폴더는 보지 않는다 (recursive=False)
    assets = client.call(ASSET_TOOLS, "find_assets", {"folder_path": folder, "name": "", "recursive": False}) or []
    names = sorted({object_name(str(asset)) for asset in assets})

    for mesh_name in [name for name in names if name.startswith("SK_")]:
        mesh_path = "%s/%s.%s" % (folder, mesh_name, mesh_name)
        entry = {"mesh": mesh_name, "post_process": None, "post_process_ok": True,
                 "anim_blueprint": None, "anim_blueprint_ok": None, "anim_blueprint_note": "", "start_nodes": []}

        properties = json.loads(client.call(OBJECT_TOOLS, "get_properties",
                                            {"instance": {"refPath": mesh_path},
                                             "properties": ["postProcessAnimBlueprint"]}))
        post_process = properties["postProcessAnimBlueprint"]
        if post_process not in (None, "None", ""):
            entry["post_process"] = post_process["refPath"] if isinstance(post_process, dict) else str(post_process)
            entry["post_process_ok"] = False

        blueprint_name = "ABP_" + mesh_name[len("SK_"):]
        if blueprint_name in names:
            entry["anim_blueprint"] = blueprint_name
            graph_path = "%s/%s.%s:AnimGraph" % (folder, blueprint_name, blueprint_name)
            entry["anim_blueprint_ok"], entry["anim_blueprint_note"], entry["start_nodes"] = \
                audit_anim_graph(client, graph_path)
        else:
            entry["anim_blueprint_note"] = "no anim blueprint (skipped)"
        result["meshes"].append(entry)
    return result


def print_report(results):
    report_count = 0
    for result in results:
        print("== %s %s : %s" % (result["avatar"], result["set"], result["folder"] or "-"))
        if result["error"]:
            print("  [STOP]   " + result["error"])
            continue
        if not result["meshes"]:
            print("  [STOP]   no SK_ asset directly under the folder")
        for entry in result["meshes"]:
            print("  " + entry["mesh"])
            if entry["post_process_ok"]:
                print("    [OK]     post process anim blueprint: none")
            else:
                report_count += 1
                print("    [REPORT] post process anim blueprint is set: " + entry["post_process"])
            if entry["anim_blueprint"] is None:
                print("    [SKIP]   " + entry["anim_blueprint_note"])
            elif entry["anim_blueprint_ok"]:
                print("    [OK]     %s: %s" % (entry["anim_blueprint"], entry["anim_blueprint_note"]))
            else:
                report_count += 1
                print("    [REPORT] %s: %s" % (entry["anim_blueprint"], entry["anim_blueprint_note"]))
    print("-- reports: %d" % report_count)
    return report_count


def main():
    parser = argparse.ArgumentParser(description="RIG_A000020 Dnable rig audit (read-only)")
    parser.add_argument("set", help="set number, e.g. Set010 / 010 / 10")
    parser.add_argument("avatars", nargs="+", help="avatar folder names, e.g. CHN DHA")
    parser.add_argument("--version", default=None, help="rig version, e.g. v001 (default: highest)")
    parser.add_argument("--json", action="store_true", help="print the result as JSON")
    arguments = parser.parse_args()

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    client = McpClient(MCP_URL)
    try:
        client.start()
    except (urllib.error.URLError, OSError) as error:
        print("Cannot reach the Unreal MCP server at %s (%s). Nothing was audited." % (MCP_URL, error))
        return 2

    set_name = normalize_set(arguments.set)
    results = [audit_set(client, avatar, set_name, arguments.version) for avatar in arguments.avatars]

    if arguments.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
        report_count = sum((not entry["post_process_ok"]) + (entry["anim_blueprint_ok"] is False)
                           for result in results for entry in result["meshes"])
    else:
        report_count = print_report(results)
    if any(result["error"] for result in results):
        return 2
    return 1 if report_count else 0


if __name__ == "__main__":
    sys.exit(main())
