# Life Tree – Domain Glossary

This glossary defines domain terms and records the confirmed detailed domain principles that apply to them. Overarching project requirements are defined in [PROJECT.md](PROJECT.md). Open questions do not establish requirements or implementation decisions. This document does not prescribe a database schema.

## Index

- [Comment thread](#comment-thread)
- [Derived relationship](#derived-relationship)
- [Directly recorded relationship](#directly-recorded-relationship)
- [Evidence](#evidence)
- [Family tree](#family-tree)
- [Genealogical information network](#genealogical-information-network)
- [Historical truth](#historical-truth)
- [Information object](#information-object)
- [Information value](#information-value)
- [Installation operator](#installation-operator)
- [Observer](#observer)
- [Participation](#participation)
- [Permission](#permission)
- [Person](#person)
- [Person identity](#person-identity)
- [Person relationship network](#person-relationship-network)
- [Person–user association](#personuser-association)
- [Preferred statement](#preferred-statement)
- [Project](#project)
- [Project administrator](#project-administrator)
- [Project responsible person](#project-responsible-person)
- [Project role](#project-role)
- [Real-world person](#real-world-person)
- [Relationship](#relationship)
- [Relationship type](#relationship-type)
- [Software developer](#software-developer)
- [Source](#source)
- [Source dependency](#source-dependency)
- [Statement](#statement)
- [Successor](#successor)
- [User](#user)

## Persons and identity

### Person

An independent genealogical object representing a real-world person within a project.

- **Principles:** A person can exist independently of known family relationships. Each project maintains its own person objects. Independent representations of the same real-world person in different projects are intentional.
- **Distinction:** A person is not necessarily a user of the application. Cross-project consolidation of information does not merge the independent person objects into a single global object.
- **Open questions:** Minimum information, identification, duplicate detection and consolidation within a project.
- **References:** [PROJECT.md](PROJECT.md), sections 3–4; F09, F10, F15.

### Real-world person

The actual human being represented by one or more genealogical person objects.

- **Principles:** The same real-world person may be represented independently in multiple projects.
- **Distinction:** The real-world person and the genealogical objects representing that person are not identical.
- **Reference:** F15.

### Person identity

The correspondence between genealogical representations and the real-world person to whom they refer.

- **Principles:** Independent projects have no system-mediated knowledge of corresponding person objects in other projects without authorized collaboration. Cross-project matching is permitted only in the context of such collaboration. Following a match, genealogical information may be consolidated while the respective project-specific person objects, independent projects and provenance of statements remain distinct.
- **Open questions:** Identity determination, uncertain matches, matching and consolidation mechanisms, and whether a lasting link for subsequent updates is established.
- **Reference:** [PROJECT.md](PROJECT.md), sections 3–4; F15.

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

- **Distinction:** Direct recording and derivation describe the origin of relationship information, not an absolute classification of relationship types.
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
- **Distinction:** Correcting information about one genealogical matter must not unintentionally affect other genealogical matters.
- **References:** F20–F21; B.4.3 clarification.

### Statement

An independently originated piece of genealogical information concerning a particular matter.

- **Principles:** Independently originated statements and their provenance remain distinguishable even when their contents agree. Conflicting statements may coexist. A change history does not replace the parallel preservation of independently originated statements.
- **Distinction:** A statement does not necessarily establish a historical fact. Its content is distinguishable from the individual statement and can be expressed through the participating objects and the relationship type. Statement content is not defined as an additional independent object type at this stage.
- **Open questions:** Allocation of properties and sources, correction of statements and versioning.
- **References:** F19, F22, F31; B.4.3 clarification.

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

- **Principles:** Sources and the statements obtained from them must remain distinct. A source may be associated with multiple statements, and a statement may have multiple sources. Statements without sources are permitted but must be identifiable as such.
- **Open questions:** Source types, storage, identification and access rights.
- **References:** F23–F27.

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

- **Principles:** A user is distinct from a genealogical person. Participation in a project requires an associated genealogical person within that project.
- **Distinction:** Not every genealogical person is associated with a user.
- **References:** F33–F36; B.4.5 clarification.

### Participation

Authorized involvement of a user in a genealogical project.

- **Principles:** Every participating user has an associated genealogical person in the respective project. No family relationship to other persons is required. Participation and available activities are subject to applicable permissions. An existing genealogical person may be invited to participate.
- **Open questions:** Invitation and onboarding procedures, permission assignment and participation lifecycle.
- **References:** F35–F36; B.4.5 clarification.

### Observer

A project participant whose primary activity is viewing released genealogical information and contributing object-related comments rather than directly maintaining genealogical statements.

- **Principles:** Observers must be able to view authorized person records, family tree excerpts and competing statements, and comment on accessible information objects. Direct editing of genealogical statements and selection of preferred statements require separate authorization.
- **Distinction:** Observation is not exclusively passive participation. Applicable personal data controls and rights over one's own information remain unaffected.
- **Open questions:** Detailed permission matrix and role assignment.
- **Reference:** Confirmed clarification during B.5, 2026-12-03.

### Person–user association

The connection between a user and the genealogical representation of that human being within the respective project.

- **Principles:** The association is required for project participation but is not required for the existence of a genealogical person. An association alone does not grant specific permissions.
- **Open questions:** Cardinality, identity verification, creation and association during invitations, incorrect associations and the handling of deceased users.
- **References:** F33–F36; B.4.5 clarification.

## Projects, roles and responsibilities

### Project

An independently managed working and data context for genealogical research.

- **Principles:** Projects retain their independence during authorized cross-project collaboration. See [person identity](#person-identity).
- **Distinction:** A project is not equivalent to a family tree.
- **References:** [PROJECT.md](PROJECT.md), section 3; F11.

### Project responsible person

The person holding overall organizational responsibility for a genealogical project, as distinguished from its operational administration.

- **Principles:** Each project has exactly one responsible person. This person appoints project administrators and may also act as an administrator.
- **Open questions:** Delegation, decision-making authority, conflict resolution and transfer of responsibility.
- **References:** [PROJECT.md](PROJECT.md), section 5; F37–F41.

### Project administrator

A person responsible for operational administration of a genealogical project within the applicable authority.

- **Principles:** Multiple administrators may be appointed by the project responsible person. Each appointment requires the explicit consent of the appointee.
- **Open questions:** Specific permissions, delegation and the relationship to moderation functions.
- **References:** [PROJECT.md](PROJECT.md), section 5; F38–F41.

### Successor

The designated person intended to assume the role of project responsible person.

- **Principles:** At project creation, the responsible person and the designated successor must be different persons. Project creation is completed only after both explicitly accept their respective roles.
- **Distinction:** Organizational, legal and technical succession must be investigated separately. The role does not automatically confer legal heirship.
- **Open questions:** Replacement, unavailability, transfer procedures and recovery arrangements.
- **References:** F42–F44.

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

- **Principles:** Each role assignment requires the explicit consent of the intended person.
- **Distinction:** A role describes a function and responsibility; a [permission](#permission) determines which actions are authorized.
- **Open questions:** Additional roles, moderation and delegation.
- **References:** F36–F41; B.4.6 clarification.

### Permission

An authorization to perform a particular action within the applicable scope.

- **Distinction:** Permissions are distinct from organizational roles and from a person–user association.
- **Open questions:** Assignment of permissions, individual rights, role mappings, delegation and enforcement mechanisms.
- **References:** F36, F50; B.4.6 clarification.
