---
name: anim-blueprint-preview-mesh
description: RIG_A000010 으로 만드는 애님 블루프린트는 저마다 자기 스켈레탈 메시를 프리뷰 메시로 지정한다
metadata:
  type: feedback
---

레시피 `RIG_A000010` 으로 만드는 애님 블루프린트는 **각자 자기 스켈레탈 메시를 프리뷰 메시로** 지정한다
(Pants 의 애님 블루프린트 → Pants 메시, Shoes → Shoes 메시). 지정하지 않고 두지 않는다.

**Why:** 2026-12-15 첫 실행(SIN Set011)에서 프리뷰 메시를 지정하지 않았더니 세 애님 블루프린트가 전부
`SK_MANU_CH_SIN_Set011_Top_v001`(스켈레톤의 기본 메시)로 보였다. 사용자가 "하의, 신발 각 애님 블루프린트는 각자의
스켈레탈 메시를 프리뷰 메시로 세팅되도록 하라" 고 지정했다.

**How to apply:** 프리뷰 메시는 만들 때만 지정된다 — `JunRecipeToolset.create_anim_blueprint` 의 `preview_mesh` 인자에 그 메시를 넘긴다.
만든 뒤에는 MCP 로 바꿀 수 없다. 레이어가 든 것(`create_anim_blueprint_from_template`)은 지정할 수단이 없으므로,
그 메시가 스켈레톤의 기본 프리뷰 메시가 아니면 쓰기 전에 알리고 결과 보고에 적는다. 정본은 레시피 4.1 이다.
"프리뷰 메시는 지정할 수 없다" 고 단정했던 것은 틀렸다 — 한 가지 방법이 안 된다고 수단이 없다고 적지 않는다 ([[recipe-source-check-limits]]).
