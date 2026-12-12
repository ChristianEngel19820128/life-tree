# Life Tree – Domain Glossary

This glossary defines domain terms and records the confirmed detailed domain principles that apply to them. Overarching project requirements are defined in [PROJECT.md](PROJECT.md). Open questions do not establish requirements or implementation decisions. This document does not prescribe a database schema.

## Index

- [Comment thread](#comment-thread)
- [Cross-project cooperation](#cross-project-cooperation)
- [Derived relationship](#derived-relationship)
- [Directly recorded relationship](#directly-recorded-relationship)
- [Evidence](#evidence)
- [Family tree](#family-tree)
- [Founder](#founder)
- [Genealogical display label](#genealogical-display-label)
- [Genealogical information network](#genealogical-information-network)
- [Historical truth](#historical-truth)
- [Information object](#information-object)
- [Information value](#information-value)
- [Installation operator](#installation-operator)
- [Invitation](#invitation)
- [Observer](#observer)
- [Participation](#participation)
- [Permission](#permission)
- [Person](#person)
- [Person identity](#person-identity)
- [Person relationship network](#person-relationship-network)
- [Person–user association](#personuser-association)
- [Preferred statement](#preferred-statement)
- [Project](#project)
- [Project access recovery](#project-access-recovery)
- [Project administrator](#project-administrator)
- [Project responsible person](#project-responsible-person)
- [Project role](#project-role)
- [Protected file](#protected-file)
- [Real-world person](#real-world-person)
- [Relationship](#relationship)
- [Relationship type](#relationship-type)
- [Shadow mode](#shadow-mode)
- [Software developer](#software-developer)
- [Source](#source)
- [Source dependency](#source-dependency)
- [Statement](#statement)
- [Statement revision history](#statement-revision-history)
- [Succession chain](#succession-chain)
- [Successor](#successor)
- [Temporal and geographical information](#temporal-and-geographical-information)
- [User](#user)
- [Visibility rule](#visibility-rule)
- [Visibility stewardship](#visibility-stewardship)

## Persons and identity

### Person

An independent genealogical object representing a real-world person within a project.

- **Principles:** A person can exist independently of known family relationships. Each project maintains its own person objects. Independent representations of the same real-world person in different projects are intentional.
- **Distinction:** A person is not necessarily a user of the application. Cross-project consolidation of information does not merge the independent person objects into a single global object.
- **Open questions:** Minimum information, identification, duplicate detection and consolidation within a project. Owner-requested investigation (2026-12-12): whether and under what conditions to create unnamed or hypothetical person objects, e.g. ancestors of known grandparents. Distinguish an individual whose existence is supported but identity/details are unknown, a hypothesis with uncertain existence or relationship/identity, and a purely presentational empty ancestry position. Preserve uncertainty and provenance; do not treat a graphical placeholder or a presumed relationship as an established historical fact or infer authority from it. See TECHNICAL.md D.7.4.2. No final minimum-data or creation policy selected.
- **References:** [PROJECT.md](PROJECT.md), sections 3–4; F09, F10, F15.

### Real-world person

The actual human being represented by one or more genealogical person objects.

- **Principles:** The same real-world person may be represented independently in multiple projects.
- **Distinction:** The real-world person and the genealogical objects representing that person are not identical.
- **Reference:** F15.

### Person identity

The correspondence between genealogical representations and the real-world person to whom they refer.

- **Principles:** Independent projects have no system-mediated knowledge of corresponding person objects in other projects without authorized collaboration. Cross-project matching is permitted only in the context of such collaboration. Following a match, genealogical information may be shared or selectively transferred while the respective project-specific person objects, independent projects and provenance of statements remain distinct. Full project consolidation is a separate authorized procedure; preserve source identity and provenance through protected mappings and appropriate retained origin information rather than assuming permanent existence of both projects. See [cross-project cooperation](#cross-project-cooperation).
- **Principles of cross-project authorization:** Intentional matching and merging require express cooperation by an authorized project administrator from each participating project, and these must be two distinct natural persons even if one account holds administrative roles in both projects. This four-eyes principle applies before matching, not only before merging. See [TECHNICAL.md](TECHNICAL.md#cross-project-access-and-delegation) for the corresponding cryptographic prerequisite and unresolved enforcement questions.
- **Open questions:** Identity determination, uncertain matches, matching and consolidation scope, approval lifecycle and mechanisms, and whether a lasting link for subsequent updates is established.
- **Reference:** [PROJECT.md](PROJECT.md), sections 3–4; F15.

### Visibility rule

A project-context restriction governing whether genealogical information may be disclosed, to whom, and at which level of detail.

- **Principles:** Implement the personal control and continued protection requirements of PROJECT.md section 6. Account for individual information objects and relationships, including information affecting multiple persons, rather than assuming an unrestricted person-wide entitlement. Effective restrictions must apply to authorized access paths and derived presentations, not merely hide fields in the interface. The project responsible person defines general observation visibility. The affected person controls personal restrictions within applicable shared-information rights and legal requirements. Effective observation visibility follows the most restrictive applicable rule: the general project mask is an upper bound and neither personal release nor optional viewer preferences may exceed it. Apply inherited visibility protection to genealogical descendants without their own user account, taking account of living ancestors with user accounts and personal visibility settings across both ancestral branches, potentially including multiple generations. Apply the four-eyes principle through independent contributing ancestors and use the most restrictive applicable inherited rule. A participant's own personal visibility settings replace inherited settings for that person's data, whether stricter or less restrictive, within general project limits and applicable shared-information rights; propagate their own settings to descendants without accounts. This includes participating children with applicable decision-making capacity, whose own restrictions cannot be overridden merely by a parent's preference. Prefer investigating the nearest eligible living ancestor with an account and valid own rules on each independent ancestry path, stopping that path at the first qualifying ancestor; combine per-information restrictions and count each natural person only once. Prefer allowing a single eligible contributor to strengthen protection, with independent confirmation for relaxation of existing inherited protection. Retain protection pending a valid transition; use a protective project default where no eligible contributor exists. Exact eligibility, confirmation and fallback procedures and legal capacity/representation safeguards remain open. This propagation does not itself grant authority to edit the descendant's data or establish legal representation. Clarify whether administrators may independently impose narrower disclosure rules or only implement the responsible person's policy.
- **Distinction:** A personal display preference merely changes presentation; a visibility rule restricts actual disclosure to an audience in a work context; an access or processing prohibition excludes the specified actor/action even in administrative work. The rule, authority to change it, permission to read or maintain underlying information, and the technical ability to decrypt it are distinct. A reduced representation must not change the original genealogical value or its precision. Ordinary observation (including an administrator's ordinary view) must respect disclosure restrictions; otherwise authorized administrative maintenance must remain possible for visibility-restricted records where permitted. A person's own access remains subject to identity, shared-information rights and applicable restrictions; no implied blanket administrative access, existence disclosure or override of a processing prohibition.
- **Open questions:** Rule granularity, visibility levels (e.g. full date, year only, restricted audience or hidden), defaults, precedence among multiple applicable personal/descendant masks, overlapping interests and relationships, which maintenance access is necessary and permissible, authorization of changes, access by non-participants, and whether rules share the common object structure or need specialized representation.
- **Reference:** Owner-confirmed privacy refinement during D.2.2; [PROJECT.md](PROJECT.md#6-privacy-and-trust); [TECHNICAL.md](TECHNICAL.md#visibility-and-stewardship-enforcement).

### Visibility stewardship

Project-specific responsibility for maintaining or changing visibility rules for a deceased person's genealogical information within an explicitly authorized scope.

- **Principles:** Follow the owner-endorsed direction of reversing the inherited visibility mechanism: investigate eligible living descendants on independent descent paths, with the deceased person's valid lifetime wishes taking precedence within applicable law and other affected persons' rights. Prefer scoped shared stewardship, most restrictive applicable rules, and independent confirmation of protection relaxation; consider express lifetime designation of eligible successors before automatic descendant selection. The project responsible person is the preferred final organizational fallback where no eligible willing successor is available, without automatic reading, operational or cryptographic authority. Death does not automatically remove protection. Offer an explicit optional lifetime preference allowing specified personal restrictions to lapse after verified death; absent such a decision, retain protection. Do not waive other affected persons' rights or applicable processing prohibitions. Stewardship grants neither general project-administration authority nor automatic access to all information. It must not bypass the rights of other affected persons or applicable legal requirements.
- **Distinction:** Stewardship is not an automatic inheritance of statutory data subject rights, legal succession, project succession, or a cryptographic capability.
- **Open questions:** Designation during life; nearest living generation versus nearest eligible living descendant in each branch; multiple or conflicting claimants (including a more restrictive interim rule as a candidate); biological and adoptive kinship, surviving partners, no descendants, non-participating or minor relatives, identity and eligibility verification, consent, revocation, dispute resolution, and limits preventing blanket suppression of unrelated information. Investigate uncertain or disputed life status, missing persons, corrections and evidence of death. A missing-person report or elapsed time alone must not trigger transfer; assess how a recorded death assertion is verified before authority changes. Maintain appropriate protection pending a valid transition. The direction of descendant selection and priority of valid personal wishes are owner-endorsed; exact designation, eligibility, branch stopping, confirmation, fallback, conflict and transfer procedures remain investigation candidates, not an approved algorithm or legal representation regime.
- **Reference:** Owner-confirmed privacy refinement during D.2.2; [PROJECT.md](PROJECT.md#6-privacy-and-trust).

## Relationships and networks

### Relationship

An independent piece of genealogical information describing a typed connection between two objects and capable of having properties of its own.

- **Principles:** Relationships may be accurate, inaccurate or uncertain. Independently originated statements about a relationship remain distinguishable. Relationships between persons and between a person and an informational object follow the same fundamental information model.
- **Distinction:** Relationships are not restricted to connections between persons.
- **Open questions:** Allocation of properties among the connected objects, the relationship and individual statements, including the association of sources.
- **References:** F12, F18–F22; subsequent B.4.2 clarification.

### Relationship type

The domain meaning of the connection described by a relationship.

- **Principles:** Biological and adoptive parenthood must remain distinguishable.
- **Examples:** Has birth date; is the biological mother of; is the adoptive mother of.
- **Open questions:** Permitted object types, direction, symmetry, temporal validity and multiple relationships.
- **References:** F12, F16.

### Genealogical display label

The displayed wording for a stable genealogical information or relationship type.

- **Principles:** Provide recommended standard labels. The project responsible person can optionally customize labels for the project, including graph labels, in scripts and languages other than German and English, independently of the selected menu language. Standard labels can be restored. Custom wording must not change semantic identity, relationship direction, search semantics or permissions; biological and adoptive parenthood must remain distinguishable.
- **Distinction:** A display label is not a user-defined semantic type. Creation of new semantic types is a separate open question, not an approved feature.
- **Open questions:** Label overrides and fallback, clarity of presentation, Unicode and bidirectional rendering, label visibility, auditability and protection of semantic metadata. See [TECHNICAL.md](TECHNICAL.md#internationalization).
- **Reference:** Backlog consolidation, BL-007.

### Genealogical information network

The entirety of genealogical objects and their typed relationships within a project.

- **Distinction:** Includes informational objects and their connections, not only relationships between persons.
- **Reference:** Subsequent B.4.2 clarification.

### Person relationship network

The part of the genealogical information network consisting of persons and relationships between them.

- **Principles:** May contain disconnected components.
- **Reference:** F13.

### Family tree

A genealogical view of a person relationship network or parts of it, potentially supplemented by further genealogical information.

- **Principles:** Users must be able to explore freely selectable portions of the person relationship network within their permissions, not only browse individual person records. The view must make relevant missing information, uncertainties and conflicting statements recognizable without exposing restricted information. These indicators describe the state of genealogical knowledge, not a determination of historical truth.
- **Distinction:** A family tree does not necessarily define an independent storage structure.
- **Open questions:** Filters, visualization, saved views and the potential added value of an optional interactive three-dimensional view compared with a conventional two-dimensional view. Evaluate legibility, navigation, accessibility and performance; 3D visualization is an investigation candidate, not an approved feature.
- **Reference:** F14; [PROJECT.md](PROJECT.md), section 4.

### Directly recorded relationship

A relationship recorded on the basis of an explicit genealogical statement rather than inferred solely from other relationships.

- **Principles:** Recording fundamental relationships is preferred. A relationship that is normally derivable may nevertheless be directly recorded when its underlying relationships are unknown.
- **Status:** Working definition, subject to refinement during domain modeling.
- **Reference:** F17.

### Derived relationship

A relationship inferred from other relationships.

- **Distinction:** Direct recording and derivation describe the origin of relationship information, not an absolute classification of relationship types. Inferred developments must remain distinguishable from explicitly recorded statements; known locations do not establish a specific travel route.
- **Open questions:** Treatment of uncertain or conflicting underlying relationships and whether derived relationships are stored.
- **Status:** Working definition, subject to refinement during domain modeling.
- **Reference:** F17.

## Information and statements

### Information object

An independent genealogical object representing an information value that can be connected to other objects through typed relationships.

- **Principles:** Distinct genealogical matters have independent information objects even when their values are identical. Intentional redundancy is acceptable. Information objects are created as needed for recorded information; unused input fields do not require empty information objects.
- **Distinction:** Equality of content alone does not establish a shared object identity.
- **References:** F18–F21; B.4.3 clarification.

### Information value

The actual content of an information object, such as a date or a name.

- **Principles:** Independently originated statements concerning the same genealogical matter may reference the same information object when their values agree. Different values are represented separately.
- **Distinction:** Correcting information about one genealogical matter must not unintentionally affect other genealogical matters. Preserve original genealogical spellings independently of display language and search normalization.
- **References:** F20–F21; B.4.3 clarification.

### Temporal and geographical information

Genealogical information concerning dates, periods and places with potentially incomplete or uncertain precision.

- **Principles:** Support exact, incomplete and approximate dates, intervals and temporal bounds, as well as absent information without inventing missing components. Support differing degrees of precision and uncertainty in locations; preserve historical place names. Distinguish recorded information from inferred developments.
- **Open questions:** Representation of temporal uncertainty and historical place identity, matching semantics for incomplete and uncertain dates, geographical and temporal search, and later visualization. See [TECHNICAL.md](TECHNICAL.md#date-and-range-search).
- **Reference:** Backlog consolidation, BL-001 (architectural requirements).

### Statement

An independently originated piece of genealogical information concerning a particular matter.

- **Principles:** Independently originated statements and their provenance remain distinguishable even when their contents agree. Conflicting statements may coexist. A change history does not replace the parallel preservation of independently originated statements.
- **Distinction:** A statement does not necessarily establish a historical fact. Its content is distinguishable from the individual statement and can be expressed through the participating objects and the relationship type. Statement content is not defined as an additional independent object type at this stage.
- **Open questions:** Allocation of properties and sources, correction of statements and versioning.
- **References:** F19, F22, F31; B.4.3 clarification.

### Statement revision history

Traceable changes to an existing genealogical statement.

- **Principles:** Preserve the distinction between independently originated statements and revisions of the same statement. An earlier corrected value does not automatically become a separate competing statement. Changes to statements must be traceable.
- **Distinction:** Statement revision history, provenance of independent statements and administrative audit records serve distinct purposes.
- **Open questions:** Revision representation, actor/time attribution, previous and new values or references, correction reasons, authorized access, retention, erasure and restoration consistency. See [TECHNICAL.md](TECHNICAL.md#audit-and-diagnostic-records).
- **Reference:** Backlog consolidation, BL-018.

### Preferred statement

A statement selected as authoritative for a genealogical matter by appropriately authorized persons.

- **Principles:** Project administrators select the preferred statement within their applicable authority. The selection provides a clear primary presentation, not a restriction on access to other statements. Competing statements remain preserved and accessible when authorized, and their existence is indicated where permitted. The selection may be accompanied by a reason. Applicable personal data controls remain in effect.
- **Distinction:** Selecting a preferred statement does not establish historical truth.
- **References:** F22, F32.

### Comment thread

A sequence of comments associated with a genealogical information object for purpose-specific discussion and collaborative information management.

- **Principles:** Observers must be able to comment on accessible information objects within their applicable permissions.
- **Distinction:** Object-related comments support genealogical work; they are not a general chat or private messaging function. See [PROJECT.md](PROJECT.md), section 1.
- **Open questions:** Detailed comment permissions, moderation, retention and association with information objects and statements.
- **Reference:** Confirmed clarification during B.5, 2026-12-03.

## Sources and evidence

### Source

The identifiable origin of genealogical information.

- **Principles:** Sources and the statements obtained from them must remain distinct. A source may be associated with multiple statements, and a statement may have multiple sources. Statements without sources are permitted but must be identifiable as such. Extensive documentary proof and full source-document attachments are optional. A source may be described without uploading its digital representation.
- **Open questions:** Source types, storage, identification and access rights.
- **References:** F23–F27.

### Protected file

A protected digital file that can be associated with sources or genealogical information.

- **Principles:** A general file-object mechanism must not be restricted in principle to images. Storage is distinct from individual associations. A single stored file may be reused through independent associations within a project, e.g. a source scan or a coat of arms associated with several persons. Such an assignment does not establish entitlement to the coat of arms for all family members.
- **Principles of lifecycle:** Removing one association must not automatically delete the file while other valid associations remain; applicable personal-data erasure requirements must be considered separately. Do not automatically consolidate files across projects. Authorization of each association and file access must respect project independence and privacy.
- **Distinction:** A file representing a source is distinct from the source and its statements. A file can also represent genealogical information independently of source documentation. Reuse of stored bytes does not equate distinct genealogical matters or establish identical provenance.
- **Principles of duplicate handling:** Support hash-based detection of byte-identical file contents during upload within the respective project. Detection identifies candidates for authorized project-administrative review; it must not automatically reject, merge or delete independent submissions solely on the basis of a matching hash. Consolidation of redundant binary contents is a deliberate action within applicable administrative authority, preserving independent logical file identities, associations, provenance, applicable visibility restrictions and erasure requirements. No cross-project duplicate detection or shared binary storage is intended. Similarity detection for independently scanned, photographed or modified files is not required by this decision.
- **Open questions:** Association and access model, lifecycle, file formats, metadata, protected comparison mechanism, duplicate review and consolidation procedures, and technical storage (no algorithm or implementation approved). See [PROJECT.md](PROJECT.md) sections 1 and 5 and [TECHNICAL.md](TECHNICAL.md#protected-file-storage).
- **Reference:** Backlog consolidation, BL-010/011; owner-confirmed duplicate handling refinement during D.2.6 (2026-12-09).

### Evidence

Source-related information that supports or challenges a genealogical statement.

- **Principles:** A source association may be specified more precisely by identifying the relevant location within the source.
- **Distinction:** Evidence is not defined as an additional independent object type at this stage.
- **References:** F23–F28; B.4.4 clarification.

### Source dependency

A substantive or historical dependency of one source on another source.

- **Principles:** Sources that agree do not necessarily constitute independent evidence.
- **Open questions:** Recording and representation of source dependencies.
- **Reference:** F29.

### Historical truth

The actual historical state of affairs, irrespective of how it is documented genealogically.

- **Principles:** Neither the existence of evidence nor a majority of agreeing statements automatically establishes historical truth. The software must not automatically infer historical truth from a majority of agreeing statements.
- **Distinction:** A [preferred statement](#preferred-statement) is not equivalent to historical truth.
- **References:** F28, F30.

## Users and participation

### User

An independent object representing an acting participant in the application.

- **Principles:** A user is distinct from a genealogical person. A user has a stable internal identity, general account/profile data and project associations; authorized profile changes, including the user display name, do not change the internal identity. Use a system-wide unique login identifier distinct from the stable internal user ID and the non-unique display name; investigate an automatically generated suggested login identifier. Only the natural person associated with an account may initiate or decline personal account recovery; authorized project administrators may prepare project-scoped recovery packages, not independently reset or take over the account. A verified email address is optional for ordinary participants; the installation operator determines applicable email requirements for founding and project administration. A single associated project is expected in ordinary private use, but multiple independent associations must be supported. Participation in a project requires an associated genealogical person within that project. Check for an existing account and existing project participation when issuing and accepting invitations; reuse an authenticated existing account within the same installation, and do not duplicate established participation or silently convert an invitation into account recovery. Resolve ambiguous identity or association through authorized clarification. Each project retains its own person object, person–user association, roles and permissions. Normal genealogical work takes place in distinct project views; multi-project participation alone must not expose, match, link or consolidate their information.
- **Distinction:** Not every genealogical person is associated with a user.
- **References:** F33–F36; B.4.5 clarification.

### Participation

Authorized involvement of a user in a genealogical project.

- **Principles:** Every participating user has an associated genealogical person in the respective project. No family relationship to other persons is required. Participation and available activities are subject to applicable permissions. A person may be invited to participate whether or not a genealogical representation already exists. See [invitation](#invitation).
- **Open questions:** Invitation and onboarding procedures, permission assignment and participation lifecycle.
- **References:** F35–F36; B.4.5 clarification.

### Invitation

A persistent administrative object outside the genealogical information network, used for a unified project onboarding process. Use the same invitation mechanism during project founding and established project operation, subject to the applicable lifecycle state, offered role and authorization prerequisites.

- **Principles:** An authorized invitation uses a link securely bound to the existing project-specific person ID when inviting an already recorded person. When inviting an unrecorded person, the inviter supplies at least given name and surname as provisional invitation data. Issuance alone creates no genealogical person. After successful acceptance, establish the person object if necessary, then the user/participant association. The invitation does not become a genealogical object; its provisional data need not be decomposed into genealogical information objects. Provide an alternative entry through the installation's known main page by pasting the received invitation or recovery link for local validation and initiation of the corresponding procedure; do not require following the received link. See TECHNICAL.md, Invitation security.
- **Recipient checks:** In both variants compare entered given name and surname and, whenever already known, date of birth against the recorded or provisional data. Authorized project administrators manually clarify discrepancies rather than guessing or automatically rejecting the association. The purpose is to check that the invitation reached the intended person, typically within trusted personal communication outside Life Tree; matching attributes are not proof of identity or authentication. An additional cryptographically randomly generated, expiring, single-use invitation credential replaces the earlier six-digit PIN as the preferred design: 25 independently uniform characters from A–Z and 0–9, displayed in five groups of five separated by delimiters. See TECHNICAL.md, Invitation security.
- **Consent:** Explicit acceptance of the offered role and its associated rights and responsibilities is required before participation. See [project role](#project-role).
- **Admission:** An authorized invitation constitutes advance approval of the specified participation under its conditions. Complete valid acceptance automatically when recipient checks (including the invitation credential and applicable identity details), role consent, current authority and all other applicable prerequisites are satisfied; do not require a second routine administrator approval. Refer discrepancies or other unresolved exceptions for appropriately authorized handling.
- **Lifecycle:** Invitations are temporary administrative records, not durable project assets. The intended recipient may explicitly decline a pending invitation, triggering revocation and controlled deletion of the temporary invitation and its associated enrollment package; apply expiry and one-time consumption as well. Exclude invitation data and temporary enrollment key packages from regular backups; no entitlement to restore an open invitation. Established participation, durable key access and necessary protected evidence of completed consent remain distinct. See [TECHNICAL.md](TECHNICAL.md#backup-restoration-erasure-and-interchange).
- **Open questions:** Secure link binding without unnecessary disclosure, token and invitation credential delivery, lifetime (24 hours was only a proposal), attempt limits, replay prevention, verification, discrepancy handling, authenticated account reuse, duplicate or incorrect associations, safe creation, expiry, revocation and retention. Invitation data and credentials remain protected. See [TECHNICAL.md](TECHNICAL.md#invitation-security).
- **Reference:** Backlog consolidation, BL-005/006.

### Project access recovery

A project-scoped administrative procedure for restoring an existing participant's lost authorized access, based on the same temporary link and credential mechanism as an invitation, but not a new admission.

- **Principles:** An appropriately authorized project administrator may prepare project-scoped recovery for an existing participant and deliver the recovery link directly, typically through trusted private contact. Only the associated natural person may initiate or decline their personal account recovery; administrative preparation or revocation of a project-scoped package does not confer authority to reset the account. Preserve the existing internal user and project-person identities and established participation. Restore only currently authorized project access; each affected project requires its own authorized recovery. No cross-project disclosure, grant, or automatic restoration of other project keys.
- **Lifecycle:** Recovery links and packages are temporary, expiring and single-use. The recipient may explicitly decline and thereby cancel the pending procedure and trigger controlled deletion of its temporary records/packages; likewise remove redeemable material after successful completion or expiry. Preserve necessary protected evidence separately; exclude temporary packages from regular backups in the same manner as invitations.
- **Distinction:** Project key reprovisioning, system-wide account authentication recovery, device replacement, password change, compromised-key rotation and organizational succession are distinct. A recovery link does not itself recreate lost keys, prove identity, or authorize a project administrator to take over an installation-wide account or other projects.
- **Open questions:** Authenticated recipient and administrator binding, independent account recovery authority, permitted key paths and personal restrictions, phishing resistance, new-key generations, privileged-role recovery, notification, concurrent requests, revocation and loss of all recovery paths. See TECHNICAL.md, Project-scoped recovery and phishing resistance (D.6.2).
- **Reference:** Owner's D.6.2 refinement (2026-12-10).

### Observer

A project participant whose primary activity is viewing released genealogical information and contributing object-related comments rather than directly maintaining genealogical statements.

- **Principles:** Observers must be able to view authorized person records, family tree excerpts and competing statements, and comment on accessible information objects. The general observer view does not include the full change history of other persons' data; distinguish simultaneously valid competing statements from superseded revisions. Preserve applicable own-data rights and authorized administrative access to history. Observers may edit their own genealogical information and determine its visibility. Direct editing of other persons' genealogical statements and selection of preferred statements are not observer base rights; investigate shared information, independent assertions, source integrity and revision handling for own-data edits. Operational base rights are fixed for the observer and administrator roles; no individual operational role exceptions.
- **Distinction:** Observation is not exclusively passive participation. Applicable personal data controls and rights over one's own information remain unaffected. The ordinary observation context of an administrator follows observer disclosure rules and does not activate elevated administrative privileges. Role assignment and active work context are distinct.
- **Open questions:** Detailed fixed role rights, including whether a uniform observer submission workflow for own source material is appropriate without direct statement editing or administration. Source submission, approval/association, statement correction and selection of preferred statements are distinct actions; consider other affected persons. Earlier individually extended operational role rights are superseded; no default upload entitlement or submission workflow approved.
- **Reference:** Confirmed clarification during B.5, 2026-12-03.

### Person–user association

The connection between a user and the genealogical representation of that human being within the respective project.

- **Principles:** The association is required for project participation but is not required for the existence of a genealogical person. An association alone does not grant specific permissions.
- **Open questions:** Cardinality, identity verification, creation and association during invitations, incorrect associations and the handling of deceased users.
- **References:** F33–F36; B.4.5 clarification.

## Projects, roles and responsibilities

### Project

An independently managed working and data context for genealogical research.

- **Principles:** Each project retains its internal identifier from creation; its descriptive name may be changed by authorized action without changing project identity. Projects retain their independence during ordinary authorized cross-project collaboration; full consolidation is an explicitly authorized exception, see [cross-project cooperation](#cross-project-cooperation). Project lifecycle distinguishes initial setup, standby pending role acceptance and other founding prerequisites, active operation, and a protected [shadow mode](#shadow-mode) for a successfully consolidated source project pending controlled final deletion. Regular genealogical work is not available during setup, standby or shadow mode. Following initial activation, missing succession coverage does not automatically return the project to standby; see [succession chain](#succession-chain).
- **Open questions:** Allowed setup actions, activation prerequisites, rejection/expiry, state transitions and their enforcement.
- **Distinction:** A project is not equivalent to a family tree.
- **References:** [PROJECT.md](PROJECT.md), section 3; F11.

### Founder

The permanent historical title of the person initiating a project and designated as its initial responsible person.

- **Principles:** One person may initiate setup. Founding must present concise, readable information about responsibilities, available options and prerequisites. Initial activation requires explicit acceptance by the initial responsible person and a distinct successor. The same founding requirements apply to the first and all subsequent projects. The system administrator has no organizational founding authority merely by virtue of system administration. Any person with access to the Life Tree installation may initiate project founding, including an unauthenticated visitor without an existing account. Neither existing project participation nor a separate personal founding permission or system administrator approval is required. Establish the personal identity and applicable role acceptance before authorized project activation. A project exists during founding standby but is not available for regular genealogical work. The system administrator defines the founding deadline duration and permitted extension duration. Only the authenticated founder may explicitly extend the deadline within the applicable policy; no automatic extension from ordinary activity or invitation issuance. Automatically delete an expired project that has not been activated, through controlled cleanup; the founding deadline does not apply to active projects.
- **Distinction:** The founder title grants no inherent permissions or continuing project responsibility. It is not a technical authorization role.
- **Open questions:** Detailed founding workflow, allowed actions before activation and precise content/legal assessment of founding guidance.
- **Reference:** Backlog consolidation, BL-008.

### Cross-project cooperation

Authorized cooperation between independent genealogical projects, without an assumed global person identity.

- **Principles:** Distinguish (1) comparison without modification of the genealogical collections, (2) comparison followed by approved information updates in one or both projects with both projects continuing independently, and (3) full project consolidation into one of the participating projects, followed by retention of the source project in shadow mode until separate final deletion. Specify the cooperation purpose and intended direction before comparison; approve comparison separately from the concrete transfer plan after reviewing candidate mappings, differences and conflicts. A one-way supplementation does not authorize reverse updates; both directions must be expressly scoped when intended. Provide regular authorized processing feedback for longer operations. Retain the confirmed two-distinct-person administrator approval requirement before intentional matching and merging, the project-specific cryptographic prerequisites and applicable personal-data controls. Preserve independently originated statements, competing claims and provenance; a match does not establish historical truth.
- **Distinction:** The procedures do not establish ongoing automatic synchronization. Genealogical consolidation does not automatically transfer users' participation, roles, succession, permissions, keys or other administrative information. The owner confirmed offering all source participants observer invitations to the destination project, acceptable directly from their existing installation account after login; preserve existing destination membership rather than automatically changing its role. Admission remains consent-based and subject to authorized invitation issuance, identity mapping and current protection requirements. Destination objects remain within the destination project's identity and protection context.
- **Open questions:** Detailed transfer scope, directional plan representation, conflict resolution, identity/reference mapping, migration approval and validation, version checks and optional phase-dependent editing freezes, whether additional consent of both project responsible persons is required for full consolidation, handling of existing memberships and responsibilities, consent and withdrawal, audit, and coordination of concurrent changes.
- **Reference:** Owner-confirmed D.2.6 refinement (2026-12-09); [PROJECT.md](PROJECT.md#3-individual-and-collaborative-genealogical-work); [TECHNICAL.md](TECHNICAL.md#cross-project-access-and-delegation).

### Shadow mode

A protected reference state of a source project after successful full consolidation into another project, pending a separately authorized final deletion.

- **Principles:** Retain the source collection as a reference for explicitly authorized administrative review in the destination context; regular genealogical work in the source project ceases. The original source responsible person remains responsible, with restricted operation availability in shadow mode; retain the existing organizational and operational role model rather than introducing a shadow-specific role or parallel administration system. Prefer investigating suspension of ordinary observer entry without deleting membership, leaving authorized account-level project status and destination invitations available. Preserve applicable personal protection and rights procedures. Consider controlled reactivation as a candidate, not an automatic reversal of consolidation. Preserve source identities, provenance and relevant revision history within applicable privacy and retention requirements. Destination administrative status alone does not grant source-project access. Applicable personal-data controls remain effective. Final deletion is a separate controlled operation, not an automatic consequence of consolidation. Necessary and lawfully retained provenance in the destination must not depend solely on continued availability of the source project.
- **Distinction:** Shadow mode is not ordinary standby, an unrestricted archive, a backup or a second actively synchronized project. Retention does not establish indefinite access or override erasure obligations.
- **Open questions:** Exact access policy, including whether ordinary source observers retain any project entry/read access or only see the destination invitation and status in their account; allowed actions of the responsible person, succession coverage, retention duration and review triggers, verification of completeness and unresolved matters, exceptional corrections or reactivation/rollback, final deletion approval, recovery and key lifecycle. No fixed retention period or automatic deletion/activation rule is approved.
- **Reference:** Owner-confirmed D.2.6 refinement (2026-12-09); [TECHNICAL.md](TECHNICAL.md#cross-project-access-and-delegation).

### Project responsible person

The person holding overall organizational responsibility for a genealogical project, as distinguished from its operational administration.

- **Principles:** Each project has exactly one responsible person. The installation operator determines whether email verification is required under general founding and administrative prerequisites. Missing required email verification on otherwise authorized succession must not freeze an established project. The responsible person determines general project-wide observation visibility within applicable personal and system protection requirements. This person appoints project administrators and designates one or more successors through offers requiring the recipient's explicit acceptance (four-eyes principle); a declined or expired offer does not establish a role. The responsible person may separately act as an administrator. The role is primarily organizational, including applicable legal responsibilities (without itself determining statutory status), decisions on project key management including whether to change the randomly generated project key, and decisions on restoration of project data to an earlier or backup state. Distinguish organizational decision authority from technical execution, possession of usable keys and protected data access. The responsible person must be able to provision the necessary administrative key capabilities for validly appointed administrators without dependence on an existing active administrator; distinguish this provisioning capability from operational permission and plaintext access. The owner prefers a structured project recovery plan covering relevant protection scopes, succession and backups. The responsible person manages succession coverage and permissible emergency preparations, project file usage within system limits, and project-specific display labels; see the corresponding domain principles and PROJECT.md section 5.
- **Open questions:** Delegation, conflict resolution, transfer of responsibility and mechanisms for key management and restoration decisions.
- **References:** [PROJECT.md](PROJECT.md), section 5; F37–F41.

### Project administrator

A person responsible for operational administration of a genealogical project within the applicable authority.

- **Principles:** Multiple administrators may be appointed by the project responsible person. Each appointment requires the explicit consent of the appointee and satisfaction of applicable system-defined founding/administrator prerequisites. Operational project administration is independent of the organizational responsible-person and successor functions. Distinguish ordinary observation from an explicitly activated administrative work context of the same account. In ordinary observation, apply observer disclosure rules rather than elevated administrative access; in administrative work, the fixed role normally permits inspection of genealogical data and its change history and operational editing, distinct from observation visibility. Actual applicable access or processing prohibitions remain binding. Investigate whether and under what conditions a personal restriction can prevent operational editing, and when such restrictions may expire. See [visibility rule](#visibility-rule).
- **Open questions:** Specific permissions, delegation, moderation, context activation and termination, reauthentication, session duration, concurrent tabs and the indication of the active context. No automatic unrestricted reading privilege is approved.
- **References:** [PROJECT.md](PROJECT.md), section 5; F38–F41.

### Successor

The designated person intended to assume the role of project responsible person.

- **Principles:** At project creation, the responsible person and the designated successor must be different persons. Project creation is completed only after both explicitly accept their respective roles. Successors have an organizational function independent of operational project administration and need not perform genealogical work. Technical preparation for succession must not be equated with currently effective authority. A verified email address is recommended for a designated successor, not mandatory merely for holding that designation. When assuming project responsibility, display a warning if the required verified email address is missing; do not suspend or return an established project to standby on that basis. See TECHNICAL.md, Guided provisioning and system administration.
- **Distinction:** Organizational, legal and technical succession must be investigated separately. The role does not automatically confer legal heirship.
- **Open questions:** Replacement, unavailability, transfer procedures and recovery arrangements.
- **References:** F42–F44.

### Succession chain

An ordered set of designated successors for continuity of project responsibility.

- **Principles:** An established project must maintain at least one successor, without a fixed maximum. Successors explicitly accept their roles and know they join an ordered chain. Prepare successors technically in advance for an ordered succession procedure. At the actual transition require active consent again before transfer of responsibility; on decline proceed to the next eligible successor in order, until one accepts. When a successor assumes responsibility, the others advance in order. The new responsible person may supplement or reorder the chain. Notify successors of changes in position.
- **Vacancy:** If the requirement is no longer met, notify the current responsible person directly and retain a visible warning until coverage is restored; acknowledgement alone is insufficient. Remediation remains the responsible person's obligation, not the installation operator's. No automatic suspension or return to standby is authorized.
- **Emergency preparation:** If no eligible successor accepts or can be identified, invoke a preconfigured special procedure. Provide a sensible default and allow the responsible person to adapt permissible emergency procedures in advance during normal operation. The owner endorses offering complementary, configurable project-specific recovery options to restore normal operation, including independently stored emergency information as a possible parallel path. Preserve the mandatory regular succession chain. Distinguish determination of legitimate organizational authority from cryptographic recoverability; neither alone establishes the other. See [TECHNICAL.md](TECHNICAL.md#organizational-succession-and-project-emergency-recovery-d66). The toolset may be extended. A time-limited vote among all participants or all administrators and an administrator-recorded date of death as a trigger remain investigation candidates only; they are not the selected default. A recorded death date does not itself verify death or authorize transfer. No procedure may be introduced during an emergency to circumvent security, grant the operator project authority by virtue of system operation, or equate organizational succession with cryptographic recovery.
- **Open questions:** Transition triggers, initiative to assume responsibility, replacement, notifications and escalation, consent on position changes, eligibility, quorum, erroneous or abusive triggers, conflicting/corrected death statements, and availability of cryptographic recovery capabilities. No transfer without active acceptance, specific emergency default, trigger, timeout or technical implementation is approved.
- **Reference:** Backlog consolidation, BL-008/014.

### Installation operator

The person or entity providing and technically operating a particular Life Tree installation.

- **Distinction:** Technical operation does not in itself confer genealogical decision-making authority or access to protected private genealogical content. See the trust requirements in [PROJECT.md](PROJECT.md), sections 5–6, and [TECHNICAL.md](TECHNICAL.md).
- **References:** F45–F48.

### Software developer

The person or entity developing and providing the Life Tree application.

- **Distinction:** Development and provision of the software are distinct from operating a particular installation and managing genealogical projects. These functions may be performed by the same person. Software-defined functions do not automatically determine statutory or legal responsibilities.
- **References:** [PROJECT.md](PROJECT.md), sections 2 and 5; F45–F48.

### Project role

A defined function and area of responsibility within a genealogical project.

- **Principles:** Each role assignment, including subsequent new roles, requires explicit consent of the intended person. Permission withdrawal is a separate matter. The only operational project roles are administrator and observer, each with fixed base rights and no individually customized operational role exceptions. The responsible person (exactly one) and successors (ordered chain) are separate, purely organizational functions and do not themselves confer operational rights. The same person may separately hold an operational role. Distinguish organizational functions, effective permissions and technical or cryptographic capabilities.
- **Distinction:** A role describes a function and responsibility; a [permission](#permission) determines which actions are authorized.
- **Open questions:** Exact fixed role actions, moderation and authorized organizational procedures; no additional operational role or individual base-right exceptions.
- **References:** F36–F41; B.4.6 clarification.

### Permission

An authorization to perform a particular action within the applicable scope.

- **Distinction:** Permissions are distinct from organizational roles and from a person–user association. Effective authorization also depends on the active project and work context, action, affected information and applicable restrictions and prerequisites.
- **Open questions:** Fixed operational role-action mappings, individual data visibility and personal rights, organizational authority and enforcement mechanisms (not individualized operational base rights). Investigate separate authority to set/change administrative rules, permission to know their applicable values, and their effective scope, including ordinary participants' access to their own effective limits and permissions without access to confidential administrative information. See [TECHNICAL.md](TECHNICAL.md#administrative-information-and-scoped-participation).
- **References:** F36, F50; B.4.6 clarification.
