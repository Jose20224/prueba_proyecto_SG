function showInput(option) {
    const linkInput = document.getElementById('link-input');
   
    const dropArea = document.getElementById('drop-area');
    const fileElem = document.getElementById('fileElem');

    if (option === 'link') {
        linkInput.style.display = 'block';
        imageInput.style.display = 'none';
        dropArea.style.display = 'none';
        fileElem.value = '';
    } 
}


document.addEventListener("DOMContentLoaded", () => {
    const maxSeleccion = 3; // Número máximo de selecciones permitidas
    const errorElement = document.getElementById("error-message");

    const manejarSeleccion = (checkboxes) => {
        checkboxes.forEach((checkbox) => {
            checkbox.addEventListener("change", () => {
                // Obtener la cantidad de checkboxes seleccionados
                const seleccionados = Array.from(checkboxes).filter(chk => chk.checked).length;

                if (seleccionados > maxSeleccion) {
                    // Si excede el máximo, desmarcar el checkbox actual
                    checkbox.checked = false;
                    // Mostrar mensaje de error
                    alert('You can only select 3 ')
                    errorElement.textContent = `Solo puedes seleccionar hasta ${maxSeleccion} opciones.`;
                } else {
                    // Limpiar mensaje de error si no hay problema
                    errorElement.textContent = "";
                }
            });
        });
    };

    // Seleccionar los checkboxes de tipo comida y tipo dieta
    const tipoComidaChecks = document.querySelectorAll(".tipo-comida-check");
    const tipoDietaChecks = document.querySelectorAll(".tipo-dieta-check");

    // Manejar la validación para ambos grupos
    manejarSeleccion(tipoComidaChecks);
    manejarSeleccion(tipoDietaChecks);
});



//apartadon donde se llevara a cambo la logica para el tutorial del usuario

const driver = window.driver.js.driver;

const driverObj = driver({
    showProgress: true,
    allowClose: false,
    steps: [
        { 
            popover: { 
                title: 'Welcome to the Recipe Search Area', 
                description: 'Here, you can explore new recipes offered by our website.' 
            } 
        },    
        { 
            element: '#aleatori', 
            popover: { 
                title: 'Search for Random Recipes', 
                description: 'This feature allows you to discover a wide variety of recipes randomly, perfect for when you don’t have a specific dish in mind.', 
                side: "left", 
                align: 'start' 
            } 
        },
        { 
            element: '#filter23', 
            popover: { 
                title: 'Filter by Meal Type', 
                description: 'You can select up to three meal types to help you find recipes that match what you’re looking for.', 
                side: "bottom", 
                align: 'start' 
            } 
        },
        { 
            element: '#tip_dieta', 
            popover: { 
                title: 'Search Recipes by Diet', 
                description: 'Similar to the random recipe search, but here you can search for recipes based on different diet types.', 
                side: "bottom", 
                align: 'start' 
            } 
        },
        { 
            element: '#buton_dieta', 
            popover: { 
                title: 'Filter by Diet', 
                description: 'This option lets you explore all the diet types supported by our website.', 
                side: "left", 
                align: 'start' 
            } 
        },
        { 
            element: '#personal_buscar', 
            popover: { 
                title: 'Search Personalized Recipes', 
                description: 'Here, we provide a tailored recipe search experience. Using the information in your profile, we create a more personalized search.', 
                side: "top", 
                align: 'start' 
            } 
        },
        { 
            element: '#personal_bus', 
            popover: { 
                title: 'Find Your Recipes', 
                description: 'Start exploring recipes based on your preferences.', 
                side: "right", 
                align: 'start' 
            } 
        },
        { 
            popover: { 
                title: 'Thank You for Taking the Tour', 
                description: 'This marks the end of the tour. Enjoy discovering and preparing delicious new meals!' 
            } 
        }
    ]
    
  });
  


  document.addEventListener('DOMContentLoaded', () => {
    fetch('/verificar_primer_ves/')
        .then(response => response.json())
        .then(data => {
         
            if (data.primer_ves === false) {
                // Activa el tutorial
                driverObj.drive();

            }else{
              console.log('no entra en la condifcion')
            }
        })
        .catch(error => console.error('Error:', error));
});

// Función para obtener el token CSRF
function getCSRFToken() {
    const cookieValue = document.cookie
        .split('; ')
        .find(row => row.startsWith('csrftoken='))
        ?.split('=')[1];
    return cookieValue || '';
}
