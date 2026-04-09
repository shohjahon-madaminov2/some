from rest_framework.viewsets import ModelViewSet
from rest_framework import permissions

from transcription.models import VoiceMessage
from transcription.serializers.messages import VoiceMessagesSerializer


class VoiceMessagesViewSet(ModelViewSet):
    queryset = VoiceMessage.objects.all()
    serializer_class = VoiceMessagesSerializer
    permission_classes = [permissions.AllowAny,]
    
