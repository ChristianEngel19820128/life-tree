# Life Tree – Domain Glossary

This glossary defines domain terms and records the confirmed detailed domain principles that apply to them. Overarching project requirements are defined in [PROJECT.md](PROJECT.md). Open questions do not establish requirements or implementation decisions. This document does not prescribe a database schema.

## Index

- [Person](#person)
- [Person identity](#person-identity)
- [Real-world person](#real-world-person)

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
