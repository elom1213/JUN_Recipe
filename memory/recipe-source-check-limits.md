---
name: recipe-source-check-limits
description: 실행 수단(MCP 툴)이 있는지 판정할 때 엔진 소스만 보고 "없다" 고 단정하지 않는다
metadata:
  type: feedback
---

MCP 툴이 있는지 없는지는 **에디터에 붙어 `list_toolsets` · `describe_toolset` 로 확인한 것만** 판정으로 적는다.
엔진 소스만 읽은 결과는 "소스에서는 못 찾았다" 로 적고 "불가" 라고 쓰지 않는다.

**Why:** 2026-12-15 에 MCP 서버가 꺼져 있어 엔진 툴셋 소스만 읽고 "애님 블루프린트 생성 툴이 없다" 고 레시피에 적었는데,
같은 날 에디터에 붙어 보니 프로젝트 플러그인 툴셋(`KawaiiPhysicsToolset.create_anim_blueprint`)에 있었다.
툴셋은 엔진 · 프로젝트 플러그인 · 파이썬 어디서든 등록될 수 있다. (사용자의 지적이 아니라 Claude 가 스스로 확인한 실수다)

**How to apply:** 레시피의 "실행 수단" 장을 쓸 때 판정마다 근거(읽기 호출 확인 / 미실행 / 소스만 읽음)를 함께 적는다.
MCP 툴이 세션에 붙어 있지 않아도 `http://127.0.0.1:8000/mcp` 에 JSON-RPC 로 직접 확인할 수 있다.
관련: [[recipe-execution-principles]]
