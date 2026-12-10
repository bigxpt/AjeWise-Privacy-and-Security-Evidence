# SEC1 security assessment — close-out evidence, 10 December 2026

Status: qualified assessment; not certification or formal vulnerability closure. Production deployment and acceptance are user-reported. Exact hosted and scanner-session bytes have not been independently verified.

## Findings
Latest canonical production SAST (15:28 WAT) and IAST (15:51 WAT): 0 critical, 1 high, 6 medium, 1 low. Scope N/A in both reports. Previous high drawParty sink is absent from the new report; this is not proof of closure. Current high drawMonthTable is a different sink.

| ID | Disposition | Basis |
|---|---|---|
| SAST-0001 | Likely false positive | Function callback assigned to MessagePort handler, not string execution. |
| SAST-0002 | Likely false positive | Function callback in feature detection. |
| SAST-0003 | Rule inapplicable | MessagePort API has no targetOrigin argument. |
| SAST-0004 | Open dependency review | Empty-message wildcard feature probe; no financial payload demonstrated. |
| SAST-0005 | Open dependency review | Wildcard scheduler message; full dependency assurance unavailable. |
| SAST-0006 | Rule inapplicable | MessagePort API has no targetOrigin argument. |
| IAST-0001 | Open, high scanner severity | Year filter validates four digits, but monthly row attribute uses unescaped month derived from transaction date substring. No exploit demonstrated; all import paths not verified. |
| IAST-0002 | Likely false positive | Locally generated Blob URL parsed and protocol/origin checked before href assignment; revoked after use. |

## Source observations
Local SEC1 lines 3201–3229: monthly identifiers originate from transaction date substrings, not directly from postingYear. applyPostingYear checks a four-digit year before updating date fields. Row data-month is unescaped at line 3218; labels and card identifiers are escaped. This is a defensive hardening opportunity, not a confirmed exploit. Full date provenance and backup/import coverage remain unverified. No new application changes made. Recommend review before claiming closure; retain SEC1 only as a risk-accepted provisional release, not an unconditional security approval.

The first bundled script is byte-identical to Trust3-CSP1; all eight script blocks match the tested SEC1 source candidate. Historical dependency metadata lists JSZip 3.10.1 and transitive versions; exact compiled transitive versions, registry provenance and comprehensive SCA remain unverified. No fresh advisory database assessment was performed.

## Regression and privacy scope
Retained local validation report records 110/110 checks. Retained regression reports cover six parser fixtures per version and four comparison modes, selection and intercepted CSV output. In-memory execution did not establish hosted HTTP CSP or successful offline HTML download; secure context unavailable. User reports production acceptance completed. Local processing controls and CSP are evidence of design, not proof of absence of all network disclosure. Offline exports are unencrypted. Historical reports must not be attributed to SEC1. No formal finding closures (0/8).

## Publication
Preserve historical repository releases. This package excludes full application HTML, raw default embedded data, and detailed counterparty regression snapshots pending provenance confirmation. Use the exact deployed public trial source separately for authorised private review; do not submit real financial data. Review report disclosure before public upload. Independent AI reviews are pending and are not professional certification.
