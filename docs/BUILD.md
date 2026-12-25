# Build & Install Guide

## A. Android installation package (APK)

Requirements: JDK 17, Android SDK 36, Gradle 8.9+ (the repo ships
`gradle-wrapper.properties` but not the wrapper jar — run `gradle wrapper` once,
or let CI do it).

```bash
cd app
gradle wrapper --gradle-version 8.9
./gradlew :app:assembleDebug        # debug installation package
./gradlew :app:assembleRelease      # release installation package (unsigned)
```

Outputs: `app/app/build/outputs/apk/{debug,release}/`.

Continuous builds: push to GitHub — `.github/workflows/build-apk.yml` runs
`assembleDebug` + `assembleRelease` and uploads both APKs as workflow artifacts
("installation packages generated" per project policy). Signing: provide
`A0M_KEYSTORE_BASE64` + passphrase secrets in the repo to sign releases with the
`a0m_wireless_key` alias family.

Install on device (Android 12+ / API 31+):

```bash
adb install -r app/app/build/outputs/apk/debug/app-debug.apk
```

## B. Termux on-device kernel

```bash
pkg update && pkg install git python python-pip termux-api tsu
pip install fastapi uvicorn pydantic ccxt
# optional, for engine/worker.py:
pip install google-cloud-pubsub google-cloud-storage

git clone https://github.com/MaTtYmAdNeSs/A0M-Chronos-Kernel.git
cd A0M-Chronos-Kernel/termux
chmod +x install.sh a0m-kernel.sh bootscript.sh
cp ../.env.example ../.env && nano ../.env   # fill in real values
./install.sh                                  # seeds ~/.a0m, registers Termux:Boot
./a0m-kernel.sh start                         # or stop / status / killswitch
```

The engine listens on `CHRONOS_PORT` (default **7700** on loopback so the app
bridge can reach it; set 443 for the external profile from `chronos_engine.py`).

## C. Cloud layer (Terraform)

```bash
cd infra/terraform
cp terraform.tfvars.example terraform.tfvars   # set project_id, region
terraform init
terraform plan  -var project_id=your-gcp-project-id
terraform apply -var project_id=your-gcp-project-id
```

Creates/uses: `androidwireless` VPC + subnet + firewall, Firestore
`google-chronos-cloud-database`, KMS ring, Cloud SQL `ai-ledger-db`, GKE
Autopilot cluster, GCS buckets. KMS key has `prevent_destroy` (kept from your
legacy HCL).

## D. repo(1) multiproject sync

```bash
mkdir a0m-tree && cd a0m-tree
repo init -u https://github.com/MaTtYmAdNeSs/A0M-Chronos-Kernel.git -m manifest.xml
repo sync
```
