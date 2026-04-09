from rest_framework import serializers

from transcription.models import VoiceMessage, Message


class VoiceMessagesSerializer(serializers.ModelSerializer):
    class Meta:
        model = VoiceMessage
        fields = ("id", "user_id", "username", "voice_file_id", "text", "created_at")
        read_only_fields = ("id", "user_id", "username", "voice_file_id", "created_at")


class MessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Message
        fields = ['id', 'role', 'text', 'grammar_notes', 'created_at']
        read_only_fields = ['id', 'created_at']
