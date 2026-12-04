# Medical-Literature-Agent · 医药文献证据问答 Demo

基于固定的 **50 篇对乙酰氨基酚 PubMed 文献记录**进行检索，生成带 PMID、
逐字证据句和结构化字段的回答，并展示证据不足及引用检查结果。
当前不是实时 PubMed 搜索，也不是覆盖所有药物的问答系统。

仅用于科研调研辅助，不能替代专业医学、药学和毒理学判断。

## 当前实现

- Streamlit 界面 → service → 单体 RAG 流水线。
- 本地 `BAAI/bge-small-en-v1.5` + FAISS / BM25；默认混合检索，top-k=5、α=0.6。
- 使用英文提问并生成英文回答；页面显示实际检索查询。
- 默认采用**句子分块，上限 512 tokens，尾句重叠最多 64 tokens**（预算包含标题和特殊 token）；只拆超出模型上限的摘要，短摘要保持完整。启动时编码并在内存中建立索引。
- 同篇文献取最高片段向量得分，与整篇 BM25 融合后返回 5 篇不同文献；回答与页面展开仍使用完整摘要。
- DeepSeek `deepseek-chat` 生成结构化 JSON；解析失败最多重新生成一次。
- PMID 来源检查、证据句逐条回查、正文引用与清洗后证据表对应检查、开发集评测和失败案例分析。

界面标签支持中英文；问题、示例和回答使用英文。

**范围整理验证（2026-12-04）**：163 项回归通过、60 条题库结构通过；40 道英文 dev 的 80 条 dense/hybrid 全排名与冻结实验一致，未调用 API 或运行封存 test。记录见 [英文流程验收](data/eval/english_scope_20261204/report.json)。

**当前默认（2026-12-04）**：句子分块 512 tokens、尾句重叠最多 64 tokens；50 篇文献产生 58 个向量。英文 dev 检索 hit@5=35/35、recall@5=0.936190、MRR@5=0.856667；这些是检索指标，不代表答案准确率。详见[默认切换记录](docs/fix_log_2026-11-18.md#sentence-default-20261204)。

正在运行的 Demo 需重启以加载新代码。JSON 的 `retrieval_config` 记录配置，`retrieved_articles[].best_chunk` 记录最高分片段。可用 `create_pipeline(chunking_strategy="none")` 对照旧单向量方式。等义药名扩展默认关闭，可显式设置 `alias_expansion=True`；英文实验的覆盖率提高与 MRR 略降见[药名扩展记录](docs/fix_log_2026-11-18.md#alias-expansion-20261204)。

已保留英文的[分层诊断](docs/layer_diagnosis_dev_2026-12-04.md)、[分块实验](docs/chunking_experiment_dev_2026-12-04.md)、[稳定性验证](docs/chunking_stability_2026-12-04.md)、[边界修复](docs/chunking_boundary_fix_2026-12-04.md)、[跨句检查](docs/cross_sentence_diagnosis_2026-12-04.md)及[384/512 对照](docs/chunking_size_comparison_2026-12-04.md)。历史记录中的“默认未切换”描述当时状态。生成证据支持度仍需复核，封存 test 尚未运行。

### 如何理解页面的校验提示

模型的“已回答 / 部分回答 / 证据不足”与程序校验结果分别展示。
例如，正文引用 PMID A，但保留下来的证据表只有 PMID B，页面会在回答上方
明确提示“正文引用缺少对应的保留证据条目”，即使 A、B 都来自本次检索。

- **校验未通过**：正文引用没有对应证据、已回答却缺少引用或证据、引用来源不合格、
  证据句未逐字匹配摘要，或结构化解析失败。保留生成正文和原始输出供核查。
- **校验有提示**：证据表包含正文未引用的文献；可能是背景资料，不直接判错。
- **无可检查内容 / 未完成检查**：无引用无证据的正常拒答不计为失败，也不显示全部通过；
  旧结果缺少检查报告时显示未完成检查。同一 PMID 的多条证据分别标记逐字结果。

新增结果字段 `citation_consistency` 记录对应检查，`validation_status` 记录程序校验状态；
`processing_status=success` 仍只表示结构化处理成功，不代表证据校验通过。
这些检查不判断正文每项结论是否获得充分科学支持，仍需人工复核。

## 环境和依赖

版本依据现有可运行环境：WSL Ubuntu、Python **3.14.4**、CPU PyTorch。
其他 Python 版本、Windows 原生和 macOS 尚未完成验收。
`requirements.txt` 固定主要运行依赖，`requirements-dev.txt` 额外安装 pytest；
这不是完整的传递依赖锁文件。

**2026-12-03 独立环境验收通过**：使用新的 Python 3.14.4 虚拟环境安装依赖，
`pip check` 无冲突，50 项离线测试全部通过；BGE 模型下载到全新缓存后，
联网准备和离线编码均成功（384 维）；Streamlit AppTest 页面初始化及 Q14 真实 API
问答通过（`answered`、结构化解析成功），启动脚本检查通过。
安装验收阶段，已有 dev v11 输出离线重算与当时原报告一致；当时未运行封存 test 或重新生成整套 dev。
本次 PyTorch 采用从官方索引获取 wheel、核对 SHA256 后本地安装，其余依赖按清单安装；
部分包使用 pip 下载缓存，但没有复用旧环境的已安装包。模型使用全新缓存验证首次下载。

需要：Git、Python 3.14 及 venv 组件、安装依赖和下载模型的网络、有效的 DeepSeek API key。
模型首次下载后，底层英文检索可离线运行；答案生成需要联网调用 API，会产生账户用量。
答案生成向 DeepSeek 提交问题和检索到的摘要。

## 从零启动（WSL / Linux，Bash）

### 1. 下载项目并创建独立环境

```bash
git clone https://github.com/LiangYonghong-code/medical-literature-agent.git
cd medical-literature-agent
python3.14 --version
python3.14 -m venv ~/.venvs/medical-literature-agent
source ~/.venvs/medical-literature-agent/bin/activate
python -m pip install --upgrade pip
```

如果已经下载项目，直接进入项目目录，无须重复 clone。
在 WSL 中建议将虚拟环境放在 Linux 主目录，避免 `/mnt/d` 上大量包文件的读取开销。
以上环境目录应为新目录；已有环境可另取名称。

### 2. 安装 CPU 依赖

```bash
python -m pip install torch==2.15.0+cpu --index-url https://download.pytorch.org/whl/cpu
python -m pip install -r requirements-dev.txt
python -m pip check
```

只使用页面、不跑测试时，第二条可换为 `-r requirements.txt`。
先安装 CPU 版 torch，后面的 `torch==2.15.0` 约束可以由该 CPU 构建满足。
最后一条预期显示 `No broken requirements found.`。

### 3. 准备模型

```bash
python scripts/prepare_model.py
python scripts/prepare_model.py --offline
```

第一条允许下载模型到 Hugging Face 缓存；第二条只读缓存并编码一句文本，
成功时显示 `embedding shape: (1, 384)`。运行页面与准备模型时应使用相同用户和缓存配置。
流水线默认只从本地缓存加载模型，不会在问答时自动下载。

### 4. 配置密钥

```bash
test -f .env || cp .env.example .env
nano .env
```

将 `DEEPSEEK_API_KEY=` 后的占位内容替换为真实 key，不加引号或前后空格。
也可设置同名环境变量，它优先于 `.env`。不要把真实密钥提交到 Git。

### 5. 启动页面

```bash
python -m streamlit run src/ui/app.py
```

浏览器访问终端显示的地址，通常为 `http://localhost:8501`。
选择英文界面，尝试：`What is the mechanism by which paracetamol overdose causes liver injury?`
预期显示回答、PMID、证据表、检索摘要及检查信息；具体答案会随模型输出变化。
终端按 `Ctrl+C` 停止。

也可以运行 `bash scripts/run_ui.sh`，它使用当前环境的 `python`；指定解释器的方式：

```bash
PYTHON="$HOME/venv/bin/python" bash scripts/run_ui.sh
```

新终端需重新 `source ~/.venvs/medical-literature-agent/bin/activate` 并进入项目目录。

## 测试和评测

离线单元测试不调用生成 API、不下载模型、不运行封存测试集：

```bash
python -m pytest tests -q
```

2026-12-03 查询转换接入后：98 项离线测试通过，覆盖转换失败、数值/单位检查、
英文输入不触发转换、检索结果复用及中英文页面提示。真实 API 小样本记录与离线测试分别保存。

使用保存的 dev v11 输出重新计算指标（不调用 API，另存报告）：

```bash
python scripts/run_eval.py --split dev \
  --outputs data/eval/system_outputs_dev_v11.jsonl \
  --report outputs/local/report_dev_v11_recomputed.json
```

需要生成新结果时，以下命令会调用 API，耗时并产生费用；输出放入本地忽略目录：

```bash
python scripts/generate_eval_outputs.py --split dev --out outputs/local/system_outputs_dev.jsonl
python scripts/run_eval.py --split dev \
  --outputs outputs/local/system_outputs_dev.jsonl \
  --report outputs/local/report_dev.json
```

60 道金标准题按 `data/gold_set/split_v1.csv` 固定为 40 dev / 20 test。
**日常调试只用 dev，封存 test 留到冻结配置后的里程碑验收。**
离线重算历史输出不等于重新验证当前模型的生成效果。

已有 dev v11 记录：检索命中率 100%、平均召回率 0.936、PMID 可追溯率 100%、
拒答判断准确率 100%；研究类型 / 人群物种 / 结果方向 F1 分别为 0.916 / 0.339 / 0.800。
这些是开发集结果，不是测试集成绩；PMID 可追溯不等于结论有充分证据支持。
详见 [报告](data/eval/report_dev_v11.json) 和 [失败分析](docs/failure_analysis.md)。

## 数据与文件

| 路径 | 用途 |
| --- | --- |
| `data/raw/pubmed_articles.json` | 本次 Demo 和评测使用的固定语料，clone 后直接使用 |
| `data/raw/pubmed_raw.xml` | 原始记录；`scripts/rebuild_corpus.py` 可离线重新解析 |
| `data/gold_set/` | 金标准、标注说明、固定 dev/test 划分及复核记录 |
| `data/eval/` | 正式历史输出与报告，部分被回归测试和失败分析引用 |
| `src/pipeline.py`、`src/schema.py` | 检索生成流程、结构化解析和证据校验 |
| `src/service.py`、`src/ui/` | 服务函数和问答页面 |
| `src/retrieval/`、`src/evaluation/` | 检索与评测逻辑 |
| `scripts/`、`tests/`、`docs/` | 运行脚本、离线测试、设计与分析 |

首次运行无需重新下载文献。`download_pubmed.py` 用于另行获取语料，
会覆盖原始数据文件；重新搜索的结果可能改变，不能直接与当前 gold 和历史指标混用。
语料中有无摘要记录，且以综述为主；当前不做全文解析或证据质量的全面评价。

## 常见问题

- **创建环境提示 ensurepip 不可用**：Ubuntu 缺少匹配的 venv 组件。
  若系统软件源提供 Python 3.14，安装 `sudo apt install python3.14-venv` 后重试。
  已有可用 pip 环境时，也可用下列方式引导一个独立环境，不复用旧环境的包：

  ```bash
  python3.14 -m venv --without-pip ~/.venvs/medical-literature-agent
  ~/venv/bin/python -m pip --python ~/.venvs/medical-literature-agent/bin/python install pip
  source ~/.venvs/medical-literature-agent/bin/activate
  ```

  此处 `~/venv` 只是已有 pip 环境的示例路径；首次使用者应安装 venv 组件。
- **No matching distribution found**：核对 Python、CPU 架构和包源；不要仅跳过出错的包。
- **模型无法加载**：先运行 `python scripts/prepare_model.py`，确认网络和缓存可用。
- **ModuleNotFoundError**：确认终端激活了正确环境，并用 `python -m pip` 安装依赖。
- **密钥缺失 / 401**：检查项目根目录 `.env` 或环境变量；错误的环境变量会覆盖文件值。
- **下载连接失败**：检查本机代理和网络；代理地址因机器而异，不应照搬他人的配置。
  `pypi.org` 提供包索引，实际包文件通常来自 `files.pythonhosted.org`；
  仅索引返回 200 不代表文件能够下载。CPU PyTorch 还使用 `download.pytorch.org`。
  不要通过关闭 TLS 证书校验解决问题。
- **Windows 能联网、WSL 域名解析超时**：先保存 WSL 中的工作，停止服务；
  在 Windows PowerShell 执行 `wsl --shutdown`，再重新打开 Ubuntu 并复测。
  此命令会停止所有 WSL 发行版和其中的程序。2026-12-03 本机重启后解析及直连下载恢复，
  未改 DNS 或防火墙；这是本机的有效处理，不保证适用于所有网络故障。
  `10.255.255.254` 是默认 DNS 隧道地址，不应仅因看到它就改成公共 DNS。
  参考 [微软 WSL 配置说明](https://learn.microsoft.com/en-us/windows/wsl/wsl-config)。
- **8501 端口被占用**：启动命令末尾加 `--server.port 8502`。
- **有引用但答案仍不可靠**：当前检查只覆盖 PMID 来源及逐字匹配，仍需人工核查结论支持度。

架构及字段说明：[architecture](docs/architecture.md)、[schema](docs/schema_v1_draft.md)。
