"""
檔案說明: core app 的共用基礎模型 (Enum 類資料表)
Writer: Qian
"""

from django.db import models
from django.utils.translation import gettext_lazy as _


class BaseEnumModel(models.Model):
    """
    共用 Enum 類資料表的抽象基底, 提供 name, code, description 等共用欄位
    """

    name = models.CharField(_("名稱"), max_length=100)
    code = models.CharField(_("代碼"), max_length=50, unique=True)
    description = models.TextField(_("說明"), blank=True, default="")
    created_at = models.DateTimeField(_("建立時間"), auto_now_add=True)
    updated_at = models.DateTimeField(_("更新時間"), auto_now=True)

    # pylint: disable=too-few-public-methods
    class Meta:
        """
        Meta 設定: 設為抽象基底, 不會實際建立資料表
        """

        abstract = True
        ordering = ["id"]

    def __str__(self):
        return str(self.name)


class AccountStatus(BaseEnumModel):
    """
    使用者帳號狀態 (例如: 啟用, 停用, 停權)
    """

    # pylint: disable=too-few-public-methods
    class Meta(BaseEnumModel.Meta):
        """
        Meta 設定: 定義顯示名稱
        """

        verbose_name = _("帳號狀態")
        verbose_name_plural = _("帳號狀態")


class ConversationStatus(BaseEnumModel):
    """
    對話狀態 (例如: 待處理, 處理中, 已完成, 失敗)
    """

    # pylint: disable=too-few-public-methods
    class Meta(BaseEnumModel.Meta):
        """
        Meta 設定: 定義顯示名稱
        """

        verbose_name = _("對話狀態")
        verbose_name_plural = _("對話狀態")


class MessageRole(BaseEnumModel):
    """
    訊息角色 (例如: 使用者, AI, 系統)
    """

    # pylint: disable=too-few-public-methods
    class Meta(BaseEnumModel.Meta):
        """
        Meta 設定: 定義顯示名稱
        """

        verbose_name = _("訊息角色")
        verbose_name_plural = _("訊息角色")


class LoginType(BaseEnumModel):
    """
    登入類型 (例如: 帳號密碼, Google, FB)
    """

    # pylint: disable=too-few-public-methods
    class Meta(BaseEnumModel.Meta):
        """
        Meta 設定: 定義顯示名稱
        """

        verbose_name = _("登入類型")
        verbose_name_plural = _("登入類型")


class LogLevel(BaseEnumModel):
    """
    日誌層級 (例如: 資訊、警告、錯誤)
    """

    # pylint: disable=too-few-public-methods
    class Meta(BaseEnumModel.Meta):
        """
        Meta 設定: 定義顯示名稱
        """

        verbose_name = _("日誌層級")
        verbose_name_plural = _("日誌層級")


class RoutingStrategy(BaseEnumModel):
    """
    路由策略 (例如: 權重、優先順序、固定)
    """

    # pylint: disable=too-few-public-methods
    class Meta(BaseEnumModel.Meta):
        """
        Meta 設定: 定義顯示名稱
        """

        verbose_name = _("路由策略")
        verbose_name_plural = _("路由策略")


class GroupSide(BaseEnumModel):
    """
    群組方 (例如: 內部、外部)
    """

    # pylint: disable=too-few-public-methods
    class Meta(BaseEnumModel.Meta):
        """
        Meta 設定: 定義顯示名稱
        """

        verbose_name = _("群組方")
        verbose_name_plural = _("群組方")


class GroupPost(BaseEnumModel):
    """
    群組職務 (例如: 管理者、成員、訪客)
    """

    # pylint: disable=too-few-public-methods
    class Meta(BaseEnumModel.Meta):
        """
        Meta 設定: 定義顯示名稱
        """

        verbose_name = _("群組職務")
        verbose_name_plural = _("群組職務")


class EventSource(BaseEnumModel):
    """
    事件來源 (例如: Celery、API、系統)
    """

    # pylint: disable=too-few-public-methods
    class Meta(BaseEnumModel.Meta):
        """
        Meta 設定: 定義顯示名稱
        """

        verbose_name = _("事件來源")
        verbose_name_plural = _("事件來源")


class BaseSoftDeleteEnumModel(BaseEnumModel):
    """
    在 BaseEnumModel 基礎上, 加入軟刪除機制
    """

    is_active = models.BooleanField(_("是否啟用"), default=True)
    is_deleted = models.BooleanField(_("是否刪除"), default=False)
    deleted_at = models.DateTimeField(_("刪除時間"), null=True, blank=True)

    # pylint: disable=too-few-public-methods
    class Meta(BaseEnumModel.Meta):
        """
        Meta 設定: 設為抽象基底, 不會實際建立資料表
        """

        abstract = True
