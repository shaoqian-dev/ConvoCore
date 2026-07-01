"""
檔案說明: ai_modules app 設定檔, 負責 AI 模型管理相關模組
Writer: Qian
"""

from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _


class AiModulesConfig(AppConfig):
    """
    ai_modules app 的設定類別
    """

    name = "maiagent.ai_modules"
    verbose_name = _("AI Modules")
