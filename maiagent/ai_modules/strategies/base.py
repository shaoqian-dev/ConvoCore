"""
檔案說明: AI 模型策略基底類別
Writer: Qian
"""


# pylint: disable=too-few-public-methods
class BaseAIStrategy:
    """
    AI 模型策略介面, 所有 AI 模型策略必須繼承此類別並實作 generate 方法
    """

    def generate(
            self,
            prompt: str,
        ) -> str:

        """
        呼叫 AI 模型產生回覆

        Args:
            prompt: 使用者輸入的提示詞

        Returns:
            str: AI 模型產生的回覆
        """

        raise NotImplementedError
