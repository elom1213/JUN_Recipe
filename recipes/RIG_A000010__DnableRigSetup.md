# RIG_A000010 — 디네이블 리깅 셋업

| 항목 | 값 |
|------|-----|
| ID | `RIG_A000010` |
| 별칭 | 디네이블 리깅 셋업 · 리깅 셋업 디네이블 · 디네이블 리깅 세팅 |
| 상태 | 실행함 — 2026-12-15 첫 실행 (SIN Set011 V001: 트위스트 · RBF, 같은 날 노드 코멘트 `Twist` · `RBF`), 같은 날 TBM Set011 V001 (같은 구성), 2026-12-16 LUN Set011 V001 (같은 구성), 2026-12-17 CHN Set011 V001 (같은 구성). 같은 날 DHA Set011 V001 (같은 구성 + 메시의 피직스 에셋 이름 바꾸기 4.1.1 첫 실행). 2026-12-18 에 애님 블루프린트를 만들지 않는 조건을 더했고(4.1), 그 규칙으로 2026-12-30 CHN Set012 V001 (애님 블루프린트 0), 같은 날 DHA Set012 V001 (**카와이 · 피직스에셋 구성의 첫 실행** — Accessory). 컨트롤릭 세팅은 아직 실행한 적 없다 (8장) |
| 호스트 | `C:\MANUSetup` (`/Game/` = `MANUProject/Content/`) |
| 기준 결과물 | `/Game/MANU/Character/CHN/Set010/Rig/V001` (사용자가 손으로 만든 정답 예시) |
| 확인 필요 항목 | `../docs/RIG_A000010_Review.md` — 본문의 **[Q번호]** 가 그 문서의 항목을 가리킨다 |

본문의 표기: **(지정)** 사용자가 정한 규칙 · **(관찰)** 기준 결과물 에셋에서 확인한 사실 · **(가정)** 아직 확인받지 않은 기본값.
**(가정)** 항목은 실행 계획을 보여 줄 때 함께 밝힌다.

---

## 1. 무엇을 하는가

의상 세트 하나의 리그 폴더에는 처음에 스켈레톤 · 스켈레탈 메시 · 메시별 피직스 에셋만 있다
(예: `/Game/MANU/Character/SIN/Set011/Rig/V001`). 이 레시피는 그 폴더의 **스켈레탈 메시마다 애님 블루프린트를
하나씩 만들고**, 오더의 세팅에 따라 아래 순서로 노드를 직렬 연결한다.

**애님 블루프린트를 만들지 않는 메시가 있다** (지정, 2026-12-18 — 4.1). 아래 둘 중 하나라도 해당하면 그 메시의 애님 블루프린트는 만들지 않는다.

1. 오더의 **애님 블루프린트 제외**에 적힌 메시
2. **카와이 세팅의 대상도, 피직스에셋 세팅의 대상도 아닌** 메시 — Kawaii Physics 노드(레이어 `KWI`)와 RigidBody 노드를 하나도 쓰지 않는 애님 블루프린트는 만들지 않는다.
   둘 중 하나라도 쓰면 만든다

그 전(2026-12-17 까지)에는 세팅 대상 여부와 관계없이 대상 폴더의 모든 메시에 만들었다.

```
Copy Pose From Mesh ─▶ [트위스트] ─▶ [RBF] ─▶ [컨트롤릭 × n] ─▶ [카와이] ─▶ [피직스 × n] ─▶ Output Pose
      (항상)           Control Rig   레이어 RBF   Control Rig     레이어 KWI    RigidBody        (항상)
```

대괄호 구간은 그 세팅의 대상인 메시에만 들어간다. 대상이 아닌 구간은 건너뛰고 앞뒤를 바로 잇는다. 순서는 바뀌지 않는다.
만드는 애님 블루프린트에는 `[카와이]` 와 `[피직스]` 중 적어도 하나가 들어 있다 (위 조건 2).
트위스트 · RBF · 카와이 노드 위에는 제목만 있는 코멘트(`Twist` · `RBF` · `KWI`)를 단다 (4.7).

노드를 잇기 전에, **메시에 적용되어 있는 피직스 에셋의 이름**이 `PHY_{SK_ 를 뺀 메시 이름}` 이 아니면 그 이름으로 바꾼다 (4.1.1).
이 단계는 애님 블루프린트를 만들지 않는 메시에도 한다.
새로 들여온 메시의 피직스 에셋은 에디터가 붙인 기본 이름(`SK_…_PhysicsAsset`)으로 남아 있기 때문이다.

## 2. 오더의 인자

| 인자 | 필수 | 형식 · 예 | 비고 |
|------|------|-----------|------|
| 아바타 | 필수 | `CHN` | `/Game/MANU/Character/` 바로 아래 폴더 이름 |
| 세트 번호 | 필수 | `010번` → `Set010` | 항상 세 자리로 0 을 채운다 (지정) |
| 리그 버전 | 선택 | `v001` · `1` | 숫자만 적으면 세 자리로 채운다 (`1` = `v001`, 지정). 생략하면 세트의 `Rig/` 아래 가장 높은 버전 (가정) **[Q5]** |
| 트위스트 세팅 | 선택 | 파츠 목록 | 생략 = 대상 없음 |
| RBF 세팅 | 선택 | 파츠 목록 | 생략 = 대상 없음 |
| 컨트롤릭 세팅 | 선택 | 파츠 목록 + 파츠별 개수 | 개수 기본 1 (지정) |
| 카와이 세팅 | 선택 | 파츠 목록 | 생략 = 대상 없음 |
| 피직스에셋 세팅 | 선택 | 파츠 목록 + 파츠별 개수 | 개수 기본 1 (지정) |
| 애님 블루프린트 제외 | 선택 | 파츠 목록 | 여기 적힌 메시는 애님 블루프린트를 만들지 않는다 (지정, 2026-12-18). 생략 = 제외 없음 |

- **카와이 세팅과 피직스에셋 세팅은 애님 블루프린트를 만들지 말지도 정한다** — 두 세팅 어느 쪽의 대상도 아닌 메시는 만들지 않는다 (4.1)
- `애님 블루프린트 제외` 는 `애님블푸 제외` · `ABP 제외` 라고 적어도 같은 인자다. 세팅이 아니므로 개수는 뜻이 없다

### 2.1 파츠 목록 읽는 법

- `모든 스켈레탈 메시` · `전부` · `모두` → 대상 폴더 **바로 아래**의 `SK_*` 전부. 하위 폴더(`JP__Test`, `Utility` 등)의 메시는 제외한다 (가정)
- 한국어 파츠 이름 → 에셋 이름의 파츠 토큰 (지정)

  | 한국어 | 토큰 |
  |--------|------|
  | 상의 | `Top` |
  | 하의 · 바지 | `Pants` |
  | 신발 | `Shoes` |
  | 액세서리 | `Accessory` |

  표에 없는 파츠 이름이 나오면 추측하지 않고 묻는다. 답을 받으면 이 표에 추가한다
- **개수**: 파츠 이름 뒤에 `N개` 를 붙인다 — `신발 3개, 상의 5개`. 개수가 없으면 1개다 (지정).
  개수는 컨트롤릭 · 피직스에셋 세팅에서만 뜻이 있다. 2개 이상일 때의 에셋 이름 규칙은 3장 **[Q3]**
- 오더에 적힌 파츠의 `SK_` 가 폴더에 없으면 **쓰기 전에** 멈추고 알린다
- **메시가 하위 폴더에만 있을 때** (대상 폴더 바로 아래에 `SK_` 가 하나도 없고 `Utility` 등에만 있다) 도 같은 경우다 — 하위 폴더의 메시를 대상으로 삼지 않고
  멈추고 알린다. 메시를 옮기는 것은 사용자가 한다 (2026-12-15 TBM Set011 V001: 메시 3개가 `Utility` 에 있었고, 사용자가 직접 옮긴 뒤 다시 오더하기로 했다)

### 2.2 대화 오더

```
CHN 세트 010번 디네이블 리깅 셋업해줘.
트위스트 세팅 - 모든 스켈레탈 메시
RBF 세팅 - 상의
컨트롤릭 세팅 - 신발, 상의
카와이 세팅 - 신발
피직스에셋 세팅 - 상의
애님 블루프린트 제외 - 없음
```

이 오더에서 하의(`Pants`)는 카와이 · 피직스에셋 어느 쪽의 대상도 아니므로 애님 블루프린트를 만들지 않는다 (6장).

### 2.3 엑셀 오더

파일: `{대상 폴더}/JP__Order/RIG_A000010_Order.xlsx`
(예: `C:\MANUSetup\MANUProject\Content\MANU\Character\CHN\Set010\Rig\V001\JP__Order\`)

빈 양식: `JUN/templates/RIG_A000010_Order.xlsx` — 이 파일을 `{대상 폴더}/JP__Order/` 에 **같은 이름으로 복사**해서 C열을 채운다.
템플릿 자체에는 값을 적지 않는다.
폴더 이름은 밑줄 **둘**인 `JP__Order` 가 맞다 (지정, 2026-12-15). 밑줄 하나인 `JP_Order` 는 틀린 이름이다 — 사용자가 그 경로를 직접 짚어 준 오더는 읽되, 이름이 다르다고 알린다.

첫 시트의 B열 = 이름, C열 = 값. 표 세 개가 위아래로 놓인다. E열은 작성 예와 안내이고 **읽지 않는다.**

| B열 | C열 |
|-----|-----|
| **항목** | **값** |
| 레시피 | RIG_A000010 |
| 아바타 | CHN |
| 세트 | Set010 |
| 버전 | v001 |
| | |
| **세팅** | **대상** |
| 트위스트 | 전부 |
| RBF | 상의 |
| 컨트롤릭 | 신발, 상의 |
| 카와이 | 신발 |
| 피직스 에셋 | 상의 |
| | |
| **제외** | **대상** |
| 애님 블루프린트 제외 | 없음 |

- **셀 위치가 아니라 B열의 글자로 판별한다.** 행이 밀리거나 순서가 바뀌어도 같은 오더다
- B열은 띄어쓰기를 무시하고 읽는다 (`피직스 에셋` = `피직스에셋`). 머리글 행(`항목`, `세팅`, `제외`)과 빈 행은 건너뛴다
- **`애님 블루프린트 제외`** (지정, 2026-12-18) — 대상 칸에 적힌 파츠의 메시는 애님 블루프린트를 만들지 않는다. 읽는 법은 세팅의 대상 칸과 같다
  (파츠 이름 · `전부` · `없음` · 빈 칸). B열은 `애님블푸 제외` · `ABP 제외` 도 같은 행으로 읽는다
  - 행이 없거나 비어 있거나 `없음` 이면 제외하는 메시가 없다. 그래도 카와이 · 피직스 에셋 어느 쪽의 대상도 아닌 메시는 만들지 않는다 (4.1)
  - 제외에 적힌 메시가 카와이 · 피직스 에셋의 대상이어도 **만들지 않는다** (조건 중 하나라도 해당하면 만들지 않는다 — 지정). 실행 계획 표에 그 사실을 적는다
  - 2026-12-18 전에 만든 오더 엑셀에는 이 행이 없다. 없는 것은 제외 없음이다
  - **`{파츠} 빼고 제외`** = 그 파츠를 뺀 **나머지 메시 전부**를 제외한다 (지정, 2026-12-30 — 예: `Accessory 빼고 제외` 는 Pants · Shoes · Top 을 제외한다).
    파츠는 여럿을 적을 수 있다 (`상의, 신발 빼고 제외`) (가정)
- 대상 칸의 파츠 이름은 한국어 이름(2.1)뿐 아니라 **토큰을 그대로**(`Accessory` · `Top` 등) 적어도 같은 파츠다 (관찰: 2026-12-30 DHA Set012 오더가 `Accessory` 로 적혀 있었다)
- `레시피` 값이 이 레시피의 ID 가 아니면 실행하지 않는다
- `세트` 는 `Set010` · `010` · `10` 을 모두 `Set010` 으로 읽는다. `버전` 은 대소문자를 가리지 않고, 숫자만 적으면 세 자리 버전이다 — `1` = `v001` (지정)
- 엑셀의 아바타 · 세트 · 버전이 **엑셀이 놓인 폴더 경로와 다르면** 멈추고 알린다 (가정)
- 세팅 행이 없거나 대상이 비어 있으면 그 세팅은 대상 없음이다. 대상 칸에 **`없음`** 이라고 적어도 대상 없음이다 (지정)
- 대상 칸에 **`업음`** 이라고 적혀 있으면 `없음` 의 오타다 — `없음` 으로 읽고, **오더 엑셀의 그 칸을 `없음` 으로 고쳐 저장한다** (지정, 2026-12-16).
  고친 칸은 결과 보고에 적는다. 대화 오더에 나온 `업음` 도 `없음` 으로 읽는다
- 대상 칸의 글자가 파츠 이름도 `전부` 도 `없음` 도 아니면(`업음` 이외의 오타 포함) 추측하지 않고 묻는다
- 개수는 대상 칸에 그대로 적는다 — `신발 3개, 상의 5개`

> 2026-12-15 에 이 형식으로 정리했다. 그 전의 형식(B2:B5 에 값만, B10 부터 세팅)도 B열 글자로 읽으면 같은 뜻이다.

## 3. 경로와 이름 규칙

`{아바타}`=`CHN`, `{세트}`=`Set010`, `{파츠}`=`Top`, `{버전}`=`v001` 로 예를 든다.

| 대상 | 규칙 | 예 |
|------|------|-----|
| 대상 폴더 | `/Game/MANU/Character/{아바타}/{세트}/Rig/{버전 폴더}` | `/Game/MANU/Character/CHN/Set010/Rig/V001` |
| 대상 메시 | 대상 폴더 바로 아래 `SK_MANU_CH_{아바타}_{세트}_{파츠}_{버전}` | `SK_MANU_CH_CHN_Set010_Top_v001` |
| 애님 블루프린트 | 메시 이름의 `SK_` 를 `ABP_` 로 바꾼다. 메시와 같은 폴더 (지정) | `ABP_MANU_CH_CHN_Set010_Top_v001` |
| 메시의 피직스 에셋 | 메시 이름의 `SK_` 를 `PHY_` 로 바꾼다 (지정, 2026-12-17). 폴더는 옮기지 않는다 — 4.1.1 | `PHY_MANU_CH_CHN_Set010_Top_v001` |
| 새 컨트롤릭 | `CTR_MANU_CH_{아바타}_{세트}_{파츠}_{버전}`, `{대상 폴더}/Utility` (지정) | `Utility/CTR_MANU_CH_CHN_Set010_Top_v001` |
| 새 피직스 에셋 | `PHY_MANU_CH_{아바타}_{세트}_{파츠}_Tmp_{버전}`, 메시와 같은 폴더 (지정) | `PHY_MANU_CH_CHN_Set010_Top_Tmp_v001` |
| 아바타 기본 리그 | `/Game/MANU/Character/{아바타}/Basic/Rig/{버전 폴더}` | `/Game/MANU/Character/CHN/Basic/Rig/v006` |

- **메시의 피직스 에셋**(메시의 Physics Asset 칸에 지정된 것)과 **새 피직스 에셋**(피직스에셋 세팅이 RigidBody 노드용으로 따로 만드는 것, 4.6)은 다른 에셋이다.
  앞의 것은 이름만 바로잡고, 뒤의 것은 `Tmp` 를 붙여 새로 만든다
- 피직스 에셋의 `Tmp` 는 임시 이름이다. 사용자가 나중에 용도에 맞게 손으로 바꾼다 (지정 — 기준 결과물의 `..._Top_String_v001` 이 그렇게 바뀐 예)
- **버전 폴더는 대소문자가 섞여 있다** (관찰: `V005`, `v006`). `V` 또는 `v` + 숫자 세 자리인 폴더만 버전으로 보고 숫자로 비교한다.
  `V03`, `hairPhyTest_v01` 같은 폴더는 버전이 아니다
- 에셋 이름 끝의 버전은 **메시 이름에 붙은 표기를 그대로** 쓴다 (관찰: 폴더는 `V001`, 에셋은 `v001`)
- **2개 이상 만들 때의 이름은 아직 정해지지 않았다** **[Q3]**. 정해질 때까지 2개 이상인 오더는 쓰기 전에 멈추고 묻는다

## 4. 실행 절차

### 4.0 쓰기 전 점검 (읽기 전용)

1. 오더를 해석해 대상 폴더와 대상 메시 목록을 확정한다
1a. 메시마다 **애님 블루프린트를 만들지 말지** 정한다 (4.1) — 만들지 않는 메시와 그 이유(제외에 적힘 / 카와이 · 피직스에셋 대상 아님)를 적어 둔다.
    아래 2 · 4 는 **만드는 메시**에 대해서만 한다. 3 은 모든 메시에 대해 한다
2. 트위스트 컨트롤릭과 RBF 원본 애님 블루프린트를 찾는다 (4.2, 4.3) — 만드는 메시 가운데 그 세팅의 대상이 있을 때만
3. 대상 폴더의 메시마다 **적용되어 있는 피직스 에셋**을 읽고, 이름을 바꿀 것과 바꿀 이름을 계산한다 (4.1.1)
4. 만들 에셋 이름을 전부 계산하고, **같은 이름이 이미 있는지** 확인한다
5. 아래 중 하나라도 걸리면 **아무것도 쓰지 않고** 알린다
   - 같은 이름의 에셋이 이미 있다 → **어떤 에셋이 이미 있는지 전부** 알린다 (지정). 덮어쓰지 않는다
   - 오더에 적힌 파츠의 메시가 없다
   - 트위스트 컨트롤릭 또는 RBF 원본을 찾지 못했다
   - 피직스 에셋의 이름을 바꿀 수 없는 경우다 (4.1.1 의 "멈추고 알리는 경우")
6. 문제가 없으면 **실행 계획 표**(메시별 노드 구성, **애님 블루프린트를 만들지 않는 메시와 이유**, 이름을 바꿀 피직스 에셋의 원래 이름 → 새 이름, 새 에셋 이름, 참조할 원본, 가정으로 처리하는 것)를 보여 주고 진행한다
   - 만드는 메시가 하나도 없어도 멈추지 않는다 — 4.1.1 만 하고, 결과 보고에 애님 블루프린트 `(0)` 과 메시별 이유를 적는다

> 이미 있는 에셋만 건너뛰고 나머지를 만드는 동작은 정해지지 않았다. 사용자가 그렇게 하라고 하면 그때 한다 **[Q4]**

### 4.1 애님 블루프린트 — 만들지 않는 조건에 걸리지 않는 스켈레탈 메시 (지정, 2026-12-18)

**대상 폴더의 모든 `SK_`** 를 보되, 아래 조건 중 **하나라도** 해당하는 메시는 애님 블루프린트를 만들지 않는다.

| # | 만들지 않는 조건 | 판별 |
|---|------------------|------|
| 1 | 만들지 말라고 오더에 적은 메시 | 오더의 `애님 블루프린트 제외` 에 그 파츠가 있다 (2장, 2.3) |
| 2 | Kawaii Physics 노드도 RigidBody 노드도 쓰지 않도록 오더가 내려진 메시 | **카와이 세팅의 대상이 아니고, 피직스에셋 세팅의 대상도 아니다** |

- 조건 2 는 둘 다 쓰지 않을 때만 해당한다. **카와이 · 피직스에셋 중 하나라도 대상이면 만든다** (조건 1 에 걸리지 않는 한)
- 트위스트 · RBF · 컨트롤릭 세팅은 만들지 말지를 정하지 않는다. 그 세팅의 대상이어도 카와이 · 피직스에셋 대상이 아니면 만들지 않는다
  (예: 트위스트만 대상인 메시 — 2026-12-17 까지는 `Copy Pose ─▶ 트위스트 ─▶ Output` 으로 만들었고, 이제는 만들지 않는다)
- 조건 1 과 카와이 · 피직스에셋 대상이 겹치면 만들지 않는다. 실행 계획 표에 "제외에 적혀 있어 카와이 / 피직스에셋 세팅을 적용하지 않는다" 고 적는다
- **만들지 않는 메시에 적힌 세팅은 적용하지 않는다** (가정) **[Q19]** — 그 메시용 컨트롤릭 에셋(4.4)과 새 피직스 에셋(4.6)도 만들지 않는다.
  멈추지 않고, 실행 계획 표와 결과 보고의 "만들지 않은 애님 블루프린트" 에 메시 · 이유 · 적용하지 않은 세팅을 적는다
- **만들지 않는 메시에 같은 이름의 애님 블루프린트가 이미 있어도 건드리지 않는다** (가정) **[Q20]** — 지우지도 고치지도 않고, 결과 보고에 "이미 있음" 으로 적는다.
  4.0 의 "같은 이름이 이미 있다" 는 **만들 에셋**에만 해당한다
- 만들지 않는 메시에도 4.1.1(피직스 에셋 이름)은 한다

아래는 **만드는 메시**에 대한 규칙이다.

- 대상 스켈레톤 = 그 메시의 스켈레톤 (관찰: Set010 은 세 메시가 `SKEL_MANU_CH_CHN_Set010_v001` 하나를 공유)
- **프리뷰 메시 = 그 애님 블루프린트의 메시** (지정, 2026-12-15) — Pants 의 애님 블루프린트는 `SK_…_Pants_…`, Shoes 는 `SK_…_Shoes_…`.
  지정하지 않으면 스켈레톤의 기본 메시(세트가 스켈레톤 하나를 공유하면 전부 같은 메시)로 보이므로 **반드시 지정한다**
  - 프리뷰 메시는 **만들 때만** 지정된다 — `create_anim_blueprint` 의 `preview_mesh` 인자 (8장). 만든 뒤에는 MCP 로 바꿀 수 없다
  - 레이어가 든 애님 블루프린트(`create_anim_blueprint_from_template`)에는 지정할 수단이 없다. 그 메시가 스켈레톤의 기본 프리뷰 메시가
    아니면 **쓰기 전에 알리고**, 만든 뒤 결과 보고에 "프리뷰 메시를 손으로 지정해야 하는 에셋" 으로 적는다
    - **이 한계는 받아들여진 결과가 아니다** (지정, 2026-12-30 — DHA Set012 의 `ABP_…_Accessory_v001` 이 `SK_…_Top_v001` 로 보였고, 사용자가
      `SK_…_Accessory_v001` 이어야 한다고 짚었다). 2026-12-18 부터 만드는 애님 블루프린트는 대개 `KWI` 레이어가 들어 이 경우에 해당한다.
      해당하는 오더는 **만들기 전에** 사용자에게 짚고 어떻게 할지 정한다 (가정). 근본 해결은 템플릿 생성 툴이 프리뷰 메시를 받게 하는 것이다 (JUN_UE `A00550_recipe_toolset` — 미구현)
  - 지정 결과는 저장 뒤 에셋 레지스트리 태그 `PreviewSkeletalMesh` 로 확인한다 (`AssetTools.get_asset_tags`)
  - **이미 만든 애님 블루프린트의 프리뷰 메시를 바로잡을 때**는 지우고 다시 만든다 — 참조하는 에셋이 없는지(`get_referencers`) 먼저 확인하고,
    기존 노드의 `node` 속성과 연결을 읽어 둔 뒤 `delete` → `create_anim_blueprint(preview_mesh=…)` → 노드 · 연결을 그대로 다시 만든다 (2026-12-15 SIN Set011 Pants · Shoes)
- AnimGraph 의 첫 노드는 **Copy Pose From Mesh**, **Use Attached Parent = 체크** (지정)
  — **언제나** 이 노드를 먼저 만들고 체인의 맨 앞에 잇는다. 메인 AnimGraph 에 입력 포즈(Input Pose) 노드는 만들지 않는다
  (기준 결과물 Top 은 Copy Pose 대신 입력 포즈가 이어져 있는데, 사용자가 시험 중인 상태라 따르지 않는다)
- `Copy Pose From Mesh ─▶ Output Pose` 로 바로 끝나는 애님 블루프린트는 만들지 않는다 — 세팅이 하나도 없는 메시는 조건 2 에 걸린다

### 4.1.1 메시의 피직스 에셋 이름 — 대상 폴더의 모든 스켈레탈 메시 (지정, 2026-12-17)

세팅 대상 여부와 관계없이 **대상 폴더의 모든 `SK_`** 에 대해 본다. 피직스에셋 세팅(4.6)과는 별개의 단계이고, 오더에 그 세팅이 없어도 한다.
애님 블루프린트를 만들지 않는 메시(4.1)에도 한다.

1. 메시에 **적용되어 있는 피직스 에셋**(메시의 Physics Asset 칸)을 읽는다
2. 적용된 것이 없으면 그 메시는 건너뛴다. 새로 만들지 않는다
3. 이름이 `PHY_{SK_ 를 뺀 메시 이름}` 이면 그대로 둔다
4. 아니면 **그 이름으로 바꾼다.** 폴더는 그대로 두고 이름만 바꾼다 —
   `SK_MANU_CH_DHA_Set011_Top_v001_PhysicsAsset` → `PHY_MANU_CH_DHA_Set011_Top_v001`
5. 바꾼 뒤 메시의 Physics Asset 칸이 새 이름의 에셋을 가리키는지 다시 읽어 확인하고, 피직스 에셋과 메시를 저장한다

- 이름 규칙의 근거 (관찰, 2026-12-17 — `MANUProject/Content/MANU/Character` 의 파일 이름 대조): 리그 폴더의 `SK_` 141개가 같은 폴더에 `PHY_{SK_ 를 뺀 이름}` 을 두고 있다.
  Set009 · Set010 · Set011 의 다섯 아바타(CHN · DHA · LUN · SIN · TBM)는 대상 폴더 바로 아래 메시가 전부 그렇고, `DHA/Set011/Rig/V001` 의 셋만 기본 이름
  `SK_…_PhysicsAsset` 으로 남아 있었다. 짝이 없는 메시는 대부분 피직스 에셋이 없는 것(`Set003`, `…_FurShell`, `JP__Test` 의 합친 메시)이다
- 버전 표기는 메시 이름의 것을 그대로 쓴다 (3장) — 메시가 `…_V001` 이면 피직스 에셋도 `…_V001`
- **이 단계는 4.6 보다 먼저 한다.** 4.6 의 `CreateFromMesh` 가 새 에셋을 `{메시}_PhysicsAsset` 이라는 이름으로 만들기 때문에,
  메시의 피직스 에셋이 그 기본 이름으로 남아 있으면 이름이 겹친다
- 이 레시피가 바꾸는 것은 **이름뿐**이다. 바디 · 컨스트레인트와 메시의 Physics Asset 지정은 건드리지 않는다

**멈추고 알리는 경우** (4.0 에서 확인한다 — 아무것도 쓰지 않는다)

- 바꿀 이름의 에셋이 **이미 있고**, 그것이 그 메시에 적용된 에셋이 아니다 (덮어쓰지 않는다 — 4.0 의 "같은 이름이 이미 있다" 와 같다)
- 적용된 피직스 에셋이 **대상 폴더 바로 아래에 있지 않다** (다른 세트 · 아바타 기본 리그 · 하위 폴더의 에셋) (가정) **[Q17]**
- 피직스 에셋 하나가 **여러 메시에 적용되어 있다** — 어느 메시의 이름을 따를지 정해지지 않았다 (가정) **[Q17]**

이름을 바꾸면 호스트의 작업 폴더에서는 `.uasset` 파일 하나가 사라지고 다른 이름으로 생긴다. 호스트의 버전 관리(SVN)에는 손대지 않는다 (4.8).
이름을 바꾼 자리에 **리디렉터는 남지 않았다** (관찰, 2026-12-17 DHA Set011 — 옛 이름은 `exists` 가 거짓이고 `.uasset` 파일도 없다. 메시의 참조는 `move` 가 함께 고쳤다).
참조하는 에셋이 메시 하나뿐일 때의 결과다. 다른 에셋도 참조하고 있으면 바꾼 뒤 옛 이름이 남았는지 다시 확인하고, 남았으면 지우지 않고 알린다.

### 4.2 트위스트 세팅 (지정)

Copy Pose From Mesh 바로 다음에 Control Rig 노드를 놓고, 아바타 기본 리그의 트위스트 컨트롤릭을 지정한다.

- 찾는 곳: `/Game/MANU/Character/{아바타}/Basic/Rig/{버전 폴더}/Utility`
- 찾는 것: **이름에 `Twist` 가 들어간 컨트롤릭 에셋** (대소문자 무시). 이름 형식은 아바타마다 달라서 정확한 이름으로 찾지 않는다
  (관찰: `..._Basic_v006_Twist`, `..._Basic_Twist_v006`, `..._Basic_Twist_002`, `..._Basic_Twist`)
- **가장 높은 버전부터** 찾고, 없으면 한 단계 낮은 버전으로 내려가며 반복한다
- 끝까지 없으면 **찾지 못했다고 알리고 멈춘다**
- 한 폴더에 해당하는 에셋이 둘 이상이면 후보를 보여 주고 묻는다 (가정)
- 현재 CHN 의 답: `/Game/MANU/Character/CHN/Basic/Rig/v006/Utility/CTR_MANU_CH_CHN_Basic_v006_Twist`

### 4.3 RBF 세팅 (지정)

트위스트 다음에 연결한다.

1. 원본: `/Game/MANU/Character/{아바타}/Basic/Rig/{가장 높은 버전}/ABP_MANU_CH_{아바타}_Basic_{버전}` 의 애니메이션 레이어 **`RBF`**
   - 현재 CHN 의 답: `/Game/MANU/Character/CHN/Basic/Rig/v006/ABP_MANU_CH_CHN_Basic_v006`
   - 가장 높은 버전에 이 애님 블루프린트나 `RBF` 레이어가 없을 때의 처리는 정해지지 않았다. 멈추고 알린다 **[Q9]**
2. 그 레이어 안의 **RBF 관련 노드를 전부 복사**한다 (관찰: Pose Driver 노드 6개 — clavicle · upperarm · lowerarm 좌우)
3. 새 애님 블루프린트에 애니메이션 레이어 **`RBF`** 를 새로 만들고 붙여 넣는다
4. 레이어의 입력 포즈 ─▶ 붙여 넣은 노드들 ─▶ 레이어의 출력 포즈를 원본과 같은 순서로 잇는다
5. 메인 AnimGraph 에 `RBF` 레이어 노드(Linked Anim Layer)를 놓고 트위스트 다음에 잇는다

- Pose Driver 가 쓰는 포즈 에셋(`Basic/Rig/{버전}/Utility/RBFData/PA_*_UERBFSolver`)은 **복사하지 않고 원본 경로를 그대로 참조**한다 (관찰)
- 원본 레이어의 입력 포즈 이름은 `InPose_RBF` 다. 새 레이어도 같은 이름을 쓴다 (관찰: 기준 결과물 Top 의 `RBF` 레이어가 그렇다)
- 레이어 안의 순서 (관찰 — 원본과 기준 결과물이 같다):
  입력 포즈 ─▶ `clavicle_l` ─▶ `clavicle_r` ─▶ `lowerarm_l` ─▶ `lowerarm_r` ─▶ `upperarm_l` ─▶ `upperarm_r` ─▶ 출력 포즈

### 4.4 컨트롤릭 세팅 (지정)

RBF 다음에 **빈 Control Rig 노드**를 오더의 개수만큼 직렬로 잇는다. 기본 1개.

1. 그 메시용 컨트롤릭 에셋을 새로 만든다. **콘텐츠 브라우저에서 그 스켈레탈 메시를 우클릭해 컨트롤릭을 만든 것과 같은 결과**여야 한다 (지정)
   — 메시의 본 계층이 들어 있고, 그래프에는 노드가 하나도 없다
2. 이름을 3장 규칙으로 바꾸고 `{대상 폴더}/Utility` 로 옮긴다. `Utility` 폴더가 없으면 만든다
3. 새 Control Rig 노드에 그 에셋을 지정한다

### 4.5 카와이 세팅 (지정)

컨트롤릭 다음에 연결한다. Kawaii Physics 노드를 모아 둘 **빈 애니메이션 레이어 `KWI`** 를 만드는 세팅이다.

1. 새 애님 블루프린트에 애니메이션 레이어 **`KWI`** 를 만든다. 안에 Kawaii Physics 노드는 넣지 않는다 (사용자가 나중에 손으로 넣는다)
2. 메인 AnimGraph 에 `KWI` 레이어 노드(Linked Anim Layer)를 놓고 컨트롤릭 다음에 잇는다

- 레이어 안에서 **입력 포즈를 출력 포즈에 바로 잇는다** (가정) — 잇지 않으면 레이어가 포즈를 통과시키지 않아 메시가 기본 포즈가 된다 **[Q15]**. 템플릿으로 만든 레이어는 둘이 이어져 있지 않으므로 `connect_pins` 로 직접 잇는다 (8장)
- 입력 포즈 이름은 `InPose_KWI` (관찰: 기준 결과물 Shoes 의 `KWI` 레이어)

### 4.6 피직스에셋 세팅 (지정)

카와이 다음에 **빈 RigidBody 노드**를 오더의 개수만큼 직렬로 잇는다. 기본 1개.

1. 그 메시용 피직스 에셋을 새로 만든다 — 이름과 위치는 3장
2. RigidBody 노드의 **Override Physics Asset** 에 그 에셋을 지정한다 (관찰: 기준 결과물의 Top 이 `PHY_..._Top_String_v001` 을 이렇게 쓴다)
3. 메시에 원래 붙어 있던 피직스 에셋(`PHY_..._{파츠}_{버전}`)과 메시의 피직스 에셋 설정은 이 세팅에서 건드리지 않는다 (가정).
   그 에셋의 이름은 4.1.1 에서 이미 바로잡혀 있다

- 새 피직스 에셋에는 **툴이 자동으로 만든 바디 · 컨스트레인트를 그대로 둔다** (지정, 2026-12-30 — Q11 의 답). 비우지 않는다
- RigidBody 는 컴포넌트 공간 노드다. **Local To Component ─▶ RigidBody ─▶ Component To Local** 로 감싼다 (관찰: 기준 결과물 Top)
- RigidBody 의 Simulation Space 는 `ComponentSpace` 다 (관찰)

### 4.7 노드 코멘트 (지정, 2026-12-15)

메인 AnimGraph 에 세팅의 노드를 만들면 **그 노드 위에 코멘트를 단다.** 코멘트 글자는 세팅마다 정해져 있다.

| 세팅 | 코멘트를 다는 노드 (메인 AnimGraph) | 코멘트 글자 |
|------|-------------------------------------|-------------|
| 트위스트 | 트위스트 Control Rig 노드 | `Twist` |
| RBF | `RBF` 레이어 노드 (Linked Anim Layer) | `RBF` |
| 카와이 | `KWI` 레이어 노드 (Linked Anim Layer) | `KWI` |
| 컨트롤릭 | — | 없음 (달지 않는다) |
| 피직스에셋 | — | 없음 (달지 않는다) |

- 코멘트는 **제목만 있고 내용은 없다** (지정) — 제목 줄만 보이는 코멘트 노드를 노드 위에 놓는다. 노드를 감싸지 않고, 코멘트 안에 든 노드도 없다
- 코멘트의 자리와 크기 (가정): 왼쪽 끝 = 노드의 왼쪽 끝, 폭 = 노드의 폭, 높이 = 40(제목 줄), 코멘트 아래와 노드 위 사이 = 20.
  `JunRecipeToolset.add_node_comment` 가 이 값으로 만든다 (8장). 색 · 글꼴은 에디터 기본값
- 표에 없는 노드(Copy Pose From Mesh, Output Pose, 컨트롤릭 세팅의 Control Rig, Local To Component · RigidBody · Component To Local)와
  레이어 그래프 안의 노드(Pose Driver, 입력 포즈)에는 달지 않는다
- 노드의 **자리를 정한 뒤에** 단다. 코멘트는 노드를 따라 움직이지 않으므로, 노드를 옮겼으면 코멘트를 지우고 다시 단다
- 같은 글자의 코멘트가 그 그래프에 이미 있으면 다시 달지 않는다 (`add_node_comment` 가 거부한다)
- **이미 만든 애님 블루프린트에 코멘트만 달 때**: 메인 AnimGraph 의 노드를 읽어 표의 노드를 찾고(`find_nodes`), `list_graph_comments` 로 이미 있는 코멘트를 확인한 뒤
  없는 것만 단다 → 컴파일 → 저장. 노드 · 연결은 건드리지 않는다

### 4.8 마무리 (지정)

1. 별도 지시가 없으면 마지막 노드를 **Output Pose** 에 잇는다
2. 새 애님 블루프린트를 전부 컴파일하고, 오류가 있으면 보고에 적는다
3. 새로 만든 에셋을 전부 저장한다
4. **새로 생긴 에셋을 종류별로 보고한다** (5장)

호스트의 버전 관리(SVN)에 add / commit 하지 않는다. 사용자가 따로 요청할 때만 한다.

## 5. 결과 보고 형식

```
RIG_A000010 디네이블 리깅 셋업 — CHN Set010 V001

애님 블루프린트 (2)
  /Game/MANU/Character/CHN/Set010/Rig/V001/ABP_MANU_CH_CHN_Set010_Shoes_v001   트위스트 → 컨트롤릭 → 카와이
  /Game/.../ABP_MANU_CH_CHN_Set010_Top_v001                                    트위스트 → RBF → 컨트롤릭 → 피직스
만들지 않은 애님 블루프린트 (1)
  SK_MANU_CH_CHN_Set010_Pants_v001   카와이 · 피직스에셋 대상 아님 — 적용하지 않은 세팅: 트위스트
컨트롤릭 (2)
  /Game/.../Utility/CTR_MANU_CH_CHN_Set010_Shoes_v001
  /Game/.../Utility/CTR_MANU_CH_CHN_Set010_Top_v001
피직스 에셋 (1)
  /Game/.../PHY_MANU_CH_CHN_Set010_Top_Tmp_v001
이름을 바꾼 피직스 에셋 (1)
  /Game/.../SK_MANU_CH_CHN_Set010_Top_v001_PhysicsAsset  →  PHY_MANU_CH_CHN_Set010_Top_v001

참조한 원본
  트위스트  /Game/MANU/Character/CHN/Basic/Rig/v006/Utility/CTR_MANU_CH_CHN_Basic_v006_Twist
  RBF       /Game/MANU/Character/CHN/Basic/Rig/v006/ABP_MANU_CH_CHN_Basic_v006 (레이어 RBF)

컴파일 · 저장 결과, 단 코멘트(에셋별 글자), 건너뛴 것, 가정으로 처리한 것
```

"이름을 바꾼 피직스 에셋" 은 바꾼 것이 없으면 `(0)` 으로 적는다. 피직스 에셋이 적용되어 있지 않아 건너뛴 메시는 "건너뛴 것" 에 적는다.

"만들지 않은 애님 블루프린트" 는 메시마다 **이유**를 적는다 — `제외에 적힘` 또는 `카와이 · 피직스에셋 대상 아님` (둘 다면 둘 다).
그 메시에 적혀 있었지만 적용하지 않은 세팅이 있으면 함께 적고, 같은 이름의 애님 블루프린트가 이미 있으면 `이미 있음 (건드리지 않음)` 을 붙인다 (4.1). 없으면 `(0)`.

## 6. 예시 — 2.2 의 오더를 그대로 실행했을 때

| 메시 | 노드 연결 | 새 에셋 |
|------|----------|---------|
| `SK_..._Pants_v001` | **만들지 않는다** — 카와이 · 피직스에셋 대상이 아니다 (4.1 조건 2). 트위스트 세팅은 적용하지 않는다 | 없음 |
| `SK_..._Shoes_v001` | Copy Pose ─▶ 트위스트 ─▶ 컨트롤릭 ─▶ KWI ─▶ Output | ABP, CTR |
| `SK_..._Top_v001` | Copy Pose ─▶ 트위스트 ─▶ RBF ─▶ 컨트롤릭 ─▶ RigidBody ─▶ Output | ABP, CTR, PHY |

코멘트(4.7): Shoes = `Twist`, `KWI` · Top = `Twist`, `RBF`. 컨트롤릭 · RigidBody 노드에는 달지 않는다.

같은 오더에 `애님 블루프린트 제외 - 신발` 이 더해지면 Shoes 도 만들지 않고(조건 1 — 카와이 대상이어도), Top 만 만든다.
세 메시의 피직스 에셋 이름(4.1.1)은 어느 경우에나 본다.

## 7. 이 레시피가 하지 않는 것

- Kawaii Physics 노드 자체와 그 설정, `Utility/Data_Physics/DA_*` 데이터 에셋 — `KWI` 레이어만 만들고 내용은 사용자가 채운다
- 새 컨트롤릭 · 피직스 에셋의 **내용** 작성 (빈 상태로 만들기만 한다)
- 메시의 피직스 에셋의 **내용**(바디 · 컨스트레인트) 수정, 피직스 에셋이 없는 메시에 새로 만들어 붙이기 — 이름만 바로잡는다 (4.1.1)
- 대상 폴더 밖의 피직스 에셋 이름 정리 — 오더의 대상 폴더만 본다
- 만들지 않는 조건(4.1)에 걸리는 메시의 **이미 있는 애님 블루프린트**를 지우거나 고치는 일 — 새로 만들지 않을 뿐이다 **[Q20]**.
  2026-12-17 까지의 실행으로 만든 애님 블루프린트(트위스트 · RBF 만 든 것)도 그대로 둔다
- 메시의 Post Process Anim Blueprint 지정, 캐릭터 블루프린트(`BP_MANU_CH_{아바타}`) · 데이터 에셋(`DA_`)에 새 애님 블루프린트 연결 **[Q13]**

## 8. 실행 수단 — JUN 플러그인의 툴셋으로 레이어까지 만든다

Unreal MCP (`unreal-mcp`, `http://127.0.0.1:8000/mcp`) 로 실행한다. 연결 절차는 `MANUProject/Docs/Development/VFX_MCPWorkflow.md` 1~2장.
MCP 서버에 닿지 않으면 실행하지 않고 그 사실을 알린다.

**이 레시피는 KawaiiPhysics 플러그인 없이도 실행되어야 한다 (지정, 2026-12-15).** 레시피는 Kawaii Physics 노드를 만들지 않으므로(7장)
실행 수단도 그 플러그인의 툴에 기대지 않는다. 엔진 기본 툴셋과 JUN 플러그인의 툴만 쓴다.
2026-12-15 시험 때 빌려 쓴 `KawaiiPhysicsToolset` 의 툴(생성 · 컴파일)은 JUN 플러그인의 툴셋 `JunRecipeToolset` 과 엔진 기본 툴로 바꿨다.
경로와 이름 규칙(3장)은 MANU 프로젝트의 것을 그대로 둔다 (지정).

2026-12-15 에 에디터(`MANU_JUN.uproject`)에 붙어 확인한 결과다. 읽기 전용 호출로 먼저 확인했고, 같은 날
`SIN/Set011/Rig/V001/JP__Test` 에서 **쓰기 시험**을 했다 (시험 내용은 `../docs/RIG_A000010_Review.md` D 장).
같은 날 앞서 엔진 툴셋 소스만 읽고 내린 판정("애님 블루프린트 생성 불가")은 틀렸다 — 프로젝트 플러그인의 툴셋에 생성 툴이 있었다.

| 단계 | 툴 | 판정 |
|------|-----|------|
| 에셋 찾기 · 폴더 생성 · 이름 변경 · 저장 | `AssetTools` (`find_assets` · `exists` · `create_folder` · `move` · `save_assets`) | `find_assets` · `exists` · `save_assets` **확인**. `create_folder` · `move` 는 미실행 |
| **애님 블루프린트 생성** — 레이어가 필요 없는 메시 | `JunRecipeToolset.create_anim_blueprint(folder_path, asset_name, skeleton, preview_mesh)` — `preview_mesh` 에 그 메시를 넘긴다 (4.1) | **쓰기 확인** (`preview_mesh` 포함 — 2026-12-15 SIN Set011 Pants · Shoes, 저장 뒤 태그 `PreviewSkeletalMesh` 가 그 메시). 컴파일 · 저장은 하지 않는다 |
| **메시의 피직스 에셋 이름 바꾸기** (4.1.1) | 읽기: `SkeletalMeshTools.get_physics_asset(mesh)` · 참조 확인: `AssetTools.get_referencers` · 바꾸기: `AssetTools.move(path, new_path)` (같은 폴더, 새 이름 — 둘 다 패키지 경로) · 확인: `get_physics_asset` 다시 읽기 + 옛 이름 · 새 이름 `exists` · 저장: `save_assets([새 피직스 에셋, 메시])` | **쓰기 확인** (2026-12-17 DHA Set011 — 셋). `move` 가 메시의 참조를 새 이름으로 고치고, 옛 이름에는 리디렉터가 남지 않았다. 메시도 함께 저장해야 참조가 디스크에 남는다 |
| AnimGraph 노드 생성 | `BlueprintTools.create_node` — `find_node_types` 가 AnimGraph 에서 아래 타입을 전부 돌려준다 | **쓰기 확인** (Copy Pose From Mesh · Control Rig · Pose Driver) |
| 노드 속성 설정 | `ObjectTools.set_properties` — `get_properties` 로 노드의 `node` 구조체가 읽힌다 | **쓰기 확인** — 값은 `{"node": {…}}` 로 감싼 JSON 문자열. 쓴 뒤 다시 읽어 같음을 확인했다 |
| **노드 코멘트** (4.7) | `JunRecipeToolset.add_node_comment(node, text)` — 노드 위에 제목만 있는 코멘트. 확인은 `list_graph_comments(graph)`, 지울 때는 `remove_graph_comment(graph, text)` | **쓰기 확인** (2026-12-15 SIN Set011 — `Twist` 3개 · `RBF` 1개, 컴파일 · 저장 뒤 `list_graph_comments` 로 다시 읽음). 엔진 기본 `BlueprintTools` 에는 코멘트 툴이 없고, 코멘트는 `find_nodes` · `delete_node` · `get_properties` 로 보이지 않는다. 코멘트의 위치는 다시 읽을 수 없다 (툴이 노드 위치에서 계산해 놓는다) |
| 핀 연결 | `BlueprintTools.connect_pins` — `get_node_infos` 로 핀과 연결이 읽힌다 | **쓰기 확인** — 핀은 `get_node_infos` 가 돌려주는 `pin_id` 를 그대로 넘긴다 |
| 빈 컨트롤릭 생성 + 메시 본 가져오기 | `ControlRigTools.create(path)` · `import_bones_from_asset(control_rig, skeletal_mesh)` | 툴 있음 (미실행) |
| 피직스 에셋 생성 | `PhysicsAssetToolset.CreateFromMesh(meshPath, bAssignToMesh)` — 바디 자동 생성, 이름 `{메시}_PhysicsAsset` → `move` 로 이름 변경 | 툴 있음 (미실행). 바디 0개로 만드는 툴은 없다 — `RemoveBody` 로 지워야 한다 **[Q11]** |
| 컴파일 | `BlueprintTools.compile_blueprint` (엔진 기본) | **쓰기 확인** — 오류가 없으면 `returnValue` 가 `null` 이고, 오류가 있으면 호출이 실패한다 |
| **애님 블루프린트 생성** — RBF · 카와이 대상인 메시 (레이어 포함) | `JunRecipeToolset``.create_anim_blueprint_from_template(folder_path, asset_name, skeleton, layers)` — `layers` 는 `["RBF"]` · `["KWI"]` · `["RBF", "KWI"]` 중 그 메시에 필요한 것 | **쓰기 확인** (`["RBF"]`). 레이어를 새로 만드는 엔진 함수는 없어서(`add_function_graph` 는 일반 함수 그래프), 빈 레이어가 든 템플릿을 복제하고 스켈레톤을 바꾼다. 남긴 레이어 안에는 입력 포즈(`InPose_RBF` · `InPose_KWI`)와 출력 노드가 있고 **서로 이어져 있지 않다**. **프리뷰 메시는 지정할 수 없다** — 스켈레톤의 기본 메시로 보인다 (4.1) |
| **RBF 노드 복사** | 복사 툴 없음. Pose Driver 노드를 `create_node` 로 만들고 원본 노드의 `node` 속성을 읽어 그대로 쓰는 방법 | **쓰기 확인** — 원본의 `node` 속성에서 `sourcePose` 만 빼고 그대로 쓰면 `poseTargets` 까지 전부 같게 옮겨진다 |

**AnimGraph 노드 타입 ID** (관찰 — `find_node_types`)

| 노드 | `type_id` |
|------|-----------|
| Copy Pose From Mesh | `Animation\|Misc.\|CopyPoseFromMesh` |
| Control Rig | `Misc.\|ControlRig` |
| RigidBody | `Animation\|Dynamics\|RigidBody` |
| Local To Component / Component To Local | `Animation\|ConvertSpaces\|LocalToComponent` · `Animation\|ConvertSpaces\|ComponentToLocal` |
| Pose Driver | `Animation\|Poses\|PoseDriver` |
| 레이어의 입력 포즈 | `Animation\|LinkedAnimGraphs\|InputPose` |
| 레이어 노드 (Linked Anim Layer) | `LinkedAnimLayers\|{레이어 이름}-LinkedAnimLayer` — 그 블루프린트에 레이어가 **이미 있을 때만** 나온다. 만든 뒤 `get_node_infos` 가 돌려주는 `type_id` 는 `Animation\|LinkedAnimGraphs\|{레이어 이름}` 이다 (4.7 에서 코멘트를 달 노드를 찾을 때 이 값으로 본다) |

**노드 속성 이름** (관찰 — `get_properties(instance=노드, properties=["node"])`)

| 설정 | `node` 구조체 안의 이름 | 기준 결과물의 값 |
|------|------------------------|-----------------|
| Use Attached Parent | `bUseAttachedParent` | `true` (세 메시 모두) |
| Control Rig Class | `controlRigAssetReference.blueprintRigClass` | `{컨트롤릭 에셋 경로}.{이름}_C` |
| Override Physics Asset | `overridePhysicsAsset` | `…/PHY_MANU_CH_CHN_Set010_Top_String_v001` |
| 레이어 노드의 레이어 | `layer` | `RBF` · `KWI` |
| 입력 포즈 이름 | `name` | `InPose_RBF` · `InPose_KWI` |
| Pose Driver | `sourceBones` · `poseTargets` · `rBFParams` · `driveSource` · `driveOutput` · `poseAsset` 등 | 원본에서 읽어 옮긴다 |

- 노드 경로는 `{블루프린트 경로}.{이름}:{그래프}.{노드 이름}` 이다 — 예 `…/ABP_X.ABP_X:AnimGraph.AnimGraphNode_ControlRig_0`
- `BlueprintTools.read_graph_dsl` 은 AnimGraph 에서 빈 문자열을 돌려준다. DSL(`write_graph_dsl`)로는 AnimGraph 를 다룰 수 없다
- `ProgrammaticToolset.execute_tool_script` 는 `json` · `datetime` · `re` · `time` · `copy` · `math` 만 허용한다. `unreal` 모듈은 쓸 수 없다
- `CreateFromMesh` 는 `bAssignToMesh = false` 로 부른다 — 메시의 피직스 에셋 설정을 건드리지 않기 위해서다 (4.6)

**`JunRecipeToolset` (JUN 플러그인 `A00550_recipe_toolset`, UE 5.8+)**

- MCP 에서 보이는 이름은 `jun_tools.tools.A00550_recipe_toolset.toolset.JunRecipeToolset` 이다. 툴 설명은 JUN_UE 저장소의 `Docs/Tools/A00550_RecipeToolset.md`
- **실행 전에 `list_toolsets` 로 이 툴셋이 있는지 확인한다.** 없으면 쓰지 않고 알린다 — JUN 플러그인이 없거나, 플러그인을 넣은 뒤 에디터를 재시작하지 않은 것이다
- 생성 툴 둘은 같은 경로에 에셋이 있으면 만들지 않고 오류를 낸다 (5장의 "알리고 멈춘다" 와 같은 방향)
- 코멘트 툴 셋(`add_node_comment` · `list_graph_comments` · `remove_graph_comment`)은 툴셋 v01.02(플러그인 v01.21)부터 있다. `describe_toolset` 에 보이지 않으면
  플러그인이 옛 버전이거나, 받은 뒤 에디터를 재시작하지 않은 것이다 — 쓰지 않고 알린다
- 레이어가 든 애님 블루프린트에서는 메인 AnimGraph 에 레이어 노드(`LinkedAnimLayers|{레이어}-LinkedAnimLayer`)를 만들 수 있다

**호출 순서** (2026-12-15 SIN Set011 실행에서 쓴 그대로)

1. 점검: `list_toolsets` 에 `JunRecipeToolset` · `exists` 로 대상 메시 / 만들 에셋 / 원본 · `find_assets(folder, "Twist", recursive=false)` · 원본의 `list_graphs` 에 `RBF`
   · 메시마다 `get_physics_asset` 과 그 에셋의 `get_referencers`, 바꿀 이름의 `exists` (4.1.1)
   - Git Bash 에서 스크립트 인자로 `/Game/…` 경로를 넘기면 `C:/Program Files/Git/Game/…` 으로 바뀐다. `MSYS_NO_PATHCONV=1` 을 붙이거나 경로를 스크립트 안에 둔다
1a. 피직스 에셋 이름 (4.1.1): 메시마다 `move(옛 경로, 새 경로)` → `exists` · `get_physics_asset` 로 확인 → `save_assets([새 피직스 에셋, 메시])`
2. 생성 — **만드는 메시만** (4.1. 만들지 않는 메시는 2 ~ 6 을 전부 건너뛴다): 레이어가 없으면 `create_anim_blueprint(…, preview_mesh=그 메시)`, 있으면 `create_anim_blueprint_from_template(layers=[…])`
3. 메인 AnimGraph: `create_node` 로 Copy Pose From Mesh → Control Rig → (레이어 노드) 를 만들고 `set_properties` 로
   `bUseAttachedParent` · `controlRigAssetReference.blueprintRigClass` 를 쓴 뒤, `get_node_infos` 의 `pin_id` 로 앞에서부터 `connect_pins`
   - 입력 핀 이름: Control Rig = `Source`, Output Pose = `Result`, Pose Driver = `SourcePose`. 레이어 노드는 만들면 `layer` 가 이미 들어 있다
   - 툴에 넘기는 에셋 · 그래프 · 노드 참조(`refPath`)는 `{패키지 경로}.{에셋 이름}` 꼴의 전체 오브젝트 경로다. 패키지 경로만 넘기면 `not a valid object path` 로 거부된다
     (`AssetTools` 의 `exists` · `find_assets` · `save_assets` · `get_asset_tags` 는 패키지 경로를 받는다)
4. RBF 레이어: 원본 레이어의 Pose Driver 마다 `get_properties(["node"])` → `sourcePose` 를 뺀 나머지를 새 Pose Driver 에 `set_properties`
   → 다시 읽어 원본과 같은지 비교 → `InPose_RBF` ─▶ 4.3 의 순서 ─▶ Output Pose 로 `connect_pins`
5. 코멘트(4.7): 메인 AnimGraph 의 `get_node_infos` 에서 `type_id` 가 `Misc.|ControlRig`(트위스트) · `Animation|LinkedAnimGraphs|RBF` · `…|KWI` 인 노드마다
   `add_node_comment(node, 글자)` — 먼저 `list_graph_comments` 로 이미 있는 글자는 건너뛴다. 컨트롤릭 세팅이 든 메시는 Control Rig 노드가 여럿이므로
   **Copy Pose From Mesh 바로 다음에 이어진 Control Rig** 만 트위스트다
6. `compile_blueprint` → 그래프를 다시 읽어 연결 · 코멘트(`list_graph_comments`) 확인 → `save_assets([새 에셋 경로…])`

**실행 도중 에디터나 PC 가 꺼졌을 때** (관찰, 2026-12-16 LUN Set011 — Shoes 의 `connect_pins` 도중 PC 가 꺼졌다)

- 저장(`save_assets`) 전에 만든 애님 블루프린트는 **디스크에 남지 않는다.** 대상 폴더에 `ABP_*.uasset` 이 없으면 처음부터 다시 실행하면 된다 —
  4.0 의 쓰기 전 점검을 그대로 다시 한다. 파일이 남은 메시가 있으면 4.0 의 "같은 이름이 이미 있다" 에 걸리므로 알리고 멈춘다
- 확인할 곳: `MANUProject/Saved/Crashes`(에디터 크래시 보고), `Saved/Logs/*-backup-*.log` 의 끝(마지막으로 부른 툴), `Saved/Autosaves/PackageRestoreData.json`(복원할 패키지)
- 에디터를 다시 켠 뒤 MCP 서버가 응답하는지 먼저 본다. 세션에 `unreal-mcp` 툴이 붙어 있지 않아도 서버가 살아 있으면
  `http://127.0.0.1:8000/mcp` 에 JSON-RPC(`initialize` → `tools/call` 의 `call_tool`)를 직접 보내 같은 툴을 부를 수 있다
- 메시 하나를 끝낼 때마다 컴파일 · 저장하면 다시 꺼져도 끝낸 것은 남는다 (2026-12-16 에는 그렇게 했다)

2026-12-15 에 SIN Set011 의 이미 만든 세 애님 블루프린트에는 5 → 6 만 실행했다 (4.7 의 "코멘트만 달 때"). 코멘트를 단 뒤 노드의 종류와 위치가 그대로임을 다시 읽어 확인했다.

**판정: 트위스트 · RBF 구성은 끝까지 실행했다 (2026-12-15, SIN Set011 — 생성 · 노드 · 레이어 · 컴파일 · 저장).**

- 2026-12-18 부터 만드는 애님 블루프린트에는 카와이나 피직스에셋 세팅이 반드시 들어간다 (4.1). 지금까지의 실행은 전부 트위스트 · RBF 만 든 구성이라,
  **새 규칙으로 애님 블루프린트를 만드는 첫 오더는 아래의 불러 보지 않은 단계를 처음 지나게 된다**
- 아직 불러 보지 않은 것: 컨트롤릭 생성(`ControlRigTools`), `create_folder`
- **카와이 · 피직스에셋 구성은 끝까지 실행했다** (2026-12-30, DHA Set012 Accessory — 쓰기 확인). 그때 쓴 그대로:
  - 새 피직스 에셋: `PhysicsAssetToolset.CreateFromMesh(meshPath=메시 패키지 경로, bAssignToMesh=false)` → `{메시}_PhysicsAsset` 이 생긴다 →
    `AssetTools.move` 로 `PHY_…_Tmp_…` 로 바꾼다 → 메시의 `get_physics_asset` 이 그대로인지 확인한다. 바디는 `GetBodyNames` 로 읽힌다.
    **4.1.1 을 먼저 끝내야 한다** — 메시의 피직스 에셋이 기본 이름으로 남아 있으면 `CreateFromMesh` 가 만드는 이름과 겹친다
  - 생성: `create_anim_blueprint_from_template(layers=["KWI"])`. 그래프는 `AnimGraph` · `KWI` · `EventGraph` 가 생긴다
  - `KWI` 레이어 안: `AnimGraphNode_LinkedInputPose_0` 의 `Pose` ─▶ `AnimGraphNode_Root_0` 의 `Result`
  - 메인 AnimGraph 의 핀 이름: 레이어 노드 입력 `InPose_KWI` · 출력 `Pose`, Local To Component 입력 `LocalPose` · 출력 `ComponentPose`,
    RigidBody 입력 `ComponentPose` · 출력 `Pose`, Component To Local 입력 `ComponentPose` · 출력 `Pose`
  - RigidBody: `set_properties` 에 `{"node": {"overridePhysicsAsset": {"refPath": 새 피직스 에셋의 전체 오브젝트 경로}}}`. `simulationSpace` 는 만들면 이미 `ComponentSpace` 다.
    `set_properties` 는 넘긴 키만 바꾼다 (쓰기 전후의 `node` 를 비교해 확인 — Copy Pose 의 `bUseAttachedParent` 도 같다)
  - 코멘트 `KWI` 는 `add_node_comment(레이어 노드, "KWI")`, 저장은 `save_assets([새 피직스 에셋, 애님 블루프린트])`
  - `AssetTools.get_referencers` 의 인자 이름은 `asset_path` 다 (`exists` · `move` 는 `path`)
- 스켈레톤의 기본 프리뷰 메시는 `ObjectTools.get_properties(…, ["previewSkeletalMesh"])` 로 읽히지 않는다 (2026-12-17). 레이어가 든 애님 블루프린트의 프리뷰 메시(4.1)는 에디터에서 눈으로 확인한다
- 그 세팅이 든 첫 오더는 그 단계에서 결과를 다시 읽어 확인하며 진행하고, 막히면 멈추고 알린다. 끝나면 위 호출 순서에 더한다

## 변경 기록

| 날짜 | 내용 |
|------|------|
| 2026-12-15 | 초안 등록. 사용자 설명 + `CHN/Set010/Rig/V001`, `CHN/Basic/Rig/v006` 에셋 관찰을 바탕으로 정리 |
| 2026-12-15 | 용어를 레시피 · 오더로 변경. 사용자 답변 반영 — 애님블푸 이름(`SK_`→`ABP_`) 확정, `Tmp` 는 임시 이름, 트위스트는 이름에 `Twist` 가 든 컨트롤릭으로 탐색, 같은 이름 에셋은 알리고 쓰지 않음, 빈 컨트롤릭 = 메시 우클릭 생성과 같은 결과, 개수 표기 `N개`, 파츠 `Accessory` 추가, **카와이 세팅(레이어 `KWI`) 추가**, 엑셀 형식 정리, 실행 수단 대조표 추가 |
| 2026-12-15 | Unreal MCP 에 붙어 읽기 전용으로 확인 — 8장을 실제 툴 · 노드 타입 · 속성 이름으로 다시 씀 (애님 블루프린트 생성 툴 있음), 레이어 이름 `RBF` · `KWI` 와 입력 포즈 이름을 관찰로 확정, RBF 레이어 안의 순서와 RigidBody 감싸는 방식 추가. 오더 엑셀 템플릿(`templates/`) 추가 |
| 2026-12-15 | 사용자 답변 반영 — Copy Pose From Mesh 는 언제나 먼저 만들고 잇는다. 기준 결과물 Top 의 입력 포즈는 시험 중인 상태 (Q16) |
| 2026-12-15 | 사용자 지정 — KawaiiPhysics 플러그인 없이 실행되어야 한다. 그 플러그인의 툴(애님 블루프린트 생성 · 컴파일)은 JUN 툴셋 · 엔진 기본 툴로 바꾼다. 경로 · 이름 규칙은 MANU 프로젝트 것을 유지 |
| 2026-12-15 | 사용자 답변 반영 — 대상 칸의 `없음` 은 대상 없음. `JP__Test` 쓰기 시험 결과로 8장 판정 갱신 — 애님 블루프린트 생성 · 노드 생성 · 속성 쓰기 · 핀 연결 · 컴파일 · Pose Driver 복사는 됨, **애니메이션 레이어 생성은 툴이 없음** |
| 2026-12-15 | JUN 플러그인에 `JunRecipeToolset`(A00550) 추가 — 8장의 생성 · 컴파일 툴을 JUN 툴 · 엔진 기본 툴로 교체, 레이어는 템플릿 복제 툴로 만든다. 프리뷰 메시는 MCP 로 지정할 수 없음을 4.1 에 적음 |
| 2026-12-15 | **첫 실행** — SIN Set011 V001 (트위스트 3 · RBF 1). 8장에 실제 호출 순서와 핀 이름을 적음. 사용자 답변 반영 — 버전 `1` = `v001`. 템플릿 레이어는 입력과 출력이 이어져 있지 않음(정정) |
| 2026-12-15 | 사용자 피드백 — 애님 블루프린트마다 **자기 메시를 프리뷰 메시로** 지정한다 (첫 실행에서 셋 다 Top 으로 보였다). 4.1 · 8장에 `preview_mesh` 인자와, 레이어가 든 에셋에는 지정할 수 없다는 한계를 적음 |
| 2026-12-15 | SIN Set011 의 Pants · Shoes 애님 블루프린트를 `preview_mesh` 를 넘겨 다시 만듦 (지우고 재생성, 노드 구성은 같음). MCP 로 `preview_mesh` 쓰기 확인 — 8장 판정 갱신, 4.1 에 이미 만든 에셋을 바로잡는 방법 추가. Top 은 레이어가 있어 지정하지 못했고 스켈레톤의 기본 메시(Top)로 보인다 |
| 2026-12-15 | 사용자 지정 — 세팅의 노드 **위에 제목만 있는 코멘트**를 단다: 트위스트 `Twist` · RBF `RBF` · 카와이 `KWI`, 컨트롤릭 · 피직스에셋은 없음. 4.7 신설(마무리는 4.8 로), 8장에 `add_node_comment` 등 코멘트 툴과 호출 순서를 더함. 코멘트의 자리 · 크기(노드 폭 × 40, 간격 20)는 가정. SIN Set011 의 세 애님 블루프린트에 코멘트를 달았다 — Pants · Shoes `Twist`, Top `Twist` · `RBF` (컴파일 · 저장) |
| 2026-12-15 | TBM Set011 V001 오더 — 쓰기 전 점검에서 멈춤 (메시 3개가 `Utility` 에만 있어 대상 0개, 아무것도 쓰지 않음). 사용자 답변 반영 — 하위 폴더에만 있는 메시는 대상으로 삼지 않고, 사용자가 옮긴 뒤 다시 오더한다 (2.1) |
| 2026-12-15 | **TBM Set011 V001 실행** (사용자가 메시를 옮긴 뒤) — 트위스트 3 · RBF 1, 코멘트 Pants · Shoes `Twist`, Top `Twist` · `RBF`, 컴파일 · 저장. 8장의 호출 순서 그대로였고 새로 막힌 것은 없다. 사용자 답변 반영 — 오더 폴더 이름은 `JP__Order` 가 맞다 (2.3) |
| 2026-12-16 | 사용자 지정 — 대상 칸의 `업음` 은 `없음` 의 오타로 읽고, 오더 엑셀의 그 칸을 `없음` 으로 고친다 (2.3) |
| 2026-12-16 | **LUN Set011 V001 실행** — 트위스트 3 · RBF 1, 코멘트 Pants · Shoes `Twist`, Top `Twist` · `RBF`, 컴파일 · 저장. 첫 시도는 Shoes 연결 도중 PC 가 꺼져 저장된 것이 없었고, 에디터를 다시 켠 뒤 처음부터 다시 실행했다. 8장에 도중에 꺼졌을 때의 확인 · 재개 방법을 적음 |
| 2026-12-17 | **CHN Set011 V001 실행** (엑셀 오더 — 세트 `11`, 트위스트 `상의, 하의, 신발`, RBF `상의`, 나머지 `없음`) — 트위스트 3 · RBF 1, 코멘트 Pants · Shoes `Twist`, Top `Twist` · `RBF`, 메시마다 컴파일 · 저장. 8장의 호출 순서 그대로였고 새로 막힌 것은 없다. 세션에 `unreal-mcp` 툴이 붙어 있지 않아 JSON-RPC 를 직접 보내 실행했다 (8장). 세 메시가 공유하는 스켈레톤의 이름은 `SKEL_MANU_CH_CHN_Set011_Top_v001` 이고 기본 프리뷰 메시가 Top 이다 |
| 2026-12-17 | 사용자 지정 — 메시에 적용된 피직스 에셋의 이름이 `PHY_{SK_ 를 뺀 메시 이름}` 이 아니면 그 이름으로 바꾼다 (계기: `DHA/Set011/Rig/V001` 의 `SK_…_PhysicsAsset` 셋). 4.1.1 신설, 1 · 3 · 4.0 · 4.6 · 5 · 7 · 8장에 반영. 기존 에셋의 파일 이름을 대조해 패턴을 확인했다 (4.1.1 관찰). 에셋이 대상 폴더 밖에 있거나 여러 메시가 함께 쓰는 경우는 멈추고 알린다 (가정, Q17). 실행 수단은 미실행 (Q18) — 이 변경으로 실행한 것은 없고 `DHA/Set011` 의 에셋은 그대로다 |
| 2026-12-17 | **DHA Set011 V001 실행** (엑셀 오더 — 세트 `11`, 트위스트 `상의, 하의, 신발`, RBF `상의`, 나머지 `없음`) — **피직스 에셋 이름 바꾸기 첫 실행**: `SK_…_{Top·Pants·Shoes}_v001_PhysicsAsset` → `PHY_…_{Top·Pants·Shoes}_v001` (메시 참조 갱신 확인, 리디렉터 없음 — Q18 해결, 8장 판정을 쓰기 확인으로). 이어서 트위스트 3 · RBF 1, 코멘트 Pants · Shoes `Twist`, Top `Twist` · `RBF`, 메시마다 컴파일 · 저장. 8장 호출 순서에 1a 를 더함. 세 메시가 스켈레톤 `SKEL_MANU_CH_DHA_Set011_Top_v001` 을 공유한다. Top 은 레이어가 있어 프리뷰 메시를 지정하지 못했고, 스켈레톤의 기본 프리뷰 메시는 MCP 로 읽지 못해 확인하지 못했다 |
| 2026-12-18 | 사용자 지정 — **애님 블루프린트를 만들지 않는 조건** 둘: ① 오더에 만들지 말라고 적은 메시(새 인자 `애님 블루프린트 제외`, 엑셀에 `제외` 표 추가) ② 카와이 · 피직스에셋 어느 쪽의 대상도 아닌 메시. 하나라도 해당하면 만들지 않고, 카와이 · 피직스에셋 중 하나라도 쓰면 만든다. 그 전에는 모든 메시에 만들었다. 1 · 2 · 2.2 · 2.3 · 4.0 · 4.1 · 4.1.1 · 5 · 6 · 7 · 8장에 반영, 오더 엑셀 템플릿 갱신. 만들지 않는 메시에 적힌 세팅은 적용하지 않고(Q19), 이미 있는 애님 블루프린트는 건드리지 않는다(Q20) — 둘 다 가정. 이 변경으로 실행한 것은 없고, 이미 만든 에셋과 호스트에 놓인 오더 엑셀은 그대로다 |
| 2026-12-30 | **CHN Set012 V001 실행** (엑셀 오더 — 세트 `12`, 버전 `1`, 트위스트 `전부`, RBF `상의`, 컨트롤릭 · 카와이 · 피직스 에셋 `없음`, 애님 블루프린트 제외 `다 제외`) — **2026-12-18 의 만들지 않는 조건으로 한 첫 실행**: 네 메시(Accessory · Pants · Shoes · Top) 모두 카와이 · 피직스에셋 대상이 아니라 애님 블루프린트 `(0)`, 트위스트 · RBF 세팅은 적용하지 않았다 (4.1 조건 2, Q19 의 기본값). 4.1.1 만 실행 — `SK_…_{Accessory·Pants·Shoes}_v001_PhysicsAsset` → `PHY_…_{Accessory·Pants·Shoes}_v001` (메시 참조 갱신 확인, 옛 이름 없음, 저장). Top 은 이미 `PHY_…_Top_v001` 이라 그대로. 제외 칸의 `다 제외` 는 2.3 에 없는 글자다 — `전부` 로 읽든 `없음` 으로 읽든 결과가 같아(조건 2 로 전부 만들지 않는다) 멈추지 않았고, 뜻은 사용자에게 물었다 (답을 받으면 2.3 에 반영한다). 세션에 `unreal-mcp` 툴이 붙어 있지 않아 JSON-RPC 를 직접 보냈다 |
| 2026-12-30 | **DHA Set012 V001 실행** (엑셀 오더 — 세트 `12`, 버전 `1`, 트위스트 · RBF · 컨트롤릭 `없음`, 카와이 `Accessory`, 피직스 에셋 `Accessory`, 애님 블루프린트 제외 `Accessory 빼고 제외`) — **카와이 · 피직스에셋 구성의 첫 실행**. 4.1.1: `SK_…_{Accessory·Pants·Shoes·Top}_v001_PhysicsAsset` → `PHY_…_{Accessory·Pants·Shoes·Top}_v001` (넷, 메시 참조 갱신 확인 · 옛 이름 없음 · 저장). 새 피직스 에셋 `PHY_MANU_CH_DHA_Set012_Accessory_Tmp_v001` (자동 생성 바디 3개 — `head` · `dyn_l_Hat_01_01_jnt` · `dyn_r_Hat_01_01_jnt`). 애님 블루프린트 `ABP_MANU_CH_DHA_Set012_Accessory_v001` — Copy Pose ─▶ KWI ─▶ Local To Component ─▶ RigidBody ─▶ Component To Local ─▶ Output, 코멘트 `KWI`, 컴파일 · 저장. Pants · Shoes · Top 은 만들지 않음 (제외에 적힘 + 카와이 · 피직스에셋 대상 아님). 사용자 답변 반영 — 새 피직스 에셋은 자동 생성 바디를 그대로 둔다 (Q11), `{파츠} 빼고 제외` 는 나머지 전부 제외 (2.3). 8장에 이 구성의 호출 순서 · 핀 이름을 더함. Accessory 의 애님 블루프린트는 레이어가 있어 프리뷰 메시를 지정하지 못했다 (태그 `PreviewSkeletalMesh` = `None`, 스켈레톤 `SKEL_MANU_CH_DHA_Set012_Top_v001` 의 기본 메시로 보인다). 세션에 `unreal-mcp` 툴이 붙어 있지 않아 JSON-RPC 를 직접 보냈다 |
