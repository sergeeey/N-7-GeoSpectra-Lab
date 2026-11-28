# Preliminary assessment: telling manifolds apart from noisy graph spectra (C265, 2026-11-28)

Reading and design only; nothing was computed for this document. Source study:
`../../GeoSpectra_independent_study_2026-10-15/` (called "the study"). [HYPOTHESIS] marks an argument
made here and not tested; [MEMORY] a statement recalled and not checked against a source. One
context-blind review returned WEAKENED on the first version and rejected its experiment design; this
version applies the findings and was not reviewed again.

> **Correction, added 2026-11-28 after the commit of this document.** Sections 0, 3, 6 and 7 below omit
> results of the study's stage 3 and stage 4 (folders `stage3_2026-10-15`, `stage4_k90_2026-10-15`):
>
> - the mixing model with 60 modes (`m2_60`) passed at **both** large sizes on fresh seeds, with frozen
>   predictions: half-point error -2.6% at N = 1156 and +5.7% at N = 2304. The table in section 3 states
>   a pass only up to N = 1156. The prediction uses clean spectra and eigenvectors of independent graphs
>   of the same N;
> - a power law fitted at N = 289 and 576 did as well (-4.4% and -3.2%; difference not resolved);
> - stage 4: 90% of the weight of the noisy low modes lies in clean modes up to roughly one noise
>   amplitude above the bottom (about 54 and 104 modes at N = 576 and 1156), and the model is not
>   faithful graph by graph by its registered rule.
>
> So the statement that no tried model removes the large-N error is wrong for `m2_60`: mixing in a fixed
> low subspace already accounts for the error of the isotropic model at the level of the half-point. What
> is open is narrower: how large the mixing subspace must be, why a fixed size worked, and whether such a
> model does better than extrapolation. The experiment in section 6 is replaced by the C267 protocol.

## 0. Preliminary result

- R9 does **not** rest on the rejected phase diagram.
- No theorem found predicts the discrimination threshold in the study's regime.
- The observed growth of the threshold with N is compatible with a 1/sqrt(N) scale of eigenvalue
  shifts, and also explained largely by the growth of the clean margin. The exponent alone does not
  discriminate.
- The parameter-free first-order model passes at small N and fails at large N. No model tried treats
  clusters of nearly equal eigenvalues as blocks.
- Status: **undetermined** between an application of known perturbation theory and something more. The
  experiment below is a proposal; it has not been run and has not passed a review in this form.

## 1. Dependence on the rejected diagram

| ingredient | legacy pipeline | study |
|---|---|---|
| code | repository scripts | own implementation (`lib.py`, `lib2.py`), no repository import |
| sampling | product of two small samples | independent points (`iid`) |
| noise | one seed for both members | separate draw per sample (`lib2.run_pair2`) |
| noise scale | absolute W | relative, common scale per (N, k) |
| solver | ARPACK `which="SM"` | dense, algebraic order |
| negative class | none | independent samples of the same geometry |
| distance | density histogram, threshold 4 | z-scored low eigenvalues, area under the ROC curve |

Shared: the Laplacian definition (checked against the repository to 5.1e-15) and the choice of
manifolds. The legacy window appears only as a comparator. The defects found in C264 do not occur here.
Remaining selection effects: the window size 10 was chosen in exploration on the clean A-B pair; the
exponent hypothesis was formed after exploration and tested on fresh seeds; one noise draw per sample is
reused along the whole curve in w, so points of one curve are correlated.

## 2. Spectral stability results and what they cover

| result | statement used | covers | does not cover |
|---|---|---|---|
| Weyl inequality [MEMORY] | each eigenvalue moves by at most the noise norm w s | a worst-case bound | any dependence on N through averaging |
| Biskup, Fukushima, Koenig, arXiv:1406.5268, Theorems 1.2 to 1.4 (read) | lattice Laplacian on a domain plus independent bounded potential: homogenisation, concentration, joint central limit theorem at scale eps^(d/2) with covariance from integrals of products of squared eigenfunctions | fixed relative noise; shifts of order N^(-1/2) | random graphs on manifolds; noise growing with N. Degenerate eigenvalues are excluded from the Gaussian limit (Remark 1.5), which notes that other formulations, via the resolvent or the spectral density, may be possible |
| Li, Garcia Trillos, Li, Suchan, arXiv:2507.18803 (abstract) | central limit theorem for graph Laplacian eigenvalues over random samples | spread between clean samples | added noise; their graphs are proximity graphs |
| Ageev and Aizenbud, arXiv:2611.23573 (abstract) | bounded noise on point positions moves eigenvalues by O(delta / bandwidth) | a different noise model | diagonal noise; a threshold |
| degenerate perturbation theory, Davis-Kahan [MEMORY] | a cluster splits by the eigenvalues of the noise projected on it; subspaces rotate by noise over gap | first order for clusters | higher orders; the threshold by itself |
| localisation at strong disorder [MEMORY] | deep wells create localised states entering the low spectrum | a possible limit for large noise | the study found little localisation at its half-point |

## 3. Can the threshold be predicted analytically?

**Scaling argument [HYPOTHESIS].** A relative noise w moves a low eigenvalue by about w s N^(-1/2),
while the spread of the window is proportional to s, so the standardised displacement behaves like
w N^(-1/2). The study measured the small-w scaling on four-dimensional geometries only; independence of
dimension is part of the hypothesis. If the clean distance between two manifolds tended to a constant,
the half-point would grow like sqrt(N).

**Competing explanation, from the study itself.** The ratio of the median between-distance to the median
within-distance grows from 1.92 to 12.97 over N = 144 to 2304 (slope 0.69), and the study states that
margin growth alone can account for most or all of the exponent 0.567 [0.487, 0.645]. The exponent also
ranges from 0.24 to 0.54 across damage measures.

The measured spectral scale behaves like s ~ N^(-0.53), close to N^(-2/d) at d = 4. If the first
scaling holds, the absolute noise amplitude at the half-point behaves like N^(1/2 - 2/d); this is a
prediction to test at other dimensions, not a finding.

**Models already tried** (no fitted parameter):

| model | what it assumes | outcome |
|---|---|---|
| m1 (registered) | independent shifts of equal variance (`fu3_models.py`) | within 25% on the fresh conditions at N = 289 and 576 (errors -19 to +21%, near the edge); +41% at N = 1156, +53% at 2304 |
| m1c (exploratory), m1cov | Gaussian shifts with the covariance of the diagonal matrix elements only | m1c: +22 to +67%, fails; m1cov: about +40% for correlated noise |
| m2_20, m2_60 | clean eigenvalues plus the projected noise over M modes, diagonalised | pass the ensemble half-point up to N = 1156; need the eigenvectors of each graph; not faithful graph by graph (stage 4); m2_20 +25% at N = 2304 |

**Not tried:** a degenerate first-order model that diagonalises the noise only inside clusters. Because
sampling splits a continuum multiplet at the same order N^(-1/2) as the noise moves it, the clusters
must be fixed in advance by index ranges taken from the continuum spectrum. Its covariance could come
from continuum eigenfunctions, and the clean margins from a sampling central limit theorem. Whether this
predicts the half-point is unknown. A closed formula is not established.

## 4. Noise models needed for an independent check

| model | why | what it tests |
|---|---|---|
| diagonal uniform (done) | reference | — |
| diagonal Gaussian and heavy-tailed, equal variance | the theorem assumes bounded noise | universality against localisation |
| multiplicative edge weights, Laplacian rebuilt | keeps the constant kernel and the graph | whether on-site noise matters |
| jitter of point positions before building the graph | the setting of the stability bound; changes neighbours | geometric noise |
| random rewiring of a fraction of edges | combinatorial noise | topology against weights |
| correlated field (done) | acts through an effective amplitude | — |

## 5. Control graphs

| confounder | control |
|---|---|
| dimension | same-dimension pairs at d = 2, 4, 6; a mismatched pair as a positive control |
| density | radii chosen for equal volume; one manifold with uniform and non-uniform sampling (state in advance whether that should count as a difference) |
| vertex degree | degree-preserving rewiring of each graph; random regular graphs of equal size |
| normalisation | symmetric normalised, random-walk and unnormalised Laplacians (z-scoring removes only shift and scale) |
| multiplicity | domains with simple continuum spectrum: boxes with Neumann conditions and rationally independent squared side lengths. Products of spheres and flat tori are **not** simple: each factor forces multiplicities. Boundary effects on nearest-neighbour graphs must be checked first |
| size of the clean margin | a one-parameter family between the two geometries (dose-response) |
| graph structure beyond the spectrum | surrogate operator with the clean eigenvalues and random orthogonal eigenvectors, same noise |

## 6. Proposed discriminating experiment (not run, not re-reviewed)

- **Design.** N = 1156 (where m1 failed), k = 12, diagonal uniform noise, two pairs: A-B (clustered
  spectrum) and a box pair (simple spectrum). N = 576 as calibration only; N = 2304 and a second noise
  law held out. Fresh seeds; sample sizes as in the study.
- **Models, frozen before data.** M1 = m1; Mdeg = cluster blocks fixed by continuum indices; M20 =
  m2_20; surrogate. m1cov reported as exploratory. Positive control: `full`, the process itself on
  independent graphs.
- **Endpoint.** Half-point w50 of the ensemble curve (not graph-by-graph agreement). A model passes if
  within 25% of the observed value; two passing models are ranked by a paired bootstrap of their errors.
- **Outcomes, in the order they are checked.**

| outcome | reading |
|---|---|
| observed half-width of w50 above 12.5% | uninformative; increase samples or stop |
| `full` fails | pipeline problem; no reading |
| M1 passes on A-B | contradicts the earlier +41%: replicate before reading anything |
| Mdeg passes on A-B and is better than M1 (paired), and M1 or Mdeg passes on the box pair | known perturbation theory: R9 is an application; stop |
| Mdeg passes on A-B but nothing passes on the box pair | inconsistent: examine the control before reading |
| M1 and Mdeg both pass or both fail on A-B without a paired difference | no discrimination between them; if both fail, go to the rows below |
| Mdeg fails, M20 passes, surrogate passes | mixing between clusters with generic eigenvectors: test a second-order or self-energy formula |
| Mdeg fails, M20 passes, surrogate fails | the graph's eigenvector structure matters: the place where something new could be |
| M20 fails while `full` passes | the low-mode reduction fails at this N; the question moves to which modes are needed |

- **Cost.** Dense eigenproblems of size 1156; run time not estimated. Needs the owner's approval; one
  process at a time.

## 7. Limits

One reader. Literature: one theorem paper read in part, two abstracts, two searches; absence of a
threshold result in them is not absence in the literature. The study's numbers are quoted, not rerun.
The box control is untested, including whether its boundary spoils graph convergence at these sizes.
