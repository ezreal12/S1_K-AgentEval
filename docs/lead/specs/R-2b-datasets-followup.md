[종류] 수정 (조사 보강)
[위험도] 낮음
(이 명세의 사본: docs/lead/specs/R-2b-datasets-followup.md — 지시문이 잘려 보이면 이 파일을 읽는다)

배경: 네가 방금 낸 .orca-pod/reports/R-2-datasets.md 를 총괄이 읽고 검증했다. 라이선스 태그와 revision 8건은 총괄이 따로 받아 둔 Hugging Face API 값과 일치했다. 그러나 아래 지적은 개발 계획을 세우는 데 막힌다. 이 작업은 그 지적만 보강한다. 원 명세는 docs/lead/specs/R-2-datasets.md 이다. 오늘은 2026-10-12 이다.

대상: 웹 조사만 한다. 제품 코드는 없다.

변경: 아래 지적 F-1~F-6 각각에 대해 근거가 붙은 답이 새 결과 파일에 들어 있으면 끝이다. 기존 결과 파일 R-2-datasets.md 는 고치지 않는다.

지적 목록:
  F-1 [중요] HAE-RAE Bench 라이선스가 틀렸거나 미확인이다. 보고서는 1.0 과 1.1 모두 카드 license 태그가 없다고 적고 1.0 을 FR-07 선정에 넣었다. 그러나 총괄이 2026-10-12 에 https://huggingface.co/api/datasets/HAERAE-HUB/HAE_RAE_BENCH_1.1 을 조회했을 때 license 는 cc-by-nc-nd-4.0 이었다.
    재현: 위 URL 과 https://huggingface.co/api/datasets/HAERAE-HUB/HAE_RAE_BENCH 를 조회해 cardData.license 와 tags 를 본다. 두 저장소의 README 원문(https://huggingface.co/datasets/저장소ID/raw/main/README.md)의 라이선스 문장도 본다.
    기대: 1.0 과 1.1 각각의 정확한 저장소 ID, license 값, gated, sha 를 API 응답 발췌와 함께 적고, 그 결과로 FR-07 선정에서 HAE-RAE 를 유지할지 뺄지 다시 판정한다.
  F-2 [중요] 사람 판정 데이터의 실제 구조와 라이선스가 확인되지 않았다. 대상: HAERAE-HUB/KUDGE, HAERAE-HUB/Korean-Human-Judgements, HAERAE-HUB/K2-Eval, KKACHI-HUB/MM-Eval-ko (그리고 prometheus-eval/MM-Eval 원본).
    재현: 데이터셋마다 다음을 조회한다. (1) https://huggingface.co/api/datasets/저장소ID (license, gated, sha, lastModified) (2) https://datasets-server.huggingface.co/info?dataset=저장소ID (config, split, 행 수, 컬럼 이름과 타입) (3) https://datasets-server.huggingface.co/first-rows?dataset=저장소ID&config=설정이름&split=분할이름 (앞쪽 행) (4) README 원문 (5) 논문의 데이터 공개와 라이선스 문장.
    기대: 데이터셋마다 config 와 split 별 정확한 행 수, 컬럼 이름 전체, 실제 행 2개의 발췌(긴 본문은 앞 200자만), 사람 점수가 판정자별 원점수로 들어 있는지 합의값만 있는지, 한 행이 한국어인지 영어인지, 채점 기준(루브릭) 문구가 데이터에 들어 있는지, 라이선스(카드 태그, README 문장, 논문 문장 순으로 찾고 셋 다 없으면 없음이라고 적는다)를 적는다. 특히 K2-Eval 저장소에 사람 점수가 실제로 들어 있는지, 아니면 지시문만 있고 사람 점수는 KUDGE 에 있는지를 실제 컬럼으로 가린다.
  F-3 [중요] FR-07 추천이 확정 사실 위에 서 있지 않다. 요약 2번 문단은 같은 데이터를 확정 후보이자 탈락으로 적어 서로 모순된다.
    기대: 다음 조건을 모두 만족하는 벤치를 5개 이상 새로 찾아 표로 낸다: 원본 한국어, 객관식 또는 분류형(정답이 하나), 라이선스가 cc-by, cc-by-sa, mit, apache-2.0, cc0 중 하나로 카드에 명시, gated 아님. 지난 보고서의 KoBEST 외에 KorMedMCQA, KBL, HRM8K, CSATQA, KLUE 의 분류 태스크, 그 밖에 네가 찾은 것을 실제 API 로 확인한다. 벤치마다 저장소 ID, license, sha, config, 평가에 쓸 split 의 정확한 행 수(datasets-server 의 info 로 확인), 컬럼 이름, 보기 수, lm-evaluation-harness 에 이미 태스크가 있는지와 그 태스크 이름을 적는다. 그 다음 추천 3종과 예비 2종을 정하고 이유를 적는다. 요약을 모순 없이 다시 쓴다.
  F-4 [경미] 보고서가 KoBEST HellaSwag 의 lm-eval 태스크 이름을 kobest_hallawag 로 적었다. 오타로 보인다.
    재현: https://api.github.com/repos/EleutherAI/lm-evaluation-harness/contents/lm_eval/tasks/kobest 의 파일 목록과 각 YAML 의 task 필드를 본다.
    기대: KoBEST 5개 태스크의 정확한 태스크 이름과, 각 태스크의 train, validation, test 행 수를 datasets-server 의 info 로 확인해 적는다.
  F-5 [경미] ND 라이선스 데이터의 문항 일부를 보고서에 인용하는 문제에 대해 CC FAQ 의 답 원문을 읽지 않았다.
    기대: https://creativecommons.org/faq/ 에서 NoDerivs 와 발췌(excerpt)에 관한 문답 원문을 찾아 인용한다. 찾지 못하면 미확인으로 적는다.
  F-6 [경미] Ko-Chatbot-Arena 의 투표 데이터가 Hugging Face 에 있다는 2차 출처 언급을 확인하지 않았다.
    기대: 실제 저장소가 있는지 Hugging Face 검색 API(https://huggingface.co/api/datasets?search=검색어)로 찾아, 있으면 F-2 와 같은 항목을 적고 없으면 없음이라고 적는다.

규칙: 지적된 것 외에는 다루지 않는다. 지적마다 지난 보고서의 서술과 이번에 확인한 사실을 나란히 적는다.

제약:
- 웹 도구를 실제로 호출한다(webfetch, websearch, 검색 MCP, 또는 bash 의 curl). 기억으로 답하지 않는다.
- 허용 출처: Hugging Face API 와 datasets-server API 와 데이터셋 카드와 README 원문, 공식 GitHub 저장소, arXiv 와 ACL Anthology 원문, creativecommons.org. 2차 출처는 1차에서 찾지 못했을 때만 쓰고 2차라고 표시한다.
- 항목마다 확인 등급을 붙인다: 확인, 부분 확인, 미확인. API 응답은 핵심 부분을 그대로 발췌해 붙인다.
- 찾지 못한 것은 지어내지 않고 미확인으로 적는다.
- 데이터셋 전체를 내려받지 않는다. gated 데이터에 접근 동의를 하지 않는다. 패키지를 설치하지 않는다.
- git 커밋을 하지 않는다. 제품 파일을 만들거나 고치지 않는다.

소유 범위: .orca-pod/reports/ 와 .orca-pod/tmp/ 아래만 쓴다. 그 밖은 읽기만 한다.

완료 기준:
1. 새 결과 파일에 F-1~F-6 이 모두 있고, 지적마다 지난 서술, 이번 확인 사실, API 응답 발췌 또는 원문 인용, 출처 URL, 확인 등급이 있다.
2. F-2 의 데이터셋마다 config 와 split 별 행 수와 컬럼 이름 전체가 datasets-server 응답 발췌와 함께 있다.
3. F-3 의 후보 표에 5개 이상의 벤치가 있고 추천 3종과 예비 2종이 정해져 있다.
4. 결과 파일 끝에 실제로 호출한 웹 도구 기록 목록이 있다. 25건 이상이어야 한다.

결과 파일: .orca-pod/reports/R-2b-datasets-followup.md
  결과와 증거를 전부 이 파일에 쓴다. 완료 보고에는 세 문장 요약과 --report-path .orca-pod/reports/R-2b-datasets-followup.md 만 넣는다.

할 수 없을 때: 조건을 바꾸지 말고, 무엇이 왜 안 되는지와 대안을 결과 파일에 적고 --outcome failed 로 보고한다.
