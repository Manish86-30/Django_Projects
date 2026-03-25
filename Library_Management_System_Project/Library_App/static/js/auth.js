// ============================
// SAFE ELEMENT SELECTOR
// ============================
const $ = (selector) => document.querySelector(selector);
const $$ = (selector) => document.querySelectorAll(selector);

// ============================
// NAVBAR MENU
// ============================
const navbarMenu = $(".navbar .links");
const hamburgerBtn = $(".hamburger-btn");
const hideMenuBtn = $(".close-btn");

if (hamburgerBtn && navbarMenu) {
    hamburgerBtn.addEventListener("click", () => {
        navbarMenu.classList.toggle("show-menu");
    });
}

if (hideMenuBtn && hamburgerBtn) {
    hideMenuBtn.addEventListener("click", () => hamburgerBtn.click());
}

// ============================
// LOGIN POPUP
// ============================
const showPopupBtn = $(".login-btn");
const formPopup = $(".form-popup");
const hidePopupBtn = formPopup ? formPopup.querySelector(".close-btn") : null;

if (showPopupBtn && formPopup) {
    showPopupBtn.addEventListener("click", () => {
        document.body.classList.add("show-popup");
    });
}

if (hidePopupBtn) {
    hidePopupBtn.addEventListener("click", () => {
        document.body.classList.remove("show-popup");
    });
}

// ============================
// CLOSE POPUP ON OUTSIDE CLICK
// ============================
window.addEventListener("click", (e) => {
    if (e.target === formPopup) {
        document.body.classList.remove("show-popup");
    }
});

// ============================
// SWITCH LOGIN ↔ SIGNUP
// ============================
const signupLoginLinks = $$(".bottom-link a");

signupLoginLinks.forEach(link => {
    link.addEventListener("click", (e) => {
        e.preventDefault();
        if (!formPopup) return;

        const isSignup = link.id === "signup-link";
        formPopup.classList.toggle("show-signup", isSignup);
    });
});

// ============================
// PASSWORD TOGGLE
// ============================
const passwordInput = $("#password");
const passwordToggle = $("#passwordToggle");

if (passwordToggle && passwordInput) {
    passwordToggle.addEventListener("click", () => {
        const isPassword = passwordInput.type === "password";
        passwordInput.type = isPassword ? "text" : "password";

        // Optional: toggle icon class
        passwordToggle.classList.toggle("active", !isPassword);
    });
}

// ============================
// ESC KEY CLOSE POPUP
// ============================
document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") {
        document.body.classList.remove("show-popup");
    }
});

// ============================
// PREVENT DOUBLE SUBMIT
// ============================
const loginForm = $("#loginForm");

if (loginForm) {
    loginForm.addEventListener("submit", () => {
        const btn = loginForm.querySelector("button[type='submit']");
        if (btn) {
            btn.disabled = true;
            btn.innerText = "Signing in...";
        }
    });
}