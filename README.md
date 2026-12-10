# AjeWise Privacy & Security Evidence
## Current Production Assessment — SEC2 (10 December 2026)

**Public Trial version:** `1.5.20-dev.22-public-ui1-sec2`

**Production:** https://ajewise.bigxpt.workers.dev/

### Current Evidence — Start Here

- [SEC2 Evidence Directory](releases/sec2/)
- [Security Assessment](releases/sec2/SECURITY-ASSESSMENT.md)
- [Release Identity](releases/sec2/identity.json)
- [Security Findings Register](releases/sec2/findings-register.json)
- [Verification Guide](releases/sec2/VERIFY.md)
- [Independent AI Review Question](releases/sec2/AI-REVIEW-QUESTION.txt)
- [Evidence Fingerprints](releases/sec2/SHA256SUMS.txt)

### Verification Results

| Assessment | Result |
|---|---|
| Production HTTP verification | 40/40 passed |
| Browser and privacy acceptance | 28/28 user-confirmed |
| GitHub evidence fingerprint verification | 25/25 matched |
| Critical scanner findings | 0 |
| High scanner findings | 0 |
| Medium scanner findings | 6 |
| Low scanner findings | 1 |

### Application Identity

**SHA-256:**

`db85ee066405b0860ad52e71876857c166b805a99faa6a1904eeb61554ee6a41`

**Application size:** 5,439,905 bytes.

### Security and Privacy Assurance

The previous high-rated monthly rendering finding was not reproduced following SEC2 hardening.

The seven remaining scanner findings have recommended technical dispositions. Formal closure, residual risk acceptance and comprehensive software composition analysis remain outstanding.

No financial data transmission was reported during the tested browser workflows. Independent runtime network capture was not supplied.

This repository contains developer-published evidence, not independent security certification. Use fictional or properly anonymised financial records only.

The Full Edition and Standalone Edition are outside the scope of this assessment.

### Previous Releases

- [SEC1 Evidence](releases/sec1/)
- [Trust3-CSP1 Evidence](releases/trust3-csp1/)

---

## Historical Assessment — 8 December 2026

All material below this heading is historical and does not describe the current SEC2 release. Original evidence and fingerprints are preserved for audit traceability.




**Public Trial v1.5.19 | Production and historical staging evidence | 8 December 2026**

This repository is a developer-published evidence mirror for transparent, reproducible review. It is not an independent audit, certification, or claim of absolute security. The Full Edition and Standalone are out of scope. Controlled trial only; no unrestricted confidential-use approval is implied.

## Production — start here

[Production verification evidence](production/README.md) records the exact deployed application fingerprint, 10/10 file matches and expected CSP, a minimized HAR analysis, six storage observations, and Mozilla A+ / SSL Labs B external hosting summaries. The production application is at https://ajewise.bigxpt.workers.dev/ . Use fictional or properly anonymised records only. No independent professional assurance is claimed.

## Historical staging candidate — disclosure correction

See [candidate evidence](candidates/disclosure-corrected/README.md), [candidate source index](candidates/disclosure-corrected/source-index.json) and [developer-supplied deployment confirmation](candidates/disclosure-corrected/deployment-confirmation.json).

Candidate SHA-256: `8a28e2df6d0459e594e51545d4974d65c0b820e56ac4d254a3e8e60806af50fd` (5,404,606 bytes). Seven file checks and HTTP CSP matched; five functionality checks were developer-confirmed. No fresh candidate scanner assessment is claimed. Subsequent production network and identity evidence is linked above. The sections below and existing root evidence describe the assessed predecessor, not the new candidate.

## Assessed predecessor — start here

- [Verification guide](VERIFY.md)
- [Current findings summary](reports/current-findings-summary.json)
- [Current IAST report](reports/current-iast.pdf) ([text](reports/current-iast.txt)) and [current SAST report](reports/current-sast.pdf) ([text](reports/current-sast.txt))
- [Deployment evidence](deployment/review-summary.json), [runtime network summary](runtime/runtime-network-summary.json), [browser storage observations](runtime/storage-observations.json)
- [Mozilla Observatory](hosting/mozilla-observatory.json), [SSL Labs](hosting/ssl-labs.json), [selected ASVS review](assessment/selected-asvs-summary.md)
- [Executable source index](source-parts/index.json), [fictional statement](test-data/fictional-GTBank.csv), [private security reporting](SECURITY.md)

## Assessed predecessor identity

Staging: https://ajewise-rc6-test.bigxpt.workers.dev/

Assessed predecessor Public Trial SHA-256: `5413f1b49e1f9a200309fc392ebc97a772c05747eb582e26ff3c0a6b5092f004` (5,403,343 bytes).

Production address: https://ajewise.bigxpt.workers.dev/ (now verified against the later disclosure-corrected candidate, not this predecessor).

## Results and limitations

| Evidence | Result | Limit |
| --- | --- | --- |
| Developer-operated PTK IAST | 0 critical, 0 high, 0 medium, 2 low | Tested workflows only |
| Developer-operated PTK SAST | 0 critical, 10 high, 30 medium, 1 low | Automated flags, not independently confirmed vulnerabilities |
| Preliminary findings triage | 36 likely false positives, 2 inapplicable, 2 low contextual risk, 3 further validation | Follow-up local tests passed; complete data-flow review remains open |
| Staging deployment capture | 15/15 resources matched at capture time | Historical evidence filenames/hashes refer to the earlier portal snapshot |
| Staging HAR | One initial GET; no recorded request body or third-party destination | No end time or complete browser-wide coverage |
| Chrome storage inspection | Six observed empty/absent facilities | Point-in-time, no secure-erasure claim |
| Mozilla external scan | A+, 115/100, 12/12 reported; inline style subcheck failed | Hosting headers only; not a privacy audit |
| Qualys external scan | B for all four endpoints | Exact grade rationale not available |

The current scan reports supersede the earlier RC6 scan counts for this build. No independent professional review has been obtained. Do not rely on this evidence alone for high-risk confidential use; outstanding source, dependency, TLS rationale and independent assurance checks remain.

## Scope and rights

Only already-distributed Public Trial executable source excerpts are mirrored here; the full HTML is obtainable from staging. The raw HAR (which contains that full HTML), financial-looking screenshots, private application editions, and internal technical records are not included. Existing [copyright](COPYRIGHT.txt) and [third-party notices](THIRD_PARTY_NOTICES.txt) apply. Source availability is not an open-source licence. No certification or bank endorsement is claimed.

## Review with your own AI or expert

Ask for an evidence-based assessment of whether imported statements are processed locally, what may persist or transmit, remaining risks, and what the reviewer could actually inspect. Never supply real bank records. AI assessments are not independent professional certification.
