# What a glue moment bounds in linear Eliashberg theory

The same retarded interaction that drives pairing can also broaden the electronic states that pair. This paper bounds the linear onset on a positive reflected normal branch using the total positive spectral moment, not the phonon moment alone. The sharp scalar result requires matched pairing and normal equations. The tighter coupled bound is for finite-channel models meeting the folded normal-kernel hypotheses for centered branches or the causal-propagator and imaginary normal-equation hypotheses for shifted branches (Theorems 3 and 4); centering or causality alone is not enough. The projected Coulomb divergence is not a full-momentum instability, and none of these bounds is a measured transition temperature.

![Three theorem coefficients and their distinct moment scales. These are bounds, not measurements.](figures/coefficient-comparison.png)

Figure: CC-BY-4.0 (see [LICENSE](LICENSE)).

## Scalar and coupled ceilings

| Result | Conditions | Status and location |
| :-- | :-- | :-- |
| Single-channel ceiling | Positive reflected branch; finite positive density-of-states (DOS) height, zero-transfer strength, and moment; same DOS and radially independent retarded transfer in both equations; no vertex terms; odd and relative-real normal equations with the stated convergence; bounded positive semidefinite (PSD) pairing subtraction allowed. | Proved and sharp; Theorem 1 |
| Coupled-channel norm ceiling | Positive reflected branch; sigma-finite channel measure with finite local DOS heights; reciprocal measurable radially independent kernels; bounded normal rows; positive Lorentzian-mixture pairing envelope bounding the transfer modulus, with zero-transfer envelope bounded on channel L²; folded normal dominance over the folded envelope; defined forms; bounded PSD subtraction; finite positive moment norm. | Proved, strict at fixed spectrum even on a continuum. Sharp for independent Matsubara weights in [0, 1], or in the finite-DOS external-shift class that drops both the relative-real equation and causal continuation; Theorem 2 |
| Centered-branch improvement | Coupled theorem's form hypotheses; finitely many channels with height-bounded, nonnegative integrable even DOS, no real shifts, and reciprocal positive Lorentzian-mixture normal spectra with bounded folded rows dominating the folded pairing envelope. | Proved; optimal coefficient open; Theorem 3 |
| Causal shifted-branch improvement | All coupled norm theorem's model and form hypotheses; finitely many positive-height channels with fixed nonnegative height-bounded DOS; one holomorphic upper-half-plane self-map in each channel, pointwise in radial energy at every tested temperature; matched imaginary equation, with eligible folded dominance and bounded PSD subtraction allowed. Full normal solutions must also satisfy the relative real equation. | Conditional on the causal branch; Theorem 4 |

## Bandwidth and softening

| Result | Conditions | Status and location |
| :-- | :-- | :-- |
| Scalar coefficient for flat DOS and broad centered boxes | Finitely many channels; reciprocal nonnegative spectrum; finite positive moment norm and finite zero-transfer entries; the same retarded part in both equations; constant DOS or sufficiently broad centered boxes at fixed physical glue; fixed DOS heights. Required box widths can depend on the full spectrum; neither spectra nor normal widths need be proportional across channels. | Proved under stated hypotheses; Theorem 5 |
| Scalar coefficient bounds the uniform soft-limit onset limsup | Finitely many channels; fixed reciprocal nonnegative measures on positive energies with finite moment and inverse moment; common energy softening at fixed moment; matched retarded measure and actual centered branch without real shifts. The form estimate is at fixed positive temperature. The onset limsup takes the supremum of the onset over all integrable, height-normalized even DOS families between zero and one at fixed physical spectral profile and moment norm. | Proved and sharp in the limit; not a finite-energy comparison; Theorem 6 |

## Coulomb models

| Result | Conditions | Status and location |
| :-- | :-- | :-- |
| Logarithmically divergent projected Coulomb row | Reducible density response in jellium; all spins included; loss at opposite momenta equivalent or averaged; SI Coulomb convention; spherical Fermi surface with a forward cutoff. | Exact projected row; Coulomb sum-rule section |
| Finite full-momentum stability bound | Bounded three-dimensional momentum ball with measure `d³k/(2π)³`; positive reflected branch, folded normal dominance, defined forms and PSD instantaneous subtraction. No claim on an unrestricted ultraviolet domain. | Sufficient conditional bound; Coulomb sum-rule section |
| No cutoff-uniform onset ceiling at fixed projected bandwidth | On-shell kernel `W(q,iν) = v(q) ν²/(E_p² + ν²)` in the spherical constant harmonic, where `q` is momentum transfer magnitude, `v(q)` is the bare Coulomb potential and `ν` is a bosonic Matsubara energy. Fixed plasmon energy `E_p > 0` and a centered, height-normalized DOS box of fixed positive half-width. The projected coupling and retained instantaneous repulsion share a prefactor proportional to `log(2 k_F / δ)`, with Fermi wave number `k_F` and forward cutoff `δ`. At each fixed thermal energy at least `√12 E_p / (2π)`, sufficiently large projected coupling gives instability. | Proved for projected family only; Proposition 8 |

## Source, replay, and license

Research record: [What a glue moment bounds in linear Eliashberg theory](https://supermatics.io/research/universal-glue-pairing-ceiling).

Repository manuscript: [`main.pdf`](main.pdf), 20 pages, 229,554 bytes. SHA-256: `5996e70bb5b843f5c41ab1046406c7778cdbd4ae2b3cff05af2b3ef299e84fdc`. This fingerprint identifies the repository copy, not the DOI deposit.

`main.tex` and `refs.bib` are the source for `main.pdf`. `RIGOR.md` and the five proof subdirectories give the analytic arguments and their scope. The paper is [10.5281/zenodo.24372930](https://doi.org/10.5281/zenodo.24372930), with [replay supplement 10.5281/zenodo.24372929](https://doi.org/10.5281/zenodo.24372929) and [source repository](https://github.com/SuperMatics-Inc/universal-glue-pairing-ceiling). The admitted shifted-fold PDF was `e6f6ab735e3999a720482d5bd639f4a75c3bc45d994e168a5cdcc8a9845be2ed`; release staging fills only its three publication macros. The sharp scalar result is imported from the finite-band companion [preprint](https://doi.org/10.5281/zenodo.24364879), with its own [supplement](https://doi.org/10.5281/zenodo.24364881).

The strict bound with coefficient `U = sqrt(6466219/3576050)/(2 pi)` is not claimed to be sharp. It applies to the finite-channel centered and causal shifted models under the respective normal-equation and comparison hypotheses in the table above. Causality of the glue alone is insufficient: the effective normal frequency in each shifted channel must be an upper-half-plane self-map. Sharpness for full coupled relative-real solutions and whether shifts can raise onset above the centered class remain open. The unrestricted external-shift witness attains the sharp coefficient `1/(pi sqrt(2))` in the limit but fails the Schwarz-Pick condition. These are linearized onset bounds, not bounds on exact Hamiltonian transitions or measurements. The preprint is not peer reviewed.

The eleven Python replay programs use only the standard library. Their finite rational checks and the six Lean files do not formalize the infinite-dimensional proofs or the imported theorem. In particular, the 1,008 centered edge matrices and the finite Harnack comparisons are sample checks, not universal certificates; the analytic arguments carry those proofs. To check all of the bundled finite evidence, run the following from a **clean copy** of this directory with Python 3.12, Lean 4.35.0, and Tectonic 0.17.0 on `PATH`. Each base replay and each Lean invocation must exit 0; each of the 70 mutants must exit 1 at a named `REJECT:` guard. The Tectonic build must exit 0. `GENERAL/verify.py` is a narrower, bounded runner of five bases, 31 mutants and three Lean files; it additionally checks five inherited byte pins and is not a substitute for the complete commands below.

The replay block below pins the manuscript build epoch. See [BUILD.md](BUILD.md) for the byte-identical archive build and [CHANGES-READABLE.md](CHANGES-READABLE.md) for the statement comparison.

```sh
set -eu
export PYTHONDONTWRITEBYTECODE=1
export SOURCE_DATE_EPOCH=1795046400
for file in replay.py independent.py SHARP-Q2/replay.py SHARP-Q2/independent.py \
            PLASMON-W/replay.py PHYS-Q2/replay.py PHYS-Q2/independent.py \
            CENTERED-GAP/replay.py CENTERED-GAP/independent.py \
            GENERAL/replay.py GENERAL/independent.py; do
    python -I -B "$file"
    printf 'PASS base %s (exit 0)\n' "$file"
done

count=0
reject_all() {
    file=$1; shift
    for mutation in "$@"; do
        if [ "$file" = PLASMON-W/replay.py ]; then
            set -- "$mutation"
        else
            set -- --mutant "$mutation"
        fi
        rc=0
        result=$(python -I -B "$file" "$@" 2>&1) || rc=$?
        if [ "$rc" -ne 1 ] || ! printf '%s\n' "$result" | grep -q '^REJECT: '; then
            printf 'Unexpected mutant result: %s %s (exit %s)\n%s\n' "$file" "$mutation" "$rc" "$result" >&2
            return 1
        fi
        printf 'PASS mutant %s %s (exit 1): %s\n' "$file" "$mutation" "$result"
        count=$((count + 1))
    done
}
reject_all replay.py loss-sign fs-jacobian fold-sign hankel-cap moment-fold bulk-fold cross-cap sumzero partner-line dos-aggregation
reject_all independent.py static-null screening-diagonal hard-normal signed-budget reciprocal-normal
reject_all SHARP-Q2/replay.py tail-reserve head-tail-fold tail-mass head-lock loss-budget endpoint-factor perron-ratio soft-witness
reject_all SHARP-Q2/independent.py omit-head-lock extra-reflection undressed-gain no-soft-margin missing-ordered-copy
reject_all PLASMON-W/replay.py head-fold partner-diagonal ratio-endpoint tail-row tail-spread static-sign omitted-normal
reject_all PHYS-Q2/replay.py normal-sign head-tail-factor tail-reserve collapse-strict effective-mass flat-hard-alt flat-cross-tail flat-soft-trial
reject_all PHYS-Q2/independent.py ordered-copy lock-factor head-fold flat-edge-sign
reject_all CENTERED-GAP/replay.py folded-numerator upper-cone-sign lower-cone-product convolution-shift head-determinant middle-imbalance drop-complement edge-copy exact-reserve
reject_all CENTERED-GAP/independent.py erase-first-tail double-mixed-pair overfold-normal
reject_all GENERAL/replay.py harnack-sign pick-factor complement reserve-sign external-fold tail-cost moment-units causal-admission
reject_all GENERAL/independent.py self-energy-sign poisson-fold endpoint-ratio
[ "$count" -eq 70 ]
printf 'PASS all %s mutant rejections\n' "$count"

lean --version
for file in Finite.lean SHARP-Q2/Finite.lean PLASMON-W/Finite.lean PHYS-Q2/Finite.lean CENTERED-GAP/Finite.lean GENERAL/Finite.lean; do
    lean "$file"
    printf 'PASS Lean %s (exit 0)\n' "$file"
done
tectonic -X compile main.tex --keep-logs
printf 'PASS Tectonic (exit 0)\n'
```

## Licenses and provenance

Replay code, finite Lean files, proof documentation and the [figure generator](figures/build_figures.py) are licensed under Apache-2.0. The manuscript source, bibliography, manuscript PDF and both [standalone figures](figures/) in PDF and PNG format are licensed under CC-BY-4.0. See [LICENSE](LICENSE) for the file list and license terms.

AI agents generated proofs, certificates, code, and manuscript drafts and edits under D. Rens' direction and review.
