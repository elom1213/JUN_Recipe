# RIG_A000020 — 디네이블 리깅 검수

| 항목 | 값 |
|------|-----|
| ID | `RIG_A000020` |
| 별칭 | 디네이블 리깅 검수 · 디네이블 리깅 검사 |
| 상태 | 검증됨 — 2026-12-16 에 CHN · DHA · LUN · SIN · TBM 의 Set010 으로 실행했고 (6장), 같은 날 사용자가 결과를 확인했다 |
| 호스트 | `C:\MANUSetup` (`/Game/` = `MANUProject/Content/`) |
| 종류 | **읽기 전용** — 에셋을 고치거나 저장하지 않는다. 보고만 한다 |
| 실행 조건 | **언리얼 에디터가 켜져 있고, 그 안의 MCP 서버가 켜져 있어야 한다** (5장) |

본문의 표기: **(지정)** 사용자가 정한 규칙 · **(관찰)** 에셋 · 툴에서 확인한 사실 · **(가정)** 아직 확인받지 않은 기본값.

---

## 1. 무엇을 하는가

지정한 세트의 리그 폴더에 있는 스켈레탈 메시와 그 애님 블루프린트가 `RIG_A000010`(디네이블 리깅 셋업)의 구성을 지키고 있는지 검수하고,
어긋난 것을 보고한다. 검사는 두 가지다 (지정).

| # | 대상 | 정상 | 보고 |
|---|------|------|------|
| 1 | 스켈레탈 메시 `SK_` | Post Process Anim Blueprint 가 **비어 있다** | 무엇이든 지정되어 있으면 보고한다 (지정된 에셋 이름과 함께) |
| 2 | 애님 블루프린트 `ABP_` | 메인 AnimGraph 가 **Copy Pose From Mesh 로 시작**하고, 그 노드의 **Use Attached Parent 가 체크**되어 있다 | 시작 노드가 다르거나(입력 포즈 등), 체크가 꺼져 있으면 보고한다 |

기준이 된 예 (지정, 2026-12-16 — CHN Set010 V001):
`SK_MANU_CH_CHN_Set010_Pants_v001` 은 포스트프로세스 애님 블루프린트가 지정되어 있다 → 보고.
`ABP_MANU_CH_CHN_Set010_Shoes_v001` 은 입력 포즈(Input Pose) 노드가 시작 노드다 → 보고.

## 2. 오더의 인자

**대화 오더만 받는다. 엑셀 오더는 없다** (지정).

| 인자 | 필수 | 형식 · 예 | 비고 |
|------|------|-----------|------|
| 아바타 | 필수 | `CHN` · `CHN, SIN` · `모든 아바타` | `/Game/MANU/Character/` 바로 아래 폴더 이름. 여럿을 줄 수 있다 |
| 세트 번호 | 필수 | `세트10번` · `010` → `Set010` | 항상 세 자리로 0 을 채운다 |
| 리그 버전 | 선택 | `v001` · `1` | 숫자만 적으면 세 자리로 채운다. 생략하면 세트의 `Rig/` 아래 **가장 높은 버전** (지정) |

```
모든 아바타 세트10번 RIG_A000020 해
CHN 세트 011번 디네이블 리깅 검수 해
```

### 2.1 "모든 아바타"

- **"모든 아바타" 가 가리키는 목록은 PC 마다 다를 수 있다** (지정). 그래서 이 문서에 적지 않고, git 에서 제외된 `JUN/local.md` 의
  "모든 아바타" 항목에 그 PC 의 목록을 둔다
- `JUN/local.md` 가 없거나 그 항목이 없는 PC 에서는 추측하지 않고(`Character` 아래 폴더를 전부 쓰지 않는다) **목록을 묻고**, 답을 그 파일에 적는다
- 목록의 아바타 중 그 세트 폴더가 없는 것이 있으면 그 아바타는 "세트 없음" 으로 보고하고 나머지는 검수한다 (가정)

## 3. 대상을 정하는 규칙

`{아바타}`=`CHN`, `{세트}`=`Set010` 로 예를 든다. 이름 규칙은 `RIG_A000010` 3장과 같다.

| 대상 | 규칙 |
|------|------|
| 대상 폴더 | `/Game/MANU/Character/{아바타}/{세트}/Rig/{버전 폴더}` — `V` 또는 `v` + 숫자 세 자리인 폴더만 버전으로 보고 숫자로 비교한다 |
| 대상 메시 | 대상 폴더 **바로 아래**의 `SK_*` 전부. **하위 폴더(`Utility`, `JP__Test` 등)는 제외한다** (지정) |
| 메시의 애님 블루프린트 | 같은 폴더에서 메시 이름의 `SK_` 를 `ABP_` 로 바꾼 에셋 |

- **짝이 되는 `ABP_` 가 없는 메시는 검사 2 를 건너뛴다** (지정) — 문제로 보고하지 않고 "건너뜀" 으로만 적는다. 검사 1 은 그대로 한다
  (예: `SK_MANU_CH_DHA_Set010_Top_v001_FurShell`)
  - 2026-12-18 부터 `RIG_A000010` 은 오더의 제외에 적힌 메시와 카와이 · 피직스에셋 어느 쪽의 대상도 아닌 메시에 애님 블루프린트를 만들지 않는다
    (`RIG_A000010` 4.1). 그런 메시에 `ABP_` 가 없는 것은 정상이고, 여기서도 "건너뜀" 으로 적는다
- 짝이 되는 `SK_` 가 없는 `ABP_` 는 대상이 아니다 (가정)

## 4. 판정 규칙

### 4.1 검사 1 — 포스트프로세스 애님 블루프린트

메시 에셋의 속성 `postProcessAnimBlueprint` 를 읽는다. 값이 `None` 이면 정상, 그 밖이면 보고한다 (관찰: 비어 있으면 문자열 `"None"`,
지정되어 있으면 `{"refPath": "….ABP_…_C"}` 가 돌아온다).

### 4.2 검사 2 — 시작 노드

메인 AnimGraph(`AnimGraph`)만 본다. 애니메이션 레이어(`RBF` · `KWI`) 그래프 안은 보지 않는다 — 레이어는 입력 포즈로 시작하는 것이 정상이다.

1. Output Pose 노드(`Misc.|OutputPose`)에서 출발해, **포즈 입력 핀**에 이어진 노드를 거꾸로 따라간다
   - 포즈 입력 핀 = 핀의 `type_id` 가 `Pose Link Structure` 로 끝나는 핀 (관찰: 로컬 포즈는 `Pose Link Structure`,
     RigidBody · Component To Local 의 입력은 `Component Space Pose Link Structure`). `Alpha` 같은 값 핀은 따라가지 않는다
2. 포즈 입력 핀에 아무것도 이어져 있지 않은 노드가 **시작 노드**다
3. 판정
   - 시작 노드가 Copy Pose From Mesh(`Animation|Misc.|CopyPoseFromMesh`)이고 `node.bUseAttachedParent` 가 `true` → 정상
   - 시작 노드가 Copy Pose From Mesh 인데 `bUseAttachedParent` 가 `false` → 보고 (지정)
   - 시작 노드가 다른 종류 → 보고 (노드 이름과 종류를 함께). 예: 입력 포즈 `Animation|LinkedAnimGraphs|InputPose`
   - Output Pose 에 아무것도 이어져 있지 않다 → 보고
   - 체인이 갈라져 시작 노드가 여럿이면 **전부** Copy Pose From Mesh 여야 정상이다 (가정)

**그래프에 Copy Pose From Mesh 노드가 놓여 있기만 하고 체인에 이어져 있지 않으면 정상이 아니다** — 노드의 존재가 아니라 연결로 판정한다
(관찰: CHN Set010 의 Shoes · Top 은 Copy Pose From Mesh 노드가 그래프에 있지만 떨어져 있고, 체인은 입력 포즈에서 시작한다).

## 5. 실행 수단

### 5.1 에디터가 필요하다

**이 레시피는 언리얼 에디터가 켜져 있어야 실행할 수 있다.** 두 검사 모두 에디터 안의 MCP 서버(`unreal-mcp`, `http://127.0.0.1:8000/mcp`)로 읽는다.

- 에디터가 켜져 있어도 **MCP 서버는 따로 켜야 한다** — 에디터를 재시작하면 서버는 자동으로 켜지지 않는다.
  에디터 콘솔에 `ModelContextProtocol.StartServer` (호스트 문서 `MANUProject/Docs/Development/VFX_MCPWorkflow.md` 1장)
- 서버에 닿지 않으면 **검수하지 않고 그 사실을 알린다.** `.uasset` 파일의 글자 흔적으로 대신 판정하지 않는다
  — 검사 2 는 노드의 연결을 읽어야 하는데 파일에서는 읽을 수 없다 (2026-12-16 확인: 17개 애님 블루프린트 전부에 Copy Pose From Mesh 노드의 흔적이 있었다)
- 에디터의 Remote Control(30010 포트)로 콘솔 명령을 대신 넣는 길은 에디터 설정이 막고 있을 수 있다 (2026-12-16 한 PC 에서 거부됨). 그 설정을 바꾸지 않고 사용자에게 콘솔 명령을 부탁한다
- 검수는 대상 에셋을 에디터에 로드한다. 고치거나 저장하지는 않는다

### 5.2 스크립트

`JUN/scripts/RIG_A000020_audit.py` — 3 · 4장의 규칙을 그대로 구현한 읽기 전용 스크립트다. 파이썬 표준 라이브러리만 쓴다.

```
python JUN/scripts/RIG_A000020_audit.py <세트> <아바타> [<아바타> ...] [--version v001] [--json]
python JUN/scripts/RIG_A000020_audit.py Set010 CHN DHA LUN SIN TBM
```

- 종료 코드: `0` 보고할 것 없음 · `1` 보고할 것 있음 · `2` 검수하지 못함 (서버에 닿지 않음, 세트 · 버전 폴더 없음)
- 출력의 `[OK]` · `[REPORT]` · `[SKIP]` · `[STOP]` 을 6장 형식으로 옮겨 보고한다
- "모든 아바타" 는 스크립트가 풀지 않는다. 세션이 `JUN/local.md` 를 읽어 아바타 이름을 인자로 넘긴다
- **이 문서와 스크립트가 다르면 이 문서가 정본이다.** 규칙이 바뀌면 둘을 함께 고친다

### 5.3 쓰는 툴 (전부 읽기 — 2026-12-16 에디터에 붙어 확인)

| 단계 | 툴 | 판정 |
|------|-----|------|
| 버전 폴더 찾기 | `AssetTools.list_folders(root_path, recursive=false)` | **읽기 확인** |
| 폴더 바로 아래 에셋 목록 | `AssetTools.find_assets(folder_path, name="", recursive=false)` — 패키지 경로 문자열 목록을 돌려준다 | **읽기 확인** |
| 포스트프로세스 속성 | `ObjectTools.get_properties(instance=메시, properties=["postProcessAnimBlueprint"])` | **읽기 확인** |
| AnimGraph 의 노드 목록 | `BlueprintTools.find_nodes(graph={…:AnimGraph}, title="")` | **읽기 확인** |
| 노드 종류 · 핀 연결 | `BlueprintTools.get_node_infos(nodes)` — `type_id`, `input_pins[].connected_pins` | **읽기 확인** |
| Use Attached Parent | `ObjectTools.get_properties(instance=노드, properties=["node"])` → `node.bUseAttachedParent` | **읽기 확인** |

툴셋의 전체 이름은 `editor_toolset.toolsets.{asset · object · blueprint}.{AssetTools · ObjectTools · BlueprintTools}` 다. 엔진 기본 툴셋만 쓰고,
JUN 플러그인(`JunRecipeToolset`)이나 KawaiiPhysics 플러그인에 기대지 않는다.

## 6. 결과 보고 형식

보고할 것을 먼저, 정상 · 건너뛴 것은 뒤에 개수와 함께 적는다.

```
RIG_A000020 디네이블 리깅 검수 — 모든 아바타 (CHN · DHA · LUN · SIN · TBM) Set010

보고 (3)
  CHN V001  SK_MANU_CH_CHN_Set010_Pants_v001    포스트프로세스 애님 블루프린트 지정됨 → ABP_MANU_CH_CHN_Set010_Pants_v001
  CHN V001  ABP_MANU_CH_CHN_Set010_Shoes_v001   시작 노드가 입력 포즈 (Copy Pose From Mesh 아님)
  CHN V001  ABP_MANU_CH_CHN_Set010_Top_v001     시작 노드가 입력 포즈 (Copy Pose From Mesh 아님)

건너뜀 (1)
  DHA V001  SK_MANU_CH_DHA_Set010_Top_v001_FurShell   애님 블루프린트 없음

정상
  메시 18개 중 17개 포스트프로세스 없음 · 애님 블루프린트 17개 중 15개 정상
  아바타별 대상 폴더: CHN V001 · DHA V001 · LUN V001 · SIN V001 · TBM V001
```

위 내용이 2026-12-16 시험 실행의 실제 결과다.

## 7. 이 레시피가 하지 않는 것

- **고치지 않는다** — 포스트프로세스 지정을 비우거나 Copy Pose From Mesh 를 다시 잇는 일은 하지 않는다. 사용자가 따로 요청할 때만 한다
- 애니메이션 레이어 안의 노드, 트위스트 · RBF · 컨트롤릭 · 카와이 · 피직스 노드의 구성과 순서, 노드 코멘트는 검사하지 않는다
- 하위 폴더의 에셋, 애님 블루프린트가 없는 메시의 검사 2
- 호스트의 버전 관리(SVN) 상태 확인

## 변경 기록

| 날짜 | 내용 |
|------|------|
| 2026-12-16 | 초안 등록. 사용자 지정 — 검사 2종(포스트프로세스 없음, Copy Pose From Mesh 로 시작), 대화 오더만, 버전은 가장 높은 것, 하위 폴더 제외, 애님 블루프린트 없는 메시는 건너뜀, Use Attached Parent 체크도 검사, "모든 아바타" 는 PC 마다 다를 수 있어 `local.md` 에 둔다. 에디터에 붙어 읽기 툴을 확인하고 다섯 아바타의 Set010 으로 시험 실행 (보고 3 · 건너뜀 1). 검수 스크립트 `scripts/RIG_A000020_audit.py` 추가 |
| 2026-12-16 | 사용자가 Set010 실행 결과(보고 3 · 건너뜀 1)가 맞다고 확인 — 상태를 `검증됨` 으로 바꿈 |
