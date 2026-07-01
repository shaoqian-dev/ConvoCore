"""
檔案說明: audit app 設定檔, 負責系統審計相關模組 (ModifyLog, EventLog)
Writer: Qian
"""

from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _


class AuditConfig(AppConfig):
    """
    audit app 的設定類別, 負責定義 app 名稱與顯示名稱
    """

    name = "maiagent.audit"
    verbose_name = _("Audit")
