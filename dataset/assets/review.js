
const panels = Array.from(document.querySelectorAll("[data-case]"));
const caseLinks = Array.from(document.querySelectorAll("[data-case-link]"));
const switchLinks = Array.from(document.querySelectorAll("[data-case-switch]"));
function showCase() {
  const selected = panels.find((panel) => "#" + panel.id === location.hash) || panels[0];
  for (const panel of panels) panel.hidden = panel !== selected;
  for (const link of caseLinks) {
    if (link.hash === "#" + selected.id) link.setAttribute("aria-current", "location");
    else link.removeAttribute("aria-current");
  }
  for (const link of switchLinks) link.href = link.dataset.caseSwitch + "#" + selected.id;
}
window.addEventListener("hashchange", showCase);
showCase();
