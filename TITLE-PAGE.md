<div align="center">

# √π∆||0•

**A0M — Chronos Kernel · Title Page**

</div>

---

## Edition

| Field | Value |
|---|---|
| Work | A0M-Chronos-Kernel — one full-service Android programming kernel |
| Version | 5.3.0-kernel |
| Seed name | A0M Captivate Systems |
| Registry | `a0m.lteusa.network` |
| Hardware profile | `A0M_DUAL_1024` |
| Platform targets | Android minSdk 31 (Android 12) → targetSdk 36 (Android 16) |
| Mark (logo) | **√π∆||0•** |

## The A0M mark

The A0M logo is the glyph sequence **√π∆||0•**. "A0M", "Chronos", "ChronnOS",
"Drender", and the registry domain `a0m.lteusa.network` are claimed by
A0M Captivate Systems — see the Trademarks section of [NOTICE.md](NOTICE.md).
Android, ExoPlayer, Google Cloud, Xbox, and PlayStation are trademarks of their
respective owners; this project is unaffiliated with them.

## The tree at a glance

| Layer | Path | Role |
|---|---|---|
| App layer | `app/` | Kotlin/Compose arcade launcher, `androidExoplayer.DRM` (Media3 + Widevine/ClearKey), cloud connectors, `ChronosBridge` |
| Kernel layer | `engine/`, `termux/`, `wallet/`, `network/`, `config/` | Chronos FastAPI microkernel, boot/lock scripts, Astra settlement chain, carrier configs |
| Cloud layer | `infra/terraform/` | `androidwireless` VPC, `Google_Chronos_Cloud_Database`, KMS ring `ai-cryptographic-ring`, GCS artifact vault |
| Documentation | `docs/` | architecture, build, license ladder, external asset inventory, compliance, legal |
| Notebooks | `notebooks/` | Colab kernels — Chronos engine, debugger daemon |

The full per-directory map is in [README.md](README.md) ("Repo map"); provenance
for every imported file is [docs/EXTERNAL_ASSETS.md](docs/EXTERNAL_ASSETS.md).

## Front matter

| Document | Purpose |
|---|---|
| [README.md](README.md) | project overview, quick start, repo map |
| [LICENSE-A0M.md](LICENSE-A0M.md) | A0M Public License v1.0 (A0M-PL) — the governing license |
| [NOTICE.md](NOTICE.md) | provenance, upstream components, Originator Statement, trademarks |
| [SECURITY_NOTE.md](SECURITY_NOTE.md) | embedded sensitive values to rotate before wide publication |
| [docs/LICENSES.md](docs/LICENSES.md) | the license ladder — from the original GNU to the A0M license |
| [manifest.xml](manifest.xml) | AOSP-style repo manifest tying the tree together |

---

Copyright © Matthew Joshua Gallegos / A0M Captivate Systems. All rights reserved
except as granted by [LICENSE-A0M.md](LICENSE-A0M.md). Originatorship and the
equal revenue-sharing terms (20% each to the Copyright Owner, Licensor,
Contractor, Editor, and Publisher, A0M-PL §12) are recorded in
[NOTICE.md](NOTICE.md).
