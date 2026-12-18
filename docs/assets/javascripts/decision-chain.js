// Cadeia de decisão interativa (página inicial).
// Sem JavaScript, as seis etapas aparecem como cartões, todas visíveis, com a retroalimentação ao final.
// Com JavaScript, viram abas acessíveis (padrão WAI-ARIA Tabs): setas, Home e End movem o foco,
// e a etapa 6 indica de volta as etapas 1 e 2 (retroalimentação).
(function () {
  function enhance() {
    document.querySelectorAll("[data-saa-chain]:not([data-saa-ready])").forEach(function (chain, index) {
      var steps = Array.prototype.slice.call(chain.querySelectorAll(":scope > .saa-chain__step"));
      if (!steps.length) return;
      chain.setAttribute("data-saa-ready", "");
      chain.classList.add("saa-chain--interactive");
      var list = document.createElement("div");
      list.className = "saa-chain__tabs";
      list.setAttribute("role", "tablist");
      list.setAttribute("aria-label", "Etapas da cadeia de decisão");
      var tabs = steps.map(function (step, i) {
        var heading = step.querySelector("h3");
        var label = heading ? heading.textContent.replace(/¶/g, "").trim() : "Etapa " + (i + 1);
        var tab = document.createElement("button");
        tab.type = "button";
        tab.className = "saa-chain__tab";
        tab.id = "saa-chain-" + index + "-tab-" + i;
        tab.setAttribute("role", "tab");
        tab.setAttribute("aria-controls", step.id);
        tab.innerHTML = '<span class="saa-chain__tab-num" aria-hidden="true">' + (i + 1) + "</span>" +
          '<span class="saa-chain__tab-label"></span>';
        tab.lastChild.textContent = label;
        step.setAttribute("role", "tabpanel");
        step.setAttribute("aria-labelledby", tab.id);
        step.setAttribute("tabindex", "0");
        list.appendChild(tab);
        return tab;
      });
      var loop = document.createElement("p");
      loop.className = "saa-chain__return";
      loop.setAttribute("aria-hidden", "true");
      loop.textContent = "Retroalimentação: da etapa 6 de volta às etapas 1 e 2";
      chain.insertBefore(list, chain.firstChild);
      list.insertAdjacentElement("afterend", loop);
      function select(i, focus) {
        tabs.forEach(function (tab, j) {
          var on = i === j;
          tab.setAttribute("aria-selected", on ? "true" : "false");
          tab.setAttribute("tabindex", on ? "0" : "-1");
          tab.classList.toggle("is-done", j < i);
          steps[j].hidden = !on;
        });
        chain.classList.toggle("saa-chain--feedback", i === tabs.length - 1);
        if (focus) tabs[i].focus();
      }
      tabs.forEach(function (tab, i) {
        tab.addEventListener("click", function () { select(i, false); });
        tab.addEventListener("keydown", function (event) {
          var next = null;
          if (event.key === "ArrowRight" || event.key === "ArrowDown") next = (i + 1) % tabs.length;
          if (event.key === "ArrowLeft" || event.key === "ArrowUp") next = (i - 1 + tabs.length) % tabs.length;
          if (event.key === "Home") next = 0;
          if (event.key === "End") next = tabs.length - 1;
          if (next !== null) { event.preventDefault(); select(next, true); }
        });
      });
      select(0, false);
    });
  }
  // Navegação instantânea do tema: document$ emite a cada página carregada.
  if (window.document$ && typeof window.document$.subscribe === "function") {
    window.document$.subscribe(enhance);
  } else if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", enhance);
  } else {
    enhance();
  }
})();
