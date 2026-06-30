"""
檔案說明: 測試模型
Writer: Qian
"""

import pytest

from maiagent.core.tests.test_models import BaseSoftDeleteEnumModelTest
from maiagent.permissions.models import Module


@pytest.mark.django_db
class TestModuleModel(BaseSoftDeleteEnumModelTest):
    """
    測試模組模型
    """

    model_class = Module
    TEST_NAME = "對話管理"
    TEST_CODE = "conversation"
