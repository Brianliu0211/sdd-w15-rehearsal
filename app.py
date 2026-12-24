"""介面層：只負責畫面，把輸入交給應用邏輯，再把結果顯示出來。

執行：python app.py　　沒有 key 時用假的 AI：python app.py --fake
"""
import sys

import gradio as gr

import service
from ai_client import make_fake_ask, make_groq_ask
from config import APP_TITLE, LEVELS, MAX_INPUT_CHARS

FAKE_REPLY = """Q: 什麼是分層架構？
A: 依職責把程式分成幾層，每層只做自己的事。
Q: 為什麼 AI 函式要從外面傳進來？
A: 這樣才能換成假的 AI，不需要 key 也能測試。
Q: 設定檔放什麼？
A: 各層共用的固定值，不放邏輯。"""

ask = make_fake_ask(FAKE_REPLY) if "--fake" in sys.argv else make_groq_ask()


def on_click(notes, level):
    result = service.make_cards(notes, level, ask)
    cards = [f"**Q{i}. {c['q']}**\n\nA：{c['a']}"
             for i, c in enumerate(result["cards"], start=1)]
    return "\n\n".join([result["message"], *cards])


with gr.Blocks(title=APP_TITLE) as demo:
    gr.Markdown(f"# {APP_TITLE}")
    notes_box = gr.Textbox(label=f"課堂筆記（{MAX_INPUT_CHARS} 字以內）", lines=8,
                           placeholder="把上課筆記貼在這裡")
    level_box = gr.Dropdown(choices=LEVELS, value=LEVELS[0], label="難度")
    button = gr.Button("產生卡片")
    output = gr.Markdown()
    button.click(on_click, inputs=[notes_box, level_box], outputs=output)

if __name__ == "__main__":
    demo.launch()
