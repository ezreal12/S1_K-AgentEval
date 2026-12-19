[종류] 조사
[위험도] 낮음
(이 명세의 사본: docs/lead/specs/R-2-datasets.md — 지시문이 잘려 보이면 이 파일을 읽는다)

배경: S1 K-AgentEval은 LLM 심판(judge)의 신뢰도를 먼저 측정하는 한국어 평가 하네스다. 설계 문서는 docs/lead/reference/S1_K-AgentEval/ 에 있다(README.md 5장 보류 목록 H-05, H-06, H-10, H-11 과 DATASET_CARD.md, ADR/ADR-0006-kmmlu-nd-license.md, EVAL_PROTOCOL.md 2장을 먼저 읽는다). 이 작업은 사용할 한국어 벤치마크와 사람 판정 데이터를 웹에서 깊게 조사한다. 오늘은 2026-10-12 이다.

대상: 웹 조사만 한다. 제품 코드는 없다.

변경: 아래 조사 항목 1~7 각각에 대해 근거 인용과 출처 URL이 붙은 답이 결과 파일에 들어 있으면 끝이다.

조사 항목:
1. 한국어 벤치마크의 라이선스와 접근 조건. 각 데이터셋에 대해 Hugging Face 저장소 ID, 카드의 license 값, gated 여부, 현재 revision(sha), config 와 split 이름, 문항 수, 문항 형식(객관식 여부와 보기 수, 정답 필드 이름), 원본 한국어인지 번역인지, 논문을 적는다. Hugging Face API(https://huggingface.co/api/datasets/저장소ID)와 데이터셋 카드 원문을 둘 다 본다.
   - KoBEST (skt/kobest_v1) 5개 태스크 각각
   - KMMLU (HAERAE-HUB/KMMLU)
   - KMMLU-Pro, KMMLU-Redux (LGAI-EXAONE)
   - KoBALT (snunlp/KoBALT-700)
   - Ko-LongRAG, KoMT-Bench (LGAI-EXAONE), Ko-LongBench
   - CLIcK, HAE-RAE Bench, KorNAT, K2-Eval 등 그 밖의 원본 한국어 객관식 벤치(이름은 예시이므로 실제 저장소부터 확인한다)
2. lm-evaluation-harness(EleutherAI)에 이미 들어 있는 한국어 태스크. 저장소의 lm_eval/tasks 디렉토리에서 한국어 관련 디렉토리 이름과 태스크 이름을 찾아 적는다(kobest, kmmlu, haerae, click, kormedmcqa 등). 설계 요구 FR-07 은 한국어 벤치 3종 이상을 커스텀 태스크로 등록하는 것이므로, 기본 탑재된 것과 아닌 것을 구분한다.
3. FR-07 선정. 기준은 (가) 라이선스상 태스크 설정 코드를 공개 저장소에 올릴 수 있다 (나) 원본 한국어다 (다) 객관식이라 McNemar 검정과 항목별 일치율을 적용할 수 있다. 이 기준으로 3종 이상을 추천하고, 탈락시킨 후보는 이유를 적는다.
4. 라이선스 해석. CC BY-ND, CC BY-NC, CC BY-NC-ND, CC BY-SA 데이터에 대해 다음이 허용되는지 Creative Commons 공식 문서(FAQ, 라이선스 본문)의 원문 근거로 답한다: 원본을 허브에서 그대로 불러와 평가에 쓰는 것, 점수와 집계를 공개하는 것, 프롬프트 템플릿이 들어 있는 태스크 설정 파일을 공개하는 것, 문항 몇 개를 보고서에 예시로 인용하는 것, 모델 응답과 채점 결과가 붙은 항목별 로그를 공개하는 것. 비상업 조건이 개인 포트폴리오 공개에 주는 영향에 대해 CC 공식 입장이 있으면 인용한다. 법률 자문이 아니라는 점을 명시한다.
5. Ko-IFEval 의 공개 여부와 그 밖의 한국어 지시 이행 벤치(H-10).
6. 한국어 LLM-as-judge 메타평가용 사람 판정 공개 데이터(H-11). 사람이 한국어 모델 응답에 점수(Likert)나 선호(pairwise)를 매긴 공개 데이터를 찾는다. 후보 이름(총괄의 기억이므로 존재 여부부터 확인한다): KUDGE, MM-Eval 의 한국어 부분, K2-Eval 의 사람 평가, M-Prometheus 평가셋의 한국어 부분, 한국어가 포함된 다국어 심판 벤치, 한국어 요약이나 번역의 사람 평가 데이터(WMT MQM 의 한국어 방향 등). 각각 저장소 ID, 라이선스, 규모, 판정 형식, 항목당 판정자 수, 판정자 간 일치도 보고값, 원본 한국어 여부, 절대 점수 항목(T1)과 쌍대 항목(T2) 중 어디에 쓸 수 있는지를 적는다. 또한 2025~2026년 논문 중 한국어 LLM 심판과 사람의 일치도(kappa 등)를 보고한 것을 찾아 수치와 함께 적는다.
7. 결론 두 가지. (가) 설계 문서의 주장 '한국어 LLM-as-judge 정렬 공개 데이터 0건'이 지금도 유효한가. 근거와 함께 유효, 부분 유효, 무효 중 하나로 답한다. (나) 사람 판정을 새로 만들지 않고 공개 데이터만으로 심판과 사람의 일치도(Cohen kappa, Krippendorff alpha)를 측정할 수 있는가. 가능하다면 어떤 데이터의 어떤 부분으로, 몇 항목까지 가능한가.

제약:
- 웹 도구를 실제로 호출한다(webfetch, websearch, 검색 MCP, 또는 bash 의 curl). 기억으로 답하지 않는다. 호출하지 않고 쓴 내용은 근거 없음으로 표시한다.
- 허용 출처: 1차 출처를 우선한다. Hugging Face 데이터셋 카드와 Hugging Face API 응답, 공식 GitHub 저장소, arXiv 와 ACL Anthology 원문, creativecommons.org. 1차 출처에서 링크된 페이지도 허용한다. 2차 출처는 1차에서 찾지 못했을 때만 쓰고 2차라고 표시한다.
- 항목마다 확인 등급을 붙인다: 확인(1차 출처 원문을 직접 읽음), 부분 확인, 미확인.
- 찾지 못한 것은 지어내지 않고 미확인으로 적는다. 어디를 찾아봤는지도 적는다.
- 데이터셋 전체를 내려받지 않는다(카드, API 메타데이터, 뷰어의 앞쪽 몇 행 확인까지만). 패키지를 설치하지 않는다. gated 데이터에 접근 동의를 하지 않는다.
- git 커밋을 하지 않는다. 제품 파일을 만들거나 고치지 않는다.

소유 범위: .orca-pod/reports/ 와 .orca-pod/tmp/ 아래만 쓴다. 그 밖은 읽기만 한다.

완료 기준:
1. 결과 파일에 조사 항목 1~7 이 모두 있고, 데이터셋마다 표 한 행과 출처 URL, 확인 등급이 있다.
2. 결과 파일 끝에 실제로 호출한 웹 도구 기록 목록이 있다(도구 이름, URL 또는 검색어, 얻은 것 한 줄). 25건 이상이어야 한다.
3. 결과 파일 앞부분에 열 줄 이내 요약과 미확인 항목 목록이 있다.

결과 파일: .orca-pod/reports/R-2-datasets.md
  결과와 증거를 전부 이 파일에 쓴다. 완료 보고에는 세 문장 요약과 --report-path .orca-pod/reports/R-2-datasets.md 만 넣는다.

할 수 없을 때: 조건을 바꾸지 말고, 무엇이 왜 안 되는지와 대안을 결과 파일에 적고 --outcome failed 로 보고한다. 웹 도구가 전혀 동작하지 않으면 기억으로 채우지 말고 그 사실과 오류 문구를 적어 failed 로 보고한다.
