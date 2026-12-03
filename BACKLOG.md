# Life Tree – Backlog

## Purpose

This document temporarily captures new ideas, remembered requirements and open questions that do not belong to the current work package.

Entries distinguish recalled or proposed requirements from optional investigation candidates. An entry does not authorize implementation or establish a final design. Review the backlog at suitable work-package boundaries and transfer clarified items to their authoritative specification or to [TODO.md](TODO.md) when agreed. Remove transferred or resolved entries from the active backlog; Git history preserves their origin and resolution. The current work remains defined by [HANDOFF.md](HANDOFF.md).

## Active entries

### BL-001 – Genealogical timeline and family migration

- **Captured:** 2026-12-03.
- **Origin:** Owner's recollection of the original project-start discussion.
- **Status:** Recalled functional requirement; detailed scope to be investigated.
- **Intent:** Present genealogical developments across a selectable period of time, including geographical movements of a family or family line between places. Support exploration of chronological developments rather than only static person records and family tree excerpts.
- **Investigation:** Distinguish documented events, uncertain dates or locations, and inferred developments. Consider temporal filtering and possible integration with geographical and family tree views. No map, timeline layout, 3D integration or inference algorithm is approved.

### BL-002 – Light and dark interface themes

- **Captured:** 2026-12-03.
- **Origin:** Owner's recollection and current usage observations.
- **Status:** Recalled user-interface requirement; detailed behavior to be clarified.
- **Intent:** Provide light and dark themes with manual selection. The default is automatic switching according to the current local time.
- **Optional enhancement:** Investigate approximate sunrise and sunset times as switching boundaries. Exact timing, time-zone handling, location input, privacy-preserving calculation, preferences and accessibility remain open. No location tracking or specific calculation mechanism is approved.

### BL-003 – Responsive browser interface for desktop and mobile devices

- **Captured:** 2026-12-03.
- **Origin:** New owner proposal extending the original platform-independent application goal.
- **Status:** Proposed user-interface requirement; detailed scope to be investigated.
- **Intent:** Make Life Tree accessible through a web browser on desktop computers, smartphones and tablets, including iPads, without requiring a separately distributed native application. Adapt the presentation to the available display area and interaction capabilities so that users can log in and comfortably explore genealogical information on their devices.
- **Investigation:** Evaluate responsive layouts, viewport-based detection, portrait and landscape orientation, touch and pointer interaction, and device-appropriate presentation profiles. Consider automatic layout selection with a manual override or an explicit profile choice at login if needed. Determine which editing, search, commenting and family tree functions require mobile-specific adaptations. Coordinate with BL-002 while distinguishing layout profiles from light/dark color themes. No native app, detection mechanism, frontend framework, profile selection flow or mobile feature matrix is approved.

### BL-004 – Usability and project workflow concept

- **Captured:** 2026-12-03.
- **Origin:** Owner's collected notes, including recollections of the original project discussion; exact historical attribution is unavailable.
- **Status:** Proposed cross-cutting design work.
- **Intent:** Develop a coherent usability and project workflow concept covering installation, project creation, invitations, participation, administration, genealogical work and observation. Use recognizable visual language and intuitive interaction extensively.
- **Investigation:** Define role-specific user journeys, navigation, comprehensible symbols with appropriate text alternatives and accessible interaction. Coordinate responsive layouts (BL-003), themes (BL-002), language (BL-007), onboarding (BL-005/006), founding (BL-008), preferences (BL-009) and roles (BL-013/014). Detailed workflows and UI design are not yet approved.

### BL-005 – Invite an existing genealogical person

- **Captured:** 2026-12-03.
- **Origin:** Owner's collected notes and recollections.
- **Status:** Requirements-level consolidation accepted by the owner (package 1); technical investigations remain open for Phase D. Transfer to authoritative specifications pending package 5.
- **Intent:** Invite an existing person from the project database using an invitation link bound to that person's project-specific ID. Present an acceptance form and compare the entered data with the corresponding genealogical record. Given name and surname are mandatory comparison attributes; date of birth must additionally be entered and compared whenever already known.
- **Owner clarification:** The intended purpose of the data comparison is to check whether the invitation reached the intended person, typically within an existing personal relationship and communication outside Life Tree. The owner accepted manual clarification by an authorized project administrator when entered and recorded information differs, rather than guessing or automatically rejecting the association. A matching name is not proof of identity. The owner confirmed an additional randomly generated six-digit invitation PIN and the requirement to compare date of birth whenever already known, rather than make it optional in that case. The PIN must expire; exact validity periods, independent delivery, attempt limits and verification mechanisms remain Phase D investigations. The initial 24-hour proposal is not an approved duration. This is not a decision on account authentication or an approved invitation protocol.
- **Owner clarification (role consent):** Both invitation variants require explicit acceptance of the offered project role and its associated rights and responsibilities before participation is established. Subsequent assignment of a new role likewise requires explicit consent; withdrawal of permissions is a separate matter. This refines the confirmed Project role principle in GLOSSARY.md and does not approve any role catalogue, permission matrix or interface design.
- **Investigation:** Determine how the person ID is represented or securely bound to the invitation without unnecessary disclosure. Evaluate identity assurance, secure invitation tokens, validity, replay prevention, duplicate or incorrect associations, handling spelling differences and incomplete data, and technical enforcement and recording of explicit role acceptance. Matching names or birth dates alone must not be assumed to authenticate a person or authorize access. No invitation protocol is approved.

### BL-006 – Invite a person not yet represented in the project

- **Captured:** 2026-12-03.
- **Origin:** Owner's collected notes and recollections.
- **Status:** Requirements-level consolidation accepted by the owner (package 1); technical investigations remain open for Phase D. Transfer to authoritative specifications pending package 5.
- **Intent:** Allow an authorized invitation of someone not yet recorded as a genealogical person, including someone without a family relationship to existing persons. Require at least given name and surname, create the corresponding person record and establish the person-user association for participation.
- **Owner clarification:** Use a unified invitation process for both BL-005 and BL-006. An invitation is a separate persistent database object outside the genealogical information network; for a not-yet-recorded person, the inviter supplies at least given name and surname as provisional invitation data. No genealogical person object is created merely by issuing an invitation. After successful acceptance, establish the person object and then the user/participant association; the invitation itself does not become a genealogical object. Apply the same mandatory name comparison and, when already known, date-of-birth comparison and six-digit invitation PIN as in BL-005. Invitation data does not require decomposition into genealogical information objects. The concrete database representation is open.
- **Owner clarification (multiple projects):** Reuse an existing user account within the same Life Tree installation when accepting another project invitation. Each project retains its own person object, person–user association, roles and permissions. Normal genealogical work requires switching between distinct project views; participation in multiple projects must not itself expose, match, link or consolidate their genealogical information. Intentional cross-project match/merge operations are an exception to the separate working views and must retain the four-eyes principle. The owner confirmed that an authorized project administrator from each participating project must expressly cooperate, and these must be two distinct persons even if one user holds administrative roles in both projects. This applies before matching (not only before merging). The owner specified the intended technical prerequisite: two different project-specific keys must be made available to the technical system before protected information can be compared. Investigate how to enforce both independent human authorization and operation-scoped access to the necessary cryptographic capabilities; possession of both keys alone does not demonstrate two-person approval. Matching and merging scope, approval lifecycle, key handling, processing location and security against privileged interference remain open for Phase D. The confirmed independence and provenance requirements in PROJECT.md and GLOSSARY.md remain binding.
- **Investigation:** Clarify acceptance and consent, account reuse and authenticated binding, duplicate detection, safe creation of the person and association, project-context enforcement and protection of cross-project association metadata, and expiry, revocation and retention of invitation data. The separate invitation object does not exempt personal data or credentials from the applicable protection requirements. Coordinate with BL-005 and the confirmed participation principles in GLOSSARY.md.

### BL-007 – Interface languages and internationalization

- **Captured:** 2026-12-03.
- **Origin:** Owner's collected notes and recollections.
- **Status:** Proposed functional and early implementation requirement.
- **Intent:** Make the user interface selectable in German and English. Establish UTF-8 support from the beginning of implementation; other European languages may be added later.
- **Investigation:** Plan translation-ready text resources, Unicode handling across browser, backend, database and search normalization, locale-dependent formatting and language preferences. Preserve original genealogical spellings. Additional languages and implementation libraries are not approved.

### BL-008 – Project founding, titles and activation workflow

- **Captured:** 2026-12-03.
- **Origin:** Owner's collected notes, partly recalling already confirmed founding principles.
- **Status:** Requirements-level consolidation accepted by the owner (package 2); existing two-person founding and consent requirements remain binding. Detailed lifecycle and security mechanisms remain open for Phase D. Transfer to authoritative specifications pending package 5.
- **Intent:** One person may initiate a project and its setup. Designate the founder as the initial project responsible person and a distinct second person as the successor (owner's term: heir). The project remains in setup/standby and does not become active or editable for genealogical work until both accept their respective roles. Provide a clear explanation of requirements and responsibilities during founding. The founder has a distinct title; other titles reflect organizational or operational responsibilities.
- **Owner clarification:** The responsible person and successors primarily have organizational functions. An established project must always have at least one successor; do not impose a fixed maximum on the succession chain, so the responsible person can plan continuity in advance. Succession serves as an organizational fallback mechanism. A person must assume responsibility for the project, including its legal responsibilities insofar as applicable; the software role does not itself establish statutory status. During founding, present concise, readable information about responsibilities, available options and necessary prerequisites, rather than a lengthy treatise. The precise content and legal assessment remain open.
- **Owner clarification (succession vacancy and notifications):** If the last successor becomes unavailable or the succession requirement is otherwise no longer met, notify the current project responsible person directly and keep the warning visible until the condition has been remedied. Acknowledgement alone does not resolve it. Restoring succession coverage remains the responsibility of the project responsible person; the installation operator must not acquire project authority or intervene solely by virtue of operating the system. Introduce a notification capability for actionable project conditions; notification channels, delivery guarantees, visibility and escalation mechanisms remain open. No automatic suspension of genealogical work or operator escalation has been approved.
- **Owner clarification (emergency succession):** Provide the project responsible person with tools to prepare for the unavailability of all designated candidates for project responsibility. The owner proposed a time-limited vote among all project participants or all project administrators as a possible emergency option; additional options and their feasibility are to be investigated. The owner confirmed that the project responsible person must configure permissible additional emergency procedures in advance during normal operation. The available toolset may be extended during development; no specific emergency tool is approved yet. New procedures must not be introduced during an emergency as a way to bypass existing security or authorization controls. The owner identified an administrator-recorded date of death as a possible trigger for a succession procedure and emphasized the personal trust typical of small family projects. A recorded death date is not itself verified proof of death or authorization to change roles; automatic transfer on recording a date is not approved. Rules for triggering, voting eligibility, quorum, consent, conflicting evidence, erroneous or abusive triggers, and the relationship between organizational succession and cryptographic recovery remain open. No emergency process may grant the installation operator project authority by virtue of system operation or circumvent the confirmed security requirements.
- **Owner clarification (ordered succession):** Maintain an ordered succession chain. When the first successor assumes project responsibility, the remaining successors advance in order. The new responsible person may supplement or reorder the chain. Successors must know that they join an ordered chain, explicitly accept their roles and receive notification of changes in their position. Exact transition triggers, replacement and consent requirements for changed positions remain to be investigated.
- **Owner clarification (founding states and title):** Distinguish initial setup, standby pending role acceptance and other founding prerequisites, and active project operation. Following initial activation, missing succession coverage triggers the persistent warning rather than automatically returning the project to standby. Founder is a permanent historical title distinct from current project responsibility and does not itself grant permissions.
- **Investigation:** Define allowed setup actions, detailed activation conditions, rejection or expiry, succession transition and replacement mechanisms, notification mechanisms, role transitions and emergency succession options. Investigate auditability of organizational changes and the effect of corrected genealogical statements (e.g. death dates) on succession triggers; see BL-018 for the confirmed cross-cutting change-history and auditing requirement, including the distinction between explicit changes and independent statements. Coordinate with BL-005/006 and BL-014. Do not equate designated successor with legal heirship.

### BL-009 – User-specific options and preferences

- **Captured:** 2026-12-03.
- **Origin:** Owner's collected notes and recollections.
- **Status:** Proposed functional requirement.
- **Intent:** Provide settings and options for each user, including relevant interface preferences.
- **Investigation:** Define account-wide versus project-specific and device-specific preferences, defaults, persistence, language (BL-007), theme (BL-002), layout (BL-003) and separation from permission and personal-data controls. No settings catalogue or storage scheme is approved.

### BL-010 – Family coats of arms

- **Captured:** 2026-12-03.
- **Origin:** Owner's collected notes and recollections.
- **Status:** Proposed genealogical feature.
- **Intent:** Allow authorized users to upload family coats of arms and associate them with genealogical persons.
- **Investigation:** Model the image and its assignments without assuming every family member is entitled to a particular coat of arms. Clarify reuse, provenance, applicable permissions, display and attachment handling (BL-011). No object type, cardinality or storage design is approved.

### BL-011 – Source documentation and encrypted image attachments

- **Captured:** 2026-12-03.
- **Origin:** Owner's collected notes and recollections.
- **Status:** Proposed functional refinement and storage candidate.
- **Intent:** Do not require extensive documentary proof or full source-document attachments for recording genealogical information; optionally support such documentation. Investigate storing uploaded image data as encrypted binary large objects (BLOBs) in PostgreSQL.
- **Investigation:** Preserve the existing distinction between sources, statements and evidence, including identifiable missing source associations. Clarify supported attachments, source references, encryption scope, authorization, thumbnails, size limits, backup and recovery. No database representation or mandatory proof workflow is approved.

### BL-012 – Database structure and guided installation

- **Captured:** 2026-12-03.
- **Origin:** Owner's collected notes and recollections.
- **Status:** Proposed setup workflow and architecture investigation.
- **Intent:** Plan the allocation of databases, schemas and tables. Enable database setup through a system-managed installation process. The proposed initial setup uses the PostgreSQL administrative account, followed by a transition to a Life Tree system administrator for ongoing system configuration.
- **Owner clarification (logging risk):** The owner raised the risk of a privileged operator enabling SQL logging, including possible plaintext exposure during processing despite encrypted storage and backups, and suggested warning operators; private self-hosting may reduce the trust conflict but does not eliminate the technical risk. Investigate safe defaults, configuration checks and warnings, parameterized SQL, error and diagnostic logging, activity monitoring and privileged runtime observation. PostgreSQL documentation confirms that statement logs can include sensitive values, bound parameters and even plaintext passwords; see [logging](https://www.postgresql.org/docs/current/runtime-config-logging.html), [activity statistics](https://www.postgresql.org/docs/current/monitoring-stats.html) and [pgcrypto security limitations](https://www.postgresql.org/docs/current/pgcrypto.html). Disabling parameter logging alone does not guarantee confidentiality against a privileged operator; database-side cryptography remains an investigation candidate, not an approved architecture. No configuration change or practical test has been performed. Coordinate with TECHNICAL.md and BL-018; distinguish technical diagnostic logs from protected project audit records.
- **Owner question (administration interface):** Investigate whether ongoing Life Tree system administration can be performed through a dedicated frontend interface to simplify self-hosting. Scope, access restrictions, required privileges, recovery access when the application is unavailable, and separation from project views remain open; no frontend administration design or privileged execution mechanism is approved.
- **Investigation:** Distinguish PostgreSQL roles, application system roles and project roles; establish the minimum privileges and credentials needed for initial provisioning, normal operation and upgrades. Clarify how elevated initial credentials are removed or protected, and investigate automatic schema/table creation in conjunction with TECHNICAL.md. Coordinate with BL-013. No database layout, installer or privileged runtime account is approved.

### BL-013 – System administrator and fallback administrator

- **Captured:** 2026-12-03.
- **Origin:** Owner's collected notes and recollections.
- **Status:** Proposed system-role model; security feasibility unresolved.
- **Intent:** Separate system administration from genealogical projects. Provide exactly two application-level system role types in the proposed model: system administrator and a mandatory fallback administrator for password recovery. Establish the fallback role during system setup.
- **Owner clarification:** The fallback administrator is intended exclusively to restore access to the Life Tree system administrator account (e.g. forgotten password), not ordinary participant accounts, project keys, protected project content or project responsibility. The system administrator may create and technically restore backups while protected contents remain encrypted, without obtaining usable project keys or plaintext through system privileges. Preserve the project responsible person's decision authority over project-specific restoration as clarified in BL-014.
- **Owner clarification (emergency account):** The fallback administrator is a technical emergency account rather than a designated organizational successor. It need not be assigned to a distinct natural person; authorized administrators may use it for the intended system-access recovery function. The identity of the individual using the account is not part of the role's organizational purpose. Independent credential availability and secure custody, individual attribution of emergency use, and recovery verification remain to be investigated. This does not authorize shared ordinary administrator credentials or additional fallback privileges.
- **Investigation:** Define account provisioning, authorized custody and use, activation, verification, auditing and least privilege for system-administrator access recovery, and distinguish installation-level backup/restore execution from project-specific restoration decisions. Distinguish password reset from recovery of cryptographic keys or encrypted project contents. Neither system role may acquire project plaintext access or a general decryption key solely through system privileges under the confirmed trust requirements in PROJECT.md and TECHNICAL.md. The proposed two-role model does not prescribe the number of PostgreSQL roles or accounts. No recovery mechanism is approved.

### BL-014 – Project role groups and hierarchical authorization

- **Captured:** 2026-12-03.
- **Origin:** Owner's collected notes and recollections.
- **Status:** Requirements-level consolidation accepted by the owner (package 2); the technical delegation rationale is clarified, but PostgreSQL role mapping, effective permissions and security feasibility remain open for Phase D. Transfer to authoritative specifications pending package 5.
- **Intent:** Organize project roles into groups, allow the founder to invite people to groups/roles in the technical sense, and investigate hierarchical permissions. The proposed successor role is technically equivalent to the founder role while the backend restricts its effective powers until the successor assumes project responsibility.
- **Owner clarification:** The project responsible person is accountable for project key management, including decisions on whether to change the randomly generated cryptographic project key, and whether to restore project data to an earlier or backup state. Project administrators have an operational function. Distinguish organizational decision authority from technical execution, possession of usable keys and access to protected data; specific key rotation, recovery, restoration and succession mechanisms remain Phase D investigations. The succession chain in BL-008 is not itself a cryptographic recovery design. The owner confirmed that the successor and project administrator roles are independent; a successor need not perform operational genealogical work or hold the administrator role. Any technical preparation for succession must be distinguished from currently effective operational and organizational permissions.
- **Owner clarification (PostgreSQL role delegation):** The original group proposal concerns technical PostgreSQL role membership and delegation, motivated by the changes introduced in PostgreSQL 16, rather than a requirement for user-defined application groups. The owner contrasted technical and medical user administration with Life Tree's intended small family-project context, where role assignment can occur within the authorized project participant context. This does not imply universal access to project data or remove the distinction between project participants and the installation operator.
- **Verified documentation finding:** PostgreSQL 16 introduced membership-specific ADMIN, INHERIT and SET options and restricted CREATEROLE administration of existing roles to the appropriate ADMIN OPTION. A holder of ADMIN OPTION may grant membership with expanded options to itself; disabling INHERIT and SET is not a robust boundary against deliberate privilege escalation by such a holder. See [PostgreSQL 16 release notes](https://www.postgresql.org/docs/16/release-16.html), [GRANT](https://www.postgresql.org/docs/16/sql-grant.html) and [role attributes](https://www.postgresql.org/docs/16/role-attributes.html); the role-administration requirement also appears in [PostgreSQL 19 role attributes](https://www.postgresql.org/docs/19/role-attributes.html). Documentation review only; no SQL tests performed. Investigate least-privilege delegation, including a narrowly scoped application-controlled assignment mechanism versus direct database-role delegation. Do not equate role membership, invitation, explicit role acceptance and effective authorization. Whether individual application users or projects map to PostgreSQL roles remains open.
- **Investigation:** Distinguish the founder title, current responsible person, successor, project administrators and observers. Define group membership, role acceptance, inheritance, delegation and succession transitions. Ensure effective restrictions are enforced across all authorized access paths and are not bypassed by technical role equivalence, direct database access or alternate APIs. Clarify whether preassigned permissions, cryptographic recovery capabilities and operational powers must be represented separately. Coordinate with BL-008 and BL-013; no group hierarchy, permission matrix or role implementation is approved.

### BL-015 – Browser interface and visualization technology comparison

- **Captured:** 2026-12-03.
- **Origin:** Owner's Phase C discussion and agreement to investigate alternatives.
- **Status:** Investigation proposal; existing technology decisions remain binding.
- **Intent:** Compare accessible browser interface approaches and separate or integrated graphics components for 2D and optional 3D family tree visualization. Candidates include HTML/CSS/JavaScript, SVG, Canvas, WebGL, OGL, Three.js, Babylon.js and AppGameKit HTML5/WebGL (including a hybrid HTML interface and graphics component).
- **Investigation:** Evaluate integration, accessibility, responsive and touch interaction, browser compatibility, representative synthetic graph performance, maintenance, licensing and self-hosting complexity. The owner raised PHP as a possible backend alternative; Python remains the confirmed backend unless explicitly reconsidered and approved. PostgreSQL remains the sole supported database. AppGameKit is not a planned dependency under TECHNICAL.md; any change to this decision requires approval. The owner identified OGL and Three.js as particularly interesting candidates on 2026-12-03, emphasizing small footprint, ease of use, hardware acceleration and permissive licensing. OGL's [project documentation](https://github.com/oframe/ogl) declares Unlicense, zero dependencies and approximately 29 kB minified/compressed for core, math and extras; [Three.js](https://threejs.org/) uses MIT. These are upstream descriptions, not measured Life Tree results. OGL's low-level shader approach and slower observed upstream activity warrant maintainability assessment; compare equivalent feature sets, actual transferred bundle sizes, frame times, memory, node/edge batching, text labels, selection, touch interaction and accessible non-3D alternatives. The reported roughly tenfold size advantage is an unverified comparison, not a performance result. Prefer locally served pinned assets for self-hosting as an investigation candidate. Coordinate with BL-001–004 and GLOSSARY.md. No framework or 3D feature is approved.

### BL-016 – Standard installation and closed family pilot

- **Captured:** 2026-12-03.
- **Origin:** Owner's Phase C discussion and agreement.
- **Status:** Proposed practical validation stages.
- **Intent:** After local development and synthetic-data tests, validate the ordinary standard installation on the owner's PC, create a test project through the intended setup workflow, and later invite family members to a closed pilot. Evaluate setup, project founding, roles, usability, different devices, backup, updates and external access using the same installation process intended for other operators.
- **Investigation:** Establish readiness and acceptance criteria, including security and privacy prerequisites; start with synthetic data. Real personal data and external exposure require separate readiness assessment and approval. The existing connectivity experiment must not be exposed to the Internet. Coordinate with BL-003, BL-004, BL-005/006, BL-008 and BL-017.

### BL-017 – Standard HTTPS access and guided network setup

- **Captured:** 2026-12-03.
- **Origin:** Owner's Phase C proposal and agreement.
- **Status:** Owner-endorsed requirement proposal and deployment investigation; no implementation design approved.
- **Intent:** Provide normal browser access using standard HTTPS port 443, without a port suffix; HTTP port 80 may optionally redirect to HTTPS or support certificate validation. Protected content must not be served over unencrypted external connections. Investigate configurable access limited to the local machine, private network or Internet, with simple guided setup and automated TLS certificate/private-key provisioning and renewal where feasible.
- **Investigation:** Compare Apache, Caddy, Nginx and integrated server options for Windows/Linux; evaluate port conflicts, local certificates and trust, public certificate validation, DNS/DynDNS, CGNAT, VPN or tunnel alternatives, firewall boundaries and updateability. Keep database and internal backend endpoints off the public Internet; distinguish TLS keys from genealogical encryption keys. Respect existing TLS and privacy requirements in TECHNICAL.md. Coordinate with BL-012 and BL-016. No web server, certificate authority, network exposure or installer is approved.

### BL-018 – Change history and auditing

- **Captured:** 2026-12-03.
- **Origin:** Owner's package 2 discussion and explicit confirmation.
- **Status:** Confirmed cross-cutting requirement; directly relevant to Phase D. Detailed design remains open.
- **Intent:** Provide traceability of explicit changes to existing genealogical statements and of relevant organizational and security-related actions. Distinguish the provenance of independently originated statements, the revision history of a statement, and administrative audit records. A previous version of a corrected statement must not automatically become a separate competing statement. Independently originated statements must remain distinguishable.
- **Investigation:** Determine appropriate event coverage, actor and time attribution, previous and new values or references, correction reasons, versioning and access to history. Consider role assignments and withdrawals, succession changes, emergency configuration, key changes, restoration and match/merge approvals as administrative audit examples. Evaluate tamper resistance, confidentiality of audit data and metadata, authorized access, retention, erasure and restoration consistency. Audit records must not create an alternate route to protected genealogical content or usable keys for the installation operator. Coordinate with GLOSSARY.md (Statement), PROJECT.md and TECHNICAL.md privacy and trust requirements, BL-008/013/014 and Phase D domain and security investigations. No audit schema, retention policy, mandatory reason field or implementation is approved.
