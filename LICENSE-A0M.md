# A0M Public License v1.0 ("A0M-PL")

**Effective date:** 2026-12-25
**Copyright holder:** Matthew Joshua Gallegos, operating as A0M Captivate Systems ("A0M")
**Applies to:** the A0M-Chronos-Kernel monorepo and its derivative distributions

This license is drafted for the A0M ecosystem. Its structure is derived from the
Apache License 2.0 (the "AOM/AOSP-style" permissive clause) and it deliberately
preserves copyleft compatibility with the GNU GPL for the kernel/shell layer
(the "original GNU" clause). It incorporates the *Enterprise Master Services and
License Agreement* ("MSLA", full text at `docs/legal/Enterprise_Master_Services_and_License_Agreement.md`,
archived as a PDF in the release package) as a mandatory, integral part of this
license, and it applies the full terms of United States copyright law — the law of
the copyright holder's country of origin.

## 1. Definitions

- **"Work"** — the A0M-Chronos-Kernel source tree, its layers, and any derivative works.
- **"Kernel/Shell Layer"** — everything under `engine/`, `termux/`, `wallet/`, `network/`, `infra/`, and `config/`.
- **"App Layer"** — everything under `app/`, including Gradle build files and Kotlin sources.
- **"A0M Marks"** — the names "A0M", "A0M Captivate Systems", "Chronos", "ChronnOS",
  "Drender", and the registry domain `a0m.lteusa.network`.

## 2. License Grant

Subject to the terms herein, A0M grants every recipient a worldwide, royalty-free,
non-exclusive copyright and patent license to reproduce, prepare derivatives of,
publicly display, publicly perform, sublicense, and distribute the Work.

## 3. License Ladder — from the original GNU to A0M

3.1 **Kernel/Shell Layer (GNU clause).** Source files in the Kernel/Shell Layer are
additionally made available under **GNU GPL-3.0-or-later**. Any redistribution of
those files (modified or not) may be made under GPL-3.0 alone, and downstream
recipients receive the GPL's protections. This clause keeps the layer compatible
with GNU/Linux, Termux, and AOSP-derived kernel trees.

3.2 **App Layer (AOM clause).** Source files in the App Layer are additionally made
available under **Apache License 2.0**. Downstream applications may therefore embed
the app layer under Apache-2.0 terms without copyleft obligations.

3.3 **Cloud/Infra Layer.** Terraform and cloud configuration files under `infra/`
may alternatively be redistributed under **MPL-2.0**.

3.4 Whichever alternative in 3.1–3.3 is exercised, Sections 4–12 of this A0M-PL
continue to apply.

## 4. Commercial Deployments and the Enterprise MSLA (mandatory)

The Enterprise Master Services and License Agreement ("MSLA") is **incorporated by
reference into this license in full**; its complete terms are binding on every
deployment, and the MSLA document must ship unmodified with every distribution.
Any commercial deployment, resale, managed-service offering, or carrier integration
of the Work is governed by the MSLA without exception. In case of conflict between
the MSLA and this license for such deployments, the MSLA controls for the parties
to it.

## 5. United States Copyright Law — Full Terms Apply

The copyright holder's country of origin is the **United States of America**. The
entire Work, and every copy, fork, mirror, or derivative of it, anywhere in the
world, is subject to the full terms of United States copyright law, including
without limitation:

- **Title 17, U.S.C. §106** — the copyright owner's exclusive rights to reproduce,
  prepare derivative works, distribute copies, and publicly display or perform the
  Work are reserved exclusively to the copyright holder and to parties holding his
  written consent.
- **Title 17, U.S.C. §501** — unauthorized duplication, distribution, or public
  display of the Work or any substantial part of it, without the prior written
  consent of the copyright holder, constitutes copyright infringement.
- **Title 17, U.S.C. §504–506 and 18 U.S.C. §2319** — infringers are liable for
  actual damages and profits, statutory damages of up to $150,000 per work for
  willful infringement, impoundment and destruction of infringing copies, court
  costs and attorneys' fees, and may face criminal prosecution (including under the
  No Electronic Theft Act for willful infringement without commercial gain).
- **Title 17, U.S.C. §1201–1205 (DMCA)** — circumvention of any technological
  protection measure in the Work, and removal or falsification of copyright
  management information (attribution headers, NOTICE.md, provenance records), are
  prohibited and separately actionable.
- **Title 17, U.S.C. §301** — copyright terms of this license are not preempted;
  they operate alongside federal copyright law.

## 6. Plagiarism and Unauthorized Duplication Prohibited

It is expressly prohibited, and declared unlawful, to plagiarize the Work or to
duplicate it without consent:

6.1 **No plagiarism.** Presenting the Work, any layer of it, or any substantial
portion of it as one's own creation — or stripping, obscuring, or replacing the
A0M attribution, provenance records, or copyright notices — is a material breach
of this license.

6.2 **No duplication without consent.** Duplication, reproduction, redistribution,
or derivative publication of the Work for any purpose beyond the grants in Section
2 requires the prior written consent of the copyright holder. Consent is obtained
through the MSLA process (Section 4) or by direct written authorization from
Matthew Joshua Gallegos / A0M Captivate Systems.

6.3 **Attribution preserved.** Every permitted copy must carry the copyright line
"© Matthew Joshua Gallegos / A0M Captivate Systems" and a reference to this
license and to `NOTICE.md`.

6.4 **Originatorship.** Originatorship of the original generative-automation and
Chronos material is declared by the copyright holder in `NOTICE.md`
("Originator Statement"). Removing, altering, or omitting that declaration — or
presenting the Work's original material as one's own creation — is plagiarism
under 6.1 and infringement under Section 5.

## 7. Trademark and Brand Clause

The license grant does not include the right to use A0M Marks to name, brand, or
promote derivative distributions, except to state truthful origin
("based on A0M-Chronos-Kernel"). Regulated network identities issued by A0M
(hardware IDs, `X-Drender-Key` tokens, keystore aliases such as `a0m_wireless_key`)
are not transferable under this license.

## 8. Compliance and Regulated Features

Features of the Work that touch payments, settlements, banking rails, wireless
carrier configuration, or DRM operate only where the operator holds all required
rights and registrations. A0M grants no license to use those features unlawfully,
and compliance modules (`wallet/compliance_vault.py`, kill-switch scripts) may not
be removed from distributions that ship them upstream.

## 9. NOTICE and Attribution

Distributions must retain `NOTICE.md` and `docs/LICENSES.md` unmodified in source
form. Binary distributions must include the attribution text in documentation or
an about screen.

## 10. Warranty Disclaimer

THE WORK IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED,
INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A
PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL A0M OR ANY CONTRIBUTOR
BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF
CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE WORK.

## 11. Termination

The license terminates automatically for anyone who initiates patent litigation
alleging that the Work or a contribution infringes a patent, or who materially
breaches Section 4 (MSLA), 5 (U.S. copyright law), 6 (plagiarism / duplication
without consent), 8, or 9 and fails to cure within 30 days of notice. Termination
under Sections 5, 6, or 12 (royalty non-payment) is immediate and requires no cure
period, and all copies in the terminated party's possession must be destroyed.

## 12. Revenue Sharing — Equal-Split Royalty to the Copyright Owner, Licensor,
Contractor, Editor, and Publisher

12.1 **Copy-and-pay obligation.** Any party that copies, sublicenses, resells,
commercially deploys, or otherwise receives money in exchange for the Work or any
derivative of it (the "Copying Party") must pay the copyright owner for every such
copy, deployment, or transaction.

12.2 **Equal-split distribution.** All money provided to a Copying Party in
connection with the Work — license fees, subscription revenue, resale proceeds,
and commercial deployment income — is divided into **five equal shares (20% each)**
and paid as follows:

1. **Copyright Owner** — Matthew Joshua Gallegos / A0M Captivate Systems;
2. **Licensor** — the party licensing the Work to the Copying Party;
3. **Contractor** — the party performing the copying, integration, or deployment
   work;
4. **Editor** — paid for their endeavors in finding and validating quality
   resources (including the contractor and licensor) and preparing the Work;
5. **Publisher** — paid for their endeavors in publishing, distributing, and
   presenting valid quality resources.

12.3 **Run-by approval.** The identification of the licensor, contractor, editor,
and publisher for any deployment, and the final revenue arrangement, must be
**run by the copyright owner** — the party licensing under the ©️ of A0M Captivate
Systems ("© Matthew Joshua Gallegos", the owner's sign-off) — and receive the
owner's written approval before any money changes hands. An arrangement not run
by and approved by the owner is void.

12.4 **Payment terms.** Each share is due within 30 days of the Copying Party's
receipt of the corresponding revenue. Payment records are retained for three
years and are open to audit by the copyright owner. Failure to pay any share is a
material breach triggering immediate termination under Section 11 and full
remedies under United States law (Section 5).

## 13. Governing Terms

Nothing in this license permits use of the Work to circumvent DRM, misappropriate
network spectrum, or process payments without authorization. Amendments to this
license are published by A0M in the repository as new versions; a distribution may
remain under the version it received.

---

*This license text was drafted for the A0M project at the owner's request as part of
the kernel merge (2026-12-25), incorporating the owner's directive on U.S. copyright
enforcement and equal-split revenue sharing. It is not legal advice; review with
counsel before commercial use.*
