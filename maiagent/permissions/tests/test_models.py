"""
檔案說明: 測試模型
Writer: Qian
"""

import pytest
from django.db import IntegrityError
from django.utils import timezone

from maiagent.core.models import GroupPost
from maiagent.core.models import GroupSide
from maiagent.core.tests.test_models import BaseSoftDeleteEnumModelTest
from maiagent.permissions.models import Action
from maiagent.permissions.models import Module
from maiagent.permissions.models import Permission
from maiagent.permissions.models import Role
from maiagent.permissions.models import RolePermission
from maiagent.permissions.models import UserGroup
from maiagent.permissions.models import UserGroupMembership
from maiagent.permissions.models import UserGroupRole
from maiagent.users.tests.factories import UserFactory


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


@pytest.mark.django_db
class TestUserGroupModel:
    """
    測試使用者群組模型
    """

    side_class = GroupSide
    post_class = GroupPost
    group_class = UserGroup

    SIDE_NAME = "內部"
    SIDE_CODE = "internal"
    POST_NAME = "客服人員"
    POST_CODE = "agent"

    TEST_NAME = "客服"
    TEST_CODE = "customer_service"

    def _create_user_group(self):
        """
        建立測試用的 UserGroup (含必要的 side、post 外鍵)
        """

        side = self.side_class.objects.create(name=self.SIDE_NAME, code=self.SIDE_CODE)
        post = self.post_class.objects.create(name=self.POST_NAME, code=self.POST_CODE)

        return (
            self.group_class.objects.create(
                name=self.TEST_NAME,
                code=self.TEST_CODE,
                side=side,
                post=post,
            ),
            side,
            post,
        )

    def test_can_create_user_group(self):
        """
        測試建立使用者群組
        """

        user_group, side, post = self._create_user_group()

        assert user_group.id is not None
        assert user_group.side == side
        assert user_group.post == post

    def test_description_is_optional(self):
        """
        測試備註欄位選填
        """

        user_group, _, _ = self._create_user_group()

        assert user_group.description == ""

    def test_created_at_and_updated_at_are_auto_generated(self):
        """
        測試創建時間與更新時間資料是自動建立
        """

        user_group, _, _ = self._create_user_group()

        assert user_group.created_at is not None
        assert user_group.updated_at is not None
        assert user_group.created_at <= timezone.now()

    def test_code_must_be_unique(self):
        """
        測試code為唯一值
        """

        side = self.side_class.objects.create(name=self.SIDE_NAME, code=self.SIDE_CODE)
        post = self.post_class.objects.create(name=self.POST_NAME, code=self.POST_CODE)

        self.group_class.objects.create(
            name=self.TEST_NAME,
            code=self.TEST_CODE,
            side=side,
            post=post,
        )

        with pytest.raises(IntegrityError):
            self.group_class.objects.create(
                name="重複",
                code=self.TEST_CODE,
                side=side,
                post=post,
            )

    def test_str_returns_name(self):
        """
        測試將物件轉為字串時, 回傳值為 name 欄位
        """

        user_group, _, _ = self._create_user_group()

        assert str(user_group) == self.TEST_NAME

    def test_is_active_defaults_to_true(self):
        """
        測試啟用狀態預設為 True
        """

        user_group, _, _ = self._create_user_group()

        assert user_group.is_active is True

    def test_is_deleted_defaults_to_false(self):
        """
        測試刪除狀態預設為 False
        """

        user_group, _, _ = self._create_user_group()

        assert user_group.is_deleted is False

    def test_deleted_at_defaults_to_none(self):
        """
        測試刪除時間預設為空
        """

        user_group, _, _ = self._create_user_group()

        assert user_group.deleted_at is None


@pytest.mark.django_db
class TestRolePermissionModel:
    """
    測試角色權限模型
    """

    role_class = Role
    permission_class = Permission
    role_permission_class = RolePermission

    ROLE_NAME = "管理者"
    ROLE_CODE = "admin"
    ACTION_NAME = "新增"
    ACTION_CODE = "create"
    MODULE_NAME = "對話管理"
    MODULE_CODE = "conversation"

    def _create_role_and_permission(self):
        """
        建立測試用的 role 與 permission
        """

        role = self.role_class.objects.create(
            name=self.ROLE_NAME,
            code=self.ROLE_CODE,
        )

        module = Module.objects.create(
            name=self.MODULE_NAME,
            code=self.MODULE_CODE,
        )

        action = Action.objects.create(
            name=self.ACTION_NAME,
            code=self.ACTION_CODE,
        )

        permission = self.permission_class.objects.create(
            module=module,
            action=action,
        )

        return role, permission

    def test_can_create_role_permission(self):
        """
        測試指派角色權限
        """

        role, permission = self._create_role_and_permission()
        role_permission = self.role_permission_class.objects.create(
            role=role,
            permission=permission,
        )

        assert role_permission.id is not None
        assert role_permission.role == role
        assert role_permission.permission == permission

    def test_role_and_permission_combination_must_be_unique(self):
        """
        測試相同的 role 與 permission 組合不可重複建立
        """

        role, permission = self._create_role_and_permission()
        self.role_permission_class.objects.create(role=role, permission=permission)

        with pytest.raises(IntegrityError):
            self.role_permission_class.objects.create(role=role, permission=permission)

    def test_created_at_and_updated_at_are_auto_generated(self):
        """
        測試創建時間與更新時間資料是自動建立
        """

        role, permission = self._create_role_and_permission()
        role_permission = self.role_permission_class.objects.create(
            role=role,
            permission=permission,
        )

        assert role_permission.created_at is not None
        assert role_permission.updated_at is not None
        assert role_permission.created_at <= timezone.now()


@pytest.mark.django_db
class TestUserGroupRoleModel:
    """
    測試群組角色模型
    """

    role_class = Role
    side_class = GroupSide
    post_class = GroupPost
    user_group_class = UserGroup
    user_group_role_class = UserGroupRole

    SIDE_NAME = "內部"
    SIDE_CODE = "internal"
    POST_NAME = "客服人員"
    POST_CODE = "agent"

    ROLE_NAME = "管理者"
    ROLE_CODE = "admin"
    GROUP_NAME = "客服"
    GROUP_CODE = "customer_service"

    def _create_user_group_and_role(self):
        """
        建立測試用的 user group 與 role
        """

        side = self.side_class.objects.create(name=self.SIDE_NAME, code=self.SIDE_CODE)
        post = self.post_class.objects.create(name=self.POST_NAME, code=self.POST_CODE)

        user_group = self.user_group_class.objects.create(
            name=self.GROUP_NAME,
            code=self.GROUP_CODE,
            side=side,
            post=post,
        )

        role = self.role_class.objects.create(
            name=self.ROLE_NAME,
            code=self.ROLE_CODE,
        )

        return user_group, role

    def test_can_create_user_group_role(self):
        """
        測試指派群組角色
        """

        user_group, role = self._create_user_group_and_role()
        user_group_role = self.user_group_role_class.objects.create(
            user_group=user_group,
            role=role,
        )

        assert user_group_role.id is not None
        assert user_group_role.user_group == user_group
        assert user_group_role.role == role

    def test_user_group_and_role_combination_must_be_unique(self):
        """
        測試相同的 role 與 user group 組合不可重複建立
        """

        user_group, role = self._create_user_group_and_role()
        self.user_group_role_class.objects.create(
            user_group=user_group,
            role=role,
        )

        with pytest.raises(IntegrityError):
            self.user_group_role_class.objects.create(
                user_group=user_group,
                role=role,
            )

    def test_created_at_and_updated_at_are_auto_generated(self):
        """
        測試創建時間與更新時間資料是自動建立
        """

        user_group, role = self._create_user_group_and_role()
        user_group_role = self.user_group_role_class.objects.create(
            user_group=user_group,
            role=role,
        )

        assert user_group_role.created_at is not None
        assert user_group_role.updated_at is not None
        assert user_group_role.created_at <= timezone.now()


@pytest.mark.django_db
class TestUserGroupMembershipModel:
    """
    測試群組組員模型
    """

    side_class = GroupSide
    post_class = GroupPost
    user_group_class = UserGroup
    user_group_membership_class = UserGroupMembership

    SIDE_NAME = "內部"
    SIDE_CODE = "internal"
    POST_NAME = "客服人員"
    POST_CODE = "agent"

    GROUP_NAME = "客服"
    GROUP_CODE = "customer_service"

    def _create_user_and_group(self):
        """
        建立測試用的使用者與群組
        """

        user = UserFactory()

        side = self.side_class.objects.create(name=self.SIDE_NAME, code=self.SIDE_CODE)
        post = self.post_class.objects.create(name=self.POST_NAME, code=self.POST_CODE)

        user_group = self.user_group_class.objects.create(
            name=self.GROUP_NAME,
            code=self.GROUP_CODE,
            side=side,
            post=post,
        )

        return user, user_group

    def test_can_create_user_group_role(self):
        """
        測試建立群組成員
        """

        user, user_group = self._create_user_and_group()
        obj = self.user_group_membership_class.objects.create(
            user=user,
            user_group=user_group,
        )

        assert obj.id is not None
        assert obj.user == user
        assert obj.user_group == user_group

    def test_user_and_user_group_must_be_unique(self):
        """
        測試相同的 user 與 user group 組合不可重複建立
        """

        user, user_group = self._create_user_and_group()
        self.user_group_membership_class.objects.create(
            user=user,
            user_group=user_group,
        )

        with pytest.raises(IntegrityError):
            self.user_group_membership_class.objects.create(
                user=user,
                user_group=user_group,
            )

    def test_time_columns_are_auto_generated(self):
        """
        測試創建時間, 更新時間, 加入時間資料是自動建立
        """

        user, user_group = self._create_user_and_group()
        obj = self.user_group_membership_class.objects.create(
            user=user,
            user_group=user_group,
        )

        assert obj.created_at is not None
        assert obj.updated_at is not None
        assert obj.joined_at is not None
        assert obj.created_at <= timezone.now()

    def test_is_active_defaults_to_true(self):
        """
        測試啟用狀態預設為 True
        """

        user, user_group = self._create_user_and_group()
        obj = self.user_group_membership_class.objects.create(
            user=user,
            user_group=user_group,
        )

        assert obj.is_active is True
