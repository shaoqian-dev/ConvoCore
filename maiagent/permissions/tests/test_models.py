"""
檔案說明: 測試模型
Writer: Qian
"""

import pytest
from django.db import IntegrityError

from maiagent.core.tests.test_models import BaseSoftDeleteEnumModelTest
from maiagent.permissions.models import Action
from maiagent.permissions.models import Module
from maiagent.permissions.models import Permission
from maiagent.permissions.models import Role


@pytest.mark.django_db
class TestModuleModel(BaseSoftDeleteEnumModelTest):
    """
    測試模組模型
    """

    model_class = Module
    TEST_NAME = "對話管理"
    TEST_CODE = "conversation"


@pytest.mark.django_db
class TestActionModel(BaseSoftDeleteEnumModelTest):
    """
    測試操作模型
    """

    model_class = Action
    TEST_NAME = "新增"
    TEST_CODE = "create"


@pytest.mark.django_db
class TestRoleModel(BaseSoftDeleteEnumModelTest):
    """
    測試角色模型
    """

    model_class = Role
    TEST_NAME = "管理員"
    TEST_CODE = "admin"


@pytest.mark.django_db
class TestPermissionModel:
    """
    測試權限模型
    """

    action_class = Action
    module_class = Module
    permission_class = Permission

    ACTION_NAME = "新增"
    ACTION_CODE = "create"
    MODULE_NAME = "對話管理"
    MODULE_CODE = "conversation"

    def _create_module_and_action(self):
        """
        建立測試用的 module 與 action
        """

        module = self.module_class.objects.create(
            name=self.MODULE_NAME,
            code=self.MODULE_CODE,
        )

        action = self.action_class.objects.create(
            name=self.ACTION_NAME,
            code=self.ACTION_CODE,
        )

        return module, action

    def test_can_create_permission(self):
        """
        測試建立權限
        """

        module, action = self._create_module_and_action()
        permission = self.permission_class.objects.create(module=module, action=action)

        assert permission.id is not None
        assert permission.module == module
        assert permission.action == action

    def test_name_is_auto_generated_from_module_and_action(self):
        """
        測試 name 由 module 與 action 自動組合產生
        """

        module, action = self._create_module_and_action()
        permission = self.permission_class.objects.create(module=module, action=action)

        assert permission.name == f"{self.MODULE_NAME}-{self.ACTION_NAME}"

    def test_code_is_auto_generated_from_module_and_action(self):
        """
        測試 code 由 module 與 action 自動組合產生
        """

        module, action = self._create_module_and_action()
        permission = self.permission_class.objects.create(module=module, action=action)

        assert permission.code == f"{self.MODULE_CODE}_{self.ACTION_CODE}"

    def test_module_and_action_combination_must_be_unique(self):
        """
        測試相同的 module 與 action 組合不可重複建立
        """

        module, action = self._create_module_and_action()
        self.permission_class.objects.create(module=module, action=action)

        with pytest.raises(IntegrityError):
            self.permission_class.objects.create(module=module, action=action)

    def test_is_active_defaults_to_true(self):
        """
        測試啟用狀態預設為 True
        """

        module, action = self._create_module_and_action()
        permission = self.permission_class.objects.create(module=module, action=action)

        assert permission.is_active is True

    def test_is_deleted_defaults_to_false(self):
        """
        測試刪除狀態預設為 False
        """

        module, action = self._create_module_and_action()
        permission = self.permission_class.objects.create(module=module, action=action)

        assert permission.is_deleted is False
