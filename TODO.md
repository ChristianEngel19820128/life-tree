# Life Tree – Development Plan

## Purpose

This document tracks planned work and open investigations.

An item in this document does not constitute authorization to implement changes.

The working rules in AGENTS.md apply to all tasks.

The current concrete work step is defined in HANDOFF.md.

## Phase A – Working foundations

- [x] Inspect the existing repository.
- [x] Evaluate established development workflows.
- [x] Establish and approve AGENTS.md.
- [x] Establish and approve the Space working rules.
- [x] Verify the initial working context across chat modes.

## Initial repository baseline

- [x] Establish the initial documentation structure.
- [x] Review and verify the documentation baseline.
- [x] Obtain separate approval for the initial merge into main.
- [x] Establish the first reference state on main.

## Phase B – Knowledge consolidation

- [x] B.1 – Inventory existing project knowledge in the Space.
- [x] B.2 – Reconcile confirmed decisions, hypotheses and open questions.
- [x] B.3 – Consolidate PROJECT.md.
- [x] B.4 – Consolidate the domain glossary and requirements.
- [x] B.5 – Consolidate TECHNICAL.md.
- [x] B.6 – Update TODO.md and HANDOFF.md.
- [x] B.7 – Review the consolidated project foundations.

## Phase C – Technical inventory (completed 2026-12-03)

- [x] Investigate and document the existing local test environment.
- [x] Document installed Python and PostgreSQL versions, dependencies, configuration and startup procedures; distinguish the existing environment from the future approved version baseline.
- [x] Plan and establish a separate reproducible Windows reference test environment; preserve the existing experiment as a comparison baseline. Tested versions and owner approval recorded in TECHNICAL.md. Cross-platform verification remains open.
- [x] Review and reproduce the existing connectivity experiment with synthetic data (Windows reference environment; owner-reported manual, configuration and direct database checks passed).
- [x] Establish suitable test data and testing procedures (shared synthetic fixtures, 11 isolated and 3 guarded PostgreSQL integration tests passed on the Windows reference environment; manual acceptance procedure documented).
- [x] Identify missing technical prerequisites and investigate a reproducible, low-effort Windows/Linux setup (documentation and static assessment accepted; practical Linux verification deferred).

Deferred validation (not a prerequisite for Phase D):

- [ ] Execute practical Linux installation and acceptance tests at a suitable later project stage, against the then-current revision and the criteria in TECHNICAL.md section 6. No distribution, tester or date is committed.

## Pre-Phase D backlog consolidation (completed at requirements-transfer level)

- [x] Clarify and transfer accepted requirements from the four backlog work packages; retain unresolved technical investigations and later feature proposals in their responsible locations. Owner-approved transfer scope recorded on 2026-12-04. See the [pre-transfer backlog](https://github.com/ChristianEngel19820128/life-tree/blob/61290f989a3b070bcceb3886aeb2437a6796f5bf/BACKLOG.md) for original entry IDs and detailed decision history.

## Phase D – Domain model and security foundations

- [x] D.1 – Consolidate requirements relevant to the initial implementation scope using PROJECT.md, GLOSSARY.md and TECHNICAL.md; distinguish binding requirements, investigation candidates, dependencies and later features. Review the remaining backlog as relevant without prematurely accepting proposals.
- [x] D.2 – Investigate the domain model and technical representation, including person/user/project identity, statements and revisions, independent provenance, sources and protected files, file associations and lifecycle, project-local binary storage, logical file objects and authorized duplicate review/consolidation, temporal/geographical precision, stable types and customizable labels, invitation objects, founding states, succession and shadow mode, administrative rule visibility and scoped source submission, visibility rules and visibility stewardship (including multi-person information and reduced-detail representations). Evaluate the preferred uniform encrypted object representation, independently identifiable relationships, organizational metadata and protected network representations; justify any specialized tables. Evaluate database/table allocation, one PostgreSQL schema per project versus shared structures, consistent relationships and schema-to-schema comparison, approved updates and full consolidation (identity, reference and provenance mapping, validation, shadow-state lifecycle and final deletion); no schema is predetermined.
- [x] D.3 – Establish the threat model, including installation-operator trust boundaries, active privileged interference, insecure or changed effective configuration (including public schema and role/search-path risks), self-check manipulation, software release/build/dependency and delivery integrity, limits of independent verification and remote-attestation trust assumptions, identity and project-context leakage, semantic and structural metadata (including schema/catalog exposure, administrative versus genealogical protection boundaries, graph topology, organizational timestamps, search-index metadata and visibility/stewardship metadata), inference from restricted objects and derived views, alternative access paths, work-context disclosure and inadvertent presentation exposure, stale authority/key access and concurrent authorization changes, administrative rule disclosure/integrity, cooperation discovery/contact metadata, installation-wide communication and profile-transition leakage and cross-project comparison/migration/shadow-state exposure (including scope, result disclosure, restriction conflicts and temporary key access), file/preview exposure, duplicate-token equality and upload-based existence inference, residual deleted content and recoverable key copies (including WAL and backups), restoration rollback and loss of current security decisions, backup corruption/rotation and scope consistency, standard-export disclosure/loss and protected inter-installation migration risks, logging and audit exposure, authenticated object/context integrity and rollback, transaction/concurrency consistency, untrusted input and file/import handling, shared-resource exhaustion and failure isolation, upgrade/rollback risks, and acceptable residual risks.
- [ ] D.4 – Investigate encryption, key management, protected metadata, operator-independent confidentiality, backup/restore and recovery (including separate system emergency access and project-key recovery, independent system/project backups and schedules, approximately three system generations as a configurable candidate, backup integrity and test restores, protected recovery before release, independent security-state freshness evidence, standard export and protected migration packages), protected files and performance/limits, and audit/diagnostic protections. Evaluate processing location, authenticated encryption and context binding, replay/rollback limitations, key handling, authorization bootstrap dependencies, audit tamper resistance and independent recovery against destruction, project-specific restoration consistency, safe defaults, effective configuration verification, affected-user warnings, independent verification candidates and check limitations (authenticated release manifests/artifacts, trust anchors, local versus external checks and optional attestation). Investigate separate administrative and genealogical cryptographic protection domains and a distinct protection context for optional installation-wide communication, their relationship to search keys, and authorized cryptographic transformation during cross-project transfer, including shadow-state key custody and controlled final deletion/recovery without unintended reactivation. Compare network-protection mechanisms and assess protected reference and adjacency representations. Investigate technical and cryptographic enforcement of individual visibility and actual access restrictions within shared protection domains, including distinct observation/administrative context capabilities and revocation. Distinguish storage reclamation from secure destruction; investigate per-file keys and cryptographic erasure, TOAST/WAL and backup/key recovery implications, restoration consistency and maintenance resource impact. Investigate project-local protected file comparison tokens, key rotation and the compatibility of shared binary contents with individual access and erasure requirements.
- [ ] D.5 – Investigate SQL-based searchability of encrypted information, including prefix and temporal indexes, separate search-index tables versus in-object tokens with suitable native indexes, index consistency and maintenance, incomplete/uncertain dates, Unicode normalization, combined queries, relationship traversal over visible or protected network structures and information-quality filters, visibility-aware candidate selection and matching without inference through restricted information (including context-specific disclosure precision and authorized maintenance searches), and indexed file-duplicate candidate selection with protected comparison tokens, and scoped cross-project comparison and destination-context reindexing; evaluate correctness, transaction/index consistency, bounded query interpretation and resource use, decryption scope, performance and leakage. Preserve original values and semantic identity.
- [ ] D.6 – Investigate authentication and authorization, including invitations/recipient checks and role consent, project-context enforcement, distinct observation/explicit administrative contexts, context-specific authorization and transitions, direct and alternative access paths, session/request integrity, compromised credentials/sessions, authorization bootstrapping, revocation and concurrent operations, cooperation initiation without implicit project visibility or access (including optional installation board, targeted contact link and profile transitions), two-person cross-project approval and key prerequisites, scoped approval and disclosure/transfer authorization, consolidation authorization, organizational transition, shadow-state access and final deletion authority, succession transitions and emergency procedures, notifications, personal data controls, visibility-rule authority, distinction between disclosure restrictions and prohibitions on access/processing, authorized maintenance and post-death stewardship (life-status and kinship verification, eligibility, prior preferences, conflicting claimants, shared information, transition and revocation), observer/comment permissions, scoped own-source submission, rule readership/change authority and effective limits, file access and limits, authorized duplicate review and consolidation without implicit reading privileges, audit access, separate backup/restoration/export/migration authority, protected restoration release and current security-state reconciliation, scoped inter-installation transfer and recipient authorization, PostgreSQL delegation, bootstrap/routine privileges, system accounts and independent maintenance access (including least-privilege automatic/manual table maintenance without genealogical plaintext access). Evaluate schema/object privileges and safe name resolution (including public/PUBLIC), least-privilege security-check access, warning visibility and fail-closed handling of affected operations when mandatory prerequisites are violated, role-dependent access to administrative and genealogical protection domains (including observer restrictions), and authorization of cross-project transfers/migrations.
- [ ] D.7 – Define a small, verifiable initial implementation scope, including security prerequisites, dependency and feasibility findings, and acceptance criteria, with proportionate initial release/configuration verification and optional later independent verifier scope, and necessary system/project backup, restoration and recovery prerequisites distinct from later interchange/migration features. Investigate differences between private single-project and multi-project installations, optional installation-level communication and setup/transition implications without weakening project independence or requiring a central service. Assess design-specific residual risks against the intended deployment and record threat, adversary assumptions, protection, evidence and explicit acceptance decision; no risk acceptance follows from D.3. Derive verifiable requirements for input handling, transaction/concurrency integrity, resource isolation, error handling and safe updates appropriate to the selected scope. Establish the appropriate sequencing of later provisioning, administration, localization, visualization and attachment capabilities without presuming their full implementation in the first increment.

## Planning principles

The detailed sequence of later investigations remains subject to joint review.

Review [BACKLOG.md](BACKLOG.md) at suitable work-package boundaries. Its remaining active entries retain later feature proposals and partly relevant investigations; they do not authorize implementation. D.1 was accepted by the owner on 2026-12-09 at the requirements/dependency level. The review distinguished foundational model requirements, requirements to account for early, and later functional elaboration; these are not delivery priorities. The four thematic blocks covered the genealogical domain core, identity and project organization, security and technical foundations, and functional dependencies. The initial implementation scope remains to be determined in D.7. Guided provisioning, system administration, localization and protected files are confirmed requirements, with detailed architecture/automation and delivery sequence still open. Consider the remaining usability, preferences and HTTPS/deployment proposals where they affect the architectural prerequisites. The optional 3D family tree investigation remains an open question in GLOSSARY.md; visualization performance criteria are addressed in TECHNICAL.md.

Additional tasks identified during investigations must not automatically become active parallel work assignments.

Completed tasks must not be reopened without a specific reason.
