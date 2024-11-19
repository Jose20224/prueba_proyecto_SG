document.addEventListener("DOMContentLoaded", () => {
    const comentarioForm = document.getElementById("comentarioForm");

    if (comentarioForm) {
        comentarioForm.addEventListener("submit", (event) => {
            event.preventDefault();

            const comentarioTexto = document.getElementById("coment_texto").value.trim();
            if (!comentarioTexto) {
                alert("El campo de comentario no puede estar vacío.");
                return;
            }

            const recetaId = comentarioForm.getAttribute("data-receta-id");
            const url = comentarioForm.getAttribute("data-url");

            fetch(url, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                    "X-CSRFToken": getCookie("csrftoken"),
                },
                body: JSON.stringify({
                    contenido: comentarioTexto,
                    receta_id: recetaId,
                }),
            })
                .then((response) => response.json())
                .then((data) => {
                    if (!data.error) {
                        const comentarioHTML = `
                            <div class="card mb-2">
                                <div class="card-body">
                                    <h5 class="card-title">Comentario de: ${data.nombre}</h5>
                                    <p class="card-text">${data.contenido}</p>
                                    <p class="card-text"><small class="text-muted">${data.fecha}</small></p>
                                </div>
                            </div>`;
                        document
                            .getElementById("listaComentarios")
                            .insertAdjacentHTML("afterbegin", comentarioHTML);
                        document.getElementById("coment_texto").value = "";
                    } else {
                        console.error(data.error);
                        alert("Ocurrió un error al agregar el comentario.");
                    }
                })
                .catch((error) => {
                    console.error("Error:", error);
                    alert("Ocurrió un error inesperado.");
                });
        });
    }
});

// Función para obtener el token CSRF
function getCookie(name) {
    const cookies = document.cookie.split(";").map((cookie) => cookie.trim());
    for (let cookie of cookies) {
        if (cookie.startsWith(name + "=")) {
            return cookie.slice(name.length + 1);
        }
    }
    return null;
}
