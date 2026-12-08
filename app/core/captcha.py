import random
import string
from io import BytesIO
from captcha.image import ImageCaptcha

image_generator = ImageCaptcha(width=200, height=70)

def generate_random_text(length: int = 5) -> str:
    return "".join(random.choices(string.ascii_uppercase + string.digits, k=length))

def create_captcha_image(text: str) -> BytesIO:
    image_data = image_generator.generate(text)
    return BytesIO(image_data.getvalue())