"""
檔案說明: 測試模型
Writer: Qian
"""

import pytest
from django.db import IntegrityError
from django.utils import timezone

from maiagent.core.models import AccountStatus
from maiagent.core.models import ConversationStatus
from maiagent.core.models import MessageRole


@pytest.mark.django_db
class TestAccountStatusModel:
    """
    測試帳戶狀態模型
    """

    def test_can_create_account_status(self):
        """
        測試建立帳戶狀態
        """

        status = AccountStatus.objects.create(name="啟用", code="active")

        assert status.id is not None
        assert status.name == "啟用"
        assert status.code == "active"

    def test_description_is_optional(self):
        """
        測試備註欄位選填
        """

        status = AccountStatus.objects.create(name="啟用", code="active")

        assert status.description == ""

    def test_created_at_and_updated_at_are_auto_generated(self):
        """
        測試創建時間與更新時間資料是自動建立
        """

        status = AccountStatus.objects.create(name="啟用", code="active")

        assert status.created_at is not None
        assert status.updated_at is not None
        assert status.created_at <= timezone.now()

    def test_code_must_be_unique(self):
        """
        測試code為唯一值
        """

        AccountStatus.objects.create(name="啟用", code="active")

        with pytest.raises(IntegrityError):
            AccountStatus.objects.create(name="重複", code="active")

    def test_str_returns_name(self):
        """
        測試將物件轉為字串時, 回傳值為 name 欄位
        """

        status = AccountStatus.objects.create(name="啟用", code="active")

        assert str(status) == "啟用"


@pytest.mark.django_db
class TestConversationStatusModel:
    """
    測試對話狀態模型
    """

    def test_can_create_conversation_status(self):
        """
        測試建立對話狀態
        """

        status = ConversationStatus.objects.create(
            name="處理中",
            code="processing",
        )

        assert status.id is not None
        assert status.name == "處理中"
        assert status.code == "processing"

    def test_description_is_optional(self):
        """
        測試備註欄位選填
        """

        status = ConversationStatus.objects.create(
            name="處理中",
            code="processing",
        )

        assert status.description == ""

    def test_created_at_and_updated_at_are_auto_generated(self):
        """
        測試創建時間與更新時間資料是自動建立
        """

        status = ConversationStatus.objects.create(
            name="處理中",
            code="processing",
        )

        assert status.created_at is not None
        assert status.updated_at is not None
        assert status.created_at <= timezone.now()

    def test_code_must_be_unique(self):
        """
        測試code為唯一值
        """

        ConversationStatus.objects.create(name="處理中", code="processing")

        with pytest.raises(IntegrityError):
            ConversationStatus.objects.create(name="重複", code="processing")

    def test_str_returns_name(self):
        """
        測試將物件轉為字串時, 回傳值為 name 欄位
        """

        status = ConversationStatus.objects.create(
            name="處理中",
            code="processing",
        )

        assert str(status) == "處理中"


@pytest.mark.django_db
class TestMessageRoleModel:
    """
    測試訊息角色模型
    """

    TEST_NAME = "使用者"
    TEST_CODE = "user"

    def test_can_create_message_role(self):
        """
        測試建立訊息角色
        """

        status = MessageRole.objects.create(
            name=self.TEST_NAME,
            code=self.TEST_CODE,
        )

        assert status.id is not None
        assert status.name == self.TEST_NAME
        assert status.code == self.TEST_CODE

    def test_description_is_optional(self):
        """
        測試備註欄位選填
        """

        status = MessageRole.objects.create(
            name=self.TEST_NAME,
            code=self.TEST_CODE,
        )

        assert status.description == ""

    def test_created_at_and_updated_at_are_auto_generated(self):
        """
        測試創建時間與更新時間資料是自動建立
        """

        status = MessageRole.objects.create(
            name=self.TEST_NAME,
            code=self.TEST_CODE,
        )

        assert status.created_at is not None
        assert status.updated_at is not None
        assert status.created_at <= timezone.now()

    def test_code_must_be_unique(self):
        """
        測試code為唯一值
        """

        MessageRole.objects.create(name=self.TEST_NAME, code=self.TEST_CODE)

        with pytest.raises(IntegrityError):
            MessageRole.objects.create(name="重複", code=self.TEST_CODE)

    def test_str_returns_name(self):
        """
        測試將物件轉為字串時, 回傳值為 name 欄位
        """

        status = MessageRole.objects.create(
            name=self.TEST_NAME,
            code=self.TEST_CODE,
        )

        assert str(status) == self.TEST_NAME
