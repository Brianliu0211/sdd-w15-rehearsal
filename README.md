# AI 讀書卡片產生器

貼上一段課堂筆記、選擇難度，系統會請 AI 產生 3 張問答複習卡片。

## 執行

1. `pip install -r requirements.txt`
2. 複製 `.env.example` 成 `.env`，填入自己的 Groq key（`.env` 不可以 commit）
3. `python app.py`，沒有 key 時用 `python app.py --fake`

## 測試

`python -m pytest -q`（使用假的 AI，不需要 key）

## 分層

| 檔案 | 職責 |
|---|---|
| `app.py` | 介面 |
| `service.py` | 應用邏輯 |
| `ai_client.py` | AI 呼叫（真的 Groq 與假的 AI） |
| `config.py` | 設定 |

## 分工表

| 成員編號 | 姓名 | 學號 | GitHub 帳號 |
|---|---|---|---|
| 1 | 劉柏岑 | 411220358 | Brianliu0211 |

> **單人完成說明**：本組由劉柏岑一人完成，依老師課堂說明同時擔任組長與所有組員。分支名稱的 A、B、C 代表三個分工角色；GitHub 不能核准自己的 PR，所以 main 保護規則的核准人數設為 0。

| 角色 | 負責的檔案 |
|---|---|
| A | `app.py`、`tests/test_member_a.py` |
| B | `service.py`、`tests/test_member_b.py` |
| C | `ai_client.py`、`tests/test_member_c.py` |

## 示範網站

main 更新且測試通過後，自動部署到 https://brianliu0211.github.io/sdd-w15-rehearsal/ （用假的 AI 產生示範卡片）。
