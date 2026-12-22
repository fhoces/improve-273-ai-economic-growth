# The model behind Figure 9.1

Pages are those of the printed chapter, read on the rendered pages. "WP" is the authors' working paper, version 1.0 (2017). "Slides" are
the authors' slides (file dated 2 March 2023).

| Equation | Form coded | Where |
|---|---|---|
| (5) | Y = A (integral of X_i^rho)^(1/rho), with rho < 0 | p. 242. The chapter prints "rho > 0"; the authors marked it as a typo |
| (6) | X_i = L_i if not automated, K_i if automated | p. 242 |
| (7), (8) | Y = C + I, dK/dt = I - delta K | p. 242 |
| (9), (10) | capital and labor used add up to K and L, with L fixed | p. 242 |
| (11), (12) | Y = A (beta^(1-rho) K^rho + (1-beta)^(1-rho) L^rho)^(1/rho) | pp. 242, 243 |
| (13) | capital share = beta^(1-rho) A^rho (K/Y)^rho | p. 243 |
| (14) | labor share = (1-beta)^(1-rho) A^rho (L/Y)^rho | p. 243. The chapter prints beta; the authors marked "1 - beta" |
| (15) | capital share / labor share = (beta/(1-beta))^(1-rho) (K/L)^rho | p. 243 |
| (16) | Y = A F(B K, C L), B = beta^((1-rho)/rho), C = (1-beta)^((1-rho)/rho) | p. 244 |
| automation | dbeta/dt = theta (1-beta), beta = 0 in year 0, so 1 - beta = exp(-theta t) | p. 245 |
| investment | I = s Y, s constant | note to Figure 9.1, p. 246; slides p. 11 |

A is constant (p. 244). C is used twice in the chapter: consumption in (7), the labor term in (16). Below, C is the labor term.

## Differences between the versions

- Equation (5): WP and slides have an elasticity below one, as the text of the chapter says. The chapter prints "rho > 0".
- Equation (14): WP prints beta, like the chapter. With beta the two shares do not add up to one, and (15) does not follow.
- The limit in the note to Figure 9.1: the chapter sets it as s/gY + delta, in parentheses, to the power rho. WP (p. 12) and
  the slides (p. 16) set it as a fraction with gY + delta below the line. The derivation below gives the fraction. Read as
  typed, the chapter's form gives 0.0098 with our values, and the run settles at 0.3600, the value of the fraction. This looks like
  a typesetting slip. The authors have not marked it.
- No other difference in the equations above. The authors also marked footnote 7 (p. 244): its condition holds for rho above zero
  too. That does not matter here.

## Growth of C

1 - beta = exp(-theta t), so C = exp(theta t (1-rho)/(-rho)). Its growth rate is theta (1-rho)/(-rho), printed as 2 percent
a year (p. 246). So theta = 0.02 (-rho)/(1-rho), which is below 0.02 for every rho below zero.

## Limit of the capital share

1. As beta goes to one, B goes to one, and Y tends to A F(K, C L), with C growing at gC. F has constant returns, so on a balanced
   path Y and K both grow at gC. Hence gY = gC.
2. From (8), gK = s Y/K - delta. With gK = gY, K/Y = s / (gY + delta).
3. In (13), the capital share tends to A^rho (K/Y)^rho = (A s / (gY + delta))^rho.

With A = 1 this is the formula of the working paper and the slides. That formula has no A, so the authors seem to have used A = 1 (our inference; their
slides, p. 11, write the model without A).

## When the limit holds

The limit is below one only if A s / (gY + delta) is above one, since rho is below zero. That is gC < A s - delta. If C
grows faster than A s - delta, capital cannot keep up: dK/dt = s Y - delta K, and Y is at most A B K when labor is not scarce, so
the growth of capital tends to A s - delta. The labor share then goes to zero and the capital share to one. The bound is
theta (1-rho)/(-rho) < A s - delta. Footnote 8 (p. 245) says that theta must "not be too large" and gives no bound. This one is
ours.

## Expected distance from the limit

Near the end of the run the share is about beta^(1-rho) times its limit. The gap is about (1-rho) exp(-theta t).
