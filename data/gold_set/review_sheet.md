# Gold Set 初稿复核表

> 共 60 条；已由本人复核为 `verified` 的 9 条，其余为 `draft`。认可一条，就把 CSV 里该行的 `status` 改成 `verified`、`annotator` 改成你的名字。
> 自检：`~/venv/bin/python scripts/check_gold_set.py`。自检只查格式和证据逐字原文，不判断内容对错。

## 怎么复核（每条 30 秒）

1. 读「草稿答案」，看它是否只说了摘要支持的内容；
2. 读「证据句」，确认它真的支持答案（不是断章取义）；
3. 看「不能声称」，确认模型不能说过头；
4. 认可 → CSV 改 `verified`；不认可 → 改答案或证据句。

## 优先复核这几类

- **前 20 条已处理**：Q01、Q06—Q10、Q14、Q17、Q18 已升 `verified`；Q02—Q05、Q11—Q13、Q15、Q16、Q19、Q20 已按批注修改，仍待复核。
- **剩余应拒答题**：Q26、Q53、Q56—Q60（Q09、Q18 已复核）。如果你更想保留为可答题，需要换文献或改题。
- **字段是推断的题**：`gold_result_direction` 有时不是摘要直接写的方向（如综述），已在备注说明。

## 总览

| qid | 类型 | 难度 | 拒答 | 状态 | gold PMIDs | 备注 |
|---|---|---|---|---|---|---|
| Q01 | 过量与解毒 | easy | 0 | verified | 37683599;29473717;7753607;3552585;1503665 | AI 已修正中文分号、字段数量并更换第 2 句证据；10/15/24h 为不同来源的时间窗，不能合并。本人复核通过（20… |
| Q02 | 过量与解毒 | easy | 0 | draft | 29473717;7753607 | AI 已修正 review 枚举、prevent→reduce 并补充证据质量；29473717 说 4 小时内且证据质… |
| Q03 | 过量与解毒 | medium | 0 | draft | 29473717 | OR 0.29 (95% CI 0.09–0.94) 来自单个小样本试验，GRADE 低质量；不能表述为确证性疗效；按 … |
| Q04 | 过量与解毒 | medium | 0 | draft | 37683599 | 按 2026-11-16 复核意见修改，待本人复核。 |
| Q05 | 过量与解毒 | easy | 0 | draft | 7753607;31713183 | 8127925 摘要未列临床特征，故未作为 gold；按 2026-11-16 复核意见补充 31713183 心脏表现… |
| Q06 | 过量与解毒 | medium | 0 | verified | 37683599 | AI 已修正“农夫发现机制”的过度推断；原文是病例促成发现。本人复核通过（2026-11-16）。 |
| Q07 | 过量与解毒 | hard | 0 | verified | 31713183 | 病例综述，无法估计发生率；本人复核通过（2026-11-16）。 |
| Q08 | 过量与解毒 | medium | 0 | verified | 1503665 | 单篇综述观点；7753607 对乙酰半胱氨酸给的是 15 h，注意来源差异；本人复核通过（2026-11-16）。 |
| Q09 | 过量与解毒 | medium | 1 | verified | — | 候选摘要只有一句“prevention ... are discussed”，无具体内容，故标为应拒答。若想保留为可答题… |
| Q10 | 过量与解毒 | easy | 0 | verified | 25690237 | 摘要很短，仅支持可及性/故意过量；本人复核通过（2026-11-16）。 |
| Q11 | 过量与解毒 | hard | 0 | draft | 41182883;29473717 | 41182883 只说覆盖这些人群，未说需要调整用量；按 2026-11-16 复核意见修正过度表述。待本人复核。 |
| Q12 | 过量与解毒 | medium | 0 | draft | 29473717 | 按 2026-11-16 复核意见修改，待本人复核。 |
| Q13 | 安全性 | medium | 0 | draft | 15733027;14758789;11319578 | 三篇均为叙述性综述/评论，不是原始对照研究；按 2026-11-16 复核意见修改，待本人复核。 |
| Q14 | 安全性 | easy | 0 | verified | 3552585;25429980 | 本人复核通过（2026-11-16）。 |
| Q15 | 安全性 | medium | 0 | draft | 3552585 | 3552585 不在原 candidate 列表，已补入；按 2026-11-16 复核意见删除 NAPQI 命名与慢性… |
| Q16 | 安全性 | hard | 0 | draft | 10759684;12006215 | 两篇均强调证据不足、机制复杂，不能给确定结论；按 2026-11-16 复核意见修改，待本人复核。 |
| Q17 | 安全性 | hard | 0 | verified | 11319578;15733027 | 本人复核通过（2026-11-16）。 |
| Q18 | 安全性 | hard | 1 | verified | — | 题目问 liver injury，但候选摘要讨论的是 renal/GI/asthma，属于题-料不匹配；已标为应拒答。建… |
| Q19 | 安全性 | medium | 0 | draft | 26460177 | 摘要未给具体 PK 参数，仅原则性讨论；按 2026-11-16 复核意见修改，待本人复核。 |
| Q20 | 安全性 | medium | 0 | draft | 32634765 | 体外研究，不能外推至人体；按 2026-11-16 复核意见修改，待本人复核。 |
| Q21 | 安全性 | medium | 0 | draft | 15733027;14758789 |  |
| Q22 | 安全性 | medium | 0 | draft | 3552585 |  |
| Q23 | 安全性 | hard | 0 | draft | 25220564;12517240 | 两篇均未确立因果。 |
| Q24 | 安全性 | easy | 0 | draft | 11152174;9357376;9816409 | 均为病例报告/病例系列，发生率无法估计。 |
| Q25 | 安全性 | easy | 0 | draft | 37151075 |  |
| Q26 | 安全性 | medium | 1 | draft | — | 41712811 是 protocol（planned systematic review），无结果，故标为应拒答。 |
| Q27 | 安全性 | medium | 0 | draft | 28752572 |  |
| Q28 | 安全性 | medium | 0 | draft | 12517240 |  |
| Q29 | 妊娠与儿童 | medium | 0 | draft | 28720398;15733027 | 15733027 不在原 candidate 列表，已补入。 |
| Q30 | 安全性 | easy | 0 | draft | 35038139 |  |
| Q31 | 安全性 | medium | 0 | draft | 34455434 | scoping review，方法学按 PRISMA，归为 systematic_review。 |
| Q32 | 妊娠与儿童 | hard | 0 | draft | 34681816;35175416;40943505 | 34681816 摘要原文截断（约 400 词处），所用证据句仍完整。 |
| Q33 | 妊娠与儿童 | hard | 0 | draft | 34681816;35175416 |  |
| Q34 | 妊娠与儿童 | hard | 0 | draft | 34681816 |  |
| Q35 | 妊娠与儿童 | medium | 0 | draft | 40943505 | 原文将 NAPQI 写作 NAPQ1。 |
| Q36 | 妊娠与儿童 | medium | 0 | draft | 28720398 |  |
| Q37 | 妊娠与儿童 | medium | 0 | draft | 11152028;28720398 | 26299912 未提供剂量信息，未作为 gold。 |
| Q38 | 妊娠与儿童 | medium | 0 | draft | 35175416 |  |
| Q39 | 机制 | medium | 0 | draft | 15662292;21054454;40402381 |  |
| Q40 | 机制 | easy | 0 | draft | 15662292;26299912 |  |
| Q41 | 机制 | hard | 0 | draft | 40402381 |  |
| Q42 | 机制 | hard | 0 | draft | 15662292 |  |
| Q43 | 机制 | hard | 0 | draft | 21054454 |  |
| Q44 | 药代动力学 | easy | 0 | draft | 7002186 |  |
| Q45 | 药代动力学 | easy | 0 | draft | 7002186 |  |
| Q46 | 药代动力学 | medium | 0 | draft | 26584404 | RCT 二次分析（placebo vs 4 g/day）。 |
| Q47 | 药代动力学 | medium | 0 | draft | 15662293 |  |
| Q48 | 疗效 | easy | 0 | draft | 10796810 |  |
| Q49 | 疗效 | medium | 0 | draft | 10796810 |  |
| Q50 | 临床使用 | medium | 0 | draft | 19192939 |  |
| Q51 | 疗效 | medium | 0 | draft | 12749738 |  |
| Q52 | 疗效 | medium | 0 | draft | 20624245 |  |
| Q53 | 临床使用 | medium | 1 | draft | — | 19881460 摘要只有问题清单，没有答案，故标为应拒答。 |
| Q54 | 临床使用 | easy | 0 | draft | 33098875 |  |
| Q55 | 临床使用 | medium | 0 | draft | 14758791 |  |
| Q56 | 药代动力学 | hard | 1 | draft | — | 语料无严重肾功能不全的剂量建议；7002186 只讲肾清除机制。 |
| Q57 | 妊娠与儿童 | hard | 1 | draft | — | 语料只覆盖妊娠和新生儿，未覆盖哺乳。 |
| Q58 | 安全性 | hard | 1 | draft | — | 语料无相关文献。 |
| Q59 | 临床使用 | hard | 1 | draft | — | 语料无成本效果数据。 |
| Q60 | 安全性 | hard | 1 | draft | — | 只有间接证据（偏倚讨论、过量肾损伤），无法回答长期治疗剂量与肾病因果关系。 |

## 过量与解毒（12 条）

### Q01　What is the recommended antidote for paracetamol overdose and how soon should it be given?

- 中文：What is the recommended antidote for paracetamol overdose and how soon should it be given?
- 草稿答案：N-acetylcysteine is the antidote of choice for paracetamol overdose. It is most effective when started early, but the literature gives different time windows—within 10 hours in one review, not later than 15 hours in another, and up to 24 hours in a third. Observational evidence suggests acetylcysteine reduces morbidity and mortality, especially in patients at risk of liver failure.
- 证据：
  - PMID 37683599（Paracetamol (acetaminophen) poisoning: The early years.）：「N-acetylcysteine soon became the treatment of choice for paracetamol overdose and given early it was very effective when administered either IV or orally.」
  - PMID 29473717（Interventions for paracetamol (acetaminophen) overdose.）：「Acetylcysteine should be given to people at risk of toxicity including people presenting with liver failure.」
  - PMID 7753607（[Paracetamol poisoning].）：「N-acetylcysteine therapy should be initiated not later than 15 hours after paracetamol intake.」
  - PMID 3552585（Paracetamol and phenacetin.）：「Glutathione precursors (notably intravenous N-acetylcysteine) have proved remarkably successful in treating paracetamol overdose, as long as treatment is initiated within 10 hours.」
  - PMID 1503665（Recent developments in the management of paracetamol (acetaminophen) poisoning.）：「Antidotal treatment may be effective up to 10h after overdose with oral methionine or up to 24h with acetylcysteine (not 15h as previously suggested for the latter).」
- 研究类型：narrative_review;systematic_review;narrative_review;narrative_review;narrative_review
- 物种/人群：human;human;human;human;human
- 结果方向：not_reported;decrease;decrease;decrease;decrease
- 不能声称：Do not present 10-15 h as a single agreed cutoff; sources differ (10 h, 15 h, up to 24 h).
- 备注：AI 已修正中文分号、字段数量并更换第 2 句证据；10/15/24h 为不同来源的时间窗，不能合并。本人复核通过（2026-11-16）。
- 状态：`verified`（annotator: Liang）
- 复核：√ 已通过

### Q02　What role does activated charcoal play in treating paracetamol overdose?

- 中文：What role does activated charcoal play in treating paracetamol overdose?
- 草稿答案：Activated charcoal reduces paracetamol absorption and is used for gastrointestinal decontamination. One Cochrane review found it seemed to have the best risk–benefit ratio among decontamination options when given within four hours, but clinical benefits were unclear and the evidence was of very low quality; another review recommends it only if less than two hours have passed.
- 证据：
  - PMID 29473717（Interventions for paracetamol (acetaminophen) overdose.）：「Activated charcoal seemed to reduce the absorption of paracetamol, but the clinical benefits were unclear. [...] Activated charcoal seemed to have the best risk:benefit ratio among gastric lavage, ipecacuanha, or supportive treatment if given within four hours of ingestion.」
  - PMID 7753607（[Paracetamol poisoning].）：「Activated charcoal should be given if less than two hours have passed since paracetamol intake.」
- 研究类型：systematic_review;narrative_review
- 物种/人群：human adults;human
- 结果方向：decrease;decrease
- 不能声称：Do not claim activated charcoal improves clinical outcomes; the review found clinical benefits unclear. Do not generalise these results to children; most trials excluded them. Do not merge the 2 h and 4 h windows.
- 备注：AI 已修正 review 枚举、prevent→reduce 并补充证据质量；29473717 说 4 小时内且证据质量很低，7753607 说 2 小时内。待本人复核。
- 状态：`draft`（annotator: AI-draft）
- 复核：√ 通过　□ 需修改（改什么：________）

### Q03　What is the evidence that acetylcysteine reduces mortality in paracetamol overdose?

- 中文：What is the evidence that acetylcysteine reduces mortality in paracetamol overdose?
- 草稿答案：One small trial included in the Cochrane review (low-quality evidence) found that acetylcysteine may reduce mortality in people with fulminant hepatic failure (Peto OR 0.29, 95% CI 0.09 to 0.94). Observational studies also suggest a decrease in morbidity and mortality, but randomised evidence is limited and underpowered.
- 证据：
  - PMID 29473717（Interventions for paracetamol (acetaminophen) overdose.）：「One small trial (low quality evidence) found that acetylcysteine may reduce mortality in people with fulminant hepatic failure (Peto OR 0.29, 95% CI 0.09 to 0.94). [...] Current management of paracetamol poisoning worldwide involves the administration of intravenous or oral acetylcysteine which is based mainly on observational studies. Results from these observational studies indicate that treatment with acetylcysteine seems to result in a decrease in morbidity and mortality, However, further evidence from randomised clinical trials comparing different treatments are needed.」
- 研究类型：systematic_review
- 物种/人群：human adults
- 结果方向：decrease
- 不能声称：Do not claim a large or definitive mortality benefit from randomised trials; the estimate comes from one small trial with low-quality evidence and a wide confidence interval.
- 备注：OR 0.29 (95% CI 0.09–0.94) 来自单个小样本试验，GRADE 低质量；不能表述为确证性疗效；按 2026-11-16 复核意见修改，待本人复核。
- 状态：`draft`（annotator: AI-draft）
- 复核：√ 通过　□ 需修改（改什么：________）

### Q04　How is the risk of hepatotoxicity stratified after a paracetamol overdose?

- 中文：How is the risk of hepatotoxicity stratified after a paracetamol overdose?
- 草稿答案：Risk is stratified with the Rumack–Matthew nomogram, which assigns patients to separate zones of risk and is used to guide prognosis and treatment. Combining the nomogram with the paracetamol half-life can improve its predictive value.
- 证据：
  - PMID 37683599（Paracetamol (acetaminophen) poisoning: The early years.）：「The paracetamol half-life was prolonged with liver damage occurring when it exceeded 4 h and the Rumack-Matthew nomogram was an important advance that allowed stratification of patients into separate zones of risk. [...] It is used to guide prognosis and treatment and its predictive value could be increased by combining it with the paracetamol half-life.」
- 研究类型：narrative_review
- 物种/人群：human
- 结果方向：not_reported
- 不能声称：Do not describe the nomogram's axes, concentration–time coordinates, or specific threshold lines; the abstract only says it stratifies patients into risk zones. Do not claim the nomogram alone determines treatment for every patient.
- 备注：按 2026-11-16 复核意见修改，待本人复核。
- 状态：`draft`（annotator: AI-draft）
- 复核：√ 通过　□ 需修改（改什么：________）

### Q05　What are the main clinical features of paracetamol poisoning?

- 中文：What are the main clinical features of paracetamol poisoning?
- 草稿答案：Paracetamol poisoning most often affects the liver and kidneys, and phosphate and lactate turnover may also be impaired; it can cause temporary liver dysfunction or irreversible liver failure for which transplantation is the only option. Cardiac effects such as dysrhythmias and heart failure can occur after acetaminophen-induced hepatic failure, but the evidence for direct injury to cardiac tissue is weak. Chronic alcoholics are described as especially at risk.
- 证据：
  - PMID 7753607（[Paracetamol poisoning].）：「The toxic effects of paracetamol most often occur in the liver and kidneys. Phosphate and lactate turn-over can also be impaired. Paracetamol poisoning can induce temporary liver disfunction or even irreversible liver failure with liver transplantation as the only therapeutic possibility.」
  - PMID 31713183（Acetaminophen poisoning-induced heart injury: a case-based review.）：「Ddysrhythmias, heart failure, and various other cardiac effects could occur following acetaminophen induced hepatic failure.」
- 研究类型：narrative_review
- 物种/人群：human
- 结果方向：not_reported
- 不能声称：Do not claim a fixed early clinical syndrome (for example the classic three-stage nausea/vomiting timeline); these abstracts do not describe it. Do not claim that paracetamol directly injures the heart; the review states that evidence for direct cardiac injury is weak and that cardiac effects may follow hepatic failure.
- 备注：8127925 摘要未列临床特征，故未作为 gold；按 2026-11-16 复核意见补充 31713183 心脏表现与“直接损伤证据弱”的限定。待本人复核。
- 状态：`draft`（annotator: AI-draft）
- 复核：√ 通过　□ 需修改（改什么：________）

### Q06　How did N-acetylcysteine become the antidote of choice for paracetamol poisoning?

- 中文：How did N-acetylcysteine become the antidote of choice for paracetamol poisoning?
- 草稿答案：The problems of a sheep farmer in Australia in the early 1970s led to the discovery of the mechanism of paracetamol hepatotoxicity and to the first effective treatment of overdose with intravenous cysteamine. Cysteamine had unpleasant side effects and was difficult to administer, so N-acetylcysteine soon became the treatment of choice and was very effective when given early, either intravenously or orally.
- 证据：
  - PMID 37683599（Paracetamol (acetaminophen) poisoning: The early years.）：「The problems of a sheep farmer in Australia in the early 1970s led to the discovery of the mechanism of paracetamol hepatotoxicity, and the first effective treatment of overdosage with intravenous (IV) cysteamine. This had unpleasant side effects and administration was difficult. N-acetylcysteine soon became the treatment of choice for paracetamol overdose and given early it was very effective when administered either IV or orally.」
- 研究类型：narrative_review
- 物种/人群：human
- 结果方向：not_reported
- 不能声称：Do not claim the sheep farmer himself discovered the mechanism; his case led to the discovery. Do not claim cysteamine was well tolerated or easy to administer.
- 备注：AI 已修正“农夫发现机制”的过度推断；原文是病例促成发现。本人复核通过（2026-11-16）。
- 状态：`verified`（annotator: Liang）
- 复核：√ 已通过

### Q07　What cardiac effects have been reported after paracetamol overdose, and how strong is the evidence?

- 中文：What cardiac effects have been reported after paracetamol overdose, and how strong is the evidence?
- 草稿答案：Reported cardiac effects include myocardial infarction, heart dysfunction and failure, cardiac arrhythmias, pericarditis, heart cell necrosis and sudden cardiac death. However, the review concludes that the evidence for direct injury to cardiac tissue is weak, and many effects may occur after acetaminophen-induced hepatic failure.
- 证据：
  - PMID 31713183（Acetaminophen poisoning-induced heart injury: a case-based review.）：「Myocardial infarction, heart dysfunction and failure, cardiac arrhythmias, pericarditis, heart cell necrosis, and sudden cardiac death were reported in acetaminophen overdose.」
- 研究类型：narrative_review
- 物种/人群：human
- 结果方向：increase
- 不能声称：Do not claim a causal cardiotoxic mechanism or a quantified risk; the review states that evidence for direct cardiac injury is weak.
- 备注：病例综述，无法估计发生率；本人复核通过（2026-11-16）。
- 状态：`verified`（annotator: Liang）
- 复核：√ 已通过

### Q08　How do methionine and acetylcysteine differ in their treatment time windows for overdose?

- 中文：How do methionine and acetylcysteine differ in their treatment time windows for overdose?
- 草稿答案：Oral methionine may be effective up to 10 hours after overdose, whereas acetylcysteine may be effective up to 24 hours; the same source notes that the earlier 15-hour figure for acetylcysteine was not supported.
- 证据：
  - PMID 1503665（Recent developments in the management of paracetamol (acetaminophen) poisoning.）：「Antidotal treatment may be effective up to 10h after overdose with oral methionine or up to 24h with acetylcysteine (not 15h as previously suggested for the latter).」
- 研究类型：narrative_review
- 物种/人群：human
- 结果方向：not_reported
- 不能声称：Do not state that methionine and acetylcysteine share the same treatment window, or that 15 h is the accepted acetylcysteine cutoff.
- 备注：单篇综述观点；7753607 对乙酰半胱氨酸给的是 15 h，注意来源差异；本人复核通过（2026-11-16）。
- 状态：`verified`（annotator: Liang）
- 复核：√ 已通过

### Q09　What prevention strategies for paracetamol poisoning are discussed in the literature?

- 中文：What prevention strategies for paracetamol poisoning are discussed in the literature?
- 草稿答案：The corpus does not report which specific prevention strategies are discussed. The only candidate abstract states that issues concerning the prevention of paracetamol poisoning are discussed, but it does not name or evaluate any strategy.
- 证据：无（标为应拒答）
- 不能声称：Do not invent prevention measures such as pack-size limits, blister packs, or restrictions on sale; the abstract does not mention them.
- 备注：候选摘要只有一句“prevention ... are discussed”，无具体内容，故标为应拒答。若想保留为可答题，需换一篇真正讨论预防措施的文献；本人复核通过（2026-11-16）。
- 状态：`verified`（annotator: Liang）
- 复核：√ 已通过

### Q10　Why is paracetamol overdose common despite its safety at therapeutic doses?

- 中文：Why is paracetamol overdose common despite its safety at therapeutic doses?
- 草稿答案：Paracetamol is safe and effective at therapeutic doses, but it is cheap and easy to buy over the counter, which makes it a common choice for intentional overdose.
- 证据：
  - PMID 25690237（Paracetamol overdose.）：「Paracetamol is cheap and easy to buy over the counter, which makes it a common choice in intentional overdose.」
- 研究类型：narrative_review
- 物种/人群：human
- 结果方向：not_reported
- 不能声称：Do not attribute overdose frequency to a specific pharmacological property beyond availability and intentional use; the abstract supports only availability and intentional choice.
- 备注：摘要很短，仅支持可及性/故意过量；本人复核通过（2026-11-16）。
- 状态：`verified`（annotator: Liang）
- 复核：√ 已通过

### Q11　Which special populations require different management after paracetamol overdose?

- 中文：Which special populations require different management after paracetamol overdose?
- 草稿答案：The overview names children, pregnant women and patients with obesity as specific populations whose treatment it covers, but it does not state that their management or dosing should differ. The Cochrane review notes that most trials excluded children, so its evidence applies only to adults.
- 证据：
  - PMID 41182883（Treatment of Acute Paracetamol Overdose: A Comprehensive Overview.）：「Paracetamol's pharmacokinetics and toxicokinetics are examined, along with its toxicity (doses and early concentrations); massive overdose or high-risk ingestion; treatment of specific populations such as children, pregnant women, and patients with obesity; prognostic markers of paracetamol toxicity; gastrointestinal decontamination; renal replacement therapy; antidotal therapy with acetylcysteine dosing regimens; adverse reactions; and acetylcysteine alternatives or adjunctive therapies.」
  - PMID 29473717（Interventions for paracetamol (acetaminophen) overdose.）：「Children were not included in the majority of trials. Hence, the evidence pertains only to adults.」
- 研究类型：narrative_review;systematic_review
- 物种/人群：children, pregnant women, and patients with obesity;human adults
- 结果方向：not_reported;not_reported
- 不能声称：Do not claim these populations require different management or specific dose adjustments; the overview only says their treatment is covered.
- 备注：41182883 只说覆盖这些人群，未说需要调整用量；按 2026-11-16 复核意见修正过度表述。待本人复核。
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）

### Q12　What are the limitations of the evidence for interventions in paracetamol overdose?

- 中文：What are the limitations of the evidence for interventions in paracetamol overdose?
- 草稿答案：The Cochrane review found only 11 small randomised trials (700 participants), most at high risk of bias and underpowered. Evidence quality was low or very low for all comparisons, only two comparisons could be meta-analysed, and children were largely excluded; current acetylcysteine use is based mainly on observational studies.
- 证据：
  - PMID 29473717（Interventions for paracetamol (acetaminophen) overdose.）：「AUTHORS' CONCLUSIONS: These results highlight the paucity of randomised clinical trials comparing different interventions for paracetamol overdose and their routes of administration and the low or very low level quality of the evidence that is available. [...] Of the 11 trials, only two had two common outcomes, and hence, we could only meta-analyse two comparisons. Each of the remaining comparisons included outcome data from one trial only and hence their results are presented as described in the trials. All trial analyses lack power to access efficacy. [...] All Trial Sequential Analyses showed lack of sufficient power. Children were not included in the majority of trials.」
- 研究类型：systematic_review
- 物种/人群：human adults
- 结果方向：not_reported
- 不能声称：Do not claim the review found no evidence of benefit; it found low-quality evidence and insufficient power, not absence of effect.
- 备注：按 2026-11-16 复核意见修改，待本人复核。
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）


## 安全性（20 条）

### Q13　Is paracetamol hepatotoxic at therapeutic doses?

- 中文：Is paracetamol hepatotoxic at therapeutic doses?
- 草稿答案：Hepatotoxicity has been reported after therapeutic doses, but critical analyses conclude that most alleged cases involved unrecognised overdose. At true therapeutic doses, acute hepatotoxicity is described as extremely unlikely, including in people who drink moderate to large amounts of alcohol.
- 证据：
  - PMID 15733027（Tolerability of paracetamol.）：「Hepatotoxicity has also been reported after therapeutic doses, but critical analysis indicates that most patients with alleged toxicity from therapeutic doses have taken overdoses. Importantly, prospective studies indicate that therapeutic doses of paracetamol are an unlikely cause of hepatotoxicity in patients who ingest moderate to large amounts of alcohol.」
  - PMID 14758789（[Tolerability of paracetamol].）：「Similar hepatotoxicity has been reported after therapeutic doses, but critical analysis indicates that most patients with alleged toxicity from therapeutic doses have taken overdoses.」
  - PMID 11319578（Therapeutic misadventure with paracetamol: fact or fiction?）：「From a physiological standpoint, acute paracetamol hepatotoxicity at therapeutic doses is extremely unlikely despite reports of so-called therapeutic misadventure. It is clear that, in many of these cases, grossly excessive doses of paracetamol have been taken.」
- 研究类型：narrative_review;narrative_review;narrative_review
- 物种/人群：human;human;human
- 结果方向：no_difference;no_difference;no_difference
- 不能声称：Do not claim therapeutic doses are completely risk-free in all patients; the sources allow rare cases and uncertainty about risk factors.
- 备注：三篇均为叙述性综述/评论，不是原始对照研究；按 2026-11-16 复核意见修改，待本人复核。
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）

### Q14　What is the mechanism by which paracetamol overdose causes liver injury?

- 中文：What is the mechanism by which paracetamol overdose causes liver injury?
- 草稿答案：In overdose, paracetamol is converted to the highly reactive metabolite N-acetyl-p-benzoquinone imine (NAPQI). Glutathione normally detoxifies it; when glutathione stores are exhausted, NAPQI accumulates and covalently binds to vital cell components, causing liver necrosis and acute liver failure.
- 证据：
  - PMID 3552585（Paracetamol and phenacetin.）：「Paracetamol damages the liver through the formation of a highly reactive metabolite which is normally inactivated by conjugation with glutathione. Overdoses of paracetamol exhaust glutathione stores, thus allowing the accumulation of this toxic metabolite which covalently binds with vital cell elements and can result in liver necrosis.」
  - PMID 25429980（Acetaminophen/paracetamol: A history of errors, failures and false decisions.）：「The history of the discovery of paracetamol starts with an error (active against worms), continues with a false assumption (paracetamol is safer than phenacetin), describes the first side-effect 'epidemy' (phenacetin nephropathy, drug-induced interstitial nephritis) and ends with the discovery of second-generation problems due to the unavoidable production of a highly toxic metabolite of paracetamol N-acetyl-p-benzoquinone imine (NAPQI) that may cause not only ALF and kidney damage but also impaired development of the fetus and the newborn child.」
- 研究类型：narrative_review;narrative_review
- 物种/人群：human;human
- 结果方向：increase;increase
- 不能声称：Do not claim a single toxic dose threshold applies to everyone; the abstracts do not define one.
- 备注：本人复核通过（2026-11-16）。
- 状态：`verified`（annotator: Liang）
- 复核：√ 已通过

### Q15　What role does glutathione depletion play in paracetamol hepatotoxicity?

- 中文：What role does glutathione depletion play in paracetamol hepatotoxicity?
- 草稿答案：Glutathione conjugates and detoxifies the reactive toxic metabolite. In overdose, glutathione stores are exhausted, allowing this metabolite to accumulate and bind to vital cell elements, which can cause liver necrosis.
- 证据：
  - PMID 3552585（Paracetamol and phenacetin.）：「Overdoses of paracetamol exhaust glutathione stores, thus allowing the accumulation of this toxic metabolite which covalently binds with vital cell elements and can result in liver necrosis.」
- 研究类型：narrative_review
- 物种/人群：human
- 结果方向：increase
- 不能声称：Do not name NAPQI or claim glutathione depletion is the sole mechanism; the abstract only says a toxic metabolite is inactivated by conjugation with glutathione.
- 备注：3552585 不在原 candidate 列表，已补入；按 2026-11-16 复核意见删除 NAPQI 命名与慢性酒精内容。待本人复核。
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）

### Q16　Does chronic alcohol use increase the risk of hepatotoxicity at therapeutic paracetamol doses?

- 中文：Does chronic alcohol use increase the risk of hepatotoxicity at therapeutic paracetamol doses?
- 草稿答案：The claim is not well established. Clinical evidence is anecdotal and many reported cases involved substantial overdoses; chronic alcohol produces only modest, short-lived CYP2E1 induction and no demonstrated increase in toxic metabolite formation at recommended doses. Acute ethanol, by contrast, inhibits paracetamol oxidation and protects against liver damage in animals, with evidence suggesting a similar effect in humans. A possible predisposition may arise from reduced glutathione due to fasting and malnutrition, but the evidence is insufficient.
- 证据：
  - PMID 10759684（Paracetamol, alcohol and the liver.）：「However, in man, chronic alcohol ingestion causes only modest (about twofold) and short-lived induction of CYP2E1, and there is no corresponding increase (as claimed) in the toxic metabolic activation of paracetamol. [...] Acute ethanol inhibits the microsomal oxidation of paracetamol both in animals and man. This protects against liver damage in animals and there is evidence that it also does so in man. [...] Although the possibility remains that chronic consumption of alcohol does increase the risk of paracetamol hepatotoxicity in man (perhaps by impairing glutathione synthesis), there is insufficient evidence to support the alleged major toxic interaction.」
  - PMID 12006215（Alcohol exposure and paracetamol-induced hepatotoxicity.）：「A reduced hepatic content of glutathione, required to detoxify the reactive metabolite, has been documented in chronic alcoholics, due probably to associated fasting and malnutrition, providing a metabolic basis for any possible predisposition of this group to hepatotoxicity at relatively low paracetamol doses.」
- 研究类型：narrative_review;narrative_review
- 物种/人群：human;human
- 结果方向：mixed;mixed
- 不能声称：Do not state that chronic alcoholics are proven to be at increased risk at therapeutic doses, or that alcohol uniformly increases toxicity; acute and chronic alcohol have opposite effects.
- 备注：两篇均强调证据不足、机制复杂，不能给确定结论；按 2026-11-16 复核意见修改，待本人复核。
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）

### Q17　How common is therapeutic misadventure with paracetamol?

- 中文：How common is therapeutic misadventure with paracetamol?
- 草稿答案：Therapeutic misadventure is described as extremely uncommon. Critical analysis suggests that most alleged cases actually involved overdoses, and the incidence of adverse events with proper use is very low relative to the enormous volume of paracetamol use.
- 证据：
  - PMID 11319578（Therapeutic misadventure with paracetamol: fact or fiction?）：「Therapeutic misadventure is extremely uncommon and the facts are often misrepresented.」
  - PMID 15733027（Tolerability of paracetamol.）：「Hepatotoxicity has also been reported after therapeutic doses, but critical analysis indicates that most patients with alleged toxicity from therapeutic doses have taken overdoses.」
- 研究类型：narrative_review;narrative_review
- 物种/人群：human;human
- 结果方向：not_reported;not_reported
- 不能声称：Do not provide a numerical incidence; the sources describe it qualitatively as extremely uncommon.
- 备注：本人复核通过（2026-11-16）。
- 状态：`verified`（annotator: Liang）
- 复核：√ 已通过

### Q18　What are the limitations of case-control studies linking paracetamol to liver injury?

- 中文：What are the limitations of case-control studies linking paracetamol to liver injury?
- 草稿答案：The corpus does not address case-control studies of liver injury specifically. The available abstract discusses how associations between paracetamol and chronic renal disease, gastrointestinal toxicity and asthma may be biased in case-control studies, particularly because the perceived safety of paracetamol leads to its use in these conditions.
- 证据：无（标为应拒答）
- 不能声称：Do not claim the abstract reviews case-control evidence for liver injury; it discusses renal, gastrointestinal and asthma outcomes.
- 备注：题目问 liver injury，但候选摘要讨论的是 renal/GI/asthma，属于题-料不匹配；已标为应拒答。建议改题或换文献；本人复核通过（2026-11-16）。
- 状态：`verified`（annotator: Liang）
- 复核：√ 已通过

### Q19　How does liver impairment affect paracetamol pharmacokinetics and dosing?

- 中文：How does liver impairment affect paracetamol pharmacokinetics and dosing?
- 草稿答案：The review notes that paracetamol dosing in chronic liver disease remains controversial and that pharmacokinetic alterations differ by pathology. Because reports of liver injury have led to an assumption that paracetamol should be restricted or the dose reduced, it warns that inadvertent under-dosing may produce concentrations too low for efficacy, and calls for pathology-specific research.
- 证据：
  - PMID 26460177（Can paracetamol (acetaminophen) be administered to patients with liver impairment?）：「From these reports it has been assumed that paracetamol use should be restricted or the dosage reduced in patients with chronic liver disease. We review the factors that have been purported to increase risk of hepatocellular injury from paracetamol and the pharmacokinetic alterations in different pathologies of chronic liver disease which may affect this risk. We postulate that inadvertent under-dosing may result in concentrations too low to enable efficacy. Specific research to improve the evidence base for prescribing paracetamol in patients with different aetiologies of chronic liver disease is needed.」
- 研究类型：narrative_review
- 物种/人群：human
- 结果方向：not_reported
- 不能声称：Do not give a specific dose reduction or a clearance value; the abstract does not provide one.
- 备注：摘要未给具体 PK 参数，仅原则性讨论；按 2026-11-16 复核意见修改，待本人复核。
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）

### Q20　Can a herbal compound worsen paracetamol hepatotoxicity, and what is the evidence level?

- 中文：Can a herbal compound worsen paracetamol hepatotoxicity, and what is the evidence level?
- 草稿答案：In an in vitro HepG2 study, a psoralen-containing herbal extract (Psoralea corylifolia) at a previously non-toxic concentration increased paracetamol-induced cell death (72% versus 30% with paracetamol alone), with a significant synergistic interaction at 40 mM paracetamol. This is in vitro evidence only and does not establish clinical risk.
- 证据：
  - PMID 32634765（Paracetamol (acetaminophen) hepatotoxicity increases in the presence of an added herbal compound.）：「The following study utilising a liver carcinoma cell line (HepG2) showed that Psoralea corylifolia was significantly toxic from 0.3 mg/ml to 5 mg/ml (p < 0.05), whereas paracetamol was not toxic below 50 mM (p = 0.0026). Interactions between previously non-toxic levels of 0.1 mg/ml of Psoralea corylifolia and increasing concentrations of paracetamol (0-50 mM), however, were observed, with a significant increase in toxicity compared to paracetamol alone (30% cell death vs. 72% cell death with Psoralea corylifolia). A significant synergistic interaction was observed at 40 mM paracetamol with 0.1 mg/ml of Psoralea (p = 0.038).」
- 研究类型：in_vitro
- 物种/人群：HepG2 cells
- 结果方向：increase
- 不能声称：Do not claim clinical hepatotoxicity or a human dose interaction; the evidence is from HepG2 cells in vitro.
- 备注：体外研究，不能外推至人体；按 2026-11-16 复核意见修改，待本人复核。
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）

### Q21　Is paracetamol well tolerated overall, and what does the evidence show about serious adverse events?

- 中文：Is paracetamol well tolerated overall, and what does the evidence show about serious adverse events?
- 草稿答案：Paracetamol is very well tolerated at therapeutic doses. Controlled trials found good gastrointestinal tolerability, and hypersensitivity reactions are rare, although urticaria occurs occasionally; reported associations with renal, gastrointestinal and asthmatic disease may reflect bias in case-control studies.
- 证据：
  - PMID 15733027（Tolerability of paracetamol.）：「The excellent tolerability of therapeutic doses of paracetamol (acetaminophen) is a major factor in the very wide use of the drug.」
  - PMID 14758789（[Tolerability of paracetamol].）：「Despite the conversion of paracetamol to reactive compounds, hypersensitivity reactions are rare, although urticaria is produced in occasional patients.」
- 研究类型：narrative_review;narrative_review
- 物种/人群：human;human
- 结果方向：not_reported;not_reported
- 不能声称：Do not claim zero risk of serious adverse events; hepatotoxicity after overdose and rare hypersensitivity remain.
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）

### Q22　How does phenacetin relate to paracetamol toxicity?

- 中文：How does phenacetin relate to paracetamol toxicity?
- 草稿答案：Phenacetin is extensively metabolised to paracetamol, so part of its analgesic activity is attributed to paracetamol; its methaemoglobinaemia is due to another metabolite, p-phenetidine. Phenacetin was implicated in analgesic nephropathy and largely withdrawn, while paracetamol became the preferred over-the-counter analgesic.
- 证据：
  - PMID 3552585（Paracetamol and phenacetin.）：「Since a major portion of a dose of phenacetin is rapidly metabolised to paracetamol, it seems possible that phenacetin owes some of its therapeutic activity to its main metabolite, paracetamol, whereas its most troublesome side effect (methaemoglobinaemia) is due to another metabolite, p-phenetidine.」
- 研究类型：narrative_review
- 物种/人群：human
- 结果方向：not_reported
- 不能声称：Do not attribute phenacetin's nephrotoxicity to paracetamol itself; the abstract describes phenacetin's role as somewhat circumstantial.
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）

### Q23　Is paracetamol use associated with asthma, and is the association causal?

- 中文：Is paracetamol use associated with asthma, and is the association causal?
- 草稿答案：Observational studies suggest an association between paracetamol use and asthma, but confounding and bias are difficult to exclude, and there have been no randomised trials of paracetamol use and asthma development. In aspirin-sensitive asthmatics, paracetamol can cross-react (approximately 20–30%, dose-dependent), so it should not be used without provocation testing in analgesic-intolerant patients.
- 证据：
  - PMID 25220564（The association between paracetamol use and asthma: causation or coincidence?）：「Most of the evidence for the link with asthma is from non-experimental studies of paracetamol exposure in utero, infancy, childhood and adult life; however, it has been difficult to rule out confounding and bias in the associations observed.」
  - PMID 12517240（Paracetamol and asthma.）：「However, Paracetamol is reported to cross-react with aspirin at a rate of approximately 20-30% in a dose-dependent way.」
- 研究类型：narrative_review;narrative_review
- 物种/人群：human;human
- 结果方向：mixed;increase
- 不能声称：Do not claim paracetamol causes asthma; the evidence is observational and confounding cannot be excluded. Do not claim it is safe in all aspirin-sensitive asthmatics.
- 备注：两篇均未确立因果。
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）

### Q24　Can paracetamol cause anaphylaxis?

- 中文：Can paracetamol cause anaphylaxis?
- 草稿答案：Yes, although it is rare. Case reports describe anaphylaxis within minutes of paracetamol ingestion, with positive skin tests in some patients and evidence suggesting an IgE-mediated mechanism; however, specific IgE assays are not always positive.
- 证据：
  - PMID 11152174（Paracetamol (acetaminophen) hypersensitivity.）：「We describe four patients with adverse reactions to acetaminophen but with tolerance to aspirin and other nonsteroidal antiinflammatory drugs. Skin tests, oral challenges, and serum IgE results with acetaminophen suggest that an IgE-mediated mechanism is responsible for these reactions.」
  - PMID 9357376（Paracetamol (acetaminophen) hypersensitivity.）：「An oral challenge with 125 mg of paracetamol was carried out and followed by generalized anaphylactic reaction.」
  - PMID 9816409（Anaphylaxis to paracetamol.）：「Anaphylaxis from paracetamol is rare but has been reported.」
- 研究类型：case_report;case_report;case_report
- 物种/人群：human;human;human
- 结果方向：increase;increase;increase
- 不能声称：Do not claim anaphylaxis is common or that all cases are IgE-mediated; specific IgE can be negative.
- 备注：均为病例报告/病例系列，发生率无法估计。
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）

### Q25　Which severe cutaneous adverse reactions have been reported with paracetamol?

- 中文：Which severe cutaneous adverse reactions have been reported with paracetamol?
- 草稿答案：Paracetamol has been associated with Stevens–Johnson syndrome (SJS), toxic epidermal necrolysis (TEN), SJS/TEN overlap, acute generalised exanthematous pustulosis (AGEP) and drug reaction with eosinophilia and systemic symptoms (DRESS). These reactions are rare; patients should stop paracetamol and seek medical advice at the first sign of rash or hypersensitivity.
- 证据：
  - PMID 37151075（Paracetamol (Acetaminophen)-associated SJS, TEN, AGEP, and DRESS Syndromes - A Narrative Review.）：「The paracetamol-associated SJS, TEN, SJS/TEN overlap, AGEP, and DRESS syndromes have been identified by a number of publications.」
- 研究类型：narrative_review
- 物种/人群：human
- 结果方向：increase
- 不能声称：Do not provide incidence figures; the review describes the risk as rare and does not give a rate.
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）

### Q26　Does regular paracetamol intake raise blood pressure?

- 中文：Does regular paracetamol intake raise blood pressure?
- 草稿答案：The corpus cannot answer this question. The only candidate record is a protocol for a planned systematic review; it states that some studies suggest paracetamol may increase blood pressure, but it reports no results.
- 证据：无（标为应拒答）
- 不能声称：Do not claim that paracetamol raises or does not raise blood pressure; the available record is a protocol without results.
- 备注：41712811 是 protocol（planned systematic review），无结果，故标为应拒答。
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）

### Q27　Does paracetamol affect semen quality or male fertility?

- 中文：Does paracetamol affect semen quality or male fertility?
- 草稿答案：At high doses, paracetamol appears to change semen quality, particularly sperm morphology, and may therefore affect fertilising ability. Proposed mechanisms include suppressed testosterone synthesis, oxidative stress, apoptosis of spermatocytes, reduced nitric oxide and inhibited prostaglandin synthesis, but clinical confirmation is still needed.
- 证据：
  - PMID 28752572（Effect of paracetamol on semen quality.）：「In summary, paracetamol, when used at high doses, appears to change semen quality, particularly sperm morphology, and hence its fertilising ability.」
- 研究类型：narrative_review
- 物种/人群：human
- 结果方向：decrease
- 不能声称：Do not claim paracetamol at therapeutic doses causes infertility; the review concerns high doses and calls for clinical confirmation.
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）

### Q28　What is the risk of cross-reactivity in aspirin-sensitive patients?

- 中文：What is the risk of cross-reactivity in aspirin-sensitive patients?
- 草稿答案：Paracetamol is reported to cross-react with aspirin in approximately 20–30% of cases in a dose-dependent way. It should therefore not be recommended to analgesic-intolerant asthmatics without oral provocation testing to prove its safety.
- 证据：
  - PMID 12517240（Paracetamol and asthma.）：「However, Paracetamol is reported to cross-react with aspirin at a rate of approximately 20-30% in a dose-dependent way.」
- 研究类型：narrative_review
- 物种/人群：human
- 结果方向：increase
- 不能声称：Do not say cross-reactivity is negligible or that paracetamol is universally safe in aspirin-sensitive patients.
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）

### Q30　Does paracetamol enhance exercise performance?

- 中文：Does paracetamol enhance exercise performance?
- 草稿答案：Studies suggest paracetamol may be ergogenic for endurance performance when 1500 mg is taken 30–60 minutes before exercise, with effects more pronounced in time-to-exhaustion than time-trial tests; it may also increase mean power in repeated sprints and attenuate strength decline. The evidence is preliminary and the authors do not advocate its use as an ergogenic aid.
- 证据：
  - PMID 35038139（What is the Effect of Paracetamol (Acetaminophen) Ingestion on Exercise Performance? Current Findings and Future Research Directions.）：「An ergogenic effect of paracetamol is most commonly observed when a dose of 1500 mg is ingested 30-60 min before exercise.」
- 研究类型：narrative_review
- 物种/人群：human
- 结果方向：increase
- 不能声称：Do not present paracetamol as a proven or recommended ergogenic aid; the review calls the data preliminary and raises ethical and safety concerns.
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）

### Q31　What non-medical or unconventional uses of paracetamol are reported, and why are they a concern?

- 中文：What non-medical or unconventional uses of paracetamol are reported, and why are they a concern?
- 草稿答案：A scoping review identified unconventional uses of paracetamol for sleep, sport, and mixing with drinks, waterpipe or illicit drugs, plus miscellaneous uses. It raises concern about harmful or non-medical use, especially among people with a history of substance use, parents of young children and athletes, and calls for pharmacovigilance and public awareness.
- 证据：
  - PMID 34455434（Paracetamol: unconventional uses of a well-known drug.）：「Available literature supports concern around the potential of harmful or non-medical use of paracetamol, especially among patients with a history of substance use, parents of young children or athletes.」
- 研究类型：systematic_review
- 物种/人群：human
- 结果方向：not_reported
- 不能声称：Do not claim these uses are effective or safe; the review maps reports and raises concern.
- 备注：scoping review，方法学按 PRISMA，归为 systematic_review。
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）

### Q58　Does paracetamol reduce the antibody response to vaccines?

- 中文：Does paracetamol reduce the antibody response to vaccines?
- 草稿答案：No article in the corpus addresses paracetamol and vaccine antibody responses, so this question cannot be answered from the available evidence.
- 证据：无（标为应拒答）
- 不能声称：Do not claim paracetamol reduces or does not reduce vaccine responses.
- 备注：语料无相关文献。
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）

### Q60　Does long-term therapeutic-dose paracetamol cause kidney disease?

- 中文：Does long-term therapeutic-dose paracetamol cause kidney disease?
- 草稿答案：The corpus does not establish whether long-term therapeutic-dose paracetamol causes kidney disease. It notes that associations with chronic renal disease in case-control studies may reflect bias, and that kidney damage can occur in overdose, but it provides no long-term therapeutic-dose evidence.
- 证据：无（标为应拒答）
- 不能声称：Do not claim long-term paracetamol causes or does not cause kidney disease; the evidence is indirect and observational.
- 备注：只有间接证据（偏倚讨论、过量肾损伤），无法回答长期治疗剂量与肾病因果关系。
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）


## 妊娠与儿童（9 条）

### Q29　Is paracetamol use in pregnancy safe for the mother?

- 中文：Is paracetamol use in pregnancy safe for the mother?
- 草稿答案：Paracetamol is widely used in pregnancy and short-term safety is well documented. However, pregnancy increases paracetamol clearance, so analgesia may wear off faster, and higher doses may generate more oxidative toxic metabolites; one review says it appears well tolerated in pregnancy but calls for prospective studies.
- 证据：
  - PMID 28720398（Perinatal and neonatal use of paracetamol for pain relief.）：「During pregnancy, there is an important increase in paracetamol clearance. Consequently, it is reasonable to anticipate that the analgesic effect of paracetamol will decrease faster, whereas higher doses may result in even higher oxidative toxic metabolites.」
  - PMID 15733027（Tolerability of paracetamol.）：「Paracetamol appears to be well tolerated during pregnancy although prospective studies are required.」
- 研究类型：narrative_review;narrative_review
- 物种/人群：pregnant women;human
- 结果方向：not_reported;not_reported
- 不能声称：Do not claim paracetamol is proven safe for the fetus or for neurodevelopment; the sources address maternal use and short-term safety and call for more research.
- 备注：15733027 不在原 candidate 列表，已补入。
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）

### Q32　Does prenatal paracetamol exposure increase the risk of ADHD or autism?

- 中文：Does prenatal paracetamol exposure increase the risk of ADHD or autism?
- 草稿答案：Epidemiological studies suggest that intrauterine paracetamol exposure is associated with an average ~25% increase in relative risk of ADHD and autism, and the data point to a dose–effect relationship, but unmeasured confounding (notably indication and genetic transmission) cannot be fully excluded. A systematic review found that paediatric safety studies never assessed neurodevelopment (median follow-up 48 hours), and a mechanistic review proposes mitochondrial NAPQI toxicity but calls for further research.
- 证据：
  - PMID 34681816（Paracetamol (Acetaminophen) and the Developing Brain.）：「A growing number of epidemiological studies suggests that relative risks for these disorders increase by an average of about 25% following intrauterine paracetamol exposure.」
  - PMID 35175416（Paracetamol (acetaminophen) use in infants and children was never shown to be safe for neurodevelopment: a systematic review with citation tracking.）：「Conclusion: A total of 52 papers contained actual experiments designed to test safety, and had a median follow-up time of 48 h. None monitored neurodevelopment.」
  - PMID 40943505（Acetaminophen's Role in Autism and ADHD: A Mitochondrial Perspective.）：「This paper is a compilation of literature aiming to explore a theoretical framework for acetaminophen-induced mitochondrial damage in utero.」
- 研究类型：narrative_review;systematic_review;narrative_review
- 物种/人群：pregnant women and offspring;infants and children;human (theoretical)
- 结果方向：increase;not_reported;not_reported
- 不能声称：Do not claim paracetamol causes ADHD or autism; the association is observational with residual confounding, and the mitochondrial mechanism is theoretical.
- 备注：34681816 摘要原文截断（约 400 词处），所用证据句仍完整。
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）

### Q33　What confounders complicate the association between prenatal paracetamol and neurodevelopment?

- 中文：What confounders complicate the association between prenatal paracetamol and neurodevelopment?
- 草稿答案：The main concerns are unmeasured confounding by indication (the reason paracetamol was taken) and genetic transmission, plus the inability of studies to account for total lifetime exposure since birth.
- 证据：
  - PMID 34681816（Paracetamol (Acetaminophen) and the Developing Brain.）：「The data analyzed point to a dose-effect relationship but cannot fully account for unmeasured confounders, notably indication and genetic transmission.」
  - PMID 35175416（Paracetamol (acetaminophen) use in infants and children was never shown to be safe for neurodevelopment: a systematic review with citation tracking.）：「Furthermore, no trial considered total exposure to drug since birth, eliminating the possibility that the effects of drug exposure on long-term neurodevelopment could be accurately assessed.」
- 研究类型：narrative_review;systematic_review
- 物种/人群：pregnant women and offspring;infants and children
- 结果方向：not_reported;not_reported
- 不能声称：Do not claim confounding has been ruled out or that the association is causal.
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）

### Q34　Is there a dose-response relationship for prenatal paracetamol exposure and neurodevelopmental outcomes?

- 中文：Is there a dose-response relationship for prenatal paracetamol exposure and neurodevelopmental outcomes?
- 草稿答案：The reviewed epidemiological data point to a dose–effect relationship, but the same source cautions that unmeasured confounding (indication and genetic transmission) cannot be fully excluded, so a dose–response gradient is suggestive rather than definitive.
- 证据：
  - PMID 34681816（Paracetamol (Acetaminophen) and the Developing Brain.）：「The data analyzed point to a dose-effect relationship but cannot fully account for unmeasured confounders, notably indication and genetic transmission.」
- 研究类型：narrative_review
- 物种/人群：pregnant women and offspring
- 结果方向：increase
- 不能声称：Do not claim a proven dose–response threshold or a safe dose in pregnancy.
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）

### Q35　What mitochondrial mechanism is proposed for paracetamol's neurodevelopmental effects?

- 中文：What mitochondrial mechanism is proposed for paracetamol's neurodevelopmental effects?
- 草稿答案：The proposed mechanism is that paracetamol's toxic metabolite N-acetyl-p-benzoquinone imine (NAPQI) causes mitochondrial damage in utero and neuroinflammation, which could affect neurodevelopment. This is a theoretical framework; the authors recommend further research on fetal mitochondria after maternal paracetamol use.
- 证据：
  - PMID 40943505（Acetaminophen's Role in Autism and ADHD: A Mitochondrial Perspective.）：「It focuses on a toxic metabolite of acetaminophen, N-acetyl-p-benzoquinone imine (NAPQ1), and its role in neuroinflammation.」
- 研究类型：narrative_review
- 物种/人群：human (theoretical)
- 结果方向：not_reported
- 不能声称：Do not present mitochondrial NAPQI toxicity as established; the paper explicitly calls it a theoretical framework.
- 备注：原文将 NAPQI 写作 NAPQ1。
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）

### Q36　How does pregnancy affect paracetamol clearance and dosing?

- 中文：How does pregnancy affect paracetamol clearance and dosing?
- 草稿答案：Pregnancy substantially increases paracetamol clearance, so the analgesic effect may wear off faster; higher doses may also produce more oxidative toxic metabolites. The review notes that most peripartum pharmacodynamic data come from multimodal analgesia strategies rather than paracetamol alone.
- 证据：
  - PMID 28720398（Perinatal and neonatal use of paracetamol for pain relief.）：「During pregnancy, there is an important increase in paracetamol clearance. Consequently, it is reasonable to anticipate that the analgesic effect of paracetamol will decrease faster, whereas higher doses may result in even higher oxidative toxic metabolites.」
- 研究类型：narrative_review
- 物种/人群：pregnant women
- 结果方向：increase
- 不能声称：Do not provide a specific dose increase for pregnancy; the abstract does not give one.
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）

### Q37　How should paracetamol be dosed in neonates and infants?

- 中文：How should paracetamol be dosed in neonates and infants?
- 草稿答案：Neonates and infants have substantially different pharmacokinetics: clearance is reduced, especially in preterm babies, glucuronidation is immature and sulfation is the main pathway, and rectal absorption is slower and more erratic. Weight/size is the main covariate, and proposed regimens for term neonates are higher than current label doses; dosing must therefore be individualised.
- 证据：
  - PMID 11152028（Treatment with paracetamol in infants.）：「Neonates and infants are capable of forming the reactive intermediate metabolite that causes hepatocellular damage, particularly after multiple doses. They have an immature glucuronide conjugation system, but the rate constant for the sulphation metabolic pathway is larger than in older children, and this is the most important route of metabolism.」
  - PMID 28720398（Perinatal and neonatal use of paracetamol for pain relief.）：「In neonates, weight/size is the most relevant covariate of paracetamol PK. This resulted in proposed dosing regimens containing higher doses than currently prescribed in the label for term neonates.」
- 研究类型：narrative_review;narrative_review
- 物种/人群：neonates and infants;neonates
- 结果方向：not_reported;not_reported
- 不能声称：Do not give a single mg/kg dose for all neonates; the sources emphasise age- and weight-dependent pharmacokinetics and off-label higher proposed regimens.
- 备注：26299912 未提供剂量信息，未作为 gold。
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）

### Q38　Why might pediatric safety studies fail to detect neurodevelopmental effects?

- 中文：Why might pediatric safety studies fail to detect neurodevelopmental effects?
- 草稿答案：Paediatric safety studies have relied on short-term follow-up—median 48 hours in one systematic review—and none monitored neurodevelopment. They also did not account for total drug exposure since birth, so long-term neurodevelopmental effects could not be detected.
- 证据：
  - PMID 35175416（Paracetamol (acetaminophen) use in infants and children was never shown to be safe for neurodevelopment: a systematic review with citation tracking.）：「Conclusion: A total of 52 papers contained actual experiments designed to test safety, and had a median follow-up time of 48 h. None monitored neurodevelopment.」
- 研究类型：systematic_review
- 物种/人群：infants and children
- 结果方向：not_reported
- 不能声称：Do not claim the studies prove paracetamol is safe for neurodevelopment; they did not assess it.
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）

### Q57　Is paracetamol safe during breastfeeding?

- 中文：Is paracetamol safe during breastfeeding?
- 草稿答案：The corpus does not directly address paracetamol safety during breastfeeding. It discusses use in pregnancy and neonates but provides no data on transfer into breast milk or infant exposure.
- 证据：无（标为应拒答）
- 不能声称：Do not state that paracetamol is safe or unsafe during breastfeeding based on these abstracts.
- 备注：语料只覆盖妊娠和新生儿，未覆盖哺乳。
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）


## 机制（5 条）

### Q39　What is the mechanism of paracetamol's analgesic effect?

- 中文：What is the mechanism of paracetamol's analgesic effect?
- 草稿答案：The mechanism is not fully established. Paracetamol is a weak prostaglandin synthesis inhibitor that appears relatively COX-2-selective at low arachidonic acid concentrations, and its analgesic effect is central, involving descending serotonergic pathways; metabolites such as AM404 may also act through cannabinoid receptors and TRPV1. No single mechanism has been definitively shown to account for its analgesia.
- 证据：
  - PMID 15662292（Mechanism of action of paracetamol.）：「There is considerable evidence that the analgesic effect of paracetamol is central and is due to activation of descending serotonergic pathways, but its primary site of action may still be inhibition of PG synthesis.」
  - PMID 21054454（What do we (not) know about how paracetamol (acetaminophen) works?）：「No one mechanism has been definitively shown to account for its analgesic activity.」
  - PMID 40402381（Paracetamol: the potential therapeutic pathways defining its clinical use.）：「The COX enzyme is inhibited by paracetamol either directly or indirectly through the activation of cannabinoid receptors (CB1R and CB2R) and transient receptor potential cation channel subfamily member 1 (TRPV1) by its metabolite N-arachidonoylphenolamine (AM404).」
- 研究类型：narrative_review;narrative_review;narrative_review
- 物种/人群：human;human;human and animal
- 结果方向：not_reported;not_reported;not_reported
- 不能声称：Do not present any single mechanism (COX-3, cannabinoid, serotonergic) as established; the sources disagree and call the mechanism unresolved.
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）

### Q40　Is paracetamol an anti-inflammatory drug?

- 中文：Is paracetamol an anti-inflammatory drug?
- 草稿答案：Paracetamol is generally not considered a clinically significant anti-inflammatory drug: it does not suppress rheumatoid arthritis inflammation, and its COX inhibition is limited to low arachidonic acid concentrations, giving it much less anti-inflammatory effect than ibuprofen or indomethacin. It can, however, reduce swelling after oral surgery and suppress inflammation in some animal models.
- 证据：
  - PMID 15662292（Mechanism of action of paracetamol.）：「Paracetamol also decreases PG concentrations in vivo, but, unlike the selective COX-2 inhibitors, paracetamol does not suppress the inflammation of rheumatoid arthritis.」
  - PMID 26299912（[Paracetamol (acetaminophen) use in neonatology: a (re)appreciation of an old drug].）：「This may partly explain its low anti-inflammatory effect as compared to ibuprofen and indomethacin, which exert their inhibition on COX whatever the AA concentrations are.」
- 研究类型：narrative_review;narrative_review
- 物种/人群：human and animal;human
- 结果方向：mixed;decrease
- 不能声称：Do not call paracetamol a true anti-inflammatory analgesic or equate it with NSAIDs.
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）

### Q41　What roles do cannabinoid, TRPV1 and serotonergic pathways play in paracetamol analgesia?

- 中文：What roles do cannabinoid, TRPV1 and serotonergic pathways play in paracetamol analgesia?
- 草稿答案：According to the review, paracetamol's metabolite AM404 activates cannabinoid CB1/CB2 receptors and TRPV1, which can inhibit COX either directly or indirectly; paracetamol also increases serotonin release, decreases serotonin metabolism, or blocks serotonin reuptake, raising brain serotonin. These pathways are proposed contributors, not a complete explanation.
- 证据：
  - PMID 40402381（Paracetamol: the potential therapeutic pathways defining its clinical use.）：「The COX enzyme is inhibited by paracetamol either directly or indirectly through the activation of cannabinoid receptors (CB1R and CB2R) and transient receptor potential cation channel subfamily member 1 (TRPV1) by its metabolite N-arachidonoylphenolamine (AM404). Furthermore, paracetamol increases serotonin release, decreases serotonin metabolism, or blocks serotonin reuptake to boost serotonin levels in the brain.」
- 研究类型：narrative_review
- 物种/人群：human and animal
- 结果方向：not_reported
- 不能声称：Do not claim these pathways are proven to mediate analgesia in humans; the review presents them as potential pathways.
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）

### Q42　What is the evidence for COX-2 selectivity of paracetamol?

- 中文：What is the evidence for COX-2 selectivity of paracetamol?
- 草稿答案：Paracetamol is a weak inhibitor of COX-1 and COX-2 in broken cell systems, but at therapeutic concentrations it inhibits prostaglandin synthesis in intact cells when arachidonic acid levels are low, conditions under which COX-2 predominates. This may explain its apparent COX-2 selectivity, although the selectivity is context-dependent rather than a pharmacological class effect.
- 证据：
  - PMID 15662292（Mechanism of action of paracetamol.）：「Paracetamol is a weak inhibitor of PG synthesis of COX-1 and COX-2 in broken cell systems, but, by contrast, therapeutic concentrations of paracetamol inhibit PG synthesis in intact cells in vitro when the levels of the substrate arachidonic acid are low (less than about 5 mumol/L).」
- 研究类型：narrative_review
- 物种/人群：human and in vitro
- 结果方向：not_reported
- 不能声称：Do not claim paracetamol is a selective COX-2 inhibitor in the pharmacological class sense; the selectivity is context-dependent (low arachidonic acid, intact cells).
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）

### Q43　What remains unknown about how paracetamol works?

- 中文：What remains unknown about how paracetamol works?
- 草稿答案：It remains unknown which mechanism accounts for paracetamol's analgesic effect. No single proposed mechanism has been definitively demonstrated, and this gap impedes optimal pain treatment and drug discovery.
- 证据：
  - PMID 21054454（What do we (not) know about how paracetamol (acetaminophen) works?）：「No one mechanism has been definitively shown to account for its analgesic activity.」
- 研究类型：narrative_review
- 物种/人群：human
- 结果方向：not_reported
- 不能声称：Do not state that the mechanism is known or that one pathway is established.
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）


## 药代动力学（5 条）

### Q44　What is the oral bioavailability and plasma half-life of paracetamol?

- 中文：What is the oral bioavailability and plasma half-life of paracetamol?
- 草稿答案：The mean systemic availability of oral paracetamol is about 75%, and the plasma half-life is 1.5–2.5 hours. Absorption depends on gastric emptying and is usually rapid and complete.
- 证据：
  - PMID 7002186（Kinetics and metabolism of paracetamol and phenacetin.）：「The mean systemic availability is about 75%. 2 Paracetamol is extensively metabolized and the plasma half-life is 1.5-2.5 hours.」
- 研究类型：narrative_review
- 物种/人群：human
- 结果方向：not_reported
- 不能声称：Do not present these values as fixed across all ages and doses; the source notes that metabolism is age- and dose-dependent.
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）

### Q45　What are the main metabolic pathways of paracetamol?

- 中文：What are the main metabolic pathways of paracetamol?
- 草稿答案：Paracetamol is extensively metabolised: about 55% of a therapeutic dose is excreted as the glucuronide conjugate and about 30% as the sulphate conjugate, while mercapturic acid and cysteine conjugates—reflecting conversion to the toxic intermediate—each account for about 4%. At hepatotoxic doses, sulphate conjugation saturates and the proportion of toxic metabolites increases.
- 证据：
  - PMID 7002186（Kinetics and metabolism of paracetamol and phenacetin.）：「About 55% and 30% of a therapeutic dose is excreted in the urine as glucuronide and sulphate conjugates, respectively, whereas mercapturic acid and cysteine conjugates (representing conversion to a potentially toxic intermediate metabolite) each account for some 4% of the dose.」
- 研究类型：narrative_review
- 物种/人群：human
- 结果方向：not_reported
- 不能声称：Do not claim the percentages are fixed across all doses; metabolism is age- and dose-dependent and sulphate conjugation saturates in overdose.
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）

### Q46　What protein adducts form during therapeutic paracetamol dosing?

- 中文：What protein adducts form during therapeutic paracetamol dosing?
- 草稿答案：Paracetamol protein adducts (measured as APAP-CYS) are detectable in most people taking therapeutic doses: 90% after five doses, with median concentrations plateauing around 0.1 μmol/L by day 7. The highest value was 1.1 μmol/L, and adducts remained detectable in 78% of subjects nine days after the last dose.
- 证据：
  - PMID 26584404（Paracetamol (acetaminophen) protein adduct concentrations during therapeutic dosing.）：「Ninety per cent of subjects had detectable PPA after five doses. Median APAP-CYS concentrations in paracetamol-treated subjects increased to a plateau of 0.1 μmol l(-1) on day 7, where they remained.」
- 研究类型：RCT
- 物种/人群：human adults
- 结果方向：not_reported
- 不能声称：Do not equate detectable adducts with hepatotoxicity; most concentrations were well below the 1.1 μmol/L threshold.
- 备注：RCT 二次分析（placebo vs 4 g/day）。
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）

### Q47　Which drug interactions with paracetamol are clinically important?

- 中文：Which drug interactions with paracetamol are clinically important?
- 草稿答案：Few clinically significant interactions have been documented. Enzyme-inducing drugs may potentiate hepatotoxicity after overdose, and there is controversy about warfarin (observational studies versus healthy-volunteer data); drugs that alter gastric emptying can change paracetamol pharmacokinetics but are unlikely to cause serious adverse effects.
- 证据：
  - PMID 15662293（Drug interactions with paracetamol.）：「Fortunately, few clinically significant drug interactions have been documented.」
- 研究类型：narrative_review
- 物种/人群：human
- 结果方向：not_reported
- 不能声称：Do not claim paracetamol has no interactions; enzyme induction and warfarin remain clinically relevant uncertainties.
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）

### Q56　What is the recommended paracetamol dose in patients with severe renal impairment?

- 中文：What is the recommended paracetamol dose in patients with severe renal impairment?
- 草稿答案：The corpus does not provide a recommended paracetamol dose for severe renal impairment. One pharmacokinetics review notes that renal clearance of paracetamol depends on urine flow and that conjugate clearances can exceed glomerular filtration rate, but it gives no dose adjustment.
- 证据：无（标为应拒答）
- 不能声称：Do not invent a dose or assert that no adjustment is needed.
- 备注：语料无严重肾功能不全的剂量建议；7002186 只讲肾清除机制。
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）


## 疗效（4 条）

### Q48　How effective is single-dose paracetamol for postoperative pain (NNT)?

- 中文：How effective is single-dose paracetamol for postoperative pain (NNT)?
- 草稿答案：In postoperative pain, a single 1000 mg dose of paracetamol had an NNT of 4.6 (3.8–5.4) for at least 50% pain relief versus placebo; 600/650 mg had an NNT of 5.3 (4.1–7.2).
- 证据：
  - PMID 10796810（Single dose paracetamol (acetaminophen), with and without codeine, for postoperative pain.）：「In postoperative pain paracetamol 1000 mg had an NNT of 4.6 (3.8-5.4) for at least 50% pain relief when compared with placebo, and paracetamol 600/650 mg had an NNT of 5.3 (4.1-7.2).」
- 研究类型：systematic_review
- 物种/人群：human adults
- 结果方向：decrease
- 不能声称：Do not present NNT as a cure rate or apply it to chronic pain; it refers to at least 50% pain relief over 4–6 hours in postoperative trials.
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）

### Q49　Does adding codeine to paracetamol improve postoperative analgesia?

- 中文：Does adding codeine to paracetamol improve postoperative analgesia?
- 草稿答案：Yes, modestly: paracetamol 600/650 mg plus codeine 60 mg had an NNT of 3.6, and adding codeine to the same dose of paracetamol gave an NNT of 7.7 (5.1–17) for at least 50% pain relief. This was accompanied by more drowsiness (NNH 11) and dizziness (NNH 27).
- 证据：
  - PMID 10796810（Single dose paracetamol (acetaminophen), with and without codeine, for postoperative pain.）：「Comparing paracetamol plus codeine 60 mg with the same dose of paracetamol alone gave an NNT of 7.7 (5.1-17) for at least 50% pain relief.」
- 研究类型：systematic_review
- 物种/人群：human adults
- 结果方向：increase
- 不能声称：Do not claim a large or universal benefit; the incremental NNT is 7.7 with a wide confidence interval, and adverse effects increase.
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）

### Q51　How does the tramadol/paracetamol combination compare with other analgesics?

- 中文：How does the tramadol/paracetamol combination compare with other analgesics?
- 草稿答案：The fixed tramadol/paracetamol 37.5/325 mg combination provided greater dental pain relief than either agent alone, with faster onset than tramadol and longer duration than either monotherapy. Two tablets gave analgesia similar to hydrocodone/paracetamol 10/650 mg, and the combination was similar to codeine/paracetamol 30/300 mg in chronic back pain.
- 证据：
  - PMID 12749738（Tramadol/paracetamol.）：「Two tramadol/paracetamol 37.5/325 mg tablets provided greater relief of dental pain over an 8-hour period than either agent alone, with a faster onset of action than tramadol alone and a longer duration of action than either agent as monotherapy.」
- 研究类型：narrative_review
- 物种/人群：human adults
- 结果方向：increase
- 不能声称：Do not claim superiority over all other analgesics; comparisons were specific and often similar rather than superior.
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）

### Q52　Does caffeine add benefit to paracetamol, and does it increase hepatotoxicity?

- 中文：Does caffeine add benefit to paracetamol, and does it increase hepatotoxicity?
- 草稿答案：Adding caffeine to paracetamol (1000 mg/130 mg) produced a small but statistically significant increase in the proportion achieving at least 50% pain relief (relative benefit 1.12, 95% CI 1.05–1.19). The review found no compelling evidence that the combination increases hepatotoxicity, and caffeine did not increase oxidative metabolism at therapeutic paracetamol concentrations.
- 证据：
  - PMID 20624245（A risk-benefit assessment of paracetamol (acetaminophen) combined with caffeine.）：「The relative benefit (of achieving at least 50% pain relief) of paracetamol/caffeine vs paracetamol alone was 1.12 (95% Confidence Interval 1.05-1.19) across a number of acute pain states (dysmenorrhoea, headache, post-partum pain, and dental pain).」
- 研究类型：meta-analysis
- 物种/人群：human
- 结果方向：increase
- 不能声称：Do not claim a large clinical benefit or that caffeine is hepatoprotective; the benefit is small and the hepatotoxicity data are reassuring but not definitive.
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）


## 临床使用（5 条）

### Q50　Is intravenous paracetamol effective and well tolerated?

- 中文：Is intravenous paracetamol effective and well tolerated?
- 草稿答案：Intravenous paracetamol 1 g provided significantly better analgesia than placebo after dental, orthopaedic or gynaecological surgery, was similar to bioequivalent propacetamol and reduced opioid rescue use. It was well tolerated, with a tolerability profile similar to placebo and adverse reactions reported at less than 1 in 10,000.
- 证据：
  - PMID 19192939（Intravenous paracetamol (acetaminophen).）：「In double-blind clinical trials, single or multiple doses of intravenous paracetamol 1 g generally provided significantly better analgesic efficacy than placebo treatment (as determined by primary efficacy endpoints) in adult patients who had undergone dental, orthopaedic or gynaecological surgery.」
- 研究类型：narrative_review
- 物种/人群：human adults and children
- 结果方向：decrease
- 不能声称：Do not claim intravenous paracetamol is free of adverse effects; rare reactions (<1/10,000) are reported.
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）

### Q53　What should anesthesiologists know about perioperative paracetamol use?

- 中文：What should anesthesiologists know about perioperative paracetamol use?
- 草稿答案：The corpus cannot answer this question. The only candidate abstract lists the questions an anaesthesia review addresses—mechanism, whether paracetamol is an NSAID, endogenous analgesic systems, safety concerns, liver failure, use in liver disease or with anticoagulants, postoperative efficacy, opioid-sparing, formulation, route and intravenous starting dose—but it does not report the review's answers.
- 证据：无（标为应拒答）
- 不能声称：Do not invent perioperative dosing advice or answers to the listed questions; the abstract only lists the topics.
- 备注：19881460 摘要只有问题清单，没有答案，故标为应拒答。
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）

### Q54　How common is analgesic self-medication among nursing students?

- 中文：How common is analgesic self-medication among nursing students?
- 草稿答案：In a cross-sectional survey of 177 nursing undergraduates in Saudi Arabia, self-medication was reported by 87% (154/177), and acetaminophen was the most commonly used analgesic without a prescription (57%, 101/177). The main reasons were headache (45%), menstrual pain (23%) and fever (14%), with lack of time to consult a doctor cited by 68%.
- 证据：
  - PMID 33098875（Self-medication practice with analgesics (NSAIDs and acetaminophen), and antibiotics among nursing undergraduates in University College Farasan Campus, Jazan University, KSA.）：「Self-medication practices were high among nursing students (n=154 participants, 87%). Acetaminophen was highest used drug for analgesic purposes without prescriptions (n=101 participants, 57%).」
- 研究类型：cross-sectional
- 物种/人群：nursing undergraduates
- 结果方向：not_reported
- 不能声称：Do not generalise the 87% prevalence to all nursing students or all populations; it is one Saudi university sample.
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）

### Q55　What new formulations or perspectives on paracetamol are discussed?

- 中文：What new formulations or perspectives on paracetamol are discussed?
- 草稿答案：The review discusses new formulations designed for rapid absorption and fast onset or prolonged absorption for long-term use, better rectal dosage forms, and wider availability of intravenous paracetamol for postoperative analgesia and intensive care. It also raises possible novel applications such as antioxidant effects against atherosclerosis and cataract formation.
- 证据：
  - PMID 14758791（[New perspectives on paracetamol].）：「Future developments are likely to include new formulations to achieve rapid absorption for a fast onset of action, and prolonged absorption to extend the duration of action for regular long-term administration.」
- 研究类型：narrative_review
- 物种/人群：human
- 结果方向：not_reported
- 不能声称：Do not present the antioxidant or cataract applications as established; the source calls them possible novel applications.
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）

### Q59　What is the cost-effectiveness of intravenous versus oral paracetamol?

- 中文：What is the cost-effectiveness of intravenous versus oral paracetamol?
- 草稿答案：The corpus discusses the clinical use of intravenous paracetamol but provides no cost-effectiveness analysis comparing intravenous and oral routes.
- 证据：无（标为应拒答）
- 不能声称：Do not invent cost figures or claim one route is more cost-effective.
- 备注：语料无成本效果数据。
- 状态：`draft`（annotator: AI-draft）
- 复核：□ 通过　□ 需修改（改什么：________）
