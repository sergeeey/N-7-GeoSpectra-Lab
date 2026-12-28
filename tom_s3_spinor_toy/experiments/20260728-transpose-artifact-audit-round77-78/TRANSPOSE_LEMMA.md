# Lemma: matrix-times-combined-vector vs honest basis decomposition

**Statement.** Let `L` be a differential (or other linear) operator acting
on a function space, and let `{f_1,...,f_n}` be a basis of a finite
`L`-invariant subspace. Let `T` be a candidate abstract matrix intended to
represent `L` restricted to this subspace, in this basis.

Define two DIFFERENT comparisons:

1. **Honest decomposition** (correct): for each `k`, compute `L(f_k)` and
   decompose it in the basis `{f_1,...,f_n}`; the coefficients form column
   `k` of the true matrix `M` of `L` in this basis.
2. **Combined-vector product** (the pitfall): stack the basis functions into
   a single column `v = (f_1;...;f_n)` and compute `T . v` via ordinary
   matrix-vector multiplication, comparing the result entrywise to
   `(L(f_1); ...; L(f_n))`.

**These two comparisons are NOT the same operation.** `(T.v)_row = sum_col
T[row,col] * f_col` uses T's ROWS; the honest decomposition of `L(f_k)` uses
T's COLUMNS. If comparison (2) reports agreement, the honestly-built matrix
`M` satisfies `M = T^T` (or `M = -T^T`, etc., depending on sign
convention) -- NOT `M = T` -- whenever `T` is not symmetric. For a diagonal
(or otherwise symmetric) `T`, the two comparisons coincide, masking the
issue until an asymmetric generator (like `L_x`, `T_x` in an `so(3)` triplet)
is checked.

**Origin.** Found 2026-07-28 while checking an SO(3), l = 1 harmonics-versus-generators comparison of type (2). The
comparison reported a sign for one non-symmetric generator that was not an arithmetic error but this transpose.
Three constructions of the honest matrix (linear-system solving, coefficient decomposition, inner-product projection)
agreed; the third is kept in `intertwiner_checker.py`. (2026-12-25: this paragraph was shortened and the scripts of the
first two constructions were removed from the repository, because they reproduced unpublished notes of another author;
their agreement cannot be re-run from this tree.)

**Audited against this project's own results** (round77/C26, round78/C27,
round73/round76): neither is vulnerable -- both use single-object
transformation checks or basis-independent eigenvalue facts, never the
combined-vector pattern. See
`decision.md` in this folder.

**Reusable tool.** `intertwiner_checker.py` (this folder) implements the
honest bra-ket construction (method 3 above) plus a classifier
(`compare_to_abstract_matrix`) reporting `EQUAL` / `TRANSPOSE` / `NEGATIVE`
/ `NEGATIVE_TRANSPOSE` / `NO_SIMPLE_RELATION`. Any future round in this
project comparing a differential/geometric operator to an abstract matrix
representation should use this directly rather than re-deriving the
comparison ad hoc.

**Pearl-registry entry:** logged in `pearl_registry/INDEX.md` (this update).
