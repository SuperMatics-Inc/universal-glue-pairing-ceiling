# Readable revision record

- Added a plain-language Overview, an Organisation paragraph, and results tables that pair each bound with its hypotheses and status. The headline ceiling statements remain in the main text with short proof sketches. Appendix A holds the scalar, coupled, centered, Poisson, causal, flat-band and soft-limit proof details and the unrestricted external-shift witness. Appendix B holds the Coulomb derivations and projected plasmon constructions. Appendix C holds the scattering and signed-projection witnesses. The Poisson comparison and the two witness propositions accompany their proofs in the appendices.
- Added the corresponding email `davisrens@gmail.com`; kept the affiliation and marked it for confirmation at submission. Kept the AI-use disclosure byte-identical. There are no separate funding, competing-interest or data/code availability statements in the baseline manuscript.
- Kept the deposited paper and supplement identifiers. The repository PDF is the readable build, not a replacement for either DOI deposit. The original replay evidence and CI assertions are unchanged; CI now pins the build epoch.
- Pages: 14 in the `origin/main` PDF; 20 in this build. Artifact: `main.pdf`, 229,554 bytes, SHA-256 `5996e70bb5b843f5c41ab1046406c7778cdbd4ae2b3cff05af2b3ef299e84fdc`.

## Review fixes

1. Limited the improved ceilings in the summaries to the finite-channel centered and causal classes and their respective normal-equation and comparison hypotheses. Defined temperature and the Boltzmann constant before defining linear onset on a positive reflected branch.
2. Separated strictness at fixed spectrum from sharpness over relaxed weights or external shifts. Restored the role of normal widths in the flat-DOS result, the uniform onset limsup and its DOS scope in the soft-scaling result, and the bounded full-momentum domain and cutoff-dependent coupling in the Coulomb results.
3. Reflowed the Overview and split the results into three prose-led groups. Kept each group with its table so no page consists solely of a table or figure.
4. Used the symbolic scalar coefficient in the bar label rather than a downward-rounded decimal. The scalar bar length and the coefficient in the theorem are unchanged.

### Round 2

1. Defined the coupled moment from the positive pairing envelope in the Overview. Clarified in the main text and Appendix C that only the signed spectral moment cancels in the two-patch example. The projected transfer is positive at every finite Matsubara index and the first even pairing quotient is `6111/4745 > 1`.
2. Stated the single-plasmon transfer kernel in both fixed-bandwidth tables, keeping the cutoff dependence, temperature threshold and projected-only scope. Proposition 8 already specifies this kernel and is unchanged.
3. Specified CC-BY-4.0 for both standalone figures in PDF and PNG format and Apache-2.0 for `figures/build_figures.py`, without changing any existing grant. Figure artwork and plotted values are unchanged.

## Figures and sources

- `figures/ceiling-route.pdf` and `.png`: schematic from the branch and comparison hypotheses of Theorems 1 through 4 in `main.tex`; no data.
- `figures/coefficient-comparison.pdf` and `.png`: the stated scalar constant and the formulas for the coupled and centered coefficients from Theorems 1 through 3 in `main.tex`. The causal bound uses the same centered coefficient. Bars compare theorem coefficients, not onset temperatures or measurements, and the scalar and coupled moment scales are shown separately.
- `figures/build_figures.py` generates both figures. The PNGs are 1,321 and 1,296 pixels wide respectively. The standalone figures and the manuscript were reviewed for clipping and label collisions.

## Statement corrections

None. The nine theorem-like statements match `origin/main` after normalizing whitespace and cross-reference markup.

## Verbatim check

Run from the repository root with Python 3. The comparison is order independent and checks each environment's kind, title and body, including multiplicity.

```sh
python - <<'PY'
from collections import Counter
from pathlib import Path
import re
import subprocess

root = Path.cwd()

def original(path):
    return subprocess.check_output(['git', '-C', str(root), 'show', f'origin/main:{path}'])

env = re.compile(r'\\begin\{(theorem|lemma|proposition|corollary|conjecture)\}(?:\[([^\]]*)\])?(.*?)\\end\{\1\}', re.S)
refs = re.compile(r'\\(?:label|ref|eqref|autoref)\{[^{}]*\}')

def statements(source):
    return Counter((kind, title, ' '.join(refs.sub('', body).split()))
                   for kind, title, body in env.findall(source.decode('utf-8')))

base = statements(original('main.tex'))
new = statements((root / 'main.tex').read_bytes())
print(f'origin/main environments: {base.total()}; revised environments: {new.total()}')
print('normalized theorem-like diff: ' + ('EMPTY' if base == new else 'NONEMPTY'))
if base != new:
    print('Removed:', base - new, '\nAdded:', new - base)
    raise SystemExit(1)

disclosure = rb"(?m)^AI agents generated proofs, certificates, code, and manuscript drafts and edits under D\. Rens' direction and review\.$"
old_ai = re.findall(disclosure, original('README.md'))
new_ai = re.findall(disclosure, (root / 'README.md').read_bytes())
assert len(old_ai) == 1 and new_ai == old_ai
print('README AI-use disclosure: BYTE-IDENTICAL')
PY
```

```text
origin/main environments: 9; revised environments: 9
normalized theorem-like diff: EMPTY
README AI-use disclosure: BYTE-IDENTICAL
```

## Build and layout

Tectonic 0.17.0 with `SOURCE_DATE_EPOCH=1795046400` exited 0. The TeX log had no overfull or underfull boxes, undefined references or citations, or badness warnings. All 20 pages were rendered at 2× and visually inspected on contact sheets. The Windows toolchain emitted a Fontconfig configuration message; the build exited 0 and the reviewed pages rendered with text.

The round 2 build preserves the 20-page layout. The clean-archive rebuild procedure and byte comparison are in [BUILD.md](BUILD.md). No replay inputs or CI assertions changed; the replay suite and hosted CI were not rerun for these text and licence changes.
