# Life Tree – Project Specification

**Status:** Consolidated project foundations – detailed domain and technical specifications remain under development

## 1. Project purpose

Life Tree is a web-based genealogy application intended to support the recording, management, investigation and visualization of genealogical information.

The project aims to provide a suitable foundation for individual genealogical research and collaborative genealogical work.

Life Tree is intended to support the preservation and further development of genealogical knowledge, including information whose origin, interpretation or historical accuracy remains uncertain.

The application must respect the distinction between documented genealogical information and established historical truth.

## 2. Operating model

Life Tree is intended to be self-hosted.

The project developer provides the application source code, documentation and installation guidance as the project develops.

Users or installation operators are responsible for providing and operating their own infrastructure.

The project developer does not provide a central PostgreSQL service.

An installation operator is responsible for providing and technically operating a particular Life Tree installation.

Operating an installation does not automatically establish authority over the genealogical projects or information managed within that installation.

The concrete application architecture, infrastructure requirements and deployment procedures are addressed by the technical specifications.

## 3. Individual and collaborative genealogical work

Life Tree supports individual genealogical research as well as collaborative work within independently managed genealogical projects.

A genealogical project provides an independent working and data context.

Independent projects may represent the same real-world person separately. Their independent existence must not depend on a globally established person identity.

Cross-project collaboration is a confirmed project objective.

Life Tree is intended to support the linking or sharing of genealogical information between independent projects under appropriate conditions without generally requiring the complete merger of their respective data collections.

The mechanisms for identifying, linking, sharing, updating and withdrawing shared information remain subject to investigation.

Cross-project collaboration must respect the applicable privacy, authorization and security requirements.

## 4. Domain-driven development

Domain requirements determine the technical implementation.

Genealogical concepts and requirements must be understood independently of database structures, programming languages and implementation details.

The domain model is based on the distinction between genealogical persons, relationships, information, statements, sources, projects and participating users.

A genealogical person is not necessarily a participating user of the application.

A family tree represents a genealogical view of a relationship network or parts of that network rather than necessarily defining its underlying storage structure.

Genealogical information may be incomplete, uncertain or contradictory. Life Tree is intended to preserve these distinctions instead of automatically reducing them to a single assumed historical truth.

Independently originated statements and their provenance must remain distinguishable, including statements with identical or conflicting content.

The detailed definitions, domain requirements and unresolved modeling questions are addressed by the domain specification.

The detailed domain model remains subject to ongoing investigation. No particular database representation follows automatically from these project principles.

## 5. Responsibility and organizational boundaries

Life Tree distinguishes between the following functions:

- Software developer: development and provision of the application.
- Installation operator: provision and technical operation of a particular installation.
- Project responsible person: overall organizational responsibility for a genealogical project.
- Project administrator: operational administration of a genealogical project within the applicable authority.

These functions are distinct, although the same person may perform more than one of them.

Organizational responsibility for a genealogical project is distinct from its operational administration and the technical operation of the underlying installation.

The installation operator does not automatically obtain genealogical decision-making authority or access rights merely through the operation of the infrastructure.

Project responsibility, operational administration, participation and succession are governed by the applicable domain requirements.

The detailed role definitions, assignment rules, authorization requirements and succession procedures are addressed by the domain and technical specifications.

Organizational and technical functions defined within Life Tree do not automatically determine statutory or legal responsibilities.

The applicable legal responsibilities remain subject to separate investigation.

## 6. Privacy and trust

Privacy and the responsible handling of genealogical information are fundamental project requirements.

Private genealogical information must be protected against unauthorized access.

The protection of private genealogical content must not depend solely on trust in the installation operator.

The fundamental trust commitment of Life Tree is that the technical operation of an installation must not, by itself, enable access to protected private genealogical content.

Legitimate participation in a genealogical project and the associated authorized access must be distinguished from the technical operation of the installation.

This trust commitment must be supported by the actual security architecture rather than solely by organizational restrictions or voluntary operator conduct.

Technical security requirements, including encryption, access control, operator-independent confidentiality and recovery restrictions, are defined in [TECHNICAL.md](TECHNICAL.md) and future approved security specifications.

The security architecture must also account for the confirmed requirements concerning the searchability of protected genealogical information.

The concrete protection scope, threat model and technical implementation remain subject to investigation.

The trust commitment describes a project requirement, not an already implemented or verified security property.

Real genealogical data remains within the respective private environment and must not be published in the public repository.

## 7. Project knowledge and documentation

The Life Tree ChatGPT Space serves as the collaborative ideas lab.

Confirmed requirements and decisions are transferred to the appropriate repository documents following the established approval process.

Historical investigations, proposed solutions and unresolved questions must remain distinguishable from confirmed requirements and decisions.

Confirmation of a requirement does not automatically authorize its implementation or publication.

Only development-relevant information approved for publication may be transferred to the public repository. Private information and confidential source material must remain protected.

Project documentation follows the responsibilities and approval procedures defined in [AGENTS.md](AGENTS.md).

Each confirmed requirement or decision has an authoritative documentation location.

Technical constraints and decisions are maintained in [TECHNICAL.md](TECHNICAL.md). Additional domain or technical specifications may be introduced following joint approval.

## 8. Specification scope and further development

This document establishes the overarching project goals, operating model, domain principles and trust requirements of Life Tree.

It does not constitute a complete domain specification, database model, application architecture or security architecture.

The confirmed project foundations provide the basis for further domain and technical investigations.

The concrete implementation of unresolved requirements must not be anticipated through undocumented assumptions or unapproved technical decisions.

The remaining consolidation work and open investigations are tracked in [TODO.md](TODO.md).

The current development status and next concrete work step are documented in [HANDOFF.md](HANDOFF.md).

All further development follows the working rules and authorization requirements defined in [AGENTS.md](AGENTS.md).
