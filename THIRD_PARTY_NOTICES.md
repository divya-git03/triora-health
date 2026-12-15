# Third-Party Dependency Notices

Audit basis: `requirements-py312.lock`, generated for universal Python 3.12
resolution and installed with `pip --require-hashes` on Windows/CPython 3.12.16.
This project does not intentionally vendor or bundle these packages. The list
is an informational dependency notice, not a replacement for the license
files distributed with each package and not a license for TRIORA.

| Package | Locked version | License evidence |
|---|---:|---|
| numpy | 2.2.3 | BSD-style main license; separate NCSA/BSD and zlib component terms. |
| pandas | 2.2.3 | BSD 3-Clause license text. |
| scipy | 1.15.2 | BSD-style main license plus distinct bundled component terms. |
| statsmodels | 0.14.4 | BSD license text plus a separate `libqsturng` license. |
| matplotlib | 3.10.1 | Matplotlib License Agreement plus separate DejaVu and STIX font licenses. |
| seaborn | 0.13.2 | BSD-style license text; no SPDX expression declared in wheel metadata. |
| openpyxl | 3.1.5 | MIT declared in wheel metadata. |
| xlrd | 2.0.1 | Two BSD-style license texts, one with additional advertising and attribution conditions. |
| pytest | 8.3.5 | MIT. |
| colorama | 0.4.6 | License text bundled; exact SPDX identifier not declared. |
| contourpy | 1.4.0 | BSD-3-Clause (`License-Expression`). |
| cycler | 0.12.1 | BSD-style license text; exact SPDX expression not declared. |
| et-xmlfile | 2.0.0 | MIT declared in wheel metadata. |
| fonttools | 4.69.1 | MIT for package; `LICENSE.external` lists separately licensed font projects. |
| iniconfig | 2.3.1 | MIT (`License-Expression`). |
| kiwisolver | 1.5.1 | Modified BSD-style license text; exact SPDX expression not declared. |
| packaging | 26.4 | Apache-2.0 OR BSD-2-Clause (`License-Expression`). |
| patsy | 1.0.3 | 2-Clause BSD. |
| pillow | 13.0.0 | MIT-CMU (`License-Expression`). |
| pluggy | 1.7.0 | MIT. |
| pyparsing | 3.3.3 | MIT (`License-Expression`). |
| python-dateutil | 4.0.0 | BSD-3-Clause (`License-Expression`). |
| pytz | 2026.6 | MIT. |
| tzdata | 2026.6 | Apache-2.0. |

The exact wheel metadata fields, license-file locations, unresolved SPDX
labels, and component obligations are documented in
`TRIORA_DEPENDENCY_LICENSE_AUDIT.md`. Where the wheel supplies no SPDX
expression, this notice does not invent one.

### xlrd attribution condition

The `xlrd` wheel contains an earlier component whose license requires
redistribution acknowledgment. If that package itself is redistributed, its
license requires the following acknowledgment in advertising materials and
retention of the acknowledgment in any form of redistribution:

> This product includes software developed by David Giffin <david@giffin.org>.

This is not a declaration that TRIORA contains or redistributes `xlrd` source
code. It is listed to preserve the package's specific attribution condition
if a future distribution bundles it.

## Distribution rule

When distributing any dependency's source or binary package, retain the
copyright, license, attribution, and disclaimer notices required by that
package and its separately licensed components. Do not copy dependency code
into TRIORA without a separate provenance and compatibility review. Do not
apply the proposed TRIORA license to installed dependencies or research data.

The Apache-2.0 project `NOTICE` requirement is conditional; it applies to
attribution notices actually included with the Work. No third-party source
code has been verified as copied into TRIORA. See the non-operative
`NOTICE.draft` and the provenance report before creating a final `NOTICE`.
