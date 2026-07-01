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


class User(AbstractUser):
    """
    Default custom user model for MaiAgent.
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
