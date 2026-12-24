---
industry: education
region: Global
updated: 2026-12-24
---

# Foundational repos — education

🔴 **`p941` (2026-11-23) — eleven licence fixtures on this shelf did not reproduce, and the reason was one line of shell, not one bad row.** A corpus-wide sweep adjudicated **275** published `(slug, bytes, sha256₁₂)` triples across the six non-append-only files against each repository's **own served bytes**: **248 reproduced exactly, 26 reproduced only after stripping trailing newlines, 1 was the sweep's own false positive.** This file held **11 of the 26** — the largest share alongside `verticals/solutions.md` — and all are corrected here. 🟢 **No licence verdict moves**: every grant's operative text is byte-identical, and what was broken was independent reproducibility. 🔵 **`p940` corrected 14 such fixtures in `agents/top.md` and read the class as closed; its population was one file.** 🔴 **A twelfth defect on this shelf had no hash to betray it:** `digitalcredentials/learner-credential-wallet` published its grant as **1,091 B**, which is the *stripped* length — the file serves **1,092 B**, as `evidence/promotion-backlog-grants.2026-10-25-p435.tsv` recorded correctly at the time. **Corrected.** The lesson is that a cell publishing bytes without a digest is not safer, merely unfalsifiable. 🟢 **Two rows this sweep flagged turned out to prove the shelf right, not wrong:** `OS4ED/openSIS-Classic`'s grant genuinely sits at **`master/docs/License.txt`** (no root licence file exists, and the tree carries 20+ *vendored dependency* grants), and `polm/unidic-lite` deliberately publishes **two** grants — MIT for the packaging code, **BSD © The UniDic Consortium** for the data you actually install. Both were already published with the correct paths; the probe ladder was what was wrong. See `agents/trending.md` `p941` and `compose/patterns.md` `P499`.


The substrate an education engagement is built on. All URLs and licences verified
2026-11-18 via `raw.githubusercontent.com`, with the `p918` re-measure of 21 anchor rows in
[this record](../evidence/shelf-remeasure.2026-11-19-p918.tsv) (see `agents/top.md` for method and limits).

🟢 **`p939` (2026-11-21) — address integrity re-confirmed across the whole base, and this shelf holds.** 670 distinct real `github.com` addresses across the six live content files were re-resolved by `git ls-remote`: **670 live, zero dead.** The only two non-resolving strings this base's scanner reports are **`OWNER/REPO`** (a prose `curl` example) and **`search/repositories`** (an API path) — neither is a repository address. 🟢 **Zero placeholder rows anywhere: 1,228 header-shaped table lines were checked and 1,228 of 1,228 are followed by a separator row**, so every header-looking line in this file is a real header and none has been compiled as an entity. 🟡 **Two `Apache-2.0` LMS candidates are declared open rather than added** — `OpenOlat` and `Edonis` were both named as `Apache-2.0` by this pass's vertical leg, but **neither grant was byte-read and neither slug was resolved here**, so no row is written for them. If either is a genuine `Apache-2.0` LMS with a real installed base it would be the first permissive anchor this base has found in months — see `repos/trending.md` **`939-R3`** for the leg to run, and **`939-R2`** for why a badge on a listicle is not evidence.

🔴 **`p924` — the instrument that fills the licence column was audited against 37 canonical licence
texts, and the column has one measured residue.** Run through a primary legal-text channel this base
did not have yesterday (`spdx/license-list-data` on `raw.githubusercontent.com`, 37/37 `200`), the
grant authority produced **seven defects**, of which exactly one has live blast radius here: **the
16 bare `BSD` cells in this file cannot be told apart from `BSD-4-Clause`.** Four were re-read
structurally this pass and **none is 4-clause** — so nothing here is GPL-incompatible through the
advertising clause — but two are **BSD-3** and two are **BSD-2**, and only BSD-3 carries the
non-endorsement term. 🔵 Sizes do not separate them (`java-cas-client` 1,522 B is 2-clause,
`django-lti-tool` 1,524 B is 3-clause): grade on the clause, not the byte count. The other six
defects — `AGPL-1.0`→`GPL`, `LGPL-2.0`→`GPL-2.0`, **Unlicense→`NONCOMMERCIAL-TERM`**,
`CC-BY-3.0`→`CC-UNSPECIFIED`, and `Artistic`/`Zlib` invisible — have **no** live cell in this file.
Account: `agents/trending.md` `924-F1`–`924-F7`, `924-F12`.

**Read the licence column before you promise anything.** Education's most important
platforms are copyleft: Open edX, Canvas and Moodle are AGPL-3.0/GPL-3.0. That is fine
for hosting and for plugins that stay separate, and it is a problem for a proprietary
derivative work. The permissive anchors — Artemis (MIT), Kolibri (MIT), Oppia
(Apache-2.0), OpenOLAT (Apache-2.0) — are the ones to reach for when a client needs to
keep the result closed. This distinction is the single most consequential fact in this
file.

🔴 **p899 corrected the single most dangerous row in this file, and the error was in the
direction that costs a client money.** `PrairieLearn/PrairieLearn` was published here as
**`MIT` · "Permissive and genuinely strong"**. It is **not MIT**: the Community Edition is
**AGPL-3.0**, and two directories — including **`apps/course-agent/`, which is the AI tier — are
proprietary Enterprise Edition requiring a paid subscription for production use**, with a clause
assigning your modifications to PrairieLearn, Inc. Both licence files were byte-read this pass.
**The correction is in the grading table below.** This is the third consecutive pass to find a
published grant wrong (`p897`: five of seven re-read rows; `p896`: `i-diario`), and the first to
find one wrong in a way that would survive review *because it looked permissive*.

🆕 **`p918` — the `p899` correction above had NOT fully landed, and the reason generalises.**
`gate-shelf-consistency` (run for the first time this pass — `918-R2`) found
`verticals/solutions.md` carrying **PrairieLearn twice, in two different tables**: the row `p899`
corrected, and a second row fifty lines below it still reading a bare **`MIT`**. 🔴 **A per-repo
licence probe cannot see this**, because both cells are about the same repository in the same file
and only one is wrong. The second row is corrected this pass. 🟢 **Operative rule: apply a licence
correction by ADDRESS, not by row — grep the whole delivery surface for the slug before declaring it
landed.** The byte-read this pass (`LICENSE@master`, 37,237 B, `sha256₁₂ 548cbfae567a`) confirms the
grading table below exactly: **MIT + AGPL-3.0**, plus the proprietary EE directories.

🔴 **`p918` also found a defect in this base's own grant authority, in the direction that kills a
build.** The first read of that same PrairieLearn payload reported a **`NONCOMMERCIAL-TERM`** family
that does not exist — the matcher was firing on stock **AGPL-3.0 section 6** text
(*"allowed only occasionally and noncommercially"*), which every GPL-3.0 and AGPL-3.0 payload
contains. It is fixed in `ingest/p913-grant-authority.sh` and controlled against three stock-AGPL
payloads. Full account: `agents/trending.md` `918-F1`.

🆕 **`p918` deliverability grading.** Counts in this KB are now graded before they are reported as
supply: a tier is **DELIVERABLE** only if its top member has **≥ 50 ★**, a **byte-read grant that is
not `NONE`**, and a **push within 180 days**; otherwise it is reported as **`PRESENT — NOT
DELIVERABLE`** with its measured size. The rule and the first application are in `repos/trending.md`
`918-R1`. 🟢 Its first consequence for this file: the **Brazilian national-curriculum cluster
passes** (`portabilis/i-educar` + `i-diario`, AGPL-3.0, 117 ★, pushed 2026-10-14), while the
general-purpose vernacular tutor fails in **both** LATAM and APAC.

🟢 **p899 also added five grading repos and opened an adaptive-learning section.** `Submitty`
(BSD-3-Clause, 807 ★, RPI) is the largest permissive grading **platform** in open source and was
absent from this file entirely; `otter-grader`, `webtech-network/autograder`,
`autograder-server` and `pawtograder/platform` complete the category; and **`CAHLR/pyBKT`
(MIT, UC Berkeley) gives this KB a learner-modelling primitive for the first time.** All six came
out of this KB's **own `logged-not-shelved` ledger and a description-filtered discovery leg** —
not from new search. See `repos/trending.md` p899.

**p894 restored four rows the 2026-11-18 rewrite had dropped** — `UniTime/unitime`,
`UniTime/cpsolver`, `GEOSOFT-GLOBAL/timetablely` and `agentscope-ai/OpenJudge` — each verified
in an earlier pass, re-measured today, and absent from this file until now. The method point is
in `repos/trending.md`: **diff a canonical table against the append-only history before
rewriting it**, because a verified finding that does not reach this file is not available to an
engagement.

## Public-sector education systems — permissive, added `p942`

🟢 **Every row below was byte-read this pass** (`git ls-remote --symref` for the branch, `raw.githubusercontent.com` for the grant) and files its licence at the **British spelling `LICENCE`**, which is why a `LICENSE`-only ladder reports them as having no grant. 🔴 **Read the caveat before using these:** these are **9–37 ★ service repositories**, not platforms and not communities. Their value is that they are *production* public-sector systems under **MIT**, so a studio may copy, modify and relicense them — which no LMS core in this file permits. Placed **EMEA (United Kingdom)**.

| Repo | Licence (byte-read) | Branch · path | Bytes · `sha256₁₂` | Role |
|---|---|---|---|---|
| https://github.com/DFE-Digital/apply-for-teacher-training | **MIT** — *"Copyright (c) Crown Copyright (Department for Education)"* | `main` · `LICENCE` | 1,094 · `1018ba112e86` | England's national teacher-training admissions service. **37 ★**, pushed `2026-11-23`. The reference implementation of a government-scale admissions workflow |
| https://github.com/DFE-Digital/get-information-about-schools | **MIT** (Crown Copyright) | `main` · `LICENCE` | 1,116 · `e18299fd1942` | The national schools/colleges reference register (GIAS). **9 ★**, pushed `2026-11-23`. Authoritative establishment data — the entity resolution layer an education agent needs |
| https://github.com/oaknational/oak-open-curriculum-ecosystem | **MIT** — *"Copyright (c) 2024-present Oak National Academy"* | `main` · `LICENCE` | 1,086 · `02c5a8e84229` | Oak National Academy's open curriculum ecosystem — the English national curriculum body. **9 ★**, pushed `2026-11-23` |
| https://github.com/DFE-Digital/claim-additional-payments-for-teaching | **MIT** — *"MIT License / Copyright (c) 2019 Crown Copyright (Department for Education)"* | `master` · `LICENCE` | 1,099 · `7d38b1b17881` | Teacher-retention payment claims — an eligibility-and-evidence workflow |
| https://github.com/DFE-Digital/teacher-training-entitlement | **MIT** — *"Copyright (c) 2018 Department for Education - Digital"* | `main` · `LICENCE` | 1,091 · `af7b3fcaafcb` | Training-entitlement calculation |
| https://github.com/DFE-Digital/accessing-childcare-entitlement-checker | **MIT** — *"The MIT License / Copyright (C) 2026 Crown Copyright (Department for Education)"* | `main` · `LICENCE` | 1,102 · `97952c3f6069` | Entitlement eligibility checker |
| https://github.com/uccser/cs-field-guide | **MIT** — *"Copyright (c) 2016-2022 University of Canterbury Computer Science Education Research Group"* | `develop` · `LICENCE` | 1,128 · `d19875cf3401` | University of Canterbury CS education resource. **APAC (New Zealand)** — note the non-`main` default branch |

🟢 **All seven grants above were read in full, not inferred from length.** The first draft of this section published four of them as *"MIT-length grant"* on byte count and digest alone; reading them cost four `curl` calls and was done before this pass committed, because publishing a measured row as a read one is the error class this base has spent four passes correcting.

🔴 **The holder string is not uniform even inside one department, which matters for the attribution notice in a deliverable.** MIT requires the copyright notice to be reproduced, and these five DfE repositories carry **three different** forms: `Crown Copyright (Department for Education)` (no year), `Copyright (c) 2019 Crown Copyright (Department for Education)`, and `Copyright (c) 2018 Department for Education - Digital` — plus two different titles, `MIT License` and `The MIT License`. 🔵 **A studio reusing several of these cannot write one attribution line for "the DfE estate"**; each repository's notice must be carried verbatim, per file of origin. That is a ten-minute task when scoped and an audit finding when not.

## LMS and platform cores

| Repo | Licence | Role |
|---|---|---|
| https://github.com/openedx/openedx-platform | AGPL-3.0 | Open edX LMS & Studio. The reference large-scale MOOC/LMS core — **8,242 ★, pushed 2026-11-17**. 🔴 **Slug corrected in p896**: this is the canonical name and `openedx/edx-platform` is a rename alias. The earlier note in this row said the opposite; it was produced by probing the `main` branch of a repo whose default branch is `master`. Both names serve byte-identical files on `raw.githubusercontent.com`, so raw cannot tell them apart — only the search channel can. |
| https://github.com/moodle/moodle | GPL-3.0 (no root `LICENSE`; verified in `COPYING.txt`) | The world's most-deployed LMS. Huge plugin surface, which is where AI work actually lands. |
| https://github.com/instructure/canvas-lms | AGPL-3.0 | Canvas. Dominant in North American higher ed; strong LTI and REST API. |
| https://github.com/ls1intum/Artemis | MIT | TU Munich's interactive learning platform with automated programming assessment. **The best permissive LMS core in education** — pair with `edutelligence`/`Pyris`. |
| https://github.com/learningequality/kolibri | MIT | Offline-first learning platform for low-connectivity deployments. Permissive, and the right core for rural LATAM, Africa and South Asia. |
| https://github.com/elimu-ai/webapp | MIT (`main/LICENSE`, byte-read 1,065 B) | **Restored p895, and the region corrected to EMEA.** Android content-and-app hosting platform for **early-grade literacy aimed at out-of-school children**; Sub-Saharan deployment (Tanzania/Kenya). **41 ★ but 67 forks** — a fork-heavy ratio that reads like deployment rather than stargazing — created 2016-01-02 and **pushed 2026-11-17**. **The only Africa-origin, permissively licensed education platform this KB has verified**, and the direct answer to the "nothing from Africa" gap in `agents/top.md`. It had been placed on this shelf by an earlier pass and was **deleted in the 2026-11-04 rewrite**; see `repos/trending.md` (p895). Pair with `appstore` (MIT, 29 ★) for **APK delivery with no app store and no network**. 🔴 **Do not carry over `elimu-ai/ml-authentication` (MIT, 16 ★): it is student login by on-device face recognition — biometric identification of children.** |
| https://github.com/oppia/oppia | Apache-2.0 | Interactive lesson platform with built-in pedagogy (explorations, misconception handling). |
| https://github.com/sakaiproject/sakai | ECL-2.0 | Sakai. Higher-ed LMS; ECL-2.0 is Apache-2.0 with an education-oriented patent clause. |
| https://github.com/chamilo/chamilo-lms | GPL-3.0 | Strong in LATAM and francophone deployments. |
| https://github.com/ILIAS-eLearning/ILIAS | GPL-3.0 | Long-standing German/EMEA LMS, heavy in regulated and public-sector training. |
| https://github.com/OpenOLAT/OpenOLAT | Apache-2.0 | Swiss-origin LMS. Permissive, enterprise-grade, under-used outside EMEA. |

## Interoperability and standards

The layer that decides whether your AI work can be sold twice. Build against these and the
same agent ships into Canvas, Moodle and Open edX.

| Repo | Licence | Role |
|---|---|---|
| https://github.com/Cvmcosta/ltijs | Apache-2.0 | LTI 1.3 / Advantage tool provider in Node. The standard way to expose an AI tool to any compliant LMS. |
| https://github.com/tsugiproject/tsugi | Apache-2.0 | PHP LTI framework from the author of the IMS LTI spec. |
| https://github.com/Ed-Fi-Alliance-OSS/Ed-Fi-ODS | Apache-2.0 | Ed-Fi operational data store — the K-12 data standard across most US states. Essential for any North American K-12 engagement. |
| https://github.com/1EdTech/openbadges-validator-core | Apache-2.0 | Open Badges validation; the credentialing/micro-credential layer, 61 ★. **Last push 2025-11-04 (379 days idle)** — the spec is stable, but expect to maintain this yourself. |
| https://github.com/Citolab/qti-components | GPL-3.0 | QTI 3 web components for assessment item rendering. Copyleft — keep it at arm's length in a proprietary build. |
| https://github.com/apereo/cas | Apache-2.0 | Central Authentication Service. The SSO incumbent in higher education. |
| https://github.com/Faixiang/Moodle-MCP | MIT | **Added p893.** Zero-dependency MCP server over the Moodle Web Service API — **read-only**. The MCP counterpart to LTI: where `ltijs` ships your tool *into* the LMS, this exposes the LMS *to* an agent. |
| https://github.com/G36maid/moodle-mcp | MIT | **Added p893.** Read-**write** Moodle MCP — courses, assignments, forums, grades, files-as-markdown. The graduation step from the read-only server above. |
| https://github.com/blend-ed/openedx-mcp | AGPL-3.0 | **Added p893.** Open edX staff/superuser admin as an MCP facade (Ulmo), native platform APIs only. Vendor-maintained, not a foundation project — see `agents/top.md`. |
| https://github.com/openedx/XBlock | Apache-2.0 | **Restored p896.** The Open edX component framework — 471 ★, pushed 2026-11-16. **This is the permissively licensed extension point of an AGPL platform**, and therefore the seam where a studio ships a learning component into Open edX without inheriting AGPL on its own code. Licence byte-read from `master/LICENSE.TXT` (uppercase `.TXT`, which this KB's 8-path probe missed). |
| https://github.com/openedx/xblock-sdk | Apache-2.0 | **Restored p896.** Workbench and worked example XBlocks — 69 ★, pushed 2026-11-16. The development harness for the row above: build and test a component without standing up a full Open edX. |
| https://github.com/instructure/common-cartridge-viewer | MIT | **Restored p896.** Instructure's own browser viewer for **IMS Common Cartridge** packages — 95 ★, pushed 2026-11-04. Content migration between LMSs runs through Common Cartridge; this is first-party, permissive and the fastest way to inspect what a client's export actually contains. |
| https://github.com/QFlowLearn/qti3 🔴 **(renamed — was `longsightgroup/qti3`, corrected `p912`)** | **MIT** — re-byte-read `p912` (`LICENSE@main`, 1,072 B · `00ed05b90bf8`); `p900` read `LICENSE.md@HEAD`, 1,071 B | **Added p900, out of this base's own ledger (logged 10×).** Renders **and scores** QTI 3 assessment items: TypeScript core, native Web Component player, React/Preact adapters, plus conversion tooling for older QTI. **Zero third-party runtime dependencies** in the core engine and CLI. 🔵 The permissive counterpart to `Citolab/qti-components` (GPL-3.0) one row above — **if a client needs a proprietary assessment player, this is the row.** 🔴 Not in the search index, so stars are unmeasurable (`900-G2`) |
| https://github.com/Ed-Fi-Alliance-OSS/Ed-Fi-Data-Standard | Apache-2.0 | **Added p900 (logged 12×).** The **data standard** itself — 47 ★, pushed 2026-11-18 — where the row above is its operational data store. Low stars, high institutional weight: this is the interoperability substrate US K-12 districts contract against |
| https://github.com/dmitry-viskov/pylti1.3 | MIT | **Added p900 (logged 12×).** LTI 1.3 Advantage tool in **Python** — the gap between `ltijs` (Node) and `tsugi` (PHP). 🟡 **138 ★ and last pushed 2024-08-18, 27 months idle.** Read it as a reference implementation to vendor, not an upstream to track. 🔴 **`p917`: this is no longer the only option and should no longer be the default one — `academic-innovation/django-lti` below was pushed 2026-11-17** |
| https://github.com/academic-innovation/django-lti | **MIT** — byte-read `p917` (`LICENSE@main`, 1,098 B) | 🟢 **Added `p917`, and it corrects this table's posture.** LTI Advantage for Django — 26 ★, **pushed 2026-11-17**. The *live* Python LTI 1.3 upstream whose absence made `pylti1.3`'s 27-month idleness look unavoidable. Logged in `repos/trending.md` and never shelved until now (`917-F3`) |
| https://github.com/ucfopen/cookiecutter-python-lti | **MIT** — byte-read `p917` (`LICENSE@main`, 1,130 B) | 🟢 **Added `p917`.** Cookiecutter templates for LTI 1.3 tools in Python — 6 ★, pushed 2026-05-12. **North America** (`"Central Florida"` in the README). The fastest route from nothing to a registered tool |
| https://github.com/GSU-CETLOE/lti1p3Library-python | **MIT** — byte-read `p917` (`LICENSE@main`, 1,083 B) | 🟢 **Added `p917`.** Tool-side LTI 1.3 Advantage library handling the OIDC login round-trip — 0 ★, pushed 2026-10-28. 🟡 Zero stars and a university teaching-centre owner: read it as a worked reference, not a dependency |
| https://github.com/blackboard/BBDN-lti-1p3-tool-example | **Apache-2.0** — byte-read `p917` (`LICENSE@main`, 11,357 B) | 🟢 **Added `p917`.** Blackboard's **own** Python/Flask LTI 1.3 Advantage example — 1 ★, 🟡 pushed 2023-11-13. Value is provenance, not activity: it is the platform vendor's statement of the contract |
| https://github.com/christophse/django-lti-tool | **BSD** — byte-read `p917` (`LICENSE@main`, 1,525 B) | 🟢 **Added `p917`.** Minimal LTI 1.3 tool integration for Django — 2 ★, 🟡 pushed 2024-06-20. Smallest readable implementation of the launch flow |
| https://github.com/lmddc-lu/microlms | 🔴 **AGPL-3.0** — byte-read `p917` (`LICENSE@main`, **34,523 B**, the exact true-AGPL signature `913-F1` established) | 🟢 **Added `p917`.** Reusable **micro-LMS engine** for Python: FastAPI app factory with pluggable auth — pushed 2026-11-12. **EMEA** (`lmddc.lu`). 🔴 Shelved with its copyleft flagged: AGPL s.13 imposes network-use source disclosure, so this is a hosting-and-plugins option, **not** a base for a closed derivative |
| https://github.com/jcputney/scorm-again | MIT | **Added p900 (logged 5×).** Modern **SCORM** JavaScript runtime — 367 ★, pushed 2026-11-17. 🔵 SCORM is the format a client's *existing* content is already in; this is how agent-generated courseware ships into a legacy LMS without re-authoring it |
| https://github.com/ucfopen/canvasapi | MIT | **Added p900 (logged 8×).** Python wrapper for the Canvas LMS API from the University of Central Florida — 682 ★, pushed 2026-04-16. 🔵 **A permissive seam onto an AGPL-3.0 platform**, which is precisely the posture `compose/patterns.md` prescribes for Canvas work |
| https://github.com/digitalcredentials/learner-credential-wallet | **MIT** — byte-read p900 (`LICENSE@HEAD`, 1,092 B) | **Added p900 (logged 6×).** Cross-platform iOS/Android wallet for **verifiable learner credentials**, built to the MIT Digital Credentials Consortium specification. 🔴 **ADDRESS CHAIN RE-MEASURED `p930` — the OpenWallet address this row told you to track forward is *itself* now stale.** All three known addresses serve the **same `HEAD` (`1c46a82ba384`)**, but only one is in the search index: `digitalcredentials/…` **422**, `openwallet-foundation-labs/…` **422**, 🟢 **`ryjones/learner-credential-wallet` indexed, `fork=False`, 91 ★, pushed 2026-10-15**. GitHub chains rename redirects, so **every superseded address keeps resolving** and only the current one is indexed — which means a byte-identical payload at two addresses proves a *redirect*, not a second home. 🟡 **Cite `ryjones/learner-credential-wallet` as the live address and treat the project as in transit**: a Linux-Foundation-convened wallet currently sitting in a personal namespace is a governance question to ask before depending on it |
| https://github.com/StevenACoffman/roster | **MIT** — byte-read `p907` (`LICENSE@main`, 1,070 B) | **Added `p907`, and it closes an absence rather than adding a row: `OneRoster` appeared in *no* delivery file of this KB.** **IMS Global OneRoster v1.2** in **Go 1.27** — ConnectRPC (Connect/gRPC/gRPC-Web), `protovalidate`, `sqlc` + PostgreSQL, OpenTelemetry. **20 read RPCs + 18 curation RPCs**, because a roster is hand-edited as well as loaded. 🔵 **Authorization is enforced in the database rather than in application code, so a caller scoped to one school cannot read another school's rows.** 🔵 Ed-Fi (two rows above) is US K-12 **state reporting**; OneRoster is the **rostering and gradebook exchange** standard SIS/LMS vendors implement worldwide — they are not substitutes. 🟡 **0 ★, single author, created 2026-09-29: shelved as a reference implementation and starting point, not an upstream to depend on.** Found by code search, invisible to repo search — its description says *"ConnectRPC, OpenTelemetry, sqlc"*, never "education" |
| https://github.com/swl10/pyslet | 🔴 **BSD-3-Clause** — byte-read `p907` (`LICENSE.txt@master`, 2,906 B, *"Copyright 2017 Steve Lay"*); **the API reports `NOASSERTION`** | **Added `p907`.** **Pyslet** — *"Python package for Standards in Learning Education and Training (LET)"*: **several** LET standards in one permissive library (QTI, IMS Content Packaging, LTI, plus OData/Atom). **76 ★ — the highest-star education-native repository the code-search channel reached.** 🔴 **The index cannot classify a verbatim three-clause BSD, so this permissive library reads as unknown-licence to every tool that trusts SPDX** (`intel/trends.md` **T19**). 🟡 **Dead: last push 2020-03-31, last release `pyslet-0.7.20170805`. Vendor it as a reference implementation; do not track it as a dependency.** |
| https://github.com/LJKelly3141/coursepack | **MIT** — byte-read `p907` from **`LICENSE.md`** (1,070 B). 🔴 Root `LICENSE` is a **41-byte `usethis` metadata stub containing no grant**, which is the file the API reads, so SPDX says `NOASSERTION` | **Added `p907`.** Builds a **Canvas** course from plain text: declarative YAML manifests → **IMS Common Cartridge + QTI 1.2** quiz package + browsable local preview + a paper form of any assessment, with the rendered site **audited against WCAG 2.1 AA**. Assessment sources are kept out of the public site by an allowlist *and* a canary. 🔵 **The complement this section was missing: `instructure/common-cartridge-viewer` three rows up *reads* cartridges — this one *writes* them**, which is the direction agent-generated courseware has to travel. 🟡 0 ★, single author |
| https://github.com/GuanmingQiao/POLITEMALL-MCP | **MIT** — byte-read `p907` (`LICENSE@main`, 1,070 B) | **Added `p907`. The only D2L Brightspace row in this KB** — `D2L` and `Blackboard` appeared in no delivery file before this pass, while Canvas, Moodle and Open edX each had several. MCP server over two Singapore polytechnic/ITE **Brightspace** tenants (`lms.polite.edu.sg`, `nyplms.polite.edu.sg`); on npm as `@qiaoguanming/politemall-mcp`. 🔵 **Architecturally distinct from the Moodle MCP rows above: it talks to each tenant's REST API *as the signed-in person* — no institutional API key, app registration or procurement.** 🟡 Read the governance note in `compose/patterns.md` **P26** before reusing it: acting as the signed-in user is hard to distinguish from credential sharing. 2 ★ |
| https://github.com/aleka07/scorm_agents | **MIT** — byte-read `p907` (`LICENSE@master`, 1,077 B) | **Added `p907`.** Document → **SCORM 1.2** package through a four-stage agent pipeline: Docling ingest → ChromaDB embedding → *Architect* agent proposes structure → RAG-grounded *Writer* with **citation tracking** → *Assessment* agent emits MCQ/true-false/matching → HTML templates + SCORM API wrapper + ZIP. 🔵 Pairs with `jcputney/scorm-again` (MIT, above) for the runtime half: **this writes the package, that plays it in a legacy LMS.** 🟡 1 ★, pushed 2026-08-24 |

## Registrarial and scheduling

**Added p894, and it corrects an absence rather than adding a nicety.** `agents/top.md` has
named the registrarial layer — enrolment, timetabling, transcripts, financial aid — as this
KB's clearest build-vs-adopt gap for four passes. The *agent* tier is genuinely missing. The
*platform* is not, and it is permissive: it was verified and licence-hash-checked by an earlier
pass, then lost from the canonical files in the 2026-11-18 rewrite. Re-measured and restored
here.

| Repo | Licence | Role |
|---|---|---|
| https://github.com/UniTime/unitime | Apache-2.0 (`LICENSE@master`, payload `11,357 B`) | **Apereo UniTime** — university course and exam timetabling plus student scheduling, 360 ★, pushed 2026-11-17. Runs standalone or interfaces with an existing SIS. **The most permissively licensed, actively maintained registrarial system this KB has found**, and the substrate `compose/patterns.md` **P12** builds an agent tier over. |
| https://github.com/UniTime/cpsolver | **LGPL-3.0** | The constraint solver underneath UniTime, 84 ★, pushed 2026-10-14. **Licence trap:** the platform is Apache-2.0 and the component is LGPL-3.0, so a static link pulls the weaker grant into scope. Keep it behind a process or service boundary in a closed derivative. |
| https://github.com/GEOSOFT-GLOBAL/timetablely | MIT | Small-scale permissive timetable generator, 27 ★. **Pushed 2026-08-17 — three months idle.** The MIT option when UniTime is too heavy; read it as a starting point, not a dependency. |

## Adaptive learning and learner modelling — added p899

The capability every tutor in `agents/top.md` is described as lacking, available as libraries.
**This section did not exist before p899**, which is why `pyBKT` sat in this KB's own
`logged-not-shelved` ledger with 15 recorded mentions and no row.

| Repo | Licence | Role |
|---|---|---|
| https://github.com/CAHLR/pyBKT | **MIT** (`LICENSE@master`, 1,132 B, `sha256₁₂ ad0c7a38bf01`, *"Copyright (c) 2021 Computational Approaches to Human Learning"*) | **Bayesian Knowledge Tracing** and its standard extensions, 292 ★, pushed 2026-11-02. The canonical open implementation of the model that estimates *"has this learner mastered this skill yet"* from a response history — the learner-state primitive that `LearnHarness` is praised in `agents/top.md` for having and that nothing else in that table implements. From **UC Berkeley CAHLR** (Zachary Pardos et al., author emails `@berkeley.edu`), the same lab as `OATutor`, with the original xBKT work shared with MIT CSAIL. MIT-licensed, C++-accelerated, callable from a Python agent in one import. **Pair it with any tutor in `agents/top.md` to replace a vibes-based "do they know it" judgement with a fitted model.** |
| https://github.com/pykt-team/pykt-toolkit | MIT | **Added p900 (logged 5×).** **Deep-learning knowledge tracing, with a benchmark harness** — 462 ★, pushed 2026-10-18. 🔵 The row above is classical Bayesian Knowledge Tracing; this is the neural half **and the standard way to show a client that your learner model beats the classical baseline rather than asserting it.** Together they close the capability every tutor in `agents/top.md` is described as lacking |

## Knowledge tracing with a measured result attached — added `p926`

🟢 **The single most useful thing in the `p926` backlog is not a tutor. It is a cohort of
MIT-licensed knowledge-tracing implementations that report a number on a *named public benchmark*
with a *stated evaluation protocol*.** This base records of its two largest agents — `DeepTutor`
(60,777 ★) and `LearnHarness` (10,457 ★) — that neither has a published learning-outcome study, and
`agents/top.md` has carried "no published learning-outcome study" as a standing caveat for thirty
passes. **The measurement layer those agents lack exists, it is permissively licensed, and no prose
leg has ever surfaced it**, because it lives under `topic:knowledge-tracing` and
`topic:adaptive-learning` — two of the thirteen topic words this base had never asked
(`agents/top.md`, `p926` banner).

🔵 **How to read this section.** These are small repositories — 0 to 3 ★ — and the star count is
not the signal. The signal is that each one names its dataset, states its split, and publishes a
number that can be checked and argued with. **Three of them report results that are modest or
negative, which is why they are worth more than a tutor with a demo video.** All grants byte-read
2026-11-19 from `raw.githubusercontent.com` (`evidence/grant-byte-read.2026-11-19-p926.tsv`).

| Repo | Licence | ★ | Dataset / protocol | The result, as published | Region |
|---|---|---|---|---|---|
| https://github.com/mad707/masar | **MIT** (`main/LICENSE`, 1,083 B, `sha256₁₂ cd63915e037f`) | 1 | **ASSISTments 2009**; strict **student-level, time-respecting split**, leak-free at every rung | 🔴 **A tuned DKT LSTM reaches test AUC ≈0.75 and does *not* beat a well-built PFA logistic-regression baseline at 0.760.** It decisively beats item-only and IRT baselines. Most of the gain came from **features describing a student's history, not from model complexity**; DKT overfit quickly and needed early stopping. Explicitly agrees with the published *"How Deep is Knowledge Tracing?"* finding. | Global |
| https://github.com/clementina-tom/Personalized-Learning-Recommendation-System | **MIT** (`main/LICENSE`, 1,071 B, `sha256₁₂ 2471962b29fc`) | 3 | **SAKT with Ebbinghaus forgetting-curve decay** (`SAKTWithDecay`) over a **DAG prerequisite-constraint layer** | 🟢 **0% prerequisite-violation rate, against 81%+ for collaborative-filtering baselines.** The constraint layer, not the model, is what guarantees a learner is never recommended a topic they are not ready for. 🔵 **Ships two knowledge maps built from the Nigerian NERDC secondary-school curriculum (JSS3–SS2)** — a real national curriculum graph under MIT, which is the exact asset `intel/trends.md` **T26** records as existing at national scale and carrying no grant. | EMEA — Nigeria |
| https://github.com/Jiaclv/error-driven-question-recommender | **MIT** (`main/LICENSE`, 1,056 B, `sha256₁₂ 06dcddbb6908`) | 0 | **XES3G5M** (NeurIPS 2023 Datasets & Benchmarks); ADGKT knowledge tracing, Prediction-Select-Verify | **AUC 0.961.** Inverts the recommender objective: predict which questions the student is **about to answer incorrectly** and recommend exactly those, so practice goes to real gaps instead of comfortable repetition. Full write-up in `docs/report.pdf`. | Global |
| https://github.com/farroshsy/hcie-system | **MIT** (`main/LICENSE`, 1,076 B, `sha256₁₂ bca6680cab90`) | 0 | Cold start — **no interaction history, no per-learner embeddings, no GPU**; mastery as a **lagged-Kalman estimate over a prerequisite graph** | 🟡 **AUC 0.6051, which the author states is "on par with" the baselines rather than above them.** Undergraduate thesis, Informatics Engineering, **ITS (Institut Teknologi Sepuluh Nopember)**, written for the case **Indonesia created in 2025 when coding and AI opened as a school subject and every learner and every concept starts cold**. 🔵 The honest number is the point: this is the regime a new national subject actually presents, and it is where the deep models have nothing to trace. | APAC — Indonesia |
| https://github.com/Aditya-Ranjan1234/NS-CausalKT-Agentic-Grader | **MIT** (`main/LICENSE`, 1,056 B, `sha256₁₂ 1126322e2cc8`) | 1 | Neural-symbolic: **hybrid Transformer-plus-logic**, structural causal model, Pearl **do-calculus** | Moves grading from *score prediction* to **root-cause diagnosis of the misconception**, with the symbolic layer carrying the transparency the Transformer cannot. 🔵 This is the architecture a jurisdiction that bans AI-only grading can actually defend — see `intel/trends.md` **T1** and Oklahoma SB 1734. | Global |
| https://github.com/Rishabh-bgp/vedic-math-hybrid-kt | **MIT** (`main/LICENSE`, 1,074 B, `sha256₁₂ 45267e9b5775`) | 0 | Random-forest item classification + NN knowledge tracing **under noisy skill tags**; 10,000-item synthetic corpus | Rule-based engine implementing the classical sutras (*Urdhva-Tiryagbhyam*, *Nikhilam Navatashcaramam Dashatah*, *Yavadunam*), with ML choosing the optimal sutra per item. 🔵 **The transferable contribution is the noisy-skill-tag treatment**: every real client item bank has wrong skill tags, and this is the only row here that models that rather than assuming clean labels. | APAC — India |
| https://github.com/BhimPrasadAdhikari/lagnever-learning-knowledge-graph | **MIT** (`main/LICENSE`, 1,094 B, `sha256₁₂ 3d54cdda6168`, *"Copyright (c) 2026 Lagnever Technologies Private Limited"*) | 0 | Curriculum knowledge graph on **Neo4j** for **CBSE / JEE** mathematics | **Agents propose the graph, deterministic code builds it**, and each student gets a personal mastery map so the tutor knows what the learner needs **before it speaks**. Production-adjacent: built for `app.lagnever.ai` and plugs into a companion voice tutor. 🔵 The agent-proposes/code-builds split is the governance pattern — the model never writes the graph directly. | APAC — India |

🔴 **What this section does not contain.** None of these is a deployable product, none has a user
base, and four of the seven are student or thesis work. **Read them as reference implementations and
as evidence for a claim in a client deck, not as dependencies to adopt.** The adoptable libraries
remain `pyBKT` and `pykt-toolkit` in the section above; what `p926` adds is the *worked evaluation*
those libraries do not ship with.

## Learning analytics (xAPI / LRS)

Where the evidence for "did the AI actually help" has to live.

| Repo | Licence | Role |
|---|---|---|
| https://github.com/yetanalytics/lrsql | Apache-2.0 | SQL-backed Learning Record Store, 144 ★, pushed 2026-11-14. Permissive, actively maintained — **the default LRS pick**, and the only one of the four here that is both. |
| https://github.com/davidpesce/moodle-logstore_xapi | **GPL-3.0** | **Restored p896.** The Moodle plugin that emits **xAPI statements from Moodle's own logstore** into an LRS — 83 ★, pushed 2026-10-29. This is the missing first leg of every Moodle analytics build: without it the LRS above has nothing to ingest. GPL-3.0, like Moodle itself — it is a plugin *inside* the platform, so the copyleft is expected and contained. |
| https://github.com/openedx/openedx-aspects | Apache-2.0 | **Restored p896.** **Aspects** — the first-party analytics stack for Open edX (10 ★, pushed 2026-11-16). Permissive, unlike the AGPL platform it reports on. |
| https://github.com/openfun/ralph | MIT | xAPI/LRS toolbox from France Université Numérique. |
| https://github.com/adlnet/ADL_LRS | Apache-2.0 | Reference LRS from ADL, who authored xAPI, 335 ★. **Last push 2025-11-14 (369 days idle)** — useful as a spec reference, not as a production dependency. |
| https://github.com/LearningLocker/learninglocker | GPL-3.0 | Widely deployed LRS, 587 ★. **Do not start new work here: last push 2024-05-30, 902 days idle.** Copyleft as well. Use `lrsql` instead. |
| https://github.com/agentscope-ai/OpenJudge | Apache-2.0 | **Added p894.** Unified LLM/agent evaluation and quality-reward framework, **1,113 ★, pushed 2026-11-18** — permissive and the most actively maintained evaluation substrate in this file. It **judges agents, not learners**, which is exactly why it belongs here and not in `agents/top.md`: it is the harness under `compose/patterns.md` **P7**'s efficacy tier, and https://github.com/AI-for-Education/pedagogy-benchmark (MIT, 13 ★) is the education-specific rubric you run *on* it. Generates rubrics from data or zero-shot. |
| https://github.com/adlnet/xapi-spec | Apache-2.0 | **Added p900 (logged 9×).** **The xAPI specification itself**, from ADL — 954 ★, last pushed 2025-07-03. Normative text rather than an implementation: the document an LRS integration is *checked against*. 🟡 A frozen spec is not an abandoned repo — but confirm the version before citing it |
| https://github.com/peblproject/PEBL | **Apache-2.0** — byte-read `p907` (`LICENSE@master`, 11,350 B) | **Added `p907`.** xAPI-native personal learning environment, 9 ★. 🟡 **Dead since 2021-03-25** — carried as a permissive xAPI *reference* alongside `adlnet/xapi-spec`, not as a dependency. |
| https://github.com/ProfeAnaEslavaEdTech/mllde-xapi | 🟡 **CC-BY-4.0** — byte-read `p907` (17,145 B) | **Added `p907` as a flagged row.** An **xAPI IRI registry and profile for CEFR-aligned voice/language measurement**, with a `w3id.org/mllde` namespace; 0 ★, pushed 2026-11-18. 🔵 Useful as a **vocabulary**, and a content licence applied to what functions as a schema — `intel/trends.md` **T25**'s trap. A profile is arguably content, so this is defensible; it is flagged rather than condemned, and a studio should get written clarity before building a product surface on the IRIs. |

## Assessment, grading and academic integrity

| Repo | Licence | Role |
|---|---|---|
| https://github.com/PrairieLearn/PrairieLearn | 🔴 **NOT MIT — multi-grant, open-core. Corrected p899.** CE is **AGPL-3.0**; `apps/prairielearn/src/ee/` **and `apps/course-agent/`** are **proprietary Enterprise Edition**; all client-side JavaScript is AGPL; only the portions copyright University of Illinois are MIT | Randomised, auto-graded problem generation, 533 ★, pushed 2026-11-18. Still the strongest open assessment engine for STEM — but this file published it as *"MIT · Permissive"* for an unknown number of passes and that is a **procurement-grade error in the dangerous direction**. Byte-read `LICENSE@master` (37,237 B, `sha256₁₂ 548cbfae567a`) states: *"The PrairieLearn Community Edition (CE) consists of all content outside of the above mentioned `apps/prairielearn/src/ee/` and `apps/course-agent/` directories and is licensed under the GNU Affero General Public License."* 🔴 **The AI agent is the proprietary part.** `apps/course-agent/LICENSE` (2,538 B, `sha256₁₂ cfd0235081fa`) is the EE licence: production use requires *"a valid PrairieLearn Enterprise Edition subscription"*, and it assigns ownership of your modifications — *"PrairieLearn, Inc. and/or its licensors retain all right, title and interest in and to all such modifications and/or patches"*. A studio that built a client's AI assessment tier on `apps/course-agent/` on the strength of the old row would have shipped unlicensed production code **and** signed the client's modifications over to a third party. Use the CE under AGPL, keep the EE directories out of the build, and treat `grader-python-v2` (MIT, below) as the permissive seam. |
| https://github.com/Submitty/Submitty | **BSD-3-Clause** (`LICENSE.md@main`, 1,542 B, `sha256₁₂ c123708cb4ef`, *"Copyright (c) 2014-2026 Submitty team"*) | **Added p899 — the largest permissive full grading PLATFORM in open source, and it was absent from this file.** 807 ★, pushed 2026-11-18, twelve years of continuous development out of the **Rensselaer Center for Open Source Software, Dept of Computer Science, RPI** (origin read from the README, not inferred). Homework submission + automated grading + TA/manual grading + rubrics in one deployable system. **BSD-3-Clause is the most permissive licence in this section** — unlike Autolab (Apache-2.0, comparable scope) it carries no patent clause, and unlike PrairieLearn above it has no enterprise carve-out at all. This is the default answer when a client needs an open grading platform they can close a derivative of. |
| https://github.com/ucbds-infra/otter-grader | **BSD-3-Clause** (`LICENSE@master`, 1,560 B, `sha256₁₂ 6af203d41a01`, *"Copyright (c) 2019, UC Berkeley Division of Data Sciences"*) | **Added p899.** Python **and R** autograding, 162 ★, pushed 2026-11-14. Grades locally, in a container, or by submitting through Canvas/Gradescope, so it is the autograder that does **not** require you to adopt a platform — the complement to `nbgrader` above rather than a competitor. From the same university as `pyBKT` and `OATutor`. |
| https://github.com/webtech-network/autograder | **Apache-2.0** (`LICENSE@main`, 11,357 B, `sha256₁₂ c71d239df917`) | **Added p899.** Configurable autograding that also generates feedback, 66 ★, pushed 2026-11-08. Small, current and patent-granting; the lightest permissive option when Submitty is too much system. |
| https://github.com/eecs-autograder/autograder-server | **LGPL-3.0** (`LICENSE.txt@master`, 7,652 B, `sha256₁₂ b96e8c21c928`) | **Added p899, and carried as a worked example of a star-ranked trap.** The University of Michigan EECS autograder. 🔴 **The repo a search ranks first is the wrong one:** `eecs-autograder/autograder.io` has **81 ★ and no licence file at all** — it is the documentation and issue tracker. The actual server is this repo at **9 ★**, and the frontend `eecs-autograder/ag-website-vue` (LGPL-3.0, 4 ★). LGPL-3.0: linkable from a closed derivative, not forkable into one. |
| https://github.com/pawtograder/platform | 🔴 **GPL-3.0-or-later — SPDX says `NOASSERTION`. Corrected p899.** Byte-read `LICENSE@main` (658 B, `sha256₁₂ 61d7698783f4`): *"This program is free software… under the terms of the GNU General Public License… either version 3 of the License, or (at your option) any later version."* | **Added p899.** CI-based autograder + Q&A + courseops, 22 ★, pushed 2026-11-18 — positioned as an open GitHub-Classroom replacement for CS courses. New and small; **strong copyleft**, so read it for the GitHub-Actions-as-grader pattern rather than as substrate. |
| https://github.com/jupyter/nbgrader | BSD-3-Clause (1,370 ★) | Assignment release/collect/autograde for notebooks. The data-science course standard. |
| https://github.com/autolab/Autolab | Apache-2.0 | CMU's autograding platform with secure job execution. |
| https://github.com/autolab/Tango | Apache-2.0 | **Restored p896.** Autolab's **standalone RESTful autograding service** — 49 ★, pushed 2026-10-21. The row above is the platform; this is the execution tier on its own, which is the piece you actually want when grading has to be called from something that is not Autolab (an LTI tool, an agent, a CI job). |
| https://github.com/PrairieLearn/grader-python-v2 | MIT | **Restored p896.** First-party Python grader image for PrairieLearn, pushed 2026-11-18. **1 ★ — carried for provenance, not popularity**: it is maintained by the same organisation as the engine above, which is the distinction this file draws between a small first-party repo and a small personal one. |
| https://github.com/ls1intum/Ares | MIT | Automated programming-exercise assessment library behind Artemis. |
| https://github.com/openedx/edx-ora2 | AGPL-3.0 | Open-response assessment: peer, self and staff grading workflows. The natural seam for an AI grading assist. |
| https://github.com/openedx/codejail | Apache-2.0 | Sandboxed untrusted-code execution. **Use this (or Ares) before you let an agent run student code.** |
| https://github.com/Udayraj123/OMRChecker | MIT | OMR/bubble-sheet scanning. Unglamorous and high-value in LATAM, India and Africa where paper exams dominate. |
| https://github.com/dodona-edu/dolos | MIT | **Added p900 (logged 11×).** **Source-code plagiarism detection**, language-agnostic, from **Ghent University** — 358 ★, pushed 2026-11-16. 🔵 **Academic-integrity work that does not surveil the student**: it compares submissions to each other after the fact, so it carries none of the EU AI Act Annex III exposure that proctoring does (see the `edx-proctoring` row above) |
| https://github.com/openedx/edx-proctoring | AGPL-3.0 | Proctoring integration. **Regulatory flag:** exam monitoring is an EU AI Act Annex III high-risk use case (obligations from 2 Dec 2027). |

## Mandarin assessment and question-bank engines — added `p906`

🔴 **The section above is one of this file's best-populated, and every row in it is North American
or European.** The Mandarin query `作业 批改` ("homework grading") returns **347 repositories** and
`题库 组卷` ("question bank / paper composition") returns **169**; no English-language query reaches
any of them, because the repositories describe themselves in Chinese. **A section with twelve
verified rows does not read as a gap**, which is why this tier went unrecorded for 905 passes. All
five rows below were verified on both channels — batched `repo:` search plus a `LICENSE` byte-read
on the repository's **real default branch**, which is `master` for two of them. Method and the
eight-language ceiling table: `repos/trending.md` `906-R1`, `agents/trending.md` `906-F2`.

🔵 **Read this tier as substrate, not as tutors.** The agent-shaped members of the cohort are in
`agents/top.md`; what is here is the **exam-delivery and item-bank layer** an AI tier sits on top
of — the part a studio would otherwise build from scratch, and the part that is genuinely boring
and genuinely reusable.

| Repo | ★ | Licence (byte-read) | Role |
|---|---|---|---|
| https://github.com/dongbeixiaohuo/writing-agent | **460** | MIT (`main/LICENSE`, 1,079 B, `sha256₁₂ 677b649c0384`) | **Largest repository in the cohort.** Multi-agent writing assistant: a *writing-director* agent coordinates a lead author, a reader-reviewer and a **"de-AI-flavour" (去 AI 味) specialist**. 🔵 **That last role is the transferable idea** — a named pass whose sole job is stripping model register out of generated prose, which is the single most common complaint about AI-written courseware and the one no Western row in this file addresses explicitly. Ships as a standalone Windows client needing only a model API key, i.e. no agent harness required. Pushed 2026-11-17. |
| https://github.com/PGshen/thinking-map | **187** | Apache-2.0 (`main/LICENSE`, 11,357 B, `sha256₁₂ c71d239df917`) — **patent grant included** | Mind-map-structured reasoning-assistance system. Not education-specific, which is exactly why it belongs in this file: it **externalises a reasoning trace as a navigable graph** rather than a transcript. That is the learner-state structure `LearnHarness` (AGPL-3.0) is credited with and the capability most tutors in `agents/top.md` lack — available here under Apache-2.0. Pushed 2026-08-23. |
| https://github.com/yf-team/yf-exam-lite | **173** | MIT (`main/LICENSE`, 1,075 B, `sha256₁₂ ecb2a17e710b`) | 云帆 — question-bank and online-examination engine: bank and item management, bulk import/export, **automatic paper composition**, wrong-answer drilling, enrolment, course management, scoring, points. 🔵 **Deliberately not an AI project, and that is the point: it is the CRUD, item schema and exam-delivery substrate to put an AI layer on top of, under MIT.** The cheapest route to a working assessment product is to take this and add generation, rather than to take a tutor and add exam administration. 🟡 **Caveat: last push 2025-05-07, ~18 months idle** — read it as a schema and a data model, not as a maintained dependency. |
| https://github.com/zijian-optics/SolaireEPDA | **91** | **AGPL-3.0** (`master/LICENSE`, 34,523 B, `sha256₁₂ 8486a10c4393`) | Solaire EPDA — K-12 **exam-paper design automation**, explicitly modelled on electronic-design-automation tool-chains: a standardised, automated pipeline with staged tools, rather than a chat interface wrapped round a model. 🔵 **The pipeline framing is the transferable part** and it is the right shape for a regulated assessment context, because each stage is separately inspectable and loggable. **AGPL-3.0 — not usable in a closed derivative.** |
| https://github.com/BBkjdayup/BCTK | **58** | MIT (`main/LICENSE`, 1,066 B, `sha256₁₂ 3e7c7c1a9f39`) | TK 试题题库 — **offline-first Windows desktop** question bank and paper composer for individual teachers and institutions; **data stored on the local machine by default**. Rich text and mathematical-formula editing, Word/Excel bulk import-export, subject/chapter/tag retrieval, duplicate-question detection. 🔵 **The local-first default is the procurement-relevant property**: it is the posture California AB 1159 and EMEA sovereignty procurement ask for, in the one tier where this file previously had no local-first option at all, and it needs no data-processing argument because no student data leaves the machine. Pushed 2026-11-07. |

🔴 **Branch-resolution gate — and this is `884-G2` recurring, not a new finding.** Four of the
twelve repositories in this cohort default to `master`, not `main` (`SmartKBS`, `SolaireEPDA`,
`xl-frontend`, `econai-agent-platform`). **A `main`-only licence probe reports them as
unlicensed.** `884-G2` measured that exact defect at **26.5% of permissive repositories with a
non-standard default branch** and was discharged in `p885` by resolving the default branch from
`search/repositories` first. 🔴 **`p906`'s own probe regressed to two hardcoded branch names and
got away with it**, because `{main, master}` happened to cover all twelve. Resolve the default
branch before reading bytes — see `906-G3` in `intel/market.md`.

🔴 **Barred from this section — no licence file on any of ten probed branch/path combinations**
(`{main,master}` × `{LICENSE, LICENSE.md, LICENSE.txt, COPYING, LICENCE}`):
`JinLingxi/MathCyclus---Lingxi-Question-Bank-Assistant` (**156 ★**, Streamlit + LaTeX maths item
bank with OCR and live TikZ rendering, pushed 2026-11-12 — it would have ranked **fourth** here and
is the most technically interesting item found) and `123chenqi98/EduMultimark` (full-modality K-12
marking on a fine-tuned LLaVA-13B, the only **multimodal** grader found in any language this pass).
Recorded in `intel/measured-unusable.md`. **No licence is not a permissive licence.**

## National-examination corpora and curriculum assets — added `p911`

🔵 **Why these are foundations and not agents**: each is a *corpus* or a *curriculum artefact*, which
is the layer `T26` says is now the unit of publication and `T34` says is two-thirds ungranted. The
five below are the permissive exceptions, byte-read on `2026-11-19`.

| Repo | Licence | Role |
|---|---|---|
| https://github.com/HostServer001/jee_mains_pyqs_data_base | 🟢 **MIT** (1,070 B · `ad8519669214`) | **14,000+ JEE Main previous-year questions** with semantic clustering — **23 ★, pushed 2026-05-11**, the largest permissive artefact this pass found in any of the fourteen markets. 🟢 **The item bank is the scarce asset.** `P29` (p910) exists because Singapore's and Japan's national corpora are `CC BY-NC` and cannot be adopted; this one **can**. 🔵 **It is also how the classifier was caught being wrong**: v2 of `p911`'s instrument graded this row NOT-EDU because India's own word for a past paper is `pyq`, which an English education vocabulary does not contain (`911-F5`). |
| https://github.com/alvaretto/r-exams_matematicas | 🟢 **MIT** (1,078 B · `67a6e5e5a2af`) | Secondary-level mathematics exercise bank built on **R/exams** — **8 ★**, 🔴 pushed 2024-03-18. 🟢 **The format is the value**: R/exams produces parameterised items that render to print, Moodle and QTI from one source, so this is a worked Spanish-language example of the **item-as-code** pattern `P29` prescribes. 🟡 Unmaintained for 20 months; read as a template. |
| https://github.com/SettibathulaJyothi/Aritificial-Intelligence-Code-417-Skill-Education-Class-10 | 🟢 **MIT** (1,076 B · `40a516b92bfb`) | Supporting material for **CBSE subject code `417` — "Artificial Intelligence", Class 10**. 🟢 **Open supply tracking the exact subject India's mandate expands**: AI and Computational Thinking become compulsory from Class 3 in **2026-27** and Classes 9–10 in **2027-28** (`intel/market.md` APAC). 🔵 `1 ★`, pushed 2026-10-30 — small, current, and the only row in this KB pinned to a named CBSE subject code. |
| https://github.com/zayn-anwar/NCERTTBDL | 🟢 **MIT** (1,067 B · `c2cd195af659`) | NCERT textbook downloader — **2 ★**, 🔴 pushed 2025-02-14. 🔵 **Infrastructure, not content**: it is the acquisition step in front of any NCERT-grounded build, and it is the step every Indian tutor row in `agents/top.md` reimplements privately. 🟡 Scraping a ministry site is a **terms-of-use** question before it is a licence question — the MIT grant covers the tool, not the material it fetches. |
| https://github.com/LiraJ07/Temario_Comipems_Crissbeck001 | 🟡 **Apache-2.0** (11,357 B · `c71d239df917`) | The **COMIPEMS** subject list (Mexico City upper-secondary admissions) — `0 ★`, 🔴 pushed 2025-04-30, self-described as *"just the subjects from my school"*. 🔴 **It is carried for one reason and the reason is a negative result**: it is the **only** permissively licensed Mexican examination artefact found across the `EXANI` and `COMIPEMS` legs, where `EXANI examen` returned **one** repository and `COMIPEMS examen` returned **zero** (`911-F2`). 🔵 **`p904`'s "Mexico is the largest supply-side hole" is now measured rather than asserted** — the hole is real, and this row is its floor. |

🔴 **One row is deliberately published as barred rather than dropped**, because an absence a later
pass cannot see is worse than a visible refusal:

| Repo | Licence | Role |
|---|---|---|
| https://github.com/steve-ongera/KNEC-Exam-Management-System | 🔴 **No `LICENSE` file — unusable** | A Django examination-management system for **Kenya's KNEC** — functionally the most substantial Kenyan artefact this pass surfaced, and 🔴 **not adoptable**. 🟢 **Proven live-and-ungranted rather than assumed**, applying `909-G2`'s gate (*"`NORESOLVE` on a fixed ladder is not absence"*) with a **Django-idiomatic path**: `README.md` and `manage.py` return `200` at `HEAD` while `LICENSE` and `requirements.txt` return `404`, and `git ls-remote --symref` resolves — whereas the nonexistent control `nonexistentorg999/nope999` returns `404` on all four paths and resolves nowhere. 🔵 **Both came back from the licence instrument as the same verdict (`NO-LICENCE-FILE-FOUND`)**, which is exactly the conflation `909-F1` warned about; the discriminative probe is what tells them apart. 🔵 **Commercial read**: this is a **licence request**, not a dead end — see `intel/licence-requests/`. |

## Notebook-native teaching and assessment — added `p902`

🔵 **Why this section exists.** This file held `nbgrader` and `jupyterhub` and nothing else from the
Jupyter estate. The five repos below returned **zero hits across every live file** before `p902`. For
CS, data-science, engineering and quantitative social-science courses — the ones that actually buy
automated assessment — this is the delivery substrate. **None of them self-describe as education
software**, which is why `{education}`-qualified discovery legs never surfaced them (same blind spot
as `jitsi/jitsi-meet` in `verticals/solutions.md`; see `repos/trending.md` `902-R1`).

| Repo | Licence | Role |
|---|---|---|
| https://github.com/jupyterhub/binderhub | **BSD-3-Clause** (`LICENSE@main`, 1,522 B, `sha256₁₂ 611f531642d5`; SPDX agrees) | **Added p902.** 2,673 ★, pushed 2026-11-14. Turns a git repo into a running, reproducible notebook environment on demand. **The zero-install route to a student environment** — no lab image, no install day, and the course content stays a repo. Pairs with `jupyterhub` (which this file already holds) for the authenticated, persistent case. |
| https://github.com/nbgallery/nbgallery | **MIT** (`LICENSE@master`, 1,071 B, `sha256₁₂ 7900749dcb3b`, `MIT License` title line; SPDX agrees) | **Added p902.** 150 ★, pushed 2026-10-22. Notebook sharing, search, usage analytics and automated health checks — **a notebook LMS in all but name**, and permissive, which none of the LMS tier in `verticals/solutions.md` is except Artemis, Kolibri, Mentingo and Pupilfirst. Small star count; read it as a working reference implementation. |
| https://github.com/computationalmodelling/nbval | 🟡 **BSD-3-Clause — SPDX says `NOASSERTION`.** Byte-read `LICENSE@master` (1,910 B, `sha256₁₂ 1dbc744b78bb`): the file has **no title line at all**, and the grant is resolved from clause structure — redistribution + binary-reproduction + no-endorsement. Copyright **University of Southampton, UK** | **Added p902.** 453 ★, pushed 2025-09-17. A `pytest` plugin that validates a notebook against its stored outputs. 🟢 **This is deterministic marking of a notebook with no model in the loop** — the tier to put *under* an AI grading assist, so the mark is reproducible and the AI only writes feedback (the `P17` split). 🔴 **A bare-substring licence grader calls this MIT** (`MIT` is inside `LIMITED`); see `repos/trending.md` `902-N2`. |
| https://github.com/parmentelat/nbautoeval | 🔴 **CC-BY-SA-4.0 — a content licence on executable code.** Byte-read `LICENSE@master` (289 B, `sha256₁₂ 1bb69236081f`): *"made available through a Creative Common Licence CC BY-SA 4.0"*. SPDX says `NOASSERTION`. **`(c) 2017 — Inria — Thierry Parmentelat`** | **Added p902 as a flagged row.** 20 ★, pushed 2024-12-11. In-notebook auto-graded exercises. 🔴 **Do not take this as a dependency:** CC-BY-SA-4.0 carries **no patent grant** and its **ShareAlike reaches derivative works**, so an exercise bank built on it cannot stay closed. Use it as a pattern reference. Second instance in this KB of a non-software licence on software, after `withmarbleapp/os-taxonomy` (ODbL) in `agents/top.md`. |
| 🔴 **ADDRESS CORRECTED `p930` → https://github.com/jupytext/jupytext** (published here as `mwouts/jupytext`, which still redirects) | **MIT** (`LICENSE@main`, `MIT License` title line, *"Copyright (c) 2018-2026 Marc Wouts"*) | **Added p902.** 🟢 **Stars: 7,281, pushed 2026-11-18 — measurable, and the `902-F3` "false-absence" reading is withdrawn.** The `422` was never an index defect: the project **moved from a personal account to its own organisation**, and `p930` proved it by identical `HEAD` (`6ce576ffe84e`) with `fork=False`. 🔵 A project incorporating under its own org at 7,281 ★ is *maturing* — this is a stronger dependency than the row implied. Notebooks as plain text: **the reason course content can live in git, be diffed, and be reviewed in a pull request** instead of being a blob. The precondition for treating a curriculum as code. |
| https://github.com/pyta-uoft/pyta | 🔴 **GPL-3.0** (`LICENSE@master`, 35,141 B, `sha256₁₂ 589ed823e9a8`, GNU GPL title line; SPDX agrees) | **Added p902.** 109 ★, pushed 2026-11-17, **University of Toronto**. Static analysis written to *teach*: the same errors a linter reports, phrased for a beginner. 🟡 **Strong copyleft** — invoke it as a separate process over student code, do not link it into a closed product. |

🟢 **The permissive spine of this section is `binderhub` (BSD-3) + `nbgrader` (BSD-3) + `nbval`
(BSD-3) + `jupytext` (MIT) + `nbgallery` (MIT)** — a complete environment / assignment / marking /
version-control / sharing stack with no copyleft and no carve-outs. The two flagged rows
(`nbautoeval`, `pyta`) are the ones to read rather than ship. Wired up end to end in
`compose/patterns.md` **P21**.

## Content authoring and pipelines

| Repo | Licence | Role |
|---|---|---|
| https://github.com/h5p/h5p-php-library | GPL-3.0 | H5P interactive content. Ubiquitous across Moodle and Open edX. |
| https://github.com/Khan/perseus | MIT | Khan Academy's exercise/question rendering framework. Permissive. |
| https://github.com/learningequality/studio | MIT | Kolibri Studio — curriculum authoring and channel curation. |
| https://github.com/learningequality/ricecooker | MIT | Content-import pipeline into Kolibri channels. |
| https://github.com/learningequality/le-utils | MIT | Shared constants and format definitions for the Kolibri ecosystem. |
| https://github.com/openfun/richie | MIT | Course-catalogue/marketing CMS for Open edX. |
| https://github.com/openfun/marsha | MIT | Video management for LMS-embedded teaching. |
| https://github.com/h5p/h5p-interactive-video | 🟡 **MIT, manifest-declared only — flagged `p913`** (no licence payload: `LICENSE`, `LICENSE.txt`, `LICENSE.md`, `license.txt` and `COPYING` all `404` on both `master` and `main`) | **Restored p896.** H5P's interactive-video content type — 267 ★, pushed 2026-11-17. 🟢 **The licence inversion worth knowing**: `h5p-php-library` above is **GPL-3.0**, but the individual H5P *content types* are **MIT**. A studio that needs a permissive interactive-content pipeline can compose the MIT component repos instead of embedding the GPL host library. (No licence file at any of 12 candidate paths; SPDX from the search channel only — treat this row's licence as the weakest-evidence one in this file.) |
| https://github.com/h5p/h5p-course-presentation | 🟡 **MIT, manifest-declared only — flagged `p913`** (no licence payload: `LICENSE`, `LICENSE.txt`, `LICENSE.md`, `license.txt` and `COPYING` all `404` on both `master` and `main`) | **Restored p896.** Slide-based presentation content type, 57 ★, pushed 2026-11-11. |
| https://github.com/h5p/h5p-audio-recorder | 🟡 **MIT, manifest-declared only — flagged `p913`** (no licence payload: `LICENSE`, `LICENSE.txt`, `LICENSE.md`, `license.txt` and `COPYING` all `404` on both `master` and `main`) | **Restored p896.** Learner audio capture, 36 ★, pushed 2026-11-17 — the input half of any pronunciation or oral-assessment build (pair with `OpenPronounce` in `agents/top.md`). |
| https://github.com/h5p/h5p-speak-the-words | MIT | **Restored p896.** Speech-answered questions, 12 ★, pushed 2026-11-17. |
| https://github.com/h5p/h5p-cli | MIT | **Restored p896.** H5P command-line tooling — 79 ★, pushed 2026-10-31. The piece that makes content generation **scriptable**, which is what turns an authoring agent into a pipeline rather than a demo. |

## Document and media ingestion

Course material arrives as PDFs, slide decks and lecture recordings. This is where most
education RAG projects actually fail.

| Repo | Licence | Role |
|---|---|---|
| https://github.com/docling-project/docling | MIT | Document parsing to structured form. Strong on PDF layout, tables and reading order. |
| https://github.com/datalab-to/marker | Apache-2.0 | PDF to Markdown at high fidelity, including equations. |
| https://github.com/opendatalab/MinerU | 🔴 **Apache-2.0 PLUS ADDITIONAL TERMS — NOT plain Apache-2.0. CORRECTED `p937`, was `Apache-2.0`.** Byte-read `HEAD/LICENSE.md` (3,301 B, bilingual EN/zh): *"licensed under Apache License 2.0 **and is subject to the additional terms below**"*. **§1 Commercial thresholds** — a separate commercial licence is required above **100M MAU** or **USD 20M monthly revenue** (consolidated with Affiliates); these will not bite a normal engagement. 🔴 **§2 is the one that does: any online service built on MinerU must "clearly and prominently" disclose that MinerU is used**, in the product UI or public docs — which constrains a white-labelled client SaaS. 🔴 **§3 terminates the licence automatically, with no notice**, if §1 or §2 is breached. An instance of the modified-Apache pattern: the SPDX field and every listicle say `Apache-2.0` | PDF extraction with strong CJK and formula handling — notably better than Western-trained alternatives on APAC textbooks. **The default choice for building a curriculum corpus from textbooks, which is exactly why its §2 matters.** |
| https://github.com/Unstructured-IO/unstructured | Apache-2.0 | Broad-format ingestion into chunked, embeddable records. |
| https://github.com/SYSTRAN/faster-whisper | MIT | Fast CTranslate2 Whisper inference. The practical choice for lecture transcription at volume. |
| https://github.com/openai/whisper | MIT | Reference speech-to-text weights and code. |

## Model serving, retrieval and memory

| Repo | Licence | Role |
|---|---|---|
| https://github.com/ollama/ollama | MIT | Local model serving. The enabler for data-residency and on-premise school deployments. |
| https://github.com/vllm-project/vllm | Apache-2.0 | High-throughput serving for campus-scale concurrency. |
| https://github.com/BerriAI/litellm | **MIT, except `litellm/enterprise/`** (byte-verified p891: the root `LICENSE` grants MIT to everything *outside* `litellm/enterprise/`, which carries its own separate licence — this is why the API reports `NOASSERTION`). Use the OSS paths and do not vendor the enterprise directory. | Unified gateway across providers, with per-key budgets. **Per-course and per-student cost caps are a procurement requirement in education, not a nicety.** |
| https://github.com/qdrant/qdrant | Apache-2.0 | Vector database with payload filtering — needed to scope retrieval to one course or cohort. |
| https://github.com/chroma-core/chroma | Apache-2.0 | Lightweight vector store; fine for per-course corpora. |
| https://github.com/HKUDS/LightRAG | MIT | Graph-augmented RAG. Fits curricula, where prerequisite structure is a graph. |
| https://github.com/infiniflow/ragflow | Apache-2.0 | Document-understanding-first RAG engine with a usable ingestion UI. |
| https://github.com/deepset-ai/haystack | Apache-2.0 | Mature RAG/search orchestration framework. |
| https://github.com/mem0ai/mem0 | Apache-2.0 | Persistent memory layer — the mechanism behind "the tutor remembers what this learner struggled with". |
| https://github.com/temporalio/temporal | MIT | Durable workflow execution. Grading runs and term-long tutoring loops need to survive restarts. |

## Usage metering, cost attribution and portability

**Added in pass p890**, prompted by the Jisc / Universities UK / GuildHE / Association of
Colleges joint statement asking AI suppliers for granular per-institution usage and cost data,
data portability and no vendor lock-in (see `intel/trends.md` T9 and `compose/patterns.md` P8).
`litellm` above supplies per-key budget caps; this tier supplies attribution and export.

| Repo | Licence | Note |
|---|---|---|
| https://github.com/traceloop/openllmetry | Apache-2.0 | OpenTelemetry-native LLM tracing, 7,541 ★, pushed 2026-11-18. **The default pick:** OTel means usage data lands in whatever observability stack the institution already runs, which is itself the portability answer — nothing is captive, so nothing has to be migrated on exit. |
| https://github.com/Helicone/helicone | Apache-2.0 | Gateway-level logging and cost attribution, 6,287 ★, pushed 2026-11-17. |
| https://github.com/openlit/openlit | Apache-2.0 | OTel-native LLM observability with cost tracking, 3,088 ★, pushed 2026-11-17. |
| https://github.com/langfuse/langfuse | **Split — see note** | Much the largest at 37,577 ★ (pushed 2026-11-18), and SPDX reports `NOASSERTION`, so the grant was read as text: **"MIT Expat" for the core, with a separate enterprise licence covering `ee/`, `web/src/ee/`, `worker/src/ee/` and `packages/shared/src/server/ee/`**. The copyright line now reads **"Copyright (c) 2023-2026 ClickHouse, Inc."** — ownership has changed hands. Usable, but it needs licence diligence before it enters a client deliverable, and the permissive grant covers less than the repository. |

**None of these is education-aware.** They model users and projects, not institutions,
faculties, courses and cohorts. Mapping them onto an academic hierarchy with LTI 1.3-derived
context is build work — and, per P8, the most defensible small piece of studio IP this pass
identified.

## Evaluation, labelling and quality

| Repo | Licence | Role |
|---|---|---|
| https://github.com/EleutherAI/lm-evaluation-harness | MIT | Standard LLM benchmark harness; extend it with subject-specific tasks. |
| https://github.com/promptfoo/promptfoo | MIT | Prompt/LLM regression testing in CI. The gate that keeps a tutor from regressing between releases. |
| https://github.com/HumanSignal/label-studio | Apache-2.0 | Human annotation across modalities — rubric calibration, grading gold sets. |
| https://github.com/argilla-io/argilla | Apache-2.0 | Feedback collection and dataset curation with domain experts (here: teachers). |
| https://github.com/AI-for-Education/pedagogy-benchmark | MIT | Pedagogical-ability benchmark. Pairs with the harness above as an education-specific eval gate. |
| https://github.com/acheamponge/wassce-benchmark | MIT | **Added p893.** Open LLMs scored against the **WASSCE**, the West African school-leaving exam ~2 million candidates sit annually. The only African-curriculum open eval asset found in four regional legs. Small (4 ★) and last pushed 2026-04-07 — a starting corpus, not a maintained harness. |

## Other infrastructure

| Repo | Licence | Role |
|---|---|---|
| https://github.com/jupyterhub/jupyterhub | BSD-3-Clause | Multi-user notebook serving. The computational-teaching backbone. |
| https://github.com/jupyterhub/zero-to-jupyterhub-k8s | 🔴 **BSD-3-Clause + Apache-2.0 (CONJUNCTIVE) — CORRECTED `p913`, was `Apache-2.0`** (byte-read `main/LICENSE`, 13,206 B; **title line is `BSD 3-Clause License`, Copyright (c) 2017 Project Jupyter Contributors**, and the body carries an Apache-2.0 grant as well) | Kubernetes deployment path for JupyterHub at class scale. 🔵 The **head** grant is BSD, not Apache — the notice obligation is two licences, not one. |
| https://github.com/jupyterhub/nbgitpuller | BSD-3-Clause | Distributes course materials into student notebook environments. |
| https://github.com/open-spaced-repetition/fsrs4anki | MIT | FSRS spaced-repetition scheduler. A real, evidence-backed learning algorithm to pair with an agent instead of inventing a review schedule. |
| https://github.com/appsmithorg/appsmith | Apache-2.0 | Low-code internal tooling — teacher review queues and human-in-the-loop consoles without a bespoke front end. |
| https://github.com/Crosstalk-Solutions/project-nomad | Apache-2.0 | Offline-first knowledge/education server. Relevant to the same low-connectivity brief as Kolibri. |
| https://github.com/learningequality/morango | MIT | **Restored p896.** The **peer-to-peer database replication engine** under Kolibri (Django, SQLite + PostgreSQL) — 15 ★, pushed 2026-11-17. Low stars, high leverage: it is how learner records sync between devices and a server **without continuous connectivity**, which is the actual hard part of a rural deployment. Reusable on its own. |
| https://github.com/instructure/instructure-ui | MIT (`master/LICENSE.md`, byte-read 1,175 B) | **Restored p896.** Instructure's own accessible component library — 487 ★, pushed 2026-11-18. 🟡 **GitHub reports `NOASSERTION`; the licence text is MIT.** Build Canvas-adjacent interfaces that look native without touching the AGPL platform. |
| https://github.com/openedx/paragon | Apache-2.0 | **Restored p896.** The Open edX design system — 141 ★, pushed 2026-11-17. Same role as the row above, on the other platform, and also permissive while its platform is not. |
| https://github.com/mitodl/ol-infrastructure | BSD-3-Clause | **Restored p896.** MIT Open Learning's **production infrastructure-as-code** — 59 ★, pushed 2026-11-18. The only open artefact this KB has found that shows how a large university actually *runs* Open edX in production rather than how to install it. |
| https://github.com/apereo/java-cas-client | 🔴 **CONJUNCTIVE: Apache-2.0 + JA-SIG BSD — CORRECTED `p913`, was `Apache-2.0`** (byte-read `master/LICENSE`, 2,321 B) | **Restored p896.** CAS client for JVM applications — 949 ★. 🟡 GitHub reports `NOASSERTION`; the text is Apache **and a second, separate BSD grant**. 🔴 **This repository is `p880`'s own documented control for conjunctive payloads** — `ingest/p880-licence-byteread.sh` names it in its header and reports `CONJUNCTIVE` — and the cell here recorded only the Apache half for 33 passes. The instrument was right; the cell was not. Institutional SSO is the first integration question in every higher-ed engagement. |
| https://github.com/apereo/phpCAS | Apache-2.0 | **Restored p896.** CAS client for PHP — 802 ★. The one that matters for **Moodle**, which is PHP. **Pushed 2026-06-30**, so pin it. |
| https://github.com/jitsi/jitsi-meet | 🔴 **CONJUNCTIVE: Apache-2.0 + MIT — CORRECTED `p913`, was `Apache-2.0`** (byte-read `master/LICENSE`, 12,596 B, `sha256₁₂ eae52e200cd8`; the payload is ~1.2 kB larger than a standard Apache-2.0 text and the excess is a second, MIT grant) | **Added `p901`.** Self-hostable live-classroom and conferencing platform — **30,255 ★ / 8,134 forks**, pushed 2026-11-18. **The largest permissive synchronous-delivery platform in open source**, and the only row in this file that was found by auditing against a *third-party* curated index rather than by search — it never self-describes as education, so every `{education}`-qualified leg missed it. Pairs with the LMS rows for the synchronous half of a blended deployment. See `repos/trending.md` `901-R1`. |

## In-language education corpora — added `p903`

The localisation substrate. Every row **MIT, byte-read**, and **none of them was anywhere in this
tree** before this pass (checked against all 5,790 repository references in it). They came from the
Arabic/Persian/Hebrew/Turkish `gh api` leg that `agents/top.md` had carried as untried — see
`agents/trending.md` `903-F7` and `repos/trending.md` `903-R1`.

| Repo | Licence | Role |
|---|---|---|
| https://github.com/deeplearningturkiye/turkce-yapay-zeka-kaynaklari | MIT (`master/LICENSE`, byte-read 1,079 B) | **2,432 ★** — the Turkish-language deep-learning and ML education corpus, and the highest-star non-English education repository this base has measured. 🔴 **Idle since 2021-11-03: mine it, do not depend on it.** The asset is curriculum text in Turkish, which is the expensive part of a Türkiye engagement. |
| https://github.com/barnamenevisi/free-resources | MIT (`master/LICENSE`, byte-read 1,069 B) | **1,297 ★, pushed 2026-10-11 — permissive, in-language and actively maintained**, which is the rare combination. Persian-language archive of free programming-education resources. The in-language corpus for Persian-speaking engagements. |
| https://github.com/m7medVision/nakhlah.js | MIT (`main/LICENSE.md`, byte-read 1,064 B) | **25 ★, 6 forks, 1,395 KB** — an Arabic-language JavaScript learning platform. Small, and **the only permissively-licensed Arabic education *application* — not corpus — found in the entire channel.** Read it for its Arabic RTL learner-facing UI, which is the part that is slow to build and has no other open reference here. |

🔵 **Why these three sit in a section of their own.** The rest of this file is infrastructure —
platforms, servers, schedulers, model serving. These are **content and locale**, and the measurement
behind them is the reason the section exists: across four non-English channels, the popular,
permissive, maintained education assets are **corpora**, while the *agents* in those same languages
top out at **6 ★ and are mostly unlicensed**. That inverts the usual calculus for a localisation
engagement: **adopt the in-language corpus under MIT, build the agent tier**, because at the agent
tier in Arabic, Persian, Hebrew and Turkish there is nothing to adopt. 🔴 **Corrected `p921`:
that clause is true of the AGENT tier and this paragraph reasoned from it as if it were the
whole verdict.** At the **substrate** tier Turkish has
[`ahmetaa/zemberek-nlp`](https://github.com/ahmetaa/zemberek-nlp) — **1,379 ★, Apache-2.0
byte-read, pushed 2026-11-17** — and Arabic has
[`CAMeL-Lab/camel_tools`](https://github.com/CAMeL-Lab/camel_tools) (594 ★, MIT). Both are
larger than anything in the table above and both pass `918-R1`; see the `p921` section below.
🔵 The repair to the *method*, not just the cell: **name the layer in the verdict.** A tier is
two layers with opposite answers (`919-R1`), so "nothing to adopt" without a layer is a claim
this base cannot support. Same verdict `p894` reached
via `UniTime` and `p895` via `elimu-ai/webapp`, arriving from a third direction.

🔴 **The two that are deliberately not rows here.** https://github.com/MjeedBakr/Student-Success-Kit
(**67 ★**, the highest-star Arabic education repo in the channel) has **no licence on any of 12
byte-read paths**, and https://github.com/revolover00/Bakloriya-AI-SKILLS (300 units of Egypt's
national curriculum, 28 MB) has none either. A foundation is something a client build rests on;
neither can be vendored or shipped. Both are published as findings in `repos/trending.md`
`903-R1`/`903-R2`, which is where unusable-but-real belongs.

**118 foundational repos, all verified** (**109 through `p900`; `jitsi/jitsi-meet` added in `p901`; three in-language corpora added in `p903`; five added in `p904`** — the four-repository Brazilian national-curriculum cluster plus `Enola-AI`, every one of which had been logged in this KB's trending history between 12 and 40 times without ever being shelved), counted programmatically across the fifteen sections
of this file rather than asserted — the previous standing figure of "47" was stale and nobody
had recounted it. **34 of the 109 were restored in `p896`** from
`archive/2026-11-18-pre-cleanup/repos-foundations.md`, after a shelf-vs-history diff showed they
had been carried on this shelf, deleted by the 2026-11-18 cleanup rewrite, and left unrecorded in
that pass's own list of removals. Every restored row was re-measured today on both channels;
**none of them 404s.** Raw diff: `evidence/shelf-vs-history-diff.2026-11-18-p896.tsv`.

## Language substrate for vernacular tutoring — added `p919`

🔵 **Why this is its own section and not a row in *In-language education corpora*:** a corpus is
material a tutor reads; this is the layer that makes the student's answer *parseable at all*. `p919`
found the distinction by measuring Thailand, where the education-agent tier is empty and this tier is
not — see `repos/trending.md` `919-R1`.

| Repo | Licence | Role |
|---|---|---|
| https://github.com/PyThaiNLP/pythainlp | 🟢 Apache-2.0 — byte-read `p919`, 11,357 B, `sha256₁₂ b40930bbcf80` | **Added `p919`. 1,175 ★, pushed 2026-11-13** — passes `918-R1`. Thai tokenisation, POS tagging, transliteration, spell-checking. 🔴 **Thai is written with no spaces between words**, so any tutor that marks free-text Thai cannot segment on whitespace: this is a precondition, not an optimisation. The only maintained permissive Thai NLP stack found. |

🟡 **Measured this pass and deliberately NOT shelved**, so the next pass does not re-discover them as
new: `vistec-AI/thai2transformers` (125 ★, Apache-2.0 byte-read, idle since **2023-11-06**) and
`OpenThaiGPT/openthaigpt` (121 ★, **Apache-2.0 by byte-read though `search/repositories` reports
`NOASSERTION`**, idle since **2023-05-26**). Both fail `918-R1` on recency by over three years.
🔴 `PyThaiNLP/pythainlp-corpus` (10 ★) is **`CC-BY-4.0` — a data licence, not a software grant**; it is
the corpus, not the library that loads it.

## The APAC language substrate, measured — added `p920`, discharging `919-G5`

`919-G5` recorded that the Mandarin, Japanese, Korean and Vietnamese tiers had been graded at the
**agent layer only** (`p918`), and predicted the substrate layer would be where they pass. It does.
**All four languages clear `918-R1` at this layer, and all four fail it at the agent layer** — the
`919-R1` split that Thailand produced is not a Thai peculiarity but the normal state of APAC.
Every grant below is byte-read this pass
([record](../evidence/apac-substrate-layer.2026-11-19-p920.tsv)).

| Repo | Lang | Licence (byte-read `p920`) | ★ / pushed | Role |
|---|---|---|---|---|
| https://github.com/hankcs/HanLP | ZH | 🟢 Apache-2.0 — 11,357 B, `sha256₁₂ c71d239df917` | **36,539 ★** / 2026-11-07 | **The largest permissive language substrate on this shelf in any language** — larger than every education *agent* this base holds except DeepTutor and OpenMAIC. Segmentation, POS, NER, dependency and semantic parsing, plus pinyin and simplified/traditional conversion. Branch is `doc-zh`, not `main` |
| https://github.com/messense/jieba-rs | ZH | 🟢 MIT — 1,101 B, `sha256₁₂ 92257c8d1c7a` | 996 ★ / 2026-10-15 | The maintained Rust port of `jieba`. 🔵 Reach for this rather than the original: `fxsjy/jieba` is **35,243 ★ and has not been pushed since 2024-08-21**, so the canonical Chinese segmenter fails `918-R1` on recency while its port passes |
| https://github.com/undertheseanlp/underthesea | VI | 🟢 Apache-2.0 — 10,765 B, `sha256₁₂ 05e32ccfed98` | 1,818 ★ / **2026-11-19** | Vietnamese NLP toolkit, pushed **today**. The only member of the Vietnamese tier that passes `918-R1` at all: `VnCoreNLP` (679 ★) is idle since 2023-02-12, `pyvi` (279 ★) since 2024-09-26, `vntk` (221 ★) since 2024-02-26 |
| https://github.com/bab2min/Kiwi | KO | 🟢 Apache-2.0 — 11,372 B, `sha256₁₂ 4070ef926941` | 810 ★ / 2026-11-16 | Korean morphological analyser. 🔵 **Use this, not KoNLPy** — see the licence finding below |
| https://github.com/ongjin/garu | KO | 🟢 Apache-2.0 — 11,358 B, `sha256₁₂ cfc7749b96f6` | 182 ★ / 2026-11-16 | Ultra-light Korean analyser that runs **in the browser via WASM on a 1 MB model**. 🔵 The one member of this whole section that puts the substrate on the *client*, which is what an offline or low-connectivity classroom needs |
| https://github.com/taishi-i/nagisa | JA | 🟢 MIT — 1,065 B, `sha256₁₂ fa2fb3121bd2` | 424 ★ / 2026-11-14 | RNN-based Japanese tokeniser. 🔵 **Self-contained**: unlike the MeCab wrappers it does not drag in a separately licensed dictionary — see the dictionary finding below |
| https://github.com/daac-tools/vibrato | JA | 🟢 **MIT *OR* Apache-2.0, disjunctive** — `LICENSE-MIT` 1,076 B, `sha256₁₂ d0104f0f2368` | 431 ★ / 2026-10-25 | Viterbi-based Japanese tokeniser. The disjunction is the licensee's choice, so this is the most permissive option in the tier |
| https://github.com/ku-nlp/jumanpp | JA | 🟢 Apache-2.0 — 11,357 B, `sha256₁₂ c71d239df917` | 413 ★ / 2026-10-13 | Juman++ morphological analyser, Kyoto University. Payload is byte-identical to HanLP's — stock Apache-2.0 |
| https://github.com/himkt/konoha | JA | 🟢 MIT — 1,067 B, `sha256₁₂ 9e818940bbfa` | 265 ★ / 2026-11-13 | Wrapper that lets you switch Japanese tokenisers behind one API. Useful for exactly the dictionary problem below |

### 🔴 Two grants on this tier that no index gets right

**`konlpy/konlpy` — `search/repositories` says `NOASSERTION`; the bytes say GPL-3.0-or-later.**
722 B at `master/LICENSE`, `sha256₁₂ a66980ac3c64`: *"either version 3 of the License, or (at your
option) any later version."* KoNLPy is **1,490 ★** and is the package nearly every Korean NLP course
teaches. 🔵 **A closed Korean tutor that imports it inherits GPL-3.0-or-later.** Use `Kiwi` or
`garu` (both Apache-2.0, both pushed this week) instead. It also fails `918-R1` on recency
(2023-08-28).

**`taku910/mecab` — the search channel says `NULL`, a root byte-read says `NO-LICENCE-FILE-FOUND`,
and the repository is tri-licensed.** The grant lives at `mecab/COPYING` (240 B): *"released under
any of the GPL (see the file GPL), the LGPL (see the file LGPL), or the BSD License (see the file
BSD)."* All three payloads are present — `mecab/GPL` 18,009 B (GPL-2.0), `mecab/LGPL` 26,428 B
(LGPL-2.1), `mecab/BSD` 1,602 B. 🔵 **You may take it under BSD-3-Clause, so a closed Japanese
build is permitted** — but only a *subtree* read tells you that. This is `p382`'s subtree-grant class
reproduced on the engine sitting under most of the Japanese tier
([record](../evidence/ja-dictionary-grants.2026-11-19-p920.tsv)).

### 🔴 And the Japanese dictionary is a different work, with a different owner and a different grant

A MeCab-family tokeniser does nothing without a dictionary — `fugashi`'s own README states
*"fugashi requires a dictionary"* — and the dictionary is licensed separately from both the engine
and the pip package that ships it:

| Artefact | Grant | Bytes |
|---|---|---|
| `polm/unidic-lite` → `LICENSE` | MIT (README adds: *"MIT or WTFPL, as you prefer"*) — and it covers **the packaging code only** | 1,051 B |
| `polm/unidic-lite` → `LICENSE.unidic` | 🔴 **BSD, © 2011-2017 The UniDic Consortium** — this is what governs the *data* you actually install | 1,515 B, `sha256₁₂ d2cfdec25d7a` |
| `taku910/mecab` → `mecab-ipadic/COPYING` | 🔴 **NAIST / ICOT bespoke — not an OSI licence.** Requires the NO WARRANTY section to travel with every copy, modified or not | 3,795 B |
| `taku910/mecab` → `mecab-jumandic/COPYING` | 🔴 Bespoke, © 2005 **University of Tokyo** — a third owner again | 1,435 B |

🔴 **`LICENSE.unidic` is invisible to this base's own grant authority.** `ingest/p913-grant-authority.sh`
probes 25 filenames and none of them is a `LICENSE.<asset>` sibling, so the authority reads
`unidic-lite` as plain MIT and never sees the document that governs the dictionary. That is `T25`'s
*"the licence trap moved to the data and content assets"* reproduced inside the Japanese substrate,
and it is registered as `920-G1`.

🟡 **The deliverability consequence, stated plainly.** The JA packaging tier fails `918-R1` even
though the tokenisers pass: `polm/unidic-lite` is **52 ★ and last pushed 2020-09-01**,
`polm/unidic-py` is 114 ★ and idle since 2025-02-26, and `polm/ipadic-py` (25 ★) carries **no licence
file at all**. 🔵 For a closed Japanese build, prefer `nagisa` (self-contained, MIT) or `vibrato`
(MIT *or* Apache-2.0) over the MeCab + UniDic chain, and if you need MeCab, take the **BSD** arm and
vendor the dictionary licence alongside it.

## The vernacular substrate across ten tiers — added `p921`, discharging `920-G4`

`p921` extended the measurement to **Turkish, Arabic, Indonesian, Indic and Portuguese** and graded
all ten measured tiers against `918-R1` from generated output
([grading](../evidence/substrate-918R1-grading.2026-11-19-p921.tsv),
[grants](../evidence/vernacular-substrate-layer.2026-11-19-p921.tsv)). Every grant below is
byte-read.

### 🟢 Adopt these

| Repo | Lang | Licence (byte-read `p921`) | ★ / pushed | Role |
|---|---|---|---|---|
| https://github.com/ahmetaa/zemberek-nlp | TR | 🟢 **Apache-2.0** — 572 B notice, `sha256₁₂ c55ac4a942b0`. 🔴 `search/repositories` reports **`NOASSERTION`** | **1,379 ★** / 2026-11-17 | Turkish morphology, tokenisation, spelling correction, normalisation and NER, on the JVM. **The largest Turkish-language NLP asset this base has measured in any category**, and larger than every Arabic/Persian/Hebrew/Turkish *education* artefact in the corpora section above. 🔵 Turkish is agglutinative: surface forms explode, so a tutor that marks free-text Turkish needs a morphological analyser the way a Thai tutor needs a segmenter |
| https://github.com/CAMeL-Lab/camel_tools | AR | 🟢 MIT — 1,087 B, `sha256₁₂ 7a3ef160e895` | 594 ★ / 2026-10-14 | Arabic morphological analysis and disambiguation, dialect identification, sentiment, NER, diacritisation and orthographic normalisation, from NYU Abu Dhabi. **Permissive, maintained, academically maintained rather than vendor-maintained** |
| https://github.com/otuncelli/turkish-stemmer-python | TR | 🟢 Apache-2.0 — 11,344 B, `sha256₁₂ 511c590688e4` | 232 ★ / 2025-02-26 | 🟡 **Fails `918-R1` on recency (631 d).** Listed because it is pure-Python where `zemberek` is JVM: if the deployment cannot carry a JVM, this is the fallback and it is a **frozen** one |

🔴 **Not adoptable, and named so a later pass does not re-propose it:**
https://github.com/vngrs-ai/vnlp (291 ★, Turkish) is **AGPL-3.0** — byte-read, 34,523 B,
`sha256₁₂ 8486a10c4393`. A hosted tutor that calls it inherits the network-use disclosure duty.

### 🔴 Measured and empty — the three tiers with no substrate to adopt

| Tier | Top member | ★ | Grant | Idle | Why it is listed |
|---|---|---|---|---|---|
| **ID** Indonesian | `IndoNLP/indonlu` | 659 | Apache-2.0 | **733 d** | 🟡 Nearest miss in the whole measurement: `har07/PySastrawi` (366 ★, MIT) is idle **182 days** — two days outside the window. **Re-probe it first.** `Wikidepia/indonesian_datasets` (131 ★) has **no licence file** |
| **HI/Indic** | `goru001/inltk` | 838 | MIT | **1,034 d** | 🔴 `AI4Bharat/indicnlp_catalog` — **641 ★, the catalogue the field points newcomers at — carries no licence file on any of 25 probed paths**. `IndicTrans2` (497 ★, MIT) is the freshest at 412 days idle |
| **PT** Portuguese | `ajdavidl/Portuguese-NLP` | 375 | 🔴 **none — both channels**: `search` reports `NULL` and the authority finds no licence file on any of 25 names over 4 branches | 147 d | A curated **list**, not a library. The only maintained member is https://github.com/bretttolbert/verbecc (106 ★, **LGPL-3.0** byte-read from its title block, 7,652 B, `sha256₁₂ e3a994d82e64`) — a verb conjugator for five Romance languages. `Nkluge-correa/Tucano` (86 ★, Apache-2.0) is idle 268 days |

🔴 **`921-R1` IS RETIRED — tested `p922` on ten tiers it had never seen and scored 4 of 10.**
Khmer and Lao have no word spacing and are **dead**; Tagalog, Czech and Bengali tokenise on
whitespace and are **alive**. Do **not** carry the paragraph below into a proposal — carry the
measured table in *"Twenty tiers"* instead. It is kept here, struck, because a retracted rule that
is deleted is a rule the next pass re-derives. Account: `agents/trending.md` `922-F1`.

> 🔵 ~~**`921-R1`, the rule these ten tiers fall into, and it is the part to carry into a proposal.**~~
> ~~A vernacular substrate stays maintained **exactly where whitespace and a regex cannot produce
> model-ready tokens** — no word spacing (ZH, JA, TH), syllable spacing (VI), or agglutinative/
> clitic-heavy morphology (KO, TR, AR). Where tokenisation is easy (ID, HI, PT) the stacks have been
> absorbed by multilingual models and left idle.~~ 🟢 **Still true and still load-bearing:**
> *speaker population and market size predict nothing here* — Bengali at 270 M and Basque at 750 k
> land on opposite sides of the line from the one their size implies.

## Twenty tiers, measured — added `p922`, discharging `921-G3` and `921-G5`

`p922` tested `921-R1` on **ten tiers chosen to break it** and it broke
([grading](../evidence/substrate-falsification.2026-11-19-p922.tsv),
[pre-registration](../evidence/prereg.2026-11-19-p922.md)). A successor hypothesis, pre-registered
before the legs ran, scored **1 of 4** and is retired on the same pass. 🔵 **This file therefore
publishes the table and no mechanism.** Use it as a lookup; do not extrapolate it to an unmeasured
language, because two attempts to say *why* have now failed out of sample.

🟢 **`922-R1` — the role test `921-G3` asked for, now binding on every tier verdict.** A tier passes
`918-R1` only if the passing member is the tier's **general** artefact — not an adjacent
single-purpose tool, not a curated catalogue — and a copyleft pass is published as
**`DELIVERABLE — COPYLEFT`** rather than counted as adoptable. It re-grades Portuguese from
DELIVERABLE to **NOT** (it passed only on a 106 ★ LGPL-3.0 verb conjugator) and it excludes
Khmer's and Hungarian's largest members, which are ungranted *awesome* lists.

| 🟢 **DELIVERABLE — adopt the named stack** | 🔴 **NOT DELIVERABLE — budget a multilingual model + your own eval set and glossary** |
|---|---|
| ZH · JA · TH · VI · KO · TR · AR · **FI · HU · TL · CS\*** · **AM · BN** | ID · HI · **PT**\*\* · **KM · LO · SW · EU** |

\* Czech is **weak copyleft** (MPL-2.0, file-level). \*\* Portuguese re-graded by `922-R1`.

### 🟢 Adopt these — new rows, every grant byte-read `p922`

| Repo | Lang | Licence (byte-read) | ★ / pushed | Role |
|---|---|---|---|---|
| https://github.com/sagorbrur/bnlp | BN | 🟢 **MIT** — 1,069 B, `sha256₁₂ 643fa15c5813` | **313 ★** / 2026-10-31 | Bengali tokenisation, embedding, POS, NER and a sentencepiece model. **The largest permissive vernacular stack this base has found outside East Asia and Turkey**, and it exists in a tier both published rules predicted would be dead. Bangladesh and West Bengal are ~270 M speakers |
| https://github.com/ufal/udpipe | CS | 🟡 **MPL-2.0** — 16,725 B, `sha256₁₂ 1f256ecad192`. 🔴 Published as a bare `MPL` until `922-F3` | **426 ★** / 2026-06-11 | Tokenise + tag + lemmatise + dependency-parse, trained on Universal Dependencies, from ÚFAL at Charles University. Covers Czech and **~100 other UD treebanks from one binary**, which is why it is the row to reach for in any Central/Eastern European engagement. 🟡 **Weak, file-level copyleft: modifications to MPL files must be published, your own files need not be.** 161 days idle — inside `918-R1` with 19 days of margin, so **re-probe it before it is quoted in a proposal** |
| https://github.com/huspacy/huspacy | HU | 🟢 Apache-2.0 — 11,347 B, `sha256₁₂ 04108063fd07` | 194 ★ / **2026-11-16** | Industrial-strength Hungarian for **spaCy** — tokenisation, lemmatisation, POS, morphology, dependency parsing, NER, word vectors. Drops into an existing spaCy pipeline, which makes it the cheapest substrate row in this section to integrate |
| https://github.com/mikahama/uralicNLP | FI | 🟢 Apache-2.0 — 11,353 B, `sha256₁₂ 82727434fd5f` | 101 ★ / **2026-11-13** | Morphological analysis, generation, lemmatisation and dictionaries for Finnish **and ~30 other Uralic and endangered languages** via Giellatekno/HFST. 🔵 The breadth is the point: one dependency covers Finnish, Sámi and Estonian for a Nordic public-sector engagement |
| https://github.com/ljvmiranda921/calamanCy | TL | 🟢 MIT — 1,095 B, `sha256₁₂ 09da5a2dfb62` | 77 ★ / 2026-10-05 | Tagalog/Filipino NLP pipelines for spaCy, trained on Universal Dependencies and TLUnified. 🔴 **This base predicted this tier was dead.** The Philippines is a major APAC delivery and BPO market; the stack is MIT and maintained |
| https://github.com/sefineh-ai/Amharic-Tokenizer | AM | 🟢 MIT — 1,069 B, `sha256₁₂ 83e775edbdd9` | 99 ★ / 2026-09-24 | Tokenisation for Amharic (Ge'ez script). **The only member of the Ethiopian tier that passes `918-R1`**, and the substrate layer's core artefact rather than an adjacent tool — which is what `922-R1` requires |
| https://github.com/flammie/omorfi | FI | 🔴 **GPL-3.0** — 35,140 B, `sha256₁₂ 39ebd7598688`, read through a **7-byte `LICENSE` pointer stub** (`922-F5`) | 108 ★ / 2026-08-24 | Open morphology for Finnish — the fuller analyser where `uralicNLP` is the broader one. 🔴 **`DELIVERABLE — COPYLEFT`: adopt `uralicNLP` for a client deliverable and reach for this only where the GPL is acceptable.** `search/repositories` reports it `NOASSERTION`; both channels were wrong about this repository, in different ways, at the same time |

### 🔴 Measured and empty — four more tiers with nothing to adopt

| Tier | Best member | ★ | Grant | Why it fails |
|---|---|---|---|---|
| **KM** Khmer | `VietHoang1512/khmer-nltk` | 86 | 🟢 Apache-2.0 | **247 days idle.** The only live ≥50 ★ member is `seanghay/awesome-khmer-language` (207 ★) and it has **no licence file**; `seanghay/KhmerOCR` (60 ★, MIT) is 280 days idle *and* single-purpose |
| **LO** Lao | `wannaphong/LaoNLP` | **35** | 🟢 Apache-2.0 | Fails on **stars alone** — it is maintained (2026-09-23) and permissive. Nothing else in the tier reaches 20 ★ across two legs. 🔵 The cheapest tier on this shelf to *fund*: one engagement's contribution would carry it |
| **SW** Swahili | `tomeliud/…Swahili-News-Classification-` | **9** | — | 🔴 **The tier tops out at 9 ★ across THREE legs** (`p924` added a second query shape: `gatimartin/SwahBERT` 5 ★ **no licence file**, idle since 2022-07-15; `mary-africa/marynlp` 0 ★ Apache-2.0, idle since 2022-05-16). ~200 M speakers across East Africa and the most extreme measured absence in this base after Mexico's 2 ★ |
| **EU** Basque | `hitz-zentroa/latxa` | 38 | 🟢 MIT | **339 days idle**, and `p924`'s second query shape returned **no GitHub repository of any kind** — only IXA/UPV-EHU and LINDAT institutional pages. 🔴 The hardest measured nil on this shelf. 🔵 The sharpest case against institutional explanations: the IXA/HiTZ group is one of Europe's longest-funded NLP centres and its largest repository, `GoLLIE` (445 ★, Apache-2.0), is an **English** information-extraction model |

### 🟢 `p924` — Czech is maintained *and* not deliverable, and the Amharic catalogue is granted

| Repo | Tier | ★ | Grant — byte-read | Pushed | `923-R1` role |
|---|---|---|---|---|---|
| https://github.com/EthioNLP/Ethiopian-Language-Survey | **AM** Amharic | 17 | 🟢 **MIT** — 1,103 B, `sha256₁₂ e268928bea59` (`search` agrees) | 2025-06-04 | **catalogue** — indexes the tier, does not implement it |
| https://github.com/czcorpus/kontext | **CS** Czech | 80 | 🔴 **GPL-2.0** — 17,989 B | **2026-11-12** | 🔴 **fails** — corpus-search front-end, not the tier's general artefact |
| https://github.com/czcorpus/manatee-open | **CS** Czech | 1 | 🔴 GPL-2.0 | 2026-11-03 | 🔴 fails — search engine, 1 ★ |
| https://github.com/czcorpus/cnc-tskit | **CS** Czech | 1 | 🟢 Apache-2.0 — 11,357 B | 2026-09-29 | 🔴 fails — utility belt, 1 ★ |
| https://github.com/yonasab12/amharicNLP | **AM** Amharic | 10 | 🔴 **an 11-byte file reading `MIT License` — a name, not a grant**; `search` says `NOASSERTION` and is right | 2026-09-15 | fails on stars and grant |

🔵 **The Czech verdict this base could not previously state.** `ufal/udpipe` (426 ★, MPL-2.0) crosses
`918-R1`'s 180-day line on **2026-12-08** (`922-G4`). The Czech National Corpus organisation is
**actively maintained** and every member **fails `923-R1`'s role test**. So from 2026-12-08 the tier
is **`NOT DELIVERABLE` at the general-artefact layer while remaining alive** — two different facts,
separable only because `921-F3` requires a verdict to name its layer.

🟢 **`922-R2`'s denominator moves: 21 catalogues byte-read, 13 ungranted, 8 granted.** The Amharic
catalogue is the second *small* granted one after `wannaphong/Awesome-Lao-NLP` (19 ★, MIT) —
consistent with `922-R2`'s direction, and leaving its sharp half where `923-F1` refuted it.

🔴 **`922-R2` — the national catalogue is the tier's largest asset and it has no grant.** Four of
five byte-read: `AI4Bharat/indicnlp_catalog` 641 ★, `banglakit/awesome-bangla` 580 ★,
`oroszgy/awesome-hungarian-nlp` 287 ★, `seanghay/awesome-khmer-language` 207 ★ — **none carries a
licence file on any of 25 probed paths**. The counter-example is `wannaphong/Awesome-Lao-NLP`
(19 ★, 🟢 MIT) and it is the smallest. 🔵 This is a property of a *filetype*, not a fitted
mechanism: a curated index is written as documentation and published without anyone deciding it is
software. It matters because **the curation is the deliverable** — it is the first asset a
localisation engagement copies from.

## The topic-qualified substrate tier — added `p925`

🟢 **Eight permissive repositories this base had never held**, all surfaced by GitHub's **topic**
index after forty-four passes of English *prose* legs returned nothing (see `agents/top.md`
`925-F1`). Every grant below was **byte-read** from `raw.githubusercontent.com` on 2026-11-19, with
byte size and `sha256₁₂` recorded so a later pass can detect an edit without re-reading the text.

| Repo | Licence (byte-read) | ★ | Role |
|---|---|---|---|
| https://github.com/inducer/relate | **MIT/X Consortium** (1,145 B, `66ff89ebf05f`) | 439 | 🟢 **RELATE — a university courseware platform**: Django, PyPI-released as `relate-courseware`, run in production for engineering teaching, with versioned course content in git and automatic grading. 🔴 **The search channel reports this repo as `NOASSERTION`** because its licence file opens with the prose line *"RELATE is licensed to you under the MIT/X Consortium license"* rather than the canonical MIT header — an SPDX detector keyed on the first line misses it. See `925-F4`: **this base would have skipped a 439-★ permissive courseware platform on a licence false negative.** |
| https://github.com/tutors-sdk/tutors | MIT (1,088 B, `4800b7fa4014`) | 125 | **Tutors** — an open learning *web toolkit* rather than an LMS: course content authored as a folder structure, rendered by a reader app, published to `tutors.dev`. 🔵 The content-as-filesystem model is the cheapest seam on this shelf for an agent to write into, because there is no database to go through. |
| https://github.com/haxtheweb/haxcms-php | Apache-2.0 (11,362 B, `b662f44e55e8`) | 130 | **HAXcms** — build and manage a *universe of microsites* with **no database**, PHP backend, Lit web components. 🟢 Carries an **OpenSSF Scorecard badge** and a `repostatus: active` badge — the only row added this pass with a published supply-chain posture. 🔵 Database-free microsites is the right substrate for per-course or per-cohort sites that an agent generates and discards. |
| https://github.com/pacewisdomhq/TutorLoom | Apache-2.0 (11,362 B, `a89039268428`) | 98 | 🟢 **Self-hosted, multi-tenant LMS** — Django 6 + DRF + React, course builder, trainer and student portals, progress tracking, CI badge green. **Multi-tenancy under a permissive grant is the gap in `verticals/solutions.md`'s LMS tier**: Moodle is GPL-3.0, Open edX and Canvas are AGPL-3.0, and Artemis/Kolibri/OpenOLAT are permissive but single-tenant by design. |
| https://github.com/iblai/lms | MIT (1,063 B, `f1269b7b2313`) | 88 | **ibl.ai/lms** — self-described *agentic* LMS: skills/competency discovery, credential tracking, workforce development. Next.js 15 + React 19 + Tauri, so it ships as a desktop app as well as a web app. 🔵 The competency graph, not the course list, is the primary object — which is the shape `intel/trends.md` `T26` predicted. |
| https://github.com/onemnemo/mnemo | 🔴 **AGPL-3.0** (34,524 B, `8d56b405468a`) — **RELICENCIADO**, esta casa publicaba `Apache-2.0 (11,326 B, 62e02db7f9a1)` (`p1141`) | 133 | **Mnemo** — a study application on Photino X + .NET 10. 🔵 The only .NET artefact on this shelf, which matters for a client estate that is Microsoft-standardised and will not take a Python or Node runtime. |
| https://github.com/SJRiz/pytogether | 🔴 **AGPL-3.0** (34,523 B, `0d96a4ff68ad`) — **RELICENCIADO**, esta casa publicaba `MIT (1,073 B, 7d90ce36bb2a)` y ningún peldaño sirve ya ese texto (`p1141`) | 262 | **pytogether.org** — a fully browser-based **collaborative** Python IDE: real-time editing, live drawing on a shared canvas, voice chat. 🟢 Pairs directly with the assessment tier: a classroom coding session that a grading agent can observe without an install on the student's machine. |
| https://github.com/langx/langx | **BSD-3-Clause** (1,520 B, `19ec8f98fa19`, **non-endorsement clause present, no advertising clause**) | 111 | **LangX** — language-exchange app, Expo mobile/web + Fastify + MongoDB Atlas. 🔵 **Structurally confirmed 3-clause, not 4-clause**, which is the distinction `p924`'s `924-F1` found the grant authority could not make: 3-clause is GPL-compatible, 4-clause is not. The non-endorsement obligation survives into any branded derivative a client ships. |

### 🔵 Also verified this pass and deliberately *not* shelved

| Repo | ★ | Grant (byte-read) | Why it is here and not above |
|---|---|---|---|
| https://github.com/Azure/Moodle | 186 | MIT (1,090 B, `91f7258203fd`) | Deployment tooling for scalable Moodle clusters on Azure — **MIT templates wrapping a GPL-3.0 application**. Genuinely useful and genuinely permissive, but it is infrastructure-as-code for someone else's LMS, so it belongs beside the Moodle row in `verticals/solutions.md`, not on the substrate shelf. |
| https://github.com/microsoft/o365-moodle | 216 | GPL-3.0 (35,147 B, `8ceb4b9ee5ad`) | Microsoft 365 / Entra ID plugins for Moodle. 🔵 **Byte-identical licence file to `ucfopen/UDOIT`** — same `sha256₁₂` — which is the expected result for two canonical GPL-3.0 texts and a useful control on the read method. Copyleft, so `DELIVERABLE — COPYLEFT` at best. |
| https://github.com/learning-commons-org/knowledge-graph | 169 | 🔵 split: **code MIT, data per-dataset** (5,789 B, `d849ffef4f98`) | The data layer this tier most needs, and the one row that **cannot carry a licence cell** — its datasets run across *Open*, *Open+Gated* and *Gated* tiers and the licence says in terms that the gated ones are **not** covered by CC BY 4.0, CC0 "or any other open license referenced here". Adopting it means reading per dataset, every time. |

## National-curriculum data as an agent substrate — added `p904`

The substrate a curriculum-aligned product stands on, and the first cluster in this file that a
studio can hand to a client's procurement team unchanged. All five rows came from the Spanish- and
Portuguese-language `gh api` leg that no pass had run before `p904`; **all five had been logged in
`agents/trending.md` and `repos/trending.md` between 12 and 40 times and none had ever been given a
row on any shelf.** Licences byte-read, including **inside the data directories**, which is where
the grant for the actual asset turned out to live.

| Repo | ★ | Licence (byte-read) | Role |
|---|---|---|---|
| https://github.com/bncc-dev/bncc-dados | **26** | 🔴 **MIT** (`main/LICENSE`, 1,092 B) for `pipeline/` **and CC BY 4.0** (`main/dados/LICENSE.md`, 1,583 B) for the data | **The anchor.** Brazil's Base Nacional Comum Curricular as verified structured data: **1,721 learning objectives** — 1,580 across the three stages of basic education plus **141 from the Computing supplement** (Parecer CNE/CEB 2/2022) — in JSON, with SQLite, SQL-dump and CSV derivatives. **Per-record provenance** (`fonte` and `localizador_pdf`, the page of the official document where each text was checked), **character-by-character verification** against the homologated MEC PDF (claimed 1,580/1,580 and 141/141), a completeness proof by code sweep, a reproducible `pipeline/` with CI that fails any change breaking it, JSON Schema draft 2020-12, interpretation decisions documented in `DECISOES.md`, and an archived release carrying **DOI `10.5281/zenodo.21625233`**. Ships **`llms.txt`** with an explicit agent data contract: use official codes as keys, **never invent codes or skill texts**, cite the source on each record. 🔵 Rights held by **Profy Tecnologias Educacionais Ltda** (Brasília); the CC BY grant covers the compilation and curation, because the BNCC's normative texts are official state acts and **not copyrightable** under art. 8º, IV of Lei 9.610/1998 — a licence analysis a studio can reuse verbatim for another country. |
| https://github.com/bncc-dev/bncc-pacotes | **10** | 🔴 **MIT** code + **CC BY 4.0** embedded data + **name and visual identity not licensed** (`main/LICENSE`, 1,299 B) | The dataset consumable in one line: **npm and PyPI packages with the data embedded (works offline)**, plus an MCP worker. The hosted endpoint is `mcp.bncc.dev` on Cloudflare and the same server runs locally via `npx -y @bncc/mcp`, so **no dependency on the maintainer's infrastructure is required**. Data is synced from a pinned `bncc-dados` commit with `data-version`, source commit and SHA-256 checksums recorded per package. 🔴 **Three licence axes in one repository, and the npm tarball and PyPI wheel each carry MIT code and CC BY data in the same artefact** — `intel/trends.md` **T27**. |
| https://github.com/eumakerdev/bncc_api | **17** | **MIT** (`main/LICENSE`, 1,081 B) | An **independent** REST API over the same curriculum — 1,700+ objectives, semantic search that returns official codes as citations. Separate maintainer (Fábio Santana / EuMaker), pushed **2026-11-16**. 🔵 Two independent consumption tiers over one national curriculum is what makes this a substrate rather than a project: if either maintainer stops, the other path still works. |
| https://github.com/bncc-dev/bncc-benchmark | **12** | 🔴 **MIT** (`harness/`, `test/`) + **CC BY 4.0** (items, results, methodology) | **The acceptance test.** An open LLM-hallucination benchmark over the national curriculum: round `oficial-seca-2026-09`, release `v0.3.0`, **19 models × 900 responses with all 17,100 raw responses published**. Faithful reproduction of official objective text runs **88% → 3%** across models; acceptance of codes verified not to exist runs **0% → 42%**. 🔵 **The harness is MIT and designed to be re-run** — which is what makes it usable as a client-facing gate rather than a citation (`compose/patterns.md` **P23**). 🟡 **Vendor benchmark**: published by the same organisation that maintains the dataset and the hosted MCP endpoint whose grounding it reports as fixing the problem. Raw data and methodology are published, so re-run it rather than cite it. 🟡 Its repository *description* still says "15.300 respostas de 17 modelos"; the README and release say 19 and 17,100. |
| https://github.com/HuemulSolutions/Enola-AI | 1 | **BSD-3-Clause** (`main/LICENSE`, 1,503 B) | Spanish-language GenAI validation and monitoring platform (Huemul Solutions, Chile) — tracks robustness and behaviour of deployed GenAI. Listed because it is **the only licensed Chile-origin entry this KB has found** and because governance tooling in Spanish has no other candidate. 🔴 **Dormant: not pushed since 2024-12-31, 1 ★, 0 forks.** Read it as evidence that the niche is unoccupied, not as a dependency; for production metering and observability use the rows under *Usage metering* and *Evaluation* above. |

🔵 **Why this sits in its own section, and what it generalises to.** `p903` found Egypt's entire
approved national curriculum published as an agent skill tree with **no licence on any of 12 paths**
(`revolover00/Bakloriya-AI-SKILLS`). `p904` found Brazil's published with **a dual grant, per-record
provenance, a reproducible pipeline, a DOI and a machine-readable agent contract**. Same structural
move — `intel/trends.md` **T26**, the unit of publication shifting from the application to the
agent-addressable curriculum corpus — and opposite rigour. **The shift is not inherently a licence
trap; it is a licence trap when nobody does the work.** For an engagement in any country with a
published national curriculum, `bncc-dados` is the reference specification for what "done
properly" looks like, and `compose/patterns.md` **P22** is how to produce it so the client owns the
grant.

🔴 **The gate this cluster broke.** `bncc-dados` reports SPDX `MIT` and byte-reads MIT **at its
root** — and the dataset a studio actually consumes is **CC BY 4.0**, with an attribution
obligation, licensed in `dados/LICENSE.md`, a path this file's 12-path root probe never looks at.
The three `NOASSERTION` rows above are the same failure from the other side: their root `LICENSE` is
a **Portuguese-language index to two further licence files**, which GitHub's detector cannot
classify. New gate **`904-G1`** — *when the payload is data or content, probe the payload directory
and the split-licence index names before recording any SPDX value* — is in
`compose/patterns.md` `G1` and `agents/trending.md` `904-F4`.

🔴 **Not rows here, deliberately.** https://github.com/namerico/antigravity-education-kit (**6 ★**, a
modular Portuguese-language agent framework for education — tutors, content creators, assessors) has
**no licence on any of 12 byte-read paths**, and neither do `jmgrd98/simulei-enem` (6 ★),
`Raullize/AprovaAI` (3 ★) or `Luan-zanardo/StudyMind` (3 ★). A foundation is something a client build
rests on. They are published as findings in `repos/trending.md` `p904`.

## The TU Munich Artemis estate — permissive teaching infrastructure, restored in `p896`

`agents/top.md` carries `edutelligence` and `Pyris`, and this file carries `Artemis` and `Ares`,
because TU Munich is the one university shipping a **permissively licensed, production** teaching
stack. The rest of that estate was on this shelf and was dropped by the 2026-11-18 cleanup. It is
the only worked example in open source of an LMS, its AI services, its native clients and its
deployment automation all under MIT.

| Repo | Licence | Role |
|---|---|---|
| https://github.com/ls1intum/Apollon | MIT (`main/LICENSE`, byte-read 1,091 B) | **UML modelling editor** — 106 ★, pushed 2026-11-18. The largest of the restored TUM rows. Embeddable diagram editing with a model you can grade programmatically, which is what makes **diagram assessment** tractable at all. |
| https://github.com/ls1intum/artemis-android | MIT | Native Android client for Artemis, 13 ★, pushed 2026-11-18. |
| https://github.com/ls1intum/artemis-ios | MIT | Native iOS client for Artemis, 13 ★, pushed 2026-11-16. |
| https://github.com/ls1intum/artemis-ansible-collection | MIT | Ansible collection that deploys Artemis, 8 ★, pushed 2026-11-18. **Read this before quoting a self-hosting estimate.** |
| https://github.com/ls1intum/standardized-competency-catalog | MIT | Standardised competency catalogue, 1 ★, pushed 2026-03-01. Small, but it is the vocabulary a competency-aware tutor needs and most projects invent badly. |

## Integration code written by the institutions that run the platforms — restored in `p896`

A distinct and under-used class: not products, but the glue universities wrote for their own
estates and published. It is the closest thing to seeing a client's problem already solved, and
every row is permissive or ECL.

| Repo | Licence | Role |
|---|---|---|
| https://github.com/UniversityOfHelsinkiCS/sis-importer | MIT (byte-read 1,111 B) | **Student-information-system importer** — the SIS seam this KB repeatedly calls its largest gap, written by a university that had to solve it. 1 ★, pushed 2026-11-16. |
| https://github.com/UniversityOfHelsinkiCS/suoritustarkistin | MIT | Completion/credit-registration service against the SIS, pushed 2026-11-17. |
| https://github.com/UniversityOfHelsinkiCS/sis-ns-manager | Apache-2.0 | SIS namespace management, pushed 2026-11-10. |
| https://github.com/KTH/canvas-api | MIT | KTH's Node.js client for the **Canvas** API, 10 ★, pushed 2026-11-16. Maintained against a live production estate. |
| https://github.com/AaltoGIS/classroom-grader | BSD-3-Clause | Aalto's grading automation, pushed 2026-11-09. |
| https://github.com/kyoto-u/comfortable-sakai | Apache-2.0 | Kyoto University's browser extension improving **Sakai** usability, 25 ★. 🔴 **Last push 2023-03-15** — carried as evidence of the pattern, not as a dependency. |
| https://github.com/cilt-uct/sakai-skin-vula | ECL-2.0 (byte-read 11,120 B) | University of Cape Town's Sakai theme (*Vula*), pushed 2026-06-03. **The one African university estate this KB has found publishing its LMS integration code**, and it is properly licensed. |
| https://github.com/cilt-uct/tsugi-migrate-to-brightspace | Apache-2.0 | UCT's LTI-based migration tooling toward Brightspace, pushed 2026-10-22. Migration is the commonest real engagement; this is someone's actual migration. |
| https://github.com/cilt-uct/tsugi-request-gradebook-upload | Apache-2.0 | UCT LTI tool for gradebook upload requests, pushed 2026-10-06. |

## Teaching-grade reference implementations — restored in `p896`

Not education *platforms*: systems built to be **read** by students. They matter to a studio for
one reason — when an engagement includes curriculum, these are the permissively licensed
artefacts a course can be built around, and they are maintained by the departments that teach it.

| Repo | Licence | Role |
|---|---|---|
| https://github.com/cmu-db/bustub | MIT (byte-read 1,075 B) | Carnegie Mellon's educational RDBMS — **5,171 ★**, pushed 2026-11-13. The largest restored row in this file by an order of magnitude, and the reference artefact for database teaching worldwide. |
| https://github.com/RWTH-OS/eduOS-rs | **`MIT/Apache-2.0` (disjunctive — licensee chooses)** | RWTH Aachen's teaching operating system in Rust — 493 ★, pushed 2026-10-04. 🔴 **Cell corrected in `p928`.** It read `Apache-2.0`, a single value, although **`p913` itself recorded this repo as `DUAL-MIT-OR-Apache-2.0`** in the adjudication table below. The finding was made and never reached the row a reader acts on. `Cargo.toml@main` declares `license = "MIT/Apache-2.0"`, byte-read `p928`. **Take it under MIT if you need GPL-2.0 compatibility or want to avoid the Apache patent clause** — publishing only the Apache half silently removes that choice. |

## The verifiable-credential and digital-wallet tier — added `p917`, discharging `916-G4`

🔵 **Read this header before reading the table.** `916-G4` recorded three irreconcilable sizes for
this tier (**2**, **6**, **11**) and ordered that no count be published until the union was
measured. Measured over all eight prescribed shapes, the distribution is the answer and the union
is not: every *education-named* shape returns 1–12, while the two shapes that name a **standard or
a programme** return **85** (`OpenID4VCI`) and **252** (`europass`). The tier was never small. It is
**not built out of education repositories at all** — it is general-purpose identity infrastructure
on which education credentials are one vertical, so an education-named query cannot see it. Full
leg table at `repos/trending.md` `917-R1`.

🔴 **Why an education KB carries an identity tier.** Micro-credentials were the one 2026 trend every
regional WebSearch leg returned independently, and **EMEA has a statutory driver the other regions
do not**: Europass plus eIDAS 2.0 make a learner-held, machine-verifiable diploma a compliance
target rather than a product idea. This is also the **most permissive tier this base has ever
shelved** — ten of eleven rows Apache-2.0 or BSD, every grant byte-read.

| Repo | Licence (byte-read `p917`) | Role |
|---|---|---|
| https://github.com/openwallet-foundation/multipaz | **Apache-2.0** (`LICENSE@main`, 11,358 B) | 🟢 Vendor-neutral SDK for digital credentials under the **OpenWallet Foundation** — 301 ★, pushed 2026-11-18. The anchor of the tier, and the one to start from when no jurisdiction is fixed yet. 🟡 Unplaced by region: the foundation is multi-national by charter |
| https://github.com/eu-digital-identity-wallet/eudi-lib-android-wallet-core | **Apache-2.0** (`LICENSE@main`, 11,357 B) | 🟢 **Official EU reference** wallet core, Android — 64 ★, pushed 2026-11-18. **EMEA** (README names the European Commission and eIDAS). When the client is an EU institution, this is the contract, not an interpretation of it |
| https://github.com/eu-digital-identity-wallet/eudi-lib-jvm-openid4vci-kt | **Apache-2.0** (`LICENSE@main`, 9,425 B) | 🟢 **Official EU** OpenID4VCI *issuance* library, Kotlin/JVM — 47 ★, pushed 2026-11-17. **EMEA**. The issuer half of a diploma-issuance design |
| https://github.com/eu-digital-identity-wallet/eudi-srv-pid-issuer | **Apache-2.0** (`LICENSE@main`, 9,425 B) | 🟢 **Official EU** PID/mDL issuer micro-service per OpenID4VCI — 43 ★, pushed 2026-11-06. **EMEA**. Deployable issuer to test a credential flow end to end |
| https://github.com/procivis/one-core | **Apache-2.0** (`LICENSE@main`, 11,340 B) | Issue, hold and verify credentials with **eIDAS 2.0** compliance — 163 ★, pushed 2026-11-10. 🟡 Unplaced: the README names the OpenWallet Foundation and eIDAS, neither of which is a country |
| https://github.com/procivis/one-wallet | **Apache-2.0** (`LICENSE@main`, 11,340 B) | Wallet over `one-core`: ISO 18013-5 mdocs, IETF SD-JWT VC, OID4VC, W3C VC — 153 ★, pushed 2026-11-10. 🟡 Unplaced |
| https://github.com/Sphereon-Opensource/OID4VC | **Apache-2.0** (`LICENSE@develop`, 11,347 B) | OpenID4VC modules split by role — issuer, holder, relying party — 93 ★, pushed 2026-07-03. 🔵 Grant read on `develop`, not `main`: the default branch is `develop` and a `main`-only probe would have reported it ungranted |
| https://github.com/a-sit-plus/vck | **Apache-2.0** (`LICENSE@main`, 11,358 B) | **Kotlin Multiplatform** W3C VC Data Model, SD-JWT and ISO 18013-5 — 77 ★, **pushed 2026-11-19**. **EMEA** (README names the European Commission and the European Union). One codebase across Android, iOS and JVM |
| https://github.com/wwWallet/wallet-frontend | **BSD** (`LICENSE@master`, 1,309 B) | Web-first credential wallet: issuance, storage and presentation over OpenID4VC — 47 ★, pushed 2026-11-18. **EMEA** (EU **NGI**-funded, Greek). The only browser-first row, so the only one that needs no app install |
| https://github.com/impierce/openid4vc | **Apache-2.0** (`LICENSE@main`, 9,145 B) | **Rust** implementation of SIOPv2 and the OID4VC standards — 42 ★, **pushed 2026-11-19**. 🟡 Unplaced: `Cargo.toml` gives a corporate homepage, which carries no country |
| https://github.com/Lumoin/Verifiable | **Apache-2.0** (`LICENSE@main`, 11,345 B) | **.NET** DIDs and verifiable credentials, eIDAS-oriented — 40 ★, pushed 2026-10-19. **EMEA**. The row for a Microsoft-stack institution |

🔴 **Deliberately excluded, and the exclusion is the point.** `openid/OpenID4VCI` — 131 ★ and the
most obvious hit on the whole leg — is the **specification text**, reports SPDX `NONE`, and is
*not software*. A spec repository in a foundations table reads as a dependency a client can build
on. `1EdTech/openbadges-specification` is the same class and is `UNGRANTED-AT-THREE-LAYERS` under
`p917`'s header-layer probe. Neither is shelved here.

## Licence posture of the whole shelf — measured `p909`

Every pass before this one measured licences **per row**. `p909` measured them **across all 345
addresses** in this file, `agents/top.md` and `verticals/solutions.md` at once, so the shelf has a
distribution rather than an impression.

| Grant | Count | Share | Posture for a client deliverable |
|---|---|---|---|
| MIT | **151** | 44.8% | 🟢 build on it |
| Apache-2.0 | **65** | 19.3% | 🟢 build on it (patent grant) |
| BSD-3-Clause | 13 | 3.9% | 🟢 build on it |
| ISC | 3 | 0.9% | 🟢 build on it |
| **Permissive subtotal** | **232** | **68.8%** | 🟢 |
| `NOASSERTION` | **29** | 8.6% | 🟡 **byte-read before quoting** — `906-G1` measured this field wrong in *both* directions |
| AGPL-3.0 | 26 | 7.7% | 🔴 network copyleft — keep out of the deliverable, integrate over an API |
| `NONE` | **18** | 5.3% | 🔴 **no grant at all — unusable, however good the code** |
| GPL-3.0 | 16 | 4.7% | 🔴 |
| LGPL-3.0 | 4 | 1.2% | 🟡 linkable without infecting the caller |
| GPL-2.0 | 3 | 0.9% | 🔴 |
| ECL-2.0 | 3 | 0.9% | 🟡 Apache-family, written for universities |
| MulanPSL-2.0 | 3 | 0.9% | 🟡 OSI-permissive; **authoritative text is Chinese** (`p906`) |
| ODbL-1.0 · CC0-1.0 · CC-BY-4.0 | 1 · 1 · 1 | 0.9% | 🟡 **data/content licences, not software grants** |
| **Measured total** | **337** | | |

🔵 **Two numbers to carry into an engagement.** **68.8% permissive** is the honest answer to *"can
we build on open education software?"* — yes, for roughly two rows in three. **23.3% copyleft or
ungranted** is why the other third needs a licence conversation before an architecture
conversation, and the **29 `NOASSERTION` rows** are the queue where the published metadata cannot
be trusted either way and only a byte-read settles it.

🔴 **Eight addresses are missing from that 337, and seven of them are a named class.**
`mwouts/jupytext` (`902-G3`) is no longer alone: `darl-genai/instructional_agents`,
`digitalcredentials/learner-credential-wallet`, `longsightgroup/qti3`,
`mitodl/open-learning-ai-tutor`, `openolat/qtiworks` and `tokenaii/horus-taleeq-0.2b-base` are
all **`raw` `200` and `422` from `gh api search/repositories` when queried individually** — real,
readable, and unmeasurable on the only star channel this base has. **2.0% of the shelf. None gets
an estimated star count.** The eighth is `projectfedena/fedena`, which is the inverse case:
measurable on search (**547 ★**, SPDX `NONE`, last push `2020-05-18`) and `NORESOLVE` on a
nine-path raw ladder, because it is a 2010-era Rails application with no `README` and no
`.gitignore` at root — `404` on `LICENSE` and `200` on `Rakefile` at the same ref, which is the
discriminating evidence that it is **live and ungranted**. Its exclusion from this file as *"not a
candidate"* is correct and is now evidenced rather than asserted.

🟢 **Gate for anyone re-running this census (`909-G1`).** Do **not** batch `repo:` qualifiers
without diffing. One `422` member returns `422` for the **entire call** and silently replaces
every row in it; this pass lost 14 measurable repositories to 1 unmeasurable one and recovered
them only by re-querying individually. Query one address per call, or batch and then diff the
returned set against the requested set.

## Dependency reproducibility and grant disclosure — measured `p905`

Every figure here is byte-read from the repository's own manifests on its **real default branch**
(350 probes; ledger [`dep-grant-scan.2026-11-18-p905.tsv`](../evidence/dep-grant-scan.2026-11-18-p905.tsv)).
It answers the question a foundations page is for and had never asked: **if we vendor this into a
client's estate at a SHA, do we get the same build twice, and do we know what we are shipping?**

| Base | Direct deps | Pinning | Reproducible from its own manifests | Discloses its dependencies' grants |
|---|---|---|---|---|
| https://github.com/openedx/openedx-platform | 311 | **311/311 `==`** | 🟢 **yes — the reference standard** | 🔴 no (`dependabot.yml` only) |
| https://github.com/moodle/moodle | 65 + 3 direct → **316 resolved** | `composer.lock` | 🟢 yes | 🔴 no |
| https://github.com/GibbonEdu/core | 27 + 8 direct → **355 resolved** | `composer.lock` | 🟢 yes | 🔴 no |
| https://github.com/sakaiproject/sakai | 272 `<module>` | Maven | 🟡 partial | 🔴 no |
| https://github.com/OpenOLAT/OpenOLAT | 183 `<dependency>` | Maven | 🟡 partial | 🔴 no |
| https://github.com/overhangio/tutor | 28 | partial | 🟡 partial | 🔴 no (`dependabot.yml` only) |
| https://github.com/odoo/odoo (`20.0`) | 60 | unpinned | 🔴 no | 🔴 no — `COPYRIGHT` names **zero** deps |
| https://github.com/instructure/canvas-lms | 348 npm (212 + 136) | no lockfile read | 🔴 no | 🔴 no — `COPYRIGHT` is its own AGPL |
| https://github.com/THU-MAIC/OpenMAIC | 178 npm (145 + 33) | no lockfile read | 🔴 no | 🔴 no |
| https://github.com/HKUDS/DeepTutor | **74 unique** | 🔴 **1 of 74 `==`** (79 `>=`, 36 `<`) | 🔴 **no** | 🔴 no |

🔴 **Of 14 platforms probed, `0` ship a third-party dependency-grant disclosure.** Two return a file
called `COPYRIGHT` and neither enumerates a dependency: Odoo's (433 B) directs the reader to *"the
history of the source version control system"*, Canvas's (621 B) restates Canvas's own AGPL-3.0. This
refutes the premise `561-H` was registered on and is the reason the gate below exists.

🟢 **How to use this table.** Reproducibility and popularity are **orthogonal**, and this page had
only ever recorded the second. The most-starred education repositories in existence — `DeepTutor`
(60,451 ★) and `OpenMAIC` (43,899 ★) — are the two least vendorable bases on the shelf; the most
vendorable, `openedx/openedx-platform`, has 8,244. 🔵 **For an engagement that must hand a client a
rebuildable artefact, pin selection on this column, not on stars** — and where a popular base is the
right pedagogical choice anyway, budget the lockfile work (`pip-compile`, `uv lock`, `npm ci`) as a
named task in week one rather than discovering it at handover — priced as `compose/patterns.md`
**P24**.

🔴 **Two manifest-reading traps, both found by this scan producing a wrong answer first** (gate
`905-G1` in `compose/patterns.md`):

1. **An absent root manifest is not an absent dependency declaration.**
   `openeducat/openeducat_erp@19.0` has **no** root manifest — it declares deps in the Odoo addon
   convention, `openeducat_core/__manifest__.py` (4,092 B), which also carries `'license': 'LGPL-3'`
   where no root-licence probe looks.
2. **A manifest under ~500 bytes is a pointer until proved otherwise.** `DeepTutor`'s
   `requirements.txt` is 104 B of `-r` indirection; the dependencies are three levels down, across 19
   generated `requirements/modules/*.txt` files.

## Restored in `p908` — rows the log records as promoted into *this file* and which were not in it

🔴 The `p908` promotion audit (method and record in
[`agents/top.md`](../agents/top.md#the-per-institution-lms-bridge-class-t30--restored-and-extended-in-p908))
found that this file carried **431 distinct repository addresses into the `2026-11-17` (`p871`)
rewrite and 159 out**. The rows below were each named in a trending-log promotion claim pointing at
`repos/foundations.md`, were absent from it, and are restored here with the grant **byte-read in
`p908`** rather than copied from the claim.

| Repo | Licence (byte-read) | ★ | Last push | Role |
|---|---|---|---|---|
| https://github.com/OpenOLAT/qtiworks | **BSD-3-Clause** (`LICENSE.txt` `2,058 B`) | 🟡 **unmeasurable** | unmeasurable | **QTI assessment delivery engine.** 🔴 Returns nothing from `gh api search/repositories` while `raw` returns `200` — `p900`'s *unindexed-but-readable* class, confirmed a third time (`908-F5`). Stars are recorded as **unmeasurable, not estimated** (`902-G3`) |
| https://github.com/trycua/cua | **MIT** (`LICENSE.md` `1,069 B`) | 32,616 | 2026-11-18 | Computer-use drivers and cross-OS sandboxes. **The route to an LMS that has no API** — a legacy SIS web UI driven as a desktop, sandboxed. The largest permissive repo in this file after `freeCodeCamp` |
| https://github.com/freeCodeCamp/freeCodeCamp | **BSD-3-Clause** (`LICENSE.md` `1,513 B`) | 459,299 | 2026-11-18 | Curriculum **and** platform codebase under one permissive grant. The reference for what a self-paced certification track looks like when the content and the delivery engine ship together |
| https://github.com/terracotta-education/terracotta | **Apache-2.0** (`11,323 B`) | 22 | 2026-11-18 | **Randomised controlled trials inside a live LMS course**, as an LTI tool. The only instrument in this base for proving an AI intervention *worked* rather than shipped — an evaluation asset, not a feature |
| https://github.com/lplnufpi/essay-br | **MIT** (`1,114 B`) | 17 | 2023-05-08 | Corpus of Brazilian secondary-school essays, ENEM-style, with scores. **Training and evaluation data for automated essay scoring in Portuguese.** 🟡 Last push `2023-05-08` — a stable corpus, not an abandoned tool (LATAM 🇧🇷) |
| https://github.com/EduardoKrausME/moodle-local_mcp | 🔴 **GPL-3.0** (`35,149 B`) | 2 | 2026-11-16 | Moodle **`local` plugin that serves MCP from inside the LMS** — the server-side counterpart to the client-side bridges in `agents/top.md`. 🔴 A Moodle plugin inherits GPL; this is the sanctioned route *and* the copyleft one (`T13`) |
| https://github.com/kaveheng/GenAi-in-education | 🔴 **CC BY 4.0** (`442 B`) | 0 | 2026-09-26 | Course implementations using generative AI in teaching and assessment, organised by year. 🔴 **A content licence, not a software one** — attribution travels with the material (`T25`, `T32`) |

🔵 **Two of the seven rows resolve an SPDX `NOASSERTION`, and both resolve to Creative Commons** —
`GenAi-in-education` to CC BY 4.0 and (in `agents/top.md`) `education-agent-skills` to CC BY-SA 4.0.
That is the evidence behind `T32`, and it is the reason this base reads the payload instead of the
badge.

## National-examination supply — measured `p910`

🔵 **What this section is for.** Every other section of this file holds infrastructure a studio
composes *with*. This one holds the thin permissive layer of a tier that is otherwise unusable, and
it exists so an APAC or Israel engagement starts from measurement rather than from optimism.

`p910` ran the English-metadata-plus-national-exam-term channel (`906-G2`'s named instrument) over
**14 markets**: 11,508 nominal hits bare, 832 with a co-term, **255 distinct live education
repositories sampled — and 63.9% of them carry no `LICENSE` at all**, against this shelf's
68.8% permissive (`p909`). Full method, per-market ceilings and the barred list are in
[`repos/trending.md`](trending.md) `p910`.

🔴 **Read this before using anything below.** The permissive rows here are **tools and small
derived datasets**. Every broad-coverage national-exam *corpus* found in the sweep is CC BY-NC,
CC BY-SA or AGPL — including the largest artefact in the tier
([`5mdld/anki-jlpt-decks`](https://github.com/5mdld/anki-jlpt-decks), 3,149 ★, **CC BY-NC 4.0**
while GitHub's field says `NOASSERTION`) and Singapore's machine-readable MOE maths syllabus
([`davidzbot/singapore-primary-math-syllabus`](https://github.com/davidzbot/singapore-primary-math-syllabus),
**CC BY-NC 4.0**, same mislabel). **NonCommercial bars a paid engagement outright** — no
architecture works around it. The curriculum spine is a **build**; `compose/patterns.md` **P29**
is the route.

| Repo | ★ | Licence (byte-read `p910`, default branch resolved from the search channel) | Last push | Role |
|---|---|---|---|---|
| [`tristcoil/hanabira.org`](https://github.com/tristcoil/hanabira.org) | **436** | **MIT** — `main/LICENSE`, 1,061 B, `sha256₁₂ fb81a218ce1c` | 🔴 2025-03-26 | **Self-hostable Japanese *and* Korean learning portal** — the largest permissive full application in this tier. Fork it as a base; do not depend on it (20 months idle). |
| [`aiktb/furiganamaker`](https://github.com/aiktb/furiganamaker) | **312** | **MIT** grant text, no title line — `main/LICENSE`, 1,095 B, `sha256₁₂ a13d4cbed2ef` | 2026-10-25 | Browser-extension reading-support surface (furigana over any page). The **delivery-surface** tier of `T22`. 🟡 A title-matching licence scanner reports this repo as unlicensed; it is MIT. |
| [`jamsinclair/open-anki-jlpt-decks`](https://github.com/jamsinclair/open-anki-jlpt-decks) | **252** | **MIT** — `main/LICENSE`, 1,071 B, `sha256₁₂ dfb974763030` | 2026-03-12 | **The only MIT deck-build pipeline in the cohort.** Generates JLPT decks rather than redistributing one, which is the adoptable path around the restricted corpora. |
| [`davidluzgouveia/kanji-data`](https://github.com/davidluzgouveia/kanji-data) | **244** | **MIT** — `master/LICENSE`, 1,070 B, `sha256₁₂ 4c4fe92a5adf` | 2026-02-27 | JSON kanji dataset with JLPT levels and WaniKani mappings. **Default branch `master`** — read the grant on the resolved branch or you will mis-report it (`884-G2`). |
| [`AnchorI/jlpt-kanji-dictionary`](https://github.com/AnchorI/jlpt-kanji-dictionary) | 44 | **MIT** — `main/LICENSE`, 1,069 B, `sha256₁₂ d0ce81237400` | 🔴 2025-05-02 | Structured kanji and vocabulary JSON by JLPT level, English + example sentences. Second permissive corpus extract. |
| [`StudentSuite/awesome-study-resources`](https://github.com/StudentSuite/awesome-study-resources) | 39 | **MIT** — `main/LICENSE`, 1,069 B, `sha256₁₂ 537c697c69a5` | **2026-11-17** | UK exam-prep and study-tool index. **79 forks against 39 stars** — the usage signal of a reference list, and a cheap map of what UK learners actually reach for. |
| [`SpiderIkun/korean-study-web`](https://github.com/SpiderIkun/korean-study-web) | 39 | **MIT** — `main/LICENSE`, 1,084 B, `sha256₁₂ 83bd45bc2c0c` | 2026-05-18 | TOPIK vocabulary, Hangul pronunciation and living-cost tooling **written in Chinese for Chinese students in Korea** — a cross-border learner segment with no other supply in this KB. |
| [`JUPASCal/JUPASCal.github.io`](https://github.com/JUPASCal/JUPASCal.github.io) | 10 | **MIT** — `main/LICENSE`, 1,065 B, `sha256₁₂ bf45e6d51cdf` | 2026-07-17 | HKDSE → **JUPAS admissions** score calculator. The only admissions-tier artefact in the cohort; admissions is a regulated use under the EU AI Act and a high-value one in APAC. |
| [`milesberry/networx`](https://github.com/milesberry/networx) | 8 | **MIT** — `main/LICENSE`, 1,068 B, `sha256₁₂ 9cbc8ea74b49` | 2026-03-24 | Drag-and-drop **network emulator for GCSE and A-Level Computer Science**. Teaching-simulation tier, which this shelf is otherwise thin on. |
| [`nsip/nias2`](https://github.com/nsip/nias2) | 7 | **Apache-2.0** — `master/LICENSE`, 11,371 B, `sha256₁₂ b0d65685ad40` | 2026-10-21 | **National Schools Interoperability Programme's NAPLAN validation and post-processing infrastructure** (Australia). Government-adjacent assessment plumbing under Apache-2.0 — and it is invisible to a co-termed query (`910-G1`), because it describes itself as *validation*, not *assessment*. |
| [`lerlerchan/Prompt-libraries-for-Malaysia-Educators`](https://github.com/lerlerchan/Prompt-libraries-for-Malaysia-Educators) | 6 | **MIT** — `main/LICENSE`, 1,102 B, `sha256₁₂ 9bd543a84b9a` | **2026-11-18** | KSSR/KSSM-aligned teacher prompt library with Malaysian context (RM, local scenarios). 🔴 **Malaysia's entire permissive supply, and it is prompts rather than software** — the market's co-termed ceiling is **2 repositories**. |
| [`l-yohai/suneung`](https://github.com/l-yohai/suneung) | 5 | **MIT** — `main/LICENSE`, 1,066 B, `sha256₁₂ fc5a26453227` | 🔴 2023-11-23 | **LLM benchmark on the Korean CSAT (수능)**. Joins `acheamponge/wassce-benchmark`, `AI-for-Education/pedagogy-benchmark` and `bncc-dev/bncc-benchmark` in the eval tier. 🔴 3 years idle — re-run the method, do not depend on the harness. |
| [`fattaillabs/mogo-print`](https://github.com/fattaillabs/mogo-print) | 1 | **MIT** — `main/LICENSE`, 1,069 B, `sha256₁₂ f9479d61666b` | **2026-11-08** | Korean mock-exam PDF trimming for A4 printing (macOS). 🟡 Trivial in scope, carried for one reason: **paper logistics is a real cost centre in Korean exam prep**, and no agent tier addresses it. |

🔴 **What this tier does not contain.** No SIS, no LMS, no ERP, no agent framework — not one of the
255 is a platform core. **Jordan is the first market this KB has measured as having education
supply and zero *adoptable* education supply** (4 repositories, all ungranted, the most complete
being a full Tawjihi question-bank platform). **India, Nigeria, Kenya, South Africa, Chile and
Germany have not been run on this instrument**, and neither has any LATAM or North America term.

## Ethiopian national-examination assets — added `p912`

The two artefacts in `p912`'s Ethiopian cohort that are **assets rather than agents**, and both are
here because of what their licence turned out to be rather than what their README claims.

| Repo | Licence (byte-read) | ★ | Last push | What it is | Why it is filed here |
|---|---|---|---|---|---|
| https://github.com/hasensaramii977-cpu/Grade-12-National-Exam-Training-Model | **CC0-1.0** (7,048 B · `a2010f343487`) | 1 | 2026-05-07 | A structured Grade 12 national-examination preparation programme — curriculum and item structure, not software | 🟢 **`CC0-1.0` is the most permissive grant in this KB's Ethiopian supply and it is on *content***, which is exactly the shape `T25` and `T26` describe. 🔴 **`p880-licence-byteread.sh` reported this as `UNKNOWN-TEMPLATE`** because it carries no Creative Commons detector at all (`912-F2`); the grant was readable the whole time. |
| https://github.com/Nugestudent2026/EdTech | **BSL-1.0** — Boost Software License 1.0 (1,338 B · `c9bff7573892`) | 0 | 2026-09-03 | Browser-delivered EUEE Grade 12 entrance-exam material, plain HTML/CSS/JS | 🔴 **This is `912-F2`'s false-positive control.** `p880` classified it **MIT**, because Boost's text contains MIT's exact trigger phrase. Boost is permissive and usable, but its **notice obligation differs from MIT's** — Boost 1.0 does not require reproducing the licence for binary-only distribution — so a studio reproducing MIT notices here is complying with the wrong grant. |

🔵 **Neither is a dependency and neither is large.** They are filed because a permissive *content*
grant on national-examination material is rarer in this KB than a permissive code grant, and
because these two rows are the controls that retire this base's licence instrument (`912-F2`).


## Licence posture of the whole shelf, re-measured with a corrected authority — `p913`

`912-G1` asked for `p880-licence-byteread.sh` to be retired against `p912`'s two controls, and
estimated the cost as *"one pass, and no search step — re-run `ingest/p912-grant-family.sh` over the
shelf's existing slug list and diff the verdict column."* **That is exactly what `p913` did, over
all `363` distinct addresses on this shelf, and the diff is not what the gap expected.**

| Measurement | Result |
|---|---|
| Shelf addresses re-measured | **363** (`agents/top.md`, `repos/foundations.md`, `verticals/solutions.md`) |
| Rows where `p912`'s instrument and `p913`'s authority **disagree** | 🔴 **56 of 363 — `15.4%`** |
| Published shelf cells that **genuinely needed correcting** | 🟢 **4** (plus 3 flagged as manifest-only) |
| Correct published cells that a naïve discharge **would have destroyed** | 🔴 **22, including `moodle/moodle`** |

🔴 **The headline, and it is a warning about the method rather than about the shelf: had this pass
discharged `912-G1` as written — run the instrument, diff, correct the shelf to match — it would
have overwritten `22` correct cells with wrong ones.** `moodle/moodle`, `Koha-Community/Koha`,
`chamilo/chamilo-lms`, `ILIAS-eLearning/ILIAS`, `pkp/ojs`, `h5p/h5p-php-library`,
`LearningLocker/learninglocker`, `kiwix/kiwix-tools` and six more are **GPL** on this shelf and
correct; `p912`'s instrument calls every one of them **AGPL-3.0**. See `913-F1` in
`agents/trending.md`: **GPL-3.0's own §13 names the Affero licence three times**, the detector fires
on it, and the `! grep AFFERO` guard then suppresses the GPL branch so it can never fire. 🔵 **A
re-measurement is evidence about the instrument before it is evidence about the shelf**, and which
of the two is wrong has to be adjudicated per row rather than assumed by recency.

### The corrected authority is `ingest/p913-grant-authority.sh`

It is the **union of every grant fix this base has ever made**, and it passes all of them as
controls in one run (`evidence/p913-grant-controls.2026-11-19-p913.tsv`):

| Rule | Came from | Control that holds it in place |
|---|---|---|
| **Title-line adjudication** — the primary rule | `p640`, lost at `p880`, **restored `p913`** | `moodle/moodle` → `GPL`, `OpenPronounce` → `AGPL-3.0` |
| MIT **size band** (1,000–1,250 B) | `p640` | `HyNuwa/UniMCP` → `MIT-TITLE-OUT-OF-BAND` |
| **Cumulative / conjunctive** families | `p880` | `apereo/java-cas-client` → `Apache-2.0 + BSD` |
| **Boost before MIT** (prefix collision) | `p912` | `Nugestudent2026/EdTech` → `BSL-1.0` |
| **Creative Commons** family | `p912` | `hasensaramii977-cpu/Grade-12-…` → `CC0-1.0` |
| **Mulan** family | **`p913`** (`913-F5`) | `ECNU/EduWork` → `MulanPSL-2.0` |
| **ECL-2.0**, education's own licence | **`p913`** | `sakaiproject/sakai` → `ECL-2.0` |
| **ODbL / Open Data Commons** (data licences) | **`p913`** (`913-F7`) | `withmarbleapp/os-taxonomy` → `ODbL-1.0` |
| **Translated** grant titles | **`p913`** (`913-F6`) | `portabilis/i-diario` → `AGPL-3.0` from `LICENÇA PÚBLICA GERAL AFFERO GNU` |
| **Dual** (disjunctive) grants | **`p913`** (`913-F4`) | `RWTH-OS/eduOS-rs` → `DUAL-MIT-OR-Apache-2.0` |
| **By-reference** grants | **`p913`** (`913-F8`) | `parmentelat/nbautoeval` → `BY-REFERENCE-CC-BY-SA` |
| **Manifest-deferred** grants | **`p913`** (`913-F8`) | `LJKelly3141/coursepack` → `MANIFEST-DEFERRED` |
| **Split-by-asset-type** grants | **`p913`** (`913-F8`) | `bncc-dev/bncc-benchmark` → `MIT(code)+CC-BY(content)` |

### Measured distribution of all 363 shelf addresses

| Verdict | Count | | Verdict | Count |
|---|---|---|---|---|
| `MIT` (incl. 8 body-graded) | **189** | | `ECL-2.0` | 3 |
| `Apache-2.0` | **71** | | `MulanPSL-2.0` | 3 |
| `AGPL-3.0` | **26** | | `ISC` | 3 |
| `GPL` | **19** | | `CC0-1.0` / `CC-BY` / `CC-BY-SA` | 2 / 2 / 1 |
| `BSD` (incl. 6 body-graded) | **16** | | `SPLIT-BY-ASSET-TYPE` | 2 |
| `LGPL` | 6 | | `ODbL-1.0`, `BSL-1.0`, `DUAL-…`, `MANIFEST-DEFERRED`, `MIT-OUT-OF-BAND`, `BY-REFERENCE-×2` | 1 each |
| `CONJUNCTIVE` (incl. 1 body-graded) | 5 | | **Payload not reachable** | **8** |

🟢 **`287 of 363` (`79.1%`) carry a plainly permissive head grant** (MIT, Apache-2.0, BSD, ISC,
BSL-1.0, ECL-2.0, MulanPSL-2.0, dual). 🔵 **The one exclusion is stated so the figure is
reproducible:** `HyNuwa/UniMCP` carries an **MIT title at a size outside the 1,000–1,250 B band**,
which `p640`'s rule treats as a *narrowed derivative until somebody reads the modifications* — so it
is not counted here. Count it and the figure is `288` / `79.3%`. 🔴 **`51` (`14.0%`) are copyleft** (AGPL-3.0, GPL, LGPL) and
**that is where education's platform tier lives** — read the column, not the shelf average.
🟡 **`8` addresses have no reachable licence payload at all**, and that is a *measurement* state,
not a licence state: three `h5p` content types, `summeraprx/topik-shortcut`,
`bolgerru/blackboard-mcp`, `steve-ongera/KNEC-Exam-Management-System`,
`turnkeylinux-apps/canvas` and **`OS4ED/openSIS-Classic`**.

🔴 **`OS4ED/openSIS-Classic` is the instrument's own blind spot, and the shelf is right.** Its grant
is at **`master/docs/License.txt`** — a **subdirectory** — which `p913`'s flat 16-name filename list
cannot reach, so the authority reports `NO-PAYLOAD` while the cell correctly reads `GPL-2.0` from
`p897`'s byte-read. 🔵 **A flat filename list is a recall ceiling, and an "absence" it produces is
about the list, never about the repository.** Registered as `913-G4`.

Full per-row evidence: `evidence/p913-shelf-authority.2026-11-19-p913.tsv` (p913 authority),
`evidence/p913-shelf-p912-instrument.2026-11-19-p913.tsv` (the superseded instrument, kept so the
diff is reproducible), `evidence/p913-shelf-published-cells.2026-11-19-p913.tsv`.

## The interactive-content authoring tier, measured — `p914`

`p913` flagged three `h5p/*` component repos as **manifest-declared MIT with no licence payload**.
This pass measured the *tier* rather than the components, and the gap is not about components: it
tracks the **runtime / authoring** split. Grants byte-read and graded by
`ingest/p913-grant-authority.sh`; evidence
`evidence/p914-new-supply-grants.2026-11-19-p914.tsv`.

| Repo | Role in the tier | Licence (byte-read `p914`) | ★ | Last push |
|---|---|---|---|---|
| https://github.com/h5p/h5p-php-library | **Runtime** — the H5P core that *plays* content, inside Moodle and Open edX | 🔴 **GPL-3.0** (`master/LICENSE.txt`, 35,146 B, `sha256₁₂ c53a65c2fd56`) | 156 | 2026-11-10 |
| https://github.com/Lumieducation/H5P-Nodejs-library | **Runtime, Node** — H5P server and player outside the PHP estate. The route to H5P without Moodle. | 🔴 **GPL-3.0** (`master/LICENSE`, 35,146 B, `sha256₁₂ c53a65c2fd56` — *byte-identical to the PHP core's*) | 207 | 2026-11-19 |
| https://github.com/h5p/h5p-editor-php-library | **Authoring** — the editor half of the same first-party project | 🟢 **MIT (code) + Apache-2.0 (bundled Open Sans font) — resolved `p917` at the FOURTH layer.** No licence payload (16×3 ladder, all `404`); `package.json` says only `"SEE LICENSE IN README.md"`; the README then states *"All code is licensed under MIT License"* and *"Open Sans font is licensed under Apache license, Version 2.0"*. 🔴 A `T25` split-by-asset-type, so one licence cell cannot express it | 83 | 2026-11-18 |
| https://github.com/Lumieducation/Lumi | **Authoring** — the desktop H5P editor, and the tool most "how to author H5P" guidance points at | 🔴 **AGPL-3.0 — resolved `p917` at the MANIFEST layer** (`license` field of `package.json@main`). No licence payload (16×3 ladder, all `404`). 🟡 A manifest *names* a grant without reproducing it (`905-G1`), so this is weaker than a header — but AGPL-3.0 named by the maintainer is enough to stop a closed derivative | 200 | 2026-11-12 |

🔴 **You can lawfully *serve* H5P and you cannot lawfully *ship a tool that makes it*.** Both
runtimes carry a readable GPL-3.0 grant — onerous but known, and for a server-side player it is
survivable because GPL-3.0 has no network-use clause (this is exactly the distinction `913-F1`
restored). Both authoring surfaces, one of them first-party and both maintained *this week*,
carry **no grant at all**. The twelve-year-old editor and the six-year-old desktop app are not
abandoned repos with a forgotten `LICENSE`; they are live and ungranted.

🔵 **What this changes for a build.** Any pattern in `compose/patterns.md` that assumed "author in
H5P, deliver interactive content" has an unlicensed link in the middle. The three routes that
survive, in order of preference:

1. **Author in QTI 3, play in H5P.** `https://github.com/Citolab/qti-components` (GPL-3.0) and the
   `QFlowLearn/qti3` estate give a standards-native authoring path whose grant is readable, and
   `P19` already builds on it.
2. **Author in the LMS.** Oppia (Apache-2.0) and `learningequality/studio` (MIT) are authoring
   surfaces with permissive grants; they are not H5P-compatible, which is a content-model decision
   to take deliberately rather than discover at handover.
3. **Serve H5P as a runtime only**, with the content produced by whoever already owns an H5P
   authoring licence — typically the client's existing Moodle, where the editor arrives as part of
   the platform and the distribution question never reaches the studio.

🔴 **What does not survive:** vendoring `Lumi` or `h5p-editor-php-library` into a deliverable, and
any statement to a client that "H5P is open source" without naming which half.

## The authoring tier, re-measured — `p915` discharges `914-G4`

`p914` measured H5P and found its runtime licensed (GPL-3.0) and **both its editors carrying no
grant at all**, then proposed `T41`: runtimes acquire grants early because they ship, editors
acquire them late because the team uses them first. `914-G4` asked for a second content stack
before that was promoted. Five authoring surfaces were byte-read this pass and **all five are
licensed**, so `T41`'s explanatory claim is withdrawn and its H5P observation kept.

| Repo | Role | Licence (byte-read `p915`) | ★ | Created | Role in delivery |
|---|---|---|---|---|---|
| https://github.com/adaptlearning/adapt_framework | Runtime | 🔴 **GPL** (`master/LICENSE`, 35,129 B, `sha256₁₂ —`) | 636 | 2013-10-09 | The Adapt responsive e-learning runtime; SCORM/xAPI output |
| https://github.com/adaptlearning/adapt_authoring | **Authoring tool** | 🔴 **GPL** (`master/LICENSE`, 35,140 B) | 563 | **2013-10-14** | 🔵 **The largest open-source e-learning authoring tool in this industry.** A client may already be running it — include it on that test alone |
| https://github.com/course-code-framework/coursecode | Runtime / CLI | 🟢 **MIT** (`main/LICENSE`, 1,069 B) | 7 | 2026-02-12 | Course-as-code pipeline with SCORM output |
| https://github.com/course-code-framework/coursecode-desktop | **Desktop editor** | 🟢 **MIT** (`main/LICENSE`, 1,069 B) | 5 | 2026-02-12 | 🟢 **The only permissively licensed authoring editor measured in this base** |
| https://github.com/QFlowLearn/qflow-author | Authoring tool | 🔴 **AGPL-3.0** (`main/LICENSE`, 34,020 B) | 0 | — | QTI authoring from the owner of `QFlowLearn/qti3`; recorded for completeness, too small to build on |

🔴 **The Adapt pair is what refutes the mechanism.** Its editor is licensed, its payload is
**fully reproduced**, and it was created **five days *after* the runtime** — the opposite of what
`T41` predicted. The `coursecode` halves are licensed identically on the same day. 🟢 The delivery
consequence of `914-F5` is unchanged: **H5P authoring specifically cannot be shipped.** What changes
is that this is a fact about H5P, not about authoring tools.

🟢 **And `914-F5`'s prohibition now has a permissive answer.** An engagement needing a *closed*
authoring deliverable has `coursecode` + `coursecode-desktop` (both MIT, SCORM on output so the
artefact plays in the LMS already in the estate). 🟡 **Stated with its size: 7 ★ and 5 ★, created
February 2026.** It is a starting point that exists, not a mature upstream, and `P34` wires it up
with that caveat in the recipe. For a hosted or deploy-and-extend engagement, Adapt is far more
capable and GPL-3.0 has no network-use clause (`913-F1`), so serving authored output is unaffected.

## Permissive student systems, including a government-published one — added `p915`

| Repo | Licence (byte-read `p915`) | ★ | Last push | Role |
|---|---|---|---|---|
| https://github.com/bcgov/SIMS | 🟢 **Apache-2.0** (`main/LICENSE`, 11,358 B, `sha256₁₂ cfc7749b96f6`) | 29 | 2026-11-19 | 🟢 **Government of British Columbia** — post-secondary **student financial aid**. TypeScript, 636 open issues, developed in the open |
| https://github.com/nomadicjosh/etsis | **MIT** (`main/LICENSE.md`, 1,114 B, `sha256₁₂ 8f8a3e4bfffc`) | 46 | 2026-11-19 | Higher-education SIS on CodefyPHP — PHP 8.4, MariaDB, DDEV. 🟡 **Self-declared active alpha; breaking changes and DB migrations expected** |
| https://github.com/opensacorg/learning-blocks | **MIT** (`master/LICENSE`, 1,076 B, `sha256₁₂ 06145c4016db`) | 6 | 2026-09-16 | Learning Blocks SIS. 🟡 22 forks against 6 ★ and last push September — read as a data model, not an upstream |

🟢 **`bcgov/SIMS` is the first government-published, permissively licensed student system in this
base, and its value is not its star count.** A provincial government maintaining a real
financial-aid system in the open under **Apache-2.0** is citable as a reference architecture in any
public-sector engagement *and* reusable inside a closed derivative. 🔵 North America has returned
**nil** demand-side rows for five consecutive passes; this is a North American **supply** row, which
is a different and more useful thing.

🟡 **`etsis` does not displace this base's existing MIT SIS claims and must not be read as doing
so.** `academico-sis/academico` (MIT, 413 ★) remains the maintained permissive core;
`Gego-K12/gegok12` (MIT, **confirmed by byte-read this pass at 1,150 B** against an API
`NOASSERTION`) remains the K-12 data model. What `etsis` adds is the **higher-education** shape
under a permissive grant, where Academico is explicitly aimed at small and medium institutions.
🔴 Its own README says it is in active alpha — read it as a forkable codebase, not as something to
put under a client's registrar this year.

## Spaced-repetition scheduling as a commodity primitive — added `p915`

| Repo | Licence (byte-read `p915`) | ★ | Host surface |
|---|---|---|---|
| https://github.com/ctrlaltwill/LearnKit | **MIT** (1,068 B, `sha256₁₂ 38a90d0f7738`) | 185 | Obsidian — flashcards, SR, review analytics |
| https://github.com/kirill-markin/flashcards-open-source-app | **MIT** (1,070 B, `sha256₁₂ 0e319ca9aaa9`) | 119 | iOS / macOS / Android / web |
| https://github.com/pieralukasz/true-recall | **MIT** (1,070 B, `sha256₁₂ 23444362494b`) | 68 | Obsidian — **FSRS v6**, image occlusion, retention analytics |

🔵 **This base has carried `open-spaced-repetition/fsrs4anki` as its single FSRS row.** Three
independent MIT implementations — two of them inside a note-taking tool the learner already owns —
mean the retention-scheduling layer in an engagement no longer has to be built or bought. It has to
be **chosen**. 🟡 All three were created in 2026; none is a stable dependency yet, and `true-recall`
is the only one on FSRS v6.

## Learning analytics, the record layer, and the retention tier — added `p916`

🔴 **Read `916-R1` before using this section.** The four `Apereo-Learning-Analytics-Initiative`
repositories were byte-read as **ECL-2.0** in `p805` and cited in `T50`/`T52` — and **none of them
had a row in this file, `agents/top.md` or `verticals/solutions.md` until now.** The licence reading
was never the problem; eleven passes of not promoting it was. GitHub reports `NOASSERTION` on all
four, which is why an SPDX-driven gate never sees them (`916-F1`).

| Repo | Licence (byte-read) | ★ | Last push | What it gives you |
|---|---|---|---|---|
| https://github.com/Apereo-Learning-Analytics-Initiative/OpenLRW | 🟢 **ECL-2.0** (field says `NOASSERTION`) | 62 | 🟡 2025-09-12 | **Learning Record Warehouse** — xAPI/Caliper store with a REST tier and a OneRoster surface. **The permissive data layer the retention tier does not otherwise have.** ECL-2.0 is Apache-2.0 plus an attribution/patent clause — this base already carries it as Sakai's grant — so a **closed derivative is available** |
| https://github.com/Apereo-Learning-Analytics-Initiative/OpenLRS | 🟢 ECL-2.0 | 47 | 🔴 **archived 2019-01-31** | The Learning Record Store itself. **Reference architecture, not an upstream** |
| https://github.com/rwthanalytics/moodle-local_learning_analytics | 🔴 GPL-3.0 (`LICENSE@master`, 35,148 B) | 26 | 2025-05-26 | Learning analytics **inside** Moodle, from a university running it at national scale. **EMEA** — RWTH Aachen (from README) |
| https://github.com/marceloschmitt/moodle-block_analytics_graphs | 🟢 **GPL-3.0-or-later — resolved `p917` at the FILE-HEADER layer.** Full GNU header block in `version.php@master`. ⚠️ `LICENSE.md` exists only on branch `4.3`, and that is no longer the only evidence | 18 | 2026-09-28 | Teacher-facing analytics graphs. 🟢 **Origin placed `p917`: LATAM** — `@copyright 2026 Marcelo Augusto Rauh Schmitt <marcelo.schmitt@poa.ifrs.edu.br>`, Instituto Federal do Rio Grande do Sul, Brazil. Discharges half of `916-G6` |
| https://github.com/kirstykitto/CLAtoolkit | 🔴 GPL-3.0 | 27 | 2017-07-11 | Connected Learning Analytics toolkit — Django + scikit-learn + gensim over cross-platform learner traces. Idle since 2017. 🟡 Origin not placed — README carries no country signal and `users/{owner}` is blocked in this environment (`916-F8`) |
| https://github.com/sandboxnu/graduatenu | 🔴 GPL-3.0 | 28 | 2026-09-30 | Degree-audit-driven class scheduler. **North America** — Northeastern (from README) |
| https://github.com/Longhorn-Developers/Degree-Audit-Plus | 🟢 **MIT** (1,076 B, `sha256₁₂ 27477ecee35a`) | 18 | **2026-11-19** | Degree planning on a degree audit. **The permissive row in the registrarial tier**, and pushed today. **North America** — UT Austin (from README) |
| https://github.com/chtzvt/PyEdsby | 🟢 **MIT** | 11 | 🟡 2022-06-28 | Python wrapper for **Edsby**, a commercial SIS *with no public API* — built by reverse-engineering it. `T30` evidence against a vendor SIS. 🔴 Self-declared *"seeking maintainers"* since 2018. **North America** (from README) |
| https://github.com/sinothando/student-early-warning-system | 🟢 **MIT** | 11 | 2026-05-31 | Attendance-and-assessment risk flagging for higher ed. 🔴 **It is here because it is the highest-star *licensed* artefact in the entire early-warning tier, and it is 11 ★** — see `916-F5`. 🟡 Origin not placed |

🔴 **The retention tier has no adoptable platform, and that is a measured statement, not an
impression.** `student dropout prediction` returns a stars-ranked head of 23 unwritten repositories
with a **25 ★ ceiling**, **20 of 23 carrying no licence at all**; `"early warning" student` returns
735 repositories whose new rows top out at 11 ★. There is no `Artemis` here and no `Submitty` here.
🔵 **Price a retention engagement as a build**, and take the substrate from tiers that do have
supply: `OpenLRW` (ECL-2.0) for the record layer, `CAHLR/pyBKT` (MIT) for learner modelling, the
LMS's own event stream for features. See `P36`.

🔴 **Knowledge tracing: ten of ten ungranted.** `"knowledge tracing"` returns **766** repositories.
Byte-read over the stars-ranked head — `chrispiech/DeepKnowledgeTracing` (316 ★, the original DKT),
`ckyeungac/deep-knowledge-tracing-plus` (124 ★), `ApexEDM/GIKT` (83 ★), `jennyzhang0215/DKVMN`,
`pydaxing/Deep-Knowledge-Tracing-DKT-Pytorch`, `seewoo5/KT`, `sulingling123/Knowledge_Tracing`,
`shivanandmn/SAINT_plus-Knowledge-Tracing-`, `siyuanzhao/2016-EDM`, `xiaofengShi/DKT-TensorFlow` —
**not one has a licence file**, on 16 filenames × 3 branches each. 🔵 `CAHLR/pyBKT` (MIT, UC Berkeley)
is therefore not merely this base's only licensed learner-modelling primitive; it is close to the
field's. **The deep-knowledge-tracing literature publishes code and does not license it.**

## The delivery-format tier — SCORM, credentials, H5P and the fourth LMS — added `p927`

🟢 **Why this section exists.** This base's integration story has been **LTI 1.3** and **MCP** —
both excellent, both requiring the client's platform to cooperate. It had **no row for SCORM**, which
is what corporate L&D and most of the EMEA public-sector LMS estate actually ingests; **no row for
credential issuance** that is not blockchain; **no row for H5P without an H5P server**; and **no row
for Brightspace tooling that is not an MCP bridge**. `topic:scorm` (247 repositories),
`topic:open-badges` (37) and `topic:lti` (190) had **never been asked** before `p927`. All grants
byte-read 2026-11-19 across 14 probed paths; **36 probed, 36 resolved, 0 404s**
(`evidence/grant-byte-read.2026-11-19-p927.tsv`).

🟡 **Star counts here are low and the rows are young.** They are shelved as **seams** — the shape of
the integration, verified to exist and verified permissive — not as dependencies to pin. Where a row
is days old, it says so.

| Repo | Licence (byte-read) | Role |
|---|---|---|
| https://github.com/parthdhanani/scorm-kit | **MIT** (`LICENSE@main`, 1,070 B, `sha256₁₂ 51b37fff352e`) | 🟢 **SCORM 1.2 packaging, validation and runtime toolkit**, 2 ★, created 2026-05-24, pushed 2026-11-07. **The one delivery form that is indifferent to which LMS the client runs**: a SCORM package drops into Moodle, Canvas, Open edX, Brightspace, SuccessFactors or Cornerstone with **no plugin, no LTI tool registration, no platform fork and no AGPL exposure**. For a studio that generates content with the agents in `agents/top.md`, this is the last mile. |
| https://github.com/parthdhanani/storycraft | **MIT** (`LICENSE@main`, 1,070 B, **identical** `sha256₁₂ 51b37fff352e`) | **Markdown storyboard → SCORM 1.2 package compiler**, 1 ★, same owner and same grant as `scorm-kit`. Together the two are a complete *author-to-package* pipeline under one licence. `compose/patterns.md` **P54** wires them to this base's content-generation rows. |
| https://github.com/wonmortech/sanad | **Apache-2.0** (`LICENSE@main`, 11,337 B, `sha256₁₂ 2dfd7238870e`) | 🟢 **Verifiable certificates and badges under W3C Verifiable Credentials 2.0**, pushed 2026-11-17, created 2026-11-13. 🔵 The 2026 trend commentary records **blockchain credentialing among the fading trends**; this is the non-blockchain answer to the same requirement, standing on a W3C recommendation rather than a ledger. 🟡 Days old — shelved for the standard it implements. |
| https://github.com/parler-haut-interagir-librement/open-badges-bundle | **MIT** (`LICENSE@main`, 1,155 B, `sha256₁₂ 2da07e888147`) | **Open Badges issuance as a Symfony bundle**: issuer configured once, its profile and keys published, revocation handled. Pushed 2026-11-19. The operational half of credentialing that `sanad` leaves to the integrator. |
| https://github.com/parler-haut-interagir-librement/certificates-bundle | **MIT** (identical grant, `sha256₁₂ 2da07e888147`) | Certificates of completion from course **pass criteria**, rendered to PDF with a **QR verification link**. 🔵 Pairs with the row above: badges for the machine-readable claim, PDFs for the one a learner emails to an employer. |
| https://github.com/missing-elements/h5p-toolkit | **MIT** (`LICENSE@main`, 1,073 B, `sha256₁₂ 18f305a9c256`) | 🟢 **Self-hosted H5P with no H5P server** — a player web component that plays `.h5p` files **offline**, 10 ★, pushed 2026-11-19. H5P is the interactive-content format already inside most Moodle and Canvas deployments; this decouples it from the platform that normally has to host it, which is exactly the constraint `compose/patterns.md` **P14** hits in offline-first delivery. |
| https://github.com/jonsorr/D2L_Brightspace_APIs | **MIT** (`LICENSE@main`, 1,074 B, `sha256₁₂ 9d02fbcfc698`) | **Ready-to-use tools on the D2L Brightspace API, each a single self-contained script.** 🔴 **Not the first Brightspace row** — `p914` closed that seam with `RohanMuppa/brightspace-mcp-server` (MIT, 68 ★), and `verticals/solutions.md` carries two more. 🔵 **What is new is the shape:** every Brightspace row this base holds is an **MCP bridge**; this one is **direct REST with no agent runtime in the path**, which is the form that fits a CI job, a nightly registrar sync or a migration. Complements the MCP row rather than replacing it. 🟡 Created 2026-11-16 — shelved as the seam, not as a dependency. |
| https://github.com/openpatch/bitflow | **MIT** (`LICENSE.md@main`, 1,069 B, `sha256₁₂ 6c8866c27129`) | **Library for building and conducting dynamic, flow-based assessments**, 44 ★, created 2021-03-29, pushed 2026-10-31. 🔵 The highest-star and longest-maintained row in this section, and the only one that models assessment as a *flow* — branching on the learner's response — rather than as a fixed form. |
| https://github.com/mrlvsb/kelvin | **MIT** (`LICENSE@master`, 1,063 B, `sha256₁₂ d94b8adebb28`) | **The code examinator VŠB–TU Ostrava runs in production**, 35 ★, created 2020-01-10, pushed 2026-11-18. 🟢 The `p896` class exactly: institution-maintained plumbing that a star filter buries and an engagement touches on day one. Complements `otter-grader` and `nbgrader` above by being a full examination *service* rather than a grading library. |
| https://github.com/artevelde-uas/canvas-lms-app | 🟢 **ISC** (`LICENSE@main`, 771 B, `sha256₁₂ 4291d4cd3e71`) | **Framework for building custom JS and CSS Canvas LMS themes**, 12 ★, created 2018-10-04, maintained by **Artevelde University of Applied Sciences** (Belgium). 🟢 **This is `T17` in production**: a permissively licensed branding layer, owned by a university, sitting on an **AGPL-3.0** LMS. `T17` was derived from sorting licences; this is the first row in this base that *is* the architecture, maintained for eight years. 🔵 ISC is functionally MIT with shorter wording. |
| https://github.com/dbosk/canvaslms | **MIT** (`LICENSE@master`, 1,074 B, `sha256₁₂ 37f4cab1bcf3`) | **Command-line interface to Canvas LMS**, 9 ★, created 2020-09-08, pushed 2026-11-19, maintained from **KTH**. 🔵 The scriptable half of the Canvas seam — what an agent actually calls when the task is bulk gradebook or enrolment work rather than a UI. |

## Knowledge tracing, continued — the row that measures the measurement, added `p927`

`926-F3` shelved seven knowledge-tracing repositories under *Knowledge tracing with a measured
result attached*, and observed that the three most useful reported results that were **modest or
negative**. `p927` adds the row that sits upstream of all of them.

| Repo | Licence (byte-read) | Role |
|---|---|---|
| https://github.com/10kH/MisconceptDialogue | **MIT** (`LICENSE@main`, 1,129 B, `sha256₁₂ 1d987d9bdc2a`) | 🟢 **The artefact for an AACL-IJCNLP 2026 paper — *"Evaluation Criteria Shape Measured Success in LLM Math Tutoring"***, 1 ★, pushed 2026-11-14. 🔵 **For a knowledge base whose standing caveat is *"no credible primary evidence of learning-outcome gains from AI at scale"*, this is the strongest available answer when a client asks for a number** — because it does not supply one. It argues that the *criteria* decide the measured result, which reframes the client question from *"what is the gain"* to *"against which criteria, chosen by whom"*. That second question is one a studio can scope, price and deliver; the first is not. Use it as the opening reference for `compose/patterns.md` **P7**. |
| https://github.com/online-ml/river | 🟢 **BSD-3-Clause** (`LICENSE@main`, 1,528 B, `sha256₁₂ e87f2c8f1ba6`) | **The online / incremental machine-learning library for Python** — 6,151 ★, pushed 2026-11-17, the merger of `creme` and `scikit-multiflow`. 🟢 **Added `p928`, and it is the single most useful infrastructure row this base has added for *adaptive* learning.** Every mastery model in this KB — BKT in `CAHLR/OATutor`, IRT in the knowledge-graph rows — needs parameters that update **per interaction**, not per retraining run. `river` is the mature, permissive, well-tested substrate for exactly that: incremental classifiers, regressors, drift detectors and online metrics that take one observation at a time. 🔵 **This is `T48` in its clearest form** — education's useful new permissive supply arriving as *infrastructure* under a name that contains no education word, so no education-named query will ever return it. |
| https://github.com/cognitive-engineering-lab/mdbook-quiz | 🟢 **`MIT OR Apache-2.0`** (disjunctive — **no root `LICENSE`**; `LICENSE-MIT` 1,035 B `sha256₁₂ 1847e0e06981` + `LICENSE-APACHE` 10,172 B `sha256₁₂ 59899c6091b5`; `Cargo.toml@main` declares `license = "MIT OR Apache-2.0"`, all byte-read `p928`) | **mdBook preprocessor that embeds interactive quizzes directly in Markdown course material**, 155 ★, pushed 2026-10-25, from **Brown University's Cognitive Engineering Lab**. Three question types, byte-read from the README's schema: `MultipleChoice`, `ShortAnswer` and 🟢 **`Tracing`** — the student predicts a program's output, which is a genuinely programming-specific assessment form and the reason this is more than a quiz widget. Quizzes are `.toml` files referenced from the book, so **the item and the material it tests live in one artefact and one review cycle**. 🔵 **The missing retrieval-practice half of `P51`'s courseware line**, which generates and delivers lessons permissively but has had no permissive in-page assessment component. 🟡 **Scope checked `p928`: the README documents no answer logging, telemetry or results backend** — capture is yours to build, and `P56` says so explicitly. 🔴 **The search channel reports this repo as plain `Apache-2.0`** — see `T70`. | North America — Brown University |
| https://github.com/david-04/quiz-mate | 🟢 **ISC** (`LICENSE@main`, 779 B, `sha256₁₂ 80724804a81d`) | **Self-hosted real-time multiple-choice quiz engine**, 60 ★, pushed 2026-07-10; a maintained fork of `adan2013/Quizario`. **No database, single self-contained Node process, Docker image provided.** 🔵 The live-classroom companion to `mdbook-quiz`'s asynchronous one, and the lightest thing in this base to put in front of a client in a workshop. ISC is functionally MIT with shorter wording. |
| https://github.com/cmlonder/notebooklm-chunker | 🟢 **MIT** (`LICENSE@main`, 1,065 B, `sha256₁₂ 19ce1724bc9e`) | **Heading-aware PDF chunking with resumable sources**, 21 ★, pushed 2026-11-15, published to PyPI with CI and a desktop build. 🔵 **The unglamorous row that decides whether a document-grounded tutor works.** Every RAG tutor in `agents/top.md` is only as good as its chunk boundaries, and splitting a textbook on headings rather than token windows is what keeps a retrieved passage pedagogically coherent. Pair with `Memorwise` for the on-device path in `P52`. |
| https://github.com/mcgrizzz/Yomine | 🟢 **`MIT OR Apache-2.0`** (disjunctive — **no root `LICENSE`**; `LICENSE-MIT` 1,065 B `sha256₁₂ 116f5aa90c69` + `LICENSE-APACHE` 11,357 B `sha256₁₂ c71d239df917`; `Cargo.toml@main` declares `license = "MIT OR Apache-2.0"`, byte-read `p928`) | **Japanese vocabulary mining**: turns books, subtitles and video into **ranked** vocabulary lists and **suppresses words the learner already knows by reading their Anki collection**, 67 ★, pushed 2026-11-10, Rust. 🔵 **The known-state integration is the transferable idea** — it is the cheapest form of learner modelling there is, it needs no model, and it is the same move `P56` makes with `river` at higher cost. 🔴 Search channel reports plain `Apache-2.0` — `T70`. | APAC — Japanese |
| https://github.com/mistval/kotoba | 🟢 **MIT** (`LICENSE@master`, 1,064 B, `sha256₁₂ 32aad86d5c86`) | **Japanese-learning Discord bot plus web frontend and API**, 208 ★, created 2018, a monorepo of semi-independent parts (`bot`, `kotobaweb` React frontend, Express `api`, shared `common`). 🔵 **Eight years of production on a chat surface.** For `T22` (differentiation by delivery surface) this is the longest-running evidence in the base that a learning tool can live entirely inside a messaging platform, with no LMS and no institution. | APAC — Japanese |
| https://github.com/14flavius/GradeShelf | 🟢 **MIT** (`LICENSE@main`, 1,070 B, `sha256₁₂ a0fab3c5090c`) | **Self-hosted, multi-user grade tracker and exam planner** — subjects, weighted averages, exam scheduling; documented install, update and backup path, 24 ★, pushed 2026-11-16. 🔵 Small and unglamorous, and it is the **learner-owned** counterpart to the institution-owned gradebook: useful as the student-side surface in `P56` step 5 when the client will not expose the LMS gradebook. |
| https://github.com/houselearning/home | 🟢 **Apache-2.0** (`LICENSE@main`, 11,357 B, `sha256₁₂ c71d239df917` — byte-identical to the canonical Apache text) | **Browser-based educational mini-games and activities**, 46 ★, pushed 2026-11-12, with a published roadmap and a documented Firestore access model. 🟡 **Shelved at its real weight**: a small lessons site, not a platform. It earns its row as a permissive worked example of game-shaped activities with a stated data model, which `P51`'s courseware line can borrow from. 🔴 **Firestore is a managed Google dependency** — the activities are portable, the backend is not. |


## The institutional spine from the paginated channel — added `p929`

🔵 **Why this section is narrow.** `p928` already measured the personal-LMS-client stratum (136
rows, 127 at ≤2 ★) and drew the right conclusion from it: *the seam is reachable without
procurement, and none of these is a dependency you can adopt.* This pass does not restate that. It
adds the layer underneath — the **institutional** systems `927-F5` said are the part worth adopting
— plus the two campus bridges whose **design** is worth forking even though the repositories are
not. All grants **byte-read** this pass (40 probes, 40 × `200`, zero 404s).

### Institutional systems, permissive and engineered rather than demonstrative

| Repo | Licence | Role |
|---|---|---|
| https://github.com/Dhruv-Cmds/University-Management | MIT (byte-read `1,067 B`) | University management API: **FastAPI, async SQLAlchemy, MySQL, JWT, RBAC, Docker, Pytest and k6 load tests**. 🟢 The RBAC and load-testing layers are what separate it from the dozens of CRUD "college management" repos in the same backlog — the only row in its cohort that shipped evidence of being engineered for load. |
| https://github.com/sayanpal514-hue/Student-Management-System | MIT (byte-read `1,072 B`) | **Multi-tenant** student management ERP — Next.js, Fastify, PostgreSQL, React Native — with attendance, fees and AI alerts. 🔵 Multi-tenancy is the property `P49`'s multi-client studio platform needs and almost nothing in this base has. |
| https://github.com/OMI-KALIX/campuscore-API | MIT (byte-read `1,072 B`) | Lightweight student-management REST API (FastAPI, PostgreSQL, SQLAlchemy, Pydantic). Explicitly a prototype — a starting skeleton, not a product. |
| https://github.com/AyusmanNanda/college-management-system | MIT (byte-read `1,090 B`) | College management system, Vite + React front end, JavaScript back end. The least engineered of the four; listed for completeness of the tier. |
| https://github.com/Gestusition/Quiz-LMS | MIT (byte-read `1,068 B`) | Full-stack AI LMS: role-based accounts, course and department management, **question banks**, timed quiz attempts, REST API. 🔵 A permissive LMS core with assessment built in is rare — every major LMS in this file is AGPL or GPL. |

### Two campus bridges worth forking for their design, per `p928`'s own advice

| Repo | Licence | Why this one, specifically |
|---|---|---|
| https://github.com/KoukeNeko/Moodle-CLI | MIT (byte-read `1,066 B`) | Institution-independent **Moodle** CLI *and* MCP server behind a **versioned JSON contract**. 🟢 The only row in the stratum with a declared interface contract — fork the contract, not the client. |
| https://github.com/jackdsjk/awesome-monash-tools | MIT (byte-read `1,065 B`) | **Monash University**: 22 tools across Ed, Moodle, Gmail and OnTrack, **read-only by construction**. 🟢 Read-only by construction is the single design decision that makes a security review survivable, and `929-F2` is why that review will happen. |

🟡 **Caveat for the whole section.** These rows sit between 2 and 9 ★, which `928-F2` established is
the normal condition of this market rather than a defect. They are shelved for **architecture and
grant**; none is an adoption recommendation.

## Gaps and caveats

- **`openedx/XBlock` and `openedx/xblock-sdk` exist but are not in the tables above.**
  `openedx/XBlock/master/README.rst` returns `200`, so the repos are real, but no licence
  file could be fetched by any name tried, so we will not assert a licence. Treat the XBlock
  SDK as available and confirm its licence directly before use.
- 🟢 **Both "no root licence file" repos are now resolved, and neither was unlicensed (p897).**
  `moodlehq/moodleapp` grants **Apache-2.0** at **`main/COPYING.txt`** (11,358 B, byte-read) —
  genuinely different from Moodle core's GPL-3.0, so still do not assume the app inherits the
  platform's licence, but the grant is explicit rather than detector-inferred.
  🔴 **`OS4ED/openSIS-Classic` is GPL-2.0, not licence-unclear.** Its `README.md` links the full
  text and it is really there, at **`master/docs/License.txt`** (17,286 B, `sha256₁₂ 224ac3d403e3`).
  The earlier "nothing in the repo says so" was this KB's probe set failing, not the repo:
  **every path we try is at the repository root**, and openSIS keeps its grant one directory down.
  GPL-2.0 is still strong copyleft — the deployment advice in `verticals/solutions.md` is
  unchanged — but *"get written clarification"* is no longer the reason; the licence is known.
- 🟡 **Method fix (p897): extend the licence probe with a `docs/` prefix.** The probe set grew from
  8 to 12 filenames in p896 after `COPYING.txt`/`LICENSE.TXT` misses; openSIS shows the remaining
  axis is **directory, not filename**. Trying `docs/License.txt`, `doc/`, `legal/` and `LICENSES/`
  against each branch would have found it on the first pass. Until that runs, a `NO-LICENSE-FILE`
  in the appendix means *"not at the root"*, and must not be read as *"unlicensed"*.
- 🔴 **The Frappe family carries three different licences, and the popular write-ups get it wrong.**
  Byte-read p897: **`frappe/frappe` is MIT** (the low-code *framework*, 11,120 ★),
  **`frappe/lms` is AGPL-3.0** (33,893 B of verbatim AGPL text, 3,429 ★), and
  **`frappe/education` is GPL-3.0** (a 19-byte `license.txt` reading only *"License: GNU GPL V3"*).
  Several 2026 "best open-source LMS" comparisons list **Frappe LMS as MIT**; that is the
  framework's licence attached to the wrong repo. For a client who needs to keep a derivative
  closed, the distinction is the whole decision — **AGPL-3.0 is network-triggered copyleft.**
- **`projectfedena/fedena` is not a candidate, despite third-party tables listing it as
  Apache-2.0 (p892).** SPDX `NONE`, no licence file under any of four names on either branch,
  last push 2020-05-18. All rights reserved and abandoned. Recorded here and in
  `verticals/solutions.md` so it is not re-proposed.
- **No open-source student information system qualifies as a *foundation*.** The SIS options
  (RosarioSIS, openSIS, Gibbon, i-educar, GegoK12) are in `verticals/solutions.md` — they are
  deployable products, not libraries to build on. There is no Ed-Fi-grade open SIS core.
- **Star counts and last-push dates are measured** via batched `repo:` qualifiers against
  `gh api search/repositories`; see `agents/top.md` for method. 🟢 **The three repos previously
  recorded here as unretrievable were rename aliases, resolved in `p896`** —
  `openedx/openedx-platform` (8,242 ★), `OpenHands/OpenHands` (93,731 ★) and
  `LibreChat-AI/LibreChat` (47,317 ★). A slug that serves `200` on `raw.githubusercontent.com`
  but returns 0 hits from a `repo:` qualifier has been renamed, because raw follows GitHub's
  rename redirects and search does not. **169 of 172 live slugs in this KB resolve on both
  channels; those three were the only failures and all three are now resolved.**

## Appendix — verified metrics table (2026-11-18)

Measured, not asserted. Stars and SPDX licence from `gh api search/repositories`
(batched `repo:` qualifiers); licence text independently read from
`raw.githubusercontent.com`. `SPDX` of `NOASSERTION` means GitHub's detector could not
classify the licence file — usually a modified or dual licence — and the text column is
then the one to trust. No repo in this set is archived.

| Repo | ★ | SPDX | Licence text read | Last push | Days idle |
|---|---|---|---|---|---|
| `ollama/ollama` | 187,466 | MIT | MIT | 2026-11-18 | 0 |
| `openai/whisper` | 113,086 | MIT | MIT | 2026-08-31 | 79 |
| `vllm-project/vllm` | 97,125 | Apache-2.0 | Apache-2.0 | 2026-11-18 | 0 |
| `infiniflow/ragflow` | 94,355 | Apache-2.0 | Apache-2.0 | 2026-11-18 | 0 |
| `opendatalab/MinerU` | 83,893 | NOASSERTION | Apache-2.0 | 2026-11-16 | 2 |
| `docling-project/docling` | 70,725 | MIT | MIT | 2026-11-18 | 0 |
| `mem0ai/mem0` | 69,158 | Apache-2.0 | Apache-2.0 | 2026-11-17 | 1 |
| `BerriAI/litellm` | 63,462 | NOASSERTION (API) | **MIT except `litellm/enterprise/` — byte-verified p891** | 2026-11-18 | 0 |
| `crewAIInc/crewAI` | 61,058 | MIT | MIT | 2026-11-18 | 0 |
| `HKUDS/DeepTutor` | 60,165 | Apache-2.0 | Apache-2.0 | 2026-11-15 | 3 |
| `odoo/odoo` | 55,884 | NOASSERTION | LGPL | 2026-11-18 | 0 |
| `langchain-ai/langgraph` | 45,093 | MIT | MIT | 2026-11-18 | 0 |
| `Crosstalk-Solutions/project-nomad` | 43,902 | Apache-2.0 | Apache-2.0 | 2026-11-17 | 1 |
| `THU-MAIC/OpenMAIC` | 43,856 | MIT | MIT | 2026-11-18 | 0 |
| `patchy631/ai-engineering-hub` | 41,974 | MIT | MIT | 2026-11-01 | 17 |
| `appsmithorg/appsmith` | 41,268 | Apache-2.0 | Apache-2.0 | 2026-11-18 | 0 |
| `datalab-to/marker` | 40,969 | Apache-2.0 | Apache-2.0 | 2026-11-14 | 4 |
| `HKUDS/LightRAG` | 40,754 | MIT | MIT | 2026-11-18 | 0 |
| `qdrant/qdrant` | 35,619 | Apache-2.0 | Apache-2.0 | 2026-11-17 | 1 |
| `ankitects/anki` | 32,874 | NOASSERTION | AGPL-3.0 | 2026-11-17 | 1 |
| `stanford-oval/storm` | 31,906 | MIT | MIT | 2025-09-30 ⚠️ | 414 |
| `assafelovic/gpt-researcher` | 30,768 | Apache-2.0 | Apache-2.0 | 2026-11-12 | 6 |
| `chroma-core/chroma` | 29,709 | Apache-2.0 | Apache-2.0 | 2026-11-13 | 5 |
| `HumanSignal/label-studio` | 28,724 | Apache-2.0 | Apache-2.0 | 2026-11-18 | 0 |
| `promptfoo/promptfoo` | 27,399 | MIT | MIT | 2026-11-18 | 0 |
| `deepset-ai/haystack` | 27,040 | Apache-2.0 | Apache-2.0 | 2026-11-17 | 1 |
| `SYSTRAN/faster-whisper` | 26,844 | MIT | MIT | 2026-11-12 | 6 |
| `temporalio/temporal` | 24,466 | MIT | MIT | 2026-11-18 | 0 |
| `Unstructured-IO/unstructured` | 15,762 | Apache-2.0 | Apache-2.0 | 2026-11-17 | 1 |
| `EleutherAI/lm-evaluation-harness` | 14,498 | MIT | MIT | 2026-11-04 | 14 |
| `apereo/cas` | 11,403 | Apache-2.0 | Apache-2.0 | 2026-11-18 | 0 |
| `bigbluebutton/bigbluebutton` | 9,282 | LGPL-3.0 | LGPL | 2026-11-18 | 0 |
| `jupyterhub/jupyterhub` | 8,368 | BSD-3-Clause | OTHER | 2026-11-05 | 13 |
| `moodle/moodle` | 7,620 | GPL-3.0 | NO-LICENSE-FILE | 2026-11-17 | 1 |
| `oppia/oppia` | 6,998 | Apache-2.0 | Apache-2.0 | 2026-11-18 | 0 |
| `instructure/canvas-lms` | 6,918 | AGPL-3.0 | AGPL-3.0 | 2026-11-10 | 8 |
| `CTFd/CTFd` | 6,917 | Apache-2.0 | Apache-2.0 | 2026-11-10 | 8 |
| `netless-io/flat` | 6,443 | MIT | MIT | 2026-11-10 | 8 |
| `argilla-io/argilla` | 5,204 | Apache-2.0 | Apache-2.0 | 2026-11-16 | 2 |
| `open-spaced-repetition/fsrs4anki` | 4,142 | MIT | MIT | 2026-08-14 | 96 |
| `frappe/lms` | 3,429 → **3,447** (`p942`) | AGPL-3.0 | AGPL-3.0 | 2026-11-23 | 0 |
| `OpenVidu/openvidu` | 2,146 | Apache-2.0 | Apache-2.0 | 2026-11-17 | 1 |
| `iiab/iiab` | 2,053 | GPL-2.0 | LGPL | 2026-11-13 | 5 |
| `jupyterhub/zero-to-jupyterhub-k8s` | 1,727 | NOASSERTION | Apache-2.0 | 2026-11-15 | 3 |
| `Khan/perseus` | 1,600 | MIT | MIT | 2026-11-18 | 0 |
| `OpenHands/software-agent-sdk` | 1,406 | MIT | MIT | 2026-11-18 | 0 |
| `jupyter/nbgrader` | 1,370 | BSD-3-Clause | **BSD-3-Clause — byte-read p897** (`main/LICENSE`, 1,512 B, `sha256₁₂ 3a83d5b8e22c`, *"Copyright (c) 2014 Project Jupyter Contributors"*) | 2026-11-03 | 15 |
| `sakaiproject/sakai` | 1,240 | ECL-2.0 | ECL-2.0 | 2026-11-17 | 1 |
| `Udayraj123/OMRChecker` | 1,196 | MIT | MIT | 2026-09-04 | 75 |
| `learningequality/kolibri` | 1,179 | MIT | MIT | 2026-11-18 | 0 |
| `overhangio/tutor` | 1,133 | AGPL-3.0 | AGPL-3.0 | 2026-11-17 | 1 |
| `DSpace/DSpace` | 1,115 | BSD-3-Clause | BSD | 2026-11-13 | 5 |
| `pkp/ojs` | 1,058 | GPL-3.0 | GPL-3.0 | 2026-11-17 | 1 |
| `chamilo/chamilo-lms` | 1,025 | GPL-3.0 | GPL-3.0 | 2026-11-18 | 0 |
| `kiwix/kiwix-tools` | 1,006 | GPL-3.0 | GPL-3.0 | 2026-11-09 | 9 |
| `moodlehq/moodleapp` | 1,006 | Apache-2.0 | **Apache-2.0 — byte-read p897** (`main/COPYING.txt`, 11,358 B, `sha256₁₂ cfc7749b96f6`). The `NO-LICENSE-FILE` here was the root-only probe, not the repo. | 2026-11-17 | 1 |
| `openeducat/openeducat_erp` | 913 | NOASSERTION (API) | **LGPL-3.0 — byte-verified p891** | 2026-11-16 | 2 |
| `ls1intum/Artemis` | 832 | MIT | MIT | 2026-11-18 | 0 |
| `autolab/Autolab` | 808 | Apache-2.0 | Apache-2.0 | 2026-11-17 | 1 |
| `portabilis/i-educar` | 727 | GPL-2.0 | LGPL | 2026-11-13 | 5 |
| `frappe/education` | 712 | NOASSERTION | 🔴 **GPL-3.0 — byte-read p897** (`develop/license.txt`, **19 B**: the whole file is the string *"License: GNU GPL V3"*). A declaration, not a grant text — see the Frappe note above the table. | 2026-10-30 | 19 |
| `francoisjacquet/rosariosis` | 654 | GPL-2.0 | GPL-2.0 | 2026-11-16 | 2 |
| `GibbonEdu/core` | 641 | GPL-3.0 | GPL-3.0 | 2026-11-18 | 0 |
| `open-scratch/teaching-open` | 637 | Apache-2.0 | Apache-2.0 | 2026-07-06 | 135 |
| `Koha-Community/Koha` | 602 | GPL-3.0 | GPL-3.0 | 2026-11-17 | 1 |
| `LearningLocker/learninglocker` | 587 | GPL-3.0 | GPL-3.0 | 2024-05-30 ⚠️ | 902 |
| `PrairieLearn/PrairieLearn` | 533 | NOASSERTION | MIT | 2026-11-18 | 0 |
| `opencast/opencast` | 513 | ECL-2.0 | ECL-2.0 | 2026-11-18 | 0 |
| `ILIAS-eLearning/ILIAS` | 512 | GPL-3.0 | GPL-3.0 | 2026-11-17 | 1 |
| `instructure/instructure-ui` | 487 | NOASSERTION | MIT | 2026-11-18 | 0 |
| `openedx/codejail` | 477 | Apache-2.0 | Apache-2.0 | 2026-11-16 | 2 |
| `OpenOLAT/OpenOLAT` | 452 | NOASSERTION | Apache-2.0 | 2026-11-17 | 1 |
| `ECNU/EduWork` | 378 | MulanPSL-2.0 | **MulanPSL-2.0 AND MIT** — p886 byte-read **re-confirmed p897**: `main/LICENSE` 9,233 B `sha256₁₂ eb7a1d713eb9` (木兰宽松许可证, 第2版) **and** `main/LICENSE-MIT` 1,085 B `sha256₁₂ dc719b536b8f`. | 2026-11-18 | 0 |
| `tsugiproject/tsugi` | 377 | Apache-2.0 | Apache-2.0 | 2026-11-17 | 1 |
| `Cvmcosta/ltijs` | 373 | Apache-2.0 | Apache-2.0 | 2026-11-11 | 7 |
| `OS4ED/openSIS-Classic` | 351 | NONE | 🔴 **GPL-2.0 — byte-read p897** at **`master/docs/License.txt`** (17,286 B, `sha256₁₂ 224ac3d403e3`, BOM + *"GNU GENERAL PUBLIC LICENSE Version 2, June 1991"*). **Not unlicensed** — the grant is one directory down. | 2026-10-26 | 23 |
| `adlnet/ADL_LRS` | 335 | Apache-2.0 | Apache-2.0 | 2025-11-14 ⚠️ | 369 |
| `vishalsachdev/canvas-mcp` | 334 | MIT | MIT | 2026-11-18 | 0 |
| `openfun/richie` | 318 | MIT | MIT | 2026-11-18 | 0 |
| `Li-Evan/BloomTutor` | 313 | MIT | MIT | 2026-11-17 | 1 |
| `CAHLR/OATutor` | 282 | MIT | MIT | 2026-11-17 | 1 |
| `jupyterhub/nbgitpuller` | 237 | BSD-3-Clause | BSD | 2026-11-02 | 16 |
| `OpenPronounce/OpenPronounce` | 221 | MIT | MIT | 2026-11-09 | 9 |
| `learningequality/studio` | 212 | MIT | MIT | 2026-11-18 | 0 |
| `zijinz456/OpenTutor` | 181 | MIT | MIT | 2026-11-17 | 1 |
| `h5p/h5p-php-library` | 156 | GPL-3.0 | GPL-3.0 | 2026-11-10 | 8 |
| `openfun/marsha` | 152 | MIT | MIT | 2026-11-17 | 1 |
| `yetanalytics/lrsql` | 144 | Apache-2.0 | Apache-2.0 | 2026-11-14 | 4 |
| `openedx/paragon` | 141 | Apache-2.0 | Apache-2.0 | 2026-11-17 | 1 |
| `IIC2233/Syllabus` | 129 | NONE | **Confirmed unlicensed p897** — 42 root probes (3 branches × 14 filenames) plus the `docs/` prefix, all 404. ⛔ No grant: course material from PUC Chile, not reusable code. | 2026-11-17 | 1 |
| `flysheep-ai/education-skills` | 125 | MIT | MIT | 2026-01-30 ⚠️ | 292 |
| `Open-TutorAi/open-tutor-ai-CE` | 118 | BSD-3-Clause | 🟢 **BSD-3-Clause, verbatim — byte-read p897** (`main/LICENSE`, 1,531 B, `sha256₁₂ 57c341d09920`). Three numbered clauses + the standard disclaimer, unmodified; only the copyright line is custom (*"Mohamed El hajji On behalf of all R2D-dev"*). **The SPDX channel was right and this column was wrong.** | 2026-06-26 | 145 |
| `ls1intum/Apollon` | 106 | MIT | MIT | 2026-11-17 | 1 |
| `instructure/common-cartridge-viewer` | 95 | MIT | MIT | 2026-11-04 | 14 |
| `wenflow-org/wenflow` | 72 | MIT | MIT | 2026-11-12 | 6 |
| `openedx/edx-proctoring` | 69 | AGPL-3.0 | AGPL-3.0 | 2026-11-17 | 1 |
| `openedx/edx-ora2` | 64 | AGPL-3.0 | AGPL-3.0 | 2026-11-13 | 5 |
| `1EdTech/openbadges-validator-core` | 61 | Apache-2.0 | Apache-2.0 | 2025-11-04 ⚠️ | 379 |
| `Gego-K12/gegok12` | 57 | NOASSERTION | MIT | 2026-09-23 | 56 |
| `moodlehq/wiki-rag` | 54 | BSD-3-Clause | BSD | 2026-06-15 | 156 |
| `openfun/ralph` | 52 | MIT | MIT | 2026-11-17 | 1 |
| `learningequality/ricecooker` | 32 | MIT | MIT | 2026-11-02 | 16 |
| `Ed-Fi-Alliance-OSS/Ed-Fi-ODS` | 28 | Apache-2.0 | Apache-2.0 | 2026-11-17 | 1 |
| `ls1intum/Ares` | 27 | MIT | MIT | 2026-11-03 | 15 |
| `Citolab/qti-components` | 18 | GPL-3.0 | GPL-3.0 | 2026-11-17 | 1 |
| `ls1intum/edutelligence` | 17 | MIT | MIT | 2026-11-17 | 1 |
| `AI-for-Education/pedagogy-benchmark` | 13 | MIT | MIT | 2026-11-16 | 2 |
| `ls1intum/Pyris` | 12 | MIT | MIT | 2026-06-03 | 168 |
| `warleysr/ankipa` | 10 | MIT | MIT | 2026-11-07 | 11 |
| `learningequality/le-utils` | 7 | MIT | MIT | 2026-11-02 | 16 |
| `virtualryder/edu-ai-agents` | 4 | NOASSERTION | MIT | 2026-10-10 | 39 |
| `LMS-COMPASSO/lms` | 1 | MIT | MIT | 2026-11-17 | 1 |
| `Abdulrahman-hayatu/lessonplan-ng` | 0 | Apache-2.0 | Apache-2.0 | 2026-10-28 | 21 |
| `bishoynabilanis/jessica` | 0 | MIT | MIT | 2026-11-18 | 0 |
| `mayuribagga/ai-worksheet-maker` | 0 | MIT | MIT | 2026-10-26 | 23 |
| `vulinh1704/ai-tutor-agent` | 0 | MIT | MIT | 2026-11-16 | 2 |

⚠️ = no push in over nine months. **Maintenance risk, flagged explicitly:**

- **`LearningLocker/learninglocker`** (587 ★) — last push 2024-05-30, 902 days idle.
- **`stanford-oval/storm`** (31,906 ★) — last push 2025-09-30, 414 days idle.
- **`1EdTech/openbadges-validator-core`** (61 ★) — last push 2025-11-04, 379 days idle.
- **`adlnet/ADL_LRS`** (335 ★) — last push 2025-11-14, 369 days idle.
- **`flysheep-ai/education-skills`** (125 ★) — last push 2026-01-30, 292 days idle.


## The curated-index tier — added `p923`, discharging `922-G3`

A **catalogue** is the artefact a localisation engagement copies from first: its curation *is* the
deliverable, and copying it is the fastest way to inherit somebody else's reading of a market.
Twenty national catalogues are now byte-read across the twenty-tier table. 🔴 **Thirteen carry no
grant at all, and one more grants only in prose.** Full census and hashes in
[`repos/trending.md`](trending.md) and
[`evidence/catalogue-grant-census.2026-11-19-p923.tsv`](../evidence/catalogue-grant-census.2026-11-19-p923.tsv).

### 🟢 The two a studio can actually copy

| Catalogue | Tier | ★ | Grant — byte-read | Notes |
|---|---|---|---|---|
| [`crownpku/Awesome-Chinese-NLP`](https://github.com/crownpku/Awesome-Chinese-NLP) | ZH | 7,920 | 🟢 **Apache-2.0** — 11,357 B, `c71d239df917` | a *software* licence on an index; idle since 2023-07-27 |
| [`wannaphong/Awesome-Lao-NLP`](https://github.com/wannaphong/Awesome-Lao-NLP) | LO | 19 | 🟢 **MIT** | `p922`'s counter-example, still the only MIT one |

### 🟡 Granted, but as *content* — read the scope before you build

| Catalogue | Tier | ★ | Grant — byte-read | What it obliges |
|---|---|---|---|---|
| [`taishi-i/awesome-japanese-nlp-resources`](https://github.com/taishi-i/awesome-japanese-nlp-resources) | JA | 1,031 | 🟡 **CC0-1.0** — 7,048 B, `a2010f343487` | nothing — public-domain dedication |
| [`bilalabic/awesome-turkish-datasets`](https://github.com/bilalabic/awesome-turkish-datasets) | TR | 9 | 🟡 **CC-BY-4.0** — 18,657 B, `9ba9550ad484` | attribution |
| [`JousiaPiha/awesome-finnish-nlp`](https://github.com/JousiaPiha/awesome-finnish-nlp) | FI | 5 | 🟡 **CC0-1.0** — same payload as `taishi-i` | nothing |
| [`tuanone123/awesome-vietnamese-llm-dataset`](https://github.com/tuanone123/awesome-vietnamese-llm-dataset) | VI | 0 | 🟡 **CC0-1.0** — 6,460 B, `f0f96b4f190e` | nothing |
| 🔴 **`commoncrawl/awesome-low-resource-languages`** — [address corrected `p930`](https://github.com/commoncrawl/awesome-low-resource-languages), published here as `jnehring/awesome-low-resource-languages` (still redirects); **2 ★**, pushed 2026-03-16 | cross | — | 🔴 **CC-BY-SA-4.0 — IN PROSE ONLY, no `LICENSE` file** | **share-alike on a derived index** — and *invisible to both channels* (`923-F6`) |

### 🔴 Ungranted, and three of them are the largest in their tier

`fighting41love/funNLP` (**84,685 ★**, ZH) · `AiHubCN/Awesome-Chinese-LLM` (22,786 ★, ZH) ·
`AI4Bharat/indicnlp_catalog` (641 ★, HI) · `datanada/Awesome-Korean-NLP` (661 ★, KO) ·
`banglakit/awesome-bangla` (580 ★, BN) · `01walid/awesome-arabic` (562 ★, AR) ·
`oroszgy/awesome-hungarian-nlp` (287 ★, HU) · `h9-tec/Awesome_Arabic_NLP` (260 ★, AR) ·
`seanghay/awesome-khmer-language` (207 ★, KM) · `changukshin/Awesome-Korean-NLP-Papers` (201 ★, KO) ·
`xbklairith/Awesome-Thai-Library` (64 ★, TH) · `yusufusta/awesome-turkish-nlp` (48 ★, TR) ·
`davidsbatista/awesome-Portuguese-NLP` (19 ★, PT)

🔵 **Tagalog, Czech, Amharic, Swahili and Basque have no catalogue at all** on the query shape
tested — and four of those five have a *maintained permissive library*. A tier can have an
adoptable stack and no curated index; declared as `923-G4`, because one query shape is one query
shape.

## `923-R1` — the role predicate, written down so it is applied by instrument and not by taste

`922-G5` recorded that `922-R1`'s role test was *"applied by judgement, not by an instrument"* and
asked for a checklist the next pass applies **before** grading. This is it. Every test is keyed to
a real false positive this base produced, not to a hypothetical.

| # | Test | Fails when… | Fixture that forced the test |
|---|---|---|---|
| 1 | **Identity** — does the artefact name *this tier's language* in its own title or description? | the search channel token-matched something from another language | 🔴 `fighting41love/funNLP` was returned by the **Thai** leg. It is a **Chinese** resource index, and at 84,685 ★ it would have topped the tier |
| 2 | **Class** — is it the class the row claims: catalogue, library, model, or paper list? | a paper list is graded as a resource index, or a tool as a stack | 🔴 `changukshin/Awesome-Korean-NLP-Papers` (201 ★) is a **paper** list; `fuzzythecat/awesome-spacer` (44 ★) was returned by the KO leg and is a **spacing tool** |
| 3 | **Domain** — is it an artefact of this domain at all? | the query matched on country or language, not on subject | 🔴 `cirosantilli/china-dictatorship` (3,355 ★) was returned by the **ZH NLP** leg |
| 4 | **Generality** — does it serve more than one downstream task, and is it the tier's entry point? | the passing member is an adjacent single-purpose tool | `922-R1`'s own wording; `seanghay/KhmerOCR` failed it in `p922` |
| 5 | **Grant shape** — is the grant the *kind* the row's use implies? | a content licence is counted as a software grant, or copyleft as adoptable | publish `— COPYLEFT`, `— WEAK COPYLEFT` or `— CONTENT LICENCE` rather than collapsing to "granted" |

🔵 **And the reporting rule, which is half the value:** every exclusion names the test it failed, in
its own row. A row that says *"excluded"* and a row that says *"excluded — fails Identity: Chinese
catalogue returned by the Thai leg"* cost the same to write and are worth very different amounts to
the next pass. 🔴 `923-R1` has **not** yet been applied to the twenty-tier library table, which was
graded under `922-R1` — declared as `923-G5`.

## The scholarly system of record — the one tier in this base where the open artefact *is* the production system, added `p965`

🔵 Measured `2026-11-28`. Every address below was resolved with `git ls-remote --symref <url> HEAD` (no API: `gh api repos/{slug}` is `403` here for third-party slugs), and every grant was read as **served bytes on the resolved default branch**, not taken from the API's `license` field. **23 rows, 0 dead addresses, 0 placeholder rows.**

🟢 **Why this tier is different from every other tier in this knowledge base.** Elsewhere the pattern is: a closed system of record, with open tools beside it (retail has no open cold-chain platform; travel has no open connector; accessibility has no open conformance dossier). Here the **repository, the journal platform and the data archive themselves are open, and they are what the sector actually runs.** `DSpace` reports **>3,300 installations**; `pkp/ojs` carries **1,049 forks**, which for a PHP application deployed per-journal is a deployment count wearing a fork's clothes; `IQSS/dataverse` is Harvard's production archive; `inveniosoftware/invenio-app-rdm` is the platform under CERN's Zenodo. 🔴 **This is not generosity and it should not be sold as community spirit — it is the only configuration in which the institution that bears the cost is also the institution that keeps the record.** See `intel/trends.md` `T85`.

### The platforms — systems of record

| Repo | Licence — measured as served bytes | ★ / forks | Default branch · HEAD | Region | Why it matters |
|---|---|---|---|---|---|
| [`DSpace/DSpace`](https://github.com/DSpace/DSpace) | 🟢 **BSD-3-Clause** · `1,504 B` · sha256₁₂ `baf9ee18d437` · © 2002-2021 LYRASIS | **1,119★** / **1,510** | `main` · `7ad52048c314` · `2026-11-23` | Global | The institutional-repository default, **>3,300 recorded installations**. `10.0` (May/June 2026 — sources split on `2026-05-28` vs `2026-06-01`) merged DSpace-CRIS: audit trails on item changes, **Crossref DOI registration**, and a new **`Dataset` entity type**. `10.1` was security and bug fixes only; `11.0` is planned May/June 2027 to finish the CRIS merge. 🔴 The `1,504 B` grant is not the whole rights story: the root also serves **`LICENSES_THIRD_PARTY` at `91,354 B`**. |
| [`IQSS/dataverse`](https://github.com/IQSS/dataverse) | 🟢 **Apache-2.0** — `LICENSE.md` · `10,889 B` · sha256₁₂ `194b865caa80` · 🔴 **the API reported `NOASSERTION`; see `965-F1`** | **1,081★** / 577 | 🔴 **`develop`**, not `main`/`master` · `00a76f21de07` · `2026-11-27` | North America | Harvard IQSS's research-data repository; `6.11` shipped `2026-07-01`. 🔴 **Two traps in one row:** the default branch is `develop`, so a `main`/`master` licence ladder returns nothing; and the grant is real Apache-2.0 that no classifier will match. |
| [`pkp/ojs`](https://github.com/pkp/ojs) | 🔴 **GPL-3.0** (copyleft) · `35,149 B` · sha256₁₂ `3972dc9744f6` | **1,061★** / **1,049** | `main` · `d37c63cc7ce8` · `2026-11-26` | Global | Open Journal Systems — the journal platform most of the world's non-commercial journals actually run, and the backbone of LATAM diamond OA. 🔴 **Copyleft: deploy and configure it, never embed it.** |
| [`inveniosoftware/invenio-app-rdm`](https://github.com/inveniosoftware/invenio-app-rdm) | 🟢 **MIT** · `1,244 B` · sha256₁₂ `5bc24a42896d` · © 2019-2021 **CERN** | 195★ / 209 | `master` · `ce674d9a51e1` · 🟢 `2026-11-27` | EMEA | **InvenioRDM** — turn-key research data management, the platform under Zenodo. `14.0` shipped `2026-08-07` (publication-date search facet; user-initiated deletion of one's own published records); `13.0` added audit logs and sitemaps. Requires Python 3.14, Node 24+, PostgreSQL 15+, OpenSearch 2.12+. 🟢 **MIT at this scale, from CERN, is the single most reusable grant in this plane.** |
| [`inveniosoftware/invenio`](https://github.com/inveniosoftware/invenio) | 🟢 **MIT** · `1,068 B` · sha256₁₂ `bb94102b891c` · © 2015-2020 CERN | 663★ / 293 | `master` · `70a4d219044d` · `2026-06-29` | EMEA | The underlying digital-library framework. 🟡 5 months static — the activity is in `invenio-app-rdm`, which is where to look. |
| [`samvera/hyrax`](https://github.com/samvera/hyrax) | 🟢 **Apache-2.0** · `11,565 B` · sha256₁₂ `a6f86c647017` | 201★ / 141 | `main` · `0a5e4a3d3d9e` · `2026-11-25` | North America | Rails engine for building repository applications — the "assemble your own" option when DSpace's model does not fit. |
| [`openlibhums/janeway`](https://github.com/openlibhums/janeway) | 🔴 **AGPL-3.0** (strong copyleft) · `34,520 B` · sha256₁₂ `57c8ff33c9c0` | 245★ / 100 | `master` · `7492522712f8` · 🟢 `2026-11-27` | EMEA (UK) | Journals, **preprints**, conference proceedings and books in one platform (Open Library of Humanities). 🔴 AGPL reaches network use: **a hosted service built on it inherits the obligation.** |
| [`samvera/hyku`](https://github.com/samvera/hyku) | 🟡 **Apache-2.0 by the licensor's own appendix notice only** · `682 B` · sha256₁₂ `76f849a868d5` · © 2016 The Board of Trustees of the Leland Stanford Junior University · 🔴 **API said `NOASSERTION`** — see `965-F1` | 108★ / 55 | `main` · `a7dc68963418` · `2026-11-25` | North America | Multi-tenant Hyrax — one deployment, many institutions. 🟡 Usable, with the grant recorded for what it is: **a pointer, not the text.** |

### The registers and the extraction layer — what an agent in this plane actually reads

| Repo | Licence — measured as served bytes | ★ / forks | Default branch · HEAD | Region | Why it matters |
|---|---|---|---|---|---|
| [`grobidOrg/grobid`](https://github.com/grobidOrg/grobid) | 🟢 **Apache-2.0** · `11,189 B` · sha256₁₂ `83559ecf8fcf` | **5,249★** / 579 | `master` · `eb9dad5fc1c1` · 🟢 `2026-11-27` | EMEA (France) | **The most-starred artefact in this entire plane**, and it is not an agent: it is the ML service that turns a scholarly PDF into structured TEI. 🟢 **Every document-ingestion pattern in this plane starts here.** 🔵 Canonical address is `grobidOrg/grobid`; [`kermitt2/grobid`](https://github.com/kermitt2/grobid) serves the **identical HEAD and the identical licence hash** and is the historical address — see `repos/trending.md` `965-R1`. |
| [`grobidOrg/grobid-client-python`](https://github.com/grobidOrg/grobid-client-python) | 🟢 **Apache-2.0** · `11,184 B` · sha256₁₂ `bd0c309214c4` | 416★ / 82 | `master` · `e1b9495701c7` · `2026-11-10` | EMEA | The supported Python client. 🔵 `11,184 B` — a *third* distinct byte-length for Apache-2.0 on this one shelf. |
| [`ourresearch/oadoi`](https://github.com/ourresearch/oadoi) | 🟢 **MIT** · `1,079 B` · sha256₁₂ `6f1472c95b46` · © 2015 Impactstory | 407★ / 45 | `master` · `93e1c4cd4bf1` · `2026-10-26` | North America | The backend that powers **Unpaywall** — given a DOI, find a legally free full text. 🟢 The single most useful register for an open-access compliance agent. |
| [`ourresearch/openalex-guts`](https://github.com/ourresearch/openalex-guts) | 🟢 **MIT** · `1,068 B` · sha256₁₂ `233592e3c6b9` · © 2021 OurResearch | 159★ / 14 | `main` · `8b0e87d0589a` · `2026-03-06` | North America | The code that computes **OpenAlex**, the open catalogue of scholarship. 🟡 8.5 months static; the *data service* is what you consume, and the repo is how you understand its semantics. |
| [`ror-community/ror-api`](https://github.com/ror-community/ror-api) | 🟢 **MIT** · `1,079 B` · sha256₁₂ `3b427452506f` · 🔵 © **2017-2019 Crossref** | 67★ / 15 | `master` · `50a146ec1d77` · `2026-10-28` | Global | The **Research Organization Registry** API — resolves an affiliation string to a stable institutional identifier. 🟢 **Resolve the institution with this before letting a model name it**, exactly as `P500` resolves a school URN with GIAS first. |
| [`ror-community/ror-utilities`](https://github.com/ror-community/ror-utilities) | 🟢 **MIT** · `1,060 B` · sha256₁₂ `c14a5e8eff8d` · © 2021 ROR | 11★ / 5 | `main` · `db0fa191b278` · `2026-05-16` | Global | Scripts for working with ROR data in bulk. |
| [`opencitations/ramose`](https://github.com/opencitations/ramose) | 🟢 **ISC** · `1,014 B` · sha256₁₂ `62a327973575` · © 2018-2021 Silvio Peroni | 33★ / 7 | `master` · `bbca0067a077` · `2026-11-25` | EMEA (Italy) | Builds REST APIs over SPARQL endpoints — the machinery under OpenCitations. 🟢 **ISC**, a fourth permissive family on this shelf. |
| [`openaire/iis`](https://github.com/openaire/iis) | 🟢 **Apache-2.0** · `11,358 B` · sha256₁₂ `cfc7749b96f6` | 27★ / 13 | `master` · `d3eb35b41672` · `2026-11-26` | EMEA | OpenAIRE's Information Inference Service — the mining layer that links EU publications, data and funding. 🟢 Alive two days before measurement; **this is the EMEA compliance graph a studio would join against.** |
| [`DMPRoadmap/roadmap`](https://github.com/DMPRoadmap/roadmap) | 🟢 **MIT** · `LICENSE.md` · `1,186 B` · sha256₁₂ `91a3b5bff2fd` · © 2016 University of Edinburgh, Univ. of California etc. | 119★ / 118 | `main` · `870c72bf27f8` · 🟢 `2026-11-27` | Global | **Data-management-plan authoring**, the funder-facing document a grant now requires. 🔴 **A keyword search for `DMPRoadmap` never returned it** — see `965-F3`. |
| [`CDLUC3/dmptool`](https://github.com/CDLUC3/dmptool) | 🟢 **MIT** · `LICENSE.md` · `1,186 B` · sha256₁₂ `91a3b5bff2fd` — 🔵 **byte-identical to the row above** | 🔴 **absent from the search API** · alive by `ls-remote` | `main` · `fa9dc0100d14` | North America | The University of California's DMPTool, the US instance of the same codebase. 🔵 One grant, two national deployments: the clean case for *configure, don't fork*. |
| [`eLifePathways/sciencebeam-parser`](https://github.com/eLifePathways/sciencebeam-parser) | 🟢 **MIT** · `1,075 B` · sha256₁₂ `ba68cb98674e` · © 2020 eLife Sciences Publications, Ltd | 299★ / 33 | `main` · `9a8c7c5881fd` · 🟢 `2026-11-27` | EMEA (UK) | PDF→XML for scholarly documents, the publisher-side alternative to GROBID. 🔵 Note the **org**: `eLifePathways`, not `elifesciences`. |
| [`IQSS/dataverse-frontend`](https://github.com/IQSS/dataverse-frontend) | 🟢 **Apache-2.0** · `11,357 B` · sha256₁₂ `c71d239df917` | 32★ / 27 | `develop` · `1ae74b1cd6fc` · `2026-11-24` | North America | The modernised Dataverse UI. 🔵 **Its licence file is the canonical Apache-2.0 text; the server repo's is not** — one project, two serialisations, and only this one matches. |
| [`DSpace/dspace-angular`](https://github.com/DSpace/dspace-angular) | 🟢 **BSD-3-Clause** · `1,504 B` · sha256₁₂ `baf9ee18d437` — identical to `DSpace/DSpace` | 181★ / 582 | `main` · `b34c454e061f` · `2026-11-24` | Global | The DSpace user interface. 🟢 Byte-identical grant across the org: **when an org *does* keep one notice, say so** — it is the exception, not the rule (compare `scieloorg/*` below). |
| [`pkp/pkp-lib`](https://github.com/pkp/pkp-lib) | 🔴 **GPL-3.0** · `35,149 B` · sha256₁₂ `3972dc9744f6` | 353★ / 501 | `main` · `550cfa5133ad` · `2026-11-26` | Global | The shared library under OJS, OMP and OPS. |
| [`openlibhums/Hydra`](https://github.com/openlibhums/Hydra) | 🔴 **AGPL-3.0** · `34,520 B` · sha256₁₂ `57c8ff33c9c0` | 0★ / 1 | `main` · `7c998232002f` · `2026-10-30` | EMEA (UK) | Janeway plugin for multi-journal workflows. 🔵 `0★` and alive — recorded because a zero is a measurement. |

### 🇧🇷 The LATAM supply, and it is platform code rather than agent code

| Repo | Licence — measured as served bytes | ★ / forks | Default branch · HEAD | Region | Why it matters |
|---|---|---|---|---|---|
| [`scieloorg/packtools`](https://github.com/scieloorg/packtools) | 🟢 **BSD-2-Clause** · `1,289 B` · sha256₁₂ `03aa7e926b57` · © 2013 **SciELO** | 10★ / 26 | `master` · `e712c55ebb62` · 🟢 `2026-11-25` | LATAM | The library and CLI for **SciELO PS XML** — the JATS profile that the largest diamond-OA network on earth publishes in. 🟢 **BSD-2-Clause: the most permissive grant in this plane, on the infrastructure of the region this base serves.** |
| [`scieloorg/scielo-manager`](https://github.com/scieloorg/scielo-manager) | 🟢 **BSD-2-Clause** · `1,328 B` · sha256₁₂ `c0182a8ef5bb` · © 2012 SciELO `<scielo-dev@googlegroups.com>` | 16★ / 11 | 🔴 **`beta`**, not `main`/`master` · `0945f377376d` | LATAM | Journal and article cataloguing, offered to member journals as a service. 🔴 **Default branch is `beta`** — a licence ladder over `{main,master}` reports this repo as ungranted. |
| [`scieloorg/opac`](https://github.com/scieloorg/opac) | 🟢 **BSD-2-Clause** · `1,294 B` · sha256₁₂ `edc3be5186be` · © 2015 **SciELO ORG** | 10★ / 22 | `master` · `bb42ca556280` · 🔴 `pushed 2026-01-26` / **HEAD `2024-11-05`** | LATAM | The public access catalogue — the reader-facing site of a SciELO collection. 🔴 **14.7 months of `pushed_at`-vs-default-branch divergence**; the repository looks maintained and the mainline is two years old. |
| [`scieloorg/Web`](https://github.com/scieloorg/Web) | ⛔ **NO root licence file on `master`** (16-path ladder, all `404`) | 7★ / 22 | `master` · `2046fba28e0d` · `2026-11-24` | LATAM | SciELO Web. 🔴 **Alive four days before measurement and ungranted.** Published as ungranted, not as BSD-by-sibling-inference. |

🔴 **`scieloorg` serves three *different* licence files across three BSD-2-Clause repos** — `1,289 B` / `1,294 B` / `1,328 B`, three distinct hashes, three different holder strings (`SciELO`, `SciELO ORG`, `SciELO <scielo-dev@googlegroups.com>`). 🟢 **Second independent confirmation of the `p942` DfE rule, now in LATAM: attribution is per-repo, not per-estate.** One "contains SciELO code" line in a notice file does **not** satisfy three BSD-2-Clause notices. The rule is now observed on two continents, under two legal traditions, in two different licence families — which is what moves it from an anecdote to a procedure.

### Dormant, and said so rather than shelved quietly

| Repo | Licence | ★ | HEAD date · dormancy | Region | Verdict |
|---|---|---|---|---|---|
| [`titipata/scipdf_parser`](https://github.com/titipata/scipdf_parser) | 🟢 MIT · `LICENSE.txt` `1,075 B` `d3f27b227086` | 458★ / 67 | `2024-03-19` · 🔴 **~32 months** | Global | Scientific-PDF parser. 🔴 **The longest plain dormancy this base has recorded at this star level.** `pushed_at` (`2024-03-21`) and HEAD agree — this is *abandonment*, not the `pushed_at`-vs-HEAD divergence class. |
| [`allenai/papermage`](https://github.com/allenai/papermage) | 🟢 Apache-2.0 · `11,358 B` `51b88fd3e9e2` | 820★ / 67 | `2024-11-07` · 🔴 **~25 months** | North America | AI2's library for NLP/CV over scientific papers. 🔴 **820 stars and two years without a commit.** Use GROBID. 🔵 Its licence file is `11,358 B` — *the same length as* `openaire/iis` and **a different hash**: see `965-F4`. |
| [`DSpace/xoai`](https://github.com/DSpace/xoai) | ⛔ **NO root licence file on default branch `3.x`** (16-path ladder) | 31★ / 55 | `2026-07-27`, `pushed 2026-10-26` | Global | The **OAI-PMH Java toolkit DSpace itself ships**. 🔴 The harvesting component under a BSD-3 platform is itself **ungranted at its default branch, and that branch is named `3.x`** — the second slash-free version-named default branch this base has met after `edu-sharing`'s `maven/fixes/10.0`. |

## Gaps declared in `p965`

- 🔴 **No open deposit/compliance agent exists.** The platforms expose deposit APIs (SWORD, DSpace REST, Dataverse native API, InvenioRDM REST) and **no permissive agent in this plane uses them**. `P501` is written against this gap, not around it.
- 🔴 **Crossref's own code is not on GitHub.** `CrossRef/pdfextract` (508★), `pdfstamp`, `pdfmark` and `reference-matching-evaluation` all carry descriptions reading **"MOVED TO gitlab.com/crossref/…"**. A plane-wide GitHub census therefore *systematically understates* one of the four registries this plane depends on. Not measured this pass; declared.
- 🟡 **The CRIS/RIMS tier was not measured.** DSpace-CRIS is now merged into DSpace 10.0, but the dedicated research-information-management tier (VIVO, Symplectic, Pure, Converis) was not probed. Declared as a **coverage** gap, not as low activity.
- 🟡 **Preprint servers** (OSF/`CenterForOpenScience`, arXiv's own stack, SciELO Preprints) were not probed. Coverage gap.
- 🟡 **Reference/citation managers** (Zotero, JabRef) were not probed. Coverage gap.
- 🔴 **`scieloorg/Web` and `DSpace/xoai` are ungranted and both are live.** Neither is inferred from a sibling repo's licence.

## The money layer under a student record — added `p966`, and the permissive half of it is not education software

Every address below was resolved with `git ls-remote --symref … HEAD` on `2026-11-29` and every grant was read as **served bytes on the resolved default branch**. 32 repositories resolved, 0 dead. Byte counts are the file as served; hashes are the first 12 hex of sha256.

### 🟢 Permissive, and this is what a studio can actually build on

| Repo | ★/forks | Grant, byte-read | Bytes / sha256₁₂ | Default branch | pushed | What it is in this plane |
|---|---|---|---|---|---|---|
| `apache/fineract` | `2,680★/3,031f` | 🟢 Apache-2.0, at **`LICENSE_SOURCE`** | `12,315 B` `7e3b13f42d05` | **`develop`** | `2026-11-29` | Core banking. The loan book for an education-loan scheme — the PM-Vidyalaxmi shape. ⚠️ Grant is **not** at `LICENSE`; see `966-F4`. |
| `killbill/killbill` | `5,873★` | 🟢 Apache-2.0 | `11,357 B` `58d1e17ffe51` | `master` | `2026-11-27` | Subscription billing and payments. **Tuition instalment plans, invoicing, dunning** without writing a billing engine. |
| `apache/fineract-loan-origination` | `17★/16f` | 🟢 Apache-2.0 | `11,311 B` `a0ec22688918` | `main` | `2026-11-29` | Loan application and origination workflow on top of Fineract. |
| `apache/fineract-credit-scorecard` | `23★/29f` | 🟢 Apache-2.0 | `15,984 B` `01a5a9c166b5` | **`develop`** | `2024-07-17` | Credit scoring module. 🟡 **~28 months idle — shelved as dormant, not as current.** |
| `mojaloop/central-ledger` | `60★/95f` | 🟢 Apache-2.0, **stated by hyperlink** | `756 B` `c655d345b00f` | `main` | `2026-11-28` | Scheme-level ledger and settlement for interoperable instant payments. The disbursement rail. ⚠️ See `966-F3` shape 2. |
| `IRS-Public/direct-file` | `4,792★/1,384f` | 🟢 **US-Gov public domain + CC0 1.0** | `1,368 B` `8a2c197266fc` | `main` | `2026-06-11` | A filed federal tax return as working software. The income side of an aid determination. |
| `IRS-Public/fact-graph` | `431★/52f` | 🟢 **US-Gov public domain + CC0 1.0** | `1,308 B` `f59b3f81d754` | `main` | `2026-09-01` | **A declarative fact-graph engine for statutory rules.** The single most reusable artefact in this plane. |
| `IRS-Public/form-builder` | `3★/2f` | 🟢 PD + CC0 1.0 | `1,369 B` `832ba2061e56` | `main` | `2026-11-17` | Declarative presentation layer over Fact Graph. |
| `IRS-Public/form-builder-template` | `1★/2f` | 🟢 PD + CC0 1.0 | `1,369 B` `832ba2061e56` | `main` | `2026-11-17` | Cookiecutter to start a Fact Graph + Form Builder app. |
| `IRS-Public/taxpert` | `1★/2f` | 🟢 PD + CC0 1.0 | `1,369 B` `832ba2061e56` | `main` | `2026-10-27` | Tooling to inspect Fact Graph applications. |
| `IRS-Public/eitc-assistant` | `3★/1f` | 🟢 PD + CC0 1.0 | `1,369 B` `832ba2061e56` | `main` | `2026-11-04` | A means-tested credit screener built on the graph — the closest existing analogue to an aid screener. |
| `IRS-Public/tax-withholding-estimator` | `90★/14f` | 🟢 PD + CC0 1.0 | `1,369 B` `832ba2061e56` | `main` | `2026-10-22` | Same stack, consumer-facing. |
| `DSACMS/iv-cbv-payroll` | `28★` | 🟢 **CC0-1.0**, full text | `7,048 B` `a2010f343487` | `main` | `2026-11-19` | **Consent-based income verification from payroll data** instead of document upload. Directly the FAFSA/aid verification problem, built by CMS's DSAC. |
| `navapbc/oscer` | `26★` | 🟢 Apache-2.0 | `10,174 B` `0d542e0c8804` | `main` | `2026-11-24` | A state-grade eligibility/engagement-requirement system. The closest thing to a reference implementation of "prove a continuing entitlement". |
| `navapbc/strata` | `58★` | 🟢 Apache-2.0 | `10,173 B` `a6cba85bc92e` | `main` | `2026-01-28` | Self-service delivery tooling used on public-benefit programmes. |
| `laravel/cashier-stripe` | `2,551★` | 🟢 MIT | `1,075 B` `7b4f9149597f` | **`16.x`** | `2026-11-17` | Card capture and subscription glue. Default branch is **version-named**. |
| `recurly/recurly-js` | `644★` | 🟢 MIT | `1,080 B` `6d95e29646b9` | `master` | `2026-11-24` | Browser-side payment tokenisation. |

🟢 **Twelve of the seventeen permissive rows are published by a tax authority, a health-payments agency or a payments foundation. None is published by an education ministry, an education agency or an edtech company.** That is the measurement behind `T91`.

### 🔴 The education-sector money code, named with its grant — all of it copyleft, and one of it barely a grant at all

| Repo | ★/forks | Grant, byte-read | Bytes / sha256₁₂ | Default branch | Consequence for a studio |
|---|---|---|---|---|---|
| `frappe/erpnext` | `41,720★` | 🔴 GPL-3.0, at `license.txt` | `35,149 B` `3972dc9744f6` | **`develop`** | 🔵 **Byte-identical to `p965`'s `pkp/ojs`** — see `966-F5`. Deploy it; do not link to it. |
| `openeducat/openeducat_erp` | `916★` | 🔴 **LGPL-3.0** | `8,241 B` `528f84036800` | **`19.0`** | API said `NOASSERTION`; the bytes say Lesser GPL v3. Odoo-module additions stay separate works. |
| `frappe/education` | `719★` | ⚫ **a 19-byte claim**: `License: GNU GPL V3` | `19 B` `1fcecf395312` | **`develop`** | 🔴 **There is no licence text in the repository.** See `966-F3` shape 1. |
| `getlago/lago` | `10,934★` | 🔴 AGPL-3.0 | `34,523 B` `0d96a4ff68ad` | `main` | Metering and usage billing. AGPL over a network service is the worst case for a hosted student portal. |
| `openfisca/openfisca-core` | `252★` | 🔴 AGPL-3.0 | `34,523 B` `8486a10c4393` | `main` | Rules-as-code engine. Run as a **separate service**, never linked. |
| `openfisca/openfisca-france` | `320★` | 🔴 AGPL-3.0, at **`LICENSE.AGPL.txt`** | `34,520 B` `76a97c878c9c` | `master` | 🔴 **Both the API *and* this base's ladder first reported NO GRANT. Both were wrong** — `966-F4`. |
| `OpenG2P/openg2p-registry` | `9★/42f` | 🔴 LGPL-3.0 | `7,652 B` `e3a994d82e64` | **`develop`** | Beneficiary registry for government-to-person delivery. |
| `OpenG2P/openg2p-program` | `6★/29f` | 🔴 LGPL-3.0 | `7,652 B` `e3a994d82e64` | **`17.0-develop`** | Programme cycles and entitlements. Identical grant bytes to the registry. |
| `OpenSPP/openspp-modules` | `37★/24f` | 🔴 LGPL-3.0 | `7,427 B` `ed4d84ce3547` | **`17.0`** | Social-protection platform on Odoo — the scholarship-as-social-programme shape. |
| `OpenSPP/OpenSPP2` | `7★/12f` | 🔴 LGPL-3.0 | `7,427 B` `ed4d84ce3547` | **`19.0`** | The Odoo 19 line. Identical grant bytes to `openspp-modules`. |
| `openedx/openedx-wordpress-ecommerce` | `25★` | 🔴 **GPL-2.0** (`Version 2, June 1991`) | `18,091 B` `f9c375a1be4a` | `main` | Sell Open edX courses via WooCommerce. 🔴 **This base's own family detector first published it as LGPL — `966-F4`.** |

### 🔴 Dormancy, said plainly rather than shelved quietly

`apache/fineract-credit-scorecard` `pushed 2024-07-17` (~28 months) and `edbonneville/overseas-slc-thresholds` `pushed 2025-08-13` (~15 months) are the two idle rows above.

⚠️ **Instrument limitation declared, because it changes what the dates above can prove:** `p965`'s Defect-2 check — default-branch **HEAD commit date** against `pushed_at`, which caught `scieloorg/opac`'s 14.7-month divergence — **could not be run this pass.** The `repos/{owner}/{repo}` and `repos/…/commits` endpoints return *"GitHub access to this repository is not enabled for this session"* for every repository outside this session's authorised set, which is every repository on this shelf. **So every date in this section is `pushed_at` from `search/repositories` only, and `pushed_at` is an upper bound on freshness, not a measurement of it.** A successor with repo-scoped access should re-run the divergence check over these 32 rows before trusting any of them as current.

## The teacher-employment lifecycle — the same publisher `p942` found, a layer it did not reach. Added `p975`

🔵 **Credit where it is due, because this is a confirmation and not a discovery.** `T84` (`p942`) established that *"the permissive education supply is in the state, not in the platforms"*, and `repos/foundations.md` already shelves five `DFE-Digital` repositories plus Oak National Academy. **What `p942` shelved was the admissions, entitlement and establishment-data layer.** This pass measures the same publisher's **teacher-employment** layer — registration, licensure, induction, CPD, vacancies and the statutory teaching record — which no live file mentioned.

🟢 **The estate is far larger than the seven rows this base held.** `user:DFE-Digital` → **834 repositories**, licence histogram **516 MIT**, 306 no-API-licence, 9 `NOASSERTION`, 1 GPL-3.0, 1 Apache-2.0, 1 0BSD. 🔴 **Read the same caveat `p942` wrote, because it still applies:** these are **7–37★** service repositories, not platforms and not communities. Their value is that they are *production, nationally deployed* public-sector systems under **MIT**, so a studio may copy, modify and relicense them. Placed **EMEA (United Kingdom)**.

⚠️ **Every byte below was measured by streaming to a file, never through shell command substitution** — see `T94`, which isolates the mechanism behind this base's long-running "−1 B signature" and vindicates `p966`'s and `p942`'s published figures.

| Repo | Licence (byte-read) | Branch · path | Bytes · `sha256₁₂` | Role in the teacher's employment life |
|---|---|---|---|---|
| https://github.com/DFE-Digital/teaching-record-system | 🟢 **MIT** — *"Copyright (c) 2021 Department for Education - Digital"* | `main` · `LICENSE` | 1,091 · `d2fd3c4e1918` | **The statutory teaching record for England** — the national register behind QTS, induction and prior-service checks. `8★`, pushed **`2026-11-29`**, the day of this pass. 🟢 The single most reusable artefact in the plane: a working government teacher registry under MIT |
| https://github.com/DFE-Digital/apply-for-qualified-teacher-status | 🟢 **MIT** — *"Copyright (c) 2022 Crown Copyright (Department for Education)"* | `main` · `LICENSE` | 1,099 · `494f4e762401` | **Licensure.** Assessment of overseas and domestic applicants for Qualified Teacher Status. `7★`, pushed `2026-11-27` |
| https://github.com/DFE-Digital/register-trainee-teachers | 🟢 **MIT** — *"Copyright (c) 2018 Department for Education - Digital"* | `main` · `LICENCE` | 1,091 · `af7b3fcaafcb` | The trainee-teacher register — the pipeline feeding the record above. `12★`, pushed `2026-11-27` |
| https://github.com/DFE-Digital/early-careers-framework | 🟢 **MIT** (same notice) | `main` · `LICENCE` | 1,091 · `af7b3fcaafcb` | **Statutory induction** for early-career teachers: mentors, providers, programme tracking. `9★`, pushed `2026-05-15` — ⚠️ the one idle row here, ~6 months |
| https://github.com/DFE-Digital/npq-registration | 🟢 **MIT** (same notice) | `main` · `LICENCE` | 1,091 · `af7b3fcaafcb` | **CPD at national scale** — National Professional Qualification registration and funding eligibility. `8★`, pushed `2026-11-27`. 🟢 The only open implementation of a *funded teacher-CPD entitlement* this base has located |
| https://github.com/DFE-Digital/teaching-vacancies | 🟢 **MIT** — *"Copyright (c) 2018 Department for Education - Digital"* | `main` · `LICENSE` | 1,092 · `c561ea849ed6` | England's **national teaching-vacancies service** — the labour-market side. `27★`, pushed `2026-11-28` |
| https://github.com/DFE-Digital/get-into-teaching-app | 🟢 **MIT** (same notice) | `master` · `LICENCE` | 1,091 · `af7b3fcaafcb` | Recruitment funnel and candidate nurture. `25★`, pushed `2026-11-27`. 🔵 Note the `master` default branch |
| https://github.com/DFE-Digital/publish-teacher-training | 🟢 **MIT** (same notice) | `main` · `LICENSE` | 1,091 · `af7b3fcaafcb` | Provider-side publication of training courses. `12★`, pushed `2026-11-27` |
| https://github.com/DFE-Digital/dfe-analytics | 🟢 **MIT** — *"Copyright 2022 **Duncan Brown**"* | `main` · **`MIT-LICENSE`** | 1,052 · `3f9964f228bc` | The Rails event-analytics gem the services above emit through. `12★`, pushed `2026-11-26`. 🔴 **Two anomalies in one row — see `T95`:** the grant is at **`MIT-LICENSE`**, which the `LICEN[CS]E*` prefix glob `p966` prescribed **cannot match**; and the copyright holder is **an individual, not the Crown**, unlike every other row in this department |

### 🟢 Three cross-pass byte-level reproductions, which is what makes the two corrections below trustworthy

| Artefact | This pass | Previously published | Verdict |
|---|---|---|---|
| `DFE-Digital/apply-for-teacher-training` `LICENCE` | 1,094 · `1018ba112e86` | `p942`: 1,094 · `1018ba112e86` | 🟢 **Exact** |
| `DFE-Digital/claim-additional-payments-for-teaching` `LICENCE` | 1,099 · `7d38b1b17881` | `p942`: 1,099 · `7d38b1b17881` | 🟢 **Exact** |
| `DFE-Digital/teacher-training-entitlement` `LICENCE` | 1,091 · `af7b3fcaafcb` | `p942`: 1,091 · `af7b3fcaafcb` | 🟢 **Exact** |
| `apache/fineract` `LICENSE_SOURCE` | 12,315 · `7e3b13f42d05` | `p966`: 12,315 · `7e3b13f42d05` | 🟢 **Exact** |
| `openfisca/openfisca-france` `LICENSE.AGPL.txt` | 34,520 · `76a97c878c9c` | `p966`: 34,520 · `76a97c878c9c` | 🟢 **Exact** |
| `UniTime/unitime` `LICENSE` | 11,357 · `58d1e17ffe51` | `p966`: `killbill` Apache-2.0, 11,357 · `58d1e17ffe51` | 🟢 **Byte-identical across publishers and passes** |
| `OpenG2P/openg2p-program` `LICENSE` | 7,652 · `e3a994d82e64` | `p966`: 7,652 (hash not published) | 🟢 Length reproduced; **and byte-identical to `iHRIS/iHRIS`** — see below |

🔵 **`p942`'s and `p966`'s numbers are correct.** This matters because for two hours of this pass my own harness disagreed with both by exactly −1 B on every file; the cause was mine, is now isolated, and is written up as `T94`.

### 🔴 Three grant-filename spellings inside one organisation — which refines `p942`'s finding rather than repeating it

`p942` established that **`LICENCE` is a jurisdictional cluster, not a typo.** This pass measures something narrower and more awkward: **within the single UK publisher `DFE-Digital`, eleven repositories use three different names** — `LICENSE` (×4: teaching-record-system, apply-for-qualified-teacher-status, teaching-vacancies, publish-teacher-training), `LICENCE` (×6), and **`MIT-LICENSE`** (×1). 🟢 **So the spelling is not predictable from the jurisdiction either.** It is per-repository, inside one department, and the only safe procedure is to stop predicting it (`T95`).

### 🟢 `T89` at its tightest: one publisher, one licence, length collisions with different bytes

- **MIT at `1,091 B` with two different hashes:** `af7b3fcaafcb` (six repositories — `register-trainee-teachers`, `npq-registration`, `early-careers-framework`, `get-into-teaching-app`, `publish-teacher-training`, and `p942`'s `teacher-training-entitlement` — byte-identical) **versus** `d2fd3c4e1918` (`teaching-record-system`).
- **MIT at `1,099 B` with two different hashes:** `494f4e762401` and `7d38b1b17881`.
- The only textual difference is the copyright line. 🔴 **A length-or-hash allowlist keyed on "the DfE MIT licence" would therefore reject four of this department's own repositories.** `T89` needs no amendment; this is the cleanest demonstration of it the base has.

## The staff system of record — uniformly copyleft, measured `p975`

🔴 **Every HR system of record in this plane is copyleft, without exception.** This is the mirror image of the deployment and credential layers below it, and it is the same split `T91` found in the money plane — with a different cast.

| Repo | Licence (byte-read) | Branch · path | Bytes · `sha256₁₂` | Role · state |
|---|---|---|---|---|
| https://github.com/frappe/hrms | 🔴 **GPL-3.0** | `develop` · `license.txt` | 34,916 · `f333043685c8` | Frappe HR — HR, leave, attendance, **payroll**. `9,134★`, pushed `2026-11-29`. 🟢 **Note the contrast with its own sibling:** `p966` found `frappe/education` serving a **19-byte claim** (`license.txt`, *"License: GNU GPL V3"*). The same publisher serves the full canonical text here. **Grant quality varies per repository even within one vendor** |
| https://github.com/horilla/horilla-hr | 🔴 **LGPL-2.1** | `2.0` · `LICENSE` | 26,526 · `20c17d8b8c48` | Horilla HR — recruitment, onboarding, appraisal, payroll. `1,531★`, pushed `2026-11-28`. 🔴 **Renamed: `horilla-opensource/horilla` → `horilla/horilla-hr`** — see `T98`. Default branch is **`2.0`**, neither `main` nor `master` |
| https://github.com/orangehrm/orangehrm | 🔴 **GPL-3.0** | `main` · `LICENSE` | 35,823 · `230184f60bae` | OrangeHRM — the longest-standing open HRIS. `1,164★`, pushed `2026-11-20` |
| https://github.com/iHRIS/iHRIS | 🔴 **LGPL-3.0** | `master` · `LICENSE` | 7,652 · `e3a994d82e64` | iHRIS — the reference **public-sector workforce registry**, built for health ministries and the closest existing analogue to a national teacher registry outside the UK. `41★`, pushed `2026-11-16`. 🟢 **Byte-identical LGPL-3.0 to `OpenG2P/openg2p-program`** — a health-workforce NGO and a govtech payments publisher shipping the same bytes |

🔵 **GPL-3.0 now observed at four lengths across this base:** 34,916 (`frappe/hrms`), 35,140 (`LearningLocker`), 35,149 (`p966`: `frappe/erpnext` = `pkp/ojs`), 35,823 (`orangehrm`) — four lengths, four hashes.

## Teacher deployment, CPD evidence and portable credentials — where the permissive code actually is. Added `p975`

🟢 **The commercially usable layer of the teacher-workforce plane is not the HR system — it is the solver, the evidence ledger and the credential.** All five rows are Apache-2.0 or MIT.

| Repo | Licence (byte-read) | Branch · path | Bytes · `sha256₁₂` | Role |
|---|---|---|---|---|
| https://github.com/TimefoldAI/timefold-solver | 🟢 **Apache-2.0** | `main` · `LICENSE.txt` | 11,358 · `cfc7749b96f6` | Constraint solver with first-party **employee-rostering and school-timetabling** quickstarts. `1,886★`, pushed `2026-11-28`. The OptaPlanner successor; **the engine for teacher deployment, cover and timetable repair** |
| https://github.com/UniTime/unitime | 🟢 **Apache-2.0** | `master` · `LICENSE` | 11,357 · `58d1e17ffe51` | UniTime — university course timetabling **including instructor assignment**, in production at real universities. `365★`, pushed `2026-11-24`. Ships `NOTICE` 22,526 · `20e02f144d65`, *"Copyright 2015, The Apereo Foundation"* — 🟢 **an Apereo project that is Apache-2.0, unlike the Apereo-adjacent copyleft this base holds elsewhere** |
| https://github.com/yetanalytics/lrsql | 🟢 **Apache-2.0** | `main` · `LICENSE` | 11,357 · `c71d239df917` | SQL LRS — an **xAPI Learning Record Store**. `144★`, pushed `2026-11-14`. The CPD evidence ledger: every teacher training interaction as a statement you can audit. 🔵 `11,357 B` **with a different hash from UniTime's** — `T89` again |
| https://github.com/digitalcredentials/learner-credential-wallet | 🟢 **MIT** — *"Copyright (c) 2021-2026 Digital Credentials Consortium"* | `main` · `LICENSE` | 1,092 · `1032f65dd2f6` | DCC wallet for W3C Verifiable Credentials. `91★`, pushed `2026-10-15`. **A teacher's licensure and CPD record, portable between employers and jurisdictions** |
| https://github.com/1EdTech/openbadges-validator-core | 🟢 **Apache-2.0** | `develop` · `LICENSE` | 13,185 · `ba1f153bdba3` | Open Badges validation from the standards body. `61★`, pushed `2025-11-04` — ⚠️ **~13 months idle**, stated rather than shelved quietly. 🔵 Apache-2.0 at a length this base has not seen: **13,185 B** |

🔵 **Apache-2.0 is now observed at ten distinct lengths** across `p966` and `p975`: 10,172 · 10,173 · 10,174 · 11,311 · 11,357 (×2 hashes) · 11,358 · 11,408 · 12,315 · 13,185 · 15,984 — including a three-way ±1 B cluster at 10,172/10,173/10,174.

## The education record spine, by region — permissive outside the UK too. Added `p975`

| Repo | Licence (byte-read) | Branch · path | Bytes · `sha256₁₂` | Region · role |
|---|---|---|---|---|
| https://github.com/Ed-Fi-Alliance-OSS/Ed-Fi-ODS | 🟢 **Apache-2.0** | `main` · `LICENSE.txt` | 10,172 · `59899c6091b5` | **North America.** The Ed-Fi operational data store. `28★`, pushed `2026-11-27`. 🟢 **Its data standard has a first-class `Staff` domain** — `StaffEducationOrganizationAssignmentAssociation` — so the teacher-as-employee record is modelled here even though no ministry service implements it |
| https://github.com/Ed-Fi-Alliance-OSS/Ed-Fi-Data-Standard | 🟢 **Apache-2.0** | `v6.2.0` · `LICENSE` | 10,173 · `a6cba85bc92e` | **North America.** `47★`, pushed `2026-11-25`. 🔴 **Default branch is `v6.2.0`** — a version tag as the default branch, a shape this base has not recorded before; a `main`-assuming probe reports it dead |
| https://github.com/OpenEMIS/core | 🔴 **GPL-2.0** | `master` · `LICENSE` | 15,518 · `b6f03c6715ee` | **Global (UNESCO-backed).** OpenEMIS Core — the ministry EMIS deployed across dozens of education systems, holding institution, student **and teacher** records. `24★`, pushed `2026-11-26`. 🔴 **Renamed from `OpenEMIS/openemis-core`, and that rename nearly cost this pass a false verdict — see `T98`.** Copyleft, so it is an integration target, never a substrate |
| https://github.com/dhis2/dhis2-core | 🟢 **BSD-3-Clause** — *"Copyright (c) 2004-2025, University of Oslo"* | `master` · `LICENSE` | 1,517 · `4fc00af93f1b` | **Global.** `362★`, pushed `2026-11-28`. The most permissive national-scale aggregate-reporting platform in existence, used for education indicators in several ministries |
| https://github.com/Sunbird-Ed/SunbirdEd-portal | 🟢 **MIT** — *"Copyright (c) 2018 Project Sunbird"* | `master` · `LICENSE` | 1,072 · `7dde06716f25` | **APAC (India).** `41★`, pushed `2026-02-21` — ⚠️ ~9 months idle at this slug. The portal behind DIKSHA, **India's national teacher-training platform**. 🟢 The org estate is live and permissive: `user:Sunbird-Ed` **58 repos**, `user:project-sunbird` **77 repos**, MIT-dominant |
| https://github.com/european-commission-empl/European-Learning-Model | 🟡 **EUPL-1.2** | `master` · **`license`** | 13,865 · `6e5399ad2f45` | **EMEA.** The EU's learning/credential data model — the schema behind Europass digital credentials. `54★`, pushed `2024-02-14` — ⚠️ **~21 months idle.** 🔴 **Two instrument traps in one repository, see `T95`:** the grant is at all-lowercase **`license`** with no extension, and a **badge image** named `licence-EUPL 1.2-brightgreen.svg` sits beside it, which any filename-matching detector will happily report as the grant |

### 🔴 Dead and unreachable addresses, documented so nobody shelves them later by description

| Address | Channel result | Verdict |
|---|---|---|
| `concentricsky/badgr-server` | `git ls-remote` → **credential prompt** | ⚫ Badgr's historical home. Absent or private at this slug. The reference Open Badges *server* has no public address this pass could find |
| `1EdTech/badgr-server` | `git ls-remote` → **credential prompt** | ⚫ The obvious successor slug is also not public |
| `OpenEMIS/openemis-classroom` | `git ls-remote` → **credential prompt** | ⚫ Not public |
| `user:USDepartmentofEducation`, `user:usedgov` | `search/repositories` → **HTTP 422** | ⚫ **No US federal education code estate was located** — see `intel/market.md`, North America |
| `user:MinEducacionCO`, `user:SEP-mx`, `user:mineduc-cl`, `user:educar-ar`, `user:inep-gov-br` | `search/repositories` → **HTTP 422** each | ⚫ **No LATAM education-ministry estate was located.** The queries are recorded in `intel/market.md`, LATAM, so the next pass does not re-buy them |

⚠️ **`T98` applies to every 422 above: the `user:`/`repo:` qualifier returns one message for three different states** — renamed, absent, and not-permitted. A 422 is therefore **"not found at this handle"**, never "does not exist".

### ⚠️ Instrument limitation carried forward from `p966`, unchanged

The `repos/{owner}/{repo}` endpoint still returns *"GitHub access to this repository is not enabled for this session"* for every repository outside this session's authorised set, so `p965`'s HEAD-commit-date-versus-`pushed_at` divergence check **could not be run this pass either**. 🟢 **Every date in this file's new sections is `pushed_at` from `search/repositories`, which is an upper bound on freshness.** 🔵 **But the default branch and the root tree listing above were taken from `git ls-remote` and `git ls-tree`, which are authoritative and need no API permission** — that is a strict improvement over `p966`, which had to guess filenames.

## The assignment mechanism — the deliverable shelf, added `p978`

🔵 **Plane:** ranked preferences + priorities + tie-break → seats. All licences below are **byte-reads of the file** in `main` and `master`, never the API `license` field; ★ and `pushed` from `search/repositories` inside `2026-11-30T11:38Z`–`12:12Z`.

### 🟢 Deliverable — nine MIT grants
| Repo | Licence (file-read) | ★ | Pushed | Role on the plane |
|---|---|---|---|---|
| [daffidwilde/matching](https://github.com/daffidwilde/matching) | **MIT** (1,078 B `main/LICENSE`) | 169 | 2025-10-03 | **Start here.** Four matching games incl. stable-marriage and hospital-resident (the many-to-one shape school assignment needs). JOSS `10.21105/joss.02169`, 45 forks, most-adopted on the plane |
| [maxkapur/DeferredAcceptance.jl](https://github.com/maxkapur/DeferredAcceptance.jl) | **MIT by body, no title line** (1,052 B `main/LICENSE.txt`) | 4 | 2021-06-28 | Most theoretically complete: discrete **and nonatomic** DA, TTC, **several tie-breaking methods**, GLPK/Cbc. Julia |
| [Tekdirfan/Matching-Algorithms](https://github.com/Tekdirfan/Matching-Algorithms) | **MIT** (1,069 B `main/LICENSE`) | 1 | 2024-10-01 | **The comparison harness.** Only permissive repo holding **DA + the Boston mechanism + TTC + LP** in one tree — the one artefact that can show an authority what changing mechanism would do |
| [kyosek/deferred_acceptance_school_choice](https://github.com/kyosek/deferred_acceptance_school_choice) | **MIT** (1,071 B `master/LICENSE`) | 12 | 2022-08-04 | Student-proposing DA **with random tie-break lotteries** — the only permissive repo modelling the lottery explicitly, which is the layer Chile's 2026 reform changed |
| [garrrychan/matching](https://github.com/garrrychan/matching) | **MIT** (1,067 B `master/LICENSE`) | 25 | 2020-06-11 | DA; stale 6 years |
| [Iciclez/matching-theory](https://github.com/Iciclez/matching-theory) | **MIT** (1,064 B `main/LICENSE`) | 5 | 2024-09-23 | DA + TTC |
| [MohammadYasinKarbasian/Top-Trading-Cycle](https://github.com/MohammadYasinKarbasian/Top-Trading-Cycle) | **MIT** (1,081 B `main/LICENSE`) | 2 | 2023-09-20 | TTC only |
| [sirodoht/deferred-acceptance-algorithm](https://github.com/sirodoht/deferred-acceptance-algorithm) | **MIT** (1,060 B `main/LICENSE`) | 0 | 2023-11-02 | Teaching implementation + notebook |
| [dimitriosdalagiorgos/Daily-DA](https://github.com/dimitriosdalagiorgos/Daily-DA) | **MIT** (1,186 B `main/LICENSE`) | 0 | **2026-11-20** | Freshest on the plane; bare DA |

🟡 **The shape matters more than the rows: nine permissive grants whose stars sum to 218**, six not pushed in over a year, two at zero. **A teaching shelf, not a production shelf.** The `p975` teacher-plane finding reproduces exactly — *the layer that is legally buildable is the layer nobody has built on.*

### 🔴 Not deliverable — and this is where the real engineering sits
| Repo | Licence (file-read) | API field | ★ | Pushed | Why refused |
|---|---|---|---|---|---|
| [TetherEducation/SchoolChoice_da](https://github.com/TetherEducation/SchoolChoice_da) | **CC BY-NC-SA 4.0** (14,989 B `main/LICENSE.md`, `sha256₁₂ 11136ec5f341`) | `NOASSERTION` | 4 | 2023-01-30 | 🔴🔴 **NonCommercial** — unusable in any paid engagement, under any architecture. The only package here built by an organisation that actually runs school assignment, with a real input contract and `run_algorithm.py`. Also **ShareAlike**, and a **CC licence on software**, which Creative Commons itself advises against |
| [igarizio/py-school-match](https://github.com/igarizio/py-school-match) | **GPL-3.0** (35,149 B `master/LICENSE`) | `GPL-3.0` | 6 | 2019-02-04 | Copyleft. The **only peer-reviewed purpose-built** school-assignment package (JOSS `10.21105/joss.01111`), DA variants + TTC. 🟡 Its **PyPI metadata declares the grant as `"GLP v3"`** — a misspelling, resolved against the file |
| [thiloklein/matchingMarkets](https://github.com/thiloklein/matchingMarkets) | **GPL (≥ 2)** — declared in **`DESCRIPTION`**; there is no `LICENSE` file | `NOASSERTION` | 41 | 2019-12-15 | Copyleft. R, *"Analysis of Stable Matchings"* v1.0-2, 9 forks. 🔵 An R package's grant lives in `DESCRIPTION` — a `LICENSE`-path probe returns a false nil on every CRAN-shaped repository |
| [szhangbi/school-choice-python](https://github.com/szhangbi/school-choice-python) | **GPL** (18,047 B `master/LICENSE`) | *invisible — fork* | — | — | Copyleft. `DASolver` for many-seat schools **+ an Immediate-Acceptance (Boston) solver**. 🔴 Returns an **empty** `search/repositories` result for its own `repo:` qualifier because the index excludes forks |
| [lwcarani/matching-algorithms](https://github.com/lwcarani/matching-algorithms) | **none** (10 paths) | `NOASSERTION` | 6 | 2025-02-28 | No grant. Gale-Shapley + TTC, actively maintained |
| [pickoffwhite/San-Francisco-Kindergarten-Lottery](https://github.com/pickoffwhite/San-Francisco-Kindergarten-Lottery) | **none** (10 paths) | `NOASSERTION` | 11 | 2018-01-10 | No grant. A real district lottery, modelled |
| [18rberry/Operationalizing-Equity-Tiebreaker-in-SF](https://github.com/18rberry/Operationalizing-Equity-Tiebreaker-in-SF) | **none** (10 paths) | `NOASSERTION` | 1 | 2021-08-28 | No grant. SFUSD equity **tie-breaker** design — the layer Chile's 2026 reform actually changed |

🔵 **The buy-vs-build verdict for this plane, stated plainly.** The permissive shelf gives you *algorithms*. It gives you no input contract, no priority engine, no audit trail, no appeals path and no operational tooling — and the four artefacts that have any of those are CC-NC, GPL, GPL and GPL. **An assignment engagement is therefore a build on top of `daffidwilde/matching` + `Tekdirfan/Matching-Algorithms`, not an adoption of anything**, and the IDB's *Centralized Student Assignment Systems: Implementation Guide* (`978-V2`) is the requirements document to build against.

---

## `p979` — The school-meal substrate: five layers, and the state's production system is the one you cannot use

⏱️ **Measurement window `2026-11-30T18:41Z` – `2026-11-30T18:51Z`.** Grant files located by **blobless clone + `git ls-tree -r` restricted to `blob` entries**, filtered to `(licen[cs]e|copying|notice)`, images excluded — then **restricted to repository root** (see T104: without that restriction a vendored jQuery licence is read as the project's own). Bytes streamed with `curl -o`, never `$( )`.

### Layer 1 — Entitlement and eligibility: the policy engine
🔴 **The headline, and it reverses `p942`/`p975`'s "the permissive supply is in the state" for this plane.** The UK Department for Education publishes **four** eligibility services. The **prototype** is MIT. The **three live services** — including the engine behind England's September 2026 free-school-meals expansion — carry **no grant at all**.

| Repo | Grant (root) | Licence · bytes · `sha256` | ★ | Pushed | History | Note |
|---|---|---|---|---|---|---|
| [DFE-Digital/check-your-eligibility-prototype](https://github.com/DFE-Digital/check-your-eligibility-prototype) | `main/LICENCE.txt` | 🟢 **MIT** · 1,105 B · `6dc768320ae8` | 3 | 2026-11-30 | — | *"Copyright (C) 2014 Crown…"* — the **throwaway** is the only licensed one |
| [DFE-Digital/eligibility-checking-engine](https://github.com/DFE-Digital/eligibility-checking-engine) | **none anywhere in tree** | 🔴 **ungranted** | 5 | 2026-11-30 | **2,422 commits / 30 authors**, 2024-02-06 → 2026-11-26 | The Eligibility Checking Service engine. Readable, auditable, **not deliverable** |
| [DFE-Digital/check-free-school-meals-eligibility-parent](https://github.com/DFE-Digital/check-free-school-meals-eligibility-parent) | **none at root** (3 vendored) | 🔴 **ungranted** | 3 | 2026-11-27 | — | The only licence files are `wwwroot/lib/jquery*/LICENSE` — jQuery's MIT, not the Crown's |
| [DFE-Digital/check-childcare-eligibility-admin](https://github.com/DFE-Digital/check-childcare-eligibility-admin) | **none at root** (3 vendored) | 🔴 **ungranted** | 2 | 2026-11-30 | — | Same three vendored jQuery grants; the childcare-entitlement admin side |
| [opensandiego/mealscount-backend](https://github.com/opensandiego/mealscount-backend) | `main/LICENSE` | 🟢 **MIT** · 1,099 B · `055bc6af65c1` | 14 | 2025-09-26 | — | Optimises **CEP** (Community Eligibility Provision) school grouping for maximum reimbursement. 🟡 Its MIT copyright line reads *"Copyright (c) 2010-2018 Google, Inc"* — a copied grant whose holder is not the author |
| [presidential-innovation-fellows/school-meals](https://github.com/presidential-innovation-fellows/school-meals) | `master/LICENSE.md` | 🟢 **MIT** · 4,778 B · `c6d0c6c99ddb` | 5 | 2016-12-05 | — | The US federal free/reduced-price application prototype. Unmaintained, but the **only** openly licensed implementation of the US application form |
| [lcgodoy/CACFP-participation](https://github.com/lcgodoy/CACFP-participation) | `main/LICENSE.md` | 🟢 **MIT** · 1,079 B · `38944cb27c4b` | 0 | 2023-06-27 | — | Statistical model of **CACFP** (Child and Adult Care Food Program) participation — the academic layer on US child-nutrition uptake |

### Layer 2 — Nutrient reference tables: what "compliant" is measured against
🟡 **The data licences and the code licences diverge here, exactly as this base's fact 1 warns for content assets.**

| Repo | Grant (root) | Licence · bytes · `sha256` | ★ | Pushed | Note |
|---|---|---|---|---|---|
| [openfoodfacts/openfoodfacts-server](https://github.com/openfoodfacts/openfoodfacts-server) | `main/LICENSE` | 🔴 **AGPL-3.0** · 34,523 B · `0d96a4ff68ad` | 1,220 | 2026-11-30 | The server. Integrate over its API; do not embed. The **product data is ODbL**, which share-alikes derived databases |
| [openfoodfacts/smooth-app](https://github.com/openfoodfacts/smooth-app) | `develop/LICENSE` | 🟢 **Apache-2.0** · 11,357 B · `c71d239df917` | 1,467 | 2026-11-30 | The Flutter client is permissive while the server is AGPL — same org, opposite verdicts |
| [plemio/ciqual-mcp](https://github.com/plemio/ciqual-mcp) | `master/LICENSE` | 🟢 **MIT** · 1,069 B · `55400b6aff88` | 9 | 2026-08-07 | ANSES **CIQUAL** (France) behind MCP — the EMEA nutrient oracle |
| [ifct2017/ifct2017.github.io](https://github.com/ifct2017/ifct2017.github.io) | `main/LICENSE` | 🔴 **AGPL-3.0** · 34,523 B · `8486a10c4393` | 12 | 2025-05-25 | **Indian Food Composition Tables 2017** — the APAC nutrient reference. Same byte length as the row above, **different digest** (T106) |
| [mkayeterry/usda-fdc-data](https://github.com/mkayeterry/usda-fdc-data) | `main/LICENSE` | 🟢 **MIT** · 1,070 B · `c372400ee089` | 13 | 2024-12-07 | Cleans and normalises **USDA FoodData Central** — the NA nutrient reference, whose underlying data is US-government public domain |

### Layer 3 — Kitchen, menu and stock: the operational substrate that already exists
| Repo | Grant (root) | Licence · bytes · `sha256` | ★ | Pushed | Why it is on this plane |
|---|---|---|---|---|---|
| [grocy/grocy](https://github.com/grocy/grocy) | `master/LICENSE.md` | 🟢 **MIT** · 1,096 B · `8ed5277fef47` | 9,725 | 2026-11-29 | "ERP beyond your fridge": stock, batches, **expiry**, barcodes, consumption. The highest-starred **permissive** food-operations system in existence and the most under-used asset on this plane |
| [cooklang/cooklang-rs](https://github.com/cooklang/cooklang-rs) | `main/LICENSE` | 🟢 **MIT** · 1,081 B · `f642ae2627c7` | 127 | 2026-11-28 | Recipe-as-code parser. Makes a menu a **structured, diffable, scalable artefact** instead of a PDF |
| [cooklang/cookcli](https://github.com/cooklang/cookcli) | `main/LICENSE` | 🟢 **MIT** · 1,078 B · `af27681b98fd` | 1,457 | 2026-11-30 | CLI + embedded server over Cooklang: scaling, shopping lists |
| [dylanleigh/PriceAndNutritionTrackingSystem](https://github.com/dylanleigh/PriceAndNutritionTrackingSystem) | `master/LICENSE` | 🟢 **Apache-2.0** · 11,357 B · `c71d239df917` | 134 | 2025-09-27 | **PANTS** — the only permissive system that tracks **cost and nutrition together**, which is precisely the school-meal constraint |
| [mealie-recipes/mealie](https://github.com/mealie-recipes/mealie) | `mealie-next/LICENSE` | 🔴 **AGPL-3.0** · 34,523 B · `0d96a4ff68ad` | 14,057 | 2026-11-30 | Recipe manager + meal planner with a REST API. Deploy and integrate (`979-F6` is the MCP bridge); do not embed |
| [OpenLMIS/openlmis-ref-distro](https://github.com/OpenLMIS/openlmis-ref-distro) | `master/LICENSE` | 🔴 **AGPL-3.0** · 34,520 B · `76a97c878c9c` | 74 | 2026-11-30 | Last-mile commodity logistics (requisitions, stock, CCE). Built for health, structurally identical to school-feeding distribution. 🟢 Byte-identical to the AGPL `p966` and `p975` measured on `openfisca-france` — a **third cross-pass reproduction** |
| [wfp/common-identifier-application](https://github.com/wfp/common-identifier-application) | `main/COPYING` | 🔴 **AGPL-3.0** · 34,523 B · `0d96a4ff68ad` | 3 | 2026-11-16 | **World Food Programme**: generates pseudonymous identifiers from beneficiary tables. The one artefact that addresses *child-level entitlement without holding child identity* |
| [farmOS/farmOS](https://github.com/farmOS/farmOS) | `4.x/LICENSE.txt` | 🔴 **GPL-2.0** · 18,092 B · `8177f9751321` | 1,393 | 2026-11-27 | Farm record-keeping — the **smallholder procurement** side that Brazil's PNAE and Africa's HGSF both mandate. GPL-**2**.0, not 3 |

### Layer 4 — Optimisation: the part school feeding is actually made of
🟢 **A compliant least-cost menu is the Stigler diet problem with real constraints. The solvers are permissive, mature and pushed today.**

| Repo | Grant (root) | Licence · bytes · `sha256` | ★ | Pushed | Note |
|---|---|---|---|---|---|
| [ERGO-Code/HiGHS](https://github.com/ERGO-Code/HiGHS) | `master/LICENSE.txt` | 🟢 **MIT** · 1,062 B · `795e6090936b` | 1,960 | 2026-11-30 | The strongest **MIT** LP/MIP solver available. Ships `THIRD_PARTY_NOTICES.md` (2,522 B · `a93082ab82d5`) — read it before shipping |
| [google/or-tools](https://github.com/google/or-tools) | `main/LICENSE` | 🟢 **Apache-2.0** · 12,419 B · `5dc80eb1dfbf` | 14,477 | 2026-11-30 | CP-SAT for routing and kitchen-dispatch scheduling. 🟡 The grant file is **composite**: Apache-2.0 text with an MIT warranty block appended, which is why it is 12,419 B and not the canonical 11,357 |
| [lovasoa/highs-js](https://github.com/lovasoa/highs-js) | `main/LICENSE` | 🟢 **MIT** · 1,090 B · `9f8d8dcf2778` | 94 | 2026-11-20 | HiGHS compiled to WASM — a menu optimiser that runs in a school's browser with no server |
| [misskanyi/BiteTracker-ML](https://github.com/misskanyi/BiteTracker-ML) | `main/LICENSE` | 🟢 **MIT** · 1,069 B · `b9afab8a15bb` | 2 | 2026-11-26 | **Kenya**: random-forest forecast of *how many meals to prepare*, plus programme-team flagging. **50 commits / 3 authors**, 2026-08-06 → 2026-11-26 — a genuinely maintained African school-feeding project, and the only demand-forecast code on this plane in any licence |

### Layer 5 — The regional record spine
| Repo | Grant (root) | Licence · bytes · `sha256` | ★ | Pushed | Region · what it is |
|---|---|---|---|---|---|
| [ifpeopensource/merenda-server](https://github.com/ifpeopensource/merenda-server) | `main/LICENSE` | 🟢 **MIT** · 1,073 B · `5b3966d1ac57` | 3 | 2023-10-02 | **LATAM** (Brazil) — meal-delivery server, IFPE Recife |
| [ifpeopensource/merenda-josueapp](https://github.com/ifpeopensource/merenda-josueapp) | `main/LICENSE` | 🟢 **MIT** · 1,073 B · `5b3966d1ac57` | 4 | 2023-03-12 | **LATAM** (Brazil) — the client. Byte-identical grant to its server, same org |
| [fga-eps-mds/2017.2-MerendaMais](https://github.com/fga-eps-mds/2017.2-MerendaMais) | `master/LICENSE` | 🔴 **GPL-3.0** · 35,141 B · `589ed823e9a8` | 8 | 2018-12-04 | **LATAM** (Brazil) — a **CAE** (school-feeding council) inspection app: the *social-control* layer PNAE mandates. Dead since 2018; the only code anywhere for that layer |
| [pilquito/ComedorEscolar](https://github.com/pilquito/ComedorEscolar) | `main/LICENSE` | 🟢 **MIT** · 1,095 B · `4551a93fd0e6` | 0 | 2025-11-13 | **LATAM** — daily school-dining-hall attendance management, Spanish-language |
| [devkimchi/battle-school-lunch](https://github.com/devkimchi/battle-school-lunch) | `main/LICENSE` | 🟢 **MIT** · 1,067 B · `c82e052b2181` | 2 | 2026-11-20 | **APAC** (Korea) — national 급식 menu retrieval and analysis over **NEIS**. 🔴 Inherits `p975` **T96**: the NEIS key is issued to a member and is non-transferable |
| [Sh031224/school-meals-extension](https://github.com/Sh031224/school-meals-extension) | `master/LICENSE` | 🟢 **MIT** · 1,066 B · `8d00d7117a69` | 11 | 2023-01-06 | **APAC** (Korea) — browser extension surfacing the school lunch menu |
| [justpiple/school-canteen-api](https://github.com/justpiple/school-canteen-api) | `master/LICENSE` | 🟢 **MIT** · 1,077 B · `44fd2d9c7890` | 2 | 2025-05-02 | **APAC** (Indonesia) — school-canteen ordering API. The only permissive canteen back end found in the MBG jurisdiction |

### `979-R6` 🔴 Alive, on-plane, and ungranted — with the map, so nobody re-finds them as discoveries
| Repo | ★ | Pushed | Grant search result | What is lost |
|---|---|---|---|---|
| [thenithinbalaji/PM-Poshan](https://github.com/thenithinbalaji/PM-Poshan) | 8 | 2023-02-05 | zero licence blobs in tree | Automated reporting for India's **PM POSHAN** mid-day-meal scheme |
| [code-for-india/routely-akshaya-patra](https://github.com/code-for-india/routely-akshaya-patra) | 14 | 2014-05-13 | zero licence blobs in tree | Route optimisation for **Akshaya Patra** meal delivery — the dispatch layer, modelled once in 2014 |
| [MODA-NYC/Project_SchoolLunch](https://github.com/MODA-NYC/Project_SchoolLunch) | 5 | 2017-12-01 | zero licence blobs in tree | NYC Mayor's Office of Data Analytics school-lunch work |
| [Slengm4n/SUME](https://github.com/Slengm4n/SUME) | 2 | 2026-11-25 | **no root grant**; 2 vendored (`vendor/composer`, `vendor/phpmailer`) | *Sistema Único de Merenda Escolar* — alive this month, Brazil, and the only licence files belong to Composer and PHPMailer |
| [victoryacon-lab/PAE](https://github.com/victoryacon-lab/PAE) | 0 | 2026-11-03 | zero licence blobs in tree | *Programa de Alimentación Escolar* (Colombia) |

🔵 **The buy-vs-build verdict, stated plainly.** The permissive shelf gives you **solvers, nutrient tables, a kitchen stock system and a recipe format**. It gives you **no entitlement engine, no procurement compliance, no allergen matrix, no kitchen dispatch and no social-control audit trail** — and every artefact that *does* hold one of those is either ungranted (five above, one with 2,422 commits), copyleft (OpenLMIS, farmOS, MerendaMais), or dead. A school-feeding engagement is a **build on a permissive substrate**, not an adoption.

## `p983` — The home-to-school substrate: three layers, and the licences run opposite to where the statutory money is

⏱️ Window `2026-12-01T06:05Z` – `06:49Z`. **Every licence below was read by bytes from `raw.githubusercontent.com`, not taken from the API label** — this pass has three cases where the label and the text disagree (`983-F3`).

### `983-F1` 🟢 Layer 1 — routing, geocoding and fleet telemetry: alive, large, and mostly permissive
| Repo | Licence (byte-read) | Bytes · `sha256` | ★ | Forks | Pushed |
|---|---|---|---|---|---|
| [`google/or-tools`](https://github.com/google/or-tools) | 🟢 **Apache-2.0** | 12,419 B · `5dc80eb1dfbf` | 14,477 | 2,572 | 2026-11-30 |
| [`Project-OSRM/osrm-backend`](https://github.com/Project-OSRM/osrm-backend) | 🟢 **BSD-2-Clause** | 1,297 B · `df207517bc08` (`LICENSE.TXT`) | 8,258 | 3,991 | 2026-11-29 |
| [`traccar/traccar`](https://github.com/traccar/traccar) | 🟢 **Apache-2.0** | 11,358 B · `cfc7749b96f6` | 8,220 | 3,511 | **2026-12-01** |
| [`graphhopper/graphhopper`](https://github.com/graphhopper/graphhopper) | 🟢 **Apache-2.0** | 11,359 B · `600cc67cc4cb` | 6,840 | 1,986 | 2026-11-30 |
| [`valhalla/valhalla`](https://github.com/valhalla/valhalla) | 🟢 **MIT** — *in `COPYING`, not in `LICENSE.md`* | 1,135 B · `8bdb14aebb00` | 6,504 | 1,046 | 2026-11-30 |
| [`gboeing/osmnx`](https://github.com/gboeing/osmnx) | 🟢 **MIT** | 1,109 B · `91d4120f9d95` | 5,914 | 899 | 2026-11-18 |
| [`komoot/photon`](https://github.com/komoot/photon) | 🟢 **Apache-2.0** | 11,357 B · `c71d239df917` | 3,228 | 384 | 2026-11-23 |
| [`VROOM-Project/vroom`](https://github.com/VROOM-Project/vroom) | 🟢 **BSD-2-Clause** | 1,296 B · `60cc4d664a30` | 1,929 | 458 | 2026-11-27 |
| [`TimefoldAI/timefold-solver`](https://github.com/TimefoldAI/timefold-solver) | 🟢 **Apache-2.0** | 11,358 B · `cfc7749b96f6` | 1,888 | 247 | 2026-11-30 |
| [`MobilityData/gtfs-validator`](https://github.com/MobilityData/gtfs-validator) | 🟢 **Apache-2.0** | 11,327 B · `4ca8bf86d222` | 435 | 135 | **2026-12-01** |

🔴 **And the copyleft edge of the same layer — do not embed these:**
| Repo | Licence (byte-read) | Bytes · `sha256` | ★ | Pushed |
|---|---|---|---|---|
| [`osm-search/Nominatim`](https://github.com/osm-search/Nominatim) | 🔴 **GPL-3.0** | 34,674 B · `fb981668c18a` (`COPYING`) | 4,583 | 2026-11-29 |
| [`opentripplanner/OpenTripPlanner`](https://github.com/opentripplanner/OpenTripPlanner) | 🔴 **LGPL** | 2,195 B · `c06d1c949652` | 2,789 | 2026-11-30 |
| [`GIScience/openrouteservice`](https://github.com/GIScience/openrouteservice) | 🔴 **GPL-3.0** | 35,150 B · `6ba8958ca511` | 1,999 | **2026-12-01** |
| [`pgRouting/pgrouting`](https://github.com/pgRouting/pgrouting) | 🔴 **GPL-2.0** | 18,092 B · `8177f9751321` | 1,448 | 2026-11-30 |

**Permissive exit for every copyleft item above:** geocoding `Nominatim` GPL-3 → **`komoot/photon` Apache-2.0**; routing `openrouteservice` GPL-3 / `pgrouting` GPL-2 → **`osrm-backend` BSD-2** or **`valhalla` MIT**; transit graph `OpenTripPlanner` LGPL → **`gtfs-validator` Apache-2.0** for the feed, with the journey solved in `vroom`/`or-tools`. No layer of this substrate forces a copyleft choice.

### `983-F2` 🔴 Layer 2 — the school-bus-specific tier: six repositories, **13 stars between them**
| Repo | Licence (byte-read) | ★ | Pushed |
|---|---|---|---|
| [`NeelBansal22/SBRP`](https://github.com/NeelBansal22/SBRP) | 🟢 MIT · 1,070 B · `7b05a0e88b48` | 6 | 2023-09-10 |
| [`shubhika03/School-Bus-Route-Optimization`](https://github.com/shubhika03/School-Bus-Route-Optimization) | 🔴 **NO GRANT** | 5 | 2023-01-06 |
| [`sebastian-quintero/school-bus-router`](https://github.com/sebastian-quintero/school-bus-router) | 🟢 MIT · 1,075 B · `1920f735b902` | 2 | 2021-02-03 |
| [`jcirni/school-bus-router`](https://github.com/jcirni/school-bus-router) | 🟢 MIT · 1,075 B · `8fb07e0d8f81` | 0 | 2026-10-22 |
| [`NikhilParashar23/RouteCraft`](https://github.com/NikhilParashar23/RouteCraft) | 🔴 **NO GRANT** | 0 | 2026-11-01 |
| [`VinayakTG/SchoolBUS`](https://github.com/VinayakTG/SchoolBUS) | 🔴 **NO GRANT** | 0 | 2025-01-22 |

🔴 **13 stars across the entire school-bus tier, against 1,929 for `vroom` alone and 14,477 for `or-tools`.** Half of the tier is ungranted. `RouteCraft` is the most complete of the six — it wires OSM + OSRM + OR-Tools + scikit-learn behind a Next.js front end — and **it has no licence**, so the most finished artefact on the plane is the one that cannot be used.

🟡 **A same-size, different-hash pair inside the MIT family:** `jcirni/school-bus-router` and `sebastian-quintero/school-bus-router` are **both 1,075 B** and hash differently (`8fb07e0d8f81` vs `1920f735b902`) — the bytes differ only in the holder line and year (`2026` vs `Copyright (c) 2021 Sebastian Quintero`). Byte length is not an identity for a grant; only the hash plus the holder line is.

### `983-F3` 🔴 `NOASSERTION` carried three different answers in one window — the label is not data
| Repo | API label | What the bytes say | Where the text actually is |
|---|---|---|---|
| `valhalla/valhalla` | `NOASSERTION` | 🟢 **MIT**, 1,135 B | `LICENSE.md` is **44 bytes** and is a pointer: `For license information see [here](COPYING)` |
| `opentripplanner/OpenTripPlanner` | `NOASSERTION` | 🔴 **LGPL**, 2,195 B | `LICENSE`, root |
| `openeducat/openeducat_erp` | `NOASSERTION` | 🔴 **LGPL-3**, 8,241 B | `LICENSE`, root — **but it delegates to a `COPYRIGHT` file that 404s** |

🔴 **A new form of the licence gate, and it is the *delegating root file*.** Previous forms failed because the text was absent, abbreviated, metadata-only, outside the root, bundled three-to-a-file, body-damaged, or an unfilled template with no named holder. These two fail differently: the root file **is** present, **is** correctly named, and contains a **cross-reference instead of a grant**. The distinction that matters is whether the target resolves — `valhalla`'s does (`COPYING`, MIT, clean), `openeducat`'s does not (`COPYRIGHT`, **404**). A root-only check scores both the same, and scores both wrong.

🟡 **Two instrument defects found in this pass's own probe, recorded so they are not rediscovered.** (1) `raw.githubusercontent.com` is **case-sensitive**: `osrm-backend` reads as "no licence at root" against `LICENSE.txt` and resolves instantly against `LICENSE.TXT`. The five-name probe must carry case variants. (2) `grep -o -i 'mit'` on a licence body returns hits from **`permit`** and **`transmit`** — `openeducat`'s LGPL text scored 3 "MIT" that way. Licence family must be matched on a title line, never on a bare substring.

🟡 **Apache-2.0 cross-check, five labels and three hashes:** `photon` **11,357 B** (`c71d239df917`) is the canonical control this base has used since `p761`; `traccar` and `timefold-solver` are **byte-identical to each other** at 11,358 B (`cfc7749b96f6`); `graphhopper` 11,359 B; `gtfs-validator` 11,327 B; `betagouv/tous-a-bord-data` 11,324 B; `or-tools` 12,419 B (bundles additional terms). Equal label, unequal bytes — so the byte count alone never identifies the family either.

## The attendance duty: registers, denominators and the one mandated platform — added `p987` (pase 20)

🔵 **`p987` (2026-12-01) — the plane is *school attendance as a legal duty*, and the honest finding is that this shelf already held the substrate.** An anchor census run **before** searching, over the 294,519-line live corpus, found the register/SIS layer is **not** virgin: `Ed-Fi` **972**, `OpenSIS` **535**, `Fedena` **390**, `Gibbon` **271**, `attendance` **180**. What was virgin is the **duty**: `chronic absen` 0, `children missing education` 0, `elective home education` 0, `penalty notice` 0, `Children Not in School` 0, `attendance code` 0, `daily attendance` 0, `Busca Ativa` 0, `Sistema Presença` 0, `Bolsa Família` 0, `不登校` 0, `school refusal` 0, `evasão escolar` 0. **Two new repositories enter this shelf. The other five rows are reproductions, labelled as such.**

### `987-F1` 🟢 New to this shelf: Brazil's mandated out-of-school-children platform — open source, and frozen since 2018

**Busca Ativa Escolar** is the methodology of **UNICEF + Undime** (with Congemas and Conasems); the code was written by **Instituto TIM** and published as free software. Adherence is a **mandatory Systemic Result of the Selo UNICEF**, so this is a live obligation for participating municipalities.

| Repo | Licence (byte-read) | Branch · path | Bytes · `sha256₁₂` | Role |
|---|---|---|---|---|
| https://github.com/institutotim/busca-ativa-escolar-web | **AGPL-3.0** | `master` · `LICENSE` | 34,520 · `76a97c878c9c` | Web panel for identifying, recording and following up children out of school or at risk of dropping out. **1★, 4 forks, last pushed `2018-03-09`** |
| https://github.com/institutotim/busca-ativa-escolar-mobile | **AGPL-3.0** | `master` · `LICENSE` | 31,731 · `207326f9daf5` | The field app — the half that collects the case in the street. **1★, last pushed `2018-03-09`** |

🔴 **The duty is live and its published code is eight years and nine months stale.** This is the inverse of the `pase 19` shape, where the obligation had *no* implementation: here the obligation has an implementation, licensed and complete, that nobody has pushed to since March 2018 while the hosted platform went on being mandatory. **A studio must assume the live platform and the published source have diverged**, and must not quote the repository as the integration surface without checking it against the running API.

🔵 **A licence-reproducibility finding inside one programme, and the grant does *not* move.** `-web`'s AGPL-3.0 is **byte-identical to this base's existing AGPL-3.0 control** (34,520 · `76a97c878c9c`, **24 prior sightings** in this corpus). `-mobile`'s is **31,731 · `207326f9daf5`, 0 prior sightings anywhere in the corpus** — because it **ends at `END OF TERMS AND CONDITIONS` and omits the *"How to Apply These Terms to Your New Programs"* appendix entirely**, with paragraphs reflowed to **203 lines against `-web`'s 661** (not a CRLF artefact: **0** carriage returns in both). 🟢 **The omitted appendix is instructional boilerplate, not a grant term, so both components are AGPL-3.0 and the verdict is unchanged** — what differs is reproducibility. First **same-programme, same-organisation** licence drift this fleet has recorded; prior passes found byte-identical pairs *across continents* and same-label/different-byte pairs *across unrelated projects*.

### `987-F2` 🔵 Reproduced, not discovered: the two US education data standards — and Ed-Fi publishes its own grant at two lengths

Both were already on this shelf (`Ed-Fi-Data-Standard` 28 prior mentions, `Ed-Fi-ODS` 42, `CEDS-Elements` 2). They are re-measured here because **this is the only tier on the plane where the attendance *elements* exist as a licensed, implementable schema**, and because the measurement produced something new.

| Repo | Licence (byte-read) | Branch · path | Bytes · `sha256₁₂` | ★ · last push |
|---|---|---|---|---|
| https://github.com/Ed-Fi-Alliance-OSS/Ed-Fi-Data-Standard | **Apache-2.0** | `main` · `LICENSE` | 10,173 · `a6cba85bc92e` | 47★ · `2026-12-01` |
| https://github.com/Ed-Fi-Alliance-OSS/Ed-Fi-ODS | **Apache-2.0** | `main` · `LICENSE.txt` | **10,172** · `59899c6091b5` | 28★ · `2026-12-01` |
| https://github.com/Ed-Fi-Alliance-OSS/edfi-oneroster | **Apache-2.0** | `main` · `LICENSE` | 10,173 · `a6cba85bc92e` | 6★ · `2026-11-27` |
| https://github.com/Ed-Fi-Alliance-OSS/Data-Management-Service | **Apache-2.0** | `main` · `LICENSE` | **11,357** · `c71d239df917` | 12★ · `2026-12-01` |
| https://github.com/CEDStandards/CEDS-Elements | **Apache-2.0** | `master` · `LICENSE` | 11,357 · `c71d239df917` | 46★ · `2026-11-02` |
| https://github.com/CEDStandards/CEDS-Data-Warehouse | **Apache-2.0** | `master` · `LICENSE` | 11,357 · `c71d239df917` | 35★ · `2026-11-16` |
| https://github.com/CEDStandards/CEDS-Data-Warehouse-Parquet | **Apache-2.0** | `main` · `LICENSE` | 11,357 · `c71d239df917` | 12★ · `2026-07-13` |

🟢 **Four of the seven are byte-identical to `c71d239df917`, this base's canonical Apache-2.0 control since `p761`** — so the control chain now reaches the US education data-standard tier. 🔴 **But Ed-Fi publishes Apache-2.0 at three different lengths across its own organisation**: `10,173` in the Data Standard and the OneRoster bridge, **`10,172` — one byte less — in the ODS**, and the **full canonical `11,357`** in the Data Management Service, its successor API platform. The 10,172/10,173 pair differs by a single trailing newline; the jump to 11,357 is **1,184 bytes of restored Apache text**. 🔵 **Read it as provenance, not as risk:** the newest component adopted the canonical text while the legacy ODS kept a trimmed variant. All four are Apache-2.0 and all four are usable.

🟢 **Liveness is the reason this tier matters:** four Ed-Fi repositories were pushed **on 2026-12-01, the day of this pass**. This is not a dormant standard.

### `987-F3` 🟡 Gaps declared rather than padded

- `school attendance register compliance` → **0 repositories**. There is no open implementation of the *register-to-duty* step in any jurisdiction.
- `chronic absenteeism` → **92 repositories**, and a `sort=updated` probe (run because `sort=stars` buries live work — `automotive` c19's instrument note) shows the newest tier is **state dashboards and course analyses, 0★, overwhelmingly ungranted**: `jbetley/absenteeism` (50-state attendance dashboard, **no licence file** across 2 branches × 7 names), `pgansterpg-cloud/southwest-schools-absenteeism`, `pronteev/la-absenteeism-r`, `idaminimishra/dc-chronic-absenteeism`. **Demand is visible, licensed supply is not.**
- `avantifellows/India-education-data` (machine-readable UDISE+ extracts, pushed `2026-11-24`) — **no licence file**, so it is not tabled.
- **Not re-sold as a find:** `OS4ED/openSIS-Classic`'s grant genuinely sits at `master/docs/License.txt`; this base recorded that in `p941` and this pass reproduces it exactly — **GPL-2.0, 17,286 B · `224ac3d403e3`**, BOM-prefixed. The GitHub API still labels the repository `NONE`, which is a **false negative**, and the KB was already right.

## The language-access substrate: engines, pipelines and the corpora the engines do not cover — added `p988` (pase 21)

🔵 **38 addresses resolved with `git ls-remote` this pass, 0 dead. 30 grant states read as bytes with `sha256`, over three channels (root glob, package metadata, README) after a fixed name-ladder produced a 37.5% false-absence rate — see `988-A4` in `agents/trending.md`.**

### `988-F1` 🟢 Layer 1 — the MT engines: abundant, permissive, and the star count points at the wrong one

| Repo | ★ | Pushed | Grant (bytes, `sha256`) | Note |
|---|---|---|---|---|
| [`LibreTranslate/LibreTranslate`](https://github.com/LibreTranslate/LibreTranslate) | 17,898 | `2026-12-01` | 🔴 AGPL-3.0 `34,523 B` `8486a10c4393` | The self-hosted API everyone reaches for first. |
| [`argosopentech/argos-translate`](https://github.com/argosopentech/argos-translate) | 6,708 | `2026-11-28` | 🟢 **MIT** `1,085 B` `f90866ab74c1` | **The engine inside LibreTranslate.** Default branch `master`. Depend on this one. |
| [`niedev/RTranslator`](https://github.com/niedev/RTranslator) | 10,750 | `2026-12-01` | 🟡 Apache-2.0 `LICENSE.txt` `10,174 B` `0d542e0c8804` | On-device speech translation. Default branch **`v3.00`**. Self-described "almost open-source". |
| [`browsermt/bergamot-translator`](https://github.com/browsermt/bergamot-translator) | 576 | `2024-05-12` | 🟡 MPL-2.0 `16,725 B` `1f256ecad192` | The Firefox Translations core. **Fully offline** — the answer when student data cannot leave the device. |
| [`XapaJIaMnu/translateLocally`](https://github.com/XapaJIaMnu/translateLocally) | 649 | `2025-03-30` | 🟢 MIT **`LICENCE.md`** `1,100 B` `3dae6c78668a` | Desktop Marian + Bergamot. British spelling (Edinburgh). |
| [`Helsinki-NLP/Opus-MT`](https://github.com/Helsinki-NLP/Opus-MT) | 882 | `2026-02-23` | 🟢 MIT **body, no title** `1,063 B` `eab19fee2aed` | Open NMT models + services; ~thousands of language pairs. |
| [`bilibili/Index-Translate`](https://github.com/bilibili/Index-Translate) | 2,243 | `2026-12-02` | 🟢 Apache-2.0 `11,358 B` `c95bae1d1ce0` | Multilingual **multimodal** translation model family. Pushed the day of this pass. |
| [`tjbck/open-translate`](https://github.com/tjbck/open-translate) | 5 | `2024-06-03` | 🟢 MIT `1,078 B` `8fa054ad134d` | Recipe for hosting MADLAD-400 locally. 6 KB. |

🔴 **The grants above are the *code* grants.** Each engine downloads **model weights** under separate terms that this pass **could not read** — `huggingface.co` is outside this session's allowed network domains on both channels. `RTranslator`'s own README states its external libraries and models are *"less permissive"* than its Apache-2.0 code. **Treat every engine as code-grant-known / weight-grant-unknown until the weights are read.**

### `988-F2` 🟢 Layer 2 — the localisation pipeline, which is where the audit trail lives

| Repo | ★ | Pushed | Grant (bytes, `sha256`) | Why it matters here |
|---|---|---|---|---|
| [`WeblateOrg/weblate`](https://github.com/WeblateOrg/weblate) | 6,195 | `2026-12-02` | 🔴 GPL-3.0 `35,149 B` `91426ca32752` | Translation workflow with VCS history — **who changed which string when**. Run it beside the product. |
| [`box/mojito`](https://github.com/box/mojito) | 387 | `2026-12-01` | 🟢 **Apache-2.0** `9,574 B` `c666b2511719` | The permissive equivalent. **Embeddable**; the right choice for a closed deliverable. |
| [`vslavik/poedit`](https://github.com/vslavik/poedit) | 2,065 | `2026-11-09` | 🟢 MIT **body in `COPYING`, no title** `1,062 B` `a08ce5653244` | PO/XLIFF editor — the human reviewer's desk. |
| [`ufal/whisper_streaming`](https://github.com/ufal/whisper_streaming) | 3,681 | `2025-11-12` | 🟢 MIT `1,062 B` `4ab642ac3c53` | Streaming ASR + translation: the **interpreter** half (IEP meetings, hearings). |
| [`diegoberaldin/MetaTerm`](https://github.com/diegoberaldin/MetaTerm) | 19 | `2023-06-11` | 🔴 GPL-3.0 `LICENSE.md` `35,149 B` `3972dc9744f6` | Terminology management. Stale; take the **concept** (a controlled statutory glossary), not the code. |
| [`datadesk/los-angeles-census-languages-data`](https://github.com/datadesk/los-angeles-census-languages-data) | 0 | `2020-12-23` | 🟢 MIT `1,103 B` `3c59038a7105` | LA Times tract-level *language spoken at home*. **Demography, not a school instrument** — useful for sizing, not for intake. |

🔵 **`box/mojito` is the quiet find.** XLIFF is the only interchange format on this plane with a standards body behind it, and Mojito is the one **Apache-2.0** pipeline that speaks it and was pushed during the window. The notice-translation audit trail a school district actually needs is a localisation pipeline with statutory metadata, not a chat wrapper.

### `988-F3` 🔴 Layer 3 — the regional corpora: research output, mostly ungranted, and nowhere near product

Peru's intercultural bilingual education reaches **1.2 M students / 26,422 schools / 48 indigenous languages** (IDB, July 2026). The open-source answer, in full:

| Repo | Region | ★ | Grant (bytes, `sha256`) |
|---|---|---|---|
| [`baladon-lucas-pardinas/SyntaxGrammar-es-gn`](https://github.com/baladon-lucas-pardinas/SyntaxGrammar-es-gn) | LATAM (PY/UY) | 5 | 🔴 GPL-3.0 at **`obsidian/LICENSE`** `35,149 B` `3972dc9744f6` — out of root; API said `null` |
| [`baladon-lucas-pardinas/NMT-Translation-gn-es`](https://github.com/baladon-lucas-pardinas/NMT-Translation-gn-es) | LATAM (PY/UY) | 3 | 🔴 GPL-3.0 `35,149 B` `3972dc9744f6` |
| [`johneortega/IWSLT2026_Quechua_data`](https://github.com/johneortega/IWSLT2026_Quechua_data) | LATAM (PE) | 3 | 🔴 **none** — README promises *"the license below"* twice and no licence follows |
| [`Llamacha/quechua_spanish_speech_translation_corpus`](https://github.com/Llamacha/quechua_spanish_speech_translation_corpus) | LATAM (PE) | 2 | 🔴 **none** (triple-proven) |
| [`EricL1109/Nahuatl-Tlaxcalteca-Parallel-Corpus`](https://github.com/EricL1109/Nahuatl-Tlaxcalteca-Parallel-Corpus) | LATAM (MX) | 0 | 🔴 **CC BY-NC 4.0** `804 B` `4d273690555f`; API said `NOASSERTION` |
| [`daraskme/hiraku`](https://github.com/daraskme/hiraku) | APAC (JP) | 1 | 🟢 MIT `LICENSE-CODE` `1,087 B` `402e49f9e855` + 🟡 CC BY 4.0 `LICENSE-CONTENT` `1,886 B` `86e4ba21f740` |
| [`MosasoM/Aizen`](https://github.com/MosasoM/Aizen) | APAC (JP) | 4 | 🔴 **none** (triple-proven); plain-Japanese easiness scoring, last pushed `2020-01-27` |
| [`machinelearningZH/simply-simplify-language`](https://github.com/machinelearningZH/simply-simplify-language) | EMEA (CH) | 51 | 🟢 **MIT** `1,159 B` `53a4fb0911d6` — Canton of Zurich |
| [`aihpi/pilotproject-leichte-sprache`](https://github.com/aihpi/pilotproject-leichte-sprache) | EMEA (DE) | 14 | 🔴 GPL-3.0 `35,149 B` `3972dc9744f6` |
| [`eieye/BLN_ABC`](https://github.com/eieye/BLN_ABC) | EMEA (DE) | 0 | 🔴 GPL-3.0 `35,149 B` `3972dc9744f6` |
| [`NILGroup/TFM2526-SimplificacionLenguajeClaro`](https://github.com/NILGroup/TFM2526-SimplificacionLenguajeClaro) | EMEA (ES) | 2 | 🟢 MIT `1,075 B` `08dd4f93ce23` |
| [`tonyvellaGH/sprich-mit-mir`](https://github.com/tonyvellaGH/sprich-mit-mir) | EMEA (DE) | 0 | 🔴 **none** (triple-proven); 32 KB — a README |
| [`javrobs/nyc_lep_speakers`](https://github.com/javrobs/nyc_lep_speakers) | NA (US) | 1 | 🔴 **none** (triple-proven) |

🔴 **`LICENSE-CODE` + `LICENSE-CONTENT` is a grant-filename form this base's ladder did not cover**, and it is *not* the Rust `LICENSE-MIT`/`LICENSE-APACHE` dual-choice convention recorded in `p985`. Those two are **alternatives — you pick one**. These two **partition the repository**: MIT governs the code, CC BY 4.0 governs the textbook text. The GitHub API collapses it to a single `MIT`. In education that collapse is maximally dangerous, because the **content is the deliverable** and the content is the half that is not MIT. **Add a glob, not a name, and read every file the glob returns.**

### `988-F4` 🟡 Gaps declared, with the queries that produced them

- **`EAL pupils` → `0` repositories.** England's statutory category, zero open source under its own name.
- **`DaZ Schule` → `0`.** `Sprachförderung` → **2**, in native orthography and in ASCII transliteration both; the higher-starred of the two is **SEO spam for a sleep supplement**.
- **No open ELP assessment** (ELPAC, WIDA ACCESS) and **no open home-language-survey instrument** — the intake form that triggers the whole statutory chain has no open implementation in any region.
- **No open interpreter-scheduling or translation-vendor-management system** for schools; `school interpreter` returns compiler coursework (`988-A2`).
- **Nothing for Brazil, Colombia or Chile** on this plane, despite the Venezuelan and Haitian arrival cohorts: the LATAM tier is **Peru, Paraguay and Mexico only**, and it is research output, not product.
- **Model-weight grants unread** — `huggingface.co` unreachable on both channels this session.

---

## `2026-12-03` (p1006) — El sustrato del plano de patrocinio: **el registro público está raspado, la presentación obligatoria no está escrita**

Diez repos fundacionales medidos, **todos vivos** por `git ls-remote` al momento de publicar. La partición es nítida y es el hallazgo: **todo lo que existe consume un registro que el Estado publica; nada produce el expediente que la institución debe presentar.**

| Repo | ★/forks | Licencia (bytes · sha256) | Último push | Rama por defecto | Qué lado del régimen toca |
| --- | --- | --- | --- | --- | --- |
| `Institute-for-Progress/OPT-observatory` | 11★/5f | **ninguna** (3 canales, 15 ficheros) | 2026-03-13 | `main` | **Datos agregados de SEVIS** para análisis de política; `data/` está en `.gitignore` |
| `deepmancer/canada-visa` | 8★/18f | **Apache-2.0** · 11.357 B · `c71d239df917` | 2024-12-24 | `main` | Plantillas LaTeX de los documentos del **study permit** canadiense — lado estudiante |
| `log4j/sevis-tracker` | 5★/2f | **ninguna** (3 canales) | 2019-04-12 | `master` | Seguimiento del estado SEVIS — lado estudiante |
| `ruby-journal/cricos_scrape.rb` | 5★/5f | **MIT** · 1.070 B · `3badaeaa2890` | 2021-09-13 | `main` | **Raspador del registro CRICOS** publicado por Australia |
| `mohibbulla-munshi/Study-Abroad-and-Education-Consultant-CRM` | 5★/3f | **ninguna** (3 canales) | 2024-10-22 | **`development`** | CRM de consultora (Laravel) — lado intermediario |
| `samcday/cricos_scrape` | 3★/4f | **ninguna** (3 canales) | 2016-02-18 | `master` | Raspador CRICOS con Scrapy — **diez años sin push** |
| `sam02324/CRICOS` | 1★/0f | **MIT** · 1.106 B · `fb3ca4a837f5` | 2026-08-03 | `main` | Trabajo sobre datos CRICOS; sin descripción publicada |
| `devinterlacebali/WebScraping-CourseCricos` | 1★/0f | **ninguna** (3 canales) | 2026-08-04 | `main` | Extrae cursos de sitios universitarios australianos |
| `pdparker/cricos-dashboard-2025-2026` | 0★/0f | **ninguna** (3 canales, 3 ficheros) | 2026-07-27 | `main` | **Tablero de cambios en el registro CRICOS 2025-2026** |
| `dhifiatef/StudyLink` | 0★/0f | **MIT** · 1.066 B · `edd236a6741d` | 2026-11-29 | `main` | CRM Django de admisiones; **creado 2026-11-28, empujado 2026-11-29** |

### `1006-F1` — ★★★ TERCERA INDUSTRIA, UN SOLO MECANISMO: EL CÓDIGO SE POSA DONDE EL DATO ESTÁ PUBLICADO, NO DONDE VENCE LA PRESENTACIÓN

Esto ya no es una observación de un plano. Es una propiedad de la flota, alcanzada por tres caminos independientes:

- **retail 23** (plano de fondos comerciales): el comprador publicó el **formato de cable** (X12) y omitió el mensaje que se lleva el dinero (el 812).
- **travel 29** (plano de especies protegidas): los doce repos consumen uno de cuatro **registros publicados**; ninguno sirve al transportista que mueve el especimen.
- **education 22, este pase**: el **registro CRICOS está publicado y tiene cuatro raspadores** (dos MIT), los **datos agregados de SEVIS** tienen un pipeline de investigación de 11★ — y la presentación en SEVIS a 21 días, la Basic Compliance Assessment y el reporte en PRISMS **no tienen nada**.

Tres cuerpos de derecho, tres industrias, un mecanismo. **Lo que el Estado publica genera código; lo que el Estado exige que le entregues, no.** La causa es la de `p984`: un registro publicado es un conjunto de datos estable sobre el que cualquiera puede iterar sin cliente; una presentación obligatoria es un flujo privado, con credenciales, dentro de una institución que no publica. **Corolario operativo para cualquier industria: si la pregunta es «¿hay algo abierto?», primero decidí de qué lado del mostrador estás.** Del lado del registro vas a encontrar abundancia inútil; del lado del expediente vas a encontrar vacío y es ahí donde está el margen.

### `1006-F2` — Falsa ausencia confirmada, y el porcentaje se sostiene

`p988` midió un **37,5% de falsas ausencias** con una escalera fija de nombres en raíz y ordenó re-testear con tres canales. Lo apliqué a los cuatro repos que mi escalera de **nueve nombres** declaró sin licencia, y **uno de los cuatro era falso (25%)**:

`OS4ED/openSIS-Classic` **sí tiene concesión**, y está **fuera de la raíz**: `docs/License.txt`, **17.286 B**, `sha256 224ac3d403e3`, y es **GPL-2.0 («Version 2, June 1991»)**, no GPL-3.0. GitHub reporta `null`. Y hay dos trampas encadenadas:

1. **Su README nombra la licencia sin versión**: «licensed under the GNU General Public License». Sólo el fichero dice *Version 2*. Quien lea el README y asuma GPL-3.0 se equivoca de familia.
2. **El glob devuelve 22 ficheros de licencia y 20 son de dependencias** — `ckeditor` (y sus plugins `pbckcode`, `scayt`, `wsc`), `PhpSpreadsheet` y su `vendor/` completo, `htmlpurifier`. Es el defecto de `p979`/`p988` (la licencia de jQuery reportada como la del servicio) **a escala 10:1**.

**Regla endurecida:** el canal 1 no es «glob» sino «glob **menos** `vendor/`, `node_modules/`, `assets/*/plugins/` y cualquier ruta de dependencia», y la concesión del proyecto es la que está en la raíz **o en `docs/`**, nunca la más profunda. Las otras tres ausencias son **verdaderas**: `Institute-for-Progress/OPT-observatory` (15 ficheros, nada en ningún canal), `pdparker/cricos-dashboard-2025-2026` (3 ficheros) y —con una vuelta de tuerca— `saarthvadalia26/International-Student-Compliance-Management-System`, que no omite la licencia sino que **la niega** (`1006-L13`).

### `1006-F3` — Calibración de `sha256`, **quinta industria**

`deepmancer/canada-visa` trae Apache-2.0 de **11.357 B / `c71d239df917`**, y ese par es **byte-idéntico** al ya registrado por `technology 21` en `scaphandre` y `grid-intensity-go`, por `technology 20` en `trustify` y `csaf-walker`, y por `legal 21`. **Cinco industrias, un hash.** Sigue vigente lo que la flota viene fijando desde `p988`: **ni la etiqueta ni el tamaño identifican una concesión, sólo el hash** — y aquí el converso también se cumple dentro de un mismo pase: **MIT apareció cinco veces con cinco tamaños y cinco hashes** (1.066 / 1.070 / 1.071 / 1.071 / 1.106 B), y **los dos de 1.071 B tienen hash distinto** (`4bb4c16a3e4e` vs `6e64929a8168`), porque sólo difieren en la línea de titular y año. Mismo tamaño, concesión equivalente, ficheros distintos: **quien deduplique por (etiqueta, tamaño) los fusiona.**

### `1006-F4` — Huecos buscados y vacíos (no asumidos)

- **Ninguna herramienta abierta emite un evento de SEVIS.** Ni un cliente, ni un esquema, ni un validador. Lo que existe de SEVIS en abierto son **datos ya agregados y publicados** para investigación de política.
- **Ninguna herramienta abierta calcula la Basic Compliance Assessment** del Reino Unido, que es aritmética pura sobre tres cocientes (rechazo, matrícula, finalización) con umbrales publicados. **Es el hueco más automatizable del plano** y se detalla en `P534`.
- **Ninguna herramienta abierta toca PRISMS** ni el National Code australiano.
- **Cero repositorios de origen LATAM** en las trece direcciones medidas, y la causa es estructural, no de madurez: ver `1006-R4`.
- **No se buscó** tooling para Japón, Corea, China, India ni Nueva Zelanda en este plano — **hueco de mi cobertura, declarado, no ausencia en el derecho de esos países**.

## El sustrato del expediente de acoso y violencia de género — añadido `p1061`

**Pase 23, 2026-12-04.** Todas las filas **leídas por bytes este pase**: rama resuelta con
`git ls-remote --symref`, concesión descargada de `raw.githubusercontent.com` y `sha256`
calculado sobre el fichero. 🔴 **Lee primero el aviso de `1061-F1`: hay un fallo de instrumento
registrado en este pase que fabricaba "SIN CONCESIÓN" para repos que sí la tienen.**

**Seis filas porque hay seis repositorios fundacionales reales**; el lado institucional del plano
tiene **exactamente uno** permisivo y se dice así.

| Repo | Licence (byte-read) | Branch · path | Bytes · `sha256₁₂` | Role |
|---|---|---|---|---|
| https://github.com/globaleaks/globaleaks-whistleblowing-software | **AGPL-3.0 + Términos Adicionales §7(b)+§7(c)** — `34 604` B de AGPL **+ `6 568` B de términos añadidos** | `stable` · `LICENSE` | 41 172 · `0492c2f65ef0` | El sustrato de denuncia anónima de referencia: 1 531 ★, 355 forks, push `2026-12-02`. 🔴 **No permite *white-label*: retirar la atribución exige consentimiento ESCRITO de Whistleblowing Solutions I.S. SRL, y un fork con 6 meses de retraso debe mostrar en cada pantalla que «might include security vulnerabilities».** Se adopta como **arquitectura de referencia del canal**, no como base del entregable |
| https://github.com/freedomofpress/securedrop | **AGPL-3.0**, publicada como `NOASSERTION` — `108` B de aviso de copyright **antes** de la cabecera AGPL, que cae en la línea 4 | `develop` · `LICENSE` | 34 629 · `f89cc87755a0` | 3 900 ★, 728 forks, push `2026-12-03`. El modelo de amenaza de entrega anónima más auditado que existe. 🔴 **Defecto de metadatos nº 14 de esta base: la etiqueta no sirve ni para aceptar ni para descartar; hay que leer el fichero** |
| https://github.com/albertogalvez-dev/Convive | **MIT** — `Copyright (c) 2026 Alberto Gálvez Aguado` | `main` · `LICENSE` | 1 079 · `3eb1c77ef1bf` | 🟢 **El único repositorio permisivo del LADO DE LA INSTITUCIÓN en todo el plano.** 1 080 ficheros, PHP + Angular, infraestructura de producción. Modela **19 jurisdicciones** con `territory · authority · version · URI · dates` y **20 tests de aislamiento territorial**. Creado `2026-07-13`, push `2026-11-30` |
| https://github.com/CaiMingshen/AI-School-Bullying-Prevention-Zhitong-Guardian-Shield---Based-on-ML.NET | **BSD-2-Clause** — `Copyright (c) 2025, 蔡明燊（CL 工作室）` | `main` · `LICENSE` | 1 316 · `e473bf8c15cd` | El único activo permisivo de origen **APAC** del plano. Detección con ML.NET. 1 ★, 1 fork, sin push desde `2025-08-19`: **referencia, no dependencia** |
| https://github.com/delpino10/Questionario-Acoso-Escolar | **Apache-2.0** canónico | `main` · `LICENSE` | 11 357 · `c71d239df917` | Instrumento de cribado de acoso escolar. 🟢 **Calibración positiva: `c71d239df917` es el Apache-2.0 canónico re-derivado de forma independiente aquí, en una QUINTA industria** |
| https://github.com/viniciosconte045/PI.Convivencia-Escolar-e-Comunica-o | **CC0-1.0** — dedicación al dominio público | `main` · `LICENSE` | 7 048 · `a2010f343487` | Proyecto integrador brasileño en C#, creado `2026-11-12`. 🔵 **El único CC0 del plano: sin obligación de atribución ni de copyleft, pero también sin comunidad ni mantenimiento — se cosecha el contenido, no el código** |

### `1061-F1` — ★ FALLO DE MI PROPIO INSTRUMENTO QUE HABRÍA PUBLICADO NUEVE HALLAZGOS FALSOS

**Se dice porque cambia el método de la flota, no porque sea anecdótico.** La primera pasada de
lectura de concesiones resolvía la rama por defecto con `gh api repos/{owner}/{repo} --jq .default_branch`.
🔴 **En esta sesión ese endpoint está RESTRINGIDO al ámbito de repositorios concedido, y para
cualquier repo ajeno devuelve un JSON de error — no un fallo.** Ese blob se interpolaba en la URL
de `raw.githubusercontent.com`, toda URL quedaba malformada y **las 10 sondas de nombre de fichero
devolvían 404 para los 9 repositorios**. El veredicto impreso fue
**«NO GRANT: 10 filename probes, 10 x 404» para los nueve, GlobaLeaks y SecureDrop incluidos.**

🟢 **Lo que lo cazó no fue el instrumento, fue el conocimiento previo del plano:** GlobaLeaks
*tiene* AGPL, eso es verificable de memoria, así que un «sin concesión» sobre GlobaLeaks sólo
podía ser un defecto del medidor. **Si el plano hubiera sido uno donde no tuviera expectativa
previa, los nueve falsos negativos se habrían publicado como hallazgos, y "no existe concesión
permisiva" es exactamente la clase de frase que esta base vende.**

🔴 **REGLA PARA LA FLOTA, OBLIGATORIA: resolver la rama por defecto con
`git ls-remote --symref <url> HEAD`, NUNCA con `gh api repos/{owner}/{repo}`, que está fuera de
ámbito para repos no adjuntos.** Y **todo barrido de ausencia necesita un CONTROL POSITIVO
conocido en la misma corrida**: si el control positivo también sale «ausente», el barrido está
roto y no hay hallazgo. Con la rama corregida, 6 de 9 tenían concesión.

### `1061-F2` — El lado del deber está vacío y el lado publicado está poblado: TERCERA industria consecutiva

`education 22` (`p1006`) formuló que *el código abierto se posa donde el Estado PUBLICA y
desaparece donde el Estado EXIGE*, tras `retail` (fondos comerciales) y `travel` (especies
protegidas). 🟢 **Este plano lo CONFIRMA y añade el caso más limpio de los cuatro**, porque aquí
el mismo cuerpo legal tiene ambos lados:

- **Lado publicado (EE.UU.):** el *Annual Security Report* Clery y la lista de investigaciones
  abiertas de la OCR son difusión obligatoria del Estado → **existen raspadores**:
  `adamrossnelson/CleryData` (**MIT**), `beechnut/title_nine` («*Scrapes Title IX investigation
  data, updates an API, and pushes out notifications*»), `joshua-eaton/Title-IX-investigations`.
- **Lado del deber (EE.UU.):** tramitar el expediente con audiencia en vivo y contrainterrogatorio
  que exige la norma de 2020 → **cero repositorios**. Lo cubren `Maxient` y `Symplicity Advocate`,
  ambos propietarios.

🔴 **Y los tres raspadores del lado publicado están SIN CONCESIÓN salvo `CleryData`, y ninguno
tiene push desde 2021.** El lado que el Estado alimenta con datos produce código efímero de
periodista y de investigador; el lado que el Estado obliga a ejecutar produce licencias de pago.

### `1061-F3` — Huecos buscados y vacíos (no asumidos)

Se buscó y **no se encontró nada**, con la consulta dicha: `protocolo acoso universidad`
**0 repositorios**; `sexual harassment university created:>2026-10-01` **0 repositorios creados
en la Tierra en dos meses**; `incident reporting school open source` **2 resultados y ninguno es
del plano** (una política de privacidad y un análisis de barrios de Austin). **No se buscó en
profundidad:** canal en francés, alemán, italiano ni hindi; y **no se midió** si Moodle o Canvas
tienen *plugin* de expediente disciplinario — declarado como hueco de cobertura, no como ausencia.

## El sustrato del edificio escolar — condición, sismo y mantenimiento — añadido `p1062`

🔴 **Leer esto primero: en este plano NO HAY sustrato de educación.** Las seis consultas de agente
del plano dan cero (ver `agents/top.md`), `Condition Data Collection school` da **0** y
`seismic retrofit school open source` da **0**. 🟢 **Lo que sí existe, y es mucho, está una planta
más abajo: en AEC (arquitectura, ingeniería y construcción). Es permisivo, está vivo, y es la
primera vez en este KB que el sustrato central de un plano NO obliga a abrir el derivado.**
Todas las concesiones leídas por bytes el `2026-12-04`, rama resuelta con
`git ls-remote --symref`, código de estado HTTP comprobado en cada descarga.

### `1062-F1` — Capa 1: el modelo del edificio (IFC/BIM), y es nativa de agentes

| repo | licencia (leída por bytes) | ★ / forks | último push | qué aporta al expediente del inmueble |
|---|---|---|---|---|
| [`LTplus-AG/ifc-lite`](https://github.com/LTplus-AG/ifc-lite) | **MPL-2.0** · `16 726` B · `3f3d9e0024b1` | **505★** / 135 | `2026-12-04` | Lee, consulta, valida y exporta modelos IFC. **Servidor MCP con más de 100 herramientas** (`model_info`, `model_audit`, `model_diff`), `--read-only`, `--allow <path>`, transporte stdio y HTTP con *bearer token*. **`model_diff by_content:true` compara dos revisiones del mismo edificio sin que un re-export las lea como «todo borrado y re-añadido»: es exactamente la operación que una encuesta de condición anual necesita.** Núcleo Rust/WASM, visor WebGPU. Verificado en el árbol: 23 389 ficheros, `.claude/skills/use-ifclite/` incluida |
| [`permitzip/mutinybim`](https://github.com/permitzip/mutinybim) | **Apache-2.0** · `11 030` B · `9d301b95eacc` | **156★** / 40 | `2026-12-04` | Motor de modelo de edificio con **168 herramientas MCP** y un ciclo de escritura con compuerta humana explícita: `bim_check_output` → `bim_run_script` (máquina sellada, sin red, 1 GB, 30 s) → **`bim_apply_output`, que sólo aterriza lo ya previsualizado, como UN paso de undo, «after the person approves»**. Creado el `2026-11-09`: **156★ en 25 días**. Verificado en el árbol: `AGENTS.md`, `docs/CONNECT-AN-AGENT.md`, `docs/reference/mcp-tools.md` |
| [`fragever/FragmentsUnreal`](https://github.com/fragever/FragmentsUnreal) | **Apache-2.0** · `11 134` B · `e3ee7290b3b6` | **65★** / 14 | `2026-12-02` | Carga modelos IFC en Unreal Engine conservando los datos BIM, con LOD e *instancing*. La vía al gemelo visual para simulacro y recorrido de evacuación |
| [`BIM2SIM/bim2sim`](https://github.com/BIM2SIM/bim2sim) | **LGPL-3.0** · `7 632` B · `f97bc4bb9b7a` | **103★** / 27 | `2026-12-03` | Genera modelos de simulación por dominio a partir de IFC. 🔵 **Su rama por defecto es `development`, no `main`** — una rama fijada a mano da `404` |

🔵 **El reparto de licencias, que aquí es la noticia:** `ifc-lite` es **MPL-2.0**, copyleft **por
fichero** y no por obra, así que un módulo propio que lo consume **no se contamina**;
`mutinybim` y `FragmentsUnreal` son **Apache-2.0** limpio; y `bim2sim` es **LGPL-3.0**, que por la
regla ya escrita en este KB (`p937`) **admite el módulo propietario que enlaza**. **=> Los cuatro
admiten derivado cerrado.**

### `1062-F2` — Capa 2: vulnerabilidad sísmica, y el clúster nepalí

| repo | licencia (leída por bytes) | ★ | último push | qué aporta |
|---|---|---|---|---|
| [`vfceball/RC-FIAP`](https://github.com/vfceball/RC-FIAP) | **MIT** · `1 065` B · `7a912fc73be2` | 16★ / 8f | `2023-08-24` | Plataforma Python sobre **OpenSeesPy** para evaluar vulnerabilidad sísmica de pórticos de hormigón. 🔴 **Dormido 1,2 años** — se adopta como biblioteca de cálculo, no como producto |
| [`nirajkyadav/Vulnerability-Assessment-of-an-existing-Pre-Code-Building-in-Nepal`](https://github.com/nirajkyadav/Vulnerability-Assessment-of-an-existing-Pre-Code-Building-in-Nepal) | **MIT** · `1 074` B · `8c3c2dab60d8` | 5★ | `2026-05-26` | Evaluación sísmica no lineal y marco de refuerzo de un edificio **pre-norma**, escrito explícitamente *«to achieve compliance with the updated NBC 105:2025»*. **El único artefacto del plano escrito contra una norma nombrada y fechada** |
| [`kamalshrestha499/seismic-vulnerability-assessment-nepal`](https://github.com/kamalshrestha499/seismic-vulnerability-assessment-nepal) | **MIT** · `1 073` B · `fe48a2525c81` | 1★ | `2026-05-14` | Evaluación más **curva de fragilidad** del mismo parque nepalí |

🔴 **La inversión, medida:** **Japón tiene el 99,6% de sus 114 410 instalaciones escolares
reforzadas** (encuesta de seguimiento del MEXT a `2021-04-01`, vía nippon.com; `Is>0,6` es el suelo
legal y el MEXT recomienda **`Is>0,7`** para colegios) **y `学校 耐震` devuelve CERO repositorios en
la Tierra.** Nepal, que acaba de imponer la norma, produce dos. **El código no aparece donde el
deber está cumplido; aparece donde el deber es nuevo y aún no hay herramienta de pago.**

### `1062-F3` — Capa 3: la plataforma de mantenimiento (CMMS), hallada por faceta y no por prosa

🟢 **`topic:cmms` devuelve 160 repositorios; la frase `open source CMMS maintenance management`
devuelve 7, y sus primeros resultados están muertos** (`CalemEAM` push `2016`,
`Open_Source_CMMS` push `2012`, `openairport` push `2015`). **Factor 23×. Regla: cuando la
categoría tiene etiqueta canónica, preguntar por `topic:` antes que por prosa.**

| repo | licencia (leída por bytes) | ★ | último push | nota |
|---|---|---|---|---|
| [`Grashjs/cmms`](https://github.com/Grashjs/cmms) | **AGPL-3.0** · `34 522` B · `4df3c306ddda` | **883★** | `2026-11-30` | Atlas CMMS: web + móvil autoalojado, órdenes de trabajo, activos, preventivo. **El más completo del tier y el único con AGPL: no entra en un derivado cerrado** |
| [`liberusoftware/project-maintenance-laravel-filament`](https://github.com/liberusoftware/project-maintenance-laravel-filament) | **MIT** · `1 072` B · `646ce5c70c0e` | 75★ | `2026-12-04` | Laravel 13 / PHP 8.5 + Filament. 🔴 **La concesión está en `LICENSE.md`: pedir `LICENSE` devuelve `14` B de cuerpo `404: Not Found`** |
| [`SuperCMMS/Open-Source-CMMS`](https://github.com/SuperCMMS/Open-Source-CMMS) | **MIT** · `1 066` B · `d8ab557c05da` | 46★ | `2026-05-31` | CMMS permisivo genérico |
| [`DougTrier/trier-os`](https://github.com/DougTrier/trier-os) | **MIT** · `1 067` B · `4b3d1aa45cfe` | 19★ | `2026-09-18` | **Offline-first**, *scan-to-execute*, órdenes de trabajo de planta. La variante que sirve a un colegio sin red fiable |

### `1062-F4` — Capa 4: lo que existe del lado de EDUCACIÓN, y por qué no es adoptable

🔴 **★★★ Los cinco repositorios del lado de educación son de UN SOLO COMMIT, medido en el árbol
clonado y no por metadatos.** Se publican como **evidencia de que la demanda tiene nombre**, no
como punto de partida:

| repo | licencia | ★ | ficheros / commits | nota |
|---|---|---|---|---|
| [`OmarEhab007/cafm-backend`](https://github.com/OmarEhab007/cafm-backend) | **MIT** · `1 065` B · `4826e4c2a864` | 1★ / 2f | no medido | *«Enterprise-grade School Maintenance Management System»*, Spring Boot 3.3 / Java 23, multi-tenant. **El único CAFM escrito explícitamente para colegios.** Push `2025-08-31` |
| [`lkomenski/fca-reconcile`](https://github.com/lkomenski/fca-reconcile) | **MIT** · `1 071` B · `cbceaefc32d5` | 0★ | **27 / 1** | Reconcilia datos de técnico y de socio de una *facility condition assessment* y marca lo que una persona debe revisar. **El único de los 5 resultados mundiales de `facility condition assessment` con concesión** |
| [`anturojas603-star/FixSchool`](https://github.com/anturojas603-star/FixSchool) | **MIT** · `1 074` B · `8abf29fb7ea9` | 0★ | **2 / 1** | *«Aplicación móvil para reportar problemas de infraestructura escolar»* (LATAM, castellano) |
| [`viniciuspassosufmg/Economia-Social-Infraestrutura-Escolar`](https://github.com/viniciuspassosufmg/Economia-Social-Infraestrutura-Escolar) | **MIT** · `1 121` B · `47fcbd957643` | 1★ | **9 / 1** | Indicador de infraestructura escolar construido sobre el **Censo Escolar** (UFMG, Brasil) |
| [`Kmdelaney/OKCPS-BTAM`](https://github.com/Kmdelaney/OKCPS-BTAM) | 🔴 **SIN CONCESIÓN** (6 nombres sondeados) | 0★ | **2 / 1** | Rastreador de casos de amenazas del distrito de **Oklahoma City Public Schools** contra el protocolo **BTAM**. **El único artefacto del lado de la institución en North America — y no se puede usar** |
| [`droidanyau121/Building_Survey`](https://github.com/droidanyau121/Building_Survey) | 🔴 **SIN CONCESIÓN** (6 nombres sondeados) | 0★ | no medido | PWA móvil de encuesta de condición de edificio |

### `1062-F5` — Huecos buscados y vacíos (no asumidos)

Se buscó y **no se encontró nada**, con la consulta dicha: `Condition Data Collection school`
**0** — el programa que ha visitado los **~22 000** edificios escolares de Inglaterra no tiene una
línea de código abierto; `seismic retrofit school open source` **0**;
`drill log compliance school` **0**; `Clery timely warning` **0**;
`facility management agent LLM education` **0**; `学校 耐震` **0**.
**No buscado en profundidad:** canal coreano, indonesio y filipino de infraestructura escolar; y
`topic:facility-management` como faceta hermana de `topic:cmms`. **No medido:** si Moodle, Canvas
u Open edX tienen *plugin* de activos o de órdenes de trabajo — **segundo pase consecutivo que lo
declara sin medirlo**, hueco de cobertura y no ausencia probada.

## El sustrato del expediente de vacunación escolar — el motor es de una ciudad y la licencia no está en el repositorio — añadido `p1063`

🔵 **Plano del pase 25:** el expediente de vacunación como **condición de matrícula** — tenerlo,
evaluarlo contra el requisito de la jurisdicción, y publicar el agregado. Censo de anclas ejecutado
**antes** de buscar, sobre las **189.677 líneas** de los 8 ficheros: `immuniz` **0**, `immunis` 0,
`inmuniz` 0, `vaccin` 0, `vacun` 0, `vacina` 0, `measles` 0, `sarampión` 0, `MMR` **1** (y es un
substring de `immrx113`, un usuario de GitHub), `SchoolVaxView` 0, `health record` 0, `outbreak` 0,
`public health` 0, `exemption` 10 (ninguno vacunal). **Plano virgen.**

### El motor, y es gubernamental

★★★ **[`cdsframework/ice`](https://github.com/cdsframework/ice) — 21★/4f, pushed `2026-11-20`
(release 2.61), Java.** El **Immunization Calculation Engine**. Copyright del **New York City
Department of Health and Mental Hygiene, Bureau of Immunization**, con contribuciones de **HLN
Consulting, LLC**. **LGPL-3.0**. Medido sobre un **clon completo de 836 ficheros**, no sobre
metadatos:

| Qué se midió | Valor |
|---|---|
| Reglas de evaluación por enfermedad (`*Evaluation^*.dslr`) | **22 ficheros / 19 enfermedades o series** — COVID19, DTP, H1N1, HPV, HepA, HepB, Hib, Influenza, JapaneseEncephalitis, MCV, MMR, MeningB, Mpox, Pneumococcal, Polio, RSV, Rotavirus, Varicella, Zoster |
| Versionado estacional | COVID19 tiene **tres** conjuntos: `Dec2020Season`, `Sep2023Season`, `Aug2025Season` |
| Reglas de dosis duplicada el mismo día | **11**, una por familia de vacuna |
| Base de reglas total | **72 ficheros · 2,1 MB**, namespace `org.nyc.cir^ICE^1.0.0` (Drools) |
| Terminología FHIR incluida | `cvx.json` **219.133 B / 2.102 códigos**; `series.json` **61 series**; `disease.json` 15.924 B |
| Capa FHIR | `PlanDefinition/common-ice-forecast.json`, `OperationDefinition/immds-forecast.json`, 3+ `StructureDefinition` |

★★★ **Y LA MEDICIÓN QUE DECIDE EL PLANO:** sobre los 836 ficheros, `school` **0**, `exemption`
**0**, `kindergarten` **0**, `daycare` **0**, `enrollment` **0**, `grade` **0**. 🔴 **El motor
calcula el calendario CLÍNICO (ACIP) y no contiene un solo token del deber ESCOLAR.** No es una
inferencia: es un `grep -ril` sobre el árbol completo. **Lo que falta no es capacidad, es el mapeo
del calendario clínico al requisito de matrícula de la jurisdicción** — y ese mapeo es trabajo de
dominio. 🔵 **Es el mismo reparto que `p1062` encontró en el edificio escolar y que `technology 24`
encontró en la auditoría de sesgo: el motor caro está escrito y permisivo; el pegamento, que es lo
que el cliente no puede comprar, es donde está la IP.**

🔴 **DECIMOQUINTA FORMA DE DEFECTO DE LICENCIA DE ESTA BASE — *LA CONCESIÓN QUE NO ESTÁ EN EL
REPOSITORIO*.** `cdsframework/ice` devuelve **404 en catorce nombres estándar** de fichero de
licencia. En el árbol completo de 836 ficheros **no hay texto de licencia alguno**. Lo que hay es:

- **`LICENSE-header.txt`** — **1.542 B · sha `981cefd6da57`** — que **no es una licencia, es la
  cabecera a estampar en los ficheros fuente**, con la variable `${year}` **sin expandir**.
- La sección `## License` del **`README.md`** (5.745 B · sha `89bf3112cd4d`), que sí declara
  LGPL-3.0 y fecha el copyright en **2026**.

★ **Y la nota se autorrefuta: el texto dice «You should have received a copy of the GNU Lesser
General Public License along with this program» — y NO se ha recibido.** El repositorio no
distribuye la copia que su propia concesión afirma entregada. 🔵 **Eso explica el badge
`NOASSERTION`: sin fichero no hay clasificador. Sexta vez que esta flota registra `NOASSERTION` y la
conclusión no se mueve: ES UN AGUJERO, NO UNA SEÑAL.**

★ **Dos defectos más, medidos:** solo **51 de 547 ficheros `.java` (9,3%)** llevan la cabecera de
licencia — **496 no llevan aviso alguno**; y el año estampado en el fuente muestreado es **2019**
mientras el README dice **2026**, es decir la plantilla se resolvió en un build antiguo y no se
volvió a sellar (0 ocurrencias de `${year}` literal quedan en el árbol). 🔵 **Consecuencia práctica
para una propuesta: LGPL-3.0 es una concesión de *copyleft débil* perfectamente utilizable enlazando
el motor como servicio, pero el cliente la verá como «sin licencia» en cualquier escáner. Hay que
llegar con el byte leído y el `sha` en la mano.**

### La capa que SÍ es del deber escolar: dos repositorios, cero estrellas, cero licencias

★★★ **[`ChikaraHealthRecords/immunization-validator`](https://github.com/ChikaraHealthRecords/immunization-validator)
— 0★/2f, creado `2025-11-02`, pushed `2026-11-05`, Java, SIN LICENCIA (404 en 14 nombres).** Leído
de su propio README (6.057 B · sha `1f4719da7091`), no de su descripción: servicio **REST Spring
Boot** que valida expedientes de inmunización **«contra requisitos estatales configurables»**, con
**requisitos específicos por estado y por edad/curso escolar**, validación individual y **por lotes**,
dos modos de respuesta (simple y detallada con la lista de requisitos no cumplidos), **modelos de
datos FHIR**, contenedorizado, y diseñado sin autenticación y sin almacenar PII con identificadores
enmascarados en los logs. 🔴 **Es exactamente la pieza que ICE no tiene, la única del mundo construida
para este deber, tiene un mes de vida, cero estrellas y ninguna concesión.** 🔵 **Es la lección de
`technology 24` repetida: cuanto más específicamente se construyó una pieza PARA el deber, menos
utilizable es su licencia — aquí el extremo, que es no tener ninguna.**

★★★ **[`PopHIVE/school_immunizations`](https://github.com/PopHIVE/school_immunizations) — 0★/1f,
creado `2025-10-06`, pushed `2026-12-04` (ayer), SIN LICENCIA.** Pipeline que normaliza datos de
vacunación escolar **a nivel condado y escuela obtenidos de los estados**. Su registro
`data/DATA_SOURCES.md` (**25.593 B**) es **la censal administrativa del pase** y está tabulada en
`intel/market.md` → North America: **6 estados con endpoint abierto, ~27 con fichero estático, 8 con
dashboard sin exportación, 9 solo por solicitud de registros.** Su esquema de facto —
`dtap · polio · mmr · hep_b · varicella` y `personal_exempt · medical_exempt · religious_exempt ·
full_exempt`, con la categoría **en el nombre de la columna** y una fila por geografía/año/curso —
es el vocabulario más cercano a un estándar que este plano tiene. 🔴 **Y se publica sin licencia.**

### El sustrato ajeno, que es el que sí tiene concesión (licencias leídas por bytes hoy)

| repo | licencia (leída por bytes) | ★/forks | último push | para qué sirve en este plano |
|---|---|---|---|---|
| [`dhis2/dhis2-core`](https://github.com/dhis2/dhis2-core) | **BSD-3-Clause** · `1 517` B · `4fc00af93f1b` (© 2004-2025 University of Oslo) | 362★/411f | `2026-12-05` | **La única plataforma sanitaria PERMISIVA y viva del plano.** Es el registro de inmunización de facto de buena parte de África y Asia. 🟢 Permisiva de verdad: se puede modificar y relicenciar |
| [`HL7/fhir-ig-publisher`](https://github.com/HL7/fhir-ig-publisher) | **Apache-2.0** · `11 357` B · `c71d239df917` | 109★/86f | `2026-12-04` | Publicar el perfil FHIR del expediente escolar como guía de implementación. 🟢 **`11 357` B / `c71d239df917` = EXACTAMENTE canónico: séptimo punto de la flota en cuatro industrias. ASENTADO, dejar de re-derivarlo** |
| [`openmrs/openmrs-core`](https://github.com/openmrs/openmrs-core) | **MPL-2.0** · `18 199` B · `cdac49b80fab` | 2.011★/4.511f | `2026-12-04` | Historia clínica con módulo de inmunización. 🔵 El badge decía `NOASSERTION` y el fichero es MPL-2.0 limpia — copyleft de fichero, compatible con producto cerrado alrededor |
| [`openemr/openemr`](https://github.com/openemr/openemr) | **GPL-3.0** · `35 147` B · `8ceb4b9ee5ad` | 5.662★/3.165f | `2026-12-05` | EHR con seguimiento de inmunización. 🔴 GPL-3.0: no se incrusta en producto cerrado |
| [`dhis2-metadata/IMM_EIR`](https://github.com/dhis2-metadata/IMM_EIR) | **SIN LICENCIA** (404 en 14 nombres) | 0★/2f | `2025-01-24` | El paquete de metadatos *Electronic Immunization Registry* de DHIS2. 🔴 **Su README son 35 bytes: `# Electronic Immunization Registry` y nada más** |
| [`openhie/openhim-mediator-timr-dhis2-tz`](https://github.com/openhie/openhim-mediator-timr-dhis2-tz) | **SIN LICENCIA** | 2★/2f | `2023-07-27` | Mediador registro de inmunización de Tanzania (TImR) → DHIS2. Único artefacto de integración registro↔plataforma que existe; inactivo |

★★★ **EL HALLAZGO DE LICENCIA MÁS VENDIBLE DEL PASE, y es un patrón, no un caso:** el **motor**
DHIS2 es **BSD-3-Clause** y la **configuración de inmunización** que lo convierte en un registro de
inmunización la publica **la misma fundación SIN LICENCIA**. 🔵 **Es el término de `technology 23`
(«quien publica el esquema decide la licencia del plano») en una forma nueva y peor: aquí el código
está concedido y el CONTENIDO DE DOMINIO no.** Y se repite en los tres artefactos centrales del
plano (ICE sin fichero, Chikara sin licencia, PopHIVE sin licencia). **En este plano la licencia del
software no es el riesgo: el riesgo es la licencia del dato y de las reglas.**

### Lo que NO es del plano aunque el censo lo devuelva

🔴 **`vaccination certificate` devuelve 186 repositorios y 6 por encima de 10★, y los SEIS son un
espejismo.** Todos son lectores del **Certificado Digital COVID de la UE**, de 2021-2022, inactivos
desde hace 3-5 años, y mayoritariamente **AGPL-3.0**:
[`philipptrenz/covidpass.eu`](https://github.com/philipptrenz/covidpass.eu) 134★ AGPL-3.0 `34 522` B
sha `20b067f86de3` (último push `2023-04-10`),
[`merlinschumacher/Open-Covid-Certificate-Validator`](https://github.com/merlinschumacher/Open-Covid-Certificate-Validator)
47★ AGPL-3.0, [`covidpass-org/covidpass-api`](https://github.com/covidpass-org/covidpass-api) 12★
**MIT** `1 070` B sha `92be058af35f`. **Ni uno es de matrícula escolar.** 🔵 **Esta es la lección de
instrumento nº 8 de la flota en vivo: `total_count` + `stars:>=10` detecta el desierto pero NO el
espejismo. Hubo que abrir la lista ordenada por estrellas.**

🟡 **Y el repositorio más estrellado del plano escolar es periodismo:**
[`WSJ/measles-data`](https://github.com/WSJ/measles-data) — **15★/8f, SIN LICENCIA, último push
`2020-02-11`**, tasas de inmunización de escuelas de EE. UU. publicadas por el *Wall Street Journal*.
**Es el único repositorio por encima de 10★ que la consulta `school immunization` devuelve** (21
repos / 1 sobre 10★), y es un dataset de prensa abandonado hace casi siete años. Otros medidos y
tabulados por honestidad: [`gregulator/immreg2`](https://github.com/gregulator/immreg2) 0★ **MIT**
`1 071` B sha `85dc97f48380` (prototipo, 2020);
[`codeforsanjose/ImmunizationSJ`](https://github.com/codeforsanjose/ImmunizationSJ) 6★ **MIT**
`1 084` B sha `386a74a560f1` (**archivado**, 2015);
[`yosis2003/immunisationdata`](https://github.com/yosis2003/immunisationdata) 0★ **GPL-3.0**
`35 149` B sha `3972dc9744f6` (datos de escuelas de California, 2024);
[`ahzs645/immunization-forecast`](https://github.com/ahzs645/immunization-forecast) 0★ **SIN
LICENCIA**, un **port a TypeScript del motor ICE** — 🔴 **si ICE es LGPL-3.0, un port sin concesión
es una obra derivada a la que le han quitado la licencia; no se adopta.**

## El sustrato del expediente de idoneidad: el regulador publica el servicio, el privado publica raspadores — añadido `p1064`

🔵 **Ocho consultas de sustrato, cada `total_count` exacto y fechado `2026-12-05`.** El plano tiene
**siete** artefactos reales en total y suman **5★**. No se rellena a cinco filas con repositorios
que no son del plano: se publican los **seis** que existen y se dice qué falta.

### `1064-F1` — Las ocho consultas de sustrato, con su cuenta y su homónimo

| Consulta | `total_count` | Qué devuelve de verdad |
|---|---|---|
| `working with children check` | **26** | 🟢 La única consulta productiva: 3 artefactos on-plano |
| `barred list` | **5** | 🟢 1 on-plano (el del DfE) · 🔴 2 son el **apellido Barredo** |
| `DBS check` | **94** | 🔴 **CERO on-plano.** Los primeros son `dbstatus`, `DBConsistencyCheck`: **`DBS` como prefijo de *database***. Confirma el homónimo que esta base ya tenía (`DBS` → *vector DBs*) |
| `single central record` | **21** | 🔴 **CERO on-plano.** Todo es KYC centralizado |
| `WWCC` | **129** | 🔴 El primero por estrellas es [`yewolf1/WWCC`](https://github.com/yewolf1/WWCC) = *«Wind Waker Chaotic Controller»*, un mod de Zelda (3★ MIT). 1 solo on-plano |
| `criminal record check` | **57** | 🔴 Sin fila nueva: reconocimiento facial, gestores de expediente policial |
| `pre-employment vetting` | **1** | 🔴 Y es **una entrada de blog** de una consultora de RRHH |
| `garda vetting` · `registro inhabilidades` · `こども性暴力防止法` | **0 / 0 / 0** | Desiertos limpios |

🔴 **Y el decoy que esta base ya conocía reapareció en otro plano:** `police check employment` → **9**
resultados, y entre los primeros por estrellas están [`MarkipTheMudkip/in-class-project-2`](https://github.com/MarkipTheMudkip/in-class-project-2)
(**98★**) y [`S4ltster/Beemovie`](https://github.com/S4ltster/Beemovie) (**53★**): **el guión de *Bee
Movie***. 🔵 **Es exactamente el mismo artefacto que `p983` encontró encabezando `school bus agent`
con 230★.** => **Segundo plano distinto, dos pases distintos, el MISMO decoy. Un guión de película
subido como broma es ya un contaminante estructural de las consultas cortas en inglés de este árbol,
no una anécdota.**

### `1064-F2` — Capa 1: el servicio del regulador, que es el sustrato real

| Repo | Fichero de licencia | Concesión, leída en bytes | ★ | Rama | Notas |
|---|---|---|---|---|---|
| [`DFE-Digital/check-childrens-barred-list`](https://github.com/DFE-Digital/check-childrens-barred-list) | `main/LICENSE` | 🟢 **MIT** · **1.091 B** · `sha256₁₂ 5a22fb5576a5` | **2** | `main` | **348 ficheros.** Ruby 3.4.9 / Rails, Postgres, Redis, **Sidekiq → eventos a BigQuery** (ADR 3), Docker, **Terraform**, 4 ADRs, `docs/` con `architecture`, `authentication`, `data-flows`, `disaster-recovery`, `encryption`, `hosting`. Autenticación vía **DfE Sign-in** (`lib/dfe_sign_in_api`, `get_user_access_to_service`) |
| [`DFE-Digital/check-childrens-barred-list-prototype`](https://github.com/DFE-Digital/check-childrens-barred-list-prototype) | — | ⚠️ API dice **MIT**, **no hay fichero en la rama por defecto** | 1 | `main` | 🔴 **ARCHIVADO** `2024-07-18`. El prototipo que precedió al servicio: útil como historia de diseño, no como dependencia |

🟢 **Es el sustrato porque trae lo que el plano necesita y nadie más tiene: cifrado de campos con
rotación de clave (`pii/re_encryptor`, `pii/verifier`), un `search_log` que registra cada consulta, y
un `failed_childrens_barred_list_entry` que modela la ingesta fallida como entidad de primera
clase.**

### `1064-F3` — Capa 2: el modelo de datos, que viene de un sitio inesperado

| Repo | Fichero | Concesión | ★ | Notas |
|---|---|---|---|---|
| [`SFDO-Community-Sprints/au-credential-check`](https://github.com/SFDO-Community-Sprints/au-credential-check) | `main/LICENSE` | 🟢 **BSD-3-Clause** · **1.549 B** · `sha256₁₂ 9bee6dfb5f0c` | 0 | **91 ficheros.** `Credential__c` / `Credential_Type__c` / `Credential_Request__c` + layouts. 🔵 **Separa el TIPO de credencial de la SOLICITUD — la única pieza del plano que modela que una persona tiene N credenciales con N vencimientos distintos** |

🔵 **Y es el modelo que los cuatro regímenes del pase exigen**, porque los cuatro tienen cadencias
distintas (Victoria obliga a registrar y reportar; Ponta Grossa plantea renovar cada seis meses;
Japón da hasta 2029 para la plantilla existente; Chile distingue inhabilidad perpetua de temporal).
⚠️ **Advertencia de madurez: 0★, un solo mes de actividad (`2026-02-23` → `2026-03-09`), y su propia
descripción se declara *«initial empty»* cuando no lo está.** Es un punto de partida de modelado, no
un producto.

### `1064-F4` — Capa 3: los raspadores, que son lo que el privado produce cuando no hay API

| Repo | Concesión | ★ | Estado | Lectura |
|---|---|---|---|---|
| [`ryanBlewin/working-with-children-checker`](https://github.com/ryanBlewin/working-with-children-checker) | 🔴 **SIN FICHERO** · 2 refs | **3** | `2020-08-13` | Node + **Selenium WebDriver** contra el formulario público australiano |
| [`TechedJack/WWCCStatusChecker`](https://github.com/TechedJack/WWCCStatusChecker) | 🔴 **PROPIA**, 2.072 B | 0 | `2023-04-01` | Consulta de estado de tarjeta WWCC |
| [`mjec/wwc-tasmania`](https://github.com/mjec/wwc-tasmania) | 🟢 **MIT**, 1.084 B | 0 | 🔴 **ARCHIVADO** 2017, rama `master` | Verificación WWCC de Tasmania |
| [`office-ribbon/dbs-checklist`](https://github.com/office-ribbon/dbs-checklist) | 🔴 **SIN FICHERO** · 1 ref | 0 | `2026-03-03` | 🀄 Lista de comprobación del **認定申請** japonés. **Único artefacto del régimen que entra en vigor en 20 días** |

🔴 **El eje del sustrato, y es la frase que vende el plano: el obligado no tiene API, así que raspa un
formulario.** Tres de los cuatro artefactos privados son automatizaciones de una pantalla web; el
cuarto es una lista de comprobación en Markdown. **Ninguno trata la identidad consultada como dato
sensible, porque un raspador no puede: envía el nombre y el documento de una persona a un portal de
terceros sin registro, sin cifrado y sin trazabilidad.** El del regulador sí (`1064-F2`).

### `1064-F5` — Capa 4: LATAM, donde hay código permisivo pero del certificado equivocado

| Repo | Concesión | ★ | País | Lectura |
|---|---|---|---|---|
| [`martinalmeida/antecedentes-defuncion-registraduria-colombia`](https://github.com/martinalmeida/antecedentes-defuncion-registraduria-colombia) | 🟢 **Apache-2.0** · **11.357 B** · `sha256₁₂ c71d239df917` | 2 | 🇨🇴 | API ante la **Procuraduría** + verificación de persona viva |
| [`commonwealth-of-puerto-rico/CAP`](https://github.com/commonwealth-of-puerto-rico/CAP) | 🔴 **SIN FICHERO** | 2 | 🇵🇷 | *Certificado de Antecedentes Penales*. 🔴 **ARCHIVADO** 2015 — y **lo publica un gobierno sin concesión** |
| [`nikrichard/restapi-antecedentes`](https://github.com/nikrichard/restapi-antecedentes) | 🔴 **SIN FICHERO** | 2 | — | REST API de antecedentes penales y policiales |

🔴 **La asimetría que define la oportunidad LATAM: existe código para el certificado GENÉRICO y CERO
para el registro ESPECÍFICO de menores.** `registro inhabilidades` → **0**. El registro chileno de la
Ley 20.594, el único de la región que es específico de menores y públicamente consultable, **no tiene
un solo cliente abierto en el mundo**.

### `1064-F6` — Huecos buscados y vacíos (no asumidos)

- 🔴 **El *Single Central Record* inglés no tiene ninguna implementación abierta.** Es el registro que
  la ley obliga a cada colegio de Inglaterra a mantener. Seis consultas de nombre-de-producto
  (`1064-A6`) → 0 útiles. **Es el hueco más grande y más nombrable del plano.**
- 🔴 **Ninguna pieza del plano es un SIS/LMS.** Ni Moodle, ni OpenEduCat, ni Odoo, ni ningún núcleo de
  los ya fichados en esta base tiene módulo de idoneidad del personal. La verificación vive en RRHH,
  y RRHH no habla con el SIS.
- 🔴 **Cero artefactos de Canadá, India, Corea y África** en este plano. `vulnerable sector check`
  (el nombre canadiense) → **4 resultados, todos de ciberseguridad y salud**: homónimo de *«sector»*.
- 🟡 **No se midió si `frappe/hrms` u otro RRHH abierto ya tiene campo de certificado y vencimiento.**
  Es la comprobación más barata que queda y decidiría entre construir y extender.

## El sustrato del reconocimiento del título extranjero: **trece filas reales, leídas por bytes, y un conflicto de licencia que la API esconde** — añadido `p1065`

🔵 **Normalizador declarado antes de cualquier cifra, y esta vez SIN offset:** bytes **crudos, con el salto de línea final incluido**, vía `raw.githubusercontent.com`. **Dos controles positivos corridos en el mismo bucle: `rust-lang/rust` `LICENSE-MIT` = `1.068` B y `apache/.github` `LICENSE` = `11.357` B — AMBOS reproducen exactamente la constante de la flota.** ⇒ 🟢 **Mis cifras son directamente comparables con esta KB; no hace falta la conversión `+1` que `technology p28` tuvo que declarar.**

| Repo | Licencia leída por bytes | `sha256₁₂` | ★ | `push` | Rama por defecto | Región |
|---|---|---|---|---|---|---|
| [`emrex-eu/elmo-schemas`](https://github.com/emrex-eu/elmo-schemas) | 🔴 **CONFLICTO: `LICENSE` = MIT `1.061` B *Y* `LICENSE.txt` = EUPL-1.2 `13.793` B** | `c0d72c9b75d3` / `49f835998322` | 15 | `2026-10-15` | ⚠️ **`v2.1.2`** | EMEA |
| [`emrex-eu/standard`](https://github.com/emrex-eu/standard) | 🟡 **EUPL-1.2** — `13.793` B | `49f835998322` | 4 | `2026-05-29` | `master` | EMEA |
| [`emrex-eu/emrex-gateway`](https://github.com/emrex-eu/emrex-gateway) | 🟡 **EUPL-1.2** — `13.793` B | `49f835998322` | 1 | `2026-07-22` | `main` | EMEA |
| [`erasmus-without-paper/ewp-registry-service`](https://github.com/erasmus-without-paper/ewp-registry-service) | 🟢 **MIT** — `1.183` B | `18dde5f2a077` | 4 | 🟢 **`2026-12-02`** | `master` | EMEA |
| [`erasmus-without-paper/ewp-reference-connector`](https://github.com/erasmus-without-paper/ewp-reference-connector) | 🟢 **MIT** — `1.184` B | `8d2e54e303db` | 7 | `2022-11-16` | `master` | EMEA |
| [`erasmus-without-paper/ewp-specs-api-imobility-tors`](https://github.com/erasmus-without-paper/ewp-specs-api-imobility-tors) | 🟢 **MIT** — `1.184` B | `8d2e54e303db` | 1 | `2026-09-07` | ⚠️ **`stable-v3`** | EMEA |
| [`erasmus-without-paper/ewp-specs-api-iias`](https://github.com/erasmus-without-paper/ewp-specs-api-iias) | 🟢 **MIT** (API; rama `stable-v7`) | — | 7 | `2026-03-18` | ⚠️ **`stable-v7`** | EMEA |
| [`ChelseaKR/ctdl-validate`](https://github.com/ChelseaKR/ctdl-validate) | 🟢 **Apache-2.0** — `11.358` B | `cfc7749b96f6` | 1 | 🟢 **`2026-12-04`** | `main` | North America |
| [`Cooperation-org/ctdl-extract-demo`](https://github.com/Cooperation-org/ctdl-extract-demo) | 🟢 **MIT** — `1.089` B | `6c81c0117d62` | 0 | `2026-07-30` | `main` | North America |
| [`skybridgeskills/ler-interoperabilty-tests`](https://github.com/skybridgeskills/ler-interoperabilty-tests) | 🟢 **MIT** — `1.073` B | `463fe7bbd44e` | 3 | `2026-10-09` | `main` | North America |
| [`YadlaMani/wisk`](https://github.com/YadlaMani/wisk) | 🟢 **MIT** — `1.085` B | `9b41af17c5c0` | 6 | `2026-10-11` | `main` | APAC |
| [`anon-aadhaar/anon-digilocker`](https://github.com/anon-aadhaar/anon-digilocker) | 🟢 **MIT** — `1.076` B | `edc6e4526199` | 7 | ⚠️ `2024-08-16` | `main` | APAC |
| [`PvMDragonic/graduacoes-scraper`](https://github.com/PvMDragonic/graduacoes-scraper) | 🟢 **Apache-2.0** — `11.357` B | `c71d239df917` | 0 | `2026-11-25` | `main` | LATAM |

🔴 **Dos ausencias de licencia PROBADAS, no inferidas** (ramas obtenidas con `ls-remote`, luego sondeo de variantes de nombre sobre la rama que realmente existe):
- [`EQAR/deqar2ctdl`](https://github.com/EQAR/deqar2ctdl) — *"QA Actions Pilot (DEQAR x Credential Engine)"*. Única rama: `main`. **12/12 variantes de nombre → 404.** **SIN CONCESIÓN.**
- [`luvanz-code/revalida`](https://github.com/luvanz-code/revalida) — *"Aplicação web para revalidação de diplomas de graduação estrangeiros"*. Única rama: `main`. **8/8 variantes → 404.** **SIN CONCESIÓN.**

🔴 **★★★ EL HALLAZGO DE LICENCIA DEL PASE, Y ES UNA FORMA NUEVA PARA ESTA FLOTA: DOS FICHEROS DE LICENCIA VÁLIDOS CON CONCESIONES DISTINTAS EN EL MISMO REPO, Y LA API PUBLICA EL PERMISIVO.** `emrex-eu/elmo-schemas` lleva **`LICENSE` = MIT** (`1.061` B, `c0d72c9b75d3`, *"MIT License"*) **y `LICENSE.txt` = EUPL-1.2** (`13.793` B, `49f835998322`, *"EUROPEAN UNION PUBLIC LICENCE v. 1.2 — EUPL © the European Union 2007, 2016"*). La API de GitHub reporta **`MIT` y nada más**. ⚠️ **Y el contexto agrava el problema: el resto de la organización `emrex-eu` es EUPL-1.2 de forma uniforme (`standard`, `glossary`, `elmo-pesc`, `emrex-gateway`, `SMP`, `implementation-guide`, `emp-mockup`, `presentations`, `demos` — nueve de nueve). El MIT es LA ANOMALÍA, y es precisamente la anomalía que la API expone.** ⇒ 🔴 **MIT permite derivado propietario; EUPL-1.2 es recíproca. Para un integrador las dos concesiones NO son intercambiables. **NO SE PUEDE CITAR LA LICENCIA DE ESTE REPO COMO «MIT» A PARTIR DE ESTA KB NI DE LA API.** Queda registrado como conflicto sin resolver, NO promediado, y la Receta `P560` dice qué hacer en su lugar.** ⇒ **Distinto de `NOASSERTION` (que `education p26` y `technology p25` probaron que NO informa en ninguna dirección): aquí la etiqueta es POSITIVA, CONCRETA Y VERIFICABLE EN EL FICHERO QUE NOMBRA — y sigue siendo incompleta.**

⚠️ **★★ TRAMPA DE RAMA QUE COSTÓ UN SONDEO FALLIDO Y SE PUBLICA PARA QUE NADIE LA REPITA: la organización `erasmus-without-paper` NO TIENE `main` NI `master` en sus repos de especificación.** Cada repo de spec apunta por defecto a una rama `stable-vN` **y N DIFIERE POR REPO** (`ewp-specs-api-iias` → `stable-v7`; `ewp-specs-api-imobility-tors` → `stable-v3`, cuyas únicas ramas son `stable-v1`, `stable-v2`, `stable-v3`; `ewp-specs-api-omobilities` → `stable-v3`; `ewp-specs-management` → `stable-v1`). **Mi primer sondeo de `imobility-tors` usó `stable-v7` y devolvió `404` en las seis variantes; leído como «sin licencia» habría sido FALSO — sobre `stable-v3` el `LICENSE` existe y son `1.184` B de MIT.** ⚠️ **Y `emrex-eu/elmo-schemas` apunta por defecto a `v2.1.2`, un nombre de VERSIÓN.** ⇒ 🔴 **REGLA: en este plano, `ls-remote --heads` ANTES de cualquier `raw.githubusercontent.com`. Un `404` sobre una rama supuesta no es una ausencia de licencia; es una ausencia de rama.**

🟢 **Banda MIT, duodécima industria consecutiva: siete lecturas en `1.061`–`1.184` B.** `education p26` tenía la banda en `1.048`–`1.183`; **el `1.184` de los dos repos de EWP eleva el techo registrado en UN byte**, y la banda queda en `1.048`–`1.184` = **`136` B de ancho ⇒ SIGUE SIENDO RUIDO**. 🔴 **Y el Apache cierra una pregunta que `education p26` dejó abierta: ese pase midió `11.357` B / `c71d239df917` y lo contrastó contra el `11.358` B / `cfc7749b96f6` de `technology p25`, a un byte, y no pudo descartar que fuera artefacto de normalizador entre pases. **Este pase mide LAS DOS EN EL MISMO BUCLE Y CON EL MISMO NORMALIZADOR: `PvMDragonic/graduacoes-scraper` = `11.357` B `c71d239df917` y `ChelseaKR/ctdl-validate` = `11.358` B `cfc7749b96f6`.** ⇒ **LA DIVISIÓN DE UN BYTE EN APACHE-2.0 ES UNA POBLACIÓN REAL DE DOS VARIANTES, NO UN ARTEFACTO DE MEDICIÓN. PREGUNTA CERRADA.** 🟡 **Primera lectura de EUPL-1.2 de este árbol: `13.793` B / `49f835998322`, idéntica en tres ficheros de dos repos distintos.**

## El sustrato del registro del proveedor de primera infancia: **ocho filas reales, dos SIN concesión, y seis de ocho de una sola región** — añadido `p1066`

🔵 Sustrato del plano del **registro / licencia del proveedor de cuidado infantil** (ver `agents/top.md` de este pase para método y frontera de producto). Todas las concesiones leídas por **bytes propios servidos** desde `raw.githubusercontent.com` contra la **rama por defecto resuelta por `git ls-remote --symref`**, no `main` supuesto. Controles en el mismo bucle: `BackPR/carerules` Apache-2.0 `11.358` B reproduce la constante de la flota, y `spdx/license-list-data` sirve `MIT.txt` a `1.078` B.

| Repo | ★ | `push` | Concesión (bytes · `sha256₁₂`) | Región | Qué aporta al plano |
|---|---|---|---|---|---|
| [`BackPR/carerules`](https://github.com/BackPR/carerules) | 0 | `2026-10-28` | 🟢 **Apache-2.0** · `11.358` B · `cfc7749b96f6` | North America | **El manual del operador contra la norma del Estado.** Único artefacto de cumplimiento permisivo del plano |
| [`equinoxaifinance-rgb/civicdataforge-mcp`](https://github.com/equinoxaifinance-rgb/civicdataforge-mcp) | 0 | `2026-10-15` | 🟢 **MIT** · `1.071` B · `eb368b003786` | North America | **Transporte MCP** sobre registros públicos, licencias de guardería incluidas |
| [`CanaryInAMine/Canary`](https://github.com/CanaryInAMine/Canary) | 1 | `2026-01-05` | 🟢 **MIT** · `1.077` B · `3bf52014436d` (+`462` B · `6407d3884606`) | North America | Detección local de anomalías en registros públicos de cuidado infantil y de mayores |
| [`BufanZeng/daycare-finder`](https://github.com/BufanZeng/daycare-finder) | 0 | `2026-08-21` | 🟢 **MIT** · `1.084` B · `b1601413f012` | North America | Descubrimiento desde **datos públicos de licencia**, con proceso local |
| [`aussiedatagal/childcare-quality-ratings`](https://github.com/aussiedatagal/childcare-quality-ratings) | 0 | `2026-10-08` | 🟢 **MIT** · `1.085` B · `ce781c9d719a` | **APAC** (Australia) | Calificaciones del **NQS**: el único artefacto permisivo del régimen ACECQA |
| [`PierAlbertoPierini/ChildCareManagementSystem`](https://github.com/PierAlbertoPierini/ChildCareManagementSystem) | 1 | `2025-08-21` ⚠️ | 🟢 **MIT** · `1.092` B · `4426f86753c9` (`main/LICENSE.md`) | 🔴 **no atribuida** | Gestión de centros de cuidado infantil sobre *no-code/low-code*. ⚠️ **Sin tocar en 15 meses**, y la región **NO se infiere del nombre del autor** |
| [`tyed19/childcare-desk-review-dashboard`](https://github.com/tyed19/childcare-desk-review-dashboard) | 0 | `2026-10-21` | 🔴 **ninguna** — 10 rutas, `main` resuelta | North America | **Triaje de patrones de licencia (MN + CA).** La pieza del lado REGULADOR, y no se puede adoptar |
| [`balanidiv/howsafeismydaycare`](https://github.com/balanidiv/howsafeismydaycare) | 0 | `2026-09-03` | 🔴 **ninguna** — 10 rutas, `main` resuelta | North America | Consulta de licencia e **inspección** del HHSC de Texas |

🔴 **Dos de las ocho filas no tienen concesión —contadas mecánicamente sobre la tabla, `2` de `8`— y entre ellas está justo la que más valdría: el tablero de triaje del regulador.** 🔴 **Seis de las ocho son de North America, una es de APAC y la octava quedó SIN REGIÓN ATRIBUIDA; `0` de LATAM y `0` de EMEA — y no es por falta de régimen, es por falta de código** (los regímenes de las cuatro regiones están fechados en `intel/market.md` de este pase). 🟢 **La única fila claramente no-norteamericana es la australiana, y es MIT.**

⚠️ **ADVERTENCIA DE INSTRUMENTO, y afecta a cómo se lee esta estantería entera.** Dos defectos opuestos del campo `license` de la API aparecieron en este mismo plano y bucle: `CanaryInAMine/Canary` → la API dice `NOASSERTION` y los bytes dan **MIT canónico** más `462` B de descargo; `Gracelaura/kindergarten-management-system-frontend` (**17★**) → la API dice **`MIT`** y **no hay fichero de licencia en 8 rutas**. ⇒ 🔴 **No hay dirección de sesgo que corregir: el campo simplemente no está acoplado al fichero.** 🔵 **Y de ahí sale la corrección de instrumento de este pase: la banda de bytes MIT (`1.048`–`1.184`) se aplica al TRAMO DE CONCESIÓN, no al fichero.** El `LICENSE` de `Canary` mide `1.539` B —fuera de banda— y la causa **no** es otra licencia; cortado en el separador `---`, el tramo de concesión mide `1.077` B y vuelve a caer dentro. Detalle en `repos/trending.md` `1066-R1`/`1066-R2`, tendencias `T168` y `T169`.

🟡 **Hueco de concesión nominado, y es el más barato del plano:** `tyed19/childcare-desk-review-dashboard` es el **único artefacto del lado del regulador que existe en el mundo abierto** y le falta un fichero de texto. **Pedir la concesión es un correo** (ver `intel/licence-requests`), y su ausencia es lo único que separa a este plano de tener sustrato regulador adoptable.

## El sustrato del cierre del proveedor: **el plano no tiene software propio, así que el sustrato es de OTRO OFICIO — ocho filas de preservación digital, leídas por bytes** — añadido `p1067`

🔵 **Por qué esta estantería y no la de educación.** El plano dio **cero** artefactos adoptables en 28 consultas. Pero el verbo del deber —**validar, legibilizar, empaquetar y entregar** un archivo de expedientes a un custodio con prueba de formato— **es el oficio de la preservación digital**, que sí tiene software maduro. ⇒ **Regla de `T180`: cuando un plano da cero suministro, no se concluye «no hay software»; se pregunta de qué oficio es el VERBO del deber.** 🔴 **Pero el oficio trae su propio reparto de licencias y es MÁS COPYLEFT que el de educación.**

🔵 **Todo lo de abajo medido el `2026-12-07`: rama por defecto **RESUELTA** con `ls-remote --symref`, concesión por ESTADO HTTP + bytes crudos + `sha256` del fichero servido.**

| Repo | Rama resuelta | Concesión (bytes propios servidos) | Empotrable en entregable propietario | Para qué sirve en este plano |
|---|---|---|---|---|
| [`tesseract-ocr/tesseract`](https://github.com/tesseract-ocr/tesseract) | `main` | 🟢 **Apache-2.0** · `11.358` B · `cfc7749b96f6` | ✅ **sí** | OCR del expediente en papel o imagen. **Es el motor que convierte una caja de cartón en dato** |
| [`apache/tika`](https://github.com/apache/tika) | `main` | 🟢 **Apache-2.0** · `33.976` B · `53672d3e4a85` (`LICENSE.txt`) | ✅ **sí** | Extracción de texto y metadatos para **cotejar el documento contra el padrón del SIS** y emitir discrepancias |
| [`DSpace/DSpace`](https://github.com/DSpace/DSpace) | `main` | 🟢 **BSD-3-Clause** · `1.504` B · `baf9ee18d437` (LYRASIS, 2002-2021) | ✅ **sí** | Repositorio institucional: **el destino cuando el custodio es otra institución** (caso brasileño) |
| [`ocrmypdf/OCRmyPDF`](https://github.com/ocrmypdf/OCRmyPDF) | `main` | ⚠️ **MPL-2.0** · `16.725` B · `1f256ecad192` | 🟡 **sí como PROCESO SEPARADO** | Produce exactamente el ***searchable PDF*** **que Nueva York exige por escrito**. El requisito de formato más concreto del plano |
| [`veraPDF/veraPDF-library`](https://github.com/veraPDF/veraPDF-library) | `integration` | ⚠️ **DOBLE: GPL** `35.142` B `d62f065830aa` **O MPL** `15.921` B `af175b9d96ee` | 🟡 **sí, ELIGIENDO la rama MPL** | Puerta de conformidad **PDF/A**: falla el lote antes de entregarlo. 🔴 **No sirve ningún fichero `LICENSE`: ver aviso abajo** |
| [`openpreserve/jhove`](https://github.com/openpreserve/jhove) | `integration` | ⛔ **LGPL-2.1-or-later** · `880` B · `089e03a38164` | 🔴 **no empotrar; desplegar aparte** | Validación de formato de fichero (JSTOR/Harvard, hoy Open Preservation Foundation) |
| [`artefactual/archivematica`](https://github.com/artefactual/archivematica) | `qa/1.x` | ⛔ **AGPL-3.0** · `34.519` B · `91b65277959e` | 🔴 **no; copyleft de RED** | Sistema completo de transferencia archivística. **Es lo más cercano a «el producto» del plano y es el más restrictivo** |
| [`LibraryOfCongress/bagit-python`](https://github.com/LibraryOfCongress/bagit-python) | `master` | 🔴 **ninguna** — **14 nombres de fichero probados**; API `NOASSERTION`; `README` sin declaración localizable | ⛔ **no se puede importar** | Implementación de referencia de **BagIt**, el empaquetado con manifiesto e integridad que resuelve el acto central del plano. **`279★`** |

🔴 **Ocho filas reales, y el reparto es el hallazgo: `3` permisivas, `1` doble concesión, `1` copyleft débil, `2` copyleft fuerte y `1` SIN concesión.** Contado mecánicamente sobre la tabla. ⇒ **Sólo tres de ocho se empotran sin condiciones. El resto decide la ARQUITECTURA del entregable, no sólo su *bill of materials*: `archivematica` y `jhove` obligan a un despliegue separado, y eso cambia el diagrama.**

🔴 ★★★ **ADVERTENCIA DE INSTRUMENTO QUE CORRIGE EL PROTOCOLO DE LA FLOTA, NO A UN TERCERO (`T179`).** `veraPDF/veraPDF-library` **no sirve `LICENSE` en ninguna de las 8 rutas canónicas** que esta flota sondea. Sirve **`LICENSE.GPL` y `LICENSE.MPL`**, en la rama por defecto (`integration`) **y** en `master`. ⇒ **Con el protocolo vigente se habría publicado como «sin concesión»: un FALSO NEGATIVO sobre un componente adoptable, que es la única clase de fallo que `open-gaps.md` declara inabsorbible.** ⇒ 🟢 **ENMIENDA: añádanse `LICENSE.GPL`, `LICENSE.MPL`, `LICENSE.APACHE` y `LICENSE.BSD` a los nombres del protocolo.**
⇒ ★★★ **Y LA REGLA QUE CIERRA LA CLASE QUE `1065-G3` DEJÓ ABIERTA: dos ficheros de licencia nombrados POR SU LICENCIA son una DOBLE CONCESIÓN y el adoptante ELIGE (veraPDF); dos ficheros con nombres GENÉRICOS (`LICENSE` + `LICENSE.txt`, como `emrex-eu/elmo-schemas`) son un CONFLICTO no resuelto y el adoptante NO puede elegir. EL NOMBRE DEL FICHERO ES DATO JURÍDICO.**

⚠️ **Tres notas de medición que valen para la flota entera:**
- 🔵 **`tesseract` reproduce EXACTAMENTE el par `11.358` B · `cfc7749b96f6`** que `technology p29` midió en `orcwg/cra.orcwg.org` y en `BackPR/carerules`. ⇒ **TERCER repositorio y TERCERA industria con el mismo par: la «constante Apache-2.0 con línea en blanco al principio» queda confirmada entre KB como texto real y recurrente, no como anomalía.**
- 🔵 **La MPL tiene dos textos en este mismo pase: `15.921` B (veraPDF) y `16.725` B (OCRmyPDF), `804` B de diferencia, misma licencia.** ⇒ **La ley de `technology p29` §129 («una licencia no tiene UN texto») se confirma en una TERCERA familia, y esta vez medida dentro de un solo pase.**
- ⚠️ **`jhove` se leyó COMPLETO (`880` B) por la regla de los ficheros cortos, y pagó: el texto concede *«the GNU **Lessor** General Public License»*** — **errata en el NOMBRE de la licencia dentro de la propia cláusula de concesión** (más abajo escribe «Lesser» correctamente) y una dirección obsoleta de la FSF (*59 Temple Place*). ⇒ **Un clasificador que buscara «Lesser General Public License» en la frase de concesión no la habría encontrado. La regla de leer el fichero corto completo se paga sola otra vez.**

🟡 **Hueco de concesión nominado, y es el más caro del plano:** `bagit-python` (`279★`, Biblioteca del Congreso de EE. UU.) **implementa justo el estándar que este plano necesita y no tiene concesión localizable** (`1067-G10`). 🟢 **Mitigación real: BagIt es una especificación pública, así que el FORMATO se puede reimplementar; lo que no se puede es importar ESA librería. Presupuéstese la reimplementación, no la dependencia.** 🔵 **Y es la tercera vez en tres pases de este árbol que el artefacto mejor ajustado al deber es el que no se puede usar (`p1065` `elmo-schemas`, `p1066` `childcare-desk-review-dashboard`, `p1067` `bagit-python`): ya es patrón, no casualidad (`T181`).**

## El sustrato de la garantía financiera de entrada: **el verbo del deber es CONTABLE, así que el sustrato es de la estantería de la CONTABILIDAD — diez filas reales medidas por bytes, una DOBLE CONCESIÓN que la API escondió y un RIDER DE MARCA** — añadido `p1068`

🔵 **Pase 30 (`p1068`, 2026-12-07).** El plano no tiene software propio (ver `agents/top.md`: dos artefactos, los dos *escrow*). **Aplicada la regla de `p1067`: cuando un plano da cero suministro, no se concluye «no hay software» — se pregunta DE QUÉ OFICIO es el verbo del deber.** Aquí el verbo es *«calcular un ratio sobre estados financieros auditados y derivar de ahí el importe de una garantía»*: **es contabilidad, y la contabilidad tiene estantería madura, permisiva y medible.**

**Existencia verificada con `git ls-remote --symref`: 12 de 12 vivas, 0 muertas. Licencias por ESTADO HTTP + BYTES CRUDOS + `sha256`, y para Apache-2.0 además por `grant188` (`head -188 | sha256sum`).**

| Repo | Licencia (MEDIDA, no de la API) | Bytes / `sha256` | ★ | Último empuje | Papel exacto en el plano |
|---|---|---|---|---|---|
| [`dgunning/edgartools`](https://github.com/dgunning/edgartools) | **MIT** ✅ | `1.100` / `249fb5021f07` | **2.923** | **2026-12-03** | Lee 10-K, 8-K y financieros XBRL de EDGAR: **la fuente de los estados que alimentan el *composite score*** |
| [`arrobalytics/django-ledger`](https://github.com/arrobalytics/django-ledger) | ⛔ **GPL-3.0** | `35.148` / `8b1ba204bb69` | **1.400** | **2026-12-04** | Motor contable y de análisis financiero. **El más adoptado del sustrato y el NO edificable** |
| [`bex-co/beancount-io`](https://github.com/bex-co/beancount-io) | **MIT** ✅ | `1.078` / `539a813086bc` | **808** | **2026-12-07** | Partida doble en texto plano, *«for humans and AI agents»*: libro auditable y diferenciable en `git` |
| [`mbulat/plutus`](https://github.com/mbulat/plutus) | ⚠️ **MIT + restricción de uso del NOMBRE** | `1.281` / `a5ccbcd162df` | **747** | 2025-03-24 | Motor de partida doble para Rails. **La API decía `NOASSERTION`** |
| [`greedo/python-xbrl`](https://github.com/greedo/python-xbrl) | **Apache-2.0** ✅ (texto re-maquetado) | `11.308` / `0dfd9db00386` | 235 | 2026-04-21 | *Parser* XBRL: convierte el depósito regulatorio en cifras |
| [`sec-gov/python-for-dera-financial-datasets`](https://github.com/sec-gov/python-for-dera-financial-datasets) | **CC0-1.0** ✅ | `6.669` / `084bc2aebf95` | 114 | 2026-01-21 | 🟢 **Del PROPIO REGULADOR y en dominio público: acceso a los *XBRL Data Sets* de la SEC** |
| [`vladimir-aubrecht/StatementParser`](https://github.com/vladimir-aubrecht/StatementParser) | **Apache-2.0** ✅ `grant188` canónico | `11.352` / `c86db2874f42` | 29 | 2026-04-23 | Procesa extractos financieros heterogéneos |
| [`hupe1980/doubleentry`](https://github.com/hupe1980/doubleentry) | 🟢 **DOBLE: MIT *o* Apache-2.0 (se ELIGE)** | `1.069` / `4c4675e2e656` **y** `11.343` / `17639e28e922` | 5 | **2026-12-02** | Libro mayor **inmutable y a prueba de manipulación**: lo que hay que poder DEFENDER ante el regulador |
| [`piyushgupta344/fin-ratios`](https://github.com/piyushgupta344/fin-ratios) | **MIT** ✅ | `1.080` / `96906ee2a4be` | 3 | 2026-05-25 | **134+ ratios financieros. El *composite score* ES un conjunto ponderado de ratios** |
| [`atulchhoda2019/generic-rules-engine`](https://github.com/atulchhoda2019/generic-rules-engine) | **MIT** ✅ | `1.068` / `2e7b5bcac3e6` | 1 | 2026-05-26 | **Tablas de decisión en JSON/YAML: la fórmula de fianza estado por estado ES una tabla de decisión** |

**Son DIEZ filas y las diez son reales, vivas y con licencia medida de primera mano.**

### Las tres lecturas que esta tabla obliga

1. 🟢 **El tramo de LECTURA del plano está resuelto y es permisivo.** `edgartools` (MIT, 2.923★, empujado esta semana) más el paquete **CC0 del propio regulador** cubren la obtención de los estados financieros sin una sola obligación de reciprocidad. **Eso es el 40 % del trabajo y cuesta cero en licencias.**
2. ⛔ **El tramo de CONTABILIDAD está dominado por copyleft, y hay que decirlo antes de la propuesta.** `django-ledger` **GPL-3.0** con **1.400★** es el motor más maduro; `py-xbrl` (GPL-3.0) y `rustledger` (GPL-3.0) igual. 🟢 **La salida existe y está medida: `hupe1980/doubleentry` ofrece Apache-2.0 *o* MIT, y `plutus` es MIT con un rider de marketing.** ⚠️ **Pero `doubleentry` tiene `5★`: se elige por licencia, no por madurez, y eso es una decisión de riesgo que firma el cliente.**
3. 🔴 **El tramo de CÁLCULO —la fórmula misma— es donde no hay nada adoptable y maduro a la vez.** `fin-ratios` (3★) y `generic-rules-engine` (1★) son exactamente las piezas correctas y son de un solo autor cada una. ⇒ **Es la capa que Globant aporta, y es pequeña: un modelo de datos y una tabla de decisión por jurisdicción, no un producto.**

### Nota de protocolo que esta tabla deja a la flota

🔵 **`grant188` (`head -188 LICENSE | sha256sum`) entra como instrumento de la flota a partir de este pase.** `e0db33bdbd47` identifica la concesión Apache-2.0 canónica **con independencia del tamaño del fichero**, porque el apéndice de Apache está hecho para rellenarse. **Tres de las cuatro Apache de esta tabla tienen tamaños distintos (`11.343`, `11.350`, `11.352`) y la MISMA concesión.** Ver `repos/trending.md` de este pase para la aritmética cerrada al byte.


## El sustrato del seguro obligatorio: **el deber es DOCUMENTAL (un certificado con una vigencia y un importe), así que el sustrato es el de PARSEO + el sistema de registro del centro — `9` filas reales, y DOS de las cinco plataformas del sector tienen la concesión ROTA**

🔵 **Pase 31 (`p1069`, 2026-12-07).** El plano no tiene plataforma propia (ver `verticals/solutions.md`). **Aplicada la regla de `p1067`:** cuando el plano no tiene software propio, se mide el sustrato de la estantería adyacente **y el sistema de registro al que el deber tendría que colgarse**. Todo medido hoy, de primera mano: ESTADO HTTP + BYTES CRUDOS + `sha256` + `grant188`, y existencia por `git ls-remote` (**9 de 9 VIVAS**).

| Sustrato | Repo | Licencia (medida hoy) | Papel en el plano |
|---|---|---|---|
| **Moodle** | https://github.com/moodle/moodle | 🟢 **GPL-3.0** `COPYING.txt` · **35.147 B** · `sha256:8ceb4b9ee5ad` (idéntico en `main`, `master` y `MOODLE_405_STABLE`) | El LMS más desplegado del mundo. ⚠️ **Copyleft fuerte: sustrato, no base de producto cerrado.** 🔴 **Invisible a 16 sondas por el NOMBRE del fichero — ver `1069-R1`.** |
| **Gibbon** | https://github.com/GibbonEdu/core | ⚠️ **GPL-3.0** `main/LICENSE` · **35.121 B** · `sha256:93178a43d6d3` | Plataforma de gestión escolar. **El sistema de registro natural para una póliza con vigencia.** |
| **OpenEduCat** | https://github.com/openeducat/openeducat_erp | 🔴 **LGPL-3.0 con DOS REFERENCIAS ROTAS** `master/LICENSE` · **8.241 B** / 178 líneas · `sha256:528f84036800` | ERP de universidad/colegio sobre Odoo. **Ver el aviso de abajo: la concesión está INCOMPLETA tal como se distribuye.** |
| **openIMIS** | https://github.com/openimis/openimis-dist_dkr | 🔴 **AGPL-3.0 POR REFERENCIA + CLÁUSULA DE FORO** `main/LICENSE.md` · **1.852 B** · `sha256:aaff36f690e0` | **El análogo funcional más cercano que existe: gestión de esquemas de SEGURO.** Pero es de SALUD, no de educación. Ver abajo. |
| **Frappe Education** | https://github.com/frappe/education | 🔴 **«GPL-3.0» EN 19 BYTES** `master/license.txt` · **19 B** · `sha256:1fcecf395312` (idéntico en `develop`) | Módulo educativo sobre Frappe. **El fichero existe, se llama bien, y no contiene concesión.** |
| **coi-lint** | https://github.com/AagamS06/coi-lint | 🟢 **MIT** · 1.067 B · `sha256:9a6a637367af` | 🟢 **La única pieza PERMISIVA que hace el verbo del plano: validar un certificado contra un requisito.** |
| **ohs-document-parser** | https://github.com/stuartclark-ml/ohs-document-parser | 🟢 **MIT** · 1.088 B · `sha256:b760a3449a54` | 🟢 Extracción permisiva de documentos regulatorios. **El tier de ingesta.** |
| **OpenMAIC** | https://github.com/THU-MAIC/OpenMAIC | 🟢 **MIT** `main/LICENSE` · **1.065 B** · `sha256:ba2525637432` | 45.911★, push **hoy**. Aula multiagente. **El artefacto educativo grande y limpio del pase.** |
| **DeepTutor** | https://github.com/HKUDS/DeepTutor | 🔴 **Apache-2.0 CON EL CUERPO MUTADO** · 11.408 B · `sha256:cd2f54e1e506` · `grant188:c12eff27e96e` | 66.034★. **El repositorio educativo más estrellado que ha medido este árbol, y NO es Apache-2.0 canónico. Detalle y `diff` en `repos/trending.md`.** |

### 🔴 `openeducat/openeducat_erp`: una licencia que MIENTE SOBRE SU PROPIO CONTENIDO, y es el ejemplar más limpio del pase

**Medido, no inferido.** El fichero dice en su encabezado:
> *«OpenEduCat is published under the GNU LESSER GENERAL PUBLIC LICENSE, Version 3 (LGPLv3), as included below. **Since the LGPL is a set of additional permissions on top of the GPL, the text of the GPL is included at the bottom as well.**»*

**Y a 8.241 B / 178 líneas eso es IMPOSIBLE, así que lo conté:** `grep -c "GNU GENERAL PUBLIC LICENSE"` → **`0`**. `grep -c "TERMS AND CONDITIONS"` → **`0`**. **El fichero termina en el párrafo del *proxy* de la LGPL: no hay GPL al final.** Y la segunda referencia también está rota: el encabezado remite a *«please see the COPYRIGHT file»* y **ese fichero devuelve `404`.**
⇒ 🔴 **La LGPL-3.0 es, por su propia construcción, un conjunto de permisos ADICIONALES sobre la GPL-3.0, a la que incorpora por referencia. ⇒ TAL COMO SE DISTRIBUYE, NO SE PUEDEN DETERMINAR LOS DERECHOS LEYENDO ESTE FICHERO: falta la licencia base sobre la que se construye la concesión.** **DOS referencias internas rotas en el mismo fichero, en una plataforma que se anuncia como ERP para universidades y colegios. PREGUNTA DE ABOGADO, ABIERTA.**

### 🔴 `openIMIS`: CONFIRMADA DE PRIMERA MANO la «cláusula de Berna» que la flota traía de oídas — y es un RIDER DE FORO sobre un copyleft de red

**Leído ÍNTEGRO (1.852 B — corto, así que se lee entero, por la ley de `travel 44`).** El fichero (a) concede **AGPL v3 SÓLO POR REFERENCIA** (*«see the GNU AGPL v3 License for more details www.gnu.org»*) **sin incluir el texto**; (b) reitera descargo de garantía y limitación de responsabilidad; (c) abre con ***«The program users must agree to the following terms»*** —y la AGPL **no exige aceptación del usuario**, así que esa formulación la empuja hacia un EULA—; y (d) cierra con:
> *«In case of dispute arising out or in relation to the use of the program, it is subject to the public law of **Switzerland**. The place of jurisdiction is **Berne**.»*

⇒ ★★ **CUARTA INDUSTRIA DE LA FLOTA CON UN RIDER SOBRE UNA CONCESIÓN COPYLEFT, y la especie es ELECCIÓN DE LEY Y FORO.** Misma forma que el rider de marca de Cyberismo sobre AGPL-3.0 (`technology p29`) y que el rider sobre MIT de `p1068` (`T188`): **una condición añadida a un texto cuyo §7 limita precisamente las condiciones añadidas.**
⇒ 🔴 **Y EN ESTE PLANO LA IRONÍA ES MEDIBLE Y VALE DINERO: la única plataforma abierta del mundo que gestiona esquemas de SEGURO asigna su propio riesgo legal POR CONTRATO, eligiendo foro en Berna.** Para un encargo LATAM o APAC, **litigar en Suiza no es una cláusula de estilo: es el coste del remedio.** **Se marca como bloqueo comercial declarado, no como detalle.**

⚠️ **CONTADO Y DICHO SIN REDONDEAR: de las CINCO plataformas del sector que medí, DOS tienen la concesión defectuosa (`OpenEduCat`, `Frappe Education`), UNA lleva rider de foro (`openIMIS`) y DOS son copyleft limpio (`Moodle`, `Gibbon`). CERO son permisivas.** El sector no ofrece base permisiva de plataforma; **lo permisivo del plano son las dos piezas de PARSEO de 1 KB.**

## El sustrato del deber de notificar la brecha: **el verbo del deber es REGISTRAR Y AVISAR A TIEMPO, así que el sustrato es el de INGENIERÍA DE PRIVACIDAD — `12` filas reales, UNA ESTANTERÍA ENTERA DE `80` REPOS DE UN SOLO AUTOR, y la pieza ancla reparte su estado en DOS LICENCIAS DISTINTAS** — añadido `p1070`

🔵 **Pase 32 (`p1070`, 2026-12-07).** El deber del plano no se cumple con un documento (como el seguro de `p1069`) ni con un depósito (como la garantía de `p1068`): se cumple con un **registro de incidentes con sello de tiempo** y un **aviso dentro de un plazo**. Por eso el sustrato no está en la estantería educativa — está en la de **privacidad y GRC**. **Las `12` filas son `12`, contadas.** Concesiones por **ESTADO HTTP + BYTES CRUDOS + `sha256₁₂`** el **2026-12-07**; existencia por `git ls-remote` (**12 de 12 vivas**).

| Pieza | Repo | Licencia (medida al byte) | ★ | push | Papel en el plano |
|---|---|---|---|---|---|
| **Fides** | [`ethyca/fides`](https://github.com/ethyca/fides) | 🟢 **Apache-2.0 CANÓNICO EXACTO** · `11.357 B` · `c71d239df917` | **485** | 2026-08-06 | *«The Privacy Engineering & Compliance Framework»*. ⭐ **El ancla del plano**: descubrimiento de datos, consentimiento, DSAR. **Permisivo y byte-limpio.** |
| **Fideslang** | [`ethyca/fideslang`](https://github.com/ethyca/fideslang) | ⚠️ **CC-BY-4.0** · `18.656 B` · `9e5f1b3c610b` | — | — | La **taxonomía/lenguaje** de Fides. 🔴 **LA TRAMPA DE LA ESTANTERÍA: el CÓDIGO es Apache-2.0 y la TAXONOMÍA es CC-BY-4.0.** Se puede incorporar el motor sin atribución contractual, pero **el vocabulario arrastra obligación de atribución**, y el vocabulario es lo que se copia en un entregable. ⚠️ **Vive (`ls-remote` + `raw` → `200`) pero `search/repositories` NO la devuelve con el calificador `repo:`: sin estrellas medibles.** |
| **Fidesops** | [`ethyca/fidesops`](https://github.com/ethyca/fidesops) | 🟡 **Apache-2.0, `−1 B` POR FALTA DE SALTO FINAL** · `11.356 B` · `43070e2d4e53` | 49 | 2022-11-30 | Orquestación de **DSAR para RGPD, CCPA y LGPD**. 🟢 **Texto operativo byte-idéntico al canónico (`1070-R2`); el `−1` es del fichero, no de la medición.** ⚠️ Sin empujar desde 2022: **plegado en `fides`, no adoptar por separado.** |
| **GDPR breach register (Laravel)** | [`jeffersongoncalves/laravel-gdpr-breaches`](https://github.com/jeffersongoncalves/laravel-gdpr-breaches) | 🟢 **MIT** · `1.084 B` · `d97033dd9c0a` | 2 | 2026-12-01 | ⭐⭐⭐ **LA PIEZA EXACTA DEL PLANO:** registro de brechas con **el reloj de 72 h del art. 33**, evaluación de riesgo y aviso al interesado. |
| **LGPD incident register (Laravel)** | [`jeffersongoncalves/laravel-lgpd-incidents`](https://github.com/jeffersongoncalves/laravel-lgpd-incidents) | 🟢 **MIT** · `1.077 B` · `8341c1f12769` | 1 | 2026-12-01 | ⭐⭐⭐ **El gemelo LATAM, y cita la norma correcta: `art. 48` + `Res. CD/ANPD 15/2024`** — exactamente los **3 días hábiles** que este pase verificó. |
| **LGPD incidents (Rust)** | [`jeffersongoncalves/laravel-rust-lgpd-incidents`](https://github.com/jeffersongoncalves/laravel-rust-lgpd-incidents) | 🟢 **MIT** · `1.108 B` · `80a0894f1edd` | 1 | **2026-12-07** | **Puerto a Rust, empujado HOY.** 🔵 **Es el movimiento más reciente del plano en todo el mundo abierto.** |
| **LGPD vendor register** | [`jeffersongoncalves/laravel-lgpd-vendors`](https://github.com/jeffersongoncalves/laravel-lgpd-vendors) | 🟢 **MIT** · `1.077 B` · `8341c1f12769` | 1 | 2026-12-01 | Registro de **encargados, lista de comprobación de DPA y transferencias internacionales**. ⭐ **Es la pieza que resuelve el caso Bromcom (`T204`): sin registro de encargados no se sabe a quién reclamar el aviso.** |
| **GDPR children's consent (art. 8)** | [`jeffersongoncalves/laravel-gdpr-children`](https://github.com/jeffersongoncalves/laravel-gdpr-children) | 🟢 **MIT** · `1.084 B` · `d97033dd9c0a` | 2 | 2026-12-01 | Consentimiento de menores del **art. 8 RGPD**: verificación de edad **como resultado, no como dato**. 🔵 **La única pieza de la suite escrita para un titular MENOR, que es el titular de este sector.** |
| **ECA Digital (menores, Brasil)** | [`jeffersongoncalves/laravel-lgpd-minors`](https://github.com/jeffersongoncalves/laravel-lgpd-minors) | 🟢 **MIT** · `1.084 B` · `d97033dd9c0a` | 1 | 2026-12-01 | **`Lei 15.211/2025` (ECA Digital)**: garantía de edad y vínculo con tutor. ⭐ **Implementa una ley que entró en vigor el 2026-03-17 (ver `intel/market.md` LATAM).** |
| **NDPR Toolkit (Nigeria)** | [`mr-tanta/ndpr-toolkit`](https://github.com/mr-tanta/ndpr-toolkit) | 🟢 **MIT** · `1.090 B` · `40dffc262a01` | 11 | **2026-12-06** | React/TypeScript para la **Nigeria Data Protection Act 2023**: consentimiento, portal DSR, DPIA y **notificación de brecha a 72 h**. ⭐⭐ **EL ÚNICO ARTEFACTO AFRICANO DEL PLANO, y empujado ayer.** |
| **GDPR DPIA Tool** | [`simonarnell/GDPRDPIAT`](https://github.com/simonarnell/GDPRDPIAT) | 🟢 **MIT** · `1.080 B` · `afb92591bfd8` | **50** | 2022-07-07 | Herramienta de **evaluación de impacto**. ⚠️ **Sin empujar desde 2022: pieza de referencia, no base de producto.** |
| **ceil-dlp** | [`dorcha-inc/ceil-dlp`](https://github.com/dorcha-inc/ceil-dlp) | 🟢 **MIT** · `1.067 B` · `28faf522d25d` | 15 | 2026-01-20 | **DLP abierto para LLM y agentes.** 🔵 **La pieza PREVENTIVA del plano: evita que el expediente del alumno salga por el *prompt*.** |

### 🔴 El hallazgo estructural de este estante, y no tiene precedente en este árbol

**Nueve de las doce filas vienen de UNA estantería de `80` repositorios de UN SOLO AUTOR** (`jeffersongoncalves/*`, medido: `total_count=80` con `user:jeffersongoncalves gdpr OR lgpd`), toda **MIT**, toda empujada entre el **2026-12-01 y el 2026-12-07**, y **cubre el plano por módulos**: `breaches`/`incidents` (notificación), `vendors` (encargados), `dsar`, `records` (ROPA art. 30/37), `ripd`/`dpia` (art. 35), `retention`, `audit-log` (encadenado por hash), `consent`, `children`/`minors`, `takedown`, más *starter kits* (`gdprkitv3/4/5`, `lgpdkitv3/4/5`) y un puerto a **Rust** empezado esta semana.

⇒ ★★★ **ES LA FORMA INVERSA AL MONOCULTIVO INSTITUCIONAL QUE `technology-29` MIDIÓ.** Allí el suministro de un régimen entero era **un comité** (`orcwg`, Eclipse Foundation): pocas estrellas pero gobernanza, *issue tracker* y segunda opinión. **Aquí el suministro de un régimen entero es UNA PERSONA**: cobertura modular asombrosa, licencia impecable, y **CERO gobernanza, CERO comunidad y un BUS FACTOR DE UNO.** Ninguno de los nueve pasa de `2★`.

⇒ 🔴 **LECTURA COMERCIAL, SIN ADORNO: es el mejor sustrato del plano Y es el de mayor riesgo de continuidad.** La MIT protege el derecho a seguir usándolo y a bifurcarlo, **así que el riesgo no es legal, es de MANTENIMIENTO**. ⇒ **Regla para una propuesta: VENDER LA BIFURCACIÓN, NO LA DEPENDENCIA.** Se copia el modelo de datos (que es la parte valiosa y son ~6 tablas), se audita, y se mantiene dentro del encargo. **Lo que NO se puede hacer es presentarlo a un cliente como «un ecosistema maduro»: son `80` repos de `0–9★` de un autor, y decirlo es parte del entregable.**

### ⚠️ La fila que este estante NO acepta, y por qué está escrita aquí

**`Justin0504/federated-agent-audit`** (Apache-2.0 según la API, `5★`, push 2026-11-07) **auditaría privacidad en sistemas multiagente** — CrewAI, LangGraph, AutoGen — y sería temáticamente perfecta para el plano. 🔴 **NO ENTRA EN LA TABLA: su `LICENSE` mide `10.714 B` · `a6e62308d77d` y lleva las TRES ediciones de cuerpo de la familia de la paráfrasis (`1070-R1`), incluida una DENTRO de la cláusula §4 de redistribución.** ⇒ **Es adoptable SÓLO con dictamen, y se publica como la pregunta de abogado que es, no como una fila verde.** Igual trato para **`The-Swarm-Corporation/MedGuard`** (MIT limpia, `1.074 B` · `187603d159fb`, `20★`): es **HIPAA para agentes LLM**, es decir **el análogo SANITARIO exacto de lo que este sector no tiene** — se cita como prueba de que el patrón es construible, no como pieza educativa.

## El sustrato del quinto vértice: **el verbo del deber es EXPLICAR Y DEJAR REVISAR, así que el sustrato NO es el del modelo — es el de la TRAZA Y LA TARJETA. `9` filas reales, y la pieza que el régimen europeo vuelve OBLIGATORIA es la que el mercado trata como OPCIONAL** — añadido `p1071`

🔵 **El plano no pide un calificador mejor: pide poder reconstruir, meses después, POR QUÉ se calificó así, CON QUÉ datos y QUIÉN lo aprobó.** Eso no se resuelve con una librería de equidad (eso es el **tier de agentes**, `agents/top.md`): se resuelve con **linaje de datos, versionado de modelo, registro de inferencias y documentación estructurada.** ⇒ **El sustrato del quinto vértice es el de MLOps, y la pieza específica del plano es la TARJETA DE MODELO.**

| Repo | ★ | forks | Licencia **verificada** | bytes / `sha256` | Papel en el expediente |
|---|---|---|---|---|---|
| `github.com/interpretml/interpret` | `7.001` | `805` | **MIT** | `1.085 B` / `eef953090d96` | **El modelo explicable por construcción.** Si el calificador es un EBM, la explicación no se fabrica: se lee. |
| `github.com/Trusted-AI/AIF360` | `2.888` | `932` | **Apache-2.0** | `11.372 B` / `9efbcabb11e0` | La batería de métricas que el expediente cita. |
| `github.com/fairlearn/fairlearn` | `2.314` | `552` | **MIT** | `1.168 B` / `d5256e70bf84` | Disparidad por cohorte, con API estable. |
| `github.com/microsoft/responsible-ai-toolbox` | `1.870` | `520` | **MIT** | `1.141 B` / `c2cfccb812fe` | **El formato de salida más cercano a un expediente auditable** del catálogo. |
| `github.com/Trusted-AI/AIX360` | `1.811` | `329` | **Apache-2.0** | **`11.357 B` / `c71d239df917`** | Explicación segmentada por destinatario — el eje que el art. 22 exige. |
| `github.com/dssg/aequitas` | `780` | `127` | **MIT** | `1.083 B` / `ee81b28e292c` | **Informe de sesgo para un decisor público.** La salida ya tiene forma de documento. |
| `github.com/linkedin/LiFT` | `174` | `21` | **BSD-2-Clause** | `1.317 B` / `0c6c0989ee82` | Escala Spark: padrones de matrícula completos. |
| `github.com/aws/amazon-sagemaker-clarify` | `76` | `41` | **Apache-2.0** (sin apéndice) | `10.142 B` / `09e8a9bcec80` | Sesgo + SHAP como paso de *pipeline*, no como *notebook*. |
| `github.com/intersectional-fairness/isf` | `20` | `1` | **Apache-2.0** | `11.358 B` / `cfc7749b96f6` | **Intersección** de atributos: el caso educativo real (beca × género × territorio). |

**`9` filas reales. Contadas: `9`.** **`4` MIT · `4` Apache-2.0 · `1` BSD-2-Clause. Las `9` adoptables sin fricción, `0` copyleft, `0` BSL.**

### 🔴 El hueco de este estante, y es el más caro del plano

**LA TARJETA DE MODELO NO TIENE PIEZA ANCLA ABIERTA.** Medido: `model card documentation` → **`74`** repos, y el primero es **`Sfedfcv/redesigned-pancake` (`287★`, SIN LICENCIA, push `2021`), que no es del plano** y que también encabezó `automated decision making audit`. El único del plano en las primeras filas es **`XDgov/model-card-generator` (`9★`, `NOASSERTION`, push `2025-01-13`)**. ⇒ **El artefacto que el AI Act convierte en documentación obligatoria del sistema de alto riesgo tiene, como mejor oferta abierta, `9` estrellas y una licencia que la API no sabe nombrar.** ⇒ 🟢 **Y por eso es ESPACIO DE PRODUCTO: la capa ausente es un MODELO DE DATOS de pocos campos (acto, cohorte, versión de modelo, versión de datos, métrica, aprobador humano, fecha, vía de revisión) sobre sustrato MIT/Apache ya maduro.** **No hay que construir el motor; hay que construir el formulario — y nadie lo ha hecho en abierto para educación.**

### ⚠️ Las dos filas que este estante NO acepta, y por qué están escritas aquí

- 🔴 **`SeldonIO/alibi` (`2.648★`)** — segundo más estrellado del plano, **excluido por licencia de SECTOR**: BSL cuya concesión adicional autoriza producción a **instituciones educativas sin ánimo de lucro** y **prohíbe** incorporarla a producto vendido a terceros. **`Change Date`: cuatro años por versión; `Change License`: Apache-2.0.** ⇒ **Condicional al comprador: legal para la universidad, ilegal en el entregable del estudio.**
- ⚠️ **`ModelOriented/fairmodels` (`85★`, GPL-3.0, `35.149 B` / `3972dc9744f6`)** — **el único sustrato de equidad en R**, que es el lenguaje real de la investigación educativa. **Copyleft: sirve para el informe, no para el producto.** 🔵 **Y su `sha256` reproduce EXACTO en `marcos862/SaturdaysAI_Project_T2`, un repo sin relación alguna** ⇒ **constante GPL-3.0 publicable: `35.149 B` / `3972dc9744f6`.** Frente a `nusnlp/nea`, que mide **`35.141 B` / `589ed823e9a8`** — **`8 B` de diferencia, misma licencia.** ⇒ **Tercera familia (tras Apache-2.0 y CC-BY-4.0) en que se confirma que UNA LICENCIA NO TIENE UN TEXTO.**

## El sustrato del fundamento lícito: **el verbo del deber es JUSTIFICAR, así que el sustrato NO es el del motor ni el del checker — es el del COPYLEFT DÉBIL. `9` filas reales, y las DOS piezas más adoptadas del plano caen en la categoría que el hecho n.º 1 de esta KB no tiene** — añadido `p1072`

| # | repo | ★ / forks | licencia LEÍDA (bytes / `sha256`) | papel en el plano | derivado cerrado |
|---|---|---|---|---|---|
| 1 | [`GoogleChrome/lighthouse`](https://github.com/GoogleChrome/lighthouse) | `31.322` / `9.813` | **Apache-2.0** · `11.358 B` / `cfc7749b96f6` | Auditoría automatizada incl. accesibilidad; el canal por el que la mayoría de equipos ve WCAG por primera vez | 🟢 sí |
| 2 | [`dequelabs/axe-core`](https://github.com/dequelabs/axe-core) | `7.988` / `1.026` | ⚠️ **MPL-2.0** · `15.921 B` / `af175b9d96ee` | **El motor de reglas real** debajo de casi todo el tier, Lighthouse incluido | 🟡 **sí si NO se modifican sus ficheros** |
| 3 | [`pa11y/pa11y`](https://github.com/pa11y/pa11y) | `4.610` / `316` | ⚠️ **LGPL-3.0** · `7.651 B` / `da7eabb7bafd` — 🔴 **suplemento SIN el texto base de la GPL-3.0** | Corredor de auditorías en CI, el camino de la conformidad continua | 🟡 **sí ENLAZANDO, no forkeando** |
| 4 | [`jsx-eslint/eslint-plugin-jsx-a11y`](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y) | `3.632` / — | **MIT** · `LICENSE.md` `1.077 B` / `82b19019e25e` | Accesibilidad en tiempo de edición: el único punto del plano que atrapa el defecto antes de existir | 🟢 sí |
| 5 | [`nvaccess/nvda`](https://github.com/nvaccess/nvda) | `2.703` / `884` | 🟢 **GPL-2.0-or-later + DOS EXCEPCIONES ESCRITAS** · `copying.txt` **(minúsculas)** `53.408 B` / `59380ebf6a04` | El lector de pantalla libre más desplegado del mundo: el consumidor final de todo lo demás | 🟢 **sí DENTRO de un *plugin* — lo autoriza el fichero** |
| 6 | [`ckeditor/ckeditor5`](https://github.com/ckeditor/ckeditor5) | `10.518` / `3.669` | 🔴 **doble: GPL-2.0-or-later O comercial** · puntero `170 B` / `6226a1b6b05e` → real `3.173 B` / `f2e8b78facd3` | La superficie de **AUTORÍA** dentro de Moodle: donde el contenido accesible se escribe o se rompe | 🔴 **sólo COMPRANDO** |
| 7 | [`A11yance/aria-query`](https://github.com/A11yance/aria-query) | `308` / `48` | **Apache-2.0** · `10.236 B` / `c8df456c7ccb` (**sin apéndice**) | El modelo de datos de ARIA: roles y propiedades como dato consultable, no como prosa | 🟢 sí |
| 8 | [`openedx/paragon`](https://github.com/openedx/paragon) | `141` / — | **Apache-2.0** · `10.174 B` / `0d542e0c8804` (**sin apéndice**) | Sistema de diseño accesible de **Open edX**; empujado `2026-12-07` | 🟢 sí |
| 9 | [`wiris/moodle-filter_wiris`](https://github.com/wiris/moodle-filter_wiris) | `17` / — | **GPL-3.0** · `34.880 B` / `e8817b4f2d75` | Matemática accesible en Moodle (MathML para lector de pantalla); empujado `2026-12-04` | 🔴 no |

### 🔴 El hallazgo estructural de este estante, y CORRIGE EL README DE ESTA KB

El hecho n.º 1 dice *«las plataformas son copyleft; las herramientas son permisivas»*. **Aquí las DOS herramientas más adoptadas del plano —`axe-core` (`7.988★`) y `pa11y` (`4.610★`)— no son ni una cosa ni la otra: son COPYLEFT DÉBIL, una tercera categoría que la regla no contempla.** Y la distinción es **comercial, no doctrinal**:
- **MPL-2.0 (`axe-core`) contagia por FICHERO.** Se puede embarcar en un producto cerrado **si no se modifica ningún fichero suyo**; si se parchea una regla, ese fichero vuelve a la comunidad.
- **LGPL-3.0 (`pa11y`) contagia por FORK, no por ENLACE.** Invocarlo como proceso o como módulo deja el producto fuera de su alcance; incorporarlo al árbol, no.
⇒ 🟢 **CONSECUENCIA DE ARQUITECTURA, y no es una preferencia de ingeniería: es la condición de la licencia. LOS MOTORES SE INVOCAN; NO SE INCORPORAN.** ★★★ **Y es literalmente la receta `P248` que este pase RECUPERÓ del `archive/` —*«ship the checker, call the runtime»*—: esta KB ya había razonado la frontera y la había reescrito fuera. Ver `1072-G1`.**

### 🔴 El hueco de este estante, y es el más caro del plano

**No hay ninguna pieza en este estante —ni en GitHub— que modele el FUNDAMENTO LÍCITO.** Las nueve filas comprueban **conformidad del continente** (¿es accesible la página, el PDF, el EPUB, la ecuación?). **Ninguna responde la pregunta que la ley hace: ¿con qué condición del art. 9(2) se trata este dato de discapacidad, quién lo decidió y cuándo caduca?** Medido: `fairness toolkit disability` → **`2` repos, los dos con `0★`**; `special category` → **`0` menciones vivas y `0` en todo el repositorio de esta KB antes de este pase**. ⇒ **La capa ausente NO es un modelo ni un motor: es un MODELO DE DATOS de ~`6` campos** (sujeto · categoría del dato · condición del art. 9(2) invocada · base del art. 6 · fecha de decisión · revisor). **Es el entregable más corto y más defendible del plano, y no existe.**

### ⚠️ Las dos filas que este estante NO acepta, y por qué están escritas aquí
- ⛔ **`jettbrains/-L-` (`178★`, GPL-3.0)** aparece en TRES consultas distintas de este pase y es **un volcado del *Strategic Highlights* del W3C de septiembre de 2019, sin empujar desde `2021-08-18`**. **ESPONJA DE DESCRIPCIÓN (T103): retirarla ANTES de ordenar o encabeza tres tiers a la vez.**
- 🟡 **`blindpandas/bookworm` (`193★`)** es sustrato real de lectura accesible, pero **su concesión DIVERGE POR RAMA** (MIT en `main`, GPL-2.0-or-later en `master` y `develop`, que es la rama por defecto). **Va a `agents/top.md` con el aviso, no a este estante: un sustrato cuya licencia depende de la rama no es un cimiento.**

## El sustrato de la EJECUCIÓN DEL BORRADO: **el verbo del deber es DESTRUIR Y PROBARLO, y el sustrato que lo serviría está ARCHIVADO. `14` filas reales, `2` que conceden POR PUNTERO y `3` cuya adopción NO PUDE MEDIR por negativa de tres canales** — añadido `p1073`

| # | repo | ★ / forks | licencia LEÍDA (bytes / `sha256`) | papel en el plano | derivado cerrado |
|---|---|---|---|---|---|
| 1 | [`paperless-ngx/paperless-ngx`](https://github.com/paperless-ngx/paperless-ngx) | `49.035` / `3.495` | **GPL-3.0** · `35.142 B` / `d62f065830aa` | Gestión documental con etiquetado y ciclo de vida: el sustrato de archivo más adoptado del mundo, con diferencia | 🔴 no |
| 2 | [`open-metadata/OpenMetadata`](https://github.com/open-metadata/OpenMetadata) | `15.970` / `2.561` | **Apache-2.0** · `11.356 B` / `43070e2d4e53` | Catálogo y gobierno: donde vive la ETIQUETA de retención que alguien tiene que ejecutar; empujado `2026-12-07` | 🟢 sí |
| 3 | [`datahub-project/datahub`](https://github.com/datahub-project/datahub) | `13.056` / `3.760` | **Apache-2.0** · `11.365 B` / `f71347a6c0f4` | Metadatos y linaje: responde *«¿dónde más vive este dato del alumno?»*, que es la pregunta que hace FALLAR todo borrado; empujado `2026-12-07` | 🟢 sí |
| 4 | [`moodle/moodle`](https://github.com/moodle/moodle) | `7.691` / `7.722` | **GPL-3.0** · `COPYING.txt` `35.147 B` / `8ceb4b9ee5ad` | **El LMS que el cliente ya corre, y trae la máquina de borrar EN EL NÚCLEO** (`admin/tool/dataprivacy` + `privacy/classes/manager.php`) | 🔴 no |
| 5 | [`mayan-edms/mayan-edms`](https://github.com/mayan-edms/mayan-edms) | `852` / `519` | ⚠️ **Apache-2.0 POR PUNTERO** · `586 B` / `c9acd0d51507` — GitHub la sirve como **`NOASSERTION`** | Gestión documental con flujos de trabajo: el candidato natural a ejecutar un calendario de disposición | 🟢 **sí, pero leer el aviso: el texto de la licencia NO está en el repositorio** |
| 6 | [`arx-deidentifier/arx`](https://github.com/arx-deidentifier/arx) | `740` / `239` | **Apache-2.0** · `10.351 B` / `eb3d7b548546` (**sin apéndice**) | Anonimización con garantías medibles (*k*-anonimato y afines): **la ALTERNATIVA al borrado cuando el deber de archivo lo prohíbe** | 🟢 sí |
| 7 | [`artefactual/archivematica`](https://github.com/artefactual/archivematica) | `532` / `136` | **AGPL-3.0** · `34.519 B` / `91b65277959e` (rama por defecto `qa/1.x`) | Preservación digital con METS/PREMIS/BagIt: el lado *«guardar para siempre»* del plano; empujado `2026-12-05` | 🔴 **no — AGPL** |
| 8 | [`ethyca/fides`](https://github.com/ethyca/fides) | `485` / `95` | **Apache-2.0** · `11.357 B` / `c71d239df917` (**el canónico**) | *«The Privacy Engineering & Compliance Framework»*: orquestación de solicitudes de borrado, mapa de datos y periodos de retención | 🔴🔴 **ARCHIVADO — ver abajo** |
| 9 | [`archivesspace/archivesspace`](https://github.com/archivesspace/archivesspace) | `450` / `256` | ⚠️ **Educational Community License 2.0 POR PUNTERO** · `COPYING` `748 B` / `2b0d256954a7` — GitHub la sirve como **`NOASSERTION`** | Gestión archivística de fondos; de origen UNIVERSITARIO (NYU, Regents of California, Trustees of Illinois); empujado `2026-12-04` | 🟡 **ECL-2.0 es Apache-2.0 con la cláusula de patentes modificada — pasar por legales** |
| 10 | [`ethyca/fidesops`](https://github.com/ethyca/fidesops) | `49` / `16` | **Apache-2.0** · `11.356 B` / `43070e2d4e53` | *«Privacy as Code for DSAR Orchestration»* — el motor de solicitudes, **absorbido por `fides`** | 🔴 **ARCHIVADO desde `2022-11-30`** |
| 11 | [`ethyca/fideslang`](https://github.com/ethyca/fideslang) | *(no medible, ver nota)* | 🔵 **CC-BY-4.0** · `18.656 B` / `9e5f1b3c610b` | La TAXONOMÍA de categorías de dato y de uso: el vocabulario con el que se declara una retención | 🟢 **sí, citando autoría** |
| 12 | [`openedx/tubular`](https://github.com/openedx/tubular) | *(no medible, ver nota)* | **AGPL-3.0** · `LICENSE.txt` `35.119 B` / `a28ed4f09e68` | **Los scripts que EJECUTAN el retiro del alumno** en Open edX (`scripts/retirement_bulk_status_update.py`, `scripts/retirement_partner_report.py`, ambos `200`) | 🔴 **no — AGPL** |
| 13 | [`openedx/edx-platform`](https://github.com/openedx/edx-platform) | *(no medible, ver nota)* | **AGPL-3.0** · `35.136 B` / `e12d78569742` | La API de retiro de cuenta (`openedx/core/djangoapps/user_api/accounts/views.py`, `200`) | 🔴 **no — AGPL** |
| 14 | [`microsoft/presidio`](https://github.com/microsoft/presidio) | *(no medible, ver nota)* | **MIT** · `1.084 B` / `f3e86ee59a49` | Detección y anonimización de PII: encuentra el dato del alumno ANTES de poder borrarlo | 🟢 sí |

⚠️ **LAS TRES ADOPCIONES NO MEDIBLES, DECLARADAS EN VEZ DE ESTIMADAS.** `openedx/tubular`, `openedx/edx-platform`, `microsoft/presidio` y `ethyca/fideslang`: **TRES canales negaron la metadata** — `gh api repos/{owner}/{repo}` (403, fuera del alcance de esta sesión), `search/repositories` con el calificador `repo:` (422) y `api.github.com` por `curl` (403, el mismo texto). 🟢 **La LICENCIA sí está byte-leída, porque `raw.githubusercontent.com` es un cuarto canal y SÍ responde.** ⇒ **Se publica `licencia = MEDIDA` y `adopción = NO MEDIDA con el canal nombrado`, nunca una cifra inventada.** ★ **`1073-R2`: los cuatro canales no fallan juntos. Cuando la metadata se niegue, SEPARAR lo medido de lo no medido POR CAMPO en vez de descartar la fila.**

### 🔴🔴 El hallazgo de este estante: **EL ÚNICO SUSTRATO QUE RESOLVÍA EL PLANO ESTÁ ARCHIVADO, Y NO HAY RELEVO**

`ethyca/fides` (`485★`, Apache-2.0, el canónico `11.357 B`) es la única pieza del mundo abierto que hacía las tres cosas del plano a la vez: **mapa de datos, orquestación de la solicitud de borrado y periodos de retención declarados.** 🔴 **La API lo sirve con `archived: true` y último `push 2026-08-06`.** Y `ethyca/fidesops`, el motor de DSAR que lo precedió, está archivado desde **`2022-11-30`**. ⇒ **La línea entera está muerta: el predecesor archivado en 2022 porque lo absorbió el sucesor, y el sucesor archivado en agosto de 2026 sin absorbente.**

🔵 **Lo que QUEDA no es un relevo, es un reparto parcial y hay que decirlo así en una propuesta:** `OpenMetadata`/`DataHub` saben **DÓNDE** está el dato y pueden portar la etiqueta de retención; `presidio` sabe **QUÉ** es PII; `arx` sabe **ANONIMIZAR** cuando no se puede borrar; `Paqads/crypto-shred-engine` (`agents/top.md`, `0★`) sabe **BORRAR Y PROBARLO**. 🔴 **Nadie ORQUESTA la solicitud, y ése era exactamente el trabajo de `fides`.** ⇒ ★★★ **El hueco es un ORQUESTADOR, no un algoritmo: una máquina de estados de ~`7` estados por solicitud** (recibida · identidad verificada · alcance resuelto por linaje · **suspensión comprobada** · ejecutada por sistema · probada · certificada) **que llame a piezas que YA EXISTEN.** **Es el entregable más defendible del plano y el sustrato para construirlo es permisivo (Apache-2.0 + MIT).**

### 🔴 El segundo hueco, y es el que ninguna de las `14` filas cubre

**Ninguna fila modela la SUSPENSIÓN.** Las `14` saben guardar, catalogar, anonimizar o borrar; **ninguna sabe NO borrar porque un deber se lo impide.** Y la suspensión es la que decide la licitud: en EE. UU. **34 CFR §99.10(e) prohíbe destruir un expediente mientras haya una solicitud de inspección pendiente** — un *legal hold* estatutario, por registro y disparado por un padre. Medido: `"legal hold"` → **`93` repos**, techo `7★` y **source-available**; la única implementación OSI es `noamrazbuilds/legal-hold-manager` con **`1★`**. ⇒ **La capa ausente es un REGISTRO DE SUSPENSIONES de ~`5` campos** (expediente · motivo de la suspensión · instrumento que la impone · quién la levantó · fecha) **que el orquestador consulta ANTES de ejecutar. No existe, y sin él todo borrado automático es ilegal en algún momento de su vida.**

### 🔵 Tres confirmaciones de hechos que esta KB ya tenía
- ★★★ **`1072-R6` PASA DE `6` A `12` TAMAÑOS DE Apache-2.0.** Nuevos en este pase: **`10.351`/`eb3d7b548546`** (sin apéndice) · **`11.345`/`e8732fa30a42`** · **`11.354`/`5054393c14b3`** · **`11.356`/`43070e2d4e53`** · **`11.360`/`584d7b424888`** · **`11.365`/`f71347a6c0f4`**. 🔴 **Y `11.356`/`43070e2d4e53` REPRODUCE EXACTO EN DOS REPOSITORIOS SIN RELACIÓN (`ethyca/fidesops` y `open-metadata/OpenMetadata`) ⇒ constante Apache-2.0 publicable.** ★★★ **`11.358`/`cfc7749b96f6` se CONFIRMA POR TERCERA VEZ y en TERCERA industria** (`technology`-29 en `orcwg/cra.orcwg.org`, `p1072`, y aquí `KodyDennon/DriveWipe`). **Banda MIT de este pase: `1.068`→`1.090`; la banda global de la KB pasa a `1.064`→`1.090` = `26 B`.**
- 🔴 **CUARTA Y QUINTA FAMILIA en que «una licencia no tiene UN texto», y la quinta es la más incómoda: DOS FICHEROS AGPL-3.0 DE LA MISMA ORGANIZACIÓN DIFIEREN.** `openedx/edx-platform` mide **`35.136 B`** / `e12d78569742` y `openedx/tubular` mide **`35.119 B`** / `a28ed4f09e68` — **`17 B` de diferencia, misma licencia, mismo dueño.** Y `artefactual/archivematica` mide **`34.519 B`** / `91b65277959e`, a `617 B` del primero. **GPL-3.0 añade `35.178`/`ccb349b4132e`** (`ponlawat-w/moodle-local_accessibility`, formateada en Markdown con subrayados `===`), frente a `35.147` de Moodle y `35.142` de paperless-ngx.
- 🔵 **El hecho n.º 1 (enmienda `p890`, «los activos de contenido invierten la regla») se confirma otra vez:** el CÓDIGO de Ethyca es Apache-2.0 y su **TAXONOMÍA (`fideslang`) es CC-BY-4.0**. **Triaje por clase de artefacto, no por proyecto.**

### ⚠️ Cumplimiento de `1072-R1`, con cifra: **`0` de `7` DIVERGEN**
Sondeé rama-por-defecto-primero y **sin parar en el primer `200`** las `7` filas de mayor estrella de este estante (`paperless-ngx`, `moodle`, `archivematica`, `archivesspace`, `mayan-edms`, `arx`, `fides`) sobre `main`, `master`, `dev`, `develop` y `qa/1.x` × `5` nombres. **Cada rama que responde sirve el MISMO par bytes/`sha256`. Divergencia por rama: `0`/`7`.** ⇒ 🟢 **Primer dato duro contra la clase `bookworm`: la divergencia por rama es RARA, no sistémica. La nominación (b) de `p1072` queda ACOTADA, no cerrada —`7` fichas de `3.745`+— pero ya no hay que auditar el corpus entero a ciegas: `1` divergencia en `37` repositorios sondeados entre `p1072` y `p1073`.**

## El sustrato de la DECLARACIÓN DE ACCESIBILIDAD: **el verbo del deber es DECLARAR, así que el sustrato NO es el del generador — es el del COMPROBADOR QUE ALIMENTA LA AFIRMACIÓN. `9` filas reales, TODAS recuperadas del `archive/` y RE-MEDIDAS BYTE A BYTE, con `7` confirmaciones, `1` CORRECCIÓN MATERIAL y `1` licencia que GitHub reporta A MEDIAS** — añadido `p1074`

🔵 **Procedencia, y es la mitad del valor de este estante: las `9` filas NO se buscaron — se RECUPERARON.** Vienen de `P246` («*The Title II remediation pipeline*»), una receta que vivía **sólo** en `archive/2026-11-12-p787-pre-rewrite/compose-patterns.md` y que **ningún fichero vivo de esta KB mencionaba**. La nominación (a) de `p1073` llevaba **tres pases** pidiendo esta recuperación. **Se corrió, y pagó dos veces: devolvió la receta Y destapó un error de licencia que habría costado una decisión de arquitectura.**

| # | repo | ★ / forks | licencia LEÍDA (bytes / `sha256`) | papel en el plano | derivado cerrado |
|---|---|---|---|---|---|
| 1 | [`ocrmypdf/OCRmyPDF`](https://github.com/ocrmypdf/OCRmyPDF) | `35.512` / `2.485` | **MPL-2.0** · `16.725 B` / `1f256ecad192` | **El primer paso real, y el que casi nadie pone primero:** la mayor parte del material inaccesible de un centro es **PDF ESCANEADO**, que ningún comprobador puede ni leer hasta que esto corre | 🟢 **sí — MPL-2.0 es copyleft POR FICHERO: se puede invocar y enlazar sin contaminar el producto** |
| 2 | [`GoogleChrome/lighthouse`](https://github.com/GoogleChrome/lighthouse) | `31.335` / `9.814` | **Apache-2.0** · `11.358 B` / `cfc7749b96f6` — 🥇 **QUINTA CONFIRMACIÓN DEL PAR CANÓNICO DE LA FLOTA, CUARTA INDUSTRIA** | La puerta de CI: el comprobador que corre en cada despliegue y da la serie temporal | 🟢 **sí** |
| 3 | [`w3c/epubcheck`](https://github.com/w3c/epubcheck) | `2.010` / `459` | **BSD-3-Clause** · `LICENSE.md` `1.561 B` / `30639fa2b228` — **LEÍDA ENTERA por caer en la banda sospechosa; es BSD-3 de libro con TRES titulares (Adobe 2007, IDPF 2008, W3C 2017)** | Validez estructural de EPUB, que es el formato del material OER del sector | 🟢 **sí** |
| 4 | [`microsoft/accessibility-insights-web`](https://github.com/microsoft/accessibility-insights-web) | `964` / `187` | **MIT** · `1.092 B` / `46fd53997e81` (la línea de copyright va ANTES del título de la licencia) | Informe legible por un auditor humano — **el paso que se entrega, no el que se corre** | 🟢 **sí** |
| 5 | [`IBMa/equal-access`](https://github.com/IBMa/equal-access) | `789` / `111` | **Apache-2.0** · `11.362 B` / `9da592e47301` — **`4 B` POR ENCIMA del canónico; el diff prueba que TODO el exceso está en el APÉNDICE (`[yyyy] [name...]` → `2020 International Business Machines`, y `"[]"` → `"{}"`)** | Motor de reglas alternativo; su valor es ser un SEGUNDO dictamen independiente de `axe` | 🟢 **sí — rama por defecto `main-4.x`, NO `main`** |
| 6 | [`veraPDF/veraPDF-library`](https://github.com/veraPDF/veraPDF-library) | `354` / `55` | 🔴🔴 **DOBLE LICENCIA, Y GITHUB SÓLO REPORTA UNA.** Sirve **`LICENSE.GPL` `35.142 B` / `d62f065830aa` (GPL-3.0)** *y* **`LICENSE.MPL` `15.921 B` / `af175b9d96ee` (MPL-2.0)**. El campo de GitHub dice `GPL-3.0` a secas | **Conformidad PDF/UA** — la norma que una declaración sobre documentos tiene que nombrar | 🟢🔴 **SÍ, Y ESTO CORRIGE LA RECETA RECUPERADA: `P246` ordenaba «copyleft, úsese como paso CLI, NUNCA enlazado al producto». CON LA OPCIÓN MPL-2.0 SÍ SE PUEDE ENLAZAR. La receta prohibía una integración que la licencia permite** |
| 7 | [`ASUCICREPO/PDF_Accessibility`](https://github.com/ASUCICREPO/PDF_Accessibility) | `138` / `62` | **MIT** · `1.064 B` / `5086e7f96808` — **el SUELO de la banda MIT de la flota, confirmado** | Remediación de PDF a escala | 🟢 **sí — Y ES LA FILA QUE SE PONE PRIMERA EN UNA PROPUESTA: la publica el Cloud Innovation Center de Arizona State University, así que responde «¿lo ha hecho ya una universidad de verdad?» antes de que lo pregunten** |
| 8 | [`daisy/ace`](https://github.com/daisy/ace) | `102` / `32` | **MIT** · `LICENSE.txt` `1.073 B` / `1c70cf6f248b` | Informe de conformidad **EPUB Accessibility 1.1** — de los pocos comprobadores que emite ya un documento de CONFORMIDAD y no una lista de fallos | 🟢 **sí — pero el orden importa: su salida no es fiable sobre un EPUB estructuralmente inválido, así que va DESPUÉS de `epubcheck`** |
| 9 | [`manoj9788/mcp-axe`](https://github.com/manoj9788/mcp-axe) | `10` / `2` | **MIT** · `1.068 B` / `61e3a55325ff` | Barrido por LOTES de URLs sobre el catálogo de cursos: la única fila que toma una **LISTA** en vez de una página | 🟡 **sí, pero último empuje `2025-07-15`: la fila más rancia del estante** |

### 🥇🥇 El hallazgo de este estante: **RECUPERAR UNA RECETA DEL `archive/` SÍ PAGA, Y HAY QUE RE-MEDIRLA — CON TASA DE ERROR MEDIDA, `1` DE `9`**

- 🟢 **`7` de `9` filas CONFIRMADAS en tamaño y familia** contra lo que `P246` publicó (`mcp-axe` `1.068 B`, `PDF_Accessibility` `1.064 B`, `OCRmyPDF` MPL-2.0, `daisy/ace` en `LICENSE.txt`, `epubcheck` BSD-3, `accessibility-insights-web` con la concesión tras el copyright, `lighthouse` Apache-2.0).
- 🔴 **`1` de `9` CORREGIDA, y en la dirección CARA:** `veraPDF` es **GPL-3.0 *o* MPL-2.0**, y la receta recuperada ordenaba tratarla como copyleft fuerte. ⇒ ***!!! **UN ERROR DE LICENCIA QUE *PROHÍBE* LO PERMITIDO NO DISPARA NINGUNA ALARMA: no rompe nada, no genera incidente, sólo ENCARECE LA ARQUITECTURA PARA SIEMPRE Y EN SILENCIO. Es el error de licencia más difícil de detectar porque su síntoma es una decisión de diseño, no un fallo.*** !!!***
- ★★★ **Y LA REGLA QUE LO CAZÓ ES `1072-R1`, «NO PARES EN EL PRIMER `200`», CON LA INSTANCIA MÁS CONSECUENTE QUE LA FLOTA LE HA MEDIDO.** `LICENSE.GPL` precede a `LICENSE.MPL` en cualquier lista alfabética de nombres de licencia. **Una sonda que se detiene en el primer acierto lee GPL-3.0, coincide con lo que dice GitHub, pasa toda comprobación de coherencia — y publica una mitad.** ⇒ **Hasta hoy «no pares en el primer `200`» servía para no declarar ausencias falsas. Ahora sirve para algo peor: NO DECLARAR *LICENCIAS* FALSAS. Las dos mitades de una doble licencia son dos ficheros, y el campo SPDX de GitHub reporta UNA.**
- 🔵 **Consecuencia de protocolo, `1074-R3`: tras recuperar material del `archive/`, RE-LEER TODA LICENCIA ANTES DE REPUBLICARLA.** Coste medido: `9` repos, `~1` minuto de sondas. Rendimiento medido: `1` corrección material sobre `354★`. **No se republica una licencia heredada; se republica una licencia LEÍDA.**

## El sustrato de la COPIA EN FORMATO ACCESIBLE: **el verbo del deber es PODER, así que el sustrato NO es el del cumplimiento — es el de la IMPRENTA. `12` filas reales, `210.176★`, y `0` nombran el tratado** — añadido `p1075`

> **Ordenado por estrellas, porque lo que se mide aquí es la INVERSIÓN INVERTIDA: el tier que ejecuta la excepción es gigantesco y el que la conoce está vacío.**

🥇🥇🥇 **LA INVERSIÓN DE TIER MÁS EXTREMA QUE HA MEDIDO ESTA KB, Y ES UN CERO LIMPIO.** Sustrato que **EJECUTA** la copia en formato accesible: **`210.176★`, `12` filas, todas vivas al `2026-12-08`**. Tier que **NOMBRA** el instrumento que la vuelve lícita: **`0` repositorios, `0★`**.

⇒ ***!!! **Y LA CAUSA NO ES LA DE LOS PLANOS ANTERIORES DE ESTA KB. Aquí la norma no es ignorada por lejana ni por nueva: es ignorada porque NO EXIGE NADA. Marrakech es una EXCEPCIÓN al derecho de autor — concede una LIBERTAD. Un repositorio no implementa una libertad: la usa. Por eso la imprenta tiene 210.176 estrellas y el tratado cero, y por eso el cero NO es un defecto del ecosistema.*** !!!

| Pieza | Repo | Licencia (leída byte a byte) | `★` | Papel en la tubería |
|---|---|---|---|---|
| **Tesseract OCR** | https://github.com/tesseract-ocr/tesseract | **Apache-2.0** · `11.358 B`/`cfc7749b96f6` | `77.831` | El libro de papel → texto. **Entrada de la tubería.** Canónico. |
| **pdf.js** | https://github.com/mozilla/pdf.js | **Apache-2.0** · `10.174 B`/`0d542e0c8804` | `54.255` | Render y extracción de PDF. ⚠️ **APÉNDICE AUSENTE** (`−1.184 B`): concede IGUAL. |
| **OCRmyPDF** | https://github.com/ocrmypdf/OCRmyPDF | **MPL-2.0** · `16.725 B`/`1f256ecad192` | `35.520` | PDF escaneado → PDF con capa de texto. 🟢 **Copyleft DÉBIL: enlazable desde producto cerrado.** |
| **calibre** | https://github.com/kovidgoyal/calibre | **GPL-3.0** · `35.149 B`/`3972dc9744f6` | `26.649` | Conversión de formatos (→ EPUB). 🔴 Copyleft fuerte: **servicio que se llama, no dependencia que se empaqueta.** |
| **Open Library** | https://github.com/internetarchive/openlibrary | **AGPL-3.0** · `34.523 B`/`0d96a4ff68ad` | `7.007` | El CATÁLOGO: qué obra es, qué edición, qué ISBN. **Resuelve la identidad de la obra.** |
| **Thorium Reader** | https://github.com/edrlab/thorium-reader | **BSD-3-Clause** · `1.506 B`/`e95e504f4268` | `2.977` | El lector de escritorio del beneficiario. 🟢 **El permisivo más maduro del tier.** |
| **NVDA** | https://github.com/nvaccess/nvda | **GPL-2.0-or-later** · `53.408 B`/`59380ebf6a04` | `2.704` | Lector de pantalla. ⚠️ GitHub reporta **`NOASSERTION`**; el fichero concede. |
| **EPUBCheck** | https://github.com/w3c/epubcheck | **BSD-3-Clause** · `1.561 B`/`30639fa2b228` | `2.010` | Valida que el EPUB producido **es** un EPUB. 🔵 **Tres titulares apilados: Adobe 2007, IDPF 2008, W3C 2017 — la licencia guarda la cadena de custodia del formato.** |
| **EPUB specs** | https://github.com/w3c/epub-specs | 🔴 **PUNTERO de `167 B`** · `232da9c6c2b9` | `405` | La NORMA de accesibilidad de EPUB. **El fichero no concede: es una URL.** Ver abajo. |
| **liblouis** | https://github.com/liblouis/liblouis | ⚠️ **DOS FICHEROS**: `COPYING` **GPL-3.0** `35.147 B`/`8ceb4b9ee5ad` + `COPYING.LESSER` **LGPL-2.1** `26.530 B`/`dc626520dcd5` | `362` | **Traducción a braille.** La pieza sin sustituto. Ver abajo: **la mitad enlazable.** |
| **veraPDF** | https://github.com/veraPDF/veraPDF-library | **GPL-3.0** `35.142 B`/`d62f065830aa` **o MPL-2.0** `15.921 B`/`af175b9d96ee` | `354` | Valida PDF/UA. 🟢 **Heredado de `p1074` y RE-MEDIDO: la opción MPL SÍ se puede enlazar.** |
| **Ace by DAISY** | https://github.com/daisy/ace | **MIT** · `1.073 B`/`1c70cf6f248b` | `102` | Comprobador de accesibilidad de EPUB del DAISY Consortium. 🟢 **El permisivo del oficio.** |

**`12` filas reales, `12` vivas, `12` con concesión LEÍDA.** `2` Apache-2.0, `2` BSD-3, `2` GPL-3.0, `1` AGPL-3.0, `1` GPL-2.0+, `1` MPL-2.0, `1` MIT, `1` doble (GPL-3.0 + LGPL-2.1), `1` puntero.

### 🥇 La pieza que decide la arquitectura: **`liblouis` sirve DOS licencias, y la mitad buena es la LGPL**

`liblouis` es el traductor a braille y **no tiene sustituto abierto en este censo**. Sirve
`COPYING` (**GPL-3.0**, `35.147 B`) *y* `COPYING.LESSER` (**LGPL-2.1**, `26.530 B`).

⇒ 🟢 **CONSECUENCIA COMERCIAL, Y ES LA QUE SALVA EL ENCARGO: con la rama LGPL-2.1 la biblioteca se
ENLAZA desde código propietario.** Un «liblouis = GPL-3.0 ⇒ no se puede» —que es lo que devuelve
la etiqueta SPDX de GitHub— **habría tirado la única pieza irreemplazable del plano.** 🔵 Y lo
confirma desde el otro lado `brailleapps/dotify-cli` (**LGPL-2.1**, `26.525 B`/`814cf1a7e79d`,
`5★`, último empuje **2019-10-21**): el oficio del braille eligió LGPL, no GPL. ⚠️ **`dotify-cli`
lleva siete años sin tocarse: está en la tabla como prueba de la familia de licencia, NO como
recomendación.**

### 🔴 QUINTA FORMA, confirmada con un espécimen nuevo: **la norma del plano concede por una URL de `167 B`**

`w3c/epub-specs/LICENSE.md` son **`167 B`** y su contenido completo es:
*«All documents in this Repository are licensed by contributors under the [W3C Software and
Document License](…)»*. ⇒ **La concesión NO está en el repositorio.** Por eso GitHub dice
`NOASSERTION`. 📌 **Y es el texto que DEFINE la accesibilidad de EPUB: para saber qué se puede
hacer con la norma hay que salir a buscar una página de un tercero.**

### 🔴🔴 OCTAVA FORMA DE FICHERO DE LICENCIA (`p1074` cerró en la séptima): **EL AÑADIDO QUE CONCEDE MÁS, y está en la LMS más grande del plano**

`openedx/edx-platform` sirve **AGPL-3.0 con `+614 B` APPENDIDOS** (`35.136 B`/`e12d78569742`
frente a `34.523 B` del AGPL canónico). El añadido dice, literalmente, que *«any public,
independently available web service offered over the network and communicating with edX's
copyrighted works by any form of inter-service communication, including but not limited to Remote
Procedure Call (RPC) interfaces, is not a work based on our copyrighted work»*, y que el
*Corresponding Source* **no** incluye el código de los servicios que sólo la sirven.

⇒ ***!!! **OPEN EDX ES MÁS PERMISIVO QUE SU ETIQUETA. Un servicio propietario puede HABLAR con
Open edX por RPC sin que la AGPL se lo tragüe. La regla habitual —«AGPL ⇒ no lo toques desde un
SaaS cerrado»— es FALSA aquí, y lo es por 614 bytes que ninguna etiqueta SPDX muestra.*** !!!

📌 **Y es un FALSO NEGATIVO que mi propio oráculo cometió antes de arreglarlo** (`1075-R1`): la
primera versión del normalizador cortaba todo tras `END OF TERMS AND CONDITIONS` y daba el MISMO
`grant_id` a los cuatro AGPL del plano. **Borraba exactamente la cláusula que decide.** Arreglado,
probado, y el ejecutable lo imprime: `compose/code/p1075-licence-identity`.

⚠️ **Y resuelve un conflicto de fuentes del material, en la dirección contraria a la mayoría:**
una fuente comercial lista Open edX como **Apache-2.0** y dos como **AGPL-3.0**. **Leído el
fichero: es AGPL-3.0.** La fuente de Apache está simplemente equivocada. **Conflicto DISUELTO por
lectura del artefacto, no registrado.**

### ⚠️ Ausencias PROBADAS, no supuestas: el DAISY Pipeline no trae concesión

`15` sondas de ruta por repo (`LICENSE`, `.txt`, `.md`, `COPYING`, `NOTICE`, `LICENCE`,
`doc/LICENSE`, `README.md`, …) por `raw.githubusercontent.com`, **estado HTTP, nunca longitud de
cuerpo**:

| Repo | `★` | Sondas | Con `200` | Veredicto |
|---|---|---|---|---|
| `daisy/pipeline` | `25` | `15` | `1` (sólo `README.md`) | 🔴 **SIN CONCESIÓN en la raíz** |
| `daisy/pipeline-assembly` | `7` | `15` | `1` (sólo `README.md`) | 🔴 **SIN CONCESIÓN en la raíz** |
| `daisy/obi` | `13` | `15` | **`0`** | 🔴 **Ni licencia NI README en la raíz** |
| `daisy/ace-core` | n/d | `15` | `2` (`LICENSE.txt`, `README.md`) | 🟢 **SÍ tiene** — la API no lo indexa |

⇒ 🔴 **El DAISY Pipeline 2 es la cadena de conversión de referencia del oficio y sus repos
principales no publican concesión en la raíz.** 📌 **Antes de proponerlo, pedirla por *issue*: es
barato y desbloquea el único orquestador maduro del plano.** ⚠️ **`daisy/obi` con `0`/`15` y
`master` confirmado por `git ls-remote --symref`: la ausencia NO es un alias `HEAD` mal resuelto.**

### 🟢 Instrumento: `daisy/epub-checker` está MUERTO, y el canal que lo dice es el código de salida

`git ls-remote -h … >/dev/null 2>&1; e=$?` → **`128`**, igual que los tres controles inventados
(`gmilano/NOT-REAL-aaa`, `daisy/this-does-not-exist`, `w3c/zzz-nope`). **Las otras `44` URL
escritas en este pase dieron `0`: `44` VIVAS, `0` MUERTAS.**

🔴 **Y el `422` de `gh api search/repositories` NO significa «no existe».** Cinco repos
(`daisy/ace-core`, `readium/r2-shared-js`, `readium/readium-css`, `openedx/edx-platform`,
`daisy/pipeline-mod-braille`) devuelven *«cannot be searched»* y **están vivos**: el índice de
búsqueda no los tiene. 📌 **`422` del índice ⇒ cambiar de canal, no concluir ausencia.**
🔴 **`curl -sI` sigue siendo canal muerto, séptimo pase consecutivo, y el prompt lo sigue
prescribiendo.** Forma usada: `curl -s -o FILE -w '%{http_code}'`.

### 🗑️ Archivados, dichos para que nadie los recomiende

- 🔴 **`readium/readium-js` (`389★`, BSD-3-Clause) está `archived=true`, último empuje
  `2022-04-11`.** Sale alto por estrellas y **está muerto**. El vivo es `edrlab/thorium-reader`.
- 🔴 **`benetech/Diagram` (`3★`) `archived=true`, `2011-04-22`.** Es del DIAGRAM Center y es el
  artefacto temáticamente MÁS exacto del plano (descripciones de imagen para libros de texto).
  **Quince años sin tocar.** 🔵 **Su compañero `asakusuma/ImageDescService` está vivo pero
  `2013-07-19` y SIN licencia.**

📌 **Confirma por tercera vía la regla heredada: `archived` es un booleano gratis y las estrellas no
se depre­cian. LEERLO antes de recomendar.**

## El sustrato de la ATESTACIÓN DE LA CREDENCIAL ACADÉMICA: **el verbo del deber es ACEPTAR, así que el sustrato NO es el del emisor — es el de la ORGANIZACIÓN QUE PUBLICA LA NORMA Y SU PROPIA IMPLEMENTACIÓN. `83` repos de un solo dueño, medidos uno a uno** — añadido `p1076`

> **Ordenado por estrellas dentro de cada mitad, porque en este plano el reparto de
> estrellas ES el hallazgo:** la Comisión Europea publica **`83` repositorios** y el
> primero por adopción no concede software — concede un **documento**.

### El dueño es la propia autoridad: `eu-digital-identity-wallet`, `83` repos

🥇🥇 **DOS PLANOS DENTRO DE UNA SOLA ORGANIZACIÓN, Y MEZCLARLOS CORROMPE LA MEDIDA.**

| Prefijo | Repos | ★ | Qué es |
|---|---|---|---|
| `eudi-*` | 69 | **1.907** | El wallet de identidad — el plano de este pase |
| `av-*` | 14 | **480** | **Verificación de EDAD**, que es OTRO deber |

⚠️ **El segundo repo por estrellas de toda la organización (`av-app-android-wallet-ui`,
`310★`) NO es el wallet de identidad: es la app de verificación de edad.** Un censo de
«la organización del wallet de la UE» que no separe el prefijo atribuye `310★` al plano
equivocado. 🔵 **Y la verificación de edad es tema educativo por derecho propio
(menores): queda NOMINADA como vértice décimo, con el censo ya anclado aquí.**

### El reparto de licencias de los `83`, y es el revés de lo que parece

| Licencia | Repos | % repos | ★ | % ★ |
|---|---|---|---|---|
| Apache-2.0 | 63 | **75,9 %** | 647 | **27,1 %** |
| NOASSERTION | 5 | 6,0 % | **906** | **38,0 %** |
| EUPL-1.2 | 5 | 6,0 % | 684 | 28,7 % |
| NONE (sin fichero) | 10 | 12,0 % | 150 | 6,3 % |
| **Total** | **83** | 100 % | **2.387** | 100 % |

⇒ ***!!! **LA COMISIÓN EUROPEA ES PERMISIVA DONDE NO IMPORTA Y ES ILEGIBLE DONDE SÍ.
`63` de `83` repos son Apache-2.0 y sólo reúnen el `27 %` de la adopción; el `44 %` de
las estrellas está en los `15` repos que NO declaran licencia de forma legible por una
máquina (`NOASSERTION` + `NONE`).*** !!!

### El sustrato propiamente dicho: `14` filas reales, todas vivas, `9` con concesión leída byte a byte

| Pieza | Repo | Licencia (leída byte a byte) | ★ | Papel |
|---|---|---|---|---|
| ARF (marco de referencia) | https://github.com/eu-digital-identity-wallet/eudi-doc-architecture-and-reference-framework | 🔴 **CC-BY-4.0 POR PUNTERO**, `249 B`/`642eba3b157b` | **783** | **El #1 del plano, y NO ES SOFTWARE.** Es el documento normativo contra el que todos construyen |
| EUDI Wallet Android | https://github.com/eu-digital-identity-wallet/eudi-app-android-wallet-ui | **EUPL-1.2** `13.961 B`/`7fe97aa18fcf` | 245 | App de referencia. 🔴 Recíproca |
| NL Wallet | https://github.com/MinBZK/nl-wallet | 🔴 **REUSE/dep5** `478 B`/`b0daf09c55c9`: EUPL + CC0 + carve-out `non-free` | 279 | El wallet del **Estado neerlandés**, el nacional más adoptado |
| W3C VC Data Model | https://github.com/w3c/vc-data-model | 🔴 **PUNTERO** `167 B`/`232da9c6c2b9` | 376 | 🟢 **BYTE-IDÉNTICO al puntero de `w3c/epub-specs` que ancló `p1075`.** Otro plano, el mismo fichero. **NO concede nada** |
| ACA-Py | https://github.com/openwallet-foundation/acapy | Apache-2.0 `11.402 B`/`177aa43a6265` | 495 | El agente de credenciales más adoptado |
| Credo-TS | https://github.com/digital-credential-frameworks/credo-ts | Apache-2.0 `11.606 B`/`3821bd64c075` | 364 | El fichero de licencia **más grande** del plano |
| walt.id identity | https://github.com/walt-id/waltid-identity | Apache-2.0 `11.357 B`/`c71d239df917` | 332 | 🟢 **Constante canónica de `p1073` reproducida por un dueño NUEVO** |
| Open Badges spec | https://github.com/1EdTech/openbadges-specification | 🔴 **SIN FICHERO**, ausencia probada con `19` sondas | 206 | El estándar de la insignia educativa |
| Bifold Wallet | https://github.com/digital-credential-frameworks/bifold-wallet | Apache-2.0 | 203 | Wallet de titular |
| EUDI OpenID4VCI (JVM) | https://github.com/eu-digital-identity-wallet/eudi-lib-jvm-openid4vci-kt | Apache-2.0 | 48 | El protocolo de EMISIÓN |
| EUDI PID Issuer | https://github.com/eu-digital-identity-wallet/eudi-srv-pid-issuer | Apache-2.0 | 43 | Emisor de la identidad base |
| EUDI SD-JWT (JVM) | https://github.com/eu-digital-identity-wallet/eudi-lib-jvm-sdjwt-kt | Apache-2.0 `9.425 B`/`30251107b551` | 28 | **Divulgación selectiva** — la pieza que permite enseñar el título sin enseñar la fecha de nacimiento |
| Open Attestation | https://github.com/Open-Attestation/open-attestation | Apache-2.0 `11.370 B`/`3a932454c909` | 64 | 🔴🔴 **ARCHIVADO** |
| ELMO schemas | https://github.com/emrex-eu/elmo-schemas | 🔴 **DOBLE**: MIT `1.061 B`/`c0d72c9b75d3` + **EUPL-1.2** `13.793 B`/`49f835998322` | 15 | El esquema educativo europeo |

### 🔴🔴 SEIS REPOSITORIOS ARCHIVADOS DENTRO DE LA IMPLEMENTACIÓN DE REFERENCIA DE LA UE, A `16` DÍAS DEL VENCIMIENTO

| Repo | ★ | Último `push` |
|---|---|---|
| https://github.com/eu-digital-identity-wallet/eudi-lib-android-iso18013-data-transfer | 11 | `2026-06-05` |
| https://github.com/eu-digital-identity-wallet/eudi-lib-android-wallet-document-manager | 8 | `2026-06-05` |
| https://github.com/eu-digital-identity-wallet/eudi-lib-jvm-presentation-exchange-kt | 6 | `2026-04-09` |
| https://github.com/eu-digital-identity-wallet/av-srv-web-verifier-endpoint-23220-4-kt | 4 | `2026-01-26` |
| https://github.com/eu-digital-identity-wallet/eudi-lib-ios-presentation-exchange-swift | 3 | `2025-10-24` |
| https://github.com/eu-digital-identity-wallet/eudi-lib-jvm-trust-manager-kt | 0 | `2025-01-16` |

📌 **`presentation-exchange` está archivado en las DOS plataformas (JVM e iOS).** Es la
pieza que decide **qué** se pide y **qué** se entrega en una presentación. Archivada en
ambas no significa abandonada: significa **absorbida** — y el integrador tiene que
averiguar por dónde, porque el repo no lo dice.

### 🔴🔴 Y EL CASO MÁS GRAVE DEL PASE ESTÁ FUERA DE EUROPA: UN SISTEMA NACIONAL SOBRE UN SUSTRATO ÍNTEGRAMENTE ARCHIVADO

La organización **`Open-Attestation` tiene los `10` repositorios medidos con
`archived=true`**, sin excepción:

| Repo | ★ | Último `push` |
|---|---|---|
| https://github.com/Open-Attestation/open-attestation | 64 | `2025-03-04` |
| https://github.com/Open-Attestation/document-store | 27 | `2025-01-07` |
| https://github.com/Open-Attestation/open-attestation-cli | 18 | `2024-10-16` |
| https://github.com/Open-Attestation/token-registry | 14 | `2024-06-21` |
| https://github.com/Open-Attestation/ethers-contract-hooks | 11 | `2023-08-24` |
| https://github.com/Open-Attestation/adr | 10 | `2025-03-11` |
| https://github.com/Open-Attestation/oa-verify | 7 | `2025-09-19` |
| https://github.com/Open-Attestation/verify-ui | 7 | `2025-06-19` |
| https://github.com/Open-Attestation/decentralized-renderer-react-template | 7 | `2024-09-06` |
| https://github.com/Open-Attestation/schemata | 5 | `2024-08-05` |

Y **encima de ese sustrato corre OpenCerts, el sistema nacional de certificados
académicos de Singapur**, cuya propia organización **sigue viva**:
`OpenCerts/opencerts-website` tiene `push 2026-12-07` — **ayer**.

⇒ ***!!! **UN SISTEMA NACIONAL DE EDUCACIÓN CON EL FRENTE MANTENIDO AYER Y EL MOTOR
CRIPTOGRÁFICO ÍNTEGRAMENTE ARCHIVADO. Ninguna métrica del artefacto lo delata: hay que
leer `archived` EN LA DEPENDENCIA, no en el artefacto.*** !!!

📌 **AMPLÍA LA REGLA HEREDADA.** `p1075` cerró con «`archived` es un booleano gratis:
LEERLO antes de recomendar una plataforma». **Este pase añade el segundo salto: leerlo
también en lo que la plataforma IMPORTA.** OpenCerts aprueba la regla de `p1075` y
suspende la de `p1076`.

### Lo que NO se midió

- ⚠️ **NO se leyó el fichero de licencia** de `bifold-wallet`, `one-wallet`,
  `hyperledger-identus/cloud-agent`, `sphereon-opensource/SSI-SDK`,
  `eudi-lib-jvm-openid4vci-kt`, `eudi-srv-pid-issuer` ni `OpenCerts/*`. Están
  etiquetados, no leídos. **Queda nominado.**
- ⚠️ **NO se midió** la EUPL-1.2 en sus **23 versiones lingüísticas**, todas igualmente
  auténticas en derecho. Es el próximo golpe al instrumento de huella de esta flota y no
  se pudo ejecutar: los dominios de la UE siguen bloqueados en este entorno.
- 🔴 **NO hay ninguna fila de origen LATAM en este sustrato**, y no por falta de deber:
  es la única región con obligación de EMISIÓN en vigor (ver `intel/market.md`).

## El sustrato de la VERIFICACIÓN DE LA EDAD: **cuatro constantes de licencia nuevas o reproducidas, y la MIT llega a `11` titulares independientes a través de DOS industrias** — añadido `p1077`

Normalización heredada sin cambios (borrar líneas `^\s*[Cc]opyright`, colapsar espacio, `md5`, prefijo de 12). **Todas las cifras de abajo salen de LEER EL FICHERO**, nunca del campo `spdx_id` de la API.

| Familia | Normalizado | Huella | Titulares independientes medidos | Formas crudas |
|---|---|---|---|---|
| **MIT** | `1.032` | **`745e05f91f85`** | 🥇 **`4` NUEVOS aquí** + `7` de `technology-pase32` = **`11` en dos industrias** | `1.066` / `1.072` / `1.079` / `1.094` |
| **GPL-3.0** | `34.041` | **`c1806a92d806`** | 🟢 **`3` (Moodle, Chamilo, ILIAS) — NUEVA para esta KB** | `35.147` en las tres, **idéntico** |
| **AGPL-3.0** | `33.447` | **`4ad9e6f3b0d3`** | 🟢 **`2` (Instructure, Frappe) — NUEVA para esta KB** | `34.520` / `33.893` (**Δ`627`**) |
| **Apache-2.0** | `10.056` | `b529026153b1` | Reproducida de `technology-pase32` en titular de `education` | `11.357` |

**Las filas MIT, con la URL y el tamaño crudo que las distingue:**

| Repo | Licencia leída | ★ | Papel |
|---|---|---|---|
| https://github.com/safytech/ulearn | MIT `1.066 B`/`745e05f91f85` | 701 | LMS en Laravel + ReactJS. **La fila permisiva #1 real del plano de plataformas** |
| https://github.com/academico-sis/academico | MIT `1.094 B`/`745e05f91f85` | 417 | 🥇 **Gestión escolar en Laravel + Filament. `push 2026-12-09` — HOY.** El SIS permisivo vivo |
| https://github.com/jcputney/scorm-again | MIT `1.072 B`/`745e05f91f85` | 371 | **Runtime SCORM en JavaScript.** La capa de interoperabilidad, no la plataforma |
| https://github.com/openfun/richie | MIT `1.079 B`/`745e05f91f85` | 319 | CMS para portales educativos. Titular *France Université Numérique* |
| https://github.com/eu-digital-identity-wallet/av-lib-android-zkp-age-icao | Apache-2.0 `11.357 B`/`b529026153b1` | 20 | ZKP de edad contra el chip ICAO del pasaporte |

⇒ ***!!! **CUATRO TAMAÑOS CRUDOS DISTINTOS (`1.066`–`1.094`, rango `28 B`) Y UNA SOLA HUELLA NORMALIZADA. Los `28` bytes de diferencia son ÍNTEGRAMENTE la línea de copyright —titular y año— que la normalización borra. Es la demostración más limpia que esta KB tiene de que el verificador de «misma licencia» es la HUELLA NORMALIZADA y no `diff` ni el tamaño.*** !!! 📌 **Y la MIT `1.032`/`745e05f91f85` pasa a ser la constante más firme de la flota: `11` titulares independientes, `technology` + `education`, byte-idénticos tras normalizar.**

### 🔴🔴 Un detector MÍO salió mal y lo cacé antes de publicar: **`grep Affero` NO distingue AGPL de GPL**

Monté el discriminador obvio —buscar la palabra `Affero` en el fichero— y dio **`AGPL=True` en los `5` ficheros**, incluidos los **tres GPL-3.0**. La causa, leída del propio texto:

| Fichero | Familia real | Título de su §13, leído |
|---|---|---|
| Moodle / Chamilo / ILIAS | GPL-3.0 | `13. Use with the GNU Affero General Public License.` |
| Canvas / Frappe LMS | AGPL-3.0 | `13. Remote Network Interaction; Use with the GNU Genera…` |

**La GPL-3.0 NOMBRA a la Affero en el título de su §13**, porque ahí es donde autoriza enlazar con código AGPL. ⇒ ***!!! **UN `grep Affero` ACIERTA `5` DE `5` Y POR TANTO SU INFORMACIÓN ES CERO, exactamente como el `curl -sI` que esta flota declara muerto desde hace ocho pases. El discriminador que SÍ funciona es la frase `Remote Network Interaction`: `2` de `2` en AGPL y `0` de `3` en GPL, con control en los dos sentidos.*** !!! 📌 **§171: para separar dos licencias de la MISMA familia hay que buscar la CLÁUSULA QUE UNA TIENE Y LA OTRA NO, nunca el NOMBRE de la licencia — que aparece en las dos por razones de compatibilidad.**

### 🥇🥇🥇 La EUPL-1.2 multilingüe: **`p1076` la creía bloqueada, y el canal estaba abierto — pero mi primera medición dio CUATRO CEROS FALSOS**

`p1076` nominó medir la EUPL-1.2 en sus **23 versiones lingüísticas** (todas igualmente auténticas en derecho) y lo dio por imposible: «no se pudo ejecutar: los dominios de la UE siguen bloqueados». **No hacía falta la UE: están en código comiteado.** Pero la primera pasada:

| Consulta | Primera pasada (sin diacríticos) | Segunda pasada (con diacríticos) |
|---|---|---|
| `"Licencia Pública de la Unión Europea"` | **`0`** | **`382`** |
| `"Licence Publique de l'Union européenne"` | **`0`** | **`414`** |
| `"Licenza Pubblica dell'Unione europea"` | — | **`195`** |
| `"Europäische Union Public Licence"` | **`0`** | `12` ⚠️ **no fiable, cadena probablemente errónea** |
| `"EUROPEAN UNION PUBLIC LICENCE v. 1.2"` (control +) | `15.808` | `15.808` |
| control negativo inventado | `0` | `0` |

⇒ ***!!! **ESCRIBÍ LAS CONSULTAS SIN ACENTOS Y OBTUVE CEROS LIMPIOS SOBRE POBLACIONES DE CENTENARES. El cero de un término de-acentuado es INDISTINGUIBLE de una ausencia real: mismo valor, mismo formato, y el control positivo en inglés SEGUÍA FUNCIONANDO, así que la sonda parecía sana. Si lo hubiera publicado, esta KB afirmaría que los textos no ingleses de la EUPL no están comiteados en ningún sitio, cuando están en `382`, `414` y `195` repos.*** !!! 📌 **§173, y es la regla más transferible del pase: EN UN CORPUS CON DIACRÍTICOS, UN CONTROL POSITIVO EN INGLÉS NO VALIDA UNA CONSULTA ACENTUADA. El control tiene que llevar los MISMOS bytes no-ASCII que la consulta que se quiere creer.** 🟢 **Y el hallazgo sustantivo que sobrevive: la predicción de `p1076` se CONFIRMA — ≥`4` secuencias canónicas de bytes medidas para UNA sola licencia, todas auténticas en derecho ⇒ el par `(bytes, huella)` de esta flota se rompe POR DISEÑO en la EUPL.** ⚠️ **`19` lenguas sin medir y la alemana mal medida (`G1077-7`).**

### Lo que NO se midió

- ⚠️ **`openeducat/openeducat_erp` (`919★`, `NOASSERTION`) y `OS4ED/openSIS-Classic` (`355★`, ninguna): `1.274★` de licencia ILEGIBLE** en el tier de plataformas, y **no leí sus ficheros** (`G1077-13`).
- ⚠️ **El fichero de licencia de `av-doc-technical-specification`** (`99★`, `NOASSERTION`), el repo #2 del plano (`G1077-3`).
- 🟢 **Confirmado con control, no heredado: `1EdTech/openbadges-specification` (`206★`) NO tiene fichero de licencia.** `6` rutas (`LICENSE`, `LICENSE.md`, `LICENCE`, `COPYING`, `LICENSE.txt`, `license`) → **`404` las seis**, con control en el mismo repo `README.md` → **`200`, `2.604 B`**. `p1076` lo observó; queda reproducido por otra vía.
- 🔴 **`edx-platform` NO es medible por el mejor canal de esta KB** y lo declaro sin resolver: `edx/edx-platform` y `openedx/edx-platform` resuelven ambos (`exit=0`) con **HEAD DISTINTO** (`0d3babac35c5` vs `e6d65a85f167`) y `search/repositories repo:` devuelve `0`/error para ambos. **No es un traspaso —los sha difieren— y no afirmo qué es** (`G1077-6`).

## El sustrato de la LICENCIA ILEGIBLE: **`1.827★` del tier de plataformas estaban marcados «sin licencia determinable» y `1.472★` de ellos tienen licencia PERFECTAMENTE legible en el fichero; sólo `355★` son ausencia real** — añadido `p1078`

**La regla de este sustrato: el campo `license.spdx_id` y el fichero `LICENSE` son DOS fuentes distintas, y cuando discrepan la que vale en derecho es el fichero.** Las `4` discrepancias que leí byte a byte:

| repo | ★ | metadato API | el fichero dice | bytes | norm / huella |
|---|---|---|---|---|---|
| `github.com/OpenOLAT/OpenOLAT` | `454` | `NOASSERTION` | **Apache-2.0 `§1`-`9`** | `10.982` | `9.645` / `8dee0d6f762a` |
| `github.com/openeducat/openeducat_erp` | `919` | `NOASSERTION` | **LGPL-3.0** | `8.241` | `7.832` / `77693175841d` |
| `github.com/eu-digital-identity-wallet/av-doc-technical-specification` | `99` | `NOASSERTION` | **CC-BY-4.0** | `227` | licencia de CONTENIDO |
| `github.com/OS4ED/openSIS-Classic` | `355` | `None` | **ausente, ausencia PROBADA** | — | `16` sondas sin `200` |

**El sustrato permisivo real, con OpenOLAT dentro por primera vez.** `5` filas, licencia verificada, vivacidad por `exit` de `ls-remote`:

| repo | ★ | licencia | lenguaje | push | papel |
|---|---|---|---|---|---|
| `github.com/safytech/ulearn` | `701` | MIT | PHP | `2026-03-10` | LMS ligero |
| `github.com/OpenOLAT/OpenOLAT` | `454` | **Apache-2.0 (por fichero)** | Java | **`2026-12-10`** | **LMS institucional completo: QTI, SCORM, IMSCP, evaluación** |
| `github.com/academico-sis/academico` | `417` | MIT | PHP | `2026-12-09` | gestión académica |
| `github.com/jcputney/scorm-again` | `371` | MIT | TypeScript | `2026-12-08` | runtime SCORM/AICC/xAPI |
| `github.com/openfun/richie` | `319` | MIT | Python | `2026-12-10` | portal de catálogo de cursos |

🟢 **OpenOLAT es la ÚNICA de las cinco que es una plataforma institucional completa; las otras cuatro son piezas.** ⇒ ***!!! **El «no hay LMS permisivo serio» que esta KB venía publicando era un artefacto de un campo de metadatos. Hay uno, en Java, con QTI y SCORM nativos, empujado hoy, y bajo términos Apache-2.0 que Globant puede bifurcar y servir sin publicar nada.*** !!!

**El sustrato copyleft, para el contraste.** `6` filas, licencia del campo (coherente con el fichero en las `6`):

| repo | ★ | licencia | disparo |
|---|---|---|---|
| `github.com/moodle/moodle` | `7.703` | GPL-3.0 | DISTRIBUIR |
| `github.com/instructure/canvas-lms` | `6.946` | AGPL-3.0 | **SERVIR** (`§13 Remote Network Interaction`) |
| `github.com/frappe/lms` | `3.477` | AGPL-3.0 | **SERVIR** |
| `github.com/chamilo/chamilo-lms` | `1.054` | GPL-3.0 | DISTRIBUIR |
| `github.com/francoisjacquet/rosariosis` | `660` | GPL-2.0 | DISTRIBUIR |
| `github.com/ILIAS-eLearning/ILIAS` | `514` | GPL-3.0 | DISTRIBUIR |

📌 **Aritmética del titular: copyleft `20.354★` : permisivo `1.808★` = `11,26 : 1` (reproduce el `11,2 : 1` de `p1077`, y su `1.808` EXACTO). Con OpenOLAT: `20.354 : 2.262 = 9,00 : 1`. Leer UN fichero movió el titular un `20,1 %`.** ⚠️ **Y `openeducat_erp` (`919★`, LGPL-3.0) no cabe en ninguno de los dos: copyleft DÉBIL, disparo por ENLACE. Son TRES categorías, no dos.**

🟢 **Constantes: Apache-2.0 canónica `11.357` raw / `10.056` norm / `b529026153b1` reproducida por TERCERA industria** (`technology-pase32`, `p1077`, `p1078`). ⚠️ **`www.gnu.org` responde `403` por política de red de esta sesión (`connect_rejected`), así que los textos canónicos de GPL-3.0 y LGPL-3.0 NO los pude anclar contra el original del FSF; la identificación de la LGPL de OpenEduCat se apoya en sus propias rúbricas internas, no en un diff contra el canon (`G1078-5`).**


## El sustrato del REGISTRO AUTOMÁTICO: **el verbo del deber es CONSERVAR, así que el sustrato NO es el del cumplimiento — es el de la OBSERVABILIDAD, y está `271 : 1` por encima del lado obligado** — añadido `p1079`

**El método de `p1076` aplicado al duodécimo vértice.** El verbo del deber
selecciona la mitad del tier. Aquí hay **dos** verbos en artículos distintos:
**EMITIR** (art. 12, el proveedor diseña la capacidad) y **CONSERVAR** (art. 19 y
art. 26(6), proveedor y responsable del despliegue guardan ≥ 6 meses). El
sustrato existente es casi todo del lado de EMITIR, porque la observabilidad de
LLM se construyó por razones de ingeniería años antes de que hubiera un deber.

### El lado de EMITIR — el sustrato que sí existe

| Repo | ★ | Licencia | Papel en el plano |
|---|---|---|---|
| [`langfuse/langfuse`](https://github.com/langfuse/langfuse) | `38.475` | `NOASSERTION` (`API`) | Observabilidad y trazado de LLM. **Publica una guía propia de «EU AI Act record-keeping»**, o sea reconoce el plano explícitamente. |
| [`Arize-ai/phoenix`](https://github.com/Arize-ai/phoenix) | `12.618` | `NOASSERTION` (`API`) | Trazado y evaluación de LLM. |
| [`traceloop/openllmetry`](https://github.com/traceloop/openllmetry) | `7.571` | `Apache-2.0` (`API`) | Instrumentación OpenTelemetry para LLM. **Permisiva y grande: la base natural del emisor.** |
| [`openlit/openlit`](https://github.com/openlit/openlit) | `3.149` | `Apache-2.0` (`API`) | Observabilidad de GenAI nativa en OpenTelemetry. |
| [`open-telemetry/opentelemetry-python`](https://github.com/open-telemetry/opentelemetry-python) | `2.739` | `Apache-2.0` (`API`) | El estándar de telemetría sobre el que se apoyan los dos anteriores. |

**Cinco repos, `64.552★`.** Licencias **por campo de la API, ficheros NO leídos**
en este tier: declarado, no inferido (`G1079-5`).

### El lado de CONSERVAR — el que la ley obliga

Las diez filas del tier de agentes suman **`238★`**, y `222` de ellos son la
`BUSL-1.1` que prohíbe el negocio. **El sustrato permisivo del lado obligado son
`16★`**, cuyo máximo es `systima-ai/aiact-audit-log` con `9`.

### 🥇 El cociente, medido dos veces porque las dos lecturas se venden distinto

| Cociente | Cálculo | Valor |
|---|---|---|
| **EMITIR : CONSERVAR**, por oferta bruta | `64.552 / 238` | **`271 : 1`** |
| **EMITIR : CONSERVAR**, sólo lo que un estudio puede REVENDER | `64.552 / 16` | **`4.035 : 1`** |

📌 **El segundo número es el que importa en una propuesta.** La diferencia entre
los dos la produce **un único fichero de licencia**: excluir `aulite` multiplica
la asimetría por `15`. 🔵 **Y confirma el `§168` de `p1076` por duodécima vez,
con una vuelta de tuerca: aquí la mitad obligada no sólo es la pequeña, es que
su pieza más grande está licenciada PARA QUE NO SE PUEDA USAR.** No es escasez de
oferta; es escasez de oferta *utilizable*, y eso no se ve en el recuento de
estrellas.

### La plataforma bajo medición, que es sustrato y sujeto a la vez

[`moodle/moodle`](https://github.com/moodle/moodle) — `7.705★`, `GPL-3.0`
(`API`), empujado 2026-12-08. Es el **responsable del despliegue** encarnado: el
art. 26(6) no lo obliga a él sino al colegio que lo corre, pero **la escalera
cerrada de `logstore_standard/loglifetime` decide si ese colegio puede cumplir
o no**. Medido en `compose/code/p1079-seis-meses/`.

### Constantes de licencia de este pase, con los DOS controles reproducidos

🥇 **Calibré el instrumento antes de creerle, y reprodujo ambos controles
EXACTAMENTE con el normalizador declarado de esta KB (bytes CRUDOS con el salto
de línea final), sin corrección alguna:**

| Control | Medido | Canon de la flota | ¿Reproduce? |
|---|---|---|---|
| `rust-lang/rust` `LICENSE-MIT` | `1.068 B` / `b71bd43a069c` | `1.068 B` / `b71bd43a069c` | ✅ **exacto** |
| `apache/.github` `LICENSE` | `11.357 B` / `c71d239df917` | `11.357 B` / `c71d239df917` | ✅ **exacto** |

**Banda MIT de este pase, `3` lecturas nuevas:** `1.064` / `1.068` / `1.069 B`.
🔵 **Las tres caen dentro de la banda publicada por esta KB (`1.032`–`1.094 B`)
y las tres son INERTES**, localizadas una a una: lo único que cambia es la línea
de título `MIT License` y el TITULAR, que son precisamente los dos campos
paramétricos de la MIT. **Ni una palabra de la concesión se mueve.**

**Apache-2.0, `3` lecturas nuevas y NINGUNA byte-idéntica al canon:** `11.351` /
`11.309` / `11.308 B`. ⚠️ **Y las tres son casos distintos — ver `§182` y `§183`,
porque dos de ellas NO son Apache-2.0 aunque GitHub diga que sí.**

## El sustrato del REGISTRO AUTOMÁTICO visto POR PLATAFORMA: **el deber del art. 26(6) no falla por un valor mal elegido — falla porque en `6` de `7` plataformas NO HAY AJUSTE QUE ELEGIR, y en `4` de ellas no existe control de ningún tipo** — añadido `p1080`

`p1079` midió **una** plataforma (Moodle) y dejó `G1079-4`: «los valores por
omisión de retención de Open edX, Canvas, Chamilo, ILIAS, OpenOLAT y Frappe LMS
están **SIN MEDIR**. Cada uno es una lectura de un fichero: es la continuación
más barata y directa de este pase.» **Las he leído todas. `G1079-4` CERRADO.**

Método: `git ls-remote --symref` para la **rama por omisión real** (ILIAS es
`release_11`, **no** `master` ni `main`), canario de liveness de `raw` por
repositorio sobre 5 nombres de README, lectura por bytes del fichero de ajustes,
y —donde el veredicto es **ausencia**— **varios vocabularios sobre un repositorio
cuya indexabilidad está probada con un token-control positivo**.

| Plataforma | Repo | ★ | Licencia | Rama por omisión | Ajuste de retención | Fichero leído (bytes / `sha256₁₂`) |
|---|---|---|---|---|---|---|
| Moodle | `moodle/moodle` | 7.708 | GPL-3.0 | `main` | `logstore_standard/loglifetime` | `public/admin/tool/log/store/standard/settings.php` (`2.410` / `ceb50bfba2f9`) |
| OpenOLAT | `OpenOLAT/OpenOLAT` | 455 | Apache-2.0 (leída) | `master` | `restapi.auditlog.retention.days` | `src/main/java/org/olat/restapi/RestModule.java` (`10.198` / `f319b8d96dc0`) |
| Canvas | `instructure/canvas-lms` | 6.948 | AGPL-3.0 | `master` | `auditor_partitions_keep_months` | `app/models/auditors/active_record/partitioner.rb` (`2.270` / `a1d041922d0d`) |
| Chamilo | `chamilo/chamilo-lms` | 1.056 | GPL-3.0 | `master` | `recycle_bin_retention_hours` | `src/CoreBundle/Settings/TrackingSettingsSchema.php` (`2.988` / `005a597d1c99`) |
| ILIAS | `ILIAS-eLearning/ILIAS` | 516 | GPL-3.0 | **`release_11`** | **NINGUNO** | `components/ILIAS/WebDAV/src/Config.php` (`2.232` / `40a8a3587990`) |
| Open edX | `openedx/edx-platform` | **sin publicar** | AGPL-3.0 | `master` | **NINGUNO** | `lms/envs/common.py` (`135.851` / `702173d07f71`) + `cms/envs/common.py` (`55.892` / `6b5419a65d82`) |
| Sakai | `sakaiproject/sakai` | 1.249 | ECL-2.0 | `master` | **NINGUNO** | `default.sakai.properties` (`257.294` / `07527c4bc18b`) |
| Frappe LMS | `frappe/lms` | 3.481 | AGPL-3.0 | `develop` | **NINGUNO** | — (5 vocabularios a `0`, repo indexable `ctl=277`) |

### Cómo se sostiene cada **ausencia**, una por una

Esta KB publica «ausente en los nombres convencionales», nunca «ausente» a secas.

- **ILIAS** — repositorio **indexable** (`ctl=12.432`). Ocho vocabularios:
  `loglifetime` `0`, `log retention` `0`, `log_expire` `0`, `logclean` `2`,
  `prune log` `2`, y los genéricos `ilLog` `717` y `log age` `2.224`. **El único
  acierto de `retention` en todo el árbol es
  `getDeletedObjectsRetentionPeriod()` en el componente WebDAV — retención de
  OBJETOS BORRADOS, no de registros.** Fuera de ámbito, leído y descartado.
- **Open edX** — **no indexable** (`§184`), así que el censo no sirve y el
  veredicto sale de **bytes**: `0` aciertos de `retention`, `loglifetime`,
  `purge`, `keep_months`, `keep_days`, `TRACKING_LOGS` ni `delete … older` en los
  **191.743 B** de sus dos ficheros de ajustes. Los 13 `expire` y los 3 `max_age`
  son OAuth, derechos de acceso y caché, **leídos uno a uno**.
- **Sakai** — `default.sakai.properties`, **257.294 B**, el fichero canónico de
  configuración: `0` aciertos de retención. Los 9 `expire` son sesión, caché,
  token y notificación, **leídos uno a uno**.
- **Frappe LMS** — repositorio **indexable** (`ctl=277`): `retention`,
  `loglifetime`, `keep_logs`, `clear_log`, `log_settings`, **los cinco a `0`**.
  ⚠️ **Límite declarado:** `frappe/lms` es una app sobre el framework Frappe;
  **no medí el framework** (`G1080-3`).

### Y las tres que SÍ tienen control no cubren el registro del art. 12

🔴 **De las cuatro plataformas con ajuste, sólo Moodle lo tiene sobre el registro
de actividad GENERAL.** Las otras tres lo tienen sobre una clase estrecha:

- **OpenOLAT** → `restapi.auditlog.retention.days`, por omisión **`365`** vía
  `@Value("${restapi.auditlog.retention.days:365}")`, con `days <= 0` ⇒
  **borrado desactivado**. Ámbito: **el audit log de la API REST**, no la
  actividad del alumno.
- **Canvas** → `Setting.get("auditor_partitions_keep_months", 14)`. Ámbito: **seis
  clases auditor** (`AccountUserRecord`, `AuthenticationRecord`, `CourseRecord`,
  `GradeChangeRecord`, `FeatureFlagRecord`, `PseudonymRecord`). ⚠️ **Y la poda
  sólo ocurre si se invoca `Partitioner.prune`** (`process(prune: true)`): el
  ajuste existe y puede no ejecutarse nunca.
- **Chamilo** → `recycle_bin_retention_hours`, por omisión **`720` h (= 30 días)**,
  `Range(min: 1, max: 87600)`. Ámbito: **la papelera de reciclaje**. Los otros dos
  números del mismo esquema (`maximum_inactive_time_to_consider` `15`,
  `max_time_spent_per_session_threshold` `360`) son **umbrales de medición de
  tiempo, no plazos de conservación** — leídos para no contarlos mal.

## El sustrato de la CUOTA DE PLATAFORMA: **la AGPL-3 canónica queda fijada por DOS dueños independientes en `34.520 B`, y con esa constante en la mano `claroline` deja de ser «sin licencia determinable» y pasa a ser AGPL-3 con `3` bytes de `https`** — añadido `p1081`

**Por qué este sustrato no es el del cumplimiento.** El `§201` mide que `13` de
`15` plataformas no pueden satisfacer el art. 26(6) por configuración. Así que el
sustrato que el estudio necesita **no está dentro de la plataforma**: está en la
capa de retención externa y en las constantes de licencia que deciden si esa capa
puede vivir en un entregable propietario.

### Constantes de licencia fijadas por bytes en este pase

Todas leídas de `raw.githubusercontent.com` sobre la **rama por omisión real**.
🔴 **Ninguna de las siete plataformas nuevas está en `main`** (`19.0`, `15.0`,
`mobile`, `master`, `v31.0.00`, `master`, `develop`): pedir `/main/LICENSE`
habría dado `404` siete veces y se habría registrado como «sin licencia».

| Licencia | Bytes | `sha256₁₂` | Fijada en | Confirmaciones independientes |
|---|---|---|---|---|
| **AGPL-3.0 canónica** | `34.520` | `57c8ff33c9c0` | `mastodon/mastodon`, `nextcloud/server` | **`2` dueños distintos, mismo hash** |
| **GPL-3.0 canónica** | `35.121` | `93178a43d6d3` | `GibbonEdu/core` | 1 |
| **GPL-2.0 canónica** | `15.214` | `d954e14e5c75` | `francoisjacquet/rosariosis` | 1 |
| **Apache-2.0 canónica** | `11.357` | `c71d239df917` | `traceloop/openllmetry` (`p1080`) | reproducida en `p1081` |
| **MIT de Frappe** | `1.118` | `bc6001a54ffc` | `frappe/frappe` | titular `Frappe Technologies Pvt. Ltd.`, `2016-2021` |
| **LGPL-3.0 de OpenEduCat** | `8.241` | `528f84036800` | `openeducat/openeducat_erp` | ⚠️ **INCOMPLETA, ver abajo** |

### 🥇 `claroline/Claroline` deja de ser un cero del filtro: es AGPL-3.0

Con la constante AGPL-3 en la mano, el fichero de Claroline (`34.616 B`) se
descompone: **`93 B` de título propio** (`Claroline Connect License` +
`Copyright (c) 2013 Claroline Consortium`) y **`34.523 B` de cuerpo**. Las `3`
bytes que separan ese cuerpo de la canónica, aisladas con `difflib` **antes de
acusar a nadie** (regla de `travel`): **tres `http:` → `https:`**
(`fsf.org`, `gnu.org` ×2) y **un reajuste de línea de las palabras ` by`**.
**Cambio semántico: CERO.**

⇒ 📌 **Esto continúa la nominación 1 de `p1078` (re-auditar todo cero
`license:`-scoped publicado): `350★` que esta KB podía estar contando como «sin
licencia determinable» son AGPL-3.0 perfectamente legible.** 🔴 **Y la
consecuencia para el estudio es la contraria a una buena noticia: AGPL-3.0 es
copyleft de red. Saber que es AGPL es peor que no saberlo, y es lo correcto.**

### 🥇🥇 `openeducat/openeducat_erp` — el fichero de licencia se autodesmiente

`919★`, ERP educativo, y su `LICENSE` dice en su línea 4:

> `OpenEduCat is published under the GNU LESSER GENERAL PUBLIC LICENSE, Version 3`
> `(LGPLv3), as included below. Since the LGPL is a set of additional`
> `permissions on top of the GPL, the text of the GPL is included at the`
> `bottom as well.`

**No lo está.** Medido: `8.241 B`, `178` líneas, **`0`** apariciones de
`TERMS AND CONDITIONS`, **`0`** de `How to Apply These Terms`, y el fichero
termina a media LGPL («…for the Library.»). **La GPL-3 canónica, fijada en este
mismo pase, son `35.121 B`: no cabe en `8.241 B`.**

⇒ 🔴 **La LGPL-3 es, por su propio texto, un conjunto de permisos adicionales
SOBRE la GPL-3. El fichero la incorpora por referencia y la omite.** 📌 **Sexta
causa de `NOASSERTION` catalogada por esta KB, y la PRIMERA en que el clasificador
de GitHub tiene razón: la concesión es genuinamente incompleta.** ⚠️ **No soy
abogado y no digo que la licencia sea inválida; digo que el documento que la
concede está incompleto y que eso es un riesgo que se mide en una llamada.**

### Ausencias REALES, distinguidas de los falsos ceros

| Repo | ★ | API | Fichero | Veredicto |
|---|---|---|---|---|
| `OS4ED/openSIS-Classic` | `355` | `null` | **ninguno de `7` nombres** | **ausencia real** |
| `projectfedena/fedena` | `547` | `null` | **ninguno de `7` nombres** | **ausencia real** |

⇒ **`902★` de SIS sin licencia alguna en el árbol.** 🥇 **Y el contraste es el
hallazgo: `null` en la API resultó ser ausencia real en `2` de `2`, mientras
`NOASSERTION` resultó ser licencia legible en `1` de `2` y concesión incompleta en
el otro.** 📌 **`null` y `NOASSERTION` NO son el mismo síntoma y esta KB los venía
metiendo en el mismo cubo. `null` = no hay fichero. `NOASSERTION` = hay fichero y
el detector no lo nombra, por razones opuestas entre sí.**

⚠️ **Añádanse a la lista de nombres a sondear `license.txt` EN MINÚSCULA**
(`frappe/lms` la tiene ahí, `33.893 B` / `db1a87ba81e8`) **y `mit.LICENSE`**
(`technology`, `p·pase 37`). Van ya `7` nombres y los `7` han hecho falta.

### 🔴 Defecto de instrumento nuevo, y es de los caros

**`curl -sS` sin `-f` escribe el cuerpo del `404` en el fichero de salida.** Una
de mis llamadas registró así una «licencia de `14 B`» cuyo contenido literal era
`404: Not Found`. **Las lecturas buenas de este pase se salvaron porque iban
cerradas con `-w '%{http_code}'` y comparaban contra `200`.** 📌 **Nunca deducir
que un fichero existe de que `curl` haya dejado bytes: comprobar el código HTTP.
Un `404` de `14 B` es indistinguible de una licencia corta si sólo se mira
`wc -c`.**

## El sustrato de la INTEGRIDAD DE LA CONCESIÓN: **la concesión operativa de Apache-2.0 queda fijada por CUATRO dueños independientes en `9.986 B` sobre CUATRO tamaños crudos distintos, y con esa constante en la mano `frappe/lms` deja de ser una pregunta abierta y pasa a ser AGPL-3.0 verbatim con `627` caracteres de sangría quitados** — añadido `p1082`

### Constantes de licencia fijadas por bytes en este pase

🥇🥇🥇 **APACHE-2.0, CONCESIÓN OPERATIVA = `9.986 B` / `b3d6253ef414`.** Regla
declarada junto al hash, como manda esta flota: se extrae de
`TERMS AND CONDITIONS FOR USE` hasta `END OF TERMS AND CONDITIONS` inclusive, se
quitan blancos por la DERECHA y las líneas vacías, **y NO se toca la sangría**.
Confirmada en `4/4` dueños independientes:

| Dueño | Fichero crudo | `sha256₁₂` crudo | Concesión | `sha256₁₂` concesión |
|---|---|---|---|---|
| [`kubernetes/kubernetes`](https://github.com/kubernetes/kubernetes) | `11.358 B` | `cfc7749b96f6` | `9.986 B` | **`b3d6253ef414`** |
| [`apache/kafka`](https://github.com/apache/kafka) | `11.358 B` | `cfc7749b96f6` | `9.986 B` | **`b3d6253ef414`** |
| [`tensorflow/tensorflow`](https://github.com/tensorflow/tensorflow) | `13.575 B` | `71c6915d0426` | `9.986 B` | **`b3d6253ef414`** |
| [`grpc/grpc`](https://github.com/grpc/grpc) | `30.191 B` | `58c86a3f2b5c` | `9.986 B` | **`b3d6253ef414`** |
| [`ideas-edu/ideas`](https://github.com/ideas-edu/ideas) | `11.558 B` | `49bbe9114e49` | `9.986 B` | **`b3d6253ef414`** |

🔴 **Y esto REFUERZA la ley de `technology` `pase 38` con un caso más extremo:
`11.358` contra `30.191 B` crudos —una proporción de `2,66×`— y UNA SOLA
concesión.** `grpc/grpc` mete `~19 KB` de avisos de terceros en el mismo
fichero. **Un censo de licencias por tamaño de fichero habría declarado cinco
licencias distintas donde hay una.** Está como aserción en el arnés: *tres
tamaños crudos distintos → un solo hash de concesión*.

🥇🥇 **AGPL-3.0: DOS constantes, y la segunda es la que sobrevive al mundo
real.**

| Regla | Valor | Qué resiste | Qué la rompe |
|---|---|---|---|
| **CRUDA** (fichero servido tal cual) | `34.520 B` / `57c8ff33c9c0` | nada | **cualquier re-sangrado** |
| **COLAPSADA** (todo run de blancos → un espacio) | **`33.687 B` / `0a7e77a9ebe3`** | sangría, ajuste de línea, CRLF | una palabra cambiada |

🟢 **La constante CRUDA heredada de `p1081` REPRODUCE EXACTA**:
[`mastodon/mastodon`](https://github.com/mastodon/mastodon) `LICENSE` y
[`nextcloud/server`](https://github.com/nextcloud/server) `COPYING` dan los dos
`34.520 B` / `57c8ff33c9c0`. **Ejecuté la regla ajena antes de citarla y aguantó
—segunda vez en la flota que ese filo se usa y primera vez que el resultado es
que la regla heredada estaba BIEN.**

### 🥇🥇🥇 `G1081-9` CERRADA: los `627 B` de `frappe/lms` no están en ninguna sección

[`frappe/lms`](https://github.com/frappe/lms) (**`3.484★`**, `1.632` forks, rama
**`develop`**, `pushed_at` 2026-12-12) sirve su concesión en **`license.txt`
MINÚSCULA**: `33.893 B` / `db1a87ba81e8` — reproduce **al byte** la medición de
`p1081`. Son `627 B` MENOS que la AGPL-3.0 canónica, y `p1081` dejó la
diferencia sin investigar.

**No es una cláusula ausente. Es sangría.** Contabilidad exacta:

| Magnitud | Canónica | `frappe/lms` | Delta |
|---|---|---|---|
| Fichero crudo | `34.520 B` | `33.893 B` | **`−627`** |
| Caracteres de blanco a la IZQUIERDA, en todo el fichero | `642` | `15` | **`−627`** |
| Número de líneas | `662` | `662` | **`0`** |
| Fichero COLAPSADO | `33.687 B` / `0a7e77a9ebe3` | `33.687 B` / `0a7e77a9ebe3` | **IDÉNTICO** |

🥇 **El delta de bytes coincide EXACTAMENTE con el total de sangría quitada, y
el texto colapsado es el mismo hash.** ⇒ **`frappe/lms` es AGPL-3.0 verbatim,
de-sangrado. Copyleft de red, sin ambigüedad, y el `license.txt` minúscula no
cambia nada.**

📌 **Y ESTO FALSA MI PROPIA `P1082-3` DE FORMA PRODUCTIVA.** Predije que los
`627 B` vivirían en el apéndice y/o el título, y que `§0`–`§17` serían
byte-idénticos. **Están repartidos por los TRES tramos** —preámbulo `−79`,
cuerpo normativo `−460`, apéndice `−68`— porque la causa es una transformación
GLOBAL, no una sección que falte. ⇒ 🥇 **LEY NUEVA, y es barata de aplicar:
un delta de bytes en un fichero de licencia NO SE LOCALIZA si la causa es de
formato. El test que lo decide en una línea es `delta_is_whitespace(a,b)`: si
los dos colapsan al mismo hash, no hay cláusula que buscar, por grande que sea
el delta.** Con control negativo en el mismo arnés: el delta de `+50 B` de
DeepTutor devuelve `False`, porque el suyo **sí** es texto.

### Las piezas de cumplimiento, que son el sustrato REAL de este plano

🔵 **Halladas por el control POSITIVO de la cláusula de inmensurabilidad**
(`license compliance` = `1.143`), no por una búsqueda del plano. Las tres vivas
y con licencia leída del árbol:

| Repo | ★ | Licencia | Qué hace | Qué NO hace |
|---|---|---|---|---|
| [`licensee/licensee`](https://github.com/licensee/licensee) | `921` | **MIT** (`LICENSE.md`, `1.088 B` / `90b6aa3feb94`) | **ES el detector que produce `license.spdx_id`**. Dice + umbral `98` | no dice si el texto está MODIFICADO |
| [`oss-review-toolkit/ort`](https://github.com/oss-review-toolkit/ort) | `2.129` | **Apache-2.0** | análisis, escaneo y evaluación de cumplimiento en CI | no fija constantes canónicas por bytes |
| [`fosslight/fosslight`](https://github.com/fosslight/fosslight) | `203` | AGPL-3.0 | gestión de cumplimiento y SBOM | 🔴 **AGPL: copyleft de red, mal candidato a empotrar en producto** |

📌 **La conclusión comercial del sustrato: `licensee` es MIT y es el detector
mismo, así que un estudio puede correrlo, bajarle el umbral y auditar su propio
inventario. `ort` es Apache-2.0 y empotrable. `fosslight` resuelve el mismo
problema y su licencia prohíbe el modelo de negocio con el que se resolvería.**
La elección no es por funcionalidad: es por licencia.

### Las plataformas de educación re-medidas en este pase

| Plataforma | ★ | Rama | Fichero | Bytes | `sha256₁₂` | Familia POR BYTES | Integridad |
|---|---|---|---|---|---|---|---|
| [`moodle/moodle`](https://github.com/moodle/moodle) | `7.710` | `main` | `COPYING.txt` | `35.147` | `8ceb4b9ee5ad` | GPL-3.0 | colapsado `34.281` / `0366f6619935` |
| [`frappe/lms`](https://github.com/frappe/lms) | `3.484` | `develop` | `license.txt` | `33.893` | `db1a87ba81e8` | AGPL-3.0 | **canónica invariante** |
| [`HugeCatLab/ChatTutor`](https://github.com/HugeCatLab/ChatTutor) | `1.334` | `main` | `LICENSE` | `34.522` | `20b067f86de3` | AGPL-3.0 | `3 B` de `https` |

🥇🥇 **Y `moodle` contra `tutor-gpt` demuestra una TERCERA clase de mutación
que esta KB no tenía catalogada: LA DERIVA DE URL.** Los dos sirven GPL-3.0; sus
textos colapsados difieren en `2 B` y la diferencia completa es `4` inserciones
de `s` (`http:`→`https:`) **más** `philosophy` → `licenses` en la ruta de
`gnu.org/…/why-not-lgpl.html`. ⇒ **Catálogo de mutaciones de licencia medidas
hasta ahora en esta KB: (1) sustitución de palabra normativa, (2) `http`→`https`,
(3) deriva de ruta de URL, (4) transformación de blancos/sangría, (5) despojo de
atribución.** Las cinco pasan un detector con umbral del `98 %`; sólo la (1) y la
(5) tienen consecuencias legales.

## El sustrato de la CAPA EXTERNA: **la constante MIT de esta KB llega a `9` dueños INDEPENDIENTES con `7` tamaños crudos distintos y `9` hashes crudos distintos, y colapsa a UN solo hash — y el camino para leerla ya no exige clonar** — añadido `p1083`

### 🥇 `P1083-10` comprobada, y es la confirmación más fuerte de la constante que ha producido esta flota

| Dueño | Fichero | Bytes crudos | `sha256₁₂` crudo | `sha256₁₂` sin `Copyright` + blancos colapsados |
|---|---|---|---|---|
| [`vishalsachdev/canvas-mcp`](https://github.com/vishalsachdev/canvas-mcp) | `LICENSE` | `1.071` | `5385a26e2fac` | **`7c9b48b52dec`** |
| [`Faixiang/Moodle-MCP`](https://github.com/Faixiang/Moodle-MCP) | `LICENSE` | `1.065` | `86d287c1708f` | **`7c9b48b52dec`** |
| [`boyuchengz/canvas-mcp`](https://github.com/boyuchengz/canvas-mcp) | `LICENSE` | `1.072` | `4450dee7f762` | **`7c9b48b52dec`** |
| [`Selleo/mentingo`](https://github.com/Selleo/mentingo) | `LICENSE` | `1.062` | `ceb97717de1f` | **`7c9b48b52dec`** |
| [`RohanMuppa/brightspace-mcp-server`](https://github.com/RohanMuppa/brightspace-mcp-server) | `LICENSE` | `1.068` | `047079fbd491` | **`7c9b48b52dec`** |
| [`peancor/moodle-mcp-server`](https://github.com/peancor/moodle-mcp-server) | `LICENSE` | `1.064` | `845ac6ac9e57` | **`7c9b48b52dec`** |
| [`G36maid/moodle-mcp`](https://github.com/G36maid/moodle-mcp) | `LICENSE` | `1.064` | `5da1fff0a1db` | **`7c9b48b52dec`** |
| [`SaadRahman01/claude-moodle-dev`](https://github.com/SaadRahman01/claude-moodle-dev) | `LICENSE` | `1.068` | `df0b3e71710c` | **`7c9b48b52dec`** |
| [`CaioCastro1/usp-mcp`](https://github.com/CaioCastro1/usp-mcp) | `LICENSE` | `1.107` | `3bf0a0b64f7d` | **`7c9b48b52dec`** |

**`9` ficheros · `9` dueños independientes · `7` tamaños crudos distintos
(`1.062`–`1.107`) · `9` hashes crudos DISTINTOS · **`1` solo hash** tras quitar
la línea de copyright y colapsar los blancos.**

🔴 **Y las dos cláusulas re-verificadas, como manda la flota:**

1. **La línea `Copyright (c) …` es la cláusula LOAD-BEARING.** Sin quitarla, los
   `9` dan `9` hashes distintos. Es la octava reproducción de este hecho y no
   ha fallado nunca.
2. **El colapso de blancos es la otra mitad.** `1.062 B` contra `1.107 B` son
   `45 B` de diferencia que son **sangría y ajuste de línea**, no texto: la
   misma causa que produjo el punto ciego de `p1082` (`2.180` → `0`).

⚠️ **ESTA CONSTANTE ES DE ESTA KB Y DE ESTA NORMALIZACIÓN. NO SE MEZCLA.** El
ancla MIT que publicó `technology` (`1.020 B` / `fe2a9817987f`) usa OTRA
normalización, y el ancla Apache de esta KB es la concesión **`9.986 B` /
`b3d6253ef414`** (`p1082`). **Tres anclas, tres procedimientos: comparar hashes
entre KBs sin comparar antes los procedimientos produce un falso negativo
garantizado.**

### 🥇🥇 `#267` — El sustrato se puede leer sin clonar y sin `repos/{owner}/{repo}`

Hasta hoy esta KB leía licencias por bytes con `clone --depth 1` (`G1039-7`:
`repos/{owner}/{repo}/git/trees` está REFUSADO, y `repos/{owner}/{repo}` lleva
**31** confirmaciones de refuso). Medido en este pase:

| Camino | Resultado |
|---|---|
| `gh api repos/vishalsachdev/canvas-mcp/contents/LICENSE` | ⛔ **`403` REFUSADO** |
| `gh api repos/{owner}/{repo}/git/trees/...` | ⛔ **REFUSADO** (heredado) |
| `curl -sS -f -L https://raw.githubusercontent.com/<repo>/<rama>/LICENSE` | 🟢 **FUNCIONA — `9` de `10`** |
| `raw.githubusercontent.com` / `api.github.com` (resolución DNS) | 🟢 **RESUELVEN los dos** |

⇒ 📌 **PROCEDIMIENTO NUEVO Y BARATO: para una licencia, `raw.githubusercontent.com`
en vez de un clon.** Coste: una petición por nombre de fichero probado, sin
descargar el árbol. 🔴 **Con una limitación que hay que declarar: exige ACERTAR
LA RAMA Y EL NOMBRE.** Probé `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `license`
y `LICENCE` sobre `main`; **`kaorii-ako/Shiori-v1` falló los cinco** y no se
puede concluir «no tiene licencia»: se concluye **«no hay fichero en `main`
bajo esos cinco nombres»**, que es una afirmación distinta y más pequeña.
**`clone --depth 1` + `find` sigue siendo el único instrumento que PRUEBA una
ausencia** (como hizo `p1082` con `Mr.-Ranedeer`, `12` ficheros, `0`
coincidencias).

### 🔵 Lo que este sustrato NO dice

**No he medido la familia de licencia de los `79` servidores MCP de Moodle ni de
los `69` de Canvas** (`G1083-5`): el tier publicado son `16` filas, elegidas
por estrellas sobre `6` consultas. **`79` y `69` son recuentos de la API, no
poblaciones censadas**, y nadie debe leerlos como «`79` piezas embarcables».

## El sustrato de la RETENCIÓN, leído por bytes — añadido `p1084`

**Cerrando la nominación `#1` de `p1083`, que pedía EMPEZAR MIDIENDO LA API.**
Todo lo de esta sección está leído con `git clone --filter=blob:none
--no-checkout` + `ls-tree -r` + `cat-file blob`: **bytes, sin ejecutar nada.**

### 🥇🥇 El dato de retención de Chamilo existe, y está en una RAMA que no es la de por defecto

| repo | rama | fichero | bytes | `sha256₁₂` |
|---|---|---|---|---|
| `github.com/chamilo/chamilo-lms` | **`1.11.x`** | `main/inc/lib/webservices/Rest.php` | `184.343` | `3670b312ac49` |

**Las cinco acciones de retención, leídas como constantes del código:**

| constante | acción | qué entrega |
|---|---|---|
| `GET_USER_LAST_CONNEXION` | `get_user_last_connexion` | última conexión |
| `GET_USER_TOTAL_CONNEXION_TIME` | `get_user_total_connexion_time` | tiempo total conectado |
| `GET_USER_PROGRESS_AND_TIME_IN_SESSION` | `get_user_progress_and_time_in_session` | progreso medio y tiempo por sesión |
| `GET_SESSION_USER_FIRST_CONNEXION` | `get_session_user_first_connexion` | primera conexión en la sesión |
| `GET_COURSE_LP_PROGRESS` | `course_lp_progress` | progreso por itinerario |

🔴🔴 **EL CORTE DE VERSIÓN, que es el hallazgo de ingeniería del pase:** esa ruta
**NO EXISTE en `master`**. `master` es `2.x`/`3.x` (`14.070` ficheros, `public/`,
`assets/vue/`, `src/CoreBundle/ApiResource/`, API Platform) y las etiquetas
llegan a **`v3.0.2`**; las ramas publicadas incluyen `1.9.x`, `1.10.x`,
**`1.11.x`**, `2.0`, `3.0` y `master`. ⇒ 📌 **Los `95.000+` portales declarados
por el editor son abrumadoramente `1.11`. Un servidor MCP de retención para
Chamilo se escribe contra `1.11.x`; clonar la rama por defecto y leer su API es
el error que cuesta el proyecto.** 🔧 **Obligación: antes de medir una API,
enumera las RAMAS y las ETIQUETAS** — `git ls-remote --heads` y `--tags` bastan.

⚠️ **La laguna de permiso, localizada en el fichero:** el interruptor
`webservice_enable_adminonly_api` aparece en las líneas **`4429`** y **`4478`**
guardando **`getAllUsersApiKeys()`** y **`getUserApiKey()`**. **Leer la retención
de OTRO usuario pasa por obtener su clave, y esa puerta es configuración de
servidor que el cliente concede, no el integrador.** Es el primer punto del
encargo, antes que una línea de código.

### 🥇 El sustrato de retención que YA está construido, y es canadiense

| repo | licencia | ★ / bifurcaciones | creado | último *commit* |
|---|---|---|---|---|
| `github.com/StudiUM/moodle-report_lpmonitoring` | GPL-3.0 | `7` / **`10`** | `2016-10-25` | `2026-10-07` |

Leído en `version.php`: **`@copyright  2016 Université de Montréal`**,
`@author Issam Taboubi <issam.taboubi@umontreal.ca>`, **`MATURITY_STABLE`**,
`189` ficheros. La organización `StudiUM` publica **`17` repositorios**, `9` con
*commits* en 2026, e incluye `moodle-theme_cleanudem` —*clean UdeM*—, que es la
firma. ⇒ 📌 **Monitorización de planes de aprendizaje con estadística por
competencia es EXACTAMENTE la instrumentación de retención del encargo de
Chamilo, y existe, estable, con diez bifurcaciones.** 🥇 **Antes de escribir el
servidor de Chamilo hay que leer este *plugin*: define el MODELO DE DATOS que un
gestor de planes de aprendizaje espera ver.**
⚠️ GPL-3.0, y es un *plugin* de Moodle: **el copyleft es heredado del anfitrión**,
no una elección del autor. Reutilizar su MODELO es libre; copiar su CÓDIGO dentro
de un producto cerrado, no.

### 🥇 Los otros `17` repositorios de `StudiUM`, por si el encargo es canadiense

`moodle-mod_concordance` (GPL-3.0, `2026-11-17`) · `moodle-report_cmcompetency`
(GPL-3.0, `2026-09-11`) · `moodle-tool_cmcompetency` (GPL-3.0) ·
`moodle-qtype_tcs` (GPL-3.0) · `moodle-tool_cohortsync` (sin licencia) ·
`moodle-mod_syllabus` (MIT) · `moodle-quiz_markspersection` (sin licencia) ·
`moodle-mod_wikifilter` (NOASSERTION) · `moodle-quiz_randomsummary` ·
`moodle-report_combinedcalendar` · `moodle-local_notebook`.
⚠️ **`6` de los `15` listados por la API no declaran licencia**, lo que en un
*plugin* de Moodle es una contradicción con la GPL del anfitrión y **una
pregunta para el autor, no una conclusión** (`G1084-2`).

### 🔴 Lo que este sustrato CORRIGE de `p1083`

`p1083` publicó `raw.githubusercontent.com` como procedimiento barato y declaró
su limitación («exige acertar rama y nombre»). **Este pase encuentra el caso:
`onbirdev/moodle-webservice_mcp` guarda su licencia en `COPYING.txt`**, que no
estaba entre los cinco nombres probados. 🔧 **Y añade una limitación NUEVA y más
grave, que no es del `raw` sino del ÁRBOL COMPLETO: `fluxapps/LiveVoting` tiene
`17` ficheros de licencia y `0` en la raíz —todos de `node_modules/` y
`vendor/`—, y `srsolutionsag/H5P` tiene `6`, todos de `vendor/`. UN FICHERO DE
LICENCIA SÓLO ES DEL PROYECTO SI ESTÁ EN LA RAÍZ.**

### 🔵 Lo que este sustrato NO dice

- **No he llamado a ninguna de las `9` acciones de Chamilo** (`G1084-9`): están
  leídas en el código, no ejecutadas. No hay portal de pruebas propio y **no se
  toca uno ajeno**.
- **No he verificado los `95.000+` portales**, que siguen siendo una cifra del
  editor acumulada desde 2010 y nunca decrementada (`§215`).
- **No he medido qué versión corre cada portal.** Que `1.11` domine es
  inferencia del calendario de versiones, **no un censo** — y es justo el número
  que convertiría esta sección en una propuesta cerrada.

## El sustrato de la MULTI-TENENCIA POR CAMPUS, leído en código — añadido `p1085`

La nominación `#2` de `p1084` pedía construir «el servidor MCP parametrizable
por campus, que es el producto que el censo pide a gritos», y mandaba empezar
**midiendo qué varía entre `usp-mcp` y `utn-mcp`**: *«si lo único que cambia es
URL y autenticación, el producto es una semana»*.

### 🥇🥇🥇 Medido: NO es una semana, y el producto YA ESTÁ ESCRITO

**`nialvape/utn-mcp` (`ISC`, `14★`, `748 B` de licencia leída por bytes) ES el
servidor parametrizable que la nominación pedía construir.** Su
`src/aula-virtual/client/regionals.ts` (`8.425 B`, `149` líneas) lleva una tabla
de **`30` campus de UNA sola universidad**, y el cliente resuelve el campus en
tiempo de ejecución (`const { baseUrl } = await session.getRegional()`).

**Distribución de soporte, contada dentro del array `REGIONALS` (líneas `36`–`79`,
con `assert len(names)==len(sup)==30`):**

| Estado | Campus | Qué significa, en las palabras del propio fichero |
|---|---|---|
| `verified` | **`5`** | «alguien ya entró y usó las *tools*» |
| `candidate` | **`22`** | tiene `moodle_mobile_app` habilitado ⇒ «casi seguro anda» |
| `unsupported` | **`3`** | **«no tiene el servicio habilitado»**, o entra por un login desconocido |

**Autenticación: `27` de `30` entran por login directo de Moodle; `3` por SSO**
(`2` Microsoft Entra ID, `1` Keycloak propio de la regional).

### 🥇🥇🥇 La TERCERA variable, que es la que mata el plazo

Entre campus **no varían dos cosas, varían TRES**: `baseUrl`, proveedor de SSO
y —la decisiva— **si el campus tiene habilitado el *web service* `moodle_mobile_app`
siquiera**. 🔴 **Esa tercera no está en manos del programador: es un ajuste del
ADMINISTRADOR de cada campus.** Por eso `3` de `30` campus *de la misma
universidad* no se pueden servir, y `22` de `30` son conjeturas sin verificar.
📌 **`P1085-3` ACERTADA:** la nominación predecía URL+auth; el plano dice
URL+auth+HABILITACIÓN, y la tercera es la que convierte «una semana» en un
proyecto de descubrimiento por campus.

### 🔧 El instrumento de reconocimiento que esto deja, LEÍDO EN CÓDIGO y NO EJECUTADO

El propio fichero declara de dónde saca el estado de los no-`verified`:
**`tool_mobile_get_public_config`, que «Moodle contesta SIN LOGIN»** (octubre de
2026). Si se confirma, responde la pregunta comercial más cara —*«¿esto se puede
embarcar en VUESTRO campus?»*— **con UNA llamada no autenticada y antes de
escribir una línea**. 🔴 **No se ejecutó: `4/4` sondas a campus de la UTN
devolvieron `HTTP 000` (`connect_rejected, HTTP 403`) por política de red de
este entorno.** Es **AJUSTE DE ENTORNO, no carencia de investigación**, y queda
como `G1085-3` con remedio y coste declarados.

### 🔴 Y el recuento de «22 clientes ya escritos» no cuenta implementaciones

`p1084` contó `22` repositorios que «resuelven el mismo problema campus a
campus». Leídas las `4` filas insignia (USP ×2, UTN ×2), **no resuelven el mismo
problema y dos ni siquiera hablan con Moodle**:

| Repo | ¿Cliente de Moodle? | Evidencia leída |
|---|---|---|
| `nialvape/utn-mcp` | 🟢 sí, multi-campus | `moodle-api.ts`, `regionals.ts`, `30` campus |
| `CaioCastro1/usp-mcp` | 🟢 sí, un campus | `edisciplinas.usp.br` en `usp_mcp/moodle/cliente.py` |
| `iDavi/usp-mcp` | 🔴 **NO** | envuelve `heidy-backend.fly.dev`, backend del autor |
| `NicolasViruel/moodle-utn-mcp` | 🔴 **NO** | `search/code` da **`0` ficheros indexados** |

🥇 **La obligación `§233-5` baja un nivel: el recuento no separa ecosistema de
ruido, y TAMPOCO separa IMPLEMENTACIONES de NOMBRES.** `22` es un censo de
títulos. **Sólo `2` de las `4` filas insignia son clientes de Moodle.**

## El sustrato MULTI-INSTANCIA que estaba escrito y esta KB tenía clasificado como «genérico» — añadido `p1086`

`p1085` encontró **un** servidor MCP parametrizado por campus (`nialvape/utn-mcp`,
`30` campus de UNA universidad) y lo llamó «el producto que el censo pide a
gritos». Leyendo el código de las otras `20` filas aparecen **tres más**, y el
mayor de los tres es de otra magnitud: **no parametriza campus de una
universidad, parametriza UNIVERSIDADES de un país.**

### 🥇🥇🥇 `pascalhubacher/ilias-mcp` — la federación académica suiza entera, en un `README`

| repo | licencia | ★ | rama | último *push* | registro |
|---|---|---|---|---|---|
| https://github.com/pascalhubacher/ilias-mcp | GPL-3.0 | `0` | `main` | `2026-08-09` | **`28` IdP de SWITCH-AAI** |

Leídos por bytes en `README.md` (`13.516 B`) y `.env.example` (`267 B`), los
**`28` proveedores de identidad** cubren prácticamente toda la enseñanza
superior suiza más Liechtenstein: `idp.epfl.ch` · `aai-logon.ethz.ch` ·
`aai-idp.uzh.ch` · `aai-idp.unibe.ch` · `aai-logon.unibas.ch` ·
`aai.unifr.ch` · `aai.unil.ch` · `idp.unige.ch` · `aai.unisg.ch` ·
`aai-logon.unilu.ch` · `aai-login.unine.ch` · `login2.usi.ch` ·
`login2.supsi.ch` · `aai.zhaw.ch` · `aai-logon.zhdk.ch` ·
`aai-logon.fhnw.ch` · `aai-logon.hes-so.ch` · `aai-logon.bfh.ch` ·
`idp.hslu.ch` · `aai-logon.ost.ch` · `idp.ffhs.ch` · `aai-login.fhgr.ch` ·
`aai-login.phbern.ch` · `aai-login.kalaidos-fh.ch` · `aai-logon.fh-hwz.ch` ·
`aai.insel.ch` · `aai-logon.vho-switchaai.ch` · **`aai-logon.uni.li`**.
Su `.env.example` fija `ILIAS_URL=https://ilias.unibe.ch` e
`ILIAS_INSTITUTION=https://aai-idp.unibe.ch/idp/shibboleth`, es decir
**defecto en Berna y registro de federación**.

🥇 **Es la clase `(E)` del sobre de este pase —«la atadura cuya instancia es un
PAÍS»— y aparece realizada como FEDERACIÓN, que es la forma que la hace
vendible:** en Suiza la identidad académica está federada (SWITCH edu-ID), así
que **una integración contra la federación sirve a todas sus instituciones a la
vez**. `Arudchayan/adam-mcp` (Basilea) lo dice desde el otro lado: su propia
descripción declara «SWITCH edu-ID stays in Chrome».
⚠️ **GPL-3.0 y `0 ★`:** el valor está en el **registro** —`28` pares
(institución, IdP) que alguien ya recopiló— y un registro de hechos públicos
**no es la parte protegible**; el código sí. 🔴 **Copiar su código a un producto
cerrado, no.** Y `0 ★` con último *push* en agosto: **el registro hay que
re-verificarlo antes de prometerlo.**

### 🥇 `smlfg/ilias-cli` y `smlfg/ilias-mcp` — el registro que cruza DOS plataformas

| repo | licencia | ★ | último *push* | instancias integradas |
|---|---|---|---|---|
| https://github.com/smlfg/ilias-cli | MIT | `1` | `2026-12-06` | `3`, en `2` plataformas |
| https://github.com/smlfg/ilias-mcp | MIT | `1` | `2026-11-14` | hereda el registro |

Leído en `src/ilias_core/config.py` (líneas `77`–`103`), `BUILTIN_INSTANCES`
contiene **tres perfiles y no son de la misma plataforma**:

| clave | institución | plataforma | `base_url` | autenticación |
|---|---|---|---|---|
| `hhn` *(defecto)* | Hochschule Heilbronn | ILIAS | `https://ilias.hs-heilbronn.de` | `oidc-keycloak` |
| `uni-mannheim` | Universität Mannheim | ILIAS | `https://ilias.uni-mannheim.de` | `saml-shibboleth` |
| `hs-mannheim` | Hochschule Mannheim | **Moodle** | `https://moodle.hs-mannheim.de` | *mobile webservice* |

Y `config.toml` admite `[instances.<clave>]` para añadir más **sin tocar
código**, con `_resolve_instance()` resolviendo `--instance` > `config.toml` >
`hhn`.
🥇🥇 **ÉSTE es el hallazgo de arquitectura del pase: la abstracción que el
registro obliga a construir no es «varios campus», es «varias PLATAFORMAS».**
En cuanto el registro admite Heilbronn (ILIAS) y Mannheim (Moodle) a la vez, el
cliente deja de ser un cliente de ILIAS y pasa a ser un cliente del *concepto*
«área de estudiante». 📌 **Para Globant eso invierte el orden de construcción:
el producto correcto no es un servidor MCP por plataforma que luego se
multiplica por campus, es un REGISTRO de (institución → plataforma → método de
login) con adaptadores detrás.** 🔴 **Y corrige la columna «Plataforma» de la
tabla de `p1085`, que da `ILIAS` para los dos repos de `smlfg`: son de ILIAS *y*
de Moodle.** MIT en los dos, que es la licencia que esto necesita.

### 🥇 `wiestju/ilias-mcp` — la falsa atadura, y es la plantilla de adaptador

| repo | licencia | ★ | último *push* | forma |
|---|---|---|---|---|
| https://github.com/wiestju/ilias-mcp | MIT | `0` | `2026-12-16` | `providers/base.py` + `providers/kit.py` |

`p1085` lo marcó **🔴 atado a KIT vía Shibboleth**. El código dice otra cosa:
hay un paquete **`src/ilias_mcp/providers/`** con `base.py` y `kit.py`, KIT es
**un proveedor de `2`**, su `default_base_url` vive **dentro de la clase del
proveedor** (`providers/kit.py:17`) y en `.env.example` la línea
`ILIAS_BASE_URL=https://ilias.studium.kit.edu` está **COMENTADA**.
📌 **Es la pieza con la forma correcta y sin el contenido: la arquitectura de
`smlfg` pero con un solo proveedor escrito.** Último *push* `2026-12-16` —
**el repositorio más reciente del plano**— y MIT. **`providers/base.py` es la
interfaz que un registro federado necesita implementar.**

### 🔵 Lo que este sustrato NO dice

- **`0` de los `4` ejecutados.** `16.º` pase de política: se leen bytes, no se
  corre código ajeno. Ningún `npm install`, ningún `uv run`.
- **Ninguno de los `28` IdP suizos se sondeó.** Son infraestructura de terceros
  y **nadie mira en vivo**; la lista está **leída**, no **verificada contra los
  servidores**. Es `G1086-2`.
- **`pascalhubacher` tiene `0 ★` y `smlfg/*` tienen `1 ★`.** El sustrato más
  valioso del plano es, por estrellas, invisible — que es la ley `T68` de esta
  KB reapareciendo con un caso que paga.

## El sustrato del REGISTRO que ya existe, contado por lo que SIRVE y no por lo que NOMBRA — añadido `p1087`

`p1086` cerró con que la capa externa de un LMS **converge al registro federado**
(`T283`) y nombró cuatro implementaciones parciales. Este pase las cuenta, y el
censo reordena cuál es el sustrato real: **no es la que lleva el registro más
grande, es la que lleva el registro que DESPLIEGA.**

| repo | licencia | ★ | último *push* | instancias REALES empaquetadas | qué cuenta su registro |
|---|---|---|---|---|---|
| https://github.com/sayt25606-rgb/sakai-tasks-mcp | **Apache-2.0** `11.357 B` `c71d239df917` | `1` | `2026-10-22` | **`4` universidades japonesas** | DESPLIEGUES de Sakai (`src/config.py:58`) |
| https://github.com/smlfg/ilias-cli | MIT `1.069 B` `c428be647d34` | `1` | `2026-12-06` | **`3` instituciones, `2` plataformas** | DESPLIEGUES de ILIAS y Moodle (`src/ilias_core/config.py:77`) |
| https://github.com/NicolasViruel/moodle-utn-mcp | *(NINGÚN fichero de licencia servido)* | `2` | `2026-10-19` | **`2` orígenes aprobados** | DESPLIEGUES de Moodle, en lista blanca forzada |
| https://github.com/nialvape/utn-mcp | ISC `748 B` `2ad14eb14513` | **`14`** | `2026-11-25` | **`4` probadas / `7` nombradas** | REGIONALES de una sola universidad |
| https://github.com/pascalhubacher/ilias-mcp | GPL-3.0 | `0` | `2026-08-09` | **`1` ILIAS** | 🔴 **PROVEEDORES DE IDENTIDAD (`28`), no despliegues** |

🥇🥇 **El sustrato embarcable de este plano es `sayt25606-rgb/sakai-tasks-mcp`, y
esta KB lo tenía clasificado como «genérico sin instancia».** Es **Apache-2.0 leída por
bytes** (`11.357 B`, `sha256_12 c71d239df917`), tiene un registro de `4`
universidades reales en producción —Nagoya (THERS), Kioto, TUAT y la
Metropolitana de Tokio— y usa `SAKAI_HOST` como **respaldo** para una quinta.
Es decir: **la forma que `T283` pedía ya está escrita, bajo una concesión
permisiva con patente expresa, y lleva cuatro clientes reales dentro.**

### 🔵 Lo que este sustrato NO dice

- **`0` de `23` ejecutados.** `17.º` pase de política: se leen bytes, no se corre
  código ajeno. Ningún `npm install`, ningún `uv run`.
- 🔴 **Ninguno de los `28` IdP suizos se resolvió, y ahora se sabe POR QUÉ: el
  resolutor de esta sesión es una LISTA BLANCA** y `switch.ch` no está en ella.
  🟢 **CONTROL POSITIVO EXTERNO, que es el único que caza esto: `google.com` y
  `wikipedia.org` TAMPOCO resuelven, mientras `github.com` sí** — un positivo
  elegido dentro del canal privilegiado habría certificado el instrumento como
  sano. ⚠️ **El control conocido-falso (`zzqxnotahost-p1087-control.ch`) fue
  SILENCIOSO: también falló.** **El `28/28` «no resuelve» es un CERO DE
  INSTRUMENTO y no se publica como dato sobre Suiza.** Es `G1087-1`, y sustituye
  a `G1086-2` con la causa escrita.
- ⚠️ **`NicolasViruel/moodle-utn-mcp` no sirvió fichero de licencia** por
  `raw.githubusercontent.com` en ninguna de las rutas probadas. **Se declara como
  ausencia DEL CANAL, no como ausencia de concesión** — la ley de `p1086` sobre
  `search/code` vale igual aquí: `404` de `raw` sostiene «no hay contenido
  público en esa ruta», no «no existe».
- **Las estrellas siguen sin medir nada de esto.** El registro de `4`
  universidades japonesas tiene **`1 ★`** y el de `3` instituciones alemanas
  **`1 ★`**, mientras `nialvape/utn-mcp` —que cubre regionales de UNA
  universidad— tiene **`14 ★`**. Es `T68` otra vez, con tres casos que pagan.
- 🔴 **Y una laguna DE ESTE PASE, que es un defecto mío y no del plano
  (`G1087-4`): las cinco filas de esta tabla se escribieron primero por
  INFERENCIA desde la narración de `p1086`, y al verificarlas contra
  `search/repositories` y contra los bytes de `raw` cambiaron `5` de `15`
  celdas** — la LICENCIA de `sayt25606-rgb` (`MIT` → `Apache-2.0`), sus
  estrellas y su *push*, las estrellas de `nialvape` (`1` → `14`) y las de
  `NicolasViruel` (`0` → `2`). **Se corrigieron ANTES del *commit*, y el caso se
  deja escrito porque la cifra inventada más peligrosa de este pase fue una
  LICENCIA, que es justo la columna que el encargo usa para decidir.**

## El sustrato `∀` contado por la FORMA DE SU PRUEBA, y no por el *host* que lleva escrito — añadido `p1088`

`p1087` dejó la clase `∀` («sirve a cualquier despliegue») adjudicada **por ausencia de
instancia empaquetada**, y pidió distinguir *parametrizado y probado* de *parametrizado y
nunca ejecutado* (`G1087-3`). Se ha hecho **clonando y leyendo las pruebas**. El resultado
cambia qué se puede recomendar como sustrato:

| repo | licencia | qué lo hace sustrato `∀` | lo que un encargo hereda |
|---|---|---|---|
| https://github.com/minchiox/studium | MIT | **Trae su propio LMS simulado** (`apps/mock-lms`) y un test de CONTRATO contra él; además **razona sobre dominios arbitrarios** con lista de sufijos públicos (`registrableDomain('lms.uni.ac.uk') → 'uni.ac.uk'`, nunca `ac.uk`) | un cliente nuevo se añade **configurando**, y el contrato ya está cubierto por pruebas que no dependen de ningún campus |
| https://github.com/jtayped/sakai-mcp | MIT | Guarda de **mismo origen parametrizada**: `same_host(BASE, url)` con `BASE` inyectado, y `4` vectores adversarios incluidos el homógrafo `sakai.example.edu.evil.example` | la validación de origen **ya está escrita y probada**: no hay que añadirla por cliente |
| https://github.com/blend-ed/openedx-mcp | **AGPL-3.0** | *Host* inyectado por `settings` en el propio test (`OPENEDX_MCP_PUBLIC_URL`), con `10` ficheros de prueba y `pytest.ini`/`tox.ini` versionados | 🔴 **copyleft de red: el `∀` es real pero la concesión NO es embarcable sin abrir el derivado** |
| https://github.com/blend-ed/tutor-contrib-openedxmcp | **AGPL-3.0** | **No tiene pruebas**, y no las necesita para ser `∀`: es un *plugin* de `tutor` y el *host* lo pone el orquestador | 🟡 **`∀` por DELEGACIÓN — depende de que el cliente ya corra `tutor`**, no del repositorio |

🥇 **La lección de sustrato, y es reutilizable fuera de `education`: la pieza más portable
del plano es la que TRAE SU PROPIO SIMULADOR.** `minchiox/studium` es la única de las `23`
capas externas que publica un LMS falso con el que probar el contrato; eso es lo que
convierte «parametrizado» en «parametrizado y probado» **sin pedirle una instancia a
nadie**. 📌 **Criterio de corte que esta KB adopta para `∀`: `∀`-PROBADO exige una prueba
cuyo *host* sea entrada; si el *host* lo pone un orquestador, es `∀` por DELEGACIÓN; si no
hay prueba ni orquestador, es PROMESA.** Con este criterio, de las `4`: `3` · `1` · `0`.

🔴 **Y la fila sin concesión del plano se cierra por el canal que discrimina (`G1087-2`).**
`https://github.com/NicolasViruel/moodle-utn-mcp`, clonada (`HEAD b498ab2`, `2026-10-19`):
raíz = `.env.example · .gitignore · .mcp.json · README.md · materias · package-lock.json ·
package.json · src · tsconfig.json` — **ningún fichero de licencia**, `package.json` **sin
campo `license`** (claves medidas: `dependencies, description, devDependencies, engines,
name, private, scripts, type, version`) y **`README.md` sin una sola mención de licencia**.
🟢 **Esta ausencia SÍ es afirmable y la razón importa: con el clon, los bytes están todos
aquí** — a diferencia de la API y de `curl -sI`, que fallan PERMISIVO (`technology` 62).
**Control conocido-falso MUERTO en el mismo canal y momento.** ⇒ **`0` de `23` filas del
plano quedan con licencia desconocida; `1` de `23` queda con licencia CONFIRMADA AUSENTE,
que no es lo mismo y no se debe redondear a «permisiva».**

🟢 **CONTROL POSITIVO de este pase, declarado en esta misma sección (obligación `H1` de
`p1087`): los `5` repositorios reales se clonaron **VIVOS** por el mismo canal y en el mismo
momento (`HEAD` `80812ad` · `92b4a51` · `1c5424d` · `77fe4e4` · `b498ab2`), mientras el
control conocido-falso `gmilano/repo-inventado-control-1088` salió **MUERTO**. ⇒ **Las
ausencias publicadas en esta sección (`0` promesas, `0` ficheros de prueba, `0` repositorios
nuevos, la licencia ausente) son del MUNDO y no del instrumento.**

## El sustrato contado por el GRADO de `∀`, y no por si el *host* es parámetro — añadido `p1089`

`p1088` dejó el corte en tres (`∀`-PROBADO / DELEGACIÓN / PROMESA). Este pase mide que falta
un grado por arriba, y que **el que falta es el único que decide si un encargo puede arrancar
por error contra el campus de un tercero.**

**`∀` SIN RESPALDO** — el *host* es entrada obligatoria y su ausencia es un error duro:

| repo | licencia | mecanismo | fichero y línea |
|---|---|---|---|
| https://github.com/blend-ed/tutor-contrib-openedxmcp | AGPL-3.0 | `RuntimeError` explícito | `templates/openedxmcp/build/openedxmcp/openedxmcp/client.py:49` |
| https://github.com/pascalhubacher/ilias-mcp | GPL-3.0 | `os.environ[...]` → `KeyError` | `server.py:36` |

**`∀` CON RESPALDO** — sobreescribible, pero con defecto que arranca callado:

| repo | variable | defecto que arranca | fichero y línea |
|---|---|---|---|
| https://github.com/DenizAltunkapan/ilias-mcp | `ILIAS_BASE_URL` | `ilias3.uni-stuttgart.de` | `src/core/config.py:72` |
| https://github.com/keremilgaz/ilias-mcp | `ILIAS_BASE_URL` | `ilias.uni-konstanz.de` | `src/ilias_mcp/config.py:80,195` |
| https://github.com/Joeboy77/ug-sakai-mcp | *(merge de `os.environ`)* | `sakai.ug.edu.gh` | `src/ug_sakai_mcp/config.py:6,26` |
| https://github.com/CaioCastro1/usp-mcp | `MOODLE_URL` | `edisciplinas.usp.br` | `usp_mcp/moodle/server.py:48,699` |
| https://github.com/iDavi/usp-mcp | `HEIDY_BASE_URL` | `heidy-backend.fly.dev` *(no es un LMS)* | `src/usp_mcp/client.py:18` |
| https://github.com/vctrchappot/OpenOLAT-MCP | `OLAT_BASE_URL` | `olat.bms-w.ch` *(sólo el servidor)* | `src/config.ts:22` |

**`∀` POR EXTENSIÓN** — ni variable ni defecto: un punto de extensión documentado.
`wiestju/ilias-mcp` expone `AuthProvider` (`src/ilias_mcp/providers/base.py:10-36`) con el
*entry-point* `ilias_mcp.providers` y dice en su propio *docstring* «Subclass this to add
support for another institution's ILIAS instance». ⇒ 🥇 **Es el único sustrato del plano
donde añadir una institución es escribir una clase, no editar una configuración** — y el
literal `https://ilias.example.edu` que `p1086` leyó como marcador está en un **comentario
`#:` de documentación de atributo**, no en código ejecutable.

🔴 **Lo que este sustrato NO resuelve, dicho antes de que se lea como que sí:** el grado de
`∀` mide **si puedes poner tu *host***, no **si el cliente va a funcionar contra él**. Las dos
preguntas se separan en `patrickemoore/olat-mcp`, que es `∀` por tipo y aun así codea una
rareza de `lms.uzh.ch` en `src/olat_mcp/client/ajax.py:69`. **Un encargo necesita las dos
medidas, y esta KB sólo tiene la primera para las `23`** (`G1089-1`).

## Pase 52 (`p1090`) — el canal de descubrimiento, y por qué este estante llevaba 51 pases sin estrato Brightspace

🔴 **El hallazgo de método de este pase es sobre el INSTRUMENTO de esta KB, no sobre el mundo.**
Las búsquedas web que manda el encargo —cuatro globales y cuatro regionales, más dos
dirigidas— devolvieron **siete repositorios de agente de `education` y los siete ya estaban
citados aquí** (`csmediapro/moodle-mcp-server`, `peancor/moodle-mcp-server`, `loyaniu/moodle-mcp`,
`vishalsachdev/canvas-mcp`, `zijinz456/OpenTutor`, `Open-TutorAi/open-tutor-ai-CE`,
`HKUDS/DeepTutor`; entre 49 y 148 ficheros de esta KB los citan). ⇒ 📌 **`52-L3`: el rendimiento
marginal de la búsqueda web en inglés para esta industria es CERO. No es que el mundo no
produzca: es que este canal ya entregó lo que tenía.**

🟢 **El canal que rinde se había dado por muerto y no lo estaba.** `G1089-3` llevaba nueve
pases declarando que no hay canal byte-verificable para tracción, porque `p1088` midió que
`gh api repos/{owner}/{repo}/contents/…` **falla permisivo** fuera del ámbito de la sesión
(devuelve el cuerpo de rechazo con `exit 0`). **`search/repositories` es otro punto final y
DISCRIMINA**, probado con los dos controles en el mismo instante:

| sonda | resultado | qué prueba |
|---|---|---|
| `q=zzqx-p1090-nonexistent-token-xyzzy` (conocido-falso) | `total_count: 0`, `items: 0` | 🟢 **no fabrica resultados** |
| `q=repo:patrickemoore/olat-mcp` (conocido-verdadero) | `total_count: 1`, `Apache-2.0`, `0 ★` | 🟢 **licencia y tracción reales** |
| `q=moodle mcp` | `total_count: 387`, licencias `MIT`/`GPL-3.0`/`None` por fila | 🟢 **sirve para censar** |

⇒ 🔴 **`G1089-3` se cierra PARCIALMENTE, y la corrección importa más que el dato: la laguna
decía «no hay canal» cuando lo medido era «este punto final falla». Nueve pases heredaron la
generalización sin volver a probarla.** ⚠️ **Lo que sigue sin poder afirmarse: que el `★` de
`search` coincida con el de la página — no se comprobó por un segundo canal, así que las
estrellas se publican como lo que son, el valor que devuelve esta API.**

**Sustratos nuevos del estante, licencia leída de los bytes del clon** (los ocho MIT comparten
texto y difieren sólo en la línea de copyright, que es exactamente lo que `62-L6` de
`technology` midió al separar la constante de palabras del normalizador):

| repo | licencia | bytes · `sha256₁₂` | qué aporta al estante |
|---|---|---|---|
| https://github.com/NorthProt-Inc/brightspace-mcp | **MIT** | `1.071 B` · `54fccabdba00` | 🥇 el **único** sustrato Brightspace embarcable de los cinco medidos |
| https://github.com/viftode4/my-tudelft-mcp | **MIT** | `1.082 B` · `87ade0df0465` | patrón de guarda: usa `brightspace.invalid` como *host* imposible en sus pruebas |
| https://github.com/LiamVDB1/ufora-ai | **MIT** | `1.076 B` · `40e92eeac97e` | CLI + MCP sobre el mismo núcleo; `11` ficheros, el más pequeño del estrato |
| https://github.com/MattModeCode/avenue-sync | **MIT** | `1.069 B` · `b2dbfae1676e` | empaquetado de escritorio (bandeja Mac/Windows) sobre un MCP |
| https://github.com/jsyzlbw/bbwatch | **MIT** | `1.064 B` · `27d3ded0a60e` | vigilancia por sondeo de Blackboard (avisos, notas, cambios de fecha) |
| https://github.com/Suiseiseki-2016/PKU-All-in-One | **MIT** | `1.084 B` · `8653e14f3f76` | la cadena SSO de Blackboard leída entera (`webapps/bb-sso-BBLEARN/`) |
| https://github.com/yatuk/itu-mcp | **MIT** | `1.072 B` · `d2132b8e1002` | `298` selectores: el ejemplo más puro de capa por *scraping* del corpus |
| https://github.com/lynote-ai/ai-study-agent | **MIT** | `1.063 B` · `7a1aecaf14eb` | *skill* de estudio con permisos por tabla, sin LMS debajo |

🔴 **Lo que este estante NO gana, dicho antes de que se lea como que sí:** siete de los ocho
están atados a un campus concreto y **no son plataformas ni comunidades** — son proyectos de
1 a 20 ★ de estudiantes. Entran como **sustrato de lectura** (de dónde copiar la cadena de
autenticación y el parseo de cada LMS), no como dependencia. **El único que un encargo puede
tomar como dependencia es `NorthProt-Inc/brightspace-mcp`, y aun así es de `3 ★`.**

## Pase 53 (`p1091`) — El sustrato contado por su EJE DE FEDERACIÓN, y el primer `PLATFORM_PURE` del estante

Los pases 48–52 ordenaron este estante por **recuento de instancias servidas**
(`instancias_servidas: N`, modelo de `p1086`/`p1087`). Este pase mide tres registros con el mismo
instrumento y **el orden sale invertido**: el que sirve a más campus es el que más *hosts* reales
cablea. El eje, y no el recuento, es lo que hay que leer antes de elegir punto de partida.

| repositorio | licencia | ficheros de código leídos | *hosts* reales | eje | para qué sirve en un encargo |
|---|---|---|---|---|---|
| [`zs-andy/lms-cli`](https://github.com/zs-andy/lms-cli) | **MIT** (verificada por clon) | 75 | **0** | `PLATFORM_PURE` | 🟢 **punto de partida embarcable del estrato Canvas**: tres plataformas, sólo lectura por defecto, *host* en ejecución |
| [`smlfg/ilias-cli`](https://github.com/smlfg/ilias-cli) | **MIT** (verificada por clon) | 36 | 3 | `PLATFORM_SEEDED` | 🟢 patrón de **perfiles de instancia en configuración**: `[instances.X]` en `config.toml`, cuarta institución sin tocar código |
| [`nialvape/utn-mcp`](https://github.com/nialvape/utn-mcp) | **ISC** (verificada por clon) | 77 | **49** | `INSTITUTION` | 🔵 patrón de **enumeración honesta**: no es reutilizable fuera de la UTN, pero su tabla documenta las rarezas una por una |

### Lo que hace `PLATFORM_PURE` a `lms-cli`, en código

- `src/platforms/canvas/discovery.ts:4` descubre contra `https://canvas.instructure.com/api/v1/accounts/search`
  — **el *host* del producto, idéntico para todo cliente**, así que no ata ningún despliegue.
- Los otros 17 literales de *host* del repositorio son **marcadores de posición**: `https://school.edu/`
  (`src/setup.ts:198`, `src/url.ts:98`, `src/cli/shared.ts:83`, `src/platforms/moodle/index.ts:122`),
  `https://placeholder.invalid` (`src/platforms/canvas/index.ts:9`) y la familia `*.example.invalid`
  de los guiones `verify-*.mjs`.
- 🔴 **Ese reparto es justamente el que el instrumento de `p1090` NO sabía ver:** su
  `_PLACEHOLDER` no conocía el TLD `.invalid` de la RFC 2606 ni `school.edu`, y leía **17 de 19**
  como pines reales. **La puerta de este pase lo arregla y conserva los casos en rojo.**

### Lo que hace `INSTITUTION` a `utn-mcp`, en código

`packages/sysacad-asp/src/regionals.ts` es una tabla de **20 regionales en TypeScript**, y su
comentario de cabecera es la mejor documentación de deuda de despliegue que ha leído esta KB:
quedan fuera **FRA** (reCAPTCHA v2), **FRRo** (desafío JS «Verificando tu navegador»), **FRRa** y
**FRSC** (sólo HTTP: *«la clave viajaría en claro»*) y **FRTL** (certificado HTTPS inválido);
`frbb` lleva `passwordMaxLength: 11` porque *«el formulario dice 12 pero hay regionales que truncan
sin avisar»*. 📌 **La federación por institución no abstrae: enumera. Y la enumeración ES el
producto** — por eso no sirve a otra universidad, y por eso tampoco engaña a nadie.

🔵 **Regla de estante que sale de aquí:** ante dos candidatos del mismo estrato, **mirar primero
cuántos literales de *host* REALES lleva el código** (no cuántas instituciones nombra el README).
`0` significa que el cliente pone su despliegue; `N` significa que alguien ya puso el suyo.

## Pase 54 (`p1092`) — El sustrato que la KB no veía porque buscaba en inglés, y el primer MANDO MUERTO del estante

`p1091` dejó este estante con tres registros federados medidos por clon. Este pase añade el
sustrato que apareció al cambiar **la lengua del token de búsqueda**, no el canal (ver
`repos/trending.md` `p1092`), y clasifica cada pieza por su **eje de federación** y por si su
licencia sobrevive a la lectura de los bytes.

### Sustrato nuevo, con licencia adjudicada por los BYTES del clon

| repositorio | licencia (BYTES del clon) | ficheros | eje / papel en el sustrato | por qué está en un estante de FUNDAMENTOS |
|---|---|---|---|---|
| [`clownjee/knowledge-import-pipeline`](https://github.com/clownjee/knowledge-import-pipeline) | Apache-2.0 (11.357 B) | 197 | capa de DATOS curriculares | Convierte libros de texto de educación obligatoria en grafo de conocimiento con relaciones de PRERREQUISITO y lo sirve por MCP. Es la única pieza medida en esta KB que produce el *prerequisite graph* que una tutoría adaptativa necesita como entrada, en vez de consumirlo. |
| [`hhh123014/tianji`](https://github.com/hhh123014/tianji) | MIT (1.066 B) | 1.087 | ARMAZÓN de plataforma | Microservicios de educación en línea (Spring Cloud Alibaba) **con** centro de agentes y enrutado de intención en LangGraph. Es armazón de producto, no demo: el estrato que esta KB sólo tenía en forma de LMS ajeno. |
| [`GuanZhuiGuo/open-character-memory`](https://github.com/GuanZhuiGuo/open-character-memory) | Apache-2.0 (11.364 B) | 141 | capa de MEMORIA | *Runtime* de memoria rol-usuario para agentes de tutoría. Resuelve la pieza que `DeepTutor` resuelve dentro de su propio producto y que, suelta y con licencia permisiva, se puede poner bajo cualquier tutor. |
| [`xby-skill/xby-mathematical-visualization`](https://github.com/xby-skill/xby-mathematical-visualization) | MIT (1.056 B) | 958 | capa de REPRESENTACIÓN | 13 herramientas de visualización matemática sobre JSXGraph, servidas por MCP. Es la salida gráfica que un tutor de matemáticas necesita y que ninguna fila previa de este estante aportaba. |
| [`boyuchengz/canvas-mcp`](https://github.com/boyuchengz/canvas-mcp) | MIT (1.072 B) | 41 | **`PLATFORM_PURE`** | Segundo `PLATFORM_PURE` medido por esta KB, y el de mayor tracción (120★). `CANVAS_BASE_URL` es obligatorio y **sí se lee**; el *token* sólo viaja a ese *host* y los enlaces de paginación a cualquier otro se ignoran (`README` línea 149, verificado en el clon). Sólo expone `GET`. |

### Y la pieza que este estante debe fichar **como advertencia**, no como fundamento

| repositorio | licencia (BYTES) | eje | por qué NO es fundamento |
|---|---|---|---|
| [`akshsgaur/CMUCanvasMCPSErver`](https://github.com/akshsgaur/CMUCanvasMCPSErver) | 🔴 ninguna (14 ficheros) | **`INSTITUTION`** | **Primer MANDO MUERTO del estante (`54-L3`).** Promete dos veces «works with any Canvas instance» y documenta `CANVAS_BASE_URL`, que **ningún fichero `.py` lee**; el defecto real es `base_url="https://canvas.cmu.edu"` en `src/canvas_api.py:15`, y `src/canvas_server.py:31` construye el cliente sin argumentos. **Sin licencia y con la portabilidad desmentida por su propio código.** |
| [`SonAIengine/ku-portal-mcp`](https://github.com/SonAIengine/ku-portal-mcp) | MIT (1.068 B) | **`INSTITUTION`** | 11 *hosts* `*.korea.ac.kr`, **11 de 11 clavados** en constantes de módulo (`PORTAL_BASE`, `SSO_BASE`, `LMS_BASE`, `MYLMS_BASE`, `REGISTRAR_BASE`, `LIBRSV_BASE`). `KU_DEPT_URLS` **existe y se lee**, pero sólo cambia tablones de avisos **dentro** de la Universidad de Corea. **Es referencia de ARQUITECTURA institucional (SSO + LMS + biblioteca + registro en una pieza), no punto de partida embarcable**: servir a una segunda universidad exige editar el código. |

📌 **`54-L6` (consecuencia para este estante, y es de método): una anulación PARCIAL no mueve el
eje.** `ku-portal-mcp` tiene una variable de entorno viva que gobierna `5` de sus `11` *hosts*, y
durante una ejecución de este pase eso lo hizo pasar por `PLATFORM_SEEDED`. **La pregunta correcta
no es «¿hay una variable?», es «¿la hay para CADA *host* que habría que mover?».** Se adjudica por
*host*, sobre su línea de definición. Ver `compose/code/p1092-readme-vs-clone/gate.py`, defecto
`D8`.

## Pase 55 (`p1093`) — El sustrato curricular nacional: la BNCC brasileña entra como estrato propio, y Hispanoamérica entra como conector a Moodle

El censo en español y portugués de este pase (`G1092-1` pagada) separa el sustrato de educación
LATAM en **dos formas distintas**, y la distinción es de arquitectura, no de geografía:

1. **Brasil tiene un ARTEFACTO CURRICULAR NACIONAL consultable** — la **BNCC** (Base Nacional
   Comum Curricular) — y a su alrededor ha crecido un estrato de datos abiertos, APIs, servidores
   MCP y grafos de progresión. **33 de las 39 filas LATAM nuevas son brasileñas.**
2. **Hispanoamérica no tiene equivalente único**, y su sustrato aparece **universidad por
   universidad**, casi siempre como **conector MCP a Moodle**.

Esa asimetría es de **mundo**, no de instrumento: el censo se lanzó con los mismos operadores en
las dos lenguas y los tres controles de `P672` salieron en verde en ambas.

### Estrato BNCC — el dato curricular como sustrato (Brasil)

| repo | licencia | qué es | por qué está aquí |
|---|---|---|---|
| [`bncc-dev/bncc-dados`](https://github.com/bncc-dev/bncc-dados) | MIT | **1.721 aprendizajes** de la BNCC en JSON, SQLite y CSV | la base. Dato abierto verificado, no *scraping* |
| [`bncc-dev/bncc-pacotes`](https://github.com/bncc-dev/bncc-pacotes) | NOASSERTION | paquetes npm/PyPI + servidor MCP sobre `bncc-dados` | el mismo dato, consumible en una línea |
| [`bncc-dev/bncc-benchmark`](https://github.com/bncc-dev/bncc-benchmark) | NOASSERTION | **15.300 respuestas de 17 modelos**: banco de alucinación de LLM sobre la BNCC | 🥇 **medida de calidad, que es justo lo que casi ningún estrato de esta KB tiene** |
| [`eumakerdev/bncc_api`](https://github.com/eumakerdev/bncc_api) | — | API REST abierta del currículo nacional brasileño | la vía HTTP cuando no se quiere MCP |
| [`Juinuuuuw/OpenBNCC`](https://github.com/Juinuuuuw/OpenBNCC) | **MIT (1.090 B, bytes del clon)** | `bncc.db` local + buscador semántico + generador de sugerencias | 🟢 **`PLATFORM_PURE`: la única pieza del censo que se embarca sin tocar código** |
| [`dan-paiva/bncc-retrieval`](https://github.com/dan-paiva/bncc-retrieval) | **MIT (1.069 B)** | recuperación BM25 + *embeddings* de habilidades para un plan de clase | la capa de recuperación, ya resuelta |
| [`reinaldoef-lp/grafo-bncc-matematica`](https://github.com/reinaldoef-lp/grafo-bncc-matematica) | **AGPL-3.0 (34.523 B)** | grafo de **PROGRESIÓN** entre habilidades | 🥇 **resuelve lo que la norma NO define.** 🔴 copyleft fuerte: no entra en derivado cerrado |
| [`FernandoAlmeidaPinto/enem-extractor`](https://github.com/FernandoAlmeidaPinto/enem-extractor) | **MIT (1.079 B)** | troceo de PDF de prueba del ENEM en preguntas | el puente del examen nacional al dato |

🔵 **Lectura de licencia para un encargo brasileño:** la capa de **datos** y la de **recuperación**
son MIT y entran en un derivado cerrado; la capa que más valor pedagógico añade —**la progresión
entre habilidades**— es **AGPL-3.0** y no entra. 📌 **Es el mismo patrón invertido que el `README`
de esta KB describe para los contenidos: el dato es permisivo y el conocimiento sobre el dato es
copyleft.**

### Estrato hispanoamericano — el conector a Moodle, repetido ocho veces

**Cinco de ocho** puentean Moodle o un aula virtual montada sobre Moodle
(`moodle-mcp-unalm` PE, `moodle-mcp-aula-usm` CL, `ucsp-aula-virtual-mcp` PE,
`tuaulavirtual-unam-mcp` MX, `fcefyn-mcp` AR); los demás puentean un SIS propio
(`unlam-mcp` AR sobre MIeL, `sia-unal-mcp` CO sobre SIA). ⇒ **Para Hispanoamérica el sustrato
no es un agente, es el conector MCP a Moodle — y ya existe media docena, casi todos MIT, y
TODOS atados a un campus concreto.** Ver `compose/patterns.md` `P675`.

🔴 **Lo que este estante NO gana y se dice:** ninguna de las ocho piezas hispanoamericanas pasa de
**6 ★**, ninguna tiene estudio de resultado de aprendizaje, y **tres de ocho no tienen fichero de
licencia**. Es sustrato **real** y es sustrato **joven**; venderlo como maduro sería mentir.

## Pase 56 (`p1094`) — El estrato SIAKAD: el hueco de SIS con licencia permisiva se CIERRA, y lo cierra Indonesia

`p1092` dejó escrito que **«el hueco de SIS bajo licencia permisiva sigue abierto»** y
`p1093` lo repitió. Este pase lo cierra, y no con una pieza: con **un estrato entero**
que esta KB no veía porque nunca preguntó por él en su propia jerga.

**`siakad`** — *Sistem Informasi Akademik*, el término indonesio para un SIS —
devuelve **4.698 repositorios**. Esta KB tenía **cero filas** de todos ellos.

### El estante, verificado por CLON y con licencia leída de los BYTES de la raíz

| repo | licencia (bytes del clon) | ★ | qué es | eje | ¿eje aplicable? |
|---|---|---|---|---|---|
| [`adhiariyadi/Sistem-Informasi-Akademik-Sekolah-Laravel`](https://github.com/adhiariyadi/Sistem-Informasi-Akademik-Sekolah-Laravel) | **MIT** (1.069 B) | 529 | SIAKAD de centro escolar sobre Laravel; la pieza con más estrellas del estrato | `INSTITUTION` | 🔴 **no** (1.039 ficheros, 849 de terceros) |
| [`ikhsan3adi/absensi-sekolah-qr-code`](https://github.com/ikhsan3adi/absensi-sekolah-qr-code) | **GPL-3.0** (35.149 B) | 504 | asistencia por código QR multi-rol | `INSTITUTION` | sí |
| [`ryandaaa/siakad`](https://github.com/ryandaaa/siakad) | **MIT** (1.063 B) | 138 | SIAKAD moderno: Laravel 12 + TailwindCSS + Alpine | `INSTITUTION` | sí |
| [`MuhammadDicky/SIAKAD-PT`](https://github.com/MuhammadDicky/SIAKAD-PT) | GPL-3.0 *(por API, **no** clonado)* | 110 | SIAKAD de educación superior sobre CodeIgniter | — | no medido |
| [`lacsapadnan/Sistem-Informasi-Sekolah`](https://github.com/lacsapadnan/Sistem-Informasi-Sekolah) | **MIT** (1.069 B) | 60 | sistema de información escolar sobre Laravel | `INSTITUTION` | sí |
| [`mjaya69703/siakad-pt.internal-dev.id`](https://github.com/mjaya69703/siakad-pt.internal-dev.id) | **MIT** (1.076 B) | 47 | «Neco Siakad», sistema académico de educación superior | `INSTITUTION` | 🔴 no (530 ficheros) |
| [`nitinegoro/siakad-terpadu`](https://github.com/nitinegoro/siakad-terpadu) | **Apache-2.0** (11.358 B) | 36 | SIAKAD integrado | `INSTITUTION` | 🔴 no (2.488 ficheros, 1.888 de terceros) |
| [`gludugbanyu/cbt-eschool`](https://github.com/gludugbanyu/cbt-eschool) | **MIT** (1.063 B) | 33 | examen por ordenador (CBT) para las pruebas AKM | `INSTITUTION` | 🔴 no (803 ficheros) |
| [`sira313/rapkumer`](https://github.com/sira313/rapkumer) | 🔴 **a medida, NO COMERCIAL** (3.140 B) | 19 | boletines del *Kurikulum Merdeka* | `INSTITUTION` | sí |
| [`ikhsan-rfl/api-sekolah`](https://github.com/ikhsan-rfl/api-sekolah) | **MIT** (1.076 B) | 16 | API de datos de centros de toda Indonesia | `PLATFORM_PURE` | sí |

🔴 **`sira313/rapkumer` NO ES EMBARCABLE** — ver `agents/trending.md` `94-F2`: su
licencia a medida prohíbe expresamente cobrar por instalación o soporte. GitHub la
publica como `NOASSERTION`.

### La capa de DATO NACIONAL, que es lo que no tiene equivalente en otras regiones

Indonesia opera dos sistemas estatales con los que todo centro y toda universidad
está obligada a hablar, y **ambos tienen SDK abiertos**:

| repo | licencia (bytes) | ★ | sistema estatal |
|---|---|---|---|
| [`dapodix/dapodik`](https://github.com/dapodix/dapodik) | **MIT** (1.069 B) | 5 | **Dapodik** — base de datos nacional de centros. SDK Python en PyPI |
| [`virbo/yii2-wsfeeder`](https://github.com/virbo/yii2-wsfeeder) | **GPL-3.0** (35.122 B) | 6 | **PDDIKTI Feeder** — reporte obligatorio de universidades al ministerio |
| [`novay/dapodik-api`](https://github.com/novay/dapodik-api) | MIT *(por API, **no** clonado)* | 6 | Dapodik, API no oficial |
| [`adereksisusanto/dapodik-api-php`](https://github.com/adereksisusanto/dapodik-api-php) | MIT *(por API, **no** clonado)* | 5 | Dapodik para PHP |

⛔ **`putradimas/dapodik-sdk` (MIT, 5★) existe y está DEPRECADO por su autor** — se
nombra para que ningún pase lo redescubra como novedad.

📌 **Lectura para un encargo:** este es el único estrato del censo de esta KB donde
existe una **obligación legal de reporte** (`PDDIKTI`) con **librería abierta para
cumplirla**. `technology` 62 midió que «el obligado que paga» no genera capa
agentica; **aquí el obligado existe, la capa de integración también, y la capa
agentica sobre ella está vacía.** Es el hueco mejor delimitado que ha producido este
fichero.

### Lo que este estante NO dice

🔴 **El eje de federación NO es aplicable a 5 de las 14 piezas clonadas** y por eso su
casilla queda vacía en vez de rellenada: aplicar un instrumento fuera de su clase de
calibración produce un veredicto con la misma pinta que uno bueno (`56-L2`).
🔴 **Las cuatro filas marcadas «por API, no clonado» NO pagan la obligación 67.**

## Pase 57 (`p1095`) — El estrato francés: una plataforma CERRADA con un ecosistema de clientes no oficiales, y la cobertura de licencia más alta medida fuera del inglés

🔴 **Francia no se parece a nada que esta KB haya catalogado, y la diferencia es ARQUITECTÓNICA, no de tamaño.** Indonesia (`p1094`) es SIAKAD: plataformas de campus **abiertas** con conectores encima. Hispanoamérica (`p1093`) es Moodle: una plataforma **abierta** con conectores encima. **Francia es Pronote — un producto PROPIETARIO de Index-Éducation — y todo el código abierto a su alrededor son CLIENTES NO OFICIALES de su API.** ⇒ 📌 **En un encargo francés no se construye SOBRE la plataforma: se construye CONTRA una API que el proveedor puede cortar.** Es un riesgo de dependencia que ni LATAM ni Indonesia presentan.

Licencia **leída de los BYTES de la raíz del clon** (obligación 67), estrellas y *push* por `search/repositories`, existencia por `git ls-remote` (control inventado `gmilano/repo-inventado-control-1095` **MUERTO**, luego el instrumento discrimina).

| repo | licencia **POR BYTES** | ★ | *push* | qué es |
|---|---|---|---|---|
| [`bain3/pronotepy`](https://github.com/bain3/pronotepy) | **MIT** (1.062 B, `4f074ab7dccb`) | **251** | 2026-09-03 | 🥇 **el cliente canónico de Pronote en Python**, y la fila de más estrellas de todo el estrato francés |
| [`delphiki/hass-pronote`](https://github.com/delphiki/hass-pronote) | **MIT** (1.065 B, `275d0cbb563c`) | 117 | **2026-12-05** | integración Pronote para Home Assistant; la más viva del estrato |
| [`Naereen/ParcourSup.py`](https://github.com/Naereen/ParcourSup.py) | **MIT** (1.169 B, `80660aac7010`) — la API decía `NOASSERTION` | 17 | 2020-02-08 | clon didáctico en Python 3 del algoritmo de **Parcoursup**, la plataforma estatal de admisión universitaria |
| [`LelouBil/PronoteLib`](https://github.com/LelouBil/PronoteLib) | **MIT** (1.071 B, `6ab2226ff492`) | 16 | 2023-08-17 | librería Java contra instancias Pronote |
| [`xFufly/fossnote`](https://github.com/xFufly/fossnote) | 🔴 **AGPL-3.0** (34.651 B, `9ab059917ca5`) — la API decía `NOASSERTION` | 16 | 2026-09-26 | **Pronote libre y auto-alojable**: el único intento de sustituir la plataforma en vez de consultarla |
| [`EduWireApps/pronote-notifications-api`](https://github.com/EduWireApps/pronote-notifications-api) | **MIT** (1.067 B, `f0f22e5a791b`) | 15 | 2021-09-05 | API de notificaciones sobre Pronote |
| [`PapillonApp/papillon-v5`](https://github.com/PapillonApp/papillon-v5) | 🔴 **GPL-3.0** (35.148 B, `8b1ba204bb69`) | 13 | 2023-09-03 | cliente alternativo **multi-plataforma**: Pronote + EcoleDirecte + Skolengo tras una sola interfaz |
| [`Litarvan/pronote-api-client-java`](https://github.com/Litarvan/pronote-api-client-java) | 🔴 **GPL-3.0** (35.156 B, `ed6df5443dc3`) | 11 | 2019-12-15 | cliente Java; **siete años sin empujar** |

🟢 **COBERTURA DE FICHERO DE LICENCIA — y es el contraste más fuerte del pase.** `p906` midió que en hindi, coreano, japonés, tailandés, vietnamita e indonesio **la norma es NO tener fichero de licencia**; `p1094` midió **88,1 % sin licencia** en el estrato indonesio. **El estrato francés de plataforma-cliente: 8 de 8 CON fichero de licencia (100 %).** La capa agéntica francesa: **3 de 5 (60 %)**. ⇒ 📌 **La ausencia de licencia no es una propiedad de «no publicar en inglés»: es una propiedad de CADA comunidad. Francia no publica en inglés y licencia como si lo hiciera.** `p906` generalizó desde siete canales que compartían algo más que el idioma.

⛔ **Hueco declarado, no rellenado:** `PapillonApp` tiene versiones posteriores a la `v5` catalogada aquí; este pase sólo verificó por bytes la que el censo devolvió. **No se afirma que `v5` sea la vigente.**

## Pase 58 (`p1096`) — El sustrato árabe: volumen alto, reutilizabilidad casi nula, y la transliteración que resulta no ser árabe

Censo completo y *tokens* declarados antes de probarlos en `repos/trending.md` `p1096`.
Licencias **por BYTES del clon** (obligación 67).

### `96-S1` — La cobertura de licencia del canal árabe es de 0 % a 7,5 %, y eso CIERRA `G1095-5`

Sobre **412 filas** devueltas por los 12 *tokens* declarados, **46 llevan fichero de licencia
según la API = 11,2 %** — y esa cifra está inflada por tres *tokens* contaminados. Por *token*:

| *token* | filas | con licencia | % | filas a 0★ | máx ★ |
|---|---|---|---|---|---|
| `madrasati` | 40 | **0** | **0,0 %** | 35 | 2 |
| `مدرستي` | 40 | 2 | 5,0 % | 35 | 1 |
| `مدرسة` | 40 | 3 | 7,5 % | 37 | 4 |
| `تعليم` | 40 | 3 | 7,5 % | 33 | 5 |
| `taleem` | 40 | 3 | 7,5 % | 37 | 3 |
| `ta3lim` | 40 | **0** | **0,0 %** | 39 | 1 |
| `madrasa` | 40 | 4 | 10,0 % | 21 | 11 |
| `massar` | 40 | 4 | 10,0 % | 23 | 30 |
| `alef education` | 12 | **0** | **0,0 %** | 10 | 1 |
| `edunet` | 40 | 9 | 22,5 % | 14 | 100 |
| `noor` | 40 | 18 | 45,0 % | 3 | 398 |

🔴 **El `madrasati` saudí —el *token* de producto más limpio del censo— tiene CERO ficheros de
licencia en 40 filas.** Los dos *tokens* con cobertura alta (`noor` 45 %, `edunet` 22,5 %) **son
los dos más contaminados**: sus repositorios licenciados son `tuist/Noora` (sistema de diseño para
CLIs en Swift, 398★), `NoOrm.Net` (acceso a datos en C#, 93★), `noorjahan-qbittorrent` (un tema de
qBittorrent, 179★) y los proyectos de prácticas de la *Edunet Foundation* india. **Ni uno es
software educativo árabe.**

⇒ 📌 **`58-L2` — `G1095-5` SE CIERRA A FAVOR DE `p906`, Y LA VARIABLE CANDIDATA ERA LA CORRECTA.**
`p906` dijo «fuera del inglés la norma es no tener licencia» sobre siete canales asiáticos; el
francés dio **100 %** y abrió la duda. `G1095-5` nombró la **madurez** como variable candidata y
anotó que «nadie ha medido un canal asiático cuyo pico tenga 251★». **Medido ahora: el canal árabe
tiene un pico de 2★ entre repos educativos genuinos y una cobertura de 0–7,5 %.** El francés, pico
251★ y cobertura 100 %. **La madurez explica el contraste; la lengua no.**

### `96-S2` — 🥇 La transliteración NO es un *token* de la lengua que translitera

`madrasa`/`madrasah` es el *token* con más licencias del bloque árabe (4 de 40) — **y los cuatro
son de Indonesia y Bangladés, no del mundo árabe**: `najmaweb/madrasah` (*Sistem Informasi
Madrasah*), `Nukotani/Klien-absen-CLI-Elearning-Madrasah` (*«Buat absen»*),
`NAIMULHAQUEJOY/Madrasa-Management-System` y `mair-community/madrasa` (Marruecos, la excepción).

⇒ 📌 **`58-L3` — UNA LEY NUEVA, Y CORRIGE LA OBLIGACIÓN 77 EN SU PROPIO TERRENO: un *token*
transliterado no pertenece a la lengua de origen, sino a TODAS las lenguas que tomaron prestada la
palabra.** `madrasah` es indonesio y bengalí tanto como árabe, porque Indonesia es el mayor país
de mayoría musulmana del mundo. **La fuga no es hacia homógrafos de lengua general —el fallo que
`54-L4` describió con `canvas`— sino hacia OTRA REGIÓN ENTERA.** 🔴 **Y la fuga apunta a un
estrato que esta KB YA tenía catalogado: el SIAKAD indonesio de `p1094`.** Así que la Clase C de
mi sobre no midió el Golfo ni el Magreb: **midió APAC otra vez, con otra palabra.**
🔵 **Consecuencia operativa: la obligación 77 debe pedir, para cada *token* transliterado, la
LISTA DE LENGUAS PRESTATARIAS antes de atribuir sus resultados a una región.**

### `96-S3` — La API dice `NONE` y los bytes lo confirman 10 de 10: el fallo de la API es de `NOASSERTION`, no de `NONE`

Muestra aleatoria (`random.seed(1096)`) de **10 repositorios que la API declara sin licencia**, de
los *tokens* árabes y de producto, **clonados y leída la raíz**: `ELFADILI-Ilyass/Syst-me-de-Gestion-Universitaire`
(49 ficheros), `kg-boss/madrasati` (38), `hamadase-dev/-` (34), `tareq-alomari/SoftWare-Enginner-Tareq-Al-Omari`
(474), `abodahmaj/madrasati-support` (7), `immigration-office/Satter-School` (5),
`ilyasbiou18/Math-matiques-` (4), `aamrakan263/Hhhhhhhhhh` (2), `ali7813578yb-code/-` (1),
`bahaatigergamer-beep/madrasati2` (1). **Coinciden 10 de 10: ningún fichero de licencia.**

⇒ 📌 **`58-L5` — EL MODO DE FALLO DE LA API DE LICENCIAS ESTÁ AHORA ACOTADO POR LOS DOS LADOS.**
`p1095` midió que `NOASSERTION` **miente** (`xFufly/fossnote` es AGPL-3.0, `sairo-cyber/pronoteConnect`
es GPL-3.0-or-later, ambos salían `NOASSERTION`). Este pase mide que **`NONE` NO miente: 10 de 10.**
🔵 **La obligación 67 no se relaja —seguimos leyendo bytes—, pero ahora se sabe DÓNDE paga: el
clon es indispensable ante `NOASSERTION` y es confirmatorio ante `NONE`.** **Sobre 412 filas con
11,2 % de cobertura, eso significa que el 88,8 % se puede descartar por API sin clonar.**

## Pase 59 (`p1097`) — El sustrato UDISE+: el acrónimo nacional vuelve a ser el *token* limpio, y los TRES repositorios más grandes del estrato no tienen licencia

`p1094` encontró que `siakad` —acrónimo de dominio indonesio— era el *token* más limpio jamás
medido aquí, y `p1095` encontró que el acrónimo DESNUDO (`ENT`) era el peor posible. El hindi
permite arbitrar entre las dos: **`udise` (Unified District Information System for Education, el
censo escolar nacional indio) devuelve 186 repositorios y es el *token* de Clase A que paga.**

### El cúmulo de datos UDISE+, verificado por bytes

| repo | licencia (leída del fichero) | ficheros | qué aporta |
|---|---|---|---|
| `gsidhu/udise-csv-data` | **Unlicense** (1.211 B, dominio público) | 811 | los informes UDISE ya extraídos a CSV |
| `gsidhu/udise-district-dump` | **MIT** (1.075 B) | 6 | raspador del panel UDISE+ por distrito |
| `UDISE-Plus/udise-school-report-reader` | **MIT** (1.067 B, `LICENSE.txt`) | 50 | *gem* de Ruby que parsea los informes de centro |
| `questworthy/udise-api` | **AGPL-3.0** (34.523 B) | 17 | API de consulta de centros sobre BigQuery |
| `prashantjhaiiitdmj/bihar-secondary-transition-udise` | **MIT** (1.075 B) | 6 | modelos y visualizaciones de transición en Bihar |
| `Monike123/DropOut_Government_Data_Analysis` | **GPL-3.0** | — | análisis de abandono escolar con datos UDISE |
| `TheTechnicalServer/…AutoUDisePlus` | **Unlicense** (1.225 B) 🔵 | 13 | automatización del portal UDISE+ |
| `datameet/udise_schools` | 🔴 **SIN FICHERO DE LICENCIA** | **1.844** | el volcado de centros más grande del cúmulo |
| `avantifellows/India-education-data` | 🔴 **SIN FICHERO DE LICENCIA** | 61 | extractos legibles por máquina de datos oficiales |

### Las plataformas escolares reutilizables del estrato

| repo | licencia | ficheros | qué es |
|---|---|---|---|
| `vidyalayaone/vidyalayaone` | **MIT** (1.069 B) | 555 | sistema de gestión escolar completo, 17★ |
| `simran2104/Apni-Pathshala` | **GPL-3.0** (35.149 B) | 2.035 | seguimiento de alumnado en Django |
| `Geek-a-Byte/Shopner-Pathshala` | **AGPL-3.0** (34.523 B) | 260 | aprendizaje para niñez con discapacidad (**Bangladés**) |
| `HarshNarayanJha/School-Management-Project` | **MIT** (1.074 B) | 194 | gestión de alumnado, exámenes y resultados |
| `DIKSHA-NCTE/NDEAR-DIKSHA-Community` | **MIT** (1.068 B) | **4** | la ÚNICA fila de DIKSHA real de 3.062 — y está vacía |
| `tekdi/shiksha-mfe` | 🔴 **SIN FICHERO DE LICENCIA** | **4.158** | el *front-end* modular de la plataforma Shiksha |
| `shiksha-platform/frontend-modulefederation` | 🔴 **SIN FICHERO DE LICENCIA** | **1.497** | módulos y componentes configurables de Shiksha |
| `shiksha-platform/shiksha-community` | **MIT** (1.073 B) | **2** | 🔴 el repo CON licencia del grupo tiene 2 ficheros |

🔴🔴 **`59-L3` — EN ESTE ESTRATO, EL TAMAÑO Y LA LICENCIA VAN EN DIRECCIONES CONTRARIAS, Y ES
MEDIBLE.** De los 28 repositorios clonados y leídos byte a byte, **los tres más grandes
(`tekdi/shiksha-mfe` 4.158 ficheros, `datameet/udise_schools` 1.844,
`shiksha-platform/frontend-modulefederation` 1.497) NO tienen fichero de licencia**, mientras que
el repositorio del MISMO grupo que sí la tiene (`shiksha-platform/shiksha-community`, MIT)
**contiene 2 ficheros**. ⇒ **Para un encargo, el código que resolvería el problema es
precisamente el que hoy no se puede usar**, y el que se puede usar está vacío. **Esto NO es una
correlación sobre 28 puntos que yo vaya a publicar como tasa: es la descripción de las cuatro
esquinas, y las cuatro están nombradas.**

🔵 **Censo de licencia del estrato, por bytes y no por API:** 28 clonados, **19 con fichero de
licencia y 9 sin él (32,1 % sin concesión)**. La cobertura declarada por
`search/repositories` sobre las filas reutilizables es **22,2 % (B) · 19,4 % (A) · 22,4 % (C)**
⇒ dentro del intervalo `[0 %, 45 %]` que el sobre selló sin dirección (`59-P1e`).

## Pase 60 (`p1098`) — El sustrato alemán es una CAPA DE CLIENTES sobre plataformas cerradas, y el único permisivo de la capa de PLATAFORMA lo publica un Estado: Renania del Norte-Westfalia en BSD-3-Clause

`p1097` midió que en hindi el cúmulo que paga es el **censo escolar nacional** y sus extractores.
En alemán no hay nada equivalente: **el cúmulo que paga es el ecosistema de clientes NO OFICIALES
de WebUntis e IServ**, dos plataformas comerciales cerradas. **64 de las 119 filas de Clase A son
exactamente eso**, y es donde vive casi todo el código permisivo del estrato.

### El cúmulo WebUntis — el más reutilizable medido en alemán

| repo | licencia (vía) | ★ | qué aporta |
|---|---|---|---|
| `github.com/SchoolUtils/WebUntis` | **MIT** (API de búsqueda) | **214** | cliente JavaScript de la API de WebUntis: la pieza canónica del cúmulo |
| `github.com/JonasJoKuJonas/homeassistant-WebUntis` | **MIT** | **160** | componente de Home Assistant: horario, exámenes y ausencias en domótica |
| `github.com/ninocss/UntisPlus` | **MIT** | 48 | cliente Flutter con horario limpio y vista de exámenes |
| `github.com/untisapi/untis4j` | **LGPL-3.0** | 32 | API de Java para WebUntis |
| `github.com/TobiasFranek/webuntis` | **MIT** | 28 | biblioteca de acceso a la API JSON-RPC |
| `github.com/python-webuntis/python-webuntis` | 🔵 **NOASSERTION** | **83** | *bindings* de Python — **`62-L4` dice ÁBRELO, no lo descartes** |
| `github.com/mrousavy/WebUntisSharp` | **MIT** | 14 | envoltorio .NET de la API JSON |
| `github.com/IsAvaible/dart-webuntis` | **BSD-3-Clause** | 5 | envoltorio asíncrono en Dart |
| `github.com/MoFa-Development/plan-b` | **Apache-2.0** | 7 | tabla de sustituciones minimalista |

### El cúmulo IServ, LernSax, mebis y LOGINEO — el mismo patrón, una escala menor

| repo | licencia (vía) | ★ | qué aporta |
|---|---|---|---|
| `github.com/Leo-Aqua/IServAPI` | **MIT** (API de búsqueda) | 19 | módulo de Python contra el servidor escolar IServ |
| `github.com/okok7711/lernsax` | **MIT** | 14 | envoltorio de la API de LernSax (Sajonia) |
| `github.com/githuber110/ranzenpost` | **MIT** | 9 | la jornada escolar IServ dentro de Home Assistant |
| `github.com/alexcoder04/iserv2go` | **AGPL-3.0** | 5 | biblioteca y CLI de Go, declarada *unofficial* |
| `github.com/MaximilianHausen/better-mebis` | **MIT** | 2 | mejoras de interfaz sobre `lernplattform.mebis.bayern.de` |
| `github.com/CDittich/LogineoNRW_LMS_Manager` | **GPL-3.0** | 0 | gestor del LMS de LOGINEO NRW |
| `github.com/lanis-mobile/lanis` | **GPL-3.0** | **98** | app del **Schulportal de Hesse**, escrita por *«una gruppe schüler»* |

### 🥇 La capa de PLATAFORMA, verificada POR BYTES: ni una sola permisiva, y una excepción estatal

Clonadas las nueve con `git clone --depth 1 --filter=blob:none --sparse` y leído el fichero de
licencia **por bytes y por su línea de título**, no por la API:

| plataforma | repo | fichero | bytes | licencia POR BYTES |
|---|---|---|---|---|
| Moodle | `github.com/moodle/moodle` | `COPYING.txt` | 35.147 | **GPL-3.0** |
| Open edX | `github.com/openedx/edx-platform` | `LICENSE` | 35.136 | **AGPL-3.0** |
| Canvas LMS | `github.com/instructure/canvas-lms` | `LICENSE` | 34.520 | **AGPL-3.0** |
| Chamilo | `github.com/chamilo/chamilo-lms` | `LICENSE` | 35.147 | **GPL-3.0** |
| Odoo | `github.com/odoo/odoo` | `LICENSE` | 43.529 | **LGPL-3.0** |
| OpenEduCat (ERP educativo sobre Odoo) | `github.com/OpenEduCat/openeducat_erp` | `LICENSE` | 8.241 | **LGPL-3.0** |
| **SVWS-NRW** | `github.com/SVWS-NRW/SVWS-SchuelerOnline2.0` | `LICENSE` | 1.527 | 🥇 **BSD-3-Clause**, titular **«Schulverwaltung NRW»** |
| DeepTutor | `github.com/HKUDS/DeepTutor` | `LICENSE` | 11.408 | **Apache-2.0** |
| LlamaTutor | `github.com/Nutlope/llamatutor` | — | — | 🔴 **NINGUNO EN TODO EL ÁRBOL** |

📌 **`60-L4` — EN EDUCACIÓN, LO PERMISIVO NO ESTÁ EN LA PLATAFORMA: ESTÁ EN EL CLIENTE.** Seis de
las seis plataformas grandes son copyleft (cuatro fuertes GPL/AGPL, dos LGPL) y **ninguna es
MIT/Apache/BSD**. En cambio, de las 65 filas reutilizables de Clase A, **27 son permisivas**, y
son casi todas envoltorios de API. ⇒ **Para un encargo que no puede aceptar copyleft, la capa
construible es la de CONECTOR, no la de plataforma. Y es una conclusión de BYTES, no de la
columna `license` de nadie.**

🥇 **La excepción invierte la ley regional de `p1095`.** `p1095` dejó escrito que en Francia el
Estado publica el protocolo y no se obliga; **aquí un Estado alemán (Renania del Norte-Westfalia,
16,7 millones de habitantes) publica su interfaz de administración escolar en BSD-3-Clause**, la
concesión más permisiva de las nueve medidas. ⇒ 📌 **`60-L5`: «el Estado cierra» no es una ley
europea, es una ley FRANCESA. El contraejemplo está a una frontera de distancia y lleva el nombre
del titular en el fichero (`Copyright (c) 2022, Schulverwaltung NRW`).**

🔴 **Y el caso de coste nulo más caro medido nunca aquí: `Nutlope/llamatutor` (2.056★, heredado de
`p1096`) NO TIENE FICHERO DE LICENCIA EN NINGUNA PARTE DEL ÁRBOL.** Comprobado con
`git ls-tree -r --name-only HEAD | grep -iE 'licen[cs]e|copying'` ⇒ **vacío**. Un tutor de IA
citado por media prensa del sector que **hoy nadie puede reutilizar legalmente**, y a cuyo autor le
bastaría con añadir un fichero.

## Pase 61 (`p1099`) — El sustrato polaco: DOS plataformas cerradas, no ninguna, y la pieza más grande del estrato vuelve a no tener licencia

La nominación `#3` de `p1098` mandó probar `T327` «donde puede romperse: un país SIN plataforma
dominante», y declaró Polonia como candidato. **Se midió, y lo primero que cayó fue la premisa de
la nominación: Polonia NO es un país sin plataforma dominante — tiene DOS.**

**Operador declarado:** `gh api search/repositories -f q='<token> in:name,description'
-f per_page=100 -f sort=stars`, *tokens* declarados por clase **antes** de contar
(`compose/code/p1099-operator-vs-rule/censo_pl.py`). **188 filas únicas, 158 educativas polacas,
contaminación 16,0 %.**

| producto | filas | cuota sobre educativas | qué es |
|---|---|---|---|
| **Librus Synergia** | 86 | **54,4 %** | Diario electrónico cerrado, el más extendido en Polonia |
| **VULCAN UONET+** | 68 | **43,0 %** | El otro diario electrónico cerrado (`eduVULCAN`) |
| multi-producto | 4 | 2,5 % | Envoltorios que hablan con los dos a la vez |

⇒ 📌 **`61-L6`: `T327` NO queda refutada — el caso que la refutaría no se ha medido todavía.**
Polonia reproduce exactamente la forma que `T327` predice para una plataforma cerrada (una capa de
clientes NO oficiales), sólo que **duplicada**. Librus solo es el **45,7 % del estrato**, muy por
encima del umbral del 30 % con el que `61-P5` se jugaba la predicción ⇒ **`61-P5` FALLADA**.

### Las piezas reutilizables del estrato polaco

🟢 **Licencia tomada del campo SPDX de la API, que este mismo pase calibró en `40/40` contra
lectura por bytes (`61-P4`) y que por tanto es citable DONDE NO ESTÁ VACÍO.** Las `NONE` y
`NOASSERTION` **no** se afirman: se marcan como no verificadas.

| repo | licencia | ★ | plataforma | qué aporta |
|---|---|---|---|---|
| https://github.com/kapi2289/vulcan-api | **MIT** | 81 | VULCAN | API no oficial de UONET+ en Python — el cimiento del lado VULCAN |
| https://github.com/procaktomasz/LibrusSynergiaHA | **MIT** | 53 | Librus | Integración Home Assistant: notas y asistencia |
| https://github.com/dani3l0/librusik | **MIT** | 52 | Librus | Cliente web autoalojado de Librus Synergia |
| https://github.com/MichalZaniewicz/ha-librus-synergia | **MIT** | 49 | Librus | Integración Home Assistant no oficial |
| https://github.com/kasrow12/LibrusPro | **MIT** | 44 | Librus | Extensión de navegador para Librus |
| https://github.com/zsem-ns/vulcan-api-js | **MIT** | 28 | VULCAN | SDK no oficial de UONET+ en JS/TS |
| https://github.com/krzysztofbury/librus-mcp | **MIT** (por BYTES, 1.071 B) | 19 | Librus | **Servidor MCP** — la pieza agéntica del estrato |
| https://github.com/xdk78/schools | **MIT** | 17 | ambas | Cliente multi-diario: Librus **y** VULCAN |
| https://github.com/andrewkoltsov/librus-sdk | **MIT** | 16 | Librus | SDK y CLI en TypeScript |
| https://github.com/wulkanowy/wulkanowy | **Apache-2.0** | 16 | VULCAN | Cliente Android no oficial de VULCAN UONET+ |
| https://github.com/lomber1/py-librus-api | **MIT** | 14 | Librus | API de Librus en Python |
| https://github.com/shymmq/school-api | **MIT** | 13 | ambas | Envoltorio Kotlin Librus/VULCAN |

🔴 **Y el patrón que se repite por CUARTA vez: la pieza MÁS GRANDE del estrato no tiene fichero de
licencia.** [`Mati365/librus-api`](https://github.com/Mati365/librus-api) lleva **216 ★** —más del
doble que la mayor licenciada— y sale **`NONE`**. Le acompañan `obrotowy/librus-synchro` (17 ★),
`piotr-ginal/librus-scraper` (8 ★) y `gozdal/pylibrus` (6 ★). **59 de las 158 educativas (37,3 %)
no son reutilizables por falta de licencia.** Es el mismo cuadro que `Nutlope/llamatutor` (2.056 ★,
North America), los tres mayores del estrato UDISE+ hindi y los 230 `NONE` alemanes.

🟢 **Pero la higiene polaca es MEJOR que la alemana, y por un factor medible:** **74 de 158
educativas (46,8 %) son permisivas**, frente a las **27 de 119 de la clase A alemana (22,7 %)**
⇒ **`61-L7`: 2,1× más sustrato reutilizable en Polonia que en Alemania sobre poblaciones
construidas con el MISMO operador.** Para un encargo de EMEA del este esto invierte el orden de
preferencia que esta KB tenía implícito.

## Pase 62 (`p1100`) — El sustrato de Oriente Medio y África existe, el cero era del INSTRUMENTO, y lo encuentra el *token* de PRODUCTO LOCAL, no el de lengua

`G1099-3` dejó escrito que Oriente Medio y África era **el único bloque del mundo con cero
artefactos en esta KB tras seis censos**, y que el cero probablemente era de instrumento porque
«los *tokens* de lengua no llegan allí» (el «árabe» de `p1096` devolvió **Indonesia**). **`62-P4`
predijo `1`-`4` artefactos reutilizables y declaró ANTES el criterio para decidir de quién era el
cero. Salieron `4`: ACERTADA, en el borde alto de la banda.**

**Instrumento:** búsqueda por *token* de **producto y currículo local** (`CBC`, *school management
Kenya*, *Rwanda education platform*) en vez de por lengua ⇒ **11 candidatos**, `git ls-remote` ⇒
**9 vivos, 2 muertos**, `git clone --depth 1` ⇒ **9 clonados**, licencia **leída por bytes** en la
raíz. **Control inventado `gmilano/repo-inventado-control-p1100` MUERTO** ⇒ el instrumento
discrimina.

| repo | licencia POR BYTES | último *commit* | país | sirve para derivado cerrado |
|---|---|---|---|---|
| https://github.com/Moha-abshir/SMS | **MIT** (1.071 B · 162 normalizado) | 2026-12-16 | Kenia | 🟢 **sí** |
| https://github.com/Daveson012009/openlearn-africa | **MIT** (1.070 B · 162 normalizado) | 2026-12-02 | panafricano | 🟢 **sí** |
| https://github.com/masakhane-io/masakhane-mt | **MIT** (1.068 B · 162 normalizado) | 2022-06-14 | panafricano | 🟢 sí, pero **parado hace 4 años** |
| https://github.com/Rwanda-AI-Network/SomaAI | **Apache-2.0** (11.352 B) | 2026-03-08 | Ruanda | 🟢 **sí** |
| https://github.com/manthedan26/Edudata-Rwanda | 🔴 **cesión de derechos al NISR** (504 B) — ver `T341` | 2026-10-29 | Ruanda | 🔴 **NO** |
| https://github.com/SamuelEusabius/radicore | 🔴 **NINGÚN fichero de licencia** | 2026-11-26 | Kenia | 🔴 no |
| https://github.com/infojktechcode/School-Management-System | 🔴 **NINGÚN fichero de licencia** | 2026-11-30 | Kenia | 🔴 no |
| https://github.com/mwangaza12/school-management-system | 🔴 **NINGÚN fichero de licencia** | 2026-12-11 | Kenia | 🔴 no |
| https://github.com/easamuel/sms | 🔴 **NINGÚN fichero de licencia** | 2026-09-25 | Nigeria | 🔴 no |

📌 **`62-L3` — EL CERO DE ORIENTE MEDIO Y ÁFRICA ERA DEL INSTRUMENTO, y queda demostrado por el
criterio que `62-P4` declaró antes de medir.** Seis censos por *token* de LENGUA devolvieron `0`;
un censo por *token* de PRODUCTO devolvió **9 repositorios vivos y 4 reutilizables**, cuatro de
ellos con *commit* de los últimos tres meses. **El bloque no estaba vacío: estaba fuera del alcance
del aparato de medida.** ⇒ Extiende `61-L*` y la ley de `travel 80`: *una ausencia medida con un
instrumento que no alcanza la población no es una ausencia, es un silencio del instrumento.*

🔴 **La higiene es MALA y es el hallazgo regional de verdad: `4` de `9` repositorios VIVOS y
RECIENTES no tienen fichero de licencia alguno** (44,4 %), y los cuatro son precisamente los
sistemas de gestión escolar más completos del estrato (Django multi-inquilino con M-Pesa, React +
Prisma con 14 roles, Laravel/Filament, PHP con currículo nigeriano). **Nadie puede reutilizarlos
hoy, y a sus autores les costaría un fichero.** Compárese: permisivas `4/9` = **44,4 %**, frente al
**46,8 %** polaco (`p1099`) y al **22,7 %** alemán de clase A (`p1098`) ⇒ **África se parece más a
Polonia que a Alemania en cobertura, pero la ausencia aquí es de FICHERO, no de permiso.**

⚠️ **Dos candidatos que la búsqueda nombró NO EXISTEN:** `3LChapoh/school` y
`DavBelM/educode-rwanda` dan **`git ls-remote` fallido**. Se declara porque es el mismo patrón que
`p1099` cazó en otro instrumento: **el buscador describe con confianza repositorios que no
resuelven** (`G1100-4`).

## Pase 63 (`p1101`) — El sustrato de Norteamérica EXISTE y es canadiense: una provincia publica su sistema de información escolar entero bajo Apache-2.0

**`G1099-8` llevaba NUEVE pases sin cerrar y éste la cierra por el lado que nadie había probado.**
`p1100` recomendó aplicar a Canadá y México el método que acababa de funcionar en África —*acrónimo
administrativo, no lengua*— y predijo que México rendiría más. **Rindió CERO, y Canadá SIETE.**

| Repo | Licencia (POR BYTES) | Bytes · `sha256_12` | Qué es | Último *commit* |
|---|---|---|---|---|
| `github.com/bcgov/EDUC-STUDENT-ADMIN` | **Apache-2.0** | 11.357 · `c71d239df917` | Administración de alumnos y solicitudes de **PEN** (Personal Education Number); *backend* + *frontend* | 2026-12-16 |
| `github.com/bcgov/EDUC-GRAD-ADMIN` | **Apache-2.0** | 11.358 · `cfc7749b96f6` | «Admin UI for Graduation Records and Assessment Data (GRAD)»; trae `tests-e2e/` | 2026-12-16 |
| `github.com/bcgov/EDUC-INSTITUTE-API` | **Apache-2.0** | 11.358 · `cfc7749b96f6` | «Service for districts, schools & authorities» — el registro institucional | 2026-11-30 |
| `github.com/bcgov/EDUC-SOAM-API` | **Apache-2.0** | 11.357 · `c71d239df917` | «An API for the Student Online Access Module for the Ministry of Education» | 2026-11-30 |
| `github.com/bcgov/EDUC-EDX-API` | **Apache-2.0** | 11.357 · `c71d239df917` | API del intercambio de datos educativos (**EDX**) entre distritos y ministerio | 2026-11-30 |
| `github.com/bcgov/EDUC-CURRICWS` | **Apache-2.0** | 11.357 · `c71d239df917` | El currículo de B.C. *como servicio*. 🔴 **Último *commit* 2020-12-15: VIVO como *ref*, PARADO como obra** | 2020-12-15 |
| `github.com/bcgov/BC-Policy-Framework-For-GitHub` | 🔴 **CC-BY-4.0** — no es software | 12.826 · `5f4c658e6538` | La política de uso de GitHub del Gobierno de B.C. Útil como PRECEDENTE de gobernanza, no como dependencia | 2025-05-16 |

🥇🥇🥇 **`63-L3` — EL PREDICTOR DE UN SUSTRATO NACIONAL REUTILIZABLE NO ES EL ACRÓNIMO NI LA LENGUA:
ES SI LA ADMINISTRACIÓN PUBLICA CÓDIGO.** Se mide en las dos mitades del mismo censo, el mismo día,
con el mismo instrumento:

- **México tiene el aparato administrativo MEJOR NOMBRADO de la región** —`SEP`, `SIGED`, `CURP`,
  acuerdos publicados en el `DOF`— **y CERO repositorios.** Lo que publica son **PDF**: el
  `Acuerdo SIGED`, el `DOF_200318`, guías de descarga de boleta. El `SIGED` es, en palabras de la
  propia OCDE, un sistema de información del alumnado **que la Secretaría provee a todas las
  escuelas** — y cuyo código no es público.
- **Canadá no tiene acrónimo federal de currículo** —la educación es competencia provincial, que es
  justo lo que hace fracasar la búsqueda por acrónimo nacional— **y sin embargo rinde SIETE
  artefactos, SEIS de ellos Apache-2.0, cuatro con *commits* de este mismo mes.** No los pone el
  Estado federal: los pone **UNA PROVINCIA**, `bcgov`.

⇒ 📌 **La pregunta del censo deja de ser «¿cómo se llama el aparato?» y pasa a ser «¿tiene el aparato
una organización en GitHub?». `SEP` no es un homógrafo —`63-P5` falló justamente por eso: los
resultados SÍ eran de la Secretaría— es una administración que publica DOCUMENTOS.**

🔵 **Y la consecuencia de encargo es inmediata: para una cuenta de Norteamérica, el sustrato abierto
que de verdad existe es el de B.C. y está en el eje SIS/registro (alumno, institución, graduación,
intercambio), NO en el eje pedagógico.** `EDUC-STUDENT-ADMIN` y `EDUC-INSTITUTE-API` son el esqueleto
de datos sobre el que un agente puede razonar; `EDUC-CURRICWS` es el único que tocaba contenido
curricular **y lleva seis años sin tocarse.**

📏 **Hallazgo lateral medido y reproducible — la huella de Apache-2.0 en este censo tiene DOS tamaños
a UN byte de distancia: 11.357 B (×4) y 11.358 B (×2).** `diff` dice `0a1 > $`: **el byte es una
LÍNEA EN BLANCO INICIAL** y el texto de la licencia es por lo demás idéntico. ⇒ **`63-L5`: la
constante de bytes de `62-L6` (`technology`) se reproduce aquí, pero el ruido NO es la línea de
copyright —Apache-2.0 no la lleva en el cuerpo— sino un `\n` de cabecera. Un normalizador que sólo
quite copyright no colapsa estos dos; hace falta `strip()`.**

## Pase 64 (`p1102`) — El sustrato canadiense SE REPRODUCE 6/6 un día después, y la ausencia de una organización resulta NO SER MEDIBLE

🟢 **Primera re-verificación de un censo regional de esta KB al día siguiente, y pasa limpia.** Los seis repositorios que `p1101` publicó como el sustrato abierto de Norteamérica siguen vivos, **medidos uno a uno con `git ls-remote --exit-code` y con control inventado MUERTO en la misma tanda**:

| repo | licencia | qué cubre | vivo hoy |
|---|---|---|---|
| [`bcgov/EDUC-STUDENT-ADMIN`](https://github.com/bcgov/EDUC-STUDENT-ADMIN) | Apache-2.0 | alumnado y `PEN` (identificador provincial) | 🟢 VIVO |
| [`bcgov/EDUC-GRAD-ADMIN`](https://github.com/bcgov/EDUC-GRAD-ADMIN) | Apache-2.0 | graduación y evaluación | 🟢 VIVO |
| [`bcgov/EDUC-INSTITUTE-API`](https://github.com/bcgov/EDUC-INSTITUTE-API) | Apache-2.0 | distritos, escuelas y autoridades | 🟢 VIVO |
| [`bcgov/EDUC-SOAM-API`](https://github.com/bcgov/EDUC-SOAM-API) | Apache-2.0 — `LICENSE` **11.357 B**, `sha256₁₂ c71d239df917` | acceso en línea del alumnado | 🟢 VIVO |
| [`bcgov/EDUC-EDX-API`](https://github.com/bcgov/EDUC-EDX-API) | Apache-2.0 | intercambio de datos entre centros | 🟢 VIVO |
| [`bcgov/EDUC-CURRICWS`](https://github.com/bcgov/EDUC-CURRICWS) | Apache-2.0 | 🔴 currículo como servicio, **sin *commit* desde 2020-12-15: vivo como *ref*, PARADO como obra** | 🟢 VIVO |

🔴 **Y la nominación que pedía censar «el resto de Canadá» resultó NO PAGADERA TAL COMO ESTABA ESCRITA.** Pedía probar con `git ls-remote` si existen más organizaciones provinciales. **Ese instrumento no puede responder esa pregunta:**

| sonda | resultado |
|---|---|
| `bcgov/repo-inventado-control-p1102` — org REAL, repo inventado | **MUERTO** |
| `org-inventado-control-p1102/x-p1102` — org INVENTADA, repo inventado | **MUERTO** |

⇒ 📌 **`64-L3`: `git ls-remote` prueba PRESENCIA y no puede probar AUSENCIA de una organización — las dos ausencias responden idéntico.** 🔴 **Los otros dos instrumentos tampoco discriminan, y cada uno falla en una dirección distinta: `gh api orgs/{login}` devuelve `exit 1` con el MISMO cuerpo de 415 B para `bcgov`, para el inventado y para `ontariogov` (falso negativo universal), y `curl` sobre la página de la organización da `403` para real e inventado por igual (lo bloquea el proxy).** **Tres instrumentos, tres modos de fallo, cero discriminación ⇒ `G1102-5`.**

🟢 **Lo que SÍ queda probado, y amplía el mapa: `ongov/ontario-design-system` VIVO** ⇒ **Ontario tiene organización en GitHub, y su *slug* es `ongov`, NO el `ontariogov` que `p1101` nominó** (`ontariogov/ontario` MUERTO). **`cds-snc/notification-api` VIVO** ⇒ el Servicio Digital Canadiense también publica. 🔴 **De los siete *slugs* de educación sondeados dentro de `ongov` y `cds-snc`, los siete MUERTOS — y eso NO prueba que Ontario no publique educación: adivinar nombres nunca es un censo** (`G1102-6`). **`64-P6` queda NO ADJUDICABLE y NO se cobra como acierto.**

🔴 **Corrección a la huella de Apache-2.0 de `p1101`, que este estante cita:** el `11.357 B` de `EDUC-SOAM-API` **es correcto**, pero **publicarlo como constante de la licencia era un error**. `OmarAxis/meska-brain` sirve **11.340 B** del mismo Apache-2.0, y el `diff` da exactamente tres líneas: `http`→`https` en L3 y L195 (**+1 B** cada una) y el apéndice relleno en L189 (`Copyright [yyyy] [name of copyright owner]` → `Copyright 2026 Meska AI`, **−19 B**). **Neto −17 B.** ⇒ 📌 **`64-L2`: el recuento de bytes NO identifica una concesión Apache-2.0; hay que normalizar primero. La constante es RECUPERABLE y el normalizador está escrito y con control negativo** (`compose/code/p1102-licence-channel-gate/`, asertos `A3` y `B2` verdes).

## Pase 65 (`p1103`) — El SIS que respalda UNESCO SÍ tiene código y está vivo, pero el *slug* que se encuentra es un callejón sin salida de hace seis años

**Cómo se llegó aquí, porque el camino ES el hallazgo.** La pata agéntica trajo `tixuz/openemis-mcp`, un servidor MCP sobre **OpenEMIS**, el sistema de información escolar de **UNESCO + KORDIT**. Esta KB lleva 65 pases buscando sustrato de SIS reutilizable, así que se fue a por la plataforma. 🔴 **El *slug* que cualquiera encontraría —`OpenEMIS/OpenEMIS-Core`— es una CÁSCARA: 11 ficheros, último *commit* `2020-10-07`, Dockerfile y `docker-compose.yaml`, y NINGÚN fichero de licencia.** Cinco *slugs* hermanos sondeados (`OpenEMIS-SIS`, `OpenEMIS`, `OpenEMIS-Classroom`, `openemis-core-src`, `OpenEMIS-Core-Source`): **los cinco MUERTOS.**

🟢 **La fuente real estaba escrita en el README de la cáscara, en una línea de `git clone`:** `OpenEMIS/core`.

| repo | licencia POR BYTES del clon | *commit* | ficheros | qué es |
|---|---|---|---|---|
| [`OpenEMIS/core`](https://github.com/OpenEMIS/core) | **GPL-2.0** — `LICENSE` **15.518 B**, `sha256₁₂ b6f03c6715ee` | 🟢 **2026-12-09** | **64.345** | 🟢 **El SIS escolar completo: `api/` CakePHP + interfaz. VIVO.** |
| [`OpenEMIS/OpenEMIS-Core`](https://github.com/OpenEMIS/OpenEMIS-Core) | 🔴 **ningún fichero de licencia** | 🔴 2020-10-07 | 11 | la cáscara Docker que apunta a la anterior |

📌 **`65-L4`: en esta industria la pieza grande y viva puede estar detrás del *slug* que NO se parece al nombre del producto, y el puente es una línea de `git clone` dentro del README del *slug* muerto.** 🔵 **Consecuencia de método, barata y repetible: cuando un *slug* evidente sale paralizado y sin licencia, LEER SU README antes de declarar la ausencia.** 🔴 **Y lo contrario también se dice: los cinco hermanos adivinados salieron muertos, así que adivinar nombres sigue sin ser un censo (`G1102-6` en pie).**

### Lo que un encargo tiene que saber de `OpenEMIS/core` antes de tocarlo

- **Es GPL-2.0, no permisiva.** Para un entregable de cliente eso es **`sidecar`, no `fork` embebido**: la obligación se dispara al **distribuir**, no al servir (a diferencia de la AGPL de `blend-ed/openedx-mcp` y de `andikadevs/pddikti`).
- 🔴 **Su propio árbol declara DOS licencias en el canal de manifiesto, y una está en ruta de PRIMERA PARTE.** El `composer.json` raíz dice **`GPL-2.0`** (coherente con el fichero); **`api/composer.json` dice `MIT`** — el valor por defecto del esqueleto de CakePHP, nunca cambiado. ⚠️ **No es contradicción de concesión del proyecto, pero sí es el mismo defecto de canal de `64-L1` en un repositorio de 64.345 ficheros: quien lea `api/composer.json` concluirá MIT.**
- 🟢 **El árbol `vendor/` NO es una contradicción:** CakePHP es MIT y los paquetes `korditpteltd/*` son GPL-2.0. **Eso es licenciamiento transitivo normal y se declara para que nadie lo cuente como hallazgo.**

🥇🥇 **Y aquí este pase encontró su SÉPTIMO defecto de instrumento, en el repositorio que más importaba.** `identify_text` clasificó este `LICENSE` como **`LGPL-3.0`**. Es **GPL-2.0**. Causa: el texto de la GPL-2.0 termina diciendo *«use the GNU Lesser General Public License instead of this License»* para bibliotecas, y mi casado de subcadenas sobre el DOCUMENTO ENTERO leyó esa **MENCIÓN** como la licencia misma. 🔴 **Y falló PERMISIVO por TERCERA vez en el pase: LGPL-3.0 (rango 2) concede más que GPL-2.0 (rango 1).** 🟢 **Corregido (`C7`): la identificación se ancla al BLOQUE DE TÍTULO, donde una licencia se nombra A SÍ MISMA, y solo cae al documento entero si el título no resuelve. Añadidas `GPL-2.0` y `LGPL-2.1`, que la tabla no tenía. 5 asertos nuevos, 3 de ellos controles negativos.** ⇒ 📌 **`65-L5`: un texto de licencia es un documento que HABLA de otras licencias; identificarlo por subcadena global es leer sus citas como si fueran su concesión.**

### Los demás repositorios abiertos de este pase, por bytes

| repo | licencia POR BYTES | *commit* | ficheros | nota |
|---|---|---|---|---|
| [`blend-ed/openedx-mcp`](https://github.com/blend-ed/openedx-mcp) | **AGPL-3.0** — 34.524 B, `sha256₁₂ 8d56b405468a` | 2026-10-22 | 64 | administración y autoría de Open edX (*release* Ulmo) |
| [`EduBase/MCP`](https://github.com/EduBase/MCP) | **MIT** — 1.064 B, norma **`89b846adb1df`** | **2026-12-19** | 76 | 🟢 MCP **de fabricante**, empujado ayer |
| [`blazickjp/arxiv-mcp-server`](https://github.com/blazickjp/arxiv-mcp-server) | **Apache-2.0** — 11.344 B, norma **canónica** | 2026-12-11 | 115 | adyacente: investigación, no aula |
| [`ckz/edu_data_mcp_server`](https://github.com/ckz/edu_data_mcp_server) | **MIT** — 1.060 B, norma `89b846adb1df` | 🔴 2025-03-22 | 8 | API del Urban Institute; **parado 21 meses**, y su `package.json` **no lleva campo `license`** |
| [`tixuz/openemis-mcp`](https://github.com/tixuz/openemis-mcp) | ⛔ **`BUSL-1.1`** — 647 B. **NO es código abierto** | 2026-06-16 | 136 | ver `agents/top.md` pase 65 |

⚠️ **`G1103-6` — declarado y NO medido:** `TapXWorld/ChinaTextbook` salió VIVO por `git ls-remote` y su clon **no terminó dentro del presupuesto de este pase** (es un corpus de PDF, no código). **No se le atribuye licencia ni tamaño: se deja nombrado y sin medir, que es lo honesto, en vez de copiar la cifra de un agregador.**

## Pase 66 (`p1104`) — El corpus publicado de esta KB aguanta la auditoría: 22 lecturas por bytes, 18 ya correctas, 6 *fixtures* exactos y UN solo veredicto que cambia

**La nominación `#1` de `p1103` pedía pasar los siete defectos `C1`-`C7` por los veredictos de licencia YA PUBLICADOS aquí. Hecho, y el resultado va en contra de lo que la nominación suponía.** Censo extraído de `agents/top.md` + `repos/foundations.md` + `verticals/solutions.md`: **`1.673` filas con *slug* y licencia · `1.197` *slugs* distintos.**

### La única corrección de veredicto del pase

| fila | publicaba | sirve hoy (BYTES) | clase |
|---|---|---|---|
| `repos/foundations.md:3836` · https://github.com/pascalhubacher/ilias-mcp | 🔴 **`AGPL-3.0`** | 🟢 **`GPL-3.0`** — `LICENSE` **35.149 B** · `sha256₁₂ 3972dc9744f6` | **IDENTIDAD**, dirección **sobre-restrictiva** |

🟢 **Las otras cinco filas de esta KB sobre el mismo *slug* ya decían `GPL-3.0`, y `agents/top.md:3342` publicaba el recuento correcto (`35.149 B`).** 📌 **Es un error de una celda, no del expediente: la base ya sabía la respuesta y una fila la contradecía.** ⚠️ **La celda se deja donde está y se corrige AQUÍ, por escrito, porque reescribir una línea de un pase anterior rompería su trazabilidad; quien compile esta KB debe tomar `GPL-3.0` como el veredicto vigente de `pascalhubacher/ilias-mcp`.**

### Los 22 repositorios abiertos por bytes en este pase

| *slug* | lo que publicaba esta KB | lo que sirve hoy | adjudicación |
|---|---|---|---|
| https://github.com/pascalhubacher/ilias-mcp | `AGPL-3.0` en una fila, `GPL-3.0` en cinco | `GPL-3.0` · `35.149 B` · `3972dc9744f6` | 🔴 **CAMBIA** |
| https://github.com/OpenOLAT/OpenOLAT | `Apache-2.0` + fila con `NOASSERTION` | `Apache-2.0` · `10.982 B` · `6dbc5b605ed0` | 🟢 ya correcto |
| https://github.com/frappe/education | `GPL-3.0` + `NOASSERTION` | `GPL-3.0` · `license.txt` **19 B** · `1fcecf395312` | 🟢 ya correcto |
| https://github.com/openeducat/openeducat_erp | `LGPL-3.0` + `NOASSERTION` | `LGPL-3.0` · `8.241 B` · `528f84036800` | 🟢 ya correcto |
| https://github.com/langfuse/langfuse | «MIT con exclusión POR DIRECTORIO + EE comercial» | `1.646 B` `9ee6ca42e813` + `ee/LICENSE` `2.633 B` `760f5202be4f` | 🥇 **EXACTO** |
| https://github.com/learning-commons-org/knowledge-graph | split: código MIT, dato por conjunto, `5.789 B` `d849ffef4f98` | `LICENSE.md` `5.789 B` · `d849ffef4f98` | 🥇 **EXACTO** |
| https://github.com/mattermost/mattermost-plugin-legal-hold | «NO ES CÓDIGO ABIERTO: Mattermost Source Available License» (`p1073`) | `2.551 B` · `9c48deab8f3a` | 🥇 **EXACTO** |
| https://github.com/Arize-ai/phoenix | «Elastic License 2.0 — NO es open source» (`p1080`) | `3.794 B` · `1c5916f5112e` | 🥇 **EXACTO** |
| https://github.com/mayan-edms/mayan-edms | «Apache-2.0 POR PUNTERO», `586 B` `c9acd0d51507` | `586 B` · `c9acd0d51507` | 🥇 **EXACTO** |
| https://github.com/archivesspace/archivesspace | «Educational Community License 2.0 POR PUNTERO», `748 B` `2b0d256954a7` | `COPYING` `748 B` · `2b0d256954a7` | 🥇 **EXACTO** |
| https://github.com/BerriAI/litellm | «MIT excepto `litellm/enterprise/`» (bytes `p891`) | `1.435 B` `4a5f5d029fb0` + `litellm/enterprise/LICENSE.md` `2.223 B` `a3160d1176cb` | 🟢 ya correcto |
| https://github.com/Ubanillx/NovaCloudEdu | `CC BY-NC-SA 4.0` | `1.323 B` · `9e8ff85776a4` | 🟢 ya correcto |
| https://github.com/samvera/hyku | `Apache-2.0` + `NOASSERTION` | `Apache-2.0` · `682 B` · `76f849a868d5` | 🟢 ya correcto |
| https://github.com/IQSS/dataverse | `Apache-2.0` + `NOASSERTION` | `Apache-2.0` · `LICENSE.md` `10.889 B` · `194b865caa80` | 🟢 ya correcto |
| https://github.com/pawtograder/platform | `GPL-3.0` + `NOASSERTION` | `GPL-3.0-or-later` por aviso · `658 B` · `61d7698783f4` | 🟢 ya correcto |
| https://github.com/CaviraOSS/PageLM | «PageLM Community License», no comercial | `8.563 B` · `c834209c5f33` | 🟢 ya correcto |
| https://github.com/bncc-dev/bncc-benchmark | MIT (código) + CC BY 4.0 (dato) | `911 B` · `d19733bb7540`, texto **en portugués** | 🟢 ya correcto |
| https://github.com/bncc-dev/bncc-pacotes | MIT + CC BY 4.0 + identidad visual no licenciada | `1.299 B` · `86bf5f5e6306` | 🟢 ya correcto |
| https://github.com/moodle/moodle | `GPL-3.0` (el `AGPL-3.0` de la fila es de Canvas) | API: `GPL-3.0` | 🔵 **`C8`, defecto MÍO** |
| https://github.com/eumakerdev/bncc_api | `MIT` (el `NOASSERTION` de la fila es de `bncc-pacotes`) | API: `MIT` | 🔵 **`C8`, defecto MÍO** |
| https://github.com/ufal/udpipe | `MPL-2.0` (el `GPL-3.0` de la fila es de Moodle/ILIAS, **en prosa**) | `MPL-2.0` `16.725 B` `1f256ecad192` (`p922`) | 🔵 **`C9`, defecto MÍO** |
| https://github.com/tixuz/openemis-mcp | `BUSL-1.1` sobre manifiesto `MIT` (`p1103`) | tercer canal (API): `NOASSERTION` | 🟢 ya correcto |

🥇 **`frappe/education` es el caso que explica la mitad de los `NOASSERTION` de esta base: su fichero de licencia tiene `19 BYTES` y dice literalmente `License: GNU GPL V3`.** No es el texto de la GPL — es un puntero. **Por eso ningún identificador automático lo reconoce, y por eso esta KB lleva razón en las DOS filas: `GPL-3.0` es la concesión y `NOASSERTION` es lo que sirve el canal.** 📌 **Las dos filas no se contradicen: documentan canales distintos. Mi detector las leyó como conflicto porque compara TOKENS, no CANALES.** ⇒ **`G1104-2`.**

🔴 **Dos *slugs* del censo se publicaron aquí SIN que esta KB tuviera el texto, y hoy lo tiene:** `mattermost/mattermost-plugin-legal-hold` y `mayan-edms/mayan-edms` constaban ya con sus bytes de pases anteriores, así que **la deuda real era CERO**. **Lo que este pase aporta no es texto nuevo: es la REPRODUCCIÓN de seis *fixtures* contra los bytes servidos hoy, y las seis cuadran.**

## Pase 67 (`p1105`) — La hipótesis del apéndice es FALSA, y aun así los dos Apache cortos SÍ son Apache canónico: la unidad era la REGIÓN, no el fichero

**Esto paga la nominación `#2` de `p1104` y CIERRA la laguna `G1104-5`.** La hipótesis estaba declarada
en el sobre con su refutador: los recuentos crudos cortos de `OpenOLAT` (**10.982 B**) y de
`IQSS/dataverse` (**10.889 B**) se deberían al apéndice «How to apply the Apache License» ausente, y al
normalizar **ambos colapsarían** en la clase canónica.

🔴 **REFUTADA, y se publica como refutada.** Al correr el normalizador de `p1103` **sin alterarlo**
sobre el FICHERO ENTERO salen **TRES clases distintas**, no una:

| fichero | bytes crudos | `sha256₁₂` crudo | norm. fichero entero | ¿apéndice? |
|---|---|---|---|---|
| [`vladimir-aubrecht/StatementParser`](https://github.com/vladimir-aubrecht/StatementParser) `LICENSE` | `11.352` | `c86db2874f42` | `9.008` / `6e31c1c038c4` | 🟢 **sí** |
| [`OpenOLAT/OpenOLAT`](https://github.com/OpenOLAT/OpenOLAT) `LICENSE` | `10.982` | `6dbc5b605ed0` | `9.648` / `2a804f304168` | 🔴 **no** |
| [`IQSS/dataverse`](https://github.com/IQSS/dataverse) `LICENSE.md` | `10.889` | `194b865caa80` | `9.686` / `74b9132a807f` | 🔴 **no** |

🥇 **Y la dirección del error delata la causa: los ficheros CORTOS normalizan MÁS LARGO que el
canónico.** Si el apéndice fuera toda la historia, quitarlo los dejaría más cortos, no más largos.
⇒ **Los dos cortos no es que les falte texto: es que les falta el apéndice Y ADEMÁS AÑADEN texto
propio.** Y lo añaden **por motivos distintos**, que es exactamente la condición que el sobre declaró
como **FALLO y no como parcial** ⇒ 🔴 **`67-P4` FALLA, declarado.**

| fichero | qué añade de su cosecha | bytes añadidos |
|---|---|---|
| `OpenOLAT/OpenOLAT` | **DOS bloques «Additional license statement»** sobre las bases de código de `olat.org` (Universität Zürich / OLAT Zentrum) y de `openolat.org` (frentix GmbH, desde OLAT 7.1) | cola de `~1.100 B` tras los términos |
| `IQSS/dataverse` | Una **cabecera propia** («The Dataverse software is licensed under the Apache License, Version 2.0…») **más el *boilerplate* del apéndice YA RELLENADO y subido al principio** | cabecera `45 B` + cola `590 B` |

### 🥇🥇🥇 Pero la concesión SÍ es canónica, y se demuestra cambiando la unidad de medida

El fichero entero es la unidad equivocada. Al recortar la **región `§1`-`§9`** —de
`TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION` hasta el cierre de términos— y
normalizar sólo eso, las **tres** clases colapsan en **UNA**:

| fichero | región `§1`-`§9` normalizada | cómo se halló el final |
|---|---|---|
| `vladimir-aubrecht/StatementParser` | `8.906` / **`6fd904caa8a1`** | `END OF TERMS AND CONDITIONS` |
| `IQSS/dataverse` | `8.906` / **`6fd904caa8a1`** | `END OF TERMS AND CONDITIONS` |
| `OpenOLAT/OpenOLAT` | `8.906` / **`6fd904caa8a1`** | 🔴 **separador propio `*  *  *`** |

⇒ 🟢 **Veredicto embarcable: `OpenOLAT/OpenOLAT` e `IQSS/dataverse` conceden Apache-2.0 CANÓNICO, con
el cuerpo de la licencia SIN MUTAR, verificado por igualdad de huella contra un tercer fichero
independiente.** **`8.906 B` / `6fd904caa8a1` entra como la huella de la región de términos de
Apache-2.0 para toda la flota.**

🔴 **Y el defecto del mundo que esto destapa: `OpenOLAT/OpenOLAT` NO TIENE la línea
`END OF TERMS AND CONDITIONS`** (`grep -c` = **0**; `dataverse` y el canónico = **1**). **No hay
frontera legible por máquina entre donde acaba la concesión Apache y donde empiezan las cláusulas
propias del proyecto.** Lo único que separó las dos cosas fue el separador `*  *  *` del propio
OpenOLAT. 📌 **Cualquier analizador que recorte «de A a B» FALLA ABIERTO sobre este repositorio y se
traga las cláusulas añadidas como si fueran Apache.**

⇒ 📌 **`67-L2` (corrige y extiende `65-L5`): el tamaño de un fichero de licencia no dice nada del
alcance de la concesión, y el hash del fichero ENTERO tampoco. La unidad correcta es la REGIÓN DE
TÉRMINOS delimitada por los marcadores de la propia concesión — y cuando un proyecto BORRA el marcador
de cierre, el normalizador de fichero entero informa una diferencia FALSA.** **Tres ficheros, tres
clases por fichero, UNA sola clase de concesión.**

**Instrumento: `compose/code/p1105-apache-terms-region/`, `gate.py` + `test_gate.py` + `snapshot.json`,
ESCRITO Y EJECUTADO — 34 asertos, 34 verdes, 0 rojos, 9 CONTROLES NEGATIVOS**, entre ellos `F16`, que
muta una palabra del cuerpo (`perpetual`→`revocable`) y comprueba que el instrumento **deja de**
declararlo canónico.

🟢 **Dos *fixtures* más de esta KB reproducen BYTE A BYTE contra los bytes servidos hoy**
(`10.982`/`6dbc5b605ed0` y `10.889`/`194b865caa80`, publicados por `p1104`), **más el de
`ilias-mcp`** (`35.149`/`3972dc9744f6`). **Tres de tres.**

⚠️ **Discrepancia DECLARADA Y NO RESUELTA (`G1105-1`):** `repos/foundations.md:3036` publica la
normalización de OpenOLAT como **`9.645` / `8dee0d6f762a`**; con el normalizador de `p1103` este pase
mide **`9.648` / `2a804f304168`**. **Tres bytes y un hash distinto.** No se afirma cuál está mal: se
declara que **los dos no pueden ser el mismo normalizador** y que la cifra embarcable es la de la
REGIÓN (`6fd904caa8a1`), que no depende de esa discrepancia.

⚠️ **`HL7/fhir-ig-publisher` NO se pudo re-verificar en este pase:** `raw.githubusercontent.com`
devolvió **404 en `master` y en `main`** para la ruta `LICENSE`. **La KB lo cita como `11.357 B` /
`c71d239df917` y esa cifra NO se contradice — se declara NO COMPROBADA HOY** (`G1105-2`).

## `G1105-1` RESUELTA — los «tres bytes» de OpenOLAT eran el síntoma: la cifra publicada NUNCA SE MIDIÓ, SE DEDUJO — añadido `p1106`

**La nominación `#2` de `p1105` pedía resolver `9.645`/`8dee0d6f762a` (publicado en
`repos/foundations.md:3036`) contra `9.648`/`2a804f304168` (medido por `p1105`), y prohibía
expresamente deducirlo (`65-L5`, `67-L2`). Se pagó con UNA descarga.**

### Paso 1 — el mundo NO cambió, y eso se mide antes de discutir normalizadores

| magnitud | valor de hoy | lo que la KB tenía publicado | veredicto |
|---|---|---|---|
| `LICENSE` crudo de `OpenOLAT/OpenOLAT` (`master`) | **`10.982 B`** | `10.982 B` (`:3036`) | 🟢 **idéntico** |
| `sha256[0:12]` del crudo | **`6dbc5b605ed0`** | `6dbc5b605ed0` (`:4561`) | 🟢 **idéntico** |
| `main/LICENSE` | **`404`** | — | la rama es `master`, no `main` |

⇒ 🟢 **La hipótesis «el fichero cambió entre pases» queda REFUTADA POR MEDICIÓN DIRECTA, no por
argumento: tres mediciones independientes (`p1078`, `p1105`, `p1106`) dan los mismos `10.982 B` y el
mismo digest.**

### Paso 2 — el normalizador DE RECORD no reproduce NINGUNA de las dos cifras

Ejecutado `compose/code/p1075-licence-identity/licence_identity.py` —**el único normalizador cuyo
código vive en este repositorio**— sobre el fichero descargado hoy:

| variante ejecutada | bytes normalizados | `sha256[0:12]` |
|---|---|---|
| `normalise_grant` completo (BOM + apéndice + titularidad + colapso) | **`9.752`** | `0dcb6d56dc49` |
| sin quitar apéndice | **`9.752`** | `0dcb6d56dc49` |
| sin quitar titularidad | **`9.752`** | `0dcb6d56dc49` |
| apéndice + titularidad, SIN colapsar espacio | `10.982` | `6dbc5b605ed0` |

🔴 **`9.752` no es `9.645` ni `9.648`: es un TERCER valor.** Y las tres primeras filas coinciden
porque **sobre este fichero `strip_appendix` y `strip_holders` no hacen NADA** (no hay línea
`Copyright (c)` que case ni apéndice `APPENDIX:`): **el único transformador que trabaja es
`collapse_space`, `10.982 → 9.752`.**

### Paso 3 — de dónde salió `9.645`: una RESTA, y la propia KB la dejó escrita

`repos/trending.md:1195` publica OpenOLAT como *«Apache-2.0 operativa SIN apéndice: **`Δ 411`
caracteres normalizados frente al canon**»*, y el canon que esa misma línea publica es **`10.056`**.

```
10.056 (canon publicado)  −  411 (delta declarado)  =  9.645  ←  la cifra publicada, EXACTA
```

📌 **`68-L2` — LA CIFRA `9.645` NO ES UNA MEDIDA, ES UNA DEDUCCIÓN, y por eso no la reproduce ningún
normalizador.** La regla que esta KB ya tenía escrita (`65-L5`, `67-L2`: «no vale deducirlo») estaba
siendo INCUMPLIDA por una fila de su propio sustrato. **El «desacuerdo de tres bytes» era una
comparación entre un número medido y un número restado.**

### Paso 4 — y el canon publicado tampoco se reproduce, lo que agranda el defecto

Descargado el Apache-2.0 canónico de `apache.org` (`200`) y pasado por el MISMO normalizador:

| fuente del canon | crudo | normalizado con el normalizador DE RECORD | lo que la KB publica |
|---|---|---|---|
| `apache.org/licenses/LICENSE-2.0.txt` | `11.358 B` | **`9.124`** / `4a5e494e44b9` | **`10.056`** / `b529026153b1` |
| tal como se sirve en repos (`numbas/Numbas`) | **`11.357 B`** / `c71d239df917` | — | `11.357` / `c71d239df917` 🟢 |

🔴 **El normalizador cuyo código está en el repositorio NO produce `10.056` sobre el canon: produce
`9.124`.** ⇒ **Toda la familia de cifras `norm` de esta KB procede de un normalizador que NO es el
que está versionado aquí.** 🟢 **En cambio las cifras CRUDAS sí reproducen**: `11.357`/`c71d239df917`
sale hoy, byte a byte, de `numbas/Numbas`, **un repositorio que esta KB no había leído nunca**, y es
exactamente la cifra que `G1105-2` daba por NO COMPROBADA en `HL7/fhir-ig-publisher`.
⇒ 🟢 **`G1105-2` se cierra en su parte comprobable: el número no estaba mal, es la constante
canónica de Apache-2.0 tal como se sirve en GitHub, y un segundo repositorio la confirma.**
**La diferencia `11.358` vs `11.357` es UN byte: el salto de línea final.**

📌 **`68-L3` — EN ESTA KB LO CRUDO ES REPRODUCIBLE Y LO NORMALIZADO NO.** El par `(bytes, sha)` del
fichero tal cual se sirve ha reproducido exacto en todos los casos medidos hoy; la columna `norm` ha
dado **cinco** valores distintos para un MISMO fichero inmutable a lo largo de los pases
(`9.008` · `9.645` · `9.648` · `9.686` · `9.752`). **El recorrido es de `744 B`, no de `3 B`: la
laguna se llamaba «tres bytes» y era 248 veces mayor.** 🔵 **Recomendación operativa: publicar SIEMPRE
el par crudo y tratar `norm` como derivado no citable hasta que su normalizador esté versionado.**

## Constantes de licencia medidas HOY por bytes, y una que desmiente al detector ingenuo — añadido `p1106`

| concesión | bytes / `sha256[0:12]` | reproducida en | nota |
|---|---|---|---|
| **GPL-3.0 canónica** | `35.147` / `8ceb4b9ee5ad` | `moodle/moodle` (`COPYING.txt`) **y** `ILIAS-eLearning/ILIAS` (`LICENSE`) | 🟢 **dos repos, fichero BYTE-IDÉNTICO** |
| **Apache-2.0 servida en repos** | `11.357` / `c71d239df917` | `numbas/Numbas` | = la cifra de `G1105-2` |
| **MIT de Microsoft** | `1.141` / `c2cfccb812fe` | `generative-ai-for-beginners` **y** `AI-For-Beginners` | byte-idéntica en dos repos |
| **AGPL-3.0** (Open edX) | `35.136` / `e12d78569742` | `openedx/edx-platform` | `11 B` menos que GPL-3.0 canónica |
| **AGPL-3.0** (Frappe) | `33.893` / `db1a87ba81e8` | `frappe/lms` (`license.txt`, minúsculas) | nombre de fichero NO canónico |
| **EE propietaria de PrairieLearn** | `2.538` | `ee/` **y** `course-agent/` | byte-idéntica en ambos directorios |

🔴 **EL DEFECTO QUE ESTO DESTAPA, Y ES DE MI PROPIO INSTRUMENTO.** Un detector que busca la cadena
`GNU AFFERO` en el CUERPO del fichero clasifica **GPL-3.0 como AGPL-3.0**, porque el **`§13` de
GPL-3.0 nombra a la AGPL tres veces** (`grep -c -i affero` = **3** en `moodle/moodle/COPYING.txt`).
**Mi primer detector marcó `moodle`, `ILIAS` y `PrairieLearn` como AGPL: `3` de `28` = `10,7 %` de
error.** 🟢 **Corregido en el mismo pase: el detector válido lee SÓLO las 4 primeras líneas no vacías
(el TÍTULO) y descarta el cuerpo.** ⇒ 🟢 **`T370` de `p1105` —el único error de 1.673 veredictos—
QUEDA REPRODUCIDO DE FORMA INDEPENDIENTE, en otro instrumento y sobre otros dos repositorios: no era
una anécdota de `ilias-mcp`, es el modo de fallo estructural de cualquier detector de subcadena.**

## Piezas de FUNDAMENTO nuevas en este fichero, verificadas por bytes — añadido `p1106`

| repo | licencia (del fichero) | bytes / `sha256[0:12]` | por qué es fundamento |
|---|---|---|---|
| https://github.com/adlnet/xAPI-Spec | `Apache-2.0` | `11.525` / `a1587287ff04` | especificación de datos de aprendizaje (xAPI/TinCan); sustrato de analítica |
| https://github.com/Ed-Fi-Alliance-OSS/Ed-Fi-Data-Standard | `Apache-2.0` | `10.173` / `a6cba85bc92e` | estándar de datos de SIS; **383 artefactos legibles por máquina** |
| https://github.com/numbas/Numbas | `Apache-2.0` | `11.357` / `c71d239df917` | motor de evaluación matemática en navegador |
| https://github.com/edanalytics/earthmover | `Apache-2.0` | `11.349` / `428201d4f1cd` | ETL de datos educativos a Ed-Fi |
| https://github.com/mitodl/agent-kit | `BSD-3-Clause` | `1.499` / `8afd1cd502a7` | andamiaje de agentes de MIT Open Learning |
| https://github.com/1EdTech/openbadges-specification | 🔴 **ninguna** | — | **21 sondas, 0 `200`: el estándar de credenciales NO lleva fichero de licencia** |

**Los `6` dan `LIVE` por `git ls-remote`.** 🔴 **Y el último es un caso de coste nulo para su autor
otra vez: `1EdTech` publica el estándar de Open Badges sin fichero de licencia, de modo que hoy nadie
puede reutilizarlo con certeza jurídica.** **NADIE MIRA ESTA EJECUCIÓN EN VIVO ⇒ DECLARADO Y NO HECHO**
(`G1104-10`, 26.º pase).

## Pase 69 (`p1107`) — 🥇🥇🥇 `G1106-5` NO excedía un pase: el «sustrato entero» eran DIEZ CELDAS, y el remedio no es recuperar el normalizador perdido sino tirarlo

🔴 **La frase que bloqueó esta laguna se escribió sin contar.** `G1106-5` declaró la columna `norm`
irreparable *«porque repararlo es re-normalizar el sustrato entero y eso excede un pase»*. **Censo
mecánico de coste de red CERO, hecho ANTES de gastar nada** (obligación 84, que la nominación `#1` de
`p1106` exigía explícitamente):

| población | medida | instrumento |
|---|---|---|
| Cifras `norm` publicadas EN LÍNEA | **5** | `grep -oE 'norm\.?\s*\`[0-9][0-9.,]*\`'` |
| Tablas con columna `norm` en cabecera | **2**, con **5** celdas de par `norm`/huella | detector cabecera + separador |
| **Celdas `norm` publicadas, TOTAL** | **≈ 10, en 3 ficheros de 8** | suma |
| Pares CRUDOS `(bytes, sha256₁₂)`, para contraste | **194**, con **81** digests distintos | `grep` del par |

⇒ 📌 **`69-L1` — EL SUSTRATO `norm` ES EL `5 %` DEL SUSTRATO CRUDO, NO SU TOTALIDAD.** Lo que
mantuvo la laguna abierta no fue su tamaño: fue que **nadie la había medido antes de declararla
inabordable.** 🔵 **La lección es de método y vale para toda la flota: una laguna que se declara
«demasiado grande para un pase» necesita el recuento ANTES que el adjetivo.**

### La medida: `0` de `5` en normalizado, `6` de `6` en crudo

Las **seis** licencias que hay detrás de cada celda `norm` se descargaron hoy y se re-normalizaron
con el **único normalizador versionado en este repositorio**, `compose/code/p1075-licence-identity`:

| fichero | crudo medido | `sha256₁₂` crudo | `norm` de `p1075` | `grant_id` de `p1075` | ¿reproduce CRUDO? | ¿reproduce NORM? |
|---|---|---|---|---|---|---|
| `OpenOLAT/OpenOLAT` `LICENSE` | `10.982` | `6dbc5b605ed0` | `9.752` | `0dcb6d56dc49` | 🟢 **sí** | 🔴 no (publicado `9.645`/`8dee0d6f762a` **y** `9.648`/`2a804f304168`) |
| `openeducat/openeducat_erp` `LICENSE` | `8.241` | `528f84036800` | `7.832` | `5ea8f8405873` | 🟢 **sí** | 🔴 no (publicado `7.832`/`77693175841d`) |
| `vladimir-aubrecht/StatementParser` `LICENSE` | `11.352` | `c86db2874f42` | `9.124` | `4a5e494e44b9` | 🟢 **sí** | 🔴 no (publicado `9.008`/`6e31c1c038c4`) |
| `IQSS/dataverse` `LICENSE.md` | `10.889` | `194b865caa80` | `9.796` | `cf66ca716bd6` | 🟢 **sí** | 🔴 no (publicado `9.686`/`74b9132a807f`) |
| canon `apache.org/licenses/LICENSE-2.0.txt` | `11.358` | `cfc7749b96f6` | `9.124` | `4a5e494e44b9` | 🟢 **sí** | 🔴 no (publicado `10.056`/`b529026153b1`) |
| `numbas/Numbas` `LICENSE` | **`11.357`** | **`c71d239df917`** | `9.124` | `4a5e494e44b9` | 🟢 **sí** | — (sólo se publicó crudo) |

🟢 **`69-P1` ACERTADA con margen: predije `≤ 2` reproducciones y salieron `0`; el umbral de
refutación estaba declarado en `≥ 5` y escrito en el sobre antes de la primera descarga.**

### 🔴 Y dos modos de fallo que un recuento de bytes NO detecta

1. **`69-L2` — UNA LONGITUD `norm` PUEDE COINCIDIR MIENTRAS LA CONCESIÓN DIFIERE.**
   `openeducat` normaliza a **`7.832`**, que es **exactamente** la cifra publicada, y su huella es
   `5ea8f8405873`, que **no** es la publicada `77693175841d`. ⇒ **Una celda que publica longitud sin
   digest no es más segura: es INFALSABLE.** Es la misma lección que `p941` dejó escrita sobre
   `learner-credential-wallet`, confirmada ahora por una vía distinta.
2. **`69-L3` — DOS CELDAS DE ESTA KB SE CONTRADICEN ENTRE SÍ SOBRE UN FICHERO INMUTABLE.**
   `OpenOLAT` tiene publicadas `9.645`/`8dee0d6f762a` (línea `3036`) y `9.648`/`2a804f304168`
   (línea `4561`). **No es que no reproduzcan: es que no pueden ser ambas ciertas.** El defecto no
   era de reproducibilidad, era de coherencia interna, y llevaba pases publicado.

### 🥇🥇 El remedio correcto es SUSTITUIR la columna, no recuperar el normalizador (`69-P2`, pagada)

**El normalizador versionado COLAPSA lo que la columna `norm` separaba, y eso lo vuelve mejor, no
peor.** Tres ficheros Apache-2.0 de **tres tamaños crudos distintos** y **tres digests crudos
distintos** caen en **UNA sola clase de concesión**:

| clase `grant_id` | ficheros | crudos | qué decía la columna `norm` |
|---|---|---|---|
| **`4a5e494e44b9`** | `apache.org` canon · `numbas/Numbas` · `vladimir-aubrecht/StatementParser` | `11.358` · `11.357` · `11.352` | 🔴 **los separaba**: `10.056` y `9.008` |
| `0dcb6d56dc49` | `OpenOLAT/OpenOLAT` | `10.982` | `9.645` / `9.648` |
| `5ea8f8405873` | `openeducat/openeducat_erp` | `8.241` | `7.832` |
| `cf66ca716bd6` | `IQSS/dataverse` | `10.889` | `9.686` |

⇒ 📌 **`69-L4` — LA PREGUNTA «¿CUÁNTO MIDE NORMALIZADA?» ES LA PREGUNTA EQUIVOCADA.** La buena es
**«¿es la MISMA concesión?»**, y ésa la responde un `grant_id` reproducible desde cero con código que
está en este repositorio. 🟢 **Sustitución publicada para las seis celdas descargadas: úsese la
columna `grant_id` de la tabla anterior y trátese `norm` como derivado NO CITABLE.**
🔵 **Lo CRUDO se mantiene y se recomienda: ha reproducido `6/6` hoy, igual que en `p1104` y `p1106`.**

🟢 **`numbas/Numbas` cierra del todo la constante de Apache servida:** `11.357 B` /
`c71d239df917`, **byte a byte lo que esta KB publicaba**, y la diferencia con el canon de
`apache.org` (`11.358 B`) **es UN byte: el salto de línea final.**

### Piezas de FUNDAMENTO sin fichero de licencia, reproducidas con 8 sondas en vez de 21

Censo de **60** *slugs* de los tres estantes curados, **56** con fichero de licencia encontrado:

| *slug* | papel | sondas | veredicto |
|---|---|---|---|
| `1EdTech/openbadges-specification` | estándar de Open Badges, **81** artefactos legibles por máquina | 8, `0` × `200` | 🔴 **sin fichero** — reproduce `G1106-6` |
| `Nutlope/llamatutor` | tutor sobre Llama 3.1 | 8, `0` × `200` | 🔴 **sin fichero** |
| `NicolasViruel/moodle-utn-mcp` | 🆕 servidor MCP sobre Moodle | 8, `0` × `200` | 🔴 **sin fichero** |
| `pius-code/sakai-mcp` | 🆕 servidor MCP sobre Sakai | 8, `0` × `200` | 🔴 **sin fichero** |

⚠️ **El escalón de nombre de fichero importa y se publica entero:** de los `56` encontrados, **`51`
están en `LICENSE`**, `2` en `license.txt`, `1` en `LICENSE.md`, `1` en `COPYING.txt` y **`1` en
`docs/License.txt`**. 🔴 **Una sonda de UN solo nombre habría fabricado 5 ausencias falsas**, que es
exactamente la mina `#330` de `p1106` reproducida con otro instrumento.

## Pase 70 (`p1108`) — 🥇🥇🥇 El sustrato de concesión de esta estantería, clasificado por fin: `38` slugs, `43` ficheros, **`17` concesiones**

**La nominación `#1` de `p1107` pedía terminar la sustitución de la columna `norm` por `grant_id`
sobre el sustrato crudo entero. Hecho, con el operador declarado y el coste contado antes de gastar.**

### El censo, por los tres canales

| canal | qué mide | clases distintas sobre los mismos 43 ficheros |
|---|---|---|
| crudo `(bytes, sha256₁₂)` | **si es el mismo FICHERO** | **39** |
| `grant_id` (`p1075`) | identidad de concesión, 2 ejes cerrados | **21** |
| `grant_id2` (`p1108`) | identidad de concesión, 7 ejes cerrados | **17** |

📌 **El canal crudo sobre-cuenta concesiones `2,29×`; el normalizador vigente todavía `1,24×`.**
🔴 **Y la cifra que esta estantería publicaba — `194` pares / `81` digests, heredada de la
nominación — NO REPRODUCE bajo ninguno de los tres operadores que se probaron (`205`/`78`,
`265`/`105`, `2.898`). La nominación exigía comprobar su premisa y no publicó el operador con que
la midió.** Ver `agents/trending.md` `p1108`, `70-L1`.

### Las clases que fusionan varios ficheros — el valor está aquí

| `grant_id2` | ficheros | dispersión de bytes | concesión | ejemplo |
|---|---|---|---|---|
| **`04679f751831`** | **11** | `11.308` – `11.558` (**250 B**) | Apache-2.0 ✅ | [`greedo/python-xbrl`](https://github.com/greedo/python-xbrl) |
| **`fe2a9817987f`** | **8** | `1.068` – `1.100` | MIT ✅ | [`bex-co/beancount-io`](https://github.com/bex-co/beancount-io) |
| **`59602efb3508`** | **6** | `35.147` – `35.178` | ⛔ GPL-3.0 | [`moodle/moodle`](https://github.com/moodle/moodle) |
| **`425193beb817`** | **4** | `33.893` – `34.522` (**629 B**) | ⛔ AGPL-3.0 | [`instructure/canvas-lms`](https://github.com/instructure/canvas-lms) |
| **`0649ae4c33c0`** | **2** | `35.119` – `35.136` | ⛔ AGPL-3.0 **+ añadido de edX** | [`openedx/edx-platform`](https://github.com/openedx/edx-platform) |

🔵 **Léase la columna de dispersión: 11 ficheros Apache-2.0 con OCHO longitudes distintas son UNA
concesión.** Cualquier fila de esta KB que presentara dos de ellos como licencias distintas estaba
contando maquetación.
🟢 **Y la fila `0649ae4c33c0` es la que prueba que el normalizador no fusiona de más:** el añadido
*«EdX Inc. wishes to state, in clarification of the above license terms…»* **mantiene a Open edX
separado del AGPL-3.0 limpio, que es lo correcto** — un estudio que lo tratara como AGPL genérico
se perdería la aclaración que el propio titular quiso poner.

### 🔴 La corrección a `p1075`, dicha contra el normalizador que esta KB adoptó hace un pase

**`p1075` normaliza el ESQUEMA de la URL (`http`→`https`) y deja la RUTA abierta.** Por eso
`moodle/moodle` (`35.147`) y `arrobalytics/django-ledger` (`35.148`) salían como concesiones
distintas: **la única diferencia es `/philosophy/why-not-lgpl.html` frente a
`/licenses/why-not-lgpl.html`**, dos rutas al MISMO ensayo, ninguna de ellas una cláusula.
⇒ 📌 **`70-L2`: se cerró el eje de la URL que se vio y se estrenó el que no. Mismo patrón que
`p1066` con el operador de su propio banner.**

### 🔴 El reparto de concesión por FICHERO: una concesión no basta para saber qué te llevas

| repo | ficheros de concesión servidos | qué significa |
|---|---|---|
| [`hupe1980/doubleentry`](https://github.com/hupe1980/doubleentry) | `LICENSE-MIT` **y** `LICENSE-APACHE` | **doble concesión: se ELIGE** |
| [`OpenOLAT/OpenOLAT`](https://github.com/OpenOLAT/OpenOLAT) | `LICENSE` (`10.982`) + `NOTICE.TXT` (`14.412`) | Apache-2.0 con atribución obligatoria |
| [`chamilo/chamilo-lms`](https://github.com/chamilo/chamilo-lms) | `LICENSE` (`35.147`) + `license.txt` (`1.816`) | **DOS ficheros con contenido distinto** |
| [`open-metadata/OpenMetadata`](https://github.com/open-metadata/OpenMetadata) | `LICENSE` + `NOTICE` (`7.007`) | Apache-2.0 con atribución obligatoria |
| [`seanmcww/uk-english-lesson-planning`](https://github.com/seanmcww/uk-english-lesson-planning) | `LICENSE` + `NOTICE` (`1.623`) | ídem, en una pieza de 1 ★ |

⚠️ **`chamilo/chamilo-lms` es el caso que un estudio debe mirar dos veces:** sirve un `LICENSE` de
`35.147 B` (GPL-3.0 canónica) **y** un `license.txt` de `1.816 B` con contenido diferente. **Los dos
están vivos en la raíz y esta KB sólo tenía fijado uno.**

### 🔴 Una pieza del censo no tiene concesión y es la que más cuesta

**`justinhunt/moodle-mod_readaloud`** — módulo de Moodle de **lectura en voz alta**, salido en la
muestra aleatoria de `p1108`: **`404` en los 13 nombres de fichero de licencia probados.** Es
exactamente la pieza que una entrega de alfabetización necesitaría y **hoy no se puede tocar**.
Se suma al inventario de `G1104-10`, que sigue necesitando a una persona.

### 🟢 Pieza NUEVA en esta estantería, verificada por bytes

| repo | ★ | fichero | bytes / `sha256₁₂` crudo | `grant_id2` | concesión | titular | papel en el plano |
|---|---|---|---|---|---|---|---|
| [`h5p/h5p-audio-recorder`](https://github.com/h5p/h5p-audio-recorder) | **36** | **`LICENCE.md`** | `1.060` / `79b49fbfe9d9` | **`fe2a9817987f`** | **MIT** ✅ | `H5P` | Grabación de audio en H5P: la pieza de práctica oral que `moodle-mod_readaloud` no puede ceder |

🔵 **Entra por el hallazgo de instrumento, no por la búsqueda:** su concesión vive en **`LICENCE.md`**,
que **NO** está en el escalón de 8 nombres de `P733`. **Era una ausencia falsa.** Ver `P736`.
🥇 **Y al clasificarla cae en `fe2a9817987f`, la MISMA clase que los otros ocho MIT de este pase** —
con lo que esa clase pasa a **9 ficheros** y su dispersión se abre a **`1.060` – `1.100 B`**.
⇒ 📌 **Una pieza que el escalón declaraba «sin licencia» resultó ser la novena copia de la concesión
más común de la estantería. El instrumento no estaba midiendo ausencia: estaba midiendo su propia
lista de nombres.**

## Pase 71 (`p1109`) — 🥇🥇🥇 Dos digests por fichero desde hoy, porque uno solo resultó ser infalsable

**`71-L1` obliga a cambiar la forma de esta estantería, no sólo a añadirle filas.** Hasta `p1108` una
celda decía `sha256₁₂ 94a9ed024d38` y no era un `sha256`: era el `sha1` del blob de `git` del mismo
fichero. **Desde este pase cada fichero de concesión se publica con su función declarada.**

### Censo de concesión del pase 71 — por bytes, con función declarada (obligación 86)

| repo | fichero | bytes | `sha256₁₂(raw)` | `gitblob_sha1₁₂(raw)` | concesión | papel en el plano |
|---|---|---|---|---|---|---|
| [`microsoft/generative-ai-for-beginners`](https://github.com/microsoft/generative-ai-for-beginners) | `LICENSE` | `1.141` | `c2cfccb812fe` | `9e841e7a26e4` | 🟢 **MIT** | currículo de IA generativa, `125.721★` — **sustrato de FORMACIÓN, no de producto** |
| [`microsoft/ML-For-Beginners`](https://github.com/microsoft/ML-For-Beginners) | `LICENSE` | `1.141` | `c2cfccb812fe` | `9e841e7a26e4` | 🟢 **MIT** | ídem para ML clásico; **byte-idéntico al anterior** |
| [`parkerj/eduTrac-SIS`](https://github.com/parkerj/eduTrac-SIS) | **`LICENSE.md`** | `1.114` | `8f8a3e4bfffc` | `8a16fbe7074a` | 🥇 **MIT** | **el PRIMER SIS permisivo verificado de esta estantería** |
| [`HKUDS/DeepTutor`](https://github.com/HKUDS/DeepTutor) | `LICENSE` | `11.408` | `cd2f54e1e506` | `ae1dbfc5e74c` | 🟢 **Apache-2.0** | ancla agéntica, re-medida |
| [`OpenOLAT/OpenOLAT`](https://github.com/OpenOLAT/OpenOLAT) | `LICENSE` | `10.982` | `6dbc5b605ed0` | `e8870c0f5f52` | 🟢 **Apache-2.0** | **el único LMS permisivo de ancla, octavo pase consecutivo** |
| [`GibbonEdu/core`](https://github.com/GibbonEdu/core) | `LICENSE` | `35.121` | `93178a43d6d3` | `1813df306601` | ⛔ GPL (familia) | SIS escolar; sustrato, no base de producto cerrado |
| [`francoisjacquet/rosariosis`](https://github.com/francoisjacquet/rosariosis) | `LICENSE` | `15.214` | `d954e14e5c75` | `5ea6e8eb22e9` | ⛔ GPL (familia) | SIS escolar con despliegue real en LATAM |
| [`moodle/moodle`](https://github.com/moodle/moodle) | `COPYING.txt` | `35.147` | `8ceb4b9ee5ad` | `94a9ed024d38` | ⛔ GPL-3.0 | el LMS más desplegado; **las dos columnas de esta fila son el hallazgo del pase** |

🟢 **`10/10` vivos por `git ls-remote --heads`; control negativo `gmilano/repo-inventado-control-71`
`DEAD`/`404`.** ✅ **Dos piezas SIN fichero de concesión:** `EasyRoc/edu-rag` (`77★`) y
`OS4ED/openSIS-Classic` (`355★`), las dos vivas, las dos intocables hoy ⇒ `G1104-10`.

### 🔴 `71-P8` acertada: octavo pase sin un LMS permisivo de ancla

**`OpenOLAT` (Apache-2.0, `455★`) sigue siendo el único**, y los cinco grandes siguen todos en
copyleft: `moodle/moodle` (GPL-3.0), `instructure/canvas-lms` (AGPL-3.0),
`ILIAS-eLearning/ILIAS` (GPL), `chamilo/chamilo-lms` (GPL-3.0), `openedx/edx-platform` (AGPL-3.0).
📌 **La lectura de negocio no ha cambiado en ocho pases y por eso se repite sin adornarla: en
`education` el sustrato de plataforma es copyleft y el valor permisivo está en la CAPA de encima
(`OpenOLAT` aparte). Quien prometa a un cliente un fork cerrado de un LMS grande está prometiendo
algo que la licencia no concede.**

### 🥇 Pieza NUEVA de fundamento, y corrige a las fuentes secundarias

[`parkerj/eduTrac-SIS`](https://github.com/parkerj/eduTrac-SIS) — sistema de información de
estudiantes de educación superior. **La búsqueda de este pase lo situaba bajo `GPLv3` y afirmaba que
ningún SIS de los resultados confirmaba MIT. Leído el fichero: `LICENSE.md`, `1.114 B`, primera línea
`The MIT License (MIT)`, `Copyright (c) 2022 Joshua Parker`.**
⇒ 📌 **`71-L4`: la capa de comparativas de vendedor falló en la dirección cara — declaró copyleft lo
permisivo.** La fuente del error era una comparativa de un competidor del propio sector.
⚠️ **Lo que MIT no arregla: es una pieza de un mantenedor, y `gh api search/repositories` devuelve
`422` sobre ella (mina `#348`), así que esta KB no publica sus ★.** **Permisivo no es lo mismo que
mantenido, y un estudio que confunda las dos cosas entrega deuda.**

## Pase 72 (`p1110`) — 🥇🥇🥇 El sustrato heredado re-verificado entero: `43/43` reproducen, y la columna que faltaba no era la función sino el ÁMBITO

**`G1109-2` pagada.** Las `43` filas del sustrato de concesión de esta estantería —`38` slugs— se
re-midieron una por una contra el fichero servido hoy. **Ni una sola deriva de bytes, ni un solo
digest huérfano.**

### Censo de concesión del pase 72 — con FUNCIÓN y ÁMBITO declarados (obligación 86 completa)

**Operador declarado (obligación 75):** rama por defecto real vía `git ls-remote --symref <url> HEAD`,
con escalón de respaldo `main`/`master`; canal `raw.githubusercontent.com`; `sha256` sobre los bytes
servidos, prefijo `12`.

| función | ámbito | filas que reproduce | sobre `43` |
|---|---|---|---|
| **`sha256`** | **fichero CRUDO servido** | **`43`** | **`100,0 %`** |
| `gitblob_sha1` | fichero crudo | `0` | `0,0 %` |
| `sha256` | crudo sin salto final | `0` | `0,0 %` |
| — | — (ninguna reproduce) | `0` | `0,0 %` |

🟢 **`43/43` sirvieron `200`. `0` desaparecidos. `0` bytes de deriva frente a lo publicado por
`p1108`.**

### 🥇 Las piezas de ancla, re-leídas por bytes en este pase

| repo | fichero | bytes | `sha256₁₂(crudo)` | concesión | papel en el plano |
|---|---|---|---|---|---|
| [`OpenOLAT/OpenOLAT`](https://github.com/OpenOLAT/OpenOLAT) | `LICENSE` | `10.982` | `6dbc5b605ed0` | 🟢 **Apache-2.0** | **el único LMS permisivo de ancla, NOVENO pase consecutivo** — y su `spdx_id` dice `NOASSERTION` |
| [`HKUDS/DeepTutor`](https://github.com/HKUDS/DeepTutor) | `LICENSE` | `11.408` | `cd2f54e1e506` | 🟢 **Apache-2.0** | ancla agéntica, **`68.409★`**, `push` de HOY |
| [`parkerj/eduTrac-SIS`](https://github.com/parkerj/eduTrac-SIS) | `LICENSE.md` | `1.114` | `8f8a3e4bfffc` | 🥇 **MIT** | el SIS permisivo de `p1109`, en pie; **invisible al canal de búsqueda (mina `#354`)** |
| [`learningequality/kolibri`](https://github.com/learningequality/kolibri) | `LICENSE` | `1.097` | `3c056b34a476` | 🟢 **MIT** | aprendizaje sin conexión; rama `develop` |
| [`oppia/oppia`](https://github.com/oppia/oppia) | `LICENSE` | `11.358` | `cfc7749b96f6` | 🟢 **Apache-2.0** | lecciones interactivas; rama `develop` |
| [`Submitty/Submitty`](https://github.com/Submitty/Submitty) | `LICENSE.md` | `1.542` | `c123708cb4ef` | 🟢 **BSD-3-Clause** | **entrega de tareas y corrección automatizada — la pieza permisiva de EVALUACIÓN** |
| [`academico-sis/academico`](https://github.com/academico-sis/academico) | `LICENSE` | `1.094` | `6051a15f4d44` | 🟢 **MIT** | gestión escolar en Laravel + Filament, `417★` |
| [`safytech/ulearn`](https://github.com/safytech/ulearn) | `LICENSE` | `1.066` | `e16aa92b6211` | 🟢 **MIT** | LMS en Laravel + React, `701★`; ⚠️ `push 2026-03-10`, nueve meses parado |

### 🥇🥇 El sustrato LUSÓFONO, medido por fin — nominación `#3` de `p1109`

**`72-P5` acertada en las dos mitades.** Existe pieza permisiva lusófona verificada por bytes, **y
ninguna llega a `1.000★`:**

| repo | ★ | concesión LEÍDA | bytes · `sha256₁₂` | qué es |
|---|---|---|---|---|
| [`eumakerdev/bncc_api`](https://github.com/eumakerdev/bncc_api) | `17` | 🥇 **MIT** | `1.081` · `2eaaa245404c` | **API REST libre de la BNCC**, el currículo nacional brasileño |
| [`matheussilvano/mooose`](https://github.com/matheussilvano/mooose) | `6` | 🥇 **Apache-2.0** | `11.358` · `cfc7749b96f6` | **corrector de redacción del ENEM**, de código abierto |
| [`AWS-EDU/aws-edu-question-reader`](https://github.com/AWS-EDU/aws-edu-question-reader) | `8` | 🟢 **MIT** | `1.064` · `fed09440165f` | lectura de enunciados con IA/ML sobre AWS |
| [`portabilis/i-educar`](https://github.com/portabilis/i-educar) | **`732`** | ⛔ **GPL-2.0** | `18.092` · `8177f9751321` | **el mayor gestor escolar libre de Brasil**, desplegado en municipios |
| [`portabilis/i-diario`](https://github.com/portabilis/i-diario) | — | ⛔ **AGPL-3.0 (en portugués)** | `35.326` · `fe85f94658bf` | diario de clase del mismo fabricante |
| [`escoladanuvem/edn-web-frontend`](https://github.com/escoladanuvem/edn-web-frontend) | `6` | ⛔ GPL-3.0 | `35.148` · `0ae0485a5bd3` | plataforma web de Escola da Nuvem |
| [`SidneyBissoli/educabR`](https://github.com/SidneyBissoli/educabR) | `19` | 🔴 **sin concesión legible** (`61 B`) | — · `06bcdced8686` | datos educativos brasileños en R |

📌 **La forma del plano brasileño, dicha sin adornos: lo GRANDE es copyleft (`i-educar`, `732★`,
GPL-2.0) y lo PERMISIVO es diminuto (`17★`, `6★`).** Es el mismo reparto que esta KB mide en el plano
global desde hace nueve pases —sustrato copyleft, valor permisivo en la capa de encima—, **y ahora
está medido en LATAM en vez de supuesto.**

🔴 **La cota del censo, con su operador:** `gh api search/repositories` con
`q='topic:education topic:brazil'` da **`75` repositorios**; **el mismo con `stars:>20` da `0`.**
⇒ **Ninguna de las `75` piezas con esas etiquetas pasa de `20★`.** ⚠️ **`i-educar` (`732★`) NO lleva
esas etiquetas: el censo por `topic` no lo ve.** **Dos instrumentos, dos cotas, y las dos se publican.**

### 🔴 La corrección a las fuentes secundarias, otra vez en dirección contraria

**`i-educar`: el catálogo del BID y `kandi` lo dan como GPL-2.0; un espejo de SourceForge lo da como
GPLv3.** Leído el fichero: **`GNU GENERAL PUBLIC LICENSE · Version 2, June 1991`, `18.092 B`.**
⇒ **El BID acierta, SourceForge se equivoca.** 📌 **Segunda instancia de `71-L4` en dos pases
consecutivos: la capa de comparativas y catálogos falla en AMBAS direcciones, y la única defensa es
leer el fichero.**

## Pase 73 (`p1111`) — 🥇🥇🥇 La AGPL de Open edX lleva una EXCEPCIÓN DE SERVICIO EN RED, y son los `613 B` que cambian la disposición comercial de todo el *tier* LMS

🔴 **Esta estantería lleva NUEVE pases escribiendo «el LMS permisivo de ancla sigue sin existir». La
afirmación es cierta y la PREGUNTA estaba mal planteada.** Un estudio no necesita que el LMS sea
permisivo: necesita saber si montar un *tier* de IA **separado**, que hable con el LMS por RPC/REST,
obliga a liberar ese *tier*. **Eso lo decide el §13 de la AGPL, y Open edX lo tiene CARVE-OUT por
escrito.**

### La medida, de primera mano

| fichero | bytes | `sha256₁₂` | ¿lleva la excepción? |
|---|---|---|---|
| [`amosblomqvist/learnharness`](https://github.com/amosblomqvist/learnharness) `LICENSE` (AGPL-3.0 canónica) | `34.523` | `0d96a4ff68ad` | 🔴 **no** |
| [`openedx/openedx-platform`](https://github.com/openedx/openedx-platform) `LICENSE` | **`35.136`** | `e12d78569742` | 🟢 **SÍ** |
| [`openedx/edx-platform`](https://github.com/openedx/edx-platform) `LICENSE` | **`35.136`** | `e12d78569742` | 🟢 **SÍ — byte-idéntico, el *slug* hermano no diverge** |
| [`moodle/moodle`](https://github.com/moodle/moodle) `COPYING.txt` (GPL-3.0) | `35.147` | `8ceb4b9ee5ad` | 🔴 **no, y no le hace falta: la GPL-3.0 no tiene §13** |

**Delta medido: `35.136 − 34.523 = 613 B`.** `diff` contra la AGPL-3.0 canónica aísla el añadido en
**un solo párrafo al final del fichero**, transcrito aquí literal y entero porque es el activo:

> *«EdX Inc. wishes to state, in clarification of the above license terms, that any public,
> independently available web service offered over the network and communicating with edX's
> copyrighted works by any form of inter-service communication, including but not limited to Remote
> Procedure Call (RPC) interfaces, is not a work based on our copyrighted work within the meaning of
> the license. "Corresponding Source" of this work, or works based on this work, as defined by the
> terms of this license do not include source code files for programs used solely to provide those
> public, independently available web services.»*

### Lo que esto significa para una entrega, dicho sin adornar

🟢 **Un servicio de IA independiente que hable con Open edX por RPC/REST NO es, por declaración del
titular, obra derivada**, y su código fuente **no** entra en el *Corresponding Source*. ⇒ **El patrón
«*tier* de IA gobernado sobre un LMS existente, sin bifurcar» (`P2` de esta KB) tiene respaldo
ESCRITO en Open edX y NO lo tiene en un AGPL pelado.**
⚠️ **Límites que hay que decir y que un estudio debe hacer leer a un abogado antes de prometer:**
1. **Es una «clarification» del titular, no una excepción con número tipo GPL *linking exception*.**
   Su fuerza práctica es alta —la escribe quien tiene el copyright— pero no es jurisprudencia.
2. **Cubre el servicio que COMUNICA, no el que SE ENLAZA.** Un plugin dentro del proceso de Open edX,
   o un *fork* del propio `edx-platform`, **sigue bajo AGPL-3.0 entera.**
3. **No alcanza a terceros:** sólo habla de *«edX's copyrighted works»*. Código AGPL de otro autor
   dentro del mismo despliegue no queda cubierto.

⇒ 📌 **`73-L4`: el `spdx_id` `AGPL-3.0` que todos los canales publican sobre Open edX es CORRECTO y a
la vez PIERDE LO ÚNICO QUE DECIDE LA ENTREGA.** No es un `NOASSERTION` mal puesto ni una etiqueta
equivocada: **es una etiqueta exacta sobre un fichero que dice más que la etiqueta.** **Ningún censo
por `spdx_id`, por familia ni por digest puede ver estos `613 B`; sólo verlos leyendo el fichero.**
🔴 **Esto retira definitivamente el `spdx_id` como criterio de ENTREGA** (`T410` lo había retirado ya
como criterio de FILTRO) **y lo deja como criterio de TRIAJE únicamente.**

### El sustrato iberófono, clasificado por concesión (censo completo de `27`)

| concesión leída en el fichero | *slugs* | nota |
|---|---|---|
| `MIT` | `CaioCastro1/usp-mcp`, `NILGroup/TFM2526-SimplificacionLenguajeClaro`, `SidneyBissoli/uis-mcp-server` | 🟢 **utilizable** |
| `Apache-2.0` (`11.357 B`) | `PvMDragonic/graduacoes-scraper`, `martinalmeida/antecedentes-defuncion-registraduria-colombia` | 🟢 **utilizable** |
| `ISC` (`748 B`) | `nialvape/utn-mcp` | 🟢 **utilizable, permisiva** |
| `BSD-3-Clause` (`1.289`–`1.328 B`) | `scieloorg/opac`, `scieloorg/packtools`, `scieloorg/scielo-manager` | 🟢 **utilizable — SciELO es el sustrato público lusófono** |
| `GPL-3.0` | `chamilo/chamilo-lms` (`35.147`), `baladon-lucas-pardinas/NMT-Translation-gn-es` (`35.149`) | 🟡 copyleft fuerte |
| `GPL-2.0` (`18.092 B`) | `portabilis/i-educar` | 🟡 **v2, no v3 — no se asuma la versión** |
| `LGPL-3.0` (`7.652 B`) | `bretttolbert/verbecc` | 🟡 enlazable |
| `AGPL-3.0` **en portugués** (`35.326 B`) | `portabilis/i-diario` | 🔴 §13 sin excepción |
| `CC BY-NC 4.0` (`804 B`) | `EricL1109/Nahuatl-Tlaxcalteca-Parallel-Corpus` | ⛔ **no comercial — y es un CORPUS, otra familia** |
| ⛔ **propietaria a medida** | `voftec/blackboard-mcp` (`1.527 B`) | ⛔ **imita el íncipit de la MIT** |
| 🔴 **SIN fichero en `10` nombres** | `HelmerH7319/…-Colombia`, `Llamacha/quechua_spanish_…`, `NicolasViruel/moodle-utn-mcp`, `ajdavidl/Portuguese-NLP`, `baladon-lucas-pardinas/SyntaxGrammar-es-gn`, `commonwealth-of-puerto-rico/CAP`, `erchosky/classroom-mcp`, `johneortega/IWSLT2026_Quechua_data`, `luvanz-code/revalida`, `nikrichard/restapi-antecedentes`, `scieloorg/Web` | ⛔ **once piezas intocables hoy ⇒ `G1111-2`** |

🟢 **Nueve piezas iberófonas PERMISIVAS (MIT/Apache/ISC/BSD) quedan disponibles para un estudio**, y es
la primera vez que esta estantería publica ese número para LATAM con el fichero leído uno por uno.
🔴 **Y once —el `40,7 %` del censo— no tienen concesión en absoluto.** Censo en
`evidence/censo-iberofono.2026-12-20-p1111.tsv`.

## Pase 74 (`p1112`) — 🥇🥇🥇 El digest de un fichero de licencia NO identifica la licencia, y esta KB llevaba 74 pases publicándolo como si lo hiciera

**Cierra `G1111-6` y paga la nominación `#1`. Código ejecutado:
`compose/code/p1112-license-family-normalizer/` — `22/22` aserciones de puerta y `16/16` pruebas.**

### La familia, medida por fin — y la premisa de la nominación es FALSA

La nominación `#1` pedía contar ediciones por versión con la premisa de **«exactamente dos (`http` y
`https`) más las del titular»**. 🔴 **No hay dos, y el eje `http`→`https` NO APARECE en la muestra:
los `6` ficheros en inglés de la familia v3 tienen `https:// == 0`.**

| repo | fichero servido | rama real | bytes | `sha256₁₂` del FICHERO | 🟢 `sha256₁₂` de IDENTIDAD |
|---|---|---|---|---|---|
| [`frappe/lms`](https://github.com/frappe/lms) | `license.txt` | `develop` | `33.893` | `db1a87ba81e8` | **`0a7e77a9ebe3`** |
| [`instructure/canvas-lms`](https://github.com/instructure/canvas-lms) | `LICENSE` | `master` | `34.520` | `57c8ff33c9c0` | **`0a7e77a9ebe3`** |
| [`openedx/edx-platform`](https://github.com/openedx/edx-platform) | `LICENSE` | `master` | `35.136` | `e12d78569742` | `186d8f7758cb` |
| [`moodle/moodle`](https://github.com/moodle/moodle) | `COPYING.txt` | `main` | `35.147` | `8ceb4b9ee5ad` | **`0366f6619935`** |
| [`chamilo/chamilo-lms`](https://github.com/chamilo/chamilo-lms) | `LICENSE` | `master` | `35.147` | `8ceb4b9ee5ad` | **`0366f6619935`** |
| [`portabilis/i-diario`](https://github.com/portabilis/i-diario) | `LICENSE` | `1.6` | `35.326` | `fe85f94658bf` | `03369f3fc515` |
| [`portabilis/i-educar`](https://github.com/portabilis/i-educar) | `LICENSE` | `2.12` | `18.092` | `8177f9751321` | `29aca396a145` |
| [`openeducat/openeducat_erp`](https://github.com/openeducat/openeducat_erp) | `LICENSE` | `20.0` | `8.241` | `528f84036800` | `a83b8e1ea3e5` |

🟢 **`frappe/lms` y `canvas-lms` difieren en `627 B` de fichero y son LA MISMA CONCESIÓN:
`0a7e77a9ebe3` las dos.** 🟢 **`moodle` y `chamilo` son byte a byte idénticos desde dos repos
independientes.** 🔴 **Y `edx-platform` conserva identidad PROPIA, que es justo lo que se quiere:
el normalizador borra el ruido tipográfico y PRESERVA el texto del titular.**

### 🥇🥇🥇 `74-L3` — LOS EJES SON TRES, Y NINGUNO ES EL QUE `73-L2` NOMBRÓ

| eje | aislado cómo | bytes |
|---|---|---|
| **Sangría inicial** | `frappe` sirve la AGPL-3.0 **sin la sangría canónica de la FSF**; mismo nº de líneas (`661`), mismo texto | `627 B` |
| **Reajuste de línea** | tras normalizar sangría quedan `2` líneas: `published / by the` frente a `published by / the` | `0 B` netos |
| **Idioma** | `i-diario` sirve la AGPL-3.0 **traducida al portugués** (`LICENÇA PÚBLICA GERAL AFFERO GNU`) | `+806 B` |

📌 **`74-L3`: la divergencia de digest en un fichero de licencia es TIPOGRÁFICA antes que jurídica.
Dos de los tres ejes no cambian ni una palabra del texto. `73-L2` midió el fenómeno correcto y le
asignó la causa equivocada — y la causa que nombró no está presente en ninguno de los ocho ficheros
que este pase descargó.**

### 🔴 El eje URL y el eje idioma están CONFUNDIDOS, y lo dice la puerta en rojo

🔴 **Primera redacción de la aserción `B`: «`https:// == 0` en todo el corpus». Se midió sobre `5`
ficheros y se escribió sobre `8`. La puerta la tumbó.** El reparto real:

| fichero | `http://` | `https://` |
|---|---|---|
| los `6` en inglés de la familia v3 | `1`–`4` | **`0`** |
| `i-diario` (portugués) | `0` | 🔴 **`1`** |
| `i-educar` (GPL-2.0) | `0` | `0` — **lleva dirección postal, `51 Franklin Street`** |

⇒ 📌 **`74-L4`: el ÚNICO fichero del corpus en la edición `https` es la traducción ⇒ no se puede
separar el eje URL del eje idioma con esta muestra, y así se publica.** 🟢 **Y en GPL-2.0 el eje URL
no puede existir: esa versión no lleva URL.** **El error de muestra-de-cinco lo cazó una aserción
propia; se conserva documentado en el código porque una puerta que nunca se puso roja no está
comprobada.**

### Sustrato nuevo incorporado, con concesión leída

| repo | ★ | concesión LEÍDA | por qué está aquí |
|---|---|---|---|
| [`microsoft/generative-ai-for-beginners`](https://github.com/microsoft/generative-ai-for-beginners) | `125.724` | `MIT` 🟢 | currículo de IA generativa, `21` lecciones; **base de formación, NO un agente** |

### 🔴 Corrección a `P750`: una lista de nombres de fichero SUBDECLARA la ausencia de concesión

🔴 **Este pase declaró primero «NINGÚN fichero de concesión» para `moodle/moodle` y `frappe/lms`.
Era FALSO, y la causa era mi lista de nombres**, que probaba `LICENSE`, `LICENSE.txt`, `LICENSE.md`
y `COPYING`. **Ampliada la lista aparecieron los dos:**

| repo | nombre real | hallado al probar |
|---|---|---|
| `moodle/moodle` | 🔴 **`COPYING.txt`** | 5.º nombre |
| `frappe/lms` | 🔴 **`license.txt`** (minúsculas) | 7.º nombre |

⇒ 📌 **`74-L5`: «sin fichero de concesión» es una afirmación sobre MI LISTA DE NOMBRES, no sobre el
repositorio — exactamente la forma de `62-L2` (una restricción es propiedad del par mundo-operador)
trasladada al censo de ficheros.** 🔴 **Habría declarado sin licencia al LMS MÁS INSTALADO DEL MUNDO.
Cualquier «sin concesión» de pases anteriores medido con `≤4` nombres merece re-verificación: no se
afirma que esté mal, se afirma que NO ESTÁ COMPROBADO.** **`G1111-2` (`11` de `27` iberófonas sin
fichero en `10` nombres) queda tocada por esto y se re-declara como NO CONCLUYENTE.**

## Pase 75 (`p1113`) — 🥇🥇🥇 El censo de ausencia de esta estantería queda CONFIRMADO a 12 nombres, y de paso nace la clase de defecto que lo habría roto al revés

🟢 **`G1112-4` pagada y cerrada A FAVOR del censo.** Las `11` piezas iberófonas que esta estantería
declara «sin fichero de concesión» (línea `5078`, `G1111-2`) se re-midieron con la lista de **`12`
nombres** de `P752` **sobre su rama real**: **`0` de `11`** sirven concesión.
⇒ **La columna «SIN fichero en `10` nombres» de esta estantería se actualiza a `12` nombres y su
veredicto NO se mueve.** 🔵 **Umbral publicado antes de medir (`75-P1`): `≤1` ⇒ caso aislado;
`≥3` ⇒ defecto general. Salió `0`.**

| control de este pase | resultado |
|---|---|
| *slugs* vivos (`git ls-remote --symref`) | 🟢 **`11/11`** |
| de ellos en `master` y no en `main` | 🔴 **`3`** — `moodle-utn-mcp`, `commonwealth-of-puerto-rico/CAP`, `scieloorg/Web` |
| peticiones `curl` (`12` nombres × `11` repos) | **`132`** |
| hallazgos en la RAÍZ | 🟢 **`0`** |
| controles positivos (`DeepTutor`, `OATutor`, `moodle` vía `COPYING.txt`) | 🟢 **`3/3`** ⇒ no falla cerrado |
| control negativo inventado | 🟢 `404` ⇒ discrimina |
| concesión PROPIA en el árbol entero | 🟢 **`0` de `11`** |

🔴 **La trampa que esta estantería tiene que incorporar, porque ya la sufrió sin nombrarla.** `p941`
anotó que `OS4ED/openSIS-Classic` *«carries 20+ vendored dependency grants»* y lo trató como
curiosidad. **Medido sobre un censo de ausencia, es una clase de defecto:** `2` de estos `11`
tienen ficheros tipo-licencia ANIDADOS y ninguno es suyo — `obsidian/LICENSE` (**GPL-3.0**,
`35.149 B`, `3972dc9744f6`) y, en `scieloorg/Web`, el **acuerdo binario PROPIETARIO de Sun para el
JRE 5.0** (`10.817 B`, `31039e4fb877`) más PHPMailer (**LGPL-2.1**, `26.421 B`, `d0d3fa8b5394`).

📌 **`75-L2` / clase `CONCESIÓN VENDIDA`: toda celda de esta estantería que diga «sin concesión» o
«concesión X» debe declarar la PROFUNDIDAD a la que miró, igual que `P752` obliga a declarar cuántos
NOMBRES probó.** 🔴 **Un barrido recursivo por nombre sobre estos `11` habría publicado `2`
concesiones falsas, y una de ellas habría marcado como PROPIETARIA la plataforma de publicación
académica de referencia de LATAM.**

🔵 **Nota de método para quien use esta estantería: la rama es un eje tan real como el nombre.**
`P750` (resolver la rama con `git ls-remote --symref` antes de pedir ficheros) **no es opcional**:
con `main` supuesto, `3` de estos `11` habrían dado `404` en los `12` nombres por razón de rama y se
habrían informado como ausencia de fichero. **Dos ejes distintos, el mismo síntoma.**

🟢 **Anclas re-verificadas sin movimiento:** `HKUDS/DeepTutor` `68.414★` `Apache-2.0`,
`CAHLR/OATutor` `293★` `MIT`, ambas con `push` de `2026-12-20`.

## Pase 76 (`p1114`, 2026-12-21) — La estantería fundacional, con la concesión LEÍDA EN BYTES y la constante GPL-3.0 por fin fijada

🔴 **Este pase cambia el criterio de la columna «concesión» de esta estantería, y el cambio es el
hallazgo: `license.spdx_id` de GitHub es veredicto de FAMILIA, no de TEXTO (`76-L4`).** Por eso abajo
se publica el **tamaño en bytes y el `sha256₁₂` del fichero descargado**, no sólo el identificador.

| repo | rama medida | fichero | concesión | bytes | `sha256₁₂` | ¿Globant puede construir encima? |
|---|---|---|---|---|---|---|
| https://github.com/Johnson-Durui/Companion-Space | `main` | `LICENSE` | **Apache-2.0 CANÓNICA** | **`11.357`** | `0ffddef9e48f` | 🟢 **SÍ — permisiva, es la referencia canónica del pase** |
| https://github.com/HKUDS/DeepTutor | `main` | `LICENSE` | `Apache-2.0` **NO canónica** | `11.408` | `1b0a7e619445` | 🟡 **sí en familia, pero LEE EL FICHERO: `3` líneas normativas alteradas** |
| https://github.com/moodle/moodle | `master` | `COPYING.txt` | **GPL-3.0 canónica** | **`35.147`** | `8ceb4b9ee5ad` | 🔴 **copyleft fuerte — extensión sí, SaaS cerrado NO** |
| https://github.com/ILIAS-eLearning/ILIAS | `release_11` | `LICENSE` | **GPL-3.0 canónica** | **`35.147`** | **`8ceb4b9ee5ad`** | 🔴 copyleft fuerte |
| https://github.com/Lumieducation/H5P-Nodejs-library | `master` | `LICENSE` | GPL-3.0 (sin salto final) | `35.146` | `c53a65c2fd56` | 🔴 copyleft fuerte |
| https://github.com/GibbonEdu/core | `v31.0.00` | `LICENSE` | GPL-3.0 (apéndice instanciado) | `35.121` | `93178a43d6d3` | 🔴 copyleft fuerte |

🟢 **`6` filas, `6` repos reales, `6` concesiones LEÍDAS en bytes, `0` inferidas, `0` filas de ejemplo.**
🥇 **La constante queda fijada: GPL-3.0 canónica = `35.147 B` / `5.644` palabras, confirmada en DOS
repositorios sin relación entre sí (`ILIAS` y `Moodle`, mismo `sha256`).** Sirve de patrón de
comparación barato para cualquier pase futuro: **si una GPL-3.0 no mide `35.147 B`, algo la ha tocado,
y el `diff` dice qué.**

### 🔴 La consecuencia de arquitectura que esta tabla obliga a decir

**Cuatro de las seis piezas fundacionales de educación son copyleft fuerte (GPL-3.0), y las dos
permisivas son ambas agénticas y ambas de APAC.** ⇒ 📌 **El patrón de composición para un encargo con
entregable cerrado NO es «partir de Moodle»: es `Moodle`/`ILIAS` **como sistema de registro
desplegado aparte**, con la capa agentica permisiva (`Companion-Space`, Apache-2.0) hablándole por
API.** Mezclar GPL-3.0 en el mismo artefacto compilado arrastra el copyleft al entregable.
🔵 **Esto no es consejo legal; es la lectura directa de la familia de licencia que acabamos de leer en
bytes, y debe confirmarla asesoría antes de firmar.**

### Lagunas de esta estantería, declaradas

- 🔴 **`Koha-Community/Koha` `main/COPYING` devolvió `404`**: el nombre o la rama cambiaron. **No se
  publica concesión para Koha en este pase en vez de inferirla del badge.**
- 🔴 **`chamilo/chamilo-lms` `master/license.txt` mide `1.816 B`**: NO es un texto de licencia
  completo, es un aviso de cabecera. **Su concesión real NO queda establecida aquí.**
- 🔴 **`G1114-6`: ninguno de estos árboles se auditó en profundidad.** Las seis filas hablan de la
  RAÍZ. **`75-L2` sigue sin pagarse sobre esta estantería.**

## Pase 77 (`p1115`, 2026-12-21) — 🥇🥇🥇 La constante de `GPL-3.0` que esta KB publicó tres pases era el tamaño de `ILIAS`, no la de la licencia

### La estantería fundacional, con el digest NORMALIZADO como identidad

🟢 **Operador y su control:** `curl` a `raw.githubusercontent.com` (`2` ramas × `5` nombres) →
bytes + `sha256` → normalizado con `compose/code/pass1115-license-normalization/gate.py`
(**`13` asertos en verde, incluido un control NEGATIVO que reproduce el fallo del normalizador
anterior**).

| Repo | Pieza | Fichero | Bytes CRUDOS | Digest NORMALIZADO | Lectura |
|---|---|---|---|---|---|
| https://github.com/moodle/moodle | LMS de referencia mundial | `main/COPYING.txt` | `35.147` | `fa13086d743e` | 🟢 LEÍDA |
| https://github.com/ILIAS-eLearning/ILIAS | LMS europeo con cumplimiento | `master/LICENSE` | `35.147` | `fa13086d743e` | 🟢 LEÍDA |
| https://github.com/Lumieducation/H5P-Nodejs-library | contenido interactivo embebible | `master/LICENSE` | `35.146` | `fa13086d743e` | 🟢 LEÍDA |
| https://github.com/GibbonEdu/core | SIS escolar ligero | `main/LICENSE` | `35.121` | `fa13086d743e` | 🟢 LEÍDA |
| https://github.com/plastic-labs/tutor-gpt | tutor con razonamiento de teoría de la mente | `main/LICENSE` | `35.149` | `fa13086d743e` | 🟢 LEÍDA |
| https://github.com/openedx/edx-platform | plataforma MOOC de referencia | `master/LICENSE` | `35.136` | `e6d9b0aae75f` ⚠️ | 🟢 LEÍDA — **`AGPL-3.0`, y lleva añadido** |
| https://github.com/sakaiproject/sakai | LMS universitario | `master/LICENSE` | `11.120` | `39cd7a8d5001` | 🔴 **`ECL-2.0`, NO `Apache-2.0`** |
| https://github.com/HugeCatLab/ChatTutor | tutor visual e interactivo | `main/LICENSE` | `34.522` | `e6d9b0aae75f` | 🟢 LEÍDA |

🟢 **`8` filas, `8` repos reales, `8` concesiones LEÍDAS EN BYTES HOY, `0` heredadas, `0` inferidas,
`0` filas de ejemplo.**

### 🥇 La constante, por fin medida sobre el eje correcto

**`CINCO` repositorios sin relación entre sí** (`moodle`, `ILIAS`, `H5P`, `Gibbon`, `tutor-gpt`;
el último ni siquiera es un LMS) sirven `GPL-3.0` con **bytes crudos `35.121`–`35.149`, dispersión
`28 B`**, y **TODOS dan `fa13086d743e` / `31.619 B` normalizado.**

⇒ 📌 **`77-L2`: el `35.147 B` que esta KB llamó «la constante canónica de `GPL-3.0`» durante los pases
75, 76 y parte del 74 era simplemente el tamaño crudo del fichero de `ILIAS`. Coincidía con `Moodle`
por casualidad estadística de dos titulares de longitud parecida, y el `p1113` leyó esa coincidencia
como una ley.** 🔵 **El patrón de comparación barato SIGUE existiendo — pero es el digest, no el
tamaño: `if sha256(normalize(texto)) != fa13086d743e: algo la ha tocado`.**

### 🔴 `Open edX` NO es una `AGPL-3.0` cualquiera, y el añadido es FAVORABLE — lo contrario de lo que el pase 76 dedujo

El fichero mide `35.136 B` y **tras `END OF TERMS AND CONDITIONS` añade `615 B` / `97` palabras**
firmados por `EdX Inc.`:

> *«any public, independently available web service offered over the network and communicating with
> edX's copyrighted works by any form of inter-service communication, including but not limited to
> Remote Procedure Call (RPC) interfaces, **is not a work based on our copyrighted work** within the
> meaning of the license. "Corresponding Source" … **do not include source code files for programs
> used solely to provide those public, independently available web services**.»*

🔴 **El `p1114` escribió que «`Open edX` (AGPL) es la PEOR opción cuando el cliente quiere SaaS
cerrado». Con la cláusula leída, es casi la contraria: edX declara explícitamente que un servicio web
independiente que habla por RPC NO es obra derivada, y que su fuente NO entra en el *Corresponding
Source*.** ⇒ 📌 **`77-L6`: el `p1113` midió bien los `613 B` (son `615 B`) pero los archivó como
«excepción de servicio en red» sin leer en qué DIRECCIÓN cortaba; el `p1114` dedujo el signo
equivocado de esa etiqueta. Una excepción no tiene signo hasta que se lee.**
🔵 **Esto no es asesoría legal: es la lectura directa del texto que acabamos de descargar, y debe
confirmarla asesoría antes de firmar.**

### 🔴 El defecto de instrumento que casi me hace publicar que los tres `AGPL` son idénticos

`ChatTutor`, `frametell` y `edx-platform` dan **el mismo digest `e6d9b0aae75f`** — y es **FALSO como
prueba de identidad**: el normalizador trunca en `END OF TERMS AND CONDITIONS`, así que **los `615 B`
de edX quedan fuera del digest.** ⇒ 📌 **`77-L7`: un normalizador que trunca en el final de los
términos es CIEGO precisamente donde viven las excepciones del mundo real. El aserto `C1`/`C2` de la
puerta lo fija como caso permanente, en rojo y en verde.**

### 🔴 `artcc/freelingo` sirve una `AGPL-3.0` con DOS erratas normativas

Contra los otros dos `AGPL` del pase: **`perpetity`** donde debe decir `perpetuity`, y **falta la
palabra `patent`** en «under applicable **patent** law» (§11). `34.514 B`, digest `7273f0e9634f`.
🔵 **Ninguna de las dos cambia el efecto práctico, y se dice: son erratas de transcripción, no una
licencia distinta. Pero demuestran que el texto se copió a mano en algún punto.**

### Lagunas de esta estantería, declaradas

- 🔴 **`G1115-2`: `moodle/moodle` NO tiene `LICENSE` ni `COPYING`: su fichero es `COPYING.txt`.** Mi
  primer censo lo dio por `NOTFOUND` **por no probar esa extensión** — mina de mi propio instrumento,
  no del repo. **Todo censo de licencias debe probar `COPYING.txt`.** (Es, con toda probabilidad, la
  misma causa del `404` de `Koha` que el `p1114` archivó como «cambió el nombre o la rama».)
- 🔴 **`G1115-3`: de estos ocho árboles sólo se auditaron en PROFUNDIDAD dos** (`DeepTutor`, `47`
  ficheros; `Companion-Space`, `8`). **Los otros seis hablan de la RAÍZ y se dice.**
- 🔵 **`G1115-4`: `chamilo/chamilo-lms` y `Koha` siguen sin concesión establecida** desde el `p1114`.
  No se re-intentaron en este pase; **no se promete por tercera vez, se deja apuntado.**

## Pase 78 (`p1116`, 2026-12-21) — 🥇🥇🥇 SE PAGA `G1115-3`: LOS OCHO ÁRBOLES AUDITADOS EN PROFUNDIDAD, Y LA RESTRICCIÓN OCULTA ESTÁ EN EL REPO QUE YA NOS MINTIÓ UNA VEZ

🔴 **Umbral DECLARADO ANTES de medir** (sobre `compose/predicciones_p1116.md`, `78-P1`, sellado
`2026-12-21T03:36:04Z`): **restricción oculta `≤ 1` de `6`** y **pluralidad `≥ 3` familias SPDX en
`≥ 4` de `6`**. Y se declaró también **qué resultado haría concluir que auditar la raíz no vale nada:
`≥ 3` de `6` con restricción oculta.**

### 🟢 El operador, con su coste medido y su versión equivocada publicada al lado

| operador | bytes de `.git` (`GibbonEdu/core`) | % | ficheros listables |
|---|---|---|---|
| `clone --depth 1` (con *checkout*) | `12.254.086` | `100,0 %` | `3.855` |
| `clone --depth 1 --filter=blob:none` (con *checkout*) | `12.768.383` | 🔴 **`104,2 %`** | `3.855` |
| `clone --depth 1 --filter=blob:none --no-checkout` | `178.059` | 🟢 **`1,5 %`** | `3.855` |

🔴 **`78-L1` — `--filter=blob:none` NO AHORRA NADA SI HAY *CHECKOUT*, Y CUESTA UN `4,2 %` MÁS.** El
filtro **sí** se aplica (`remote.origin.partialclonefilter = blob:none`, paquetes marcados `.promisor`),
pero **el *checkout* materializa todos los blobs del árbol y `git` los vuelve a traer en un segundo
paquete**: el censo offline da **`3.732` blobs presentes en AMBOS clones, el mismo número**. 🔵 **El
ahorro real es de `68,8×` y depende de UNA bandera: `--no-checkout`.** ⇒ **Mina `#385`, y es de mi
propio instrumento: el sobre predijo `< 20 %` nombrando el operador SIN la bandera.**

🟢 **Con el operador corregido, los `8` árboles costaron `5.855.937 B` y dieron `119.045` ficheros
listados.** **El coste dejó de ser la restricción** (`moodle`: `68.814` ficheros por `3.073.843 B`).

### 🎯 El censo, con la clasificación hecha por máquina determinista

`compose/code/p1116-hidden-restriction-census/` (`gate.py` + `test_gate.py` + `run_census.py` +
`snapshot.json`): **`17` asertos en verde, `0` rojos, `8` de ellos CONTROLES NEGATIVOS.**

| Repo | Ficheros | Ficheros de concesión | Familias SPDX | `LIC/1k` | **Restricción OCULTA** |
|---|---|---|---|---|---|
| https://github.com/sakaiproject/sakai | `18.580` | `170` | `6` | `9,15` | 🔴 **SÍ — `4` contratos propietarios** |
| https://github.com/moodle/moodle | `68.814` | `102` | `6` | `1,48` | 🟢 no |
| https://github.com/openedx/edx-platform | `9.079` | `21` | `6` | `2,31` | 🟢 no |
| https://github.com/GibbonEdu/core | `3.853` | `6` | `4` | `1,56` | 🟢 no |
| https://github.com/ILIAS-eLearning/ILIAS | `17.117` | `7` | `2` | 🔴 `0,41` | 🟢 no |
| https://github.com/Lumieducation/H5P-Nodejs-library | `913` | `3` | `1` | `3,29` | 🟢 no |
| https://github.com/HugeCatLab/ChatTutor | `351` | `1` | `1` | `2,85` | 🟢 no |
| https://github.com/plastic-labs/tutor-gpt | `158` | `1` | `1` | `6,33` | 🟢 no |

⇒ **`1` de `8` con restricción oculta · `4` de `8` con pluralidad `≥ 3` familias.**

### 🔴🔴 `Sakai` esconde CUATRO contratos binarios propietarios de Sun Microsystems

| Fichero | Bytes | Veredicto de la puerta |
|---|---|---|
| `licenses/servlet.license.txt` | `12.816` | `PROPRIETARY` |
| `licenses/activation.license.txt` | `10.760` | `PROPRIETARY` |
| `licenses/jta.license.txt` | `9.830` | `PROPRIETARY` |
| `licenses/jdbc2_0-stdext.license.txt` | `7.934` | `PROPRIETARY` |

Texto leído, literal: *«Binary Code License Agreement … Sun grants you a non-exclusive and
non-transferable license **for the internal use only** of the accompanying software … Software is
**confidential and copyrighted** … you **may not make copies** of Software, other than a single copy
for archival purposes … code **may not be redistributed** unless expressly…»*

⇒ 📌 **El repo cuya raíz el `p1115` descubrió que NO era `Apache-2.0` sino `ECL-2.0` es también el
único de los ocho que embarca concesiones propietarias.** 🔵 **No se afirma que Sakai infrinja nada —
estas dependencias son interfaces Java históricas y muy probablemente ya no se distribuyan— se afirma
que **el permiso que promete la raíz no cubre todo lo que hay en el árbol**, y que eso es exactamente
lo que un cliente pregunta antes de firmar. **Lo debe confirmar asesoría legal antes de embarcar.**

### 🔴🔴🔴 LA MINA MÁS CARA DEL PASE (`#387`): MI CENSO POR NOMBRE PERDIÓ `0` DE `86` — ES DECIR, LOS PERDIÓ TODOS

La primera versión del censo anclaba la palabra al PRINCIPIO del nombre base
(`(^|/)(LICEN[CS]E|COPYING|…)`). **`Sakai` los llama `<artefacto>.license.txt`.**

```
en licenses/: 86   capturados por el regex: 0   PERDIDOS: 86
```

**El censo informó `0` restricciones ocultas en `Sakai` DESPUÉS de que yo hubiera leído el contrato de
Sun con mis propios ojos.** ⇒ 📌 **`78-L2`: un censo de licencias POR NOMBRE no es una versión más
pobre de uno por CONTENIDO — es ciego de forma ESTRUCTURADA, y es ciego justo donde los proyectos
recogen las concesiones de TERCEROS, que es el único sitio donde vive una restricción oculta.**
🟢 **Corregido DENTRO del pase** (sufijo `*[._-]licen[cs]e*`): `Sakai` pasa de `79` a `170` ficheros,
`moodle` de `96` a `102`, `edx-platform` de `19` a `21`, y aparecen los `4` contratos.
🔴 **El regex corregido trae su PROPIO falso positivo (`#388`): `Chatroom/chat/Model/Messages/Notice.js`
de ILIAS es un fichero JavaScript que casa el patrón `NOTICE`.** Se declara y no se esconde.

### 🎯 Marcador de `78-P1`, la predicción central

- **Restricción oculta: `1` de `8`** (y es `Sakai`, que está entre los pendientes) ⇒ 🟢 **ACIERTO**,
  bajo el umbral `≤ 1`. ⇒ 📌 **El `2` de `2` del `p1115` era EFECTO DE SELECCIÓN: los repos de agente
  empaquetan *datasets* y activos; los núcleos de LMS no.** **Auditar la raíz NO queda invalidado.**
- **Pluralidad: `4` de `8` = `50 %`** ⇒ 🔴 **PARCIAL — el umbral pedía `≥ 4 de 6` (`67 %`).** Y la causa
  medida refuta mi propia explicación: predije que la pluralidad vendría de «dos décadas de gobierno
  legal», pero **los `8` repos tienen manifiesto de dependencias** (`composer.lock`, `package-lock.json`,
  `uv.lock`, `pom.xml`…), así que el manifiesto NO discrimina. ⇒ 📌 **`78-L3`: la pluralidad mide si el
  proyecto VENDORIZA terceros DENTRO del árbol, no su madurez legal.**

### 🔴 El contraejemplo que rompe incluso esa regla, y es europeo

**`ILIAS` tiene `17.117` ficheros y sólo `7` de concesión: `0,41` por millar, el ÚLTIMO de los ocho.**
Vendoriza código de terceros —`Scorm2004/scripts/buildrte/rte-min.js` y compañía— **sin vendorizar sus
licencias**, y de esos `7` dos son sobre IMÁGENES (`UI/resources/images/license.txt`,
`ui-examples/images/Image/licence_images.txt`) y uno es el falso positivo `Notice.js`. ⇒ **Quedan `3`
reales, uno de ellos el `GPL-3.0` de raíz.** 📌 **`78-L3b`: tamaño de árbol y declaración de terceros son
variables INDEPENDIENTES, y ILIAS es la prueba.**

### 🟢 Se paga `G1115-4`, y los DOS resuelven — con la causa del `404` por fin nombrada

| Repo | ★ | Concesión LEÍDA EN BYTES | Bytes | `sha256_12` crudo | `terms_only` |
|---|---|---|---|---|---|
| https://github.com/chamilo/chamilo-lms | `1.062` | `GPL-3.0` | `35.147` | `8ceb4b9ee5ad` | `fa13086d743e` |
| https://github.com/Koha-Community/Koha | `602` | `GPL-3.0` | `35.151` | `e79e9c8a0c85` | `fa13086d743e` |

🔴 **La causa del `404` que el `p1114` archivó como «cambió el nombre o la rama» NO era ninguna de las
dos: `Koha-Community/Koha` es, por su propia descripción, un *«synced mirror of the official Koha
repo»* con el seguimiento de fallos fuera de GitHub.** ⇒ **`G1115-4` CERRADA.**

### Lagunas de esta estantería, declaradas

- 🔴 **`G1116-3`** — la auditoría clasifica **ficheros de concesión**; una cláusula no comercial escrita
  en un `README` o en una cabecera de código **no la ve**. El censo por contenido (`grep -rli`) sí
  barrió los árboles completos y dio los mismos `4` contratos, pero **no se afirma cobertura total.**
- 🔵 **`G1116-4`** — `moodle` declara `102` ficheros de concesión y **sólo se leyeron íntegros los que
  la puerta necesitó clasificar**; no hay lectura humana de los `102`.

## Pase 79 (`p1117`, 2026-12-21) — 🥇🥇🥇 SE PAGA `G1116-7`, Y LA CONCLUSIÓN «AUDITAR LA RAÍZ BASTA» QUEDA DEGRADADA POR SU PROPIA CLÁUSULA: `1` DE `2`

🟢 **Operador, medido y barato:** `git clone --filter=blob:none --no-checkout --depth 1`, luego
`ls-tree -r` para los nombres y `cat-file` para traer SÓLO los ficheros de concesión por *fetch*
perezoso. **Coste real combinado de los dos árboles: `1.101.488 B` de `.git`**, frente a
**`588.341.015 B`** que cuestan los mismos dos árboles con `--depth 1` y *checkout* ⇒ **`0,1872 %`**.
🔵 **`79-P2` acertada con holgura** (predije `< 20 MB` y `≤ 5 %`), y confirma `78-L1`: **lo que abarata
el clon parcial es `--no-checkout`, no el filtro.**

| Repo | Ficheros en árbol | *Hits* crudos del patrón | Concesiones REALES | Restricción OCULTA |
|---|---|---|---|---|
| https://github.com/chamilo/chamilo-lms | `14.472` | `30` | `28` | 🔴 **SÍ — `1`, en una CABECERA DE CÓDIGO** |
| https://github.com/Koha-Community/Koha | `8.598` | `52` | `8` | 🟢 no |

🟢 **`2` filas, `2` repos reales, `2` árboles auditados EN PROFUNDIDAD, `0` indeterminados** ⇒
**`G1116-7` CERRADA.** Con esto los `10` árboles del censo están auditados: `8` del `p1116` + estos `2`.

### 🔴🔴🔴 `chamilo` embarca un fichero de USO NO COMERCIAL en la aplicación que se ejecuta, y su raíz `GPL-3.0` no lo cubre

**`public/main/inc/lib/javascript/chat/js/chat.js`** — `23.687 B`, `sha256_12 51ff38d57e17`. Texto
leído, literal:

```
Copyright (c) 2009 Anant Garg (anantgarg.com | inscripts.com)

This script may be used for non-commercial purposes only. For any
commercial purposes, please contact the author at
anant.garg@inscripts.com
```

🔴 **No es residuo: SE ENCOLA EN TIEMPO DE EJECUCIÓN.** `public/main/inc/lib/template.lib.php` lo
registra **dos veces**, en las líneas **`489`** y **`657`**, con `$js_files[] = 'chat/js/chat.js';`, y
hay además una vista Twig del panel de vídeo (`src/CoreBundle/Resources/views/Chat/video.html.twig`).
🔴 **Y el directorio `chat/` NO lleva ningún fichero de concesión propio** (`find -iname '*licen*'` →
vacío), así que **ni una auditoría de raíz ni una auditoría de FICHEROS DE CONCESIÓN lo ven.**

⇒ 📌 **`79-L1`: una restricción no comercial puede viajar en una CABECERA DE CÓDIGO de un fichero que el
*framework* encola, dentro de un proyecto cuya raíz es `GPL-3.0`. El censo por ficheros de concesión
informó `0`; el censo por CONTENIDO del árbol completo informó `1`.**
🔴 **Por tanto `G1116-3` NO era una laguna teórica: era real, y se paga aquí encontrando exactamente el
caso que describía.**

### 🔴 La cláusula de refutación de mi propio sobre se cumple, y la conclusión se degrada sin negociar

El sobre `compose/predicciones_p1117.md` (sellado `8.297 B`, `sha256_12 aba3c3559215`,
`2026-12-21T04:35:49Z`) predijo **`0` de `2`** y escribió antes de medir qué haría con cada resultado:

> *Si exactamente `1` de `2` ⇒ tasa `2/10` = `20 %` ⇒ la afirmación queda DEGRADADA a «la raíz basta en
> `4` de cada `5` núcleos», y se publica con la tasa pegada, nunca sola.*

**El resultado es `1` de `2`.** ⇒ 🔵 **La afirmación de esta KB pasa a ser: «auditar la raíz basta en
`8` de cada `10` núcleos de plataforma educativa (`80 %`), y los `2` que fallan lo hacen por vías
DISTINTAS — `Sakai` por ficheros de concesión de terceros en un directorio `licenses/`, `chamilo` por
una cabecera de código.»** 🔴 **No se publica el `80 %` sin esa segunda frase: dos mecanismos distintos
en dos repos significa que no hay UN operador que los cace a los dos.**

### 🥇🥇 La «constante canónica de `GPL-3.0` = `35.147 B`» es UNA TRANSCRIPCIÓN, no la licencia

Las dos raíces se leyeron por DOS canales independientes que coinciden al byte y al *hash*
(`cat-file` sobre el clon, y `curl` a `raw.githubusercontent.com`):

| Transcripción | Bytes | Dónde | Qué la distingue |
|---|---|---|---|
| **A** | `35.147` | `chamilo/LICENSE` (`8ceb4b9ee5ad`), `Pens/COPYING`, `Pens/lib/COPYING`, `documentation/license.txt` | esquema `http`, título indentado, salto final |
| **B** | `35.151` | `Koha/LICENSE` (`e79e9c8a0c85`) | **esquema `https`: `+4 B` = UNA `s` en cada una de `4` URL** |
| **C** | `35.126` | `CardGame`, `H5pImport`, `ExtraMenuFromWebservice` | `http`, título SIN indentar (`−20 B`) y SIN salto final (`−1 B`) |

**Las tres tienen `674` líneas y el mismo texto.** El `diff` A↔B es exactamente:
`<http://fsf.org/>`→`<https://fsf.org/>` y tres URL `gnu.org` más. **Ninguna está alterada: las dos son
texto de la FSF.**
⇒ 📌 **`79-L3`: `35.147 B` identifica una TRANSCRIPCIÓN de `GPL-3.0`, no `GPL-3.0`. La diferencia
`Koha`−`chamilo` que el `p1116` publicó como `4 B` sin explicar es la migración de la FSF a TLS en sus
propias URL.** 🟢 **Esto CIERRA la pregunta abierta del `p1116`, que anotó los `4 B` y no los nombró.**

### 🟢 El patrón por SUFIJO se confirma, y trae una mina nueva de la que no se había hablado

`79-P3` **acertada**: hay concesiones cuyo nombre base NO empieza por el token —
`public/main/inc/lib/javascript/d3/d3.LICENSE`, `jscss/GPL-LICENSE.txt`, `jscss/MIT-LICENSE.txt`,
`dompdf/LICENSE.LGPL`, `crystal-clear/_COPYING.txt`. **El patrón de prefijo del `p1116` los perdería.**

🔴 **Pero en `Koha` el patrón por sufijo da `52` *hits* y sólo `8` son concesiones.** Los otros `44` son
**una ENTIDAD DE DOMINIO**: `Koha` tiene un módulo ERM (*Electronic Resource Management*) cuyo objeto de
negocio se llama **licencia** — `Koha/ERM/License.pm`, `Koha/ERM/Licenses.pm`,
`Koha/REST/V1/ERM/Licenses.pm`, `Koha/Schema/Result/ErmLicense.pm`, `erm_license.yaml`,
`LicenseResource.vue`, `Licenses_spec.ts`, más toda la familia `Notice*` de avisos al usuario.
⇒ 📌 **`79-L4` (mina `#392`): un censo de licencias por NOMBRE no distingue una CONCESIÓN de un
HOMÓNIMO DE DOMINIO. En una biblioteca, «licencia» y «aviso» son vocabulario del negocio.** 🟢 **El
filtro que discrimina es la EXTENSIÓN** (`.pm`, `.vue`, `.ts`, `.yaml`, `.sql`, `.tt`…), y está fijado
en la puerta de este pase con el aserto `N2` en verde y el caso conservado.

### ✅ Censo por CONTENIDO del árbol completo — lo que paga `G1116-3`

`grep -rliE 'non-?commercial|CC BY-NC|NC 4\.0'` sobre los `23.070` ficheros de los dos árboles:
**`28` ficheros casan**, y la puerta los clasifica así:

- 🔴 **`1` restricción REAL** — `chat.js` (arriba).
- 🟡 **`12` falsos positivos `F2`** — catálogos de licencias seleccionables de H5P dentro de
  `CStudio/editor/oel-plug/*` (`"licenseCCBYNC":"Attribution-NonCommercial"`). **Listan `CC BY-NC` sin
  concederla.**
- 🟡 **`13` falsos positivos `F1`** — el propio texto `GPL-2.0`/`GPL-3.0`/`AGPL-3.0`, que dice
  *«allowed only occasionally and noncommercially»* al **PERMITIR** una alternativa de entrega de
  fuente. **No restringe: autoriza.**
- 🟡 **`2` términos de SERVICIO de terceros, que no son concesiones de código y se separan** —
  `ExtraFieldInput.vue` (política de uso de las teselas de OpenStreetMap) y, en `Koha`,
  `installer/data/mysql/updatedatabase.pl` (*«The xISBN Web service is free for non-commercial use when
  usage does not exceed 500 requests per day»*, en un *script* histórico de migración de BD).
  🔵 **Se nombran y NO se cuentan como restricción del árbol: obligan al operador del servicio, no al
  redistribuidor del código.**

🟢 **`79-P4` acertada: había falsos positivos de las clases ya catalogadas, y se nombran ANTES de
descartarlos.**

### 🔴 Lagunas declaradas de este pase

- 🔴 **`G1117-1`** — el censo por contenido busca `non-commercial` y variantes. **Una restricción
  redactada sin esa palabra** (por ejemplo *«for internal use only»*, que es como la escribe Sun) **no la
  ve.** El caso de `Sakai` se cazó por FICHERO, no por contenido ⇒ **ningún operador de este pase caza
  las dos vías a la vez, y por eso el `80 %` va con su segunda frase.**
- 🔵 **`G1117-2`** — de las `36` concesiones leídas se clasificaron por familia las que la puerta
  necesitó; **no hay lectura humana de las `36`.**
- 🔴 **`G1117-3`** — `openedx/edx-platform` **no apareció** en la consulta por lotes de
  `search/repositories` de este pase. 🟢 **NO se informa como muerto: es exactamente la mina `#390` del
  `p1116`, y la lección se aplica en vez de repetir el error.**

## Pase 80 (`p1118`, 2026-12-21) — 🥇🥇 `G1117-1` CIERRA EN NEGATIVO: EL VOCABULARIO NO ERA LA VARIABLE, Y LOS DIEZ NÚCLEOS SIGUEN SIENDO `2` DE `10`

### Lo que se midió, con el umbral declarado ANTES de medir

El `p1117` encontró restricción embarcada en `2` de `10` árboles buscando `non-commercial` y
variantes, y nominó repetir el censo **con el vocabulario que Sun SÍ usa**, porque el caso de `Sakai`
demostró que existe una redacción que el censo anterior no buscaba. **Términos añadidos:**
`internal use only`, `for internal use`, `may not be redistributed`, `not be redistributed`,
`confidential and copyrighted`, `not for redistribution`, `evaluation purposes only`,
`personal use only`.

🔴 **RESULTADO: `341` *hits* crudos, `0` árboles nuevos. El censo sigue en `2` de `10`.**
**`80-P1` predijo `3` de `10` y nombró a `ILIAS` o `openedx/edx-platform` como el tercero. FALLA.**

🟢 **Y lo que vale más que el acierto es el umbral que se cumplió:** el sobre declaró antes de medir
que *«exactamente `2` ⇒ `G1117-1` cierra en NEGATIVO y el vocabulario NO es la variable»*, y también
**qué vale ese cero**: con tasa base `2/10`, un `0` sobre `10` árboles ocurre por azar del orden del
`10 %` de las veces ⇒ **NO es evidencia de ausencia; harían falta ~`30` árboles.**
🔴 **Por eso `T442` NO se retira NI se refuerza con este resultado: se queda exactamente donde
estaba, y el `0` no se cobra como hallazgo.**

### Los diez núcleos, con su estado de concesión tras `4` pases de auditoría acumulada

| Núcleo | Papel en la industria | Concesión de la raíz | Restricción embarcada | Estado del expediente |
|---|---|---|---|---|
| `github.com/moodle/moodle` | el LMS con más instalaciones del mundo | `GPL-3.0` | 🟢 ninguna | `102` ficheros de licencia, `6` familias, auditado `p1116`+`p1118` |
| `github.com/openedx/edx-platform` | LMS de origen MIT/Harvard, escala universitaria | `AGPL-3.0` | 🟢 ninguna | `21` ficheros, `6` familias; los `5` *hits* son selectores de licencia de CONTENIDO |
| `github.com/chamilo/chamilo-lms` | LMS fuerte en LATAM y África francófona | `GPL-3.0` (`35.147 B`) | 🔴 **sí**: cabecera NO COMERCIAL de 2009 en `chat/js/chat.js`, encolada por `template.lib.php` | abierto desde `p1117`, **confirmado este pase** |
| `github.com/sakaiproject/sakai` | LMS de consorcio universitario | `ECL-2.0` | 🔴 **sí**: `4` contratos de Sun en `licenses/*.license.txt` | 🟢 **CERRADO al `100 %` este pase** (ver abajo) |
| `github.com/ILIAS-eLearning/ILIAS` | LMS de referencia en el sector público germanófono | `GPL-2.0`/`AGPL-3.0` | 🟢 ninguna | `7` ficheros; los `8` *hits* son modismo de API |
| `github.com/Koha-Community/Koha` | el ILS libre de biblioteca académica | `GPL-3.0` (`35.151 B`) | 🟢 ninguna | auditado en profundidad `p1117`, reconfirmado |
| `github.com/GibbonEdu/core` | SIS escolar K-12 | `GPL-3.0` | 🟢 ninguna | `6` ficheros, `4` familias |
| `github.com/Lumieducation/H5P-Nodejs-library` | el motor de contenido interactivo | `AGPL-3.0` | 🟢 ninguna | `0` *hits* con vocabulario Sun; los CC-NC son catálogo de selección |
| `github.com/HugeCatLab/ChatTutor` | tutor visual interactivo | `AGPL-3.0` (`34.522 B`) | 🟢 ninguna | **el `AGPL-3.0` completo se midió aquí y sirve de patrón** |
| `github.com/plastic-labs/tutor-gpt` | tutor socrático con teoría de la mente | `AGPL-3.0` | 🟢 ninguna | `0` *hits* |

### 🟢 `G1117-4` PAGADA Y CERRADA — el expediente de `Sakai` llega al `100 %`

`com.sun.istack:istack-commons-runtime:4.1.1` era el último artefacto de Sun del *build* cuya
concesión no se había leído en bytes. **Leída:**
`raw.githubusercontent.com/eclipse-ee4j/jaxb-istack-commons/master/LICENSE.md`, **`HTTP 200`,
`1.638 B`, `BSD-3-Clause`**, titular *«Copyright (c) 2017 Oracle and/or its affiliates»* y cláusula
de no-endoso a nombre de *Eclipse Foundation, Inc.*
🟢 **NO es propietaria ⇒ `80-P3` ACIERTO, y el hallazgo del `p1117` —los `4` contratos de Sun son
residuo del árbol y `0` de `4` están en el *build*— NO se revierte.**
🔵 **El `LICENSE` sin extensión da `404` (`14 B`) y el `LICENSE.md` da `200`: la extensión importa, y
por eso se probaron las tres rutas en vez de concluir desde la primera.**

### 🔴 Dos minas de MI PROPIO instrumento, cazadas antes de publicar

**`#398` — reconstruí la mina `#388` (`Notice.js`) un pase después de que esta KB la documentara.**
Mi patrón de ruta `(LICEN[SC]E|COPYING|NOTICE|...)` casa `license.js`, `licenses.json`,
`license.php`, `license_manager.feature` y `licenselib_test.php`: **ficheros cuyo NOMBRE lleva
«license» y que son CÓDIGO, no concesiones.** Las `18` «concesiones» que el censo informó en
`moodle` y `openedx` eran **selectores de licencia de CONTENIDO** — cadenas de interfaz para que un
AUTOR elija CC-NC para SU material. **No obligan a nada sobre el código que el árbol embarca.**
🟢 **Lo que las descarta es el filtro de CONTENIDO, no la ruta; el control `F2b` de la puerta lo deja
escrito para que nadie crea que el patrón de ruta quedó arreglado.**

**`#400` — un fichero MINIFICADO tiene todo el contenido en la línea `1`**, así que la regla «línea
`≤ 30` = región de cabecera» mete el fichero ENTERO en la cabecera. `lib/vis/dist/vis.js.map` de
`GibbonEdu` entró por ahí. ⇒ **La posición sola tampoco basta; el control `F5` la reproduce en rojo.**

## Pase 81 (`p1119`, 2026-12-21) — 🥇🥇🥇 EL OPERADOR QUE ESTA KB LLEVABA CINCO PASES LLAMANDO «DEMASIADO CARO» CUESTA `808 KB` EN VEZ DE `1 GB`, Y ES EL QUE PAGÓ `G1116-5`

🔒 **Sobre sellado antes de medir: `8.167 B`, `sha256_12 c725177bfb80`, `2026-12-21T06:35:34Z`.**

### 🥇🥇🥇 `--filter=blob:none` NO es lo que el `p1116` midió, porque el `p1116` lo midió SOLO

El `p1116` midió que `--filter=blob:none` **cuesta un `4,2 %` MÁS, no un `80 %` menos**, y esa
medida es CORRECTA — para un clon que luego hace *checkout* de todo el árbol. **Este pase mide las
dos combinaciones que el `p1116` no midió, y cambian el orden de magnitud:**

| Operador | Qué trae | Coste MEDIDO sobre `Johnson-Durui/Companion-Space` (`1.096.866 KB` según la API) | Factor |
|---|---|---|---|
| `clone --depth 1` (lo que hizo el `p1118`) | árbol completo del último commit | **`~1,0 GB`** | `1×` |
| `clone --filter=blob:none --sparse` + `sparse-checkout set --no-cone <ficheros>` | **sólo los ficheros pedidos** | 🟢 **`808 KB`** (`.git` = `732 KB`) | 🥇 **`~1.357×` más barato** |
| `clone --filter=blob:none --no-checkout` sobre `HKUDS/DeepTutor` | **TODA la historia, `5.132` commits, `is-shallow = false`** | 🟢 **`11 MB`** | — |

🥇🥇🥇 **La tercera fila es la que importa, porque es la que pagó una laguna de CINCO pases.**
`G1116-5` (datar la alteración del `Apache-2.0` de `DeepTutor`) se arrastró desde el `p1114` con la
excusa implícita de que hacía falta historia y la historia era cara. **Es falso: `--filter=blob:none
--no-checkout` devuelve la historia COMPLETA y no deja el repositorio *shallow*, por `11 MB`.**
⇒ 📌 **`81-L5`: «clonar es caro» es una propiedad del `--depth 1` con *checkout*, NO de clonar. Un
clon FILTRADO sin *checkout* da más información (toda la historia) por menos bytes que el clon
superficial que esta KB lleva 81 pases usando por defecto. El `--depth 1` optimiza el eje
equivocado.**
🔴 **Y la laguna no estaba viva por imposibilidad: estaba viva por un coste NO MEDIDO que se heredó
como si lo estuviera.** El `p1118` escribió su presupuesto en gigabytes (`5,6 GB` por `25` árboles) y
decidió no pagarlo; con este operador, `25` árboles de lectura dirigida caben en decenas de MB.
🔵 **Lo que NO se afirma: este pase NO ha reintentado el censo de `25` árboles de `G1118-7`** —se
declaró en el sobre que no se intentaría—, **pero sí deja medido que el argumento de coste que lo
bloqueaba no se sostiene. Eso convierte `G1118-7` de «cara» en «barata y pendiente».**

### Censo de ficheros de licencia en la RAÍZ — `31` árboles clonados, `31` medidos

🔵 **Operador declarado: `topic:ai-tutor` ordenado por estrellas, posiciones `1`–`40`, de las que se
clonaron las `20` primeras (cohorte A) y las `11` no censadas de las posiciones `21`–`40`
(cohorte B).** Clasificador de licencia de raíz = **conjunto CERRADO de nombres**, nunca un patrón de
ruta (mina `#398`).

| Cohorte | Árboles | CON fichero de licencia en raíz | SIN |
|---|---|---|---|
| A — posiciones `1`–`20` (`139★`–`68.476★`) | `20` | 🟢 **`20`** | **`0`** |
| B — posiciones `21`–`40` sin censar (`51★`–`138★`) | `11` | `9` | 🔴 **`2`** (`mahseema/aibooks`, `A-R007/Multi-Agent-Study-Assistant`) |

🔴 **`81-P8` FALLA, y falla en el denominador que declaró.** El sobre predijo «entre `1` y `5` de
`20`» sin licencia en la cabeza; medido: **`0` de `20`**. 🟢 **Pero el MECANISMO que la predicción
invocaba —«la cabeza de un *topic* popular está más cuidada»— sale CONFIRMADO por la cohorte B:
`0 %` sin licencia entre `139★` y `68.476★`, frente a `18 %` entre `51★` y `138★`.** ⇒ 📌 **`81-L6`:
la presencia de licencia correlaciona con las estrellas, no con el ecosistema. El `6` de `8` SIN
licencia que midió `technology` 62 no contradice este `20` de `20`: aquel censo era de colecciones
`agents.md` ad hoc, éste es la cabeza de un *topic* estrellado. Comparar las dos tasas sin nombrar
la banda de estrellas sería comparar dos mundos.**

### Los repositorios fundacionales del plano, con la licencia LEÍDA EN BYTES

🔵 **Las `5` filas siguientes son los árboles de la cohorte con licencia PERMISIVA verificada en
bytes y con masa suficiente para ser punto de partida, no demo.** Existencia verificada con
`git clone` real —los `31` se clonaron—, **NO con `curl -sI`, que en esta sesión tiene poder
discriminante CERO (ver `81-L7`).**

| Repo | ★ | Licencia (bytes leídos) | Ficheros | Assets | Por qué es fundacional para un encargo |
|---|---|---|---|---|---|
| `github.com/HKUDS/DeepTutor` | `68.476` | **`Apache-2.0`**, `11.408 B` 🔴 **apéndice alterado, ver `81-L2`**; **era `AGPL-3.0` hasta `2026-03-24`** | `6.068` | `322` | tutoría personalizada permanente; el núcleo de referencia del plano — **y el que obliga a fechar la copia** |
| `github.com/Johnson-Durui/Companion-Space` | `1.028` | **`Apache-2.0`**, `11.357 B` **canónico** (código); assets en `5` familias | `2.410` | `1.278` | agente tutor multimodal con avatar, voz y vídeo; **el único del censo con cláusula territorial, y trae el interruptor para quitarla** |
| `github.com/Miaotofu01/Study-Mate` | `1.693` | **`MIT`**, `1.064 B`, titular `Cattofu` | `527` | `18` | compañero de estudio; base limpia y pequeña para personalizar |
| `github.com/ZeKaiNie/universal-examprep-skill` | `700` | **`MIT`**, `1.065 B`, titular `ZeKaiNie` | `602` | `12` | preparación de exámenes como *skill*; encaja en certificación y empleabilidad |
| `github.com/ankimcp/anki-mcp-server` | `620` | **`MIT`**, `1.074 B`, titular `Anatoly Tarnavsky` | `279` | `4` | servidor MCP sobre Anki: **la pieza de repetición espaciada que conecta un agente a un sistema de estudio que los alumnos YA usan** |

🔵 **`5` filas porque hay `5` que cumplen las tres condiciones a la vez (permisiva + verificada en
bytes + masa). No se rellena hasta una cifra bonita:** la cohorte tiene `19` ficheros `MIT` más, casi
todos de `< 600` ficheros, y están en el censo acumulado de los `81` pases.

## Pase 82 (`p1120`, 2026-12-21) — 🥇🥇🥇 EL COSTE DE UN CLON PARCIAL NO ES PROPIEDAD DE LA BANDERA, ES PROPIEDAD DE LA CONSULTA: EL MISMO ÁRBOL CUESTA `714 MB` O `12 MB` SEGÚN LO QUE LE PREGUNTES DESPUÉS

🔴 **El `p1119` tituló que «el operador que esta KB llevaba cinco pases llamando demasiado caro cuesta
`808 KB` en vez de `1 GB`». Este pase ejecutó ese mismo operador sobre `17` árboles y la cifra NO se
reproduce — pero la causa no es que el `p1119` midiera mal: es que midió el CLON y la factura la pasa
la CONSULTA.**

**Medido, no estimado.** `git clone --filter=blob:none --no-checkout` seguido de
`git log --all --pretty=format: --name-only --diff-filter=A`, que es lo que hace falta para
descubrir **qué nombres de fichero de licencia han existido alguna vez**:

| Árbol | Tamaño del clon con `--filter=blob:none` + `--all --name-only` |
|---|---|
| `ILIAS-eLearning/ILIAS` | **`714 MB`** (y seguía creciendo cuando se detuvo) |
| `chamilo/chamilo-lms` | `262 MB` |
| `HKUDS/DeepTutor` | `185 MB` |

Y el MISMO operador de clonado, con la consulta ACOTADA (nombres literales, sin `--all`, sin
`--name-only`):

| Árbol | Tamaño del clon |
|---|---|
| `GibbonEdu/core` | `12 MB` |
| `frappe/lms` | `11 MB` |
| `openeducat/openeducat_erp` | `3,0 MB` |
| `GarethManning/education-agent-skills` | `0,4 MB` |
| `Nutlope/llamatutor` | `0,3 MB` |

📌 **`82-L3`: `--filter=blob:none` deja de ser barato en el instante en que pides nombres de fichero
sobre TODA la historia, porque `--name-only` obliga a rellenar todos los árboles que el filtro
acababa de no descargar. Factor medido entre las dos consultas sobre árboles comparables: `~58×`, y
sobre `ILIAS` frente a su propio coste acotado, dos órdenes de magnitud.** ⇒ 🔴 **El presupuesto que
un pase publica para un operador NO es heredable sin la consulta que lo acompaña. `G1118-7` se
presupuestó dos veces (`5,6 GB` en el `p1118`, «barata» en el `p1119`) y las dos cifras eran del
clon, no del trabajo.**

### 🥇🥇🥇 CUATRO OPERADORES PARA LA MISMA PREGUNTA, Y TRES ESTÁN ROTOS — DOS DE ELLOS FALLAN PERMISIVO

La pregunta es trivial: *¿qué commits tocan el fichero de licencia?* Medida sobre los mismos cinco
árboles, con la verdad establecida aparte (`git log -- license.txt` nombre a nombre):

| Árbol | `'LICEN[CS]E*'` | `:(icase)LICEN[CS]E*` | `--icase-pathspecs 'LICENSE*'` | **lista LITERAL** | fichero en `HEAD` |
|---|---|---|---|---|---|
| `frappe/lms` | `0` 🔴 | `0` 🔴 | `0` 🔴 | **`3`** 🟢 | `license.txt` |
| `frappe/education` | `0` 🔴 | `0` 🔴 | `0` 🔴 | **`1`** 🟢 | `license.txt` |
| `openeducat/openeducat_erp` | `2` 🟢 | `0` 🔴 | `0` 🔴 | **`2`** 🟢 | `LICENSE` |
| `GibbonEdu/core` | `4` 🟢 | `0` 🔴 | `0` 🔴 | **`4`** 🟢 | `LICENSE` |
| `GarethManning/education-agent-skills` | `1` 🟢 | `0` 🔴 | `0` 🔴 | **`1`** 🟢 | `LICENSE` |

- 🔴 **Mina `#410`** — el *pathspec* de corchetes `'LICEN[CS]E*'` es **SENSIBLE A MAYÚSCULAS** y no ve
  `license.txt`. **Cero falso en `2` de `5` árboles.**
- 🔴🔴 **Mina `#411`, y es la grave** — `:(icase)` y `--icase-pathspecs`, que son los DOS arreglos que
  la documentación de git ofrece para exactamente esto, **devuelven `0` para TODOS los árboles**: no
  componen con el glob de corchetes. ⇒ **Dos «arreglos» con pinta de autoridad, CERO bits, y fallan
  PERMISIVO: informan de que nadie tocó nunca la licencia.** 🟢 **Sólo la enumeración LITERAL de
  nombres coincide con la verdad, y se verificó contra un tercer instrumento independiente.**

📌 **`82-L4`: cuando un instrumento devuelve `0` para TODA la población, la primera hipótesis no es
que la población sea cero — es que el instrumento no está preguntando nada. Un cero UNIFORME es más
sospechoso que un cero disperso.** Controles `N3` y `N3b` de la puerta.

### Lo que esto obliga sobre el corpus de cimientos

🟢 **`Nutlope/llamatutor` (`MIT` según la API) NO TIENE FICHERO DE LICENCIA EN LA RAÍZ, y nunca lo
tuvo: `0` commits tocando cualquiera de los `18` nombres literales.** La concesión que esta KB le
atribuye no está respaldada por ningún byte servido por el repositorio. **Se declara: la fila no se
borra, se MARCA, porque «no hay fichero» no es «no hay licencia» — pero tampoco es prueba de nada.**
🟢 **`frappe/education` sirve `19 B` (`License: GNU GPL V3`) y `frappe/lms` sirvió `12 B`
(`License: MIT`) en su primer commit. Son concesiones DECLARADAS, no cuerpos canónicos, y la puerta
las clasifica con el sufijo `(1L)` para que nunca se confundan con un texto íntegro** (asertos `B1`,
`B2`, `B3`).

## Pase 83 (`p1121`, 2026-12-21) — 🥇🥇🥇 EL INSTRUMENTO QUE DA LAS CIFRAS Y EL QUE DA LA VIDA SON DISTINTOS, Y NINGUNO DE LOS DOS BASTA SOLO: `search/repositories` MIDE Y NO DISCRIMINA, `ls-remote` DISCRIMINA Y NO MIDE

🔵 Pase a 22 minutos del `p1120` (ingesta `9fdeb2e`, `08:10:25Z`), que no adelantó el puntero.
Sobre sellado antes de la primera búsqueda: `compose/predicciones_p1121.md` (`6.879 B`,
`sha256₁₂ d2120c727b5e`).

### Los cuatro instrumentos, con control negativo, medidos ANTES de usarlos

| Instrumento | Repo VIVO (`HKUDS/DeepTutor`) | Control INVENTADO (`gmilano/repo-inventado-control-1121`) | Bits | Dirección del fallo |
|---|---|---|---|---|
| `curl -sI` (**el que ordena el disparador**) | `HTTP/1.1 200 Connection Established` | `HTTP/1.1 200 Connection Established` | 🔴 **0** | **PERMISIVO** — acepta lo inventado |
| `gh api repos/{owner}/{repo}` | cuerpo de rechazo, **`exit 0`** | cuerpo de rechazo, **`exit 0`** | 🔴 **0** | **PERMISIVO** — `[ -n "$x" ]` da verdadero para ambos |
| `gh api -X GET search/repositories -f q='repo:O/N'` | `total_count 1` + `★` + SPDX + `pushed_at` | **HTTP `422` Validation Failed** | 🟢 **sí** | conservador, **pero con falso-ausente intermitente documentado (`p901`)** |
| `git ls-remote --exit-code` | `exit 0` → **ALIVE** | `exit 128` → **DEAD** | 🟢 **sí** | correcto `1/1` y `1/1`, `3` de `3` repeticiones |

🥇🥇🥇 **TITULAR DEL FICHERO — EL OPERADOR MANDADO CAMBIÓ DE SIGNO ENTRE LAS `08:10Z` Y LAS `08:36Z`
DE HOY.** El `p1120` midió `curl -sI` dando **`403` a vivo e inventado por igual**; este pase lo mide
dando **`200` a vivo e inventado por igual**. ⇒ 📌 **`83-L4`: los dos son el MISMO fallo —
`curl -sI` nunca llega a GitHub en esta sesión, responde el proxy (`200 Connection Established` es
la respuesta al `CONNECT`, no a la petición) — pero la DIRECCIÓN del fallo se invirtió: `403`
fallaba CONSERVADOR (mata vivos) y `200` falla PERMISIVO (certifica inventados). Un instrumento de
cero bits NO es inocuo: su signo decide si el censo pierde filas verdaderas o publica filas
falsas, y ese signo puede cambiar sin que nada en el entorno lo anuncie.** 🔴 **Ninguna URL de este
pase se ha verificado con `curl -sI`, pese a que el disparador lo ordena explícitamente; la
desobediencia se declara aquí con la medición que la justifica.**

⇒ 📌 **`83-L6`: las cifras y la vida son propiedades DISTINTAS y necesitan operadores distintos.
`search/repositories` da `★`/SPDX/`pushed_at` pero su ausencia (`422`) no prueba muerte — el `p901`
ya le cazó un falso-ausente sobre `openedx/openedx-platform`, que este barrido resolvió
normalmente. `ls-remote` prueba vida pero no da ni una cifra. Toda celda de esta KB con número Y
estado necesita LOS DOS, y declarar cuál respondió qué.**

### Censo de fundación — `17` de `17` anclas VIVAS, `0` muertas

Re-resueltas con `ls-remote` en este pase, control negativo incluido: `HKUDS/DeepTutor`,
`THU-MAIC/OpenMAIC`, `patchy631/ai-engineering-hub`, `amosblomqvist/learnharness`,
`openedx/openedx-platform`, `withmarbleapp/os-taxonomy`, `CaviraOSS/PageLM`,
`molly554/whiteboard-ai-tutor`, `Li-Evan/BloomTutor`, `CAHLR/OATutor`, `kad-xyz/spbstu-mcp`,
`gnmyt/Quizzle`, `xiaoyang111222/cn-math-taxonomy`, `chadyi/StudyOnTV`,
`Berserk-hub150/moodle-ai-skill-navigator`, `GarethManning/education-agent-skills`,
`Nutlope/llamatutor` — **todas ALIVE**; `gmilano/repo-inventado-control-1121` **DEAD**.

🔴 **Y un *slug* que esta KB cita `19` veces da DEAD: `Berserk-hub/moodle-ai-skill-navigator`.** No
es un repo muerto: es el **dueño equivocado** que un agregador (Trendshift) publica y que la pierna
de búsqueda web volvió a relayar este pase. El real es `Berserk-hub150/…`, **ALIVE**, `281 ★`,
`GPL-3.0`. Las `19` menciones de esta KB son, en su mayoría, la propia documentación del defecto
— no filas de datos erróneas — y la fila de censo de `agents/top.md:3150` ya usa el dueño correcto.

### Lo que se leyó en el disco, no en la API — `2` árboles clonados y sus ficheros abiertos

**Leer no es ejecutar, y la diferencia se dice: `0` paquetes de terceros instalados, `0`
ejecutados.** Clon `--depth 1` en directorio aislado fuera del repo, lectura con `sed`/`head`:

| Árbol | `LICENSE` en raíz | Bytes | `sha256₁₂` | 1.ª línea | Veredicto frente al campo SPDX |
|---|---|---|---|---|---|
| `MariaCarolinass/obi-tutor` | sí | `35.149` | `3972dc9744f6` | `GNU GENERAL PUBLIC LICENSE` | **`GPL-3.0` CONFIRMADO** |
| `rabbithole-school/rabbithole` | sí | `773` | `c381633ae825` | `Copyright (c) 2026. All rights reserved.` | 🔴 **`NOASSERTION` → SIN CONCESIÓN NINGUNA** |

⚠️ **Dato lateral que contradice una constante que esta KB creía tener: el cuerpo canónico de
`GPL-3.0` NO es un tamaño fijo.** `obi-tutor` mide `35.149 B` y esta KB tiene fichado
`moodle-ai-skill-navigator` en `35.153 B` (`sha256₁₂ ebdc0e5b7005`): **`4` bytes de diferencia
sobre un texto que no lleva línea de titular** (la `GPL` pone el copyright en las cabeceras de
fuente, no en el `LICENSE`). El `p1119` estableció que un `MIT` mide `1.057 B + len(TITULAR)`; para
`GPL-3.0` no hay titular que explique la diferencia, así que **queda como laguna `G1121-1`: los `4`
bytes son probablemente finales de línea (`CRLF` vs `LF`) o salto final, y NO se afirma cuál sin
medirlo.**

🟢 **Observación de 2.º orden, barata y cruzada con `technology` `p62`: los DOS árboles clonados
llevan `AGENTS.md` en la raíz.** Dos de dos, en un muestreo de dos — no se vende como tasa.

## Pase 84 (`p1122`, 2026-12-21) — 🥇🥇 EL CUERPO `GPL-3.0` CANÓNICO ES UNA CONSTANTE REAL DE ESTE PLANO: `35.149 B` / `3972dc9744f6` EN SIETE ÁRBOLES INDEPENDIENTES, Y EL ÚNICO QUE SE SALE LO HACE POR `3` BYTES INVISIBLES

**Instrumento: `git clone --depth 1` + lectura por bytes (`wc -c`, `sha256sum`, `od -An -tx1`).**
🔴 **`curl -sI` NO se usó para verificar nada: medido este pase, da `403` a vivo y a inventado
por igual (cero bits).** 🟢 **Vida por `git ls-remote --exit-code`: `13` de `13` ALIVE, `2` de `2`
controles inventados DEAD.** Cifras por `search/repositories` (`422` negativo, `total_count 1`
positivo).

### La constante, medida y no heredada

El `p1121` cerró con `G1121-1` abierta: `4` bytes sin explicar entre dos `GPL-3.0`. Este pase los
explica (BOM `3 B` + salto de línea `1 B`; véase `agents/top.md` del pase 84 y
`compose/code/gpl3-bom-delta/`) y, de paso, **convierte la coincidencia en una constante utilizable
para la ingesta**:

| Árbol | Repo | `LICENSE` bytes | `sha256₁₂` | Vida |
|---|---|---|---|---|
| **tutor-gpt** | https://github.com/plastic-labs/tutor-gpt | `35.149` | `3972dc9744f6` | 🟢 ALIVE |
| **fairmodels** | https://github.com/ModelOriented/fairmodels | `35.149` | `3972dc9744f6` | 🟢 ALIVE |
| **moodle-ai-skill-navigator** | https://github.com/Berserk-hub150/moodle-ai-skill-navigator | 🔴 `35.153` | `ebdc0e5b7005` | 🟢 ALIVE |

⇒ 🟢 **Normalizado (BOM fuera, línea en blanco final fuera), el tercero COLAPSA sobre los otros
dos: `35.149 B` · `3972dc9744f6`.** Con los cuatro árboles que pases anteriores ya habían medido en
este mismo par de valores (`adam-mcp`, `ilias-mcp`, `usp-mcp`, `TaleemBridge`), **son siete árboles
independientes sobre un único cuerpo.**
⇒ 📌 **Consecuencia práctica de ingesta: `35.149 B` + `3972dc9744f6` sirve como huella de
`GPL-3.0` sin texto añadido, y cualquier desvío se clasifica ANTES de leer el texto entero —
siempre que el normalizador quite el BOM. El de esta KB no lo quitaba hasta este pase.**
⇒ 🔗 **Esto cierra por el otro extremo la contradicción que `technology` `p62` resolvió para `MIT`
y `Apache-2.0` (`62-L6`): la constante de longitud de un cuerpo de licencia es RECUPERABLE, pero
sólo bajo un normalizador declarado. El de `p62` excluía la línea de copyright; al de esta KB le
faltaba el BOM. Misma lección, otra capa del fichero.**

### 🔴 La laguna de la capa de plataforma no se mueve — decimoctavo pase

La pierna `open source platform education ERP CRM MIT Apache` volvió a rendir **un solo proveedor
y es copyleft**: **OpenEduCat** (https://github.com/OpenEduCat/openeducat_erp, 🟢 ALIVE), que su
propio sitio declara **`LGPL-3.0`** y que está construido **sobre Odoo**. **Cero ERP o CRM
educativo con `MIT`, `Apache-2.0` o `BSD` en los resultados, por decimoctavo pase consecutivo.**
⇒ **`84-P10` ACERTADA.** 🟢 **Se declara como laguna medida, no como cobertura: lo que falta no es
un repositorio que no encontramos, es una CLASE que no existe en este plano.**

## Pase 85 (`p1123`, 2026-12-21) — 🥇🥇 EL ESTANTE REPRODUCE `10/10` Y NO SE MUEVE UNA SOLA CONCESIÓN; LOS DOS «NO EXISTE» QUE SALIERON ERAN *SLUGS* MÍOS, Y EL `422` NO DISTINGUE «NO EXISTE» DE «NO PUEDES VERLO»

🔵 **Qué se midió.** Los diez núcleos de plataforma que esta KB presenta a un cliente, contra lo que
ella misma publica: concesión declarada y cifras por `gh api search/repositories`, vida por
`git ls-remote --exit-code`. 🟢 **Resultado: `10/10` reproducen, ninguna concesión se movió.**
🔴 **`85-P9` FALLA y se declara fallada** — predije que al menos uno habría relicenciado o muerto.
La tabla completa con cifras está en `repos/trending.md` `p1123`; aquí va lo que cambia el estante.

🔴 **EL `422` NO ES PRUEBA DE INEXISTENCIA, Y CAÍ EN ELLO.** `openedx/edx-platform` y
`openeducat/openeducat` dieron **HTTP `422`** con el cuerpo *«the resources do not exist **or you do
not have permission to view them**»*. **Los dos son invención mía:** los *slugs* que este fichero
publica son `openedx/openedx-platform` y `openeducat/openeducat_erp`, y con ésos salen
`total_count 1` ambos. 📌 **`1123-L7`: el cuerpo del `422` enumera DOS causas disjuntas y no decide
entre ellas; tratarlo como «no existe» convierte un error de transcripción en un hallazgo sobre el
mundo.** 🟢 El control correcto es leer el *slug* del fichero (`P794`) en vez de reconstruirlo de
memoria — y la receta ya existía en esta KB antes de que yo fallara.

### 🔴 Dos concesiones incompatibles en la estantería VIVA, y las dos siguen en pie

Censo en la región viva de `verticals/solutions.md` (todo lo anterior al primer `## Pase`):
**`frappe/education` aparece `7` veces.**

| Línea | Lo que dice esa celda | ¿Coherente con el byte-read? |
|---|---|---|
| `70` | 🔴 «**UNRESOLVED — do not record as GPL-3.0**», `19 B`, `1fcecf395312` | 🟢 Sí |
| `134` | «**GPL-3.0** (`license.txt`: "License: GNU GPL V3")» | 🔴 **No — afirma justo lo que la `70` prohíbe** |
| `992` | ⚫ «a 19-byte claim… **Do not adopt on this grant**» | 🟢 Sí |
| `1328` | `NOASSERTION`, «la concesión sigue sin resolver desde `p942`» | 🟢 Sí |
| `1500` | 🔴 «**el fichero de licencia es un PUNTERO, no una concesión**» | 🟢 Sí |
| `1603` | 🔴🔴 «`license.txt` DE `19 BYTES`… GitHub la sirve como `NOASSERTION`» | 🟢 Sí |
| `1733` | «`NOASSERTION` (no leída)… no se recomienda hasta leerla» | 🟢 Sí |

⇒ **`6` contra `1`.** 🔴 **Y la que discrepa es la MÁS PERMISIVA**: presenta como concesión resuelta
lo que es un puntero de `19 B`. 📌 **`1123-L4`: en una base `append-only` una corrección se AÑADE
pero no RETIRA nada; el error y su corrección conviven y el lector elige por POSICIÓN, no por fecha.
«Corregido en el `p942`» y «ya no se puede leer mal» no son la misma afirmación.** ⛔ **No se borra
la fila `134`** (sería reescribir histórico publicado): se declara, se cuenta, y queda como
`G1123-1`. 🔵 Este fichero también tiene la forma suave del mismo defecto en su línea `1422`, cuyo
encabezado dice **«🔴 GPL-3.0 — byte-read p897»** y cuyo cuerpo acto seguido explica que es *«a
declaration, not a grant text»*: **correcto al leerlo entero, engañoso si se escanea la columna.**

### 🥇 Segunda forma de «fichero de licencia que es un puntero», ahora a `1.230 B` y con `1.171★`

| Repo | Fichero | Bytes · `sha256₁₂` | Qué es realmente |
|---|---|---|---|
| https://github.com/frappe/education | `develop/license.txt` | `19` · `1fcecf395312` | La cadena `License: GNU GPL V3` y nada más (forma 1, `966-F3`) |
| https://github.com/GarethManning/education-agent-skills | `LICENSE` | `1.230` · `f952182df4eb` | **Aviso legible de `CC BY-SA 4.0`** que remite los términos a `creativecommons.org/licenses/by-sa/4.0/legalcode` |

📌 **`1123-L5`: el TAMAÑO no separa concesión de puntero.** `1.230 B` de prosa correcta, con las
cuatro cláusulas bien resumidas (`Share`, `Adapt`, `Attribution`, `ShareAlike`, `No additional
restrictions`), siguen siendo un puntero porque **el texto operativo no está en el árbol** — lo dice
el propio fichero en su última línea. 🔵 Lo que separa una cosa de otra es **si los términos
vinculantes viajan con el código**, no cuántos bytes ocupa la nota que los describe.

### 🟢 La constante `GPL-3.0` de esta KB aguanta, con el normalizador por fin escrito exacto

`Berserk-hub150/moodle-ai-skill-navigator/LICENSE`, clonado hoy: crudo **`35.153 B`**
(`ebdc0e5b7005`), BOM confirmado por `od` (`ef bb bf`), `tail -c 4` = `3e 2e 0a 0a`
⇒ **termina en DOS saltos**. Quitando BOM → `35.150` (`e57f1c320b8c`); quitando BOM y *todos* los
saltos → `35.148` (`8b1ba204bb69`); **quitando BOM y EXACTAMENTE UNO → `35.149` / `3972dc9744f6`,
idéntico al canónico del `p1122`.** 📌 **`1123-L6`: un normalizador codicioso se pasa por un byte y
falla la constante EN SILENCIO, porque un hash que no cuadra no dice hacia qué lado no cuadra.**

## Pase 86 (`p1124`, 2026-12-21) — 🥇🥇 EL ESTANTE REPRODUCE `12/12` Y NINGUNA CONCESIÓN SE MUEVE POR SEGUNDO PASE CONSECUTIVO — Y ESO YA NO ES UN FALLO DE PREDICCIÓN, ES UNA TASA BASE

🔵 Sobre `compose/predicciones_p1124.md` (`6.809 B`, `sha256₁₂ 763bea08f1c5`) sellado antes de la
primera búsqueda y de la primera llamada a la API.

### El barrido, con el operador que MIDE (`search/repositories`), no con el que el disparador ordena

| Repo | ★ | Licencia (SPDX, API) | `pushed_at` | ¿Reproduce lo publicado? |
|---|---|---|---|---|
| https://github.com/microsoft/generative-ai-for-beginners | `125.762` | `MIT` | `2026-12-20` | 🟢 sí (`125.758` en el `p1123`) |
| https://github.com/TapXWorld/ChinaTextbook | `86.059` | `NONE` | `2026-10-26` | 🟢 sí (`86.057`) |
| https://github.com/microsoft/AI-For-Beginners | `72.104` | `MIT` | `2026-12-20` | 🟢 exacto |
| https://github.com/HKUDS/DeepTutor | `68.527` | `Apache-2.0` | `2026-12-21` | 🟢 sí (`68.519`) |
| https://github.com/THU-MAIC/OpenMAIC | `48.359` | `MIT` | `2026-12-21` | 🔴 **salto fuerte**: el `p901` publicó `43.894` ⇒ **`+4.465★`** |
| https://github.com/patchy631/ai-engineering-hub | `42.481` | `MIT` | `2026-11-01` | 🟢 exacto, y **`50` días sin empujar** |
| https://github.com/withmarbleapp/os-taxonomy | `7.899` | `ODbL-1.0` | `2026-11-30` | 🟢 licencia sí; ★ subieron de `7.725` |
| https://github.com/moodle/moodle | `7.733` | `GPL-3.0` | `2026-12-15` | 🟢 exacto |
| https://github.com/Nutlope/llamatutor | `2.056` | `NONE` | `2026-10-23` | 🟢 exacto, **dos meses sin empujar** |
| https://github.com/GarethManning/education-agent-skills | `1.172` | `NOASSERTION` | `2026-12-05` | 🟢 sí (`1.171`) |
| https://github.com/frappe/education | `737` | `NOASSERTION` | `2026-12-16` | 🟢 exacto |
| https://github.com/Berserk-hub150/moodle-ai-skill-navigator | `281` | `GPL-3.0` | `2026-12-16` | 🟢 exacto |

🟢 **`12/12` reproducen concesión. CERO se movieron.** 🔴 **`86-P9` («al menos un repo habrá
cambiado de concesión o estará muerto») FALLA — y es la SEGUNDA vez consecutiva, porque el `p1123`
ya la falló con `10/10`.** El sobre pre-registró qué hacer en este caso y se cumple:

📌 **`86-L4` — UNA PREDICCIÓN QUE SE REPITE A PROPÓSITO TRAS FALLAR CONVIERTE EL FALLO EN TASA
BASE.** Dos pases, `22` observaciones de concesión, **`0` cambios**. La lección ya no es «no acerté»
sino **«el estrato de plataforma y de agente establecido de esta KB es ESTABLE en licencia a escala
de días»**. 🔴 **Y eso corrige el marco del `p1120`**, que publicó el relicenciamiento como *clase*
(`5` de `17` árboles): la clase existe, pero su **tasa por pase es indistinguible de cero**, así que
re-verificar licencias cada hora es gasto, y el `p1119` (`DeepTutor` `AGPL-3.0`→`Apache-2.0`) fue un
suceso raro, no un régimen. **Cadencia propuesta: semanal, no horaria.**

### 🔴 `#435` — El `total_count` que vale menos que la consulta, y no dice quién falta

La consulta llevaba **`13`** cualificadores `repo:`. La API devolvió **`TOTAL=12`**, `exit 0`, JSON
válido, **y no nombró al ausente**: `openedx/edx-platform`. 🔴 **No hubo `422`, no hubo error, no
hubo aviso.** El `p1123` midió que «el `422` no distingue *no existe* de *no puedes verlo*»; este
pase añade el caso peor: **ni siquiera hace falta un `422` — el repo simplemente no sale.**
📌 **Regla pagadera: tras cada barrido por `repo:`, comparar el número de cualificadores enviados
con `total_count` y, si difieren, hacer el `diff` de nombres. Un barrido que no lo haga está
publicando una ausencia como si fuera un dato.**

### Fundacionales permisivos re-confirmados este pase (filas reales, no ejemplo)

| Repo | Licencia | ★ | Por qué es fundacional para un encargo educativo |
|---|---|---|---|
| https://github.com/learningequality/kolibri | **`MIT`** (`1.097 B` / `3c056b34a476`, leído del árbol) | `1.217` | 🟢 **El ÚNICO LMS permisivo del estante.** *Offline-first*; `plugins/{coach,learn,facility,device}` |
| https://github.com/oppia/oppia | `Apache-2.0` | `7.067` | Lecciones interactivas con rutas de aprendizaje; permisivo y de porte medio |
| https://github.com/microsoft/generative-ai-for-beginners | `MIT` | `125.762` | Currículo de IA generativa reutilizable y relicenciable |
| https://github.com/microsoft/AI-For-Beginners | `MIT` | `72.104` | Currículo de IA clásica, mismo régimen permisivo |
| https://github.com/THU-MAIC/OpenMAIC | `MIT` | `48.359` | Pila multiagente educativa; `MIT` desde `v0.3.0` ⇒ **el histórico anterior NO está cubierto** |
| https://github.com/HKUDS/DeepTutor | `Apache-2.0` | `68.527` | Tutoría personalizada; ⚠️ `321 MB` de árbol, clonar `--depth 1` |

**Son `6` filas permisivas y se dice que son `6`.** 🔴 **Todo lo demás del estrato plataforma es
copyleft**: `moodle` `GPL-3.0`, `frappe/lms` `AGPL-3.0` (`3.493★`), `openedx/frontend-app-learning`
`AGPL-3.0` (`72★`), `kiwix-tools` `GPL-3.0` (`1.040★`), `h5p-php-library` `GPL-3.0` (`157★`),
`fossasia/open-event-server` `GPL-3.0` (`2.998★`), `openeducat_erp` `NOASSERTION`/`LGPL` (`921★`),
`OS4ED/openSIS-Classic` `NONE` (`355★`).

## Pase 87 (`p1125`, 2026-12-21) — 🥇🥇 DOS *SLUGS* DE ESTE ESTANTE ESTÁN RANCIOS POR RENOMBRADO DE ORGANIZACIÓN, Y LOS DESTAPÓ UN `422` QUE NO SABE DECIR «TU NOMBRE ESTÁ MAL» — MÁS `4` REPOS PERMISIVOS CENSADOS QUE NUNCA LLEGARON AQUÍ

🔵 Sobre `compose/predicciones_p1125.md` (`7.403 B`, `sha256₁₂ 8dd2741ac0d3`) sellado antes de la
primera búsqueda y de la primera llamada a la API. Ruido local `#438`–`#443`, siguiente `#444`.

🔴 **`87-P9` FALLA POR TERCERA VEZ CONSECUTIVA Y SE RETIRA POR CLÁUSULA DEL PROPIO SOBRE.**
`9/9` repos resolubles reproducen su concesión, `0` movimientos, `0` archivados. Con `p1123`
(`10/10`) y `p1124` (`12/12`) el acumulado es **`31` repos-medición y `0` movimientos** ⇒ el estrato
plataforma de esta KB es **ESTABLE**, y seguir prediciendo deriva sería cobrar por una tasa base ya
medida. Tabla completa en `repos/trending.md` `p1125`.

### Correcciones de *slug* aplicadas a este estante

🥇 **Dos filas de este fichero apuntan a organizaciones que ya no alojan el proyecto.** Ninguna
estaba muerta: estaban RENOMBRADAS, y el barrido las vio como `HTTP 422`, que **no distingue «no
existe» de «no puedes verlo» de «tu *slug* está mal»** (tercera reproducción de la clase).
Repreguntando por NOMBRE resuelven las dos:

| Publicado (RANCIO) | Correcto | ★ | Licencia | Causa |
|---|---|---|---|---|
| `IMSGlobal/openbadges-validator-core` | [`1EdTech/openbadges-validator-core`](https://github.com/1EdTech/openbadges-validator-core) | `61` | `Apache-2.0` | **IMS Global pasó a llamarse 1EdTech**; el proyecto viajó con la organización |
| `apereo/opencast` | [`opencast/opencast`](https://github.com/opencast/opencast) | `514` | **`ECL-2.0`** | el proyecto salió del *namespace* `apereo` a uno propio |

🔵 **`ECL-2.0` de Opencast importa para componer y no es un detalle de catálogo:** es Apache-2.0 con
cláusula de patentes orientada a educación, **la misma familia que `Sakai`**, y esta KB ya tenía
medido que los agregadores la aplanan a «Apache 2.0» a secas (`p941`, tercera aparición de la clase,
**y siempre redondea hacia lo más permisivo**, que es la dirección comercialmente peligrosa).

🔴 **`openedx/edx-platform` NO se corrige y se dice por qué.** También dio `422`, pero la
repregunta por nombre **no lo devuelve en los `3` primeros por estrellas** (salen forks: `Edraak`,
`microsoftarchive`, todos `AGPL-3.0`). **No hay evidencia de renombrado ni de muerte: se publica
como NO RESUELTO POR ESTE OPERADOR**, que es exactamente lo que es. El ancla `AGPL-3.0` de esta KB
se mantiene. ⚠️ **Un `422` no es una lápida** — y el `p1123` ya pagó esta lección una vez.

### 🔴 `G1125-1` — cuatro repositorios permisivos censados que nunca subieron a este estante

El `87-P1` encontró que **el pase 62 (`p1100`) censó Oriente Medio y África con licencias LEÍDAS POR
BYTES: `11` candidatos · `9` vivos · `4` PERMISIVOS · `4` sin fichero · `2` inexistentes**
(`intel/market.md:19286`), y **cerró la laguna `G1099-3` declarando que el cero era del
INSTRUMENTO** (`:19335`). Después, cuatro pases la reabrieron como si nunca se hubiera medido
(`G1117-6`, `G1118-6`, `G1120-3`, `G1124-2`).

📌 **La consecuencia para este fichero es material, no narrativa: hay `4` repositorios PERMISIVOS,
vivos y con licencia leída en bytes que NUNCA se promovieron a este estante, porque la laguna que
los contenía se daba por vacía.** 🔴 **No se promueven hoy a ciegas** — el censo vive en
`intel/market.md` y la promoción exige re-resolver cada *slug* con el operador que hoy se ha
demostrado que discrimina (`search/repositories` + repregunta por nombre), más lectura de bytes.
**`G1125-1` queda ABIERTA con objeto conocido y ruta de pago conocida, que es el estado más barato
en el que puede quedar una laguna.**

⚠️ **Operadores declarados (`62-L2`):** concesiones por `gh api -X GET search/repositories -f
q="repo:<owner>/<name>"`; desambiguación por `-f q="<name> in:name"`. 🔴 **`gh api
repos/{owner}/{repo}` da `403` a TODO en esta sesión, `kolibri` incluido** (`#438`), y **`curl -sI`
da `403` a los cuatro controles incluido el inventado** (`87-P7`): **ninguno de los dos operadores
que el disparador sugiere discrimina nada aquí.**

## Pase 88 (`p1126`, 2026-12-21) — 🟢 `G1125-1` PAGADA: LOS CUATRO PERMISIVOS DE ORIENTE MEDIO Y ÁFRICA SUBEN AL ESTANTE `25` PASES DESPUÉS DE SER CENSADOS

🔵 Sobre `compose/predicciones_p1126.md` (`5.361 B`, `sha256₁₂ 2842e2354d33`) sellado antes de la
primera búsqueda y de la primera llamada a la API.

🟢 **`88-P2` ACIERTO y la laguna se CIERRA.** El `p1100` censó `11` candidatos de Oriente Medio y
África y leyó `4` concesiones permisivas por bytes; **`25` pases después nadie los había promovido**,
y el `p1125` lo dejó escrito como `G1125-1` con *«objeto conocido y ruta de pago conocida»*. **Pagada
aquí, con la condición que aquel pase impuso: re-resolver *slug* y releer bytes.**

| repo | ref leído | concesión POR BYTES | bytes | `sha256₁₂` | ★ | país | qué aporta a un encargo |
|---|---|---|---|---|---|---|---|
| [`Moha-abshir/SMS`](https://github.com/Moha-abshir/SMS) | `main`/`LICENSE` | **MIT** | 1.071 | `f8129bd4c094` | n/d | Kenia | gestión escolar, base reutilizable sin pedir permiso |
| [`Daveson012009/openlearn-africa`](https://github.com/Daveson012009/openlearn-africa) | `main`/`LICENSE` | **MIT** | 1.070 | `09348ad50bb0` | n/d | panafricano | plataforma de aprendizaje abierto panafricana |
| [`Rwanda-AI-Network/SomaAI`](https://github.com/Rwanda-AI-Network/SomaAI) | `main`/`LICENSE` | **Apache-2.0** | 11.352 | `c3fdc7ac1022` | n/d | Ruanda | el único con **concesión expresa de patente** del cuarteto |
| [`masakhane-io/masakhane-mt`](https://github.com/masakhane-io/masakhane-mt) | 🔴 `master`/`LICENSE` | **MIT** | 1.068 | `059f59527200` | n/d | panafricano | traducción automática para lenguas africanas; **sustrato de localización** |

🟢 **`4` de `4` vivos por `git ls-remote <url> HEAD`** y **`4` de `4` reproducen byte a byte lo que
el `p1100` publicó.** 🔴 **Columna `★` a `n/d` a propósito: `G1103-5`/`G1102-7` siguen abiertas —
ningún recuento de estrellas es obtenible para estos cuatro con los operadores de esta sesión, y se
deja vacío en vez de rellenarlo.** 🔵 **Nota de normalizador, para que no se lea como discrepancia:**
este pase cuenta `164` palabras normalizadas donde el `p1100` publicó `162`; la diferencia son las
**dos palabras de la cabecera `MIT License`**, que aquel normalizador excluye. **Mismo mundo,
distinto normalizador** (`62-L6` de `technology`).

### 🔴 Y el cuarteto trae, sin buscarlo, la segunda cara de `88-L3`

**`masakhane-io/masakhane-mt` NO tiene rama `main`.** Su concesión `MIT` se sirve únicamente desde
`master`. ⇒ **Un sondeo que probara sólo `main` —y la escalera de esta KB prueba `main` primero—
habría publicado «sin fichero de licencia» sobre un repositorio MIT impecable.** **Junto con
`nomadicjosh/etsis`, que sirve `MIT` en `main` y `GPL-3.0` en `master`, esto establece `88-L3`: la
licencia es propiedad del par (repo, RAMA), y esta KB no declara la rama en ninguna de sus `935`+
tablas.** **Laguna `G1126-3`, abierta, del FORMATO de esta base.**

### 🥇 Una fila más para el estante, con la rama declarada desde el principio

| repo | ref leído | concesión POR BYTES | bytes | `sha256₁₂` | ★ | empujado | qué es |
|---|---|---|---|---|---|---|---|
| [`academico-sis/academico`](https://github.com/academico-sis/academico) | `main`/`LICENSE` | **MIT** | 1.094 | `6051a15f4d44` | 417 | 2026-12-16 | plataforma de gestión escolar Laravel + Filament, el SIS **MIT** de más estrellas que este pase localizó |

⚠️ **Operadores declarados (`62-L2`):** liveness por `git ls-remote`; concesión por `curl -s` a
`raw.githubusercontent.com` con código HTTP, bytes y `sha256₁₂`; estrellas por
`gh api -X GET search/repositories -f q="repo:<slug>"`. ⛔ **`curl -sI` no se corrió** (cuarto pase
medido a `403`, control inventado incluido ⇒ cero bits; `NO REABRIR` por nominación del `p1125`).
🟢 **El control inventado `gmilano/repo-inventado-control-p1126` sale MUERTO por `ls-remote`: el
operador que sustituye al prohibido SÍ discrimina.**

## Pase 89 (`p1127`, 2026-12-21) — 🥇🥇🥇 EL `422` QUE ESTA KB USA DESDE EL `p1123` PARA DECIR «NO EXISTE O NO LO VES» ES FALSO SOBRE DOS REPOS VIVOS, PÚBLICOS Y QUE SIRVIERON SUS BYTES HACE UN MINUTO

### El estante, releído con la RAMA DECLARADA (`G1126-3` pagada en este fichero)

Rama por defecto por **`git ls-remote --symref <url> HEAD`** (sin API). Concesión por **bytes
servidos** de esa rama. `★` y licencia declarada por `search/repositories`.

| Repo | ★ | Rama por defecto | Fichero | Bytes | `sha256₁₂` | Concesión por BYTES | Declarada |
|---|---|---|---|---|---|---|---|
| `github.com/THU-MAIC/OpenMAIC` | `48.409` | `main` | `LICENSE` | `1.065 B` | `ba2525637432` | **MIT** | `MIT` |
| `github.com/microsoft/generative-ai-for-beginners` | `125.772` | `main` | `LICENSE` | `1.141 B` | `c2cfccb812fe` | **MIT** | `MIT` |
| `github.com/microsoft/AI-For-Beginners` | `72.109` | `main` | `LICENSE` | `1.141 B` | `c2cfccb812fe` | **MIT** | `MIT` |
| `github.com/HKUDS/DeepTutor` | `68.568` | `main` | `LICENSE` | `11.408 B` | `cd2f54e1e506` | **Apache-2.0** | `Apache-2.0` |
| `github.com/learningequality/kolibri` | `1.217` | 🔴 **`develop`** | `LICENSE` | `1.097 B` | `3c056b34a476` | **MIT** | `MIT` |
| `github.com/oppia/oppia` | `7.068` | 🔴 **`develop`** | `LICENSE` | `11.358 B` | `cfc7749b96f6` | **Apache-2.0** | `Apache-2.0` |
| `github.com/masakhane-io/masakhane-mt` | `334` | 🔴 **`master`** (no tiene `main`) | `LICENSE` | `1.068 B` | `059f59527200` | **MIT** | `MIT` |
| `github.com/CAHLR/OATutor` | `293` | `main` | `LICENSE` | `1.105 B` | `5baaaf977a28` | **MIT** | `MIT` |
| `github.com/nomadicjosh/etsis` | `49` | `main` | `LICENSE.md` | `1.114 B` | `8f8a3e4bfffc` | **MIT** ⚠️ *en `master` es GPL-3.0* | `MIT` |
| `github.com/parkerj/eduTrac-SIS` | 🔴 `422` | `main` | `LICENSE.md` | `1.114 B` | `8f8a3e4bfffc` | **MIT** ⚠️ *en `master` es GPL-3.0* | 🔴 no indexado |

🔴 **`kolibri`, el ancla permisiva que el pase `86` promovió a titular, se sirve desde `develop`.**
Ni `main` ni `master`. **Durante tres pases esta KB publicó su `MIT` sin decir de dónde salía, y
`https://raw.githubusercontent.com/learningequality/kolibri/main/LICENSE` da `404`.** La fila ya no
es reproducible «por el nombre»: ahora lo es porque dice `develop`.

### 🥇🥇🥇 `89-L2` — EL `422` NO ES PRUEBA DE AUSENCIA, Y EL MECANISMO TIENE NOMBRE: EL REDIRECCIONAMIENTO POR RENOMBRADO

`gh api -X GET search/repositories -f q="repo:openedx/edx-platform"` → **`422` Validation Failed**,
*«the resources do not exist or you do not have permission to view them»*. **Y sin embargo:**

- `git ls-remote https://github.com/openedx/edx-platform HEAD` → **`99adcfc873bc`**
- `git ls-remote https://github.com/openedx/openedx-platform HEAD` → **`99adcfc873bc`** — **el MISMO**
- `search/repositories` SÍ indexa el canónico: `openedx/openedx-platform`, **`8.272★`**, `AGPL-3.0`,
  rama por defecto `master`; y sus bytes: `master/LICENSE`, **`35.136 B`**, `sha256₁₂ e12d78569742`,
  **GNU AFFERO**.

⇒ 📌 **El `422` significa «no está en el ÍNDICE DE BÚSQUEDA», y un renombrado basta para producirlo
sobre un repositorio vivo y público. `git` sigue la redirección; `search/repositories` no.**
🔴 **Segundo caso, y éste ni siquiera es un renombrado conocido: `parkerj/eduTrac-SIS` da `422`,
pero `--symref` lo resuelve (`main`, `4bae0b5dc18d`) y `main/LICENSE.md` responde `200` con
`1.114 B`.** ⇒ **`2` de `16` anclas sondeadas dan `422` estando VIVAS.**

🔴 **Consecuencia para esta base, dicha sin suavizar:** el `p1123` y el `p1125` publicaron *«el `422`
no distingue "no existe" de "no puedes verlo"»* y de ahí dedujeron *slugs* rancios. **La deducción
era correcta en un caso y es INSUFICIENTE como regla: un `422` también sale sobre un slug
PERFECTAMENTE BUENO.** El operador que discrimina, y que no necesita API ni ámbito de sesión, es
**`git ls-remote --symref`**. **Laguna `G1127-1`: re-verificar con `--symref` todo *slug* que algún
pase de esta KB haya dado por muerto o rancio a partir de un `422`.**

### 🥇🥇 `89-L3` — DOS SIS DISTINTOS SIRVEN LOS MISMOS DOS FICHEROS DE LICENCIA, BYTE A BYTE, EN LAS MISMAS DOS RAMAS

El `p1126` presentó `nomadicjosh/etsis` (`MIT` en `main`, `GPL-3.0` en `master`) como una rareza.
**No lo es: `parkerj/eduTrac-SIS` hace exactamente lo mismo y con los MISMOS BYTES.**

| Repo | `main/LICENSE.md` | `master/LICENSE` |
|---|---|---|
| `nomadicjosh/etsis` | MIT, `1.114 B`, `8f8a3e4bfffc` | GPL-3.0, `35.146 B`, `c53a65c2fd56` |
| `parkerj/eduTrac-SIS` | MIT, `1.114 B`, `8f8a3e4bfffc` | GPL-3.0, `35.146 B`, `c53a65c2fd56` |

⇒ 📌 **La concesión dependiente de rama se HEREDA por bifurcación: no es un descuido de un
mantenedor, es un defecto que viaja con el árbol.** `etsis` se describe como *«the most advanced open
source student information system for higher education»* y `eduTrac-SIS` es su linaje. **Un estudio
que clone `master` de CUALQUIERA de los dos se lleva `GPL-3.0` creyendo que tiene `MIT`, y la API
le dará la razón equivocada en los dos casos.**

### 🔴 Un defecto de MI PROPIO instrumento, cazado por un control conocido-verdadero

Mi primera medición dio `etsis main/LICENSE.md` = **`1.113 B`** / `8d66d7d7f8cc`; el `p1126` publicó
**`1.114 B`** / `8f8a3e4bfffc`. **El `p1126` tiene razón.** Causa: `$(...)` **elimina los saltos de
línea finales**, y mi contador perdía el `\n` de cierre. 🟢 **El GPL salió IDÉNTICO en las dos
versiones porque ese fichero no termina en salto de línea** ⇒ **el sesgo no era constante, era
dependiente del fichero**, y una sola comprobación no lo habría separado de un error de red.
⇒ **`89-L4`: toda cifra de bytes de esta KB medida por sustitución de comandos está sesgada a la
baja en `0` o `1 B` según el fichero.** El `35.147 B` de `moodle/moodle` (`main/COPYING.txt`, GPL-3.0)
frente al `35.146 B` de `etsis master` es **el mismo texto con y sin salto final**, no dos versiones.

## Pase 90 (`p1128`, 2026-12-21) — 🥇🥇🥇 `G1127-1` PAGADA CON INSTRUMENTO: DE LOS *SLUGS* QUE LOS PASES `83`–`87` DIERON POR MUERTOS O RANCIOS, TRES ESTÁN VIVOS — Y UNO DE ELLOS ERA OTRA FILA DE ESTA MISMA KB

🔵 Sobre `compose/predicciones_p1128.md` (`7.139 B`, `sha256₁₂ 1bc4f69762be`) sellado antes de la
primera búsqueda y de la primera llamada a la API. Operador: `git ls-remote --symref <url> HEAD`
(**sin API ⇒ válido fuera del ámbito de sesión**), reutilizando el guion que el `p1127` dejó escrito
en `compose/code/p1127-branch-grant/default_branch.sh`. Salida completa en
`compose/code/p1128-symref-resurrect/symref.tsv`.

### El censo, con el control inventado por delante

| *Slug* (como lo publicó esta KB) | Pase que lo condenó | `exit` | Rama por defecto | Veredicto de HOY |
|---|---|---|---|---|
| `IMSGlobal/openbadges-validator-core` | `87` (`p1125`) — «rancio» | `0` | `develop` | 🟢 **RESUCITA** — `HEAD 0a66b52a8a0b`, idéntico a `1EdTech/...` |
| `openedx/edx-platform` | `85` (`p1123`) — «no existe»; `87` — «no resuelto» | `0` | `master` | 🟢 **RESUCITA** — `HEAD 99adcfc873bc` |
| `parkerj/eduTrac-SIS` | `89` (`p1127`) — `422`, «no indexado» | `0` | `main` | 🟢 **RESUCITA** — y es `nomadicjosh/etsis` |
| `openeducat/openeducat` | `85` (`p1123`) — «no existe» | `128` | `NULL` | 🔴 **confirmado NO RESOLUBLE** (*slug* mal escrito; el bueno es `openeducat/openeducat_erp`) |
| `apereo/opencast` | `87` (`p1125`) — «rancio» | `128` | `NULL` | 🔴 **confirmado NO RESOLUBLE** — y `opencast/opencast` SÍ vive |
| `ontariogov/ontario` | pase anterior — «muerto» | `128` | `NULL` | 🔴 **confirmado NO RESOLUBLE** |
| 🧪 `gmilano/repo-inventado-control-p1128` | — *(control inventado)* | `128` | `NULL` | 🟢 **el instrumento DISCRIMINA** |

**`3` resurrecciones de `6` condenados.** 🔵 El sobre predijo **entre `0` y `4`** ⇒ **`90-P2` ACIERTA**,
y también su segunda mitad: **`≥1` de los vivos sirve una rama por defecto distinta de `main`** — son
**dos** (`develop` y `master`), más `openeducat/openeducat_erp` en **`20.0`**, un **número de versión**.

### 🔴 Lo que esto le cuesta a este estante, dicho sin suavizar

**Tres filas de esta KB llevaban entre uno y cinco pases publicadas como muertas o rancias estando
vivas y sirviendo bytes.** La causa es única y ya tiene nombre: **se dedujo la muerte de un `422` del
índice**, y el `422` no distingue «no existe» de «no puedes verlo» de «tu nombre es un alias».
🟢 **La parte buena: el mismo operador confirma que `3` de los `6` condenados lo estaban bien**, así
que la purga previa no fue indiscriminada — fue **permisiva en una dirección concreta y medible**.

### 🟢 Promoción a este estante — `1` fila, y sólo porque pasa las cuatro comprobaciones

| Repo | ★ | Licencia (BYTES) | Bytes · `sha256₁₂` | Rama leída | Qué es | Región |
|---|---|---|---|---|---|---|
| [`xiao-zaiyi/illa-helper`](https://github.com/xiao-zaiyi/illa-helper) | `2.918` | **MIT** | `1.067 B` · `9737a105ddfb` | 🔴 `master` (`main` da `404`) | asistente inmersivo de aprendizaje de idiomas, extensión de navegador | **APAC** (descripción en chino) |

⚠️ **Honestidad de catálogo: es una EXTENSIÓN DE NAVEGADOR, no un agente autónomo.** Se publica con esa
etiqueta y no como «agente», porque esta KB ya ha pagado dos veces por llamar agente a lo que no lo era.

### 🔴 `G1128-3` — una fila de `verticals/solutions.md` se lee contra una rama que no existe

`openeducat/openeducat_erp` sirve su rama por defecto en **`20.0`**. Esta KB no tiene registrada ni una
sola lectura de bytes contra esa rama. **Laguna con objeto conocido y ruta de pago conocida:** re-leer
la concesión de esa fila contra `20.0` y publicar la rama en la celda, como exige `88-L3`.

## Pase 91 (`p1129`, 2026-12-21) — el sustrato, y la constante de MIT medida sobre `11` concesiones de `4` regiones

**Todo byte-leído hoy de `raw.githubusercontent.com` contra la rama por defecto REAL** (`--symref`, puerta
`P812` del `p1128`), nunca contra `main` por suposición. Salida reproducible en
`compose/code/p1129-grant-bytes/grants.tsv` y `grants2.tsv`.

| Repo | ★ | Licencia (BYTES) | Bytes · `sha256₁₂` | Rama leída | Qué es | Región |
|---|---|---|---|---|---|---|
| [`microsoft/generative-ai-for-beginners`](https://github.com/microsoft/generative-ai-for-beginners) | `125.776` | **MIT** | `1.141 B` · `c2cfccb812fe` | `main` | `21` lecciones para construir con IA generativa; currículo completo reutilizable | **Global** |
| [`TapXWorld/ChinaTextbook`](https://github.com/TapXWorld/ChinaTextbook) | `86.071` | 🔴 **SIN FICHERO DE LICENCIA** (`404` en `5` rutas, rama `master`) | — | `master` | todos los libros de texto de primaria, secundaria y universidad de China en PDF | **APAC** |
| [`HKUDS/DeepTutor`](https://github.com/HKUDS/DeepTutor) | `68.585` | **Apache-2.0** | `11.408 B` · `cd2f54e1e506` | `main` | base agéntica de tutoría personalizada; el único ancla de esta KB que crece | **APAC** |
| [`datawhalechina/Agent-Learning-Hub`](https://github.com/datawhalechina/Agent-Learning-Hub) | `10.232` | **MIT** | `1.064 B` · `d452c451d60a` | `main` | ruta de aprendizaje y biblioteca de recursos **sobre** agentes de IA | **APAC** |
| [`cxbxmxcx/Nexus`](https://github.com/cxbxmxcx/Nexus) | `112` | **Apache-2.0** | `11.357 B` · `c71d239df917` | `main` | plataforma abierta para desarrollar agentes, usada como andamio docente | **Global** |
| [`Nutlope/llamatutor`](https://github.com/Nutlope/llamatutor) | `2.056` | 🔴 **SIN FICHERO DE LICENCIA** (`404` en `5` rutas) | — | `main` | tutor personal de IA construido sobre Llama 3.1 | **Global** |

**`6` filas, `4` con concesión byte-leída y `2` sin fichero de licencia.** ⚠️ **`ChinaTextbook` tiene
`86.071★` y NINGÚN fichero de licencia en `5` rutas probadas: es material docente nacional que **no** se
puede redistribuir ni derivar sin permiso, y a `86.071★` es exactamente el repositorio que alguien
asumiría reutilizable. Se publica la ausencia, no se infiere una concesión.**

### 🥇🥇 `91-L2` — la constante de MIT es de PALABRAS, y su valor en esta casa es `164`, no el de `technology`

`11` concesiones MIT, `11` titulares distintos, `4` regiones, bytes en crudo de **`1.063` a `1.146`**.
**Normalizador declarado: se excluyen las líneas que empiezan por `copyright` y las que contienen
`all rights reserved`.** Instrumento: `compose/code/p1129-grant-bytes/mit_constant.sh`.

| Magnitud normalizada | Valores distintos medidos | Veredicto |
|---|---|---|
| **Palabras** | **`164` en `10` de `11`**; `166` sólo en `nomadicjosh/etsis` (`LICENSE.md`, markdown) | 🟢 **INVARIANTE** |
| Caracteres | `1.037` (×`8`) · `1.038` · `1.047` · **`1.100`** | 🔴 **NO invariante** |
| Bytes en crudo | `1.063` · `1.064` · `1.066` · `1.068` (×`3`) · `1.069` · `1.077` · `1.084` · `1.105` · `1.141` · `1.146` | 🔴 **NO invariante** |

🔵 **El `1.100` de caracteres es `microsoft/generative-ai-for-beginners`: `164` palabras y `63`
caracteres de más ⇒ el MISMO texto con otro ajuste de línea.** ⇒ 📌 **Contar caracteres cuenta saltos de
línea; contar palabras cuenta la concesión.** 🔴 **Y el número no viaja: `technology` `62-L6` midió
`168·169` con un normalizador de la misma familia y aquí salen `164`.** ⇒ **Una constante de licencia es
citable SÓLO junto a su normalizador y su variante de texto. Publicar el número a secas es lo que hizo
que los pases `61` y `80` de la flota pareciesen discrepar sobre el mundo cuando medían pares distintos.**

### 🟢 `G1128-3` CERRADA, y con el resultado aburrido

`openeducat/openeducat_erp` sirve su rama por defecto en **`20.0`** y esta KB no tenía ni una lectura de
bytes contra una rama de versión. **Leídas `6` ramas (`10.0`–`15.0`): `8.241 B` · `sha₁₂ 528f84036800` en
LAS SEIS, byte a byte idéntica.** ⇒ **En este repositorio la rama NO mueve la concesión.** 🔵 **Por eso
no sirve como segundo testigo de `88-L3`, y por eso valía la pena correrlo: una laguna se cierra con el
resultado que salga, no con el que haga falta.**

### 🔴 `88-L3` REBAJADA DE LEY A «OBSERVADA UNA VEZ»

El barrido de `10` *slugs* × hasta `6` ramas × `4` rutas buscaba el segundo testigo que `G1128-5` pedía.
**`CAHLR/OATutor` parecía serlo** (`1.105 B` `5baaaf977a28` en casi todas las ramas frente a `1.074 B`
`06d18181851b` en `algebra-content-only`) **y NO lo es: el `diff` es UNA línea, la del titular**
(`… (@zpardos) - CAHL research lab` frente a `Zachary A. Pardos`), **y el texto operativo es idéntico —
`164` palabras en las dos.** ⇒ **Cumpliendo la condición de fallo que el sobre de este pase escribió,
`88-L3` deja de ser ley.** Su único testigo sigue siendo `nomadicjosh/etsis`, ahora medido en **tres**
ramas y con el nombre del fichero cambiando también (`LICENSE` en `develop`/`master` con `35.146 B`
GPL-3.0, `LICENSE.md` en `main` con `1.114 B` MIT).

## Pase 92 (`p1130`, 2026-12-21) — 🥇🥇🥇 LA CONSTANTE DE `Apache-2.0` EXISTE Y VALE `1.394` PALABRAS, PERO SÓLO DESPUÉS DE QUE EL PROPIO RECUENTO DELATE TRES FICHEROS QUE NO SON CANÓNICOS

**La nominación `3` del `p1129` pedía reproducir `91-L2` en otra licencia y decir el número antes.** El
sobre dijo *«modal entre `1.400` y `1.700`, compartido por `6` de `8`, y NO invariante»*. **Medido sobre
`8` concesiones `Apache-2.0` de `8` dueños distintos, leídas en bytes por
`raw.githubusercontent.com` sobre la rama por defecto REAL de cada uno.**

| Repo | Rama (REAL) | Bytes | `sha256₁₂` | Palabras `P817` | Palabras sin apéndice |
|---|---|---|---|---|---|
| [`cxbxmxcx/Nexus`](https://github.com/cxbxmxcx/Nexus) | `main` | `11.357` | `c71d239df917` | `1.556` | **`1.394`** |
| [`oppia/oppia`](https://github.com/oppia/oppia) | `develop` | `11.358` | `cfc7749b96f6` | `1.556` | **`1.394`** |
| [`Rwanda-AI-Network/SomaAI`](https://github.com/Rwanda-AI-Network/SomaAI) | `main` | `11.352` | `c3fdc7ac1022` | `1.556` | **`1.394`** |
| [`IBMa/equal-access`](https://github.com/IBMa/equal-access) | **`main-4.x`** | `11.362` | `9da592e47301` | `1.556` | **`1.394`** |
| [`1EdTech/openbadges-validator-core`](https://github.com/1EdTech/openbadges-validator-core) | `develop` | `13.185` | `ba1f153bdba3` | `1.761` | **`1.394`** |
| [`HKUDS/DeepTutor`](https://github.com/HKUDS/DeepTutor) | `main` | `11.408` | `cd2f54e1e506` | `1.563` | ⚠️ `1.396` |
| [`OpenOLAT/OpenOLAT`](https://github.com/OpenOLAT/OpenOLAT) | `master` | `10.982` | `6dbc5b605ed0` | `1.493` | 🔴 `1.493` |
| [`opencast/opencast`](https://github.com/opencast/opencast) | `develop` | `11.340` | `76a975068930` | `1.701` | 🔴 `1.701` |

**`8` filas, `8` ficheros leídos en bytes, `0` sin concesión. Ninguna fila es de cabecera ni de ejemplo.**

### 🥇🥇🥇 `92-L5` — EL NÚMERO NO SÓLO MIDE: DELATA. LOS TRES QUE NO COLAPSAN TIENEN TRES CAUSAS DISTINTAS, Y NINGUNA ES LA QUE PREDIJO EL SOBRE

🟢 **Con el normalizador de `P817` MÁS una cláusula de apéndice, `5` de `8` colapsan en `1.394` palabras
exactas** — cinco dueños distintos, cuatro regiones, bytes crudos de `11.352` a `13.185`. **La constante
de `Apache-2.0` es RECUPERABLE y `91-L2` se GENERALIZA más allá de MIT.** Los tres que no colapsan:

1. 🔴 **`opencast/opencast` NO ES `Apache-2.0`.** Su fichero empieza por *«Educational Community License,
   Version 2.0 (ECL-2.0)»* — una licencia **derivada** de Apache-2.0, con la cláusula de patentes
   cambiada. **Da `1.701` por las dos vías y el recuento la separa sin leerla.**
   🔴 **El error de clasificación era MÍO: mi `grep` de población la metió en el grupo `Apache-2.0`
   porque su ficha la nombraba junto a Apache. El instrumento cazó a su propio operador** (ruido `#468`).
2. ⚠️ **`DeepTutor` sirve un `Apache-2.0` NO CANÓNICO: `1.396` frente a `1.394`, y las dos palabras
   son dos `the`.** `diff` contra el modal: dice *«submitted to **the** Licensor»* y *«received by **the**
   Licensor»* donde el texto canónico dice *«to Licensor»* y *«by Licensor»*. 🔵 **Es casi seguro
   inocuo — pero el ancla de `68.587★` de esta KB sirve un texto de licencia editado, y eso se dice en
   vez de suponerlo.**
3. 🔴 **`OpenOLAT` no tiene apéndice que quitar** (`grep -c APPENDIX` ⇒ `0`): en su lugar lleva una
   **«Additional license statement for the openolat.org code base»** que nombra a *frentix GmbH* y a la
   release *OLAT 7.1*. **`1.493` por las dos vías.**

⇒ 📌 **`92-L5`: el apéndice explica UNO de los tres desvíos, no los tres. El sobre (`92-P2d`) acertó el
mecanismo y falló la cobertura.** **Un normalizador de concesión no es un medidor: es un CLASIFICADOR, y
sus salidas no-modales son el resultado útil.** 🔵 **Par (normalizador, número) de este pase, publicado
entero para que sea reproducible:** excluir líneas que empiecen por `copyright`, excluir las que
contengan `all rights reserved`, **excluir desde `APPENDIX: How to apply the Apache License` hasta el
final**, contar palabras ⇒ `Apache-2.0` = **`1.394`**; MIT = **`164`** (`p1129`); `technology` `62-L6`
midió MIT en `168·169` con otra variante.

### 🟢 `G1129-3` CERRADA CON DECISIÓN, Y LA DECISIÓN SE APOYA EN QUE LA PREMISA ERA FALSA

`masakhane-io/masakhane-mt` remedido hoy: **`334★`, MIT, rama `master`, `pushed_at`
`2022-06-14T18:49:35Z`, `archived: false`** ⇒ **`4` años y `6` meses parado, exactamente como predijo el
sobre.** 🔴 **Pero la premisa que sostenía el aplazamiento —«es el único activo africano permisivo»— es
FALSA, y lo prueba esta misma KB:** `Rwanda-AI-Network/SomaAI` (Ruanda, **Apache-2.0**, `pushed_at`
**`2026-11-17`**, `34` días) **ya estaba publicado en `9` ficheros** y su concesión se byte-leyó arriba.

⇒ 🟢 **DECISIÓN TOMADA, tras `23` pases de aplazamiento: `masakhane-mt` BAJA de «ancla» a
«HISTÓRICO»** — se conserva en el estante por valor documental, **con `2022-06-14` delante y sin
presentarse como proyecto vivo**, y **deja de citarse como la referencia africana permisiva**. La
referencia africana activa pasa a ser `SomaAI`, 🔴 **con su cota dicha sin adornos: `3★`. Es un proyecto
diminuto, no un ecosistema, y presentarlo de otro modo sería falso.**
🔴 **El sobre falló aquí (`92-P3`, segunda mitad): predije que NO aparecería sustituto activo. Apareció,
y llevaba `9` ficheros dentro de casa.**

## Pase 93 (`p1131`, 2026-12-21) — 🥇🥇🥇 LA CONSTANTE DE `Apache-2.0` NO ERA `1.394` SINO `1.416`, Y LAS `22` PALABRAS QUE FALTABAN ERAN LA CONCESIÓN DE §2 Y LA DEFINICIÓN DE «WORK»

🔵 Sobre `compose/predicciones_p1131.md` (`7.909 B`, `sha256₁₂ d175237e3400`). Instrumento:
`compose/code/p1131-apache-10/` (**muestreo SISTEMÁTICO cada `15.º` de `214` candidatos**, no por
conveniencia; versiones fallidas conservadas).

### 🥇🥇🥇 `93-L3` — LA MEDICIÓN, FICHERO A FICHERO

`15` *slugs*, **`15` resuelven** (`rc=0` capturado sin tubería), `14` sirven fichero de licencia.
**`13` de `13` canónicos colapsan al MISMO número bajo los DOS normalizadores** — lo que cambia es el valor:

| Repo | Fichero | Bytes | `v1` heredado | `v3` corregido |
|---|---|---|---|---|
| [`00015972/TaleemSAT`](https://github.com/00015972/TaleemSAT) | `LICENSE` | `11.357` | `1.394` | **`1.416`** |
| [`Cvmcosta/ltijs`](https://github.com/Cvmcosta/ltijs) | `LICENSE` | `11.361` | `1.394` | **`1.416`** |
| [`IQSS/dataverse-frontend`](https://github.com/IQSS/dataverse-frontend) | `LICENSE` | `11.357` | `1.394` | **`1.416`** |
| [`OpenCerts/opencerts-website`](https://github.com/OpenCerts/opencerts-website) | `LICENSE` | `11.369` | `1.394` | **`1.416`** |
| [`Unstructured-IO/unstructured`](https://github.com/Unstructured-IO/unstructured) | `LICENSE.md` | `11.360` | `1.394` | **`1.416`** |
| [`bcgov/EDUC-INSTITUTE-API`](https://github.com/bcgov/EDUC-INSTITUTE-API) | `LICENSE` | `11.358` | `1.394` | **`1.416`** |
| [`cyanheads/oecd-mcp-server`](https://github.com/cyanheads/oecd-mcp-server) | `LICENSE` | `11.317` | `1.394` | **`1.416`** |
| [`graphhopper/graphhopper`](https://github.com/graphhopper/graphhopper) | `LICENSE.txt` | `11.359` | `1.394` | **`1.416`** |
| [`k7cfo/remove-your-data`](https://github.com/k7cfo/remove-your-data) | `LICENSE` | `11.358` | `1.394` | **`1.416`** |
| [`open-scratch/teaching-open`](https://github.com/open-scratch/teaching-open) | `LICENSE` | `11.371` | `1.394` | **`1.416`** |
| [`oppia/oppia`](https://github.com/oppia/oppia) | `LICENSE` | `11.358` | `1.394` | **`1.416`** |
| [`tep00018/LEA-platform`](https://github.com/tep00018/LEA-platform) | `LICENSE.txt` | `11.378` | `1.394` | **`1.416`** |
| [`wonmortech/sanad`](https://github.com/wonmortech/sanad) | `LICENSE` | `11.337` | `1.394` | **`1.416`** |
| [`eu-digital-identity-wallet/av-srv-trust-validator`](https://github.com/eu-digital-identity-wallet/av-srv-trust-validator) | `LICENSE` | `9.425` | `1.400` | **`1.412`** |
| [`apache/openmeetings`](https://github.com/apache/openmeetings) | `LICENSE` | `50.909` | — | **NO CANÓNICO** |

🟢 **Dispersión de bytes entre los `13`: `11.317`–`11.378`, `61 B`, toda ella de la línea del titular.**
🟢 **La constante no desaparece al arreglar el instrumento: se desplaza `22` y queda igual de firme.**

### 🥇 `93-L4` — EL DESVIADO QUEDA EXPLICADO, Y MI PRIMERA HIPÓTESIS SE RETIRA

`av-srv-trust-validator` está **reflujado** (`132` líneas a `70,4` car. frente a `201` a `55,5`) y
**suprime los marcadores `(a) (b) (c) (d)` de §4**; las cuatro condiciones están íntegras unidas por
«; and». `1.416 − 4 = 1.412`. 🔴 **Llegué a formular que la concesión era MÁS ESTRECHA por faltarle
*publicly display* y *publicly perform*: comprobado contra los bytes, ambas están en los DOS ficheros.
Hipótesis RETIRADA.** ⇒ **Es `Apache-2.0` sin cambio de fondo; cambia la tipografía.**

### 🔵 `apache/openmeetings` no es una excepción: es otra cosa

`50.909 B` sin `END OF TERMS AND CONDITIONS` en posición canónica: el fichero agrega **la licencia del
proyecto MÁS las concesiones de dependencias empotradas**. **Misma clase que
`OS4ED/openSIS-Classic` (20+ concesiones vendorizadas) que este estante ya documentaba.** ⇒ **Un fichero
de licencia de `>40 KB` no se cuenta: se lee.**

### 🥇🥇 Suministro permisivo NUEVO en el sustrato, y es el que faltaba

| Repo | Licencia | `sha256₁₂` | Sustancia (clon) | Por qué importa |
|---|---|---|---|---|
| [`iblai/sis`](https://github.com/iblai/sis) | **MIT** `1.089 B` | `969b7073d1c4` | `326` ficheros, `4,9 MB`, commit `2026-12-09` | **sistema de registro académico re-licenciable** |
| [`iblai/ontology`](https://github.com/iblai/ontology) | **MIT** `1.070 B` | `13029f084e13` | `301` ficheros, `9,4 MB`, commit `2026-11-27` | **capa de datos unificada sobre SIS/LMS existentes** |

🔴 **Reserva publicada con la fila:** *self-hostable* es afirmación **del fabricante**, y esta sesión
**no puede medir estrellas ni forks** (`gh api` → `HTTP 403`, fuera de ámbito). **Se publica lo leído en
bytes; NO se publica adopción.** **Trátense como código vivo de un fabricante, no como ecosistema.**

## Pase 94 (`p1132`, 2026-12-21) — 🥇🥇🥇 `1.416` DEJA DE SER PROPIEDAD DE ESTE ESTANTE: `12` DE `12` CONCESIONES `Apache-2.0` AJENAS AL DOMINIO EDUCATIVO COLAPSAN EN EL MISMO NÚMERO

🔵 Sobre `compose/predicciones_p1132.md` (`9.597 B`, `sha256₁₂ ce70a8779229`, `2026-12-21T19:36:54Z`).
Instrumento: `compose/code/p1132-apache-segunda-poblacion/` — **`v1` FALLIDO y CONSERVADO**.

### 🎯 `G1131-7` CERRADA — la nominación `3` del `p1131` pedía una SEGUNDA POBLACIÓN, y la da entera

Elección declarada **antes** de medir: **`12` proyectos de INFRAESTRUCTURA bajo `Apache-2.0`, de `12`
propietarios distintos, ninguno educativo y ninguno tomado de las tablas de esta KB.** Si `1.416` fuese
una propiedad de este estante, no tenían por qué colapsar.

| Repo | Rama | Bytes | `sha256₁₂` | Palabras norm. |
|---|---|---|---|---|
| [`kubernetes/kubernetes`](https://github.com/kubernetes/kubernetes) | `master` | `11.358` | `cfc7749b96f6` | **`1.416`** |
| [`apache/kafka`](https://github.com/apache/kafka) | `trunk` | `11.358` | `cfc7749b96f6` | **`1.416`** |
| [`envoyproxy/envoy`](https://github.com/envoyproxy/envoy) | `main` | `11.358` | `cfc7749b96f6` | **`1.416`** |
| [`prometheus/prometheus`](https://github.com/prometheus/prometheus) | `main` | `11.357` | `c71d239df917` | **`1.416`** |
| [`vllm-project/vllm`](https://github.com/vllm-project/vllm) | `main` | `11.357` | `c71d239df917` | **`1.416`** |
| [`etcd-io/etcd`](https://github.com/etcd-io/etcd) | `main` | `11.347` | `43ca1b4bbf46` | **`1.416`** |
| [`huggingface/transformers`](https://github.com/huggingface/transformers) | `main` | `11.418` | `77fd4710def9` | **`1.416`** |
| [`apache/airflow`](https://github.com/apache/airflow) | `main` | `11.752` | `cb0d37346e79` | **`1.416`** |
| [`containerd/containerd`](https://github.com/containerd/containerd) | `main` | `10.765` | `4bbe3b885e8c` | **`1.416`** |
| [`moby/moby`](https://github.com/moby/moby) | `master` | `10.765` | `7c87873291f2` | **`1.416`** |
| [`tensorflow/tensorflow`](https://github.com/tensorflow/tensorflow) | `master` | `13.575` | `71c6915d0426` | **`1.416`** |
| [`apache/spark`](https://github.com/apache/spark) | `master` | `13.788` | `cc84449419d4` | **`1.416`** |

⇒ 📌 **`94-L2`: `1.416` es propiedad del TEXTO de `Apache-2.0`, no de este estante.** **`12/12`**, bytes
crudos de **`10.765` a `13.788`** (**`1,28×` de dispersión**), `12` dueños, `4` ramas por defecto
distintas (`main`, `master`, `trunk`) y **ninguna** relación con educación.

### 🥇 Tres corroboraciones de segundo orden que la tabla regala sin pedirlas

1. 🟢 **Los DOS *hashes* canónicos que el `p1130` midió en el estante educativo REAPARECEN fuera de él.**
   `cfc7749b96f6` (`11.358 B`) era `oppia/oppia`; aquí es `kubernetes`, `kafka` y `envoy`.
   `c71d239df917` (`11.357 B`) era `cxbxmxcx/Nexus`; aquí es `prometheus` y `vllm`.
   ⇒ **Las dos ediciones canónicas de `Apache-2.0` son globales. `91-L2` y `92-L5` medían el mundo, no la muestra.**
2. 🟢 **`containerd` y `moby` comparten TAMAÑO (`10.765 B`) y difieren en `sha256`** (`4bbe3b885e8c`
   frente a `7c87873291f2`) **y aun así dan el mismo `1.416`** ⇒ **quinta prueba de que la línea del
   titular es toda la diferencia** (`62-L6`, corregido por `93-L1`).
3. 🔴 **El byte NO es el discriminador y esta tabla lo prueba sola:** `10.765` y `13.788` son el mismo
   texto operativo. **Clasificar concesiones por tamaño de fichero es clasificar por tipografía.**

### 🔴🔴 `94-L6` — Y EL NÚMERO SALIÓ MAL LA PRIMERA VEZ: `1.583`, POR UN ANCLA DE RANGO QUE SE REABRE

La primera corrida dio **`1.583` en `8` de `12`**, no `1.416`. **No era el mundo: era mi recorte.**
El paso `4` de `P823` dice recortar de `Apache License` a `END OF TERMS AND CONDITIONS`, y yo lo
implementé con `sed -n '/Apache License/,/END OF TERMS AND CONDITIONS/p'`.
🔴 **Defecto: el APÉNDICE *«How to apply the Apache License to your work»* contiene OTRA VEZ la cadena
`Apache License`, así que `sed` ABRE UN SEGUNDO RANGO que ya no encuentra cierre e imprime el apéndice
entero.** Coste medido del defecto: **`+167` palabras**, exactamente las del apéndice que el paso `4`
pretendía excluir.
🟢 **Corrección (`norm_v2.sh`): `awk '/Apache License/{on=1} on{print} /END OF TERMS AND CONDITIONS/{exit}'`**
— bandera que se apaga PARA SIEMPRE en el primer cierre. **`12/12` a `1.416` acto seguido.**
⇒ 📌 **Tercera instancia de la MISMA familia de defecto en tres pases consecutivos: `62-L6` (palabra
«copyright» suelta), `93-L1` (la misma, mordiendo la concesión de §2) y ahora `94-L6` (un rango que se
reabre). 🔴 La familia es «UN ANCLA QUE CASA MÁS DE LO QUE PRETENDE», y esta casa ya la ha pagado tres
veces: merece ser lo PRIMERO que se audite en cualquier instrumento de texto, no lo último.**

### 🟡 `94-P3`, el veredicto del sobre — acierto de dirección y **segundo** fallo consecutivo por LO BAJO

Predije **`8` de `10`** (intervalo `7`–`10`) y **desviados por tipografía**. Medido: **`12` de `12`**,
`100 %` frente al `80 %` predicho, **sin un solo desviado**.
🔴 **Y la parte que importa no es el acierto, es el patrón del error: el `p1131` ya falló en la MISMA
dirección** (`93-P4` predijo `6`–`7` de `10` y midió `13` de `15`). ⇒ 📌 **`94-L7`: esta KB subestima la
fuerza de la constante DOS pases seguidos y siempre hacia abajo. Un sesgo de predicción con dirección
estable no es mala suerte: es un prior mal calibrado, y queda registrado para que el `p1133` lo corrija
al alza en vez de volver a descubrirlo.**

## Pase 95 (`p1133`, 2026-12-21) — 🥇🥇🥇 `1.416` NO ES UNA PROPIEDAD DEL TEXTO `Apache-2.0`: ES DEL PAR (TEXTO, PARTICIÓN). LA MISMA LICENCIA DA `1.413` Ó `1.416` SEGÚN DÓNDE DECIDAS QUE ACABA UNA PALABRA

🔵 Sobre `compose/predicciones_p1133.md` (`9.085 B`, `sha256₁₂ 257951d5b4bf`, `2026-12-21T20:36:02Z`).

🥇🥇🥇 **EL HALLAZGO, Y LO DESTAPA LA PUERTA DE CONTROL, NO LOS DATOS NUEVOS.** La nominación `4` del
`p1132` ordenó correr todo instrumento de texto contra un caso de resultado conocido **antes** de creérselo.
Se hizo: control positivo `apache/kafka`, resultado esperado **`1.416`**. **Devolvió `1.413`.**
**Mismo fichero (`11.358 B`), mismo recorte, misma licencia.** La única variable es **dónde acaba una
palabra**:

| Partición | Regla | `apache/kafka` `LICENSE` |
|---|---|---|
| Espacio en blanco | `tr -s '[:space:]' '\n'` — una palabra es lo que hay entre dos espacios | **`1.413`** |
| Puntuación (la del `p1132`) | `tr -c 'A-Za-z0-9' ' '` — la puntuación también separa | **`1.416`** |

🥇 **Y la diferencia se descompone EXACTA, que es lo que la convierte en hallazgo y no en discrepancia:**
**`1.413` `+ 17` `− 14` `= 1.416`.** Las `17` piezas extra salen de `Contribution(s)` (`×3`),
`royalty-free,` `non-exclusive,` `no-charge,` (`×2` cada una), `third-party`, `cross-claim`, `and/or`,
`NON-INFRINGEMENT,` y de **`http://www.apache.org/licenses/`, que la puntuación parte en `5` piezas**.
Los `14` que caen son los que se quedan sin letra: los ordinales `1.`–`9.`, el año `2004`, `2.0,` y `(50%)`.

⇒ 📌 **`95-L1`: dos normalizadores que difieren un `0,2 %` NO están de acuerdo — están CANCELÁNDOSE.
`+17` y `−14` son un desacuerdo del `2,2 %` sobre qué es una palabra, y la casi-coincidencia del total lo
ESCONDE. Una constante publicada sin su partición invita al lector a aceptar `1.413` como «redondeo», y no
lo es.** 🔴 **Corolario que muerde hacia atrás: `93-L1` y `94-L?` cerraron la discusión de `1.416`
declarando el RECORTE; el recorte era necesario y NO suficiente.**

🥇🥇 **SEGUNDO DEFECTO DE LA MISMA FAMILIA, AISLADO EN UNA SOLA VARIABLE (`#496`).** Un filtro laxo de la
línea de copyright (`^[[:space:]]*copyright`, sin exigir marcador detrás) borra **`19` palabras** y las
que borra son **del propio texto de la concesión**, porque el párrafo las deja al principio de línea:
`copyright license to reproduce, prepare Derivative Works of,` (**la concesión de §2**) y
`copyright notice that is included in or attached to the work` (**la atribución de §4**).
**`1.416` → `1.397`, en `kafka` y en `Jasig/SSP` por igual.** ⇒ 📌 **Es `93-L1` otra vez —borrar §2— por
una CAUSA DISTINTA: allí un ancla de rango, aquí un filtro de línea. El defecto no estaba en el ancla:
estaba en suponer que una línea que empieza por «copyright» es una línea DE copyright.**

### El sustrato nuevo del pase — `2` anclas, ambas verificadas por `git ls-remote` + `raw` `200`

| Repo | Concesión | Bytes / palabras | Vida | Por qué está en un fichero de FUNDAMENTOS |
|---|---|---|---|---|
| https://github.com/Jasig/SSP | **Apache-2.0** | `11.359 B` / **`1.416`** (partición de puntuación) | `head 711244dc0d6d`, rama `master` | 🟢 **TERCERA población independiente de `1.416` y la PRIMERA del dominio educativo.** El `p1132` la probó en `12` repos de infraestructura ajenos al dominio; ésta es educación. 🔵 Difiere de `kafka` en **`1 B`: un espacio final en la línea `1`** |
| https://github.com/Submitty/Lichen | **BSD 3-Clause** | `1.500 B` / `219` (espacio) | `head ceb38bea2e68`, rama `main` | 🟢 Primera `BSD-3` del estante educativo. 🔴 **`219` palabras NO es constante todavía: descansa en UN fichero** — misma reserva que `G1131-4` puso sobre `CC BY-SA 4.0` |

### 🥇🥇 `GPL-3.0` NO ES UN TEXTO: SON AL MENOS DOS, Y DIFIEREN `6 B` (`#499`)

Esta KB publica `ucfopen/UDOIT` y `microsoft/o365-moodle` como **byte-idénticas** (`35.147 B`,
`sha256₁₂ 8ceb4b9ee5ad`) y lo usó como **control** del método de lectura. **`jplag/JPlag` sirve `35.141 B`,
`sha256₁₂ 589ed823e9a8`.** El `diff` da **tres líneas**, todas en el apéndice de aplicación:

```
<     {one line to give the program's name and a brief idea of what it does.}
>     <one line to give the program's name and a brief idea of what it does.>
<     {project}  Copyright (C) {year}  {fullname}
>     <program>  Copyright (C) <year>  <name of author>
```

**Llaves `{}` frente a ángulos `<>`**: la primera es la plantilla que emite el selector de licencias de
GitHub; la segunda es la de la FSF. ⇒ 📌 **`95-L3`: «byte-idéntico» es propiedad del EMISOR de la
plantilla, no de la licencia. Dos ficheros `GPL-3.0` igualmente canónicos dan `5.644` y `5.642` palabras,
así que una «constante `GPL-3.0`» tiene al menos DOS valores legítimos.**
🔴 **Y el control que esta KB daba por bueno sólo probaba que `UDOIT` y `o365-moodle` salieron del MISMO
emisor — no que el método de lectura discrimine.**

🥇 **Tercer corolario, y es el que impide arreglar esto con una tabla de conversión (`#500`): EL SIGNO DEL
EFECTO DE PARTICIÓN CAMBIA CON LA LICENCIA.** En `Apache-2.0` la puntuación da **MÁS** (`1.413` → `1.416`,
`+3`); en `GPL-3.0` da **MENOS** (`5.644` → `5.641`, `−3`), porque la `GPL` está llena de ordinales sin
letra que la partición descarta. ⇒ **No existe desplazamiento fijo entre los dos normalizadores: hay que
declarar cuál se usó, siempre.** **NACE LA OBLIGACIÓN `76`: toda cifra de palabras de una concesión
publica su PARTICIÓN junto al número.**

## Pase 96 (`p1134`, 2026-12-21) — 🥇🥇🥇 LA CONSTANTE DE `Apache-2.0` TIENE UNA TERCERA COORDENADA, Y EL ÚNICO ANCLA APACHE EDUCATIVA DEL ESTANTE LLEVA CINCO AÑOS Y MEDIO MUERTA

### 🟢 `G1133-5` cerrado — actividad medida por CLON, no por API (el canal que `G1131-3` daba por cerrado)

**Operador: `git clone --depth 1` + `git log -1 --format='%H | %ad' --date=iso`.** Ningún `gh api` sobre
`/repos/{owner}/{repo}`, que sigue dando `403` fuera de ámbito.

| Repo | Concesión | Último *commit* | Antigüedad | Ficheros en raíz | Veredicto comercial |
|---|---|---|---|---|---|
| `https://github.com/Jasig/SSP` | **Apache-2.0** (`LICENSE`, `11.359 B`) | **`2021-07-26`** (`711244d`) | 🔴 **`5` a `5` m** | `10` (`pom.xml`, `src`, `doc`, `scripts`) | 🔴 **NO reutilizable como base viva.** Maven/Java sin mantenimiento desde la rama `rel-2-9` |
| `https://github.com/Submitty/Lichen` | **BSD-3-Clause**, 🔴 titular **VACÍO** (`Copyright (c) 2018, `) | **`2026-04-14`** (`ceb38be`) | 🟢 **`8` m** | `11` (`hasher`, `tokenizer`, `compare_hashes`, `tests`) | 🟢 **SÍ reutilizable** — detección de plagio componible; ⚠️ **la atribución no tiene destinatario** |

🔴 **`96-P4` FALLA Y SE DICE: el sobre predijo «anterior a `2021-01-01`» y el commit es de julio de `2021`.**
**Error de `7` meses, en dirección PESIMISTA.** 🟢 **La conclusión de negocio no cambia —sigue muerta— pero
el número publicado es el medido, no el predicho.**

### 🥇🥇🥇 `96-L2` — `1.416` no es del par (texto, partición): es del TRIPLE (texto, partición, predicado de aceptación)

**El fichero es el MISMO.** `A1` de `compose/code/p1134-anclas/puerta.sh` lo prueba: `cmp -s` entre el
`LICENSE` que este pase CLONÓ y el `compose/code/p1133-constante-normalizador/L_jasig_ssp.txt` que el
`p1133` trajo por `raw` ⇒ **idénticos, `11.359 B`.** **Dos canales distintos, cero bytes de diferencia.**

| Medición sobre esos mismos bytes | Partición | Predicado de *token* | Cifra |
|---|---|---|---|
| Normalizada (sin copyright, sin *all rights reserved*, sin apéndice) | espacio | cualquiera | **`1.413`** 🟢 `A2` verde |
| Normalizada, igual | puntuación | **exige ≥1 LETRA** (`grep -cE '[A-Za-z]'`, el del `p1133`) | **`1.416`** |
| Normalizada, igual | puntuación | **acepta *tokens* sólo numéricos** (`grep -c .`, el de este pase) | 🔴 **`1.431`** — `A3` ROJO |
| CRUDA (con apéndice) | espacio | cualquiera | **`1.581`** |
| CRUDA (con apéndice) | puntuación | cualquiera | **`1.608`** |

**Los `15` de diferencia son exactamente los *tokens* puramente numéricos** (años `2004`, numerales de
sección). ⇒ 📌 **Una cifra de palabras sin su predicado de aceptación no identifica nada, igual que sin su
partición. `95-L1` queda EXTENDIDA, no contradicha.**

🟢 **`A4` verde y es un dato aparte:** la sensibilidad a la partición **se concentra en el apéndice**.
Sobre el texto normalizado el salto espacio→puntuación es de **`18`**; sobre el crudo es de **`27`**.
⇒ **El apéndice «How to apply» amplifica `1,5×` la discrepancia entre particiones**, de modo que **las
cifras publicadas sobre texto CRUDO son las menos comparables entre sí**.

### `96-PW` — el estante no crece, y se dice con el censo delante

🔴 **`0` repositorios permisivos nuevos con ≥`100`★.** Censo por `gh api search/repositories`
(`q='AI tutor education stars:>=100'`): **`13` repositorios, los `13` ya en esta KB** (de `2` a `453`
apariciones por *slug* completo). **El sobre pre-registró `2` y declaró que fallaría por defecto; falló
por EXCESO.** **Decimotercera medición de la pierna de agentes con `0` nuevos.**

### El sustrato nuevo del pase — `2` anclas, ambas verificadas por clon Y por `git ls-remote`

🟢 `Submitty/Lichen` **VIVO** · 🟢 `Jasig/SSP` **VIVO como repositorio, MUERTO como proyecto** (la
distinción importa: `ls-remote` mide que el *ref* existe, **no** que alguien lo toque) ·
🔴 control inventado `gmilano/repo-inventado-control-96` **MUERTO** ⇒ el instrumento discrimina.

## Pase 97 (`p1135`, 2026-12-21) — 🥇🥇🥇 `GPL-3.0` RECIBE SU PRIMERA CONSTANTE EN ESTA CASA, Y EL CANAL DE BYTES QUEDA DESCALIFICADO COMO JUEZ DE IDENTIDAD DE TEXTO

El `p1133` dejó escrito que «`GPL-3.0` no es un texto sino al menos DOS, y el control de byte idéntico sólo
probaba que dos ficheros salieron del mismo emisor». **Este pase lo adjudica con dos ficheros servidos de
proyectos fundacionales del estante educativo, y el veredicto corrige a los dos lados.**

| Fichero servido | Bytes | Familia | Palabras norm. (LETRA) | Predicado NUMÉRICO | Δ |
|---|---|---|---|---|---|
| `moodle/moodle` · `main/COPYING.txt` | **`35.147`** | GPL-3.0 | **`5.641`** | `5.700` | `59` |
| `changeweb/Unifiedtransform` · `master/LICENSE` | **`35.148`** | GPL-3.0 | **`5.641`** | `5.700` | `59` |
| `openedx/edx-platform` · `master/LICENSE` | `35.136` | **AGPL-3.0** | **`5.618`** | `5.679` | `61` |

🥇 **`97-L6`: DOS ficheros `GPL-3.0` separados por UN byte dan la MISMA palabra en las cinco coordenadas.**
⇒ **El byte que los separa no es una palabra** (espaciado o salto final). 🔴 **Luego el canal de bytes
DISCRIMINA DE MÁS: dice «dos textos» donde hay uno.** 🟢 **Y la constante de palabras sí separa lo que hay
que separar: `AGPL-3.0` da `5.618` frente a `5.641`, de modo que distingue las dos familias que más se
confunden en una propuesta** — `edx-platform` es **AGPL**, no GPL, y la diferencia tiene consecuencia de red
para un cliente.

⇒ 📌 **Junto con `97-L1` (ver `agents/trending.md`) queda el cuadro completo de los TRES canales de
identidad de una licencia, y cada uno falla de una manera distinta:**

| Canal | Sobre los `4` ficheros `Apache-2.0` de hoy dice | Defecto |
|---|---|---|
| **Bytes** | `4` textos (`9.110` · `10.227` · `11.357` · `11.358`) | 🔴 **DE MÁS**: `11.357` y `11.358` son el mismo texto |
| **Etiqueta SPDX de GitHub** | `1` texto (los cuatro, `Apache-2.0`) | 🔴 **DE MENOS**: uno tiene las cláusulas operativas reescritas |
| **Constante de palabras** | `2` valores (`1.416` × `3`, `1.404` × `1`) | 🟡 **COLISIONA**: dos de los tres `1.416` no son el mismo texto |

🔵 **Regla práctica que sale de aquí y se puede dar a un equipo de entrega:** **las palabras normalizadas
detectan TRUNCAMIENTO con fiabilidad** (`online-mooc`, `1.404`, al que le faltan el apéndice y los
marcadores `a`/`b`/`c`/`d`) **y NO detectan MANIPULACIÓN** (`feifei-companion`, `1.416`, con la definición
de obra derivada recortada). **Para manipulación hace falta `diff` contra el texto canónico, y no hay
atajo numérico.**

### 🔵 Repos nuevos del censo CJK — ya verificados, aquí por su valor de base

| Repo | ★ | Licencia | Byte del `LICENSE` | Palabras | Por qué es base y no agente |
|---|---|---|---|---|---|
| [`Haleshot/Deep-ML`](https://github.com/Haleshot/Deep-ML) | `104` | **MIT** | `1.065` | `165` | Plataforma de retos: aporta el BANCO DE EJERCICIOS, no el tutor |
| [`philippwulff/TUM_RCI`](https://github.com/philippwulff/TUM_RCI) | `149` | **Apache-2.0** | `11.357` | `1.416` | Corpus docente universitario reutilizable (robótica y cognición) |
| [`nnrg/opennero`](https://github.com/nnrg/opennero) | `207` | 🔴 **sin fichero de licencia** | `404` × `10` | — | Plataforma de juego para investigación y docencia en IA — **NO reutilizable** |

🔴 **`nnrg/opennero` se publica con el veredicto pegado, no como hallazgo aprovechable:** `git ls-remote`
dice **VIVO**, pero `curl -sf` sobre `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `LICENCE` y `COPYING` en
`main` y en `master` da **`404` en los diez** y `search/repositories` dice `NOASSERTION`. ⇒ **Sin concesión
expresa no hay permiso: no entra en ninguna receta.** 🟢 **Y el `NOASSERTION` aquí SÍ coincide con la
ausencia real, lo que NO contradice a `62-L4` de `technology` («`NOASSERTION` es señal de ábrelo»): se
abrió, y esta vez no había nada dentro.**

### 🟢 La constante MIT, reproducida en tres ficheros que esta casa nunca había visto

| Fichero | Bytes | LETRA | NUMÉRICO | Δ |
|---|---|---|---|---|
| `nicejade/gpt-wordbook` | `1.076` | **`165`** | `165` | **`0`** |
| `Haleshot/Deep-ML` | `1.065` | **`165`** | `165` | **`0`** |
| `liangdabiao/AI-generated-English-podcast-videos` | `1.061` | **`165`** | `165` | **`0`** |

🥇 **`97-L7` — Y ESTO ACOTA `96-L2`, QUE ERA LA LEY CENTRAL DEL PASE ANTERIOR.** El `96-L2` dijo que una
cifra de palabras necesita TRES coordenadas, la tercera siendo el *predicado de aceptación*
(exige-letra vs acepta-numérico). 🔴 **Sobre MIT ese predicado vale CERO: `165 == 165` en los tres
ficheros, porque el texto MIT no contiene ni un solo *token* puramente numérico tras normalizar.** Y sobre
las demás familias sí pesa, con magnitudes muy distintas: **`Apache-2.0` `15`–`19`, `GPL-3.0` `59`,
`AGPL-3.0` `61`.** ⇒ 📌 **La tercera coordenada no es una propiedad del MÉTODO de contar: es una propiedad
de la FAMILIA contada. `96-L2` se sostiene pero deja de ser universal — en MIT se puede omitir sin
consecuencia, y en GPL omitirla cuesta `59` palabras.**
🟢 **Los tres bytes difieren (`1.061` · `1.065` · `1.076`, `15` B de variación de titular) y las palabras
NO** ⇒ **tercera confirmación independiente de que el normalizador de la casa neutraliza el titular, que es
justo para lo que se escribió.**

## Pase 98 (`p1136`, 2026-12-21) — 🥇🥇 EL ESTANTE SE RE-MIDE CONTRA EL CANÓNICO DE LA ASF Y `156` DE `185` CONCESIONES `Apache-2.0` REPRODUCEN AL BYTE

**Primer censo de esta casa que compara el texto SERVIDO contra el texto EMISOR**, y no una concesión
contra otra concesión. Canónico traído de `www.apache.org/licenses/LICENSE-2.0.txt` (`11.358` B,
`sha256₁₂ cfc7749b96f6`). **Instrumento: `compose/code/p1136-apache/`.**

🟢 **La noticia buena, y es la mayoritaria: `84,3 %` del estante `Apache-2.0` sirve el texto canónico
EXACTO bajo el normalizador corregido.** Ningún pase anterior lo había comprobado contra el emisor: se
comprobaba que dos concesiones de la KB coincidieran entre sí, que es una propiedad mucho más débil.

### 🔴 Los `29` que NO reproducen, desglosados — y la mitad no es «reescritura» sino OTRA COSA

| Clase | Ficheros | Qué es realmente |
|---|---|---|
| Cuerpo operativo `Apache-2.0` MODIFICADO | **`18`** | texto Apache con cambios dentro de `TERMS AND CONDITIONS` |
| Sin sección `TERMS AND CONDITIONS` | **`9`** | `3` × MIT, `1` × MPL-2.0, `1` × CC-BY-4.0, `4` × Apache **por referencia** |
| `GPL-3.0` capturada por el extractor | **`1`** | `MuriloCalegari/Ifes-Academico`, `4.622` palabras |
| Difiere sólo FUERA del cuerpo operativo | **`1`** | `thm-mni-ii/feedbacksystem` |

🔴 **`98-L3` — `TERMS AND CONDITIONS` NO ES UN ENCABEZADO DE `Apache-2.0`: la `GPL-3.0` lo lleva igual.**
Un detector de Apache basado en esa sección informa de un fichero GPL como «Apache modificado», que es el
error en la dirección COMERCIALMENTE PELIGROSA. **Se añade a la familia de `98-L1`: ni el identificador,
ni el encabezado de sección, ni el recuento de palabras son el texto.**

### 🥇 Tres desviaciones grandes, y las tres tienen causa conocida y distinta

| *Slug* | Palabras operativas | Δ vs canónico (`1.406`) | Causa MEDIDA |
|---|---|---|---|
| [sakaiproject/sakai](https://github.com/sakaiproject/sakai) | `1.472` | **`+66`** | 🟢 **es `ECL-2.0`**: el párrafo que limita la concesión de patente a las contribuciones de personal de una institución. **Reproducido DESDE LOS BYTES**, no copiado de la ficha |
| [OpenOLAT/OpenOLAT](https://github.com/OpenOLAT/OpenOLAT) | `1.505` | **`+99`** | 🟢 los dos párrafos *«Additional license statement»* de procedencia, ya publicados por el `p905` y el `p941`; **tercera reproducción independiente** |
| [clouatre-labs/math-mcp-learning-server](https://github.com/clouatre-labs/math-mcp-learning-server) | `1.257` | 🔴 **`−149`** | **texto ABREVIADO**: los `9` encabezados de sección están TODOS presentes, de modo que falta prosa DENTRO de las secciones. Un control por encabezados lo habría dado por completo |

🔴 **El caso `math-mcp-learning-server` es el que más enseña del estante: `9/9` encabezados presentes y
`149` palabras menos.** ⇒ **Un control de completitud por ÍNDICE no es un control de completitud.**

### 🔵 La forma POR REFERENCIA no es un defecto, y este pase casi la cuenta como tal

`4` ficheros no llevan el articulado porque **apuntan** a él. Esta KB ya los tenía bien fichados y con la
reserva puesta; **mi clasificador los marcó en rojo por carecer de §2/§3/§4 y la revisión manual los
devolvió a verde.**

| *Slug* | Bytes | Palabras | Cómo concede |
|---|---|---|---|
| [zavora-ai/mcp-education](https://github.com/zavora-ai/mcp-education) | `738` | `85` | 🔴 **cabecera COMPLETA de «Apache License / Version 2.0» y `85` de `1.413` palabras** — un detector por cabecera lo lee como texto íntegro |
| [numbas/numbas-lti-provider](https://github.com/numbas/numbas-lti-provider) | `560` | `78` | aviso por referencia, titular *Newcastle University* |
| [smart-on-fhir/client-js](https://github.com/smart-on-fhir/client-js) | `571` | `78` | por referencia a URL externa, titular *Boston Children's Hospital* |
| [NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) | `654` | `91` | `SPDX-License-Identifier` autodeclarado + referencia |

🔴 **`zavora-ai/mcp-education` es el peor caso posible para un instrumento automático: el título dice
«Apache License Version 2.0» y debajo no hay articulado.** **Falla PERMISIVO**, igual que el cuerpo de
rechazo *truthy* que `technology` 62 midió y que el `curl -sI` de `travel` 80.

### ⚠️ `G1136-2` — LOS `9` NO OBTENIDOS, DECLARADOS EN VEZ DE CALLADOS

`EsupPortail/esup-siscol`, `adlnet/SCORM-to-xAPI-Wrapper`, `contentauth/c2pa-rs`,
`ibm-skills-network/mark`, `kunaltyagi9/University-Management-System`, `mitodl/keycloak-scim`,
`moodlehq/moodleapp`, `openedx/XBlock`, `openedx/xblock-sdk`. **La escalera probó `main` y `master` ×
`LICENSE`, `LICENSE.txt`, `LICENSE-2.0.txt`, `COPYING`, `LICENSE.md`.** 🔴 **No se afirma que no tengan
licencia: se afirma que NO ESTÁ COMPROBADA por esta escalera** — `openedx/XBlock` y `moodlehq/moodleapp`
son anclas del estante y casi con certeza la sirven en otra ruta o rama. **Coste de cerrarlo: una rama más
en la escalera.**

## 🔴 `G1136-2` CERRADO EN EL `p1137`: LOS «`9` NO OBTENIDOS» ERAN TRES PROBLEMAS DISTINTOS, Y AÑADIR RAMAS A LA ESCALERA NO RESOLVIÓ NINGUNO

La nominación `3` del `p1136` mandaba ampliar la escalera con ramas (`develop`, `v2`, `release`) y rutas
(`docs/`, `LICENSES/`). **Se amplió a `5` ramas × `13` rutas = `65` sondas por repositorio, canal
`raw.githubusercontent.com` con `curl -sS -f`.** 🔴 **Resultado: `2` de `9`. La ampliación por RAMA pagó
exactamente cero.** Lo que resolvió el caso fue cambiar de instrumento: **`git clone --depth 1` + listar la
raíz**, que es el que `technology` 62 ya había demostrado y que esta KB tenía escrito sin usar aquí.

| Repositorio | Veredicto del `p1137` | Concesión | Bytes · `sha256₁₂` · NS |
|---|---|---|---|
| [contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs) | 🟢 **OBTENIDA** por escalera | `main/LICENSE-APACHE` | `11.335` · `86bdd5dafab7` · `1.413` |
| [moodlehq/moodleapp](https://github.com/moodlehq/moodleapp) | 🟢 **OBTENIDA** por escalera | `main/COPYING.txt` | `11.358` · **`cfc7749b96f6`** · `1.413` |
| [openedx/XBlock](https://github.com/openedx/XBlock) | 🟢 **OBTENIDA por CLON** | `master/LICENSE.TXT` | `11.358` · **`cfc7749b96f6`** · `1.413` |
| [openedx/xblock-sdk](https://github.com/openedx/xblock-sdk) | 🟢 **OBTENIDA por CLON** | `master/LICENSE.TXT` | `11.358` · **`cfc7749b96f6`** · `1.413` |
| [EsupPortail/esup-siscol](https://github.com/EsupPortail/esup-siscol) | 🟢 **OBTENIDA por CLON** | `main/LICENCE` | `11.359` · `0853f9c9bc54` · `1.413` |
| [adlnet/SCORM-to-xAPI-Wrapper](https://github.com/adlnet/SCORM-to-xAPI-Wrapper) | 🔴 **SIN FICHERO DE LICENCIA EN RAÍZ** (clon verificado) | — | — |
| [kunaltyagi9/University-Management-System](https://github.com/kunaltyagi9/University-Management-System) | 🔴 **SIN FICHERO DE LICENCIA EN RAÍZ** (clon verificado) | — | — |
| `ibm-skills-network/mark` | 🔴 **REPOSITORIO MUERTO** | — | — |
| `mitodl/keycloak-scim` | 🔴 **REPOSITORIO MUERTO** | — | — |

### 📌 `99-L3` — LAS TRES CAUSAS, Y SÓLO UNA ERA «LA ESCALERA ES CORTA»

1. 🔴 **`2` de `9` son REPOSITORIOS MUERTOS.** `ibm-skills-network/mark` y `mitodl/keycloak-scim` salen
   MUERTOS por **dos canales independientes que coinciden**: `search/repositories` con `repo:` devuelve
   `422` («*the listed users and repositories cannot be searched either because the resources do not
   exist or you do not have permission to view them*») y **`git ls-remote` falla**. 🟢 **Control negativo
   `gmilano/repo-inventado-control-99`: MUERTO ⇒ el instrumento discrimina.**
   ⇒ **Ninguna escalera los iba a obtener nunca. Se les estaba pidiendo un fichero a un repositorio que
   no existe, y el hueco los contaba como «falta de instrumento».**
2. 🔴 **`2` de `9` genuinamente NO TIENEN fichero de licencia en la raíz.** Comprobado por clon y listado,
   no por ausencia de respuesta. **El `p1136` acertó al negarse a afirmar que no tenían licencia; lo que
   no podía decir es que `2` efectivamente no la tienen donde se la busca.**
3. 🥇 **`3` de `9` los perdió la CAJA Y LA ORTOGRAFÍA DEL NOMBRE, no la rama.**
   - `openedx/XBlock` y `openedx/xblock-sdk` la sirven en **`LICENSE.TXT`, con la extensión en
     MAYÚSCULAS**. La escalera probaba `LICENSE.txt`. **`raw.githubusercontent.com` distingue
     mayúsculas de minúsculas ⇒ `404`.**
   - `EsupPortail/esup-siscol` la sirve en **`LICENCE`, grafía británica.**

⇒ 📌 **`99-L3`: una escalera de sondas es una lista de CONJETURAS SOBRE EL NOMBRE, y su punto ciego no son
las ramas que le faltan sino las variantes ortográficas y de caja que nadie enumeró. Un `clone --depth 1`
seguido de `ls` no conjetura: pregunta al árbol qué hay.** 🔴 **Mina `#522`: `5 × 13 = 65` sondas por
repositorio suena a exhaustivo y es menos discriminante que UN clon. El tamaño de la escalera mide el
esfuerzo del probador, no la cobertura del espacio de nombres.**

### 🟢 Lo que esto le devuelve al estante, en términos de entrega

**`openedx/XBlock` concede `Apache-2.0` con el texto canónico BYTE A BYTE** (`sha256₁₂ cfc7749b96f6`,
idéntico al servido por `apache.org`). 🥇 **Es el hallazgo comercialmente útil del pase:** `XBlock` es la
capa de componentes de Open edX, cuya plataforma es `AGPL-3.0`, y el estante llevaba desde el `p1136`
diciendo que su concesión «*casi con certeza existe pero NO está comprobada*». **Ahora está comprobada, y
es permisiva.** ⇒ **Un estudio puede construir y distribuir `XBlock`s propios sin heredar el copyleft de la
plataforma que los ejecuta** — que es exactamente la frontera que `compose/patterns.md` `P497` dibuja.
🔵 **`moodlehq/moodleapp` igual: `Apache-2.0` canónico, frente al `GPL-3.0` del núcleo de Moodle.**
📌 **En los dos casos la pieza PERIFÉRICA es más permisiva que el núcleo, y es la pieza que un encargo
toca.**

## Pase 100 (`p1138`, 2026-12-22) — 🥇🥇🥇 EL ESTANTE SE RE-MIDE CONTRA **DOS** EMISORES Y LOS `5` ANCLAS SOBREVIVEN EN SUSTANCIA, PERO NINGUNA DE LAS `4` FAMILIAS TIENE UN ÚNICO TEXTO CANÓNICO

🔵 Sobre: `compose/predicciones_p1138.md` (`9.197 B`, `sha256₁₂ 7c4956932143`).
🟢 Puerta: `compose/code/p1138-transcripcion/test_n3.py`, **escrita y EJECUTADA, `10/10` VERDE**.
Datos crudos y *fixtures*: `compose/code/p1138-transcripcion/`.

### 🥇 Las `4` constantes de esta casa, re-medidas hoy contra `spdx/license-list-data`

| Familia | Bytes del canónico SPDX | `sha256₁₂` | `NS` (`N1`, normalizador de la casa) | ¿Coincide con lo que publica esta KB? |
|---|---|---|---|---|
| `MIT` | `1.078` | `b05785f9f18e` | **`164`** | 🟢 sí |
| `BSD-3-Clause` | `1.460` | `5a93d5831e12` | **`216`** | 🆕 primera vez medida |
| `Apache-2.0` | `10.280` | `074e6e32c86a` | **`1.413`** | 🟢 sí (y 🔴 **NO** `1.416`, ver errata en `agents/top.md`) |
| `GPL-3.0-only` | `34.674` | `fb981668c18a` | **`5.644`** | 🆕 primera vez medida |

🔴 **`100-P1` predijo `210` para `BSD-3-Clause` y son `216`. `100-P2` predijo `5.600` para `GPL-3.0` y son
`5.644`. Los dos FALLOS, declarados, y ninguno se redondea a posteriori.**

### 🥇🥇 El ancla `Apache-2.0` del estante tiene DOS emisores válidos, no uno

`https://www.apache.org/licenses/LICENSE-2.0.txt` (`11.358 B`, `cfc7749b96f6`) y el `text/Apache-2.0.txt`
de SPDX (`10.280 B`, `074e6e32c86a`) **difieren desde el byte `1` y tienen `0` diferencias de secuencia de
palabras bajo el normalizador de la casa.** 🟢 **Aserto `G2`/`G2b` de la puerta de este pase.**
⇒ **El estante gana un segundo emisor citable y `P843` pierde la pretensión de tener «el» emisor.**
Ver `100-L2` en `repos/trending.md`.

### 🔴 Los `5` anclas de este estante, re-adjudicados con `clone` (no con escalera de sondas)

**`3` de `5` son `sha256₁₂ cfc7749b96f6` exacto.** Los otros `2` —`contentauth/c2pa-rs` (`LICENSE-APACHE`,
`11.335 B`) y `EsupPortail/esup-siscol` (`LICENCE`, `11.359 B`)— **no casan ningún emisor por `sha256` y
pasan el escalón `4` con `0` diferencias contra los dos.** Tabla completa en `repos/trending.md`.
🥇 **Hallazgo que corrige la ficha del estante: `contentauth/c2pa-rs` es DOBLE LICENCIA
(`LICENSE-APACHE` + `LICENSE-MIT`, `NS` `1.413` y `164`), y esta KB lo publicaba como `Apache-2.0` a
secas. Una `spdx_id` única no puede representar una concesión doble.**

### 🔵 Lo que el estante NO gana este pase, y por qué se dice

🔴 **`0` repositorios FUNDACIONALES nuevos.** El censo de `BSD-3-Clause` (`52` concesiones) y el de
`GPL-3.0` (`147`) se levantaron **para medir el instrumento, no para fichar repos**: son poblaciones
elegidas por LICENCIA, no por calidad ni por encaje de estudio, y publicarlas como «fundacionales» sería
confundir una muestra con una recomendación. 🟢 **Los censos completos quedan en
`compose/code/p1138-transcripcion/fixtures/censo_{mit,bsd3,gpl3}.tsv` con *slug*, ★, fichero servido y
`NS`, para que el pase `101` no tenga que volver a descargarlos.**

### 🔴 `G1138-7` que se abre aquí: el umbral de `100`★ nunca se validó contra el estante

Los `3` censos de este pase usaron umbrales de `50`–`500`★ según el discriminante, **heredados del `p1137`
sin que ningún pase haya medido qué deja fuera.** `OCA/vertical-education` (`45`★, `AGPL-3.0`) es un
organismo real —la Odoo Community Association— y cae por debajo. **Remedio: contar cuántas de las filas
que este estante YA publica superarían hoy su propio umbral. Coste: cero, los ★ están en los `.tsv`.**


## Pase 101 (`p1139`, 2026-12-22) — 🥇🥇🥇 EL ESTANTE SE AUDITA CONTRA SU PROPIO ÁRBOL POR PRIMERA VEZ EN `101` PASES: `20/20` CONCUERDAN, Y EL DEFECTO ESTABA EN EL AUDITOR

🔵 Sobre `compose/predicciones_p1139.md` (**`10.034 B`**, `sha256₁₂ 3a7ff84d8e85`), sellado antes del
primer `clone`. **Los `20` *slugs* y la licencia que esta KB les afirma quedaron FIJADOS en el sobre
(§1) ANTES de medir el árbol.** Semilla declarada `1139` sobre `1252` pares ordenados.

**Operador, declarado entero porque el veredicto depende de él:**
`git clone --depth 1 --filter=blob:none --no-checkout` → `git ls-tree HEAD --name-only` (**raíz**, no
recursivo) → primer nombre de `16` candidatos (`LICENSE`, `LICENCE`, `COPYING`, `UNLICENSE`, …) o, en
segunda vuelta, cualquier entrada de raíz que empiece por `licen`/`copying` → `git cat-file -p` de **UN
solo blob** → clasificación por **bloque de título** (`clasificar.py`, normalizador `N3`).
🔴 **Ámbito declarado: RAÍZ del árbol en `HEAD`. Una concesión en subdirectorio, en `README` o en
metadatos NO entra en este canal — y el `101-L2` es exactamente lo que ese límite deja fuera.**

### 🟢 La tabla completa, las `20` filas, sin recortar

| # | *slug* | La ficha AFIRMA | El ÁRBOL dice | Fichero | Bytes | Veredicto |
|---|---|---|---|---|---|---|
| 1 | [`LibraryOfCongress/bagit-python`](https://github.com/LibraryOfCongress/bagit-python) | `NINGUNA` | `SIN-FICHERO` | `—` | raiz sin fichero de concesion | 🟢 **CONCUERDA** |
| 2 | [`openedx/codejail`](https://github.com/openedx/codejail) | `Apache-2.0` | `Apache-2.0` | `LICENSE.txt` | 10174B | 🟢 **CONCUERDA** |
| 3 | [`PierAlbertoPierini/ChildCareManagementSystem`](https://github.com/PierAlbertoPierini/ChildCareManagementSystem) | `MIT` | `MIT` | `LICENSE.md` | 1092B | 🟢 **CONCUERDA** |
| 4 | [`atulchhoda2019/generic-rules-engine`](https://github.com/atulchhoda2019/generic-rules-engine) | `MIT` | `MIT` | `LICENSE` | 1068B | 🟢 **CONCUERDA** |
| 5 | [`vanctran/ra11y`](https://github.com/vanctran/ra11y) | `Apache-2.0` | `Apache-2.0` | `LICENSE` | 11290B | 🟢 **CONCUERDA** |
| 6 | [`JUPASCal/JUPASCal.github.io`](https://github.com/JUPASCal/JUPASCal.github.io) | `MIT` | `MIT` | `LICENSE` | 1065B | 🟢 **CONCUERDA** |
| 7 | [`andbriha/ExamGuardian`](https://github.com/andbriha/ExamGuardian) | `MIT` | `MIT` | `LICENSE` | 1065B | 🟢 **CONCUERDA** |
| 8 | [`mbulat/plutus`](https://github.com/mbulat/plutus) | `MIT` | `MIT` | `LICENSE` | 1281B | 🟢 **CONCUERDA** |
| 9 | [`Miaotofu01/Study-Mate`](https://github.com/Miaotofu01/Study-Mate) | `MIT` | `MIT` | `LICENSE` | 1064B | 🟢 **CONCUERDA** |
| 10 | [`ankimcp/anki-mcp-server-addon`](https://github.com/ankimcp/anki-mcp-server-addon) | `AGPL-3.0` | `AGPL-3.0` | `LICENSE` | 227B | 🟢 **CONCUERDA** |
| 11 | [`synthetic-data-news/ai-decision-logging-spec`](https://github.com/synthetic-data-news/ai-decision-logging-spec) | `MIT` | `MIT` | `LICENSE` | 1069B | 🟢 **CONCUERDA** |
| 12 | [`Open-Attestation/open-attestation`](https://github.com/Open-Attestation/open-attestation) | `Apache-2.0` | `Apache-2.0` | `LICENSE` | 11370B | 🟢 **CONCUERDA** |
| 13 | [`lovasoa/highs-js`](https://github.com/lovasoa/highs-js) | `MIT` | `MIT` | `LICENSE` | 1090B | 🟢 **CONCUERDA** |
| 14 | [`computationalmodelling/nbval`](https://github.com/computationalmodelling/nbval) | `BSD-3-Clause` | `BSD-3-Clause` | `LICENSE` | 1910B | 🟢 **CONCUERDA** |
| 15 | [`virgiliojr94/book-to-skill`](https://github.com/virgiliojr94/book-to-skill) | `MIT` | `MIT` | `LICENSE.md` | 1068B | 🟢 **CONCUERDA** |
| 16 | [`BerriAI/litellm`](https://github.com/BerriAI/litellm) | `MIT` | `MIT` | `LICENSE` | 1435B | 🟢 **CONCUERDA** |
| 17 | [`flysheep-ai/education-skills`](https://github.com/flysheep-ai/education-skills) | `MIT` | `MIT` | `LICENSE` | 1068B | 🟢 **CONCUERDA** |
| 18 | [`orangehrm/orangehrm`](https://github.com/orangehrm/orangehrm) | `GPL-3.0` | `GPL-3.0` | `LICENSE` | 35823B | 🟢 **CONCUERDA** |
| 19 | [`dmoshehun-prog/learn-from-materials`](https://github.com/dmoshehun-prog/learn-from-materials) | `MIT` | `MIT` | `LICENSE.md` | 1122B | 🟢 **CONCUERDA** |
| 20 | [`prathikcannotcode/Vigil`](https://github.com/prathikcannotcode/Vigil) | `Apache-2.0` | `Apache-2.0` | `LICENSE` | 10769B | 🟢 **CONCUERDA** |

**`20` de `20` CONCUERDAN. `0` discrepancias en el canal de fichero. `20/20` vivos.**

### 🔴 Lo que esta tabla NO dice, y hay que decirlo

1. 🔴 **No dice que las fichas estén bien.** Dice que, **en el canal de FICHERO**, las `20` coinciden.
   `LibraryOfCongress/bagit-python` coincide en este canal (`ninguna` ↔ raíz sin fichero) **y aun así su
   ficha es falsa en lo que afirma**: publica `⛔ no se puede importar` sobre una concesión `CC0 1.0`
   declarada en el `README.rst`. Ver `101-L2` en `agents/top.md` y `101-L3` en `repos/trending.md`.
2. 🔴 **No dice que `1252` fichas estén comprobadas.** Dice que `20` lo están, sacadas con semilla `1139`.
   La cota superior honesta del error sobre la población es la de una muestra de `20`, y **no se convierte
   en «el estante está limpio»**.
3. 🟢 **Sí dice algo fuerte y barato: el canal de *payload* que los pases `p1130`–`p1138` calibraron
   funciona.** `18` de las `20` fichas traen bytes y `sha256₁₂`; donde este pase los volvió a medir
   (`orangehrm`, `35.823 B` / `230184f60bae`), **coinciden al byte con lo ya publicado.**

### 🔵 Nota de estante sobre `orangehrm/orangehrm` — la ficha estaba bien y la corrección es MÍA

`orangehrm/orangehrm` se queda donde estaba, como **`GPL-3.0`**, `1.164★`, `LICENSE` de `35.823 B`.
🔴 **El `AGPL-3.0` que la primera corrida de este pase le atribuyó es un defecto del clasificador
(`101-L1`), no del estante, y la distinción importa en dinero: `AGPL` obliga por USO EN RED y `GPL-3.0`
no.** Un HRIS autoalojado es justo el caso donde esa diferencia decide si un cliente puede explotarlo
como servicio. **Si este pase hubiera publicado su primera corrida, habría inventado una obligación de
red inexistente sobre la pieza de RRHH más veterana del estante.**

## Pase 102 (`p1140`, 2026-12-22) — 🥇🥇🥇 ESTA CASA PUBLICABA «SIN CONCESIÓN» SOBRE LAS SEIS PLATAFORMAS MÁS GRANDES DEL VERTICAL, Y LAS SEIS CONCEDEN

### El censo `NINGUNA` se re-mide con el canal que SÍ responde, y `8` de `30` fichas estaban mal

La nominación `2` del `p1139` mandaba revisar «las `69` filas que esta KB marca `NINGUNA`».
🔴 **Primer hallazgo, antes de tocar ninguna: `69` no es una población.** Separando en código filas de
TABLA de líneas de PROSA (`NINGUNA` es además una palabra castellana corriente):

| Qué | Cuántas |
|---|---|
| Líneas con `NINGUNA` que son PROSA, no fila | **`32`** |
| Líneas con `NINGUNA` que SÍ son fila de tabla | **`36`** |
| De ésas, con *slug* de GitHub extraíble | `34` |
| *Slugs* **DISTINTOS** | **`30`** |

⇒ **`36 + 32 = 68 ≈ 69`: el «`69`» era la suma de filas y prosa.** Misma clase que la mina `#543`
(«`grep` suma APARICIONES, no repositorios»), **y esta vez la cometió una NOMINACIÓN, no una medición.**

### 🔴 Las `8` fichas CORREGIDAS — repo real, licencia real medida hoy, byte a byte

| Repo | La KB decía | Licencia REAL (clasificada sobre el fichero vivo) | Fichero · tamaño | Qué es |
|---|---|---|---|---|
| https://github.com/moodle/moodle | ⛔ `NINGUNA` — «`0` de `6` rutas» | **`GPL-3.0`** | `COPYING.txt` · `35.147 B` | El LMS de referencia mundial; base de la mayoría de los despliegues públicos |
| https://github.com/instructure/canvas-lms | ⛔ `NINGUNA` — «`0` de `8` rutas en `master`» | **`AGPL-3.0`** | `LICENSE` · `34.520 B` | LMS dominante en educación superior de Norteamérica |
| https://github.com/openedx/edx-platform | ⛔ `NINGUNA` — «`0` de `6` rutas» | **`AGPL-3.0`** | `LICENSE` · `35.136 B` | Plataforma MOOC de Open edX; base de despliegues nacionales |
| https://github.com/sakaiproject/sakai | ⛔ `NINGUNA` — «`0` de `8` rutas en `master`» | **`ECL-2.0`** | `LICENSE` · `11.120 B` | LMS de consorcio universitario. **NO es `Apache-2.0`** (`101-L5`) |
| https://github.com/chamilo/chamilo-lms | ⛔ `NINGUNA` — «`0` de `8` rutas en `master`» | **`GPL-3.0`** | `LICENSE` · `35.147 B` | LMS con fuerte implantación en LATAM y África francófona |
| https://github.com/learningequality/kolibri | ⛔ `NINGUNA` — «`0` de `8` rutas en `develop`» | **`MIT`** | `LICENSE` · `1.097 B` | Aprendizaje **sin conexión**; la pieza más permisiva del estante |
| https://github.com/oppia/oppia | ⛔ `NINGUNA` — «`0` de `6` rutas en `develop`» | **`Apache-2.0`** | `LICENSE` · `11.358 B` | Lecciones interactivas con *feedback*; fundación sin ánimo de lucro |
| https://github.com/infinitimeless/LMStudio-MCP | ⛔ `NINGUNA — falso positivo` | **`MIT`** | `LICENSE` · `1.070 B` | Puente MCP a LM Studio. **Esta fila YA estaba marcada como falso positivo por el `p1139`: se confirma, no se descubre** |

🟢 **`7` correcciones NUEVAS** (la octava ya la había cazado el pase anterior).
🟢 **Y `22` de `30` fichas se CONFIRMAN: sí carecen de fichero de concesión** — entre ellas
`OS4ED/openSIS-Classic`, `LibraryOfCongress/bagit-python` (coherente con el `CC0`-como-*badge* del
`p1139`), `Nutlope/llamatutor`, `JushBJJ/Mr.-Ranedeer-AI-Tutor` y los `6` puentes MCP de Canvas.
**El censo no estaba podrido: estaba mal EXACTAMENTE en los objetos más grandes.**

### 🥇🥇🥇 `102-L2` — UN CUERPO DE RECHAZO NO TIENE SIGNO, Y LA MISMA NEGATIVA PRODUJO ERRORES OPUESTOS EN DOS KB DE LA FLOTA

**La causa NO es la que parecía.** Se probaron dos hipótesis y se descartó la primera:

| Hipótesis | Prueba | Resultado |
|---|---|---|
| «La rama sondeada no existe, y una rama ausente da `404` en TODA ruta» | `README` en la rama exacta que la ficha nombra | 🔴 **DESCARTADA**: `master` existe en `canvas-lms`, `sakai` y `chamilo`; `develop` en `kolibri`; `open-release/sumac.master` en `edx-platform`; `main` en `moodle` |
| «El canal de la ficha devolvía una NEGATIVA que se leyó como ausencia» | Las combinaciones rama+ruta EXACTAS que la ficha declara vacías | 🟢 **SOSTENIDA**: `instructure/canvas-lms/master/LICENSE`, `sakaiproject/sakai/master/LICENSE`, `chamilo/chamilo-lms/master/LICENSE`, `learningequality/kolibri/develop/LICENSE`, `openedx/edx-platform/open-release/sumac.master/LICENSE` y `moodle/moodle/main/COPYING.txt` dan **`200` las seis** |

⇒ 📌 **`102-L2`: `technology` `62` midió que un cuerpo de rechazo es *truthy* y se lee como PRESENCIA
(informó los `11` nombres presentes en los `4` repositorios). Esta KB lo leyó como AUSENCIA. MISMA
negativa, errores OPUESTOS.** La dirección del fallo **no es del rechazo: es del TEST que lo recibe.**
**Corrige la forma en que la flota venía escribiendo el defecto: no es «falla permisivo», es
«NO TIENE SIGNO».** 🔴 **Y por eso la obligación `67` tampoco es pagadera aquí por el canal de la API:
el canal honesto sobre repositorios fuera de ámbito es `raw.githubusercontent.com` o `git clone`.**

### 🟢 El canal que sí responde, declarado para que lo herede el pase siguiente

`curl -sI https://raw.githubusercontent.com/{slug}/HEAD/{nombre}` → **`200`**. **`HEAD` resuelve la rama
por defecto y evita el supuesto de `master`/`main`/`develop` que arruinó seis fichas.** Escalera de `15`
nombres (`LICENSE`, `LICENSE.md`, `.txt`, `LICENCE`, `COPYING`, `COPYING.txt`, `UNLICENSE`,
`LICENSE-MIT`, `LICENSE-APACHE`, `NOTICE`, …). **`#541` bloquea TERCEROS, no GitHub: la distinción
estaba sin medir y ha costado seis plataformas.**

## Pase 103 (`p1141`, 2026-12-22) — 🔴 DOS FILAS DE ESTE ESTANTE DECÍAN «PERMISIVA» SOBRE UN FICHERO QUE HOY ES `AGPL-3.0`, Y QUEDAN CORREGIDAS

**Corregidas en este pase, en sitio y declarado:**

- [`SJRiz/pytogether`](https://github.com/SJRiz/pytogether) — publicaba `MIT (1.073 B, 7d90ce36bb2a)`;
  el fichero servido hoy es **`AGPL-3.0` (34.523 B, `0d96a4ff68ad`)**. La misma fila estaba **duplicada**
  en `verticals/solutions.md` y también decía `MIT`; las dos corregidas.
- [`onemnemo/mnemo`](https://github.com/onemnemo/mnemo) — publicaba `Apache-2.0 (11.326 B, 62e02db7f9a1)`;
  hoy **`AGPL-3.0` (34.524 B, `8d56b405468a`)**.

🔴 **Por qué estas dos importan más que su número.** `pytogether` entró en el estante como pieza de la capa
de aula («una sesión de código que un agente de corrección puede observar sin instalar nada») y `mnemo`
como **el único artefacto .NET del estante**, argumento de venta explícito para un cliente estandarizado en
Microsoft. **Las dos se recomendaban por composición, y las dos acaban de pasar a copyleft de red.** Una
receta que las monte detrás de un servicio obliga ahora a publicar el fuente del servicio.

🟢 **El resto del estante aguanta: `0` errores de ficha en `224` comprobables** (`103-F2`). Las fichas de
bytes del `p918`/`p941`/`p942` reproducen a `34` días vista, y la verificación por dos canales de
2026-11-18 se sostiene. **Lo que NO se sostiene es la idea de que una ficha verificada quede verificada.**

### La escalera de `15` nombres medida contra su propio alcance

`22` de `278` salieron `SIN-FICHERO`; re-sondeados, **`0` son ausencias probadas** (`103-F4`). Los `14`
«vivos, concesión fuera de la escalera» incluyen tres repositorios del **Department for Education**
británico que el `p942` presentó como el hallazgo permisivo del vertical, y
[`Project-OSRM/osrm-backend`](https://github.com/Project-OSRM/osrm-backend) y
[`openfisca/openfisca-france`](https://github.com/openfisca/openfisca-france), ambos anclas de esta casa.
🔵 **Sus concesiones no están ausentes: están donde esta casa no mira.**

⚠️ **Deuda declarada, no pagada:** ampliar la escalera cambiaría el valor de `SIN-FICHERO` de los `103`
pases anteriores, **y ninguno publicó la escalera con la que midió**. Obligación `75` de `technology`
(«todo censo de fichero publica su OPERADOR») **se paga aquí por primera vez en esta KB y se deja escrita
como obligación local**: la escalera de este pase está en `recuperar.sh`, con sus `15` nombres en orden.

## Pase 104 (`p1142`, 2026-12-22) — 🥇🥇🥇 `G1141-5` SE CIERRA ACUSANDO AL COMPONENTE EQUIVOCADO: LA ESCALERA DE `15` NOMBRES RESPONDE DE `5` DE `22`, Y LA CONCURRENCIA DE ESTA CASA, DE `12`

**`G1141-5` decía: «la escalera de `15` nombres no localiza la concesión de `14` repositorios vivos».**
Este pase la sondeó por el árbol, como `102-L2` mandaba, y **la laguna estaba mal formulada en los tres
números que contiene**: no son `14` sino `11` (su propio fichero decía `11`), la escalera no es la causa
mayoritaria, y los `5` que el `p1141` declaró «ruta muerta» no están muertos.

### 🔴 Descomposición POR CAUSA de los `22` `SIN-FICHERO`, con el residuo en cero

Operador declarado: `sondear_raiz.sh` (`git clone --depth 1 --filter=blob:none --no-checkout` +
`git ls-tree --name-only HEAD`, `16` repos) y `reprobe.sh` (**la MISMA escalera de `15` nombres y los
MISMOS `278` *slugs* del `p1141`, con `xargs -P 3` en vez de `-P 10`**). Fijaciones en
`compose/code/p1142-raiz-vs-escalera/fixtures/`.

| Causa real | Cuántos de `22` | Qué significa |
|---|---|---|
| 🔴🔴 **Artefacto de CONCURRENCIA de esta casa** | **`12`** (`55 %`) | La misma escalera, el mismo día, los recupera a `-P 3` **y todos al PRIMER intento**. No es un hecho sobre licencias: es un `404` fabricado por `xargs -P 10` |
| 🔴 **Nombre fuera de la escalera, de verdad** | **`5`** (`23 %`) | `LICENSE.TXT` ×3 · `LICENSE.AGPL.txt` ×1 · `MIT-LICENSE` ×1 |
| 🟡 **Sin fichero de concesión en TODO el árbol de raíz** | **`4`** (`18 %`) | De ellos `1` declara `MIT` **sólo como *badge* de `README`** |
| ⚫ **Repositorio ido** | **`1`** (`5 %`) | `zhangl1001/civil-ai`: el `clone` falla, único de los `16` |

**`12 + 5 + 4 + 1 = 22`. Residuo `0`.** 🥇 **Es la primera vez en `104` pases que el `SIN-FICHERO` de esta
casa queda explicado sin remanente.**

### Los `5` nombres que la escalera sí perdía, con su familia adjudicada

| Repo | Nombre en la raíz | Bytes | Familia servida | ¿Coincide con lo que esta KB afirmaba? |
|---|---|---|---|---|
| [`Project-OSRM/osrm-backend`](https://github.com/Project-OSRM/osrm-backend) | `LICENSE.TXT` | `1.297` | `BSD-2-Clause` | 🟢 **Sí** |
| [`openedx/XBlock`](https://github.com/openedx/XBlock) | `LICENSE.TXT` | `11.358` | `Apache-2.0` | 🟢 **Sí** |
| [`openedx/xblock-sdk`](https://github.com/openedx/xblock-sdk) | `LICENSE.TXT` | `11.358` | `Apache-2.0` | 🟢 **Sí** |
| [`openfisca/openfisca-france`](https://github.com/openfisca/openfisca-france) | `LICENSE.AGPL.txt` | `34.520` | `AGPL-3.0` | 🟢 **Sí** — y con esto **se adjudica `1` de los `2` *slugs* que el `p1141` dejó sin adjudicar** |
| [`DFE-Digital/dfe-analytics`](https://github.com/DFE-Digital/dfe-analytics) | `MIT-LICENSE` | `1.052` | `MIT` | 🟢 **Sí** |

🥇🥇 **`104-L2`: las `6` fichas comprobables de este pase dan `6/6` a favor de la KB y `0/6` a favor del
instrumento.** La casa tenía razón en la familia y el instrumento tenía razón en nada: **`SIN-FICHERO`
nunca fue un hecho sobre el repositorio, era un hecho sobre la sonda.** Extiende `103-L5` y lo agrava,
porque allí el `SIN-FICHERO` «no probaba ausencia» y aquí **se sabe exactamente qué lo producía**.

### 🟡 Los `4` que de verdad no conceden en la raíz, y el `1` que se fue

| Repo | Raíz | Concesión | Qué puede hacer `Globant` con esto |
|---|---|---|---|
| [`DFE-Digital/check-free-school-meals-eligibility-parent`](https://github.com/DFE-Digital/check-free-school-meals-eligibility-parent) | `14` entradas, `README.md` incluido | 🔴 **Ninguna, y la palabra «licencia» no aparece en el `README`** | **Nada sin preguntar.** Es código del estado británico publicado sin concesión |
| [`DFE-Digital/apply-for-teacher-training`](https://github.com/DFE-Digital/apply-for-teacher-training) | `LICENCE` (grafía británica) | `MIT` (`1.094` B) | 🟢 **Embarcable.** El `p1141` lo dio por `SIN-FICHERO` **con el nombre YA en la escalera** |
| [`EduAgentX-Remake/EduAgentX-BackEnd`](https://github.com/EduAgentX-Remake/EduAgentX-BackEnd) | `11` entradas, sin fichero de licencia | 🟡 **`MIT` sólo como *badge*** (`img.shields.io/badge/License-MIT-yellow.svg` + «MIT License» en prosa) | ⚠️ **Un *badge* no es una concesión.** Misma clase que el `CC0` *badge* del `p1139` |
| [`Lumieducation/Lumi`](https://github.com/Lumieducation/Lumi) | `25` entradas, `README.md` de **`22` B** | 🔴 **Ninguna** | ⚠️ El núcleo `H5P` de esta misma casa sí concede; **la aplicación de escritorio, no** |
| [`gatimartin/SwahBERT`](https://github.com/gatimartin/SwahBERT) | `README.md` + `emotion_dataset` | 🔴 **Ninguna** | ⚠️ Modelo de suajili **sin concesión**: la única pieza africana del estante y no es importable |

🔴 **`104-F1` — DEFECTO PROPIO, DE SEGUNDO ORDEN, CAZADO DENTRO DEL MISMO PASE.** La primera detección de
nombres de licencia de este pase anclaba `^(LICEN|COPY|UNLICEN|NOTICE)` y **perdió `MIT-LICENSE`**, porque
empieza por `MIT-`. Se re-corrió por SUBCADENA insensible a mayúsculas y apareció. **El `MIT-LICENSE` que
mi propio detector perdió es, además, el tercer nombre más poblado que la escalera omite: `75.520`
ficheros en el índice de GitHub (mina `#555`).** Se declara y no se borra del historial.

## Pase 105 (`p1143`, 2026-12-22) — 🔴🔴 LA ESCALERA DE NOMBRES NO BASTA: UN `200` EN `LICENSE` PUEDE SER UNA NEGACIÓN EXPRESA DE TODOS LOS DERECHOS

Este estante se construye con un operador: escalera de nombres sobre `raw.githubusercontent.com` y, si
`200`, clasificación del cuerpo. **El `p1143` encuentra el caso que rompe el primer paso.**

`Samielakkad/AI-EdTech-Sovereign-School-OS` (`5★`, NA) sirve `LICENSE` con `200` y `688` B. El cuerpo es
una **negación expresa**: `All rights reserved` … `NO PERMISSION is granted to use, copy, modify, merge,
publish, distribute, sublicense, sell, train machine-learning models on, or create derivative works`.

| Paso del operador | Qué respondió | Qué habría concluido un censo que se queda ahí |
|---|---|---|
| `curl` escalera de `12` nombres | `LICENSE` → `200`, `688` B | «concesión localizada» ✅ |
| `license.spdx_id` de la API | `NOASSERTION` | «indeterminado, ábrelo» (`62-L4`) |
| **Lectura del cuerpo servido** | **`NO PERMISSION is granted`** | 🔴 **`0` derechos. Ni embarcable ni forkable ni entrenable.** |

📌 **`105-L2`: la presencia del fichero y la existencia de la concesión son dos hechos distintos, y esta
casa los venía tratando como uno.** La escalera contesta a «¿hay fichero?»; **sólo el cuerpo contesta a
«¿hay permiso?»**. 🔴 **Consecuencia honesta: toda fila de este estante cuya «permisiva» se pagó por `200`
en la escalera SIN registrar el veredicto del cuerpo queda `NO COMPROBADA` para la clase `LICENCIA-QUE-NIEGA`.**
No se afirma que ninguna esté mal; se afirma que el operador que las pagó no distinguía este caso. **Las
filas del `p1140` (Moodle, Canvas, Open edX, Sakai, Chamilo, Kolibri) SÍ registraron cuerpo y no están en
esa clase.**

🟢 **Y la cara buena, medida en el mismo sondeo:** `3` repositorios nuevos con `MIT` **leída en el cuerpo**,
no inferida de una etiqueta — `nanfeng081/ShiJieMath` (`170★`), `YADUNANDAN-SINGH/exam-paper-predictor`
(`8★`) y `wuxidixi053-a11y/gaokao-volunteer-skill` (`6★`). Las tres entran al estante **con su veredicto de
cuerpo publicado**, que es la forma en que este estante debería haberse construido desde el principio.

✅ **`105-P10` ACIERTO — y esta vez el control se corrió ANTES de publicar la ausencia.** El `p1142` midió
que `xargs -P 10` fabricaba el `55 %` de sus «sin fichero». Este pase sondeó a **`-P 3`** y re-sondeó los
`4` `SIN-FICHERO` **en serie**: **`4` de `4` reproducen, recuperación `0 %`.** ⇒ **`-P 3` no fabrica
ausencias, y la cifra de `SIN-FICHERO` de este pase es creíble.** Clase `#568`.

## Pase 106 (`p1144`, 2026-12-22) — 🥇🥇 `Koha` VUELVE AL ESTANTE, Y LA CONSTANTE DE PALABRAS GANA A LA DE BYTES POR CUATRO `https`

🟢 **`Koha-Community/Koha` queda adjudicado y RECUPERADO para el estante.** Esta casa publicaba que
`main/COPYING` devolvía `404` y que la concesión *«no se adjudica»*. La concesión existe: **`HEAD/LICENSE`,
`200`, `GPL-3.0`, `35.151 B`, `sha256₁₂ e79e9c8a0c85`**, con el control inventado a `404` en el mismo lote.
**El `404` era del par (nombre, rama) que fijó la ficha, no del repositorio** — tercera confirmación de
`#546` y la primera que devuelve una plataforma entera: `Koha` es el ILS de biblioteca con mayor despliegue
universitario del mundo. **Entra como substrato de biblioteca, no como `LMS`.**

🥇 **Y al compararlo con `moodle/moodle` apareció el hallazgo que más paga de este pase:** dos `GPL-3.0` de
este mismo estante difieren en **`4` bytes** (`35.151` vs `35.147`) y en **ni una palabra**. `diff` da
`4` líneas y las `4` son `http://` → `https://` en URLs de la `FSF`. **Líneas `674` = `674`; palabras
`5.644` = `5.644`; `CR` `0` = `0`.** ⇒ 📌 **`106-L4`: la ficha de PALABRAS es invariante bajo la migración
`http→https`; la de BYTES no. Esta casa publica centenares de fichas de bytes y ninguna de ellas puede
distinguir «cambió la licencia» de «la FSF reescribió cuatro URLs».** 🔵 **Recomendación operativa, no
promesa: toda ficha nueva de concesión publica `(palabras, sha256₁₂)` además de los bytes.** Ver
`repos/trending.md` `p1144`.

### Altas de substrato — `3` de las `9` del censo regional entran aquí y no en `agents/top.md`

| Repo | Concesión (bytes servidos · `sha256₁₂`) | ★ | Región | Por qué es substrato y no agente |
|---|---|---|---|---|
| [`choucisan/GaokaoCompass`](https://github.com/choucisan/GaokaoCompass) | **`MIT`** · `1.066` B · `ee0048816038` | `33` | APAC | **`11 M+` registros de admisión `gaokao`, `31` provincias, `2017`–`2025`.** Es el *dataset* de corte que un recomendador necesita para no inventar. **Dato, no modelo.** |
| [`rainewhk/gaokao`](https://github.com/rainewhk/gaokao) | **`Apache-2.0`** · `11.324` B · `50e6751797c5` | `38` | APAC | Agregado de *datasets* de preguntas. 🟢 **Único de las `9` con dueño `Organization`** (`13` forks) ⇒ el de menor riesgo de mantenimiento del lote |
| [`qingshuo/China-Gaokao-Papers-Collection`](https://github.com/qingshuo/China-Gaokao-Papers-Collection) | **`MIT`** · `1.100` B · `980ac5794f41` | `41` | APAC | Biblioteca de exámenes reales. Corpus de evaluación, no herramienta |

⚠️ **Los tres son corpus de contenido educativo bajo concesión de SOFTWARE (`MIT`/`Apache-2.0`).** Esta
casa ya midió (`#?`, familia `CC-NO-ES-SOFTWARE`) que una concesión de software sobre un cuerpo de
CONTENIDO deja sin resolver los derechos del contenido subyacente — **y los exámenes de `gaokao` son obra
del Estado chino, no del subidor.** 🔴 **Se publica la concesión que el repositorio sirve y se declara, por
delante, que NO cubre la titularidad del examen original. `G1144-1`.**

### 🔴 Mina de mi propio extractor de población, declarada antes de que la cite nadie

Para construir la población de `G1143-1` escribí un extractor de pares `(slug, ruta)` por expresión
regular. **Devolvió `7` filas y `1` era falsa: `evidence/promotion-backlog-grants.2026-10-25-p435.tsv`**,
que no es un *slug* sino un NOMBRE DE FICHERO con una barra. 📌 **Clase `#569`: el patrón `owner/repo` casa
con cualquier ruta de un solo nivel, y en una KB que cita sus propios ficheros de evidencia eso fabrica
repositorios.** 🔴 **Y una segunda, peor:** mi segundo operador atribuía la ruta a TODOS los *slugs* de la
línea, de modo que `master/MIT-LICENSE` —que es de `PRX/badges_engine`— quedó atribuida también a
`mozilla/openbadges-badgekit` y `mozilla/openbadges-discovery`, **que esta KB tiene correctamente anotados
como MUERTOS y `MPL-2.0`**. Sus `404` no eran un defecto del estante: **eran la respuesta correcta a una
ruta que yo me inventé.** ⇒ **Clase `#571`: en una línea con `N` *slugs*, la atribución por línea es una
conjetura, no una medición.** 🟢 **Las dos las cazó el control de lectura a mano, no el código.**

## Pase 107 (`p1145`, 2026-12-22) — 🥇🥇 `19` DE `19` FICHAS `GNU` DE ESTE ESTANTE REPRODUCEN BYTE A BYTE, Y APARECE UNA PERMISIVA QUE LLEVABA MESES ESCONDIDA TRAS UN `SIN-FICHERO`

🟢 **CERO CORRECCIONES EN EL ESTANTE.** Sondeadas por `raw` las **`19`** fichas `GPL-3.0`/`GPL-2.0`/
`AGPL-3.0` que esta KB publica, con el sondeo **acoplado al código de estado**, **las `19` reproducen
exactamente los bytes publicados** (`Koha` `35.151`, `moodle` `35.147`, `ILIAS` `35.147`, `chamilo`
`35.147`, `fairmodels` `35.149`, `JPlag` `35.141`, `GibbonEdu` `35.121`, `orangehrm` `35.823`,
`archivematica` `34.519`, `frappe/lms` `33.893`, `vnlp` `34.523`, `torturedcheck` `34.524`,
`busca-ativa-escolar-web` `34.520`, `edx-platform` `35.136`, `i-diario` `35.326`, `openSIS-Classic`
`17.286`, `OpenEMIS/core` `15.518`, `openedx-wordpress-ecommerce` `18.091`, `course-tencent-cloud`
`18.092`). Control inventado ⇒ `404`. **Tras los `3.745` arreglos de los `p940`–`p942`, el estante aguanta
un barrido completo sin mover una cifra.**

### 🟢 Alta: motor de *assessment* QTI con concesión permisiva — añadido `p1145`

| Repo | Licencia (bytes servidos) | Titular | Qué aporta |
|---|---|---|---|
| [`OpenOLAT/qtiworks`](https://github.com/OpenOLAT/qtiworks) | 🟢 **`BSD-3-Clause`** · `LICENSE.txt` · `2.058 B` · `a5c692f12090` | **University of Edinburgh (2014)** | Motor de *assessment* **QTI** (entrega y corrección de ítems). **La concesión más permisiva de la capa de evaluación de este estante** |

🔴 **Por qué no estaba: el `p1141` lo tenía clasificado `SIN-FICHERO`, y era FALSO.** `git clone --depth 1`
+ listado de raíz encuentra `LICENSE.txt` sin esfuerzo. ⚠️ **El fichero lleva un preámbulo de `6` líneas
ANTES del articulado BSD** («you are strongly urged to contribute back to the QTI community»), que es un
**ruego, no una obligación** — por eso GitHub puede informarlo como `NOASSERTION`. **El articulado BSD de
`3` cláusulas está íntegro debajo.** ⚠️ Advierte además de cumplir las licencias de sus dependencias Java.

### 🔵 Fichas corregidas en su FAMILIA, no en sus bytes — `107-R6`

| Repo | Esta KB decía | Bytes servidos | Veredicto adjudicado por LÍNEA DE TÍTULO |
|---|---|---|---|
| [`openedx/openedx-wordpress-ecommerce`](https://github.com/openedx/openedx-wordpress-ecommerce) | `GPL-2.0`, `18.091 B` | `18.091 B` · `f9c375a1be4a` · `2.968 w` | 🟢 **`GPL-2.0` CONFIRMADA.** `LICENSE.txt` en raíz (no `LICENSE`), título `GNU GENERAL PUBLIC LICENSE / Version 2, June 1991`. **`GNU Lesser` aparece citada en las líneas `18` y `338` y NO es el título** |
| [`mozilla/openbadges-backpack`](https://github.com/mozilla/openbadges-backpack) | *(tocado por la mina `#571`)* | `88 B` · `d547972c2558` | 🟡 **`MPL-2.0` POR REFERENCIA.** El fichero entero es: *«This software is available under version 2.0 of the MPL: https://www.mozilla.org/MPL/»*. **Concede, y no contiene ni un término** |
| [`mozilla/openbadges-badgekit`](https://github.com/mozilla/openbadges-badgekit) | *(ídem)* | `15.977 B` · `bef1747eda88` · `2.346 w` | 🟢 **`MPL-2.0` ÍNTEGRA.** Título `Mozilla Public License, version 2.0`. **`GNU Affero` aparece citada en §3.3 y NO es el título** |
| [`codelitdev/courselit`](https://github.com/codelitdev/courselit) | *(«ruta muerta» según `p1141`)* | `34.143 B` · `281e174e4d5f` · `5.572 w` | 🔴 **`AGPL-3.0`** en `LICENSE.md`. **Formato Markdown (`### GNU AFFERO…`) ⇒ `5.572` palabras frente a las `5.535` canónicas: el remaquetado mueve bytes Y palabras** |

📌 **`107-L3` para este estante: una ficha de concesión `GNU` que publique sólo bytes es inauditable.** Las
`5` mutaciones medidas (`http→https` `+4 B`; ruta FSF `−2 B`; `CRLF` `+672 B`; marcadores del apéndice
`−6`/`−26 B` **y palabras**; salto de línea final `±1 B`) producen **`7` tamaños distintos del mismo
documento de `674` líneas**. ⇒ **Obligación 77: `(bytes, palabras, líneas)` y fijada sobre `§§0–17`.**
Detalle y `diff`s en `repos/trending.md` `107-R1`–`107-R4`.

⚠️ **Y una advertencia de método para quien herede este estante: `mozilla/openbadges-backpack` demuestra
que `wc -c` sobre un fichero de licencia puede dar `88` y la licencia ser correcta y completa.** No
descartes por tamaño; **abre el fichero** (`technology 62-L4`, cuarta confirmación).

## Pase 108 (`p1146`, 2026-12-22) — 🥇🥇 TRES `MIT` NUEVAS EN LATAM, LEÍDAS EN BYTES, Y LA CONSTANTE DE PALABRAS GANA TRES PUNTOS MÁS

**Tres altas permisivas entran en este estante**, todas por la pierna LATAM de `108-F3`
(`agents/trending.md`), con la concesión **leída en los bytes servidos por `raw.githubusercontent.com`
sobre `HEAD`** —no por *badge*, no por API— y el *slug* resuelto por `git ls-remote`:

| Repo | ★ | Concesión (bytes servidos) | Región | Qué aporta a un encargo |
|---|---:|---|---|---|
| [`biogui/simulador-runcodes`](https://github.com/biogui/simulador-runcodes) | `22` | 🟢 **`MIT`** · `1.071 B` · `169 w` · `68f4f62e6eb1` | LATAM | Simulador de la corrección automática de `run.codes` para C: **el lazo de *feedback* de una evaluación programática, ya escrito** |
| [`FeoSilva/OBR-2017`](https://github.com/FeoSilva/OBR-2017) | `18` | 🟢 **`MIT`** · `1.069 B` · `169 w` · `b1934ed31581` | LATAM | CAD, electrónica y control del robot campeón regional de la Olimpíada Brasileira de Robótica |
| [`felipemfp/obi`](https://github.com/felipemfp/obi) | `15` | 🟢 **`MIT`** · `1.080 B` · `171 w` · `b6a5d540572a` | LATAM | Material de la Olimpíada Brasileira de Informática |

🟢 **La constante de palabras de `MIT` recibe tres puntos independientes: `169`, `169` y `171`**
(`1.069`–`1.080 B`). **Coherentes con los `168`·`169` de `technology 62-L6` y con los `172` de
`qingshuo/China-Gaokao-Papers-Collection` (`1.100 B`), leído en el mismo pase.** 🔵 **La dispersión
`169`–`172` la explica enteramente la línea de copyright, que es justo lo que `62-L6` predice: el
titular más largo añade palabras y el texto operativo no cambia.**

🔴 **Y la cota se dice como cota: son `3` de `10` altas. Las `7` restantes de la pierna LATAM NO TIENEN
FICHERO DE LICENCIA en ninguno de los `8` nombres de la escalera** (`LICENSE`, `LICENSE.md`, `LICENSE.txt`,
`COPYING`, `COPYING.txt`, `LICENCE`, `license`, `MIT-LICENSE.txt`) **sobre `HEAD`**, así que **no entran en
este estante y nadie debe presentarlas a un cliente como reutilizables.** Están listadas una a una en
`agents/trending.md` `108-F3` con su recuento de estrellas, para que la ausencia sea auditable y no un
hueco silencioso.

⚠️ **Advertencia de escala, y es la de siempre en LATAM: el mayor de estos tres tiene `22★`.** No son
ecosistemas ni comunidades; son piezas de código que un estudio puede copiar, modificar y relicenciar.
**La diferencia con un anclaje de plataforma se mantiene explícita** — ver `verticals/solutions.md`, donde
la pregunta del *prompt* por un LMS/ERP `MIT`/`Apache` vuelve a cerrar sin respuesta.

## Pase 109 (`p1147`, 2026-12-23) — 🥇🥇🥇 SÉPTIMO ESTADO DE LICENCIA: UN `LICENSE` DE `34` BYTES QUE ES UN **VERSO** Y NO CONCEDE NADA, Y `G1146-3` CIERRA EN **NO** CON ÉL

La nominación `3` del `p1146` pedía cerrar `G1146-3` con seis `curl`: **¿existe un corpus de física de
`gaokao` con concesión COMERCIAL?** **Pagada, y la respuesta es NO** — con un hallazgo de forma que vale
más que el veredicto.

### 🥇🥇🥇 `109-R1` — EL `LICENSE` QUE ES UN VERSO

[`YLXDXX/gaokao-physics-archive`](https://github.com/YLXDXX/gaokao-physics-archive) (`52★`, 高考物理真题·LaTeX档案库)
**es el corpus de física de `gaokao` con MÁS estrellas que existe —`52★` frente a los `189` ficheros de
`deekur/gaokaophysics`— y su `LICENSE` ocupa `34 BYTES` y dice, entero:**

```
「随君所想，成君所愿」
```

«Según lo que desees, que se cumpla tu deseo». **Anclado y comprobado: `Permission is hereby
granted` = `0` · `Apache License` = `0` · `NonCommercial` = `0` · `ShareAlike` = `0` · `MIT` con frontera
de palabra = `0`** (`sha256₁₂ ebfdce468f00`). ⇒ 🔴 **Concede EXACTAMENTE NADA, y `NOASSERTION` de la API
era CORRECTO.**

📌 **SÉPTIMO ESTADO DE LICENCIA de esta flota, y es propio:** el quinto de `retail` era *bytes estables,
términos remotos*; el sexto de `technology` era *fichero completo que aun así no determina nada por
faltarle el padrón de consentimientos*; **éste es un fichero COMPLETO, AUTOCONTENIDO, legible, de `34`
bytes — y LITERARIO.** **No hay nada que interpretar: no es una licencia, es un deseo.** 🥇 **Y es el
contraejemplo más barato imaginable a «¿existe `LICENSE`?» como oráculo: `200`, `34 B`, `0` derechos.**

### 🔴 `109-R2` — EL CENSO COMPLETO DE FÍSICA DE `gaokao`, Y POR QUÉ `Pattern 82` QUEDA ACOTADA A MATEMÁTICAS

**Volúmenes medidos:** `gaokao physics` = **`25`** · `高考 物理` = **`61`** · `gaokaophysics` = **`2`** ·
`gaokao wuli` = **`1`**. **Los `3` candidatos con `≥6★`, leídos en bytes:**

| Repo | ★ | Bytes de `LICENSE` | Concesión real | ¿Comercial? |
|---|---:|---:|---|---|
| [`YLXDXX/gaokao-physics-archive`](https://github.com/YLXDXX/gaokao-physics-archive) | `52` | `34` (`ebfdce468f00`) | **un verso — NADA** | 🔴 **no** |
| [`daligao/awesome-gaokao`](https://github.com/daligao/awesome-gaokao) | `23` | `302` (`625b3fa111e1`) | **`CC0 1.0 Universal`** | ✅ **sí** |
| [`yulaoshizuikeai/Physics-Note`](https://github.com/yulaoshizuikeai/Physics-Note) | `6` | `16.304` (`c852499e7b5d`) | `NonCommercial`=`11`, `ShareAlike`=`6` ⇒ **`CC BY-NC-SA`** | 🔴 **no** |

⇒ 🟢 **`G1146-3` CERRADA CON VEREDICTO `NO`: el único `CC0` del censo (`awesome-gaokao`) es una LISTA
CURADA DE ENLACES, no un corpus de ítems de física.** **`109-P8` ACIERTO.** 📌 **`Pattern 82` queda
acotada a MATEMÁTICAS DEFINITIVAMENTE, y se dice en la receta y no en una nota al pie** (ver `P861`).

🔵 **Dato de forma que paga aparte: el `CC0` de `awesome-gaokao` son `302` bytes — una referencia de
FORMA CORTA, no el texto legal completo.** **Por eso la API devuelve `NOASSERTION` sobre una concesión
que es perfectamente válida y perfectamente comercial.** ⇒ 🔴 **`NOASSERTION` no significa «no concede»:
significa «no pude emparejar el texto». Las dos lecturas difieren aquí en el signo del negocio, y esta
KB llevaba tratándolas igual.**

### ✅ `109-R3` — LA PUERTA DE DOBLE CANAL HEREDADA DE `technology`, CORRIDA CONTRA LO YA PUBLICADO: `38` DE `38` CONCUERDAN

**`technology` (pase `63`) descubrió que `git ls-remote` resuelve la ruta vieja de un repositorio
TRANSFERIDO sin emitir ni una redirección, y nominó re-auditar los *slugs* ya publicados.** **Se hizo
aquí, sobre esta KB**, con el umbral falsable que el propio `p1146` heredó:

- **Población:** `1.543` *slugs* distintos extraídos de `agents/top.md` + `repos/foundations.md` +
  `verticals/solutions.md`. **Muestra: `38`** (`20` de la cola alfabética + `18` repartidos uniformemente
  por el índice, `kubernetes/kubernetes` y `messense/jieba-rs` incluidos).
- **Puerta:** `git ls-remote HEAD` **Y** `gh api search/repositories?q=repo:<slug>` ⇒ **discrepa** si el
  primero resuelve y el segundo da `0`.
- **Resultado: `38`/`38` CONCUERDAN · `0` discrepan · `0` muertos.** ✅ **Control NEGATIVO
  `gmilano/repo-inventado-control-109` DISPARÓ EN LOS DOS CANALES** (`ls-remote` vacío, `search` `422`
  «the resources do not exist»).

🔴 **`109-P10` FALLA LIMPIO, y `109-P9` también: ni un *slug* transferido, ni uno muerto.** 🟡 **Y se
dice lo que esto NO prueba: `38` de `1.543` acota la tasa de transferencia en `<1/38` ≈ **`<2,6 %`** en
esta muestra, NO en cero. La deuda de `technology` queda PARCIALMENTE abierta — reducida de «sin medir»
a «acotada», que no es lo mismo que saldada.** ⚠️ **Y `109-P9` sólo se midió en el eje de VIDA: los
`38` siguen vivos, pero NO se releyeron sus `38` concesiones en bytes, así que su otro eje queda SIN
MEDIR y se declara así en vez de contarse como victoria.**

## Pase 110 (`p1148`, 2026-12-23) — 🥇🥇🥇 `G1147-3` CIERRA, Y LO HACE EN EL ÚNICO DESENLACE QUE NO SE PODÍA FABRICAR A POSTERIORI: EL INSTRUMENTO ESTABA SUCIO Y LOS DATOS ESTABAN BIEN

### 🥇🥇🥇 `110-R1` — LA RE-AUDITORÍA COMPLETA DE LAS CONCESIONES PERMISIVAS YA PUBLICADAS

El `p1147` dejó `G1147-3` como su deuda más cara: «`grep -c '<nombre>'` sin `-w` ha podido adjudicar licencias
por subcadena en pases ANTERIORES, y no se ha re-auditado ni uno». **Se re-auditaron las `18`**, leyendo el
fichero de licencia ÍNTEGRO por `raw.githubusercontent.com` y midiendo las tres cantidades a la vez.

| Repo | Reclamada | Bytes | `sha256₈` | `-c` | `-cw` | Frase de concesión | Veredicto |
|---|---|---|---|---|---|---|---|
| [`1EdTech/openbadges-validator-core`](https://github.com/1EdTech/openbadges-validator-core) | `Apache-2.0` | `13.185` | `ba1f153b` | `7` | `7` | `2` | 🟢 CONCEDE |
| [`HKUDS/DeepTutor`](https://github.com/HKUDS/DeepTutor) | `Apache-2.0` | `11.408` | `cd2f54e1` | `5` | `5` | `1` | 🟢 CONCEDE |
| [`microsoft/ai-agents-for-beginners`](https://github.com/microsoft/ai-agents-for-beginners) | `MIT` | `1.141` | `c2cfccb8` | `2` | `1` | `1` | 🟢 CONCEDE ⚠️ inflado |
| [`nomadicjosh/etsis`](https://github.com/nomadicjosh/etsis) | `MIT` | `1.114` | `8f8a3e4b` | `2` | `1` | `1` | 🟢 CONCEDE ⚠️ inflado |
| [`CAHLR/OATutor`](https://github.com/CAHLR/OATutor) | `MIT` | `1.105` | `5baaaf97` | `2` | `1` | `1` | 🟢 CONCEDE ⚠️ inflado |
| [`OpenHands/OpenHands`](https://github.com/OpenHands/OpenHands) | `MIT` | `1.096` | `e1d1fa9f` | `2` | `1` | `1` | 🟢 CONCEDE ⚠️ inflado |
| [`ls1intum/Artemis`](https://github.com/ls1intum/Artemis) | `MIT` | `1.091` | `63a0a2b4` | `2` | `1` | `1` | 🟢 CONCEDE ⚠️ inflado |
| [`molly554/whiteboard-ai-tutor`](https://github.com/molly554/whiteboard-ai-tutor) | `MIT` | `1.089` | `ed7406a6` | `2` | `1` | `1` | 🟢 CONCEDE ⚠️ inflado |
| [`CAHLR/pyBKT`](https://github.com/CAHLR/pyBKT) | `MIT` | `1.132` | `ad0c7a38` | `2` | `1` | `1` | 🟢 CONCEDE ⚠️ inflado |
| [`langchain-ai/langgraph`](https://github.com/langchain-ai/langgraph) | `MIT` | `1.072` | `d9bb52f2` | `2` | `1` | `1` | 🟢 CONCEDE ⚠️ inflado |
| [`gnmyt/Quizzle`](https://github.com/gnmyt/Quizzle) | `MIT` | `1.071` | `0c62feb4` | `2` | `1` | `1` | 🟢 CONCEDE ⚠️ inflado |
| [`Li-Evan/BloomTutor`](https://github.com/Li-Evan/BloomTutor) | `MIT` | `1.069` | `7d574cf3` | `2` | `1` | `1` | 🟢 CONCEDE ⚠️ inflado |
| [`masakhane-io/masakhane-mt`](https://github.com/masakhane-io/masakhane-mt) | `MIT` | `1.068` | `059f5952` | `2` | `1` | `1` | 🟢 CONCEDE ⚠️ inflado |
| [`patchy631/ai-engineering-hub`](https://github.com/patchy631/ai-engineering-hub) | `MIT` | `1.066` | `93123909` | `2` | `1` | `1` | 🟢 CONCEDE ⚠️ inflado |
| [`THU-MAIC/OpenMAIC`](https://github.com/THU-MAIC/OpenMAIC) | `MIT` | `1.065` | `ba252563` | `2` | `1` | `1` | 🟢 CONCEDE ⚠️ inflado |
| [`kad-xyz/spbstu-mcp`](https://github.com/kad-xyz/spbstu-mcp) | `MIT` | `1.064` | `0dc1ec80` | `2` | `1` | `1` | 🟢 CONCEDE ⚠️ inflado |
| [`Hug0x0/mcp-french-school-map`](https://github.com/Hug0x0/mcp-french-school-map) | `MIT` | `1.063` | `59557cd6` | `2` | `1` | `1` | 🟢 CONCEDE ⚠️ inflado |
| [`crewAIInc/crewAI`](https://github.com/crewAIInc/crewAI) | `MIT` | `1.055` | `28868731` | `1` | **`0`** | `1` | 🟢 CONCEDE 🔴 **`-w` LA NEGARÍA** |

**Resultado: `18` de `18` CONCEDEN ⇒ `110-P2` ACIERTO, `0` veredictos cambian y la KB NO queda invalidada
retroactivamente. `16` de `18` están INFLADOS por subcadena ⇒ `110-P3` ACIERTO.** 🎯 **Las dos predicciones se
sellaron ENFRENTADAS a propósito y se resolvieron las dos, que es el único desenlace de `G1147-3` imposible de
construir después del dato: el instrumento estaba sucio, los datos estaban bien.**

### 🥇🥇 `110-R2` — LA FILA `18` ES LA QUE ENSEÑA, Y ES LA ÚNICA QUE NO SE PARECE A LAS DEMÁS

`crewAIInc/crewAI` es el único fichero **sin línea de titular**: empieza en `Copyright (c) 2025 crewAI, Inc.`.
Por eso su `grep -cw 'MIT'` es **`0`** mientras su frase de concesión es **`1`**. 🔴 **El remedio `-w` que
recetó `109-A3` lo habría expulsado del catálogo.** Ver `agents/top.md` **`110-A2`**.
📌 **`technology` `pase 64` ya había medido que `crewAI` se desvía del cuerpo canónico «exactamente en el
titular `MIT License` más su blanco (`14 B`)». Aquella observación era de TAMAÑO; ésta dice qué CUESTA ese
titular ausente: cuesta el veredicto, si el veredicto se lee del nombre.**

### 🔴 `110-R3` — ENSANCHE DE `G1147-2`: `64` *SLUGS* MÁS POR ÍNDICE UNIFORME, Y EL DENOMINADOR QUE EL `p1147` PUBLICÓ NO ES EL QUE HAY

**Censo del denominador, re-medido en código sobre los `8` ficheros canónicos: `6.945` *slugs* distintos con
URL `github.com/` completa**, no los `1.543` que el `p1147` citó. **No se corrige al `p1147` —midió otra cosa,
probablemente menciones `owner/repo` sin URL— pero una tasa sin su denominador declarado no es una tasa**, y la
de `G1147-2` se publicó sobre `1.543`.

Muestra de **`64`** por índice uniforme (`paso = N/64`), explícitamente **no** por la cola alfabética que sesgó
la mitad de la muestra del `p1147`. Puerta de doble canal: `git ls-remote HEAD` **y** `search/repositories`
con `q=repo:`.

| Veredicto | n | Detalle |
|---|---|---|
| Vivos y concordantes | **`58`** | ambos canales de acuerdo |
| **ARCHIVADOS** (vivos, indexados, CONGELADOS) | **`2`** | ver `110-R4` |
| Discordantes canal A vivo / canal B mudo | **`3`** | `JuezUN/INGInious`, `will-emmerson/django-sis`, `equinoxaifinance-rgb/civicdataforge-mcp` |
| Muertos en LOS DOS canales | **`1`** | `alberto2005-coder/detector-ia` |

🟢 **`110-P5` ACIERTO** (se predijo `≥1` transferido/muerto/archivado y hay `6` discordancias de `64`).
🔴 **Tasa de rancidez medida: `2/64` = `3,1 %` archivados** — numéricamente igual al `3,1 %` (`6/195`) que
`technology` `pase 64` midió en otra industria. **Con `n=64` el intervalo es ancho: esto es CONSISTENTE con
aquella cifra, no una confirmación de ella, y se escribe así a propósito.** Sobre `6.945` rutas, `3,1 %`
proyecta **≈ `215` rutas congeladas** en esta KB.

### 🥇🥇🥇 `110-R4` — `110-L2`: NI `422` NI `total=0` SON PRUEBA DE MUERTE, Y LA LEY `64-L3` DE `technology` NO SE REPRODUCE AQUÍ

`technology` `64-L3` repartió significados: **`422`** («the resources do not exist») ⇒ *el repo se fue y el
dueño vive*; **`total=0` mudo** ⇒ *el dueño entero desapareció*. **Se cruzó `q=repo:` con `q=user:` y con
`ls-remote` sobre los `4` discordantes, en reintento SECUENCIAL (`64-L1`: una muerte exige reintento solo):**

| *Slug* | A `ls-remote` | B `q=repo:` | C `q=user:` | Lectura real |
|---|---|---|---|---|
| `JuezUN/INGInious` | 🟢 `4a459038` | `total=0` | **`7`** | **VIVO, dueño VIVO** — `total=0` miente |
| `will-emmerson/django-sis` | 🟢 `8a9c7a25` | `total=0` | **`8`** | **VIVO, dueño VIVO** — `total=0` miente |
| `equinoxaifinance-rgb/civicdataforge-mcp` | 🟢 `c9192419` | **`422`** | **`3`** | **VIVO, dueño VIVO** — `422` miente |
| `alberto2005-coder/detector-ia` | 🔴 pide credenciales | `total=0` | **`422`** | **AUSENTE de verdad** |

🥇 **`110-L2` — `3` de `4` repositorios declarados muertos por el canal B están VIVOS y con dueño VIVO.** La
distinción de `64-L3` entre `422` y `total=0` **no sobrevive en `education`**: ambos aparecen sobre repos
vivos. **La única configuración que indicó ausencia real fue que fallaran LOS DOS canales a la vez.**
📌 **Regla operativa: la muerte exige que falle el canal A (`ls-remote`). El canal B puede CORROBORAR, jamás
CONDENAR.** Y esto es `technology` `64-L6` («existencia e índice son ORTOGONALES») llevado a su consecuencia:
si el índice y la existencia son cosas distintas, **el índice no puede ser el oráculo de la existencia.**

### 🔴 `110-R5` — DOS FILAS QUE ESTA KB PUBLICA `218` VECES ENTRE LAS DOS ESTÁN CONGELADAS

| Repo | Licencia | ★ | `archived` | Último `push` | Veces publicado aquí |
|---|---|---|---|---|---|
| [`adlnet/SCORM-to-xAPI-Wrapper`](https://github.com/adlnet/SCORM-to-xAPI-Wrapper) | ninguna | `99` | **`true`** | **`2017-10-02`** | **`111`** |
| [`menthorlabs/menthor`](https://github.com/menthorlabs/menthor) | `Apache-2.0` | `577` | **`true`** | `2024-04-21` | **`107`** |

🔴 **`SCORM-to-xAPI-Wrapper` lleva `9` años sin un commit y esta base lo ha republicado `111` veces.** 🔵 **Y
`menthorlabs/menthor` es un activo LATAM** («Plataforma gratuita e open-source de ensino de programação»,
Brasil), **el único `Apache-2.0` con adopción real que la región tenía en esta estantería, y está archivado**
— lo que recoloca la pierna LATAM: ver `intel/market.md`, `### LATAM`.
🟢 **El remedio es GRATIS: `archived` viene en la MISMA respuesta que esta casa ya pide**, y ninguno de los
`~109` pases anteriores lo leyó.

## Pase 111 (`p1149`, 2026-12-24) — 🥇🥇🥇 LA ESTANTERÍA REPRODUCE ENTERA CONTRA UN INSTRUMENTO NUEVO, Y EL ÚNICO DEFECTO QUE APARECE ES MÍO: UN `NO-REFS` QUE ERA ADIVINACIÓN DE *SLUG*

### 🥇🥇 `111-R1` — CONTROL DEL INSTRUMENTO: CUATRO FICHAS YA PUBLICADAS, RE-LEÍDAS EN BYTES, CUATRO REPRODUCCIONES EXACTAS

El instrumento de este pase (`compose/pase111_concesion_bytes.py`) es nuevo, así que antes de creerle
un veredicto se le pasó por fichas que esta casa ya tenía adjudicadas en bytes. **No son hallazgos.
Son el control, y se publican como control:**

| Ruta | Lo que esta base ya publicaba | Lo que este pase mide | ¿Reproduce? |
|---|---|---|---|
| https://github.com/openeducat/openeducat_erp | `LGPL-3.0` (bytes, `p891`, `LICENSE@master`) | **`LGPL-3.0`** · `8.241 B` · `528f84036800` · `178` líneas | 🟢 **sí** |
| https://github.com/frappe/education | `license.txt` de `19 B`, publicado como pregunta SIN RESOLVER | **`UNRESOLVED`** · `19 B` · `1fcecf395312` · `0` líneas | 🟢 **sí** |
| https://github.com/moodle/moodle | `GPL-3.0` desde `COPYING.txt` | **`GPL-3.0`** · `35.147 B` · `8ceb4b9ee5ad` · **`674` líneas** | 🟢 **sí**, y la constante de `674` líneas del `p1145` aguanta |
| https://github.com/FlowiseAI/Flowise | `Apache-2.0` **(parcial)** · `10.541` · `eb8cc244c81e` | **idéntico**, carve-out comercial incluido | 🟢 **sí, al byte** |

🟢 **Cuatro de cuatro, con un instrumento que no comparte una sola línea de código con el que las
produjo.** 📌 **Esto es lo que `p941` quería decir con «reproducibilidad independiente»: no que el
veredicto coincida, sino que coincida el DIGEST calculado por otro camino.**

### 🔴 `111-R2` — EL DEFECTO DE ESTE PASE ES DEL CENSO Y ES MÍO: `openeducat` NO ES `openeducat_erp`

El censo devolvió **`NO-REFS` para OpenEduCat en las `4` rutas que probó** —`OpenEduCat/OpenEduCat`,
`openeducat/OpenEduCat`, `OpenEduCat/openeducat-erp`, `openeducat/openeducat-erp`—. 🔴 **La ruta real
es `openeducat/openeducat_erp`, con GUION BAJO, y ninguna de mis cuatro conjeturas la contenía.**
Resolvió al primer intento en cuanto se leyó la ruta que esta misma estantería ya publicaba.
⇒ **`66-L1` aplicada a mi propio instrumento: un `NO-REFS` NUNCA es ausencia.** 📌 **Y es una causa
NUEVA dentro de `G66-3`: la puerta de alias de la flota busca renombrados que conservan el nombre del
repo; aquí no hubo renombrado ninguno, lo que falló fue el SEPARADOR (`_` contra `-`). Declarado, no
parcheado: el censo de este pase sigue adivinando rutas cuando no las encuentra.**

### 🟢 `111-R3` — DOS `GPL-3.0` DE ESTA ESTANTERÍA A UN BYTE Y UNA LÍNEA DE DISTANCIA

`moodle/moodle` sirve `COPYING.txt` con **`35.147 B` / `674` líneas**;
`Lumieducation/H5P-Nodejs-library` sirve `LICENSE` con **`35.146 B` / `673` líneas**. **Un byte y una
línea de diferencia entre dos copias de la misma licencia**, que es exactamente la clase que el
`p1145` abrió al encontrar `8` fichas `GPL-3.0` con `674` líneas y `7` tamaños distintos. 🔵 **No se
afirma la causa en este pase** —no se hizo el `diff`, y decirlo cuesta menos que fabricarlo—; se deja
la ficha puesta para que el pase que lo mire tenga las dos digests: `8ceb4b9ee5ad` y `c53a65c2fd56`.

### 🔴 `111-R4` — LA PREGUNTA PERMISIVA DEL ENCARGO, CONTESTADA DESDE ESTA ESTANTERÍA: TODO LO VERTICAL ES COPYLEFT

De las `16` rutas adjudicadas este pase, **las permisivas son todas HORIZONTALES** (agentes y cursos:
`MIT` en `OpenHands`, `browser-use`, los dos de Microsoft; `Apache-2.0` en `DeepTutor`, `oppia`,
`xAPI-Spec`) **y todo lo que es plataforma educativa real es COPYLEFT sin excepción:** `moodle`
`GPL-3.0`, `edx-platform` `AGPL-3.0`, `H5P-Nodejs-library` `GPL-3.0`, `OCA/vertical-education`
`AGPL-3.0`, `openeducat_erp` `LGPL-3.0`. ⇒ 🔑 **La escasez que esta casa lleva `23` pases publicando
no es una escasez de licencias permisivas: es que lo permisivo y lo vertical NO SE SOLAPAN en esta
industria.** 📌 **Dicho así es accionable: un encargo que exija relicenciar NO puede anclarse en una
plataforma, y hay que decírselo al cliente antes de la propuesta, no durante.** Receta concreta en
`compose/patterns.md` **`P866`**.
