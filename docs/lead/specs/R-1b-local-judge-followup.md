[종류] 수정 (조사 보강)
[위험도] 낮음
(이 명세의 사본: docs/lead/specs/R-1b-local-judge-followup.md — 지시문이 잘려 보이면 이 파일을 읽는다)

배경: 네가 방금 낸 .orca-pod/reports/R-1-local-judge.md 를 총괄이 읽고 검증했다. 대부분 받아들이지만 아래 지적은 근거가 부족하다. 이 작업은 그 지적만 보강한다. 원 명세는 docs/lead/specs/R-1-local-judge.md 이다. 오늘은 2026-10-12 이다.

대상: 웹 조사만 한다. 제품 코드는 없다.

변경: 아래 지적 F-1~F-3 각각에 대해 근거가 붙은 답이 새 결과 파일에 들어 있으면 끝이다. 기존 결과 파일 R-1-local-judge.md 는 고치지 않는다.

지적 목록:
  F-1 [중요] 보고서 1c 와 7-5 는 llama.cpp 서버의 /v1/chat/completions 가 OpenAI 방식의 logprobs 와 top_logprobs 요청 필드를 받지 않는다고 확인 등급으로 적었다. 근거는 tools/server 트리에서 문자열을 찾지 못했다는 것이다. 그러나 네가 .orca-pod/tmp/ 에 내려받은 소스는 server.cpp, server-chat.cpp, server-chat.h, server-common.h, server-context.cpp, server-http.cpp 뿐이고 그 안에는 logprobs 라는 문자열이 README 외에는 없다. 보고서가 인용한 server-task.cpp 와, OpenAI 호환 요청을 내부 파라미터로 바꾸는 코드가 있을 만한 server-common.cpp 는 내려받은 목록에 없다. 즉 전체를 찾지 않고 없다고 결론을 냈다.
    재현: (1) https://api.github.com/repos/ggml-org/llama.cpp/contents/tools/server 로 디렉토리의 파일 목록 전체를 받는다. (2) 확장자가 cpp, h, hpp 인 파일을 전부 raw.githubusercontent.com 에서 받아 logprobs, top_logprobs, n_probs 세 문자열이 나오는 줄을 파일 이름과 줄 번호와 함께 모두 뽑는다. (3) OpenAI 호환 chat 요청 본문을 내부 파라미터로 바꾸는 함수(이름에 oaicompat 이 들어간 파싱 함수)에서 logprobs 와 top_logprobs 를 어떻게 처리하는지 해당 코드를 앞뒤 10줄과 함께 인용한다. (4) 저장소의 tools/server/tests 아래 테스트 중 logprobs 를 다루는 것이 있으면 그 테스트가 보내는 요청과 기대하는 응답을 인용한다.
    기대: 다음 셋 중 하나로 결론을 낸다. (가) logprobs true 와 top_logprobs N 을 받아 n_probs 로 바꾼다 (나) 받지 않고 무시한다 (다) 오류를 낸다. 결론을 뒷받침하는 코드 줄을 인용한다. 지난 보고서의 결론이 틀렸으면 틀렸다고 적고 7-5, 7-7, 7-10 의 평가를 고쳐 적는다. top_logprobs 의 상한값도 코드에서 찾는다.
  F-2 [경미] 보고서 4a 의 3B Q4_K_M 속도(18~25 tok/s)는 1B 실측에서 환산한 추정인데 4c 에서 확인 등급으로 계산에 썼다.
    기대: Zen 3+ 또는 비슷한 급 8코어 CPU 에서 3B~4B Q4_K_M 의 llama.cpp 실측(프롬프트 처리와 생성 tok/s)을 1차 또는 2차 출처에서 2건 이상 찾아 대체한다. 찾지 못하면 4c 의 등급을 추정으로 바꾸고 그 사실을 적는다.
  F-3 [경미] PoLL 패널 후보 중 kanana 1.5 2.1B, HyperCLOVA X SEED 1.5B 와 3B, Midm 2.0 Mini, JudgeLRM 의 GGUF 배포본이 미확인으로 남았다.
    재현: 모델마다 https://huggingface.co/api/models?search=모델이름 과 https://huggingface.co/api/models/저장소ID 를 조회해 gguf 태그가 붙은 저장소와 그 siblings 의 파일 이름을 본다.
    기대: 모델마다 GGUF 저장소 ID(공식인지 커뮤니티인지), Q4_K_M 과 Q8_0 파일의 이름과 크기를 적는다. 없으면 없음이라고 적는다.

규칙: 지적된 것 외에는 다루지 않는다. 지적마다 지난 보고서의 서술과 이번에 확인한 사실을 나란히 적는다.

제약:
- 웹 도구를 실제로 호출한다(webfetch, websearch, 검색 MCP, 또는 bash 의 curl). 기억으로 답하지 않는다.
- 허용 출처: ggml-org/llama.cpp 공식 저장소(GitHub API 와 raw 파일), Hugging Face API 와 모델 카드. F-2 는 2차 출처를 허용하되 2차라고 표시한다.
- 소스 파일은 .orca-pod/tmp/llamacpp-server/ 아래에 받아 두고, 찾은 줄은 파일 이름과 줄 번호로 적는다.
- 찾지 못한 것은 지어내지 않고 미확인으로 적는다.
- 모델 파일을 내려받지 않는다. 패키지를 설치하지 않는다.
- git 커밋을 하지 않는다. 제품 파일을 만들거나 고치지 않는다.

소유 범위: .orca-pod/reports/ 와 .orca-pod/tmp/ 아래만 쓴다. 그 밖은 읽기만 한다.

완료 기준:
1. 새 결과 파일에 F-1~F-3 이 모두 있고, 지적마다 지난 서술, 이번 확인 사실, 코드 인용 또는 API 응답 발췌, 출처 URL, 확인 등급이 있다.
2. F-1 에 tools/server 의 소스 파일 목록 전체와, 세 문자열의 검색 결과(파일 이름, 줄 번호, 해당 줄)가 있고, (가)(나)(다) 중 하나의 결론이 있다.
3. 결과 파일 끝에 실제로 호출한 웹 도구 기록 목록이 있다.

결과 파일: .orca-pod/reports/R-1b-local-judge-followup.md
  결과와 증거를 전부 이 파일에 쓴다. 완료 보고에는 세 문장 요약과 --report-path .orca-pod/reports/R-1b-local-judge-followup.md 만 넣는다.

할 수 없을 때: 조건을 바꾸지 말고, 무엇이 왜 안 되는지와 대안을 결과 파일에 적고 --outcome failed 로 보고한다.
