# Reproduce the verification

**Latest staging candidate:** expected SHA-256 `8a28e2df6d0459e594e51545d4974d65c0b820e56ac4d254a3e8e60806af50fd` (5,404,606 bytes). Use [candidate evidence](candidates/disclosure-corrected/README.md) and [candidate source index](candidates/disclosure-corrected/source-index.json) for the current staging deployment. The following original instructions and scan references apply to the assessed predecessor; do not expect its hash on the updated staging URL. The same fictional-data workflow can be independently repeated on the candidate.

Use fictional data only. Do not submit real financial data to AI services or this repository.

1. Download the staging application at https://ajewise-rc6-test.bigxpt.workers.dev/ and calculate SHA-256 (`Get-FileHash -Algorithm SHA256` on Windows or `sha256sum` on Linux). Expected 5413f1b49e1f9a200309fc392ebc97a772c05747eb582e26ff3c0a6b5092f004, 5,403,343 bytes. A hash establishes byte identity against a trusted reference, not security or authorship. Production is not yet verified.
2. Use `source-parts/index.json` and the script sections to examine the code. Retrieve the full HTML from staging for the entire implementation, markup and embedded assets. Compare its hash.
3. In Chrome DevTools Network, enable Preserve log and Disable cache, load the app, then import `test-data/fictional-GTBank.csv`. Observe all requests while using filters and exports, going offline, reconnecting and idling. Record start/end times and workflows. Inspect Application storage and workers before and after refresh. Exports may contain plaintext data.
4. Read the current IAST/SAST reports, provisional dispositions and hosting summaries. Do not treat scanner findings as verified vulnerabilities or dismiss them solely because runtime findings are lower.
5. Review the source, browser observations and limitations. If using AI, provide this repository URL, the staging URL, and public evidence only; require it to say what it actually accessed.

Independent verification instructions: https://developer.mozilla.org/en-US/observatory and https://www.ssllabs.com/ssltest/. These services assess hosting, not financial data confidentiality.
