/* ==========================================================================
   notas.js — "Mis notas": cada estudiante ve sus notas de controles y certámenes
   con la misma cuenta de la Práctica. Lee public.econ_notas; las políticas RLS
   dejan ver solo las filas propias (el docente ve a todo el curso).
   ========================================================================== */
(function () {
  "use strict";
  // Orden cronológico. Tercer campo: ruta de la hoja con pauta (relativa a la raíz del sitio)
  // o, si no se publica, un texto con la fecha (los talleres se rinden en clases y no se suben antes).
  const EVALS = [
    ["control1", "Control 1", "evaluaciones/control1/"],
    ["certamen1", "Certamen 1", "evaluaciones/certamen1/"],
    ["control2", "Control 2", "evaluaciones/control2/"],
    ["certamen2", "Certamen 2", "evaluaciones/certamen2/"],
    ["taller1", "Taller 1", { fecha: "Lunes 21 de diciembre · en clases" }],
    ["taller2", "Taller 2", { fecha: "Lunes 28 de diciembre · en clases" }],
    ["taller3", "Taller 3", { fecha: "Lunes 4 de enero · en clases" }],
  ];
  const fmt = (n) => Number(n).toLocaleString("es-CL", { maximumFractionDigits: 1 });
  const raiz = () => { try { return new URL(window.__md_scope || "/", location.href); } catch (e) { return new URL("/", location.href); } };

  function celda(fila) {
    if (!fila) return { txt: "Pendiente", cls: "is-pend" };
    if (fila.estado === "ausente") return { txt: "No rendido", cls: "is-aus" };
    return { txt: fmt(fila.nota), cls: "" };
  }

  function vistaEstudiante(area, filas, C) {
    const { h, esc } = C;
    const por = Object.fromEntries(filas.map((f) => [f.evaluacion, f]));
    const lista = h("div", "nt-lista");
    EVALS.forEach(([k, lab, url]) => {
      const c = celda(por[k]);
      const item = h("div", "nt-item" + (c.cls ? " " + c.cls : ""));
      item.innerHTML = `<div class="nt-ev"><strong>${esc(lab)}</strong>` +
        (typeof url === "string" ? `<a href="${new URL(url, raiz()).href}">Ver enunciado y pauta</a>` : `<span class="nt-fecha">${esc(url.fecha)}</span>`) + "</div>" +
        `<div class="nt-nota">${esc(c.txt)}</div>`;
      lista.append(item);
    });
    area.innerHTML = "";
    area.append(lista, h("p", "pr-nota", "Notas en escala de 0 a 100. «Pendiente» significa que esa nota aún no se publica aquí. " +
      "Si ves un error, escríbele al profesor."));
  }

  function vistaDocente(area, filas, C) {
    const { h, esc } = C;
    const alumnos = new Map();
    filas.forEach((f) => {
      const p = f.econ_perfiles || {};
      const k = f.user_id;
      if (!alumnos.has(k)) alumnos.set(k, { nombre: `${p.apellido || ""}, ${p.nombre || ""}`, email: p.email || "", n: {} });
      alumnos.get(k).n[f.evaluacion] = f;
    });
    const orden = [...alumnos.values()].sort((a, b) => a.nombre.localeCompare(b.nombre, "es"));
    const t = h("table", "nt-tabla");
    t.innerHTML = `<thead><tr><th>Estudiante</th>${EVALS.map(([, lab]) => `<th>${esc(lab)}</th>`).join("")}</tr></thead>` +
      `<tbody>${orden.map((a) => `<tr><td><strong>${esc(a.nombre)}</strong><span class="pr-sesion-mail">${esc(a.email)}</span></td>` +
        EVALS.map(([k]) => { const c = celda(a.n[k]); return `<td class="${c.cls}">${esc(c.txt)}</td>`; }).join("") + "</tr>").join("")}</tbody>`;
    area.innerHTML = "";
    const envoltura = h("div", "nt-scroll");
    envoltura.append(t);
    area.append(h("p", "pr-nota", `Vista docente: ${orden.length} estudiantes con notas cargadas. Solo aparecen quienes tienen cuenta.`), envoltura);
  }

  function montar(z) {
    const C = window.EconCuentas;
    if (!C) { z.innerHTML = '<p class="pr-acceso-msg is-bad">Las cuentas no están configuradas.</p>'; return; }
    const { h, esc } = C;
    z.innerHTML = "";
    const caja = h("div", "pr-cuenta");
    const area = h("div", "nt-area");
    z.append(caja, area);
    const entrar = async (sb) => {
      const p = await C.perfilActual(sb);
      if (!p) { area.innerHTML = ""; return C.formAcceso(caja, { soloIngreso: true, alEntrar: entrar }); }
      C.barraSesion(caja, sb, p);
      area.innerHTML = '<p class="pr-nota">Cargando tus notas…</p>';
      const doc = await C.esDocente(sb).catch(() => false);
      const q = doc
        ? sb.from("econ_notas").select("user_id,evaluacion,nota,estado,econ_perfiles(nombre,apellido,email)")
        : sb.from("econ_notas").select("evaluacion,nota,estado").eq("user_id", p.id);
      const { data, error } = await q;
      if (error) { area.innerHTML = '<p class="pr-acceso-msg is-bad">No se pudieron cargar las notas. Recarga la página.</p>'; return; }
      (doc ? vistaDocente : vistaEstudiante)(area, data || [], C);
    };
    C.cliente().then(entrar).catch((e) => { caja.innerHTML = `<p class="pr-acceso-msg is-bad">${esc(e.message)}</p>`; });
  }

  function montarTodo() { document.querySelectorAll(".econ-notas:not([data-ok])").forEach((z) => { z.dataset.ok = 1; montar(z); }); }
  if (typeof document$ !== "undefined") document$.subscribe(montarTodo);
  else document.addEventListener("DOMContentLoaded", montarTodo);
})();
