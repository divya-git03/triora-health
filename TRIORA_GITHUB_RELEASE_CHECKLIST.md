# TRIORA GitHub Release Checklist

## Repository evidence

- Git worktree: present.
- Git HEAD: absent; no commit.
- Remotes: none.
- GitHub CLI: unavailable.
- Authenticated account: unverified.
- Repository ownership: unverified.
- Repository URL: none.
- Active license: absent.
- 44 file decisions: absent.

## Pre-release owner decisions

- [ ] Supply legal copyright-holder name/entity and authority.
- [ ] Sign or record the exact Apache-2.0 grant for the exact release file set.
- [ ] Complete all 44 file-level decisions.
- [ ] Resolve copied/adapted source and third-party notice obligations.
- [ ] Remove or redact source-derived details from public documentation.
- [ ] Verify all private datasets and derived outputs remain excluded.
- [ ] Authenticate GitHub owner account.
- [ ] Confirm repository name and public visibility.

## Repository settings

- [ ] Create or select repository under verified owner.
- [ ] Add or update default branch.
- [ ] Configure branch protection.
- [ ] Require pull-request reviews.
- [ ] Restrict direct pushes.
- [ ] Set Actions permissions to least privilege.
- [ ] Disable secret access for untrusted pull-request code.
- [ ] Configure `research-analysis` environment with required reviewers.
- [ ] Restrict environment deployment to approved branches.
- [ ] Enable secret scanning/push protection.
- [ ] Enable Dependabot alerts and dependency review.
- [ ] Configure least-privilege repository collaborators.
- [ ] Verify hosted/self-hosted runner boundary.

## Staging gate

- [ ] Generate an exact approved manifest.
- [ ] Stage only approved files.
- [ ] Inspect staged diff.
- [ ] Run `git diff --cached --check`.
- [ ] Run full and public-CI tests.
- [ ] Verify no datasets, outputs, registry, notebook, local environment, key,
  token, or private audit report is staged.
- [ ] Record the staged commit hash candidate.

## Initial commit

Only after all gates pass:

```powershell
git switch -c main
# Add exact approved paths only
git add -- <EXACT_APPROVED_FILE_PATHS>
git diff --cached --name-only
git diff --cached --check
git commit -m "Initial controlled public release"
git remote add origin https://github.com/<VERIFIED_OWNER>/<VERIFIED_REPOSITORY>.git
git push -u origin main
```

The placeholders must not be replaced with an invented owner or repository.
