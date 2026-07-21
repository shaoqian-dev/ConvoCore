"""
檔案說明: 使用者模型
Writer: Qian
"""

from __future__ import annotations

from django.contrib.auth.models import AbstractUser
from django.db import models
from django.db.models import CharField
from django.urls import reverse
from django.utils.translation import gettext_lazy as _

from maiagent.core.models import AccountStatus
from maiagent.core.models import LoginType


class User(AbstractUser):
    """
    Default custom user model for ConvoCore.
    If adding fields that need to be filled at user signup,
    check forms.SignupForm and forms.SocialSignupForms accordingly.
    """

    # First and last name do not cover name patterns around the globe
    name = CharField(_("Name of User"), blank=True, max_length=255)
    first_name = None  # type: ignore[assignment]
    last_name = None  # type: ignore[assignment]

    # 擴充欄位
    organization = models.CharField(_("組織"), max_length=255, blank=True, default="")
    phone = models.CharField(_("電話"), max_length=20, blank=True, default="")
    account_status = models.ForeignKey(
        AccountStatus,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name=_("帳號狀態"),
    )
    password_changed_at = models.DateTimeField(_("密碼變更時間"), null=True, blank=True)
    is_deleted = models.BooleanField(_("是否刪除"), default=False)
    deleted_at = models.DateTimeField(_("刪除時間"), null=True, blank=True)

    def get_absolute_url(self) -> str:
        """Get URL for user's detail view.

        Returns:
            str: URL for user detail.

        """
        return reverse("users:detail", kwargs={"username": self.username})


class UserToken(models.Model):
    """
    使用者登入資訊表
    """

    user = models.ForeignKey(
        "users.User",
        on_delete=models.CASCADE,
        verbose_name=_("使用者"),
    )

    login_type = models.ForeignKey(
        LoginType,
        on_delete=models.CASCADE,
        verbose_name=_("登入方式"),
    )

    device = models.CharField(_("使用裝置"), max_length=100, blank=True, default="")
    ip_address = models.CharField(_("IP位置"), max_length=45, blank=True, default="")
    is_active = models.BooleanField(_("是否有效"), default=True)
    expired_at = models.DateTimeField(_("過期時間"), null=True, blank=True)
    created_at = models.DateTimeField(_("建立時間"), auto_now_add=True)
    updated_at = models.DateTimeField(_("更新時間"), auto_now=True)

    # pylint: disable=too-few-public-methods
    class Meta:
        """
        Meta 設定: 定義顯示名稱
        """

        ordering = ["id"]
        verbose_name = _("使用者登入資訊")
        verbose_name_plural = _("使用者登入資訊")

    def __str__(self):
        return f"{self.user.username}-{self.login_type.name}"
