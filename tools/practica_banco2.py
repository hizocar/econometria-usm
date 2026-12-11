"""Genera el banco de ejercicios de la Práctica · Segundo bloque (Clases 6 a 9).

    python3 tools/practica_banco2.py        # docs/javascripts/practica-banco2.js y tools/practica-banco2.json
    Rscript tools/practica_verificar2.R     # recalcula cada respuesta en R

Ejercicios para resolver a mano con calculadora: los enunciados entregan los valores críticos
de t y F, y se descartan los casos en que el estadístico queda demasiado cerca del valor crítico.
"""
import json
import math
import random
from pathlib import Path

from scipy import stats

REPO = Path(__file__).resolve().parent.parent
rnd = random.Random(20261117)
ALFAS = [0.01, 0.05, 0.10]


def r4(v):
    return round(float(v), 4)


def fmt(v, d=3):
    s = f"{float(v):.{d}f}"
    return s.rstrip("0").rstrip(".") if "." in s else s


def pct(a):
    return f"{int(round(100 * a))}%"


def tcrit(alfa, gl, colas=2):
    return float(stats.t.ppf(1 - alfa / colas, gl))


def fcrit(alfa, j, gl):
    return float(stats.f.ppf(1 - alfa, j, gl))


def si(x):
    return "sí" if x else "no"


def num(k, lab, ans, dec=2, pts=3, **kw):
    return dict(k=k, lab=lab, ans=ans if kw.get("exacto") else round(float(ans), max(4, dec + 3)), dec=dec, pts=pts, **kw)


def sel(k, lab, ans, opciones, pts=3):
    return dict(k=k, lab=lab, ans=ans, opciones=opciones, pts=pts)


# --------------------------------------------------------------------------------------------
# 1) Interpretar logaritmos
# --------------------------------------------------------------------------------------------
LOG_CTX = {
    "ln": [("log(salario)", "años de experiencia", "año"), ("log(rendimiento del trigo)", "riegos por temporada", "riego"),
           ("log(precio de la vivienda)", "dormitorios", "dormitorio"), ("log(arriendo)", "km al centro", "km")],
    "ll": [("log(cantidad demandada de pan)", "log(precio del pan)", ""), ("log(consumo de bencina)", "log(ingreso del hogar)", ""),
           ("log(producción)", "log(trabajadores)", "")],
    "nl": [("puntaje en una prueba", "log(horas de estudio)", ""), ("gasto en salud (miles de $)", "log(ingreso)", "")],
}


def gen_logs(k):
    tipo = ["ln", "ll", "nl"][k % 3]
    y, x, unidad = rnd.choice(LOG_CTX[tipo])
    if tipo == "ln":
        b = rnd.choice([-0.12, -0.08, -0.05, 0.03, 0.04, 0.06, 0.09, 0.15, 0.2])
        dx = rnd.choice([1, 2, 3])
        aprox, exacto = 100 * b * dx, 100 * (math.exp(b * dx) - 1)
        return dict(id=f"L{k + 1}", tipo="logs", sub="ln", y=y, x=x, b=b, dx=dx,
                    preguntas=[dict(k="aprox", lab=f"Cambio aproximado en y (%) si x sube {dx}", ans=r4(aprox), dec=2, pts=3),
                               dict(k="exacto", lab="Cambio exacto en y (%)", ans=r4(exacto), dec=2, pts=4)],
                    solucion=[f"Modelo log-nivel: 100·β̂ es el cambio porcentual aproximado de y por una unidad de x.",
                              f"Aproximado: 100·{b}·{dx} = <b>{fmt(aprox, 2)}%</b>.",
                              f"Exacto: 100·(e^({b}·{dx}) − 1) = <b>{fmt(exacto, 2)}%</b>. La aproximación empeora cuando |β̂·Δx| es grande (Clase 6, lámina 2)."])
    if tipo == "ll":
        b = rnd.choice([-1.4, -0.8, -0.35, -0.2, 0.3, 0.6, 0.85, 1.2])
        dpx = rnd.choice([1, 5, 10, 20])
        efecto = b * dpx
        elastica = "elástica" if abs(b) > 1 else "inelástica"
        return dict(id=f"L{k + 1}", tipo="logs", sub="ll", y=y, x=x, b=b, dpx=dpx,
                    preguntas=[dict(k="ef", lab=f"Cambio aproximado en y (%) si x sube {dpx}%", ans=r4(efecto), dec=2, pts=4),
                               dict(k="elas", lab="¿La relación es elástica o inelástica?", ans=elastica, opciones=["elástica", "inelástica"], pts=3)],
                    solucion=[f"Modelo log-log: β̂ = {b} es una <b>elasticidad</b>.",
                              f"Δ%y ≈ β̂·Δ%x = {b}·{dpx} = <b>{fmt(efecto, 2)}%</b>.",
                              f"|β̂| = {abs(b)} {'>' if abs(b) > 1 else '<'} 1: la relación es <b>{elastica}</b>."])
    b = rnd.choice([2.5, 4, 8, 12, 20, 35])
    dpx = rnd.choice([1, 10, 20, 50])
    efecto = b / 100 * dpx
    return dict(id=f"L{k + 1}", tipo="logs", sub="nl", y=y, x=x, b=b, dpx=dpx,
                preguntas=[dict(k="ef", lab=f"Cambio en y (unidades) si x sube {dpx}%", ans=r4(efecto), dec=3, pts=4)],
                solucion=["Modelo nivel-log: Δy ≈ (β̂/100)·Δ%x (Clase 6, lámina 13).",
                          f"Δy ≈ ({b}/100)·{dpx} = <b>{fmt(efecto, 3)}</b> unidades de y."])


# --------------------------------------------------------------------------------------------
# 2) Formas cuadráticas
# --------------------------------------------------------------------------------------------
CUAD_CTX = [("salario por hora (US$)", "años de experiencia"), ("rendimiento (quintales/ha)", "kilos de fertilizante"),
            ("consumo eléctrico del hogar (kWh)", "temperatura media (°C)"), ("satisfacción (0 a 100)", "horas de trabajo semanales")]


def gen_cuadratica(k):
    y, x = rnd.choice(CUAD_CTX)
    b1 = rnd.choice([0.4, 0.6, 0.8, 1.2, 1.5, 2.4])
    b2 = -rnd.choice([0.01, 0.02, 0.025, 0.03, 0.04, 0.05])
    b0 = rnd.choice([2, 5, 10, 20])
    x0 = rnd.choice([2, 5, 8, 10, 15])
    pend = b1 + 2 * b2 * x0
    xstar = -b1 / (2 * b2)
    yhat = b0 + b1 * x0 + b2 * x0 ** 2
    return dict(id=f"Q{k + 1}", tipo="cuadratica", y=y, x=x, b0=b0, b1=b1, b2=b2, x0=x0,
                preguntas=[dict(k="pend", lab=f"Efecto de una unidad más de x cuando x = {x0}", ans=r4(pend), dec=3, pts=4),
                           dict(k="xstar", lab="Valor de x donde el efecto cambia de signo", ans=r4(xstar), dec=2, pts=4),
                           dict(k="yhat", lab=f"ŷ cuando x = {x0}", ans=r4(yhat), dec=2, pts=2)],
                solucion=[f"Efecto parcial: Δŷ/Δx ≈ β̂₁ + 2β̂₂x = {b1} + 2·({b2})·{x0} = <b>{fmt(pend, 4)}</b>.",
                          f"Se anula en x* = |β̂₁/(2β̂₂)| = {b1}/(2·{abs(b2)}) = <b>{fmt(xstar, 2)}</b> (Clase 6, lámina 6).",
                          f"ŷ = {b0} + {b1}·{x0} + ({b2})·{x0}² = <b>{fmt(yhat, 3)}</b>."])


# --------------------------------------------------------------------------------------------
# 3) Interacciones
# --------------------------------------------------------------------------------------------
INT_CTX = [("precio de la vivienda (millones)", "m² (decenas)", "baños"), ("nota final", "horas de estudio", "asistencia a ayudantía (0/1)"),
           ("arriendo (miles)", "m² (decenas)", "amoblado (0/1)"), ("salario (miles)", "años de educación", "experiencia (años)")]


def gen_interaccion(k):
    y, x, z = rnd.choice(INT_CTX)
    b1 = rnd.choice([1.2, 2, 3.5, 5])
    b2 = rnd.choice([-6, -4, -2, 1.5, 3])
    b3 = rnd.choice([-0.4, -0.2, 0.3, 0.5, 0.8])
    x0 = rnd.choice([2, 4, 6, 10, 12])
    z0 = rnd.choice([0, 1, 2, 3])
    ez = b2 + b3 * x0
    ex = b1 + b3 * z0
    return dict(id=f"N{k + 1}", tipo="interaccion", y=y, x=x, z=z, b1=b1, b2=b2, b3=b3, x0=x0, z0=z0,
                preguntas=[dict(k="ez", lab=f"Efecto de una unidad más de z cuando x = {x0}", ans=r4(ez), dec=2, pts=4),
                           dict(k="ex", lab=f"Efecto de una unidad más de x cuando z = {z0}", ans=r4(ex), dec=2, pts=4)],
                solucion=[f"Con interacción, Δy/Δz = β₂ + β₃·x y Δy/Δx = β₁ + β₃·z (Clase 6, láminas 8 y 9).",
                          f"Efecto de z con x = {x0}: {b2} + ({b3})·{x0} = <b>{fmt(ez, 3)}</b>.",
                          f"Efecto de x con z = {z0}: {b1} + ({b3})·{z0} = <b>{fmt(ex, 3)}</b>."])


# --------------------------------------------------------------------------------------------
# 4) Reescalar variables
# --------------------------------------------------------------------------------------------
def gen_reescala(k):
    for _ in range(200):
        d = _reescala(k)
        if all(0.001 <= abs(q["ans"]) <= 1e6 for q in d["preguntas"][:2]):
            return d
    raise SystemExit("reescala")


def _reescala(k):
    b = rnd.choice([0.0045, 0.012, 0.35, 2.4, 18.5, 120.0])
    se = round(b / rnd.choice([1.6, 2.5, 3.2, 4.1, 5.5]), 5)
    R2 = rnd.choice([0.18, 0.27, 0.41, 0.56])
    var = rnd.choice(["y", "x"])
    c = rnd.choice([1000, 100, 0.001, 12])
    if var == "y":
        nb, nse, txt = b * c, se * c, f"la variable dependiente se multiplica por {fmt(c, 3)}"
    else:
        nb, nse, txt = b / c, se / c, f"la variable explicativa se multiplica por {fmt(c, 3)}"
    t = b / se
    return dict(id=f"E{k + 1}", tipo="reescala", b=b, se=se, R2=R2, var=var, c=c, txt=txt,
                preguntas=[dict(k="nb", lab="Nuevo β̂", ans=nb, dec=4 if abs(nb) < 1 else 2, pts=3),
                           dict(k="nse", lab="Nuevo error estándar", ans=nse, dec=4 if abs(nse) < 1 else 2, pts=3),
                           dict(k="nt", lab="Nuevo estadístico t", ans=r4(t), dec=2, pts=3),
                           dict(k="nR2", lab="Nuevo R²", ans=R2, dec=2, pts=2)],
                solucion=[("Si y se multiplica por c, β̂ y su error estándar se multiplican por c." if var == "y" else
                           "Si x se multiplica por c, β̂ y su error estándar se dividen por c."),
                          f"Nuevo β̂ = <b>{fmt(nb, 6)}</b>; nuevo se = <b>{fmt(nse, 6)}</b>.",
                          f"El t no cambia: {fmt(b, 6)}/{fmt(se, 6)} = <b>{fmt(t, 3)}</b>; tampoco el R² = <b>{R2}</b> (Clase 6, láminas 10 a 12)."])


# --------------------------------------------------------------------------------------------
# 5) Test t e intervalo
# --------------------------------------------------------------------------------------------
TT_CTX = ["retorno a la educación", "efecto del tamaño del curso", "efecto de la experiencia", "elasticidad precio",
          "efecto de una hora de estudio", "efecto de la distancia al centro"]


def gen_ttest(k):
    for _ in range(500):
        gl = rnd.choice([20, 30, 45, 60, 120, 500])
        alfa = rnd.choice(ALFAS)
        colas = rnd.choice([2, 2, 1])
        a0 = rnd.choice([0, 0, 0, 1, 0.5])
        b = round(rnd.uniform(-1.5, 2.5), 3)
        se = round(rnd.uniform(0.08, 0.6), 3)
        t = (b - a0) / se
        crit = tcrit(alfa, gl, colas)
        if colas == 1:
            rech = t > crit
        else:
            rech = abs(t) > crit
        margen = (t - crit) if colas == 1 else (abs(t) - crit)
        if abs(margen) < 0.3 or abs(t) > 12:
            continue
        lo, hi = b - tcrit(alfa, gl, 2) * se, b + tcrit(alfa, gl, 2) * se
        preg = [dict(k="t", lab="Estadístico t", ans=r4(t), dec=2, pts=3),
                dict(k="dec", lab=f"¿Se rechaza H₀ al {pct(alfa)}?", ans="sí" if rech else "no", opciones=["sí", "no"], pts=3)]
        if colas == 2:
            preg += [dict(k="lo", lab=f"Límite inferior del IC de {pct(1 - alfa)}", ans=r4(lo), dec=2, pts=2),
                     dict(k="hi", lab=f"Límite superior del IC de {pct(1 - alfa)}", ans=r4(hi), dec=2, pts=2)]
        h1 = "≠" if colas == 2 else ">"
        return dict(id=f"T{k + 1}", tipo="ttest", ctx=rnd.choice(TT_CTX), b=b, se=se, gl=gl, alfa=alfa, colas=colas, a0=a0,
                    crit=r4(crit), crit2=r4(tcrit(alfa, gl, 2)), preguntas=preg,
                    solucion=[f"H₀: β = {a0} contra H₁: β {h1} {a0}.",
                              f"t = (β̂ − {a0})/se = ({b} − {a0})/{se} = <b>{fmt(t, 3)}</b>.",
                              f"Valor crítico ({'dos colas' if colas == 2 else 'una cola'}, {pct(alfa)}, {gl} gl) = {fmt(crit, 3)}.",
                              (f"{'|t|' if colas == 2 else 't'} = {fmt(abs(t) if colas == 2 else t, 3)} {'>' if rech else '≤'} {fmt(crit, 3)}: "
                               f"<b>{'se rechaza' if rech else 'no se rechaza'} H₀</b>.")]
                    + ([f"IC de {pct(1 - alfa)}: {b} ± {fmt(tcrit(alfa, gl, 2), 3)}·{se} = <b>({fmt(lo, 3)}; {fmt(hi, 3)})</b>. "
                        f"{'No contiene' if not (lo <= a0 <= hi) else 'Contiene'} a {a0}, coherente con la decisión."] if colas == 2 else []))
    raise SystemExit("ttest")


# --------------------------------------------------------------------------------------------
# 6) Decidir con valores-p
# --------------------------------------------------------------------------------------------
VARS = ["educ", "exper", "tenure", "mujer", "casado", "edad", "ingreso", "urbano"]


def gen_pvalor(k):
    vs = rnd.sample(VARS, 3)
    ps = [rnd.choice([0.0004, 0.003, 0.008, 0.021, 0.034, 0.047, 0.062, 0.088, 0.13, 0.41]) for _ in vs]
    alfa = rnd.choice(ALFAS)
    i = rnd.randrange(3)
    coef_pos = rnd.random() < 0.5
    p1 = ps[i] / 2 if coef_pos else 1 - ps[i] / 2
    preg = [dict(k=f"s{j}", lab=f"¿{v} es significativa al {pct(alfa)}? (valor-p = {p})", ans="sí" if p < alfa else "no",
                 opciones=["sí", "no"], pts=2) for j, (v, p) in enumerate(zip(vs, ps))]
    preg.append(dict(k="p1", lab=f"Valor-p de una cola para H₁: β_{vs[i]} > 0", ans=r4(p1), dec=4, pts=4))
    return dict(id=f"P{k + 1}", tipo="pvalor", vs=vs, ps=ps, alfa=alfa, i=i, signo="positivo" if coef_pos else "negativo",
                preguntas=preg,
                solucion=[f"Se rechaza H₀: βⱼ = 0 al {pct(alfa)} si el valor-p es menor que {alfa}."]
                + [f"{v}: {p} {'<' if p < alfa else '≥'} {alfa} ⇒ <b>{'significativa' if p < alfa else 'no significativa'}</b>." for v, p in zip(vs, ps)]
                + [(f"Una cola: como el coeficiente de {vs[i]} es {'positivo' if coef_pos else 'negativo'}, el valor-p de H₁: β > 0 es "
                    + (f"la mitad del de dos colas: {ps[i]}/2 = <b>{fmt(p1, 4)}</b>." if coef_pos else
                       f"1 − {ps[i]}/2 = <b>{fmt(p1, 4)}</b>: un coeficiente negativo no es evidencia de β > 0 (Clase 7, lámina 18)."))])


# --------------------------------------------------------------------------------------------
# 7) Combinaciones lineales de parámetros
# --------------------------------------------------------------------------------------------
def gen_combinacion(k):
    for _ in range(500):
        b1, b2 = round(rnd.uniform(0.5, 6), 2), round(rnd.uniform(0.2, 4), 2)
        v1, v2 = round(rnd.uniform(0.1, 1.5), 3), round(rnd.uniform(0.05, 1), 3)
        cov = round(rnd.uniform(-0.6, 0.6) * math.sqrt(v1 * v2), 3)
        c = rnd.choice([1, 2, 3])
        gl = rnd.choice([40, 80, 137, 300])
        alfa = 0.05
        var = v1 + c * c * v2 - 2 * c * cov
        if var <= 0:
            continue
        se = math.sqrt(var)
        t = (b1 - c * b2) / se
        crit = tcrit(alfa, gl)
        if abs(abs(t) - crit) < 0.3 or abs(t) > 10:
            continue
        rech = abs(t) > crit
        hip = "β₁ = β₂" if c == 1 else f"β₁ = {c}β₂"
        return dict(id=f"K{k + 1}", tipo="combinacion", b1=b1, b2=b2, v1=v1, v2=v2, cov=cov, c=c, gl=gl, crit=r4(crit), hip=hip,
                    preguntas=[dict(k="var", lab=f"Var(β̂₁ − {c if c > 1 else ''}β̂₂)".replace("−  ", "− "), ans=r4(var), dec=3, pts=4),
                               dict(k="t", lab="Estadístico t", ans=r4(t), dec=2, pts=3),
                               dict(k="dec", lab="¿Se rechaza H₀ al 5%?", ans="sí" if rech else "no", opciones=["sí", "no"], pts=3)],
                    solucion=[f"H₀: {hip} ⇔ β₁ − {c}β₂ = 0.",
                              f"Var(β̂₁ − {c}β̂₂) = Var(β̂₁) + {c * c}·Var(β̂₂) − {2 * c}·Cov = {v1} + {c * c}·{v2} − {2 * c}·({cov}) = <b>{fmt(var, 4)}</b>.",
                              f"t = ({b1} − {c}·{b2})/√{fmt(var, 4)} = {fmt(b1 - c * b2, 3)}/{fmt(se, 4)} = <b>{fmt(t, 3)}</b>.",
                              f"|t| {'>' if rech else '≤'} {fmt(crit, 3)} (t con {gl} gl al 5%): <b>{'se rechaza' if rech else 'no se rechaza'} H₀</b> (Clase 8)."])
    raise SystemExit("combinacion")


# --------------------------------------------------------------------------------------------
# 8) Test F con SSR o con R²
# --------------------------------------------------------------------------------------------
def gen_ftest(k):
    for _ in range(800):
        n = rnd.choice([60, 90, 120, 200, 353, 500])
        kk = rnd.choice([3, 4, 5, 6])
        j = rnd.randint(2, kk - 1)
        gl = n - kk - 1
        forma = "ssr" if k % 2 == 0 else "r2"
        if forma == "ssr":
            ssru = round(rnd.uniform(80, 400), 1)
            ssrr = round(ssru * (1 + rnd.uniform(0.005, 0.12)), 1)
            F = (ssrr - ssru) / ssru * gl / j
        else:
            r2u = round(rnd.uniform(0.2, 0.7), 3)
            r2r = round(r2u - rnd.uniform(0.003, 0.06), 3)
            F = (r2u - r2r) / (1 - r2u) * gl / j
        crit = fcrit(0.05, j, gl)
        if abs(F - crit) < 0.4 or F > 60:
            continue
        rech = F > crit
        d = dict(id=f"F{k + 1}", tipo="ftest", forma=forma, n=n, kk=kk, j=j, crit=r4(crit),
                 preguntas=[dict(k="gl", lab="Grados de libertad del denominador (n − k − 1)", ans=gl, dec=0, pts=2, exacto=True),
                            dict(k="F", lab="Estadístico F", ans=r4(F), dec=2, pts=4),
                            dict(k="dec", lab="¿Se rechaza H₀ al 5%?", ans="sí" if rech else "no", opciones=["sí", "no"], pts=3)])
        if forma == "ssr":
            d.update(ssrr=ssrr, ssru=ssru)
            paso = f"F = [({ssrr} − {ssru})/{ssru}]·({gl}/{j}) = <b>{fmt(F, 3)}</b>."
        else:
            d.update(r2r=r2r, r2u=r2u)
            paso = f"F = [({r2u} − {r2r})/(1 − {r2u})]·({gl}/{j}) = <b>{fmt(F, 3)}</b>."
        d["solucion"] = [f"n − k − 1 = {n} − {kk} − 1 = <b>{gl}</b>; se testean j = {j} restricciones.", paso,
                         f"F {'>' if rech else '≤'} {fmt(crit, 3)} = F({j}, {gl}) al 5%: <b>{'se rechaza' if rech else 'no se rechaza'} H₀</b> (Clase 9)."]
        return d
    raise SystemExit("ftest")


# --------------------------------------------------------------------------------------------
# 9) Significancia global
# --------------------------------------------------------------------------------------------
def gen_fglobal(k):
    for _ in range(800):
        n = rnd.choice([25, 40, 60, 100, 250])
        kk = rnd.choice([2, 3, 4, 5, 8])
        gl = n - kk - 1
        r2 = round(rnd.uniform(0.04, 0.45), 3)
        F = r2 / (1 - r2) * gl / kk
        crit = fcrit(0.05, kk, gl)
        if abs(F - crit) < 0.4:
            continue
        rech = F > crit
        return dict(id=f"G{k + 1}", tipo="fglobal", n=n, kk=kk, r2=r2, crit=r4(crit),
                    preguntas=[dict(k="F", lab="F de significancia global", ans=r4(F), dec=2, pts=4),
                               dict(k="dec", lab="¿El modelo es globalmente significativo al 5%?", ans="sí" if rech else "no", opciones=["sí", "no"], pts=3)],
                    solucion=[f"F = [R²/(1 − R²)]·[(n − k − 1)/k] = [{r2}/{fmt(1 - r2, 3)}]·({gl}/{kk}) = <b>{fmt(F, 3)}</b> (Clase 9, lámina 20).",
                              f"F {'>' if rech else '≤'} {fmt(crit, 3)} = F({kk}, {gl}) al 5%: <b>{'sí' if rech else 'no'}</b>."
                              + ("" if rech else " Un R² bajo con pocos datos puede no bastar para rechazar.")])
    raise SystemExit("fglobal")


# --------------------------------------------------------------------------------------------
# 10) Errores tipo I y II
# --------------------------------------------------------------------------------------------
def gen_errores(k):
    tipo = k % 3
    if tipo == 0:
        m = rnd.choice([200, 500, 1000, 2000])
        alfa = rnd.choice(ALFAS)
        return dict(id=f"R{k + 1}", tipo="errores", sub="tipo1", m=m, alfa=alfa,
                    preguntas=[dict(k="n", lab="Rechazos esperados", ans=m * alfa, dec=0, pts=4)],
                    solucion=[f"Si H₀ es verdadera, cada test rechaza con probabilidad α = {alfa}: es la probabilidad de error tipo I.",
                              f"Rechazos esperados = {m}·{alfa} = <b>{fmt(m * alfa, 1)}</b> (todos son errores tipo I)."])
    if tipo == 1:
        beta = rnd.choice([0.1, 0.2, 0.35, 0.5])
        return dict(id=f"R{k + 1}", tipo="errores", sub="poder", beta=beta,
                    preguntas=[dict(k="p", lab="Poder del test", ans=r4(1 - beta), dec=2, pts=3),
                               dict(k="n", lab="Más datos: ¿el poder sube o baja?", ans="sube", opciones=["sube", "baja"], pts=2)],
                    solucion=[f"Poder = 1 − P(error tipo II) = 1 − {beta} = <b>{fmt(1 - beta, 2)}</b>.",
                              "Con más observaciones el error tipo II baja y el poder <b>sube</b> (Clase 7, lámina 9)."])
    a1, a2 = rnd.sample(ALFAS, 2)
    mayor = "α = " + str(max(a1, a2))
    return dict(id=f"R{k + 1}", tipo="errores", sub="compara", a1=a1, a2=a2,
                preguntas=[dict(k="m", lab="¿Con qué α es mayor la probabilidad de error tipo I?", ans=mayor,
                                opciones=[f"α = {min(a1, a2)}", f"α = {max(a1, a2)}"], pts=3),
                           dict(k="b", lab="Con n fijo, ¿con qué α es mayor la probabilidad de error tipo II?", ans=f"α = {min(a1, a2)}",
                                opciones=[f"α = {min(a1, a2)}", f"α = {max(a1, a2)}"], pts=3)],
                solucion=["α es justamente la probabilidad de error tipo I: más α, más errores tipo I.",
                          "Con n fijo hay un trade-off: un α más chico hace más difícil rechazar, así que aumenta el error tipo II."])


# --------------------------------------------------------------------------------------------
# 11) Problemas de desarrollo (varias partes encadenadas, dificultad media-alta)
# --------------------------------------------------------------------------------------------
CASO_INTERP = [dict(y="log(salario)", x1="educ", x2="exper", d="mujer", u1="año de educación", u2="año de experiencia", dd="ser mujer"),
               dict(y="log(precio de la vivienda)", x1="dormitorios", x2="antigüedad", d="piscina", u1="dormitorio", u2="año de antigüedad", dd="tener piscina"),
               dict(y="log(rendimiento por hectárea)", x1="riegos", x2="fertilizante", d="orgánico", u1="riego", u2="decena de kilos de fertilizante", dd="ser orgánico")]


def gen_caso_interp(k):
    c = CASO_INTERP[k % len(CASO_INTERP)]
    while True:
        b1 = round(rnd.uniform(0.02, 0.12), 3)
        se1 = round(rnd.uniform(0.006, 0.03), 4)
        xs = rnd.uniform(15, 40)
        b2 = round(rnd.uniform(0.02, 0.07), 4)
        b3 = round(-b2 / (2 * xs), 5)
        b4 = round(rnd.uniform(-0.35, 0.3), 3)
        x0 = rnd.choice([3, 5, 8, 10, 12, 15, 20])
        a0 = round(b1 + rnd.choice([-1, 1]) * rnd.uniform(0.005, 0.05), 2)
        n = rnd.choice([250, 400, 526, 700, 935])
        r2 = round(rnd.uniform(0.12, 0.45), 3)
        gl = n - 5
        t = (b1 - a0) / se1
        crit = tcrit(0.05, gl)
        F = r2 / (1 - r2) * gl / 4
        if abs(abs(t) - crit) >= 0.3 and abs(t) < 12 and abs(b4) >= 0.03:
            break
    xstar = -b2 / (2 * b3)
    fcr = fcrit(0.05, 4, gl)
    return dict(id=f"DI{k + 1}", tipo="caso_interp", **{f"v_{kk}": v for kk, v in c.items()}, b1=b1, se1=se1, b2=b2, b3=b3, b4=b4,
                x0=x0, a0=a0, n=n, r2=r2, crit=r4(crit), fcr=r4(fcr),
                preguntas=[num("p1", f"a) Efecto % aproximado de un {c['u1']} más", 100 * b1, 2, 2),
                           num("p4", f"b) Efecto % exacto de {c['dd']}", 100 * (math.exp(b4) - 1), 2, 3),
                           num("p2", f"c) Efecto % de una unidad más de {c['x2']} ({c['u2']}), evaluado en {c['x2']} = {x0}", 100 * (b2 + 2 * b3 * x0), 3, 3),
                           num("xs", f"d) Valor de {c['x2']} en que su efecto se anula", xstar, 1, 3),
                           num("t", f"e) t para H₀: β₁ = {a0}", t, 2, 3),
                           sel("dec", "f) Decisión al 5% (dos colas)", "se rechaza" if abs(t) > crit else "no se rechaza", ["se rechaza", "no se rechaza"], 2),
                           num("F", "g) F de significancia global", F, 2, 3)],
                solucion=[f"a) Modelo log-nivel: 100·β₁ = <b>{fmt(100 * b1, 2)}%</b> por {c['u1']} (Clase 6, lámina 3).",
                          f"b) Para una dummy el cambio exacto es 100·(e^β₄ − 1) = 100·(e^{b4} − 1) = <b>{fmt(100 * (math.exp(b4) - 1), 3)}%</b>; la aproximación 100·β₄ = {fmt(100 * b4, 1)}% se aleja cuando |β₄| crece.",
                          f"c) Con término cuadrático: 100·(β₂ + 2β₃·{c['x2']}) = 100·({b2} + 2·({b3})·{x0}) = <b>{fmt(100 * (b2 + 2 * b3 * x0), 4)}%</b> (Clase 6, lámina 5).",
                          f"d) El efecto se anula en −β₂/(2β₃) = {b2}/(2·{abs(b3)}) = <b>{fmt(xstar, 2)}</b> (lámina 6).",
                          f"e) t = ({b1} − {a0})/{se1} = <b>{fmt(t, 3)}</b>; f) con {gl} gl el crítico es {fmt(crit, 3)}: <b>{'se rechaza' if abs(t) > crit else 'no se rechaza'}</b> H₀ (Clase 7).",
                          f"g) F = [R²/(1 − R²)]·[(n − k − 1)/k] = [{r2}/{fmt(1 - r2, 3)}]·({gl}/4) = <b>{fmt(F, 3)}</b>, contra F(4, {gl}) = {fmt(fcr, 3)} (Clase 9, lámina 20)."])


def gen_caso_comb(k):
    while True:
        gl = rnd.choice([60, 120, 300, 900])
        crit = tcrit(0.05, gl)
        if k % 2 == 0:
            sub = "diff"
            b1, b2 = round(rnd.uniform(0.02, 0.12), 4), round(rnd.uniform(0.04, 0.13), 4)
            v1, v2 = round(rnd.uniform(0.4, 4) * 1e-4, 6), round(rnd.uniform(0.2, 2) * 1e-4, 6)
            cov = round(rnd.uniform(-0.6, 0.8) * math.sqrt(v1 * v2), 7)
            th, var = b1 - b2, v1 + v2 - 2 * cov
        else:
            sub = "suma"
            b1, b2 = round(rnd.uniform(0.2, 0.6), 3), round(rnd.uniform(0.35, 0.85), 3)
            v1, v2 = round(rnd.uniform(0.6, 4) * 1e-3, 5), round(rnd.uniform(0.6, 4) * 1e-3, 5)
            cov = round(-rnd.uniform(0.1, 0.8) * math.sqrt(v1 * v2), 6)
            th, var = b1 + b2 - 1, v1 + v2 + 2 * cov
        if var <= 0:
            continue
        se = math.sqrt(var)
        t = th / se
        if abs(abs(t) - crit) >= 0.3 and abs(t) < 10:
            break
    lo, hi = th - crit * se, th + crit * se
    hip = "β₁ = β₂" if sub == "diff" else "β₁ + β₂ = 1"
    sig = "−" if sub == "diff" else "+"
    return dict(id=f"DC{k + 1}", tipo="caso_comb", sub=sub, b1=b1, b2=b2, v1=v1, v2=v2, cov=cov, gl=gl, crit=r4(crit),
                preguntas=[num("th", "a) θ̂ (la combinación que se testea)", th, 4, 2), num("var", "b) Var(θ̂)", var, 6, 3),
                           num("se", "c) se(θ̂)", se, 4, 2), num("t", "d) Estadístico t", t, 2, 3),
                           sel("dec", f"e) ¿Se rechaza H₀: {hip} al 5%?", si(abs(t) > crit), ["sí", "no"], 2),
                           num("lo", "f) Límite inferior del IC de 95% para θ", lo, 4, 2), num("hi", "g) Límite superior del IC de 95% para θ", hi, 4, 2)],
                solucion=[(f"a) H₀: β₁ = β₂ equivale a θ = β₁ − β₂ = 0: θ̂ = {b1} − {b2} = <b>{fmt(th, 4)}</b>." if sub == "diff" else
                           f"a) H₀: β₁ + β₂ = 1 (rendimientos constantes) equivale a θ = β₁ + β₂ − 1 = 0: θ̂ = {b1} + {b2} − 1 = <b>{fmt(th, 4)}</b>."),
                          f"b) Var(θ̂) = Var(β̂₁) + Var(β̂₂) {sig} 2·Cov = {v1} + {v2} {sig} 2·({cov}) = <b>{fmt(var, 7)}</b> (Clase 8, láminas 2 y 3).",
                          f"c) se(θ̂) = √{fmt(var, 7)} = <b>{fmt(se, 5)}</b>; d) t = {fmt(th, 4)}/{fmt(se, 5)} = <b>{fmt(t, 3)}</b>.",
                          f"e) Con {gl} gl el crítico es {fmt(crit, 3)}: <b>{'se rechaza' if abs(t) > crit else 'no se rechaza'}</b> H₀.",
                          f"f–g) IC: {fmt(th, 4)} ± {fmt(crit, 3)}·{fmt(se, 5)} = <b>({fmt(lo, 4)}; {fmt(hi, 4)})</b>: {'no contiene' if not lo <= 0 <= hi else 'contiene'} el 0, coherente con e).",
                          "Ignorar la covarianza daría otro error estándar y podría cambiar la conclusión."])


def gen_caso_f(k):
    while True:
        n = rnd.choice([80, 120, 200, 350, 600])
        kk = rnd.choice([4, 5, 6])
        j = rnd.randint(2, kk - 1)
        gl = n - kk - 1
        sst = round(rnd.uniform(200, 900), 1)
        r2u = rnd.uniform(0.25, 0.6)
        ssru = round(sst * (1 - r2u), 1)
        ssrr = round(ssru * (1 + rnd.uniform(0.004, 0.1)), 1)
        F = (ssrr - ssru) / ssru * gl / j
        c5, c1 = fcrit(0.05, j, gl), fcrit(0.01, j, gl)
        if min(abs(F - c5), abs(F - c1)) >= 0.3:
            break
    R2u, R2r = 1 - ssru / sst, 1 - ssrr / sst
    return dict(id=f"DF{k + 1}", tipo="caso_f", n=n, kk=kk, j=j, sst=sst, ssru=ssru, ssrr=ssrr, c5=r4(c5), c1=r4(c1),
                preguntas=[num("r2u", "a) R² del modelo no restringido", R2u, 4, 2), num("r2r", "b) R² del modelo restringido", R2r, 4, 2),
                           num("gl", "c) n − k − 1", gl, 0, 2, exacto=True), num("F", "d) Estadístico F", F, 2, 4),
                           sel("d5", "e) ¿Se rechaza al 5%?", si(F > c5), ["sí", "no"], 2), sel("d1", "f) ¿Y al 1%?", si(F > c1), ["sí", "no"], 2)],
                solucion=[f"a–b) R² = 1 − SSR/SST: R²_ur = 1 − {ssru}/{sst} = <b>{fmt(R2u, 4)}</b>; R²_r = 1 − {ssrr}/{sst} = <b>{fmt(R2r, 4)}</b>.",
                          f"c) n − k − 1 = {n} − {kk} − 1 = <b>{gl}</b>, y se excluyen j = {j} variables.",
                          f"d) F = [(SSR_r − SSR_ur)/SSR_ur]·[(n − k − 1)/j] = [({ssrr} − {ssru})/{ssru}]·({gl}/{j}) = <b>{fmt(F, 3)}</b>. Con los R² da lo mismo, porque ambos modelos tienen la misma y (Clase 9, láminas 9 y 10).",
                          f"e) F({j}, {gl}) al 5% = {fmt(c5, 3)}: <b>{si(F > c5)}</b>. f) Al 1% = {fmt(c1, 3)}: <b>{si(F > c1)}</b>."
                          + (" Rechazar al 5% pero no al 1% es posible: el crítico al 1% es mayor." if c5 < F <= c1 else "")])


# --------------------------------------------------------------------------------------------
# Lectura de salidas de R y más práctica de interpretación. Semilla propia: agregar ítems aquí
# no altera los bancos anteriores, cuyas respuestas ya están guardadas con el id de cada ejercicio.
# --------------------------------------------------------------------------------------------
rnd9 = random.Random(91213)

# forma: (variable dependiente, unidad de y, variable explicativa, unidad de x, β̂₁, Δx)
LX = {
    "nn": [("tiempo en una maratón", "minutos", "horas de entrenamiento por semana", -4.2, 3), ("consumo eléctrico del hogar", "kWh al mes", "personas en el hogar", 38.5, 2),
           ("sueño por noche", "minutos", "tazas de café al día", -11.4, 2), ("litros de leche por vaca", "litros al día", "kilos de concentrado", 1.35, 4)],
    "ln": [("log(pasajeros de un recorrido)", "", "buses por hora", 0.021, 3), ("log(visitas a un museo)", "", "días de lluvia en el mes", -0.013, 4),
           ("log(tiempo de entrega)", "", "pisos del edificio", 0.017, 2), ("log(peso de un salmón)", "", "gramos de alimento al día", 0.008, 5)],
    "ll": [("log(caudal de un río)", "", "log(lluvia acumulada)", 1.18, 5), ("log(basura domiciliaria)", "", "log(habitantes de la comuna)", 0.92, 10),
           ("log(peso de un árbol)", "", "log(diámetro del tronco)", 2.4, 3), ("log(tiempo de viaje)", "", "log(distancia)", 0.64, 5)],
    "nl": [("especies de aves en una isla", "especies", "log(superficie de la isla)", 14.0, 10), ("puntaje de un test de vocabulario", "puntos", "log(libros en el hogar)", 22.0, 5),
           ("esperanza de vida del país", "años", "log(gasto en salud por persona)", 5.6, 10), ("decibeles en una sala", "dB", "log(número de personas)", 8.5, 4)],
}


def gen_lectura(k):
    f = ["nn", "ln", "ll", "nl"][k % 4]
    y, uy, x, b, dx = LX[f][k // 4]
    px, py = f in ("ll", "nl"), f in ("ln", "ll")
    ef = {"nn": b * dx, "ln": 100 * b * dx, "ll": b * dx, "nl": b / 100 * dx}[f]
    nombre = {"nn": "nivel-nivel", "ln": "log-nivel", "ll": "log-log", "nl": "nivel-log"}[f]
    regla = {"nn": "Δy = β₁·Δx", "ln": "Δ%y ≈ (100·β₁)·Δx", "ll": "Δ%y ≈ β₁·Δ%x", "nl": "Δy ≈ (β₁/100)·Δ%x"}[f]
    sube = f"x sube {dx}%" if px else f"x sube {dx} unidades"
    return dict(id=f"LX{k + 1}", tipo="lectura", y=y, uy=uy, x=x, b=b, dx=dx, f=f,
                preguntas=[sel("cx", "Al leer β̂₁, el cambio de x se mide…", "en %" if px else "en unidades", ["en unidades", "en %"], 2),
                           sel("cy", "…y el cambio de y se mide…", "en %" if py else "en unidades", ["en unidades", "en %"], 2),
                           num("ef", f"Cambio aproximado de y si {sube} (en {'%' if py else 'unidades de y'})", ef, 3, 4),
                           sel("el", "¿β̂₁ es una elasticidad?", si(f == "ll"), ["sí", "no"], 2)],
                solucion=[f"El modelo es <b>{nombre}</b>: {'x está en logaritmo, así que su cambio se lee en %' if px else 'x está en niveles, así que su cambio se lee en unidades'}; "
                          + ("y está en logaritmo, así que su cambio se lee en %." if py else "y está en niveles, así que su cambio se lee en sus unidades."),
                          f"Regla de la tabla resumen (Clase 6, lámina 13): {regla}.",
                          f"Con β̂₁ = {b} y un aumento de {dx}{'%' if px else ''}: <b>{fmt(ef, 3)}{'%' if py else ''}</b>{'' if py else ' ' + uy}.",
                          "Es una <b>elasticidad</b>, porque relaciona dos cambios porcentuales." if f == "ll" else "<b>No</b> es una elasticidad: eso ocurre solo cuando las dos variables están en logaritmo."])


# (variable dependiente, rango del intercepto, [(regresor, signo esperado, rango del error estándar)])
SR_CTX = [("consumo eléctrico (kWh)", (40, 90), [("personas", 1, (3, 9)), ("electrodom", 1, (1, 4))]),
          ("tiempo de maratón (min)", (210, 280), [("km_semana", -1, (0.08, 0.3)), ("edad", 1, (0.1, 0.4))]),
          ("peso del salmón (g)", (900, 1600), [("alimento", 1, (6, 20)), ("temperatura", 1, (10, 40))]),
          ("batería (horas)", (14, 22), [("brillo", -1, (0.01, 0.04)), ("meses_uso", -1, (0.02, 0.07))]),
          ("leche por vaca (litros)", (8, 16), [("pastoreo", 1, (0.1, 0.35)), ("concentrado", 1, (0.12, 0.4))]),
          ("presión arterial (mmHg)", (85, 110), [("sal", 1, (0.2, 0.6)), ("caminata", -1, (0.02, 0.09))]),
          ("paltas por árbol (kg)", (12, 35), [("riego", 1, (0.06, 0.2)), ("abono", 1, (0.3, 0.9))]),
          ("entrega (min)", (5, 12), [("distancia", 1, (0.2, 0.7)), ("pisos", 1, (0.15, 0.6))])]


def par(v):
    """Un número negativo va entre paréntesis dentro de una operación."""
    return f"({v})" if float(v) < 0 else f"{v}"


def gen_salida(k):
    """Tabla de coeficientes de summary(lm()) con tres celdas borradas."""
    y, r0, xs = SR_CTX[k % len(SR_CTX)]
    vs = [x[0] for x in xs]
    n = rnd9.choice([28, 43, 63, 83, 123, 203])
    gl = n - 3
    crit = tcrit(0.05, gl)
    while True:
        b0 = round(rnd9.uniform(*r0), 3)
        se = [round(b0 / rnd9.uniform(3, 14), 3)] + [round(rnd9.uniform(*x[2]), 3) for x in xs]
        b = [b0] + [round(se[m + 1] * x[1] * rnd9.uniform(0.5, 6), 3) for m, x in enumerate(xs)]
        t = [round(b[i] / se[i], 3) for i in range(3)]
        if min(abs(abs(t[1]) - crit), abs(abs(t[2]) - crit)) >= 0.25 and abs(b[1]) >= 0.05:
            break
    se1 = b[1] / t[1]
    b2 = se[2] * t[2]
    sig = [v for v, tt in zip(vs, t[1:]) if abs(tt) > crit]
    cual = "ambas" if len(sig) == 2 else "ninguna" if not sig else f"solo {sig[0]}"
    return dict(id=f"SR{k + 1}", tipo="salida", y=y, vs=vs, n=n, crit=r4(crit),
                filas=[["(Intercept)", b[0], se[0], None], [vs[0], b[1], None, t[1]], [vs[1], None, se[2], t[2]]],
                preguntas=[num("gl", "Grados de libertad de los residuos", gl, 0, 2, exacto=True), num("t0", "t value de (Intercept)", b[0] / se[0], 3, 2),
                           num("se1", f"Std. Error de {vs[0]}", se1, 3, 3), num("b2", f"Estimate de {vs[1]}", b2, 3, 3),
                           sel("sig", "¿Qué variables son significativas al 5% (dos colas)?", cual, ["ambas", f"solo {vs[0]}", f"solo {vs[1]}", "ninguna"], 3)],
                solucion=[f"Hay 2 variables más el intercepto: gl = {n} − 2 − 1 = <b>{gl}</b>.",
                          f"En la salida de R, t value = Estimate / Std. Error, que es el t para H₀: βⱼ = 0. Para el intercepto: {b[0]}/{se[0]} = <b>{fmt(b[0] / se[0], 3)}</b>.",
                          f"Se despeja el error estándar: {b[1]}/{par(t[1])} = <b>{fmt(se1, 3)}</b>.",
                          f"Se despeja el coeficiente: {se[2]}·{par(t[2])} = <b>{fmt(b2, 3)}</b>. Tiene el mismo signo que su t.",
                          f"Se compara |t| con {fmt(crit, 3)}: |{t[1]}| {'&gt;' if abs(t[1]) > crit else '&lt;'} {fmt(crit, 3)} y |{t[2]}| {'&gt;' if abs(t[2]) > crit else '&lt;'} {fmt(crit, 3)}. Resultado: <b>{cual}</b>."])


UC_CTX = [(">", "un repelente alarga la protección (minutos por gramo)", 0), ("<", "la altitud reduce la temperatura (°C por cada 100 m)", 0),
          (">", "cada litro de riego aporta más de 2 kilos de paltas", 2), ("<", "cada hora de ensayo reduce los errores en más de 1.5", -1.5),
          (">", "cada mes de rehabilitación suma más de 4 puntos de movilidad", 4), ("<", "cada día de lluvia resta más de 10 visitantes al parque", -10),
          (">", "el sueño mejora el puntaje de memoria (puntos por hora)", 0)]


def gen_unacola(k):
    d, txt, a0 = UC_CTX[k % len(UC_CTX)]
    alfa = rnd9.choice([0.01, 0.05, 0.05, 0.10])
    gl = rnd9.choice([22, 30, 45, 60, 90, 120])
    c1, c2 = tcrit(alfa, gl, 1), tcrit(alfa, gl, 2)
    caso = k % 4   # 0: rechaza claro; 1: rechaza con una cola y no con dos; 2: no rechaza; 3: apunta hacia el lado contrario
    while True:
        se = round(rnd9.uniform(0.12, 0.9) * (1 if abs(a0) < 5 else 2.5), 3)
        tt = {0: c2 + rnd9.uniform(0.3, 2), 1: (c1 + c2) / 2, 2: rnd9.uniform(0.3, c1 - 0.25), 3: -rnd9.uniform(1.2, 3.5)}[caso] * (1 if d == ">" else -1)
        b = round(a0 + tt * se, 3)
        t = (b - a0) / se
        s = t if d == ">" else -t
        if min(abs(s - c1), abs(abs(t) - c2)) >= 0.08:
            break
    r1, r2 = s > c1, abs(t) > c2
    zona = f"t > {fmt(c1, 3)}" if d == ">" else f"t < −{fmt(c1, 3)}"
    otra = f"t < −{fmt(c1, 3)}" if d == ">" else f"t > {fmt(c1, 3)}"
    fin = ("Con una cola se rechaza y con dos no: la alternativa se elige <em>antes</em> de mirar los datos." if r1 and not r2 else
           "El estimador apunta al lado contrario de H₁: con una cola nunca se rechaza, aunque |t| sea grande." if s < 0 else
           "Ambos tests llevan a la misma decisión.")
    neg = par(a0)
    return dict(id=f"UC{k + 1}", tipo="unacola", dir=d, txt=txt, a0=a0, b=b, se=se, gl=gl, alfa=alfa, c1=r4(c1), c2=r4(c2),
                preguntas=[sel("h1", "Hipótesis alternativa", f"β {d} {a0}", [f"β > {a0}", f"β < {a0}", f"β ≠ {a0}"], 2), num("t", "Estadístico t", t, 3, 3),
                           sel("zona", "Zona de rechazo", zona, [zona, otra][:: 1 if k % 3 else -1] + [f"|t| > {fmt(c1, 3)}"], 2),
                           sel("dec", "¿Se rechaza H₀ con una cola?", si(r1), ["sí", "no"], 2), sel("dec2", "¿Y con un test de dos colas?", si(r2), ["sí", "no"], 2)],
                solucion=[f"Lo que se quiere respaldar con los datos va en la alternativa: H₁: <b>β {'&gt;' if d == '>' else '&lt;'} {a0}</b>, contra H₀: β = {a0} (Clase 7, lámina 18).",
                          f"t = (β̂ − a)/se = ({b} − {neg})/{se} = <b>{fmt(t, 3)}</b>.",
                          f"Toda la probabilidad α = {pct(alfa)} va en la cola {'derecha' if d == '>' else 'izquierda'}: se rechaza si <b>{zona.replace('<', '&lt;').replace('>', '&gt;')}</b>.",
                          f"Una cola: <b>{si(r1)}</b> se rechaza. Dos colas (crítico {fmt(c2, 3)}): <b>{si(r2)}</b> se rechaza.", fin])


# Regresores en la misma unidad, para que H₀: β_i = c·β_j tenga sentido
VC_CTX = [("puntaje en un test de inglés", "horas semanales", ["h_solo", "h_grupo", "h_tutor"]), ("altura de una planta (cm)", "gramos", ["abono_A", "abono_B", "abono_C"]),
          ("firmas reunidas en una campaña", "horas", ["h_calle", "h_puerta", "h_redes"]), ("kilos de paltas por árbol", "decenas de litros", ["riego_am", "riego_pm", "lluvia"]),
          ("resistencia de un corredor (min)", "kilómetros", ["km_llano", "km_cerro", "km_pista"]), ("masa muscular ganada (g)", "gramos diarios", ["prot_animal", "prot_vegetal", "prot_polvo"])]


def gen_vcovr(k):
    """Combinación de parámetros leyendo coef(m) y vcov(m)."""
    y, uni, vs = VC_CTX[k % len(VC_CTX)]
    noms = ["(Intercept)"] + vs
    gl = rnd9.choice([36, 46, 56, 76, 96, 146])
    crit = tcrit(0.05, gl)
    i, j = [(1, 2), (2, 3), (1, 3), (3, 2)][(k + k // 6) % 4]
    c = 2 if k % 4 == 3 else 1
    while True:
        s = [rnd9.uniform(1.5, 3)] + [rnd9.uniform(0.15, 0.7) for _ in range(3)]
        L = [[rnd9.uniform(-0.6, 0.6) if m < a else 1.0 if m == a else 0.0 for m in range(4)] for a in range(4)]   # V = LLᵀ: definida positiva
        V = [[sum(L[a][m] * L[d][m] for m in range(4)) for d in range(4)] for a in range(4)]
        V = [[round(V[a][d] / math.sqrt(V[a][a] * V[d][d]) * s[a] * s[d], 4) for d in range(4)] for a in range(4)]
        var = V[i][i] + c * c * V[j][j] - 2 * c * V[i][j]
        if var <= 0.02 or abs(V[i][j]) < 0.01:
            continue
        b = [round(rnd9.uniform(8, 40), 2)] + [round(rnd9.uniform(0.4, 5), 2) for _ in range(3)]
        th, se = b[i] - c * b[j], math.sqrt(var)
        t = th / se
        if 0.3 <= abs(t) <= 4.5 and abs(abs(t) - crit) >= 0.25 and (abs(t) > crit) == (k % 2 == 0):
            break
    ni, nj, cc = noms[i], noms[j], "" if c == 1 else "2·"
    return dict(id=f"VC{k + 1}", tipo="vcovr", y=y, uni=uni, noms=noms, b=b, V=V, gl=gl, crit=r4(crit), i=i, j=j, c=c,
                preguntas=[num("cov", f"Cov estimada entre los coeficientes de {ni} y {nj}", V[i][j], 4, 2), num("th", "θ̂ (la combinación que se testea)", th, 2, 2),
                           num("var", "Var(θ̂)", var, 4, 4), num("t", "Estadístico t", t, 2, 3), sel("dec", "¿Se rechaza H₀ al 5%?", si(abs(t) > crit), ["sí", "no"], 2)],
                solucion=[f"La covarianza está en la fila {ni} y la columna {nj}: <b>{V[i][j]}</b>. En la diagonal están las varianzas: {V[i][i]} y {V[j][j]}.",
                          f"H₀ equivale a θ = β({ni}) − {cc}β({nj}) = 0, con θ̂ = {b[i]} − {cc}{b[j]} = <b>{fmt(th, 2)}</b>.",
                          f"Var(θ̂) = {V[i][i]} + {'' if c == 1 else '2²·'}{V[j][j]} − {2 * c}·{par(V[i][j])} = <b>{fmt(var, 4)}</b> (Clase 8, láminas {'2 y 3' if c == 1 else '6 y 7'}).",
                          f"t = {fmt(th, 2)}/√{fmt(var, 4)} = {fmt(th, 2)}/{fmt(se, 4)} = <b>{fmt(t, 2)}</b>.",
                          f"|t| {'&gt;' if abs(t) > crit else '&lt;'} {fmt(crit, 3)}: <b>{'se rechaza' if abs(t) > crit else 'no se rechaza'}</b> H₀."])


AN_CTX = ["la producción de miel de una colmena", "el tiempo de viaje en bicicleta", "el puntaje de una prueba de equilibrio", "el consumo de agua de un hogar",
          "la altura de una planta", "las horas de sueño"]


def gen_anova(k):
    """anova(m_r, m_ur) con las celdas de la comparación borradas."""
    while True:
        n, kk = rnd9.choice([45, 60, 90, 120, 200]), rnd9.randint(3, 6)
        j = rnd9.randint(1 if k % 5 == 4 else 2, kk - 1)
        gl = n - kk - 1
        ssru = round(rnd9.uniform(80, 900), 1)
        ssrr = round(ssru * (1 + rnd9.uniform(0.01, 0.2)), 1)
        F = (ssrr - ssru) / ssru * gl / j
        crit = fcrit(0.05, j, gl)
        if abs(F - crit) >= 0.35 and F < 15:
            break
    return dict(id=f"AN{k + 1}", tipo="anova", y=AN_CTX[k % len(AN_CTX)], n=n, dfr=gl + j, dfu=gl, rssr=ssrr, rssu=ssru, crit=r4(crit), jcrit=j,
                preguntas=[num("kk", "Variables explicativas (k) del modelo 2", kk, 0, 2, exacto=True), num("j", "Df: número de restricciones", j, 0, 2, exacto=True),
                           num("ss", "Sum of Sq", ssrr - ssru, 1, 2), num("F", "F", F, 2, 4), sel("dec", "¿Se rechaza H₀ al 5%?", si(F > crit), ["sí", "no"], 2)],
                solucion=[f"Res.Df es n − k − 1: en el modelo 2, {gl} = {n} − k − 1, así que k = <b>{kk}</b>.",
                          f"Las restricciones son la diferencia entre los grados de libertad: {gl + j} − {gl} = <b>{j}</b>.",
                          f"Sum of Sq es SSR_r − SSR_ur: {ssrr} − {ssru} = <b>{fmt(ssrr - ssru, 1)}</b>. Es lo que empeora el ajuste al imponer H₀.",
                          f"F = ({fmt(ssrr - ssru, 1)}/{j})/({ssru}/{gl}) = <b>{fmt(F, 3)}</b> (Clase 9, lámina 9).",
                          f"F {'&gt;' if F > crit else '&lt;'} {fmt(crit, 3)}: <b>{'se rechaza' if F > crit else 'no se rechaza'}</b> que las variables excluidas tengan todas coeficiente cero."])


# (y, unidad, [(variable, texto, media, desviación, β)], intercepto, sigma)
DS_CTX = [
    ("batería", "horas de duración de la batería", [("brillo", "brillo de pantalla (%)", 50, 20, -0.07), ("meses", "meses de uso", 18, 10, -0.11), ("apps", "apps abiertas", 8, 4, -0.15)], 18, 1.9),
    ("memoria", "puntaje de un test de memoria", [("sueño", "horas de sueño", 7, 1.2, 3.1), ("café", "tazas de café", 2, 1.3, 0.5), ("ejercicio", "minutos de ejercicio", 35, 20, 0.09)], 40, 7.5),
    ("entrega", "minutos de entrega", [("distancia", "kilómetros", 6, 3, 3.4), ("pisos", "pisos a subir", 5, 3, 0.8), ("paquetes", "paquetes por viaje", 4, 2, 1.1)], 9, 8),
    ("leche", "litros de leche al día", [("pastoreo", "horas de pastoreo", 7, 2, 0.6), ("concentrado", "kilos de concentrado", 5, 2, 1.2), ("calor", "días de calor en el mes", 6, 4, -0.18)], 12, 3.2),
    ("presión", "presión arterial (mmHg)", [("sal", "gramos de sal al día", 9, 3, 1.1), ("caminata", "minutos de caminata", 25, 15, -0.12), ("edad", "años", 48, 12, 0.35)], 95, 9),
    ("paltas", "kilos de paltas por árbol", [("riego", "litros de riego al día", 60, 15, 0.45), ("abono", "kilos de abono", 4, 2, 1.8), ("viento", "días de viento fuerte", 7, 3, -0.6)], 20, 11),
    ("maratón", "minutos en la maratón", [("km", "kilómetros por semana", 55, 18, -0.8), ("edad", "años", 38, 9, 0.5), ("calor", "°C en la carrera", 16, 5, 1.4)], 250, 19),
    ("visitas", "visitantes diarios de un parque", [("temperatura", "°C", 18, 6, 9), ("lluvia", "mm de lluvia", 4, 4, -14), ("distancia", "km a la ciudad", 25, 10, -4)], 420, 95),
    ("miel", "kilos de miel por colmena", [("flores", "hectáreas con flores", 6, 2.5, 2.2), ("heladas", "noches de helada", 5, 3, -0.7), ("edad", "meses de la reina", 14, 6, -0.15)], 22, 5.5),
    ("puntaje", "puntaje en una prueba de equilibrio", [("yoga", "horas de yoga por semana", 2.5, 1.5, 2.6), ("edad", "años", 45, 13, -0.3), ("calzado", "altura del taco (cm)", 2, 1.2, -1.3)], 70, 8),
]


def gen_caso_salida(k):
    """Una salida completa de R (datos simulados) con celdas borradas."""
    import numpy as np
    nom, desc, xs, b0, sig = DS_CTX[k]
    g = np.random.default_rng(700 + k)
    while True:
        n = int(g.choice([44, 64, 84, 124]))
        X = np.column_stack([np.ones(n)] + [g.normal(m, s, n) for _, _, m, s, _ in xs])
        y = X @ np.array([b0] + [x[4] for x in xs]) + g.normal(0, sig, n)
        XtXi = np.linalg.inv(X.T @ X)
        bh = XtXi @ X.T @ y
        res = y - X @ bh
        gl = n - 4
        s2 = float(res @ res) / gl
        se = [round(float(v), 4) for v in np.sqrt(np.diag(XtXi) * s2)]
        b = [round(float(v), 4) for v in bh]
        t = [round(b[i] / se[i], 3) for i in range(4)]
        r2 = round(1 - float(res @ res) / float(((y - y.mean()) ** 2).sum()), 4)
        s = round(math.sqrt(s2), 3)
        crit, fcr = tcrit(0.05, gl), fcrit(0.05, 3, gl)
        F = r2 / (1 - r2) * gl / 3
        if min(abs(abs(t[3]) - crit), abs(abs(t[1]) - crit)) >= 0.25 and abs(F - fcr) > 0.5 and abs(t[2]) > 0.3:
            break
    lo, hi = b[3] - crit * se[3], b[3] + crit * se[3]
    v1, v2, v3 = (x[0] for x in xs)
    d1, d3 = [(10, 4), (1, 20), (2, 3), (2, 5), (3, 10), (10, 2), (10, 5), (5, 10), (2, 6), (2, 1)][k]
    ef = b[1] * d1 + b[3] * d3
    sig3 = abs(t[3]) > crit
    return dict(id=f"DS{k + 1}", tipo="caso_salida", y=nom, desc=desc, vs=[[x[0], x[1]] for x in xs], gl=gl, s=s, r2=r2, crit=r4(crit), fcr=r4(fcr),
                filas=[["(Intercept)", b[0], se[0], t[0]], [v1, b[1], se[1], None], [v2, b[2], None, t[2]], [v3, b[3], se[3], None]], d1=d1, d3=d3,
                preguntas=[num("n", "a) Número de observaciones", n, 0, 2, exacto=True), num("t1", f"b) t value de {v1}", b[1] / se[1], 3, 2),
                           num("se2", f"c) Std. Error de {v2}", b[2] / t[2], 4, 2), num("lo", f"d) Límite inferior del IC 95% de {v3}", lo, 4, 2),
                           num("hi", "e) Límite superior", hi, 4, 2), sel("sig", f"f) ¿{v3} es significativa al 5%?", si(sig3), ["sí", "no"], 2),
                           num("F", "g) F de significancia global", F, 2, 3), num("ef", f"h) Cambio estimado en y si {v1} sube {d1} y {v3} sube {d3}", ef, 3, 3)],
                solucion=[f"a) gl = n − k − 1 con k = 3: n = {gl} + 4 = <b>{n}</b>.",
                          f"b) t = {b[1]}/{se[1]} = <b>{fmt(b[1] / se[1], 3)}</b>. c) se = {b[2]}/{par(t[2])} = <b>{fmt(b[2] / t[2], 4)}</b>.",
                          f"d–e) {b[3]} ± {fmt(crit, 3)}·{se[3]} = <b>({fmt(lo, 4)}; {fmt(hi, 4)})</b> (Clase 7, lámina 12).",
                          f"f) El intervalo {'no contiene' if sig3 else 'contiene'} el 0: <b>{si(sig3)}</b> es significativa.",
                          f"g) F = [R²/(1 − R²)]·[(n − k − 1)/k] = [{r2}/{fmt(1 - r2, 4)}]·({gl}/3) = <b>{fmt(F, 2)}</b>, {'mayor' if F > fcr else 'menor'} que {fmt(fcr, 3)}: el modelo {'es' if F > fcr else 'no es'} globalmente significativo (Clase 9, lámina 20).",
                          f"h) Con {v2} constante: {b[1]}·{d1} + {par(b[3])}·{d3} = <b>{fmt(ef, 3)}</b>. Los cambios se suman porque el modelo es lineal en ambas variables."])


def main():
    banco = dict(
        logs=[gen_logs(k) for k in range(18)],
        cuadratica=[gen_cuadratica(k) for k in range(16)],
        interaccion=[gen_interaccion(k) for k in range(16)],
        reescala=[gen_reescala(k) for k in range(16)],
        ttest=[gen_ttest(k) for k in range(20)],
        pvalor=[gen_pvalor(k) for k in range(16)],
        combinacion=[gen_combinacion(k) for k in range(16)],
        ftest=[gen_ftest(k) for k in range(20)],
        fglobal=[gen_fglobal(k) for k in range(16)],
        errores=[gen_errores(k) for k in range(15)],
        caso_interp=[gen_caso_interp(k) for k in range(15)],
        caso_comb=[gen_caso_comb(k) for k in range(14)],
        caso_f=[gen_caso_f(k) for k in range(14)],
    )
    banco.update(lectura=[gen_lectura(k) for k in range(16)], salida=[gen_salida(k) for k in range(16)], unacola=[gen_unacola(k) for k in range(14)],
                 vcovr=[gen_vcovr(k) for k in range(12)], anova=[gen_anova(k) for k in range(12)], caso_salida=[gen_caso_salida(k) for k in range(len(DS_CTX))])
    js = ("/* ARCHIVO GENERADO por tools/practica_banco2.py (verificado con tools/practica_verificar2.R). No editar a mano. */\n"
          "window.PRACTICA_BANCO2 = " + json.dumps(banco, ensure_ascii=False) + ";\n")
    (REPO / "docs" / "javascripts" / "practica-banco2.js").write_text(js, encoding="utf-8")
    (REPO / "tools" / "practica-banco2.json").write_text(json.dumps(banco, ensure_ascii=False, indent=1), encoding="utf-8")
    print({k: len(v) for k, v in banco.items()})


if __name__ == "__main__":
    main()
