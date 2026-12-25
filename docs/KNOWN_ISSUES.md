# Known Issues & Merge Repairs

The merge imported your Drive/GitHub sources **verbatim except for the minimal,
documented repairs below**. Every repair is marked with a `# [merge-fix]`
comment in the source file itself.

## Repairs applied (original files had doc-paste artifacts)

| # | File | Problem (as imported) | Repair |
|---|---|---|---|
| 1 | `engine/__main__.py` (line ~80) | `ai_infra: Optional[AIInfrastructureConfig] = main.tf, GCP` — a Google Docs paste replaced the default value | default restored to `None` |
| 2 | `engine/__main__.py` (line ~88) | a pasted REPL calculation (`bits_val = bytes_val * 8` … `int`) broke the `MintingResponse` pydantic model | field restored to `data_bytes_processed: float = 1.5e9`; pasted block removed |
| 3 | `engine/__main__.py` (line ~245) | stray un-indented `uvicorn.run(app, host="127.0.0.1", port=443)` broke the `__main__` block | line commented out (443 external profile preserved as comment; the `8080` cloud-shell entrypoint runs) |
| 4 | `engine/drender_unifiedos_build_orchestrator.py` (line 29) | `"ports":,` — broken dict | restored to `"ports": [443, 200]` (443 default / 200 shift, per `chronos_engine.py`) |
| 5 | `wallet/crypto_monetizer.py` (line 27) | smart quotes `"USD"` from doc paste | straight quotes; `00.00` normalized to `0.00` |
| 6 | all imported `.py` files | UTF-8 BOM + CRLF line endings from Google Docs export | normalized to UTF-8 (no BOM) + LF |

`engine/chronos_thought_stream.py` was left 100% verbatim (it is a bash
heredoc that installs a python script — not valid standalone Python by design).

## Not imported (by design)

- `.env` from Drive — secrets; keys preserved in `.env.example` (sanitize choice).
- `A0M_Chronos_Hub` APK (15.8 MB) — exceeds the import tool limit; new APKs are
  generated from `app/` + CI (`.github/workflows/build-apk.yml`).
- Binaries (`a0mbtc*` ELF x86-64, `google_chronos_cloud_database.db`, MSLA PDF)
  — shipped in the release zip only, gitignored in the repo.

## Security flags

See `SECURITY_NOTE.md` (embedded banking target, cert fingerprints, LAN IP).

## Open items for the operator

1. Create the empty GitHub repo `A0M-Chronos-Kernel` (the assistant plugin could
   not create repositories; file pushes work once the repo exists).
2. Fill real credentials in `.env` (device) and
   `app/app/src/main/assets/cloud_connectors.json` (Xbox / PSN / Drive).
3. Rotate the banking/cert values flagged in `SECURITY_NOTE.md` before wide
   publication of the public repo.
4. Terraform: `google_project_service.apis` blocks may need
   `depends_on` tuning for your org policies; run `terraform plan` first.
