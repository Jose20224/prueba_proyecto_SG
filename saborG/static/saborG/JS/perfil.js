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
                    alert('solo puede selecionar 5 elementos')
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
            const confirmar = confirm("¿Estás seguro de que deseas actualizar los datos?");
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


  //comienzo del codigo por tur

  const driver = window.driver.js.driver;

  const edit_perfil = document.getElementById('tur_edit')


const driverObj = driver({
    showProgress: true,
    steps: [
      { element: '#per123', popover: { title: 'Cambia nombre o contraseña', description: 'Aqui le permitira cambiar su nombre de usuario o contraseña si quiere', side: "right", align: 'start' }},
      { element: '#edi_die ', popover: { title: 'Filtrar por tipo de Dietas', description: 'podra elegir 5 dietas que le permitira ayudar a la busqueda de nuevas recetas', side: "bottom", align: 'start' }},
      { element: '#edi_intole', popover: { title: 'Filtrar intolerancia', description: 'Podra elegir 5 intolerancias para permitir buscar recetas que no contenga ingredientes dañino para su salud', side: "bottom", align: 'start' }},
      { element: '#foto_per', popover: { title: 'Foto de perfil', description: 'Podra cambiarse su foto de perfil', side: "left", align: 'start' }},
      { popover: { title: 'Gracias por hacer el recorrido', description: 'Este es el fin del recorrido, a disfrutar de la nueva comida que podras hacer' } }
    ]
  });
  
  const dud = document.getElementById('duda')

  dud.addEventListener('click',()=> {
    console.log('holas')
    driverObj.drive();
    

  })
