// ---------- Dark mode ----------
const root = document.documentElement;
const darkModeToggle = document.getElementById("darkModeToggle");
const iconMoon = document.getElementById("iconMoon");
const iconSun = document.getElementById("iconSun");

function applyTheme(theme) {
  if (theme === "dark") {
    root.classList.add("dark");
    iconMoon && iconMoon.classList.add("hidden");
    iconSun && iconSun.classList.remove("hidden");
  } else {
    root.classList.remove("dark");
    iconMoon && iconMoon.classList.remove("hidden");
    iconSun && iconSun.classList.add("hidden");
  }
}

const savedTheme = localStorage.getItem("akara-theme") ||
  (window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");
applyTheme(savedTheme);

if (darkModeToggle) {
  darkModeToggle.addEventListener("click", () => {
    const isDark = root.classList.contains("dark");
    const next = isDark ? "light" : "dark";
    applyTheme(next);
    localStorage.setItem("akara-theme", next);
  });
}

// ---------- Mobile menu ----------
const mobileMenuBtn = document.getElementById("mobileMenuBtn");
const mobileMenu = document.getElementById("mobileMenu");
if (mobileMenuBtn && mobileMenu) {
  mobileMenuBtn.addEventListener("click", () => {
    mobileMenu.classList.toggle("hidden");
  });
}

// ---------- Back to top ----------
const backToTop = document.getElementById("backToTop");
if (backToTop) {
  window.addEventListener("scroll", () => {
    if (window.scrollY > 400) {
      backToTop.classList.remove("hidden");
      backToTop.classList.add("flex");
    } else {
      backToTop.classList.add("hidden");
      backToTop.classList.remove("flex");
    }
  });
  backToTop.addEventListener("click", () => window.scrollTo({ top: 0, behavior: "smooth" }));
}

// ---------- Reveal-on-scroll animation ----------
const revealEls = document.querySelectorAll(".reveal");
if (revealEls.length && "IntersectionObserver" in window) {
  const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add("opacity-100", "translate-y-0");
        entry.target.classList.remove("opacity-0", "translate-y-6");
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0.1 });
  revealEls.forEach((el) => observer.observe(el));
}

// ---------- Quantity selectors (menu cards) ----------
document.querySelectorAll("[data-qty-wrapper]").forEach((wrapper) => {
  const input = wrapper.querySelector("[data-qty-input]");
  const minus = wrapper.querySelector("[data-qty-minus]");
  const plus = wrapper.querySelector("[data-qty-plus]");
  if (!input) return;
  minus && minus.addEventListener("click", () => {
    input.value = Math.max(1, parseInt(input.value || "1", 10) - 1);
  });
  plus && plus.addEventListener("click", () => {
    input.value = parseInt(input.value || "1", 10) + 1;
  });
});

// ---------- Menu search filter ----------
const menuSearchInput = document.getElementById("menuSearchInput");
if (menuSearchInput) {
  menuSearchInput.addEventListener("input", (e) => {
    const term = e.target.value.trim().toLowerCase();
    document.querySelectorAll("[data-menu-card]").forEach((card) => {
      const name = (card.dataset.name || "").toLowerCase();
      card.style.display = name.includes(term) ? "" : "none";
    });
  });
}

// ---------- Add to booking (AJAX) ----------
function getCookie(name) {
  const value = `; ${document.cookie}`;
  const parts = value.split(`; ${name}=`);
  if (parts.length === 2) return parts.pop().split(";").shift();
}

document.querySelectorAll("[data-add-to-cart]").forEach((form) => {
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    const url = form.getAttribute("action");
    const formData = new FormData(form);
    fetch(url, {
      method: "POST",
      headers: { "X-Requested-With": "XMLHttpRequest", "X-CSRFToken": getCookie("csrftoken") },
      body: formData,
    })
      .then((res) => res.json())
      .then((data) => {
        if (data.success) {
          showToast("Added to your booking basket!");
          document.querySelectorAll("[data-cart-count]").forEach((el) => (el.textContent = data.cart_count));
        }
      })
      .catch(() => showToast("Something went wrong. Please try again.", true));
  });
});

function showToast(message, isError) {
  const toast = document.createElement("div");
  toast.textContent = message;
  toast.className =
    "fixed bottom-6 left-1/2 -translate-x-1/2 z-50 px-5 py-3 rounded-full shadow-soft text-sm font-medium text-white " +
    (isError ? "bg-red-600" : "bg-akara-green");
  document.body.appendChild(toast);
  setTimeout(() => toast.remove(), 2500);
}
