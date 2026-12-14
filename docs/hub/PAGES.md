# Website publication

The public GitHub Pages site is built from `main` by `.github/workflows/pages.yml`.
In **Settings → Pages → Build and deployment**, its source must be **GitHub Actions**.
The workflow validates and builds pull requests, but only deploys `main`.

The old branch/root publication included the entire research archive. Its
1,213,728,887-byte Pages artifact exceeded GitHub's 1 GB published-site limit and
deployment timed out. The repository and the frozen scientific packages remain
complete. `tools/build_pages.py` creates a separate, smaller web projection.

## What is published

- All tracked HTML, CSS, JavaScript/modules, images, fonts, PDFs, Word documents
  and supported media keep their existing website paths.
- The complete `app/`, `assets/`, `de/`, `guide/`, `modules/` and `wiki/` trees,
  root web indices and licence notices are included.
- Four declared research CSV/JSON files support the Staubball, SED and EPTA
  applications. Literal script and passive HTML/CSS dependencies are also copied.
  When adding dynamic data loading, update `RUNTIME_FILES` and test that app.
- Navigational links to omitted source files, large archives and directory
  listings lead to the same files on GitHub, pinned to the deployed commit.
  Binary archive links use GitHub's raw download endpoint. Only href values in
  the generated web copies are changed; repository reports, source data,
  execution records and their checksums are not rewritten.

The five-factor CST-DUST study has a single ZIP download on Pages. Its two
tracked parts end in `.zip.001` and `.zip.002`. The build joins only archives
listed in `SPLIT_DOWNLOADS`, checks each complete SHA-256 digest before writing,
counts the result against the same size limit and records the digest in
`site-build.json` under `download_sha256`. The individual parts stay on GitHub.

The build accepts only regular tracked files, refuses symlinks and submodules,
and requires a fresh output directory outside the repository. It verifies that
copied source bytes did not change during the build.

## Size limits

The build checks the final TAR estimate, including headers and the build
record. One MB is 1,000,000 bytes.

- Below **400 MB** the build proceeds without a size warning.
- From **400 MB through 500 MB** each build reports the estimated size and
  remaining bytes. GitHub Actions shows a warning annotation and a job summary.
  Local builds print the warning to standard error. Publication can proceed.
- Above **500 MB** the build stops before writing the output directory.

The deployed `site-build.json` records the source commit, runtime files,
`tar_upper_estimate_bytes`, `warning_bytes` and `maximum_bytes`.

The build record also lists already-missing historical navigation targets. It
does not invent source URLs for files absent from the repository. Missing
passive runtime resources fail the build. Hub, wiki and browser tests cover the
current visitor routes; this packaging check is not a new scientific validation.

## Reproduce locally

Use a complete checkout and choose an output path that does not exist:

```sh
python3 -m unittest discover -s tests/pages -v
python3 tools/build_pages.py --output /tmp/x6-pages-preview
X6_HUB_SITE_ROOT=/tmp/x6-pages-preview node tools/check_hub_browser.cjs /tmp/x6-pages-browser
```

The browser check requires Playwright and its Chromium installation, as in the
existing Research Hub workflow. It serves the staged website at the same
`/x6-spectral-astrolabium/` prefix as production while reading reference fixtures
from the original checkout.

Official references: [Pages limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits)
and [custom Pages workflows](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages).
