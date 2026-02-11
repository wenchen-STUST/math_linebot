# 🚀 Math Line Bot - GitHub 推送指南

## 📋 步驟 1: 建立GitHub Repository

1. 打開瀏覽器，訪問：https://github.com/wenchen-STUST
2. 點擊 "New" 或 "+" 按鈕創建新repository
3. Repository名稱：`math_linebot`
4. 描述：`現代化數學LINE Bot - Django 5.2 + AI整合`
5. 選擇 "Public" 或 "Private"
6. **不要**勾選 "Initialize this repository with a README"（因為我們已經有了）
7. 點擊 "Create repository"

## 📋 步驟 2: 推送到GitHub

在你的命令提示字元中執行以下指令：

```bash
# 進入專案目錄
cd D:\math_linebot

# 推送到GitHub
git push -u origin main
```

如果需要輸入GitHub帳號密碼：
- Username: `wenchen-STUST`
- Password: 使用你的 **Personal Access Token**（不是GitHub密碼）

## 🔑 取得Personal Access Token

如果還沒有Personal Access Token：

1. 登入GitHub
2. 點擊右上頭像 → Settings
3. 左側選單 → Developer settings
4. Personal access tokens → Tokens (classic)
5. 點擊 "Generate new token"
6. 給它一個名稱（如：math-line-bot）
7. 選擇權限：勾選 `repo`
8. 點擊 "Generate token"
9. **複製token**（只顯示一次）

## 📋 步驟 3: 驗證推送成功

完成後，你可以在以下網址查看你的專案：
https://github.com/wenchen-STUST/math_linebot

## 🎯 專案特色

這個 `math_linebot` 專案包含：

### ✅ 已完成功能
- 🏗️ **現代化Django架構** - Django 5.2 + DRF
- 🤖 **LINE Bot核心** - Webhook處理、訊息路由
- 📊 **管理後台** - Bootstrap界面、CRUD操作
- 🔒 **安全配置** - 環境變數、CORS保護
- 🐳 **Docker支援** - 一鍵部署配置
- 📚 **完整文檔** - README + 快速開始指南

### 🤖 AI 整合能力
- 🧠 **Ollama LLM** - 本地AI模型支援
- 🔍 **ChromaDB向量搜尋** - RAG功能
- 📷 **OCR辨識** - 數學公式識別
- 🎤 **語音轉文字** - Whisper支援

### 📱 LINE Bot 功能
- 💬 **文字對話** - 智能回覆系統
- 🖼️ **圖片處理** - OCR數學題目辨識
- 🎤 **語音輸入** - 語音轉文字對話
- 📚 **答案庫** - 關鍵字匹配系統

## 🚀 快速開始

1. **Clone專案**：
   ```bash
   git clone https://github.com/wenchen-STUST/math_linebot.git
   cd math_linebot
   ```

2. **環境設定**：
   ```bash
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **資料庫設定**：
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```

4. **啟動服務**：
   ```bash
   python manage.py runserver
   ```

## 📞 需要幫助？

推送過程中遇到問題請告訴我，我可以協助解決！