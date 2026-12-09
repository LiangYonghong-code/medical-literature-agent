# 回答—证据绑定材料包（schema v2）

本包由保存的新生成输出排版；不是人工金标或答案准确率报告。
直接对应回答片段、原文摘录和来源；全文支持、摘录充分性及模型标记的角色仍需复核。
原始输出：`system_outputs_refined.jsonl`。待复核事项见同目录 `review.md`。

## Q17

**问题**
```text
How common is therapeutic misadventure with paracetamol?
```

**回答原文**
```text
Therapeutic misadventure with paracetamol is extremely uncommon; critical analysis indicates that most patients with alleged toxicity from therapeutic doses have actually taken overdoses (PMID: 11319578, PMID: 15733027). Although hepatotoxicity is recognized after major overdose, the incidence of adverse events with proper use is very low given the enormous volume of drug use (PMID: 11319578). No incidence or frequency estimate for therapeutic misadventure is provided in the supplied literature (PMID: 11319578, PMID: 15733027).
```

模型状态：`partially_answered`；程序检查：`passed`。

### E1 / PMID 11319578

证据角色（模型标记）：`supports`。

**对应回答片段（逐字）**

```text
Therapeutic misadventure with paracetamol is extremely uncommon; critical analysis indicates that most patients with alleged toxicity from therapeutic doses have actually taken overdoses (PMID: 11319578, PMID: 15733027).
```
```text
No incidence or frequency estimate for therapeutic misadventure is provided in the supplied literature (PMID: 11319578, PMID: 15733027).
```

**对应原文摘录**
```text
Therapeutic misadventure is extremely uncommon and the facts are often misrepresented.
```

摘要位置（0 起始、右端不含）：`{"start": 1214, "end": 1300}`。

### E2 / PMID 11319578

证据角色（模型标记）：`supports`。

**对应回答片段（逐字）**

```text
Therapeutic misadventure with paracetamol is extremely uncommon; critical analysis indicates that most patients with alleged toxicity from therapeutic doses have actually taken overdoses (PMID: 11319578, PMID: 15733027).
```
```text
Although hepatotoxicity is recognized after major overdose, the incidence of adverse events with proper use is very low given the enormous volume of drug use (PMID: 11319578).
```

**对应原文摘录**
```text
It is clear that, in many of these cases, grossly excessive doses of paracetamol have been taken. Analyzing the various reports is difficult as the data are often incomplete. In summary, although hepatic toxicity is recognized in patients taking a major paracetamol overdose, the incidence of adverse events with its proper use is very low, particularly when considering with the enormous volume of drug use.
```

摘要位置（0 起始、右端不含）：`{"start": 805, "end": 1213}`。

### E3 / PMID 15733027

证据角色（模型标记）：`supports`。

**对应回答片段（逐字）**

```text
Therapeutic misadventure with paracetamol is extremely uncommon; critical analysis indicates that most patients with alleged toxicity from therapeutic doses have actually taken overdoses (PMID: 11319578, PMID: 15733027).
```
```text
No incidence or frequency estimate for therapeutic misadventure is provided in the supplied literature (PMID: 11319578, PMID: 15733027).
```

**对应原文摘录**
```text
Hepatotoxicity has also been reported after therapeutic doses, but critical analysis indicates that most patients with alleged toxicity from therapeutic doses have taken overdoses.
```

摘要位置（0 起始、右端不含）：`{"start": 216, "end": 396}`。

**程序复查记录（不含语义判断）**
```json
{
  "qid": "Q17",
  "schema_version": 2,
  "answer_status": "partially_answered",
  "validation_status": "passed",
  "evidence_count": 3,
  "verbatim_count": 3,
  "citation_occurrences": 5,
  "unbound_citations": [],
  "binding_status": "passed",
  "binding_report_reproducible": true,
  "source_locations_reproducible": true,
  "legacy_result_fields": 0,
  "source_flags": [],
  "input_snapshot_available": true
}
```

<details>
<summary>当次实际输入的全部摘要</summary>

PMID 11319578
```text
Therapeutic misadventure with paracetamol: fact or fiction?
```
```text
As a consequence of its consistent safety profile and the low incidence of side effects, paracetamol is one of the most widely used analgesics, both in adults and children. However, paracetamol has the potential for hepatotoxicity, usually as a result of deliberate self-poisoning or, to a much lesser extent, accidental overdose. A variety of factors is thought to influence hepatotoxicity, including dose, concomitant use of microsome-inducing agents and other drugs, underlying disease, malnutrition, fasting, acute and chronic alcohol intake, ethnicity, and age. Unfortunately, none of these factors has been properly studied in humans. From a physiological standpoint, acute paracetamol hepatotoxicity at therapeutic doses is extremely unlikely despite reports of so-called therapeutic misadventure. It is clear that, in many of these cases, grossly excessive doses of paracetamol have been taken. Analyzing the various reports is difficult as the data are often incomplete. In summary, although hepatic toxicity is recognized in patients taking a major paracetamol overdose, the incidence of adverse events with its proper use is very low, particularly when considering with the enormous volume of drug use. Therapeutic misadventure is extremely uncommon and the facts are often misrepresented.
```

PMID 25690237
```text
Paracetamol overdose.
```
```text
Paracetamol is safe and effective at the therapeutic dose. It is beneficial as an analgesic and is an effective antipyretic. Paracetamol is cheap and easy to buy over the counter, which makes it a common choice in intentional overdose.
```

PMID 15733027
```text
Tolerability of paracetamol.
```
```text
The excellent tolerability of therapeutic doses of paracetamol (acetaminophen) is a major factor in the very wide use of the drug. The major problem in the use of paracetamol is its hepatotoxicity after an overdose. Hepatotoxicity has also been reported after therapeutic doses, but critical analysis indicates that most patients with alleged toxicity from therapeutic doses have taken overdoses. Importantly, prospective studies indicate that therapeutic doses of paracetamol are an unlikely cause of hepatotoxicity in patients who ingest moderate to large amounts of alcohol. Controlled clinical trials have found that paracetamol is very well tolerated by the gastrointestinal tract. While variable results have been found in case control studies, most studies have shown no change or a small increase in the relative risk of perforations, ulcer or bleeding in the upper gastrointestinal tract. However, associations between the use of paracetamol and gastrointestinal toxicity, as well as with chronic renal disease and asthma, are very likely to reflect biases in some case control studies. In particular, such biases may be caused by the perceived high tolerability of paracetamol in these diseases. The consequent use of paracetamol in these diseases states then leads to an apparent association between paracetamol and the disease. Despite metabolism of paracetamol to reactive compounds, hypersensitivity reactions are rare, although urticaria occurs in occasional patients. Paracetamol appears to be well tolerated during pregnancy although prospective studies are required.
```

PMID 29473717
```text
Interventions for paracetamol (acetaminophen) overdose.
```
```text
BACKGROUND: Paracetamol (acetaminophen) is the most widely used non-prescription analgesic in the world. Paracetamol is commonly taken in overdose either deliberately or unintentionally. In high-income countries, paracetamol toxicity is a common cause of acute liver injury. There are various interventions to treat paracetamol poisoning, depending on the clinical status of the person. These interventions include inhibiting the absorption of paracetamol from the gastrointestinal tract (decontamination), removal of paracetamol from the vascular system, and antidotes to prevent the formation of, or to detoxify, metabolites.
OBJECTIVES: To assess the benefits and harms of interventions for paracetamol overdosage irrespective of the cause of the overdose.
SEARCH METHODS: We searched The Cochrane Hepato-Biliary Group Controlled Trials Register (January 2017), CENTRAL (2016, Issue 11), MEDLINE (1946 to January 2017), Embase (1974 to January 2017), and Science Citation Index Expanded (1900 to January 2017). We also searched the World Health Organization International Clinical Trials Registry Platform and ClinicalTrials.gov database (US National Institute of Health) for any ongoing or completed trials (January 2017). We examined the reference lists of relevant papers identified by the search and other published reviews.
SELECTION CRITERIA: Randomised clinical trials assessing benefits and harms of interventions in people who have ingested a paracetamol overdose. The interventions could have been gastric lavage, ipecacuanha, or activated charcoal, or various extracorporeal treatments, or antidotes. The interventions could have been compared with placebo, no intervention, or to each other in differing regimens.
DATA COLLECTION AND ANALYSIS: Two review authors independently extracted data from the included trials. We used fixed-effect and random-effects Peto odds ratios (OR) with 95% confidence intervals (CI) for analysis of the review outcomes. We used the Cochrane 'Risk of bias' tool to assess the risks of bias (i.e. systematic errors leading to overestimation of benefits and underestimation of harms). We used Trial Sequential Analysis to control risks of random errors (i.e. play of chance) and GRADE to assess the quality of the evidence and constructed 'Summary of findings' tables using GRADE software.
MAIN RESULTS: We identified 11 randomised clinical trials (of which one acetylcysteine trial was abandoned due to low numbers recruited), assessing several different interventions in 700 participants. The variety of interventions studied included decontamination, extracorporeal measures, and antidotes to detoxify paracetamol's toxic metabolite; which included methionine, cysteamine, dimercaprol, or acetylcysteine. There were no randomised clinical trials of agents that inhibit cytochrome P-450 to decrease the activation of the toxic metabolite N-acetyl-p-benzoquinone imine.Of the 11 trials, only two had two common outcomes, and hence, we could only meta-analyse two comparisons. Each of the remaining comparisons included outcome data from one trial only and hence their results are presented as described in the trials. All trial analyses lack power to access efficacy. Furthermore, all the trials were at high risk of bias. Accordingly, the quality of evidence was low or very low for all comparisons. Interventions that prevent absorption, such as gastric lavage, ipecacuanha, or activated charcoal were compared with placebo or no intervention and with each other in one four-armed randomised clinical trial involving 60 participants with an uncertain randomisation procedure and hence very low quality. The trial presented results on lowering plasma paracetamol levels. Activated charcoal seemed to reduce the absorption of paracetamol, but the clinical benefits were unclear. Activated charcoal seemed to have the best risk:benefit ratio among gastric lavage, ipecacuanha, or supportive treatment if given within four hours of ingestion. There seemed to be no difference between gastric lavage and ipecacuanha, but gastric lavage and ipecacuanha seemed more effective than no treatment (very low quality of evidence). Extracorporeal interventions included charcoal haemoperfusion compared with conventional treatment (supportive care including gastric lavage, intravenous fluids, and fresh frozen plasma) in one trial with 16 participants. The mean cumulative amount of paracetamol removed was 1.4 g. One participant from the haemoperfusion group who had ingested 135 g of paracetamol, died. There were no deaths in the conventional treatment group. Accordingly, we found no benefit of charcoal haemoperfusion (very low quality of evidence). Acetylcysteine appeared superior to placebo and had fewer adverse effects when compared with dimercaprol or cysteamine. Acetylcysteine superiority to methionine was unproven. One small trial (low quality evidence) found that acetylcysteine may reduce mortality in people with fulminant hepatic failure (Peto OR 0.29, 95% CI 0.09 to 0.94). The most recent randomised clinical trials studied different acetylcysteine regimens, with the primary outcome being adverse events. It was unclear which acetylcysteine treatment protocol offered the best efficacy, as most trials were underpowered to look at this outcome. One trial showed that a modified 12-hour acetylcysteine regimen with a two-hour acetylcysteine 100 mg/kg bodyweight loading dose was associated with significantly fewer adverse reactions compared with the traditional three-bag 20.25-hour regimen (low quality of evidence). All Trial Sequential Analyses showed lack of sufficient power. Children were not included in the majority of trials. Hence, the evidence pertains only to adults.
AUTHORS' CONCLUSIONS: These results highlight the paucity of randomised clinical trials comparing different interventions for paracetamol overdose and their routes of administration and the low or very low level quality of the evidence that is available. Evidence from a single trial found activated charcoal seemed the best choice to reduce absorption of paracetamol. Acetylcysteine should be given to people at risk of toxicity including people presenting with liver failure. Further randomised clinical trials with low risk of bias and adequate number of participants are required to determine which regimen results in the fewest adverse effects with the best efficacy. Current management of paracetamol poisoning worldwide involves the administration of intravenous or oral acetylcysteine which is based mainly on observational studies. Results from these observational studies indicate that treatment with acetylcysteine seems to result in a decrease in morbidity and mortality, However, further evidence from randomised clinical trials comparing different treatments are needed.
```

PMID 12517240
```text
Paracetamol and asthma.
```
```text
Paracetamol (acetaminophen) is one of the over-the-counter analgesics that is used frequently for the self-management of some of the common disorders. There seems to be two types of relations between paracetamol and asthma - paracetamol intolerance leading to bronchospasm in analgesic-induced asthmatics; and the relation between asthma and the amount and frequency of consumption of paracetamol. Paracetamol is generally recommended as one of the safer analgesics in both analgesic tolerant and intolerant asthmatics, without the fear of severe bronchospasm that aspirin and other non-steroidal anti-inflammatory drugs can induce in these patients. However, Paracetamol is reported to cross-react with aspirin at a rate of approximately 20-30% in a dose-dependent way. Therefore, it should not be recommended to analgesic intolerant asthmatics, without performing oral provocation tests to prove its safety. The possible association between the amount and frequency of paracetamol consumption and the prevalence and degree of asthma as suggested by some of the recent surveys, needs to be investigated further.
```

</details>

## Q49

**问题**
```text
Does adding codeine to paracetamol improve postoperative analgesia?
```

**回答原文**
```text
Yes. In a systematic review of postoperative pain trials, paracetamol 600/650 mg plus codeine 60 mg had an NNT of 3.6 (2.9-4.5) versus placebo for at least 50% pain relief, and comparing paracetamol plus codeine 60 mg with the same dose of paracetamol alone gave an NNT of 7.7 (5.1-17) for at least 50% pain relief (PMID: 10796810). The addition of codeine 60 mg to paracetamol produces additional pain relief even in single oral doses, but may be accompanied by an increase in drowsiness and dizziness (PMID: 10796810).
```

模型状态：`answered`；程序检查：`failed`。

### E1 / PMID 10796810

证据角色（模型标记）：`supports`。

**对应回答片段（逐字）**

```text
In a systematic review of postoperative pain trials, paracetamol 600/650 mg plus codeine 60 mg had an NNT of 3.6 (2.9-4.5) versus placebo for at least 50% pain relief, and comparing paracetamol plus codeine 60 mg with the same dose of paracetamol alone gave an NNT of 7.7 (5.1-17) for at least 50% pain relief (PMID: 10796810).
```
```text
The addition of codeine 60 mg to paracetamol produces additional pain relief even in single oral doses, but may be accompanied by an increase in drowsiness and dizziness (PMID: 10796810).
```

**对应原文摘录**
```text
Paracetamol 600/650 mg plus codeine 60 mg had an NNT of 3. 6 (2.9-4.5). Comparing paracetamol plus codeine 60 mg with the same dose of paracetamol alone gave an NNT of 7.7 (5.1-17) for at least 50% pain relief. Adverse effects: Relative risk estimates for paracetamol 600/650 mg plus codeine 60 mg versus placebo showed a significant difference for 'drowsiness'/somnolence (NNH 11 (7.5- 0)) and dizziness (NNH 27 (15-164)) but no significant difference for nausea/vomiting. Paracetamol is an effective analgesic with a low incidence of adverse effects. The addition of codeine 60 mg to paracetamol produces additional pain relief even in single oral doses, but may be accompanied by an increase in drowsiness and dizziness.
```

摘要位置（0 起始、右端不含）：`null`。

**程序复查记录（不含语义判断）**
```json
{
  "qid": "Q49",
  "schema_version": 2,
  "answer_status": "answered",
  "validation_status": "failed",
  "evidence_count": 1,
  "verbatim_count": 0,
  "citation_occurrences": 2,
  "unbound_citations": [],
  "binding_status": "passed",
  "binding_report_reproducible": true,
  "source_locations_reproducible": true,
  "legacy_result_fields": 0,
  "source_flags": [
    {
      "pmid": "10796810",
      "issue": "not_verbatim",
      "source_index": 0,
      "evidence_index": 0
    }
  ],
  "input_snapshot_available": true
}
```

<details>
<summary>当次实际输入的全部摘要</summary>

PMID 10796810
```text
Single dose paracetamol (acetaminophen), with and without codeine, for postoperative pain.
```
```text
BACKGROUND: Patient surveys have shown that postoperative pain is often not managed well, and there is a need to assess the efficacy and safety of commonly used analgesics as newer treatments become available. Paracetamol (acetaminophen) is an important non-opiate analgesic, commonly prescribed, as well as being available for retail sale. This review seeks to examine the efficacy of paracetamol alone and in combination with codeine, and also considers adverse effects.
OBJECTIVES: To assess the analgesic efficacy and adverse effects of a single dose of oral paracetamol (acetaminophen) alone and in combination with codeine for moderate to severe postoperative pain.
SEARCH STRATEGY: Published trials were identified from: Medline (1966 to May 1996), Embase (1980 to 1996), Cochrane Library (Issue 2 1996) and the Oxford Pain Relief Database (1950 to 1994). Additional trials were identified from reference lists of retrieved studies. Date of most recent searches: July 1998.
SELECTION CRITERIA: Inclusion criteria were: full journal publication, postoperative pain, postoperative oral administration, adult patients, baseline pain of moderate to severe intensity, double-blind design, and random allocation to treatment groups which compared paracetamol with placebo or a combination of paracetamol and codeine with either placebo or the same dose of paracetamol alone.
DATA COLLECTION AND ANALYSIS: Data were extracted by two independent reviewers, and trials were quality scored. Summed pain intensity and pain relief data were extracted and converted into dichotomous information to yield the number of patients with at least 50% pain relief. This was used to calculate the relative benefit and number-needed-to-treat (NNT) for one patient to achieve at least 50% pain relief over 4 to 6 hours compared with placebo. Adverse effects were used to calculate relative risk and number-needed-to-harm (NNH).
MAIN RESULTS: We found 40 trials of paracetamol against placebo (4171 patients), 22 trials of paracetamol plus codeine against placebo (1407 patients) and 12 trials of paracetamol plus codeine against the same dose of paracetamol (794 patients). In postoperative pain paracetamol 1000 mg had an NNT of 4.6 (3.8-5.4) for at least 50% pain relief when compared with placebo, and paracetamol 600/650 mg had an NNT of 5.3 (4.1-7.2). Paracetamol 600/650 mg plus codeine 60 mg had an NNT of 3. 6 (2.9-4.5). Comparing paracetamol plus codeine 60 mg with the same dose of paracetamol alone gave an NNT of 7.7 (5.1-17) for at least 50% pain relief. Adverse effects: Relative risk estimates for paracetamol 600/650 mg plus codeine 60 mg versus placebo showed a significant difference for 'drowsiness'/somnolence (NNH 11 (7.5- 0)) and dizziness (NNH 27 (15-164)) but no significant difference for nausea/vomiting.
REVIEWER'S CONCLUSIONS: Paracetamol is an effective analgesic with a low incidence of adverse effects. The addition of codeine 60 mg to paracetamol produces additional pain relief even in single oral doses, but may be accompanied by an increase in drowsiness and dizziness.
```

PMID 12749738
```text
Tramadol/paracetamol.
```
```text
The orally administered fixed combination tablet of tramadol (centrally-acting opiate) plus paracetamol (acetaminophen; nonopiate, nonsalicylate analgesic) [37.5/325 mg] provides effective analgesia in patients with moderate to severe acute pain and those with chronic painful conditions characterised by intermittent exacerbations of pain. Two tramadol/paracetamol 37.5/325 mg tablets provided greater relief of dental pain over an 8-hour period than either agent alone, with a faster onset of action than tramadol alone and a longer duration of action than either agent as monotherapy. In patients with postoperative dental pain, two tramadol/paracetamol tablets (37.5/325 mg) provided similar analgesia to hydrocodone/paracetamol 10/650 mg over an 8-hour period. The addition of one or two tramadol/paracetamol 37.5/32 5mg tablets (up to four times daily) for 5 days to existing NSAID or cyclo-oxygenase-2 inhibitor analgesic therapy provided effective pain relief in patients with osteoarthritis flare pain. Tramadol/paracetamol 37.5/325 mg provided similar efficacy to that of codeine/paracetamol 30/300 mg in patients with chronic back pain in a 4-week, randomised, double-blind trial (a maximum of 10 tablets or capsules per day of the active drug).
```

PMID 14758791
```text
[New perspectives on paracetamol].
```
```text
Paracetamol (acetaminophen) is well established as a leading non-prescription antipyretic analgesic drug. Future developments are likely to include new formulations to achieve rapid absorption for a fast onset of action, and prolonged absorption to extend the duration of action for regular long-term administration. Better dosage forms are also required for rectal administration. The availability of intravenous paracetamol has greatly extended the use of this drug as an adjunct to postoperative analgesia and for control of fever in the intensive care setting. Intravenous paracetamol is available in only a few countries at present, but it seems inevitable that it will be marketed much more widely in the future. The misuse of paracetamol as a fashionable agent for self-poisoning seems likely to continue, and liver failure may still occur in the small proportion of overdose patients who present too late for effective antidotal treatment with N-acetylcysteine. Much effort is being devoted to the study of the molecular mechanisms of paracetamol hepatotoxicity, and it is hoped that further advances may make it possible to prevent liver failure in all patients, irrespective of delays in presentation. At the same time, there is great interest in the mechanisms of the therapeutic actions of paracetamol and its effects on the different isoforms of cyclo-oxygenase. There will probably be important new findings in this area and these may lead to wider clinical use. Meantime, possible novel therapeutic applications for paracetamol include its use as an antioxidant to prevent atherosclerosis and cardiovascular disease by inhibiting the oxidation of low-density lipoproteins, and to prevent the formation of cataracts.
```

PMID 19881460
```text
What anesthesiologists should know about paracetamol (acetaminophen).
```
```text
Paracetamol is widely used in the management of acute and chronic pain. The purpose of this review is to give anesthesiologists answers to some of the most common questions about paracetamol, specifically the following questions. What is the mechanism of action of paracetamol? Is paracetamol a NSAID? Which endogenous analgesic systems are influenced by paracetamol? Are the perceived concerns about paracetamol use real? What new research is there into paracetamol-induced liver failure? Is paracetamol safe for use by patients with liver disease or those taking anticoagulants? How effective is paracetamol for the management of postoperative pain? Does paracetamol have any opioid-sparing effects? Which formula has the best analgesic efficacy? Which route of administration has the better pharmacokinetic profile? Is the concentration of paracetamol in blood or cerebrospinal fluid relevant to the analgesic effect? Which starting dose should be administrated in intravenous infusion?
```

PMID 20624245
```text
A risk-benefit assessment of paracetamol (acetaminophen) combined with caffeine.
```
```text
OBJECTIVE: To determine the risk: benefit of paracetamol combined with caffeine in the short-term management of acute pain conditions.
DESIGN: Database searches were conducted to identify double-blind trials comparing paracetamol/caffeine with paracetamol alone (benefit analysis) and any data pertaining to hepatotoxicity of paracetamol when combined with caffeine (risk analysis).
INTERVENTIONS: Paracetamol/caffeine (1,000 mg/130 mg) vs paracetamol (1,000 mg) alone.
OUTCOME MEASURES: Assessment of benefit has been derived by meta-analysis. Information on the pain condition and number of patients studied, dosing regimen, study design and analgesic outcome measures (total pain relief scores) was extracted and dichotomous outcomes were obtained by calculating the number of patients in each treatment group who achieved at least 50% of the maximum total pain relief score. Assessment of risk has been made by appraisal of the literature.
RESULTS: Eight studies from four papers provided sufficient quantitative data for satisfactory meta-analysis. The relative benefit (of achieving at least 50% pain relief) of paracetamol/caffeine vs paracetamol alone was 1.12 (95% Confidence Interval 1.05-1.19) across a number of acute pain states (dysmenorrhoea, headache, post-partum pain, and dental pain). Review of the effects of the combination of paracetamol and caffeine on the liver revealed no compelling data to suggest a clinically meaningful increase in hepatotoxicity with use of paracetamol/caffeine combinations.
CONCLUSIONS: Paracetamol/caffeine (1,000 mg/130 mg) is effective and safe for use in acute management of pain. The hepatotoxicity of overdoses of paracetamol results from its oxidative metabolism, caffeine does not produce any increase in oxidative metabolism of therapeutic concentrations of paracetamol.
```

</details>

## Q26

**问题**
```text
Does regular paracetamol intake raise blood pressure?
```

**回答原文**
```text
The provided literature does not establish whether regular paracetamol intake raises blood pressure. One record is only a protocol for a planned systematic review aiming to investigate the effects of regular paracetamol intake on blood pressure, so it reports no results (PMID: 41712811). Other records discuss paracetamol hepatotoxicity, poisoning management, mechanisms, formulations, and the alcohol interaction, but none reports blood-pressure outcomes (PMID: 7753607; PMID: 19881460; PMID: 14758791; PMID: 10759684). Therefore, the question cannot be answered from these materials; the actual outcomes discussed are liver and kidney toxicity, analgesic efficacy, pharmacokinetics, and hepatotoxicity mechanisms, not blood pressure.
```

模型状态：`insufficient_evidence`；程序检查：`passed`。

### E1 / PMID 41712811

证据角色（模型标记）：`background`。

**对应回答片段（逐字）**

```text
One record is only a protocol for a planned systematic review aiming to investigate the effects of regular paracetamol intake on blood pressure, so it reports no results (PMID: 41712811).
```

**对应原文摘录**
```text
However, some studies suggest that paracetamol may increase BP. Thus, our aim was to address a systematic review in order to investigate the effects of regular paracetamol intake on BP.
```

摘要位置（0 起始、右端不含）：`{"start": 278, "end": 463}`。

### E2 / PMID 7753607

证据角色（模型标记）：`background`。

**对应回答片段（逐字）**

```text
Other records discuss paracetamol hepatotoxicity, poisoning management, mechanisms, formulations, and the alcohol interaction, but none reports blood-pressure outcomes (PMID: 7753607; PMID: 19881460; PMID: 14758791; PMID: 10759684).
```

**对应原文摘录**
```text
The toxic effects of paracetamol most often occur in the liver and kidneys.
```

摘要位置（0 起始、右端不含）：`{"start": 386, "end": 461}`。

### E3 / PMID 19881460

证据角色（模型标记）：`background`。

**对应回答片段（逐字）**

```text
Other records discuss paracetamol hepatotoxicity, poisoning management, mechanisms, formulations, and the alcohol interaction, but none reports blood-pressure outcomes (PMID: 7753607; PMID: 19881460; PMID: 14758791; PMID: 10759684).
```

**对应原文摘录**
```text
The purpose of this review is to give anesthesiologists answers to some of the most common questions about paracetamol, specifically the following questions.
```

摘要位置（0 起始、右端不含）：`{"start": 72, "end": 229}`。

### E4 / PMID 14758791

证据角色（模型标记）：`background`。

**对应回答片段（逐字）**

```text
Other records discuss paracetamol hepatotoxicity, poisoning management, mechanisms, formulations, and the alcohol interaction, but none reports blood-pressure outcomes (PMID: 7753607; PMID: 19881460; PMID: 14758791; PMID: 10759684).
```

**对应原文摘录**
```text
Much effort is being devoted to the study of the molecular mechanisms of paracetamol hepatotoxicity, and it is hoped that further advances may make it possible to prevent liver failure in all patients, irrespective of delays in presentation.
```

摘要位置（0 起始、右端不含）：`{"start": 970, "end": 1211}`。

### E5 / PMID 10759684

证据角色（模型标记）：`background`。

**对应回答片段（逐字）**

```text
Other records discuss paracetamol hepatotoxicity, poisoning management, mechanisms, formulations, and the alcohol interaction, but none reports blood-pressure outcomes (PMID: 7753607; PMID: 19881460; PMID: 14758791; PMID: 10759684).
```

**对应原文摘录**
```text
It is claimed that chronic alcoholics are at increased risk of paracetamol (acetaminophen) hepatotoxicity not only following overdosage but also with its therapeutic use.
```

摘要位置（0 起始、右端不含）：`{"start": 0, "end": 170}`。

**程序复查记录（不含语义判断）**
```json
{
  "qid": "Q26",
  "schema_version": 2,
  "answer_status": "insufficient_evidence",
  "validation_status": "passed",
  "evidence_count": 5,
  "verbatim_count": 5,
  "citation_occurrences": 5,
  "unbound_citations": [],
  "binding_status": "passed",
  "binding_report_reproducible": true,
  "source_locations_reproducible": true,
  "legacy_result_fields": 0,
  "source_flags": [],
  "input_snapshot_available": true
}
```

<details>
<summary>当次实际输入的全部摘要</summary>

PMID 41712811
```text
[Not Available].
```
```text
INTRODUCTION: Paracetamol is widely used as a first-line treatment for chronic pain because it is thought to be safe. Unlike non-steroidal anti-inflammatory drugs (NSAIDs), paracetamol is thought to have no cardiovascular effects and specially no effect on blood pressure (BP). However, some studies suggest that paracetamol may increase BP. Thus, our aim was to address a systematic review in order to investigate the effects of regular paracetamol intake on BP.
METHODS: To address this systematic review, a search on PubMed, Cochrane and Scopus is planned. A search on grey literature, registries, thesis and congress abstracts will be performed. We will include randomized clinical trials, interventional studies and observational studies. Studies on child bearing women and those with eclampsia or preeclampsia will be excluded. Besides, only studies using recommended dosage of paracetamol will be included. The primary outcomes of interest will be the change of BP before and after the intake of paracetamol.
DISCUSSION: Change of BP will be assessed on patients taking paracetamol. Any previous cardiovascular disease or hypertension will be raised in order to identify if there are risk factors of hypertension under paracetamol.
```

PMID 7753607
```text
[Paracetamol poisoning].
```
```text
Administration of paracetamol (acetaminophen) has analgetic and antipyretic effect. After trauma paracetamol has an anti-inflammatory activity. It was presumed that paracetamol in therapeutic doses had fewer and more acceptable side-effects than other analgetic drugs such as acetylsalicylic acid and NSAID-drugs. However, in toxic concentrations, paracetamol is more life-threatening. The toxic effects of paracetamol most often occur in the liver and kidneys. Phosphate and lactate turn-over can also be impaired. Paracetamol poisoning can induce temporary liver disfunction or even irreversible liver failure with liver transplantation as the only therapeutic possibility. Chronic alcoholics are especially at risk, as liver damage may occur following paracetamol even in recommended doses. When intoxication with paracetamol is presumed, administration of N-acetylcysteine is vital. N-acetylcysteine therapy should be initiated not later than 15 hours after paracetamol intake. Moreover, the antitoxic effect has been observed even when N-acetylcysteine therapy is initiated 24-36 hours after presumed paracetamol intake. Measures of preventing further absorption of paracetamol from the gastrointestinal tract should be taken. Activated charcoal should be given if less than two hours have passed since paracetamol intake. Between two and four hours following paracetamol intake gastric lavage should be performed. During the last 10 years the incidence of paracetamol self-poisoning has increased, but death following paracetamol poisoning is relatively constant at around nine per year in Denmark. It is suggested that the incidence of serious cases of paracetamol poisoning could be reduced by simple measures. Special attention should be paid to the risk-group of chronic alcoholics.
```

PMID 19881460
```text
What anesthesiologists should know about paracetamol (acetaminophen).
```
```text
Paracetamol is widely used in the management of acute and chronic pain. The purpose of this review is to give anesthesiologists answers to some of the most common questions about paracetamol, specifically the following questions. What is the mechanism of action of paracetamol? Is paracetamol a NSAID? Which endogenous analgesic systems are influenced by paracetamol? Are the perceived concerns about paracetamol use real? What new research is there into paracetamol-induced liver failure? Is paracetamol safe for use by patients with liver disease or those taking anticoagulants? How effective is paracetamol for the management of postoperative pain? Does paracetamol have any opioid-sparing effects? Which formula has the best analgesic efficacy? Which route of administration has the better pharmacokinetic profile? Is the concentration of paracetamol in blood or cerebrospinal fluid relevant to the analgesic effect? Which starting dose should be administrated in intravenous infusion?
```

PMID 14758791
```text
[New perspectives on paracetamol].
```
```text
Paracetamol (acetaminophen) is well established as a leading non-prescription antipyretic analgesic drug. Future developments are likely to include new formulations to achieve rapid absorption for a fast onset of action, and prolonged absorption to extend the duration of action for regular long-term administration. Better dosage forms are also required for rectal administration. The availability of intravenous paracetamol has greatly extended the use of this drug as an adjunct to postoperative analgesia and for control of fever in the intensive care setting. Intravenous paracetamol is available in only a few countries at present, but it seems inevitable that it will be marketed much more widely in the future. The misuse of paracetamol as a fashionable agent for self-poisoning seems likely to continue, and liver failure may still occur in the small proportion of overdose patients who present too late for effective antidotal treatment with N-acetylcysteine. Much effort is being devoted to the study of the molecular mechanisms of paracetamol hepatotoxicity, and it is hoped that further advances may make it possible to prevent liver failure in all patients, irrespective of delays in presentation. At the same time, there is great interest in the mechanisms of the therapeutic actions of paracetamol and its effects on the different isoforms of cyclo-oxygenase. There will probably be important new findings in this area and these may lead to wider clinical use. Meantime, possible novel therapeutic applications for paracetamol include its use as an antioxidant to prevent atherosclerosis and cardiovascular disease by inhibiting the oxidation of low-density lipoproteins, and to prevent the formation of cataracts.
```

PMID 10759684
```text
Paracetamol, alcohol and the liver.
```
```text
It is claimed that chronic alcoholics are at increased risk of paracetamol (acetaminophen) hepatotoxicity not only following overdosage but also with its therapeutic use. Increased susceptibility is supposed to be due to induction of liver microsomal enzymes by ethanol with increased formation of the toxic metabolite of paracetamol. However, the clinical evidence in support of these claims is anecdotal and the same liver damage after overdosage occurs in patients who are not chronic alcoholics. Many alcoholic patients reported to have liver damage after taking paracetamol with 'therapeutic intent' had clearly taken substantial overdoses. No proper clinical studies have been carried out to investigate the alleged paracetamol-alcohol interaction and acute liver damage has never been produced by therapeutic doses of paracetamol given as a challenge to a chronic alcoholic. The paracetamol-alcohol interaction is complex; acute and chronic ethanol have opposite effects. In animals, chronic ethanol causes induction of hepatic microsomal enzymes and increases paracetamol hepatotoxicity as expected (ethanol primarily induces CYP2E1 and this isoform is important in the oxidative metabolism of paracetamol). However, in man, chronic alcohol ingestion causes only modest (about twofold) and short-lived induction of CYP2E1, and there is no corresponding increase (as claimed) in the toxic metabolic activation of paracetamol. The paracetamol-ethanol interaction is not specific for any one isoform of cytochrome P450, and it seems that isoenzymes other than CYP2E1 are primarily responsible for the oxidative metabolism of paracetamol in man. Acute ethanol inhibits the microsomal oxidation of paracetamol both in animals and man. This protects against liver damage in animals and there is evidence that it also does so in man. The protective effect disappears when ethanol is eliminated and the relative timing of ethanol and paracetamol intake is critical. In many of the reports where it is alleged that paracetamol hepatotoxicity was enhanced in chronic alcoholics, the reverse should have been the case because alcohol was actually taken at the same time as the paracetamol. Chronic alcoholics are likely to be most vulnerable to the toxic effects of paracetamol during the first few days of withdrawal but maximum therapeutic doses given at this time have no adverse effect on liver function tests. Although the possibility remains that chronic consumption of alcohol does increase the risk of paracetamol hepatotoxicity in man (perhaps by impairing glutathione synthesis), there is insufficient evidence to support the alleged major toxic interaction. It is astonishing that clinicians and others have unquestion-ingly accepted this supposed interaction in man for so long with such scant regard for scientific objectivity.
```

</details>
