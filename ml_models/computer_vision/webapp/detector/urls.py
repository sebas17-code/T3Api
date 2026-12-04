from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('camera/start/', views.start_camera, name='start_camera'),
    path('camera/stop/', views.stop_camera, name='stop_camera'),
    path('camera/status/', views.camera_status, name='camera_status'),
    path('camera/stream/', views.video_feed, name='video_feed'),
]