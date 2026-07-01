"""
檔案說明: 測試模型
Writer: Qian
"""

import pytest
from django.db import IntegrityError
from django.utils import timezone

from maiagent.ai_modules.models import AIModule
from maiagent.ai_modules.models import Scene
from maiagent.core.models import RoutingStrategy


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


@pytest.mark.django_db
class TestSceneModel:
    """
    測試場景模型
    """

    routing_strategy_class = RoutingStrategy

    ROUTING_STRATEGY_NAME = "權重"
    ROUTING_STRATEGY_CODE = "weight"

    TEST_NAME = "test_name"
    TEST_CODE = "test_code"

    def _create_scene(self):
        """
        建立測試用的場景
        """

        routing_strategy = self.routing_strategy_class.objects.create(
            name=self.ROUTING_STRATEGY_NAME,
            code=self.ROUTING_STRATEGY_CODE,
        )

        return Scene.objects.create(
            name=self.TEST_NAME,
            code=self.TEST_CODE,
            routing_strategy=routing_strategy,
        ), routing_strategy

    def test_can_create_scene(self):
        """
        測試建立場景
        """

        scene, routing_strategy = self._create_scene()

        assert scene.id is not None
        assert scene.name == self.TEST_NAME
        assert scene.code == self.TEST_CODE
        assert scene.routing_strategy == routing_strategy

    def test_description_is_optional(self):
        """
        測試備註欄位選填
        """

        scene, _ = self._create_scene()

        assert scene.description == ""

    def test_created_at_and_updated_at_are_auto_generated(self):
        """
        測試創建時間與更新時間資料是自動建立
        """

        scene, _ = self._create_scene()

        assert scene.created_at is not None
        assert scene.updated_at is not None
        assert scene.created_at <= timezone.now()

    def test_code_must_be_unique(self):
        """
        測試code為唯一值
        """

        _, routing_strategy = self._create_scene()

        with pytest.raises(IntegrityError):
            Scene.objects.create(
                name="重複",
                code=self.TEST_CODE,
                routing_strategy=routing_strategy,
            )

    def test_str_returns_name(self):
        """
        測試將物件轉為字串時, 回傳值為 name 欄位
        """

        scene, _ = self._create_scene()

        assert str(scene) == self.TEST_NAME

    def test_is_active_defaults_to_true(self):
        """
        測試啟用狀態預設為 True
        """

        scene, _ = self._create_scene()

        assert scene.is_active is True

    def test_is_deleted_defaults_to_false(self):
        """
        測試刪除狀態預設為 False
        """

        scene, _ = self._create_scene()

        assert scene.is_deleted is False

    def test_deleted_at_defaults_to_none(self):
        """
        測試刪除時間預設為空
        """

        scene, _ = self._create_scene()

        assert scene.deleted_at is None
