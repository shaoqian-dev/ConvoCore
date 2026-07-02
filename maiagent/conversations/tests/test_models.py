"""
檔案說明: 測試模型
Writer: Qian
"""

import pytest
from django.utils import timezone

from maiagent.ai_modules.models import Scene
from maiagent.conversations.models import Conversation
from maiagent.conversations.models import Message
from maiagent.core.models import ConversationStatus
from maiagent.core.models import MessageRole
from maiagent.core.models import RoutingStrategy
from maiagent.users.tests.factories import UserFactory


@pytest.mark.django_db
class TestConversationModel:
    """
    測試對話模型
    """

    conversation_class = Conversation
    conversation_status_class = ConversationStatus
    routing_strategy_class = RoutingStrategy
    scene_class = Scene

    ROUTING_STRATEGY_NAME = "權重"
    ROUTING_STRATEGY_CODE = "weight"
    SCENE_NAME = "test_name"
    SCENE_CODE = "test_code"
    STATUS_NAME = "處理中"
    STATUS_CODE = "processing"

    def _create_conversation(self):
        """
        建立測試對話
        """

        user = UserFactory()
        routing_strategy = self.routing_strategy_class.objects.create(
            name=self.ROUTING_STRATEGY_NAME,
            code=self.ROUTING_STRATEGY_CODE,
        )

        scene = self.scene_class.objects.create(
            name=self.SCENE_NAME,
            code=self.SCENE_CODE,
            routing_strategy=routing_strategy,
        )

        conversation_status = self.conversation_status_class.objects.create(
            name=self.STATUS_NAME,
            code=self.STATUS_CODE,
        )

        return (
            self.conversation_class.objects.create(
                user=user,
                scene=scene,
                status=conversation_status,
            ),
            user,
            scene,
            conversation_status,
        )

    def test_can_create_conversation(self):
        """
        測試建立對話
        """

        conversation, user, scene, status = self._create_conversation()

        assert conversation.id is not None
        assert conversation.user == user
        assert conversation.scene == scene
        assert conversation.status == status

    def test_name_is_optional(self):
        """
        測試名稱欄位選填
        """

        conversation, _, _, _ = self._create_conversation()

        assert conversation.name == ""

    def test_is_deleted_defaults_to_false(self):
        """
        測試刪除狀態預設為 False
        """

        conversation, _, _, _ = self._create_conversation()

        assert conversation.is_deleted is False

    def test_deleted_at_defaults_to_none(self):
        """
        測試刪除時間預設為空
        """

        conversation, _, _, _ = self._create_conversation()

        assert conversation.deleted_at is None

    def test_created_at_and_updated_at_are_auto_generated(self):
        """
        測試創建時間與更新時間資料是自動建立
        """

        conversation, _, _, _ = self._create_conversation()

        assert conversation.created_at is not None
        assert conversation.updated_at is not None
        assert conversation.created_at <= timezone.now()


@pytest.mark.django_db
class TestMessageModel:
    """
    測試訊息模型
    """

    conversation_class = Conversation
    conversation_status_class = ConversationStatus
    message_class = Message
    message_role_class = MessageRole
    routing_strategy_class = RoutingStrategy
    scene_class = Scene

    ROUTING_STRATEGY_NAME = "權重"
    ROUTING_STRATEGY_CODE = "weight"
    SCENE_NAME = "test_name"
    SCENE_CODE = "test_code"
    STATUS_NAME = "處理中"
    STATUS_CODE = "processing"
    ROLE_NAME = "使用者"
    ROLE_CODE = "user"

    TEST_CONTENT = "test_message"

    def _create_message(self):
        """
        建立測試對話
        """

        user = UserFactory()
        routing_strategy = self.routing_strategy_class.objects.create(
            name=self.ROUTING_STRATEGY_NAME,
            code=self.ROUTING_STRATEGY_CODE,
        )

        scene = self.scene_class.objects.create(
            name=self.SCENE_NAME,
            code=self.SCENE_CODE,
            routing_strategy=routing_strategy,
        )

        conversation_status = self.conversation_status_class.objects.create(
            name=self.STATUS_NAME,
            code=self.STATUS_CODE,
        )

        conversation = self.conversation_class.objects.create(
            user=user,
            scene=scene,
            status=conversation_status,
        )

        role = self.message_role_class.objects.create(
            name=self.ROLE_NAME,
            code=self.ROLE_CODE,
        )

        return (
            self.message_class.objects.create(
                conversation=conversation,
                role=role,
                content=self.TEST_CONTENT,
            ),
            conversation,
            role,
        )

    def test_can_create_message(self):
        """
        測試建立訊息
        """

        message, conversation, role = self._create_message()

        assert message.id is not None
        assert message.conversation == conversation
        assert message.role == role
        assert message.content == self.TEST_CONTENT

    def test_from_id_is_optional(self):
        """
        測試關聯欄位選填
        """

        message, _, _ = self._create_message()

        assert message.from_id is None

    def test_ai_module_is_optional(self):
        """
        測試AI模組欄位選填
        """

        message, _, _ = self._create_message()

        assert message.ai_module is None

    def test_ai_responded_at_is_optional(self):
        """
        測試AI回復時間欄位選填
        """

        message, _, _ = self._create_message()

        assert message.ai_responded_at is None

    def test_is_deleted_defaults_to_false(self):
        """
        測試刪除狀態預設為 False
        """

        message, _, _ = self._create_message()

        assert message.is_deleted is False

    def test_deleted_at_defaults_to_none(self):
        """
        測試刪除時間預設為空
        """

        message, _, _ = self._create_message()

        assert message.deleted_at is None

    def test_created_at_and_updated_at_are_auto_generated(self):
        """
        測試創建時間與更新時間資料是自動建立
        """

        message, _, _ = self._create_message()

        assert message.created_at is not None
        assert message.updated_at is not None
        assert message.created_at <= timezone.now()
