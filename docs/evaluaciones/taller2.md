---
hide:
  - toc
---

# Taller 2 · Variables binarias, test de Chow y MPL

<div class="ev-papel" markdown>

<div class="ev-hoja" markdown>

<div class="ev-enc"><span>ICS-294 Econometría · Taller</span><span class="ev-enc-der">Taller 2 · Clase 11</span></div>

<div class="ev-titulo">
<p class="ev-t1">Universidad Técnica Federico Santa María</p>
<p>Departamento de Industrias · Ingeniería Comercial</p>
<p class="ev-t2">Taller 2 — Interpretación de salidas de R</p>
<p>Variables binarias, test de Chow y modelo de probabilidad lineal (Clase 11)</p>
</div>

<div class="ev-nombre ev-solo-enunciado">Integrantes: <span></span></div>

<div class="ev-caja" markdown>
**Instrucciones.** Trabajo en grupos. Duración: 60 minutos. Puntaje total: **100 puntos**. No se necesita ejecutar R: todas las respuestas se obtienen de las salidas impresas en este documento. Justifique cada respuesta con los números de las salidas; en cada test escriba las hipótesis, el estadístico, el valor crítico o valor-p y la conclusión en palabras.
</div>

**Contexto.** Un portal inmobiliario reúne $n = 240$ avisos de propiedades usadas en Valparaíso, Viña del Mar y Quilpué. Para cada aviso registra:

| Variable | Descripción |
|:--|:--|
| `precio` | Precio de venta, en UF |
| `m2` | Superficie construida, en metros cuadrados |
| `dorm` | Número de dormitorios |
| `casa` | 1 si es casa, 0 si es departamento |
| `estac` | 1 si tiene estacionamiento, 0 si no |
| `comuna` | Valparaíso (categoría base), Viña o Quilpué |
| `sobre` | Porcentaje en que el precio pedido supera la tasación (puede ser negativo) |
| `vendida` | 1 si la propiedad se vendió dentro de 90 días, 0 si no |

Los datos son simulados para este taller.

**Salida 1.** Modelo para el logaritmo del precio, con la comuna como factor.

```text
> m1 <- lm(log(precio) ~ m2 + casa + estac + comuna, data = prop)
> summary(m1)
Call:
lm(formula = log(precio) ~ m2 + casa + estac + comuna, data = prop)

Residuals:
     Min       1Q   Median       3Q      Max 
-0.41790 -0.11117  0.01907  0.10310  0.59698 

Coefficients:
               Estimate Std. Error t value Pr(>|t|)    
(Intercept)    7.845913   0.037748 207.847  < 2e-16 ***
m2             0.007785   0.000452  17.224  < 2e-16 ***
casa          -0.169494   0.029197  -5.805 2.08e-08 ***
estac          0.086432   0.023810   3.630 0.000348 ***
comunaVina     0.228901   0.024761   9.244  < 2e-16 ***
comunaQuilpue -0.101209   0.027412  -3.692 0.000277 ***
---
Signif. codes:  0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1

Residual standard error: 0.1657 on 234 degrees of freedom
Multiple R-squared:  0.6816,	Adjusted R-squared:  0.6748 
F-statistic: 100.2 on 5 and 234 DF,  p-value: < 2.2e-16
```

<div class="ev-pie">1</div>
</div>

<div class="ev-hoja" markdown>

<div class="ev-enc"><span>ICS-294 Econometría · Taller</span><span class="ev-enc-der">Taller 2 · Clase 11</span></div>

**Salida 2.** El mismo modelo, con Viña como categoría base.

```text
> prop$comuna2 <- relevel(prop$comuna, ref = "Vina")
> m1b <- lm(log(precio) ~ m2 + casa + estac + comuna2, data = prop)
> round(coef(summary(m1b)), 6)
                   Estimate Std. Error    t value Pr(>|t|)
(Intercept)        8.074814   0.037234 216.865358 0.000000
m2                 0.007785   0.000452  17.223540 0.000000
casa              -0.169494   0.029197  -5.805236 0.000000
estac              0.086432   0.023810   3.630089 0.000348
comuna2Valparaiso -0.228901   0.024761  -9.244235 0.000000
comuna2Quilpue    -0.330110   0.028354 -11.642535 0.000000
```

**Salida 3.** Un analista crea una dummy para cada comuna (`valpo`, `vina`, `quilpue`) y las incluye todas junto con el intercepto.

```text
> m1c <- lm(log(precio) ~ m2 + casa + estac + valpo + vina + quilpue, data = prop)
> coef(m1c)
 (Intercept)           m2         casa        estac        valpo 
 7.744703513  0.007785075 -0.169493761  0.086432333  0.101209428 
        vina      quilpue 
 0.330110317           NA 
```

## Pregunta 1 · Variables binarias y varias categorías <span class="ev-pts">(36 puntos)</span>

### a) (8 pts)

Interprete los coeficientes de `casa` y de `estac` en la Salida 1. Dé la interpretación aproximada y la exacta en porcentaje, e indique si son significativos al 1%.

### b) (8 pts)

¿Por qué en la Salida 1 no aparece un coeficiente para Valparaíso? Interprete los coeficientes de `comunaVina` y `comunaQuilpue` (use la fórmula exacta).

### c) (10 pts)

¿Cuál es la diferencia porcentual de precio entre Quilpué y Viña? ¿Se puede saber si es significativa usando **solo** la Salida 1? Responda con la Salida 2.

### d) (10 pts)

Explique el `NA` de la Salida 3. ¿Qué categoría quedó como base y qué significan ahora los coeficientes de `valpo` y `vina`? Compárelos con la Salida 1.

<div class="ev-pie">2</div>
</div>

<div class="ev-hoja" markdown>

<div class="ev-enc"><span>ICS-294 Econometría · Taller</span><span class="ev-enc-der">Taller 2 · Clase 11</span></div>

**Salida 4.** Modelo con interacción entre la superficie y el tipo de propiedad.

```text
> m2i <- lm(log(precio) ~ m2 + casa + casa:m2, data = prop)
> round(coef(summary(m2i)), 6)
             Estimate Std. Error   t value Pr(>|t|)
(Intercept)  7.710949   0.078995 97.613241 0.000000
m2           0.011311   0.001130 10.011576 0.000000
casa         0.234448   0.108202  2.166758 0.031254
m2:casa     -0.005002   0.001310 -3.816920 0.000173
```

**Salida 5.** Un mismo modelo estimado con todas las propiedades, solo con casas y solo con departamentos; cantidad de casas (1) y departamentos (0); valores críticos de la distribución $F$.

```text
> f_pool <- lm(log(precio) ~ m2 + dorm + estac, data = prop)
> f_casa <- lm(log(precio) ~ m2 + dorm + estac, data = subset(prop, casa == 1))
> f_dep  <- lm(log(precio) ~ m2 + dorm + estac, data = subset(prop, casa == 0))
> c(SSR_pool = sum(resid(f_pool)^2), SSR_casa = sum(resid(f_casa)^2), SSR_dep = sum(resid(f_dep)^2))
 SSR_pool  SSR_casa   SSR_dep 
11.494599  4.150227  5.441323 
> table(prop$casa)

  0   1 
117 123 
> qf(c(0.95, 0.99), df1 = 4, df2 = 232)
[1] 2.410555 3.401008
```

## Pregunta 2 · Interacciones y test de Chow <span class="ev-pts">(34 puntos)</span>

### a) (10 pts)

Con la Salida 4, escriba la recta de $\log(precio)$ para departamentos y para casas. ¿Cuánto aumenta el precio por cada m² adicional en cada tipo? Calcule la diferencia de precio entre una casa y un departamento de 100 m². ¿Cómo se interpreta el coeficiente de `casa` por sí solo?

### b) (6 pts)

¿Es distinto el efecto de la superficie sobre el precio en casas y en departamentos? Plantee el test al 1%.

### c) (12 pts)

Con la Salida 5, haga el test de Chow al 1% para la hipótesis de que el modelo `log(precio) ~ m2 + dorm + estac` es el mismo para casas y departamentos. Indique la hipótesis nula, el número de restricciones y los grados de libertad.

### d) (6 pts)

El test de Chow también puede hacerse con un único modelo que use la dummy `casa`. Escriba ese modelo y la hipótesis nula equivalente. ¿Qué ventaja tiene el modelo de la Salida 4 frente al test de Chow?

<div class="ev-pie">3</div>
</div>

<div class="ev-hoja" markdown>

<div class="ev-enc"><span>ICS-294 Econometría · Taller</span><span class="ev-enc-der">Taller 2 · Clase 11</span></div>

**Salida 6.** Modelo de probabilidad lineal para la venta dentro de 90 días.

```text
> mpl <- lm(vendida ~ sobre + estac + m2, data = prop)
> round(coef(summary(mpl)), 6)
             Estimate Std. Error   t value Pr(>|t|)
(Intercept)  0.831441   0.088155  9.431549 0.000000
sobre       -0.027152   0.003063 -8.864162 0.000000
estac        0.212990   0.058483  3.641890 0.000333
m2          -0.002049   0.000927 -2.211152 0.027985
```

**Salida 7.** Resumen de las probabilidades predichas por el modelo.

```text
> summary(fitted(mpl))
   Min. 1st Qu.  Median    Mean 3rd Qu.    Max. 
-0.3832  0.3826  0.5702  0.5708  0.7290  1.2841 
> sum(fitted(mpl) < 0); sum(fitted(mpl) > 1)
[1] 2
[1] 14
```

## Pregunta 3 · Modelo de probabilidad lineal <span class="ev-pts">(30 puntos)</span>

### a) (8 pts)

Interprete los coeficientes de `sobre` y `estac` en la Salida 6. ¿Qué pasa con la probabilidad de vender si el precio pedido sube de 0% a 10% sobre la tasación?

### b) (8 pts)

Calcule la probabilidad predicha de vender en 90 días para: (A) un departamento de 70 m² con estacionamiento, ofrecido al precio de tasación (`sobre` = 0); (B) una propiedad de 120 m² sin estacionamiento, ofrecida 30% sobre la tasación. Comente el resultado de (B).

### c) (8 pts)

Con la Salida 7, describa los **dos problemas** del modelo de probabilidad lineal vistos en clases. Para el segundo, calcule $Var(u \mid x)$ cuando la probabilidad es 0.5 y cuando es 0.9. ¿Qué consecuencia tiene sobre los tests $t$ de la Salida 6 y cómo se corrige?

### d) (6 pts)

Comente: "Como el modelo de probabilidad lineal predice probabilidades fuera de $[0, 1]$, sus coeficientes no sirven para nada."

<div class="ev-pie">4</div>
</div>

</div>
