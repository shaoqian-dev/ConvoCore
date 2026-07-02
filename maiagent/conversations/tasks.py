"""
檔案說明: Conversation 非同步任務
Writer: Qian
"""

import logging

from celery import shared_task
from django.utils import timezone

from maiagent.ai_modules.strategies import STRATEGY_MAP

logger = logging.getLogger(__name__)


def _write_event_log(
    message,
    level_code,
    task_id=None,
    traceback=None,
):
    """
    寫入事件日誌至資料庫
    """

    try:
        # pylint: disable=import-outside-toplevel
        from maiagent.audit.models import EventLog
        from maiagent.core.models import EventSource
        from maiagent.core.models import LogLevel

        level = LogLevel.objects.get(code=level_code)
        source = EventSource.objects.get(code="celery")

        EventLog.objects.create(
            level=level,
            source=source,
            message=message,
            task_id=task_id,
            traceback=traceback,
        )

    # pylint: disable=broad-exception-caught
    except Exception:
        logger.exception("寫入 EventLog 失敗")


@shared_task(bind=True)
def generate_ai_response(
    self,
    conversation_id: int,
    message_id: int,
) -> None:
    """
    非同步呼叫 AI 模型產生回覆

    Args:
        conversation_id: 對話 ID
        message_id: 使用者訊息 ID
    """

    # pylint: disable=import-outside-toplevel
    from maiagent.ai_modules.models import SceneAIModule
    from maiagent.conversations.models import Conversation
    from maiagent.conversations.models import Message
    from maiagent.core.models import ConversationStatus
    from maiagent.core.models import MessageRole

    task_id = self.request.id

    try:
        conversation = Conversation.objects.get(id=conversation_id)
        user_message = Message.objects.get(id=message_id)

        _write_event_log(
            message=f"開始處理對話 {conversation_id} 的 AI 回覆",
            level_code="info",
            task_id=task_id,
        )

        # 取得場景對應的 AIModule
        scene_ai_module = (
            SceneAIModule.objects.filter(
                scene=conversation.scene,
                is_active=True,
            )
            .select_related("ai_module")
            .first()
        )

        if not scene_ai_module:
            error_msg = f"Scene {conversation.scene.code} 沒有綁定任何 AIModule"
            logger.error(error_msg)
            _write_event_log(message=error_msg, level_code="error", task_id=task_id)
            return

        ai_module = scene_ai_module.ai_module
        strategy_class = STRATEGY_MAP.get(ai_module.code)

        if not strategy_class:
            error_msg = f"找不到 AIModule code={ai_module.code} 對應的 Strategy"
            logger.error(error_msg)
            _write_event_log(message=error_msg, level_code="error", task_id=task_id)
            return

        # 呼叫 AI 產生回覆
        strategy = strategy_class()
        ai_response = strategy.generate(user_message.content)

        # 取得 assistant role
        assistant_role = MessageRole.objects.get(code="assistant")

        # 建立 AI 回覆訊息
        now = timezone.now()
        Message.objects.create(
            conversation=conversation,
            role=assistant_role,
            content=ai_response,
            from_id=user_message,
            ai_module=ai_module,
            ai_responded_at=now,
        )

        # 更新對話狀態為已完成
        completed_status = ConversationStatus.objects.get(code="completed")
        conversation.status = completed_status
        conversation.save()

        _write_event_log(
            message=f"對話 {conversation_id} 的 AI 回覆成功完成",
            level_code="info",
            task_id=task_id,
        )

    except Exception as e:
        error_msg = f"generate_ai_response 發生錯誤: {e}"
        logger.exception(error_msg)
        _write_event_log(
            message=error_msg,
            level_code="error",
            task_id=task_id,
            traceback=str(e),
        )

        raise
