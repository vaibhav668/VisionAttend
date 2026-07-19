/**
 * VisionAttend ES6 Web Controller
 * Handles client UI state transitions.
 */

document.addEventListener("DOMContentLoaded", () => {

    console.log("VisionAttend initialized.");

    const loginForm = document.getElementById("loginForm");
    const password = document.getElementById("password");
    const togglePassword = document.getElementById("togglePassword");
    const successMessage = document.getElementById("successMessage");

    // Show / Hide Password
    togglePassword.addEventListener("click", () => {

        const icon = togglePassword.querySelector("i");

        if (password.type === "password") {

            password.type = "text";

            icon.classList.replace("fa-eye","fa-eye-slash");

        } else {

            password.type = "password";

            icon.classList.replace("fa-eye-slash","fa-eye");

        }

    });

    // Demo Login
    // Demo Login (Accept Any Credentials)
loginForm.addEventListener("submit", (e) => {

    e.preventDefault();

    successMessage.style.color = "#22c55e";
    successMessage.innerHTML = "✅ Admin Login Successful!";

    // Redirect after 1 second (optional)
    setTimeout(() => {
        window.location.href = "dashboard.html";
    }, 1000);

});
});