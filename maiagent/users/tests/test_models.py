"""
檔案說明: 測試模型
Writer: Qian
"""

from __future__ import annotations

from typing import TYPE_CHECKING

import pytest
from django.utils import timezone

from maiagent.core.models import LoginType
from maiagent.users.models import UserToken
from maiagent.users.tests.factories import UserFactory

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


@pytest.mark.django_db
class TestUserTokenModel:
    """
    測試使用者連線資訊模型
    """

    login_type_class = LoginType
    user_token_class = UserToken

    LOGIN_TYPE_NAME = "帳號密碼"
    LOGIN_TYPE_CODE = "password"

    def _create_user_and_login_type(self):
        """
        建立測試用的 user 與 login_type
        """

        user = UserFactory()
        login_type = self.login_type_class.objects.create(
            name=self.LOGIN_TYPE_NAME,
            code=self.LOGIN_TYPE_CODE,
        )

        return user, login_type

    def test_can_create_user_token(self):
        """
        測試建立使用者連線資訊
        """

        user, login_type = self._create_user_and_login_type()
        user_token = self.user_token_class.objects.create(
            user=user,
            login_type=login_type,
        )

        assert user_token.id is not None
        assert user_token.user == user
        assert user_token.login_type == login_type

    def test_str_optional_columns(self):
        """
        測試文字選填欄位
        """

        user, login_type = self._create_user_and_login_type()
        user_token = self.user_token_class.objects.create(
            user=user,
            login_type=login_type,
        )

        assert user_token.device == ""
        assert user_token.ip_address == ""

    def test_is_active_defaults_to_true(self):
        """
        測試啟用狀態預設為 True
        """

        user, login_type = self._create_user_and_login_type()
        user_token = self.user_token_class.objects.create(
            user=user,
            login_type=login_type,
        )

        assert user_token.is_active is True

    def test_expired_at_is_optional(self):
        """
        測試過期時間為選填
        """

        user, login_type = self._create_user_and_login_type()
        user_token = self.user_token_class.objects.create(
            user=user,
            login_type=login_type,
        )

        assert user_token.expired_at is None

    def test_created_at_and_updated_at_are_auto_generated(self):
        """
        測試創建時間與更新時間資料是自動建立
        """

        user, login_type = self._create_user_and_login_type()
        user_token = self.user_token_class.objects.create(
            user=user,
            login_type=login_type,
        )

        assert user_token.created_at is not None
        assert user_token.updated_at is not None
        assert user_token.created_at <= timezone.now()
