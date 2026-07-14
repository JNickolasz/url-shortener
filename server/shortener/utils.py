import io
import base64
import base62
import qrcode

from django.core.validators import URLValidator

from .models import UrlModel

def url_verification(url_string):
    try:
        validator = URLValidator()
        validator(url_string)
        return True
    except:
        return False

def encode_url(instance_url):
    encoded_id = base62.encode(instance_url.id)
    instance_url.shortened_url = encoded_id
    instance_url.save()
    return encoded_id

def decode_url(instance_url):
    decoded_id = base62.decode(instance_url.shortened_url)
    return decoded_id

def generate_qrcode(request, instance_url):
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    url = request.build_absolute_uri(f'/{instance_url.shortened_url}/')
    qr.add_data(url)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")

    buffer = io.BytesIO()
    # pyrefly: ignore [unexpected-keyword]
    img.save(buffer, format="PNG")
    buffer.seek(0)

    qrcode_base64 = base64.b64encode(buffer.read()).decode("utf-8")

    return qrcode_base64