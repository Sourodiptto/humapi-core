import json
import os
from pathlib import Path
from humapi.config import load_config, save_config, CONFIG_PATH

def test_save_and_load_config(tmp_path, monkeypatch):
    # point HUMAPI_CONFIG to a temp file
    cfg_file = tmp_path / "config.json"
    monkeypatch.setenv("HUMAPI_CONFIG", str(cfg_file))

    data = {"token": "testtoken123"}
    save_config(data)
    loaded = load_config()
    assert loaded == data

def test_load_config_corrupted(tmp_path, monkeypatch):
    cfg_file = tmp_path / "config.json"
    monkeypatch.setenv("HUMAPI_CONFIG", str(cfg_file))

    cfg_file.parent.mkdir(parents=True, exist_ok=True)
    cfg_file.write_text("{broken-json", encoding="utf-8")

    loaded = load_config()
    assert loaded == {}
    # backup should exist
    backup = Path(str(cfg_file) + ".corrupted.json")
    assert backup.exists()
