/* evaluaciones.js — Interruptor "Solo enunciado / Con pauta" y botón de impresión de las hojas de evaluación.
   El modo elegido se recuerda por página en el navegador (solo una comodidad: sin almacenamiento funciona igual). */
(function () {
  "use strict";
  function montar() {
    const papel = document.querySelector(".ev-papel:not([data-ok])");
    if (!papel) return;
    papel.dataset.ok = 1;
    const clave = "econometria-usm:ev-modo:" + location.pathname;
    let modo = "enunciado";
    try { modo = localStorage.getItem(clave) || "enunciado"; } catch (e) { /* nada */ }
    const ctl = document.createElement("div");
    ctl.className = "ev-controles";
    const conPauta = !!papel.querySelector(".ev-pauta");
    ctl.innerHTML = (conPauta ? '<div class="ev-modo" role="group" aria-label="Qué mostrar"><button type="button" data-m="enunciado">Solo enunciado</button>' +
      '<button type="button" data-m="pauta">Con pauta</button></div>' : '') + '<button type="button" class="econ-btn econ-btn-ghost econ-btn-sm">Imprimir o guardar PDF</button>';
    papel.before(ctl);
    const aplicar = (m) => {
      modo = m;
      papel.classList.toggle("is-enunciado", m === "enunciado");
      ctl.querySelectorAll(".ev-modo button").forEach((b) => b.setAttribute("aria-pressed", b.dataset.m === m));
      try { localStorage.setItem(clave, m); } catch (e) { /* nada */ }
    };
    ctl.querySelectorAll(".ev-modo button").forEach((b) => b.addEventListener("click", () => aplicar(b.dataset.m)));
    ctl.querySelector(".econ-btn").addEventListener("click", () => window.print());
    aplicar(modo);
  }
  if (typeof document$ !== "undefined") document$.subscribe(montar);
  else document.addEventListener("DOMContentLoaded", montar);
})();
