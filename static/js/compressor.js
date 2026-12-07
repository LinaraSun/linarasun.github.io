
const compressMode = document.getElementById("compressMode");
const decompressMode = document.getElementById("decompressMode");

const symbolSection = document.getElementById("symbolSection");
const symbolSize = document.getElementById("symbolSize");

const dropZone = document.getElementById("dropZone");
const fileInput = document.getElementById("fileInput");
const fileName = document.getElementById("fileName");
const dropTitle = document.getElementById("dropTitle");

const processButton = document.getElementById("processButton");
const status = document.getElementById("status");

let currentMode = "compress";
let selectedFile = null;


function setMode(mode) {
    currentMode = mode;

    const compressing = mode === "compress";

    compressMode.className = compressing
        ? "flex-1 py-3 rounded-lg bg-white shadow-sm font-medium text-sm"
        : "flex-1 py-3 rounded-lg text-stone-600 font-medium text-sm hover:text-stone-900";

    decompressMode.className = !compressing
        ? "flex-1 py-3 rounded-lg bg-white shadow-sm font-medium text-sm"
        : "flex-1 py-3 rounded-lg text-stone-600 font-medium text-sm hover:text-stone-900";

    symbolSection.classList.toggle("hidden", !compressing);

    processButton.textContent = compressing
        ? "Сжать файл"
        : "Распаковать файл";

    dropTitle.textContent = compressing
        ? "Перетащите файл сюда"
        : "Перетащите архив сюда";

    fileInput.value = "";
    selectedFile = null;

    updateFileDisplay();
    hideStatus();
}


function updateFileDisplay() {
    fileName.textContent = selectedFile
        ? `${selectedFile.name} (${formatSize(selectedFile.size)})`
        : "";

    processButton.disabled = !selectedFile;
}


function formatSize(bytes) {
    if (bytes < 1024) return `${bytes} B`;
    if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(2)} KB`;

    return `${(bytes / (1024 * 1024)).toFixed(2)} MB`;
}


function showStatus(message, type = "info") {
    status.classList.remove("hidden");

    status.className = "mt-6 p-4 rounded-xl text-sm";

    const styles = {
        info: "bg-stone-200 text-stone-700",
        success: "bg-green-100 text-green-800",
        error: "bg-red-100 text-red-800"
    };

    status.classList.add(...styles[type].split(" "));
    status.textContent = message;
}


function hideStatus() {
    status.classList.add("hidden");
}


compressMode.addEventListener("click", () => {
    setMode("compress");
});

decompressMode.addEventListener("click", () => {
    setMode("decompress");
});


dropZone.addEventListener("click", () => {
    fileInput.click();
});


fileInput.addEventListener("change", () => {
    selectedFile = fileInput.files[0] || null;
    updateFileDisplay();
    hideStatus();
});


dropZone.addEventListener("dragover", (event) => {
    event.preventDefault();
    dropZone.classList.add("border-stone-700");
});


dropZone.addEventListener("dragleave", () => {
    dropZone.classList.remove("border-stone-700");
});


dropZone.addEventListener("drop", (event) => {
    event.preventDefault();

    dropZone.classList.remove("border-stone-700");

    selectedFile = event.dataTransfer.files[0] || null;

    updateFileDisplay();
    hideStatus();
});


processButton.addEventListener("click", async () => {
    if (!selectedFile) return;

    processButton.disabled = true;
    processButton.textContent = "Обработка...";

    showStatus("Пожалуйста, подождите...");

    const formData = new FormData();

    formData.append("file", selectedFile);

    if (currentMode === "compress") {
        formData.append("symbol_size", symbolSize.value);
    }

    const endpoint = currentMode === "compress"
        ? "/api/compress"
        : "/api/decompress";

    try {
        const response = await fetch(endpoint, {
            method: "POST",
            body: formData
        });

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.error || "Ошибка обработки файла.");
        }

        const blob = await response.blob();

        const downloadUrl = URL.createObjectURL(blob);
        const link = document.createElement("a");

        link.href = downloadUrl;

        link.download = currentMode === "compress"
            ? `${selectedFile.name}.huff`
            : "decompressed_file.bin";

        document.body.appendChild(link);
        link.click();
        link.remove();

        URL.revokeObjectURL(downloadUrl);

        showStatus("Файл успешно обработан! Скачивание началось.", "success");

    } catch (error) {
        showStatus(error.message, "error");

    } finally {
        processButton.textContent = currentMode === "compress"
            ? "Сжать файл"
            : "Распаковать файл";

        processButton.disabled = !selectedFile;
    }
});
