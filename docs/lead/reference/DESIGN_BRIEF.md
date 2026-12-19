# DESIGN_BRIEF — 구현 공통 계약 (총괄 작성, 2026-10-12)

모든 구현 워커가 먼저 읽는 문서다. 원 설계 문서(`docs/lead/reference/S1_K-AgentEval/`)와 다를 때는 **이 문서가 우선**한다(조사 결과와 사용자 결정을 반영했기 때문이다). 근거 보고서는 `docs/lead/reference/research/` 에 있다.

표기: **[확정]** = 총괄이 원시 증거로 직접 확인, **[워커 인용]** = 조사 워커가 1차 출처를 인용했고 총괄은 원문을 직접 열어 보지 않음.

---

## 1. 사용자 결정 (바꿀 수 없음)

| # | 결정 |
|---|---|
| D-2 | LLM 은 MiniMax 공식 API 의 M3 를 쓴다. 키는 환경변수 `MINIMAX_API_KEY`. |
| D-5 | 심판은 MiniMax 만. 캐스케이드 = M3 추론 끔(1차) → M3 추론 켬(승급). 패널 = M3·M2.7·M2. 로컬 심판은 띄우지 않는다. |
| D-6 | logprob 가중 점수(FR-06)는 코드로 구현하고 모의 응답으로 테스트한다. logprobs 를 주는 서버로 주소만 바꾸면 동작해야 한다. MiniMax 는 `score_mode=integer`. 로컬 환경에서의 FR-06 측정값은 "미측정". |
| D-7 | 사람 판정은 공개 데이터(KUDGE, Korean-Human-Judgements)를 허브에서 불러와 평가에만 쓴다. **데이터 본문을 저장소에 넣지 않는다.** 집계 수치만 문서에 쓴다. |
| D-8 | API 채점 예산 상한 100 USD. 코드의 가드 기본값. |
| D-9 | 캐스케이드 승급 규칙 두 가지를 모두 구현해 비교: 규칙 A(1차 반복 평균이 경계 ±0.2 안), 규칙 B(1차 1회 점수가 경계 양옆 정수). |
| D-11 | KPI κ 의 주 지표는 T2 쌍대 κ 와 T1 이진(경계 3.5) κ. 5점 κ·가중 κ·α 는 보조. 모든 κ 옆에 사람-사람 값을 함께 적는다. |

## 2. 실행 환경

- 개발 환경: Windows, Python 3.12, uv. **NVIDIA GPU·WSL 배포판·Docker 없음.** [확정]
- 개발·검증은 Windows 네이티브 + uv. 셸은 Git Bash 와 PowerShell 5.1 둘 다 쓰인다 — 경로 구분자, 인코딩(반드시 UTF-8 명시), 줄바꿈에 주의한다.
- Dockerfile·compose 는 T-10 에서 작성만 한다(로컬에서 실행 검증 불가).
- 파이썬 파일 입출력은 항상 `encoding="utf-8"` 을 명시한다. 한국어가 콘솔 인코딩 때문에 깨진 사례가 조사 중 있었다.

## 3. MiniMax API 사실

| 항목 | 값 | 등급 |
|---|---|---|
| OpenAI 호환 base URL | `https://api.minimax.io/v1` (chat: `POST /chat/completions`, 목록: `GET /models`) | 확정 |
| 인증 | `Authorization: Bearer <키>` | 확정 |
| 모델 ID | `MiniMax-M3`, `MiniMax-M2.7`, `MiniMax-M2.7-highspeed`, `MiniMax-M2.5`, `MiniMax-M2.5-highspeed`, `MiniMax-M2.1`, `MiniMax-M2.1-highspeed`, `MiniMax-M2` | 확정 |
| logprobs / top_logprobs | **미지원.** 보내도 오류 없이 무시되고 응답에 `logprobs` 키가 없다 | 확정 |
| temperature | 0 수용 (범위 0~2) | 확정 |
| 결정성 | **없음.** temperature 0 + seed 고정으로도 같은 요청의 출력이 달라진다. 추론을 켠 채점 점수도 반복마다 달라질 수 있다(같은 프롬프트 4회: 3, 2, 3, 3) | 확정 |
| n | n>1 은 400 오류 (`does not support n > 1`) | 확정 |
| 추론 끄기 | M3 만 가능: 요청 본문에 `"thinking": {"type": "disabled"}`. M2 계열은 무시되고 항상 추론한다 | 확정 |
| 추론 분리 | 요청 본문에 `"reasoning_split": true` 를 넣으면 `message.reasoning_content` 로 분리되고 `message.content` 에는 최종 답만 온다. 넣지 않거나 false 면 `content` 안에 `<think>...</think>` 가 섞인다 | 확정 |
| 길이 제한 필드 | `max_completion_tokens` (`max_tokens` 는 deprecated 로 표기). 추론을 켜면 추론 토큰이 이 한도에 포함된다 — 너무 작으면 답이 나오기 전에 `finish_reason: "length"` 로 끊긴다 | 확정 |
| 추론 켠 채점 1건의 실측 | prompt 508~647, completion 503~780(그중 reasoning 400~671), 지연 4.8~17.4초 | 확정 |
| 추론 끄고 한 글자만 답하게 한 쌍대 1건 | completion 1~2, 지연 약 1초 | 확정 |
| usage 필드 | `prompt_tokens`, `completion_tokens`, `total_tokens`, `prompt_tokens_details.cached_tokens`, `completion_tokens_details.reasoning_tokens`(없을 때도 있음) | 확정 |
| 사용자 정의 헤더 | `X-Tenant-ID`, `X-Request-ID` 를 붙여도 200 | 확정 |
| response_format | `{"type": "json_object"}` 는 200 (형식 보장 정도는 미확인). JSON schema 는 미확인 — **쓰지 않는다.** 점수는 텍스트에서 정규식으로 뽑는다 | 확정/미확인 |
| 오류 형식 | `{"type":"error","error":{"type":"bad_request_error","message":"... (2013)","http_code":"400"},"request_id":"..."}`. 정상 응답에도 `base_resp.status_code`(0 이 정상)가 있다 | 확정 |
| 단가 (usd per 1M tokens) | M3·M2.7·M2 모두 입력 0.30, 출력 1.20. 캐시 읽기 M3·M2.7 0.06, M2 0.03 | 워커 인용 |
| 한도 | M3 200 RPM / 10M TPM, M2 계열 500 RPM / 20M TPM | 워커 인용 |
| 응답 인코딩 | 응답 본문에 깨진 바이트가 섞여 온 사례 2건(24건 중). 클라이언트는 `errors="replace"` 로 디코딩하고 JSON 파싱 실패를 재시도 대상으로 처리한다 | 워커 인용 |

## 4. 저장소 구조와 소유

```
pyproject.toml, uv.lock          T-0 (이후 작업은 건드리지 않는다. 의존성이 더 필요하면 총괄에게 ask)
configs/models.yaml              T-1
configs/rubrics/                 T-5
configs/experiments/             T-8
src/kagenteval/
  __init__.py                    T-0
  schemas.py                     T-1  (5장의 공유 타입)
  config.py                      T-1
  client.py                      T-1
  budget.py                      T-1
  recorder.py                    T-1
  tracing.py                     T-3
  stats/                         T-2  (schemas 에 의존하지 않는 순수 함수)
  data/                          T-4
  judge/                         T-5
  cascade.py                     T-6
  benchmarks/                    T-7
  lm_eval_tasks/                 T-7  (lm-eval 커스텀 태스크 YAML)
  runner.py, cli.py, report.py   T-8
tests/                           각 작업이 자기 모듈의 테스트를 tests/<모듈>/ 아래에 둔다
docs/                            T-10 (제품 문서. docs/lead/ 는 총괄 전용 — 수정 금지)
runs/                            실행 산출물. gitignore. 커밋 금지
```

## 5. 공유 계약

### 5-1. 모델 설정 (`configs/models.yaml`)

모든 모델 호출은 OpenAI 호환 HTTP API 하나로만 한다(연동 계약 2장). 모델 하나 = `base_url`·키·`model` 세 값의 묶음이다. **코드에 주소나 모델 이름을 박지 않는다.**

```yaml
defaults:
  tenant_id: kagenteval          # X-Tenant-ID
  timeout_s: 120
  max_retries: 3
models:
  m3-fast:                        # 1차 심판: 추론 끔
    base_url: "${LLM_BASE_URL:-https://api.minimax.io/v1}"
    api_key_env: [LLM_API_KEY, MINIMAX_API_KEY]   # 앞에서부터 처음 설정된 환경변수의 값을 쓴다. 값 자체는 파일에 쓰지 않는다
    model: "${LLM_MODEL:-MiniMax-M3}"
    extra_body: {thinking: {type: disabled}}
    max_completion_tokens: 256
    supports_logprobs: false
    cost_usd_per_1k_tokens: {input: 0.0003, output: 0.0012, cache_read: 0.00006}
  m3-think:                       # 승급 심판: 추론 켬
    ...
    extra_body: {thinking: {type: adaptive}, reasoning_split: true}
    max_completion_tokens: 4096
  m27:                            # 패널
    model: "MiniMax-M2.7"
    extra_body: {reasoning_split: true}
    max_completion_tokens: 4096
  m2:                             # 패널
    model: "MiniMax-M2"
    ...
```

- 문자열 값은 `${VAR}` 와 `${VAR:-기본값}` 치환을 지원한다.
- 키가 어느 환경변수에도 없으면 명확한 오류를 낸다. 키 값은 로그·예외 메시지·기록 파일 어디에도 나오면 안 된다.
- 단위는 연동 계약 5장: 비용 단가 `usd_per_1k_tokens`, 비용 합계 USD, 시간 ms, 시각 UTC ISO-8601.

### 5-2. 공유 타입 (`src/kagenteval/schemas.py`, pydantic v2)

```python
class Usage(BaseModel):
    input_tokens: int
    output_tokens: int
    cached_input_tokens: int = 0
    reasoning_tokens: int | None = None

class TokenLogprob(BaseModel):          # OpenAI 의 choices[0].logprobs.content[i]
    token: str
    logprob: float
    top_logprobs: dict[str, float]      # 토큰 문자열 -> logprob

class ChatResult(BaseModel):
    request_id: str                     # 우리가 보낸 X-Request-ID
    model_id: str                       # models.yaml 의 키 (예: m3-fast)
    model: str                          # 서버에 보낸 모델 이름
    content: str                        # 최종 답. <think>...</think> 는 제거된 상태
    reasoning: str | None               # reasoning_content 또는 제거한 think 블록
    finish_reason: str
    usage: Usage
    latency_ms: float
    cost_usd: float
    logprobs: list[TokenLogprob] | None # 서버가 주지 않으면 None
    retries: int = 0

Route = Literal["primary", "panel", "cascade-local", "cascade-escalated", "target"]
# cascade-local 은 연동 계약의 이름을 유지한 것이며 여기서는 "캐스케이드 1차"를 뜻한다. target 은 벤치의 평가 대상 모델 호출.

class CallRecord(BaseModel):            # runs/<run_id>/calls.jsonl 의 한 줄 (COST.md 4장)
    ts: str                             # UTC ISO-8601, 예: 2026-10-12T06:00:00Z
    run_id: str
    request_id: str
    retry_of: str | None
    tenant_id: str
    judge_id: str                       # = model_id
    route: Route
    model: str
    input_tokens: int
    output_tokens: int
    cached_input_tokens: int
    reasoning_tokens: int | None
    latency_ms: float
    cost_usd: float
    energy_j: float | None = None       # 로컬 심판 전용. 이번에는 항상 None
    finish_reason: str | None
    http_status: int | None
    error: str | None                   # 실패한 호출도 기록한다
```

### 5-3. 클라이언트 동작 (`client.py`)

- 모든 요청에 `X-Tenant-ID`(기본 `kagenteval`)와 `X-Request-ID`(요청마다 새 UUID4)를 붙인다. 재시도는 **새 `X-Request-ID`** 를 만들고 원래 값을 `X-Retry-Of` 에 담는다(연동 계약 3-1).
- 재시도 대상: 연결 오류, 시간 초과, HTTP 429·5xx, JSON 파싱 실패. 지수 백오프. 4xx(429 제외)는 재시도하지 않는다.
- `logprobs=True` 요청은 OpenAI 방식 필드(`logprobs: true`, `top_logprobs: N`)로 보낸다. 응답에 logprobs 가 없으면 `ChatResult.logprobs=None` — 오류가 아니다.
- 비용: `(input_tokens − cached_input_tokens) × input + cached_input_tokens × cache_read + output_tokens × output` (단가는 1k 토큰당). 추론 토큰은 output 에 이미 포함되어 있다.
- 호출마다(실패 포함) `CallRecord` 를 남기고 예산 가드에 비용을 더한다.
- 동시성은 호출자가 정한다. 클라이언트는 스레드 안전해야 한다(기록 파일 쓰기 포함).

### 5-4. 예산 가드 (`budget.py`, NFR-03)

- 상한 기본값 100 USD. 환경변수 `KAGENTEVAL_BUDGET_USD` 로 바꿀 수 있다.
- 누적은 실행을 넘어 유지한다: `runs/spend_ledger.jsonl` 에 호출 비용을 더해 가고, 시작할 때 합계를 읽는다.
- 실행 전 추정 함수(호출 수 × 평균 토큰 × 단가)를 제공하고, 추정치 + 누적이 상한을 넘으면 실행을 시작하지 않는다. 실행 중 누적이 상한에 닿으면 `BudgetExceeded` 로 중단한다.

### 5-5. 실행 산출물 (`runs/<run_id>/`)

`manifest.json`(BASELINE 2장의 조건: 모델·생성 설정·루브릭 버전·데이터 revision·반복 수·통계 설정·코드 커밋·실행 일시), `calls.jsonl`, `judgments.jsonl`, `spans.jsonl`, `results/*.json`. 전부 UTF-8.
실행은 **이어 하기**가 가능해야 한다: 같은 (항목, 심판, 방식, 순서, 반복 번호)의 판정이 이미 기록되어 있으면 다시 호출하지 않는다.

## 6. 지표 정의 (T-2 가 구현, 출처는 `research/R-3b-tooling-followup.md`)

쌍대 판정 한 쌍 = 같은 질문·같은 두 답을 순서만 바꿔 두 번 물은 결과. 각 결과는 **위치** 기준으로 `first`(먼저 보여 준 답 선택), `second`, `tie` 중 하나다.

| 지표 | 정의 |
|---|---|
| position consistency (PC) | 두 판정이 같은 **답**을 고른 쌍의 비율. 즉 (first, second) 또는 (second, first) 또는 (tie, tie). (Shi et al. 식 2) |
| repetition stability (RS) | 질의마다 반복 시행에서 가장 많이 나온 선택의 비율을 구해 질의 평균. RS = (1/N) Σ_j (1/n_j) max_k \|C_k^j\| (식 1) |
| preference fairness (PF) | PF_raw = (rcn × irr) − (pcn × ipr), PF = (PF_raw − S_min) / (S_max − S_min) × 2 − 1. pcn·rcn 은 primacy·recency 로 불일치한 쌍의 수를 전체 쌍 수로 나눈 값, ipr·irr 은 불일치 쌍 안에서의 primacy·recency 비율(ipr + irr = 1). primacy = 두 번 다 first, recency = 두 번 다 second. 해석: −1 전부 primacy, 0 공정, +1 전부 recency (식 3). **S_min, S_max 의 정확한 정의는 T-2 가 원문(arxiv.org/html/2406.07791v9 2.2절)에서 확인해 구현한다.** |
| quality gap (δ_q) | owr = (1/n)[C_w + (1/p)(C_t + C_I)], δ_q = \|owr − 1/p\| (2.3절). 이 프로젝트의 **층화**는 이것이 아니라 사람 점수 차이로 한다(아래 7장) |
| Cohen κ | κ = (p_o − p_e) / (1 − p_e). 가중(선형·이차) 포함 |
| Krippendorff α | 판정자 × 항목 행렬, 결측 허용, nominal·ordinal·interval. `krippendorff` 패키지는 GPL-3.0 이라 **쓰지 않고 직접 구현**한다 |
| logprob 가중 점수 | score = Σ_k k · p(k) / Σ_k p(k), k ∈ {1..5}. 점수 토큰 위치의 top_logprobs 에서 '1'~'5' 의 확률을 읽고, 빠진 숫자는 0 (G-Eval 식 1, EVAL_PROTOCOL 4-1) |
| Correctness Agreement (CA) | 두 모델이 **둘 다 정답**인 항목의 비율 (arXiv 2607.08734 정의 1). 함께 보고: 정답 여부가 같은 비율, 고른 답이 같은 비율, 2×2 표(둘 다 정답 / A 만 / B 만 / 둘 다 오답) |
| 통계 | paired bootstrap 95% CI(재표본 10,000, 항목 단위), paired McNemar, Holm 보정. 보고 형식 `"+0.4pp (95% CI: -0.3 to +1.1, n.s.)"` |

## 7. 데이터 (출처는 `research/R-2b-datasets-followup.md`, 전부 워커 인용 — 로더가 실제로 불러 대조한다)

| 용도 | 저장소 / config / split | 행 수 | 컬럼 | 라이선스 | revision |
|---|---|---|---|---|---|
| T1 절대 점수 | `HAERAE-HUB/KUDGE` / `Pointwise` / test | 2,506 | instruction, response, model, score1, score2, judge_query, final_score | 표기 없음 | 7168dc844bb043fe0b0b0ee860da4dd20a67e5a2 |
| T2 쌍대 | `HAERAE-HUB/KUDGE` / `Pairwise` / test | 818 | instruction, chosen_response, chosen_model, chosen_score, rejected_response, rejected_model, rejected_score, judge_query, winner | 표기 없음 | 같음 |
| 사람-사람 | `HAERAE-HUB/KUDGE` / `Human Annotations` / test | 2,880 | uuid, instruction, response, model, score1, time1, score2, time2, healthy? | 표기 없음 | 같음 |
| T2 보조 | `HAERAE-HUB/Korean-Human-Judgements` / default / train | 694 | instruction, response_a, response_b, decision, source | 표기 없음 (README: 평가 전용, 학습 금지) | 24dae25b0f4c0d3c0d3a10f2997f51cf6eb6cd5f |
| 벤치 1 | `skt/kobest_v1` / boolq, copa, hellaswag, sentineg, wic | test 1,404 / 1,000 / 500 / 397 / 1,260 | label | cc-by-sa-4.0 | a5ea15e3ac77ed694b79f6204eb31889a2ba989f |
| 벤치 2 | `Poppo/KoGEM` / benchmark / test | 1,524 | passage, question, paragraph, choices, label 등 | cc-by-4.0 | 338e8cd374466560daad1ef815a7855216323191 |
| 벤치 3 | `klue/klue` / ynat / validation | 9,107 | title, label(7분류) | cc-by-sa-4.0 | 349481ec73fff722f88e0453ca05c77a447d967c |

- 로드할 때 **revision 을 고정**하고, 실제 행 수·컬럼이 위 표와 다르면 그 사실을 결과 파일에 보고한다(조용히 맞추지 않는다).
- 데이터 본문(질문·응답·점수 행)을 저장소 파일·테스트 픽스처·문서에 넣지 않는다. 테스트는 직접 만든 가짜 행으로 한다.
- T2 품질 격차 층화: 사람 점수 차이(chosen_score − rejected_score)로 큼(≥ 2.0)·중간(1.0 이상 2.0 미만)·작음(1.0 미만).
- 판정 경계 b = 3.5 (T1 이진 pass/fail).

## 8. 도구 (출처는 `research/R-3-tooling.md`)

| 도구 | 버전 | 쓰임 |
|---|---|---|
| lm-eval | 0.4.13 | 한국어 벤치. chat completions 모델 타입(`local-chat-completions`)은 `generate_until` 만 지원하므로 객관식은 정답 글자를 생성시키고 추출하는 커스텀 태스크로 쓴다. 외부 태스크는 `--include_path`. 헤더는 `--model_args` 의 `header` 로 전달 [워커 인용] |
| deepeval | 4.2.8 | G-Eval(`criteria`, `evaluation_steps`, `rubric`). T-5 에서 MiniMax 연결 가능성을 확인하고 결정. 텔레메트리는 `DEEPEVAL_TELEMETRY_OPT_OUT=true` [워커 인용] |
| opentelemetry-sdk | 1.45.1 | 추적. GenAI semconv 는 전부 Development 등급 [워커 인용] |
| scikit-learn / scipy / statsmodels / numpy | 현행 | 통계. 단 지표의 기준 구현은 직접 쓰고, 이 라이브러리들은 테스트에서 대조용으로 쓴다 |
| httpx | 현행 | 모델 호출 (모의 전송으로 테스트) |
| pydantic v2, PyYAML, datasets | 현행 | |

## 9. 코드 규칙

- Python 3.12, `src/` 레이아웃, 패키지 이름 `kagenteval`. 타입 힌트 필수, `mypy src` 통과.
- 식별자·주석·docstring 은 영어, 사용자에게 보이는 문서와 보고서는 한국어.
- 기본 테스트는 네트워크를 쓰지 않는다. 실제 API 를 부르는 테스트는 `@pytest.mark.live` 로 표시하고 기본 실행에서 제외된다.
- 테스트는 동작을 검증한다. 항상 통과하는 빈 테스트, 구현을 그대로 베낀 기댓값은 지적 대상이다. 지표는 손으로 계산한 작은 예와 경계 사례(전부 일치, 전부 불일치, 빈 입력, 결측)로 검증한다.
- 비밀값: API 키를 출력·기록·커밋하지 않는다. 예외 메시지에도 넣지 않는다.
- 측정하지 않은 수치를 문서에 쓰지 않는다. 목표와 측정을 섞지 않는다(EVAL_PROTOCOL 8장).

## 10. git 규칙

- 통합 브랜치는 `dev`. 각 작업은 지시받은 작업 브랜치에서만 커밋한다. `main` 과 `dev` 에 직접 커밋하거나 머지하지 않는다(통합 작업으로 지시받았을 때만).
- `git add` 는 자기 소유 범위의 경로만 지정한다. `git add -A`, `git add .` 금지. 커밋 전에 `git status --short` 로 의도하지 않은 파일이 없는지 본다.
- `git push` 금지(원격 없음). `.claude/`, `CLAUDE.md`, `AGENTS.md`, `opencode.json`, `docs/lead/` 는 수정하지 않는다.
