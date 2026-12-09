"""Load an encoder that can be shared without sharing a literature index."""
from threading import RLock


class SharedEmbeddingModel:
    """Serialize encoding and tokenizer access across concurrent sessions."""

    def __init__(self, model):
        self._model = model
        self._lock = RLock()

    def __getattr__(self, name):
        return getattr(self._model, name)

    def __str__(self):
        return str(self._model)

    def encode(self, *args, **kwargs):
        with self._lock:
            return self._model.encode(*args, **kwargs)

    def tokenize(self, *args, **kwargs):
        with self._lock:
            return self._model.tokenize(*args, **kwargs)

    def tokenizer(self, *args, **kwargs):
        with self._lock:
            return self._model.tokenizer(*args, **kwargs)


def load_embedding_model(model_name: str, *, local_files_only: bool = True):
    from sentence_transformers import SentenceTransformer

    return SharedEmbeddingModel(
        SentenceTransformer(model_name, local_files_only=local_files_only)
    )
