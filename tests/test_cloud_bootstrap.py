"""Deployment guards; no model download or generation calls."""
import os
import pytest

from src import cloud_bootstrap as cloud, service


def test_api_key_prefers_environment_without_reading_secrets(monkeypatch):
    monkeypatch.setenv("DEEPSEEK_API_KEY", "test-env-value")
    cloud.configure_api_key({})
    assert os.environ["DEEPSEEK_API_KEY"] == "test-env-value"


def test_api_key_from_secrets_and_missing_configuration(monkeypatch):
    monkeypatch.setenv("DEEPSEEK_API_KEY", "")
    with pytest.raises(KeyError):
        cloud.configure_api_key({})
    with pytest.raises(ValueError):
        cloud.configure_api_key({"DEEPSEEK_API_KEY": " "})
    cloud.configure_api_key({"DEEPSEEK_API_KEY": " test-secret-value "})
    assert os.environ["DEEPSEEK_API_KEY"] == "test-secret-value"


def test_model_preparation_rejects_partial_download(monkeypatch, tmp_path):
    calls = []
    def download(**kwargs):
        calls.append(kwargs)
        return str(tmp_path)
    monkeypatch.setattr(cloud, "snapshot_download", download)
    with pytest.raises(RuntimeError, match="Incomplete"):
        cloud.prepare_model()
    for name in cloud.MODEL_FILES:
        target = tmp_path / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.touch()
    assert cloud.prepare_model() == str(tmp_path)
    assert calls[-1]["revision"] == cloud.MODEL_REVISION
    assert "model.safetensors" in calls[-1]["allow_patterns"]


def test_cloud_model_path_and_explicit_override(monkeypatch):
    calls = []
    monkeypatch.setenv("LITERATURE_MODEL_PATH", "/models/pinned-snapshot")
    monkeypatch.setattr(service, "LiteratureQAPipeline", lambda **kwargs: calls.append(kwargs))
    service.create_pipeline()
    service.create_pipeline(model_name="explicit-model")
    assert calls[0]["model_name"] == "/models/pinned-snapshot"
    assert calls[1]["model_name"] == "explicit-model"


def test_cloud_entry_renders_existing_ui(monkeypatch, tmp_path):
    from streamlit.testing.v1 import AppTest
    from pathlib import Path
    monkeypatch.setenv("DEEPSEEK_API_KEY", "test-only-not-a-real-key")
    monkeypatch.setenv("LITERATURE_MODEL_PATH", "")
    monkeypatch.setattr(cloud, "prepare_model", lambda: str(tmp_path))
    entry = Path(__file__).resolve().parents[1] / "deploy/streamlit_app.py"
    app = AppTest.from_file(str(entry)).run(timeout=30)
    assert not app.exception
    assert app.button(key="ask_question").label == "Retrieve and answer"
    assert os.environ["LITERATURE_MODEL_PATH"] == str(tmp_path)
