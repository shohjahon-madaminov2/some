from django.contrib import admin

from transcription.models import VoiceMessage


class VoiceMessagesAdmin(admin.ModelAdmin):
    list_display = ("user_id", "username", "voice_file_id", "text", "created_at")
    search_fields = ("user_id", "username", "voice_file_id", "text")
    list_filter = ("created_at",)


admin.site.register(VoiceMessage, VoiceMessagesAdmin)

# Register your models here.