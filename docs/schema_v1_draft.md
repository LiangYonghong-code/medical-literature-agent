# 项目一 · 数据 Schema v1

> 状态：**已确认**（2026-11-12 起草并拍板）
> 依据：主文档 6.5 初稿 + 项目定位调整（毒性专项 → 医药综合）
> 原则：schema 的最终裁决权在本人；本文档只给建议与理由。
>
> **2026-11-12 决策**：① 采用两层结构（回答层 + evidence[]）；
> ② `evidence_sentence` 必须是摘要逐字原文；③ gold set 用 CSV/Excel 标注；
> ④ 下一轮先试标 10 条，同时搭评测骨架。

---

## 一、为什么要改主文档 6.5 的初稿

主文档 6.5 的字段是为「毒性证据抽取」设计的，有三个问题：

1. **`model` / `endpoint` 是毒理专用词**。医药综合定位下，问题还包括药效、药代、临床使用，
   `endpoint` 应泛化为「研究终点」（可以是 ALT 升高，也可以是 Cmax、疼痛评分）。
2. **一条文献一行，装不下多文献问答**。RAG 回答通常是「综合 3—5 篇文献」，
   需要「回答层 + 证据层」两层结构。
3. **没有"证据不足"的表达**。当语料答不了时，系统必须能明确输出"证据不足"，
   而不是硬编一个答案——这是本项目的核心卖点之一，schema 必须支持。

---

## 二、两层结构

```
回答层（一次问答一条）
├─ question / question_type / answer / answer_status / confidence / limitations
└─ evidence[]（证据层，一条文献一条）
   ├─ pmid / title / year
   ├─ study_type / species_or_population
   ├─ intervention / dose / dose_unit / route / duration
   ├─ endpoint / result_direction / result
   ├─ evidence_sentence   ← 必须是摘要原文的逐字片段
   └─ limitations
```

**为什么证据层要逐字句（evidence_sentence）**：这样"引用是否支持结论"可以先用程序检查
（这句话是否真的出现在摘要里），不必一上来就依赖 LLM judge。这是引用追溯的第一道闸门。

---

## 三、字段定义

### 3.1 回答层

| 字段 | 类型 | 必填 | 取值 / 说明 |
|---|---|---|---|
| `question` | string | 是 | 用户原始问题 |
| `question_type` | enum | 是 | `efficacy` / `pharmacokinetics` / `safety` / `clinical_use` / `mechanism` / `overdose_management` / `pregnancy_child` / `other` |
| `answer` | string | 是 | 可读回答，每个结论句必须带 `(PMID: xxxxx)` |
| `answer_status` | enum | 是 | `answered`（语料能回答）/ `insufficient_evidence`（语料不足，已明确说明）/ `partially_answered` |
| `compound` | string | 是 | 化合物（本项目起始语料固定为 paracetamol） |
| `target` | string | 否 | 靶点/机制（如 COX、TRPV1、CYP2E1），没有则 `not_reported` |
| `evidence` | array | 是 | 证据对象列表，见 3.2。**双重角色（见第七节）**：`answered` 时为直接支撑结论的证据；`insufficient_evidence` 时可承载"为什么不足"的背景说明 PMID（背景角色，非直接支撑） |
| `contradictory_evidence` | array | 否 | 相互矛盾的证据对（后期做"多文献矛盾识别"再填，MVP 可空） |
| `confidence` | enum | 是 | `high` / `medium` / `low`，规则见第四节 |
| `limitations` | string | 是 | 本回答的局限（证据类型、人群外推、语料范围） |
| `disclaimer` | string | 是 | 固定免责声明 |

### 3.2 证据层（`evidence[]` 每项）

| 字段 | 类型 | 必填 | 取值 / 说明 |
|---|---|---|---|
| `pmid` | string | 是 | 必须来自检索结果，不得编造 |
| `title` | string | 是 | 文献标题 |
| `year` | string | 否 | 发表年 |
| `study_type` | enum | 是 | `RCT` / `meta-analysis` / `systematic_review` / `narrative_review` / `cohort` / `case-control` / `cross-sectional` / `animal_in_vivo` / `in_vitro` / `case_report` / `protocol` / `other` / `not_reported` |
| `species_or_population` | string | 是 | 如 `human adults`、`pregnant women`、`neonates`、`mice`、`HepG2 cells`、`not_reported` |
| `intervention` | string | 否 | 干预/暴露（如 `oral paracetamol 1000 mg`） |
| `dose` | string | 否 | 剂量数值，没有则 `not_reported`（**不要猜**） |
| `dose_unit` | string | 否 | 剂量单位，与 dose 配套 |
| `route` | string | 否 | 给药途径 |
| `duration` | string | 否 | 暴露/用药时长 |
| `endpoint` | string | 是 | 研究终点（泛化后的"毒性终点"）：ALT、Cmax、疼痛评分、ADHD 诊断… |
| `result_direction` | enum | 是 | `increase` / `decrease` / `no_difference` / `mixed` / `not_reported` |
| `result` | string | 是 | 一句话结果（含关键数值） |
| `evidence_sentence` | string | 是 | **摘要原文的逐字片段**，支撑 result；不得改写 |
| `limitations` | string | 否 | 该文献自身的局限（如观察性研究、样本小） |

---

## 四、判定规则（草案，待确认）

### 4.1 `answer_status`

- `answered`：检索到的文献能直接支持回答，且关键限定条件（人群/剂量/研究类型）都交代了；
- `partially_answered`：能回答一部分，但某个关键维度语料里没有（如只有动物数据、没有人体数据）；
- `insufficient_evidence`：语料中没有能回答该问题的证据，**必须明说**，不得用常识补全。

### 4.2 `confidence`

| 等级 | 条件（满足其一） |
|---|---|
| high | ≥2 篇独立文献一致，且至少 1 篇为系统综述/meta 分析/RCT |
| medium | 单一综述或单一研究支持，无相互矛盾证据 |
| low | 只有间接证据、综述转述、或文献间存在矛盾；或问题只能部分回答 |

> 注意：本项目语料 **约 40/50 是综述**，原始研究极少。因此 `high` 会很少，
> 这本身是要在 README 和失败分析里写清楚的局限，不要为了好看抬高 confidence。

### 4.3 引用规则

1. `evidence[].pmid` 必须出现在本次检索结果中；
2. `answer` 中每个结论句必须带 `(PMID: xxxxx)`；
3. `evidence_sentence` 必须是摘要的逐字子串（程序可校验）。

---

## 五、JSON 骨架（示例值均为占位，不含任何真实结论）

```json
{
  "question": "<用户问题>",
  "question_type": "safety",
  "answer": "<带 (PMID: xxxxx) 引用的回答>",
  "answer_status": "answered",
  "compound": "paracetamol",
  "target": "not_reported",
  "evidence": [
    {
      "pmid": "<来自检索结果>",
      "title": "<标题>",
      "year": "<年份>",
      "study_type": "narrative_review",
      "species_or_population": "human adults",
      "intervention": "paracetamol",
      "dose": "not_reported",
      "dose_unit": "not_reported",
      "route": "not_reported",
      "duration": "not_reported",
      "endpoint": "<研究终点>",
      "result_direction": "mixed",
      "result": "<一句话结果>",
      "evidence_sentence": "<摘要原文逐字片段>",
      "limitations": "<该文献局限>"
    }
  ],
  "contradictory_evidence": [],
  "confidence": "medium",
  "limitations": "<本回答局限>",
  "disclaimer": "本结果仅用于科研调研辅助，不能替代专业医学、药学和毒理学判断。"
}
```

---

## 六、这套 schema 怎么对应评测指标

| 指标 | 用 schema 里哪些字段算 | 是否需 LLM |
|---|---|---|
| 字段抽取 exact match / F1 | `study_type`、`species_or_population`、`result_direction` 与 gold set 对比 | 否 |
| citation accuracy | `answer` 里的 PMID vs 检索结果 | 否 |
| 引用支持度（faithfulness 的第一道） | `evidence_sentence` 是否为摘要子串 | 否 |
| context recall | gold set 的 `gold_pmids` 是否被检索到 | 否 |
| 拒答正确率 | `answer_status` 与 gold set 的 `should_abstain` 对比 | 否 |
| faithfulness（完整版） | answer 的每个结论 vs evidence_sentence | 是（LLM judge，后期） |

---

## 七、刻意推迟的内容

- `evidence_level`（证据等级评分）：MVP 不做，避免引入主观评分标准；
- `contradictory_evidence`：字段先留着，第 5 周后再实现；
- 全文/表格字段：语料只有摘要，引入全文时再扩展。
- `background_evidence` 字段拆分（2026-11-26 决策）：`evidence[]` 当前在 `insufficient_evidence` 时临时承载"背景说明"角色（说明资料实际讨论的对象/结局、为什么不足），与 `answered` 时的"直接支撑证据"共用同一字段。这是收尾阶段的折中，正式的双字段拆分（`evidence[]` + `background_evidence[]`）留到项目二，届时与 LLM-as-a-Judge、schema 重构一起做。

---

## 八、已确认的决策（2026-11-12）

1. **两层结构**（回答层 + `evidence[]`）：已确认。
2. `species_or_population`、`endpoint`、`result_direction` 三个泛化字段名：已确认。
3. `evidence_sentence` 要求「逐字原文」：已确认（可程序校验引用支持度）。
4. gold set 标注格式：CSV/Excel（`data/gold_set/questions_v0.csv`）。
5. 下一轮：先试标 10 条，同时由 AI 搭评测骨架。

## 九、后续待办（确认后）

- 用 pydantic v2 把本 schema 落成代码（`src/schema.py`），输出时校验；
- 评测 v1 先算：检索命中率、citation accuracy、拒答正确率；
- 字段级 exact match / F1 等结构化抽取实现后再接上（gold set 已预留三列）。
