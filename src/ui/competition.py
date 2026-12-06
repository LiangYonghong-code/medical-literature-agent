"""Competition attribution shared by the local and cloud entry points."""
import streamlit as st


def render_competition_credit() -> None:
    """Show the bilingual credit as two small-text lines at the page bottom."""
    st.caption(
        "**2026 AI Vibe Coding 大赛**　"
        "主办单位｜香港中文大学（深圳）人文社科学院跨文化交流学科部  \n"
        "**2026 AI Vibe Coding Competition**　"
        "Presented by the Division of Intercultural Communication, "
        "School of Humanities and Social Science, "
        "The Chinese University of Hong Kong, Shenzhen"
    )
