from django.contrib import admin

from transcription.models import Scenario, Message, Session

admin.site.register(Scenario)
admin.site.register(Message)
admin.site.register(Session)