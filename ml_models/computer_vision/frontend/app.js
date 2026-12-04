
const startBtn = document.getElementById("startBtn");
const stopBtn = document.getElementById("stopBtn");

const captureVideo = document.getElementById("captureVideo");
const canvas = document.getElementById("frameCanvas");
const videoStream = document.getElementById("videoStream");

const placeholder = document.getElementById("placeholder");
const faceCount = document.getElementById("faceCount");

const headerStatus = document.getElementById("headerStatus");
const headerDot = document.getElementById("headerDot");

const cameraInfo = document.getElementById("cameraInfo");
const scanInfo = document.getElementById("scanInfo");
const scanStatus = document.getElementById("scanStatus");
const videoTag = document.getElementById("videoTag");

let socket = null;
let mediaStream = null;
let frameTimer = null;
let waitingFrame = false;
let scanning = false;
let currentImageUrl = null;

const context = canvas.getContext("2d");

function updateInterface(active) {
    startBtn.disabled = active;
    stopBtn.disabled = !active;

    headerStatus.textContent = active
        ? "Cámara conectada"
        : "Cámara desconectada";

    cameraInfo.textContent = active
        ? "Conectada"
        : "Desconectada";

    scanInfo.textContent = active
        ? "En ejecución"
        : "Detenido";

    scanStatus.textContent = active
        ? "ESCANEANDO"
        : "INACTIVO";

    headerDot.classList.toggle("active", active);
    scanStatus.classList.toggle("active", active);

    if (active) {
        placeholder.classList.add("hidden");
        videoStream.classList.add("visible");
        videoTag.classList.add("visible");
    } else {
        placeholder.classList.remove("hidden");
        videoStream.classList.remove("visible");
        videoTag.classList.remove("visible");
    }
}

function showError(message) {
    placeholder.querySelector("h3").textContent = "Error de conexión";
    placeholder.querySelector("p").textContent = message;
}

async function startScanning() {
    if (scanning) return;

    startBtn.disabled = true;

    try {
        if (!navigator.mediaDevices?.getUserMedia) {
            throw new Error(
                "El navegador no permite acceder a la cámara. Utiliza HTTPS o localhost."
            );
        }

        const stream = await navigator.mediaDevices.getUserMedia({
            video: {
                width: { ideal: 640 },
                height: { ideal: 480 },
                facingMode: "user"
            },
            audio: false
        });

        mediaStream = stream;
        captureVideo.srcObject = stream;

        await captureVideo.play();

        const websocketUrl = window.CV_CONFIG?.websocketUrl;

        if (!websocketUrl) {
            throw new Error("No se configuró la dirección del servidor.");
        }

        socket = new WebSocket(websocketUrl);
        socket.binaryType = "blob";

        socket.onopen = () => {
            scanning = true;
            waitingFrame = false;

            updateInterface(true);

            frameTimer = setInterval(sendFrame, 120);
        };

        socket.onmessage = (event) => {
            if (typeof event.data === "string") {
                try {
                    const data = JSON.parse(event.data);

                    if (data.error) {
                        waitingFrame = false;
                        showError(data.error);
                        stopScanning();
                        return;
                    }

                    if (typeof data.count === "number") {
                        faceCount.textContent = data.count;
                    }
                } catch (error) {
                    console.error("Respuesta inválida:", error);
                    waitingFrame = false;
                }

                return;
            }

            if (event.data instanceof Blob) {

                waitingFrame = false;

                console.log("Imagen recibida:", event.data.size, "bytes");

                if (event.data.size === 0) {
                    console.error("La imagen recibida está vacía");
                    return;
                }

                const jpegBlob = new Blob(
                    [event.data],
                    { type: "image/jpeg" }
                );

                const imageUrl = URL.createObjectURL(jpegBlob);
                const previousUrl = currentImageUrl;

                videoStream.onload = () => {

                    console.log(
                        "Imagen mostrada:",
                        videoStream.naturalWidth,
                        "x",
                        videoStream.naturalHeight
                    );

                    if (previousUrl) {
                        URL.revokeObjectURL(previousUrl);
                    }

                    currentImageUrl = imageUrl;
                    videoStream.onload = null;
                };

                videoStream.onerror = () => {
                    console.error("El navegador no pudo mostrar el JPEG");
                    URL.revokeObjectURL(imageUrl);
                    videoStream.onerror = null;
                };

                videoStream.src = imageUrl;
            }
                    };

        socket.onerror = () => {
            showError("No se pudo conectar con el servidor.");
            stopScanning();
        };


        socket.onclose = () => {
            if (scanning) {
                showError("La conexión con el servidor se interrumpió.");
                stopScanning();
            }
        };

    } catch (error) {
        showError(error.message);
        await stopScanning();
    } finally {
        if (!scanning) {
            startBtn.disabled = false;
        }
    }
}

function sendFrame() {
    if (
        !scanning ||
        !socket ||
        socket.readyState !== WebSocket.OPEN ||
        waitingFrame
    ) {
        return;
    }

    if (!captureVideo.videoWidth || !captureVideo.videoHeight) {
        return;
    }

    canvas.width = captureVideo.videoWidth;
    canvas.height = captureVideo.videoHeight;

    context.drawImage(
        captureVideo,
        0,
        0,
        canvas.width,
        canvas.height
    );

    waitingFrame = true;

    canvas.toBlob((blob) => {
        if (!blob || !scanning || socket.readyState !== WebSocket.OPEN) {
            waitingFrame = false;
            return;
        }

        socket.send(blob);

    }, "image/jpeg", 0.70);
}

async function stopScanning() {
    scanning = false;

    clearInterval(frameTimer);
    frameTimer = null;
    waitingFrame = false;

    if (socket) {
        const activeSocket = socket;
        socket = null;

        if (
            activeSocket.readyState === WebSocket.OPEN ||
            activeSocket.readyState === WebSocket.CONNECTING
        ) {
            activeSocket.close();
        }
    }

    if (mediaStream) {
        mediaStream.getTracks().forEach(track => track.stop());
        mediaStream = null;
    }

    captureVideo.srcObject = null;

    if (currentImageUrl) {
        URL.revokeObjectURL(currentImageUrl);
        currentImageUrl = null;
    }

    videoStream.removeAttribute("src");

    faceCount.textContent = "0";

    updateInterface(false);
}

startBtn.addEventListener("click", startScanning);
stopBtn.addEventListener("click", stopScanning);

updateInterface(false);
