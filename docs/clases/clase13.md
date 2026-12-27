<!-- ARCHIVO GENERADO por tools/clases.py a partir de las diapositivas oficiales. No editar a mano: modifica tools/clases.py o el .tex y vuelve a generar. -->

# Clase 13 · Multicolinealidad, autocorrelación e introducción a series de tiempo

<div class="usm-session-meta">
<span>📅 Fecha por confirmar (el viernes 8 de enero no hay clases)</span>
<span class="usm-tag-gold">Semana 13 · Multicolinealidad, errores correlacionados y series de tiempo</span>
</div>

!!! info "Contenido oficial de la semana"
    Esta página reproduce **íntegras y en orden** las diapositivas de la cátedra: `sem13/clase16.tex` (Parte 1),
    `sem14/clase17.tex` (Parte 2) y `sem14/clase18.tex` (Parte 3). Los bloques **Interactivo** y las preguntas
    son material adicional para estudiar.

!!! example "Cómo estudiar esta página"
    La clase está ordenada en **5 temas**. Cada tema parte con una **pregunta guía**, sigue con las láminas
    y los simuladores, y termina con **✍️ preguntas de selección múltiple** (cada alternativa incorrecta explica
    por qué no lo es) y un **🧪 ejercicio de R** que puedes editar y ejecutar aquí mismo, sin instalar nada.
    Los 5 ejercicios de R en un solo archivo: [📥 clase13.R](../r/clase13.R).

## 🎯 Objetivos de la sesión

- Reconocer la **multicolinealidad**, sus efectos sobre los errores estándar y detectarla con la matriz de correlación y el **VIF**.
- Entender qué pasa con MCO cuando los **errores están correlacionados** (autocorrelación serial).
- Corregir la inferencia con **errores robustos HAC de Newey-West**.
- Conocer los conceptos básicos de **series de tiempo**: componentes, proceso estocástico, estacionariedad, ruido blanco, AR y MA.

## 🗓️ Agenda de la cátedra (3 horas)

La fecha se confirmará porque el viernes de la semana no hay clases. Haz clic en un tema para ir directo a él.

<ol class="econ-ruta">
<li><span class="econ-ruta-h">18:40</span><a class="econ-ruta-a" href="#tema-1"><span class="econ-ruta-n">1</span><span class="econ-ruta-t">Multicolinealidad: efectos, detección y qué hacer</span><span class="econ-ruta-l">Parte 1 · láminas 1–7 · ✍️ 3 preguntas · 🧪 R</span></a></li>
<li><span class="econ-ruta-h">19:10</span><a class="econ-ruta-a" href="#tema-2"><span class="econ-ruta-n">2</span><span class="econ-ruta-t">Errores correlacionados y autocorrelación serial</span><span class="econ-ruta-l">Parte 2 · láminas 1–5 · ✍️ 3 preguntas · 🧪 R</span></a></li>
<li><span class="econ-ruta-h">19:35</span><a class="econ-ruta-a" href="#tema-3"><span class="econ-ruta-n">3</span><span class="econ-ruta-t">Errores robustos HAC de Newey-West</span><span class="econ-ruta-l">Parte 2 · láminas 6–7 · ✍️ 2 preguntas · 🧪 R</span></a></li>
<li class="is-break"><span class="econ-ruta-h">20:00</span><span class="econ-ruta-t">☕ Receso</span></li>
<li><span class="econ-ruta-h">20:15</span><a class="econ-ruta-a" href="#tema-4"><span class="econ-ruta-n">4</span><span class="econ-ruta-t">Series de tiempo: componentes y procesos estocásticos</span><span class="econ-ruta-l">Parte 3 · láminas 1–8 · ✍️ 2 preguntas · 🧪 R</span></a></li>
<li><span class="econ-ruta-h">20:45</span><a class="econ-ruta-a" href="#tema-5"><span class="econ-ruta-n">5</span><span class="econ-ruta-t">Estacionariedad, ruido blanco, AR y MA</span><span class="econ-ruta-l">Parte 3 · láminas 9–13 · ✍️ 3 preguntas · 🧪 R</span></a></li>
<li class="is-break"><span class="econ-ruta-h">21:15</span><span class="econ-ruta-t">✅ Ideas clave, autoevaluación y cierre</span></li>
</ol>

## Multicolinealidad { .econ-parte data-eyebrow="Parte 1 · Cátedra" data-toc-label="Parte 1 · Multicolinealidad" }

<p class="econ-source">📄 Diapositivas: <code>sem13/clase16.tex</code> · 7 láminas</p>

### Multicolinealidad: efectos, detección y qué hacer { #tema-1 .econ-tema data-num="1" data-laminas="Parte 1 · láminas 1–7" data-toc-label="Tema 1 · Multicolinealidad" }

<p class="econ-tema-q">¿Qué pasa cuando las variables explicativas se parecen demasiado?</p>

<div class="econ-lamina" markdown>

#### Introducción { data-lamina="Lámina 1" }

<!-- sem13/clase16.tex · lámina 1 -->

-   La multicolinealidad ocurre cuando dos o más variables explicativas en un modelo de regresión están altamente correlacionadas.

-   Esto viola uno de los supuestos del modelo clásico de regresión lineal (MCRL).

-   Puede afectar la interpretabilidad y precisión de los coeficientes estimados.

</div>

<div class="econ-lamina" markdown>

#### Supuesto de No Multicolinealidad en MCRL { data-lamina="Lámina 2" }

<!-- sem13/clase16.tex · lámina 2 -->

-   En el MCRL, se asume que no hay multicolinealidad perfecta entre las variables explicativas.

-   Cuando las variables están altamente correlacionadas, el modelo es incapaz de distinguir los efectos individuales de cada variable.

-   Esto afecta la estimación de los coeficientes y la estabilidad de los resultados.

</div>

<div class="econ-lamina" markdown>

#### Efectos de la Multicolinealidad { data-lamina="Lámina 3" }

<!-- sem13/clase16.tex · lámina 3 -->

-   **Inflación de los errores estándar:** los coeficientes se estiman con menor precisión, aumentando los errores estándar.

-   **Coeficientes no significativos:** aunque las variables sean relevantes, la multicolinealidad puede hacer que no sean estadísticamente significativas.

-   **Inestabilidad de los coeficientes:** pequeñas variaciones en los datos pueden causar grandes cambios en los coeficientes estimados.

-   **Dificultad en la interpretación:** dificulta la interpretación individual de los coeficientes, ya que sus efectos están interrelacionados.

</div>

<div class="econ-widget" data-widget="multicolinealidad"></div>

<div class="econ-lamina" markdown>

#### Detección de la Multicolinealidad: Matriz de Correlación { data-lamina="Lámina 4" }

<!-- sem13/clase16.tex · lámina 4 -->

-   La **matriz de correlación** de las variables explicativas permite identificar posibles relaciones lineales fuertes entre pares de variables.

-   Valores de correlación cercanos a $\pm 1$ entre dos variables indican una posible multicolinealidad.

-   Sin embargo, una matriz de correlación solo detecta colinealidad entre pares de variables, no entre combinaciones lineales de múltiples variables.

</div>

<div class="econ-lamina" markdown>

#### Detección de la Multicolinealidad: Factor de Inflación de la Varianza (VIF) { data-lamina="Lámina 5" }

<!-- sem13/clase16.tex · lámina 5 -->

-   El **Factor de Inflación de la Varianza** (VIF) mide cuánto aumenta la varianza de un coeficiente debido a la multicolinealidad.

-   Para una variable $X_j$, el VIF se define como:

    $$
    \text{VIF}(X_j) = \frac{1}{1 - R_j^2}
    $$

    donde $R_j^2$ es el coeficiente de determinación de la regresión de $X_j$ sobre las otras variables explicativas.

-   Un $VIF > 10$ indica alta multicolinealidad.

</div>

<div class="econ-lamina" markdown>

#### Recomendaciones para Mitigar la Multicolinealidad { data-lamina="Lámina 6" }

<!-- sem13/clase16.tex · lámina 6 -->

-   **Eliminar variables altamente correlacionadas:** considera remover una de las variables que presenta alta correlación con otra.

-   **Transformar las variables:** en algunos casos, la transformación de variables (logaritmos, diferencias) puede reducir la colinealidad.

-   **Utilizar métodos de regularización:** técnicas como la *regresión Ridge* o *Lasso* pueden ser útiles para reducir la multicolinealidad.

-   **Aumentar el tamaño de la muestra:** si es posible, más datos pueden ayudar a disminuir el efecto de la multicolinealidad.

</div>

<div class="econ-lamina" markdown>

#### Conclusiones { data-lamina="Lámina 7" }

<!-- sem13/clase16.tex · lámina 7 -->

-   La multicolinealidad no afecta la validez del modelo en términos de predicción, pero sí afecta la interpretación y estabilidad de los coeficientes.

-   Es importante evaluar la presencia de multicolinealidad al construir modelos de regresión.

-   Utilizar métodos estadísticos y técnicas de mitigación permite reducir su impacto y mejorar la calidad del modelo.

</div>

<div class="econ-practica" id="practica-1">
<p class="econ-practica-t"><span>✍️ Practica · Tema 1</span></p>
<div class="econ-quiz">
<p class="econ-quiz-q">Con multicolinealidad alta (pero no perfecta), ¿qué le pasa a β̂ de MCO?</p>
<div class="econ-quiz-opts">
<button class="econ-quiz-opt" data-correct>Sigue siendo insesgado, pero sus errores estándar aumentan.</button>
<button class="econ-quiz-opt" data-why="La multicolinealidad imperfecta no rompe ningún supuesto de insesgamiento.">Queda sesgado.</button>
<button class="econ-quiz-opt" data-why="Eso solo ocurre con multicolinealidad perfecta.">No se puede calcular.</button>
</div>
<p class="econ-quiz-fb">✅ Láminas 2 y 3.</p>
</div>
<div class="econ-quiz">
<p class="econ-quiz-q">Si la regresión de x₃ sobre las demás x tiene R² = 0.95, ¿cuánto vale el VIF de x₃?</p>
<div class="econ-quiz-opts">
<button class="econ-quiz-opt" data-correct>20</button>
<button class="econ-quiz-opt" data-why="VIF = 1/(1 − R²ⱼ), no R²ⱼ.">0.95</button>
<button class="econ-quiz-opt" data-why="Es 1/(1 − 0.95) = 1/0.05.">1.05</button>
</div>
<p class="econ-quiz-fb">✅ Lámina 5: VIF > 10 indica multicolinealidad alta.</p>
</div>
<div class="econ-quiz">
<p class="econ-quiz-q">¿Por qué la matriz de correlación puede no detectar la multicolinealidad?</p>
<div class="econ-quiz-opts">
<button class="econ-quiz-opt" data-correct>Solo mira pares de variables, no combinaciones lineales de varias.</button>
<button class="econ-quiz-opt" data-why="Sirve con muchas variables, pero de a pares.">Porque solo sirve con dos variables.</button>
<button class="econ-quiz-opt" data-why="No: puede haber correlaciones altas entre pares.">Porque las correlaciones siempre son bajas.</button>
</div>
<p class="econ-quiz-fb">✅ Lámina 4.</p>
</div>
</div>

<div class="econ-r" markdown>

<p class="econ-r-t">🧪 Practica en R · El VIF a mano</p>

Simula dos regresores muy correlacionados y calcula el VIF con la regresión auxiliar.

```r
set.seed(41)
n  <- 200
x1 <- rnorm(n)
x2 <- 0.95 * x1 + sqrt(1 - 0.95^2) * rnorm(n)    # x2 muy parecida a x1
y  <- 1 + 0.5 * x1 + 0.5 * x2 + rnorm(n)

m <- lm(y ~ x1 + x2)
summary(m)$coefficients                          # errores estándar grandes
cor(x1, x2)

# VIF de x1: 1 / (1 − R²) de la regresión de x1 sobre las demás x (lámina 5)
R2_1 <- summary(lm(x1 ~ x2))$r.squared
c(R2_1 = R2_1, VIF_x1 = 1 / (1 - R2_1))
summary(m)$fstatistic                            # pero el conjunto sí explica y
```

**🎯 Reto:** cambia `0.95` por `0.3` en las dos apariciones. ¿Qué pasa con el VIF y con los errores estándar?
{: .econ-r-reto }

</div>

## Dependencia de los errores en series de tiempo { .econ-parte data-eyebrow="Parte 2 · Cátedra" data-toc-label="Parte 2 · Dependencia de los errores en series de tiempo" }

<p class="econ-source">📄 Diapositivas: <code>sem14/clase17.tex</code> · 7 láminas</p>

### Errores correlacionados y autocorrelación serial { #tema-2 .econ-tema data-num="2" data-laminas="Parte 2 · láminas 1–5" data-toc-label="Tema 2 · Autocorrelación" }

<p class="econ-tema-q">¿Qué se rompe si las observaciones no son independientes?</p>

<div class="econ-lamina" markdown>

#### Series de tiempo: los datos están ordenados { data-lamina="Lámina 1" }

<!-- sem14/clase17.tex · lámina 1 -->

-   Las series de tiempo tienen una diferencia grande con los datos de corte transversal: los datos están ordenados.

-   Esto genera varias particularidades que hace que haya que tener **CUIDADO** a la hora de estimar esos modelos por MCO e interpretarlos como causales.

</div>

<div class="econ-lamina" markdown>

#### El modelo lineal clásico-supuestos: Dependencia de los errores { data-lamina="Lámina 2" }

<!-- sem14/clase17.tex · lámina 2 -->

-   El teorema de Gauss-Markov especifica que MCO es MELI cuando:

    -   Linealidad de los parámetros

    -   Muestreo aleatorio

    -   Colinealidad imperfecta

    -   Media condicional cero $E[u|X]=0$

    -   Homoscedasticidad

-   Pero, ¿qué pasa si se viola el segundo supuesto? ¿Qué pasa si las observaciones no son iid? ¿Si no son independientes? Violación de muestreo aleatorio.

-   Esta clase vamos a ver qué implicaciones tiene esto en nuestras estimaciones por MCO y cómo se puede detectar.

-   Nos vamos a enfocar en series de tiempo.

</div>

<div class="econ-lamina" markdown>

#### Observaciones no independientes - errores correlacionados { data-lamina="Lámina 3" }

<!-- sem14/clase17.tex · lámina 3 -->

-   Efecto de no tener observaciones iid: errores correlacionados

-   Errores correlacionados: el término de error de una observación está correlacionado con el término de error de otra

    -   $COV(u_i, u_j) \neq 0 \quad \forall i \neq j$

-   Dependiendo de la estructura de los datos esta dependencia tendrá distinto nombre e interpretación:

    -   Series de tiempo: hablamos de autocorrelación serial

        -   El error que cometemos al explicar la relación entre desempleo e inflación en 2017 estará relacionado con el error que cometemos explicando esta relación en 2018 $Cov(u_t, u_{t-1}) \neq 0$.

    -   Sección cruzada: hablamos de correlación espacial

        -   El error que cometemos explicando el resultado de un niño en una clase está relacionado con el error que cometemos explicando el resultado de otro niño de esa misma clase (efecto del maestro).

    -   Panel: Pueden ocurrir ambas, típicamente pensamos que los errores de la misma observación en el tiempo están correlacionados: $Cov(u_{it}, u_{it-1}) \neq 0$

</div>

<div class="econ-lamina" markdown>

#### Dependencia de los errores y autocorrelación serial { data-lamina="Lámina 4" }

<!-- sem14/clase17.tex · lámina 4 -->

-   Bajo los supuestos clásicos MCO:

    $$
    \Sigma = E(UU') =
    \begin{pmatrix}
    \sigma^2 & 0 & 0 & \cdots & 0 \\
    0 & \sigma^2 & 0 & \cdots & 0 \\
    0 & 0 & \sigma^2 & \cdots & 0 \\
    \vdots & \vdots & \vdots & \ddots & \vdots \\
    0 & 0 & 0 & \cdots & \sigma^2
    \end{pmatrix}
    $$

-   Con heteroscedasticidad y sin dependencia:

    $$
    \Sigma = E(UU') =
    \begin{pmatrix}
    \sigma^2_1 & 0 & 0 & \cdots & 0 \\
    0 & \sigma^2_2 & 0 & \cdots & 0 \\
    0 & 0 & \sigma^2_3 & \cdots & 0 \\
    \vdots & \vdots & \vdots & \ddots & \vdots \\
    0 & 0 & 0 & \cdots & \sigma^2_T
    \end{pmatrix}
    $$

-   Con homoscedasticidad y dependencia de los errores:

    $$
    \Sigma = E(UU') =
    \begin{pmatrix}
    \sigma^2 & \sigma^2 \rho_{1,2} & \sigma^2 \rho_{1,3} & \cdots & \sigma^2 \rho_{1,T} \\
    \sigma^2 \rho_{2,1} & \sigma^2 & \sigma^2 \rho_{2,3} & \cdots & \sigma^2 \rho_{2,T} \\
    \sigma^2 \rho_{3,1} & \sigma^2 \rho_{3,2} & \sigma^2 & \cdots & \sigma^2 \rho_{3,T} \\
    \vdots & \vdots & \vdots & \ddots & \vdots \\
    \sigma^2 \rho_{T,1} & \sigma^2 \rho_{T,2} & \sigma^2 \rho_{T,3} & \cdots & \sigma^2
    \end{pmatrix}
    $$

</div>

<div class="econ-lamina" markdown>

#### ¿Qué problema nos trae? { data-lamina="Lámina 5" }

<!-- sem14/clase17.tex · lámina 5 -->

-   La correlación de los errores nos trae un problema a la hora de estimar la varianza.

-   La estimación puntual por MCO NO se ve afectada: el estimador sigue siendo insesgado.

-   Repasamos: ¿Cuál es el problema de estimar la varianza con sesgo?

    -   Errores estándar no válidos $\rightarrow$ Pruebas t no válidas.

    -   ¿Cómo sabemos entonces con certeza si nuestra estimación es estadísticamente cero o no?

-   Vamos a tener un problema de **EFICIENCIA** (precisión) pero **NO DE SESGO** de los estimadores.

</div>

<div class="econ-practica" id="practica-2">
<p class="econ-practica-t"><span>✍️ Practica · Tema 2</span></p>
<div class="econ-quiz">
<p class="econ-quiz-q">En series de tiempo, ¿qué supuesto de Gauss-Markov se viola cuando Cov(uₜ, uₜ₋₁) ≠ 0?</p>
<div class="econ-quiz-opts">
<button class="econ-quiz-opt" data-correct>El de muestreo aleatorio (observaciones independientes).</button>
<button class="econ-quiz-opt" data-why="Ese supuesto se refiere a las x, no a los errores.">El de colinealidad imperfecta.</button>
<button class="econ-quiz-opt" data-why="El modelo puede seguir siendo lineal.">El de linealidad en los parámetros.</button>
</div>
<p class="econ-quiz-fb">✅ Láminas 2 y 3.</p>
</div>
<div class="econ-quiz">
<p class="econ-quiz-q">Con errores autocorrelacionados (y x exógenas), ¿qué le pasa a β̂ de MCO?</p>
<div class="econ-quiz-opts">
<button class="econ-quiz-opt" data-correct>Sigue insesgado, pero sus errores estándar usuales no son válidos.</button>
<button class="econ-quiz-opt" data-why="La lámina 5 dice explícitamente que no hay sesgo.">Queda sesgado.</button>
<button class="econ-quiz-opt" data-why="Los errores estándar usuales están sesgados.">Nada: los tests t siguen siendo válidos.</button>
</div>
<p class="econ-quiz-fb">✅ Lámina 5: problema de eficiencia, no de sesgo.</p>
</div>
<div class="econ-quiz">
<p class="econ-quiz-q">Con homocedasticidad y dependencia, ¿cómo es la matriz Σ = E(UU′)?</p>
<div class="econ-quiz-opts">
<button class="econ-quiz-opt" data-correct>Tiene σ² en la diagonal y términos σ²ρᵢⱼ fuera de ella.</button>
<button class="econ-quiz-opt" data-why="Ese es el caso clásico, sin dependencia.">Es diagonal con σ² constante.</button>
<button class="econ-quiz-opt" data-why="Ese es el caso con heterocedasticidad y sin dependencia.">Es diagonal con σ²ᵢ distintos.</button>
</div>
<p class="econ-quiz-fb">✅ Lámina 4.</p>
</div>
</div>

<div class="econ-r" markdown>

<p class="econ-r-t">🧪 Practica en R · Residuos que se arrastran</p>

Simula una regresión con error AR(1) y mira cómo los residuos consecutivos se parecen.

```r
set.seed(42)
T <- 200
e <- rnorm(T); u <- numeric(T)
for (t in 2:T) u[t] <- 0.8 * u[t - 1] + e[t]     # error AR(1): Cov(u_t, u_t-1) ≠ 0
x <- cumsum(rnorm(T, sd = 0.3))
y <- 2 + 1 * x + u
m <- lm(y ~ x)
res <- resid(m)
plot(res, type = "l", main = "Residuos en el tiempo", ylab = "residuo"); abline(h = 0, lty = 2)
cor(res[-1], res[-T])                            # correlación entre residuos consecutivos
```

**🎯 Reto:** cambia `0.8` por `0` en el error. ¿Qué pasa con la correlación entre residuos consecutivos?
{: .econ-r-reto }

</div>

### Errores robustos HAC de Newey-West { #tema-3 .econ-tema data-num="3" data-laminas="Parte 2 · láminas 6–7" data-toc-label="Tema 3 · Newey-West" }

<p class="econ-tema-q">¿Cómo hacemos inferencia válida con autocorrelación?</p>

<div class="econ-lamina" markdown>

#### Estimación por MCO con errores robustos a la autocorrelación { data-lamina="Lámina 6" }

<!-- sem14/clase17.tex · lámina 6 -->

-   Al igual que con la heteroscedasticidad, podemos estimar por MCO y obtener errores robustos a la autocorrelación.

-   **Newey** y **West** proponen una forma de estimar los errores robusta a la autocorrelación y la heteroscedasticidad.

-   Llamamos a estos errores **HAC**, robustos a la heterocedasticidad y autocorrelación.

</div>

<div class="econ-lamina" markdown>

#### Errores Robustos de Newey y West { data-lamina="Lámina 7" }

<!-- sem14/clase17.tex · lámina 7 -->

-   La metodología de Newey y West permite obtener errores estándar robustos en presencia de:

    -   **Heterocedasticidad** (varianza no constante)

    -   **Autocorrelación** (errores correlacionados en el tiempo de orden q)

-   Es una extensión del estimador "sandwich":

    $$
    \widehat{\text{Var}}(\hat{\beta}) = (X'X)^{-1} \hat{\Omega} (X'X)^{-1}
    $$

-   $\hat{\Omega}$ es una estimación robusta de la matriz de varianzas-covarianzas de los errores, para obtenerla se estima el modelo por MCO y se obtienen los residuos $\hat{\epsilon}_t$.

-   Considera pesos aplicados a cada rezago, que disminuyen linealmente. Estos pesos reducen la importancia de correlaciones lejanas, haciendo que el estimador sea más estable.

</div>

<div class="econ-practica" id="practica-3">
<p class="econ-practica-t"><span>✍️ Practica · Tema 3</span></p>
<div class="econ-quiz">
<p class="econ-quiz-q">¿A qué son robustos los errores HAC de Newey-West?</p>
<div class="econ-quiz-opts">
<button class="econ-quiz-opt" data-correct>A la heterocedasticidad y a la autocorrelación.</button>
<button class="econ-quiz-opt" data-why="Esos son los errores de White.">Solo a la heterocedasticidad.</button>
<button class="econ-quiz-opt" data-why="La multicolinealidad no se corrige con errores robustos.">A la multicolinealidad.</button>
</div>
<p class="econ-quiz-fb">✅ Lámina 6.</p>
</div>
<div class="econ-quiz">
<p class="econ-quiz-q">En Newey-West, ¿qué hacen los pesos que disminuyen linealmente con el rezago?</p>
<div class="econ-quiz-opts">
<button class="econ-quiz-opt" data-correct>Dan menos importancia a las correlaciones lejanas, para que el estimador sea más estable.</button>
<button class="econ-quiz-opt" data-why="Los datos no cambian: solo cambia la varianza estimada.">Eliminan la autocorrelación de los datos.</button>
<button class="econ-quiz-opt" data-why="β̂ sigue siendo el de MCO.">Cambian los coeficientes β̂.</button>
</div>
<p class="econ-quiz-fb">✅ Lámina 7.</p>
</div>
</div>

<div class="econ-r" markdown>

<p class="econ-r-t">🧪 Practica en R · Newey-West con matrices</p>

Calcula los errores estándar usuales y los HAC de Newey-West con la fórmula sándwich.

```r
set.seed(43)
T <- 300
ar1 <- function(rho) { z <- numeric(T); e <- rnorm(T); for (t in 2:T) z[t] <- rho * z[t - 1] + e[t]; z }
x <- ar1(0.8); u <- ar1(0.8)
y <- 1 + 0.5 * x + u
m <- lm(y ~ x)
X <- model.matrix(m); uh <- resid(m); XtXi <- solve(t(X) %*% X)

# Newey-West con L rezagos y pesos de Bartlett w_l = 1 − l/(L + 1) (lámina 7)
L <- 6
S <- t(X * uh) %*% (X * uh)
for (l in 1:L) {
  w  <- 1 - l / (L + 1)
  G  <- t(X[(l + 1):T, ] * uh[(l + 1):T]) %*% (X[1:(T - l), ] * uh[1:(T - l)])
  S  <- S + w * (G + t(G))
}
V_hac   <- XtXi %*% S %*% XtXi
V_usual <- sum(uh^2) / (T - 2) * XtXi
cbind(se_usual = sqrt(diag(V_usual)), se_HAC = sqrt(diag(V_hac)))
```

**🎯 Reto:** cambia los dos `ar1(0.8)` por `ar1(0)`. ¿Se parecen ahora ambos errores estándar?
{: .econ-r-reto }

</div>

## Introducción a las series de tiempo { .econ-parte data-eyebrow="Parte 3 · Cátedra" data-toc-label="Parte 3 · Introducción a las series de tiempo" }

<p class="econ-source">📄 Diapositivas: <code>sem14/clase18.tex</code> · 13 láminas</p>

### Series de tiempo: componentes y procesos estocásticos { #tema-4 .econ-tema data-num="4" data-laminas="Parte 3 · láminas 1–8" data-toc-label="Tema 4 · Componentes y procesos" }

<p class="econ-tema-q">¿Qué tiene de especial una serie de tiempo?</p>

<div class="econ-lamina" markdown>

#### ¿Qué es una Serie de Tiempo? { data-lamina="Lámina 1" }

<!-- sem14/clase18.tex · lámina 1 -->

Una **serie de tiempo** es un conjunto de observaciones cuantitativas ordenadas cronológicamente:

$$
Y_1, Y_2, ..., Y_T
$$

donde $Y_t$ es el valor observado en el instante $t$.

Las series de tiempo pueden presentar:

-   Tendencia

-   Ciclos

-   Estacionalidad

-   Aleatoriedad

</div>

<div class="econ-lamina" markdown>

#### Tipos de Modelos { data-lamina="Lámina 2" }

<!-- sem14/clase18.tex · lámina 2 -->

**Modelos deterministas**

Métodos simples de extrapolación sin considerar aleatoriedad. Ejemplo: promedio móvil.

**Modelos estocásticos**

Describen procesos aleatorios subyacentes usando variables aleatorias y distribuciones.

</div>

<div class="econ-lamina" markdown>

#### Componentes Clásicos de una Serie { data-lamina="Lámina 3" }

<!-- sem14/clase18.tex · lámina 3 -->

-   Tendencia ($T$): evolución a largo plazo.

-   Ciclo ($C$): fluctuaciones de largo plazo no periódicas.

-   Estacionalidad ($E$): variaciones periódicas de corto plazo.

-   Aleatoriedad ($A$): componente residual, ruido.

**Modelos comunes:**

-   Aditivo: $Y(t) = T(t) + C(t) + E(t) + A(t)$

-   Multiplicativo: $Y(t) = T(t) \cdot C(t) \cdot E(t) \cdot A(t)$

</div>

<div class="econ-lamina" markdown>

#### Componentes { data-lamina="Lámina 4" }

<!-- sem14/clase18.tex · lámina 4 -->

![Componentes](../images/slides/sem14_images_descomposicion_serie.png){ .econ-slide-img }

</div>

<div class="econ-lamina" markdown>

#### Ejemplo: Ventas Mensuales de Helados { data-lamina="Lámina 5" }

<!-- sem14/clase18.tex · lámina 5 -->

-   **Tendencia (T)**: crecimiento anual de las ventas por aumento poblacional.

-   **Ciclo (C)**: caídas temporales por recesiones o eventos globales.

-   **Estacionalidad (E)**: ventas más altas en verano, más bajas en invierno.

-   **Aleatoriedad (A)**: variaciones impredecibles (semanas muy calurosas fuera de temporada, cortes eléctricos, etc.).

![Ejemplo: Ventas Mensuales de Helados](../images/slides/sem14_images_venta_helado.png){ .econ-slide-img }

</div>

<div class="econ-lamina" markdown>

#### Proceso Estocástico { data-lamina="Láminas 6–7" }

<!-- sem14/clase18.tex · lámina 6 -->

-   Una serie de tiempo es una realización de un proceso estocástico: $\{Y_t\}$

-   Un proceso estocástico es una colección de variables aleatorias indexadas por el tiempo.

    $$
    \{ Y_t : t \in T \}
    $$

    donde $T$ es el conjunto de tiempos (por ejemplo, $T = \{1, 2, 3, \dots\}$ para datos discretos).

    Cada $Y_t$ es una variable aleatoria definida sobre un mismo espacio de probabilidad $(\Omega, \mathcal{F}, P)$, con una función de probabilidad conjunta que describe su comportamiento a lo largo del tiempo.

-   Permite modelar la evolución temporal de fenómenos como precios, rendimientos, consumo, producción, etc.

<!-- sem14/clase18.tex · lámina 7 -->

-   $\Omega$: representa el **espacio muestral**, es decir, el conjunto de todos los escenarios posibles del mundo (todas las trayectorias que podrían ocurrir).

-   $\mathcal{F}$: es la **σ-álgebra** (sigma-álgebra), el conjunto de subconjuntos de $\Omega$ sobre los cuales se pueden definir eventos o sucesos medibles (por ejemplo: "el PIB sube tres trimestres seguidos").

-   $P$: es la **medida de probabilidad**, que asigna a cada evento $A \in \mathcal{F}$ una probabilidad $P(A) \in [0,1]$; en otras palabras, son las reglas del azar que gobiernan el proceso estocástico.

Así, cada variable $Y_t$ es una función que asocia a cada escenario posible $\omega \in \Omega$ un valor real $Y_t(\omega)$, y la colección completa $\{Y_t\}$ describe la evolución de esa variable a lo largo del tiempo.

</div>

<div class="econ-lamina" markdown>

#### Ejemplo { data-lamina="Lámina 8" }

<!-- sem14/clase18.tex · lámina 8 -->

-   Imaginemos que $Y_t$ representa el **Producto Interno Bruto (PIB)** real trimestral de un país.

-   El *proceso estocástico* $\{ Y_t : t \in T \}$ describe todas las posibles trayectorias que el PIB podría seguir en distintos mundos posibles, es decir, bajo diferentes realizaciones del azar $\omega \in \Omega$.

-   La *serie de tiempo observada* corresponde a la trayectoria particular que efectivamente ocurrió en nuestro mundo.

-   En otras palabras, observamos una secuencia concreta de valores:

    $$
    y_t = Y_t(\omega_0), \quad t = 1, 2, \dots, T,
    $$

    para una realización específica $\omega_0 \in \Omega$.

</div>

<div class="econ-practica" id="practica-4">
<p class="econ-practica-t"><span>✍️ Practica · Tema 4</span></p>
<div class="econ-quiz">
<p class="econ-quiz-q">Las ventas de helado suben cada verano y bajan cada invierno. ¿Qué componente es?</p>
<div class="econ-quiz-opts">
<button class="econ-quiz-opt" data-correct>Estacionalidad.</button>
<button class="econ-quiz-opt" data-why="La tendencia es la evolución de largo plazo.">Tendencia.</button>
<button class="econ-quiz-opt" data-why="El ciclo son fluctuaciones de largo plazo no periódicas.">Ciclo.</button>
</div>
<p class="econ-quiz-fb">✅ Lámina 5.</p>
</div>
<div class="econ-quiz">
<p class="econ-quiz-q">¿Qué es la serie de tiempo observada respecto del proceso estocástico?</p>
<div class="econ-quiz-opts">
<button class="econ-quiz-opt" data-correct>Una realización: la trayectoria que efectivamente ocurrió.</button>
<button class="econ-quiz-opt" data-why="El proceso incluye todas las trayectorias posibles.">El proceso completo.</button>
<button class="econ-quiz-opt" data-why="Se observa una sola trayectoria, no un promedio.">El promedio de todas las trayectorias.</button>
</div>
<p class="econ-quiz-fb">✅ Láminas 6 a 8.</p>
</div>
</div>

<div class="econ-r" markdown>

<p class="econ-r-t">🧪 Practica en R · Descomponer una serie</p>

Simula ventas mensuales con tendencia y estacionalidad, y descomponlas con `decompose()`.

```r
set.seed(44)
meses <- 1:96                                     # 8 años de datos mensuales
tendencia <- 100 + 0.8 * meses
estacion  <- 15 * sin(2 * pi * meses / 12)        # más ventas en verano
ventas <- ts(tendencia + estacion + rnorm(96, sd = 4), start = c(2018, 1), frequency = 12)
plot(decompose(ventas))                           # modelo aditivo: Y = T + E + A
```

**🎯 Reto:** cambia `0.8 * meses` por `0 * meses`. ¿Qué cambia en el panel de la tendencia?
{: .econ-r-reto }

</div>

### Estacionariedad, ruido blanco, AR y MA { #tema-5 .econ-tema data-num="5" data-laminas="Parte 3 · láminas 9–13" data-toc-label="Tema 5 · Estacionariedad, AR y MA" }

<p class="econ-tema-q">¿Cómo describimos la dependencia de una serie consigo misma?</p>

<div class="econ-lamina" markdown>

#### Estacionariedad y Autocorrelación { data-lamina="Lámina 9" }

<!-- sem14/clase18.tex · lámina 9 -->

-   Un proceso $\{X_t\}$ es **estacionario** (débilmente o de segundo orden) si:

    -   Esperanza constante: $\mathbb{E}[X_t] = \mu$

    -   Varianza constante: $Var(X_t) = \sigma^2 < \infty$

    -   Covarianza depende solo del rezago: $\gamma(h) = Cov(X_t, X_{t+h})$

-   La **función de autocorrelación** es:

    $$
    \rho(h) = \frac{\gamma(h)}{\gamma(0)} = \frac{\text{Cov}(X_t, X_{t+h})}{\text{Var}(X_t)}
    $$

-   En procesos estacionarios: $\rho(h)$ depende solo del rezago $h$, no del tiempo $t$.

</div>

<div class="econ-lamina" markdown>

#### Ruido Blanco { data-lamina="Lámina 10" }

<!-- sem14/clase18.tex · lámina 10 -->

-   Es un proceso estocástico $\{\varepsilon_t\}$ con:

    -   Media cero: $\mathbb{E}[\varepsilon_t] = 0$

    -   Varianza constante: $Var(\varepsilon_t) = \sigma^2$

    -   No autocorrelación: $Cov(\varepsilon_t, \varepsilon_{t+h}) = 0$ si $h \neq 0$

-   Es la base para construir modelos más complejos.

</div>

<div class="econ-lamina" markdown>

#### Modelo Autorregresivo AR(p) { data-lamina="Lámina 11" }

<!-- sem14/clase18.tex · lámina 11 -->

-   Un modelo AR(p) se basa en los valores pasados de la serie:

    $$
    Y_t = \phi_1 Y_{t-1} + \cdots + \phi_p Y_{t-p} + \varepsilon_t
    $$

    Donde $\varepsilon_t$ es un ruido blanco.

-   Ejemplo AR(1):

    $$
    Y_t = \phi Y_{t-1} + \varepsilon_t
    $$

</div>

<div class="econ-lamina" markdown>

#### Modelo de Media Móvil MA(q) { data-lamina="Lámina 12" }

<!-- sem14/clase18.tex · lámina 12 -->

-   El modelo MA(q) usa errores pasados:

    $$
    Y_t = \varepsilon_t + \theta_1 \varepsilon_{t-1} + \cdots + \theta_q \varepsilon_{t-q}
    $$

-   Ejemplo MA(1):

    $$
    Y_t = \varepsilon_t + \theta \varepsilon_{t-1}
    $$

-   Donde $\varepsilon_t$ es un ruido blanco.

</div>

<div class="econ-lamina" markdown>

#### Correlograma { data-lamina="Lámina 13" }

<!-- sem14/clase18.tex · lámina 13 -->

![Correlograma](../images/slides/sem14_images_correlograma1.png){ .econ-slide-img }

</div>

<div class="econ-practica" id="practica-5">
<p class="econ-practica-t"><span>✍️ Practica · Tema 5</span></p>
<div class="econ-quiz">
<p class="econ-quiz-q">¿Qué condiciones definen un proceso débilmente estacionario?</p>
<div class="econ-quiz-opts">
<button class="econ-quiz-opt" data-correct>Media y varianza constantes, y covarianzas que dependen solo del rezago.</button>
<button class="econ-quiz-opt" data-why="Un ruido blanco es estacionario.">Que la serie no tenga ruido.</button>
<button class="econ-quiz-opt" data-why="Una serie con tendencia no tiene media constante.">Que la serie crezca a tasa constante.</button>
</div>
<p class="econ-quiz-fb">✅ Lámina 9.</p>
</div>
<div class="econ-quiz">
<p class="econ-quiz-q">En un modelo MA(1), Yₜ = εₜ + θεₜ₋₁, ¿de qué depende Yₜ?</p>
<div class="econ-quiz-opts">
<button class="econ-quiz-opt" data-correct>Del error actual y del error del período anterior.</button>
<button class="econ-quiz-opt" data-why="Ese es un modelo AR(1).">De Yₜ₋₁.</button>
<button class="econ-quiz-opt" data-why="Eso sería un ruido blanco.">Solo de εₜ.</button>
</div>
<p class="econ-quiz-fb">✅ Lámina 12.</p>
</div>
<div class="econ-quiz">
<p class="econ-quiz-q">¿Qué muestra un correlograma?</p>
<div class="econ-quiz-opts">
<button class="econ-quiz-opt" data-correct>La autocorrelación ρ(h) para cada rezago h.</button>
<button class="econ-quiz-opt" data-why="Eso es el gráfico de la serie.">La serie en el tiempo.</button>
<button class="econ-quiz-opt" data-why="Es la correlación de la serie consigo misma.">La correlación entre dos series distintas.</button>
</div>
<p class="econ-quiz-fb">✅ Láminas 9 y 13.</p>
</div>
</div>

<div class="econ-r" markdown>

<p class="econ-r-t">🧪 Practica en R · Ruido blanco, AR(1) y MA(1)</p>

Simula los tres procesos y compara sus correlogramas.

```r
set.seed(45)
T  <- 300
rb <- rnorm(T)                                     # ruido blanco
ar <- as.numeric(filter(rb, 0.8, method = "recursive"))  # AR(1): Y_t = 0.8 Y_t-1 + e_t
ma <- rb + 0.8 * c(0, rb[-T])                      # MA(1): Y_t = e_t + 0.8 e_t-1
op <- par(mfrow = c(3, 2), mar = c(3, 3, 2, 1))
plot(rb, type = "l", main = "Ruido blanco"); acf(rb, main = "")
plot(ar, type = "l", main = "AR(1), phi = 0.8"); acf(ar, main = "")
plot(ma, type = "l", main = "MA(1), theta = 0.8"); acf(ma, main = "")
par(op)
```

**🎯 Reto:** cambia `0.8` por `0.98` en el AR(1). ¿Cómo cambia su correlograma?
{: .econ-r-reto }

</div>

---

!!! abstract "🧠 Ideas clave"
    - Con **multicolinealidad** alta, MCO sigue insesgado, pero los errores estándar crecen y los coeficientes se vuelven inestables. Se detecta con la matriz de correlación y el **VIF**, $1/(1-R_j^2)$.
    - Con **errores correlacionados**, MCO sigue insesgado, pero los errores estándar usuales (y los tests t) no son válidos.
    - Los errores **HAC de Newey-West** son robustos a la heterocedasticidad y a la autocorrelación: $(X'X)^{-1}\hat{\Omega}(X'X)^{-1}$.
    - Una serie de tiempo es una realización de un proceso estocástico. Es **estacionaria** si su media, su varianza y sus autocovarianzas no dependen de $t$.

## ✅ Autoevaluación

<div class="econ-quiz">
<p class="econ-quiz-q">Dos regresores tienen correlación 0.98. Sus coeficientes no son significativos por separado, pero el F conjunto rechaza. ¿Qué ocurre?</p>
<div class="econ-quiz-opts">
<button class="econ-quiz-opt" data-correct>Multicolinealidad: el par importa, pero los datos no permiten separar el efecto de cada uno.</button>
<button class="econ-quiz-opt" data-why="El F conjunto dice lo contrario.">Ninguna de las dos variables explica y.</button>
<button class="econ-quiz-opt" data-why="La multicolinealidad no produce sesgo.">MCO está sesgado.</button>
</div>
<p class="econ-quiz-fb">✅ Parte 1, láminas 3 y 5.</p>
</div>

<div class="econ-quiz">
<p class="econ-quiz-q">En una regresión de series de tiempo, los residuos consecutivos tienen correlación 0.7. ¿Qué haces?</p>
<div class="econ-quiz-opts">
<button class="econ-quiz-opt" data-correct>Reportar errores estándar HAC de Newey-West.</button>
<button class="econ-quiz-opt" data-why="β̂ sí, pero los errores estándar usuales no son válidos.">Nada: β̂ es insesgado.</button>
<button class="econ-quiz-opt" data-why="White corrige solo la heterocedasticidad.">Usar errores de White.</button>
</div>
<p class="econ-quiz-fb">✅ Parte 2, láminas 6 y 7.</p>
</div>

<div class="econ-quiz">
<p class="econ-quiz-q">Una serie tiene media creciente en el tiempo. ¿Es estacionaria?</p>
<div class="econ-quiz-opts">
<button class="econ-quiz-opt" data-correct>No: su esperanza no es constante.</button>
<button class="econ-quiz-opt" data-why="Se requieren ambas condiciones, y también la de las covarianzas.">Sí, si su varianza es constante.</button>
<button class="econ-quiz-opt" data-why="Un AR(1) es estacionario solo si |φ| &lt; 1 y no tiene tendencia.">Sí, si es un AR(1).</button>
</div>
<p class="econ-quiz-fb">✅ Parte 3, lámina 9.</p>
</div>

## 📚 Para la próxima clase

- **Wooldridge**, capítulos 10 y 12 (series de tiempo y correlación serial).
- Próxima clase: **[Clase 14 · Raíz unitaria, tendencias y test de Dickey-Fuller](clase14.md)**.
