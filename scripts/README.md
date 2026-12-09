# 脚本导航

这里保存环境准备、数据维护和评测脚本。常用脚本放在顶层，维护工具在 `maintenance/`，检索与分块实验在 `experiments/`。

网页入口是 `src/ui/app.py`，问答流程在 `src/pipeline.py`。以下命令均从项目根目录运行。

## 常用入口

| 文件 | 用途 | 是否联网或写文件 |
| --- | --- | --- |
| [prepare_model.py](prepare_model.py) | 首次准备向量模型，或检查缓存 | 默认允许下载；`--offline` 只读本地模型 |
| [run_ui.sh](run_ui.sh) | 在 WSL/Linux 启动 Streamlit | 问答和导入文献时联网 |
| [check_gold_set.py](check_gold_set.py) | 校验当前 `questions_v1.csv` 的格式与证据原句 | 离线只读 |
| [generate_eval_outputs.py](generate_eval_outputs.py) | 批量运行问题，保存系统输出 | 调用生成 API，写入或覆盖指定 JSONL |
| [run_eval.py](run_eval.py) | 根据金标准和保存输出计算指标 | 离线，写入或覆盖指定报告 |
| [audit_evidence_bindings.py](audit_evidence_bindings.py) | 检查 schema v2 的回答引用、证据绑定和原句位置 | 离线，在输入旁写入或覆盖 `binding_audit.json` 和 `source_packet.md` |

```bash
python scripts/prepare_model.py --offline
bash scripts/run_ui.sh
python scripts/check_gold_set.py
```

Windows 可直接用 `python -m streamlit run src/ui/app.py` 启动网页。

开发集评测（第一条会调用 API；更换输出目录可保留上次结果）：

```bash
python scripts/generate_eval_outputs.py --split dev --out outputs/local/dev_new/system_outputs.jsonl
python scripts/run_eval.py --split dev --outputs outputs/local/dev_new/system_outputs.jsonl --report outputs/local/dev_new/report.json
python scripts/audit_evidence_bindings.py --outputs outputs/local/dev_new/system_outputs.jsonl
```

调试使用 dev，test 在配置冻结后统一评测。回答是否得到原文支持，仍需逐条复核。

## 维护工具

| 文件 | 用途和注意事项 |
| --- | --- |
| [maintenance/download_pubmed.py](maintenance/download_pubmed.py) | 按检索式下载文献，覆盖默认语料 JSON/XML；首次运行 Demo 无需重新下载 |
| [maintenance/rebuild_corpus.py](maintenance/rebuild_corpus.py) | 从原始 XML 离线重建语料 JSON，先备份旧 JSON |
| [maintenance/make_split.py](maintenance/make_split.py) | 生成固定 dev/test 划分；已有 `split_v1.csv` 时无需重跑，变更划分应另开版本 |
| [maintenance/test_deepseek.py](maintenance/test_deepseek.py) | 发起一次 API 请求检查连接；密钥只从根目录 `.env` 读取 |

网页里的 PMID/DOI 导入由 `src/pubmed.py` 处理，与这里的默认语料维护分开。

## 实验与复核

| 文件 | 用途 |
| --- | --- |
| [experiments/dev_data.py](experiments/dev_data.py) | 为实验脚本读取开发集、计算文件哈希 |
| [experiments/compare_drug_aliases.py](experiments/compare_drug_aliases.py) | 在不分块基线上比较药名扩展策略 |
| [experiments/diagnose_retrieval_layers.py](experiments/diagnose_retrieval_layers.py)、[audit_layer_diagnosis.py](experiments/audit_layer_diagnosis.py) | 分层检索诊断和结果复核 |
| [experiments/compare_long_abstract_chunks.py](experiments/compare_long_abstract_chunks.py)、[audit_chunking_experiment.py](experiments/audit_chunking_experiment.py) | 长摘要分块对照和结果复核 |
| [experiments/validate_chunking_stability.py](experiments/validate_chunking_stability.py)、[validate_chunking_long_facts.py](experiments/validate_chunking_long_facts.py)、[audit_chunking_stability.py](experiments/audit_chunking_stability.py) | 分块边界、格式与长事实稳定性检查 |
| [experiments/replay_chunking_boundary_fix.py](experiments/replay_chunking_boundary_fix.py)、[audit_boundary_fix_equivalence.py](experiments/audit_boundary_fix_equivalence.py) | 边界问题回放及历史优化等价性检查 |
| [experiments/diagnose_cross_sentence_context.py](experiments/diagnose_cross_sentence_context.py)、[audit_cross_sentence_diagnosis.py](experiments/audit_cross_sentence_diagnosis.py) | 跨句上下文诊断和结果复核 |
| [experiments/summarize_chunk_sizes.py](experiments/summarize_chunk_sizes.py) | 汇总历史 384/512 token 对照 |
| [experiments/verify_default_sentence_chunking.py](experiments/verify_default_sentence_chunking.py) | 对照 2026-12-04 的冻结结果，检查当时的默认分块切换 |

实验使用本地模型或保存结果，不调用生成 API。部分脚本依赖旧配置和报告，运行前查看脚本开头的说明及其引用的 `data/eval/` 数据。当前检索流程见 [系统架构](../docs/architecture.md)。有输出参数的脚本应写入新的 `outputs/local/` 目录；其余脚本的输出位置写在源码中。

2026-12-08 的查询扩展调整改变了部分排名，因此当前结果可能与 12-04 的分块验收记录不同。分块模块现为 `src/retrieval/chunking.py`，历史报告和代码快照仍保留当时的 `chunking_experiment.py` 路径和哈希。复核旧报告的源码哈希时，应使用对应的历史代码版本。

## 本地归档

`archive/` 保存 7 个早期 Demo、旧版标注和试用材料脚本，保留原有内容供查阅。部分路径和操作流程已失效，具体说明见本地 `archive/README.md`。

整个 `archive/` 目录已加入 `.gitignore`，新克隆不会包含这些文件。目录中的 `pre_reorganization_20261209.zip` 保存了 12-09 整理前的 32 个脚本；迁移记录在本地 `outputs/local/scripts_reorganization_20261209/report.json`。

