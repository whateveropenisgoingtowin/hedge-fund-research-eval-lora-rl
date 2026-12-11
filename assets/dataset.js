const casePanels = Array.from(document.querySelectorAll("[data-case]"));
const caseLinks = Array.from(document.querySelectorAll("[data-case-link]"));

function showCase() {
  const id = window.location.hash.slice(1);
  if (casePanels.length === 0) return;
  const current = casePanels.find((panel) => panel.id === id) || casePanels[0];
  const switchLink = document.querySelector("[data-locale-switch]");
  if (switchLink) switchLink.hash = current.id;
  for (const panel of casePanels) {
    panel.hidden = panel !== current;
  }
  for (const link of caseLinks) {
    if (link.hash === `#${current.id}`) {
      link.setAttribute("aria-current", "location");
    } else {
      link.removeAttribute("aria-current");
    }
  }
}

window.addEventListener("hashchange", showCase);
showCase();
