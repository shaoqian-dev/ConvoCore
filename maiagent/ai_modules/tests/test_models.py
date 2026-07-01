"""
檔案說明: 測試模型
Writer: Qian
"""

import pytest
from django.db import IntegrityError
from django.utils import timezone

from maiagent.ai_modules.models import AIModule


@pytest.mark.django_db
class TestAIModuleModel:
    """
    測試AI模型
    """

    TEST_NAME = "gpt"
    TEST_CODE = "open_ai"
    TEST_API_PATH = "test_path"
    TEST_API_KEY_ENV_NAME = "test_env"

    def _create_ai_module(self):
        """
        測試建立資料
        """

        return AIModule.objects.create(
            name=self.TEST_NAME,
            code=self.TEST_CODE,
            api_path=self.TEST_API_PATH,
            api_key_env_name=self.TEST_API_KEY_ENV_NAME,
        )

    def test_can_create(self):
        """
        測試建立資料
        """

        ai_module = self._create_ai_module()

        assert ai_module.id is not None
        assert ai_module.name == self.TEST_NAME
        assert ai_module.code == self.TEST_CODE
        assert ai_module.api_path == self.TEST_API_PATH
        assert ai_module.api_key_env_name == self.TEST_API_KEY_ENV_NAME

    def test_default_prompt_is_optional(self):
        """
        測試預設提示詞欄位選填
        """

        ai_module = self._create_ai_module()

        assert ai_module.default_prompt == ""

    def test_bool_columns_default(self):
        """
        測試布林欄位預設值
        """

        ai_module = self._create_ai_module()

        assert ai_module.is_default is False
        assert ai_module.is_active is True
        assert ai_module.is_deleted is False

    def test_created_at_and_updated_at_are_auto_generated(self):
        """
        測試創建時間與更新時間資料是自動建立
        """

        ai_module = self._create_ai_module()

        assert ai_module.created_at is not None
        assert ai_module.updated_at is not None
        assert ai_module.created_at <= timezone.now()

    def test_code_must_be_unique(self):
        """
        測試code為唯一值
        """

        self._create_ai_module()

        with pytest.raises(IntegrityError):
            AIModule.objects.create(
                name="重複",
                code=self.TEST_CODE,
                api_path=self.TEST_API_PATH,
                api_key_env_name=self.TEST_API_KEY_ENV_NAME,
            )

    def test_deleted_at_defaults_to_none(self):
        """
        測試刪除時間預設為空
        """

        ai_module = self._create_ai_module()

        assert ai_module.deleted_at is None

    def test_str_returns_name(self):
        """
        測試將物件轉為字串時, 回傳值為 name 欄位
        """

        ai_module = self._create_ai_module()

        assert str(ai_module) == self.TEST_NAME
