# Life Tree – Development Handoff

## Current working context

- Repository: ChristianEngel19820128/life-tree
- Development branch: `develop`; reference branch: `main`.
- Read [AGENTS.md](AGENTS.md), [WORKFLOW.md](WORKFLOW.md) and the applicable Space rules; verify actual HEAD.
- The previous approved reference on main was `d005fd213f353b835608d408e92a31519143bd9f`.

## Current status

Phases A and B are complete. [TODO.md](TODO.md) reflects the consolidated work packages and remaining investigations. The historical knowledge transfer remains in Chapter 10 of Life Tree – Wissenstransfer, revision 14. Subsequent owner-approved refinements are recorded in the repository; the historical transfer is supplementary, not a substitute for the current specifications.

- B.3: [PROJECT.md](PROJECT.md) establishes the project purpose, domain foundations, primarily private self-hosting, privacy and trust objectives. Subsequent refinements include personal data control, purpose-specific comments rather than social networking, and small private projects as the design orientation.
- B.4: [GLOSSARY.md](GLOSSARY.md) accepted following the integrated review at [6711ada](https://github.com/ChristianEngel19820128/life-tree/commit/6711adae5196afe662a38f60645f147cc42dcf5a), with 5/5 acceptance points and three confirmed clarifications. Subsequent refinements brought the glossary to 31 terms, including Observer and Comment thread, and clarified family tree views, preferred statements and on-demand information objects.
- B.5: All five technical work packages are complete at the requirement-consolidation level in [TECHNICAL.md](TECHNICAL.md). Python and PostgreSQL are confirmed, with PostgreSQL as the sole supported database system and a dynamic version strategy superseding historical F60–F62. Windows/Linux self-hosting, simple setup, security and search requirements, and reproducible development/testing principles are confirmed. Concrete frameworks, schemas, encryption and search mechanisms, packaging and versions remain open.
- B.6: The development plan and handoff have been reconciled with the consolidated requirements. [BACKLOG.md](BACKLOG.md) retains 14 active entries. BL-004–BL-014 capture further owner notes after Phase B acceptance: usability/workflows, invitations, internationalization, founding/activation, preferences, coats of arms, source attachments, database provisioning, system recovery roles and project-role groups. These are pending clarification, not approved implementation designs. Review at suitable work-package boundaries; a targeted backlog triage after Phase C and before Phase D is proposed so architecture-relevant entries can inform the planned requirements consolidation. Other entries may remain pending. The next Phase C step is unchanged. Optional 3D visualization remains an investigation candidate in GLOSSARY.md.

- B.7: Integrated documentation review at [ce741c2](https://github.com/ChristianEngel19820128/life-tree/commit/ce741c212a9c8ea2cc7bde521731f5bb736b0f66) found no material inconsistencies, 31/31 valid glossary index entries and no missing local Markdown targets. The owner accepted the review and the two minor corrections: README documentation links and full-value verification for exact searches regardless of query length. Phase B is accepted as a consolidated requirements baseline, not a complete design or validated implementation.

The owner-approved process review established AGENTS.md, WORKFLOW.md and the limited documentation authorization. Space rules version 2.0 (revision 3) were previously verified. At B.7 acceptance on 2026-12-03, the owner reported that the revised workflow had proven effective in practice, with focused discussion, productive exploration of requirements and a perceived substantial productivity improvement. This is qualitative owner feedback, not a timed or quantitatively measured comparison. Retain the current working rules; their effectiveness across future chats remains to be evaluated through continued use. See the [previous handoff at d899079](https://github.com/ChristianEngel19820128/life-tree/blob/d899079cb048998e5f8b4a11a547a4140f4f2e36/HANDOFF.md) for individual B.5 work-package outcomes and earlier acceptance/process history.

## Evidence and open limitations

No application or security tests were performed as part of knowledge consolidation. The owner reports successful prior local Windows testing with XAMPP and manual PowerShell startup. Source inspection at 4abb378 confirmed the Flask/psycopg and inline HTML/CSS connectivity experiment; local versions, configuration and runtime behavior remain unverified. The complete historical development conversation is unavailable. Detailed domain model, threat model, security architecture and combined feasibility of encryption and SQL-based searchability remain unresolved.

## Next concrete step

**Phase C – Technical inventory: establish the actual local environment.**

Begin with read-only inventory of the existing Windows test environment: installed Python/PostgreSQL versions, relevant dependencies, database connectivity and startup configuration. Record verified observations separately from the owner's reported earlier successful experiment. Use synthetic data for subsequent reproduction tests. The owner performs local checks when the agent cannot access the environment. Do not install, upgrade, migrate or change configurations without agreed scope. Phase D architecture and security decisions remain open.

Further tasks are tracked in [TODO.md](TODO.md). The limited documentation authorization and explicit READ-ONLY restrictions are governed by WORKFLOW.md.
