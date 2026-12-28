document.addEventListener("DOMContentLoaded", function () {
    const themeButton = document.getElementById("theme-toggle");
    const body = document.body;

    if (!themeButton) return;

    // Load saved theme
    const savedTheme = localStorage.getItem("connectly-theme");

    if (savedTheme === "dark") {
        body.classList.add("dark-mode");
    }

    updateButton();

    // Switch themes
    themeButton.addEventListener("click", function () {
        body.classList.toggle("dark-mode");

        const currentTheme = body.classList.contains("dark-mode")
            ? "dark"
            : "light";

        localStorage.setItem("connectly-theme", currentTheme);
        updateButton();
    });

    function updateButton() {
        themeButton.textContent =
            body.classList.contains("dark-mode")
                ? "☀️ Light Mode"
                : "🌙 Dark Mode";
    }
});