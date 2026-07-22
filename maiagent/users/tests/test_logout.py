"""
檔案說明: 測試 JWT Logout API
Writer: Qian
"""

import secrets

import pytest
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient

from maiagent.users.tests.factories import UserFactory


@pytest.mark.django_db
class TestLogout:
    """
    測試 JWT 登出 API
    """

    def setup_method(self):
        """
        每個測試前建立基礎資料
        """

        # pylint: disable=attribute-defined-outside-init
        self.client = APIClient()
        self.password = secrets.token_urlsafe(16)
        self.user = UserFactory(password=self.password)

        # 取得 access + refresh token
        token_url = reverse("token_obtain_pair")
        response = self.client.post(
            token_url,
            {"username": self.user.username, "password": self.password},
        )
        self.access_token = response.data["access"]
        self.refresh_token = response.data["refresh"]

    def test_logout_success(self):
        """
        測試正常登出回傳 205
        """

        url = reverse("logout")
        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {self.access_token}",
        )
        response = self.client.post(url, {"refresh": self.refresh_token})

        assert response.status_code == status.HTTP_205_RESET_CONTENT

    def test_logout_blacklists_refresh_token(self):
        """
        測試登出後 refresh token 進入黑名單, 無法再換新的 access token
        """

        # 先登出
        logout_url = reverse("logout")
        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {self.access_token}",
        )
        self.client.post(logout_url, {"refresh": self.refresh_token})

        # 再用同一個 refresh token 換 access token → 應該失敗
        refresh_url = reverse("token_refresh")
        self.client.credentials()
        response = self.client.post(
            refresh_url,
            {"refresh": self.refresh_token},
        )

        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def test_logout_without_refresh_token(self):
        """
        測試未帶 refresh token 回傳 400
        """

        url = reverse("logout")
        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {self.access_token}",
        )
        response = self.client.post(url, {})

        assert response.status_code == status.HTTP_400_BAD_REQUEST

    def test_logout_with_invalid_refresh_token(self):
        """
        測試帶無效 refresh token 回傳 400
        """

        url = reverse("logout")
        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {self.access_token}",
        )
        response = self.client.post(url, {"refresh": "invalid-token"})

        assert response.status_code == status.HTTP_400_BAD_REQUEST

    def test_logout_requires_authentication(self):
        """
        測試未登入無法呼叫登出 API, 回傳 401
        """

        url = reverse("logout")
        response = self.client.post(url, {"refresh": self.refresh_token})

        assert response.status_code == status.HTTP_401_UNAUTHORIZED
