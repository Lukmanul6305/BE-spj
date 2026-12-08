from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from app.services.captcha_service import captcha_service

router = APIRouter(prefix="/captcha", tags=["CAPTCHA"])

@router.get("")
def get_captcha():
    captcha_id, image_stream = captcha_service.create_captcha()
    return StreamingResponse(
        image_stream,
        media_type="image/png",
        headers={
            "X-Captcha-ID": captcha_id,
            "Access-Control-Expose-Headers": "X-Captcha-ID"
        }
    )