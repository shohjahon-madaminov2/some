import hashlib
import hmac
import json
import time
from urllib.parse import unquote

from django.conf import settings

from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed

from user.models import User


def verify_telegram_init_data(init_data: str) -> dict:
    """
    Telegram WebApp initData ni tekshiradi.
    Qaytaradi: user dict (agar valid bo'lsa)
    Raises: AuthenticationFailed (agar invalid bo'lsa)
    """
    try:
        parsed = {}
        for part in unquote(init_data).split("&"):
            key, _, value = part.partition("=")
            parsed[key] = value

        received_hash = parsed.pop("hash", None)
        if not received_hash:
            raise AuthenticationFailed("hash topilmadi")

        # Telegram docs bo'yicha tekshirish
        data_check_string = "\n".join(
            f"{k}={v}" for k, v in sorted(parsed.items())
        )

        secret_key = hmac.new(
            b"WebAppData",
            settings.TELEGRAM_BOT_TOKEN.encode(),
            hashlib.sha256
        ).digest()

        expected_hash = hmac.new(
            secret_key,
            data_check_string.encode(),
            hashlib.sha256
        ).hexdigest()

        if not hmac.compare_digest(expected_hash, received_hash):
            raise AuthenticationFailed("initData invalid")

        # 24 soatdan eski initData ni rad etish
        auth_date = int(parsed.get("auth_date", 0))
        if time.time() - auth_date > 86400:
            raise AuthenticationFailed("initData muddati o'tgan")

        user_data = json.loads(parsed.get("user", "{}"))
        return user_data

    except AuthenticationFailed:
        raise
    except Exception:
        raise AuthenticationFailed("initData parse qilishda xatolik")


class TelegramAuthentication(BaseAuthentication):
    """
    Header: Authorization: tma <initData>
    """

    def authenticate(self, request):
        auth_header = request.headers.get("Authorization", "")

        if not auth_header.startswith("tma "):
            return None

        init_data = auth_header[4:]
        user_data = verify_telegram_init_data(init_data)

        telegram_id = user_data.get("id")
        if not telegram_id:
            raise AuthenticationFailed("Telegram user ID topilmadi")

        user, _ = User.objects.get_or_create(
            telegram_id=telegram_id,
            defaults={
                "full_name": user_data.get("first_name", ""),
                "username": user_data.get("username"),
            }
        )

        return (user, None)