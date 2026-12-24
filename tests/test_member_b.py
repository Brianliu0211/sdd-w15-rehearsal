"""角色 B：應用邏輯層的測試。輸入不合格時不可以浪費 AI 額度。"""
import pytest

import service
from config import MAX_INPUT_CHARS


@pytest.mark.parametrize("notes, level, expected_calls", [
    ("筆記", "基礎", 1),
    ("", "基礎", 0),
    ("字" * (MAX_INPUT_CHARS + 1), "基礎", 0),
    ("筆記", "不存在的難度", 0),
])
def test_ask_is_called_only_for_valid_input(notes, level, expected_calls):
    prompts = []

    def ask(prompt):
        prompts.append(prompt)
        return "Q: 問\nA: 答"

    service.make_cards(notes, level, ask)
    assert len(prompts) == expected_calls
