# 测试说明

这里保存程序的自动化测试，覆盖检索、回答与证据核验、文献导入、页面交互和阅读卡导出。修改代码后运行这些测试，可以检查已有功能是否受影响。

测试使用本地样例和替代实现，不调用真实生成 API、PubMed 服务，也不下载模型。页面交互通过 Streamlit AppTest 检查。这里的测试不运行金标准中的 `test` 划分；回答质量评测见[项目 README](../README.md#测试和评测)。

## 运行方法

以下命令都在项目根目录 `medical-literature-agent/` 中执行，使用已配置好的项目 Python 环境。首次安装按[环境说明](../README.md#环境和依赖)操作，开发依赖在 [requirements-dev.txt](../requirements-dev.txt) 中，包含 pytest 和运行依赖。

运行全部测试：

```bash
python -m pytest tests -q
```

只运行一个文件：

```bash
python -m pytest tests/test_retrieval.py -q
```

按测试名称筛选，例如运行 DOI 相关测试：

```bash
python -m pytest tests -k doi -q
```

排查失败时，显示每个用例的名称，并在第一个失败处停止：

```bash
python -m pytest tests -x -v
```

`passed` 表示通过，`failed` 表示断言失败，`skipped` 表示跳过。遇到 `ModuleNotFoundError`，先检查当前 Python 环境和开发依赖。部分测试带多组参数，运行时显示的用例数会多于源码中的测试函数数。

## 文件用途

| 文件 | 检查内容 |
| --- | --- |
| [test_schema.py](test_schema.py) | 模型输出的 JSON 解析、字段归一化、类型转换和证据原句核验 |
| [test_citation_check.py](test_citation_check.py) | PMID 提取、引用格式、虚构引用和未检索到的引用 |
| [test_answer_validation.py](test_answer_validation.py) | 回答引用与证据的一致性，以及缺证据、拒答、解析失败时的核验状态 |
| [test_evidence_bindings.py](test_evidence_bindings.py) | 每处引用与证据的绑定、原文位置、证据编号和旧格式兼容 |
| [test_retrieval.py](test_retrieval.py) | BM25、混合排序、查询扩展、药名别名、结果合并和共享编码器 |
| [test_text_boundaries.py](test_text_boundaries.py) | 医学缩写、小数、换行和章节边界的分句，以及原文位置保留 |
| [test_chunking_experiment.py](test_chunking_experiment.py) | 摘要分块的长度限制、完整覆盖、句子保留和非法配置处理 |
| [test_pipeline_chunking.py](test_pipeline_chunking.py) | 分块接入主流程后的索引、文献去重、来源信息、缓存和个人文献库隔离 |
| [test_pipeline_answer.py](test_pipeline_answer.py) | 回答生成和核验使用同一批检索结果，并保留文献元数据 |
| [test_parse_failures.py](test_parse_failures.py) | 损坏输出、重试、超时、API 异常与检索失败的处理 |
| [test_service.py](test_service.py) | 服务层参数传递、耗时记录和导出所需的来源信息 |
| [test_metrics.py](test_metrics.py) | 召回率、MRR、字段 F1、拒答统计和失败状态的计算 |
| [test_eval_reporting.py](test_eval_reporting.py) | 评测报告中的失败记录、未知检索状态和批量运行异常分类 |
| [test_pubmed_import.py](test_pubmed_import.py) | PMID 校验、XML 解析、请求重试、超时和响应大小限制 |
| [test_doi_import.py](test_doi_import.py) | DOI 规范化、精确匹配、与 PMID 混合导入去重和异常响应处理 |
| [test_library_ui.py](test_library_ui.py) | 会话隔离、文献库切换、缓存复用、导入失败处理和草稿恢复 |
| [test_ui_validation.py](test_ui_validation.py) | 页面上的核验状态、错误提示、旧结果显示和默认交互 |
| [test_i18n.py](test_i18n.py) | 中英文文案键、占位符和缺失文案的回退行为 |
| [test_reading_card.py](test_reading_card.py) | 阅读卡快照、证据与笔记保存、Markdown 导出和未保存草稿下载 |
| [test_word_reading_card.py](test_word_reading_card.py) | Word 文件结构、内容、引用链接、来源信息和最新笔记导出 |
| [test_cloud_bootstrap.py](test_cloud_bootstrap.py) | 云端密钥配置、模型文件完整性、模型路径和部署入口 |

`test_chunking_experiment.py` 测试的分块函数仍被主流程使用，文件名中的 `experiment` 沿用自早期实现。

## 本地数据与维护

- 文献库相关测试会读取 `data/raw/pubmed_articles.json`，并检查个人库操作是否改动了默认语料。运行前保留这份文件。
- `test_parse_failures.py` 中有一个历史回放用例，读取 `data/eval/system_outputs_dev.jsonl`。文件缺失时，该用例会跳过；不要用新的评测结果覆盖这份历史样本。
- `test_evidence_bindings.py` 从 `test_answer_validation.py` 导入辅助函数；`test_word_reading_card.py` 从 `test_reading_card.py` 导入辅助函数。移动或重命名文件时，需要同步修改导入。
- `__pycache__/` 和项目根目录的 `.pytest_cache/` 是运行时缓存，可以删除，后续运行可能重新生成。它们已被 `.gitignore` 忽略。

这些测试检查程序行为。测试通过不能替代对回答内容和原文证据的人工复核。
