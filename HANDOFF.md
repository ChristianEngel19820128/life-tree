# Life Tree – Development Handoff

## Current working context

- Repository: ChristianEngel19820128/life-tree
- Development branch: `develop`; reference branch: `main`.
- Read [AGENTS.md](AGENTS.md), [WORKFLOW.md](WORKFLOW.md) and the applicable Space rules; verify actual HEAD.
- Last verified baseline before the process-review implementation: develop `a0a4fc0a92c43e34c1e3eb6944ca23b9363f1f13`; main `d005fd213f353b835608d408e92a31519143bd9f`.

## Current status

Phase A and B.1–B.4 are complete. [PROJECT.md](PROJECT.md) was consolidated and accepted at `97bd7a0`. The consolidated knowledge remains in Chapter 10 of Life Tree – Wissenstransfer, revision 14. The historical concept archive is supplementary.

The process review is concluded by explicit owner approval of the three revised working-rule documents and the limited standing authorization for documentation and handoff maintenance defined in WORKFLOW.md. This change replaces AGENTS.md and introduces WORKFLOW.md. The Space working rules were updated to version 2.0 (revision 3).

The revised process is to be evaluated through practical use in B.4 rather than further theoretical refinement. See the [previous handoff](https://github.com/ChristianEngel19820128/life-tree/blob/a0a4fc0a92c43e34c1e3eb6944ca23b9363f1f13/HANDOFF.md) for prior acceptance results and the process-review history.

B.4 is complete. [GLOSSARY.md](GLOSSARY.md) contains 29 domain terms in six thematic groups, with an alphabetical index. All six work packages were confirmed. The integrated review at [6711ada](https://github.com/ChristianEngel19820128/life-tree/commit/6711adae5196afe662a38f60645f147cc42dcf5a) found no material conflicts with the project or technical specifications. The owner confirmed all five acceptance points (5/5): readability on GitHub, understandable definitions, domain correctness, appropriate scope and explicit open questions. Overall result: accepted including three clarifications to Statement (F31), Historical truth (F30) and Source (F24), incorporated in the closing commit. No additional observations were reported.

The glossary is the authoritative location for the confirmed detailed domain principles; unresolved modeling and implementation questions remain open. See the [pre-acceptance handoff](https://github.com/ChristianEngel19820128/life-tree/blob/6711adae5196afe662a38f60645f147cc42dcf5a/HANDOFF.md) for the individual work-package outcomes. Separate physical database tables and relational junction tables were discussed as illustrative solutions, not approved architecture.

B.5 is in progress. B.5.1 has been approved and documented in [TECHNICAL.md](TECHNICAL.md), section 1. The dynamic version and maintenance strategy supersedes F60–F62 of the historical knowledge transfer; Python and PostgreSQL remain binding foundations. PostgreSQL 16 was reported as the original test environment version, not a permanent compatibility baseline. Concrete approved versions and compatibility test results remain open.

B.5.2 has been consolidated in TECHNICAL.md, section 2. The web application and primarily private self-hosted operating model are confirmed; concrete component architecture, frameworks and deployment topology remain open. On 2026-12-03, the owner confirmed targeted refinements of PROJECT.md and GLOSSARY.md arising from recollection of the original concept and further discussion: purpose and scope (object-related comments, no general chat or social media), small private projects as the design orientation, manageable setup and maintenance, personal data control and data protection by design and by default under applicable European and German requirements. These are current confirmed refinements, not a claim that the historical conversation has been fully reconstructed. B.4 remains accepted; the glossary gained its 30th entry during that refinement. The trust commitment is not an absolute security guarantee; the precise threat model and acceptable residual risks remain open. No particular encryption or key-management approach has been approved.

B.5.3 is complete at the requirement-consolidation level. TECHNICAL.md section 4 records protection in transit, at rest and during authorized processing, operator-access restrictions, metadata protection and recovery. The project-specific master key, individually wrapped key copies, field-level and database-side encryption, opaque on-demand tables, encrypted project index and keyed search indexes are documented as investigation candidates only. GLOSSARY.md now contains 31 entries, including Observer, and records the confirmed refinements to family tree views, preferred statements, comment access and on-demand information objects. The owner's recollection of the possible 3D family tree view is retained as an open visualization investigation under Family tree, not an implementation commitment. The threat model, access controls and acceptable leakage remain to be established; no technical tests have been performed.

B.5.4 is complete at the requirement-consolidation level. TECHNICAL.md section 5 records exact and prefix text search, year-based temporal candidate selection, advanced combined search, relationship and information-quality queries, including selection of family tree excerpts, and activity feedback for longer computations. Investigation candidates include one-to-three-character keyed prefix indexes, HMAC-SHA-256, optional final-character indexing, keyed year tokens, a single search field with space-separated terms and explicit operators `&`, `|` and `*`. Detailed query semantics, domain scope, index implementation, acceptable leakage and performance limits remain open. Evaluation must include the necessary decryptions as well as response times. No application or security tests have been performed.

[BACKLOG.md](BACKLOG.md) was introduced by explicit owner approval to capture ideas and recollections outside the current work package. Its first two entries concern genealogical timelines and family migration, and light/dark interface themes with default automatic time-based switching and optional sunrise/sunset switching. Review at suitable work-package boundaries; no parallel implementation is authorized.

B.5.5 is in progress. TECHNICAL.md sections 2 and 6 record the owner's confirmed scope of Python backend and PostgreSQL as the sole supported database system, manageable Windows/Linux self-hosting and simpler startup. The owner reports successful prior Windows testing with XAMPP and manual PowerShell startup of the Python application; local verification remains pending. Inspection of app.py at 4abb378 confirms the Flask/psycopg and inline HTML/CSS experiment. Standards-based browser frontend and visualization performance experiments remain candidates; optional 3D rendering must be assessed for smooth interaction if pursued. Prior game-development performance experience motivates benchmarking but is not a Life Tree test result. Proposed general development and testing principles remain to be accepted; the concrete toolchain, packaging and local inventory remain open.

## Evidence and open limitations

No application or security tests were performed as part of the knowledge consolidation or the working-rule revision. The Space working-rule update was read back before the repository change.

The complete historical development conversation is unavailable. Detailed domain specifications remain incomplete. The Python experiment does not establish a binding architecture. The local test environment requires practical investigation. Security architecture and the combined feasibility of encryption and SQL-based searchability remain unverified.

## Next concrete step

**B.5.5 – Consolidate development and testing environment.**

Review the proposed general development and testing principles in TECHNICAL.md section 6 with the owner and conclude B.5.5. The reported local environment, source inspection and platform/startup objectives have been recorded. Continue with B.6 and B.7 after B.5.5; practical inventory, toolchain selection and testing remain Phase C work.

Further tasks are tracked in [TODO.md](TODO.md). This handoff is not an implementation authorization; the limited documentation authorization and explicit READ-ONLY restrictions are governed by WORKFLOW.md.
