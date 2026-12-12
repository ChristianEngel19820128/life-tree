# Life Tree – Development Handoff

## Current working context

- Repository: ChristianEngel19820128/life-tree.
- Active development: `develop`; approved reference states: `main`.
- Read [AGENTS.md](AGENTS.md), [WORKFLOW.md](WORKFLOW.md) and applicable Space rules; verify actual branch HEADs and access. Space rules version 2.0 (revision 3) were previously verified; current access must be checked when needed.
- The previous approved main reference is `d005fd213f353b835608d408e92a31519143bd9f`. Phase D has not yet been merged.
- Owner confirmed that main always represents an explicitly approved completed and verified work state within its declared scope. This does not imply completion of the whole application or production readiness. Preserve the existing separate merge approval rule. The documentation reference must be merged before practical implementation work; the merge can occur in a new chat.

## Current status

Phases A–C and the pre-Phase D backlog requirements transfer are complete at their agreed scopes. D.1–D.6 are complete at conceptual investigation scope. D.7.1–D.7.4 and the integrated D.7.5 development sequence are confirmed. Final documentation/repository review and Phase D closure remain open. No new experiment, application implementation, cleanup, production release or residual-risk acceptance has occurred.

- [PROJECT.md](PROJECT.md) and [GLOSSARY.md](GLOSSARY.md): domain foundations, independent project and person identities, statements/provenance, organizational authority and personal protection.
- [TECHNICAL.md](TECHNICAL.md): authoritative technical investigations (including security), D.4.2/D.5.10/D.6.9 gates, section 6 environment reference, E.1–E.8 scopes, application increments, verification/acceptance and D.7.5 integration.
- [SOURCE-ARCHITECTURE.md](SOURCE-ARCHITECTURE.md): confirmed responsibility-driven component model, internal capabilities, interfaces, frontend/backend direction, person register and structural review. No final package/import graph selected.
- [SECURITY-CONCEPT.md](SECURITY-CONCEPT.md) and [SECURITY-GUIDE.md](SECURITY-GUIDE.md): agreed initial structures, not evidence of implemented security or operational readiness. Owner confirmed gradual consolidation into the Security Concept as concrete procedures are selected and verified; the Guide follows actual capabilities and limitations. User-facing documentation ultimately English and German; see WORKFLOW.md.
- [TODO.md](TODO.md): current planned work and deferred Linux validation. [BACKLOG.md](BACKLOG.md): remaining proposals and later investigations, not automatic work assignments.
- Historical handoff, detailed decision references and earlier acceptance/process history remain available at [80dd1c5](https://github.com/ChristianEngel19820128/life-tree/blob/80dd1c5df73bfd048bbadc30b76620f61b2d84c5/HANDOFF.md). Historical Space knowledge transfer (Chapter 10 of Life Tree – Wissenstransfer, revision 14) is supplementary; repository decisions take precedence. Complete earlier chats and the owner's local filesystem are not independently accessible.

## Evidence and open limitations

Phase C Windows reference: Python 3.15.2, PostgreSQL 19.0 IPv4 loopback port 5433, Flask 3.1.3, psycopg 3.3.9, Waitress 3.0.2, UTF8, separate development and guarded test databases. These are historical approved reference versions, not a verified current inventory or final production dependency selection. Owner reported 8/8 manual checks, four synthetic rows after client encoding correction and 14/14 automated checks (11 isolated, 3 PostgreSQL integration) at revision 8a12a20. No agent-executed local tests; Linux practical validation deferred.

Both completed connectivity experiments are archived separately under tests/experiments/connectivity/postgresql16/ and postgresql19/. Earlier exact Git blob verification 8/8; owner declined routine reruns. They are historical evidence, not application foundations. Root source/ is reserved for actual application work; no empty placeholders or vendored dependencies by default. Local workspace reference (C:\python\, historical life-tree/life-tree-dev environments) and dependency acquisition requirements are in TECHNICAL.md section 6. Actual local paths, checkout, versions and database targets must be established before authorized execution; owner normally uses GitHub Desktop Fetch/Pull.

Concrete algorithms/parameters, key and authority bootstrap, physical schema and optional table coding, search/index mechanisms, unnamed/hypothesized persons, protected display primitives, independent security-state evidence, recovery protocols and measured performance remain investigations. No broad operator key or guarantee against a fully compromised privileged host. Preserve mandatory protection/correctness/currentness/recovery/resource gates; use synthetic data only in the initial protected core. No automatic release or waiver of missing evidence.

## Next concrete step

**Next:** Complete the pre-merge documentary/repository review, resolve material findings with the owner, and prepare a verified completed Phase D reference candidate on develop. The three pre-merge principles are confirmed: reference states remain revisable through justified later work, practical preparation precedes experiments, and security documentation grows with verified procedures. Main must always represent completed work within its declared scope. This review does not authorize the merge.

After separate explicit approval, merge the verified documentation reference into main and verify both branch states. If context becomes inadequate, use the verified handoff and continue the merge in a new chat. No practical implementation before this reference merge.

Then prepare Phase E under separate authorization: inspect actual local environment and existing PostgreSQL 19 installation, establish explicit safe synthetic targets and non-public schemas, approve cleanup only of identified disposable data, and select reproducible dependency and reference/reset mechanisms. Begin with E.1 and small E.2/E.3 fixtures as appropriate. Reuse the four overlapping investigation stages, five evidence-dependent application increments and acceptance criteria in TECHNICAL.md section 6; do not require all experiments to finish before relevant separately approved application increments. Preserve logical source datasets, protected prepared reference states and disposable work copies. Do not start optional deferred features or retest unaffected archives without a reason.
