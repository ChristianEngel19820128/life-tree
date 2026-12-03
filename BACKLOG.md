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
- **Status:** Proposed refinement of confirmed participation and person-user association principles in GLOSSARY.md.
- **Intent:** Invite an existing person from the project database using an invitation link bound to that person's project-specific ID. Present an acceptance form and compare the entered data with the corresponding genealogical record. Require at least given name and surname for this comparison; consider date of birth as an additional attribute.
- **Investigation:** Determine how the person ID is represented or securely bound to the invitation without unnecessary disclosure. Evaluate identity assurance, secure invitation tokens, validity, replay prevention, duplicate or incorrect associations, handling spelling differences and incomplete data, and explicit role acceptance. Matching names or birth dates alone must not be assumed to authenticate a person or authorize access. No invitation protocol is approved.

### BL-006 – Invite a person not yet represented in the project

- **Captured:** 2026-12-03.
- **Origin:** Owner's collected notes and recollections.
- **Status:** Proposed onboarding refinement.
- **Intent:** Allow an authorized invitation of someone not yet recorded as a genealogical person, including someone without a family relationship to existing persons. Require at least given name and surname, create the corresponding person record and establish the person-user association for participation.
- **Investigation:** Determine who supplies the minimum data, when the record is created, how consent and identity checks work, how duplicates and unaccepted invitations are handled, and whether other minimum attributes are needed. Coordinate with BL-005 and the confirmed participation principles in GLOSSARY.md.

### BL-007 – Interface languages and internationalization

- **Captured:** 2026-12-03.
- **Origin:** Owner's collected notes and recollections.
- **Status:** Proposed functional and early implementation requirement.
- **Intent:** Make the user interface selectable in German and English. Establish UTF-8 support from the beginning of implementation; other European languages may be added later.
- **Investigation:** Plan translation-ready text resources, Unicode handling across browser, backend, database and search normalization, locale-dependent formatting and language preferences. Preserve original genealogical spellings. Additional languages and implementation libraries are not approved.

### BL-008 – Project founding, titles and activation workflow

- **Captured:** 2026-12-03.
- **Origin:** Owner's collected notes, partly recalling already confirmed founding principles.
- **Status:** Proposed workflow refinement; existing two-person founding and consent requirements remain binding (GLOSSARY.md, Successor and Project role).
- **Intent:** One person may initiate a project and its setup. Designate the founder as the initial project responsible person and a distinct second person as the successor (owner's term: heir). The project remains in setup/standby and does not become active or editable for genealogical work until both accept their respective roles. Provide a clear explanation of requirements and responsibilities during founding. The founder has a distinct title; other titles reflect organizational or operational responsibilities.
- **Investigation:** Define allowed setup actions, activation conditions, rejection or expiry, replacement of the designated successor, role and title transitions, and whether founder is a persistent historical title distinct from current responsibility. Coordinate with BL-005/006 and BL-014. Do not equate designated successor with legal heirship.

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
- **Investigation:** Distinguish PostgreSQL roles, application system roles and project roles; establish the minimum privileges and credentials needed for initial provisioning, normal operation and upgrades. Clarify how elevated initial credentials are removed or protected, and investigate automatic schema/table creation in conjunction with TECHNICAL.md. Coordinate with BL-013. No database layout, installer or privileged runtime account is approved.

### BL-013 – System administrator and fallback administrator

- **Captured:** 2026-12-03.
- **Origin:** Owner's collected notes and recollections.
- **Status:** Proposed system-role model; security feasibility unresolved.
- **Intent:** Separate system administration from genealogical projects. Provide exactly two application-level system role types in the proposed model: system administrator and a mandatory fallback administrator for password recovery. Establish the fallback role during system setup.
- **Investigation:** Define the recovery target (system administrator account, ordinary user accounts or other cases), appointment, separation of persons, consent, activation, verification, auditing and least privilege. Distinguish password reset from recovery of cryptographic keys or encrypted project contents. Neither system role may acquire project plaintext access or a general decryption key solely through system privileges under the confirmed trust requirements in PROJECT.md and TECHNICAL.md. The proposed two-role model does not prescribe the number of PostgreSQL roles or accounts. No recovery mechanism is approved.

### BL-014 – Project role groups and hierarchical authorization

- **Captured:** 2026-12-03.
- **Origin:** Owner's collected notes and recollections.
- **Status:** Proposed technical representation of project roles; security feasibility unresolved.
- **Intent:** Organize project roles into groups, allow the founder to invite people to groups/roles in the technical sense, and investigate hierarchical permissions. The proposed successor role is technically equivalent to the founder role while the backend restricts its effective powers until the successor assumes project responsibility.
- **Investigation:** Distinguish the founder title, current responsible person, successor, project administrators and observers. Define group membership, role acceptance, inheritance, delegation and succession transitions. Ensure effective restrictions are enforced across all authorized access paths and are not bypassed by technical role equivalence, direct database access or alternate APIs. Clarify whether preassigned permissions, cryptographic recovery capabilities and operational powers must be represented separately. Coordinate with BL-008 and BL-013; no group hierarchy, permission matrix or role implementation is approved.
