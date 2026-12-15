---
name: jun-storage-location
description: 레시피 관련 기억과 문서를 어디에 쓰는지 (호스트의 .claude 가 아니라 JUN 폴더)
metadata:
  type: feedback
---

레시피에 관한 기억은 `<호스트>\JUN\memory\` 에, 문서는 `<호스트>\JUN\docs\` 에, 레시피 정본은 `<호스트>\JUN\recipes\` 에 쓴다.
호스트의 `.claude` 아래와 호스트의 `docs` 에는 쓰지 않는다. (2026-12-15 기준 호스트는 `C:\MANUSetup`)

**Why:** 사용자가 2026-12-15 에 지정했다. 호스트의 `.claude` 와 `docs` 는 팀이 함께 쓰는 하네스라 개인 레시피 기억과 섞이면 안 되고,
`JUN` / `JP` 는 사용자가 자기 것을 눈으로 식별하려고 쓰는 키워드다. `JUN\` 은 자체 git 저장소로 여러 PC · 여러 언리얼 프로젝트에 붙여 쓴다.

**How to apply:** 레시피와 관련해 무언가를 기억하거나 문서로 남길 때는 항상 `JUN/` 아래를 쓴다.
여러 PC 에 퍼지는 폴더이므로 "이 PC 에는 ○○ 가 없다" 같은 한 PC 의 현재 상태를 모든 PC 의 사실처럼 적지 않는다.
관련: [[recipe-execution-principles]], [[jun-repo-commit-scope]]
