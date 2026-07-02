"""
檔案說明: 測試 ai_modules app Admin
Writer: Qian
"""

from http import HTTPStatus

import pytest
from django.urls import reverse


@pytest.mark.django_db
class TestAIModuleAdmin:
    """
    測試 AI 模組 Admin
    """

    def test_changelist(
            self,
            admin_client,
        ):

        """
        測試列表頁可以載入
        """

        url = reverse("admin:ai_modules_aimodule_changelist")
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK

    def test_search(
            self,
            admin_client,
        ):

        """
        測試搜尋功能正常
        """

        url = reverse("admin:ai_modules_aimodule_changelist")
        response = admin_client.get(url, data={"q": "test"})
        assert response.status_code == HTTPStatus.OK

    def test_add(
            self,
            admin_client,
        ):

        """
        測試新增頁可以載入
        """

        url = reverse("admin:ai_modules_aimodule_add")
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK

    def test_view(
            self,
            admin_client,
        ):

        """
        測試單筆查看頁可以載入
        """

        # pylint: disable=import-outside-toplevel
        from maiagent.ai_modules.models import AIModule

        obj = AIModule.objects.create(
            name="Mock AI",
            code="mock",
            api_path="mock_path",
            api_key_env_name="MOCK_API_KEY",
        )

        url = reverse("admin:ai_modules_aimodule_change", kwargs={"object_id": obj.pk})
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK


@pytest.mark.django_db
class TestSceneAdmin:
    """
    測試場景 Admin
    """

    def test_changelist(
            self,
            admin_client,
        ):

        """
        測試列表頁可以載入
        """

        url = reverse("admin:ai_modules_scene_changelist")
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK

    def test_search(
            self,
            admin_client,
        ):

        """
        測試搜尋功能正常
        """

        url = reverse("admin:ai_modules_scene_changelist")
        response = admin_client.get(url, data={"q": "test"})
        assert response.status_code == HTTPStatus.OK

    def test_add(
            self,
            admin_client,
        ):

        """
        測試新增頁可以載入
        """

        url = reverse("admin:ai_modules_scene_add")
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK

    def test_view(
            self,
            admin_client,
        ):

        """
        測試單筆查看頁可以載入
        """

        # pylint: disable=import-outside-toplevel
        from maiagent.ai_modules.models import Scene
        from maiagent.core.models import RoutingStrategy

        routing_strategy = RoutingStrategy.objects.create(name="權重", code="weight")
        obj = Scene.objects.create(
            name="客服",
            code="customer_service",
            routing_strategy=routing_strategy,
        )

        url = reverse("admin:ai_modules_scene_change", kwargs={"object_id": obj.pk})
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK
