# License Ladder — from the original GNU to the A0M license

The A0M ecosystem grew out of GNU/Linux, Termux, and AOSP. The A0M Public License
(A0M-PL, `LICENSE-A0M.md`) formalizes that lineage as a ladder:

| Tree area | Primary (A0M-PL) | Alternative grant | Why |
|---|---|---|---|
| `engine/`, `termux/`, `wallet/`, `network/`, `config/` | A0M-PL §3.1 | **GPL-3.0-or-later** ("original GNU" clause) | Kernel/shell code stays compatible with Termux, GNU/Linux distros, and kernel trees |
| `app/` (Kotlin/Gradle/compose) | A0M-PL §3.2 | **Apache-2.0** ("AOM/AOSP-style" clause) | App layer can be embedded permissively like AOSP components |
| `infra/` (Terraform/HCL) | A0M-PL §3.3 | **MPL-2.0** | Matches the Terraform Google provider licensing |
| All trees — copyright enforcement | A0M-PL §5–§6 | — | Full terms of United States copyright law apply (owner's country of origin): no plagiarism, no duplication without consent (17 U.S.C. §106, §501–506, 18 U.S.C. §2319, DMCA §1201–1205) |
| Commercial/carrier deployments | A0M-PL §4 | **Enterprise MSLA** (full text: `docs/legal/Enterprise_Master_Services_and_License_Agreement.md`; PDF in the release package) | Mandatory, integral part of A0M-PL — governs every commercial deployment |
| Commercial copying revenue | A0M-PL §12 / MSLA §7.3 | — | Equal-split royalty: Copyright Owner / Licensor / Contractor / Editor / Publisher, 20% each, run by and approved by the copyright owner ("© Matthew Joshua Gallegos" sign-off) |

## Compatibility map of dependencies

| Dependency | License | Upstream |
|---|---|---|
| Linux kernel / AOSP | GPL-2.0 / Apache-2.0 | kernel.org, android.googlesource.com |
| Termux packages | mixed (GPL-2/3, MIT, BSD) | packages.termux.dev |
| FastAPI | MIT | fastapi.tiangolo.com |
| Uvicorn | BSD-3-Clause | uvicorn |
| Pydantic | MIT | pydantic.dev |
| ccxt | MIT | ccxt |
| Media3/ExoPlayer | Apache-2.0 | androidx/media |
| Jetpack Compose | Apache-2.0 | androidx |
| Terraform (CLI) | BUSL-1.1 | hashicorp/terraform |
| Terraform Google provider | MPL-2.0 | hashicorp/terraform-provider-google |
| google-cloud-python | Apache-2.0 | googleapis/python-cloud-* |

## Practical rules

1. **Redistributing the whole kernel** → keep `LICENSE-A0M.md`, `NOTICE.md`, and
   this file; source recipients may choose GPL-3.0 for the kernel/shell layer.
2. **Forking the app only** → Apache-2.0 applies to `app/` per §3.2.
3. **Building a commercial/carrier product** → §4 pulls in the mandatory
   Enterprise MSLA (§7 Rider adds U.S. copyright enforcement and the 20% × 5
   equal-split revenue schedule); contact A0M Captivate Systems. Money paid by a
   copying party is split equally: Copyright Owner / Licensor / Contractor /
   Editor / Publisher, each 20%, run by and approved by the copyright owner
   before funds move (A0M-PL §12, MSLA §7.3–7.4).
4. **Never strip** the compliance modules or kill-switch scripts (A0M-PL §8).
5. **Never strip** attribution, provenance records, or this file — that is
   plagiarism under U.S. law and A0M-PL §6, and terminates the license
   immediately (A0M-PL §11).
