# Trent, Sprint 2: Moran's I and LISA (slide 11)

- kNN: log traffic I = 0.977 (p ≤ 0.001); baseline residuals I = 0.957 (p ≤ 0.001); spatial error model residuals I = -0.002 (p = 0.018).
- Network: log traffic I = 0.981 (p ≤ 0.001); baseline residuals I = 0.963 (p ≤ 0.001); spatial error model residuals I = -0.146 (p ≤ 0.001).

- Takeaway: residual Moran's I fell from 0.96 (baseline) to 0.00 with the spatial error model (kNN).
- LISA (baseline residuals, p < 0.05): 58,833 High–High and 67,494 Low–Low segments; 57% not significant.
- Clustered baseline residuals mean HC3 standard errors are too small (slide 7); Conley SEs and the spatial error model account for it.
