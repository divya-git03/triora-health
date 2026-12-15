# TRIORA GitHub Governance Verification

Review date: 2026-12-14

## Verification outcome

**GitHub-side governance is UNVERIFIED.** The local repository has no usable
commit, no remote, and no known owner/repository identifier. A public
repository search found a project named `sahs1404/triora` whose README
describes construction-supply-chain software, not this PCOS/thyroid/
endometriosis/adenomyosis research toolkit. No evidence connects that
repository or its account with this workspace. Its existence does not provide
access to this project's settings.

Local YAML describes intended controls, not evidence that GitHub has enforced
them. No hosted Actions run, repository configuration page, branch rule,
environment rule, secret setting, access list, or organization policy was
available for inspection.

## Local repository state

At this review:

- No verified `HEAD` commit exists.
- `git ls-files` reports **0 tracked files**.
- The Git index has **0 staged paths**.
- `git remote -v` returns **0 remotes**.
- Project files are untracked in an unborn local repository.
- No GitHub repository was identified as this project's verified destination.

These are local Git facts; they do not prove that the maintainer has no
separate GitHub account or repository.

## Repository workflow configuration inspected

The five local workflow files are:

- `.github/workflows/research-pcos.yml`
- `.github/workflows/research-thyroid.yml`
- `.github/workflows/research-endometriosis.yml`
- `.github/workflows/research-adenomyosis.yml`
- `.github/workflows/publish-public-analysis.yml`

Static inspection found:

- Validation jobs declare `permissions: contents: read`.
- Checkout and Python setup actions are pinned to full commit SHAs; the
  publish workflow's upload-artifact action is also pinned to a full commit
  SHA.
- Checkout uses `persist-credentials: false` and sparse paths limited to
  source/config/tests/dependencies plus `datasets/public-permitted` inputs.
- Category workflows run `python -m pytest -q -m "not restricted_data"`.
- Dependency installation uses `pip --require-hashes` with
  `requirements-py312.lock`.
- The manual workflow declares the `research-analysis` environment and
  uploads the analysis step's selected artifact path.
- Category workflow path filters mention legacy/private notebooks/scripts in
  places, but their sparse-checkout lists do not include those files. These
  are stale trigger references to review; they do not establish that local
  restricted data is accessible to the hosted job.
- Workflow YAML cannot control GitHub repository/org defaults, self-hosted
  runner mounts, stored secrets, access membership, environment reviewers, or
  artifact visibility.

This static review is not a test of a hosted workflow. No GitHub Actions run
or uploaded artifact was inspected.

## Required owner-side controls

All settings below remain **UNVERIFIED**. Record actual setting, evidence
source, reviewer, and date after configuration.

| Control | Recommended requirement | Evidence required to mark verified | Current status | Release blocker? |
|---|---|---|---|---|
| Repository identity and visibility | Confirm the owner and repository URL. Keep private until the public-file allowlist, rights, and data boundary are approved; switch visibility only with explicit authorization. | Repository Settings → General, owner confirmation, and intended URL. | UNVERIFIED; no verified repository. | Yes before public initialization/visibility change. |
| Default branch and protection | Protect `main` with PR-only changes, at least one independent approval, required successful CI checks, stale approval dismissal, conversation resolution, and force-push/deletion restrictions. A ruleset may replace branch protection if it enforces equivalent controls. | Screenshot/export of active ruleset/branch protection and a test PR showing enforced reviews/checks. | UNVERIFIED. | Yes before claiming governed maintenance; may be configured immediately after private initialization. |
| Required review authority | Require review by someone other than the author; confirm that the reviewer can access the repository and has authority. Add `CODEOWNERS` only for confirmed ownership/reviewer paths. | Active rule and successful PR review record. | UNVERIFIED. | Yes before accepting public contributions. |
| Actions token permissions | Set default `GITHUB_TOKEN` permissions to read-only. Keep workflow/job permissions minimal; do not grant writes to validation workflows. | Settings → Actions → General permission setting plus workflow review. | Workflow YAML sets `contents: read`; repository/org defaults UNVERIFIED. | Yes before first Actions run on the public repo. |
| Action allowlist | Allow only reviewed actions pinned to immutable commit SHAs; define policy for reusable workflows and actions from verified publishers. | Settings → Actions allowlist and SHA review of workflows. | YAML pins three action references; org/repo allowlist UNVERIFIED. | Yes before workflow execution. |
| Public CI required checks | Run the permitted public-CI suite without restricted datasets; identify actual check names and require them on PRs. | Successful GitHub run with run URL, logs reviewed for sensitive output, then branch rule requiring those exact checks. | Local suite previously passed 49/1/3; no hosted run. | Yes before public contributions / governed first release. |
| Environment protection | Configure `research-analysis` with named independent required reviewers, prevent self-review where available, restrict deployment branches/tags, and avoid attaching secrets or restricted data. If environment cannot be secured, disable the workflow. | Environment settings and successful approval-gated test dispatch. | Workflow refers to environment; actual environment/settings unverified. | Yes before enabling manual analysis; no if workflow is removed/disabled from release. |
| Secrets and credentials | Store no dataset credentials. Enable secret scanning and push protection where available; enable alerts; review any existing secrets and rotate if exposed. Do not expose secrets to pull-request code or fork workflows. | Security settings plus secret inventory and documented clean result. | UNVERIFIED; no repository to inspect. | Yes before enabling Actions or accepting contributions. |
| Dependency security | Enable dependency graph and Dependabot alerts/security updates where available; review lock changes and action updates. | Security settings and alert status. | Lock is hash-pinned; GitHub alerts UNVERIFIED. | Recommended before public maintenance; blocker to security assurance claims. |
| Collaborator/access control | Grant least privilege; verify maintainers/admins and outside collaborators; require MFA for privileged accounts and remove unneeded access. | Repository access page/org team review and MFA policy evidence. | UNVERIFIED. | Yes before public initialization or granting write access. |
| Runner boundary | Use GitHub-hosted ephemeral runners for public validation. Never attach restricted-data mounts, local registries, private output directories, or secrets. Do not use a self-hosted runner with research data. | Actions runner settings and runner inventory, including organization-level runners. | YAML specifies `ubuntu-latest`; actual/org runner policy unverified. | Yes before Actions use. |
| Artifact boundary | Constrain artifact paths to reviewed aggregate outputs; never include sources, row-level exports, registries, or local results. Review retention and artifact access. | Run artifact listing and inspected file manifest from test run. | Workflow path is restricted in YAML; no run/artifact verified. | Yes before manual artifact workflow is enabled. |
| Issue/disclosure handling | Add a private vulnerability reporting channel/contact if appropriate; do not invite clinical/patient data in issues. | Repository security policy/contact and issue template review. | UNVERIFIED. | Recommended before public issue intake. |

## Static-file follow-up

Before any workflow is included:

1. Review the five workflow files as individual B-class files in
   `FINAL_FILE_REVIEW_REGISTER.md`.
2. Remove stale trigger paths that name private analysis scripts if no longer
   needed. Do not add these scripts to sparse checkout.
3. Decide whether to remove or disable `publish-public-analysis.yml` until
   the `research-analysis` environment is verified.
4. Run all public workflows on GitHub after publication is authorized, review
   logs and artifact contents, and record the run IDs.
5. Add only the exact successful workflow check names to branch protection.

## Status

- Local workflow static review: **COMPLETE**.
- GitHub branch protection and required PR review: **UNVERIFIED**.
- Repository `GITHUB_TOKEN` and action policy: **UNVERIFIED**.
- `research-analysis` environment/reviewers: **UNVERIFIED**.
- Secret protection, dependency alerts, and access controls: **UNVERIFIED**.
- Hosted CI and artifact inspection: **NOT RUN**.
- Restricted local data tracked/staged in this workspace: **0 files tracked,
  0 staged paths**.

Do not state that GitHub governance is enabled until actual settings and a
test run have been inspected by an authorized maintainer.
