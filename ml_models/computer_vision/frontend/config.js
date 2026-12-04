const isLocal = ["localhost", "127.0.0.1"].includes(
    window.location.hostname
);

window.CV_CONFIG = {
    websocketUrl: isLocal
        ? "ws://127.0.0.1:8000/ws/detect/"
        : "wss://t3api.onrender.com/ws/detect/"
};
