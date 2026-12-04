(function () {
  const root = document.documentElement;
  const themeToggle = document.getElementById("themeToggle");
  const themeLabel = document.getElementById("themeLabel");
  const menuToggle = document.getElementById("menuToggle");
  const mainNav = document.getElementById("mainNav");
  const contactForm = document.getElementById("contactForm");
  const formFeedback = document.getElementById("formFeedback");

  function applyTheme(theme) {
    root.setAttribute("data-theme", theme);
    if (themeLabel) {
      themeLabel.textContent = theme === "light" ? "Modo Claro" : "Modo Oscuro";
    }
    try {
      localStorage.setItem("switch-wima-theme", theme);
    } catch (_) {
      // Ignorar si almacenamiento local está restringido
    }
  }

  // Permite forzar tema vía ?theme=light para capturas automatizadas
  const params = new URLSearchParams(window.location.search);
  const queryTheme = params.get("theme");
  let savedTheme = "dark";
  try {
    savedTheme = localStorage.getItem("switch-wima-theme") || "dark";
  } catch (_) {
    savedTheme = "dark";
  }

  applyTheme(queryTheme === "light" || queryTheme === "dark" ? queryTheme : savedTheme);

  if (themeToggle) {
    themeToggle.addEventListener("click", function () {
      const current = root.getAttribute("data-theme") === "light" ? "light" : "dark";
      applyTheme(current === "light" ? "dark" : "light");
    });
  }

  if (menuToggle && mainNav) {
    menuToggle.addEventListener("click", function () {
      const isOpen = mainNav.classList.toggle("open");
      menuToggle.setAttribute("aria-expanded", String(isOpen));
    });
  }

  if (contactForm && formFeedback) {
    contactForm.addEventListener("submit", function (event) {
      event.preventDefault();
      const nombre = (document.getElementById("nombre").value || "").trim();
      const correo = (document.getElementById("correo").value || "").trim();
      const plataforma = document.getElementById("plataforma").value;

      if (!nombre || !correo || !correo.includes("@")) {
        formFeedback.style.color = "#f59e0b";
        formFeedback.textContent = "Complete un nombre y correo electrónico válidos para validar el formulario.";
        return;
      }

      formFeedback.style.color = "var(--success)";
      formFeedback.textContent =
        "Validación exitosa para " +
        nombre +
        " (" +
        plataforma +
        "). Payload listo para persistencia en dbo.SolicitudesDespliegue.";
    });
  }
})();
