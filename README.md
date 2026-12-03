# Medical-Literature-Agent · 医药文献证据问答 Demo

基于固定的 **50 篇对乙酰氨基酚 PubMed 文献记录**进行检索，生成带 PMID、
逐字证据句和结构化字段的回答，并展示证据不足及引用检查结果。
当前不是实时 PubMed 搜索，也不是覆盖所有药物的问答系统。

仅用于科研调研辅助，不能替代专业医学、药学和毒理学判断。

## 当前实现

- Streamlit 界面 → service → 单体 RAG 流水线。
- 本地 `BAAI/bge-small-en-v1.5` + FAISS / BM25；默认混合检索，top-k=5、α=0.6。
- 一篇标题和摘要作为一个检索单元；启动时编码语料并在内存中建立索引。
- DeepSeek `deepseek-chat` 生成结构化 JSON；解析失败最多重新生成一次。
- PMID 来源检查、证据句逐字回查、开发集评测和失败案例分析。

界面标签支持中英文；**建议用英文提问，模型回答为英文**。
当前 BM25 与查询扩展面向英文，中文检索效果尚未验证。

## 环境和依赖

版本依据现有可运行环境：WSL Ubuntu、Python **3.14.4**、CPU PyTorch。
其他 Python 版本、Windows 原生和 macOS 尚未完成验收。
`requirements.txt` 固定主要运行依赖，`requirements-dev.txt` 额外安装 pytest；
这不是完整的传递依赖锁文件。

**2026-12-03 独立环境验收通过**：使用新的 Python 3.14.4 虚拟环境安装依赖，
`pip check` 无冲突，50 项离线测试全部通过；BGE 模型下载到全新缓存后，
联网准备和离线编码均成功（384 维）；Streamlit AppTest 页面初始化及 Q14 真实 API
问答通过（`answered`、结构化解析成功），启动脚本检查通过。
已有 dev v11 输出离线重算与原报告一致；没有运行封存 test，也没有重新生成整套 dev 答案。
本次 PyTorch 采用从官方索引获取 wheel、核对 SHA256 后本地安装，其余依赖按清单安装；
部分包使用 pip 下载缓存，但没有复用旧环境的已安装包。模型使用全新缓存验证首次下载。

需要：Git、Python 3.14 及 venv 组件、安装依赖和下载模型的网络、有效的 DeepSeek API key。
模型首次下载后可以离线检索；生成答案仍需要联网调用 API，会产生账户用量。
提交给 DeepSeek 的内容包含输入问题和检索到的摘要。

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
