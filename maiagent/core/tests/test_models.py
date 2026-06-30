"""
檔案說明: 測試模型
Writer: Qian
"""

import pytest
from django.db import IntegrityError
from django.utils import timezone

from maiagent.core.models import AccountStatus
from maiagent.core.models import ConversationStatus
from maiagent.core.models import EventSource
from maiagent.core.models import GroupPost
from maiagent.core.models import GroupSide
from maiagent.core.models import LoginType
from maiagent.core.models import LogLevel
from maiagent.core.models import MessageRole
from maiagent.core.models import RoutingStrategy


class BaseEnumModelTest:
    """
    共用 Enum 類資料表的測試邏輯, 子類別需定義 model_class, TEST_NAME, TEST_CODE
    """

    model_class = None
    TEST_NAME = None
    TEST_CODE = None

    def test_can_create(self):
        """
        測試建立資料
        """

        instance = self.model_class.objects.create(
            name=self.TEST_NAME,
            code=self.TEST_CODE,
        )

        assert instance.id is not None
        assert instance.name == self.TEST_NAME
        assert instance.code == self.TEST_CODE

    def test_description_is_optional(self):
        """
        測試備註欄位選填
        """

        instance = self.model_class.objects.create(
            name=self.TEST_NAME,
            code=self.TEST_CODE,
        )

        assert instance.description == ""

    def test_created_at_and_updated_at_are_auto_generated(self):
        """
        測試創建時間與更新時間資料是自動建立
        """

        instance = self.model_class.objects.create(
            name=self.TEST_NAME,
            code=self.TEST_CODE,
        )

        assert instance.created_at is not None
        assert instance.updated_at is not None
        assert instance.created_at <= timezone.now()

    def test_code_must_be_unique(self):
        """
        測試code為唯一值
        """

        self.model_class.objects.create(name=self.TEST_NAME, code=self.TEST_CODE)

        with pytest.raises(IntegrityError):
            self.model_class.objects.create(name="重複", code=self.TEST_CODE)

    def test_str_returns_name(self):
        """
        測試將物件轉為字串時, 回傳值為 name 欄位
        """

        instance = self.model_class.objects.create(
            name=self.TEST_NAME,
            code=self.TEST_CODE,
        )

        assert str(instance) == self.TEST_NAME


@pytest.mark.django_db
class TestAccountStatusModel(BaseEnumModelTest):
    """
    測試帳戶狀態模型
    """

    model_class = AccountStatus
    TEST_NAME = "啟用"
    TEST_CODE = "active"


@pytest.mark.django_db
class TestConversationStatusModel(BaseEnumModelTest):
    """
    測試對話狀態模型
    """

    model_class = ConversationStatus
    TEST_NAME = "處理中"
    TEST_CODE = "processing"


@pytest.mark.django_db
class TestMessageRoleModel(BaseEnumModelTest):
    """
    測試訊息角色模型
    """

    model_class = MessageRole
    TEST_NAME = "使用者"
    TEST_CODE = "user"


@pytest.mark.django_db
class TestLoginTypeModel(BaseEnumModelTest):
    """
    測試登入類型模型
    """

    model_class = LoginType
    TEST_NAME = "帳號密碼"
    TEST_CODE = "password"


@pytest.mark.django_db
class TestLogLevelModel(BaseEnumModelTest):
    """
    測試日誌層級模型
    """

    model_class = LogLevel
    TEST_NAME = "資訊"
    TEST_CODE = "info"


@pytest.mark.django_db
class TestRoutingStrategyModel(BaseEnumModelTest):
    """
    測試路由策略模型
    """

    model_class = RoutingStrategy
    TEST_NAME = "權重"
    TEST_CODE = "weight"


@pytest.mark.django_db
class TestGroupSideModel(BaseEnumModelTest):
    """
    測試群組方模型
    """

    model_class = GroupSide
    TEST_NAME = "內部"
    TEST_CODE = "internal"


@pytest.mark.django_db
class TestGroupPostModel(BaseEnumModelTest):
    """
    測試群組職務模型
    """

    model_class = GroupPost
    TEST_NAME = "管理者"
    TEST_CODE = "Manager"


@pytest.mark.django_db
class TestEventSourceModel(BaseEnumModelTest):
    """
    測試事件來源模型
    """

    model_class = EventSource
    TEST_NAME = "Celery"
    TEST_CODE = "celery"


class BaseSoftDeleteEnumModelTest(BaseEnumModelTest):
    """
    共用軟刪除 Enum 類資料表的測試邏輯
    """

    def test_is_active_defaults_to_true(self):
        """
        測試啟用狀態預設為 True
        """

        instance = self.model_class.objects.create(
            name=self.TEST_NAME,
            code=self.TEST_CODE,
        )

        assert instance.is_active is True

    def test_is_deleted_defaults_to_false(self):
        """
        測試刪除狀態預設為 False
        """

        instance = self.model_class.objects.create(
            name=self.TEST_NAME,
            code=self.TEST_CODE,
        )

        assert instance.is_deleted is False

    def test_deleted_at_defaults_to_none(self):
        """
        測試刪除時間預設為空
        """

        instance = self.model_class.objects.create(
            name=self.TEST_NAME,
            code=self.TEST_CODE,
        )

        assert instance.deleted_at is None
