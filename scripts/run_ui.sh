#!/usr/bin/env bash
# 在 WSL 中启动 Streamlit 问答页（项目根目录下运行：bash scripts/run_ui.sh）
# 先激活已安装依赖的虚拟环境；也可用 PYTHON 指定解释器路径。
set -euo pipefail
cd "$(dirname "$0")/.."
exec "${PYTHON:-python}" -m streamlit run src/ui/app.py "$@"
