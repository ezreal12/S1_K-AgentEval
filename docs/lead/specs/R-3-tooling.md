[종류] 조사
[위험도] 낮음
(이 명세의 사본: docs/lead/specs/R-3-tooling.md — 지시문이 잘려 보이면 이 파일을 읽는다)

배경: S1 K-AgentEval은 LLM 심판(judge)의 신뢰도를 먼저 측정하는 한국어 평가 하네스다. 설계 문서는 docs/lead/reference/S1_K-AgentEval/ 에 있다(README.md 5장 보류 목록 H-07, H-08, H-09, H-12 와 ARCHITECTURE.md, EVAL_PROTOCOL.md, ADR/ADR-0001, ADR-0002, ADR-0004 를 먼저 읽는다). 연동 계약은 별도 설계 문서 4장이다. 이 작업은 조립할 평가 도구, 관측 표준, 지표의 원 정의를 웹에서 깊게 조사한다. 오늘은 2026-10-12 이다.

대상: 웹 조사만 한다. 제품 코드는 없다.

변경: 아래 조사 항목 1~9 각각에 대해 근거 인용과 출처 URL이 붙은 답이 결과 파일에 들어 있으면 끝이다.

조사 항목:
1. lm-evaluation-harness(EleutherAI, PyPI 이름 lm-eval)
   a. 현재 최신 버전과 날짜, Python 요구 버전, 설치 extras.
   b. 커스텀 태스크 YAML 의 필드(task, dataset_path, dataset_name, test_split, output_type, doc_to_text, doc_to_choice, doc_to_target, metric_list 등)와 저장소 밖 디렉토리의 태스크를 등록하는 방법(--include_path 등). 플러그인 시스템이 실제로 있는지와 사용법.
   c. OpenAI 호환 API 로 평가 대상 모델을 부르는 모델 타입 이름(local-completions, local-chat-completions 등)과 base_url, 모델 이름, API 키, 추가 HTTP 헤더를 넘기는 방법. 요청마다 X-Tenant-ID 와 X-Request-ID 헤더를 붙일 수 있는가.
   d. 객관식(output_type multiple_choice)은 로그 확률이 필요한데, chat completions API 로는 어떻게 평가하는가(generate_until 로 바꿔 정답 글자를 추출하는 방식 등). 공식 문서나 이슈의 원문 근거.
   e. --seed, --log_samples, --output_path 의 동작과 항목별 로그 파일 형식.
2. DeepEval(PyPI 이름 deepeval)
   a. 현재 최신 버전과 날짜, 라이선스.
   b. GEval 의 생성자 인자(criteria, evaluation_steps, rubric, evaluation_params, model, threshold 등) 원문.
   c. OpenAI 호환 base_url 을 쓰는 로컬 모델을 심판으로 연결하는 방법(DeepEvalBaseLLM 상속 등)과, 그 경우 로그 확률 가중 점수가 동작하는 조건.
   d. 쌍대 비교 지원(ArenaGEval 등)의 유무와 사용법.
   e. 텔레메트리 수집 기본값과 끄는 방법, 클라우드 로그인 없이 쓸 수 있는가.
3. Inspect AI(PyPI 이름 inspect-ai): 현재 버전, 여러 채점자를 묶는 기능과 cascade 채점 기능이 실제로 있는지(문서 원문), OpenAI 호환 제공자 설정.
4. 관측 도구
   a. Langfuse: 서버 최신 버전, Python SDK 최신 버전, OTLP 수신 엔드포인트 경로와 인증 방식, 셀프호스트 구성 요소와 최소 자원, Docker 없이 실행 가능한가, 클라우드 무료 등급의 한도.
   b. Opik: 같은 항목.
   c. Docker와 WSL이 없는 Windows 환경이다. Docker 없이 OTLP 추적을 받아 확인할 수 있는 방법을 조사한다(OpenTelemetry Collector 의 Windows 바이너리와 file exporter, Jaeger 의 Windows 바이너리, OTel Python SDK 의 콘솔 또는 파일 내보내기 등). 각각 현재 버전과 내려받는 위치.
5. RAGAS(PyPI 이름 ragas): 현재 버전, ragas.metrics.collections 경로의 메트릭 클래스 이름 목록, 레거시 경로의 폐기 상태.
6. OpenTelemetry GenAI semantic conventions 현행
   a. 현재 버전과 안정성 등급(experimental, development, stable).
   b. 모델 호출 스팬의 이름 규칙과 속성 이름: gen_ai.operation.name, gen_ai.provider.name 과 gen_ai.system 중 현행, gen_ai.request.model, gen_ai.response.model, gen_ai.usage.input_tokens, gen_ai.usage.output_tokens, 캐시 읽기와 쓰기 토큰 속성의 현행 이름, 요청 파라미터 속성(temperature, seed 등).
   c. 지표 이름: gen_ai.client.operation.duration, gen_ai.client.token.usage 의 단위와 필수 속성.
   d. 연동 계약 4-2 에 적힌 gen_ai.invoke_agent.duration, gen_ai.invoke_agent.inference_calls, gen_ai.invoke_agent.tool_calls, gen_ai.execute_tool.duration, gen_ai.invoke_workflow.duration 이 현행 명세에 그 이름으로 존재하는가. 없으면 대응하는 현행 이름.
   e. OpenTelemetry Python SDK 최신 버전, 환경변수 OTEL_EXPORTER_OTLP_ENDPOINT, OTEL_SERVICE_NAME, OTEL_SEMCONV_STABILITY_OPT_IN 의 현행 표기와 의미.
7. 지표의 원 정의(논문 원문에서 수식과 정의 문장을 인용한다)
   a. Shi et al., Judging the Judges: A Systematic Study of Position Bias in LLM-as-a-Judge (arXiv 2406.07791): repetition stability, position consistency, preference fairness 의 정의와 계산식, 품질 격차(quality gap)의 정의.
   b. Verga et al., PoLL (arXiv 2404.18796): 패널 구성과 집계 방식(다수결, 평균), 비용 비교 수치.
   c. G-Eval (arXiv 2303.16634): 토큰 확률 가중 점수의 식.
   d. 심판 캐스케이드: 싼 심판이 먼저 채점하고 불확실한 것만 비싼 심판으로 넘기는 방식을 다룬 논문이나 공식 문서, 그리고 비용 절감 70~85% 라는 수치의 출처.
8. Correctness Agreement (H-12): arXiv 2607.08734 가 실제로 존재하는가. 존재하면 제목, 저자, 지표의 정의(동점과 양쪽 다 오답인 경우의 처리 포함) 원문, 공개 구현(GitHub 저장소) 유무. 존재하지 않으면 양자화 전후 모델의 항목별 판정 일치를 다룬 유사 지표(예: flips, churn, agreement)를 다룬 논문을 찾아 정의를 인용한다.
9. 통계 라이브러리: Cohen kappa(가중 kappa 포함), Krippendorff alpha, McNemar 검정, paired bootstrap, Holm 보정을 제공하는 Python 패키지와 함수 이름, 현재 버전, 라이선스(특히 krippendorff 패키지의 라이선스가 공개 저장소 의존성으로 문제가 없는지), Python 3.12 지원.

제약:
- 웹 도구를 실제로 호출한다(webfetch, websearch, 검색 MCP, 또는 bash 의 curl). 기억으로 답하지 않는다. 호출하지 않고 쓴 내용은 근거 없음으로 표시한다.
- 허용 출처: 1차 출처를 우선한다. 공식 GitHub 저장소와 릴리스, 공식 문서 사이트, PyPI(https://pypi.org/pypi/패키지/json 포함), arXiv 원문, opentelemetry.io 와 그 명세 저장소. 1차 출처에서 링크된 페이지도 허용한다. 2차 출처는 1차에서 찾지 못했을 때만 쓰고 2차라고 표시한다.
- 항목마다 확인 등급을 붙인다: 확인(1차 출처 원문을 직접 읽음), 부분 확인, 미확인.
- 찾지 못한 것은 지어내지 않고 미확인으로 적는다. 어디를 찾아봤는지도 적는다.
- 패키지를 설치하지 않는다. 유료 API를 호출하지 않는다.
- git 커밋을 하지 않는다. 제품 파일을 만들거나 고치지 않는다.

소유 범위: .orca-pod/reports/ 와 .orca-pod/tmp/ 아래만 쓴다. 그 밖은 읽기만 한다.

완료 기준:
1. 결과 파일에 조사 항목 1~9 가 모두 있고, 하위 항목마다 결론, 원문 인용(짧게), 출처 URL, 확인 등급이 있다.
2. 결과 파일 끝에 실제로 호출한 웹 도구 기록 목록이 있다(도구 이름, URL 또는 검색어, 얻은 것 한 줄). 30건 이상이어야 한다.
3. 결과 파일 앞부분에 열 줄 이내 요약과 미확인 항목 목록, 그리고 설계 문서와 어긋나는 점 목록(문서 위치 포함)이 있다.

결과 파일: .orca-pod/reports/R-3-tooling.md
  결과와 증거를 전부 이 파일에 쓴다. 완료 보고에는 세 문장 요약과 --report-path .orca-pod/reports/R-3-tooling.md 만 넣는다.

할 수 없을 때: 조건을 바꾸지 말고, 무엇이 왜 안 되는지와 대안을 결과 파일에 적고 --outcome failed 로 보고한다. 웹 도구가 전혀 동작하지 않으면 기억으로 채우지 말고 그 사실과 오류 문구를 적어 failed 로 보고한다.
