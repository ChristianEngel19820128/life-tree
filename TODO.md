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

## Phase D – Domain model and security foundations

- [ ] Consolidate the requirements relevant to the initial implementation scope.
- [ ] Investigate the domain model and its technical representation.
- [ ] Establish the security threat model.
- [ ] Investigate encryption, key management, protected metadata, operator trust boundaries and recovery.
- [ ] Investigate SQL-based searchability of encrypted information, including prefix and temporal indexes, combined queries, relationship traversal and information-quality filters; evaluate correctness, decryption scope, performance and leakage.
- [ ] Investigate authentication and authorization, including personal data controls and observer/comment permissions.
- [ ] Define a small, verifiable initial implementation scope.

## Planning principles

The detailed sequence of later investigations remains subject to joint review.

Review [BACKLOG.md](BACKLOG.md) at suitable work-package boundaries. Its active entries remain pending clarification and do not authorize implementation. The optional 3D family tree investigation remains an open question in GLOSSARY.md; visualization performance criteria are addressed in TECHNICAL.md.

Additional tasks identified during investigations must not automatically become active parallel work assignments.

Completed tasks must not be reopened without a specific reason.
