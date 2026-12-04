import time

from django.shortcuts import render
from django.http import JsonResponse, StreamingHttpResponse
from django.views.decorators.http import require_POST, require_GET
from django.views.decorators.csrf import ensure_csrf_cookie

from .camera import camera


@ensure_csrf_cookie
def index(request):
    return render(request, 'detector/index.html')


@require_POST
def start_camera(request):
    camera.start()
    return JsonResponse({'message': 'Escaneo iniciado'})


@require_POST
def stop_camera(request):
    camera.stop()
    return JsonResponse({'message': 'Escaneo detenido'})


@require_GET
def camera_status(request):
    return JsonResponse(camera.get_status())


def generate_frames():

    while camera.is_running():

        frame = camera.get_frame()

        if frame is None:
            time.sleep(0.03)
            continue

        yield (
            b'--frame\r\n'
            b'Content-Type: image/jpeg\r\n\r\n'
            + frame +
            b'\r\n'
        )

        # Limitar la transmisión a unos 33 fotogramas por segundo
        time.sleep(0.03)


def video_feed(request):
    return StreamingHttpResponse(
        generate_frames(),
        content_type='multipart/x-mixed-replace; boundary=frame'
    )