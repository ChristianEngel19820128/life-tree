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

B.5.2 has been consolidated in TECHNICAL.md, section 2. The web application and primarily private self-hosted operating model are confirmed; concrete component architecture, frameworks and deployment topology remain open. On 2026-12-03, the owner confirmed targeted refinements of PROJECT.md and GLOSSARY.md arising from recollection of the original concept and further discussion: purpose and scope (object-related comments, no general chat or social media), small private projects as the design orientation, manageable setup and maintenance, personal data control and data protection by design and by default under applicable European and German requirements. These are current confirmed refinements, not a claim that the historical conversation has been fully reconstructed. B.4 remains accepted; GLOSSARY.md now contains 30 entries. The trust commitment is not an absolute security guarantee; the precise threat model and acceptable residual risks remain open. No particular encryption or key-management approach has been approved.

## Evidence and open limitations

No application or security tests were performed as part of the knowledge consolidation or the working-rule revision. The Space working-rule update was read back before the repository change.

The complete historical development conversation is unavailable. Detailed domain specifications remain incomplete. The Python experiment does not establish a binding architecture. The local test environment requires practical investigation. Security architecture and the combined feasibility of encryption and SQL-based searchability remain unverified.

## Next concrete step

**B.5.3 – Consolidate security and trust requirements.**

Use Chapter 10 of the knowledge transfer (especially F49–F57), PROJECT.md section 6 and TECHNICAL.md section 4. Consolidate protection in transit, at rest and during authorized processing; distinguish the approved trust objectives from candidate encryption and key-management approaches. Clarify the operator threat model, protected metadata, residual risks and recovery requirements before treating a solution as approved. Continue with B.5.4 SQL-based searchability and B.5.5 development and testing environment after their respective discussions.

Further tasks are tracked in [TODO.md](TODO.md). This handoff is not an implementation authorization; the limited documentation authorization and explicit READ-ONLY restrictions are governed by WORKFLOW.md.
