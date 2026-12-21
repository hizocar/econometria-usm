---
hide:
  - toc
---

# Taller 1 · Test F y propiedades asintóticas

<div class="ev-papel" markdown>

<div class="ev-hoja" markdown>

<div class="ev-enc"><span>ICS-294 Econometría · Taller</span><span class="ev-enc-der">Taller 1 · Clases 9 y 10</span></div>

<div class="ev-titulo">
<p class="ev-t1">Universidad Técnica Federico Santa María</p>
<p>Departamento de Industrias · Ingeniería Comercial</p>
<p class="ev-t2">Taller 1 — Interpretación de salidas de R</p>
<p>Test F y propiedades asintóticas de MCO (Clases 9 y 10)</p>
</div>

<div class="ev-nombre ev-solo-enunciado">Integrantes: <span></span></div>

<div class="ev-caja" markdown>
**Instrucciones.** Trabajo en grupos. Duración: 60 minutos. Puntaje total: **100 puntos**. No se necesita ejecutar R: todas las respuestas se obtienen de las salidas impresas en este documento. En cada test escriba las hipótesis, el modelo restringido, el estadístico, los grados de libertad, el valor crítico y la conclusión en palabras.
</div>

**Contexto.** Una universidad quiere saber qué antecedentes de ingreso predicen el rendimiento en primer año. Con datos de $n = 226$ estudiantes registra:

| Variable | Descripción |
|:--|:--|
| `prom1` | Promedio de notas del primer año (escala 1 a 7) |
| `paes_mat` | Puntaje PAES de Matemática, en cientos de puntos |
| `paes_len` | Puntaje PAES de Competencia Lectora, en cientos de puntos |
| `nem` | Promedio de notas de enseñanza media (escala 1 a 7) |
| `ranking` | Puntaje ranking de notas, en cientos de puntos |
| `trabajo` | Horas semanales de trabajo remunerado |

Los datos son simulados para este taller.

**Salida 1.** Modelo no restringido.

```text
> ur <- lm(prom1 ~ paes_mat + paes_len + nem + ranking + trabajo, data = est)
> summary(ur)
Call:
lm(formula = prom1 ~ paes_mat + paes_len + nem + ranking + trabajo, 
    data = est)

Residuals:
     Min       1Q   Median       3Q      Max 
-1.28976 -0.26802  0.01143  0.29160  1.01173 

Coefficients:
             Estimate Std. Error t value Pr(>|t|)    
(Intercept)  0.409793   0.934909   0.438   0.6616    
paes_mat     0.256343   0.028763   8.912  < 2e-16 ***
paes_len     0.077750   0.034354   2.263   0.0246 *  
nem          0.277353   0.327616   0.847   0.3981    
ranking      0.101630   0.140642   0.723   0.4707    
trabajo     -0.025508   0.005544  -4.601  7.1e-06 ***
---
Signif. codes:  0 ‘***’ 0.001 ‘**’ 0.01 ‘*’ 0.05 ‘.’ 0.1 ‘ ’ 1

Residual standard error: 0.428 on 220 degrees of freedom
Multiple R-squared:  0.585,	Adjusted R-squared:  0.5756 
F-statistic: 62.03 on 5 and 220 DF,  p-value: < 2.2e-16
> cor(est$nem, est$ranking)
[1] 0.988818
```

<div class="ev-pie">1</div>
</div>

<div class="ev-hoja" markdown>

<div class="ev-enc"><span>ICS-294 Econometría · Taller</span><span class="ev-enc-der">Taller 1 · Clases 9 y 10</span></div>

**Salida 2.** Modelo sin las variables de enseñanza media, sumas de cuadrados residuales y comparación de modelos.

```text
> r1 <- lm(prom1 ~ paes_mat + paes_len + trabajo, data = est)
> summary(r1)
Call:
lm(formula = prom1 ~ paes_mat + paes_len + trabajo, data = est)

Residuals:
     Min       1Q   Median       3Q      Max 
-1.49964 -0.31051  0.01332  0.29346  1.52154 

Coefficients:
             Estimate Std. Error t value Pr(>|t|)    
(Intercept)  2.403813   0.262821   9.146  < 2e-16 ***
paes_mat     0.335717   0.033395  10.053  < 2e-16 ***
paes_len     0.059505   0.041321   1.440  0.15125    
trabajo     -0.021503   0.006621  -3.248  0.00134 ** 
---
Signif. codes:  0 ‘***’ 0.001 ‘**’ 0.01 ‘*’ 0.05 ‘.’ 0.1 ‘ ’ 1

Residual standard error: 0.5165 on 222 degrees of freedom
Multiple R-squared:  0.3901,	Adjusted R-squared:  0.3819 
F-statistic: 47.34 on 3 and 222 DF,  p-value: < 2.2e-16
> sum(resid(ur)^2)
[1] 40.29552
> sum(resid(r1)^2)
[1] 59.22086
> anova(r1, ur)
Analysis of Variance Table

Model 1: prom1 ~ paes_mat + paes_len + trabajo
Model 2: prom1 ~ paes_mat + paes_len + nem + ranking + trabajo
  Res.Df    RSS Df Sum of Sq      F    Pr(>F)    
1    222 59.221                                  
2    220 40.296  2    18.925 51.663 < 2.2e-16 ***
---
Signif. codes:  0 ‘***’ 0.001 ‘**’ 0.01 ‘*’ 0.05 ‘.’ 0.1 ‘ ’ 1
```

**Salida 3.** $R^2$ de un modelo sin los puntajes PAES y valores críticos de la distribución $F$.

```text
> r2 <- lm(prom1 ~ nem + ranking + trabajo, data = est)
> summary(r2)$r.squared
[1] 0.3675841
> qf(c(0.90, 0.95, 0.99), df1 = 2, df2 = 220)
[1] 2.326854 3.036898 4.702928
> qf(c(0.90, 0.95, 0.99), df1 = 5, df2 = 220)
[1] 1.873632 2.255094 3.101415
```

## Pregunta 1 · El test F <span class="ev-pts">(45 puntos)</span>

### a) (8 pts)

Según la Salida 1, ¿son `nem` y `ranking` individualmente significativas al 10%? Un directivo concluye: "el desempeño en la enseñanza media no ayuda a predecir el rendimiento universitario". ¿Puede sostenerse esa conclusión solo con los tests $t$?

### b) (12 pts)

Contraste $H_0: \beta_{nem} = 0,\ \beta_{ranking} = 0$ al 1%. Identifique el modelo restringido y calcule el estadístico $F$ con las sumas de cuadrados residuales de la Salida 2.

### c) (6 pts)

Verifique el resultado anterior de dos maneras: con la fórmula del $F$ en términos de $R^2$ y con la tabla que entrega `anova(r1, ur)`. Indique qué es cada columna de esa tabla.

<div class="ev-pie">2</div>
</div>

<div class="ev-hoja" markdown>

<div class="ev-enc"><span>ICS-294 Econometría · Taller</span><span class="ev-enc-der">Taller 1 · Clases 9 y 10</span></div>

### d) (7 pts)

Explique la aparente contradicción entre (a) y (b). Use la correlación de la Salida 1 y compare los errores estándar de `nem` y `ranking` con los de las demás variables.

### e) (7 pts)

Contraste al 1% que los puntajes PAES no aportan una vez que se controla por las variables de enseñanza media y el trabajo: $H_0: \beta_{mat} = 0,\ \beta_{len} = 0$. Use la Salida 3.

### f) (5 pts)

La última línea de la Salida 1 informa `F-statistic: 62.03 on 5 and 220 DF`. ¿Qué hipótesis contrasta? Verifique el valor con el $R^2$ y concluya.

## Pregunta 2 · Consistencia <span class="ev-pts">(30 puntos)</span>

Se simulan 2000 muestras para cada tamaño $n$. En todas, la pendiente verdadera de $x$ es **2**. En el modelo A, $x$ es exógena; en el modelo B, la variable $z$ afecta a $y$ y está correlacionada con $x$, pero se deja fuera de la regresión.

**Salida 4.** Código de la simulación y media y desviación estándar de las 2000 pendientes estimadas para cada $n$.

```text
> set.seed(294)
> pend <- function(x, y) cov(x, y) / var(x)      # pendiente MCO de y sobre x
> tabla <- NULL
> for (n in c(25, 100, 400, 1600, 6400)) {
+   b <- replicate(2000, {
+     z <- rnorm(n); x <- 0.6 * z + rnorm(n); u <- rnorm(n)
+     yA <- 1 + 2 * x + u               # modelo A: x exogena
+     yB <- 1 + 2 * x + 1.5 * z + u     # modelo B: z queda en el error
+     c(pend(x, yA), pend(x, yB))
+   })
+   tabla <- rbind(tabla, data.frame(n = n, media_A = mean(b[1, ]), de_A = sd(b[1, ]),
+                                    media_B = mean(b[2, ]), de_B = sd(b[2, ])))
+ }
> print(round(tabla, 4), row.names = FALSE)
    n media_A   de_A media_B   de_B
   25  1.9978 0.1760  2.6734 0.2895
  100  2.0002 0.0868  2.6614 0.1408
  400  2.0011 0.0438  2.6604 0.0692
 1600  1.9991 0.0211  2.6603 0.0340
 6400  1.9998 0.0111  2.6619 0.0173
```

<div class="ev-pie">3</div>
</div>

<div class="ev-hoja" markdown>

<div class="ev-enc"><span>ICS-294 Econometría · Taller</span><span class="ev-enc-der">Taller 1 · Clases 9 y 10</span></div>

### a) (8 pts)

Con las columnas del modelo A, explique qué evidencia hay de que el estimador es insesgado y qué evidencia hay de que es consistente. ¿Son la misma propiedad?

### b) (8 pts)

¿Qué pasa con `de_A` cada vez que $n$ se multiplica por 4? Calcule `de_A` $\times \sqrt{n}$ para cada fila. ¿Qué tamaño de muestra se necesitaría para que la desviación estándar fuera 0.005?

### c) (8 pts)

En el modelo B, ¿a qué valor converge el estimador? Obténgalo teóricamente con la fórmula del sesgo por variable omitida, sabiendo que $Cov(x, z) = 0.6$ y $Var(x) = 1.36$. ¿Se soluciona el problema con más datos?

### d) (6 pts)

¿Qué supuesto de la consistencia de MCO falla en el modelo B? Relacione su respuesta con el código de la Salida 4.

## Pregunta 3 · Normalidad asintótica <span class="ev-pts">(25 puntos)</span>

Ahora el error **no es normal**: sigue una distribución muy asimétrica (chi-cuadrado con 1 gl, centrada en cero). Para cada $n$ se simulan 4000 muestras con $H_0: \beta_1 = 2$ **verdadera** y se calcula $t = (\hat\beta_1 - 2)/se(\hat\beta_1)$.

**Salida 5.** Código de la simulación y proporción de muestras en que se rechaza $H_0$ al 5% con los valores críticos de la $t_{n-2}$: en un test de cola izquierda, en uno de cola derecha y en uno de dos colas.

```text
> set.seed(295)
> tabla2 <- NULL
> for (n in c(10, 30, 100, 500, 2000)) {
+   tt <- replicate(4000, {
+     x <- rchisq(n, 1); u <- rchisq(n, 1) - 1     # error asimetrico, con media 0
+     y <- 1 + 2 * x + u
+     s <- coef(summary(lm(y ~ x)))
+     (s[2, 1] - 2) / s[2, 2]                      # estadistico t con H0 verdadera
+   })
+   c1 <- qt(0.95, n - 2); c2 <- qt(0.975, n - 2)   # criticos de la t con n-2 gl
+   tabla2 <- rbind(tabla2, data.frame(n = n, cola_izq = mean(tt < -c1),
+                   cola_der = mean(tt > c1), rechazo_2colas = mean(abs(tt) > c2)))
+ }
> print(round(tabla2, 3), row.names = FALSE)
    n cola_izq cola_der rechazo_2colas
   10    0.013    0.090          0.066
   30    0.017    0.076          0.053
  100    0.026    0.065          0.049
  500    0.040    0.060          0.052
 2000    0.043    0.055          0.048
```

<div class="ev-pie">4</div>
</div>

<div class="ev-hoja" markdown>

<div class="ev-enc"><span>ICS-294 Econometría · Taller</span><span class="ev-enc-der">Taller 1 · Clases 9 y 10</span></div>

### a) (8 pts)

Si el error fuera normal, el estadístico seguiría exactamente una $t_{n-2}$. ¿Qué valores deberían aparecer entonces en cada columna? Compare con la fila $n = 10$: ¿qué ocurre con la probabilidad de error tipo I de un test de cola derecha "al 5%"? ¿Y con uno de cola izquierda?

### b) (9 pts)

Describa qué ocurre con las tres columnas a medida que $n$ crece y explique qué resultado teórico lo justifica. ¿Fue necesario suponer que el error es normal?

### c) (8 pts)

Comente: "En la Pregunta 1 nadie verificó que los errores fueran normales; por lo tanto, los tests $t$ y $F$ de esas salidas no tienen validez."

<div class="ev-pie">5</div>
</div>

</div>
