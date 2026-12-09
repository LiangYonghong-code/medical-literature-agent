"""Community Cloud entry point; keep the existing local entry point unchanged."""
from pathlib import Path
import os
import sys
import logging

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

# Limit CPU thread fan-out on small shared hosting instances.
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")

import streamlit as st
from src.cloud_bootstrap import prepare_model, configure_api_key
from src.ui.competition import render_competition_credit

logger = logging.getLogger(__name__)


@st.cache_resource(show_spinner=False)
def cached_model_path():
    # Only public model files are shared; no user documents or notes are cached.
    return prepare_model()


def main():
    st.set_page_config(page_title="Literature Evidence Reading Assistant", page_icon="🧪")
    try:
        configure_api_key(st.secrets)
    except (KeyError, FileNotFoundError, ValueError):
        st.error("The app is awaiting its server API configuration. Please contact the owner.")
        render_competition_credit()
        st.stop()
    try:
        with st.spinner("Preparing the literature retrieval model. First startup may take a few minutes…"):
            os.environ["LITERATURE_MODEL_PATH"] = cached_model_path()
    except Exception as exc:
        logger.error("Retrieval model preparation failed (%s)", type(exc).__name__)
        st.error("The retrieval model could not be prepared. Please retry shortly or contact the owner.")
        render_competition_credit()
        st.stop()
    from src.ui.app import main as render_app
    render_app()


if __name__ == "__main__":
    main()
