# ConvoCore 系統設計說明

## 目錄

1. [架構規劃](#1-架構規劃)
2. [資料模型設計](#2-資料模型設計)
3. [業務邏輯實現](#3-業務邏輯實現)
4. [可擴充性設計](#4-可擴充性設計)
5. [安全性與效能](#5-安全性與效能)
6. [開發文化](#6-開發文化)

---

## 1. 架構規劃

### 1.1 技術選型

| 元件 | 技術 | 選擇理由 |
|------|------|----------|
| 主框架 | Django 6.0 + DRF | 成熟生態、內建 Admin、ORM 強大 |
| 資料庫 | PostgreSQL | 支援 JSON 欄位、全文搜尋、穩定可靠 |
| 非同步任務 | Celery + Redis | Django 生態最成熟的非同步方案 |
| 認證 | JWT (simplejwt) | 無狀態、前後端分離友好 |
| API 文件 | drf-spectacular | 自動產生 OpenAPI 3.0 規格 |
| 容器化 | Docker + docker-compose | 環境一致性、部署方便 |
| 全文搜尋 | PostgreSQL pg_trgm | 支援中文模糊搜尋、不需要額外服務 |

### 1.2 DDD 模組劃分

依照領域驅動設計（DDD）將系統拆分為以下模組：

```
maiagent/
├── core/           → 共用基礎模組
│   ├── 抽象基底類別（BaseEnumModel、BaseSoftDeleteEnumModel）
│   └── 共用 Enum 表（AccountStatus、ConversationStatus 等 8 張）
│
├── permissions/    → 權限領域
│   ├── Module、Action、Permission（細緻權限）
│   ├── Role、RolePermission（角色綁定）
│   └── UserGroup、UserGroupRole、UserGroupMembership（群組管理）
│
├── users/          → 使用者領域
│   ├── User（擴充 AbstractUser）
│   └── UserToken（登入紀錄）
│
├── ai_modules/     → AI 模型領域
│   ├── AIModule（AI 模型設定）
│   ├── Scene（場景設定）
│   ├── SceneAIModule（場景與模型的關聯）
│   └── strategies/（Strategy Pattern 實作）
│
├── conversations/  → 對話領域
│   ├── Conversation（對話會話）
│   ├── Message（單則訊息，含全文搜尋索引）
│   └── tasks.py（Celery 非同步任務）
│
└── audit/          → 審計領域
    ├── ModifyLog（異動日誌）
    └── EventLog（系統事件日誌）
```

### 1.3 硬體架構

```
┌─────────────────────────────────────────┐
│              Docker Compose             │
│                                         │
│  ┌──────────────────────────────────┐   │
│  │        Django (DRF)              │   │
│  │  - Conversation API              │   │
│  │  - JWT 認證                      │   │
│  │  - Swagger UI                    │   │
│  └──────────┬───────────────────────┘   │
│             │                           │
│   ┌─────────┼──────────┐               │
│   ▼         ▼          ▼               │
│ ┌──────┐ ┌──────┐ ┌────────┐          │
│ │  PG  │ │Redis │ │Celery  │          │
│ │      │ │      │ │Worker  │          │
│ └──────┘ └──────┘ └────────┘          │
└─────────────────────────────────────────┘
```

---

## 2. 資料模型設計

### 2.1 設計原則

- **有擴充可能的欄位一律獨立成表**：避免日後改 code 才能新增選項
- **共用欄位抽象成基底類別**：`BaseEnumModel`、`BaseSoftDeleteEnumModel`
- **軟刪除機制**：保留資料可追蹤性，硬刪除需要更高權限
- **審計欄位**：所有表加入 `created_at`、`updated_at`

### 2.2 抽象基底類別

```python
# 所有 Enum 類資料表的共用欄位
class BaseEnumModel(models.Model):
    name        # 顯示名稱
    code        # 識別代碼（唯一）
    description # 說明（選填）
    created_at
    updated_at
    class Meta:
        abstract = True

# 需要軟刪除的表繼承此基底
class BaseSoftDeleteEnumModel(BaseEnumModel):
    is_active   # 是否啟用
    is_deleted  # 是否軟刪除
    deleted_at  # 刪除時間
    class Meta:
        abstract = True
```

### 2.3 核心資料模型關係

```
User ──(多對多)──▶ UserGroup ──(多對多)──▶ Role ──(多對多)──▶ Permission
                                                               ├── Module
                                                               └── Action

Scene ──(多對多)──▶ AIModule
        （透過 SceneAIModule，含 weight、priority）

Conversation ──▶ User
             ──▶ Scene
             ──▶ ConversationStatus

Message ──▶ Conversation
        ──▶ MessageRole
        ──▶ AIModule（選填，記錄是哪個模型回覆的）
        ──▶ Message（自身關聯，記錄前一則訊息）
        └── GIN 索引（pg_trgm，支援全文搜尋）
```

### 2.4 權限鏈設計

採用 RBAC（Role-Based Access Control）三層架構：

```
User → UserGroup → Role → Permission（Module + Action）
```

**設計考量：**
- 不讓 User 直接綁定 Permission，保持彈性
- Role 可以被多個 UserGroup 共用
- Permission 由 Module + Action 交叉產生，新增模組或動作時自動擴充

---

## 3. 業務邏輯實現

### 3.1 AI 自動回覆流程

```
使用者送出訊息
    │
    ▼
POST /api/conversations/{id}/messages/
    │
    ▼
建立 Message（role=user）
    │
    ▼
觸發 Celery Task：generate_ai_response.delay(conversation_id, message_id)
    │
    ▼
立即回傳 202 Accepted（不等待 AI 回覆）

背景執行：
    ▼
Celery Worker 接收任務
    │
    ▼
根據 Scene 的 routing_strategy 選擇 AIModule
    │
    ▼
呼叫對應的 AI Strategy（MockStrategy / OpenAIStrategy / ...）
    │
    ▼
建立 Message（role=assistant，含 ai_responded_at）
    │
    ▼
更新 Conversation status → completed
    │
    ▼
寫入 EventLog
```

### 3.2 前端 Polling 查詢流程

```
前端每隔 3 秒：
GET /api/conversations/{id}/messages/{mid}/

回應：
# AI 還在處理
{ "ai_responded_at": null, "status": "processing" }

# AI 回覆完成
{ "ai_responded_at": "2024-01-01T00:00:00Z", "status": "completed" }
```

### 3.3 全文搜尋流程

```
GET /api/conversations/search/?q=退款

Django 產生 SQL：
SELECT *, similarity(content, '退款') AS sim
FROM message
WHERE conversation__user = request.user
  AND similarity(content, '退款') > 0.1
ORDER BY sim DESC

PostgreSQL pg_trgm 計算：
└── 把「退款」切成 trigram：{退款}
└── 比對資料庫每筆 content 的 trigram 重疊程度
└── 回傳相似度 > 0.1 的結果，按相似度排序

回傳：
[
  { "content": "我想要申請退款", "similarity": 0.8 },
  { "content": "退款流程說明", "similarity": 0.6 }
]
```

### 3.4 API 設計考量

| 考量點 | 實作方式 |
|--------|----------|
| 安全性 | JWT 認證、強制過濾（使用者只能看自己的對話） |
| 效能 | GIN 索引加速全文搜尋、Celery 非同步處理 AI 呼叫 |
| 語意清晰 | RESTful 設計，資源導向 URL |
| 版本控制 | /api/v1/ 前綴，方便未來升版 |
| 軟硬刪除 | DELETE 軟刪除，DELETE /hard/ 硬刪除（需更高權限） |

---

## 4. 可擴充性設計

### 4.1 Strategy Pattern（AI 模型擴充）

新增 AI 模型只需要兩個步驟：

```python
# 步驟一：新增 Strategy 類別
class OpenAIStrategy(BaseAIStrategy):
    def generate(self, prompt: str) -> str:
        # 呼叫 OpenAI API
        response = openai.chat.completions.create(...)
        return response.choices[0].message.content

# 步驟二：在 STRATEGY_MAP 加入對應的 code
STRATEGY_MAP = {
    "mock": MockStrategy,
    "gpt-4": OpenAIStrategy,  # 新增這行
}
```

不需要修改任何業務邏輯程式碼，完全符合開放封閉原則。

### 4.2 多 AI 模型路由機制

透過 `SceneAIModule` 中介表，每個場景可綁定多個 AI 模型：

| 策略 | 說明 | 適用情境 |
|------|------|----------|
| `weight` | 根據相對權重隨機選擇 | A/B Testing、負載分散 |
| `priority` | 依優先順序，失敗則降級 | 主備備援機制 |
| `fixed` | 固定使用預設模型 | 穩定環境、特定場景 |

管理人員可在 Django Admin 動態調整，**不需要改程式碼或重新部署**。

### 4.3 Enum 表擴充機制

所有狀態、類型、角色等選項都獨立成資料表：

```
AccountStatus       → 帳號狀態
ConversationStatus  → 對話狀態（pending/processing/completed/failed）
MessageRole         → 訊息角色（user/assistant/system...）
RoutingStrategy     → 路由策略
EventSource         → 事件來源
...共 8 張 Enum 表
```

管理人員可以在 Django Admin 動態新增選項，不需要改程式碼。

---

## 5. 安全性與效能

### 5.1 認證與授權

```
JWT 認證流程：
POST /api/auth/token/  →  取得 access_token（30分鐘）+ refresh_token（7天）
每個 API 請求帶 Authorization: Bearer <token>

權限驗證策略（待實作，見 TICKETS.md TICKET-001）：
登入時計算完整權限清單 → 寫入 JWT payload
後續請求直接解析 JWT，不需要查詢資料庫
```

### 5.2 資料安全

- **環境變數管理**：API Key 存放於環境變數，資料庫只存環境變數名稱
- **軟刪除**：資料不直接刪除，保留審計追蹤
- **強制過濾**：API 層強制限制使用者只能存取自己的資料
- **EventLog**：所有 Celery Task 的執行過程都寫入日誌

### 5.3 效能考量

- **非同步任務**：AI API 呼叫透過 Celery 非同步處理，不阻塞 API 回應
- **GIN 索引**：Message.content 欄位建立 pg_trgm GIN 索引，全文搜尋效能穩定
- **select_related**：搜尋 API 使用 `select_related` 減少 N+1 查詢問題
- **Redis 快取**：作為 Celery Broker，可延伸用於 API 回應快取

---

## 6. 開發文化

本專案遵循以下開發原則：

| 原則 | 實踐方式 |
|------|----------|
| 敏捷開發 | 功能拆小，每個 PR 範圍聚焦 |
| TDD | 先寫測試（Red）→ 寫實作（Green）→ 重構（Refactor） |
| DDD | 以業務概念劃分模組，不以技術層劃分 |
| RESTful API | 資源導向設計，正確使用 HTTP 動詞 |
| Clean Code | 命名清楚、函式單一職責、避免魔法數字 |
| DevOps | GitHub Actions CI、Docker 統一環境 |
| Unit Test | 274 個測試案例，涵蓋 model、API、Admin、Celery Task |

### 多人協作流程

```
開新 branch → 開發 → commit → push → 開 PR → Review → Merge
```

- 全程在 VS Code 內完成（GitHub Pull Requests 擴充套件）
- Commit message 遵守 Conventional Commits 規範
- 每個 PR 範圍聚焦，包含對應的測試
