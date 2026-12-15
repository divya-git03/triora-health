# GitHub Actions scope and safeguards

TRIORA's workflows are validation tools, not an authorized environment for
restricted research data.

## Current workflow boundary

- Category validation workflows run on hosted GitHub runners with
  `permissions: contents: read`.
- Checkout uses sparse-checkout for the category workflow definitions,
  `.gitignore`, source code, tests, direct requirements and the hash-locked
  Python 3.12 dependency file, and only the corresponding
  `datasets/public-permitted/<category>/` path.
- Jobs install dependencies with `pip --require-hashes` from
  `requirements-py312.lock`; the lock is universal for Python 3.12 and
  contains no dataset or credential material.
- Tests use synthetic fixtures and explicitly exclude the `restricted_data`
  marker. Data-specific regression tests remain available for authorized local
  runs but are not executed in public CI. Public jobs do not check out the local
  `datasets/`, research-output, or `.triora/` paths.
- Public inputs are validated only when explicitly added to the narrow
  public-permitted tree. Metadata must say permission is verified; this is a
  repository assertion and not independent proof of rights.
- The manual analysis workflow uploads only the generated run artifact path,
  not a source dataset or registry. Aggregate output still needs disclosure
  review.
- Before the manual workflow can execute, the protected `research-analysis`
  environment must define `TRiora_APPROVAL_VERIFIED=true` and must require
  independent reviewer approval. Repository-file presence of the environment
  variable is not proof that the GitHub setting exists.
- Actions are pinned to immutable commit references. Workflow permissions do
  not include repository writes.

## Required repository-owner configuration

Before enabling manual analysis, maintainers must verify in GitHub settings that
the `research-analysis` environment has required reviewers and that branch
protections are appropriate. Workflow YAML cannot prove those external
settings. Do not expose secrets or restricted data to pull-request jobs,
including trusted-branch and self-hosted-runner configurations.

## Restrictions

Never attach a restricted local dataset, registry, output directory, or
credential to a hosted or self-hosted Actions runner. Do not add a workflow
that checks out `datasets/`, research output directories, or `.triora/` broadly.
Do not upload row-level files. If future approved public inputs are added,
recheck the dataset register, sparse-checkout paths, artifact allowlist,
minimum group-size disclosure risks, and the resulting files before enabling
the workflow.
