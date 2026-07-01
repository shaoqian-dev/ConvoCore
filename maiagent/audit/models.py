"""
檔案說明: 日誌模型
Writer: Qian
"""

from django.contrib.auth import get_user_model
from django.db import models
from django.utils.translation import gettext_lazy as _

from maiagent.core.models import EventSource
from maiagent.core.models import LogLevel


class ModifyLog(models.Model):
    """
    異動日誌模型
    """

    user = models.ForeignKey(
        get_user_model(),
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name=_("使用者"),
    )

    action = models.CharField(_("異動動作"), max_length=50)
    model_name = models.CharField(_("模型名稱"), max_length=100)
    object_id = models.PositiveIntegerField(_("物件 ID"))
    before = models.JSONField(_("異動前資料"), null=True, blank=True)
    after = models.JSONField(_("異動後資料"), null=True, blank=True)
    ip_address = models.CharField(_("IP位置"), max_length=45, blank=True, default="")
    user_agent = models.CharField(_("裝置資訊"), max_length=100, blank=True, default="")
    created_at = models.DateTimeField(_("建立時間"), auto_now_add=True)
    updated_at = models.DateTimeField(_("更新時間"), auto_now=True)

    # pylint: disable=too-few-public-methods
    class Meta:
        """
        Meta 設定: 定義顯示名稱
        """

        ordering = ["id"]
        verbose_name = _("異動日誌")
        verbose_name_plural = _("異動日誌")

    def __str__(self):
        return f"{self.action}-{self.model_name}"


class EventLog(models.Model):
    """
    事件日誌模型
    """

    user = models.ForeignKey(
        get_user_model(),
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name=_("使用者"),
    )

    level = models.ForeignKey(
        LogLevel,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name=_("事件層級"),
    )

    source = models.ForeignKey(
        EventSource,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name=_("事件來源"),
    )

    message = models.TextField(_("事件描述"))
    task_id = models.CharField(_("任務 ID"), max_length=255, blank=True, default="")
    traceback = models.TextField(_("錯誤堆疊"), blank=True, default="")
    ip_address = models.CharField(_("IP位置"), max_length=45, blank=True, default="")
    created_at = models.DateTimeField(_("建立時間"), auto_now_add=True)
    updated_at = models.DateTimeField(_("更新時間"), auto_now=True)

    # pylint: disable=too-few-public-methods
    class Meta:
        """
        Meta 設定: 定義顯示名稱
        """

        ordering = ["id"]
        verbose_name = _("事件日誌")
        verbose_name_plural = _("事件日誌")

    def __str__(self):
        return f"{self.level}-{self.source}-{self.message[:20]}"
