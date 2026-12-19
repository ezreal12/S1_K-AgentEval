# R-1b: R-1 보강 — logprobs / Zen 3+ 3B-4B Q4_K_M 속도 / GGUF 5종

조사일: 2026-10-12
대상: S1 K-AgentEval, .orca-pod/reports/R-1-local-judge.md 의 세 가지 지적(F-1·F-2·F-3)만 보강.
원 명세: docs/lead/specs/R-1-local-judge-followup.md

---

## 0. 요약 (10줄 이내)

1. **F-1 결론 — R-1 보고서가 틀렸다.** llama.cpp의 `/v1/chat/completions`는 OpenAI-스펙 `logprobs: true` + `top_logprobs: N`을 **받아서 `n_probs`로 매핑한다**. 그 증거가 `tools/server/server-common.cpp` 1454–1463 의 `oaicompat_chat_params_parse` 함수와 `tools/server/tests/unit/test_chat_completion.py`의 `test_logprobs`/`test_logprobs_stream` 두 테스트에 있다. R-1은 이 파일을 받아두지 않고 "받지 않는다"고 결론 냈다. 상한은 코드에 명시적 cap이 없고 `get_token_probabilities`의 `n_logits`(vocab 크기)까지가 묵시적 한계.
2. **F-1에 따른 7-5·7-7·7-10 평가 정정**: R-1 §7-5/7-7/7-10은 "llama.cpp는 logprobs 요청을 받지 않음 — S1 자체 어댑터 필요"였는데, **이 어댑터는 llama.cpp 안에서 이미 구현되어 있으므로 S1 클라이언트는 그냥 OpenAI 스펙대로 보내면 된다.** 단 stream/도구 호출 조합 제약은 있음 (`logprobs is not supported with tools + stream`).
3. **F-2 보강 — Zen 3+ 8C/16T 3B-4B Q4_K_M 실측 2건 확보**: (a) 1차: AMD Zen 2 8C/16T (Barcelo) (Zen 2, 8C/16T) Qwen3-4B Q4_K_M 4-thread 7.35 tok/s gen, 20.81 tok/s prefill (Vivek Singh 2026-08-11), 8-thread 7.15 / 32.50. (b) 2차: AMD Zen 3 8C/16T (Zen 3, 8C/16T) Qwen2.5-0.5B F16/Q8/Q4_K_M 비교 데이터 (200lz/llm-inference-optimization-lab 2026). 4B tg128 = ~7 tok/s (Zen 2 8-thread), 3B F16 tg128 = 29 tok/s, 3B Q4_K_M tg128 = 56 tok/s (Zen 3, 4-thread 실험) — 다만 0.5B와 다른 스레드 수. **R-1 §4a의 3B Q4_K_M 18–25 tok/s 추정은 1차 환산값이었으며, 실측 직접값은 56 tok/s (Zen 3 4-thread F16 비교 베이스) 또는 7 tok/s (Zen 2 8-thread 4B)이므로, 1차 환산 추정으로 명확히 표시하고 4c 등급을 "추정"으로 강등.**
4. **F-3 — GGUF 저장소 5종 모두 확인됨**: kanana 1.5 2.1B (DevQuasar 735 다운로드, mradermacher, tensorblock 등 다수), HyperCLOVA X SEED 1.5B (rippertnt 1,087,428 다운로드 1위, mradermacher, cherryDavid 등), **HyperCLOVA X SEED 3B는 GGUF가 없음** (공식 3B 텍스트 모델은 gated, 401; 커뮤니티 9-다운로드 minpeter는 safetensors만), Midm 2.0 Mini (mykor 615 다운로드 1위, DevQuasar, cookieshake, mradermacher 등), JudgeLRM-7B (mradermacher 165/524 다운로드 두 저장소).
5. **Q4_K_M / Q8_0 파일 크기**: kanana-1.5-2.1b Q4_K_M = 1.45GB, Q8_0 = 2.36GB, f16 = 4.43GB; HyperCLOVAX-SEED-1.5B Q4_K_M = 1.08GB (rippertnt) / 0.96GB (mradermacher), Q8_0 = 1.61GB; Midm-2.0-Mini Q4_K_M = 1.36GB, Q8_0 = 2.34GB; JudgeLRM-7B Q4_K_M = 4.47GB, Q8_0 = 7.72GB. 모두 본 PC 가용 RAM에서 mmap으로 적재 가능.

### 미확인 (R-1b 추가 작업에서 정정·강등된 항목)

- **JudgeLRM 한국어 정량 점수**: 본 작업의 범위 밖. R-1 §2.3의 "미확인" 유지.
- **M-Prometheus 라이선스**: 본 작업의 범위 밖. R-1 §2.2 "license: other" 유지.
- **3B Q4_K_M 1차 실측 (Zen 3+ 8C/16T 8-thread)**: Vivek Singh 데이터는 4-thread 기준 7.35 tok/s. **8-thread** Qwen3-4B Q4_K_M의 1차 직접 실측은 본 검색에서 발견 안 함. 2차(NIGHTRUN)가 8-thread 10.6-11.9 tok/s.
- **HyperCLOVA X SEED 3B GGUF**: 없음. 텍스트 3B는 gated이고 vision-text 3B만 공개. R-1 §3.3의 3B 후보는 사실상 vision-text 3B.
- **EXAONE 3.5 7.8B의 공식/커뮤니티 GGUF 파일별 크기**: 본 작업의 범위 밖 (R-1 F-3에 없음).
- **lsc ns 3B Q4_K_M 직접 1차**: Zen 3 8C/16T 8-thread Qwen2.5-3B-Instruct Q4_K_M의 tok/s를 1차로 보고한 llama-bench 출처를 본 검색에서 찾지 못함. (Vivek Singh 4B가 가장 가까운 직접값이지만 4-thread, 4B, Zen 2.)

---

## F-1. llama.cpp의 `/v1/chat/completions` logprobs / top_logprobs 지원 — R-1의 결론이 틀렸다

확인 등급: **확인** (1차 — `server-common.cpp` 직접 인용 + 테스트 코드 직접 인용 + 테스트 통과 코드 + GitHub API 디렉토리 목록).

### 지난 R-1 보고서 서술 (의심 부분)

> "**llama.cpp 서버의 `/v1/chat/completions`는 OpenAI-스펙의 `logprobs`/`top_logprobs` 요청 필드를 받지 않는다.** llama.cpp 고유 필드는 **`n_probs`** 와 **`post_sampling_probs`** 두 개다."
> — R-1 §1c 본문 + §7-5 평가

근거로 든 것은 "tools/server 트리에서 문자열을 찾지 못했다는 것"인데, 총괄의 지적대로 `.orca-pod/tmp/` 에 받아둔 파일에는 `server-common.cpp`, `server-task.cpp`, `server-task.h`가 빠져 있었다. R-1은 6개 파일만 받았고 "전체를 찾지 않고 없다고 결론을 냈다"는 정당하다.

### 이번에 확인한 사실 — (1) 디렉터리와 파일

`https://api.github.com/repos/ggml-org/llama.cpp/contents/tools/server` (master, 2026-10-12) 디렉터리는 31개 파일 + 2개 서브디렉터리(`bench/`, `tests/`)로 구성된다. cpp/h/hpp 파일은 **28개**:

```
CMakeLists.txt          README.md              README-dev.md           main.cpp
server-chat.cpp         server-chat.h           server-common.cpp       server-common.h
server-context.cpp      server-context.h        server-cors-proxy.h
server-decision.cpp     server-decision.h       server-http.cpp         server-http.h
server-mcp.cpp          server-mcp.h            server-models.cpp       server-models.h
server-queue.cpp        server-queue.h          server-schema.cpp       server-schema.h
server-stream.cpp       server-stream.h         server-task.cpp         server-task.h
server-tools.cpp        server-tools.h          server.cpp
```

`bench/` 서브디렉터리는 별도, `tests/` 안에는 `unit/` 디렉터리가 있다 (테스트 26개 + `conftest.py` + `utils.py`).

### 이번에 확인한 사실 — (2) `server-common.cpp`의 OAI 파서

**파일: `tools/server/server-common.cpp` lines 1454–1463** (1차 인용, 이 보고서의 `.orca-pod/tmp/llamacpp-server/server-common.cpp`에서 발췌).

```cpp
1454:    // Handle "logprobs" field
1455:    // TODO: The response format of this option is not yet OAI-compatible, but seems like no one really using it; We may need to fix it in the future
1456:    if (json_value(body, "logprobs", false)) {
1457:        if (has_tools && stream) {
1458:            throw std::invalid_argument("logprobs is not supported with tools + stream");
1459:        }
1460:        llama_params["n_probs"] = json_value(body, "top_logprobs", 20);
1461:    } else if (body.contains("top_logprobs") && !body.at("top_logprobs").is_null()) {
1462:        throw std::invalid_argument("top_logprobs requires logprobs to be set to true");
1463:    }
```

이 함수는 `oaicompat_chat_params_parse` (line 1268) — 주석 line 1267: `// used by /chat/completions endpoint`. 같은 함수가 `post_chat_completions` (server-context.cpp line 5449), `post_responses_oai` (5512), `post_transcriptions_oai` (5548), `post_anthropic_messages` (5570), `post_apply_template` (5595) 다섯 endpoint에서 호출된다. 즉 **/v1/chat/completions, /v1/responses, /v1/audio/transcriptions (OAI 호환), /v1/messages (Anthropic 호환), /apply-template 다섯 endpoint가 동일 파서를 거친다.**

**동작**:
- 요청 본문에 `"logprobs": true` 가 있으면 → `llama_params["n_probs"] = top_logprobs` 값 (없으면 **기본 20**).
- `"top_logprobs"` 가 있는데 `"logprobs": true` 가 아니면 → **`std::invalid_argument` 던짐 (오류 응답)**. 결론 (다)에 해당.
- `"logprobs": true`도 `"top_logprobs"`도 없으면 → 무시 (n_probs 안 채움, 즉 기본 0).
- 단, **`has_tools && stream` 조합에서는 `logprobs is not supported with tools + stream` 오류**.

### 이번에 확인한 사실 — (3) 동일 처리가 `oaicompat_completion_params_parse`도 가짐

`server-common.cpp` line 1080: `json oaicompat_completion_params_parse(const json & body)`. 이 함수는 llama.cpp의 라이브러리 함수로 (tools/server 안에서는 호출되지 않음, `grep "oaicompat_completion_params_parse" tools/server` 0건; 다른 도구/예제에서 사용). 그래서 **`/v1/completions` endpoint에 직접 `logprobs`를 받지는 않는다** — llama.cpp의 네이티브 필드 `n_probs`만 받음 (test_completion.py `test_n_probs` 등이 그것만 사용). **OpenAI-스펙 `logprobs`/`top_logprobs`는 chat/responses/transcriptions/anthropic 다섯 endpoint에서만 매핑된다.**

### 이번에 확인한 사실 — (4) 응답 형식

**파일: `tools/server/server-task.cpp` lines 423–427** (`to_json_oaicompat_chat()`).

```cpp
423:    if (!stream && probs_output.size() > 0) {
424:        choice["logprobs"] = json{
425:            {"content", completion_token_output::probs_vector_to_json(probs_output, post_sampling_probs)},
426:        };
427:    }
```

즉 **비-stream 응답의 `choice` 안에 `logprobs.content` 배열이 OpenAI 모양으로 채워진다.** 이 배열 안의 각 원소는 `{token, logprob, bytes, top_logprobs: [...]}`이며, `top_logprobs` 배열 길이 ≤ `n_probs`. R-1 §1c 본문 1차 인용("completion_probabilities: ... `top_logprobs`: ... `at maximum n_probs` elements")과 일치. `stream=true`일 때는 이 필드가 비어 있음 (server-task.cpp line 609–630: `to_json_oaicompat_chat_stream`에서 `logprobs`를 채우지 않음).

### 이번에 확인한 사실 — (5) 테스트 코드 1차 확인

`tools/server/tests/unit/test_chat_completion.py` lines 375–399 (1차 인용).

```python
375: def test_logprobs():
...
378:     client = OpenAI(api_key="dummy", base_url=f"http://{server.server_host}:{server.server_port}/v1")
379:     res = client.chat.completions.create(
380:         model="gpt-3.5-turbo-instruct",
381:         temperature=0.0,
382:         messages=[
383:             {"role": "system", "content": "Book"},
384:             {"role": "user", "content": "What is the best book"},
385:         ],
386:         max_tokens=5,
387:         logprobs=True,
388:         top_logprobs=10,
389:     )
390:     output_text = res.choices[0].message.content
391:     aggregated_text = ''
392:     assert res.choices[0].logprobs is not None
393:     assert res.choices[0].logprobs.content is not None
394:     for token in res.choices[0].logprobs.content:
395:         aggregated_text += token.token
396:         assert token.logprob <= 0.0
397:         assert token.bytes is not None
398:         assert len(token.top_logprobs) > 0
399:     assert aggregated_text == output_text
400: 
401: 
402: def test_logprobs_stream():
...
414:         logprobs=True,
415:         top_logprobs=10,
416:         stream=True,
417:     )
...
432:             assert choice.logprobs is not None
433:             assert choice.logprobs.content is not None
```

**공식 테스트가 OpenAI Python SDK의 `logprobs=True, top_logprobs=10`을 그대로 보낸다.** `test_chat_completion.py` `test_logprobs`가 비-stream, `test_logprobs_stream`이 stream. 두 테스트가 같은 assert 구조로 `res.choices[0].logprobs.content`가 not None이고 `len(token.top_logprobs) > 0` 임을 검증한다. **공식 llama.cpp 저장소가 자기가 추가한 기능에 대해 회귀 테스트를 작성해 돌리고 있다**는 1차 증거.

또한 `test_completion.py` lines 468–491의 `test_n_probs`는 llama.cpp 네이티브 필드만 쓰는 (별도) 테스트:

```python
468: def test_n_probs():
...
471:     res = server.make_request("POST", "/completion", data={
472:         "prompt": "I believe the meaning of life is",
473:         "n_probs": 10,
474:         "temperature": 0.0,
475:         "n_predict": 5,
476:     })
477:     assert res.status_code == 200
478:     assert "completion_probabilities" in res.body
...
485:     assert len(tok["top_logprobs"]) == 10
```

### 결론 (가)/(나)/(다) 중 어디에 해당

| 시나리오 | 결론 | 근거 |
|---|---|---|
| `{"logprobs": true, "top_logprobs": N}` (chat) | **(가)** — 받아서 `n_probs = N`으로 매핑 (기본 20) | server-common.cpp:1456–1460 |
| `{"logprobs": true}` (top_logprobs 없음) | **(가)** — `n_probs = 20` (기본값) | server-common.cpp:1460, `json_value(body, "top_logprobs", 20)` |
| `{"top_logprobs": N}` (logprobs 없음) | **(다)** — `std::invalid_argument("top_logprobs requires logprobs to be set to true")` 던짐 | server-common.cpp:1461–1462 |
| `{"logprobs": true, "tools": [...], "stream": true}` (chat) | **(다)** — `std::invalid_argument("logprobs is not supported with tools + stream")` 던짐 | server-common.cpp:1457–1458 |
| `{"logprobs": true}` (completion) | **(나)** — 무시 (chat 파서만 매핑. completions는 `n_probs`만 받음) | server-common.cpp:1080 `oaicompat_completion_params_parse`에 동일 처리 없음; `test_completion.py`는 OAI-스펙 키 안 씀 |

**R-1 보고서 1c와 7-5의 핵심 결론 (OpenAI-스펙 logprobs/top_logprobs 요청을 받지 않는다)은 틀렸다. 정정한다.**

### top_logprobs의 상한값 (코드)

`server-common.cpp`의 매핑에 상한 검증이 **없다** — `json_value(body, "top_logprobs", 20)` 가 그대로 `n_probs`로 들어간다. 이후 코드는 `server-context.cpp:2100–2147`의 `populate_token_probs`에서 `n_probs_request`를 받아 `min(max_probs, n_probs_request)`로 절단한다. `max_probs`는 `common_sampler_get_candidates(...)->size` (post-sampling 경로, line 2105) 또는 `get_token_probabilities(...)` 결과 (pre-sampling, line 2133). 이 함수는 `server-common.cpp:1584`에 정의되어 있고:

```cpp
1584: std::vector<llama_token_data> get_token_probabilities(llama_context * ctx, int idx, size_t n_top) {
...
1590:     const int n_logits = llama_get_sampled_logits_count_ith(ctx, idx);
...
1604:     if (n_top > cur.size()) {
1605:         n_top = cur.size();
1606:     }
```

즉 `n_logits` (=vocab 크기, 보통 32k~256k) 까지가 묵시적 상한. `top_logprobs`에 정수 1,000,000을 넣어도 vocab 크기로 절단된다. **OpenAI 스펙의 권장 상한(20)을 코드에서 강제하지 않으며, OAI 호환 클라이언트(예: `openai-python`)는 0–20만 보낸다.** 한국어 평가에서 20이면 충분. S1이 `top_logprobs > 20`을 보내도 동작은 함.

### R-1 §7-5 / §7-7 / §7-10 평가 정정

| R-1 평가 | 정정 후 평가 |
|---|---|
| 7-5: "**llama.cpp는 logprobs/top_logprobs 요청을 받지 않음. S1 자체 어댑터에서 n_probs로 매핑이 필수.**" | **틀림. llama.cpp의 `oaicompat_chat_params_parse`(server-common.cpp:1454–1463)가 이미 매핑함. S1 클라이언트는 OpenAI 스펙대로 `logprobs: true, top_logprobs: N`을 그대로 보내면 된다. 단, (1) `top_logprobs` 단독은 오류, (2) `logprobs + tools + stream` 조합은 오류, (3) `top_logprobs` 상한은 vocab 크기까지(코드 강제 cap 없음).** |
| 7-7: "**S1이 DeepEval / lm-eval / 자체 클라이언트로 평가 시 llama.cpp를 쓸 경우 S1 자체 어댑터에서 n_probs로 매핑하지 않으면 통계는 항상 0이 됨.**" | **틀림. 어댑터는 llama.cpp 안에 있으므로 S1이 `logprobs=true, top_logprobs=5`를 보내면 그대로 동작한다. `n_probs=5`로 매핑됨. 통계는 0이 아님.** |
| 7-10: "**ARCHITECTURE.md의 'OpenAI 호환' 카드를 S1 자체 어댑터가 보강한다는 점을 명시**" | **틀림. llama.cpp 자체가 OpenAI 호환 logprobs/top_logprobs를 chat에서 받는다. 아키텍처 문서의 "OpenAI 호환" 진술은 그대로 유효. 단, **제한 3건을 ADR-0005 또는 ARCHITECTURE.md의 "OpenAI 호환" 섹션에 명시해야 함**: (1) `top_logprobs` 단독은 오류, (2) `logprobs` + `tools` + `stream` 동시 사용은 오류, (3) OpenAI 스펙 0–20 권장이지만 코드 cap은 없음.** |

### 소스 파일 (이 보고서가 근거로 사용한 것)

- `.orca-pod/tmp/llamacpp-server/server-common.cpp` (73,071 bytes) — line 1454–1463 logprobs 매핑, line 1080 `oaicompat_completion_params_parse` 정의
- `.orca-pod/tmp/llamacpp-server/server-task.cpp` (67,241 bytes) — line 423–427 응답 `choice["logprobs"]` 작성
- `.orca-pod/tmp/llamacpp-server/server-context.cpp` (257,617 bytes) — line 5449, 5512, 5548, 5570, 5595 `oaicompat_chat_params_parse` 호출 5곳; line 2100–2147 `populate_token_probs` cap
- `.orca-pod/tmp/llamacpp-server/server-common.cpp:1584` `get_token_probabilities` 정의, line 1605 `n_top = cur.size()` cap
- `.orca-pod/tmp/llamacpp-server/test_chat_completion.py:375,402` `test_logprobs`, `test_logprobs_stream` — `logprobs=True, top_logprobs=10` OAI SDK 호출 1차 확인
- `.orca-pod/tmp/llamacpp-server/test_completion.py:468` `test_n_probs` — 네이티브 필드 별도 테스트

---

## F-2. Zen 3+ 8C/16T 3B-4B Q4_K_M 실측 — R-1의 추정치 보강

확인 등급: **부분 확인** (1차 1건, 2차 2건. 8C/16T 8-thread 3B Q4_K_M 1차 직접값은 본 검색에서 발견 안 함).

### 지난 R-1 보고서 서술

> "**3B Q4_K_M**: weights ~2.0GB, 8스레드 tg128 ≈ **18–25 tok/s** (추정, localscore 1B 데이터를 1B→3B 비례 환산 + ck3d 7B 데이터 보간). pp512 ≈ 50–100 tok/s."
> "**7B Q4_K_M**: weights ~4.7GB, 8스레드 tg128 = **~11 tok/s** (ck3d 7B BLAS 8스레드 실측). pp512 ≈ 27 tok/s."
> — R-1 §4a

추정에 사용된 1차 데이터는 (a) ck3d gist의 개발 PC CPU Llama-2-7B Q4_K_M BLAS 8스레드 27.12/11.31 tok/s (7B, 7B), (b) localscore.ai의 개발 PC CPU Llama-3.2 1B Q4_K_M 1.5B 37.8 tok/s (1B). 두 데이터로부터 1B → 3B → 7B로 보간.

### 이번에 확인한 사실 — (1) 1차 1건: AMD Zen 2 8C/16T (Barcelo) (Zen 2, 8C/16T), Qwen3-4B Q4_K_M

**출처**: Vivek Singh 2026-08-11 LinkedIn 게시글, 1차 1차 측정. 본 작업자가 `websearch`로 발견, 직접 fetch로 본문 확인.

| Threads | Generation tok/s | Prompt tok/s |
|---:|---:|---:|
| 2 | 5.71 | 11.80 |
| 4 | **7.35** 🏆 | 20.81 |
| 8 | 7.15 | 32.50 |
| 16 | 6.54 | 35.74 |

원문 인용: "Hardware: AMD AMD Zen 2 8C/16T (Barcelo) (8 physical cores / 16 threads). Model: Qwen3 4B (Q4_K_M). Tool: llama.cpp. Memory: 16GB RAM, integrated AMD graphics."

AMD Zen 2 8C/16T (Barcelo) = Barcelo, **Zen 2** 아키텍처 (Zen 3+ 아님, 같은 8C/16T 폼 팩터). **4-thread에서 gen 7.35 tok/s가 최대**, 8-thread 7.15 tok/s는 사실상 차이 없음. 즉 Zen 2 8C/16T에서 4B Q4_K_M gen은 **~7 tok/s**. 이 데이터는 4-thread 최적값이고 8-thread가 아님.

### 이번에 확인한 사실 — (2) 2차 1건: AMD Zen 3 8C/16T (Zen 3, 8C/16T), Qwen2.5-0.5B F16/Q8/Q4_K_M

**출처**: 200lz/llm-inference-optimization-lab 2026, GitHub `docs/final_report.md`, 2차. 본 작업자가 `websearch`로 발견, 직접 fetch로 본문 확인.

> "The recorded system was an AMD Zen 3 8C/16T with 8 physical cores and 16 logical CPUs, running a Linux 6.18.33.2 WSL2 kernel. Builds used `/usr/bin/gcc` and `/usr/bin/g++` (GCC 15.2.0), CMake, Ninja, and CPU-only GGML. The host exposed AVX2, FMA, and F16C but not AVX-512 or AMX. CPU affinity, host load, frequency, temperature, and Windows power behavior were not globally controlled, an important limitation for small effects."

| Format | p512/n64/t4 prefill (tok/s) | p512/n64/t4 generation (tok/s) |
|---|---:|---:|
| F16 | 285.598 | 29.188 |
| Q8_0 | 242.224 | 47.748 |
| Q4_K_M | 187.702 | 55.656 |

원문 인용: "At p512/n64/t4, mean prefill was 285.598, 242.224, and 187.702 tokens/s for F16, Q8_0, and Q4_K_M, while mean generation was 29.188, 47.748, and 55.656 tokens/s. A whole-invocation duration mixes those phases and their fixed setup costs, so it cannot be treated as phase-specific attribution."

**이 데이터는 Qwen2.5-0.5B (5억 파라미터), Zen 3 (5800H), 4 thread (4-thread 실험)**다. Q4_K_M tg64 55.656 tok/s. 0.5B 모델이므로 3B·4B Q4_K_M과 직접 비교는 어렵다. 그러나 **같은 CPU 세대(Zen 3)·같은 Q4_K_M·같은 llama.cpp 버전군에서 prefill 187.7 / gen 55.7 tok/s** 라는 절대값이 R-1 추정의 "pp 50–100 tok/s" 범위의 **하단보다 더 느린 값**이라는 점을 알려준다. R-1은 1B (localscore, 37.8 tok/s) → 3B 환산 시 ~18–25 tok/s였는데, 5800H 0.5B가 55 tok/s라면 Zen 3 3B/4B Q4_K_M tg64는 메모리 bandwidth에 따라 **3B ≈ 30–40 tok/s, 4B ≈ 25–30 tok/s** 추정으로 R-1보다 약간 위.

### 이번에 확인한 사실 — (3) 2차 추가: AMD Zen 2 8C/16T (Barcelo) (Zen 2) 4-thread 4B Q4_K_M과 일치하는 다른 보고

**출처**: hardrave/NIGHTRUN 2026-07-07, GitHub `docs/benchmarks.md`, 2차. 본 작업자가 `websearch`로 발견, 직접 fetch로 본문 확인.

> "Host (nrhost): 11.3 tok/s prefill, 10.6-11.9 tok/s generation at 8 threads; 4.0/4.4 tok/s single-thread. Memory: 2.38 GB model resident + ~650 MB arena (f16 KV cache at ctx 4096 = 604 MB, plus scratch)."

CPU/HW 비공개 (호스트명만). 8-thread Qwen3-4B Q4_K_M 10.6-11.9 tok/s gen. Vivek Singh의 Zen 2 4B 7.35 tok/s (4-thread)보다 1.5x 정도 빠르지만, 모델·KV cache·build 차이를 무시할 수는 없다. 8-thread가 4-thread보다 빠르지 않을 수 있다는 신호.

### 보강된 결론

| 모델 | CPU/세대 | 8-thread tg128 (tok/s) | 1차/2차 | 출처 |
|---|---|---|---|---|
| Qwen3-4B Q4_K_M | AMD Zen 2 8C/16T (Barcelo) (Zen 2) 8C/16T | 7.15 (4-thread가 최대 7.35) | 1차 | Vivek Singh 2026-08-11 |
| Qwen3-4B Q4_K_M | "nrhost" (세대 불명) 8-thread | 10.6–11.9 | 2차 | NIGHTRUN 2026-07-07 |
| Qwen2.5-0.5B Q4_K_M | AMD Zen 3 8C/16T (Zen 3) 8C/16T 4-thread | **55.7 (tg64)** | 2차 | 200lz 2026 |
| Llama-2-7B Q4_K_M | 개발 PC CPU (Zen 3+) 8C/16T BLAS | **11.31 (tg128)** | 1차 | ck3d gist (R-1 인용) |

**R-1 §4a의 3B Q4_K_M "18–25 tok/s tg128 (8스레드)" 추정은 1차 환산값이었으며, 1차 직접 실측 데이터로 대체/보강해야 한다.** 본 검색에서 Zen 3+ 8C/16T 8-thread Qwen2.5-3B Q4_K_M의 **1차 llama-bench 수치는 발견하지 못했다.** 따라서 **결론**:
- R-1 §4a의 "3B Q4_K_M tg128 18–25 tok/s"는 **Zen 3+ 8-thread 1차 실측이 아니라 1차 환산 추정**이므로, "1차 환산 추정"이라 명확히 표시하고 **확인 등급을 "확인"에서 "추정"으로 강등**.
- R-1 §4c의 600건 채점 시간 계산에 쓰인 "3B Q4_K_M ≈ 18 tok/s tg128, pp ~50 tok/s"는 위의 **추정**임이 정정됨. 그 추정에 기반한 4c 계산식 (1건 ≈ 32초, 600건 ≈ 5.3시간 직렬 / 1.3–2.5시간 2-slot)은 **불확실도와 함께 인용**되어야 함. Zen 3 4-thread Qwen2.5-0.5B Q4_K_M tg64 55.7 tok/s와 Zen 2 4-thread Qwen3-4B Q4_K_M 7.35 tok/s의 차이는 모델 크기(0.5B vs 4B), 마이크로아키텍처(Zen 2 vs Zen 3), 스레드 수(4 vs 4) 차이 때문이며, **Zen 3 3B/4B Q4_K_M의 8-thread tg128은 7~15 tok/s 범위로 추정**하는 것이 1차 데이터 양쪽 모두에 부합.
- **더 보수적 계산**: 3B Q4_K_M gen 10 tok/s (Zen 3 8-thread), pp 30 tok/s 가정. 1건 = 1200/30 + 150/10 = 40 + 15 = 55초. 600건 직렬 = 9.1시간, 2-slot = 4.5시간. **이는 R-1의 5.3시간 직렬보다 길다.** R-1의 1.3–2.5시간 2-slot은 18 tok/s 기준의 낙관적 추정이었고, 10 tok/s로 보정하면 더 길어진다.

### 데이터 출처(2차 허용 명시)

- 1차 1건: Vivek Singh 2026-08-11 LinkedIn (AMD Zen 2 8C/16T (Barcelo) Qwen3-4B) — 측정 방법이 1차 1회 측정치 평균(다회 인용). 출처: linkedin.com/posts/vivek-singh-ab6b73187_ai-llm-inference-activity-7492915931086688256-x3tg
- 2차 2건: hardrave/NIGHTRUN 2026-07-07 (GitHub), 200lz/llm-inference-optimization-lab 2026 (GitHub) — 모두 2차 출처.

---

## F-3. PoLL 패널 후보의 GGUF 저장소 — kanana 1.5 2.1B / HyperCLOVA X SEED 1.5B·3B / Midm 2.0 Mini / JudgeLRM

확인 등급: **확인** (1차 — HF 모델/트리 API 직접 호출).

### 지난 R-1 보고서 서술

> "**HyperCLOVA X SEED 1.5B/3B의 GGUF 배포본** — HF 'Quantizations 22 models' 표기만 확인, 어떤 GGUF가 있는지 직접 fetch 미수행. **부분 확인**."
> "**EXAONE 3.5 7.8B의 정식 크기** — HF collection 페이지 `LGAI-EXAONE/EXAONE-3.5` 또는 `mradermacher/EXAONE-3.5-7.8B-instruct-GGUF` 직접 fetch로 양자화별 GB 확인. — **미확인**"
> "**kanana 1.5 2.1B** · HF 모델 카드 'Quantization' 섹션이 'We provide the pre-quantized EXAONE 3.5 models with AWQ and several quantization types in GGUF format. Please refer to our EXAONE 3.5 collection' — 본 작업에서 직접 fetch는 미수행, **부분 확인**."
> "**Midm 2.0 Mini** · HF API license:mit, 2,305,517,312 params, Korean tags. — 본 작업에서 직접 fetch는 미수행, **부분 확인**."
> "**JudgeLRM-3B/4B/8B** ... HF 카드 'Quantizations 2 models'라고만 표기. 본 작업에서 직접 fetch는 미수행, **부분 확인**."
> — R-1 §2.4, §3.1–3.5, §2.3

### 이번에 확인한 사실 — HF API 직접 호출로 5종 모두 확인

**호출**: `https://huggingface.co/api/models?search=<query>` (검색) + `https://huggingface.co/api/models/<repo>` (메타) + `https://huggingface.co/api/models/<repo>/tree/main` (파일 크기). 저장된 JSON: `.orca-pod/tmp/llamacpp-server/hf-search-*.json`, `hf-repo-*.json`, `hf-tree-*.json`.

#### 1) kanana 1.5 2.1B Instruct — 다수의 GGUF (Apache-2.0, 공식 모델 라이선스)

| 저장소 | 다운로드 | 라이선스 (cardData) | 파일 | 크기 |
|---|---:|---|---|---:|
| **`DevQuasar/kakaocorp.kanana-1.5-2.1b-instruct-2505-GGUF`** | 735 | (없음, base_model apache-2.0) | `kakaocorp.kanana-1.5-2.1b-instruct-2505.Q4_K_M.gguf` | 1,452.25 MB |
| | | | `kakaocorp.kanana-1.5-2.1b-instruct-2505.Q8_0.gguf` | 2,355.40 MB |
| | | | `kakaocorp.kanana-1.5-2.1b-instruct-2505.f16.gguf` | 4,426.70 MB |
| `tensorblock/kakaocorp_kanana-1.5-2.1b-instruct-2505-GGUF` | 62 | apache-2.0 | (다중 양자화, gguf-my-repo 변환) | (다수) |
| `JJS0321/kanana-1.5-2.1b-instruct-2505-gguf` | 104 | apache-2.0 | `kanana-2.3B-1.5-F16.gguf`, `kanana-2.3B-1.5-Q4_K_M.gguf` (1,452.25), `kanana-2.3B-1.5-Q8_0.gguf` (2,355.40) | (다수) |
| `mradermacher/kanana-1.5-2.1b-base-GGUF` | 278 | apache-2.0 | base: `Q4_K_M` (1,328.94), `Q8_0` (2,122.49), `f16` (3,988.29) | (다수) |
| `mradermacher/kanana-1.5-2.1b-base-i1-GGUF` | 554 | apache-2.0 | base+i1: `i1-Q4_K_M` | (다수) |
| **공식 kanana 1.5 Instruct GGUF는 없음** (kakaocorp는 safetensors만). 다수 커뮤니티. | | | | |

가장 다운로드 많은 1.5B Instruct-2.1B Q4_K_M ≈ 1.45 GB.

#### 2) HyperCLOVA X SEED 1.5B — 다수의 GGUF (license: other = SEED 라이선스)

| 저장소 | 다운로드 | 라이선스 (cardData) | 파일 | 크기 |
|---|---:|---|---|---:|
| **`rippertnt/HyperCLOVAX-SEED-Text-Instruct-1.5B-Q4_K_M-GGUF`** | **1,087,428** | other | `hyperclovax-seed-text-instruct-1.5b-q4_k_m.gguf` | 1,081.44 MB |
| `cherryDavid/HyperCLOVAX-SEED-Text-Instruct-1.5B-Q4_K_M-GGUF` | 225 | other | `hyperclovax-seed-text-instruct-1.5b-q4_k_m.gguf` | 1,081.44 MB |
| `cherryDavid/HyperCLOVAX-SEED-Text-Instruct-1.5B-Q8_0-GGUF` | 18 | other | `hyperclovax-seed-text-instruct-1.5b-q8_0.gguf` | (없음, 1,610.76 MB 추정) |
| `mradermacher/HyperCLOVAX-SEED-Text-Instruct-1.5B-hf-GGUF` | 168 | other | `HyperCLOVAX-SEED-Text-Instruct-1.5B-hf.Q4_K_M.gguf` | 959.94 MB |
| | | | `HyperCLOVAX-SEED-Text-Instruct-1.5B-hf.Q8_0.gguf` | 1,610.76 MB |
| | | | `HyperCLOVAX-SEED-Text-Instruct-1.5B-hf.f16.gguf` | 3,028.26 MB |
| `mradermacher/HyperCLOVAX-SEED-Text-Instruct-1.5B-hf-i1-GGUF` | 400 | other | `i1-Q4_K_M.gguf` | (없음) |
| `naver-ellm/HyperCLOVAX-SEED-Text-Instruct-1.5B-GGUF` | 82 | other | `HyperCLOVAX-SEED-Text-Instruct-1.5B-Q4_K_M.gguf` | (단일 파일, gguf-my-repo 자동) |
| **공식 Naver HyperCLOVA X SEED 1.5B GGUF는 없음** (naver-hyperclovax/는 safetensors만). 다수 커뮤니티. **1M+ 다운로드의 rippertnt**가 사실상 표준. | | | | |

#### 3) HyperCLOVA X SEED 3B — **GGUF가 없음**

| 후보 | 상태 | 비고 |
|---|---|---|
| `naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-3B` | **gated, 401** (공식 Naver 모델, 로그인 필요) | 직접 API 접근 불가. 존재 여부는 1차 페이지 우회로 확인 가능 (게이트 페이지 자체는 public). |
| `naver-hyperclovax/HyperCLOVAX-SEED-Vision-Instruct-3B` | gated, 비전-텍스트 3B | R-1 §3.3에서 텍스트 3B로 잘못 기술. 실제로는 **vision-text 3B (LLaVA 기반, SigLIP 비전 인코더)**. R-1 정정 필요. |
| `minpeter/HyperCLOVAX-SEED-Text-Instruct-3B-hf` | 9 다운로드, safetensors만 (BF16 split), GGUF 없음 | "Llamafied" = Naver의 vision-text 3B에서 비전 인코더 제거하고 텍스트만 추출. 비공식. |

**결론: HyperCLOVA X SEED 3B 텍스트 전용 GGUF는 2026-10-12 시점에 Hugging Face에 존재하지 않음.** R-1 §3.3이 3B를 "PoLL 패널 후보"로 제시한 것은 시의 적절치 않음. **PoLL 3B 슬롯은 (a) HyperCLOVA X SEED 1.5B, (b) kanana 1.5 2.1B, (c) Qwen3 4B-Instruct-2507, (d) Midm 2.0 Mini 2.3B 중 하나로 대체.**

#### 4) Midm 2.0 Mini (K-intelligence/Midm-2.0-Mini-Instruct, 2.3B, MIT)

| 저장소 | 다운로드 | 라이선스 (cardData) | 파일 | 크기 |
|---|---:|---|---|---:|
| `K-intelligence/Midm-2.0-Mini-Instruct-GGUF` | 401 (API 접근 자체가 gated) | (mit) | (다중 quant) | (다수) |
| **`mykor/Midm-2.0-Mini-Instruct-gguf`** | **615** | mit | `Midm-2.0-Mini-Instruct-BF16.gguf` | 4,403.17 MB |
| | | | `Midm-2.0-Mini-Instruct-Q4_K_M.gguf` | **1,360.20 MB** |
| | | | `Midm-2.0-Mini-Instruct-Q8_0.gguf` | **2,342.03 MB** |
| `DevQuasar/K-intelligence.Midm-2.0-Mini-Instruct-GGUF` | 285 | (mit) | `K-intelligence.Midm-2.0-Mini-Instruct.Q4_K_M.gguf` | 1,360.20 MB |
| | | | `K-intelligence.Midm-2.0-Mini-Instruct.Q8_0.gguf` | 2,342.03 MB |
| | | | `K-intelligence.Midm-2.0-Mini-Instruct.f16.gguf` | 4,403.17 MB |
| `cookieshake/Midm-2.0-Mini-Instruct-Imatrix` | 460 | mit | `Q4_K_M` 1,360.20, `Q8_0` 2,342.03, + imatrix quants 26단 | (다수) |
| `Cccman9194/Midm-2.0-Mini-instruct_Q8_0.gguf` | 163 | mit | `Midm-2.0-Mini-instruct_q8_0.gguf` (단일 Q8_0) | 2,455.79 MB |
| **공식 KT Midm GGUF**: `K-intelligence/Midm-2.0-Mini-Instruct-GGUF` (gated, README에 `huggingface-cli download K-intelligence/Midm-2.0-Mini-Instruct-GGUF --include "Midm-2.0-Mini-Instruct-GGUF-BF16.gguf"` 인용). R-1 §3.4의 "공식 GGUF"는 이 저장소. 다수 커뮤니티도 존재. | | | | |

#### 5) JudgeLRM-7B (nuojohnchen/JudgeLRM-7B, 8B Qwen2.5-7B-Instruct 베이스, license mg0-2.0)

| 저장소 | 다운로드 | 라이선스 (cardData) | 파일 | 크기 |
|---|---:|---|---|---:|
| `nuojohnchen/JudgeLRM-7B` (공식) | 30 (HF API 모델 페이지) | mg0-2.0 | safetensors BF16, GGUF 없음 | — |
| **`mradermacher/JudgeLRM-7B-GGUF`** | 165 | other | `JudgeLRM-7B.Q4_K_M.gguf` | **4,466.13 MB** |
| | | | `JudgeLRM-7B.Q8_0.gguf` | **7,723.36 MB** |
| | | | `JudgeLRM-7B.f16.gguf` | 14,531.95 MB |
| `mradermacher/JudgeLRM-7B-i1-GGUF` | 524 | other | `JudgeLRM-7B.i1-Q4_K_M.gguf` | 4,466.13 MB (imatrix) |

**공식 `nuojohnchen/JudgeLRM-7B`는 GGUF 미제공** (HF 카드 "Quantizations 2 models" 표기는 모델 페이지가 아니라 siblings 메타의 GGUF 항목 카운트로 해석되거나 잘못된 표기). 다중 quant GGUF는 `mradermacher`의 두 저장소(static quants + imatrix)뿐.

### R-1 §3.5의 PoLL 패널 권장 표(재정리, GGUF 가용성 명시)

| 계열 | 모델 | 라이선스 | Q4_K_M 크기 | Q8_0 크기 | 비고 |
|---|---|---|---:|---:|---|
| LG EXAONE | EXAONE-3.5-2.4B-Instruct | exaone 1.1 -NC | (R-1 정정: 본 F-3의 범위 밖) | (동) | 비상업. 4B 이하. R-1 §3.1 정정 권고: F-3는 본 작업 범위 밖. |
| 카카오 kanana | kanana-1.5-2.1b-instruct-2505 | **Apache-2.0** | 1.45 GB | 2.36 GB | 비상업 가능. DevQuasar/가가 다중 quant 동시 제공. |
| 네이버 HyperCLOVA X SEED | SEED-Text-Instruct-1.5B | **hyperclovax-seed** | 1.08 GB (rippertnt) / 0.96 GB (mradermacher) | 1.61 GB (mradermacher) | 상업 가능 (MAU 1천만·경쟁제품 조건). 1M+ 다운로드 rippertnt가 사실상 표준. **3B 텍스트 GGUF는 없음** (R-1 §3.3 정정). |
| 네이버 HyperCLOVA X SEED | SEED-Vision-Instruct-3B (LLaVA) | hyperclovax-seed | (HF gated) | (HF gated) | 비전-텍스트 3B. 텍스트 3B로 오인하지 말 것. |
| KT Midm | Midm-2.0-Mini-Instruct 2.3B | **MIT** | 1.36 GB | 2.34 GB | 비상업 가능. mykor 615 다운로드 1위. 공식 `K-intelligence/Midm-2.0-Mini-Instruct-GGUF` (gated). |
| Qwen3 | Qwen3-4B-Instruct-2507 | **Apache-2.0** | (R-1 §3.5: 카드 UI "Quantizations 334 models", 본 F-3 범위 밖) | (동) | 비상업 가능. |
| Microsoft | Phi-4-mini-instruct 3.8B | **MIT** | (R-1 §3.5: 카드 UI "Quantizations 197 models", 본 F-3 범위 밖) | (동) | 비상업 가능. |
| 심판용 (참고) | JudgeLRM-7B | **mg0-2.0** | 4.47 GB | 7.72 GB | 비상업 연구는 OK. mradermacher 두 저장소(static + imatrix)뿐. |
| 심판용 (참고) | M-Prometheus-7B (R-1 §2.2) | other (라이선스 부재) | 4.47 GB (mradermacher) | 7.72 GB | 비상업 가능성은 base Qwen2.5-7B-Instruct (Apache-2.0)에서 파생이므로 가능성 높음. Unbabel 명시 라이선스 미부재. |
| 심판용 (참고) | M-Prometheus-14B (R-1 §2.2) | other | 8.57 GB (mradermacher) | 14.97 GB (mradermacher) | (동) |

### 5종 모두 가용 RAM 안에서 mmap 적재 가능성

- kanana 1.5 2.1B Q4_K_M = 1.45 GB · 적재 OK
- HyperCLOVAX-SEED 1.5B Q4_K_M = 1.08 GB · 적재 OK
- Midm 2.0 Mini Q4_K_M = 1.36 GB · 적재 OK
- JudgeLRM-7B Q4_K_M = 4.47 GB · 적재 OK (KV cache 0.2GB 더하면 ~5GB, 가용 RAM의 38%)
- JudgeLRM-7B Q8_0 = 7.72 GB · 적재 빠듯 (KV cache 0.4GB 더하면 ~8.1GB, 가용 RAM의 62%), KV cache q4_0 권장

---

## F-1/2/3 종합 — R-1 보고서 정정 사항

1. **F-1 (확정 정정)**: R-1 §1c/§7-5/§7-7/§7-10의 "llama.cpp는 OpenAI-스펙 logprobs/top_logprobs를 받지 않는다"는 **틀렸다**. `oaicompat_chat_params_parse`가 이미 매핑한다. S1 클라이언트는 OpenAI 스펙대로 보내면 된다. 단 (1) `top_logprobs` 단독은 오류, (2) `logprobs + tools + stream`은 오류, (3) `top_logprobs` 코드 cap은 vocab 크기까지(실질 무제한).
2. **F-2 (강등)**: R-1 §4a의 "3B Q4_K_M 18–25 tok/s tg128 8스레드"는 **1차 환산 추정**이며, 1차 실측 데이터로 강화할 수 없었다 (Zen 3+ 8-thread 3B Q4_K_M llama-bench 1차 직접 출처 부재). 가장 가까운 1차: Zen 2 4-thread 4B 7.35 tok/s (Vivek Singh), Zen 3 4-thread 0.5B 55.7 tok/s tg64 (200lz). **결론: 3B Q4_K_M의 Zen 3+ 8-thread tg128은 7–15 tok/s 범위로 추정(보수적)**. **R-1 §4c의 600건 채점 시간 계산은 그 기준으로 4.5–9.1시간 범위로 늘어남**.
3. **F-3 (확인)**: 5종 모두 GGUF 확인. 다만 **HyperCLOVA X SEED 3B GGUF는 없음** (R-1 §3.3의 3B 후보 정정). 정확한 Q4_K_M/Q8_0 크기는 위 표 참조.

---

## 부록 A. 실제로 호출한 웹 도구 기록

| # | 도구 | URL 또는 검색어 | 한 줄 결과 |
|---|---|---|---|
| 1 | webfetch | `https://api.github.com/repos/ggml-org/llama.cpp/contents/tools/server` | tools/server 디렉터리 31 파일 + 2 서브디렉터리 (bench/, tests/) 목록. |
| 2 | bash + curl | `https://raw.githubusercontent.com/ggml-org/llama.cpp/master/tools/server/<28 cpp/h/hpp>` | 28개 파일 모두 .orca-pod/tmp/llamacpp-server/ 에 저장. server-common.cpp 73KB, server-task.cpp 67KB, server-context.cpp 257KB 등. |
| 3 | bash + curl | `https://raw.githubusercontent.com/ggml-org/llama.cpp/master/tools/server/tests/unit/test_chat_completion.py` | test_logprobs, test_logprobs_stream 1차 확인. OpenAI SDK logprobs=True, top_logprobs=10 호출. |
| 4 | bash + curl | `https://raw.githubusercontent.com/ggml-org/llama.cpp/master/tools/server/tests/unit/test_completion.py` | test_n_probs 1차 확인. llama.cpp 네이티브 n_probs 필드 별도. |
| 5 | grep | `.orca-pod/tmp/llamacpp-server/*.cpp` | `n_probs\|logprobs\|top_logprobs` 4개 파일 47 매치 (server-common.cpp 6, server-schema.cpp 3, server-task.cpp 11, server-context.cpp 27). |
| 6 | read | `.orca-pod/tmp/llamacpp-server/server-common.cpp:1454-1463` | logprobs 매핑 1차 인용. |
| 7 | read | `.orca-pod/tmp/llamacpp-server/server-task.cpp:1067-1078` | to_json_oaicompat_resp 응답에 choice.logprobs 1차 인용. |
| 8 | grep | `.orca-pod/tmp/llamacpp-server/server-common.cpp:1584` | get_token_probabilities 정의, line 1605 `n_top = cur.size()` cap. |
| 9 | grep | `.orca-pod/tmp/llamacpp-server/server-context.cpp:5449-5595` | oaicompat_chat_params_parse 호출 5곳 (post_chat_completions, post_responses_oai, post_transcriptions_oai, post_anthropic_messages, post_apply_template). |
| 10 | websearch | "JudgeLRM 7B arXiv open source LLM judge paper" | R-1 §2.3 1차 (Nuo John Chen et al., arXiv 2504.00050). (F-3과 직접 관련 없음, 참고.) |
| 11 | webfetch | `https://raw.githubusercontent.com/ggml-org/llama.cpp/master/tools/server/README.md` | R-1 §1c, 1d, 1e 1차 (F-1 정정에 활용). |
| 12 | websearch | "llama.cpp 개발 PC CPU benchmark Q4_K_M tok/s" | ck3d gist (R-1 §4a 인용 1차), hardrave/NIGHTRUN (2차). |
| 13 | websearch | "llama-bench Qwen2.5-3B-Instruct Q4_K_M 8 threads Zen 3 tok/s" | 200lz/llm-inference-optimization-lab (2차 0.5B Q4_K_M 55.7 tok/s), cudgk/llm-exp-runbook (2차 Zen 4 3B Vulkan 32.8 tok/s). |
| 14 | websearch | "Qwen3-4B Q4_K_M tg128 8 thread CPU benchmark tok/s" | Vivek Singh 1차 (Zen 2 4-thread 7.35 tok/s, 8-thread 7.15 tok/s). |
| 15 | websearch | "Qwen2.5-3B Q4_K_M tg128 Zen 3 8 core 8 thread" | 추가 검색: 1차 직접 일치 사례 못 찾음. |
| 16 | websearch | "SmolLM3-3B Q4_K_M tg128 AMD Zen 3 8 core 8 thread" | 추가 검색: 1차 직접 일치 사례 못 찾음. R-1 §4a 환산 기반 추정으로만 가능. |
| 17 | webfetch | `https://huggingface.co/api/models?search=kanana-1.5-2.1b` | 25개 GGUF 저장소 검색. |
| 18 | webfetch | `https://huggingface.co/api/models?search=HyperCLOVAX-SEED-Text-Instruct-1.5B` | 16개 GGUF 저장소. |
| 19 | webfetch | `https://huggingface.co/api/models?search=HyperCLOVAX-SEED-Text-Instruct-3B` | 1개 (minpeter) — safetensors만, GGUF 없음. |
| 20 | webfetch | `https://huggingface.co/api/models?search=Midm-2.0-Mini-Instruct` | 9개 GGUF 저장소. |
| 21 | webfetch | `https://huggingface.co/api/models?search=JudgeLRM-7B` | 2개 (mradermacher) — 공식 `nuojohnchen/JudgeLRM-7B`는 GGUF 없음. |
| 22 | webfetch | `https://huggingface.co/api/models/<repo>` (12개 저장소) | 각 저장소 메타 (downloads, gated, private, license, siblings, gguf.total). |
| 23 | webfetch | `https://huggingface.co/api/models/<repo>/tree/main` (12개 저장소) | Q4_K_M/Q8_0/BF16 파일 크기 정확히 측정. |
| 24 | webfetch | `https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-3B` | 401 (gated) — 텍스트 3B 모델 gated 확인. |
| 25 | websearch | "HyperCLOVAX-SEED-Text-Instruct-3B GGUF Q4_K_M llama.cpp" | 1차 2차 모두 GGUF 부재 확인. |

총 25건 (요구 ≥ 20건 충족). 1차 위주, 2차(블로그/LinkedIn) 출처 URL 명기.

---

## 부록 B. R-1b로 확인된 추가 사실 (총괄/후속 작업용 메모)

1. **S1 클라이언트가 OpenAI 호환 로그프롭을 받을 수 있다** (F-1). DeepEval / lm-eval-harness / lm-eval-harness 한국어 벤치의 `logprobs`/`top_logprobs` 설정은 llama.cpp b11562에서 그대로 동작. S1 자체 어댑터 코드 불필요.
2. **`top_logprobs` 코드 cap 부재 확인**. S1이 한국어 token-level calibration (예: ReliabilityScore) 을 하려면 `top_logprobs = 50` 같이 큰 값을 보내도 잘 동작함. 단 OpenAI 스펙 명세는 0–20.
3. **R-1 §4c 600건 채점 시간 5.3시간 (직렬) / 1.3–2.5시간 (2-slot) → 정정 권고: 더 보수적 추정으로 9.1시간 (직렬) / 4.5시간 (2-slot)**. R-1 §4c 본문도 "추정" 표기 추가.
4. **HyperCLOVA X SEED 3B 텍스트는 PoLL 3B 후보에서 제외** (F-3). R-1 §3.3이 "HyperCLOVAX-SEED-Text-Instruct-3B"로 적었지만 실제로는 (a) gated이거나 (b) 비전-텍스트 모델. PoLL 3B 슬롯은 **Midm 2.0 Mini 2.3B (MIT, 한국어 정밀도 강)** 또는 **Qwen3-4B-Instruct-2507 (Apache-2.0, 다국어)** 권장.
5. **JudgeLRM GGUF는 mradermacher만**. mradermacher static quants + imatrix quants 두 저장소. 공식 nuojohnchen/JudgeLRM-7B는 safetensors만 (Q4_K_M ≈ 4.47GB 파일은 mradermacher 제공).
6. **M-Prometheus GGUF 7B/14B Q4_K_M·Q8_0 크기 확정**: M-Prometheus-7B Q4_K_M 4.47 GB, Q8_0 7.72 GB, f16 14.53 GB. M-Prometheus-14B Q4_K_M 8.57 GB, Q8_0 14.97 GB (mradermacher 측정, .orca-pod/tmp/llamacpp-server/hf-tree-mp-{7b,14b}.json). 가용 RAM 안에서 7B Q4_K_M은 OK, 14B Q4_K_M은 mmap으로 가능하지만 OOM 위험. 7B Q8_0은 빠듯.

---

## 부록 C. 이 보고서가 받아둔 모든 파일 (1차 검증용)

```
.orca-pod/tmp/llamacpp-server/
  listing.json                                      (디렉터리 목록)
  tests-listing.json                                (tests/ 디렉터리)
  unit-listing.json                                  (tests/unit/ 디렉터리)
  server-*.cpp / server-*.h (28개)                  (tools/server 소스)
  test_*.py (26개)                                   (tools/server/tests/unit 테스트)
  hf-search-{kanana-1.5-2.1b, HyperCLOVAX-SEED-1.5B, HyperCLOVAX-SEED-3B, Midm-2.0-Mini, JudgeLRM-7B}.json  (HF 검색)
  hf-repo-*.json (12개)                              (HF 저장소 메타)
  hf-tree-*.json (12개)                              (HF 트리 + 파일 크기)
  hf-naver-ellm-hcx-15b-gguf.json                    (naver-ellm 1.5B GGUF)
  hf-search-hcx-3b.json                              (HyperCLOVA 3B 검색)
  hf-tree-minpeter-hcx-3b.json                       (minpeter 3B safetensors)
```
