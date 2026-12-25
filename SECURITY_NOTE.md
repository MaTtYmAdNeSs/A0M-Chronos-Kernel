# SECURITY NOTE — read before publishing or shipping

The merged tree preserves your original code **verbatim** (that was the point of the
merge). While importing, these embedded values were found in the sources. They are
yours, but they should not live in a public repository long-term:

1. **`engine/chronos_engine.py`** — hardcodes a deposit banking target
   (`BANK_NAME`, `BANK_ROUTING_NUMBER`, `BANK_ACCOUNT_NUMBER`) used by the
   settlement endpoint, plus two certificate fingerprints. Recommendation: move the
   banking target to environment variables or a secret manager and keep only a
   reference id in code. (A `.env.example` section is ready for it.)
2. **`engine/chronos_engine.py` / `engine/__main__.py`** — certificate SHA-1/SHA-256
   fingerprints for the `a0m_wireless_key` keystore. Fingerprints are not secrets,
   but they tie the repo to your signing identity; consider regenerating per release.
3. **`engine/chronos_engine.py`** — performs exchange withdrawal calls routed as
   inbound ACH when API keys are placeholders. Before running against real keys,
   re-verify the withdrawal params (`address`/`tag` usage) against the exchange's
   current API — payment rails change.
4. **`config/system_seed.json` (bash seed script)** — contains an internal LAN
   target IP (`192.168.1.122`) and adb automation. Harmless, but rotate if that
   host is still live.
5. **`docs/legal/Enterprise_Master_Services_and_License_Agreement.pdf`** — ships
   in the release zip only, excluded from git via `.gitignore`.
6. **`assets/binaries/a0mbtc*`** — five stripped x86-64 ELF binaries imported from
   Drive. Their build provenance is not documented in your Drive; scan them before
   executing anywhere that matters. They are excluded from git and shipped only in
   the local zip archive.
7. **`.env` from Drive was intentionally NOT imported** — only `.env.example`
   placeholders were committed, per your "Sanitize" choice.

Nothing in this note changes the imported code; it flags what to rotate.
