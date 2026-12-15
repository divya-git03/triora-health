# TRIORA Maintainer Ownership Declaration — Draft for Review

**DRAFT — NOT A LICENSE, WARRANTY, OR SUBSTITUTE FOR LEGAL ADVICE**

This form records facts and decisions for a proposed source-code release. It
does not presume that the signer owns any work or authorize publication until
the signer verifies the statements and signs the exact release scope.

## Proposed release scope

- Project: TRIORA research-data ingestion, validation, provenance, and
  exploratory-analysis software.
- Proposed license: Apache License 2.0, subject to separate explicit
  authorization.
- Exact file scope: **not yet fixed**. Attach the final release manifest with
  exact paths and SHA-256 hashes after the file approvals in
  `TRIORA_MAINTAINER_FILE_APPROVAL_REGISTER.md` are complete.
- Excluded: all original datasets, processed copies, patient-level records,
  derived and historical research outputs, registries, notebooks, local
  environments, and restricted data-processing scripts, including
  `notebooks/analysis/adenomyosis_cleaning.py`.

## Ownership categories — verify separately

### 1. Software authored by the maintainer

Previously recorded maintainer statement: TRIORA was independently developed
by the maintainer, who reports being the sole human source-code developer.
That statement is evidence of the maintainer's account, not independent proof
of copyright ownership, authorship of every line, or authority to license
every file.

The signer must identify which exact files they personally authored or
contributed to, and must confirm they have authority to grant rights in those
contributions. Do not treat all repository files as maintainer-authored simply
because the maintainer reports sole human development.

**Maintainer's file-level authorship statement (complete or amend):**

> I reviewed the attached exact file list. For each file I marked `APPROVE`, I
> identify my contribution and confirm that, to the best of my knowledge, I
> have authority to license that contribution. I have separately disclosed
> any third-party, employer, institution, funder, contractor, or other
> contributor material that I know is present. Files not approved are not
> included in the proposed public release.

### 2. AI-assisted code and documentation

AI coding assistance was disclosed during development. The provenance review
records AI-assisted creation or modification for the 24 proposed software,
test, and workflow files. Release-preparation documents were also created or
edited with AI assistance; the exact historical human/AI contribution split
is not recorded for every document.

AI assistance is not itself proof of third-party ownership, originality, or
publication authority. The signer must review each exact file, confirm the
intended content, identify any known reproduced or adapted third-party
material, and decide whether to approve its publication. This declaration
does not certify that an AI system transferred rights or that every
jurisdiction treats AI-assisted authorship identically.

**AI-assisted file decision:** See the individual rows in
`TRIORA_MAINTAINER_FILE_APPROVAL_REGISTER.md`. Do not sign a blanket approval
in place of those decisions.

### 3. Third-party dependencies and services

Python packages in `requirements-py312.lock` are separate dependencies and
are not asserted to be maintainer-owned. Their versions, license evidence, and
notices are recorded in `TRIORA_DEPENDENCY_LICENSE_AUDIT.md`. Any package
source or binary distribution remains subject to that package's own terms.
GitHub Actions are external services/actions referenced by workflow files and
are not asserted to be maintainer-owned.

The proposed TRIORA license must not be applied to third-party dependencies,
datasets, or external services. If any dependency material is copied or
bundled into TRIORA, its origin and license must be separately recorded and
approved.

### 4. External human contributions

Previously recorded maintainer statement: no other human code contributors
are known. The local repository has no usable commit history, tracked files,
or remote from which this statement can be independently verified.

The signer must check for contributions from collaborators, contractors,
students, reviewers, consultants, generated templates, institutional
repositories, pull requests, or other people. For each contribution, record
the contributor, file/path, date/source, permission or assignment evidence,
and required attribution. If no such contribution exists, the signer should
state that after reasonable review; do not infer it from missing Git history.

### 5. Employer, institution, funder, and contractual rights

Previously recorded maintainer statement: the work was not developed under a
college, employer, or institutional project. No employment, funding,
consulting, grant, data-use, invention-assignment, or other contract was
reviewed for this declaration.

The signer must confirm whether any employer, institution, funder, contract,
grant, collaboration, data agreement, or policy could affect ownership or
publication of the exact selected files. If uncertain, do not sign the
authorization; obtain appropriate legal or institutional review.

### 6. Research data and outputs

The maintainer has stated that the original research datasets belong to
separate sources and are not theirs to redistribute. This declaration grants
no rights to PCOS, thyroid, endometriosis, or adenomyosis datasets, samples,
processed copies, patient-like records, row-level or historical outputs,
registries, or data-derived plots and tables. Keep those files excluded even
if code rights are later confirmed.

Research-use permission and redistribution permission remain separate. The
dataset permission register remains authoritative for current status.

## Explicit license authorization — leave unsigned until verified

I, the undersigned, state that:

- Legal copyright-holder name or authorized entity: **[TO BE PROVIDED]**
- Basis for authority to license the attached exact files:
  **[TO BE DOCUMENTED]**
- Intended license: **Apache License 2.0**
- Exact release manifest/date/hash: **[TO BE ATTACHED AFTER FILE APPROVAL]**
- Third-party contributions/materials disclosed:
  **[LIST OR STATE NONE AFTER REVIEW; DO NOT GUESS]**
- Employer/institution/funder/contract restrictions reviewed:
  **[YES / NO / NOT APPLICABLE; PROVIDE BASIS]**
- I authorize the rights holder's approved TRIORA contributions in the
  attached file list to be distributed under Apache-2.0:
  **[YES / NO — EXPLICIT SELECTION REQUIRED]**
- Required attribution/NOTICE decisions:
  **[LIST VERIFIED OBLIGATIONS OR STATE NONE AFTER REVIEW]**

Authorized signer's legal name: ______________________________

Capacity/authority (if signing for an entity): ______________________________

Signature: __________________________________ Date: ______________________

## Conditions and limits

- Do not use this draft as an active software license or publish it as one.
- A signature does not approve files marked `EXCLUDE` or not individually
  approved in the register.
- A material change to an approved file requires renewed approval.
- Do not sign if ownership, source provenance, contribution authority, or
  contractual rights are uncertain.
- Create an active `LICENSE` only after all conditions are verified and the
  complete unmodified Apache-2.0 text is obtained from the authoritative
  Apache Software Foundation source:
  <https://www.apache.org/licenses/LICENSE-2.0>
- Do not create a `NOTICE` unless verified attribution/notice requirements
  call for one or the rights holder elects to add accurate content.
