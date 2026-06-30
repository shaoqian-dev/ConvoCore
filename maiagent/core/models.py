"""
檔案說明: core app 的共用基礎模型 (Enum 類資料表)
Writer: Qian
"""

from django.db import models
from django.utils.translation import gettext_lazy as _


class AccountStatus(models.Model):
    """
    使用者帳號狀態 (例如: 啟用, 停用, 停權)
    """

    name = models.CharField(_("名稱"), max_length=100)
    code = models.CharField(_("代碼"), max_length=50, unique=True)
    description = models.TextField(_("說明"), blank=True, default="")
    created_at = models.DateTimeField(_("建立時間"), auto_now_add=True)
    updated_at = models.DateTimeField(_("更新時間"), auto_now=True)

    # pylint: disable=too-few-public-methods
    class Meta:
        """
        Meta 設定: 定義顯示名稱與預設排序方式
        """

        verbose_name = _("帳號狀態")
        verbose_name_plural = _("帳號狀態")
        ordering = ["id"]

    def __str__(self):
        return str(self.name)


class ConversationStatus(models.Model):
    """
    對話狀態 (例如: 待處理, 處理中, 已完成, 失敗)
    """

    name = models.CharField(_("名稱"), max_length=100)
    code = models.CharField(_("代碼"), max_length=50, unique=True)
    description = models.TextField(_("說明"), blank=True, default="")
    created_at = models.DateTimeField(_("建立時間"), auto_now_add=True)
    updated_at = models.DateTimeField(_("更新時間"), auto_now=True)

    # pylint: disable=too-few-public-methods
    class Meta:
        """
        Meta 設定: 定義顯示名稱與預設排序方式
        """

        verbose_name = _("對話狀態")
        verbose_name_plural = _("對話狀態")
        ordering = ["id"]

    def __str__(self):
        return str(self.name)


class MessageRole(models.Model):
    """
    訊息角色 (例如: 使用者, AI, 系統)
    """

    name = models.CharField(_("名稱"), max_length=100)
    code = models.CharField(_("代碼"), max_length=50, unique=True)
    description = models.TextField(_("說明"), blank=True, default="")
    created_at = models.DateTimeField(_("建立時間"), auto_now_add=True)
    updated_at = models.DateTimeField(_("更新時間"), auto_now=True)

    # pylint: disable=too-few-public-methods
    class Meta:
        """
        Meta 設定: 定義顯示名稱與預設排序方式
        """

        verbose_name = _("訊息角色")
        verbose_name_plural = _("訊息角色")
        ordering = ["id"]

    def __str__(self):
        return str(self.name)
