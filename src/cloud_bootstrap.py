"""Cloud-only preparation. Never save or print application secrets."""
import os
from pathlib import Path

from huggingface_hub import snapshot_download

MODEL_ID = "BAAI/bge-small-en-v1.5"
# Same revision as the already validated local model.
MODEL_REVISION = "5c38ec7c405ec4b44b94cc5a9bb96e735b38267a"
MODEL_FILES = [
    "config.json", "config_sentence_transformers.json", "model.safetensors",
    "modules.json", "sentence_bert_config.json", "special_tokens_map.json",
    "tokenizer.json", "tokenizer_config.json", "vocab.txt", "1_Pooling/config.json",
]


def configure_api_key(secrets):
    if os.environ.get("DEEPSEEK_API_KEY", "").strip():
        return
    key = secrets["DEEPSEEK_API_KEY"]
    if not isinstance(key, str) or not key.strip():
        raise ValueError("Missing server API configuration")
    os.environ["DEEPSEEK_API_KEY"] = key.strip()


def prepare_model():
    path = snapshot_download(
        repo_id=MODEL_ID, revision=MODEL_REVISION, allow_patterns=MODEL_FILES,
    )
    if not all((Path(path) / name).is_file() for name in MODEL_FILES):
        raise RuntimeError("Incomplete retrieval model download")
    return str(path)
