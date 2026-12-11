# Life Tree – Source Architecture and Structural Principles

**Status:** Initial structural principles confirmed by the project owner on 2026-12-11. The concrete cross-component architecture, dependency model and first application-core scope remain under development (D.7.3). No implementation or physical package layout is approved by this document.

## 1. Purpose and design objectives

Maintain a human-readable, understandable, independently testable and evolvable source structure throughout the lifetime of Life Tree. Structure follows the responsibility and purpose of the software element, not arbitrary line counts, visual resemblance of code, language features or speculative reuse. Prefer simple, explicit designs and introduce complexity only for a demonstrated purpose.

This document defines source organization and structural design principles, not formatting conventions or a fixed coding-style catalogue. PROJECT.md and GLOSSARY.md define the domain; TECHNICAL.md and SECURITY-CONCEPT.md retain technical requirements, decisions and protection evidence. AGENTS.md and WORKFLOW.md retain the working and authorization rules.

## 2. Application structure and architectural boundaries

The application coordinates cooperating components with distinct domain or technical responsibilities. Separate presentation, application orchestration, domain processing, protected persistence and security capabilities according to their actual responsibilities. The eventual component catalogue and permitted dependency directions will be developed in D.7.3.2; the above distinction is not a mandatory layered framework or deployment topology.

Retain the existing repository allocation: actual application source under source/, quality-assurance tests under tests/, independent feasibility experiments under tests/experiments/. Apply the principles proportionately to new experiments without imposing a production package hierarchy on small isolated tests. Do not restructure historical experiments merely to conform.

## 3. Components, units and subunits

Use the following logical vocabulary:

- Application: coordinates components and complete application operations.
- Component: a coherent domain or technical responsibility.
- Unit: a coherent part of a component; an overarching unit may expose and coordinate several capabilities.
- Subunit: a distinct, bounded capability within a unit.
- Function: a single meaningful operation at its level of abstraction.

A component-wide unit should primarily provide structure and coordination, not accumulate every implementation detail of its capabilities. Decompose capabilities as their responsibilities become clear. These are logical distinctions, not prescribed directory depths, required class hierarchies or a one-to-one mapping to Python packages/modules or browser files. A small component may need only a few modules.

## 4. Interfaces and dependency management

Expose understandable, purpose-specific interfaces and keep implementation details within their responsible component. Make relevant inputs, outputs, errors, side effects and security prerequisites clear. Prefer replaceable implementations with stable meaningful contracts; avoid unnecessary direct dependence on another component's internal representation, cyclic dependencies and broad shared mutable state.

Reuse code when the underlying responsibility, invariants and reasons for change are genuinely shared. Similar syntax, repeated sequences, identical loop shapes or a common verb are not sufficient grounds for extraction. Keep independent operations separate when their conditions, validation, consequences or future changes differ. Limited intentional repetition is preferable to a generic helper that couples unrelated responsibilities or accumulates mode flags and special cases. Conversely, do not duplicate authoritative security rules or genuinely shared invariants merely to achieve apparent independence. Avoid miscellaneous utility collections without a coherent responsibility. Add adapters or abstractions when they solve an actual dependency problem, not merely to anticipate every possible replacement.

## 5. Functional decomposition and readable orchestration

An overarching operation should express its meaningful steps in an understandable logical sequence, delegating their internal details to the appropriate units. Each delegated operation should do one coherent task at its own abstraction level. Logical sequence does not require globally serial execution: concurrency, batching and independent work may be used where justified, preserving explicit dependencies, failure semantics and protection checks.

### Guiding example: brewing coffee

The owner's coffee-brewing example illustrates the distinction between coordination, capability and superficial reuse. The following is illustrative pseudocode, not application code or a real appliance control implementation.

```python
def brew_coffee():
    prepare_water()
    prepare_coffee()
    prepare_filter()
    start_brewing()
    wait_until_finished()
```

The main operation expresses the sequence without implementing every preparation step. Water preparation may check water quantity and fill level; coffee preparation may determine the appropriate dose and check coffee availability. Both operations may involve filling something, but they have different inputs, conditions, constraints and reasons to change. Do not create a generic fill(target, material, mode, ...) helper simply because the actions have a similar name or sequence. An independently replaceable coffee preparation procedure should not require unrelated changes to water preparation. A genuinely common lower-level physical operation may be shared if its contract and responsibility really are common.

The same applies to Life Tree: a key-repository read and a genealogical-object read may use a common controlled database transport, but their authority, context, validation and interpretation remain distinct. A generic helper must not collapse these protection boundaries.

## 6. Size, readability and control flow

Prefer units and functions whose responsibilities can be understood in a coherent reading. Approximately one screen of source at normal editor font size is the owner's practical review indicator for function length, not a maximum line count. If a function is substantially longer, ask whether it performs several distinct tasks or mixes levels of abstraction. Review growing units for coherent responsibilities and split them into suitable subunits when warranted.

Prefer a clear top-to-bottom control flow, meaningful names, appropriate early exits and named operations. Around three nested control-flow levels is an initial review indicator, not an absolute prohibition; count logical nesting rather than indentation imposed by language syntax or formatting. Review deeper nesting for avoidable complexity. Do not artificially fragment cohesive operations, introduce unnecessary indirection or trade understandable local code for many trivial functions simply to satisfy size metrics.

Refactoring must preserve actual behavior, authority checks, cryptographic bindings, error handling, transaction boundaries, cleanup and currentness guarantees. Clear failure handling and mandatory security checks take precedence over superficial brevity.

## 7. Naming and documentation principles

Use descriptive English identifiers and clear domain vocabulary in accordance with WORKFLOW.md. Let code structure and names explain what happens. Comments should explain non-obvious intent, assumptions, invariants, reasons for a particular decision or why a security-critical operation is necessary. Avoid comments that merely repeat an assignment or restate obvious control flow. Do not use extensive commentary to compensate for avoidably complicated code. Retain appropriate interface contracts and explanations of non-obvious constraints; readable code does not eliminate the need for technical documentation.

## 8. State management and side effects

Prefer explicit, bounded state and context transfer over implicit global user, project, authorization or usable-key state. Keep required capabilities limited to the responsible operation. Make persistence and other consequential side effects evident in interfaces and names. Do not hide writes behind apparently read-only functions or introduce unnecessary database dependencies in independent domain computations. Keep user-interface decisions separate from authoritative backend enforcement. Centralize coherent protection rules and controlled access boundaries without creating an all-purpose component.

## 9. Testability and replaceability

Design units and subunits so meaningful behavior can be verified independently where practical, using controlled synthetic inputs. Check both success and failure cases and relevant security constraints. Preserve integration testing of complete workflows, since isolated tests do not establish end-to-end protection. Replace a component or capability behind its contract where feasible without unrelated changes. Interface stability is not a reason to preserve an incorrect or insecure contract; change it deliberately and verify affected callers.

## 10. Structural evolution and review

The structure should grow with actual responsibilities. Do not pre-create all prospective packages, classes or interfaces. Treat size, nesting, duplication, cross-component imports and expanding helper parameter lists as review signals, not mechanical acceptance limits. Review whether a change preserves a readable operation sequence, coherent responsibilities, independent evolution, clear interfaces and necessary protection boundaries. Prefer small coherent changes and evidence-driven refactoring under the existing authorization rules.

The concrete component and dependency model remains the next architectural task. Record confirmed structural decisions here rather than duplicating technical specifications. Revisit the principles when practical experience provides a justified reason, with joint agreement for material changes.
