"""
檔案說明: 測試 AI modules Strategies
Writer: Qian
"""

from maiagent.ai_modules.strategies import STRATEGY_MAP
from maiagent.ai_modules.strategies.base import BaseAIStrategy
from maiagent.ai_modules.strategies.mock import MockStrategy


class TestStrategie:
    """
    測試 AI 模型策略
    """

    def test_mock_strategy_is_subclass_of_base(self):
        """
        測試 MockStrategy 繼承自 BaseAIStrategy
        """

        assert issubclass(MockStrategy, BaseAIStrategy)

    def test_mock_strategy_generate_returns_string(self):
        """
        測試 MockStrategy.generate() 回傳字串
        """

        strategy = MockStrategy()
        result = strategy.generate("測試 prompt")

        assert isinstance(result, str)

    def test_mock_strategy_generate_returns_non_empty_string(self):
        """
        測試 MockStrategy.generate() 不回傳空字串
        """

        strategy = MockStrategy()
        result = strategy.generate("測試 prompt")

        assert len(result) > 0

    def test_strategy_map_contains_mock(self):
        """
        測試 STRATEGY_MAP 包含 mock key
        """

        assert "mock" in STRATEGY_MAP

    def test_strategy_map_values_are_base_ai_strategy_subclasses(self):
        """
        測試 STRATEGY_MAP 的所有 value 都是 BaseAIStrategy 的子類別
        """

        for code, strategy_class in STRATEGY_MAP.items():
            assert issubclass(strategy_class, BaseAIStrategy), (
                f"{code} 的 strategy class 不是 BaseAIStrategy 的子類別"
            )
