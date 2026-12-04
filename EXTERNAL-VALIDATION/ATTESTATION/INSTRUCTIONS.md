# HOW TO REVIEW

1. Pick a claim: CLADDER-1, ARC2-1, or one of RSI-PD-1 / RSI-SEL-1 / RSI-REP-1.
2. Clone the repository and run its verifier (`REPLICATION.md`).
3. For a stronger review, run the engine with fresh salts and publish the rows.
4. Write `attestation.json` from `TEMPLATE.json`, set `verdict` to PASS or FAIL, sign the
   canonical JSON (RFC 8785, sorted keys, no spaces) with your Ed25519 key, and send it
   with your public key to the address on the site.
5. The attestation is verified and published **unedited** beside the claim, including a FAIL.
