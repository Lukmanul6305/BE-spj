from pydantic import BaseModel

class LoginWithCaptchaRequest(BaseModel):
    username: str
    password: str
    captcha_id: str
    captcha_input: str
    required_role: str