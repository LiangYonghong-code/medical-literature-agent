# Medical-Literature-Agent · 医药文献证据问答 Demo

保留 **50 篇对乙酰氨基酚 PubMed 文献记录**作为默认示例库（其中 48 篇有摘要），
支持粘贴 PMID 或 DOI 建立自己的摘要库并切换使用，阅读卡可下载为 Word（.docx）或 Markdown。回答带 PMID、逐字证据句和校验结果。
只基于当前选定库回答；尚不支持按主题搜索、PDF 全文上传或跨专题准确率保证。

仅用于科研调研辅助，不能替代专业医学、药学和毒理学判断。

## 学生阅读工作流（DOI 导入与 Word 导出 V1.4，2026-12-05）

面向正在做专题阅读、课前准备或组会准备的医药与生命科学学生。
页面名称为“Literature Evidence Reading Assistant”，可使用默认示例库或自己的 PubMed 摘要库。

展开 **Add or switch papers**，填写可选库名，在 **Paste PMIDs or DOIs** 中粘贴编号后点击 **Import papers**。
PMID 和 DOI 可以混合输入，建议每行一个；支持 `doi:` 前缀与 `https://doi.org/…` 链接，PMID 列表继续支持空格、逗号、分号分隔。每次最多 50 个不同编号，每个会话最多 5 个个人库，同篇文章通过 PMID 和 DOI 重复提交时只导入一份。
例如粘贴 `10.1038/s41392-023-01377-9`，匹配到 PMID `36906586`。DOI 通过 PubMed Article Identifier 检索，并与返回记录中的 DOI 精确核对；只导入 PubMed 收录且有摘要的文章，不访问用户粘贴的任意网站、不抓取出版商全文。未匹配 DOI、无摘要和未返回 PMID 分别提示。PMCID（如 `PMC10008588`）仍需换成对应 PMID 或 DOI。
导入完成后自动切换到新库；通过 **Current library** 下拉框切换回来。
无摘要记录与未返回的编号分别提示；没有可用摘要或网络失败时，当前库和答案保持不变。

1. 输入英文问题，点击 **Retrieve and answer**。示例按需展开，选择示例不会调用模型。
2. 生成后，输入区移到侧边栏，主区域显示当前问题与回答。展开 **Structured evidence** 核对原句、可用摘要和 PubMed 来源；**Limitations and disclaimer** 位于页面最后。
3. 勾选证据，展开 **Build my reading card** 填写标题和笔记（可用中文），点击 **Download Word (.docx)** 或 **Download Markdown** 直接下载最新内容，不需要先保存。Word 文件为可编辑的标准 `.docx`，不是旧式 `.doc`；包含问题、原回答、所选证据、笔记、来源与 DOI、局限和校验附录。无可用证据或拒答时也能下载待查问题。
4. 换题时，标题、笔记、所选证据及其原回答按问题保留。在侧边栏 **Earlier questions** 选择旧问题，即可继续编辑，不重新调用模型。

换库时会恢复该库最近查看的回答和草稿；历史问题只显示当前库的内容。
回答和阅读卡携带实际库名、文献数量、PMID 清单与内容版本，不再固定标注对乙酰氨基酚资料范围。

**保存与隔离边界：**个人库、个人检索对象、回答和草稿仅保留在当前 Streamlit 会话，不写入默认文件、不进入全局文献缓存。不同浏览器会话独立，即使导入相同 PMID 也不共用个人检索对象或笔记。仅公共默认库使用共享流水线缓存；切库时释放当前个人检索对象，重新提问时按需重建。
刷新、关闭或服务重启后可能丢失，请下载阅读卡到自己的设备。这是浏览器会话隔离，尚无账号、跨设备持久化或私有文件上传。
下载包含原问题、完整回答、所选证据、PMID 链接、笔记、局限和校验记录（包括失败信息）。新问题拥有独立草稿，不混入旧笔记。
没有账号、服务器文件归档、跨设备同步或导入恢复。选中或保存证据不表示已人工验证。

页面固定为英文，移除语言切换、高级检索设置和阅读任务选择；使用既有默认混合检索 top-k=5。
证据、局限和阅读卡编辑器默认折叠；不展示检索文献列表、查询调试入口或原始 JSON，证据来源和校验详情仍可查看。
检索默认参数、引用与逐字校验规则保留；生成 Prompt 与 schema 的药物默认值已去掉固定的 paracetamol，未知时不再自动填入该药物。解释性输出要求英文。
问题和检索摘要会提交给 DeepSeek；不要输入个人病历、身份信息或保密资料。
历史修改见 [第一轮参赛协作日志](docs/competition_iteration_01_2026-12-04.md)。
此前依据 [用户测试记录](docs/用户测试记录.md) 中一位医学院研一学生的反馈简化布局。记录已有正向复测反馈，但未注明具体版本；不能据此推断新增导入及导出功能已获用户验证。第二位用户反馈仍待收集。

V1.4 验证：225 项离线测试通过，覆盖 DOI 格式、固定 NCBI 目标地址、精确 DOI 匹配、跨编号去重、部分失败、会话隔离、Word 内容和最新未保存笔记导出。真实混合导入验证两个 DOI 匹配、一项不存在 DOI 提示和同篇 PMID 去重，未调用生成 API。Word 样本通过 python-docx 回读、OOXML 包和链接检查；当前运行环境没有文档渲染程序，逐页视觉验收未完成。浏览器自动化进程未能启动，使用 Streamlit AppTest 检查界面交互；另通过实际服务 WebSocket 检查发现旧模块未卸载，重启后确认新 DOI 控件正常返回、无服务端异常，Windows 健康检查正常。

V1.2 验证：179 项离线测试通过；浏览器以合成数据验证直接下载、换题、恢复未保存笔记和英文布局。实际下载文件核对最新笔记、所选原句、标题、局限及校验记录通过。本轮未调用生成 API，工程验收不等于真实用户复测。

V1.3 验证：203 项离线测试通过，包括导入去重/校验、部分失败、网络重试、两个独立会话隔离、切库草稿恢复和导出来源。真实导入两个阿司匹林 PMID 并完成本地检索；默认语料 SHA-256 保持不变。浏览器完成导入、切库及独立会话检查，并提交 1 次真实问答：2 个引用均来自所选库、逐字检查 3/3。该单例仅验证功能链路，不代表其他专题的答案质量已通过专业评估。

导入使用 [NCBI E-utilities](https://www.ncbi.nlm.nih.gov/books/NBK25497/)，固定目标地址、批量请求，单进程请求间隔至少 0.36 秒，网络/限流/部分服务错误最多重试两次。页面提供 NCBI 免责声明与版权入口。若将来部署多个进程或实例，需统一协调同一出口 IP 的请求额度。

**2026-12-04 旧版真实流程补测通过：**从任务选择到 DeepSeek 真实生成、核对 5 条原句、保存并实际下载阅读卡；修复源摘要已截断却标为“完整摘要”的提示问题，新卡与导出保留来源截断标记。当时 175 项离线回归通过。详细过程、下载文件校验值及单例验收边界见上述协作日志。

### Student reading workflow (English V1.4)

This interface helps medical and life-science students work with the paracetamol demo or their own PubMed abstracts.

Open **Add or switch papers**, enter an optional library name, paste PMIDs or DOIs and click **Import papers**. Use one identifier per line; DOI prefixes and doi.org links also work. PMID lists still accept spaces, commas and semicolons. Each import accepts up to 50 unique identifiers, with up to 5 personal libraries per session. DOI searches are verified against returned DOI metadata; a PMID and DOI for the same article import only one record. Unmatched DOIs, records without abstracts and missing PMIDs are reported separately. Only PubMed abstracts are imported, not publisher full text. Failed or empty imports leave the current library unchanged. Switch libraries with **Current library**.

1. Enter an English question and click **Retrieve and answer**. Optional examples sit in a collapsed panel; selecting one does not call the model.
2. After generation, the input moves to the sidebar, leaving the question and answer in the main area. Expand **Structured evidence** to inspect sources; **Limitations and disclaimer** is the last panel. Validation notices remain visible above the answer.
3. Select evidence and expand **Build my reading card** to add a title and notes in any language. Click **Download Word (.docx)** or **Download Markdown**, without a separate save step. Both formats retain the full answer, selected evidence, source metadata, limitations, latest notes and validation reports, including failures. Word output uses the editable .docx format rather than legacy .doc.
4. Switching questions keeps each draft with its original answer. Use **Earlier questions** in the sidebar to resume editing without another model call. Questions with insufficient evidence can also be kept and downloaded.

Switching libraries restores that library's last viewed answer and draft. History stays within the active library. Answers and exports include the original library name, record counts, PMID list and content version.

Drafts are **session-only**. Download them before refreshing, closing or restarting the app. New questions receive separate drafts, so notes are not mixed between answers. There is no account storage, cross-device sync or import. Selecting evidence is not verification.

The interface is fixed to English. Language/settings controls, task selection, the retrieved-article list and raw JSON are removed. Retrieval defaults and validation rules remain; the prompt and schema no longer assume paracetamol when the compound is unspecified. Import sends identifiers to NCBI; answering sends the question and retrieved abstracts to DeepSeek. Do not enter sensitive or confidential information.

Personal libraries, retrieval objects, answers and drafts live only in their own Streamlit session. They are not written to the demo corpus or stored in a global document cache. Only the public demo pipeline is shared. This is browser-session isolation, not account-based storage or cross-device persistence. Topic search and PDF uploads are not included.

One first-year medical graduate student reported excessive text and unclear hierarchy. The user test record now includes positive retest feedback without specifying a version; it does not establish acceptance of the latest features. Feedback from a second participant is pending. See the [user test record](docs/用户测试记录.md).

V1.4 passed 225 offline tests covering DOI matching and deduplication, partial failures, isolation and Word export of current edits and evidence. A real PubMed request verified mixed DOI/PMID import, with no generation API call. Word files passed content, OOXML and link checks. Page-by-page visual review remains unverified because the document renderer is unavailable. Browser automation could not start; UI interactions were checked with Streamlit AppTest and the local HTTP service remained healthy. DOI lookup follows [PubMed identifier guidance](https://pubmed.ncbi.nlm.nih.gov/help/#article-identifier-aid).

V1.2 passed 179 offline tests and a browser workflow check with synthetic data covering direct download, question switching, draft restoration and the English layout. The actual downloaded file was verified against the latest notes, title, selected quote, limitations and check reports. No generation API was called; these are engineering checks, not user retest results.

V1.3 passed 203 offline tests. Live checks imported and retrieved two aspirin records without changing the demo corpus, verified independent browser sessions and switching, and submitted one real question. Its two source citations were in the selected library and all three quoted evidence entries matched the abstracts. This single engineering check does not establish answer quality across topics. NCBI requests follow the [official E-utilities guidance](https://www.ncbi.nlm.nih.gov/books/NBK25497/).

On 2026-12-04, the earlier version passed a developer-run browser check covering real DeepSeek generation, five source quotes and actual Markdown downloads, plus 175 offline tests. This historical engineering check is separate from user feedback.

## 当前实现

- Streamlit 界面 → service → 单体 RAG 流水线。
- 本地 `BAAI/bge-small-en-v1.5` + FAISS / BM25；默认混合检索，top-k=5、α=0.6。
- 使用英文提问并生成英文回答；页面显示当前回答对应的问题。
- 默认采用**句子分块，上限 512 tokens，尾句重叠最多 64 tokens**（预算包含标题和特殊 token）；只拆超出模型上限的摘要，短摘要保持完整。启动时编码并在内存中建立索引。
- 同篇文献取最高片段向量得分，与整篇 BM25 融合后返回 5 篇不同文献；回答与页面展开仍使用完整摘要。
- DeepSeek `deepseek-chat` 生成结构化 JSON；解析失败最多重新生成一次。
- PMID 来源检查、证据句逐条回查、正文引用与清洗后证据表对应检查、开发集评测和失败案例分析。

页面、问题、示例和回答使用英文；个人笔记可使用任意语言。中文文案字典仅保留供内部组件测试，页面不提供语言切换。

**范围整理验证（2026-12-04）**：163 项回归通过、60 条题库结构通过；40 道英文 dev 的 80 条 dense/hybrid 全排名与冻结实验一致，未调用 API 或运行封存 test。记录见 [英文流程验收](data/eval/english_scope_20261204/report.json)。

**当前默认（2026-12-04）**：句子分块 512 tokens、尾句重叠最多 64 tokens；50 篇文献产生 58 个向量。英文 dev 检索 hit@5=35/35、recall@5=0.936190、MRR@5=0.856667；这些是检索指标，不代表答案准确率。详见[默认切换记录](docs/fix_log_2026-11-18.md#sentence-default-20261204)。

正在运行的 Demo 需重启以加载新代码。JSON 的 `retrieval_config` 记录配置，`retrieved_articles[].best_chunk` 记录最高分片段。可用 `create_pipeline(chunking_strategy="none")` 对照旧单向量方式。等义药名扩展默认关闭，可显式设置 `alias_expansion=True`；英文实验的覆盖率提高与 MRR 略降见[药名扩展记录](docs/fix_log_2026-11-18.md#alias-expansion-20261204)。

已保留英文的[分层诊断](docs/layer_diagnosis_dev_2026-12-04.md)、[分块实验](docs/chunking_experiment_dev_2026-12-04.md)、[稳定性验证](docs/chunking_stability_2026-12-04.md)、[边界修复](docs/chunking_boundary_fix_2026-12-04.md)、[跨句检查](docs/cross_sentence_diagnosis_2026-12-04.md)及[384/512 对照](docs/chunking_size_comparison_2026-12-04.md)。历史记录中的“默认未切换”描述当时状态。生成证据支持度仍需复核，封存 test 尚未运行。

### 如何理解页面的校验提示

页面优先展示程序校验结果；部分回答、证据不足和生成异常另有提示。
例如，正文引用 PMID A，但保留下来的证据表只有 PMID B，页面会在回答上方
明确提示“正文引用缺少对应的保留证据条目”，即使 A、B 都来自本次检索。

- **校验未通过**：正文引用没有对应证据、已回答却缺少引用或证据、引用来源不合格、
  证据句未逐字匹配摘要，或结构化解析失败。保留生成正文、证据与检查详情供核查。
- **校验有提示**：证据表包含正文未引用的文献；可能是背景资料，不直接判错。
- **无可检查内容 / 未完成检查**：无引用无证据的正常拒答不计为失败，也不显示全部通过；
  旧结果缺少检查报告时显示未完成检查。同一 PMID 的多条证据分别标记逐字结果。

新增结果字段 `citation_consistency` 记录对应检查，`validation_status` 记录程序校验状态；
`processing_status=success` 仍只表示结构化处理成功，不代表证据校验通过。
这些检查不判断正文每项结论是否获得充分科学支持，仍需人工复核。

## 公网部署 / Public deployment

新增 Streamlit Community Cloud 专用入口 `deploy/streamlit_app.py`，使用 Python 3.14、CPU 依赖、固定版本模型准备和平台 Secrets。部署配置、费用与验收步骤见 [公网部署说明](docs/deployment.md)。当前尚未记录经过验收的正式公网网址；本机 `127.0.0.1` 地址不能作为评委访问链接。

For public hosting, deploy `deploy/streamlit_app.py` on Streamlit Community Cloud with Python 3.14 and configure `DEEPSEEK_API_KEY` through platform Secrets. See the [deployment guide](docs/deployment.md). A verified public URL has not yet been recorded; localhost URLs are only accessible on the machine running the app.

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
直接输入：`What is the mechanism by which paracetamol overdose causes liver injury?`
预期显示回答及检查提示；展开证据区可查看原句、结构化字段和摘要上下文。具体答案会随模型输出变化。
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
