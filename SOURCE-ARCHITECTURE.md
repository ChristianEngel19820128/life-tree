# Life Tree – Source Architecture and Structural Principles

**Status:** Initial structural principles confirmed by the project owner on 2026-12-11. The top-level logical component model was confirmed on 2026-12-12. The logical internal capability catalogue was confirmed on 2026-12-12. Interface and dependency principles were confirmed on 2026-12-12. The physical source organization direction was confirmed on 2026-12-12. Integrated documentary workflow review completed and confirmed on 2026-12-12 (D.7.3.2). The first application-core functional scope, including the independent observation person register, was confirmed on 2026-12-12 (D.7.3.1; TECHNICAL.md section 6). D.7.3.4 integrated functional/structural planning review and D.7.3 closure confirmed on 2026-12-12 (TECHNICAL.md section 6). Structural quality verification criteria confirmed on 2026-12-12 (D.7.4.6; section 17). Concrete contracts/import graph and practical verification remain under development. No implementation or final package layout is approved by this document.

## 1. Purpose and design objectives

Maintain a human-readable, understandable, independently testable and evolvable source structure throughout the lifetime of Life Tree. Structure follows the responsibility and purpose of the software element, not arbitrary line counts, visual resemblance of code, language features or speculative reuse. Prefer simple, explicit designs and introduce complexity only for a demonstrated purpose.

This document defines source organization and structural design principles, not formatting conventions or a fixed coding-style catalogue. PROJECT.md and GLOSSARY.md define the domain; TECHNICAL.md and SECURITY-CONCEPT.md retain technical requirements, decisions and protection evidence. AGENTS.md and WORKFLOW.md retain the working and authorization rules.

## 2. Application structure and architectural boundaries

The application coordinates cooperating components with distinct domain or technical responsibilities. Separate presentation, application orchestration, domain processing, protected persistence and security capabilities according to their actual responsibilities. The confirmed top-level component catalogue and initial dependency direction are recorded in section 11; detailed dependency boundaries remain D.7.3.2 work. These distinctions are not a mandatory layered framework or deployment topology.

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

Refine the confirmed top-level component model through internal capability boundaries, interfaces and dependencies, physical organization and integrated workflow review before application implementation. Record confirmed structural decisions here rather than duplicating technical specifications. Revisit the principles when practical experience provides a justified reason, with joint agreement for material changes.

## 11. Top-level logical component model

Owner confirmed 2026-12-12 (D.7.3.2). Derive the application structure from interaction, application processing and technical operation responsibilities. Prefer a simple deployment for private use; these logical groups and components do not prescribe separate services, processes, packages or physical layers. The following English names are working identifiers for the confirmed responsibility model.

| Component | Primary responsibility |
| --- | --- |
| presentation | User interaction and presentation, including browser visualization of authorized display data |
| application | Coordination of complete application operations through purpose-specific units |
| identity | Account identities, authentication, registered devices and sessions |
| project | Project organization, participation and organizational responsibility |
| authorization | Derivation and enforcement of current permitted processing and disclosure |
| cryptography | Cryptographic operations and authenticated protected formats |
| key_management | Key identities, authorized resolution/provisioning and lifecycle |
| genealogy | Genealogical information, independent assertions, relationships, sources and network semantics |
| search | Search interpretation, candidate selection and derived search structures |
| persistence | Controlled technical database access, connection/role lifecycle and transaction mechanisms |
| consistency | Integrity, completeness, currentness and consistent state transitions |
| operations | Technical operation, resource management and maintenance |

Application orchestration expresses meaningful steps in sequence and delegates to responsible capabilities rather than accumulating their implementation. Examples include account/project access, person management, genealogical search, family-tree preparation, project administration and system administration. A tree-view operation establishes and verifies a project context, determines the permitted network scope and display profile, resolves authorized relationships, retrieves necessary permitted values and validates release. A grouped person save prepares and validates changes, coordinates protected object/reference/index and state updates within the required consistency boundary, and reports only a verified outcome. These are illustrative logical operations, not fixed function signatures, transaction protocols or sufficient security implementations. Apply necessary checks before each affected processing step, not merely at final release.

Initial dependency principles: presentation invokes defined application interfaces; application coordinates purpose-specific capabilities; components access other capabilities through bounded explicit contracts; cryptographic primitives and technical persistence mechanisms do not depend on genealogy or application workflows; backend processing does not depend on browser rendering. Keep domain-specific repository semantics with their responsible components, sharing only controlled technical persistence mechanisms where justified. Distinguish identity from authorization, cryptographic primitives from key lifecycle/authority, genealogy semantics from search access paths and technical transaction mechanisms from consistency policy. Avoid a universal repository, generic helper collection or all-capability context object. Assign shared types to their genuine responsible owner; pass minimal explicit context and capabilities. Resolve authority/key/currentness bootstrap dependencies through separately validated bounded entry paths, never a general authorization bypass. The detailed static dependency graph, contracts, permitted runtime capabilities and bootstrap protocol remain open; logical module boundaries alone are not security isolation. Reuse existing TECHNICAL.md and SECURITY-CONCEPT.md requirements rather than redefining them here.

The internal capability catalogue is recorded in section 12 and the interface/dependency principles in section 13. The physical source organization direction is recorded in section 14. The integrated workflow review and closure are recorded in section 15. Do not pre-create all prospective units or equate this long-term responsibility model with the first application increment. No implementation authorized.

## 12. Logical internal capabilities and ownership

Owner confirmed 2026-12-12 (D.7.3.2). The following capability catalogue guides assignment of responsibilities as the application grows. Identifiers are illustrative logical unit names, not mandatory directories, files, classes or first-increment delivery commitments. A capability may be subdivided or promoted to an independent component when its responsibility and growth justify it. Do not pre-create empty structures or fragment small coherent units unnecessarily.

| Component | Logical units and capabilities |
| --- | --- |
| presentation | navigation; views; forms (local editing and preliminary input feedback); visualization; communication (application interface client); feedback; localization; preferences (presentation/interaction only) |
| application | account_access; project_access; person_management; relationship_management; source_management; person_register; genealogical_search; family_tree; project_administration; system_administration |
| identity | accounts; authentication; credentials (authentication only); devices; sessions; account_recovery |
| project | projects; founding; participation; invitations; responsibility; succession; policies (authoritative organizational rules); lifecycle (domain state) |
| authorization | roles; contexts; personal_protection; visibility; processing_scope; disclosure; revocation (affected authorization state invalidation) |
| cryptography | randomness; encryption (authenticated); signatures; hashing (including keyed checks); derivation; key_wrapping; protected_formats |
| key_management | key_repository; key_generation (identity/purpose/scope assignment); key_resolution; key_provisioning; key_context (bounded custody/use); key_rotation; key_recovery |
| genealogy | persons; information; statements; relationships; sources; files; revisions; network; quality |
| search | query; normalization; dictionaries; text_search; temporal_search; candidate_processing; index_maintenance; results (typed identities, authorized sorting/counting) |
| persistence | connections; execution; transactions; database_roles; schema_access; database_metadata; database_errors |
| consistency | state_versions; security_domains; integrity; currentness; dependencies; transitions; diagnostics |
| operations | configuration; provisioning; resources; jobs; backup; restoration; maintenance; monitoring; logging (protected technical diagnostics) |

Ownership distinctions: presentation is not an authoritative policy boundary; local input checks do not replace backend validation. Application units coordinate complete workflows, not the implementation of each capability. Account authentication/recovery does not grant genealogical decryption/recovery. Project owns organizational rules and lifecycle prerequisites, authorization owns effective policy decisions, operations owns technical provisioning, and key_management owns scoped cryptographic capability lifecycle. Cryptography supplies established primitive/library operations and authenticated formats, not project authority. Genealogy preserves original values, identities and domain semantics; search owns search normalization, generic dictionary/index structures and authorized candidate processing, not original genealogy or independent disclosure policy. Technical persistence mechanisms do not own all domain repository semantics. Consistency coordinates technical state/dependency checks, not a universal collection of domain validation rules; each component retains its authoritative domain invariants. Operations coordinates technical jobs and restore/maintenance without independent genealogical authority; responsible components retain their specific capabilities and protection checks. Keep technical diagnostics distinct from domain provenance and authoritative security evidence. Shared generic dictionary data must remain independent of protected project usage mappings.

Preserve separation of account recovery, key recovery, technical restoration and currentness verification rather than combining superficially similar procedures. Likewise distinguish transaction mechanisms from application save orchestration, organizational policy ownership from authorization evaluation, and search normalization from original-value semantics. The approved catalogue is an initial responsibility map, not an exhaustive design. Detailed contracts, static dependencies, runtime access paths, state/context representation and physical organization remain open. No implementation authorized.

## 13. Interfaces, dependency directions and context boundaries

Owner confirmed 2026-12-12 (D.7.3.2). Distinguish static source/import dependencies, runtime processing dependencies and state/currentness dependencies. Runtime cooperation does not require mutual imports. Expose purpose-specific public capabilities through understandable contracts (inputs, prerequisites, results, errors, side effects and protection obligations); a public boundary need not be a single facade file. Keep internal implementation details private by convention and avoid generic mode-driven processing interfaces. Document non-obvious contracts proportionately.

| Component | Logical capability dependencies (not a mandatory direct import list) |
| --- | --- |
| presentation | Defined application interfaces; authorized display data only |
| application | Required purpose-specific component capabilities |
| identity | Cryptographic and technical persistence capabilities |
| project | Technical persistence and scoped protected project-state capabilities |
| authorization | Verified identity, project, protection and current-state information |
| cryptography | Established external cryptographic library capabilities, no application/domain dependency |
| key_management | Cryptography, persistence and independently authorized scoped key capabilities |
| genealogy | Authorized object, key and persistence capabilities |
| search | Genealogical semantics, authorized candidate processing, cryptography and persistence |
| persistence | PostgreSQL transport and technical transaction mechanisms, no application/domain dependency |
| consistency | Cryptography, persistence and defined state evidence |
| operations | Bounded authorized technical maintenance and lifecycle capabilities |

Prefer acyclic static dependencies and explicit orchestration, not a mandatory layered framework. Presentation must not access the database or usable project keys directly; backend processing does not depend on rendering implementation. Foundation mechanisms remain independent of domain workflows. Keep domain repository semantics with their responsible components. Resolve authority/key/currentness bootstrap through validated scoped entry capabilities and explicit processing stages, never a general authorization exception; avoiding import cycles alone does not resolve cryptographic bootstrap or runtime authority dependencies. Reuse E.2/E.7 investigation requirements. Keep concrete import rules, contracts and bootstrap protocols open pending design/evidence.

Pass minimum purpose-specific context and capabilities (e.g. read, write, search, key access) rather than a universal object containing all user/project states, keys, privileges and connections. Reuse verified state references only within established authority and currentness boundaries; do not create a new type for every function or rely on type declarations alone for enforcement. The semantic owner defines identifiers/contracts: identity for account IDs, project for project IDs, genealogy for genealogical object IDs, key_management for key IDs, authorization for permissions, search for search criteria, consistency for state evidence, persistence for technical transaction handles. Distinct identity semantics remain distinct even if underlying representations coincide. Introduce shared neutral types only when actual dependency needs justify them, not a general common/utility dumping ground.

Preserve replaceability behind meaningful contracts (e.g. HMAC versus shared dictionary text candidate selection) without assuming representation changes eliminate migration/rebuild requirements or justify weaker protections. Source/module separation supports review and accident prevention, but is not an independent process, privilege or cryptographic security boundary. Include proportionate structural review in D.7.4: import cycles, unintended access to internals, foundation/domain coupling, excess context or capability transfer, side effects, replaceability and preservation of protection requirements. Automated checks where useful, no mandatory tooling or arbitrary metric thresholds selected. No final signatures, static import graph, context representation, implementation or protection verification approved.

## 14. Physical source organization

Owner confirmed 2026-12-12 (D.7.3.2). Use separate frontend and backend subdirectories beneath a main application structure in source/. The following is the agreed organizational direction; exact package configuration, executable entry-point naming, web delivery and build/distribution mechanisms remain open.

```text
source/
  life_tree/
    main.py       # illustrative application entry point
    backend/
    frontend/
tests/
  application/   # application quality assurance as needed
  experiments/   # independent feasibility experiments
```

Keep the top-level application startup/composition responsibility small: load appropriate configuration, coordinate initialization and mandatory configuration/state checks, connect the required capabilities, configure frontend delivery and start the application. Do not accumulate domain processing in the entry point or publish affected protected functionality before mandatory prerequisites are established. Distinguish application startup/composition from the backend application component, which coordinates domain workflows. Keep source/ available for future genuinely independent applications, such as a separate optional verifier if approved later.

The backend contains the eleven non-presentation logical components from sections 11–12: application, identity, project, authorization, cryptography, key_management, genealogy, search, persistence, consistency and operations. Add a thin web/API adapter structure (illustrative api/) to receive and validate transport inputs, invoke authorized application operations and return only permitted results/errors. This adapter does not replace authoritative domain/security validation or become a new broad domain component. Limit framework-specific dependencies to their responsible integration boundaries; no final web framework selection follows. The frontend realizes the presentation component directly, without a redundant presentation/ nesting layer: navigation, views, forms, visualization, communication, feedback, localization, preferences and own assets as needed. Prefer responsibility-oriented organization over large file-type collections. Keep browser-delivered files and backend/private configuration or protected data separated; do not serve the source root or backend as static assets. Frontend communication uses defined application transport contracts, never direct database access or usable project keys.

Introduce modules and subpackages only as actual capabilities require them. A small module may grow into a package with responsibility-specific subunits; preserve meaningful interfaces where suitable. The logical catalogue is not a request to create empty placeholders. Keep application QA and independent experiments separate; preserve archived experiment layouts. Existing D.7.1 external dependency acquisition and repository-content policy remains applicable. Frontend/backend separation is not a requirement for separate servers/services, nor does directory separation itself establish a security boundary. Private self-hosting remains the primary operating orientation. No files or directories for application implementation, build tooling, deployment topology, transport format or framework selected by this direction alone.

See section 15 for the integrated documentary workflow review. No practical verification or implementation implied.

## 15. Integrated source-structure review and D.7.3.2 closure

Owner confirmed 2026-12-12. Review the agreed logical and physical structure against seven representative workflows: application startup, account authentication/project entry, person search, family-tree presentation, grouped person changes, authorization changes, and protected restoration. The documentary review found no fundamental missing top-level responsibility requiring an additional or removed component. Retain the twelve-component model as a development orientation, not a proof of implementation feasibility or a fixed exhaustive future catalogue.

| Workflow | Structural responsibility and coordination |
| --- | --- |
| Startup | Small main application composition, operations configuration/resources, persistence initialization and responsible security/currentness checks, thin transport integration; do not activate affected functions if mandatory prerequisites fail. |
| Login/project entry | Separate account authentication and device/session lifecycle from project membership, independently validated entry capabilities, current authorization and bounded key access; reset affected previous context on switch. |
| Search | Application orchestrates; search owns interpretation/candidate selection/match semantics, genealogy and key_management supply permitted data, authorization and consistency constrain affected processing and release. Preserve interchangeable index implementations only under equivalent contracts and protections. |
| Tree | Backend resolves permitted genealogy network and display data; frontend performs appropriate layout/rendering. Avoid coupling graph semantics or protected retrieval to a particular browser library. |
| Grouped save | Application coordinates one logical change; genealogy owns domain invariants, authorization current permission, key_management/cryptography protected access, search affected derived indexes, persistence technical transactions, consistency verified state transitions. No independent final commits by participating units that violate the shared consistency boundary. |
| Authorization change | Authoritative rule owner and authorization determine the change; application coordinates affected consistency, context/session, key and search updates with each responsible component owning its structures. Preserve current authority at applicable processing/commit/release boundaries, not only initial admission. |
| Restoration | Operations and persistence coordinate protected technical staging/restore, consistency/cryptography verify relevant state, project/authorization verify current authority, key_management resolves only authorized recovery paths; responsible components rebuild permitted derivatives. Publish only validated current state; no general operator key or automatic resurrection of withdrawn rights. |

Confirm four cross-cutting structural clarifications: small startup/composition responsibility; thin web/transport adapter distinct from domain processing; explicit ownership of coordinated logical changes and their consistency boundary; coordinated cross-component state/invalidation transitions without transferring each component's internal responsibility to a universal controller. Keep application workflows in purpose-specific units rather than accumulating a monolithic orchestrator. Necessary currentness, cryptographic bootstrap, transaction/external-state coordination, authorization enforcement and recovery protocols remain practical investigation requirements (TECHNICAL.md, E.2/E.4/E.6/E.7); source structure alone is not protection evidence.

D.7.3.2 is complete at conceptual structural planning scope. The D.7.3.1 functional scope and D.7.3.4 integrated planning review have also been confirmed (TECHNICAL.md section 6). Carry the model into D.7.4 verification/acceptance and D.7.5 planning closure. Refine concrete packages, interfaces, import graph and implementation based on authorized actual tasks and evidence. No source directories or application code created, no tests executed, no final security mechanism or residual risk accepted.

## 16. Person-register structural refinement

Owner confirmed 2026-12-12 with D.7.3.1 (functional requirements in TECHNICAL.md section 6). The independent ordinary-observation person register is a purpose-specific application workflow (illustrative person_register unit), implemented before search in the initial information-access increment. Genealogy owns person identity and authoritative person enumeration semantics, authorization owns permitted existence/display/processing scope, consistency supports currentness, and presentation owns the register view and navigation to authorized person records. Reuse genuinely shared controlled access or ordering mechanisms where appropriate; do not depend on graph connectivity or require invoking a search query. Do not combine independent register, search and graph responsibilities solely because their results contain person references. No new top-level component, final interface or physical unit layout selected. Include independent completeness and restricted-data cases in D.7.4.

## 17. Structural quality verification (D.7.4.6)

Owner confirmed 2026-12-12. Review understandable orchestration and naming, coherent responsibility and abstraction levels, explicit minimal contexts and consequential side effects, independently testable capabilities, meaningful contracts, proportionate replaceability and growth, and preservation of protection and consistency boundaries. Use the existing approximately one-screen function-length and three-level nesting indicators, growing parameter lists, branches, imports, duplication and comments as review prompts, not mandatory numeric limits. Distinguish genuinely shared invariants from superficially similar code; avoid unnecessary indirection and speculative interfaces. Inspect static dependencies separately from runtime cooperation, particularly cycles, access to another component's private implementation, technical foundation dependencies on domain workflows and overbroad shared context. Review candidate replacement where relevant to actual investigations (e.g. search candidate access), including protected representations, migration/rebuild and equivalent correctness/authorization semantics; no requirement for interchangeable implementations without demonstrated purpose.

Combine proportionate syntax/static checks, unit/integration tests, dependency-cycle detection, unused-code review, selected type checks and structural indicators where useful with human review of responsibilities, contracts, coupling, readability and necessary abstractions. Select actual tools as needed; no additional dependencies, fixed metrics or test framework approved. At each coherent development step review affected structure and behavior; at larger capability boundaries examine cross-component growth and integration. Distinguish structural-only changes from functional changes and run appropriate affected regression checks, including security/currentness, transaction boundaries, error/cleanup and end-to-end behavior when relevant. Mandatory protection/correctness violations block affected acceptance; correct misleading or hidden consequential behavior; investigate unjustified coupling or unclear responsibilities; allow justified deviations from indicators. Source structure or automated metrics alone cannot establish security or production readiness. No application code or checks executed.
