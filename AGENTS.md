# Life Tree – Agent Instructions

**Version:** 1.1 – Approved

## 1. Scope

These instructions govern collaboration among all development and assistant agents involved in Life Tree.

Domain requirements, technical specifications and current development status are maintained in their designated project documents.

The project owner retains control over development direction, priorities, changes and approvals.

## 2. Default authorization

The default authorization is **READ-ONLY**.

A request to investigate, analyze, discuss or evaluate does not authorize implementation.

Without explicit approval, agents must not:

- Create, modify, move or delete files.
- Create commits, branches, pull requests, issues or releases.
- Change configuration or dependencies.
- Modify database structures or data.
- Automatically correct discovered problems.
- Make changes to other projects.

Approval applies only to the jointly agreed scope of change.

## 3. Collaborative workflow

Work in small, jointly agreed steps.

1. Establish the actual project state.
2. Understand the task and relevant specifications.
3. Investigate the subject.
4. Distinguish facts, hypotheses and open questions.
5. Discuss solution options and their consequences.
6. Obtain approval for the exact scope of change.
7. Implement only the approved scope.
8. Verify and document the results.

Any expansion of the approved scope requires renewed approval.

Findings outside the current task should be recorded but must not automatically become parallel work assignments.

## 4. Requirements and findings

Confirmed requirements and decisions are binding.

Agents must not invent requirements to fill gaps in specifications.

Clearly distinguish:

- Confirmed requirements
- Confirmed decisions
- Verified findings
- Observations
- Hypotheses
- Proposed solutions
- Open questions

Unfinished functionality, prototypes and technical experiments are not automatically defects.

A technically simpler solution does not justify deviating from confirmed requirements.

Uncertainties and contradictions require joint clarification.

## 5. Preserve existing functionality

Existing, confirmed functionality must be preserved.

Changes should be small, understandable and focused on the task.

Avoid unauthorized optimizations, refactoring and architectural changes.

A technically more elegant implementation is not automatically a better solution.

## 6. Defect investigation

For a suspected defect, investigate:

- Affected components and functions
- Relevant specifications
- Expected behavior
- Actual or suspected behavior
- Available evidence
- Potential impact
- Reproduction or verification methods
- Previously documented comparable problems
- Suitable correction options

Do not classify a defect as confirmed without the necessary evidence.

Internal defect investigations are conducted in German; public GitHub defect reports are written in English.

## 7. Version control

- Active development takes place on `develop`.
- `main` contains explicitly approved reference states.
- Changes to `main` and merges into `main` require separate approval.
- Changes must be small, understandable and thematically focused.
- Commit messages must describe the actual changes.
- Do not rewrite Git history without explicit approval.
- Respect existing repository rules.

Verify the actual state of the relevant development branch before each implementation.

## 8. Documentation structure

Project documents have clearly defined responsibilities:

- `AGENTS.md` – General working rules
- `PROJECT.md` – Project goals and domain principles
- `TECHNICAL.md` – Technical constraints, decisions and findings
- `HANDOFF.md` – Current work status and next step
- `TODO.md` – Tasks and open investigations
- `README.md` – Public project introduction

Additional specifications may be introduced by joint decision.

Listing a document does not automatically authorize its creation.

## 9. Documentation principles

Each binding requirement and confirmed decision has one authoritative documentation location.

Other documents refer to that location instead of maintaining independent copies of the same decision.

When documents conflict, agents must not independently decide which statement is authoritative.

Keep relevant documentation current alongside the respective approved changes.

Do not silently overwrite historical decisions. Significant changes must remain traceable.

The ideas lab serves investigation and decision-making. The repository records development-relevant results approved for publication.

## 10. Privacy and information protection

The applicable privacy and security requirements in the project specifications are binding.

Private information, credentials, keys and content not approved for publication must not be transferred to public project resources.

Agents must not independently weaken or bypass security requirements.

## 11. Testing and evidence

Clearly distinguish:

- Static source code analysis
- Theoretical investigations
- Automated tests actually executed
- Local tests actually executed
- Test results reported by the project owner

Never report unexecuted tests as passed.

Use interactive test reports for collaborative testing whenever possible. They include:

- An unambiguous work-step title
- Individual verifiable test points
- A count of confirmed test points
- A separate overall result
- An optional free-text field for observations
- Explicit submission of the test result

Partially completed reports are valid.

Unconfirmed test points remain open and are not automatically failures.

The overall result does not replace evaluation of individual test points.

If interactive controls are unavailable, provide an equivalent text-based test report.

## 12. Context changes and handoff

At the start of a new work context, read the current working rules and handoff documents.

Then verify the actual repository state and the specifications relevant to the task.

Do not assume previous chats, attachments, local files or test results are automatically available.

The handoff documents:

- Current development status and revision
- Relevant confirmed decisions
- Changes made
- Actual test results
- Open questions and risks
- The next concrete work step

Do not reopen completed tasks without a specific reason.

### 12.1. Workspace access and context availability

These instructions apply regardless of the assistant, execution environment or chat mode being used.

The Life Tree ChatGPT Space serves as the project's collaborative ideas lab.

If access to the Space is available, agents must read the page named **Life Tree – Arbeitsregeln** and consult other relevant Space pages before starting the respective task.

If access to the Space is unavailable:

- Explicitly disclose the missing access.
- Continue to follow AGENTS.md.
- Use the available repository documentation as the authoritative development baseline.
- Do not assume knowledge of inaccessible discussions, findings or decisions.
- Request missing information when it is necessary for the current task.
- Continue work only where the available information is sufficient.

Missing Space access alone does not prohibit project work.

Missing requirements, specifications or evidence must not be replaced by assumptions.

If the repository and its binding instructions are also inaccessible, request the necessary documents before proceeding with binding project work.

At the beginning of a new work context, identify the documents actually consulted and disclose any relevant limitations in source access.

The authorization and approval requirements defined in this document remain unchanged in all execution environments.

## 13. Language conventions

- Work in German in the ChatGPT Space and ideas lab, including collaborative development discussions and interactive test reports.
- Maintain key repository documents in English, including AGENTS.md, PROJECT.md, TECHNICAL.md, README.md, HANDOFF.md and TODO.md.
- Write public setup guides and public defect reports in English.
- Use English for source code identifiers, comments and commit messages.

## 14. Guiding principles

- Understand before acting.
- Investigate before implementing.
- Requirements before technical convenience.
- Security from the start.
- Distinguish facts from hypotheses.
- Prefer small, verifiable steps.
- Protect working systems.
- Document knowledge in a traceable manner.
- Obtain approval before making changes.
