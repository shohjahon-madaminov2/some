from django.db import models

from common.models import BaseModel


class Scenario(BaseModel):
    title = models.CharField(max_length=255)
    description = models.TextField()
    initial_message = models.TextField()

    system_prompt = models.TextField()

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = "Scenario"
        verbose_name_plural = "Scenarios"
        db_table = "scenarios"
