# Life Tree – Backlog

## Purpose

This document temporarily captures new ideas, remembered requirements and open questions that do not belong to the current work package.

Entries distinguish recalled or proposed requirements from optional investigation candidates. An entry does not authorize implementation or establish a final design. Review the backlog at suitable work-package boundaries and transfer clarified items to their authoritative specification or to [TODO.md](TODO.md) when agreed. Remove transferred or resolved entries from the active backlog; Git history preserves their origin and resolution. The current work remains defined by [HANDOFF.md](HANDOFF.md).

## Consolidation status

On 2026-12-04 the owner approved the transfer of accepted requirements and open investigations from BL-005/006/007/008/011/012/013/014/018 to [PROJECT.md](PROJECT.md), [GLOSSARY.md](GLOSSARY.md), [TECHNICAL.md](TECHNICAL.md) and [TODO.md](TODO.md). The architectural requirements of BL-001 and BL-010 were transferred while their later feature work remains below. Original IDs and detailed discussion history are preserved in the [pre-transfer backlog](https://github.com/ChristianEngel19820128/life-tree/blob/61290f989a3b070bcceb3886aeb2437a6796f5bf/BACKLOG.md). Remaining entries do not authorize implementation.

## Active entries

### BL-001 – Genealogical timeline and family migration

- **Captured:** 2026-12-03.
- **Origin:** Owner's recollection of the original project-start discussion.
- **Status:** Architectural requirements accepted by the owner (package 4); detailed timeline and migration visualization remain later-stage work. Architectural requirements transferred.
- **Intent:** Present genealogical developments across a selectable period of time, including geographical movements of a family or family line between places. Support exploration of chronological developments rather than only static person records and family tree excerpts.
- **Transferred scope:** Confirmed temporal/geographical precision, uncertainty, historical place names and distinction of recorded and inferred information are defined in [GLOSSARY.md](GLOSSARY.md#temporal-and-geographical-information); domain representation and search investigations are tracked in TODO.md (D.2/D.5).
- **Remaining investigation:** Detailed timeline and family migration visualization, temporal filtering interface and integration with geographical and family tree views. No map, timeline layout, 3D integration or inference algorithm is approved.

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
- **Owner-confirmed design principle (2026-12-04):** Prefer optionality where it provides proportionate value. Optionality means enabling appropriate freedom of choice, not offering as many settings as possible. Provide sensible, understandable defaults and practical recommendations rather than imposing unnecessary requirements. Enable decisions at the appropriate level of responsibility and avoid unnecessary configuration complexity. Security requirements, data integrity and applicable legal requirements must not be made optional. Apply this principle across usability and workflow design; it does not approve any particular setting or interface implementation.
- **Investigation:** Define role-specific user journeys, navigation, comprehensible symbols with appropriate text alternatives and accessible interaction. Include the confirmed ordinary observation and explicitly activated administrative work contexts (see PROJECT.md section 6 and GLOSSARY.md, Project administrator), e.g. safe shared family-tree presentation without elevated disclosure, clear context indication and return to ordinary observation. Coordinate technical enforcement and session/context transitions with D.6; no interface workflow or layout is approved. Investigate optional single-project/multi-project setup profiles, understandable feature defaults and safe later transitions in coordination with BL-019 and [TECHNICAL.md](TECHNICAL.md#cooperation-initiation-and-installation-profiles). Coordinate responsive layouts (BL-003), themes (BL-002), preferences (BL-009) and the confirmed language, invitation, founding and role requirements in GLOSSARY.md and TECHNICAL.md. Detailed workflows and UI design are not yet approved.

- **Owner-endorsed investigation direction (2026-12-09):** Investigate coherent person/object editing forms with transient local editing and explicit save of related changes rather than saving each input. Preserve independent information identities, current permissions, version/conflict checks, safe unsaved-change/discard handling and grouped server-side persistence/index maintenance. No persistent unprotected drafts or mandatory extra edit mode; consider batch-editing workflows only where demonstrated benefit justifies them. See [TECHNICAL.md](TECHNICAL.md#organizational-versions-transactional-maintenance-and-rebuilds-d59). No form layout or implementation approved.

### BL-009 – User-specific options and preferences

- **Captured:** 2026-12-03.
- **Origin:** Owner's collected notes and recollections.
- **Status:** Proposed functional requirement.
- **Intent:** Provide settings and options for each user, including relevant interface preferences.
- **Investigation:** Define account-wide versus project-specific and device-specific preferences, defaults, persistence, language requirements in PROJECT.md and TECHNICAL.md, theme (BL-002), layout (BL-003) and separation from permission and personal-data controls. No settings catalogue or storage scheme is approved.

### BL-010 – Family coats of arms

- **Captured:** 2026-12-03.
- **Origin:** Owner's collected notes and recollections.
- **Status:** Project-local attachment reuse principle accepted by the owner (package 4); detailed coat-of-arms feature remains later-stage work. Architectural requirement transferred.
- **Intent:** Allow authorized users to upload family coats of arms and associate them with genealogical persons.
- **Transferred scope:** Project-local attachment reuse and independent associations are defined in [GLOSSARY.md](GLOSSARY.md#protected-file), with storage investigations in TECHNICAL.md.
- **Remaining investigation:** Genealogical meaning, provenance, applicable permissions, display and assignment of coats of arms, without assuming entitlement for all family members. No object type, cardinality or storage design is approved.

### BL-015 – Browser interface and visualization technology comparison

- **Captured:** 2026-12-03.
- **Origin:** Owner's Phase C discussion and agreement to investigate alternatives.
- **Status:** Investigation proposal; existing technology decisions remain binding.
- **Intent:** Compare accessible browser interface approaches and separate or integrated graphics components for 2D and optional 3D family tree visualization. Candidates include HTML/CSS/JavaScript, SVG, Canvas, WebGL, OGL, Three.js, Babylon.js and AppGameKit HTML5/WebGL (including a hybrid HTML interface and graphics component).
- **Investigation:** Evaluate integration, accessibility, responsive and touch interaction, browser compatibility, representative synthetic graph performance, maintenance, licensing and self-hosting complexity. The owner raised PHP as a possible backend alternative; Python remains the confirmed backend unless explicitly reconsidered and approved. PostgreSQL remains the sole supported database. AppGameKit is not a planned dependency under TECHNICAL.md; any change to this decision requires approval. The owner identified OGL and Three.js as particularly interesting candidates on 2026-12-03, emphasizing small footprint, ease of use, hardware acceleration and permissive licensing. OGL's [project documentation](https://github.com/oframe/ogl) declares Unlicense, zero dependencies and approximately 29 kB minified/compressed for core, math and extras; [Three.js](https://threejs.org/) uses MIT. These are upstream descriptions, not measured Life Tree results. OGL's low-level shader approach and slower observed upstream activity warrant maintainability assessment; compare equivalent feature sets, actual transferred bundle sizes, frame times, memory, node/edge batching, text labels, selection, touch interaction and accessible non-3D alternatives. The reported roughly tenfold size advantage is an unverified comparison, not a performance result. Prefer locally served pinned assets for self-hosting as an investigation candidate. D.7.1 follow-up (2026-12-11): the owner reaffirmed OGL (oframe/ogl) as a suitable candidate for the intended low-complexity WebGL investigation. Reviewed upstream [package metadata](https://github.com/oframe/ogl/blob/master/package.json), [npm package/version information](https://www.npmjs.com/package/ogl?activeTab=versions) and [project documentation](https://github.com/oframe/ogl). npm lists 1.0.11 as latest, Unlicense, and zero declared runtime dependencies; package uses ES modules with src/index.js entry point. Investigate pinned npm acquisition or retrieval of the version-specific npm package archive (https://registry.npmjs.org/ogl/-/ogl-1.0.11.tgz), verified local extraction/serving of required modules and browser-relative import or import map, without embedding external source in the Life Tree Git tree. Node.js/npm or a bundler may be useful at acquisition/build time but is not inherently necessary for browser execution of these modules; do not require a separate JS build stack without demonstrated need. Avoid runtime CDN dependency. Preserve license text and verify artifact provenance/integrity, module paths, MIME types, browser/GPU compatibility and CSP, maintenance status and actual rendering/usability/performance during the later visualization investigation. The observed upstream release/activity interval warrants review. No package downloaded, hash verified, version pinned for Life Tree, build/runtime test, library selection or feature implementation authorized. Coordinate with BL-001–004 and GLOSSARY.md. No framework or 3D feature is approved.

### BL-016 – Standard installation and closed family pilot

- **Captured:** 2026-12-03.
- **Origin:** Owner's Phase C discussion and agreement.
- **Status:** Proposed practical validation stages.
- **Intent:** After local development and synthetic-data tests, validate the ordinary standard installation on the owner's PC, create a test project through the intended setup workflow, and later invite family members to a closed pilot. Evaluate setup, project founding, roles, usability, different devices, backup, updates and external access using the same installation process intended for other operators.
- **Investigation:** Establish readiness and acceptance criteria, including security and privacy prerequisites; start with synthetic data. Real personal data and external exposure require separate readiness assessment and approval. The existing connectivity experiment must not be exposed to the Internet. Coordinate with BL-003, BL-004 and BL-017 and the confirmed invitation and founding requirements in GLOSSARY.md.

### BL-017 – Standard HTTPS access and guided network setup

- **Captured:** 2026-12-03.
- **Origin:** Owner's Phase C proposal and agreement.
- **Status:** Owner-endorsed requirement proposal and deployment investigation; no implementation design approved.
- **Intent:** Provide normal browser access using standard HTTPS port 443, without a port suffix; HTTP port 80 may optionally redirect to HTTPS or support certificate validation. Protected content must not be served over unencrypted external connections. Investigate configurable access limited to the local machine, private network or Internet, with simple guided setup and automated TLS certificate/private-key provisioning and renewal where feasible.
- **Additional owner-endorsed investigation (2026-12-09):** Evaluate independent network profiles (local machine, offline LAN, Internet-connected LAN, authorized Internet access), trusted local CA/self-signed leaf and public DNS-validated certificates, certificate trust distribution and renewal, including mobile devices. No warning bypass or automatic network exposure; see [TECHNICAL.md](TECHNICAL.md#network-access-and-offline-tls). No server/CA/profile implementation is approved.
- **Investigation:** Compare Apache, Caddy, Nginx and integrated server options for Windows/Linux; evaluate port conflicts, local certificates and trust, public certificate validation, DNS/DynDNS, CGNAT, VPN or tunnel alternatives, firewall boundaries and updateability. Keep database and internal backend endpoints off the public Internet; distinguish TLS keys from genealogical encryption keys. Respect existing TLS and privacy requirements in TECHNICAL.md. Coordinate with the guided provisioning requirements in TECHNICAL.md and BL-016. No web server, certificate authority, network exposure or installer is approved.

### BL-019 – Project discussion and administration boards

- **Captured:** 2026-12-04.
- **Origin:** Owner's proposal and clarification after pre-Phase D consolidation.
- **Status:** Owner-endorsed functional requirements; detailed design and prioritization remain open.
- **Intent:** Provide a deliberately limited, purpose-specific discussion facility beyond object-related comments, not general forum software. A general project discussion board (owner's term: Schwarzes Brett) is available to project participants within their applicable permissions. A separate administration board (Verwalterbrett) is restricted to project administration. Provide a topic overview and an individual topic page with chronological contributions. Participants authorized for the respective topic may append contributions and edit their own latest contribution. Allow a referenced discussion topic to be opened directly from genealogical information, to keep lengthy discussions out of the object comment thread.
- **Protection:** Protect and encrypt discussion data at rest, including backups, and enforce authorized access under PROJECT.md and TECHNICAL.md. Account for topic titles, contributions, object references and sensitive metadata; restricted genealogical information must not become accessible through a discussion or its reference. No general chat, private messaging or unrelated social functionality is intended.
- **Owner-endorsed investigation direction (2026-12-09):** Investigate optional purpose-specific installation-wide discussion and targeted cooperation contact links, distinct from project boards and actual authorized comparison. Prefer different configurable initial profiles of the same application for private single-project and multi-project use, with safe later changes. Preserve independent project identities and permissions, no implicit membership or genealogy disclosure, and separate contact from four-eyes approval. See [TECHNICAL.md](TECHNICAL.md#cooperation-initiation-and-installation-profiles), BL-004 and D.3–D.7. Cross-installation communication remains open. No concrete board, directory, link workflow, setup defaults or general messaging feature is approved.
- **Investigation:** Clarify exact administration-board membership (including the project responsible person), topic creation and reference scope, latest-contribution editing semantics, moderation, revision history, erasure, retention, visibility of references, and the behavior after permissions change. Coordinate with object-related comments and statement revision history in GLOSSARY.md, BL-004 and Phase D authorization and encryption investigations. No forum framework, schema, permission matrix or initial implementation scope is approved.

### BL-020 – Standard genealogical import and export

- **Captured:** 2026-12-04.
- **Origin:** Owner's recollection of the original project-start discussion.
- **Status:** Recalled functional requirement; format/version and detailed scope remain open.
- **Intent:** Support import and export of genealogical information in a standard interchange format. Investigate FamilySearch GEDCOM as the primary candidate, independently of encrypted Life Tree backup/restore and authorized cross-project collaboration.
- **Documentation finding:** The [official GEDCOM specifications](https://gedcom.io/specs/) list GEDCOM 7 and earlier versions 5.5/5.5.1 still in use. The [GEDCOM 7 specification](https://gedcom.io/specifications/FamilySearchGEDCOMv7.html) defines UTF-8 and GEDZIP packaging for datasets with associated files. Documentation review on 2026-12-04; no compatibility or round-trip test performed.
- **Additional owner-endorsed investigation (2026-12-09):** Distinguish standard export for interoperability and independent long-term preservation (GEDCOM, documented JSON structure and scoped CSV candidates) from native encrypted system/project backups and a separately protected Life Tree inter-installation migration package. See [TECHNICAL.md](TECHNICAL.md#backup-restoration-erasure-and-interchange). Standard export requires authorized plaintext processing; assess separately encrypted packaging, export permission, mapping loss and temporary data protection. No specific format, lossless mapping, package protocol or delivery priority is approved.
- **Investigation:** Determine supported versions and mapping between GEDCOM structures and the Life Tree domain model, including independent statements, conflicts, provenance, sources, temporal precision and protected attachments. Identify and disclose nonrepresentable information and possible round-trip losses. Evaluate authorized export scope and consent/personal-data controls, protection of exported files and temporary processing, safe parsing and validation of untrusted imports, duplicate handling, resource limits and import review before consolidation. GEDCOM interchange must not bypass project permissions or the four-eyes principle for internal cross-project matching. No format version, automatic merge, export encryption mechanism or implementation scope is approved.

### BL-021 – Optional independent installation security verifier

- **Captured:** 2026-12-09.
- **Origin:** Owner's D.3 discussion of published version hashes and independent web-accessible security checks.
- **Status:** Owner-endorsed investigation candidate for later development; no implementation or hosting commitment.
- **Intent:** Allow a user to voluntarily obtain an independent assessment of externally observable security properties of an authorized Life Tree installation, using authenticated official release/advisory information where appropriate. Complement local configuration and integrity checks rather than require a central service or imply general runtime integrity certification.
- **Investigation:** Evaluate public HTTPS/TLS and HTTP properties, sampled browser resources, reported version/advisory checks, trustworthy result delivery, check scope/freshness, limitations for internal configuration and targeted manipulation, operator/user authorization, privacy, SSRF and network abuse prevention, retention, cost and availability. Keep private/offline installations supported without mandatory registration or per-access telemetry; do not expose genealogical information, credentials, project/user identifiers or public installation-deficiency lists. See [TECHNICAL.md](TECHNICAL.md#release-authenticity-and-independent-verification) and BL-017. No verifier architecture, service provider, external scanning, deployment or delivery priority is approved.

### BL-022 – Larger installations and optional future public service

- **Captured:** 2026-12-09.
- **Origin:** Owner's D.5 closing discussion on installation-wide scalability and possible future public operation.
- **Status:** Long-term investigation option; no hosting or initial implementation commitment.
- **Intent:** Keep the primary private self-hosting use case simple while allowing evidence-based growth to installations with many independent projects. A publicly accessible hosted service is conceivable later, as already recognized in PROJECT.md; public accessibility of the service does not imply public access to protected genealogy.
- **Architectural investigation transferred:** [TECHNICAL.md](TECHNICAL.md#installation-wide-scalability-and-deployment-growth), D.6/D.7 in TODO.md. Compare one large project with many smaller independent projects at similar aggregate scale; separate concurrent load from stored data and project count. Preserve project isolation, operator-independent confidentiality and simple private operation.
- **Remaining investigation:** For a later public service, assess deployment/operations, capacity and cost, service availability, abuse/resource protection, support and recovery, security verification, and applicable legal/organizational obligations. Establish separate readiness criteria before any external exposure or real-data pilot; coordinate BL-016/017/021. No hosting provider, public registration model, distributed architecture, service-level target, deployment date or delivery priority approved.

### BL-023 – Protection against abusive project founding

- **Captured:** 2026-12-10.
- **Origin:** Owner's D.6.1 discussion of open project founding and configurable email verification.
- **Status:** Owner-requested backlog requirement; detailed protection measures and prioritization remain open.
- **Intent:** Protect Life Tree installations against spam, automated mass project creation and associated resource exhaustion. Project founding is generally accessible, including to visitors without accounts; ordinary participant enrollment is through authorized project invitations. Preserve open founding without individual system administrator approval, independent project authority and private/offline operation.
- **Investigation:** Evaluate proportionate system-configurable protections for private/LAN versus publicly reachable deployments: optional mailbox verification, rate and concurrency limits, bounded provisional account/project allocations, founding deadlines and controlled cleanup, optional bot detection, administrative monitoring and response, and resource isolation. Address abuse before expensive schema/key provisioning, privacy of abuse-control metadata, shared-network false positives, mail amplification, deliberate lockouts and safe retries. Do not equate email verification with proof of natural-person identity or require a central external service. Coordinate with the existing founding/authentication requirements in GLOSSARY.md and TECHNICAL.md, D.6.8 resource isolation, D.7 readiness criteria and BL-017/022. Distinguish anti-abuse controls from organizational authority and invitation security. No specific CAPTCHA, external service, threshold, blocking policy or implementation approved.

### BL-024 – Optional two-page book presentation for the person register

- **Captured:** 2026-12-12.
- **Origin:** Owner's D.7.3.1 person-register presentation refinement.
- **Status:** Optional later visual enhancement; not part of the first protected application core.
- **Intent:** Investigate an optional register presentation resembling an open book with two facing pages. This is a presentation choice, not a distinct genealogical access path or data structure. Retain the compact responsive multi-column name list as the initial implementation direction (TECHNICAL.md section 6).
- **Investigation:** Preserve authorized count, permitted labels, direct person-record links, clear reading order, responsive behavior and accessible navigation. Do not require page-turn animation, a physical book model or new backend semantics. No final visual design, implementation or delivery priority approved.
