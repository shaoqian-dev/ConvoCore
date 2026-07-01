"""
檔案說明: AI Module app 的權限相關模型
Writer: Qian
"""

from django.db import models
from django.utils.translation import gettext_lazy as _

from maiagent.core.models import BaseSoftDeleteEnumModel
from maiagent.core.models import RoutingStrategy


class AIModule(models.Model):
    """
    AI模組
    """

    name = models.CharField(_("名稱"), max_length=100)
    code = models.CharField(_("代碼"), max_length=50, unique=True)
    api_path = models.TextField(_("模型接口"), blank=True, default="")
    api_key_env_name = models.CharField(_("金鑰名稱"), max_length=50)
    default_prompt = models.TextField(_("預設提示詞"), blank=True, default="")
    is_default = models.BooleanField(_("是否為預設"), default=False)
    is_active = models.BooleanField(_("是否啟用"), default=True)
    is_deleted = models.BooleanField(_("是否刪除"), default=False)
    deleted_at = models.DateTimeField(_("刪除時間"), null=True, blank=True)
    created_at = models.DateTimeField(_("建立時間"), auto_now_add=True)
    updated_at = models.DateTimeField(_("更新時間"), auto_now=True)

    # pylint: disable=too-few-public-methods
    class Meta:
        """
        Meta 設定: 定義顯示名稱與預設排序方式
        """

        ordering = ["id"]
        verbose_name = _("AI模組")
        verbose_name_plural = _("AI模組")

    def __str__(self):
        return str(self.name)


class Scene(BaseSoftDeleteEnumModel):
    """
    場景設置
    """

    routing_strategy = models.ForeignKey(
        RoutingStrategy,
        on_delete=models.CASCADE,
        verbose_name=_("路由策略"),
    )

    # pylint: disable=too-few-public-methods
    class Meta(BaseSoftDeleteEnumModel.Meta):
        """
        Meta 設定: 定義顯示名稱與唯一性約束
        """

        verbose_name = _("場景設置")
        verbose_name_plural = _("場景設置")


class SceneAIModule(models.Model):
    """
    場景AI模組關係表, 綁定 Scene 跟 AIModule 關係
    """

    scene = models.ForeignKey(
        Scene,
        on_delete=models.CASCADE,
        verbose_name=_("場景"),
    )

    ai_module = models.ForeignKey(
        AIModule,
        on_delete=models.CASCADE,
        verbose_name=_("AI模組"),
    )

    weight = models.PositiveIntegerField(_("權重"), default=1)
    priority = models.PositiveIntegerField(_("優先順序"), default=1)
    is_active = models.BooleanField(_("是否啟用"), default=True)
    created_at = models.DateTimeField(_("建立時間"), auto_now_add=True)
    updated_at = models.DateTimeField(_("更新時間"), auto_now=True)

    # pylint: disable=too-few-public-methods
    class Meta:
        """
        Meta 設定: 定義顯示名稱與唯一性約束
        """

        ordering = ["id"]
        verbose_name = _("場景AI模組")
        verbose_name_plural = _("場景AI模組")

        # 限制外鍵組合唯一性
        unique_together = ["scene", "ai_module"]

    def __str__(self):
        return f"{self.scene.name}-{self.ai_module.name}"
