from django.db import models

from common.models import BaseModel


class SessionStatus(models.TextChoices):
    PENDING = 'pending', 'Pending'
    ACTIVE = 'active', 'Active'
    FINISHED = 'finished', 'Finished'
    

class Session(BaseModel):
    user = models.ForeignKey("user.User", on_delete=models.CASCADE, related_name='chat_sessions')
    scenario = models.ForeignKey("transcription.Scenario", on_delete=models.CASCADE, related_name='sessions')
    status = models.CharField(
        max_length=20, 
        choices=SessionStatus.choices, 
        default=SessionStatus.PENDING
    )
    feedback = models.TextField(blank=True, null=True)
    
    def __str__(self):
        return f"Session {self.id} - {self.user_id} ({self.status})"

    class Meta:
        verbose_name = "Session"
        verbose_name_plural = "Sessions"
        db_table = "sessions"
