# Life Tree – Project Specification

**Status:** Consolidated project foundations – detailed domain and technical specifications remain under development

## 1. Project purpose

Life Tree is a web-based genealogy application intended to support the recording, management, investigation and visualization of genealogical information.

The project aims to provide a suitable foundation for individual genealogical research and collaborative genealogical work.

Life Tree is intended to support the preservation and further development of genealogical knowledge, including information whose origin, interpretation or historical accuracy remains uncertain.

The application must respect the distinction between documented genealogical information and established historical truth.

Life Tree is a purpose-specific genealogy application, not a social media platform or a general communication service. Object-related comment threads support genealogical discussion and collaborative information management. A general chat or private messaging function is outside the intended scope. Feature decisions must be guided by the genealogical purpose of the application. Life Tree supports optional protected files for genealogical information and source documentation, but is not intended as a general family photo or video archive. Relevant files are not categorically excluded merely because of their media format; practical storage and performance limits apply. See [GLOSSARY.md](GLOSSARY.md#protected-file) and [TECHNICAL.md](TECHNICAL.md#protected-file-storage).

## 2. Operating model

Life Tree is primarily intended for private self-hosting, particularly by individual family researchers and small groups working together in a family context. A typical working assumption is one to three active participants per project, based on the project owner's prior market exploration and observations of use. This is a design orientation, not a verified market statistic or a limit on project size.

Installation, configuration and ongoing maintenance must remain manageable for the intended users. Routine system administration should be possible as comprehensively as feasible through a dedicated Life Tree frontend administration context; see [TECHNICAL.md](TECHNICAL.md#guided-provisioning-and-system-administration). Larger projects are not excluded. Offering a publicly operated service is an open future option, not a current commitment; its additional technical, organizational and legal requirements would need separate investigation.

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

Support three distinct authorized cooperation procedures: comparison without changes to either genealogical data collection; comparison followed by approved updates while both projects remain independent; and consolidation into one of the participating projects. Following successful consolidation, retain the source project temporarily in a protected shadow mode as a reference for authorized administration of the destination project until a separate, controlled final deletion. Ordinary collaboration must not require consolidation, and consolidation must not imply automatic transfer of organizational authority or access rights. See [GLOSSARY.md](GLOSSARY.md#cross-project-cooperation) and [GLOSSARY.md](GLOSSARY.md#shadow-mode).

The mechanisms for identifying, linking, sharing, updating, consolidating and withdrawing shared information, and for controlled shadow-mode retention and deletion, remain subject to investigation.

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

The detailed domain model remains subject to ongoing investigation. No particular database representation follows automatically from these project principles. User-selectable German and English interface languages are required, with technical extensibility from the beginning. Project-specific genealogical display labels are independent of menu language and stable domain meaning; see [GLOSSARY.md](GLOSSARY.md#genealogical-display-label) and [TECHNICAL.md](TECHNICAL.md#internationalization).

## 5. Responsibility and organizational boundaries

Life Tree distinguishes between the following functions:

- Software developer: development and provision of the application.
- Installation operator: provision and technical operation of a particular installation.
- Project responsible person: overall organizational responsibility for a genealogical project.
- Project administrator: operational administration of a genealogical project within the applicable authority.

These functions are distinct, although the same person may perform more than one of them.

Organizational responsibility for a genealogical project is distinct from its operational administration and the technical operation of the underlying installation.

The installation operator does not automatically obtain genealogical decision-making authority or access rights merely through the operation of the infrastructure. The operator sets system-wide acceptable file-size and resource limits. Within those limits the project responsible person decides what and how much file material is appropriate for the project. Provide practical recommendations and configurable options rather than unnecessarily prescribing appropriate genealogical practice; security and applicable legal requirements remain binding.

Project responsibility, operational administration, participation and succession are governed by the applicable domain requirements. System administration and its mandatory technical emergency access account are separate from genealogical project roles and organizational succession; see [TECHNICAL.md](TECHNICAL.md#system-access-and-recovery).

The detailed role definitions, assignment rules, authorization requirements and succession procedures are addressed by the domain and technical specifications.

Organizational and technical functions defined within Life Tree do not automatically determine statutory or legal responsibilities.

The applicable legal responsibilities remain subject to separate investigation.

## 6. Privacy and trust

Privacy and the responsible handling of genealogical information are fundamental project requirements.

Private genealogical information must be protected against unauthorized access.

Applicable European and German data protection requirements, including the GDPR and applicable German data protection legislation, must be considered throughout development. Data protection by design and by default are fundamental development principles. Technical and organizational protection measures must be appropriate to the risks and take the state of the art into account. Residual risks must be assessed, mitigated where feasible and documented. No absolute security or verified legal compliance is claimed by this specification.

Users must be able to exercise control over their own personal information represented within a project, including restricting its visibility and sharing. This principle includes participating children, with age-appropriate support for independent privacy decisions as an educational goal, subject to applicable capacity, representation, shared-information rights and legal requirements; investigate the detailed safeguards separately. The application must support applicable rights of access, rectification, erasure and restriction of processing. The detailed mechanisms and their interaction with independently originated statements, genealogical relationships, other persons' rights and applicable legal requirements remain subject to investigation.

Living persons must have appropriate control over the visibility and level of detail of their own genealogical information, subject to identity verification, the rights of other affected persons and applicable legal requirements. A person's death must not automatically release previously restricted information; support an optional explicit lifetime choice for specified personal restrictions to lapse after verified death, without bypassing other affected persons' rights or applicable prohibitions. Life Tree is intended to support a project-specific transfer of visibility stewardship to living relatives, particularly descendants, with existing personal preferences respected in principle. The eligibility, transfer procedure, scope and conflict resolution remain to be investigated. Visibility stewardship is distinct from statutory data subject rights, legal succession, project administration and access to protected content; it does not automatically grant general administrative or reading privileges. See [GLOSSARY.md](GLOSSARY.md#visibility-rule) and [GLOSSARY.md](GLOSSARY.md#visibility-stewardship).

Distinguish personal disclosure restrictions in ordinary observation from complete restrictions on access or processing and from purely personal display preferences. Reduced-detail disclosure must preserve original information and permit otherwise authorized genealogical maintenance. Project administrators must have distinct ordinary observation and explicitly activated administrative work contexts. In ordinary observation, apply the same disclosure rules as for an ordinary observer (including applicable personal rights), without activating elevated administrative access. In the administrative context, permit necessary inspection and maintenance within the administrator's specific authority and applicable personal-data controls; no blanket right to read protected information follows from administrative status. A visibility restriction alone must not unnecessarily exclude records from authorized maintenance. A prohibition on access or processing remains effective in every context. See [GLOSSARY.md](GLOSSARY.md#visibility-rule) and [GLOSSARY.md](GLOSSARY.md#project-administrator).

The protection of private genealogical content must not depend solely on trust in the installation operator.

The fundamental trust commitment of Life Tree is that technical operation of an installation must not, by itself, provide a regular authorized or administrative means of reading protected private genealogical content. This commitment is not a guarantee of absolute security. Risks arising from privileged interference with running systems and data processing must be investigated, reduced where feasible and transparently documented; the precise threat model and acceptable residual risks remain to be established.

Legitimate participation in a genealogical project and the associated authorized access must be distinguished from the technical operation of the installation.

This trust commitment must be supported by the actual security architecture rather than solely by organizational restrictions or voluntary operator conduct.

Life Tree must support detection of security-relevant installation and configuration deficiencies within its technically observable scope and provide understandable information to affected users, not only the installation operator. Distinguish verified conditions, detected deficiencies and conditions that cannot be reliably checked. Warnings must not substitute for mandatory protection requirements or imply that an installation is independently trustworthy. Investigate appropriate responses, including preventing affected protected processing when mandatory prerequisites fail. The limitations of self-checks under deliberate privileged interference must be communicated. See [TECHNICAL.md](TECHNICAL.md#security-configuration-verification-and-user-information).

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
