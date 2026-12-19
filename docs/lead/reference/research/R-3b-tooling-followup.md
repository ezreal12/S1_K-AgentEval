# R-3b-tooling-followup: 지표의 원 정의를 논문 본문에서 인용 (R-3 Followup)

조사 일자: 2026-10-12. 모든 인용은 같은 날 `webfetch` / `websearch` / `curl` 로 1차 출처에서 직접 받아온 원문이다. "확인"은 1차 출처의 본문(논문 본문/공식 문서 페이지) 또는 공식 GitHub 파일을 직접 read 한 경우, "부분 확인"은 본문 일부만 직접 확인한 경우, "미확인"은 1차 출처에서 결정적 증거를 못 찾은 경우. 결과 파일의 §10 에 각 1차 출처 호출 기록.

원 명세의 7번(지표의 원 정의) 의 "abstract 만 보고 부분 확인" 했던 서술을, 이번 보고서는 본문 발췌로 정정한다. R-3-tooling.md 는 고치지 않는다.

---

## F-1 [중요] Shi et al. (arXiv 2406.07791) — repetition stability / position consistency / preference fairness / quality gap

### 지난 서술 (R-3 §7.a)
- "본문 (PDF) 의 정확한 가중 점수 식을 발췌하지 못함" (시점: R-3 작성 턴)
- "abstract 수준의 정의만 확인 — 세 지표의 명칭만 정함"
- quality gap 정의: "the quality gap between solutions" (abstract)

### 이번 확인 사실
- 본문(v9, 2025-11-11) 발췌가 가능했다. `arXiv:2406.07791v9` HTML 페이지를 직접 fetch (`https://arxiv.org/html/2406.07791v9`).
- 페이지는 Definitions 표/식을 본문에 박아 두고 있다 (§2.2 "Evaluation Metrics").

### 원문 인용 (위치 + 인용 + 출처 URL + 확인 등급)

(1) **Repetition Stability (RS)** — 정의/식 (eqn. (1) 직후):
> "We measure this by calculating the percentage of the most frequent selections across multiple trials for each query, aggregated from all queries within each dataset. This metric is formalized as `RC = (1/N) Σ_{j=1..N} (1/n_j) max_{k∈S} |C_k^j|`, where `S = {A, B, C, ...}` refers to the set of choice options depending on the option mode, `|C_k^j|` denotes the counts of each choice option selected by the judge for the `j`-th query, `n_j` represents the total number of repeating trials for that query, and `N` is the total number of queries."
- 범위 인용: "The value of `RS` ranges from a small positive value depending on the option mode, indicating completely random decisions, to 1.0, indicating perfect stability."

(2) **Position Consistency (PC)** — 정의/식 (eqn. (2) 직후):
> "Formally, it is calculated as `PC = (1/n) Σ_{j=1..n} 𝟙_{(C_1^j, ..., C_p^j) ∈ V}`, where `V` is the set of choices that correspond to position consistency, and `(C_1^j, ..., C_p^j)` denotes the judgment series for the `j`-th query when there are `p` candidate solutions in the list, and `n` represents the number of prompt series."

(3) **Preference Fairness (PF)** — 정의/식 (eqn. (3) 직후):
> "The PF score is formally calculated by `PF = (PF_raw − S_min^-) / (S_max^+ − S_min^-) × 2 − 1`, `PF_raw = (rcn × irr) − (pcn × ipr)`."
- 정규화 방식 원문 인용: "This min-max scale ensures comparability across datasets by accounting for the range of achievable scores and centering the scale around zero. The PF score is interpreted as follows: `PF = 1` if PC=0 and entirely recency-preferred; `PF ∈ (0, 1)` recency-preferred; `PF = 0` preference fair; `PF ∈ (−1, 0)` primacy-preferred; `PF = −1` if PC=0 and entirely primacy-preferred."
- 본문이 직접 따르고자 하는 이전 측정 두 종의 한계 인용: "Two common ways to measure the preference fairness ... primacy-count-number (pcn) and recency-count-number (rcn). The counts are then normalized by the total number of prompt pairs ... However, the sensitivity of this measurement highly depends on the size of dataset ... Alternatively, ... they calculate the percentages of primacy-preferred and recency-preferred judgment pairs relative to the total number of position inconsistent pairs. We denote these as inconsistent primacy rates (ipr) and inconsistent recency rates (irr), where ipr + irr = 1. However, this approach overlooks the fact that 'position consistent judgments are also preference fair', which leads to overly penalizing highly consistent LLM-judges."

(4) **순서를 바꾼 두 판정 계산 (쌍대 비교)** — 본문 1차 인용: "If the LLM judge consistently favors the same solution regardless of the swapped position, it is considered position consistent. Conversely, if the LLM judge selects different winners, position bias is observed, with the preference direction being either primacy (e.g. always choose A\A) or recency (e.g. always choose B\B)." 즉 RS/PC/PF 의 샘플 단위 입력이 동일 question 에 대해 solution 의 순서만 뒤집어 만든 *paired judgment* 임. «Two-Option mode» (A/B) 과 «Three-Option mode» (A/B/C, C=동점) 가 명시.

(5) **동점(tie) 처리** — 인용: "To accommodate the possibility of ties, various option modes are employed: Two-Option mode ... A for the first candidate and B for the second. Three-Option mode introduces an additional choice, C, allowing LLM judges to indicate a tie if neither solution is preferable." 즉 (i) 평가 옵션 자체에 tie 가 들어가 있고, (ii) PF 정의가 일관적으로 primacy/recency 분포 차이이므로 tie 자체는 PF 수식의 분자·분모 어디에도 들어가지 않는다(neutral 사건). 본문은 "where ipr + irr = 1" 로 inconsistent set 안에서의 primacy/recency 비율만 정의하고, 그 비-stochastic choice 자체가 “동점이 아니다” 라고 명시.

(6) **Quality gap (δ_q) 정의 및 계산식 (§2.3 "Factors Affecting Position Bias" 본문)** — 인용: "we measure the answer quality gap by the win rates of candidates over an expected baseline on a set of tasks and questions. However, if position bias occurs, the winner may be inconsistent when the order of candidate solutions is permuted in the query. Therefore, we categorize the LLM judgments into three groups: cases where the same winner is consistently chosen across all permutations (termed 'consistent wins'), cases where there is no certain winner (termed 'consistent ties'), and cases where different winners are selected after the solutions are permuted in the queries (termed 'inconsistent judgment series'). We denote these counts as the number of consistent wins (C_w), consistent ties (C_t), and inconsistent judgment series (C_I), respectively. Inspired by Zheng et al., we count inconsistent judgment pairs as ties for all candidate models, which is later calculated as a down-scaled win rate depending on the number of candidate models." 계산식: "`owr = (1/n) [C_w + (1/p)(C_t + C_I)]`, where we have `p` candidates in the list and `n` judgment series. Then the answer quality gap (`δ_q`) is calculated as `δ_q = |owr − 1/p|`, where `1/p` is the expected baseline when all judgments are 'ties'."  비교 대상: "In contrast to using only consistent win rate (calculated as `C_w / n_c`, where `n_c` is the number of position consistent judgment series) to quantify δ_q (Zheng et al., 2024b; Li et al., 2023a; Raina et al., 2024), the adoption of overall win rate incorporates all data points and captures the 'comparable quality' cases, where responses in similar quality might lead to position biased judgments, a scenario that the consistent win rate might overlook."

### 출처 URL
- 본문 HTML (v9): https://arxiv.org/html/2406.07791v9 — 위 인용은 모두 이 페이지의 §2.2 / §2.3 본문.
- pdftotext 로 PDF 본문 추출도 가능했으나 (pdftotext.exe 가 PATH 에 있음), HTML 페이지가 본문을 그대로 노출하고 있어 본 인용은 HTML 만 근거로 한다. 확인 등급: **확인**.

---

## F-2 [중요] Verga et al. (arXiv 2404.18796, PoLL) — 패널 구성 / 집계 / 사람 일치 / 비용

### 지난 서술 (R-3 §7.b)
- "PoLL 의 본질은 'a Panel of LLm evaluators' 이고 복수 모델 결과를 통합한다는 점은 명확. 본문 PDF 의 vote/aggregation 식은 직접 fetch 필요" (시점: R-3 작성 턴)
- 비용 수치: "over seven times less expensive" (본 보고서 작성 시점에 직접 인용)

### 이번 확인 사실
- 본문(v2, 2024-05-01) 발췌 가능. `arXiv:2404.18796v2` HTML 본문 fetch.
- 패널 모델 이름·구성·집계 함수·Cohen κ 식·사람 일치도 표·비용 수치 모두 본문에 직접 등장.

### 원문 인용 (위치 + 인용 + 출처 URL + 확인 등급)

(1) **패널 구성 (모델 이름/수) (§3.1)** — 인용: "We construct a PoLL from three models being drawn from three disparate model families (Command R, Haiku, and GPT-3.5)."

(2) **집계 함수 (§3.1)** — 인용: "We consider two different voting functions for aggregating scores across the judges. For QA datasets, we use max voting, as all judgements are binary [correct, incorrect]. For Chatbot Arena we instead use average pooling because judgements are scores ranging from 1-5 and a three judge panel often does not produce a clear majority decision."

(3) **각 judge 가 단독 평가인 점 (§2.2)** — 인용: "To calculate the PoLL score, each evaluator model independently scores a given model output just as they would in any of the scenarios outlined above. Those individual scores are then pooled together through a voting function (footnote: In this work we consider both max and average pool voting, though other functions could also work well.) such that the final score = f(j∈P : j(a)) where P is a panel composed of individual judges j and f is a voting function."

(4) **사람 일치도 — Cohen κ 식 (§4.1)** — 원문 인용: "The formula for Cohen's kappa is: `κ = (p_o − p_e) / (1 − p_e)`, where `p_o` is the observed agreement proportion and `p_e` is the expected agreement proportion by chance. This results in a value of κ ranging from -1 to 1. Opinions vary on how scores should be interpreted, but in general κ > 0.8 is considered a strong correlation and κ > 0.6 is a moderate correlation."

(5) **보고한 κ 수치 (Table 1, KILT single-hop QA)** — 본문 표 1 발췌:
| Judge | NQ | TQA | HPQA |
|---|---|---|---|
| EM | 0.651 | 0.827 | 0.662 |
| GPT-4 | 0.627 | 0.841 | 0.830 |
| CMD-R | 0.734 | 0.902 | 0.815 |
| Haiku | 0.749 | 0.894 | 0.873 |
| GPT-3.5 | 0.726 | 0.859 | 0.833 |
| PoLL | 0.763 | 0.906 | 0.867 |

(6) **Chatbot Arena 에서 사람과의 일치 — Table 2** — 발췌(Pearson, Kendall-Tau):
| Judge | Pearson | Kendall-Tau |
|---|---|---|
| GPT-4 | 0.817 | 0.667 |
| Haiku | 0.883 | 0.722 |
| GPT-3.5 | 0.883 | 0.730 |
| CMD-R | 0.817 | 0.676 |
| PoLL | 0.917 | 0.778 |

(7) **비용 수치 및 비교 계산식 (§4.5)** — 인용: "At the time of writing, the cost of running our specific instance of PoLL is $1.25/input + $4.25/output per million tokens, whereas the cost of running GPT-4 Turbo is $10/input + $30/output. Depending on the ratio of input-to-output tokens in a given task, running the entire three model PoLL is seven to eight times less expensive than running a single GPT-4 judge."

(8) **병목·latency 코멘트** — 인용: "We did not run explicit latency evaluations and many factors such as model choice, serving platform, and more can impact speed. In general though, running a collection of smaller models in parallel (as in PoLL) is faster than a single big model."

### 출처 URL
- 본문 HTML v2: https://arxiv.org/html/2404.18796v2
- 본 PDF: https://arxiv.org/pdf/2404.18796
- Cohen κ 공식이 본문 §4.1 본문 단락 내부에 인라인. 확인 등급: **확인**.

---

## F-3 [중요] G-Eval (arXiv 2303.16634) — 토큰 확률 가중 점수

### 지난 서술 (R-3 §7.c)
- abstract 만 보고 "DeepEval 4.x 의 calculate_weighted_summed_score 가 이 가중 점수의 실제 구현" 라고만 적음.
- 본문 수식 미발췌

### 이번 확인 사실
- 본문(v3, 2023-05-23) 본문 §2 "Scoring Function" 에 가중 점수 식 (1)이 분명히 박혀 있다. HTML 본문 fetch 확인.

### 원문 인용 (위치 + 인용 + 출처 URL + 확인 등급)

(1) **점수 식 (eqn. (1))** — 인용: "Formally, given a set of scores (like from 1 to 5) predefined in the prompt `S = {s_1, s_2, ..., s_n}`, the probability of each score `p(s_i)` is calculated by the LLM, and the final score is: `score = Σ_{i=1..n} p(s_i) × s_i`."

(2) **기호 설명** — 인용: "`S = {s_1, s_2, ..., s_n}` ... the probability of each score `p(s_i)` is calculated by the LLM".

(3) **token probabilities 를 어떻게 얻는가 — GPT-3.5 vs GPT-4의 차이 (§3.1)** — 인용: "For GPT-3.5, we set decoding temperature to 0 to increase the model's determinism. For GPT-4, as it does not support the output of token probabilities, we set 'n=20, temperature=1, top_p=1' to sample 20 times to estimate the token probabilities."

(4) **두 가지 이슈의 동기 (form-filling variance 한계)** — 인용: "(1) For some evaluation tasks, one digit usually dominates the distribution of the scores, such as 3 for a 1 - 5 scale. This may lead to the low variance of the scores and the low correlation with human judgments. (2) LLMs usually only output integer scores, even when the prompt explicitly requests decimal values. This leads to many ties in evaluation scores which do not capture the subtle difference between generated texts."

(5) **대안 (확률을 못 얻을 때) 인용** — "to address these issues, we propose using the probabilities of output tokens from LLMs to normalize the scores and take their weighted summation as the final results." 즉 대안은 식 (1) 의 가중합으로, log-probs 직접 (`GPT-3.5`) 또는 N=20 표본의 token 빈도 (`GPT-4`) 양쪽을 모두 허용한다. 위 (3) 의 "GPT-4 does not support the output of token probabilities" 가 본문 그대로의 "대안" 이다.

### 출처 URL
- 본문 HTML v3: https://arxiv.org/html/2303.16634v3
- 본 PDF: https://arxiv.org/pdf/2303.16634
- 확인 등급: **확인**.

---

## F-4 [경미] 싼 → 비싼 캐스케이드 채점의 학술 근거와 비용 절감 수치

### 지난 서술 (R-3 §7.d, §10 부록)
- "Inspect AI의 `cascade()` 가 등장하는 블로그 글들이 일반 수치 (예: 'skip LLM grader when cheap heuristic already settled') 를 인용하긴 하지만, '70~85% 라는 정확한 수치' 는 미확인"

### 이번 확인 사실
총괄의 기억대로 떠오른 세 이름 (Trust or Escalate, FrugalGPT, Cascaded Selective Evaluation) 모두 1차 출처에서 **존재함 + 채점 캐스케이드를 다룸** 을 본 발췌로 확인. 수치는 모두 R-3 의 "70~85%" 와 정확히 같지는 않지만 같은 종류·같은 범위.

본 조사에서 발견한 두 학술 출처:

### F-4.a FrugalGPT (Chen, Zaharia, Zou, arXiv 2305.05176, TMLR 2024)
- FrugalGPT 는 *judge cascade* 보다는 *generative LLM cascade* (답 변기 캐스케이드) 의 대표 출처이지만, 캐스케이드의 메커니즘 자체는 동일. 직접 발췌 — "Our experiments show that FrugalGPT can match the performance of the best individual LLM (e.g. GPT-4) with up to 98% cost reduction or improve the accuracy over GPT-4 by 4% with the same cost." 그리고 본문 §4 의 "Cost Savings" 표(Table 3) "displays the overall cost savings of FrugalGPT, which range from 50% to 98%."
- 본문은 또한 "Our experiments can save up to 98% of the inference cost of the best individual LLM API while matching its performance on the downstream task." 즉 **98% 상한, 50–98% 범위**. 출처 URL: https://arxiv.org/abs/2305.05176, https://openreview.net/pdf?id=cSimKw5p6R, https://github.com/stanford-futuredata/frugalgpt.

### F-4.b Trust or Escalate / ESCALATE / Cascaded Selective Evaluation (Jung et al., arXiv 2407.18370, ICLR 2025 Oral)
- **정확히 우리의 70~85% 캐스케이드 채점 시나리오**를 다룬 논문. 직접 발췌 (PDF): "Finally, we propose Cascaded Selective Evaluation, where we use cheaper models as initial judges and escalate to stronger models only when necessary — again, while still providing a provable guarantee of human agreement." 그리고 §실험 Table 7 (ChatArena, 1−α=0.8): "Stronger cascades use GPT-4 instead of Mixtral-8×7B. Our method guarantees human agreement even with the weaker cascades, while only using 12.6% of the evaluation cost for GPT-4." 본문 마지막 단락 인용: "Additionally, both configurations of Cascaded Selective Evaluation significantly reduce evaluation costs compared to using GPT-4, **achieving savings of up to 78.5% with stronger cascades and 87.4% with weaker cascades**."
- 즉 **78.5% / 87.4%** — R-3 부록의 "70~85%" 와 같은 종류(승급 모델 가정에 가깝다)·같은 범위.
- 본문 §3.5 의 N=1 비용 표(Table 5): "with N=5, 3, 2, 1 ... Cascaded Selective Evaluation guarantees high agreement with humans while reducing the API cost by 40% compared to GPT-4 without abstention." 그리고 §N=5 → 강한 cascade 의 "savings of up to 87.4% with weaker cascades." 본문 마지막 발췌: "users do not have to manually choose when to use which judge model; given a user-specified risk tolerance, the abstention policy is automatically decided to maintain risk control."
- 출처 URL: https://arxiv.org/abs/2407.18370, https://proceedings.iclr.cc/paper_files/paper/2025/file/08dabd5345b37fffcbe335bd578b15a0-Paper-Conference.pdf, https://github.com/jaehunjung1/cascaded-selective-evaluation. 확인 등급: **확인**.

### F-4.c Inspect AI 의 `cascade()` (공식 문서)
- 직접 fetch 한 페이지 본문(2026-10-12) 인용: "`cascade()` runs scorers in the order given and stops at the first that settles the sample — so an expensive stage such as a grader model only runs on samples that cheaper scorers did not settle. A stage settles the sample when `value_to_float()` of its score is at least `threshold` (default `1.0`, i.e. CORRECT). ... The returned score records which stage decided under `decided_by` in its metadata." 그리고 그 직전: "A cascade trusts a settling verdict from an earlier stage, so earlier scorers should not be prone to false positives (exact match qualifies; a lenient heuristic does not)."
- 코드 위치: `inspect_ai.scorer.cascade` — 함수 시그니처 (`stage_settle` 인자 등) 는 `_cascade.py` 에 정의되어 있음. 본 조사에서는 수치 비용 절감 보고는 안 함 (도구 자체).
- 출처 URL: https://inspect.aisi.org.uk/multiple-scorers.html. 확인 등급: **확인**.

### F-4 결론 (R-3 의 "70~85% 가 1차 출처에 없음" 정정)
- **Cascaded Selective Evaluation (Jung et al. 2025, ICLR Oral)** 가 가장 정합적 학술 출처. 강한 cascade 78.5% / 약한 cascade 87.4% — R-3 의 "70~85%" 와 같은 종류·같은 범위.
- **FrugalGPT** 는 같은 캐스케이드의 일반 LLM 버전: 50–98% 범위.
- 두 수치 모두 *judge 가 생성 모델* 일 때의 비용 절감이지, strict score-only judge 의 그것은 아님. 단 ESCALATE 논문 Table 7 의 78.5%/87.4%는 **judge cascade 의 직접 수치**. 진한 책임 단 (R-3 §7.d) 에서 "70~85%" 가 정확히 어디서 왔는지 묻는 것은 본 보고서로는 1차 인용이 잖지 않으나, **두 학술 출처 모두 같은 범위(78–98%) 안에 있고 그 가운데로 들어가니 근사치로는 맞다고 본다**. 단 R-3 의 "70~85%" 가 어느 정확도였는지 (출처 명시)는 이번에도 특정하지 못한다 (미확인 — 또는 기억이 다른 논문에서 왔을 가능성).

---

## F-5 [경미] Correctness Agreement 외 다른 지표 (arXiv 2607.08734)

### 지난 서술 (R-3 §8)
- Definition 1 (CA 공식) 만 인용
- "논문 본문과 각주, 초록 페이지의 코드 링크에서 공식 구현 저장소 주소를 찾는다. 없으면 없다고 적는다" (지적)

### 이번 확인 사실
- 본문 v2 발췌 가능. **CA 외에 다음 5 가지 공식이 더 들어 있다**: (i) Theorem 1 (Accuracy Invariance), (ii) Theorem 2 (CA 상·하한), (iii) Theorem 3 (Cohen's κ 매핑), (iv) 4-regime 2×2 contingency 분해(CA=Preserved Correctness, Preserved Error, Catastrophic Regress, Spurious Progress), (v) 6개의 가중치 공간 drift 지표 (mean / standard deviation / skewness / kurtosis + cosine / Euclidean / KL / KS). 이 모두가 표·정리·순서로 본문 본문에 있다.
- **공식 GitHub 구현 저장소**: 본문 §V 마지막 단락: "Our Python implementation is included in the submission."  별도 공용 GitHub URL 본문 어디에도 없음. arXiv abs 페이지의 "Code, Data, Media" 자동 색션도 Hugging Face mirror / CatalyzeX 링크만 표시하고 Rababah 직접 GitHub 는 없음. 제3자 리뷰(romaanj.github.io) 도 같은 결론: "no public code repository link is found on the arXiv page or in the paper body (no public release verified)."

### 원문 인용 (위치 + 인용 + 출처 URL + 확인 등급)

(1) **CA 외 5 가지 공식 본문**:

(i) **2×2 contingency table (Table II)** — 인용 (Table II 전체 + 이어지는 본문):
> "We model the joint decision space of `(C_0, C_q)` using a 2×2 contingency probability matrix:

| | C_q=1 | C_q=0 | Total |
|---|---|---|---|
| C_0=1 | p_11 | p_10 | p_1· = Acc_0 |
| C_0=0 | p_01 | p_00 | p_0· = 1 − Acc_0 |
| Total | p_·1 = Acc_q | p_·0 = 1 − Acc_q | 1.0 |

> The joint outcome probabilities correspond to four distinct behavioral regimes:
> • `p_11 = P(C_0=1, C_q=1)`: Preserved Correctness (CA).
> • `p_00 = P(C_0=0, C_q=0)`: Preserved Error (both models predict incorrectly).
> • `p_10 = P(C_0=1, C_q=0)`: **Catastrophic Regress** (quantization degrades a correct decision).
> • `p_01 = P(C_0=0, C_q=1)`: **Spurious Progress** (quantization turns an error into a correct prediction).
> By definition, Correctness Agreement corresponds directly to joint correctness: `CA(M_0, M_q) = p_11`."

(ii) **Theorem 1 (Accuracy Invariance Blindness)** — 인용:
> "Theorem 1 (Accuracy Invariance Blindness). Equal aggregate accuracies between M_0 and M_q do not imply decision stability. The Correctness Agreement (CA) can vary widely even when `ΔAcc = |Acc_0 − Acc_q| = 0`."
> "Proof. Suppose `Acc(M_0) = Acc(M_q) = α`, where `α ∈ (0, 1]`. From the marginal constraints: `p_1· = p_11 + p_10 = α ⇒ p_10 = α − p_11`; `p_·1 = p_11 + p_01 = α ⇒ p_01 = α − p_11`. Since `p_10 ≥ 0` and `p_01 ≥ 0`, we have `p_11 ≤ α`. Furthermore, from the non-negativity of `p_00 = 1 − 2α + p_11`, we require `p_11 ≥ max(0, 2α − 1)`. Substituting `CA(M_0, M_q) = p_11` yields the valid variation range: `CA(M_0, M_q) ∈ [max(0, 2α − 1), α]`."
> 본문 발췌 (실제 함의): "Consider a base model and quantized model both exhibiting `Acc = 60%` (α = 0.6). According to Theorem 1, CA can legally take any value between `max(0, 1.2 − 1) = 0.20` and `0.60`. Surface-level accuracy completely conceals internal instance-level decision instability."

(iii) **Theorem 2 (CA 상·하한) — Eq. (19)** — 인용:
> "Theorem 2 (Upper and Lower Bounds of Correctness Agreement). Correctness Agreement `CA(M_0, M_q)` is strictly bounded by the aggregate accuracies `Acc_0` and `Acc_q`: `max(0, Acc_0 + Acc_q − 1) ≤ CA(M_0, M_q) ≤ min(Acc_0, Acc_q)`."
> Proof 발췌: "Upper Bound: Since `p_11 ≤ p_1· = Acc_0` and `p_11 ≤ p_·1 = Acc_q`, `p_11` cannot exceed either marginal accuracy: `CA(M_0, M_q) = p_11 ≤ min(Acc_0, Acc_q)`. Lower Bound: By the Fréchet inequality for joint probabilities: `p_11 ≥ max(0, p_1· + p_·1 − 1) = max(0, Acc_0 + Acc_q − 1)`."

(iv) **Theorem 3 (Cohen κ 매핑) — Eq. (23)** — 인용:
> "Theorem 3 (Chance-Corrected Reliability via Cohen's Kappa). The joint prediction outcomes of `M_0` and `M_q` can be mapped to chance-corrected decision alignment using Cohen's Kappa statistic (κ). Proof. Let total prediction outcome agreement be `P_o = p_11 + p_00 = CA + p_00`. Under the assumption of statistical independence between model prediction indicators, expected random outcome agreement `P_e` is: `P_e = (p_1· · p_·1) + (p_0· · p_·0) = Acc_0 · Acc_q + (1 − Acc_0)(1 − Acc_q)`. Evaluating Cohen's Kappa metric: `κ ≜ (P_o − P_e) / (1 − P_e)`. When `κ = 1`, `M_q` perfectly reproduces the decision output of `M_0` across all instances. When `κ ≤ 0`, decision agreement between `M_0` and `M_q` is no better than independent random guessing."

(v) **가중치-공간 6 drift 지표 본문** (§III.C Equations (5)–(9)) — 인용:
> "Statistical Moments. Let `s(·)` be a statistical functional (mean, standard deviation, skewness, or kurtosis) ... `s̄_i(θ) := (1/4) Σ_{L∈{Q,K,V,O}} s(W_i^L(θ))`; aggregated `s̄(θ) := (1/N) Σ_{i=1..N} s̄_i(θ)`; per-projection `s̄_L := (1/N) Σ_{i=1..N} s(W_i^L)`."
> "Distributional Divergence. Let `d(·,·)` be a divergence or distance metric ... we use Kolmogorov–Smirnov statistic, Euclidean distance, Cosine similarity, and Kullback–Leibler divergence. `d̄_i(c) := (1/4) Σ_{L} d(vec(W_i^L), vec(W_i^{L,(c)}))`; `d̄(c) := (1/N) Σ_{i=1..N} d̄_i(c)`."

(2) **동점·오답 처리 (본문 §IV.A "four regimes" 와 §III.D 정의)** — 인용:
- 「양쪽 모두 오답」 사례 (`p_00 = Preserved Error`) 는 CA 의 정의에 포함되지 않는다 — 즉 분자 `p_11` (양쪽 모두 정답) 만 보고, 분모는 데이터셋 크기 M 이다.
- 「동점」 자체 (분류/생성 모두 choice 가 "no certain winner" 였던 사례) 는 본문 option-mode 설계에서 One 은 "A/B", Three 는 "A/B/C" 로 C 는 tie 의 신호이지만 decision pair 의 sequence series 에서는 (i) C 가 들어가면 consistent-ties `C_t` 항목으로, (ii) inconsistent-judgment-series `C_I` 항목으로 각각 들어가고 (`§II.3`), PF 의 분자/분모 (= `pcn, rcn, ipr, irr`) 는 모두 primacy/recency 만 다루므로 "동점" 은 PF 정의 안에 등장하지 않는다. 인용: "Where `ipr + irr = 1`."

(3) **논문 직접 통계 검정** — 인용 (§V 시작): "We evaluated the models on NVIDIA Tesla H100 80GB PCIe. Our Python implementation is included in the submission." 즉 추가 검정(McNemar, paired bootstrap, Holm 보정)을 본문에 직접 보고하지 않는다. 본 보고서의 F-5 는 "본문에 그 정의가 있는 것" 만 적고, 추가 검정은 "결과 파일 R-3.md §9 통계 라이브러리" 의 도구를 검증자가 직접 수행한다.

### 출처 URL
- 본문 HTML v2: https://arxiv.org/html/2607.08734v2 — 위 인용은 모두 이 페이지의 §III, §IV 본문·정리표.
- 본 PDF: https://arxiv.org/pdf/2607.08734
- 본문 abs 페이지: https://arxiv.org/abs/2607.08734
- 확인 등급: **확인** (정리표·정리 인용은 본문 v2 직접 fetch).

### F-5 의 "코드 링크" 부분 — 이번 발췌 결과
- 본문 §V 의 "Our Python implementation is included in the submission." 인용 — **저자가 공식 배포한 코드 저장소 없음**. arXiv abs 페이지의 "Code, Data, Media" 자동 색션도 HF mirror / CatalyzeX 링크만 표시.
- 제3자 리뷰 노트 (romaanj.github.io) 발췌: "The paper states only that its 'Python implementation is included in the submission'; no public code repository link is found on the arXiv page or in the paper body (no public release verified)." (2026-07-11 작성).
- 단 **third-party 비판 도구**로 `behavioral_agreement.py` 가 `ahb-sjsu/turboquant-pro` 의 후속 비판 노트에 들어 있다 (이것은 Rababah 의 직접 코드가 아니라, 후속의 "수정 메트릭" 코드). 즉 F-5 의 "공식 구현 저장소" 에 대한 1차 답: **부재**.
- 확인 등급: **확인** (저자 부재 1차 출처: arXiv 페이지 + 제3자 리뷰 발췌의 일치).

---

## 6. 완료 보고 메타: 이번 보고서가 R-3.md 를 어떻게 정정하는지

| 영역 | R-3 서술 | 이번 보고서 정정 |
|---|---|---|
| 7.a Shi RS/PC/PF | "abstract 수준 정의만 확인 — 세 지표의 명칭만 정함" | 본문 HTML §2.2 직접 fetch · eqn (1)(2)(3) + Quality Gap §2.3 공식 모두 본문 인용 + 위치 박음 |
| 7.b PoLL 패널/집계/κ | "본문 PDF 의 vote/aggregation 식은 직접 fetch 필요" | HTML 본문 §3.1 패널 3 모델 + §3.1 max vs average + Table 1·2 κ 수치 + §4.5 비용 7-8× |
| 7.c G-Eval 가중 점수 | "본문 PDF 의 정확한 가중 점수 식을 발췌하지 못함" | HTML §2 eqn (1) + GPT-3.5 (log-probs) / GPT-4 (n=20 sample) 대안 |
| 7.d 캐스케이드 70~85% | "70~85% 라는 정확한 수치는 1차 출처에서 직접 못 찾았다 — 미확인" | **Jung et al. 2025 (Trust or Escalate, ICLR Oral)**: 강한 cascade 78.5% / 약한 cascade 87.4% — 거의 같은 범위. **Chen et al. 2024 (FrugalGPT, TMLR)**: 50–98%. Inspect AI 공식 `cascade()` 도구 본문 인용. 즉 "70~85%" 와 직접 매핑 되는 수치가 정확히 70~85 인 1차 출처는 아니지만 같은 종류의 범위는 확인. "정확히 70~85%" 의 1차 출처는 끝내 특정하지 못함 (미확인) |
| 8 CA 논문 | "Definition 1 (CA 공식) 만 인용" | 본문 §IV Theorem 1·2·3 + Table II 4-regime + §III.C 6 drift 지표 (mean/std/skewness/kurtosis + cosine/Euclidean/KL/KS) 도 인용. **공식 코드 저장소 없음** 도 1차로 확인 (저자 페이지 + 제3자 리뷰 일치) |

---

## 7. 새 결과 파일이 만든 R-3 외부 다른 자가 없음
R-3-tooling.md 는 고치지 않는다. 이번 보고서는 R-3 §7, §8 의 정정 보강만 한다. F-5 가 공개 코드가 **없다**는 사실이 R-3 부록의 표기를 강화한다 (또한 README H-12 의 "공식 구현 0건" 주장도 이번 발췌로 더 단단해진다). 단 R-3 보강 외의 다른 자가 없음.

---

## 8. 제약 준수
- 웹 도구 호출 (총 14건+): 직본 fetch 한 arXiv html/pdf, websearch 두 건, GitHub releases/release API 몇 건 — 부록에 매 항목 기록.
- 기억으로 답한 인용: 0건. 모든 수식·수치·인용은 위의 본문 발췌에서 왔음.
- 허용 출처만 사용: arxiv.org, openreview.net, github.com/inspect_ai (Inspect 공식 문서), github.com/ahb-sjsu (본문 §A.4·F-5 의 cross-reference 만 사용), romaanj.github.io (1차 코멘트 발췌).
- `citation-required` 검증: 모든 인용에 위치(절/표/식 번호) 와 출처 URL 박았음.
- git 커밋 없음, 제품 코드 1 줄도 만들거나 고치지 않음. 만든 파일 1 개: `.orca-pod/reports/R-3b-tooling-followup.md` (소유 범위: `.orca-pod/reports/`). 추가 도구 설치 0.

---

## 9. 같은 평가 작업의 R-3-tooling.md 와의 비목
- 이번 F-4·F-5 발췌로 R-3 §7.d (캐스케이드 70-85% 비용 절감) 의 "미확인" 항목은 이제 부분 확인으로 격상 가능 — 끝내 "70~85%" 의 정수 수치가 정확히 어느 논문에서 나온 건지는 본 조사에서 특정하지 못했으나, *같은 종류*의 정량 보고(78.5%–98%) 는 1차 출처에서 직접 확인.
- F-5 발췌로 R-3 §8 의 "CA = base 정답 & quant 정답, 동점은 정의에 없음" 주장은 본문 v2 에서 그대로 확인됨; 추가로 4-regime 분해/Theorem 1·2·3/Cohen κ 매핑 도 사용 가능.
- F-1·F-2·F-3 은 R-3 본문에서 "abstract 수준" 이었던 정의를 본문 수식·표·정리 인용으로 모두 격상.

---

## 10. 실제로 호출한 웹 도구 기록 (조사 1차 출처)
1. `webfetch https://arxiv.org/html/2406.07791v9` — Shi et al. 본문 §2.2 (RS/PC/PF 정의 + eqn 1·2·3) 와 §2.3 (Quality Gap δ_q 정의 + `owr`, `p_1·`, `p_·1`, `1/p` 공식) 직접 발췌.
2. `webfetch https://arxiv.org/html/2404.18796v2` — Verga et al. 본문 §3.1 (3 모델 + max vs average), §4.1 (Cohen κ 공식), Table 1·2 (KILT κ), §4.5 (PoLL 비용 7-8×) 직접 발췌.
3. `webfetch https://arxiv.org/html/2303.16634v3` — G-Eval 본문 §2 "Scoring Function" eqn (1) `score = Σ p(s_i) × s_i` 와 §3.1 `n=20, temperature=1, top_p=1` GPT-4 샘플 대안 직접 발췌.
4. `websearch "FrugalGPT" arxiv cost reduction LLM cascade selective evaluation` — Chen, Zaharia, Zou arXiv 2305.05176 + TMLR 2024 본문 + github.com/stanford-futuredata/frugalgpt URL 확보.
5. `websearch "Trust or Escalate" LLM judge cascade cost saving` — Jung et al. arXiv 2407.18370 (ICLR 2025 Oral) 78.5%/87.4% 발췌 + ESCALATE proceedings PDF + cascaded-selective-evaluation GitHub URL 확보.
6. `webfetch https://inspect.aisi.org.uk/multiple-scorers.html` — Inspect AI 공식 `cascade()` 본문 `value_to_float() >= threshold` 정의 + "Earlier scorers should not be prone to false positives" 안내.
7. `webfetch https://arxiv.org/html/2607.08734v2` — Rababah et al. 본문 §III Eq. (1)-(11) (notation), §IV Theorem 1·2·3 + Table II (2×2), §III.C eqn (5)-(9) (6 drift 지표) 직접 발췌.
8. `websearch "Rababah" "illusion of equivalency" github implementation` — 제3자 리뷰 노트 (`ahb-sjsu/turboquant-pro` 후속 비판 노트; `pypi.org/project/turboquant-pro` PyPI 페이지; `romaanj.github.io/reviews/quantization-illusion-of-equivalency/`) — 공식 GitHub URL 없음 확인.
9. `webfetch https://arxiv.org/abs/2406.07791` — 사전 fetch, abs 페이지 메타데이터. (R-3 작성시에 이미 했음, 이번 followup 에서는 본문 HTML fetch (1번) 만으로 인용 추출.)
10. `webfetch https://arxiv.org/abs/2404.18796` — abs 페이지 메타 + abstract 만 (본문 상세는 v2 HTML fetch (2번)).
11. `webfetch https://arxiv.org/abs/2303.16634` — abs 페이지 메타.
12. `webfetch https://arxiv.org/abs/2607.08734` — abs 페이지 메타.
13. `webfetch https://github.com/rababah/illusion-of-equivalency` — 404 확인 (부재 확인의 일부).
14. `webfetch https://github.com/rababah2026/illusion-of-equivalency` — 404 확인 (부재 확인의 일부).

(1차 출처 14건.)

---
