# What a glue moment bounds in linear Eliashberg theory

The same retarded interaction that drives pairing can also broaden the electronic states that pair. This paper bounds the linear onset in terms of the total positive spectral moment, not the phonon moment alone. The sharp single-channel result requires matched pairing and normal equations; coupled channels admit a tighter bound when the normal branch is centered or has a channel-wise causal continuation. The projected Coulomb divergence is not a full-momentum instability, and none of these bounds is a measured transition temperature.

![Three theorem coefficients and their distinct moment scales. These are bounds, not measurements.](figures/coefficient-comparison.png)

| Result | Conditions | Status and location |
| :-- | :-- | :-- |
| Single-channel ceiling | Positive reflected branch; finite positive density-of-states (DOS) height, zero-transfer strength, and moment; same DOS and radially independent retarded transfer in both equations; no vertex terms; odd and relative-real normal equations with the stated convergence; bounded positive semidefinite (PSD) pairing subtraction allowed. | Proved and sharp; Theorem 1 |
| Coupled-channel norm ceiling | Positive reflected branch; sigma-finite channel measure with finite local DOS heights; reciprocal measurable radially independent kernels; bounded normal rows; zero-transfer pairing envelope bounded on channel L²; folded normal dominance over a positive Lorentzian-mixture pairing envelope; defined forms; bounded PSD subtraction; finite positive moment norm. | Proved; sharp for independent weights and unrestricted external real shifts; Theorem 2 |
| Centered-branch improvement | Coupled theorem's form hypotheses; finitely many channels with height-bounded, nonnegative integrable even DOS, no real shifts, and reciprocal positive Lorentzian-mixture normal spectra with bounded folded rows dominating the folded pairing envelope. | Proved; optimal coefficient open; Theorem 3 |
| Causal shifted-branch improvement | All coupled norm theorem's model and form hypotheses; finitely many positive-height channels with fixed nonnegative height-bounded DOS; one holomorphic upper-half-plane self-map in each channel, pointwise in radial energy at every tested temperature; matched imaginary equation, with eligible folded dominance and bounded PSD subtraction allowed. Full normal solutions must also satisfy the relative real equation. | Conditional on the causal branch; Theorem 4 |

## Source, replay, and license

Research record: [What a glue moment bounds in linear Eliashberg theory](https://supermatics.io/research/universal-glue-pairing-ceiling).

Repository manuscript: [`main.pdf`](main.pdf), 20 pages, 228,396 bytes. SHA-256: `b5ec479f5e45690b2b09e90c848f922420eb93b7e153b30557d092db66f88582`. This fingerprint identifies the repository copy, not the DOI deposit.

`main.tex` and `refs.bib` are the source for `main.pdf`. `RIGOR.md` and the five proof subdirectories give the analytic arguments and their scope. The paper is [10.5281/zenodo.24372930](https://doi.org/10.5281/zenodo.24372930), with [replay supplement 10.5281/zenodo.24372929](https://doi.org/10.5281/zenodo.24372929) and [source repository](https://github.com/SuperMatics-Inc/universal-glue-pairing-ceiling). The admitted shifted-fold PDF was `e6f6ab735e3999a720482d5bd639f4a75c3bc45d994e168a5cdcc8a9845be2ed`; release staging fills only its three publication macros. The sharp scalar result is imported from the finite-band companion [preprint](https://doi.org/10.5281/zenodo.24364879), with its own [supplement](https://doi.org/10.5281/zenodo.24364881). The strict non-sharp bound U = sqrt(6466219/3576050)/(2 pi) covers centered finite-channel reciprocal reduced models and shifted normal branches only under channel-wise radial-normal causal continuation and bounded normal frequency rows at each tested temperature. A causal interaction alone is insufficient: the effective normal frequency must be an upper-half-plane self-map. Relative-real sharpness and any shifted-versus-centered excess remain OPEN. Unrestricted external shifts have sharp coefficient 1/(pi sqrt(2)); their extremal witness fails Schwarz-Pick. This is a linearized onset bound, not an exact Hamiltonian or measured transition temperature. The preprint is not peer reviewed.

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

Replay code, finite Lean files and proof documentation are licensed under Apache-2.0. The manuscript source, bibliography and PDF are licensed under CC-BY-4.0. The license exceptions are stated in `LICENSE`.

AI agents generated proofs, certificates, code, and manuscript drafts and edits under D. Rens' direction and review.
