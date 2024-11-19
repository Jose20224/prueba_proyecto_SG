document.addEventListener("DOMContentLoaded", () => {
    const mostrarUploadBtn = document.getElementById("mostrarUpload");
    const uploadImagenDiv = document.getElementById("uploadImagen");

    mostrarUploadBtn.addEventListener("click", () => {
        uploadImagenDiv.classList.toggle("collapse"); // Alterna entre mostrar/ocultar
    });
});
