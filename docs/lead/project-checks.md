# 프로젝트 검사 명령

검증 1단계(자동 검사)에서 총괄이 직접 실행하는 명령이다. 프로젝트 구성이 바뀌면 이 파일을 갱신한다.
2026-10-12 개발 계획 승인과 함께 총괄이 정함(사용자에게 보고).

| 검사 | 명령 | 비고 |
|---|---|---|
| 의존성 동기화 | `uv sync --frozen --all-extras` | 새 워크트리에서 처음 한 번. `uv.lock` 과 다르면 실패해야 한다. extras: `bench`(lm-eval), `geval`(deepeval) |
| 테스트 | `uv run pytest -q` | 네트워크를 쓰는 테스트는 `live` 마커로 분리하고 기본 실행에서 제외 (`-m "not live"` 가 기본값) |
| 린트 | `uv run ruff check .` | |
| 포맷 | `uv run ruff format --check .` | |
| 타입 검사 | `uv run mypy src` | |
| 빌드 | 없음 | 패키지 배포는 범위 밖 |
| 실제 호출 검사 | `uv run pytest -q -m live` | MiniMax API 를 실제로 부른다(비용 발생, 소액). 총괄이 동작 확인 단계에서만 실행 |

명령은 워커가 작업한 폴더(워크트리)에서 실행한다.
총괄이 이 명령들을 권한 질문 없이 실행하려면 `.claude/settings.json`의 `permissions.allow`에 `Bash(uv run:*)`, `Bash(uv sync:*)` 형태로 들어 있어야 한다. 그 파일은 총괄이 고칠 수 없으므로 사용자에게 추가를 요청한다(2026-10-12 요청함).
