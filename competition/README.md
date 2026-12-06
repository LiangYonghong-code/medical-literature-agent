**2026 AI Vibe Coding 大赛**  
主办单位｜香港中文大学（深圳）人文社科学院跨文化交流学科部

**2026 AI Vibe Coding Competition**  
Presented by the Division of Intercultural Communication  
School of Humanities and Social Science  
The Chinese University of Hong Kong, Shenzhen

# Literature Evidence Reading Assistant

文献证据阅读助手 · Medical-Literature-Agent

**[打开作品 / Open the app](https://literature-evidence-assistant.streamlit.app/)** · **[源代码 / Source code](https://github.com/LiangYonghong-code/medical-literature-agent)** · **[AI 协作日志 / AI collaboration log](AI协作日志.md)**

网页可直接使用，无需演示账号。 / The app can be used without a demo account.

## 中文说明

### 目标用户与问题

这个工具面向需要准备组会、课堂讨论或专题阅读的医药与生命科学学生。阅读文献时，找到一段回答只是开始，还需要核对它来自哪里、原文是否支持这个说法，并把有用的内容整理成自己的笔记。

我把提问、核对证据和整理阅读卡放进同一个页面。用户可以先试用默认文献库，也可以导入自己的 PubMed 摘要。回答旁保留证据原句和来源链接，读完后可以把所选证据和个人笔记下载成 Word 或 Markdown。

### 使用方法

1. **选择文献。** 直接使用默认库，或展开 **Add or switch papers**，粘贴 PMID、DOI 或 doi.org 链接，点击 **Import papers**。通过 **Current library** 切换文献库。默认库有 50 篇对乙酰氨基酚文献记录，其中 48 篇有摘要。
2. **提出问题。** 输入英文问题，点击 **Retrieve and answer**。例如在默认库中可以问：`What is the mechanism by which paracetamol overdose causes liver injury?`
3. **回查依据。** 展开 **Structured evidence**，查看原句、可用摘要、PMID 来源和检查提示。
4. **留下自己的理解。** 勾选证据，在 **Build my reading card** 中填写标题和笔记，点击 **Download Word (.docx)** 或 **Download Markdown**。笔记可以使用中文，下载会包含最新输入的内容。

每次最多导入 50 个不同编号，每个会话最多建立 5 个个人库。换题或切库时可以恢复当前会话中的草稿；刷新、关闭页面或服务重启后可能丢失，重要内容请下载保存。

### AI工具

前期项目使用 **Claude** 辅助设计与开发，后续主要使用 **Codex** 讨论方案、实现功能、检查问题和整理文档。应用运行时，**DeepSeek `deepseek-chat`** 根据检索摘要生成回答，**BAAI/bge-small-en-v1.5** 用于向量检索。程序使用 Python 和 Streamlit，开发环境包括 WSL、PowerShell；代码保存在 GitHub，网站部署在 Streamlit Community Cloud。

我负责提出需求、决定网页布局、参与 gold set 参考答案撰写和证据复核、审阅代码，并根据试用反馈决定改进方向；程序代码由 AI 实现，我没有手写或修改程序代码。作品是在我此前与 AI 开发的文献检索、问答和评测项目上继续完善的，没有使用他人的完整项目或现成模板，也没有其他 AI 工具或他人开发协助。具体过程见 [AI 协作日志](AI协作日志.md)。

### 用户的反馈与改进

两位同学都在 2026 年 12 月 5 日试用，并同意匿名记录和用于参赛。以下内容按用户测试记录整理，使用代号保留隐私。

#### XZL：页面需要更清楚，也需要自己的文献库

XZL 是医学院研一学生，平时需要阅读文献、准备组会分享。首次试用 **V1.0** 时，体验了问题检索、查看文献主页、保存和下载阅读卡，操作中需要帮助。

**试用反馈：**

> 该有的功能都有，但是页面过于复杂、太多字了，没有主次之分，要认真看好久才知道自己所需要的功能在哪里。没有自行导入文献的功能。

我据此重新安排了页面：去掉不必要的设置和长列表，把证据、笔记和局限说明收起来；生成回答后，将提问区放到侧栏，主区域保留问题与回答。阅读卡改为一键下载，换题时保留草稿。随后加入个人 PubMed 摘要库，支持 PMID 导入和切库，同时保留默认示例库。

XZL 于同日复测 **V1.3**，试用了页面、阅读卡和个人文献库等改进。

**改进后反馈：**

> 问题解决了，现在感觉对新手友好一些，可操作性强，让人有想用的想法。

#### WX：希望使用 DOI，阅读卡能用 Word 打开

WX 是医学院在读研究生，也在医药研发岗位实习。首次试用 **V1.3** 时，独立完成了建库、导入文献、提问和导出阅读卡。

**试用反馈：**

> 页面简洁，能够自己就操作完成。但是输入文献必须要求PMID感觉兼容性不够强，DOI也是日常常用的文献识别编号，感觉可以改进一下。另外阅读卡导出来是markdown，说实话之前没有用过这个形式的文件，希望能导出doc形式，感觉更通用一些。

我将 DOI 导入和 Word 导出作为下一轮需求。**V1.4** 支持 DOI、doi.org 链接与 PMID 混合输入，对匹配结果进行核对和去重；阅读卡增加标准 **.docx** 下载，保留 Markdown，文件包含最新笔记、回答、证据和来源。

WX 于同日复测 **V1.4**，试用了 DOI 导入和 Word 阅读卡导出。

**改进后反馈：**

> 问题已解决，目前暂无其它改进意见，接下来会尝试辅助工作使用。


### 使用边界

作品目前只处理 PubMed 摘要，不支持 PDF 全文上传、按主题自动搜索或账号长期保存。来源和原句检查可以帮助回查，但不能证明回答的每个结论都正确；它用于科研阅读辅助，不能替代专业医学判断。导入编号会发送给 NCBI，问题和检索到的摘要会发送给 DeepSeek，请勿输入个人病历或保密资料。

## English

### Target users and the problem

This tool is for medical and life-science students preparing journal clubs, class discussions or topic readings. Getting an answer is only part of the work: readers also need to find its source, check whether the original passage supports it and keep useful notes.

I brought these steps into one page. Users can try the default library or import their own PubMed abstracts, ask questions, inspect quotations and sources, and export selected evidence with personal notes as a Word or Markdown reading card.

### How to use it

1. **Choose your papers.** Use the default library, or expand **Add or switch papers**, paste PMIDs, DOIs or doi.org links, and click **Import papers**. Switch libraries through **Current library**. The default library contains 50 paracetamol records, including 48 with abstracts.
2. **Ask a question.** Enter an English question and click **Retrieve and answer**. For the default library, try: `What is the mechanism by which paracetamol overdose causes liver injury?`
3. **Check the evidence.** Expand **Structured evidence** to inspect quotations, available abstracts, PMID sources and validation notices.
4. **Keep your own interpretation.** Select evidence, enter a title and notes in **Build my reading card**, and download Word **.docx** or Markdown. Notes may be written in Chinese; exports include the latest edits.

Each import accepts up to 50 unique identifiers, with up to five personal libraries per session. Drafts can be restored when switching questions or libraries within that session. Refreshing, closing the page or restarting the service may clear them, so download anything you want to keep.

### AI tools

I used **Claude** in the earlier design and development phase, and **Codex** for subsequent discussion, implementation, testing and documentation. The running app uses **DeepSeek `deepseek-chat`** to generate answers from retrieved abstracts and **BAAI/bge-small-en-v1.5** for embedding retrieval. It is built with Python and Streamlit, developed using WSL and PowerShell, versioned on GitHub and hosted on Streamlit Community Cloud.

I defined requirements, decided the page layout, contributed to gold-set reference answers and evidence review, reviewed code, and chose improvements based on user feedback. AI implemented the program code; I did not write or modify it myself. This work builds on a literature retrieval, question-answering and evaluation project I had already developed with AI. I did not use anyone else's complete project or ready-made template, any additional AI tools, or outside development assistance. The [AI collaboration log](AI协作日志.md) describes the process.

### User feedback and improvements

Two participants tested the app on December 5, 2026 and agreed to anonymous recording and competition use. The following accounts follow the user-test record; the quotations are English translations of their Chinese feedback.

#### XZL: a clearer page and a personal paper library

XZL is a first-year medical graduate student who reads papers for journal-club presentations. In the initial **V1.0** trial, the participant asked questions, opened paper source pages, and saved and downloaded a reading card, with assistance.

**Initial feedback:**

> The necessary features are there, but the page is too complicated and has too much text, with no clear hierarchy. I have to look carefully for quite a while to find what I need. There is no way to import my own papers.

I simplified the layout, removed unnecessary settings and long lists, and made evidence, notes and limitations collapsible. After an answer is generated, the input moves to the sidebar so the main area can show the question and answer. I also requested direct downloads, draft restoration and, subsequently, personal PubMed libraries with PMID import and library switching, while keeping the demo library.

XZL retested **V1.3** that day, including the interface, reading-card and personal-library improvements.

**Feedback after the changes:**

> The problems are resolved. It now feels more beginner-friendly and easier to use, and it makes me want to use it.

#### WX: DOI import and Word output

WX is a medical graduate student and pharmaceutical R&D intern. In the initial **V1.3** trial, the participant independently created a library, imported papers, asked questions and exported a reading card.

**Initial feedback:**

> The page is simple enough for me to use on my own. But requiring PMID for paper input feels too restrictive; DOI is also an identifier I use regularly. Also, the reading card is exported as Markdown, which I have not used before. I would prefer a doc file because it feels more widely usable.

I made DOI import and Word export the next development tasks. **V1.4** accepts mixed DOIs, doi.org links and PMIDs, verifies matches and removes duplicate articles. It adds standard **.docx** downloads alongside Markdown, retaining current notes, answers, evidence and sources.

WX retested **V1.4** that day, including DOI import and Word export.

**Feedback after the changes:**

> The issues are resolved. I have no further suggestions at the moment, and I will try using it to support my work.

### Scope and limitations

The app works with PubMed abstracts. It does not support full-text PDF uploads, automatic topic searches or account-based long-term storage. Source and quotation checks help readers inspect evidence but do not establish the correctness of every conclusion. This is a research-reading aid, not a substitute for professional medical judgment. Import identifiers are sent to NCBI; questions and retrieved abstracts are sent to DeepSeek. Do not enter personal medical records or confidential information.
