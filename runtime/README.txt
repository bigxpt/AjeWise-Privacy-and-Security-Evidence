AjeWise v1.5.19 — runtime network evidence (staging)
8 December 2026

This repository publishes a derived machine-readable summary of a developer/user-supplied Chrome HAR and point-in-time browser storage observations. Neither the original HAR nor the sanitised HAR is included in this repository; both are retained separately. The HAR contained the full Public Trial HTML response. The summary records its decoded SHA-256 and the redaction procedure. Reviewers can reproduce the network test using VERIFY.md and the fictional statement in test-data/.

The supplied HAR recorded only one initial GET, with no request body, cookies, query parameters or third-party HTTP destination. It does not record the end of observation or individual UI interactions. It cannot establish the monitoring duration, coverage of all workflows, browser-wide background traffic, secure erasure or absence of every possible transmission mechanism. Storage observations are separate point-in-time checks. This is staging evidence, not an independent audit or production verification.
