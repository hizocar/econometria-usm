# Clase 13 · Multicolinealidad, autocorrelación e introducción a series de tiempo
# Ejercicios de R de la página de la clase (Econometría ICS-294, USM).
# Solo usan R base: funcionan en RStudio y en https://webr.r-wasm.org/latest/

# ============================================================================
# Tema 1 · El VIF a mano
# ============================================================================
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

# Reto: cambia 0.95 por 0.3 en las dos apariciones. ¿Qué pasa con el VIF y con los errores estándar?

# ============================================================================
# Tema 2 · Residuos que se arrastran
# ============================================================================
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

# Reto: cambia 0.8 por 0 en el error. ¿Qué pasa con la correlación entre residuos consecutivos?

# ============================================================================
# Tema 3 · Newey-West con matrices
# ============================================================================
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

# Reto: cambia los dos ar1(0.8) por ar1(0). ¿Se parecen ahora ambos errores estándar?

# ============================================================================
# Tema 4 · Descomponer una serie
# ============================================================================
set.seed(44)
meses <- 1:96                                     # 8 años de datos mensuales
tendencia <- 100 + 0.8 * meses
estacion  <- 15 * sin(2 * pi * meses / 12)        # más ventas en verano
ventas <- ts(tendencia + estacion + rnorm(96, sd = 4), start = c(2018, 1), frequency = 12)
plot(decompose(ventas))                           # modelo aditivo: Y = T + E + A

# Reto: cambia 0.8 * meses por 0 * meses. ¿Qué cambia en el panel de la tendencia?

# ============================================================================
# Tema 5 · Ruido blanco, AR(1) y MA(1)
# ============================================================================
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

# Reto: cambia 0.8 por 0.98 en el AR(1). ¿Cómo cambia su correlograma?
