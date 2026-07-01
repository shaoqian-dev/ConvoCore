"""
檔案說明: permissions app 的權限相關模型 (Module, Action, Permission, Role 等)
Writer: Qian
"""

from django.contrib.auth import get_user_model
from django.db import models
from django.utils import timezone
from django.utils.translation import gettext_lazy as _

from maiagent.core.models import BaseSoftDeleteEnumModel
from maiagent.core.models import GroupPost
from maiagent.core.models import GroupSide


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


class Role(BaseSoftDeleteEnumModel):
    """
    角色模組 (例如: 管理員, 使用者, 訪客)
    """

    # pylint: disable=too-few-public-methods
    class Meta(BaseSoftDeleteEnumModel.Meta):
        """
        Meta 設定: 定義顯示名稱
        """

        verbose_name = _("角色")
        verbose_name_plural = _("角色")


class Permission(BaseSoftDeleteEnumModel):
    """
    系統權限, 由 Module 與 Action 交叉產生
    """

    module = models.ForeignKey(
        Module,
        on_delete=models.CASCADE,
        verbose_name=_("模組"),
    )
    action = models.ForeignKey(
        Action,
        on_delete=models.CASCADE,
        verbose_name=_("動作"),
    )

    # pylint: disable=too-few-public-methods
    class Meta(BaseSoftDeleteEnumModel.Meta):
        """
        Meta 設定: 定義顯示名稱與唯一性約束
        """

        verbose_name = _("權限")
        verbose_name_plural = _("權限")

        # 限制外鍵組合唯一性
        unique_together = ["module", "action"]

    def save(
            self,
            *args,
            **kwargs,
        ):

        """
        儲存前自動組合 name 與 code
        """

        if not self.name:
            self.name = f"{self.module.name}-{self.action.name}"

        if not self.code:
            self.code = f"{self.module.code}_{self.action.code}"

        super().save(*args, **kwargs)


class UserGroup(BaseSoftDeleteEnumModel):
    """
    使用者群組, 綁定 Side 跟 Post
    """

    side = models.ForeignKey(
        GroupSide,
        on_delete=models.CASCADE,
        verbose_name=_("群組方"),
    )

    post = models.ForeignKey(
        GroupPost,
        on_delete=models.CASCADE,
        verbose_name=_("群組職位"),
    )

    # pylint: disable=too-few-public-methods
    class Meta(BaseSoftDeleteEnumModel.Meta):
        """
        Meta 設定: 定義顯示名稱與唯一性約束
        """

        verbose_name = _("使用者群組")
        verbose_name_plural = _("使用者群組")


class RolePermission(models.Model):
    """
    角色權限關係表, 綁定 Role 跟 Permission 關係
    """

    role = models.ForeignKey(
        Role,
        on_delete=models.CASCADE,
        verbose_name=_("角色"),
    )

    permission = models.ForeignKey(
        Permission,
        on_delete=models.CASCADE,
        verbose_name=_("權限"),
    )

    created_at = models.DateTimeField(_("建立時間"), auto_now_add=True)
    updated_at = models.DateTimeField(_("更新時間"), auto_now=True)

    # pylint: disable=too-few-public-methods
    class Meta:
        """
        Meta 設定: 定義顯示名稱與唯一性約束
        """

        ordering = ["id"]
        verbose_name = _("角色權限")
        verbose_name_plural = _("角色權限")

        # 限制外鍵組合唯一性
        unique_together = ["role", "permission"]

    def __str__(self):
        return f"{self.role.name}-{self.permission.name}"


class UserGroupRole(models.Model):
    """
    群組角色關係表, 綁定 UserGroup 跟 Role 關係
    """

    user_group = models.ForeignKey(
        UserGroup,
        on_delete=models.CASCADE,
        verbose_name=_("群組"),
    )

    role = models.ForeignKey(
        Role,
        on_delete=models.CASCADE,
        verbose_name=_("角色"),
    )

    created_at = models.DateTimeField(_("建立時間"), auto_now_add=True)
    updated_at = models.DateTimeField(_("更新時間"), auto_now=True)

    # pylint: disable=too-few-public-methods
    class Meta:
        """
        Meta 設定: 定義顯示名稱與唯一性約束
        """

        ordering = ["id"]
        verbose_name = _("群組角色")
        verbose_name_plural = _("群組角色")

        # 限制外鍵組合唯一性
        unique_together = ["user_group", "role"]

    def __str__(self):
        return f"{self.user_group.name}-{self.role.name}"


class UserGroupMembership(models.Model):
    """
    群組成員關係表, 綁定 User 跟 UserGroup 關係
    """

    user = models.ForeignKey(
        get_user_model(),
        on_delete=models.CASCADE,
        verbose_name=_("使用者"),
    )

    user_group = models.ForeignKey(
        UserGroup,
        on_delete=models.CASCADE,
        verbose_name=_("群組"),
    )

    joined_at = models.DateTimeField(_("加入時間"), default=timezone.now)
    is_active = models.BooleanField(_("是否啟用"), default=True)
    created_at = models.DateTimeField(_("建立時間"), auto_now_add=True)
    updated_at = models.DateTimeField(_("更新時間"), auto_now=True)

    # pylint: disable=too-few-public-methods
    class Meta:
        """
        Meta 設定: 定義顯示名稱與唯一性約束
        """

        ordering = ["id"]
        verbose_name = _("群組成員")
        verbose_name_plural = _("群組成員")

        # 限制外鍵組合唯一性
        unique_together = ["user", "user_group"]

    def __str__(self):
        return f"{self.user.name}-{self.user_group.name}"
