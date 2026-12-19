# 업무 내역 기록 — 2026-10-12

- 작성: 총괄(Claude Code, Opus 5.5)
- 프로젝트: S1 K-AgentEval
- 이 문서는 "무엇을 만들었고, 무엇을 판정했고, 무엇을 결정했는가"의 목록이다. 시간순 경과는 `WORKLOG_2026-10-12.md`, 재개 방법은 `HANDOVER_2026-10-12.md`.

---

## 1. 요청과 처리 결과

| # | 사용자 요청 | 처리 | 상태 |
|---|---|---|---|
| 1 | 프로젝트가 무엇인지 파악해 설명 | 원본 설계 문서를 읽고 요약 보고 | 완료 |
| 2 | 필요한 내용을 웹에서 전부 조사 | Orca 워커 4명 + 보강 4건, 총괄이 전부 검증 | 완료 |
| 3 | 개발을 실제로 시작해 완성까지 | 계획 승인, dev 브랜치와 골격(T-0)까지 | **진행 중** (T-1~T-10 남음) |
| 4 | E2E 검증과 감독을 총괄이 직접 | 조사 8건과 T-0 을 직접 검증. 제품 E2E 는 아직 대상 없음 | 진행 중 |
| 5 | 조사를 직접 하지 말고 Orca 로, 더 깊게 | 즉시 전환. 보강 조사 4건으로 깊이 확보 | 완료 |
| 6 | LLM 은 MiniMax M3 API | 조사·설계·계획에 반영 | 완료 |
| 7 | 일시 중단: 전부 커밋, 인수인계·일지·내역 문서 작성 | 문서 3개 작성, 워커에게 커밋 지시 | 완료 (커밋 결과는 채팅 보고) |
| 8 | 다른 PC 에서 clone 해 같은 방식으로 작업할 수 있게 환경·스킬·훅·규칙도 git 에 포함 | `.gitignore` 에서 스킬 제외를 풀고 `.claude/` 전체·`skills-lock.json` 을 커밋에 포함. 저장소에 넣을 수 없는 것은 인수인계 문서 6장에 준비 방법 기재 | 완료 (원격 push 는 미실시 — 원격 없음) |

## 2. 산출물

### 2-1. 총괄이 작성한 문서 (`docs/lead/`)

| 파일 | 내용 |
|---|---|
| `plan.md` | 목표, 조사 결과가 설계에 준 영향 10건, 승인된 개발 계획(T-1~T-10, 4개 웨이브) |
| `ledger.md` | 환경 기록 4건, 조사 4건(+보강)과 T-0 의 검증·지적·판정 |
| `decisions.md` | 결정 D-1~D-11 |
| `project-checks.md` | 검사 명령 7종 |
| `reference/DESIGN_BRIEF.md` | 구현 공통 계약: 사용자 결정, 환경, MiniMax API 사실, 저장소 구조와 소유, 공유 타입·설정 형식, 지표 정의, 데이터, 도구, 코드·git 규칙 |
| `specs/` 9개 | R-1, R-1b, R-2, R-2b, R-3, R-3b, R-4, R-4b, T-0 (+ 마지막 커밋 작업 T-0b) |
| `HANDOVER_2026-10-12.md` | 인수인계 |
| `WORKLOG_2026-10-12.md` | 업무 일지 |
| `WORK_RECORD_2026-10-12.md` | 이 문서 |

### 2-2. 총괄이 복사해 둔 참조 자료 (`docs/lead/reference/`)

| 경로 | 내용 |
|---|---|
| `S1_K-AgentEval/` 16개 | 원 설계 문서 10개 + ADR 6개의 사본 |
| `research/` 8개 | 조사 워커의 결과 보고서 사본 (원본은 `.orca-pod/reports/`, gitignore) |
| `reports/T-0-skeleton.md` | T-0 워커의 결과 보고서 사본 |

### 2-3. 워커가 만든 것

| 산출물 | 워커 작업 | 위치 |
|---|---|---|
| 조사 보고서 8개 (합계 약 490KB) | R-1~R-4, R-1b~R-4b | `.orca-pod/reports/` (사본은 위 research/) |
| MiniMax 탐침 원시 응답 | R-4b | `.orca-pod/tmp/minimax-probe/` (gitignore) |
| llama.cpp 서버 소스 발췌 | R-1, R-1b | `.orca-pod/tmp/`, `.orca-pod/tmp/llamacpp-server/` (gitignore) |
| dev 브랜치, 커밋 `a6d6d14`, `4c8afeb` | T-0 | git |
| `pyproject.toml`, `uv.lock`, `src/kagenteval/__init__.py`, `py.typed`, `tests/test_smoke.py`, `.gitignore` 추가분 | T-0 | 저장소 |

## 3. Orca 작업 목록과 판정

Run `run_<id>`. 실행 워커는 전부 OpenCode(모델 MiniMax-M3).

| 작업 | task | dispatch | 종류 / 위험도 | 판정 | 수정 라운드 |
|---|---|---|---|---|---|
| R-1 로컬 심판·llama.cpp·이 PC 실행 가능성 | task_<id> | ctx_<id> | 조사 / 낮음 | 통과 | 1 (R-1b) |
| R-1b 보강 (F-1~F-3) | task_<id> | ctx_<id> | 수정 / 낮음 | — | |
| R-2 한국어 벤치·사람 판정 데이터 | task_<id> | ctx_<id> | 조사 / 낮음 | 통과 | 1 (R-2b) |
| R-2b 보강 (F-1~F-6) | task_<id> | ctx_<id> | 수정 / 낮음 | — | |
| R-3 평가 도구·OTel 표준·지표 정의 | task_<id> | ctx_<id> | 조사 / 낮음 | 통과 | 1 (R-3b) |
| R-3b 보강 (F-1~F-5) | task_<id> | ctx_<id> | 수정 / 낮음 | — | |
| R-4 (첫 판, 배치 전 취소) | task_<id> | 없음 | 조사 / 낮음 | 취소 | |
| R-4 MiniMax M3 API + 탐침 12회 | task_<id> | ctx_<id> | 조사 / 낮음 | 통과 | 1 (R-4b) |
| R-4b 탐침 보강 24회 (F-1~F-7) | task_<id> | ctx_<id> | 수정 / 낮음 | — | |
| T-0 dev 브랜치·골격·의존성 | task_<id> | ctx_<id> | 통합+구현 / 보통 | 통과 | 0 |
| T-0b 환경 파일과 문서 최종 커밋 | (장부 참조) | (장부 참조) | 통합 / 낮음 | 채팅 보고, 재개 시 장부 기록 | |

수치: 배치 수는 `orca orchestration worker-list --run run_<id> --json` 출력에서 센 값이다(조사 종료 시점 8건, 이후 T-0 과 T-0b). 지적은 조사 4건에 합계 21건(R-1 3, R-2 6, R-3 5, R-4 7)을 냈고 중요 등급 12건은 모두 해결을 확인했다.

## 4. 조사로 확정된 사실 (요약)

| 영역 | 사실 | 확인 수준 |
|---|---|---|
| 환경 | 개발 PC는 GPU·WSL 배포판·Docker 없음 | 총괄 직접 |
| MiniMax | base URL `https://api.minimax.io/v1`, 모델 8종, logprobs 미지원, temperature 0·seed 로도 비결정적, n>1 불가, 추론 분리는 `reasoning_split: true`, M3 만 추론 끄기 가능 | 총괄이 원시 응답으로 확인 |
| MiniMax | M3·M2.7·M2 단가 동일(입력 0.30 / 출력 1.20 usd per 1M), M3 한도 200 RPM | 워커 인용 |
| llama.cpp | `/v1/chat/completions` 가 logprobs·top_logprobs 지원 (`server-common.cpp` 1457~1463행) | 총괄이 소스로 확인 |
| 사람 판정 | KUDGE: Pointwise 2,506 / Pairwise 818 / Human Annotations 2,880, 판정자 2명 원점수와 루브릭 포함, 라이선스 표기 없음. Korean-Human-Judgements 694 | 워커 인용(API 발췌) |
| 벤치 | KoBEST(cc-by-sa-4.0), KoGEM(cc-by-4.0), KLUE-YNAT(cc-by-sa-4.0). KMMLU-Pro·KMMLU-Redux·HAE-RAE 1.1 은 cc-by-nc-nd-4.0, KoBALT·Ko-LongRAG 은 cc-by-nc-4.0, KMMLU 는 cc-by-nd-4.0 | 태그 8건은 총괄 직접, 나머지 워커 인용 |
| 도구 | lm-eval 0.4.13, deepeval 4.2.8, inspect-ai 0.3.278, ragas 0.4.3, langfuse SDK 4.17.0, opik 2.2.96 | 총괄 직접(PyPI) |
| 도구 | lm-eval 의 chat completions 타입은 generate_until 만 지원. krippendorff 패키지는 GPL-3.0 | 워커 인용 / 총괄 직접 |
| 지표 | Shi et al. 의 RS·PC·PF·quality gap 수식, PoLL 집계(이진은 max voting, 1~5 는 average pooling), G-Eval 가중식, Correctness Agreement 정의 1(둘 다 정답인 비율) | 워커가 논문 본문 인용 |
| 근거 | 심판 캐스케이드: Jung et al., arXiv 2407.18370, 78.5%·87.4% 절감 보고. 설계 문서의 70~85% 와 정확히 같은 출처는 없음 | 워커 인용 |

설계 문서 보류 목록 12건(H-01~H-12)은 모두 조사됐다. 문서 반영은 T-10 의 몫이다.

## 5. 결정 목록

| # | 결정 | 정한 사람 |
|---|---|---|
| D-1 | 웹 조사는 총괄이 직접 하지 않고 Orca 워커에게 | 사용자 |
| D-2 | LLM 은 MiniMax 공식 M3 API | 사용자 |
| D-3 | R-4 에서 탐침 호출 12회 이하 허용 | 총괄 |
| D-4 | R-4b 에서 탐침 40회·응답 4096토큰까지 허용 | 총괄 |
| D-5 | 심판은 MiniMax 만 (캐스케이드: M3 추론 끔 → 켬, 패널: M3·M2.7·M2) | 사용자 |
| D-6 | FR-06 은 코드만 구현, 측정 보류 | 사용자 |
| D-7 | 사람 판정은 공개 데이터, 저장소에 넣지 않음 | 사용자 |
| D-8 | API 채점 예산 상한 100 USD | 사용자 |
| D-9 | 캐스케이드 승급 규칙 두 가지 모두 구현·비교 | 사용자 |
| D-10 | 개발 방식: dev 통합 브랜치, 자식 워크트리, 공유 계약 문서 | 총괄 |
| D-11 | KPI κ 의 주 지표를 측정 전에 고정 | 총괄 |

총괄이 정한 것 중 사용자가 아직 명시적으로 답하지 않은 것(계획 상신 때 "이의 없으면 이대로"로 알림): 도메인 특정 안 함, Windows 네이티브 개발, 추적 기본 수신처는 파일, 제품 문서는 이 저장소 `docs/`, 검사 명령 구성.

## 6. 비용과 자원

| 항목 | 값 | 근거 |
|---|---|---|
| 제품 쪽 MiniMax 실제 호출 | 36회 (R-4 12회, R-4b 24회) | 워커 보고 + R-4b 는 총괄이 원시 응답 24블록을 직접 셈 |
| 그 비용 | 계산하지 않음. 추론을 켠 호출이 십수 건이고 건당 출력 500~780토큰이라 합계는 1센트 안팎으로 추정 | 추정 (단가는 워커 인용) |
| 워커(OpenCode)의 LLM 사용 비용 | 미확인. 같은 MiniMax 키로 과금된다 | |
| 총괄의 직접 웹 호출 | WebSearch 6건, PyPI·HF API curl 2묶음 (지시 전) | 대화 기록 |

## 7. 미완료와 미확인

미완료: 제품 구현 전체(T-1~T-10). KPI 4개는 전부 미측정이다.

미확인 목록은 `HANDOVER_2026-10-12.md` 5-3 에 있다. 핵심만: MiniMax 단가(워커 인용), 데이터셋 행 수·컬럼(워커 인용), 지표 수식의 원문 대조, 가드 파일을 고친 주체, 자식 워크트리의 기준 브랜치, Docker·WSL 실행.
