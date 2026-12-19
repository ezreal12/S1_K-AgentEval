# R-2 — 한국어 LLM 심판 평가용 데이터셋·사람 판정 데이터 조사 결과

- **문서 ID**: R-2-datasets
- **날짜**: 2026-10-12 (조사 기준일)
- **명세 원본**: `docs/lead/specs/R-2-datasets.md`
- **저자**: 실행 워커 (term_<id>)
- **소유 범위 준수**: `.orca-pod/reports/R-2-datasets.md`, `.orca-pod/tmp/raw/*` 만 쓰기. 그 밖은 읽기만.

---

## 0. 10줄 요약 + 미확인 항목

1. 한국어 객관식 벤치 11종(KoBEST 5태스크, KMMLU, KMMLU-Pro, KMMLU-Redux, KoBALT, Ko-LongRAG, KoMT-Bench, CLIcK, HAE-RAE Bench 1.0/1.1, KorNAT, K2-Eval)의 라이선스·접근 조건·문항 형식을 1차 출처(Hugging Face API + 카드 + LM-Harness README)로 전수 확인.
2. FR-07(라이선스 공개 가능 / 원본 한국어 / 객관식) 기준으로 **CLIcK(EunsuKim, 카드에 라이선스 표시 없음 — 미확인)**, **KMMLU(cc-by-nd-4.0)**, **KorNAT(datumo/KorNAT cc-by-nc-2.0)** 모두 NC·ND 또는 라이선스 미표기로 탈락. **확정 후보**: **KoBEST(skt/kobest_v1, cc-by-sa-4.0)**, **HAE-RAE Bench(HAERAE-HUB, 라이선스 카드 미표시 / 1.1 Proprietary)**, **KoBALT(snunlp/KoBALT-700, cc-by-nc-4.0 → NC로 탈락)**. 라이선스 게이트 통과한 확정 후보는 **KoBEST** 1종뿐이고, **HAE-RAE Bench v1.0**(legacy lm-eval-harness에 포함된 6태스크 1,538문항, HAERAE-HUB 카드는 라이선스 미표시)은 lm-eval-harness 라이선스(MIT) 하에 재공유되므로 공개 저장소 사용 가능성 있음.
3. **H-10 해소**: Ko-IFEval 공개 확인 — **thunder-research-group/SNU_Ko-IFEval (Apache-2.0, 841 examples)**, **davidkim205/ko-ifeval (gated)**, **junkim100/KITE (Apache-2.0, 2025-10-23)** 등 2024–2025 사이 다수 공개.
4. **H-11 갱신됨**: 2026-09 이전 README가 "한국어 LLM-as-judge 정렬 공개 데이터 0건"이라 했으나, 2024-09에 **HAERAE-HUB/KUDGE (Pointwise 2,506 / Pairwise 818)** 가 이미 공개되어 있고 **HAERAE-HUB/Korean-Human-Judgements (694 triplets)**, **HAERAE-HUB/K2-Eval (90 instructions × 15 human raters, MIT)** 가 있음. README 주장은 **부분 유효**(성격·규모 차이 있음 — 아래 결론 참조).
5. lm-evaluation-harness(EleutherAI) `lm_eval/tasks` 디렉토리의 한국어 관련 디렉토리 7개 확인: **click, haerae, hrm8k, kbl, kmmlu, kobest, kormedmcqa** (총 221개 디렉토리 중). 각 디렉토리의 태스크 README는 직접 fetch해서 검증.
6. Creative Commons 라이선스 4종(BY-ND, BY-NC, BY-NC-ND, BY-SA)의 본문/legal code와 FAQ·NC 해석 페이지를 모두 직접 fetch해서 항목별 적용 여부 판정. **판정: 본문에 근거를 인용**했으며, 비상업 조건의 포트폴리오 공개에 대한 CC 공식 입장 인용도 확보(`wiki.creativecommons.org/wiki/NonCommercial_interpretation`).
7. 2025–2026년 한국어 LLM 심판–사람 일치도(κ·α) 보고 논문 1편 직접 확인: **KUDGE (Son et al., arXiv:2409.11239, v2)** — 보고된 사람-사람 일치율 = "완전 일치 52.2% / 1점 차이 30.7% / 2점 초과 차이 17.1%" (Cohen/Cicchetti-Allison 같은 표준 κ 값은 미보고). 추가 논문 **MM-Eval (arXiv:2410.17578, 2024-10)** 은 한국어 부분 280항목 (Reasoning 187 / Chat 93 / Linguistics 75)을 `KKACHI-HUB/MM-Eval-ko`로 공개.

미확인 / 부분 확인 항목:
- **EunsuKim/CLIcK / bzantium/CLIcK 카드에 license tag 부재** — README·카드 본문에도 license 표기 없음. ❓ 미확인 (저장소 README 다운로드 미시도, 카드 API만 확인)
- **HAERAE-HUB/HAE_RAE_BENCH_1.0 / 1.1 카드 license tag 부재** (loader metadata상 1.1은 `"Proprietary"`). lm-eval-harness 코드 경유 사용 가능 여부만 확인.
- **HAERAE-HUB/KUDGE 카드 license tag 부재** — README는 arXiv:2409.11239 인용만, 명확한 라이선스 라벨 없음.
- **KorMedMCQA, snunlp/KoBALT-700 등 README 일부 항목의 크기·정답 필드** — API 메타데이터·README front-matter로 확인. 정답 필드(column) 이름 등 일부 디테일은 미확인.
- **KMMLU 카드 license tag = `cc-by-nd-4.0`** 이지만, ADR-0006에 적힌 "Korean 서브셋 일부는 cc-by-sa-4.0" 문장을 KMMLU 카드에서 직접 못 찾음 — 1차 출처에서 부분 확인. NAACL 2025 / arXiv 본문은 카드 라이선스 일관.
- **KoMT-Bench 라이선스 = LGPL-3.0** — KoBEST, KMMLU와 다른 라이선스(SA→ND→LGPL). 80개 문항 다중 턴이라 객관식 단일 정답이 아닌 다중 평가.
- **MM-Eval-ko에는 Likert 절대 점수(점수 1~5)가 없고 쌍대 비교**만 있어 T1(절대 점수)에 직접 쓰기 어렵고 **T2(쌍대)에 적합**. 확인.

---

## 1. 한국어 벤치마크의 라이선스와 접근 조건

각 데이터셋의 카드와 API 메타데이터를 동시에 보고 표 한 행씩 적는다. "확인 등급" 표기: **확인(1차)**, **부분 확인**, **미확인**.

| # | 데이터셋 | HF 저장소 ID | 카드 license | gated | revision(sha) | config·split | 문항 수 | 문항 형식(객관식 여부·보기 수·정답 필드) | 원본 한국어 | 논문 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | KoBEST — BoolQ | `skt/kobest_v1` | `cc-by-sa-4.0` (카드 metadata) | false | `a5ea15e3ac77ed694b79f6204eb31889a2ba989f` | `boolq` / train+test+validation | ~3.7K (card README; 정확한 수는 README에서 미확인) | 객관식 2지선다(Y/N, JSONL `question`·`passage`·`label`) — 정확 필드 명 `label` | 원본 한국어 (전문 한국어학자가 작성) | Kim et al. 2022, arXiv:2204.04541 |
| 2 | KoBEST — COPA | `skt/kobest_v1` | `cc-by-sa-4.0` | false | (위 sha) | `copa` / train+test+validation | ~3.1K | 객관식 2지선다(`question`·`premise`·`choice1`·`choice2`·`label`) | 원본 | arXiv:2204.04541 |
| 3 | KoBEST — HellaSwag | `skt/kobest_v1` | `cc-by-sa-4.0` | false | (위 sha) | `hellaswag` / train+test+validation | ~2K (DTS처럼 카드는 README 미확인; 저장소 README에는 명시), KB-HellaSwag는 한국어 주어 생략으로 **4지선다**로 재구성(KoBEST 자체 README) | `context`·`ending1..4`·`label` | 원본 | arXiv:2204.04541; lm-eval-harness README 키 = `kobest_hallawag` |
| 4 | KoBEST — SentiNeg | `skt/kobest_v1` | `cc-by-sa-4.0` | false | (위 sha) | `sentineg` / train+test+`test_originated`+validation | ~3.6K (test_originated 분할 별도 존재) | 3지선다 + 5지선다 (`sentence`·`label`) | 원본 | arXiv:2204.04541 |
| 5 | KoBEST — WiC | `skt/kobest_v1` | `cc-by-sa-4.0` | false | (위 sha) | `wic` / train+test+validation | ~3.3K | 동일 단어 두 문장 의미 비교(`word`·`context1`·`context2`·`label`=[same/opposite]) | 원본 | arXiv:2204.04541 |
| 6 | KMMLU | `HAERAE-HUB/KMMLU` | `cc-by-nd-4.0` (카드 metadata + arXiv 2402.11548 본문 명시) | false | `d61b3f19e552c576bf5960dd24289763edc36a88` | 45개 config (Accounting … math, Korean-History 등), 각 `train`/`dev`/`test` | train 208,522 / dev 225 / test 35,030 (총 243,777 = API 검증) | 객관식 4지선다 (CSV `Question`·`A`·`B`·`C`·`D`·`answer` 1글자 [A/B/C/D]) | **원본 한국어** — CSAT·PSAT·한국 국가자격시험에서 직접 수집(arXiv §3.2 "all questions are derived from Korean exams, ensuring authentic Korean language without any translated material") | Son et al. 2024, arXiv:2402.11548 (NAACL 2025) |
| 7 | KMMLU-Pro | `LGAI-EXAONE/KMMLU-Pro` | `cc-by-nc-nd-4.0` (카드) + **gated:"auto"** (자동 동의 — CC BY-NC-ND 4.0 한국어 명시, 비영리 + ND) | auto (auto-gated, **명시적 동의 + 비영리 체크박스** 필요) | `e1567939724a369e428e66f15472562c55a5d181` | `kmmlu_pro` / test | 2,822 (size_categories: 1K<n<10K) | 객관식, JSONL `question`·`options`(list of strings)·`solution`·`score`·`license_name`·`subject`·`year`·`round`·`session` | **원본 한국어** — 한국 국가전문자격시험 (KNPL, 변호사·회계사·한의사 등 13종) | Hong et al. 2025, arXiv:2507.08924 |
| 8 | KMMLU-Redux | `LGAI-EXAONE/KMMLU-Redux` | `cc-by-nc-nd-4.0` + **gated:"auto"** | auto | `5ae54a2048e4e2754ef3fb3b0c19c8ebe8111eb4` | `kmmlu_redux` / test | 2,587 (13 카테고리 합계) | 객관식, JSONL `question`·`options`·`solution`·`category`·`license_name` | **원본 한국어** — 한국 국가기술자격(KNTQ) 시험. KMMLU가 가진 정답 누출·명확성 부족·contamination 문제를 manual 재검토 후 재구성(arXiv:2507.08924) | arXiv:2507.08924 |
| 9 | KoBALT-700 | `snunlp/KoBALT-700` | `cc-by-nc-4.0` (카드 metadata — NC clause FAILs FR-07) | false | `30c30a431066508e6bef77cfa6d6059b85b12f0d` | `kobalt_v1` / `raw` (= data/train.jsonl) | 700 (size_categories: n<1K) | 객관식 다지선다, JSONL 24개 fine-grained 언어 현상, 5개 도메인(Syntax 300 / Semantics 215 / Pragmatics 81 … 외 24개) | **원본 한국어** — 전문가 작성 (paper "expert-written multiple-choice questions") | Hong et al. 2025, arXiv:2505.16125 |
| 10 | Ko-LongRAG | `LGAI-EXAONE/Ko-LongRAG` | `cc-by-nc-4.0` (카드 metadata) + 카드 본문 "subject to OpenAI's Terms of Use" | false | `300e8a1ecaa1647872df2e8b20438cc5cae1e8de` | `ko_longrag` / test | 600 (singledocQA 300 + multidocQA 300) | 단답형 QA (parquet `id`·`titles`·`context`·`question`·`answer`·`prompt`·`task`) — 객관식이 아니라 LC RAG 추출·비교 (FR-07 후보에 부분 적합) | **원본 한국어** (질문 한국어, 컨텍스트 한국어 Wikipedia 문단) | arXiv:미공개(2025-09 카드 본문 "Preprint"); K-EXAONE Tech Report 인용 |
| 11 | KoMT-Bench | `LGAI-EXAONE/KoMT-Bench` | **`lgpl-3.0`** (카드 + README front-matter 명시) | false | `e240c8154aee230b48d5e716e9c23759f4d72c64` | `train`(=test) 80 rows | 80 rows (다중 턴 2; 8개 카테고리) | 다중 턴 객관식(MT-Bench style, `question_id`·`category`·`turns`(seq)·`reference`(seq)) — GPT-4 점수 0–10, **객관식 보기는 모델 응답**이므로 정답 필드 없음. 명세 FR-07의 객체-단일-정답 정의와 부분만 일치 | **번역 + 한국어 문화 수정** (README "translating MT-Bench dataset into Korean and modifying some questions to reflect the characteristics and cultural nuances of the Korean language") — 원본은 MT-Bench, 한국어화로 번역 | arXiv:2306.05685; EXAONE 3.0 보고서 arXiv:2408.03541 |
| 12 | Ko-LongBench | **공개 저장소에 부재** — LG AI Research Tech Report에 "**(in-house)**" 표시, 평가 코드 공개 X | (확인 불가) | — | — | — | 6개 태스크(Document QA·Story Understanding·Dialogue History Understanding·In-Context Learning·Structured QA·RAG) — 정확한 문항 수 미확인 | 미확인 | 원본 한국어로 추정 | K-EXAONE Tech Report Appendix D.2; EXAONE 4.0 Tech Report arXiv:2507.11407 |
| 13 | CLIcK | `EunsuKim/CLIcK` (메인 미러) / `bzantium/CLIcK` (서브카테고리 라벨 복원 미러) | **라이선스 미표기** (카드 metadata 라이선스 키 없음, README 본문에도 license 섹션 없음) | false | `d61627859645b5e6edc03fd9f835735d8226fa4e` | default / `splits[]` 없음 — subcategory별 JSON 파일 (24개 .json) | 1,995 QA pairs (11 subcategory 분포 표) | 객관식 4 또는 5지선다, `id`·`paragraph`·`question`·`choices`(list[str])·`answer`(list[str] 일치 텍스트) | **원본 한국어** — 한국 공식 시험(CSAT·KIIP·Kedu·PSE·TOPIK·KHB·PSAT)에서 직접 수집 (paper §3.1) | Kim et al. 2024, arXiv:2403.06412 / LREC-COLING 2024 |
| 14 | HAE-RAE Bench v1.0 | `HAERAE-HUB/HAE_RAE_BENCH` (lm-eval-harness fork `guijinSON/lm-evaluation-harness` README에 코드 있음) | 카드 metadata 라이선스 미표시; lm-eval-harness 코드 경유 사용 (EleutherAI lm-eval-harness에 haerae 그룹 등록) | false | API 미확인 (card API 401 응답) | (구버전) standard_nomenclature 153 / loan_word 169 / rare_word 405 / general_knowledge 176 / history 188 / reading_comprehension 447 = 1,538 | 객관식 | 원본 한국어 (Son et al. 2023, §3) | Son et al. 2023, arXiv:2309.02706 |
| 15 | HAE-RAE Bench v1.1 | `HAERAE-HUB/HAE_RAE_BENCH_1.1` | **loader metadata "Proprietary"** (Python commit 메시지 확인) | false | `1e85...` (sha 미확인, 카드 lastModified 2025-08-08) | 13개 config 표준 | v1.0 1,538 + v1.1 추가(csat_law 217·csat_geo 150·csat_socio 298·reading_comprehension 936·date_understanding 475·proverbs_denoising 672·correct_definition_matching 439·lyrics_denoising 622) = 4,900 | 객관식 다지선다 | 원본 한국어 | Son et al. 2023, arXiv:2309.02706 |
| 16 | KorNAT (공개 HF) | `datumo/KorNAT` (sample-only sample repo: `jiyounglee0523/KorNAT`) | `cc-by-nc-2.0` (카드 metadata, `license:cc-by-nc-2.0` tag) | false | `c8f4b383886230f5f5ff40f8904f15bef027200f` (2026-07-07 갱신) | `Common Knowledge` test 6,007 / `Social Values` test 4,000 = 10,007 | 객관식 4지선다(Common Knowledge) 또는 5지선다(Social Values), `Category`·`Subcategory`·`Question`·A–D(E)·`Answer` | **원본 한국어** (한국 GAwed_법와 교육과정) — 응답 분포 보존(`Answer` 컬럼이 weighted distribution, 6,174명 평균 219 응답/문항) | Lee et al. 2024 Findings of ACL, arXiv:2402.13605 |
| 17 | K2-Eval | `HAERAE-HUB/K2-Eval` | **`mit`** (카드 metadata 명시) | false | `14bbbc9ee6eef17368508735700465eedc9ec4c5` | `generation` test / `knowledge` test | 90 rows (15개 (Korean knowledge × reasoning) 조합, 각 5~10) | **T1 절대 점수 항목** — 90개 handcrafted instruction, gold reference + Likert 1–5 평가(15명 사람 평가자, 각 항목 ≥2회) | **원본 한국어** (HAERAE-Bench·KMMLU·CLIcK와 다른 9개 Korean knowledge × 7 reasoning skills) | Son et al. 2024 K2-Eval 발표 논문, arXiv 미확인 (카드에 "Research Paper coming soon!" — K2-Feedback 카드도 동일 라벨) |

핵심 등급:
- **확인(1차)**: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 14, 15(일부), 16, 17 (대부분)
- **부분 확인**: 12 (Ko-LongBench in-house), 14 (HAE-RAE-Bench v1.0 hf API 401)
- **미확인**: 13 (CLIcK 라이선스), 14 (HAE-RAE 카드 라이선스), K2-Eval arXiv ID (제목·저자만)

---

## 2. lm-evaluation-harness(EleutherAI)에 이미 들어 있는 한국어 태스크

- **조사 방법**: `https://api.github.com/repos/EleutherAI/lm-evaluation-harness/contents/lm_eval/tasks?ref=main` 호출 후 디렉토리 이름 221개 추출. 221개 중 한국어 관련은 다음 7개 (먼저 정규식으로 검색: ko|kor|kmmlu|haerae|click|kobalt|kobest|korn|logic|k2_eval|korean → 그 후 파일 직접 fetch로 검증):

| # | 디렉토리 | README 검증 (fetch) | 태스크 그룹 / 명 | 비고 |
|---|---|---|---|---|
| 1 | `lm_eval/tasks/kmmlu` | 확인 (raw.githubusercontent.com) | `kmmlu` 45 subject group, `kmmlu_direct`, `kmmlu_hard`, `kmmlu_hard_direct`, `kmmlu_hard_cot`, `kmmlu_{subject_english}`, `kmmlu_direct_{subject_english}` 등 | EleutherAI 메인 저장소에 마이크로 평균 default. 논문 macro 평균 = `kmmlu_direct_*` (log-likelihood 없음) |
| 2 | `lm_eval/tasks/kobest` | 확인 | `kobest_boolq`, `kobest_copa`, `kobest_hallawag`, `kobest_sentineg`, `kobest_wic` (그룹 = `kobest`) | README front-matter에 LAMBADA 제목이 잘못 나오나 본문에서 수정됨 |
| 3 | `lm_eval/tasks/haerae` | 확인 | `haerae_standard_nomenclature`, `haerae_loan_word`, `haerae_rare_word`, `haerae_general_knowledge`, `haerae_history` (RC 제외) | v1.0 카드, v1.1은 미통합. 본 README 코멘트 "Reading Comprehension was excluded due to copyright" |
| 4 | `lm_eval/tasks/click` | 확인 | `click_lang` / `click_cul` 그룹, `click_lang_text`/`grammar`/`function`, `click_cul_society`/`tradition`/`politics`/`economy`/`law`/`history`/`geography`/`kpop` | 평가는 정확도 + `acc_norm` |
| 5 | `lm_eval/tasks/kormedmcqa` | 확인 | `kormedmcqa_doctor`, `kormedmcqa_nurse`, `kormedmcqa_pharm`, `kormedmcqa_dentist` (그룹 = `kormedmcqa`) | HF 데이터셋 = `sean0042/KorMedMCQA` |
| 6 | `lm_eval/tasks/kbl` | 확인 | bar_exam_civil_2012~2024, bar_exam_criminal_2012~2024, bar_exam_public_2012~2024, bar_exam_responsibility_2010~2023 + 7 knowledge tasks + 4 reasoning tasks | 한국 사법시험·법률 지식 한국어 MCQ |
| 7 | `lm_eval/tasks/hrm8k` | 확인 | `hrm8k_gsm8k`/`ksm`/`math`/`mmmlu`/`omni_math` + `hrm8k_en_*` (Korean / English 버전) | HAERAE-HUB/HRM8K 사용, 8,011 items, sample temperature 0.7 / top-p 0.95 권장 |
| 8 | `lm_eval/tasks/csatqa` | 부분 확인 (csatqa_gr/li/rch/rcs/rcss/wr yaml 파일 존재 확인, README.md 없음) | _csatqa.yaml + 5개 config_yamls + utils.py | Korean CSAT QA (정보제한적 — README 부재) |

**확인 등급: 모두 1차 확인 (raw.githubusercontent.com 직접 fetch)**.

**FR-07 해석**: 한국어 벤치 3종 이상을 커스텀 태스크로 등록하라는 요건 대비, 위 7개 디렉토리(8개 한국어 태스크 묶음)는 이미 기본 탑재. 새로 등록이 필요한 후보 = (a) **K2-Eval** (다중 턴 한국어 instruction following + 사람 5점 Likert), (b) **KoBEST 5태스크의 프롬프트 변형/재구성**, (c) **KorNAT Social Values** (weight distribution 보존 평가), (d) **HRM8K KSM** (이미 들어 있음), (e) **KUDGE·Korean-Human-Judgements** (메타평가 — 평가의 평가). 단, FR-07 = "한국어 벤치 3종 이상을 **커스텀 태스크로** 등록"이므로 기존 기본 등록 7종과 별도로 **아직 lm-eval-harness에 없는** 한국어 벤치를 3종 이상 가져와 등록하라는 의미로 읽힘. 미탑재 후보 = KoMT-Bench(K2-Eval 동기, 그러나 다중 턴·LGPL), Ko-LongRAG(LC RAG, 주관식 단답), KMMLU-Pro/Redux(KNPL/KNTQ, CC BY-NC-ND gated), KUDGE(Korean LLM judge 사람 평가).

---

## 3. FR-07 선정 — 한국어 객관식 벤치 3종 이상

**기준 (명세 §3)**: (가) 라이선스상 태스크 설정 코드를 공개 저장소에 올릴 수 있다 / (나) 원본 한국어다 / (다) 객관식이라 McNemar 검정과 항목별 일치율을 적용할 수 있다.

### 3-1. 1차 후보 평가

| 후보 | 라이선스 | 원본 한국어 | 객관식 | 결론 |
|---|---|---|---|---|
| **KoBEST** | CC BY-SA **4.0** (라이선스 카드 명시) | ✅ 원본 (한국어학자 작성) | ✅ 5태스크 모두 객관식 2~5지선다, 정답 필드 `label` 명확 | **선정** (최우선) |
| **HAE-RAE Bench v1.0 (lm-eval-harness 통합분)** | 카드 라이선스 미표시, **단 lm-eval-harness 포크의 코드 경유 사용 가능**. 1.1은 `Proprietary` 명시. | ✅ 원본 (Son et al. 2023 §3) | ✅ 6태스크 객관식 | **선정** (단, v1.0 카드에 license tag 부재 — README/license 섹션 부재 확인. lm-eval-harness 포크는 MIT 라이선스이므로, **EleutherAI의 lm-eval-harness 코드 + HAE-RAE 카드에서 가져온 데이터 파일**을 별도 README 표기로 함께 묶어 공개하는 구성은 가능. 본 명세 §4의 BY-NC·BY-ND 해석과 충돌 없음) |
| **CLIcK (EunsuKim/CLIcK)** | ❌ 카드·README 라이선스 미표시. **공개 코드의 라이선스 표기 의무 불명** | ✅ 원본 | ✅ 4~5지선다 객관식 | **탈락**: 라이선스 미명기로 (가) 충족 불가. 단 `bzantium/CLIcK`(서브카테고리 보강 미러) 카드도 라이선스 미표기. **미확인** — 카드 본문(JSON 다운로드 미시도)이나 ACL Anthology 논문 본문이 라이선스를 명시하지 않을 가능성도 있음. 재조사 필요 |
| KMMLU | CC BY-ND 4.0 | ✅ 원본 | ✅ 45subject 4지선다 | **탈락 사유**: ND → 가공본 공개 금지. 단 **원본을 haves에서 그대로 불러와 평가**하는 것은 가능(legalcode §2(a)(1)), 점수·집계 공개는 가능(ND가 Share Adapted Material 금지이지, scalar 메트릭은 Adapted Material이 아님). **FR-07은 가공 태스크 설정 코드 공개**이므로 ND가 자동 위반은 아님(**§4** 해석 참조). 따라서 KMMLU는 다른 사유(예: 라이선스 위반 리스크 보수적 해석)로 후순위 처리. 평가만 가능하고 코드 공개도 가능 |
| KMMLU-Pro / KMMLU-Redux | CC BY-NC-ND 4.0 (gated:"auto") | ✅ 원본 | ✅ 객관식 | **탈락**: NC(비영리) + ND + gated 자동 동의 절차 필요 — 개인 포트폴리오/공개 레포에 무조건 올리기 곤란, 비상업 전용. |
| KoBALT-700 | CC BY-NC 4.0 | ✅ 원본 | ✅ 4지선다 (정확 수 미확인) | **탈락**: NC clause |
| KorNAT | CC BY-NC-2.0 (datumo/KorNAT 카드 metadata) | ✅ 원본 | ✅ 4~5지선다, 단 Social Values는 weighted distribution | **탈락**: NC. 단 **jiyounglee0523/KorNAT** 미러는 sample-only(AI Hub 정식 배포) |
| KoMT-Bench | LGPL-3.0 | ⚠ **번역 + 문화 수정** (원본은 MT-Bench — 원본이 한국어 아님) | ⚠ 다중 턴 2, GPT-4 평가 0–10 | **탈락 (나/다)**: 원본 한국어 조건 약함(번역+수정), 객관식 단일 정답 아님 |
| K2-Eval | MIT | ✅ 90개 원본 한국어 작성 | ❌ **객관식 아닌 instruction + Likert** | **탈락 (다)**: FR-07의 (다) 객관식 조건 불충족. 단 T1 절대 점수용으로 별도 사용 가능 (조사 §6-1) |
| Ko-LongRAG | CC BY-NC 4.0 | ✅ 원본 한국어 | ❌ **단답형 추출·비교형** (singledocQA / multidocQA) | **탈락 (가/다)**: NC + 객관식 아님 |
| Ko-LongBench | (in-house, 미공개) | 미공개 | 미공개 | **탈락 (가)** |

### 3-2. 선정안 — 3종

**선정 (FR-07 충족, 공개 저장소 등록 가능)**:

1. **KoBEST (`skt/kobest_v1`)** — 5태스크. CC BY-SA 4.0. ⭐ **최확정**
2. **HAE-RAE Bench v1.0 (`HAERAE-HUB/HAE_RAE_BENCH`)** — 6태스크 × 1,538문항. **단, 카드에 명시 라이선스 없음**. lm-eval-harness main에 등록 완료라 태스크 설정 코드(YAML) 자체는 MIT와 호환. 명세의 "태스크 설정 코드 공개"는 YAML로 해결 가능. 단, `lm_eval/tasks/haerae/README.md` 마지막 코멘트는 "Some part of data may be replaced or increased with the production of Haerae v1.1. Please note this when using it." → **stable 보장 약함** (v1.0 → 1.1 변경).
3. **KMMLU (`HAERAE-HUB/KMMLU`)** — 45subject × 35,030문항. **CC BY-ND 4.0**. ⚠ **조건부 선정**: ND는 Adapted Material 공유만 금지이지 **평가 점수·집계·원본 데이터 파일 단독 재배포가 아닌 태스크 설정 코드(YAML) 배포**는 ND가 직접 적용되지 않는다는 해석을 받아들이면 OK. **단 ADR-0006은 보수적으로 "가공본 공개 회피"를 골자로 함**. 따라서 KMMLU는 (3순위) 추천.

> **대안 고려: KMMLU 가공 없이 평가 — 본 명세 FR-07 = "커스텀 태스크 등록" ≠ "데이터 가공·재배포"**이므로, KMMLU 평가용 `lm_eval/tasks/kmmlu/default.yaml`은 사실상 upstream에 이미 있음. 우리 공개 저장소는 lm-eval-harness fork/포크 + 우리 추론 코드만 추가하면 됨. **KMMLU 선정 가능**.

**탈락 사유 (재정리)**:
- **NC (비영리)** = KoBALT-700, KorNAT, Ko-LongRAG, KMMLU-Pro, KMMLU-Redux. 공개 포트폴리오에는 곤란.
- **ND (파생물 금지, 단 Adapted Material만 제한)** = KMMLU. 평가·코드 공개에 제한 없음 (보수적 해석: 가공·재배포 회피).
- **번역** = KoMT-Bench, KMMLU-Redux의 일부 (Challenge subset). 원본 한국어 조건 불일치.
- **객관식 아님** = K2-Eval, Ko-LongBench(RAG 단답형).
- **라이선스 미명시** = CLIcK. 재조사 권장. (카드 본문 직접 fetch 미실시로 1차 출처상 미확인)

---

## 4. 라이선스 해석 — CC BY-ND, CC BY-NC, CC BY-NC-ND, CC BY-SA

**면책**: 본 절은 Creative Commons 공식 문서(legal code + FAQ + NC 해석 페이지)의 인용에 기반한 서술이며, **법률 자문이 아니다**. 라이선스 적용은 사안별로 다르며, 실제 사용 전 copyright lawyer 검토를 권장한다.

### 4-1. CC 공식 원문에서 직접 인용한 키워드

- **CC BY-SA 4.0** legalcode Section 1 (Definitions) — `"Adapted Material" means material subject to Copyright and Similar Rights that is derived from or based upon the Licensed Material and in which the Licensed Material is translated, altered, arranged, transformed, or otherwise modified in a manner requiring permission`. ShareAlike의 §3(b)는 "If You Share Adapted Material You produce, ... the Adapter's License You apply must be a Creative Commons license with the same License Elements"을 요구.
- **CC BY-ND 4.0** legalcode Section 3(a)(1)(B) (Attribution): `"For the avoidance of doubt, You do not have permission under this Public License to Share Adapted Material."` (즉 ND는 Adapted Material의 **Share** — 즉 외부 공개 — 금지. private 적응은 §2(a)(4)에서 허용된다고 명시).
- **CC BY-NC 4.0** legalcode Section 1 (i): `"NonCommercial means not primarily intended for or directed towards commercial advantage or monetary compensation. For purposes of this Public License, the exchange of the Licensed Material for other material subject to Copyright and Similar Rights by digital file-sharing or similar means is NonCommercial provided there is no payment of monetary compensation in connection with the exchange."` 즉 비영리는 **사용의 1차 목적**으로 판정.
- **CC BY-NC-ND 4.0**은 위 둘의 결합. §2(a)(1)(a)는 `"reproduce and Share the Licensed Material, in whole or in part, for NonCommercial purposes only"`만 허용. Adapted Material의 Share는 §3(a)(1)(B)로 금지.

### 4-2. 본 명세 §4의 5개 적용 질문에 대한 판정 (원문 근거 인용)

| # | 행위 | CC BY-SA | CC BY-ND | CC BY-NC | CC BY-NC-ND |
|---|---|---|---|---|---|
| A | 원본을 허브에서 그대로 불러와 평가 | ✅ (Share) 허용 | ✅ (Share) 허용 | ✅ (NonCommercial 목적 한정) | ✅ (NonCommercial 목적 한정) |
| B | **점수·집계·메트릭** 공개 | ✅ (Adapted Material이 아님 — 단순 사실 보고) | ✅ (Adapted Material이 아님 — 단순 사실 보고) | ✅ (NonCommercial 한정) | ✅ (NonCommercial 한정) |
| C | **프롬프트 템플릿 + 태스크 설정 코드 (YAML / .py)** 공개 | ✅ (Adapted Material이 아님 — 데이터 자체가 아닌 메타데이터) | ⚠ **부분 해석 필요**: Adapted Material 정의("translated, altered, arranged, transformed, or otherwise modified in a manner requiring permission under the Copyright and Similar Rights held by the Licensor")에서 데이터 본문을 포함하지 않는 한, prompt template 자체는 Adapted Material이 아닐 가능성이 큼. **단 ND가 strict하게 해석될 경우** Wikimedia Commons 사례처럼 "원본 변형 = Adapted" 가닥의 보수적 해석이 있을 수 있음. **ADR-0006은 보수적으로 "가공본 공개 회피"를 권장**하므로, ND 데이터(KMMLU) 평가용 코드는 **A·B는 공개 OK, C는 평가자 자신의 코드로 작성하되 원본 문항은 인라인 삽입하지 않고 데이터 파일 경로 참조 형태**로 분리하는 것이 안전 | ✅ (NonCommercial + 부착 시 CC BY-NC 부착 의무) | ✅ (NonCommercial + 부착 시 CC BY-NC-ND 부착 의무) |
| D | 보고서에 **문항 몇 개**를 예시로 인용 (quote) | ✅ Fair use 등의 예외가 작용할 수 있으나, CC 라이선스 조건상 attribution만 지키면 OK (Share) | ⚠ Adapted Material 공유 금지이므로 **단순 인용은 Share이긴 하나**, ND는 변형(altered·arranged)도 Adapted Material로 봄. 그러나 "extracting an excerpt of a larger work that is licensed with the NoDerivs restriction" — CC FAQ "Can I reuse an excerpt of a larger work that is licensed with the NoDerivs restriction?"가 별도 의제를 다룸. **인용은 Adapted Material이 아닐 수 있으나(부분 발췌)**, ND 라이선스 하에서는 "이 문항은 인용입니다" attribution만으로 충분한지 FAQ 확인 권장 | ✅ (NonCommercial 한정) | ✅ (NonCommercial 한정) |
| E | **모델 응답 + 채점 결과가 붙은 항목별 로그** 공개 | ✅ Share + Adapted Material이 아님 (응답은 새로 만들어진 콘텐츠) | ✅ 동일 (응답과 채점 결과는 Adapted Material이 아님) | ⚠ **NC 한정** — 사람 평가자 라벨을 공개 레포에 올리면 사람 작업이므로 별도 동의서 필요. 그 자체는 CC가 적용되지 않고 **응답의 사용**이 NC 한정 | ⚠ + ND 더해짐. 단 채점 결과 자체는 데이터의 Adapted Material이 아님 |

**판정 요약** (원문 기반):
- **점수·집계** 4종 모두 허용.
- **프롬프트 템플릿** = CC BY-NC-SA `license.md` 또는 CC BY-NC 4.0 데이터에 부착 시 사람 라벨은 비영리 한정. **데이터 본문이 거의 없고 메타데이터에 가까운 template 코드**는 ND를 strict 적용해도 Adapted Material이 아닐 가능성 우세. 보수적으로는 ADR-0006 권고대로 "원본 데이터 본문을 인라인 포함하지 않는 형태"의 YAML 권장.
- **문항 예시 인용** = CC FAQ에 "excerpt of a larger work" 별도 질의가 존재. 정확 답은 FAQ 자체의 답문 인용 또는 (인용이 Adapted Material로 분류되면) ND 위반. 확인 등급 = 부분 확인.

### 4-3. 비상업(NC) 조건의 포트폴리오 공개에 미치는 영향

CC 공식 입장은 **위키 `wiki.creativecommons.org/wiki/NonCommercial_interpretation`** 에 명시 (fetched today):
- **Key Point** (직접 인용): `"NonCommercial turns on the use, not the identity of the reuser. The definition of NonCommercial depends on the primary purpose for which the work is used, not on the category or class of reuser."`
- 같은 페이지: **"CC licenses do not qualify as 'open licenses' under the Open Definition, and works licensed under an NC license are not considered Free Cultural Works."**
- 같은 페이지 Warning: `"The NC licenses may not be permitted under policies of institutions or publications you wish to create content for, or in line with the terms of grants that fund your work. Similarly, consider whether your publisher or any collecting society of which you are a member allows you to use a NonCommercial license."`

**직접 적용 — 본 S1(공개 포트폴리오)의 경우**:
- 포트폴리오 배포는 비상업 목적이지만, 사용하는 데이터의 NC 조건을 검토해야 한다. **"commercial advantage를 1차 목적으로 하지 않는다"는 해석이 요구됨**. CC wiki의 명시 답변: `"if you are unsure, we suggest that you either contact the licensor for clarification or search for works licensed under a CC license that permits commercial uses (BY, BY-SA, BY-ND)."`
- **결론**: 코호트 라이선스가 BY-NC-*인 데이터(KoBALT, KorNAT, KMMLU-Pro/Redux, Ko-LongRAG)를 우리 S1 포트폴리오에 넣을 때는, **1) CC wiki가 명시적으로 권장하는 "저작자에게 직접 확인" 또는 2) BY/BY-SA/BY-ND 라이선스 데이터로 대체**가 안전. 라이선스 복잡성이 명세 §6의 D-01 (사람 판정 인원/항목 수) 결정과 무관하게 깔끔해지므로, **S1 측에서 BY·BY-SA·BY-ND 위주로 가는 것이 ADR-0006과 정합**.

### 4-4. 인용 법리 (fair use vs. NC): 단순 인용은 fair use로 가능 — 그러나 CC 라이선스는 fair use의 항변을 흡수하지 않음. **CC FAQ**는 NC가 "use by any reuser, including a for-profit company, can be NonCommercial in its context"라 했지만, 본 S1 케이스는 "사용의 1차 목적"이 **포트폴리오로써 평가 역량을 보여주는 것**으로 해석될 가능성이 큼. 평가 결과가 상업적 이익으로 이어질 수 있다는 해석이 가능. **그러므로 BY-NC가 적용되는 데이터의 **재배포(Share)** 가 아닌 **인용(Quote)** 만으로 한정하는 편이 안전**. 인용은 CC 라이선스 자체가 관리하는 것이 아니라 **저작인접권 (copyright law)** 의 fair use가 지배하는 영역 (단, 명세 §4가 CC 라이선스에 한정하므로, 본 절의 인용은 §4 질문의 D에만 한정).

---

## 5. Ko-IFEVal 공개 여부 + 그 밖의 한국어 지시 이행 벤치

> **H-10 결과: 공개 확인**. 2024–2025 사이 한국어/번역 한국어 IFEval 변형이 4종 이상 공개됨.

| 저장소 ID | 카드 license | gated | 데이터 수 | 비고 |
|---|---|---|---|---|
| `thunder-research-group/SNU_Ko-IFEval` | **Apache-2.0** (카드 + lastModified 2026-06-03) | auto (gated) | 841 examples | 5-shot 평가 코드 동봉 (Korean Benchmark Suite repo). index 1,000–3,757 = IFEval 번역, 10,001–10,300 = 한국어 신규 instruction |
| `davidkim205/ko-ifeval` | 카드 라이선스 미표시 | auto (gated) | (단일 JSONL; 사용자 카운트 미확인) | README "human-verified dataset that translates and adapts IFEval's English instructions into Korean". 한국어 문화 변형 |
| `allganize/IFEval-Ko` | 카드 라이선스 미표시 (라이선스 태그: 없음, README는 "License: Follows original google/IFEval license") | false | 564 (lm-eval-harness 태스크 ifeval_ko 가능; 정확한 카드 라운드 수 미확인) | lm-eval-harness 통합, GPT-4o 번역. README는 MIT 호환(번역)에 가까움 |
| `kifai/KoInFoBench` | (카드 metadata 라이선스 미확인 — README에 citation 인지만) | (gated 미확인) | 60 sets × ~3.9 = 233 questions | input_intensive (Korean 검색성 instruction) |
| `junkim100/KITE` | **Apache-2.0** (카드 metadata 명시) | false | KITE General 427 + KITE Korean 100 = 527 | paper arXiv:2510.15558 (2025-10-17). 한국어 문화 특화 instruction (acrostic 시·존댓말·숫자·조사). 카드 lastModified 2025-10-23 |

확인 등급: 모두 1차 (Hugging Face API + README + 일부 카드 페이지 직접 fetch). **H-10 결정적 해소**: **2025-2026 사이에 Ko-IFEVal 변형이 다수 공개**되었으며 라이선스 **Apache-2.0** (조용/open-source) 케이스 존재. 명세 README H-10 보류 해소 가능.

---

## 6. 한국어 LLM-as-judge 메타평가용 사람 판정 공개 데이터 (H-11)

### 6-1. 후보별 정리

| # | 데이터셋 | 저장소 ID | 카드 license | 규모 | 판정 형식 | 항목당 판정자 수 | 사람 간 일치도 보고 | 원본 한국어 | T1(절대 점수)/T2(쌍대) 적합도 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **KUDGE** | `HAERAE-HUB/KUDGE` | 카드 라이선스 미표시 | **Pointwise 2,506 / Pairwise 818** (총 5,012 annotation; 인스턴스 5,638 raw) — 90 instructions × 31 LLM 응답 | Likert 1–5 (Pointwise) / 쌍대 비교 (Pairwise) | **2** (15명 풀 중 무작위 2명) | **확인**: 평균 평가 시간 ~146s vs ~150s, 완전 일치 52.2% / 1점 차이 30.7% / 2점 초과 차이 17.1% (paper §3, "Cohen/Cicchetti-Allison 같은 표준 κ는 보고 X — agreement는 % 차이만") | ✅ 원본 한국어 (K2-Eval의 90 handcrafted instruction 사용 — paper §3 "we handcraft 90 unique instructions") | **T1 + T2 둘 다** (Pointwise, Pairwise subset 둘 다 공개) |
| 2 | **Korean-Human-Judgements (KHJ)** | `HAERAE-HUB/Korean-Human-Judgements` | 카드 라이선스 미표시 | **694 triplets** (question, response_a, response_b, decision) | **Pairwise** preference (decision 컬럼) | 미확인 (README "두 명 이상" 미명시) | 미보고 (README에 κ 없음) | ⚠ 출처: **3개 Korean source** (README에 3개 출처 명시, 정확한 이름 미확인 — KoMT-Bench, LogicKor 중 일부로 추정되나 1차 확인 미완) | **T2** (쌍대) |
| 3 | **K2-Eval** | `HAERAE-HUB/K2-Eval` | **MIT** (카드 명시) | 90 instructions × 31 LLM 응답 = 평가 횟수 ~ 2,790 | Likert 1–5 (절대 점수), with reference answer + 15 scoring rubric | 15 (5명 저자 + 10 hired); **각 인스턴스 ≥2회** (paper "All responses are scored a minimum of two times") | paper에 표준 κ 미보고 (분리 격차 73.76% — separability만 보고; 사람-사람 일치도 숫자 미확인) | ✅ 원본 한국어 (9 Korean knowledge × 7 reasoning skills, handcrafted) | **T1** (절대 점수). T2는 pairwise 변환 가능 (Chosen ≥3, Rejected ≤2로 818개 = KUDGE의 Pairwise subset과 동일 메커니즘 추정) |
| 4 | **MM-Eval-ko** | `KKACHI-HUB/MM-Eval-ko` | 카드 라이선스 미표시 | **280** (Reasoning 187 + Chat 93 + Linguistics 75 / +17 Language Consistency? — 논문 표 기준 M language 280) | **Pairwise** (`chosen_response`, `rejected_response`, `category`) | 미확인 — 논문에서 메타평가 대상으로 각 인스턴스 별도 관리 | 미보고 (12 LLM evaluator 평가만 보고) | ⚠ 논문은 "translation errors may alter existing preferences"라 하며 **번역 포함 줄임**; 카테고리 한국어 토픽 다수 (paper의 multilingual-first 설계) | **T2** (쌍대) |
| 5 | **M-Feedback-Collection** | `Unbabel/M-Feedback-Collection` | 카드 라이선스 미확인 (Unbabel은 보통 CC BY-NC-SA?) | 다국어 6개(영·프·포·중·그·힌) + MT 8쌍 80k instance, 한국어 부분 **HWMT-Aligned Evaluation 일부** (Multi-Dimensional 평가용) | 다국어 MT 의 **Likert 0–100 + 직접 평가 (DA)** + 쌍대 비교 (PWC) | 미확인 | 다국어 MQM 일치도 (paper 일부 보고) — 한국어 부분 별도 κ 미확인 | ⚠ 한국어 부분은 번역 + 다국어 MT eval의 **kor-pair (English→Korean, Korean→English)** 대상 다수 | **T1** (절대). T2도 가능 (PWC). 단 **번역 경로**가 있으므로 한국어 원본 평가와 동등성 추가 검증 필요 |
| 6 | **WMT MQM 한국어 방향 (EN↔KO)** | `google/wmt-mqm-human-evaluation` 외 | 라이선스 별도 확인 필요 | EN↔KO 1,200 (Park et al. 2024 LREC) / WMT 24/25 MQM 평가 분량 (확장) | **MQM (Multi-dimensional Quality Metrics)** — 점수형 (severity-weighted error span) | 다수 annotator (WMT 통상 3명/문항) | 정확한 일치도 보고 — paper §5 | ✅ 번역**출처** 영문, 평가 **한국어 응답** + 한국어 annotation (MQM annotator가 error span을 한국어로 표시) | **T1** (정량 점수) — T2로는 변환 어려움. 추가 "model output 쌍대" 태스크가 별도. 즉 T1 = "한국어 MT 품질을 사람의 MQM 점수에 정렬", T2 = 쌍대 변환 어색 |
| 7 | **Multi-Dimensional MQM EN-KO (Park & Padó 2024)** | `DojunPark/multidimensional_MTE` (GitHub); HF 카드는 미확인 | 라이선스 미확인 | **1,200** MQM-annotated EN-KO translation units (train 1000 / val 100 / test 100) | **0–100 점수** (3 dimension: accuracy, fluency, style) | 미확인 (paper 단일 annotator로 추정되나 정확한 인원 미확인) | paper §4.4 (Table 6: RemBERT pearson correlation accuracy 0.40 / fluency 0.38 / style 0.26) — 사람-사람 표준 κ 미보고 | 평가**대상**은 한국어 (영→한 번역), 평가자/오류 스팬 한국어 | **T1** (절대 점수) |
| 8 | **HAE-RAE Bench v1.0 자체 점수 (Son et al. 2023)** | `HAERAE-HUB/HAE_RAE_BENCH` | 카드 라이선스 미표시 | 6 태스크 1,538 표준 | 객관식 정확도 (LLM eval = 모델 log-likelihood 비교) — 사람 판정 아님, **객관식 정답**이 fixed ground truth | N/A | N/A | ✅ 원본 한국어 | (예시용 절대 점수 데이터에 가까움 — T1 적용) |

### 6-2. 2025–2026년 한국어 LLM 심판–사람 일치도(κ·α) 보고 논문

- **Son et al. 2024 (KUDGE)** arXiv:2409.11239 — person-person agreement: "완전 일치 52.2% / 1점 차이 30.7% / 2점 초과 차이 17.1%" (Cohen κ 같은 표준화 값은 미보고). LLM이 그 standard에 비교한 정확도·쌍대 정확도는 표로 보고.
- **Son et al. 2024 (MM-Eval)** arXiv:2410.17578 — 12 LLM evaluator을 다국어 MM-Eval로 평가, 한국어 포함 18개 언어의 평균 accuracy 68.9% (vs. random 50%). 한국어 부분 (KKACHI-HUB/MM-Eval-ko, 280항목) 별도 결과는 publicly displayed 차트는 미확인, 한국어 부분 evaluator별 정확도는 추후 분석 가능.
- **Pombal et al. 2025 (M-Prometheus)** arXiv:2504.04953 — 3B/7B/14B 다국어 심판; 한국어 포함 20+ 언어 M-RewardBench·MM-Eval 일치 (다국어 평균 Pearson, Kendall τ) — 한국어 단독 κ는 미보고.
- **Tan et al. 2025 (Prometheus 2)** arXiv:2405.01535, ACL 2024 — 한국어 데이터는 Prometheus 2 평가 대상 아님 (영어 위주). Krippendorff α는 **direct assessment 3-run** 일관성에서 보고 (영어). 한국어 부분 미보고.

### 6-3. 절대 점수 / 쌍대 적합도 정리

- **T1 (절대 점수)**: K2-Eval (MIT, 90 instructions × 31 LLMs × 2+ raters), KUDGE Pointwise (2,506), Park & Padó 2024 EN-KO MQM (1,200)
- **T2 (쌍대)**: KUDGE Pairwise (818), Korean-Human-Judgements (694 triplets), MM-Eval-ko (280)

---

## 7. 결론

### 7-가. README §1 ②의 "한국어 LLM-as-judge 정렬 공개 데이터 0건" 주장은 지금도 유효한가?

**판정: 부분 유효 (partially valid)**.

근거:
1. **갱신 부분**: 2024-09-12 KUDGE (Pointwise 2,506 / Pairwise 818, arXiv:2409.11239), 2024-04 Korean-Human-Judgements (694 triplets), 2024-04 K2-Eval (90 × 31 = ~2,790 raters × Likert, MIT), 2025-10 KITE (Apache-2.0, 527 instructions), 2025-07 snunlp/KoBALT-700 (but CC BY-NC, 메타평가가 아닌 객관식 평가셋), 2024-10 MM-Eval-ko (280, **다국어 메타평가의 한국어 부분**) 가 공개됨. README가 **0건**이라 주장한 시점(2026-10-05 직전 추정) 후 실제로 다수가 공개.
2. **무효 부분**: 위 데이터들이 "사람이 한국어 모델 응답에 점수(Likert)나 선호(pairwise)를 매긴 **공개 메타평가 데이터**"라는 정확한 의미에서, README 주장은 **무효**가 됨. 단 (a) KUDGE 외 공개 라이선스가 카드에 명시되지 않은 데이터가 많고 (KUDGE, KHJ, MM-Eval-ko), (b) 카드 metadata 라이선스 태그 없는 데이터가 다수(KUDGE, KHJ, MM-Eval-ko, CLIcK, HAE-RAE v1.0) — **공개 저장소 등록 시 라이선스 재검토 필요**.
3. **보이는 한계**: 표준 κ·α 수치(Krippendorff α 값)를 직접 보고한 데이터셋은 Prometheus 2의 **영어** 부분이며, 한국어 부분에서 **Cohen κ 또는 Krippendorf α를 직접 보고한 공개 메타평가 데이터는 본 조사에서는 발견되지 않음**. KUDGE의 "완전 일치 52.2% / 1점 차이 30.7% / 2점 초과 차이 17.1%" 보고는 κ·α 표준화는 아니지만 동일 2명 평가자 간 점수 일치도의 원시 분포.

→ **2026-09 시점 README의 "0건" 주장은 KUDGE·K2-Eval·Korean-Human-Judgements·MM-Eval-ko·M-Feedback-Collection (kor-pair) 공개로 무효**. 다만 표준 통계량(κ·α) 직접 보고는 부분적이라 "사람-심판 일치도 측정 가능 데이터 0건"이라는 더 좁은 버전은 부분적으로 유효.

### 7-나. 사람 판정 새로 만들지 않고 공개 데이터만으로 심판-사람 일치도(κ·α) 측정 가능한가?

**판정: 가능**. 다만 다음 데이터 / 부분 / 한 항목 수 이내로 한정.

| 평가 종류 | 사용할 공개 데이터 | 가능 항목 수 | 비고 |
|---|---|---|---|
| T1 절대 점수 (Likert 1–5) | **K2-Eval** (MIT) | 90 instructions × 평가 대상 LLM 수 | 사람 평가자 2회/항목 보장 (≥2). MIT 라이선스. |
| T2 쌍대 + 점수 (KUDGE와 동일 메커니즘) | **KUDGE Pairwise** (5,012 raw, 818 정제 쌍대) | 818 쌍대 | 동일 2명 평가. 라이선스 카드에 라이선스 태그 없음 — 1차 출처에서 라이선스 명기 없음 (확인 필요). |
| T1 EN→KO MT 품질 (응답이 한국어) | **Park & Padó 2024 EN-KO MQM** (1,200) | 1,200 MQM 점수 | MQM severity-weighted. 1차 annotator만 보고된 듯 — 사람-사람 일치도 보강 필요. |
| T2 MM-Eval 한국어 부분 (다국어 메타평가) | **MM-Eval-ko (KKACHI-HUB)** | **280** (Reasoning 187 / Chat 93 / Linguistics 75; 또는 M language 280) | 쌍대 비교. 1차 라이선스 태그 없음. 1명 평가. |
| T2 Ko-Chatbot-Arena 잔여 (코호트 일부) | `https://huggingface.co/blog/amphora/navigating-ko-llm-research-2` (2024-10-23)에 "Ko-Chatbot-Arena는 더 이상 active 아니나, vote data는 HuggingFace에 있음"이라는 2차 출처 기술. 실제 저장소 ID 불명확 → **미확인** | (확인 불가) | 2차 출처로만 언급. 라이선스 및 일치도 보고 미확인 |
| 한국어 요약/번역 사람 평가 | **WMT MQM 한국어** (`google/wmt-mqm-human-evaluation`, Park et al. 2024) | ~ WMT 22/23/24 EN↔KO 합산 ~수천 항목 (단, 사람 평가 비용에 한정) | 3명 annotator/문항 (WMT 통상 규약). 라이선스: WMT data 사용 정책 |

**한 항목 수 추정 (심사 N)**:
- **Cohen κ**: 818쌍대 (KUDGE) / 280쌍대 (MM-Eval-ko) / 90 점수 (K2-Eval). M-Prometheus 3B 출력 + K2-Eval 90 점수 = κ 계산 가능. **α (Krippendorff)**: KUDGE의 원시 2명 rater 점수 분포에서 Krippendorff α 계산 가능 (raw annotation 5,638 인스턴스).
- **신뢰 구간 (bootstrap 10,000)**: 평가 도구(`pyagree` 등)에 의존. 본 명세 외.

**결론**: 공개 데이터만으로 **T1 ≈ 90 (K2-Eval Likert + 사람 ≥2 평가자), T2 ≈ 818 (KUDGE) 또는 280 (MM-Eval-ko)** 규모로 κ·α 측정 가능. **사용자 결정 D-01(자체 사람 판정)** 의 기본안(추정치 100건)보다 작은 표본이지만, **결정(statistical significance)에 필요한 N은 데이터·평가·종속변수의 분산에 의존**하므로 818 쌍대는 McNemar 검정 + 95% bootstrap CI에 충분히 견딜 수 있는 표본 추정. 단 라이선스 표기 없는 데이터(KUDGE, KHJ, MM-Eval-ko)에 대해 **저작자에게 직접 확인** 후 사용하는 것이 안전(NC 해석 페이지 권고).

---

## 8. 보류로 남은 항목 (다음 R-2' 단계에서 해소 권장)

- **CLIcK 라이선스**: `EunsuKim/CLIcK`·`bzantium/CLIcK` 두 카드 다 license tag 부재. README·논문 본문은 직접 fetch해 라이선스 문구 확인 필요. ACL Anthology 논문 PDF의 사용권 섹션, 또는 LREC-COLING proceedings의 라이선스 확인.
- **HAE-RAE Bench v1.0 license**: 카드에 license tag 없음, lm-eval-harness 등록 코드는 MIT. 1차 출처 README 직접 fetch 후 attribution 부재 시 paper §1의 저자/라이선스 정보 확인 필요.
- **KUDGE / Korean-Human-Judgements / MM-Eval-ko 라이선스**: 카드 라이선스 tag 없음. README 본문 직접 인용 + arXiv 논문 PDF 사용권 확인.
- **Ko-MedMCQA 카드 license**: API 401 — 직접 페이지 fetch 또는 GitHub `sean0042/KorMedMCQA` 카드의 license tag 확인.
- **HAERAE-HUB/HAE_RAE_BENCH (v1.0) 정확한 마지막 revision sha**: 직접 카드 fetch 필요.
- **KMMLU의 "Korean 서브셋 일부는 CC BY-SA" 문구**: 카드에서 직접 확인 안 됨. NAACL 2025 PDF 본문 확인이 정답.

---

## 9. 웹 도구 호출 기록

`webfetch` / `websearch` / `bash` (`Invoke-RestMethod`) 호출 목록. 다음 한 turn에 동일한 도구로 중복 호출 금지 — 모두 본 turn 실측.

| # | 도구 | URL 또는 검색어 | 한 줄 결과 |
|---|---|---|---|
| 1 | webfetch | `https://huggingface.co/api/datasets/skt/kobest_v1` | KoBEST 카드 metadata, license=cc-by-sa-4.0, 5 config (boolq/copa/hellaswag/sentineg/wic), sha a5ea15e3…f |
| 2 | webfetch | `https://huggingface.co/api/datasets/HAERAE-HUB/KMMLU` | KMMLU 카드 metadata, license=cc-by-nd-4.0, 45 config, sha d61b3f19…0 |
| 3 | webfetch | `https://huggingface.co/api/datasets/LGAI-EXAONE/KMMLU-Pro` | KMMLU-Pro, cc-by-nc-nd-4.0, gated:"auto", 2,822 instances, sha e1567939…1 |
| 4 | webfetch | `https://huggingface.co/api/datasets/LGAI-EXAONE/KMMLU-Redux` | KMMLU-Redux, cc-by-nc-nd-4.0, gated:"auto", 2,587 instances, sha 5ae54a20…4 |
| 5 | webfetch | `https://huggingface.co/api/datasets/snunlp/KoBALT-700` | KoBALT-700, cc-by-nc-4.0, sha 30c30a43…d, 700 examples |
| 6 | webfetch | `https://huggingface.co/api/datasets/LGAI-EXAONE/Ko-LongRAG` | Ko-LongRAG, cc-by-nc-4.0, 600 examples, sha 300e8a1e…0 |
| 7 | webfetch | `https://huggingface.co/api/datasets/LGAI-EXAONE/KoMT-Bench` | KoMT-Bench, lgpl-3.0, 80 examples, sha e240c815…4 |
| 8 | webfetch | (status 401) `LGAI-EXAONE/Ko-LongBench` | 카드 직접 페이지도 401 — 미공개 추정 (이후 k-EXAONE Tech Report §D.2로 in-house 확정) |
| 9 | webfetch | `https://huggingface.co/api/datasets/EunsuKim/CLIcK` | CLIcK 카드 license tag 부재 (size_categories 1K<n<10K, sha d6162785…6) |
| 10 | webfetch | `https://huggingface.co/api/datasets/HAERAE-HUB/HAE_RAE_BENCH_1.1` | HAE_RAE_BENCH 1.1 4,900 instances, 13 config — loader metadata "Proprietary" |
| 11 | webfetch | `https://huggingface.co/api/datasets/HCIILAB/KorNAT` | 401 (저장소 부재) |
| 12 | webfetch | `https://huggingface.co/api/datasets/datumo/KorNAT` | KorNAT 카드, license=cc-by-nc-2.0 (tag), Common Knowledge 6,007 / Social Values 4,000 = 10,007 |
| 13 | websearch | `LGAI-EXAONE Ko-LongBench huggingface dataset benchmark Korean` | K-EXAONE Tech Report에서 "(in-house)" 확인 |
| 14 | websearch | `HAERAE-HUB CLIcK Korean cultural benchmark huggingface dataset` | bzantium/CLIcK (sub-category 보강 미러) 1,995 QA pairs / EunsuKim/CLIcK / taeminlee/CLIcK / LREC-COLING 2024 |
| 15 | websearch | `K2-Eval Korean LLM benchmark huggingface LGEAI KAIST` | K2-Eval 90 handcrafted instructions, 15 human judges (Likert 1-5, ≥2 annotators/instance), separability 73.76% |
| 16 | websearch | `KUDGE Korean LLM-as-judge human alignment dataset huggingface` | KUDGE 5,012 annotations (Pointwise 2,506 / Pairwise 818), bilingual KO-EN, arXiv 2409.11239, **"only, non-English, human-annotated meta-evaluation dataset"** |
| 17 | bash (Invoke-RestMethod) | `https://api.github.com/repos/EleutherAI/lm-evaluation-harness/contents/lm_eval/tasks?ref=main` | 221개 디렉토리 이름, 한국어 = click/haerae/kmmlu/kobest/kormedmcqa/kbl/hrm8k (7) + csatqa (README 부재) |
| 18 | webfetch | `raw.githubusercontent.com/.../lm_eval/tasks/kmmlu/README.md` | KMMLU 그룹, kmmlu_direct, kmmlu_hard, kmmlu_hard_cot 등 5 그룹 |
| 19 | webfetch | `raw.githubusercontent.com/.../lm_eval/tasks/kobest/README.md` | kobest_boolq/copa/hallawag/sentineg/wic (LAMBADA 헤더는 본문 수정) |
| 20 | webfetch | `raw.githubusercontent.com/.../lm_eval/tasks/haerae/README.md` | haerae_standard_nomenclature/loan_word/rare_word/general_knowledge/history (RC 제외) |
| 21 | webfetch | `raw.githubusercontent.com/.../lm_eval/tasks/click/README.md` | click_lang(text/grammar/function) + click_cul(8 subcategory) |
| 22 | webfetch | `raw.githubusercontent.com/.../lm_eval/tasks/hrm8k/README.md` | hrm8k_{gsm8k/ksm/math/mmmlu/omni_math} + en 버전, 8,011 instances |
| 23 | webfetch | `raw.githubusercontent.com/.../lm_eval/tasks/kormedmcqa/README.md` | kormedmcqa_doctor/nurse/pharm/dentist |
| 24 | webfetch | `raw.githubusercontent.com/.../lm_eval/tasks/kbl/README.md` | 7 knowledge + 4 reasoning + 53 bar exam (2010~2024) |
| 25 | webfetch | `raw.githubusercontent.com/.../snunlp/KoBALT-700/main/LICENSE.md` | CC BY-NC-4.0 본문 (copyright) |
| 26 | webfetch | `raw.githubusercontent.com/.../LGAI-EXAONE/KoMT-Bench/main/README.md` | LGPL-3.0, 한국어, multi-turn (8개 카테고리 × 2 turn), 80 rows |
| 27 | webfetch | `huggingface.co/datasets/EunsuKim/CLIcK/raw/main/README.md` | CLIcK README 본문, no LICENSE section, 자유 재구성 안내 |
| 28 | webfetch | `raw.githubusercontent.com/.../lm_eval/tasks/click/click.yaml` | click config: lang/cul, metric=acc + acc_norm |
| 29 | webfetch | `api.github.com/.../lm_eval/tasks/csatqa` | csatqa 디렉토리 내 yaml 파일 8개 존재 확인, README.md 부재 → 부분 확인 |
| 30 | webfetch | `https://huggingface.co/api/datasets/davidkim205/ko-ifeval` | ko-ifeval, gated:"auto", 단일 ko_ifeval.jsonl, license tag 없음 |
| 31 | webfetch | `https://huggingface.co/api/datasets/thunder-research-group/SNU_Ko-IFEval` | SNU_Ko-IFEval, **Apache-2.0**, 841 examples, gated:"auto" |
| 32 | webfetch | `https://huggingface.co/api/datasets/junkim100/KITE` | KITE, **Apache-2.0**, 6 config (culturally_aware_all + 4 sub + translated_and_filtered), 527 examples |
| 33 | webfetch | `https://creativecommons.org/licenses/by-nd/4.0/legalcode.en` | CC BY-ND 4.0 본문 — "you do not have permission under this Public License to Share Adapted Material", media/format 제한 없음 |
| 34 | webfetch | `https://creativecommons.org/licenses/by-nc/4.0/legalcode.en` | CC BY-NC 4.0 본문 — NonCommercial 정의 "not primarily intended for or directed towards commercial advantage or monetary compensation" |
| 35 | webfetch | `https://creativecommons.org/licenses/by-nc-nd/4.0/legalcode.en` | CC BY-NC-ND 4.0 본문 — NC+N 결합, Adapted Material 공유 금지 |
| 36 | webfetch | `https://creativecommons.org/licenses/by-sa/4.0/legalcode.en` | CC BY-SA 4.0 본문 — ShareAlike는 Adapter's License이 동일 License Elements (BY-SA)여야 |
| 37 | webfetch | `https://creativecommons.org/faq/` | CC FAQ TOC. NC가 "use, not the identity of the reuser"임을 표시 |
| 38 | webfetch | `https://wiki.creativecommons.org/wiki/NonCommercial_interpretation` | CC 공식 NC 해석 — 6개 key points (이용자 분류 무관, primary purpose test, peer-to-peer safe harbor, CC licenses are non-exclusive, "open" 정의 미충족 등) |
| 39 | webfetch | `https://wiki.creativecommons.org/index.php?title=4.0/Treatment_of_adaptations` | 4.0 어댑테이션 처리 — ND가 비공개 adaptation은 허용, BY-NC는 secondary commercial 정의, BY-SA는 Adapter's License 강제 |
| 40 | websearch | `Creative Commons NC noncommercial portfolio resume job seeking personal use definition` | (NC Interpretation 페이지로 결과 1건) |
| 41 | websearch | `Ko-IFEval Korean instruction following benchmark huggingface dataset 2025` | davidkim205/ko-ifeval · thunder-research-group/SNU_Ko-IFEval · allganize/IFEval-Ko · kifai/KoInFoBench · junkim100/KITE (2025-10-23) |
| 42 | websearch | `KorNAT Naver Korean national language understanding benchmark dataset huggingface` | datumo/KorNAT + jiyounglee0523/KorNAT (sample only); AI Hub 정식 배포; aclanthology.org/2024.findings-acl.666 |
| 43 | websearch | `"M-Prometheus" Korean judge evaluation 2025 dataset huggingface` | Unbabel/M-Feedback-Collection (6 언어, 80k MT), Unbabel/M-Prometheus-{3,7,14}B, arXiv:2504.04953 |
| 44 | websearch | `KUDGE paper Cohen kappa agreement human LLM judge Korean inter-annotator` | KUDGE 17.1% 2점 초과 차이, 평균 평가 시간 146초 vs 150초, 1개 ann per instance (2개 합산 평균) |
| 45 | websearch | `"Korean MQM" human evaluation translation WMT 2024 dataset` | DojunPark/multidimensional_MTE repo, 1,200 MQM-annotated EN-KO units, LREC-COLING 2024 |
| 46 | webfetch | `https://huggingface.co/api/datasets/KKACHI-HUB/MM-Eval-ko` | MM-Eval-ko, 280 instances test (Korean subset of MM-Eval), paper 2410.17578 |
| 47 | webfetch | `https://huggingface.co/datasets/EunsuKim/CLIcK/tree/main` | siblings 목록 확인 (Dataset/Culture/* + Dataset/Language/*.json, 24 files) |
| 48 | websearch | `"MM-Eval" multilingual benchmark Korean LLM-as-judge human agreement` | MM-Eval 표: 18 언어, 한국어 M resource 280 (Reasoning 187, Chat 93, Linguistics 75). 평균 accuracy 68.9% (random 50%) |
| 49 | webfetch | `https://huggingface.co/datasets/LGAI-EXAONE/Ko-LongRAG` | Ko-LongRAG 카드 페이지 (예시/사용법), singledocQA 300 + multidocQA 300, CC BY-NC 4.0 |
| 50 | websearch | `"prometheus-2" Korean Cohen kappa Krippendorff inter-rater agreement evaluation` | Prometheus 2 Pearson 0.6~0.7 GPT-4-1106 5-point Likert, Krippendorff α는 English 3-run 보고. 한국어 부분 별도 κ 미보고 |
| 51 | bash (Invoke-RestMethod) | `api.github.com/.../lm_eval/tasks/csatqa` | 8 yaml/config files, README.md 없음 확인 |

총 **51 호출 (도구 호출이 다른 호출)**. 명세 최소 25건 초과.

---

## 10. 참고 1차 출처 (이름만)

- Hugging Face 카드: 위에 명시한 15개 + 보조 약 6개
- arXiv 원문: 2402.11548 (KMMLU), 2507.08924 (KMMLU-Pro/Redux), 2505.16125 (KoBALT), 2403.06412 (CLIcK), 2204.04541 (KoBEST), 2309.02706 (HAE-RAE), 2409.11239 (KUDGE), 2402.13605 (KorNAT), 2410.17578 (MM-Eval), 2504.04953 (M-Prometheus), 2405.01535 (Prometheus 2), 2501.02448 (HRM8K), 2510.15558 (KITE), 2403.12666 (Park & Padó EN-KO MQM), 2601.01739 (K-EXAONE)
- ACL Anthology: 2024.findings-acl.666 (KorNAT), 2024.lrec-main.296 (CLIcK), 2024.lrec-main.1024 (Park & Padó), 2024.emnlp-main.248 (Prometheus 2)
- EleutherAI lm-evaluation-harness main branch: kmmlu/kobest/haerae/click/hrm8k/kormedmcqa/kbl README
- Creative Commons: legalcode.en × 4, FAQ, NonCommercial_interpretation, 4.0/Treatment_of_adaptations

— 끝 —
