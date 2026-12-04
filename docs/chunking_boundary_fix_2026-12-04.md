# 缩写与换行边界修复

日期：2026-12-04。当轮状态：**实验分块器已修正；已知单句反例及新增组合通过，当时默认问答流程未切换。**

后续完成尺寸对照并按用户选择启用句子 512 默认设置，见[默认切换记录](fix_log_2026-11-18.md#sentence-default-20261204)。本文的 384 参数与结果保留为历史记录。

后续[跨句定位检查](cross_sentence_diagnosis_2026-12-04.md)已完成：最高分块确实可能缺条件，但当前整篇摘要提示词仍保留条件，本轮未观察到文献漏检；不因此直接扩大重叠。

## 1. 修改内容

新增 [text_boundaries.py](../src/retrieval/text_boundaries.py)，由 [chunking_experiment.py](../src/retrieval/chunking_experiment.py) 调用。保留原来的模型、512-token 触发上限、384-token 新块预算和 64-token 重叠；不加旧前缀向量，不按题号或 PMID 特判，也未增加依赖。

| 场景 | 原规则 | 新规则 |
| --- | --- | --- |
| `Dr. Smith`、`Prof. Jones` | 句号后空格与大写字母可能被当成句末 | 常见称谓与后续姓名保留在同一单位中 |
| `A. Smith`、`J. R. Jones` | 可能从首字母后拆开 | 识别大写姓名首字母连续形式；不把单词 `I` 一律当首字母 |
| `e.g.`、`i.e.`、`vs.`、`cf.` | 可能误断 | 作为继续当前句子的信号 |
| `Fig. S2`、`Eq. 4`、`No. 5` | 可能误断 | 结合后面的编号判断；`No. There ...` 仍允许分句 |
| `et al.`、`i.v.`、`U.S.` | 可能误断 | 结合后续词判断；`The`、`However` 等明确句首词允许结束前一句 |
| 单个 LF/CRLF 换行 | 无条件作为边界 | 单独换行按软换行处理；若前面有真正句末标点，仍正常分句 |
| 空行 | 作为边界 | 保留为段落信号，包括 CRLF 和空行中的空格/制表符 |
| `METHODS:`、`RESULTS:` 等行首标题 | 只因为换行被分开 | 显式识别常见摘要结构标题，在标题前分隔，标题随正文保留 |
| 引号、括号后结束句子 | 可能漏识别 | 支持闭合引号/括号后的空白边界，以及小写开头的后续句 |

**不改写原文。** 软换行仍保留在原文和块文本中，只是不再被直接当成切点；没有删除换行、拼改连字符或重写证据句。所有边界继续使用原摘要字符偏移，PMID 与来源位置保持可追溯。

这是明确规则的英文边界处理，不是完整医学句法解析器。未知缩写、句末与句中都能使用的缩写仍可能存在歧义；原始抽取已丢失版面时，无法仅凭一个换行可靠恢复真实段落。单行无标点且无已识别标题的段落也可能被当作软换行。不能声称所有 PDF 或论文都已正确分句。

## 2. 验证结果

### 单元回归

新增 27 项边界测试，覆盖缩写、首字母、编号、真句末、闭合引号/括号、大小写、LF/CRLF、空行、结构标题和原文偏移。最终代码完整回归：**160 passed in 6.59s**。未调用外部 API。

### 真实 tokenizer/模型输入验证

重放原先保存的 **458 个用例**，不重新编写失败文本；另预先固定 **105 个新长句组合**：5 种缩写/姓名/引用形式 × 7 个新位置 × 平铺、53 字符软换行、CRLF 软换行。新长事实单元都长于 64-token 重叠且能放进 384-token 块。

| 检查项 | 修复前 | 最终实现 |
| --- | ---: | ---: |
| 长句 `Dr. Smith` 22 个位置完整性 | 17/22 | 22/22 |
| 长句仅自动换行 22 个位置完整性 | 17/22 | 22/22 |
| 新长句组合完整性 | 未测 | 105/105 |
| 原语料 4 种格式的 dev 片段完整性 | 每种 137/137 | 每种 137/137 |
| 长跨句条件组合完整性 | 17/22 | 17/22，仍有 5 个拆散 |

563 个工程用例均按预期处理：561 个成功输入满足逐字覆盖、PMID、长度和确定性要求，2 个不支持的标题预算配置明确拒绝。`integrity_gate_pass` 与 `authored_single_sentence_gate_pass` 均为 `true`；报告仍保留跨句组合失败，不能把两个 gate 通过写成所有语义上下文均完整。

这些新组合仍是人工编写的工程夹具，不是独立医学检索测试集。旧失败例已经用于修正规则，其通过属于回归结果；新增组合扩大覆盖，也不能证明现实文献上的泛化准确率。

### dev 检索复核

使用 40 条英文 dev 原题，其中 35 道可回答题计分。最终 top-5 与本轮边界修复前的句子分块方案逐题一致：dense/hybrid 两路共 **80/80** 条 top-5 排名不变。全 50 篇排序有 3 条记录的较后位置变化，不能写成所有排名完全不变。

| 句子分块方案 | hit/35 | recall@5 | MRR@5 |
| --- | ---: | ---: | ---: |
| 既有英文原题 | 34 | 0.9314 | 0.8143 |

60 个块中有 1 个文本范围变化：10796810 的末块从字符 2413 开始改为 2400，标题在内的 token 数为 203→214。其余 59 个块文本相同。相比未分块 baseline，句子方案原先的 Q13 收益仍在，**英文 Q53 的退步仍未解决**，因此没有切换默认流程，也没有声称本轮提高检索准确率或减少幻觉。

## 3. 扫描开销与等价性

首版修复在每个句号处反复扫描整段前文。最终改为主要检查句号紧邻的词，仅 `al.` 等需要时再核对前文，避免长文重复扫描。

两版重放完全相同的 563 个用例，除耗时外的记录（块文本、边界、探针、错误及检查项）全部相同。最终实现的 60 个原语料块也与已完成 dev 运行的输入逐一相同，因而无需为纯扫描优化再次重跑模型检索。

单次用例验证耗时合计从约 228.27 秒变为 20.49 秒；此数包含重复分块和 tokenizer 校验，不含全部启动/文件处理，也不是严格性能基准，**不能当作每次提问的耗时或端到端加速倍数**。

## 4. 尚未解决与后续范围

- 人群限定在上一句、结果在下一句的 5 个长上下文例仍会被拆散；正确分句不能自动解决跨句依赖。本轮没有通过增加重叠掩盖该问题。
- 对未出现过的缩写、复杂版面和不同文献类型仍需验证，不宣称规则通用无误。
- 默认 pipeline 未接入实验分块器；下一阶段应明确跨句上下文回带策略，再安排独立真实文献及本人复核的问题/相关性标注。封存 test 继续保留到配置冻结后。

## 5. 文件与复现

- [边界实现](../src/retrieval/text_boundaries.py)、[27 项测试](../tests/test_text_boundaries.py)、[回放脚本](../scripts/replay_chunking_boundary_fix.py)。
- [最终计划](../data/eval/chunking_boundary_fix_20261204_v2/plan.json)、[完整夹具](../data/eval/chunking_boundary_fix_20261204_v2/fixtures.json)、[最终报告](../data/eval/chunking_boundary_fix_20261204_v2/report.json)、[独立审计](../data/eval/chunking_boundary_fix_20261204_v2/audit.json)。
- [扫描优化等价性审计](../scripts/audit_boundary_fix_equivalence.py)、[等价性结果](../data/eval/chunking_boundary_fix_20261204_v2/equivalence.json)：563 个记录、60 个 dev 输入块及 80 条 top-5 对照。
- [dev 完整报告](../data/eval/chunking_dev_boundary_fix_20261204_v1/report.json)、[dev 审计](../data/eval/chunking_dev_boundary_fix_20261204_v1/audit.json)：重算 40 条条件记录、12 组指标、137 个证据片段及源哈希。该运行使用扫描优化前的等价边界实现，版本差异由上述审计明确核对。
- [修改前源文件快照](../data/eval/chunking_rule_snapshots/pre_boundary_fix/)及[扫描优化前边界模块](../data/eval/chunking_rule_snapshots/boundary_fix_before_scan_optimization/text_boundaries.py)保留历史版本。历史报告的哈希对应当时版本，不能拿修改后的当前源码冒充旧版通过审计。实验脚本已将新边界模块纳入源哈希。

在项目目录与现有独立环境执行，输出目录须不存在：

```bash
OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 \
HF_HOME="$HOME/venvs/medical-literature-repro-20261201/hf-cache" \
  ~/venvs/medical-literature-repro-20261201/bin/python \
  scripts/replay_chunking_boundary_fix.py --out-dir outputs/local/boundary_repeat
~/venvs/medical-literature-repro-20261201/bin/python \
  scripts/audit_chunking_stability.py outputs/local/boundary_repeat
```

本轮无 API 调用、模型下载、新答案或封存 test；没有提交或推送。
