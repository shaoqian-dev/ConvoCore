"""
檔案說明: permissions app Admin 設定
Writer: Qian
"""

from django.contrib import admin

from maiagent.permissions.models import Action
from maiagent.permissions.models import Module
from maiagent.permissions.models import Permission
from maiagent.permissions.models import Role
from maiagent.permissions.models import RolePermission
from maiagent.permissions.models import UserGroup
from maiagent.permissions.models import UserGroupMembership
from maiagent.permissions.models import UserGroupRole


@admin.register(Module)
class ModuleAdmin(admin.ModelAdmin):
    """
    模組 Admin
    """

    list_display = ["name", "code", "is_active", "is_deleted", "created_at"]
    search_fields = ["name", "code"]
    list_filter = ["is_active", "is_deleted"]
    ordering = ["id"]


@admin.register(Action)
class ActionAdmin(admin.ModelAdmin):
    """
    動作 Admin
    """

    list_display = ["name", "code", "is_active", "is_deleted", "created_at"]
    search_fields = ["name", "code"]
    list_filter = ["is_active", "is_deleted"]
    ordering = ["id"]


@admin.register(Permission)
class PermissionAdmin(admin.ModelAdmin):
    """
    權限 Admin
    """

    list_display = ["name", "code", "module", "action", "is_active", "created_at"]
    search_fields = ["name", "code"]
    list_filter = ["is_active", "is_deleted", "module", "action"]
    ordering = ["id"]


@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    """
    角色 Admin
    """

    list_display = ["name", "code", "is_active", "is_deleted", "created_at"]
    search_fields = ["name", "code"]
    list_filter = ["is_active", "is_deleted"]
    ordering = ["id"]


@admin.register(RolePermission)
class RolePermissionAdmin(admin.ModelAdmin):
    """
    角色權限 Admin
    """

    list_display = ["role", "permission", "created_at"]
    search_fields = ["role__name", "permission__name"]
    list_filter = ["role"]
    ordering = ["id"]


@admin.register(UserGroup)
class UserGroupAdmin(admin.ModelAdmin):
    """
    使用者群組 Admin
    """

    list_display = ["name", "code", "side", "post", "is_active", "created_at"]
    search_fields = ["name", "code"]
    list_filter = ["is_active", "is_deleted", "side", "post"]
    ordering = ["id"]


@admin.register(UserGroupRole)
class UserGroupRoleAdmin(admin.ModelAdmin):
    """
    群組角色 Admin
    """

    list_display = ["user_group", "role", "created_at"]
    search_fields = ["user_group__name", "role__name"]
    ordering = ["id"]


@admin.register(UserGroupMembership)
class UserGroupMembershipAdmin(admin.ModelAdmin):
    """
    群組成員 Admin
    """

    list_display = ["user", "user_group", "is_active", "joined_at"]
    search_fields = ["user__username", "user_group__name"]
    list_filter = ["is_active", "user_group"]
    ordering = ["id"]
