# NewStart 20.0｜AI 助手小光

網站預定網址：https://allen818092.github.io/NewStart_e/

## GitHub Pages 使用模式

此網站在 GitHub Pages 使用「體驗模式」：技能分析採規則式比對，小光依網站資料回答。頁面會顯示目前模式。

GitHub Pages 提供靜態網站，無法執行本專案的 Python API。Claude 與 Gemini 的實際 AI 連線尚未啟用，需要另外部署伺服器並在伺服器端設定金鑰。

## 檔案

- index.html：使用者提供的完整 20.0 網頁，圖片與既有媒體已內含。
- ai-server/：Claude 伺服器原始碼與設定說明，已支援尋找根目錄 index.html。
- ai-chat-gemini/：小光 Gemini 伺服器原始碼與設定說明。
- ns-chat-config.json：目前 chat_api 留空，未設定外部聊天伺服器。
- .nojekyll：GitHub Pages 直接提供網站檔案。

請勿提交 .env、任何 API 金鑰或私人憑證。公開檔案只包含環境設定範例。

## 發布

GitHub Pages 使用 main 分支的根目錄。此專案獨立使用 NewStart_e，不修改原有 NewStart、NewStar2.0 與南山網站。
