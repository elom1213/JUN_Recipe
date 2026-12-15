---
name: jun-repo-commit-scope
description: JUN 저장소에 무엇을 커밋해도 되는지
metadata:
  type: feedback
---

`JUN\` 저장소에는 `JUN\` 과 JUN 관련 작업에 필요해서 만든 데이터만 커밋한다. 그 밖의 데이터는 커밋하지 않는다.

**Why:** 사용자가 2026-12-15 에 지정했다. `JUN\` 은 팀 프로젝트(호스트) 안에 놓이는 개인 저장소라서,
호스트의 파일이 딸려 들어가면 팀 자료가 개인 GitHub 로 나간다.

**How to apply:** 커밋 전에 `git status` 로 경로를 확인하고 `JUN\` 안의 파일만 경로를 지정해 스테이징한다.
호스트의 에셋 · 설정 · 문서를 `JUN\` 안으로 복사해 넣지 않는다. 필요한 것이 호스트에 있으면 경로로 가리킨다.
채워진 오더 엑셀(`{대상 폴더}/JP__Order/`)은 호스트의 콘텐츠 폴더에 있고 이 저장소의 것이 아니다 (Claude 의 해석).
값을 비운 양식(`JUN/templates/`)은 이 저장소의 것이다 — 사용자가 2026-12-15 에 JUN 안에 두라고 지정했다.
관련: [[jun-storage-location]]
