# Zenodo upload metadata — "Toward Three Generations from the Geometry of S3 x S6"

Synced 2026-12-16 with the working-tree `preprint.tex`. **Do not upload yet:** commit the
preprint first, rebuild `preprint.pdf`, then put the new commit hash into "Version" below. Whether v2 of this
record was ever uploaded is not recorded in the repository.

Go to https://zenodo.org/deposit/new, upload preprint.pdf (+ optionally preprint.tex
and a snapshot of the test suite as a zip), then fill the form with the fields below.

## Upload type
**Publication** -> **Preprint**

## Title
Toward Three Generations from the Geometry of S3 x S6

## Authors
- Name: Boyko, Sergey
- Affiliation: Ronin Institute for Independent Scholarship
- ORCID: 0009-0009-2178-5701

(reuse the same ORCID as the existing .zenodo.json for the parent repo, for consistency)

## Description (paste into the Zenodo "Description" field)

We study gauge structure and fermion quantum numbers on S3 x S6, following Lawrence (arXiv:2203.09473) in
relating gauge fields to the internal geometry. SU(2)_L x SU(2)_R are isometries of S3. SU(3) appears on
S6 = G2/SU(3) as a subgroup of the isometries that contains the holonomy of the canonical connection, while the
Levi-Civita spin connection of the round S6 takes values in SO(6); identifying this SU(3) with colour is a choice
of the construction, not a derivation. The U(1)_{B-L} factor needed to complete the Pati-Salam algebra is read
from the fermion charge content and its geometric origin is left open; an internal search finds it to be one
member of a family of anomaly-free U(1) generators, not uniquely selected. With it, Q = T3L + T3R + (B-L)/2 holds
and all 32 spinor states match one SM generation (representation content only).

Not established (the volume rule behind it is assumed, not derived): the gauge coupling ratio g2^2/g3^2 = 15/(16 pi) = 0.2984 at equal radii differs from the SM value at M_Z by 4.1%
(inputs alpha_em^-1 = 127.955, sin^2 theta_W = 0.23122, alpha_s = 0.1179). Running the ratio to the string scale
of the construction gives a mismatch of about 3.4x, so the agreement at M_Z is a near-electroweak-scale
coincidence, not a scale-consistent match.

On S6 = G2/SU(3) the Atiyah-Singer index of the twisted Dirac operator equals one. This is a statement about the
S6 factor alone. For the product operator used here there are no zero modes, and on the closed nine-dimensional
S3 x S6 the index of every elliptic differential operator vanishes, so under the premises listed in the paper
left- and right-handed modes carry the same gauge representations: a four-dimensional chiral spectrum is not
obtained. N_gen = 3 is a conjecture about the count on the S6 factor, based on the triality structure; the
independence of the three channels is not proved and requires a Spin(8) input external to the construction.

This is a candidate mathematical mechanism, not an experimentally confirmed theory of nature. The verification
code is available at the linked GitHub repository.

Status: preprint.

## Keywords
- three generations (conjecture)
- Atiyah-Singer index theorem
- G2 structure
- Kaluza-Klein compactification
- coset space dimensional reduction
- octonion triality
- Standard Model fermions
- Dirac operator
- spectral triple
- noncommutative geometry

## License
CC-BY-4.0 (Creative Commons Attribution 4.0) -- same as chosen on the arXiv submission form

## Related/alternate identifiers
- Relation: "isSupplementedBy" -> https://github.com/sergeeey/N-7-GeoSpectra-Lab
  (resource type: software)
- Relation: "isPartOf" or "isVersionOf" -> concept DOI 10.5281/zenodo.20252650
  (only if you consider this a sibling deposit of the same parent project;
  otherwise leave the two Zenodo records independent -- Track A and Track B are
  scientifically distinct results in this repo, so independent records are
  probably cleaner)

## Contributors
- Name: Claude (Anthropic)
- Type: Other
- Affiliation: Anthropic
(matches the existing .zenodo.json convention -- keep AI-disclosure consistent
across arXiv preprint, GitHub repo, and Zenodo record)

## Version
Next version: not yet assigned (waits for the commit of the corrected preprint).

History: v2 metadata (2026-07-15) referred to git commit 7505a98 on branch main and superseded v1 (2026-07-08,
commit 279fa68). The v2 wording is superseded: it said the SM gauge structure was derived, quoted a 4.0% gap, and
called the S6 index result "per triality channel" without the four-dimensional chirality limit.

## Publication date
Set on the day of the upload.

## Language
eng

## Notes
Internal check list, not for the Zenodo form.

- Coupling gap: two input sets exist in the repository. Preprint inputs (127.955, 0.23122, 0.1179) give SM
  0.286684 and a gap of 4.09% (4.1%). Gate G29 inputs (127.951, 0.23122, 0.1180) give SM 0.286450 and a gap of
  4.18% (4.2%). Quote a figure together with its inputs.
- "About 3.4x, stable to 0.2%" is taken from the preprint as written and was not re-run on 2026-12-16.
- Test run of 2026-12-16 on the working tree: 2598 passed, 4 skipped, 1 failed (lambda-identity audit, on lines
  of another experiment folder that is not part of this work). Do not quote "all tests pass".
- Before upload, diff `preprint.tex` against the commit hash written in "Version".
