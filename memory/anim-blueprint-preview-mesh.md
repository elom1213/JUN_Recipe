---
name: anim-blueprint-preview-mesh
description: RIG_A000010 으로 만드는 애님 블루프린트는 저마다 자기 스켈레탈 메시를 프리뷰 메시로 지정한다 — 레이어가 든 것도 예외가 아니다
metadata:
  type: feedback
---

레시피 `RIG_A000010` 으로 만드는 애님 블루프린트는 **각자 자기 스켈레탈 메시를 프리뷰 메시로** 지정한다
(Pants 의 애님 블루프린트 → Pants 메시, Shoes → Shoes 메시, Accessory → Accessory 메시). 지정하지 않고 두지 않는다.
**레이어(`RBF` · `KWI`)가 든 애님 블루프린트도 마찬가지다** — "지정할 수단이 없으니 보고에 적고 넘어간다" 는 결과로 받아들여지지 않는다.

**Why:** 2026-12-15 첫 실행(SIN Set011)에서 프리뷰 메시를 지정하지 않았더니 세 애님 블루프린트가 전부
`SK_MANU_CH_SIN_Set011_Top_v001`(스켈레톤의 기본 메시)로 보였다. 사용자가 "하의, 신발 각 애님 블루프린트는 각자의
스켈레탈 메시를 프리뷰 메시로 세팅되도록 하라" 고 지정했다.
2026-12-30 DHA Set012 실행에서 같은 일이 다시 났다 — `ABP_MANU_CH_DHA_Set012_Accessory_v001` 을 `KWI` 레이어 때문에
`create_anim_blueprint_from_template` 으로 만들었고, 프리뷰 메시가 `SK_MANU_CH_DHA_Set012_Top_v001` 로 나왔다.
세션은 "손으로 지정해 달라" 고 보고만 했고, 사용자가 "`SK_MANU_CH_DHA_Set012_Accessory_v001` 가 프리뷰 메시였어야 한다" 고 다시 짚었다.

**How to apply:** 레이어가 없는 것은 `JunRecipeToolset.create_anim_blueprint` 의 `preview_mesh` 인자에 그 메시를 넘긴다 (만들 때만 지정된다).
레이어가 든 것(`create_anim_blueprint_from_template`)은 2026-12-30 현재 툴에 그 인자가 없다. 2026-12-18 부터 만드는 애님 블루프린트는
카와이나 피직스에셋이 반드시 들어가므로(레시피 4.1) **`KWI` 레이어가 든 것이 보통이고, 이 한계가 거의 매번 걸린다.**
그러니 그 메시가 스켈레톤의 기본 프리뷰 메시가 아닌 오더를 받으면, 만들기 **전에** 이 문제를 사용자에게 짚고 어떻게 할지 정한다
(툴을 고친 뒤 실행 / 일단 만들고 손으로 지정) — 조용히 만들고 결과 보고 끝에 적는 것으로 끝내지 않는다 (이 절차는 Claude 의 해석이다).
근본 해결은 JUN_UE 의 `A00550_recipe_toolset` 에서 템플릿 생성 툴이 프리뷰 메시를 받게 하는 것이다. 정본은 레시피 4.1 이다.
"프리뷰 메시는 지정할 수 없다" 고 단정했던 것은 틀렸다 — 한 가지 방법이 안 된다고 수단이 없다고 적지 않는다 ([[recipe-source-check-limits]]).
관련: [[recipe-execution-principles]]
