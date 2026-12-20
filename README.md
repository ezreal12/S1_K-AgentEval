# S1 K-AgentEval

한국어 LLM-as-judge(심판)의 신뢰도를 먼저 측정하고, 신뢰할 수 있는 조건에서만 그 점수를 사용하기 위한 한국어 평가 하네스 프로젝트입니다. 패키지 이름은 `kagenteval`이며, 현재 저장소에는 패키지 골격과 설계·조사 문서가 들어 있습니다.

Last updated: 2026-12-20

## 현재 상태

- `src/kagenteval/`에는 `__version__ = "0.1.0"`을 정의한 패키지 골격만 있습니다.
- `tests/test_smoke.py`는 패키지 import와 `pyproject.toml` 버전 일치를 확인합니다.
- 평가 하네스의 요구사항·아키텍처·평가 프로토콜·ADR·조사 보고서는 `docs/lead/reference/` 아래 초안(v0.1, 2026-10-05)으로 정리되어 있으며, 일부 항목은 보류 상태입니다.
- 아래 "설계 목표"는 문서에 정의된 범위이며, 아직 구현되지 않은 항목을 포함합니다.

## 설계 목표 (문서 기준)

- LLM 심판 메타평가: position bias(위치 편향), 반복 안정성, 사람 판정과의 일치도
- 채점 방식: 절대 점수(1~5 Likert), 쌍대 비교 + swap-and-vote, logprob 가중 점수
- 소형 심판 패널(PoLL)과 티어드 캐스케이드
- 한국어 벤치 3종 이상을 lm-eval 커스텀 태스크로 등록
- 통계 유의성 보고(반복, bootstrap 95% CI, paired McNemar)
- 모든 모델 호출을 OpenAI 호환 API(`LLM_BASE_URL` / `LLM_API_KEY` / `LLM_MODEL`)로 추상화
- 실행 기록 저장 및 OpenTelemetry(OTLP) 추적 내보내기

## 사용법 / 검사 명령

요구 사항은 Python `>=3.12`이며 `uv.lock`이 저장소에 포함되어 있습니다.

```bash
uv sync --frozen --all-extras
uv run pytest -q
```

저장소 문서(`docs/lead/HANDOVER_2026-10-12.md`)에 기록된 개발 검사 명령:

```bash
uv run ruff check .
uv run ruff format --check .
uv run mypy src
```

## 저장소 구조

```text
src/kagenteval/        # Python 패키지 골격 (__init__.py, py.typed)
tests/                 # 스모크 테스트 (test_smoke.py)
docs/lead/             # 계획·인수인계·참조 문서
docs/lead/reference/   # 설계 문서(REQUIREMENTS, ARCHITECTURE, EVAL_PROTOCOL 등),
                       # ADR, 리서치 보고서, DESIGN_BRIEF
pyproject.toml         # 패키지 메타데이터, 의존성, 도구 설정
uv.lock                # uv 잠금 파일
AGENTS.md, CLAUDE.md   # 오케스트레이션 역할/작업 규칙 문서
HANDOVER.md            # 저장소 문서 목록
opencode.json          # 작업 환경 설정
skills-lock.json       # 스킬 출처/해시 잠금 파일
```

## 요구사항 / 주의사항

- Python `>=3.12`
- 기본 의존성: `httpx`, `pydantic>=2`, `pyyaml`, `numpy`, `scipy`, `statsmodels`, `scikit-learn`, `datasets`, `opentelemetry-api`, `opentelemetry-sdk`, `opentelemetry-exporter-otlp-proto-http`
- 선택 의존성: `bench` (`lm-eval[api]==0.4.13`), `geval` (`deepeval==4.2.8`), `dev` (`pytest`, `ruff`, `mypy`, `types-PyYAML`)
- `pyproject.toml`의 라이선스 표기는 `Proprietary`이며 별도 `LICENSE` 파일은 없습니다.
- API 키 등 비밀 값은 저장소에 포함되어 있지 않습니다.
- 설계 문서의 일부 수치·버전·보류 항목은 아직 확정되지 않았습니다. 상세는 `docs/lead/reference/S1_K-AgentEval/README.md`를 참고하세요.
