import cv2
import threading
import time
from pathlib import Path

# Ruta del clasificador Haar Cascade
CASCADE_PATH = (
    Path(__file__).resolve().parents[2]
    / "haarcascade_frontalface_default.xml"
)


class FaceCamera:

    def __init__(self):
        self.lock = threading.Lock()
        self.running = False
        self.frame = None
        self.count = 0
        self.error = None
        self.thread = None

    def start(self):
        with self.lock:
            if self.running:
                return

            self.running = True
            self.frame = None
            self.count = 0
            self.error = None

            self.thread = threading.Thread(
                target=self._capture,
                daemon=True
            )
            self.thread.start()

    def _capture(self):
        capture = None

        try:
            capture = cv2.VideoCapture(0, cv2.CAP_DSHOW)

            if not capture.isOpened():
                capture.release()
                capture = cv2.VideoCapture(0)

            if not capture.isOpened():
                raise RuntimeError("No se pudo acceder a la cámara.")

            face_cascade = cv2.CascadeClassifier(str(CASCADE_PATH))

            if face_cascade.empty():
                raise RuntimeError("No se pudo cargar Haar Cascade.")

            while self.is_running():

                result, video_frame = capture.read()

                if not result:
                    raise RuntimeError("No se pudo leer el video.")

                gray_img = cv2.cvtColor(
                    video_frame,
                    cv2.COLOR_BGR2GRAY
                )

                faces = face_cascade.detectMultiScale(
                    gray_img,
                    scaleFactor=1.1,
                    minNeighbors=5,
                    minSize=(40, 40)
                )

                for (x, y, w, h) in faces:
                    cv2.rectangle(
                        video_frame,
                        (x, y),
                        (x + w, y + h),
                        (255, 0, 0),
                        2
                    )

                success, encoded = cv2.imencode(
                    ".jpg",
                    video_frame
                )

                if success:
                    with self.lock:
                        self.frame = encoded.tobytes()
                        self.count = len(faces)

                time.sleep(0.01)

        except Exception as error:
            with self.lock:
                self.error = str(error)

        finally:
            if capture is not None:
                capture.release()

            with self.lock:
                self.running = False
                self.frame = None

    def is_running(self):
        with self.lock:
            return self.running

    def get_frame(self):
        with self.lock:
            return self.frame

    def get_status(self):
        with self.lock:
            return {
                "active": self.running and self.error is None,
                "count": self.count,
                "error": self.error
            }

    def stop(self):
        with self.lock:
            self.running = False
            thread = self.thread

        if thread and thread is not threading.current_thread():
            thread.join(timeout=2)


camera = FaceCamera()