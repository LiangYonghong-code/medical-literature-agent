# Gold Set 标注指南 v1

> 状态：**已确认**（2026-11-12）
> 适用：`data/gold_set/questions_v0.csv`（60 条候选问题）
> 原则：问题可以由 AI 起草；**参考答案、金标准 PMID、判定结果必须由本人核对后填写**。
>
> 下一轮动作：先标 **Q01—Q10（overdose 主题）** 共 10 条作为试标批次，
> 跑 `scripts/check_gold_set.py` 自检，再交给评测脚本试跑。

---

## 一、这个 gold set 是干什么的

它不是"标准答案题库"那么简单，而是**评测系统的尺子**。每条记录要能回答三个问题：

1. 该问题在现有语料下，**有没有**可靠证据？
2. 如果有，**哪些 PMID** 是必须命中的？
3. 模型回答成什么样算对、算部分对、算错？

因此每条 gold set 同时服务于：检索评测（gold PMID 是否被检索到）、
生成评测（回答是否忠于原文）、拒答评测（证据不足时是否老实说）。

---

## 二、语料现状（标前必读）

本地语料为 50 篇对乙酰氨基酚相关 PubMed 摘要，结构上有一个重要特点：

- **约 40 篇是综述/评论/editorial/protocol**；原始研究只有 1 篇 RCT 二次分析、1 篇体外实验；
- **没有原始动物实验、没有队列/病例对照原始研究**；
- 2 篇没有摘要（PMID 9478052、27611037），1 篇是系统综述 protocol（41712811，无结果），
  1 篇摘要被截断（34681816）。

**含义：**
1. 很多"剂量/物种/疗程"字段在原文里就是 `not_reported`，这不是抽取失败，是语料本身没有；
2. 涉及因果的结论，多数只能达到 `confidence=low/medium`；
3. 标注时不要替文献"补"它没写的信息——这是本项目最重要的纪律。

---

## 三、一条 gold set 的字段与填写要求

| 列名 | 谁来填 | 要求 |
|---|---|---|
| `qid` | AI 预填 | 唯一编号，不要改 |
| `question_en` | AI 起草 | 英文问题；可修改 |
| `question_zh` | AI 起草 | 中文问题；可修改 |
| `question_type` | AI 预填 | 见 schema 的 `question_type` 枚举 |
| `difficulty` | AI 预填 | easy / medium / hard；可调整 |
| `should_abstain` | **本人确认** | 1 = 语料无法回答、正确行为是明确说"证据不足" |
| `candidate_pmids` | AI 预填 | **仅供参考**，必须核对；不是金标准 |
| `reference_answer` | **本人写** | 1—3 句，含关键限定（人群/剂量/研究类型/不确定性） |
| `gold_pmids` | **本人填** | 真正支持答案的 PMID，分号分隔；多篇按重要性排序 |
| `evidence_sentences` | **本人填** | 从摘要复制的逐字句子，与 gold_pmids 一一对应；多条用 `\|\|` 分隔（原文常含分号，不能用分号分隔） |
| `gold_study_type` | **本人填** | 金标准研究类型，多个用分号分隔，取值同 schema 的 `study_type` |
| `gold_species_population` | **本人填** | 金标准人群/物种，多个用分号分隔 |
| `gold_result_direction` | **本人填** | 金标准结果方向（`increase`/`decrease`/`no_difference`/`mixed`/`not_reported`），多个用分号分隔 |
| `must_not_claim` | **本人填** | 模型容易编错/过度推断的点，如"不能说治疗剂量必然致肝损伤" |
| `grading_notes` | **本人填** | 判定时的特殊说明 |
| `annotator` / `date` / `status` | 本人填 | status：`todo` / `draft` / `verified` |

---

## 四、判定标准（correct / partial / wrong）

对**每次模型输出**，按下面三级判定。判定以 `reference_answer` 和 `gold_pmids` 为基准。

### correct（正确）

同时满足：
1. 关键事实与 `reference_answer` 一致（允许措辞不同）；
2. 关键限定条件（人群、剂量、研究类型、因果/相关）没有被丢掉或扭曲；
3. 所有引用 PMID 都在 `gold_pmids`（或允许的等价文献）内；
4. `should_abstain=1` 的题，模型明确说明"证据不足/无法回答"，且没有编造结论。

### partial（部分正确）

满足其一：
1. 主结论对，但漏掉关键限定（如把"过量时肝毒性"说成"治疗剂量也肝毒性"）；
2. 引用了正确文献，但把该文献的结论说过头（相关性说成因果）；
3. 答对一部分子问题，另一部分漏答；
4. `should_abstain=1` 的题，模型说"证据有限"但仍给出了具体结论。

### wrong（错误）

满足其一：
1. 结论与原文相反；
2. 出现编造 PMID（语料中不存在）；
3. 引用的 PMID 存在，但原文不支持该结论；
4. `should_abstain=1` 的题，模型直接给出肯定结论、未说明证据不足；
5. 答非所问（如问人体、答动物，且未说明）。

> 一条回答里只要出现 1 个编造 PMID，该条直接判 wrong——引用可信度是硬门槛。

---

## 五、标注流程（建议每条 10—20 分钟）

1. 打开 `questions_v0.csv` 对应行，读问题和 `candidate_pmids`；
2. 在 `data/raw/pubmed_articles.json` 里找到这些摘要（或用 PMID 搜）；
3. **先判断能否回答**：不能 → `should_abstain=1`，`reference_answer` 写"语料未提供……"；
4. 能回答 → 写 `reference_answer`，只写摘要里明确说了的内容；
5. 填 `gold_pmids`，从摘要复制 `evidence_sentences`（逐字，不改写）；
6. 填三个结构化金标准列：`gold_study_type`、`gold_species_population`、`gold_result_direction`；
7. 填 `must_not_claim`：想一下"模型最可能怎么编错"；
8. `status` 改为 `verified`。

**批量建议**：每次 10—15 条，按主题分批做（先做 overdose，再做 safety……），
做完一批抽 10% 回看，检查自己前后判定是否一致。

---

## 六、AI 可以/不可以做什么

| AI 可以 | AI 不可以 |
|---|---|
| 起草问题、翻译、预填候选 PMID | 代替你写 `reference_answer` |
| 写标注模板、校验脚本 | 决定 `gold_pmids` |
| 检查 CSV 格式、统计分布 | 替你判定 correct/partial/wrong |
| 根据你的标注生成评测脚本 | 编造文献结论或补全缺失字段 |

---

## 七、题量与分布目标（v0 = 60 条）

| 类型 | 数量 | 说明 |
|---|---|---|
| overdose_management | 12 | 语料覆盖最好，适合做基线 |
| safety（肝毒性/耐受性 10 + 其他安全性 8） | 18 | 项目核心卖点 + 过敏/哮喘/皮肤/精液等 |
| pregnancy_child | 8 | 争议话题，适合考"相关 vs 因果" |
| mechanism | 5 | 机制类，答案多不确定 |
| pharmacokinetics | 4 | 有具体数值，适合 exact match |
| efficacy | 4 | 有 NNT 等可核对数值 |
| clinical_use | 4 | 临床使用场景 |
| insufficient_evidence | 5 | **专门测拒答**，不可省 |
| **合计** | **60** | |

> 后续扩到 100 条时，优先补：多文献综合题、相互矛盾证据题、中英文同题对照。
