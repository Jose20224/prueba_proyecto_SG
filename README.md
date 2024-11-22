# Sabor Global

 ## Descripción

Sabor Global es una plataforma web diseñada para ayudar a los usuarios a descubrir y planificar recetas personalizadas basadas en sus preferencias alimenticias e intolerancias. El proyecto tiene como objetivo ofrecer una experiencia culinaria única, permitiendo que los usuarios sigan recetas, las organicen en un calendario de comidas, y Encuentren Recetas personalizadas para una nutrición saludable.


### Tecnologías

- **Backend:** Django (Python)
- **Frontend:** HTML, CSS, JavaScript (incluyendo interactividad mediante AJAX)
- **Base de datos:** PostgreSQL
- **API:** Spoonacular API (para obtener recetas)
- **Autenticación:** Sistema de autenticación propio con recuperación de contraseña y verificación de correo


### Bibliotecas y Dependencias

1. **Spoonacular API** - [Más información](#documentacion-spoonacular) 
2. **Django** - [Más información](#documentacion-django)
3. **Bootstrap** - [Más información](#documentacion-bootstrap)
4. **Pillow** - [Más información](#documentacion-pillow)
5. **Driverjs** - [Más información](#documentacion-Driverjs)


### Documentacion Spoonacular API - Más información
__Qué es:__ Spoonacular es una API de recetas de cocina que proporciona acceso a una amplia base de datos de recetas, ingredientes, menús y más. Permite obtener recetas personalizadas según preferencias, alergias y necesidades nutricionales.

__Implementación en el Proyecto:__ Se utilizó para ofrecer a los usuarios recomendaciones personalizadas de recetas en función de sus preferencias alimenticias, alergias e intolerancias. El proyecto integra la API para buscar recetas, guardar las favoritas y permitir una planificación de comidas.

### Documentacion Django - Más información
__Qué es:__ Django es un framework web de alto nivel escrito en Python que facilita el desarrollo rápido de aplicaciones web, promoviendo un diseño limpio y pragmático.

__Implementación en el Proyecto:__ Django se utilizó como el framework principal para el desarrollo de la aplicación web. Se gestionaron las vistas, modelos, formularios, autenticación de usuarios y la lógica del backend utilizando Django. Además, se implementaron funciones como la gestión de recetas, comentarios y gestión de perfiles de usuario.

### Documentacion Bootstrap - Más información
__Qué es:__ Bootstrap es una biblioteca de diseño web que proporciona herramientas para crear sitios web responsivos y modernos con facilidad. Incluye una serie de componentes prediseñados como botones, formularios, barras de navegación y más.

__Implementación en el Proyecto:__ Se utilizó para mejorar la apariencia y funcionalidad del frontend de la aplicación. A través de sus clases predefinidas, se diseñaron páginas como el perfil de usuario, la página de recetas, y otras secciones de la interfaz de usuario de manera responsiva, asegurando que se vea bien en diferentes dispositivos.

### Documentacion Pillow - Más información
__Qué es:__ Pillow es una biblioteca de Python que proporciona funciones para abrir, manipular y guardar imágenes en varios formatos.

__Implementación en el Proyecto:__ Fue utilizada para gestionar las imágenes de perfil de usuario. Permite cargar y guardar imágenes subidas por los usuarios, además de realizar algunas operaciones básicas de procesamiento de imágenes, como redimensionarlas o convertirlas a otros formatos.

### Documentacion Driverjs - Más información
__Qué es:__ Driver.js es una biblioteca de JavaScript que permite crear guías interactivas para explicar el funcionamiento de una aplicación web mediante tutoriales en pantalla.

__Implementación en el Proyecto:__ Se implementó para guiar a los usuarios nuevos en la plataforma, proporcionándoles un recorrido interactivo que muestra las características y cómo utilizar las funciones del sitio, como la planificación de comidas o la navegación de recetas.