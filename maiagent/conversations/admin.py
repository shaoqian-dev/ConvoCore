"""
檔案說明: conversations app Admin 設定
Writer: Qian
"""

from django.contrib import admin

from maiagent.conversations.models import Conversation
from maiagent.conversations.models import Message


@admin.register(Conversation)
class ConversationAdmin(admin.ModelAdmin):
    """
    對話 Admin
    """

    list_display = ["id", "name", "user", "scene", "status", "created_at"]
    search_fields = ["name", "user__username"]
    list_filter = ["status", "scene", "is_deleted"]
    ordering = ["-created_at"]


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    """
    訊息 Admin
    """

    list_display = [
        "id",
        "conversation",
        "role",
        "ai_module",
        "ai_responded_at",
        "created_at",
    ]

    search_fields = ["content", "conversation__name"]
    list_filter = ["role", "is_deleted"]
    ordering = ["-created_at"]
