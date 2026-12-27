---
hide:
  - toc
---

# Taller 1 · Test F y propiedades asintóticas

<div class="ev-papel" markdown>

<div class="ev-hoja" markdown>

<div class="ev-enc"><span>ICS-294 Econometría · Taller</span><span class="ev-enc-der"><span class="ev-solo-pauta">Pauta · </span>Taller 1 · Clases 9 y 10</span></div>

<div class="ev-titulo">
<p class="ev-t1">Universidad Técnica Federico Santa María</p>
<p>Departamento de Industrias · Ingeniería Comercial</p>
<p class="ev-t2">Taller 1 — Interpretación de salidas de R</p>
<p class="ev-tpauta ev-solo-pauta">PAUTA DE CORRECCIÓN</p>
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

<div class="ev-enc"><span>ICS-294 Econometría · Taller</span><span class="ev-enc-der"><span class="ev-solo-pauta">Pauta · </span>Taller 1 · Clases 9 y 10</span></div>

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

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Respuesta esperada</p>

Ninguna es significativa por separado: `nem` tiene $t = 0.85$ (valor-p 0.3981) y `ranking` tiene $t = 0.72$ (valor-p 0.4707), ambos valores-p mayores que 0.10.

La conclusión del directivo **no** se sostiene. Cada test $t$ pregunta si una variable aporta *dado que la otra ya está en el modelo*. La afirmación del directivo es conjunta ($\beta_{nem} = 0$ **y** $\beta_{ranking} = 0$) y exige un test $F$.

<div class="ev-criterios" markdown>
Criterios de corrección:

- 3 pts: lectura correcta de los dos tests $t$.
- 5 pts: distingue la hipótesis individual de la conjunta y señala que se requiere un test $F$.
</div>
</div>

### b) (12 pts)

Contraste $H_0: \beta_{nem} = 0,\ \beta_{ranking} = 0$ al 1%. Identifique el modelo restringido y calcule el estadístico $F$ con las sumas de cuadrados residuales de la Salida 2.

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Respuesta esperada</p>

$H_1$: al menos uno de los dos coeficientes es distinto de cero. El modelo restringido es el de la Salida 2 (sin `nem` ni `ranking`). Hay $q = 2$ restricciones y $n - k - 1 = 226 - 5 - 1 = 220$ gl en el modelo no restringido.

$$
F = \frac{(SSR_r - SSR_{ur})/q}{SSR_{ur}/(n-k-1)} = \frac{(59.221 - 40.296)/2}{40.296/220} = \frac{9.4625}{0.18316} = 51.66 .
$$

El valor crítico al 1% es $F_{2,220} = 4.70$ (Salida 3). Como $51.66 > 4.70$, se **rechaza** $H_0$: las variables de enseñanza media son conjuntamente significativas.

<div class="ev-criterios" markdown>
Criterios de corrección:

- 2 pts: hipótesis alternativa y modelo restringido.
- 2 pts: $q$ y grados de libertad.
- 5 pts: estadístico $F$ (si invierte $SSR_r$ y $SSR_{ur}$: 2 pts).
- 3 pts: valor crítico y decisión.
</div>
</div>

### c) (6 pts)

Verifique el resultado anterior de dos maneras: con la fórmula del $F$ en términos de $R^2$ y con la tabla que entrega `anova(r1, ur)`. Indique qué es cada columna de esa tabla.

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Respuesta esperada</p>

$$
F = \frac{(R^2_{ur} - R^2_r)/q}{(1 - R^2_{ur})/(n-k-1)} = \frac{(0.5850 - 0.3901)/2}{(1 - 0.5850)/220} = 51.66 .
$$

Coincide con (b), salvo redondeo. En la tabla de `anova`: `Res.Df` son los grados de libertad de cada modelo (222 y 220); `RSS` es la suma de cuadrados residual ($SSR_r$ y $SSR_{ur}$); `Df` es el número de restricciones $q = 2$; `Sum of Sq` es $SSR_r - SSR_{ur}$; `F` es el estadístico (51.66) y `Pr(>F)` su valor-p, prácticamente cero.

<div class="ev-criterios" markdown>
Criterios de corrección:

- 3 pts: fórmula con $R^2$ y coincidencia.
- 3 pts: lectura de las columnas de `anova`.
</div>
</div>

<div class="ev-pie">2</div>
</div>

<div class="ev-hoja" markdown>

<div class="ev-enc"><span>ICS-294 Econometría · Taller</span><span class="ev-enc-der"><span class="ev-solo-pauta">Pauta · </span>Taller 1 · Clases 9 y 10</span></div>

### d) (7 pts)

Explique la aparente contradicción entre (a) y (b). Use la correlación de la Salida 1 y compare los errores estándar de `nem` y `ranking` con los de las demás variables.

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Respuesta esperada</p>

`nem` y `ranking` están muy correlacionadas ($r = 0.989$): el ranking se construye a partir de las notas. Hay **multicolinealidad**: como casi no varían por separado, los datos no permiten distinguir cuánto aporta cada una, y sus errores estándar son grandes (0.3276 y 0.1406, frente a 0.0288 de `paes_mat`). Por eso cada $t$ es pequeño.

En cambio, el test $F$ pregunta por el aporte del **par**: al quitar ambas, la $SSR$ sube de 40.296 a 59.221 y el $R^2$ cae de 0.5850 a 0.3901. El conjunto importa mucho, aunque no se pueda atribuir el efecto a una u otra.

<div class="ev-criterios" markdown>
Criterios de corrección:

- 3 pts: identifica la multicolinealidad con la correlación.
- 2 pts: la relaciona con los errores estándar grandes.
- 2 pts: explica por qué el $F$ no se ve afectado.
</div>
</div>

### e) (7 pts)

Contraste al 1% que los puntajes PAES no aportan una vez que se controla por las variables de enseñanza media y el trabajo: $H_0: \beta_{mat} = 0,\ \beta_{len} = 0$. Use la Salida 3.

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Respuesta esperada</p>

El modelo restringido es `r2`, con $R^2_r = 0.3676$; $q = 2$.

$$
F = \frac{(0.5850 - 0.3676)/2}{(1 - 0.5850)/220} \approx 57.6 > 4.70 .
$$

Se rechaza $H_0$ al 1%: los puntajes PAES son conjuntamente significativos. En este caso no hay sorpresa, porque `paes_mat` ya era muy significativa por sí sola.

<div class="ev-criterios" markdown>
Criterios de corrección:

- 2 pts: modelo restringido y $q$.
- 3 pts: estadístico con la fórmula de $R^2$.
- 2 pts: decisión.
</div>
</div>

### f) (5 pts)

La última línea de la Salida 1 informa `F-statistic: 62.03 on 5 and 220 DF`. ¿Qué hipótesis contrasta? Verifique el valor con el $R^2$ y concluya.

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Respuesta esperada</p>

Es el test de **significancia global**: $H_0: \beta_1 = \beta_2 = \dots = \beta_5 = 0$ (ninguna variable explica `prom1`). El modelo restringido solo tiene intercepto, con $R^2_r = 0$:

$$
F = \frac{R^2/k}{(1-R^2)/(n-k-1)} = \frac{0.5850/5}{(1-0.5850)/220} \approx 62.0 .
$$

Coincide con el 62.03 de la salida, salvo redondeo. Como supera con holgura el crítico $F_{5,220}$ al 1% (3.10), se rechaza $H_0$: el modelo es globalmente significativo.

<div class="ev-criterios" markdown>
Criterios de corrección:

- 2 pts: hipótesis de significancia global.
- 2 pts: verificación con $R^2$.
- 1 pt: decisión.
</div>
</div>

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

<div class="ev-enc"><span>ICS-294 Econometría · Taller</span><span class="ev-enc-der"><span class="ev-solo-pauta">Pauta · </span>Taller 1 · Clases 9 y 10</span></div>

### a) (8 pts)

Con las columnas del modelo A, explique qué evidencia hay de que el estimador es insesgado y qué evidencia hay de que es consistente. ¿Son la misma propiedad?

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Respuesta esperada</p>

- **Insesgamiento:** `media_A` es prácticamente 2 para **todos** los tamaños, incluso con $n = 25$ (1.9978). Es una propiedad que vale para cada $n$ fijo: $E(\hat\beta_1) = \beta_1$.
- **Consistencia:** `de_A` cae de 0.1760 a 0.0111 al aumentar $n$. La distribución de $\hat\beta_1$ se concentra cada vez más en torno a 2: $\text{plim}\,\hat\beta_1 = \beta_1$.

No son la misma propiedad: el insesgamiento habla del centro de la distribución para un $n$ dado; la consistencia, de lo que pasa con toda la distribución cuando $n \to \infty$.

<div class="ev-criterios" markdown>
Criterios de corrección:

- 3 pts: insesgamiento con la columna de medias.
- 3 pts: consistencia con la columna de desviaciones estándar.
- 2 pts: distingue ambas propiedades.
</div>
</div>

### b) (8 pts)

¿Qué pasa con `de_A` cada vez que $n$ se multiplica por 4? Calcule `de_A` $\times \sqrt{n}$ para cada fila. ¿Qué tamaño de muestra se necesitaría para que la desviación estándar fuera 0.005?

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Respuesta esperada</p>

Cada vez que $n$ se multiplica por 4, la desviación estándar cae aproximadamente a la **mitad** (por ejemplo, de 0.0868 a 0.0438: razón 1.98). Es la tasa $\sqrt{n}$: $sd(\hat\beta_1) \approx c/\sqrt{n}$.

| $n$ | 25 | 100 | 400 | 1600 | 6400 |
|:--|:--:|:--:|:--:|:--:|:--:|
| `de_A` $\times \sqrt{n}$ | 0.88 | 0.87 | 0.88 | 0.84 | 0.89 |

El producto es casi constante (cerca de 0.87), como predice la normalidad asintótica: $\sqrt{n}(\hat\beta_1 - \beta_1)$ tiene una distribución que no se degenera.

Para una desviación estándar de 0.005: $0.87/\sqrt{n} = 0.005 \Rightarrow n = (0.87/0.005)^2 \approx 30276$. Ganar precisión es caro: reducir el error a la mitad exige cuatro veces más datos.

<div class="ev-criterios" markdown>
Criterios de corrección:

- 3 pts: reconoce que la desviación estándar se reduce a la mitad (tasa $\sqrt{n}$).
- 3 pts: tabla con el producto aproximadamente constante.
- 2 pts: tamaño de muestra requerido (se acepta cualquier valor cercano a 30.000).
</div>
</div>

### c) (8 pts)

En el modelo B, ¿a qué valor converge el estimador? Obténgalo teóricamente con la fórmula del sesgo por variable omitida, sabiendo que $Cov(x, z) = 0.6$ y $Var(x) = 1.36$. ¿Se soluciona el problema con más datos?

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Respuesta esperada</p>

`media_B` se estabiliza cerca de 2.66 y `de_B` tiende a cero: el estimador converge, pero a un valor **equivocado**.

$$
\text{plim}\,\tilde\beta_1 = \beta_1 + \beta_z \frac{Cov(x,z)}{Var(x)} = 2 + 1.5 \cdot \frac{0.6}{1.36} = 2 + 0.662 = 2.662 .
$$

Coincide con la simulación. El estimador es **inconsistente**: el sesgo asintótico de 0.662 no depende de $n$. Con más datos solo se obtiene una estimación cada vez más precisa del valor incorrecto (con $n = 6400$, `de_B` es apenas 0.0173).

<div class="ev-criterios" markdown>
Criterios de corrección:

- 2 pts: lectura de la salida (converge a 2.66).
- 4 pts: cálculo teórico del límite en probabilidad.
- 2 pts: más datos no corrigen la inconsistencia.
</div>
</div>

### d) (6 pts)

¿Qué supuesto de la consistencia de MCO falla en el modelo B? Relacione su respuesta con el código de la Salida 4.

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Respuesta esperada</p>

Falla la exogeneidad: se requiere $E(u) = 0$ y $Cov(x, u) = 0$ (supuesto 4'). En el modelo B, el error de la regresión de $y$ sobre $x$ es $1.5z + u$, y en el código `x <- 0.6 * z + rnorm(n)`: $x$ contiene a $z$, así que $Cov(x, \text{error}) = 1.5 \times 0.6 = 0.9 \neq 0$. En el modelo A el error es solo $u$, generado de forma independiente de $x$.

<div class="ev-criterios" markdown>
Criterios de corrección:

- 3 pts: identifica el supuesto de exogeneidad.
- 3 pts: lo justifica con el código (la variable $z$ está en $x$ y en el error).
</div>
</div>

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

<div class="ev-enc"><span>ICS-294 Econometría · Taller</span><span class="ev-enc-der"><span class="ev-solo-pauta">Pauta · </span>Taller 1 · Clases 9 y 10</span></div>

### a) (8 pts)

Si el error fuera normal, el estadístico seguiría exactamente una $t_{n-2}$. ¿Qué valores deberían aparecer entonces en cada columna? Compare con la fila $n = 10$: ¿qué ocurre con la probabilidad de error tipo I de un test de cola derecha "al 5%"? ¿Y con uno de cola izquierda?

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Respuesta esperada</p>

Con errores normales, las tres columnas valdrían 0.05 para cualquier $n$: la distribución $t$ sería exacta.

Con $n = 10$ se observa 0.013, 0.090 y 0.066. Las colas son muy **asimétricas**, reflejo de la asimetría del error:

- Un test de cola derecha "al 5%" rechaza una $H_0$ verdadera en el 9.0% de las muestras: su error tipo I real es casi el doble del nominal.
- Un test de cola izquierda rechaza solo en el 1.3%: es demasiado conservador (y pierde poder).
- En el test de dos colas ambos errores se compensan en parte, y la tasa (0.066) queda más cerca de 0.05.

Con muestras pequeñas y errores no normales, los valores críticos de la $t$ no entregan el nivel de significancia que prometen.

<div class="ev-criterios" markdown>
Criterios de corrección:

- 2 pts: valores teóricos (0.05 en cada columna).
- 4 pts: identifica que el error tipo I real del test de cola derecha supera al nominal, y que el de cola izquierda es menor.
- 2 pts: atribuye la asimetría de las colas a la asimetría del error.
</div>
</div>

### b) (9 pts)

Describa qué ocurre con las tres columnas a medida que $n$ crece y explique qué resultado teórico lo justifica. ¿Fue necesario suponer que el error es normal?

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Respuesta esperada</p>

Las tres proporciones se acercan a 0.05: con $n = 2000$ son 0.043, 0.055 y 0.048. La tasa de dos colas se normaliza rápido (con $n = 30$ ya es 0.053), mientras que cada cola por separado tarda más: con $n = 500$ todavía son 0.040 y 0.060.

Lo justifica la **normalidad asintótica** de MCO: por el Teorema Central del Límite, $\sqrt{n}(\hat\beta_1 - \beta_1)$ se distribuye aproximadamente normal en muestras grandes, de modo que el estadístico $t$ se comporta como si el error fuera normal, **cualquiera sea la distribución del error** (con varianza finita). No se necesitó el supuesto 6 de normalidad: ese supuesto solo hace falta para que la distribución $t$ sea *exacta* en muestras pequeñas.

<div class="ev-criterios" markdown>
Criterios de corrección:

- 3 pts: describe la convergencia a 5%.
- 4 pts: la atribuye a la normalidad asintótica y al TCL.
- 2 pts: señala que no se requiere normalidad del error.
</div>
</div>

### c) (8 pts)

Comente: "En la Pregunta 1 nadie verificó que los errores fueran normales; por lo tanto, los tests $t$ y $F$ de esas salidas no tienen validez."

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Respuesta esperada</p>

**Falso** (se acepta **incierto** bien justificado). Sin normalidad, los tests $t$ y $F$ dejan de ser exactos, pero siguen siendo válidos de forma **aproximada** en muestras grandes, por la normalidad asintótica. Con $n = 226$ la aproximación es razonable: en la Salida 5, con un error mucho más asimétrico que lo habitual, la tasa de rechazo de dos colas ya es cercana a 5% desde $n = 100$ (0.049). Además, las conclusiones de la Pregunta 1 no están "en el límite" (el $F$ de 51.66 supera largamente al crítico de 4.70), así que una pequeña distorsión no las cambiaría.

Lo que la muestra grande **no** arregla son otros problemas: una variable omitida (Pregunta 2) o la heterocedasticidad, bajo la cual MCO sigue siendo consistente, pero deja de ser eficiente.

<div class="ev-criterios" markdown>
Criterios de corrección:

- 4 pts: validez aproximada en muestras grandes por normalidad asintótica.
- 2 pts: usa la evidencia de la Salida 5 o el tamaño de la muestra.
- 2 pts: menciona qué problemas no se resuelven con $n$ grande.
</div>
</div>

<div class="ev-pie">5</div>
</div>

</div>
