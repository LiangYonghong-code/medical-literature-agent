# dev v7 回答质量审查（40 题）

日期：2026-11-25。审查者：AI 助手；**专业判断待用户复核**（与 v2 版同一原则：这是定性问题清单，不是双人标注，也不是对最新临床证据的外部核验）。

> **2026-11-25 更新**：本文档基于 v7 输出。随后 v8 加入了硬性规则 8（数值/单位忠实、疑似排版错误须标注不得静默改写）与规则 9（NNT/NNH/RR 须标注对照对象），已闭环本文档标为「高」的 **Q37（单位静默改写）** 与 **Q49（比较对象混淆）**。至此 v2 清单 10 条「高」全部闭环，剩余为中/低项。

## 范围与方法

逐题读 `system_outputs_dev_v7.jsonl` 的 40 条 question / answer / evidence(result + evidence_sentence)，与 gold `questions_v0.csv` 的 reference_answer / must_not_claim / grading_notes 对照，并回查本地摘要。**重点是与 v2 版清单（`answer_quality_review_dev_v2_2026-11-18.md`）逐题比对**：哪些 v2 问题已被中间改动（语料 v3、方向规则 v3、BM25 v5、查询扩展 v6、拒答规则 v7）解决，哪些仍在，哪些是新引入的。

未运行封存 test，未改 gold 或业务代码。

## 结论摘要

v2 版标记的 **10 条「高」优先级问题里，8 条已在 v7 解决**（归功于语料修复 + BM25 + 查询扩展 + 拒答规则），**2 条仍在**（Q37 单位静默改写、Q49 比较对象混淆）。另有一批「中」级字段语义 / 覆盖缺口仍在，以及检索变广后引入的少量「略切题」额外引用。

| 状态 | 数量 | 说明 |
| --- | --- | --- |
| v2 高优先级 → 已解决 | 8 | Q04/Q14 漏检、Q29/Q32 产前混用、Q47 Otherwise、Q53 问句当证据、Q18 对象替换、Q11 不致畸强化 |
| v2 高优先级 → 仍在 | 2 | **Q37 单位静默改写**、**Q49 比较对象混淆** |
| 中优先级仍在 | 若干 | 拒答契约不一致、方向字段语义、覆盖缺口（Q05/Q13/Q53 等） |
| 新引入 | 少量 | 检索变广后 Q14/Q47 等引了"相关但略切题"的文献 |

---

## 优先发现（按优先级）

### 高：仍在

1. **单位静默改写（Q37，v2 已标，仍在）**：`evidence_sentence` 逐字是 `10-20 mg ml(-1)`，但 `result` 与 `answer` 写成 `10-20 mg/L`。模型怀疑源文排版错误后**无说明地改写了单位**。即便临床正确值确为 mg/L，也不能静默纠正——需在 answer 标注"原文作 mg ml(-1)，疑似排版错误，待核"。这是当前最该处理的一条。

2. **比较对象混淆（Q49，v2 已标，仍在）**：疗效部分对比"paracetamol+codeine vs paracetamol alone"（增量 NNT 7.7），紧接着的不良反应 NNH（drowsiness 11、dizziness 27）却是对比 **placebo**，answer 未说明换了对照。读者会把 NNH 误读成"相对单药"的不良反应增量。且 `5.3`、`NNH 11/27`、`无恶心呕吐差异` 这几个数字不在唯一一条 evidence 句里（覆盖缺口）。

### 中：仍在

3. **拒答契约不一致（Q18/Q26/Q56/Q58/Q60）**：`insufficient_evidence` 时，Q26 的 `evidence` 里留了 1 条 protocol（合理：说明"唯一候选记录是无结果的 protocol"），而 Q18/Q56/Q58/Q60 的 `evidence=[]` 但正文仍引 PMID 作背景说明。规则 3 写的"insufficient → evidence=[]"没有统一执行。本质是**背景证据 vs 直接支撑证据**两个角色没在 schema 里正式分开（v2 已标，fix_log 第 8.4 节也记录）。

4. **方向字段语义（Q16/Q52/Q48/Q53）**：仍残留"无证据 → no_difference"与"方向对象混淆"。
   - Q16（15733027）"therapeutic doses are an unlikely cause" 标 `no_difference`；Q52（20624245）"no compelling data suggest... increase" 标 `no_difference`——两者都是"无证据/未证实"，按你 rule 6 应填 `not_reported`，不是实测的 no_difference。
   - Q48/Q53 把"≥50% pain relief / 术后镇痛"标 `decrease`——endpoint 是"缓解"（正性），方向该对应"疼痛下降"还是"缓解上升"语义未对齐，属于方向对象混淆。

5. **覆盖缺口（gold_pmids 命中但未引用）**：
   - **Q53** 缺 19192939 的"IV paracetamol 1 g 术后镇痛 / 阿片节约"内容（reference 明确要求，answer 只讲了口服 NNT）。
   - **Q05** 缺 31713183 的心脏效应内容（reference 含 dysrhythmias/heart failure，answer 只讲肝肾毒性）。
   - **Q13** 缺 3552585 的"长期治疗上端治疗范围罕见肝毒性"反例（answer 偏单向"极不可能"）。
   - **Q01** 时间窗不完整：只给 1503665 的 10h/24h，漏 3552585 的 10h、7753607 的 15h/24–36h。

6. **证据覆盖不足（一条 result 多断言，evidence_sentence 只支撑其一）**：残留于 Q01（37683599 "simpler shorter regimens reduced anaphylactoid"无句子支撑）、Q02（result 加"reduced absorption/very low quality"）、Q03（"superiority to methionine unproven"无句子支撑）、Q49（见上）、Q33（"only few experimental investigations"待核）。机制同 v2：`result` 是模型概括，`evidence_sentence` 只贴了一句原文。

### 低：新引入 / 次要

7. **检索变广引入的"相关但略切题"引用**：Q14 引 10759684（酒精/CYP2E1，略偏离过量机制）、Q47 引 32634765（psoralen 体外 HepG2，单一体外研究被当作"药物相互作用"例证，answer 已 hedge"可能解释"）。不错误，但把综述性问题收窄/扩偏了。

8. **指代缺失 / 年份缺失 / 措辞**：Q06 "This had unpleasant side effects" 缺指代（cysteamine）；Q55 未标"2004 综述"年份（虽然用"expected/future"传达了时间性）；Q54 的 87% 是"整体自我用药（含抗生素）"，answer 过渡句"analgesic self-medication is very common"略把整体率当镇痛药率；Q40 偏单向（未提"口腔术后肿胀/动物模型有部分抗炎作用"这一 nuance）；Q35/Q32 的 NAPQI vs 摘要原文 NAPQ1 拼写未记录。

---

## 逐题清单

优先级：高=可能改变科学解释、数值/单位、比较关系；中=证据覆盖、字段、范围；低=次要措辞。**不是正确/错误标签**。"vs v2" 列标记该题相对 v2 是 solved / still / new。

| 题号 | vs v2 | 优先级 | 发现与建议 |
| --- | --- | --- | --- |
| Q01 | still | 中 | 时间窗不全（缺 3552585 10h、7753607 15h）；37683599 的"shorter regimens reduced anaphylactoid"无逐字句支撑 |
| Q02 | solved | 低 | 2h/4h 已按来源分开；result 仍比 evidence_sentence 多"reduced absorption/very low quality" |
| Q03 | solved | 低 | 已正确 hedge（low-quality、OR 0.29、CI 宽）；"methionine unproven"在 result 无句支撑 |
| Q04 | solved | 低 | 列线图已检索并引用（BM25 修复）；酒精危险因素略并置，但都有据 |
| Q05 | still | 中 | **缺 31713183 心脏效应内容**；已从 answered 改 partially 并 hedge 无完整临床综合征 |
| Q06 | still | 低 | "This had unpleasant side effects"缺指代（cysteamine） |
| Q07 | solved | 低 | 因果弱证据已正确区分；"case-based review"措辞略怪 |
| Q11 | solved | 低 | "不致畸"已改为"not evidenceably teratogenic"；该句引 1503665 但 evidence 无对应句；"must be tailored"略强于"is covered" |
| Q13 | still | 中 | **缺 3552585"上端治疗范围罕见肝毒性"反例**，略单向 |
| Q14 | solved | 低 | 机制链完整复现（查询扩展修复）；NAPQI 命名靠 25429980 但该篇不在 evidence；10759684 略切题 |
| Q15 | solved | 低 | 未命名 NAPQI（符合 must_not）；12006215"reduced glutathione"标 decrease 略牵强 |
| Q16 | still | 中 | 15733027"unlikely cause"标 no_difference（应 not_reported） |
| Q17 | solved | 低 | 明确"无发生率数值"，克制 |
| Q18 | solved | 低 | 本轮拒答规则修复，已正确 insufficient |
| Q22 | solved | 低 | NAPQI 命名引 25429980 但不在 evidence；主体结论正确 |
| Q25 | solved | 低 | 重复证据已合并，5 种 SCAR 全对 |
| Q26 | still | 中 | 拒答正确，但 insufficient 却带 1 条 protocol evidence（契约不一致） |
| Q28 | solved | 低 | <5% 与 20–30% 已分源（9357376 case_report vs 12517240），不再混 |
| Q29 | solved | 低 | 母体安全与胎儿致畸已明确分开 |
| Q31 | solved | 低 | 4 主题正确；14758791 自伤旁支略切题 |
| Q32 | solved | 低 | 无"no RCT exist"；产前/产后研究已分开；机制标 theoretical |
| Q33 | solved | 低 | 混杂因素正确；"few experimental investigations"待核是否在原文 |
| Q34 | solved | 低 | 已正确 hedge"suggested not established"，无剂量反应斜率错误 |
| Q35 | solved | 低 | 语料修复受益题，NAPQI/氧化应激/谷胱甘肽原文已引用 |
| Q37 | **still** | **高** | **mg ml(-1) → mg/L 静默改写，未标注源文异常** |
| Q39 | solved | 低 | 40402381 已检索引用，CB1/CB2/TRPV1 有逐字支撑 |
| Q40 | still | 低 | 略偏单向，未提口腔术后肿胀/动物模型的部分抗炎作用 |
| Q41 | solved | 低 | 母药/代谢物作用主体已分清；无 increase 标签 |
| Q42 | solved | 低 | 各子断言已拆多 evidence；"This hypothesis"仍缺上文指代 |
| Q45 | solved | 低 | 55%/30%/4% 正确；未强调"age- and dose-dependent" |
| Q47 | solved | 低 | "Otherwise"已保留、华法林张力消除；dir=mixed 略牵强；psoralen 略切题 |
| Q48 | still | 中 | NNT 数字全对、7.7 已有独立证据句；pain relief 标 decrease 方向对象混淆 |
| Q49 | **still** | **高** | **不良反应 NNH 对比 placebo 未说明（换对照）；5.3/NNH 不在 evidence 句** |
| Q52 | still | 中 | RB 1.12 正确；"no compelling data"标 no_difference（应 not_reported） |
| Q53 | still | 中 | 问句当证据/空摘要当证据/NNT 未标 placebo 均已修；**缺 19192939 IV 内容** |
| Q54 | still | 低 | 数字全对；87% 整体 vs 镇痛药专属的过渡句略混 |
| Q55 | still | 低 | "possible/expected"已 hedge；缺"2004 综述"年份归属 |
| Q56 | solved | 低 | 拒答合适 |
| Q58 | solved | 低 | 拒答合适，正确区分 IgE 与疫苗免疫原性 |
| Q60 | solved | 低 | 拒答合适，正确区分 paracetamol vs phenacetin 肾病 |

---

## 建议执行顺序（相对 v2 版更新）

1. **先确认 2 条「高」**（Q37 单位、Q49 比较对象）——这 2 条需要你用药理毒理判断拍板：Q37 的 `mg ml(-1)` 是不是源文排版错误、Q49 的 NNH 对照对象如何表述才算不误导。确认后再决定是改 prompt（加"单位/对照对象不得静默改写，异常要标注"规则）还是只改 gold 的 must_not_claim。

2. **修拒答契约**（中）：schema 里正式区分"背景证据 vs 直接支撑证据"两个角色，让 insufficient 时要么 evidence=[]（背景只进 answer 正文），要么允许一条 `background_evidence`。当前 Q26 留 protocol、其余题 evidence=[] 的不一致由此统一。

3. **字段语义收尾**（中）：把 rule 6 再收一档——"no evidence / unlikely / no compelling data"这类**未证实**表述一律 `not_reported`（不是 no_difference）；endpoint 与 direction 必须对齐（pain relief 是正性终点，不能标 decrease 除非 endpoint 写成 pain）。

4. **覆盖缺口**（中）：Q01/Q05/Q13/Q53 缺的 gold_pmid，属于"检索已命中但模型没引用"——可在 prompt 里加"优先覆盖 gold 会考的多篇文献"或做离线扫描定位，但注意这是 dev 上调、有过拟合风险。

5. 其余「低」条目（指代、年份、拼写）等前面修完再统一清理，不必单独出方案。

> 与 v2 版同一原则：以上是 AI 初判。Q37 单位、Q49 对照、方向字段语义这三类涉及药理/临床判断的，最终裁决权在你，我不直接改 gold 或 prompt。
