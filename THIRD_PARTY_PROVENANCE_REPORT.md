# TRIORA Third-Party Provenance Report

Review date: 2026-12-14

## Result

The bounded local similarity screen found **no 18-token exact-shingle overlap
at the reporting threshold** between the 18 Python files in `scripts/`,
`tests/`, and `triora/` and 4,281 Python source files belonging to the
installed direct/transitive dependency packages. This is evidence against
verbatim copying from those installed package sources only. It is not proof
that TRIORA contains no copied, adapted, or AI-reproduced third-party code.

No external code-search service was given TRIORA source text. The proposed
source files are not publication-cleared, and submitting their text or
distinctive fragments to a third party would disclose them beyond this local
review.

## Evidence and method

1. Reviewed the maintainer's 2026-12-14 attestation recorded in
   `TRIORA_FINAL_SOURCE_PROVENANCE.md`: independent development, sole human
   source-code developer, no employer/institutional project, no other human
   contributors, and AI coding assistance. This is an attestation, not
   repository history or independent ownership proof.
2. Searched the proposed source, tests, and workflows for explicit
   copyright/SPDX/license/upstream/author markers. No source-file attribution
   header or upstream-source declaration was found. This check can miss
   unmarked origins.
3. Tokenized 18 Python files in `scripts/`, `tests/`, and `triora/`, excluding
   bytecode caches.
4. Compared consecutive normalized 18-token shingles against 4,281 `.py`
   files under the local `venv/Lib/site-packages` for the package families
   represented in `requirements-py312.lock`. No candidate/dependency pair met
   the reporting threshold of 12 shared distinct shingles. No matching
   snippets were found to manually review.
5. Compared candidate project Python files with one another. Four pairs had
   exact internal overlap:

   | Pair | Longest exact contiguous token overlap | Context |
   |---|---:|---|
   | `scripts/run_public_analysis.py` / `scripts/validate_public_dataset.py` | 28 tokens | Similar command-line parser boilerplate. |
   | `scripts/run_public_analysis.py` / `triora/cli.py` | 33 tokens | Error/attempt reporting serialization. |
   | `scripts/validate_public_dataset.py` / `triora/cli.py` | 31 tokens | Validation-report serialization. |
   | `triora/analysis.py` / `triora/research_analysis.py` | 41 tokens | NaN-filled descriptive-statistic result fields. |

   These overlaps are consistent with related code within this project; they
   do not establish which file was written first or the original author.
   The maintainer should confirm their origin before approval.
6. Searched GitHub repository metadata for the name `TRIORA`. A Python
   repository, [sahs1404/triora](https://github.com/sahs1404/triora), has a
   public README describing construction-material supply-chain risk software,
   with a different stated team and technical domain. This is a same-name
   collision, not evidence that its code was copied into this research
   project. Its public README was not used for source similarity comparison.

## Scope limitations

- The local comparison only includes source files present in the installed
  dependency wheels. It does not cover all released versions, source
  distributions not installed, GitHub Actions source, web pages, papers,
  books, proprietary code, or AI model training material.
- An 18-token shingle scan detects exact normalized token sequences, not
  paraphrased, renamed, reformatted, or structurally adapted code. It can miss
  short snippets and algorithm implementations that naturally resemble
  published methods.
- Only 18 Python files were included; YAML workflows and JSON schemas were not
  part of the code similarity calculation.
- The repository has no usable Git commit history or remote. It cannot
  provide file creation authors, contribution chronology, or prior source
  attribution.
- No source text or distinctive TRIORA code fragment was submitted to a public
  service. Generic public-source code searches are documented in the addendum
  below; they do not compare this repository against the public corpus. No
  legal conclusion is made.

## Third-party contributions and dependencies

- The maintainer reports no other human code contributors. There is no
  repository history or contribution record to independently verify that
  statement.
- AI coding assistance was disclosed. The model/vendor and suggestions'
  source provenance are not recorded per file; this does not establish
  third-party copyright ownership or establish that a suggestion is
  independently authored.
- Requirements are separate install-time packages, not vendored source. Their
  wheel license evidence and obligations are recorded in
  `TRIORA_DEPENDENCY_LICENSE_AUDIT.md`. Those licenses do not license TRIORA.
- No imported source bundle, vendored dependency tree, or confirmed copied
  third-party source file was identified in the proposed source set. Absence
  of an identified file is not proof of absence.

## Maintainer action required

For each of the 24 proposed software, test, and workflow files in
`FINAL_FILE_REVIEW_REGISTER.md`, the maintainer must:

1. Confirm the file's origin and that no known third-party or proprietary
   material is included.
2. Review AI-assisted code and decide it may be published under the selected
   project license.
3. Identify and resolve any source, snippet, text, template, or algorithm
   implementation whose provenance is uncertain.
4. Record any required copyright, license, attribution, NOTICE, or
   dependency-specific notice.
5. Approve or exclude the exact file revision in the file register.

Until that review is recorded, the third-party-provenance blocker remains
**OPEN** and all 24 files remain excluded from a public release.

## Public-source search addendum — 2026-12-14

### Search boundary

GitHub Code Search was queried using only generic statistical terms, not
TRIORA source text or project-specific identifiers:

- `language:python "rank_biserial" mannwhitneyu`
- `language:python "median" "bootstrap" "random_state" scipy`
- `language:python "multipletests" "fdr_bh"`

The searches returned broad result sets (2,440, 30,630, and 16,736 matches,
respectively, as reported by the search tool). These counts are search-engine
result counts, not audited populations. The generic queries intentionally
identify common method patterns rather than ask whether a local file was
copied.

### Findings classified

| Classification | Evidence | Conclusion |
|---|---|---|
| **Exact TRIORA-source matches** | No TRIORA code or distinctive source fragment was submitted to Code Search. The result snippets correspond to generic query terms. | **None established.** This does not mean exact matches do not exist; this search design cannot answer that question. |
| **Similar implementation patterns** | Public results include rank-biserial/Mann-Whitney examples in [coreyyangsmith/msr2025](https://github.com/coreyyangsmith/msr2025/blob/aa6b805502dad8230bc6884c008bb0b168e04fea/src/data_analysis/rq2/1_rank_biserial.py), [4R7I5T/CL1_LLM_Encoder](https://github.com/4R7I5T/CL1_LLM_Encoder/blob/d26fc25023e9a49d0acaf5431acb4195b84d0652/analysis.py), and [RomeroLab/BioDesignBench](https://github.com/RomeroLab/BioDesignBench/blob/718e452e3f73f8be423e954b6c05f3aa3f42859c/scripts/analysis/supplementary_stats.py). Public use of `statsmodels` Benjamini-Hochberg adjustment appears in [SUPPA](https://github.com/comprna/SUPPA/blob/f41febfb5be8f6257428150e701d187d49d542b0/lib/diff_tools.py). Bootstrap/resampling patterns appear broadly; for example [TFN_Temporal-Fusion-Nexus](https://github.com/intelligentembeddedsystemslab/TFN_Temporal-Fusion-Nexus/blob/8e2e961eb92d636cf9f550fc2a11c72ed2c8f888/src/evaluation.py). | These are generic statistical methods and common API usage. The rank-biserial relationship is algebraically equivalent to common U-statistic definitions, with sign determined by group order. Similarity of a standard formula or library call is not evidence that TRIORA copied any file. |
| **Known third-party code in TRIORA** | The local dependency-source screen found no reported 18-token-shingle match meeting its threshold; no source attribution was located. | **No copied third-party code confirmed.** Not proof of absence. No result from the generic GitHub searches identifies TRIORA as a copy. |
| **Unverified provenance** | No usable Git history; AI-assisted files identified, but no per-line origin record; no code-specific public search performed. | **Open.** Maintainer file-by-file confirmation and disclosure of any known external source are still required. |

### Limits and next step

The public searches were method-pattern discovery, not a copyright/plagiarism
scan. They cannot establish an exact match, exclude unindexed repositories,
or resolve AI-output provenance. A true source-to-source external scan would
require submitting the candidate source or distinctive excerpts to a search
service. This report did not do that because the files remain unapproved for
external disclosure.

If the maintainer wants an exact public-corpus comparison, first explicitly
approve the specific code excerpts for external search and define which files
may be submitted. Until then, use local review, source histories supplied by
the maintainer, and documented upstream sources without uploading source
content.
