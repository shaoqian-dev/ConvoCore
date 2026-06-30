"""
檔案說明: permissions app 設定檔, 註冊權限相關模組 (Module, Action, Permission, Role 等)
Writer: Qian
"""

from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _


class PermissionsConfig(AppConfig):
    """
    permissions app 的設定類別, 負責定義 app 名稱與顯示名稱
    """

    name = "maiagent.permissions"
    verbose_name = _("Permissions")
