# TRIORA Dependency License Audit

Audit date: 2026-12-14

## Scope and evidence

The audit covers the nine direct requirements pinned in `requirements.txt`
and the 15 transitive packages resolved in the isolated Python 3.12.16
environment. Exact versions are recorded in `requirements-py312.lock`, which
contains 596 SHA-256 package hashes. Versions and license evidence were read from the installed wheel
metadata and bundled `METADATA`, `LICENSE`, `NOTICE`, and component-license
files. A license expression is reported only where the package metadata
provided one or the bundled license text stated the applicable terms.

This is not a full source-archive, SBOM, or legal review. It describes the
specific 24-package resolution tested here. `requirements.txt` remains the
direct-dependency specification; the lock freezes one tested transitive
resolution. Updating either manifest requires regenerating the lock and
revalidating licenses. No dependency source code is vendored in the repository
based on the reviewed manifest; installing a dependency is not permission to
copy its code.

## Direct dependencies

| Package | Version | License identifier / declaration | License source and verification | Redistribution and attribution obligations | Python 3.12 compatibility |
|---|---:|---|---|---|---|
| numpy | 2.2.3 | Main distribution has BSD-style terms; no SPDX expression. Separate component terms are present. | Wheel `numpy-2.2.3.dist-info/LICENSE.txt`, `numpy/ma/LICENSE`, `numpy/random/LICENSE.md`, and `numpy/_core/include/numpy/random/LICENSE.txt`; verified from installed wheel. | Preserve the applicable copyright notices, conditions, and disclaimers for each included component. The random subcomponent declares dual NCSA and 3-Clause BSD terms; another component is zlib-licensed. Do not reduce this to one unverified composite identifier. | Installed and full test suite passed in Python 3.12.16. |
| pandas | 2.2.3 | BSD 3-Clause License title in bundled text; SPDX expression absent. | Wheel `pandas-2.2.3.dist-info/LICENSE`; verified. | Preserve source notices and conditions; reproduce notices, conditions, and disclaimers in binary distributions; no endorsement using contributor names. | Installed and full test suite passed in Python 3.12.16. |
| scipy | 1.15.2 | Main distribution has BSD-style terms; no SPDX expression. Several components have separate license texts. | Wheel `scipy-1.15.2.dist-info/LICENSE.txt`, `_lib/_uarray/LICENSE`, `fft/_pocketfft/LICENSE.md`, `sparse/linalg/_eigen/arpack/COPYING`, and `spatial/qhull_src/COPYING.txt`; verified. | Preserve the main and each bundled component's separate notices, conditions, and disclaimers. The included ARPACK, pocketfft, and Qhull terms must not be collapsed into an assumed single license. | Installed and full test suite passed in Python 3.12.16. |
| statsmodels | 0.14.4 | Metadata says “BSD License”; exact SPDX identifier not declared. `libqsturng` has a separate license. | Wheel `statsmodels-0.14.4.dist-info/LICENSE.txt`, `statsmodels/LICENSE.txt`, and `statsmodels/stats/libqsturng/LICENSE.txt`; verified. | Preserve all source/binary notices, conditions, and disclaimers, including the separately bundled `libqsturng` terms. | Installed and full test suite passed in Python 3.12.16. |
| matplotlib | 3.10.1 | Matplotlib License Agreement (versions 1.3.0 and later); no SPDX expression. Bundled fonts have separate licenses. | Wheel `matplotlib-3.10.1.dist-info/LICENSE`, `matplotlib/mpl-data/fonts/ttf/LICENSE_DEJAVU`, and `LICENSE_STIX`; verified. | Retain and follow the Matplotlib agreement and the DejaVu/STIX font notices and terms when redistributing those components. The wheel does not establish one SPDX identifier covering all files. | Installed and full test suite passed in Python 3.12.16. |
| seaborn | 0.13.2 | BSD-style license text; no SPDX expression in metadata. | Wheel `seaborn-0.13.2.dist-info/LICENSE.md`; verified from bundled text. | Preserve applicable copyright, conditions, and disclaimer in source or binary redistribution; avoid implying endorsement. | Installed and full test suite passed in Python 3.12.16. |
| openpyxl | 3.1.5 | Metadata declares MIT; no separate license file was present in the inspected wheel. | Wheel `METADATA` `License` field; metadata-only verification. | Preserve the copyright and permission notice and the disclaimer when redistributing the package. Obtain/review upstream license text before bundling source or binaries. | Installed and full test suite passed in Python 3.12.16. |
| xlrd | 2.0.1 | Metadata says BSD. The wheel license contains two distinct BSD-style licenses; no single SPDX expression. | Wheel `xlrd-2.0.1.dist-info/LICENSE`; verified. | Preserve both notices and disclaimers. The David Giffin portion additionally requires a specific acknowledgment in advertising materials and retention of its acknowledgment in any form of redistribution. | Installed and full test suite passed in Python 3.12.16. |
| pytest | 8.3.5 | MIT. | Wheel metadata and `pytest-8.3.5.dist-info/LICENSE`; verified. | Preserve copyright and permission notices and the disclaimer. | Installed and both full and public-safe suites passed in Python 3.12.16. |

## Transitive dependencies

| Package | Version | License identifier / declaration | License source and verification | Redistribution and attribution obligations | Python 3.12 compatibility |
|---|---:|---|---|---|---|
| colorama | 0.4.6 | License file is present; metadata does not declare an SPDX identifier. | Wheel `colorama-0.4.6.dist-info/licenses/LICENSE.txt`; verified from text. | Preserve the copyright, license conditions, and disclaimer stated in the file; exact SPDX mapping remains unverified. | Installed as a pytest dependency; full suite passed. |
| contourpy | 1.4.0 | `BSD-3-Clause` (`License-Expression`). | Wheel metadata and `contourpy-1.4.0.dist-info/licenses/LICENSE`; verified. | Preserve copyright, conditions, and disclaimer; do not use contributor names to endorse derived products. | Installed as a matplotlib dependency; full suite passed. |
| cycler | 0.12.1 | BSD-style license text; no SPDX expression. | Wheel `cycler-0.12.1.dist-info/LICENSE`; verified from text. | Preserve the notices, conditions, and disclaimer stated in the file; exact SPDX mapping remains unverified. | Installed as a matplotlib dependency; full suite passed. |
| et-xmlfile | 2.0.0 | Metadata declares MIT; no separate license file was present in the inspected wheel. | Wheel `METADATA` `License` field; metadata-only verification. | Preserve the copyright and permission notice and disclaimer when redistributing the package. Obtain/review upstream license text before bundling source or binaries. | Installed as an openpyxl dependency; full suite passed. |
| fonttools | 4.69.1 | Main package MIT. `LICENSE.external` lists separately licensed font projects, including SIL Open Font License 1.1 and STIX font terms. | Wheel `fonttools-4.69.1.dist-info/licenses/LICENSE` and `LICENSE.external`; verified. | Preserve MIT notices and all applicable third-party font notices/terms if those assets are redistributed. Review the external asset list rather than applying MIT to every bundled item. | Installed as a matplotlib dependency; full suite passed. |
| iniconfig | 2.3.1 | `MIT` (`License-Expression`). | Wheel metadata and `iniconfig-2.3.1.dist-info/licenses/LICENSE`; verified. | Preserve copyright and permission notice and disclaimer. | Installed as a pytest dependency; full suite passed. |
| kiwisolver | 1.5.1 | Modified BSD-style license text; no SPDX expression. | Wheel `kiwisolver-1.5.1.dist-info/licenses/LICENSE`; verified from text. | Preserve applicable copyright, conditions, and disclaimer; exact SPDX mapping remains unverified. | Installed as a matplotlib dependency; full suite passed. |
| packaging | 26.4 | `Apache-2.0 OR BSD-2-Clause` (`License-Expression`). | Wheel metadata and `LICENSE`, `LICENSE.APACHE`, and `LICENSE.BSD`; verified. | The expression offers a choice: comply with one of the alternatives. Under Apache-2.0, include the license, preserve notices, mark changes, and include any applicable NOTICE file; under BSD-2-Clause, preserve its notices, conditions, and disclaimer. | Installed in pytest, matplotlib, pandas, and statsmodels dependency trees; full suite passed. |
| patsy | 1.0.3 | 2-Clause BSD. | Wheel metadata and `patsy-1.0.3.dist-info/licenses/LICENSE.txt`; verified. | Preserve the copyright notice, conditions, and disclaimer in source and binary distributions. | Installed as a statsmodels dependency; full suite passed. |
| pillow | 13.0.0 | `MIT-CMU` (`License-Expression`). | Wheel metadata and `pillow-13.0.0.dist-info/licenses/LICENSE`; verified. | Preserve the complete applicable copyright/license notice and disclaimer. | Installed as a matplotlib dependency; full suite passed. |
| pluggy | 1.7.0 | Metadata and license file declare MIT; no SPDX expression. | Wheel metadata and `pluggy-1.7.0.dist-info/licenses/LICENSE`; verified. | Preserve copyright and permission notice and disclaimer. | Installed as a pytest dependency; full suite passed. |
| pyparsing | 3.3.3 | `MIT` (`License-Expression`). | Wheel metadata and `pyparsing-3.3.3.dist-info/licenses/LICENSE`; verified. | Preserve copyright and permission notice and disclaimer. | Installed as a matplotlib dependency; full suite passed. |
| python-dateutil | 4.0.0 | `BSD-3-Clause` (`License-Expression`). | Wheel metadata and `python_dateutil-4.0.0.dist-info/licenses/LICENSE`; verified. | Preserve copyright, conditions, and disclaimer; do not use contributor names to endorse derived products. | Installed in pandas and matplotlib dependency trees; full suite passed. |
| pytz | 2026.6 | Metadata declares MIT; no SPDX expression. | Wheel metadata and `pytz-2026.6.dist-info/LICENSE.txt`; verified. | Preserve copyright and permission notice and disclaimer. | Installed as a pandas dependency; full suite passed. |
| tzdata | 2026.6 | Metadata declares Apache-2.0. | Wheel metadata, `tzdata-2026.6.dist-info/licenses/LICENSE`, and bundled Apache license text; verified. | Include the Apache license, preserve notices, mark modifications, include any applicable NOTICE file, and observe the license's patent and attribution terms. | Installed as a pandas/python-dateutil dependency; full suite passed. |

## Compatibility, reproducibility, and publication implications

- Python 3.12.16 resolved all nine direct pins and the 15 transitive versions
  listed above. In the final independent clean audit after the scientific
  remediation and additional categorical-output tests, the full suite passed:
  **70 passed, 1 skipped**. The public-CI selection passed:
  **67 passed, 1 skipped, 3 deselected**.
- The universal lock was regenerated twice byte-identically with uv 0.13.10.
  `pip install --require-hashes` succeeded in a clean Python 3.12.16
  environment; all 24 installed non-pip package versions matched the lock.
- The skip is the nonclinical XLS macrodata fixture, unavailable in the
  installed `statsmodels` package. This is not a demonstrated Python 3.12
  incompatibility.
- Direct and transitive versions are pinned and hashed in the lock. The audit
  applies to this resolved package set; changing dependency metadata or
  requirements invalidates that verification.
- License declarations and bundled text are not a grant to license TRIORA.
  They also do not establish that TRIORA contains no copied dependency code.
- If dependency source or binaries are redistributed, the applicable notices
  and component licenses must be included. A separate legal review is needed
  before creating a bundled distribution.
