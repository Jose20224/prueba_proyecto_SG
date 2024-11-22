document.addEventListener("DOMContentLoaded", () => {
    const form = document.getElementById("register-form");
    const password = document.getElementById("password");
    const confirmPassword = document.getElementById("confirm-password");

    form.addEventListener("submit", (event) => {
        const passwordValue = password.value;
        const confirmPasswordValue = confirmPassword.value;

        // Validar longitud mínima de la contraseña
        if (passwordValue.length < 7) {
            alert("La contraseña debe tener al menos 7 caracteres.");
            event.preventDefault(); // Evitar que el formulario se envíe
            return;
        }

        // Validar que contenga letras y números
        const regex = /^(?=.*[A-Za-z])(?=.*\d).+$/; // Al menos una letra y un número
        if (!regex.test(passwordValue)) {
            alert("La contraseña debe contener al menos una letra y un número.");
            event.preventDefault();
            return;
        }

        // Validar que las contraseñas coincidan
        if (passwordValue !== confirmPasswordValue) {
            alert("Las contraseñas no coinciden.");
            event.preventDefault();
            return;
        }

        // Si todas las validaciones pasan, permitir el envío del formulario
    });
});