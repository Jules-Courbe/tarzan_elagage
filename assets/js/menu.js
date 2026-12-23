// Gestion du menu mobile. La delegation garde le menu fonctionnel
// meme si le header est injecte ou recharge apres le script.
document.addEventListener("click", (event) => {
  const target = event.target;

  if (!(target instanceof Element)) {
    return;
  }

  const toggle = target.closest("[data-menu-toggle]");

  if (toggle) {
    const menuId = toggle.getAttribute("aria-controls");
    const menu = menuId ? document.getElementById(menuId) : document.querySelector("[data-menu]");

    if (!menu) {
      return;
    }

    const isOpen = menu.classList.toggle("is-open");
    toggle.setAttribute("aria-expanded", String(isOpen));
    return;
  }

  const menuLink = target.closest("[data-menu] a");

  if (!menuLink) {
    return;
  }

  const menu = menuLink.closest("[data-menu]");
  const toggleButton = menu?.id
    ? document.querySelector(`[data-menu-toggle][aria-controls="${menu.id}"]`)
    : document.querySelector("[data-menu-toggle]");

  menu?.classList.remove("is-open");
  toggleButton?.setAttribute("aria-expanded", "false");
});
