# detection/urls.py
from django.urls import path
from .views import camera_page, dashboard_page, detect_mask

urlpatterns = [
    path('camera/', camera_page, name='camera'),
    path('dashboard/', dashboard_page, name='dashboard'),
    path('api/detect/', detect_mask, name='detect_api'),
]
