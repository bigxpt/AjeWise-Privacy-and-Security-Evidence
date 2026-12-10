# Verification

From extracted directory run `python verify_evidence.py`. Compare identity.json with the production candidate identity and release manifest. To repeat HTTP checks, obtain the exact authorised deployment ZIP separately and run `python validation/verify_http_009A.py AjeWise_CP15-016D_SEC2_Public_Trial.zip --origin https://ajewise.bigxpt.workers.dev/ --output HTTP.json`. Use fictional records only. Hash matching establishes integrity, not authenticity or security.
