# AI 助手「小光」後端（Gemini 免費 API 版）

網站右下角的「小光」可以回答使用者對分析結果、推薦職業、課程與證照的問題。

| 狀態 | 小光怎麼回答 |
|---|---|
| **沒開這個伺服器**（體驗模式） | 依網站內的資料用規則回答常見問題，不會送出任何資料 |
| **有開這個伺服器並設定金鑰** | 把使用者的分析結果、推薦課程與證照一起交給 Gemini 回答 |

網頁會先遮蔽電話、Email、身分證字號、姓名與地址等個資再送出；對話紀錄只留在使用者的瀏覽器分頁，伺服器不儲存。

## 檔案說明

| 檔案 | 用途 |
|---|---|
| `app.py` | Flask 後端：提供網站、組合系統指示、呼叫 Gemini、處理錯誤 |
| `test_gemini.py` | 測試金鑰和模型名稱是否正確 |
| `.env.example` | 金鑰設定範本 |

原本雛形的假資料（`sample_result.json`、`courses.csv`）已經不需要：量表結果、匹配度、課程與證照都直接取自網站。

## 執行方式

資料夾要放在網頁旁邊：

```
NewStart_20.0_AI助手小光.html
ai-chat-gemini/
ai-server/          ← Claude 版（分析、潤飾、履歷、匯入），可以不開
```

1. 建立虛擬環境並安裝套件
   - Mac：`python3 -m venv .venv`，再 `source .venv/bin/activate`
   - Windows：`py -m venv .venv`，再 `.venv\Scripts\activate`
   - 接著 `pip install -r requirements.txt`
2. 把 `.env.example` 複製成 `.env`，貼上 Google AI Studio 的金鑰。
3. 測試連線：`python test_gemini.py`，看到 AI 回一句招呼語就代表成功。
4. 啟動：`python app.py`，用瀏覽器打開 http://127.0.0.1:5000
   小光的標題下方顯示「AI 已連線（Gemini）」就代表成功。

### 同時使用 Claude 版 ai-server

兩個伺服器可以同時開：

- Claude 版在 http://127.0.0.1:8000
- Gemini 版在 http://127.0.0.1:5000

從 8000 打開網頁時，小光會自動連到 5000（`.env` 的 `ALLOWED_ORIGINS` 預設已允許）。

### 部署到正式網址（GitHub Pages + Render）

完整步驟請看「GitHub 上傳版」資料夾裡的 `部署說明.md`。重點是：

1. 把這個伺服器部署到雲端（上一層的 `render.yaml` 已經寫好 Render 的設定，執行指令是 `gunicorn app:app`）。
2. 在雲端主機的環境變數設定 `GEMINI_API_KEY`，並把網站網址（例如 `https://你的帳號.github.io`）填進 `ALLOWED_ORIGINS`。
3. 在網頁旁邊的 `ns-chat-config.json` 填入伺服器網址：

   ```json
   { "chat_api": "https://你的小光伺服器.onrender.com" }
   ```

   （也可以改在網頁 `<head>` 加上 `<meta name="ns-chat-api" content="伺服器網址">`。）

部署到雲端時要設定 `TRUST_PROXY=1`，「每個 IP 每分鐘最多幾次」的限制才會用使用者真正的 IP 計算。

## 注意事項

- `.env` 有你的金鑰，**不要上傳到 GitHub，也不要放進要分享的壓縮檔**。
- 免費層的資料可能會被 Google 用來改進產品，所以網頁會先遮蔽個資。測試時也不要輸入真實個資。
- 免費額度用完時，小光會顯示「請稍後再試」，並改用網站資料回答。
- 每個 IP 每分鐘最多 20 次提問，可以用 `CHAT_RATE_LIMIT` 調整。
