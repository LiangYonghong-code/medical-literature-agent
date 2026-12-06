"""Competition attribution shared by the local and cloud entry points."""
import streamlit as st


def render_competition_credit() -> None:
    """Keep the required credit visible, including during cloud startup."""
    with st.container(border=True):
        st.markdown(
            "**2026 AI Vibe Coding 大赛**  \n"
            "主办单位｜香港中文大学（深圳）人文社科学院跨文化交流学科部\n\n"
            "**2026 AI Vibe Coding Competition**  \n"
            "Presented by the Division of Intercultural Communication  \n"
            "School of Humanities and Social Science  \n"
            "The Chinese University of Hong Kong, Shenzhen"
        )
