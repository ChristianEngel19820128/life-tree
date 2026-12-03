# Life Tree – Domain Glossary

This glossary defines domain terms and records the confirmed detailed domain principles that apply to them. Overarching project requirements are defined in [PROJECT.md](PROJECT.md). Open questions do not establish requirements or implementation decisions. This document does not prescribe a database schema.

## Index

- [Derived relationship](#derived-relationship)
- [Directly recorded relationship](#directly-recorded-relationship)
- [Family tree](#family-tree)
- [Genealogical information network](#genealogical-information-network)
- [Person](#person)
- [Person identity](#person-identity)
- [Person relationship network](#person-relationship-network)
- [Real-world person](#real-world-person)
- [Relationship](#relationship)
- [Relationship type](#relationship-type)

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

- **Distinction:** A family tree does not necessarily define an independent storage structure.
- **Open questions:** Filters, visualization and saved views.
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
