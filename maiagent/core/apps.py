"""
檔案說明：core app 設定檔，註冊共用基礎模組（AccountStatus、ConversationStatus 等 Enum 表）
Writer：Qian
"""

# 第三方庫
from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _

class CoreConfig(AppConfig):
    """
    core app 的設定類別，負責定義 app 名稱與顯示名稱。
    """

    name = "maiagent.core"
    verbose_name = _("Core")
