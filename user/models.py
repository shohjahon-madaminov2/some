from django.db import models
from django.contrib.auth.models import AbstractUser


from common.models import BaseModel


class Level(models.TextChoices):
    BEGINNER = 'beginner', 'Beginner'
    ELEMENTARY = 'elementary', 'Elementary'
    INTERMEDIATE = 'intermediate', 'Intermediate'
    UPPER_INTERMEDIATE = 'upper_intermediate', 'Upper-Intermediate'
    ADVANCED = 'advanced', 'Advanced'


class User(AbstractUser, BaseModel):
    telegram_id = models.BigIntegerField(unique=True, null=True, blank=True, db_index=True)
    
    first_name = models.CharField(max_length=255, null=True, blank=True)
    last_name = models.CharField(max_length=255, null=True, blank=True)
    username = models.CharField(max_length=255, null=True, blank=True, unique=True)

    level = models.CharField(choices=Level.choices, default=Level.BEGINNER)
    xp = models.IntegerField(default=0)

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    def __str__(self):
        return f"{self.full_name} ({self.telegram_id})"

    class Meta:
        verbose_name = 'User'
        verbose_name_plural = 'Users'
        db_table = 'users'
