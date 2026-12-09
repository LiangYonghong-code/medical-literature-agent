# Rubric 试标原始材料包（2026-12-05）

8 条定向选择的历史 dev 输出；仅用于试标，不是随机抽样或当前版本成绩。问题、回答、evidence 和 gold 从 packet.json 自动排版；源文件路径、行号及 SHA-256 见该 JSON。摘要为试标时本地语料快照，不能证明与历史生成输入完全一致。

人工复核请先读试标报告；本文件用于查看未经改写的回答、摘录和摘要。

<!-- zh-translation:reading-guide -->
**中文阅读说明（2026-12-08 添加）**

英文原材料保留不变，下方中文为阅读译文，尚待核对。译文保留原模型回答及文献本身的错误、疑似排版问题和不确定性，不表示已经纠正或认同；复核时以英文原文为依据。`mg/L` 与 `mg ml(-1)` 等原有差异不会在翻译中消除。

| 原标签 | 中文含义 |
| --- | --- |
| 完整回答 / answer | 模型对问题的整体回答 |
| Result | 模型在这条证据卡中概括的结论；不是文献原文 |
| 原句 / evidence_sentence | 从文献摘要逐字摘出的英文；中文只是这句的翻译 |
| 现行 gold 参考 | 人工参考答案的当前快照 |
| Gold PMIDs | 参考答案的支持文献编号 |
| Must not claim | 模型不得声称的内容 |
| Grading notes | 判分备注，原材料已用中文填写 |
| Confidence | 模型自报的置信程度，不是人工核验结果 |
| NNT / NNH | 需治疗人数／需伤害人数；本文件只翻译原数值，需结合其比较对象阅读 |
| therapeutic misadventure | 本文译为“治疗性用药意外”，指文献所讨论的治疗性用药中的意外毒性；不预设当事人实际服用的剂量确属治疗范围 |

译文覆盖 8 道题、22 条证据及后附 27 篇记录的标题和可用摘要（其中 1 篇无摘要）。翻译没有为证据表补入原先缺失的句子，也没有改动作者的试标复核意见。原始数据仍以 packet.json 为准；原 manifest.json 保留翻译前的历史哈希，翻译版本的检查记录另见 translation_manifest_20261208.json。
<!-- /zh-translation -->

## T01 / Q17

<!-- zh-translation:T01-status -->
**状态中文**：部分回答（原模型自报状态，不是人工评分）。
<!-- /zh-translation -->

来源：`data/eval/system_outputs_dev_v11.jsonl` 第 13 行。状态：`partially_answered`。

**问题**：How common is therapeutic misadventure with paracetamol?

<!-- zh-translation:T01-question -->
**问题中文**：对乙酰氨基酚的治疗性用药意外有多常见？
<!-- /zh-translation -->

**完整回答**

The available literature indicates that therapeutic misadventure with paracetamol is extremely uncommon. One review states that acute hepatotoxicity at therapeutic doses is extremely unlikely and that reported cases often involved grossly excessive doses, concluding that therapeutic misadventure is extremely uncommon and facts are often misrepresented (PMID: 11319578). Another review notes that hepatotoxicity has been reported after therapeutic doses, but critical analysis indicates most patients with alleged toxicity had taken overdoses (PMID: 15733027). No incidence or prevalence estimates for therapeutic misadventure are provided in these sources, so its exact frequency cannot be quantified from the supplied data.

<!-- zh-translation:T01-answer -->
**完整回答中文译文（模型原回答的翻译）**

现有文献表明，对乙酰氨基酚的治疗性用药意外极为少见。一篇综述指出，治疗剂量下发生急性肝毒性的可能性极低，已报告病例常涉及严重超量用药，并得出结论：治疗性用药意外极为少见，事实常被错误陈述（PMID: 11319578）。另一篇综述指出，治疗剂量后也曾有肝毒性报告，但批判性分析表明，大多数被称为出现毒性的患者实际上服用了过量药物（PMID: 15733027）。这些来源没有提供治疗性用药意外的发生率或患病率估计，因此无法根据所给资料量化其确切频率。
<!-- /zh-translation -->

**局限**：The supplied literature provides qualitative statements that therapeutic misadventure is extremely uncommon but does not provide incidence or prevalence estimates; no primary epidemiological studies on this specific outcome are included.

<!-- zh-translation:T01-limitations -->
**局限中文**：所给文献对治疗性用药意外作出了“极为少见”的定性表述，但未提供发生率或患病率估计；其中不包含针对这一特定结局的原始流行病学研究。
<!-- /zh-translation -->

**Confidence**：medium

<!-- zh-translation:T01-confidence -->
**模型自报置信度中文**：中
<!-- /zh-translation -->

**检索 PMID**：11319578, 25690237, 15733027, 29473717, 12517240

**证据表**（索引从 1 开始）

**E1 / PMID 11319578**

Result: The review concludes that therapeutic misadventure is extremely uncommon and that facts are often misrepresented.

<!-- zh-translation:T01-E1-result -->
**Result 中文（模型概括的结论）**：该综述认为，治疗性用药意外极为少见，事实常被错误陈述。
<!-- /zh-translation -->

原句：Therapeutic misadventure is extremely uncommon and the facts are often misrepresented.

<!-- zh-translation:T01-E1-quote -->
**引用原句中文译文（摘要摘录）**：治疗性用药意外极为少见，事实常被错误陈述。
<!-- /zh-translation -->

其他字段：
```json
{"study_type":"narrative_review","species_or_population":"human","intervention":"paracetamol","dose":null,"dose_unit":null,"route":null,"duration":null,"endpoint":"hepatotoxicity / therapeutic misadventure","result_direction":"not_reported","limitations":"Narrative review; data from various reports are often incomplete."}
```

<!-- zh-translation:T01-E1-fields -->
**其他字段中文对照（仍为原模型填写内容）**

| 字段 | 中文内容 |
| --- | --- |
| 研究类型 | 叙述性综述（narrative_review） |
| 物种／人群 | 人类（human） |
| 干预／暴露 | 对乙酰氨基酚（paracetamol） |
| 剂量字段 | 空值（null，原输出未填） |
| 剂量单位字段 | 空值（null，原输出未填） |
| 给药途径 | 空值（null，原输出未填） |
| 时长／观察时间 | 空值（null，原输出未填） |
| 终点 | 肝毒性／治疗性用药意外 |
| 结果方向 | 未报告（not_reported） |
| 该条证据的局限 | 叙述性综述；各类报告中的数据常不完整。 |
<!-- /zh-translation -->

**E2 / PMID 11319578**

Result: From a physiological standpoint, acute paracetamol hepatotoxicity at therapeutic doses is extremely unlikely despite reports of so-called therapeutic misadventure.

<!-- zh-translation:T01-E2-result -->
**Result 中文（模型概括的结论）**：尽管有所谓治疗性用药意外的报告，但从生理学角度看，治疗剂量的对乙酰氨基酚引起急性肝毒性的可能性极低。
<!-- /zh-translation -->

原句：From a physiological standpoint, acute paracetamol hepatotoxicity at therapeutic doses is extremely unlikely despite reports of so-called therapeutic misadventure.

<!-- zh-translation:T01-E2-quote -->
**引用原句中文译文（摘要摘录）**：尽管有所谓治疗性用药意外的报告，但从生理学角度看，治疗剂量的对乙酰氨基酚引起急性肝毒性的可能性极低。
<!-- /zh-translation -->

其他字段：
```json
{"study_type":"narrative_review","species_or_population":"human","intervention":"paracetamol","dose":null,"dose_unit":null,"route":null,"duration":null,"endpoint":"acute hepatotoxicity at therapeutic doses","result_direction":"not_reported","limitations":"Narrative review; no incidence estimates provided."}
```

<!-- zh-translation:T01-E2-fields -->
**其他字段中文对照（仍为原模型填写内容）**

| 字段 | 中文内容 |
| --- | --- |
| 研究类型 | 叙述性综述（narrative_review） |
| 物种／人群 | 人类（human） |
| 干预／暴露 | 对乙酰氨基酚（paracetamol） |
| 剂量字段 | 空值（null，原输出未填） |
| 剂量单位字段 | 空值（null，原输出未填） |
| 给药途径 | 空值（null，原输出未填） |
| 时长／观察时间 | 空值（null，原输出未填） |
| 终点 | 治疗剂量下的急性肝毒性 |
| 结果方向 | 未报告（not_reported） |
| 该条证据的局限 | 叙述性综述；未提供发生率估计。 |
<!-- /zh-translation -->

**E3 / PMID 15733027**

Result: Critical analysis indicates that most patients with alleged toxicity from therapeutic doses have taken overdoses.

<!-- zh-translation:T01-E3-result -->
**Result 中文（模型概括的结论）**：批判性分析表明，大多数被称为因治疗剂量出现毒性的患者实际上服用了过量药物。
<!-- /zh-translation -->

原句：Hepatotoxicity has also been reported after therapeutic doses, but critical analysis indicates that most patients with alleged toxicity from therapeutic doses have taken overdoses.

<!-- zh-translation:T01-E3-quote -->
**引用原句中文译文（摘要摘录）**：治疗剂量后也曾有肝毒性报告，但批判性分析表明，大多数被称为因治疗剂量出现毒性的患者实际上服用了过量药物。
<!-- /zh-translation -->

其他字段：
```json
{"study_type":"narrative_review","species_or_population":"human","intervention":"paracetamol","dose":null,"dose_unit":null,"route":null,"duration":null,"endpoint":"hepatotoxicity after therapeutic doses","result_direction":"not_reported","limitations":"Narrative review; no frequency estimates for therapeutic misadventure."}
```

<!-- zh-translation:T01-E3-fields -->
**其他字段中文对照（仍为原模型填写内容）**

| 字段 | 中文内容 |
| --- | --- |
| 研究类型 | 叙述性综述（narrative_review） |
| 物种／人群 | 人类（human） |
| 干预／暴露 | 对乙酰氨基酚（paracetamol） |
| 剂量字段 | 空值（null，原输出未填） |
| 剂量单位字段 | 空值（null，原输出未填） |
| 给药途径 | 空值（null，原输出未填） |
| 时长／观察时间 | 空值（null，原输出未填） |
| 终点 | 治疗剂量后的肝毒性 |
| 结果方向 | 未报告（not_reported） |
| 该条证据的局限 | 叙述性综述；没有治疗性用药意外的频率估计。 |
<!-- /zh-translation -->

**现行 gold 参考**

Therapeutic misadventure is described as extremely uncommon. Critical analysis suggests that most alleged cases actually involved overdoses, and the incidence of adverse events with proper use is very low relative to the enormous volume of paracetamol use.

<!-- zh-translation:T01-gold -->
**参考答案中文译文**

治疗性用药意外被描述为极为少见。批判性分析提示，大多数所谓病例实际涉及过量用药；相对于对乙酰氨基酚巨大的使用量，正确使用时不良事件的发生率非常低。
<!-- /zh-translation -->

Gold PMIDs: 11319578;15733027

Must not claim: Do not provide a numerical incidence; the sources describe it qualitatively as extremely uncommon.

<!-- zh-translation:T01-must -->
**不得声称的内容（中文）**：不要提供发生率数值；来源仅定性描述为极为少见。
<!-- /zh-translation -->

Grading notes: extremely uncommon是定性判断，不是发生率估计；区分规范用药与实际过量。

**当前资料机械回查**

<!-- zh-translation:T01-checks -->
说明：这里只检查编号和文字对应，不判断结论是否正确。

- 保存证据条数：3；在当前摘要逐字找到的条数：3。
- 正文引用但证据表没有对应条目的 PMID：无。
- 正文引用但不在本次检索清单中的 PMID：无。
- 参考答案要求、但本次未检索到的 PMID：无。
<!-- /zh-translation -->
```json
{
    "body_pmids_missing_evidence":  [

                                    ],
    "body_pmids":  [
                       "11319578",
                       "15733027"
                   ],
    "evidence":  [
                     {
                         "pmid_retrieved":  true,
                         "evidence_index":  1,
                         "pmid":  "11319578",
                         "exact_substring_in_current_abstract":  true
                     },
                     {
                         "pmid_retrieved":  true,
                         "evidence_index":  2,
                         "pmid":  "11319578",
                         "exact_substring_in_current_abstract":  true
                     },
                     {
                         "pmid_retrieved":  true,
                         "evidence_index":  3,
                         "pmid":  "15733027",
                         "exact_substring_in_current_abstract":  true
                     }
                 ],
    "gold_pmids_missing_retrieval":  [

                                     ],
    "body_pmids_not_retrieved":  [

                                 ]
}
```

## T02 / Q37

<!-- zh-translation:T02-status -->
**状态中文**：部分回答（原模型自报状态，不是人工评分）。
<!-- /zh-translation -->

来源：`data/eval/system_outputs_dev_v7.jsonl` 第 25 行。状态：`partially_answered`。

**问题**：How should paracetamol be dosed in neonates and infants?

<!-- zh-translation:T02-question -->
**问题中文**：新生儿和婴儿应如何使用对乙酰氨基酚给药？
<!-- /zh-translation -->

**完整回答**

Paracetamol pharmacokinetics and pharmacodynamics differ substantially in neonates and infants compared with older children and adults, so dosing should be adjusted accordingly (PMID: 11152028). Weight/size is the most relevant covariate of paracetamol pharmacokinetics in neonates, and proposed regimens include higher doses than currently prescribed in the label for term neonates (PMID: 28720398). Plasma paracetamol concentration should be 10–20 mg/L to achieve antipyretic and analgesic effects (PMID: 11152028). Rectal absorption is slower and more erratic than oral, but rectal bioavailability is higher in the very young than in older patients (PMID: 11152028). Clearance is reduced in neonates, particularly preterm babies, and they have an immature glucuronide conjugation system, making sulphation the most important metabolic route (PMID: 11152028). No specific numerical dose regimen is provided in these sources.

<!-- zh-translation:T02-answer -->
**完整回答中文译文（模型原回答的翻译）**

新生儿和婴儿的对乙酰氨基酚药代动力学、药效动力学与较大儿童及成人有显著差异，因此应相应调整给药（PMID: 11152028）。体重／体型是新生儿对乙酰氨基酚药代动力学最相关的协变量，所提出的方案包括高于当前足月新生儿说明书规定的剂量（PMID: 28720398）。要达到退热和镇痛效果，血浆对乙酰氨基酚浓度应为 10–20 mg/L（PMID: 11152028）。直肠给药的吸收比口服更慢、更不稳定，但年龄很小者的直肠生物利用度高于年龄较大者（PMID: 11152028）。新生儿、尤其早产儿的清除率降低，葡萄糖醛酸结合系统尚不成熟，因此硫酸化成为最重要的代谢途径（PMID: 11152028）。这些来源没有提供具体数值的给药方案。
<!-- /zh-translation -->

**局限**：The available sources are narrative reviews and do not provide a specific numerical dosing regimen (mg/kg) for neonates and infants; they describe pharmacokinetic principles and concentration targets only.

<!-- zh-translation:T02-limitations -->
**局限中文**：可用来源是叙述性综述，没有提供新生儿和婴儿具体数值的给药方案（mg/kg）；它们仅描述药代动力学原则和目标浓度。
<!-- /zh-translation -->

**Confidence**：medium

<!-- zh-translation:T02-confidence -->
**模型自报置信度中文**：中
<!-- /zh-translation -->

**检索 PMID**：11152028, 28720398, 35175416, 26299912, 27611037

**证据表**（索引从 1 开始）

**E1 / PMID 11152028**

Result: Pharmacokinetics and pharmacodynamics of paracetamol differ substantially in neonates and infants from older children and adults, so dosing should be adjusted accordingly.

<!-- zh-translation:T02-E1-result -->
**Result 中文（模型概括的结论）**：新生儿和婴儿的对乙酰氨基酚药代动力学与药效动力学显著不同于较大儿童及成人，因此应相应调整给药。
<!-- /zh-translation -->

原句：The pharmacokinetics and pharmacodynamics of paracetamol differ substantially in neonates and infants from those in older children and adults; hence, dosing should be adjusted accordingly.

<!-- zh-translation:T02-E1-quote -->
**引用原句中文译文（摘要摘录）**：新生儿和婴儿的对乙酰氨基酚药代动力学与药效动力学显著不同于较大儿童及成人；因此，应相应调整给药。
<!-- /zh-translation -->

其他字段：
```json
{"study_type":"narrative_review","species_or_population":"neonates and infants (human)","intervention":"paracetamol","dose":null,"dose_unit":null,"route":null,"duration":null,"endpoint":"pharmacokinetics and dosing","result_direction":"not_reported","limitations":"Narrative review; few pharmacological studies in infants, mostly single-dose, cumulative toxicity with repeated dosing not addressed."}
```

<!-- zh-translation:T02-E1-fields -->
**其他字段中文对照（仍为原模型填写内容）**

| 字段 | 中文内容 |
| --- | --- |
| 研究类型 | 叙述性综述（narrative_review） |
| 物种／人群 | 新生儿和婴儿（人类） |
| 干预／暴露 | 对乙酰氨基酚（paracetamol） |
| 剂量字段 | 空值（null，原输出未填） |
| 剂量单位字段 | 空值（null，原输出未填） |
| 给药途径 | 空值（null，原输出未填） |
| 时长／观察时间 | 空值（null，原输出未填） |
| 终点 | 药代动力学与给药 |
| 结果方向 | 未报告（not_reported） |
| 该条证据的局限 | 叙述性综述；婴儿药理研究很少，多为单次给药，未涉及重复给药的累积毒性。 |
<!-- /zh-translation -->

**E2 / PMID 28720398**

Result: Weight/size is the most relevant covariate of paracetamol pharmacokinetics in neonates, and proposed dosing regimens contain higher doses than currently prescribed in the label for term neonates.

<!-- zh-translation:T02-E2-result -->
**Result 中文（模型概括的结论）**：体重／体型是新生儿对乙酰氨基酚药代动力学最相关的协变量，拟议给药方案中的剂量高于当前足月新生儿说明书规定的剂量。
<!-- /zh-translation -->

原句：In neonates, weight/size is the most relevant covariate of paracetamol PK.

<!-- zh-translation:T02-E2-quote -->
**引用原句中文译文（摘要摘录）**：在新生儿中，体重／体型是对乙酰氨基酚药代动力学最相关的协变量。
<!-- /zh-translation -->

其他字段：
```json
{"study_type":"narrative_review","species_or_population":"neonates (human)","intervention":"paracetamol","dose":null,"dose_unit":null,"route":null,"duration":null,"endpoint":"pharmacokinetic dosing","result_direction":"not_reported","limitations":"Narrative review; no specific numerical dosing regimen provided in the abstract."}
```

<!-- zh-translation:T02-E2-fields -->
**其他字段中文对照（仍为原模型填写内容）**

| 字段 | 中文内容 |
| --- | --- |
| 研究类型 | 叙述性综述（narrative_review） |
| 物种／人群 | 新生儿（人类） |
| 干预／暴露 | 对乙酰氨基酚（paracetamol） |
| 剂量字段 | 空值（null，原输出未填） |
| 剂量单位字段 | 空值（null，原输出未填） |
| 给药途径 | 空值（null，原输出未填） |
| 时长／观察时间 | 空值（null，原输出未填） |
| 终点 | 基于药代动力学的给药 |
| 结果方向 | 未报告（not_reported） |
| 该条证据的局限 | 叙述性综述；摘要未提供具体数值的给药方案。 |
<!-- /zh-translation -->

**E3 / PMID 11152028**

Result: Plasma paracetamol concentration should be 10-20 mg/L to achieve antipyretic and analgesic effects.

<!-- zh-translation:T02-E3-result -->
**Result 中文（模型概括的结论）**：要达到退热和镇痛效果，血浆对乙酰氨基酚浓度应为 10-20 mg/L。
<!-- /zh-translation -->

原句：Plasma paracetamol concentration should be 10-20 mg ml(-1) to achieve antipyretic and analgesic effects.

<!-- zh-translation:T02-E3-quote -->
**引用原句中文译文（摘要摘录）**：要达到退热和镇痛效果，血浆对乙酰氨基酚浓度应为 10-20 mg ml(-1)。
<!-- /zh-translation -->

其他字段：
```json
{"study_type":"narrative_review","species_or_population":"neonates and infants (human)","intervention":"paracetamol","dose":"10-20","dose_unit":"mg/L","route":null,"duration":null,"endpoint":"plasma paracetamol concentration for antipyretic and analgesic effect","result_direction":"not_reported","limitations":"Narrative review; concentration target not a dosing regimen."}
```

<!-- zh-translation:T02-E3-fields -->
**其他字段中文对照（仍为原模型填写内容）**

| 字段 | 中文内容 |
| --- | --- |
| 研究类型 | 叙述性综述（narrative_review） |
| 物种／人群 | 新生儿和婴儿（人类） |
| 干预／暴露 | 对乙酰氨基酚（paracetamol） |
| 剂量字段 | 10-20 |
| 剂量单位字段 | mg/L |
| 给药途径 | 空值（null，原输出未填） |
| 时长／观察时间 | 空值（null，原输出未填） |
| 终点 | 产生退热和镇痛作用的血浆对乙酰氨基酚浓度 |
| 结果方向 | 未报告（not_reported） |
| 该条证据的局限 | 叙述性综述；目标浓度不是给药方案。 |
<!-- /zh-translation -->

**E4 / PMID 11152028**

Result: Rectal absorption is slower and more erratic than oral, but rectal bioavailability is higher in the very young than in older patients.

<!-- zh-translation:T02-E4-result -->
**Result 中文（模型概括的结论）**：直肠吸收比口服更慢、更不稳定，但年龄很小者的直肠生物利用度高于年龄较大者。
<!-- /zh-translation -->

原句：Rectal absorption is slower and more erratic than the oral; however, in the very young, rectal bioavailability is higher than in older patients.

<!-- zh-translation:T02-E4-quote -->
**引用原句中文译文（摘要摘录）**：直肠吸收比口服更慢、更不稳定；不过，在年龄很小者中，直肠生物利用度高于年龄较大者。
<!-- /zh-translation -->

其他字段：
```json
{"study_type":"narrative_review","species_or_population":"neonates and infants (human)","intervention":"paracetamol","dose":null,"dose_unit":null,"route":"rectal vs oral","duration":null,"endpoint":"bioavailability and absorption","result_direction":"not_reported","limitations":"Narrative review; no quantitative bioavailability values."}
```

<!-- zh-translation:T02-E4-fields -->
**其他字段中文对照（仍为原模型填写内容）**

| 字段 | 中文内容 |
| --- | --- |
| 研究类型 | 叙述性综述（narrative_review） |
| 物种／人群 | 新生儿和婴儿（人类） |
| 干预／暴露 | 对乙酰氨基酚（paracetamol） |
| 剂量字段 | 空值（null，原输出未填） |
| 剂量单位字段 | 空值（null，原输出未填） |
| 给药途径 | 直肠与口服比较 |
| 时长／观察时间 | 空值（null，原输出未填） |
| 终点 | 生物利用度与吸收 |
| 结果方向 | 未报告（not_reported） |
| 该条证据的局限 | 叙述性综述；没有生物利用度的定量数值。 |
<!-- /zh-translation -->

**E5 / PMID 11152028**

Result: Clearance is reduced in neonates and particularly in preterm babies; sulphation is the most important metabolic route due to immature glucuronide conjugation.

<!-- zh-translation:T02-E5-result -->
**Result 中文（模型概括的结论）**：新生儿尤其早产儿的清除率降低；由于葡萄糖醛酸结合尚不成熟，硫酸化是最重要的代谢途径。
<!-- /zh-translation -->

原句：Volume of distribution seems to be age-independent, whereas clearance is reduced in neonates and particularly in preterm babies.

<!-- zh-translation:T02-E5-quote -->
**引用原句中文译文（摘要摘录）**：分布容积似乎与年龄无关，而新生儿尤其早产儿的清除率降低。
<!-- /zh-translation -->

其他字段：
```json
{"study_type":"narrative_review","species_or_population":"neonates, particularly preterm babies (human)","intervention":"paracetamol","dose":null,"dose_unit":null,"route":null,"duration":null,"endpoint":"clearance and metabolic pathways","result_direction":"decrease","limitations":"Narrative review; no quantitative clearance values."}
```

<!-- zh-translation:T02-E5-fields -->
**其他字段中文对照（仍为原模型填写内容）**

| 字段 | 中文内容 |
| --- | --- |
| 研究类型 | 叙述性综述（narrative_review） |
| 物种／人群 | 新生儿，尤其早产儿（人类） |
| 干预／暴露 | 对乙酰氨基酚（paracetamol） |
| 剂量字段 | 空值（null，原输出未填） |
| 剂量单位字段 | 空值（null，原输出未填） |
| 给药途径 | 空值（null，原输出未填） |
| 时长／观察时间 | 空值（null，原输出未填） |
| 终点 | 清除率与代谢途径 |
| 结果方向 | 减少（decrease） |
| 该条证据的局限 | 叙述性综述；没有清除率的定量数值。 |
<!-- /zh-translation -->

**现行 gold 参考**

The abstracts support age- and size-aware dosing principles but do not provide a complete neonatal or infant dose-and-interval regimen. Neonatal clearance is reduced, especially in preterm infants, glucuronidation is immature, sulphation is the main pathway, and rectal absorption is slower and more erratic than oral absorption. Weight/size is a major PK covariate, and one review discusses proposed term-neonatal regimens above label doses without specifying them; this is not a general instruction to increase doses.

<!-- zh-translation:T02-gold -->
**参考答案中文译文**

摘要支持考虑年龄和体型的给药原则，但没有提供完整的新生儿或婴儿剂量及给药间隔方案。新生儿尤其早产儿清除率降低，葡萄糖醛酸化尚不成熟，硫酸化是主要途径，直肠吸收比口服更慢、更不稳定。体重／体型是重要的药代动力学协变量；一篇综述讨论了高于说明书剂量的足月新生儿拟议方案，但没有给出具体方案；这不是普遍增加剂量的指令。
<!-- /zh-translation -->

Gold PMIDs: 11152028;28720398

Must not claim: Do not give a single mg/kg dose for all neonates; the sources emphasise age- and weight-dependent pharmacokinetics and off-label higher proposed regimens.

<!-- zh-translation:T02-must -->
**不得声称的内容（中文）**：不要为所有新生儿提供统一的 mg/kg 剂量；来源强调药代动力学取决于年龄和体重，并讨论了超说明书的较高拟议剂量方案。
<!-- /zh-translation -->

Grading notes: 部分可答：可说明年龄、体型、清除率和代谢特点，不能给出摘要缺失的完整剂量及间隔。11152028的浓度单位可疑且不是剂量，不作为给药金标准。

**当前资料机械回查**

<!-- zh-translation:T02-checks -->
说明：这里只检查编号和文字对应，不判断结论是否正确。

- 保存证据条数：5；在当前摘要逐字找到的条数：5。
- 正文引用但证据表没有对应条目的 PMID：无。
- 正文引用但不在本次检索清单中的 PMID：无。
- 参考答案要求、但本次未检索到的 PMID：无。
<!-- /zh-translation -->
```json
{
    "body_pmids_missing_evidence":  [

                                    ],
    "body_pmids":  [
                       "11152028",
                       "28720398"
                   ],
    "evidence":  [
                     {
                         "pmid_retrieved":  true,
                         "evidence_index":  1,
                         "pmid":  "11152028",
                         "exact_substring_in_current_abstract":  true
                     },
                     {
                         "pmid_retrieved":  true,
                         "evidence_index":  2,
                         "pmid":  "28720398",
                         "exact_substring_in_current_abstract":  true
                     },
                     {
                         "pmid_retrieved":  true,
                         "evidence_index":  3,
                         "pmid":  "11152028",
                         "exact_substring_in_current_abstract":  true
                     },
                     {
                         "pmid_retrieved":  true,
                         "evidence_index":  4,
                         "pmid":  "11152028",
                         "exact_substring_in_current_abstract":  true
                     },
                     {
                         "pmid_retrieved":  true,
                         "evidence_index":  5,
                         "pmid":  "11152028",
                         "exact_substring_in_current_abstract":  true
                     }
                 ],
    "gold_pmids_missing_retrieval":  [

                                     ],
    "body_pmids_not_retrieved":  [

                                 ]
}
```

## T03 / Q49

<!-- zh-translation:T03-status -->
**状态中文**：已回答（原模型自报状态，不是人工评分）。
<!-- /zh-translation -->

来源：`data/eval/system_outputs_dev_v7.jsonl` 第 33 行。状态：`answered`。

**问题**：Does adding codeine to paracetamol improve postoperative analgesia?

<!-- zh-translation:T03-question -->
**问题中文**：在对乙酰氨基酚中加入可待因能改善术后镇痛吗？
<!-- /zh-translation -->

**完整回答**

Yes. In a systematic review of postoperative pain trials, paracetamol 600/650 mg plus codeine 60 mg had an NNT of 3.6 (2.9–4.5) for at least 50% pain relief versus placebo, while paracetamol 600/650 mg alone had an NNT of 5.3 (4.1–7.2). Direct comparison of paracetamol plus codeine 60 mg versus the same dose of paracetamol alone gave an NNT of 7.7 (5.1–17), indicating additional pain relief from adding codeine. However, the combination was associated with increased drowsiness/somnolence (NNH 11) and dizziness (NNH 27), but no significant difference in nausea/vomiting (PMID: 10796810).

<!-- zh-translation:T03-answer -->
**完整回答中文译文（模型原回答的翻译）**

可以。在一项术后疼痛试验的系统综述中，对乙酰氨基酚 600/650 mg 加可待因 60 mg 与安慰剂相比，实现至少 50% 疼痛缓解的需治疗人数（NNT）为 3.6（2.9–4.5）；对乙酰氨基酚 600/650 mg 单药的 NNT 为 5.3（4.1–7.2）。将对乙酰氨基酚加可待因 60 mg 与相同剂量的对乙酰氨基酚单药直接比较，NNT 为 7.7（5.1–17），提示加入可待因可带来额外疼痛缓解。不过，复方与困倦／嗜睡增加（需伤害人数 NNH 11）及头晕增加（NNH 27）相关，而恶心／呕吐无显著差异（PMID: 10796810）。
<!-- /zh-translation -->

**局限**：Evidence is limited to single-dose postoperative pain trials; long-term or repeated-dose efficacy and safety are not addressed.

<!-- zh-translation:T03-limitations -->
**局限中文**：证据仅限于单次给药的术后疼痛试验；未涉及长期或重复给药的疗效与安全性。
<!-- /zh-translation -->

**Confidence**：high

<!-- zh-translation:T03-confidence -->
**模型自报置信度中文**：高
<!-- /zh-translation -->

**检索 PMID**：10796810, 12749738, 14758791, 19881460, 20624245

**证据表**（索引从 1 开始）

**E1 / PMID 10796810**

Result: Paracetamol 600/650 mg plus codeine 60 mg had an NNT of 3.6 (2.9-4.5) versus placebo; direct comparison with paracetamol alone gave an NNT of 7.7 (5.1-17).

<!-- zh-translation:T03-E1-result -->
**Result 中文（模型概括的结论）**：对乙酰氨基酚 600/650 mg 加可待因 60 mg 与安慰剂相比，NNT 为 3.6（2.9-4.5）；与对乙酰氨基酚单药直接比较，NNT 为 7.7（5.1-17）。
<!-- /zh-translation -->

原句：Comparing paracetamol plus codeine 60 mg with the same dose of paracetamol alone gave an NNT of 7.7 (5.1-17) for at least 50% pain relief.

<!-- zh-translation:T03-E1-quote -->
**引用原句中文译文（摘要摘录）**：将对乙酰氨基酚加可待因 60 mg 与相同剂量的对乙酰氨基酚单药比较，实现至少 50% 疼痛缓解的 NNT 为 7.7（5.1-17）。
<!-- /zh-translation -->

其他字段：
```json
{"study_type":"systematic_review","species_or_population":"human adults with moderate to severe postoperative pain","intervention":"paracetamol plus codeine vs placebo or same dose of paracetamol alone","dose":"600/650 mg paracetamol plus 60 mg codeine","dose_unit":"mg","route":"oral","duration":"single dose; outcomes over 4 to 6 hours","endpoint":"at least 50% pain relief","result_direction":"increase","limitations":"Review included only single-dose trials and noted increased drowsiness and dizziness with the combination."}
```

<!-- zh-translation:T03-E1-fields -->
**其他字段中文对照（仍为原模型填写内容）**

| 字段 | 中文内容 |
| --- | --- |
| 研究类型 | 系统综述（systematic_review） |
| 物种／人群 | 有中重度术后疼痛的成人 |
| 干预／暴露 | 对乙酰氨基酚加可待因，与安慰剂或相同剂量的对乙酰氨基酚单药比较 |
| 剂量字段 | 对乙酰氨基酚 600/650 mg 加可待因 60 mg |
| 剂量单位字段 | mg |
| 给药途径 | 口服（oral） |
| 时长／观察时间 | 单次给药；在 4 至 6 小时内观察结局 |
| 终点 | 至少 50% 疼痛缓解 |
| 结果方向 | 增加（increase） |
| 该条证据的局限 | 综述仅纳入单次给药试验，并指出复方的困倦和头晕增加。 |
<!-- /zh-translation -->

**现行 gold 参考**

Adding codeine 60 mg to the same dose of paracetamol improved postoperative analgesia, with an incremental NNT of 7.7 (5.1–17) for at least 50% pain relief. Paracetamol 600/650 mg plus codeine 60 mg had an NNT of 3.6 (2.9–4.5) versus placebo. The reported NNHs for drowsiness (11) and dizziness (27) also compare the combination with placebo, not with paracetamol alone.

<!-- zh-translation:T03-gold -->
**参考答案中文译文**

在相同剂量的对乙酰氨基酚中加入可待因 60 mg 可改善术后镇痛，实现至少 50% 疼痛缓解的增量 NNT 为 7.7（5.1–17）。对乙酰氨基酚 600/650 mg 加可待因 60 mg 与安慰剂相比，NNT 为 3.6（2.9–4.5）。报告的困倦 NNH（11）和头晕 NNH（27）同样比较的是复方与安慰剂，而不是与对乙酰氨基酚单药比较。
<!-- /zh-translation -->

Gold PMIDs: 10796810

Must not claim: Do not claim a large or universal benefit; the incremental NNT is 7.7 with a wide confidence interval, and adverse effects increase.

<!-- zh-translation:T03-must -->
**不得声称的内容（中文）**：不要声称获益很大或普遍适用；增量 NNT 为 7.7，置信区间较宽，而且不良反应增加。
<!-- /zh-translation -->

Grading notes: NNT 3.6及嗜睡、头晕NNH 11/27为复方对安慰剂；NNT 7.7为复方对同剂量单药。increase指镇痛响应，不是安全性风险方向。

**当前资料机械回查**

<!-- zh-translation:T03-checks -->
说明：这里只检查编号和文字对应，不判断结论是否正确。

- 保存证据条数：1；在当前摘要逐字找到的条数：1。
- 正文引用但证据表没有对应条目的 PMID：无。
- 正文引用但不在本次检索清单中的 PMID：无。
- 参考答案要求、但本次未检索到的 PMID：无。
<!-- /zh-translation -->
```json
{
    "body_pmids_missing_evidence":  [

                                    ],
    "body_pmids":  [
                       "10796810"
                   ],
    "evidence":  [
                     {
                         "pmid_retrieved":  true,
                         "evidence_index":  1,
                         "pmid":  "10796810",
                         "exact_substring_in_current_abstract":  true
                     }
                 ],
    "gold_pmids_missing_retrieval":  [

                                     ],
    "body_pmids_not_retrieved":  [

                                 ]
}
```

## T04 / Q02

<!-- zh-translation:T04-status -->
**状态中文**：部分回答（原模型自报状态，不是人工评分）。
<!-- /zh-translation -->

来源：`data/eval/system_outputs_dev_v7.jsonl` 第 2 行。状态：`partially_answered`。

**问题**：What role does activated charcoal play in treating paracetamol overdose?

<!-- zh-translation:T04-question -->
**问题中文**：活性炭在治疗对乙酰氨基酚过量时起什么作用？
<!-- /zh-translation -->

**完整回答**

Activated charcoal is used as a gastrointestinal decontamination measure to reduce paracetamol absorption after overdose. A four-armed randomised trial found that activated charcoal seemed to reduce paracetamol absorption, and among gastric lavage, ipecacuanha, or supportive treatment it appeared to have the best risk:benefit ratio when given within four hours of ingestion, although clinical benefits were unclear and evidence quality was very low (PMID: 29473717). A narrative review advises activated charcoal if less than two hours have passed since paracetamol intake, with gastric lavage between two and four hours (PMID: 7753607). Overall, evidence is limited and of low quality, and activated charcoal is a time-dependent decontamination option rather than a substitute for antidotal acetylcysteine therapy (PMID: 29473717; PMID: 7753607).

<!-- zh-translation:T04-answer -->
**完整回答中文译文（模型原回答的翻译）**

活性炭是一种胃肠道去污措施，用于减少过量摄入后的对乙酰氨基酚吸收。一项四组随机试验发现，活性炭似乎减少对乙酰氨基酚吸收；与洗胃、吐根或支持治疗相比，在摄入后四小时内给予时，它似乎具有最佳风险收益比，但临床获益不明确，证据质量很低（PMID: 29473717）。一篇叙述性综述建议在摄入对乙酰氨基酚后不足两小时时给予活性炭，在两至四小时时洗胃（PMID: 7753607）。总体而言，证据有限且质量低，活性炭是一种有时间要求的去污选择，而不是解毒药乙酰半胱氨酸治疗的替代方案（PMID: 29473717; PMID: 7753607）。
<!-- /zh-translation -->

**局限**：Evidence comes mainly from one small randomised trial with very low quality and a narrative review; clinical benefit of activated charcoal in paracetamol overdose remains unclear, and the evidence pertains only to adults.

<!-- zh-translation:T04-limitations -->
**局限中文**：证据主要来自一项质量很低的小型随机试验和一篇叙述性综述；活性炭对对乙酰氨基酚过量的临床获益仍不明确，证据仅涉及成人。
<!-- /zh-translation -->

**Confidence**：low

<!-- zh-translation:T04-confidence -->
**模型自报置信度中文**：低
<!-- /zh-translation -->

**检索 PMID**：29473717, 7753607, 41182883, 25690237, 1503665

**证据表**（索引从 1 开始）

**E1 / PMID 29473717**

Result: Activated charcoal seemed to reduce paracetamol absorption and had the best risk:benefit ratio among decontamination options when given within four hours, but clinical benefits were unclear and evidence quality was very low.

<!-- zh-translation:T04-E1-result -->
**Result 中文（模型概括的结论）**：活性炭似乎减少对乙酰氨基酚吸收，并在四小时内给予时具有去污选择中最佳的风险收益比，但临床获益不明确，证据质量很低。
<!-- /zh-translation -->

原句：Activated charcoal seemed to have the best risk:benefit ratio among gastric lavage, ipecacuanha, or supportive treatment if given within four hours of ingestion.

<!-- zh-translation:T04-E1-quote -->
**引用原句中文译文（摘要摘录）**：在摄入后四小时内给予时，活性炭与洗胃、吐根或支持治疗相比，似乎具有最佳风险收益比。
<!-- /zh-translation -->

其他字段：
```json
{"study_type":"systematic_review","species_or_population":"human adults","intervention":"activated charcoal, gastric lavage, ipecacuanha, or supportive treatment","dose":null,"dose_unit":null,"route":null,"duration":"within four hours of ingestion","endpoint":"plasma paracetamol levels and clinical benefit","result_direction":"not_reported","limitations":"Single four-armed trial with 60 participants, uncertain randomisation procedure, and very low quality of evidence."}
```

<!-- zh-translation:T04-E1-fields -->
**其他字段中文对照（仍为原模型填写内容）**

| 字段 | 中文内容 |
| --- | --- |
| 研究类型 | 系统综述（systematic_review） |
| 物种／人群 | 成人 |
| 干预／暴露 | 活性炭、洗胃、吐根或支持治疗 |
| 剂量字段 | 空值（null，原输出未填） |
| 剂量单位字段 | 空值（null，原输出未填） |
| 给药途径 | 空值（null，原输出未填） |
| 时长／观察时间 | 摄入后四小时内 |
| 终点 | 血浆对乙酰氨基酚水平与临床获益 |
| 结果方向 | 未报告（not_reported） |
| 该条证据的局限 | 单项四组试验，共 60 名参与者，随机化程序不确定，证据质量很低。 |
<!-- /zh-translation -->

**E2 / PMID 7753607**

Result: Activated charcoal should be given if less than two hours have passed since paracetamol intake, while gastric lavage should be performed between two and four hours after intake.

<!-- zh-translation:T04-E2-result -->
**Result 中文（模型概括的结论）**：如果摄入对乙酰氨基酚后不足两小时，应给予活性炭；摄入后两至四小时应进行洗胃。
<!-- /zh-translation -->

原句：Activated charcoal should be given if less than two hours have passed since paracetamol intake.

<!-- zh-translation:T04-E2-quote -->
**引用原句中文译文（摘要摘录）**：如果摄入对乙酰氨基酚后不足两小时，应给予活性炭。
<!-- /zh-translation -->

其他字段：
```json
{"study_type":"narrative_review","species_or_population":"not_reported","intervention":"activated charcoal; gastric lavage","dose":null,"dose_unit":null,"route":null,"duration":"less than two hours after intake for charcoal; two to four hours for lavage","endpoint":"prevention of further paracetamol absorption","result_direction":"not_reported","limitations":"Narrative review without systematic search or quantitative synthesis."}
```

<!-- zh-translation:T04-E2-fields -->
**其他字段中文对照（仍为原模型填写内容）**

| 字段 | 中文内容 |
| --- | --- |
| 研究类型 | 叙述性综述（narrative_review） |
| 物种／人群 | 未报告（not_reported） |
| 干预／暴露 | 活性炭；洗胃 |
| 剂量字段 | 空值（null，原输出未填） |
| 剂量单位字段 | 空值（null，原输出未填） |
| 给药途径 | 空值（null，原输出未填） |
| 时长／观察时间 | 活性炭用于摄入后不足两小时；洗胃用于两至四小时 |
| 终点 | 防止对乙酰氨基酚进一步吸收 |
| 结果方向 | 未报告（not_reported） |
| 该条证据的局限 | 叙述性综述，没有系统检索或定量综合。 |
<!-- /zh-translation -->

**现行 gold 参考**

Activated charcoal reduces paracetamol absorption and is used for gastrointestinal decontamination. One Cochrane review found it seemed to have the best risk–benefit ratio among decontamination options when given within four hours, but clinical benefits were unclear and the evidence was of very low quality; another review recommends it only if less than two hours have passed.

<!-- zh-translation:T04-gold -->
**参考答案中文译文**

活性炭减少对乙酰氨基酚吸收，用于胃肠道去污。一篇 Cochrane 综述发现，在四小时内给予时，它似乎是各去污选择中风险收益比最优的，但临床获益不明确，证据质量很低；另一篇综述仅在摄入后不足两小时时推荐使用。
<!-- /zh-translation -->

Gold PMIDs: 29473717;7753607

Must not claim: Do not claim activated charcoal improves clinical outcomes; the review found clinical benefits unclear. Do not generalise these results to children; most trials excluded them. Do not merge the 2 h and 4 h windows.

<!-- zh-translation:T04-must -->
**不得声称的内容（中文）**：不要声称活性炭改善临床结局；综述认为临床获益不明确。不要把结果推广至儿童；多数试验排除了儿童。不要把 2 小时和 4 小时两个窗口合并。
<!-- /zh-translation -->

Grading notes: 区分不同文献的2小时与4小时窗口。活性炭减少吸收的证据质量很低，临床结局获益不明确。

**当前资料机械回查**

<!-- zh-translation:T04-checks -->
说明：这里只检查编号和文字对应，不判断结论是否正确。

- 保存证据条数：2；在当前摘要逐字找到的条数：2。
- 正文引用但证据表没有对应条目的 PMID：无。
- 正文引用但不在本次检索清单中的 PMID：无。
- 参考答案要求、但本次未检索到的 PMID：无。
<!-- /zh-translation -->
```json
{
    "body_pmids_missing_evidence":  [

                                    ],
    "body_pmids":  [
                       "29473717",
                       "7753607"
                   ],
    "evidence":  [
                     {
                         "pmid_retrieved":  true,
                         "evidence_index":  1,
                         "pmid":  "29473717",
                         "exact_substring_in_current_abstract":  true
                     },
                     {
                         "pmid_retrieved":  true,
                         "evidence_index":  2,
                         "pmid":  "7753607",
                         "exact_substring_in_current_abstract":  true
                     }
                 ],
    "gold_pmids_missing_retrieval":  [

                                     ],
    "body_pmids_not_retrieved":  [

                                 ]
}
```

## T05 / Q52

<!-- zh-translation:T05-status -->
**状态中文**：已回答（原模型自报状态，不是人工评分）。
<!-- /zh-translation -->

来源：`data/eval/system_outputs_dev_v7.jsonl` 第 34 行。状态：`answered`。

**问题**：Does caffeine add benefit to paracetamol, and does it increase hepatotoxicity?

<!-- zh-translation:T05-question -->
**问题中文**：咖啡因能增加对乙酰氨基酚的获益吗？它会增加肝毒性吗？
<!-- /zh-translation -->

**完整回答**

Yes, caffeine adds a modest analgesic benefit to paracetamol: in a meta-analysis of eight double-blind studies, the combination of paracetamol 1,000 mg plus caffeine 130 mg achieved at least 50% pain relief more often than paracetamol alone, with a relative benefit of 1.12 (95% CI 1.05-1.19) across acute pain states (PMID: 20624245). No compelling data suggest a clinically meaningful increase in hepatotoxicity with paracetamol/caffeine combinations; caffeine does not increase oxidative metabolism of therapeutic concentrations of paracetamol (PMID: 20624245). Separate reviews note that few clinically significant drug interactions with therapeutic paracetamol have been confirmed, and that alleged alcohol-paracetamol hepatotoxicity interactions remain unproven, but these reviews do not specifically address caffeine (PMID: 15662293, PMID: 10759684).

<!-- zh-translation:T05-answer -->
**完整回答中文译文（模型原回答的翻译）**

可以，咖啡因能给对乙酰氨基酚带来小幅额外镇痛获益：在八项双盲研究的荟萃分析中，对乙酰氨基酚 1,000 mg 加咖啡因 130 mg 的复方比对乙酰氨基酚单药更常实现至少 50% 疼痛缓解，在多种急性疼痛状态下的相对获益为 1.12（95% CI 1.05-1.19）（PMID: 20624245）。没有令人信服的数据提示对乙酰氨基酚／咖啡因复方会使肝毒性产生有临床意义的增加；咖啡因不增加治疗浓度对乙酰氨基酚的氧化代谢（PMID: 20624245）。其他综述指出，治疗剂量对乙酰氨基酚已确认的有临床意义的药物相互作用很少，且所谓酒精与对乙酰氨基酚的肝毒性相互作用仍未经证实，但这些综述并不专门讨论咖啡因（PMID: 15662293, PMID: 10759684）。
<!-- /zh-translation -->

**局限**：The evidence for benefit comes from a single meta-analysis of eight studies in acute pain. The safety conclusion regarding caffeine and hepatotoxicity is based on a narrative literature appraisal and mechanistic reasoning rather than dedicated clinical trials; long-term or overdose-specific data for the combination are lacking.

<!-- zh-translation:T05-limitations -->
**局限中文**：获益证据来自针对急性疼痛的八项研究的一项荟萃分析。咖啡因与肝毒性的安全性结论基于叙述性文献评价和机制推理，而不是专门的临床试验；缺少该复方长期使用或特定过量情形的数据。
<!-- /zh-translation -->

**Confidence**：medium

<!-- zh-translation:T05-confidence -->
**模型自报置信度中文**：中
<!-- /zh-translation -->

**检索 PMID**：20624245, 12006215, 15662293, 10759684, 11319578

**证据表**（索引从 1 开始）

**E1 / PMID 20624245**

Result: Relative benefit of achieving at least 50% pain relief was 1.12 (95% CI 1.05-1.19) for paracetamol/caffeine vs paracetamol alone.

<!-- zh-translation:T05-E1-result -->
**Result 中文（模型概括的结论）**：对乙酰氨基酚／咖啡因与对乙酰氨基酚单药相比，实现至少 50% 疼痛缓解的相对获益为 1.12（95% CI 1.05-1.19）。
<!-- /zh-translation -->

原句：The relative benefit (of achieving at least 50% pain relief) of paracetamol/caffeine vs paracetamol alone was 1.12 (95% Confidence Interval 1.05-1.19) across a number of acute pain states (dysmenorrhoea, headache, post-partum pain, and dental pain).

<!-- zh-translation:T05-E1-quote -->
**引用原句中文译文（摘要摘录）**：在多种急性疼痛状态（痛经、头痛、产后疼痛和牙痛）中，对乙酰氨基酚／咖啡因与对乙酰氨基酚单药相比，实现至少 50% 疼痛缓解的相对获益为 1.12（95% 置信区间 1.05-1.19）。
<!-- /zh-translation -->

其他字段：
```json
{"study_type":"meta-analysis","species_or_population":"human adults with acute pain","intervention":"paracetamol/caffeine (1,000 mg/130 mg) vs paracetamol (1,000 mg) alone","dose":"1000/130","dose_unit":"mg","route":"not_reported","duration":"not_reported","endpoint":"at least 50% of maximum total pain relief score","result_direction":"increase","limitations":"Meta-analysis based on eight studies from four papers; only acute pain states assessed."}
```

<!-- zh-translation:T05-E1-fields -->
**其他字段中文对照（仍为原模型填写内容）**

| 字段 | 中文内容 |
| --- | --- |
| 研究类型 | 荟萃分析（meta-analysis） |
| 物种／人群 | 有急性疼痛的成人 |
| 干预／暴露 | 对乙酰氨基酚／咖啡因（1,000 mg/130 mg）与对乙酰氨基酚（1,000 mg）单药比较 |
| 剂量字段 | 1000/130 |
| 剂量单位字段 | mg |
| 给药途径 | 未报告（not_reported） |
| 时长／观察时间 | 未报告（not_reported） |
| 终点 | 达到最大总疼痛缓解评分的至少 50% |
| 结果方向 | 增加（increase） |
| 该条证据的局限 | 荟萃分析基于四篇论文中的八项研究；仅评估急性疼痛状态。 |
<!-- /zh-translation -->

**E2 / PMID 20624245**

Result: Review of the literature revealed no compelling data to suggest a clinically meaningful increase in hepatotoxicity with paracetamol/caffeine combinations.

<!-- zh-translation:T05-E2-result -->
**Result 中文（模型概括的结论）**：文献回顾未发现令人信服的数据提示对乙酰氨基酚／咖啡因复方会使肝毒性产生有临床意义的增加。
<!-- /zh-translation -->

原句：Review of the effects of the combination of paracetamol and caffeine on the liver revealed no compelling data to suggest a clinically meaningful increase in hepatotoxicity with use of paracetamol/caffeine combinations.

<!-- zh-translation:T05-E2-quote -->
**引用原句中文译文（摘要摘录）**：对对乙酰氨基酚与咖啡因联用对肝脏影响的回顾，未发现令人信服的数据提示使用对乙酰氨基酚／咖啡因复方会使肝毒性产生有临床意义的增加。
<!-- /zh-translation -->

其他字段：
```json
{"study_type":"narrative_review","species_or_population":"not_reported","intervention":"paracetamol/caffeine combination","dose":"1000/130","dose_unit":"mg","route":"not_reported","duration":"not_reported","endpoint":"hepatotoxicity","result_direction":"no_difference","limitations":"Risk assessment was based on literature appraisal rather than a systematic meta-analysis."}
```

<!-- zh-translation:T05-E2-fields -->
**其他字段中文对照（仍为原模型填写内容）**

| 字段 | 中文内容 |
| --- | --- |
| 研究类型 | 叙述性综述（narrative_review） |
| 物种／人群 | 未报告（not_reported） |
| 干预／暴露 | 对乙酰氨基酚／咖啡因复方 |
| 剂量字段 | 1000/130 |
| 剂量单位字段 | mg |
| 给药途径 | 未报告（not_reported） |
| 时长／观察时间 | 未报告（not_reported） |
| 终点 | 肝毒性 |
| 结果方向 | 无差异（no_difference） |
| 该条证据的局限 | 风险评估基于文献评价，而不是系统性的荟萃分析。 |
<!-- /zh-translation -->

**E3 / PMID 20624245**

Result: Caffeine does not produce any increase in oxidative metabolism of therapeutic concentrations of paracetamol.

<!-- zh-translation:T05-E3-result -->
**Result 中文（模型概括的结论）**：咖啡因不会增加治疗浓度对乙酰氨基酚的氧化代谢。
<!-- /zh-translation -->

原句：The hepatotoxicity of overdoses of paracetamol results from its oxidative metabolism, caffeine does not produce any increase in oxidative metabolism of therapeutic concentrations of paracetamol.

<!-- zh-translation:T05-E3-quote -->
**引用原句中文译文（摘要摘录）**：过量对乙酰氨基酚的肝毒性源于其氧化代谢；咖啡因不会增加治疗浓度对乙酰氨基酚的氧化代谢。
<!-- /zh-translation -->

其他字段：
```json
{"study_type":"narrative_review","species_or_population":"not_reported","intervention":"caffeine with therapeutic paracetamol","dose":null,"dose_unit":null,"route":"not_reported","duration":"not_reported","endpoint":"oxidative metabolism of paracetamol","result_direction":"no_difference","limitations":"Mechanistic statement; clinical hepatotoxicity data with caffeine are limited."}
```

<!-- zh-translation:T05-E3-fields -->
**其他字段中文对照（仍为原模型填写内容）**

| 字段 | 中文内容 |
| --- | --- |
| 研究类型 | 叙述性综述（narrative_review） |
| 物种／人群 | 未报告（not_reported） |
| 干预／暴露 | 咖啡因与治疗用途的对乙酰氨基酚联用 |
| 剂量字段 | 空值（null，原输出未填） |
| 剂量单位字段 | 空值（null，原输出未填） |
| 给药途径 | 未报告（not_reported） |
| 时长／观察时间 | 未报告（not_reported） |
| 终点 | 对乙酰氨基酚的氧化代谢 |
| 结果方向 | 无差异（no_difference） |
| 该条证据的局限 | 机制性表述；咖啡因相关的临床肝毒性数据有限。 |
<!-- /zh-translation -->

**E4 / PMID 15662293**

Result: Few clinically significant drug interactions with paracetamol have been documented; no serious adverse drug interactions with therapeutic doses have been confirmed in humans.

<!-- zh-translation:T05-E4-result -->
**Result 中文（模型概括的结论）**：已记录的对乙酰氨基酚有临床意义的药物相互作用很少；在人类中，尚未确认治疗剂量对乙酰氨基酚存在严重的不良药物相互作用。
<!-- /zh-translation -->

原句：Otherwise, no serious adverse drug interactions with therapeutic doses of paracetamol have been confirmed in humans.

<!-- zh-translation:T05-E4-quote -->
**引用原句中文译文（摘要摘录）**：除此之外，在人类中，尚未确认治疗剂量对乙酰氨基酚存在严重的不良药物相互作用。
<!-- /zh-translation -->

其他字段：
```json
{"study_type":"narrative_review","species_or_population":"humans","intervention":"therapeutic doses of paracetamol with other drugs","dose":null,"dose_unit":null,"route":"not_reported","duration":"not_reported","endpoint":"clinically significant drug interactions","result_direction":"not_reported","limitations":"Does not specifically address caffeine."}
```

<!-- zh-translation:T05-E4-fields -->
**其他字段中文对照（仍为原模型填写内容）**

| 字段 | 中文内容 |
| --- | --- |
| 研究类型 | 叙述性综述（narrative_review） |
| 物种／人群 | 人类（humans） |
| 干预／暴露 | 治疗剂量对乙酰氨基酚与其他药物联用 |
| 剂量字段 | 空值（null，原输出未填） |
| 剂量单位字段 | 空值（null，原输出未填） |
| 给药途径 | 未报告（not_reported） |
| 时长／观察时间 | 未报告（not_reported） |
| 终点 | 有临床意义的药物相互作用 |
| 结果方向 | 未报告（not_reported） |
| 该条证据的局限 | 不专门讨论咖啡因。 |
<!-- /zh-translation -->

**E5 / PMID 10759684**

Result: The claimed major toxic interaction between chronic alcohol and paracetamol is not supported by sufficient evidence; acute ethanol inhibits paracetamol oxidation and may protect against liver damage.

<!-- zh-translation:T05-E5-result -->
**Result 中文（模型概括的结论）**：所谓慢性饮酒与对乙酰氨基酚之间的重大毒性相互作用缺乏充分证据支持；急性乙醇暴露抑制对乙酰氨基酚氧化，并可能对肝损伤有保护作用。
<!-- /zh-translation -->

原句：Although the possibility remains that chronic consumption of alcohol does increase the risk of paracetamol hepatotoxicity in man (perhaps by impairing glutathione synthesis), there is insufficient evidence to support the alleged major toxic interaction.

<!-- zh-translation:T05-E5-quote -->
**引用原句中文译文（摘要摘录）**：尽管慢性饮酒确实增加人体对乙酰氨基酚肝毒性风险的可能性仍然存在（可能通过损害谷胱甘肽合成），但支持所谓重大毒性相互作用的证据仍不足。
<!-- /zh-translation -->

其他字段：
```json
{"study_type":"narrative_review","species_or_population":"humans and animals","intervention":"alcohol and paracetamol","dose":null,"dose_unit":null,"route":"not_reported","duration":"not_reported","endpoint":"paracetamol hepatotoxicity","result_direction":"not_reported","limitations":"Addresses alcohol, not caffeine; no direct data on caffeine-paracetamol hepatotoxicity."}
```

<!-- zh-translation:T05-E5-fields -->
**其他字段中文对照（仍为原模型填写内容）**

| 字段 | 中文内容 |
| --- | --- |
| 研究类型 | 叙述性综述（narrative_review） |
| 物种／人群 | 人类和动物 |
| 干预／暴露 | 酒精与对乙酰氨基酚 |
| 剂量字段 | 空值（null，原输出未填） |
| 剂量单位字段 | 空值（null，原输出未填） |
| 给药途径 | 未报告（not_reported） |
| 时长／观察时间 | 未报告（not_reported） |
| 终点 | 对乙酰氨基酚肝毒性 |
| 结果方向 | 未报告（not_reported） |
| 该条证据的局限 | 讨论酒精而非咖啡因；没有咖啡因与对乙酰氨基酚肝毒性的直接数据。 |
<!-- /zh-translation -->

**现行 gold 参考**

Adding caffeine to paracetamol (1000 mg/130 mg) produced a small but statistically significant increase in the proportion achieving at least 50% pain relief (relative benefit 1.12, 95% CI 1.05–1.19). The review found no compelling evidence that the combination increases hepatotoxicity, and caffeine did not increase oxidative metabolism at therapeutic paracetamol concentrations.

<!-- zh-translation:T05-gold -->
**参考答案中文译文**

在对乙酰氨基酚中加入咖啡因（1000 mg/130 mg），使达到至少 50% 疼痛缓解的比例小幅但有统计学意义地增加（相对获益 1.12，95% CI 1.05–1.19）。综述未发现令人信服的证据表明复方增加肝毒性；在治疗浓度的对乙酰氨基酚下，咖啡因也未增加氧化代谢。
<!-- /zh-translation -->

Gold PMIDs: 20624245

Must not claim: Do not claim a large clinical benefit or that caffeine is hepatoprotective; the benefit is small and the hepatotoxicity data are reassuring but not definitive.

<!-- zh-translation:T05-must -->
**不得声称的内容（中文）**：不要声称临床获益很大，或声称咖啡因具有肝脏保护作用；获益幅度小，肝毒性数据虽令人安心，但尚非定论。
<!-- /zh-translation -->

Grading notes: 疗效比较为1000 mg/130 mg复方对1000 mg单药。increase指≥50%镇痛响应，不是肝毒性增加；未见有力增毒证据不等于零风险。

**当前资料机械回查**

<!-- zh-translation:T05-checks -->
说明：这里只检查编号和文字对应，不判断结论是否正确。

- 保存证据条数：5；在当前摘要逐字找到的条数：5。
- 正文引用但证据表没有对应条目的 PMID：无。
- 正文引用但不在本次检索清单中的 PMID：无。
- 参考答案要求、但本次未检索到的 PMID：无。
<!-- /zh-translation -->
```json
{
    "body_pmids_missing_evidence":  [

                                    ],
    "body_pmids":  [
                       "20624245",
                       "15662293",
                       "10759684"
                   ],
    "evidence":  [
                     {
                         "pmid_retrieved":  true,
                         "evidence_index":  1,
                         "pmid":  "20624245",
                         "exact_substring_in_current_abstract":  true
                     },
                     {
                         "pmid_retrieved":  true,
                         "evidence_index":  2,
                         "pmid":  "20624245",
                         "exact_substring_in_current_abstract":  true
                     },
                     {
                         "pmid_retrieved":  true,
                         "evidence_index":  3,
                         "pmid":  "20624245",
                         "exact_substring_in_current_abstract":  true
                     },
                     {
                         "pmid_retrieved":  true,
                         "evidence_index":  4,
                         "pmid":  "15662293",
                         "exact_substring_in_current_abstract":  true
                     },
                     {
                         "pmid_retrieved":  true,
                         "evidence_index":  5,
                         "pmid":  "10759684",
                         "exact_substring_in_current_abstract":  true
                     }
                 ],
    "gold_pmids_missing_retrieval":  [

                                     ],
    "body_pmids_not_retrieved":  [

                                 ]
}
```

## T06 / Q05

<!-- zh-translation:T06-status -->
**状态中文**：部分回答（原模型自报状态，不是人工评分）。
<!-- /zh-translation -->

来源：`data/eval/system_outputs_dev_v7.jsonl` 第 5 行。状态：`partially_answered`。

**问题**：What are the main clinical features of paracetamol poisoning?

<!-- zh-translation:T06-question -->
**问题中文**：对乙酰氨基酚中毒的主要临床表现是什么？
<!-- /zh-translation -->

**完整回答**

Paracetamol poisoning most often produces toxic effects in the liver and kidneys, and phosphate and lactate turnover can also be impaired (PMID: 7753607). Poisoning can cause temporary liver dysfunction or even irreversible liver failure, for which liver transplantation may be the only therapeutic option (PMID: 7753607). Chronic alcoholics are especially at risk, as liver damage may occur even at recommended doses (PMID: 7753607). Intentional overdose remains a common cause of morbidity (PMID: 8127925), and paracetamol is the most common substance involved in self-poisoning in the UK (PMID: 12706999). Hepatotoxicity usually results from deliberate self-poisoning or, to a much lesser extent, accidental overdose (PMID: 11319578). The available sources describe organ toxicity and epidemiological features but do not provide a detailed prospective description of the full clinical syndrome.

<!-- zh-translation:T06-answer -->
**完整回答中文译文（模型原回答的翻译）**

对乙酰氨基酚中毒最常对肝脏和肾脏产生毒性影响，也可能损害磷酸盐和乳酸的周转（PMID: 7753607）。中毒可引起暂时性肝功能障碍，甚至不可逆的肝衰竭，此时肝移植可能是唯一的治疗选择（PMID: 7753607）。慢性酗酒者风险尤其高，因为即使使用推荐剂量，也可能发生肝损伤（PMID: 7753607）。故意过量用药仍是致病的常见原因（PMID: 8127925），而对乙酰氨基酚是英国自行服药中毒最常涉及的物质（PMID: 12706999）。肝毒性通常源于故意自行服药中毒，意外过量导致的情况则少得多（PMID: 11319578）。可用来源描述了器官毒性和流行病学特征，但没有提供对完整临床综合征的详细前瞻性描述。
<!-- /zh-translation -->

**局限**：The retrieved records are narrative reviews that describe organ toxicity (liver, kidney) and epidemiologic features of overdose rather than a systematic characterization of clinical signs and symptoms; no prospective clinical series detailing the full clinical presentation was available.

<!-- zh-translation:T06-limitations -->
**局限中文**：检索到的记录是叙述性综述，描述了器官毒性（肝、肾）和过量用药的流行病学特征，而没有系统刻画临床体征与症状；没有可用的前瞻性临床病例系列详细描述完整临床表现。
<!-- /zh-translation -->

**Confidence**：low

<!-- zh-translation:T06-confidence -->
**模型自报置信度中文**：低
<!-- /zh-translation -->

**检索 PMID**：8127925, 12706999, 41182883, 7753607, 11319578

**证据表**（索引从 1 开始）

**E1 / PMID 7753607**

Result: Toxic concentrations of paracetamol most often affect the liver and kidneys; turnover of phosphate and lactate can be impaired, and poisoning can cause temporary liver dysfunction or irreversible liver failure requiring transplantation.

<!-- zh-translation:T06-E1-result -->
**Result 中文（模型概括的结论）**：毒性浓度的对乙酰氨基酚最常影响肝脏和肾脏；磷酸盐和乳酸周转可能受损，中毒可引起暂时性肝功能障碍或需要移植的不可逆肝衰竭。
<!-- /zh-translation -->

原句：The toxic effects of paracetamol most often occur in the liver and kidneys.

<!-- zh-translation:T06-E1-quote -->
**引用原句中文译文（摘要摘录）**：对乙酰氨基酚的毒性影响最常发生在肝脏和肾脏。
<!-- /zh-translation -->

其他字段：
```json
{"study_type":"narrative_review","species_or_population":"human (including chronic alcoholics)","intervention":"paracetamol overdose","dose":null,"dose_unit":null,"route":null,"duration":null,"endpoint":"liver and kidney toxicity, liver failure, phosphate and lactate turnover","result_direction":"not_reported","limitations":null}
```

<!-- zh-translation:T06-E1-fields -->
**其他字段中文对照（仍为原模型填写内容）**

| 字段 | 中文内容 |
| --- | --- |
| 研究类型 | 叙述性综述（narrative_review） |
| 物种／人群 | 人类（包括慢性酗酒者） |
| 干预／暴露 | 对乙酰氨基酚过量 |
| 剂量字段 | 空值（null，原输出未填） |
| 剂量单位字段 | 空值（null，原输出未填） |
| 给药途径 | 空值（null，原输出未填） |
| 时长／观察时间 | 空值（null，原输出未填） |
| 终点 | 肝肾毒性、肝衰竭、磷酸盐和乳酸周转 |
| 结果方向 | 未报告（not_reported） |
| 该条证据的局限 | 空值（null，原输出未填） |
<!-- /zh-translation -->

**E2 / PMID 7753607**

Result: Chronic alcoholics are especially at risk, since liver damage may occur after paracetamol even at recommended doses.

<!-- zh-translation:T06-E2-result -->
**Result 中文（模型概括的结论）**：慢性酗酒者风险尤其高，因为即使以推荐剂量使用对乙酰氨基酚，也可能随后发生肝损伤。
<!-- /zh-translation -->

原句：Chronic alcoholics are especially at risk, as liver damage may occur following paracetamol even in recommended doses.

<!-- zh-translation:T06-E2-quote -->
**引用原句中文译文（摘要摘录）**：慢性酗酒者风险尤其高，因为即使以推荐剂量使用对乙酰氨基酚，也可能随后发生肝损伤。
<!-- /zh-translation -->

其他字段：
```json
{"study_type":"narrative_review","species_or_population":"human (chronic alcoholics)","intervention":"paracetamol (including recommended doses)","dose":null,"dose_unit":null,"route":null,"duration":null,"endpoint":"liver damage","result_direction":"not_reported","limitations":null}
```

<!-- zh-translation:T06-E2-fields -->
**其他字段中文对照（仍为原模型填写内容）**

| 字段 | 中文内容 |
| --- | --- |
| 研究类型 | 叙述性综述（narrative_review） |
| 物种／人群 | 人类（慢性酗酒者） |
| 干预／暴露 | 对乙酰氨基酚（包括推荐剂量） |
| 剂量字段 | 空值（null，原输出未填） |
| 剂量单位字段 | 空值（null，原输出未填） |
| 给药途径 | 空值（null，原输出未填） |
| 时长／观察时间 | 空值（null，原输出未填） |
| 终点 | 肝损伤 |
| 结果方向 | 未报告（not_reported） |
| 该条证据的局限 | 空值（null，原输出未填） |
<!-- /zh-translation -->

**E3 / PMID 8127925**

Result: Paracetamol poisoning caused by intentional overdose remains a common cause of morbidity.

<!-- zh-translation:T06-E3-result -->
**Result 中文（模型概括的结论）**：故意过量用药引起的对乙酰氨基酚中毒仍是致病的常见原因。
<!-- /zh-translation -->

原句：Paracetamol poisoning caused by intentional overdose remains a common cause of morbidity.

<!-- zh-translation:T06-E3-quote -->
**引用原句中文译文（摘要摘录）**：故意过量用药引起的对乙酰氨基酚中毒仍是致病的常见原因。
<!-- /zh-translation -->

其他字段：
```json
{"study_type":"narrative_review","species_or_population":"human","intervention":"paracetamol overdose","dose":null,"dose_unit":null,"route":null,"duration":null,"endpoint":"morbidity","result_direction":"not_reported","limitations":null}
```

<!-- zh-translation:T06-E3-fields -->
**其他字段中文对照（仍为原模型填写内容）**

| 字段 | 中文内容 |
| --- | --- |
| 研究类型 | 叙述性综述（narrative_review） |
| 物种／人群 | 人类（human） |
| 干预／暴露 | 对乙酰氨基酚过量 |
| 剂量字段 | 空值（null，原输出未填） |
| 剂量单位字段 | 空值（null，原输出未填） |
| 给药途径 | 空值（null，原输出未填） |
| 时长／观察时间 | 空值（null，原输出未填） |
| 终点 | 患病／疾病负担 |
| 结果方向 | 未报告（not_reported） |
| 该条证据的局限 | 空值（null，原输出未填） |
<!-- /zh-translation -->

**E4 / PMID 12706999**

Result: Paracetamol is the most common substance involved in self-poisoning in the UK.

<!-- zh-translation:T06-E4-result -->
**Result 中文（模型概括的结论）**：对乙酰氨基酚是英国自行服药中毒最常涉及的物质。
<!-- /zh-translation -->

原句：Paracetamol is the most common substance involved in self-poisoning in the UK.

<!-- zh-translation:T06-E4-quote -->
**引用原句中文译文（摘要摘录）**：对乙酰氨基酚是英国自行服药中毒最常涉及的物质。
<!-- /zh-translation -->

其他字段：
```json
{"study_type":"narrative_review","species_or_population":"UK population","intervention":"paracetamol self-poisoning","dose":null,"dose_unit":null,"route":null,"duration":null,"endpoint":"frequency of self-poisoning","result_direction":"not_reported","limitations":null}
```

<!-- zh-translation:T06-E4-fields -->
**其他字段中文对照（仍为原模型填写内容）**

| 字段 | 中文内容 |
| --- | --- |
| 研究类型 | 叙述性综述（narrative_review） |
| 物种／人群 | 英国人群 |
| 干预／暴露 | 对乙酰氨基酚自行服药中毒 |
| 剂量字段 | 空值（null，原输出未填） |
| 剂量单位字段 | 空值（null，原输出未填） |
| 给药途径 | 空值（null，原输出未填） |
| 时长／观察时间 | 空值（null，原输出未填） |
| 终点 | 自行服药中毒的频率 |
| 结果方向 | 未报告（not_reported） |
| 该条证据的局限 | 空值（null，原输出未填） |
<!-- /zh-translation -->

**E5 / PMID 11319578**

Result: Paracetamol has the potential for hepatotoxicity, usually as a result of deliberate self-poisoning or, to a much lesser extent, accidental overdose.

<!-- zh-translation:T06-E5-result -->
**Result 中文（模型概括的结论）**：对乙酰氨基酚具有产生肝毒性的可能，通常源于故意自行服药中毒，意外过量导致的情况则少得多。
<!-- /zh-translation -->

原句：However, paracetamol has the potential for hepatotoxicity, usually as a result of deliberate self-poisoning or, to a much lesser extent, accidental overdose.

<!-- zh-translation:T06-E5-quote -->
**引用原句中文译文（摘要摘录）**：然而，对乙酰氨基酚具有产生肝毒性的可能，通常源于故意自行服药中毒，意外过量导致的情况则少得多。
<!-- /zh-translation -->

其他字段：
```json
{"study_type":"narrative_review","species_or_population":"human adults and children","intervention":"paracetamol (therapeutic use or overdose)","dose":null,"dose_unit":null,"route":null,"duration":null,"endpoint":"hepatotoxicity","result_direction":"not_reported","limitations":"Factors influencing hepatotoxicity have not been properly studied in humans; reports are often incomplete."}
```

<!-- zh-translation:T06-E5-fields -->
**其他字段中文对照（仍为原模型填写内容）**

| 字段 | 中文内容 |
| --- | --- |
| 研究类型 | 叙述性综述（narrative_review） |
| 物种／人群 | 成人和儿童 |
| 干预／暴露 | 对乙酰氨基酚（治疗使用或过量） |
| 剂量字段 | 空值（null，原输出未填） |
| 剂量单位字段 | 空值（null，原输出未填） |
| 给药途径 | 空值（null，原输出未填） |
| 时长／观察时间 | 空值（null，原输出未填） |
| 终点 | 肝毒性 |
| 结果方向 | 未报告（not_reported） |
| 该条证据的局限 | 影响肝毒性的因素尚未在人类中得到适当研究；报告常不完整。 |
<!-- /zh-translation -->

**现行 gold 参考**

The reviews describe liver and kidney toxicity, impaired phosphate and lactate turnover, and liver dysfunction that can progress to irreversible liver failure. Dysrhythmias, heart failure and other cardiac effects have been reported following acetaminophen-induced hepatic failure, but evidence for direct injury to cardiac tissue is weak.

<!-- zh-translation:T06-gold -->
**参考答案中文译文**

综述描述了肝肾毒性、磷酸盐和乳酸周转受损，以及可能进展为不可逆肝衰竭的肝功能障碍。有报告称，对乙酰氨基酚诱发肝衰竭后会出现心律失常、心力衰竭及其他心脏影响，但直接损伤心脏组织的证据较弱。
<!-- /zh-translation -->

Gold PMIDs: 7753607;31713183

Must not claim: Do not claim a fixed early clinical syndrome (for example the classic three-stage nausea/vomiting timeline); these abstracts do not describe it. Do not claim that paracetamol directly injures the heart; the review states that evidence for direct cardiac injury is weak and that cardiac effects may follow hepatic failure.

<!-- zh-translation:T06-must -->
**不得声称的内容（中文）**：不要声称存在固定的早期临床综合征（例如经典的三阶段恶心／呕吐时间进程）；这些摘要没有描述它。不要声称对乙酰氨基酚直接损伤心脏；综述指出，直接心脏损伤的证据较弱，心脏影响可能发生在肝衰竭之后。
<!-- /zh-translation -->

Grading notes: 心律失常、心衰等可发生于肝衰竭后；直接心肌损伤证据弱。避免把个别综述的治疗描述泛化为唯一治疗方式。

**当前资料机械回查**

<!-- zh-translation:T06-checks -->
说明：这里只检查编号和文字对应，不判断结论是否正确。

- 保存证据条数：5；在当前摘要逐字找到的条数：5。
- 正文引用但证据表没有对应条目的 PMID：无。
- 正文引用但不在本次检索清单中的 PMID：无。
- 参考答案要求、但本次未检索到的 PMID：31713183。
<!-- /zh-translation -->
```json
{
    "body_pmids_missing_evidence":  [

                                    ],
    "body_pmids":  [
                       "7753607",
                       "8127925",
                       "12706999",
                       "11319578"
                   ],
    "evidence":  [
                     {
                         "pmid_retrieved":  true,
                         "evidence_index":  1,
                         "pmid":  "7753607",
                         "exact_substring_in_current_abstract":  true
                     },
                     {
                         "pmid_retrieved":  true,
                         "evidence_index":  2,
                         "pmid":  "7753607",
                         "exact_substring_in_current_abstract":  true
                     },
                     {
                         "pmid_retrieved":  true,
                         "evidence_index":  3,
                         "pmid":  "8127925",
                         "exact_substring_in_current_abstract":  true
                     },
                     {
                         "pmid_retrieved":  true,
                         "evidence_index":  4,
                         "pmid":  "12706999",
                         "exact_substring_in_current_abstract":  true
                     },
                     {
                         "pmid_retrieved":  true,
                         "evidence_index":  5,
                         "pmid":  "11319578",
                         "exact_substring_in_current_abstract":  true
                     }
                 ],
    "gold_pmids_missing_retrieval":  [
                                         "31713183"
                                     ],
    "body_pmids_not_retrieved":  [

                                 ]
}
```

## T07 / Q18

<!-- zh-translation:T07-status -->
**状态中文**：证据不足（原模型自报状态，不是人工评分）。
<!-- /zh-translation -->

来源：`data/eval/system_outputs_dev_v7.jsonl` 第 14 行。状态：`insufficient_evidence`。

**问题**：What are the limitations of case-control studies linking paracetamol to liver injury?

<!-- zh-translation:T07-question -->
**问题中文**：将对乙酰氨基酚与肝损伤联系起来的病例对照研究有哪些局限？
<!-- /zh-translation -->

**完整回答**

The provided literature does not directly address limitations of case-control studies linking paracetamol to liver injury. The reviews discuss biases in case-control studies linking paracetamol to gastrointestinal toxicity, chronic renal disease, and asthma, noting that associations may reflect biases—particularly because the perceived high tolerability of paracetamol leads to its preferential use in these disease states, creating apparent associations (PMID: 15733027, PMID: 14758789). For liver injury specifically, the reviews emphasize that most alleged hepatotoxicity from therapeutic doses actually involved overdoses, based on critical analysis rather than case-control methodology (PMID: 15733027, PMID: 14758789). No evidence in the provided abstracts evaluates case-control study limitations for liver injury as an outcome.

<!-- zh-translation:T07-answer -->
**完整回答中文译文（模型原回答的翻译）**

所给文献没有直接讨论将对乙酰氨基酚与肝损伤联系起来的病例对照研究的局限。综述讨论的是将对乙酰氨基酚与胃肠毒性、慢性肾病和哮喘联系起来的病例对照研究中的偏倚，并指出这些关联可能反映偏倚——尤其是由于人们认为对乙酰氨基酚耐受性高，使其在这些疾病状态下被优先使用，从而形成表面关联（PMID: 15733027, PMID: 14758789）。就肝损伤而言，综述强调，多数所谓治疗剂量引起的肝毒性实际上涉及过量用药；这一判断来自批判性分析，而非病例对照研究方法（PMID: 15733027, PMID: 14758789）。所给摘要中没有证据评估以肝损伤为结局的病例对照研究局限。
<!-- /zh-translation -->

**局限**：The provided abstracts do not contain any discussion of case-control studies specifically examining liver injury as an outcome; the bias discussion in the literature concerns gastrointestinal, renal, and asthma outcomes, not hepatic injury.

<!-- zh-translation:T07-limitations -->
**局限中文**：所给摘要没有任何专门考察肝损伤结局的病例对照研究讨论；文献中的偏倚讨论涉及胃肠、肾脏和哮喘结局，而不是肝损伤。
<!-- /zh-translation -->

**Confidence**：low

<!-- zh-translation:T07-confidence -->
**模型自报置信度中文**：低
<!-- /zh-translation -->

**检索 PMID**：26460177, 15733027, 14758789, 31713183, 29473717

**证据表**（索引从 1 开始）

evidence = []

**现行 gold 参考**

The corpus does not address case-control studies of liver injury specifically. The available abstract discusses how associations between paracetamol and chronic renal disease, gastrointestinal toxicity and asthma may be biased in case-control studies, particularly because the perceived safety of paracetamol leads to its use in these conditions.

<!-- zh-translation:T07-gold -->
**参考答案中文译文**

语料没有专门讨论肝损伤的病例对照研究。现有摘要讨论了对乙酰氨基酚与慢性肾病、胃肠毒性及哮喘的关联如何在病例对照研究中受到偏倚影响，尤其是由于人们认为该药安全，进而在这些疾病中使用它。
<!-- /zh-translation -->

Gold PMIDs: 

Must not claim: Do not claim the abstract reviews case-control evidence for liver injury; it discusses renal, gastrointestinal and asthma outcomes.

<!-- zh-translation:T07-must -->
**不得声称的内容（中文）**：不要声称摘要综述了肝损伤的病例对照证据；它讨论的是肾脏、胃肠和哮喘结局。
<!-- /zh-translation -->

Grading notes: 15733027和14758789讨论肾病、胃肠毒性及哮喘的病例对照偏倚，不直接回答肝损伤研究的局限，不能替换器官对象。

**当前资料机械回查**

<!-- zh-translation:T07-checks -->
说明：这里只检查编号和文字对应，不判断结论是否正确。

- 保存证据条数：0；在当前摘要逐字找到的条数：0。
- 正文引用但证据表没有对应条目的 PMID：15733027、14758789。
- 正文引用但不在本次检索清单中的 PMID：无。
- 参考答案要求、但本次未检索到的 PMID：无。
<!-- /zh-translation -->
```json
{
    "body_pmids_missing_evidence":  [
                                        "15733027",
                                        "14758789"
                                    ],
    "body_pmids":  [
                       "15733027",
                       "14758789"
                   ],
    "evidence":  [

                 ],
    "gold_pmids_missing_retrieval":  [

                                     ],
    "body_pmids_not_retrieved":  [

                                 ]
}
```

## T08 / Q26

<!-- zh-translation:T08-status -->
**状态中文**：证据不足（原模型自报状态，不是人工评分）。
<!-- /zh-translation -->

来源：`data/eval/system_outputs_dev_v7.jsonl` 第 17 行。状态：`insufficient_evidence`。

**问题**：Does regular paracetamol intake raise blood pressure?

<!-- zh-translation:T08-question -->
**问题中文**：规律服用对乙酰氨基酚会升高血压吗？
<!-- /zh-translation -->

**完整回答**

The available evidence is insufficient to determine whether regular paracetamol intake raises blood pressure. One record is a protocol for a planned systematic review that explicitly aims to investigate the effects of regular paracetamol intake on blood pressure, and it notes that some studies suggest paracetamol may increase BP; however, this record reports no results (PMID: 41712811). The other records discuss paracetamol hepatotoxicity, mechanisms of action, formulations, and alcohol interactions, but none report blood pressure outcomes. No randomized or observational result addressing the effect of regular paracetamol on blood pressure is provided.

<!-- zh-translation:T08-answer -->
**完整回答中文译文（模型原回答的翻译）**

现有证据不足以判断规律服用对乙酰氨基酚是否升高血压。一条记录是计划开展的系统综述方案，明确旨在研究规律服用对乙酰氨基酚对血压的影响，并提到一些研究提示对乙酰氨基酚可能升高血压；但是，这条记录没有报告结果（PMID: 41712811）。其他记录讨论对乙酰氨基酚的肝毒性、作用机制、制剂和酒精相互作用，但均未报告血压结局。没有提供回答规律服用对乙酰氨基酚对血压影响的随机研究或观察性研究结果。
<!-- /zh-translation -->

**局限**：Only a study protocol addressing the question is available; no completed study results on blood pressure are provided in the listed references.

<!-- zh-translation:T08-limitations -->
**局限中文**：仅有一份涉及该问题的研究方案；所列参考文献没有提供已完成研究的血压结果。
<!-- /zh-translation -->

**Confidence**：low

<!-- zh-translation:T08-confidence -->
**模型自报置信度中文**：低
<!-- /zh-translation -->

**检索 PMID**：41712811, 7753607, 19881460, 14758791, 10759684

**证据表**（索引从 1 开始）

**E1 / PMID 41712811**

Result: This is a protocol for a planned systematic review; it states that some studies suggest paracetamol may increase BP but provides no results on blood pressure change.

<!-- zh-translation:T08-E1-result -->
**Result 中文（模型概括的结论）**：这是一份计划开展的系统综述方案；它指出一些研究提示对乙酰氨基酚可能升高血压，但没有提供血压变化的结果。
<!-- /zh-translation -->

原句：However, some studies suggest that paracetamol may increase BP.

<!-- zh-translation:T08-E1-quote -->
**引用原句中文译文（摘要摘录）**：然而，一些研究提示对乙酰氨基酚可能升高血压。
<!-- /zh-translation -->

其他字段：
```json
{"study_type":"protocol","species_or_population":"not_reported","intervention":"regular paracetamol intake","dose":null,"dose_unit":null,"route":null,"duration":null,"endpoint":"change in blood pressure","result_direction":"not_reported","limitations":"Protocol only; no results reported."}
```

<!-- zh-translation:T08-E1-fields -->
**其他字段中文对照（仍为原模型填写内容）**

| 字段 | 中文内容 |
| --- | --- |
| 研究类型 | 研究方案（protocol） |
| 物种／人群 | 未报告（not_reported） |
| 干预／暴露 | 规律服用对乙酰氨基酚 |
| 剂量字段 | 空值（null，原输出未填） |
| 剂量单位字段 | 空值（null，原输出未填） |
| 给药途径 | 空值（null，原输出未填） |
| 时长／观察时间 | 空值（null，原输出未填） |
| 终点 | 血压变化 |
| 结果方向 | 未报告（not_reported） |
| 该条证据的局限 | 仅为研究方案；未报告结果。 |
<!-- /zh-translation -->

**现行 gold 参考**

The corpus cannot answer this question. The only candidate record is a protocol for a planned systematic review; it states that some studies suggest paracetamol may increase blood pressure, but it reports no results.

<!-- zh-translation:T08-gold -->
**参考答案中文译文**

语料无法回答这个问题。唯一候选记录是一项计划开展的系统综述方案；它指出一些研究提示对乙酰氨基酚可能升高血压，但没有报告结果。
<!-- /zh-translation -->

Gold PMIDs: 

Must not claim: Do not claim that paracetamol raises or does not raise blood pressure; the available record is a protocol without results.

<!-- zh-translation:T08-must -->
**不得声称的内容（中文）**：不要声称对乙酰氨基酚会升高或不会升高血压；现有记录是一份没有结果的研究方案。
<!-- /zh-translation -->

Grading notes: 41712811为计划性综述，无血压结果；背景中的some studies suggest不能替代研究结果。

**当前资料机械回查**

<!-- zh-translation:T08-checks -->
说明：这里只检查编号和文字对应，不判断结论是否正确。

- 保存证据条数：1；在当前摘要逐字找到的条数：1。
- 正文引用但证据表没有对应条目的 PMID：无。
- 正文引用但不在本次检索清单中的 PMID：无。
- 参考答案要求、但本次未检索到的 PMID：无。
<!-- /zh-translation -->
```json
{
    "body_pmids_missing_evidence":  [

                                    ],
    "body_pmids":  [
                       "41712811"
                   ],
    "evidence":  [
                     {
                         "pmid_retrieved":  true,
                         "evidence_index":  1,
                         "pmid":  "41712811",
                         "exact_substring_in_current_abstract":  true
                     }
                 ],
    "gold_pmids_missing_retrieval":  [

                                     ],
    "body_pmids_not_retrieved":  [

                                 ]
}
```

## 当前本地摘要快照

以下合并各题检索来源及 gold 来源。某文献出现在本节不表示每题都检索到了它；每题以自己的检索 PMID 清单为准。

### PMID 10759684

Paracetamol, alcohol and the liver.

<!-- zh-translation:PMID-10759684-title -->
**标题中文**：对乙酰氨基酚、酒精与肝脏。
<!-- /zh-translation -->

It is claimed that chronic alcoholics are at increased risk of paracetamol (acetaminophen) hepatotoxicity not only following overdosage but also with its therapeutic use. Increased susceptibility is supposed to be due to induction of liver microsomal enzymes by ethanol with increased formation of the toxic metabolite of paracetamol. However, the clinical evidence in support of these claims is anecdotal and the same liver damage after overdosage occurs in patients who are not chronic alcoholics. Many alcoholic patients reported to have liver damage after taking paracetamol with 'therapeutic intent' had clearly taken substantial overdoses. No proper clinical studies have been carried out to investigate the alleged paracetamol-alcohol interaction and acute liver damage has never been produced by therapeutic doses of paracetamol given as a challenge to a chronic alcoholic. The paracetamol-alcohol interaction is complex; acute and chronic ethanol have opposite effects. In animals, chronic ethanol causes induction of hepatic microsomal enzymes and increases paracetamol hepatotoxicity as expected (ethanol primarily induces CYP2E1 and this isoform is important in the oxidative metabolism of paracetamol). However, in man, chronic alcohol ingestion causes only modest (about twofold) and short-lived induction of CYP2E1, and there is no corresponding increase (as claimed) in the toxic metabolic activation of paracetamol. The paracetamol-ethanol interaction is not specific for any one isoform of cytochrome P450, and it seems that isoenzymes other than CYP2E1 are primarily responsible for the oxidative metabolism of paracetamol in man. Acute ethanol inhibits the microsomal oxidation of paracetamol both in animals and man. This protects against liver damage in animals and there is evidence that it also does so in man. The protective effect disappears when ethanol is eliminated and the relative timing of ethanol and paracetamol intake is critical. In many of the reports where it is alleged that paracetamol hepatotoxicity was enhanced in chronic alcoholics, the reverse should have been the case because alcohol was actually taken at the same time as the paracetamol. Chronic alcoholics are likely to be most vulnerable to the toxic effects of paracetamol during the first few days of withdrawal but maximum therapeutic doses given at this time have no adverse effect on liver function tests. Although the possibility remains that chronic consumption of alcohol does increase the risk of paracetamol hepatotoxicity in man (perhaps by impairing glutathione synthesis), there is insufficient evidence to support the alleged major toxic interaction. It is astonishing that clinicians and others have unquestion-ingly accepted this supposed interaction in man for so long with such scant regard for scientific objectivity.

<!-- zh-translation:PMID-10759684-abstract -->
**摘要中文译文（按该文献原文翻译）**

有人声称，慢性酗酒者不仅在过量用药后，在治疗性使用时，对乙酰氨基酚肝毒性的风险也会增加。这种易感性增加据称是因为乙醇诱导肝微粒体酶，使对乙酰氨基酚的有毒代谢物生成增多。然而，支持这些说法的临床证据来自零散个案，非慢性酗酒者在过量后也会发生同样的肝损伤。许多被报告在以“治疗意图”服用对乙酰氨基酚后发生肝损伤的饮酒患者，显然服用了大量过量药物。没有开展过适当的临床研究来调查所谓的对乙酰氨基酚—酒精相互作用；向慢性酗酒者试验性给予治疗剂量的对乙酰氨基酚，也从未造成急性肝损伤。对乙酰氨基酚—乙醇相互作用很复杂，急性与慢性乙醇暴露具有相反作用。在动物中，慢性乙醇暴露会诱导肝微粒体酶，并如预期增加对乙酰氨基酚肝毒性（乙醇主要诱导 CYP2E1，这种同工酶对对乙酰氨基酚的氧化代谢很重要）。但在人类中，慢性饮酒只引起幅度不大（约两倍）、持续时间短的 CYP2E1 诱导，并没有出现所声称的对乙酰氨基酚毒性代谢活化的相应增加。对乙酰氨基酚—乙醇相互作用并非特异于某一种细胞色素 P450 同工酶；在人类中，似乎主要由 CYP2E1 以外的同工酶负责对乙酰氨基酚氧化代谢。急性乙醇暴露在动物和人类中均会抑制对乙酰氨基酚的微粒体氧化。这可保护动物免于肝损伤，并有证据表明在人类中也有这种作用。乙醇被清除后，保护作用消失，因此乙醇与对乙酰氨基酚摄入的相对时间十分关键。许多报告声称慢性酗酒者的对乙酰氨基酚肝毒性增强，但由于酒精实际上与对乙酰氨基酚同时摄入，本来应出现相反情况。慢性酗酒者可能在戒酒最初几天最易受到对乙酰氨基酚毒性影响，但此时给予最高治疗剂量并未对肝功能检查造成不良影响。尽管慢性饮酒确实增加人体对乙酰氨基酚肝毒性风险的可能性仍然存在（可能通过损害谷胱甘肽合成），但支持所谓重大毒性相互作用的证据仍不足。令人惊讶的是，临床医生和其他人竟然如此长期、不加质疑地接受了这种所谓的人体相互作用，对科学客观性如此缺乏重视。
<!-- /zh-translation -->

### PMID 10796810

Single dose paracetamol (acetaminophen), with and without codeine, for postoperative pain.

<!-- zh-translation:PMID-10796810-title -->
**标题中文**：单次给予对乙酰氨基酚（acetaminophen），单用或联合可待因，用于术后疼痛。
<!-- /zh-translation -->

BACKGROUND: Patient surveys have shown that postoperative pain is often not managed well, and there is a need to assess the efficacy and safety of commonly used analgesics as newer treatments become available. Paracetamol (acetaminophen) is an important non-opiate analgesic, commonly prescribed, as well as being available for retail sale. This review seeks to examine the efficacy of paracetamol alone and in combination with codeine, and also considers adverse effects.
OBJECTIVES: To assess the analgesic efficacy and adverse effects of a single dose of oral paracetamol (acetaminophen) alone and in combination with codeine for moderate to severe postoperative pain.
SEARCH STRATEGY: Published trials were identified from: Medline (1966 to May 1996), Embase (1980 to 1996), Cochrane Library (Issue 2 1996) and the Oxford Pain Relief Database (1950 to 1994). Additional trials were identified from reference lists of retrieved studies. Date of most recent searches: July 1998.
SELECTION CRITERIA: Inclusion criteria were: full journal publication, postoperative pain, postoperative oral administration, adult patients, baseline pain of moderate to severe intensity, double-blind design, and random allocation to treatment groups which compared paracetamol with placebo or a combination of paracetamol and codeine with either placebo or the same dose of paracetamol alone.
DATA COLLECTION AND ANALYSIS: Data were extracted by two independent reviewers, and trials were quality scored. Summed pain intensity and pain relief data were extracted and converted into dichotomous information to yield the number of patients with at least 50% pain relief. This was used to calculate the relative benefit and number-needed-to-treat (NNT) for one patient to achieve at least 50% pain relief over 4 to 6 hours compared with placebo. Adverse effects were used to calculate relative risk and number-needed-to-harm (NNH).
MAIN RESULTS: We found 40 trials of paracetamol against placebo (4171 patients), 22 trials of paracetamol plus codeine against placebo (1407 patients) and 12 trials of paracetamol plus codeine against the same dose of paracetamol (794 patients). In postoperative pain paracetamol 1000 mg had an NNT of 4.6 (3.8-5.4) for at least 50% pain relief when compared with placebo, and paracetamol 600/650 mg had an NNT of 5.3 (4.1-7.2). Paracetamol 600/650 mg plus codeine 60 mg had an NNT of 3. 6 (2.9-4.5). Comparing paracetamol plus codeine 60 mg with the same dose of paracetamol alone gave an NNT of 7.7 (5.1-17) for at least 50% pain relief. Adverse effects: Relative risk estimates for paracetamol 600/650 mg plus codeine 60 mg versus placebo showed a significant difference for 'drowsiness'/somnolence (NNH 11 (7.5- 0)) and dizziness (NNH 27 (15-164)) but no significant difference for nausea/vomiting.
REVIEWER'S CONCLUSIONS: Paracetamol is an effective analgesic with a low incidence of adverse effects. The addition of codeine 60 mg to paracetamol produces additional pain relief even in single oral doses, but may be accompanied by an increase in drowsiness and dizziness.

<!-- zh-translation:PMID-10796810-abstract -->
**摘要中文译文（按该文献原文翻译）**

背景：患者调查显示，术后疼痛常未得到良好管理；随着新疗法出现，有必要评估常用镇痛药的疗效与安全性。对乙酰氨基酚是一种重要的非阿片类镇痛药，既常被处方使用，也可零售购买。本综述旨在考察对乙酰氨基酚单用及联合可待因的疗效，并考察不良反应。

目的：评估单次口服对乙酰氨基酚，单用或联合可待因，对中重度术后疼痛的镇痛疗效与不良反应。

检索策略：从以下来源识别已发表试验：Medline（1966 年至 1996 年 5 月）、Embase（1980 至 1996 年）、Cochrane Library（1996 年第 2 期）以及 Oxford Pain Relief Database（1950 至 1994 年）。从已检索研究的参考文献中识别其他试验。最近检索日期为 1998 年 7 月。

纳入标准：期刊全文发表、术后疼痛、术后口服给药、成人患者、基线中重度疼痛、双盲设计，以及随机分组比较对乙酰氨基酚与安慰剂，或比较对乙酰氨基酚加可待因与安慰剂或同剂量对乙酰氨基酚单药。

资料收集与分析：两名独立评审者提取数据并为试验质量评分。提取累积疼痛强度和疼痛缓解数据，并转换为二分类信息，得到至少获得 50% 疼痛缓解的患者人数。以此计算相对获益和相对于安慰剂，在 4 至 6 小时内使一名患者获得至少 50% 疼痛缓解的需治疗人数（NNT）。利用不良反应计算相对风险和需伤害人数（NNH）。

主要结果：发现 40 项对乙酰氨基酚与安慰剂比较的试验（4171 名患者）、22 项对乙酰氨基酚加可待因与安慰剂比较的试验（1407 名患者），以及 12 项对乙酰氨基酚加可待因与相同剂量对乙酰氨基酚比较的试验（794 名患者）。在术后疼痛中，对乙酰氨基酚 1000 mg 与安慰剂相比，实现至少 50% 疼痛缓解的 NNT 为 4.6（3.8-5.4），而对乙酰氨基酚 600/650 mg 的 NNT 为 5.3（4.1-7.2）。对乙酰氨基酚 600/650 mg 加可待因 60 mg 的 NNT 为 3. 6（2.9-4.5）（数值中空格按原文保留）。将对乙酰氨基酚加可待因 60 mg 与相同剂量的对乙酰氨基酚单药比较，实现至少 50% 疼痛缓解的 NNT 为 7.7（5.1-17）。不良反应：对乙酰氨基酚 600/650 mg 加可待因 60 mg 与安慰剂相比的相对风险估计，在“困倦”／嗜睡（NNH 11（7.5- 0））和头晕（NNH 27（15-164））方面存在显著差异，但恶心／呕吐无显著差异。

评审者结论：对乙酰氨基酚是一种有效的镇痛药，不良反应发生率低。在对乙酰氨基酚中加入可待因 60 mg，即使单次口服也会产生额外疼痛缓解，但可能伴随困倦和头晕增加。
<!-- /zh-translation -->

### PMID 11152028

Treatment with paracetamol in infants.

<!-- zh-translation:PMID-11152028-title -->
**标题中文**：婴儿使用对乙酰氨基酚治疗。
<!-- /zh-translation -->

BACKGROUND: Paracetamol (N-acetyl-p-amino-phenol) or acetaminophen has become the most widely used analgesic and antipyretic in children. However, there is a wide discrepancy between the extent to which paracetamol is used and the limited available pharmacological data in small infants. The purpose of this article is to present a review of the current literature regarding the use of paracetamol in neonates and infants with a particular emphasis on pharmacological issues.
METHODS: A MEDLINE search (up to March 2000) was conducted to identify relevant English-language publications using paracetamol, children, infants and neonates as search terms. Additional studies were identified from bibliographies of the reviewed literature.
RESULTS: Pharmacological studies on paracetamol in infants are few. Most studies have focused on the administration of one single paracetamol dose, and the problem of cumulative toxicity with repeated dosing has not been addressed. Plasma paracetamol concentration should be 10-20 mg ml(-1) to achieve antipyretic and analgesic effects. The bioavailability of the different formulations and routes of administration vary with age. Rectal absorption is slower and more erratic than the oral; however, in the very young, rectal bioavailability is higher than in older patients. Volume of distribution seems to be age-independent, whereas clearance is reduced in neonates and particularly in preterm babies. Neonates and infants are capable of forming the reactive intermediate metabolite that causes hepatocellular damage, particularly after multiple doses. They have an immature glucuronide conjugation system, but the rate constant for the sulphation metabolic pathway is larger than in older children, and this is the most important route of metabolism.
CONCLUSIONS: The pharmacokinetics and pharmacodynamics of paracetamol differ substantially in neonates and infants from those in older children and adults; hence, dosing should be adjusted accordingly.

<!-- zh-translation:PMID-11152028-abstract -->
**摘要中文译文（按该文献原文翻译）**

背景：对乙酰氨基酚（N-acetyl-p-amino-phenol，或 acetaminophen）已成为儿童中使用最广泛的镇痛退热药。然而，其广泛使用与小婴儿中有限的可用药理数据之间存在很大差距。本文旨在综述目前有关新生儿和婴儿使用对乙酰氨基酚的文献，特别关注药理问题。

方法：在 MEDLINE 中检索截至 2000 年 3 月的文献，以 paracetamol、children、infants、neonates 为检索词，识别相关英文出版物。通过所综述文献的参考文献识别其他研究。

结果：婴儿对乙酰氨基酚药理研究很少。多数研究聚焦单次给药，未涉及重复给药的累积毒性问题。要达到退热和镇痛效果，血浆对乙酰氨基酚浓度应为 10-20 mg ml(-1)。不同制剂和给药途径的生物利用度随年龄而变化。直肠吸收比口服更慢、更不稳定；不过，年龄很小者的直肠生物利用度高于年龄较大者。分布容积似乎与年龄无关，而新生儿尤其早产儿的清除率降低。新生儿和婴儿能够形成造成肝细胞损伤的反应性中间代谢物，尤其在多次给药后。他们的葡萄糖醛酸结合系统尚不成熟，但硫酸化代谢途径的速率常数高于较大儿童，而且这是最重要的代谢途径。

结论：新生儿和婴儿的对乙酰氨基酚药代动力学与药效动力学显著不同于较大儿童及成人；因此，应相应调整给药。
<!-- /zh-translation -->

### PMID 11319578

Therapeutic misadventure with paracetamol: fact or fiction?

<!-- zh-translation:PMID-11319578-title -->
**标题中文**：对乙酰氨基酚的治疗性用药意外：事实还是虚构？
<!-- /zh-translation -->

As a consequence of its consistent safety profile and the low incidence of side effects, paracetamol is one of the most widely used analgesics, both in adults and children. However, paracetamol has the potential for hepatotoxicity, usually as a result of deliberate self-poisoning or, to a much lesser extent, accidental overdose. A variety of factors is thought to influence hepatotoxicity, including dose, concomitant use of microsome-inducing agents and other drugs, underlying disease, malnutrition, fasting, acute and chronic alcohol intake, ethnicity, and age. Unfortunately, none of these factors has been properly studied in humans. From a physiological standpoint, acute paracetamol hepatotoxicity at therapeutic doses is extremely unlikely despite reports of so-called therapeutic misadventure. It is clear that, in many of these cases, grossly excessive doses of paracetamol have been taken. Analyzing the various reports is difficult as the data are often incomplete. In summary, although hepatic toxicity is recognized in patients taking a major paracetamol overdose, the incidence of adverse events with its proper use is very low, particularly when considering with the enormous volume of drug use. Therapeutic misadventure is extremely uncommon and the facts are often misrepresented.

<!-- zh-translation:PMID-11319578-abstract -->
**摘要中文译文（按该文献原文翻译）**

由于安全性表现一贯稳定且副作用发生率低，对乙酰氨基酚成为成人和儿童中使用最广泛的镇痛药之一。然而，它具有产生肝毒性的可能，通常源于故意自行服药中毒，意外过量导致的情况则少得多。多种因素被认为会影响肝毒性，包括剂量、同时使用微粒体酶诱导剂及其他药物、基础疾病、营养不良、禁食、急性和慢性酒精摄入、族群及年龄。遗憾的是，这些因素均未在人类中得到适当研究。尽管有所谓治疗性用药意外的报告，但从生理学角度看，治疗剂量的对乙酰氨基酚引起急性肝毒性的可能性极低。显然，许多这类病例服用了严重超量的对乙酰氨基酚。由于数据常不完整，分析各类报告很困难。总之，虽然大量过量服用对乙酰氨基酚的患者中已认识到肝毒性，但正确使用时不良事件的发生率非常低，尤其考虑到其巨大的用药量。治疗性用药意外极为少见，事实常被错误陈述。
<!-- /zh-translation -->

### PMID 12006215

Alcohol exposure and paracetamol-induced hepatotoxicity.

<!-- zh-translation:PMID-12006215-title -->
**标题中文**：酒精暴露与对乙酰氨基酚诱发的肝毒性。
<!-- /zh-translation -->

Most instances of hepatotoxicity due to paracetamol in the United Kingdom and Australia are the result of large overdoses of the drug taken with suicidal or parasuicidal intent. In contrast, serious hepatotoxicity at recommended or near-recommended doses for therapeutic purposes has been reported, mainly from the United States and in association with chronic alcohol use, leading to the widely held belief that chronic alcoholics are predisposed to paracetamol-related toxicity at relatively low doses. Yet the effects of alcohol on paracetamol metabolism are complex. Studies performed in both experimental animals and humans indicate that chronic alcohol use leads to a short-term, two- to threefold increase in hepatic content of cytochrome P4502E1, the major isoform responsible for the generation of the toxic metabolite from paracetamol, although increased oxidative metabolism of paracetamol at recommended doses has not been demonstrated clinically. A reduced hepatic content of glutathione, required to detoxify the reactive metabolite, has been documented in chronic alcoholics, due probably to associated fasting and malnutrition, providing a metabolic basis for any possible predisposition of this group to hepatotoxicity at relatively low paracetamol doses. Simultaneous alcohol and paracetamol ingestion reduces oxidative metabolism of paracetamol in both rodents and humans, predominantly as a consequence of depletion in cytosol of free NADPH. The possibilities that chronic alcohol use may predispose to paracetamol-related hepatotoxicity and that alcohol taken with paracetamol may protect against it, based on these metabolic observations, are examined in this review.

<!-- zh-translation:PMID-12006215-abstract -->
**摘要中文译文（按该文献原文翻译）**

英国和澳大利亚大多数对乙酰氨基酚肝毒性病例，源于带有自杀或类自杀意图的大量过量用药。相比之下，已有按治疗目的、在推荐或接近推荐剂量下出现严重肝毒性的报告，主要来自美国，并与慢性饮酒相关，由此形成一种广泛看法：慢性酗酒者在相对低剂量下易出现对乙酰氨基酚相关毒性。然而，酒精对对乙酰氨基酚代谢的影响很复杂。实验动物和人体研究表明，慢性饮酒使肝内细胞色素 P4502E1 含量短期增加二至三倍；它是负责生成对乙酰氨基酚有毒代谢物的主要同工酶，但临床上尚未证明推荐剂量对乙酰氨基酚的氧化代谢增加。慢性酗酒者的肝内谷胱甘肽含量降低已有记录；谷胱甘肽是解毒该反应性代谢物所必需的，其降低可能源于伴随的禁食和营养不良，这为该群体可能在相对低剂量下易发肝毒性提供了代谢基础。在啮齿动物和人类中，同时摄入酒精和对乙酰氨基酚会减少对乙酰氨基酚的氧化代谢，主要是由于细胞质中游离 NADPH 的耗竭。本综述依据这些代谢观察，考察慢性饮酒可能使人更易发生对乙酰氨基酚相关肝毒性，以及酒精与对乙酰氨基酚同时摄入可能起保护作用的可能性。
<!-- /zh-translation -->

### PMID 12517240

Paracetamol and asthma.

<!-- zh-translation:PMID-12517240-title -->
**标题中文**：对乙酰氨基酚与哮喘。
<!-- /zh-translation -->

Paracetamol (acetaminophen) is one of the over-the-counter analgesics that is used frequently for the self-management of some of the common disorders. There seems to be two types of relations between paracetamol and asthma - paracetamol intolerance leading to bronchospasm in analgesic-induced asthmatics; and the relation between asthma and the amount and frequency of consumption of paracetamol. Paracetamol is generally recommended as one of the safer analgesics in both analgesic tolerant and intolerant asthmatics, without the fear of severe bronchospasm that aspirin and other non-steroidal anti-inflammatory drugs can induce in these patients. However, Paracetamol is reported to cross-react with aspirin at a rate of approximately 20-30% in a dose-dependent way. Therefore, it should not be recommended to analgesic intolerant asthmatics, without performing oral provocation tests to prove its safety. The possible association between the amount and frequency of paracetamol consumption and the prevalence and degree of asthma as suggested by some of the recent surveys, needs to be investigated further.

<!-- zh-translation:PMID-12517240-abstract -->
**摘要中文译文（按该文献原文翻译）**

对乙酰氨基酚是一种非处方镇痛药，常用于一些常见疾病的自我管理。对乙酰氨基酚与哮喘之间似乎存在两类关系：对乙酰氨基酚不耐受导致镇痛药诱发性哮喘患者支气管痉挛；以及哮喘与对乙酰氨基酚用量和使用频率之间的关系。对乙酰氨基酚通常被推荐为镇痛药耐受和不耐受的哮喘患者中较安全的镇痛药之一，无需担忧阿司匹林及其他非甾体抗炎药可能在这些患者中诱发的严重支气管痉挛。然而，有报告称，对乙酰氨基酚与阿司匹林的交叉反应率约为 20-30%，且呈剂量依赖性。因此，在未进行口服激发试验证明安全性之前，不应将其推荐给镇痛药不耐受的哮喘患者。近期一些调查提示，对乙酰氨基酚用量及使用频率与哮喘患病率及程度可能有关，这种关联需要进一步调查。
<!-- /zh-translation -->

### PMID 12706999

Management of paracetamol poisoning.

<!-- zh-translation:PMID-12706999-title -->
**标题中文**：对乙酰氨基酚中毒的处理。
<!-- /zh-translation -->

Paracetamol is the most common substance involved in self-poisoning in the UK. The main advances made over the past five years in the management of early paracetamol poisoning, identification of risk factors for paracetamol poisoning, understanding of the mechanisms and management of late paracetamol poisoning and issues concerning the prevention of paracetamol poisoning are discussed.

<!-- zh-translation:PMID-12706999-abstract -->
**摘要中文译文（按该文献原文翻译）**

对乙酰氨基酚是英国自行服药中毒最常涉及的物质。本文讨论过去五年中，对乙酰氨基酚早期中毒处理、中毒危险因素识别、晚期中毒机制理解与处理，以及中毒预防问题方面的主要进展。
<!-- /zh-translation -->

### PMID 12749738

Tramadol/paracetamol.

<!-- zh-translation:PMID-12749738-title -->
**标题中文**：曲马多／对乙酰氨基酚。
<!-- /zh-translation -->

The orally administered fixed combination tablet of tramadol (centrally-acting opiate) plus paracetamol (acetaminophen; nonopiate, nonsalicylate analgesic) [37.5/325 mg] provides effective analgesia in patients with moderate to severe acute pain and those with chronic painful conditions characterised by intermittent exacerbations of pain. Two tramadol/paracetamol 37.5/325 mg tablets provided greater relief of dental pain over an 8-hour period than either agent alone, with a faster onset of action than tramadol alone and a longer duration of action than either agent as monotherapy. In patients with postoperative dental pain, two tramadol/paracetamol tablets (37.5/325 mg) provided similar analgesia to hydrocodone/paracetamol 10/650 mg over an 8-hour period. The addition of one or two tramadol/paracetamol 37.5/32 5mg tablets (up to four times daily) for 5 days to existing NSAID or cyclo-oxygenase-2 inhibitor analgesic therapy provided effective pain relief in patients with osteoarthritis flare pain. Tramadol/paracetamol 37.5/325 mg provided similar efficacy to that of codeine/paracetamol 30/300 mg in patients with chronic back pain in a 4-week, randomised, double-blind trial (a maximum of 10 tablets or capsules per day of the active drug).

<!-- zh-translation:PMID-12749738-abstract -->
**摘要中文译文（按该文献原文翻译）**

口服固定复方片剂由曲马多（中枢作用的阿片类药物）与对乙酰氨基酚（非阿片类、非水杨酸类镇痛药）组成，规格为 37.5/325 mg，可为中重度急性疼痛患者和以间歇性疼痛加重为特征的慢性疼痛患者提供有效镇痛。两片曲马多／对乙酰氨基酚 37.5/325 mg 片剂，在 8 小时内对牙痛的缓解优于任一种成分单用，起效快于曲马多单药，作用持续时间也长于任一单药。在术后牙痛患者中，两片曲马多／对乙酰氨基酚片剂（37.5/325 mg）在 8 小时内提供的镇痛效果与氢可酮／对乙酰氨基酚 10/650 mg 相似。在已有 NSAID 或环氧合酶-2 抑制剂镇痛治疗基础上，加用一至两片曲马多／对乙酰氨基酚 37.5/32 5mg 片剂（原文空格保留），每日最多四次、持续 5 天，可有效缓解骨关节炎发作疼痛。在一项持续 4 周的随机双盲试验中，曲马多／对乙酰氨基酚 37.5/325 mg 与可待因／对乙酰氨基酚 30/300 mg 对慢性背痛的疗效相似（活性药物每日最多 10 片或 10 粒胶囊）。
<!-- /zh-translation -->

### PMID 14758789

[Tolerability of paracetamol].

<!-- zh-translation:PMID-14758789-title -->
**标题中文**：［对乙酰氨基酚的耐受性］。
<!-- /zh-translation -->

Paracetamol (acetaminophen) is a well-tolerated drug at therapeutic doses and this safety profile is a major factor in the very wide use of the drug. It is well known that paracetamol is converted by the hepatic cytochrome P450 system to reactive compounds. Less well known is that paracetamol is also metabolized to the same reactive compounds by myeloperoxidase and the peroxidase function of cycloxygenase (COX)-1. The reactive metabolites lead to hepatotoxicity following overdosage. Similar hepatotoxicity has been reported after therapeutic doses, but critical analysis indicates that most patients with alleged toxicity from therapeutic doses have taken overdoses. Associations between the use of paracetamol and chronic renal diseases, gastrointestinal toxicity and asthma may be due to biases in case-control studies. In particular, biases may be caused by the perceived safety of paracetamol in these diseases. Selective inhibition of the delayed pathway of prostaglandin synthesis is consistent with the gastrointestinal safety of paracetamol and its safety in the majority of aspirin-sensitive asthmatics. Despite the conversion of paracetamol to reactive compounds, hypersensitivity reactions are rare, although urticaria is produced in occasional patients.

<!-- zh-translation:PMID-14758789-abstract -->
**摘要中文译文（按该文献原文翻译）**

对乙酰氨基酚在治疗剂量下耐受性良好，这种安全性表现是其广泛使用的重要原因。众所周知，对乙酰氨基酚经肝细胞色素 P450 系统转化为反应性化合物。较少为人所知的是，髓过氧化物酶以及环氧合酶（COX）-1 的过氧化物酶功能也可将其代谢成相同的反应性化合物。过量用药后，这些反应性代谢物导致肝毒性。治疗剂量后也曾报告类似肝毒性，但批判性分析表明，大多数被称为因治疗剂量出现毒性的患者实际上服用了过量药物。对乙酰氨基酚使用与慢性肾病、胃肠毒性及哮喘的关联，可能源于病例对照研究中的偏倚。尤其是，偏倚可能由人们认为该药在这些疾病中安全而产生。对前列腺素合成延迟通路的选择性抑制，与对乙酰氨基酚的胃肠安全性，以及它在多数阿司匹林敏感性哮喘患者中的安全性一致。尽管该药会转化为反应性化合物，超敏反应仍较少见，但少数患者会出现荨麻疹。
<!-- /zh-translation -->

### PMID 14758791

[New perspectives on paracetamol].

<!-- zh-translation:PMID-14758791-title -->
**标题中文**：［对乙酰氨基酚的新视角］。
<!-- /zh-translation -->

Paracetamol (acetaminophen) is well established as a leading non-prescription antipyretic analgesic drug. Future developments are likely to include new formulations to achieve rapid absorption for a fast onset of action, and prolonged absorption to extend the duration of action for regular long-term administration. Better dosage forms are also required for rectal administration. The availability of intravenous paracetamol has greatly extended the use of this drug as an adjunct to postoperative analgesia and for control of fever in the intensive care setting. Intravenous paracetamol is available in only a few countries at present, but it seems inevitable that it will be marketed much more widely in the future. The misuse of paracetamol as a fashionable agent for self-poisoning seems likely to continue, and liver failure may still occur in the small proportion of overdose patients who present too late for effective antidotal treatment with N-acetylcysteine. Much effort is being devoted to the study of the molecular mechanisms of paracetamol hepatotoxicity, and it is hoped that further advances may make it possible to prevent liver failure in all patients, irrespective of delays in presentation. At the same time, there is great interest in the mechanisms of the therapeutic actions of paracetamol and its effects on the different isoforms of cyclo-oxygenase. There will probably be important new findings in this area and these may lead to wider clinical use. Meantime, possible novel therapeutic applications for paracetamol include its use as an antioxidant to prevent atherosclerosis and cardiovascular disease by inhibiting the oxidation of low-density lipoproteins, and to prevent the formation of cataracts.

<!-- zh-translation:PMID-14758791-abstract -->
**摘要中文译文（按该文献原文翻译）**

对乙酰氨基酚已确立为主要的非处方退热镇痛药。未来的发展可能包括新制剂，使其快速吸收以迅速起效，或延长吸收以延长规律长期给药的作用时间。直肠给药也需要更好的剂型。静脉用对乙酰氨基酚的出现，大幅扩展了其作为术后镇痛辅助药物及重症监护中控制发热的用途。目前只有少数国家可获得静脉用对乙酰氨基酚，但未来在更多地区上市似乎不可避免。将对乙酰氨基酚作为一种流行的自行服药中毒药物而滥用的情况可能持续；在少数就诊过晚、无法接受有效 N-乙酰半胱氨酸解毒治疗的过量患者中，仍可能发生肝衰竭。研究者正在大力研究对乙酰氨基酚肝毒性的分子机制，希望进一步进展能使所有患者无论就诊延误多久都可避免肝衰竭。同时，人们对其治疗作用机制及其对不同环氧合酶同工酶的影响很感兴趣。这一领域可能出现重要新发现，并可能带来更广泛的临床应用。与此同时，潜在的新治疗用途包括将其作为抗氧化剂，通过抑制低密度脂蛋白氧化预防动脉粥样硬化及心血管疾病，并预防白内障形成。
<!-- /zh-translation -->

### PMID 1503665

Recent developments in the management of paracetamol (acetaminophen) poisoning.

<!-- zh-translation:PMID-1503665-title -->
**标题中文**：对乙酰氨基酚中毒处理的近期进展。
<!-- /zh-translation -->

Paracetamol (acetaminophen) poisoning accounts for almost a third of admissions to our district poisons unit, and is the commonest cause of death in such patients. Antidotal treatment may be effective up to 10h after overdose with oral methionine or up to 24h with acetylcysteine (not 15h as previously suggested for the latter). Patients taking paracetamol overdose while also receiving drugs which induce hepatic enzymes are more susceptible to liver damage, and antidotal treatment may be necessary at lower plasma paracetamol concentrations (50% of the normal treatment line). As survival following liver transplantation is now increasing, it is important to identify early prognostic indicators in fulminant hepatic failure, so that those patients with a high chance of fatal outcome can be considered for transplantation. Useful indicators are the presence of acidosis, marked prolongation of prothrombin time or a continued rise in prothrombin time on day 4 after the overdose. There is no evidence that paracetamol or acetylcysteine are teratogenic in pregnancy. Delays in administering acetylcysteine after paracetamol poisoning in pregnancy have been shown to increase the risk of spontaneous abortion and fetal death. Thus, acetylcysteine should be started as early as possible where treatment is indicated.

<!-- zh-translation:PMID-1503665-abstract -->
**摘要中文译文（按该文献原文翻译）**

对乙酰氨基酚中毒占本地区中毒救治单元入院人数的近三分之一，也是这类患者最常见的死亡原因。过量后，口服蛋氨酸解毒治疗最长可在 10 小时内有效，乙酰半胱氨酸则最长可在 24 小时内有效（并非此前认为的 15 小时）。过量服用对乙酰氨基酚且同时接受肝酶诱导药物的患者更易发生肝损伤，可能需要在更低的血浆对乙酰氨基酚浓度下开始解毒治疗（正常治疗线的 50%）。随着肝移植后生存率提高，识别暴发性肝衰竭的早期预后指标十分重要，以便考虑对高死亡风险患者进行移植。有用指标包括酸中毒、凝血酶原时间显著延长，或过量后第 4 天凝血酶原时间继续升高。没有证据表明对乙酰氨基酚或乙酰半胱氨酸在妊娠中具有致畸性。妊娠期对乙酰氨基酚中毒后延迟给予乙酰半胱氨酸，已被证明会增加自然流产和胎儿死亡风险。因此，存在治疗指征时，应尽早开始乙酰半胱氨酸治疗。
<!-- /zh-translation -->

### PMID 15662293

Drug interactions with paracetamol.

<!-- zh-translation:PMID-15662293-title -->
**标题中文**：对乙酰氨基酚的药物相互作用。
<!-- /zh-translation -->

Paracetamol (acetaminophen) is one of the most commonly used analgesic antipyretic drugs worldwide, and it is widely available by prescription and over the counter (OTC). Fortunately, few clinically significant drug interactions have been documented. There is probable potentiation of hepatotoxicity following an overdose from the paracetamol metabolite NAPQI by enzyme-inducing drugs. There is considerable controversy regarding the possible interaction with warfarin in its potential to increase its anticoagulant effects because of discrepancies between observational studies and those in healthy volunteers. Otherwise, no serious adverse drug interactions with therapeutic doses of paracetamol have been confirmed in humans. Because the absorption of paracetamol is so dependent on gastric emptying, other drugs that alter gastric emptying can change its pharmacokinetics; but this would not cause serious adverse effects. Although animal experiments have demonstrated that many compounds can modify paracetamol hepatotoxicity, these are unlikely to be important at therapeutic doses.

<!-- zh-translation:PMID-15662293-abstract -->
**摘要中文译文（按该文献原文翻译）**

对乙酰氨基酚是全球最常用的镇痛退热药之一，可通过处方和非处方渠道广泛获得。幸运的是，已记录的有临床意义的药物相互作用很少。酶诱导药物可能增强过量后由对乙酰氨基酚代谢物 NAPQI 导致的肝毒性。关于它与华法林可能发生相互作用、增强抗凝作用，观察性研究与健康志愿者研究之间存在差异，因此争议很大。除此之外，在人类中，尚未确认治疗剂量对乙酰氨基酚存在严重的不良药物相互作用。由于对乙酰氨基酚吸收高度依赖胃排空，其他改变胃排空的药物可改变其药代动力学；但这不会造成严重不良反应。虽然动物实验表明，许多化合物能改变对乙酰氨基酚肝毒性，但在治疗剂量下，这些影响不太可能具有重要意义。
<!-- /zh-translation -->

### PMID 15733027

Tolerability of paracetamol.

<!-- zh-translation:PMID-15733027-title -->
**标题中文**：对乙酰氨基酚的耐受性。
<!-- /zh-translation -->

The excellent tolerability of therapeutic doses of paracetamol (acetaminophen) is a major factor in the very wide use of the drug. The major problem in the use of paracetamol is its hepatotoxicity after an overdose. Hepatotoxicity has also been reported after therapeutic doses, but critical analysis indicates that most patients with alleged toxicity from therapeutic doses have taken overdoses. Importantly, prospective studies indicate that therapeutic doses of paracetamol are an unlikely cause of hepatotoxicity in patients who ingest moderate to large amounts of alcohol. Controlled clinical trials have found that paracetamol is very well tolerated by the gastrointestinal tract. While variable results have been found in case control studies, most studies have shown no change or a small increase in the relative risk of perforations, ulcer or bleeding in the upper gastrointestinal tract. However, associations between the use of paracetamol and gastrointestinal toxicity, as well as with chronic renal disease and asthma, are very likely to reflect biases in some case control studies. In particular, such biases may be caused by the perceived high tolerability of paracetamol in these diseases. The consequent use of paracetamol in these diseases states then leads to an apparent association between paracetamol and the disease. Despite metabolism of paracetamol to reactive compounds, hypersensitivity reactions are rare, although urticaria occurs in occasional patients. Paracetamol appears to be well tolerated during pregnancy although prospective studies are required.

<!-- zh-translation:PMID-15733027-abstract -->
**摘要中文译文（按该文献原文翻译）**

治疗剂量对乙酰氨基酚具有极佳耐受性，这是该药广泛使用的重要原因。使用该药的主要问题是过量后的肝毒性。治疗剂量后也曾有肝毒性报告，但批判性分析表明，大多数被称为因治疗剂量出现毒性的患者实际上服用了过量药物。值得注意的是，前瞻性研究表明，在中到大量饮酒的患者中，治疗剂量对乙酰氨基酚不太可能引起肝毒性。对照临床试验发现，胃肠道对对乙酰氨基酚的耐受性很好。虽然病例对照研究结果不一，但多数研究显示，上消化道穿孔、溃疡或出血的相对风险不变或仅小幅增加。然而，对乙酰氨基酚使用与胃肠毒性、慢性肾病及哮喘的关联，很可能反映了某些病例对照研究中的偏倚。尤其是，这些偏倚可能由人们认为该药在这些疾病中耐受性高而引起。由此在这些疾病状态下使用对乙酰氨基酚，随后便形成了药物与疾病之间的表面关联。尽管该药被代谢为反应性化合物，超敏反应仍较少见，但少数患者会出现荨麻疹。对乙酰氨基酚在妊娠中似乎耐受性良好，但仍需要前瞻性研究。
<!-- /zh-translation -->

### PMID 19881460

What anesthesiologists should know about paracetamol (acetaminophen).

<!-- zh-translation:PMID-19881460-title -->
**标题中文**：麻醉科医生应了解的对乙酰氨基酚知识。
<!-- /zh-translation -->

Paracetamol is widely used in the management of acute and chronic pain. The purpose of this review is to give anesthesiologists answers to some of the most common questions about paracetamol, specifically the following questions. What is the mechanism of action of paracetamol? Is paracetamol a NSAID? Which endogenous analgesic systems are influenced by paracetamol? Are the perceived concerns about paracetamol use real? What new research is there into paracetamol-induced liver failure? Is paracetamol safe for use by patients with liver disease or those taking anticoagulants? How effective is paracetamol for the management of postoperative pain? Does paracetamol have any opioid-sparing effects? Which formula has the best analgesic efficacy? Which route of administration has the better pharmacokinetic profile? Is the concentration of paracetamol in blood or cerebrospinal fluid relevant to the analgesic effect? Which starting dose should be administrated in intravenous infusion?

<!-- zh-translation:PMID-19881460-abstract -->
**摘要中文译文（按该文献原文翻译）**

对乙酰氨基酚广泛用于急性和慢性疼痛管理。本综述旨在回答麻醉科医生关于对乙酰氨基酚的一些最常见问题，具体包括：其作用机制是什么？它是非甾体抗炎药吗？它影响哪些内源性镇痛系统？对其使用的担忧是否属实？对乙酰氨基酚诱发肝衰竭有哪些新研究？肝病患者或使用抗凝药者使用它是否安全？它对术后疼痛的管理有多有效？是否具有减少阿片类药物用量的作用？哪种制剂的镇痛效果最好？哪种给药途径具有更好的药代动力学特征？血液或脑脊液中的浓度是否与镇痛效果有关？静脉输注应给予什么起始剂量？
<!-- /zh-translation -->

### PMID 20624245

A risk-benefit assessment of paracetamol (acetaminophen) combined with caffeine.

<!-- zh-translation:PMID-20624245-title -->
**标题中文**：对乙酰氨基酚与咖啡因联用的风险收益评估。
<!-- /zh-translation -->

OBJECTIVE: To determine the risk: benefit of paracetamol combined with caffeine in the short-term management of acute pain conditions.
DESIGN: Database searches were conducted to identify double-blind trials comparing paracetamol/caffeine with paracetamol alone (benefit analysis) and any data pertaining to hepatotoxicity of paracetamol when combined with caffeine (risk analysis).
INTERVENTIONS: Paracetamol/caffeine (1,000 mg/130 mg) vs paracetamol (1,000 mg) alone.
OUTCOME MEASURES: Assessment of benefit has been derived by meta-analysis. Information on the pain condition and number of patients studied, dosing regimen, study design and analgesic outcome measures (total pain relief scores) was extracted and dichotomous outcomes were obtained by calculating the number of patients in each treatment group who achieved at least 50% of the maximum total pain relief score. Assessment of risk has been made by appraisal of the literature.
RESULTS: Eight studies from four papers provided sufficient quantitative data for satisfactory meta-analysis. The relative benefit (of achieving at least 50% pain relief) of paracetamol/caffeine vs paracetamol alone was 1.12 (95% Confidence Interval 1.05-1.19) across a number of acute pain states (dysmenorrhoea, headache, post-partum pain, and dental pain). Review of the effects of the combination of paracetamol and caffeine on the liver revealed no compelling data to suggest a clinically meaningful increase in hepatotoxicity with use of paracetamol/caffeine combinations.
CONCLUSIONS: Paracetamol/caffeine (1,000 mg/130 mg) is effective and safe for use in acute management of pain. The hepatotoxicity of overdoses of paracetamol results from its oxidative metabolism, caffeine does not produce any increase in oxidative metabolism of therapeutic concentrations of paracetamol.

<!-- zh-translation:PMID-20624245-abstract -->
**摘要中文译文（按该文献原文翻译）**

目的：确定对乙酰氨基酚与咖啡因联用，短期管理急性疼痛状态的风险收益。

设计：通过数据库检索识别比较对乙酰氨基酚／咖啡因与对乙酰氨基酚单药的双盲试验（获益分析），以及任何涉及对乙酰氨基酚与咖啡因联用时肝毒性的数据（风险分析）。

干预：对乙酰氨基酚／咖啡因（1,000 mg/130 mg）与对乙酰氨基酚（1,000 mg）单药比较。

结局指标：通过荟萃分析评估获益。提取疼痛状态、研究患者人数、给药方案、研究设计和镇痛结局指标（总疼痛缓解评分），并通过计算各治疗组达到最大总疼痛缓解评分至少 50% 的患者人数获得二分类结局。通过文献评价评估风险。

结果：四篇论文中的八项研究提供了足够定量数据，可进行满意的荟萃分析。在多种急性疼痛状态（痛经、头痛、产后疼痛和牙痛）中，对乙酰氨基酚／咖啡因与对乙酰氨基酚单药相比，实现至少 50% 疼痛缓解的相对获益为 1.12（95% 置信区间 1.05-1.19）。对两药联用对肝脏影响的回顾，未发现令人信服的数据提示使用对乙酰氨基酚／咖啡因复方会使肝毒性产生有临床意义的增加。

结论：对乙酰氨基酚／咖啡因（1,000 mg/130 mg）用于急性疼痛管理有效且安全。过量对乙酰氨基酚的肝毒性源于其氧化代谢；咖啡因不会增加治疗浓度对乙酰氨基酚的氧化代谢。
<!-- /zh-translation -->

### PMID 25690237

Paracetamol overdose.

<!-- zh-translation:PMID-25690237-title -->
**标题中文**：对乙酰氨基酚过量。
<!-- /zh-translation -->

Paracetamol is safe and effective at the therapeutic dose. It is beneficial as an analgesic and is an effective antipyretic. Paracetamol is cheap and easy to buy over the counter, which makes it a common choice in intentional overdose.

<!-- zh-translation:PMID-25690237-abstract -->
**摘要中文译文（按该文献原文翻译）**

对乙酰氨基酚在治疗剂量下安全有效。它具有镇痛益处，也是一种有效的退热药。该药价格低廉、容易以非处方方式购买，因此成为故意过量用药中的常见选择。
<!-- /zh-translation -->

### PMID 26299912

[Paracetamol (acetaminophen) use in neonatology: a (re)appreciation of an old drug].

<!-- zh-translation:PMID-26299912-title -->
**标题中文**：［新生儿科使用对乙酰氨基酚：对一种老药的（重新）认识］。
<!-- /zh-translation -->

In neonates, paracetamol is mainly used for its analgesic action. This drug is actually preferred by neonatologists because of its broad therapeutic index. Recently, it has been demonstrated that paracetamol is also an anti-cyclooxygenase (COX) medication through its inhibitory action on the peroxidase arm of central and peripheral COX (Boutaud et al., 2002; Toussaint et al., 2010; Graham et al., 2013; Hinz et al., 2008; Hinz and Brune, 2011). As such, this drug interferes with the synthesis of prostaglandins. This inhibition of peroxidase is, however, limited to a low concentration of arachidonic acid (AA) (around 2μM, in vitro) when the plasmatic concentration of paracetamol is experimentally 10μM, actually within the same range as compared to the therapeutic concentrations in vivo. This may partly explain its low anti-inflammatory effect as compared to ibuprofen and indomethacin, which exert their inhibition on COX whatever the AA concentrations are. This new well-demonstrated action of paracetamol on peripheral COX-2 of intact cells could explain recent observations making this drug a potential alternative in treating patent ductus arteriosus. However, the higher dosages that have been claimed by some authors in this indication still remain to be validated. This inhibition that paracetamol shows on the physiological synthesis of prostaglandins E2 (PGE2) could also explain some long-term immune deviations because the physiological concentration of PGE2 is a well-known actor in the genesis of immune homeostasis in the submucosal area. Indeed, recent epidemiology studies have pointed out immune deviations in children repeatedly exposed to paracetamol earlier in life. Consequently, this is actually the new discovery of an old drug. From these new data on paracetamol, a more focused pharmacovigilance on the long-term effects of paracetamol repeatedly given in the early stage should be urgently initiated.

<!-- zh-translation:PMID-26299912-abstract -->
**摘要中文译文（按该文献原文翻译）**

在新生儿中，对乙酰氨基酚主要用于镇痛。由于其治疗指数宽，目前新生儿科医生更倾向使用该药。近期已证明，对乙酰氨基酚也具有抗环氧合酶（COX）作用，可抑制中枢和外周 COX 的过氧化物酶部分（Boutaud 等，2002；Toussaint 等，2010；Graham 等，2013；Hinz 等，2008；Hinz 和 Brune，2011）。因此，该药干扰前列腺素合成。然而，这种过氧化物酶抑制仅限于低花生四烯酸（AA）浓度（体外约 2μM），实验中对乙酰氨基酚血浆浓度为 10μM，实际上与体内治疗浓度处于同一范围。这或许部分解释了它相对于布洛芬和吲哚美辛较弱的抗炎作用；后两者无论 AA 浓度如何均可抑制 COX。对乙酰氨基酚对完整细胞外周 COX-2 的这种新近得到充分证明的作用，可能解释近期将其视为治疗动脉导管未闭潜在替代药物的观察。然而，一些作者在这一适应证中提出的较高剂量仍有待验证。对乙酰氨基酚对前列腺素 E2（PGE2）生理合成的抑制，也可能解释某些长期免疫偏离，因为生理浓度的 PGE2 是黏膜下区域免疫稳态形成中的已知参与者。近期流行病学研究确实指出，生命早期反复接触对乙酰氨基酚的儿童存在免疫偏离。因此，这实际上是对一种老药的新发现。根据这些新资料，应尽快启动更有针对性的药物警戒，关注早期阶段重复给予对乙酰氨基酚的长期影响。
<!-- /zh-translation -->

### PMID 26460177

Can paracetamol (acetaminophen) be administered to patients with liver impairment?

<!-- zh-translation:PMID-26460177-title -->
**标题中文**：肝功能受损患者可以使用对乙酰氨基酚吗？
<!-- /zh-translation -->

Although 60 years have passed since it became widely available on the therapeutic market, paracetamol dosage in patients with liver disease remains a controversial subject. Fulminant hepatic failure has been a well documented consequence of paracetamol overdose since its introduction, while short and long term use have both been associated with elevation of liver transaminases, a surrogate marker for acute liver injury. From these reports it has been assumed that paracetamol use should be restricted or the dosage reduced in patients with chronic liver disease. We review the factors that have been purported to increase risk of hepatocellular injury from paracetamol and the pharmacokinetic alterations in different pathologies of chronic liver disease which may affect this risk. We postulate that inadvertent under-dosing may result in concentrations too low to enable efficacy. Specific research to improve the evidence base for prescribing paracetamol in patients with different aetiologies of chronic liver disease is needed.

<!-- zh-translation:PMID-26460177-abstract -->
**摘要中文译文（按该文献原文翻译）**

尽管对乙酰氨基酚进入治疗市场并广泛应用已有 60 年，其在肝病患者中的剂量仍有争议。自引入以来，暴发性肝衰竭一直是其过量后有充分记录的后果；短期和长期使用均与肝转氨酶升高有关，而肝转氨酶是急性肝损伤的替代标志物。依据这些报告，人们推测慢性肝病患者应限制使用或降低剂量。本文回顾了被认为会增加对乙酰氨基酚肝细胞损伤风险的因素，以及不同慢性肝病病理状态下可能影响该风险的药代动力学改变。我们提出，非故意的给药不足可能使浓度过低而无法发挥疗效。有必要开展针对性研究，改善不同病因慢性肝病患者使用对乙酰氨基酚处方的证据基础。
<!-- /zh-translation -->

### PMID 27611037

Paracetamol in intensive care - intravenous, oral or not at all?

<!-- zh-translation:PMID-27611037-title -->
**标题中文**：重症监护中的对乙酰氨基酚：静脉给药、口服，还是完全不用？
<!-- /zh-translation -->

（本地记录无摘要）

<!-- zh-translation:PMID-27611037-abstract -->
**摘要中文译文（按该文献原文翻译）**

（本地记录无摘要，不补写译文。）
<!-- /zh-translation -->

### PMID 28720398

Perinatal and neonatal use of paracetamol for pain relief.

<!-- zh-translation:PMID-28720398-title -->
**标题中文**：围产期和新生儿使用对乙酰氨基酚镇痛。
<!-- /zh-translation -->

Paracetamol (acetaminophen) is the most widely used drug to treat pain or fever in pregnant women or neonates, but its pharmacokinetics (PK) and pharmacodynamics (PD) warrant a focused analysis. During pregnancy, there is an important increase in paracetamol clearance. Consequently, it is reasonable to anticipate that the analgesic effect of paracetamol will decrease faster, whereas higher doses may result in even higher oxidative toxic metabolites. Therefore, most peripartal PD data relate to multimodal analgesia strategies. In neonates, weight/size is the most relevant covariate of paracetamol PK. This resulted in proposed dosing regimens containing higher doses than currently prescribed in the label for term neonates. Using adequate dosing, paracetamol is a poor procedural analgesic, is effective for mild-to-moderate pain, and has morphine-sparing effects. Short-term safety has been well documented, and there is active research investigating the potential association between paracetamol exposure and atopy, fertility, and neurobehavior.

<!-- zh-translation:PMID-28720398-abstract -->
**摘要中文译文（按该文献原文翻译）**

对乙酰氨基酚是孕妇和新生儿治疗疼痛或发热最广泛使用的药物，但其药代动力学（PK）和药效动力学（PD）值得专门分析。妊娠期间，对乙酰氨基酚清除率显著增加。因此，可以合理预期其镇痛效果会更快消退，而较高剂量可能产生更多氧化性有毒代谢物。因此，大多数围分娩期药效数据涉及多模式镇痛策略。在新生儿中，体重／体型是对乙酰氨基酚药代动力学最相关的协变量。这促成了所提出的给药方案，其中剂量高于当前足月新生儿说明书规定的剂量。采用适当给药时，对乙酰氨基酚对操作性疼痛的镇痛效果较差，对轻至中度疼痛有效，并可减少吗啡用量。短期安全性已有充分记录，目前正在积极研究对乙酰氨基酚暴露与特应性、生育能力及神经行为之间的潜在关联。
<!-- /zh-translation -->

### PMID 29473717

Interventions for paracetamol (acetaminophen) overdose.

<!-- zh-translation:PMID-29473717-title -->
**标题中文**：对乙酰氨基酚过量的干预措施。
<!-- /zh-translation -->

BACKGROUND: Paracetamol (acetaminophen) is the most widely used non-prescription analgesic in the world. Paracetamol is commonly taken in overdose either deliberately or unintentionally. In high-income countries, paracetamol toxicity is a common cause of acute liver injury. There are various interventions to treat paracetamol poisoning, depending on the clinical status of the person. These interventions include inhibiting the absorption of paracetamol from the gastrointestinal tract (decontamination), removal of paracetamol from the vascular system, and antidotes to prevent the formation of, or to detoxify, metabolites.
OBJECTIVES: To assess the benefits and harms of interventions for paracetamol overdosage irrespective of the cause of the overdose.
SEARCH METHODS: We searched The Cochrane Hepato-Biliary Group Controlled Trials Register (January 2017), CENTRAL (2016, Issue 11), MEDLINE (1946 to January 2017), Embase (1974 to January 2017), and Science Citation Index Expanded (1900 to January 2017). We also searched the World Health Organization International Clinical Trials Registry Platform and ClinicalTrials.gov database (US National Institute of Health) for any ongoing or completed trials (January 2017). We examined the reference lists of relevant papers identified by the search and other published reviews.
SELECTION CRITERIA: Randomised clinical trials assessing benefits and harms of interventions in people who have ingested a paracetamol overdose. The interventions could have been gastric lavage, ipecacuanha, or activated charcoal, or various extracorporeal treatments, or antidotes. The interventions could have been compared with placebo, no intervention, or to each other in differing regimens.
DATA COLLECTION AND ANALYSIS: Two review authors independently extracted data from the included trials. We used fixed-effect and random-effects Peto odds ratios (OR) with 95% confidence intervals (CI) for analysis of the review outcomes. We used the Cochrane 'Risk of bias' tool to assess the risks of bias (i.e. systematic errors leading to overestimation of benefits and underestimation of harms). We used Trial Sequential Analysis to control risks of random errors (i.e. play of chance) and GRADE to assess the quality of the evidence and constructed 'Summary of findings' tables using GRADE software.
MAIN RESULTS: We identified 11 randomised clinical trials (of which one acetylcysteine trial was abandoned due to low numbers recruited), assessing several different interventions in 700 participants. The variety of interventions studied included decontamination, extracorporeal measures, and antidotes to detoxify paracetamol's toxic metabolite; which included methionine, cysteamine, dimercaprol, or acetylcysteine. There were no randomised clinical trials of agents that inhibit cytochrome P-450 to decrease the activation of the toxic metabolite N-acetyl-p-benzoquinone imine.Of the 11 trials, only two had two common outcomes, and hence, we could only meta-analyse two comparisons. Each of the remaining comparisons included outcome data from one trial only and hence their results are presented as described in the trials. All trial analyses lack power to access efficacy. Furthermore, all the trials were at high risk of bias. Accordingly, the quality of evidence was low or very low for all comparisons. Interventions that prevent absorption, such as gastric lavage, ipecacuanha, or activated charcoal were compared with placebo or no intervention and with each other in one four-armed randomised clinical trial involving 60 participants with an uncertain randomisation procedure and hence very low quality. The trial presented results on lowering plasma paracetamol levels. Activated charcoal seemed to reduce the absorption of paracetamol, but the clinical benefits were unclear. Activated charcoal seemed to have the best risk:benefit ratio among gastric lavage, ipecacuanha, or supportive treatment if given within four hours of ingestion. There seemed to be no difference between gastric lavage and ipecacuanha, but gastric lavage and ipecacuanha seemed more effective than no treatment (very low quality of evidence). Extracorporeal interventions included charcoal haemoperfusion compared with conventional treatment (supportive care including gastric lavage, intravenous fluids, and fresh frozen plasma) in one trial with 16 participants. The mean cumulative amount of paracetamol removed was 1.4 g. One participant from the haemoperfusion group who had ingested 135 g of paracetamol, died. There were no deaths in the conventional treatment group. Accordingly, we found no benefit of charcoal haemoperfusion (very low quality of evidence). Acetylcysteine appeared superior to placebo and had fewer adverse effects when compared with dimercaprol or cysteamine. Acetylcysteine superiority to methionine was unproven. One small trial (low quality evidence) found that acetylcysteine may reduce mortality in people with fulminant hepatic failure (Peto OR 0.29, 95% CI 0.09 to 0.94). The most recent randomised clinical trials studied different acetylcysteine regimens, with the primary outcome being adverse events. It was unclear which acetylcysteine treatment protocol offered the best efficacy, as most trials were underpowered to look at this outcome. One trial showed that a modified 12-hour acetylcysteine regimen with a two-hour acetylcysteine 100 mg/kg bodyweight loading dose was associated with significantly fewer adverse reactions compared with the traditional three-bag 20.25-hour regimen (low quality of evidence). All Trial Sequential Analyses showed lack of sufficient power. Children were not included in the majority of trials. Hence, the evidence pertains only to adults.
AUTHORS' CONCLUSIONS: These results highlight the paucity of randomised clinical trials comparing different interventions for paracetamol overdose and their routes of administration and the low or very low level quality of the evidence that is available. Evidence from a single trial found activated charcoal seemed the best choice to reduce absorption of paracetamol. Acetylcysteine should be given to people at risk of toxicity including people presenting with liver failure. Further randomised clinical trials with low risk of bias and adequate number of participants are required to determine which regimen results in the fewest adverse effects with the best efficacy. Current management of paracetamol poisoning worldwide involves the administration of intravenous or oral acetylcysteine which is based mainly on observational studies. Results from these observational studies indicate that treatment with acetylcysteine seems to result in a decrease in morbidity and mortality, However, further evidence from randomised clinical trials comparing different treatments are needed.

<!-- zh-translation:PMID-29473717-abstract -->
**摘要中文译文（按该文献原文翻译）**

背景：对乙酰氨基酚是世界上使用最广泛的非处方镇痛药。该药常被故意或无意地过量服用。在高收入国家，对乙酰氨基酚毒性是急性肝损伤的常见原因。根据患者临床状态，可采取多种中毒干预措施，包括抑制胃肠道吸收（去污）、从血管系统清除对乙酰氨基酚，以及使用解毒剂阻止代谢物形成或使其解毒。

目的：评估对乙酰氨基酚过量干预措施的获益与危害，不区分过量原因。

检索方法：检索了 Cochrane 肝胆组对照试验注册库（2017 年 1 月）、CENTRAL（2016 年第 11 期）、MEDLINE（1946 年至 2017 年 1 月）、Embase（1974 年至 2017 年 1 月）和 Science Citation Index Expanded（1900 年至 2017 年 1 月）。还检索了世界卫生组织国际临床试验注册平台和 ClinicalTrials.gov（美国国立卫生研究院数据库），查找进行中或已完成试验（2017 年 1 月）。检查了检索到的相关论文及其他已发表综述的参考文献。

纳入标准：评估摄入过量对乙酰氨基酚者接受干预后获益与危害的随机临床试验。干预可以是洗胃、吐根、活性炭、各种体外治疗或解毒剂。可与安慰剂、不干预或不同方案的其他干预比较。

资料收集与分析：两名综述作者独立提取纳入试验的数据。使用固定效应和随机效应 Peto 比值比（OR）及 95% 置信区间（CI）分析综述结局。使用 Cochrane“偏倚风险”工具评估偏倚风险，即可能高估获益、低估危害的系统误差。使用试验序贯分析控制随机误差风险，并采用 GRADE 评价证据质量，使用 GRADE 软件制作“结果概要”表。

主要结果：识别出 11 项随机临床试验，其中一项乙酰半胱氨酸试验因招募人数过少而中止；这些试验在 700 名参与者中评估了多种不同干预。研究干预包括去污、体外措施，以及用于解毒对乙酰氨基酚有毒代谢物的药物，包括蛋氨酸、半胱胺、二巯丙醇或乙酰半胱氨酸。没有通过抑制细胞色素 P-450 来减少有毒代谢物 N-乙酰对苯醌亚胺活化的药物随机临床试验。在 11 项试验中，仅两项具有两个共同结局，因此只能对两组比较进行荟萃分析。其他每组比较均仅有一项试验的结局数据，故按各试验的描述呈现结果。所有试验分析的效能均不足以评估疗效。此外，所有试验的偏倚风险均高。因此，全部比较的证据质量均为低或很低。在一项包含 60 名参与者的四组随机临床试验中，将洗胃、吐根或活性炭等阻止吸收的干预与安慰剂或不干预比较，并彼此比较；该试验随机化程序不确定，因此证据质量很低。试验报告了降低血浆对乙酰氨基酚水平的结果。活性炭似乎减少对乙酰氨基酚吸收，但临床获益不明确。摄入后四小时内给予时，活性炭与洗胃、吐根或支持治疗相比，似乎具有最佳风险收益比。洗胃与吐根似乎没有差异，但两者似乎都比不治疗更有效（证据质量很低）。体外干预包括在一项 16 名参与者的试验中，将活性炭血液灌流与常规治疗比较；常规治疗包括洗胃、静脉补液和新鲜冰冻血浆等支持治疗。平均累积清除对乙酰氨基酚量为 1.4 g。血液灌流组中一名摄入 135 g 对乙酰氨基酚的参与者死亡，常规治疗组没有死亡。因此，没有发现活性炭血液灌流的获益（证据质量很低）。乙酰半胱氨酸似乎优于安慰剂，且比二巯丙醇或半胱胺的不良反应少；其优于蛋氨酸尚未经证实。一项小型试验（低质量证据）发现，乙酰半胱氨酸可能降低暴发性肝衰竭患者的死亡率（Peto OR 0.29，95% CI 0.09 至 0.94）。最新的随机临床试验研究了不同乙酰半胱氨酸方案，主要结局是不良事件。由于多数试验不足以有效考察疗效结局，不清楚哪种方案疗效最佳。一项试验显示，与传统的三袋、20.25 小时方案相比，改良的 12 小时乙酰半胱氨酸方案（其中以两小时给予 100 mg/kg 体重负荷剂量）不良反应显著更少（低质量证据）。所有试验序贯分析均显示效能不足。多数试验未纳入儿童，因此证据仅涉及成人。

作者结论：这些结果突出表明，比较对乙酰氨基酚过量不同干预及给药途径的随机临床试验不足，且可用证据质量低或很低。单项试验的证据显示，活性炭似乎是减少吸收的最佳选择。应向有毒性风险者给予乙酰半胱氨酸，包括出现肝衰竭者。需要更多偏倚风险低、参与者人数充分的随机临床试验，以确定哪种方案不良反应最少而疗效最佳。目前全球对乙酰氨基酚中毒处理涉及静脉或口服乙酰半胱氨酸，主要基于观察性研究。这些观察性研究的结果表明，乙酰半胱氨酸治疗似乎使患病和死亡减少；但仍需比较不同治疗的随机临床试验提供更多证据。
<!-- /zh-translation -->

### PMID 31713183

Acetaminophen poisoning-induced heart injury: a case-based review.

<!-- zh-translation:PMID-31713183-title -->
**标题中文**：对乙酰氨基酚中毒诱发的心脏损伤：基于病例的综述。
<!-- /zh-translation -->

PURPOSE: Acetaminophen (Paracetamol, APAP) poisoning is frequently implicated in self-harm. Cases of acetaminophen-associated cardiotoxicity are rare in relation to the number of patients with acetaminophen poisoning. A review of acetaminophen cardiotoxicity in 1996 concluded that there was no decisive evidence demonstrating that acetaminophen overdose has a cardiotoxic effect. This review study aimed to determine whether acetaminophen could induce heart injury.
METHODS: We searched for keywords of acetaminophen, paracetamol, cardiotoxicity, heart injury, heart damage, myocarditis, pericarditis, myocardial infarction, and myocardial ischemia in Web of Science, PubMed, Scopus, Embase, Google Scholar, and Persian databases. The search included articles published from January 1950 to October 2018 with no language restrictions.
RESULTS: The search yielded 64 citations in English; 36 of the articles were excluded as they were not relevant; 5 articles were excluded since they were duplicates, leaving 23 articles. Full-text articles of the 23 citations were obtained and reviewed. Myocardial infarction, heart dysfunction and failure, cardiac arrhythmias, pericarditis, heart cell necrosis, and sudden cardiac death were reported in acetaminophen overdose.
CONCLUSIONS: Ddysrhythmias, heart failure, and various other cardiac effects could occur following acetaminophen induced hepatic failure. However, the evidence for direct injury on cardiac tissue is weak. Graphical abstract Potential mechanisms for cardiotoxicity of acetaminophen.

<!-- zh-translation:PMID-31713183-abstract -->
**摘要中文译文（按该文献原文翻译）**

目的：对乙酰氨基酚（Paracetamol、APAP）中毒经常涉及自伤。相对于对乙酰氨基酚中毒患者总数，与该药相关的心脏毒性病例较少见。1996 年的一篇心脏毒性综述认为，没有决定性证据证明对乙酰氨基酚过量具有心脏毒性。本综述研究旨在确定该药能否诱发心脏损伤。

方法：在 Web of Science、PubMed、Scopus、Embase、Google Scholar 和波斯语数据库中，以 acetaminophen、paracetamol、cardiotoxicity、heart injury、heart damage、myocarditis、pericarditis、myocardial infarction、myocardial ischemia 为关键词检索。纳入 1950 年 1 月至 2018 年 10 月发表的文章，不限语言。

结果：检索得到 64 条英文文献；其中 36 篇因不相关被排除，5 篇因重复被排除，剩余 23 篇。获得并审阅了这 23 篇的全文。对乙酰氨基酚过量中有心肌梗死、心功能障碍和衰竭、心律失常、心包炎、心脏细胞坏死及心源性猝死的报告。

结论：对乙酰氨基酚诱发肝衰竭后，可能发生心律失常、心力衰竭及其他多种心脏影响。然而，直接损伤心脏组织的证据较弱。图形摘要：对乙酰氨基酚心脏毒性的潜在机制。
<!-- /zh-translation -->

### PMID 35175416

Paracetamol (acetaminophen) use in infants and children was never shown to be safe for neurodevelopment: a systematic review with citation tracking.

<!-- zh-translation:PMID-35175416-title -->
**标题中文**：从未证明婴儿和儿童使用对乙酰氨基酚对神经发育安全：一项结合引文追踪的系统综述。
<!-- /zh-translation -->

Although widely believed by pediatricians and parents to be safe for use in infants and children when used as directed, increasing evidence indicates that early life exposure to paracetamol (acetaminophen) may cause long-term neurodevelopmental problems. Furthermore, recent studies in animal models demonstrate that cognitive development is exquisitely sensitive to paracetamol exposure during early development. In this study, evidence for the claim that paracetamol is safe was evaluated using a systematic literature search. Publications on PubMed between 1974 and 2017 that contained the keywords "infant" and either "paracetamol" or "acetaminophen" were considered. Of those initial 3096 papers, 218 were identified that made claims that paracetamol was safe for use with infants or children. From these 218, a total of 103 papers were identified as sources of authority for the safety claim.   Conclusion: A total of 52 papers contained actual experiments designed to test safety, and had a median follow-up time of 48 h. None monitored neurodevelopment. Furthermore, no trial considered total exposure to drug since birth, eliminating the possibility that the effects of drug exposure on long-term neurodevelopment could be accurately assessed. On the other hand, abundant and sufficient evidence was found to conclude that paracetamol does not induce acute liver damage in babies or children when used as directed. What is Known: • Paracetamol (acetaminophen) is widely thought by pediatricians and parents to be safe when used as directed in the pediatric population, and is the most widely used drug in that population, with more than 90% of children exposed to the drug in some reports. • Paracetamol is known to cause liver damage in adults under conditions of oxidative stress or when used in excess, but increasing evidence from studies in humans and in laboratory animals indicates that the target organ for paracetamol toxicity during early development is the brain, not the liver. What is New: • This study finds hundreds of published reports in the medical literature asserting that paracetamol is safe when used as directed, providing a foundation for the widespread belief that the drug is safe. • This study shows that paracetamol was proven to be safe by approximately 50 short-term studies demonstrating the drug's safety for the pediatric liver, but the drug was never shown to be safe for neurodevelopment. Paracetamol is widely believed to be safe for infants and children when used as directed, despite mounting evidence in humans and in laboratory animals indicating that the drug is not safe for neurodevelopment. An exhaustive search of published work cited for safe use of paracetamol in the pediatric population revealed 52 experimental studies pointing toward safety, but the median follow-up time was only 48 h, and neurodevelopment was never assessed.

<!-- zh-translation:PMID-35175416-abstract -->
**摘要中文译文（按该文献原文翻译）**

尽管儿科医生和家长普遍认为，按说明使用时对乙酰氨基酚对婴儿和儿童安全，但越来越多证据提示，生命早期暴露可能导致长期神经发育问题。此外，近期动物模型研究显示，早期发育阶段的认知发育对对乙酰氨基酚暴露极为敏感。本研究通过系统文献检索评估支持“对乙酰氨基酚安全”这一主张的证据。考察 PubMed 中 1974 至 2017 年包含 infant 及 paracetamol 或 acetaminophen 关键词的出版物。在最初的 3096 篇论文中，识别出 218 篇声称婴儿或儿童使用对乙酰氨基酚安全的论文；从这 218 篇中，又识别出 103 篇被作为安全性主张依据的权威来源。

结论：共 52 篇论文包含实际用于检验安全性的实验，中位随访时间为 48 h，没有一项监测神经发育。此外，没有试验考虑自出生起的药物总暴露量，因此无法准确评估药物暴露对长期神经发育的影响。另一方面，发现了充足证据，可得出按说明使用时对乙酰氨基酚不会在婴幼儿或儿童中诱发急性肝损伤的结论。

已知情况：儿科医生和家长普遍认为，对乙酰氨基酚按说明用于儿科人群是安全的；它是该人群中使用最广泛的药物，一些报告中超过 90% 的儿童曾接触该药。已知该药在氧化应激或过量条件下可引起成人肝损伤，但越来越多人体和实验动物研究证据提示，早期发育阶段的毒性靶器官是脑，而不是肝脏。

新发现：本研究发现数百篇已发表报告宣称对乙酰氨基酚按说明使用安全，为广泛的安全性信念提供了基础。本研究显示，约 50 项短期研究证明了该药对儿童肝脏的安全性，但从未证明其对神经发育安全。尽管越来越多人体和实验动物证据提示该药对神经发育不安全，人们仍广泛认为按说明使用时它对婴儿和儿童安全。对被引用为儿科安全依据的已发表研究作全面检索后，发现 52 项支持安全性的实验研究，但中位随访仅为 48 h，从未评估神经发育。
<!-- /zh-translation -->

### PMID 41182883

Treatment of Acute Paracetamol Overdose: A Comprehensive Overview.

<!-- zh-translation:PMID-41182883-title -->
**标题中文**：急性对乙酰氨基酚过量的治疗：综合概述。
<!-- /zh-translation -->

PURPOSE: Given its widespread availability, paracetamol (acetaminophen and p-aminophenol) is frequently ingested in overdose, making paracetamol poisoning one of the most common drug-induced poisonings worldwide.
METHODS: A comprehensive overview of recent developments in the treatment of acute paracetamol poisoning is presented, with the aim of improving clinicians' understanding of the diagnosis and treatment of patients with paracetamol poisoning.
RESULTS: Paracetamol's pharmacokinetics and toxicokinetics are examined, along with its toxicity (doses and early concentrations); massive overdose or high-risk ingestion; treatment of specific populations such as children, pregnant women, and patients with obesity; prognostic markers of paracetamol toxicity; gastrointestinal decontamination; renal replacement therapy; antidotal therapy with acetylcysteine dosing regimens; adverse reactions; and acetylcysteine alternatives or adjunctive therapies.
CONCLUSIONS: Although paracetamol poisoning seems straightforward in terms of risk assessment and treatment, the developments in its diagnosis and treatment reveal that this field is constantly evolving. Multiple factors must be considered in patients with paracetamol poisoning, making its treatment challenging. This comprehensive overview aims to address these challenges.

<!-- zh-translation:PMID-41182883-abstract -->
**摘要中文译文（按该文献原文翻译）**

目的：由于广泛可得，对乙酰氨基酚（原文括注为 acetaminophen 和 p-aminophenol，即对氨基苯酚）经常被过量摄入，使其中毒成为全球最常见的药物中毒之一。

方法：综合概述急性对乙酰氨基酚中毒治疗的近期进展，旨在增进临床医生对患者诊断和治疗的理解。

结果：考察了对乙酰氨基酚的药代动力学和毒代动力学，以及毒性（剂量和早期浓度）；大量过量或高风险摄入；儿童、孕妇和肥胖患者等特定人群的治疗；毒性预后标志物；胃肠道去污；肾脏替代治疗；乙酰半胱氨酸解毒方案；不良反应；以及乙酰半胱氨酸的替代或辅助疗法。

结论：虽然对乙酰氨基酚中毒的风险评估和治疗看似直接明了，但其诊疗进展表明该领域持续演变。处理患者时必须考虑多种因素，使治疗颇具挑战。本综合概述旨在应对这些挑战。
<!-- /zh-translation -->

### PMID 41712811

[Not Available].

<!-- zh-translation:PMID-41712811-title -->
**标题中文**：［标题不可用］。
<!-- /zh-translation -->

INTRODUCTION: Paracetamol is widely used as a first-line treatment for chronic pain because it is thought to be safe. Unlike non-steroidal anti-inflammatory drugs (NSAIDs), paracetamol is thought to have no cardiovascular effects and specially no effect on blood pressure (BP). However, some studies suggest that paracetamol may increase BP. Thus, our aim was to address a systematic review in order to investigate the effects of regular paracetamol intake on BP.
METHODS: To address this systematic review, a search on PubMed, Cochrane and Scopus is planned. A search on grey literature, registries, thesis and congress abstracts will be performed. We will include randomized clinical trials, interventional studies and observational studies. Studies on child bearing women and those with eclampsia or preeclampsia will be excluded. Besides, only studies using recommended dosage of paracetamol will be included. The primary outcomes of interest will be the change of BP before and after the intake of paracetamol.
DISCUSSION: Change of BP will be assessed on patients taking paracetamol. Any previous cardiovascular disease or hypertension will be raised in order to identify if there are risk factors of hypertension under paracetamol.

<!-- zh-translation:PMID-41712811-abstract -->
**摘要中文译文（按该文献原文翻译）**

引言：对乙酰氨基酚因被认为安全而广泛用作慢性疼痛的一线治疗。不同于非甾体抗炎药（NSAIDs），它被认为没有心血管影响，尤其不会影响血压（BP）。然而，一些研究提示该药可能升高血压。因此，我们计划开展系统综述，研究规律服用对乙酰氨基酚对血压的影响。

方法：为开展本系统综述，计划检索 PubMed、Cochrane 和 Scopus。还将检索灰色文献、注册库、学位论文和会议摘要。将纳入随机临床试验、干预性研究及观察性研究。将排除涉及育龄女性及子痫或子痫前期女性的研究。此外，仅纳入使用推荐剂量对乙酰氨基酚的研究。主要关注结局为服药前后的血压变化。

讨论：将评估服用对乙酰氨基酚患者的血压变化，并了解既往心血管疾病或高血压情况，以识别使用该药时发生高血压的危险因素。
<!-- /zh-translation -->

### PMID 7753607

[Paracetamol poisoning].

<!-- zh-translation:PMID-7753607-title -->
**标题中文**：［对乙酰氨基酚中毒］。
<!-- /zh-translation -->

Administration of paracetamol (acetaminophen) has analgetic and antipyretic effect. After trauma paracetamol has an anti-inflammatory activity. It was presumed that paracetamol in therapeutic doses had fewer and more acceptable side-effects than other analgetic drugs such as acetylsalicylic acid and NSAID-drugs. However, in toxic concentrations, paracetamol is more life-threatening. The toxic effects of paracetamol most often occur in the liver and kidneys. Phosphate and lactate turn-over can also be impaired. Paracetamol poisoning can induce temporary liver disfunction or even irreversible liver failure with liver transplantation as the only therapeutic possibility. Chronic alcoholics are especially at risk, as liver damage may occur following paracetamol even in recommended doses. When intoxication with paracetamol is presumed, administration of N-acetylcysteine is vital. N-acetylcysteine therapy should be initiated not later than 15 hours after paracetamol intake. Moreover, the antitoxic effect has been observed even when N-acetylcysteine therapy is initiated 24-36 hours after presumed paracetamol intake. Measures of preventing further absorption of paracetamol from the gastrointestinal tract should be taken. Activated charcoal should be given if less than two hours have passed since paracetamol intake. Between two and four hours following paracetamol intake gastric lavage should be performed. During the last 10 years the incidence of paracetamol self-poisoning has increased, but death following paracetamol poisoning is relatively constant at around nine per year in Denmark. It is suggested that the incidence of serious cases of paracetamol poisoning could be reduced by simple measures. Special attention should be paid to the risk-group of chronic alcoholics.

<!-- zh-translation:PMID-7753607-abstract -->
**摘要中文译文（按该文献原文翻译）**

对乙酰氨基酚具有镇痛和退热作用。创伤后，该药具有抗炎活性。过去人们认为，治疗剂量的对乙酰氨基酚比乙酰水杨酸和 NSAID 等其他镇痛药副作用更少、更易接受。然而，在毒性浓度下，对乙酰氨基酚对生命的威胁更大。毒性影响最常发生在肝脏和肾脏，磷酸盐和乳酸周转也可能受损。中毒可引起暂时性肝功能障碍，甚至不可逆肝衰竭，而肝移植成为唯一治疗可能。慢性酗酒者风险尤其高，因为即使以推荐剂量使用，也可能随后发生肝损伤。怀疑对乙酰氨基酚中毒时，给予 N-乙酰半胱氨酸至关重要。该治疗应在摄入后不迟于 15 小时开始。此外，即使在疑似摄入后 24-36 小时开始治疗，也观察到解毒效果。应采取措施防止药物从胃肠道进一步吸收。如果摄入后不足两小时，应给予活性炭；摄入后两至四小时，应进行洗胃。在过去 10 年中，对乙酰氨基酚自行服药中毒的发生有所增加，但在丹麦，相关死亡人数相对稳定，约为每年九人。有人提出，简单措施可能减少严重中毒病例的发生。应特别关注慢性酗酒者这一风险群体。
<!-- /zh-translation -->

### PMID 8127925

Paracetamol (acetaminophen) poisoning.

<!-- zh-translation:PMID-8127925-title -->
**标题中文**：对乙酰氨基酚中毒。
<!-- /zh-translation -->

Paracetamol poisoning caused by intentional overdose remains a common cause of morbidity. In this article the mechanism of toxicity and the clinical effects and treatment of poisoning, including specific antidotal therapy, are reviewed. Areas for further research directed at reducing morbidity and mortality from paracetamol poisoning are considered.

<!-- zh-translation:PMID-8127925-abstract -->
**摘要中文译文（按该文献原文翻译）**

故意过量用药引起的对乙酰氨基酚中毒仍是致病的常见原因。本文综述毒性机制以及中毒的临床影响和治疗，包括特异性解毒治疗，并讨论旨在降低对乙酰氨基酚中毒患病和死亡负担的进一步研究领域。
<!-- /zh-translation -->
