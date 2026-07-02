"""
檔案說明: 測試 OpenAPI 文件相關 API
Writer: Qian
"""

from http import HTTPStatus

import pytest
from django.urls import reverse


def test_api_docs_accessible_by_admin(admin_client):
    """
    測試管理員可以存取 API 文件
    """

    url = reverse("api-docs")
    response = admin_client.get(url)
    assert response.status_code == HTTPStatus.OK


@pytest.mark.django_db
def test_api_docs_not_accessible_by_anonymous_users(client):
    """
    測試匿名使用者無法存取 API 文件
    JWT 認證模式下, 未提供 token 的請求回傳 401 Unauthorized
    """

    url = reverse("api-docs")
    response = client.get(url)
    assert response.status_code == HTTPStatus.UNAUTHORIZED


def test_api_schema_generated_successfully(admin_client):
    """
    測試 API Schema 可以成功產生
    """

    url = reverse("api-schema")
    response = admin_client.get(url)
    assert response.status_code == HTTPStatus.OK
