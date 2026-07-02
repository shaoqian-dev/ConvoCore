"""
檔案說明: ai_modules app Admin 設定
Writer: Qian
"""

from django.contrib import admin

from maiagent.ai_modules.models import AIModule
from maiagent.ai_modules.models import Scene
from maiagent.ai_modules.models import SceneAIModule


@admin.register(AIModule)
class AIModuleAdmin(admin.ModelAdmin):
    """
    AI 模組 Admin
    """

    list_display = ["name", "code", "is_default", "is_active", "created_at"]
    search_fields = ["name", "code"]
    list_filter = ["is_default", "is_active", "is_deleted"]
    ordering = ["id"]


@admin.register(Scene)
class SceneAdmin(admin.ModelAdmin):
    """
    場景 Admin
    """

    list_display = ["name", "code", "routing_strategy", "is_active", "created_at"]
    search_fields = ["name", "code"]
    list_filter = ["is_active", "is_deleted", "routing_strategy"]
    ordering = ["id"]


@admin.register(SceneAIModule)
class SceneAIModuleAdmin(admin.ModelAdmin):
    """
    場景 AI 模組 Admin
    """

    list_display = ["scene", "ai_module", "weight", "priority", "is_active"]
    search_fields = ["scene__name", "ai_module__name"]
    list_filter = ["is_active", "scene"]
    ordering = ["id"]
