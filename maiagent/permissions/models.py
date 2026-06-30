"""
檔案說明: permissions app 的權限相關模型 (Module, Action, Permission, Role 等)
Writer: Qian
"""

from django.utils.translation import gettext_lazy as _

from maiagent.core.models import BaseSoftDeleteEnumModel


class Module(BaseSoftDeleteEnumModel):
    """
    系統模組 (例如: 對話管理, 場景管理, 使用者管理)
    """

    # pylint: disable=too-few-public-methods
    class Meta(BaseSoftDeleteEnumModel.Meta):
        """
        Meta 設定: 定義顯示名稱
        """

        verbose_name = _("模組")
        verbose_name_plural = _("模組")


class Action(BaseSoftDeleteEnumModel):
    """
    操作模組 (例如: 新增, 編輯, 刪除, 查詢)
    """

    # pylint: disable=too-few-public-methods
    class Meta(BaseSoftDeleteEnumModel.Meta):
        """
        Meta 設定: 定義顯示名稱
        """

        verbose_name = _("操作")
        verbose_name_plural = _("操作")
