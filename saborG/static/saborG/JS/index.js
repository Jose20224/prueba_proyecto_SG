// Detecta cuando el elemento ya no está visible
const elementos = document.querySelectorAll('.contenedor');

const intersectionObserver = new IntersectionObserver((entries, observer) => {
    entries.forEach(entry => {
        if (!entry.isIntersecting) {
            entry.target.classList.add('salida'); // Agrega la clase 'salida' cuando el elemento no es visible
        } else {
            entry.target.classList.remove('salida'); // Elimina la clase 'salida' cuando el elemento vuelve a la pantalla
        }
    });
}, { threshold: 0.1 });

elementos.forEach(element => {
    intersectionObserver.observe(element);
});
