# NewStart 19.0｜如何啟用真正的 AI

網頁本身是一個 HTML 檔，**直接雙擊打開就能使用「體驗模式」**：

| 功能 | 體驗模式（沒有後端） | AI 模式（啟動 `app.py` 並設定金鑰） |
|---|---|---|
| 技能行李箱分析 | 關鍵字比對＋內建職業資料（規則式） | Claude 依你的文字分析 |
| 經歷「潤飾」 | 依句型重新排列＋補充建議（**不是 AI 改寫**） | Claude 改寫成適合轉職的段落 |
| 撰寫履歷／自傳 | 套用範本組合（**不是 AI 撰寫**） | Claude 撰寫履歷與自傳草稿 |
| 匯入履歷 | 關鍵字與日期格式擷取，支援 .docx／.txt／貼上文字（**不是 AI 分析**） | Claude 讀履歷後填表，另支援 PDF |
| AI 助手小光（右下角對話） | 依網站資料用規則回答常見問題 | 由另一個資料夾 `ai-chat-gemini`（Gemini）回答，設定方式見該資料夾的 README |

匯入履歷時，姓名、電話、Email、身分證字號與地址會先在瀏覽器端遮蔽再送出；上傳 PDF 時無法事先遮蔽，伺服器會要求 Claude 不輸出個資。

網頁會清楚標示目前是「體驗模式」還是「AI」，不會把規則式結果說成 AI。

## 為什麼需要後端？

呼叫 AI 需要 API 金鑰。**金鑰絕對不能寫進 HTML**，否則任何人打開網頁原始碼都能拿走並盜用。
所以由 `app.py` 這個小伺服器保管金鑰：網頁把資料送到 `/api/...`，伺服器再去問 Claude。

## 在自己電腦上啟用（約 5 分鐘）

1. 安裝 Python 3.10 以上。
2. 在 `ai-server` 資料夾開啟 PowerShell，安裝套件：
   ```powershell
   pip install -r requirements.txt
   ```
3. 到 Claude Console（https://platform.claude.com）建立 API 金鑰，設定成環境變數：
   ```powershell
   $env:ANTHROPIC_API_KEY="你的金鑰"
   ```
   （若已用 `ant auth login` 登入 Claude Console，可改設 `$env:NEWSTART_ASSUME_AI="1"`。）
4. 啟動：
   ```powershell
   python app.py
   ```
5. 用瀏覽器打開 **http://127.0.0.1:8000**。右上角出現「● 已設定 AI 連線」就成功了。

`app.py` 會自動找上一層資料夾的 `NewStart*.html`，也可以指定：`python app.py 網頁路徑.html`。

## 部署到網路上（給評審或使用者用）

任何能跑 Python 的主機都可以（例如 Render、Railway、Fly.io 或學校伺服器）：

- 啟動指令：`python ai-server/app.py`
- 環境變數：`ANTHROPIC_API_KEY`（在主機後台設定，不要放進程式碼）、`HOST=0.0.0.0`、`PORT`（依主機規定）
- 選用設定：`NEWSTART_MODEL`（預設 `claude-opus-5-5`）、`NEWSTART_RATE_LIMIT`（每個 IP 每 10 分鐘最多幾次 AI 請求，預設 30）

## 隱私與安全設計

- 網頁不收集姓名、電話、身分證；履歷上的姓名與聯絡方式由使用者自己填寫。
- 伺服器不記錄使用者輸入的內容，只記錄路徑與狀態碼。
- 每個請求都有長度上限與次數限制，避免被濫用、產生意外費用。
- AI 被要求「只能使用使用者提供的事實」，缺少的資訊會用「（可補充：…）」提示，不會自己編造經歷、數字或證照。
- 推薦課程與證照只會寫成「規劃進修／準備報考」，不會寫成已取得。
- AI 無法連線、金鑰錯誤或忙碌時，網頁會自動退回體驗模式，不會壞掉。

## 費用參考

每次分析、潤飾、撰寫或匯入履歷都是一次 Claude API 呼叫，依使用的字數計費（價格見 Claude 官方定價頁）。
展示或比賽期間建議在 Claude Console 設定每月花費上限。
