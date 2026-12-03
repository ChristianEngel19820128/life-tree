# Life Tree – Development Handoff

## Current working context

- Repository: ChristianEngel19820128/life-tree
- Development branch: `develop`; reference branch: `main`.
- Read [AGENTS.md](AGENTS.md), [WORKFLOW.md](WORKFLOW.md) and the applicable Space rules; verify actual HEAD.
- The previous approved reference on main was `d005fd213f353b835608d408e92a31519143bd9f`.

## Current status

Phases A, B and C are complete at their agreed scopes. The targeted pre-Phase D backlog consolidation has been performed within the owner-approved transfer scope on 2026-12-04; final review of this consolidation is pending. Phase D itself remains open. Phase C was accepted by the owner on 2026-12-03; practical Linux verification is explicitly deferred. [TODO.md](TODO.md) reflects the consolidated work packages and remaining investigations. The historical knowledge transfer remains in Chapter 10 of Life Tree – Wissenstransfer, revision 14. Subsequent owner-approved refinements are recorded in the repository; the historical transfer is supplementary, not a substitute for the current specifications.

- B.3: [PROJECT.md](PROJECT.md) establishes the project purpose, domain foundations, primarily private self-hosting, privacy and trust objectives. Subsequent refinements include personal data control, purpose-specific comments rather than social networking, and small private projects as the design orientation.
- B.4: [GLOSSARY.md](GLOSSARY.md) accepted following the integrated review at [6711ada](https://github.com/ChristianEngel19820128/life-tree/commit/6711adae5196afe662a38f60645f147cc42dcf5a), with 5/5 acceptance points and three confirmed clarifications. Subsequent refinements added Observer and Comment thread and clarified family tree views, preferred statements and on-demand information objects; pre-Phase D consolidation further extends the domain requirements.
- B.5: All five technical work packages are complete at the requirement-consolidation level in [TECHNICAL.md](TECHNICAL.md). Python and PostgreSQL are confirmed, with PostgreSQL as the sole supported database system and a dynamic version strategy superseding historical F60–F62. Windows/Linux self-hosting, simple setup, security and search requirements, and reproducible development/testing principles are confirmed. Concrete production frameworks, schemas, encryption and search mechanisms, and packaging remain open. The subsequently approved Windows development version baseline is recorded in TECHNICAL.md.
- B.6: The development plan and handoff were reconciled with the consolidated requirements. The subsequent pre-Phase D backlog review covered 18 entries; packages 1–4 were accepted by the owner at the requirements level. Package 5 transfers nine entries in full and two in part, leaving nine active entries. See the [pre-transfer backlog](https://github.com/ChristianEngel19820128/life-tree/blob/61290f989a3b070bcceb3886aeb2437a6796f5bf/BACKLOG.md) for detailed decision history and [BACKLOG.md](BACKLOG.md) for remaining proposals. No implementation or production architecture follows from the transfer.

- B.7: Integrated documentation review at [ce741c2](https://github.com/ChristianEngel19820128/life-tree/commit/ce741c212a9c8ea2cc7bde521731f5bb736b0f66) found no material inconsistencies, 31/31 valid glossary index entries and no missing local Markdown targets. The owner accepted the review and the two minor corrections: README documentation links and full-value verification for exact searches regardless of query length. Phase B is accepted as a consolidated requirements baseline, not a complete design or validated implementation.

The owner-approved process review established AGENTS.md, WORKFLOW.md and the limited documentation authorization. Space rules version 2.0 (revision 3) were previously verified. At B.7 acceptance on 2026-12-03, the owner reported that the revised workflow had proven effective in practice, with focused discussion, productive exploration of requirements and a perceived substantial productivity improvement. This is qualitative owner feedback, not a timed or quantitatively measured comparison. Retain the current working rules; their effectiveness across future chats remains to be evaluated through continued use. See the [previous handoff at d899079](https://github.com/ChristianEngel19820128/life-tree/blob/d899079cb048998e5f8b4a11a547a4140f4f2e36/HANDOFF.md) for individual B.5 work-package outcomes and earlier acceptance/process history.

## Evidence and open limitations

Phase C established a separate Windows development reference environment, accepted by the owner on 2026-12-03. See [TECHNICAL.md](TECHNICAL.md), sections 1 and 6, for the approved versions, installation procedure, local evidence and limitations. The original PostgreSQL 16/XAMPP experiment is retained as a comparison baseline. The new environment uses Python 3.15.2, PostgreSQL 19.0 on IPv4 loopback port 5433, Flask 3.1.3, psycopg 3.3.9, Waitress 3.0.2 and UTF8, with separate development and guarded integration-test databases. Manual documented installation is the approved development approach; production framework and packaging choices remain open.

The owner reported 8/8 manual C.1 checks passed, direct verification of four synthetic rows after correction of the psql client encoding, and 14/14 automated tests passed (11 isolated, 3 PostgreSQL integration, including rollback cleanup) for the test package at develop revision 8a12a20. These are owner-executed results, not agent-executed tests. The exact local checkout was not independently verified. GitHub Desktop Fetch/Pull is the owner's normal local update procedure.

The owner accepted the documentation/static Windows/Linux setup investigation and deferred practical Linux verification. No Linux installation or test was performed; no distribution or tester is committed. Later Linux acceptance criteria are recorded in TECHNICAL.md section 6 and the deferred validation item in TODO.md. Production ACLs, supported operating environment, final deployment/security design and actual Internet readiness remain open. No external exposure or real personal data is permitted in the current experiment. The complete historical development conversation is unavailable. Detailed domain model, threat model, security architecture and combined feasibility of encryption and SQL-based searchability remain unresolved.

## Next concrete step

**Review package 5 consolidation, then begin D.1 – Requirements relevant to the initial implementation scope (subject to owner acceptance).**

The owner authorized consolidation of PROJECT.md, GLOSSARY.md, TECHNICAL.md, TODO.md, BACKLOG.md and HANDOFF.md on develop. Confirmed findings from packages 1–4 and the cross-cutting audit requirement are transferred to the responsible specifications, with remaining investigations in those specifications and D.1–D.7. Nine active backlog entries remain: BL-001/002/003/004/009/010/015/016/017. The earlier BL-013 misunderstanding is resolved: the fallback account is exclusively for system-administrator access recovery, not project succession or project keys.

The PostgreSQL documentation for role delegation, SQL logging, activity monitoring and pgcrypto security limitations was directly reviewed on 2026-12-04; see TECHNICAL.md section 4 for findings. This is documentation review, not executed SQL or security tests. Phase C owner-reported test evidence and the deferred Linux validation are unchanged.

Review transfer coverage and the remaining work with the owner. After acceptance, use the consolidated specifications to establish the requirements relevant to a small initial scope in D.1; do not resolve open architecture or security decisions prematurely. All Phase D tasks remain unchecked. No code change, implementation, installation, external exposure, real-data use, framework selection, working-rule changes, Space edits or merge into main is authorized.

Further tasks are tracked in [TODO.md](TODO.md). The limited documentation authorization and explicit READ-ONLY restrictions are governed by WORKFLOW.md.
