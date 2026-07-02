"""
檔案說明: 測試 Celery Task
Writer: Qian
"""

import pytest
from unittest.mock import patch

from maiagent.ai_modules.models import AIModule
from maiagent.ai_modules.models import Scene
from maiagent.ai_modules.models import SceneAIModule
from maiagent.conversations.models import Conversation
from maiagent.conversations.models import Message
from maiagent.conversations.tasks import generate_ai_response
from maiagent.core.models import ConversationStatus
from maiagent.core.models import MessageRole
from maiagent.core.models import RoutingStrategy
from maiagent.users.tests.factories import UserFactory


@pytest.mark.django_db
class TestCeleryTask:
    """
    測試背景任務
    """

    def _create_conversation_with_message(self):
        """
        建立測試用的對話與使用者訊息
        """

        # 建立使用者
        user = UserFactory()

        # 建立路由策略
        routing_strategy = RoutingStrategy.objects.create(
            name="固定",
            code="fixed",
        )

        # 建立場警
        scene = Scene.objects.create(
            name="客服",
            code="customer_service",
            routing_strategy=routing_strategy,
        )

        # 建立AI模組
        ai_module = AIModule.objects.create(
            name="Mock AI",
            code="mock",
            api_path="mock_path",
            api_key_env_name="MOCK_API_KEY",
            is_default=True,
        )

        # 設置場景與AI模組關係
        SceneAIModule.objects.create(
            scene=scene,
            ai_module=ai_module,
            weight=10,
            priority=1,
        )

        # 建立處理狀態
        processing_status = ConversationStatus.objects.create(
            name="處理中",
            code="processing",
        )

        # 設置完成狀態
        ConversationStatus.objects.create(
            name="已完成",
            code="completed",
        )

        # 建立訊息角色
        user_role = MessageRole.objects.create(
            name="使用者",
            code="user",
        )

        # 建立角色
        MessageRole.objects.create(
            name="助理",
            code="assistant",
        )

        # 建立對話
        conversation = Conversation.objects.create(
            user=user,
            scene=scene,
            status=processing_status,
        )

        # 建立訊息
        message = Message.objects.create(
            conversation=conversation,
            role=user_role,
            content="你好，請問有什麼可以幫助你？",
        )

        return conversation, message

    def test_ai_response_message_is_created(self):
        """
        測試執行完後 AI 回覆訊息被建立
        """

        conversation, message = self._create_conversation_with_message()

        generate_ai_response(conversation.id, message.id)

        assert Message.objects.filter(
            conversation=conversation,
            role__code="assistant",
        ).exists()

    def test_ai_responded_at_is_set(self):
        """
        測試 AI 回覆時間被設定
        """

        conversation, message = self._create_conversation_with_message()

        generate_ai_response(conversation.id, message.id)

        ai_message = Message.objects.get(
            conversation=conversation,
            role__code="assistant",
        )

        assert ai_message.ai_responded_at is not None

    def test_conversation_status_is_completed(self):
        """
        測試對話狀態更新為已完成
        """

        conversation, message = self._create_conversation_with_message()

        generate_ai_response(conversation.id, message.id)

        conversation.refresh_from_db()
        assert conversation.status.code == "completed"
