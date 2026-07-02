"""
檔案說明: Conversation API Serializer
Writer: Qian
"""

from rest_framework import serializers

from maiagent.conversations.models import Conversation
from maiagent.conversations.models import Message


class MessageSerializer(serializers.ModelSerializer):
    """
    訊息序列化器
    """

    # pylint: disable=too-few-public-methods
    class Meta:
        """
        Meta 設定: 定義顯示名稱與預設排序方式
        """

        model = Message
        fields = [
            "id",
            "role",
            "content",
            "from_id",
            "ai_module",
            "ai_responded_at",
            "created_at",
        ]
        read_only_fields = ["ai_responded_at", "created_at"]


class ConversationSerializer(serializers.ModelSerializer):
    """
    對話序列化器
    """

    messages = MessageSerializer(many=True, read_only=True, source="message_set")

    # pylint: disable=too-few-public-methods
    class Meta:
        """
        Meta 設定: 定義顯示名稱與預設排序方式
        """

        model = Conversation
        fields = [
            "id",
            "name",
            "scene",
            "status",
            "messages",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["created_at", "updated_at"]


# pylint: disable=abstract-method
class SendMessageSerializer(serializers.Serializer):
    """
    送出訊息序列化器
    """

    content = serializers.CharField()


class MessageSearchSerializer(serializers.ModelSerializer):
    """
    訊息搜尋結果序列化器
    """

    conversation_id = serializers.IntegerField(source="conversation.id")
    conversation_name = serializers.CharField(source="conversation.name")

    class Meta:
        model = Message
        fields = [
            "id",
            "conversation_id",
            "conversation_name",
            "role",
            "content",
            "created_at",
        ]
