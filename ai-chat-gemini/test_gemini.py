"""先用這個檔案確認金鑰和模型名稱正確：python test_gemini.py"""

import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai

load_dotenv(Path(__file__).parent / ".env")
model = os.getenv("GEMINI_MODEL", "gemini-3-flash-preview")

client = genai.Client()
response = client.models.generate_content(
    model=model,
    contents="請用一句台灣繁體中文跟我打招呼。",
)
print(f"模型：{model}")
print(response.text)
