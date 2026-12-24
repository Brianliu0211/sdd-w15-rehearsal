"""加分 CD：用假的 AI 執行系統，把示範卡片做成靜態網頁 _site/index.html（不需要 key）。"""
import html
import os
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import service                                  # noqa: E402
from ai_client import make_fake_ask             # noqa: E402
from config import APP_TITLE, LEVELS            # noqa: E402

NOTES = "CI 會在每次 push 或 PR 時自動執行測試；CD 會在 main 更新後自動部署。"
FAKE = ("Q: CI 什麼時候會執行？\nA: 每次 push 或發 PR 時。\n\n"
        "Q: CD 什麼時候會部署？\nA: main 更新之後。\n\n"
        "Q: 為什麼測試用假的 AI？\nA: 不需要 key，也不會用掉額度。")

result = service.make_cards(NOTES, LEVELS[0], make_fake_ask(FAKE))
cards = "".join(f"<li><b>{html.escape(c['q'])}</b><br>{html.escape(c['a'])}</li>"
                for c in result["cards"])
sha = os.environ.get("GITHUB_SHA", "local")[:7]
page = f"""<!DOCTYPE html><html lang="zh-Hant"><meta charset="utf-8">
<title>{html.escape(APP_TITLE)}</title>
<body style="font-family:sans-serif;max-width:720px;margin:40px auto">
<h1>{html.escape(APP_TITLE)}</h1>
<p>示範筆記：{html.escape(NOTES)}</p>
<p>{html.escape(result['message'])}</p><ol>{cards}</ol>
<p>難度選項：{html.escape('、'.join(LEVELS))}</p>
<footer>目前版本：{sha}（此頁由 CD 用假的 AI 產生）</footer></body></html>"""
out = pathlib.Path("_site")
out.mkdir(exist_ok=True)
(out / "index.html").write_text(page, encoding="utf-8")
print("已產生 _site/index.html，版本", sha)
