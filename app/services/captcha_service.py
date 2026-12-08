import uuid
from typing import Dict
from app.core.captcha import generate_random_text, create_captcha_image

class CaptchaService:
    def __init__(self):
        self._store: Dict[str, str] = {}

    def create_captcha(self):
        text = generate_random_text()
        captcha_id = str(uuid.uuid4())
        self._store[captcha_id] = text
        image_stream = create_captcha_image(text)
        return captcha_id, image_stream

    def verify_and_consume(self, captcha_id: str, user_input: str) -> bool:
        stored_text = self._store.pop(captcha_id, None)
        if not stored_text:
            return False
        return stored_text.upper() == user_input.strip().upper()

captcha_service = CaptchaService()