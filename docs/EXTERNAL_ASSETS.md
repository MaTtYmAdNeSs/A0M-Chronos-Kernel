# External Asset Inventory (provenance)

Every file imported into this kernel from Google Drive / GitHub / Colab, with its
origin. Duplicate Drive copies were de-duplicated (each duplicate is listed here
once, under "dupes removed").

## Core engine (Drive → engine/, config/)

| Repo path | Origin (Drive doc/file id) | Notes |
|---|---|---|
| `engine/chronos_engine.py` | Drive doc `1xFjGZGg86rGKuL7RfJYZXLjWRqKmalwvy0Po3UbIdSw` | Chronos A0M Dynamic IP Microkernel v5.3.0 (FastAPI). Contains embedded banking target — see SECURITY_NOTE.md |
| `engine/__main__.py` | Drive doc `1-U8xWYqRn52tfY0iSkkdRkw07AiNeKXHSW-neV_K_OA` | Compliance kernel; target `google_chronos_cloud_database.legacy_enterprise_a0m_compliance_report` |
| `engine/main.py` | Drive doc `1pLbHJeJgZoebTzH9Z3xaXpH1rRVbPWSWlc5gAFfbbEA` | Astra tokenization network (needs core/services shims, provided) |
| `engine/worker.py` | Drive doc `1IlS56CGgtcv1UWWQDNLqeiIz3J9lu-OH5H_2VrvsE-4` | Pub/Sub settlement worker |
| `engine/chronos_thought_stream.py` | Drive doc `1RDkTQb8a5NgbPDDBAuQ2B_XllCte-JypagBShS3M3B8` | verbatim (bash heredoc wrapper + python) |
| `engine/neural_codec.py` | Drive doc `1xKjHoboHZdKggsY8VmoZs-BYpW4rCAdNe9W9lh2-gmc` | Symbionumeric codec |
| `engine/a0m_auto_adapt.py` | Drive file `1dP5zVxZiGGHpEGKR2C--YprYg37ggGA5` | auto-adapt daemon |
| `engine/drender_unifiedos_build_orchestrator.py` | Drive doc `13xJjqkl_qX1LEEATaaBnpTGiBCPbYzqWdmFXKfTAL1g` | genai build orchestrator |
| `config/resolve_system_config.py` | Drive doc `1KK4s1VyQnZHw141ckILpGHSx6HK51lGc9qtahcYe90w` | |
| `config/compile_system_config.py` | Drive doc `1I_xgvnD1C5i6-SS0G3FIcGVYKqsQJiehFS3OZHhluig` | |
| `config/build-manifest.json` | Drive file `1Lp_z-haoIBwe10-pVHyCQg0927Z9mv3t` (+ doc copy `1jroltkf7zB-…` — doc copy not imported) | device config bundle manifest |
| `config/system_seed.json` | Drive doc `1w8psnVDfrZHBSJPVqr48-nshI4C6LPklKdsKRKI53Y4` | actually a bash seed script (kept verbatim) |
| `config/route_drive_manifest.json` | Drive doc `1d_Eq5GnGJjG2yfU4FHmRvylRe_j7tssSjHnm4MW9IL4` | |
| `config/network_config.json` | Drive file `1-tUIrePO_oQAy_zlP0_t2BVgD_iO0Ya8` | |

## Wallet chain (Drive → wallet/)

| Repo path | Origin |
|---|---|
| `wallet/wallet_router.py` | Drive doc `1f-TRl-8cnqg0FqFLzyRP_DNEFcw0S-_dyu4S_DckrEo` |
| `wallet/data_vault.py` | Drive doc `1rsYNkZnPvK3m7cRJkV0B7-LeiuPmcB6ec49Rilh-so0` |
| `wallet/compliance_vault.py` | Drive doc `1O5QFaplZhq0W4qvgd0tktr7a1asb72bS9d0CXBu8lxs` |
| `wallet/crypto_monetizer.py` | Drive doc `1kUv-gELmeLgHjjqXMkWsQ3UTWQyA2Ff_d4xd7Hqklcs` |

## Termux / shell (Drive → termux/)

| Repo path | Origin |
|---|---|
| `termux/bootscript.sh` | Drive doc `1SdDohYgf0Z4iWZwf-MnPPxjm0xWdD31DWvpbQCyORV0` ("bootscript") |
| `termux/lock_android_core.sh` | Drive doc `1TbsMyZ_TrWSIzLD92MyifEzhpBnPOB0gAr-WPUtsYe4` |
| `termux/lock_server_core.sh` | Drive doc `1tDuoEpDDMXNLe9062dvo8NoOiD36FcmlJbLLvtgwUhE` |
| `termux/kill_switch_linux.sh` | Drive doc `1dddsBnxCRsRemvlgSgSlsU3vx7MdvY5WDifBc8gQemQ` |
| `termux/tc_shortcut.sh` | Drive doc `1EAEcVK3J7eEqA9WphQpjjEkalssty2MyQf76hAZT2Jk` |
| `termux/A0MScript.sh` | Drive doc `1adxrRwFdvrBfiJN7IiEramjCFRz4UXNVomFOKetRFG4` (TERRAFORM/ROOT) |
| `termux/bash.test` | Drive doc `1ZvawJUu6RyXXsqD-3i93iWbH1TQSPhkOvmaaKK6sF8w` |
| `termux/Drender_Termux_Execution_Script.md` | Drive file `1QMp6fHzzJMLvq99KpmXRSvnGbQfmT6Zb` |

## Network (Drive → network/)

| Repo path | Origin |
|---|---|
| `network/A0M.LTEUSA.NETWORK_CONFIG.android` | Drive doc `16xuDypeaOsJWCjVtQLAOitLT83OnuiNRHtXGxFZBudc` |
| `network/androidwireless_network_main.xml` | Drive doc `1YsS-321iLz09TLsMF898Tjh5_bTQwye_0y-p00DPkmM` (schemas.android.com/apk/res/androidwireless/network/main) |
| `network/xml_payload.xml` | Drive doc `1N5f96d7wRb5lB-m8ic7w8mxoWxvLOn137M4diLukUkU` ("XML PAYLOAD") |
| `network/apn-config.xml` | Drive file `1VH9h6yZyqrzeE3tvQklspsTeZ9lNG2Aj` |
| `network/A0M_Network_Host_Configuration.md` | Drive file `1KGo3HJp5t0JzNvq1p3Hsc46bU_SLZd9_` (dup: `1a8PqSkEeL-iWM9ekxaZz6x3lrR3I0jja`) |

## Cloud / infra (Drive → infra/)

| Repo path | Origin |
|---|---|
| `infra/legacy_hcl.txt` | Drive doc `12-SPR59cYLqi1zfB8btER0ZWRiZigWMiqb6R5cPX-pk` ("hcl") — original terraform (VPC/KMS/SQL/GKE/vault) |
| `infra/Config.gcp-infra.gcs` | Drive doc `1jswePV2iVQP3MlBgVJvLRgvj_9ZYiGC8Jmc0x7GibAQ` — gcsfuse-style config referencing `google_compute_network: androidwireless` |

## Big docs & notebooks (Drive → docs/, notebooks/)

| Repo path | Origin |
|---|---|
| `docs/bigdocs/A0M_Cloud_Node_Injection.md` | Drive doc `1dSQWg1OXJqgufzKost-lhSkrD-tobkHbJmpwwiPp9X8` — **4 duplicate copies removed** (`1tFUph-D_PLUwOpnP8Gj1kXkn3LnUdZWHpDEtp0Qu5gg`, `1LgtTR1BZsFrCXxGloaxPgJrgr7sNa2hXUbAXJDpNrYw`, `1dpk_DXPbS2n7YYDPq4C8yWwroM4wKs2fW7NuwqBXovM`, `1lIFUZ2eHoz2d5uof8vbpE_yBTh9c4_TUpu7FIQybSNs`) |
| `docs/bigdocs/Drender_OS_Dashboard_Gaming_Console.md` | Drive file `1DdilHDgV08CIpQmOeQ7--MLq8WKTEosh` |
| `docs/bigdocs/Android_TV_PS6_Emulation_Script.md` | Drive doc `1rXl5-M5peo-ucAiY_f8T51dgtiF5SR39Wuu2C697Gd8` |
| `notebooks/chronos_colab_engine.ipynb` | Drive Colab `1R0T_8YCgHPwN_D4t1tHdTtsZ8hSBoKVs` (dup: `1VYbKQLdclMZkjMnR7ZWjR0CHpnjBoaWg`) |
| `notebooks/A0M_Debugger_Error_Mitigation_Daemon.ipynb` | Drive Colab `1lEHOfQB7Wh_XSpPELy_Za3uN4Q6OtYSp` |
| `engine/drender_cloud_bridge_agent.ipynb` | Drive file `1zhD1_ODpBIAfBk4NibsM63eAg5x3XOA2` ("Drender Cloud Bridge Agent" — notebook JSON) |
| `docs/legacy/Gemini_Export_2026-10-13.md` | Drive doc `1DwKB9zPJuhT2decJJ6CPDlcgtvc_2DqeMc9p2t211-A` |
| `docs/legacy/Defs.md` | Drive doc `1tNIuKJc_dskdJ0NJr2H3IyVAo_USWThCcvBUmrePTq8` (chronnOS folder) |
| `docs/legacy/SML_ScriptingProcess.md` | Drive doc `1GgGsMWCdChpIxADkAV1bgp9RA1PcLgxePFsrkTex9-s` |
| `docs/legacy/colab_transcript_2026-08-13.md` | Drive doc `1qocQegsG7hHXvyC92Wsp7ZswaUPZNJre-REySEVv4v8` |
| `docs/legacy/auto_adapt_debug.log` | Drive file `19DUIPSHBWeQndXg9vavM6kyTJYORlXSP` |
| `docs/legacy/Works_Cited.md` | Drive file `1HDGOirSSHHnfPJsLLalZBxH94e1iX8PN` |
| `docs/legacy/A0M_Config_Backup_README.md` | Drive file `16gSHaH2RqfCyk5VftpXvUQPfJg5kgK7h` |
| `docs/compliance/Chronos_Audit_Blueprint_A0M_Congressional_Proposal.md` | Drive doc `1a7abbpqPAi7AXJ6f9f1np7EwdZRhRDMBmdouTYEv6KE` |
| `docs/compliance/Service_Provider_Network_Payment_Compliance_Policy.md` | Drive file `1ynVvMV7p8XfZA0-G8Jpe-fNhyTaHzqNQ` (doc copy not imported) |
| `docs/legal/Enterprise_Master_Services_and_License_Agreement.pdf` | Drive file `1sN0ZQTITI4l7-pk-66qevSbLL2LktZLT` (dup `1Xd_LMeN8BJDDZZxXSV53b4RMo0O9wG-X`; zip-only, not in git) |

## Binaries & data (Drive → assets/, zip-only)

| Repo path | Origin | Notes |
|---|---|---|
| `assets/google_chronos_cloud_database.db` | Drive file `1lFPHD8aokz-0GWdipYQq5RDnJl8KcLQK` | SQLite 3 seed DB (12 KB) |
| `assets/binaries/a0mbtc` | Drive file `1YfGUqLTeP2CBiK7ZOE87gp9G27N7R3T7` | ELF x86-64 |
| `assets/binaries/a0mbtc-cli` | Drive file `1r3_ht6gcOq6yKdzCAGXCQU31Oyy7Vt3T` | ELF x86-64 |
| `assets/binaries/a0mbtc-tx` | Drive file `1xirGtydSCZr09JP1gql8WY0SmZV9DQ9C` | ELF x86-64 |
| `assets/binaries/a0mbtc-util` | Drive file `1A8ObOL9hXDQ74bpZCYUMRTulZPWGIXsB` | ELF x86-64 |
| `assets/binaries/a0mbtc-wallet` | Drive file `1uVF8aUKVrIHXkQORxJM3gke3Lhlb_fSU` | ELF x86-64 |

## GitHub import (→ vendor/)

| Repo path | Origin |
|---|---|
| `vendor/matthewjoshuagallegos30/` | github.com/MaTtYmAdNeSs/matthewjoshuagallegos30 @ `ff87010` — chronnosai_a0m package, `drender_system_build.py`, `app.py`, `Dockerfile`, `psutil_wheel_termux.sh`, `build_wheel.sh`, `CHRONNOSAI_NEXTGEN_GAMING_FOR_TV.ipynb` (1.7 MB) |
| `vendor/legacy-enterprise-a0ml/` | github.com/MaTtYmAdNeSs/Legacy-enterprise-a0ml — **empty** at import time (pinned in manifest.xml) |

## Not imported (documented instead)

| Asset | Reason |
|---|---|
| `com.android.google.example.app=A0M_Chronos_Hub+1.0.0+4+736770a3.apk` (15.8 MB, Drive `1wf4fuxcniQ4J-eHss2JS3Mu37DvW6YlA`, dup `1oUs1MF_e5OGuPjBTORJoNbZqEbpOZhgJ`) | exceeds the 8 MB import limit; new APKs are generated by `app/` + CI |
| `.env` (Drive `1fywSmIQyhJz49uCb-dvtI3-JHKvcst0-TPS_6SpEteM`) | secrets — sanitized per owner's choice; keys preserved in `.env.example` |
| gerrit manifest-format reference doc (`1LJ87OvjLIbcnTKghO3bQTNO_pQetD-rid_DXpZIPOvA`) | upstream documentation copy; `manifest.xml` written per that spec |
