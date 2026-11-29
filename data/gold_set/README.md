# Gold Set 标注速查表

> 这是 `questions_v0.csv` 的「每个格子填什么」一页速查。
> 完整定义见 [docs/schema_v1_draft.md](../../docs/schema_v1_draft.md) 第三节、
> 判定标准见 [docs/gold_set_annotation_guideline.md](../../docs/gold_set_annotation_guideline.md) 第四节。

---

## 一、先记住三条分隔规则

| 内容 | 分隔符 | 注意 |
|---|---|---|
| PMID 列表（`gold_pmids`、`candidate_pmids`） | 英文分号 `;` | 必须是**裸数字**，不要写 `PMID 123` |
| 证据句（`evidence_sentences`） | 双竖线 `\|\|` | 原文句子常含分号，所以不能用分号分隔 |
| 同一 PMID 的多段**不连续**证据 | ` [...] ` | 每个片段仍必须是摘要逐字原文；整个格子仍只对应一个 PMID |
| 结构化字段多值（`gold_study_type` 等） | 英文分号 `;` | 多值数量要么 1 个，要么与 `gold_pmids` 数量一致 |

**最容易犯的错：用了中文分号 `；`。** 程序只认英文 `;`。

---

## 二、每一列填什么

| 列名 | 谁填 | 填什么 | 示例 |
|---|---|---|---|
| `qid` | AI 预填 | 题号，不要改 | `Q01` |
| `question_en` | AI 预填 | 英文问题，可改 | — |
| `question_zh` | AI 预填 | 中文问题，可改 | — |
| `question_type` | AI 预填 | 见下方枚举 | `overdose_management` |
| `difficulty` | AI 预填 | `easy` / `medium` / `hard` | `easy` |
| `should_abstain` | **你确认** | `0`=语料能答；`1`=语料答不了、正确行为是拒答 | `0` |
| `candidate_pmids` | AI 预填 | 只是线索，不是金标准；可增删 | `1503665;7753607` |
| `reference_answer` | **你写** | 1—3 句完整回答；只写摘要明确说过的内容；**不要用 `\|\|`** | — |
| `gold_pmids` | **你填** | 真正支持答案的 PMID，英文分号分隔，按重要性排序 | `7753607;29473717` |
| `evidence_sentences` | **你填** | 从摘要复制的**逐字原文**，与 `gold_pmids` 一一对应，`\|\|` 分隔；同篇多段用 ` [...] ` 连接 | — |
| `gold_study_type` | **你填** | 见下方枚举，逐篇对应 | `narrative_review;systematic_review` |
| `gold_species_population` | **你填** | 研究对象，如 `human adults`、`pregnant women`、`children`、`HepG2 cells` | `human adults` |
| `gold_result_direction` | **你填** | 见下方枚举，逐篇对应 | `decrease;not_reported` |
| `must_not_claim` | **你填** | 模型**不能说的话**（不是复述原文！） | `Do not present 10-15 h as a single agreed cutoff.` |
| `grading_notes` | 可选 | 判分时容易分歧的特殊说明 | `两篇时间窗不同，保留差异不判错` |
| `annotator` | 你填 | 你的名字/代号；AI 初稿写 `AI-draft` | `Liang` |
| `date` | 你填 | 建议 ISO 格式 | `2026-11-13` |
| `status` | 你填 | `todo` / `draft` / `verified`；**本人核对后**才改 `verified` | `verified` |

> `verified` 是“本人签字”的意思。自检会拒绝 `annotator` 里带 `AI` 的 `verified` 行——AI 可以写初稿，但不能替你签字。

> **摘要只给名称、没给细节时，不要展开。** 例如摘要只说“Rumack–Matthew nomogram 能把患者分到不同风险区”，没给坐标轴或阈值；参考答案就只能写摘要说的作用，不能补教科书解释。补了即使事实正确，也是 unsupported claim（无依据陈述），评测里算“没有按给定证据回答”。细节缺失就写明“摘要未提供”，或把该题标为 `should_abstain=1`。

---

## 三、允许值（必须逐字照抄，大小写和空格都要一致）

**`question_type`**
`efficacy` / `pharmacokinetics` / `safety` / `clinical_use` / `mechanism` / `overdose_management` / `pregnancy_child` / `other`

**`gold_study_type`**
`RCT` / `meta-analysis` / `systematic_review` / `narrative_review` / `cohort` / `case-control` / `cross-sectional` / `animal_in_vivo` / `in_vitro` / `case_report` / `protocol` / `other` / `not_reported`

> 不能写 `review`，也不能写 `Systematic Review`——必须是 `narrative_review` / `systematic_review`。

**`gold_result_direction`**
`increase` / `decrease` / `no_difference` / `mixed` / `not_reported`

> 没有方向性结果（纯综述、protocol、只讲机制）就填 `not_reported`，不要硬猜。

---

## 四、什么是「自检」

自检就是运行这个脚本：

```bash
~/venv/bin/python scripts/check_gold_set.py
```

它**只查格式和一致性**，不判断你的内容对不对。具体查这些事：

1. `qid` 有没有重复；
2. `candidate_pmids` 和 `gold_pmids` 里的 PMID 是否真的在本地语料中；
3. 标了 `should_abstain=1` 却填了 `gold_pmids`（矛盾）；
4. `status=verified` 时，必填列有没有漏；
5. `gold_pmids` 和 `evidence_sentences` 的数量是否一致；
6. 每段证据是否真的是对应 PMID 摘要里的**逐字原文**（` [...] ` 分隔的每个片段都会单独回查）；
7. `gold_study_type` / `gold_result_direction` / `question_type` / `status` 是否用了允许值；
8. `verified` 行的 `annotator` 是否还是 AI（是则拒绝，必须本人签字）。

**`draft` 行也会查格式和逐字原文**，所以 AI 初稿写错分隔符、PMID、枚举值，或者手抄证据抄错一个字，自检同样会报出来。

**它不查**：你的参考答案是否科学正确、证据句是否真的**支持**结论、判定标准是否合理——这些只能由你判断。

> 所以：**自检通过 ≠ 标注正确**。自检是「拼写检查」，不是「事实核查」。

---

## 五、填之前/之后的检查清单

- [ ] PMID 用英文分号、裸数字
- [ ] `evidence_sentences` 用 `||`，且是原文复制（不是改写）
- [ ] 同一 PMID 的多段不连续原文用 ` [...] ` 连接，每段都能在摘要里找到
- [ ] `gold_pmids` 与 `evidence_sentences` 数量一致、顺序对应
- [ ] 三个结构化字段用允许值，多值数量与 PMID 对得上
- [ ] `reference_answer` 是完整句子，不是短语
- [ ] `must_not_claim` 写的是「不能说的话」
- [ ] `status` 改成 `verified`
- [ ] 跑一次自检，看到「校验通过」

---

## 六、AI 初稿怎么复核

`questions_v0.csv` 里大部分仍是 `draft`（AI 初稿），少数已由本人复核为 `verified`。逐条读 CSV 太费劲，可以先看：

[review_sheet.md](review_sheet.md) —— 按主题分组，每条只列「问题 / 草稿答案 / 证据句 / 不能声称 / 备注」。

复核动作只有两个：

1. **认可**：把该行 `status` 改成 `verified`，`annotator` 改成你的名字；
2. **不认可**：在复核表里写清改什么，把意见回写 CSV 后再升 `verified`。

60 条不用一次做完。已复核的前 20 条保留在
[review_sheet_2026-11-16_user_edited.md](review_sheet_2026-11-16_user_edited.md)，
里面有当时的批注，可作为后续判断的参照。剩余条目继续按主题分批看。
