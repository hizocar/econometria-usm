---
hide:
  - toc
---

# 📝 Control 2 · Clases 6 y 7

Control de 30 minutos y 100 puntos sobre formas funcionales, interacciones e inferencia con el test $t$. Puedes ver la hoja tal como se entregó o activar la pauta de corrección.
{.ev-intro}

<div class="ev-papel" markdown>

<div class="ev-hoja" markdown>

<div class="ev-enc"><span>ICS-294 Econometría</span><span class="ev-enc-der"><span class="ev-solo-pauta">Pauta de corrección · </span>Control Clases 6 y 7</span></div>

<div class="ev-titulo">
<p class="ev-t1">Universidad Técnica Federico Santa María</p>
<p>Departamento de Industrias · Ingeniería Comercial</p>
<p class="ev-t2">ICS-294 Econometría — Control</p>
<p class="ev-tpauta ev-solo-pauta">PAUTA DE CORRECCIÓN</p>
<p>Primer Trimestre 2027</p>
<p>Profesores: Sebastián Azócar · Iván Canales</p>
</div>

<div class="ev-caja ev-solo-enunciado" markdown>
**Instrucciones.** Puntaje total: **100 puntos**. Duración del control: 30 minutos.
</div>

<div class="ev-caja ev-solo-pauta" markdown>
**Uso de esta pauta.** El enunciado aparece en negro. En <span style="color:rgb(0,70,160)">**azul**</span> se desarrolla la respuesta esperada y en <span style="color:rgb(170,40,40)">**rojo**</span> la distribución de puntaje. Puntaje total: **100 puntos** (escala de 0 a 100). Duración del control: 30 minutos.

**Criterios generales:**

- Una respuesta correcta sin desarrollo ni justificación obtiene a lo más el 25% del puntaje del ítem.
- *Arrastre de error*: si un ítem usa un resultado erróneo de un ítem anterior, pero el procedimiento es correcto, se asigna el puntaje completo del procedimiento.
- Errores aritméticos menores que no cambian la conclusión: descontar 1 punto.
- Las interpretaciones deben incluir unidades, el sentido (aumento/disminución) y la cláusula *ceteris paribus*. Si falta esta última, descontar 1 punto por ítem (no acumulable dentro del ítem).
</div>

<div class="ev-nombre ev-solo-enunciado">Nombre: <span></span> Rol: <span class="ev-corto"></span></div>

## Pregunta 1 <span class="ev-pts">(40 puntos)</span>

Con datos de $n=526$ trabajadores se estimó por MCO:

$$
\widehat{\log(\text{salario})} = 1.20 + 0.075\,\text{educ} + 0.040\,\text{exper} - 0.0008\,\text{exper}^2 + 0.002\,(\text{educ}\cdot\text{exper})
$$

donde *salario* está en dólares por hora, y *educ* y *exper* en años.

### a) (10 pts)

Obtenga una expresión para el efecto parcial de un año más de experiencia sobre el salario y calcúlelo, en porcentaje, para un trabajador con 12 años de educación y 10 años de experiencia.

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Respuesta esperada</p>

Como la variable dependiente está en logaritmo, el efecto parcial de *exper* se lee como cambio porcentual aproximado (×100). Derivando respecto de *exper*:

$$
\frac{\partial\, \widehat{\log(\text{salario})}}{\partial\, \text{exper}} = 0.040 - 2(0.0008)\,\text{exper} + 0.002\,\text{educ} = 0.040 - 0.0016\,\text{exper} + 0.002\,\text{educ}.
$$

El efecto depende de **dos** variables: del nivel de experiencia (por el término cuadrático) y del nivel de educación (por la interacción).

Evaluando en educ $=12$ y exper $=10$:

$$
0.040 - 0.0016(10) + 0.002(12) = 0.040 - 0.016 + 0.024 = 0.048.
$$

**Interpretación:** para un trabajador con 12 años de educación y 10 de experiencia, un año adicional de experiencia se asocia, en promedio, con un salario aproximadamente $100\times0.048 = 4.8\%$ mayor, manteniendo constante la educación.

<div class="ev-criterios" markdown>
Criterios de corrección:

- 5 pts: expresión correcta del efecto parcial. Debe incluir los tres términos (lineal, $2\hat\beta_3\,\text{exper}$ y $\hat\beta_4\,\text{educ}$).
    - Omite el término de la interacción: 3 pts.
    - Olvida el factor 2 del término cuadrático: 3 pts.
    - Omite ambos: 1 pt.
- 3 pts: cálculo numérico correcto (0.048).
- 2 pts: interpretación en porcentaje. Si lo interpreta como “0.048 dólares”, 0 pts en este criterio.
</div>
</div>

### b) (10 pts)

Para un trabajador con 12 años de educación, ¿a partir de cuántos años de experiencia un año adicional se asocia con un *menor* salario? ¿Cómo cambia ese umbral si el trabajador tiene más educación? Explique la intuición.

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Respuesta esperada</p>

El efecto parcial cambia de signo cuando se anula:

$$
0.040 - 0.0016\,\text{exper} + 0.002(12) = 0 \;\Longrightarrow\; 0.064 = 0.0016\,\text{exper} \;\Longrightarrow\; \text{exper}^* = \frac{0.064}{0.0016} = 40 \text{ años}.
$$

A partir de 40 años de experiencia, un año adicional se asocia con un salario **menor** (el perfil salario–experiencia es una parábola cóncava, pues $\hat\beta_{\text{exper}^2}<0$).

En general, para cualquier nivel de educación:

$$
\text{exper}^*(\text{educ}) = \frac{0.040 + 0.002\,\text{educ}}{0.0016} = 25 + 1.25\,\text{educ}.
$$

El umbral es **creciente** en la educación: cada año adicional de educación retrasa el máximo en 1.25 años de experiencia. Por ejemplo, con educ $=16$, $\text{exper}^*=45$ años.

**Intuición:** como el coeficiente de la interacción es positivo, la experiencia y la educación son complementarias. La experiencia “rinde” más y durante más tiempo para los trabajadores más educados.

*(Nota: un umbral de 40 años está cerca del límite de una vida laboral; un buen estudiante puede comentarlo, pero no es exigible.)*

<div class="ev-criterios" markdown>
Criterios de corrección:

- 5 pts: plantea efecto parcial $=0$ y obtiene 40 años.
    - Usa la fórmula $|\hat\beta_1/(2\hat\beta_2)| = 25$, ignorando la interacción: 2 pts.
- 3 pts: muestra que el umbral aumenta con la educación, con la expresión general o con un ejemplo numérico.
- 2 pts: intuición que relaciona el resultado con el signo positivo de la interacción (complementariedad).
</div>
</div>

### c) (10 pts)

Calcule el retorno de un año adicional de educación para un trabajador con 5 y con 20 años de experiencia. Para el caso de 20 años, compare la aproximación con el cambio porcentual exacto (use $e^{0.115}\approx 1.122$) y comente cuándo es válida la aproximación.

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Respuesta esperada</p>

El efecto parcial de la educación es:

$$
\frac{\partial\, \widehat{\log(\text{salario})}}{\partial\, \text{educ}} = 0.075 + 0.002\,\text{exper}.
$$

- exper $=5$: $0.075 + 0.010 = 0.085 \;\Rightarrow\;$ un año más de educación se asocia con un salario $\approx 8.5\%$ mayor.
- exper $=20$: $0.075 + 0.040 = 0.115 \;\Rightarrow\;$ un año más de educación se asocia con un salario $\approx 11.5\%$ mayor.

**Cambio exacto** (exper $=20$). Como $\Delta\log(\text{salario}) = 0.115$:

$$
\frac{\text{salario}_1}{\text{salario}_0} = e^{0.115} \approx 1.122 \;\Longrightarrow\; \%\Delta\,\text{salario} = 100\,(e^{0.115}-1) \approx 12.2\%.
$$

La aproximación (11.5%) subestima el cambio exacto (12.2%) en aproximadamente 0.7 puntos porcentuales.

**¿Cuándo es válida?** La aproximación usa $\log(1+x)\approx x$, que viene de la serie de Taylor en torno a $x=0$. Por eso es buena cuando el cambio $\beta\,\Delta x$ es pequeño (en la práctica, bajo 0.1). Con efectos mayores, el error crece y conviene usar la fórmula exacta $100(e^{\beta\Delta x}-1)$. Con exper $=5$ el error es menor: el cambio exacto es $\approx 8.9\%$, frente al 8.5% aproximado.

<div class="ev-criterios" markdown>
Criterios de corrección:

- 3 pts: retorno con exper $=5$ (8.5%).
- 3 pts: retorno con exper $=20$ (11.5%).
- 2 pts: cálculo del cambio exacto ($\approx 12.2\%$).
- 2 pts: explica que la aproximación es buena solo para cambios pequeños, mencionando Taylor o $\log(1+x)\approx x$.
- Si ignora la interacción y responde 7.5% en ambos casos: máximo 3 pts en los dos primeros criterios.
</div>
</div>

### d) (10 pts)

Un ayudante reestima el modelo midiendo la experiencia en *meses* ($\text{exper}_m = 12\cdot\text{exper}$) y el salario en *pesos* ($\text{salario}_{clp}=1000\cdot\text{salario}$). Indique cómo cambian cada uno de los cinco coeficientes estimados, los estadísticos $t$ y el $R^2$. Justifique.

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Respuesta esperada</p>

**Cambio en $y$.** Como la variable dependiente está en logaritmo:

$$
\log(\text{salario}_{clp}) = \log(1000) + \log(\text{salario}) \approx 6.91 + \log(\text{salario}).
$$

Multiplicar $y$ por una constante solo desplaza $\log(y)$ en una constante. Por lo tanto, **solo cambia el intercepto**, y no las pendientes.

**Cambio en exper.** Sustituyendo $\text{exper} = \text{exper}_m/12$ en el modelo:

$$
0.040\,\frac{\text{exper}_m}{12} - 0.0008\,\frac{\text{exper}_m^2}{144} + 0.002\,\text{educ}\cdot\frac{\text{exper}_m}{12}.
$$

| Coeficiente | Original | Nuevo | Razón |
|:--|:--:|:--:|:--|
| Intercepto | 1.20 | $\approx 8.11$ | $+\log(1000)$ |
| educ | 0.075 | 0.075 | sin cambio |
| exper | 0.040 | $\approx 0.00333$ | $\div 12$ |
| exper$^2$ | $-0.0008$ | $\approx -0.0000056$ | $\div 144 = \div 12^2$ |
| educ$\cdot$exper | 0.002 | $\approx 0.000167$ | $\div 12$ |

**Estadísticos $t$ y $R^2$.** Los errores estándar se reescalan en la misma proporción que cada coeficiente. Por eso los estadísticos $t$ de las pendientes no cambian: se preserva la significancia. Los valores ajustados de $\log(y)$ solo se desplazan en una constante y los residuos no cambian, así que $SSR$, $SST$ y $R^2$ tampoco cambian.

*(El $t$ del intercepto sí cambia, porque su numerador se desplaza en 6.91 y su error estándar no. No es exigible.)*

<div class="ev-criterios" markdown>
Criterios de corrección:

- 2 pts: el intercepto aumenta en $\log(1000)\approx 6.91$ y las pendientes no cambian por el reescalamiento de $y$.
    - Si dice que todos los coeficientes se multiplican por 1000 (error típico: confundir con el modelo en niveles): 0 pts en este criterio.
- 5 pts: cambios en los coeficientes asociados a exper.
    - 2 pts: exper, $\div 12$.
    - 2 pts: exper$^2$, $\div 144$.
    - 1 pt: interacción, $\div 12$.
- 3 pts: los estadísticos $t$ y el $R^2$ no cambian, con justificación.
</div>
</div>

<div class="ev-pie">1</div>
</div>

<div class="ev-hoja" markdown>

<div class="ev-enc"><span>ICS-294 Econometría</span><span class="ev-enc-der"><span class="ev-solo-pauta">Pauta de corrección · </span>Control Clases 6 y 7</span></div>

## Pregunta 2 <span class="ev-pts">(40 puntos)</span>

Una cadena de retail estima, con datos de $n=46$ tiendas, la relación entre sus ventas mensuales (en millones de pesos), el gasto en publicidad local (en millones de pesos) y el precio promedio de su canasta (en miles de pesos):

$$
\log(\text{ventas}) = \beta_0 + \beta_1 \log(\text{publicidad}) + \beta_2\,\text{precio} + u
$$

| | Coeficiente | Error estándar |
|:--|:--:|:--:|
| Constante | 3.410 | 0.520 |
| $\log(\text{publicidad})$ | 0.180 | 0.072 |
| precio | $-0.045$ | 0.030 |

Valores críticos de una $t$ con 43 grados de libertad: $P(T>c)=0.10 \Rightarrow c=1.302$; $P(T>c)=0.05 \Rightarrow c=1.681$; $P(T>c)=0.025 \Rightarrow c=2.017$; $P(T>c)=0.005 \Rightarrow c=2.695$.

### a) (8 pts)

Interprete $\hat\beta_1$ y $\hat\beta_2$ en términos económicos.

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Respuesta esperada</p>

**$\hat\beta_1 = 0.180$ (modelo log-log: elasticidad).** Un aumento de 1% en el gasto en publicidad se asocia, en promedio, con un aumento de 0.18% en las ventas, manteniendo constante el precio. Equivalentemente, un aumento de 10% en publicidad se asocia con ventas 1.8% mayores. Como $0<\hat\beta_1<1$, las ventas son *inelásticas* a la publicidad: hay rendimientos decrecientes.

**$\hat\beta_2 = -0.045$ (modelo log-nivel: semielasticidad).** Un aumento de \$1.000 (una unidad, pues el precio está en miles de pesos) en el precio promedio de la canasta se asocia, en promedio, con ventas aproximadamente $100\times0.045 = 4.5\%$ menores, manteniendo constante la publicidad.

<div class="ev-criterios" markdown>
Criterios de corrección:

- 4 pts: $\hat\beta_1$. Identifica la elasticidad (2 pts) y da la interpretación correcta en % (2 pts).
- 4 pts: $\hat\beta_2$. Identifica la semielasticidad (2 pts) y da la interpretación en % por cada \$1.000 (2 pts).
    - Si interpreta $\hat\beta_2$ como “0.045 millones menos de ventas”: 0 pts en la interpretación.
    - Si interpreta $\hat\beta_1$ como “un millón más de publicidad aumenta las ventas en 0.18”: 0 pts en la interpretación.
- Descontar 1 pt por ítem si omite *ceteris paribus*.
</div>
</div>

### b) (10 pts)

Determine si la publicidad es estadísticamente significativa al 5% y al 1% (dos colas). A partir de esto, acote el valor-p del test. Explique cómo puede ser que $\hat\beta_2$ no sea significativo a pesar de tener el signo esperado.

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Respuesta esperada</p>

**Hipótesis:** $H_0: \beta_1 = 0$ vs. $H_1: \beta_1 \neq 0$.

**Grados de libertad:** $n-k-1 = 46-2-1 = 43$.

**Estadístico:**

$$
t_{\hat\beta_1} = \frac{0.180 - 0}{0.072} = 2.50.
$$

**Decisión:**

- Al 5% (dos colas), el valor crítico es $t_{0.025,43} = 2.017$. Como $|2.50| > 2.017$, se **rechaza** $H_0$: la publicidad es significativa al 5%.
- Al 1% (dos colas), el valor crítico es $t_{0.005,43}=2.695$. Como $|2.50| < 2.695$, **no se rechaza** $H_0$ al 1%.

**Valor-p:** es el menor nivel de significancia al que se rechaza $H_0$. Se rechaza al 5% pero no al 1%, por lo tanto $0.01 < \text{valor-p} < 0.05$. El valor exacto es $\approx 0.016$ (no exigible).

**Sobre $\hat\beta_2$:** $t_{\hat\beta_2} = -0.045/0.030 = -1.50$, y $|{-1.50}| < 2.017$, así que no es significativo al 5%. El signo negativo es el esperado (ley de demanda), pero el coeficiente se estima con poca **precisión**: su error estándar es grande respecto a su magnitud, lo que puede deberse a una muestra pequeña ($n=46$), a poca variación del precio entre tiendas o a correlación con la publicidad. No ser significativo **no** significa que el efecto sea cero, sino que los datos no entregan evidencia suficiente para distinguirlo de cero.

<div class="ev-criterios" markdown>
Criterios de corrección:

- 3 pts: grados de libertad (43) y estadístico $t=2.50$. Si usa $n-k=44$ o $n-1=45$, descontar 1 pt.
- 4 pts: decisiones correctas al 5% (2 pts) y al 1% (1 pt), y cota $0.01<\text{valor-p}<0.05$ (1 pt).
- 3 pts: calcula $t=-1.5$ para $\hat\beta_2$ (1 pt) y explica que la imprecisión, y no un efecto cero, explica la falta de significancia (2 pts).
    - Si concluye “el precio no afecta las ventas”: máximo 1 pt en este criterio.
</div>
</div>

### c) (12 pts)

El gerente de marketing sostiene que “un aumento de 10% en publicidad aumenta las ventas en *al menos* 3%”. Plantee las hipótesis nula y alternativa que permitirían *refutar* la afirmación del gerente, calcule el estadístico y concluya al 5% y al 10%.

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Respuesta esperada</p>

**Traducción de la afirmación:** un 10% más de publicidad con al menos un 3% más de ventas equivale a una elasticidad $\beta_1 \geq 0.30$.

**Hipótesis:** para refutar al gerente, su afirmación debe quedar en la nula y la alternativa debe ser lo que se quiere demostrar:

$$
H_0: \beta_1 = 0.30 \;(\text{o } \beta_1\geq 0.30) \qquad \text{vs.} \qquad H_1: \beta_1 < 0.30.
$$

Es un **test de una cola (cola izquierda)**.

**Estadístico:**

$$
t = \frac{\hat\beta_1 - 0.30}{\text{s.e.}(\hat\beta_1)} = \frac{0.180 - 0.30}{0.072} = \frac{-0.120}{0.072} = -1.667.
$$

Con 43 gl, solo valores muy negativos de $t$ son evidencia contra $H_0$.

**Decisión al 5%:** el valor crítico de cola izquierda es $-t_{0.05,43} = -1.681$. Como $-1.667 > -1.681$, el estadístico **no** cae en la zona de rechazo y **no se rechaza** $H_0$. Al 5%, los datos no permiten refutar al gerente.

**Decisión al 10%:** el valor crítico es $-t_{0.10,43} = -1.302$. Como $-1.667 < -1.302$, **se rechaza** $H_0$. Al 10%, hay evidencia de que la elasticidad es menor que 0.30, es decir, de que el gerente sobreestima el efecto.

**Conclusión:** la evidencia contra la afirmación del gerente es débil. El valor-p de una cola está entre 5% y 10% (exacto $\approx 0.051$), así que el resultado está en el límite.

<div class="ev-criterios" markdown>
Criterios de corrección:

- 3 pts: hipótesis correctamente orientadas, con $H_1: \beta_1<0.30$.
    - Si invierte las hipótesis ($H_1:\beta_1>0.30$): 1 pt.
    - Si traduce la afirmación como $\beta_1 \ge 3$ o $\beta_1\ge 0.03$: 0 pts en este criterio; corregir el resto por arrastre.
- 3 pts: estadístico $t=-1.667$. Si usa $a_j=0$ en vez de 0.30: 0 pts.
- 3 pts: decisión al 5% con el valor crítico de una cola (1.681).
- 3 pts: decisión al 10% con el valor crítico de una cola (1.302).
- Si plantea un test de **dos colas** con críticos 2.017 / 1.681 (y concluye “no se rechaza” en ambos casos): máximo 7 pts en total.
</div>
</div>

### d) (10 pts)

Construya el intervalo de confianza de 95% para $\beta_1$. ¿Contiene el valor 0.30? Explique por qué este intervalo *no* es el adecuado para llegar a la conclusión de (c) al 5% y cuál sería el intervalo coherente con ese test.

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Respuesta esperada</p>

**IC de 95%:**

$$
\hat\beta_1 \pm t_{0.025,43}\cdot \text{s.e.}(\hat\beta_1) = 0.180 \pm 2.017(0.072) = 0.180 \pm 0.145 \;\Longrightarrow\; (0.035\,;\ 0.325).
$$

El intervalo **contiene** 0.30 y **no contiene** 0. Esto es coherente con (b): se rechaza $\beta_1=0$ al 5% en dos colas.

**¿Por qué no sirve para (c)?** Un IC de $(1-\alpha)$ bilateral es equivalente a un test de **dos colas** al nivel $\alpha$: deja $\alpha/2 = 2.5\%$ en cada cola. El test de (c) es de **una cola** al 5%, que concentra todo el 5% en la cola izquierda. Por eso su valor crítico es 1.681 y no 2.017. Usar el IC de 95% equivaldría a hacer el test unilateral al 2.5%.

**Intervalo coherente con (c):** el que usa el valor crítico 1.681. Puede verse como un IC bilateral de 90%:

$$
0.180 \pm 1.681(0.072) = 0.180 \pm 0.121 \;\Longrightarrow\; (0.059\,;\ 0.301).
$$

Para el test de cola izquierda importa el **extremo superior**: la cota superior unilateral de 95% es $\beta_1 \leq 0.301$. Como $0.30$ queda (apenas) dentro, **no se rechaza** $H_0$ al 5%, lo que coincide con (c).

<div class="ev-criterios" markdown>
Criterios de corrección:

- 5 pts: IC 95% correcto (3 pts) y verifica que contiene a 0.30 (2 pts). Si usa 1.96 en vez de 2.017, descontar 1 pt.
- 3 pts: explica que el IC bilateral corresponde a un test de dos colas (2.5% por cola), y que el test de (c) es unilateral.
- 2 pts: construye el intervalo coherente, $(0.059;\ 0.301)$ o la cota $\beta_1\le 0.301$, y lo relaciona con la conclusión de (c).
</div>
</div>

<div class="ev-pie">2</div>
</div>

<div class="ev-hoja" markdown>

<div class="ev-enc"><span>ICS-294 Econometría</span><span class="ev-enc-der"><span class="ev-solo-pauta">Pauta de corrección · </span>Control Clases 6 y 7</span></div>

## Pregunta 3 <span class="ev-pts">(20 puntos)</span>

Comente si cada afirmación es **Verdadera, Falsa o Incierta**. El puntaje depende exclusivamente de la justificación.

<div class="ev-caja ev-solo-pauta" markdown>
<span style="color:rgb(170,40,40)">**Criterio común para los comentes:** identificar V/F/I sin justificación vale 0 pts. La justificación debe usar los conceptos o fórmulas del curso. Si la calificación (V/F/I) es distinta a la de la pauta pero el argumento es correcto y bien fundamentado, se puede asignar hasta el 70% del puntaje.</span>
</div>

### a) (6 pts)

“Gracias al teorema de Gauss-Markov sabemos que el estimador MCO es MELI; por lo tanto, con los supuestos 1 a 5 basta para que $(\hat\beta_j-\beta_j)/\text{s.e.}(\hat\beta_j)$ siga una distribución $t_{n-k-1}$ en cualquier tamaño de muestra.”

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Respuesta esperada</p>

**FALSO.**

- El teorema de Gauss-Markov (supuestos 1 a 5) garantiza que MCO es *insesgado* y de *mínima varianza* entre los estimadores lineales insesgados (MELI). Habla de la esperanza y la varianza de $\hat\beta_j$, no de su **distribución**.
- Para hacer inferencia exacta en muestras finitas se necesita el **supuesto 6**: $u\mid X \sim N(0,\sigma^2)$ (modelo lineal clásico). Con él, $\hat\beta_j\mid X \sim N\!\left(\beta_j,\text{Var}(\hat\beta_j)\right)$ y $\dfrac{\hat\beta_j-\beta_j}{\text{sd}(\hat\beta_j)}\sim N(0,1)$.
- Al reemplazar la varianza desconocida $\sigma^2$ por su estimador $\hat\sigma^2$ (es decir, sd por s.e.), el estadístico pasa a distribuirse $t_{n-k-1}$.
- Sin normalidad, el resultado vale solo *aproximadamente* en muestras grandes, por el teorema del límite central y la teoría asintótica. No vale “en cualquier tamaño de muestra”.

<div class="ev-criterios" markdown>
Criterios de corrección:

- 2 pts: identifica que Gauss-Markov habla de insesgamiento y varianza mínima, no de la distribución.
- 3 pts: señala que se requiere el supuesto 6 (normalidad de $u$) para obtener la distribución $t$ exacta.
- 1 pt: menciona que sin normalidad el resultado es solo aproximado en muestras grandes, o que la $t$ aparece al estimar $\sigma^2$.
</div>
</div>

### b) (7 pts)

“Un analista obtiene $\hat\beta_j>0$ con un valor-p bilateral de 0.08. Como el coeficiente salió positivo, decide plantear $H_1:\beta_j>0$, obtiene un valor-p de 0.04 y concluye que el efecto es significativo al 5%. Su procedimiento tiene una probabilidad de error tipo I de 5%.”

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Respuesta esperada</p>

**FALSO.**

- El cálculo del valor-p es correcto: si $t>0$, el valor-p de una cola en la dirección del signo es la mitad del bilateral ($0.08/2=0.04$).
- El problema es el **procedimiento**: la cola se eligió *después* de ver el signo de $\hat\beta_j$. Bajo $H_0:\beta_j=0$, el analista rechaza si $t>1.645$ (cuando sale positivo) *o* si $t<-1.645$ (cuando sale negativo, porque habría elegido la otra cola). En la práctica rechaza cuando $|t|>1.645$:
  $P(\text{rechazar}\mid H_0) = P(t>1.645) + P(t<-1.645) \approx 5\% + 5\% = 10\%$.
- La probabilidad real de error tipo I es $\approx$ **10%**, no 5%. Es equivalente a hacer un test de dos colas al 10%, y con ese criterio el valor-p bilateral de 0.08 sí “rechaza”.
- La hipótesis alternativa debe fijarse **antes** de mirar los datos, según la pregunta económica o de negocio.

<div class="ev-criterios" markdown>
Criterios de corrección:

- 2 pts: reconoce que el valor-p unilateral (0.04) está bien calculado, pero que el problema es elegir la cola a posteriori.
- 4 pts: muestra que el error tipo I real es $\approx 10\%$ (o “el doble”), con argumento: rechaza en ambas colas.
- 1 pt: concluye que $H_1$ debe fijarse antes de ver los datos.
- Si responde “Falso” solo porque “0.04 no es menor que 0.05” o algún argumento similar incorrecto: 0 pts.
</div>
</div>

### c) (7 pts)

“Para ser más rigurosos, conviene siempre usar $\alpha=1\%$ en lugar de $5\%$: así disminuye la probabilidad de equivocarse en la decisión.”

<div class="ev-pauta" markdown>
<p class="ev-pauta-t">Respuesta esperada</p>

**FALSO** (también se acepta **INCIERTO** bien justificado).

- Hay dos tipos de error:
    - Error tipo I: $\alpha = P(\text{rechazar } H_0 \mid H_0 \text{ verdadera})$.
    - Error tipo II: $\beta = P(\text{no rechazar } H_0 \mid H_0 \text{ falsa})$.
- Bajar $\alpha$ de 5% a 1% aumenta el valor crítico (por ejemplo, de 1.96 a 2.58 con $n$ grande). La zona de rechazo se achica, así que **baja** la probabilidad de error tipo I.
- Con el mismo $n$, esa zona más chica hace más difícil rechazar una $H_0$ falsa. **Aumenta** la probabilidad de error tipo II y **disminuye el poder** $1-\beta$. No se reduce “la probabilidad de equivocarse” en general: hay un *trade-off* entre ambos errores.
- Qué $\alpha$ conviene depende del costo relativo de cada error en el contexto. Por ejemplo, lanzar una campaña inefectiva (tipo I) versus descartar una campaña que sí funcionaba (tipo II).
- La única forma de reducir ambos errores a la vez es ganar precisión: aumentar $n$ o reducir la varianza del estimador.

<div class="ev-criterios" markdown>
Criterios de corrección:

- 2 pts: bajar $\alpha$ reduce el error tipo I.
- 3 pts: con $n$ fijo, aumenta el error tipo II (disminuye el poder): hay trade-off.
- 2 pts: la elección depende del costo de cada error en el contexto, o reducir ambos requiere aumentar $n$.
</div>
</div>

| **Resumen de puntaje** | **P1** | **P2** | **P3** |
|:--|:--:|:--:|:--:|
| a) | 10 | 8 | 6 |
| b) | 10 | 10 | 7 |
| c) | 10 | 12 | 7 |
| d) | 10 | 10 | — |
| **Total** | **40** | **40** | **20** |

<p style="text-align:center"><strong>Total control: 100 puntos</strong></p>

<div class="ev-pie">3</div>
</div>

</div>
