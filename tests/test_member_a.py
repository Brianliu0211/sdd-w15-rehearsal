"""角色 A：介面層的測試。按下按鈕後，畫面要顯示應用邏輯給的訊息與卡片。"""
import app
from ai_client import make_fake_ask


def test_click_shows_message_and_all_cards(monkeypatch):
    monkeypatch.setattr(app, "ask", make_fake_ask(app.FAKE_REPLY))
    text = app.on_click("今天教分層架構", "基礎")
    assert text.startswith("已產生 2 張卡片。")
    assert text.count("A：") == 3


def test_click_with_blank_notes_shows_only_message(monkeypatch):
    monkeypatch.setattr(app, "ask", make_fake_ask(app.FAKE_REPLY))
    assert app.on_click("   ", "基礎") == "請先貼上筆記內容。"
