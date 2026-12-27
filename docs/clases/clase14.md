<!-- ARCHIVO GENERADO por tools/clases.py a partir de las diapositivas oficiales. No editar a mano: modifica tools/clases.py o el .tex y vuelve a generar. -->

# Clase 14 · Raíz unitaria, tendencias y test de Dickey-Fuller

<div class="usm-session-meta">
<span>📅 Viernes 15 de enero de 2027</span>
<span class="usm-tag-gold">Semana 14 · Series de tiempo (continuación)</span>
</div>

!!! info "Contenido oficial de la semana"
    Esta página reproduce **íntegras y en orden** las diapositivas de la cátedra de la semana 14
    (`sem14/clase19.tex`, 22 láminas). Las preguntas y los ejercicios de R son material adicional
    para estudiar.

!!! example "Cómo estudiar esta página"
    La clase está ordenada en **5 temas**. Cada tema parte con una **pregunta guía**, sigue con las láminas
    y los simuladores, y termina con **✍️ preguntas de selección múltiple** (cada alternativa incorrecta explica
    por qué no lo es) y un **🧪 ejercicio de R** que puedes editar y ejecutar aquí mismo, sin instalar nada.
    Los 5 ejercicios de R en un solo archivo: [📥 clase14.R](../r/clase14.R).

## 🎯 Objetivos de la sesión

- Distinguir una serie **estacionaria** de una **caminata aleatoria** (raíz unitaria, integrada de orden 1).
- Incluir **tendencias determinísticas** en un modelo y entender la **regresión espuria**.
- Corregir el problema de la raíz unitaria **diferenciando** las variables.
- Aplicar el **test de Dickey-Fuller** con los valores críticos correctos (ejemplo: el PIB chileno).

## 🗓️ Agenda de la cátedra (3 horas)

Haz clic en un tema para ir directo a él.

<ol class="econ-ruta">
<li><span class="econ-ruta-h">18:40</span><a class="econ-ruta-a" href="#tema-1"><span class="econ-ruta-n">1</span><span class="econ-ruta-t">Caminata aleatoria y series integradas</span><span class="econ-ruta-l">Láminas 1–5 · ✍️ 2 preguntas · 🧪 R</span></a></li>
<li><span class="econ-ruta-h">19:05</span><a class="econ-ruta-a" href="#tema-2"><span class="econ-ruta-n">2</span><span class="econ-ruta-t">Tendencias determinísticas</span><span class="econ-ruta-l">Láminas 6–7 · ✍️ 2 preguntas · 🧪 R</span></a></li>
<li><span class="econ-ruta-h">19:30</span><a class="econ-ruta-a" href="#tema-3"><span class="econ-ruta-n">3</span><span class="econ-ruta-t">Regresión espuria y modelos en diferencias</span><span class="econ-ruta-l">Láminas 8–10 · ✍️ 2 preguntas · 🧪 R</span></a></li>
<li class="is-break"><span class="econ-ruta-h">19:55</span><span class="econ-ruta-t">☕ Receso</span></li>
<li><span class="econ-ruta-h">20:10</span><a class="econ-ruta-a" href="#tema-4"><span class="econ-ruta-n">4</span><span class="econ-ruta-t">El test de Dickey-Fuller</span><span class="econ-ruta-l">Láminas 11–16 · ✍️ 3 preguntas · 🧪 R</span></a></li>
<li><span class="econ-ruta-h">20:40</span><a class="econ-ruta-a" href="#tema-5"><span class="econ-ruta-n">5</span><span class="econ-ruta-t">Aplicación: el PIB chileno</span><span class="econ-ruta-l">Láminas 17–22 · ✍️ 2 preguntas · 🧪 R</span></a></li>
<li class="is-break"><span class="econ-ruta-h">21:15</span><span class="econ-ruta-t">✅ Ideas clave, autoevaluación y cierre</span></li>
</ol>

## Raíz unitaria, tendencias y test de Dickey-Fuller { .econ-parte data-eyebrow="Parte 1 · Cátedra" data-toc-label="Parte 1 · Raíz unitaria, tendencias y test de Dickey-Fuller" }

<p class="econ-source">📄 Diapositivas: <code>sem14/clase19.tex</code> · 22 láminas</p>

### Caminata aleatoria y series integradas { #tema-1 .econ-tema data-num="1" data-laminas="Láminas 1–5" data-toc-label="Tema 1 · Caminata aleatoria" }

<p class="econ-tema-q">¿Qué pasa cuando una serie es tan persistente que ρ = 1?</p>

<div class="econ-lamina" markdown>

#### Caminata aleatoria (random walk) { data-lamina="Lámina 1" }

<!-- sem14/clase19.tex · lámina 1 -->

-   Muchas veces, las variables del modelo tienen persistencia: $y_t = \rho y_{t-1} + \epsilon_t$.

-   Si $\rho = 1$, es una **caminata aleatoria**:

    -   Tiene una raíz unitaria o que es **integrada de orden 1.**

    -   Es un proceso no estacionario.

-   Cuando $|\rho| < 1$

    -   El proceso es estacionario.

    -   En este caso, podemos usar MCO sin inconveniente.

</div>

<div class="econ-lamina" markdown>

#### Caminata aleatoria { data-lamina="Lámina 2" }

<!-- sem14/clase19.tex · lámina 2 -->

-   Si las series consideradas en una regresión $\rho = 1$, usar estas variables va a introducir correlación espuria entre las series.

-   Lo vamos a solucionar tomando la primera diferencia de la serie problemática: $\Delta y_t = y_t - y_{t-1} = \epsilon_t$ y se trabaja con la diferencia y no el nivel.

</div>

<div class="econ-lamina" markdown>

#### Exploración gráfica - I(1) { data-lamina="Lámina 3" }

<!-- sem14/clase19.tex · lámina 3 -->

-   AR(1) con $\rho = 1$

    ![Exploración gráfica - I(1)](../images/slides/sem14_images_ar1.png){ .econ-slide-img }

-   La persistencia es muy alta.

</div>

<div class="econ-lamina" markdown>

#### Caminata aleatoria { data-lamina="Lámina 4" }

<!-- sem14/clase19.tex · lámina 4 -->

-   En algunos casos, al graficar un proceso integrado puede parecer que presenta una tendencia. Sin embargo, esto se debe a la alta persistencia de la serie.

-   Algunos autores han descrito tales tendencias como *tendencias estocásticas* (véase Box, Jenkins y Reinsel, 1994), aunque no existe una definición generalmente aceptada de lo que constituye una tendencia estocástica.

</div>

<div class="econ-lamina" markdown>

#### Exploración gráfica - Primera diferencia de una I(1) { data-lamina="Lámina 5" }

<!-- sem14/clase19.tex · lámina 5 -->

-   La serie con orden de integración 1 la diferenciamos, y ¿qué obtenemos?

    ![Exploración gráfica - Primera diferencia de una I(1)](../images/slides/sem14_images_i1.png){ .econ-slide-img }

-   Muchas series macroeconómicas siguen este tipo de procesos.

</div>

<div class="econ-practica" id="practica-1">
<p class="econ-practica-t"><span>✍️ Practica · Tema 1</span></p>
<div class="econ-quiz">
<p class="econ-quiz-q">En yₜ = ρyₜ₋₁ + εₜ, ¿cuándo es la serie una caminata aleatoria?</p>
<div class="econ-quiz-opts">
<button class="econ-quiz-opt" data-correct>Cuando ρ = 1.</button>
<button class="econ-quiz-opt" data-why="En ese caso el proceso es estacionario.">Cuando |ρ| < 1.</button>
<button class="econ-quiz-opt" data-why="Eso es un ruido blanco.">Cuando ρ = 0.</button>
</div>
<p class="econ-quiz-fb">✅ Lámina 1.</p>
</div>
<div class="econ-quiz">
<p class="econ-quiz-q">¿Qué se obtiene al tomar la primera diferencia de una caminata aleatoria?</p>
<div class="econ-quiz-opts">
<button class="econ-quiz-opt" data-correct>Δyₜ = εₜ, un ruido blanco: una serie estacionaria.</button>
<button class="econ-quiz-opt" data-why="La diferencia elimina la raíz unitaria.">Otra caminata aleatoria.</button>
<button class="econ-quiz-opt" data-why="La diferencia de una caminata no tiene tendencia.">Una tendencia determinística.</button>
</div>
<p class="econ-quiz-fb">✅ Láminas 2 y 5.</p>
</div>
</div>

<div class="econ-r" markdown>

<p class="econ-r-t">🧪 Practica en R · AR(1) versus caminata aleatoria</p>

Simula un AR(1) estacionario y una caminata aleatoria con los mismos shocks, y diferencia la caminata.

```r
set.seed(51)
T  <- 200
e  <- rnorm(T)
ar <- as.numeric(filter(e, 0.5, method = "recursive"))   # AR(1) estacionario, rho = 0.5
rw <- cumsum(e)                                            # caminata aleatoria, rho = 1
op <- par(mfrow = c(3, 1), mar = c(3, 3, 2, 1))
plot(ar, type = "l", main = "AR(1) con rho = 0.5")
plot(rw, type = "l", main = "Caminata aleatoria (rho = 1)")
plot(diff(rw), type = "l", main = "Primera diferencia de la caminata")
par(op)
```

**🎯 Reto:** cambia `0.5` por `0.95`. ¿A cuál de las dos series se parece más el AR(1)?
{: .econ-r-reto }

</div>

### Tendencias determinísticas { #tema-2 .econ-tema data-num="2" data-laminas="Láminas 6–7" data-toc-label="Tema 2 · Tendencias" }

<p class="econ-tema-q">¿Cómo evitamos confundir crecimiento común con una relación causal?</p>

<div class="econ-lamina" markdown>

#### Inclusión de tendencias en los modelos de series temporales { data-lamina="Láminas 6–7" }

<!-- sem14/clase19.tex · lámina 6 -->

-   La "tendencia" de las series es como una variable omitida!

-   Una manera de solucionar esto es incluir en el modelo una variable que recoja el crecimiento temporal: la tendencia.

-   Una tendencia lineal $t$ es una variable que crecerá una unidad cada año, lo más común empezando en 1.

    | Año  |  t  |
    |:----:|:---:|
    | 1940 |  1  |
    | 1941 |  2  |
    | 1942 |  3  |
    |  ⋮   |  ⋮  |
    | 1960 | 20  |

-   Se pueden ajustar tendencias cuadráticas ($t^2$), o si la variable dependiente está en logs, la tendencia lineal será interpretada como tendencia exponencial.

<!-- sem14/clase19.tex · lámina 7 -->

-   Cuando incluimos una tendencia determinística, el modelo que estimaremos será:

    $$
    y_t = \alpha_0 + \alpha_1 x_t + \alpha_2 t + \epsilon_t
    $$

-   $\alpha_2$ nos dice cuánto varía anualmente $y_t$:

    -   $\alpha_2 > 0$ y significativo: tendencia creciente.

    -   $\alpha_2 < 0$ y significativo: tendencia decreciente.

-   La tendencia es predecible, determinada por el tiempo.

-   $\alpha_1$ nos dirá cuál es la relación entre $x_t$ y $y_t$ cuando les "quitamos" la tendencia.

</div>

<div class="econ-practica" id="practica-2">
<p class="econ-practica-t"><span>✍️ Practica · Tema 2</span></p>
<div class="econ-quiz">
<p class="econ-quiz-q">En yₜ = α₀ + α₁xₜ + α₂t + εₜ, ¿qué mide α₁?</p>
<div class="econ-quiz-opts">
<button class="econ-quiz-opt" data-correct>La relación entre x e y después de quitarles la tendencia.</button>
<button class="econ-quiz-opt" data-why="Eso lo mide α₂.">La tendencia de y.</button>
<button class="econ-quiz-opt" data-why="α₁ relaciona x con y.">El crecimiento de x.</button>
</div>
<p class="econ-quiz-fb">✅ Lámina 7.</p>
</div>
<div class="econ-quiz">
<p class="econ-quiz-q">¿Por qué se dice que la tendencia es como una variable omitida?</p>
<div class="econ-quiz-opts">
<button class="econ-quiz-opt" data-correct>Si x e y crecen en el tiempo y no se incluye t, MCO atribuye a x lo que es crecimiento común.</button>
<button class="econ-quiz-opt" data-why="La tendencia es determinística: depende solo del tiempo.">Porque la tendencia es endógena.</button>
<button class="econ-quiz-opt" data-why="No: el problema es omitirla.">Porque t está correlacionada con el error por construcción.</button>
</div>
<p class="econ-quiz-fb">✅ Lámina 6.</p>
</div>
</div>

<div class="econ-r" markdown>

<p class="econ-r-t">🧪 Practica en R · La tendencia como variable omitida</p>

Simula dos series que crecen en el tiempo sin relación entre ellas y estima con y sin tendencia.

```r
set.seed(52)
t <- 1:60
x <- 10 + 0.5 * t + rnorm(60, sd = 2)     # x crece en el tiempo
y <- 5  + 0.8 * t + rnorm(60, sd = 2)     # y también, pero no depende de x
coef(summary(lm(y ~ x)))["x", ]           # sin tendencia: x "explica" y
coef(summary(lm(y ~ x + t)))["x", ]       # con tendencia: la relación desaparece
```

**🎯 Reto:** cambia `0.5 * t` por `0 * t` en x. ¿Sigue apareciendo una relación sin la tendencia?
{: .econ-r-reto }

</div>

### Regresión espuria y modelos en diferencias { #tema-3 .econ-tema data-num="3" data-laminas="Láminas 8–10" data-toc-label="Tema 3 · Regresión espuria" }

<p class="econ-tema-q">¿Por qué dos caminatas independientes parecen relacionadas?</p>

<div class="econ-lamina" markdown>

#### Raíces unitarias, tendencia estocástica y regresión espuria { data-lamina="Lámina 8" }

<!-- sem14/clase19.tex · lámina 8 -->

-   Queremos estimar el modelo:

    $$
    Y_t = \beta_0 + \beta_1 X_t + u_t
    $$

-   Supongamos que el proceso de cada variable es el siguiente:

    $$
    Y_t = \alpha_1 + \rho_1 Y_{t-1} + \epsilon_t
    $$

    $$
    X_t = \alpha_2 + \rho_2 X_{t-1} + v_t
    $$

-   Si $-1 < \rho_i < 1$, entonces los procesos son AR(1) estacionarios y se puede hacer la regresión sin problema.

-   Si $\rho_i = 1$ la serie es una caminata aleatoria. Esto hace que se encuentren relaciones espurias entre $x$ e $y$: $\beta_1$ significativo cuando en realidad no hay relación.

</div>

<div class="econ-lamina" markdown>

#### Solución al problema de regresión espuria por raíz unitaria: diferenciar las variables { data-lamina="Lámina 9" }

<!-- sem14/clase19.tex · lámina 9 -->

-   Si $\rho = 1$, en lugar de estimar el modelo original, hacemos lo siguiente:

    1.  Diferenciamos las variables:

        $$
        \Delta Y_t = Y_t - Y_{t-1}, \quad \Delta X_t = X_t - X_{t-1}
        $$

    2.  Hacemos la regresión en diferencias:

        $$
        \Delta Y_t = \beta_0 + \beta_1 \Delta X_t + u_t
        $$

-   Intuición:

    $$
    Y_t = \alpha_1 + Y_{t-1} + \epsilon_t \implies \text{altamente persistente}
    $$

    $$
    \Delta Y_t = \alpha_1 + \epsilon_t \implies \text{¡estacionario!}
    $$

</div>

<div class="econ-lamina" markdown>

#### Ejemplo { data-lamina="Lámina 10" }

<!-- sem14/clase19.tex · lámina 10 -->

-   $salario_t = \beta_0 + \beta_1 productividad_t + \epsilon_t$

-   Si el salario y la productividad siguen un proceso de raíz unitaria (caminata aleatoria).

-   Para poder estimar su relación, vamos a transformar el modelo a primeras diferencias. Con esto, nos sacamos de encima la persistencia.

-   $\Delta salario_t = \beta_0 + \beta_1 \Delta productividad_t + u_t$

</div>

<div class="econ-practica" id="practica-3">
<p class="econ-practica-t"><span>✍️ Practica · Tema 3</span></p>
<div class="econ-quiz">
<p class="econ-quiz-q">Se regresa una caminata aleatoria sobre otra independiente. ¿Qué suele ocurrir?</p>
<div class="econ-quiz-opts">
<button class="econ-quiz-opt" data-correct>β̂₁ sale significativo aunque no haya relación: regresión espuria.</button>
<button class="econ-quiz-opt" data-why="Las dos series se mueven mucho y MCO encuentra relación.">β̂₁ es cero exactamente.</button>
<button class="econ-quiz-opt" data-why="Se rechaza mucho más que el 5%.">Se rechaza H₀ en el 5% de los casos.</button>
</div>
<p class="econ-quiz-fb">✅ Lámina 8.</p>
</div>
<div class="econ-quiz">
<p class="econ-quiz-q">¿Cómo se soluciona la regresión espuria por raíz unitaria?</p>
<div class="econ-quiz-opts">
<button class="econ-quiz-opt" data-correct>Estimando el modelo en primeras diferencias: ΔYₜ sobre ΔXₜ.</button>
<button class="econ-quiz-opt" data-why="Con más datos el problema no desaparece.">Agregando más observaciones.</button>
<button class="econ-quiz-opt" data-why="El problema no es la heterocedasticidad.">Usando errores robustos de White.</button>
</div>
<p class="econ-quiz-fb">✅ Láminas 9 y 10.</p>
</div>
</div>

<div class="econ-r" markdown>

<p class="econ-r-t">🧪 Practica en R · Regresiones espurias por simulación</p>

Repite 1 000 veces la regresión de dos caminatas independientes, en niveles y en diferencias.

```r
set.seed(53)
T <- 100
espuria <- function() {
  y <- cumsum(rnorm(T)); x <- cumsum(rnorm(T))      # dos caminatas INDEPENDIENTES
  c(niveles     = summary(lm(y ~ x))$coefficients[2, 4] < 0.05,
    diferencias = summary(lm(diff(y) ~ diff(x)))$coefficients[2, 4] < 0.05)
}
rowMeans(replicate(1000, espuria()))      # proporción de rechazos de beta1 = 0 al 5%
```

**🎯 Reto:** cambia `T <- 100` por `T <- 500`. ¿Mejora la regresión en niveles con más datos?
{: .econ-r-reto }

</div>

### El test de Dickey-Fuller { #tema-4 .econ-tema data-num="4" data-laminas="Láminas 11–16" data-toc-label="Tema 4 · Dickey-Fuller" }

<p class="econ-tema-q">¿Cómo testeamos si ρ = 1?</p>

<div class="econ-lamina" markdown>

#### ¿Cómo saber si $\rho = 1$? Test visual y Test de D-F { data-lamina="Lámina 11" data-toc-label="¿Cómo saber si rho = 1? Test visual y Test de D-F" }

<!-- sem14/clase19.tex · lámina 11 -->

-   Naturalmente uno querría estimar el siguiente modelo para saber si la serie tiene una raíz unitaria:

    $$
    y_t = \alpha + \rho y_{t-1} + \epsilon_t
    $$

-   Y hacer una prueba de hipótesis sobre $\rho = 1$.

-   El problema es que si $\rho = 1$ la estimación de $\rho$ no es válida y el estadístico t de contraste no seguirá una distribución paramétrica conocida, ni siquiera en muestras grandes.

-   En otras palabras, estaríamos usando para hacer la prueba un estadístico que no podemos estimar consistentemente y por eso la prueba no es válida.

</div>

<div class="econ-lamina" markdown>

#### Test de raíces unitarias { data-lamina="Lámina 12" }

<!-- sem14/clase19.tex · lámina 12 -->

-   Dickey-Fuller (D-F) derivan distribuciones asintóticas válidas para estos casos que nos van a permitir hacer inferencia válida sobre $\rho$:

    $$
    \begin{aligned}
    y_t = \alpha + \rho y_{t-1} + \epsilon_t\\
    y_t - y_{t-1} = \alpha + \rho y_{t-1} - y_{t-1} + \epsilon_t\\
    \Delta y_t = \alpha + (\rho - 1) y_{t-1} + \epsilon_t\\
    \Delta y_t = \alpha + \phi y_{t-1} + \epsilon_t
    \end{aligned}
    $$

-   Para esta especificación tenemos las tablas de distribución de D-F y por tanto podemos testear:

    -   $H_0: \phi = 0 \implies \rho = 1 \implies \text{Raíz unitaria (1)}$

    -   $H_1: \phi < 0 \implies \rho < 1 \implies \text{Serie estacionaria (2)}$

-   Construimos el estadístico t para la significación de $\phi$ y luego comparamos con los valores críticos de las tablas D-F.

</div>

<div class="econ-lamina" markdown>

#### Distribuciones de D-F { data-lamina="Láminas 13–14" }

<!-- sem14/clase19.tex · lámina 13 -->

-   No existe una única distribución de D-F: dependerá de contra qué estemos comparando la hipótesis nula de existencia de raíz unitaria.

-   Esto básicamente depende de cómo se comportan los datos y por tanto de cómo esté especificado el modelo.

-   En otras palabras, en cada caso debemos pensar que nuestra hipótesis nula es que la serie tiene raíz unitaria y la alternativa puede ser:

    1.  Que sea estacionaria pero se mueva en el tiempo en torno a una media distinta de cero.

    2.  Que sea estacionaria pero tenga una tendencia lineal en el tiempo (creciente o decreciente).

<!-- sem14/clase19.tex · lámina 14 -->

-   D-F distinguen entre dos casos:

    1.  Solo constante: bajo la alternativa la serie no tiene raíz unitaria pero tiene una media distinta de cero

        $$
        y_t = \alpha + \rho y_{t-1} + \epsilon_t
        $$

    2.  Constante y tendencia lineal: bajo la hipótesis alternativa la serie tiene tendencia pero es lineal en el tiempo

        $$
        y_t = \alpha + \rho y_{t-1} + \delta t + \epsilon_t
        $$

-   En cada caso hay una tabla distinta con valores críticos distintos.

</div>

<div class="econ-lamina" markdown>

#### Valores críticos de las distribuciones de D-F { data-lamina="Láminas 15–16" }

<!-- sem14/clase19.tex · lámina 15 -->

-   Los valores críticos varían según la hipótesis alternativa contra la que se quiere testear y según el tamaño de la muestra.

    ![Valores críticos de las distribuciones de D-F](../images/slides/sem14_tabla.png){ .econ-slide-img }

-   Para ver cuál es el modelo alternativo que tiene sentido, hay que empezar por mirar los datos.

<!-- sem14/clase19.tex · lámina 16 -->

Los valores críticos para la prueba de Dickey-Fuller suelen obtenerse a través de simulaciones Monte Carlo, reflejando mejor la distribución real del estadístico bajo la hipótesis nula. Esto implica que los valores críticos se derivan empíricamente y son específicos a la estructura del modelo de la prueba.

</div>

<div class="econ-practica" id="practica-4">
<p class="econ-practica-t"><span>✍️ Practica · Tema 4</span></p>
<div class="econ-quiz">
<p class="econ-quiz-q">En Δyₜ = α + φyₜ₋₁ + εₜ, ¿cuál es la hipótesis nula del test de D-F?</p>
<div class="econ-quiz-opts">
<button class="econ-quiz-opt" data-correct>φ = 0, es decir, ρ = 1: hay raíz unitaria.</button>
<button class="econ-quiz-opt" data-why="Esa es la alternativa.">φ < 0: la serie es estacionaria.</button>
<button class="econ-quiz-opt" data-why="El test es sobre φ.">α = 0.</button>
</div>
<p class="econ-quiz-fb">✅ Lámina 12.</p>
</div>
<div class="econ-quiz">
<p class="econ-quiz-q">¿Por qué no se usan los valores críticos de la t de Student?</p>
<div class="econ-quiz-opts">
<button class="econ-quiz-opt" data-correct>Bajo H₀ el estadístico no sigue una t ni una normal, ni siquiera en muestras grandes.</button>
<button class="econ-quiz-opt" data-why="Es de una cola, pero ese no es el motivo.">Porque el test es de dos colas.</button>
<button class="econ-quiz-opt" data-why="El problema persiste con muestras grandes.">Porque n siempre es pequeño.</button>
</div>
<p class="econ-quiz-fb">✅ Láminas 11 y 13.</p>
</div>
<div class="econ-quiz">
<p class="econ-quiz-q">¿De qué dependen los valores críticos de D-F?</p>
<div class="econ-quiz-opts">
<button class="econ-quiz-opt" data-correct>De la alternativa (solo constante o constante y tendencia) y del tamaño muestral.</button>
<button class="econ-quiz-opt" data-why="También del modelo y del tamaño de la muestra.">Solo del nivel de significancia.</button>
<button class="econ-quiz-opt" data-why="No dependen de σ².">De la varianza de la serie.</button>
</div>
<p class="econ-quiz-fb">✅ Láminas 14 y 15.</p>
</div>
</div>

<div class="econ-r" markdown>

<p class="econ-r-t">🧪 Practica en R · Dickey-Fuller a mano</p>

Simula una caminata aleatoria y calcula el estadístico t de φ en la regresión de D-F.

```r
set.seed(54)
T  <- 100
y  <- cumsum(rnorm(T))                    # caminata aleatoria: H0 verdadera
dy <- diff(y); ylag <- y[-T]
m  <- lm(dy ~ ylag)                       # Δy_t = α + φ y_t-1 + ε_t (lámina 12)
t_phi <- coef(summary(m))["ylag", "t value"]
c(t_phi = t_phi, critico_DF_5 = -2.89, critico_normal_5 = -1.645)
# DF (solo constante, n = 100): se rechaza H0 solo si t < −2.89
```

**🎯 Reto:** cambia `y <- cumsum(rnorm(T))` por `y <- as.numeric(filter(rnorm(T), 0.5, method = "recursive"))`. ¿Se rechaza ahora la raíz unitaria?
{: .econ-r-reto }

</div>

### Aplicación: el PIB chileno { #tema-5 .econ-tema data-num="5" data-laminas="Láminas 17–22" data-toc-label="Tema 5 · El PIB chileno" }

<p class="econ-tema-q">¿Tiene el PIB chileno una raíz unitaria?</p>

<div class="econ-lamina" markdown>

#### El PIB Chileno { data-lamina="Lámina 17" }

<!-- sem14/clase19.tex · lámina 17 -->

-   Queremos saber cuál es el orden de integración del PIB chileno.

-   Comenzamos por una exploración gráfica

    ![El PIB Chileno](../images/slides/sem14_images_azul.png){ .econ-slide-img }

</div>

<div class="econ-lamina" markdown>

#### El PIB Chileno - Primera Diferencia { data-lamina="Lámina 18" }

<!-- sem14/clase19.tex · lámina 18 -->

-   Primera diferencia del PIB

    ![El PIB Chileno - Primera Diferencia](../images/slides/dif_pib.png){ .econ-slide-img }

-   ¿Qué impresión nos da?

</div>

<div class="econ-lamina" markdown>

#### El PIB Chileno - Ambas Gráficas { data-lamina="Lámina 19" }

<!-- sem14/clase19.tex · lámina 19 -->

-   Poniendo ambas gráficas juntas

![El PIB Chileno - Ambas Gráficas](../images/slides/dif_nivel_pib.png){ .econ-slide-img }

</div>

<div class="econ-lamina" markdown>

#### El PIB Chileno - Test de DF { data-lamina="Láminas 20–21" }

<!-- sem14/clase19.tex · lámina 20 -->

-   Realizamos el test de D-F para ver si se trata de una serie integrada de orden 1

-   Dada nuestra exploración gráfica, correspondería usar como modelo alternativo el que incluye una tendencia temporal

    $$
    \Delta PIB_t = \alpha + \phi PIB_{t-1} + \delta t +\epsilon_t
    $$

    ![El PIB Chileno - Test de DF](../images/slides/sem14_images_pib.png){ .econ-slide-img }

-   ¿Con qué valor crítico comparamos el estadístico t?

<!-- sem14/clase19.tex · lámina 21 -->

-   Vamos a usar los valores de tabla de DF

-   $\hat{\phi} = -0.0373029$ y $\hat{\sigma_{\phi}}=0.0228403$

-   Como nuestra muestra es de 60, podemos usar los valores críticos de la de 50:

    -   VC al 5%: -3.50

    -   $| -1.63 | < | -3.50 |$

    -   No rechazo $H_0$

-   Evidencia a favor de que el PIB chileno tiene una raíz unitaria: no es una serie estacionaria

</div>

<div class="econ-lamina" markdown>

#### Conclusiones y Repaso { data-lamina="Lámina 22" }

<!-- sem14/clase19.tex · lámina 22 -->

-   Cuando trabajamos con series de tiempo debemos comenzar por ver si las series tienen tendencias temporales: determinísticas o estocásticas

-   Si es determinista, agregamos una tendencia:

    $$
    Y_t = \beta_0 + \beta_1 X_t + \alpha t + u_t
    $$

-   Interpretación de $\beta_1$ ahora?

-   Para saber si tiene una tendencia estocástica (raíz unitaria) procedemos a realizar el test de Dickey-Fuller

-   Este test tiene valores críticos específicos y los mismos dependen del modelo alternativo que nos estemos planteando (con o sin tendencia determinística)

-   Para determinar el modelo alternativo comenzamos por una exploración gráfica

-   Si encontramos que la serie tiene una raíz unitaria (no rechazamos $H_0$) vamos a tener que diferenciar la serie y estimar nuestro modelo en diferencias.

</div>

<div class="econ-practica" id="practica-5">
<p class="econ-practica-t"><span>✍️ Practica · Tema 5</span></p>
<div class="econ-quiz">
<p class="econ-quiz-q">¿Por qué se usa el modelo con tendencia en el test de D-F del PIB?</p>
<div class="econ-quiz-opts">
<button class="econ-quiz-opt" data-correct>Porque el gráfico muestra que el PIB crece en el tiempo.</button>
<button class="econ-quiz-opt" data-why="Depende de lo que muestren los datos.">Porque siempre se usa tendencia.</button>
<button class="econ-quiz-opt" data-why="La decisión se basa en el nivel de la serie.">Porque la primera diferencia tiene tendencia.</button>
</div>
<p class="econ-quiz-fb">✅ Láminas 17 y 20.</p>
</div>
<div class="econ-quiz">
<p class="econ-quiz-q">Con t = −1.63 y valor crítico −3.50, ¿qué se concluye?</p>
<div class="econ-quiz-opts">
<button class="econ-quiz-opt" data-correct>No se rechaza H₀: hay evidencia de raíz unitaria y conviene trabajar en diferencias.</button>
<button class="econ-quiz-opt" data-why="−1.63 no es menor que −3.50.">Se rechaza H₀: el PIB es estacionario.</button>
<button class="econ-quiz-opt" data-why="Basta comparar con el valor crítico.">No se puede concluir sin el valor-p.</button>
</div>
<p class="econ-quiz-fb">✅ Lámina 21.</p>
</div>
</div>

<div class="econ-r" markdown>

<p class="econ-r-t">🧪 Practica en R · El test del PIB chileno</p>

Reproduce el cálculo del estadístico t de la lámina 21 y compáralo con el valor crítico de D-F.

```r
# El test de D-F del PIB chileno (láminas 20 y 21)
phi_hat <- -0.0373029
se_phi  <- 0.0228403
t_phi   <- phi_hat / se_phi
c(t = t_phi, critico_DF_tendencia_n50 = -3.50)
t_phi < -3.50          # ¿se rechaza la raíz unitaria al 5%?
```

**🎯 Reto:** ¿qué valor de φ̂ (con el mismo error estándar) haría rechazar la raíz unitaria al 5%?
{: .econ-r-reto }

</div>

---

!!! abstract "🧠 Ideas clave"
    - Si $\rho = 1$, la serie es una **caminata aleatoria**: tiene raíz unitaria y no es estacionaria. Su primera diferencia sí lo es.
    - Una **tendencia determinística** se controla agregando $t$ al modelo.
    - Regresar dos series con raíz unitaria produce **regresiones espurias**; se corrige estimando **en diferencias**.
    - El **test de Dickey-Fuller** contrasta $H_0: \phi = 0$ en $\Delta y_t = \alpha + \phi y_{t-1} + \varepsilon_t$ con valores críticos propios, que dependen del modelo alternativo y de $n$.

## ✅ Autoevaluación

<div class="econ-quiz">
<p class="econ-quiz-q">El salario y la productividad tienen raíz unitaria. ¿Qué modelo conviene estimar?</p>
<div class="econ-quiz-opts">
<button class="econ-quiz-opt" data-correct>Δsalarioₜ = β₀ + β₁Δproductividadₜ + uₜ</button>
<button class="econ-quiz-opt" data-why="Los errores robustos no corrigen la regresión espuria.">salarioₜ = β₀ + β₁productividadₜ + uₜ, con errores robustos.</button>
<button class="econ-quiz-opt" data-why="Más datos no eliminan el problema.">salarioₜ = β₀ + β₁productividadₜ + uₜ, con más datos.</button>
</div>
<p class="econ-quiz-fb">✅ Lámina 10.</p>
</div>

<div class="econ-quiz">
<p class="econ-quiz-q">En el test de D-F (constante y tendencia, n = 50), t = −4.1. ¿Qué concluyes al 5%?</p>
<div class="econ-quiz-opts">
<button class="econ-quiz-opt" data-correct>Se rechaza la raíz unitaria: −4.1 < −3.50, la serie es estacionaria en torno a una tendencia.</button>
<button class="econ-quiz-opt" data-why="La regla es rechazar si t es menor que el valor crítico de D-F.">No se rechaza, porque |−4.1| > 1.96.</button>
<button class="econ-quiz-opt" data-why="Bajo H₀ el estadístico no es normal.">Hay que usar la normal.</button>
</div>
<p class="econ-quiz-fb">✅ Láminas 15 y 21.</p>
</div>

<div class="econ-quiz">
<p class="econ-quiz-q">Una serie con raíz unitaria graficada en el tiempo puede parecer que tiene tendencia. ¿Cómo se llama esto?</p>
<div class="econ-quiz-opts">
<button class="econ-quiz-opt" data-correct>Tendencia estocástica.</button>
<button class="econ-quiz-opt" data-why="Esa depende solo de t y es predecible.">Tendencia determinística.</button>
<button class="econ-quiz-opt" data-why="La estacionalidad es periódica.">Estacionalidad.</button>
</div>
<p class="econ-quiz-fb">✅ Lámina 4.</p>
</div>

## 📚 Para repasar

- **Wooldridge**, capítulos 10, 11 y 18 (tendencias, procesos persistentes y raíces unitarias).
- Repasa también la [Clase 13](clase13.md): autocorrelación, estacionariedad, AR y MA.
