[종류] 조사
[위험도] 낮음
(이 명세의 사본: docs/lead/specs/R-1-local-judge.md — 지시문이 잘려 보이면 이 파일을 읽는다)

배경: S1 K-AgentEval은 LLM 심판(judge)의 신뢰도를 먼저 측정하는 한국어 평가 하네스다. 설계 문서는 docs/lead/reference/S1_K-AgentEval/ 에 있다(README.md 5장 보류 목록 H-02, H-03, H-04 와 ADR/ADR-0003-local-judge.md 를 먼저 읽는다). 이 작업은 로컬 심판 모델과 서빙 방법을 웹에서 깊게 조사한다. 오늘은 2026-10-12 이다.

대상: 웹 조사만 한다. 제품 코드는 없다.

변경: 아래 조사 항목 1~7 각각에 대해 근거 인용과 출처 URL이 붙은 답이 결과 파일에 들어 있으면 끝이다.

조사 항목:
1. llama.cpp 서버(llama-server)
   a. 현재 최신 릴리스 태그와 날짜. Windows x64 사전 빌드 배포물의 종류(CPU, Vulkan, CUDA 등)와 파일 이름 규칙, 다운로드 위치.
   b. OpenAI 호환 엔드포인트 목록(/v1/models, /v1/completions, /v1/chat/completions, /v1/embeddings 등).
   c. /v1/chat/completions 에서 logprobs 와 top_logprobs 요청 필드를 지원하는가. 지원하면 응답 JSON 형식을 서버 README 원문 그대로 인용한다. top_logprobs 의 최댓값, n_probs 와의 관계, post_sampling_probs 의 의미, 스트리밍일 때와 아닐 때의 차이.
   d. seed, temperature 0 일 때의 재현성에 대해 문서나 이슈가 말하는 것. 병렬 슬롯(-np)과 연속 배치가 결정성에 주는 영향.
   e. /metrics 엔드포인트를 켜는 옵션과 지표 이름. 요청 HTTP 헤더(X-Tenant-ID 등)를 서버가 로그에 남기는가.
   f. JSON 출력 강제 수단(response_format, json_schema, grammar)의 지원 여부.
2. 오픈 심판 모델. 각각 라이선스, 기반 모델, 파라미터 수, 절대 점수와 쌍대 비교 프롬프트 형식, 한국어를 학습 또는 평가에 포함했다는 원문 근거, GGUF 배포본(저장소 ID, 파일명, 파일 크기, 올린 주체가 공식인지 커뮤니티인지)을 적는다.
   - Prometheus 2 7B (prometheus-eval/prometheus-7b-v2.0)
   - M-Prometheus 3B, 7B, 14B (Unbabel). 논문 arXiv 2504.04953 에서 한국어가 학습 언어인지 평가 언어인지 원문으로 확인한다.
   - JudgeLRM
   - 2025~2026년에 공개된 그 밖의 소형 오픈 심판 모델(예: Flow-Judge, GLIDER, Selene Mini, CompassJudger 등. 이름은 예시일 뿐이므로 실제 존재와 현행 여부부터 확인한다)
3. PoLL 패널용 한국어에 강한 소형 범용 모델(서로 다른 계열로 3개 이상 필요, 4B 이하 우선, 8B 이하까지). 후보 예: LG EXAONE 계열, 카카오 kanana, 네이버 HyperCLOVA X SEED, KT Midm, Qwen 소형, Gemma 소형, Phi 소형. 각각 최신 버전, 라이선스(비상업 조건 여부와 포트폴리오 공개 저장소에서 평가 결과를 공개해도 되는지), 공식 GGUF 유무와 파일 크기, 한국어 벤치 점수(출처 포함).
4. 로컬 실행 가능성. 개발 PC는 NVIDIA GPU·WSL·Docker 없이 CPU와 내장 GPU만 있는 Windows 환경이다(Python 3.12, uv 설치).
   a. llama.cpp CPU 추론으로 3B Q4_K_M 과 7B Q4_K_M 을 돌릴 때의 메모리 요구량과 토큰 속도. 같은 급 CPU(Zen 3+ 8코어, DDR5)의 실측 출처를 찾는다.
   b. 내장 GPU에서 llama.cpp Vulkan 백엔드를 쓴 실측과 주의점(공유 메모리, 속도, 알려진 버그).
   c. 채점 1건을 입력 1,200토큰과 출력 150토큰으로 가정할 때 600건 채점에 걸리는 시간 추정(근거 수치와 계산식을 적는다).
   d. 권장 구성 한 가지와 그 이유.
5. HHEM-2.1 (vectara/hallucination_evaluation_model): 라이선스, 한국어 지원 여부, CPU 실행 조건.
6. 같은 심판 모델의 서로 다른 양자화본(예: Q8_0 또는 F16 과 Q4_K_M)이 함께 배포되는가. 원본 대 양자화 판정 일치율 비교에 쓸 수 있는 조합을 제시한다.
7. 설계 문서의 로컬 심판 관련 서술 중 조사 결과와 어긋나는 것이 있으면 문서 위치와 함께 적는다.

제약:
- 웹 도구를 실제로 호출한다(webfetch, websearch, 검색 MCP, 또는 bash 의 curl). 기억으로 답하지 않는다. 호출하지 않고 쓴 내용은 근거 없음으로 표시한다.
- 허용 출처: 1차 출처를 우선한다. 공식 GitHub 저장소와 릴리스 페이지, 공식 문서, Hugging Face 모델 카드와 Hugging Face API 응답, arXiv 원문, 제조사 공식 페이지. 1차 출처에서 링크된 페이지도 허용한다. 블로그, 포럼, 집계 사이트 같은 2차 출처는 1차에서 찾지 못했을 때만 쓰고 2차라고 표시한다.
- 항목마다 확인 등급을 붙인다: 확인(1차 출처 원문을 직접 읽음), 부분 확인(2차 출처뿐이거나 일부만 확인), 미확인.
- 찾지 못한 것은 지어내지 않고 미확인으로 적는다. 어디를 찾아봤는지도 적는다.
- 모델 파일을 내려받지 않는다. 패키지를 설치하지 않는다. 유료 API를 호출하지 않는다.
- git 커밋을 하지 않는다. 제품 파일을 만들거나 고치지 않는다.

소유 범위: .orca-pod/reports/ 와 .orca-pod/tmp/ 아래만 쓴다. 그 밖은 읽기만 한다.

완료 기준:
1. 결과 파일에 조사 항목 1~7 이 모두 있고, 하위 항목마다 결론, 원문 인용(짧게), 출처 URL, 확인 등급이 있다.
2. 결과 파일 끝에 실제로 호출한 웹 도구 기록 목록이 있다(도구 이름, URL 또는 검색어, 얻은 것 한 줄). 20건 이상이어야 한다.
3. 결과 파일 앞부분에 열 줄 이내 요약과 미확인 항목 목록이 있다.

결과 파일: .orca-pod/reports/R-1-local-judge.md
  결과와 증거를 전부 이 파일에 쓴다. 완료 보고에는 세 문장 요약과 --report-path .orca-pod/reports/R-1-local-judge.md 만 넣는다.

할 수 없을 때: 조건을 바꾸지 말고, 무엇이 왜 안 되는지와 대안을 결과 파일에 적고 --outcome failed 로 보고한다. 웹 도구가 전혀 동작하지 않으면 기억으로 채우지 말고 그 사실과 오류 문구를 적어 failed 로 보고한다.
