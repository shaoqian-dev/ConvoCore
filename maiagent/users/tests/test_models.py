"""
檔案說明: 測試模型
Writer: Qian
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from maiagent.users.models import User


def test_user_get_absolute_url(user: User):
    """
    測試取得使用者絕對網址
    """

    assert user.get_absolute_url() == f"/users/{user.username}/"


def test_user_account_status_is_optional(user: User):
    """
    測試使用者狀態選填
    """

    assert user.account_status is None


def test_user_phone_is_optional(user: User):
    """
    測試電話選填
    """

    assert user.phone == ""


def test_user_organization_is_optional(user: User):
    """
    測試組織選填
    """

    assert user.organization == ""


def test_user_is_deleted_defaults_to_false(user: User):
    """
    測試預設軟刪除為否
    """

    assert user.is_deleted is False


def test_user_password_changed_at_is_optional(user: User):
    """
    測試密碼變更時間選填
    """

    assert user.password_changed_at is None


def test_user_deleted_at_defaults_is_optional(user: User):
    """
    測試預設刪除時間為空
    """

    assert user.deleted_at is None
