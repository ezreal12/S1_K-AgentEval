[종류] 통합 + 구현
[위험도] 보통
(이 명세의 사본: docs/lead/specs/T-0-skeleton.md — 지시문이 잘려 보이면 이 파일을 읽는다)

배경: S1 K-AgentEval 은 LLM 심판의 신뢰도를 먼저 측정하는 한국어 평가 하네스다. 조사 단계가 끝났고 개발을 시작한다. 구현 공통 계약은 docs/lead/reference/DESIGN_BRIEF.md 이다(먼저 전부 읽는다. 특히 4장 저장소 구조, 8장 도구, 9장 코드 규칙, 10장 git 규칙). 이 작업은 통합 브랜치 dev 를 만들고, 뒤따르는 모든 작업이 올라설 프로젝트 골격과 의존성 전체를 한 번에 확정한다. 뒤 작업들은 pyproject.toml 과 uv.lock 을 건드리지 않는다.

대상: 저장소 루트. 현재 워크트리(지금은 main 브랜치가 체크아웃되어 있다).

변경: dev 브랜치가 있고, 거기에 (1) docs/lead/ 전체와 HANDOFF.md 가 커밋되어 있고 (2) uv 프로젝트 골격이 커밋되어 있어 완료 기준의 검사 명령이 모두 통과하면 끝이다.

해야 할 일:
1. 현재 main 에서 git switch -c dev 로 dev 브랜치를 만든다. 작업 폴더에는 커밋되지 않은 변경이 있다: .gitignore 수정, HANDOFF.md(미추적), docs/lead/ 아래의 수정과 새 파일, 그리고 .claude/ 아래 파일 3개의 수정. 이 중 .claude/ 아래 3개는 사용자가 고친 것이므로 스테이지하지도 되돌리지도 말고 그대로 둔다.
2. 첫 커밋: docs/lead/ 전체(수정된 것과 새 파일 모두)와 HANDOFF.md 를 커밋한다. docs/lead/ 의 내용은 한 글자도 고치지 않는다.
3. uv 프로젝트 골격을 만든다.
   - pyproject.toml: 프로젝트 이름 kagenteval, 버전 0.1.0, requires-python 은 3.12 이상, src 레이아웃, 빌드 백엔드는 hatchling.
   - 기본 의존성: httpx, pydantic(2 이상), pyyaml, numpy, scipy, statsmodels, scikit-learn, datasets, opentelemetry-api, opentelemetry-sdk, opentelemetry-exporter-otlp-proto-http.
   - 선택 의존성 bench: lm-eval 의 api extra, 버전 0.4.13 고정.
   - 선택 의존성 geval: deepeval 버전 4.2.8 고정.
   - 개발 의존성 그룹 dev: pytest, ruff, mypy, types-PyYAML.
   - pytest 설정: testpaths 는 tests, 마커 live(실제 API 를 부르는 테스트)를 등록, 기본 옵션으로 live 마커가 붙은 테스트를 제외한다.
   - ruff 설정: line-length 100, target-version py312, 규칙 E, F, I, B, UP.
   - mypy 설정: python_version 3.12, disallow_untyped_defs 켬, warn_unused_ignores 켬, warn_return_any 켬, pydantic 플러그인 사용, 타입 정보가 없는 외부 라이브러리는 모듈별 override 로 ignore_missing_imports 처리.
   - src/kagenteval/__init__.py: 패키지 버전 문자열 __version__ 하나.
   - src/kagenteval/py.typed: 빈 파일.
   - tests/test_smoke.py: 패키지가 import 되고 __version__ 이 pyproject 의 버전과 같은지 확인하는 테스트 하나.
   - .gitignore 에 .venv/, __pycache__/, .mypy_cache/, .ruff_cache/, .pytest_cache/, *.egg-info/, dist/ 를 추가한다. 이미 있는 줄(.orca-pod/, runs/ 등)은 지우지 않는다. .gitignore 에 이미 들어 있던 커밋되지 않은 변경은 함께 커밋해도 된다.
   - uv lock 으로 uv.lock 을 만들고 uv sync --all-extras 로 설치한다.
4. 둘째 커밋: 3번에서 만든 파일(pyproject.toml, uv.lock, src/, tests/, .gitignore)을 커밋한다.
5. 완료 기준의 명령을 전부 실행하고 실제 출력을 결과 파일에 적는다.

제약:
- git add 는 경로를 지정해서 한다. git add -A 와 git add . 은 쓰지 않는다. .claude/ 아래는 스테이지하지 않는다.
- main 브랜치에 커밋하거나 머지하지 않는다. git push 하지 않는다.
- CLAUDE.md, AGENTS.md, opencode.json, .claude/, docs/lead/ 의 내용을 수정하지 않는다.
- README.md 와 docs/ 아래 제품 문서는 이 작업에서 만들지 않는다(뒤 작업의 몫).
- 의존성 버전은 lm-eval 과 deepeval 만 고정하고 나머지는 uv 가 푼 값을 uv.lock 에 고정한다.
- lm-eval 또는 deepeval 이 다른 의존성과 충돌해 uv lock 이 실패하면 버전을 임의로 바꾸거나 빼지 말고, 지시문의 ask 명령으로 충돌 내용을 총괄에게 알리고 답을 기다린다.
- 설치가 오래 걸리는 명령에는 넉넉한 제한 시간을 준다. 설치 중에 heartbeat 를 보낸다.

소유 범위: pyproject.toml, uv.lock, .gitignore, src/kagenteval/__init__.py, src/kagenteval/py.typed, tests/test_smoke.py, 그리고 결과 파일. git 에서는 dev 브랜치 생성과 위 두 커밋.

완료 기준:
1. git branch --show-current 의 출력이 dev 이다. git log --oneline main..dev 에 커밋이 두 개 있다.
2. git status --short 의 출력에 .claude/ 아래 수정 3개 외에는 아무것도 없다.
3. git ls-files 의 출력에 runs/, .venv/, .orca-pod/ 로 시작하는 경로가 없다. docs/lead/reference/DESIGN_BRIEF.md 와 docs/lead/reference/research/ 아래 파일 8개가 들어 있다.
4. uv sync --frozen --all-extras 가 종료 코드 0 으로 끝난다.
5. uv run pytest -q 가 통과한다(테스트 1개 이상).
6. uv run ruff check . 과 uv run ruff format --check . 과 uv run mypy src 가 모두 종료 코드 0 이다.
7. 파이썬에서 lm_eval, deepeval, httpx, pydantic, datasets, opentelemetry.sdk, scipy, statsmodels, sklearn 을 import 하고 각 패키지의 설치된 버전을 출력하는 명령이 종료 코드 0 이다(importlib.metadata 로 버전을 읽는다). 출력된 버전 표를 결과 파일에 적는다.
8. 가상환경 크기(.venv 폴더의 용량)와 설치에 걸린 시간을 결과 파일에 적는다.

결과 파일: .orca-pod/reports/T-0-skeleton.md
  결과와 증거를 전부 이 파일에 쓴다. 완료 기준마다 실행한 명령과 실제 출력, 만든 파일 목록, 두 커밋의 해시, 남은 문제.
  완료 보고에는 세 문장 요약과 --report-path .orca-pod/reports/T-0-skeleton.md 만 넣는다.

할 수 없을 때: 조건을 바꾸지 말고, 무엇이 왜 안 되는지와 대안을 결과 파일에 적고 --outcome failed 로 보고한다.
