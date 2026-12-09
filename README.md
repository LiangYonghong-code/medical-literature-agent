# Medical-Literature-Agent

面向医药与生命科学学生的 PubMed 摘要阅读工具。围绕选定文献提问，查看回答对应的原文证据，再把所选证据和笔记下载为 Word 或 Markdown 阅读卡，适合专题阅读、课程准备和组会整理。

[在线演示](https://literature-evidence-assistant.streamlit.app/) · [文档导航](docs/README.md) · [部署说明](docs/deployment.md)

以下说明对应当前仓库实现；线上部署的代码版本需另行确认。

## 使用方法

1. **选择文献库。** 可直接使用默认的 50 篇对乙酰氨基酚文献记录，其中 48 篇有摘要。导入自己的文献时，展开 **Add or switch papers**，粘贴 PMID、DOI 或 doi.org 链接，点击 **Import papers**。在 **Current library** 中切换文献库。
2. **用英文提问。** 点击 **Retrieve and answer**。例如：`What is the mechanism by which paracetamol overdose causes liver injury?`
3. **核对证据。** 展开 **Structured evidence**，查看回答片段、摘要原句、PubMed 来源和校验结果。资料不足时，回答应说明缺口。
4. **整理阅读卡。** 勾选证据，在 **Build my reading card** 中填写标题和笔记，点击 **Download Word (.docx)** 或 **Download Markdown**。下载包含最新笔记、完整回答、所选证据、来源和检查结果，无需先保存。通过 **Earlier questions** 可继续编辑当前库中的旧问题。

页面和问答使用英文，笔记可用中文。每次最多导入 50 个不同编号，每个会话最多 5 个个人库；同篇文献按 PMID 去重，只导入 PubMed 收录且有摘要的记录。

个人库、回答和草稿仅保存在当前会话中，换题、换库可恢复，刷新、关闭或服务重启后可能丢失。需要长期保存的内容请下载到自己的设备。

## 实现方式

```text
选定文献库 → BGE / FAISS 与 BM25 混合检索 → 5 篇不同文献
          → DeepSeek 根据检索摘要生成回答 → 引用与证据检查 → 页面 / 阅读卡
```

检索使用本地 `BAAI/bge-small-en-v1.5`，默认向量权重 0.6、BM25 权重 0.4。长摘要按句子分块，上限 512 tokens、尾句重叠最多 64 tokens；同篇取最高片段得分，生成时仍使用返回文献的完整可用摘要。回答由 `deepseek-chat` 生成。

[Schema v2](docs/schema_v2.md) 将回答中的具体片段与 PMID、原文摘录和摘要位置绑定。程序检查来源、逐字匹配及每处引用的对应关系；校验失败会保留原回答和问题记录。程序检查通过后，仍需核对原文是否支持回答中的各项结论。模块分工、会话隔离和默认参数见 [系统架构](docs/architecture.md)。

## 环境和依赖

已验证的安装环境是 **WSL Ubuntu、Python 3.14.4、CPU PyTorch**。以下命令使用 Bash；Windows 原生、macOS 和其他 Python 版本尚未完整验证。

需要 Git、Python 3.14 及 venv 组件、可下载依赖和模型的网络，以及有效的 DeepSeek API key。首次启动使用仓库自带语料，无需重新下载文献。

### 安装

```bash
git clone https://github.com/LiangYonghong-code/medical-literature-agent.git
cd medical-literature-agent
python3.14 -m venv ~/.venvs/medical-literature-agent
source ~/.venvs/medical-literature-agent/bin/activate
python -m pip install --upgrade pip
python -m pip install torch==2.15.0+cpu --index-url https://download.pytorch.org/whl/cpu
python -m pip install -r requirements-dev.txt
python -m pip check
```

已有仓库可直接进入目录；已有环境请先激活。只运行页面时可将 `requirements-dev.txt` 换成 `requirements.txt`。依赖清单固定主要版本，未锁定全部传递依赖。

### 准备模型与密钥

```bash
python scripts/prepare_model.py
python scripts/prepare_model.py --offline
test -f .env || cp .env.example .env
```

第一条命令下载检索模型；离线检查成功会显示 `embedding shape: (1, 384)`。运行页面时使用相同的 Python 环境和模型缓存。

编辑项目根目录 `.env`，将 `DEEPSEEK_API_KEY` 的占位值换成自己的密钥。同名环境变量优先于 `.env`。密钥文件已加入忽略规则，不要提交到仓库。

### 启动

```bash
python -m streamlit run src/ui/app.py
```

打开终端显示的地址，通常是 `http://localhost:8501`；按 `Ctrl+C` 停止。新终端需要重新激活环境并进入项目目录。模型缓存就绪后检索可离线运行；生成回答仍需联网调用 API，并产生账户用量。

云端入口为 `deploy/streamlit_app.py`，配置与验收步骤见 [部署说明](docs/deployment.md)。

## 测试和评测

### 离线检查

在项目根目录运行：

```bash
python -m pytest tests -q
python scripts/check_gold_set.py
```

自动化测试检查程序行为，不调用真实生成 API、不下载模型，也不运行金标准中的测试集。题表自检检查格式、字段和证据原文，不能代替内容复核。测试范围见 [测试说明](tests/README.md)。

### 开发集评测

当前题表为 `data/gold_set/questions_v1.csv`，共 60 道英文问题，固定划分为 **40 道 dev、20 道 test**。日常调试使用 dev，test 留到配置冻结后验收。题表修订尚未逐项复核，已有 `verified` 状态沿用此前记录，详见 [金标准说明](data/gold_set/README.md)。

下面第一条命令会调用生成 API；后两条使用保存结果离线计算。每次评测使用新的输出目录，避免覆盖已有记录。

```bash
python scripts/generate_eval_outputs.py --split dev --out outputs/local/dev_new/system_outputs.jsonl
python scripts/run_eval.py --split dev --outputs outputs/local/dev_new/system_outputs.jsonl --report outputs/local/dev_new/report.json
python scripts/audit_evidence_bindings.py --outputs outputs/local/dev_new/system_outputs.jsonl
```

报告包含检索命中、召回与排名、结构化字段、拒答和技术失败统计，以及来源、逐字匹配和回答绑定检查。绑定复查还会生成 `binding_audit.json` 与便于逐项核对的 `source_packet.md`。

内容评审采用 [rubric 2.1](docs/llm_judge_rubric_v2_2026-12-08.md) 的“回答与任务完成、证据支持、证据边界”三项判定，另列程序结果和严重问题，不计算加权总分。自动评审尚未完成校准。

### 已有验证与适用范围

2026-12-08 的三题验证中，最终 12 处正文引用均有回答片段绑定，9 条摘录中 8 条逐字匹配，Q49 的原文拼接错误被识别为失败。这三题仅用于验证输出格式和检查流程，不能用于估计答案准确率。原始输出和检查结果见 [验证记录](data/eval/evidence_binding_v2_20261208/review.md)。

当前题表与 schema v2 的完整评测尚未完成，封存 test 尚未运行。历史报告对应当时的题表、提示词和检索配置，不能直接当作当前版本成绩。代表性问题见 [失败分析](docs/failure_analysis.md)。

## 数据与文档

| 路径 | 内容 |
| --- | --- |
| `src/` | 文献导入、检索、生成、校验和页面实现 |
| `data/raw/` | 默认 PubMed JSON 与原始 XML |
| [data/gold_set/](data/gold_set/README.md) | 当前题表、固定划分与字段说明 |
| `data/eval/` | 保存的输出、报告和复核材料 |
| [scripts/](scripts/README.md) | 模型准备、数据维护与评测命令 |
| [tests/](tests/README.md) | 程序测试与运行方法 |
| [docs/](docs/README.md) | 架构、schema、标注、评分、失败分析与部署说明 |

## 使用范围

- 只处理当前选定库的 PubMed 摘要，尚不支持主题搜索或 PDF 全文上传。摘要本身可能不完整，前五篇检索结果也可能遗漏相关证据。
- 默认库的开发结果不能证明其他专题的回答质量。阅读卡保留完整回答，但其中的所选证据可能只覆盖部分内容。
- 个人资料按浏览器会话隔离，尚无账号、跨设备同步或持久化存储。
- 导入编号发送给 NCBI，问题和检索摘要发送给 DeepSeek。不要输入个人病历、身份信息或保密材料。

仅用于科研阅读辅助，不能替代专业医学、药学或毒理学判断。
