"""應用邏輯層：檢查輸入、組指令、整理卡片、決定要回什麼訊息。

不 import groq，也不 import gradio。AI 函式 ask 由外面傳進來，才能換成假的 AI。
"""
from config import CARD_COUNT, LEVELS, MAX_INPUT_CHARS


def build_prompt(notes, level):
    """組出給 AI 的指令。"""
    return (
        f"請根據下面的課堂筆記，用繁體中文出 {CARD_COUNT} 張「{level}」難度的複習卡片。\n"
        "每張卡片用兩行回答：一行以「Q:」開頭寫問題，一行以「A:」開頭寫答案。\n"
        "不要寫其他說明。\n\n"
        f"筆記：\n{notes}"
    )


def _content_after(line, letter):
    """這一行是以「Q:」或「A:」開頭就回傳後面的內容，否則回傳 None（全形冒號也接受）。"""
    if line[:1].upper() == letter and line[1:2] in (":", "："):
        return line[2:].strip()
    return None


def parse_cards(text):
    """把 AI 的回覆整理成 [{"q": 問題, "a": 答案}]，不成對的略過。"""
    cards, question = [], None
    for raw_line in (text or "").splitlines():
        line = raw_line.replace("**", "").strip()   # AI 有時會把 Q:、A: 寫成粗體
        new_question = _content_after(line, "Q")
        answer = _content_after(line, "A")
        if new_question is not None:
            question = new_question
        elif answer and question:
            cards.append({"q": question, "a": answer})
            question = None
    return cards


def _result(ok, message, cards=()):
    return {"ok": ok, "message": message, "cards": list(cards)}


def make_cards(notes, level, ask):
    """檢查輸入 → 問 AI → 整理成卡片。一律回傳 ok、message、cards。"""
    if not notes or not notes.strip():
        return _result(False, "請先貼上筆記內容。")
    if len(notes) > MAX_INPUT_CHARS:
        return _result(False, f"筆記太長，請在 {MAX_INPUT_CHARS} 字以內。")
    if level not in LEVELS:
        return _result(False, "請選擇難度。")
    try:
        reply = ask(build_prompt(notes, level))
    except Exception:
        return _result(False, "AI 暫時無法回應，請稍後再試。")
    cards = parse_cards(reply)
    if not cards:
        return _result(False, "AI 回覆格式不正確，請再試一次。")
    return _result(True, f"已產生 {len(cards)} 張卡片。", cards)
