# Clase 14 · Raíz unitaria, tendencias y test de Dickey-Fuller
# Ejercicios de R de la página de la clase (Econometría ICS-294, USM).
# Solo usan R base: funcionan en RStudio y en https://webr.r-wasm.org/latest/

# ============================================================================
# Tema 1 · AR(1) versus caminata aleatoria
# ============================================================================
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

# Reto: cambia 0.5 por 0.95. ¿A cuál de las dos series se parece más el AR(1)?

# ============================================================================
# Tema 2 · La tendencia como variable omitida
# ============================================================================
set.seed(52)
t <- 1:60
x <- 10 + 0.5 * t + rnorm(60, sd = 2)     # x crece en el tiempo
y <- 5  + 0.8 * t + rnorm(60, sd = 2)     # y también, pero no depende de x
coef(summary(lm(y ~ x)))["x", ]           # sin tendencia: x "explica" y
coef(summary(lm(y ~ x + t)))["x", ]       # con tendencia: la relación desaparece

# Reto: cambia 0.5 * t por 0 * t en x. ¿Sigue apareciendo una relación sin la tendencia?

# ============================================================================
# Tema 3 · Regresiones espurias por simulación
# ============================================================================
set.seed(53)
T <- 100
espuria <- function() {
  y <- cumsum(rnorm(T)); x <- cumsum(rnorm(T))      # dos caminatas INDEPENDIENTES
  c(niveles     = summary(lm(y ~ x))$coefficients[2, 4] < 0.05,
    diferencias = summary(lm(diff(y) ~ diff(x)))$coefficients[2, 4] < 0.05)
}
rowMeans(replicate(1000, espuria()))      # proporción de rechazos de beta1 = 0 al 5%

# Reto: cambia T <- 100 por T <- 500. ¿Mejora la regresión en niveles con más datos?

# ============================================================================
# Tema 4 · Dickey-Fuller a mano
# ============================================================================
set.seed(54)
T  <- 100
y  <- cumsum(rnorm(T))                    # caminata aleatoria: H0 verdadera
dy <- diff(y); ylag <- y[-T]
m  <- lm(dy ~ ylag)                       # Δy_t = α + φ y_t-1 + ε_t (lámina 12)
t_phi <- coef(summary(m))["ylag", "t value"]
c(t_phi = t_phi, critico_DF_5 = -2.89, critico_normal_5 = -1.645)
# DF (solo constante, n = 100): se rechaza H0 solo si t < −2.89

# Reto: cambia y <- cumsum(rnorm(T)) por y <- as.numeric(filter(rnorm(T), 0.5, method = "recursive")). ¿Se rechaza ahora la raíz unitaria?

# ============================================================================
# Tema 5 · El test del PIB chileno
# ============================================================================
# El test de D-F del PIB chileno (láminas 20 y 21)
phi_hat <- -0.0373029
se_phi  <- 0.0228403
t_phi   <- phi_hat / se_phi
c(t = t_phi, critico_DF_tendencia_n50 = -3.50)
t_phi < -3.50          # ¿se rechaza la raíz unitaria al 5%?

# Reto: ¿qué valor de φ̂ (con el mismo error estándar) haría rechazar la raíz unitaria al 5%?
