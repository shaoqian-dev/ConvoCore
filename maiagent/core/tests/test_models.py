"""
檔案說明：測試模型
Writer：Qian
"""

# 第三方庫
import pytest
from django.db import IntegrityError
from django.utils import timezone

# 自定義模型
from maiagent.core.models import AccountStatus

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
        測試將物件轉為字串時，回傳值為 name 欄位
        """

        status = AccountStatus.objects.create(name="啟用", code="active")

        assert str(status) == "啟用"
