from rest_framework.viewsets import ReadOnlyModelViewSet
from rest_framework import permissions

from transcription.models import Scenario
from transcription.serializers import ScenarioSerializer


class ScenariosViewSet(ReadOnlyModelViewSet):
    queryset = Scenario.objects.filter(is_active=True)
    serializer_class = ScenarioSerializer
    permission_classes = [permissions.AllowAny,]
