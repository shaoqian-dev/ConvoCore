"""
檔案說明: 測試模型
Writer: Qian
"""

import pytest
from django.utils import timezone

from maiagent.audit.models import EventLog
from maiagent.audit.models import ModifyLog
from maiagent.core.models import EventSource
from maiagent.core.models import LogLevel


@pytest.mark.django_db
class TestModifyLogModel:
    """
    測試異動日誌模型
    """

    modify_log_class = ModifyLog

    ACTION = "CREATE"
    MODEL = "USER"
    OBJECT_ID = 1

    def _create_modify_log(self):
        """
        建立測試用的 modify log
        """

        return self.modify_log_class.objects.create(
            action=self.ACTION,
            model_name=self.MODEL,
            object_id=self.OBJECT_ID,
        )

    def test_can_create_modify_log(self):
        """
        測試建立資料
        """

        modify_log = self._create_modify_log()

        assert modify_log.id is not None
        assert modify_log.action == self.ACTION
        assert modify_log.model_name == self.MODEL
        assert modify_log.object_id == self.OBJECT_ID

    def test_user_is_optional(self):
        """
        測試使用者欄位選填
        """

        modify_log = self._create_modify_log()

        assert modify_log.user is None

    def test_before_and_after_are_optional(self):
        """
        測試 before 與 after 欄位選填
        """

        modify_log = self._create_modify_log()

        assert modify_log.before is None
        assert modify_log.after is None

    def test_ip_address_and_user_agent_are_optional(self):
        """
        測試 ip_address 與 user_agent 欄位選填
        """

        modify_log = self._create_modify_log()

        assert modify_log.ip_address == ""
        assert modify_log.user_agent == ""

    def test_created_at_and_updated_at_are_auto_generated(self):
        """
        測試創建時間與更新時間資料是自動建立
        """

        modify_log = self._create_modify_log()

        assert modify_log.created_at is not None
        assert modify_log.updated_at is not None
        assert modify_log.created_at <= timezone.now()


@pytest.mark.django_db
class TestEventLogModel:
    """
    測試事件日誌模型
    """

    event_log_class = EventLog
    event_source_class = EventSource
    log_level_class = LogLevel

    SOURCE_NAME = "Celery"
    SOURCE_CODE = "celery"
    LEVEL_NAME = "資訊"
    LEVEL_CODE = "info"

    MESSAGE = "測試事件日誌"

    def _create_event_log(self):
        """
        建立測試用的 event log
        """

        event_source = self.event_source_class.objects.create(
            name=self.SOURCE_NAME,
            code=self.SOURCE_CODE,
        )

        log_level = self.log_level_class.objects.create(
            name=self.LEVEL_NAME,
            code=self.LEVEL_CODE,
        )

        return (
            self.event_log_class.objects.create(
                level=log_level,
                source=event_source,
                message=self.MESSAGE,
            ),
            event_source,
            log_level,
        )

    def test_can_create_modify_log(self):
        """
        測試建立資料
        """

        event_log, event_source, log_level = self._create_event_log()

        assert event_log.id is not None
        assert event_log.source == event_source
        assert event_log.level == log_level
        assert event_log.message == self.MESSAGE

    def test_user_is_optional(self):
        """
        測試使用者欄位選填
        """

        event_log, _, _ = self._create_event_log()

        assert event_log.user is None

    def test_task_id_is_optional(self):
        """
        測試背景任務 ID 欄位選填
        """

        event_log, _, _ = self._create_event_log()

        assert event_log.task_id == ""

    def test_traceback_is_optional(self):
        """
        測試錯誤堆疊欄位選填
        """

        event_log, _, _ = self._create_event_log()

        assert event_log.traceback == ""

    def test_ip_address_is_optional(self):
        """
        測試 ip_address 欄位選填
        """

        event_log, _, _ = self._create_event_log()

        assert event_log.ip_address == ""

    def test_created_at_and_updated_at_are_auto_generated(self):
        """
        測試創建時間與更新時間資料是自動建立
        """

        event_log, _, _ = self._create_event_log()

        assert event_log.created_at is not None
        assert event_log.updated_at is not None
        assert event_log.created_at <= timezone.now()
