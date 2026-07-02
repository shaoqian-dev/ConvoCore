"""
檔案說明: API 路由
Writer: Qian
"""

from django.conf import settings
from rest_framework.routers import DefaultRouter
from rest_framework.routers import SimpleRouter

from maiagent.conversations.api.views import ConversationViewSet
from maiagent.users.api.views import UserViewSet

router = DefaultRouter() if settings.DEBUG else SimpleRouter()

router.register("users", UserViewSet)
router.register("conversations", ConversationViewSet, basename="conversation")

app_name = "api"
urlpatterns = router.urls
