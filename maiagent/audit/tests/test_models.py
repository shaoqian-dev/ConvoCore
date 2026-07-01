"""
檔案說明: 測試模型
Writer: Qian
"""

import pytest
from django.utils import timezone

from maiagent.audit.models import ModifyLog


@pytest.mark.django_db
class TestModifyLogModel:
    """
    測試異動日製模型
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
