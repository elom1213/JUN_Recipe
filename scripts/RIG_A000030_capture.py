"""RIG_A000030 — 디네이블 리깅 캡쳐.

세트의 아바타마다 리그 마야 씬의 최신 버전을 창 없는 마야(mayapy)로 열어,
보이는 메시 전체와 Root_Body 아래의 본(빨강)만 보이는 정면 이미지를 한 장씩 만든다.
씬은 저장하지 않는다. 규칙의 정본은 recipes/RIG_A000030__DnableRigCapture.md 다.

    python RIG_A000030_capture.py <세트> <아바타> [<아바타> ...]
        [--revision 패턴] [--version 1030] [--output 폴더] [--dry-run] [--json]

이 파일은 두 가지로 실행된다.
- 지휘 (보통의 python 또는 mayapy): 대상 씬을 정하고, 씬마다 mayapy 를 하나씩 띄운다.
  씬 하나가 마야를 죽여도 나머지는 계속된다.
- 작업 (--worker, mayapy 전용): 씬 하나를 열어 이미지 한 장을 만든다.

종료 코드: 0 전부 만들었고 이상 없음 · 1 멈춘 것이나 이상이 있음 · 2 실행하지 못함
"""
import argparse
import glob
import json
import os
import re
import subprocess
import sys
import tempfile

ART_ROOT = r"D:\D__02.Art"
CHARACTER_ROOT = os.path.join(ART_ROOT, "D__Asset", "D__Character")
DEFAULT_OUTPUT_ROOT = os.path.join(ART_ROOT, "D__Document", "JP__RigBoneCapture")
DEFAULT_REVISION_PATTERN = "*0010_Defualt"
SCENE_EXTENSIONS = (".mb", ".ma")
SCENE_VERSION_PATTERN = re.compile(r"_(\d{4})$")

ROOT_GROUP_NAME = "Root_Body"
IMAGE_WIDTH = 540
IMAGE_HEIGHT = 960
MARGIN_RATIO = 0.05
CAPTURE_FRAME = 0
JOINT_SCALE_REFERENCE_HEIGHT = 510.0  # 조인트 표시 배율 = 키 ÷ 510 (처음의 키 ÷ 170 에서 3배 줄임, 2026-12-30)
JOINT_COLOR = (1.0, 0.0, 0.0)
VIEW_NAME = "Un-tone-mapped"
# 하드웨어 렌더의 오브젝트 종류 필터에서 켜 둘 것. 조인트는 "UI" 도 켜야 그려진다 (2026-12-30 관찰)
RENDER_FILTER_KEEP = ("Polygons", "Joints", "UI")


# ----------------------------------------------------------------------------
# 지휘 — 대상 정하기 (마야 없이 돈다)
# ----------------------------------------------------------------------------

def resolve_target(avatar, set_number, revision_pattern, requested_version):
    """아바타 하나의 대상 씬을 정한다. 정하지 못하면 stop 에 이유를 담는다."""
    target = {"avatar": avatar, "set": set_number, "scene": None, "version": None, "revision": None, "stop": None}
    set_folder = os.path.join(CHARACTER_ROOT, "D__{}_Set_{}".format(avatar, set_number))
    rig_folder = os.path.join(set_folder, "JP__Rig")
    if not os.path.isdir(rig_folder):
        target["stop"] = "Rig folder not found: {}".format(rig_folder)
        return target

    revision_folders = [path for path in glob.glob(os.path.join(rig_folder, revision_pattern)) if os.path.isdir(path)]
    if len(revision_folders) != 1:
        target["stop"] = "Revision folder '{}' matched {} folders in {}".format(
            revision_pattern, len(revision_folders), rig_folder)
        return target
    revision_folder = revision_folders[0]
    target["revision"] = os.path.basename(revision_folder)

    scenes_by_version = {}
    for file_name in os.listdir(revision_folder):
        stem, extension = os.path.splitext(file_name)
        full_path = os.path.join(revision_folder, file_name)
        if extension.lower() not in SCENE_EXTENSIONS or not os.path.isfile(full_path):
            continue
        match = SCENE_VERSION_PATTERN.search(stem)
        if match:
            scenes_by_version.setdefault(match.group(1), []).append(full_path)
    if not scenes_by_version:
        target["stop"] = "No scene file ending with a 4-digit version in {}".format(revision_folder)
        return target

    version = requested_version or max(scenes_by_version, key=int)
    if version not in scenes_by_version:
        target["stop"] = "Scene version {} not found in {}".format(version, revision_folder)
        return target
    if len(scenes_by_version[version]) != 1:
        target["stop"] = "Scene version {} has {} files in {}".format(
            version, len(scenes_by_version[version]), revision_folder)
        return target
    target["scene"] = scenes_by_version[version][0]
    target["version"] = version
    return target


def find_mayapy(explicit_path):
    """mayapy.exe 를 찾는다. 여러 버전이 있으면 이름이 가장 큰 것을 쓴다."""
    if explicit_path:
        return explicit_path if os.path.isfile(explicit_path) else None
    if os.path.basename(sys.executable).lower().startswith("mayapy"):
        return sys.executable
    candidates = sorted(glob.glob(r"C:\Program Files\Autodesk\Maya*\bin\mayapy.exe"))
    return candidates[-1] if candidates else None


def run_director(arguments):
    set_number = re.sub(r"\D", "", arguments.set).zfill(3)
    revision_given = arguments.revision is not None
    revision_pattern = arguments.revision or DEFAULT_REVISION_PATTERN
    targets = [resolve_target(avatar.upper(), set_number, revision_pattern, arguments.version)
               for avatar in arguments.avatars]

    if arguments.dry_run:
        for target in targets:
            if target["stop"]:
                print("[STOP] {}  {}".format(target["avatar"], target["stop"]))
            else:
                print("[TARGET] {}  {}".format(target["avatar"], target["scene"]))
        return 0

    mayapy_path = find_mayapy(arguments.mayapy)
    if not mayapy_path:
        print("[STOP] mayapy.exe not found. Pass --mayapy <path>.")
        return 2

    results = []
    for target in targets:
        result = {"avatar": target["avatar"], "scene": target["scene"], "version": target["version"],
                  "revision": target["revision"], "status": "stop", "reason": target["stop"],
                  "image": None, "warnings": [], "counts": {}}
        if target["stop"]:
            results.append(result)
            print("[STOP] {}  {}".format(target["avatar"], target["stop"]), flush=True)
            continue

        if arguments.output:
            output_folder = arguments.output
        else:
            output_folder = os.path.join(DEFAULT_OUTPUT_ROOT, "Set_{}".format(set_number))
            if revision_given:
                output_folder = os.path.join(output_folder, target["revision"])
        image_stem = "{}_Set{}_{}".format(target["avatar"], set_number, target["version"])

        with tempfile.TemporaryDirectory(prefix="RIG_A000030_") as work_folder:
            job_path = os.path.join(work_folder, "job.json")
            result_path = os.path.join(work_folder, "result.json")
            with open(job_path, "w", encoding="utf-8") as job_file:
                json.dump({"scene": target["scene"], "output_folder": output_folder, "image_stem": image_stem,
                           "work_folder": work_folder, "result_path": result_path}, job_file)
            print("[OPEN] {}  {}".format(target["avatar"], target["scene"]), flush=True)
            log_path = os.path.join(work_folder, "maya.log")
            with open(log_path, "w", encoding="utf-8", errors="replace") as log_file:
                completed = subprocess.run([mayapy_path, os.path.abspath(__file__), "--worker", job_path],
                                           stdout=log_file, stderr=subprocess.STDOUT)
            if os.path.isfile(result_path):
                with open(result_path, encoding="utf-8") as result_file:
                    result.update(json.load(result_file))
            else:
                with open(log_path, encoding="utf-8", errors="replace") as log_file:
                    log_tail = [line.strip() for line in log_file.read().splitlines() if line.strip()][-5:]
                result["reason"] = "Maya ended without a result (exit code {}). Last log lines: {}".format(
                    completed.returncode, " | ".join(log_tail))

        if result["status"] == "ok":
            print("[IMAGE] {}  {}".format(result["avatar"], result["image"]), flush=True)
        else:
            print("[STOP] {}  {}".format(result["avatar"], result["reason"]), flush=True)
        for warning in result["warnings"]:
            print("[WARNING] {}  {}".format(result["avatar"], warning), flush=True)
        results.append(result)

    if arguments.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    has_problem = any(result["status"] != "ok" or result["warnings"] for result in results)
    return 1 if has_problem else 0


# ----------------------------------------------------------------------------
# 작업 — 씬 하나를 찍는다 (mayapy 안에서 돈다)
# ----------------------------------------------------------------------------

def is_node_visible(cmds, node_path):
    """노드가 자기와 부모의 visibility · 숨김 레이어(오버라이드) 로 숨겨져 있지 않은지."""
    current = node_path
    while current:
        if not cmds.getAttr(current + ".visibility"):
            return False
        if cmds.attributeQuery("lodVisibility", node=current, exists=True) and not cmds.getAttr(current + ".lodVisibility"):
            return False
        if cmds.getAttr(current + ".overrideEnabled") and not cmds.getAttr(current + ".overrideVisibility"):
            return False
        parents = cmds.listRelatives(current, parent=True, fullPath=True)
        current = parents[0] if parents else None
    return True


def force_set_attribute(cmds, node_path, attribute_name, *values, **keywords):
    """잠금 · 연결(디스플레이 레이어 등)을 풀고 값을 넣는다. 씬은 저장하지 않으므로 표시만 바뀐다."""
    plug = node_path + "." + attribute_name
    try:
        cmds.setAttr(plug, *values, **keywords)
        return True
    except RuntimeError:
        pass
    try:
        for candidate in (plug, node_path + ".drawOverride"):
            cmds.setAttr(candidate, lock=False)
            sources = cmds.listConnections(candidate, source=True, destination=False, plugs=True) or []
            for source in sources:
                cmds.disconnectAttr(source, candidate)
        cmds.setAttr(plug, *values, **keywords)
        return True
    except RuntimeError:
        return False


def flatten_alpha(image_path):
    """렌더 결과의 투명한 배경을 검정으로 굳힌다 (알파를 전부 불투명으로)."""
    import ctypes
    from maya.api import OpenMaya

    image = OpenMaya.MImage()
    image.readFromFile(image_path)
    width, height = image.getSize()
    byte_count = width * height * 4
    pixels = (ctypes.c_ubyte * byte_count).from_address(int(image.pixels()))
    pixels[3::4] = [255] * (width * height)
    image.writeToFile(image_path, "png")


def choose_image_path(output_folder, image_stem):
    """같은 이름이 있으면 덮어쓰지 않고 _002, _003 … 을 붙인다."""
    candidate = os.path.join(output_folder, image_stem + ".png")
    number = 2
    while os.path.exists(candidate):
        candidate = os.path.join(output_folder, "{}_{:03d}.png".format(image_stem, number))
        number += 1
    return candidate


def capture_scene(job, result):
    import shutil

    from maya import cmds

    warnings = result["warnings"]
    counts = result["counts"]

    cmds.file(new=True, force=True)
    try:
        cmds.file(job["scene"], open=True, force=True, ignoreVersion=True, prompt=False)
    except RuntimeError as error:
        # 레퍼런스 · 플러그인이 빠져도 씬은 대개 열린다. 계속하고 보고한다
        warnings.append("Scene opened with errors: {}".format(str(error).strip().splitlines()[0]))

    scene_version = cmds.fileInfo("version", query=True)
    running_version = cmds.about(version=True)
    if scene_version and scene_version[0] != running_version:
        warnings.append("Scene saved with Maya {} but opened with Maya {}".format(scene_version[0], running_version))

    unloaded_references = []
    for reference_node in cmds.ls(type="reference") or []:
        try:
            if not cmds.referenceQuery(reference_node, isLoaded=True):
                unloaded_references.append(cmds.referenceQuery(reference_node, filename=True))
        except RuntimeError:
            continue
    if unloaded_references:
        warnings.append("{} reference(s) not loaded: {}".format(len(unloaded_references), ", ".join(unloaded_references[:3])))

    missing_textures = set()
    for file_node in cmds.ls(type="file") or []:
        texture_path = cmds.getAttr(file_node + ".fileTextureName") or ""
        if texture_path and "<" not in texture_path and not os.path.isfile(cmds.workspace(expandName=texture_path)):
            missing_textures.add(texture_path)
    if missing_textures:
        warnings.append("{} texture file(s) not found, e.g. {}".format(len(missing_textures), sorted(missing_textures)[0]))

    cmds.currentTime(CAPTURE_FRAME)

    # Root_Body — 네임스페이스가 붙어 있어도 찾는다. 정확히 하나여야 한다
    root_groups = cmds.ls(ROOT_GROUP_NAME, recursive=True, long=True) or []
    if len(root_groups) != 1:
        result["reason"] = "Expected exactly one '{}' node, found {}".format(ROOT_GROUP_NAME, len(root_groups))
        return
    root_group = root_groups[0]

    # 메시 — 씬이 열렸을 때 보이는 것만
    visible_meshes = [mesh for mesh in cmds.ls(type="mesh", noIntermediate=True, long=True) or []
                      if is_node_visible(cmds, mesh)]
    if not visible_meshes:
        result["reason"] = "No visible mesh in the scene"
        return
    counts["visible_meshes"] = len(visible_meshes)
    minimum_x, minimum_y, minimum_z, maximum_x, maximum_y, maximum_z = cmds.exactWorldBoundingBox(visible_meshes)
    box_width = maximum_x - minimum_x
    box_height = maximum_y - minimum_y
    box_depth = maximum_z - minimum_z

    # 본 — Root_Body 아래는 빨강, 나머지는 drawStyle None
    all_joints = cmds.ls(type="joint", long=True) or []
    root_joints = set(cmds.listRelatives(root_group, allDescendents=True, type="joint", fullPath=True) or [])
    if cmds.nodeType(root_group) == "joint":
        root_joints.add(root_group)
    if not root_joints:
        result["reason"] = "No joint under '{}'".format(ROOT_GROUP_NAME)
        return
    failed_joints = 0
    hidden_root_joints = 0
    for joint in all_joints:
        if joint in root_joints:
            succeeded = True
            if cmds.getAttr(joint + ".drawStyle") == 2:
                succeeded &= force_set_attribute(cmds, joint, "drawStyle", 0)
            succeeded &= force_set_attribute(cmds, joint, "overrideEnabled", 1)
            succeeded &= force_set_attribute(cmds, joint, "overrideDisplayType", 0)
            succeeded &= force_set_attribute(cmds, joint, "overrideRGBColors", 1)
            succeeded &= force_set_attribute(cmds, joint, "overrideColorRGB", *JOINT_COLOR, type="double3")
            if not is_node_visible(cmds, joint):
                hidden_root_joints += 1
        else:
            succeeded = force_set_attribute(cmds, joint, "drawStyle", 2)
        if not succeeded:
            failed_joints += 1
    counts["root_body_joints"] = len(root_joints)
    counts["hidden_other_joints"] = len(all_joints) - len(root_joints)
    if failed_joints:
        warnings.append("{} joint(s) could not be changed (locked attributes)".format(failed_joints))
    if hidden_root_joints:
        warnings.append("{} joint(s) under {} are hidden by visibility or a display layer and were left hidden".format(
            hidden_root_joints, ROOT_GROUP_NAME))

    joint_scale = box_height / JOINT_SCALE_REFERENCE_HEIGHT
    cmds.jointDisplayScale(joint_scale)
    counts["character_height"] = round(box_height, 2)
    counts["joint_display_scale"] = round(joint_scale, 3)

    # 카메라 — +Z 쪽에서 -Z 를 보는 직교 카메라. 각 변에 여백을 두고 바운딩 박스를 담는다
    fit_ratio = 1.0 - 2.0 * MARGIN_RATIO
    orthographic_width = max(box_width / fit_ratio, box_height / fit_ratio * IMAGE_WIDTH / IMAGE_HEIGHT)
    camera_distance = max(box_depth, 100.0)
    camera_transform, camera_shape = cmds.camera(orthographic=True)
    cmds.setAttr(camera_transform + ".translate", (minimum_x + maximum_x) / 2.0, (minimum_y + maximum_y) / 2.0,
                 maximum_z + camera_distance, type="double3")
    cmds.setAttr(camera_shape + ".orthographicWidth", orthographic_width)
    cmds.setAttr(camera_shape + ".nearClipPlane", 0.1)
    cmds.setAttr(camera_shape + ".farClipPlane", (camera_distance + box_depth) * 4.0 + 1000.0)
    cmds.setAttr(camera_shape + ".backgroundColor", 0, 0, 0, type="double3")

    # 하드웨어 렌더 — 메시와 조인트만, 텍스처, X-Ray Joints
    filter_names = cmds.getAttr("hardwareRenderingGlobals.objectTypeFilterNameArray")
    filter_values = [1 if name in RENDER_FILTER_KEEP else 0 for name in filter_names]
    cmds.setAttr("hardwareRenderingGlobals.objectTypeFilterValueArray", filter_values, type="Int32Array")
    cmds.setAttr("hardwareRenderingGlobals.renderMode", 4)
    cmds.setAttr("hardwareRenderingGlobals.xrayJointDisplay", 1)
    cmds.setAttr("hardwareRenderingGlobals.multiSampleEnable", 1)
    cmds.select(clear=True)

    # 색 — 톤 매핑 없이(Un-tone-mapped) 저장한다. 씬의 기본 뷰는 ACES 톤 매핑이다
    if cmds.colorManagementPrefs(query=True, cmEnabled=True):
        view_names = cmds.colorManagementPrefs(query=True, viewNames=True) or []
        if VIEW_NAME in view_names:
            cmds.colorManagementPrefs(edit=True, viewName=VIEW_NAME)
            cmds.colorManagementPrefs(edit=True, outputTransformEnabled=True, outputTarget="renderer")
            cmds.colorManagementPrefs(edit=True, outputUseViewTransform=True, outputTarget="renderer")
            counts["view_transform"] = cmds.colorManagementPrefs(query=True, viewTransformName=True)
        else:
            warnings.append("View '{}' not found in the scene's color config (available: {})".format(
                VIEW_NAME, ", ".join(view_names)))
    else:
        warnings.append("Color management is disabled in the scene; '{}' was not applied".format(VIEW_NAME))

    render_prefix = os.path.join(job["work_folder"], "capture").replace("\\", "/")
    force_set_attribute(cmds, "defaultRenderGlobals", "animation", 0)
    force_set_attribute(cmds, "defaultRenderGlobals", "imageFormat", 32)
    force_set_attribute(cmds, "defaultRenderGlobals", "imageFilePrefix", render_prefix, type="string")
    rendered_path = cmds.ogsRender(camera=camera_transform, width=IMAGE_WIDTH, height=IMAGE_HEIGHT,
                                   currentFrame=True, enableMultisample=True)
    if not rendered_path or not os.path.isfile(rendered_path):
        result["reason"] = "Render did not produce an image ({})".format(rendered_path)
        return
    flatten_alpha(rendered_path)

    os.makedirs(job["output_folder"], exist_ok=True)
    image_path = choose_image_path(job["output_folder"], job["image_stem"])
    shutil.copyfile(rendered_path, image_path)
    result["image"] = image_path
    result["status"] = "ok"
    result["reason"] = None


def run_worker(job_path):
    with open(job_path, encoding="utf-8") as job_file:
        job = json.load(job_file)
    result = {"status": "stop", "reason": "Worker did not finish", "image": None, "warnings": [], "counts": {}}

    import maya.standalone
    maya.standalone.initialize(name="python")
    try:
        capture_scene(job, result)
    except Exception as error:  # 어떤 실패든 결과 파일에 남긴다
        result["status"] = "stop"
        result["reason"] = "{}: {}".format(type(error).__name__, error)
    with open(job["result_path"], "w", encoding="utf-8") as result_file:
        json.dump(result, result_file, ensure_ascii=False)
    sys.stdout.flush()
    # 씬을 저장하지 않고 바로 끝낸다. uninitialize 는 큰 씬에서 오래 걸리거나 멈출 수 있다
    os._exit(0)


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "--worker":
        run_worker(sys.argv[2])
        return 0
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="RIG_A000030 Root_Body bone capture")
    parser.add_argument("set", help="set number, e.g. 010 or Set010")
    parser.add_argument("avatars", nargs="+", help="avatar names, e.g. CHN DHA")
    parser.add_argument("--revision", help="revision folder name or pattern (default {})".format(DEFAULT_REVISION_PATTERN))
    parser.add_argument("--version", help="4-digit scene version (default: highest)")
    parser.add_argument("--output", help="output folder (default: under {})".format(DEFAULT_OUTPUT_ROOT))
    parser.add_argument("--mayapy", help="path to mayapy.exe")
    parser.add_argument("--dry-run", action="store_true", help="only list the target scenes")
    parser.add_argument("--json", action="store_true", help="print the results as JSON at the end")
    return run_director(parser.parse_args())


if __name__ == "__main__":
    sys.exit(main())
