# 작업 장부

총괄이 내린 모든 판정과 그 근거를 여기에 남긴다. 기록이 없는 판정은 없는 것으로 본다.

## 현재 상태

- **2026-10-12 16:55 KST 무렵 일시 중단 (사용자 지시).** 재개 절차는 `HANDOVER_2026-10-12.md` 3장. 개발 계획은 승인됐고(plan.md), T-0(dev 브랜치·골격)까지 통과했다. 다음은 웨이브 1(T-1, T-2) 명세 작성과 배치. 마지막 커밋 작업 T-0b 의 판정이 아직 장부에 없다 — 재개 시 맨 먼저 기록한다.
- (아래는 조사 웨이브 종료 시점의 기록)
- 마지막 갱신: 2026-10-12 (조사 웨이브 완료, 개발 계획 상신)
- 진행 중인 Run: `run_<id>` (S1 K-AgentEval: 착수 전 웹 조사 후 개발·검증). 배치 8건 모두 succeeded(`worker-list --run` 출력 기준). 읽지 않은 메시지 0건(`check --peek` 출력 기준). `--terminal-state reclaimable` 0건.
- 열린 채 남은 터미널: R-3 워커 term_<id> (Orca 가 user_takeover·external_terminal 로 retained 처리 — 총괄이 강제로 닫지 않음).
- 작업 폴더 상태: 브랜치 `main`. 커밋되지 않은 것 — `.gitignore` 수정(세션 시작 전부터), `HANDOFF.md`(미추적, 세션 시작 전부터), `.claude/settings.json`·`.claude/hooks/lead-edit-guard.mjs`·`.claude/hooks/guard-check.mjs`(세션 중 15:03~15:06 에 수정됨, 총괄이 한 일 아님 — 환경 기록 참조), `docs/lead/` 아래 reference·specs·plan·ledger·decisions(총괄 작성). 조사 결과는 `.orca-pod/reports/`(gitignore).
- 다음 할 일: **사용자 승인 대기** — `plan.md` 2단계의 Q1~Q4 결정과 개발 계획 확정. 승인되면 `project-checks.md` 를 채우고 T-1·T-2 명세를 써서 웨이브 1을 배치한다.

## 환경 기록

워커 작업이 아닌 환경 변경(도구 설치, 설정 변경, 가드나 권한 조정)을 적는다. 누가 했는지, 무엇을 직접 확인했는지, 무엇이 미확인인지 구분한다.

### 2026-10-12 가드 파일이 세션 중에 바뀜 (총괄이 한 일 아님)
- 경위: 조사 웨이브 종료 후 `git status` 에서 `.claude/settings.json`, `.claude/hooks/lead-edit-guard.mjs`, `.claude/hooks/guard-check.mjs` 가 수정됨으로 나옴. 총괄은 이 파일들을 건드리지 않았다.
- 직접 확인한 것(`git diff`, 파일 수정 시각): 15:03~15:06 KST 에 수정됨. settings.json 의 PreToolUse matcher 에 `WebSearch|WebFetch|Task|Skill|mcp__*` 추가. 가드에 총괄의 WebSearch·WebFetch 차단, Task 는 statusline-setup 만 허용, Skill 은 orca-cli·orchestration 만 허용, mcp__ 도구 차단이 추가됨.
- 미확인: 누가 수정했는지. 시점이 사용자의 "직접 수행하지 말고 orca 를 이용" 지시 직후이고 내용이 그 지시와 같아 사용자가 한 것으로 추정하나 확인하지 못함. 워커는 `opencode.json` 에서 `.claude/**` 편집이 deny 다.
- 조치: 사용자에게 보고. 총괄은 바뀐 규칙을 따른다.

### 2026-10-12 로컬 실행 환경 확인 (총괄, 읽기 전용 명령)
- 경위: 개발 계획 수립 전 환경 조사.
- 직접 확인한 것: 개발 PC의 하드웨어·설치 도구 버전·디스크 여유는 설계 문서의 대상 장비 전제와 달랐다. 환경변수 이름 `MINIMAX_API_KEY` 존재(값은 읽지 않음).
- 영향: 설계 문서 BASELINE 1장·NFR-01·NFR-06의 전제와 다르다. 사용자에게 올릴 사항 (plan.md 2단계).

### 2026-10-12 설계 문서 사본 배치 (총괄)
- 경위: 설계 문서 원본이 저장소 밖에 있고 워커는 저장소 밖을 읽지 못한다(`opencode.json`의 `external_directory: deny`).
- 한 일: S1 문서 10개 + ADR 6개 + `projects/README.md`를 `docs/lead/reference/`에 복사(`cp`). 원본은 수정하지 않음.
- 직접 확인한 것: 복사된 파일 19개 목록(`find docs/lead/reference -type f`).
- 미확인: 없음.

### 2026-10-12 총괄이 직접 조회한 웹 값 (사용자 지시로 중단됨 — 워커 결과 대조용으로만 보관)
- 경위: 처음에 총괄이 직접 웹 조사를 시작했다가 사용자가 "직접 수행하지 말고 orca를 이용"하라고 지시해 중단했다. 중단 전에 받은 값은 아래와 같다. **조사 결과로 쓰지 않고, 워커 보고를 대조하는 데만 쓴다.**
- PyPI JSON (2026-10-12 조회): lm-eval 0.4.13 (2026-08-31) · deepeval 4.2.8 (2026-10-02) · langfuse 4.17.0 (2026-10-05) · opik 2.2.96 (2026-10-09) · ragas 0.4.3 (2026-01-13) · inspect-ai 0.3.278 (2026-10-09) · openai 3.29.0 · krippendorff 0.9.0 (GPL-3.0-or-later) · statsmodels 0.15.0 · scipy 1.18.1 · opentelemetry-sdk 1.45.1 · pytest 9.1.1 · ruff 0.17.0.
- Hugging Face API의 license 태그 (2026-10-12 조회): skt/kobest_v1 cc-by-sa-4.0 (gated 아님) · LGAI-EXAONE/KMMLU-Pro cc-by-nc-nd-4.0 (gated auto) · LGAI-EXAONE/KMMLU-Redux cc-by-nc-nd-4.0 (gated auto) · snunlp/KoBALT-700 cc-by-nc-4.0 · LGAI-EXAONE/Ko-LongRAG cc-by-nc-4.0 · LGAI-EXAONE/KoMT-Bench lgpl-3.0 · HAERAE-HUB/KMMLU cc-by-nd-4.0 · HAERAE-HUB/HAE_RAE_BENCH_1.1 cc-by-nc-nd-4.0 · EunsuKim/CLIcK 라이선스 태그 없음.
- 미확인: 위 외의 모든 보류 항목.

## 작업 기록

### T-0b 환경 파일과 문서 최종 커밋 (일시 중단용)
- 종류 / 위험도: 통합 / 낮음
- Orca: run run_<id>, T-0 워커 터미널 term_<id> 재사용. task·dispatch ID 는 이 장부를 커밋에 넣어야 해서 여기에 적지 못했다 — `orca orchestration worker-list --run run_<id> --json` 의 맨 위 행.
- 워커: opencode, 작업 폴더 현재 워크트리(dev)
- 명세 요약: `docs/lead/specs/T-0b-final-commit.md`. 사용자 지시 두 가지를 실행 — (1) 지금까지의 작업을 전부 커밋 (2) 다른 PC 에서 clone 해 같은 방식으로 작업할 수 있게 환경·스킬·훅·규칙 파일을 git 에 포함. `.gitignore` 에서 `.claude/skills/` 와 `skills-lock.json` 줄을 빼고, `.claude/` 의 수정 3개와 스킬 2개, `skills-lock.json`, `docs/lead/` 전체를 dev 에 커밋. 결과 파일 `.orca-pod/reports/T-0b-final-commit.md`.
- 검증: **이 항목은 지시 시점에 쓴 것이다.** 총괄은 커밋을 검증한 결과를 채팅으로 사용자에게 보고했고, 작업 폴더를 깨끗하게 두려고 그 뒤에는 이 장부를 고치지 않았다.
- 판정: 미기록 — **재개하는 세션이 `git status --short`(비어 있어야 함), `git log --oneline -3 dev`, `git ls-files .claude skills-lock.json` 으로 확인해 여기에 적는다.**

### T-0 dev 브랜치와 프로젝트 골격
- 종류 / 위험도: 통합 + 구현 / 보통
- Orca: run run_<id>, task task_<id>, dispatch ctx_<id>
- 워커: opencode, 작업 폴더 현재 워크트리, 터미널 term_<id>
- 명세 요약: `docs/lead/specs/T-0-skeleton.md`. main 에서 dev 를 만들고 docs/lead·HANDOFF.md 커밋, uv 프로젝트 골격과 의존성 전체 커밋. 결과 파일 `.orca-pod/reports/T-0-skeleton.md`(사본 `docs/lead/reference/reports/T-0-skeleton.md`).
- 검증:
  - 0 보고 확인: 완료 보고 msg_<id> 의 task·dispatch ID 일치. 결과 파일 있음. `git show --stat 4c8afeb` 의 파일 6개(.gitignore, pyproject.toml, src/kagenteval/__init__.py, py.typed, tests/test_smoke.py, uv.lock)가 소유 범위와 일치. 결과 파일 본문은 총괄이 읽지 않음(요약과 git 으로 대조).
  - 1 자동 검사(총괄 직접 실행, dev 의 4c8afeb): `uv sync --frozen --all-extras` exit 0 (132 packages), `uv run pytest -q` 1 passed, `uv run ruff check .` All checks passed, `uv run ruff format --check .` 4 files already formatted, `uv run mypy src` Success.
  - 2 명세 대조(간략): 기준 1 — `git branch --show-current` = dev, `git log --oneline main..dev` 2건(a6d6d14, 4c8afeb). 기준 2 — `git status --short` 에 .claude 3개만. 기준 3 — runs/·.venv/·.orca-pod/ 추적 0건, docs/lead/reference 28개(research 8개) 추적. 기준 4~6 — 위 자동 검사. 기준 7·8 — 워커 보고값(lm-eval 0.4.13, deepeval 4.2.8, httpx 0.28.1, pydantic 2.14.1, datasets 5.0.1, opentelemetry-sdk 1.45.1, scipy 1.18.1, statsmodels 0.15.0, scikit-learn 1.9.1)을 총괄이 따로 실행해 보지는 않음.
  - 3 동작 확인: 해당 없음(골격). pytest 실행으로 갈음.
  - 5 통합 후 검증: dev 에 직접 커밋한 작업이라 1단계가 곧 통합 후 검증.
- 지적 목록:
  - F-1 [경미] 개발 의존성을 명세의 "개발 의존성 그룹"이 아니라 optional-dependencies 의 dev extra 로 넣음. `--all-extras` 로 설치되어 검사는 통과 / 상태: 보류
  - F-2 [경미] pyproject 의 license 를 워커 판단으로 Proprietary 로 넣음(명세에 없던 값). 공개 포트폴리오면 바꿔야 함 — 사용자 결정 사항으로 인수인계 문서에 올림 / 상태: 보류
  - F-3 [경미] ruff extend-exclude 에 docs 와 HANDOFF.md 를 넣음(명세에 없던 조정, 워커가 보고함). 해가 없어 수용 / 상태: 기각(수용)
- 라운드: 0
- 판정: 통과 (2026-10-12)
- 근거: 완료 기준 1~6 을 총괄이 직접 실행해 확인했다.
- 남은 문제: F-1, F-2.

### R-1 로컬 심판 모델·llama.cpp 서빙·로컬 실행 가능성 조사
- 종류 / 위험도: 조사 / 낮음
- Orca: run run_<id>, task task_<id>, dispatch ctx_<id>
- 워커: opencode, 작업 폴더 현재 워크트리(main), 터미널 term_<id>
- 명세 요약: `docs/lead/specs/R-1-local-judge.md`. H-02·H-03·H-04. 결과 파일 `.orca-pod/reports/R-1-local-judge.md`.
- 검증:
  - 0 보고 확인: 완료 보고 msg_<id> 의 task·dispatch ID 일치. 결과 파일 있음(600줄). 항목 1~7 모두 있음, 웹 호출 기록 45건(워커 기재).
  - 1 자동 검사: 해당 없음(조사).
  - 2 명세 대조: 0장 요약·1a~1f·2.1~2.4·3.8·4a~4d·5·6·7 을 직접 읽음. 2.3 일부와 3.1~3.7, 부록 A 는 읽지 않음(미확인).
- 지적 목록:
  - F-1 [중요] 1c·7-5 가 "llama.cpp /v1/chat/completions 는 OpenAI 방식 logprobs·top_logprobs 요청을 받지 않는다"를 확인 등급으로 적었으나, 워커가 `.orca-pod/tmp/` 에 받은 소스 6개에는 README 외에 logprobs 문자열이 없고(총괄이 Grep 으로 확인), 인용한 server-task.cpp 와 파싱 코드가 있을 법한 server-common.cpp 는 받은 목록에 없음 / 재현: `.orca-pod/tmp` 에서 top_logprobs 검색 → server_readme.md 4줄뿐 / 상태: 열림 (R-1b)
  - F-2 [경미] 4a 의 3B 속도는 1B 실측에서 환산한 추정인데 4c 에서 확인 등급 계산에 씀 / 상태: 열림 (R-1b)
  - F-3 [경미] kanana·HCX SEED·Midm·JudgeLRM 의 GGUF 배포본 미확인 / 상태: 열림 (R-1b)
- 라운드: 1회차 진행 중 — 후속 task task_<id>, dispatch ctx_<id> (같은 터미널 재사용), 명세 `docs/lead/specs/R-1b-local-judge-followup.md`, 결과 파일 `.orca-pod/reports/R-1b-local-judge-followup.md`
- 라운드 1 결과 (R-1b, 완료 보고 msg_<id>, task·dispatch ID 일치, 결과 파일 `.orca-pod/reports/R-1b-local-judge-followup.md`):
  - F-1 해결 확인 — 워커가 지난 결론이 틀렸다고 정정. 총괄이 `.orca-pod/tmp/llamacpp-server/server-common.cpp` 1457~1463행을 Grep 으로 직접 확인: logprobs 가 true 면 `llama_params["n_probs"] = json_value(body, "top_logprobs", 20)`, logprobs 없이 top_logprobs 만 있으면 오류. `test_chat_completion.py` 385~440행의 테스트가 logprobs=True, top_logprobs=10 요청을 검증. → **llama.cpp /v1/chat/completions 는 OpenAI 방식 logprobs·top_logprobs 를 지원한다.**
  - F-2 수정됨(본문 미확인) — 워커 요약: 3B 속도를 7~15 tok/s 추정으로 강등, 600건 직렬 약 9.1시간으로 정정. 결과 파일의 해당 부분은 총괄이 읽지 않음.
  - F-3 수정됨(본문 미확인) — 워커 요약: kanana 1.5 2.1B, HCX SEED 1.5B, Midm 2.0 Mini, JudgeLRM-7B 의 GGUF 확인, HCX SEED 3B 텍스트 GGUF 는 없음.
- 판정: 통과 (2026-10-12) — 조사 결과로 수용. 워커 ctx_<id> 해제(released).
- 근거: 차단·중요 지적(F-1)을 총괄이 소스 줄 단위로 직접 확인했다. F-2·F-3 은 경미이고 로컬 심판을 채택할 때만 쓰이므로 보류로 둔다.
- 남은 문제: 로컬 심판을 채택하면 F-2·F-3 본문과 R-1 의 3.1~3.7 을 다시 읽고 실측으로 대체할 것. **교훈: 워커가 "확인" 등급으로 적은 결론도 틀릴 수 있다(이번 건은 전체를 찾지 않고 없다고 결론).**
- (1회차 판정 기록) 수정 (2026-10-12)
- 근거: F-1 은 로컬 심판을 쓸 경우 FR-06 설계를 가르는 사실인데 근거가 불완전하다.
- 참고(워커 주장, 총괄 미검증): M-Prometheus 는 학습 6개 언어에 한국어 없음·평가에는 포함, 라이선스 태그 other. EXAONE 3.5 는 NC. kanana 1.5(Apache-2.0)·Midm 2.0 Mini(MIT)·Qwen3-4B(Apache-2.0)·Phi-4-mini(MIT) 가 패널 후보. CPU 기준 7B Q4_K_M 약 11 tok/s(같은 급 CPU 실측 인용). HHEM-2.1-Open 은 한국어 미지원.

### R-2 한국어 벤치 라이선스·사람 판정 공개 데이터 조사
- 종류 / 위험도: 조사 / 낮음
- Orca: run run_<id>, task task_<id>, dispatch ctx_<id>
- 워커: opencode, 작업 폴더 현재 워크트리(main), 터미널 term_<id>
- 명세 요약: `docs/lead/specs/R-2-datasets.md`. H-05·H-06·H-10·H-11. 결과 파일 `.orca-pod/reports/R-2-datasets.md`.
- 검증:
  - 0 보고 확인: 완료 보고 msg_<id> 의 task·dispatch ID 일치. 결과 파일 있음(324줄). 항목 1~7 모두 있음, 웹 호출 기록 51건(워커 기재).
  - 1 자동 검사: 해당 없음(조사).
  - 2 명세 대조: 파일 전체를 직접 읽음. 총괄이 따로 받아 둔 HF API 값(환경 기록 참조)과 대조 — license 태그·sha 앞자리 8건(kobest, KMMLU, KMMLU-Pro, KMMLU-Redux, KoBALT, Ko-LongRAG, KoMT-Bench, CLIcK) 일치. HAE_RAE_BENCH_1.1 은 불일치.
- 지적 목록:
  - F-1 [중요] HAE-RAE Bench 1.1 의 license 를 "태그 없음 / Proprietary"로 적고 1.0 을 FR-07 선정에 넣음. 총괄 직접 조회값은 cc-by-nc-nd-4.0 / 재현: HF API `datasets/HAERAE-HUB/HAE_RAE_BENCH_1.1` 의 cardData.license / 상태: 열림 (R-2b)
  - F-2 [중요] 사람 판정 데이터(KUDGE, Korean-Human-Judgements, K2-Eval, MM-Eval-ko)의 실제 config·split·컬럼·행 수·라이선스가 미확인. K2-Eval 저장소에 사람 점수가 실제로 있는지 불명 / 상태: 열림 (R-2b)
  - F-3 [중요] FR-07 추천이 미확인 사실 위에 서 있고 요약 2번 문단이 자기모순 / 상태: 열림 (R-2b)
  - F-4 [경미] lm-eval 태스크 이름을 kobest_hallawag 로 적음(오타 추정), KoBEST split 별 행 수 미확인 / 상태: 열림 (R-2b)
  - F-5 [경미] ND 데이터 문항 인용에 대한 CC FAQ 답 원문 미확인 / 상태: 열림 (R-2b)
  - F-6 [경미] Ko-Chatbot-Arena 투표 데이터 저장소 미확인 / 상태: 열림 (R-2b)
- 라운드: 1회차 진행 중 — 후속 task task_<id>, dispatch ctx_<id> (같은 터미널 재사용), 명세 `docs/lead/specs/R-2b-datasets-followup.md`, 결과 파일 `.orca-pod/reports/R-2b-datasets-followup.md`
- 라운드 1 결과 (R-2b, 완료 보고 msg_<id>, task·dispatch ID 일치, 결과 파일 `.orca-pod/reports/R-2b-datasets-followup.md` 546줄, F-1~F-3 본문을 총괄이 직접 읽음, F-4~F-6 은 제목과 워커 요약만 봄):
  - F-1 해결 확인 — HAE_RAE_BENCH_1.1 은 cc-by-nc-nd-4.0 + 접근 신청 폼(sha b480e81024, 총괄 직접 조회값과 일치), 1.0 은 license 키 없음. FR-07 추천에서 제외.
  - F-2 해결 확인(API 응답 발췌 근거, 총괄 독립 검증은 안 함) — **KUDGE**(HAERAE-HUB/KUDGE, sha 7168dc84, gated 아님, license 표기 없음): config `Human Annotations` test 2,880행(instruction, response, model, score1, time1, score2, time2), `Pointwise` test 2,506행(score1, score2, final_score, judge_query=루브릭 포함), `Pairwise` test 818행(chosen/rejected, winner). **Korean-Human-Judgements**: train 694행(instruction, response_a, response_b, decision), license 표기 없음, README 에 평가 전용·학습 금지. **K2-Eval**(mit): 사람 점수 컬럼 없음(점수는 KUDGE 에 있음). **MM-Eval-ko**: test 280행 쌍대, license 표기 없음(원본 prometheus-eval/MM-Eval 은 cc-by-sa-4.0).
  - F-3 해결 확인(같은 조건) — FR-07 추천 3종: **KoBEST**(skt/kobest_v1, cc-by-sa-4.0, lm-eval 기본 탑재), **KoGEM**(Poppo/KoGEM, cc-by-4.0, benchmark/test 1,524행, lm-eval 미탑재), **KLUE-YNAT**(klue/klue ynat, cc-by-sa-4.0, validation 9,107행, 7분류, lm-eval 미탑재). 예비: KMMLU(cc-by-nd-4.0), HAE-RAE 1.0(license 없음). 탈락: KorMedMCQA(카드 cc-by-nc-2.0), KBL(cc-by-nc-4.0), Belebele(번역).
  - F-4 수정됨 — 태스크 이름 kobest_hellaswag 로 정정, KoBEST split 별 행 수 표(boolq test 1,404 / copa 1,000 / hellaswag 500 / sentineg 397 / wic 1,260 — F-3 표에서 읽음).
  - F-5·F-6 수정됨(본문 미확인).
- 판정: 통과 (2026-10-12) — 조사 결과로 수용. 워커 ctx_<id> 해제(released).
- 근거: 중요 지적 3건이 API 응답 발췌와 함께 해소됐고, 총괄이 따로 가진 값과 겹치는 부분은 모두 일치한다.
- 남은 문제: KoGEM·KLUE·KUDGE 의 행 수와 컬럼은 총괄이 독립 검증하지 않았다 — 개발 단계에서 데이터 로더가 실제로 불러올 때 대조한다. KUDGE·Korean-Human-Judgements 는 라이선스 표기가 없어 재배포하지 않고 허브에서 불러와 평가에만 쓰는 방식이어야 한다(사용자에게 알릴 것).
- (1회차 판정 기록) 수정 (2026-10-12)
- 근거: 사람 판정 공개 데이터의 구조와 라이선스는 D-01(사람 판정 수집 방법) 선택지를 가르는 사실인데 미확인이다.
- 참고(워커 주장, 일부만 총괄 검증): 한국어 judge 메타평가 공개 데이터 존재 — KUDGE(Pointwise 2,506 / Pairwise 818, 판정자 2명, arXiv 2409.11239), Korean-Human-Judgements(694), MM-Eval-ko(280). 설계 문서의 "0건" 주장은 부분 유효. Ko-IFEval 계열 공개됨(SNU_Ko-IFEval Apache-2.0 등). lm-eval 기본 탑재 한국어 태스크 디렉토리: click, haerae, hrm8k, kbl, kmmlu, kobest, kormedmcqa, csatqa.

### R-3 평가 도구·OTel GenAI 표준·지표 원 정의·통계 조사
- 종류 / 위험도: 조사 / 낮음
- Orca: run run_<id>, task task_<id>, dispatch ctx_<id>
- 워커: opencode, 작업 폴더 현재 워크트리(main), 터미널 term_<id>
- 명세 요약: `docs/lead/specs/R-3-tooling.md`. H-07·H-08·H-09·H-12. 결과 파일 `.orca-pod/reports/R-3-tooling.md`.
- 검증:
  - 0 보고 확인: 완료 보고 msg_<id> 의 task·dispatch ID 일치. 결과 파일 있음(474줄). 항목 1~9 제목 모두 있음.
  - 1 자동 검사: 해당 없음(조사).
  - 2 명세 대조: 요약·어긋남 목록·1.a~1.d·2.c~2.e·7·8·9 를 직접 읽음. 2.a·2.b·3·4·5·6 본문과 부록은 읽지 않음(미확인). 총괄이 따로 받아 둔 PyPI 값과 대조 — lm-eval 0.4.13, deepeval 4.2.8, inspect-ai 0.3.278, ragas 0.4.3, langfuse 4.17.0, opik 2.2.96, statsmodels 0.15.0, scipy 1.18.1, krippendorff 0.9.0(GPL-3.0) 일치.
- 지적 목록:
  - F-1 [중요] Shi et al. 세 지표의 수식을 본문에서 인용하지 않음(초록만) — 완료 기준 1 미충족 / 상태: 열림 (R-3b)
  - F-2 [중요] PoLL 집계 방식 본문 인용 없음 / 상태: 열림 (R-3b)
  - F-3 [중요] G-Eval 가중 점수 식 본문 인용 없음 / 상태: 열림 (R-3b)
  - F-4 [경미] 캐스케이드 학술 근거와 70~85% 수치의 출처 미발견 / 상태: 열림 (R-3b)
  - F-5 [경미] Correctness Agreement 논문의 다른 지표·공식 구현 저장소 미확인 / 상태: 열림 (R-3b)
- 라운드: 1회차 진행 중 — 후속 task task_<id>, dispatch ctx_<id> (같은 터미널 재사용), 명세 `docs/lead/specs/R-3b-tooling-followup.md`, 결과 파일 `.orca-pod/reports/R-3b-tooling-followup.md`
- 라운드 1 결과 (R-3b, 완료 보고 msg_<id>, task·dispatch ID 일치, 결과 파일 `.orca-pod/reports/R-3b-tooling-followup.md` 273줄, F-1~F-4 본문을 총괄이 직접 읽음, F-5 는 제목과 워커 요약만 봄):
  - F-1 해결 확인 — Shi et al. v9 HTML 2.2절·2.3절 인용. RS = (1/N) Σ_j (1/n_j) max_k |C_k^j| (질의별 최빈 선택 비율의 평균). PC = (1/n) Σ_j 1[(순서를 바꾼 판정 열이 일관 집합 V 에 속함)]. PF = (PF_raw − S_min) / (S_max − S_min) × 2 − 1, PF_raw = (rcn × irr) − (pcn × ipr), 범위 −1(전부 primacy)~0(공정)~+1(전부 recency). quality gap δ_q = |owr − 1/p|, owr = (1/n)[C_w + (1/p)(C_t + C_I)]. 동점은 3지선다 모드의 C.
  - F-2 해결 확인 — PoLL 은 3개 계열(Command R, Haiku, GPT-3.5), 이진 판정은 max voting, 1~5 점수는 average pooling. κ 해석: 0.8 초과 강함, 0.6 초과 보통. 비용 7~8배 저렴.
  - F-3 해결 확인 — G-Eval score = Σ p(s_i) × s_i. 토큰 확률을 주지 않는 모델(GPT-4)은 n=20, temperature=1, top_p=1 로 20회 표본을 뽑아 확률을 추정.
  - F-4 해결 확인 — 심판 캐스케이드의 학술 근거: Jung et al., Trust or Escalate (arXiv 2407.18370, ICLR 2025), GPT-4 단독 대비 78.5%(강한 캐스케이드)·87.4%(약한 캐스케이드) 절감 보고. 설계 문서의 70~85% 와 정확히 같은 수치의 출처는 끝내 없음.
  - F-5 수정됨(본문 미확인) — 워커 요약: Correctness Agreement 논문의 공식 구현 저장소 없음.
- 판정: 통과 (2026-10-12) — 조사 결과로 수용.
- 근거: 중요 지적 3건이 논문 본문 인용과 위치로 해소됐다. 수식은 워커 인용을 총괄이 읽은 것이며 원 논문을 총괄이 직접 열어 대조하지는 않았다(미확인) — 구현 작업의 단위 테스트에서 논문의 해석 문장(PF 의 −1, 0, +1 조건 등)을 경계 사례로 검증한다.
- 워커 터미널: R-3 원 배치 ctx_<id> 와 후속 ctx_<id> 모두 `worker-release` 가 retained 를 반환(사유 각각 user_takeover, external_terminal). 터미널 term_<id> 가 열린 채 남음. Orca 지침상 강제로 닫지 않음. `worker-list --terminal-state reclaimable` 은 0건.
- (1회차 판정 기록) 수정 (2026-10-12)
- 근거: 지표 정의는 구현할 계산식이 된다. EVAL_PROTOCOL 6장도 preference fairness 를 "착수 시 원 정의로 교체"로 남겨 두었다.
- 참고(워커 주장, 일부만 총괄 검증): lm-eval 의 chat completions 모델 타입은 generate_until 만 지원(객관식 loglikelihood 불가) → 객관식은 정답 글자 생성·추출 방식으로 태스크를 써야 함. lm-eval 은 `header` model_arg 로 임의 헤더 전달 가능. DeepEval GEval 의 logprob 가중은 응답에 logprobs.content 가 있어야 동작. OTel GenAI semconv 는 전부 Development 등급이고 추론 지표 이름이 gen_ai.client.inference.duration 으로 바뀜(2026-10-06 커밋). Correctness Agreement(arXiv 2607.08734) 정의 1 = 두 모델이 모두 정답인 항목의 비율. Docker 없는 Windows 대안: otelcol·jaeger 의 Windows 바이너리, 파일 exporter.

### R-4 상용 API 심판 모델·단가·logprobs·캐싱 조사
- 종류 / 위험도: 조사 / 낮음
- Orca: run run_<id>, task task_<id>, dispatch ctx_<id>, 터미널 term_<id>
  - 첫 task task_<id> 는 배치 전에 취소(status failed, result cancelled) — 사용자 결정 D-2(MiniMax M3) 반영해 명세를 다시 씀.
- 명세 요약: `docs/lead/specs/R-4-api-judge.md` (MiniMax M3 API 중심 + 탐침 호출 12회 이하, D-3). H-01·H-02. 결과 파일 `.orca-pod/reports/R-4-api-judge.md`.
- 검증:
  - 0 보고 확인: 완료 보고 msg_<id> 의 task·dispatch ID 일치. 결과 파일 있음(737줄). 항목 1~10 제목 모두 있음. 키 유출 스캔: Bearer/sk-/JWT 패턴 0건, 환경변수 키 값의 정확 일치 검색도 `.orca-pod/` 전체에서 0건(총괄 직접 실행).
  - 1 자동 검사: 해당 없음(조사).
  - 2 명세 대조: 0~5장(요약, 엔드포인트, 모델, 단가, 파라미터, 탐침 응답 전문)을 직접 읽음. 6~12장은 제목만 봄(미확인).
  - 총괄이 탐침 응답 원문에서 직접 확인한 사실: (1) `POST https://api.minimax.io/v1/chat/completions` + 모델 `MiniMax-M3` 가 환경변수 키로 200 OK. (2) `/v1/models` 응답에 MiniMax-M3, M2.7, M2.7-highspeed, M2.5, M2.5-highspeed, M2.1, M2.1-highspeed, M2. (3) logprobs true + top_logprobs 5 를 보내도 M3·M2.7 응답의 choices 에 logprobs 키 없음(단 두 탐침 모두 추론 텍스트 도중 길이 제한으로 끊김). (4) temperature 0 수용. (5) thinking disabled + 한국어 채점 프롬프트 → content 가 "2" 한 글자, completion_tokens 2. (6) thinking 기본(adaptive)에서는 content 에 think 태그와 추론 텍스트가 섞여 나옴. (7) M2 는 thinking disabled 를 보내도 추론 텍스트가 나옴. (8) X-Tenant-ID·X-Request-ID 헤더를 붙여도 200 OK. (9) usage 에 prompt_tokens, completion_tokens, cached_tokens, reasoning_tokens(일부 응답).
  - 워커 주장(공식 페이지 인용, 총괄 미검증): 종량제 단가 M3·M2.7·M2 모두 입력 0.30 / 출력 1.20 usd per 1M tokens(M3 는 상시 50% 할인 표기), 캐시 읽기 0.06(M3·M2.7)·0.03(M2). 한도 M3 200 RPM / 10M TPM. response_format 은 신규 모델 미지원.
- 지적 목록:
  - F-1 [중요] logprobs 미지원 탐침이 추론을 끈 상태에서는 없음 / 상태: 열림 (R-4b)
  - F-2 [중요] 추론 텍스트의 위치(reasoning_split 기본 동작) 부분 확인 / 상태: 열림 (R-4b)
  - F-3 [중요] 추론 on/off 의 토큰·지연·비용 차이 미측정(캐스케이드 절감 여지를 정함) / 상태: 열림 (R-4b)
  - F-4 [중요] 반복 요청의 동일성 확인이 쉬운 문제 1회뿐 / 상태: 열림 (R-4b)
  - F-5 [중요] M2.7·M2 를 심판으로 쓸 응답 형태 미확인 / 상태: 열림 (R-4b)
  - F-6 [경미] n·response_format 미확인 / 상태: 열림 (R-4b)
  - F-7 [경미] 쌍대 비교 응답 형태 미확인 / 상태: 열림 (R-4b)
- 라운드: 1회차 진행 중 — 후속 task task_<id>, dispatch ctx_<id> (같은 터미널 재사용), 명세 `docs/lead/specs/R-4b-minimax-probe-followup.md`(탐침 40회 이하), 결과 파일 `.orca-pod/reports/R-4b-minimax-probe-followup.md`
- 라운드 1 결과 (R-4b, 완료 보고 msg_<id>, task·dispatch ID 일치, 결과 파일 `.orca-pod/reports/R-4b-minimax-probe-followup.md` 1,301줄. 총괄은 보고서의 0장 결론과, 원시 응답 파일 `.orca-pod/tmp/minimax-probe/probes-output.txt` 24건을 직접 파싱한 표로 검증. 키 유출 스캔 0건):
  - F-1 해결 확인 — thinking disabled + logprobs true + top_logprobs 5 에서도 choices 에 logprobs 키 없음. **MiniMax-M3 는 logprobs 미지원 확정.**
  - F-2 해결 확인 — reasoning_split 을 안 넣거나 false 면 content 에 think 태그가 섞임. true 면 reasoning_content 로 분리되고 content 끝에 "점수: N".
  - F-3 해결 확인 — 추론 켬(adaptive): prompt 508~647, completion 503~780(그중 reasoning 400~671), 지연 4.8~17.4초. 추론 끔: completion 32~64 로 제한했더니 대부분 길이 제한에 걸림(프롬프트가 단계 수행을 요구해 설명을 먼저 씀). 점수만 내게 한 쌍대 프롬프트는 completion 1~2 토큰, 지연 약 1초.
  - F-4 해결 확인(결과는 부정적) — temperature 0 + seed 42 로 같은 요청 5회의 content 가 서로 다름. 추론을 켠 프롬프트 A 의 점수도 4회 중 3, 2, 3, 3 으로 한 번 달랐음(F-2-a, F-2-b, F-2-c, F-3-A-adaptive). **MiniMax-M3 는 temperature 0·seed 고정으로도 결정적이지 않다.** 워커 보고서 0장 4번의 "adaptive 에선 점수가 결정론적으로 같았다"는 서술은 자기 데이터(F-2-b 의 2점)와 어긋남 — 채택하지 않음.
  - F-5 해결 확인 — MiniMax-M2.7·M2 도 reasoning_split true 로 content 끝에 "점수: N" 이 나옴. 지연 11~13초. usage 에 reasoning_tokens 없음.
  - F-6 해결 확인 — n=2 는 400 오류("does not support n > 1"). response_format json_object 는 200.
  - F-7 해결 확인 — 쌍대 프롬프트에 A 또는 B 한 글자로 응답. 정방향 A, 역방향 B (1쌍뿐이라 일반화하지 않음).
- 판정: 통과 (2026-10-12) — 조사 결과로 수용. 워커 ctx_<id> 해제(released).
- 근거: 설계를 가르는 사실 전부를 총괄이 원시 응답에서 직접 확인했다.
- 남은 문제: 단가는 워커가 인용한 공식 페이지 값이며 총괄이 직접 열어 보지 않았다(미확인). 이 키가 종량제인지 구독형인지 식별하지 못했다(미확인). 캐시 TTL·최소 길이 미게시.
- (1회차 판정 기록) 수정 (2026-10-12)
- 근거: 설계(FR-06, FR-08, FR-09)를 가르는 사실이라 탐침으로 확정한 뒤 계획을 세운다.
- 설계 영향(총괄 판단, 사용자에게 올릴 것): MiniMax 로는 logprob 가중 점수(FR-06)를 그대로 구현할 수 없다. MiniMax 모델 간 단가가 같아 모델 교체만으로는 캐스케이드 비용 절감(FR-09 KPI 70~85%)이 나오지 않는다.

---

작업마다 아래 양식으로 추가한다. 최신 작업을 위에 둔다.

```text
### T-<번호> <제목>
- 종류 / 위험도:
- Orca: run <runId>, task <taskId>, dispatch <dispatchId>
- 워커: opencode, 작업 폴더 <경로 또는 브랜치>
- 명세 요약:
- 검증:
  - 0 보고 확인: <결과>
  - 1 자동 검사: <실행한 명령과 결과>
  - 2 명세 대조: <완료 기준별 충족 여부와 근거 위치>
  - 3 동작 확인: <실행한 사례와 결과, 또는 "동작 미확인">
  - 4 적대적 검증: <해당 시>
  - 5 통합 후 검증: <해당 시>
- 지적 목록:
  - F-<번호> [심각도] <내용> / 재현: <방법> / 상태: <열림|수정됨(미확인)|해결 확인|기각|보류>
- 라운드: <수정 라운드 횟수와 라운드별 열린 지적 수>
- 판정: <통과|수정|폐기|상신> (<날짜>)
- 근거:
- 남은 문제:
```
