# A0M-Chronos-Kernel

**One full-service Android programming kernel** — the unified merge of the A0M / ChronnOS / Drender ecosystem that was previously scattered across Google Drive, Colab, and GitHub.

Version 5.3.0-kernel · Seed name **A0M Captivate Systems** · Registry **a0m.lteusa.network** · Hardware profile **A0M_DUAL_1024** · Mark **√π∆||0•** ([title page](TITLE-PAGE.md))

---

## What this kernel is

Three layers, one tree, one license ladder that runs **from the original GNU to the A0M license**:

| Layer | Path | What it does | License |
|---|---|---|---|
| **App layer** | `app/` | Kotlin/Compose Android app — 1980s-arcade launcher home screen (NES/Sega/Atari feel, built for ultra 4K HD displays), the `androidExoplayer.DRM` media subsystem (Media3 ExoPlayer + Widevine/ClearKey), cloud connectors (Xbox, PlayStation, Google Drive / Google One), and the `ChronosBridge` that talks to the on-device engine. No Meta SDKs, no Meta builds. | A0M-PL (Apache-2.0 compatible) |
| **Termux service layer** | `termux/`, `engine/`, `wallet/`, `network/`, `config/` | The on-device kernel proper: boot scripts, lock/kill-switch scripts, the Chronos FastAPI microkernel (`chronos_engine.py`, `__main__.py`), the Astra settlement/wallet chain, and the network configs (`A0M.LTEUSA.NETWORK_CONFIG.android`, `androidwireless`). | A0M-PL (GPL-3.0 compatible kernel/shell clause) |
| **Cloud layer** | `infra/terraform/` | Terraform for the `androidwireless` VPC, the `Google_Chronos_Cloud_Database` (Firestore Native), KMS ring `ai-cryptographic-ring`, GCS artifact vault, and the preserved legacy secure-core (Cloud SQL `ai-ledger-db`, GKE Autopilot). | A0M-PL (MPL-compatible infra clause) |

## Quick start

### 1. Android installation package (APK)

```bash
cd app
gradle wrapper            # first time only (Gradle 8.9+)
./gradlew assembleDebug   # app/build/outputs/apk/debug/*.apk
```

Or push to GitHub and let `.github/workflows/build-apk.yml` generate the
installation packages automatically as release artifacts.

### 2. Termux on-device kernel

```bash
pkg install git python python-pip termux-api
pip install fastapi uvicorn pydantic ccxt
git clone https://github.com/MaTtYmAdNeSs/A0M-Chronos-Kernel.git
cd A0M-Chronos-Kernel/termux
chmod +x install.sh a0m-kernel.sh
./install.sh          # seeds ~/.a0m tree, registers Termux:Boot autostart
./a0m-kernel.sh start # boots the Chronos microkernel on the bridge port
```

### 3. Cloud (Terraform)

```bash
cd infra/terraform
terraform init
terraform apply -var project_id=YOUR_GCP_PROJECT_ID
```

## Repo map

```
A0M-Chronos-Kernel/
├── app/                    Gradle Android app (arcade launcher + androidExoplayer.DRM)
├── engine/                 Chronos microkernel + thought stream + codecs (+ core/ services/ shims)
├── wallet/                 Astra wallet chain (wallet_router, data_vault, compliance_vault, crypto_monetizer)
├── termux/                 boot/install/lock/kill-switch scripts + Drender execution docs
├── network/                LTE/6G/7G/SVE configs, APN XML, androidwireless DSL
├── config/                 build-manifest, system_seed, route_drive_manifest, device_profile
├── infra/                  Terraform (androidwireless + Google_Chronos_Cloud_Database) + legacy GCS config
├── notebooks/              Colab kernels (chronos engine, debugger daemon)
├── docs/                   architecture, build, license ladder, external asset inventory, legal
├── vendor/matthewjoshuagallegos30/   pinned import of the origin repo
├── assets/                 google_chronos_cloud_database.db seed + a0mbtc ELF toolchain (zip-only)
└── manifest.xml            AOSP-style repo manifest tying everything together
```

## Provenance

Every imported file is cataloged in [`docs/EXTERNAL_ASSETS.md`](docs/EXTERNAL_ASSETS.md)
with its original Drive/GitHub location. Nothing was invented; duplicate Drive
copies were de-duplicated and recorded. Read [`SECURITY_NOTE.md`](SECURITY_NOTE.md)
before publishing outside your control.

## License

The whole tree ships under the **A0M Public License v1.0 (A0M-PL)** — see
[LICENSE-A0M.md](LICENSE-A0M.md). The license ladder is explained in
[docs/LICENSES.md](docs/LICENSES.md): kernel/shell code remains GPL-3.0
compatible (the original GNU clause), the app layer is Apache-2.0 compatible
(the AOM/AOSP-style clause), and the Enterprise Master Services and License
Agreement (`docs/legal/`) governs commercial deployments.
