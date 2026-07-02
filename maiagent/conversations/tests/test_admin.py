"""
檔案說明: 測試 conversations app Admin
Writer: Qian
"""

from http import HTTPStatus

import pytest
from django.urls import reverse


@pytest.mark.django_db
class TestConversationAdmin:
    """
    測試對話 Admin
    """

    def test_changelist(
            self,
            admin_client,
        ):

        """
        測試列表頁可以載入
        """

        url = reverse("admin:conversations_conversation_changelist")
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK

    def test_search(
            self,
            admin_client,
        ):

        """
        測試搜尋功能正常
        """

        url = reverse("admin:conversations_conversation_changelist")
        response = admin_client.get(url, data={"q": "test"})
        assert response.status_code == HTTPStatus.OK

    def test_add(
            self,
            admin_client,
        ):

        """
        測試新增頁可以載入
        """

        url = reverse("admin:conversations_conversation_add")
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
        from maiagent.conversations.models import Conversation
        from maiagent.core.models import ConversationStatus
        from maiagent.core.models import RoutingStrategy
        from maiagent.users.tests.factories import UserFactory

        user = UserFactory()
        routing_strategy = RoutingStrategy.objects.create(name="權重", code="weight")
        scene = Scene.objects.create(
            name="客服",
            code="customer_service",
            routing_strategy=routing_strategy,
        )

        status = ConversationStatus.objects.create(name="處理中", code="processing")
        obj = Conversation.objects.create(user=user, scene=scene, status=status)
        url = reverse(
            "admin:conversations_conversation_change",
            kwargs={"object_id": obj.pk},
        )

        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK


@pytest.mark.django_db
class TestMessageAdmin:
    """
    測試訊息 Admin
    """

    def test_changelist(
            self,
            admin_client,
        ):

        """
        測試列表頁可以載入
        """

        url = reverse("admin:conversations_message_changelist")
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK

    def test_search(
            self,
            admin_client,
        ):

        """
        測試搜尋功能正常
        """

        url = reverse("admin:conversations_message_changelist")
        response = admin_client.get(url, data={"q": "test"})
        assert response.status_code == HTTPStatus.OK

    def test_add(
            self,
            admin_client,
        ):

        """
        測試新增頁可以載入
        """

        url = reverse("admin:conversations_message_add")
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
        from maiagent.conversations.models import Conversation
        from maiagent.conversations.models import Message
        from maiagent.core.models import ConversationStatus
        from maiagent.core.models import MessageRole
        from maiagent.core.models import RoutingStrategy
        from maiagent.users.tests.factories import UserFactory

        user = UserFactory()
        routing_strategy = RoutingStrategy.objects.create(name="權重", code="weight")
        scene = Scene.objects.create(
            name="客服",
            code="customer_service",
            routing_strategy=routing_strategy,
        )

        status = ConversationStatus.objects.create(name="處理中", code="processing")
        conversation = Conversation.objects.create(
            user=user,
            scene=scene,
            status=status,
        )

        role = MessageRole.objects.create(name="使用者", code="user")
        obj = Message.objects.create(
            conversation=conversation,
            role=role,
            content="測試訊息",
        )

        url = reverse(
            "admin:conversations_message_change",
            kwargs={"object_id": obj.pk},
        )

        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK
