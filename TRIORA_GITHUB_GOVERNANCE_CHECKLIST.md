# TRIORA GitHub Governance Checklist

Audit date: 2026-12-14

## Verification status

There is no GitHub remote or repository available for settings inspection.
Accordingly, every GitHub-side control below is **UNVERIFIED**. Workflow YAML
and documentation describe intended safeguards; they do not prove that GitHub
settings are enabled.

## Recommended owner-side configuration

| Control | Recommended configuration before public initialization | Status |
|---|---|---|
| Branch protection | Protect the default branch; require pull requests; require at least one independent approval; dismiss stale approvals; require conversation resolution and passing required checks; block force-pushes and branch deletion. | UNVERIFIED; no GitHub repository/remote. |
| Required PR reviews | Require review from a maintainer who did not author the change. Add `CODEOWNERS` only after ownership and reviewer authority are confirmed. | UNVERIFIED. |
| GitHub Actions permissions | Set repository default `GITHUB_TOKEN` permissions to read-only; grant only job-specific minimum permissions; allow only reviewed actions pinned to immutable commit SHAs; do not expose secrets to pull-request code. | Workflow files specify read-only permissions for validation jobs; repository/org defaults and policy are UNVERIFIED. |
| Environment protection | For `research-analysis`, require named reviewers, disallow self-review where available, restrict deployment branches/tags, and use a wait timer if warranted. Do not connect restricted data or credentials to this environment. | UNVERIFIED; no GitHub environment could be inspected. |
| Required reviewers for sensitive environments | Add at least one independent, authorized reviewer for any future sensitive/manual environment. Ensure reviewer access and protection rules are effective before enabling the workflow. | UNVERIFIED. |
| Secret protection | Enable secret scanning and push protection where available; enable dependency alerts; remove unnecessary secrets; rotate any exposed credential; use least-privilege tokens. | UNVERIFIED. |
| Repository access | Keep the repository private until release blockers are closed; grant only necessary maintainers write/admin access; require MFA for maintainers; periodically review collaborators and outside collaborators. | UNVERIFIED. |
| Actions runner/data boundary | Use hosted ephemeral runners for public validation. Do not use a self-hosted runner with restricted-data mounts, local registries, credentials, or output directories. | Workflow scope is documented; actual runner/org settings and execution are UNVERIFIED. |
| Artifact boundary | Allowlist generated artifact paths; never upload row-level data, registries, local outputs, or source datasets. Review aggregate disclosure risk before publication. | Workflow paths are documented; no GitHub run or artifact was inspected. |

## Repository-file evidence

The existing Actions guide states that category workflows use
`permissions: contents: read`, sparse-check out code and only the
`datasets/public-permitted/<category>/` path, and exclude `restricted_data`
tests. The manual workflow's artifact path is explicitly constrained. These
are configuration-level controls only.

They cannot restrict data mounted by a self-hosted runner, secrets configured
in GitHub, organization policies, environment reviewers, or repository access
settings. No restricted research-data mount should be made available to any
Actions runner. Keep PCOS, thyroid, endometriosis, and adenomyosis sources
private unless their specific redistribution permissions are documented.

## Release gate

Do not initialize a public repository or enable a sensitive workflow until:

1. source-code ownership and publication authority are confirmed;
2. dataset permissions are documented, with unauthorized datasets excluded;
3. the human-reviewed public allowlist is approved;
4. the GitHub-side settings above are verified and recorded by an authorized
   maintainer; and
5. a clean public-CI run is reviewed without restricted data access.
