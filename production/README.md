# AjeWise v1.5.19 — Production evidence, 8 December 2026

Official application: https://ajewise.bigxpt.workers.dev/  
Trust Centre: https://ajewise.bigxpt.workers.dev/privacy-evidence/  
Application SHA-256: `8a28e2df6d0459e594e51545d4974d65c0b820e56ac4d254a3e8e60806af50fd` (5,404,606 bytes).

| Evidence | Observed result | Scope |
|---|---|---|
| [Deployment](deployment-confirmation.json) | 10/10 files and HTTP CSP matched | Developer-supplied output for initial production package |
| [Network capture](runtime-network.json) | 1 initial GET, no additional requests, no outgoing body or third-party destination recorded | Exact application response hash recalculated; no capture end time or independent exercise reproduction |
| [Storage](storage-observations.json) | Six empty/absent facilities observed, 3,839 entries displayed | Point-in-time screenshots |
| [External hosting](hosting-assessments.json) | Mozilla A+ (115/100, 12/12 headline tests); SSL Labs B (4 endpoints) | Developer-supplied external report summaries; TLS grade rationale unknown |

Latest automated OWASP reports assess the staging predecessor `5413f1b49e1f9a200309fc392ebc97a772c05747eb582e26ff3c0a6b5092f004`, not the exact production build: IAST 2 low; SAST 10 high, 30 medium, 1 low; zero critical. Automated findings are not necessarily confirmed vulnerabilities. Preliminary triage and targeted tests do not establish comprehensive data-flow assurance. Full ASVS assessment, dependency provenance and independent professional audit remain outstanding. Hosting telemetry, browser extensions, device compromise and unencrypted exports remain relevant risks.

**Controlled public trial: fictional or properly anonymised records only pending further assurance.** No independent certification or endorsement. Private Full Edition and Standalone excluded. Original HAR, storage screenshots and hosting PDFs retained privately; only minimized records and summaries published. Evidence is unsigned and developer-published; verify with your own tools. A hash establishes byte identity, not security or publisher identity.
