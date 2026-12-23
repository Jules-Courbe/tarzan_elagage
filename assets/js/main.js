// Fichier d'initialisation global pour les futurs modules JavaScript du site.
document.documentElement.classList.add("js-enabled");

const themeStorageKey = "tarzan-elagage-theme";
let savedTheme = null;

try {
  savedTheme = localStorage.getItem(themeStorageKey);
} catch (error) {
  console.warn("La préférence de thème ne peut pas être mémorisée.", error);
}
const prefersDark = window.matchMedia?.("(prefers-color-scheme: dark)")?.matches;

if (savedTheme === "dark" || (!savedTheme && prefersDark)) {
  document.documentElement.dataset.theme = "dark";
}

const updateThemeToggle = () => {
  const isDark = document.documentElement.dataset.theme === "dark";

  document.querySelectorAll("[data-theme-toggle]").forEach((toggle) => {
    toggle.setAttribute("aria-pressed", String(isDark));
    toggle.setAttribute("aria-label", isDark ? "Activer le mode clair" : "Activer le mode sombre");
    const icon = toggle.querySelector(".theme-toggle__icon");
    const label = toggle.querySelector(".theme-toggle__label");

    if (icon) icon.textContent = isDark ? "☀" : "☾";
    if (label) label.textContent = isDark ? "Mode clair" : "Mode sombre";
  });
};

document.addEventListener("click", (event) => {
  const target = event.target;

  if (!(target instanceof Element) || !target.closest("[data-theme-toggle]")) {
    return;
  }

  const isDark = document.documentElement.dataset.theme === "dark";

  if (isDark) {
    delete document.documentElement.dataset.theme;
  } else {
    document.documentElement.dataset.theme = "dark";
  }

  try {
    localStorage.setItem(themeStorageKey, document.documentElement.dataset.theme || "light");
  } catch (error) {
    console.warn("La préférence de thème ne peut pas être mémorisée.", error);
  }
  updateThemeToggle();
});

updateThemeToggle();

document.querySelectorAll(".hero__video").forEach((video) => {
  video.play().catch(() => {
    // Certains navigateurs mobiles bloquent l'autoplay : l'image poster reste visible.
    video.controls = true;
  });
});

// Consentement cookies : les scripts Google ne sont chargés qu'après acceptation.
const consentCookieName = "tarzan_cookie_consent";
const consentCookieMaxAge = 60 * 60 * 24 * 180;

const getCookie = (name) => document.cookie
  .split("; ")
  .find((cookie) => cookie.startsWith(`${name}=`))
  ?.split("=")[1] || null;

const setConsentCookie = (value) => {
  const secure = window.location.protocol === "https:" ? "; Secure" : "";
  document.cookie = `${consentCookieName}=${value}; Max-Age=${consentCookieMaxAge}; Path=/; SameSite=Lax${secure}`;
};

const loadMarketingScripts = () => {
  if (window.__tarzanMarketingLoaded) return;
  window.__tarzanMarketingLoaded = true;

  window.dataLayer = window.dataLayer || [];
  window.gtag = window.gtag || function gtag() {
    window.dataLayer.push(arguments);
  };
  window.gtag("consent", "update", {
    ad_storage: "granted",
    analytics_storage: "granted",
    ad_user_data: "granted",
    ad_personalization: "granted"
  });
  window.gtag("js", new Date());
  window.gtag("config", "AW-18453083187");

  const googleTag = document.createElement("script");
  googleTag.async = true;
  googleTag.src = "https://www.googletagmanager.com/gtag/js?id=AW-18453083187";
  document.head.appendChild(googleTag);

  window.dataLayer.push({ "gtm.start": new Date().getTime(), event: "gtm.js" });
  const tagManager = document.createElement("script");
  tagManager.async = true;
  tagManager.src = "https://www.googletagmanager.com/gtm.js?id=GTM-K5TB9T6D";
  document.head.appendChild(tagManager);

  const normalizedPath = window.location.pathname.replace(/\/+$/, "") || "/";
  if (normalizedPath === "/" || normalizedPath === "/index.html") {
    window.gtag("event", "conversion", { send_to: "AW-18453083187/5upmCLCi4YsdELPojt9E" });
  }
};

const removeConsentUi = () => {
  document.querySelector("[data-cookie-banner]")?.remove();
  if (!document.querySelector("[data-cookie-settings]")) {
    const settings = document.createElement("button");
    settings.type = "button";
    settings.className = "cookie-settings";
    settings.setAttribute("data-cookie-settings", "true");
    settings.setAttribute("aria-label", "Gérer les cookies");
    settings.setAttribute("title", "Gérer les cookies");
    settings.textContent = "🌳";
    document.body.appendChild(settings);
    settings.addEventListener("click", showConsentBanner);
  }
};

function showConsentBanner() {
  document.querySelector("[data-cookie-settings]")?.remove();
  document.querySelector("[data-cookie-banner]")?.remove();

  const banner = document.createElement("section");
  banner.className = "cookie-banner";
  banner.setAttribute("data-cookie-banner", "true");
  banner.setAttribute("role", "dialog");
  banner.setAttribute("aria-label", "Gestion des cookies");
  banner.innerHTML = `
    <div class="cookie-banner__icon" aria-hidden="true">🌳</div>
    <div class="cookie-banner__content">
      <p class="cookie-banner__title">Votre confidentialité compte</p>
      <p>Nous utilisons des cookies Google pour mesurer les conversions et améliorer le suivi de nos campagnes. Ils ne sont chargés qu'après votre accord. Vous pouvez accepter ou refuser, puis modifier votre choix à tout moment.</p>
      <a href="/politique-confidentialite/">En savoir plus sur les cookies</a>
    </div>
    <div class="cookie-banner__actions">
      <button type="button" class="cookie-button cookie-button--secondary" data-cookie-choice="rejected">Refuser</button>
      <button type="button" class="cookie-button cookie-button--primary" data-cookie-choice="accepted">Accepter</button>
    </div>`;
  document.body.appendChild(banner);

  banner.querySelectorAll("[data-cookie-choice]").forEach((button) => {
    button.addEventListener("click", () => {
      const choice = button.dataset.cookieChoice;
      setConsentCookie(choice);
      if (choice === "accepted") loadMarketingScripts();
      removeConsentUi();
    });
  });
}

const existingConsent = getCookie(consentCookieName);
if (existingConsent === "accepted") {
  loadMarketingScripts();
  removeConsentUi();
} else if (existingConsent === "rejected") {
  removeConsentUi();
} else {
  showConsentBanner();
}

const includePlaceholders = document.querySelectorAll("[data-include]");

includePlaceholders.forEach(async (placeholder) => {
  const includePath = placeholder.dataset.include;

  if (!includePath) {
    return;
  }

  try {
    const response = await fetch(includePath);

    if (!response.ok) {
      throw new Error(`Impossible de charger ${includePath}`);
    }

    placeholder.outerHTML = await response.text();
  } catch (error) {
    console.error(error);
  } finally {
    document.dispatchEvent(new CustomEvent("site:includes-loaded"));
  }
});
