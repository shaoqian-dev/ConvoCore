"""
檔案說明: Mock AI 模型策略, 開發測試用
Writer: Qian
"""

from maiagent.ai_modules.strategies.base import BaseAIStrategy


# pylint: disable=too-few-public-methods
class MockStrategy(BaseAIStrategy):
    """
    開發用的模擬 AI 策略, 直接回傳固定字串, 不呼叫外部 API
    """

    def generate(
            self,
            prompt: str,
        ) -> str:

        """
        模擬 AI 回覆
        """

        return f"這是模擬的 AI 回覆, 收到的訊息是: {prompt[:20]}"
