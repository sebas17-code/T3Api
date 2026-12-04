
from django.urls import path
from .consumers import FaceDetectionConsumer

websocket_urlpatterns = [
    path(
        "ws/detect/",
        FaceDetectionConsumer.as_asgi()
    ),
]
