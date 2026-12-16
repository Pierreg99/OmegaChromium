# OmegaChromium — prioritized master roadmap / Master-Roadmap

Status as observed 2026-12-16. CORE_PASS means Python CI evidence only; SOURCE is not native acceptance. No wave is release-certified. P0 = release/security blocker, P1 = product foundation, P2 = expansion, P3 = exploratory.

| Wave | Priority | Scope | Status | Acceptance / remaining gate | Dependencies |
|---|---|---|---|---|---|
| 01 | P0 | Bootstrap desktop + Android | SOURCE; CORE_PASS | Desktop GUI and Android APK still NOT_RUN | — |
| 02 | P0 | Capability inventory | CORE_PASS; PARTIAL | Lock, SBOM, advisory and license review pending | 01 |
| 03A | P0 | Supply chain and native smoke | OPEN | Reviewed per-platform lock; Qt launch with sandbox; Android debug build + device smoke | 02 |
| 03B | P1 | Nexus UI and theme system | OPEN | Keyboard, contrast, reduced motion, responsive captures; actual controls | 03A |
| 04 | P1 | Tabs, bookmarks, history, downloads | OPEN | Storage migrations, explicit download consent, profile tests | 03A,03B |
| 05 | P0 | Privacy and security | OPEN | Threat model, redirect/URL parity, permission isolation, TLS negatives, patch cadence | 03A,04 |
| 06 | P2 | Workspaces, split view, session restore | OPEN | Crash recovery and isolation; sync opt-in with encryption | 04,05 |
| 07 | P1 | iOS/iPadOS | OPEN | WKWebView native build; current entitlement and distribution review before alternate engine | 03A,05 |
| 08 | P2 | Extension SDK and developer tools | OPEN | Scoped permissions, compatibility and sandbox review; no Chrome extension parity claim | 05 |
| 09 | P2 | Mobile, tablet, TV and ARM64 | OPEN | Device/architecture matrix with measured UX and performance | 03B,05,07 |
| 10 | P0 | Release engineering | OPEN | Signed artifacts, reproducible build evidence, SBOM, licensing, CVE clearance and rollback | 05,09 |
| 11 | P3 | Full Chromium fork feasibility | OPEN | Documented upstream patch, infrastructure and resource tradeoff; decision before checkout | 03A,05 |
| 12 | P3 | Optional local AI Nexus | OPEN | Explicit consent, local-first processing, no credentials or paid API by default | 05,06 |

## Sequencing / Reihenfolge
Critical path: 03A → 03B → 04 → 05 → 09 → 10, including 07 before the full mobile matrix. Wave 03A is the next bounded task; 03B may prepare design tokens independently but no additional active development lane without capacity review. Maximum two active development tasks globally, one active branch for this project where possible. Each wave ends with exact-SHA evidence and a draft PR. Never merge automatically. No unapproved paid API, runner or infrastructure costs. Estimates intentionally omitted until native toolchain and resource availability are known.

See [handover](HANDOVER.md) and [machine-readable checkpoint](handover.json).
