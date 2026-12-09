# 回答与证据格式：schema v2

更新：2026-12-09。适用于当前问答流水线、保存的系统输出及阅读卡中的回答数据。

一次回答包含回答正文和证据数组。每条证据将正文中的具体片段与某篇摘要的连续原文关联起来：

```text
answer 中的片段 ← answer_quotes
                     ↓
                evidence_id
                     ↓
          PMID + evidence_sentence + source_span
```

模型返回回答和摘录，程序补充证据编号、原文位置、来源信息和检查结果。以下分别说明模型输出、程序保存结果和阅读卡。实现见 [schema.py](../src/schema.py)、[pipeline.py](../src/pipeline.py) 和 [answer_validation.py](../src/evaluation/answer_validation.py)。

## 模型输出

模型应返回一个 JSON 对象。`answer`、回答层 `limitations` 和 `disclaimer` 使用英文；`evidence_sentence` 保留摘要原文。当前提示词要求回答约 150 词以内、最多 8 条证据。这些长度和语言要求由提示词约束，解析器没有硬性截断或检测。

### 回答字段

| 字段 | 类型 | 含义与填写要求 | 解析时的缺省值 |
| --- | --- | --- | --- |
| `question` | string | 用户原问题；最终结果使用调用方传入的问题覆盖此值 | `""` |
| `question_type` | string | 题型，取值见下表 | `other` |
| `answer` | string | 回答正文；可核查事实应保留对象、条件、比较组和 PMID 引用 | 必填，长度至少为 1 |
| `answer_status` | string | 已回答、部分回答或证据不足 | 必填，必须可归一化为合法值 |
| `compound` | string | 主要药物或化合物；不明确时留空 | `""`，不默认填入对乙酰氨基酚 |
| `target` | string 或 null | 资料明确涉及的靶点或机制；没有则为 null | null |
| `evidence` | object[] | 与正文对应的证据，结构见下一节 | `[]` |
| `contradictory_evidence` | array | 预留字段，当前提示词要求 `[]`；尚无条目契约和专门校验 | `[]` |
| `confidence` | string | 模型自报置信度，不是程序计算的分数 | `low` |
| `limitations` | string | 回答的资料限制、缺失信息和适用范围 | `""` |
| `disclaimer` | string | 研究辅助用途说明 | 下文所列固定文本 |

`disclaimer` 的提示词和解析默认文本为：

```text
For literature research only; not a substitute for professional medical, pharmaceutical or toxicological judgement.
```

解析器不检查返回文本是否与这句话一致；显式传入 null 会归一化为空字符串。

### 证据字段

同一篇文献可以出现多条证据，同一个回答片段也可以绑定多篇文献或同篇文献的多个摘录。

| 字段 | 类型 | 含义与填写要求 | 解析时的缺省值 |
| --- | --- | --- | --- |
| `pmid` | string | 必须来自当次检索资料 | `""`，随后按来源过滤 |
| `study_type` | string | 该来源的研究类型 | `not_reported` |
| `species_or_population` | string | 原文明确的人群、物种或细胞系 | `not_reported` |
| `intervention` | string 或 null | 干预或暴露 | null |
| `dose` | string 或 null | 剂量数值，保留范围或原始表达 | null |
| `dose_unit` | string 或 null | 与 dose 对应的单位，不自行换算 | null |
| `route` | string 或 null | 给药或暴露途径 | null |
| `duration` | string 或 null | 用药、暴露或观察时长 | null |
| `endpoint` | string | 该条证据讨论的研究终点 | `""` |
| `result_direction` | string | 干预或暴露相对结局的方向性比较 | `not_reported` |
| `answer_quotes` | string[] | 从 answer 逐字复制、能唯一定位的完整断言片段，包含对应 PMID 引用 | `[]`，会触发绑定检查失败 |
| `evidence_role` | string | 支持、反向证据或背景，取值见下表 | `""`，会触发绑定检查失败 |
| `evidence_sentence` | string | 对应摘要中最短且充分的连续原文，可跨连续多句 | `""`，会触发逐字检查失败 |
| `limitations` | string 或 null | 该来源本身的局限；原文未说明时为 null | null |

解析器也接受 `title`（string，缺省 `""`）和 `year`（string 或 null，缺省 null），但当前提示词不要求模型生成。流水线按 PMID 从当次检索记录补入题名和年份，覆盖模型填写的值。

新生成不使用 `result` 概括字段。解析器为兼容旧数据仍接受 `result`（string，缺省 `""`），v2 归一化时会移除它；旧概括不会转换成 `answer_quotes`。

### 枚举与含义

| 字段 | 规范取值 |
| --- | --- |
| `question_type` | `efficacy`、`pharmacokinetics`、`safety`、`clinical_use`、`mechanism`、`overdose_management`、`pregnancy_child`、`other` |
| `answer_status` | `answered`、`partially_answered`、`insufficient_evidence` |
| `study_type` | `RCT`、`meta-analysis`、`systematic_review`、`narrative_review`、`cohort`、`case-control`、`cross-sectional`、`animal_in_vivo`、`in_vitro`、`case_report`、`protocol`、`other`、`not_reported` |
| `result_direction` | `increase`、`decrease`、`no_difference`、`mixed`、`not_reported` |
| `confidence` | `high`、`medium`、`low` |
| `evidence_role` | `supports`、`contradicts`、`background` |

`answered` 表示模型认为资料足以作答；`partially_answered` 表示只回答有依据的部分，并说明缺少什么；`insufficient_evidence` 表示资料不足以回答。三者均为模型判断，与后面的程序检查状态分开记录。

`supports` 表示直接支持回答片段，`contradicts` 表示反向证据，`background` 表示解释问题或资料不足的背景。角色由模型标记，程序只检查取值和绑定关系。反向证据的实际含义以及正文是否准确交代分歧，需要内容评审。

`not_reported` 表示没有相应报告，不能解释为“没有效应”。`no_difference` 用于来源确实报告无差异的比较；机制描述、描述性比例或“缺乏影响的证据”使用 `not_reported`。数值、单位和比较组应按来源保留；疑似原文错误应注明待核，不能静默改写。

`confidence` 没有程序计算公式或按文献篇数执行的阈值，也不参与校验是否通过的判定。

### 解析和归一化

`parse_structured()` 先提取 JSON，再交给 Pydantic 解析；可容忍外层 Markdown 代码围栏。硬性必填项只有 `answer` 和 `answer_status`。其他字段的默认值用于容错，不能据此认为输出已满足证据要求。例如，只返回正文和 `answered` 可以解析成功，但缺引用和证据会在后续检查中失败。

- `question`、`answer`、`compound`、回答层 `limitations`、`disclaimer` 的 null 转成 `""`；空 answer 随后因长度约束失败。解析器不检查纯空白正文是否有实际内容。
- `evidence`、`contradictory_evidence` 和 `answer_quotes` 的 null 转成 `[]`。可空研究字段保留 null。
- `pmid` 的数字转成字符串，null 转成空字符串；`year`、`dose`、`dose_unit`、`route`、`duration` 的数字也可转成字符串。这些字段不接受布尔值、数组或对象。
- 证据中的 `title`、`study_type`、`species_or_population`、`evidence_role`、`endpoint`、`result_direction`、`result`、`evidence_sentence` 的 null 转成空字符串。归一化时，空人群、未知研究类型和未知方向转成 `not_reported`。
- 除 `evidence_role` 外，上表枚举会去除大小写、空格和标点差异，并识别代码中列出的常见别名。例如 `partial` → `partially_answered`、`review` → `narrative_review`、`moderate` → `medium`。未知题型归为 `other`，未知置信度归为 `low`；未知或缺失的回答状态导致解析失败。角色必须使用精确的小写值。
- 未定义的额外字段由 Pydantic 忽略。`evidence_id`、`source_span` 等程序字段不采用模型返回的值。

## 证据绑定和来源处理

`coerce_answer()` 按模型原数组顺序生成 `E1`、`E2`……。之后 `validate_evidence()` 根据实际交给生成模型的摘要进行处理：

1. PMID 不在当次检索资料中，移除整条证据，记录 `pmid_not_retrieved`。保留下来的证据不重新编号，因此第一条也可能是 E2。
2. 摘录可在摘要中找到时，添加 `source_span={"start": 起点, "end": 终点}`；无法匹配时保留摘录，位置设为 null，记录 `not_verbatim`。
3. 匹配允许空格、换行等空白差异，不忽略大小写、标点或内部缺字。多句必须连续；不连续内容应分成多条 evidence，不使用省略号拼接。
4. `source_span` 指向未归一化的当次输入摘要，从 0 开始、右端不包含。单位是 Python Unicode 字符索引，不是 UTF-8 字节或 JavaScript UTF-16 单元。同一摘录出现多次时取首次匹配。

`answer_quotes` 使用正文的精确字符串匹配，不做空白归一化。每个片段必须非空、在正文中仅出现一次、包含本条证据的 PMID，且不能只剩引用编号。重复片段应带上能唯一定位的上下文。程序还逐处检查正文引用：同一 PMID 出现两次，不能只绑定其中一次。

正文引用格式建议使用 `(PMID: 12345678)`；提取器也接受 `PMIDs: 12345678, 23456789`、省略冒号、中文冒号及分号分隔，编号为 1—9 位数字。单独的数字或 PubMed URL 不作为正文引用识别。格式提取不验证编号在 PubMed 是否真实存在。

正常拒答可以没有引用、证据为空；若拒答正文引用背景资料，也需要提供对应的背景证据及绑定。

## 程序保存的回答

`LiteratureQAPipeline.answer()` 返回一个字典，批量生成脚本将它写成 JSONL，每行一道题。成功时包含上述回答字段及下列程序字段；证据另有 `evidence_id`、`title`、`year`、`source_span`。最终 `question` 来自函数参数，`qid` 由调用方提供。

| 字段 | 类型 | 内容 |
| --- | --- | --- |
| `schema_version` | integer | 当前为 2 |
| `qid` | string 或 null | 题号；交互问答可为 null |
| `generation_prompt` | string 或 null | 最后一次生成尝试的提示词；API 配置缺失且未发请求时为 null |
| `retrieval_status` | string | 流水线已返回结果时为 `success`；检索失败处理见后文 |
| `retrieval_query` | string | 实际检索查询；多条时用换行连接 |
| `retrieval_queries` | string[] | 实际检索查询列表 |
| `retrieval_merge` | string | `single_query` 或 `best_rank` |
| `retrieval_config` | object | 检索和分块配置，字段见下文 |
| `retrieved_pmids` | string[] | 当次交给生成模型的 PMID |
| `retrieved_articles` | object[] | 当次检索记录、完整摘要及检索得分 |
| `citation_check` | object | 正文引用是否来自本次资料 |
| `evidence_validation` | object | 证据来源过滤及逐字匹配结果 |
| `citation_consistency` | object 或 null | 正文 PMID 与保留证据的对应检查；技术失败时为 null |
| `claim_bindings` | object 或 null | 回答片段和逐处引用绑定检查；技术失败时为 null |
| `processing_status` | string | `success`、`parse_failed` 或 `api_error` |
| `validation_status` | string | `passed`、`failed`、`warning`、`not_applicable` 或 `not_checked` |
| `error_type` | string 或 null | 最后一次尝试的错误分类；成功时为 null |
| `parse_error` | string 或 null | 最后一次尝试的解析错误详情；成功时为 null |
| `attempts` | object[] | 各次请求的提示词、返回内容和错误信息 |

`retrieval_config` 包含 `chunking_strategy`（`sentence`/`none`）、`chunk_limit`、`chunk_overlap`、`model_limit`、`document_count`、`chunk_count`、`split_document_count`、`dense_aggregation`、`bm25_input`、`generation_context`、`retrieval_mode`（`dense`/`bm25`/`hybrid`）、`alpha`、`k`、`alias_expansion`。当前默认是 sentence 512/64、hybrid、alpha=0.6、k=5、alias_expansion=false。`dense_aggregation` 在使用向量时为 `max_per_document`，`bm25_input` 在启用 BM25 时为 `full_article`，`generation_context` 为 `full_abstract`；不适用的配置可为 null。配置含义见 [架构说明](architecture.md)。

流水线的 `retrieved_articles` 保留原始文章字段，并增加 `distance`、`dense_score`、`bm25_score`、`fused_score`、`retrieval_source`、`chunk_count` 和 `best_chunk`。`best_chunk` 为 null 或含 `chunk_id`、`start_char`、`end_char`、`token_count` 的对象；它描述最高分检索块，不能当作生成模型收到的全部上下文。多查询合并时还可能带有 `query_ranks`、`best_query_index`。

[`answer_question()`](../src/service.py) 另加 `latency_s`（耗时秒数）。它默认将检索记录精简为 `pmid`、`title`、`abstract`、`year`、`journal`、`doi`、三种得分、`retrieval_source`、`query_ranks`、`best_query_index`、`chunk_count`、`best_chunk`，并把得分转成普通浮点数；设 `include_retrieved=False` 会移除 `retrieved_articles`，之后只能从提示词等剩余材料回查输入。

界面另附 [`library`](../src/library.py) 来源快照：`id`、`name`、`source`、`version`、`document_count`、`abstract_count`、`pmids`、`doi_matches`。`version` 是文献内容的 SHA-256，不是 schema 版本。直接调用流水线或服务层不会自动附上此字段。

### 检查报告

| 报告 | 字段与含义 |
| --- | --- |
| `citation_check` | `n_cited` 是正文中去重后的 PMID 数；`valid`、`in_corpus_not_retrieved`、`fabricated` 分别记录本次检索内、库内未检索到、库外的编号。`citation_accuracy=valid数量/n_cited`，`fabrication_rate=fabricated数量/n_cited`；无引用时两者为 null。`fabricated` 只表示不在所选库，不能据此判断编号不存在。 |
| `evidence_validation` | `n_raw`、`n_kept`、`n_verbatim_ok` 分别是原始、过滤后和逐字通过的条数；`flags` 含 `pmid`、`issue`、原始 `source_index`，摘录失败还含过滤后 `evidence_index`；`rows` 为每条保留证据记录 `evidence_index`、`pmid`、`verbatim_ok`。索引从 0 开始。 |
| `citation_consistency` | 含 `status`、`body_pmids`、`evidence_pmids`、`body_without_evidence`、`evidence_not_cited`、`missing_body_citations`、`missing_evidence`。已回答或部分回答却无正文引用、无证据，或正文引用没有对应证据，均为 failed；仅有未被正文引用的证据为 warning；两者都空为 not_applicable；其余为 passed。 |
| `claim_bindings` | 含 `status`（passed/failed/not_applicable）、`rows`、`flags`、`unbound_citations`、`semantic_support`。每个 row 有 `evidence_index`、`evidence_id`、`pmid`、`bindings`、`issues`；每项 binding 记录 `text` 及正文的 `start`/`end`。flags 记录证据索引、PMID 和 issue；未绑定引用记录 PMID 数字在正文中的 `start`/`end`。`semantic_support` 固定为 `not_checked`。 |

绑定检查的 issue 包括 `invalid_evidence_role`、`missing_answer_quotes`、`empty_answer_quote`、`answer_quote_not_found`、`ambiguous_answer_quote`、`answer_quote_pmid_mismatch`、`answer_quote_without_claim`。任一问题或任一未绑定引用均使绑定检查失败。正文和摘要位置均采用从 0 开始、右端不包含的字符索引。

`validation_status` 按以下顺序汇总：

1. 解析或调用失败，或任一来源、逐字、对应、绑定检查明确失败：`failed`。
2. 缺少 `citation_check`、`evidence_validation` 或 `citation_consistency` 报告：`not_checked`。
3. 对应报告为 warning：`warning`。
4. 没有原始证据、没有正文引用，且此前未触发失败：`not_applicable`。
5. 有待核查内容但缺少通过的绑定报告：`not_checked`；检查齐全且通过才是 `passed`。

`processing_status=success` 只表示结构化生成成功。文字能定位、引用属于输入库，也不能证明语义支持、所有事实均有引用或关键限定完整。内容评审按 [当前 rubric](llm_judge_rubric_v2_2026-12-08.md) 单独进行。

### 调用和解析失败

每题最多两次生成请求。限流、超时或临时不可用可重试一次；JSON 无效、字段解析失败或输出截断也可重试一次。证据检查失败发生在解析之后，不会为此自动重写答案或再次调用模型。

收到模型文本时，`attempts` 条目含 `prompt`、`raw_output`、`finish_reason`、`usage`、`error_type`、`parse_error`。请求本身失败时条目只有 `prompt` 和 `error_type`，不能假定一定有原始文本或 token 用量。未取得 API 配置时 `attempts=[]`。

| 情况 | `processing_status` | `error_type` | 结果处理 |
| --- | --- | --- | --- |
| 最终解析成功 | `success` | null | 保留正文，继续证据检查；前次失败仍在 attempts 中 |
| 最终返回非 JSON、字段不合法或输出截断 | `parse_failed` | `invalid_json` / `schema_validation_error` / `truncated_output` | answer 为固定重试提示，`answer_status=null`，evidence 为空，原输出留在 attempts |
| API 配置、鉴权、限流、超时或其他调用错误 | `api_error` | `api_configuration` / `api_auth` / `api_rate_limit` / `api_timeout` / `api_unavailable` / `api_error` | answer 为空，`answer_status=null`，evidence 为空 |

这两类失败仍保留成功取得的检索记录，`validation_status=failed`，`citation_consistency` 和 `claim_bindings` 为 null；`question_type`、`compound`、`target`、`confidence`、`limitations`、`disclaimer` 为 null。技术失败不作为正常拒答计分。

检索失败时，流水线抛出 `RetrievalError`，不返回上述完整对象。界面显示请求错误，不将其记成一次正常回答；[批量生成脚本](../scripts/generate_eval_outputs.py) 则写一条失败记录，`processing_status` 为 `retrieval_error` 或 `internal_error`，附 `processing_error` 和异常类名 `error_type`。该记录的 `retrieval_status` 分别为 `failed` 或 `unknown`，没有完整的 schema、提示词和检索快照字段。读取 JSONL 时应先检查处理状态，不能假定每一行都符合成功对象的字段集合。

## 格式示例

以下是合成数据，只用于说明格式。假设本次资料的 PMID 为 `11111111`，题名为 `Synthetic example`，年份未知，摘要全文为 `Outcome X decreased in group A.`。

模型应返回：

```json
{
  "question": "What happened to outcome X in group A?",
  "question_type": "other",
  "answer": "Outcome X decreased in group A (PMID: 11111111).",
  "answer_status": "answered",
  "compound": "",
  "target": null,
  "evidence": [
    {
      "pmid": "11111111",
      "study_type": "not_reported",
      "species_or_population": "not_reported",
      "intervention": null,
      "dose": null,
      "dose_unit": null,
      "route": null,
      "duration": null,
      "endpoint": "outcome X",
      "result_direction": "decrease",
      "answer_quotes": ["Outcome X decreased in group A (PMID: 11111111)."],
      "evidence_role": "supports",
      "evidence_sentence": "Outcome X decreased in group A.",
      "limitations": null
    }
  ],
  "contradictory_evidence": [],
  "confidence": "low",
  "limitations": "The source does not describe the study design or comparison group.",
  "disclaimer": "For literature research only; not a substitute for professional medical, pharmaceutical or toxicological judgement."
}
```

程序会在该条证据中补入 `evidence_id="E1"`、`title="Synthetic example"`、`year=null` 和 `source_span={"start":0,"end":31}`，在回答层补入 `schema_version=2`、各项报告和运行信息。此例能通过文字绑定检查，`semantic_support` 仍为 `not_checked`。

## 旧数据与阅读卡

`coerce_answer(..., legacy=True)` 可生成 v1 兼容结构，保留旧 `result`；默认路径产生 v2。旧文件不会自动迁移，界面将旧 result 标为历史模型概括。缺少绑定报告的旧回答不能显示为新版全部检查通过。

[`make_reading_card()`](../src/ui/reading_card.py) 生成的阅读卡当前为 `version=5`，与回答的 `schema_version=2` 分别记录。阅读卡保存：

- 标识和编辑内容：`id`、UTC 时间 `saved_at`、`title`、`notes`。
- 原回答：`question`、`answer`、`answer_status`、重新汇总的 `validation_status`、`limitations`、`disclaimer`。
- 来源和检查：`retrieval_config`、`library`、`source_warnings`、`checks`、`answer_pmids`、`sources`。checks 包含四份检查报告和 `parse_error`；sources 保存 PMID、题名、年份、期刊和 DOI。
- 所选 `evidence`：每项保存原数组 `index`、逐字状态 `check`、绑定状态 `binding_check` 和完整的 `entry`。逐字状态为 `verbatim_ok` / `verbatim_bad` / `verbatim_unknown`；绑定状态为 `binding_ok` / `binding_bad` / `binding_unknown`。

`source_warnings` 按 PMID 记录摘要中明确的 `ABSTRACT TRUNCATED` 标记；没有标记不证明摘要完整。选择部分证据不会删减阅读卡中的完整回答和整份检查报告。Markdown 与 Word 导出保留所选摘录、回答片段、角色、位置、来源和失败信息；卡片不保存全部生成尝试和完整输入摘要，不能替代系统输出快照。
