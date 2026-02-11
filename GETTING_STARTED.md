# 🚀 LINE Bot 專案快速開始指南

恭喜！你的全新 LINE Bot 專案已經成功建立並運行。

## 📍 當前狀態
- ✅ Django 專案已成功建立
- ✅ 資料庫已遷移完成
- ✅ 超級使用者已建立 (`admin`/`admin123`)
- ✅ 開發伺服器已啟動在 `http://127.0.0.1:8001`

## 🎯 下一步

### 1. 訪問管理後台
打開瀏覽器，訪問：`http://127.0.0.1:8001/admin/`
- 使用者名：`admin`
- 密碼：`admin123`

### 2. 配置 LINE Bot
編輯 `.env` 檔案，加入你的 LINE Bot 資訊：
```bash
LINE_CHANNEL_ACCESS_TOKEN=你的LINE_CHANNEL_ACCESS_TOKEN
LINE_CHANNEL_SECRET=你的LINE_CHANNEL_SECRET
```

### 3. (可選) 安裝 AI 依賴
如果你想使用 AI 功能，需要安裝額外套件：
```bash
pip install torch transformers sentence-transformers chromadb langchain ollama
```

### 4. (可選) 啟動 Ollama
如果要用 Ollama AI：
```bash
# 安裝 Ollama
ollama pull llama3

# 啟動 Ollama 服務
ollama serve
```

## 🌐 重要網址

- **管理後台**: http://127.0.0.1:8001/admin/
- **後台儀表板**: http://127.0.0.1:8001/dashboard/
- **LINE Bot Webhook**: http://127.0.0.1:8001/bot/webhook/

## 📱 LINE Bot 設定

1. 登入 [LINE Developers Console](https://developers.line.biz/)
2. 創建新的 Channel (Messaging API)
3. 設定 Webhook URL: `你的域名/bot/webhook/`
4. 更新 `.env` 檔案中的 Channel Access Token 和 Secret

## 🔧 常用指令

```bash
# 啟動伺服器
python manage.py runserver 127.0.0.1:8001

# 建立新的遷移
python manage.py makemigrations

# 套用遷移
python manage.py migrate

# 創建超級使用者
python manage.py createsuperuser

# 啟動 Django Shell
python manage.py shell
```

## 🛠️ 專案結構說明

```
linebot_project_clean/
├── bot/                 # LINE Bot 核心功能
│   ├── models.py        # 資料模型 (使用者、對話、答案等)
│   ├── views.py         # LINE Bot 視圖邏輯
│   └── services/        # AI 服務層
├── dashboard/           # 後台管理介面
│   ├── views.py         # 管理介面視圖
│   └── templates/       # HTML 模板
├── config/             # Django 設定
├── templates/          # 基礎模板
├── media/             # 上傳檔案
└── static/            # 靜態檔案
```

## 🎨 主要功能

### 🤖 LINE Bot 功能
- ✅ 文字對話處理
- ✅ 用戶管理
- ✅ 對話記錄
- 🔄 圖片/語音處理 (需要 AI 依賴)

### 📊 管理後台
- ✅ 對話記錄查看
- ✅ 用戶管理
- ✅ 答案庫管理
- ✅ 錯誤回報處理

### 🔌 API 功能 (開發中)
- 🔄 REST API 介面
- 🔄 對話 API
- 🔄 搜尋 API

## 🔒 安全提示

1. **生產環境**：記得設定 `DEBUG=False`
2. **SECRET_KEY**：使用強密碼，不要洩漏
3. **LINE Tokens**：妥善保管，不要提交到 Git

## 🐳 Docker 部署 (可選)

```bash
# 一鍵部署
docker-compose up -d

# 查看日誌
docker-compose logs -f

# 停止服務
docker-compose down
```

## 📞 需要幫助？

如果遇到問題，檢查：
1. Python 虛擬環境是否啟動
2. 依賴是否正確安裝
3. `.env` 檔案設定是否正確
4. Django 日誌檢查錯誤信息

---

🎉 **恭喜！你的 LINE Bot 專案已經準備就緒！**