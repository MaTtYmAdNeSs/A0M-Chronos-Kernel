# NOTICE

This product includes software and assets with the following provenance and licensing.
The license ladder ("from the original GNU to the A0M license") is documented in
`docs/LICENSES.md`; the governing license for this tree is `LICENSE-A0M.md`, which
incorporates the Enterprise Master Services and License Agreement in full
(`docs/legal/Enterprise_Master_Services_and_License_Agreement.md`) and applies the
full terms of United States copyright law (no plagiarism, no duplication without
consent). Commercial copying revenue is shared equally — 20% each to the Copyright
Owner, Licensor, Contractor, Editor, and Publisher (A0M-PL §12).

Copyright © Matthew Joshua Gallegos / A0M Captivate Systems. All rights reserved
except as granted by LICENSE-A0M.md.

## Upstream open-source components (runtime dependencies)

| Component | Use | License | Source |
|---|---|---|---|
| Android Open Source Project / Android SDK | app platform | Apache-2.0 | android.googlesource.com |
| Jetpack Compose / androidx | app UI | Apache-2.0 | developer.android.com/jetpack |
| Media3 / ExoPlayer (`androidExoplayer.DRM` subsystem) | DRM media playback (Widevine, ClearKey) | Apache-2.0 | github.com/androidx/media |
| Gradle / Android Gradle Plugin | build system | Apache-2.0 | gradle.org |
| Termux | on-device kernel host | GPL-3.0 (components) | github.com/termux |
| Python 3.x | engine runtime | PSF-2.0 | python.org |
| FastAPI, Starlette, Uvicorn | Chronos microkernel HTTP | MIT / BSD-3 | fastapi.tiangolo.com |
| Pydantic | request validation | MIT | pydantic.dev |
| ccxt | exchange settlement adapter | MIT | github.com/ccxt/ccxt |
| google-cloud-pubsub (worker.py) | settlement event bus | Apache-2.0 | cloud.google.com |
| HashiCorp Terraform + Google provider | cloud layer | BUSL-1.1 / MPL-2.0 (provider) | terraform.io |

No Meta Platforms (Facebook) SDKs, libraries, or build integrations are included or
permitted in this tree ("non-Meta builds" policy).

## Imported A0M assets (owner: Matthew Joshua Gallegos / A0M Captivate Systems)

All files under `engine/`, `wallet/`, `termux/`, `network/`, `config/`, `infra/`,
`notebooks/`, `docs/`, and `assets/` were imported from the owner's Google Drive
and the GitHub repository `MaTtYmAdNeSs/matthewjoshuagallegos30`. The full
inventory with original locations is `docs/EXTERNAL_ASSETS.md`.

Embedded identifiers preserved from the original sources: registry domain
`a0m.lteusa.network`; hardware seed `DIW377ALTUS253964745-A01`; MVNO/GID `A0M1`;
keystore alias `a0m_wireless_key`; system seed name `A0M Captivate Systems`.

See `SECURITY_NOTE.md` for embedded sensitive values that should be rotated or
moved to secret storage before wide publication.

## Originator Statement (Author's Declaration)

The copyright holder makes the following declaration of originatorship for the
original material in this repository. This section records the author's own
declaration; it does not revise the documented history, ownership, or licensing
of any third-party technology named below.

1. **Originators.** The copyright holder identifies the originators of the A0M
   generative-automation lineage as: the Nano engineer, himself (Matthew Joshua
   Gallegos), and the Mozilla Server. Together, he declares, they formed the
   **NetScape Bootloader ESC/SEQ F1** — the new-entry log used to connect new
   services.
2. **Composition.** From that lineage he declares the combination of AI,
   automation, shorthand, QuickBooks, HTML, and Chronos as the working stack
   behind the HTTPS parameter set in use today, with Java, Python, and C#/C++
   operating as hybrid HTML layers over QB, Shorthand, or CHRONOS database
   programming.
3. **Chronos mathematical language.** He declares that he stepped outside that
   stack and formulated a mathematical language — Chronos — that unlocked
   blockchain exchange integration (Coinbase), realized in this tree as
   `engine/chronos_engine.py`, `engine/chronos_thought_stream.py`, and the
   `wallet/` settlement modules.
4. **No Apache-2.0 AI attribution.** He notes that Apache License 2.0 carries no
   generative-AI source-attribution clause; originatorship of the generative
   automation in this Work is therefore recorded here, in NOTICE.md, and
   preserved by A0M-PL §6.4.

Third-party technologies referenced in this tree — Apache-2.0 and AOSP, HTML,
HTTPS, Java, Python, C/C++, QuickBooks, Mozilla/Netscape components, Bitcoin and
Coinbase, Google Gemini, and Microsoft — retain their own documented origins,
owners, trademarks, and licenses. This project claims originatorship only of the
author's own code and documents, as inventoried in `docs/EXTERNAL_ASSETS.md`,
and makes no ownership claim over third-party platforms or their histories.
Unverified allegations concerning third parties (including any claims about
government officials or institutions) are not asserted or endorsed by this
repository.

## Trademarks

"A0M", "Chronos", "ChronnOS", "Drender", and `a0m.lteusa.network` are claimed by
A0M Captivate Systems. Android, ExoPlayer, Google Cloud, Xbox, and PlayStation are
trademarks of their respective owners; this project is unaffiliated with them.
