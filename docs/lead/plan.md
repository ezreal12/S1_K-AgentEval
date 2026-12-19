# 계획

현재 진행 중인 목표와 작업 목록을 적는다. 목표가 끝나면 결과를 한 줄로 남기고 아래로 내린다.

## 진행 중인 목표

### S1 K-AgentEval 조사 → 개발 → 완성

- 요청 (2026-10-12): "우리 프로젝트에 필요한 모든 내용을 웹에서 조사하고, 개발을 실제로 시작하여 유효하게 완성까지. 필요한 E2E 검증과 감독도 전부 총괄이 직접. Orca 작업 방식 준수."
  - 추가 지시 (2026-10-12): "웹 리서치 등도 더 깊게 수행하되, 직접 수행하지 말고 orca를 이용." (decisions D-1)
  - 추가 지시 (2026-10-12): "LLM은 MiniMax의 공식 M3 LLM API를 이용. API 키는 PC 환경 변수." (decisions D-2)
- 범위: 설계 문서(`docs/lead/reference/S1_K-AgentEval/`)의 FR-01~FR-13, NFR-01~NFR-07. 다중 프로젝트 연동 단계(S1 외)는 범위 밖.
- 완료 조건: 설계 문서 REQUIREMENTS 5장의 수용 기준을 최종 상태에서 총괄이 직접 실행해 확인. 측정하지 못한 KPI는 "미측정"으로 남기고 사유를 적는다(EVAL_PROTOCOL 8장).
- 사용자 승인: **개발 계획 승인됨 (2026-10-12).** 사용자가 결정 질문 6개에 답했고 계획에 이의를 제기하지 않았다. 확정된 결정은 `decisions.md` D-5~D-9: MiniMax 만 / FR-06 은 코드만 구현·측정 보류 / 사람 판정은 공개 데이터 / 예산 상한 100 USD / 승급 규칙 두 가지 비교. 총괄이 정한 것은 D-10(개발 방식), D-11(KPI κ 주 지표 사전 고정). 구현 공통 계약은 `reference/DESIGN_BRIEF.md`.
- 3단계 진행: 웨이브 0 인 T-0(dev 브랜치·골격·의존성)은 **통과**(2026-10-12, dev 커밋 a6d6d14·4c8afeb). 아래 표의 T-1~T-10 이 남았다.
- **2026-10-12 일시 중단 (사용자 지시).** 재개는 `HANDOVER_2026-10-12.md` 를 따른다. 사용자 추가 지시: 다른 PC 에서 clone 해 같은 방식으로 작업할 수 있게 환경·스킬·훅·규칙 파일도 git 에 포함(T-0b 로 실행).
- 총괄이 정한 세부 동작:
  - 설계 문서 원본은 다른 저장소에 있고 워커는 저장소 밖을 읽지 못해, S1 문서·ADR을 `docs/lead/reference/`에 복사했다(읽기 전용 사본).
  - 조사 작업 4개 + 보강 4개를 냈다. 보강 작업은 원 워커 터미널을 재사용해 한때 4개가 동시에 돌았다(플레이북 시작값 2~3개 초과 — 웹 조사는 대기 시간이 대부분이라 허용).
  - R-4·R-4b에서 MiniMax API 탐침 호출을 허용했다(D-3, D-4). 실제 호출 12회 + 24회.

#### 1단계 — 조사 웨이브 (완료, 2026-10-12)

| 작업 | 결과 파일 | 판정 |
|---|---|---|
| R-1 + R-1b 로컬 심판·llama.cpp·로컬 실행 가능성 | `.orca-pod/reports/R-1-local-judge.md`, `R-1b-local-judge-followup.md` | 통과 (1회 수정) |
| R-2 + R-2b 한국어 벤치·사람 판정 공개 데이터 | `R-2-datasets.md`, `R-2b-datasets-followup.md` | 통과 (1회 수정) |
| R-3 + R-3b 평가 도구·OTel 표준·지표 원 정의 | `R-3-tooling.md`, `R-3b-tooling-followup.md` | 통과 (1회 수정) |
| R-4 + R-4b MiniMax M3 API (문서 + 탐침 36회) | `R-4-api-judge.md`, `R-4b-minimax-probe-followup.md` | 통과 (1회 수정) |

상세 판정과 근거는 `ledger.md`. 설계 문서 보류 목록 대응: H-01·H-02(R-4, R-1b), H-03·H-04(R-1), H-05·H-06·H-10·H-11(R-2), H-07·H-08·H-09·H-12(R-3).

**조사가 설계에 준 영향 (총괄이 직접 확인한 사실 기준)**

| # | 사실 | 영향 |
|---|---|---|
| 1 | 개발 PC는 설계 전제 장비와 다르다 (NVIDIA GPU·WSL 배포판·Docker 없음) | NFR-01(VRAM 실측) 해당 없음, NFR-06(WSL2+Compose) 로컬 검증 불가 |
| 2 | MiniMax-M3 는 logprobs 미지원 (추론을 끈 상태에서도) | FR-06(top_logprobs 가중 점수)을 문서대로는 구현 불가 |
| 3 | MiniMax-M3 는 temperature 0·seed 고정으로도 출력이 달라진다 | repetition stability 가 실제로 측정할 값이 된다. "seed 3개"는 반복 3회의 뜻으로만 남는다 |
| 4 | MiniMax M3·M2.7·M2 의 입출력 단가가 같다(워커 인용, 미검증) | 모델 교체만으로는 캐스케이드 비용 절감이 안 나온다 |
| 5 | 추론을 켜면 출력 500~780토큰, 끄고 점수만 내면 1~2토큰 | 같은 모델 안에서 "추론 없는 1차 → 추론 켠 2차" 캐스케이드가 비용 차이를 만든다 |
| 6 | n>1 미지원, think 텍스트가 기본으로 content 에 섞임(reasoning_split true 로 분리), M2 계열은 추론을 끌 수 없음 | 클라이언트가 처리해야 한다 |
| 7 | 사람 판정 공개 데이터가 있다: KUDGE(판정자 2명 원점수 + 루브릭, Pointwise 2,506 / Pairwise 818), Korean-Human-Judgements(694) — 라이선스 표기 없음 | D-01을 공개 데이터로 풀 수 있다. 재배포 금지·집계만 공개. 설계 문서의 "공개 데이터 0건" 주장은 고쳐야 한다 |
| 8 | 라이선스가 명시된 원본 한국어 객관식/분류 벤치: KoBEST(cc-by-sa-4.0), KoGEM(cc-by-4.0), KLUE-YNAT(cc-by-sa-4.0) | FR-07 3종 후보. KMMLU-Pro·KoBALT 는 NC 라 제외 |
| 9 | lm-eval 의 chat completions 모델 타입은 generate_until 만 지원 | 객관식을 정답 글자 생성·추출 방식의 커스텀 태스크로 써야 한다 |
| 10 | llama.cpp 서버는 OpenAI 방식 logprobs·top_logprobs 를 지원한다 | 로컬 심판을 쓰면 FR-06 원안이 가능하다(CPU 추론 시 7B 약 11 tok/s — 외부 실측) |

#### 2단계 — 개발 계획안 (사용자 승인 대기)

**사용자 결정이 필요한 것**

| # | 결정 | 총괄 권고 |
|---|---|---|
| Q1 | 심판 구성: MiniMax 만 쓸지, 로컬 소형 심판(llama.cpp CPU)도 넣을지 | MiniMax 만. 캐스케이드 = M3 추론 끔(1차) → M3 추론 켬(승급). 패널 = M3·M2.7·M2 (같은 제공자라 PoLL 원 논문의 "서로 다른 계열" 조건은 못 채움 — 한계로 보고) |
| Q2 | FR-06: logprobs 가 없으므로 어떻게 할지 | G-Eval 원 논문이 토큰 확률을 못 받는 모델에 쓴 방법(여러 번 표본을 뽑아 빈도로 확률 추정)으로 대체. n>1 미지원이라 호출을 N번 반복 |
| Q3 | D-01 사람 판정: 공개 데이터를 쓸지, 직접 라벨링할지 | 공개 데이터(KUDGE, Korean-Human-Judgements)를 허브에서 불러와 평가에만 사용, 저장소에는 넣지 않음 |
| Q4 | D-03 API 예산 상한 | 상한을 코드에 넣고(NFR-03) 초과 시 중단. 금액은 사용자 결정 |

**이의가 없으면 총괄이 이렇게 진행할 것 (보고 사항)**

- D-02 도메인: 특정하지 않는다(공개 사람 판정 데이터가 일반 도메인뿐).
- 실행 환경: Windows 네이티브 + uv + Python 3.12 로 개발·검증. Dockerfile·compose 는 작성하되 로컬에서 실행 검증은 "미확인"으로 남긴다. NFR-01 은 로컬 모델이 없으면 "해당 없음".
- 추적(FR-12): OpenTelemetry SDK, 수신처는 환경변수. 기본값은 파일 기록(Docker 가 없어 Langfuse·Opik 셀프호스트 불가). ADR-0002 와 달라지는 점을 새 ADR 로 남긴다.
- 문서: 제품 문서는 이 저장소 `docs/`에 둔다. 원본 설계 문서 저장소는 건드리지 않는다. 달라진 설계는 새 ADR(ADR-0007~)로 기록.
- git: 작업은 작업 브랜치에서, 통과한 것은 통합 브랜치 `dev`로 모은다. `main` 머지는 마일스톤마다 사용자 승인을 받는다. 원격 push 는 하지 않는다(원격 없음).
- 검사 명령(`project-checks.md`): `uv run pytest`, `uv run ruff check .`, `uv run ruff format --check .`, `uv run mypy src`. 총괄이 권한 질문 없이 돌리려면 `.claude/settings.json` 의 allow 에 `Bash(uv run:*)` 추가가 필요하다(총괄은 그 파일을 못 고침 — 사용자에게 요청).

**작업 분해안 (승인 후 명세 작성)**

| 작업 | 종류 | 위험도 | 선행 | 웨이브 | 내용 |
|---|---|---|---|---|---|
| T-1 골격·설정·모델 클라이언트 | 구현 | 높음(외부 연동) | 없음 | 1 | uv 프로젝트, models.yaml(LLM_BASE_URL·LLM_API_KEY·LLM_MODEL 묶음), OpenAI 호환 클라이언트(X-Tenant-ID·X-Request-ID, reasoning_split, think 제거, 재시도), 호출 기록, 비용 추정·예산 가드 (FR-01, FR-13, NFR-02, NFR-03) |
| T-2 통계·메타평가 지표 | 구현 | 보통 | 없음 | 1 | Cohen κ·가중 κ, Krippendorff α(자체 구현 — krippendorff 패키지는 GPL-3.0), RS·PC·PF·quality gap(Shi et al. 원 정의), paired bootstrap CI, McNemar, Holm, Correctness Agreement, 보고 형식 (FR-04, FR-05, FR-10, FR-11) |
| T-3 추적 | 구현 | 보통 | T-1 | 2 | OTel 스팬(tenant.id, request.id, run.id, judge.role, gen_ai.*), 파일 기록 기본, OTLP 전환 (FR-12, NFR-05) |
| T-4 데이터 로더 | 구현 | 보통 | T-1 | 2 | KUDGE·Korean-Human-Judgements 로드, 품질 격차 층화 표본, 라이선스 태그, revision 기록 (NFR-04) |
| T-5 심판 계층 | 구현 | 높음 | T-1 | 2 | Likert(루브릭·evaluation_steps, 버전), 쌍대+swap-and-vote, 표본 추정 가중 점수, 패널 집계 (FR-02, FR-03, FR-06 대체, FR-08). DeepEval GEval 연결 가능성도 이 작업에서 확인 |
| T-6 캐스케이드 | 구현 | 보통 | T-5 | 3 | 경계 ±0.2 승급, 경로·토큰·비용·지연 기록, 절감률 산식 (FR-09) |
| T-7 lm-eval 커스텀 태스크 | 구현 | 보통 | T-1 | 3 | KoBEST·KoGEM·KLUE-YNAT 을 생성·추출 방식 태스크로 등록, 실행 래퍼 (FR-07) |
| T-8 실행기·보고서 | 구현 | 보통 | T-2~T-7 | 3 | CLI, 반복 3회, JUDGE_REPORT·RESULTS 표 생성 (FR-10, FR-12) |
| T-9 실측 실행 | 통합 | 높음(비용 발생) | T-8 | 4 | 작은 표본 스모크 → 본 실행 → 결과 문서 채움. 총괄이 E2E 로 직접 재실행해 검증 |
| T-10 문서 정합화 | 구현 | 낮음 | T-9 | 4 | README·ADR 추가·DATASET_CARD·COST·BASELINE 갱신, 보류 목록 해소 기록 |

## 끝난 목표

없음
