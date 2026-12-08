# Disclosure-corrected staging candidate

8 December 2026. Public Trial v1.5.19 only.

- Candidate SHA-256: `8a28e2df6d0459e594e51545d4974d65c0b820e56ac4d254a3e8e60806af50fd` (5,404,606 bytes).
- Assessed predecessor SHA-256: `5413f1b49e1f9a200309fc392ebc97a772c05747eb582e26ff3c0a6b5092f004`.
- [Deployment and functionality confirmation](deployment-confirmation.json) records developer-supplied results, not independent verification.
- [Candidate executable source index](source-index.json) identifies exact byte ranges and repository-root paths. Three executable scripts are identical to the predecessor.
- [Local export checks](local-export-checks.json) used simulated storage and cryptography, not live HTTP.
- [Minimized request record](runtime-request-record.json) pertains to the predecessor, not the candidate.

Staging: https://ajewise-rc6-test.bigxpt.workers.dev/

Production: https://ajewise.bigxpt.workers.dev/ (subsequently verified against this candidate; see ../../production/README.md).

The latest OWASP reports, HAR summary, storage observations and Mozilla/SSL Labs results in the repository root describe the assessed predecessor. No fresh scan is claimed. Subsequent production network evidence is available at ../../production/README.md. Comprehensive data-flow review, SSL Labs grade rationale, dependency provenance, and independent professional assessment remain outstanding. Controlled fictional-data evaluation only; no unrestricted confidential-use approval. Full Edition and Standalone remain out of scope.
