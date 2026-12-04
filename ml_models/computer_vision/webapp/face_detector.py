
import cv2
import numpy as np
from pathlib import Path


CASCADE_PATH = (
    Path(__file__).resolve().parents[2]
    / "haarcascade_frontalface_default.xml"
)


class FaceDetector:

    def __init__(self):
        self.face_cascade = cv2.CascadeClassifier(
            str(CASCADE_PATH)
        )

        if self.face_cascade.empty():
            raise RuntimeError(
                f"No se pudo cargar el clasificador: {CASCADE_PATH}"
            )

    def process_frame(self, frame_bytes):

        image_array = np.frombuffer(
            frame_bytes,
            dtype=np.uint8
        )

        frame = cv2.imdecode(
            image_array,
            cv2.IMREAD_COLOR
        )

        if frame is None:
            return None

        gray_img = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2GRAY
        )

        faces = self.face_cascade.detectMultiScale(
            gray_img,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(40, 40)
        )

        for (x, y, w, h) in faces:
            cv2.rectangle(
                frame,
                (x, y),
                (x + w, y + h),
                (255, 0, 0),
                2
            )

        success, encoded = cv2.imencode(
            ".jpg",
            frame,
            [cv2.IMWRITE_JPEG_QUALITY, 75]
        )

        if not success:
            return None

        return {
            "count": len(faces),
            "frame": encoded.tobytes()
        }
