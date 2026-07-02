"""
檔案說明: audit app Admin 設定
Writer: Qian
"""

from django.contrib import admin

from maiagent.audit.models import EventLog
from maiagent.audit.models import ModifyLog


@admin.register(ModifyLog)
class ModifyLogAdmin(admin.ModelAdmin):
    """
    異動日誌 Admin
    """

    list_display = [
        "action",
        "model_name",
        "object_id",
        "user",
        "ip_address",
        "created_at",
    ]

    search_fields = ["model_name", "action", "user__username"]
    list_filter = ["action", "model_name"]
    ordering = ["-created_at"]
    readonly_fields = ["before", "after", "created_at", "updated_at"]

    def has_add_permission(
            self,
            request,
        ):

        """
        拒絕手動新增
        """

        _ = request

        return False


@admin.register(EventLog)
class EventLogAdmin(admin.ModelAdmin):
    """
    事件日誌 Admin
    """

    list_display = ["level", "source", "message", "task_id", "created_at"]
    search_fields = ["message", "task_id"]
    list_filter = ["level", "source"]
    ordering = ["-created_at"]
    readonly_fields = ["created_at", "updated_at"]

    def has_add_permission(
            self,
            request,
        ):

        """
        拒絕手動新增
        """

        _ = request

        return False
