# Life Tree – Development Handoff

## Current working context

- Repository: ChristianEngel19820128/life-tree
- Development branch: `develop`; reference branch: `main`.
- Read [AGENTS.md](AGENTS.md), [WORKFLOW.md](WORKFLOW.md) and the applicable Space rules; verify actual HEAD.
- The previous approved reference on main was `d005fd213f353b835608d408e92a31519143bd9f`.

## Current status

Phase A and B.1–B.6 are complete. [TODO.md](TODO.md) reflects the consolidated work packages and remaining investigations. The historical knowledge transfer remains in Chapter 10 of Life Tree – Wissenstransfer, revision 14. Subsequent owner-approved refinements are recorded in the repository; the historical transfer is supplementary, not a substitute for the current specifications.

- B.3: [PROJECT.md](PROJECT.md) establishes the project purpose, domain foundations, primarily private self-hosting, privacy and trust objectives. Subsequent refinements include personal data control, purpose-specific comments rather than social networking, and small private projects as the design orientation.
- B.4: [GLOSSARY.md](GLOSSARY.md) accepted following the integrated review at [6711ada](https://github.com/ChristianEngel19820128/life-tree/commit/6711adae5196afe662a38f60645f147cc42dcf5a), with 5/5 acceptance points and three confirmed clarifications. Subsequent refinements brought the glossary to 31 terms, including Observer and Comment thread, and clarified family tree views, preferred statements and on-demand information objects.
- B.5: All five technical work packages are complete at the requirement-consolidation level in [TECHNICAL.md](TECHNICAL.md). Python and PostgreSQL are confirmed, with PostgreSQL as the sole supported database system and a dynamic version strategy superseding historical F60–F62. Windows/Linux self-hosting, simple setup, security and search requirements, and reproducible development/testing principles are confirmed. Concrete frameworks, schemas, encryption and search mechanisms, packaging and versions remain open.
- B.6: The development plan and handoff have been reconciled with the consolidated requirements. [BACKLOG.md](BACKLOG.md) retains two active entries: genealogical timeline and family migration, and light/dark themes with automatic switching. Both remain pending clarification; review them at suitable work-package boundaries. Optional 3D visualization remains an investigation candidate in GLOSSARY.md.

The owner-approved process review established AGENTS.md, WORKFLOW.md and the limited documentation authorization. Space rules version 2.0 (revision 3) were previously verified. See the [previous handoff at d899079](https://github.com/ChristianEngel19820128/life-tree/blob/d899079cb048998e5f8b4a11a547a4140f4f2e36/HANDOFF.md) for individual B.5 work-package outcomes and earlier acceptance/process history.

## Evidence and open limitations

No application or security tests were performed as part of knowledge consolidation. The owner reports successful prior local Windows testing with XAMPP and manual PowerShell startup. Source inspection at 4abb378 confirmed the Flask/psycopg and inline HTML/CSS connectivity experiment; local versions, configuration and runtime behavior remain unverified. The complete historical development conversation is unavailable. Detailed domain model, threat model, security architecture and combined feasibility of encryption and SQL-based searchability remain unresolved.

## Next concrete step

**B.7 – Review the consolidated project foundations.**

Review PROJECT.md, GLOSSARY.md, TECHNICAL.md, TODO.md, HANDOFF.md and BACKLOG.md for consistency, traceability, confirmed versus open status, and readiness for Phase C. Record material findings and obtain owner acceptance before closing Phase B. Do not treat the review as implementation authorization or approval of any architecture. Phase C covers practical local inventory and reproduction of the existing experiment.

Further tasks are tracked in [TODO.md](TODO.md). The limited documentation authorization and explicit READ-ONLY restrictions are governed by WORKFLOW.md.
