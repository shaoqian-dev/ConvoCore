"""
檔案說明: Conversation API ViewSet
Writer: Qian
"""

from rest_framework import status
from rest_framework.decorators import action
from rest_framework.mixins import CreateModelMixin
from rest_framework.mixins import ListModelMixin
from rest_framework.mixins import RetrieveModelMixin
from rest_framework.mixins import UpdateModelMixin
from rest_framework.response import Response
from rest_framework.viewsets import GenericViewSet

from maiagent.conversations.api.serializers import ConversationSerializer
from maiagent.conversations.api.serializers import SendMessageSerializer
from maiagent.conversations.models import Conversation


class ConversationViewSet(
        CreateModelMixin,
        ListModelMixin,
        RetrieveModelMixin,
        UpdateModelMixin,
        GenericViewSet,
    ):

    """
    對話 ViewSet
    """

    serializer_class = ConversationSerializer

    def get_queryset(self):
        """
        強制過濾: 一般使用者只能看到自己的對話
        """

        user = self.request.user
        return Conversation.objects.filter(
            user=user,
            is_deleted=False,
        ).order_by("-created_at")

    def perform_create(
            self,
            serializer,
        ):

        """
        建立對話時自動帶入當前使用者
        """

        serializer.save(user=self.request.user)

    @action(detail=True, methods=["post"], url_path="messages")
    def send_message(
            self,
            request,
            pk=None,
        ):

        """
        送出訊息, 觸發 Celery 非同步任務
        """

        _ = self.get_object()
        serializer = SendMessageSerializer(data=request.data)

        if serializer.is_valid():
            # TODO: 建立 Message 並觸發 Celery task
            return Response(
                {"detail": "訊息已送出, 等待 AI 回覆"},
                status=status.HTTP_202_ACCEPTED,
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
