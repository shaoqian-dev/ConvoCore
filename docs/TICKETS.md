# MaiAgent 優化項目清單

本文件列出因測驗時間有限，尚未實作的優化項目。
完整 Issue 追蹤請至 [GitHub Issues](https://github.com/RLwood0929/MaiAgent/issues)。

---

## TICKET-001：JWT 黑名單機制與權限驗證策略

**優先度：High**

### 背景
目前使用者登出後 token 仍然有效直到自然過期，存在安全性風險。
權限驗證目前尚未實作，API 只有基本的 `IsAuthenticated` 檢查。

### 目標
1. 實作 JWT 黑名單機制，登出時將 token 加入 Redis 黑名單
2. 實作登入時計算完整權限清單，寫入 JWT payload
3. 當管理員異動角色權限時，批次將受影響使用者的 token 加入黑名單，強制重新登入

### 設計說明
```
使用者登入
└── 計算完整權限清單（User → UserGroup → Role → Permission）
└── 寫入 JWT payload

每次 API 請求
└── 解析 JWT payload 取得權限清單
└── 不需要查詢資料庫

管理員異動 RolePermission
└── 找出所有受影響的使用者
└── 批次將其 token 加入 Redis 黑名單
└── 使用者下次操作時被導回登入頁
└── 重新登入後取得最新權限
```

### 請求支援內容
- 實作 simplejwt blacklist 設定
- 實作登入時權限計算邏輯
- 實作角色異動時的批次踢出機制

---

## TICKET-002：Django Admin 細緻權限控制

**優先度：Medium**

### 背景
目前 Django Admin 使用預設的 `is_staff` 控制進入權限，
無法針對不同管理人員設定細緻的操作權限。

### 目標
將自訂 Permission 系統整合進 Django Admin，
讓不同職責的管理人員只能操作自己負責的模組。

### 請求支援內容
- 設計 Admin 權限控制機制
- 實作各 ModelAdmin 的 `has_add/change/delete/view_permission`

---

## TICKET-003：硬刪除 API 權限控制

**優先度：Medium**

### 背景
目前硬刪除 API 端點（`DELETE /api/v1/xxx/{id}/hard/`）已開放，
但尚未實作權限控制，任何認證使用者都可以呼叫。

### 目標
硬刪除操作需要更高層級的權限，一般使用者不能執行硬刪除。

### 請求支援內容
- 實作硬刪除專用的 Permission Class
- 整合進各 ViewSet

---

## TICKET-004：WebSocket 即時推送取代 Polling

**優先度：Medium**

### 背景
目前 AI 回覆採用 Polling 機制（前端每隔 3 秒查詢一次），
有延遲且對伺服器造成不必要的請求壓力。

### 目標
改用 WebSocket 即時推送 AI 回覆結果給前端，提升使用者體驗。

### 設計說明
```
Celery Task 完成
└── 透過 Django Channels 的 Channel Layer
└── 推送結果給對應的 WebSocket 連線
└── 前端即時收到 AI 回覆，不需要輪詢
```

### 請求支援內容
- 評估引入 Django Channels 的影響範圍
- 設計 WebSocket 連線管理機制
- 實作 Celery Task 完成後的推送邏輯

---

## TICKET-005：關鍵字索引優化

**優先度：Low**

### 背景
目前對話記錄的全文搜尋使用 PostgreSQL 的 `icontains`，
資料量大時會全表掃描，效能較差。

### 目標
為 `Message.content` 欄位建立 PostgreSQL GIN 索引，
提升全文搜尋效能。

### 設計說明
```python
# 建立 GIN 索引
class Message(models.Model):
    content = models.TextField()

    class Meta:
        indexes = [
            GinIndex(
                SearchVector("content", config="english"),
                name="message_content_gin_idx"
            )
        ]

# 使用全文搜尋
Message.objects.annotate(
    search=SearchVector("content")
).filter(search=SearchQuery("關鍵字"))
```

### 請求支援內容
- 建立 GIN 索引 migration
- 更新 Message 搜尋 API 使用 SearchVector

---

## TICKET-006：PUT endpoint 實作

**優先度：Low**

### 背景
目前所有更新 API 只實作 PATCH（部分更新），
部分業務場景可能需要 PUT（完整覆蓋更新）。

### 請求支援內容
- 評估各 API 是否需要 PUT
- 補上對應的測試案例

---

## TICKET-007：Conversation name 自動產生優化

**優先度：Low**

### 背景
目前 `Conversation.name` 欄位為選填，沒有自動產生邏輯，
管理人員在 Admin 看到的對話名稱都是空白。

### 目標
Conversation 建立後，自動取第一則訊息的前 20 字作為名稱。
進階版：使用 AI 自動產生對話摘要作為名稱。

### 請求支援內容
- 決定實作位置（`save()` vs Celery Task）
- 實作自動取前 20 字的邏輯

---

## TICKET-008：多租戶資料隔離

**優先度：Low（視業務是否要做多租戶 SaaS 化而定）**

### 背景
目前 `User.organization` 僅為文字欄位，未實際做資料隔離。
系統設計上區分了 `internal`（平台方）跟 `external`（客戶方），
但目前客戶 A 和客戶 B 的資料沒有隔離。

### 目標
未來如需支援多個客戶企業（SaaS 化），需將 organization 改為關聯表，
並在 Conversation、Scene 等表加上租戶欄位。

### 設計說明
```
Organization 表
└── 每個客戶企業對應一筆記錄

User
└── 關聯到所屬 Organization

Conversation、Scene
└── 加上 organization FK
└── API 查詢自動套用租戶過濾

平台方（internal）管理員
└── 可跨租戶查看所有資料（用於維運除錯）
```

### 請求支援內容
- 評估多租戶架構設計
- 規劃資料隔離的實作方式
