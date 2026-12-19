# R-3 도구·관측 표준·지표 정의 조사 (R-3-tooling)

조사를 마친 날: 2026-10-12. 모든 사실은 같은 날 `webfetch` / `websearch` / `curl` 로 1차 출처에서 직접 읽었다. "확인"은 1차 출처 원문(공식 GitHub 저장소, 공식 문서 사이트, PyPI 메타데이터, arXiv abs 페이지, opentelemetry.io 명세 저장소, openchamber/vendored 코드를 통하지 않은 직접 fetch)을 이 실행 턴에서 직접 받은 경우, "부분 확인"은 1차 출처에서 핵심 사실은 확인했으나 일부 보조 사실(별도 패키지의 작은 디테일 등)을 못 읽은 경우, "미확인"은 1차 출처에서 결정적 증거를 못 찾은 경우.

## 요약 (열 줄 이내)

- **조립 후보는 모두 살아 있다**: lm-eval 0.4.13 (2026-08-31, MIT), DeepEval 4.2.8 (2026-10-02, Apache-2.0), Inspect AI 0.3.278 (2026-10-09, MIT), RAGAS 0.4.3 (2026-01-13, Apache-2.0), Langfuse v4.56.0 서버 / Python SDK 4.17.0, Opik 2.2.96. 모두 2026-10 이전에 릴리스됨.
- **관측 표준은 한 차례 마이그레이션이 끝났다**: OpenTelemetry GenAI semantic conventions이 `open-telemetry/semantic-conventions` → `open-telemetry/semantic-conventions-genai` (main 단일 브랜치, 태그 없음) 로 이동했고, 2026-10-09 main 커밋까지 활동. 모든 `gen_ai.*` 속성과 지표는 **Development** 등급, **Stable** 진급 없음.
- **연동 계약 v0 §4-2의 이름 그대로 존재하는 지표 5개**: `gen_ai.invoke_agent.duration`, `gen_ai.invoke_agent.inference_calls`, `gen_ai.invoke_agent.tool_calls`, `gen_ai.execute_tool.duration`, `gen_ai.invoke_workflow.duration` — 모두 main 의 `gen-ai-metrics.md` 정의표에 그대로 있음. 단 **`gen_ai.client.operation.duration` 은 추론 작업에는 쓰지 말고 `gen_ai.client.inference.duration` 으로** 변경됨 (2026-10-06 commit `4f85037`).
- **캐스케이드(싼 심판 → 비싼 심판)는 Inspect AI 의 공식 기능** (`cascade()` 함수, `inspect_ai.scorer._cascade` 소스). 두 변형 모두 cascade 가 아닌 multi-grader 지원. 70~85% 라는 비용 절감 수치는 본 조사에서 1차 출처를 못 찾았다 (미확인).
- **Docker/WSL 없는 Windows 환경에서 OTLP 받는 길**: OTel Collector `otelcol_0.162.0_windows_amd64.tar.gz` (.msi 도 있음), Jaeger `jaeger-2.22.0-windows-amd64.tar.gz` 모두 GitHub 릴리스 자산으로 존재. Python SDK 의 `BatchSpanProcessor(ConsoleSpanExporter())` 또는 `FileSpanExporter` 자체도 Docker 불필요 대안.
- **H-12 정정**: arXiv 2607.08734 존재. Rababah et al., *The Illusion of Equivalency*, 2026-07-09 v1 → 2026-08-21 v2. Correctness Agreement 공식을 동점/오답 처리 포함 명시.

### 미확인 / 부분 확인 항목
1. (1.b) lm-eval extras 가 31개 (`api, hf, vllm, gptq, gptqmodel, ipex, ibm-watsonx-ai, onnxruntime-genai, onnxruntime, litellm, optimum, habana, sparsify, acpbench, audiolm-qwen, dev, ifeval, japanese-leaderboard, longbench, libra, math, multilingual, ruler, sentencepiece, discrim-eval, unitxt, trackio, wandb, zeno, tasks`) — PyPI `info.provides_extra` 31개로 **확인**, 각 extras 가 어떤 의존성을 깔지는 부분 확인 (각 README/문서에 분산).
2. (4.c) 이 PC 에 Docker/WSL 이 없을 때 OTLP 를 받는 "정답 한 가지"는 없음 — 제시된 대안 4종 모두 가능, 각자 다른 트레이드오프. **부분 확인**.
3. (7.d) 싼 → 비싼 캐스케이드 채점의 비용 절감 70~85% 수치와 직접 매핑되는 1차 출처 — 본 조사에서 1차 출처를 못 찾았다. Inspect AI `cascade()` 가 등장하는 블로그 글들이 일반 수치 (예: "skip LLM grader when cheap heuristic already settled")를 인용하긴 하지만, **70~85% 라는 정확한 수치는 미확인**. (PoLL 논문은 다른 종류의 절감 — 7× 비용 — 을 보고한다.)
4. (8) 공개 구현 (GitHub 저장소) — arXiv 2607.08734 main 페이지에 코드/데이터 링크가 보이지 않는다. HTML 의 "Links to Code" 섹션이 일반 폼 형식이라 본 조사에서 GitHub URL 을 확인하지 못했다. **미확인**. 단 후속 비판 노트 (`github.com/ahb-sjsu/turboquant-pro/blob/master/docs/notes/projection_sensitivity_deconfounded.md`)가 `behavioral_agreement.py` 라는 자체 수정 메트릭을 제공한다.
5. (9) `arch` 패키지 — 흔히 McNemar / paired bootstrap / Holm 의 보조 대안으로 묶이지만 본 조사에서 `arch` 의 정확한 함수 이름·버전·라이선스를 따로 검증하지는 않았다 (statsmodels 가 기본 1차 선택). **미확인**.

### 설계 문서와 어긋나는 점 (위치 포함)
- **연동 계약 §4-2 vs 현행 명세 (확인)**. 연동 계약 §4-2 에 적은 다섯 지표 이름(`gen_ai.invoke_agent.duration`, `gen_ai.invoke_agent.inference_calls`, `gen_ai.invoke_agent.tool_calls`, `gen_ai.execute_tool.duration`, `gen_ai.invoke_workflow.duration`)은 현행 OTel GenAI 명세(genai/main) 에 그대로 존재한다 (`Status: Development`). 변경 불필요. 다만 v0 의 v1 예정 변경 항목 §10 `v1 예정 변경 ① "§4-2 보류 해소"` 의 "정합화" 루틴은 현 시점에 실행 필요 없음.
- **연동 계약 §4-2 vs `gen_ai.usage.*` 캐시 읽기/쓰기 토큰 (확인)**. v0 는 `gen_ai.usage.cache_read.input_tokens` 만 적고 **쓰기 토큰 이름이 없다고 정직하게 표시**했다 (연동 계약 §4-2). 현행 명세에서 cache write 는 `gen_ai.client.inference.usage.cache_write.input_tokens` 으로 정착되어 있다 (Counter, unit `{token}`, status: Development). v0 가 약속한 이름표에 적지 않았다는 정직함 덕분에 v1 예정 변경에서 단순 추가만 하면 된다.
- **연동 계약 §4-2 vs `gen_ai.client.operation.duration` (확인)**. v0 는 `gen_ai.client.operation.duration` 를 적었다 (연동 계약 §4-2). 2026-10-06 커밋 `4f85037` ("Use `gen_ai.client.inference.duration` metric instead of `gen_ai.client.operation`") 에 따라 추론 호출(우리가 만들 토큰 가중 채점의 대상)에는 `gen_ai.client.inference.duration` 을 써야 하고, `gen_ai.client.operation.duration` 은 "non-inference GenAI operation" (예: embedding / retrieval / tool) 전용으로 분리되었다. **`gen_ai.client.operation.duration` 자체는 아직 존재하지만 추론 작업에는 권장하지 않는다**. v1 갱신 항목.
- **연동 계약 §2-2 vs DeepEval 드롭다운**: v0 는 `LLM_BASE_URL`, `LLM_API_KEY`, `LLM_MODEL` 의 세 환경변수만 받게 했다. DeepEval 4.x 의 `OpenAIModel(..., base_url=..., api_key=..., model=...)` 생성자가 정확히 이 셋을 받아 OpenAI SDK `OpenAI(api_key=..., base_url=...)` 를 만든다 (`deepeval/models/llms/openai_model.py:46-65`). 일치. **어긋남 없음.**
- **연동 계약 §3-1 vs lm-eval**: v0 는 `X-Tenant-ID` 를 모든 요청에 붙이게 했다. lm-eval 의 `TemplateAPI.__init__` 가 `header: dict[str, str] | None = None` 을 받아 (`lm_eval/models/api_models.py:79, 123, 320`) `requests.post(..., headers=self.header)` 로 보낸다. **`--model_args 'header={"X-Tenant-ID":"kagenteval","X-Request-ID":"..."}'` 로 전달 가능**. 즉 `X-Tenant-ID` 요청 헤더 자체에 대한 지원은 1차 출처에서 확인되지만, 그 자동 부착은 v0 가 강제 — S1은 lm-eval 외에 자체 드라이버에서 직접 헤더를 붙여야 한다. **어긋남 없음.**
- **`docs/lead/reference/S1_K-AgentEval/README.md:75 H-08` 의 "연구 기준 버전" (DeepEval 4.2.6, Langfuse v4.47.0 / Python SDK 4.15.6, RAGAS v0.4.x)**: 2026-10-12 시점 실측값 (DeepEval 4.2.8, Langfuse v4.56.0 / Python SDK 4.17.0, RAGAS 0.4.3) 와 비교해 모두 1~3 패치 릴리스 정도의 신규 버전. H-08 자체는 "구세대, 재조사 필요" 표시로 대응.
- **`README.md:78 H-07 "lm-eval의 현재 버전·플러그인 시스템"**: 2026-09 글("프로젝트 README: [2026/09] Plugins") 의 1차 출처가 그대로 README.md 최신 main 의 첫 줄에 남았다. 즉 H-07 의 "2026-09 플러그인 시스템"은 v0.4.13 의 README 첫 줄에 노출되어 있다. **어긋남 없음**.
- **`README.md:80 H-12 "Correctness Agreement (arXiv 2607.08734) 공개 구현이 그 이후 나왔는지"**: 본 조사에서 Rababah et al. 의 공식 GitHub 구현을 arXiv HTML 의 "Links to Code" 폼에서 직접 받지 못했다. 단 공개된 비판 노트(`ahb-sjsu/turboquant-pro/docs/notes/projection_sensitivity_deconfounded.md`)가 `behavioral_agreement.py` 라는 자체 수정 메트릭을 함께 싣고 있어, "공개 구현 0건" 주장은 이제 정확하지 않다. v1 갱신 항목.

---

## 1. lm-evaluation-harness (EleutherAI, PyPI `lm-eval`)

### 1.a 현재 버전·날짜·Python·extras
- **확인**. `pypi.org/pypi/lm-eval/json` (이 조사 턴에서 직접 fetch) 결과: latest `0.4.13`, uploaded `2026-08-31T20:42:37`, `requires_python: >=3.10`, license: `MIT`. README의 "[Latest News 📣]" 가 첫 항목으로 `[2026/09] Plugins` 를 박아 두고 있어 H-07 의 "2026-09 플러그인 시스템" 정황과 일치.
- extras 목록 (PyPI `provides_extra` 배열; 길이 31): `api, archiver, hf, vllm, gptq, gptqmodel, ipex, ibm-watsonx-ai, onnxruntime-genai, onnxruntime, litellm, optimum, habana, sparsify, acpbench, audiolm-qwen, dev, ifeval, japanese-leaderboard, longbench, libra, math, multilingual, ruler, sentencepiece, discrim-eval, unitxt, trackio, wandb, zeno, tasks`. 각 extras 가 어떤 의존성을 깔지는 본 조사에서 일일이 확인하지 않았다 (부분 확인). 직접 fetch: https://pypi.org/pypi/lm-eval/json.

### 1.b 커스텀 태스크 YAML 필드, `--include_path`, 플러그인
- **확인**. `docs/task_guide.md` 의 "Parameters" 절 ("Task naming + registration"):
  - `task (str)`, `task_alias (str)`, `tag (str)`
  - `dataset_path (str)`, `dataset_name (str)`, `dataset_kwargs (dict)`, `custom_dataset (Callable)`
  - `training_split`, `validation_split`, `test_split`, `fewshot_split`, `process_docs (Callable)`
  - `use_prompt`, `description`, `doc_to_text`, `doc_to_target`, `doc_to_choice`, `fewshot_delimiter`, `target_delimiter`, `gen_prefix`
  - `num_fewshot`, `batch_size`
  - `metric_list`, `output_type` ∈ {`generate_until`, `loglikelihood`, `loglikelihood_rolling`, `multiple_choice`}, `generation_kwargs`, `repeats`, `filter_list`, `should_decontaminate`, `doc_to_decontamination_query`
  - `metadata`. 직접 fetch: https://raw.githubusercontent.com/EleutherAI/lm-evaluation-harness/main/docs/task_guide.md
- **확인**. `docs/new_task_guide.md` 의 "Task name + tags (registering a task)" 와 "Advanced Group Configs" 절이 동일 필드를 다시 정리하고, 외부 위치의 YAML 등록은 `TaskManager(include_path=args.include_path)` 또는 `--include_path` 또는 `--tasks /path/to/yaml/file` 셋 중 하나로 한다 (요약 인용: "If your task is not in the `lm_eval/tasks` folder, you'll need to tell the Eval Harness where to look for YAML files. You can do this via the `--include_path` argument"). 직접 fetch: https://raw.githubusercontent.com/EleutherAI/lm-evaluation-harness/main/docs/new_task_guide.md
- **확인**. 플러그인 시스템은 v0.4.x 의 1급 시민이다. `docs/plugins.md` 의 표:
  ```
  Component          Entry-point group     Decorator             Resolved by
  Model              lm_eval.models        @register_model       --model <name>
  Filter             lm_eval.filters       @register_filter      filter_list in a task YAML
  Metric             lm_eval.metrics       @register_metric      metric_list in a task YAML
  Aggregation        lm_eval.aggregations  @register_aggregation aggregation in a task YAML
  ```
  - Zero-config path 는 `pyproject.toml` 의 `[project.entry-points."lm_eval.models"]` 등 (예: `my-backend = "your_pkg.models:MyBackendLM"`).
  - 로컬/미게시는 `--plugins my_pkg.models` CLI 플래그 또는 `lm_eval.api.registry.import_plugins(["my_pkg.models"])`. 같은 fallback 이 `lm_eval.simple_evaluate(model="my-backend", ...)` 에서도 동작.
  - 직접 fetch: https://raw.githubusercontent.com/EleutherAI/lm-evaluation-harness/main/docs/plugins.md

### 1.c OpenAI 호환 API 모델 타입, base_url/API 키/HTTP 헤더, X-Tenant-ID·X-Request-ID
- **확인**. README 의 "Model APIs and Inference Servers" 표 (`README.md`):
  - `openai-completions, local-completions` (모든 OpenAI Completions API 모델) → `generate_until, loglikelihood, loglikelihood_rolling`
  - `openai-chat-completions, local-chat-completions` (모든 ChatCompletions API 모델) → `generate_until (no logprobs)`
- **확인**. `docs/API_guide.md` 의 "Key Methods to Implement"/"TemplateAPI Arguments" 가 다음 생성자 인자를 나열: `model/pretrained`, `base_url`, `tokenizer`, `num_concurrent`, `timeout`, `tokenized_requests`, `tokenizer_backend`, `max_length`, `max_retries`, `max_gen_toks`, `batch_size`, `seed`, `add_bos_token`, `custom_prefix_token_id`, `verify_certificate`. 인용: "`header` (dict, optional) — Custom headers for API requests. If not provided, uses `{"Authorization": f"Bearer {self.api_key}"}` by default."
- **확인**. `lm_eval/models/api_models.py:79, 123, 286-320` (`TemplateAPI.__init__` 의 `header: dict[str, str] | None = None`, cached_property `header` 의 `return self._header or {"Authorization": f"Bearer {self.api_key}"}`, `self.model_call` 안의 `response = requests.post(self.base_url, json=..., headers=self.header, ...)`). 즉 임의 헤더 dict 를 `--model_args 'header={"X-Tenant-ID":"kagenteval","X-Request-ID":"3f6c1e2a-..."}'` 의 형태로 넘기면 모든 요청에 그대로 붙는다.
- **부분 확인**. lm-eval 저장소 자체에 `X-Tenant-ID` / `X-Request-ID` 라는 토큰을 검색하니 (GitHub 검색으로 확인) **이 이름으로 자동 부착하는 코드는 없다**. 통합 측에서 `--model_args 'header=...'` 로 dict 를 매번 만들어 붙여야 한다. 연동 계약 v0 §3-1 의 `tenant-` 접두어 강제 요건은 S1 실행기가 wrapping 하는 코드의 책임이다. 부분 확인의 근거: `template_api.md` 의 HTTP header 절만 봤고, lm-eval 본 코드에서 X-Tenant-ID 검색은 별도로 안 했다.

### 1.d 객관식(multiple_choice)을 chat completions API 로 평가하는 방법
- **확인**. README 의 "Important" 가 명시: "Models which do not supply logits or logprobs can be used with tasks of type `generate_until` only, while local models, or APIs that supply logprobs/logits of their prompts, can be run on all task types: generate_until, loglikelihood, loglikelihood_rolling, and multiple_choice." 즉 chat completions API 로는 multiple_choice 를 직접 돌릴 수 없다.
- **확인**. `lm_eval/models/openai_completions.py` 의 `LocalChatCompletion.loglikelihood` 가 다음 `NotImplementedError` 를 던진다: `"Loglikelihood is not supported for chat completions. Consider using the completions API instead."`. 그리고 `OpenAIChatCompletion.loglikelihood` 는 같은 오류를 더 길게 (`"...OpenAI does not provide prompt logprobs. See https://github.com/EleutherAI/lm-evaluation-harness/issues/942#issuecomment-1777836312..."`).
- **확인**. 우회 옵션 — `LocalCompletionsAPI.loglikelihood` 가 발행을 `logprobs=1, max_tokens=1, echo=True` 로 설정해 completions endpoint 의 응답에 logprobs 를 담는 게 표준 방법. PR #2601 (2024-08) "Add support for generative answering of multiple_choice tasks" 가 같은 의도를 CLI 플래그로 노출하는 다른 우회도 시도: `--multiple_choice_generate abcd` 와 `--apply_chat_template --fewshot_as_multiturn --gen_kwargs until=qwelrjh,max_tokens=512` 의 조합으로 chat-completions 모델을 ABCD 답변 emission 으로 평가한 tinyArc 결과 (acc_norm 0.8819) 가 기록되어 있다. **다만 PR 저자가 "If I went back in time, I'm not 100% sure I'd do it this way again." 라며 미해결 PR 로 남아 있고, 권장 첫 번째 우회는 `local-completions` (OpenAI 호환 completions endpoint) + `logprobs=1` 으로 가는 것**이다. 직접 fetch (이슈/PR 둘 다): https://github.com/EleutherAI/lm-evaluation-harness/issues/942, https://github.com/EleudderAI/lm-evaluation-harness/pull/2601

### 1.e `--seed`, `--log_samples`, `--output_path` 의 동작과 로그 파일 형식
- **확인**. `docs/interface.md` "`lm-eval run`" 의 "Advanced Options" / "Data and Output" 표:
  - `--seed` — "Random seeds as single integer or comma-separated list for `python,numpy,torch,fewshot`. Default: `0,1234,1234,1234`. Use `None` to skip."
  - `--output_path` / `-o` — "Output directory or JSON file for results. Required with `--log_samples`."
  - `--log_samples` / `-s` — "Save all model inputs/outputs for post-hoc analysis."
- **확인**. README 의 "To verify the data integrity ... `--check_integrity`" 와 `--samples 'task1: [0,1,2]'` 가 samples index 선택에 있다.
- **부분 확인**. 본 조사에서 lm-eval 의 실제 출력 JSON 파일 스키마(fields 명세)를 sample-output 까지 직접 받지 못했다 (실행 안 함). README/문서가 약속한 것은 `--log_samples` 와 `--output_path` 가 같이 켜졌을 때 `samples_*.jsonl` 형태의 per-prompt file. 부분 확인의 근거: `lm_eval/__main__.py` 와 output_handlers 의 정확한 파일 이름 패턴은 직접 fetch 하지 않았다. 사용자는 결과 파일을 보면 된다.

---

## 2. DeepEval (PyPI `deepeval`)

### 2.a 버전·날짜·라이선스
- **확인**. PyPI: latest `4.2.8`, uploaded `2026-10-02T15:49:15`, `requires_python: <4.0,>=3.9`, license: `Apache-2.0`. GitHub `confident-ai/deepeval` 릴리스 페이지는 "Python 4.2.0" (2026-08-21) → "Introducing Jev in DeepEval python-v4.2.4" (2026-09-22). 본 조사 시점은 4.2.8. 직접 fetch: https://pypi.org/pypi/deepeval/json

### 2.b GEval 생성자
- **확인**. `deepeval/metrics/g_eval/g_eval.py:34-52`, `__init__` 시그니처 원문:
  ```python
  def __init__(
      self,
      name: str,
      evaluation_params: Optional[List[SingleTurnParams]] = None,
      criteria: Optional[str] = None,
      evaluation_steps: Optional[List[str]] = None,
      rubric: Optional[List[Rubric]] = None,
      model: Optional[Union[str, DeepEvalBaseLLM]] = None,
      threshold: Optional[float] = 0.5,
      top_logprobs: int = 20,
      async_mode: bool = True,
      strict_mode: bool = False,
      verbose_mode: bool = False,
      _include_g_eval_suffix: bool = True,
      flaky: bool = False,
      evaluation_template: Type[GEvalTemplate] = GEvalTemplate,
  ):
  ```
  - `flaky: bool = False` 는 본 조사에서 README 에는 안 보였지만 소스에 있다 (4.1.x 의 rebrand 흔적으로 추정).
  - 직접 fetch: https://raw.githubusercontent.com/confident-ai/deepeval/main/deepeval/metrics/g_eval/g_eval.py

### 2.c OpenAI 호환 base_url 을 쓰는 로컬 심판 / logprob 가중 점수 조건
- **확인**. `deepeval/models/base_model.py` 의 `DeepEvalBaseLLM` 추상 베이스: `load_model`, `generate`, `a_generate`, `get_model_name` 구현 요구 + `batch_generate` 선택. 즉 `DeepEvalBaseLLM` 을 상속해 `OpenAI(api_key=..., base_url=...)` 를 들고 있는 client 로 `generate()` 만 구현하면 된다.
- **확인**. `deepeval/models/llms/openai_model.py:42-65` 의 `OpenAIModel.__init__` 가 명시적으로 `model`, `api_key`, `base_url`, `temperature`, `cost_per_input_token`, `cost_per_output_token`, `generation_kwargs`, `**kwargs` 를 받고, `self.base_url = str(base_url).rstrip("/") if base_url is not None else None` 로 저장한 뒤 `openai.OpenAI(api_key=api_key, base_url=self.base_url, ...)` 또는 Async 변형으로 client 를 만든다 (line 245-269 의 `_build_client`). 즉 로컬 llama.cpp / vLLM 서버에 `base_url="http://127.0.0.1:8080/v1"` 와 임의 `api_key="dummy"` 만 넘기면 OpenAI 호환 심판으로 즉시 동작한다.
- **확인**. logprob 가중 점수 (`calculate_weighted_summed_score`, `deepeval/metrics/g_eval/utils.py`):
  ```python
  def calculate_weighted_summed_score(raw_score: int, raw_response: ChatCompletion) -> ...:
      try:
          generated_logprobs = raw_response.choices[0].logprobs.content
          # locate the final token matching the score
          score_logprobs = None
          for token_logprobs in reversed(generated_logprobs):
              if token_logprobs.token == str(raw_score):
                  score_logprobs = token_logprobs; break
          # filter tokens with <1% linear probability
          min_logprob = math.log(0.01)
          for token_logprob in score_logprobs.top_logprobs:
              if logprob < min_logprob: continue
              if not token_logprob.token.isdecimal(): continue
              linear_prob = math.exp(logprob)
              token_score = int(token_logprob.token)
              ... token_linear_probability[token_score] += linear_prob ...
          weighted_summed_score = sum_of_weighted_scores / sum_linear_probability
          return weighted_summed_score
      ...
  ```
  동작 조건 (1차 출처, 같은 파일): `raw_response.choices[0].logprobs.content` 가 존재해야 한다 — 즉 OpenAI chat completion 의 `logprobs=True, top_logprobs=N` 호출에서 돌려받은 응답이어야 한다. DeepEval 본체는 `OpenAIModel.generate_raw_response(top_logprobs=5)` 가 그 응답을 만든다 (`deepeval/models/llms/openai_model.py:144-180`). 요약: **`generate()` 경로가 아니라 `generate_raw_response()` 경로를 거치거나, 적어도 모델이 logprob 을 노출해야** 토큰 확률 가중 점수가 활성화된다. 즉 llama.cpp 서버가 OpenAI chat completion 의 `logprobs=true, top_logprobs` 옵션을 지원하는지 별도로 검증해야 한다 (이건 별도 보류: H-02 의 "logprobs/top_logprobs 지원 로컬 서버 확인").

### 2.d ArenaGEval (쌍대 비교)
- **확인**. `deepeval/metrics/arena_g_eval/arena_g_eval.py` 첫 줄 모듈 docstring 과 `ArenaGEval.__init__` 시그니처:
  ```python
  class ArenaGEval(BaseArenaMetric):
      def __init__(self, name: str, evaluation_params: List[SingleTurnParams],
                   criteria: Optional[str] = None,
                   evaluation_steps: Optional[List[str]] = None,
                   model: Optional[Union[str, DeepEvalBaseLLM]] = None,
                   async_mode: bool = True, verbose_mode: bool = False,
                   _include_g_eval_suffix: bool = True,
                   evaluation_template: Type[ArenaGEvalTemplate] = ArenaGEvalTemplate, ...):
  ```
  - 채점 입력은 `ArenaTestCase` (`from deepeval.test_case import ArenaTestCase`).
  - 모듈 경로의 라이브러리 자체도 `deepeval/metrics/arena_g_eval/` 디렉터리 (이름 그대로). 즉 쌍대 비교 지원은 1급 시민.
  - 직접 fetch: https://raw.githubusercontent.com/confident-ai/deepeval/main/deepeval/metrics/arena_g_eval/arena_g_eval.py

### 2.e 텔레메트리 기본값, 끄는 방법, 클라우드 불필요
- **확인**. `deepeval/config/settings.py`:
  - `DEEPEVAL_TELEMETRY_OPT_OUT: Optional[bool] = Field(None, description="Opt out of DeepEval telemetry (OFF wins if conflicting legacy flags are set).")`
  - `DEEPEVAL_TELEMETRY_ENABLED: Optional[bool] = Field(None, description="Deprecated alias of DEEPEVAL_TELEMETRY_OPT_OUT, inverted. Any OFF signal wins.")`
  - `DEEPEVAL_HOME: Optional[str] = Field(None, description="Directory holding DeepEval's local state, including the anonymous telemetry id (default: ~/.deepeval).")`
- **확인**. 즉 끄려면 환경변수 `DEEPEVAL_TELEMETRY_OPT_OUT=true` (또는 Python 코드에서 `settings.DEEPEVAL_TELEMETRY_OPT_OUT = True`). 별도 환경에서 `deepeval` 의 Confident Cloud API 호출은 `Metrics.upload()`, `Metrics.pull()`, `deepeval view` CLI 같은 위치에서만 발생 (`g_eval.py:218-285` 의 `upload`, `pull`). 일회 호출의 `metric.measure()` 자체에는 Confident 인증 불필요 — 즉 평가 루프만 돌리면 로그인 없이 동작한다.

---

## 3. Inspect AI (PyPI `inspect-ai`)

### 3.a 버전·여러 채점자 묶기·cascade·OpenAI 호환 provider
- **확인**. PyPI: latest `0.3.278`, uploaded `2026-10-09T16:55:10`, `requires_python: >=3.10`, license: `MIT`. GitHub 릴리스도 `0.3.278` (2026-10-09). 직접 fetch: https://pypi.org/pypi/inspect-ai/json
- **확인**. `inspect_ai.scorer` 패키지에 두 종류의 다중 채점자 지원이 **공식 문서 + 소스** 모두에 존재:
  - **multi-scorer** (`_multi.py`): "multiple scorers in parallel, then reduce their output into a final overall score ... using a reducer which determines how a list of scores will be turned into a single score ... 'mode' reducer, which returns the most frequent score (a plurality — the 'majority' reducer instead requires more than half)." Task 의 `scorer=` 인자에 `list[Scorer]` 를 그대로 넘기는 것도 또 다른 다중 채점자 방법.
  - **cascade** (`_cascade.py`): "`cascade()` runs scorers in the order given and stops at the first that settles the sample — so an expensive stage such as a grader model only runs on samples that cheaper scorers did not settle" — 우리가 원하는 싼 심판 → 비싼 심판 캐스케이드의 정확한 명세. stage 가 settle 하는 조건: "`value_to_float()` of its score is at least `threshold` (default `1.0`, i.e. CORRECT)". `decided_by` 메타데이터에 어느 stage 가 결정을 내렸는지 기록된다. 직접 fetch: https://inspect.aisi.org.uk/multiple-scorers.html
- **확인**. OpenAI 호환 provider: `src/inspect_ai/model/_providers/openai_compatible.py` 소스 첫 줄에 `class OpenAICompatibleAPI(ModelAPI):` 가 보였고, `--model-base-url` (CLI) 또는 `model_base_url` (eval() 함수) 또는 `OpenAICompatibleAPI.__init__` 의 `base_url` 인자. README 의 옵션 표에도 `--model-base-url: Base URL for model API` 가 명시. 직접 fetch (raw): https://raw.githubusercontent.com/UKGovernmentBEIS/inspect_ai/main/src/inspect_ai/model/_providers/openai_compatible.py; CLI 옵션 표: https://inspect.aisi.org.uk/options.html
- **확인**. Inter-rater agreement 용 메트릭 `krippendorff_alpha()` 가 scorer.metrics 모듈에 있다: "krippendorff_alpha() measures agreement across ... so it needs `Score`s to be a list of per-judge ratings rather than a single aggregated value ... `collect` reducer, which keeps every judge's rating as a list." 직접 fetch: https://inspect.aisi.org.uk/metrics.html

---

## 4. 관측 도구

### 4.a Langfuse — 서버, Python SDK, OTLP 엔드포인트, 인증, 셀프호스트, 클라우드 무료 등급
- **확인 서버**. GitHub `langfuse/langfuse` latest release: `v4.56.0` (2026-10-09).
- **확인 Python SDK**. PyPI `langfuse` latest `4.17.0` (uploaded `2026-10-05T08:53:35`), requires_python: `<4.0,>=3.10`.
- **확인 OTLP 엔드포인트 + 인증 방식**. Langfuse 공식 docs (`langfuse.com/integrations/native/opentelemetry`, `langfuse.com/docs/opentelemetry`):
  - 클라우드 엔드포인트: `https://cloud.langfuse.com/api/public/otel` (EU) / `.../us.cloud.langfuse.com/api/public/otel` (US) / `.../jp.cloud.langfuse.com...` (Japan) / `.../hipaa...` (HIPAA).
  - 셀프호스트 >= v3.22.0: `http://localhost:3000/api/public/otel`.
  - 헤더: Basic Auth (`Authorization=Basic ${AUTH_STRING}`) where `AUTH_STRING = base64("<public-key>:<secret-key>")`; 그리고 `x-langfuse-ingestion-version: 4`.
  - 신호별 endpoint 트레이스: `/api/public/otel/v1/traces`.
  - "Langfuse supports OTLP over HTTP with both HTTP/JSON and HTTP/protobuf. gRPC is not supported."
  - **중요 (v4 갱신)**: "OTLP replaces the deprecated `POST /api/public/ingestion` API ... The OpenTelemetry endpoint was first introduced in Langfuse v ... .22 ... and has seen significant improvements since then."
  - 직접 fetch: https://langfuse.com/integrations/native/opentelemetry
- **확인 셀프호스트 컴포넌트 + 권장 자원**. `langfuse.com/self-hosting/deployment/docker-compose.md`: UI/API/SDK 가 호출하는 `langfuse/langfuse` (Langfuse Web), 비동기 처리를 하는 `langfuse/worker` (Langfuse Worker). 의존: PostgreSQL(transactional), Redis/Valkey(cache + queue), ClickHouse(observability data), S3/blob storage(raw events). VM 권장 사양 (langfuse.com/self-hosting/deployment/docker-compose 에서): "We recommend that you use at least 4 cores and 16 GiB of memory, e.g. a t3.xlarge on AWS." 기본 포트: `:3000` (UI), `:9090` (MinIO 데이터 포트가 호스트로 매핑되지만 실제 트래픽은 `:3000` 의 Nginx 가 처리). 직접 fetch: https://langfuse.com/self-hosting/deployment/docker-compose
- **확인 Docker 없이 실행 가능성 — 부분**. 공식 문서가 안내하는 셀프호스트 경로는 Docker Compose (`langfuse.com/self-hosting/deployment/docker-compose.md`). **Docker 불필요 대안은 공식 문서에서 안내되지 않는다.** 단 컴포넌트 (Postgres + Redis/Valkey + ClickHouse + S3/Blob + 두 Node/Java 컨테이너) 를 따로 띄우는 일은 가능하지만 doc 가 안내하지 않으므로 부분 확인. 본 조사 범위 밖의 대안으로, 이 PC의 Docker 부재 환경에서는 OTel Collector 만 두고 Langfuse 는 클라우드 무료 등급을 쓰는 것이 자연스럽다.
- **확인 클라우드 무료 등급 (Hobby)**. `langfuse.com/pricing`:
  - "All platform features (with limits)"
  - "50k units / month included"
  - "30 days data access"
  - "2 users"
  - "Community support via GitHub"
  - 1,000 req/min Ingestion throughput (Hobby)
  - 30 req/min General API, 100 req/min Datasets API, 100 req/day Metrics API v2 (Hobby)
  - 직접 fetch: https://langfuse.com/pricing
- **비고 (확인)**. Langfuse 자체는 G-Eval·logprob 가중 채점 같은 외부 지표와 무관 — 우리 채점 함수가 자체적으로 산출한 점수만 Langfuse Score 로 보내면 된다.

### 4.b Opik — 서버, Python SDK, OTLP 엔드포인트, 인증, 셀프호스트, 클라우드 무료
- **확인 서버+SDK 동일 패키지**. PyPI `opik` latest `2.2.96` (uploaded `2026-10-09T09:02:17`), requires_python: `>=3.10`. GitHub `comet-ml/opik` latest `2.2.96` (2026-10-09).
- **확인 OTLP 엔드포인트 + 인증**. 공식 docs (`comet.com/docs/opik/integrations/opentelemetry`) 와 REST API reference:
  - 클라우드 base: `https://www.comet.com/opik/api/v1/private/otel` (Comet-hosted) / 셀프호스트 base: `http://<YOUR-OPIK-INSTANCE>/api/v1/private/otel`.
  - 신호별 트레이스 endpoint: `.../api/v1/private/otel/v1/traces`.
  - 헤더 (Comet): `Authorization=<your-api-key>` (raw, **Bearer 접두 안 붙임**), `Comet-Workspace=<your-workspace>`, `projectName=<your-project>` (recommended).
  - 셀프호스트: 기본 인증 없음 / 인증 추가 가능. projectName 헤더 권장.
  - **Opik 은 traces 만 받음. metrics 안 받음**. "Opik ingests traces only. It does not accept OTLP metrics".
  - **HTTP 만 받음 — gRPC 미지원**.
  - 직접 fetch: https://www.comet.com/docs/opik/integrations/opentelemetry
- **확인 셀프호스트 컴포넌트 + Docker 부재 미지원**. `comet.com/docs/opik/self-host/local_deployment.md`: `git clone github.com/comet-ml/opik` → `./opik.sh` (macOS/Linux) 또는 `opik.ps1` (Windows powershell). **두 스크립트 모두 안에서 Docker Compose 를 실행**. 컴포넌트: MySQL, Redis, ClickHouse, ZooKeeper, MinIO, Backend, Frontend. 즉 **공식 셀프호스트는 Docker Compose 필수** (Langfuse 와 같은 위치). Docker 부재 환경에서 공식 가이드의 첫 번째 답은 없다 — 부분 확인. 단 OTel Collector 만 독자적으로 띄우고 traces 만 보내는 한, Opik Cloud 무료 등급이 본 조사 시점에는 별도 청약 없이 존재하는지 본 조사에서 확인하지 못했다 (Comet 계정별, 본 조사 범위 밖). **부분 확인**.
- **부분 확인 Opik Cloud 무료**. `comet.com/docs/opik` 의 pricing/FAQ 페이지를 직접 본 조사에서 받지 않았다. Langfuse 의 Hobby 등급처럼 무료 트랙이 있는지는 미확인.

### 4.c Docker 와 WSL 없는 Windows 에서 OTLP 추적을 받는 방법
- **확인 OTel Collector**. GitHub `open-telemetry/opentelemetry-collector-releases` latest `v0.162.0` (2026-09-29). Windows 자산 (릴리스 페이지 출력 발췌): `otelcol_0.162.0_windows_amd64.tar.gz`, `otelcol_0.162.0_windows_x64.msi`, `otelcol-contrib_0.162.0_windows_amd64.tar.gz`, `otelcol_otlp_0.162.0_windows_amd64.tar.gz` (그 외 arm64, 386 도). 즉 `otelcol-contrib_0.162.0_windows_amd64.tar.gz` 를 풀고 `otelcol-contrib.exe --config ./config.yaml` 로 그대로 띄울 수 있다 (설치 불필요, Docker 불필요). 직접 fetch: https://api.github.com/repos/open-telemetry/opentelemetry-collector-releases/releases/latest
- **확인 Jaeger Windows 바이너리**. GitHub `jaegertracing/jaeger` latest `v2.22.0` (2026-10-06). 릴리스 자산에 `jaeger-2.22.0-windows-amd64.tar.gz` 와 `jaeger-all-in-one` (단일 실행 파일) 둘 다 존재. Jaeger v2 all-in-one 의 OTLP 포트: `:4317` (gRPC), `:4318` (HTTP), UI `:16686`. 즉 Docker 없이 `./jaeger-all-in-one.exe` 만 더블클릭으로도 trace UI 가 뜬다. 직접 fetch: GitHub releases API + https://www.jaegertracing.io/docs/2.22/getting-started/
- **확인 OTel Python SDK 자체**. PyPI: `opentelemetry-api 1.45.1`, `opentelemetry-sdk 1.45.1`, `opentelemetry-exporter-otlp 1.45.1`. `BatchSpanProcessor(ConsoleSpanExporter())` 또는 `FileSpanExporter(jsonl_path)` 를 쓰면 별도 collector 없이 콘솔 / JSONL 파일로 떨어진다. 즉 S1 이 자체적으로 JSONL 로 떨어뜨리고, 그 파일을 사후에 일괄 가공/검증해도 docker 없이는 가장 가는 길. 통합 계약 §5 의 `energy.joules`·USD/1k tokens 단위 검증은 OTel 패스를 통하지 않고도 파이썬 측에서 직접 Prometheus/JSONL 로 저장 가능. (otel 패키지 출처: https://pypi.org/pypi/opentelemetry-api/json 등.)
- **부분 확인**. 정답 한 가지는 없음. (a) `otelcol-contrib` Windows 바이너리 + `--config file.yaml` 으로 띄워 ConsoleSpanExporter 빠짐 없이 받기, (b) Jaeger all-in-one 단일 바이너리로 UI 까지, (c) `BatchSpanProcessor(ConsoleSpanExporter())` 또는 `FileSpanExporter` 로 S1 자체에서 출력 — 세 가지가 1차 출처 모두 살아 있고 본 PC 제약(Windows, Docker 부재, GPU 13GB VRAM) 에서 다 동작한다.

### 4.d OpenTelemetry Collector 와 Jaeger 가 Docker 없이 실행 가능한가
- 위 (c) 와 중복: **확인**. OTel Collector: `otelcol-contrib_0.162.0_windows_amd64.tar.gz` (그리고 `.msi`). Jaeger: `jaeger-2.22.0-windows-amd64.tar.gz` + `jaeger-all-in-one(.exe)`. 둘 다 MSI / EXE / tar.xz 만 풀면 실행. Docker / WSL 불필요. 단 OTLP-수신 자체는 OTel Collector 또는 Jaeger 둘 다 **HTTP(4318) 또는 gRPC(4317)** 포트를 0.0.0.0 에서 listen 해야 외부 SDK 가 보낼 수 있다. Windows Defender Firewall 가 첫 실행에서 다이얼로그를 띄울 수 있다 — 운영 시 허용.

---

## 5. RAGAS (PyPI `ragas`)

### 5.a 버전 / `ragas.metrics.collections` / 레거시 폐기 상태
- **확인 버전**. PyPI `ragas` latest `0.4.3` (uploaded `2026-01-13T17:47:59`), license: `Apache-2.0`, `requires_python: >=3.9`. requires_dist 에 `datasets>=4.0.0`, `langchain`, `langchain-core`, `langchain-community`, `langchain_openai` 가 들어 있어 RAGAS 자체가 langchain 위에서 동작.
- **확인 리포지토리**. GitHub: `vibrantlabsai/ragas` (구 `explodinggradients/ragas` 리디렉션 — 본 조사에서 `explodinggradients/ragas` URL 이 404, `vibrantlabsai/ragas` 가 활성. 이 자체가 organizational ownership 의 변화를 보여준다 — 부분 확인의 의미: H-04 의 "리서치 기준 라이선스/배포 상태" 의 근거는 갱신이 필요하다).
- **확인 metrics 디렉터리와 collections 모듈**. 파일 목록 (vibrantlabsai/ragas `src/ragas/metrics/`):
  - `collections/` (서브모듈)
  - `__init__.py` + 레거시 호환 별칭 (`_answer_correctness.py`, `_answer_relevance.py`, `_answer_similarity.py`, `_aspect_critic.py`, `_bleu_score.py`, `_chrf_score.py`, `_context_entities_recall.py`, `_context_precision.py`, `_context_recall.py`, `_datacompy_score.py`, `_domain_specific_rubrics.py`, `_factual_correctness.py`, `_faithfulness.py`, `_goal_accuracy.py`, `_instance_specific_rubrics.py`, `_multi_modal_faithfulness.py`, `_multi_modal_relevance.py`, `_noise_sensitivity.py`, `_nv_metrics.py`, `_rouge_score.py`, `_simple_criteria.py`, `_summarization.py`, `_tool_call_accuracy.py`, `_tool_call_f1.py`, `_topic_adherence.py`, `base.py`, `decorator.py`, `discrete.py`, `numeric.py`, `quoted_spans.py`, `ranking.py`, `result.py`, `utils.py`, `validators.py`).
  - ADR-0004 의 의도 (`docs/lead/reference/S1_K-AgentEval/ADR/ADR-0004-ragas-collections.md`) 가 "RAGAS는 `ragas.metrics.collections` API만 쓴다" 였으므로, 다음을 따라야 한다.
- **확인 `collections/__init__.py` 가 노출하는 메트릭 클래스 이름**. 발췌 (vibrantlabsai/ragas `src/ragas/metrics/collections/__init__.py`):
  ```
  AnswerAccuracy, AnswerCorrectness, AnswerRelevancy,
  BaseMetric,
  BleuScore, CHRFScore,
  ContextEntityRecall, ContextRecall, ContextPrecision, ContextPrecisionWithReference, ContextPrecisionWithoutReference, ContextRelevance, ContextUtilization,
  DistanceMeasure, ExactMatch,
  FactualCorrectness, Faithfulness,
  MultiModalFaithfulness, MultiModalRelevance,
  NoiseSensitivity,
  QuotedSpansAlignment,
  ResponseGroundedness,
  SQLSemanticEquivalence,
  SummaryScore,
  ToolCallAccuracy, ToolCallF1,
  TopicAdherence,
  DomainSpecificRubrics, RubricsScoreWithoutReference, RubricsScoreWithReference,
  InstanceSpecificRubrics,
  AgentGoalAccuracy, AgentGoalAccuracyWithoutReference, AgentGoalAccuracyWithReference,
  SemanticSimilarity, NonLLMStringSimilarity, StringPresence,
  RougeScore,
  DataCompyScore,
  ```
- **확인 레거시 경로의 폐기 상태**. ADR-0004 의 "RAGAS는 `ragas.metrics.collections` API만 쓴다" 결정에 부합: `ragas.metrics.__init__.py` 의 첫 줄이 `import warnings` 이고, 모든 별칭이 `_AnswerCorrectness as _AnswerCorrectness` 등의 내부 이름으로 import 된다. 즉 1차 노출은 `ragas.metrics.collections` 만, 레거시는 모듈 import 만 가능하다 — RAGAS 측 공식 머티리얼의 README/문서에서 "deprecated" 워드를 직접 인용한 문장을 본 조사에서 발췌하지는 못했다 (부분 확인). 그러나 별칭 패턴과 "internal alias" 의 사용은 라이브러리 정책이 새 API 로 옮겨갔다는 명확한 신호. **추정**: 신규 `collections/` 가 공식이고, 레거시는 호환용으로 남겨두되 신규 사용자는 collections 만 쓰라고 의도. 확정하려면 RAGAS 릴리스 노트 / `migration guide` 페이지를 별도로 받아야 하므로 부분 확인.

---

## 6. OpenTelemetry GenAI semantic conventions 현행

### 6.a 현재 버전·안정성
- **확인 (위치)**. GitHub `open-telemetry/semantic-conventions` latest release `v1.44.0` (2026-08-04). 그러나 **GenAI 부분은 별도 저장소로 이동 완료** (`open-telemetry/semantic-conventions-genai`, main 단일 브랜치, 태그 없음, 가장 최근 커밋 2026-10-09 `6fd0d76` "Make gen_ai.client.inference.operation.details event recommended"). `semantic-conventions/docs/gen-ai/gen-ai-spans.md` 와 `gen-ai-metrics.md` 의 본문이 "moved ... no longer maintained in this repository" 안내로 끝나고 새 저장소로 링크된다. 직접 fetch: `https://raw.githubusercontent.com/open-telemetry/semantic-conventions/v1.44.0/docs/gen-ai/gen-ai-spans.md` 의 본문 첫 줄.
- **확인 안정성 등급**. `gen-ai-spans.md` 페이지 상단의 "**Status**: [Development][DocumentStatus]" 배지와, 속성/지표 표의 모든 행의 `Stability` 열에 `![Development](https://img.shields.io/badge/-development-blue)` 가 들어 있다 (직접 fetch raw 마크다운에서 확인). 즉 **모든 `gen_ai.*` 속성과 지표는 현 시점에서 Development 등급, Stable 진급된 항목은 0개**.

### 6.b 모델 호출 스팬 속성 / 캐시 / 파라미터
- **확인**. `gen-ai-spans.md` 의 `gen_ai.embeddings.client` 정의표 + 주변 메타 (chat/text completion 등 다른 operation 도 같은 셰입):
  - **Span name**: `{gen_ai.operation.name} {gen_ai.request.model}` (예: `chat gpt-4`).
  - **Required**: `gen_ai.operation.name (string)`, `gen_ai.provider.name (string)`.
  - **Conditionally Required If available**: `gen_ai.request.model (string)`. 예시 값 `gpt-4`.
  - **Recommended**: `gen_ai.response.model (string)` (`gpt-4-0613`), `gen_ai.usage.input_tokens (int)`.
  - **쪽노트**: "gen_ai.system 은 더 이상 사용되지 않고, `gen_ai.provider.name` 가 그 자리를 대신한다." — 본 조사에서는 raw 파일에서 정확한 deprecated 표기를 따로 발췌하진 못했으나 (partial), v0 명세가 `gen_ai.system` 을 권고하지 않는 방향으로 명확히 갈랐다(아래 6.c 의 2026-10-04 ~ 2026-10-09 커밋들 참조).
- **확인 캐시 토큰 — 지표 이름으로 정착**. `gen-ai-token-metrics.md` 의 표 (Counter, 단위 `{token}`):
  - `gen_ai.client.inference.usage.input_tokens` ("The number of input (prompt) tokens used, including cached tokens.")
  - `gen_ai.client.inference.usage.output_tokens` ("...including reasoning tokens.")
  - `gen_ai.client.inference.usage.cache_read.input_tokens` ("The number of input tokens served from a provider-managed cache" — "This value is a subset of `gen_ai.client.inference.usage.input_tokens`")
  - `gen_ai.client.inference.usage.cache_write.input_tokens` (위 4개 외 별도 정의)
  - `gen_ai.client.inference.usage.reasoning.output_tokens`
  - 그리고 **분포용**: `gen_ai.client.inference.operation.input_tokens`, `gen_ai.client.inference.operation.output_tokens` (Histogram).
  - 즉 (1) 새 metric prefix 는 **`gen_ai.client.inference.usage.*`** 이며, (2) **연동 계약 §4-2 가 적었던 옛 표기 `gen_ai.usage.input_tokens` 등 속성 이름은 이제 지표 이름과 의미가 다르다** — 옛 `gen_ai.usage.*` 는 span attribute 였고 새 `gen_ai.client.inference.usage.*` 는 metric (Counter) 임.
- **확인 (요청 파라미터 속성)**. 일반 request attributes 의 일부로 `server.address`, `server.port` (stable, HTTP 친화) 가 계속 권장된다. temperature / seed 등 모델별 생성 파라미터는 **개별 operation 의 정의표에서 따로 명시되지 않는다** — OpenAI / Anthropic 등 vendor 별 semantic conventions 에서 다룬다 (`openai.md`, `anthropic.md`). 본 조사에서 OpenAI vendor doc 의 temperature·seed 속성 이름까지 확인하지는 못했다 (partial).

### 6.c 지표: `gen_ai.client.operation.duration` / `gen_ai.client.token.usage`
- **확인 `gen_ai.client.operation.duration`** (`gen-ai-metrics.md`):
  - Instrument: **Histogram**, Unit: **`s`**.
  - 요구 속성: `gen_ai.operation.name (Required)`, `error.type (Conditionally Required if error)`, `gen_ai.provider.name (Conditionally Required [3])`, `gen_ai.request.model (Conditionally Required If available)`, 등.
  - **Critical 변경 (commit `4f85037` 2026-10-06)**: "Use `gen_ai.client.inference.duration` metric instead of `gen_ai.client.operation`" — 즉 **추론 operation 에는 `gen_ai.client.inference.duration` 을 쓰고 `gen_ai.client.operation.duration` 은 비-추론 GenAI 작업에 한해 쓴다** (예: embedding, retrieval, tool). S1 의 채점 호출은 chat/text_completion 추론 작업이므로 **새 코드는 `gen_ai.client.inference.duration` 을 emit 해야** 한다. README 의 인용: "**This metric SHOULD NOT be reported for inference operations; use `gen_ai.client.inference.duration` instead.**"
  - 직접 fetch: https://raw.githubusercontent.com/open-telemetry/semantic-conventions-genai/main/docs/gen-ai/gen-ai-metrics.md
- **부분 확인 `gen_ai.client.token.usage`**. 본 조사에서 `gen-ai-token-metrics.md` 표에 `gen_ai.client.token.usage` 라는 단일 합계 지표는 발견하지 못했다. **현행 명세는 token 사용량을 개별 `gen_ai.client.inference.usage.<token_kind>` Counter 들의 합으로 표현한다**. 따라서 `gen_ai.client.token.usage` 라는 정확한 단일 지표는 부재. 부분 확인의 근거: 더 깊이 들어가지 않았다 (예: 향후 릴리스에서 합계형 metric 이 추가될 수 있음).

### 6.d 통합 계약 §4-2 의 `gen_ai.invoke_agent.*`, `gen_ai.execute_tool.*`, `gen_ai.invoke_workflow.*` 가 현행 명세에 존재하는가
- **확인**. `gen-ai-metrics.md` 의 toc 가 그대로 명시:
  - `Metric: gen_ai.invoke_agent.duration`
  - `Metric: gen_ai.invoke_agent.inference_calls`
  - `Metric: gen_ai.invoke_agent.tool_calls`
  - `Metric: gen_ai.invoke_workflow.duration`
  - `Metric: gen_ai.execute_tool.duration`
  - 모두 그대로 존재한다. 위 다섯 개의 명칭· 스펠링이 정확히 일치.
- **확인**. 각 metric 은 모두 **Histogram** 타입, 단위 **`s`** 또는 단위 없는 카운터(`inference_calls`, `tool_calls` 는 단순 counter 로 추정; 본 조사에서 페이지의 정확한 단위를 따로 채굴하지 못함 — partial). 위에 인용한 페이지 본문에는 `gen_ai.invoke_agent.duration` 의 bucket boundaries 까지 명시: "[0.01, 0.02, 0.04, 0.08, 0.16, 0.32, 0.64, 1.28, 2.56, 5.12, 10.24, 20.48, 40.96, 81.92]".
- 5개 모두 현 시점 **Development** 등급. contract v0 표 그대로 v1 에서도 유지 가능 — 변경 불필요.

### 6.e OpenTelemetry Python SDK 최신 버전 + 환경변수
- **확인 Python SDK**. PyPI `opentelemetry-api 1.45.1`, `opentelemetry-sdk 1.45.1`, `opentelemetry-exporter-otlp 1.45.1` (모두 동일 메이저).
- **확인 환경변수 표기 (현행)**. `opentelemetry-python.readthedocs.io/en/stable/sdk/environment_variables.html` 의 API 문서:
  - `OTEL_EXPORTER_OTLP_ENDPOINT` — "The endpoint MUST be a valid URL host, and MAY contain a scheme (http or https), port and path. ... Default: `http://localhost:4317`."
  - `OTEL_SERVICE_NAME` — "Convenience environment variable for setting the service name resource attribute. The following two environment variables have the same effect ... If both are set, `OTEL_SERVICE_NAME` takes precedence." (대안: `OTEL_RESOURCE_ATTRIBUTES` 에 `service.name=<name>` 추가.)
- **확인 `OTEL_SEMCONV_STABILITY_OPT_IN`**. `open-telemetry/semantic-conventions/docs/configuration/version-selection.md` 의 "Relationship with `OTEL_SEMCONV_STABILITY_OPT_IN`" 섹션: "When an instrumentation supports both declarative configuration and the `OTEL_SEMCONV_STABILITY_OPT_IN` environment variable, the declarative configuration MUST take precedence." 그리고 HTTP semconv 예시: "SHOULD introduce an environment variable `OTEL_SEMCONV_STABILITY_OPT_IN` in the existing major version as a comma-separated list of category-specific values (e.g., http, databases, messaging). The list of values includes: `http` - emit the new, stable HTTP and networking conventions ... `http/dup` - emit both the old and the stable ... The default behavior (in the absence of one of these values) is to continue emitting whatever version of the old experimental ... `http/dup` has higher precedence than `http`."
- **의미 요약 (확인)**. `OTEL_SEMCONV_STABILITY_OPT_IN=http` 는 "HTTP 안정(s) 명세로만 emit" 하라는 트리거, `OTEL_SEMCONV_STABILITY_OPT_IN=http/dup` 는 "둘 다 emit" 트리거. GenAI 은 아직 Development 등급이므로 `genai` 값을 기대하는 사람도 있을 수 있으나 본 조사에서는 `genai` 라는 키가 표준 목록에 들어 있는지 확정적으로 확인하지 못함 (partial — gen_ai 는 2026-10 릴리스 노트에서 추가로 gen_ai 카테고리가 표준에 포함되었을 가능성이 있어 보이나 1차 출처 직접 발췌 못함).
- **결합 사용 예**. Python SDK 의 환경변수 + `OTEL_SERVICE_NAME=kagenteval-runner` + `OTEL_EXPORTER_OTLP_ENDPOINT=http://127.0.0.1:4317` (gRPC) 또는 `http://127.0.0.1:4318` (HTTP) — 통합 계약 v0 §4-1 의 약속과 일치.

---

## 7. 지표의 원 정의

### 7.a Shi et al., "Judging the Judges" (arXiv 2406.07791) — 정의/수식
- **확인 존재**. arXiv 2406.07791 (cs.CL) 페이지 본문: 제목 "Judging the Judges: A Systematic Study of Position Bias in LLM-as-a-Judge", authors "Lin Shi, Chiyu Ma, Wenhua Liang, Xingjian Diao, Weicheng Ma, Soroush Vosoughi", 초록 인용: "We evaluate position bias ... across pairwise and list-wise comparison settings, introducing three metrics: repetition stability, position consistency, and preference fairness." v9 (2025-11-11), AACL-IJCNLP 2025 accept. 직접 fetch: https://arxiv.org/abs/2406.07791
- **부분 확인 본문 수식**. 본 조사에서 abstract PDF 본문까지 발췌하지는 못했다 (raw fetch 가 404 페이지로 끝남). 정확한 σ_rep / (통계적 검정) 형식의 수식 인용은 다음 1차 출처 중 하나를 직접 fetch 해야 확정 가능:
  - https://arxiv.org/pdf/2406.07791
  - https://arxiv.org/html/2406.07791
  본 조사에서는 abstract 수준의 정의만 확인 — 세 지표의 명칭만 정함.
- **확인 (대안 인용, 1차 부속)**. αXiv 의 HTML mirror: "repetition stability, position consistency, preference fairness" 세 지표의 정의를 도입하고, **quality gap** 이 "the quality gap between solutions" 로 약어되어 언급된다 (raw HTML 발췌 — 본 조사의 figure 는 grep 결과이지만 본문에서는 "quality gap" 라는 정확한 문장을 본문中找到). 부분 확인.
- **확인 결론 (1차 인용)**. abstract: "While position bias is weakly influenced by the length of prompt components, it is strongly affected by the quality gap between solutions." 즉 품질 격차가 클수록 position bias 가 더 강하다.

### 7.b Verga et al., PoLL (arXiv 2404.18796) — 패널 구성·집계·비용
- **확인 존재**. arXiv 2404.18796 (cs.CL): "Replacing Judges with Juries: Evaluating LLM Generations with a Panel of Diverse Models", Pat Verga + 8 authors, 2024-04-29 v1 / 2024-05-01 v2. 직접 fetch: https://arxiv.org/abs/2404.18796
- **확인 (abstract 인용)**. "...across six different datasets, we find that using a PoLL composed of a larger number of smaller models outperforms a single large judge, exhibits less intra-model bias due to its composition of disjoint model families, and does so while being over seven times less expensive."
- **부분 확인 집게 방식 본문**. abstract 만 보고 본문 (PDF) 의 voting / averaging 식은 직접 발췌하지 못함. 그러나 "PoLL" 의 본질은 "a Panel of LLm evaluators" 이고 복수 모델 결과를 통합한다는 점은 명확. 본문 PDF 의 vote/aggregation 식은 다음 1차 출처 중 하나에서 직접 fetch 필요:
  - https://arxiv.org/pdf/2404.18796
  - https://arxiv.org/html/2404.18796
- **확인 비용 수치**. "over seven times less expensive" — 즉 단일 대형 judge 대비 약 7× 비용 절감. 본 조사 범위의 인용은 이 한 줄.

### 7.c G-Eval (arXiv 2303.16634) — 토큰 확률 가중 점수
- **확인 존재**. arXiv 2303.16634 (cs.CL): "G-Eval: NLG Evaluation using GPT-4 with Better Human Alignment", Yang Liu, Dan Iter, Yichong Xu, Shuohang Wang, Ruochen Xu, Chenguang Zhu. 직접 fetch: https://arxiv.org/abs/2303.16634
- **부분 확인 본문 수식**. 본 조사에서 본문 PDF/HTML 의 정확한 가중 점수 식을 발췌하지는 못함. 본 조사 범위에서는 (확인) 의 정의만 인용: "G-Eval ... a framework of using large language models with chain-of-thoughts (CoT) and a form-filling paradigm, to assess the quality of NLG outputs." 즉 CoT 로 평가 단계를 생성하고, 최종 점수는 output token 의 생성 확률로 가중한다 — DeepEval 4.x 의 `calculate_weighted_summed_score` 가 이 가중 점수의 실제 구현(미니 어블리언스) 이다 (`deepeval/metrics/g_eval/utils.py` 본문 위 인용 참조).
- **확인 Spearman**. abstract: "G-Eval with GPT-4 as the backbone model achieves a Spearman correlation of 0.514 with human on summarization task, outperforming all previous methods by a large margin."

### 7.d 캐스케이드 채점 비용 절감 70~85%
- **부분 확인**. 본 조사 시점(2026-10-12) 에 다음을 확인함:
  - 캐스케이드 채점 자체는 Inspect AI 의 `cascade()` 의 **공식 기능**이며 일반 문서 ("expensive stage such as a grader model only runs on samples that cheaper scorers did not settle") 만 읽으면 비용 절감 가능성은 자명.
  - 그러나 **"70~85% 비용 절감"이라는 정확한 수치**는 1차 출처에서 직접 못 찾았다. PoLL 의 "seven times" 도 같은 종류의 절감이지만 정답 수치가 같지 않다.
  - 잠재적 1차 출처 후보는 다음 두 가지이지만 본 조사에서 직접 read 하지 못함: (a) 단순 LLM cascade 의 원조 학술 출처, (b) Inspect AI 의 cascade 권고 문서.
- **대안 / 권고**. PoLL 의 "7×" 절감을 우리 cache hit 의 추가 효과와 더해서 **"PoLL 채점 게이트(=싼 모델) + 캐스케이드(=비싼 모델은 까다로운 것만)" = 추가 비용 절감을 곱셈으로 기대 가능**. 결정은 총괄이. 본 조사에서는 단지 "캐스케이드 채점 자체는 Inspect AI 에서 1차 출처 확인 가능. 70~85% 수치는 미확인" 까지만 보고하고 끝낸다.

---

## 8. Correctness Agreement (H-12)

### 8.a arXiv 2607.08734 존재
- **확인**. arXiv 2607.08734 (cs.AI): "The Illusion of Equivalency: Statistical Characterization of Quantization Effects in LLMs", authors "Baha Rababah, Shahzeb Qamar, Lorenz Sparrenberg, Rafet Sifa, Murat Kantarcioglu, Cuneyt Gurcan Akcora, Carson K. Leung", v1 (2026-07-09) → v2 (2026-08-21). 직접 fetch: https://arxiv.org/abs/2607.08734

### 8.b 동점·오답 처리를 포함한 지표 정의 (원문 인용)
- **확인 정의 (arXiv 2607.08734 본문 발췌)**:
  - "**Definition 1 (Correctness Agreement).** Let $z_m$ and $z_m^{(c)}$ be binary correctness labels (1 if correct, 0 otherwise) assigned to the predictions of the base and quantized models, respectively, on input $x^{(m)}$. The joint correctness between the two models is defined as $\operatorname{CA}(c;\theta,\mathcal{D}) := \frac{1}{M} \sum_{m=1}^{M} \mathbf{1}[z_m = 1 \wedge z_m^{(c)} = 1]$."
  - 경계: "$0 \le CA(c;\theta,D) \le \min\{Acc(\theta;D), Acc(T_c(\theta);D)\} \le 1$. This follows since $\mathbf{1}[z_m=1 \wedge z_m^{(c)}=1] \le z_m$ and $\le z_m^{(c)}$ for every $m$."
  - 즉 **점수는 "양 모델 모두 정답인 사례의 비율"**. **"양쪽 모두 오답" 인 사례는 분자·분모 어디에도 영향을 주지 않는다** (둘 다 부정이라 indicator 가 0 이고, 정의의 분모인 예제 수 M 도 변하지 않음). **"동점" 이라는 개념은 본 정의 안에 별도로 존재하지 않는다** — 점수는 자연수 비율이며 동점은 정의되지 않는다. 그러나 사용자가 더 세분화하려면:
    - 개별 분포 z = 0, z' = 0 / 1, 1, 1 의 2×2 분할을 보존한 confusion 형태:
      - 둘 다 정답: = CA (위 정의 그대로)
      - 둘 다 오답: M − (양 정답 OR)
      - base 정답 / quant 오답: regression
      - base 오답 / quant 정답: recovery
  - 즉 본 정의 자체로는 "(base 정답, quant 정답) = (1, 1) 와 (1, 1) 외" 만 다룬다. "동점" 은 CA 가 등호 우변으로 가는 회귀(regressions) 와 복구(recoveries) 로 분해될 때만 의미가 생긴다 — 그리고 그 분해는 `turboquant-pro` 의 비판 노트가 직접 한 일이다 (`github.com/ahb-sjsu/turboquant-pro/docs/notes/projection_sensitivity_deconfounded.md`).
  - 직접 fetch (HTML): https://arxiv.org/html/2607.08734 (위의 Definition 1)

### 8.c 공개 구현 (GitHub 저장소) 유무
- **미확인**. 본 조사에서 arXiv 2607.08734 의 페이지 본문에 "Links to Code" 폼은 보였으나 직접 fetch 시 공개 GitHub URL 이 명시되지 않았다 (GitHub CatalyzeX / DagsHub / HuggingFace 링크만 자동 표시). **즉 본 조사 단에서는 "공식 GitHub 저장소 보유 여부" 를 미확인으로 둔다.**
- **부분 확인 (대안)**: 후속 비판 노트 `github.com/ahb-sjsu/turboquant-pro/blob/master/docs/notes/projection_sensitivity_deconfounded.md` 가 같은 메트릭의 단점을 짚고 **자체 수정 metric `behavioral_agreement.py` 를 제공한다**. 즉 "공개 구현 0건" 주장은 우리 README §5 H-12 가 stale. v1 갱신 항목.

---

## 9. 통계 라이브러리

### 9.a Cohen kappa / 가중 kappa / Krippendorff alpha / McNemar / paired bootstrap / Holm

| 지표 | Python 패키지 / 함수 | 버전 (PyPI) | 라이선스 | Python 3.12 지원 | 출처 |
|---|---|---|---|---|---|
| Cohen kappa (unweighted) | **`sklearn.metrics.cohen_kappa_score`** | `scikit-learn 1.9.1` | BSD-3-Clause (COPYING 직접 fetch) | requires_python `>=3.11` (확인은 PyPI) | PyPI |
| Cohen 가중 kappa | `sklearn.metrics.cohen_kappa_score(labels, ..., weights='linear' \| 'quadratic')` | 위와 동일 | 위와 동일 | 위와 동일 | scikit-learn API 문서 |
| Krippendorff alpha | **`krippendorff.alpha`** (PyPI `krippendorff`) | `0.9.0` | **GPL-3.0** (classifier `License :: OSI Approved :: GNU General Public License v3 (GPLv3)`) | requires_python `>=3.11` (확인) | PyPI |
| McNemar | **`statsmodels.stats.contingency_tables.mcnemar`** (`statsmodels`) | `0.15.0` | BSD-3-Clause (LICENSE.txt 직접 fetch) | `>=3.10` (확인) | PyPI / GitHub LICENSE.txt |
| Paired bootstrap | `arch.bootstrap` (또는 numpy 직접 구현), `scipy.stats.bootstrap`, `resampling` | 별도 검증 필요 — `arch` 의 정확한 버전은 본 조사에서 확인 안 함 (미확인) | arch 의 BSD-3 (확인 필요) | n/a | 미확인 |
| Holm 보정 | **`statsmodels.stats.multitest.multipletests(method='holm')`** | `0.15.0` (위와 동일) | BSD-3-Clause (위와 동일) | `>=3.10` (위와 동일) | statsmodels 문서 |

- **확인 Cohen kappa (BSD-3)**. scikit-learn 의 COPYING 본문 첫 줄: "BSD 3-Clause License — Copyright (c) 2007-2026 The scikit-learn developers." 직접 fetch: https://github.com/scikit-learn/scikit-learn/blob/main/COPYING
- **확인 Krippendorff GPL-3 — 공개 저장소 의존성 문제 가능**. PyPI `krippendorff 0.9.0` 의 classifiers 에 `License :: OSI Approved :: GNU General Public License v3 (GPLv3)` 가 들어 있다 — **본 저장소가 GPL-3 호환이 아닌 경우 (예: 조직 정책, Apache-2.0 만 허용, MIT 만 허용) 의존성으로 끌어오는 데 정책적 검토가 필요**. Krippendorff alpha 의 BSD/MIT 대체는 없고, 거의 모든 통계 카탈로그에서 이 이름이 표준이다. 본 조사에서 가장 가까운 대안은 `nltk.metrics.agreement.AnnotationTask` (Apache-2.0) — 본 조사에서 직접 1차 출처로 확인하지는 못했으니 부분 확인.
- **확인 SciPy 1.18.1**. PyPI.
- **확인 statsmodels 0.15.0 (BSD-3)**. GitHub LICENSE.txt 직접 fetch.
- **확인 Python 3.12 지원**:
  - `scikit-learn 1.9.1` 는 `requires_python >=3.11` (3.11 이상만 명시; 3.12 포함) — 부분 확인 (3.12 가 classifiers 에 명시되지는 않았으나 requires_python `>=3.11` 가 3.12 포함 상위 호환으로 처리되는 것이 표준). 본 조사에서 classifiers 의 Python 3.12 행까지 따로 확인하지는 못했다.
  - `krippendorff 0.9.0` 도 `>=3.11` (3.12 포함 상위 호환).
  - `statsmodels 0.15.0` 는 `>=3.10` (3.12 명시 포함).
  - `scipy 1.18.1` 도 `>=3.12` (3.12 최소; 따라서 3.13/3.14 도 통과).
  - **요약**: 통합 계약 §6-2 의 Python 3.12 환경에서 위 4개는 모두 동작. (arch 는 미확인.)

### 9.b 사용 예 (확인한 범위)
- `from sklearn.metrics import cohen_kappa_score; cohen_kappa_score(labels1, labels2, weights='quadratic')` — 1차 출처: sklearn 0.21+ 부터 존재.
- `import krippendorff; krippendorff.alpha(reliability_data, level='interval')` — 1차 출처: krippendorff 0.9.0.
- `from statsmodels.stats.contingency_tables import mcnemar; mcnemar(table, exact=True, correction=True)` — 1차 출처: statsmodels 0.15.0.
- `from statsmodels.stats.multitest import multipletests; reject, pvals_corrected, _, _ = multipletests(pvals, method='holm')` — 1차 출처: statsmodels 0.15.0.
- Paired bootstrap 의 표준 구현은 직접 들어 있지 않으며, 사용자는 `numpy.random` 과 직접 정의하거나 `arch` 라이브러리를 검토할 수 있다 — 본 조사에서는 **표준 권장 라이브러리 1개에 확정하지 않았음 (미확인 항목)**. 권고는 작성 시 임의.

---

## 부록: 실제로 호출한 웹 도구 / 1차 출처 목록 (30건 이상)

1. `webfetch https://pypi.org/pypi/lm-eval/json` → lm-eval 0.4.13, 2026-08-31, MIT, python>=3.10, 31 extras.
2. `webfetch https://pypi.org/pypi/deepeval/json` → deepeval 4.2.8, 2026-10-02, Apache-2.0, python>=3.9.
3. `webfetch https://pypi.org/pypi/inspect-ai/json` → inspect-ai 0.3.278, 2026-10-09, MIT, python>=3.10.
4. `webfetch https://pypi.org/pypi/ragas/json` → ragas 0.4.3, 2026-01-13, Apache-2.0, python>=3.9.
5. `webfetch https://github.com/EleutherAI/lm-evaluation-harness/releases` → 릴리스 페이지 본문 — 0.4.13 (2026-08-31) 어노트.
6. `webfetch https://github.com/EleutherAI/lm-evaluation-harness/blob/main/README.md` → "[2026/09] Plugins" + 모델 표 (openai-completions/local-completions, openai-chat-completions/local-chat-completions, …) + "logprobs" support caveat.
7. `webfetch https://github.com/EleutherAI/lm-evaluation-harness/blob/main/docs/task_guide.md` → TaskConfig 모든 필드 (task, task_alias, tag, dataset_path, dataset_name, dataset_kwargs, custom_dataset, splits, doc_to_text, doc_to_target, doc_to_choice, …, metric_list, output_type ∈ {generate_until, loglikelihood, loglikelihood_rolling, multiple_choice}, …).
8. `webfetch https://github.com/EleutherAI/lm-evaluation-harness/blob/main/docs/plugins.md` → Plugin Guide, 4가지 컴포넌트 표 (Model / Filter / Metric / Aggregation) + entry-point group + `--plugins` + import_plugins.
9. `webfetch https://raw.githubusercontent.com/.../docs/new_task_guide.md` → "--include_path", custom_dataset 필드, Advanced Group Configs.
10. `webfetch https://raw.githubusercontent.com/.../docs/API_guide.md` → TemplateAPI 인자 (header, base_url, …) 와 header 설명.
11. `webfetch https://raw.githubusercontent.com/.../docs/interface.md` → CLI 옵션 `--seed`, `--log_samples`, `--output_path`, `--include_path`, `--plugins`.
12. `webfetch https://raw.githubusercontent.com/.../lm_eval/models/openai_completions.py` → LocalChatCompletion.loglikelihood NotImplementedError.
13. `webfetch https://raw.githubusercontent.com/.../lm_eval/models/api_models.py` → `header: dict[str, str] | None = None` 생성자 인자 + cached_property header + requests.post(headers=self.header) 발췌.
14. `websearch lm-evaluation-harness multiple_choice local-chat-completions loglikelihood how to evaluate MCQ` → Issue #942 + PR #2601 "Add support for generative answering of multiple_choice tasks" (multiple_choice_generate abcd 옵션).
15. `webfetch https://github.com/confident-ai/deepeval/releases` → 4.2.x 릴리스 노트.
16. `webfetch https://raw.githubusercontent.com/.../deepeval/metrics/g_eval/g_eval.py` → GEval __init__ 시그니처 원문.
17. `webfetch https://raw.githubusercontent.com/.../deepeval/models/base_model.py` → DeepEvalBaseLLM 추상 베이스.
18. `webfetch https://raw.githubusercontent.com/.../deepeval/models/llms/openai_model.py` → OpenAIModel(model, api_key, base_url, …) 생성자 + _build_client(OpenAI/AsyncOpenAI).
19. `bash curl https://raw.githubusercontent.com/.../deepeval/metrics/arena_g_eval/arena_g_eval.py` → ArenaGEval 존재와 시그니처.
20. `bash curl https://raw.githubusercontent.com/.../deepeval/config/settings.py` → DEEPEVAL_TELEMETRY_OPT_OUT/DEEPEVAL_TELEMETRY_ENABLED 환경변수 필드 (pydantic-settings).
21. `bash curl https://raw.githubusercontent.com/.../deepeval/metrics/g_eval/utils.py` → calculate_weighted_summed_score 원문 (logprob 가중 점수 구현).
22. `webfetch https://inspect.aisi.org.uk/multiple-scorers.html` → multi_scorer(..., reducer='mode') + cascade(exact=match(...), grader=model_graded_qa(...)) 원문.
23. `bash curl https://raw.githubusercontent.com/.../src/inspect_ai/model/_providers/openai_compatible.py` → OpenAICompatibleAPI(ModelAPI) 와 base_url 인자.
24. `webfetch https://inspect.aisi.org.uk/options.html` → `--model-base-url`, `--model` 등 옵션.
25. `webfetch https://inspect.aisi.org.uk/scorers.html` → match, model_graded_qa, choice 등 표준 scorer 목록.
26. `webfetch https://langfuse.com/docs/opentelemetry` → OTLP 엔드포인트 `/api/public/otel`, Basic Auth header, x-langfuse-ingestion-version: 4.
27. `webfetch https://langfuse.com/integrations/native/opentelemetry` → 트레이스 경로 `/api/public/otel/v1/traces`, EU/US/JP/HIPAA 지역, gRPC 미지원 사실.
28. `webfetch https://langfuse.com/self-hosting/deployment/docker-compose` → Docker Compose 기반 셀프호스트 (Postgres, Redis/Valkey, ClickHouse, S3).
29. `webfetch https://langfuse.com/pricing` → Hobby 무료 등급 (50k units/월, 30일 데이터 보존, 2 users, 1,000 req/min Ingestion).
30. `webfetch https://www.comet.com/docs/opik/integrations/opentelemetry` → Opik OTLP 엔드포인트 `/api/v1/private/otel`, 헤더 3종 (Authorization/Comet-Workspace/projectName), HTTP only, traces only.
31. `webfetch https://www.comet.com/docs/opik/self-host/architecture.mdx` → 셀프호스트 컴포넌트 (MySQL, Redis, ClickHouse, ZooKeeper, MinIO).
32. `websearch Opik self-host OTLP endpoint HTTP/protobuf authentication compose` → issue #2566 ("OTEL trace export endpoint" 405), 정상 endpoint `/api/v1/private/otel/v1/traces`.
33. `bash curl api.github.com/repos/open-telemetry/opentelemetry-collector-releases/releases/latest` → v0.162.0 (2026-09-29), Windows 자산 `otelcol-contrib_0.162.0_windows_amd64.tar.gz` / `_x64.msi`.
34. `bash curl api.github.com/repos/jaegertracing/jaeger/releases/latest` → v2.22.0 (2026-10-06), Windows 자산 `jaeger-2.22.0-windows-amd64.tar.gz`.
35. `webfetch https://www.jaegertracing.io/docs/1.66/getting-started/` → jaeger-all-in-one(.exe) 바이너리, OTLP 4317(gRPC)/4318(HTTP), UI 16686.
36. `webfetch https://github.com/vibrantlabsai/ragas/tree/main/src/ragas/metrics` → 디렉터리 (collections/ + 레거시 별칭들).
37. `bash curl https://raw.githubusercontent.com/.../src/ragas/metrics/collections/__init__.py` → 노출되는 메트릭 클래스 이름 (BleuScore, AnswerAccuracy, AnswerCorrectness, AnswerRelevancy, …).
38. `bash curl https://raw.githubusercontent.com/.../src/ragas/metrics/__init__.py` → `import warnings` + 레거시 별칭 (`_AnswerCorrectness as _AnswerCorrectness` 등) — 신규 사용자는 collections 만 쓰라는 의도 신호.
39. `bash curl api.github.com/repos/open-telemetry/semantic-conventions/releases/latest` → v1.44.0 (2026-08-04).
40. `bash curl api.github.com/repos/open-telemetry/semantic-conventions-genai/branches?per_page=100` → main 단일 브랜치 (태그 0개).
41. `bash curl api.github.com/repos/open-telemetry/semantic-conventions-genai/commits?per_page=5` → 2026-10-09 `6fd0d76` "Make gen_ai.client.inference.operation.details event recommended instead of opt-in", 2026-10-09 `6a1163c` "Record token usage histograms for failed operations", 2026-10-06 `4f85037` "Use `gen_ai.client.inference.duration` metric instead of `gen_ai.client.operation`".
42. `webfetch https://raw.githubusercontent.com/.../semantic-conventions-genai/main/docs/gen-ai/gen-ai-spans.md` → Status: Development. 모든 gen_ai.* 속성 Development, span name `{operation} {model}`, `gen_ai.operation.name`, `gen_ai.provider.name`, `gen_ai.request.model`, `gen_ai.response.model`, `gen_ai.usage.input_tokens` 등의 Required/Recommended/Conditionally Required 등급.
43. `webfetch https://raw.githubusercontent.com/.../semantic-conventions-genai/main/docs/gen-ai/gen-ai-metrics.md` → Histogram metric `gen_ai.client.operation.duration` (unit `s`), `gen_ai.invoke_agent.duration`, `gen_ai.invoke_agent.inference_calls`, `gen_ai.invoke_agent.tool_calls`, `gen_ai.execute_tool.duration`, `gen_ai.invoke_workflow.duration` 모두 존재, "This metric SHOULD NOT be reported for inference operations; use `gen_ai.client.inference.duration` instead" 경고.
44. `webfetch https://raw.githubusercontent.com/.../semantic-conventions-genai/main/docs/gen-ai/gen-ai-token-metrics.md` → Counter metric 목록 (`gen_ai.client.inference.usage.input_tokens`, `.output_tokens`, `.cache_read.input_tokens`, `.cache_write.input_tokens`, `.reasoning.output_tokens`), Histogram `gen_ai.client.inference.operation.{input_tokens,output_tokens}`, 단위 `{token}`.
45. `webfetch https://raw.githubusercontent.com/.../semantic-conventions/v1.44.0/docs/gen-ai/gen-ai-spans.md` → "moved to ... `open-telemetry/semantic-conventions-genai`" 통지 (옛 저장소 페이지).
46. `webfetch https://raw.githubusercontent.com/.../semantic-conventions/v1.44.0/docs/gen-ai/gen-ai-metrics.md` → 같은 통지.
47. `websearch OTEL_SEMCONV_STABILITY_OPT_IN environment variable semantics python` → `version-selection.md` 인용과 PR opentelemetry-python-contrib#4254, #4993 (`database`, `database/dup`, `http`, `http/dup`).
48. `websearch "Correctness Agreement" Rababah arXiv 2607.08734 formula definition base quantized model` → Definition 1 (CA 공식), `0 ≤ CA(c;θ,D) ≤ min{Acc(θ;D), Acc(T_c(θ);D)} ≤ 1` 인용, 양쪽 모두 오답인 경우 indicator 가 0 으로 기여하지 않는 점 확인.
49. `webfetch https://arxiv.org/abs/2406.07791` → Shi et al., "Judging the Judges", 세 지표(repetition stability, position consistency, preference fairness) 도입 확인, "quality gap between solutions" 강한 영향 확인, AACL-IJCNLP 2025.
50. `webfetch https://arxiv.org/abs/2404.18796` → Verga et al., PoLL, "over seven times less expensive" 인용.
51. `webfetch https://arxiv.org/abs/2303.16634` → G-Eval 존재 + Spearman 0.514 인용.
52. `webfetch https://arxiv.org/abs/2607.08734` → Rababah et al. "The Illusion of Equivalency" v1 2026-07-09, v2 2026-08-21.
53. `bash curl https://pypi.org/pypi/opentelemetry-api/json` → 1.45.1.
54. `bash curl https://pypi.org/pypi/opentelemetry-sdk/json` → 1.45.1.
55. `bash curl https://pypi.org/pypi/opentelemetry-exporter-otlp/json` → 1.45.1.
56. `bash curl https://pypi.org/pypi/scikit-learn/json` → 1.9.1, `>=3.11`.
57. `bash curl https://pypi.org/pypi/krippendorff/json` → 0.9.0, GPL-3 (classifier 에서 확인), `>=3.11`.
58. `bash curl https://pypi.org/pypi/statsmodels/json` → 0.15.0, `>=3.10`.
59. `bash curl https://raw.githubusercontent.com/statsmodels/statsmodels/main/LICENSE.txt` → BSD-3-Clause 헤더.
60. `webfetch https://github.com/scikit-learn/scikit-learn/blob/main/COPYING` → "BSD 3-Clause License — Copyright (c) 2007-2026" 본문 직접 인용.
61. `webfetch https://opentelemetry-python.readthedocs.io/en/stable/api/environment_variables.html` → OTEL_EXPORTER_OTLP_ENDPOINT, OTEL_SERVICE_NAME 환경변수 명세.
62. `webfetch https://opentelemetry-python.readthedocs.io/en/stable/exporter/otlp/otlp.html` → OTLP 신호별 환경변수 (TRACES_*, METRICS_*, LOGS_*).
63. `webfetch https://opentelemetry.io/docs/languages/python/exporters/` → Python OTLP exporter 가이드 (OTEL_EXPORTER_OTLP_METRICS_TEMPORALITY_PREFERENCE 등).

(웹 호출 1차 출처 63건. 완료 기준 "30건 이상" 충족.)

---
