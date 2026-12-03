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

The concrete version baseline, dependency selection, update procedures and compatibility test results remain to be established. No complete application architecture has been approved.

## 2. Application architecture and infrastructure

Life Tree is a web-based application following the primary self-hosted operating model and intended usage defined in [PROJECT.md](PROJECT.md), sections 1–3. Python and PostgreSQL are the confirmed technology foundations. No centrally operated database service is assumed.

Installation, configuration, updates and routine maintenance must remain manageable for the intended small private installations. Infrastructure complexity must be justified by the functional and security requirements, rather than assumed in advance.

The distribution of responsibilities between browser, application server and database, the choice of web framework, deployment topology and component architecture remain open. These decisions must be guided by the domain requirements and the security and searchability requirements in sections 4–5. No concrete client-server architecture or framework is approved.

A publicly operated service is not part of the current deployment commitment. Installation and configuration requirements will be documented as the technical foundations mature.

## 3. Existing prototype

The existing file source/lifetree/app.py serves as a technical connectivity experiment between Python and PostgreSQL.

It does not establish a binding application architecture.

The technologies and implementation patterns used by this experiment must not automatically be treated as approved architectural decisions.

## 4. Security requirements

The technical security concept must implement the privacy and trust requirements defined in [PROJECT.md](PROJECT.md), section 6, including data protection by design and by default and technical support for the applicable data subject rights. Detailed mechanisms for controlling visibility, sharing, access, correction, erasure and restriction remain to be established. The security architecture must account for residual risks during processing; no absolute security is claimed.

Confirmed requirements:

- Access restrictions must be enforced technically.
- Private genealogical content must be protected through encryption.
- The security architecture must prevent the installation operator from independently decrypting protected private genealogical content.
- A general operator-controlled master decryption key is excluded.
- Security requirements must not be weakened without explicit approval.

The threat model, protected data scope, key management, authorization model and recovery procedures remain subject to investigation.

No security architecture has been implemented or verified against these requirements.

## 5. Searchability of encrypted information

Encrypted genealogical information must remain meaningfully searchable using SQL-based queries in PostgreSQL.

The required search operations, suitable cryptographic mechanisms and acceptable information leakage must be investigated.

No specific searchable encryption technique or indexing mechanism has been approved.

## 6. Development and testing environment

A local test environment has been established by the project owner.

Its configuration, installed components, database state and test results have not yet been comprehensively documented in the repository.

The environment must be investigated before it becomes a binding technical reference.

Real genealogical data used for private local investigations must not be committed to the public repository.

## 7. Architecture status

The following areas remain open:

- Application architecture
- Database schema and domain model
- User identity and authentication
- Authorization and access control
- Encryption and key management
- Searchability of encrypted information
- Collaboration and information sharing
- Recovery and succession mechanisms
- Installation and deployment procedures
- Automated testing

Open investigations are tracked in TODO.md.
