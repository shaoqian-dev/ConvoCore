"""
檔案說明: conversations app 設定檔, 對話模組 (Conversation, Message 等)
Writer: Qian
"""

from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _


class ConversationsConfig(AppConfig):
    """
    conversations app 的設定類別, 負責定義 app 名稱與顯示名稱
    """

    name = "maiagent.conversations"
    verbose_name = _("conversations")
