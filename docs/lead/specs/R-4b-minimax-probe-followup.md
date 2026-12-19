[종류] 수정 (조사 보강)
[위험도] 낮음
(이 명세의 사본: docs/lead/specs/R-4b-minimax-probe-followup.md — 지시문이 잘려 보이면 이 파일을 읽는다)

배경: 네가 방금 낸 .orca-pod/reports/R-4-api-judge.md 를 총괄이 읽고 검증했다. 탐침 응답이 그대로 붙어 있어 대부분 받아들인다. 그러나 아래 지적은 개발 계획을 가르는 사실인데 탐침이 부족하다. 이 작업은 그 지적만 MiniMax API 탐침 호출로 보강한다. 원 명세는 docs/lead/specs/R-4-api-judge.md 이다. 오늘은 2026-10-12 이다.

대상: MiniMax OpenAI 호환 API (base URL https://api.minimax.io/v1) 탐침 호출과 필요한 만큼의 공식 문서 확인. 제품 코드는 없다.

변경: 아래 지적 F-1~F-7 각각에 대해 요청 본문과 응답 본문이 붙은 답이 새 결과 파일에 들어 있으면 끝이다. 기존 결과 파일 R-4-api-judge.md 는 고치지 않는다.

공통 채점 프롬프트: 탐침에 쓸 한국어 채점 프롬프트를 하나 만든다. 구성은 (1) 채점 지시 (2) 1점부터 5점까지 수준별 기준이 적힌 루브릭 (3) 채점 전에 수행할 단계 3개 (4) 질문 하나 (5) 채점할 답변 하나(300자 안팎의 한국어) (6) 마지막 줄에 점수: 뒤에 1~5 중 숫자 하나만 쓰라는 출력 형식 지시. 프롬프트 전문을 결과 파일에 한 번 적고 A 라고 부른다. 답변만 바꾼 변형 둘(B, C)도 만든다. 하나는 분명히 좋은 답변, 하나는 분명히 나쁜 답변으로 한다.

지적 목록:
  F-1 [중요] logprobs 미지원 결론의 탐침 두 번이 모두 추론 텍스트 도중에 길이 제한으로 끊겼다. 추론을 끈 상태에서는 확인하지 않았다.
    재현: 모델 MiniMax-M3, thinking 의 type 을 disabled, temperature 0, max_completion_tokens 16, logprobs true, top_logprobs 5 로 프롬프트 A 를 보낸다.
    기대: 응답 전문을 붙이고 choices 안에 logprobs 키가 있는지 적는다. 없으면 미지원 확정, 있으면 형식을 그대로 기록한다.
  F-2 [중요] 추론 텍스트가 응답 어디에 나오는지 기본 동작이 부분 확인으로 남았다.
    재현: 모델 MiniMax-M3, thinking 의 type 을 adaptive, max_completion_tokens 2048, temperature 0 으로 프롬프트 A 를 세 가지로 보낸다: (가) reasoning_split 을 넣지 않음 (나) reasoning_split true (다) reasoning_split false.
    기대: 세 응답의 message 객체 전문(content, reasoning_content 등 모든 키)과 usage 전문, finish_reason 을 붙인다. 최종 점수가 어느 필드의 어느 위치에 나오는지, think 태그가 content 에 섞이는지를 적는다.
  F-3 [중요] 추론을 켰을 때와 껐을 때의 토큰 사용량과 지연 시간 차이를 재지 않았다. 이 차이가 캐스케이드의 비용 절감 여지를 정한다.
    재현: 프롬프트 A, B, C 각각을 MiniMax-M3 로 (가) thinking disabled, max_completion_tokens 32 (나) thinking adaptive, reasoning_split true, max_completion_tokens 4096 으로 보낸다. 호출마다 걸린 시간을 잰다.
    기대: 호출 6건의 prompt_tokens, completion_tokens, reasoning_tokens, cached_tokens, 지연 시간(ms), 최종 점수를 표로 낸다. 공식 단가로 호출당 비용(usd)을 계산식과 함께 계산한다. 추론을 끈 호출과 켠 호출의 비용 비를 적는다.
  F-4 [중요] 같은 요청을 반복했을 때 결과가 같은지를 쉬운 문제 한 번으로만 확인했다.
    재현: 프롬프트 A 를 MiniMax-M3, thinking disabled, temperature 0, seed 42 로 다섯 번 연달아 보낸다. 같은 조건에서 seed 를 빼고 세 번 더 보낸다.
    기대: 여덟 응답의 content 를 나란히 적고 서로 같은지 적는다.
  F-5 [중요] MiniMax-M2.7 과 MiniMax-M2 를 심판으로 쓸 수 있는 형태를 확인하지 않았다. 지난 탐침에서는 추론 텍스트만 나오고 끊겼다.
    재현: 프롬프트 A 를 MiniMax-M2.7 과 MiniMax-M2 에 각각 temperature 0, reasoning_split true, max_completion_tokens 4096 으로 보낸다.
    기대: 두 응답의 message 전문과 usage 전문, 지연 시간, 최종 점수를 적는다. 점수를 안정적으로 뽑으려면 어떤 필드를 어떻게 읽어야 하는지 적는다.
  F-6 [경미] n 파라미터와 response_format 이 미확인으로 남았다.
    재현: MiniMax-M3, thinking disabled 로 짧은 요청에 (가) n 을 2 로 (나) response_format 의 type 을 json_object 로 각각 넣어 보낸다.
    기대: 응답 전문 또는 오류 전문을 붙이고 지원 여부를 적는다.
  F-7 [경미] 쌍대 비교 형태의 응답을 확인하지 않았다.
    재현: 질문 하나와 답변 두 개(A 의 답변과 B 의 답변)를 주고 더 나은 쪽을 A 또는 B 한 글자로만 답하라는 한국어 프롬프트를 MiniMax-M3, thinking disabled, temperature 0 으로 보낸다. 두 답변의 순서를 바꿔 한 번 더 보낸다.
    기대: 두 응답 전문을 붙이고, 순서를 바꿨을 때 같은 답변을 골랐는지 적는다.

규칙: 지적된 것 외에는 다루지 않는다.

제약:
- 호출은 총 40회 이하. 호출마다 max_completion_tokens 는 위에 적은 값을 넘기지 않는다.
- 키는 환경변수 MINIMAX_API_KEY 를 명령 안에서 참조만 한다. 키 값을 출력하거나 파일에 쓰지 않는다. 결과 파일에 요청을 적을 때 Authorization 헤더는 가린다.
- 한국어 본문은 UTF-8 파일로 만들어 보낸다. 탐침용 파일은 .orca-pod/tmp/minimax-probe/ 아래에 둔다.
- 요청 본문과 응답 본문(JSON)을 호출마다 그대로 붙인다. 실패한 호출도 오류 문구 그대로 붙인다. 응답이 길면 추론 텍스트 부분만 앞뒤 200자씩 남기고 줄여도 되지만, 그 밖의 필드는 줄이지 않는다.
- MiniMax 외의 API 는 호출하지 않는다. 패키지를 설치하지 않는다(curl 또는 이미 설치된 파이썬 표준 라이브러리로 한다).
- git 커밋을 하지 않는다. 제품 파일을 만들거나 고치지 않는다.

소유 범위: .orca-pod/reports/ 와 .orca-pod/tmp/ 아래만 쓴다. 그 밖은 읽기만 한다.

완료 기준:
1. 새 결과 파일에 F-1~F-7 이 모두 있고, 지적마다 요청 본문, 응답 본문, 결론이 있다.
2. F-3 의 표에 호출 6건의 토큰 수, 지연 시간, 호출당 비용이 있다.
3. 결과 파일 앞부분에 다음 네 가지에 대한 한 줄씩의 결론이 있다: logprobs 지원 여부, 점수를 읽을 필드와 방법, 추론을 끈 호출 대비 켠 호출의 비용 비, 같은 요청 반복 시 결과가 같은지.
4. 키 값은 어디에도 없다. 총 호출 수가 적혀 있다.

결과 파일: .orca-pod/reports/R-4b-minimax-probe-followup.md
  결과와 증거를 전부 이 파일에 쓴다. 완료 보고에는 세 문장 요약과 --report-path .orca-pod/reports/R-4b-minimax-probe-followup.md 만 넣는다.

할 수 없을 때: 조건을 바꾸지 말고, 무엇이 왜 안 되는지와 대안을 결과 파일에 적고 --outcome failed 로 보고한다.
