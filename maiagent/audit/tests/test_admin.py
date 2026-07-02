"""
檔案說明: 測試 audit app Admin
Writer: Qian
"""

from http import HTTPStatus

import pytest
from django.urls import reverse


@pytest.mark.django_db
class TestModifyLogAdmin:
    """
    測試異動日誌 Admin
    """

    def test_changelist(
            self,
            admin_client,
        ):

        """
        測試列表頁可以載入
        """

        url = reverse("admin:audit_modifylog_changelist")
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK

    def test_search(
            self,
            admin_client,
        ):

        """
        測試搜尋功能正常
        """

        url = reverse("admin:audit_modifylog_changelist")
        response = admin_client.get(url, data={"q": "test"})
        assert response.status_code == HTTPStatus.OK

    def test_view(
            self,
            admin_client,
        ):

        """
        測試單筆查看頁可以載入
        """

        # pylint: disable=import-outside-toplevel
        from maiagent.audit.models import ModifyLog

        obj = ModifyLog.objects.create(
            action="CREATE",
            model_name="User",
            object_id=1,
        )

        url = reverse("admin:audit_modifylog_change", kwargs={"object_id": obj.pk})
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK


@pytest.mark.django_db
class TestEventLogAdmin:
    """
    測試事件日誌 Admin
    """

    def test_changelist(
            self,
            admin_client,
        ):

        """
        測試列表頁可以載入
        """

        url = reverse("admin:audit_eventlog_changelist")
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK

    def test_search(
            self,
            admin_client,
        ):

        """
        測試搜尋功能正常
        """

        url = reverse("admin:audit_eventlog_changelist")
        response = admin_client.get(url, data={"q": "test"})
        assert response.status_code == HTTPStatus.OK

    def test_view(
            self,
            admin_client,
        ):

        """
        測試單筆查看頁可以載入
        """

        # pylint: disable=import-outside-toplevel
        from maiagent.audit.models import EventLog
        from maiagent.core.models import EventSource
        from maiagent.core.models import LogLevel

        level = LogLevel.objects.create(name="資訊", code="info")
        source = EventSource.objects.create(name="Celery", code="celery")
        obj = EventLog.objects.create(
            level=level,
            source=source,
            message="測試事件",
        )

        url = reverse("admin:audit_eventlog_change", kwargs={"object_id": obj.pk})
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK
