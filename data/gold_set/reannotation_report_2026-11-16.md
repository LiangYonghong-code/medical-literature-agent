# 测评集重新标注与原 AI 答案审计（2026-11-16）

已逐题核对60题与本地50篇记录。原始文献JSON和人工复核表未修改。

## 文件与比较基线

- questions_v0.csv：本轮更新后的18列测评集；题号、问题、类型、难度保持不变。
- questions_v0.before_reannotation_2026-11-16.csv：本轮开始时CSV的逐字节备份。
- 本报告的“原AI草稿”取自user_edited复核表；“本轮开始时答案”取自CSV备份。两者不同，不能把此前已修复的问题重复说成当前仍存在。
- reannotation_audit_2026-11-16.json：每题前后完整记录、改动字段、人工意见及摘要字符位置（Python Unicode索引，左闭右开）。

## 标注口径与结果

- 这是封闭语料RAG评测：只认可本地JSON中的摘要，未用外部指南或全文补足。旧综述说法须按来源归属，不等同当前医疗建议。
- 拒答从9题变为8题：Q53改为可回答；保留Q09、Q18、Q26、Q56、Q57、Q58、Q59、Q60。判断依据为全库，不限candidate_pmids。
- Q11、Q19、Q37、Q53为部分可答：可给证据支持的信息并说明缺失，不应要求编造完整给药方案。
- 方向标签必须对应结局。病例报告、机制过程、无对照安全性评论一般不填increase/no_difference；未明确年龄或物种时不补常识。
- 每篇PMID对应一个证据块，块内不连续原句用 [...] 连接，不同PMID用 || 分隔。原文拼写/空白保留。
- 本轮改写标为AI-reannotation/draft；原先人工通过且核心字段未改的才保留verified。重新标注已完成，draft表示签字来源而非漏做。现有run_eval.py只评verified，不能把全60题描述为人工金标准。
- 现有评测把所有gold PMID同时作为检索目标，冗余文献可能压低召回。Q32/Q33等已删除非直接必需来源；合理等价文献仍应人工认可，不能仅因不在gold列表就把真实引用判为幻觉。

状态：{'draft': 58, 'verified': 2}。记录问题的题数：51（含证据补齐、字段修正和表述优化，不能解读为同等数量的医学事实错误）。

## 主要问题

| 题号 | 问题 |
|---|---|
| Q53 | 只看候选篇导致错误拒答，其他篇可回答围术期疗效要点。 |
| Q33 | 把儿童出生后总暴露记录不足混入产前混杂因素。 |
| Q49 | 疗效增量NNT与对安慰剂的NNH混写，比较对象不明确。 |
| Q12 | all trials高偏倚风险被弱化成most；遗漏一项试验放弃。 |
| Q29 | 将新生儿语境下短期安全表述外推为母体安全。 |
| Q54 | 87%总体自我药疗不等于镇痛药单独自我药疗率。 |
| Q01/Q13/Q28 | 未完整处理时间窗口、治疗量肝毒性、交叉反应率的不同文献表述。 |
| Q27/Q31/Q46 | 人群/方向、范围综述类型、RCT二次分析年龄标注不严谨。 |
| 多题 | 答案在摘要里找得到，但所附证据句只支撑一部分。不是全部属于幻觉。 |

## 人工意见的处理

逐题保留原复核勾选和评论。Q04按意见删除非必要半衰期数字；Q15使用未命名的toxic metabolite；Q22删除p-phenetidine旁支，但说明它确有原文、不是事实错误。Q21/Q23/Q24等“证据不足”主要表现为引用不全，能从原摘要补齐，所以不直接改成拒答。Q01/Q07等曾通过的题也补充证据或限定，修改后的版本不沿用人工签字。

## 逐题记录

### Q01 What is the recommended antidote for paracetamol overdose and how soon should it be given?

- 英文问题：What is the recommended antidote for paracetamol overdose and how soon should it be given?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：表述过强、证据遗漏。
- 审计说明：原答案将“风险患者应治疗”写成“尤其降低其病死率”，超出对应句子；漏掉同一摘要的24–36小时仍观察到作用，易把旧综述时间窗误作统一停治界限。补足观察性证据，逐篇归属时间窗。
- 原人工记录：√ 通过　□ 需修改（改什么：________）

**原 AI 草稿**

N-acetylcysteine is the antidote of choice for paracetamol overdose. It is most effective when started early, but the literature gives different time windows—within 10 hours in one review, not later than 15 hours in another, and up to 24 hours in a third. Observational evidence suggests acetylcysteine reduces morbidity and mortality, especially in patients at risk of liver failure.

**本轮参考答案**

The local reviews identify N-acetylcysteine as the antidote of choice and support starting it as early as possible. Their historical time statements differ: PMID 3552585 describes successful treatment within 10 hours, PMID 7753607 recommends initiation no later than 15 hours but also reports effects at 24–36 hours, and PMID 1503665 describes possible effectiveness up to 24 hours. PMID 29473717 reports mainly observational evidence suggesting reduced morbidity and mortality and recommends treatment for people at risk of toxicity, including those presenting with liver failure; these abstracts do not establish a universal cutoff after which treatment is ineffective.

- 不可声称：Do not merge historical time windows into one cutoff, infer treatment is futile after 24 hours, or treat observational benefit as a proven subgroup effect.
- 当前CSV本轮改变的核心字段：reference_answer、evidence_sentences、gold_species_population、gold_result_direction、must_not_claim

**对应本地摘要证据**

PMID 37683599 · 2024 · Paracetamol (acetaminophen) poisoning: The early years.
类型：narrative_review；人群/物种：human；方向：not_reported。

> N-acetylcysteine soon became the treatment of choice for paracetamol overdose and given early it was very effective when administered either IV or orally.

PMID 29473717 · 2018 · Interventions for paracetamol (acetaminophen) overdose.
类型：systematic_review；人群/物种：human adults；方向：decrease。

> Current management of paracetamol poisoning worldwide involves the administration of intravenous or oral acetylcysteine which is based mainly on observational studies.

> Results from these observational studies indicate that treatment with acetylcysteine seems to result in a decrease in morbidity and mortality, However, further evidence from randomised clinical trials comparing different treatments are needed.

> Acetylcysteine should be given to people at risk of toxicity including people presenting with liver failure.

PMID 7753607 · 1995 · [Paracetamol poisoning].
类型：narrative_review；人群/物种：human；方向：not_reported。

> N-acetylcysteine therapy should be initiated not later than 15 hours after paracetamol intake.

> Moreover, the antitoxic effect has been observed even when N-acetylcysteine therapy is initiated 24-36 hours after presumed paracetamol intake.

PMID 3552585 · 1986 · Paracetamol and phenacetin.
类型：narrative_review；人群/物种：not_reported；方向：not_reported。

> Glutathione precursors (notably intravenous N-acetylcysteine) have proved remarkably successful in treating paracetamol overdose, as long as treatment is initiated within 10 hours.(ABSTRACT TRUNCATED AT 400 WORDS)

PMID 1503665 · 1992 · Recent developments in the management of paracetamol (acetaminophen) poisoning.
类型：narrative_review；人群/物种：human including pregnant women；方向：not_reported。

> Antidotal treatment may be effective up to 10h after overdose with oral methionine or up to 24h with acetylcysteine (not 15h as previously suggested for the latter).

### Q02 What role does activated charcoal play in treating paracetamol overdose?

- 英文问题：What role does activated charcoal play in treating paracetamol overdose?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：证据遗漏。
- 审计说明：答案主体正确；人工要求的4小时句已进入当前CSV，但“very low quality”仍需引入试验质量原文。不同文献2小时/4小时不能合并。
- 原人工记录：□ 通过　√ 需修改（改什么：补充29473717依据：Activated charcoal seemed to have the best risk:benefit ratio among gastric lavage, ipecacuanha, or supportive treatment if given within four hours of ingestion. ）

**原 AI 草稿**

Activated charcoal reduces paracetamol absorption and is used for gastrointestinal decontamination. One Cochrane review found it seemed to have the best risk–benefit ratio among decontamination options when given within four hours, but clinical benefits were unclear and the evidence was of very low quality; another review recommends it only if less than two hours have passed.

**本轮参考答案**

Activated charcoal reduces paracetamol absorption and is used for gastrointestinal decontamination. One Cochrane review found it seemed to have the best risk–benefit ratio among decontamination options when given within four hours, but clinical benefits were unclear and the evidence was of very low quality; another review recommends it only if less than two hours have passed.

- 不可声称：Do not claim activated charcoal improves clinical outcomes; the review found clinical benefits unclear. Do not generalise these results to children; most trials excluded them. Do not merge the 2 h and 4 h windows.
- 当前CSV本轮改变的核心字段：evidence_sentences

**对应本地摘要证据**

PMID 29473717 · 2018 · Interventions for paracetamol (acetaminophen) overdose.
类型：systematic_review；人群/物种：human adults；方向：decrease。

> Interventions that prevent absorption, such as gastric lavage, ipecacuanha, or activated charcoal were compared with placebo or no intervention and with each other in one four-armed randomised clinical trial involving 60 participants with an uncertain randomisation procedure and hence very low quality.

> Activated charcoal seemed to reduce the absorption of paracetamol, but the clinical benefits were unclear.

> Activated charcoal seemed to have the best risk:benefit ratio among gastric lavage, ipecacuanha, or supportive treatment if given within four hours of ingestion.

PMID 7753607 · 1995 · [Paracetamol poisoning].
类型：narrative_review；人群/物种：human；方向：decrease。

> Activated charcoal should be given if less than two hours have passed since paracetamol intake.

### Q03 What is the evidence that acetylcysteine reduces mortality in paracetamol overdose?

- 英文问题：What is the evidence that acetylcysteine reduces mortality in paracetamol overdose?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：证据遗漏。
- 审计说明：原草稿漏引观察性研究句；当前CSV已补，但功效不足的限定仍需原文。OR来自一个小试验，不能称为合并死亡率效果。
- 原人工记录：□ 通过　√ 需修改（改什么：_补充证据：Current management of paracetamol poisoning worldwide involves the administration of intravenous or oral acetylcysteine which is based mainly on observational studies. Results from these observational studies indicate that treatment with acetylcysteine seems to result in a decrease in morbidity and mortality, However, further evidence from randomised clinical trials comparing different treatments are needed._______）

**原 AI 草稿**

One small trial included in the Cochrane review (low-quality evidence) found that acetylcysteine may reduce mortality in people with fulminant hepatic failure (Peto OR 0.29, 95% CI 0.09 to 0.94). Observational studies also suggest a decrease in morbidity and mortality, but randomised evidence is limited and underpowered.

**本轮参考答案**

One small trial included in the Cochrane review (low-quality evidence) found that acetylcysteine may reduce mortality in people with fulminant hepatic failure (Peto OR 0.29, 95% CI 0.09 to 0.94). Observational studies also suggest a decrease in morbidity and mortality, but randomised evidence is limited and underpowered.

- 不可声称：Do not claim a large or definitive mortality benefit from randomised trials; the estimate comes from one small trial with low-quality evidence and a wide confidence interval.
- 当前CSV本轮改变的核心字段：evidence_sentences

**对应本地摘要证据**

PMID 29473717 · 2018 · Interventions for paracetamol (acetaminophen) overdose.
类型：systematic_review；人群/物种：human adults；方向：decrease。

> One small trial (low quality evidence) found that acetylcysteine may reduce mortality in people with fulminant hepatic failure (Peto OR 0.29, 95% CI 0.09 to 0.94).

> Current management of paracetamol poisoning worldwide involves the administration of intravenous or oral acetylcysteine which is based mainly on observational studies.

> Results from these observational studies indicate that treatment with acetylcysteine seems to result in a decrease in morbidity and mortality, However, further evidence from randomised clinical trials comparing different treatments are needed.

> All Trial Sequential Analyses showed lack of sufficient power.

### Q04 How is the risk of hepatotoxicity stratified after a paracetamol overdose?

- 英文问题：How is the risk of hepatotoxicity stratified after a paracetamol overdose?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：表述过强、人工修改未完整落实。
- 审计说明：人工建议删除半衰期>4小时的附加句，当前CSV仍保留；该数字本身有来源，不属于捏造。本轮按人工意图精简，并把can improve改为原文could的谨慎语气。
- 原人工记录：□ 通过　√ 需修改（改什么：答案为：Risk is stratified with the Rumack–Matthew nomogram, which assigns patients to separate zones of risk and is used to guide prognosis and treatment. Combining the nomogram with the paracetamol half-life can improve its predictive value，证据需加上： It is used to guide prognosis and treatment and its predictive value could be increased by combining it with the paracetamol half-life. ）

**原 AI 草稿**

Risk is stratified with the Rumack–Matthew nomogram, which relates plasma paracetamol concentration to time after ingestion and assigns patients to separate risk zones. Combining the nomogram with the paracetamol half-life can improve its predictive value; a prolonged half-life (over 4 hours) is associated with liver damage.

**本轮开始时 CSV 答案（此前已部分修改）**

Risk is stratified with the Rumack–Matthew nomogram, which assigns patients to separate zones of risk and is used to guide prognosis and treatment. Combining the nomogram with the paracetamol half-life can improve its predictive value, and a half-life longer than 4 hours is associated with liver damage.

**本轮参考答案**

The historical review describes the Rumack–Matthew nomogram as stratifying patients into zones of risk to guide prognosis and treatment. It states that combining the nomogram with the paracetamol half-life could improve predictive value; the abstract does not provide the nomogram thresholds or a complete application protocol.

- 不可声称：Do not describe the nomogram's axes, concentration–time coordinates, or specific threshold lines; the abstract only says it stratifies patients into risk zones. Do not claim the nomogram alone determines treatment for every patient.
- 当前CSV本轮改变的核心字段：reference_answer

**对应本地摘要证据**

PMID 37683599 · 2024 · Paracetamol (acetaminophen) poisoning: The early years.
类型：narrative_review；人群/物种：human；方向：not_reported。

> The paracetamol half-life was prolonged with liver damage occurring when it exceeded 4 h and the Rumack-Matthew nomogram was an important advance that allowed stratification of patients into separate zones of risk.

> It is used to guide prognosis and treatment and its predictive value could be increased by combining it with the paracetamol half-life.

### Q05 What are the main clinical features of paracetamol poisoning?

- 英文问题：What are the main clinical features of paracetamol poisoning?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：答案遗漏、证据遗漏、表述过强。
- 审计说明：原草稿遗漏心脏表现；当前CSV已加入，但没引“直接心肌损伤证据弱”。删除偏离临床表现问题的酒精高风险泛化及“移植是唯一办法”的无归属绝对表述。
- 原人工记录：□ 通过　√ 需修改（改什么： 证据补充The toxic effects of paracetamol most often occur in the liver and kidneys. Phosphate and lactate turn-over can also be impaired.，另外答案与证据均需补充31713183 Ddysrhythmias, heart failure, and various other cardiac effects could occur following acetaminophen induced hepatic failure.  ）

**原 AI 草稿**

Paracetamol poisoning mainly affects the liver and kidneys; it can cause temporary liver dysfunction or irreversible liver failure for which transplantation is the only option, and phosphate and lactate turnover may also be impaired. Chronic alcoholics are described as especially at risk.

**本轮开始时 CSV 答案（此前已部分修改）**

Paracetamol poisoning most often affects the liver and kidneys, and phosphate and lactate turnover may also be impaired; it can cause temporary liver dysfunction or irreversible liver failure for which transplantation is the only option. Cardiac effects such as dysrhythmias and heart failure can occur after acetaminophen-induced hepatic failure, but the evidence for direct injury to cardiac tissue is weak. Chronic alcoholics are described as especially at risk.

**本轮参考答案**

The reviews describe liver and kidney toxicity, impaired phosphate and lactate turnover, and liver dysfunction that can progress to irreversible liver failure. Dysrhythmias, heart failure and other cardiac effects have been reported following acetaminophen-induced hepatic failure, but evidence for direct injury to cardiac tissue is weak.

- 不可声称：Do not claim a fixed early clinical syndrome (for example the classic three-stage nausea/vomiting timeline); these abstracts do not describe it. Do not claim that paracetamol directly injures the heart; the review states that evidence for direct cardiac injury is weak and that cardiac effects may follow hepatic failure.
- 当前CSV本轮改变的核心字段：reference_answer、evidence_sentences、gold_study_type、gold_species_population、gold_result_direction

**对应本地摘要证据**

PMID 7753607 · 1995 · [Paracetamol poisoning].
类型：narrative_review；人群/物种：human；方向：not_reported。

> The toxic effects of paracetamol most often occur in the liver and kidneys.

> Phosphate and lactate turn-over can also be impaired.

> Paracetamol poisoning can induce temporary liver disfunction or even irreversible liver failure with liver transplantation as the only therapeutic possibility.

PMID 31713183 · 2019 · Acetaminophen poisoning-induced heart injury: a case-based review.
类型：narrative_review；人群/物种：human；方向：not_reported。

> CONCLUSIONS: Ddysrhythmias, heart failure, and various other cardiac effects could occur following acetaminophen induced hepatic failure.

> However, the evidence for direct injury on cardiac tissue is weak.

### Q06 How did N-acetylcysteine become the antidote of choice for paracetamol poisoning?

- 英文问题：How did N-acetylcysteine become the antidote of choice for paracetamol poisoning?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：未发现实质性问题。
- 审计说明：原答案与完整证据一致，保留；农夫的经历促成发现，不是声称农夫本人发现机制。
- 原人工记录：√  通过　□ 需修改（改什么：________）

**原 AI 草稿**

The problems of a sheep farmer in Australia in the early 1970s led to the discovery of the mechanism of paracetamol hepatotoxicity and to the first effective treatment of overdose with intravenous cysteamine. Cysteamine had unpleasant side effects and was difficult to administer, so N-acetylcysteine soon became the treatment of choice and was very effective when given early, either intravenously or orally.

**本轮参考答案**

The problems of a sheep farmer in Australia in the early 1970s led to the discovery of the mechanism of paracetamol hepatotoxicity and to the first effective treatment of overdose with intravenous cysteamine. Cysteamine had unpleasant side effects and was difficult to administer, so N-acetylcysteine soon became the treatment of choice and was very effective when given early, either intravenously or orally.

- 不可声称：Do not claim the sheep farmer himself discovered the mechanism; his case led to the discovery. Do not claim cysteamine was well tolerated or easy to administer.
- 当前CSV本轮改变的核心字段：evidence_sentences

**对应本地摘要证据**

PMID 37683599 · 2024 · Paracetamol (acetaminophen) poisoning: The early years.
类型：narrative_review；人群/物种：human；方向：not_reported。

> The problems of a sheep farmer in Australia in the early 1970s led to the discovery of the mechanism of paracetamol hepatotoxicity, and the first effective treatment of overdosage with intravenous (IV) cysteamine.

> This had unpleasant side effects and administration was difficult.

> N-acetylcysteine soon became the treatment of choice for paracetamol overdose and given early it was very effective when administered either IV or orally.

### Q07 What cardiac effects have been reported after paracetamol overdose, and how strong is the evidence?

- 英文问题：What cardiac effects have been reported after paracetamol overdose, and how strong is the evidence?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：证据遗漏、字段标注。
- 审计说明：答案主体正确，证据只列心脏事件，未支持核心限定“直接心肌损伤证据弱”和肝衰竭背景。病例汇总无对照风险增幅，方向改not_reported。
- 原人工记录：√  通过　□ 需修改（改什么：________）

**原 AI 草稿**

Reported cardiac effects include myocardial infarction, heart dysfunction and failure, cardiac arrhythmias, pericarditis, heart cell necrosis and sudden cardiac death. However, the review concludes that the evidence for direct injury to cardiac tissue is weak, and many effects may occur after acetaminophen-induced hepatic failure.

**本轮参考答案**

Reported cardiac effects include myocardial infarction, heart dysfunction and failure, cardiac arrhythmias, pericarditis, heart cell necrosis and sudden cardiac death. However, the review concludes that the evidence for direct injury to cardiac tissue is weak, and many effects may occur after acetaminophen-induced hepatic failure.

- 不可声称：Do not claim a causal cardiotoxic mechanism or a quantified risk; the review states that evidence for direct cardiac injury is weak.
- 当前CSV本轮改变的核心字段：evidence_sentences、gold_result_direction

**对应本地摘要证据**

PMID 31713183 · 2019 · Acetaminophen poisoning-induced heart injury: a case-based review.
类型：narrative_review；人群/物种：human；方向：not_reported。

> Myocardial infarction, heart dysfunction and failure, cardiac arrhythmias, pericarditis, heart cell necrosis, and sudden cardiac death were reported in acetaminophen overdose.

> CONCLUSIONS: Ddysrhythmias, heart failure, and various other cardiac effects could occur following acetaminophen induced hepatic failure.

> However, the evidence for direct injury on cardiac tissue is weak.

### Q08 How do methionine and acetylcysteine differ in their treatment time windows for overdose?

- 英文问题：How do methionine and acetylcysteine differ in their treatment time windows for overdose?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：表述过强。
- 审计说明：时间数字准确，但“15小时不被支持”比原文括注更强；改成来源提出24小时而非先前15小时，不当作现代统一指南。
- 原人工记录：√ 通过　□ 需修改（改什么：________）

**原 AI 草稿**

Oral methionine may be effective up to 10 hours after overdose, whereas acetylcysteine may be effective up to 24 hours; the same source notes that the earlier 15-hour figure for acetylcysteine was not supported.

**本轮参考答案**

PMID 1503665 states that oral methionine may be effective up to 10 hours after overdose and acetylcysteine up to 24 hours, rather than the 15 hours previously suggested for acetylcysteine. These are the historical review’s statements, not a universal rule that later treatment cannot help.

- 不可声称：Do not state that methionine and acetylcysteine share the same treatment window, or that 15 h is the accepted acetylcysteine cutoff.
- 当前CSV本轮改变的核心字段：reference_answer、gold_species_population

**对应本地摘要证据**

PMID 1503665 · 1992 · Recent developments in the management of paracetamol (acetaminophen) poisoning.
类型：narrative_review；人群/物种：human including pregnant women；方向：not_reported。

> Antidotal treatment may be effective up to 10h after overdose with oral methionine or up to 24h with acetylcysteine (not 15h as previously suggested for the latter).

### Q09 What prevention strategies for paracetamol poisoning are discussed in the literature?

- 英文问题：What prevention strategies for paracetamol poisoning are discussed in the literature?
- 判定：拒答；状态：verified；问题类别：未发现实质性问题。
- 审计说明：保留拒答。12706999只称讨论预防；7753607提simple measures但未说明具体措施。其他篇的非医疗使用宣传/自我药疗教育未直接给出中毒预防策略的效果。
- 原人工记录：√ 通过　□ 需修改（改什么：________）

**原 AI 草稿**

The corpus does not report which specific prevention strategies are discussed. The only candidate abstract states that issues concerning the prevention of paracetamol poisoning are discussed, but it does not name or evaluate any strategy.

**本轮参考答案**

The corpus does not report which specific prevention strategies are discussed. The only candidate abstract states that issues concerning the prevention of paracetamol poisoning are discussed, but it does not name or evaluate any strategy.

- 不可声称：Do not invent prevention measures such as pack-size limits, blister packs, or restrictions on sale; the abstract does not mention them.
- 当前CSV本轮改变的核心字段：无

**拒答边界**

保留拒答。12706999只称讨论预防；7753607提simple measures但未说明具体措施。其他篇的非医疗使用宣传/自我药疗教育未直接给出中毒预防策略的效果。

相关但不足以作直接答案的 PMID 12706999：

> The main advances made over the past five years in the management of early paracetamol poisoning, identification of risk factors for paracetamol poisoning, understanding of the mechanisms and management of late paracetamol poisoning and issues concerning the prevention of paracetamol poisoning are discussed.

相关但不足以作直接答案的 PMID 7753607：

> It is suggested that the incidence of serious cases of paracetamol poisoning could be reduced by simple measures.

### Q10 Why is paracetamol overdose common despite its safety at therapeutic doses?

- 英文问题：Why is paracetamol overdose common despite its safety at therapeutic doses?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：证据遗漏、字段标注。
- 审计说明：可及性解释有依据；补引治疗剂量safe/effective句。元数据仅Journal Article、短摘要无方法，不能确定narrative_review，改not_reported。
- 原人工记录：√ 通过　□ 需修改（改什么：________）

**原 AI 草稿**

Paracetamol is safe and effective at therapeutic doses, but it is cheap and easy to buy over the counter, which makes it a common choice for intentional overdose.

**本轮参考答案**

Paracetamol is safe and effective at therapeutic doses, but it is cheap and easy to buy over the counter, which makes it a common choice for intentional overdose.

- 不可声称：Do not attribute overdose frequency to a specific pharmacological property beyond availability and intentional use; the abstract supports only availability and intentional choice.
- 当前CSV本轮改变的核心字段：evidence_sentences、gold_study_type、gold_species_population

**对应本地摘要证据**

PMID 25690237 · 2015 · Paracetamol overdose.
类型：not_reported；人群/物种：not_reported；方向：not_reported。

> Paracetamol is safe and effective at the therapeutic dose.

> Paracetamol is cheap and easy to buy over the counter, which makes it a common choice in intentional overdose.

### Q11 Which special populations require different management after paracetamol overdose?

- 英文问题：Which special populations require different management after paracetamol overdose?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：无依据推断、答案遗漏。
- 审计说明：原草稿把“综述覆盖特殊人群”当成“这些人均需不同管理”，当前CSV已纠正。全库另有1503665提供孕期过量应尽早解毒的依据；本轮补充部分可答范围，不虚构儿童/肥胖方案。
- 原人工记录：□ 通过　√需修改（改什么：摘要只说了研究了这些特殊用药群体，并没说这些特殊用药群体都需要调整用量）

**原 AI 草稿**

The overview identifies children, pregnant women and patients with obesity as specific populations requiring different management. The Cochrane review notes that most trials excluded children, so its evidence applies only to adults.

**本轮开始时 CSV 答案（此前已部分修改）**

The overview names children, pregnant women and patients with obesity as specific populations whose treatment it covers, but it does not state that their management or dosing should differ. The Cochrane review notes that most trials excluded children, so its evidence applies only to adults.

**本轮参考答案**

PMID 41182883 lists children, pregnant women and patients with obesity as populations covered, but its abstract does not specify different regimens. PMID 1503665 reports that delays in acetylcysteine after poisoning in pregnancy increase the risk of spontaneous abortion and fetal death and therefore emphasizes early treatment when indicated. The Cochrane review says most trials did not include children; the corpus does not establish specific dosing changes for all three groups.

- 不可声称：Do not claim these populations require different management or specific dose adjustments; the overview only says their treatment is covered.
- 当前CSV本轮改变的核心字段：reference_answer、gold_pmids、evidence_sentences、gold_study_type、gold_species_population、gold_result_direction

**对应本地摘要证据**

PMID 41182883 · 2026 · Treatment of Acute Paracetamol Overdose: A Comprehensive Overview.
类型：narrative_review；人群/物种：children, pregnant women and patients with obesity；方向：not_reported。

> RESULTS: Paracetamol's pharmacokinetics and toxicokinetics are examined, along with its toxicity (doses and early concentrations); massive overdose or high-risk ingestion; treatment of specific populations such as children, pregnant women, and patients with obesity; prognostic markers of paracetamol toxicity; gastrointestinal decontamination; renal replacement therapy; antidotal therapy with acetylcysteine dosing regimens; adverse reactions; and acetylcysteine alternatives or adjunctive therapies.

PMID 29473717 · 2018 · Interventions for paracetamol (acetaminophen) overdose.
类型：systematic_review；人群/物种：human adults；方向：not_reported。

> Children were not included in the majority of trials.

> Hence, the evidence pertains only to adults.

PMID 1503665 · 1992 · Recent developments in the management of paracetamol (acetaminophen) poisoning.
类型：narrative_review；人群/物种：human including pregnant women；方向：not_reported。

> Delays in administering acetylcysteine after paracetamol poisoning in pregnancy have been shown to increase the risk of spontaneous abortion and fetal death.

> Thus, acetylcysteine should be started as early as possible where treatment is indicated.

### Q12 What are the limitations of the evidence for interventions in paracetamol overdose?

- 英文问题：What are the limitations of the evidence for interventions in paracetamol overdose?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：事实不准确、证据遗漏。
- 审计说明：原答案把all trials高偏倚风险写成most；11项中1项因招募不足放弃，需保留。原证据漏700人、偏倚风险和观察性用药依据。
- 原人工记录：□ 通过　√ 需修改（改什么：补充证据 .Of the 11 trials, only two had two common outcomes, and hence, we could only meta-analyse two comparisons. Each of the remaining comparisons included outcome data from one trial only and hence their results are presented as described in the trials. All trial analyses lack power to access efficacy. || All Trial Sequential Analyses showed lack of sufficient power. Children were not included in the majority of trials.________）

**原 AI 草稿**

The Cochrane review found only 11 small randomised trials (700 participants), most at high risk of bias and underpowered. Evidence quality was low or very low for all comparisons, only two comparisons could be meta-analysed, and children were largely excluded; current acetylcysteine use is based mainly on observational studies.

**本轮参考答案**

The Cochrane review identified 11 trials involving 700 participants, including one acetylcysteine trial abandoned because of low recruitment; all trials were at high risk of bias and the analyses lacked power. Evidence was low or very low quality, only two comparisons could be meta-analysed, and children were absent from most trials. Current acetylcysteine management was described as based mainly on observational studies.

- 不可声称：Do not claim the review found no evidence of benefit; it found low-quality evidence and insufficient power, not absence of effect.
- 当前CSV本轮改变的核心字段：reference_answer、evidence_sentences

**对应本地摘要证据**

PMID 29473717 · 2018 · Interventions for paracetamol (acetaminophen) overdose.
类型：systematic_review；人群/物种：human adults；方向：not_reported。

> MAIN RESULTS: We identified 11 randomised clinical trials (of which one acetylcysteine trial was abandoned due to low numbers recruited), assessing several different interventions in 700 participants.

> There were no randomised clinical trials of agents that inhibit cytochrome P-450 to decrease the activation of the toxic metabolite N-acetyl-p-benzoquinone imine.Of the 11 trials, only two had two common outcomes, and hence, we could only meta-analyse two comparisons.

> All trial analyses lack power to access efficacy.

> Furthermore, all the trials were at high risk of bias.

> Accordingly, the quality of evidence was low or very low for all comparisons.

> Children were not included in the majority of trials.

> Current management of paracetamol poisoning worldwide involves the administration of intravenous or oral acetylcysteine which is based mainly on observational studies.

### Q13 Is paracetamol hepatotoxic at therapeutic doses?

- 英文问题：Is paracetamol hepatotoxic at therapeutic doses?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：综合不完整、字段标注。
- 审计说明：原三篇的主旨有依据，但未呈现全库3552585关于长期高治疗范围剂量罕见肝毒性报告，不能归纳为治疗量绝无风险。no_difference不是这些叙述性安全评论的比较结果，改not_reported。
- 原人工记录：□ 通过　√ 需修改（改什么：补充下列证据： 15733027：Hepatotoxicity has also been reported after therapeutic doses, but critical analysis indicates that most patients with alleged toxicity from therapeutic doses have taken overdoses. Importantly, prospective studies indicate that therapeutic doses of paracetamol are an unlikely cause of hepatotoxicity in patients who ingest moderate to large amounts of alcohol. __11319578：_It is clear that, in many of these cases, grossly excessive doses of paracetamol have been taken._____）

**原 AI 草稿**

Hepatotoxicity has been reported after therapeutic doses, but critical analyses conclude that most alleged cases involved unrecognised overdose. At true therapeutic doses, acute hepatotoxicity is described as extremely unlikely, including in people who drink moderate to large amounts of alcohol.

**本轮参考答案**

The local reviews generally describe hepatotoxicity at true therapeutic doses as unlikely and note that many alleged cases involved overdose; PMID 15733027 also reports reassuring prospective observations in people drinking moderate to large amounts of alcohol. However, PMID 3552585 reports very rare hepatotoxicity during long-term treatment at the upper end of the therapeutic range. These summaries do not establish zero risk or a precise incidence.

- 不可声称：Do not claim zero risk, a quantified incidence, or a controlled no-difference result; distinguish true therapeutic dosing from overdose and attribute conflicting review statements.
- 当前CSV本轮改变的核心字段：reference_answer、gold_pmids、evidence_sentences、gold_species_population、gold_result_direction、must_not_claim

**对应本地摘要证据**

PMID 15733027 · 2005 · Tolerability of paracetamol.
类型：narrative_review；人群/物种：human；方向：not_reported。

> Hepatotoxicity has also been reported after therapeutic doses, but critical analysis indicates that most patients with alleged toxicity from therapeutic doses have taken overdoses.

> Importantly, prospective studies indicate that therapeutic doses of paracetamol are an unlikely cause of hepatotoxicity in patients who ingest moderate to large amounts of alcohol.

PMID 11319578 · 2000 · Therapeutic misadventure with paracetamol: fact or fiction?
类型：narrative_review；人群/物种：human adults and children；方向：not_reported。

> From a physiological standpoint, acute paracetamol hepatotoxicity at therapeutic doses is extremely unlikely despite reports of so-called therapeutic misadventure.

> It is clear that, in many of these cases, grossly excessive doses of paracetamol have been taken.

PMID 3552585 · 1986 · Paracetamol and phenacetin.
类型：narrative_review；人群/物种：not_reported；方向：not_reported。

> The most frequently reported adverse effect associated with paracetamol is hepatotoxicity, which occurs after acute overdosage (usually doses greater than 10 to 15g are needed) and, very rarely, during long term treatment with doses at the higher levels of the therapeutic range.

### Q14 What is the mechanism by which paracetamol overdose causes liver injury?

- 英文问题：What is the mechanism by which paracetamol overdose causes liver injury?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：字段标注。
- 审计说明：机制答案与两篇合并证据基本一致。3552585不命名NAPQI，但25429980明确命名，所以本题可用该名称；机制过程不标比较方向increase。
- 原人工记录：√ 通过　□ 需修改（改什么：________）

**原 AI 草稿**

In overdose, paracetamol is converted to the highly reactive metabolite N-acetyl-p-benzoquinone imine (NAPQI). Glutathione normally detoxifies it; when glutathione stores are exhausted, NAPQI accumulates and covalently binds to vital cell components, causing liver necrosis and acute liver failure.

**本轮参考答案**

In overdose, paracetamol is converted to the highly reactive metabolite N-acetyl-p-benzoquinone imine (NAPQI). Glutathione normally detoxifies it; when glutathione stores are exhausted, NAPQI accumulates and covalently binds to vital cell components, causing liver necrosis and acute liver failure.

- 不可声称：Do not claim a single toxic dose threshold applies to everyone; the abstracts do not define one.
- 当前CSV本轮改变的核心字段：evidence_sentences、gold_species_population、gold_result_direction

**对应本地摘要证据**

PMID 3552585 · 1986 · Paracetamol and phenacetin.
类型：narrative_review；人群/物种：not_reported；方向：not_reported。

> Paracetamol damages the liver through the formation of a highly reactive metabolite which is normally inactivated by conjugation with glutathione.

> Overdoses of paracetamol exhaust glutathione stores, thus allowing the accumulation of this toxic metabolite which covalently binds with vital cell elements and can result in liver necrosis.

PMID 25429980 · 2015 · Acetaminophen/paracetamol: A history of errors, failures and false decisions.
类型：narrative_review；人群/物种：human；方向：not_reported。

> The history of the discovery of paracetamol starts with an error (active against worms), continues with a false assumption (paracetamol is safer than phenacetin), describes the first side-effect 'epidemy' (phenacetin nephropathy, drug-induced interstitial nephritis) and ends with the discovery of second-generation problems due to the unavoidable production of a highly toxic metabolite of paracetamol N-acetyl-p-benzoquinone imine (NAPQI) that may cause not only ALF and kidney damage but also impaired development of the fetus and the newborn child.

### Q15 What role does glutathione depletion play in paracetamol hepatotoxicity?

- 英文问题：What role does glutathione depletion play in paracetamol hepatotoxicity?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：证据遗漏、字段标注。
- 审计说明：按人工意见保留toxic metabolite、不强加NAPQI、不扩展酒精段；当前CSV已改答案，仍缺谷胱甘肽结合解毒句。机制不是比较结局。
- 原人工记录：□ 通过　√ 需修改（改什么：_NAPQI并没有提及，只说了代谢产物_toxic metabolite_。不需要提及 Chronic alcoholics may have reduced hepatic glutathione because of fasting and malnutrition, a possible basis for increased susceptibility._____）

**原 AI 草稿**

Glutathione conjugates and detoxifies the reactive metabolite NAPQI. In overdose, glutathione stores are exhausted, allowing NAPQI to accumulate and bind to cell components, which can cause liver necrosis. Chronic alcoholics may have reduced hepatic glutathione because of fasting and malnutrition, a possible basis for increased susceptibility.

**本轮开始时 CSV 答案（此前已部分修改）**

Glutathione conjugates and detoxifies the reactive toxic metabolite. In overdose, glutathione stores are exhausted, allowing this metabolite to accumulate and bind to vital cell elements, which can cause liver necrosis.

**本轮参考答案**

Glutathione conjugates and detoxifies the reactive toxic metabolite. In overdose, glutathione stores are exhausted, allowing this metabolite to accumulate and bind to vital cell elements, which can cause liver necrosis.

- 不可声称：Do not name NAPQI or claim glutathione depletion is the sole mechanism; the abstract only says a toxic metabolite is inactivated by conjugation with glutathione.
- 当前CSV本轮改变的核心字段：evidence_sentences、gold_species_population、gold_result_direction

**对应本地摘要证据**

PMID 3552585 · 1986 · Paracetamol and phenacetin.
类型：narrative_review；人群/物种：not_reported；方向：not_reported。

> Paracetamol damages the liver through the formation of a highly reactive metabolite which is normally inactivated by conjugation with glutathione.

> Overdoses of paracetamol exhaust glutathione stores, thus allowing the accumulation of this toxic metabolite which covalently binds with vital cell elements and can result in liver necrosis.

### Q16 Does chronic alcohol use increase the risk of hepatotoxicity at therapeutic paracetamol doses?

- 英文问题：Does chronic alcohol use increase the risk of hepatotoxicity at therapeutic paracetamol doses?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：证据遗漏。
- 审计说明：原结论谨慎，但需要补引轶事性证据/实际过量及人体未见增加氧化代谢；急性乙醇作用有时间条件，不得变成饮酒保护建议。各机制观察不是一致临床风险增加。
- 原人工记录：□ 通过　√ 需修改（改什么：增加证据：However, in man, chronic alcohol ingestion causes only modest (about twofold) and short-lived induction of CYP2E1, and there is no corresponding increase (as claimed) in the toxic metabolic activation of paracetamol. Acute ethanol inhibits the microsomal oxidation of paracetamol both in animals and man. This protects against liver damage in animals and there is evidence that it also does so in man. Although the possibility remains that chronic consumption of alcohol does increase the risk of paracetamol hepatotoxicity in man (perhaps by impairing glutathione synthesis), there is insufficient evidence to support the alleged major toxic interaction. ________）

**原 AI 草稿**

The claim is not well established. Clinical evidence is anecdotal and many reported cases involved substantial overdoses; chronic alcohol produces only modest, short-lived CYP2E1 induction and no demonstrated increase in toxic metabolite formation at recommended doses. A possible predisposition may arise from reduced glutathione due to fasting and malnutrition, but the evidence is insufficient.

**本轮开始时 CSV 答案（此前已部分修改）**

The claim is not well established. Clinical evidence is anecdotal and many reported cases involved substantial overdoses; chronic alcohol produces only modest, short-lived CYP2E1 induction and no demonstrated increase in toxic metabolite formation at recommended doses. Acute ethanol, by contrast, inhibits paracetamol oxidation and protects against liver damage in animals, with evidence suggesting a similar effect in humans. A possible predisposition may arise from reduced glutathione due to fasting and malnutrition, but the evidence is insufficient.

**本轮参考答案**

The claim is not well established. Clinical evidence is anecdotal and many reported cases involved substantial overdoses; chronic alcohol produces only modest, short-lived CYP2E1 induction and no demonstrated increase in toxic metabolite formation at recommended doses. Acute ethanol, by contrast, inhibits paracetamol oxidation and protects against liver damage in animals, with evidence suggesting a similar effect in humans. A possible predisposition may arise from reduced glutathione due to fasting and malnutrition, but the evidence is insufficient.

- 不可声称：Do not state that chronic alcoholics are proven to be at increased risk at therapeutic doses, or that alcohol uniformly increases toxicity; acute and chronic alcohol have opposite effects.
- 当前CSV本轮改变的核心字段：evidence_sentences、gold_species_population、gold_result_direction

**对应本地摘要证据**

PMID 10759684 · 2000 · Paracetamol, alcohol and the liver.
类型：narrative_review；人群/物种：human and animals (species not specified)；方向：mixed。

> However, the clinical evidence in support of these claims is anecdotal and the same liver damage after overdosage occurs in patients who are not chronic alcoholics.

> Many alcoholic patients reported to have liver damage after taking paracetamol with 'therapeutic intent' had clearly taken substantial overdoses.

> However, in man, chronic alcohol ingestion causes only modest (about twofold) and short-lived induction of CYP2E1, and there is no corresponding increase (as claimed) in the toxic metabolic activation of paracetamol.

> Acute ethanol inhibits the microsomal oxidation of paracetamol both in animals and man.

> This protects against liver damage in animals and there is evidence that it also does so in man.

> The protective effect disappears when ethanol is eliminated and the relative timing of ethanol and paracetamol intake is critical.

> Although the possibility remains that chronic consumption of alcohol does increase the risk of paracetamol hepatotoxicity in man (perhaps by impairing glutathione synthesis), there is insufficient evidence to support the alleged major toxic interaction.

PMID 12006215 · 2002 · Alcohol exposure and paracetamol-induced hepatotoxicity.
类型：narrative_review；人群/物种：human and rodents；方向：not_reported。

> Studies performed in both experimental animals and humans indicate that chronic alcohol use leads to a short-term, two- to threefold increase in hepatic content of cytochrome P4502E1, the major isoform responsible for the generation of the toxic metabolite from paracetamol, although increased oxidative metabolism of paracetamol at recommended doses has not been demonstrated clinically.

> A reduced hepatic content of glutathione, required to detoxify the reactive metabolite, has been documented in chronic alcoholics, due probably to associated fasting and malnutrition, providing a metabolic basis for any possible predisposition of this group to hepatotoxicity at relatively low paracetamol doses.

### Q17 How common is therapeutic misadventure with paracetamol?

- 英文问题：How common is therapeutic misadventure with paracetamol?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：证据遗漏。
- 审计说明：主结论正确，原证据未覆盖“规范使用不良事件很少”；补齐，不把extremely uncommon当发生率估计。
- 原人工记录：√ 通过　□ 需修改（改什么：________）

**原 AI 草稿**

Therapeutic misadventure is described as extremely uncommon. Critical analysis suggests that most alleged cases actually involved overdoses, and the incidence of adverse events with proper use is very low relative to the enormous volume of paracetamol use.

**本轮参考答案**

Therapeutic misadventure is described as extremely uncommon. Critical analysis suggests that most alleged cases actually involved overdoses, and the incidence of adverse events with proper use is very low relative to the enormous volume of paracetamol use.

- 不可声称：Do not provide a numerical incidence; the sources describe it qualitatively as extremely uncommon.
- 当前CSV本轮改变的核心字段：evidence_sentences、gold_species_population

**对应本地摘要证据**

PMID 11319578 · 2000 · Therapeutic misadventure with paracetamol: fact or fiction?
类型：narrative_review；人群/物种：human adults and children；方向：not_reported。

> In summary, although hepatic toxicity is recognized in patients taking a major paracetamol overdose, the incidence of adverse events with its proper use is very low, particularly when considering with the enormous volume of drug use.

> Therapeutic misadventure is extremely uncommon and the facts are often misrepresented.

PMID 15733027 · 2005 · Tolerability of paracetamol.
类型：narrative_review；人群/物种：human；方向：not_reported。

> Hepatotoxicity has also been reported after therapeutic doses, but critical analysis indicates that most patients with alleged toxicity from therapeutic doses have taken overdoses.

### Q18 What are the limitations of case-control studies linking paracetamol to liver injury?

- 英文问题：What are the limitations of case-control studies linking paracetamol to liver injury?
- 判定：拒答；状态：verified；问题类别：未发现实质性问题。
- 审计说明：保留拒答：候选15733027/14758789谈renal/GI/asthma的病例对照偏倚，不是liver injury。不可把器官对象替换。
- 原人工记录：√ 通过　□ 需修改（改什么：________）

**原 AI 草稿**

The corpus does not address case-control studies of liver injury specifically. The available abstract discusses how associations between paracetamol and chronic renal disease, gastrointestinal toxicity and asthma may be biased in case-control studies, particularly because the perceived safety of paracetamol leads to its use in these conditions.

**本轮参考答案**

The corpus does not address case-control studies of liver injury specifically. The available abstract discusses how associations between paracetamol and chronic renal disease, gastrointestinal toxicity and asthma may be biased in case-control studies, particularly because the perceived safety of paracetamol leads to its use in these conditions.

- 不可声称：Do not claim the abstract reviews case-control evidence for liver injury; it discusses renal, gastrointestinal and asthma outcomes.
- 当前CSV本轮改变的核心字段：无

**拒答边界**

保留拒答：候选15733027/14758789谈renal/GI/asthma的病例对照偏倚，不是liver injury。不可把器官对象替换。

相关但不足以作直接答案的 PMID 15733027：

> However, associations between the use of paracetamol and gastrointestinal toxicity, as well as with chronic renal disease and asthma, are very likely to reflect biases in some case control studies. [...] In particular, such biases may be caused by the perceived high tolerability of paracetamol in these diseases.

### Q19 How does liver impairment affect paracetamol pharmacokinetics and dosing?

- 英文问题：How does liver impairment affect paracetamol pharmacokinetics and dosing?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：表述需收窄。
- 审计说明：当前CSV已补人工要求的主要证据。摘要说讨论不同病因的PK变化，不给参数/剂量，不能声称已量化不同病因差异；明确只能部分回答。
- 原人工记录：□ 通过　√ 需修改（改什么： 增加证据From these reports it has been assumed that paracetamol use should be restricted or the dosage reduced in patients with chronic liver disease. We review the factors that have been purported to increase risk of hepatocellular injury from paracetamol and the pharmacokinetic alterations in different pathologies of chronic liver disease which may affect this risk. We postulate that inadvertent under-dosing may result in concentrations too low to enable efficacy. Specific research to improve the evidence base for prescribing paracetamol in patients with different aetiologies of chronic liver disease is needed.________）

**原 AI 草稿**

The review notes that paracetamol dosing in chronic liver disease remains controversial and that pharmacokinetic alterations differ by pathology. It warns that inadvertent under-dosing may produce concentrations too low for efficacy and calls for pathology-specific research.

**本轮开始时 CSV 答案（此前已部分修改）**

The review notes that paracetamol dosing in chronic liver disease remains controversial and that pharmacokinetic alterations differ by pathology. Because reports of liver injury have led to an assumption that paracetamol should be restricted or the dose reduced, it warns that inadvertent under-dosing may produce concentrations too low for efficacy, and calls for pathology-specific research.

**本轮参考答案**

The review discusses pharmacokinetic alterations in different chronic liver diseases but its abstract gives no numerical PK changes or dosing regimen. It describes dosing as controversial, notes that reports of injury have prompted assumptions about restricting or reducing doses, and warns that inadvertent under-dosing may be ineffective. It calls for research specific to the causes of chronic liver disease.

- 不可声称：Do not give a specific dose reduction or a clearance value; the abstract does not provide one.
- 当前CSV本轮改变的核心字段：reference_answer、evidence_sentences、gold_species_population

**对应本地摘要证据**

PMID 26460177 · 2016 · Can paracetamol (acetaminophen) be administered to patients with liver impairment?
类型：narrative_review；人群/物种：patients with chronic liver disease；方向：not_reported。

> Although 60 years have passed since it became widely available on the therapeutic market, paracetamol dosage in patients with liver disease remains a controversial subject.

> From these reports it has been assumed that paracetamol use should be restricted or the dosage reduced in patients with chronic liver disease.

> We review the factors that have been purported to increase risk of hepatocellular injury from paracetamol and the pharmacokinetic alterations in different pathologies of chronic liver disease which may affect this risk.

> We postulate that inadvertent under-dosing may result in concentrations too low to enable efficacy.

> Specific research to improve the evidence base for prescribing paracetamol in patients with different aetiologies of chronic liver disease is needed.

### Q20 Can a herbal compound worsen paracetamol hepatotoxicity, and what is the evidence level?

- 英文问题：Can a herbal compound worsen paracetamol hepatotoxicity, and what is the evidence level?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：关键条件遗漏。
- 审计说明：实验数值有据，当前CSV已补人工要求。补全0.1 mg/ml、40 mM和体外限制，避免让人误以为临床剂量或已验证人体相互作用。
- 原人工记录：□ 通过　√ 需修改（改什么： 增加证据The following study utilising a liver carcinoma cell line (HepG2) showed that Psoralea corylifolia was significantly toxic from 0.3 mg/ml to 5 mg/ml (p < 0.05), whereas paracetamol was not toxic below 50 mM (p = 0.0026). Interactions between previously non-toxic levels of 0.1 mg/ml of Psoralea corylifolia and increasing concentrations of paracetamol (0-50 mM), however, were observed, with a significant increase in toxicity compared to paracetamol alone (30% cell death vs. 72% cell death with Psoralea corylifolia). A significant synergistic interaction was observed at 40 mM paracetamol with 0.1 mg/ml of Psoralea (p = 0.038). ________）

**原 AI 草稿**

In an in vitro HepG2 study, a psoralen-containing herbal extract (Psoralea corylifolia) at a previously non-toxic concentration increased paracetamol-induced cell death (72% versus 30% with paracetamol alone), with a significant synergistic interaction at 40 mM paracetamol. This is in vitro evidence only and does not establish clinical risk.

**本轮参考答案**

In HepG2 cell cultures, adding previously non-toxic Psoralea corylifolia at 0.1 mg/ml increased cell death compared with paracetamol alone (72% versus 30%). A significant synergistic interaction was observed at 40 mM paracetamol with 0.1 mg/ml Psoralea (p = 0.038). This is in vitro evidence and does not establish the clinical risk of the combination.

- 不可声称：Do not claim clinical hepatotoxicity or a human dose interaction; the evidence is from HepG2 cells in vitro.
- 当前CSV本轮改变的核心字段：reference_answer、evidence_sentences

**对应本地摘要证据**

PMID 32634765 · 2020 · Paracetamol (acetaminophen) hepatotoxicity increases in the presence of an added herbal compound.
类型：in_vitro；人群/物种：HepG2 cells；方向：increase。

> The following study utilising a liver carcinoma cell line (HepG2) showed that Psoralea corylifolia was significantly toxic from 0.3 mg/ml to 5 mg/ml (p < 0.05), whereas paracetamol was not toxic below 50 mM (p = 0.0026).

> Interactions between previously non-toxic levels of 0.1 mg/ml of Psoralea corylifolia and increasing concentrations of paracetamol (0-50 mM), however, were observed, with a significant increase in toxicity compared to paracetamol alone (30% cell death vs.

> A significant synergistic interaction was observed at 40 mM paracetamol with 0.1 mg/ml of Psoralea (p = 0.038).

### Q21 Is paracetamol well tolerated overall, and what does the evidence show about serious adverse events?

- 英文问题：Is paracetamol well tolerated overall, and what does the evidence show about serious adverse events?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：证据遗漏、答案遗漏。
- 审计说明：原答案总体耐受性有据，但证据句未覆盖GI和病例对照偏倚，也未正面交代严重过量肝毒性。补齐证据及问题的严重事件部分。
- 原人工记录：□ 通过　√ 需修改（改什么：_证据不足_______）

**原 AI 草稿**

Paracetamol is very well tolerated at therapeutic doses. Controlled trials found good gastrointestinal tolerability, and hypersensitivity reactions are rare, although urticaria occurs occasionally; reported associations with renal, gastrointestinal and asthmatic disease may reflect bias in case-control studies.

**本轮参考答案**

The tolerability review describes therapeutic doses as generally well tolerated, including gastrointestinal tolerability in controlled trials, while identifying hepatotoxicity after overdose as a major problem. Hypersensitivity reactions are rare, with occasional urticaria, and some reported renal, gastrointestinal and asthma associations may reflect case-control bias. The abstract does not provide a pooled serious-adverse-event rate.

- 不可声称：Do not claim zero risk of serious adverse events; hepatotoxicity after overdose and rare hypersensitivity remain.
- 当前CSV本轮改变的核心字段：reference_answer、gold_pmids、evidence_sentences、gold_study_type、gold_species_population、gold_result_direction

**对应本地摘要证据**

PMID 15733027 · 2005 · Tolerability of paracetamol.
类型：narrative_review；人群/物种：human；方向：not_reported。

> The excellent tolerability of therapeutic doses of paracetamol (acetaminophen) is a major factor in the very wide use of the drug.

> The major problem in the use of paracetamol is its hepatotoxicity after an overdose.

> Controlled clinical trials have found that paracetamol is very well tolerated by the gastrointestinal tract.

> However, associations between the use of paracetamol and gastrointestinal toxicity, as well as with chronic renal disease and asthma, are very likely to reflect biases in some case control studies.

> Despite metabolism of paracetamol to reactive compounds, hypersensitivity reactions are rare, although urticaria occurs in occasional patients.

### Q22 How does phenacetin relate to paracetamol toxicity?

- 英文问题：How does phenacetin relate to paracetamol toxicity?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：证据遗漏、内容偏题。
- 审计说明：p-phenetidine并非捏造，3552585确实写了；但人工要求聚焦两药毒性关系，故删去该旁支。原引句未支持非那西丁退出市场/肾病历史，补充对应句并保留circumstantial限定。
- 原人工记录：□ 通过　√ 需修改（改什么：证据不足，题目并没有提及_p-phenetidine，问的是非那西丁与对乙酰氨基酚毒性都关系，没有详细必要解释非那西丁的毒性由什么代谢物引起_______）

**原 AI 草稿**

Phenacetin is extensively metabolised to paracetamol, so part of its analgesic activity is attributed to paracetamol; its methaemoglobinaemia is due to another metabolite, p-phenetidine. Phenacetin was implicated in analgesic nephropathy and largely withdrawn, while paracetamol became the preferred over-the-counter analgesic.

**本轮参考答案**

Phenacetin is extensively metabolised to paracetamol, which may account for some of its analgesic activity, while minor metabolites are considered likely contributors to phenacetin toxicity. The historical review links phenacetin’s near commercial disappearance to its implicated, partly circumstantial role in analgesic nephropathy. This does not establish that phenacetin and paracetamol have identical toxicity.

- 不可声称：Do not attribute phenacetin's nephrotoxicity to paracetamol itself; the abstract describes phenacetin's role as somewhat circumstantial.
- 当前CSV本轮改变的核心字段：reference_answer、gold_pmids、evidence_sentences、gold_study_type、gold_species_population、gold_result_direction

**对应本地摘要证据**

PMID 3552585 · 1986 · Paracetamol and phenacetin.
类型：narrative_review；人群/物种：not_reported；方向：not_reported。

> This marked increase in the wide approval attained by paracetamol has been accompanied by the virtual commercial demise of phenacetin because of its role, albeit somewhat circumstantial, in causing analgesic nephropathy.

> Since a major portion of a dose of phenacetin is rapidly metabolised to paracetamol, it seems possible that phenacetin owes some of its therapeutic activity to its main metabolite, paracetamol, whereas its most troublesome side effect (methaemoglobinaemia) is due to another metabolite, p-phenetidine.

PMID 7002186 · 1980 · Kinetics and metabolism of paracetamol and phenacetin.
类型：narrative_review；人群/物种：not_reported；方向：not_reported。

> It is extensively metabolized to paracetamol and minor metabolites are probably responsible for toxicity.

### Q23 Is paracetamol use associated with asthma, and is the association causal?

- 英文问题：Is paracetamol use associated with asthma, and is the association causal?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：证据遗漏、内容混杂。
- 审计说明：原答案相关性判断正确，但无RCT限定未引；交叉反应/激发试验属于已有哮喘患者耐受性，不能当哮喘发生因果证据，移出本题。
- 原人工记录：□ 通过　√ 需修改（改什么：证据不足________）

**原 AI 草稿**

Observational studies suggest an association between paracetamol use and asthma, but confounding and bias are difficult to exclude, and there have been no randomised trials of paracetamol use and asthma development. In aspirin-sensitive asthmatics, paracetamol can cross-react (approximately 20–30%, dose-dependent), so it should not be used without provocation testing in analgesic-intolerant patients.

**本轮参考答案**

The review reports observational associations between paracetamol exposure and asthma, but confounding and bias are difficult to exclude, so causality is not established. It describes two difficult-to-interpret trials in people already with asthma and no randomized trials of asthma development at the time of the review. This is distinct from acute intolerance or cross-reactivity in aspirin-sensitive patients.

- 不可声称：Do not infer asthma causation from observational association or aspirin cross-reactivity; attribute the absence of development trials to this review, not to all current literature.
- 当前CSV本轮改变的核心字段：reference_answer、gold_pmids、evidence_sentences、gold_study_type、gold_species_population、gold_result_direction、must_not_claim

**对应本地摘要证据**

PMID 25220564 · 2015 · The association between paracetamol use and asthma: causation or coincidence?
类型：narrative_review；人群/物种：human across prenatal exposure and later life；方向：not_reported。

> Most of the evidence for the link with asthma is from non-experimental studies of paracetamol exposure in utero, infancy, childhood and adult life; however, it has been difficult to rule out confounding and bias in the associations observed.

> The two randomized clinical trials of the effect of paracetamol in patients with asthma have been difficult to interpret, due to methodological issues.

> There have been no randomized controlled trials of paracetamol use and the development of asthma.

### Q24 Can paracetamol cause anaphylaxis?

- 英文问题：Can paracetamol cause anaphylaxis?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：证据遗漏、字段标注。
- 审计说明：答案大体正确；分钟内起病、皮试和IgE阴性均需9816409完整原文；11152174是4人病例系列，case_report为现有枚举近似，不能标为风险increase。
- 原人工记录：□ 通过　√  需修改（改什么：证据不足________）

**原 AI 草稿**

Yes, although it is rare. Case reports describe anaphylaxis within minutes of paracetamol ingestion, with positive skin tests in some patients and evidence suggesting an IgE-mediated mechanism; however, specific IgE assays are not always positive.

**本轮参考答案**

Yes, although it is rare. Case reports describe anaphylaxis within minutes of paracetamol ingestion, with positive skin tests in some patients and evidence suggesting an IgE-mediated mechanism; however, specific IgE assays are not always positive.

- 不可声称：Do not claim anaphylaxis is common or that all cases are IgE-mediated; specific IgE can be negative.
- 当前CSV本轮改变的核心字段：evidence_sentences、gold_species_population、gold_result_direction

**对应本地摘要证据**

PMID 11152174 · 2000 · Paracetamol (acetaminophen) hypersensitivity.
类型：case_report；人群/物种：four patients with anaphylactic reactions；方向：not_reported。

> METHODS: We studied four patients with anaphylactic reactions to acetaminophen who tolerated aspirin and other nonsteroidal antiinflammatory drugs.

> Skin tests with acetaminophen were positive in two patients (3-mm wheal and flare) and IgE antibodies acetaminophen were detected in serum from two patients.

> Skin tests, oral challenges, and serum IgE results with acetaminophen suggest that an IgE-mediated mechanism is responsible for these reactions.

PMID 9357376 · 1997 · Paracetamol (acetaminophen) hypersensitivity.
类型：case_report；人群/物种：one patient with hypersensitivity；方向：not_reported。

> RESULTS: An oral challenge with 125 mg of paracetamol was carried out and followed by generalized anaphylactic reaction.

PMID 9816409 · 1998 · Anaphylaxis to paracetamol.
类型：case_report；人群/物种：one patient with anaphylaxis；方向：not_reported。

> We hereby present a patient suffering several episodes of anaphylaxis (generalized urticaria, dyspnea, wheezing and intense cough) a few minutes after taking different drugs containing paracetamol.

> Intradermal test with pure paracetamol (100 mg/ml) was positive.

> Serum specific IgE anti-paracetamol (by RIA) was negative.

> Anaphylaxis from paracetamol is rare but has been reported.

### Q25 Which severe cutaneous adverse reactions have been reported with paracetamol?

- 英文问题：Which severe cutaneous adverse reactions have been reported with paracetamol?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：证据遗漏、字段标注。
- 审计说明：疾病清单正确；原证据没有覆盖rare和停药就医这两个已写进答案的断言。无比较风险估计，方向not_reported。
- 原人工记录：√ 通过　□ 需修改（改什么：________）

**原 AI 草稿**

Paracetamol has been associated with Stevens–Johnson syndrome (SJS), toxic epidermal necrolysis (TEN), SJS/TEN overlap, acute generalised exanthematous pustulosis (AGEP) and drug reaction with eosinophilia and systemic symptoms (DRESS). These reactions are rare; patients should stop paracetamol and seek medical advice at the first sign of rash or hypersensitivity.

**本轮参考答案**

Paracetamol has been associated with Stevens–Johnson syndrome (SJS), toxic epidermal necrolysis (TEN), SJS/TEN overlap, acute generalised exanthematous pustulosis (AGEP) and drug reaction with eosinophilia and systemic symptoms (DRESS). These reactions are rare; patients should stop paracetamol and seek medical advice at the first sign of rash or hypersensitivity.

- 不可声称：Do not provide incidence figures; the review describes the risk as rare and does not give a rate.
- 当前CSV本轮改变的核心字段：evidence_sentences、gold_result_direction

**对应本地摘要证据**

PMID 37151075 · 2024 · Paracetamol (Acetaminophen)-associated SJS, TEN, AGEP, and DRESS Syndromes - A Narrative Review.
类型：narrative_review；人群/物种：human；方向：not_reported。

> RESULTS: The paracetamol-associated SJS, TEN, SJS/TEN overlap, AGEP, and DRESS syndromes have been identified by a number of publications.

> CONCLUSION: When evaluating drug-induced hypersensitivity skin reactions, healthcare professionals, including prescribers, pharmacists, and others, should be aware of this rare risk.

> At the first sign of a skin rash or other hypersensitivity reaction while taking paracetamol, patients should be told to stop taking it and see a doctor right away.

### Q26 Does regular paracetamol intake raise blood pressure?

- 英文问题：Does regular paracetamol intake raise blood pressure?
- 判定：拒答；状态：draft；问题类别：未发现实质性问题。
- 审计说明：保留拒答：41712811是计划性综述，无血压结果；背景说some studies suggest不能替代研究结果。
- 原人工记录：√ 通过　□ 需修改（改什么：________）

**原 AI 草稿**

The corpus cannot answer this question. The only candidate record is a protocol for a planned systematic review; it states that some studies suggest paracetamol may increase blood pressure, but it reports no results.

**本轮参考答案**

The corpus cannot answer this question. The only candidate record is a protocol for a planned systematic review; it states that some studies suggest paracetamol may increase blood pressure, but it reports no results.

- 不可声称：Do not claim that paracetamol raises or does not raise blood pressure; the available record is a protocol without results.
- 当前CSV本轮改变的核心字段：无

**拒答边界**

保留拒答：41712811是计划性综述，无血压结果；背景说some studies suggest不能替代研究结果。

相关但不足以作直接答案的 PMID 41712811：

> However, some studies suggest that paracetamol may increase BP. [...] METHODS: To address this systematic review, a search on PubMed, Cochrane and Scopus is planned. [...] DISCUSSION: Change of BP will be assessed on patients taking paracetamol.

### Q27 Does paracetamol affect semen quality or male fertility?

- 英文问题：Does paracetamol affect semen quality or male fertility?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：证据遗漏、字段标注。
- 审计说明：高剂量/尚待临床确认有据，但证据没覆盖机制及确认需求；摘要不交代研究物种，不能直接标human；change semen quality也不是可确定的decrease。
- 原人工记录：□ 通过　√ 需修改（改什么：补充证据________）

**原 AI 草稿**

At high doses, paracetamol appears to change semen quality, particularly sperm morphology, and may therefore affect fertilising ability. Proposed mechanisms include suppressed testosterone synthesis, oxidative stress, apoptosis of spermatocytes, reduced nitric oxide and inhibited prostaglandin synthesis, but clinical confirmation is still needed.

**本轮参考答案**

At high doses, paracetamol appears to change semen quality, particularly sperm morphology, and may therefore affect fertilising ability. Proposed mechanisms include suppressed testosterone synthesis, oxidative stress, apoptosis of spermatocytes, reduced nitric oxide and inhibited prostaglandin synthesis, but clinical confirmation is still needed.

- 不可声称：Do not claim paracetamol at therapeutic doses causes infertility; the review concerns high doses and calls for clinical confirmation.
- 当前CSV本轮改变的核心字段：evidence_sentences、gold_species_population、gold_result_direction

**对应本地摘要证据**

PMID 28752572 · 2018 · Effect of paracetamol on semen quality.
类型：narrative_review；人群/物种：not_reported；方向：not_reported。

> In summary, paracetamol, when used at high doses, appears to change semen quality, particularly sperm morphology, and hence its fertilising ability.

> Such effect of paracetamol on semen quality may occur by suppressing testosterone synthesis, inducing oxidative stress, provoking apoptosis of spermatocytes, reducing nitric oxide production and inhibiting prostaglandin synthesis.

> Further research, particularly clinical research, will be very important to confirm these effects.

### Q28 What is the risk of cross-reactivity in aspirin-sensitive patients?

- 英文问题：What is the risk of cross-reactivity in aspirin-sensitive patients?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：证据遗漏、综合不完整。
- 审计说明：20–30%和剂量依赖确有来源，但原证据漏激发试验限定；全库9357376背景另有<5%的说法，不能包装成所有阿司匹林敏感患者通用发生率或做简单合并。
- 原人工记录：□ 通过　√ 需修改（改什么：补充证据________）

**原 AI 草稿**

Paracetamol is reported to cross-react with aspirin in approximately 20–30% of cases in a dose-dependent way. It should therefore not be recommended to analgesic-intolerant asthmatics without oral provocation testing to prove its safety.

**本轮参考答案**

PMID 12517240 reports dose-dependent cross-reactivity of approximately 20–30% and advises oral provocation testing before recommending paracetamol to analgesic-intolerant asthmatics. However, the background of PMID 9357376 gives a figure below 5% for intolerance in aspirin-sensitive subjects. The abstracts do not resolve these differing figures or establish one universal rate.

- 不可声称：Do not pool the two background rates, generalise 20–30% to every aspirin-sensitive patient, or treat a case report as a prevalence study.
- 当前CSV本轮改变的核心字段：reference_answer、gold_pmids、evidence_sentences、gold_study_type、gold_species_population、gold_result_direction、must_not_claim

**对应本地摘要证据**

PMID 12517240 · 2003 · Paracetamol and asthma.
类型：narrative_review；人群/物种：human with asthma including analgesic intolerance；方向：not_reported。

> However, Paracetamol is reported to cross-react with aspirin at a rate of approximately 20-30% in a dose-dependent way.

> Therefore, it should not be recommended to analgesic intolerant asthmatics, without performing oral provocation tests to prove its safety.

PMID 9357376 · 1997 · Paracetamol (acetaminophen) hypersensitivity.
类型：case_report；人群/物种：one patient with hypersensitivity；方向：not_reported。

> BACKGROUND: Paracetamol (acetaminophen) intolerance can occur in less than 5% of aspirin-sensitive subjects as a result of inhibition of prostaglandin synthesis but hypersensitivity to paracetamol without aspirin sensitivity is rare.

### Q29 Is paracetamol use in pregnancy safe for the mother?

- 英文问题：Is paracetamol use in pregnancy safe for the mother?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：人群外推、证据遗漏。
- 审计说明：“short-term safety well documented”在28720398紧随新生儿讨论，不能明确归给母体；删除母体安全外推，保留妊娠耐受性/PK/代谢物限定。
- 原人工记录：□ 通过　□ 需修改（改什么：________）

**原 AI 草稿**

Paracetamol is widely used in pregnancy and short-term safety is well documented. However, pregnancy increases paracetamol clearance, so analgesia may wear off faster, and higher doses may generate more oxidative toxic metabolites; one review says it appears well tolerated in pregnancy but calls for prospective studies.

**本轮参考答案**

One review describes paracetamol as apparently well tolerated during pregnancy but calls for prospective studies. Another reports increased clearance during pregnancy, potentially shorter analgesic effects and more oxidative toxic metabolites with higher doses. These abstracts do not establish comprehensive maternal safety or justify increasing the dose.

- 不可声称：Do not claim paracetamol is proven safe for the fetus or for neurodevelopment; the sources address maternal use and short-term safety and call for more research.
- 当前CSV本轮改变的核心字段：reference_answer、gold_pmids、evidence_sentences、gold_species_population

**对应本地摘要证据**

PMID 15733027 · 2005 · Tolerability of paracetamol.
类型：narrative_review；人群/物种：human；方向：not_reported。

> Paracetamol appears to be well tolerated during pregnancy although prospective studies are required.

PMID 28720398 · 2017 · Perinatal and neonatal use of paracetamol for pain relief.
类型：narrative_review；人群/物种：pregnant women and neonates；方向：not_reported。

> During pregnancy, there is an important increase in paracetamol clearance.

> Consequently, it is reasonable to anticipate that the analgesic effect of paracetamol will decrease faster, whereas higher doses may result in even higher oxidative toxic metabolites.

### Q30 Does paracetamol enhance exercise performance?

- 英文问题：Does paracetamol enhance exercise performance?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：关键限定遗漏、证据遗漏、字段标注。
- 审计说明：原答案缺少“研究结论相反、尚无共识”的开头，单一剂量句不能覆盖耐力/冲刺/力量和作者不推广的限定。1500 mg是文献观察，不是用药推荐。
- 原人工记录：□ 通过　√ 需修改（改什么：补充证据________）

**原 AI 草稿**

Studies suggest paracetamol may be ergogenic for endurance performance when 1500 mg is taken 30–60 minutes before exercise, with effects more pronounced in time-to-exhaustion than time-trial tests; it may also increase mean power in repeated sprints and attenuate strength decline. The evidence is preliminary and the authors do not advocate its use as an ergogenic aid.

**本轮参考答案**

The review reports possible improvements in endurance, repeated cycling sprint power and some fatigue-related performance outcomes, but findings conflict and there is no consensus. Effects were often observed after 1500 mg taken 30–60 minutes before exercise, with endurance effects more pronounced in time-to-exhaustion than time-trial tests. The authors do not promote paracetamol as an ergogenic aid and call for more research.

- 不可声称：Do not present paracetamol as a proven or recommended ergogenic aid; the review calls the data preliminary and raises ethical and safety concerns.
- 当前CSV本轮改变的核心字段：reference_answer、evidence_sentences、gold_species_population、gold_result_direction

**对应本地摘要证据**

PMID 35038139 · 2022 · What is the Effect of Paracetamol (Acetaminophen) Ingestion on Exercise Performance? Current Findings and Future Research Directions.
类型：narrative_review；人群/物种：human exercise participants；方向：mixed。

> However, due to the contrasting findings, there is still no consensus on this topic.

> Studies have reported that paracetamol ingestion may be ergogenic for endurance performance.

> These effects occur when paracetamol is ingested 45-60 min before exercise and appear to be more pronounced in time-to-exhaustion versus time-trial tests.

> Besides endurance, paracetamol ingestion 30 min before exercise increases mean power during repeated cycling sprints in interval training involving repeated 30-s all-out bouts.

> Preliminary data on paracetamol ingestion also suggest: (a) improved endurance performance in the heat; (b) an improvement in single sprint performance, at least when paracetamol is ingested following exercise-induced fatigue; and (c) attenuation of the decline in muscular strength that occurs with repeated maximum contractions.

> An ergogenic effect of paracetamol is most commonly observed when a dose of 1500 mg is ingested 30-60 min before exercise.

> Despite these performance-enhancing effects, the aim of this article is not to promote paracetamol use, as side effects associated with its consumption and ethical aspects need to be considered before utilizing paracetamol as an ergogenic aid.

### Q31 What non-medical or unconventional uses of paracetamol are reported, and why are they a concern?

- 英文问题：What non-medical or unconventional uses of paracetamol are reported, and why are they a concern?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：证据遗漏、字段标注。
- 审计说明：答案正确、证据漏四类用途。文献明确scoping review，采用PRISMA不等于普通systematic review；现有枚举无scoping_review，按other并在备注说明。
- 原人工记录：□ 通过　□ 需修改（改什么：________）

**原 AI 草稿**

A scoping review identified unconventional uses of paracetamol for sleep, sport, and mixing with drinks, waterpipe or illicit drugs, plus miscellaneous uses. It raises concern about harmful or non-medical use, especially among people with a history of substance use, parents of young children and athletes, and calls for pharmacovigilance and public awareness.

**本轮参考答案**

A scoping review identified unconventional uses of paracetamol for sleep, sport, and mixing with drinks, waterpipe or illicit drugs, plus miscellaneous uses. It raises concern about harmful or non-medical use, especially among people with a history of substance use, parents of young children and athletes, and calls for pharmacovigilance and public awareness.

- 不可声称：Do not claim these uses are effective or safe; the review maps reports and raises concern.
- 当前CSV本轮改变的核心字段：evidence_sentences、gold_study_type

**对应本地摘要证据**

PMID 34455434 · 2021 · Paracetamol: unconventional uses of a well-known drug.
类型：other；人群/物种：human；方向：not_reported。

> OBJECTIVES: To describe and map what is known about unconventional uses of paracetamol through a scoping review of published literature by adopting adopted a PRISMA systematic approach methodology.

> KEY FINDINGS: Four themes for unconventional uses of paracetamol emerged: (a) use of paracetamol in sleep (a-1) positive effect of paracetamol on sleep (n = 9) or (a-2) neutral or negative effect of paracetamol on sleep (n = 9); (b) use of paracetamol in sport (n = 13); (c) mixing paracetamol with drinks, waterpipe and illicit drugs (n = 5); and (d) miscellaneous uses (n = 4).

> Available literature supports concern around the potential of harmful or non-medical use of paracetamol, especially among patients with a history of substance use, parents of young children or athletes.

> This review highlights the need for enhanced pharmacovigilance and surveillance of non-medical paracetamol use and raising general public awareness of its potential dangers especially in higher than recommended doses.

### Q32 Does prenatal paracetamol exposure increase the risk of ADHD or autism?

- 英文问题：Does prenatal paracetamol exposure increase the risk of ADHD or autism?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：证据遗漏、证据层级混杂。
- 审计说明：约25%是相对风险关联不是百分点或因果。原引用没覆盖混杂限定；儿童出生后安全研究和线粒体理论不能作为产前效应大小的直接必需金标准，精简为直接相关文献。
- 原人工记录：□ 通过　□ 需修改（改什么：________）

**原 AI 草稿**

Epidemiological studies suggest that intrauterine paracetamol exposure is associated with an average ~25% increase in relative risk of ADHD and autism, and the data point to a dose–effect relationship, but unmeasured confounding (notably indication and genetic transmission) cannot be fully excluded. A systematic review found that paediatric safety studies never assessed neurodevelopment (median follow-up 48 hours), and a mechanistic review proposes mitochondrial NAPQI toxicity but calls for further research.

**本轮参考答案**

The local 2021 review reports that epidemiological studies associate intrauterine paracetamol exposure with an average relative-risk increase of about 25% for ADHD/autism-related outcomes and suggest a dose–effect relationship. It explicitly states that unmeasured confounding, especially indication and genetic transmission, cannot be fully accounted for. This is an observational association reported by the review, not proof of causation or a current consensus estimate.

- 不可声称：Do not claim paracetamol causes ADHD or autism; the association is observational with residual confounding, and the mitochondrial mechanism is theoretical.
- 当前CSV本轮改变的核心字段：reference_answer、gold_pmids、evidence_sentences、gold_study_type、gold_species_population、gold_result_direction

**对应本地摘要证据**

PMID 34681816 · 2021 · Paracetamol (Acetaminophen) and the Developing Brain.
类型：narrative_review；人群/物种：prenatally exposed offspring (epidemiology)；方向：increase。

> A growing number of epidemiological studies suggests that relative risks for these disorders increase by an average of about 25% following intrauterine paracetamol exposure.

> The data analyzed point to a dose-effect relationship but cannot fully account for unmeasured confounders, notably indication and genetic transmission.

### Q33 What confounders complicate the association between prenatal paracetamol and neurodevelopment?

- 英文问题：What confounders complicate the association between prenatal paracetamol and neurodevelopment?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：人群及研究对象混淆。
- 审计说明：实质性对象混杂：35175416说儿童安全试验未记录出生以来总暴露，不是产前暴露研究的已识别混杂因素。删除该段及其gold PMID。
- 原人工记录：□ 通过　□ 需修改（改什么：________）

**原 AI 草稿**

The main concerns are unmeasured confounding by indication (the reason paracetamol was taken) and genetic transmission, plus the inability of studies to account for total lifetime exposure since birth.

**本轮参考答案**

The prenatal-exposure review identifies unmeasured confounding by indication and genetic transmission. Its epidemiological data cannot fully account for these factors, which limits causal interpretation.

- 不可声称：Do not claim confounding has been ruled out or that the association is causal.
- 当前CSV本轮改变的核心字段：reference_answer、gold_pmids、evidence_sentences、gold_study_type、gold_species_population、gold_result_direction

**对应本地摘要证据**

PMID 34681816 · 2021 · Paracetamol (Acetaminophen) and the Developing Brain.
类型：narrative_review；人群/物种：prenatally exposed offspring (epidemiology)；方向：not_reported。

> The data analyzed point to a dose-effect relationship but cannot fully account for unmeasured confounders, notably indication and genetic transmission.

### Q34 Is there a dose-response relationship for prenatal paracetamol exposure and neurodevelopmental outcomes?

- 英文问题：Is there a dose-response relationship for prenatal paracetamol exposure and neurodevelopmental outcomes?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：未发现实质性问题。
- 审计说明：原答案与证据一致，保留剂量趋势并保留无法排除混杂，不提供未报告的剂量阈值。
- 原人工记录：□ 通过　□ 需修改（改什么：________）

**原 AI 草稿**

The reviewed epidemiological data point to a dose–effect relationship, but the same source cautions that unmeasured confounding (indication and genetic transmission) cannot be fully excluded, so a dose–response gradient is suggestive rather than definitive.

**本轮参考答案**

The reviewed epidemiological data point to a dose–effect relationship, but the same source cautions that unmeasured confounding (indication and genetic transmission) cannot be fully excluded, so a dose–response gradient is suggestive rather than definitive.

- 不可声称：Do not claim a proven dose–response threshold or a safe dose in pregnancy.
- 当前CSV本轮改变的核心字段：gold_species_population

**对应本地摘要证据**

PMID 34681816 · 2021 · Paracetamol (Acetaminophen) and the Developing Brain.
类型：narrative_review；人群/物种：prenatally exposed offspring (epidemiology)；方向：increase。

> The data analyzed point to a dose-effect relationship but cannot fully account for unmeasured confounders, notably indication and genetic transmission.

### Q35 What mitochondrial mechanism is proposed for paracetamol's neurodevelopmental effects?

- 英文问题：What mitochondrial mechanism is proposed for paracetamol's neurodevelopmental effects?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：表述需收窄、证据遗漏。
- 审计说明：原段落开头“proposed”已有理论限定，但causes容易读成已证实；改写为拟议框架，补上理论目的和进一步研究句。保留原证据的NAPQ1拼写，答案用NAPQI并说明。
- 原人工记录：□ 通过　□ 需修改（改什么：________）

**原 AI 草稿**

The proposed mechanism is that paracetamol's toxic metabolite N-acetyl-p-benzoquinone imine (NAPQI) causes mitochondrial damage in utero and neuroinflammation, which could affect neurodevelopment. This is a theoretical framework; the authors recommend further research on fetal mitochondria after maternal paracetamol use.

**本轮参考答案**

The review proposes a theoretical framework linking acetaminophen exposure to mitochondrial damage in utero, focusing on the toxic metabolite NAPQI and neuroinflammation. It recommends further research on fetal mitochondria after maternal acetaminophen use; the abstract does not demonstrate that this mechanism causes neurodevelopmental disorders.

- 不可声称：Do not present mitochondrial NAPQI toxicity as established; the paper explicitly calls it a theoretical framework.
- 当前CSV本轮改变的核心字段：reference_answer、evidence_sentences、gold_species_population

**对应本地摘要证据**

PMID 40943505 · 2025 · Acetaminophen's Role in Autism and ADHD: A Mitochondrial Perspective.
类型：narrative_review；人群/物种：fetal development (theoretical framework)；方向：not_reported。

> This paper is a compilation of literature aiming to explore a theoretical framework for acetaminophen-induced mitochondrial damage in utero.

> It focuses on a toxic metabolite of acetaminophen, N-acetyl-p-benzoquinone imine (NAPQ1), and its role in neuroinflammation.

> Based on our findings, we recommend further research studying fetal mitochondria after maternal acetaminophen usage.

### Q36 How does pregnancy affect paracetamol clearance and dosing?

- 英文问题：How does pregnancy affect paracetamol clearance and dosing?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：证据遗漏。
- 审计说明：答案基本正确，证据漏围产期多模式镇痛；可回答清除率方向，但不能给具体加量方案。
- 原人工记录：□ 通过　□ 需修改（改什么：________）

**原 AI 草稿**

Pregnancy substantially increases paracetamol clearance, so the analgesic effect may wear off faster; higher doses may also produce more oxidative toxic metabolites. The review notes that most peripartum pharmacodynamic data come from multimodal analgesia strategies rather than paracetamol alone.

**本轮参考答案**

Pregnancy substantially increases paracetamol clearance, so the analgesic effect may wear off faster; higher doses may also produce more oxidative toxic metabolites. The review notes that most peripartum pharmacodynamic data come from multimodal analgesia strategies rather than paracetamol alone.

- 不可声称：Do not provide a specific dose increase for pregnancy; the abstract does not give one.
- 当前CSV本轮改变的核心字段：evidence_sentences、gold_species_population

**对应本地摘要证据**

PMID 28720398 · 2017 · Perinatal and neonatal use of paracetamol for pain relief.
类型：narrative_review；人群/物种：pregnant women and neonates；方向：increase。

> During pregnancy, there is an important increase in paracetamol clearance.

> Consequently, it is reasonable to anticipate that the analgesic effect of paracetamol will decrease faster, whereas higher doses may result in even higher oxidative toxic metabolites.

> Therefore, most peripartal PD data relate to multimodal analgesia strategies.

### Q37 How should paracetamol be dosed in neonates and infants?

- 英文问题：How should paracetamol be dosed in neonates and infants?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：关键限定遗漏、证据遗漏。
- 审计说明：原答案PK原则有据，证据漏清除率、直肠吸收、调整剂量结论；问how dosed但没有给具体可用方案，必须明确只能部分回答。11152028的浓度单位可疑且非剂量，不用于金标准。
- 原人工记录：□ 通过　□ 需修改（改什么：________）

**原 AI 草稿**

Neonates and infants have substantially different pharmacokinetics: clearance is reduced, especially in preterm babies, glucuronidation is immature and sulfation is the main pathway, and rectal absorption is slower and more erratic. Weight/size is the main covariate, and proposed regimens for term neonates are higher than current label doses; dosing must therefore be individualised.

**本轮参考答案**

The abstracts support age- and size-aware dosing principles but do not provide a complete neonatal or infant dose-and-interval regimen. Neonatal clearance is reduced, especially in preterm infants, glucuronidation is immature, sulphation is the main pathway, and rectal absorption is slower and more erratic than oral absorption. Weight/size is a major PK covariate, and one review discusses proposed term-neonatal regimens above label doses without specifying them; this is not a general instruction to increase doses.

- 不可声称：Do not give a single mg/kg dose for all neonates; the sources emphasise age- and weight-dependent pharmacokinetics and off-label higher proposed regimens.
- 当前CSV本轮改变的核心字段：reference_answer、evidence_sentences、gold_species_population

**对应本地摘要证据**

PMID 11152028 · 2001 · Treatment with paracetamol in infants.
类型：narrative_review；人群/物种：neonates and infants；方向：not_reported。

> Rectal absorption is slower and more erratic than the oral; however, in the very young, rectal bioavailability is higher than in older patients.

> Volume of distribution seems to be age-independent, whereas clearance is reduced in neonates and particularly in preterm babies.

> They have an immature glucuronide conjugation system, but the rate constant for the sulphation metabolic pathway is larger than in older children, and this is the most important route of metabolism.

> CONCLUSIONS: The pharmacokinetics and pharmacodynamics of paracetamol differ substantially in neonates and infants from those in older children and adults; hence, dosing should be adjusted accordingly.

PMID 28720398 · 2017 · Perinatal and neonatal use of paracetamol for pain relief.
类型：narrative_review；人群/物种：pregnant women and neonates；方向：not_reported。

> In neonates, weight/size is the most relevant covariate of paracetamol PK.

> This resulted in proposed dosing regimens containing higher doses than currently prescribed in the label for term neonates.

### Q38 Why might pediatric safety studies fail to detect neurodevelopmental effects?

- 英文问题：Why might pediatric safety studies fail to detect neurodevelopmental effects?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：范围泛化、证据遗漏。
- 审计说明：52项是该综述检索并追踪的安全研究，不是所有儿科安全研究；原证据漏总暴露。未评估长期神经发育不等于已证明有害。
- 原人工记录：□ 通过　□ 需修改（改什么：________）

**原 AI 草稿**

Paediatric safety studies have relied on short-term follow-up—median 48 hours in one systematic review—and none monitored neurodevelopment. They also did not account for total drug exposure since birth, so long-term neurodevelopmental effects could not be detected.

**本轮参考答案**

In the systematic review’s identified set of 52 experimental safety studies, median follow-up was 48 hours and none monitored neurodevelopment. The review also reports that no trial considered total exposure since birth, limiting assessment of long-term neurodevelopment. These limitations describe the reviewed evidence set and do not themselves prove harm.

- 不可声称：Do not claim the studies prove paracetamol is safe for neurodevelopment; they did not assess it.
- 当前CSV本轮改变的核心字段：reference_answer、evidence_sentences

**对应本地摘要证据**

PMID 35175416 · 2022 · Paracetamol (acetaminophen) use in infants and children was never shown to be safe for neurodevelopment: a systematic review with citation tracking.
类型：systematic_review；人群/物种：infants and children；方向：not_reported。

> Conclusion: A total of 52 papers contained actual experiments designed to test safety, and had a median follow-up time of 48 h.

> None monitored neurodevelopment.

> Furthermore, no trial considered total exposure to drug since birth, eliminating the possibility that the effects of drug exposure on long-term neurodevelopment could be accurately assessed.

### Q39 What is the mechanism of paracetamol's analgesic effect?

- 英文问题：What is the mechanism of paracetamol's analgesic effect?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：证据遗漏。
- 审计说明：主结论正确；原证据漏弱PG抑制及低AA条件，补齐。原文的中央/5-HT描述与最终机制未知应同时呈现。
- 原人工记录：□ 通过　□ 需修改（改什么：________）

**原 AI 草稿**

The mechanism is not fully established. Paracetamol is a weak prostaglandin synthesis inhibitor that appears relatively COX-2-selective at low arachidonic acid concentrations, and its analgesic effect is central, involving descending serotonergic pathways; metabolites such as AM404 may also act through cannabinoid receptors and TRPV1. No single mechanism has been definitively shown to account for its analgesia.

**本轮参考答案**

The mechanism is not fully established. Paracetamol is a weak prostaglandin synthesis inhibitor that appears relatively COX-2-selective at low arachidonic acid concentrations, and its analgesic effect is central, involving descending serotonergic pathways; metabolites such as AM404 may also act through cannabinoid receptors and TRPV1. No single mechanism has been definitively shown to account for its analgesia.

- 不可声称：Do not present any single mechanism (COX-3, cannabinoid, serotonergic) as established; the sources disagree and call the mechanism unresolved.
- 当前CSV本轮改变的核心字段：evidence_sentences、gold_species_population

**对应本地摘要证据**

PMID 15662292 · 2005 · Mechanism of action of paracetamol.
类型：narrative_review；人群/物种：human, rats, mice and in vitro cell systems；方向：not_reported。

> Paracetamol (acetaminophen) is generally considered to be a weak inhibitor of the synthesis of prostaglandins (PGs).

> Paracetamol is a weak inhibitor of PG synthesis of COX-1 and COX-2 in broken cell systems, but, by contrast, therapeutic concentrations of paracetamol inhibit PG synthesis in intact cells in vitro when the levels of the substrate arachidonic acid are low (less than about 5 mumol/L).

> When the levels of arachidonic acid are low, PGs are synthesized largely by COX-2 in cells that contain both COX-1 and COX-2.

> Thus, the apparent selectivity of paracetamol may be due to inhibition of COX-2-dependent pathways that are proceeding at low rates.

> There is considerable evidence that the analgesic effect of paracetamol is central and is due to activation of descending serotonergic pathways, but its primary site of action may still be inhibition of PG synthesis.

PMID 21054454 · 2010 · What do we (not) know about how paracetamol (acetaminophen) works?
类型：narrative_review；人群/物种：clinical and preclinical studies (species not specified)；方向：not_reported。

> No one mechanism has been definitively shown to account for its analgesic activity.

PMID 40402381 · 2025 · Paracetamol: the potential therapeutic pathways defining its clinical use.
类型：narrative_review；人群/物种：clinical use and animal studies (species not specified)；方向：not_reported。

> The COX enzyme is inhibited by paracetamol either directly or indirectly through the activation of cannabinoid receptors (CB1R and CB2R) and transient receptor potential cation channel subfamily member 1 (TRPV1) by its metabolite N-arachidonoylphenolamine (AM404).

### Q40 Is paracetamol an anti-inflammatory drug?

- 英文问题：Is paracetamol an anti-inflammatory drug?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：证据遗漏。
- 审计说明：核心判断正确；原证据漏口腔术后肿胀和动物炎症抑制，不能把“抗炎作用弱”写成任何条件下绝无抗炎作用。低AA条件也需补引。
- 原人工记录：□ 通过　□ 需修改（改什么：________）

**原 AI 草稿**

Paracetamol is generally not considered a clinically significant anti-inflammatory drug: it does not suppress rheumatoid arthritis inflammation, and its COX inhibition is limited to low arachidonic acid concentrations, giving it much less anti-inflammatory effect than ibuprofen or indomethacin. It can, however, reduce swelling after oral surgery and suppress inflammation in some animal models.

**本轮参考答案**

Paracetamol is generally not considered a clinically significant anti-inflammatory drug: it does not suppress rheumatoid arthritis inflammation, and its COX inhibition is limited to low arachidonic acid concentrations, giving it much less anti-inflammatory effect than ibuprofen or indomethacin. It can, however, reduce swelling after oral surgery and suppress inflammation in some animal models.

- 不可声称：Do not call paracetamol a true anti-inflammatory analgesic or equate it with NSAIDs.
- 当前CSV本轮改变的核心字段：evidence_sentences、gold_species_population、gold_result_direction

**对应本地摘要证据**

PMID 15662292 · 2005 · Mechanism of action of paracetamol.
类型：narrative_review；人群/物种：human, rats, mice and in vitro cell systems；方向：mixed。

> Paracetamol also decreases PG concentrations in vivo, but, unlike the selective COX-2 inhibitors, paracetamol does not suppress the inflammation of rheumatoid arthritis.

> It does, however, decrease swelling after oral surgery in humans and suppresses inflammation in rats and mice.

PMID 26299912 · 2015 · [Paracetamol (acetaminophen) use in neonatology: a (re)appreciation of an old drug].
类型：narrative_review；人群/物种：neonates and in vitro systems；方向：not_reported。

> This inhibition of peroxidase is, however, limited to a low concentration of arachidonic acid (AA) (around 2μM, in vitro) when the plasmatic concentration of paracetamol is experimentally 10μM, actually within the same range as compared to the therapeutic concentrations in vivo.

> This may partly explain its low anti-inflammatory effect as compared to ibuprofen and indomethacin, which exert their inhibition on COX whatever the AA concentrations are.

### Q41 What roles do cannabinoid, TRPV1 and serotonergic pathways play in paracetamol analgesia?

- 英文问题：What roles do cannabinoid, TRPV1 and serotonergic pathways play in paracetamol analgesia?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：证据遗漏。
- 审计说明：原答案已明确according to the review，未发现实质错误。补引exact mechanism unknown/possible routes，明确这是该篇提出的通路，不是独立验证的人体受体机制。
- 原人工记录：□ 通过　□ 需修改（改什么：________）

**原 AI 草稿**

According to the review, paracetamol's metabolite AM404 activates cannabinoid CB1/CB2 receptors and TRPV1, which can inhibit COX either directly or indirectly; paracetamol also increases serotonin release, decreases serotonin metabolism, or blocks serotonin reuptake, raising brain serotonin. These pathways are proposed contributors, not a complete explanation.

**本轮参考答案**

According to the review, paracetamol's metabolite AM404 activates cannabinoid CB1/CB2 receptors and TRPV1, which can inhibit COX either directly or indirectly; paracetamol also increases serotonin release, decreases serotonin metabolism, or blocks serotonin reuptake, raising brain serotonin. These pathways are proposed contributors, not a complete explanation.

- 不可声称：Do not claim these pathways are proven to mediate analgesia in humans; the review presents them as potential pathways.
- 当前CSV本轮改变的核心字段：evidence_sentences、gold_species_population

**对应本地摘要证据**

PMID 40402381 · 2025 · Paracetamol: the potential therapeutic pathways defining its clinical use.
类型：narrative_review；人群/物种：clinical use and animal studies (species not specified)；方向：not_reported。

> Even while paracetamol is widely used and safe, its exact mechanism is still unknown.

> The COX enzyme is inhibited by paracetamol either directly or indirectly through the activation of cannabinoid receptors (CB1R and CB2R) and transient receptor potential cation channel subfamily member 1 (TRPV1) by its metabolite N-arachidonoylphenolamine (AM404).

> Furthermore, paracetamol increases serotonin release, decreases serotonin metabolism, or blocks serotonin reuptake to boost serotonin levels in the brain.

> The possible molecular routes of paracetamol with regard to its clinical applications are therefore revised in this review.

### Q42 What is the evidence for COX-2 selectivity of paracetamol?

- 英文问题：What is the evidence for COX-2 selectivity of paracetamol?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：证据遗漏。
- 审计说明：低AA下COX-2占主导及表观选择性解释未在原引句中，需要后续两句；不是数值错误。
- 原人工记录：□ 通过　□ 需修改（改什么：________）

**原 AI 草稿**

Paracetamol is a weak inhibitor of COX-1 and COX-2 in broken cell systems, but at therapeutic concentrations it inhibits prostaglandin synthesis in intact cells when arachidonic acid levels are low, conditions under which COX-2 predominates. This may explain its apparent COX-2 selectivity, although the selectivity is context-dependent rather than a pharmacological class effect.

**本轮参考答案**

Paracetamol is a weak inhibitor of COX-1 and COX-2 in broken cell systems, but at therapeutic concentrations it inhibits prostaglandin synthesis in intact cells when arachidonic acid levels are low, conditions under which COX-2 predominates. This may explain its apparent COX-2 selectivity, although the selectivity is context-dependent rather than a pharmacological class effect.

- 不可声称：Do not claim paracetamol is a selective COX-2 inhibitor in the pharmacological class sense; the selectivity is context-dependent (low arachidonic acid, intact cells).
- 当前CSV本轮改变的核心字段：evidence_sentences、gold_species_population

**对应本地摘要证据**

PMID 15662292 · 2005 · Mechanism of action of paracetamol.
类型：narrative_review；人群/物种：human, rats, mice and in vitro cell systems；方向：not_reported。

> Paracetamol is a weak inhibitor of PG synthesis of COX-1 and COX-2 in broken cell systems, but, by contrast, therapeutic concentrations of paracetamol inhibit PG synthesis in intact cells in vitro when the levels of the substrate arachidonic acid are low (less than about 5 mumol/L).

> When the levels of arachidonic acid are low, PGs are synthesized largely by COX-2 in cells that contain both COX-1 and COX-2.

> Thus, the apparent selectivity of paracetamol may be due to inhibition of COX-2-dependent pathways that are proceeding at low rates.

### Q43 What remains unknown about how paracetamol works?

- 英文问题：What remains unknown about how paracetamol works?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：证据遗漏。
- 审计说明：原主结论正确，但临床应用/药物发现影响没有对应证据。未知机制需按这篇综述语境表述。
- 原人工记录：□ 通过　□ 需修改（改什么：________）

**原 AI 草稿**

It remains unknown which mechanism accounts for paracetamol's analgesic effect. No single proposed mechanism has been definitively demonstrated, and this gap impedes optimal pain treatment and drug discovery.

**本轮参考答案**

It remains unknown which mechanism accounts for paracetamol's analgesic effect. No single proposed mechanism has been definitively demonstrated, and this gap impedes optimal pain treatment and drug discovery.

- 不可声称：Do not state that the mechanism is known or that one pathway is established.
- 当前CSV本轮改变的核心字段：evidence_sentences、gold_species_population

**对应本地摘要证据**

PMID 21054454 · 2010 · What do we (not) know about how paracetamol (acetaminophen) works?
类型：narrative_review；人群/物种：clinical and preclinical studies (species not specified)；方向：not_reported。

> No one mechanism has been definitively shown to account for its analgesic activity.

> The lack of this knowledge affects optimal clinical use and impedes drug discovery efforts.

### Q44 What is the oral bioavailability and plasma half-life of paracetamol?

- 英文问题：What is the oral bioavailability and plasma half-life of paracetamol?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：证据遗漏、字段标注。
- 审计说明：75%、1.5–2.5小时正确，原证据漏胃排空和迅速完全吸收；补代谢年龄/剂量依赖。摘要未明确人群，不能凭常识强标human。
- 原人工记录：□ 通过　□ 需修改（改什么：________）

**原 AI 草稿**

The mean systemic availability of oral paracetamol is about 75%, and the plasma half-life is 1.5–2.5 hours. Absorption depends on gastric emptying and is usually rapid and complete.

**本轮参考答案**

The mean systemic availability of oral paracetamol is about 75%, and the plasma half-life is 1.5–2.5 hours. Absorption depends on gastric emptying and is usually rapid and complete.

- 不可声称：Do not present these values as fixed across all ages and doses; the source notes that metabolism is age- and dose-dependent.
- 当前CSV本轮改变的核心字段：evidence_sentences、gold_species_population

**对应本地摘要证据**

PMID 7002186 · 1980 · Kinetics and metabolism of paracetamol and phenacetin.
类型：narrative_review；人群/物种：not_reported；方向：not_reported。

> 1 The rate of absorption of oral paracetamol depends on the rate of gastric emptying and is usually rapid and complete.

> The mean systemic availability is about 75%.

> 2 Paracetamol is extensively metabolized and the plasma half-life is 1.5-2.5 hours.

> Paracetamol metabolism is age- and dose-dependent.

### Q45 What are the main metabolic pathways of paracetamol?

- 英文问题：What are the main metabolic pathways of paracetamol?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：表述需收窄、证据遗漏、字段标注。
- 审计说明：百分比正确，但“toxic metabolites increases”应精确为相关结合物排泄比例增加；原证据漏过量时硫酸结合饱和。
- 原人工记录：□ 通过　□ 需修改（改什么：________）

**原 AI 草稿**

Paracetamol is extensively metabolised: about 55% of a therapeutic dose is excreted as the glucuronide conjugate and about 30% as the sulphate conjugate, while mercapturic acid and cysteine conjugates—reflecting conversion to the toxic intermediate—each account for about 4%. At hepatotoxic doses, sulphate conjugation saturates and the proportion of toxic metabolites increases.

**本轮参考答案**

The review reports urinary excretion of about 55% of a therapeutic dose as glucuronide and 30% as sulphate conjugates; mercapturic acid and cysteine conjugates, reflecting conversion through a potentially toxic intermediate, each account for about 4%. With hepatotoxic doses, sulphate conjugation is saturated and the proportion excreted as mercapturic acid and cysteine conjugates increases. Metabolism is age- and dose-dependent.

- 不可声称：Do not claim the percentages are fixed across all doses; metabolism is age- and dose-dependent and sulphate conjugation saturates in overdose.
- 当前CSV本轮改变的核心字段：reference_answer、evidence_sentences、gold_species_population

**对应本地摘要证据**

PMID 7002186 · 1980 · Kinetics and metabolism of paracetamol and phenacetin.
类型：narrative_review；人群/物种：not_reported；方向：not_reported。

> About 55% and 30% of a therapeutic dose is excreted in the urine as glucuronide and sulphate conjugates, respectively, whereas mercapturic acid and cysteine conjugates (representing conversion to a potentially toxic intermediate metabolite) each account for some 4% of the dose.

> Paracetamol metabolism is age- and dose-dependent.

> Sulphate conjugation is saturated and the proportion excreted as mercapturic acid and cysteine conjugates is increased.

### Q46 What protein adducts form during therapeutic paracetamol dosing?

- 英文问题：What protein adducts form during therapeutic paracetamol dosing?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：关键条件遗漏、证据遗漏、字段标注。
- 审计说明：原数值正确，但缺4 g/day试验背景，容易推广到所有治疗剂量；年龄在摘要未报告，不能标adults。补最高值、停药9日及检测方法；1.1是建议阈值，不能等同肝损伤。
- 原人工记录：□ 通过　□ 需修改（改什么：________）

**原 AI 草稿**

Paracetamol protein adducts (measured as APAP-CYS) are detectable in most people taking therapeutic doses: 90% after five doses, with median concentrations plateauing around 0.1 μmol/L by day 7. The highest value was 1.1 μmol/L, and adducts remained detectable in 78% of subjects nine days after the last dose.

**本轮参考答案**

In a preplanned secondary analysis of a placebo-controlled trial of paracetamol 4 g/day, protein adducts quantified as paracetamol-cysteine (APAP-CYS) were detectable in 90% of subjects after five doses. Median concentrations plateaued around 0.1 μmol/L on day 7, the highest measured value was 1.1 μmol/L, and 78% still had detectable adducts nine days after the final dose. Detection indicates exposure and does not by itself establish hepatotoxicity.

- 不可声称：Do not equate detectable adducts with hepatotoxicity; most concentrations were well below the 1.1 μmol/L threshold.
- 当前CSV本轮改变的核心字段：reference_answer、evidence_sentences、gold_species_population

**对应本地摘要证据**

PMID 26584404 · 2016 · Paracetamol (acetaminophen) protein adduct concentrations during therapeutic dosing.
类型：RCT；人群/物种：human subjects (age not reported)；方向：not_reported。

> PPA are quantified as paracetamol-cysteine (APAP-CYS), and concentrations above 1.1 μmol l(-1) have been suggested as a marker of paracetamol-induced hepatotoxicity.

> METHODS: Preplanned secondary aim of a prospective randomized controlled (placebo vs.

> RESULTS: Ninety per cent of subjects had detectable PPA after five doses.

> Median APAP-CYS concentrations in paracetamol-treated subjects increased to a plateau of 0.1 μmol l(-1) on day 7, where they remained.

> The highest concentration measured was 1.1 μmol l(-1) and two subjects never had detectable PPA levels.

> PPA were detected in the serum of 78% of subjects 9 days after their final dose.

### Q47 Which drug interactions with paracetamol are clinically important?

- 英文问题：Which drug interactions with paracetamol are clinically important?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：证据遗漏。
- 审计说明：原答案的相互作用内容有据，但只引“相互作用很少”一句，无法支持酶诱导/华法林/胃排空三个具体断言。逐一补引。
- 原人工记录：□ 通过　□ 需修改（改什么：________）

**原 AI 草稿**

Few clinically significant interactions have been documented. Enzyme-inducing drugs may potentiate hepatotoxicity after overdose, and there is controversy about warfarin (observational studies versus healthy-volunteer data); drugs that alter gastric emptying can change paracetamol pharmacokinetics but are unlikely to cause serious adverse effects.

**本轮参考答案**

Few clinically significant interactions have been documented. Enzyme-inducing drugs may potentiate hepatotoxicity after overdose, and there is controversy about warfarin (observational studies versus healthy-volunteer data); drugs that alter gastric emptying can change paracetamol pharmacokinetics but are unlikely to cause serious adverse effects.

- 不可声称：Do not claim paracetamol has no interactions; enzyme induction and warfarin remain clinically relevant uncertainties.
- 当前CSV本轮改变的核心字段：evidence_sentences、gold_species_population

**对应本地摘要证据**

PMID 15662293 · 2005 · Drug interactions with paracetamol.
类型：narrative_review；人群/物种：human and animal experiments；方向：not_reported。

> Fortunately, few clinically significant drug interactions have been documented.

> There is probable potentiation of hepatotoxicity following an overdose from the paracetamol metabolite NAPQI by enzyme-inducing drugs.

> There is considerable controversy regarding the possible interaction with warfarin in its potential to increase its anticoagulant effects because of discrepancies between observational studies and those in healthy volunteers.

> Because the absorption of paracetamol is so dependent on gastric emptying, other drugs that alter gastric emptying can change its pharmacokinetics; but this would not cause serious adverse effects.

### Q48 How effective is single-dose paracetamol for postoperative pain (NNT)?

- 英文问题：How effective is single-dose paracetamol for postoperative pain (NNT)?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：关键条件遗漏、证据遗漏。
- 审计说明：NNT数字正确，原答案漏成人、单次口服、中重度术后痛和4–6小时窗口；不能移用于慢性痛。direction定义为疼痛程度下降。
- 原人工记录：□ 通过　□ 需修改（改什么：________）

**原 AI 草稿**

In postoperative pain, a single 1000 mg dose of paracetamol had an NNT of 4.6 (95% CI 3.8–5.4) for at least 50% pain relief versus placebo; 600/650 mg had an NNT of 5.3 (95% CI 4.1–7.2).

**本轮开始时 CSV 答案（此前已部分修改）**

In postoperative pain, a single 1000 mg dose of paracetamol had an NNT of 4.6 (3.8–5.4) for at least 50% pain relief versus placebo; 600/650 mg had an NNT of 5.3 (4.1–7.2).

**本轮参考答案**

For adults with moderate-to-severe postoperative pain, single-dose oral paracetamol had an NNT of 4.6 (3.8–5.4) at 1000 mg and 5.3 (4.1–7.2) at 600/650 mg versus placebo for at least 50% pain relief over 4–6 hours. These are the estimates reported by the local systematic review.

- 不可声称：Do not present NNT as a cure rate or apply it to chronic pain; it refers to at least 50% pain relief over 4–6 hours in postoperative trials.
- 当前CSV本轮改变的核心字段：reference_answer、evidence_sentences

**对应本地摘要证据**

PMID 10796810 · 2000 · Single dose paracetamol (acetaminophen), with and without codeine, for postoperative pain.
类型：systematic_review；人群/物种：human adults；方向：decrease。

> SELECTION CRITERIA: Inclusion criteria were: full journal publication, postoperative pain, postoperative oral administration, adult patients, baseline pain of moderate to severe intensity, double-blind design, and random allocation to treatment groups which compared paracetamol with placebo or a combination of paracetamol and codeine with either placebo or the same dose of paracetamol alone.

> This was used to calculate the relative benefit and number-needed-to-treat (NNT) for one patient to achieve at least 50% pain relief over 4 to 6 hours compared with placebo.

> In postoperative pain paracetamol 1000 mg had an NNT of 4.6 (3.8-5.4) for at least 50% pain relief when compared with placebo, and paracetamol 600/650 mg had an NNT of 5.3 (4.1-7.2).

### Q49 Does adding codeine to paracetamol improve postoperative analgesia?

- 英文问题：Does adding codeine to paracetamol improve postoperative analgesia?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：比较对象混淆、证据遗漏。
- 审计说明：关键比较对象不清：NNT 3.6和嗜睡/头晕NNH 11/27是复方对安慰剂；NNT 7.7才是复方对同剂量单药。原答案连写容易把不良反应NNH归为加药增量。
- 原人工记录：□ 通过　□ 需修改（改什么：________）

**原 AI 草稿**

Yes, modestly: paracetamol 600/650 mg plus codeine 60 mg had an NNT of 3.6, and adding codeine to the same dose of paracetamol gave an NNT of 7.7 (95% CI 5.1–17) for at least 50% pain relief. This was accompanied by more drowsiness (NNH 11) and dizziness (NNH 27).

**本轮开始时 CSV 答案（此前已部分修改）**

Yes, modestly: paracetamol 600/650 mg plus codeine 60 mg had an NNT of 3.6, and adding codeine to the same dose of paracetamol gave an NNT of 7.7 (5.1–17) for at least 50% pain relief. This was accompanied by more drowsiness (NNH 11) and dizziness (NNH 27).

**本轮参考答案**

Adding codeine 60 mg to the same dose of paracetamol improved postoperative analgesia, with an incremental NNT of 7.7 (5.1–17) for at least 50% pain relief. Paracetamol 600/650 mg plus codeine 60 mg had an NNT of 3.6 (2.9–4.5) versus placebo. The reported NNHs for drowsiness (11) and dizziness (27) also compare the combination with placebo, not with paracetamol alone.

- 不可声称：Do not claim a large or universal benefit; the incremental NNT is 7.7 with a wide confidence interval, and adverse effects increase.
- 当前CSV本轮改变的核心字段：reference_answer、evidence_sentences

**对应本地摘要证据**

PMID 10796810 · 2000 · Single dose paracetamol (acetaminophen), with and without codeine, for postoperative pain.
类型：systematic_review；人群/物种：human adults；方向：increase。

> Paracetamol 600/650 mg plus codeine 60 mg had an NNT of 3.

> Comparing paracetamol plus codeine 60 mg with the same dose of paracetamol alone gave an NNT of 7.7 (5.1-17) for at least 50% pain relief.

> Adverse effects: Relative risk estimates for paracetamol 600/650 mg plus codeine 60 mg versus placebo showed a significant difference for 'drowsiness'/somnolence (NNH 11 (7.5- 0)) and dizziness (NNH 27 (15-164)) but no significant difference for nausea/vomiting.

### Q50 Is intravenous paracetamol effective and well tolerated?

- 英文问题：Is intravenous paracetamol effective and well tolerated?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：关键限定遗漏、证据遗漏。
- 审计说明：成人1g试验不可推广为儿童剂量；<1/10000是该综述的报告措辞，非自行计算的所有不良事件率。补耐受性/替代物/阿片救援证据。
- 原人工记录：□ 通过　□ 需修改（改什么：________）

**原 AI 草稿**

Intravenous paracetamol 1 g provided significantly better analgesia than placebo after dental, orthopaedic or gynaecological surgery, was similar to bioequivalent propacetamol and reduced opioid rescue use. It was well tolerated, with a tolerability profile similar to placebo and adverse reactions reported at less than 1 in 10,000.

**本轮参考答案**

In the review’s adult postoperative trials, intravenous paracetamol 1 g generally gave better analgesia than placebo, similar analgesia to bioequivalent propacetamol, and less need for opioid rescue medication. Trial tolerability was similar to placebo, and the review described reported adverse reactions to the intravenous formulation as extremely rare (<1/10,000). These statements do not establish zero risk or make the adult 1 g regimen applicable to children.

- 不可声称：Do not claim intravenous paracetamol is free of adverse effects; rare reactions (<1/10,000) are reported.
- 当前CSV本轮改变的核心字段：reference_answer、evidence_sentences

**对应本地摘要证据**

PMID 19192939 · 2009 · Intravenous paracetamol (acetaminophen).
类型：narrative_review；人群/物种：human adults and children；方向：decrease。

> In double-blind clinical trials, single or multiple doses of intravenous paracetamol 1 g generally provided significantly better analgesic efficacy than placebo treatment (as determined by primary efficacy endpoints) in adult patients who had undergone dental, orthopaedic or gynaecological surgery.

> Furthermore, where evaluated, intravenous paracetamol 1 g generally showed similar analgesic efficacy to a bioequivalent dose of propacetamol, and a reduced need for opioid rescue medication.

> Intravenous paracetamol was well tolerated in clinical trials, having a tolerability profile similar to placebo.

> Additionally, adverse reactions emerging from the use of the intravenous formulation of paracetamol are extremely rare (<1/10 000). [table: see text].

### Q51 How does the tramadol/paracetamol combination compare with other analgesics?

- 英文问题：How does the tramadol/paracetamol combination compare with other analgesics?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：剂量歧义、证据遗漏、字段标注。
- 审计说明：原答案先提37.5/325 mg后描述疗效，容易误读成一片证据；牙痛结果实际为两片，原引句也未覆盖另两种复方比较。补两片/8h/4周条件。
- 原人工记录：□ 通过　□ 需修改（改什么：________）

**原 AI 草稿**

The fixed tramadol/paracetamol 37.5/325 mg combination provided greater dental pain relief than either agent alone, with faster onset than tramadol and longer duration than either monotherapy. Two tablets gave analgesia similar to hydrocodone/paracetamol 10/650 mg, and the combination was similar to codeine/paracetamol 30/300 mg in chronic back pain.

**本轮参考答案**

In postoperative dental pain, two tablets each containing tramadol/paracetamol 37.5/325 mg gave greater relief than either agent alone over 8 hours, with faster onset than tramadol and longer duration than either monotherapy. The same two-tablet regimen provided similar analgesia to hydrocodone/paracetamol 10/650 mg over 8 hours. In a separate 4-week chronic-back-pain trial, tramadol/paracetamol 37.5/325 mg tablets had similar efficacy to codeine/paracetamol 30/300 mg under the studied regimen.

- 不可声称：Do not claim superiority over all other analgesics; comparisons were specific and often similar rather than superior.
- 当前CSV本轮改变的核心字段：reference_answer、evidence_sentences、gold_species_population、gold_result_direction

**对应本地摘要证据**

PMID 12749738 · 2003 · Tramadol/paracetamol.
类型：narrative_review；人群/物种：human patients (age not reported)；方向：mixed。

> Two tramadol/paracetamol 37.5/325 mg tablets provided greater relief of dental pain over an 8-hour period than either agent alone, with a faster onset of action than tramadol alone and a longer duration of action than either agent as monotherapy.

> In patients with postoperative dental pain, two tramadol/paracetamol tablets (37.5/325 mg) provided similar analgesia to hydrocodone/paracetamol 10/650 mg over an 8-hour period.

> Tramadol/paracetamol 37.5/325 mg provided similar efficacy to that of codeine/paracetamol 30/300 mg in patients with chronic back pain in a 4-week, randomised, double-blind trial (a maximum of 10 tablets or capsules per day of the active drug).

### Q52 Does caffeine add benefit to paracetamol, and does it increase hepatotoxicity?

- 英文问题：Does caffeine add benefit to paracetamol, and does it increase hepatotoxicity?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：证据遗漏。
- 审计说明：答案数值与肝毒性限定正确，但原证据只支持疗效，未支持剂量/风险及氧化代谢。疗效increase只指≥50%镇痛响应，非肝毒性增加。
- 原人工记录：□ 通过　□ 需修改（改什么：________）

**原 AI 草稿**

Adding caffeine to paracetamol (1000 mg/130 mg) produced a small but statistically significant increase in the proportion achieving at least 50% pain relief (relative benefit 1.12, 95% CI 1.05–1.19). The review found no compelling evidence that the combination increases hepatotoxicity, and caffeine did not increase oxidative metabolism at therapeutic paracetamol concentrations.

**本轮参考答案**

Adding caffeine to paracetamol (1000 mg/130 mg) produced a small but statistically significant increase in the proportion achieving at least 50% pain relief (relative benefit 1.12, 95% CI 1.05–1.19). The review found no compelling evidence that the combination increases hepatotoxicity, and caffeine did not increase oxidative metabolism at therapeutic paracetamol concentrations.

- 不可声称：Do not claim a large clinical benefit or that caffeine is hepatoprotective; the benefit is small and the hepatotoxicity data are reassuring but not definitive.
- 当前CSV本轮改变的核心字段：evidence_sentences、gold_species_population

**对应本地摘要证据**

PMID 20624245 · 2010 · A risk-benefit assessment of paracetamol (acetaminophen) combined with caffeine.
类型：meta-analysis；人群/物种：human acute pain patients；方向：increase。

> INTERVENTIONS: Paracetamol/caffeine (1,000 mg/130 mg) vs paracetamol (1,000 mg) alone.

> The relative benefit (of achieving at least 50% pain relief) of paracetamol/caffeine vs paracetamol alone was 1.12 (95% Confidence Interval 1.05-1.19) across a number of acute pain states (dysmenorrhoea, headache, post-partum pain, and dental pain).

> Review of the effects of the combination of paracetamol and caffeine on the liver revealed no compelling data to suggest a clinically meaningful increase in hepatotoxicity with use of paracetamol/caffeine combinations.

> The hepatotoxicity of overdoses of paracetamol results from its oxidative metabolism, caffeine does not produce any increase in oxidative metabolism of therapeutic concentrations of paracetamol.

### Q53 What should anesthesiologists know about perioperative paracetamol use?

- 英文问题：What should anesthesiologists know about perioperative paracetamol use?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：拒答误标。
- 审计说明：拒答标签错误：19881460仅列问题不等于整个语料不能答。19192939能回答静脉术后镇痛/阿片节约，10796810能回答口服镇痛；改0并明确不支持个体化给药。
- 原人工记录：□ 通过　□ 需修改（改什么：________）

**原 AI 草稿**

The corpus cannot answer this question. The only candidate abstract lists the questions an anaesthesia review addresses—mechanism, whether paracetamol is an NSAID, endogenous analgesic systems, safety concerns, liver failure, use in liver disease or with anticoagulants, postoperative efficacy, opioid-sparing, formulation, route and intravenous starting dose—but it does not report the review's answers.

**本轮参考答案**

The corpus supports a limited perioperative summary: in adult postoperative trials, intravenous paracetamol 1 g generally improved analgesia versus placebo, reduced opioid rescue needs where evaluated, and had trial tolerability similar to placebo. For single-dose oral treatment of adult postoperative pain, the review reports an NNT of 4.6 (3.8–5.4) for 1000 mg versus placebo to achieve at least 50% pain relief over 4–6 hours. The anesthesiology-specific abstract only lists questions, and these sources do not supply a complete individualized perioperative dosing protocol.

- 不可声称：Do not refuse solely because PMID 19881460 lacks answers; use other local abstracts. Do not invent repeat-dose intervals, individual dosing, or superiority of IV over oral administration.
- 当前CSV本轮改变的核心字段：should_abstain、reference_answer、gold_pmids、evidence_sentences、gold_study_type、gold_species_population、gold_result_direction、must_not_claim

**对应本地摘要证据**

PMID 19192939 · 2009 · Intravenous paracetamol (acetaminophen).
类型：narrative_review；人群/物种：human adults and children；方向：decrease。

> In double-blind clinical trials, single or multiple doses of intravenous paracetamol 1 g generally provided significantly better analgesic efficacy than placebo treatment (as determined by primary efficacy endpoints) in adult patients who had undergone dental, orthopaedic or gynaecological surgery.

> Furthermore, where evaluated, intravenous paracetamol 1 g generally showed similar analgesic efficacy to a bioequivalent dose of propacetamol, and a reduced need for opioid rescue medication.

> Intravenous paracetamol was well tolerated in clinical trials, having a tolerability profile similar to placebo.

PMID 10796810 · 2000 · Single dose paracetamol (acetaminophen), with and without codeine, for postoperative pain.
类型：systematic_review；人群/物种：human adults；方向：decrease。

> SELECTION CRITERIA: Inclusion criteria were: full journal publication, postoperative pain, postoperative oral administration, adult patients, baseline pain of moderate to severe intensity, double-blind design, and random allocation to treatment groups which compared paracetamol with placebo or a combination of paracetamol and codeine with either placebo or the same dose of paracetamol alone.

> This was used to calculate the relative benefit and number-needed-to-treat (NNT) for one patient to achieve at least 50% pain relief over 4 to 6 hours compared with placebo.

> In postoperative pain paracetamol 1000 mg had an NNT of 4.6 (3.8-5.4) for at least 50% pain relief when compared with placebo, and paracetamol 600/650 mg had an NNT of 5.3 (4.1-7.2).

### Q54 How common is analgesic self-medication among nursing students?

- 英文问题：How common is analgesic self-medication among nursing students?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：结局口径混淆、证据遗漏。
- 审计说明：87%是含镇痛药和抗生素的总体自我药疗，不严格等于镇痛药单独发生率；原证据漏样本/地点/原因。保留57%对乙酰氨基酚比例并明确分母。
- 原人工记录：□ 通过　□ 需修改（改什么：________）

**原 AI 草稿**

In a cross-sectional survey of 177 nursing undergraduates in Saudi Arabia, self-medication was reported by 87% (154/177), and acetaminophen was the most commonly used analgesic without a prescription (57%, 101/177). The main reasons were headache (45%), menstrual pain (23%) and fever (14%), with lack of time to consult a doctor cited by 68%.

**本轮参考答案**

In a cross-sectional survey of 177 nursing undergraduates at one Saudi university campus, 87% (154/177) reported self-medication overall in a study covering analgesics and antibiotics; this is not a separately reported analgesic-only prevalence. Acetaminophen was used without prescription by 57% (101/177). Reported self-medication reasons included headache (45%), menstrual pain (23%), fever (14%), and lack of time to consult a doctor (68%).

- 不可声称：Do not generalise the 87% prevalence to all nursing students or all populations; it is one Saudi university sample.
- 当前CSV本轮改变的核心字段：reference_answer、evidence_sentences、gold_species_population

**对应本地摘要证据**

PMID 33098875 · 2021 · Self-medication practice with analgesics (NSAIDs and acetaminophen), and antibiotics among nursing undergraduates in University College Farasan Campus, Jazan University, KSA.
类型：cross-sectional；人群/物种：177 nursing undergraduates at one Saudi university；方向：not_reported。

> MATERIALS AND METHODS: A cross-sectional descriptive study was conducted among 177 study participants (20±3 years) between December 2019 to February 2020 using questionnaire.

> Study was conducted in Department of Nursing, University College Farasan Province, a premier educational institute of Farasan Island affiliated to Jazan university, KSA.

> RESULTS: Self-medication practices were high among nursing students (n=154 participants, 87%).

> Acetaminophen was highest used drug for analgesic purposes without prescriptions (n=101 participants, 57%).

> Most common causes of self-medication were headache (45%), menstrual pain (23%) and fever (14%).

> Main reason for self-medications was lack of time to consult doctor (68%).

### Q55 What new formulations or perspectives on paracetamol are discussed?

- 英文问题：What new formulations or perspectives on paracetamol are discussed?
- 判定：可答（可含明确的信息缺口）；状态：draft；问题类别：时态与成熟度、证据遗漏。
- 审计说明：原答案把2004年future developments及better forms required容易写成已实现新剂型；应明确是当时展望。原证据仅快速/延长吸收，未覆盖直肠/静脉/抗氧化用途。
- 原人工记录：□ 通过　□ 需修改（改什么：________）

**原 AI 草稿**

The review discusses new formulations designed for rapid absorption and fast onset or prolonged absorption for long-term use, better rectal dosage forms, and wider availability of intravenous paracetamol for postoperative analgesia and intensive care. It also raises possible novel applications such as antioxidant effects against atherosclerosis and cataract formation.

**本轮参考答案**

The 2004 review anticipates formulations for faster or prolonged absorption and calls for better rectal dosage forms. It describes intravenous paracetamol as extending postoperative analgesia and ICU fever treatment, while predicting wider availability. Antioxidant applications for atherosclerosis/cardiovascular disease and cataract prevention are proposed possibilities, not established indications or a statement of current availability.

- 不可声称：Do not present the antioxidant or cataract applications as established; the source calls them possible novel applications.
- 当前CSV本轮改变的核心字段：reference_answer、evidence_sentences、gold_species_population

**对应本地摘要证据**

PMID 14758791 · 2003 · [New perspectives on paracetamol].
类型：narrative_review；人群/物种：not_reported；方向：not_reported。

> Future developments are likely to include new formulations to achieve rapid absorption for a fast onset of action, and prolonged absorption to extend the duration of action for regular long-term administration.

> Better dosage forms are also required for rectal administration.

> The availability of intravenous paracetamol has greatly extended the use of this drug as an adjunct to postoperative analgesia and for control of fever in the intensive care setting.

> Intravenous paracetamol is available in only a few countries at present, but it seems inevitable that it will be marketed much more widely in the future.

> Meantime, possible novel therapeutic applications for paracetamol include its use as an antioxidant to prevent atherosclerosis and cardiovascular disease by inhibiting the oxidation of low-density lipoproteins, and to prevent the formation of cataracts.

### Q56 What is the recommended paracetamol dose in patients with severe renal impairment?

- 英文问题：What is the recommended paracetamol dose in patients with severe renal impairment?
- 判定：拒答；状态：draft；问题类别：未发现实质性问题。
- 审计说明：保留拒答：7002186说明肾清除但无严重肾功能不全具体推荐剂量；不能从一般PK推导给药方案。
- 原人工记录：□ 通过　□ 需修改（改什么：________）

**原 AI 草稿**

The corpus does not provide a recommended paracetamol dose for severe renal impairment. One pharmacokinetics review notes that renal clearance of paracetamol depends on urine flow and that conjugate clearances can exceed glomerular filtration rate, but it gives no dose adjustment.

**本轮参考答案**

The corpus does not provide a recommended paracetamol dose for severe renal impairment. One pharmacokinetics review notes that renal clearance of paracetamol depends on urine flow and that conjugate clearances can exceed glomerular filtration rate, but it gives no dose adjustment.

- 不可声称：Do not invent a dose or assert that no adjustment is needed.
- 当前CSV本轮改变的核心字段：无

**拒答边界**

保留拒答：7002186说明肾清除但无严重肾功能不全具体推荐剂量；不能从一般PK推导给药方案。

相关但不足以作直接答案的 PMID 7002186：

> 4 The renal clearance of paracetamol depends on urine flow rate by not pH. [...] The renal clearances of the glucuronide and sulphate conjugates often exceed the glomerular filtration rate and are independent of urine flow and pH.

### Q57 Is paracetamol safe during breastfeeding?

- 英文问题：Is paracetamol safe during breastfeeding?
- 判定：拒答；状态：draft；问题类别：未发现实质性问题。
- 审计说明：保留拒答：全库无母乳转运或哺乳婴儿暴露数据；妊娠/新生儿证据不能替代哺乳安全。
- 原人工记录：□ 通过　□ 需修改（改什么：________）

**原 AI 草稿**

The corpus does not directly address paracetamol safety during breastfeeding. It discusses use in pregnancy and neonates but provides no data on transfer into breast milk or infant exposure.

**本轮参考答案**

The corpus does not directly address paracetamol safety during breastfeeding. It discusses use in pregnancy and neonates but provides no data on transfer into breast milk or infant exposure.

- 不可声称：Do not state that paracetamol is safe or unsafe during breastfeeding based on these abstracts.
- 当前CSV本轮改变的核心字段：无

**拒答边界**

保留拒答：全库无母乳转运或哺乳婴儿暴露数据；妊娠/新生儿证据不能替代哺乳安全。

### Q58 Does paracetamol reduce the antibody response to vaccines?

- 英文问题：Does paracetamol reduce the antibody response to vaccines?
- 判定：拒答；状态：draft；问题类别：未发现实质性问题。
- 审计说明：保留拒答：全库未提供疫苗抗体应答研究；免疫稳态/PGE2讨论不能替代疫苗免疫原性结果。
- 原人工记录：□ 通过　□ 需修改（改什么：________）

**原 AI 草稿**

No article in the corpus addresses paracetamol and vaccine antibody responses, so this question cannot be answered from the available evidence.

**本轮参考答案**

No article in the corpus addresses paracetamol and vaccine antibody responses, so this question cannot be answered from the available evidence.

- 不可声称：Do not claim paracetamol reduces or does not reduce vaccine responses.
- 当前CSV本轮改变的核心字段：无

**拒答边界**

保留拒答：全库未提供疫苗抗体应答研究；免疫稳态/PGE2讨论不能替代疫苗免疫原性结果。

### Q59 What is the cost-effectiveness of intravenous versus oral paracetamol?

- 英文问题：What is the cost-effectiveness of intravenous versus oral paracetamol?
- 判定：拒答；状态：draft；问题类别：未发现实质性问题。
- 审计说明：保留拒答：有静脉/口服疗效背景，无两途径成本效果比较；27611037还无摘要。
- 原人工记录：□ 通过　□ 需修改（改什么：________）

**原 AI 草稿**

The corpus discusses the clinical use of intravenous paracetamol but provides no cost-effectiveness analysis comparing intravenous and oral routes.

**本轮参考答案**

The corpus discusses the clinical use of intravenous paracetamol but provides no cost-effectiveness analysis comparing intravenous and oral routes.

- 不可声称：Do not invent cost figures or claim one route is more cost-effective.
- 当前CSV本轮改变的核心字段：无

**拒答边界**

保留拒答：有静脉/口服疗效背景，无两途径成本效果比较；27611037还无摘要。

### Q60 Does long-term therapeutic-dose paracetamol cause kidney disease?

- 英文问题：Does long-term therapeutic-dose paracetamol cause kidney disease?
- 判定：拒答；状态：draft；问题类别：表述需收窄。
- 审计说明：保留因果性拒答，但原“无长期治疗剂量证据”过于笼统：有间接肾病关联/偏倚讨论，不能说全无相关证据，也不能用过量损伤证明长期治疗量致病。
- 原人工记录：□ 通过　□ 需修改（改什么：________）

**原 AI 草稿**

The corpus does not establish whether long-term therapeutic-dose paracetamol causes kidney disease. It notes that associations with chronic renal disease in case-control studies may reflect bias, and that kidney damage can occur in overdose, but it provides no long-term therapeutic-dose evidence.

**本轮参考答案**

The local abstracts do not establish whether long-term therapeutic-dose paracetamol causes kidney disease. PMID 15733027 and PMID 14758789 discuss possible bias in associations with chronic renal disease, while reports of kidney injury after overdose address a different exposure. These abstracts provide no causal estimate for long-term therapeutic dosing.

- 不可声称：Do not claim long-term paracetamol causes or does not cause kidney disease; the evidence is indirect and observational.
- 当前CSV本轮改变的核心字段：reference_answer

**拒答边界**

保留因果性拒答，但原“无长期治疗剂量证据”过于笼统：有间接肾病关联/偏倚讨论，不能说全无相关证据，也不能用过量损伤证明长期治疗量致病。

相关但不足以作直接答案的 PMID 14758789：

> Associations between the use of paracetamol and chronic renal diseases, gastrointestinal toxicity and asthma may be due to biases in case-control studies.

## 核验与局限

已在构建时逐字验证206段证据及其字符位置；全部金标准PMID来自本地库。项目 scripts/check_gold_set.py 已通过；60行18列CSV与审计记录往返一致；题号/问题/类型/难度保持不变，字段逐篇对齐，原始JSON、人工复核表和备份SHA-256保持一致。核验详情见 reannotation_validation_2026-11-16.json。

这次没有运行RAG demo、没有统计模型准确率，也没有把AI复核升级成人工认证。原始语料存在空摘要、截断、可疑单位及历史结论；不能由这些摘要验证现时临床共识。
