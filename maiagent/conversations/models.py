"""
檔案說明: conversation app 模型
Writer: Qian
"""

from django.contrib.auth import get_user_model
from django.db import models
from django.utils.translation import gettext_lazy as _

from maiagent.ai_modules.models import Scene
from maiagent.core.models import ConversationStatus


class Conversation(models.Model):
    """
    對話模型
    """

    name = models.CharField(_("名稱"), max_length=100, blank=True, default="")
    user = models.ForeignKey(
        get_user_model(),
        on_delete=models.CASCADE,
        verbose_name=_("使用者"),
    )

    scene = models.ForeignKey(
        Scene,
        on_delete=models.CASCADE,
        verbose_name=_("場景"),
    )

    status = models.ForeignKey(
        ConversationStatus,
        on_delete=models.CASCADE,
        verbose_name=_("狀態"),
    )
    is_deleted = models.BooleanField(_("是否刪除"), default=False)
    deleted_at = models.DateTimeField(_("刪除時間"), null=True, blank=True)
    created_at = models.DateTimeField(_("建立時間"), auto_now_add=True)
    updated_at = models.DateTimeField(_("更新時間"), auto_now=True)

    # pylint: disable=too-few-public-methods
    class Meta:
        """
        Meta 設定: 定義顯示名稱與預設排序方式
        """

        ordering = ["id"]
        verbose_name = _("對話")
        verbose_name_plural = _("對話")

    def __str__(self):
        return str(self.name)
