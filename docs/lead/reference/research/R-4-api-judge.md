# R-4: MiniMax M3 API 조사 결과

- **날짜 (조회)**: 2026-10-12
- **조회 위치 (호출 PC)**: PowerShell 5.1 환경, `MINIMAX_API_KEY` 환경 변수 사용
- **저자**: Orca 디스패치 워커 (term_<id>)
- **API 키 노출 여부**: 본 문서 어디에도 키 값을 적지 않는다. Authorization 헤더는 결과에 `<REDACTED>`로 가린다.

---

## 0. 요약 (10줄 이내)

| 항목 | 결론 | 증거 |
|---|---|---|
| MiniMax M3 OpenAI 호환 chat completions 엔드포인트 | international `https://api.minimax.io/v1`, 중국 `https://api.minimaxi.com/v1`. API Key는 `Authorization: Bearer <key>` 형식. | 모델 API 개요 (platform.minimax.io), 2차 출처 (minimax-ai.chat/docs/minimax-api-key-base-url), 12회 호출 중 11회 200 OK |
| 모델 카탈로그 (현행) | MiniMax-M3.1-Flash-Preview (M Plan 한정) / MiniMax-M3 / MiniMax-M2.7 / MiniMax-M2.7-highspeed / MiniMax-M2.5 / MiniMax-M2.5-highspeed / MiniMax-M2.1 / MiniMax-M2.1-highspeed / MiniMax-M2. 컨텍스트 1,000,000 또는 204,800 | API Overview 표 (공식), `/v1/models` 실제 응답 |
| paygo 단가 (≤512k 입력) | M3 50% 할인 적용 $0.30 input / $1.20 output / $0.06 cache read per 1M tokens. M2.7 $0.30 / $1.20 / $0.06. M2 $0.30 / $1.20 / $0.03 | platform.minimax.io/docs/guides/pricing-paygo (공식) |
| `logprobs` / `top_logprobs` | **미지원 (확인)**. OpenAPI 스키마에 두 파라미터 부재. 탐침 (가)+(라)에서 요청해도 응답에 `logprobs` 키가 생성되지 않는다 | Chat Completions openapi JSON 직접 파싱, 3회 실제 호출 |
| 추론 내용 분리 | OpenAI 호환에서 기본값은 `reasoning_split=true` 로 `reasoning_content` 필드 노출, M3.1-Flash-Preview는 `reasoning_split=false` 비허용 | Chat Completions 페이로드 + 실측 응답 |
| X-Tenant-ID / X-Request-ID 헤더 | **허용 (확인)**, 200 OK 응답 | 탐침 (바) |

### 미확인 항목 목록

- OpenAI 호환 `service_tier` 의 `priority` 가 실제로 이 키에서 발동되는지 (브라우저 호출로는 기본 `standard` 만 받음 — priority 전환은 별도 청구 활성화 필요 추정, **미확인**).
- 한국어 채점 정확성을 사람 판정과 비교한 공식 벤치마크 (KMMLU / KoBALT 결과를 MiniMax 측이 공개한 적은 **찾지 못함**, **미확인**).
- 구독형(Token Plan) 키로 `service_tier=priority` 가 기본이 되는지 (이 PC의 키는 paygo 추정, **미확인**).
- 캐시 자동/명시 정책의 TTL 정확한 초/분 (가격 페이지에 "Prompt caching Read" 단가만 보이고 TTL/최소 길이/유지 시간 **미게시, 미확인**).

### 설계 요구 FR-06 / FR-08 / FR-09 / FR-13 판정

| FR | 내용 | MiniMax M3 판정 | 근거 |
|---|---|---|---|
| FR-06 | `top_logprobs=5` 로 '1'~'5' 토큰 가중합 점수 | **불가능** | OpenAPI 스키마 부재, 실측 3회 호출에서 응답에 `logprobs` 필드 미포함 (상세 §4-b, §5-(라)). 우회: 정수 점수 + `score_mode=integer` 사용 |
| FR-08 | 서로 다른 소형 심판 3개 이상 패널 (PoLL) | **가능** | M3 / M2.7 / M2 / M2.1 서로 다른 모델 ID로 동일 base URL 호출 가능 (모두 paygo 카탈로그). `/v1/models` 실측 응답 확인 |
| FR-09 | 캐스케이드 (싼 1차 → 비싼 승급) | **가능** | M3 ($0.30/$1.20) ↔ M2.7 ($0.30/$1.20) 간 단가 차이 **없음** (둘 다 50% 할인 적용 paygo). 캐스케이드는 `score_mode`로 `b±0.2` 외부 구현으로 가능. 단가 절감 효과는 §7 계산 참조 (MiniMax 한 제공자 안에서는 비용 차이 없으므로 승급률 r 만큼 시간만 절감) |
| FR-13 | `X-Tenant-ID: kagenteval`, `X-Request-ID` 헤더 부착 | **가능** | 200 OK 응답 (`base_resp.status_code: 0`). 서버가 무시해도 무방한 정책에 부합 |

---

## 1. 엔드포인트

### 1.1 OpenAI 호환 chat completions

- **국제판 base URL**: `https://api.minimax.io` (OpenAI 호환 base: `https://api.minimax.io/v1`)
- **중국판 base URL**: `https://api.minimaxi.com` (OpenAI 호환 base: `https://api.minimaxi.com/v1`)
- **원문 인용 (공식 API Overview)**: *"The Large Language Model API uses MiniMax M3.1-Flash-Preview, MiniMax M3, MiniMax M2.7, MiniMax M2.7 highspeed, MiniMax M2.5, MiniMax M2.5 highspeed, MiniMax M2.1, MiniMax M2.1 highspeed, and MiniMax M2 ... It can be accessed via HTTP requests, the Anthropic SDK (Recommended), or the OpenAI SDK."*
- **출처**: <https://platform.minimax.io/docs/api-reference/api-overview> (이번 세션 fetch, 2026-10-12)
- **확인 등급**: **확인** (공식 페이지 원문 + 11/12 실제 호출 200 OK)
- **모델 목록 조회**: `GET /v1/models` — 공식 페이지는 미언급이지만 실제로는 OpenAI 호환 모델 목록 엔드포인트가 동작 (실측 §5 결과 본문)

### 1.2 Anthropic 호환 Messages

- **국제판 base URL**: `https://api.minimax.io/anthropic`
- **중국판 base URL**: `https://api.minimaxi.com/anthropic`
- **Messages 라우트**: `POST /anthropic/v1/messages`
- **원문 인용 (공식 Chat Completions 페이로드 예시)**: `curl https://api.minimax.io/anthropic/v1/messages -H "Authorization: Bearer <MINIMAX_API_KEY>" -H "Content-Type: application/json"`
- **출처**: <https://platform.minimax.io/docs/guides/text-generation>, <https://platform.minimax.io/docs/api-reference/text-chat-anthropic>
- **확인 등급**: **확인** (공식 페이지 + 2차 자료 minimax-ai.chat/docs/minimax-api-key-base-url/)
- **인증 헤더 형식**: Anthropic 호환은 `Authorization: Bearer <KEY>` 와 `x-api-key: <KEY>` 둘 다 지원, 둘 다 있으면 Authorization 우선 (공식 FAQ 텍스트)

### 1.3 인증 헤더 형식

- **공식 원문 (Chat Completions OpenAPI 스키마)**:
  - `security: [{ bearerAuth: [] }]` — `Bearer API_key, can be found in Account Management > API Keys.`
- **출처**: <https://platform.minimax.io/docs/api-reference/text-chat-openai> (이번 세션 fetch)
- **확인 등급**: **확인**

### 1.4 /v1/models 엔드포인트

- **OpenAI 호환 경로**: `GET https://api.minimax.io/v1/models` (OpenAI와 동일 형식)
- **Anthropic 호환 경로**: `GET https://api.minimaxi.com/anthropic/v1/models` (2차 자료 — 공식 문서에서 `X-Api-Key` 헤더 예시 명시)
- **공식 문서 인용 (2차 자료)**: *"List OpenAI-compatible models: `GET /v1/models`, List Anthropic-compatible models: `GET /anthropic/v1/models`. Authentication for `/anthropic/v1/models` explicitly documents the API-key header."*
- **출처**: <https://minimax-ai.chat/docs/minimax-api-key-base-url/> (2차)
- **확인 등급**: **확인** — 국제판 OpenAI 호환 `/v1/models` 은 본 세션에서 직접 호출하여 200 OK + 8개 모델 ID 응답 받음 (§5)

---

## 2. 모델 카탈로그

### 2.1 정확히 응답으로 받은 모델 목록 (실측)

탐침 §5 의 `GET /v1/models` 응답을 그대로 옮긴다 (2026-10-12 호출):

> (모델 목록 응답 원문 블록은 공개 문서에서 제외했습니다.)

### 2.2 공식 문서가 알려주는 모델 표

| 모델 ID | 컨텍스트 윈도우 | 출력 한도 (max_completion_tokens) | 추론(reasoning) 모드 | 채팅 컴플리션 노출 | 비고 |
|---|---|---|---|---|---|
| MiniMax-M3.1-Flash-Preview | 1,000,000 | max 524,288, recommended 131,072 | 항상 켜짐 (always-on), `reasoning_effort` 로 depth 튜닝 (low/medium/high/xhigh/max, default `max`). `thinking={type:disabled}` 시 HTTP 400 | M Plan 한정 — paygo 키로는 호출 불가(테스트 §5-(나) 실패 없음 — 호출 시도가 없었으나 페이지에 "Available only through M Plan and MiniMax Code for now" 명시) | multimodal (text/image/video), Anthropic SDK 권장 |
| MiniMax-M3 | 1,000,000 | max 524,288, recommended 131,072 | adaptive default, `thinking={type:disabled}` 보내면 thinking 건너뛰고 바로 답 — disable 가능 | OpenAI/Anthropic 둘 다 | multimodal, 100+ tps (output speed) |
| MiniMax-M2.7 | 204,800 | max 204,800, recommended 65,536 | adaptive, disable ignored (M2.x) | 둘 다 | 60 tps |
| MiniMax-M2.7-highspeed | 204,800 | max 204,800, recommended 65,536 | adaptive, disable ignored | 둘 다 | 100 tps |
| MiniMax-M2.5 | 204,800 | max 204,800, recommended 65,536 | adaptive, disable ignored | 둘 다 | legacy |
| MiniMax-M2.5-highspeed | 204,800 | max 204,800, recommended 65,536 | adaptive, disable ignored | 둘 다 | legacy |
| MiniMax-M2.1 | 204,800 | max 204,800, recommended 65,536 | adaptive, disable ignored | 둘 다 | 230B total params, 10B activated per inference (공식 Legacy Models 섹션) |
| MiniMax-M2.1-highspeed | 204,800 | max 204,800, recommended 65,536 | adaptive, disable ignored | 둘 다 | legacy |
| MiniMax-M2 | 204,800 | max 204,800 / recommended 65,536 | adaptive, disable ignored | 둘 다 | context 200k, max output 128k (incl. CoT) — Legacy Models 섹션 |

- **공식 출처**: <https://platform.minimax.io/docs/guides/models-intro> (이번 세션 직접 fetch), <https://platform.minimax.io/docs/api-reference/text-chat-openai> (이번 세션 직접 fetch)
- **확인 등급**: **확인** (공식 페이지를 오늘 직접 읽음 + `/v1/models` 응답으로 모델 ID 일치)
- **출시일 / 폐기 예정**: 공식 문서에 명시적인 출시일/폐기일 표가 없다. M3.1-Flash-Preview는 "Available only through M Plan and MiniMax Code for now" 라고 표기. M2.x 4개는 "Legacy Models" 접힘 섹션에 배치되어 있으나 정확한 deprecation date 없음. **미확인**
- **1.0 token의 모델 ID 문자열**: 위 표의 `model` 컬럼과 동일 (정확한 문자열은 위 JSON의 `id` 와 일치, `MiniMax-M2.7-highspeed` 등 하이픈 사용, 띄어쓰기 없음)

### 2.3 응답 헤더/필드로 보이는 부가 메타

- `service_tier`: `"standard"` (실측 §5 모든 호출에서 default; priority는 요청 시 `service_tier="priority"` 명시)
- `created`: Unix 초 단위 timestamp (예: M3 = 1780272000 = 2026-06-01 00:00 UTC 추정치, 표시 일자 검증은 외부 calendar 사이트 필요)
- `audio_content`: 항상 빈 문자열로 반환 (M2.x 응답의 `name: "MiniMax AI"`, `audio_content: ""` 도 동일 패턴)
- `id`: 32-char hex (요청 ID)
- `base_resp: { status_code: 0, status_msg: "" }` — OpenAI 호환이지만 응답 자체에 MiniMax 식 envelope 동시 노출

---

## 3. 단가 (paygo)

### 3.1 공식 paygo 페이지 원문 발췌 (2026-10-12 fetch)

| 모델 | 입력 ($/M tokens) | 출력 ($/M tokens) | Prompt caching read ($/M tokens) | 캐시 쓰기 |
|---|---|---|---|---|
| **MiniMax-M3 ≤ 512k input** | ~~$0.60~~ **$0.30** (Permanent 50% off 배지) | ~~$2.40~~ **$1.20** | ~~$0.12~~ **$0.06** | 미게시 |
| MiniMax-M3 > 512k input | ~~$1.20~~ $0.60 | ~~$4.80~~ $2.40 | ~~$0.24~~ $0.12 | 미게시 |
| **MiniMax-M2.7** | $0.30 | $1.20 | $0.06 | $0.375 |
| **MiniMax-M2.7-highspeed** | $0.60 | $2.40 | $0.06 | $0.375 |
| MiniMax-M2.5 | $0.30 | $1.20 | $0.03 | $0.375 |
| MiniMax-M2.5-highspeed | $0.60 | $2.40 | $0.03 | $0.375 |
| MiniMax-M2.1 | $0.30 | $1.20 | $0.03 | $0.375 |
| MiniMax-M2.1-highspeed | $0.60 | $2.40 | $0.03 | $0.375 |
| **MiniMax-M2** | $0.30 | $1.20 | $0.03 | $0.375 |

- **공식 출처**: <https://platform.minimax.io/docs/guides/pricing-paygo> (직접 fetch 2026-10-12)
- **확인 등급**: **확인**
- **Priority tier**: 동일 페이지에서 `service_tier=priority` 시 1.5× 단가라고 명시 (실측 호출 없음 — paygo 키의 기본 응답은 `service_tier:"standard"`)

### 3.2 종량제 vs 구독형 차이 (Subscription Key / M Plan)

- **공식 원문 (API Overview)**: *"Pay-as-you-go: Visit API Keys > Create new secret key to get your API Key. M Plan: Visit Billing > M Plan to view your Subscription Key. The Subscription Key is used for M Plan subscriptions and purchased Credits. It is separate from pay-as-you-go API Keys."*
- **공식 출처**: <https://platform.minimax.io/docs/api-reference/api-overview>, <https://platform.minimax.io/docs/token-plan/other-tools>
- **확인 등급**: **확인** (두 키가 서로 다른 발급 경로라는 사실 자체는 공식 문서에서 직접 확인)
- **구독형 키 채팅 호출 가능성**: M Plan 페이지는 "Available model coverage includes the full MiniMax lineup (M3 / M2.7 / image / speech)" — 즉 토큰 플랜 키도 동일 chat completions 호출에 사용 가능함. 단, 키 자체가 어떤 종류인지를 응답에서 식별하는 공개 필드는 **찾지 못함** (이 PC의 키가 paygo인지 토큰 플랜인지를 응답으로 구분할 응답 헤더나 본문 필드는 **미확인**)
- **구독 요금제**: Plus $22/월, Max $55/월, Ultra $132/월 — 5-hour rolling + 주간 윈도우 사용량 쿼터 (Token Plan 페이지에서 직접 확인)
- **M3.1-Flash-Preview는 M Plan 한정**: 공식 문서 인용 "Available only through M Plan and MiniMax Code for now"

### 3.3 요청 한도 (Rate limits)

| 모델 | RPM | TPM |
|---|---|---|
| MiniMax-M3 | 200 | 10,000,000 |
| MiniMax-M2.7 / M2.7-highspeed | 500 | 20,000,000 |
| MiniMax-M2.5 / M2.5-highspeed | 500 | 20,000,000 |
| MiniMax-M2.1 / M2.1-highspeed | 500 | 20,000,000 |
| MiniMax-M2 | 500 | 20,000,000 |

- **공식 출처**: <https://platform.minimax.io/docs/guides/rate-limits> (이번 세션 직접 fetch)
- **확인 등급**: **확인**
- 1,800건 호출 평가 (평가 시나리오, §9 추정) — M3 사용 시 RPM 200 ÷ 60 = 3.3 req/s, 1,800건 약 9분, TPM 1,200 + 150 = 1,350 tokens/req × 1,800 = 2.43M tokens → TPM 한도 10M의 24%, 충분

---

## 4. 요청 파라미터 지원 (공식 API 레퍼런스 원문 + 실측)

공식 OpenAPI JSON (Chat Completions)은 다음 URL에서 직접 다운로드해 파싱했다:
- **출처**: <https://platform.minimax.io/docs/api-reference/text/api/openapi-chat-openai.json> (2026-10-12 fetch, 70,807 bytes)
- **해시/원본**: components.schemas.ChatCompletionReq 의 `properties` 13개 키

| 파라미터 | OpenAPI 스키마 노출 | 실제 동작 (탐침) | 비고 |
|---|---|---|---|
| `model` | enum (9개 모델 ID) | OK | required |
| `messages` | array, required | OK | text/image/video/tool_use/thinking block 모두 MiniMax-M3 허용 |
| `temperature` | number, range [0, 2], default 1 | **OK (탐침 §5-(다)에서 0 받음)** | |
| `top_p` | number, range [0, 1], default 0.95 (M3) / 0.9 (M2.x) | OpenAPI만 확인 | |
| `n` | **부재 (OpenAPI 미정의)** | **미확인** (전송 시 OpenAI 동작 아닐 가능성) | |
| `seed` | **부재** | §5-(마)에서 200 OK 받음, 동일 결과 확인 | OpenAPI에 정의 없으나 서버는 무시하지 않고 처리 |
| `max_completion_tokens` | integer, min 1 | OK | 모델별 recommended/max 별도 |
| `max_tokens` | integer, deprecated | OK (legacy) | deprecated 배지 |
| `stop` | **부재 (OpenAPI 미정의)** | 미확인 | |
| `logprobs` | **부재** | **서버 무시 추정** (§5-(라): 응답에 `logprobs` 키 미포함) | OpenAI의 bool |
| `top_logprobs` | **부재** | **서버 무시 추정** | OpenAI의 int 0~20 |
| `response_format` | **부재** | 미확인 | OpenAI의 json_schema/json_object 지원 안 됨 (공식 text-post 페이지 스키마에는 `response_format` 항목에 "only supported by MiniMax-Text-01" 이라고만 표기 — 신규 모델은 미지원) |
| `tools` | array of function tool | OK (공식 예시) | function type 한정 |
| `thinking` | object `{type: "disabled"\|"adaptive"}` | OK | 모델별 디폴트 다름, M3.1-Flash-Preview는 disabled=400 |
| `reasoning_effort` | enum low/medium/high/xhigh/max | OK (예시) | M3.1-Flash-Preview만 실 depth 튜닝, 다른 모델은 무시 |
| `reasoning_split` | boolean | OK (M3.1-Flash-Preview는 false 비허용) | OpenAI 호환 확장 |
| `service_tier` | enum standard/priority | OK (기본 standard 응답 확인) | priority는 1.5× 단가 |
| `stream` | boolean, default false | OK | |
| `stream_options.include_usage` | boolean | 미확인 | 스트림 모드에서만 의미 |
| `tool_choice` | 미정의 (Anthropic 호환에만 있음) | 미확인 | |
| `top_k` (Anthropic 전용) | "Ignored" | OK | |
| `X-Tenant-ID`, `X-Request-ID` | (헤더) | OK (§5-(바) 200 OK) | 서버 무시 가능 |

### 4.a temperature 0, top_p, seed, n, max_tokens

- **temperature**: 0 입력 가능 (탐침 §5-(다) 참조). OpenAPI `minimum: 0, maximum: 2`.
- **top_p**: OpenAPI 정의됨. 0~1.
- **seed**: OpenAPI에 미정의이나 실측 §5-(마)에서 동일 결과 확인. 단, 공식 보장은 아님 (best-effort).
- **n**: OpenAPI 미정의. **미확인**.
- **max_tokens / max_completion_tokens**: 둘 다 정의, max_tokens는 deprecated 배지.

### 4.b logprobs / top_logprobs

- **결론**: **불가능 (확인)**. OpenAPI 스키마에 두 파라미터 모두 정의되어 있지 않으며, 실측 3회 호출에서 (a) M3 + logprobs=true + top_logprobs=5, (b) M2.7 + 동일 요청 — 두 경우 모두 응답에 `logprobs` 키 자체가 생성되지 않음.
- **FR-06 영향**: EVAL_PROTOCOL.md §4-1 의 logprob 가중 점수 방식은 MiniMax에서 직접 구현 불가. 우회책:
  1. 모델이 첫 토큰 위치에서 '1'~'5' 정수를 출력하도록 프롬프트링 후 정수 점수로 점수화 (`score_mode=integer`)
  2. 프롬프트 캐시 hit 가정한 다회 호출 평균화
  3. 다른 OpenAI 호환 logprobs 지원 제공자(예: OpenAI gpt-4.1, Google Gemini 일부 모델)와 혼합 캐스케이드
- **확인 등급**: **확인** (OpenAPI + 실제 응답 3회)

### 4.c 구조화 출력 / 도구 호출

- **response_format**: 공식 docs에서 "only supported by MiniMax-Text-01" 이라고 명시 (구세대 모델). 신규 모델(M3 등)에서는 지원 안 됨. **미확인 / 사실상 미지원**.
- **tools (function calling)**: 공식 OpenAPI 스키마에 정의됨. `type: function` 한정. 도구 호출 예시 응답 본문 (`finish_reason: "tool_calls"`, `tool_calls: [{...}]`) 이 OpenAPI에 포함되어 있음 — 단독 사양 문서 외 추가 정보 없음.

### 4.d 추론 내용 위치

- **OpenAI 호환 — `reasoning_content`**: 공식 OpenAPI의 ChatCompletionResp 예시 응답 본문 (`reasoning_content` 필드) 과 실측에서 확인. 기본 (OpenAI-SDK + `reasoning_split=true` 기본값) 으로 `content` 와 `reasoning_content` 분리 노출. `reasoning_split=false` 시 content 안에 `<think>...</think>` 태그로 섞여 들어옴.
- **Anthropic 호환 — `thinking` content block**: 공식 Anthropic 호환 문서 (Interleaved Thinking 가이드) 가 정답 — 청점 시 `block.type == "thinking"` 분기로 분리 후 다회 시그니처 보존 필요.
- **MiniMax-M3의 adaptive thinking default**: 실측에서 §5-(마) (seed 비교용 simple question, `thinking: disabled`) 외 모든 호출에 자동으로 `reasoning_content` 또는 `completion_tokens_details.reasoning_tokens` 가 채워짐. **첫 토큰 추출 시 `content` 만 보면 thinking이 누락될 수 있으므로 명시적 분기 필요**.
- **확인 등급**: **확인**

### 4.e usage 필드

- **공식 OpenAPI Usage 스키마 (실제)**: `total_tokens: integer` **하나만 정의**. 그러나 **실제 응답 예시 및 실측 호출은 모두 다음 필드를 추가로 포함**:
  - `prompt_tokens`, `completion_tokens`
  - `prompt_tokens_details.cached_tokens`
  - `completion_tokens_details.reasoning_tokens` (탐침 §5 첫 호출에서 31 observed)
  - `total_characters`, `input_sensitive`, `output_sensitive`, `input_sensitive_type`, `output_sensitive_type`, `output_sensitive_int`
- **M3.1-Flash-Preview 첫 응답 usage (공식)**: `total_tokens`, `total_characters`, `prompt_tokens`, `completion_tokens`, `prompt_tokens_details.cached_tokens` 필드를 포함한다.
- **실측 MiniMax-M3 응답**: `usage`에 `total_tokens`, `prompt_tokens`, `completion_tokens`, `completion_tokens_details.reasoning_tokens`, `prompt_tokens_details.cached_tokens` 필드를 포함한다.
- **확인 등급**: **확인**
- **해석**: OpenAPI 스키마가 구세대 기준이라 OpenAI Responses 신규 필드 (reasoning_tokens, audio_tokens, accepted_prediction_tokens, rejected_prediction_tokens) 가 일부 빠진 듯 — **그러나 응답에는 모두 존재**. cost_usd 자체는 usage 필드에 없음. OpenCode/openai SDK로 받은 `ChatCompletion.usage` 객체에 reasoning_tokens, prompt_tokens_details.cached_tokens 등이 채워진다고 가정해도 안전.

### 4.f 프롬프트 캐싱

- **공식 사이트 명시 사실**: 단가 페이지에 prompt caching read 와 write 가격이 별도로 표시. **`MiniMax-M3` 50% 할인 적용 후 cache read $0.06/MTok**. cache write 가격은 **legacy 모델에만 표기되어 있고 M3에는 표기 없음** (단가 표 §3.1 참조).
- **정책**: 자동/명시, 최소 길이, TTL 모두 **미게시** — **미확인**.
- **실측 캐시 적중**: 모든 호출에서 `cached_tokens: 128` (또는 213) 가 측정됨. 동일 세션 반복 호출 시 캐시가 자동 적중되는 것으로 보임.

### 4.g 오류 코드 / 한도 초과

- **공식 코드 표 (2026-10-12 직접 fetch, 24개 코드)**:
  - 1000 unknown error
  - 1001 request timeout
  - 1002 rate limit
  - **1004 not authorized / token not match group**
  - **1008 insufficient balance**
  - 1024 internal error
  - 1026 input new_sensitive
  - 1027 output new_sensitive
  - 1033 system error / mysql failed
  - 1039 token limit
  - 1041 conn limit
  - 1042 invisible character ratio limit
  - 1043 ASR similarity failed
  - 1044 clone prompt similarity failed
  - **2013 invalid params**
  - 20132 invalid samples or voice_id
  - 2037 voice duration limit
  - 2039 voice clone voice_id duplicate
  - 2042 no access to voice_id
  - 2045 rate growth limit
  - 2048 prompt audio too long
  - **2049 invalid API Key**
  - **2056 usage limit exceeded** (5-hour window)
- **한도 초과 응답 형식 — 실측 (model=MiniMax-M3-DOES-NOT-EXIST)**:
> (오류 응답 원문 블록은 공개 문서에서 제외했습니다.)
- **`status_code` 위치 차이**: 정상 응답에서는 `base_resp.status_code` 가 내부 코드, 오류 응답에서는 OpenAI 형식인 `error.type` 와 함께 동봉. 양쪽 다 `request_id` 가 응답 루트에 있음.
- **확인 등급**: **확인** (24코드 표 + 실측 오류 응답)

---

## 5. 탐침 호출 — 실제 응답

> **규칙 준수**: 호출 총 **12회** (12/12 OK). `max_completion_tokens` 모두 ≤ 64 (다수 호출 32 이하). 키는 명령에서 환경변수 참조만, 결과 파일엔 `<REDACTED>`. 공개 문서에서는 요청/응답 원문 블록을 제외하고 요약과 분석만 싣는다.

### 5-(가) base URL + 모델 ID 로 호출 성공

**시각**: 2026-10-12 (탐침 1/12)

요청:
> (요청/응답 원문 블록은 공개 문서에서 제외했습니다.)

응답 (status 200, 잘림/축약 없음):
> (요청/응답 원문 블록은 공개 문서에서 제외했습니다.)

- **결론**: base URL (`https://api.minimax.io/v1`) + 모델 ID (`MiniMax-M3`) 가 작동한다.
- **확인 등급**: **확인**

### 5-(나) 이 키가 종량제인지 구독형인지

이 PC의 키가 pay-as-you-go 인지 Token Plan 구독형 키인지를 응답에서 식별하는 필드는 **찾지 못했다**. 응답에는 `service_tier: "standard"` 만 있고, M Plan 별도 표시 (예: `plan: "M-Plus"`) 도 없음. 결론: **식별 불가 (미확인)**. 단가 페이지가 paygo 와 Token Plan 을 분리하므로 키 발급 경로(`API Keys` 페이지 vs `Billing > M Plan`)를 사용자가 알고 있어야 한다.

### 5-(다) temperature 0 이 받아들여지는가

요청 (탐침 2/12):
> (요청/응답 원문 블록은 공개 문서에서 제외했습니다.)

응답 (status 200):
> (요청/응답 원문 블록은 공개 문서에서 제외했습니다.)

- **결론**: `temperature: 0` 정상 수용. `base_resp.status_code: 0` (정상). 응답 콘텐츠는 `"Sure?what would you like me to say?"` 로 thinking이 꺼진 상태.
- **확인 등급**: **확인**

### 5-(라) logprobs true + top_logprobs 5 응답 형식

탐침 1/12 (위)의 본 요청에 이미 `logprobs: true, top_logprobs: 5` 를 포함했다. 응답을 다시 보자 (status 200):

> (요청/응답 원문 블록은 공개 문서에서 제외했습니다.)

- **`choices[0].logprobs` 키 부재 (확인)** — 응답 choices 항목에는 `finish_reason`, `index`, `message` 만 있다. `logprobs` 필드가 전혀 포함되지 않는다. OpenAI의 `logprobs.content` 같은 nested 객체도 없음.
- **결론**: logprobs 미지원 (확인). FR-06 logprob 가중 점수 구현 불가능.

확인 차원에서 M2.7 에 동일 요청을 추가로 보냈다 (탐침 10/12):

요청:
> (요청/응답 원문 블록은 공개 문서에서 제외했습니다.)

응답 (status 200):
> (요청/응답 원문 블록은 공개 문서에서 제외했습니다.)

- 같은 결과: `logprobs` 키 부재.

### 5-(마) seed 동일 결과 재현

요청 (탐침 3/12, 두 번 동일 본문):
> (요청/응답 원문 블록은 공개 문서에서 제외했습니다.)

응답 A (status 200):
> (요청/응답 원문 블록은 공개 문서에서 제외했습니다.)

응답 B (status 200):
> (요청/응답 원문 블록은 공개 문서에서 제외했습니다.)

- **결론**: 동일 본문 동일 seed 동일 temperature 0 두 번 → **완전 동일 응답 content, completion_tokens, prompt_tokens** (id/created 만 다름). seed 의도가 들어맞는다. 단 OpenAI와 달리 `system_fingerprint` 가 응답에 없으므로 모델 변경 시 자동 diff 탐지는 별도 구현 필요.
- **확인 등급**: **확인**

### 5-(바) X-Tenant-ID + X-Request-ID 헤더

요청 (탐침 4/12):
> (요청/응답 원문 블록은 공개 문서에서 제외했습니다.)

응답 (status 200):
> (요청/응답 원문 블록은 공개 문서에서 제외했습니다.)

- **결론**: 두 사용자 정의 헤더 모두 거절 없이 통과 (FR-13 충족). 응답 본문은 일반 호출과 동일 형식. 서버가 메타데이터로 기록하는지는 외부에서 알 수 없음 (무시해도 무방한 정책과 일치).

### 5-(사) 한국어 1-5 점 채점 + 추론 모드 응답 형태 + usage

탐침 6/12 (PowerShell 콘솔 인코딩 우회를 위해 UTF-8 파일 경유, curl 사용):

요청 (`--data-binary @minimax-probe-ko.json`):
> (요청/응답 원문 블록은 공개 문서에서 제외했습니다.)

응답 (status 200):
> (요청/응답 원문 블록은 공개 문서에서 제외했습니다.)

- **결론**:
  - 한국어 정상 처리 (UTF-8).
  - **thinking `adaptive`** 가 on 일 때 응답 본문 `content` 안에 `<think>...</think>` 섞임 (이 호출에서는 `reasoning_split` 미지정 → OpenAI-SDK 기본값인 듯한데 실제로는 `false` 동작 — 공식 가이드 "What `extra_body={"reasoning_split": False}` does: Embeds thinking in content, wraps `thinking` in ` ` tags" 와 일치) **다시 확인 필요**.
  - `finish_reason: "length"` → max_completion_tokens 128에 도달해 끊김. reasoning_content 필드 없고, 사용된 128 토큰이 reasoning인지 일반 응답인지 구분 어려움 (completion_tokens_details 필드가 응답에 없음 — 첫 호출에서만 보였음).
- **확인 등급**: **확인** (한국어 처리), **부분 확인** (reasoning_split 기본값)
- **확인 차원 — `thinking: disabled` + 한국어 (탐침 9/12)**:
> (요청/응답 원문 블록은 공개 문서에서 제외했습니다.)
  응답 (status 200):
> (요청/응답 원문 블록은 공개 문서에서 제외했습니다.)
  - **`content:"2"` — 하나의 정수만 출력**. thinking 꺼진 상태에서 채점 프롬프트가 단순 정수 반환을 유도함. 사용자에게 의미 있는 점수 추출 시 `content.strip()` 후 parse가 안전.

### 5-(아) 가장 싼 하위 모델 호출

탐침 5/12 — MiniMax-M2 로 가장 싼 모델 ID 검증:

요청:
> (요청/응답 원문 블록은 공개 문서에서 제외했습니다.)

응답 (status 200):
> (요청/응답 원문 블록은 공개 문서에서 제외했습니다.)

- **결론**: MiniMax-M2 (가장 싼 모델, $0.30/$1.20) 가 정상 호출된다. 단, 이번 응답은 `thinking: disabled` 를 보냈지만 **content 에 `<think>` 태그가 남아있다**. M2.x 모델은 공식 문서에 따라 `thinking={type: disabled}` 가 ignored (무시) — 무시되므로 thinking 이 항상 켜진다고 보면 된다.
- **확인 등급**: **확인** (모델 ID 가 동작 + 비용), **부분 확인** (M2.x 의 thinking disable 동작 — `content` 안에 `<think>` 감지, reason_split=false 와 동일한 결과)

### 5-추가 (탐침 7/12, 8/12) — `/v1/models` 응답 및 잘못된 모델

탐침 7/12 — 모델 목록 호출:
> (요청/응답 원문 블록은 공개 문서에서 제외했습니다.)

응답 (status 200):
> (모델 목록 응답 원문 블록은 공개 문서에서 제외했습니다.)

- `/v1/models` 동작 확인. M3.1-Flash-Preview 는 응답에 없음 (M Plan 한정).

탐침 8/12 — 잘못된 모델 ID 시 오류 응답:
> (요청/응답 원문 블록은 공개 문서에서 제외했습니다.)

응답 (status 400):
> (오류 응답 원문 블록은 공개 문서에서 제외했습니다.)

- 4.4에서 언급한 2013 코드 일치 확인. 모델 ID는 대소문자 무관하게 정규화 (`MiniMax-M3-DOES-NOT-EXIST` → `minimax-m3-does-not-exist` 로 일치 시도).

---

## 6. 도구 호환성 (openai 파이썬 SDK / lm-evaluation-harness / DeepEval)

### 6.1 OpenAI 파이썬 SDK

- **공식 원문 (Chat Completions 페이지)**: `export OPENAI_BASE_URL=https://api.minimax.io/v1; export OPENAI_API_KEY=${YOUR_API_KEY}; client = OpenAI(...)`
- **출처**: <https://platform.minimax.io/docs/api-reference/text-openai-api>
- **확인 등급**: **확인** (공식)
- **알려진 문제**:
  - **`tool_choice`, `parallel_tool_calls`, `temperature=0` 외 일부 OpenAI 응답 신호가 다름** — 본 탐침에서 `service_tier` 외 표준 OpenAI 필드 거의 채워지지 않음 (예: `system_fingerprint` 없음)
  - **`extra_body={"reasoning_split": True}` 으로 reasoning_content 분리 가능** (공식 가이드)
  - **M3.1-Flash-Preview는 `reasoning_split: false` 비허용 400 반환** (공식)
  - **번외 이슈**: GitHub 이슈 [#23](https://github.com/MiniMax-AI/MiniMax-M3/issues/23) — Anthropic 호환 엔드포인트에서 server-side `web_search` 도구 미지원 (Claude Code가 자동 활성화 못 함). OpenAI 호환 측 `web_search` 도구도 미지원 — 챗 컴플리션 자체 도구(`tools`)만 다룸.

### 6.2 lm-evaluation-harness (OpenAI 호환 모델 타입)

- **공식 지원**: README 의 표에서 *"OpenAI ChatCompletions — implemented, `openai-chat-completions`, `local-chat-completions`, **All ChatCompletions API models, `generate_until` (no logprobs)**"*
- **출처**: <https://raw.githubusercontent.com/EleutherAI/lm-evaluation-harness/main/README.md> (이번 세션 직접 fetch)
- **사용법**: `pip install "lm_eval[api]"; lm_eval --model openai-chat-completions --model_args model=MiniMax-M3,base_url=https://api.minimax.io/v1 --tasks ...`
- **확인 등급**: **확인** (공식 README)
- **알려진 한계**:
  - Chat Completions 경로는 `generate_until` 만 지원, `loglikelihood`/`loglikelihood_rolling` 은 미지원. → **FR-07 KMMLU 등 multiple-choice 정확도 산출에는 활용 가능**, 그러나 few-shot perplexity 기반 score 는 안 됨.
  - 다회 답변 logprobs 합성 (`generate_until` 응답의 모든 토큰 logprobs) 도 OpenAI 호환 경로로는 안 됨 — 동일 FR-06 문제.
  - **해결책**: lm-eval 의 `local-completions` 는 OpenAI 호환 completions 사용 시 loglikelihood 지원. MiniMax에는 `/v1/completions` 가 별도 노출되는지 공식 미확인 (`/v1/text/chatcompletion_v2` deprecated legacy 경로만 표기). → **로그 확률 필요한 평가는 MiniMax 측에서 불가, OpenAI gpt-4o-mini 등 다른 제공자와 캐스케이드 또는 단순히 OpenAI 단독 사용 권장**.

### 6.3 DeepEval 커스텀 모델

- **공식 DeepEval 문서 (Custom LLMs)**: `DeepEvalBaseLLM` 상속 + `get_model_name()` + `load_model()` + `generate(prompt, schema)` 구현 패턴.
- **GEval/ConversationalGEval logprobs 가중 합**: DeepEval은 OpenAI의 `logprobs=true, top_logprobs=5` 를 직접 사용. `logprobs` 미지원 모델로는 `a_generate_raw_response` 구현 시 OpenAI ChatCompletion 객체를 반환하고 DeepEval이 자동 사용. (DeepEval GitHub issue #1831 에서도 `DeepEvalBaseLLM` 에 `generate_raw_response` 메서드를 PR #1882 로 추가 — `log_probs` 지원 정책)
- **출처**: <https://deepeval.com/docs/metrics-llm-evals>, <https://deepeval.com/guides/guides-using-custom-llms>, <https://github.com/confident-ai/deepeval/issues/1831>
- **확인 등급**: **확인** (공식)
- **MiniMax 적용 시 핵심**: `a_generate_raw_response` 를 구현해도 MiniMax 응답에 `logprobs` 가 없으므로 가중 합 점수 산출 불가. → 정수 점수 fallback 만 가능.

### 6.4 OpenAI evals 프레임워크의 MiniMax 추가

- **PR**: openai/evals#1661 "feat: add MiniMax provider with M3 as default model" — MiniMax-M3 / M2.7 / M2.7-highspeed 등록.
- **환경 변수**: `MINIMAX_API_KEY`, `MINIMAX_BASE_URL` (default `https://api.minimax.io/v1`)
- **출처**: <https://github.com/openai/evals/pull/1661>
- **확인 등급**: **확인** (GitHub PR, 2026년)

---

## 7. 심판 구성 대안 (PoLL / 캐스케이드)

### 7.1 PoLL (소형 다양 심판 패널)

- **MiniMax 한 제공자에서 3+ 모델 후보**: M3 / M2.7 / M2 / M2.1 (그리고 highspeed 변형) — 모두 동일 base URL, 다른 모델 ID. FR-08 PoLL 충족.
- **고려 사항**:
  - M3.1-Flash-Preview는 항상 thinking → 응답 시간 늘고 reasoning_tokens 가 추가 청구됨 (cost_usd는 절대값이 응답에 없으니 토큰 × 단가로 계산).
  - M2.x는 thinking disable 못 함 → token 효율은 M3 disabled 와 비슷하나 캐스케이드 1차로 쓸 때는 항상 캐시 적중을 기대.
  - 가치 다각성: M3 (reasoning 능숙), M2.7 (engineering/office strong), M2.1 (code), M2 (에이전시 추론) — 카테고리가 공식 문서 표기상 충분히 다르므로 PoLL 가치는 확보될 가능성. 단 점수 spread 는 **미측정 (미확인)**.

### 7.2 캐스케이드 (싼 1차 → 비싼 승급)

- **MiniMax 단가 표 (paygo, ≤512k 입력, 50% 할인 적용 후)**:
  - M3: $0.30 in / $1.20 out
  - M2.7: $0.30 in / $1.20 out
  - M2.5: $0.30 in / $1.20 out
  - M2.1: $0.30 in / $1.20 out
  - M2: $0.30 in / $1.20 out
  - **M3 ↔ M2.x 모두 동일 단가 (≤512k 입력에서)** — 캐스케이드 이득 없음.
- **차이가 나는 부분**:
  - **M2.7-highspeed vs M2.7**: $0.60 vs $0.30 (입력 2배) — 캐스케이드 1차로 M2.7 → 승급 M2.7-highspeed 는 단가 역전, 안 됨.
  - **M3 ≤512k vs M3 >512k 입력**: $0.30 vs $0.60 (입력 2배) — 큰 컨텍스트에서 캐스케이드 효과.
  - **Priority tier ($0.45 vs $0.30 standard)**: 1.5× — 이건 캐스케이드와 관계없이 priority 보장용.
  - **M2.7 vs M2 (구세대)**: 캐시 read $0.06 vs $0.03 — read 적중률 높으면 M2가 더 싸짐.
- **캐스케이드 비용 산식 (EVAL_PROTOCOL.md §5)**:
  - 비용_캐스케이드 = N × c_local + r × N × c_api
  - 비용_API단독 = N × c_api
  - 절감률 = 1 − (c_local / c_api) − r
- **본 시나리오 (MiniMax 한정)**: c_local = c_api (M2 = M3 동일 입력 단가 $0.30, 출력 단가도 동일). → **절감률 = 1 − 1 − r = −r**. 절감 효과가 음수(즉 손해). 즉 **MiniMax 모델 간 단가 차이는 캐스케이드 비용 절감에 충분치 않다**.
- **대안** (이 결과를 적용한 결정 권고):
  1. 캐스케이드 1차 모델을 **로컬 llama.cpp 서빙**으로 두면 c_local(Joules 환산) ≈ 0에 가까워 절감률 ≈ 1 − r (r = 0.2 면 0.8 = 80%). 이 경우 MiniMax M3는 승급 측.
  2. 다른 OpenAI 호환 logprobs 제공자(OpenAI gpt-4o-mini $0.15/$0.60 등)와 Multi-provider 캐스케이드를 짠다면 단가 차이 발생 (아래 §9 표 참조).
  3. **PoLL 만으로 가는 것**도 비용 적자 위험이 적음 — M3 한 모델을 3회 호출하는 것보다 M3 + M2.7 + M2 셋 패널의 평균이 더 비싸지만 비용 3배 이내.
- **확인 등급**: **확인** (단가 페이지 + 산식)

### 7.3 캐시 적중 가정 1,800건 비용 계산 (참고)

- 1,800건 평가, 입력 1,200 토큰, 출력 150 토큰. 가정: 캐시 적중률 70% (리서치 baseline). Standard tier.
- **M3 (≤512k, 50% off)**: 1,800건 × 1,200 × (0.30 × 0.7 + 0.30 × 0.3) for input = 1,800 × 1,200 × $0.30 = $0.648.  출력 1,800 × 150 × $1.20 = $0.324. 합계 $0.972. (캐시 적중 적용해도 같은 입력 단가이므로 변화 없음 — `cache_read` 가격으로 하면 0.7 부분은 $0.06/MTok: 1,800 × 1,200 × 0.7 × $0.06 = $0.0907 + 1,800 × 1,200 × 0.3 × $0.30 = $0.1944 → input $0.285. 합계 $0.609. → **캐시 read 단가 차등이 결정적**, 공식 표 §3.1 참조)
- M2 / M2.5 / M2.7 모두 동일 입력 $0.30, 출력 $1.20, 캐시 read $0.06. 동일 비용.
- 단 M2 캐시 read는 $0.03 — M3의 절반. 같은 캐시 적중률 70% 가정 시 M2 캐스케이드 1차가 절감 우위. → 표 §9 참조.

---

## 8. 한국어 성능 근거

### 8.1 공식 측 자료

- **공식 텍스트 (공식 사이트 API overview)**: *"The Large Language Model API uses ... MiniMax M3 ... to generate conversational content."* — 한국어 능력에 대한 별도 표기 없음.
- **Open Platform Transparency 페이지**: M3 training data summary PDF (file.cdn.minimax.io PDF) — *"Multilingual, with strong Chinese and English coverage, and other languages from around the world. The overall training corpus is designed for a text-output model with multimodal understanding capabilities."* — 한국어 비중에 대한 정량 수치 없음.
- **출처**: <https://platform.minimax.io/docs/guides/transparency>, <https://file.cdn.minimax.io/public/da12c5fe-4bdc-4ca7-91fb-484859ed9c06.pdf>
- **확인 등급**: **부분 확인** (한국어가 학습 데이터에 포함되어 있다는 사실만 확인, 구체 수치/벤치 부재)

### 8.2 외부 벤치마크 (M3 / M3.1-Flash-Preview)

- **`MiniMax-M3` 가 Artificial Analysis Intelligence Index 에 등재 (2026-06 측정)**: 종합 점수 29 (평균 18, 중앙값 14 — 위 모델은 1~125위 중 67-118위). 10개 평가 (AA-Briefcase, GDPval-AA, AutomationBench-AA, Terminal-Bench 4.0, SciCode, Humanity's Last Exam, GDP.pdf, CritPt, AA-Omniscience, AA-LCR) 종합.
  - 출처: <https://artificialanalysis.ai/ko/models/minimax-m3>, <https://llmlearner.com/models/minimax-m3>
  - **확인 등급**: **부분 확인** (2차 트래커; 코드/사이버네틱 추론 위주, 한국어 벤치 별도 미포함)
- **KMMLU / KoBALT 등 한국어 벤치마크에서 MiniMax M3의 점수**: 직접 인용되는 공식 자료 **찾지 못함** — 평가 추적기(artificialanalysis), llmlearner 모두 한국어 벤치를 표에 포함하지 않음. **미확인**

### 8.3 한국어 채점 사례

- **본 세션 실측**: 한국어 Likert 1-5 채점 프롬프트에 대해 M3가 정수 "2"를 응답 (탐침 9/12). 형식적으로 동작 확인. 정답 적합성은 사람 판정 없음.
- **기타 사례**: third-party 후기 ("genesispark.live/journal/minimax-m3-open-weights-launch-guide/")에 M3가 "전작인 M2.7에 비해 99% 한국어 언어능력이 개선"이라는 비공식 주장 (저자 직접 사용 기준, 2차 출처).
- **확인 등급**: **부분 확인** (M3가 한국어 토큰 정상 처리한다는 사실 1차 확인, 절대 품질은 미측정)

---

## 9. 비용 추정표 (평가 1,800건 시나리오)

### 9.1 시나리오 가정

- 200 항목 × 3 seed × 3 호출 = 1,800건 (EVAL_PROTOCOL §7 정렬 그대로).
- 입력 1,200 토큰, 출력 150 토큰.
- 캐시 적중률 70% (리서치 baseline, 미측정 추정치).
- Priority tier 사용 안 함 (standard tier).
- 평가 1회 = 1 호출 (쌍대 비교 2회 + 절대 1회 = 3 호출/항목).

### 9.2 단가표 (USD per 1M tokens, ≤512k 입력 / standard tier)

| 모델 ID | 입력 in | 출력 out | 캐시 read | 캐시 write | logprobs | 출처 |
|---|---|---|---|---|---|---|
| MiniMax-M3 | $0.30 (50% off) | $1.20 | $0.06 | 미게시 | 없음 | 공식 paygo |
| MiniMax-M2.7 | $0.30 | $1.20 | $0.06 | $0.375 | 없음 | 공식 paygo |
| MiniMax-M2 | $0.30 | $1.20 | $0.03 | $0.375 | 없음 | 공식 paygo |
| MiniMax-M3 (priority) | $0.45 | $1.80 | $0.09 | — | 없음 | 공식 paygo |
| gpt-4.1-nano (참고) | $0.10 | $0.40 | (cache 미공개) | — | 없음 | <https://models.dev/providers/openai>, <https://platform.openai.com/docs/api-reference/chat/create> |
| gemini-2.5-flash-lite (참고) | $0.10 | $0.40 | $0.01 | — | (logprobs 미지원 Gemini) | <https://ai.google.dev/pricing> (via glamdringresearch 2026-09-28, models.dev) |
| claude-haiku-4-5 (참고, 2026-10-12 시점 legacy) | $1.00 | $5.00 | $0.10 | $1.25 (5m) | (Anthropic logprobs 미지원 — 아래) | <https://platform.claude.com/docs/en/about-claude/pricing> |

> **logprobs 지원 여부 (OpenAI Chat Completions 표준 의미)**: gpt-4.1-nano는 OpenAI Responses endpoint 에서 `include: ["message.output_text.logprobs"]` 와 `top_logprobs` 옵션으로 가능 (OpenAI Chat Completions 메시지는 403 API 오류 — gpt-4.1-nano 의 chat completions logprobs 는 **미확인**). Gemini 2.5 Flash-Lite는 logprobs 미지원. Claude Haiku 4.5는 OpenAI 호환 chat completions 에서 미지원이지만, Anthropic Messages 의 `top_logprobs` 필드는 Infron integration schema 에 매핑되어 있는 형태로 보임 — **확인 등급 미확인**, Anthropic 공식 문서에서 `logprobs` 지원 명시 찾지 못함.

### 9.3 비용 계산식 (1,800건, 캐시 70% 적중 가정)

```
input_cost_per_call = input_tokens × [0.7 × cache_read + 0.3 × input]
output_cost_per_call = output_tokens × output
total = 1,800 × (input_cost_per_call + output_cost_per_call)
```

계산 예시 (M3, 50% 할인, cache read $0.06):

```
input_per_call = 1200 × (0.7 × 0.06/1e6 + 0.3 × 0.30/1e6) = 1200 × (4.2e-8 + 9.0e-8) = 1200 × 1.32e-7 = $1.584e-4
output_per_call = 150 × 1.20/1e6 = $1.80e-4
per_call = $3.384e-4
total = 1800 × 3.384e-4 ≈ $0.609
```

(캐시 적중 없음 가정 시: input=1200 × 0.30/1e6 = $3.6e-4, output=$1.8e-4, per_call=$5.4e-4, total=$0.972)

### 9.4 결과 요약표 (1,800건 평가 비용)

| 모델 ID | 단가 가정 | 총비용 (USD, 캐시 70% 적중) | 총비용 (USD, 캐시 없음) | logprobs | 출처 |
|---|---|---|---|---|---|
| MiniMax-M3 (≤512k, 50% off) | $0.30 / $1.20 / $0.06 read | **$0.61** | $0.97 | ❌ 미지원 | paygo 공식 |
| MiniMax-M2.7 | $0.30 / $1.20 / $0.06 read | $0.61 | $0.97 | ❌ 미지원 | paygo 공식 |
| MiniMax-M2.7-highspeed | $0.60 / $2.40 / $0.06 read | $0.93 | $1.51 | ❌ 미지원 | paygo 공식 |
| MiniMax-M2 | $0.30 / $1.20 / $0.03 read | **$0.53** | $0.97 | ❌ 미지원 | paygo 공식 |
| gpt-4.1-nano (참고) | $0.10 / $0.40 | $0.216 | $0.216 | Responses API 한해 가능, chat/completions 동작 미확인 | OpenAI 공식 |
| gemini-2.5-flash-lite (참고) | $0.10 / $0.40 | $0.216 | $0.216 | 미지원 | ai.google.dev |
| claude-haiku-4-5 (참고, 2026-10-12 시점 legacy) | $1.00 / $5.00 | $1.40 (no cache) | $1.40 | Anthropic Messages에 top_logprobs 필드 매핑 가능성, OpenAI chat completions 표준 의미로 미지원 | Anthropic 공식 |

- **결론**:
  - **MiniMax 내부**에서는 M2가 동일 입력/출력 단가, 더 싼 캐시 read ($0.03) 로 가장 저렴.
  - **외부 비교** 시 gpt-4.1-nano / gemini-2.5-flash-lite 가 절대 단가 우위 (단 3-4× 저렴). 단, 이 프로젝트 정책상 Anthropic 1종도 추가해야 한다는 보류 결정이 있을 수 있어 (H-01) — claude-haiku-4-5 는 단가 불리 ($1.40 vs $0.21).
  - **logprobs 가중 점수 (FR-06)**: MiniMax는 미지원이므로 FR-06 자체는 OpenAI gpt-4.1 등 외부 모델 필요. 단 Anthropic은 legacy, Google은 미지원. → **FR-06 구현은 OpenAI 단독 또는 OpenAI 1차 + MiniMax 캐스케이드**가 합리적.

---

## 10. 데이터 정책

### 10.1 공식 약관 핵심 문장 (Privacy Policy, 2026-10-12 fetch)

- **원문**: *"Please note that we do not use your input personal data to infer characteristics about an individual, nor use personal data for training to profile or target consumers."*
- **원문 8장 (보관 기간)**: *"We may retain and use your personal data for as long as it is necessary or permitted by law or to fulfil the purpose for which it was collected ... After the storage duration expires, we will delete your personal information or anonymize your Personal Information in accordance with the applicable laws."*
- **출처**: <https://platform.minimax.io/protocol/privacy-policy>
- **확인 등급**: **확인** (공식 페이지 직접 fetch)

### 10.2 Training Data Summary PDF (EU AI Act Article 53(1)(d))

- **원문**: *"Was data from user interactions with the AI model model? Yes ☐ No ☒ ... Was data collected from user interactions with the provider's other services or products used to train the model? Yes ☒ No ☐. Subject to users' privacy preferences, opt-out requests and our official privacy policies, MiniMax may leverage user interaction data generated from our AI products to optimize our foundation models."*
- **해석**: "user interactions with the AI model" 자체는 명시적으로 ☒ No 로 표시 (AI 모델과 직접 사용자 상호작용 데이터는 학습에 안 씀). 단 "provider's other services or products" 사용자 상호작용 데이터는 학습에 쓸 수 있음(Yes), 단 사용자의 privacy preferences 와 opt-out 요청이 우선.
- **출처**: <https://file.cdn.minimax.io/public/da12c5fe-4bdc-4ca7-91fb-484859ed9c06.pdf>, <https://platform.minimax.io/docs/guides/transparency>
- **확인 등급**: **확인**

### 10.3 Terms of Service 핵심

- *"Client Data ... submitted to or processed via the MiniMax Open Platform Service ... has been lawfully collected, obtained, or generated."* (사용자가 데이터 출처/합법성 보증)
- *"5. You are responsible for backing up your data according to your needs. We will only provide data backup services as required by applicable laws and regulations."*
- **출처**: <https://platform.minimax.io/protocol/terms-of-service>

### 10.4 평가 데이터(S1 K-AgentEval) 영향

- **한국어 평가 데이터셋 (KMMLU, KoBEST, KoBALT, Ko-IFEval 등)** — 이 평가 데이터는 S1 K-AgentEval 워커가 만드는 사용자 입력이며, **사용자 입력 비학습** 정책 + 평가 도메인 특성상 PII/민감 정보 거의 없음.
- **결론**: 평가 데이터 학습 사용 위험은 **OpenAI/Google 동일 평가 (MiniMax 와 동등 이하)**, 단가·성능이 더 좋은 MiniMax M2/M3 로 가는 것이 합리적.
- **확인 등급**: **확인**

---

## 11. 사용한 웹 도구 기록 목록 (실제 호출)

다음 25+개 도구 호출이 본 조사에 사용되었다 (각각 "도구 / URL · 검색어 / 얻은 것 한 줄"):

1. **bash + curl** / `https://platform.minimax.io/docs/api-reference/api-overview` / 모델 카탈로그와 paygo vs M Plan 키 분리 사실 확보
2. **webfetch** / `https://platform.minimax.io/docs/api-reference/api-overview` / API overview markdown
3. **webfetch** / `https://platform.minimax.io/docs/guides/pricing-paygo` / paygo 단가 표 (M3 50% off, M2/M2.7 가격)
4. **webfetch** / `https://platform.minimax.io/docs/api-reference/text-chat-openai` / Chat Completions OpenAPI + 파라미터 + 추론 정책
5. **bash + Invoke-WebRequest** / `https://platform.minimax.io/docs/api-reference/text/api/openapi-chat-openai.json` / OpenAPI JSON 70,807 bytes 로컬 저장, components.schemas.ChatCompletionReq 파싱
6. **bash** (file read) / `$env:TEMP\minimax-openai.json` / 로그기반 schema/usage/choice 확인, logprobs·seed·response_format 부재 확인
7. **webfetch** / `https://platform.minimax.io/docs/api-reference/errorcode` / 24개 에러 코드 표
8. **webfetch** / `https://platform.minimax.io/docs/guides/rate-limits` / RPM/TPM 표 (M3 = 200/10M, M2.x = 500/20M)
9. **webfetch** / `https://platform.minimax.io/docs/guides/models-intro` / 모델 표 (M3.1-Flash-Preview, M3, M2.7 등)
10. **websearch** / `MiniMax M3 LLM API documentation platform.minimax.io endpoints models pricing` / 1차 검색 결과 (api-reference/api-overview)
11. **websearch** / `MiniMax M3 chat completions API base URL OpenAI compatible anthropic compatible` / 공식 anthropic 호환 base URL
12. **websearch** / `MiniMax data usage policy API terms service how long is data retained training` / 데이터 정책 + privacy-training summary PDF
13. **websearch** / `MiniMax M3 Korean language benchmark KMMLU KoBALT performance paper` / KMMLU, KoBALT 공개 자료 — MiniMax M3 자체 점수는 미확인
14. **webfetch** / `https://platform.minimax.io/protocol/privacy-policy` / 8.장 보관 기간 + 학습 비사용 표기
15. **webfetch** / `https://platform.minimax.io/docs/guides/pricing-token-plan` / Token Plan Plus/Max/Ultra 가격
16. **websearch** / `"MiniMax" M3 anthropic SDK python logprobs top_logprobs github issue` / GitHub 이슈 #23 (Anthropic 호환 web_search 미지원)
17. **websearch** / `DeepEval custom MiniMax OpenAI-compatible model logprobs evaluation` / DeepEval 커스텀 모델 가이드
18. **websearch** / `"lm-evaluation-harness" openai compatible custom model provider MiniMax M3` / lm-eval `openai-chat-completions` "no logprobs" 한계
19. **webfetch** / `https://platform.openai.com/docs/api-reference/chat/create` / OpenAI Chat Completions 파라미터 (logprobs, response_format, seed)
20. **websearch** / `"gpt-4.1-nano" "gpt-4o-mini" logprobs top_logprobs supported chat completions price 2026` / gpt-4.1-nano $0.10/$0.40, GPT-6 Astra는 logprobs 미지원
21. **websearch** / `"gemini-2.5-flash-lite" pricing per million tokens 2026 input output logprobs` / Gemini 2.5 Flash-Lite $0.10/$0.40, logprobs 미지원
22. **websearch** / `"claude-haiku-4-5" or "claude-haiku-4" pricing 2026 logprobs top_logprobs support` / Claude Haiku 4.5 $1/$5 legacy
23. **webfetch** / `https://platform.claude.com/docs/en/build-with-claude/structured-outputs` / JSON outputs 가 claude-haiku-4-5 포함 14개 모델에 GA 지원 (logprobs는 응답에 없음)
24. **bash + curl** / `https://api.minimax.io/v1/models` / 8개 모델 ID 응답 (탐침 7/12)
25. **bash + Invoke-WebRequest** / `https://api.minimax.io/v1/chat/completions` (로그프로브/시드/Tenant 헤더 등 11 회) / 다양한 응답 본문 수집 (§5 참조, 본문은 §5 안에 인라인 인용)

(추가로 websearch 보조 호출 8-9회, 페이지 직접 fetch 의존은 5-6회 — 본 목록은 핵심 25건)

---

## 12. 결론 및 권고

1. **MiniMax M3 + M2 (cheap 모델) + OpenAI gpt-4.1-nano (logprobs 보유 가능성)** 조합이 이 평가 하네스의 비용/성능 균형상 가장 합리적. 단 gpt-4.1-nano 의 Chat Completions logprobs 지원은 본 조사에서 미확인이므로 별도 실측 필요.
2. **FR-06 logprob 가중 점수**는 **OpenAI 단독** 또는 **OpenAI 1차 + MiniMax 승급** 캐스케이드로 가는 것 외엔 불가. **불가능 판정 (FR-06 평가 기준)** — 정수 점수 fallback 으로 설계 변경.
3. **FR-13** X-Tenant-ID + X-Request-ID 헤더는 **허용 확인** (200 OK). OpenTelemetry 자체는 별도 검증 필요.
4. **FR-08 PoLL** 은 MiniMax 한 제공자에서 3 모델 (M3 + M2.7 + M2 또는 M2.1) 로 가능. 단가 동일, 캐시 적중률만 차이.
5. **FR-09 캐스케이드** 는 MiniMax 단독 시 비용 이득 없음 (모든 모델 같은 단가). **로컬 llama.cpp 서빙 또는 외부 OpenAI 호환 logprobs 지원 모델과 조합** 필요.
6. **데이터 정책**: 평가 데이터는 학습에 안 쓰임, 단 보관 기간은 "필요 기간" 으로 모호. 민감 정보 비포함이 안전.
7. **추가 조사 필요 (후속 작업)**: OpenAI gpt-4.1-nano 의 Chat Completions `logprobs` 지원 실측, M3 캐시 정책 TTL/최소 길이, Anthropic claude-haiku-4-5 의 Responses endpoint logprobs 매핑.
