# LINE Bot Clean Project

一個現代化的 Django LINE Bot 專案，具備完整的 AI 功能和管理介面。

## 🚀 專案特色

- **現代化架構**: Django 5.2 + DRF + Celery
- **AI 整合**: Ollama + ChromaDB + OCR
- **多模態支援**: 文字、圖片、語音處理
- **完整後台**: 管理對話、答案、檔案
- **RESTful API**: 完整的 API 介面
- **Docker 支援**: 一鍵部署

## 📁 專案結構

```
linebot_project_clean/
├── config/           # Django 設定
├── bot/              # LINE Bot 核心功能
│   ├── services/     # AI 服務
│   └── models.py     # 資料模型
├── dashboard/        # 後台管理介面
├── api/              # REST API
├── templates/        # HTML 樣板
├── static/          # 靜態檔案
├── media/           # 上傳檔案
└── logs/            # 日誌檔案
```

## 🛠️ 安裝步驟

### 1. 建立虛擬環境
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

### 2. 安裝依賴
```bash
pip install -r requirements.txt
```

### 3. 環境設定
```bash
cp .env.example .env
# 編輯 .env 檔案，填入必要的設定
```

### 4. 資料庫遷移
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. 建立管理者
```bash
python manage.py createsuperuser
```

### 6. 啟動服務
```bash
# 啟動 Django 開發伺服器
python manage.py runserver

# 啟動 Celery Worker (另一個終端)
celery -A config worker -l info
```

## 🐳 Docker 部署

```bash
# 啟動所有服務
docker-compose up -d

# 查看日誌
docker-compose logs -f

# 停止服務
docker-compose down
```

## 📡 API 端點

### 對話 API
- `POST /api/chat/` - 發送訊息
- `GET /api/search/?q=keyword` - 搜尋答案
- `GET /api/stats/` - 系統統計

### 管理 API
- `GET /api/users/` - 使用者列表
- `GET /api/conversations/` - 對話紀錄
- `GET /api/answers/` - 答案管理
- `GET /api/bugs/` - 錯誤回報

## 🔧 設定說明

### 環境變數
```bash
# Django
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# LINE Bot
LINE_CHANNEL_ACCESS_TOKEN=your-line-channel-access-token
LINE_CHANNEL_SECRET=your-line-channel-secret

# AI/ML
OLLAMA_API_URL=http://localhost:11434
CHROMA_DB_PATH=chroma_db

# 資料庫
DB_ENGINE=django.db.backends.sqlite3
DB_NAME=db.sqlite3
```

## 📊 功能特色

### LINE Bot 功能
- ✅ 文字對話
- ✅ 圖片 OCR 辨識
- ✅ 語音轉文字
- ✅ AI 智能回覆
- ✅ 答案庫查詢

### 後台管理
- ✅ 對話紀錄查看
- ✅ 答案庫管理
- ✅ 錯誤回報處理
- ✅ 檔案管理
- ✅ 統計資訊

### AI 整合
- ✅ Ollama LLM
- ✅ ChromaDB 向量搜尋
- ✅ RapidLaTeXOCR
- ✅ Whisper 語音辨識

## 🔄 主要改善

相較於舊版本，這個專案有以下改善：

1. **乾淨的程式碼結構** - 移除重複和無用程式碼
2. **現代化架構** - 使用最新的 Django 5.2 和 DRF
3. **安全性提升** - 移除硬碼機密，使用環境變數
4. **性能優化** - 資料庫查詢優化，移除 N+1 問題
5. **可維護性** - 清晰的分層架構，易於擴展
6. **容器化部署** - 完整的 Docker 支援

## 📝 開發指南

### 新增 AI 功能
在 `bot/services/ai_engines.py` 中新增 AI 引擎。

### 新增 API 端點
在 `api/views.py` 中新增視圖函數。

### 自訂後台
在 `dashboard/` 目錄下新增視圖和樣板。

## 🐛 問題回報

請在 GitHub Issues 中回報問題。

## 📄 授權

MIT License