"""界面文案的中英双语字典（极简 i18n，不引入第三方框架）。

只翻译界面标签和提示语。模型输出（answer）、evidence 原文和枚举值
（study_type、result_direction 等）保持英文，符合"证据逐字"的约定。
新增文案时两种语言必须同时补齐，tests/test_i18n.py 会检查键集合一致。
"""

from __future__ import annotations

STRINGS: dict[str, dict[str, str]] = {
    "zh": {
        # 侧边栏
        "sidebar_language": "界面语言 / Language",
        "sidebar_settings": "检索设置",
        "sidebar_corpus": "语料：对乙酰氨基酚 PubMed 摘要 50 篇（本地）",
        "sidebar_about": "科研调研辅助工具；输出不替代专业医学、药学、毒理学判断。",
        "settings_k": "检索文献数 top-k",
        "settings_mode": "检索模式",
        "mode_hybrid": "混合检索（向量 + BM25）",
        "mode_dense": "仅向量检索",
        "mode_bm25": "仅 BM25",
        # 标题与输入
        "app_title": "医药文献证据问答 Agent",
        "app_subtitle": "检索 PubMed 摘要 → 抽取结构化证据 → 生成带 PMID 引用的回答",
        "examples_label": "示例问题",
        "examples_placeholder": "选择一个示例问题…",
        "question_label": "你的问题（英文检索效果最好；中文问题也可以）",
        "question_placeholder": "例如：What is the mechanism of paracetamol hepatotoxicity?",
        "ask_button": "检索并回答",
        "spinner": "检索文献并生成结构化回答…",
        "empty_question": "请先输入问题。",
        "pipeline_error": "流水线初始化失败：{err}",
        "api_key_hint": "请确认项目根目录 .env 中配置了 DEEPSEEK_API_KEY，并在 WSL 中启动界面。",
        "answer_error": "调用模型失败：{err}",
        # 回答状态
        "status_answered": "已基于检索证据回答",
        "status_partial": "部分回答：证据只覆盖问题的一部分",
        "status_insufficient": "证据不足：系统拒答（这是预期行为之一）",
        "status_failed": "本次输出未通过结构化校验",
        "question_type_label": "问题类型",
        "confidence_label": "置信度",
        # 指标
        "metric_citation": "引用可追溯率",
        "metric_verbatim": "证据逐字通过",
        "metric_retrieved": "检索文献数",
        "metric_latency": "端到端耗时",
        # 分区标题
        "section_answer": "回答",
        "section_evidence": "结构化证据",
        "section_retrieval": "检索到的文献",
        "section_checks": "质量检查",
        "section_limitations": "局限与免责声明",
        "section_raw": "原始结构化输出（JSON）",
        # 证据表字段
        "col_pmid": "PMID",
        "col_year": "年份",
        "col_title": "标题",
        "col_study_type": "研究类型",
        "col_species": "物种/人群",
        "col_dose": "剂量",
        "col_route": "途径",
        "col_duration": "时长",
        "col_endpoint": "终点",
        "col_direction": "方向",
        "col_verbatim": "逐字",
        "verbatim_ok": "✓ 通过",
        "verbatim_bad": "✗ 非逐字",
        "evidence_sentence": "证据原文（逐字回查）",
        "evidence_result": "结果",
        "evidence_limitations": "该文献局限",
        "no_evidence": "模型没有返回可用的 evidence 条目。",
        # 检索展示
        "retrieval_hint": "按融合得分降序；展开可查看摘要原文。",
        "retrieval_score": "得分（fused / dense / bm25）",
        # 质量检查
        "citation_summary": "引用 {n} 条，可追溯 {ok} 条。",
        "citation_none": "回答正文没有 PMID 引用（拒答时常见）。",
        "citation_fabricated": "语料中不存在的 PMID：{pmids}",
        "citation_not_retrieved": "在语料内、但未检索到的 PMID：{pmids}",
        "evidence_flags": "证据回查提示：{flags}",
        "evidence_flags_none": "所有 evidence 的 PMID 均来自检索结果，证据句均逐字命中原文。",
        "parse_error": "结构化解析错误：{err}",
        # 局限与免责
        "limitations_text": "整体局限",
        "disclaimer_text": "系统免责声明",
        "research_only": "本页面仅用于科研调研辅助，不能替代专业医学、药学或毒理学判断。",
    },
    "en": {
        # Sidebar
        "sidebar_language": "Interface language / 界面语言",
        "sidebar_settings": "Retrieval settings",
        "sidebar_corpus": "Corpus: 50 PubMed abstracts on paracetamol (local)",
        "sidebar_about": "Research-assistance tool; outputs do not replace professional medical, pharmaceutical or toxicological judgement.",
        "settings_k": "Number of retrieved abstracts (top-k)",
        "settings_mode": "Retrieval mode",
        "mode_hybrid": "Hybrid (dense + BM25)",
        "mode_dense": "Dense only",
        "mode_bm25": "BM25 only",
        # Title and input
        "app_title": "Medical Literature Evidence QA Agent",
        "app_subtitle": "Retrieve PubMed abstracts → extract structured evidence → answer with PMID citations",
        "examples_label": "Example questions",
        "examples_placeholder": "Pick an example question…",
        "question_label": "Your question (English retrieves best; Chinese questions are also accepted)",
        "question_placeholder": "e.g. What is the mechanism of paracetamol hepatotoxicity?",
        "ask_button": "Retrieve and answer",
        "spinner": "Retrieving abstracts and generating the structured answer…",
        "empty_question": "Please enter a question first.",
        "pipeline_error": "Failed to initialise the pipeline: {err}",
        "api_key_hint": "Make sure DEEPSEEK_API_KEY is set in .env at the project root, and start the UI inside WSL.",
        "answer_error": "Model call failed: {err}",
        # Answer status
        "status_answered": "Answered from retrieved evidence",
        "status_partial": "Partially answered: evidence covers only part of the question",
        "status_insufficient": "Insufficient evidence: the system abstained (an intended behaviour)",
        "status_failed": "The output failed structured validation",
        "question_type_label": "Question type",
        "confidence_label": "Confidence",
        # Metrics
        "metric_citation": "Citation traceability",
        "metric_verbatim": "Verbatim evidence",
        "metric_retrieved": "Abstracts retrieved",
        "metric_latency": "End-to-end latency",
        # Section headers
        "section_answer": "Answer",
        "section_evidence": "Structured evidence",
        "section_retrieval": "Retrieved abstracts",
        "section_checks": "Quality checks",
        "section_limitations": "Limitations and disclaimer",
        "section_raw": "Raw structured output (JSON)",
        # Evidence table columns
        "col_pmid": "PMID",
        "col_year": "Year",
        "col_title": "Title",
        "col_study_type": "Study type",
        "col_species": "Species/population",
        "col_dose": "Dose",
        "col_route": "Route",
        "col_duration": "Duration",
        "col_endpoint": "Endpoint",
        "col_direction": "Direction",
        "col_verbatim": "Verbatim",
        "verbatim_ok": "✓ pass",
        "verbatim_bad": "✗ not verbatim",
        "evidence_sentence": "Evidence sentence (verbatim check)",
        "evidence_result": "Result",
        "evidence_limitations": "Study limitations",
        "no_evidence": "The model returned no usable evidence entries.",
        # Retrieval display
        "retrieval_hint": "Sorted by fused score; expand to read the abstract.",
        "retrieval_score": "Score (fused / dense / bm25)",
        # Quality checks
        "citation_summary": "{n} citation(s), {ok} traceable.",
        "citation_none": "The answer text contains no PMID citation (common when abstaining).",
        "citation_fabricated": "PMIDs not present in the corpus: {pmids}",
        "citation_not_retrieved": "PMIDs in the corpus but not retrieved: {pmids}",
        "evidence_flags": "Evidence check flags: {flags}",
        "evidence_flags_none": "All evidence PMIDs come from the retrieved set, and every evidence sentence is verbatim from the abstract.",
        "parse_error": "Structured parsing error: {err}",
        # Limitations and disclaimer
        "limitations_text": "Overall limitations",
        "disclaimer_text": "System disclaimer",
        "research_only": "This page is for research assistance only and cannot replace professional medical, pharmaceutical or toxicological judgement.",
    },
}


def t(lang: str, key: str, **kwargs) -> str:
    """取文案；缺失时回退中文，再回退 key 本身（避免界面直接崩溃）。"""
    text = STRINGS.get(lang, {}).get(key) or STRINGS["zh"].get(key, key)
    return text.format(**kwargs) if kwargs else text
