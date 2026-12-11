# Problemas de desarrollo · Clases 4 a 9

<div class="usm-session-meta">
<span>📘 Material de repaso</span>
<span class="usm-tag-gold">5 problemas · 100 puntos · Pauta paso a paso</span>
</div>

!!! info "Cómo usar esta página"
    Cada problema repasa una clase y se resuelve **a mano, con calculadora**. Los datos son ficticios. Intenta cada parte antes de abrir su pauta, y escribe el desarrollo completo: hipótesis, fórmula,
    reemplazo y una frase de conclusión. Usa $\log(\cdot) = \ln(\cdot)$.

| Problema | Tema | Clase |
|---|---|:---:|
| [1 · Seis plantas](#p1) | MCO con matrices, $\hat{\sigma}^2$ y errores estándar | [4](../clases/clase4.md) y [5](../clases/clase5.md) |
| [2 · Reparto a domicilio](#p2) | Logaritmos y cambio porcentual exacto | [6](../clases/clase6.md) |
| [3 · Nadar 100 metros](#p3) | Leer una salida: $t$, valor-p e intervalos | [7](../clases/clase7.md) |
| [4 · Una panadería](#p4) | Una restricción sobre la suma de dos coeficientes | [8](../clases/clase8.md) |
| [5 · Colmenas](#p5) | Test F: qué hace que se rechace | [9](../clases/clase9.md) |

## 1 · Seis plantas (20 puntos) { #p1 }

En un invernadero se midió la altura $y$ (en cm) de seis plantas, según las horas extra de luz al día ($x_1$) y si
recibieron fertilizante ($x_2 = 1$) o no ($x_2 = 0$):

| Planta | 1 | 2 | 3 | 4 | 5 | 6 |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| $x_1$ | 0 | 1 | 2 | 0 | 1 | 2 |
| $x_2$ | 0 | 0 | 1 | 0 | 1 | 1 |
| $y$ | 7 | 11 | 17 | 15 | 13 | 21 |

Se estima $y = \beta_0 + \beta_1 x_1 + \beta_2 x_2 + u$. Se sabe que

$$
(X^\top X)^{-1} = \frac{1}{12}
\begin{bmatrix} 5 & -3 & 0 \\ -3 & 9 & -12 \\ 0 & -12 & 24 \end{bmatrix}
$$

**a) (6 pts)** Calcula $X^\top y$ y los tres coeficientes $\hat{\beta}$. Interpreta $\hat{\beta}_1$.

??? success "Pauta de a)"
    Los elementos de $X^\top y$ son $\sum y_i = 84$, $\sum x_{1i} y_i = 100$ y $\sum x_{2i} y_i = 51$. Entonces:

    $$
    \begin{aligned}
    12\,\hat{\beta}_0 &= 5(84) - 3(100) = 120 \\
    12\,\hat{\beta}_1 &= -3(84) + 9(100) - 12(51) = 36 \\
    12\,\hat{\beta}_2 &= -12(100) + 24(51) = 24
    \end{aligned}
    $$

    Al dividir por 12, $\hat{\beta} = (10,\ 3,\ 2)^\top$.

    Una hora extra de luz al día se asocia con 3 cm más de altura, manteniendo constante el fertilizante.

    **Criterio:** 2 pts por $X^\top y$; 3 pts por $\hat{\beta}$; 1 pt por la interpretación con *ceteris paribus*.

**b) (5 pts)** Calcula los residuos, la $SSR$ y $\hat{\sigma}^2$. ¿Por qué se divide por 3 y no por 6?

??? success "Pauta de b)"
    Los valores ajustados son $\hat{y} = (10, 13, 18, 10, 15, 18)$ y los residuos $\hat{u} = (-3, -2, -1, 5, -2, 3)$, que
    suman cero. Entonces $SSR = 9 + 4 + 1 + 25 + 4 + 9 = 52$ y

    $$
    \hat{\sigma}^2 = \frac{SSR}{n - k - 1} = \frac{52}{6 - 2 - 1} = 17{,}33
    $$

    Se estimaron tres parámetros, así que quedan $6 - 3 = 3$ grados de libertad. Dividir por $n$ subestimaría
    $\sigma^2$ en promedio.

    **Criterio:** 3 pts por residuos y $SSR$; 2 pts por $\hat{\sigma}^2$ y la explicación.

**c) (4 pts)** Calcula el error estándar de $\hat{\beta}_1$ y de $\hat{\beta}_2$, y la covarianza estimada entre ambos.

??? success "Pauta de c)"
    La matriz de varianzas y covarianzas estimada es $\hat{\sigma}^2 (X^\top X)^{-1}$:

    - $se(\hat{\beta}_1) = \sqrt{17{,}33 \cdot 9/12} = \sqrt{13} = 3{,}61$
    - $se(\hat{\beta}_2) = \sqrt{17{,}33 \cdot 24/12} = \sqrt{34{,}67} = 5{,}89$
    - $\widehat{\text{Cov}}(\hat{\beta}_1, \hat{\beta}_2) = 17{,}33 \cdot (-12/12) = -17{,}33$

    **Error frecuente:** olvidar el factor $1/12$, o informar la varianza como si fuera el error estándar.

**d) (5 pts)** En la muestra, casi todas las plantas con más luz recibieron también fertilizante. Alguien propone repetir
el experimento con seis plantas, probando 0, 1 y 2 horas de luz **con y sin** fertilizante. Para ese diseño, los
elementos de la diagonal de $(X^\top X)^{-1}$ que corresponden a $\hat{\beta}_1$ y $\hat{\beta}_2$ son $1/4$ y $2/3$. Si
$\sigma^2$ es el mismo, ¿cuánto se gana en precisión?

??? success "Pauta de d)"
    Como $\text{Var}(\hat{\beta} \mid X) = \sigma^2 (X^\top X)^{-1}$, se comparan los elementos de la diagonal:

    - $\hat{\beta}_1$: de $9/12 = 0{,}75$ a $0{,}25$. La varianza baja a **un tercio**.
    - $\hat{\beta}_2$: de $24/12 = 2$ a $0{,}667$. También baja a **un tercio**.

    Los errores estándar se dividen por $\sqrt{3} \approx 1{,}73$, **sin agregar ninguna planta**. En el diseño original,
    la luz y el fertilizante se mueven juntos y cuesta separar sus efectos; en el nuevo no están correlacionados.

    **Criterio:** 3 pts por la comparación de varianzas; 2 pts por explicar de dónde viene la ganancia.

## 2 · Reparto a domicilio (20 puntos) { #p2 }

Con 150 entregas se estimó el tiempo de reparto ($min$, en minutos) según la distancia ($km$), los pisos que hay que
subir ($pisos$) y si llovía ($lluvia = 1$). Con $y = \log(min)$:

$$
\begin{aligned}
\hat{y} = {}& 2{,}127 \\
& + 0{,}559\, \log(km) \\
& + 0{,}045\, pisos \\
& + 0{,}231\, lluvia
\end{aligned}
$$

**a) (5 pts)** Interpreta los coeficientes de $\log(km)$ y de $pisos$. ¿Cuál de los dos es una elasticidad?

??? success "Pauta de a)"
    - $\log(km)$: un **1%** más de distancia se asocia con un tiempo de entrega **0,559%** mayor, con pisos y lluvia
      constantes. Es una **elasticidad**, porque las dos variables están en logaritmo.
    - $pisos$: **un piso** más se asocia con un tiempo cerca de **4,5%** mayor ($100 \cdot 0{,}045$), con lo demás
      constante. No es una elasticidad: $pisos$ está en niveles.

**b) (5 pts)** Calcula el efecto de la lluvia y el de subir 5 pisos más, con la aproximación y con el valor exacto.

??? success "Pauta de b)"
    | Cambio | Aproximado | Exacto |
    |---|:---:|:---:|
    | Llueve | $100 \cdot 0{,}231 = 23{,}1\%$ | $100(e^{0{,}231} - 1) = 26{,}0\%$ |
    | 5 pisos más | $100 \cdot 0{,}045 \cdot 5 = 22{,}5\%$ | $100(e^{0{,}225} - 1) = 25{,}2\%$ |

    Un piso tiene un efecto pequeño y la aproximación sirve, pero con 5 pisos el cambio acumulado ya no es pequeño.

**c) (5 pts)** "Si la distancia se duplica, el tiempo de entrega también se duplica." ¿Qué dice el modelo?

??? success "Pauta de c)"
    Duplicar la distancia es un cambio grande (100%), así que no sirve la lectura de 1%. Se usa el modelo directamente:
    $\Delta \log(min) = 0{,}559 \cdot \log(2) = 0{,}387$, es decir, el tiempo se multiplica por
    $e^{0{,}387} = 2^{0{,}559} = 1{,}47$. El tiempo estimado sube cerca de **47%**, no 100%.

    Tiene sentido: hay una parte del tiempo (estacionar, buscar la dirección) que no depende de la distancia.

    **Error frecuente:** responder 55,9%, que sale de aplicar la aproximación a un cambio de 100%.

**d) (5 pts)** Para una entrega hay dos rutas. La segunda es 10% más corta, pero termina en una entrada desde la que hay que
subir 3 pisos más. ¿Cuál es más rápida según el modelo? ¿Cuántos pisos adicionales compensan exactamente esa distancia?

??? success "Pauta de d)"
    Con la aproximación, la segunda ruta cambia el tiempo en

    $$
    \begin{aligned}
    & 0{,}559 \cdot (-10) + 100 \cdot 0{,}045 \cdot 3 \\
    & \quad = -5{,}59 + 13{,}5 = 7{,}9\%
    \end{aligned}
    $$

    Es cerca de **8% más lenta**: conviene la primera. Se compensan cuando $4{,}5 \cdot pisos = 5{,}59$, es decir, con
    $5{,}59/4{,}5 = 1{,}24$ pisos. Con un piso más todavía conviene la ruta corta; con dos, ya no.

    **Criterio:** 3 pts por combinar ambos efectos con sus unidades; 2 pts por el punto de indiferencia.

## 3 · Nadar 100 metros (20 puntos) { #p3 }

Para 64 nadadores se explicó su tiempo en 100 metros ($seg$, en segundos) con los kilómetros que nadan por semana
($km$), su edad ($edad$, en años) y las sesiones de técnica por semana ($tecnica$):

```text
Coefficients:
            Estimate Std. Error t value Pr(>|t|)
(Intercept)  99.5602     4.6755   21.29  < 2e-16 ***
km           -0.6160     0.1147   -5.37  1.3e-06 ***
edad          0.0566     0.1170    0.48   0.6305
tecnica      -2.4375     0.8019   -3.04   0.0035 **

Residual standard error: 5.83 on 60 degrees of freedom
Multiple R-squared:  0.383
```

Valores críticos de $t_{60}$ en dos colas: 1,671 (10%), 2,000 (5%) y 2,660 (1%).

**a) (4 pts)** Explica de dónde salen los 60 grados de libertad y el valor $-3{,}04$ de la fila `tecnica`. ¿Qué hipótesis
se testea con él?

??? success "Pauta de a)"
    $n - k - 1 = 64 - 3 - 1 = 60$. El estadístico es $t = -2{,}4375/0{,}8019 = -3{,}04$, para
    $H_0: \beta_{tecnica} = 0$ contra $H_1: \beta_{tecnica} \neq 0$. Como $|-3{,}04| > 2{,}660$, se rechaza incluso al 1%, lo que
    es coherente con el valor-p de 0,0035.

**b) (5 pts)** Construye el intervalo de confianza de 95% para el coeficiente de $km$ e interprétalo.

??? success "Pauta de b)"
    $-0{,}6160 \pm 2{,}000 \cdot 0{,}1147 = (-0{,}845;\ -0{,}387)$.

    Con 95% de confianza, un kilómetro más por semana se asocia con entre 0,39 y 0,85 segundos **menos** en los 100
    metros, con edad y sesiones de técnica constantes. El 95% se refiere al procedimiento: en el 95% de las muestras, un
    intervalo construido así contiene al verdadero $\beta_{km}$.

**c) (6 pts)** Usa solo el intervalo de b), sin calcular otro estadístico, para decidir al 5% (dos colas) sobre
$H_0: \beta_{km} = -0{,}5$ y sobre $H_0: \beta_{km} = -1$. Explica la regla.

??? success "Pauta de c)"
    El intervalo de 95% contiene todos los valores que **no** se rechazan al 5% en dos colas:

    - $-0{,}5$ está dentro de $(-0{,}845;\ -0{,}387)$: **no se rechaza**.
    - $-1$ está fuera: **se rechaza**.

    **Criterio:** 2 pts por cada decisión; 2 pts por enunciar la equivalencia entre el intervalo y el test.

**d) (5 pts)** Un nadador aumenta 5 km por semana y agrega una sesión de técnica. ¿Cuánto cambia su tiempo estimado? ¿Qué
se necesitaría para leer ese número como el efecto causal de entrenar más?

??? success "Pauta de d)"
    $5 \cdot (-0{,}6160) + 1 \cdot (-2{,}4375) = -5{,}52$ segundos, con la misma edad.

    Para una lectura causal se necesita $E(u \mid X) = 0$. Aquí es discutible: quienes más entrenan pueden tener también
    más talento o más años nadando, que están en $u$ y mejoran el tiempo. En ese caso, parte de los $-5{,}52$ segundos no
    se debería al entrenamiento. Asignar los planes de entrenamiento por sorteo resolvería el problema.

## 4 · Una panadería (20 puntos) { #p4 }

Con 60 días de producción, una panadería estimó los kilos de pan ($pan$) según las horas de horno ($horno$) y los kilos de
harina ($harina$):

$$
\begin{aligned}
\log(pan) = {}& \beta_0 + \beta_1 \log(horno) \\
& + \beta_2 \log(harina) + u
\end{aligned}
$$

Obtuvo $\hat{\beta}_1 = 0{,}42$ y $\hat{\beta}_2 = 0{,}51$, con varianzas estimadas 0,0036 y 0,0049, y covarianza estimada
$-0{,}0030$. Valores críticos de $t_{57}$ al 5%: 2,002 (dos colas) y 1,672 (una cola).

**a) (5 pts)** Si las horas de horno y la harina aumentan 10% a la vez, ¿cuánto aumenta la producción estimada? ¿Qué tendría que
cumplir $\beta_1 + \beta_2$ para que la producción creciera en la misma proporción que los insumos?

??? success "Pauta de a)"
    Ambos coeficientes son elasticidades, así que los efectos se suman: $(0{,}42 + 0{,}51) \cdot 10\% = 9{,}3\%$,
    aproximadamente.

    Para que la producción también crezca 10% se necesita $\beta_1 + \beta_2 = 1$: son los **rendimientos constantes a escala**.

**b) (8 pts)** Testea al 5% la hipótesis de rendimientos constantes a escala contra una alternativa de dos colas.

??? success "Pauta de b)"
    $H_0: \beta_1 + \beta_2 = 1$ contra $H_1: \beta_1 + \beta_2 \neq 1$. Con $\theta = \beta_1 + \beta_2 - 1$, la hipótesis nula es $\theta = 0$:

    $$
    \begin{aligned}
    \hat{\theta} &= 0{,}42 + 0{,}51 - 1 = -0{,}07 \\
    \widehat{\text{Var}}(\hat{\theta}) &= 0{,}0036 + 0{,}0049 + 2(-0{,}0030) \\
    &= 0{,}0025 \\
    t &= \frac{-0{,}07}{\sqrt{0{,}0025}} = \frac{-0{,}07}{0{,}05} = -1{,}40
    \end{aligned}
    $$

    Como $|-1{,}40| < 2{,}002$, **no se rechaza $H_0$**: los datos son compatibles con rendimientos constantes a escala.

    **Criterio:** 2 pts por las hipótesis; 2 pts por $\hat{\theta}$ (restando el 1); 3 pts por la varianza; 1 pt por la decisión.

    **Error frecuente:** restar el término de la covarianza. Es una **suma** de estimadores, así que va con signo $+$ (y aquí
    baja la varianza porque la covarianza es negativa). La constante 1 no aporta varianza.

**c) (3 pts)** El dueño sospecha que los rendimientos son **decrecientes**. Plantea el test de una cola y decide al 5%.

??? success "Pauta de c)"
    $H_0: \beta_1 + \beta_2 = 1$ contra $H_1: \beta_1 + \beta_2 < 1$. Se rechaza si $t < -1{,}672$. Como $-1{,}40$ no es menor que
    $-1{,}672$, **no se rechaza**: la evidencia de rendimientos decrecientes no alcanza al 5%.

**d) (4 pts)** Escribe el modelo que se estimaría si se **impusieran** los rendimientos constantes a escala. ¿Cuántas pendientes
quedan por estimar?

??? success "Pauta de d)"
    Se reemplaza $\beta_2 = 1 - \beta_1$:

    $$
    \begin{aligned}
    \log(pan) = {}& \beta_0 + \beta_1 \log(horno) \\
    & + (1 - \beta_1)\log(harina) + u
    \end{aligned}
    $$

    Al pasar $\log(harina)$ a la izquierda y agrupar:

    $$
    \log\left(\frac{pan}{harina}\right) = \beta_0 + \beta_1 \log\left(\frac{horno}{harina}\right) + u
    $$

    Queda **una** sola pendiente: imponer una restricción ahorra un parámetro. Es el mismo razonamiento del modelo
    restringido de la [Clase 9](../clases/clase9.md).

## 5 · Colmenas (20 puntos) { #p5 }

Con 80 colmenas se explicaron los kilos de miel con 5 variables: hectáreas de flores cercanas, edad de la reina y tres
variables del clima. El modelo completo tiene $R^2 = 0{,}42$; sin las tres variables del clima, el $R^2$ baja a $0{,}36$.

Valores críticos al 5%: $F_{3,74} = 2{,}73$, $F_{3,154} = 2{,}66$ y $F_{5,74} = 2{,}34$.

**a) (6 pts)** Testea al 5% si el clima es relevante para explicar la producción de miel.

??? success "Pauta de a)"
    $H_0$: los tres coeficientes del clima son cero, contra $H_1$: al menos uno es distinto de cero. Hay $j = 3$ restricciones y
    $n - k - 1 = 80 - 5 - 1 = 74$ grados de libertad.

    $$
    \begin{aligned}
    F &= \frac{R^2_{ur} - R^2_r}{1 - R^2_{ur}} \cdot \frac{n-k-1}{j} \\[4pt]
    &= \frac{0{,}42 - 0{,}36}{1 - 0{,}42} \cdot \frac{74}{3} = 2{,}55
    \end{aligned}
    $$

    Como $2{,}55 < 2{,}73$, **no se rechaza $H_0$** al 5%.

    **Criterio:** 2 pts por las hipótesis; 3 pts por el cálculo con los grados de libertad correctos; 1 pt por la decisión.

**b) (5 pts)** Con este modelo completo, ¿cuánto debería bajar el $R^2$ al excluir el clima para que se rechazara $H_0$ al 5%?

??? success "Pauta de b)"
    Se despeja la caída del $R^2$ que iguala el $F$ con su valor crítico:

    $$
    R^2_{ur} - R^2_r = 2{,}73 \cdot \frac{3}{74} \cdot (1 - 0{,}42) = 0{,}064
    $$

    El $R^2$ debería bajar más de 0,064, es decir, quedar por debajo de 0,356. La caída de 0,06 quedó muy cerca del límite.

**c) (5 pts)** Otro estudio, con 160 colmenas, obtiene exactamente los mismos $R^2$. ¿Cambia la conclusión? ¿Por qué, si las
variables explican lo mismo?

??? success "Pauta de c)"
    Ahora $n - k - 1 = 154$:

    $$
    F = \frac{0{,}06}{0{,}58} \cdot \frac{154}{3} = 5{,}31 > 2{,}66
    $$

    **Sí cambia: se rechaza $H_0$.** El $F$ compara la caída del ajuste con lo que se esperaría por azar, y con el doble de datos
    una caída de 0,06 es más difícil de atribuir al azar. La significancia depende de cuánto aportan las variables **y** de
    cuánta información hay.

**d) (4 pts)** En el modelo completo con 80 colmenas, el $t$ de las hectáreas de flores es 6,42. Sin estimar otro modelo, ¿cuánto vale el
$F$ para excluir solo esa variable? ¿Y el $F$ de significancia global?

??? success "Pauta de d)"
    Con **una** restricción, $F = t^2 = 6{,}42^2 = 41{,}2$. Ambos tests llevan siempre a la misma conclusión.

    Para la significancia global, el modelo restringido solo tiene intercepto y su $R^2$ es cero:

    $$
    F = \frac{R^2}{1 - R^2} \cdot \frac{n-k-1}{k} = \frac{0{,}42}{0{,}58} \cdot \frac{74}{5} = 10{,}7
    $$

    Como $10{,}7 > 2{,}34$, el modelo es globalmente significativo.

## ✅ Antes de cerrar

!!! warning "Revisa tu desarrollo"
    - ¿Escribiste $H_0$ y $H_1$ **antes** de calcular?
    - ¿Contaste el intercepto en los grados de libertad, $n - k - 1$?
    - ¿Tomaste la raíz para pasar de la varianza al error estándar?
    - ¿Incluiste la covarianza, con su signo, al combinar dos coeficientes?
    - ¿Tu interpretación dice las **unidades** (o %) y que lo demás se mantiene constante?

Para seguir practicando con corrección inmediata: [Práctica · Primer bloque](../practica/index.md) y
[Práctica · Segundo bloque](../practica/bloque2.md). Con el mismo formato, la
[ayudantía de las Clases 6 y 7](ayudantia-clases6y7.md).
