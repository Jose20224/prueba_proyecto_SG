document.addEventListener("DOMContentLoaded", () => {
    const maxSeleccion = 5; // Número máximo de selecciones permitidas

    // Función para manejar la selección de checkboxes
    const manejarSeleccion = (checkboxes, errorElement, tipo) => {
        checkboxes.forEach((checkbox) => {
            checkbox.addEventListener("change", () => {
                // Obtener la cantidad de checkboxes seleccionados
                const seleccionados = Array.from(checkboxes).filter(chk => chk.checked).length;

                if (seleccionados > maxSeleccion) {
                    // Si excede el máximo, desmarcar el checkbox actual
                    checkbox.checked = false;
                    alert('You can only select 5 items')
                    // Mostrar mensaje de error
                    errorElement.textContent = `Solo puedes seleccionar hasta ${maxSeleccion} ${tipo}.`;
                    errorElement.style.color = "red";
                } else {
                    // Limpiar mensaje de error si no hay problema
                    errorElement.textContent = "";
                }
            });
        });
    };

    // Selección de dietas
    const dietasChecks = document.querySelectorAll(".dietas-check");
    const dietaError = document.getElementById("dieta-error");
    manejarSeleccion(dietasChecks, dietaError, "dietas");

    // Selección de intolerancias
    const intoleranciasChecks = document.querySelectorAll(".intolerancias-check");
    const intoleranciaError = document.getElementById("intolerancia-error");
    manejarSeleccion(intoleranciasChecks, intoleranciaError, "intolerancias");
});


document.addEventListener("DOMContentLoaded", () => {
    const form = document.getElementById("form-perfil");
    const nombreInput = document.getElementById("cambiar_nombre");
    const contraseñaInput = document.getElementById("contra_cambiar");

    form.addEventListener("submit", (event) => {
        // Prevenir el envío del formulario inicialmente
        event.preventDefault();

        const nombre = nombreInput.value.trim();
        const contraseña = contraseñaInput.value.trim();

        // Verificar si al menos un campo está lleno
        if (nombre || contraseña) {
            // Mostrar alerta de confirmación
            const confirmar = confirm("Are you sure you want to update the data?");
            if (confirmar) {
                form.submit(); // Si confirma, enviar el formulario
            } else {
                // Limpiar los inputs si el usuario cancela
                nombreInput.value = "";
                contraseñaInput.value = "";
            }
        } else {
            // Si no hay campos llenos, enviar directamente el formulario
            form.submit();
        }
    });
});

document.addEventListener("DOMContentLoaded", () => {
    const fileInput = document.getElementById("file-input");
    const dropArea = document.getElementById("drop-area");
    const previewContainer = document.getElementById("preview-container");
    const previewImage = document.getElementById("preview");
    const noPreviewText = document.getElementById("no-preview");
    const removeButton = document.getElementById("remove-image");
  
    // Mostrar vista previa
    const showPreview = (file) => {
      const reader = new FileReader();
      reader.onload = (e) => {
        previewImage.src = e.target.result;
        previewImage.style.display = "block";
        noPreviewText.style.display = "none";
        removeButton.style.display = "inline-block";
      };
      reader.readAsDataURL(file);
    };
  
    // Manejar selección de archivo
    fileInput.addEventListener("change", (e) => {
      const file = e.target.files[0];
      if (file && file.type.startsWith("image/")) {
        showPreview(file);
      }
    });
  
    // Manejar arrastrar y soltar
    dropArea.addEventListener("dragover", (e) => {
      e.preventDefault();
      dropArea.classList.add("dragging");
    });
  
    dropArea.addEventListener("dragleave", () => {
      dropArea.classList.remove("dragging");
    });
  
    dropArea.addEventListener("drop", (e) => {
      e.preventDefault();
      dropArea.classList.remove("dragging");
      const file = e.dataTransfer.files[0];
      if (file && file.type.startsWith("image/")) {
        fileInput.files = e.dataTransfer.files; // Asignar archivo al input
        showPreview(file);
      }
    });
  
    // Hacer clic para seleccionar archivo
    dropArea.addEventListener("click", () => {
      fileInput.click();
    });
  
    // Quitar imagen
    removeButton.addEventListener("click", () => {
      fileInput.value = ""; // Resetear el input file
      previewImage.style.display = "none";
      previewImage.src = "#";
      noPreviewText.style.display = "block";
      removeButton.style.display = "none";
    });
  });
  

  document.getElementById('receta123').addEventListener('change', function() {
    const selectedOption = this.options[this.selectedIndex];
    document.getElementById('nombre_receta').value = selectedOption.dataset.nombre || '';
    document.getElementById('imagen_receta').value = selectedOption.dataset.imagen || '';
});

document.querySelectorAll('.toggle-favorite-btn').forEach(button => {
    button.addEventListener('click', function () {
        const recetaId = this.getAttribute('data-receta-id');
        const esFavorita = this.getAttribute('data-favorita') === 'true';
        const url = this.getAttribute('data-url');

        fetch(url, {
            method: "POST",
            headers: {
                "X-CSRFToken": document.querySelector('[name=csrfmiddlewaretoken]').value,
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                receta_id: recetaId,
                favorita: !esFavorita
            })
        })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    // Actualiza el botón dinámicamente
                    this.setAttribute('data-favorita', data.favorita.toString());
                    this.textContent = data.favorita ? "Remove from favorites" : "Add to Favorites";

                    // Actualiza la lista de favoritos
                    const favoritesList = document.getElementById('favorite-recipes-list');

                    if (data.favorita) {
                        // Añadir la receta a la lista de favoritos
                        const favoriteItem = document.createElement('div');
                        favoriteItem.classList.add('favorite-item');
                        favoriteItem.setAttribute('data-receta-id', recetaId);
                        favoriteItem.innerHTML = `
                            <img src="${data.url_imagen}" alt="Receta favorita" class="favorite-img">
                            <div class="favorite-info">
                                <p class="recipe-title">${data.nombre_receta}</p>
                                <p class="recipe-desc">
                                    <a href="/recetas/${recetaId}" class="btn btn-primary">Ver Receta</a>
                                </p>
                            </div>
                        `;
                        favoritesList.appendChild(favoriteItem);
                    } else {
                        // Eliminar la receta de la lista de favoritos
                        const favoriteItem = favoritesList.querySelector(`[data-receta-id="${recetaId}"]`);
                        if (favoriteItem) {
                            favoriteItem.remove();
                        }
                    }
                } else {
                    alert("Hubo un problema al cambiar el estado de favorito.");
                }
            })
            .catch(error => console.error("Error:", error));
    });
});
