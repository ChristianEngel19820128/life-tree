# Life Tree – Development Workflow

This document supplements [AGENTS.md](AGENTS.md) with project-specific working conventions.

## 1. Working Context

Repository: `ChristianEngel19820128/life-tree`

At the beginning of a new working context:

- Read AGENTS.md, WORKFLOW.md and the current HANDOFF.md.
- Verify the actual repository state.
- Consult the specifications and existing knowledge relevant to the task.
- Consult the [Life Tree Space](https://chatgpt.com/space/page_6af244bc1ae881918b4ea723285ee1ea) and its [workspace rules](https://chatgpt.com/space/page_23fa3d2cc9408191b3c5882c86453981), where accessible.

Disclose missing access and continue where the available information is sufficient.

HANDOFF.md defines the current work context. TODO.md provides the development plan. Neither constitutes authorization to implement changes.

## 2. Development and Version Control

Active development takes place on `develop`. The `main` branch contains explicitly approved reference states.

Changes to or merges into `main`, releases, publication and rewriting Git history require separate explicit approval.

Verify the relevant repository state before implementation.

Work in small, coherent increments. Commit messages describe the actual changes.

During continuous implementation, approximately 10–20 minutes between commits serves as an empirical reference for development progress, not a mandatory target.

Do not interrupt productive work or create artificial commits to satisfy this interval.

Keep relevant documentation current alongside the corresponding changes.

## 3. Investigation and Verification

Investigate suspected defects against relevant specifications, expected behavior, actual observations and available evidence.

Check existing findings where relevant and propose focused corrections.

Select verification methods and test coverage according to the affected functionality, dependencies and risks.

Bundle tests at meaningful work-package boundaries. Avoid routine repetition of unaffected tests.

The project owner performs local tests when the required environment is not accessible to the agent.

Use interactive test reports when they simplify collaborative testing. Include specific test points, a confirmation counter, a separate overall result, optional observations and explicit submission.

Partial test reports are valid. Unconfirmed test points are not automatically failures.

Use an equivalent text format when interactive controls are unavailable. A separate formal test report is not required for every minor change.

Repository layout: reserve root source/ for actual applications. Keep application quality-assurance tests under tests/ in meaningful subdirectories when needed, and independent technical feasibility experiments under tests/experiments/ grouped by subject and individual experiment. Preserve completed standalone experiments with their own internal paths, configuration/dependency references and explicit execution scope. Do not mix archived experiment code with actual application source or automatically run database integration experiments. Do not add empty-directory placeholders merely to establish a planned structure.

## 4. Documentation

| Document | Responsibility |
| --- | --- |
| AGENTS.md | Project-independent working rules |
| WORKFLOW.md | Project-specific working conventions |
| PROJECT.md | Project goals and domain requirements |
| GLOSSARY.md | Domain terminology and detailed domain principles |
| TECHNICAL.md | Technical specifications, decisions and findings; existing security investigations until explicitly transferred |
| SOURCE-ARCHITECTURE.md | Long-term source organization, component boundaries and structural design principles |
| SECURITY-CONCEPT.md | Technical security concept, evidence and protection limits; initially a documentation structure |
| SECURITY-GUIDE.md | User- and operator-facing security guidance; initially a documentation structure |
| HANDOFF.md | Current work context and next concrete step |
| TODO.md | Planned work and open investigations |
| BACKLOG.md | Temporarily captured ideas, recalled requirements and questions outside the current work package |
| README.md | Public project introduction |

Introduce additional documents only when justified and jointly agreed.

Update affected documentation within the corresponding approved work package, preferably in the same commit.

Replace outdated status information rather than accumulating successive status reports. Use Git history and references to preserve traceability.

The Space supports exploration, collaboration and knowledge preservation. The repository records development-relevant results approved for publication.

## 5. Handoff and Continuity

Maintain HANDOFF.md throughout ongoing work.

The agent is authorized to document explicitly confirmed decisions, relevant test results and changes to the current work status without requesting separate routine approval.

Record confirmed decisions in their authoritative documentation location. Update HANDOFF.md whenever these decisions or results affect the continuation of work.

This limited standing authorization covers documentation and handoff maintenance only. It does not authorize implementation, new decisions, changes to working rules or unauthorized publication.

An explicitly imposed READ-ONLY restriction takes precedence.

Keep the handoff concise and focused on:

- Current work status and relevant revisions.
- Confirmed results and decisions.
- Actual verification status.
- Relevant unresolved questions and risks.
- One concrete next work step.

Refer to the responsible documents for details.

Do not postpone necessary handoff maintenance until an expected chat change.

## 6. Process Review

The working process serves development progress and project quality.

Review its effectiveness when administrative effort becomes disproportionate, progress stalls or context interruptions expose weaknesses.

The agent should identify these situations proactively and propose improvements.

Process improvements require joint agreement. No routine formal review is required without a meaningful reason.

## 7. Language

Use German for collaborative discussions, Space content, internal defect investigations and developer test reports.

Use English for key repository documents, source code identifiers, comments, commit messages, public setup guides and public defect reports.

User-facing documentation must ultimately also be available in German alongside English. This initially applies to SECURITY-GUIDE.md (including its operator-facing guidance) and extends to future user-facing documents as appropriate. Additional languages may be supported later; no further language is mandatory at present. Translate and maintain the applicable content consistently, including security limitations, prerequisites and release applicability. The timing of translations, localized file names, directory structure and translation workflow remain open until needed. Initial English documentation structures and development-stage drafts do not require immediate translation. Technical development documentation continues to follow the English-language convention above.
