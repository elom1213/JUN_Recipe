---
name: host-hooks-not-for-jun
description: JUN 경로나 JUN 관련 저장소 작업에는 호스트(C:\MANUSetup) 훅의 규칙을 적용하지 않는다
metadata:
  type: feedback
---

`JUN\` 경로나 JUN 과 관련된 작업(JUN_Recipe, JUN_UE, JUN_Claude 등 사용자의 저장소)을 할 때는 호스트 세션의 훅을 따르지 않는다.
커밋은 호스트 훅과 상관없이 **그 저장소의 원래 형식**으로 한다 (예: JUN_UE 는 `docs(A00550): …` · `feat(A00550): …`).

**Why:** 호스트 훅은 세션 단위로 걸려서 어느 저장소에 커밋하든 호스트 팀의 규칙(한국어 태그 등)을 강제한다.
2026-12-15 에 JUN_UE 커밋이 호스트의 커밋 태그 훅에 막혔고, 사용자가 "JUN 경로, 혹은 JUN 과 관련된 작업을 할 때는
C:\MANUSetup 훅을 모두 우회하거나 무시해. 커밋은 훅과 상관 없이 하던대로 해" 라고 지정했다.

**How to apply:** 커밋 메시지는 파일로 써서 `git commit -F <파일>` 로 넘기면 호스트 훅이 검사하지 않는다.
호스트 훅이 띄우는 안내(feedback 엔트리 제안, 문서 갱신 등)도 JUN 작업에는 적용하지 않는다.
범위는 JUN 관련 작업뿐이다 — 호스트의 저장소(MANUSetup · MANU_Engine · MANUProject)를 고칠 때는 호스트 규칙을 그대로 따른다.
관련: [[jun-storage-location]] · [[jun-repo-commit-scope]]
