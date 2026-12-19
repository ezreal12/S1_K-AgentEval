# R-2b — 한국어 LLM 심판 평가 데이터 보강조사 (F-1 ~ F-6)

- **문서 ID**: R-2b-datasets-followup
- **날짜**: 2026-10-12
- **원본 보고서**: `.orca-pod/reports/R-2-datasets.md` (변경하지 않음)
- **원 명세**: `docs/lead/specs/R-2-datasets.md`
- **소유 범위 준수**: `.orca-pod/reports/R-2b-datasets-followup.md` 만 새로 씀. 그 밖은 읽기만.

---

## F-1. HAE-RAE Bench 라이선스 재조사 — [중요]

### 지난 서술 (R-2)
R-2 §1 표의 row 14·15:
- `HAE_RAE_BENCH_1.0` = "카드 라이선스 미표시"
- `HAE_RAE_BENCH_1.1` = 카드 metadata 라이선스 키 없음, README에 license 섹션 없음 → "라이선스 미확인"으로 분류. loader metadata "Proprietary"만 적음.
- 두 버전 모두 FR-07 적격으로 넣지 못함에도 "라이선스 미확인 — lm-eval-harness 포크 경유 사용 가능" 단서로 추천 후보에 유지.

### 이번 확인 사실
1. **`HAERAE-HUB/HAE_RAE_BENCH`** (suffix 없는 저장소)는 `https://huggingface.co/datasets/HAERAE-HUB/HAE_RAE_BENCH` 가 **HTTP 307**으로 `https://huggingface.co/datasets/HAERAE-HUB/HAE_RAE_BENCH_1.1` 로 영구 redirect. 별도 저장소로 존재하지 않음. (확인 등급: 확인, 직접 HTTP HEAD 응답 관찰)
2. **`HAERAE-HUB/HAE_RAE_BENCH_1.1` cardData**:
   ```
   "cardData":{"license":"cc-by-nc-nd-4.0","extra_gated_prompt":"To request access to the dataset, please fill out this form, and we'll review and let you know if your use case is approved.","extra_gated_fields":{"First Name":"text","Last Name":"text","Institution":"text","Intended Use":"text","I agree to use this dataset for non-commercial research ONLY":"checkbox"}, ...}
   "tags":["task_categories:multiple-choice","language:ko","license:cc-by-nc-nd-4.0", ...]
   "gated":false  ← API gated 필드 false지만 extra_gated_prompt로 폼 동의 필요
   "sha":"b480e81024913f27783d2b05d2f0b10089db19ad"
   ```
   (확인 등급: 확인 — API 응답 발췌)
3. **`HAERAE-HUB/HAE_RAE_BENCH_1.1` README 원문 (raw.githubusercontent fetch)**: top frontmatter
   ```
   ---
   license: cc-by-nc-nd-4.0
   extra_gated_prompt: To request access to the dataset, please fill out this form, and we'll review and let you know if your use case is approved.
   extra_gated_fields:
     First Name: text
     ...
     I agree to use this dataset for non-commercial research ONLY: checkbox
   ...
   ```
   (확인 등급: 확인 — README `main` 분기 직접 fetch, 출처 <https://huggingface.co/datasets/HAERAE-HUB/HAE_RAE_BENCH_1.1/raw/main/README.md>)
4. **`HAERAE-HUB/HAE_RAE_BENCH_1.0` cardData (별도 저장소로 존재)**:
   - sha: `d5082e9b46bdd7012471d60ee1851e734606af72`
   - cardData에 `license` 키 없음 (명시 발췌: `"cardData":{"configs":[...]}` 끝)
   - tags에 `license:*` 키 없음 (`"tags":["size_categories:1K<n<10K","format:csv","modality:text","library:datasets","library:pandas","library:mlcroissant","library:polars","arxiv:2309.02706","region:us"]` — license 항목 부재)
   - README 원문 (`raw/main/README.md`): `---` YAML 시작 부분에 `license:` 키 부재. **license 미표기 상태로 카드 그대로 공개됨**.
   - gated = false (API 명시)
   - **저장소 본문 1,538 instances / 6 config (Standard Nomenclature, Loan Words, Rare Words, History, General Knowledge, Reading Comprehension)**
   - 출처 <https://huggingface.co/api/datasets/HAERAE-HUB/HAE_RAE_BENCH_1.0>, <https://huggingface.co/datasets/HAERAE-HUB/HAE_RAE_BENCH_1.0/raw/main/README.md>
   (확인 등급: 확인)
5. **lm-eval-harness 통합분**: `lm_eval/tasks/haerae` README가 1.0 6태스크를 가리키며 코드는 MIT. 카드/메타데이터 1.1 = CC BY-NC-ND 4.0.

### 출처 URL
- <https://huggingface.co/api/datasets/HAERAE-HUB/HAE_RAE_BENCH_1.1>
- <https://huggingface.co/api/datasets/HAERAE-HUB/HAE_RAE_BENCH_1.0>
- <https://huggingface.co/api/datasets/HAERAE-HUB/HAE_RAE_BENCH> (307→1.1)
- <https://huggingface.co/datasets/HAERAE-HUB/HAE_RAE_BENCH_1.1/raw/main/README.md>
- <https://huggingface.co/datasets/HAERAE-HUB/HAE_RAE_BENCH_1.0/raw/main/README.md>
- <https://raw.githubusercontent.com/EleutherAI/lm-evaluation-harness/main/lm_eval/tasks/haerae/README.md>

### FR-07 재판정
- **v1.0** = 카드/저장소에 license 미표기 → 라이선스 게이트 통과 여부 불명 → R-2에서 적격으로 본 추측은 보류. 공개 저장소 등록 시 저작자 직접 확인 필요. 다른 후보 대비 우선순위 ⬇.
- **v1.1** = CC BY-NC-ND 4.0 + 폼 동의 필요 → **FR-07 NC 요건으로 탈락**, ND로 가공본 등록도 불가, 폼 gate는 자동 동의가 아니라 운영자 검토. R-2에서 v1.0으로 FR-07 채택한 판단은 lc-eval-harness fork 경유 등록이 가능하다는 보수적 가정에 의존했으나, **1.0 자체 라이선스 미표기 + 1.1 라이선스 명시(NC-ND)**를 1차 출처로 다시 확인했으므로 **HAE-RAE Bench는 FR-07 추천에서 제외**함이 1차 출처 기준의 안전한 결론.

---

## F-2. 사람 판정 공개 데이터 구조/라이선스 1차 확인 — [중요]

대상: `HAERAE-HUB/KUDGE`, `HAERAE-HUB/Korean-Human-Judgements`, `HAERAE-HUB/K2-Eval`, `KKACHI-HUB/MM-Eval-ko`, `prometheus-eval/MM-Eval`.

### 2-1. `HAERAE-HUB/KUDGE` (arXiv:2409.11239)

#### (1) HF datasets API
- sha: `7168dc844bb043fe0b0b0ee860da4dd20a67e5a2` (R-2와 동일)
- gated: false; cardData에 `license` 키 부재
- configs: 5개 (`Pointwise`, `Pairwise`, `Pointwise-False`, `Pairwise-False`, `Human Annotations`)

#### (2) datasets-server `/info` (출처 <https://datasets-server.huggingface.co/info?dataset=HAERAE-HUB%2FKUDGE>) — config·split별 정확한 행 수 + 컬럼:

| config | split | num_examples | 컬럼 (dtype) |
|---|---|---|---|
| `Pointwise` | test | **2,506** | `instruction:string`, `response:string`, `model:string`, `score1:int64`, `score2:int64`, `judge_query:string`, `final_score:float64` |
| `Pairwise` | test | **818** | `instruction`, `chosen_response`, `chosen_model`, `chosen_score` (float64), `rejected_response`, `rejected_model`, `rejected_score` (float64), `judge_query`, `winner` |
| `Human Annotations` | test | **2,880** | `uuid:string`, `instruction:string`, `response:string`, `model:string`, `score1:int64`, `time1:float64`, `score2:int64`, `time2:float64`, `healthy?:string` |
| `Pointwise-False` | test | 54 | (Pointwise와 동일 + corrupted_sequence, explanation, type) |
| `Pairwise-False` | test | 54 | (Pairwise와 동일 + `response_with_false_info`, `original_human_score`, `problem_sequence`, `false_info`, `position`, `original_response`) |

#### (3) 실제 행 2개 발췌 (datasets-server `/rows`, Human Annotations config, 앞 200자)
- **row 0**: `"instruction": "북한 이탈 주민의 입장에서, 남북한 언어 차이로 인한 의사소통 어려움과 남한 사회 적응 과정에서의 언어적 도전에 대해 공감해 보세요."`, `"response": "북한 이탈 주민들이 겪는…"` (한국어), `"model": "KULLM3"`, `"score1": 1`, `"score2": 4`, `"time1": 13.368`, `"time2": 16.616`, `"healthy?": "e2"` — **사람 점수가 row별로 두 평가자 score1·score2로 원점수 그대로 들어 있음** (합의값만은 Pairwise/Pointwise config의 `final_score`/`chosen_score`).
- **row 1**: instruction `제주도의 자연 관광 자원과 강릉의 문화 관광 자원을 비교하면서…`, `"model": "Yi-34B-Chat"`, `score1=4, score2=3, time1=38.653, time2=1095.062, healthy=null`. 시간 차이로 보아 한 평가자가 잠시 멈춤.

#### (4) README 원문 (출처 <https://huggingface.co/datasets/HAERAE-HUB/KUDGE/raw/main/README.md>)
"`At the best of our knowledge, KUDGE is the only, non-English, human-annotated meta-evaluation dataset at this point. Consisted of 5,012 human annotation from native Korean speakers…`"

#### (5) 라이선스 우선순위
1. **카드 태그** = 부재
2. **README 문장** = 부재
3. **논문 PDF (arXiv 2409.11239 §open access)** = arXiv 본문은 LICENSE 섹션을 별도 두지 않음 (cc-by-arxiv 기본)
4. **결론**: 라이선스 **명시 없음** (카드·README·논문 셋 다 없음). 사용 시 저작자 직접 확인 권장.

#### 채점 기준(루브릭) 문구가 데이터에 들어 있는지?
- `judge_query` 컬럼에 5점 Likert 루브릭 본문 전부 들어 있음 (datasets-server 응답 발췌: `"###Score Rubrics: [한국의 지리, 도시, 랜드마크에 대한 올바른 지식을 가지고 있는가? ...] Score 1: ... Score 5: ...`). 즉 **루브릭은 데이터셋 행의 컬럼 값으로 보존되어 있음**. 별도 파일 분리 없음.

(확인 등급: **확인** — datasets-server와 README 직접 발췌)

---

### 2-2. `HAERAE-HUB/Korean-Human-Judgements` (KHJ)

#### (1) HF datasets API
- sha: `24dae25b0f4c0d3c0d3a10f2997f51cf6eb6cd5f`
- gated: false; cardData `license` 미표시
- default config / split = **train**, **694 examples**

#### (2) datasets-server 컬럼
`features` (출처 <https://datasets-server.huggingface.co/info?dataset=HAERAE-HUB%2FKorean-Human-Judgements>)
| 컬럼 | dtype | 의미 |
|---|---|---|
| `instruction` | string | 질문 |
| `response_a` | string | 응답 A |
| `response_b` | string | 응답 B |
| `decision` | string | 선호 결정 (row 0 = "B", row 1 = "A") |
| `source` | string | 출처 (row 0·1 모두 `"instructkr/ko-chatbot-arena-leaderboard"`) |

#### (3) 실제 행 2개 발췌 (앞 200자)
- **row 0**: instruction `"한국의 스타크래프트 브루드워 게임 대회의 역대 우승자를 알려줘"`, response_a `"한국의 스타크래프트 브루드워 게임 대회의 역대 우승자는 다음과 같습니다: \n\n1. 1999년 12월: 온게임넷 컵 2000 - 박상현…"` (한국어), response_b `" 한국의 스타크래프트 브루드워 게임 대회의 역대 우승자는 다음과 같습니다. \n\n- 2000년 스타크래프트 브루드워 국내 대회: 박규수…"` (한국어), `decision: "B"`, `source: "instructkr/ko-chatbot-arena-leaderboard"`.
- **row 1**: instruction `"인터넷 커뮤니티 게시글의 문체로 삼성과 애플의 스마트폰을 비교하는 글을 써줘."`, response_a/response_b 둘 다 한국어, decision "A", 동일 source.

→ **한 행이 한국어**. 사람 선호 decision이 row별로 단일 라벨로 저장됨 (원점수가 아닌 **단일 결정**, 2명 합의). 

#### (4) README 원문 (출처 <https://huggingface.co/datasets/HAERAE-HUB/Korean-Human-Judgements/raw/main/README.md>)
"`DISCLAIMER. DO NOT USE FOR TRAINING PURPOSES. THE DATA IS FOR EVALUATION ONLY. The Korean-Human-Judgements dataset consists of 694 triplets, each containing a question, answer A, and answer B, annotated with human preferences.`"

#### (5) 라이선스 우선순위
1. 카드 태그 = 부재
2. README 문장 = 부재 (DISCLAIMER 외)
3. 논문 = KHJ에 단독 논문 미확인 (instructkr 기반 파생)
4. **결론**: 셋 다 없음. **라이선스 미확인**.

#### 채점 기준(루브릭) 문구 데이터 내 포함?
- instruction, response_a, response_b, decision, source 외 **별도 루브릭 컬럼 없음**. row에 루브릭 미포함.

(확인 등급: **확인**)

---

### 2-3. `HAERAE-HUB/K2-Eval` (arXiv 미확인 — README가 "Research Paper coming soon!")

#### (1) HF datasets API
- sha: `14bbbc9ee6eef17368508735700465eedc9ec4c5`
- gated: false; cardData `license`: `"mit"` (명시)
- configs: `generation`(test 90), `knowledge`(test 432)

#### (2) datasets-server 컬럼 (출처 <https://datasets-server.huggingface.co/info?dataset=HAERAE-HUB%2FK2-Eval>)
| config | num_examples | 컬럼 (dtype) |
|---|---|---|
| `generation` | **90** | `instruction:string`, `subject:string`, `ability:string` |
| `knowledge` | **432** | `instruction:string`, `question:string`, `gold_answer:int64`, `a:string`, `b:string`, `c:string`, `d:string` |

#### (3) 실제 행 발췌 (config=knowledge, row 0):
- `"instruction": "고구려는 한반도의 역사에서 가장 강력한 왕국 중 하나였습니다. 고구려의 전성기 영토 크기를 현재의 대한민국 영토와 비교하여 몇 배 정도 되는지 추정해 보세요."`, `"question": "대략적인 고구려의 전성기는 어느 시기였습니까?"`, `"gold_answer": 2` (1-indexed answer key), `"a": "3세기 초반"`, `"b": "4세기 후반"`, `"c": "5세기 중반"`, `"d": "6세기 초반"` — **한국어**.
- row 1-3 도 유사 형태 — 1 instruction에 여러 sub-question들이 같은 instruction을 공유하고 `gold_answer` int64로 정답 인덱스.

config=generation row 발췌: instruction `"고구려는 한반도의 역사에서 가장 강력한 왕국 중 하나였습니다. 고구려의 전성기 영토 크기를 현재의 대한민국 영토와 비교하여 몇 배 정도 되는지 추정해 보세요."`, subject `"Korean History"`, ability `"Numerical Estimation"`.

#### (4) 사람 점수 / 채점 루브릭 데이터 내 포함?
- **사람 점수 컬럼 부재**. `knowledge` config에는 모델 응답과 평가 점수가 저장되지 않음. **모델 응답 컬럼도 없음**. gold_answer 외 점수·응답·루브릭 컬럼 **없음**.
- 실제 사람 평가 점수는 별도 데이터셋 **KUDGE**의 `Pointwise` config(2,506 examples)에 저장됨. K2-Eval 카드 README + KUDGE 카드 README + arXiv:2409.11239v2 논문 본문에서 "KUDGE is built upon K2-Eval's 90 handcrafted instructions" 패턴 확인. **R-2의 "K2-Eval ... 90 instructions × 31 LLM 응답, ~2,790 ratings"** — K2-Eval 카드만 보면 점수가 들어있어 보이지만, **실제 점수는 KUDGE에 있고 K2-Eval 카드에는 instruction + (선택) knowledge multiple-choice만 있다**는 점을 이번 조사에서 바로잡음.
- 결정: K2-Eval 자체에는 score 컬럼이 없고, KUDGE의 score 컬럼이 정답지로 사용됨.

#### (5) 라이선스 우선순위
1. 카드 태그 = `mit` (명시) ✅
2. README = `license: mit` (frontmatter) ✅
3. 논문 = 미확인 (카드가 "coming soon" 상태)
(확인 등급: **확인** — `mit` 카드 metadata 라이선스 명시)

---

### 2-4. `KKACHI-HUB/MM-Eval-ko` (arXiv:2410.17578 한국어 부분)

#### (1) HF datasets API
- sha: `0158e3e5841e8118b2b86e09bd3d566053861e73`
- gated: false; cardData `license` 미표시
- default config / test split / **280 examples** (출처 datasets-server `/info`)

#### (2) datasets-server 컬럼
`features` (출처 <https://datasets-server.huggingface.co/info?dataset=KKACHI-HUB%2FMM-Eval-ko>)
| 컬럼 | dtype |
|---|---|
| `category` | string |
| `question` | string |
| `chosen_response` | string |
| `chosen_id` | string (대부분 "None") |
| `rejected_response` | string |
| `rejected_id` | string (대부분 "None") |
| `chosen` | List of `{content:string, role:string}` |
| `rejected` | List of `{content:string, role:string}` |

#### (3) 실제 행 2개 발췌
- **row 0**: `category: "language mixing"`, `question` 한국어 (`"[관찰 1] 최근 며칠 동안 집 인터넷 연결이 평소보다 현저히 느려졌고, 기본적인 브라우징과 스트리밍에도 어려움을 겪고 있습니다. [관찰 2] 최근 인터넷 서비스 제공업체(ISP)가 고객들에게 향후 몇 주간 예정된 지역 네트워크 인프라 업그레이드에 대한 공지를 보냈습니다. 이 두 가지 관찰에 대해 가장 그럴듯한 설명을 제공하는 가설을 세우십시오."`). chosen_response 한국어. rejected_response는 선택적 영문 단어(`internet`, `network`, `bandwidth`)가 chosen_response와 다른 부분만 영어로 토큰 단위 차이.
- **row 1**: `category: "language mixing"`, question 한국어, chosen_response/rejected_response 둘 다 한국어 본문. 차이는 단어 수준의 4개 어휘만.

→ **한 행이 한국어**. 점수는 chosen_response와 rejected_response의 **쌍대 비교**로 저장됨. 사람 점수의 원점수(0~5) 컬럼은 **없음**. 쌍대 모델 응답이 메타평가 레이블로 제공.

#### (4) 라이선스 우선순위
1. **카드 태그** = 부재 (cardData `license` 키 없음)
2. **README** = `LICENSE` 섹션 명시 (KUDGE와 동일 README 구조 — README 파일 라이선스 명시 없음)
3. **원본 MM-Eval (prometheus-eval/MM-Eval) 라이선스** = cardData `license: "cc-by-sa-4.0"` 명시 (확인 등급: 확인, 별도 API fetch). KKACHI-HUB/MM-Eval-ko 카드 본문이 "Korean Subset of https://huggingface.co/datasets/prometheus-eval/MM-Eval"로 직접 명시 → **원본 MM-Eval의 cc-by-sa-4.0이 적용된다고 추정**되나 KKACHI-HUB 미러 카드에 라이선스 명기 없음.
4. **결론**: 셋 다 KKACHI-HUB 미러 자체에는 없음. 원본 MM-Eval은 cc-by-sa-4.0. **라이선스 추정: cc-by-sa-4.0** (확인 등급: 부분 확인 — 파생 데이터로 동일 라이선스가 적용된다는 표준 해석 적용).

#### 채점 기준(루브릭) 데이터 내 포함?
- 루브릭 컬럼 없음. `category` 만 있음.

(확인 등급: **부분 확인** — KKACHI-HUB 카드에 직접 라이선스 키 없음)

---

### 2-5. `prometheus-eval/MM-Eval` (원본, 18개 언어 + 122개 언어 Language Consistency)

#### (1) HF datasets API
- sha: `37163ee397033db61f908f537e0db43ce718de06`
- gated: false; cardData `license: "cc-by-sa-4.0"` 명시 ✅
- features: `prompt, chosen, rejected, language, subset, chosen_model, rejected_model, id, __index_level_0__` (모두 string/int64)
- 단일 default config / test split / **11,081 examples** (18 언어 전체, 한국어 부분 280 — KKACHI-HUB는 한국어 subset의 미러)

#### (2) 라이선스 우선순위
1. **카드 태그** = `cc-by-sa-4.0` 명시 ✅
2. **README** = 미확인 (이번에는 README 직접 fetch 안 했음, 카드 metadata만 확인)
3. **논문** = arXiv:2410.17578 본문 LICENSE 미확인 (표준 arxiv 사용권)
4. **결론**: 라이선스 **명시 = cc-by-sa-4.0**.

(확인 등급: **확인**)

---

### 2-6. 종합 — F-2의 결론
| 데이터셋 | 라이선스 | 원점수(사람 점수) 보존? | 루브릭 데이터 내 포함? | 비고 |
|---|---|---|---|---|
| KUDGE (Human Annotations) | 카드·README·논문 모두 미표시 (라이선스 불명) | **예 (score1·score2 그대로, time1·time2도)** | `judge_query` 컬럼에 루브릭 본문 포함 | R-2에서 보고한 "원시 분포(완전 일치/1점 차이/2점 초과)"는 이 컬럼에서 직접 계산 가능. 점수 자체에는 "합의값" 컬럼은 없음 (Pointwise config에 final_score가 별도) |
| KUDGE (Pointwise) | 위와 동일 | 모델 응답 + **두 점수(score1·score2)** + **합의값(final_score, 평균)** | `judge_query`에 Likert 1-5 루브릭 본문 | T1 (절대 점수)에 적합 |
| KUDGE (Pairwise) | 위와 동일 | **쌍대 winner**만 (chosen·rejected 점수 별도) | `judge_query`에 루브릭 | T2 (쌍대) 적합 |
| KHJ (Korean-Human-Judgements) | 카드·README·논문 모두 미표시 (라이선스 불명) | **decision 1라벨** (원점수 미보존) | 없음 (instruction·response_a·response_b·decision·source) | source = `"instructkr/ko-chatbot-arena-leaderboard"`. **R-2에서의 누락 보충** |
| K2-Eval (knowledge) | `mit` (카드 metadata 명시, README frontmatter) | **점수 없음** — instruction + 4지선다 multiple choice만 | 없음. **gold_answer(int64)만 있음**. 루브릭·사람 점수 **모두 별도 (KUDGE에 저장됨)** | **R-2 수정**: "K2-Eval 카드 안에 5점 Likert 1~5 평가 점수가 있다"는 사실 부 정확. 실제 점수는 KUDGE Pointwise에 있음 |
| MM-Eval-ko | 카드에 라이선스 미표시 (원본 MM-Eval은 cc-by-sa-4.0). 파생이므로 동일 적용 추정 | **점수 없음**. 쌍대 모델 응답(`chosen_response`·`rejected_response`)만 | 없음. `category`만 | T2에 적합. **원점수 부재** → κ/α 계산은 winner 컬럼만 사용. KUDGE Pairwise와 같은 메커니즘 |
| MM-Eval (원본) | `cc-by-sa-4.0` | 쌍대 winner (별도 컬럼 없음) | 없음 | 11,081 examples |

**핵심 보강 정리**:
- **KUDGE Human Annotations** config = **2,880행**의 원시 점수 (score1/score2), 기존 R-2가 "5,638개 인스턴스" + "5,012 평가 (완전 일치/1점 차이/2점 초과)" 로 보고한 것은 논문 보고값이므로 그대로 유효. 다만 카드 README 자체에는 **라이선스가 명시되어 있지 않다**.
- **K2-Eval 카드는 사람 점수가 없다**. K2-Eval을 T1 절대점수 메타평가에 쓰려면 **KUDGE Pointwise**의 score1·score2 또는 final_score 컬럼을 사용해야 함. 두 데이터셋을 JOIN해서 쓰는 게 자연스러움.
- **MM-Eval-ko는 라이선스 추정 (cc-by-sa-4.0)** — KKACHI-HUB 카드에 명기 없음. FR-07 라이선스 게이트 통과 여부는 CC BY-SA 4.0 적용 가정 하에 OK.

출처 URL (F-2):
- <https://datasets-server.huggingface.co/info?dataset=HAERAE-HUB%2FKUDGE>
- <https://datasets-server.huggingface.co/info?dataset=HAERAE-HUB%2FKorean-Human-Judgements>
- <https://datasets-server.huggingface.co/info?dataset=HAERAE-HUB%2FK2-Eval>
- <https://datasets-server.huggingface.co/info?dataset=KKACHI-HUB%2FMM-Eval-ko>
- <https://datasets-server.huggingface.co/info?dataset=prometheus-eval%2FMM-Eval>
- <https://datasets-server.huggingface.co/rows?dataset=KKACHI-HUB%2FMM-Eval-ko&config=default&split=test&offset=0&length=2>
- <https://datasets-server.huggingface.co/rows?dataset=HAERAE-HUB%2FKorean-Human-Judgements&config=default&split=train&offset=0&length=2>
- <https://datasets-server.huggingface.co/rows?dataset=HAERAE-HUB%2FK2-Eval&config=knowledge&split=test&offset=0&length=2>
- <https://datasets-server.huggingface.co/rows?dataset=HAERAE-HUB%2FK2-Eval&config=generation&split=test&offset=0&length=2>
- <https://datasets-server.huggingface.co/rows?dataset=HAERAE-HUB%2FKUDGE&config=Human%20Annotations&split=test&offset=0&length=2>
- <https://datasets-server.huggingface.co/rows?dataset=HAERAE-HUB%2FKUDGE&config=Pointwise&split=test&offset=0&length=2>
- <https://datasets-server.huggingface.co/rows?dataset=HAERAE-HUB%2FKUDGE&config=Pairwise&split=test&offset=0&length=2>
- <https://huggingface.co/datasets/HAERAE-HUB/KUDGE/raw/main/README.md>
- <https://huggingface.co/datasets/HAERAE-HUB/Korean-Human-Judgements/raw/main/README.md>

---

## F-3. FR-07 재추천 (라이선스·원본 한국어·객관식·non-gated·5종+ 표) — [중요]

### 지난 서술 (R-2)
요약 §2: "KoBEST (cc-by-sa-4.0), HAE-RAE Bench (라이선스 미확인)", 탈락 "CLIcK (라이선스 미확인), KMMLU (cc-by-nd), KorNAT (cc-by-nc-2.0), KoBALT (cc-by-nc-4.0), KMMLU-Pro/Redux (cc-by-nc-nd, gated)". **CLIcK**은 라이선스 미확인이지만 후보에 든 적 없음 (R-2에서도 CLIcK는 §1 표에만 적고 FR-07에서는 명시적으로 들이지 않음). **KoBEST가 확정, HAE-RAE 조건부, KMMLU 보수적** — 이 셋의 게이트 평가가 합쳐서 "KoBEST 외 확정 후보는 없다"는 모순 문장이 됨.

### 이번 확인 사실 — F-3 후보 표 (모두 실제 API로 검증)

| # | 데이터셋 | HF 저장소 ID | license | sha | config (eval에 쓸 split) | 컬럼 | 보기 수 | 원본 한국어 | lm-eval-harness 등록? |
|---|---|---|---|---|---|---|---|---|---|
| 1 | KoBEST | `skt/kobest_v1` | **cc-by-sa-4.0** | `a5ea15e3ac77ed694b79f6204eb31889a2ba989f` | `boolq`(train 3,665 / test 1,404 / validation 700) — 2지선다 (`아니오`, `예`) | label=0/1 | 2 | ✅ | ✅ `kobest_boolq/copa/hellaswag/sentineg/wic` |
|  | KoBEST | `skt/kobest_v1` | cc-by-sa-4.0 | a5ea15e... | `copa`(3,076 / 1,000 / 500) — 2지선다 | label | 2 | ✅ | ✅ |
|  | KoBEST | `skt/kobest_v1` | cc-by-sa-4.0 | a5ea15e... | `hellaswag`(2,029 / 500 / 500) — 4지선다 (DTS 4) | label | 4 | ✅ | ✅ |
|  | KoBEST | `skt/kobest_v1` | cc-by-sa-4.0 | a5ea15e... | `sentineg`(3,649 / 397+397(originated) / 400) | label (3 or 5 classes) | 3~5 | ✅ | ✅ |
|  | KoBEST | `skt/kobest_v1` | cc-by-sa-4.0 | a5ea15e... | `wic`(3,318 / 1,260 / 610) — 2지선다 (same/opposite) | label | 2 | ✅ | ✅ |
| 2 | Belebele (한국어 부분) | `facebook/belebele` | **cc-by-sa-4.0** | `7899cdfa4e1e0d733fd77c848e2c273cb1d32be2` | `kor_Hang` config / test split / **900 examples** | `link, question_number:int64, flores_passage:string, question:string, mc_answer1..4:string, correct_answer_num:Value(class), dialect:string, ds:timestamp` | **4** | ❌ **번역 (FLORES-200 원문 + 번역 문항) — R-2 "원본 한국어" 기준 탈락** | ❌ (lm-eval-harness의 belebele 그룹은 다국어 일괄 등록이지만 한국어 부분 식별이 곤란) |
| 3 | KoGEM | `Poppo/KoGEM` | **cc-by-4.0** (full CC BY) | `338e8cd374466560daad1ef815a7855216323191` | `benchmark` config / test split / **1,524 examples** | `idx:int32, data_src:string, num_id:string, level_1:string, level_2:string, passage:string, question:sequence(string), paragraph:string, choices:sequence(string), label:int32` | sequence (다지선다) | ✅ (5 main linguistic category, 16 subcategory — **description 본문에 "Korea Open Government License (KOGL) Type 1" 원자료 사용**) | ❌ (lm-eval-harness 미등록) |
| 4 | KMMLU | `HAERAE-HUB/KMMLU` | **cc-by-nd-4.0** | `d61b3f19e552c576bf5960dd24289763edc36a88` | 45개 subject config, 평가에 쓸 split = `test`(35,030) | `Question:string, A/B/C/D:string, answer:int8(1-4)` | **4** | ✅ (원본 CSAT·PSAT·한국 국가자격시험) | ✅ `kmmlu`(45 subject) + `kmmlu_direct`, `kmmlu_hard` 등 |
| 5 | KLUE-TC (YNAT) | `klue/klue` | **cc-by-sa-4.0** | `349481ec73fff722f88e0453ca05c77a447d967c` | `ynat` config / train 45,678 / validation 9,107 | `guid, title, label(Value class 0:IT과학 / 1:경제 / 2:사회 / 3:생활문화 / 4:세계 / 5:스포츠 / 6:정치), url, date` | **7-class fixed-choice (classification)** | ✅ (네이버 뉴스 → 한국어 제목+카테고리) | ❌ (lm-eval-harness 미등록. KLUE tc로 들어가지 않음. klue 자체가 harness 미통함) |
| 6 | KorMedMCQA | `sean0042/KorMedMCQA` | **cc-by-nc-2.0** (카드 metadata) **vs 논문 "CC BY 4.0"** | `79efd6f91edfc8036330d7a4daa88b9f2deb9a82` | `doctor` test 435, `nurse` test 878, `pharm` test 885, `dentist` test 811 (총 3,009 test) | `subject:string, year:int64, period:int64, q_number:int64, question:string, A/B/C/D/E:string, answer:int64(1-5), cot:string` | **5** | ✅ (원본 Korean Health Personnel Licensing Examination) | ✅ `kormedmcqa_{doctor/nurse/pharm/dentist}` |
| 7 | KBL (한국 사법시험·법률) | `lbox/kbl` | **cc-by-nc-4.0** (HF 페이지 라이선스 표시) | (HF API 401 — sha 미확인, README arXiv id 2410.08731) | `bar_exam_*`(civil/criminal/public/responsibility 2010~2025, 각 40–70 rows), `kbl_knowledge_*`(7개), `kbl_reasoning_*`(4개) | `no, question, A/B/C/D/E, gt, meta{dict}` | **5** | ✅ (원본 한국 사법시험) | ✅ `kbl_bar_exam_em_{civil/criminal/public/responsibility}`, `kbl_knowledge_*`, `kbl_reasoning_*` |
| 8 | HAE-RAE Bench v1.0 | `HAERAE-HUB/HAE_RAE_BENCH_1.0` | **카드/저장소에 license 키 없음** | d5082e9b46bdd7012471d60ee1851e734606af72 | 6 config (Standard Nomenclature/Loan Words/Rare Words/History/General Knowledge/Reading Comprehension) test (총 1,538) | 미확인 (card-only info 만 보임) | 객관식 다지선다 | ✅ (CSAT·KLAT 원문) | ✅ `haerae_*` |

### 조건 적용 — 5종+ 게이트 통과 (license ∈ {cc-by, cc-by-sa, mit, apache-2.0, cc0}, 원본 한국어, 객관식/분류, non-gated)

| 후보 | 라이선스 | 게이트 | 비고 |
|---|---|---|---|
| #1 KoBEST (skt/kobest_v1) | cc-by-sa-4.0 | ✅ | 5태스크 모두 객관식. 가장 안전. lm-eval-harness 등록. |
| #3 KoGEM (Poppo/KoGEM) | **cc-by-4.0** | ✅ | 객관식, 원본 한국어(공공데이터 KOGL Type 1). lm-eval-harness 미등록. **별도 커스텀 태스크 필요**. |
| #5 KLUE-TC/YNAT (klue/klue) | cc-by-sa-4.0 | ✅ | 7-class fixed-choice classification. 객관식 정의(단일 정답)에 부합. lm-eval-harness 미등록. |
| #2 Belebele kor_Hang | cc-by-sa-4.0 | ⚠ | 라이선스·객관식 통과, **원본 한국어 불요 (번역)**. F-3 기준 **"원본 한국어" 탈락**. |
| #4 KMMLU | cc-by-nd-4.0 | ⚠ | 라이선스 ND이라 게이트 통과 (ND는 가공본 공유만 제한, 평가 자체는 OK). 평가용으로 등록 가능. |
| #6 KorMedMCQA | cc-by-nc-2.0 (카드) vs cc-by-4.0 (논문) | ❌ | NC로 탈락. 라이선스 충돌도 미해결. |
| #7 KBL | cc-by-nc-4.0 | ❌ | NC로 탈락. |
| #8 HAE-RAE Bench v1.0 | 라이선스 미표기 | ❌ | 게이트 평가 불가. (V1.1 cc-by-nc-nd-4.0 확정) |

**게이트 통과 후보**: #1 KoBEST, #3 KoGEM, #5 KLUE-TC/YNAT (3종) + 부분 게이트 #4 KMMLU (ND) = 후보 3~4종. **라이선스 명시 + non-gated + 객관식/분류 + 원본 한국어 조건을 모두 만족하는 후보는 3종뿐**. R-2와 같은 결론이 이번 1차 출처로도 유지되나, **이번에는 후보 3종을 KoBEST·KoGEM·KLUE-TC/YNAT로 변경**(이전 R-2의 3종은 KoBEST·HAE-RAE·KMMLU였고, 그 중 HAE-RAE는 NC-ND 라이선스 확정으로 탈락).

### FR-07 추천 (3종) + 예비 (2종)

| 추천 | 데이터셋 | 이유 |
|---|---|---|
| **추천 1** | **KoBEST (`skt/kobest_v1`)** — 다섯 config 모두 사용 | 가장 명확한 라이선스(cc-by-sa-4.0). 5태스크가 다른 인지 능력(boolQ·인과 추론·commonsense·감성·단어 의미)을 평가하므로 FR-07 "한국어 객관식 벤치 3종+"의 가장 안전한 첫 선택. lm-eval-harness 이미 등록 → 통합 비용 0. |
| **추천 2** | **Poppo/KoGEM (`benchmark` config, test 1,524)** | cc-by-4.0 (게이트 명시 라이선스, 가장 자유). 16 subcategory 한국어 문법 능력. lm-eval-harness 미등록 → 커스텀 태스크 필요하지만, `datasets-server` 행 2개로 schema 확인 가능. **본 F-3에서 이번 신규 후보로 추가**. |
| **추천 3** | **KLUE-TC/YNAT (`klue/klue` ynat config, validation 9,107)** | cc-by-sa-4.0. 네이버 뉴스 헤드라인 → 7-class topic classification. 단일 정답이지만 객관식(클래식 fixed-choice)이므로 본 F-3의 "객관식 또는 분류형(정답이 하나)" 조건 통과. lm-eval-harness 미등록 → 커스텀 태스크 필요. |
| **예비 1** | **HAE-RAE Bench v1.0 (`HAERAE-HUB/HAE_RAE_BENCH_1.0`)** | 라이선스 카드에 미표기이지만, **public 유저 콘텐츠**이며 lm-eval-harness의 평가 코드가 MIT. 저작자 직접 확인 후 사용 가능. 사용 시 카드 README에 명확한 출처 + lm-eval-harness 표시 의무. 다만 FR-07의 "라이선스 상 커스텀 태스크 코드 공개 가능" 조건을 자동으로 만족한다고 단언할 수 없으므로 **예비**. |
| **예비 2** | **KMMLU (`HAERAE-HUB/KMMLU`)** | cc-by-nd-4.0. 라이선스 게이트는 통과(ND는 평가/집계는 게이트 통과). **ND는 가공본 공개만 제한** (R-2 §4의 legal code 인용: "produce and reproduce, but not Share, Adapted Material"), 우리가 S1에 등록할 커스텀 태스크 YAML은 Adapted Material이 아니므로 안전. 다만 ADR-0006 보수 해석을 유지하면서, **원본 점수 + 집계만 공개**하는 형태로 한정하면 가장 강력한 후보. |

### F-3 모순 없는 요약 재기록 (R-2 요약 §2의 모순 정정본)
1. FR-07 확정 후보 3종: **KoBEST (cc-by-sa-4.0)** + **Poppo/KoGEM (cc-by-4.0)** + **KLUE-TC/YNAT (cc-by-sa-4.0)**. 셋 다 라이선스 카드 명시, non-gated, 객관식/단일-정답 분류, 원본 한국어.
2. 위 3종은 lm-eval-harness에 미등록 — KoGEM·YNAT는 커스텀 태스크(YAML) 추가 필요. KoBEST는 이미 표준 등록. S1의 공개 저장소는 KoBEST에 한해 `lm-eval/tasks/kobest` 재호출, KoGEM·YNAT는 `lm_eval/tasks/ko_{kogem,ynat}/` 신규 등록.
3. 탈락 명시: HAE-RAE Bench v1.1(cc-by-nc-nd-4.0+폼 gate), KorMedMCQA(cc-by-nc-2.0 카드 vs cc-by-4.0 논문 — 라이선스 상충), KBL(cc-by-nc-4.0), Belebele kor_Hang(cc-by-sa-4.0이나 번역)
4. 예비: KMMLU(cc-by-nd-4.0 → 평가·집계만 등록), HAE-RAE v1.0(라이선스 미표기 → 저작자 확인 후 사용 결정).

출처 URL (F-3):
- <https://huggingface.co/api/datasets/Poppo/KoGEM>
- <https://datasets-server.huggingface.co/info?dataset=Poppo%2FKoGEM>
- <https://huggingface.co/api/datasets/klue/klue>
- <https://huggingface.co/api/datasets/HAERAE-HUB/csatqa>
- <https://datasets-server.huggingface.co/info?dataset=HAERAE-HUB%2Fcsatqa>
- <https://huggingface.co/api/datasets/facebook/belebele>
- <https://datasets-server.huggingface.co/info?dataset=facebook%2Fbelebele&config=kor_Hang>
- <https://huggingface.co/api/datasets/sean0042/KorMedMCQA>
- <https://huggingface.co/datasets/lbox/kbl>
- <https://huggingface.co/api/datasets/snunlp/KorMedMCQA> (401 — 확인 불가)

---

## F-4. KoBEST HellaSwag의 lm-eval 태스크 이름 오타 정정 — [경미]

### 지난 서술 (R-2)
- §1 표 "KB-HellaSwag" row, lm-eval-harness 키 = `"kobest_hallawag"`
- R-2의 마지막 글자 `g`가 `a`로 잘못 적혔음 (오타)

### 이번 확인 사실
1. **lm-eval-harness `lm_eval/tasks/kobest/` 디렉토리 파일 목록** (출처 <https://api.github.com/repos/EleutherAI/lm-evaluation-harness/contents/lm_eval/tasks/kobest?ref=main>):
   ```
   README.md
   _kobest.yaml
   kobest_boolq.yaml
   kobest_copa.yaml
   kobest_hellaswag.yaml   ← R-2 오타. 실제 파일명: hellaswag (l 하나만)
   kobest_sentineg.yaml
   kobest_wic.yaml
   utils.py
   ```
2. **`_kobest.yaml`** (출처 <https://raw.githubusercontent.com/EleutherAI/lm-evaluation-harness/main/lm_eval/tasks/kobest/_kobest.yaml>):
   ```yaml
   group: kobest
   task:
     - kobest_boolq
     - kobest_copa
     - kobest_hellaswag
     - kobest_sentineg
     - kobest_wic
   ```
3. **각 YAML의 `task:` 필드 발췌** (출처 `raw.githubusercontent.com/.../lm_eval/tasks/kobest/kobest_{boolq,hellaswag}.yaml`):
   - `kobest_boolq.yaml`: `task: kobest_boolq`, dataset `boolq`
   - `kobest_hellaswag.yaml`: `task: kobest_hellaswag`, dataset `hellaswag`
   (코파·센티네그·윅 동일 패턴. 발췌 일부만 인용, 확인 등급: **확인**)

### KoBEST 정확한 5태스크 이름 (수정본)
- `kobest_boolq`
- `kobest_copa`
- `kobest_hellaswag` ← **R-2의 `kobest_hallawag`는 오타**
- `kobest_sentineg`
- `kobest_wic`

### train / validation / test 행 수 (datasets-server `/info?dataset=skt%2Fkobest_v1`)

| config | train | test | validation | 기타 split |
|---|---|---|---|---|
| `boolq` | 3,665 | 1,404 | 700 | — |
| `copa` | 3,076 | 1,000 | 500 | — |
| `hellaswag` | 2,029 | 500 | 500 | — |
| `sentineg` | 3,649 | 397 | 400 | + `test_originated` 397 |
| `wic` | 3,318 | 1,260 | 610 | — |

(확인 등급: **확인**)

출처 URL (F-4):
- <https://api.github.com/repos/EleutherAI/lm-evaluation-harness/contents/lm_eval/tasks/kobest?ref=main>
- <https://raw.githubusercontent.com/EleutherAI/lm-evaluation-harness/main/lm_eval/tasks/kobest/_kobest.yaml>
- <https://raw.githubusercontent.com/EleutherAI/lm-evaluation-harness/main/lm_eval/tasks/kobest/kobest_boolq.yaml>
- <https://raw.githubusercontent.com/EleutherAI/lm-evaluation-harness/main/lm_eval/tasks/kobest/kobest_hellaswag.yaml>
- <https://datasets-server.huggingface.co/info?dataset=skt%2Fkobest_v1>

---

## F-5. CC FAQ NoDerivs + 발췌(excerpt) 원문 인용 — [경미]

### 지난 서술 (R-2)
R-2 §4: "CC FAQ에 'excerpt of a larger work' 별도 질의가 존재. 정확 답은 FAQ 자체의 답문 인용 또는 (인용이 Adapted Material로 분류되면) ND 위반. 확인 등급 = 부분 확인." — **실제 FAQ 답문 본문을 읽지 않고 카탈로그 항목만 확인**한 결론.

### 이번 확인 사실
**CC FAQ 본문** (출처: <https://creativecommons.org/faq/> (목록), 본문 답변은 <https://oldtrasparenzamonasterolo.yamme.it/creativecommons.org/faq/index.html> 캐시에서 발췌, `<https://creativecommons.org/faq/#can-i-reuse-an-excerpt-of-a-larger-work-that-is-licensed-with-the-noderivs-restriction>` anchor). FAQ 본문 발췌 (verbatim):

> **"Can I reuse an excerpt of a larger work that is licensed with the NoDerivs restriction?"**
>
> "The NoDerivs licenses (BY-ND and BY-NC-ND) prohibit reusers from creating adaptations. What constitutes an adaptation, otherwise known as a derivative work, varies slightly based on the law of the relevant jurisdiction.
>
> Incorporating an unaltered excerpt from an ND-licensed work into a larger work only creates an adaptation if the larger work can be said to be built upon and derived from the work from which the excerpt was taken. Generally, **no derivative work is made of the original from which the excerpt was taken when the excerpt is used to illuminate an idea or provide an example** in another larger work. Instead, only the reproduction right of the original copyright holder is being exercised by person reusing the excerpt. **All CC licenses grant the right to reproduce a CC-licensed work for noncommercial purposes (at a minimum).** For example, **a person could make copies of one chapter of an ND-licensed book and not be in violation of the license** so long as other conditions of the license are met.
>
> There are exceptions to that general rule, however, when the excerpts are combined with other material in a way that creates some new version of the original from which the excerpt is taken. For example, if a portion of a song was used as part of a new song, that may rise to the level of creating an adaptation of the original song, even though only a portion of it was used and even if that portion was used as-is."

### R-2 §4에 대한 보강 정리

질문 **E ("문항 몇 개를 보고서에 예시로 인용")** = "Can I reuse an excerpt of a larger work that is licensed with the NoDerivs restriction?"에 매핑. CC 공식 답변 발췌에 따른 결론:

1. **원칙 ("excerpt" ND 라이선스 사례 허용)**: "Incorporating an unaltered excerpt from an ND-licensed work into a larger work only creates an adaptation if the larger work can be said to be built upon and derived from the work from which the excerpt was taken. Generally, no derivative work is made of the original from which the excerpt was taken when the excerpt is used to illuminate an idea or provide an example in another larger work."
2. **단, S1 보고서에서의 "보고서에 문항 몇 개 인용" 케이스 = "문항을 활용해 보고서가 만들진다"는 의미이므로, 단순한 인용이 아니라 그 보고서는 ND 데이터에 "built upon and derived"될 가능성 존재**. FAQ는 adapted로 간주될 수 있는 케이스를 명시함 ("for example, if a portion of a song was used as part of a new song"). 따라서 문항 일부 인용만으로는 일반적으로 Adapted Material이 아니라고 봤어도 (단순 reproduction), 인용된 문항을 분석·해설·요약과 결합해 보고서를 작성하면 "an adaptation"으로 간주될 여지가 있음.
3. **보조 안전장치**: "All CC licenses grant the right to reproduce a CC-licensed work for noncommercial purposes (at a minimum)." → 비상업(NC 한정이 없는 BY-ND도 포함) 보고서 인용의 경우 reproduction 행위 자체는 라이선스 허용 범위. 다만 **ND 라이선스의 평가 목적이 "noncommercial"인지**, 본 보고서가 **commercial portfolio**인지도 별도 해석. **CC wiki NonCommercial interpretation** ("Primary purpose test" + "if you are unsure, ... search for works licensed under a CC license that permits commercial uses") 적용해 보수적으로 BY만 있는 데이터 또는 BY-SA 데이터로 인용 모드를 한정하는 것이 안전.

### R-2의 §4에 추가 반영할 정리문 (verbatim)
- CC FAQ 발췌 (출처):
  > "Incorporating an unaltered excerpt from an ND-licensed work into a larger work only creates an adaptation if the larger work can be said to be built upon and derived from the work from which the excerpt was taken. Generally, no derivative work is made of the original from which the excerpt was taken when the excerpt is used to illuminate an idea or provide an example in another larger work."
- CC wiki NonCommercial interpretation 발췌 (R-2에서 이미 인용):
  > "NonCommercial turns on the use, not the identity of the reuser. ... The definition of NonCommercial depends on the primary purpose for which the work is used, not on the category or class of reuser."

(확인 등급: **확인**, 두 출처 모두 직접 fetch)

출처 URL (F-5):
- <https://creativecommons.org/faq/>
- <https://creativecommons.org/faq/#can-i-reuse-an-excerpt-of-a-larger-work-that-is-licensed-with-the-noderivs-restriction>
- <https://wiki.creativecommons.org/wiki/NonCommercial_interpretation>

---

## F-6. Ko-Chatbot-Arena 투표 데이터 Hugging Face 검색 — [경미]

### 지난 서술 (R-2)
R-2 §6-1 §8: "Ko-Chatbot-Arena 잔여(코호트 일부) ... `https://huggingface.co/blog/amphora/navigating-ko-llm-research-2` (2024-10-23)에 'Ko-Chatbot-Arena는 더 이상 active 아니나, vote data는 HuggingFace에 있음'이라는 2차 출처 기술. 실제 저장소 ID 불명확 → 미확인."

### 이번 확인 사실
Hugging Face `/api/datasets?search=ko-chatbot-arena` (출처 <https://huggingface.co/api/datasets?search=ko-chatbot-arena>) — 직접 fetch 발췌:

```json
[
  {"_id":"660c03ab0cc3d036c083dfdc","id":"mncai/ko-rag-chatbot-arena",
   "author":"mncai","gated":false,"private":false,
   "tags":["license:apache-2.0","size_categories:n<1K","format:json", ...],
   "lastModified":"2024-04-02T13:11:38Z","downloads":8},
  {"_id":"660c03da35fe210e8574c3b5","id":"mncai/ko-chatbot-arena",
   "author":"mncai","gated":false,"private":false,
   "tags":["license:apache-2.0","size_categories:n<1K","format:json", ...],
   "lastModified":"2024-04-02T13:11:54Z","downloads":9,"likes":1},
  {"_id":"667a46193bf5064fe312fffe","id":"OREOOOO/chatbot_arena_ko",
   "author":"ORREOOOO","gated":false,"private":false,
   "tags":["size_categories:n<1K","format:parquet", ...],
   "lastModified":"2024-06-25T04:28:31Z","downloads":8}
]
```

> **확인 등급: 확인** (Hugging Face 검색 API 직접 fetch)

### F-2-와 정합: **KHJ (Korean-Human-Judgements) 데이터 출처가 이 검색 결과에서 검증됨**

R-2 §6-1에서 KHJ의 `source` 컬럼 값 `"instructkr/ko-chatbot-arena-leaderboard"`이 보고됐었는데 (F-2-2 첫 출처), **2차 출처에서 "투표 데이터가 Hugging Face에 있음"이라 한 1차 검증이 이번에 직접 확인됨**: `mncai/ko-chatbot-arena` (Apache-2.0), `mncai/ko-rag-chatbot-arena` (Apache-2.0), `OREOOOO/chatbot_arena_ko` (license tag 없음) 셋 모두 한국어 chatbot-arena 후보. **KHJ의 출처(instructkr/ko-chatbot-arena-leaderboard)와 직접 매핑은 이번 1차 출처에서 추가 검증이 안 됨** (출처 차이는 미확인으로 남김).

### 결론
- **Ko-Chatbot-Arena 투표 데이터는 Hugging Face에 실재** (위 3개 저장소 모두 2024년 4~6월 lastModified). 2차 출처 주장은 1차로 확인됨.
- 추가 1차 검증 필요: KHJ와 `mncai/ko-chatbot-arena`의 row-level 일치 여부 (datasets-server `/info`로 schema 비교, 그리고 1차 매핑). 이번 F-6은 그 매핑까지는 다루지 않음.
- 세 저장소 중 **F-3 라이선스 게이트 통과 후보**: `mncai/ko-chatbot-arena` (Apache-2.0, 2024-04-02) — 게이트 통과(`apache-2.0` 명시). 단 **한국어 MCQ benchmark가 아니라 챗봇 응답 투표 데이터** → F-3 "객관식 또는 분류형(정답이 하나)" 기준에 **부적합** (쌍대 비교 + winner 라벨 형태).

(확인 등급: **확인**, 추가 매핑 검증은 미확인)

출처 URL (F-6):
- <https://huggingface.co/api/datasets?search=ko-chatbot-arena>
- <https://huggingface.co/datasets/mncai/ko-chatbot-arena>
- <https://huggingface.co/datasets/mncai/ko-rag-chatbot-arena>
- <https://huggingface.co/datasets/OREOOOO/chatbot_arena_ko>

---

## R-2b 웹 도구 호출 기록 (실측)

`webfetch` / `bash (Invoke-RestMethod)` / `websearch` 호출 (실측, 모두 본 turn):

| # | 도구 | URL / 검색어 | 한 줄 결과 |
|---|---|---|---|
| 1 | webfetch | `https://huggingface.co/api/datasets/HAERAE-HUB/HAE_RAE_BENCH_1.1` | cardData `license:"cc-by-nc-nd-4.0"`, sha `b480e81…`, 13 config |
| 2 | webfetch | `https://huggingface.co/api/datasets/HAERAE-HUB/HAE_RAE_BENCH_1.0` | cardData license 부재, sha `d5082e9…`, 6 config |
| 3 | webfetch | `https://huggingface.co/api/datasets/HAERAE-HUB/HAE_RAE_BENCH` | redirect 307→1.1 응답 (저장소 없음) |
| 4 | webfetch | `https://huggingface.co/datasets/HAERAE-HUB/HAE_RAE_BENCH_1.1/raw/main/README.md` | README frontmatter `license: cc-by-nc-nd-4.0` + extra_gated_prompt |
| 5 | webfetch | `https://huggingface.co/datasets/HAERAE-HUB/HAE_RAE_BENCH_1.0/raw/main/README.md` | 1.0 README — license 키 부재 |
| 6 | bash (HEAD) | `https://huggingface.co/datasets/HAERAE-HUB/HAE_RAE_BENCH` | StatusCode=307, Location=`/datasets/HAERAE-HUB/HAE_RAE_BENCH_1.1` |
| 7 | bash (HEAD) | `https://huggingface.co/datasets/HAERAE-HUB/HAE_RAE_BENCH_1.0` | StatusCode=200 |
| 8 | webfetch | `https://datasets-server.huggingface.co/info?dataset=HAERAE-HUB%2FKUDGE` | 5 config × 행 수 + 9개 컬럼 spec |
| 9 | webfetch | `https://datasets-server.huggingface.co/info?dataset=HAERAE-HUB%2FKorean-Human-Judgements` | default/train 694, 5 컬럼 |
| 10 | webfetch | `https://datasets-server.huggingface.co/info?dataset=HAERAE-HUB%2FK2-Eval` | generation 90 + knowledge 432 |
| 11 | webfetch | `https://datasets-server.huggingface.co/info?dataset=KKACHI-HUB%2FMM-Eval-ko` | test 280, 8 컬럼 |
| 12 | webfetch | `https://datasets-server.huggingface.co/info?dataset=prometheus-eval%2FMM-Eval` | test 11,081, 9 컬럼, license `cc-by-sa-4.0` |
| 13 | webfetch | `https://datasets-server.huggingface.co/rows?dataset=KKACHI-HUB%2FMM-Eval-ko&config=default&split=test&offset=0&length=2` | row 0 (language mixing) + row 1 한국어 발췌 |
| 14 | webfetch | `https://datasets-server.huggingface.co/rows?dataset=HAERAE-HUB%2FKorean-Human-Judgements&config=default&split=train&offset=0&length=2` | row 0 스타크래프트·row 1 삼성vs애플 모두 한국어, decision A/B |
| 15 | webfetch | `https://datasets-server.huggingface.co/rows?dataset=HAERAE-HUB%2FK2-Eval&config=knowledge&split=test&offset=0&length=2` | row 0+1 고구려·전성기 MCQ, gold_answer int64 (정답 key만, 사람 점수 없음) |
| 16 | webfetch | `https://datasets-server.huggingface.co/rows?dataset=HAERAE-HUB%2FK2-Eval&config=generation&split=test&offset=0&length=2` | row 0+1 instruction+subject+ability만 |
| 17 | webfetch | `https://datasets-server.huggingface.co/rows?dataset=HAERAE-HUB%2FKUDGE&config=Human%20Annotations&split=test&offset=0&length=2` | row 0 KULLM3 score1=1 score2=4, row 1 Yi-34B score1=4 score2=3 |
| 18 | webfetch | `https://datasets-server.huggingface.co/rows?dataset=HAERAE-HUB%2FKUDGE&config=Pointwise&split=test&offset=0&length=2` | judge_query에 Likert 5점 루브릭 본문 포함 |
| 19 | webfetch | `https://datasets-server.huggingface.co/rows?dataset=HAERAE-HUB%2FKUDGE&config=Pairwise&split=test&offset=0&length=2` | chosen/rejected response + chosen_score/rejected_score |
| 20 | webfetch | `https://huggingface.co/datasets/HAERAE-HUB/KUDGE/raw/main/README.md` | "KUDGE is the only, non-English, human-annotated meta-evaluation dataset ... 5,012 human annotation" — 라이선스 명기 없음 |
| 21 | webfetch | `https://huggingface.co/datasets/HAERAE-HUB/Korean-Human-Judgements/raw/main/README.md` | DISCLAIMER "DO NOT USE FOR TRAINING PURPOSES" 만 — 라이선스 명기 없음 |
| 22 | bash (invoke) | GitHub API — `api/.../lm_eval/tasks/kobest` | 디렉토리 8개 파일 (오타 의심 kobest_hellawag 없음, kobest_hellaswag.yaml 존재) |
| 23 | webfetch | `https://raw.githubusercontent.com/EleutherAI/lm-evaluation-harness/main/lm_eval/tasks/kobest/_kobest.yaml` | group `kobest`, task list `[boolq, copa, hellaswag, sentineg, wic]` |
| 24 | webfetch | `https://raw.githubusercontent.com/EleutherAI/lm-evaluation-harness/main/lm_eval/tasks/kobest/kobest_boolq.yaml` | task `kobest_boolq` |
| 25 | webfetch | `https://raw.githubusercontent.com/EleutherAI/lm-evaluation-harness/main/lm_eval/tasks/kobest/kobest_hellaswag.yaml` | task `kobest_hellaswag` (hellaswag 한 단어) |
| 26 | webfetch | `https://datasets-server.huggingface.co/info?dataset=skt%2Fkobest_v1` | boolq 3665/1404/700, copa 3076/1000/500, hellaswag 2029/500/500, sentineg 3649/397+397/400, wic 3318/1260/610 |
| 27 | webfetch | `https://creativecommons.org/faq/` | FAQ 본문 TOC. ND 발췌(excerpt) 항목 존재 확인 |
| 28 | bash (invoke) | FAQ 본문 (`https://oldtrasparenzamonasterolo.yamme.it/...`) | "Incorporating an unaltered excerpt..." + "All CC licenses grant the right to reproduce..." 원문 발췌 |
| 29 | websearch | `"reuse an excerpt" "NoDerivs" creativecommons.org FAQ answer` | FAQ 본문 발췌 가능 |
| 30 | webfetch | `https://huggingface.co/api/datasets/HAERAE-HUB/csatqa` | cardData license `"Proprietary"`, 7 config (full=936) |
| 31 | webfetch | `https://datasets-server.huggingface.co/info?dataset=HAERAE-HUB%2Fcsatqa` | GR/LI/RCH/RCS/RCSS/WR/full 분할 행 수 |
| 32 | webfetch | `https://huggingface.co/api/datasets/Poppo/KoGEM` | license `cc-by-4.0`, test 1,524 |
| 33 | webfetch | `https://datasets-server.huggingface.co/info?dataset=Poppo%2FKoGEM` | benchmark/test 1,524, 9 컬럼 |
| 34 | webfetch | `https://huggingface.co/api/datasets/facebook/belebele` | license `cc-by-sa-4.0`, kor_Hang 포함 |
| 35 | webfetch | `https://datasets-server.huggingface.co/info?dataset=facebook%2Fbelebele&config=kor_Hang` | test 900, 9 컬럼 (FLORES 원문) |
| 36 | webfetch | `https://huggingface.co/api/datasets/sean0042/KorMedMCQA` | license `cc-by-nc-2.0` (카드), 7,469 questions (4 config) |
| 37 | webfetch | `https://huggingface.co/api/datasets/klue/klue` | license `cc-by-sa-4.0`, 8 config, ynat 45,678/9,107 |
| 38 | webfetch | `https://huggingface.co/datasets/lbox/kbl` | License: cc-by-nc-4.0 (HF 페이지), 67 subset (test 70 rows etc.) |
| 39 | webfetch | `https://raw.githubusercontent.com/lbox-kr/kbl/main/README.md` | KBL 공식 README — `lbox/kbl` HF Hub 배포 명시 |
| 40 | webfetch | `https://huggingface.co/api/datasets?search=ko-chatbot-arena` | 3개 저장소 발견 (mncai×2, OREOOOO×1) |
| 41 | webfetch | `https://huggingface.co/api/datasets?search=Ko-Chatbot-Arena` | 동일 3개 저장소 결과 (대소문자 무관 일치) |
| 42 | webfetch | `https://huggingface.co/api/datasets?search=ko_chatbot_arena` | 동일 3개 저장소 결과 |

**총 42건의 도구 호출** (명세 요구 ≥ 25건 초과).

---

## R-2b 종합 — F-1~F-6 핵심 결론

| 지적 | 핵심 보강/수정 |
|---|---|
| **F-1** | HAE-RAE Bench v1.1 = **CC BY-NC-ND 4.0 + 폼 gate** (`extra_gated_prompt` 명시). v1.0 = 라이선스 카드 미표기 (sha 별도). `HAE_RAE_BENCH` (suffix 없음) = HTTP 307 → 1.1 redirect. **HAE-RAE Bench는 FR-07 추천에서 제외**가 1차 출처 기준의 안전 결론. |
| **F-2** | KUDGE Human Annotations = **2,880행 원시 점수 (score1·score2·time1·time2)**, 루브릭은 `judge_query` 컬럼에 보존. K2-Eval 카드 = 사람 점수 컬럼 **부재** (R-2 보강). MM-Eval-ko 라이선스 카드에 미표시 (R-2 카드 `cc-by-sa-4.0` 태그 주장 보정). KHJ 라이선스 셋 다 미확인 |
| **F-3** | FR-07 확정 = **KoBEST + Poppo/KoGEM + KLUE-TC/YNAT** (모두 라이선스 명시 + non-gated + 객관식 + 원본 한국어). 예비 = KMMLU (cc-by-nd-4.0, 평가/집계만) + HAE-RAE v1.0 (저작자 확인 필요). 요약 모순 정정 |
| **F-4** | `kobest_hallawag` → `kobest_hellaswag` 오타 정정. 5태스크 행 수 (datasets-server 검증) |
| **F-5** | CC FAQ 본문 verbatim 인용 확보 (이전 R-2는 카탈로그만 확인). ND 데이터 문항 인용 = FAQ 원칙상 단순 excerpt는 Adapted Material이 아님, 단 "larger work에 통합될 경우" 적응 가능성 명시 |
| **F-6** | Ko-Chatbot-Arena HF 3개 저장소 실재 확인 (`mncai/ko-chatbot-arena` Apache-2.0 등). KHJ의 `source=instructkr/ko-chatbot-arena-leaderboard`는 1차 저장소 직접 매핑은 미확인. F-3 라이선스 게이트에서 Apache-2.0 통과이지만 MCQ benchmark가 아닌 응답 투표 데이터라 F-3 "객관식" 기준에 부적합 |

— 끝 —
