# Datos y salidas de la página "Problemas de desarrollo · Clases 4 a 9" (docs/ayudantias/repaso-clases4a9.md).
#   Rscript tools/repaso_desarrollo.R
options(width = 100, digits = 5, scipen = 6)
tit <- function(x) cat("\n==========", x, "\n")
r <- function(x, d = 4) round(x, d)

tit("P1 · plantas: MCO con matrices")
x1 <- c(0, 1, 2, 0, 1, 2); x2 <- c(0, 0, 1, 0, 1, 1)
e <- NULL                                   # residuos enteros ortogonales a (1, x1, x2)
for (a in -3:3) for (b in -3:3) for (c in -3:3) {
  M <- rbind(rep(1, 6), x1, x2)             # fija e1..e3 y despeja e4..e6
  s <- tryCatch(solve(M[, 4:6], -M[, 1:3] %*% c(a, b, c)), error = function(z) NULL)
  if (!is.null(s) && all(abs(s - round(s)) < 1e-9) && is.null(e) && min(abs(c(a, b, c))) > 0 && sum(c(a, b, c, s)^2) %in% 12:60) e <- c(a, b, c, round(s))
}
y <- 10 + 3 * x1 + 2 * x2 + e; X <- cbind(1, x1, x2); m <- lm(y ~ x1 + x2)
print(rbind(x1, x2, y, e)); print(t(X) %*% X); cat("det", det(t(X) %*% X), "\n"); print(det(t(X) %*% X) * solve(t(X) %*% X)); print(drop(t(X) %*% y))
print(summary(m)); print(vcov(m)); cat("SSR", sum(resid(m)^2), "SST", sum((y - mean(y))^2), "crit", qt(0.975, 3), "\n")

tit("P2 · reparto: logaritmos")
set.seed(41); n <- 150; km <- exp(rnorm(n, 1.5, 0.6)); pisos <- rpois(n, 4); lluvia <- rbinom(n, 1, 0.3)
min <- exp(2.1 + 0.62 * log(km) + 0.03 * pisos + 0.2 * lluvia + rnorm(n, 0, 0.25)); m <- lm(log(min) ~ log(km) + pisos + lluvia)
print(coef(summary(m))); b <- coef(m); cat("R2", summary(m)$r.squared, "\n")
bb <- round(b, 3); print(bb)
cat("lluvia exacto", 100 * (exp(bb[4]) - 1), "| pisos x5 aprox", 500 * bb[3], "exacto", 100 * (exp(5 * bb[3]) - 1), "| km+10%", 10 * bb[2], "exacto", 100 * (1.1^bb[2] - 1), "| km x2 exacto", 100 * (2^bb[2] - 1), "\n")
cat("comb: km -10%, pisos +3:", -10 * bb[2] + 300 * bb[3], "\n")

tit("P3 · natación: una salida completa")
set.seed(77); n <- 64; km <- rnorm(n, 22, 6); edad <- rnorm(n, 27, 6); tecnica <- rnorm(n, 3, 1)
seg <- 98 - 0.75 * km + 0.25 * edad - 2.6 * tecnica + rnorm(n, 0, 7); m <- lm(seg ~ km + edad + tecnica); print(summary(m))
s <- round(coef(summary(m)), 4); print(s); gl <- n - 4
cat("crit 95", qt(.975, gl), "90", qt(.95, gl), "\n"); for (v in c("km", "edad", "tecnica")) for (a in c(.95, .90)) { c0 <- round(qt(1 - (1 - a) / 2, gl), 3); cat(v, a, s[v, 1] + c(-1, 1) * c0 * s[v, 2], "\n") }
cat("t H0: km = -0.5:", (s["km", 1] + 0.5) / s["km", 2], " p una cola <:", pt((s["km", 1] + 0.5) / s["km", 2], gl), "\n")

tit("Comprobaciones de la pauta (con los números redondeados que ve el estudiante)")
Xb <- cbind(1, c(0, 1, 2, 0, 1, 2), c(0, 0, 0, 1, 1, 1)); print(solve(t(Xb) %*% Xb))                     # P1 d: diseño equilibrado
cat("P1 se", sqrt(52 / 3 * c(9, 24) / 12), "\n")
cat("P2 d", -10 * .559 + 13.5, 5.59 / 4.5, "exacto 1, 2 y 3 pisos", 100 * (0.9^.559 * exp(.045 * 1:3) - 1), "\n")
cat("P3 efecto", 5 * -0.6160 - 2.4375, "crit 99", qt(.995, 60), "\n")
V <- matrix(c(.0036, -.0030, -.0030, .0049), 2); cat("P4 vp", eigen(V)$values, "var", sum(V), "t", -.07 / sqrt(sum(V)), "crit", qt(c(.975, .95), 57), "\n")
Fr <- function(u, r, gl, j) (u - r) / (1 - u) * gl / j
cat("P5 a", Fr(.42, .36, 74, 3), "b", 2.73 * 3 / 74 * .58, "c", Fr(.42, .36, 154, 3), "d", 6.42^2, Fr(.42, 0, 74, 5), "crit", qf(.95, 3, 74), qf(.95, 3, 154), qf(.95, 5, 74), "\n")
