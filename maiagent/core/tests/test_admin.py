"""
檔案說明: 測試 core app Admin
Writer: Qian
"""

from http import HTTPStatus

import pytest
from django.urls import reverse


@pytest.mark.django_db
class TestAccountStatusAdmin:
    """
    測試帳號狀態 Admin
    """

    def test_changelist(
            self,
            admin_client,
        ):

        """
        測試列表頁可以載入
        """

        url = reverse("admin:core_accountstatus_changelist")
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK

    def test_search(
            self,
            admin_client,
        ):

        """
        測試搜尋功能正常
        """

        url = reverse("admin:core_accountstatus_changelist")
        response = admin_client.get(url, data={"q": "test"})
        assert response.status_code == HTTPStatus.OK

    def test_add(
            self,
            admin_client,
        ):

        """
        測試新增頁可以載入
        """

        url = reverse("admin:core_accountstatus_add")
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
        from maiagent.core.models import AccountStatus

        obj = AccountStatus.objects.create(name="啟用", code="active")
        url = reverse("admin:core_accountstatus_change", kwargs={"object_id": obj.pk})
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK


@pytest.mark.django_db
class TestConversationStatusAdmin:
    """
    測試對話狀態 Admin
    """

    def test_changelist(
            self,
            admin_client,
        ):

        """
        測試列表頁可以載入
        """

        url = reverse("admin:core_conversationstatus_changelist")
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK

    def test_search(
            self,
            admin_client,
        ):

        """
        測試搜尋功能正常
        """

        url = reverse("admin:core_conversationstatus_changelist")
        response = admin_client.get(url, data={"q": "test"})
        assert response.status_code == HTTPStatus.OK

    def test_add(
            self,
            admin_client,
        ):

        """
        測試新增頁可以載入
        """

        url = reverse("admin:core_conversationstatus_add")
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
        from maiagent.core.models import ConversationStatus

        obj = ConversationStatus.objects.create(name="處理中", code="processing")
        url = reverse(
            "admin:core_conversationstatus_change",
            kwargs={"object_id": obj.pk},
        )

        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK


@pytest.mark.django_db
class TestMessageRoleAdmin:
    """
    測試訊息角色 Admin
    """

    def test_changelist(
            self,
            admin_client,
        ):

        """
        測試列表頁可以載入
        """

        url = reverse("admin:core_messagerole_changelist")
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK

    def test_search(
            self,
            admin_client,
        ):

        """
        測試搜尋功能正常
        """

        url = reverse("admin:core_messagerole_changelist")
        response = admin_client.get(url, data={"q": "test"})
        assert response.status_code == HTTPStatus.OK

    def test_add(
            self,
            admin_client,
        ):

        """
        測試新增頁可以載入
        """

        url = reverse("admin:core_messagerole_add")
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
        from maiagent.core.models import MessageRole

        obj = MessageRole.objects.create(name="使用者", code="user")
        url = reverse("admin:core_messagerole_change", kwargs={"object_id": obj.pk})
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK


@pytest.mark.django_db
class TestLoginTypeAdmin:
    """
    測試登入類型 Admin
    """

    def test_changelist(
            self,
            admin_client,
        ):

        """
        測試列表頁可以載入
        """

        url = reverse("admin:core_logintype_changelist")
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK

    def test_search(
            self,
            admin_client,
        ):

        """
        測試搜尋功能正常
        """

        url = reverse("admin:core_logintype_changelist")
        response = admin_client.get(url, data={"q": "test"})
        assert response.status_code == HTTPStatus.OK

    def test_add(
            self,
            admin_client,
        ):

        """
        測試新增頁可以載入
        """

        url = reverse("admin:core_logintype_add")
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
        from maiagent.core.models import LoginType

        obj = LoginType.objects.create(name="帳號密碼", code="password")
        url = reverse("admin:core_logintype_change", kwargs={"object_id": obj.pk})
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK


@pytest.mark.django_db
class TestLogLevelAdmin:
    """
    測試日誌層級 Admin
    """

    def test_changelist(
            self,
            admin_client,
        ):

        """
        測試列表頁可以載入
        """

        url = reverse("admin:core_loglevel_changelist")
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK

    def test_search(
            self,
            admin_client,
        ):

        """
        測試搜尋功能正常
        """

        url = reverse("admin:core_loglevel_changelist")
        response = admin_client.get(url, data={"q": "test"})
        assert response.status_code == HTTPStatus.OK

    def test_add(
            self,
            admin_client,
        ):

        """
        測試新增頁可以載入
        """

        url = reverse("admin:core_loglevel_add")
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
        from maiagent.core.models import LogLevel

        obj = LogLevel.objects.create(name="資訊", code="info")
        url = reverse("admin:core_loglevel_change", kwargs={"object_id": obj.pk})
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK


@pytest.mark.django_db
class TestRoutingStrategyAdmin:
    """
    測試路由策略 Admin
    """

    def test_changelist(
            self,
            admin_client,
        ):

        """
        測試列表頁可以載入
        """

        url = reverse("admin:core_routingstrategy_changelist")
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK

    def test_search(
            self,
            admin_client,
        ):

        """
        測試搜尋功能正常
        """

        url = reverse("admin:core_routingstrategy_changelist")
        response = admin_client.get(url, data={"q": "test"})
        assert response.status_code == HTTPStatus.OK

    def test_add(
            self,
            admin_client,
        ):

        """
        測試新增頁可以載入
        """

        url = reverse("admin:core_routingstrategy_add")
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
        from maiagent.core.models import RoutingStrategy

        obj = RoutingStrategy.objects.create(name="權重", code="weight")
        url = reverse("admin:core_routingstrategy_change", kwargs={"object_id": obj.pk})
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK


@pytest.mark.django_db
class TestGroupSideAdmin:
    """
    測試群組方 Admin
    """

    def test_changelist(
            self,
            admin_client,
        ):

        """
        測試列表頁可以載入
        """

        url = reverse("admin:core_groupside_changelist")
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK

    def test_search(
            self,
            admin_client,
        ):

        """
        測試搜尋功能正常
        """

        url = reverse("admin:core_groupside_changelist")
        response = admin_client.get(url, data={"q": "test"})
        assert response.status_code == HTTPStatus.OK

    def test_add(
            self,
            admin_client,
        ):

        """
        測試新增頁可以載入
        """

        url = reverse("admin:core_groupside_add")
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
        from maiagent.core.models import GroupSide

        obj = GroupSide.objects.create(name="內部", code="internal")
        url = reverse("admin:core_groupside_change", kwargs={"object_id": obj.pk})
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK


@pytest.mark.django_db
class TestGroupPostAdmin:
    """
    測試群組職位 Admin
    """

    def test_changelist(
            self,
            admin_client,
        ):

        """
        測試列表頁可以載入
        """

        url = reverse("admin:core_grouppost_changelist")
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK

    def test_search(
            self,
            admin_client,
        ):

        """
        測試搜尋功能正常
        """

        url = reverse("admin:core_grouppost_changelist")
        response = admin_client.get(url, data={"q": "test"})
        assert response.status_code == HTTPStatus.OK

    def test_add(
            self,
            admin_client,
        ):

        """
        測試新增頁可以載入
        """

        url = reverse("admin:core_grouppost_add")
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
        from maiagent.core.models import GroupPost

        obj = GroupPost.objects.create(name="客服專員", code="agent")
        url = reverse("admin:core_grouppost_change", kwargs={"object_id": obj.pk})
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK


@pytest.mark.django_db
class TestEventSourceAdmin:
    """
    測試事件來源 Admin
    """

    def test_changelist(
            self,
            admin_client,
        ):

        """
        測試列表頁可以載入
        """

        url = reverse("admin:core_eventsource_changelist")
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK

    def test_search(
            self,
            admin_client,
        ):

        """
        測試搜尋功能正常
        """

        url = reverse("admin:core_eventsource_changelist")
        response = admin_client.get(url, data={"q": "test"})
        assert response.status_code == HTTPStatus.OK

    def test_add(
            self,
            admin_client,
        ):

        """
        測試新增頁可以載入
        """

        url = reverse("admin:core_eventsource_add")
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
        from maiagent.core.models import EventSource

        obj = EventSource.objects.create(name="Celery", code="celery")
        url = reverse("admin:core_eventsource_change", kwargs={"object_id": obj.pk})
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK
