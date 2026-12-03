# Life Tree – Backlog

## Purpose

This document temporarily captures new ideas, remembered requirements and open questions that do not belong to the current work package.

Entries distinguish recalled or proposed requirements from optional investigation candidates. An entry does not authorize implementation or establish a final design. Review the backlog at suitable work-package boundaries and transfer clarified items to their authoritative specification or to [TODO.md](TODO.md) when agreed. Remove transferred or resolved entries from the active backlog; Git history preserves their origin and resolution. The current work remains defined by [HANDOFF.md](HANDOFF.md).

## Active entries

### BL-001 – Genealogical timeline and family migration

- **Captured:** 2026-12-03.
- **Origin:** Owner's recollection of the original project-start discussion.
- **Status:** Recalled functional requirement; detailed scope to be investigated.
- **Intent:** Present genealogical developments across a selectable period of time, including geographical movements of a family or family line between places. Support exploration of chronological developments rather than only static person records and family tree excerpts.
- **Investigation:** Distinguish documented events, uncertain dates or locations, and inferred developments. Consider temporal filtering and possible integration with geographical and family tree views. No map, timeline layout, 3D integration or inference algorithm is approved.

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
