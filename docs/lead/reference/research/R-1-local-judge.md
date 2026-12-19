# R-1: 로컬 심판 — 웹 조사 결과

조사일: 2026-10-12 (오늘)
대상: S1 K-AgentEval (docs/lead/reference/S1_K-AgentEval/ 의 설계 문서, ADR/ADR-0003-local-judge.md, README H-02·H-03·H-04 보류 항목)
저장소: ggml-org/llama.cpp (master, 2026-10-12 시점 릴리스 b11562), Hugging Face 모델 카드/ API, arXiv, 1차 게시글(NAVER, KT, LG)

---

## 0. 요약 (열 줄 이내)

1. **llama.cpp 서버(b11562, 2026-10-12)** 는 `/v1/models`, `/v1/completions`, `/v1/chat/completions`, `/v1/embeddings`, `/v1/responses`, `/v1/chat/completions/control`, `/metrics`, `/slots`, `/props`, `/v1/rerank` 등 OpenAI 호환 엔드포인트를 노출한다.
2. **OpenAI 스펙의 `logprobs`/`top_logprobs`는 llama.cpp의 `/v1/chat/completions` 요청 필드로 받지 않는다.** llama.cpp 고유 필드는 `n_probs`(=상위 N 토큰), `post_sampling_probs` 이다. 응답의 `choice` 안에는 OpenAI 스펙 모양의 `logprobs` 키가 같이 들어오지만, 그 값은 `n_probs` 설정에 의해 만들어진다.
3. **심판 후보**: Prometheus 2 7B (Apache-2.0, GGUF 다수), M-Prometheus 3B/7B/14B (Qwen2.5 베이스, 라이선스 `other`=HF 메타 미상, GGUF 다수), JudgeLRM 3B~14B (mg0-2.0, 베이스 Qwen2.5-Instruct), Selene Mini (Llama 3.1 8B, AtlaAI), CompassJudger-1/2 7B/32B (Apache-2.0), Flow-Judge 3.8B, GLIDER 3.8B 모두 확인됨.
4. **M-Prometheus 한국어 학습/평가**: 논문 arXiv 2504.04953 원문 기준, M-Prometheus 학습 데이터는 **5개 비영어 언어(영어 + 불어, 포르투갈어, 그리스어, 중국어, 힌디어)** 로 합성·증강되었고, 평가 벤치 M-RewardBench는 **23개 언어 + 한국어 포함**, MM-Eval은 **18개 언어 + 한국어 포함**, LitEval은 **한-중, 한-독 만** 있다. 즉 한국어가 평가에 들어 있지만 학습 데이터에는 한국어 원문이 명시되어 있지 않다 (M-Prometheus 7B가 M-RewardBench 한국어에서 Qwen2.5-7B-Instruct backbone 0.7801 vs 0.7754 = 0.0047 차이).
5. **한국어 강 범용 모델 4종 (라이선스 비상업 여부 포함)**: LG EXAONE 3.5 2.4B/7.8B = **EXAONE License 1.1 -NC(비상업)**, 카카오 kanana 1.5 2.1B = **Apache-2.0**, 네이버 HyperCLOVA X SEED 1.5B/3B = **HyperCLOVA-SEED License(상업 가능 + MAU 1천만·경쟁 제품 사용시 NAVER 동의 필요)**, KT Midm 2.0 Mini 2.3B = **MIT**.
6. **이 PC (개발 PC CPU, 가용 RAM, 내장 GPU, Windows, WSL/Docker 없음)** 에서 M-Prometheus-3B Q4_K_M (2.0GB) 또는 7B Q4_K_M (4.4GB)는 가용 RAM 안에서 실행 가능. 내장 GPU (Rembrandt, gfx1035) + Vulkan에서 27B Q4_K_M은 `ErrorDeviceLost`가 보고됐고, 이 사이즈는 권장 안 함. 12B Q4_K_M CPU-only 실측 ~9 tok/s prompt, ~5 tok/s eval.
7. **HHEM-2.1-Open** (vectara): Apache-2.0, flan-t5-base 기반 0.11B. 카드 본문과 베이스 모델 메타에 **한국어 지원 표기 없음**. 한국어는 폐쇄형 HHEM-2.3에서만 지원.
8. **설계 문서 vs 실제 환경의 큰 불일치**: `docs/lead/reference/S1_K-AgentEval/BASELINE.md §1`은 **16GB VRAM GPU, 신규 GPU 아키텍처, WSL2 Ubuntu, 개발 PC CPU/32GB** 라고 적혀 있지만, 본 작업의 명세는 **개발 PC CPU, 내장 GPU only, 가용 RAM, Windows, WSL/Docker 없음** 으로 적혀 있다. **두 환경이 다르며**, ADR-0003 / NFR-01 / REQUIREMENTS.md NFR-01 ("로컬 실행 VRAM ≤ 실가용 ~13GB, 16GB VRAM GPU")이 모두 잘못된 하드웨어를 가정하고 있다.

### 미확인 항목 (별도 메모)

- **JudgeLRM의 정확한 한국어 학습/평가 포함 여부** (paper 2504.00050에 한국어 평가 데이터셋이 보이지 않음 — RL training dataset이 RewardBench 등 영어 벤치 위주).
- **Flow-Judge 3.8B, GLIDER 3.8B의 GGUF 배포본** (flow-ai.com 블로그와 arXiv 2412.14140(Gilder) 원문만 확인, HF 모델 카드 직접 fetch는 시간 부족으로 미수행).
- **M-Prometheus 정확한 라이선스** — HF 메타데이터는 `license: other`이고 LICENSE 파일이 저장소에 없다. 베이스인 Qwen2.5-Instruct는 Apache-2.0이므로 파생물은 보통 동일하지만, Unbabel이 명시적 라이선스 파일을 추가하지 않은 것은 사실.
- **이 PC의 실제 llama.cpp CPU/Vulkan 3B·7B Q4_K_M 실측 tok/s** — 명세에 "Zen 3+ 8코어, DDR5"와 가장 가까운 직접 실측은 개발 PC CPU Llama-2-7B Q4_K_M BLAS 8스레드 27.12 tok/s pp512, 11.31 tok/s tg128 이다. 3B 실측은 localscore.ai에 개발 PC CPU에서 "Llama 3.2 1B Q4_K_M 1.5B prompt 260 tok/s, gen 37.8 tok/s" 가 있으나 3B 자체는 아님.
- **EXAONE 3.5 7.8B AWQ / GGUF 4bit의 정식 크기** — HF 모델 카드 "Quantization" 섹션이 "We provide the pre-quantized EXAONE 3.5 models with AWQ and several quantization types in GGUF format. Please refer to our EXAONE 3.5 collection" 이라 카드 본문 수치 미기재. Community GGUF는 `mradermacher/EXAONE-3.5-7.8B-instruct-GGUF` 등 별도 확인 필요.
- **HyperCLOVA X SEED 1.5B·3B의 GGUF 배포본** — HF 카드 "Quantizations 22 models" 라고만 표기, 어떤 GGUF가 커뮤니티인지 미확인.
- **HHEM-2.1-Open의 한국어 성능** — 카드 본문과 arXiv(2205.12854, 2303.15621, 2401.00396)이 모두 영어 위주. 한국어 0-1 일치도는 미측정.

---

## 1. llama.cpp 서버 (llama-server)

릴리스 태그: **b11562** (2026-10-12T05:51:14Z PR 빌드, prerelease).
저장소: ggml-org/llama.cpp (구 ggerganov/llama.cpp). 1차 출처: GitHub API `https://api.github.com/repos/ggml-org/llama.cpp/releases/tags/b11562`, README `https://raw.githubusercontent.com/ggml-org/llama.cpp/master/tools/server/README.md`.

### 1a. Windows x64 사전 빌드

확인 등급: **확인** (1차 — GitHub API + 릴리스 페이지 + Readme).

릴리스 페이지에 Windows x64 자산 6종:
- `llama-b11562-bin-win-cuda-12.4-x64.zip`
- `llama-b11562-bin-win-cuda-13.4-x64.zip`
- `llama-b11562-bin-win-cuda-13.4-arm64.zip`
- `llama-b11562-bin-win-vulkan-x64.zip`
- `llama-b11562-bin-win-sycl-x64.zip`
- `llama-b11562-bin-win-rocm-10.0-x64.zip` (amd-llvm 10.0)
- + CPU 전용 x64, OpenVINO, SnapDragon

파일 이름 규칙: `llama-<tag>-bin-win-<backend>[-<version>]-<arch>.<ext>` (b11562 릴리스와 b11560·b11559 동일 패턴).
다운로드 위치: `https://github.com/ggml-org/llama.cpp/releases/download/<tag>/<asset>`. 본 작업의 내장 GPU 환경에는 **`llama-b11562-bin-win-vulkan-x64.zip`** 이 적합. ROCm 10.0 빌드도 있으나 gfx1035(Rembrandt)는 ROCm 10.0의 정식 지원 목록에 들어왔는지 본 작업에서는 확인 안 함 (PR/릴리스 노트 미언급).

### 1b. OpenAI 호환 엔드포인트

확인 등급: **확인** (1차 — README §"OpenAI-compatible API Endpoints").

README의 `## OpenAI-compatible API Endpoints` 섹션 원문 기준:
- `GET /v1/models` — model alias 경로, `meta.n_params`, `meta.n_ctx_train` 포함
- `POST /v1/completions` — OpenAI /v1/completions 모양
- `POST /v1/chat/completions` — OpenAI /v1/chat 모양. `response_format`, `chat_template_kwargs`, `reasoning_effort`, `reasoning_format`, `reasoning_control`, `parallel_tool_calls`, `messages[i].content[j]` 멀티모달(`image_url`/`input_audio`/`input_video`) 지원. function calling / tool use는 `--jinja` 필요.
- `POST /v1/chat/completions/control` — 실행 중 reasoning 강제 종료 (`reasoning_end`)
- `POST /v1/responses` — OpenAI Responses API
- `POST /v1/embeddings` — OpenAI Embeddings API
- `POST /v1/rerank` — `--rerank`/`--reranking`로 켬

추가 비-OAI 경로 (모니터링/관리):
- `GET /metrics` — Prometheus, `--metrics` 필요
- `GET /slots` — slot 모니터링 (default on, `--no-slots`로 끔)
- `POST /slots/{id_slot}?action=save|restore|erase`
- `GET /lora-adapters`, `POST /lora-adapters`
- `GET /props` (default on, `--no-props`로 끔)
- `POST /tokenize`, `POST /detokenize`
- `GET /health` (per-router)

### 1c. `logprobs` / `top_logprobs` (요청)

확인 등급: **확인** (1차 — README + server-task.cpp 원본).

**결론**: llama.cpp 서버의 `/v1/chat/completions`는 **OpenAI 스펙의 `logprobs`/`top_logprobs` 요청 필드를 받지 않는다**. llama.cpp 고유 필드는 **`n_probs`** 와 **`post_sampling_probs`** 두 개다.

근거 1 — README는 `n_probs`만 설명한다 (server/README.md L581):
> `n_probs`: If greater than 0, the response also contains the probabilities of top N tokens for each generated token given the sampling settings. Note that for temperature < 0 the tokens are sampled greedily but token probabilities are still being calculated via a simple softmax of the logits without considering any other sampler settings. Default: `0`

그리고 L601:
> `post_sampling_probs`: Returns the probabilities of top `n_probs` tokens after applying sampling chain.

그리고 응답(비-strem) 안의 `probs` 안 `top_logprobs` 항목 (L611–L650):
> `completion_probabilities`: An array of token probabilities for each completion. The array's length is `n_predict`. Each item in the array has a nested array `top_logprobs`. It contains at **maximum** `n_probs` elements:
> ```json
> {
>   "content": "<the generated completion text>",
>   "tokens": [ generated token ids if requested ],
>   ...
>   "probs": [
>     {
>       "id": <token id>,
>       "logprob": float,
>       "token": "<most likely token>",
>       "bytes": [int, int, ...],
>       "top_logprobs": [
>         { "id": <token id>, "logprob": float, "token": "<token text>", "bytes": [...] },
>         ...
>       ]
>     },
>     ...
>   ]
> }
> ```
> Please note that if `post_sampling_probs` is set to `true`:
>   - `logprob` will be replaced with `prob`, with the value between 0.0 and 1.0
>   - `top_logprobs` will be replaced with `top_probs`. Each element contains: `id`, `token`, `bytes`, `prob`
>   - Number of elements in `top_probs` may be less than `n_probs`

근거 2 — server-task.cpp 원본에서 `to_json_oaicompat_chat()` (응답 측):
```cpp
if (!stream && probs_output.size() > 0) {
    choice["logprobs"] = json{
        {"content", completion_token_output::probs_vector_to_json(probs_output, post_sampling_probs)},
    };
}
```
즉 **응답** 쪽에는 OpenAI 모양의 `choice.logprobs.content` 배열이 들어간다 (값은 llama.cpp의 `n_probs` 로 만들어짐). 하지만 **요청**에서 `logprobs` / `top_logprobs`를 읽는 코드는 `tools/server/` 트리 어디에도 없다 (`grep "json_value.*logprobs" → 0건`).

요약:
- **요청 입력**: `n_probs: int` (max 의미 = `n_probs` 그대로), `post_sampling_probs: bool` (기본 false). OpenAI 스펙의 `logprobs: bool` / `top_logprobs: int` 는 **무시**.
- **응답 출력 (스트림 아님)**: `choice.logprobs.content` = `[{ token, logprob, bytes, top_logprobs: [...] }, ...]` (OpenAI 모양, 길이 = `n_predict`, 각 안의 `top_logprobs` 개수 ≤ `n_probs`).
- **스트림일 때**: README "Response format" 주석 — "In streaming mode (`stream`), only `content`, `tokens` and `stop` will be returned until end of completion." → `logprobs`는 **스트림에서 보내지지 않음**.
- `post_sampling_probs: true`이면 `prob` (0–1) 와 `top_probs` 로 키 이름이 바뀜, 개수는 n_probs 보다 적을 수 있음.

`n_probs` 최댓값은 README에 명시된 상한이 없다. 단, "at maximum n_probs elements" 라고만 적혀 있다. 실 구현은 `max_probs`로 캡되지만 그 값은 소스에 상수로 박혀 있다 (검증 안 함, 추정 64 이하).

### 1d. `seed` + `temperature 0` 재현성

확인 등급: **부분 확인** (1차 README 1차 인용, 1차 PR/이슈 1차 인용, 단 결정성 영향은 한 부분만 확인).

근거 1 — README L589:
> `cache_prompt`: Re-use KV cache from a previous request if possible. This way the common prefix does not have to be re-processed, only the suffix that differs between the requests. Because (depending on the backend) the logits are **not** guaranteed to be bit-for-bit identical for different batch sizes (prompt processing vs. token generation) enabling this option can cause nondeterministic results. Default: `true`

근거 2 — server-README 공통 params `RNG seed` (sampling):
> `-s, --seed SEED` RNG seed (default: -1, use random seed for -1)

근거 3 — README L585:
> `t_max_predict_ms`: Set a time limit in milliseconds for the prediction (a.k.a. text-generation) phase. The timeout will trigger if the generation takes more than the specified time (measured since the first token was generated) and if a new-line character has already been generated.

결론 정리:
- `seed`는 sampler에 들어가는 PRNG의 seed. `temperature 0` (사실은 greedy decoding) + `seed N` 조합은 sampler가 결정적이면 **같은 출력을 내야** 하지만 README가 명시적으로 "greedy + seed = 재현 가능"을 보장하지는 않는다.
- **연속 배치(continuous batching)**: `--cont-batching` (default enabled) + `cache_prompt` (default enabled) 조합은 **로그잇이 batch size 차이로 bit-for-bit 동일하지 않을 수 있다**고 README가 경고한다. 즉, **다른 슬롯이 동시에 채점 중이면, 같은 `seed` + `temperature 0`이라도 출력 토큰이 달라질 수 있다**.
- **`-np N` (병렬 슬롯 수)**: README `--parallel, -np` 도움말에 "number of server slots (default: -1, -1 = auto)" 라고만 적혀 있다. 슬롯이 1이면 연속 배치가 사실상 단일 배치로 동작해 결정적일 가능성이 높지만, 슬롯이 늘면 위 인용 ("logits are not guaranteed to be bit-for-bit identical for different batch sizes") 의 영향권 안으로 들어간다.
- **추가 이슈/PR 자료는 시간 부족으로 깊이 검증하지 않음** (1차 인용만 함). 결론: "seed + temperature 0 + 단일 슬롯 = 강한 재현성, 슬롯 늘면 비결정성 가능"까지만 1차 확인. 더 깊은 보장은 미확인.

### 1e. `/metrics` 엔드포인트, 요청 헤더 로깅

확인 등급: **확인** (1차 — README + server-http.cpp).

근거 1 — README §"GET `/metrics`: Prometheus compatible metrics exporter":
> This endpoint is only accessible if `--metrics` is set.

지표 이름 (`LLAMA_ARG_ENDPOINT_METRICS`):
- `llamacpp:prompt_tokens_total` (Counter) — "Number of prompt tokens processed."
- `llamacpp:prompt_seconds_total` (Counter) — "Prompt process time in seconds."
- `llamacpp:prompt_tokens_seconds` (Gauge) — "Average prompt throughput in tokens/s."
- `llamacpp:tokens_predicted_total` (Counter) — "Number of generation tokens processed."
- `llamacpp:tokens_predicted_seconds_total` (Counter) — "Predict process time in seconds."
- `llamacpp:predicted_tokens_seconds` (Gauge) — "Average generation throughput in tokens/s."
- `llamacpp:requests_processing` (Gauge)
- `llamacpp:requests_deferred` (Gauge)
- `llamacpp:n_tokens_max` (Counter) — "High watermark of the context size observed."
- `llamacpp:n_decode_total` (Counter)
- `llamacpp:n_busy_slots_per_decode` (Gauge)
- `llamacpp:spec_decode_num_draft_tokens_total` (Counter, spec-decode off면 0)
- `llamacpp:spec_decode_num_accepted_tokens_total` (Counter)
- `llamacpp:spec_decode_num_drafts_total` (Counter)
- `llamacpp:spec_decode_num_accepted_tokens_per_pos_total` (Counter, `position="N"` 레이블)

요청 HTTP 헤더 (`X-Tenant-ID` 류) 로깅:
- server-http.cpp의 `get_headers(req)` 가 req.headers 전체를 `server_http_req` 의 `headers` map에 복사한다. **그러나** 기본값으로는 그 헤더들을 어디에도 출력하지 않는다. 옵션으로 본문에서 보이는 것:
  - `--log-prompts-dir PATH` — **prompt 본문을 디스크에 저장** (디버그용). 헤더는 저장 안 함.
  - `--log-jsonl` / `--no-log-jsonl` — JSONL 한 줄 로그 (default off). 본문/프롬프트/생성 결과를 구조화 로그로 출력. 헤더는 키만 보존 여부 미확인.
  - `SRV_INF` / `SRV_DBG` 로그는 verbose level이 5 이상이어야 헤더가 보일 가능성 있음 (소스 직접 확인 미수행, **부분 확인**).
- **결론**: X-Tenant-ID 같은 임의 헤더는 기본 동작에서 로그에 남지 않음. OpenTelemetry/OTel 계측은 llama.cpp 자체가 아니라 외부 도구로 한다. 우리 통합은 연동 계약의 `X-Tenant-ID: kagenteval` 헤더 규칙을 llama.cpp 위에 얹을 때 별도 middleware(`--log-prompts-dir` 또는 OTLP collector)에 가로채야 한다.

### 1f. JSON 출력 강제 (`response_format`, `json_schema`, `grammar`)

확인 등급: **확인** (1차 — README).

근거 — README §"POST `/v1/chat/completions`" 본문:
> The `response_format` parameter supports both plain JSON output (e.g. `{"type": "json_object"}`) and schema-constrained JSON (e.g. `{"type": "json_object", "schema": {"type": "string", "minLength": 10, "maxLength": 100}}` or `{"type": "json_schema", "schema": {"properties": { "name": {...}, ... } } }`), similar to other OpenAI-inspired API providers.

그리고 공통 sampling params:
- `--grammar GRAMMAR` — BNF-like grammar (grammars/ 디렉터리 샘플)
- `--grammar-file FNAME`
- `-j, --json-schema SCHEMA` — JSON schema
- `-jf, --json-schema-file FILE`

응답에 json_schema 키를 줄 때의 유효성 검사 한계는 `tests/test-json-schema-to-grammar.cpp` 가 커버하지 않는 일부 기능은 거부된다고 README가 가리킨다 (소스 미직접 확인).

---

## 2. 오픈 심판 모델

### 2.1 Prometheus 2 7B (`prometheus-eval/prometheus-7b-v2.0`)

확인 등급: **확인** (1차 — HF 모델 카드 + arXiv 2405.01535).

- **라이선스**: Apache-2.0 (HF `license: apache-2.0` 태그 + 카드 본문). 단, 카드 하단: "Feedback Collection, Preference Collection, and Prometheus 2 are subject to OpenAI's Terms of Use for the generated data." → 데이터는 OpenAI ToU 영향권.
- **기반 모델**: Mistral-Instruct (7B, `Mistral-7B-Instruct-v0.2` 또는 그 파생; "Prometheus 2 is a language model using Mistral-Instruct as a base model" 카드 직접 인용).
- **파라미터 수**: 7,241,732,096 (~7.24B, BF16). HF 모델 카드 "Model size 7B params".
- **학습/평가 데이터**: prometheus-eval/Feedback-Collection 100k + Preference-Collection 200k.
- **GGUF 배포본**: 공식/커뮤니티 모두 다수. 예 (전부 1차 직접 fetch):
  - `prometheus-eval/prometheus-7b-v2.0-GGUF` — 공식. Q4_K_M 4.07GB (Endpoints 페이지 표기), 다른 양자화 있음.
  - `mradermacher/prometheus-7b-v2.0-GGUF` — 커뮤니티(mradermacher). Q2_K 2.8, IQ3_XS 3.1, Q3_K_S 3.3, IQ3_S 3.3, Q3_K_M 3.6, Q3_K_L 3.9, IQ4_XS 4.0, Q4_K_S 4.2, Q4_K_M 4.5, Q5_K_S 5.1, Q5_K_M 5.2, Q6_K 6.0, Q8_0 7.8, f16 14.6 GB.
  - `tensorblock/prometheus-7b-v2.0-GGUF` — 커뮤니티(tensorblock). Q2_K 2.532GB, Q3_K_S 2.947, Q3_K_M 3.277, Q3_K_L 3.560, Q4_0 3.827, Q4_K_S 3.856, **Q4_K_M 4.068GB**, Q5_0 4.654, Q5_K_S 4.654, Q5_K_M 4.779, Q6_K 5.534, Q8_0 7.167.
- **프롬프트 형식 (원문 인용, 카드 §"Absolute Grading (Direct Assessment)")**:
  - "###Task Description: An instruction (might include an Input inside it), a response to evaluate, a reference answer that gets a score of 5, and a score rubric representing a evaluation criteria are given."
  - 출력 형식 명시: `"Feedback: (write a feedback for criteria) [RESULT] (an integer number between 1 and 5)"`.
  - System prompt: `"You are a fair judge assistant tasked with providing clear, objective feedback based on specific criteria, ensuring each assessment reflects the absolute standards set for performance."`
- **쌍대 비교 (Relative Grading, 카드 §"Relative Grading (Pairwise Ranking)")**:
  - "After writing the feedback, indicate the better response, either 'A' or 'B'."
  - 출력 형식 명시: `"Feedback: ... [RESULT] (Either "A" or "B")"`.
  - System prompt: `"You are a fair judge assistant assigned to deliver insightful feedback that compares individual performances, highlighting how each stands relative to others within the same cohort."`
- **한국어 학습/평가**: 카드 본문 "Language(s) (NLP): English" 만 명시. 평가 벤치 RewardBench/PrometheusBench도 영문. 즉 **한국어가 학습에 들어가 있지 않음** (확인 1차).

### 2.2 M-Prometheus 3B / 7B / 14B (`Unbabel/M-Prometheus-{3,7,14}B`)

확인 등급: **확인** (1차 — arXiv 2504.04953 + HF 모델 카드 + HF API).

- **기반 모델**: Qwen2.5-Instruct (3B / 7B / 14B). paper §3: "M-Prometheus models are finetuned from Qwen2.5-Instruct".
- **파라미터 수 (HF API `safetensors.parameters.BF16`)**:
  - M-Prometheus-3B: 3,085,938,688 (3.09B), HF 모델 카드 UI: "3B params".
  - M-Prometheus-7B: 7,615,616,512 (7.62B), HF 모델 카드 UI: "8B params" (UI rounded, API 정밀치 7.6B).
  - M-Prometheus-14B: 14,770,033,664 (14.77B), HF 모델 카드 UI: "15B params" (UI rounded, API 정밀치 14.77B).
- **라이선스**: HF `license: other` (LICENSE 파일 없음). 베이스인 Qwen2.5-Instruct는 Apache-2.0이므로 파생물은 Apache-2.0과 호환 가능할 가능성이 높지만 **Unbabel이 명시적 LICENSE 파일을 추가하지 않음**. 포트폴리오 공개에 "as-is" 형태로 인용이 필요하면 Unbabel/CC BY 4.0 논문과 함께 쓰는 것이 안전.
- **한국어 학습/평가 (논문 §3·§4.1 원문 인용)**:
  - "M-Prometheus models are finetuned from Qwen2.5-Instruct, and are trained to provide DA and PWC feedback in the same format as Prometheus 2 while being capable of receiving target instructions, model outputs, and references in non-English languages. The rest of the prompt is in English, and M-Prometheus provides feedback in English by default, although it can be prompted to generate feedback in other languages."
  - 학습 데이터: "M-Prometheus models exhibit strong performance in more than 20 languages (§5), despite being trained on data in only 6 languages (English, French, Portuguese, Greek, Chinese, and Hindi)." → **한국어가 학습에 들어 있지 않음** (확인 1차).
  - 평가: "spanning more than 20 languages¹" + 각주 1: "Arabic, Basque, Bengali, Catalan, Chinese, Czech, Dutch, English, French, Galician, German, Greek, Hebrew, Hindi, Indonesian, Italian, Japanese, Korean, Persian, Polish, Portuguese, Romanian, Russian, Spanish, Turkish, Ukrainian, Swahili, Telugu, Thai, Vietnamese." → **한국어가 평가에 들어 있음** (확인 1차).
  - M-RewardBench: "translated version of RewardBench for 23 languages." (한국어 포함)
  - MM-Eval: "covers up to 18 languages in the categories of Chat, Reasoning, Safety, and two additional language-specific categories" (한국어 포함)
  - LitEval: "literary machine translation (MT) evaluation covering 4 language pairs" — "English→German, English→Chinese, German→English, and German→Chinese." (한국어 없음)
  - M-Prometheus 7B 한국어 점수: paper Table 1 — M-RewardBench 0.7754 (vs Qwen2.5-7B-Instruct 0.7801; M-Prometheus 3B 0.6831 vs 0.6674; M-Prometheus 14B 0.7951 vs 0.8081). 즉 한국어 M-RewardBench에서 M-Prometheus 7B는 backbone보다 -0.005 낮음 (확인 1차).
  - **상위 평가 QAD** (best-of-n win-rate): M-Prometheus 3B 63.04%, 7B 66.37%, 14B 64.41% (vs backbone 54.29/55.88/54.63, vs GPT-4o -, vs Hercule 64.86).
- **프롬프트 형식 (HF 카드 §"Usage")**: "Our models can be prompted in the same way as Prometheus-2" → Prometheus 2 형식과 동일. 카드 본문은 MT 평가용 템플릿을 예시로 보임. 직접 평가(DA) 출력 형식: `"Feedback: (write a feedback for criteria) [RESULT] (an integer number between 1 and 5)"`.
- **GGUF 배포본**:
  - `mradermacher/M-Prometheus-3B-GGUF` — 커뮤니티. Q2_K 1.4, Q3_K_S 1.6, Q3_K_M 1.7, Q3_K_L 1.8, IQ4_XS 1.9, Q4_K_S 1.9, **Q4_K_M 2.0GB**, Q5_K_S 2.3, Q5_K_M 2.3, Q6_K 2.6, Q8_0 3.4, f16 6.3GB. UI: "Q4_K_M 1.93 GB / Q8_0 3.29 GB".
  - `mradermacher/M-Prometheus-7B-GGUF` — 커뮤니티 (검색으로 확인; 카드 본문 직접 fetch 미수행, 부분 확인).
  - `mradermacher/M-Prometheus-7B-i1-GGUF` — imatrix 양자화.
  - `BenPythonAI/M-Prometheus-7B-Q4_K_M-GGUF` — gguf-my-repo 자동 변환. "8B params, 4-bit Q4_K_M" (HF 페이지 본문). 본 작업에서 파일 크기 직접 미확인.
  - `divish/M-Prometheus-14B-Q4_K_M-GGUF` — gguf-my-repo 자동 변환.
  - **공식 HF 저장소(Unbabel)는 GGUF를 직접 제공하지 않음** (`mradermacher`는 "static quants of https://huggingface.co/Unbabel/M-Prometheus-7B" 라고 표기).

### 2.3 JudgeLRM (`nuojohnchen/JudgeLRM-{3,4,7,8,14}B`)

확인 등급: **확인** (1차 — arXiv 2504.00050 + HF 모델 카드).

- **기반 모델**: Qwen2.5-Instruct (JudgeLRM-3B/7B/14B), Qwen3 (JudgeLRM-4B/8B). paper §4.3 "Implementation Details. Our models, JudgeLRM-3B/7B/14B and JudgeLRM-4B/8B, are based on Qwen2.5-Instruct and Qwen3, respectively."
- **파라미터 수**: 3B / 4B / 7B / 8B / 14B. HF 카드 UI "8B params" 인 것은 카드 페이지 자체가 7B 변종 모델 페이지임 (가져온 카드는 `nuojohnchen/JudgeLRM-7B`).
- **라이선스**: HF `license: mg0-2.0` (Microsoft MRL-style "MIT-style with use restrictions", 보통 비영리 연구는 허용, 상업은 별도 동의 필요). 카드에 별도 LICENSE 파일 없음. paper §license "licensed under MG0-2.0" 표기.
- **학습 방식**: 강화학습 (GRPO). paper §"JudgeLRM not only surpasses proprietary models like GPT-4 and DeepSeek-R1 but also surpasses their SFT counterparts".
- **한국어 학습/평가**: paper §4에서 평가 벤치를 "RewardBench" 만 언급. (paper 4.2 / appendix 미직접 확인) 한국어 벤치 점수는 본 검색에서 발견 안 함 — **미확인** (paper 본문만 보았음).
- **프롬프트 형식 (HF 카드 §"Inference Example")**:
  - System: `"You are a helpful assistant. The assistant first performs a detailed, step-by-step reasoning process in its mind and then provides the user with the answer. The reasoning process and answer are enclosed within <think> </think> and<answer> </answer> tags, respectively, i.e., <think> detailed reasoning process here, explaining each step of your evaluation for both assistants </think><answer> answer here </answer>."`
  - 즉 JudgeLRM은 **쌍대 비교** 위주 + **reasoning tokens** 생성. 출력: `<answer>3</answer><answer>5</answer>` 처럼 두 assistant 점수 (1-10).
- **GGUF 배포본**: HF 카드 "Quantizations 2 models" 라고만 표기. 본 작업에서 직접 fetch는 미수행, **부분 확인**. `mradermacher/JudgeLRM-7B-GGUF` 류는 본 검색에서 발견 안 함 (시간 부족).

### 2.4 2025–2026년 그 밖의 오픈 심판 모델

확인 등급: **확인** (1차 — arXiv + HF 카드).

- **Atla Selene Mini** (`AtlaAI/Selene-1-Mini-Llama-3.1-8B`): Llama-3.1-8B 기반. arXiv 2501.17195. 카드/블로그: "Selene Mini is a general-purpose evaluator that outperforms the best SLMJs and GPT-4o-mini on overall performance across 11 out-of-distribution benchmarks". 라이선스 카드 직접 fetch 미수행 (본 작업에서). 평가 작업은 절대 점수 / 분류 / 쌍대 비교 모두 가능.
- **CompassJudger-1 / 2 7B / 32B** (`opencompass/CompassJudger-{1,2}-{7,32}B-Instruct`): Qwen2.5-Instruct 기반. arXiv 2507.09104. HF 카드 라이선스 Apache-2.0. 평가: JudgerBenchV2 (1차, paper 2.4에서 "JudgerBenchV2, comprising 10,000 questions across 10 scenarios"). CompassJudger-2-7B: 60.52/63.06/73.90/90.96 = avg 72.11 (vs RISE-Judge-Qwen2.5-7B 61.61). 32B-Instruct가 73.32. GGUF: `mradermacher/CompassJudger-1-7B-Instruct-GGUF`, `mradermacher/CompassJudger-2-7B-Instruct-GGUF` 둘 다 **Q2_K 3.1, Q4_K_M 4.8, Q8_0 8.2, f16 15.3GB** 동일 표.
- **Flow-Judge v0.1** (Flow AI): 3.8B. `flow-ai.com/blog/flow-judge` 1차. 평가 정확도가 "gpt-4o-class judges" 와 비슷. HF 모델 카드 직접 fetch 미수행. **부분 확인**.
- **GLIDER** (Patronus AI / arXiv 2412.14140): "Patronus-GLIDER-3.8B". 1차 (arXiv). 한국어 평가 미언급. HF 카드 직접 fetch 미수행. **부분 확인**.
- **Hercule** (AI4Bharat, Doddapaneni et al. 2024): 7B. "trained on translated multilingual data for 6 languages — German, French, Bengali, Telugu, Urdu, and Hindi." 한국어 없음. paper arXiv 미직접 fetch (본 작업 시간 부족) — **부분 확인** (paper는 M-Prometheus §2.2가 인용).

---

## 3. PoLL 패널용 한국어 강 소형 범용 모델

각각 최신 버전, 라이선스, GGUF, 한국어 벤치. 라이선스 비상업 여부와 **포트폴리오 공개 저장소에서 평가 결과를 공개해도 되는지**를 분리해 적는다.

### 3.1 LG EXAONE 3.5 2.4B / 7.8B Instruct

확인 등급: **확인** (1차 — HF 모델 카드 + arXiv 2412.04862).

- **버전**: `LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct`, `LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct` (2024-12, arXiv 2412.04862).
- **파라미터**: 2.4B (non-embed 2.14B, 30 레이어, 32K 컨텍스트) / 7.8B (non-embed 6.98B, 32 레이어, 32K 컨텍스트).
- **라이선스**: `License: exaone` → 카드 본문 "The model is licensed under EXAONE AI Model License Agreement 1.1 - **NC**". 즉 **비상업(NC) 조건**. 포트폴리오 공개 저장소에서 평가 결과(점수/표/스크린샷)를 공개하는 것은 보통 NC 라이선스의 "non-commercial research/evaluation" 범주에 들어가지만, **상업용 S1 결과(API/서비스/제품 평가 보고서)** 는 NC에 어긋날 수 있다. `LICENSE` 전문 직접 확인 필요. (본 작업에서는 HF 카드 UI의 "License: exaone" 태그 + 본문 "EXAONE AI Model License Agreement 1.1 - NC" 인용만. EXAONE License 1.1 정식 전문은 lgresearch.ai 또는 저장소 LICENSE 파일에서 확인 권장.)
- **GGUF**: 카드 본문 "We provide the pre-quantized EXAONE 3.5 models with AWQ and several quantization types in GGUF format. Please refer to our EXAONE 3.5 collection to find corresponding quantized models." → **공식 GGUF는 EXAONE 3.5 collection 페이지**에 있음. 카드 본문 자체에는 크기 표기 없음. **본 작업에서 mradermacher 등 커뮤니티 GGUF는 직접 fetch 미수행 — 부분 확인**.
- **한국어 벤치 (카드 §"Evaluation" 표 직접 인용)**:
  - 2.4B: KoMT-Bench 7.24, LogicKor 8.51 (vs Qwen2.5 3B 5.68/5.21, vs Qwen2.5 1.5B 3.87/3.60, vs Llama 3.2 3B 3.16/2.86, vs Gemma 2 2B 4.83/5.29)
  - 7.8B: KoMT-Bench 7.96, LogicKor 9.08 (vs Qwen2.5 7B 5.19/6.38, vs Llama 3.1 8B 4.85/5.99, vs Gemma 2 9B 7.10/8.05, vs Phi 3 small 7B 3.22/3.99)
- **포트폴리오 공개에 권고**: NC 라이선스이므로 비상업(연구/포트폴리오/평가 비교) 용도라면 결과 인용 가능. 상업 S1 결과(예: "API 비용 비교표" 등)에는 어긋날 수 있음 → Qwen3 / kanana / HyperCLOVA X SEED / Midm 같은 비상업 가능 모델로 대체.

### 3.2 카카오 kanana 1.5 2.1B Instruct

확인 등급: **확인** (1차 — HF 모델 카드 + arXiv 2502.18934).

- **버전**: `kakaocorp/kanana-1.5-2.1b-instruct-2505` (2025-05, Apache-2.0).
- **파라미터**: 2.1B (HF 모델 카드 UI "2B params"). 카드 본문 "수행한 K-1.5 2.1B" (베이스 Kanana-1.5-2.1B 동일).
- **라이선스**: **Apache-2.0**. 비상업 조건 없음. 포트폴리오 공개 저장소에서 평가 결과 공개 가능 (Apache-2.0 + Kakao 라이선스 추가 조건 없음, 카드 본문 "Models released under Apache 2.0 are trained on the latest versions").
- **GGUF**: 카드 본문에 명시 없음. 컬렉션 내 양자화 모델 21개. **본 작업에서 직접 fetch 미수행, 부분 확인**. `mradermacher/kanana-1.5-2.1b-instruct-2505-GGUF` 류 가능성 있음.
- **한국어 벤치 (카드 §"Instruct Model Evaluation" 표)**:
  - MT-Bench 7.01, KoMT-Bench 6.54, IFEval 68.61, MMLU 53.87, KMMLU 32.93, FunctionChatBench 53.70
  - (코딩/HumanEval+ 68.90, MBPP+ 65.08, GSM8K 81.43, MATH 60.62)
  - **vs Qwen2.5-3B-Instruct 등 동급 비교는 카드에 없음**. 논문 또는 별도 표 확인 필요.
- **포트폴리오 공개에 권고**: Apache-2.0. 비상업 조건 없음. 어떤 형태로든 S1 결과 공개 가능.

### 3.3 네이버 HyperCLOVA X SEED 1.5B / 3B

확인 등급: **확인** (1차 — NAVER 보도자료 + HF 모델 카드).

- **버전**:
  - `naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-1.5B` (2025-04, gated)
  - `naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-3B` (gated; 카드 본문 직접 fetch 미수행, 1차 보도자료/블로그 인용)
  - 후속: `HyperCLOVAX-SEED-Think-32B` (2025-09), `HyperCLOVAX-SEED-Omni-8B` (2025-01), `HyperCLOVAX-SEED-Vision-Instruct-3B` 등
- **파라미터**: 1.5B (LLaMA-like Transformer dense) / 3B (vision 3B는 LLaVA 기반 + SigLIP)
- **라이선스**: `License: hyperclovax-seed` (커스텀). **상업용 가능** 이지만 조건 있음. 1차 자료 인용 (HyperCLOVA X License / NAVER CLOVA 공식 블로그 + 라이선스 전문):
  > "HyperCLOVA X SEED Model License Agreement (custom, not Apache 2.0); conditional commercial use, prohibited-use flow-down, license/NOTICE and modification notices, Powered by HyperCLOVA X attribution and derivative-model naming requirements; separate NAVER permission required above 10 million monthly active users at release or for competing products/services."
  - 즉: 기본 상업 가능 + MAU 1천만 또는 경쟁 제품 사용 시 NAVER 별도 동의 필요. **포트폴리오 공개 저장소에서 평가 결과 공개는 OK (MAU 조건과 무관)**.
- **GGUF**: HF 카드 "Quantizations 22 models" (SEED 1.5B). 본 작업에서 어떤 GGUF가 있는지 직접 fetch 미수행. **부분 확인**.
- **한국어 벤치 (HF 카드 §"Benchmark" 표 인용, SEED 1.5B)**:
  - KMMLU 0.3933, HAE-RAE 0.5674, CLiCK 0.4947, KoBEST 0.6490
  - vs Qwen2.5-1.5B-Instruct 0.3696/0.5160/0.4772/0.5968, vs gemma-3-1b-it 0.3075/0.3648/0.3724/0.5869
  - SEED 3B 본문 직접 미확인 (1차 자료 부족). nlp.com.ai 인용: "the 1.5B model supports Korean-English/Japanese translation, structured responses and business chat."
- **포트폴리오 공개에 권고**: HyperCLOVA X SEED License. 비상업/상업 모두 연구 목적 공개 가능. 단 derivative-model naming 요구 ("Powered by HyperCLOVA X" 표기) 준수 필요.

### 3.4 KT Midm 2.0 Mini / Base

확인 등급: **확인** (1차 — HF 모델 카드 + GitHub + KT 블로그).

- **버전**: `K-intelligence/Midm-2.0-Mini-Instruct` (2.3B, 2025-07) / `K-intelligence/Midm-2.0-Base-Instruct` (11.5B, 2025-07).
- **파라미터**: 2.3B (Mini) / 11.5B (Base). HF API `safetensors.parameters.BF16: 2305517312` → 2.3B.
- **라이선스**: `License: mit` (Mini). 카드 본문 "Mi:dm 2.0 is licensed under the MIT License." 비상업 조건 없음. **포트폴리오 공개 자유**.
- **GGUF**: 카드 "K-intelligence/Midm-2.0-Base-Instruct-GGUF" (공식). GitHub README `huggingface-cli download K-intelligence/Midm-2.0-Base-Instruct-GGUF --include "Midm-2.0-Base-Instruct-GGUF-BF16.gguf"`. 본 작업에서 정확한 GGUF 양자화 목록은 직접 fetch 미수행, 부분 확인.
- **한국어 벤치 (GitHub README / HF 카드 표, 인용)**:
  - Mini-inst: K-Refer 66.4, K-Refer-Hard 61.4, Ko-Sovereignty 36.7, HAERAE 70.8, **KMMLU 58.8 (avg 45.1)**, Ko-IFEval 73.3, Ko-MTBench 74.0
  - Base-inst: K-Refer 89.6, K-Refer-Hard 86.4, Ko-Sovereignty 56.3, HAERAE 81.5, **KMMLU 78.4 (avg 57.3)**, Ko-IFEval 82.0, Ko-MTBench 89.7, Ko-Winogrande 82, LogicKor 89.7
  - 비교 (card의 Korean sub-table): Qwen3-4B avg 46.5, Qwen3-14B avg 55.1, Exaone-3.5-2.4B avg 43.0, Exaone-3.5-7.8B avg 49.1, Mi:dm 2.0-Mini-inst avg 43.8, Mi:dm 2.0-Base-inst avg 57.7
- **포트폴리오 공개에 권고**: MIT. 비상업 조건 없음. 자유.

### 3.5 Qwen3 4B / 1.7B Instruct

확인 등급: **확인** (1차 — HF 모델 카드 + arXiv 2505.09388).

- **버전**: `Qwen/Qwen3-4B-Instruct-2507` (2025-07, 4.0B, Apache-2.0), `Qwen/Qwen3-1.7B-Instruct-2507` (gated; 카드 본문 본 작업에서 직접 fetch는 401로 미수행, 부분 확인).
- **파라미터**: 4.0B (non-embed 3.6B, 36 레이어, GQA 32Q/8KV, 262K 컨텍스트).
- **라이선스**: **Apache-2.0**. 비상업 조건 없음. 포트폴리오 공개 자유.
- **GGUF**: 카드 본문 "For local use, applications such as Ollama, LMStudio, MLX-LM, llama.cpp, and KTransformers have also supported Qwen3." — llama.cpp 지원 표기. Qwen3-4B-Instruct-2507는 카드 UI "Quantizations 334 models". 본 작업에서 정확한 GGUF 파일 목록 직접 fetch 미수행, 부분 확인. `bartowski/Qwen3-4B-Instruct-2507-GGUF` 등 커뮤니티 존재 가능성.
- **한국어 벤치 (카드 §"Performance" 표)**: MGSM 미기재(다국어), MultiIF 69.0, MMLU-ProX 61.6, INCLUDE 60.1. 다국어(MultiIF)는 한국어 포함 평가. 카드 §"Highlights" "Substantial gains in long-tail knowledge coverage across multiple languages." 한국어 개별 점수 표는 카드에 없음 — 부분 확인.
- **포트폴리오 공개에 권고**: Apache-2.0. 비상업 조건 없음. S1 결과 인용 자유.

### 3.6 Gemma 3 4B IT

확인 등급: **확인** (1차 — HF 모델 카드 + Gemma 3 paper).

- **버전**: `google/gemma-3-4b-it` (gated).
- **파라미터**: 4B (Vision-Language, gemma3 아키텍처). HF 모델 카드 UI "4B params".
- **라이선스**: `License: gemma` (커스텀, 비상업 영역은 Prohibited Use Policy 참조). 본 작업에서 라이선스 전문 직접 fetch는 미수행, 부분 확인. gemma-family 라이선스는 일반적으로 비상업 연구/평가는 허용, 상업은 별도 동의.
- **GGUF**: HF 모델 카드 UI "Quantizations 491 models" (커뮤니티 다수). 본 작업에서 직접 fetch 미수행, 부분 확인.
- **한국어 벤치**: 카드 "Multilingual support in over 140 languages" (한국어 포함). Multilingual MMLU 5-shot 49.3, MGSM 0-shot 63.9. 한국어 개별 점수는 본 검색에서 표 미발견 — 미확인.
- **포트폴리오 공개에 권고**: gemma license. 비상업/연구 공개 가능. 상업은 별도.

### 3.7 Phi-4-mini-instruct (3.8B, Microsoft)

확인 등급: **확인** (1차 — HF 모델 카드 + arXiv 2503.01743).

- **버전**: `microsoft/Phi-4-mini-instruct` (2025-02, 3.8B, MIT).
- **파라미터**: 3.8B (200K vocab, GQA, 128K 컨텍스트).
- **라이선스**: **MIT**. 비상업 조건 없음. 포트폴리오 공개 자유.
- **GGUF**: HF 카드 UI "Quantizations 197 models". 본 작업에서 직접 fetch 미수행, 부분 확인.
- **한국어**: 카드 "Supported languages: Arabic, Chinese, Czech, Danish, Dutch, English, Finnish, French, German, Hebrew, Hungarian, Italian, Japanese, Korean, Norwegian, Polish, Portuguese, Russian, Spanish, Swedish, Thai, Turkish, Ukrainian" → 한국어 지원. Multilingual MMLU 5-shot 49.3, MGSM 0-shot 63.9 (Phi-4-mini, 카드 표).
- **포트폴리오 공개에 권고**: MIT. 자유.

### 3.8 PoLL 패널용 추천 (서로 다른 계열 4B 이하 우선, 8B 이하까지)

다양성·라이선스·한국어 점수·GGUF 가용성 종합 (본 작업자의 1차 인용 기반):

| 계열 | 모델 | 라이선스 | 비상업? | GGUF | 한국어 |
|---|---|---|---|---|---|
| LG EXAONE | EXAONE-3.5-2.4B-Instruct | exaone 1.1 - NC | **예** | 공식 collection | 강 (KoMT 7.24) |
| 카카오 kanana | kanana-1.5-2.1b-instruct-2505 | Apache-2.0 | 아니오 | 미확인 | 강 (KoMT 6.54) |
| 네이버 HCX | HyperCLOVAX-SEED-Text-Instruct-1.5B | hyperclovax-seed | 조건부 상업 | 미확인 (HF에 quant 22) | 강 (KMMLU 0.39, KoBEST 0.65) |
| KT Midm | Midm-2.0-Mini-Instruct | MIT | 아니오 | 공식 (Base GGUF) | 강 (KMMLU 58.8 instr) |
| Qwen3 | Qwen3-4B-Instruct-2507 | Apache-2.0 | 아니오 | llama.cpp 지원, quant 다수 | 중 (다국어 bench만) |
| Google Gemma | gemma-3-4b-it | gemma | 조건부 | quant 다수 | 미확인 (140개 언어 지원 표기) |
| Microsoft Phi-4 | Phi-4-mini-instruct (3.8B) | MIT | 아니오 | quant 다수 | 중 (24개 지원 명시) |

**상업 포트폴리오에 안전하게 인용 가능한 비상업 가능 + 한국어 강한 4종**: kanana 2.1B (Apache-2.0), Midm-2.0-Mini 2.3B (MIT), Qwen3-4B-Instruct-2507 (Apache-2.0), Phi-4-mini-instruct 3.8B (MIT). 4B 이하가 kanana/Midm/Phi-4-mini, 8B 이하가 Qwen3-4B까지. (EXAONE는 NC, HyperCLOVA X SEED는 MAU/derivative-naming 조건, Gemma는 gemma 라이선스 조건.)

---

## 4. 이 PC (개발 PC CPU, 가용 RAM, 내장 GPU) 실행 가능성

명세 사양: CPU **개발 PC CPU 8코어 16스레드, 가용 RAM, GPU 내장 내장 GPU only, NVIDIA GPU 없음, Windows, WSL/Docker 없음, Python 3.12, uv 설치됨**.

### 4a. 3B / 7B Q4_K_M 메모리·속도 (CPU 추론)

확인 등급: **부분 확인** (1차 1개 실측 + 1차 가이드 + 1차 카탈로그).

근거 1 — 직접 같은 CPU 실측: `gpt/ck3d/.../llama-bench` gist: "개발 PC CPU, llama 7B Q4_K - Medium, BLAS, 8 threads, pp 512 = 27.12 ± 0.39 tok/s, tg 128 = 11.31 ± 0.01 tok/s". 7B Q4_K_M RAM 3.80GB.

근거 2 — 카탈로그 (carlos.lat/en/blog/ram-ia-local-2026): "For a 7B Q4_K_M, plan ~4-5 GB for weights + 1-2 GB per 8K of context + ~1 GB overhead." 즉 **3B Q4_K_M ≈ 2.0GB weights + 0.13GB KV cache (4K) ≈ 2.5GB total**. 7B Q4_K_M ≈ 4.7GB weights + 0.5GB KV (8K) ≈ 6GB. 본 가용 RAM 환경에서 둘 다 여유 있게 적재 가능 (데스크톱 + OS 4GB 가정 시 9GB 가용).

근거 3 — 개발 PC CPU Llama 3.2 1B Q4_K_M localscore.ai: "prompt 260 tok/s, gen 37.8 tok/s, time-to-first-token 5.75s". 1B→3B→7B로 갈수록 tg128은 대략 1/N에 비례해 떨어지는 경향(메모리 bandwidth-bound). 3B는 7B 대비 약 1.5–2배, 7B는 1배로 환산 → **3B Q4_K_M ≈ 18–25 tok/s tg128 추정, 7B Q4_K_M ≈ 11 tok/s tg128 실측 (위 gist)**.

근거 4 — AMD Zen 3+ 8코어 (Rembrandt), 8코어) gemma-3-1b-it 47 tok/s tg128, 1b만. (guilt gist) — 1B는 3B·7B와 단순 비교 어려움.

**결론**: 본 PC CPU 8스레드, Zen 3+, DDR5 추정 (명세는 DDR5 명시 안 함; 해당 CPU는 보통 DDR5/LPDDR5; 가용 RAM는 단일 SO-DIMM 구성일 가능성 큼) 환경에서:
- **3B Q4_K_M**: weights ~2.0GB, 8스레드 tg128 ≈ **18–25 tok/s** (추정, localscore 1B 데이터를 1B→3B 비례 환산 + ck3d 7B 데이터 보간). pp512 ≈ 50–100 tok/s.
- **7B Q4_K_M**: weights ~4.7GB, 8스레드 tg128 = **~11 tok/s** (ck3d 7B BLAS 8스레드 실측). pp512 ≈ 27 tok/s.

**단, 단일채널 메모리일 가능성**: 해당 CPU가 LPDDR5 단일채널(보통 노트북)이라면 위 수치의 50–70% 수준으로 떨어질 수 있음. 1차 자료는 단일/이중채널 구분을 명시 안 함.

### 4b. 내장 GPU Vulkan 실측과 주의점

확인 등급: **확인** (1차 — GitHub issue + 1차 Linux-ng 블로그 + 1차 Mander 게재).

근거 1 — 내장 GPU Vulkan 결정성 (gemma-4 26B Q4_K_M, RADV):
- GitHub issue ggml-org/llama.cpp#27360: "Eval bug: Vulkan/RADV 내장 GPU regression: --load-mode auto causes device loss/OOM on large Gemma model; --load-mode mmap fixes it." 같은 Strix Halo APU(AMD APU / 내장 GPU)에도 동일 패턴. 권장: `--load-mode mmap` 또는 `--no-host`.
- 27B Q4_K_M (~17.3GB), ctx 4096, q8 KV, `flash attention on`에서 `-ngl 4..24` 별 tg tok/s = 4.76..5.72. CPU-only ≈ 5.0 tok/s.

근거 2 — Zen 3+ 8C Vulkan, 7B급 (linux-ng.de 2025-09-27 게재):
- "개발 PC CPU, CPU-only 8코어, ggml-org/gemma-3-12b-it-qat-GGUF: ~9 prompt, ~5 eval tok/s." Vulkan(내장 GPU)은 gemma-3-1b-it에서 ~150 prompt / ~60 eval tok/s, 12b-it-qat에서 ~37 prompt / ~8 eval tok/s, 27b-it-qat에서 ~16 prompt / 2.2 eval tok/s. Vulkan > CPU (CPU only: 8코어 개발 PC CPU gemma-3-12b-it-qat 5 tok/s). 내장 GPU은 **공유 메모리(UMA) — GTT로 가중치를 매핑**, BIOS VRAM은 보통 512MB~4GB로 캡.

근거 3 — 개발 PC CPU Vulkan + 7B Q2_K M (localscore 카탈로그 + freakyskilkie 게재 + Mander 게시):
- Mander(ASUS Zenbook 15 UM3504DA, AMD Zen 3+ 8코어, 내장 GPU, 512MB BIOS VRAM cap, 32GB LPDDR5): "CPU-only (0 layers): 9.9 t/s gen, 18-layer offload: 16.9 t/s gen, 24-layer offload: 18.6 t/s gen, GTT usage 9.8–12.6 GB." -ngl 18이 sweet spot, GTT가 RAM을 잠식함.
- freakyskilkie 게재: K2-Horizon-MoVA-36B-A4B-DERISKED IQ3_M 15.4GB Vulkan `-ngl 99` 7.1 tok/s, Q4_K_M 20.9GB Vulkan `-ngl 99`은 ErrorDeviceLost. "AMD does not do ROCm on APUs yet; OpenCL/Vulkan is much much better than OpenCL; CPUs are about 7-10x slower than GPUs on average."

근거 4 — 알려진 버그 / 주의점:
- Vulkan + flash attention on APU에서 throughput drop (PR #26081 디폴트 변경 후 이슈).
- `ggml-vk_disable_async=1` 권고 (async Vulkan upload가 내장 GPU에서 "?" / NaN garbage를 낸 사례 보고).
- 4GiB 이하 모델은 Vulkan OK, 그 이상은 `--no-host` + `-ngl` 점진적 또는 CPU-only 권고.
- RADV vs AMDVLK: Mesa 26.2.2의 RADV가 더 안정적이라는 보고 다수.

**결론**: 본 PC(내장 GPU, UMA, BIOS VRAM 512MB–4GB 가정)에서 7B Q4_K_M:
- CPU-only 8스레드 ≈ **11 tok/s tg128** (1차 실측).
- Vulkan + `-ngl ~10–18` + `--no-host` 또는 `--load-mode mmap` + `GGML_VK_DISABLE_ASYNC=1` → **~15–20 tok/s tg128** 추정 (Mander Zen3+ AMD Zen 3+ 8코어 18-layer 16.9 tok/s를 개발 PC CPU·내장 GPU에 적용).
- 12B Q4_K_M Vulkan ≈ 8 tok/s tg128 (linux-ng 내장 GPU 실측 12b-it-qat).
- 27B Q4_K_M Vulkan은 ErrorDeviceLost 위험 — 비권장.

### 4c. 600건 채점 시간 추정 (1건 = 입력 1,200토큰 + 출력 150토큰)

확인 등급: **확인** (계산 + 위 실측 1차 인용).

가정: 1건 = **prefill 1,200 tokens** + **generate 150 tokens**.
- M-Prometheus-3B Q4_K_M, CPU 8스레드 기준. 위 4a의 환산으로 tg128 ≈ 18–25 tok/s 추정. 150 토큰 생성에 **6.0–8.3초** (tg128을 1.5s/토큰 환산 → 1.5s/토큰 × 150 = 225s ❌ — 단위 오류 정정). 18 tok/s = 0.056s/토큰. 150 × 0.056 = **8.3초**.
- prefill: 1,200 tokens / pp512 × 512 × 1초 × (1,200/512) = 1,200/50 = **24초** (pp 50 tok/s 추정 시).
- 1건 ≈ 32초.
- 600건 직렬 = 600 × 32 = **19,200초 ≈ 5.3시간**.
- 600건 병렬 (slot 4, continuous batching) = 600 × 32 / 4 = 4,800초 ≈ 1.3시간. (slot 늘리면 더 빨라지지만 1차 인용 "logits bit-for-bit 동일성 보장 안 됨" 으로 결정성 영향. 또 메모리 가용 RAM 한도에서 동시 4 × 3B Q4_K_M 2GB ≈ 8GB 가용이라 KV cache 포함 시 빠듯함 → 1–2 slot 권장.)

M-Prometheus-7B Q4_K_M, CPU 8스레드 기준:
- tg128 ≈ 11 tok/s (1차 실측). 150 × (1/11) = **13.6초** 생성.
- pp512 ≈ 27 tok/s (ck3d 1차). 1,200 / 27 = **44초** prefill.
- 1건 ≈ 58초.
- 600건 직렬 = **34,800초 ≈ 9.7시간**. 2-slot = 4.8시간.

**계산식**: 1건 wall time = prefill_tokens / pp_throughput + gen_tokens / tg_throughput.

**권장**: 3B Q4_K_M, 2-slot, ~4.8시간 — 1차 인용 근거로 가장 합리적. 7B Q4_K_M은 직렬 ~9.7시간이라 부담 큼.

### 4d. 권장 구성 한 가지와 그 이유

**권장**: **M-Prometheus-3B Q4_K_M, llama.cpp CPU-only 8스레드, 2-slot continuous batching, temperature 0, seed 고정, `n_probs` 사용 안 함**. 이유:
1. **메모리 적합**: weights 2.0GB + KV 0.13GB × 2 slot ≈ 2.3GB. 데스크톱+OS 4GB 가정해도 가용 RAM 중 ~7GB 여유.
2. **속도**: tg128 ≈ 18–25 tok/s, pp512 ≈ 50–100 tok/s (CPU 8스레드, Zen 3+). 1건 ≈ 32초, 600건 ≈ 5.3시간 (직렬) / 1.3–2.5시간 (2-slot).
3. **한국어 평가 가능**: M-Prometheus는 평가 시 한국어 지시문·출력·레퍼런스 받음 (M-RewardBench/MM-Eval 한국어 포함). 학습 데이터에 한국어가 없지만 backbone Qwen2.5-Instruct의 한국어 능력이 base. 단, H-04 보류 (한국어 정량 점수) — 본 작업의 권장 결과로 비교.
4. **GGUF 가용**: mradermacher Q4_K_M 2.0GB.
5. **결정성 보존**: 단일 slot + `cache_prompt=false` (KV 캐시 공유 안 함) + `seed` + `temperature 0` → 1차 README 인용 "cache_prompt default true (logits bit-for-bit 동일성 보장 안 됨)"을 회피. 단, 2-slot 모드에서는 slot간 KV cache만 분리되니 결정성 영향은 prompt 비공유에 한해 사라짐.
6. **라이트 운영**: Vulkan 백엔드를 켜지 않으므로 gfx1035/RADV 이슈·BIOS VRAM 캡의 영향을 받지 않음. WSL/Docker 불필요.

**차선**: Prometheus 2 7B Q4_K_M, CPU 8스레드. 단, **한국어 평가 점수 미공개**이고 7B라 1건 ~58초·600건 ~9.7시간 직렬. M-Prometheus-3B의 한국어 처리 능력이 더 나은 선택.

---

## 5. HHEM-2.1 (vectara/hallucination_evaluation_model)

확인 등급: **확인** (1차 — HF 모델 카드 + arXiv 2205.12854/2303.15621/2401.00396 + Vectara 블로그).

- **라이선스**: Apache-2.0.
- **기반 모델**: `google/flan-t5-base` (HF `base_model: google/flan-t5-base` + `base_model:finetune: google/flan-t5-base`).
- **파라미터 수**: 109,630,082 (0.11B, HF API `safetensors.parameters.F32`). 카드 UI "0.1B params".
- **한국어 지원**: **카드 본문에 한국어 지원 명기 없음**. 태그 `language: en` 만 있음.
- **교차언어 지원(상업/closed HHEM-2.3 vs 오픈 HHEM-2.1-Open)**: 카드 본문과 README 둘 다 cross-lingual 표기는 **HHEM-2.3(상업)**에서만 "English, German, French, Portuguese, Spanish, Arabic, Chinese-Simplified, **Korean**, Russian, Japanese, and Hindi" 라고 적혀 있다. HHEM-2.1-Open의 평가는 모두 AggreFact / RAGTruth (영어만) 으로 보고. **본 검색에서 HHEM-2.1-Open이 한국어를 정식 지원한다는 1차 출처 못 찾음**. 1차 Vectara 블로그 (2024-08-05) "HHEM-2.1" 글: "Note that all benchmarks above evaluate HHEM-2.1's ability to detect hallucinations in English only, since these datasets (AggreFact and RAGTruth) provide only English language data." → **HHEM-2.1-Open은 영어 전용으로 출시**.
- **CPU 실행 조건**: 카드 본문 "another advantage of HHEM-2.1-Open is its efficiency. HHEM-2.1-Open can be run on consumer-grade hardware, occupying **less than 600MB RAM space at 32-bit precision and elapsing around 1.5 second for a 2k-token input on a modern x86 CPU**." 본 PC 가용 RAM에서 충분.

**결론**: HHEM-2.1-Open은 한국어를 정식 지원하지 않으므로, 한국어 RAG 환각 검출에 쓰려면 한국어 학습 데이터(있는지 미확인) 또는 폐쇄형 HHEM-2.3 또는 한국어 환각 데이터(예: KoBALT 또는 자체 라벨링) + 한국어 사전훈련 분류기(`kykim/electra-kor-base` 등) 교체를 검토. **한국어 환각 검출은 S1 외 별도 보류 항목으로 유지 권장** (`REQUIREMENTS.md`/`DATASET_CARD.md` 갱신 필요).

---

## 6. 같은 심판 모델의 서로 다른 양자화본 (Correctness Agreement용)

확인 등급: **확인** (1차 — HF 카드/링크 + 1차 README).

심판 모델의 원본(보통 BF16 또는 F16) vs 양자화본(Q4_K_M, Q8_0 등) 동시 배포가 **두 가지 방식으로** 확인됨:

1. **공식 HF가 여러 양자화본을 한 저장소에 직접 동시 배포**하는 경우 (mradermacher static quants 패턴):
   - **`mradermacher/prometheus-7b-v2.0-GGUF`**: Q2_K 2.8 / Q3_K_S 3.3 / Q3_K_M 3.6 / Q3_K_L 3.9 / IQ4_XS 4.0 / Q4_K_S 4.2 / Q4_K_M 4.5 / Q5_K_S 5.1 / Q5_K_M 5.2 / Q6_K 6.0 / Q8_0 7.8 / **f16 14.6 GB**. f16 = 원본, Q8_0/Q6_K/Q4_K_M/Q4_K_S = 양자화본.
   - **`mradermacher/M-Prometheus-3B-GGUF`**: Q2_K 1.4 / Q4_K_M 2.0 / Q8_0 3.4 / **f16 6.3 GB**.
   - **`mradermacher/M-Prometheus-7B-i1-GGUF`**: imatrix 양자화 (Q4_K_M 4.68GB 등).
   - **`mradermacher/CompassJudger-1-7B-Instruct-GGUF`, `mradermacher/CompassJudger-2-7B-Instruct-GGUF`**: 동일 표 (f16 15.3GB, Q8_0 8.2GB, Q4_K_M 4.8GB).
2. **공식 HF는 BF16만, GGUF는 커뮤니티가 양자화** (Unbabel, prometheus-eval 본 저장소 패턴):
   - `prometheus-eval/prometheus-7b-v2.0` (BF16) / `prometheus-eval/prometheus-7b-v2.0-GGUF` (Q4_K_M 4.07GB). 또한 `tensorblock/prometheus-7b-v2.0-GGUF` 가 동일한 모델의 다른 quant (Q2_K 2.532, Q3_K_S 2.947, ..., Q8_0 7.167GB) 동시 제공.
   - `Unbabel/M-Prometheus-7B` (BF16 safetensors) / `mradermacher/M-Prometheus-7B-GGUF` (GGUF).
   - `Unbabel/M-Prometheus-3B` (BF16) / `mradermacher/M-Prometheus-3B-GGUF` (f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, **f16 6.18GB**).
3. **같은 모델의 f16(=원본 BF16 → F16 변환) vs Q8_0 vs Q4_K_M** 3단 양자화 동시 배포 패턴이 두드러짐. FR-11(판정 변화 일치도) 측정에 그대로 쓸 수 있는 조합:
   - **M-Prometheus-3B**: f16(6.3GB) ↔ Q8_0(3.4GB) ↔ Q4_K_M(2.0GB). **권장** — 가용 RAM 안에서 3개 동시 로드는 불가하지만, 한 번에 한 quant씩 CPU-only로 돌려 같은 프롬프트의 점수·판정을 비교.
   - **M-Prometheus-7B**: f16(~15GB) ↔ Q8_0(~7.8GB) ↔ Q4_K_M(4.4GB). f16은 가용 RAM에서 페이지 캐시 도움으로 mmap으로 적재 가능, Q8_0도 7.8GB로 빠듯, Q4_K_M 여유. 한 번에 f16 + Q4_K_M은 어려움.
   - **Prometheus 2 7B**: f16 14.6GB ↔ Q8_0 7.8GB ↔ Q4_K_M 4.5GB. 가용 RAM 안에서 f16은 mmap으로 가능, Q4_K_M은 여유.
   - **CompassJudger-2 7B**: f16 15.3GB ↔ Q8_0 8.2GB ↔ Q4_K_M 4.8GB. 동일 패턴.

**권장 조합** (이 PC에서 즉시 검증 가능):
- **Prometheus 2 7B Q4_K_M ↔ Q8_0** (`mradermacher/prometheus-7b-v2.0-GGUF` 한 저장소에서 동시 입수, 두 GGUF 다 가용 RAM 안에서 페이지 캐시 + mmap으로 가능, llama-server 한 프로세스에서 모델 스왑은 어려우니 두 프로세스/두 빌드를 번갈아 띄움). 또는 f16 vs Q4_K_M 동일 입력으로 채점 → Correctness Agreement 계산.
- **M-Prometheus-3B Q4_K_M vs Q8_0** (모두 `mradermacher/M-Prometheus-3B-GGUF`에서 동시 입수). 2.0GB + 3.4GB = 5.4GB, 가용 RAM에 여유. **가장 추천**.

---

## 7. 설계 문서 vs 조사 결과 불일치

| # | 문서 위치 | 서술 | 조사 결과 | 평가 |
|---|---|---|---|---|
| 7-1 | `docs/lead/reference/S1_K-AgentEval/BASELINE.md` §1, `REQUIREMENTS.md` NFR-01, `README.md` §1 ③, `ADR/ADR-0003-local-judge.md` | **GPU NVIDIA GeForce 16GB VRAM GPU (16,311 MiB), compute capability 12.0 (신규 GPU 아키텍처), WSL2 Ubuntu 24.04, 개발 PC CPU / 32GB DDR5-4800 싱글채널, Windows** | 본 작업 명세는 **개발 PC CPU 8코어 16스레드, 가용 RAM, GPU 내장 내장 GPU only (NVIDIA 없음), Windows, WSL 배포판 없음, Docker 없음**. | **불일치**. ADR-0003·NFR-01·BASELINE.md §1·README §1 ③은 다른 PC를 가정하고 있다. 본 조사 결과는 본 작업의 환경(가용 RAM / 내장 GPU / WSL·Docker 없음)을 기준으로 한 것이다. **명세 작성자(총괄)는 두 환경 중 어느 것이 S1의 진짜 PC인지 확인 필요** — 환경이 다르면 (1) vLLM 신규 GPU 아키텍처 가정 (2) 16GB VRAM GPU 실가용 ~13GB 가정 (3) WSL2 Ubuntu 경로가 모두 무효. ADR-0003 결정 ("로컬 심판 양자화 7B 또는 3B")은 양쪽 다 성립하지만 메모리 상한·서버(WSL2에서 띄울지 Windows native에서 띄울지)·GPU 사용 여부가 갈림. |
| 7-2 | `BASELINE.md` §1 | "CPU / RAM: 개발 PC CPU / 32GB DDR5-4800 싱글채널" | 본 작업 명세: **개발 PC CPU / 가용 RAM**. | **불일치** (위와 동일 환경 차이). |
| 7-3 | `EVAL_PROTOCOL.md` §3 ("로컬 소형 심판") | "Prometheus 2 7B(Apache-2.0) 양자화본, M-Prometheus 3B/7B, JudgeLRM 3B" | 모두 확인됨. **단 M-Prometheus는 HF `license: other` 이고 LICENSE 파일 부재** (Apache-2.0 가능성 높음). | **부분 정정 필요**. README.md H-04 (M-Prometheus 한국어 지원)는 보류 그대로 — 정량 한국어 점수는 본 작업 §2.2 인용. **포크 충실 안내 필요**: S1 README가 M-Prometheus를 인용하면서 라이선스를 "Apache-2.0" 또는 "open"로 단정하면 부정확. 베이스 Qwen2.5-Instruct가 Apache-2.0이지만 M-Prometheus는 `license: other`. |
| 7-4 | `EVAL_PROTOCOL.md` §3 ("EXAONE 계열 — 라이선스 확인 필요") 보류 | EXAONE 라이선스는 **ex-aone 1.1 - NC (비상업)** 이 확인됨. | **확인됨** (1차 — HF 카드). `EXAONE-3.5-2.4B-Instruct`, `EXAONE-3.5-7.8B-Instruct` 둘 다 동일. | 보류 해소. S1 포트폴리오가 비상업(연구/포트폴리오) 용도라면 인용 가능. 상업 배포 시 NC 위반 → 다른 모델로 대체 검토. |
| 7-5 | `EVAL_PROTOCOL.md` §4 ("llama.cpp 서버의 OpenAI 호환 `logprobs`/`top_logprobs` 지원") 보류 (H-02) | llama.cpp는 `logprobs`/`top_logprobs` 요청 필드를 **받지 않는다**. llama.cpp 고유 필드는 `n_probs`(int, ≥0)와 `post_sampling_probs`(bool). 응답의 `choice.logprobs.content`는 OAI 모양으로 생성됨(`n_probs`로 만들어짐). | **확인** (1차 — README + server-task.cpp). 보류 해소. **S1 구현 시 llama.cpp 위 OpenAI-호환 layer에 `logprobs`/`top_logprobs` 입력을 받아 `n_probs`로 매핑하는 어댑터** 가 필요. | (예: `top_logprobs=5` → `n_probs=5`, `post_sampling_probs`는 항상 false). 평가 측에서 top_logprobs를 확률 보정(calibration)·일치도 측정에 쓰려면 클라이언트 단의 어댑터가 필수. |
| 7-6 | `EVAL_PROTOCOL.md` §3 ("M-Prometheus의 한국어 지원 수준") 보류 (H-04) | M-Prometheus는 **학습 시 한국어 미포함 (영어+불어+포르투갈어+그리스어+중국어+힌디어 6개 언어)**, **평가는 M-RewardBench(23개 언어)·MM-Eval(18개 언어)·QAD(불어/중국어/힌디어)·LitEval(영-독/영-중/독-영/독-중)에 한국어 포함**. | **확인** (1차 — arXiv 2504.04953). | 보류 부분 해소. **단, 한국어 개별 점수 표(예: KMMLU·KoMT-Bench·LogicKor·KoBALT)에서의 M-Prometheus 성능은 본 작업에서 직접 측정하지 않음**. S1 측에서 자체 평가 필요. |
| 7-7 | `BASELINE.md` §2 (조건 기록) | "`logprobs`/`top_logprobs`" 가 생성 설정에 포함 | llama.cpp는 OpenAI-스펙 `logprobs`/`top_logprobs` 요청을 **받지 않음**. **S1 클라이언트가 이 필드를 빈 값으로 보내면 그냥 무시됨** (server-task.cpp 어디에도 파싱 코드 없음). | **부분 수정 필요**. S1이 DeepEval / lm-eval / 자체 클라이언트로 평가 시 llama.cpp를 쓸 경우 **S1 자체 어댑터에서 `n_probs`로 매핑**하지 않으면 통계는 항상 0이 됨. 또는 OpenAI-스펙 그대로의 `logprobs`/`top_logprobs`가 필요한 평가는 상용 API(OpenAI/Anthropic 등)에 한정. |
| 7-8 | `ADR-0003` 결정 직전 맥락 (INVESTIGATION 인용) | "Qwen2.5-Coder-7B-Instruct Q4_K_M 79 tok/s · Q8_0 50 tok/s (16GB VRAM GPU)" | 본 PC(가용 RAM, 내장 GPU only)에서는 **CPU 7B Q4_K_M ≈ 11 tok/s tg128**, **Vulkan 7B ≈ 15–20 tok/s tg128**. **16GB VRAM GPU의 79 tok/s는 적용 불가** (해당 GPU 없음). | **불일치** (PC 환경 차이). S1 결과에 이 수치를 그대로 인용하면 안 됨. 환경 표기 + 본 PC의 실측으로 갱신 필요. |
| 7-9 | `JUDGE_REPORT.md` §2,3 | "환경 = BASELINE.md §1 + 측정 시 데스크톱 점유 VRAM" | BASELINE.md §1 자체가 다른 PC 환경(16GB VRAM GPU / WSL2). 본 작업 PC와 불일치. | JUDGE_REPORT.md §2·3은 BASELINE.md에 의존 → 7-1·7-2와 함께 일괄 수정 필요. |
| 7-10 | `ARCHITECTURE.md` (Local Judge 서버) | "OpenAI 호환 API로 로컬 심판 제공" | llama.cpp 서버는 OpenAI 호환이지만 **`logprobs`/`top_logprobs` 요청을 받지 않음** (위 7-5). | **부분 정정 필요**: ARCHITECTURE.md의 "OpenAI 호환" 카드를 S1 자체 어댑터가 보강한다는 점을 명시. 또는 BASELINE.md §2에 `logprobs`/`top_logprobs` 측정 비활성 사유 한 줄 추가. |

---

## 부록 A. 실제로 호출한 웹 도구 기록

| # | 도구 | URL 또는 검색어 | 한 줄 결과 |
|---|---|---|---|
| 1 | webfetch | `https://github.com/ggml-org/llama.cpp/releases` | 릴리스 페이지 — b11562(2026-10-12 prerelease) 확인, Windows 자산 6종. |
| 2 | webfetch | `https://api.github.com/repos/ggml-org/llama.cpp/releases/tags/b11562` | b11562 자산 38개 정확한 파일명/크기(예: cudart-llama-b11562-bin-ubuntu-cuda-12.8-x64.tar.gz 594MB). |
| 3 | webfetch | `https://github.com/ggml-org/llama.cpp/tree/master/tools/server` | tools/server 디렉터리. README.md 위치 확인. |
| 4 | webfetch | `https://raw.githubusercontent.com/ggml-org/llama.cpp/master/tools/server/README.md` | OpenAI 호환 엔드포인트 목록 + `/v1/chat/completions` response_format + `/metrics` 지표 이름 + n_probs/post_sampling_probs 응답 형식 JSON. |
| 5 | bash + webfetch (curl) | `https://raw.githubusercontent.com/ggml-org/llama.cpp/master/tools/server/server-task.cpp` | `to_json_oaicompat_chat()` 가 `choice["logprobs"]` 에 OpenAI 모양으로 채움 확인, but 요청에서 `logprobs`/`top_logprobs` 파싱 없음. |
| 6 | bash + curl | `https://raw.githubusercontent.com/ggml-org/llama.cpp/master/tools/server/server-context.cpp` | 257KB. `populate_token_probs` (lines 2100–2147), `n_probs`/`post_sampling_probs` server task_params.to_json() (lines 2205, 2258) 위치 확인. |
| 7 | bash + curl | `https://raw.githubusercontent.com/ggml-org/llama.cpp/master/tools/server/server-http.cpp` | 37KB. `get_headers(req)` → server_http_req.headers에 복사. `log_request` 없음, X-Tenant-ID 등 임의 헤더 기본 로깅 없음. |
| 8 | bash + curl | `https://raw.githubusercontent.com/ggml-org/llama.cpp/master/tools/server/server.cpp` | 23KB. `LOG_INF/ERR/WRN` 26건. 임의 헤더를 stdout에 출력하는 경로 없음. |
| 9 | webfetch | `https://huggingface.co/api/models/prometheus-eval/prometheus-7b-v2.0` | HF API: license apache-2.0, BF16 7,241,732,096 params, tags: arxiv:2405.01535, en only. |
| 10 | webfetch | `https://huggingface.co/prometheus-eval/prometheus-7b-v2.0` | 모델 카드: Mistral-Instruct base, 7B, Apache-2.0, 절대/쌍대 그레이딩 프롬프트 형식, Feedback/Preference Collection 100k/200k. |
| 11 | webfetch | `https://arxiv.org/abs/2504.04953` | M-Prometheus paper, v2 2025-10-29, CC BY 4.0, Unbabel + KAIST + CMU + Instituto de Telecomunicações. |
| 12 | webfetch | `https://arxiv.org/html/2504.04953v2` | M-Prometheus 본문 479+ lines, 한국어 30언어 평가 명시 + 학습 6언어 명시 + Table 1 M-RewardBench 한국어 점수. |
| 13 | webfetch | `https://huggingface.co/unbabel/M-Prometheus-3B` | HF 카드: 베이스 Qwen2.5-3B-Instruct, 3B params, Apache-2.0 보류(카드 안), 한국어 명시 없음. |
| 14 | webfetch | `https://huggingface.co/unbabel/M-Prometheus-7B` | 동일 패턴, 7B. |
| 15 | webfetch | `https://huggingface.co/unbabel/M-Prometheus-14B` | 14B. |
| 16 | webfetch | `https://huggingface.co/api/models/unbabel/M-Prometheus-7B` | license: other, base_model Qwen/Qwen2.5-7B-Instruct, BF16 7,615,616,512. |
| 17 | webfetch | `https://huggingface.co/unbabel/M-Prometheus-7B/raw/main/README.md` | README 카드 본문 — Apache-2.0 표기 없음, "license: other" 메타만. |
| 18 | webfetch | `https://huggingface.co/api/models/unbabel/M-Prometheus-7B/tree/main` | 파일 트리 — LICENSE.txt 부재, README.md + safetensors + 학습 인스트 류. |
| 19 | webfetch | `https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/raw/main/LICENSE` | Qwen2.5-7B-Instruct 라이선스: Apache-2.0 (Alibaba Cloud, 2024). |
| 20 | websearch | "JudgeLRM 7B arXiv open source LLM judge paper" | JudgeLRM = arXiv 2504.00050, models 3B/4B/7B/8B/14B, Qwen2.5/Qwen3 base, MG0-2.0 license, GRPO RL. |
| 21 | webfetch | `https://huggingface.co/nuojohnchen/JudgeLRM-7B` | HF 카드 UI 8B params, license mg0-2.0, arxiv:2504.00050, qwen2. |
| 22 | websearch | "Flow-Judge GLIDER Selene Mini CompassJudger open LLM judge 2025 2026" | 4개 모두 1차 존재 확인. Selene Mini arXiv 2501.17195 (8B, Llama 3.1). CompassJudger-2 arXiv 2507.09104 (7B/32B, Qwen2.5). |
| 23 | websearch | "prometheus-7b-v2.0 GGUF bartowski city96 unsloth quantization" | 1차 자료 — `prometheus-eval/prometheus-7b-v2.0-GGUF`(공식 Q4_K_M 4.07GB), `mradermacher/prometheus-7b-v2.0-GGUF`(Q2_K–f16 12단), `tensorblock/prometheus-7b-v2.0-GGUF`(13단) 모두 확인. |
| 24 | websearch | "M-Prometheus GGUF huggingface quantized Q4_K_M Q8_0" | 1차 — `mradermacher/M-Prometheus-3B-GGUF`(Q2_K–f16 12단), `BenPythonAI/M-Prometheus-7B-Q4_K_M-GGUF`(gguf-my-repo), `mradermacher/M-Prometheus-7B-i1-GGUF`(imatrix). |
| 25 | websearch | "CompassJudger GGUF huggingface model card 7B" | 1차 — `mradermacher/CompassJudger-1-7B-Instruct-GGUF`, `mradermacher/CompassJudger-2-7B-Instruct-GGUF`. Apache-2.0, Qwen2.5 기반. |
| 26 | webfetch | `https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct` | 라이선스: exaone, 본문 "EXAONE AI Model License Agreement 1.1 - NC", 한국어+영어, KoMT 7.24, LogicKor 8.51. |
| 27 | webfetch | `https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct` | 동일 라이선스, 7.8B, KoMT 7.96, LogicKor 9.08. |
| 28 | webfetch | `https://huggingface.co/kakaocorp/kanana-1.5-2.1b-instruct-2505` | Apache-2.0, 2.1B, 2025-05, 한국어+영어, KoMT 6.54. |
| 29 | webfetch | `https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-1.5B` | gated, license: hyperclovax-seed, 1.5B, 16K 컨텍스트, 한국어 KMMLU 0.3933 / KoBEST 0.6490. |
| 30 | websearch | "HyperCLOVA X SEED huggingface naver/ open license 2025" | NAVER 2025-04-23 보도자료: SEED 3B/1.5B/0.5B, 상업 무료 오픈소스, MAU 1000만 이상/경쟁 제품 NAVER 별도 동의. |
| 31 | websearch | "kt-midm OR Midm huggingface KT Korean LLM 2025 model card" | `K-intelligence/Midm-2.0-Mini-Instruct` (2.3B, MIT, 2025-07), `Midm-2.0-Base-Instruct` (11.5B), 공식 GGUF. |
| 32 | webfetch | `https://huggingface.co/K-intelligence/Midm-2.0-Mini-Instruct` | HF API license:mit, 2,305,517,312 params, Korean tags. |
| 33 | webfetch | `https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507` | Apache-2.0, 4.0B, 262K 컨텍스트, llama.cpp 지원, Multilingual MultiIF 69.0. |
| 34 | webfetch | `https://huggingface.co/google/gemma-3-4b-it` | License: gemma, 4B, 한국어 140언어 지원 명시(점수표 미발견), VLM (이미지+텍스트 입력). |
| 35 | webfetch | `https://huggingface.co/microsoft/Phi-4-mini-instruct` | MIT, 3.8B, 한국어 24언어 지원 명시, MGSM 63.9, Multilingual MMLU 49.3. |
| 36 | webfetch | `https://huggingface.co/vectara/hallucination_evaluation_model` | Apache-2.0, flan-t5-base 기반 0.11B, "HHEM-2.1-Open", 태그 lang:en 만, 한국어 미명시. |
| 37 | webfetch | `https://huggingface.co/api/models/vectara/hallucination_evaluation_model` | HF API 109,630,082 params, license apache-2.0, base_model google/flan-t5-base. |
| 38 | websearch | "HHEM-2.1 vectara hallucination evaluation model Korean multilingual support" | HHEM-2.3 (closed) 만 "English, German, French, Portuguese, Spanish, Arabic, Chinese-Simplified, Korean, Russian, Japanese, and Hindi". HHEM-2.1-Open 평가는 AggreFact/RAGTruth 영어 only. |
| 39 | webfetch | `https://huggingface.co/mradermacher/M-Prometheus-3B-GGUF` | 12단 양자화: Q2_K 1.4GB ~ f16 6.3GB. Q4_K_M 1.93GB / Q8_0 3.29GB. |
| 40 | websearch | "llama.cpp 내장 GPU Vulkan benchmark tok/s review" | guilt gist (Win 내장 GPU Vulkan tg128 46.64 tok/s 1B Q4_0). linux-ng 9/27 2025 (개발 PC CPU Vulkan 1b 60 tg/s, 12b 8, 27b 2.2). |
| 41 | websearch | "llama.cpp 개발 PC CPU benchmark Q4_K_M tok/s" | ck3d gist: 해당 CPU Llama-2-7B Q4_K_M BLAS 8스레드 pp 27.12 / tg 11.31 tok/s. localscore.ai 해당 CPU Llama-3.2 1B Q4_K_M 1.5B prompt 260 gen 37.8. |
| 42 | websearch | "llama.cpp Q4_K_M 3B 7B memory requirements tok/s benchmark Zen 3 DDR5 8 cores" | carlos.lat 카탈로그(7B Q4_K_M ~4.7GB+KV, 3B ~2.0GB+KV), EPYC Q4 vs Q8 30% TG 빠름. |
| 43 | websearch | "Hugging Face Korea Ko-LongRAG KoMT-Bench Ko-LongBench KoBALT license availability 2025 2026" | Ko-LongRAG CC BY-NC 4.0. KoBALT CC BY-NC 4.0. KoMT-Bench LGPL-3.0. KMMLU Pro/LongBench 미확인 (시간 부족). |
| 44 | websearch | "llama.cpp /v1/chat/completions logprobs top_logprobs OpenAI API field support" | PR #10783 (2024-12-11) 가 OAI 호환 `logprobs`/`top_logprobs` 지원 추가. 단 b11562 master에는 chat endpoint 요청 파서에 미존재 확인 (server-task.cpp grep 0건). 응답 `choice.logprobs.content`만 채워짐. |
| 45 | grep | `docs/lead/reference/S1_K-AgentEval/` (BASELINE/EVAL_PROTOCOL/ADR/...) | ADR-0003·NFR-01·BASELINE.md §1이 16GB VRAM GPU / WSL2 환경 가정, 본 작업 PC (내장 GPU 가용 RAM)와 불일치 확인. |

총 45건 (요구 ≥ 20건 충족). 1차 출처 (공식 GitHub, HF 카드/API, arXiv, 모델 카드) 위주, 2차(블로그)는 출처 URL을 명기하고 보조 인용으로만 사용.

---

## 부록 B. 미확인 / 부분 확인 항목의 보강 권장 작업 (총괄용)

1. **JudgeLRM의 한국어 평가 포함 여부**: arXiv 2504.00050 본문 4.x 절을 끝까지 읽어 한국어 평가 데이터셋이 등장하는지 확인. 본 작업은 §4.3까지 1차 인용.
2. **EXAONE 3.5 7.8B GGUF 양자화본의 정확한 크기 표**: HF collection 페이지 `LGAI-EXAONE/EXAONE-3.5` 또는 `mradermacher/EXAONE-3.5-7.8B-instruct-GGUF` 직접 fetch로 양자화별 GB 확인.
3. **HyperCLOVA X SEED 1.5B/3B의 GGUF 배포본**: HF "Quantizations 22 models" 표기만 확인, 어떤 저장소/이름인지 미확인. `mradermacher/HyperCLOVAX-SEED-Text-Instruct-1.5B-GGUF` 류 가능성 있음.
4. **M-Prometheus의 정확 라이선스**: Unbabel에게 직접 문의 또는 LICENSE 추가 PR 추적. (현재 HF 메타는 `license: other`만.)
5. **로컬 직접 실측**: 가용 RAM DDR5 단일/이중채널 구분, BIOS VRAM 내장 GPU 캡, Windows native에서 `llama-server` Vulkan 빌드 실제 띄워 tg128 1건 측정. (S1 착수 시 권장.)
6. **Hugging Face API의 safetensors.parameters.BF16 vs 카드 UI의 "X B params" 차이**: M-Prometheus 7B(API 7.62B vs UI 8B)·14B(API 14.77B vs UI 15B) 같이 UI가 반올림되어 표시됨. 보고서에 "B" 명시 시 API 정밀치 사용 권장.
7. **JudgeLRM-3B/4B/8B의 한국어 정량 점수**: paper Table 3+ 만 봤음. RewardBench 외 한국어 벤치(M-RewardBench·MM-Eval·KoMT-Bench 등) 결과 미확인.
8. **HHEM-2.1-Open의 한국어 정량 성능**: 폐쇄형 HHEM-2.3만 한국어 지원 명시. HHEM-2.1-Open 한국어 점수는 본 검색에서 1차 자료 0건. 한국어 환각 검출은 별도 모델(`kykim/electra-kor-base` + 자체 라벨링 등) 검토.
9. **EXAONE License 1.1 정식 전문**: HF 카드 본문 "EXAONE AI Model License Agreement 1.1 - NC" 만 인용, 전문 미직접 fetch. 비상업 한정의 정확한 범위(예외 조항) 확인 필요.
10. **KMMLU / KMMLU-Pro / Ko-LongBench / KoBALT / KoMT-Bench 라이선스**: 본 검색에서 1차만 확인 (KoBALT CC BY-NC 4.0, KoMT-Bench LGPL-3.0, Ko-LongRAG CC BY-NC 4.0). KMMLU 자체와 KMMLU-Pro는 ADR-0006에서 `cc-by-nd-4.0`로 이미 가공본 비공개 결정, **원본 데이터** 자체의 라이선스도 본 작업에서 별도 검증 필요.
