# ConvoCore

Gen AI 自動回覆平台後端系統

[![Built with Cookiecutter Django](https://img.shields.io/badge/built%20with-Cookiecutter%20Django-ff69b4.svg?logo=cookiecutter)](https://github.com/cookiecutter/cookiecutter-django/)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![CI](https://github.com/shaoqian-dev/ConvoCore/actions/workflows/ci.yml/badge.svg)](https://github.com/shaoqian-dev/ConvoCore/actions/workflows/ci.yml)

## 專案說明

ConvoCore 是一個生成式 AI 自動回覆平台後端系統，
核心功能在於透過 AI 自動回覆使用者的查詢，
並根據不同場景（客服、知識管理等）使用不同的預設設定與處理邏輯。

### 核心功能

- 對話管理：儲存並管理用戶會話歷史
- AI 自動回覆：非同步呼叫 AI API 產生回覆（Celery）
- 場景管理：根據不同場景選擇對應的 AI 模型與路由策略
- 多 AI 模型路由：支援權重、優先順序、固定三種路由策略
- 權限管理：Module + Action 交叉產生細緻的系統權限
- 全文搜尋：pg_trgm Trigram 相似度搜尋，支援中文模糊搜尋

### 技術架構

- 後端框架：Django 6.0 + Django REST Framework
- 資料庫：PostgreSQL（含 pg_trgm extension）
- 非同步任務：Celery + Redis
- 認證：JWT（djangorestframework-simplejwt）
- API 文件：drf-spectacular（Swagger UI）
- 容器化：Docker + docker-compose

### 進階功能實作狀態

| 功能 | 狀態 |
|------|------|
| 多 AI 模型支援（Strategy Pattern + 路由機制） | ✓ 已實作 |
| 全文搜尋（pg_trgm Trigram 搜尋） | ✓ 已實作 |

### 相關文件

- [系統設計說明](docs/DESIGN.md)
- [優化項目清單](docs/ROADMAP.md)

### API 文件

啟動服務後，可至以下網址查看 API 文件：

- Swagger UI：http://localhost:8000/api/docs/
- Schema：http://localhost:8000/api/schema/

---

## 環境建置

### 前置需求

- [Conda](https://docs.conda.io/en/latest/)
- [Docker Desktop](https://www.docker.com/products/docker-desktop/)
- [VS Code](https://code.visualstudio.com/)

### 1. 建立 Conda 虛擬環境

```bash
# 建立虛擬環境
conda create -p ./venv/maiagent python=3.14

# 進入虛擬環境
conda activate ./venv/maiagent

# 退出虛擬環境
conda deactivate
```

### 2. 安裝套件

```bash
uv sync
```

### 3. 設定環境變數

在 `.envs/.local/` 目錄下建立以下兩個檔案：

**`.envs/.local/.django`**
```
USE_DOCKER=yes
IPYTHONDIR=/app/.ipython
REDIS_URL=redis://redis:6379/0
CELERY_FLOWER_USER=debug
CELERY_FLOWER_PASSWORD=debug
```

**`.envs/.local/.postgres`**
```
POSTGRES_HOST=postgres
POSTGRES_PORT=5432
POSTGRES_DB=maiagent
POSTGRES_USER=<your_user>
POSTGRES_PASSWORD=<your_password>
DATABASE_URL=postgres://<your_user>:<your_password>@postgres:5432/maiagent
```

### 4. 啟動 Docker 服務

```bash
docker compose -f docker-compose.local.yml up -d
```

### 5. 套用資料庫 Migration

```bash
docker compose -f docker-compose.local.yml exec django python manage.py migrate
```

### 6. 載入基礎資料

```bash
docker compose -f docker-compose.local.yml exec django python manage.py loaddata maiagent/fixtures/initial_data.json
```

### 7. 建立管理員帳號

```bash
docker compose -f docker-compose.local.yml exec django python manage.py createsuperuser
```

---

## 開發指令

### 執行測試

```bash
docker compose -f docker-compose.local.yml exec django pytest
```

### 執行 Linter

```bash
docker compose -f docker-compose.local.yml exec django ruff check .
```

### 自動修正 Linter 問題

```bash
docker compose -f docker-compose.local.yml exec django ruff check . --fix
```

### 建立 Migration

```bash
docker compose -f docker-compose.local.yml exec django python manage.py makemigrations
```

### 建立 Django App

```bash
# 建立 App 目錄
docker compose -f docker-compose.local.yml exec django python manage.py startapp <app_name> maiagent/<app_name>

# 刪除預設測試檔案
docker compose -f docker-compose.local.yml exec django rm maiagent/<app_name>/tests.py

# 建立測試目錄
docker compose -f docker-compose.local.yml exec django mkdir maiagent/<app_name>/tests
docker compose -f docker-compose.local.yml exec django touch maiagent/<app_name>/tests/__init__.py
docker compose -f docker-compose.local.yml exec django touch maiagent/<app_name>/tests/test_models.py
```

建立完成後，至 `config/settings/base.py` 將新的 App 加入 `LOCAL_APPS`。

### Celery 監控介面（Flower）

```
http://localhost:5555
```

### Email 測試（Mailpit）

```
http://localhost:8025
```

---

## uv 套件管理

```bash
# 安裝所有依賴
uv sync

# 新增套件
uv add <套件名稱>

# 只更新 lock 檔案（不安裝）
uv lock
```

---

## 專案架構

```
maiagent/
├── core/           → 共用基礎模組（Enum 類資料表、抽象基底類別）
├── permissions/    → 權限系統（Module、Action、Permission、Role、UserGroup）
├── users/          → 使用者管理（User、UserToken）
├── ai_modules/     → AI 模型管理（AIModule、Scene、SceneAIModule、Strategy Pattern）
├── conversations/  → 對話管理（Conversation、Message、Celery Task、搜尋 API）
└── audit/          → 審計日誌（ModifyLog、EventLog）
```

### AI 模型路由策略

系統支援三種路由策略，由 `Scene.routing_strategy` 控制：

| 策略 | 說明 |
|------|------|
| `weight` | 根據權重隨機選擇 AI 模型 |
| `priority` | 依優先順序選擇，失敗則降級 |
| `fixed` | 固定使用預設模型 |

### 新增 AI 模型

在 `maiagent/ai_modules/strategies/` 目錄下新增 Strategy 類別：

```python
from .base import BaseAIStrategy

class MyAIStrategy(BaseAIStrategy):
    def generate(self, prompt: str) -> str:
        # 實作呼叫 AI API 的邏輯
        ...
```

並在 `maiagent/ai_modules/strategies/__init__.py` 的 `STRATEGY_MAP` 加入對應的 code：

```python
STRATEGY_MAP = {
    "mock": MockStrategy,
    "my-ai": MyAIStrategy,  # 新增這行
}
```

### 全文搜尋

使用 PostgreSQL pg_trgm Trigram 相似度搜尋：

```
GET /api/conversations/search/?q=關鍵字
```

- 支援中文模糊搜尋
- 相似度門檻 0.1（可調整）
- 強制過濾，只搜尋自己的對話記錄
- GIN 索引確保大資料量時效能穩定

---

## 待優化項目

詳細說明請參考 [docs/ROADMAP.md](docs/ROADMAP.md) 或 [GitHub Issues](https://github.com/RLwood0929/ConvoCore/issues)。

| 項目 | 優先度 |
|------|--------|
| JWT 黑名單機制與權限驗證策略 | High |
| Django Admin 細緻權限控制 | Medium |
| 硬刪除 API 權限控制 | Medium |
| WebSocket 即時推送 | Medium |
| 關鍵字索引優化（Elasticsearch） | Low |
| PUT endpoint 實作 | Low |
| Conversation name 自動產生優化 | Low |
| 多租戶資料隔離 | Low |

---

## Settings

Moved to [settings](https://cookiecutter-django.readthedocs.io/en/latest/1-getting-started/settings.html).

## Deployment

See detailed [cookiecutter-django Docker documentation](https://cookiecutter-django.readthedocs.io/en/latest/3-deployment/deployment-with-docker.html).
