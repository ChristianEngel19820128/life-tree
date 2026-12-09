# Life Tree – Technical Specification

**Status:** Initial baseline – architecture and security investigations pending

## 1. Confirmed technology foundations

- Programming language: Python.
- Database management system: PostgreSQL.

### Version and maintenance strategy

The development target is the latest stable major or feature release of Python and PostgreSQL. The latest available release and the version validated and approved for Life Tree must be distinguished.

- New major or feature releases are to be evaluated for compatibility and migrated to following successful verification and approval.
- Security updates must be adopted promptly; maintenance and bug-fix releases must be incorporated regularly.
- Updateability is a technical requirement. Relevant libraries and dependencies, including security-relevant dependencies, must be included in the maintenance strategy.
- Versions no longer supported upstream are excluded as an operating basis.
- General backward compatibility with older major or feature releases is not required.
- The concrete approved and tested versions must be documented for reproducibility.
- Major version upgrades must account for database migrations, data integrity and verification of the security properties relevant to the change.

PostgreSQL 16 was the version reported for the original test environment, not a permanent production or compatibility baseline. This approved strategy supersedes the former fixed minimum-version and compatibility-testing rules (knowledge transfer F60–F62). Python and PostgreSQL remain confirmed technology foundations (F58–F59).

### Approved Windows development reference baseline

On 2026-12-03 the owner explicitly approved the successfully tested Windows reference environment and the following version baseline for further development:

| Component | Approved reference |
| --- | --- |
| Python | 3.15.2 |
| PostgreSQL | 19.0 |
| Flask | 3.1.3 |
| psycopg / psycopg-binary | 3.3.9 / 3.3.9 |
| Waitress | 3.0.2 |
| Database encoding | UTF8 |
| Installation approach | Manual, documented |
| Application dependencies | Reproducible versions in requirements-test.txt |

The approved baseline is a tested development starting point, not a permanent version freeze. The maintenance and security update strategy above continues to apply. Evidence and limits are recorded in section 6. The approval of experimental dependency versions does not establish a binding application framework or production architecture. Linux compatibility, production readiness, final deployment mechanisms, and detailed update procedures remain open.

## 2. Application architecture and infrastructure

Life Tree is a web-based application following the primary self-hosted operating model and intended usage defined in [PROJECT.md](PROJECT.md), sections 1–3. Python is the confirmed backend programming language and PostgreSQL is the sole database management system within the current project scope. Additional database adapters or alternative database backends are not planned. No centrally operated database service is assumed. A standards-based browser frontend using HTML, CSS and JavaScript is a candidate approach; specific frontend frameworks and rendering technologies remain open. AppGameKit is not planned as a Life Tree implementation dependency.

Installation, configuration, updates and routine maintenance must remain manageable for the intended small private installations. Windows and Linux are intended supported self-hosting platforms, with minimal platform-specific setup effort. A straightforward application startup and shutdown process is required; the concrete packaging, service management and installation mechanism remain open. Infrastructure complexity must be justified by the functional and security requirements, rather than assumed in advance.

The distribution of responsibilities between browser, application server and database, the choice of web framework, deployment topology and component architecture remain open. These decisions must be guided by the domain requirements and the security and searchability requirements in sections 4–5. No concrete client-server architecture or framework is approved.

Required data structures must be managed automatically by the application; users work with genealogical information rather than database structures. Physical tables created on demand are an investigation candidate, not an approved database schema. See the information object principles in [GLOSSARY.md](GLOSSARY.md).

A publicly operated service is not part of the current deployment commitment. Installation and configuration requirements will be documented as the technical foundations mature.

### Genealogical object and relationship representation

Owner-confirmed modeling direction (D.2.1, 2026-12-09): Prefer a uniform technical foundation for genealogical objects and introduce specialized tables only where a concrete benefit is demonstrated. Investigate project-local object identifiers, an encrypted value/payload and necessary organizational metadata (e.g. creation and modification timestamps). Consider relationships as independently identifiable information units. Evaluate the usefulness and disclosure of organizational metadata and explicitly investigate protection of the network topology without prematurely abandoning SQL-based searchability. The uniform technical foundation does not eliminate semantic distinctions, independently originated statements, provenance or revision history. The actual field layout, payload encoding (text versus binary), type representation, relationship references, cardinalities and physical table allocation remain open. See sections 4–5 for protection and search dependencies. No concrete schema or implementation is approved.

During D.2.2 the owner agreed to examine a common physical table for genealogical objects and independently identifiable relationships as a preferred candidate, without forcing uniformity where specialization has concrete benefits. Investigate encrypted structured payloads and per-object encrypted adjacency/reference lists, potentially with relationship records referenced by both endpoints. Distinguish authoritative relationship content from derived navigation data; assess bidirectional traversal, endpoint identity and roles, consistency of updates/deletions and revisions, concurrent edits, protected reference integrity and leakage. Whether relationships and statements can share a technical record, and how to identify a specific relationship occurrence and group independent statements concerning it, remain open. No common table, array layout or source of truth for navigation has been finally approved.

The owner agreed to conceptual sample-case testing using synthetic family situations (2026-12-09). Include biological/adoptive parenthood, repeated marriages including the same partners, independent agreeing/conflicting statements, corrections, identical values for distinct matters, direct recording versus derivation, disconnected networks, and missing-person reports with subsequent evidence of death. A historical missing-person report must not automatically be replaced by a confirmed death merely because time has elapsed; preserve the report, distinguish inference from recorded information, and assess the evidentiary significance and provenance of any new source. This does not revoke the existing permission to record identifiable unsourced statements. Assess whether each example preserves occurrence identity, independent statement identity, provenance, temporal context and revisions. The cases are conceptual checks, not executed tests or proof of general expressiveness, security or performance. Use only synthetic examples and later synthetic test datasets; do not copy private family records into the repository.

During D.2.3 the preferred investigation direction was reviewed with the owner: represent sources as independently identifiable objects, source associations as typed relationships with association-specific properties (e.g. precise location within the source), and source dependencies as typed relationships, including dependencies limited to particular statements. Preserve the distinctions in GLOSSARY.md among source, statement, evidence and optional protected file; do not infer independent corroboration merely from source count. Investigate independently identifiable revision records on the common object foundation, preferring complete encrypted logical revision states over delta chains initially, with stable references to unchanged values or versions where safe. Compare embedded histories and separate revision storage when justified by selective retrieval, consistency, protection, retention or performance. Preserve historical relationship and source associations without allowing later edits of referenced records to silently alter prior states. This is a preferred investigation direction, not an approved revision format, retention rule or physical schema. Distinguish revision history from statement provenance and administrative/security audit.

Extend the conceptual synthetic sample cases with one source associated with multiple statements, one statement associated with multiple sources, dependent sources, correction of source associations, restricted visibility across historical states and source/file access paths, and applicable erasure without unauthorized recovery from revisions. The last two cases require further security and legal investigation; consider shared documents affecting multiple persons, search-index cleanup and backup/restore. Apply effective permissions to historical states and all source-related access paths. No executed test results or security guarantees are established.

During D.2.4 the preferred investigation direction was reviewed: simple and structured values may share the encrypted object foundation. Distinguish recorded precision, uncertainty, temporal bounds and reduced-detail disclosure; do not invent missing date components or a fixed uncertainty interval. Preserve original source wording and historical calendar/place information when adding normalized representations or conversions. Investigate structured date values, possible versus definite interval matches and indexing of bounded/open ranges without unbounded year-token expansion (section 5). Distinguish a reported place value from an optional identified geographical place and additional coordinates or historical jurisdiction information. Compare self-contained structured place values with optional project-local geographical reference objects without deduplicating independent genealogical matters by equal content. No mandatory geographical database, date format, calendar conversion method or serialization is approved.

Investigate an application-controlled catalog of stable semantic types, allowed endpoint kinds and relationship direction/symmetry, distinct from default and customizable display labels (see Internationalization below). Prefer a single relationship occurrence with navigation in either direction when semantically appropriate, rather than duplicating inverse representations; preserve independently originated statements and repeated occurrences. Protect the association of individual project objects with semantic types and project-specific labels, regardless of whether generic type definitions are public. No concrete type catalog, type identifier format, physical storage or extension mechanism is approved.

Extend the conceptual synthetic sample cases (T19–T26): month-only date without invented day; approximate date; open temporal bound; historical place name; distinct reported place values optionally linked to the same identified place; project label change without semantic change; inverse navigation without duplicated relationship; and year-only authorized disclosure without altering a more precise underlying value or leaking its hidden precision. These are conceptual cases, not executed tests or evidence of search or security properties.

### Administrative information and scoped participation

D.2.6 investigation direction: distinguish an administrative object's origin/function from the sensitivity of its contents, authority to define or change a rule, permitted readership and scope of enforcement. Investigate system-level technical settings, project-specific operational rules (e.g. upload size and format limits), protected internal administration, and individually relevant participation information. Evaluate confidentiality and metadata leakage according to the threat model rather than assuming all administrative data must be encrypted under one exclusive administration key or that nonsensitive values need no integrity protection. Even unencrypted operational values require authorized modification and effective integrity/enforcement. Provide ordinary participants with the applicable limits and their own relevant permissions without exposing unrelated confidential administration or requiring possession of a general administration key. Whether a particular limit can be stored unencrypted, its placement and its authenticated delivery remain open.

Investigate independently scoped permissions for non-administrators, including submission of sources/files concerning their own associated person without general genealogical editing or administrative rights. Distinguish upload, acceptance/review, source and file association, statement modification and preferred-statement selection. Account for other affected persons, applicable visibility rules, identity association, format/size/storage limits and effective revocation. Enforce system limits and subordinate project limits in authorized processing, including in-progress uploads, not only in the interface. An optional individual quota/size limit is a candidate, not an approved requirement. Compare common protected administrative objects with specialized rule/authorization structures where integrity, bootstrapping, access or efficiency justifies them. No default observer upload permission, role matrix, workflow, unencrypted field classification or key layout is approved.

Conceptual sample cases T35–T40: observer obtains own effective upload limit without confidential administrative data; individually authorized own-source submission without general administration; source involving other persons; project limit cannot override system maximum; attempted unauthorized rule modification; withdrawal of upload permission and treatment of in-flight operations. These are investigation cases, not executed tests.

### Database organization and project schemas

Owner-reviewed D.2.7 investigation direction (2026-12-09): prefer one Life Tree database with an installation-level system schema and an independently provisioned schema per project. Compare shared tables (a single shared binary table conflicts with the confirmed project-local storage requirement), project-specific tables/schemas and separate databases per project. The preference is based on conceptual manageability, project-local maintenance, backup/restore and authorized cross-project cooperation, not measured performance or security. A separate database per project remains a comparison candidate; no final allocation is approved.

Investigate installation-level account/authentication records, operational configuration, technical project directory/state and structure versions, and project-local genealogical objects, binary contents, search structures, administration, permissions and audit. These are logical areas rather than a prescribed number of tables. One installation account can participate in separate project contexts, with project-local person associations and permissions. Protect membership, project-directory mappings and sensitive metadata; avoid a global genealogy index or implicit cross-project knowledge. Investigate opaque generated schema identifiers without personal/family names and a common versioned table template. Opaque identifiers do not conceal structure, counts or access patterns reliably.

Prefer explicitly schema-qualified access using a validated server-side mapping from an authorized project context, safely composed SQL identifiers and bound data parameters. Do not accept arbitrary client-supplied physical names. Investigate restricted search_path (including function/operator resolution), ownership/default grants, least-privilege runtime, separately scoped provisioning/maintenance roles and reset of project context, roles and session state on pooled connections. PostgreSQL 19 [Schemas](https://www.postgresql.org/docs/19/ddl-schemas.html), [Privileges](https://www.postgresql.org/docs/19/ddl-priv.html) and [CREATE SCHEMA](https://www.postgresql.org/docs/19/sql-createschema.html) confirm namespace separation, distinct schema/object privileges, catalog visibility and risks from writable schemas in the search path. Neither schema isolation nor database roles are substitutes for cryptographic confidentiality; consider row-level policies only as additional controls subject to privileged bypass. No privilege layout or direct participant database access is approved.

Investigate automatic provisioning, consistent failed-operation cleanup and activation prerequisites; track installation/project schema versions separately from protected payload-format versions. Separate technical schema upgrades without content decryption where feasible from authorized protected-content migrations; preserve shadow-mode protection and readability across upgrades. Compare safe transaction/rollback or resumable operations, concurrent access, privilege boundaries and recovery. Avoid unnecessary permanent cross-schema foreign-key dependencies on a source project; preserve lawful origin information and migration mappings independently of a live shadow source. See section 4 for cooperation procedures and cryptographic transformation.

A project-selective logical database export is not by itself a complete project recovery specification: assess external dependencies, installation-directory/account mappings, structure/payload versions, protected key material and current restrictions, revocation/deletion records and consistency of files/indexes. Verify schema-scoped dump/restore coverage, especially any database-wide Large Objects, and avoid reintroducing withdrawn access or deleted shadow projects. Preserve operator-independent confidentiality and the distinction between organizational restoration approval and technical execution. No backup format, upgrade protocol or physical schema is approved.

Conceptual sample cases T55–T62: consistent project provisioning; failed provisioning without uncontrolled leftovers; context switch without cross-project access; unauthorized cross-schema access; technical upgrade without unnecessary plaintext/key access; protected shadow readability during upgrade; complete project-specific recovery coverage; and controlled project deletion without unintended impact on independent projects. No executed database, migration, recovery or security tests are established.

### Guided provisioning and system administration

The confirmed initial setup workflow is to install PostgreSQL and Life Tree, initialize using a sufficiently privileged PostgreSQL administrative account, automatically provision necessary database structures and technical roles, establish the Life Tree system administrator and mandatory fallback account, then complete initialization and transition to routine administration through the Life Tree frontend. Use elevated PostgreSQL setup credentials only for necessary privileged steps, without permanent retention in Life Tree. Protect existing PostgreSQL installations and data, use least privilege in routine operation, and give the operator concise, understandable security guidance.

Provide a dedicated frontend system-administration context separate from genealogical project views, as comprehensively as feasible for routine administration. Investigate suitable administrative operations, access restrictions, required privileges, upgrades, safe management of elevated credentials and independent maintenance access when the application or database is unavailable. Separate PostgreSQL roles, application system accounts and project roles. No database/schema/table allocation, installer, privileged runtime account, separate service architecture or execution mechanism is approved.

### Internationalization

Implement end-to-end Unicode/UTF-8 support from the beginning and prepare translation-ready resources for the German/English interface and system messages. Preserve original genealogical content without automatically translating or rewriting it. Display dates and numbers in accordance with the selected interface locale without changing stored values or their precision. Use stable language-independent semantic identifiers for information and relationship types, distinct from project-specific display labels as defined in GLOSSARY.md. Investigate a separate administration table for label definitions, Unicode fonts and bidirectional rendering (including Persian and Korean labels), safe fallback to recommended labels, visibility, configuration history and protection of semantic metadata. Exact locale handling, preferences, normalization (section 5), further interface languages and libraries remain open. No particular label-table schema is approved.

### Protected file storage

Implement the domain requirements for [protected files](GLOSSARY.md#protected-file) and the resource decision boundaries in PROJECT.md sections 1 and 5. Protect files, sensitive filenames and metadata, previews and their associations under section 4, including during upload, retrieval and backup/restore. Investigate encrypted binary storage (BLOBs) in PostgreSQL and an appropriate table/storage model separating binary content, associations and metadata. No specific storage representation is approved.

Evaluate supported formats, particularly large files and video, file size and total storage limits, system/project limit enforcement, on-demand retrieval, previews, upload and retrieval resource consumption, database performance and backup/restore impact. Provide practical recommendations and investigate safe defaults. Specific supported formats, video capability, numeric limits, access enforcement, lifecycle and storage design remain open. Protected files must not create an alternate path to restricted project content.

Owner-confirmed D.2.5 investigation direction (2026-12-09): keep binary file storage project-specific; do not share stored binary contents across projects. Prefer a specialized project-local binary table (within the project's schema if that allocation is adopted), with logical file objects, protected metadata and independent associations on the common genealogical object foundation. Compare a separate bytea table as a simple baseline with PostgreSQL Large Objects and segmented encrypted binary storage. A Large Object alternative must demonstrate equivalent project isolation, lifecycle and project-specific backup/restore coverage; native database-wide Large Object storage does not itself meet the preferred project-local table layout. Investigate selective/streaming retrieval, authenticated block order and completeness, interruption handling, resource limits and protected temporary processing. No physical format, chunk size, numeric limit or final storage mechanism is approved.

Distinguish intentional project-local reuse, automatic detection of duplicate candidates and deliberate authorized consolidation. Automatic consolidation is not approved; implement the duplicate handling requirements in GLOSSARY.md under Protected file. Preserve independent file associations and provenance; do not delete stored content solely because one association is removed. Before deleting unreferenced content, assess legitimate historical references, retention, erasure requirements and concurrent operations. A retained reference must not automatically override an applicable erasure requirement. Enforce file-content access independently of association access, including information affecting multiple persons, embedded metadata, protected previews and optionally separately authorized redacted derivatives. A permitted association must not disclose a restricted original.

Conceptual sample cases T27–T34: shared file with independent associations; removal of one association; removal of last current association with deletion eligibility assessment; conflicting visibility interests in a shared file; interrupted upload without a usable incomplete object; large file retrieval with controlled resources; consistent project restoration; identical file contents in independent projects without shared storage or automatic consolidation. These are conceptual cases, not executed tests.

### Project-local duplicate detection and administrative review

Owner-confirmed requirement during D.2.6 (2026-12-09): detect byte-identical binary contents during upload within the same project and provide for deliberate review and consolidation by appropriately authorized project administrators. See GLOSSARY.md under Protected file. Investigate a protected comparison token computed over the original file bytes before randomized encryption, preferably a project-specific, purpose-separated HMAC-SHA-256 candidate, with an ordinary non-unique SQL index on a token column or an equivalent protected index structure. Compare with alternatives, including the exposure of ordinary unkeyed hashes. No hash algorithm, key hierarchy, column or index layout is approved. A matching token identifies a candidate, not conclusive proof of identical content or authorization to consolidate. Do not automatically reject or merge an upload solely on token equality.

Investigate streaming token calculation without persistent plaintext, collision/byte-equality verification within authorized processing, consistency with upload completion, concurrent uploads and administrative review, key rotation/reindexing and backup/restore. Assess within-project equality/frequency leakage, known-file confirmation, and chosen-upload existence oracles via responses, timings, quota effects or other observable behavior. Keep tokens and detection project-local; do not reveal restricted file existence to the uploader or grant reviewers additional implicit content access. Consider protected candidate notifications and an administrative review view without approving a particular UI.

Before consolidation, verify actual content equality, applicable authority, logical file identities, independent provenance, current and historical references, effective visibility and key/erasure requirements. Investigate atomic reassignment to a retained project-local binary content record, preservation of independent file objects and associations, and safe retirement of redundant contents only when eligible. Shared bytes must not weaken independent access restrictions or make required erasure infeasible; retain separate binary copies where sharing cannot satisfy those constraints. Consider revisions, previews, concurrent operations, audit, retention, recovery and key destruction. No automatic consolidation, cross-project detection, similarity matching or concrete consolidation implementation is approved.

Extend the conceptual synthetic sample cases (T41–T46): identical bytes with different filenames; recompressed photo without forced consolidation; identical bytes in distinct projects without cross-project detection; authorized consolidation preserving independent provenance and associations; upload of a restricted existing file without unauthorized existence disclosure; and duplicate contents with differing visibility/erasure requirements without weakening either. Cases remain conceptual; no executed tests or verified confidentiality properties.

### Storage maintenance and data destruction

Investigate automatic and authorized manually initiated table maintenance, including project-specific binary tables, ordinary autovacuum/VACUUM, maintenance statistics and occasional table compaction when justified. Distinguish logical deletion, space reusable by the database, disk space returned to the operating system and secure destruction. Technical maintenance must not require access to genealogical plaintext or usable project keys. Evaluate least-privilege maintenance permissions, safe operational boundaries, availability, additional disk usage, locking, resource impact and protection of maintenance metadata. Consider monitoring and initiation through system administration; no maintenance UI, schedule or automatic compaction policy is approved.

Documentation review (2026-12-09): PostgreSQL 19 [routine vacuuming](https://www.postgresql.org/docs/19/routine-vacuuming.html) and [VACUUM](https://www.postgresql.org/docs/19/sql-vacuum.html) distinguish dead-row space reuse from table-file compaction. Ordinary VACUUM can reclaim space within partially occupied pages once old row versions are no longer needed; returning space to the OS is usually limited to free trailing pages. VACUUM FULL rewrites the table, requires additional disk space and exclusive locking; the PostgreSQL 19 command reference marks FULL deprecated in favor of REPACK. Recheck supported maintenance commands against the actual target version. Under MVCC, an UPDATE can leave an earlier row version; replacing content with a dummy deletion object or zeros is not a reliable physical overwrite. Neither routine vacuuming nor rewriting a table guarantees secure destruction. Account for TOAST, indexes, WAL, snapshots, backups, replicas where applicable and storage-device behavior. No overwrite-based deletion technique is approved or validated.

Investigate selective cryptographic erasure using independently generated file keys protected by an appropriate project key hierarchy, with reference to [NIST SP 800-88 Rev. 2](https://csrc.nist.gov/pubs/sp/800/88/r2/final) as background, not a compliance claim. Effective erasure depends on eliminating all recoverable key material and addressing any prior plaintext copies; deleting a current wrapped-key record is insufficient if older recoverable copies remain under a retained wrapping key. Evaluate key lifecycle, revocation, historical row versions, revisions, WAL, recovery paths, backups/snapshots and restoration that could reintroduce deleted data or usable keys. Balance recovery requirements and applicable erasure obligations without equating routine maintenance with sanitization. No per-file key design, secure-deletion guarantee, retention policy or practical test result is approved.

### Integrated domain-model review (D.2)

The owner accepted completion of D.2 on 2026-12-09 after review of D.2.1–D.2.8, the current domain and technical requirements and all eleven active backlog entries. The preferred conceptual model combines project-local independently identifiable genealogical objects and relationships, sources and revisions, structured encrypted values, specialized project-local binary storage and candidate search structures, separately scoped administrative information and permissions, installation-level accounts and technical project directory, and separate project schemas within one Life Tree database. The review identified no fundamental domain-level contradiction requiring rejection of this candidate. This is a conceptual finding, not proof of completeness, feasibility, performance or security, nor approval of a physical schema, processing location or cryptographic architecture.

Carry the following interdependent issues into D.3–D.6: protected graph topology versus SQL-based navigation and search; shared project keys versus individual visibility restrictions; historical provenance/revisions, backups and shadow retention versus applicable erasure and revocation; authorization bootstrapping without circular key dependencies (including minimal trusted rule/identity information); and technical administration without regular access to protected content, including deliberate privileged interference with runtime processing. Review the model again when those findings require changes; no residual-risk acceptance follows from D.2. Detailed discussion-board and GEDCOM interchange modeling remains later investigation (BL-019/020), including their protection and mapping dependencies; the other backlog entries do not establish implementation scope.

Extend the conceptual sample cases with T63–T70: protected invitation bound to an existing person; invitation of an unrecorded person without premature person creation; one account participating in distinct project contexts; no activation before initial responsible person and distinct successor consent and other prerequisites; missing succession coverage with persistent warning and only permissible preconfigured emergency procedures, no automatic transfer or return to standby; transfer of organizational responsibility distinct from cryptographic access; competing claims to visibility stewardship without uncontrolled authority transfer; and system administrator access recovery through fallback without genealogical access. Together with T01–T62 these are 70 conceptual case descriptions, not an executable test suite or evidence of passed tests. Later derive proportionate acceptance, security and integration tests and record actual evidence separately.

## 3. Existing prototype

The existing file source/lifetree/app.py serves as a technical connectivity experiment between Python and PostgreSQL.

It does not establish a binding application architecture.

The technologies and implementation patterns used by this experiment must not automatically be treated as approved architectural decisions.

## 4. Security requirements

The technical security concept must implement the privacy and trust requirements defined in [PROJECT.md](PROJECT.md), section 6, including data protection by design and by default and technical support for the applicable data subject rights. Detailed mechanisms for controlling visibility, sharing, access, correction, erasure and restriction remain to be established.

### Confirmed protection requirements

- Access restrictions must be enforced technically.
- Data in transit must be protected using TLS on relevant communication paths.
- Protected private genealogical content at rest, including backups, must be encrypted.
- During authorized processing, only the data necessary for the operation may be decrypted. The duration of plaintext and usable key exposure must be minimized. Plaintext must not be persistently stored in logs, temporary files or caches.
- The installation operator must not obtain regular access to protected plaintext or usable decryption keys solely through administrative privileges. A general operator-controlled master decryption key is excluded.
- Risks arising from deliberate privileged interference with running systems and data processing must be investigated, mitigated where feasible and documented. Absolute protection against a privileged active operator is not claimed.
- The protection scope must account for personal information inferable from relationships, relationship types, metadata and data structures, not only individual data values. Even identifiers and structural links may reveal information; permissible leakage remains to be assessed.
- Prevention of access loss and recovery must be supported without bypassing the security concept. If all permissible access and recovery mechanisms are lost, irreversible data loss may be unavoidable.
- Security requirements must not be weakened without explicit approval.

References: knowledge transfer F49–F57, and confirmed B.5.3 refinements. The operator-access requirement clarifies F52 in accordance with PROJECT.md section 6.

### Threat-model foundations

D.3.1 investigation structure reviewed with the owner (2026-12-09): distinguish protected content, relationship topology, sources/files, administrative and account/participation data, credentials and keys, derived search/reference information, histories/audit/backups, and transient plaintext or usable keys. Evaluate confidentiality, integrity, availability, authenticity/attribution, traceability and effective personal-data control; attribution of a statement does not establish historical truth. Model external and invited persons, ordinary participants, administrators, responsible persons and successors, other projects, application/system and PostgreSQL administrators, installation operators, compromised endpoints, software and dependencies. A natural person may hold multiple roles; technical capabilities and organizational authority remain distinct.

Compare access through application interfaces, stored data/backups, privileged database operations, host/process access and control of executed or delivered software. Identify trust boundaries between user device, network, application, database, projects and internal protection domains, backup/recovery and software delivery. The actual location of authorized plaintext processing is unresolved. Consider malicious requests, credential loss/theft, unintended configuration changes, deliberate privileged interference and redisclosure of legitimately read data. Do not equate protection against stolen storage with protection against a compromised runtime or user endpoint. No threat exclusion, residual-risk acceptance or architecture selection follows from this initial classification.

### Security configuration verification and user information

Owner-confirmed refinement during D.3.2 (2026-12-09): implement the detection and affected-user information requirement in PROJECT.md section 6. Investigate secure defaults, effective configuration verification with least necessary privileges, technical remediation guidance for system administrators and understandable consequences for affected participants. Distinguish satisfied, degraded, violated and unverified prerequisites; a warning acknowledgement must not mark an unresolved deficiency as resolved. Investigate blocking affected protected processing on violation of mandatory requirements, rather than allowing a user to waive them. Exact rule classifications, severity, check timing, scope and blocking conditions remain open.

PostgreSQL documentation review (2026-12-09): [Schemas](https://www.postgresql.org/docs/19/ddl-schemas.html) distinguishes the public schema from the PUBLIC role grouping. PostgreSQL 15 and later provide more restrictive default public-schema creation privileges for new databases; older/upgraded or modified databases may retain unsafe grants. Schema USAGE does not confer arbitrary table access. Writable schemas in an effective search path can influence object resolution, including functions/operators; database ownership and relevant role delegation can undermine namespace protections. Investigate keeping protected Life Tree data outside public, excluding untrusted CREATE privileges and writable schemas from application search paths, trusted extension placement, explicit qualified references, effective inherited/delegated grants, pre-existing objects, function execution and session/connection reset. Prefer checks scoped to the Life Tree database, without unauthorized changes to unrelated databases or installations. No DROP SCHEMA, grant policy or physical configuration is approved.

Investigate use of [session and privilege inquiry functions](https://www.postgresql.org/docs/19/functions-info.html) (including current_schemas, has_schema_privilege, has_table_privilege and pg_has_role), [pg_settings](https://www.postgresql.org/docs/19/view-pg-settings.html) and [activity/TLS statistics](https://www.postgresql.org/docs/19/monitoring-stats.html), including actual runtime role/session, restricted visibility and settings changed after a check. Assess search path, privileges, ownership, extensions, connection authentication and transport, logging/activity/diagnostics and effective configuration on all relevant paths. See Audit and diagnostic records for logging and database-side cryptography risks. In particular evaluate normal and error parameter logging (log_parameter_max_length and log_parameter_max_length_on_error), statement/duration/error logging and external collectors; no single setting determines overall safety. Do not send secrets to test whether they are logged.

Investigate checks at provisioning, startup, session/connection establishment, periodic operation and before sensitive operations where appropriate; expose check scope, time, unavailable checks and meaningful status changes without leaking secrets or unrelated project information. Consider consistency, stale results and time-of-check/time-of-use changes. In-process self-checks can help detect accidental or observable insecure configuration, but a privileged adversary controlling the checker, server or delivered client can falsify results or suppress warnings. Investigate independently obtained verification tools, authenticated software releases and independently trusted client components; signatures alone do not prove runtime integrity. No independent attestation guarantee, fixed interval, UI, notification mechanism or concrete check implementation is approved. No practical security/configuration tests were performed; revalidate against the actual target installation.

### Privileged access and processing-location trade-offs

D.3.2 investigation reviewed with the owner (2026-12-09): distinguish application system administration, PostgreSQL administration, host/process control, installation/software delivery and upstream release/dependency control, even where one person holds several capabilities. Distinguish passive access to stored ciphertext, accidental/observable insecure configuration and active privileged interference. Apply the existing operator-independent confidentiality requirement without assuming protection against every active compromise.

Compare three processing locations in D.4, without giving database-side decryption architectural precedence: PostgreSQL-side processing (plaintext and usable keys may be exposed within the database and application); Python/application-side processing (a properly designed boundary can keep genealogical plaintext and usable data keys outside ordinary database processing, but the application runtime remains exposed to privileged host/software control); and user-device-side processing (potentially keeps protected plaintext and usable keys outside server processing, subject to client trust, key handling, authorization and disclosed metadata). Moving decryption alone does not establish these properties. In particular, browser code delivered by an operator-controlled server may be modified; a compromised endpoint or delivered client can expose information during legitimate use. Evaluate independently trusted client/tooling, authenticated releases and possible isolated execution as candidates, including their trust assumptions, usability and operational costs. Release signatures and in-process checks do not prove deployed runtime integrity. See the pgcrypto documentation and audit/diagnostic findings below.

Preserve SQL-based candidate selection as an investigation requirement even when cryptography runs outside PostgreSQL: compute protected search tokens in the authorized processing context, select encrypted candidates using SQL, and verify exact semantics and permissions in authorized processing. Evaluate key distribution, graph traversal, visibility enforcement, leakage and performance in D.4–D.6. Reduce unnecessary exposure and scope of usable keys, including separate project and purpose domains; short exposure duration is not reliable protection against an adversary already controlling processing. No processing location, client technology, residual-risk acceptance or measured security property is approved.

### Candidate approaches for investigation

The following approaches arose from the project owner's prior working knowledge and the subsequent discussion. They are hypotheses, not approved design decisions or verified security properties:

- Project-specific master keys, with individually encrypted key copies for authorized users; password-based unlocking, suitable key derivation, revocation, rotation and recovery mechanisms remain to be investigated.
- Separate project-specific cryptographic protection domains for administrative operations and genealogical data processing, initially investigating an administrative key and a genealogical data key. The intent is to exclude participants without administrative authorization, including observers, from protected administrative information while allowing their authorized genealogical activities. Evaluate data classification (including administration-board contents and protected audit records), access to one's own participation information and effective operational rules (section 2, Administrative information and scoped participation), role changes, key distribution, rotation and recovery, separate search keys and possible finer-grained key hierarchies. Administrative origin alone does not determine confidentiality or readership; evaluate integrity protection independently. Possession of a domain key must not automatically authorize access to every item in that domain or every operation. Neither exactly two keys nor a role-to-key mapping is approved.
- Field-level encryption of protected values; selective server-side or PostgreSQL-side encryption and decryption (e.g. pgcrypto), with TLS-protected communication. In the proposed database-side approach, the user's password would be supplied to database processing to unlock the user's encrypted project-key copy. The risks of password, key and plaintext exposure, including privileged runtime observation and query logging, require specific investigation.
- Retaining technical identifiers and structural links in readable form where justified by the threat model; protecting the semantic meaning of relationship types and other personally identifying metadata. Compare visible references, deterministic keyed reference tokens (which can still expose topology through equality), encrypted adjacency lists and encrypted relationship endpoints. Assess disclosure of network structure, node degree, ciphertext/list length, creation/modification timestamps, correlated changes and observed access patterns, including correlation with external knowledge. Evaluate the trade-offs with referential integrity, authorized traversal, SQL-based candidate selection, selective decryption and update consistency. No exposure of topology or particular network-protection mechanism is approved.
- Automatically created project-specific schemas or tables on demand, potentially using opaque physical identifiers and an encrypted project index mapping physical structures to domain meanings. Explicitly investigate one PostgreSQL schema per genealogical project as a candidate for logical separation, compared with shared or uniform schema approaches. Evaluate automatic provisioning, schema/object privileges, safe name resolution (`search_path`), cross-schema access, catalog and structural metadata leakage, and project-specific backup/restore. Schema separation does not replace cryptographic protection or authorization; opaque identifiers alone are not cryptographic protection, and catalog structures, access patterns and relationship topology can still reveal information.
- Keyed search indexes (e.g. blind indexes based on HMAC with a separate search key) as a candidate for SQL-based search; see section 5.

The threat model, protected data scope, key management, authorization model, processing location and recovery procedures remain subject to investigation. No particular encryption, key-management or database architecture has been approved. No security architecture has been implemented or verified against these requirements.

### Visibility and stewardship enforcement

Implement the personal visibility and continued protection requirements in PROJECT.md section 6 and the domain distinctions in GLOSSARY.md under visibility rule and visibility stewardship. Investigate object- and relationship-level authorization, reduced-detail presentation without alteration of original values, rule ownership and protected references, overlapping rights of affected persons, and whether a specialized authorization structure provides concrete benefit over the common object representation. Separate authorization to manage a rule from permission to read the underlying value and possession of usable cryptographic keys. A shared genealogical protection-domain key must not be assumed sufficient to enforce individual restrictions; evaluate cryptographic and other technical enforcement against the threat model, including direct access, revocation and prior disclosure limitations.

Enforce applicable visibility restrictions across authorized data access, searches and candidate selection, relationship traversal, derived views, conflict/absence indicators, sources, files and previews, exports, APIs and cross-project operations. Evaluate inference via hidden object existence, graph structure, search tokens, counts, reduced-detail values, policy and stewardship metadata, timing, revisions and audit records. Investigate safe defaults, authenticated stewardship transitions, eligibility and life-status verification, consent and conflict handling, retention of existing preferences, correction/revocation, and traceability. No particular rule representation, per-object key mechanism, inheritance policy or legal conclusion is approved. Practical enforcement and leakage tests remain open.

### System access and recovery

The confirmed application-level system role model distinguishes system administrator and mandatory fallback administrator, established at initial provisioning. The fallback administrator is a technical emergency account exclusively for recovery of access to the Life Tree system administrator account (e.g. forgotten password), not ordinary participant account recovery, project keys, protected content or project responsibility. It need not be assigned to a distinct natural person and may be used by authorized administrators. This does not authorize shared ordinary administrator credentials or additional fallback privileges. The number of PostgreSQL roles/accounts is not prescribed by this model.

System administrators may create and technically restore backups while protected contents remain encrypted, without obtaining plaintext or usable project keys merely through system privileges. Organizational decisions on project-specific restoration remain with the project responsible person (GLOSSARY.md); distinguish full-installation recovery from project-specific restoration. Neither system role may gain project authority or a general decryption key solely through technical privileges.

Investigate independent credential availability and secure custody, provisioning, permitted use, activation, recovery verification, individual attribution and audit, least privilege, loss of emergency access, backup consistency and restoration scope, key availability and independent maintenance access. Distinguish password reset from cryptographic recovery and organizational succession. No recovery protocol or backup format is approved.

### Invitation security

Implement the [invitation](GLOSSARY.md#invitation) and role consent requirements, with protection of administrative invitation data and credentials. Investigate secure binding of the project-specific person ID, unpredictable invitation tokens, expiring six-digit PIN handling, independent delivery, attempt limits, replay prevention, authenticated account reuse, discrepancy handling, consent recording, lifecycle/retention and safe creation/association. Recipient-attribute checks do not replace authentication or access authorization. Protect project context and cross-project association metadata; no invitation or account authentication protocol is approved.

### Cross-project access and delegation

For intentional cross-project matching, the owner specified the prerequisite that both distinct project-specific keys be made available to the technical system for comparison. Enforce the separate two-person approval requirement in [GLOSSARY.md](GLOSSARY.md#person-identity) before matching or merging; possession of both keys alone does not demonstrate independent human approval. Investigate operation-scoped access to cryptographic capabilities, processing location, approval lifecycle, scope, lifetime, leakage and privileged interference. No cross-project key-sharing protocol is approved.

Investigate the three owner-confirmed cooperation procedures and shadow-mode lifecycle defined in PROJECT.md section 3 and GLOSSARY.md (Cross-project cooperation and Shadow mode), including schema-to-schema operations if project-specific PostgreSQL schemas are adopted. Distinguish comparison without genealogical updates, approved updates while both projects remain independent, full consolidation with a protected source reference state, and possible later synchronization (not approved). Distinguish these from ordinary schema upgrades, GEDCOM interchange and backup/restore. Preserve independent statement provenance and revisions, source/file associations, referential integrity and applicable personal-data controls. Preserve project-local person identities during comparison and continuing collaboration; for full consolidation use explicit source-to-destination identity/reference mapping rather than merging identifiers globally. Evaluate protected migration mappings, approved scope including omitted items, conflict handling, version/concurrency controls, transactional consistency, interruption recovery, validation and cutover before entering shadow mode. Preserve the two-distinct-person approval and project-specific cryptographic prerequisites before intentional matching/merging; no transfer may bypass applicable permissions.

Evaluate authorized transformation into destination-specific encryption, visibility and search-index contexts, including recomputation of protected file comparison tokens only within the authorized destination context after transfer (not a general cross-project duplicate search). Retain destination-local binary storage; no cross-project shared files or automatic duplicate consolidation. Investigate organizational transition separately from genealogical transfer: participation/role consent, responsibility and succession, keys, administrative boards, audit and personal restrictions. Do not automatically grant destination membership or source access, transfer roles or relax protection. Additional approval of both project responsible persons for full consolidation remains a candidate.

For shadow mode, investigate preserving a consistent protected reference collection, preventing routine edits, restricted operation-scoped administrative access, source key custody/availability, continued responsibility, rights requests, review and retention, exceptional changes or reactivation, and controlled final deletion. A schema-level implementation is a candidate only. Ensure necessary lawfully retained origin information in the destination survives final deletion without live source dependencies. Before final deletion assess migration completeness, unresolved conflicts, references, retention/erasure obligations and authorized approval; evaluate key destruction, backups/WAL, restoration preventing unintended reactivation or disclosure, and project-specific storage reclamation. No automatic source deletion, retention duration, reactivation rule, lasting synchronization or migration mechanism is approved.

Conceptual sample cases T47–T54: comparison leaves both genealogical collections unchanged; approved updates preserve independent projects; successful full consolidation leaves active destination and protected shadow source; competing claims retained; no implicit role transfer; interruption with consistent recoverable state; final source deletion preserves necessary permitted destination provenance; authorized transferred identical files are checked only in the destination context. No migration, deletion or security test has been executed.

Technical PostgreSQL role delegation, not user-defined application groups, is the subject of the earlier role-group proposal (BL-014). Distinguish invitation, explicit role acceptance, role membership, effective authorization, organizational responsibility, succession preparation and cryptographic capabilities. Effective restrictions must cover all authorized access paths, including alternate APIs and direct database access where applicable; technical role equivalence does not imply currently effective privileges. Evaluate narrowly scoped application-controlled delegation versus direct database-role delegation and least-privilege role mapping. It remains open whether participants or projects map to individual PostgreSQL roles.

Documentation review (2026-12-04): PostgreSQL 16 introduced membership-specific INHERIT and SET options alongside ADMIN, and tightened CREATEROLE administration of existing roles to require appropriate ADMIN OPTION. A CREATEROLE holder with ADMIN OPTION can grant itself membership with expanded options; disabling INHERIT and SET is protection against accidental privilege use, not a robust boundary against deliberate escalation by that holder. See [PostgreSQL 16 release notes](https://www.postgresql.org/docs/16/release-16.html), [GRANT](https://www.postgresql.org/docs/16/sql-grant.html) and [role attributes](https://www.postgresql.org/docs/16/role-attributes.html). Recheck the approved target version during design. No SQL test, group hierarchy, permission matrix or role mapping is approved.

### Audit and diagnostic records

Provide traceability of relevant organizational and security-related actions, separately from independent statement provenance and [statement revision history](GLOSSARY.md#statement-revision-history). Investigate event coverage, actor/time attribution, previous/new values or references, correction reasons, authorized access, tamper resistance, confidentiality of audit data and metadata, retention, erasure and restoration consistency. Examples include role assignments/withdrawal, succession and emergency configuration, key changes, restoration, match/merge approvals, fallback-account use, file associations and label configuration. No audit schema, mandatory reason field, retention period or implementation is approved. Audit must not create alternate operator access to protected content or usable keys.

The owner identified SQL logging as a risk even when stored data and backups are encrypted. Provide clear operator guidance and investigate safe defaults, effective configuration checks and warnings, parameterized SQL, error/diagnostic logging, activity monitoring and privileged runtime observation. Private self-hosting may reduce the trust conflict but does not eliminate the technical risk. Technical diagnostic logs are distinct from protected project audit records; persistent plaintext logging is prohibited under the confirmed protection requirements.

Documentation review (2026-12-04): PostgreSQL [error reporting and logging](https://www.postgresql.org/docs/current/runtime-config-logging.html) describes sensitive data and password exposure through logged statements, including bound parameter values; statement-duration and error logging have separate settings. [Activity statistics](https://www.postgresql.org/docs/current/monitoring-stats.html) expose query activity to privileged roles. The [pgcrypto security limitations](https://www.postgresql.org/docs/current/pgcrypto.html) require trust in system and database administrators because cryptographic operations execute within the database; local/TLS connections alone do not address privileged observation. Disabling parameter logging alone cannot guarantee confidentiality against a privileged operator. Assess these findings against the actual target version, threat model and processing architecture. No practical logging, role-delegation or cryptographic security test has been performed here; no configuration change or database-side encryption design is approved.

## 5. Searchability of encrypted information

Encrypted genealogical information must remain meaningfully searchable using SQL-based queries in PostgreSQL.

### Confirmed text search scope

- Support exact matching and left-aligned prefix matching of textual information. Full infix or arbitrary substring search and fuzzy or phonetic matching are not required for the planned text-search scope.
- Distinct recorded spellings remain distinct information values. The application is not required to correct spelling automatically.
- Search results must respect applicable permissions, including restrictions on competing statements and personal information. Candidate filtering and final matching must be consistent with section 4.

### Candidate prefix index

The owner reported a previously used dictionary-index approach based on SHA-256 digests of the first one, two and three characters of a word. For example, the name Müller produces the prefixes M, Mü and Mül. These deterministic tokens can be searched and indexed in PostgreSQL.

Investigate the same bounded-prefix principle using HMAC-SHA-256 as the preferred cryptographic candidate, with a separate project-specific search key and appropriate index context separation. A known salt alone does not prevent enumeration of short prefixes; unique per-record salts impede shared equality lookup. The key must be protected in accordance with section 4. Search tokens must not be treated as encrypted values or as proof of equality of full plaintexts.

Use the index to select candidates and verify the requested matching semantics within authorized processing. Exact matching requires verification of the full value regardless of query length; a short prefix token alone does not establish exact equality. For prefix queries longer than the indexed prefix, verify the full requested prefix. Evaluate candidate counts, performance, index maintenance, normalization (including case, Unicode and multi-word values), key rotation, authorization enforcement and leakage from token equality, frequency and access patterns. Indexing the final character as an additional filter is an optional investigation, not a requirement; assess its incremental utility and privacy cost.

### Physical representation of search indexes

Investigate separate application-maintained search-index tables mapping project/context-scoped keyed search tokens to candidate object references where native indexing of the object representation alone is insufficient or less suitable. Compare token columns or arrays in the object representation with separate token/reference rows, using native PostgreSQL indexes where appropriate. PostgreSQL B-tree indexes support equality lookups and GIN indexes support component membership queries for supported array operators; see [PostgreSQL 19 index types](https://www.postgresql.org/docs/19/indexes-types.html) (documentation checked 2026-12-09). Indexing randomized ciphertext alone does not provide the required plaintext search semantics. A separate table and a native index on that table are complementary, not mutually exclusive. Evaluate query plans, selectivity, candidate/decryption counts, storage and write overhead, transactional consistency on creation/correction/deletion, key rotation, rebuilding and backup/restore. Treat derived tokens, references, multiplicities and their association with objects, types, projects and protection domains as potentially sensitive metadata, including equality/frequency, correlation and access-pattern leakage. Enforce project and permission boundaries during candidate selection and verification. No physical index layout, specific index type, custom access method or performance improvement is approved or verified.

### Date and range search

Year-based candidate selection is sufficient for date and date-range searches. Exact dates and more precise range boundaries may be checked after selective decryption within authorized processing. This does not require storing or exposing calendar years in plaintext.

Investigate keyed year tokens as a candidate mechanism for SQL-based selection, including the cost of long ranges, handling of incomplete or uncertain dates and date intervals, and the risk of leaking temporal patterns. Candidate selection must not silently exclude relevant records merely because their dates are incomplete or uncertain; the intended matching semantics remain to be clarified. No specific temporal index is approved.

### Combined search

Investigate combined search criteria through a single search field accepting multiple space-separated terms. The owner reports successful prior practical experience with complex searches over encrypted datasets using the bounded-prefix hash-index approach. This experience motivates investigation but does not establish Life Tree performance or security properties.

The search interface should remain simple while the underlying query logic can combine several authorized information values and types associated with a person. Determine the achievable scope experimentally rather than restricting it in advance to simple conjunctions. Advanced search must also support the selection of family tree views. Investigate explicit search operators `&`, `|` and `*`, with conjunction, disjunction and wildcard matching respectively as candidate interpretations, not a confirmed grammar. Term interpretation, field assignment, implicit operators, precedence, grouping, escaping, phrase handling, wildcard placement and any advanced filter interface remain open. Arbitrary infix matching is not a requirement; assess whether wildcard support can remain within the confirmed prefix-search scope. Search input must be interpreted as application-level expressions rather than executable SQL.

Evaluate correctness against a reference result set, selectivity and candidate counts, necessary decryptions, response times, database query plans, index overhead and information leakage across representative synthetic datasets and query combinations. Matching criteria must apply to the intended person or other target object; unrelated objects or restricted information must not create visible matches. Test the limitations of disjunction and negation, particularly where information is missing, restricted or uncertain. No search grammar, query plan, performance target or Boolean operator set is approved.

### Relationship and information-quality queries

Advanced search must support genealogical relationship queries and information-quality filters, including their use for selecting family tree excerpts. Candidate examples include ancestor and descendant traversal, common ancestors, missing information or relationships, conflicting statements and missing source associations. The detailed functional scope and query semantics remain to be established during domain modeling. All results, including absence and conflict indicators, must respect applicable visibility restrictions; inaccessible information must not be misrepresented as missing.

### Processing feedback and performance

Short waiting times for complex queries and family tree computations are acceptable; no numerical response-time target has been approved. The interface must provide appropriate activity feedback for longer-running operations. Use a determinate progress indicator where meaningful progress can be measured, and an indeterminate activity indicator otherwise. A Life Tree symbol is a candidate visual element; no concrete animation or layout is approved.

Evaluate query performance together with the number and scope of required decryptions, rather than optimizing response time alone. The required SQL-side operations, permissible authorized post-filtering, acceptable waiting times and leakage must be established and tested. No particular searchable encryption technique, prefix length, temporal index, key derivation, query grammar or indexing mechanism has been finally approved.

## 6. Development and testing environment

### Existing experiment and reported local environment

The Phase C read-only inventory on 2026-12-03 established the following existing Windows test environment from owner-supplied PowerShell and SQL outputs, a browser screenshot, startup logs, and the relevant proxy configuration. These are observed/reported local results, not an approved version baseline or an independently executed local test by the agent.

| Component | Observed version or state |
| --- | --- |
| Windows | Windows 10 Home, build 19045, 64-bit |
| Python | 3.15.2, 64-bit global interpreter; 3.15.2 reported in the dedicated virtual environment |
| PostgreSQL | 16.4, 64-bit; running Windows service, accepting connections on 127.0.0.1:5432 |
| Flask | 3.1.3 |
| psycopg / psycopg-binary | 3.3.9 / 3.3.9 |
| Waitress | 3.0.2 |
| XAMPP | XAMPP for Windows 8.2.12, owner-reported; used as a local Apache reverse proxy and also independently for HTML5 testing |
| Other installed virtual-environment packages | blinker 1.9.0, click 8.5.1, itsdangerous 2.2.0, Jinja2 3.1.6, MarkupSafe 3.0.4, pip 26.3, tzdata 2026.6, Werkzeug 3.1.9 |

The virtual environment is separate from the global interpreter; Flask and psycopg were not found in the global environment. The virtual environment is located under `%LOCALAPPDATA%/life-tree/venv`. The application was started manually in PowerShell from the local source directory using the virtual environment's `waitress-serve` executable, with `--listen=127.0.0.1:5000 --url-prefix=/life-tree source.lifetree.app:app`. The database password was entered interactively, passed through the `PGPASSWORD` environment variable, and removed in a finally block. The password itself is not recorded here; process-environment exposure and credential handling remain security investigation topics.

The owner supplied Apache configuration containing a localhost listener and virtual host on port 8081, with ProxyPass and ProxyPassReverse forwarding to localhost port 5000, including a separate /life-tree/ mapping. The reported browser URL was `http://127.0.0.1:8081/life-tree/`. This confirms the configured proxy role; effective routing precedence and direct browser access without the proxy were not independently tested. XAMPP is not a required component of the future standard installation.

The owner successfully connected to database `lifetree` as `lifetree_app` using psql. A read-only transaction confirmed `public.person` with non-null `id` (uuid) and `name` (text) columns and SELECT/INSERT privileges; no row content was queried and no writes were performed by this check. The owner reported a successful manual browser test, supported by a screenshot showing the person form and a test entry. Startup without the supplied password previously produced a database warning; the subsequent startup log showed the server listening, without a repeated warning in the supplied excerpt. The exact cause of the earlier error was not established.

The owner-uploaded app.py matches the normalized Git blob `97ef3bdcab7d5be0404aa4bd285eb9df9762bf19` at develop revision [481ec67](https://github.com/ChristianEngel19820128/life-tree/commit/481ec673c464ec3d1e8029416f3121c89b88fd6e), allowing for CRLF normalization. Source inspection confirms the Flask/psycopg experiment with inline HTML/CSS and parameterized insert/list queries. Git was not available via the local PowerShell command search; the entire local checkout and pip dependency consistency were not verified. No automated end-to-end, security or reproducibility test was performed during this inventory. The current experiment is not suitable for Internet exposure: it lacks user authentication and project authorization. Its components and versions are not binding architectural decisions.

Retain the existing environment as a comparison baseline. No installation or upgrade was performed or authorized by the inventory itself. The subsequent separate reference setup and its verification are recorded below.

### Reference test environment (Windows baseline approved)

The owner authorized a separate native PostgreSQL 19 installation, a new local development directory and virtual environment, installation of dependencies, configurable connectivity parameters, a separate synthetic test database, documentation and reproducible tests on 2026-12-03. Preserve PostgreSQL 16, the previous local application and XAMPP. The existing virtual environment passed the owner's pip check. The owner reported listening sockets for PostgreSQL 16 on all IPv4/IPv6 interfaces and for Waitress on localhost port 5000; ports 5433 and 5001 had no reported listeners at that check. No change to existing firewall or database configuration is authorized.

The owner installed PostgreSQL 19.0 (64-bit) separately on Windows 10, using a distinct data directory at C:/ProgramData/PostgreSQL/19 and the postgresql-x64-19 Windows service on port 5433. The owner changed listen_addresses to 127.0.0.1 and restarted only the new service. Subsequent socket output confirmed port 5433 listening only on 127.0.0.1, with the previous port 5432 listeners unchanged. PostgreSQL reported password_encryption=scram-sha-256; the six inspected pg_hba_file_rules used SCRAM-SHA-256 with no reported errors and host rules limited to loopback addresses. The directory ACL output includes inheritable full control for the local owner account and the Network Service identity; effective child permissions and appropriate production ACLs remain to be evaluated. No external exposure or real personal data is permitted in this experiment.

The owner created a separate lifetree_dev database and lifetree_dev_app login and provisioned public.person for the connectivity experiment. The reported login and privilege query confirmed SELECT and INSERT on the table and no UPDATE, DELETE or CREATE in public. This is a privilege inspection, not an actual negative-operation test or full authorization audit. The data model is experimental. The reference application startup procedure specifies 127.0.0.1:5001; the owner confirmed direct browser access without XAMPP.

The connectivity experiment accepts PGHOST, PGPORT, PGDATABASE and PGUSER environment variables, retaining the previous values as defaults. Set all four explicitly for the reference run. No password is added to the source. The requirements-test.txt snapshot reproduces the reported existing dependencies and is part of the approved Windows development reference baseline; it is not a production release baseline. Run python -m pip check and python -m unittest discover -s tests -v in the fresh virtual environment. The configuration unit tests mock the driver and do not establish database connectivity. The owner installed the candidate dependency snapshot into a new .venv under the separate life-tree-dev directory using Python 3.15.2; the reported pip list matched all pinned packages and pip check reported no broken requirements. pip itself is 26.2.2 in the new environment (26.3 in the prior environment); it is not pinned in the snapshot. On 2026-12-03 the owner submitted manual functional test report C.1: all eight checks confirmed, overall passed, no observations reported. The checks covered application startup without errors, direct browser access without XAMPP, saving persons, correct display of all four test names and their special characters, rejection of empty input, and persistence after page reload and application restart. This is owner-reported browser-level evidence, not agent-executed testing. The owner subsequently supplied the output of the isolated configuration unit tests: both test_existing_defaults and test_reference_environment passed (2 tests, 0.002 s, OK). A direct psql query against the reference database failed during character conversion: UTF8 byte sequence 0xC5 0x81 (U+0141, Latin capital letter L with stroke) has no WIN1252 representation. This is evidence of a client encoding incompatibility, not evidence of corrupted stored data. The owner repeated the read-only verification after switching the console to code page 65001 and setting client_encoding to UTF8 for the session. The reported query output confirmed server_encoding=UTF8, client_encoding=UTF8, and exactly four synthetic person rows with distinct UUIDs and the names Anna Testperson, Élodie Dubois-Test, Jörg Müller-Test and Łukasz Kowalski-Test displayed correctly. No stored names or database encoding needed modification. The Windows connectivity experiment is verified within the agreed test scope on the basis of owner-supplied results. The owner explicitly approved the tested reference environment and version baseline on 2026-12-03 (section 1). The local source archive is intended to correspond to develop revision d083a40; the extracted files have not been independently hash-verified. Linux compatibility and production readiness remain unverified.

### Development and installation objectives

The future development and operating environments must support the maintainable, low-effort Windows and Linux installation and startup objectives in section 2. Compare packaging and startup approaches without assuming a particular web server, service manager or container technology.

Confirmed development and testing principles:

- Keep source code understandable and maintainable, including for contributors with limited recent Python experience.
- Minimize unnecessary dependencies and justify required components.
- Document and reproduce development and test configurations, including versions, prerequisites and startup procedures.
- Use automated tests where appropriate to the functionality and risk.
- Use synthetic test datasets for reproducible and privacy-preserving experiments.
- Investigate technical feasibility incrementally before committing to architecture or implementation choices.

The detailed toolchain, test strategy and acceptance criteria remain open.

On 2026-12-03 the owner clarified that GitHub Desktop is used for local repository management; the earlier PowerShell command lookup only established that Git was not available via that shell. The owner subsequently confirmed an existing local working copy of develop, regularly updated with GitHub Desktop Fetch and Pull, including before tests. Use this working copy for future updates rather than ZIP archives; its exact local path and checked-out revision have not been independently verified. The owner currently has no Linux system available. The owner explicitly agreed that Phase C Linux investigation proceeds by documentation and static compatibility assessment, with practical Linux verification deferred. A colleague may be able to assist at a later project stage, but no tester, distribution or date is committed.

Real genealogical data used for private local investigations must not be committed to the public repository.

### Phase C test foundation (implemented and tested 2026-12-03)

The owner authorized reusable synthetic fixtures, isolated application tests with unittest and the Flask test client, a separate PostgreSQL test database and role, guarded integration tests, and reproducible test and manual acceptance procedures. No new Python dependencies or domain model changes are required.

The shared fixtures in tests/support.py cover seven synthetic names (including the four C.1 names, an apostrophe, sharp s and CJK characters) and literal HTML markup. These are technical inputs, not a normative name-validation policy. The isolated suite exercises connection configuration, route behavior, whitespace and invalid input, CSRF, escaping and error handling without a running database. It also checks the integration target identity guard. The integration suite is deliberately in tests/integration without an __init__.py; ordinary discovery under tests does not run it. Explicit discovery under tests/integration is required.

#### Dedicated test database setup (one-time, Windows reference)

Use the PostgreSQL 19 administrator console on 127.0.0.1:5433, not the old instance. Confirm the connection before running any DDL. Create the new role and database only once; if either already exists, stop and inspect it instead of dropping or overwriting anything. Never use real genealogical data in either test database.

```powershell
& "C:\Program Files\PostgreSQL\19\bin\psql.exe" -X -h 127.0.0.1 -p 5433 -U postgres -d postgres -W
```

```sql
SELECT version(), current_database(), current_user, inet_server_port();
-- Continue only for the intended PostgreSQL 19 administrator on port 5433.
CREATE ROLE lifetree_test_app WITH LOGIN NOSUPERUSER NOCREATEDB
    NOCREATEROLE NOREPLICATION NOBYPASSRLS;
\password lifetree_test_app
CREATE DATABASE lifetree_test OWNER postgres;
REVOKE ALL ON DATABASE lifetree_test FROM PUBLIC;
GRANT CONNECT ON DATABASE lifetree_test TO lifetree_test_app;
\connect lifetree_test
CREATE TABLE public.person (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name TEXT NOT NULL
);
REVOKE ALL ON SCHEMA public FROM PUBLIC;
GRANT USAGE ON SCHEMA public TO lifetree_test_app;
GRANT SELECT, INSERT ON public.person TO lifetree_test_app;
\q
```

Use a separate password entered interactively with the psql password command. Do not copy data or credentials from the development database. The test application role has no UPDATE, DELETE, schema creation or administrator rights.

#### Repeatable test execution

From the repository root in the approved Windows virtual environment:

```powershell
& ".\.venv\Scripts\python.exe" -m unittest discover -s tests -v
```

For the dedicated integration tests, use a separate PowerShell session and explicitly enter the test-role password:

```powershell
$password = Read-Host "Test database password" -AsSecureString
$env:LIFETREE_TEST_PASSWORD = [System.Net.NetworkCredential]::new('', $password).Password
try {
    & ".\.venv\Scripts\python.exe" -m unittest discover -s tests/integration -v
} finally {
    Remove-Item Env:LIFETREE_TEST_PASSWORD -ErrorAction SilentlyContinue
    $password.Dispose()
}
```

The integration suite supplies fixed localhost, port, database and role settings to the driver, checks the actual database, current/session user, server address and port before any write, and requires an empty person table. It fails on missing credentials, a mismatched identity or nonempty data. It does not use the development connection defaults or automatically delete rows. Each test opens its own transaction and rolls it back; cleanup checks that the table remains empty. Tests must run sequentially and exclusively against this dedicated database. If cleanup cannot be verified, inspect the test database before rerunning. The password is passed in the test process environment temporarily; this is a local testing mechanism, not the final credential-management design.

Integration tests exercise actual PostgreSQL queries through the Flask test client, UTF8, generated UUIDs and the expected role privileges (including attempted denied operations). The test-owned transaction intentionally replaces the application's connection context during the route test, so it verifies query behavior and round-trip data within the transaction, not the application's commit boundaries or persistence across process restarts. Those are covered by the separate manual C.1 procedure.

For manual acceptance, start the reference application against lifetree_dev as described above, use only synthetic data, and verify startup, direct browser access, insertion/listing, exact character display, rejection of empty input, persistence after reload and application restart, and direct read-only database verification. Record the revision, environment, test scope, actual outcomes, observations and untested items. Existing manual development data must not be reset by the integration suite. Repeat tests relevant to the changed functionality and risks; full domain, security, performance and Linux test strategies remain open.

The owner reported successful local execution of both suites on 2026-12-03 following the test package at develop revision 8a12a20: 11 isolated tests in 0.180 s (OK) and 3 PostgreSQL integration tests in 0.124 s (OK), totaling 14 successful tests. The reported aggregate results imply that the included identity, privilege, round-trip and rollback cleanup assertions passed. The agent did not execute the tests on the owner's PC or independently verify the extracted local files. The reported timings describe this run only, not a performance benchmark. This completes the scoped Phase C test foundation; future domain, security, performance and platform-specific tests remain to be established.

### Phase C cross-platform setup investigation (approved 2026-12-03; practical Linux verification deferred)

Documentation and static inspection of the current experiment and test suite support a common native, manual development setup. No Linux installation or test execution was performed. No distribution or architecture is approved as a supported operating target yet.

- [Python 3.15.2](https://www.python.org/downloads/release/python-3152/) is available as source. Linux distribution defaults may lag the approved reference (for example, [Ubuntu 26.04 LTS](https://packages.ubuntu.com/resolute/python3) defaults to Python 3.14). Prefer a suitable maintained distribution package where available; otherwise investigate a separately installed, verified CPython build. Never replace the OS-managed Python interpreter; see [Python's Unix installation guidance](https://docs.python.org/3/using/unix.html). Exact build prerequisites and update procedures depend on the target distribution.
- [PostgreSQL 19.0](https://www.postgresql.org/about/news/postgresql-19-released-3449/) was released on 2026-11-19. The [PGDG APT repository](https://wiki.postgresql.org/wiki/Apt) lists PostgreSQL 19 for supported Debian/Ubuntu targets. Check actual package and architecture availability on the selected system; do not assume the distribution default or an unversioned package matches the reference. Prefer native package management and a dedicated cluster rather than changing an existing cluster.
- [psycopg-binary 3.3.9](https://pypi.org/project/psycopg-binary/3.3.9/#files) lists CPython 3.15 wheels for Linux x86-64 and ARM64, among other targets; no separate client library or compiler is expected for a compatible wheel. Verify the complete pinned dependency installation and imports on the target; package availability is not a runtime test. Upstream general support and development documentation are not identical, so no additional support claim is made.
- [Waitress 3.0.2](https://docs.pylonsproject.org/projects/waitress/en/stable/) documents Unix and Windows operation. The application and tests use portable Python, Flask and SQL rather than OS-specific APIs; this is static evidence only.
- [Python venv](https://docs.python.org/3/library/venv.html) uses Scripts on Windows and bin on Linux. Create a fresh local virtual environment rather than copying one across operating systems. Install the same requirements-test.txt from the verified repository revision. No separate frontend runtime, Node.js, XAMPP, container or public web server is required by the current experiment.

Approved common manual development setup concept (2026-12-03; Linux-specific commands remain unverified):

1. Record OS release, CPU architecture, source revision, interpreter, server and dependency versions. Select an upstream-supported OS for future operating validation. Check port availability and preserve existing services/data.
2. Install the verified Python and PostgreSQL versions from appropriate trusted sources. Create a separate PostgreSQL cluster/data directory with UTF8, restricted service-account permissions, IPv4 loopback on port 5433 and SCRAM password authentication for the test TCP connections. Inspect effective settings and pg_hba_file_rules; do not weaken existing Unix socket authentication or other cluster settings. Linux package-managed configuration and service paths vary. Existing reference Windows directory ACLs remain an open production issue.
3. Create lifetree_dev and lifetree_test with separate limited logins and the experimental person table as documented above. Provision with an administrator only; the application runs unprivileged. Keep the two databases synthetic and the automated test table empty. No external listeners or firewall forwarding.
4. Obtain the same repository revision and create .venv using the verified interpreter; for Linux the illustrative commands from the repository root are:

```bash
python3.15 --version
python3.15 -m venv .venv
.venv/bin/python -m pip install -r requirements-test.txt
.venv/bin/python -m pip check
.venv/bin/python -m unittest discover -s tests -v
```

Continue only after confirming the intended interpreter and dependency versions. Use the existing Windows Scripts paths on Windows. The Linux commands are proposed and unexecuted.

5. Run the separate guarded integration suite with a temporarily provided LIFETREE_TEST_PASSWORD, using the existing command with .venv/bin/python on Linux. Keep passwords out of command history and source control. The current guard requires the exact test database, role, loopback address and port 5433; do not relax it to accommodate a different setup.
6. Start the experimental application from the repository root as the normal user with explicit PGHOST=127.0.0.1, PGPORT=5433, PGDATABASE=lifetree_dev and PGUSER=lifetree_dev_app, plus a temporarily provided PGPASSWORD. Use .venv/bin/waitress-serve --listen=127.0.0.1:5001 source.lifetree.app:app on Linux (Windows uses Scripts/waitress-serve.exe). Stop with Ctrl+C and remove the temporary credential environment variables. This is a local synthetic-data procedure, not an operating security or service-management design.

Later Linux acceptance: record the selected distribution, exact revision and versions; verify the separate cluster, listener bindings, TCP authentication and directory permissions; reproduce a fresh dependency install and pip check; require the full isolated and integration test suites to pass (currently 11 and 3) including rollback cleanup; repeat the eight C.1 browser checks and direct UTF8 database verification; record actual results, differences and failures. Revalidate the procedure for the repository revision available at that time. A colleague may assist but is not committed; CI remains an optional later investigation. No Linux pass or production readiness is claimed.

Remaining prerequisites for actual deployment (not blockers for the current experiment): supported operating system and update process, final credential handling, threat model, authorization, encrypted data and backups, recovery, TLS/reverse proxy, network exposure and production file permissions. Service management, installers, packaging and automation remain open. On 2026-12-03 the owner accepted the investigation findings and the common cross-platform installation concept, explicitly deferred practical Linux verification, and approved completion of Phase C at the agreed scope. No Linux distribution or production deployment has been approved. The later Linux acceptance criteria above remain applicable, adjusted to the development revision at the time of testing.

### Visualization performance

If optional 3D family tree visualization is approved following investigation, interactive navigation should remain smooth on representative target devices for the supported graph sizes. Evaluate rendering performance, frame timing, responsiveness and memory use with representative synthetic genealogical networks. Concrete performance thresholds, device classes and rendering technology remain open.

Prior performance experimentation in game development motivates investigating data layouts and access patterns, including flat indexed arrays compared with nested structures. These are benchmark candidates, not general performance guarantees or prescribed Life Tree data structures; results must be verified for the actual runtime and workload. No external game code or tools are required by this specification.

## 7. Architecture status

D.2 is complete at the accepted conceptual investigation scope; the integrated review and preferred model are recorded in section 2. Concrete architecture and technical enforcement remain open and must be revisited against D.3–D.6 findings. The following areas remain open:

- Application architecture
- Database schema and domain model
- User identity and authentication
- Authorization and access control
- Encryption and key management
- Searchability of encrypted information
- Collaboration and information sharing
- Recovery and succession mechanisms
- Protected file storage and resource enforcement
- Internationalization and project-specific display labels
- Change history, audit and diagnostic logging
- Installation and deployment procedures
- Automated testing

Open investigations are tracked in TODO.md.
