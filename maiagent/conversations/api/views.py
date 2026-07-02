"""
檔案說明: Conversation API ViewSet
Writer: Qian
"""

from django.contrib.postgres.search import TrigramSimilarity
from rest_framework import status
from rest_framework.decorators import action
from rest_framework.mixins import CreateModelMixin
from rest_framework.mixins import ListModelMixin
from rest_framework.mixins import RetrieveModelMixin
from rest_framework.mixins import UpdateModelMixin
from rest_framework.response import Response
from rest_framework.viewsets import GenericViewSet

from maiagent.conversations.api.serializers import ConversationSerializer
from maiagent.conversations.api.serializers import MessageSearchSerializer
from maiagent.conversations.api.serializers import SendMessageSerializer
from maiagent.conversations.models import Conversation
from maiagent.conversations.models import Message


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

        _ = pk

        conversation = self.get_object()
        serializer = SendMessageSerializer(data=request.data)

        if serializer.is_valid():

            # pylint: disable=import-outside-toplevel
            from maiagent.conversations.tasks import generate_ai_response
            from maiagent.core.models import MessageRole

            # 取得 user role
            user_role = MessageRole.objects.get(code="user")

            # 建立使用者訊息
            message = Message.objects.create(
                conversation=conversation,
                role=user_role,
                content=serializer.validated_data["content"],
            )

            # 觸發 Celery 非同步任務
            generate_ai_response.delay(conversation.id, message.id)

            return Response(
                {
                    "detail": "訊息已送出, 等待 AI 回覆",
                    "message_id": message.id,
                },
                status=status.HTTP_202_ACCEPTED,
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=["get"], url_path="search")
    def search(
            self,
            request,
        ):

        """
        全文搜尋對話訊息 (Trigram 相似度搜尋 )
        """

        keyword = request.query_params.get("q", "").strip()

        if not keyword:
            return Response(
                {"detail": "請提供搜尋關鍵字 q"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        messages = (
            Message.objects.filter(
                conversation__user=request.user,
                conversation__is_deleted=False,
                is_deleted=False,
            )
            .annotate(similarity=TrigramSimilarity("content", keyword))
            .filter(similarity__gt=0.1)
            .order_by("-similarity")
            .select_related("conversation", "role")
        )

        serializer = MessageSearchSerializer(messages, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
