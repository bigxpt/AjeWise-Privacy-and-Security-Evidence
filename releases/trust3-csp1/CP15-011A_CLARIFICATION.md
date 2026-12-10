# Trust3-CSP1 — supplementary evidence clarification

10 December 2026 | Applies to original evidence commit `4802f5d`.

The original evidence is retained unchanged. The predeployment wording in RELEASE_README.txt and other frozen candidate records is historical. CP15-010 subsequently recorded 36/36 user-executed production HTTP checks and 35/35 file-bearing hashes reconciled against the deployment archive. This does not establish independent runtime assurance.

The statement in RELEASE_README.txt that executable scripts and `_headers` remained unchanged from Trust1 is too broad. A local comparison of the eight inline script bodies and `_headers` in the archived Trust1, CP15-007, CP15-008 and CP15-009 packages establishes:

- CP15-007: all eight script bodies and `_headers` match Trust1.
- CP15-008: seven script bodies match Trust1; the dedicated privacy script changed, and the HTTP CSP hash was updated. The embedded CSP retained a stale hash.
- CP15-009: all eight script bodies and `_headers` match CP15-008; the embedded CSP hash was corrected. The final HTML is not byte-identical to Trust1.

The current HTML SHA-256 is `3d9ae4898276b766eab39c730f3301adb2fcd6cf717aadd63c9eab2c321d7035`. Earlier tests remain attributed to their actual versions. No comprehensive dependency audit, formal scanner finding closure or independent security certification is implied. The original checksum manifest covers the original snapshot only; this supplementary note is outside that manifest.
