
import asyncio
import json

from channels.generic.websocket import AsyncWebsocketConsumer

from .face_detector import FaceDetector


class FaceDetectionConsumer(AsyncWebsocketConsumer):

    async def connect(self):
        try:
            self.detector = FaceDetector()

        except Exception as error:
            await self.accept()
            await self.send(text_data=json.dumps({
                "error": str(error)
            }))
            await self.close(code=1011)
            return

        await self.accept()


    async def receive(self, text_data=None, bytes_data=None):

        if bytes_data is None:
            print("No se recibieron datos binarios")
            return

        print(f"Fotograma recibido: {len(bytes_data)} bytes")

        try:
            result = await asyncio.to_thread(
                self.detector.process_frame,
                bytes_data
            )

            if result is None:
                print("Error: OpenCV no pudo decodificar el fotograma")
                await self.send(text_data=json.dumps({
                    "error": "No se pudo procesar el fotograma."
                }))
                return

            print(
                f"Fotograma procesado: {result['count']} rostros, "
                f"{len(result['frame'])} bytes"
            )

            await self.send(text_data=json.dumps({
                "count": result["count"]
            }))

            await self.send(bytes_data=result["frame"])

        except Exception as error:
            print(f"Error procesando fotograma: {error}")

            await self.send(text_data=json.dumps({
                "error": str(error)
            }))
