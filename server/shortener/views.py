import json

from django.shortcuts import redirect, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods

from .utils import encode_url, decode_url, url_verification, generate_qrcode
from .models import UrlModel

# Create your views here.

@csrf_exempt
@require_http_methods(["POST"])
def shorten_url(request):
    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({
            "error": "corpo da requisição inválido!"
        }, status=400)

    original_url = data.get("original_url")
    
    if not original_url:
        return JsonResponse({
            "error": "original_url é obrigatório!"
        }, status=400)

    if url_verification(original_url):
        instance_url = UrlModel.objects.create(original_url=original_url)
        encode_url(instance_url)
        qrcode_url = generate_qrcode(request, instance_url)
        
        return JsonResponse({
            "original_url": instance_url.original_url,
            "shortened_url": instance_url.shortened_url,
            "qrcode": qrcode_url,
            "message": "url encurtada com sucesso!"
        }, status=201)
    else:
        return JsonResponse({
            "error": "original_url inválida"
        }, status=400)

@require_http_methods(["GET"])
def decode_view(request, shortened_url):
    url = get_object_or_404(UrlModel, shortened_url=shortened_url)
    
    decoded_id = decode_url(url)
    return JsonResponse({
        "decoded_id": decoded_id,
        "original_url": url.original_url,
        "shortened_url": url.shortened_url,
        "message": "id descriptografada com sucesso!"
    }, status=200)

#@csrf_exempt -> só é necessário quando o
#                método da função alteram dados 
@require_http_methods(["GET"])
def redirect_view(request, shortened_url):
    url = get_object_or_404(UrlModel, shortened_url=shortened_url)
    return redirect(url.original_url)
