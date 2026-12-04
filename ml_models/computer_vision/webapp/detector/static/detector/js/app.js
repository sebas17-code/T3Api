
const startBtn = document.getElementById("startBtn");
const stopBtn = document.getElementById("stopBtn");

const video = document.getElementById("videoStream");
const placeholder = document.getElementById("placeholder");

const faceCount = document.getElementById("faceCount");

const headerStatus = document.getElementById("headerStatus");
const headerDot = document.getElementById("headerDot");

const cameraInfo = document.getElementById("cameraInfo");
const scanInfo = document.getElementById("scanInfo");
const scanStatus = document.getElementById("scanStatus");

const videoTag = document.getElementById("videoTag");

const csrfToken = document.querySelector(
    '[name=csrfmiddlewaretoken]'
).value;

let polling = null;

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
        video.classList.add("visible");
        videoTag.classList.add("visible");
    } else {
        video.classList.remove("visible");
        videoTag.classList.remove("visible");
        placeholder.classList.remove("hidden");

        video.removeAttribute("src");
        faceCount.textContent = "0";
    }
}

async function sendRequest(url) {
    const response = await fetch(url, {
        method: "POST",
        headers: {
            "X-CSRFToken": csrfToken
        }
    });

    const data = await response.json();

    if (!response.ok) {
        throw new Error(data.error || "Error en la solicitud.");
    }

    return data;
}

async function refreshStatus() {
    try {
        const response = await fetch(
            "/camera/status/",
            { cache: "no-store" }
        );

        const data = await response.json();

        faceCount.textContent = data.count;

        if (data.error) {
            updateInterface(false);

            placeholder.querySelector("h3").textContent =
                "Error de cámara";

            placeholder.querySelector("p").textContent =
                data.error;

            clearInterval(polling);
            polling = null;
            return;
        }

        updateInterface(data.active);

        if (!data.active && polling) {
            clearInterval(polling);
            polling = null;
        }

    } catch (error) {
        console.error(error);
    }
}

startBtn.addEventListener("click", async () => {
    startBtn.disabled = true;

    try {
        await sendRequest("/camera/start/");

        video.src = `/camera/stream/?t=${Date.now()}`;

        updateInterface(true);

        if (!polling) {
            polling = setInterval(refreshStatus, 500);
        }

        refreshStatus();

    } catch (error) {
        updateInterface(false);
        alert(error.message);
    }
});

stopBtn.addEventListener("click", async () => {
    stopBtn.disabled = true;

    try {
        await sendRequest("/camera/stop/");

        updateInterface(false);

        placeholder.querySelector("h3").textContent =
            "Cámara desactivada";

        placeholder.querySelector("p").textContent =
            "Inicia el escaneo para visualizar el video.";

        clearInterval(polling);
        polling = null;

    } catch (error) {
        alert(error.message);
    }
});

refreshStatus();
