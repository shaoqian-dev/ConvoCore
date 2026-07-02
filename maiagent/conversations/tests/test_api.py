"""
檔案說明: 測試 Conversation API
Writer: Qian
"""

import pytest
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient

from maiagent.ai_modules.models import Scene
from maiagent.conversations.models import Conversation
from maiagent.core.models import ConversationStatus
from maiagent.core.models import RoutingStrategy
from maiagent.users.tests.factories import UserFactory


@pytest.mark.django_db
class TestConversationAPI:
    """
    測試對話 API
    """

    EXPECTED_CONVERSATION_COUNT = 2

    def setup_method(self):
        """
        每個測試前建立基礎資料
        """

        # pylint: disable=attribute-defined-outside-init
        # pylint: disable=import-outside-toplevel

        from maiagent.core.models import MessageRole

        self.user_role = MessageRole.objects.create(
            name="使用者",
            code="user",
        )

        self.client = APIClient()
        self.user = UserFactory()
        self.other_user = UserFactory()

        routing_strategy = RoutingStrategy.objects.create(
            name="權重",
            code="weight",
        )

        self.scene = Scene.objects.create(
            name="客服",
            code="customer_service",
            routing_strategy=routing_strategy,
        )

        self.status = ConversationStatus.objects.create(
            name="處理中",
            code="processing",
        )

        self.conversation = Conversation.objects.create(
            user=self.user,
            scene=self.scene,
            status=self.status,
        )

        self.other_conversation = Conversation.objects.create(
            user=self.other_user,
            scene=self.scene,
            status=self.status,
        )

    def test_unauthenticated_user_cannot_access(self):
        """
        測試未認證使用者無法存取
        """

        url = reverse("api:conversation-list")
        response = self.client.get(url)

        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def test_can_list_own_conversations(self):
        """
        測試可以取得自己的對話列表
        """

        self.client.force_authenticate(user=self.user)
        url = reverse("api:conversation-list")
        response = self.client.get(url)

        assert response.status_code == status.HTTP_200_OK
        assert len(response.data) == 1
        assert response.data[0]["id"] == self.conversation.id

    def test_cannot_see_other_users_conversations(self):
        """
        測試無法看到別人的對話 (強制過濾)
        """

        self.client.force_authenticate(user=self.user)
        url = reverse("api:conversation-list")
        response = self.client.get(url)

        ids = [item["id"] for item in response.data]
        assert self.other_conversation.id not in ids

    def test_can_create_conversation(self):
        """
        測試可以建立對話
        """

        self.client.force_authenticate(user=self.user)
        url = reverse("api:conversation-list")
        response = self.client.post(
            url,
            {
                "scene": self.scene.id,
                "status": self.status.id,
            },
        )

        assert response.status_code == status.HTTP_201_CREATED
        assert (
            Conversation.objects.filter(
                user=self.user,
            ).count()
            == self.EXPECTED_CONVERSATION_COUNT
        )

    def test_can_retrieve_own_conversation(self):
        """
        測試可以取得自己的單筆對話
        """

        self.client.force_authenticate(user=self.user)
        url = reverse("api:conversation-detail", kwargs={"pk": self.conversation.id})
        response = self.client.get(url)

        assert response.status_code == status.HTTP_200_OK
        assert response.data["id"] == self.conversation.id

    def test_cannot_retrieve_other_users_conversation(self):
        """
        測試無法取得別人的單筆對話
        """

        self.client.force_authenticate(user=self.user)
        url = reverse(
            "api:conversation-detail",
            kwargs={"pk": self.other_conversation.id},
        )

        response = self.client.get(url)

        assert response.status_code == status.HTTP_404_NOT_FOUND

    def test_can_update_own_conversation(self):
        """
        測試可以更新自己的對話
        """

        self.client.force_authenticate(user=self.user)
        url = reverse("api:conversation-detail", kwargs={"pk": self.conversation.id})
        response = self.client.patch(url, {"name": "新的對話名稱"})

        assert response.status_code == status.HTTP_200_OK
        self.conversation.refresh_from_db()
        assert self.conversation.name == "新的對話名稱"

    def test_can_send_message(self):
        """
        測試可以送出訊息
        """

        self.client.force_authenticate(user=self.user)
        url = reverse(
            "api:conversation-send-message",
            kwargs={"pk": self.conversation.id},
        )

        response = self.client.post(url, {"content": "你好"})

        assert response.status_code == status.HTTP_202_ACCEPTED

    def test_cannot_send_message_to_other_users_conversation(self):
        """
        測試無法對別人的對話送出訊息
        """

        self.client.force_authenticate(user=self.user)
        url = reverse(
            "api:conversation-send-message",
            kwargs={"pk": self.other_conversation.id},
        )

        response = self.client.post(url, {"content": "你好"})

        assert response.status_code == status.HTTP_404_NOT_FOUND

    def test_can_search_messages(self):
        """
        測試可以搜尋對話訊息
        """

        # pylint: disable=import-outside-toplevel
        from maiagent.conversations.models import Message
        from maiagent.core.models import MessageRole

        role = MessageRole.objects.get(code="user")
        Message.objects.create(
            conversation=self.conversation,
            role=role,
            content="我想要申請退款",
        )

        self.client.force_authenticate(user=self.user)
        url = reverse("api:conversation-search")
        response = self.client.get(url, {"q": "退款"})

        assert response.status_code == status.HTTP_200_OK
        assert len(response.data) >= 1

    def test_search_requires_keyword(self):
        """
        測試搜尋需要提供關鍵字
        """

        self.client.force_authenticate(user=self.user)
        url = reverse("api:conversation-search")
        response = self.client.get(url)

        assert response.status_code == status.HTTP_400_BAD_REQUEST

    def test_search_cannot_see_other_users_messages(self):
        """
        測試搜尋結果強制過濾, 不會看到別人的訊息
        """

        # pylint: disable=import-outside-toplevel
        from maiagent.conversations.models import Message
        from maiagent.core.models import MessageRole

        role = MessageRole.objects.get(code="user")
        Message.objects.create(
            conversation=self.other_conversation,
            role=role,
            content="我想要申請退款",
        )

        self.client.force_authenticate(user=self.user)
        url = reverse("api:conversation-search")
        response = self.client.get(url, {"q": "退款"})

        assert response.status_code == status.HTTP_200_OK
        assert len(response.data) == 0
