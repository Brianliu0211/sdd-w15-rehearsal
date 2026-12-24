"""角色 C：AI 呼叫層的測試。不連網，也不需要真的 key。"""
import pytest

import service
from ai_client import make_fake_ask, make_groq_ask


def test_fake_ask_always_returns_same_reply():
    ask = make_fake_ask("固定回覆")
    assert ask("第一次") == ask("第二次") == "固定回覆"


def test_missing_key_raises_clear_error(monkeypatch):
    monkeypatch.setenv("GROQ_API_KEY", "")
    with pytest.raises(RuntimeError, match="GROQ_API_KEY"):
        make_groq_ask()("你好")


def test_missing_key_does_not_crash_system(monkeypatch):
    monkeypatch.setenv("GROQ_API_KEY", "")
    result = service.make_cards("筆記", "基礎", make_groq_ask())
    assert result["message"] == "AI 回覆格式不正確，請再試一次。"
