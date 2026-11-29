#!/usr/bin/env bash
# 在 WSL 中启动 Streamlit 问答页（项目根目录下运行：bash scripts/run_ui.sh）
# 需要 ~/venv 已装好依赖，项目根目录 .env 里有 DEEPSEEK_API_KEY。
set -euo pipefail
cd "$(dirname "$0")/.."
exec ~/venv/bin/python -m streamlit run src/ui/app.py "$@"
