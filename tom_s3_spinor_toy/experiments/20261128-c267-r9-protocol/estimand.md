# C267 estimand (version 3)

Question type: predictive (agreement of approximations with a simulated process).

| attribute | value |
|---|---|
| population | pairs of kNN heat-kernel graphs (k = 12) on independent uniform samples of S^3 x S^1 and S^2 x S^2, N = 1156 and 2304, diagonal uniform noise on a common scale |
| intervention | replacing the exact noisy spectrum by an approximation: diagonal only (M1) or a coupled block of low modes |
| comparator | the exact process on the same graphs and noise (M3) |
| endpoint | half-point w50 of AUC(w) of D_shape between "between" and "same" pairs |
| summary measure | relative error e_X = w50_X / w50_M3 - 1 with its interval; the status R / N / U per model and size; the smallest fixed block that reproduces |
| MCID | agreement tolerance 10% on the relative error |
| ICE | no crossing inside the grid: kept as a one-sided bound on the half-point, never dropped; a censored reference makes the size uninformative (composite strategy); disconnected graph: indices start after the zero modes (treatment-policy) |

Statement: we estimate, for the stated graph pairs and noise, the relative error of the half-point of each
approximation against the exact process on the same graphs, and classify it against a 10% tolerance,
carrying a missing crossing as a bound.

## Detectability

n = 100 and 80 pairs per kind; baseline_or_sigma: not measured for these paired quantities (the study's
intervals for errors on the same graphs have half-widths of about 3 to 9 points for coupled blocks and 14
to 17 for the isotropic model); alpha 0.05 two-sided; power: not computed; MDE: **not established**; MCID
10 points. Calibration measures the half-widths and may only raise n, to at most twice the planned number, so
that the projected half-width of the coupled models is at most 7 points. With a half-width w, status R is reachable only for |e| below 10 - w points, so a true error
near the tolerance gives U. No absence claim is made from U or from N.

## Identification of what each contrast isolates

M1 and Wa share graph, noise, mode set and sorting; they differ only in off-diagonal elements. Blocks
differ only in size. m1 and M1 differ in distribution and in the number of modes, so their difference is not
attributed to one cause.

## Sensitivity analyses (descriptive)

1. Fixed blocks against energy windows.
2. Results per size without pooling; the extrapolation rival (two-point power law).

Does not mean: (1) any statement about other manifolds, noise or sizes; (2) agreement for individual
graphs; (3) novelty or a scaling law.
