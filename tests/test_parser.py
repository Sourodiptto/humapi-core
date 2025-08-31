import os
from humapi.parser import parse_human_query

def test_parser_fallback_without_key(monkeypatch):
    # ensure fallback path (no OPENAI_API_KEY)
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    parsed, source = parse_human_query("get my github repos")
    assert source == "fallback"
    assert parsed["service"] in ("github", "httpbin")
    assert "endpoint" in parsed

def test_parser_empty_query(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    parsed, source = parse_human_query("")
    assert source == "fallback"
    assert "endpoint" in parsed
