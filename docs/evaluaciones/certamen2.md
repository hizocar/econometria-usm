---
hide:
  - toc
---

# 📝 Certamen 2 · Econometría ICS-294

Certamen del III Trimestre 2026 (100 minutos, 100 puntos). Puedes ver las hojas tal como se entregaron o activar la pauta. Intenta cada pregunta antes de mirarla.
{.ev-intro}

<div class="ev-papel" markdown>

<div class="ev-hoja" markdown>

<div class="ev-enc"><img src="../../images/logo-usm.png" alt="Universidad Técnica Federico Santa María"><span class="ev-enc-der">Certamen 2 · Econometría ICS-294<br>III Trimestre 2026</span></div>

<div class="ev-titulo">
<p class="ev-t1">Universidad Técnica Federico Santa María</p>
<p>Ingeniería Comercial</p>
<p class="ev-t2">Certamen 2 — Econometría ICS-294</p>
<p class="ev-tpauta ev-solo-pauta">PAUTA DE CORRECCIÓN</p>
<p>III Trimestre 2026 · 100 minutos · 100 puntos</p>
<p>Profesores: Pedro Comte · Nicolás Escobar · Sebastián Azócar · Iván Canales</p>
</div>

<div class="ev-nombre">Nombre: <span></span> Rol: <span class="ev-corto"></span></div>

<div class="ev-caja" markdown>
- Usted dispone de 100 minutos para intentar los 100 puntos del certamen.
- Cuide la presentación y redacción de sus preguntas.
- No puede utilizar celular, computador o tablet, pero sí una calculadora TI.
- Responda cada pregunta en una hoja distinta. No respetar este orden implica que el certamen no será corregido.
</div>

## 1 · Comentes y preguntas cortas <span class="ev-pts">(40 puntos)</span>

Responda solo 4 de las siguientes preguntas; si responde todas, se evaluarán las primeras 4.

### Comente 1 · $R^2$ y $\bar{R}^2$ (10 puntos)

"Con $n = 30$ y $k = 3$ regresores, un modelo tiene $R^2 = 0{,}40$. Al agregar dos regresores más, el $R^2$ sube a
$0{,}42$. Como el ajuste mejoró, el segundo modelo es preferible". Comente.

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Pauta</p>

- **(3 puntos)** Falso. El $R^2 = 1 - SSR/SST$ nunca disminuye al agregar regresores: MCO siempre puede asignarles
  coeficiente cero, por lo que la $SSR$ no puede aumentar. Que el $R^2$ suba no indica que las nuevas variables
  sean relevantes en la población.
- **(4 puntos)** El $\bar{R}^2 = 1 - \dfrac{n-1}{n-k-1}\cdot\dfrac{SSR}{SST}$ penaliza cada regresor adicional:

    $$
    \begin{aligned}
    \bar{R}^2_{(k=3)} &= 1 - \tfrac{29}{26}(0{,}60) \approx 0{,}331, \\
    \bar{R}^2_{(k=5)} &= 1 - \tfrac{29}{24}(0{,}58) \approx 0{,}299.
    \end{aligned}
    $$

- **(3 puntos)** El $\bar{R}^2$ cae: la mejora en el ajuste no compensa la pérdida de grados de libertad, de modo
  que según este criterio se prefiere el primer modelo. Un criterio formal sería contrastar la significancia
  conjunta de los dos regresores agregados.
</div>

### Comente 2 · Multicolinealidad (10 puntos)

"Si $educ$ y $exper$ tienen una correlación muestral de 0,95, el estimador MCO de sus coeficientes deja de ser
insesgado, por lo que conviene eliminar una de ellas del modelo". Comente.

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Pauta</p>

- **(4 puntos)** Falso. El supuesto de identificación solo excluye la colinealidad perfecta. Con correlación alta
  pero no perfecta, y bajo los supuestos 1 a 4, MCO sigue siendo insesgado.
- **(3 puntos)** La multicolinealidad afecta la precisión: $Var(\hat{\beta}_j \mid X) = \dfrac{\sigma^2}{SST_j(1-R_j^2)}$.
  Con $R_j^2 \geq 0{,}95^2 = 0{,}9025$, la varianza se multiplica al menos por $1/(1-0{,}9025) \approx 10{,}3$
  respecto del caso sin correlación: errores estándar grandes y estadísticos $t$ pequeños.
- **(3 puntos)** Eliminar una de las variables, si es relevante ($\beta_j \neq 0$) y está correlacionada con la
  otra, genera sesgo por variable omitida. Se cambia un problema de precisión por uno de sesgo; es preferible
  mantener ambas (o aumentar el tamaño muestral).
</div>

### Comente 3 · Heterocedasticidad (10 puntos)

"Bajo heterocedasticidad MCO sigue siendo insesgado; por lo tanto, los estadísticos $t$ y valores-p que reporta R
siguen siendo válidos". Comente.

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Pauta</p>

- **(3 puntos)** La primera parte es verdadera: el insesgamiento requiere solo los supuestos 1 a 4 (linealidad,
  muestra aleatoria, no colinealidad perfecta y $E[u \mid X] = 0$). La homocedasticidad no participa.
- **(4 puntos)** La conclusión es falsa. La fórmula $Var(\hat{\beta} \mid X) = \sigma^2 (X^\top X)^{-1}$ que usa R
  para los errores estándar requiere el supuesto 5. Bajo heterocedasticidad esos errores estándar son incorrectos,
  el estadístico $t$ ya no sigue una distribución $t$, y los valores-p e intervalos de confianza dejan de ser
  válidos.
- **(3 puntos)** Además, MCO deja de ser MELI (falla Gauss-Markov). La inferencia puede corregirse con errores
  estándar robustos a heterocedasticidad.
</div>

### Comente 4 · Términos cuadráticos (10 puntos)

"En $\widehat{wage} = 3{,}73 + 0{,}298\, exper - 0{,}0061\, exper^2$, como el coeficiente de $exper^2$ es negativo,
para un trabajador con 20 años de experiencia un año adicional ya reduce el salario esperado". Comente.

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Pauta</p>

- **(3 puntos)** Falso. El efecto marginal depende del nivel de experiencia:

    $$
    \begin{aligned}
    \frac{\partial\, \widehat{wage}}{\partial\, exper} &= 0{,}298 - 2(0{,}0061)\, exper \\
    &= 0{,}298 - 0{,}0122\, exper.
    \end{aligned}
    $$

- **(4 puntos)** Con $exper = 20$: $0{,}298 - 0{,}244 = 0{,}054 > 0$; un año adicional todavía aumenta el salario
  esperado en unos 0,05 dólares por hora (el cambio exacto de 20 a 21 años es $0{,}298 - 0{,}0061 \cdot 41 \approx 0{,}048$).
  El máximo se alcanza en $exper^* = 0{,}298/0{,}0122 \approx 24{,}4$ años.
- **(3 puntos)** Un coeficiente negativo en $exper^2$ indica rendimientos decrecientes (concavidad), no un efecto
  negativo: el efecto marginal es positivo pero cada vez menor, y solo se vuelve negativo después de unos 24,4 años
  de experiencia.
</div>

### Comente 5 · Interacciones (10 puntos)

"En

$$
\begin{aligned}
\log(precio) = \beta_0 &+ \beta_1\, m2 + \beta_2\, dorm \\
&+ \beta_3 (m2 \times dorm) + u,
\end{aligned}
$$

con $\hat{\beta}_3 > 0$, un metro cuadrado adicional aumenta el precio en aproximadamente $100 \cdot \hat{\beta}_1\%$ en cualquier departamento".
Comente.

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Pauta</p>

- **(4 puntos)** Falso. Con la interacción, el efecto de un metro cuadrado depende del número de dormitorios:

    $$
    \begin{aligned}
    \frac{\partial \log(precio)}{\partial\, m2} &= \beta_1 + \beta_3\, dorm \\
    \Rightarrow\ \%\Delta precio &\approx 100(\hat{\beta}_1 + \hat{\beta}_3\, dorm)\%.
    \end{aligned}
    $$

- **(3 puntos)** $\hat{\beta}_1$ es el efecto porcentual de un metro cuadrado adicional solo cuando $dorm = 0$, un caso
  sin interés práctico.
- **(3 puntos)** Con $\hat{\beta}_3 > 0$, el efecto porcentual de un metro cuadrado adicional es mayor en
  departamentos con más dormitorios: cada dormitorio adicional lo aumenta en $100 \cdot \hat{\beta}_3$ puntos
  porcentuales. (La aproximación es válida para cambios pequeños; el cambio exacto es
  $100[\exp(\hat{\beta}_1 + \hat{\beta}_3\, dorm) - 1]\%$.)
</div>

### Comente 6 · Propiedades algebraicas de MCO (10 puntos)

"En una regresión estimada por MCO con intercepto, los residuos suman cero; por lo tanto, también suman cero dentro
de cualquier subgrupo de la muestra, por ejemplo, entre los trabajadores de la Región Metropolitana". Comente.

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Pauta</p>

- **(4 puntos)** La primera parte es verdadera. Las condiciones de primer orden de MCO son $X^\top \hat{u} = 0$: los
  residuos son ortogonales a cada columna de $X$. Como la primera columna es de unos (intercepto), se cumple
  $\sum_i \hat{u}_i = 0$; además $\sum_i x_{ij} \hat{u}_i = 0$ para cada regresor incluido.
- **(3 puntos)** La conclusión es falsa. $X^\top \hat{u} = 0$ solo garantiza ortogonalidad con las variables incluidas
  en el modelo. Nada asegura que los residuos sumen cero dentro de un subgrupo: si el modelo subestima
  sistemáticamente los salarios de la Región Metropolitana, sus residuos serán en promedio positivos (y negativos
  en el resto).
- **(3 puntos)** Solo si se incluye como regresor una variable que vale 1 para el subgrupo y 0 en otro caso, la
  condición de primer orden de esa columna implica $\sum_{i \in RM} \hat{u}_i = 0$ y, junto con el intercepto, también
  que los residuos suman cero fuera del subgrupo.
</div>

<div class="ev-pie">1</div>
</div>

<div class="ev-hoja" markdown>

<div class="ev-enc"><img src="../../images/logo-usm.png" alt="Universidad Técnica Federico Santa María"><span class="ev-enc-der">Certamen 2 · Econometría ICS-294<br>III Trimestre 2026</span></div>

## 2 · Ejercicios <span class="ev-pts">(60 puntos)</span>

Conteste los 3 ejercicios.

### Ejercicio 1 · Inferencia sobre un parámetro (20 puntos)

Una cadena de retail estima, con datos de $n = 30$ tiendas, el modelo

$$
\begin{aligned}
\log(ventas_i) = \beta_0 &+ \beta_1\, publicidad_i \\
&+ \beta_2 \log(precio_i) \\
&+ \beta_3\, vendedores_i + u_i,
\end{aligned}
$$

donde $publicidad$ está en millones de \$ y $vendedores$ es el número de vendedores. Suponga que se cumplen los
supuestos del modelo lineal clásico (supuestos 1 a 6).

El informe que recibe usted está incompleto. Para $\beta_1$ solo se reporta el intervalo de confianza al 95%:

$$
IC_{95\%}(\beta_1) = [\, 0{,}012 \,;\, 0{,}068 \,],
$$

y para $\beta_2$ se reporta $\hat{\beta}_2 = -1{,}42$ con $s.e.(\hat{\beta}_2) = 0{,}25$.

Use la siguiente tabla de valores críticos de la distribución $t$ con los grados de libertad que correspondan (área
en la cola derecha):

| gl \\ área en la cola derecha | 0,10 | 0,05 | 0,025 | 0,01 | 0,005 |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 26 | 1,315 | 1,706 | 2,056 | 2,479 | 2,779 |
| 27 | 1,314 | 1,703 | 2,052 | 2,473 | 2,771 |
| 29 | 1,311 | 1,699 | 2,045 | 2,462 | 2,756 |

**(a) (5 puntos)** Recupere $\hat{\beta}_1$ y $s.e.(\hat{\beta}_1)$ a partir del intervalo de confianza. Justifique
los grados de libertad que usa e interprete $\hat{\beta}_1$.

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Pauta (a)</p>

- **(1 punto)** Grados de libertad: $gl = n - k - 1 = 30 - 3 - 1 = 26$, porque hay $k = 3$ regresores más el
  intercepto. El valor crítico de dos colas al 5% es $t_{0{,}025;\,26} = 2{,}056$.
- **(2 puntos)** El IC es simétrico: $\hat{\beta}_1 \pm 2{,}056 \cdot s.e.(\hat{\beta}_1)$. El punto medio es
  $\hat{\beta}_1 = \frac{0{,}012 + 0{,}068}{2} = 0{,}040$ y el semiancho es 0,028, por lo tanto
  $s.e.(\hat{\beta}_1) = \frac{0{,}028}{2{,}056} \approx 0{,}0136$.
- **(2 puntos)** Interpretación (modelo log-nivel): manteniendo constantes el precio y el número de vendedores, un
  millón de \$ adicional en publicidad se asocia con un aumento aproximado de $100 \cdot 0{,}040 = 4\%$ en las
  ventas.
</div>

**(b) (5 puntos)** Un gerente afirma: "Como el intervalo al 95% no contiene el cero, la publicidad es significativa
también al 1%". ¿Es correcto el razonamiento? Haga el test $H_0: \beta_1 = 0$ contra $H_1: \beta_1 \neq 0$ al 1% y
acote el valor-p usando la tabla.

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Pauta (b)</p>

- **(1 punto)** El razonamiento no es válido: el IC al 95% solo es equivalente al test de dos colas al 5%. Que un
  valor quede fuera del IC al 95% no implica que quede fuera del IC al 99%, que es más ancho. La conclusión puede
  ser cierta, pero hay que verificarla.
- **(2 puntos)** Estadístico: $t = \frac{0{,}040 - 0}{0{,}0136} \approx 2{,}94$. Valor crítico al 1% (dos colas):
  $t_{0{,}005;\,26} = 2{,}779$. Como $|t| = 2{,}94 > 2{,}779$, se rechaza $H_0$ al 1%: en este caso la afirmación
  resulta cierta, pero por otra razón. (Alternativa equivalente: el intervalo al 99%, que no contiene el cero.)

    $$
    \begin{aligned}
    IC_{99\%} &= 0{,}040 \pm 2{,}779 \cdot 0{,}0136 \\
    &= [\,0{,}002 \,;\, 0{,}078\,]
    \end{aligned}
    $$

- **(2 puntos)** Valor-p: como $t = 2{,}94 > 2{,}779$, $P(t_{26} > 2{,}94) < 0{,}005$, por lo tanto el valor-p de dos
  colas es $2 \cdot P(t_{26} > 2{,}94) < 0{,}01$. Es el menor nivel de significancia al que se rechaza $H_0$, así que
  se rechaza a cualquier nivel mayor o igual al 1%.
</div>

**(c) (6 puntos)** El área comercial afirma que la demanda es elástica al precio. Un analista reporta:
"$t = -1{,}42/0{,}25 = -5{,}68$, se rechaza $H_0$ con holgura, por lo tanto la demanda es elástica".

1. Explique qué hipótesis contrastó realmente el analista y por qué no responde a la pregunta.
2. Plantee las hipótesis correctas, haga el test al 5% y al 10% y acote el valor-p.

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Pauta (c)</p>

- **(2 puntos)** $\beta_2$ es la elasticidad precio de las ventas (modelo log-log). El analista contrastó
  $H_0: \beta_2 = 0$, es decir, si el precio tiene algún efecto. Rechazar esa hipótesis no dice nada sobre si el
  efecto es mayor que 1 en valor absoluto. "Demanda elástica" significa $\beta_2 < -1$, así que la hipótesis nula
  debe estar en $-1$, no en 0.
- **(2 puntos)** Hipótesis de una cola, donde la afirmación por demostrar va en la alternativa:

    $$
    H_0: \beta_2 = -1 \quad \text{contra} \quad H_1: \beta_2 < -1.
    $$

    Estadístico: $t = \frac{-1{,}42 - (-1)}{0{,}25} = \frac{-0{,}42}{0{,}25} = -1{,}68$.

- **(2 puntos)** Regla: rechazar si $t < -t_{\alpha;\,26}$ (solo cuenta la cola izquierda). Al 5%:
  $-1{,}68 > -1{,}706$, no se rechaza $H_0$. Al 10%: $-1{,}68 < -1{,}315$, se rechaza $H_0$. Por lo tanto
  $0{,}05 < \text{valor-p} < 0{,}10$: la evidencia de demanda elástica es débil, ya que solo es significativa al 10%.
</div>

**(d) (4 puntos)** Un colega concluye: "Como en (c) no se rechazó $H_0$ al 5%, quedó demostrado que la elasticidad es
unitaria ($\beta_2 = -1$)". Comente esta conclusión, construya el intervalo de confianza al 95% para $\beta_2$ y úselo
en su argumento. ¿Qué tipo de error podría estar cometiendo el colega y cómo podría reducirse?

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Pauta (d)</p>

- **(1 punto)** Falso. No rechazar $H_0$ no es aceptarla: solo significa que los datos no entregan evidencia
  suficiente contra ella al nivel elegido.
- **(1 punto)** Intervalo al 95%:

    $$
    \begin{aligned}
    IC_{95\%}(\beta_2) &= -1{,}42 \pm 2{,}056 \cdot 0{,}25 \\
    &= -1{,}42 \pm 0{,}514 \\
    &= [\,-1{,}934 \,;\, -0{,}906\,].
    \end{aligned}
    $$

    El intervalo contiene $-1$, pero también valores claramente elásticos (por ejemplo $-1{,}5$ o $-1{,}9$) y otros
  levemente inelásticos ($-0{,}95$). Los datos son compatibles con muchos valores, no solo con $-1$.
- **(2 puntos)** Si en realidad $\beta_2 < -1$, no rechazar $H_0$ es un error tipo II, cuya probabilidad es $\beta$
  (el poder del test es $1 - \beta$). Con $n = 30$ el error estándar es grande y el poder es bajo. El error tipo II
  se reduce aumentando $n$, ya que al bajar $s.e.(\hat{\beta}_2)$ el test detecta con mayor probabilidad una
  diferencia dada. También se reduce subiendo $\alpha$, a costa de aumentar la probabilidad de error tipo I.
</div>

<div class="ev-pie">2</div>
</div>

<div class="ev-hoja" markdown>

<div class="ev-enc"><img src="../../images/logo-usm.png" alt="Universidad Técnica Federico Santa María"><span class="ev-enc-der">Certamen 2 · Econometría ICS-294<br>III Trimestre 2026</span></div>

### Ejercicio 2 · Forma funcional e inferencia — Anexo de salidas de R (20 puntos)

#### 2.1 Ejercicio aplicado: Regresión lineal múltiple (10 puntos)

Se dispone de cierta información relacionada a 506 áreas del entorno de una ciudad de Estados Unidos. Cada
observación corresponde a un área, no a una vivienda individual. Se estudia la relación entre el precio mediano de
las viviendas y las siguientes características:

| Símbolo | Nombre en R | Definición |
|:---:|:---:|---|
| $x_1$ | `rooms` | Número promedio de habitaciones por vivienda. |
| $x_2$ | `nox` | Concentración de óxidos de nitrógeno, en partes por cien millones. |
| $x_3$ | `dist` | Distancia ponderada a cinco centros de empleo, en unidades de la base. |
| $x_4$ | `stratio` | Razón promedio de alumnos por docente. |
| $x_5$ | `crime` | Delitos cometidos per cápita. |
| $y$ | `price` | Precio mediano de las viviendas del área, en dólares estadounidenses. |

El **Anexo 2.1. Distribución, relaciones bivariadas y resultados de modelamiento** contiene el histograma de $y$,
cinco gráficos de dispersión, la matriz de correlaciones y la salida de una regresión estimada por MCO (M1), que
incluye intercepto. **Responda utilizando exclusivamente esta información; no necesita ejecutar R.** Interprete los
resultados como asociaciones, manteniendo constantes los demás regresores cuando corresponda.

**(a) (4 puntos)** Describa la distribución del precio mediano de las viviendas: forma, asimetría y presencia de
observaciones extremas. Luego, caracterice la dirección e intensidad de su relación bivariada con `rooms`, `nox` y
`stratio`, apoyándose en los gráficos y las correlaciones.

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Pauta 2.1 (a)</p>

- **(1 punto)** El histograma muestra una distribución asimétrica hacia la derecha: la mayor parte de las áreas
  tiene precios medianos relativamente bajos o intermedios y existe una cola hacia precios altos. Se observan
  valores alejados del centro y una acumulación en torno a 50.000 dólares. El gráfico por sí solo no permite afirmar
  que esos datos sean errores.
- **(1 punto)** Habitaciones (`rooms`): asociación positiva y la más intensa de las tres, con $r = 0{,}696$. Las
  áreas con más habitaciones promedio tienden a tener un precio mediano mayor.
- **(1 punto)** Contaminación (`nox`): asociación negativa moderada, $r = -0{,}426$. Las áreas más contaminadas
  tienden a tener precios medianos menores.
- **(1 punto)** Alumnos por docente (`stratio`): asociación negativa moderada, $r = -0{,}503$. Las áreas con más
  alumnos por docente tienden a tener precios medianos menores.

<div class="ev-criterios" markdown>
Criterio de corrección: aceptar descripciones razonables de intensidad respaldadas por los gráficos y las
correlaciones. No exigir umbrales numéricos universales para las categorías débil o moderada.
</div>
</div>

**(b) (6 puntos)** Interprete los coeficientes de `rooms`, `nox` y `stratio` en el modelo completo M1 (ver Anexo 2.1) y
su $R^2$. Comente si el intercepto admite una interpretación económica útil en este contexto.

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Pauta 2.1 (b)</p>

- **(3 puntos: 1 por coeficiente)** En M1, manteniendo constantes los demás regresores (incluidos `dist` y
  `crime`), una unidad adicional de cada variable se asocia con la siguiente diferencia en el precio mediano del
  área:
    - `rooms`: $+6.735{,}50$ dólares por una habitación adicional en el promedio de habitaciones por vivienda.
    - `nox`: $-2.706{,}43$ dólares por una unidad adicional de concentración (una parte por cien millones).
    - `stratio`: $-1.149{,}20$ dólares por un alumno adicional por docente.
- **(2 puntos)** $R^2 = 0{,}63567$: el modelo explica aproximadamente el 63,57% de la variación muestral del precio
  mediano entre áreas, respecto de su media. No es un porcentaje de aciertos de predicción ni una medida de
  causalidad.
- **(1 punto)** El intercepto, 20.871,13 dólares, es el precio ajustado cuando todos los regresores valen cero. Esa
  combinación no representa un área económicamente plausible en este contexto; su utilidad es principalmente
  algebraica.

<div class="ev-criterios" markdown>
Criterio de corrección: cada interpretación de pendiente debe expresar signo, magnitud y unidad, como asociación
parcial.
</div>
</div>

#### 2.2 Interpretación: logaritmos, cuadráticas e interacciones (10 puntos)

Se dispone de cierta información relacionada a 64 ciudades universitarias de Estados Unidos en 1990. Cada
observación corresponde a una ciudad. Se estudia la relación entre las siguientes variables:

| Símbolo | Nombre en R | Definición |
|:---:|:---:|---|
| $y$ | `rent` | Arriendo promedio de la ciudad, medido en dólares estadounidenses. |
| $x$ | `ingreso` | Ingreso per cápita de la ciudad, expresado en miles de dólares estadounidenses. Un aumento de una unidad en esta variable equivale a un aumento de 1.000 dólares en el ingreso per cápita. |

El **anexo 2.2 Resultados de modelamiento** presenta los modelos N1, N2, N3 y N4, estimados por MCO sobre la misma
muestra. Todos incluyen intercepto y `log()` corresponde al logaritmo natural. **En cada inciso, seleccione la salida
que responde directamente a lo solicitado, identifique su forma funcional y justifique su elección.** Interprete los
resultados como asociaciones. Utilice aproximaciones porcentuales cuando corresponda.

**(a) (3 puntos)** A partir de las salidas N1 a N4 del Anexo 2.2, seleccione el modelo que permite expresar **en
dólares** el cambio en el arriendo promedio asociado con un **aumento de 1% en el ingreso per cápita**. En el modelo
seleccionado, interprete el coeficiente estimado que acompaña al ingreso y calcule en cuántos dólares cambia el
arriendo promedio ante ese aumento del ingreso.

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Pauta 2.2 (a)</p>

- **(1 punto)** Corresponde N4, modelo nivel-log:

    $$
    \widehat{rent} = -332{,}760 + 241{,}277 \log(ingreso).
    $$

    El arriendo está en niveles y el ingreso está en logaritmo; permite expresar directamente en dólares la
    asociación con un cambio porcentual del ingreso.

- **(1 punto)** La pendiente es 241,277 dólares por una unidad de cambio en $\log(ingreso)$. Para un incremento
  pequeño del ingreso de $p\%$, la diferencia aproximada en el arriendo es $241{,}277(p/100)$ dólares; la pendiente
  no es una elasticidad.
- **(1 punto)** Para un aumento del 1%:

    $$
    \Delta \widehat{rent} \approx \frac{241{,}277}{100} = 2{,}41277 \text{ dólares}.
    $$

    El arriendo promedio ajustado es aproximadamente 2,41 dólares mayor. También se acepta el cambio exacto del
    ajuste $241{,}277 \log(1{,}01) \approx 2{,}40$ dólares si se explica la diferencia respecto de la aproximación.
</div>

**(b) (3 puntos)** Se desea expresar **en porcentaje** la diferencia en el arriendo promedio asociada con un **aumento
de 1.000 dólares en el ingreso per cápita**. Seleccione el modelo adecuado, interprete su coeficiente de pendiente y
calcule el cambio porcentual aproximado. ¿Su pendiente puede interpretarse directamente como una elasticidad?
Justifique.

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Pauta 2.2 (b)</p>

- **(0,75 puntos)** Corresponde N3, modelo log-nivel:

    $$
    \hat{y} = 5{,}50589238 + 0{,}02195222\, ingreso
    $$

    con $y = \log(rent)$.

    El arriendo está en logaritmo y el ingreso está en niveles.

- **(0,75 puntos)** Como `ingreso` está en miles de dólares, una unidad adicional equivale a 1.000 dólares per
  cápita. La pendiente es el cambio del logaritmo del arriendo ante ese aumento; $100\hat{\beta}$ da su cambio
  porcentual aproximado.
- **(0,75 puntos)** Un aumento de 1.000 dólares implica $\Delta ingreso = 1$, de modo que

    $$
    \begin{aligned}
    \Delta\% arriendo &\approx 100(0{,}02195222)(1) \\
    &= 2{,}195222\%.
    \end{aligned}
    $$

    Se espera un arriendo promedio aproximadamente 2,20% mayor. No se multiplica la pendiente por 1.000, porque el
    regresor ya está expresado en miles de dólares.

- **(0,75 puntos)** La pendiente no es directamente una elasticidad: relaciona un aumento del ingreso en miles de
  dólares con un cambio porcentual aproximado del arriendo. Una elasticidad, en cambio, relaciona el cambio
  porcentual del arriendo con un cambio porcentual del ingreso, como en el modelo log-log.

<div class="ev-criterios" markdown>
Criterio de corrección: el cálculo solicitado es el aproximado, 2,20%. También aceptar
$100[\exp(0{,}02195222) - 1] \approx 2{,}22\%$ si se distingue de la aproximación. No exigir este cálculo
alternativo.
</div>
</div>

**(c) (4 puntos)** Se desea estimar una **elasticidad constante** del arriendo promedio respecto del ingreso per
cápita. Seleccione el modelo adecuado, indique el valor de la elasticidad e interprételo. Calcule el cambio
porcentual aproximado del arriendo asociado con un **aumento de 5% en el ingreso per cápita** e indique si el
arriendo cambia porcentualmente más, menos o en la misma proporción que el ingreso.

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Pauta 2.2 (c)</p>

- **(1 punto)** Corresponde N2, modelo log-log:

    $$
    \hat{y} = 4{,}5452714 + 0{,}4726374 \log(ingreso)
    $$

    con $y = \log(rent)$.

    Ambos lados están en logaritmos y la pendiente representa una elasticidad constante.

- **(1 punto)** La elasticidad estimada es $\hat{\eta} = 0{,}4726374$: un ingreso per cápita 1% mayor se asocia con un
  arriendo promedio aproximadamente 0,473% mayor. No significa un aumento de 47,26%, ni una diferencia de 0,473
  dólares.
- **(1 punto)** Para un aumento del ingreso del 5%:

    $$
    \Delta\% arriendo \approx 0{,}4726374(5) = 2{,}363187\%.
    $$

    El aumento aproximado del arriendo es 2,36%. Para obtener el puntaje completo basta aplicar la relación vista en
    clases: elasticidad estimada por cambio porcentual del ingreso.

- **(1 punto)** Como $0 < \hat{\eta} < 1$, el arriendo cambia porcentualmente menos que el ingreso: ante un ingreso 5%
  mayor, el arriendo es aproximadamente 2,36% mayor. Debe interpretarse la elasticidad respecto del ingreso que
  figura como regresor.
</div>

<div class="ev-pie">3</div>
</div>

<div class="ev-hoja" markdown>

<div class="ev-enc"><img src="../../images/logo-usm.png" alt="Universidad Técnica Federico Santa María"><span class="ev-enc-der">Certamen 2 · Econometría ICS-294<br>III Trimestre 2026</span></div>

### Ejercicio 3 · Causalidad, variable omitida y precisión (20 puntos)

Un investigador desea estudiar la relación entre los años de educación y el salario mensual de los trabajadores,
utilizando información de la base de datos `wage2` de Wooldridge.

| Nombre en R | Definición |
|:---:|---|
| `wage` | Salario mensual en dólares estadounidenses. |
| `educ` | Años de educación formal del trabajador. |
| `IQ` | Puntaje de coeficiente intelectual. |
| `meduc` | Años de educación formal de la madre. |

El Anexo 3 presenta los siguientes modelos estimados por MCO sobre una misma muestra:

$$
\begin{aligned}
\text{P1:}\quad wage_i &= \beta_0 + \beta_1\, educ_i + u_i, \\
\text{P2:}\quad wage_i &= \alpha_0 + \alpha_1\, educ_i + \alpha_2\, IQ_i + v_i, \\
\text{P3:}\quad wage_i &= \gamma_0 + \gamma_1\, educ_i + \gamma_2\, IQ_i \\
&\quad + \gamma_3\, meduc_i + \varepsilon_i.
\end{aligned}
$$

El anexo también contiene tres regresiones auxiliares (A1, A2 y A3).

**(a) (3 puntos)** Compare e interprete los coeficientes estimados de educación en P1 y P2. Explique por qué pueden
diferir al incorporar el coeficiente intelectual como variable de control.

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Pauta (a)</p>

- **(1 punto)** En P1, $\hat{\beta}_1 = 61{,}13$: un año adicional de educación se asocia con un salario mensual
  promedio 61,13 dólares mayor, sin controlar por otras variables.
- **(1 punto)** En P2, $\hat{\alpha}_1 = 42{,}21$: manteniendo constante el coeficiente intelectual, un año adicional
  de educación se asocia con un salario mensual 42,21 dólares mayor.
- **(1 punto)** El coeficiente baja en $61{,}13 - 42{,}21 = 18{,}92$ dólares. P1 atribuye a la educación parte de la
  asociación entre habilidad y salario, porque educación e IQ están positivamente correlacionados (A1).
</div>

**(b) (5 puntos)** Considere P2 como la regresión larga y P1 como la regresión corta, que omite el coeficiente
intelectual. Utilizando la regresión auxiliar A1, determine en qué dirección cambia el coeficiente de educación al
omitir el coeficiente intelectual y verifique numéricamente la relación:

$$
\hat{\beta}_1 = \hat{\alpha}_1 + \hat{\alpha}_2 \hat{\delta}_1,
$$

donde $\hat{\delta}_1$ es la pendiente estimada de la regresión auxiliar:

$$
IQ_i = \delta_0 + \delta_1\, educ_i + r_i.
$$

Interprete económicamente el resultado.

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Pauta (b)</p>

- **(2 puntos)** Signos: $\hat{\alpha}_2 = 5{,}356 > 0$ (P2: más IQ, mayor salario, dada la educación) y
  $\hat{\delta}_1 = 3{,}533 > 0$ (A1: más educación, mayor IQ).
- **(1 punto)** Como $\hat{\alpha}_2 \hat{\delta}_1 > 0$, al omitir el coeficiente intelectual el coeficiente de
  educación aumenta: $\hat{\beta}_1 > \hat{\alpha}_1$. Si P2 cumpliera los supuestos de insesgamiento, esta
  diferencia correspondería a un sesgo positivo de P1.
- **(1 punto)** Verificación numérica:

    $$
    \begin{aligned}
    \hat{\alpha}_1 + \hat{\alpha}_2 \hat{\delta}_1 &= 42{,}211 + 5{,}356 \times 3{,}533 \\
    &= 42{,}211 + 18{,}919 = 61{,}131 = \hat{\beta}_1.
    \end{aligned}
    $$

- **(1 punto)** Interpretación: al omitir la habilidad, el coeficiente de educación aumenta en unos 18,9 dólares
  (cerca de un 45% de $\hat{\alpha}_1$). Los más educados también tienden a tener mayor IQ, que se asocia con
  mayores salarios, y P1 atribuye esa asociación a la educación.
</div>

**(c) (5 puntos)** Compare la precisión del estimador MCO del coeficiente de educación en P2 y P3. Recuerde que, bajo
homocedasticidad:

$$
Var(\hat{\beta}_j \mid X) = \frac{\sigma^2}{SCT_j (1 - R_j^2)},
$$

donde $SCT_j$ es la suma de cuadrados totales del regresor $j$ y $R_j^2$ corresponde al coeficiente de determinación
de su regresión auxiliar sobre los demás regresores.

Utilizando A2 y A3, calcule el cociente entre las varianzas del estimador del coeficiente de educación de P3 y P2
que se debe solo al cambio en $R_j^2$, es decir, manteniendo fijos $\sigma^2$ y $SST_j$. Explique el resultado y
compárelo con los errores estándar reportados.

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Pauta (c)</p>

- **(3 puntos)** $R_j^2$ de educación: en P2 es el $R^2$ de A2, 0,26743; en P3 es el $R^2$ de A3, 0,30914.
  Manteniendo fijos $\sigma^2$ y $SST_{educ}$:

    $$
    \frac{Var(\hat{\gamma}_1 \mid X)}{Var(\hat{\alpha}_1 \mid X)} = \frac{1 - R^2_{A2}}{1 - R^2_{A3}}
    = \frac{0{,}73257}{0{,}69086} \approx 1{,}060.
    $$

    La varianza aumenta cerca de un 6% y el error estándar cerca de un 3% ($\sqrt{1{,}060} \approx 1{,}030$).

- **(1 punto)** Un mayor $R_j^2$ reduce la variabilidad de educación no explicada por los demás regresores,
  $SST_j(1 - R_j^2)$, y con ello la precisión. La educación materna está correlacionada con la educación
  (coeficiente 0,167 en A3).
- **(1 punto)** Errores estándar observados: $7{,}069/6{,}882 \approx 1{,}027$, un aumento de 2,7%, algo menor que el
  3% calculado, porque $\hat{\sigma}$ baja levemente al incluir $meduc$ ($378{,}69 \to 377{,}75$).
</div>

**(d) (4 puntos)** Un investigador sostiene que la educación materna es irrelevante para explicar el salario una vez
que se controla por educación y coeficiente intelectual ($\gamma_3 = 0$), y que por eso incluirla en P3 solo
perjudica la estimación.

Explique qué consecuencias tendría incluir una variable irrelevante sobre el insesgamiento y la precisión de MCO.
Luego, utilizando P3, evalúe al 5% si los datos respaldan la afirmación del investigador.

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Pauta (d)</p>

- **(1 punto)** Si $\gamma_3 = 0$, incluir $meduc$ no genera sesgo: MCO sigue siendo insesgado, porque se mantiene
  $E[\varepsilon \mid X] = 0$.
- **(1 punto)** Sí puede aumentar la varianza de los demás estimadores, al estar $meduc$ correlacionada con
  educación: el error estándar de educación sube de 6,88 a 7,07 (inciso anterior).
- **(2 puntos)** Test $H_0: \gamma_3 = 0$ contra $H_1: \gamma_3 \neq 0$ en P3: $t = 11{,}301/4{,}946 \approx 2{,}29$, con
  valor-p $= 0{,}0226 < 0{,}05$ (equivalentemente, $|t| > 1{,}96$, valor crítico aproximado con 853 grados de
  libertad). Se rechaza $H_0$ al 5%: los datos no respaldan la afirmación del investigador, ya que la educación
  materna aporta información sobre el salario dados la educación y el coeficiente intelectual.
</div>

**(e) (3 puntos)** Un investigador afirma que, al controlar por el coeficiente intelectual y la educación materna, el
coeficiente estimado de educación en P3 necesariamente representa un efecto causal. Evalúe la afirmación y proponga
un diseño de investigación que permita aproximarse a una interpretación causal.

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Pauta (e)</p>

- **(1 punto)** Falso. Incorporar controles no garantiza causalidad.
- **(1 punto)** Pueden existir variables omitidas que incumplan $E(\varepsilon_i \mid educ_i, IQ_i, meduc_i) = 0$.
- **(1 punto)** Una intervención educativa asignada aleatoriamente permitiría identificar su efecto causal bajo
  condiciones apropiadas. Se aceptan otros diseños correctamente fundamentados.
</div>

<div class="ev-pie">4</div>
</div>

<div class="ev-hoja" markdown>

<div class="ev-enc"><img src="../../images/logo-usm.png" alt="Universidad Técnica Federico Santa María"><span class="ev-enc-der">Certamen 2 · Econometría ICS-294<br>III Trimestre 2026</span></div>

## Anexo 2.1 · Distribución, relaciones bivariadas y resultados de modelamiento

![Histograma del precio mediano y gráficos de dispersión del precio con rooms (x1), nox (x2), dist (x3), stratio (x4) y crime (x5)](../images/certamen2-anexo21.png)

**Matriz de correlación**

```text
         rooms    nox   dist stratio  crime  price
rooms    1.000 -0.303  0.205  -0.354 -0.219  0.696
nox     -0.303  1.000 -0.770   0.187  0.421 -0.426
dist     0.205 -0.770  1.000  -0.229 -0.380  0.249
stratio -0.354  0.187 -0.229   1.000  0.289 -0.503
crime   -0.219  0.421 -0.380   0.289  1.000 -0.388
price    0.696 -0.426  0.249  -0.503 -0.388  1.000
```

**M1. Modelo completo en niveles**

```text
lm(price ~ rooms + nox + dist + stratio + crime, data = datos)

Coefficients:
             Estimate Std. Error t value  Pr(>|t|)
(Intercept) 20871.127   5054.599  4.1291 4.267e-05
rooms        6735.498    393.604 17.1124 < 2.2e-16
nox         -2706.433    354.087 -7.6434 1.090e-13
dist        -1026.806    188.108 -5.4586 7.568e-08
stratio     -1149.204    127.429 -9.0184 < 2.2e-16
crime        -153.601     32.929 -4.6646 3.974e-06

Residual standard error: 5586.19832 on 500 degrees of freedom
Multiple R-squared: 0.63567, Adjusted R-squared: 0.63202
```

<div class="ev-pie">5</div>
</div>

<div class="ev-hoja" markdown>

<div class="ev-enc"><img src="../../images/logo-usm.png" alt="Universidad Técnica Federico Santa María"><span class="ev-enc-der">Certamen 2 · Econometría ICS-294<br>III Trimestre 2026</span></div>

## Anexo 2.2 · Resultados de modelamiento

**N1. Modelo 1**

```text
lm(rent ~ ingreso, data = datos)

Coefficients:
             Estimate Std. Error t value   Pr(>|t|)
(Intercept) 148.77644   32.09787 4.63509 1.8853e-05
ingreso      11.58001    1.30837 8.85075 1.3406e-12

Residual standard error: 66.562266 on 62 degrees of freedom
Multiple R-squared: 0.558202, Adjusted R-squared: 0.551077
```

**N2. Modelo 2**

```text
lm(log(rent) ~ log(ingreso), data = datos)

Coefficients:
              Estimate Std. Error  t value   Pr(>|t|)
(Intercept)  4.5452714  0.2496429 18.20709 < 2.22e-16
log(ingreso) 0.4726374  0.0794223  5.95094 1.3473e-07

Residual standard error: 0.161189 on 62 degrees of freedom
Multiple R-squared: 0.363539, Adjusted R-squared: 0.353273
```

**N3. Modelo 3**

```text
lm(log(rent) ~ ingreso, data = datos)

Coefficients:
              Estimate Std. Error t value   Pr(>|t|)
(Intercept) 5.50589238 0.06938913 79.3481 < 2.22e-16
ingreso     0.02195222 0.00282842  7.7613 1.0273e-10

Residual standard error: 0.143894 on 62 degrees of freedom
Multiple R-squared: 0.492792, Adjusted R-squared: 0.484611
```

**N4. Modelo 4**

```text
lm(rent ~ log(ingreso), data = datos)

Coefficients:
             Estimate Std. Error  t value   Pr(>|t|)
(Intercept)  -332.760    121.565 -2.73731  0.0080727
log(ingreso)  241.277     38.675  6.23858 4.3807e-08

Residual standard error: 78.491749 on 62 degrees of freedom
Multiple R-squared: 0.385651, Adjusted R-squared: 0.375742
```

<div class="ev-pie">6</div>
</div>

<div class="ev-hoja" markdown>

<div class="ev-enc"><img src="../../images/logo-usm.png" alt="Universidad Técnica Federico Santa María"><span class="ev-enc-der">Certamen 2 · Econometría ICS-294<br>III Trimestre 2026</span></div>

## Anexo 3 · Resultados de modelamiento

Modelos estimados por MCO sobre la misma muestra de 857 trabajadores de la base `wage2` con información completa de
las cuatro variables.

**P1. Modelo sin control**

```text
lm(wage ~ educ, data = datos)

Coefficients:
             Estimate Std. Error t value   Pr(>|t|)
(Intercept) 140.64618   82.28110  1.7093   0.087751
educ         61.13093    5.98331 10.2169 < 2.22e-16

Residual standard error: 384.6762 on 855 degrees of freedom
Multiple R-squared: 0.10880, Adjusted R-squared: 0.10776
```

**P2. Modelo con control por coeficiente intelectual**

```text
lm(wage ~ educ + IQ, data = datos)

Coefficients:
              Estimate Std. Error t value   Pr(>|t|)
(Intercept) -147.75572   97.48870 -1.5156    0.12999
educ          42.21145    6.88181  6.1338 1.3113e-09
IQ             5.35583    1.00746  5.3162 1.3538e-07

Residual standard error: 378.6864 on 854 degrees of freedom
Multiple R-squared: 0.13735, Adjusted R-squared: 0.13533
```

**P3. Modelo con coeficiente intelectual y educación materna**

```text
lm(wage ~ educ + IQ + meduc, data = datos)

Coefficients:
              Estimate Std. Error t value   Pr(>|t|)
(Intercept) -173.39112   97.89356 -1.7712   0.076881
educ          38.35718    7.06904  5.4261 7.5090e-08
IQ             4.93571    1.02166  4.8311 1.6097e-06
meduc         11.30130    4.94562  2.2851   0.022551

Residual standard error: 377.7538 on 853 degrees of freedom
Multiple R-squared: 0.14260, Adjusted R-squared: 0.13959
```

**A1. Regresión auxiliar: IQ sobre educ**

```text
lm(IQ ~ educ, data = datos)

Coefficients:
            Estimate Std. Error t value   Pr(>|t|)
(Intercept) 53.84819    2.74962 19.5839 < 2.22e-16
educ         3.53250    0.19995 17.6672 < 2.22e-16

Residual standard error: 12.8549 on 855 degrees of freedom
Multiple R-squared: 0.26743, Adjusted R-squared: 0.26658
```

**A2. Regresión auxiliar: educ sobre IQ**

```text
lm(educ ~ IQ, data = datos)

Coefficients:
            Estimate Std. Error t value   Pr(>|t|)
(Intercept)  5.86811    0.44095 13.3078 < 2.22e-16
IQ           0.07571    0.00429 17.6672 < 2.22e-16

Residual standard error: 1.8819 on 855 degrees of freedom
Multiple R-squared: 0.26743, Adjusted R-squared: 0.26658
```

**A3. Regresión auxiliar: educ sobre IQ y meduc**

```text
lm(educ ~ IQ + meduc, data = datos)

Coefficients:
            Estimate Std. Error t value   Pr(>|t|)
(Intercept)  5.15538    0.43981 11.7217 < 2.22e-16
IQ           0.06519    0.00441 14.7696 < 2.22e-16
meduc        0.16693    0.02325  7.1801 1.5152e-12

Residual standard error: 1.8286 on 854 degrees of freedom
Multiple R-squared: 0.30914, Adjusted R-squared: 0.30752
```

<div class="ev-pie">7</div>
</div>

<div class="ev-hoja" markdown>

<div class="ev-enc"><img src="../../images/logo-usm.png" alt="Universidad Técnica Federico Santa María"><span class="ev-enc-der">Certamen 2 · Econometría ICS-294<br>III Trimestre 2026</span></div>

## Formulario

**Estimación por MCO**

$$
\hat{\beta} = (X^\top X)^{-1} X^\top y, \qquad \hat{y} = X\hat{\beta}
$$

$$
\hat{u} = y - \hat{y}, \qquad X^\top \hat{u} = 0
$$

Regresión simple:

$$
\hat{\beta}_1 = \frac{\sum_i (x_i - \bar{x})(y_i - \bar{y})}{\sum_i (x_i - \bar{x})^2}, \qquad
\hat{\beta}_0 = \bar{y} - \hat{\beta}_1 \bar{x}
$$

**Bondad de ajuste** ($n$ observaciones, $k$ regresores más intercepto)

$$
SST = \sum_i (y_i - \bar{y})^2, \qquad SSE = \sum_i (\hat{y}_i - \bar{y})^2
$$

$$
SSR = \sum_i \hat{u}_i^2, \qquad SST = SSE + SSR
$$

$$
R^2 = \frac{SSE}{SST} = 1 - \frac{SSR}{SST}, \qquad \bar{R}^2 = 1 - \frac{n-1}{n-k-1}\cdot\frac{SSR}{SST}
$$

**Varianza del estimador y errores estándar**

$$
\hat{\sigma}^2 = \frac{SSR}{n-k-1}, \qquad Var(\hat{\beta} \mid X) = \sigma^2 (X^\top X)^{-1}
$$

$$
Var(\hat{\beta}_j \mid X) = \frac{\sigma^2}{SST_j (1 - R_j^2)}
$$

$$
s.e.(\hat{\beta}_j) = \frac{\hat{\sigma}}{\sqrt{SST_j (1 - R_j^2)}}
$$

donde $SST_j = \sum_i (x_{ij} - \bar{x}_j)^2$ (también $SCT_j$) y $R_j^2$ es el $R^2$ de la regresión de $x_j$ sobre
los demás regresores.

**Formas funcionales**

| Ecuación | Interpretación de $\beta_1$ |
|---|---|
| $y = \beta_0 + \beta_1 x$ | $\Delta y = \beta_1 \Delta x$ |
| $y = \beta_0 + \beta_1 \log(x)$ | $\Delta y \approx (\beta_1/100)\,\%\Delta x$ |
| $\log(y) = \beta_0 + \beta_1 x$ | $\%\Delta y \approx (100\,\beta_1)\,\Delta x$ |
| $\log(y) = \beta_0 + \beta_1 \log(x)$ | $\%\Delta y \approx \beta_1\,\%\Delta x$ |

**Inferencia sobre un parámetro.** Bajo $H_0: \beta_j = a_j$ y los supuestos 1 a 6:

$$
t = \frac{\hat{\beta}_j - a_j}{s.e.(\hat{\beta}_j)} \sim t_{n-k-1}.
$$

| Alternativa | Se rechaza $H_0$ al nivel $\alpha$ si | Valor-p |
|---|---|---|
| $H_1: \beta_j \neq a_j$ | $\lvert t \rvert > t_{n-k-1,\,\alpha/2}$ | $2\,P(T > \lvert t \rvert)$ |
| $H_1: \beta_j > a_j$ | $t > t_{n-k-1,\,\alpha}$ | $P(T > t)$ |
| $H_1: \beta_j < a_j$ | $t < -t_{n-k-1,\,\alpha}$ | $P(T < t)$ |

Intervalo de confianza: $IC_{1-\alpha}(\beta_j) = \hat{\beta}_j \pm t_{n-k-1,\,\alpha/2} \cdot s.e.(\hat{\beta}_j)$, donde
$t_{gl,\,a}$ deja un área $a$ en la cola derecha.

<div class="ev-pie">8</div>
</div>

</div>
