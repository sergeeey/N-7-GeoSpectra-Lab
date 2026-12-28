# C253 addendum — convergence study (written before this run, after the first falsification pass)

Trigger: the interrupted blind skeptic found off-table cases where the finite-cutoff count differs
from the formula |index| = number of odd integers within the disc (logs in its scratch folder):
(beta, alpha) = (0, 3.5) gave 2 instead of 4; g^2 with (0, 2) gave 2 instead of 4; (2, 1.5) gave
1 instead of 2; (1.6, 0.5) and (2, 0.5) gave nonzero counts at small cutoff (predicted 0), with
singular values still moving.

Note on the method: a count of small singular values at finite J bounds each kernel dimension from
below only; the difference of two lower bounds is not a bound. The first claim.md missed this.

Hypotheses: H_conv - at large J the counts converge to the formula (4, 4, 2, 0, 0). H_formula -
at least one case stabilises at another integer with no singular value still decreasing.

Rule: J = 16, 28, 40, 56, 72; charge sectors |Q| <= 11/2; smallest singular values of the same
exact rectangular truncations (sparse shift-invert, sigma = ||P v||; numerical floor about 1e-4).
A case counts as converged only if every singular value is either below 1e-3 or above 1e-2 at the
two largest J and the counts agree there. A singular value that decreases with J but is still above
1e-3 leaves the case UNRESOLVED, not confirmed.
