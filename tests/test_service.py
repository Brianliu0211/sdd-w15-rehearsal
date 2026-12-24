"""規格第二節「各種情況要怎麼回應」的測試，全部使用假的 AI。"""
import pytest

import service
from ai_client import make_fake_ask
from config import LEVELS, MAX_INPUT_CHARS

GOOD_REPLY = "Q: 問1\nA: 答1\n\nQ: 問2\nA: 答2\n\nQ: 問3\nA: 答3"


def broken_ask(prompt):
    raise ConnectionError("網路斷線")


@pytest.mark.parametrize("notes, level, ask, message", [
    ("", "基礎", make_fake_ask(GOOD_REPLY), "請先貼上筆記內容。"),
    (" \n ", "基礎", make_fake_ask(GOOD_REPLY), "請先貼上筆記內容。"),
    (None, "基礎", make_fake_ask(GOOD_REPLY), "請先貼上筆記內容。"),
    ("字" * (MAX_INPUT_CHARS + 1), "基礎", make_fake_ask(GOOD_REPLY), "筆記太長，請在 1000 字以內。"),
    ("筆記", "超難", make_fake_ask(GOOD_REPLY), "請選擇難度。"),
    ("筆記", None, make_fake_ask(GOOD_REPLY), "請選擇難度。"),
    ("筆記", "基礎", broken_ask, "AI 暫時無法回應，請稍後再試。"),
    ("筆記", "基礎", make_fake_ask("你好"), "AI 回覆格式不正確，請再試一次。"),
    ("筆記", "基礎", make_fake_ask(None), "AI 回覆格式不正確，請再試一次。"),
])
def test_cannot_make_cards(notes, level, ask, message):
    assert service.make_cards(notes, level, ask) == {"ok": False, "message": message, "cards": []}


@pytest.mark.parametrize("level", LEVELS)
def test_success_at_exact_limit(level):
    result = service.make_cards("字" * MAX_INPUT_CHARS, level, make_fake_ask(GOOD_REPLY))
    assert result["ok"]
    assert result["message"] == "已產生 3 張卡片。"
    assert result["cards"][0] == {"q": "問1", "a": "答1"}


def test_message_uses_actual_card_count():
    assert service.make_cards("筆記", "基礎", make_fake_ask("Q: 問\nA: 答"))["message"] == "已產生 1 張卡片。"


def test_parse_full_width_colon_and_unpaired_lines():
    assert service.parse_cards("A: 多的\nQ：時間？\nA：早上：八點\nQ: 沒答案") == [
        {"q": "時間？", "a": "早上：八點"}]


def test_prompt_contains_level_count_and_notes():
    prompt = service.build_prompt("今天教 CI", "進階")
    assert all(text in prompt for text in ["進階", "3 張", "Q:", "A:", "今天教 CI"])


def test_parse_bold_markdown():
    assert service.parse_cards("**Q:** 問\n**A:** 答") == [{"q": "問", "a": "答"}]
