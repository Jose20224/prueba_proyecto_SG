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

//apartadon donde se llevara a cambo la logica para el tutorial del usuario

const driver = window.driver.js.driver;

const driverObj = driver({
    showProgress: true,
    steps: [
      { element: '#aleatori', popover: { title: 'Buscar recetas alatorias', description: 'Aqui le permitira buscar una amplia variedad de recetas de una manera aleatoria si no sabe que recetas esta buscando', side: "left", align: 'start' }},
      { element: '#filter23 ', popover: { title: 'Filtrar por tipo de comida', description: 'podra elegir asta 5 tipos de comidas, para que pueda encontrar recetas que se ajusten a lo que esta buscando', side: "bottom", align: 'start' }},
      { element: '#tip_dieta', popover: { title: 'BUscar recetas por dietas', description: 'Similar a la de buscar recetas alatorias pero aqui podra buscar recetas por las diferentes dietas', side: "bottom", align: 'start' }},
      { element: '#buton_dieta', popover: { title: 'Filtrar por dieta', description: 'Aqui podra encontrar todas las dietas permitidad por la pagina web', side: "left", align: 'start' }},
      { element: '#personal_buscar', popover: { title: 'Buscar recetas personalizadas', description: 'En este apartado aplicamos una forma de buscar recetas mas al gusto de cada usuario, usamos informacion que tiene en su perfil para establecer una busqueda mas personal', side: "top", align: 'start' }},
      { element: '#personal_bus', popover: { title: 'Busca tu recetas', description: 'Comienza a buscar recetas de tu preferencia', side: "right", align: 'start' }},
      { popover: { title: 'Gracias por hacer el recorrido', description: 'Este es el fin del recorrido, a disfrutar de la nueva comida que podras hacer' } }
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
