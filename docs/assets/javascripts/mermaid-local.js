// Diagramas sem requisição a terceiros.
// O tema carrega o Mermaid de uma CDN quando encontra um diagrama e a biblioteca ainda não existe.
// Este script é carregado no <head>, antes do tema: ele redireciona esse carregamento para a cópia
// servida pelo próprio portal (assets/javascripts/vendor/), na mesma versão principal (11).
// O tema continua responsável pela renderização, pelos temas claro e escuro e pela navegação instantânea.
(function () {
  var current = document.currentScript && document.currentScript.src;
  if (!current) return;
  var local = new URL("vendor/mermaid-11.17.2.min.js", current).href;
  var CDN = /^https:\/\/unpkg\.com\/mermaid@11\//;
  var setAttribute = HTMLScriptElement.prototype.setAttribute;
  HTMLScriptElement.prototype.setAttribute = function (name, value) {
    if (String(name).toLowerCase() === "src" && CDN.test(String(value))) value = local;
    return setAttribute.call(this, name, value);
  };
  var descriptor = Object.getOwnPropertyDescriptor(HTMLScriptElement.prototype, "src");
  if (descriptor && descriptor.set) {
    Object.defineProperty(HTMLScriptElement.prototype, "src", {
      configurable: true,
      enumerable: descriptor.enumerable,
      get: descriptor.get,
      set: function (value) { descriptor.set.call(this, CDN.test(String(value)) ? local : value); }
    });
  }
})();
