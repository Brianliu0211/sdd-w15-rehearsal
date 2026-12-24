"""AI 呼叫層：把一段指令送給 AI，拿回一段文字。

只有這個檔案會用到 groq。不檢查輸入、不組畫面。
真的 AI 和假的 AI 都是「給指令、回文字」的函式，可以互換。
"""
import os

from config import MODEL


def make_groq_ask(model=MODEL):
    """真的 AI。呼叫的當下才讀 key，沒有 key 或連線失敗都丟出錯誤，由應用邏輯處理。"""
    def ask(prompt):
        from dotenv import load_dotenv
        from groq import Groq

        load_dotenv()
        key = os.environ.get("GROQ_API_KEY")
        if not key:
            raise RuntimeError("找不到 GROQ_API_KEY，請建立 .env")
        response = Groq(api_key=key, timeout=30).chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0,
        )
        return response.choices[0].message.content or ""
    return ask


def make_fake_ask(reply):
    """假的 AI：不連網、不需要 key，不論收到什麼都回傳 reply。"""
    def ask(prompt):
        return reply
    return ask
