import os
import tempfile

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import permissions

from django.db import transaction

from transcription.models import Scenario, Session, Message, SessionStatus
from transcription.serializers import ScenarioSerializer, SessionSerializer, MessageSerializer
from bot.utils import speech_to_text, get_ai_response


class SessionsViewSet(viewsets.ModelViewSet):
    """
    POST /api/sessions/              — yangi sessiya yaratish
    GET  /api/sessions/              — foydalanuvchi sessiyalari
    GET  /api/sessions/{id}/         — bitta sessiya
    POST /api/sessions/{id}/chat/    — ovoz yuborish, AI javob olish
    POST /api/sessions/{id}/finish/  — sessiyani tugatish
    """
    serializer_class = SessionSerializer
    permission_classes = [permissions.AllowAny,]

    def get_queryset(self):
        return Session.objects.all()    .select_related("scenario").order_by("-created_at")

    def perform_create(self, serializer):
        
        # Test uchun — birinchi userni olish
        from user.models import User
        user = User.objects.last()
        serializer.save(user=user, status=SessionStatus.ACTIVE)

    @action(detail=True, methods=["post"])
    def chat(self, request, pk=None):
        """
        Request: multipart/form-data
            voice: audio file (ogg, mp3, wav, webm)
        Response: AI javob (Message)
        """
        session = self.get_object()

        if session.status != SessionStatus.ACTIVE:
            return Response(
                {"error": "Sessiya aktiv emas"},
                status=status.HTTP_400_BAD_REQUEST
            )

        voice_file = request.FILES.get("voice")
        if not voice_file:
            return Response(
                {"error": "voice fayl topilmadi"},
                status=status.HTTP_400_BAD_REQUEST
            )

        suffix = os.path.splitext(voice_file.name)[-1] or ".ogg"
        with tempfile.NamedTemporaryFile(suffix=suffix, delete=False) as tmp:
            for chunk in voice_file.chunks():
                tmp.write(chunk)
            tmp_path = tmp.name

        try:
            import asyncio
            recognized_text = asyncio.run(speech_to_text(tmp_path))
        finally:
            os.remove(tmp_path)

        if not recognized_text:
            return Response(
                {"error": "Ovozni matnga o'girishda xatolik"},
                status=status.HTTP_422_UNPROCESSABLE_ENTITY
            )

        with transaction.atomic():
            Message.objects.create(
                session=session,
                role="user",
                text=recognized_text
            )

            # Oxirgi 6 ta xabarni olish (yangi user xabari ham ichida)
            recent_messages = list(
                session.messages
                .order_by("-created_at")[:6]
                .values("role", "text")
            )
            history = [
                {"role": m["role"], "content": m["text"]}
                for m in reversed(recent_messages)
            ]

            # AI javob
            ai_text = asyncio.run(
                get_ai_response(history, session.scenario.system_prompt)
            )

            # AI xabarini saqlash
            ai_message = Message.objects.create(
                session=session,
                role="assistant",
                text=ai_text
            )

        return Response({
            "user_text": recognized_text,
            "ai_message": MessageSerializer(ai_message).data
        })

    @action(detail=True, methods=["post"])
    def finish(self, request, pk=None):
        """
        Sessiyani tugatadi va AI feedback qaytaradi.
        """
        session = self.get_object()

        if session.status == SessionStatus.FINISHED:
            return Response(
                {"error": "Sessiya allaqachon tugagan"},
                status=status.HTTP_400_BAD_REQUEST
            )

        all_messages = list(
            session.messages
            .order_by("created_at")
            .values("role", "text")
        )

        if not all_messages:
            return Response(
                {"error": "Suhbat bo'sh"},
                status=status.HTTP_400_BAD_REQUEST
            )

        history = [
            {"role": m["role"], "content": m["text"]}
            for m in all_messages
        ]

        feedback_prompt = (
            "Analyze this English conversation and give brief feedback. "
            "Cover: grammar mistakes, vocabulary, fluency. "
            "Be encouraging. Max 3 sentences."
        )

        import asyncio
        feedback = asyncio.run(
            get_ai_response(history, feedback_prompt)
        )

        session.status = SessionStatus.FINISHED
        session.feedback = feedback
        session.save(update_fields=["status", "feedback"])

        return Response({
            "feedback": feedback,
            "status": session.status
        })