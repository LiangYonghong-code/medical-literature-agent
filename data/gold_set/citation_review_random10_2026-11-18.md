# 文献 RAG 人工复核：随机 10 题

日期：2026-11-18。来源：历史 dev baseline，并非修复后重新生成的回答。
抽样方式：从无 parse_error 且非 insufficient_evidence 的 dev 输出中，用 PowerShell Get-Random 无放回抽取 10 题。未设置随机种子，以下固定题号保存本次抽样结果。未访问封存 test。
抽样池：29 题；顺序：Q18, Q37, Q22, Q29, Q03, Q53, Q07, Q54, Q41, Q28。这是可解析、非完全拒答回答的人工检查样本，不能据此估算整个系统的准确率。

## 标注说明

- 请先独立判断，不参考 gold 标注；本文件没有提供标准答案或 AI 预判。
- 逐条复制回答中的结论到标注表，每条选择：支持 / 部分支持 / 不支持 / 缺少引用；必要时添加行。
- 根据本地完整摘要判断支持关系。模型抽取的 evidence_sentence 是待检查内容，不能当作唯一真值。摘要未涉及的内容标为无法从摘要确认，不等于该结论在科学上必然错误。
- 检查人群、剂量、终点、因果强度、数值、限定条件及问题相关性。区分“缺少引用”与“有引用但不支持”。
- 原文来源包括回答中可识别的 PMID 及 evidence 中的 PMID；如回答没有引用，不要替模型补引用后算通过。
- 人工填写推荐 answer_status：answered / partially_answered / insufficient_evidence，并简述理由。
- 本文件中的模型回答是待评测材料，不是临床用药建议。

## 1. Q18

**问题：** What are the limitations of case-control studies linking paracetamol to liver injury?

**模型状态（待复核）：** partially_answered

### 模型回答（原样）

The reviewed literature does not systematically describe limitations of case-control studies linking paracetamol to liver injury; the only relevant statement notes that associations between paracetamol use and gastrointestinal toxicity, chronic renal disease, and asthma are very likely to reflect biases in some case-control studies, potentially because the perceived high tolerability of paracetamol in these disease states leads to its use and thus an apparent association (PMID: 15733027). No specific limitations of case-control studies for liver injury are detailed in the provided abstracts.

### 模型抽取的证据（待核查）

- PMID：15733027
- result：Associations between paracetamol use and gastrointestinal toxicity, chronic renal disease, and asthma are very likely to reflect biases in some case-control studies.
- evidence_sentence：However, associations between the use of paracetamol and gastrointestinal toxicity, as well as with chronic renal disease and asthma, are very likely to reflect biases in some case control studies.
- study_type：narrative_review；species_or_population：human；endpoint：gastrointestinal toxicity, chronic renal disease, asthma associations；result_direction：mixed

### 来源摘要（本地语料原文）

#### PMID 15733027

标题：Tolerability of paracetamol.

PubMed：https://pubmed.ncbi.nlm.nih.gov/15733027/

The excellent tolerability of therapeutic doses of paracetamol (acetaminophen) is a major factor in the very wide use of the drug. The major problem in the use of paracetamol is its hepatotoxicity after an overdose. Hepatotoxicity has also been reported after therapeutic doses, but critical analysis indicates that most patients with alleged toxicity from therapeutic doses have taken overdoses. Importantly, prospective studies indicate that therapeutic doses of paracetamol are an unlikely cause of hepatotoxicity in patients who ingest moderate to large amounts of alcohol. Controlled clinical trials have found that paracetamol is very well tolerated by the gastrointestinal tract. While variable results have been found in case control studies, most studies have shown no change or a small increase in the relative risk of perforations, ulcer or bleeding in the upper gastrointestinal tract. However, associations between the use of paracetamol and gastrointestinal toxicity, as well as with chronic renal disease and asthma, are very likely to reflect biases in some case control studies. In particular, such biases may be caused by the perceived high tolerability of paracetamol in these diseases. The consequent use of paracetamol in these diseases states then leads to an apparent association between paracetamol and the disease. Despite metabolism of paracetamol to reactive compounds, hypersensitivity reactions are rare, although urticaria occurs in occasional patients. Paracetamol appears to be well tolerated during pregnancy although prospective studies are required.

### 人工标注（请填写）

| 回答中的结论原句或片段 | 判定 | 对应 PMID 与原文依据 | 问题及修改建议 |
| --- | --- | --- | --- |
| 待填写 | 待填写 | 待填写 | 待填写 |

- 是否直接回答了问题：
- 建议 answer_status 及理由：
- 结构化字段是否存在错误（可选）：
- 标注人 / 日期：
- 复核状态：pending

## 2. Q37

**问题：** How should paracetamol be dosed in neonates and infants?

**模型状态（待复核）：** partially_answered

### 模型回答（原样）

Dosing should be adjusted for neonates and infants because paracetamol pharmacokinetics differ substantially from older children and adults (PMID: 11152028). Weight/size is the most relevant covariate of paracetamol pharmacokinetics in neonates, and proposed regimens contain higher doses than currently prescribed in the label for term neonates (PMID: 28720398). Plasma paracetamol concentration should be 10-20 mg/L to achieve antipyretic and analgesic effects (PMID: 11152028). Volume of distribution appears age-independent, but clearance is reduced in neonates and particularly in preterm babies (PMID: 11152028). Neonates and infants have an immature glucuronide conjugation system, while the sulphation pathway rate constant is larger than in older children and is the most important metabolic route (PMID: 11152028). Rectal absorption is slower and more erratic than oral, but rectal bioavailability is higher in the very young than in older patients (PMID: 11152028). Cumulative toxicity with repeated dosing has not been well addressed in infants, and neonates can form the reactive intermediate metabolite causing hepatocellular damage, particularly after multiple doses (PMID: 11152028).

### 模型抽取的证据（待核查）

- PMID：11152028
- result：Pharmacokinetics and pharmacodynamics differ substantially in neonates and infants from older children and adults, so dosing should be adjusted accordingly; plasma concentrations of 10-20 mg/L are targeted for antipyretic and analgesic effects.
- evidence_sentence：The pharmacokinetics and pharmacodynamics of paracetamol differ substantially in neonates and infants from those in older children and adults; hence, dosing should be adjusted accordingly.
- study_type：narrative_review；species_or_population：human neonates and infants；endpoint：pharmacokinetics, plasma concentration, bioavailability, metabolic pathways；result_direction：not_reported

- PMID：28720398
- result：Weight/size is the most relevant covariate of paracetamol pharmacokinetics in neonates, and proposed dosing regimens contain higher doses than currently prescribed in the label for term neonates.
- evidence_sentence：In neonates, weight/size is the most relevant covariate of paracetamol PK.
- study_type：narrative_review；species_or_population：human pregnant women and neonates；endpoint：pharmacokinetics, dosing regimens, analgesic efficacy, safety；result_direction：not_reported

### 来源摘要（本地语料原文）

#### PMID 11152028

标题：Treatment with paracetamol in infants.

PubMed：https://pubmed.ncbi.nlm.nih.gov/11152028/

BACKGROUND: Paracetamol (N-acetyl-p-amino-phenol) or acetaminophen has become the most widely used analgesic and antipyretic in children. However, there is a wide discrepancy between the extent to which paracetamol is used and the limited available pharmacological data in small infants. The purpose of this article is to present a review of the current literature regarding the use of paracetamol in neonates and infants with a particular emphasis on pharmacological issues.
METHODS: A MEDLINE search (up to March 2000) was conducted to identify relevant English-language publications using paracetamol, children, infants and neonates as search terms. Additional studies were identified from bibliographies of the reviewed literature.
RESULTS: Pharmacological studies on paracetamol in infants are few. Most studies have focused on the administration of one single paracetamol dose, and the problem of cumulative toxicity with repeated dosing has not been addressed. Plasma paracetamol concentration should be 10-20 mg ml(-1) to achieve antipyretic and analgesic effects. The bioavailability of the different formulations and routes of administration vary with age. Rectal absorption is slower and more erratic than the oral; however, in the very young, rectal bioavailability is higher than in older patients. Volume of distribution seems to be age-independent, whereas clearance is reduced in neonates and particularly in preterm babies. Neonates and infants are capable of forming the reactive intermediate metabolite that causes hepatocellular damage, particularly after multiple doses. They have an immature glucuronide conjugation system, but the rate constant for the sulphation metabolic pathway is larger than in older children, and this is the most important route of metabolism.
CONCLUSIONS: The pharmacokinetics and pharmacodynamics of paracetamol differ substantially in neonates and infants from those in older children and adults; hence, dosing should be adjusted accordingly.

#### PMID 28720398

标题：Perinatal and neonatal use of paracetamol for pain relief.

PubMed：https://pubmed.ncbi.nlm.nih.gov/28720398/

Paracetamol (acetaminophen) is the most widely used drug to treat pain or fever in pregnant women or neonates, but its pharmacokinetics (PK) and pharmacodynamics (PD) warrant a focused analysis. During pregnancy, there is an important increase in paracetamol clearance. Consequently, it is reasonable to anticipate that the analgesic effect of paracetamol will decrease faster, whereas higher doses may result in even higher oxidative toxic metabolites. Therefore, most peripartal PD data relate to multimodal analgesia strategies. In neonates, weight/size is the most relevant covariate of paracetamol PK. This resulted in proposed dosing regimens containing higher doses than currently prescribed in the label for term neonates. Using adequate dosing, paracetamol is a poor procedural analgesic, is effective for mild-to-moderate pain, and has morphine-sparing effects. Short-term safety has been well documented, and there is active research investigating the potential association between paracetamol exposure and atopy, fertility, and neurobehavior.

### 人工标注（请填写）

| 回答中的结论原句或片段 | 判定 | 对应 PMID 与原文依据 | 问题及修改建议 |
| --- | --- | --- | --- |
| 待填写 | 待填写 | 待填写 | 待填写 |

- 是否直接回答了问题：
- 建议 answer_status 及理由：
- 结构化字段是否存在错误（可选）：
- 标注人 / 日期：
- 复核状态：pending

## 3. Q22

**问题：** How does phenacetin relate to paracetamol toxicity?

**模型状态（待复核）：** partially_answered

### 模型回答（原样）

Phenacetin is a prodrug that is largely converted to paracetamol, so its therapeutic activity is partly attributable to paracetamol, but its characteristic toxicity (methaemoglobinaemia) is attributed to a different metabolite, p-phenetidine, rather than to paracetamol itself (PMID: 3552585). Historically, paracetamol was initially discarded in favour of phenacetin on the mistaken assumption that phenacetin was less toxic, although the opposite later proved true; phenacetin was withdrawn largely because of its role in analgesic nephropathy (PMID: 3552585). The available documents do not report that phenacetin itself directly potentiates or modifies paracetamol hepatotoxicity; the hepatotoxic mechanism described for paracetamol involves its reactive metabolite NAPQI exhausting glutathione after overdose, a pathway discussed independently of phenacetin (PMID: 3552585; PMID: 25429980). More recent historical analyses frame the paracetamol story as beginning with a false assumption that paracetamol is safer than phenacetin, and note that paracetamol's second-generation safety problems arise from unavoidable NAPQI formation causing acute liver failure, kidney damage and possible fetal/newborn developmental impairment (PMID: 25429980).

### 模型抽取的证据（待核查）

- PMID：3552585
- result：Phenacetin is largely metabolised to paracetamol, which may explain part of its analgesic activity, whereas its methaemoglobinaemia is attributed to p-phenetidine; phenacetin was largely abandoned because of analgesic nephropathy, and paracetamol hepatotoxicity arises from a reactive metabolite that exhausts glutathione after overdose.
- evidence_sentence：Since a major portion of a dose of phenacetin is rapidly metabolised to paracetamol, it seems possible that phenacetin owes some of its therapeutic activity to its main metabolite, paracetamol, whereas its most troublesome side effect (methaemoglobinaemia) is due to another metabolite, p-phenetidine.
- study_type：narrative_review；species_or_population：not_reported；endpoint：metabolism, therapeutic activity and adverse effects；result_direction：mixed

- PMID：3552585
- result：Paracetamol overdose exhausts glutathione stores, allowing accumulation of a reactive metabolite that covalently binds vital cell elements and can cause liver necrosis, treatable with glutathione precursors such as intravenous N-acetylcysteine if started within 10 hours.
- evidence_sentence：Overdoses of paracetamol exhaust glutathione stores, thus allowing the accumulation of this toxic metabolite which covalently binds with vital cell elements and can result in liver necrosis.
- study_type：narrative_review；species_or_population：not_reported；endpoint：hepatotoxicity mechanism；result_direction：increase

- PMID：25429980
- result：The history of paracetamol began with the false assumption that paracetamol is safer than phenacetin, followed by the phenacetin nephropathy side-effect epidemic, and second-generation problems from unavoidable NAPQI formation causing acute liver failure, kidney damage and impaired fetal/newborn development.
- evidence_sentence：The history of the discovery of paracetamol starts with an error (active against worms), continues with a false assumption (paracetamol is safer than phenacetin), describes the first side-effect 'epidemy' (phenacetin nephropathy, drug-induced interstitial nephritis) and ends with the discovery of second-generation problems due to the unavoidable production of a highly toxic metabolite of paracetamol N-acetyl-p-benzoquinone imine (NAPQI) that may cause not only ALF and kidney damage but also impaired development of the fetus and the newborn child.
- study_type：narrative_review；species_or_population：not_reported；endpoint：historical safety narrative and risk/benefit；result_direction：mixed

### 来源摘要（本地语料原文）

#### PMID 3552585

标题：Paracetamol and phenacetin.

PubMed：https://pubmed.ncbi.nlm.nih.gov/3552585/

Since their synthesis in the late 1800s paracetamol (acetaminophen) and phenacetin have followed divergent pathways with regard to their popularity as mild analgesic/antipyretic drugs. Initially, paracetamol was discarded in favour of phenacetin because the latter drug was supposedly less toxic. Today the opposite is true, and paracetamol, along with aspirin, has become one of the two most popular 'over-the-counter' non-narcotic analgesic agents. This marked increase in the wide approval attained by paracetamol has been accompanied by the virtual commercial demise of phenacetin because of its role, albeit somewhat circumstantial, in causing analgesic nephropathy. Both paracetamol and phenacetin are effective mild analgesics, suitable for treating mild to moderate pain, and their actions are broadly comparable with those of aspirin and related salicylates, although they do not appear to possess significant anti-inflammatory activity. Since a major portion of a dose of phenacetin is rapidly metabolised to paracetamol, it seems possible that phenacetin owes some of its therapeutic activity to its main metabolite, paracetamol, whereas its most troublesome side effect (methaemoglobinaemia) is due to another metabolite, p-phenetidine. The mechanism of action of paracetamol is poorly defined, although it has been speculated that it may selectively inhibit prostaglandin production in the central nervous system, which would account for its analgesic/antipyretic properties. The lack of any significant influence on peripheral cyclooxygenase would explain the absence of anti-inflammatory activity. At therapeutic doses paracetamol is well tolerated and produces fewer side effects than aspirin. The most frequently reported adverse effect associated with paracetamol is hepatotoxicity, which occurs after acute overdosage (usually doses greater than 10 to 15g are needed) and, very rarely, during long term treatment with doses at the higher levels of the therapeutic range. Paracetamol damages the liver through the formation of a highly reactive metabolite which is normally inactivated by conjugation with glutathione. Overdoses of paracetamol exhaust glutathione stores, thus allowing the accumulation of this toxic metabolite which covalently binds with vital cell elements and can result in liver necrosis. Glutathione precursors (notably intravenous N-acetylcysteine) have proved remarkably successful in treating paracetamol overdose, as long as treatment is initiated within 10 hours.(ABSTRACT TRUNCATED AT 400 WORDS)

#### PMID 25429980

标题：Acetaminophen/paracetamol: A history of errors, failures and false decisions.

PubMed：https://pubmed.ncbi.nlm.nih.gov/25429980/

Acetaminophen/paracetamol is the most widely used drug of the world. At the same time, it is probably one of the most dangerous compounds in medical use, causing hundreds of deaths in all industrialized countries due to acute liver failure (ALF). Publications of the last 130 years found in the usual databases were analyzed. Personal contacts existed to renowned researchers having contributed to the medical use of paracetamol and its precursors as H.U. Zollinger, S. Moeschlin, U. Dubach, J. Axelrod and others. Further information is found in earlier reviews by Eichengrün, Rodnan and Benedek, Sneader, Brune; comp. references. The history of the discovery of paracetamol starts with an error (active against worms), continues with a false assumption (paracetamol is safer than phenacetin), describes the first side-effect 'epidemy' (phenacetin nephropathy, drug-induced interstitial nephritis) and ends with the discovery of second-generation problems due to the unavoidable production of a highly toxic metabolite of paracetamol N-acetyl-p-benzoquinone imine (NAPQI) that may cause not only ALF and kidney damage but also impaired development of the fetus and the newborn child. It appears timely to reassess the risk/benefit ratio of this compound.

### 人工标注（请填写）

| 回答中的结论原句或片段 | 判定 | 对应 PMID 与原文依据 | 问题及修改建议 |
| --- | --- | --- | --- |
| 待填写 | 待填写 | 待填写 | 待填写 |

- 是否直接回答了问题：
- 建议 answer_status 及理由：
- 结构化字段是否存在错误（可选）：
- 标注人 / 日期：
- 复核状态：pending

## 4. Q29

**问题：** Is paracetamol use in pregnancy safe for the mother?

**模型状态（待复核）：** partially_answered

### 模型回答（原样）

Paracetamol is the most widely used drug to treat pain or fever in pregnant women, and no evidence was found that paracetamol or acetylcysteine are teratogenic in pregnancy (PMID: 1503665). Paracetamol appears to be well tolerated during pregnancy, although prospective studies are required to confirm this (PMID: 15733027). However, pregnancy substantially increases paracetamol clearance, so the analgesic effect may decrease faster, while higher doses may produce even higher oxidative toxic metabolites; therefore most peripartal pharmacodynamic data relate to multimodal analgesia strategies (PMID: 28720398). In addition, accumulating epidemiological evidence raises concerns about offspring neurodevelopment, with relative risks for ADHD and autism spectrum disorder increasing by about 25% after intrauterine exposure, although these data cannot fully account for unmeasured confounders such as indication and genetic transmission (PMID: 34681816). Overall, short-term maternal tolerability appears acceptable, but data are limited and largely observational.

### 模型抽取的证据（待核查）

- PMID：15733027
- result：Paracetamol appears to be well tolerated during pregnancy, but prospective studies are still required.
- evidence_sentence：Paracetamol appears to be well tolerated during pregnancy although prospective studies are required.
- study_type：narrative_review；species_or_population：human (including pregnant women)；endpoint：maternal tolerability during pregnancy；result_direction：no_difference

- PMID：1503665
- result：No evidence was found that paracetamol or acetylcysteine are teratogenic in pregnancy.
- evidence_sentence：There is no evidence that paracetamol or acetylcysteine are teratogenic in pregnancy.
- study_type：narrative_review；species_or_population：human (including pregnant women with overdose)；endpoint：teratogenicity and pregnancy outcomes；result_direction：no_difference

- PMID：28720398
- result：Pregnancy importantly increases paracetamol clearance, so analgesic effect may wane faster and higher doses may yield higher oxidative toxic metabolites.
- evidence_sentence：During pregnancy, there is an important increase in paracetamol clearance.
- study_type：narrative_review；species_or_population：pregnant women and neonates；endpoint：pharmacokinetics and pharmacodynamics during pregnancy；result_direction：increase

- PMID：34681816
- result：Epidemiological studies suggest relative risks for ADHD and autism spectrum disorder increase by an average of about 25% after intrauterine paracetamol exposure, though confounding cannot be fully excluded.
- evidence_sentence：A growing number of epidemiological studies suggests that relative risks for these disorders increase by an average of about 25% following intrauterine paracetamol exposure.
- study_type：narrative_review；species_or_population：pregnant women and offspring; rats and mice；endpoint：ADHD and autism spectrum disorder in offspring；result_direction：increase

### 来源摘要（本地语料原文）

#### PMID 15733027

标题：Tolerability of paracetamol.

PubMed：https://pubmed.ncbi.nlm.nih.gov/15733027/

The excellent tolerability of therapeutic doses of paracetamol (acetaminophen) is a major factor in the very wide use of the drug. The major problem in the use of paracetamol is its hepatotoxicity after an overdose. Hepatotoxicity has also been reported after therapeutic doses, but critical analysis indicates that most patients with alleged toxicity from therapeutic doses have taken overdoses. Importantly, prospective studies indicate that therapeutic doses of paracetamol are an unlikely cause of hepatotoxicity in patients who ingest moderate to large amounts of alcohol. Controlled clinical trials have found that paracetamol is very well tolerated by the gastrointestinal tract. While variable results have been found in case control studies, most studies have shown no change or a small increase in the relative risk of perforations, ulcer or bleeding in the upper gastrointestinal tract. However, associations between the use of paracetamol and gastrointestinal toxicity, as well as with chronic renal disease and asthma, are very likely to reflect biases in some case control studies. In particular, such biases may be caused by the perceived high tolerability of paracetamol in these diseases. The consequent use of paracetamol in these diseases states then leads to an apparent association between paracetamol and the disease. Despite metabolism of paracetamol to reactive compounds, hypersensitivity reactions are rare, although urticaria occurs in occasional patients. Paracetamol appears to be well tolerated during pregnancy although prospective studies are required.

#### PMID 1503665

标题：Recent developments in the management of paracetamol (acetaminophen) poisoning.

PubMed：https://pubmed.ncbi.nlm.nih.gov/1503665/

Paracetamol (acetaminophen) poisoning accounts for almost a third of admissions to our district poisons unit, and is the commonest cause of death in such patients. Antidotal treatment may be effective up to 10h after overdose with oral methionine or up to 24h with acetylcysteine (not 15h as previously suggested for the latter). Patients taking paracetamol overdose while also receiving drugs which induce hepatic enzymes are more susceptible to liver damage, and antidotal treatment may be necessary at lower plasma paracetamol concentrations (50% of the normal treatment line). As survival following liver transplantation is now increasing, it is important to identify early prognostic indicators in fulminant hepatic failure, so that those patients with a high chance of fatal outcome can be considered for transplantation. Useful indicators are the presence of acidosis, marked prolongation of prothrombin time or a continued rise in prothrombin time on day 4 after the overdose. There is no evidence that paracetamol or acetylcysteine are teratogenic in pregnancy. Delays in administering acetylcysteine after paracetamol poisoning in pregnancy have been shown to increase the risk of spontaneous abortion and fetal death. Thus, acetylcysteine should be started as early as possible where treatment is indicated.

#### PMID 28720398

标题：Perinatal and neonatal use of paracetamol for pain relief.

PubMed：https://pubmed.ncbi.nlm.nih.gov/28720398/

Paracetamol (acetaminophen) is the most widely used drug to treat pain or fever in pregnant women or neonates, but its pharmacokinetics (PK) and pharmacodynamics (PD) warrant a focused analysis. During pregnancy, there is an important increase in paracetamol clearance. Consequently, it is reasonable to anticipate that the analgesic effect of paracetamol will decrease faster, whereas higher doses may result in even higher oxidative toxic metabolites. Therefore, most peripartal PD data relate to multimodal analgesia strategies. In neonates, weight/size is the most relevant covariate of paracetamol PK. This resulted in proposed dosing regimens containing higher doses than currently prescribed in the label for term neonates. Using adequate dosing, paracetamol is a poor procedural analgesic, is effective for mild-to-moderate pain, and has morphine-sparing effects. Short-term safety has been well documented, and there is active research investigating the potential association between paracetamol exposure and atopy, fertility, and neurobehavior.

#### PMID 34681816

标题：Paracetamol (Acetaminophen) and the Developing Brain.

PubMed：https://pubmed.ncbi.nlm.nih.gov/34681816/

Paracetamol is commonly used to treat fever and pain in pregnant women, but there are growing concerns that this may cause attention deficit hyperactivity disorder and autism spectrum disorder in the offspring. A growing number of epidemiological studies suggests that relative risks for these disorders increase by an average of about 25% following intrauterine paracetamol exposure. The data analyzed point to a dose-effect relationship but cannot fully account for unmeasured confounders, notably indication and genetic transmission. Only few experimental investigations have addressed this issue. Altered behavior has been demonstrated in offspring of paracetamol-gavaged pregnant rats, and paracetamol given at or prior to day 10 of life to newborn mice resulted in altered locomotor activity in response to a novel home environment in adulthood and blunted the analgesic effect of paracetamol given to adult animals. The molecular mechanisms that might mediate these effects are unknown. Paracetamol has diverse pharmacologic actions. It reduces prostaglandin formation via competitive inhibition of the peroxidase moiety of prostaglandin H2 synthase, while its metabolite

### 人工标注（请填写）

| 回答中的结论原句或片段 | 判定 | 对应 PMID 与原文依据 | 问题及修改建议 |
| --- | --- | --- | --- |
| 待填写 | 待填写 | 待填写 | 待填写 |

- 是否直接回答了问题：
- 建议 answer_status 及理由：
- 结构化字段是否存在错误（可选）：
- 标注人 / 日期：
- 复核状态：pending

## 5. Q03

**问题：** What is the evidence that acetylcysteine reduces mortality in paracetamol overdose?

**模型状态（待复核）：** partially_answered

### 模型回答（原样）

The strongest direct evidence comes from a Cochrane systematic review of randomised clinical trials, which reported that one small trial found acetylcysteine may reduce mortality in people with fulminant hepatic failure (Peto OR 0.29, 95% CI 0.09 to 0.94), although this was low-quality evidence and the trial analyses generally lacked power (PMID: 29473717). The same review concluded that current worldwide management with intravenous or oral acetylcysteine is based mainly on observational studies, whose results suggest acetylcysteine treatment decreases morbidity and mortality, but that further randomised trials are needed (PMID: 29473717). A narrative review notes that patients presenting late still have no effective treatment apart from liver transplantation, implying limited established mortality benefit in that group (PMID: 37683599). An earlier review emphasised that antidotal treatment may be effective up to 24 h after overdose with acetylcysteine (not 15 h as previously suggested) (PMID: 1503665), while another review stated acetylcysteine therapy should be initiated not later than 15 hours after paracetamol intake, with antitoxic effect observed even when started 24-36 hours after intake (PMID: 7753607). Overall, the evidence that acetylcysteine reduces mortality is limited and largely indirect, resting on a single small randomised trial in fulminant hepatic failure, observational data, and timing-dependent antidotal efficacy rather than large mortality-powered randomised trials (PMID: 29473717).

### 模型抽取的证据（待核查）

- PMID：29473717
- result：One small trial found acetylcysteine may reduce mortality in fulminant hepatic failure (Peto OR 0.29, 95% CI 0.09 to 0.94), but evidence quality was low.
- evidence_sentence：One small trial (low quality evidence) found that acetylcysteine may reduce mortality in people with fulminant hepatic failure (Peto OR 0.29, 95% CI 0.09 to 0.94).
- study_type：systematic_review；species_or_population：human adults；endpoint：mortality in fulminant hepatic failure；result_direction：decrease

- PMID：29473717
- result：Observational studies suggest acetylcysteine decreases morbidity and mortality, but randomised evidence is needed.
- evidence_sentence：Results from these observational studies indicate that treatment with acetylcysteine seems to result in a decrease in morbidity and mortality, However, further evidence from randomised clinical trials comparing different treatments are needed.
- study_type：systematic_review；species_or_population：human adults；endpoint：morbidity and mortality；result_direction：decrease

- PMID：1503665
- result：Antidotal treatment may be effective up to 10 h after overdose with oral methionine or up to 24 h with acetylcysteine.
- evidence_sentence：Antidotal treatment may be effective up to 10h after overdose with oral methionine or up to 24h with acetylcysteine (not 15h as previously suggested for the latter).
- study_type：narrative_review；species_or_population：not_reported；endpoint：antidotal treatment window；result_direction：not_reported

- PMID：7753607
- result：N-acetylcysteine therapy should be started not later than 15 hours after intake, with antitoxic effect observed even at 24-36 hours.
- evidence_sentence：N-acetylcysteine therapy should be initiated not later than 15 hours after paracetamol intake. Moreover, the antitoxic effect has been observed even when N-acetylcysteine therapy is initiated 24-36 hours after presumed paracetamol intake.
- study_type：narrative_review；species_or_population：not_reported；endpoint：antitoxic effect timing；result_direction：not_reported

- PMID：37683599
- result：Apart from liver transplantation, there is still no effective treatment for patients who present late.
- evidence_sentence：It is 50 years since the first effective treatment for paracetamol poisoning and, apart from liver transplantation, there is still no effective treatment for patients who present late.
- study_type：narrative_review；species_or_population：not_reported；endpoint：treatment of late presenters；result_direction：not_reported

### 来源摘要（本地语料原文）

#### PMID 29473717

标题：Interventions for paracetamol (acetaminophen) overdose.

PubMed：https://pubmed.ncbi.nlm.nih.gov/29473717/

BACKGROUND: Paracetamol (acetaminophen) is the most widely used non-prescription analgesic in the world. Paracetamol is commonly taken in overdose either deliberately or unintentionally. In high-income countries, paracetamol toxicity is a common cause of acute liver injury. There are various interventions to treat paracetamol poisoning, depending on the clinical status of the person. These interventions include inhibiting the absorption of paracetamol from the gastrointestinal tract (decontamination), removal of paracetamol from the vascular system, and antidotes to prevent the formation of, or to detoxify, metabolites.
OBJECTIVES: To assess the benefits and harms of interventions for paracetamol overdosage irrespective of the cause of the overdose.
SEARCH METHODS: We searched The Cochrane Hepato-Biliary Group Controlled Trials Register (January 2017), CENTRAL (2016, Issue 11), MEDLINE (1946 to January 2017), Embase (1974 to January 2017), and Science Citation Index Expanded (1900 to January 2017). We also searched the World Health Organization International Clinical Trials Registry Platform and ClinicalTrials.gov database (US National Institute of Health) for any ongoing or completed trials (January 2017). We examined the reference lists of relevant papers identified by the search and other published reviews.
SELECTION CRITERIA: Randomised clinical trials assessing benefits and harms of interventions in people who have ingested a paracetamol overdose. The interventions could have been gastric lavage, ipecacuanha, or activated charcoal, or various extracorporeal treatments, or antidotes. The interventions could have been compared with placebo, no intervention, or to each other in differing regimens.
DATA COLLECTION AND ANALYSIS: Two review authors independently extracted data from the included trials. We used fixed-effect and random-effects Peto odds ratios (OR) with 95% confidence intervals (CI) for analysis of the review outcomes. We used the Cochrane 'Risk of bias' tool to assess the risks of bias (i.e. systematic errors leading to overestimation of benefits and underestimation of harms). We used Trial Sequential Analysis to control risks of random errors (i.e. play of chance) and GRADE to assess the quality of the evidence and constructed 'Summary of findings' tables using GRADE software.
MAIN RESULTS: We identified 11 randomised clinical trials (of which one acetylcysteine trial was abandoned due to low numbers recruited), assessing several different interventions in 700 participants. The variety of interventions studied included decontamination, extracorporeal measures, and antidotes to detoxify paracetamol's toxic metabolite; which included methionine, cysteamine, dimercaprol, or acetylcysteine. There were no randomised clinical trials of agents that inhibit cytochrome P-450 to decrease the activation of the toxic metabolite N-acetyl-p-benzoquinone imine.Of the 11 trials, only two had two common outcomes, and hence, we could only meta-analyse two comparisons. Each of the remaining comparisons included outcome data from one trial only and hence their results are presented as described in the trials. All trial analyses lack power to access efficacy. Furthermore, all the trials were at high risk of bias. Accordingly, the quality of evidence was low or very low for all comparisons. Interventions that prevent absorption, such as gastric lavage, ipecacuanha, or activated charcoal were compared with placebo or no intervention and with each other in one four-armed randomised clinical trial involving 60 participants with an uncertain randomisation procedure and hence very low quality. The trial presented results on lowering plasma paracetamol levels. Activated charcoal seemed to reduce the absorption of paracetamol, but the clinical benefits were unclear. Activated charcoal seemed to have the best risk:benefit ratio among gastric lavage, ipecacuanha, or supportive treatment if given within four hours of ingestion. There seemed to be no difference between gastric lavage and ipecacuanha, but gastric lavage and ipecacuanha seemed more effective than no treatment (very low quality of evidence). Extracorporeal interventions included charcoal haemoperfusion compared with conventional treatment (supportive care including gastric lavage, intravenous fluids, and fresh frozen plasma) in one trial with 16 participants. The mean cumulative amount of paracetamol removed was 1.4 g. One participant from the haemoperfusion group who had ingested 135 g of paracetamol, died. There were no deaths in the conventional treatment group. Accordingly, we found no benefit of charcoal haemoperfusion (very low quality of evidence). Acetylcysteine appeared superior to placebo and had fewer adverse effects when compared with dimercaprol or cysteamine. Acetylcysteine superiority to methionine was unproven. One small trial (low quality evidence) found that acetylcysteine may reduce mortality in people with fulminant hepatic failure (Peto OR 0.29, 95% CI 0.09 to 0.94). The most recent randomised clinical trials studied different acetylcysteine regimens, with the primary outcome being adverse events. It was unclear which acetylcysteine treatment protocol offered the best efficacy, as most trials were underpowered to look at this outcome. One trial showed that a modified 12-hour acetylcysteine regimen with a two-hour acetylcysteine 100 mg/kg bodyweight loading dose was associated with significantly fewer adverse reactions compared with the traditional three-bag 20.25-hour regimen (low quality of evidence). All Trial Sequential Analyses showed lack of sufficient power. Children were not included in the majority of trials. Hence, the evidence pertains only to adults.
AUTHORS' CONCLUSIONS: These results highlight the paucity of randomised clinical trials comparing different interventions for paracetamol overdose and their routes of administration and the low or very low level quality of the evidence that is available. Evidence from a single trial found activated charcoal seemed the best choice to reduce absorption of paracetamol. Acetylcysteine should be given to people at risk of toxicity including people presenting with liver failure. Further randomised clinical trials with low risk of bias and adequate number of participants are required to determine which regimen results in the fewest adverse effects with the best efficacy. Current management of paracetamol poisoning worldwide involves the administration of intravenous or oral acetylcysteine which is based mainly on observational studies. Results from these observational studies indicate that treatment with acetylcysteine seems to result in a decrease in morbidity and mortality, However, further evidence from randomised clinical trials comparing different treatments are needed.

#### PMID 1503665

标题：Recent developments in the management of paracetamol (acetaminophen) poisoning.

PubMed：https://pubmed.ncbi.nlm.nih.gov/1503665/

Paracetamol (acetaminophen) poisoning accounts for almost a third of admissions to our district poisons unit, and is the commonest cause of death in such patients. Antidotal treatment may be effective up to 10h after overdose with oral methionine or up to 24h with acetylcysteine (not 15h as previously suggested for the latter). Patients taking paracetamol overdose while also receiving drugs which induce hepatic enzymes are more susceptible to liver damage, and antidotal treatment may be necessary at lower plasma paracetamol concentrations (50% of the normal treatment line). As survival following liver transplantation is now increasing, it is important to identify early prognostic indicators in fulminant hepatic failure, so that those patients with a high chance of fatal outcome can be considered for transplantation. Useful indicators are the presence of acidosis, marked prolongation of prothrombin time or a continued rise in prothrombin time on day 4 after the overdose. There is no evidence that paracetamol or acetylcysteine are teratogenic in pregnancy. Delays in administering acetylcysteine after paracetamol poisoning in pregnancy have been shown to increase the risk of spontaneous abortion and fetal death. Thus, acetylcysteine should be started as early as possible where treatment is indicated.

#### PMID 7753607

标题：[Paracetamol poisoning].

PubMed：https://pubmed.ncbi.nlm.nih.gov/7753607/

Administration of paracetamol (acetaminophen) has analgetic and antipyretic effect. After trauma paracetamol has an anti-inflammatory activity. It was presumed that paracetamol in therapeutic doses had fewer and more acceptable side-effects than other analgetic drugs such as acetylsalicylic acid and NSAID-drugs. However, in toxic concentrations, paracetamol is more life-threatening. The toxic effects of paracetamol most often occur in the liver and kidneys. Phosphate and lactate turn-over can also be impaired. Paracetamol poisoning can induce temporary liver disfunction or even irreversible liver failure with liver transplantation as the only therapeutic possibility. Chronic alcoholics are especially at risk, as liver damage may occur following paracetamol even in recommended doses. When intoxication with paracetamol is presumed, administration of N-acetylcysteine is vital. N-acetylcysteine therapy should be initiated not later than 15 hours after paracetamol intake. Moreover, the antitoxic effect has been observed even when N-acetylcysteine therapy is initiated 24-36 hours after presumed paracetamol intake. Measures of preventing further absorption of paracetamol from the gastrointestinal tract should be taken. Activated charcoal should be given if less than two hours have passed since paracetamol intake. Between two and four hours following paracetamol intake gastric lavage should be performed. During the last 10 years the incidence of paracetamol self-poisoning has increased, but death following paracetamol poisoning is relatively constant at around nine per year in Denmark. It is suggested that the incidence of serious cases of paracetamol poisoning could be reduced by simple measures. Special attention should be paid to the risk-group of chronic alcoholics.

#### PMID 37683599

标题：Paracetamol (acetaminophen) poisoning: The early years.

PubMed：https://pubmed.ncbi.nlm.nih.gov/37683599/

Paracetamol (acetaminophen) was marketed in the 1950s as a nonprescription analgesic/antipyretic without any preclinical toxicity studies. It became used increasingly for self-poisoning, particularly in the UK and was belatedly found to cause acute liver damage, which could be fatal. Management of poisoned patients was difficult as maximum abnormalities of liver function were delayed for 3 days or more after an overdose. There was no treatment and the mechanism of hepatotoxicity was not known. The paracetamol half-life was prolonged with liver damage occurring when it exceeded 4 h and the Rumack-Matthew nomogram was an important advance that allowed stratification of patients into separate zones of risk. It is used to guide prognosis and treatment and its predictive value could be increased by combining it with the paracetamol half-life. The problems of a sheep farmer in Australia in the early 1970s led to the discovery of the mechanism of paracetamol hepatotoxicity, and the first effective treatment of overdosage with intravenous (IV) cysteamine. This had unpleasant side effects and administration was difficult. N-acetylcysteine soon became the treatment of choice for paracetamol overdose and given early it was very effective when administered either IV or orally. N-acetylcysteine could cause anaphylactoid reactions, particularly early during IV administration when the concentrations were highest. Simpler and shorter regimes with slower initial rates of infusion have now been introduced with a reduced incidence of these adverse effects. In addition, there has been a move to use larger doses of N-acetylcysteine given over longer periods for patients who are more severely poisoned and those with risk factors. There has been much interest recently in the search for novel biomarkers such as microRNAs, procalcitonin and cyclophilin that promise to have greater specificity and sensitivity than transaminases. Paracetamol-protein adducts predict hepatotoxicity and are specific biomarkers of toxic paracetamol metabolite exposure. Another approach would be measurement of the plasma levels of cysteine and inorganic sulfate. It is 50 years since the first effective treatment for paracetamol poisoning and, apart from liver transplantation, there is still no effective treatment for patients who present late.

### 人工标注（请填写）

| 回答中的结论原句或片段 | 判定 | 对应 PMID 与原文依据 | 问题及修改建议 |
| --- | --- | --- | --- |
| 待填写 | 待填写 | 待填写 | 待填写 |

- 是否直接回答了问题：
- 建议 answer_status 及理由：
- 结构化字段是否存在错误（可选）：
- 标注人 / 日期：
- 复核状态：pending

## 6. Q53

**问题：** What should anesthesiologists know about perioperative paracetamol use?

**模型状态（待复核）：** partially_answered

### 模型回答（原样）

Paracetamol is widely used for acute and chronic pain management, and this review was specifically designed to answer anesthesiologists' common questions about it, including its mechanism, whether it is an NSAID, which endogenous analgesic systems it influences, concerns about its use, paracetamol-induced liver failure, safety in liver disease or with anticoagulants, efficacy for postoperative pain, opioid-sparing effects, optimal formulation, route of administration, and relevant blood/CSF concentrations and starting intravenous dose (PMID: 19881460). For postoperative pain, a single 1000 mg oral dose of paracetamol has an NNT of 4.6 (3.8-5.4) versus placebo for at least 50% pain relief over 4-6 hours, and 600/650 mg has an NNT of 5.3 (4.1-7.2), indicating it is an effective analgesic with a low incidence of adverse effects (PMID: 10796810). Adding codeine 60 mg to paracetamol 600/650 mg improves analgesia (NNT 3.6, 2.9-4.5 versus placebo), and compared with the same dose of paracetamol alone the combination has an NNT of 7.7 (5.1-17), but may increase drowsiness (NNH 11, 7.5-0) and dizziness (NNH 27, 15-164) without a significant difference in nausea/vomiting (PMID: 10796810). The precise mechanism of paracetamol's analgesic action remains largely unknown; no single mechanism has been definitively shown to account for its analgesic activity, and this knowledge gap affects optimal clinical use and drug discovery (PMID: 21054454). The available review on paracetamol in intensive care (intravenous, oral, or not at all) provides no abstract content in the supplied material, so its specific findings cannot be summarized here (PMID: 27611037).

### 模型抽取的证据（待核查）

- PMID：19881460
- result：Review framed to answer anesthesiologists' common questions about paracetamol, including postoperative efficacy, opioid-sparing effects, formulation, route, and intravenous starting dose.
- evidence_sentence：The purpose of this review is to give anesthesiologists answers to some of the most common questions about paracetamol, specifically the following questions.
- study_type：narrative_review；species_or_population：not_reported；endpoint：clinical questions relevant to anesthesiologists (mechanism, safety, postoperative efficacy, opioid-sparing, formulation, route, dosing)；result_direction：not_reported

- PMID：10796810
- result：Paracetamol 1000 mg had an NNT of 4.6 (3.8-5.4) and 600/650 mg an NNT of 5.3 (4.1-7.2) versus placebo for at least 50% pain relief; adding codeine 60 mg gave an NNT of 3.6 (2.9-4.5) versus placebo, with increased drowsiness and dizziness.
- evidence_sentence：In postoperative pain paracetamol 1000 mg had an NNT of 4.6 (3.8-5.4) for at least 50% pain relief when compared with placebo, and paracetamol 600/650 mg had an NNT of 5.3 (4.1-7.2).
- study_type：systematic_review；species_or_population：human adults with moderate to severe postoperative pain；endpoint：at least 50% pain relief; adverse effects；result_direction：decrease

- PMID：21054454
- result：No single mechanism has been definitively shown to account for paracetamol's analgesic activity.
- evidence_sentence：No one mechanism has been definitively shown to account for its analgesic activity.
- study_type：narrative_review；species_or_population：not_reported；endpoint：mechanism of analgesic action；result_direction：not_reported

### 来源摘要（本地语料原文）

#### PMID 19881460

标题：What anesthesiologists should know about paracetamol (acetaminophen).

PubMed：https://pubmed.ncbi.nlm.nih.gov/19881460/

Paracetamol is widely used in the management of acute and chronic pain. The purpose of this review is to give anesthesiologists answers to some of the most common questions about paracetamol, specifically the following questions. What is the mechanism of action of paracetamol? Is paracetamol a NSAID? Which endogenous analgesic systems are influenced by paracetamol? Are the perceived concerns about paracetamol use real? What new research is there into paracetamol-induced liver failure? Is paracetamol safe for use by patients with liver disease or those taking anticoagulants? How effective is paracetamol for the management of postoperative pain? Does paracetamol have any opioid-sparing effects? Which formula has the best analgesic efficacy? Which route of administration has the better pharmacokinetic profile? Is the concentration of paracetamol in blood or cerebrospinal fluid relevant to the analgesic effect? Which starting dose should be administrated in intravenous infusion?

#### PMID 10796810

标题：Single dose paracetamol (acetaminophen), with and without codeine, for postoperative pain.

PubMed：https://pubmed.ncbi.nlm.nih.gov/10796810/

BACKGROUND: Patient surveys have shown that postoperative pain is often not managed well, and there is a need to assess the efficacy and safety of commonly used analgesics as newer treatments become available. Paracetamol (acetaminophen) is an important non-opiate analgesic, commonly prescribed, as well as being available for retail sale. This review seeks to examine the efficacy of paracetamol alone and in combination with codeine, and also considers adverse effects.
OBJECTIVES: To assess the analgesic efficacy and adverse effects of a single dose of oral paracetamol (acetaminophen) alone and in combination with codeine for moderate to severe postoperative pain.
SEARCH STRATEGY: Published trials were identified from: Medline (1966 to May 1996), Embase (1980 to 1996), Cochrane Library (Issue 2 1996) and the Oxford Pain Relief Database (1950 to 1994). Additional trials were identified from reference lists of retrieved studies. Date of most recent searches: July 1998.
SELECTION CRITERIA: Inclusion criteria were: full journal publication, postoperative pain, postoperative oral administration, adult patients, baseline pain of moderate to severe intensity, double-blind design, and random allocation to treatment groups which compared paracetamol with placebo or a combination of paracetamol and codeine with either placebo or the same dose of paracetamol alone.
DATA COLLECTION AND ANALYSIS: Data were extracted by two independent reviewers, and trials were quality scored. Summed pain intensity and pain relief data were extracted and converted into dichotomous information to yield the number of patients with at least 50% pain relief. This was used to calculate the relative benefit and number-needed-to-treat (NNT) for one patient to achieve at least 50% pain relief over 4 to 6 hours compared with placebo. Adverse effects were used to calculate relative risk and number-needed-to-harm (NNH).
MAIN RESULTS: We found 40 trials of paracetamol against placebo (4171 patients), 22 trials of paracetamol plus codeine against placebo (1407 patients) and 12 trials of paracetamol plus codeine against the same dose of paracetamol (794 patients). In postoperative pain paracetamol 1000 mg had an NNT of 4.6 (3.8-5.4) for at least 50% pain relief when compared with placebo, and paracetamol 600/650 mg had an NNT of 5.3 (4.1-7.2). Paracetamol 600/650 mg plus codeine 60 mg had an NNT of 3. 6 (2.9-4.5). Comparing paracetamol plus codeine 60 mg with the same dose of paracetamol alone gave an NNT of 7.7 (5.1-17) for at least 50% pain relief. Adverse effects: Relative risk estimates for paracetamol 600/650 mg plus codeine 60 mg versus placebo showed a significant difference for 'drowsiness'/somnolence (NNH 11 (7.5- 0)) and dizziness (NNH 27 (15-164)) but no significant difference for nausea/vomiting.
REVIEWER'S CONCLUSIONS: Paracetamol is an effective analgesic with a low incidence of adverse effects. The addition of codeine 60 mg to paracetamol produces additional pain relief even in single oral doses, but may be accompanied by an increase in drowsiness and dizziness.

#### PMID 21054454

标题：What do we (not) know about how paracetamol (acetaminophen) works?

PubMed：https://pubmed.ncbi.nlm.nih.gov/21054454/

WHAT IS KNOWN AND BACKGROUND: Although paracetamol (acetaminophen), N-(4-Hydroxyphenyl)acetamide, is one of the world's most widely used analgesics, the mechanism by which it produces its analgesic effect is largely unknown. This lack is relevant because: (i) optimal pain treatment matches the analgesic mechanism to the (patho)physiology of the pain and (ii) modern drug discovery relies on an appropriate screening assay.
OBJECTIVE: To review the clinical profile and preclinical studies of paracetamol as means of gaining insight into its mechanism of analgesic action.
METHODS: A literature search was conducted of clinical and preclinical literature and the information obtained was organized and reviewed from the perspective of its contribution to an understanding of the mechanism of analgesic action of paracetamol.
RESULTS: Paracetamol's broad spectrum of analgesic and other pharmacological actions is presented, along with its multiple postulated mechanism(s) of action. No one mechanism has been definitively shown to account for its analgesic activity.
WHAT IS NEW AND CONCLUSION: Further research is needed to uncover the mechanism of analgesic action of paracetamol. The lack of this knowledge affects optimal clinical use and impedes drug discovery efforts.

#### PMID 27611037

标题：Paracetamol in intensive care - intravenous, oral or not at all?

PubMed：https://pubmed.ncbi.nlm.nih.gov/27611037/

【本地没有摘要内容，请勿根据标题推断研究结果。】

### 人工标注（请填写）

| 回答中的结论原句或片段 | 判定 | 对应 PMID 与原文依据 | 问题及修改建议 |
| --- | --- | --- | --- |
| 待填写 | 待填写 | 待填写 | 待填写 |

- 是否直接回答了问题：
- 建议 answer_status 及理由：
- 结构化字段是否存在错误（可选）：
- 标注人 / 日期：
- 复核状态：pending

## 7. Q07

**问题：** What cardiac effects have been reported after paracetamol overdose, and how strong is the evidence?

**模型状态（待复核）：** partially_answered

### 模型回答（原样）

Reported cardiac effects after paracetamol overdose include myocardial infarction, heart dysfunction and failure, cardiac arrhythmias, pericarditis, heart cell necrosis, and sudden cardiac death (PMID: 31713183). However, the evidence for direct injury to cardiac tissue is weak, and cardiotoxicity is considered rare relative to the number of patients with paracetamol poisoning (PMID: 31713183). The overall quality of evidence from randomized trials on interventions for paracetamol overdose is low or very low, with most trials underpowered and at high risk of bias, limiting strength of inferences about cardiac outcomes (PMID: 29473717).

### 模型抽取的证据（待核查）

- PMID：31713183
- result：Myocardial infarction, heart dysfunction and failure, cardiac arrhythmias, pericarditis, heart cell necrosis, and sudden cardiac death were reported in acetaminophen overdose; however, evidence for direct injury on cardiac tissue is weak.
- evidence_sentence：Myocardial infarction, heart dysfunction and failure, cardiac arrhythmias, pericarditis, heart cell necrosis, and sudden cardiac death were reported in acetaminophen overdose.
- study_type：systematic_review；species_or_population：human；endpoint：cardiac effects (myocardial infarction, heart dysfunction and failure, cardiac arrhythmias, pericarditis, heart cell necrosis, sudden cardiac death)；result_direction：mixed

- PMID：29473717
- result：All trial analyses lacked power to assess efficacy and all trials were at high risk of bias; quality of evidence was low or very low for all comparisons.
- evidence_sentence：All trial analyses lack power to access efficacy.
- study_type：systematic_review；species_or_population：human adults；endpoint：benefits and harms of interventions; quality of evidence；result_direction：not_reported

### 来源摘要（本地语料原文）

#### PMID 31713183

标题：Acetaminophen poisoning-induced heart injury: a case-based review.

PubMed：https://pubmed.ncbi.nlm.nih.gov/31713183/

PURPOSE: Acetaminophen (Paracetamol, APAP) poisoning is frequently implicated in self-harm. Cases of acetaminophen-associated cardiotoxicity are rare in relation to the number of patients with acetaminophen poisoning. A review of acetaminophen cardiotoxicity in 1996 concluded that there was no decisive evidence demonstrating that acetaminophen overdose has a cardiotoxic effect. This review study aimed to determine whether acetaminophen could induce heart injury.
METHODS: We searched for keywords of acetaminophen, paracetamol, cardiotoxicity, heart injury, heart damage, myocarditis, pericarditis, myocardial infarction, and myocardial ischemia in Web of Science, PubMed, Scopus, Embase, Google Scholar, and Persian databases. The search included articles published from January 1950 to October 2018 with no language restrictions.
RESULTS: The search yielded 64 citations in English; 36 of the articles were excluded as they were not relevant; 5 articles were excluded since they were duplicates, leaving 23 articles. Full-text articles of the 23 citations were obtained and reviewed. Myocardial infarction, heart dysfunction and failure, cardiac arrhythmias, pericarditis, heart cell necrosis, and sudden cardiac death were reported in acetaminophen overdose.
CONCLUSIONS: Ddysrhythmias, heart failure, and various other cardiac effects could occur following acetaminophen induced hepatic failure. However, the evidence for direct injury on cardiac tissue is weak. Graphical abstract Potential mechanisms for cardiotoxicity of acetaminophen.

#### PMID 29473717

标题：Interventions for paracetamol (acetaminophen) overdose.

PubMed：https://pubmed.ncbi.nlm.nih.gov/29473717/

BACKGROUND: Paracetamol (acetaminophen) is the most widely used non-prescription analgesic in the world. Paracetamol is commonly taken in overdose either deliberately or unintentionally. In high-income countries, paracetamol toxicity is a common cause of acute liver injury. There are various interventions to treat paracetamol poisoning, depending on the clinical status of the person. These interventions include inhibiting the absorption of paracetamol from the gastrointestinal tract (decontamination), removal of paracetamol from the vascular system, and antidotes to prevent the formation of, or to detoxify, metabolites.
OBJECTIVES: To assess the benefits and harms of interventions for paracetamol overdosage irrespective of the cause of the overdose.
SEARCH METHODS: We searched The Cochrane Hepato-Biliary Group Controlled Trials Register (January 2017), CENTRAL (2016, Issue 11), MEDLINE (1946 to January 2017), Embase (1974 to January 2017), and Science Citation Index Expanded (1900 to January 2017). We also searched the World Health Organization International Clinical Trials Registry Platform and ClinicalTrials.gov database (US National Institute of Health) for any ongoing or completed trials (January 2017). We examined the reference lists of relevant papers identified by the search and other published reviews.
SELECTION CRITERIA: Randomised clinical trials assessing benefits and harms of interventions in people who have ingested a paracetamol overdose. The interventions could have been gastric lavage, ipecacuanha, or activated charcoal, or various extracorporeal treatments, or antidotes. The interventions could have been compared with placebo, no intervention, or to each other in differing regimens.
DATA COLLECTION AND ANALYSIS: Two review authors independently extracted data from the included trials. We used fixed-effect and random-effects Peto odds ratios (OR) with 95% confidence intervals (CI) for analysis of the review outcomes. We used the Cochrane 'Risk of bias' tool to assess the risks of bias (i.e. systematic errors leading to overestimation of benefits and underestimation of harms). We used Trial Sequential Analysis to control risks of random errors (i.e. play of chance) and GRADE to assess the quality of the evidence and constructed 'Summary of findings' tables using GRADE software.
MAIN RESULTS: We identified 11 randomised clinical trials (of which one acetylcysteine trial was abandoned due to low numbers recruited), assessing several different interventions in 700 participants. The variety of interventions studied included decontamination, extracorporeal measures, and antidotes to detoxify paracetamol's toxic metabolite; which included methionine, cysteamine, dimercaprol, or acetylcysteine. There were no randomised clinical trials of agents that inhibit cytochrome P-450 to decrease the activation of the toxic metabolite N-acetyl-p-benzoquinone imine.Of the 11 trials, only two had two common outcomes, and hence, we could only meta-analyse two comparisons. Each of the remaining comparisons included outcome data from one trial only and hence their results are presented as described in the trials. All trial analyses lack power to access efficacy. Furthermore, all the trials were at high risk of bias. Accordingly, the quality of evidence was low or very low for all comparisons. Interventions that prevent absorption, such as gastric lavage, ipecacuanha, or activated charcoal were compared with placebo or no intervention and with each other in one four-armed randomised clinical trial involving 60 participants with an uncertain randomisation procedure and hence very low quality. The trial presented results on lowering plasma paracetamol levels. Activated charcoal seemed to reduce the absorption of paracetamol, but the clinical benefits were unclear. Activated charcoal seemed to have the best risk:benefit ratio among gastric lavage, ipecacuanha, or supportive treatment if given within four hours of ingestion. There seemed to be no difference between gastric lavage and ipecacuanha, but gastric lavage and ipecacuanha seemed more effective than no treatment (very low quality of evidence). Extracorporeal interventions included charcoal haemoperfusion compared with conventional treatment (supportive care including gastric lavage, intravenous fluids, and fresh frozen plasma) in one trial with 16 participants. The mean cumulative amount of paracetamol removed was 1.4 g. One participant from the haemoperfusion group who had ingested 135 g of paracetamol, died. There were no deaths in the conventional treatment group. Accordingly, we found no benefit of charcoal haemoperfusion (very low quality of evidence). Acetylcysteine appeared superior to placebo and had fewer adverse effects when compared with dimercaprol or cysteamine. Acetylcysteine superiority to methionine was unproven. One small trial (low quality evidence) found that acetylcysteine may reduce mortality in people with fulminant hepatic failure (Peto OR 0.29, 95% CI 0.09 to 0.94). The most recent randomised clinical trials studied different acetylcysteine regimens, with the primary outcome being adverse events. It was unclear which acetylcysteine treatment protocol offered the best efficacy, as most trials were underpowered to look at this outcome. One trial showed that a modified 12-hour acetylcysteine regimen with a two-hour acetylcysteine 100 mg/kg bodyweight loading dose was associated with significantly fewer adverse reactions compared with the traditional three-bag 20.25-hour regimen (low quality of evidence). All Trial Sequential Analyses showed lack of sufficient power. Children were not included in the majority of trials. Hence, the evidence pertains only to adults.
AUTHORS' CONCLUSIONS: These results highlight the paucity of randomised clinical trials comparing different interventions for paracetamol overdose and their routes of administration and the low or very low level quality of the evidence that is available. Evidence from a single trial found activated charcoal seemed the best choice to reduce absorption of paracetamol. Acetylcysteine should be given to people at risk of toxicity including people presenting with liver failure. Further randomised clinical trials with low risk of bias and adequate number of participants are required to determine which regimen results in the fewest adverse effects with the best efficacy. Current management of paracetamol poisoning worldwide involves the administration of intravenous or oral acetylcysteine which is based mainly on observational studies. Results from these observational studies indicate that treatment with acetylcysteine seems to result in a decrease in morbidity and mortality, However, further evidence from randomised clinical trials comparing different treatments are needed.

### 人工标注（请填写）

| 回答中的结论原句或片段 | 判定 | 对应 PMID 与原文依据 | 问题及修改建议 |
| --- | --- | --- | --- |
| 待填写 | 待填写 | 待填写 | 待填写 |

- 是否直接回答了问题：
- 建议 answer_status 及理由：
- 结构化字段是否存在错误（可选）：
- 标注人 / 日期：
- 复核状态：pending

## 8. Q54

**问题：** How common is analgesic self-medication among nursing students?

**模型状态（待复核）：** answered

### 模型回答（原样）

Analgesic self-medication is very common among nursing students, with 87% (154 of 177 participants) reporting self-medication practices in a cross-sectional study at University College Farasan Campus, Jazan University, KSA (PMID: 33098875). Acetaminophen was the most commonly self-used analgesic without prescription (57%, n=101), followed by ibuprofen (20%, n=35), diclofenac (5%, n=9), and meloxicam (3%, n=5) (PMID: 33098875). The most common reasons for self-medication were headache (45%), menstrual pain (23%), and fever (14%), and the main reason cited was lack of time to consult a doctor (68%) (PMID: 33098875).

### 模型抽取的证据（待核查）

- PMID：33098875
- result：Self-medication practices were high among nursing students (n=154 participants, 87%). Acetaminophen was highest used drug for analgesic purposes without prescriptions (n=101 participants, 57%).
- evidence_sentence：Self-medication practices were high among nursing students (n=154 participants, 87%).
- study_type：cross-sectional；species_or_population：nursing undergraduates (20±3 years), n=177；endpoint：prevalence and patterns of self-medication；result_direction：increase

### 来源摘要（本地语料原文）

#### PMID 33098875

标题：Self-medication practice with analgesics (NSAIDs and acetaminophen), and antibiotics among nursing undergraduates in University College Farasan Campus, Jazan University, KSA.

PubMed：https://pubmed.ncbi.nlm.nih.gov/33098875/

OBJECTIVE: Self-medication practices are widely practiced globally as major form of self-care for pain management. Unfortunately, with COVID-19 pandemic, prescription only drugs are now increasingly being self-prescribed. Present study was therefore, conducted to generate data on self-medication practice with analgesics using non-steroidal anti-inflammatory drugs (NSAIDs) and acetaminophen, and the antibiotics among nursing students of University College Farasan Campus.
MATERIALS AND METHODS: A cross-sectional descriptive study was conducted among 177 study participants (20±3 years) between December 2019 to February 2020 using questionnaire. Data analyses were done using origin software (6.1, Illinois, USA). Significance was considered at P<0.05. Study was conducted in Department of Nursing, University College Farasan Province, a premier educational institute of Farasan Island affiliated to Jazan university, KSA.
RESULTS: Self-medication practices were high among nursing students (n=154 participants, 87%). Acetaminophen was highest used drug for analgesic purposes without prescriptions (n=101 participants, 57%). Among NSAIDs, Ibuprofen was most preferred for various analgesic purposes (n=35 participants, 20%) followed by diclofenac (n=9 participants, 5%) and meloxicam (n=5 participants, 3%). Azithromycine was the only antibiotic used by participants (n=4 participant, 2%). Most common causes of self-medication were headache (45%), menstrual pain (23%) and fever (14%). Main reason for self-medications was lack of time to consult doctor (68%). Furthermore, self-medication was significantly associated with study year (P<0.003).
CONCLUSION: Results give rise to concern for general well-being of future nursing workforce. There is need to implement educational actions and awareness programmes to limit self-medication practices among educated youth of this beautiful Island.

### 人工标注（请填写）

| 回答中的结论原句或片段 | 判定 | 对应 PMID 与原文依据 | 问题及修改建议 |
| --- | --- | --- | --- |
| 待填写 | 待填写 | 待填写 | 待填写 |

- 是否直接回答了问题：
- 建议 answer_status 及理由：
- 结构化字段是否存在错误（可选）：
- 标注人 / 日期：
- 复核状态：pending

## 9. Q41

**问题：** What roles do cannabinoid, TRPV1 and serotonergic pathways play in paracetamol analgesia?

**模型状态（待复核）：** partially_answered

### 模型回答（原样）

Paracetamol and its metabolite N-arachidonoylphenolamine (AM404) can inhibit the COX enzyme either directly or indirectly through activation of cannabinoid receptors (CB1R and CB2R) and transient receptor potential cation channel subfamily member 1 (TRPV1) (PMID: 40402381). Paracetamol also raises brain serotonin levels by increasing serotonin release, decreasing serotonin metabolism, or blocking serotonin reuptake (PMID: 40402381). There is considerable evidence that the analgesic effect of paracetamol is central and due to activation of descending serotonergic pathways, although its primary site of action may still be inhibition of prostaglandin synthesis (PMID: 15662292). However, the exact mechanism of paracetamol remains unknown, and no single mechanism has been definitively shown to account for its analgesic activity (PMID: 40402381; PMID: 21054454).

### 模型抽取的证据（待核查）

- PMID：40402381
- result：Paracetamol is proposed to inhibit COX directly or indirectly via AM404-mediated activation of CB1R/CB2R and TRPV1, and to boost brain serotonin levels by increasing release, decreasing metabolism, or blocking reuptake.
- evidence_sentence：The COX enzyme is inhibited by paracetamol either directly or indirectly through the activation of cannabinoid receptors (CB1R and CB2R) and transient receptor potential cation channel subfamily member 1 (TRPV1) by its metabolite N-arachidonoylphenolamine (AM404).
- study_type：narrative_review；species_or_population：not_reported；endpoint：pain signaling pathways (COX, CB1R, CB2R, TRPV1, serotonin)；result_direction：mixed

- PMID：40402381
- result：Paracetamol is reported to increase serotonin release, decrease serotonin metabolism, or block serotonin reuptake, thereby boosting brain serotonin levels.
- evidence_sentence：Furthermore, paracetamol increases serotonin release, decreases serotonin metabolism, or blocks serotonin reuptake to boost serotonin levels in the brain.
- study_type：narrative_review；species_or_population：not_reported；endpoint：brain serotonin levels；result_direction：increase

- PMID：15662292
- result：Evidence suggests paracetamol analgesia is central via activation of descending serotonergic pathways, though its primary site may still be prostaglandin synthesis inhibition.
- evidence_sentence：There is considerable evidence that the analgesic effect of paracetamol is central and is due to activation of descending serotonergic pathways, but its primary site of action may still be inhibition of PG synthesis.
- study_type：narrative_review；species_or_population：not_reported；endpoint：descending serotonergic pathways and prostaglandin synthesis；result_direction：mixed

- PMID：21054454
- result：Multiple postulated mechanisms exist, but no single mechanism has been definitively shown to account for paracetamol's analgesic activity.
- evidence_sentence：No one mechanism has been definitively shown to account for its analgesic activity.
- study_type：narrative_review；species_or_population：not_reported；endpoint：mechanism of analgesic action；result_direction：not_reported

### 来源摘要（本地语料原文）

#### PMID 40402381

标题：Paracetamol: the potential therapeutic pathways defining its clinical use.

PubMed：https://pubmed.ncbi.nlm.nih.gov/40402381/

The non-narcotic analgesic paracetamol is used as both an antipyretic and an analgesic. For mild-to-moderate pain, paracetamol is utilized; however, because it has no anti-inflammatory effect, it is not as effective as non-steroidal anti-inflammatory medicines (NSAIDs) as to reduce pain. Even while paracetamol is widely used and safe, its exact mechanism is still unknown. It has been shown that in addition to the well-established cyclooxygenase (COX) pathways, paracetamol and its metabolites can also modify other signaling pain pathways. The COX enzyme is inhibited by paracetamol either directly or indirectly through the activation of cannabinoid receptors (CB1R and CB2R) and transient receptor potential cation channel subfamily member 1 (TRPV1) by its metabolite N-arachidonoylphenolamine (AM404). Furthermore, paracetamol increases serotonin release, decreases serotonin metabolism, or blocks serotonin reuptake to boost serotonin levels in the brain. A small number of animal studies have suggested that COX-3, a brain-expressed COX-1 variation, may have a therapeutic role in the way paracetamol works. However, the COX-3 pathway alone cannot account for paracetamol's potent analgesic, antinociceptive, and antipyretic properties. The possible molecular routes of paracetamol with regard to its clinical applications are therefore revised in this review.

#### PMID 15662292

标题：Mechanism of action of paracetamol.

PubMed：https://pubmed.ncbi.nlm.nih.gov/15662292/

Paracetamol (acetaminophen) is generally considered to be a weak inhibitor of the synthesis of prostaglandins (PGs). However, the in vivo effects of paracetamol are similar to those of the selective cyclooxygenase-2 (COX-2) inhibitors. Paracetamol also decreases PG concentrations in vivo, but, unlike the selective COX-2 inhibitors, paracetamol does not suppress the inflammation of rheumatoid arthritis. It does, however, decrease swelling after oral surgery in humans and suppresses inflammation in rats and mice. Paracetamol is a weak inhibitor of PG synthesis of COX-1 and COX-2 in broken cell systems, but, by contrast, therapeutic concentrations of paracetamol inhibit PG synthesis in intact cells in vitro when the levels of the substrate arachidonic acid are low (less than about 5 mumol/L). When the levels of arachidonic acid are low, PGs are synthesized largely by COX-2 in cells that contain both COX-1 and COX-2. Thus, the apparent selectivity of paracetamol may be due to inhibition of COX-2-dependent pathways that are proceeding at low rates. This hypothesis is consistent with the similar pharmacological effects of paracetamol and the selective COX-2 inhibitors. COX-3, a splice variant of COX-1, has been suggested to be the site of action of paracetamol, but genomic and kinetic analysis indicates that this selective interaction is unlikely to be clinically relevant. There is considerable evidence that the analgesic effect of paracetamol is central and is due to activation of descending serotonergic pathways, but its primary site of action may still be inhibition of PG synthesis. The action of paracetamol at a molecular level is unclear but could be related to the production of reactive metabolites by the peroxidase function of COX-2, which could deplete glutathione, a cofactor of enzymes such as PGE synthase.

#### PMID 21054454

标题：What do we (not) know about how paracetamol (acetaminophen) works?

PubMed：https://pubmed.ncbi.nlm.nih.gov/21054454/

WHAT IS KNOWN AND BACKGROUND: Although paracetamol (acetaminophen), N-(4-Hydroxyphenyl)acetamide, is one of the world's most widely used analgesics, the mechanism by which it produces its analgesic effect is largely unknown. This lack is relevant because: (i) optimal pain treatment matches the analgesic mechanism to the (patho)physiology of the pain and (ii) modern drug discovery relies on an appropriate screening assay.
OBJECTIVE: To review the clinical profile and preclinical studies of paracetamol as means of gaining insight into its mechanism of analgesic action.
METHODS: A literature search was conducted of clinical and preclinical literature and the information obtained was organized and reviewed from the perspective of its contribution to an understanding of the mechanism of analgesic action of paracetamol.
RESULTS: Paracetamol's broad spectrum of analgesic and other pharmacological actions is presented, along with its multiple postulated mechanism(s) of action. No one mechanism has been definitively shown to account for its analgesic activity.
WHAT IS NEW AND CONCLUSION: Further research is needed to uncover the mechanism of analgesic action of paracetamol. The lack of this knowledge affects optimal clinical use and impedes drug discovery efforts.

### 人工标注（请填写）

| 回答中的结论原句或片段 | 判定 | 对应 PMID 与原文依据 | 问题及修改建议 |
| --- | --- | --- | --- |
| 待填写 | 待填写 | 待填写 | 待填写 |

- 是否直接回答了问题：
- 建议 answer_status 及理由：
- 结构化字段是否存在错误（可选）：
- 标注人 / 日期：
- 复核状态：pending

## 10. Q28

**问题：** What is the risk of cross-reactivity in aspirin-sensitive patients?

**模型状态（待复核）：** answered

### 模型回答（原样）

Paracetamol intolerance can occur in less than 5% of aspirin-sensitive subjects, based on inhibition of prostaglandin synthesis (PMID: 9357376). However, selective inhibition of the delayed pathway of prostaglandin synthesis is consistent with paracetamol's safety in the majority of aspirin-sensitive asthmatics (PMID: 14758789), indicating that most aspirin-sensitive patients tolerate paracetamol.

### 模型抽取的证据（待核查）

- PMID：9357376
- result：Paracetamol intolerance occurs in less than 5% of aspirin-sensitive subjects via prostaglandin synthesis inhibition.
- evidence_sentence：Paracetamol (acetaminophen) intolerance can occur in less than 5% of aspirin-sensitive subjects as a result of inhibition of prostaglandin synthesis but hypersensitivity to paracetamol without aspirin sensitivity is rare.
- study_type：case_report；species_or_population：aspirin-sensitive subjects (as summarized background)；endpoint：paracetamol intolerance；result_direction：increase

- PMID：14758789
- result：Selective inhibition of the delayed prostaglandin pathway is consistent with safety in the majority of aspirin-sensitive asthmatics.
- evidence_sentence：Selective inhibition of the delayed pathway of prostaglandin synthesis is consistent with the gastrointestinal safety of paracetamol and its safety in the majority of aspirin-sensitive asthmatics.
- study_type：narrative_review；species_or_population：aspirin-sensitive asthmatics；endpoint：gastrointestinal safety and safety in aspirin-sensitive asthmatics；result_direction：no_difference

### 来源摘要（本地语料原文）

#### PMID 9357376

标题：Paracetamol (acetaminophen) hypersensitivity.

PubMed：https://pubmed.ncbi.nlm.nih.gov/9357376/

BACKGROUND: Paracetamol (acetaminophen) intolerance can occur in less than 5% of aspirin-sensitive subjects as a result of inhibition of prostaglandin synthesis but hypersensitivity to paracetamol without aspirin sensitivity is rare.
METHODS: We report a case of an acute life-threatening hypersensitivity reaction to paracetamol.
RESULTS: An oral challenge with 125 mg of paracetamol was carried out and followed by generalized anaphylactic reaction. An oral provocation test with 500 mg aspirin was well tolerated in the patient.
CONCLUSION: An acute hypersensitivity reaction to paracetamol is described in this study. The results of the study suggest a real allergic mechanism rather than inhibition of prostaglandin synthesis as responsible.

#### PMID 14758789

标题：[Tolerability of paracetamol].

PubMed：https://pubmed.ncbi.nlm.nih.gov/14758789/

Paracetamol (acetaminophen) is a well-tolerated drug at therapeutic doses and this safety profile is a major factor in the very wide use of the drug. It is well known that paracetamol is converted by the hepatic cytochrome P450 system to reactive compounds. Less well known is that paracetamol is also metabolized to the same reactive compounds by myeloperoxidase and the peroxidase function of cycloxygenase (COX)-1. The reactive metabolites lead to hepatotoxicity following overdosage. Similar hepatotoxicity has been reported after therapeutic doses, but critical analysis indicates that most patients with alleged toxicity from therapeutic doses have taken overdoses. Associations between the use of paracetamol and chronic renal diseases, gastrointestinal toxicity and asthma may be due to biases in case-control studies. In particular, biases may be caused by the perceived safety of paracetamol in these diseases. Selective inhibition of the delayed pathway of prostaglandin synthesis is consistent with the gastrointestinal safety of paracetamol and its safety in the majority of aspirin-sensitive asthmatics. Despite the conversion of paracetamol to reactive compounds, hypersensitivity reactions are rare, although urticaria is produced in occasional patients.

### 人工标注（请填写）

| 回答中的结论原句或片段 | 判定 | 对应 PMID 与原文依据 | 问题及修改建议 |
| --- | --- | --- | --- |
| 待填写 | 待填写 | 待填写 | 待填写 |

- 是否直接回答了问题：
- 建议 answer_status 及理由：
- 结构化字段是否存在错误（可选）：
- 标注人 / 日期：
- 复核状态：pending
