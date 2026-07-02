"""
檔案說明: 測試 permissions app Admin
Writer: Qian
"""

from http import HTTPStatus

import pytest
from django.urls import reverse


@pytest.mark.django_db
class TestModuleAdmin:
    """
    測試模組 Admin
    """

    def test_changelist(
            self,
            admin_client,
        ):

        """
        測試列表頁可以載入
        """

        url = reverse("admin:permissions_module_changelist")
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK

    def test_search(
            self,
            admin_client,
        ):

        """
        測試搜尋功能正常
        """

        url = reverse("admin:permissions_module_changelist")
        response = admin_client.get(url, data={"q": "test"})
        assert response.status_code == HTTPStatus.OK

    def test_add(
            self,
            admin_client,
        ):

        """
        測試新增頁可以載入
        """

        url = reverse("admin:permissions_module_add")
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK

    def test_view(
            self,
            admin_client,
        ):

        """
        測試單筆查看頁可以載入
        """

        # pylint: disable=import-outside-toplevel
        from maiagent.permissions.models import Module

        obj = Module.objects.create(name="對話管理", code="conversation")
        url = reverse("admin:permissions_module_change", kwargs={"object_id": obj.pk})
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK


@pytest.mark.django_db
class TestActionAdmin:
    """
    測試動作 Admin
    """

    def test_changelist(
            self,
            admin_client,
        ):

        """
        測試列表頁可以載入
        """

        url = reverse("admin:permissions_action_changelist")
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK

    def test_search(
            self,
            admin_client,
        ):

        """
        測試搜尋功能正常
        """

        url = reverse("admin:permissions_action_changelist")
        response = admin_client.get(url, data={"q": "test"})
        assert response.status_code == HTTPStatus.OK

    def test_add(
            self,
            admin_client,
        ):

        """
        測試新增頁可以載入
        """

        url = reverse("admin:permissions_action_add")
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK

    def test_view(
            self,
            admin_client,
        ):

        """
        測試單筆查看頁可以載入
        """

        # pylint: disable=import-outside-toplevel
        from maiagent.permissions.models import Action

        obj = Action.objects.create(name="新增", code="create")
        url = reverse("admin:permissions_action_change", kwargs={"object_id": obj.pk})
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK


@pytest.mark.django_db
class TestPermissionAdmin:
    """
    測試權限 Admin
    """

    def test_changelist(
            self,
            admin_client,
        ):

        """
        測試列表頁可以載入
        """

        url = reverse("admin:permissions_permission_changelist")
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK

    def test_search(
            self,
            admin_client,
        ):

        """
        測試搜尋功能正常
        """

        url = reverse("admin:permissions_permission_changelist")
        response = admin_client.get(url, data={"q": "test"})
        assert response.status_code == HTTPStatus.OK

    def test_add(
            self,
            admin_client,
        ):

        """
        測試新增頁可以載入
        """

        url = reverse("admin:permissions_permission_add")
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK

    def test_view(
            self,
            admin_client,
        ):

        """
        測試單筆查看頁可以載入
        """

        # pylint: disable=import-outside-toplevel
        from maiagent.permissions.models import Action
        from maiagent.permissions.models import Module
        from maiagent.permissions.models import Permission

        module = Module.objects.create(name="對話管理", code="conversation")
        action = Action.objects.create(name="新增", code="create")
        obj = Permission.objects.create(module=module, action=action)
        url = reverse(
            "admin:permissions_permission_change",
            kwargs={"object_id": obj.pk},
        )

        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK


@pytest.mark.django_db
class TestRoleAdmin:
    """
    測試角色 Admin
    """

    def test_changelist(
            self,
            admin_client,
        ):

        """
        測試列表頁可以載入
        """

        url = reverse("admin:permissions_role_changelist")
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK

    def test_search(
            self,
            admin_client,
        ):

        """
        測試搜尋功能正常
        """

        url = reverse("admin:permissions_role_changelist")
        response = admin_client.get(url, data={"q": "test"})
        assert response.status_code == HTTPStatus.OK

    def test_add(
            self,
            admin_client,
        ):

        """
        測試新增頁可以載入
        """

        url = reverse("admin:permissions_role_add")
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK

    def test_view(
            self,
            admin_client,
        ):

        """
        測試單筆查看頁可以載入
        """

        # pylint: disable=import-outside-toplevel
        from maiagent.permissions.models import Role

        obj = Role.objects.create(name="管理者", code="admin")
        url = reverse("admin:permissions_role_change", kwargs={"object_id": obj.pk})
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK


@pytest.mark.django_db
class TestUserGroupAdmin:
    """
    測試使用者群組 Admin
    """

    def test_changelist(
            self,
            admin_client,
        ):

        """
        測試列表頁可以載入
        """

        url = reverse("admin:permissions_usergroup_changelist")
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK

    def test_search(
            self,
            admin_client,
        ):

        """
        測試搜尋功能正常
        """

        url = reverse("admin:permissions_usergroup_changelist")
        response = admin_client.get(url, data={"q": "test"})
        assert response.status_code == HTTPStatus.OK

    def test_add(
            self,
            admin_client,
        ):

        """
        測試新增頁可以載入
        """

        url = reverse("admin:permissions_usergroup_add")
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK

    def test_view(
            self,
            admin_client,
        ):

        """
        測試單筆查看頁可以載入
        """

        # pylint: disable=import-outside-toplevel
        from maiagent.core.models import GroupPost
        from maiagent.core.models import GroupSide
        from maiagent.permissions.models import UserGroup

        side = GroupSide.objects.create(name="內部", code="internal")
        post = GroupPost.objects.create(name="客服專員", code="agent")
        obj = UserGroup.objects.create(name="客服", code="cs", side=side, post=post)
        url = reverse(
            "admin:permissions_usergroup_change",
            kwargs={"object_id": obj.pk},
        )

        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK
