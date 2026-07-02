"""
檔案說明: core app Admin 設定
Writer: Qian
"""

from django.contrib import admin

from maiagent.core.models import AccountStatus
from maiagent.core.models import ConversationStatus
from maiagent.core.models import EventSource
from maiagent.core.models import GroupPost
from maiagent.core.models import GroupSide
from maiagent.core.models import LoginType
from maiagent.core.models import LogLevel
from maiagent.core.models import MessageRole
from maiagent.core.models import RoutingStrategy


class BaseEnumAdmin(admin.ModelAdmin):
    """
    共用 Enum 類資料表的 Admin 設定
    """

    list_display = ["name", "code", "description", "created_at"]
    search_fields = ["name", "code"]
    ordering = ["id"]


@admin.register(AccountStatus)
class AccountStatusAdmin(BaseEnumAdmin):
    """
    帳號狀態 Admin
    """


@admin.register(ConversationStatus)
class ConversationStatusAdmin(BaseEnumAdmin):
    """
    對話狀態 Admin
    """


@admin.register(MessageRole)
class MessageRoleAdmin(BaseEnumAdmin):
    """
    訊息角色 Admin
    """


@admin.register(LoginType)
class LoginTypeAdmin(BaseEnumAdmin):
    """
    登入類型 Admin
    """


@admin.register(LogLevel)
class LogLevelAdmin(BaseEnumAdmin):
    """
    日誌層級 Admin
    """


@admin.register(RoutingStrategy)
class RoutingStrategyAdmin(BaseEnumAdmin):
    """
    路由策略 Admin
    """


@admin.register(GroupSide)
class GroupSideAdmin(BaseEnumAdmin):
    """
    群組方 Admin
    """


@admin.register(GroupPost)
class GroupPostAdmin(BaseEnumAdmin):
    """
    群組職位 Admin
    """


@admin.register(EventSource)
class EventSourceAdmin(BaseEnumAdmin):
    """
    事件來源 Admin
    """
