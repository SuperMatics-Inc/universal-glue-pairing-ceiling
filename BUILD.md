# Manuscript build

Build `main.tex` with Tectonic 0.17.0 and `SOURCE_DATE_EPOCH=1795046400` (19 November 2026, 00:00 UTC). The vector figures in `figures/` are build inputs. Python and Matplotlib are needed only to regenerate the figures: run `python figures/build_figures.py` with the same epoch.

To build the committed source in isolation, run these commands from the repository root in a Git and Tectonic shell:

```sh
set -eu
export SOURCE_DATE_EPOCH=1795046400
mkdir -p _readable/archive _readable/archive-build
git archive --format=tar --output=_readable/source.tar HEAD
tar -xf _readable/source.tar -C _readable/archive
(
    cd _readable/archive
    sha256sum -c MANIFEST.sha256
    tectonic -X compile main.tex --keep-logs --outdir ../archive-build
)
cmp _readable/archive/main.pdf _readable/archive-build/main.pdf
sha256sum _readable/archive-build/main.pdf
```

Use empty archive and build directories. `cmp` must exit 0. A Windows installation may substitute `D:/dev/tools/tectonic/tectonic.exe` for `tectonic`.

Expected output: `main.pdf`, 20 pages, 228,396 bytes, SHA-256 `b5ec479f5e45690b2b09e90c848f922420eb93b7e153b30557d092db66f88582`. `MANIFEST.sha256` covers every committed file other than itself. See [README.md](README.md) for the separate replay commands.
