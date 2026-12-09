# 金标准评测集

本目录保存 60 道英文问题及其金标准，使用的固定语料是 [`pubmed_articles.json`](../raw/pubmed_articles.json)。问题和答案放在同一张表中，每行对应一道题，以 `qid` 关联开发集和测试集划分。

## 文件

| 文件 | 用途 |
| --- | --- |
| [`questions_v1.csv`](questions_v1.csv) | 当前题表，包含问题、参考答案、支持文献、原文证据和评分说明 |
| [`split_v1.csv`](split_v1.csv) | 固定划分：40 道开发题（`dev`）、20 道测试题（`test`） |
| `archive/` | 旧题表、标注备份、复核表及审计记录；仅在本地保留，已加入 `.gitignore` |

当前 60 行的 `status` 均为 `verified`，其中 8 道为应拒答题，分布为 dev 5 道、test 3 道。`verified` 沿用原标注状态，本轮修改尚未逐项人工复核。

## 题表字段

| 字段 | 含义与填写方式 |
| --- | --- |
| `qid` | 唯一题号，如 `Q01`。与划分表对应，不随措辞修订改变 |
| `question_en` | 传给问答系统的英文问题 |
| `question_type` | 题型：`efficacy`、`pharmacokinetics`、`safety`、`clinical_use`、`mechanism`、`overdose_management`、`pregnancy_child` 或 `other` |
| `difficulty` | 难度：`easy`、`medium` 或 `hard` |
| `should_abstain` | `1` 表示现有语料不足以回答，应说明证据不足；`0` 表示可以作答，但部分题只能回答其中一部分 |
| `candidate_pmids` | 标注时的候选文献，供查阅；不作为检索命中的判定依据 |
| `reference_answer` | 参考答案。保留人群、剂量、研究条件和不确定性；拒答题写清缺少什么证据 |
| `gold_pmids` | 支持答案的金标准 PMID，多个用英文分号 `;` 分隔；拒答题留空 |
| `evidence_sentences` | 摘要原文摘录，按 `gold_pmids` 的顺序排列，多篇文献用 `\|\|` 分隔；同一篇中的不连续片段用 ` [...] ` 连接 |
| `gold_study_type` | 研究类型，取值见 [`schema_v2.md`](../../docs/schema_v2.md) 的 `study_type` 枚举 |
| `gold_species_population` | 原文明确报告的物种或人群；未报告时用 `not_reported` |
| `gold_result_direction` | 结果方向：`increase`、`decrease`、`no_difference`、`mixed` 或 `not_reported`。具体针对哪个结局，见该题评分说明 |
| `must_not_claim` | 不应出现的错误结论、无依据推断或错误来源归因 |
| `grading_notes` | 评分时需要保留的限定、可接受表述和部分可答范围 |
| `annotator` | 原标注者或复核者，不因程序整理自动改名 |
| `date` | 原标注日期；本轮修订日期记录在下方版本说明中 |
| `status` | `todo`：待标注；`draft`：草稿；`verified`：已有复核标记。评测脚本只读取 `verified` 行 |

三个结构化金标准字段（`gold_study_type`、`gold_species_population`、`gold_result_direction`）的多值均用英文分号分隔。单个值适用于全部金标准文献；有多个值时，数量和顺序须与 PMID 对应。

`not_reported` 表示原文未报告，不等于没有效应。`no_difference` 表示来源报告了无差异结果，不能用来代替缺少数据。CSV 使用 UTF-8 编码，包含逗号或换行的字段须按 CSV 规则用双引号包裹。

## 划分与使用

`split_v1.csv` 包含 `qid`、`question_type`、`difficulty`、`should_abstain`、`split`。读取子集时使用 `qid` 和 `split`，其余三列记录划分时的分层信息，应与题表一致。

日常调试使用 dev；test 留到配置冻结后的验收。题目文字修订不重新抽样，本次保留原划分文件。需要更改划分时另建版本，不覆盖 `split_v1.csv`。

在项目根目录运行：

```bash
python scripts/check_gold_set.py
python scripts/generate_eval_outputs.py --split dev --out outputs/local/system_outputs_dev_questions_v1.jsonl
python scripts/run_eval.py --split dev \
  --outputs outputs/local/system_outputs_dev_questions_v1.jsonl \
  --report outputs/local/report_dev_questions_v1.json
```

以上脚本默认读取 `questions_v1.csv`。生成脚本将问题和题号交给系统，参考答案和金标准字段用于评测，不作为回答提示。`run_eval.py` 计算检索、引用、拒答和结构化字段等指标，不会自动判定参考答案与模型回答的语义是否一致；内容核对仍需结合参考答案、原文和评分说明。

格式自检会检查题号、PMID、字段枚举、证据是否出自摘要及多值对应关系。它不能判断摘录是否完整、所有答案是否得到充分支持，不能替代内容复核。金标准制作见 [标注指南](../../docs/gold_set_annotation_guideline.md)，回答内容评审见 [rubric 2.1](../../docs/llm_judge_rubric_v2_2026-12-08.md)。

## v1 修订记录（2026-12-08）

本次修改 13 道题的 16 个字段。题号、题型、难度、拒答标记、金标准 PMID、结构化标签及原标注信息保持原值。

| 题号 | 修订 |
| --- | --- |
| Q11、Q35 | 去掉问句对治疗差异或已成立效应的预设 |
| Q20、Q28、Q33、Q38、Q44 | 修正草药表述、补足药物或暴露对象、调整生硬用语和主谓一致 |
| Q02 | 删除参考答案中原文没有的排他限定 `only` |
| Q16 | 补入原摘要已有的乙醇消除和相对暴露时间条件 |
| Q20、Q46、Q49 | 补全被截断的原文证据：细胞死亡比例、试验剂量、NNT 数值和区间 |
| Q15 | 将禁止命名 NAPQI 改为要求正确归因；若命名，需引用明确写出该名称的摘要 |
| Q49 | 说明证据中的 `3. 6` 是摘要原有写法，参考答案按 `3.6` 表述 |
| Q54 | 明确标为部分可答；总体自我药疗比例不能当作镇痛药单独使用比例 |

Q11、Q19、Q36、Q37、Q53、Q54 等题允许回答已有证据支持的部分，并说明缺少的信息。不要为补齐答案而推导原摘要未给出的剂量、发生率或治疗方案。

题目措辞变化可能影响检索结果。历史输出和成绩对应当时的 `questions_v0.csv`，不能直接视为 v1 的评测结果；新评测应另存输出和报告，注明题表版本。

## 归档

`archive/` 收纳了原 `questions_v0.csv`、两份 `questions_v0.before_*.csv` 备份，以及 2026-11-16 的重标审计、报告、校验结果、人工编辑复核表和 2026-11-18 的随机十题引用复核记录、抽样清单。

移动前已检查引用。正式运行脚本不依赖这些复核文件；当前题表读取入口已改为 v1。历史报告、旧设计草案和审计记录保留当时的版本名称与来源路径，可在本地 `archive/` 中按文件名查找。曾被 Git 跟踪的旧文件也可从提交历史查找。

`archive/` 和项目根目录下的 `scripts/archive/` 都只在本地保存，不提交 Git，也不随克隆下载，需要留存时另行备份。旧重标脚本放在 `scripts/archive/`，只适用于 v0。

当前题表用 `scripts/check_gold_set.py` 检查。`scripts/maintenance/make_split.py` 用于生成固定划分，已有 `split_v1.csv` 时无需重跑。各脚本用法见 [脚本说明](../../scripts/README.md)。
