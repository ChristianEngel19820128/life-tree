# Life Tree – Development Handoff

## Current working context

- Repository: ChristianEngel19820128/life-tree
- Development branch: `develop`; reference branch: `main`.
- Read [AGENTS.md](AGENTS.md), [WORKFLOW.md](WORKFLOW.md) and the applicable Space rules; verify actual HEAD.
- Last verified baseline before the process-review implementation: develop `a0a4fc0a92c43e34c1e3eb6944ca23b9363f1f13`; main `d005fd213f353b835608d408e92a31519143bd9f`.

## Current status

Phase A and B.1–B.3 are complete. [PROJECT.md](PROJECT.md) was consolidated and accepted at `97bd7a0`. The consolidated knowledge remains in Chapter 10 of Life Tree – Wissenstransfer, revision 14. The historical concept archive is supplementary.

The process review is concluded by explicit owner approval of the three revised working-rule documents and the limited standing authorization for documentation and handoff maintenance defined in WORKFLOW.md. This change replaces AGENTS.md and introduces WORKFLOW.md. The Space working rules were updated to version 2.0 (revision 3).

The revised process is to be evaluated through practical use in B.4 rather than further theoretical refinement. See the [previous handoff](https://github.com/ChristianEngel19820128/life-tree/blob/a0a4fc0a92c43e34c1e3eb6944ca23b9363f1f13/HANDOFF.md) for prior acceptance results and the process-review history.

B.4 is in progress. The glossary location and compact entry structure have been agreed. B.4.1 (persons and genealogical identity) has been confirmed and documented in [GLOSSARY.md](GLOSSARY.md), including intentional project-specific person representations, collaboration-only cross-project matching and consolidation of information without unifying person objects. Separate physical database tables remain a proposed implementation, not an approved architecture.

B.4.2 has been consolidated in the glossary, including relationships as independent information with their own properties, typed connections, the distinction between the genealogical information network and the person relationship network, and family trees as views. Directly recorded and derived relationships are documented as working definitions. Property and source allocation, derivation rules and physical storage remain open. A relational junction table was discussed as an illustrative implementation, not an approved database schema.

B.4.3 has been confirmed and consolidated in GLOSSARY.md. Distinct genealogical matters retain independent information objects even when their values match; statements concerning the same matter may reference a common information object when their contents agree. Corrections must not unintentionally affect other matters. Independently originated statements remain distinguishable, and statement content is not defined as an additional object type at this stage. Property and source allocation, correction and versioning remain open.

B.4.4 has been confirmed and consolidated in GLOSSARY.md. Sources can be associated with statements and supplemented by specific source locations. Evidence is not defined as an additional object type at this stage. Source dependencies and the distinction between evidence, preferred statements and historical truth are documented. Detailed source associations and source management remain open.

B.4.5 has been confirmed and consolidated in GLOSSARY.md. Every participating user must have an associated genealogical person in the respective project, without requiring a family relationship to other persons. Genealogical persons may exist without users, and an association alone does not grant specific permissions. Cardinality, invitations and authorization details remain open.

B.4.6 has been confirmed and consolidated in GLOSSARY.md. The project, responsible person, administrators, successor, installation operator, software developer, project roles and permissions are defined. Organizational responsibility, operational administration and concrete permissions remain distinct; detailed authorization, succession and legal questions remain open. All six glossary work packages are now documented; the final integrated review of B.4 remains pending.

## Evidence and open limitations

No application or security tests were performed as part of the knowledge consolidation or the working-rule revision. The Space working-rule update was read back before the repository change.

The complete historical development conversation is unavailable. Detailed domain specifications remain incomplete. The Python experiment does not establish a binding architecture. The local test environment requires practical investigation. Security architecture and the combined feasibility of encryption and SQL-based searchability remain unverified.

## Next concrete step

**B.4 – Final integrated review of the domain glossary.**

Review GLOSSARY.md against the confirmed results of B.4.1–B.4.6, Chapter 10 of the knowledge transfer (especially F09–F44 and F47), and PROJECT.md. Check coverage, terminology, consistency, documentation boundaries, index links and explicit treatment of open questions. Obtain joint acceptance before marking B.4 complete and proceeding to B.5. Apply the revised working rules in practice and address process issues only when justified.

Further tasks are tracked in [TODO.md](TODO.md). This handoff is not an implementation authorization; the limited documentation authorization and explicit READ-ONLY restrictions are governed by WORKFLOW.md.
