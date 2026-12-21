# 📊 Trabajo práctico

**ICS-294 Econometría · III Trimestre 2026** · Equipos de **2 personas** · 25% de la nota final

En este trabajo ustedes eligen una **pregunta económica** y una **base de datos propia**, y la responden con un modelo de
regresión lineal múltiple estimado en **R**: desde la descripción de los datos hasta las pruebas de hipótesis y el
diagnóstico de los supuestos. Las entregas se hacen por **Aula**.

!!! warning "📅 Fechas"
    | Etapa | Ponderación | Plazo | Dónde |
    |---|---|---|---|
    | Inscripción del equipo y la base | — | **Domingo 27 de diciembre, 23:59 hrs** | Planilla de inscripción (enlace en Aula) |
    | 1ª entrega | 5% | **Domingo 3 de enero, 23:59 hrs** | Aula |
    | Informe final | 10% | **Domingo 10 de enero, 23:59 hrs** | Aula |
    | Presentación | 10% | **Lunes 11 de enero**, en clases | Sala |

## 1. Inscripción del equipo

1. Formen equipos de **2 personas**.
2. Anoten el equipo en la **planilla de inscripción** (el enlace está en **Aula**): integrantes, correos USM, pregunta de
   investigación, base de datos, fuente (enlace), número de observaciones y variable dependiente.
3. Usen la primera fila libre y **no modifiquen las filas de otros equipos**. El profesor dejará comentarios en la columna
   *Observación docente*; si la base no cumple los requisitos, tendrán que cambiarla antes de la 1ª entrega.

## 2. La base de datos

Cada equipo trabaja con **su propia base**. Debe cumplir con lo siguiente:

- **Corte transversal** (una observación por persona, hogar, empresa, comuna, país, etc., en un mismo período).
- Al menos **100 observaciones** después de limpiar los datos.
- Una **variable dependiente cuantitativa** (no binaria): salario, ingreso, precio, gasto, puntaje, producción, etc.
- Al menos **4 variables explicativas** candidatas, de las cuales al menos **una es binaria** (o se puede construir como
  binaria).
- **Fuente pública y citable**, con un enlace desde donde se pueda descargar.
- No se permiten las bases del paquete `wooldridge` ni otras usadas en clases, ayudantías o evaluaciones del curso.
- Dos equipos no pueden usar la misma base con la misma variable dependiente: si ya está inscrita en la planilla,
  elijan otra.

!!! tip "¿Dónde buscar?"
    - **Chile:** [Encuesta CASEN](https://observatorio.ministeriodesarrollosocial.gob.cl/), [INE](https://www.ine.gob.cl/)
      (Encuesta Nacional de Empleo, Encuesta de Presupuestos Familiares), [datos.gob.cl](https://datos.gob.cl/),
      [Banco Central](https://si3.bcentral.cl/siete), [SINIM](https://datos.sinim.gov.cl/) (datos municipales).
    - **Internacionales:** [Banco Mundial (WDI)](https://databank.worldbank.org/), [OCDE](https://data-explorer.oecd.org/),
      [Our World in Data](https://ourworldindata.org/), [Kaggle](https://www.kaggle.com/datasets),
      [UCI Machine Learning Repository](https://archive.ics.uci.edu/).

    Una base grande (como la CASEN) se puede **acotar** a una región o grupo, siempre que lo expliquen.

## 3. Primera entrega · 5% · domingo 3 de enero, 23:59 hrs

**Qué se sube a Aula** (un solo envío por equipo):

- Un **PDF** de máximo **5 páginas**, nombrado `Equipo<N>_Entrega1.pdf`.
- El **script de R** (`.R`) que produce todas las tablas y gráficos del PDF.
- La **base de datos** (o el enlace de descarga, si es muy pesada).

**Qué debe contener:**

1. **Pregunta y motivación.** Qué quieren explicar y por qué es relevante. La pregunta debe poder responderse con una
   regresión.
2. **Datos.** Fuente, unidad de observación, período, número de observaciones y cómo limpiaron la base (filtros,
   valores perdidos, transformaciones).
3. **Diccionario de variables.** Para cada variable que usarán: nombre, descripción, unidad de medida y tipo
   (continua, discreta o binaria).
4. **Estadística descriptiva.** Media, mediana, desviación estándar, mínimo y máximo de cada variable, en una tabla.
5. **Gráficos y correlaciones.** El histograma de $y$, los gráficos de dispersión de $y$ contra las principales $x$ y la
   matriz de correlaciones. Comenten lo que ven: asimetrías, valores atípicos y relaciones no lineales.
6. **Modelo poblacional e hipótesis.** El modelo que estimarán, escrito como
   $y = \beta_0 + \beta_1 x_1 + \dots + \beta_k x_k + u$, con la forma funcional justificada (niveles, logaritmos,
   términos cuadráticos). Incluyan el **signo esperado** de cada coeficiente, con su argumento económico.

## 4. Informe final · 10% · domingo 10 de enero, 23:59 hrs

**Qué se sube a Aula** (un solo envío por equipo):

- Un **PDF** de máximo **12 páginas** (sin contar los anexos), nombrado `Equipo<N>_InformeFinal.pdf`.
- El **script de R** completo, que debe correr de principio a fin sin errores con la base entregada.
- La **base de datos** (o el enlace).

**Qué debe contener:** lo de la 1ª entrega, corregido según los comentarios recibidos, y además:

1. **Estimación por MCO.** La tabla de resultados del modelo principal y de al menos **una especificación
   alternativa** (por ejemplo, con logaritmos, un término cuadrático, una variable binaria o una interacción). Comparen los modelos
   con el $\bar R^2$ y expliquen cuál prefieren.
2. **Interpretación.** El significado de cada coeficiente en sus unidades (efectos marginales, semielasticidades o
   elasticidades, según la forma funcional) y del $R^2$.
3. **Inferencia.** Un test $t$ para cada coeficiente de interés, con $H_0$, $H_1$, nivel de significancia, valor-p y
   conclusión. También un intervalo de confianza para el coeficiente principal y **al menos un test $F$** de restricciones
   conjuntas, explicando qué hipótesis se pone a prueba.
4. **Supuestos y diagnóstico:**
    - **Exogeneidad.** Qué variables relevantes podrían estar omitidas y hacia dónde sesgarían los coeficientes.
    - **Multicolinealidad.** Las correlaciones entre las $x$ y los VIF.
    - **Heterocedasticidad.** El gráfico de residuos contra valores ajustados y el test de Breusch-Pagan o de White. Si
      hay heterocedasticidad, reporten los errores estándar robustos y comenten si cambian las conclusiones.
    - **Normalidad.** El histograma de los residuos, con un comentario sobre si es necesaria dado el tamaño muestral.
5. **Conclusiones y limitaciones.** La respuesta a la pregunta de investigación y si los resultados se pueden interpretar
   como **causales** o solo como asociaciones, y por qué.

## 5. Presentación · 10% · lunes 11 de enero

- **10 minutos** de presentación y **5 minutos** de preguntas por equipo.
- Presentan **los dos integrantes**. Las preguntas se pueden dirigir a cualquiera de ellos, sobre cualquier parte del
  trabajo, así que ambos deben conocerlo completo.
- Se recomiendan unas 6 a 8 diapositivas: pregunta, datos, modelo, resultados principales, diagnóstico y conclusión.

## 6. Pautas de evaluación

=== "1ª entrega"

    | Criterio | Puntos |
    |---|---|
    | Pregunta de investigación clara y relevante | 15 |
    | Datos: fuente, unidad, $n$, limpieza y diccionario de variables | 20 |
    | Estadística descriptiva (tabla completa y comentada) | 20 |
    | Gráficos y matriz de correlaciones, con interpretación | 20 |
    | Modelo poblacional, forma funcional y signos esperados justificados | 25 |
    | **Total** | **100** |

=== "Informe final"

    | Criterio | Puntos |
    |---|---|
    | Estimación del modelo principal y la especificación alternativa, con su comparación | 15 |
    | Interpretación correcta de coeficientes y $R^2$ | 15 |
    | Inferencia: tests $t$, intervalo de confianza y test $F$ | 20 |
    | Supuestos y diagnóstico (exogeneidad, VIF, heterocedasticidad, normalidad) | 20 |
    | Conclusiones, causalidad y limitaciones | 15 |
    | Calidad del documento y script reproducible | 15 |
    | **Total** | **100** |

=== "Presentación"

    | Criterio | Puntos |
    |---|---|
    | Claridad y orden de la exposición | 25 |
    | Dominio de los resultados y su interpretación | 30 |
    | Respuestas a las preguntas (ambos integrantes) | 30 |
    | Manejo del tiempo y calidad de las diapositivas | 15 |
    | **Total** | **100** |

!!! note "Sobre las entregas"
    - Solo se reciben por **Aula**, con un único envío por equipo.
    - Las tablas deben ser legibles: no peguen la salida de R completa en el cuerpo del informe. Armen tablas con los
      coeficientes, errores estándar y valores-p, y dejen la salida completa en los anexos.
    - Todo resultado del PDF debe poder reproducirse con el script entregado.
