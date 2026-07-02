"""
檔案說明: 測試 Celery Task
Writer: Qian
"""

import pytest
from django.core.management import call_command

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


@pytest.mark.django_db(transaction=True)
class TestCeleryTask:
    """
    測試背景任務
    """

    # pylint: disable=no-value-for-parameter

    @pytest.fixture(autouse=True)
    def load_fixtures(self):
        """
        載入資料
        """

        call_command("loaddata", "maiagent/fixtures/initial_data.json")

    def _create_conversation_with_message(self):
        """
        建立測試用的對話與使用者訊息
        """

        user = UserFactory()

        routing_strategy = RoutingStrategy.objects.create(
            name="固定",
            code="fixed",
        )

        scene = Scene.objects.create(
            name="客服",
            code="customer_service",
            routing_strategy=routing_strategy,
        )

        ai_module = AIModule.objects.create(
            name="Mock AI",
            code="mock",
            api_path="mock_path",
            api_key_env_name="MOCK_API_KEY",
            is_default=True,
        )

        SceneAIModule.objects.create(
            scene=scene,
            ai_module=ai_module,
            weight=10,
            priority=1,
        )

        processing_status = ConversationStatus.objects.get(code="processing")
        user_role = MessageRole.objects.get(code="user")

        conversation = Conversation.objects.create(
            user=user,
            scene=scene,
            status=processing_status,
        )

        message = Message.objects.create(
            conversation=conversation,
            role=user_role,
            content="你好, 請問有什麼可以幫助你?",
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
