from django.urls import path, include

from . import views

app_name = 'shortener'

urlpatterns = [
    path('shortener/', views.shorten_url, name='create'),
    path('<str:shortened_url>/', views.redirect_view, name='redirect_view'),
    path('decode/<str:shortened_url>/', views.decode_view, name='decode_view'),
]