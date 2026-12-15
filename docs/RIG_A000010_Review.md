# RIG_A000010 검토 — 확인이 필요한 것, 보완할 것

2026-12-15 작성. 레시피 본문(`../recipes/RIG_A000010__DnableRigSetup.md`)의 **[Q번호]** 가 이 문서의 항목이다.
답이 정해지면 **레시피 본문을 고치고**, 여기 항목에는 `→ 결정 (날짜): …` 을 적는다. 항목은 지우지 않는다.

## A. 결정된 것

| 번호 | 질문 | → 결정 (2026-12-15) |
|------|------|---------------------|
| Q1 | 애님블푸 이름이 `ABP_{메시 이름}` 인가, `SK_` 를 뺀 이름인가 | `ABP_MANU_CH_...` 가 맞다. `ABP_SK_...` 는 설명 실수였다. 메시 이름의 `SK_` 를 `ABP_` 로 바꾼다 |
| Q2 | 피직스 에셋 이름의 `Tmp` | `Tmp` 로 만들고 사용자가 나중에 손으로 이름을 바꾼다 |
| Q4 | 같은 이름의 에셋이 이미 있으면 | 이미 있다고 알린다. 덮어쓰지 않는다 (아래 B 의 Q4 에 남은 부분 있음) |
| Q6 | 파츠 이름표 | `액세서리 = Accessory` 추가. 그 밖에 정해 둔 파츠 이름은 없다 |
| Q7 | 엑셀에 아바타 · 세트 · 버전이 없다 | 엑셀에 `레시피` · `아바타` · `세트` · `버전` 을 넣었다. 형식은 레시피 2.3 |
| Q8 | 트위스트 컨트롤릭 이름이 아바타마다 다르다 | `Utility` 에서 이름에 `Twist` 가 들어간 컨트롤릭을 찾는다 |
| Q10 | "빈 컨트롤릭" 의 뜻 | 스켈레탈 메시를 우클릭해 컨트롤릭을 만든 것과 같은 결과. 안에 노드는 없다 |
| Q12 | 기준 결과물의 Kawaii Physics 는 범위 밖인가 | 오더에서 인자가 빠져 있었다. **카와이 세팅**을 추가 — 컨트롤릭 다음에 빈 애니메이션 레이어 `KWI` 를 만든다 |
| — | 개수를 말하는 방법 | `컨트롤릭 세팅 - 신발 3개, 상의 5개`. 읽는 것은 문제없다 (이름 규칙은 B 의 Q3) |
| Q16 | 기준 결과물 Top 은 메인 AnimGraph 에서 Copy Pose From Mesh 가 연결에서 빠져 있고 입력 포즈 노드가 대신 이어져 있다. 의도한 것인가 | **언제나 Copy Pose From Mesh 를 처음에 만들고 잇는다.** 입력 포즈는 사용자가 시험 중인 에셋의 상태다 |

## B. 아직 비어 있는 것

| 번호 | 질문 | 지금의 기본값 |
|------|------|--------------|
| **Q3** | 컨트롤릭 · 피직스를 2개 이상 만들 때 **두 번째부터의 에셋 이름**. 노드마다 에셋을 하나씩 만들면 이름이 겹친다 | 정해질 때까지 2개 이상인 오더는 멈추고 묻는다 |
| Q4 | 같은 이름이 이미 있을 때, 알린 뒤에 **없는 것만 만들고 계속할지 / 전부 멈출지** | 아무것도 쓰지 않고 알린다 |
| Q5 | 세트의 `Rig/` 아래 버전 폴더가 여러 개이고 오더에 버전이 없으면 | 가장 높은 버전 |
| Q9 | 가장 높은 버전의 Basic 애님블푸가 없거나 `RBF` 레이어가 없으면 — 트위스트처럼 아래 버전으로 내려가는가 | 멈추고 알린다 |
| **Q11** | "빈 피직스 에셋" 은 바디가 0개인가, 자동 생성한 바디가 들어 있는가 | 정해질 때까지 묻는다 |
| Q13 | 새 애님블푸를 메시의 Post Process Anim Blueprint 나 `BP_MANU_CH_{아바타}` · `DA_` 에 연결하는 일도 맡는가 | 연결하지 않는다 |
| **Q15** | `KWI` 레이어 안에서 입력 포즈를 출력 포즈에 바로 이어 두는가? | 바로 잇는다 (잇지 않으면 메시가 기본 포즈가 된다). 입력 포즈 이름은 `InPose_KWI` 로 확인됨 (C 장) |

### Q3 에 대한 제안

1개일 때는 지금 이름 그대로 두고, 2개 이상일 때만 두 자리 번호를 붙인다.

| 종류 | 1개 | 2개 이상 |
|------|-----|---------|
| 컨트롤릭 | `CTR_..._Top_v001` | `CTR_..._Top_01_v001`, `CTR_..._Top_02_v001`, … |
| 피직스 에셋 | `PHY_..._Top_Tmp_v001` | `PHY_..._Top_Tmp01_v001`, `PHY_..._Top_Tmp02_v001`, … |

## C. 기준 결과물과 레시피의 차이

2026-12-15 에 Unreal MCP 로 기준 결과물(`CHN/Set010/Rig/V001`)의 그래프를 읽었다 (읽기 전용).
그 전에는 uasset 에서 문자열만 뽑아 봐서 연결 순서와 레이어 이름을 알 수 없었다 — 그때 적은 "레이어 이름은 `NewAnimationLayer`,
`KWI` 문자열은 없다" 는 틀렸다.

### 메인 AnimGraph 의 연결

| 애님 블루프린트 | 연결 | 레시피와 |
|----------------|------|---------|
| Pants | Copy Pose ─▶ 컨트롤릭(Twist) ─▶ Output | 같다 |
| Shoes | Copy Pose ─▶ 컨트롤릭(Twist) ─▶ 컨트롤릭(Shoes) ─▶ 레이어 `KWI` ─▶ Output | 같다. 연결되지 않은 입력 포즈 노드가 하나 남아 있다 |
| Top | **입력 포즈** ─▶ 컨트롤릭(Twist) ─▶ 레이어 `RBF` ─▶ 컨트롤릭(Top) ─▶ Local To Component ─▶ RigidBody ─▶ Component To Local ─▶ Output | 순서는 같다. Copy Pose 노드는 있지만 연결되어 있지 않다 — 사용자가 시험 중인 상태이고 레시피는 따르지 않는다 (Q16) |

### 레이어

| 레이어 | 있는 곳 | 입력 포즈 이름 | 안의 내용 |
|--------|---------|---------------|----------|
| `RBF` | Top, 원본(`CHN/Basic/Rig/v006` 의 애님 블루프린트) | `InPose_RBF` | 입력 포즈 ─▶ Pose Driver 6개(`clavicle_l` · `clavicle_r` · `lowerarm_l` · `lowerarm_r` · `upperarm_l` · `upperarm_r`) ─▶ 출력. Top 과 원본의 순서가 같다 |
| `KWI` | Shoes, Top | `InPose_KWI` | 입력 포즈 ─▶ Local To Component ─▶ Kawaii Physics 노드들(Shoes 8개, Top 2개) ─▶ Component To Local ─▶ 출력 |

- **Top 에는 `KWI` 레이어 그래프가 있지만 메인 AnimGraph 에 `KWI` 레이어 노드가 없다.** 레이어만 만들어 두고 잇지 않은 상태다.
  오더(2.2)의 카와이 대상이 신발뿐인 것과는 맞는다
- 기준 결과물의 `KWI` 레이어는 사용자가 Kawaii Physics 노드를 채운 뒤의 모습이다. 레시피가 만드는 것은 그 전의 빈 레이어다 (Q15)
- `Utility/Data_Physics/DA_MANU_CH_CHN_Set010_Shoes` 는 레시피 범위 밖이다

### 노드 설정

- Copy Pose From Mesh: 세 애님 블루프린트 모두 Use Attached Parent = 체크
- 컨트롤릭 노드: 첫 번째는 `CHN/Basic/Rig/v006/Utility/CTR_MANU_CH_CHN_Basic_v006_Twist`, 두 번째는 `Utility/CTR_MANU_CH_CHN_Set010_{파츠}_v001`
- RigidBody(Top): Override Physics Asset = `PHY_MANU_CH_CHN_Set010_Top_String_v001`, Simulation Space = Component Space

레시피 직후 상태와 기준 결과물이 다르므로(Kawaii Physics 노드, Top 의 입력 포즈), 결과를 기준 결과물과 그대로 대조할 수는 없다.

### 버전 폴더 표기

`V005` / `v006` 처럼 대소문자가 섞여 있고, `V03` · `hairPhyTest_v01` 같은 폴더도 있다.
레시피는 "`V`/`v` + 숫자 세 자리" 만 버전으로 본다. `DHA/Basic/Rig/V03` 같은 폴더가 실제 버전이라면 알려 줘야 한다.

## D. 실행 수단 — 읽기는 확인됨, 쓰기 시험이 남았다

### 2026-12-15 첫 번째 확인 (에디터에 붙지 못함)

- 에디터는 떠 있었지만 MCP 서버 포트(8000)가 열려 있지 않았다. Remote Control(30010)로 서버를 켜는 것은 에디터 설정이 막고 있어 우회하지 않았다
- 그래서 엔진의 툴셋 소스(`Engine/Plugins/Experimental/Toolsets`)만 읽고 "애님 블루프린트 생성 · 레이어 생성 · RBF 노드 복사는 툴이 없다" 고 판정했다
- **이 판정은 일부 틀렸다.** 엔진 소스에 없는 프로젝트 플러그인 툴셋을 보지 못했다 — 소스 대조만으로 "없다" 고 단정하면 안 된다

### 2026-12-15 두 번째 확인 (에디터에 붙음, 읽기 전용)

사용자가 `MANU_JUN.uproject` 로 MCP 가 켜지도록 했다 (에디터를 띄우면 서버가 8000 포트에서 시작된다).

- 세션에 MCP 툴이 붙지 않아도 확인할 수 있다 — `http://127.0.0.1:8000/mcp` 에 JSON-RPC 를 직접 보낸다
  (`initialize` → `tools/call`). 서버의 최상위 툴은 `list_toolsets` · `describe_toolset` · `call_tool` 셋이고,
  나머지는 `call_tool(toolset_name, tool_name, arguments)` 로 부른다
- Git Bash 에서 `/Game/...` 경로를 인자로 넘기면 `C:/Program Files/Git/Game/...` 으로 바뀐다. `MSYS_NO_PATHCONV=1` 을 두거나 스크립트 안에 경로를 적는다
- 확인한 것: 툴셋 목록, 기준 결과물과 원본의 그래프 · 노드 · 연결(C 장), AnimGraph 의 노드 타입 조회, 노드 속성 읽기. 결과는 레시피 8장
- 하지 않은 것: 에셋을 만들거나 고치는 호출 전부

### 2026-12-15 쓰기 시험 (`SIN/Set011/Rig/V001/JP__Test`)

SIN Set011 오더(트위스트 = 상의 · 하의 · 신발, RBF = 상의)를 받고, 본 실행 전에 사용자 승인으로 시험했다.
시험 에셋 `ABP_JP_Test_RIG_A000010_Top` 하나만 만들었고 대상 폴더의 다른 에셋은 건드리지 않았다.

| 단계 | 결과 |
|------|------|
| `create_anim_blueprint` (스켈레톤 = `SKEL_MANU_CH_SIN_Set011_Top_v001`) | 됨 — `AnimGraph` 에 Output Pose 만 있는 상태로 만들어진다 |
| `create_node` — Copy Pose From Mesh · Control Rig · Pose Driver | 됨 |
| `set_properties` — `bUseAttachedParent`, `controlRigAssetReference.blueprintRigClass` | 됨 — 다시 읽어 같은 값 확인 |
| Pose Driver 속성 복사 (원본 `SIN/Basic/Rig/V005` 의 `clavicle_l`) | 됨 — `sourcePose` 를 뺀 14개 속성이 전부 같고 `poseTargets` 5개도 그대로다. 노드 제목도 `PoseDriver-Source:clavicle_l` 로 바뀐다 |
| `connect_pins` + `compile_anim_blueprint` | 됨 — 컴파일 성공 |
| `add_function_graph("RBF")` | **레이어가 아니다** — 일반 함수 그래프(`EdGraph`, 함수 진입 노드)가 생긴다. `LinkedAnimLayers\|RBF-LinkedAnimLayer` 타입도 나오지 않는다. `remove_function_graph` 로 지웠다 |
| 전체 툴셋(57개)에서 레이어 · 스켈레톤 교체 · 노드 복사 툴 검색 | 없음 |

해 보지 않은 것: 컨트롤릭 생성, 피직스 에셋 생성, 에셋 저장, 레이어 안에서의 노드 생성(레이어가 없어서).

### 판정

| 구분 | 내용 |
|------|------|
| 되는 것 (시험함) | 애님 블루프린트 생성, AnimGraph 노드 생성 · 속성 쓰기 · 핀 연결, 컴파일, Pose Driver 속성 복사 |
| 툴이 있지만 불러 보지 않은 것 | 컨트롤릭 생성, 피직스 에셋 생성, 저장 |
| **안 되는 것** | **애니메이션 레이어 생성** (`RBF` · `KWI`) |
| 찾지 못한 것 | 애님 블루프린트의 프리뷰 메시 지정 |

### 레이어를 만드는 방법의 후보 — 사용자가 정한다

툴셋은 파이썬으로 등록된다 (`KawaiiPhysics/Content/Python/kawaii_physics_toolset/toolset.py` 가 `toolset_registry.tool_call` 을 쓴다).
다만 레이어 생성은 엔진의 파이썬 노출 함수에 없어서(`BlueprintEditorLibrary.add_function_graph` 는 일반 함수만 만든다) 파이썬만으로는 안 된다.

1. **C++ 함수 하나 + 파이썬 툴** — 에디터 모듈에 "애님 블루프린트에 애니메이션 레이어 추가" 함수를 만들고 파이썬 툴셋으로 노출한다.
   가장 확실하지만 C++ 빌드가 필요하다. 호스트의 JUN 플러그인은 파이썬 전용이라(빌드 없음) 어디에 둘지 정해야 한다
2. **템플릿 복제** — 빈 `RBF` · `KWI` 레이어가 든 애님 블루프린트를 복제(`AssetTools.duplicate`)한다. 세트마다 스켈레톤이 달라
   복제본의 대상 스켈레톤을 바꿔야 하는데, 그 툴이 없고 파이썬으로 되는지도 확인하지 못했다
3. **레이어만 손으로** — 레시피가 레이어 없는 부분까지 만들고 멈춘다. 사용자가 에디터에서 빈 레이어를 추가한 뒤
   "이어서" 라고 하면 레이어 안의 노드와 메인 그래프의 레이어 노드를 잇는다. 지금 당장 되지만 레시피가 한 번에 끝나지 않는다

## E. 그 밖의 제안

1. **검증 단계** — 실행 후 결과 애님블푸를 다시 읽어 노드 순서 · 참조 경로를 실행 계획 표와 대조한다
2. **실행 기록** — 오더마다 `JUN/docs/runs/` 에 날짜 · 인자 · 생성 에셋을 남기면 어느 세트가 셋업되었는지 추적된다 (원하면 추가)
3. **레시피 직후 상태의 예시** — 손대지 않은 결과를 한 세트 남겨 두면 대조 기준이 분명해진다 (C 장)
4. **다른 프로젝트에 붙일 때** — 이 레시피의 경로(`/Game/MANU/Character/...`)와 이름 규칙(`MANU_CH_`)은 MANU 프로젝트의 것이다.
   레시피가 늘어나면 프로젝트마다 다른 값(콘텐츠 루트, 이름 접두어)을 프로젝트별 문서 한 장으로 빼고, 레시피는 그 값을 참조하게 하는 편이 좋다
