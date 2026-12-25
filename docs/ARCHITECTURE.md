# A0M-Chronos-Kernel — Architecture

## 1. Layer diagram

```
┌──────────────────────────────────────────────────────────────────────────────┐
│  APP LAYER (Kotlin + Compose, compileSdk 36 / minSdk 31)                     │
│                                                                              │
│  ArcadeHomeScreen (1980s arcade UI, 4K) ── cartridges:                       │
│    [CHRONOS ENGINE] [A0M WALLET] [EXO.DRM] [LTE WIRELESS] [CLOUD] [EMU]     │
│          │                    │                    │                         │
│   ChronosBridge        WalletPanel          ArcadeDrmPlayer                 │
│   (TCP 127.0.0.1:7700,  (engine REST)       "androidExoplayer.DRM"          │
│    X-Drender-Key)                            Media3 + Widevine/ClearKey      │
│          │                                        │                         │
│   CloudConnectors (Xbox / PlayStation / Google Drive–Google One)             │
│   DeviceProfile A0M_DUAL_1024 (dual 1024-cluster branding, ultra 4K HD)      │
└───────────────┬──────────────────────────────────────────────────────────────┘
                │ loopback bridge / local storage bridge
┌───────────────▼──────────────────────────────────────────────────────────────┐
│  TERMUX SERVICE LAYER (on-device GNU/Linux userland)                         │
│                                                                              │
│  a0m-kernel.sh ── bootscript.sh → ~/.termux/boot (Termux:Boot autostart)     │
│      │  lock_android_core.sh / lock_server_core.sh / kill_switch_linux.sh    │
│      ▼                                                                       │
│  Chronos microkernel (FastAPI)                                               │
│    engine/chronos_engine.py  — Dynamic IP microkernel, settlement pipeline   │
│    engine/__main__.py        — compliance kernel →                           │
│          google_chronos_cloud_database.legacy_enterprise_a0m_compliance_report│
│    engine/core/* + engine/services/* shims → engine/main.py (Astra network)  │
│    engine/chronos_thought_stream.py — route/drive thought tracking           │
│      │                                                                       │
│  wallet/ — wallet_router, data_vault (1024 B = 1 Compute Data Token),        │
│            compliance_vault, crypto_monetizer                                │
│  network/ — A0M.LTEUSA.NETWORK_CONFIG.android, apn-config.xml,               │
│             androidwireless_network_main.xml (MVNO GID A0M1)                 │
└───────────────┬──────────────────────────────────────────────────────────────┘
                │ cloud events (Pub/Sub) + Terraform-provisioned services
┌───────────────▼──────────────────────────────────────────────────────────────┐
│  CLOUD LAYER (GCP via infra/terraform)                                       │
│                                                                              │
│  google_compute_network "androidwireless"  (+ subnet androidwireless-<reg>)  │
│  google_firestore_database "google-chronos-cloud-database"                   │
│     (= Google_Chronos_Cloud_Database — compliance + settlement ledger)       │
│  KMS ring "ai-cryptographic-ring" / key "symbionumeric-master-key" (90d rot) │
│  Cloud SQL "ai-ledger-db" (Postgres 15, private IP) — legacy secure core     │
│  GKE Autopilot "ai-runtime-cluster" — legacy secure core                     │
│  GCS: a0m-chronos-artifacts bucket (+ legacy HIPAA vault)                    │
└──────────────────────────────────────────────────────────────────────────────┘
```

## 2. Boot sequence (device)

1. **Android boot** → Termux:Boot fires `~/.termux/boot/start_a0m_pipeline.sh`
   (generated from `termux/bootscript.sh`, per the original pipeline pattern).
2. `install.sh` has already seeded `$HOME/.a0m/{core,ledger,config}` — the
   Termux-safe mirror of `/var/lib/chronos` + `/opt/chronos` from
   `config/system_seed.json`.
3. `a0m-kernel.sh start` exports env (`.env`), runs the kill-switch guard, starts
   the microkernel (`uvicorn` on `CHRONOS_PORT`, default 7700 loopback) and the
   thought stream.
4. The app's `ChronosBridge` connects to `127.0.0.1:7700` with header
   `X-Drender-Key` (must start with `a0m_`, matching the engine's compliance check)
   and renders live engine status on the arcade home screen.

## 3. androidExoplayer.DRM subsystem

- Implemented with AndroidX **Media3 / ExoPlayer** (`media3-exoplayer`,
  `media3-exoplayer-drm`, `media3-ui`).
- `ArcadeDrmPlayer` builds `MediaItem`s with `DrmConfiguration` for Widevine
  (offline + streaming) and ClearKey (test/FOSS streams).
- The name `androidExoplayer.DRM` refers to the profile in
  `config/device_profile.json`: the **A0M_DUAL_1024** device family (dual 1024
  compute-cluster branding, ultra 4K HD `3840x2160` panels, RAM/ROM "drive" pairs)
  drives buffer sizes and 4K surface negotiation.
- `ChronosMediaService` keeps playback alive as a foreground service
  (`foregroundServiceType="mediaPlayback"`).

## 4. Cloud connectors

`CloudConnectors.kt` defines one interface and three adapters configured by
`app/app/src/main/assets/cloud_connectors.json`:

- **XboxConnector** — Xbox Live presence/profile REST endpoints (placeholder keys).
- **PlayStationConnector** — PSN profile endpoints (placeholder keys).
- **GoogleDriveConnector** — Drive API v3 file listing/upload for the Google One /
  Drive cloud bridge that syncs the Chronos database seed
  (`assets/google_chronos_cloud_database.db`).

All three are config-driven; no SDKs (and no Meta SDKs) are required.

## 5. Settlement & wallet chain

`engine/main.py` exposes the Astra-powered tokenization network. Its imports are
satisfied by shims `engine/core/*` and `engine/services/*`, which map onto the
original modules now living under `engine/` and `wallet/`:

| Original import (main.py) | Merged location |
|---|---|
| `core.neural_codec.SymbionumericCodec` | `engine/neural_codec.py` |
| `core.compliance_vault.ComplianceVault` | `wallet/compliance_vault.py` |
| `core.data_vault.BigDataTokenizationEngine` | `wallet/data_vault.py` |
| `services.wallet_router.AstraWalletRouter` | `wallet/wallet_router.py` (`WalletPayoutRouter` aliased) |

Payout channels: CHIME, CASHAPP, APPLEPAY, GOOGLEWALLET (see
`wallet/wallet_router.py`). Exchange settlement flows through `chronos_engine.py`.

## 6. Manifest / multiproject

`manifest.xml` is an AOSP-style `repo` manifest pinning this kernel plus
`vendor/matthewjoshuagallegos30` and the private `Legacy-enterprise-a0ml`
compliance repo (referenced by `engine/__main__.py`'s compliance target).
