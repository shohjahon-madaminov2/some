from django.urls import path, include

from rest_framework.routers import DefaultRouter

from transcription.views import VoiceMessagesViewSet, SessionsViewSet, ScenariosViewSet


router = DefaultRouter()
router.register(r"voice-messages", VoiceMessagesViewSet, basename="voice-messages")
router.register(r"sessions", SessionsViewSet, basename="sessions")
router.register(r"scenarios", ScenariosViewSet, basename="scenarios")


urlpatterns = [
    path("", include(router.urls)),
]
