from django.db import models

from common.models import BaseModel


class Message(BaseModel):
    session = models.ForeignKey("transcription.Session", on_delete=models.CASCADE, related_name='messages')
    role = models.CharField(max_length=20)
    text = models.TextField()
    grammar_notes = models.JSONField(null=True, blank=True)

    def __str__(self):
        return f"{self.session_id} - {self.role}"
    
    class Meta:
        verbose_name = "Message"
        verbose_name_plural = "Messages"
        db_table = "messages"



class VoiceMessage(BaseModel):
    user = models.ForeignKey("user.User", on_delete=models.CASCADE, related_name='voice_messages')
    username = models.CharField(max_length=255, blank=True, null=True) # telegram username foydalanuvchi username'si sifatida saqlanadi
    voice_file_id = models.CharField(max_length=255)
    text = models.TextField()

    def __str__(self):
        return f"{self.user_id} - {self.username}"
    
    class Meta:
        verbose_name = "Voice Message"
        verbose_name_plural = "Voice Messages"
        ordering = ["-created_at"]  
        db_table = "voice_messages"
