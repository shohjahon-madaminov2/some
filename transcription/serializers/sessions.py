from rest_framework import serializers

from transcription.models.sessions import Session
from transcription.models.messages import Message


class SessionSerializer(serializers.ModelSerializer):
    scenario_title = serializers.CharField(source='scenario.title', read_only=True)
    
    class Meta:
        model = Session
        fields = ['id', 'scenario', 'scenario_title', 'status', 'feedback', 'created_at']