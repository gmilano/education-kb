---
industry: education
region: Global
updated: 2026-12-24
---

# Vertical solutions — education

🔵 **`p942` (2026-11-23) — the permissive supply this file has been short of for months exists, and it is not in the platform tier.** A 125-slug grant-path sweep (`repos/trending.md` `942-R3`) found the **UK Department for Education estate and Oak National Academy are MIT under Crown Copyright** — admissions, the national schools reference dataset, entitlement checking and the English national curriculum ecosystem. 🔴 **They are 9–37 ★ service repositories, not platforms and not communities**, so they do not enter the table below and nobody should present one to a client as an ecosystem; what they are is production public-sector code a studio may copy, modify and relicense, which **no LMS in this file permits**. See `repos/foundations.md` and `compose/patterns.md` **`P500`**. 🟢 **One row is added to the table this pass** — `frappe/education`, whose 19-byte licence file is published as the unresolved question it is rather than as the GPL-3.0 a sentence implies. 🟢 **`moodle/moodle`'s `COPYING.txt` grant and `OS4ED/openSIS-Classic`'s `docs/License.txt` were both re-measured and reproduce this file exactly** — no correction needed, second pass running.

🔴 **`p941` (2026-11-23) — `939-R3` is CLOSED, and the permissive-LMS question needed a *weight* column, not a licence column.** `p939` left OpenOlat and Edonis named as Apache-2.0 LMSs but *"NEITHER byte-read nor slug-resolved"*. Both are now resolved and **both licence claims were true** — which is precisely why the leg was misleading. **`OpenOLAT/OpenOLAT`** is **Apache-2.0** (`master/LICENSE`, 10,982 B, `sha256₁₂ 6dbc5b605ed0`; `NOTICE.TXT` 14,412 B `050762f27bb3` concurs; **0** restriction keywords) and carries **451 ★, 165 forks, 686 MB of Java, pushed 2026-11-23** — a Swiss university LMS in production. 🟢 **It is not a new find and is not claimed as one: `905-F5` byte-read it 18 days ago, and this pass reproduces that fixture to the byte**, including the absent `END OF TERMS AND CONDITIONS` and the two *"Additional license statement"* provenance paragraphs that cause GitHub to report `NOASSERTION`. 🔴 **`argile-agency/edonis`, by contrast, is genuine Apache-2.0 and a 1 ★, 0-fork, 4 MB AdonisJS hobby project** — the name is a pun on the framework. A single snippet presented the two as interchangeable options; a studio that took the second off that list would be building a client estate on a weekend project. 🔵 **The leg also mis-stated two platforms this file already had right** — aggregators called **Sakai** *"Apache 2.0"* (it is **ECL-2.0**, Apache-2.0 with an education-oriented patent clause) and **Chamilo** *"Apache-2.0"* (it is **GPL-3.0**). Third sighting of the flattening class, and **it always rounds toward the more permissive claim**, which is the commercially dangerous direction — see `P58`'s intake gate. 🟢 **Fourteen licence fixtures on this shelf were also corrected this pass** (`941-F1`): all were computed over a newline-stripped payload, every operative grant text is unchanged, and the file's licence verdicts stand. 🔵 **One of them is worth reading as a method note:** `claroline/Claroline`'s grant is served from the **version branch `15.0`**, and `xiaochong0302/course-tencent-cloud` is now cited at its default branch `v2` (18,092 B `8177f9751321`) rather than `master`, whose identical GPL-2.0 text differs by 339 CRLF line terminators.

🔴 **`p939` (2026-11-21) — the permissive-LMS scarcity this file asserts survived a second direct assault in two days, and the leg that attacked it produced a licence error worth naming.** The mandated vertical leg (`open source platform education LMS SIS MIT Apache`) went looking for exactly an MIT- or Apache-licensed LMS and **named none at anchor scale**. It returned the established tier unchanged: Open edX (`AGPL-3.0` by API, **8,250 ★**), OpenEduCat (`LGPL-3.0`), Moodle and Chamilo (`GPL`), Sakai (`Apache-2.0`), plus `OpenOlat` and `Edonis` as peripheral `Apache-2.0` options and `RosarioSIS` with **no licence stated at all**. 🔴 **The error class to carry forward is licence-by-association:** one source in this leg describes Open edX as *"stewarded by Axim Collaborative, a nonprofit founded by Harvard and MIT"*, and a second source in the **same leg** renders that as the platform being available *"under Apache 2.0"*. **"MIT" there is a university, not a licence** — and the slide from one to the other happened inside a single search. The same trap sits on `dotLRN`, developed at MIT with **no licence file located by any source**. 🔵 **MIT provenance is not an MIT grant**; trust the API/byte-read value, which for the Open edX anchor is `AGPL-3.0`. 🟢 **Consequence for delivery, unchanged and now doubly evidenced:** keep the AI layer **outside** the LMS process and integrate across an LTI/REST service boundary, so the copyleft obligation stays with the platform — see `compose/patterns.md` **`P497`** Stage 3.

🟢 **`p930` (2026-11-19) — every address in this file was re-resolved, and the file is clean.** All
**137** published GitHub addresses here are **live**; **none is archived**; **13** have not been
pushed in six months and **7** not in twelve. 🔵 This is the **freshest of the three shelves** —
`repos/foundations.md` carries both of the base's archived rows and 33 rows over twelve months old.
That ordering is what you would hope for: the platforms a client actually runs are maintained, and
the decay sits in the standards-and-substrate layer behind them (`T28`). 🔴 **One address in this
tier moved and was corrected in `repos/foundations.md`**, not here: the DCC learner-credential
wallet now resolves canonically at `ryjones/learner-credential-wallet` — see `T74`, and note that
the **OpenWallet Foundation address this base previously told passes to track forward is itself now
stale**. 🔵 `928-R1`'s verdict on this file stands and `p930` did not reopen it: **no new deployable
platform appeared in 21,238 repositories**, so the Moodle / Open edX / Canvas / OpenEduCat / Frappe
tier is **closed**.

Deployable systems, not libraries: things a client may already be running, or can stand up
in days, and that AI can be layered onto. All URLs and licences verified 2026-11-18 via
`raw.githubusercontent.com`.

🔴 **`p924` — no new platform, and that is a measured result rather than an unsearched one.** The
mandated vertical leg (`open source platform education ERP CRM MIT Apache`) returned **one vendor's
own marketing site** across ten of ten results — OpenEduCat, which this file already carries, built
on **Odoo** and therefore **LGPL-3.0**, not the MIT/Apache the query asked for. 🔵 **The leg is
exhausted as written**: a query naming two permissive licences returns a copyleft product, because
the vertical education-ERP tier *is* copyleft, and the sole permissive exception this file records
(**Mentingo**, MIT) was found by a different leg entirely. A future pass should change the query
shape rather than re-run this one — the same lesson `923-G4` taught at the substrate layer.

🟡 **`p924` — one licence correction that touches this file's integration tier.** The grant authority
publishes `BSD` with no clause count, and `BSD-4-Clause` is GPL-incompatible while `BSD-2`/`BSD-3`
are not. Two rows reachable from this file's integration recipes were re-read structurally:
`christophse/django-lti-tool` is **BSD-3-Clause** (non-endorsement term) and
`wwWallet/wallet-frontend` is **BSD-2-Clause**. 🔵 Neither is 4-clause, so no deliverable is blocked
— but **BSD-3's non-endorsement term governs whether a client may brand a derivative**, which is the
first question asked of both. Grade on the clause, not the byte count
(`compose/patterns.md` **G1 step 0b**).

Education's equivalent of "Odoo for ERP" is not one product but four categories: the LMS
(Moodle, Open edX, Canvas), the SIS (RosarioSIS, Gibbon, openSIS, i-educar), the repository
(DSpace, Koha, OJS) and the live-classroom stack (BigBlueButton, Opencast, OpenVidu). An
engagement usually touches at least two.

## Learning management systems

| Platform | Repo | Licence | Where it is strong | AI layering seam |
|---|---|---|---|---|
| **Moodle** | https://github.com/moodle/moodle | GPL-3.0 (`COPYING.txt`) | Everywhere; the default in EMEA and LATAM public education | Plugin API + LTI 1.3 tool. Moodle HQ's own https://github.com/moodlehq/wiki-rag (BSD-3-Clause) shows the first-party RAG pattern |
| **Open edX** | https://github.com/openedx/openedx-platform | AGPL-3.0 | Large-scale MOOCs, corporate academies | XBlocks (https://github.com/openedx/XBlock, **Apache-2.0**) and `edx-ora2` open-response grading. **Slug corrected p896** — `openedx/edx-platform` is a rename alias, not the canonical repo. |
| **Canvas LMS** | https://github.com/instructure/canvas-lms | AGPL-3.0 | North American higher ed | Rich REST API; https://github.com/vishalsachdev/canvas-mcp (MIT) exposes it to agents directly |
| **Artemis** | https://github.com/ls1intum/Artemis | MIT | CS/engineering programmes with automated code assessment | First-party AI tier already exists (`edutelligence`, `Pyris`) — **the lowest-friction permissive starting point** |
| **Kolibri** | https://github.com/learningequality/kolibri | MIT | Offline/low-bandwidth deployments | Offline-capable; pair with `ollama` for a fully disconnected tutor |
| **Chamilo** | https://github.com/chamilo/chamilo-lms | GPL-3.0 | LATAM, francophone Africa, Spain | LTI tool provider |
| **ILIAS** | https://github.com/ILIAS-eLearning/ILIAS | GPL-3.0 | German-speaking EMEA, public sector, regulated training | Plugin slots, SCORM/LTI |
| **Sakai** | https://github.com/sakaiproject/sakai | ECL-2.0 | Research universities | LTI; ECL-2.0 is patent-clause Apache |
| **OpenOLAT** | https://github.com/OpenOLAT/OpenOLAT | Apache-2.0 | Switzerland, Germany, Austria | Permissive — under-used given its maturity |
| **Oppia** | https://github.com/oppia/oppia | Apache-2.0 | Foundational literacy/numeracy, emerging markets | Exploration framework with misconception modelling |
| **Frappe LMS** | https://github.com/frappe/lms | AGPL-3.0 | SMB/corporate training on the Frappe stack | Frappe app hooks; integrates with ERPNext |
| **Frappe Education** | https://github.com/frappe/education | 🔴 **UNRESOLVED — do not record as GPL-3.0.** The whole grant is **19 B** at `develop/license.txt`, `sha256₁₂ 1fcecf395312`, reading only `License: GNU GPL V3`. API says `NOASSERTION` **because** of it | School/university ERP module on Frappe — admissions, fees, attendance, assessment. **718 ★**, pushed `2026-11-23` | 🔴 **Put the licence to the vendor in writing before any engagement.** `"GNU GPL V3"` does not distinguish `GPL-3.0-only` from `-or-later`, names no holder and grants nothing in operative terms. Sibling `frappe/lms` ships the full AGPL text on the same branch and path |
| **Mentingo** | https://github.com/Selleo/mentingo | **MIT** (`LICENSE@main`, `Copyright (c) 2024 Selleo`) | Corporate L&D, onboarding and compliance training; white-label, multi-tenant | **No layering needed — the AI mentor is first-party.** Postgres + pgvector is already the retrieval substrate; one-click AWS Marketplace deploy |
| **Pupilfirst** | https://github.com/pupilfirst/pupilfirst | **MIT** — multi-grant, byte-read p899 (`LICENSE@master`, 1,684 B, `sha256₁₂ bda0aa6d49f2`) | Cohort-based, asynchronous programmes with review workflows and mentoring built in | 🔴 **Added p899, and it displaces a standing claim in this file.** This KB records **Mentingo (109 ★) as its counter-example to "the platforms clients run are copyleft"** — the first MIT LMS. **Pupilfirst is MIT and 982 ★, nine times larger.** Multi-grant: `docs/` is **CC-BY-SA-4.0**, client-side JavaScript is MIT, everything else MIT — so unlike PrairieLearn's superficially similar structure there is **no proprietary tier**, and unlike Open edX the client JS is not AGPL. 🟡 **Caveat that decides how to use it: last push 2025-12-09, ~11 months idle.** Read it as a permissive, complete, forkable codebase rather than an upstream to track. From **Pupilfirst Pvt. Ltd., India** — the only APAC-origin LMS in this table. |
| **Tutor** | https://github.com/overhangio/tutor | AGPL-3.0 | The de facto Open edX deployment/ops tool | Plugin system for injecting services into an Open edX cluster |
| **SmartKBS** | https://github.com/youufis/SmartKBS | **AGPL-3.0** (byte-read `master/LICENSE`, 34,833 B, `sha256₁₂ c017a2e33418`) | **Chinese K-12 — primary, junior and senior secondary.** Added `p906`, and it is the first Chinese-origin platform in this file. A general-subject **AI teaching platform** rather than an LMS with AI bolted on: item bank with intelligent paper composition, examinations, practice, homework with **automatic marking**, live classroom interaction (buzz-in, random questioning, polling, group discussion, collaborative whiteboard), roll-call and attendance, a 12-level title/points scheme, learning analytics and per-student growth records. Self-describes its worked examples as information technology and general technology subjects. **99 ★, pushed 2026-11-18** — actively developed. | 🔵 **It is the seam, which is the point:** the classroom-interaction and attendance tiers are the two things Moodle, Open edX and Canvas all push to third-party plugins, and here they are first-party next to the grading tier. 🔴 **AGPL-3.0 — a closed, branded derivative is not available**, so this is a deploy-and-extend or reference-architecture option, not a white-label one; Mentingo remains the only MIT platform in this file. 🟡 Single-maintainer, created 2026-05-26: treat continuity as a risk and read the 34,833 B licence as a filled-in appendix, not a modified grant. |

🔴 **Added `p907`, and it is an absence rather than a platform.** The table above covers Moodle,
Open edX, Canvas and the permissive cores — and **`D2L Brightspace` and `Blackboard`, two of the
four LMS platforms a higher-ed client is likely to already be running, had no row anywhere in this
KB's delivery files before this pass.** Neither is open source, which is why they never appeared on
an open-source shelf; but a vertical-solutions file exists to describe **what a client is already
running**, and on that test the omission was wrong.

What `p907` found, via global code search:

| Platform | Open source? | The seam that exists today | Licence |
|---|---|---|---|
| **D2L Brightspace** | 🔴 No — commercial | https://github.com/GuanmingQiao/POLITEMALL-MCP — MCP server over two Singapore polytechnic/ITE tenants (`lms.polite.edu.sg`, `nyplms.polite.edu.sg`), npm `@qiaoguanming/politemall-mcp` | **MIT** (byte-read) |
| **Blackboard (Ultra)** | 🔴 No — commercial | https://github.com/andrsnrua/universidad-pacifico-mcp — Universidad del Pacífico, Perú; **70 tools**, local document extraction, private exports | **ISC** (byte-read) |
| **Blackboard (classic)** | 🔴 No — commercial | https://github.com/bolgerru/blackboard-mcp — Trinity College Dublin, deadline tracker. 🔴 **No licence file: read only, do not copy** | 🔴 none |
| **PowerSchool** (SIS, parent-facing) | 🔴 No — commercial | https://github.com/cculb/schoolconnect — parent-portal extraction to SQLite + MCP server | **MIT** (byte-read) |

🔵 **The seam for a commercial LMS is the agent bridge, not a plugin** — and the published examples
reach the platform **as the signed-in person**, which needs no procurement and is also why they are
not deployable as-is. `compose/patterns.md` **P26** scopes the sanctioned build;
`intel/trends.md` **T30** has the cohort and the governance argument. 🟡 These are 0–2 ★ projects:
reference implementations for a tool surface, not systems to deploy.


**Added p893 — the copyleft rule now has a real exception.** Every other LMS in the table above
is GPL, AGPL or ECL. **Mentingo (109 ★, pushed 2026-11-18) is MIT**, licence byte-read, and it
is *AI-native* rather than AI-retrofitted: the mentor and role-play tiers ship with the
platform. That matters for exactly one question, and it is the question clients ask most —
*"can we brand this and keep it closed?"* On Moodle, Open edX or Canvas the answer is no without
an LTI/MCP separation. On Mentingo it is yes.

Two cautions before it displaces Artemis as the default permissive pick. It is **corporate L&D,
not K-12 or higher ed** — there is no gradebook-of-record, no SIS integration and no
accreditation story. And at 109 ★ with a single vendor (Selleo) behind it, the governance risk
is the mirror image of Moodle's: permissive licence, thin community. **Use it where the client
wants a product; use Artemis or OpenOLAT where the client wants an institution.**

## Student information systems and school ERP

The weakest category for AI today and therefore the strongest opportunity.
`verticals` note: 🔴 **Corrected p900 — GegoK12 is no longer the only MIT-licensed SIS here,
and it is no longer the largest.** This file carried *"GegoK12 is the only MIT-licensed SIS
verified here"*; **`academico-sis/academico` is MIT, 413 ★ and was pushed 2026-11-18**, against
GegoK12's 57 ★ and last push 2026-09-23. It was in this base's own `logged-not-shelved` ledger
for an unknown number of passes. 🔵 **Both remain true answers to "can the client keep the
derivative closed"** — Academico for an actively maintained core, GegoK12 for a K-12-shaped
data model — and the honest reading is that the permissive SIS option was understated, not
absent.

| Platform | Repo | Licence | Notes |
|---|---|---|---|
| **Academico** | https://github.com/academico-sis/academico | **MIT** | **Added p900** — 413 ★, pushed 2026-11-18, out of this base's own ledger. School management on **Laravel + Filament**: enrolments, courses, attendance, invoicing. Aimed at **small and medium institutions**, not districts — so it does not displace RosarioSIS on scale, it displaces it on **licence**. 🔵 Filament is an admin-panel framework, which means the CRUD surface an AI tier would otherwise have to build is already generated; the layering seam is a Laravel service plus Filament actions |
| **GegoK12** | https://github.com/Gego-K12/gegok12 | MIT | K-12 school ERP/SIS, PHP/Laravel. Permissive licence verified in repo, confirming the vendor's claim. |
| **RosarioSIS** | https://github.com/francoisjacquet/rosariosis | GPL-2.0 | Students, grades, scheduling, attendance, billing, discipline, food service. PHP + PostgreSQL/MySQL. Active. |
| **Gibbon** | https://github.com/GibbonEdu/core | GPL-3.0 | Full school platform, strong in international schools across APAC. |
| **openSIS Classic** | https://github.com/OS4ED/openSIS-Classic | 🔴 **GPL-2.0 — resolved p897.** Byte-read at **`master/docs/License.txt`** (17,286 B, `sha256₁₂ 224ac3d403e3`); the `README.md` links it. GitHub's SPDX still reports `NONE` because the file is not at the repository root, and this KB previously recorded it as *"none declared"* for the same reason. **The licence is known; it is strong copyleft.** Fine to deploy and host for a client; a proprietary derivative is not. | Long-standing web SIS from OS4Ed, 351 ★, pushed 2026-10-26. |
| **i-Educar** | https://github.com/portabilis/i-educar | GPL-2.0 | **Brazilian public-education SIS**, built around Brazilian regulatory requirements. The default SIS starting point for a LATAM public-sector engagement. |
| **OpenEduCat** | https://github.com/openeducat/openeducat_erp | LGPL-3.0 (byte-verified p891 from `LICENSE@master`; the GitHub API reports `NOASSERTION` because the file is a preamble plus the GPL text, not an SPDX-matchable template) | Education ERP built **on Odoo** — admissions, fees, LMS, library in one. |
| **Odoo** | https://github.com/odoo/odoo | LGPL-3.0 | The general ERP underneath OpenEduCat; the actual "Odoo for education" answer is Odoo plus OpenEduCat. |
| **Frappe Education** | https://github.com/frappe/education | GPL-3.0 (`license.txt`: "License: GNU GPL V3") | Education module on the ERPNext/Frappe stack. |
| **UniTime** | https://github.com/UniTime/unitime | **Apache-2.0** (`LICENSE@master`) | **Restored p894.** Apereo university **course and exam timetabling plus student scheduling**, 360 ★, **pushed 2026-11-17**. Runs standalone or interfaces with an existing SIS. **The one permissive, actively maintained system in this category** — and the answer to the registrarial gap at the platform layer. Its solver https://github.com/UniTime/cpsolver is **LGPL-3.0** (84 ★): keep it behind a service boundary in a closed derivative. |
| **Timetablely** | https://github.com/GEOSOFT-GLOBAL/timetablely | MIT | **Restored p894.** Automated timetable generator, 27 ★ — the small-scale permissive alternative to UniTime. **Pushed 2026-08-17, three months idle;** a starting point, not a dependency. |
| **i-Diário** | https://github.com/portabilis/i-diario | **AGPL-3.0** — 🔴 **byte-read correction, p896** | **Restored p896.** The teacher-facing *diário de classe* (class register: attendance, marks, lesson records) companion to **i-Educar** above, from the same Brazilian publisher — 117 ★, pushed 2026-10-14. 🔴 **GitHub reports `NOASSERTION` and the licence is AGPL-3.0**: the `LICENSE` file is the **Affero GPL in Portuguese translation** (*"LICENÇA PÚBLICA GERAL AFFERO GNU"*, 35,326 B), which GitHub's SPDX matcher cannot recognise. An engagement that read the API field alone would treat the strongest copyleft in this file as "licence unknown". **Together with i-Educar this is the most complete open Brazilian public-school stack.** |
| **Gestão Escolar** | https://github.com/Antonio-Neves/Gestao-Escolar | MIT | **Restored p896.** Python/Django school-management system, 50 ★, pushed 2026-10-12, Portuguese-language. Self-described as in development. **The only MIT-licensed LATAM-origin school system this KB has verified** — thin, but it is the permissive option in a category where the mature Brazilian systems are GPL and AGPL. |
| **SIMS (BC Gov)** | https://github.com/bcgov/SIMS | 🟢 **Apache-2.0** (byte-read `p915`, `main/LICENSE`, 11,358 B, `sha256₁₂ cfc7749b96f6`) | **Added `p915`, and it is the first government-published permissive student system in this file.** The **Government of British Columbia's** post-secondary **student financial aid** system — TypeScript, 29 ★, 636 open issues, pushed 2026-11-19, developed in the open by a provincial government. 🔵 Not an SIS in the registrar sense: it is the **aid and eligibility** tier, which no other row here covers. Citable as a public-sector reference architecture *and* reusable in a closed derivative. 🟡 Star count is low because the audience is one province, not because the system is small |
| **etSIS** | https://github.com/nomadicjosh/etsis | **MIT** (byte-read `p915`, `main/LICENSE.md`, 1,114 B, `sha256₁₂ 8f8a3e4bfffc`) | **Added `p915`** — 46 ★, pushed 2026-11-19, created 2015. Higher-education SIS on **CodefyPHP** (PHP 8.4, MariaDB, DDEV). 🔵 It fills the one permissive gap this tier had: Academico is explicitly for **small and medium institutions** and GegoK12 is **K-12-shaped**, so until now there was no permissive **higher-education** registrar option. 🔴 **Read the caveat as part of the row: its README declares "active alpha. Breaking changes and necessary database migrations are expected."** A forkable codebase and a data model to learn from — not something to put under a client's registrar this year |
| **Learning Blocks** | https://github.com/opensacorg/learning-blocks | **MIT** (byte-read `p915`, `master/LICENSE`, 1,076 B, `sha256₁₂ 06145c4016db`) | **Added `p915`** — 6 ★ but **22 forks**, last push 2026-09-16. 🟡 The fork-to-star ratio says it is being copied rather than followed; read it as a student-information **data model**, not an upstream to track |

**Rejected this pass, recorded so it is not re-proposed (p892).** A fresh search for
open-source school ERP returned **Fedena** in a licence comparison table under **Apache-2.0**,
alongside OpenEduCat and openSIS. It verifies as neither usable nor maintained:
https://github.com/projectfedena/fedena has **547 ★**, SPDX **`NONE`**, **no `LICENSE`,
`LICENSE.md`, `LICENSE.txt` or `COPYING` on `main` or `master` (404 on all eight)**, and a last
push of **2020-05-18** — roughly 2,375 days idle. No licence file means **all rights reserved**.
The comparison table's Apache-2.0 claim has no basis in the repository. See `repos/trending.md`
for the method note: this is the second aggregator-sourced licence error caught in two passes.

**That p892 negative result is retired (p894), and it was wrong in all three of its clauses.**
It read: *"The category is small, static, and copyleft or licence-unclear end to end... the
platform layer beneath the missing registrarial AI agent is not moving either."* **UniTime is
360 ★, Apache-2.0, and was pushed 2026-11-17.** The error was not a bad measurement — an
earlier pass had verified UniTime and hash-checked its Apache payload — it was that the finding
never reached this file, and the 2026-11-18 rewrite dropped it. The p892 leg then re-derived an
absence from a table that had already lost the counter-example. **Method consequence, recorded
in `repos/trending.md`: diff a canonical table against the append-only history before rewriting
it, and before concluding a category is empty.**

**What survives, better specified.** The opportunity note at the top of this section stands and
sharpens: **the registrarial gap is an agent tier, not a platform.** Timetabling, exam
scheduling and student scheduling have a permissive, maintained substrate; enrolment decisioning,
transcripts and financial aid still have nothing, and financial-aid decisioning is EU Annex III
high-risk. See `compose/patterns.md` **P12**.

## Assessment and grading platforms — added p899

Deployable grading systems, as distinct from the grading *libraries* in `repos/foundations.md`.
**This section did not exist before p899**, which is why `p894` was able to record automated
grading as a category with nothing in it — see `repos/trending.md` p899 for how that artefact
was produced.

| Platform | Repo | Licence | Where it is strong | AI layering seam |
|---|---|---|---|---|
| **Anubis** | https://github.com/AnubisLMS/Anubis | **MIT** | **Added p900** — 383 ★, pushed 2026-09-15, from **NYU**. A distributed LMS built for one job: **automating computing-science courses**. Per-student cloud IDEs, autograding and submission pipelines, deployed on Kubernetes | The IDE *is* the seam — an agent that sees the student's live workspace rather than only their final submission. 🔵 **The only platform in this file where formative feedback can be given mid-attempt**, which is what every tutor in `agents/top.md` claims to want and cannot reach through an LMS API |
| **Submitty** | https://github.com/Submitty/Submitty | **BSD-3-Clause** (`LICENSE.md@main`, 1,542 B, `sha256₁₂ c123708cb4ef`) | University CS and engineering courses; submission + autograding + TA/manual grading + rubrics in one system. 807 ★, pushed 2026-11-18, developed at **RPI / Rensselaer Center for Open Source Software** since 2014 | **The permissive anchor of this category.** No patent clause, no enterprise carve-out, no copyleft — the one grading platform a client can take a closed derivative of. Layer an AI rubric-assist on the manual-grading tier, leaving the deterministic autograder untouched (which is what keeps it defensible — see `agents/top.md`, `EDU AI Agent Suite`) |
| **PrairieLearn (CE)** | https://github.com/PrairieLearn/PrairieLearn | 🔴 **AGPL-3.0 Community Edition + proprietary Enterprise Edition. NOT MIT — corrected p899** | Randomised, auto-graded STEM problem generation; the strongest assessment *engine* here. 533 ★, pushed 2026-11-18 | 🔴 **Read the licence note in `repos/foundations.md` before planning anything.** `apps/course-agent/` — the AI tier — is **Enterprise Edition and requires a paid subscription for production use**, with a clause assigning your modifications to PrairieLearn, Inc. Build the AI seam **outside** the EE directories, against the AGPL CE, and host rather than redistribute |
| **Autolab** | https://github.com/autolab/Autolab | Apache-2.0 | CMU's autograding platform with secure job execution | Patent-granting and permissive; pair with `autolab/Tango` (Apache-2.0) when grading must be called from something that is not Autolab |
| **Pawtograder** | https://github.com/pawtograder/platform | 🔴 **GPL-3.0-or-later** — SPDX reports `NOASSERTION`; byte-read p899 (`LICENSE@main`, 658 B, `sha256₁₂ 61d7698783f4`) | Positioned as the open **GitHub Classroom replacement** for CS courses: Actions-based autograding, rubrics, office hours, gradebook. 22 ★, pushed 2026-11-18 | New and small. **Strong copyleft** — read it for the CI-as-grader pattern, do not plan a closed derivative |

🔵 **Category note.** Three of the four are university-built (RPI, UIUC, CMU) and that is the
durability signal, not the star counts. **Only Submitty and Autolab are safe for a closed
derivative**; PrairieLearn and Pawtograder are host-only.

## Repositories, libraries and scholarly publishing

| Platform | Repo | Licence | Notes |
|---|---|---|---|
| **DSpace** | https://github.com/DSpace/DSpace | BSD-3-Clause | Institutional repository standard, 1,115 ★. **The most permissive major system in this file.** |
| **Koha** | https://github.com/Koha-Community/Koha | GPL-3.0 | The incumbent open-source integrated library system. |
| **Open Journal Systems** | https://github.com/pkp/ojs | GPL-3.0 | Scholarly publishing; very heavily used in LATAM academia. |

## Live classroom, video and lecture capture

| Platform | Repo | Licence | Notes |
|---|---|---|---|
| **Jitsi Meet** 🆕 | https://github.com/jitsi/jitsi-meet | 🔴 **CONJUNCTIVE: Apache-2.0 + MIT — cell corrected `p920`** (`master/LICENSE`, 12,596 B, `sha256₁₂ eae52e200cd8`, re-read `p920`). `p913` byte-read the conjunction and corrected it in `repos/foundations.md` only; this cell carried a bare `Apache-2.0` for seven passes. **The notice obligation is two, not one** — see `920-F3` | `30,255★` / `8,134` forks, pushed `2026-11-18`. Licence byte-read (`master/LICENSE`, `12,596 B`, `sha256₁₂ eae52e200cd8`). **The largest permissive live-classroom platform in open source**, and a finished conferencing *application* — self-hostable, mature, with its own mobile SDKs. Added `p901` after an audit against an external curated index found it absent from all 6,494 slugs in this base. Prefer it over OpenVidu when the client wants a working classroom; prefer OpenVidu when they want to *build* one from WebRTC primitives. Not an education project — it is general conferencing that education deploys, which is why every `{education}`-qualified search leg missed it. |
| **BigBlueButton** | https://github.com/bigbluebutton/bigbluebutton | LGPL | Purpose-built virtual classroom with Moodle/Canvas integrations. The incumbent. |
| **Opencast** | https://github.com/opencast/opencast | ECL-2.0 | Lecture capture and video management at university scale. Pipe output into `faster-whisper`. |
| **OpenVidu** | https://github.com/OpenVidu/openvidu | Apache-2.0 | WebRTC platform; permissive, build-your-own-classroom. |
| **Flat** | https://github.com/netless-io/flat | MIT | `6,443★`, pushed `2026-11-10`. Interactive online classroom with whiteboard. **APAC-origin (China), MIT** — the strongest *copyleft-free* option when the client needs MIT specifically. (Through `p900` this row read "strongest permissive option in this category"; **`p901` corrected that** — Jitsi Meet is Apache-2.0 at `30,255★`. Flat remains the pick when MIT is a hard requirement or when the whiteboard is the product.) |
| **Marsha** | https://github.com/openfun/marsha | MIT | LMS-embedded video management from France Université Numérique. |

## Notebook-native classroom — added `p902`

Deployable systems for the courses where the *artefact the student submits is executable*. This
category was absent from this file, and it is the one category where the permissive option is the
incumbent rather than the exception.

| Platform | Repo | Licence | Where it is strong | AI layering seam |
|---|---|---|---|---|
| **BinderHub** 🆕 | https://github.com/jupyterhub/binderhub | **BSD-3-Clause** (`main/LICENSE`, `1,522 B`, `sha256₁₂ 611f531642d5`) | `2,673★`, pushed `2026-11-14`. Any course whose content is a git repo: students get a running environment from a URL, with **no install day and no lab image**. The lightest-weight classroom in this file | Kubernetes-native, so the AI tier is a sidecar service the notebook calls; content stays a repo, so a curriculum agent can open a pull request against it |
| **JupyterHub** | https://github.com/jupyterhub/jupyterhub | BSD-3-Clause | The authenticated, persistent-storage case — institutional deployments with per-student state | Services API and per-user servers; an assistant runs as a Hub service with the student's own scope |
| **nbgallery** 🆕 | https://github.com/nbgallery/nbgallery | **MIT** (`master/LICENSE`, `1,071 B`, `sha256₁₂ 7900749dcb3b`) | `150★`, pushed `2026-10-22`. Sharing, search, usage analytics and **automated health checks** over a notebook corpus — a notebook LMS in all but name | Permissive and small enough to fork outright. The health-check runner is a natural place to hang an agent that *repairs* a broken notebook rather than just flagging it |

🟢 **This is the one tier in this file with no copyleft problem.** Environment (`binderhub`, BSD-3),
auth and persistence (`jupyterhub`, BSD-3), sharing (`nbgallery`, MIT), assignment flow (`nbgrader`,
BSD-3), deterministic marking (`nbval`, BSD-3) and content-as-text (`jupytext`, MIT) are **all
permissive, with no enterprise carve-outs** — compare the LMS table above, where the incumbents are
AGPL/GPL. 🔵 **Delivery consequence: a client in a CS or data-science faculty can be given a
classroom whose derivative they own outright**, which is not true of any Moodle or Open edX
engagement. The library tier is in `repos/foundations.md`; the wiring is `compose/patterns.md` **P22**.

## Study tools, practice and assessment delivery

| Platform | Repo | Licence | Notes |
|---|---|---|---|
| **Anki** | https://github.com/ankitects/anki | AGPL-3.0 | Spaced repetition at scale. Pair with https://github.com/open-spaced-repetition/fsrs4anki (MIT) for the FSRS scheduler and https://github.com/warleysr/ankipa (MIT) for pronunciation scoring. |
| **PrairieLearn** | https://github.com/PrairieLearn/PrairieLearn | 🔴 **AGPL-3.0 (Community Edition) + proprietary Enterprise Edition. NOT MIT** — cell rewritten `p919` (`LICENSE@master`, 37,237 B, `sha256₁₂ 548cbfae567a`, byte-read `p918`, re-read `p919`). `p918` wrote *"MIT + AGPL-3.0 conjunction"* in this cell, which reads as a work offered under both; the grant says the CE **is** AGPL-3.0 and MIT reaches only *portions* held by the University of Illinois and outside contributors. The cell now matches the *Autograding and assessment platforms* row above — see `919-F1` | Randomised auto-graded assessment delivery. **This row read a bare `MIT` for every pass since `p899` corrected the *other* PrairieLearn row in this same file** (see *Autograding and assessment platforms* above, and the full note in `repos/foundations.md`). Only the portions copyright the University of Illinois are MIT; the Community Edition is **AGPL-3.0**, and `apps/prairielearn/src/ee/` and `apps/course-agent/` — the AI tier — are **proprietary EE requiring a paid subscription**. Host the CE; keep the EE directories out of the build. See `repos/trending.md` `918-R3` |
| **Autolab** | https://github.com/autolab/Autolab | Apache-2.0 | CMU autograding platform with secure execution. |
| **CTFd** | https://github.com/CTFd/CTFd | Apache-2.0 | Capture-the-flag platform — the practical delivery vehicle for cybersecurity curricula. |
| **OMRChecker** | https://github.com/Udayraj123/OMRChecker | MIT | Scans paper bubble sheets. High value anywhere exams are still on paper. |
| **Teaching-Open** | https://github.com/open-scratch/teaching-open | Apache-2.0 | Scratch-based programming teaching platform (APAC/China origin). |
| **OpENEM** | https://github.com/migueldsants/OpENEM | **AGPL-3.0** (byte-read `main/LICENSE`, 34,523 B) | **Added `p904` — LATAM, Brazil.** Open platform for **ENEM** preparation (Brazil's national upper-secondary examination, taken by millions annually): question bank, mock exams and study tooling. 9 ★, 14,201 KB, pushed **2026-11-13**, 0 open issues. 🔵 **Deploy it where the brief is national-exam preparation at public-system scale** — the artefact every school in the country shares, and the thing LATAM open source actually builds against (`agents/top.md`, LATAM bullet). Its maintainer also publishes the essay-grading **agent skill** in `agents/top.md`, so platform and agent can be taken from one source. 🔴 **AGPL-3.0: deployable and forkable, not embeddable in a closed product** — if the client needs a proprietary derivative, take the pattern and not the code. |
| **microHelium** | https://github.com/UnitedOpen-Source/microHelium | **AGPL-3.0** (byte-read `master/LICENSE`, 34,523 B) | **Added `p904` — LATAM, Brazil.** Laravel + Vue **online judge and ICPC-style contest system** with a practice mode and teaching-language support including Portuguese. Created **2017**, pushed **2026-11-13**, 4 ★, 2 forks, 18,955 KB, 24 open issues — 🔵 **nine years of maintenance is the finding**, against a channel whose median project is months old. Sits beside `Autolab` and `PrairieLearn` as automated-execution assessment, with the contest and practice framing that fits computing education and olympiad programmes. 🔴 **AGPL-3.0.** |

## Low-connectivity and offline deployment

The category that decides whether a rural LATAM, African or South Asian engagement is
deliverable at all.

| Platform | Repo | Licence | Notes |
|---|---|---|---|
| **Internet-in-a-Box** | https://github.com/iiab/iiab | GPL-2.0 | Turnkey offline server bundling Kiwix, Kolibri and more onto low-cost hardware. |
| **Kiwix** | https://github.com/kiwix/kiwix-tools | GPL-3.0 | Offline Wikipedia and ZIM content serving. |
| **Project NOMAD** | https://github.com/Crosstalk-Solutions/project-nomad | Apache-2.0 | Offline-first knowledge/education server. Permissive alternative to the above. |
| **Kolibri** | https://github.com/learningequality/kolibri | MIT | See LMS table — designed offline-first from the start. |
| **elimu.ai** | https://github.com/elimu-ai/webapp | MIT (byte-read `main/LICENSE`, 1,065 B) | **Restored p895; region EMEA.** Early-grade literacy for **out-of-school children**, Sub-Saharan (Tanzania/Kenya). 41 ★ / **67 forks**, pushed **2026-11-17**. **Africa-origin and permissive — the only such platform this KB has verified.** The component that matters here is https://github.com/elimu-ai/appstore (MIT, 29 ★): **installs and updates APKs with no app store and no network**, which is a harder problem than offline content and is already solved. `launcher` (MIT, 9 ★) enforces an EGRA/EGMA path. 🔴 **Exclude `ml-authentication` (face-recognition student login — biometric identification of children).** 🟡 Licence and metadata verified; **source not read** (`Gap 486-J`). |
| **Mishkat** (`GT-MISHKATKIDS`) | https://github.com/SalehGNUTUX/GT-MISHKATKIDS | **GPL-3.0** (byte-read `main/LICENSE`, 34,819 B) | **Added `p903` — EMEA, MENA, Arabic-language.** Ages 4–10, and the only system in this file that runs **no inference at runtime at all**: its own header declares *fully local, works offline, no AI at runtime, no cost, the child's data never leaves the device*. Ships **today** (pushed 2026-11-18) as an installable offline PWA, GNU/Linux `AppImage`/`DEB`/`RPM`, and Android `APK` — 3 ★, 358,758 KB, most of it local Qur'anic recitation audio. 🔵 **Deploy it where connectivity and per-seat inference cost are the binding constraints and the brief is early childhood**: there is no API bill, no egress, and nothing to sign a DPA over, which also makes it the cleanest answer in this file to a child-data regulator. Pedagogy is inverted — the child teaches an amnesiac robot (the protégé effect) — so it is a *complement* to Kolibri and elimu.ai, not a substitute: they deliver curriculum, this one drills consolidation through teaching. 🔴 **GPL-3.0: deployable and forkable, not embeddable in a closed product.** Scoping caveat: explicit Islamic doctrinal frame with Qur'an recitation as a first-class module — a feature for Gulf and North African deployments, a decision to make elsewhere. The architecture is portable independently of the content; `compose/patterns.md` **P22** is how to reuse it. |

## Supporting platform services

| Platform | Repo | Licence | Notes |
|---|---|---|---|
| **Apereo CAS** | https://github.com/apereo/cas | Apache-2.0 | SSO incumbent in higher ed. Where you enforce per-role access to an AI tier. |
| **phpCAS** | https://github.com/apereo/phpCAS | Apache-2.0 | **Restored p896.** The **PHP** CAS client, 802 ★ — the one that matters for Moodle. The row above is the server; this is how your tool actually joins the institution's existing SSO. **Pushed 2026-06-30; pin it.** |
| **java-cas-client** | https://github.com/apereo/java-cas-client | 🔴 **CONJUNCTIVE: Apache-2.0 + JA-SIG BSD — cell corrected `p920`** (`master/LICENSE`, 2,321 B, `sha256₁₂ 6c21b465e3a0`, re-read `p920`; the search channel says `NOASSERTION`). `p913` corrected this in `repos/foundations.md` and not here. **The notice obligation is two** — see `920-F3` | **Restored p896.** JVM CAS client, 949 ★, pushed 2026-11-16. |
| **Aspects** | https://github.com/openedx/openedx-aspects | Apache-2.0 | **Restored p896.** First-party Open edX analytics — permissive, unlike the platform. |
| **Richie** | https://github.com/openfun/richie | MIT | Course catalogue/marketing CMS for Open edX. |
| **JupyterHub** | https://github.com/jupyterhub/jupyterhub | BSD-3-Clause | Multi-user computational classrooms. |
| **Appsmith** | https://github.com/appsmithorg/appsmith | Apache-2.0 | Builds the teacher review queue that makes human-in-the-loop real rather than aspirational. |

## Mobile clients — permissive, and separable from their copyleft servers (restored in `p896`)

The most commercially useful licence asymmetry in this file. **Moodle, Open edX and Oppia are
GPL or AGPL on the server and permissive on the phone.** A studio can therefore ship a branded,
closed mobile experience over a copyleft platform the client already runs — which is exactly the
engagement shape that otherwise dies on the licence review. These rows were carried here and
deleted by the 2026-11-18 cleanup.

| Client | Repo | Licence | Server licence | Note |
|---|---|---|---|---|
| **Moodle App** | https://github.com/moodlehq/moodleapp | **Apache-2.0** | Moodle is GPL-3.0 | 1,007 ★, pushed 2026-11-17, **maintained by Moodle HQ itself**. The largest permissive first-party artefact in the Moodle ecosystem. Licence byte-read at `main/COPYING.txt`. |
| **Open edX Android** | https://github.com/openedx/openedx-app-android | **Apache-2.0** | Open edX is AGPL-3.0 | 38 ★, pushed 2026-11-09. |
| **Open edX iOS** | https://github.com/openedx/openedx-app-ios | **Apache-2.0** | Open edX is AGPL-3.0 | 31 ★, pushed 2026-10-30. |
| **Oppia Android** | https://github.com/oppia/oppia-android | Apache-2.0 | Oppia is Apache-2.0 | 422 ★, pushed 2026-11-18. Offline-capable by design — the mobile half of the low-connectivity brief. |

## Proctoring and exam integrity — restored in `p896`, and read the prohibition first

🔴 **Regulatory position before the rows, because it decides whether any of them can ship.**
Under the EU AI Act, *inferring emotions* in an education institution is not a high-risk
practice to be managed in 2027 — it is a **prohibited practice, in force since 2 February
2025**, outside narrow medical and safety grounds. Exam-access and assessment proctoring is
*separately* Annex III high-risk (obligations from 2 December 2027). So an EMEA proctoring build
has a hard floor: **no affect, stress or "suspicion" inference at all**, today. The open repos
below are near-uniformly built on webcam behaviour analysis, which is the capability the
prohibition targets.

| Tool | Repo | Licence | Stars / last push | Note |
|---|---|---|---|---|
| **OpenProctor** | https://github.com/kamlendras/OpenProctor | **AGPL-3.0** | 16 ★ · 2025-05-28 | The largest of them, and **idle for 18 months**. AGPL on top of the regulatory problem. |
| **pariksha** | https://github.com/SriSatyaLokesh/pariksha | **AGPL-3.0** | 0 ★ · 2026-11-07 | Active but single-author. |
| **sudosylabs/proctor** | https://github.com/sudosylabs/proctor | **AGPL-3.0** | 0 ★ · 2026-11-16 | Active but single-author. |
| **Proctora** | https://github.com/amaanwarsi/Proctora | MIT | 3 ★ · 2026-04-07 | The only permissive one. |
| **Online-Proctoring-system** | https://github.com/code-by-abrar/Online-Proctoring-system | MIT | 0 ★ · 2026-09-19 | Student project. |
| **ganesh-786/Proctor** | https://github.com/ganesh-786/Proctor | MIT | 0 ★ · 2025-06-09 | Idle. |

🔵 **The honest read: there is no adoptable open proctoring platform, and that is the finding.**
The category tops out at 16 ★ with the largest entry dormant, while `openedx/edx-proctoring`
(AGPL-3.0, in `repos/foundations.md`) remains the only institution-maintained option. For an EU
engagement the defensible product is **integrity by assessment design** — randomised item
generation (`PrairieLearn`), authenticated submission over CAS, and auditable human review
(`Appsmith`) — not behavioural surveillance. That is a studio position worth stating to a client
before they ask for a proctoring pilot.


### 🟢 `p927` — the category is still unadoptable, but the *architecture* is no longer the problem

`topic:proctoring` returned **176 repositories and had never been asked** by any pass. 🔵 It does
not overturn the paragraph above — the tier is still 0–3 ★ and months old, and proctoring remains
**Annex III high-risk** with obligations from 2 December 2027. What it changes is narrower and
more useful: **the "near-uniformly built on webcam behaviour analysis" characterisation no longer
holds for the whole category.** Three MIT rows, all byte-read 2026-11-19, are built so the
regulated inference never happens and the regulated data never moves:

| Tool | Repo | Licence (byte-read) | Stars / last push | Why the architecture matters |
|---|---|---|---|---|
| **tinyproctorjs** | https://github.com/tanzir71/tinyproctorjs | **MIT** (1,085 B, `cc1b9d2387e8`) | 0 ★ · 2026-11-17 | 🟢 **Browser-integrity monitoring only** — focus loss, tab switching, session state. **It infers no affect at all**, so the EU prohibition is not engaged by its design rather than by its configuration. The compliant floor. |
| **Local-Exam-Proctoring-Engine** | https://github.com/SHUBHJAIN139/Local-Exam-Proctoring-Engine | **MIT** (1,067 B, `91a47a93bbca`) | 0 ★ · 2026-10-12 | 🟢 WebAssembly MediaPipe and TF.js **in the candidate's browser**; **no video leaves the device.** That removes the transfer the privacy objection attaches to — the objection that made Canadian higher education refuse this tooling (`p891`). |
| **Examshield-AI** | https://github.com/Aryansh909/Examshield-AI | **MIT** (1,070 B, `75107b398587`) | 1 ★ · 2026-08-01 | 🟡 YOLOv8 plus MediaPipe **468-point** facial landmarks — the most capable and the most exposed. 468-point tracking is the input affect inference is built from, so its compliance argument rests entirely on what is computed from it and where. The capability ceiling, read against `tinyproctorjs` as the floor. |

🔵 **The studio position changes from "do not propose this" to a scoped build.** The defensible
offer is still **integrity by assessment design** first. But when a client insists on proctoring,
there are now three reference designs for a build whose exposure is **architectural rather than
contractual** — no affect inference, no video egress — instead of a category with nothing in it but
AGPL webcam surveillance. `compose/patterns.md` **P55** scopes it. 🟡 **None of these is adoptable
as a dependency**: 0–1 ★, weeks to months old, single-author. They are designs to read.


## Curriculum data and learning-content assets

**Added in pass p890.** Not platforms, but deployable/extensible content assets — and the
category where this KB's MIT/Apache/BSD screen needs a different question asked, because a
*data* licence is not a *software* licence.

| Asset | Repo | Licence | Note |
|---|---|---|---|
| **os-taxonomy** | https://github.com/withmarbleapp/os-taxonomy | **ODbL-1.0** | Open curriculum graph for children's learning, 7,791 ★ (re-measured `p938`), pushed 2026-11-19. **Licence warning:** the Open Database Licence carries a **share-alike obligation on derived databases**. Extend the taxonomy and the extension may have to be published under ODbL. Excellent as a reference or an input; **not** a base for a proprietary curriculum data asset without counsel. |
| **jiangshan-map** | https://github.com/DeanChensj/jiangshan-map | GPL-3.0 | 江山时序 — interactive historical atlas of China, 403 BCE to present, 18 dynasties, with quiz modes. 7,708 ★, pushed 2026-11-18. The largest new education *content application* found. APAC-origin. GPL-3.0 blocks a closed derivative; deployable as-is. |

**Pattern worth noting.** Content assets in education are increasingly published under data or
copyleft licences while the *tooling* stays permissive — the inverse of the platform/tooling
split in this KB's headline fact. Licence triage therefore has to be run per artefact class,
not once per engagement.

### 🆕 `p923` — the third artefact class in this category, and the only one with no grant at all

A **curated index** — the national "awesome" list a localisation engagement reads first — is a
content asset by every practical test: its value is the curation, and copying the curation is the
whole point of opening it. Twenty have now been byte-read across the language tiers
([census](../evidence/catalogue-grant-census.2026-11-19-p923.tsv)). 🔴 **Thirteen carry no licence
file, and one more grants only in its README.**

| Grant shape | Count | Named | What a studio may do |
|---|---|---|---|
| 🟢 Software licence | 2 | `crownpku/Awesome-Chinese-NLP` (**Apache-2.0**, 7,920 ★), `wannaphong/Awesome-Lao-NLP` (**MIT**, 19 ★) | copy the curation, keep the notice |
| 🟡 Content licence | 4 | `taishi-i/awesome-japanese-nlp-resources`, `JousiaPiha/awesome-finnish-nlp`, `tuanone123/awesome-vietnamese-llm-dataset` (**CC0-1.0**); `bilalabic/awesome-turkish-datasets` (**CC-BY-4.0**) | CC0 obliges nothing; CC-BY obliges attribution **in the derived index** |
| 🔴 Prose only | 1 | `jnehring/awesome-low-resource-languages` — **CC-BY-SA-4.0** in a `## License` section, **no `LICENSE` file** | share-alike on a derived index, and **invisible to both channels** (`923-F6`) |
| 🔴 No grant | 13 | the ZH (84,685 ★ and 22,786 ★), KO, AR, HU, BN, HI, KM, TH, TR and PT indexes | **no licence to copy the curation** — ask the curator (`compose/patterns.md` **P47**) |

🔵 **This sharpens, rather than repeats, the pattern above.** `os-taxonomy` shows a content asset
granted under a *data* licence with real obligations. The catalogue tier shows the step before
that: an asset published with **no licence decision having been made at all**, because a curated
index is written as documentation. 🟢 That is usually a *default*, not a refusal — which is why
clearing it is a three-day task and not a blocker.

**63 platforms and content assets, all URL- and licence-verified**, counted programmatically
across this file's tables (`UniTime` and `Timetablely` were restored in p894). **15 were restored
in `p896`** — four mobile clients, six proctoring tools, two Brazilian school systems, two CAS
clients and the Open edX analytics stack — after the shelf-vs-history diff showed they had been
deleted from this file by the 2026-11-18 cleanup rewrite without being listed as removals. All
re-measured today on both channels.

## 🆕 `p925` — the LMS tier re-opened by topic search, and the multi-tenancy gap closed

🔴 **`p924` recorded "no new platform, and that is a measured result rather than an unsearched one."**
That verdict was correct *for the mandated vertical prose leg* and wrong as a statement about the
supply. `p925` ran the same leg — it returned the same vendor comparison page — and then ran
`topic:lms`, `topic:learning-management-system` and `topic:e-learning` against
`search/repositories`. **Eleven deployable platforms this base had never held came back.** Every
grant below was byte-read from `raw.githubusercontent.com` on 2026-11-19.

### 🟢 The one that closes a real gap

Every LMS in the table at the top of this file is either **copyleft** (Moodle GPL-3.0, Open edX and
Canvas AGPL-3.0, Chamilo and ILIAS GPL-3.0) or **permissive and single-tenant by design** (Artemis,
Kolibri, OpenOLAT). A studio standing up a platform that serves several client institutions from one
deployment has had nothing permissive to start from.

| Platform | Repo | Licence (byte-read) | ★ | Where it fits | AI layering seam |
|---|---|---|---|---|---|
| **TutorLoom** | https://github.com/pacewisdomhq/TutorLoom | **Apache-2.0** (11,362 B, `a89039268428`) | 98 | 🟢 **Self-hosted *multi-tenant* LMS** for training institutes and teams — course builder, trainer and student portals, progress tracking. Django 6 + DRF + React 🔵 **The first permissive multi-tenant LMS on this shelf.** | Django app boundary; DRF gives an agent a typed API without scraping a UI |
| **ibl.ai/lms** | https://github.com/iblai/lms | MIT (1,063 B, `f1269b7b2313`) | 88 | Skills-intelligence platform: competency tracking and credentialing rather than course delivery. Next.js 15 / React 19 / Tauri — ships as desktop **and** web | Competency graph is the primary object; the agent writes evidence against competencies, not grades against courses |
| **Tutors** | https://github.com/tutors-sdk/tutors | MIT (1,088 B, `4800b7fa4014`) | 125 | Course-as-filesystem reader, published to `tutors.dev` | 🟢 **No database** — an agent authors content by writing files |
| **HAXcms** | https://github.com/haxtheweb/haxcms-php | Apache-2.0 (11,362 B, `b662f44e55e8`) | 130 | A *universe of microsites*, PHP backend, no database, Lit web components; carries an **OpenSSF Scorecard** badge | Per-course or per-cohort sites generated and discarded on demand |
| **RELATE** | https://github.com/inducer/relate | **MIT/X Consortium** (1,145 B, `66ff89ebf05f`) | 439 | University courseware with git-versioned content and automatic grading; released on PyPI as `relate-courseware` | 🔴 Reported `NOASSERTION` by the search channel — see `agents/top.md` `925-F4`; the grant is permissive |
| **Feedbacksystem** | https://github.com/thm-mni-ii/feedbacksystem | Apache-2.0 (10,785 B, `65125d9e480b`) | 24 | TH Mittelhessen's personalised-feedback system — **EMEA**, institution-run | 🟢 **Published Helm chart on Artifact Hub** — the only row in this file with a packaged install path maintained by the authors |
| **pytogether** | https://github.com/SJRiz/pytogether | 🔴 **AGPL-3.0** (34,523 B, `0d96a4ff68ad`) — **RELICENCIADO** desde `MIT (1,073 B, 7d90ce36bb2a)` (`p1141`) | 262 | Browser-based collaborative Python IDE: real-time editing, shared drawing canvas, voice | Classroom coding an agent can observe with nothing installed on the student machine |

### 🔴 Copyleft platforms — real, deployable, and `DELIVERABLE — COPYLEFT` at best

Shelved so a later pass does not rediscover them and mistake them for permissive.

| Platform | Repo | Licence (byte-read) | ★ | Note |
|---|---|---|---|---|
| **LearnHouse** | https://github.com/learnhouse/learnhouse | **AGPL-3.0** (34,523 B, `8486a10c4393`) | 2,483 | The largest new LMS this pass. AGPL reaches network use — hosting it for a client is distribution. |
| **CourseLit** | https://github.com/codelitdev/courselit | **AGPL-3.0** (34,143 B, `281e174e4d5f`) | 1,304 | Course + digital-download commerce on the client's own domain; positioned against Teachable/Thinkific/Podia. The **commerce** tier this file has otherwise lacked. |
| **Claroline** | https://github.com/claroline/Claroline | **AGPL-3.0** (34,616 B, `9107f2ed4192`) | 349 | 🔴 **Search channel says `NOASSERTION`; the byte-read is canonical AGPL-3.0.** The false negative runs in *both* directions (`925-F4`) — this one would have been mis-shelved as permissive. |
| **ELMS:LN** | https://github.com/elmsln/elmsln | GPL-3.0 (35,193 B, `0e6d22ed58b6`) | 253 | Distributed learning network; same stable as HAXcms, different grant. |
| **course-tencent-cloud** | https://github.com/xiaochong0302/course-tencent-cloud | GPL-2.0 (`v2/LICENSE`, 18,092 B, `8177f9751321`) | 1,177 | 🟢 **APAC** — Chinese online-school / knowledge-payment system, Docker-deployed, explicitly free for commercial use *under GPL-2.0*. The paid-content billing model is the part the permissive tier has no answer for. |
| **Sensei LMS** | https://github.com/Automattic/sensei | GPL-2.0 (18,092 B, `8177f9751321`) | 599 | WordPress LMS, Automattic-maintained. Relevant only where the client estate is already WordPress. |
| **LifterLMS** | https://github.com/gocodebox/lifterlms | GPL-3.0 (35,141 B, `589ed823e9a8`) | 211 | Second WordPress LMS; course sales and content protection. |
| **UDOIT** | https://github.com/ucfopen/UDOIT | GPL-3.0 (35,147 B, `8ceb4b9ee5ad`) | 119 | 🟢 **Accessibility inspection for an LMS course** — scans a course, reports issues, explains the fix. University of Central Florida. 🔵 The only accessibility artefact on this base, and accessibility is a named line item in most public-sector education tenders. |
| **o365-moodle** | https://github.com/microsoft/o365-moodle | GPL-3.0 (35,147 B, `8ceb4b9ee5ad`) | 216 | Microsoft 365 / Entra plugins for Moodle. 🔵 Licence file **byte-identical** to UDOIT's — a control confirming both are canonical GPL-3.0. |

### 🔵 `p925` — verified and refused, with the reason recorded

| Repo | ★ | Why refused |
|---|---|---|
| https://github.com/CaviraOSS/PageLM | 2,070 | **"PageLM Community License"** — non-commercial only, and it defines commercial use to include any business or revenue-generating activity. A client engagement is excluded. |
| https://github.com/chadyi/StudyOnTV | 1,779 | **"Source Available — Personal Use Only"**; redistribution to third parties explicitly prohibited. |
| https://github.com/LearnPress/learnpress | 275 | 🔴 **No licence file on 18 probed paths.** `readme.txt` serves `200` — the WordPress convention of a `License:` header inside the readme. The grant is **unresolved by file**, so the row is not shelved. |
| https://github.com/Azure/Moodle | 186 | Not refused on the grant (MIT, 1,090 B, `91f7258203fd`) — it is **deployment tooling for Moodle**, so it belongs beside the Moodle row above rather than as a platform of its own. Worth knowing it exists before anyone rebuilds it. |

## 🆕 `p926` — two agent-native platforms, and the one honesty test that separates them

Both came out of the `p926` topic backlog, both are **Apache-2.0** with the grant byte-read, and
both are **early**. They are shelved together because the contrast between them is the reusable
lesson: a permissive licence and a recent push say nothing about whether a thing exists.

| Platform | Repo | Licence | What it is | Read it as | Region |
|---|---|---|---|---|---|
| **LEA — Learning Engagement Assistant** | https://github.com/tep00018/LEA-platform | **Apache-2.0**, byte-read `main/LICENSE.txt` (11,378 B, `sha256₁₂ d17f7fd47c98`) — 🔵 note the path: `LICENSE.txt`, which an 8-path probe keyed to `LICENSE` alone will miss | Tri-modal agentic STEM tutoring — **Chat** (course-grounded Q&A), **Tutor** (guided instruction with adaptive scaffolding) and **Quiz** (dynamic assessment with difficulty calibration) — over **knowledge-component modelling** with hierarchical objectives and mastery tracking, grounded by RAG in course materials. Scaffolding adjusts on **cognitive load** in real time. | 🟢 **A reference architecture with a thesis behind it:** MSc, Teri Rumble, **Abertay University**. 🟡 **Read the data-availability note before scoping:** institutional course materials, knowledge-component models, vector stores and real-course evaluation data are **not released**. What ships is one open course (`AIML101`, built from MIT-licensed material) and a synthetic `DEMO101`. So the *architecture* transfers and the *content and evaluation* do not — which is the normal state for university work and is stated plainly here, unlike most. A companion repo `tep00018/LEA` carries the same system. | EMEA — UK (Scotland) |
| **Noggin** | https://github.com/Noggin-Labs/Noggin | **Apache-2.0**, byte-read `main/LICENSE` (11,357 B, `sha256₁₂ c71d239df917`) | Adaptive learning platform designed around **neurodivergent learners** — "different minds, different strengths, different ways of understanding" — rather than retrofitted for accessibility. Invites accessibility reviews as a contribution category. | 🟢 **Shelved for its status discipline as much as its code.** Noggin publishes a three-state table — **Implemented / In development / Planned** — and names "the source code, tests, issues and release notes" as the authoritative reference for which is which. 🔴 **Created 2026-11-07 and 10 ★: this is a week-old project.** Treat it as a design to watch and a posture to copy, not a dependency. | Global |

🔴 **The contrast, and why it is in this file.** A third candidate from the same backlog —
`openaisolutions/AutodidactAI` (MIT, 12 ★, pushed 2026-11-12, created 2023) — passed every
mechanical gate this base applies and **is not software**: its own README calls it *"a proposed
AI-driven platform"* and *"currently a theoretical project"* offering *"a conceptual framework"*.
🔵 **Noggin and AutodidactAI are indistinguishable to a licence probe, a star count and a push
date.** They are told apart by one step — **reading what the repository says it is** — and a
platform that publishes an Implemented/Planned table is doing that work for you. **`926-R2`: before
a platform row is written, quote the repository's own claim about its implementation state.**

## 🆕 `p928` — the vertical tier is **closed**, and that is now a measurement rather than an impression

🔴 **No new deployable platform exists in 21,238 repositories.** `p928` sharded the topic channel
on the star axis to remove the 100-row page cap (`928-F1`), including the two legs where school
platforms actually live — **`topic:student-management` (1,651)** and **`topic:moodle` (2,390)**.
Filtering the 20,203 unheld rows for platform-grade descriptions (school management, student
information system, LMS, enrolment, admissions, attendance, timetabling, campus) returned **212
candidates**. 🔴 **The largest was 37 ★; below it the list is coursework, prototypes and personal
tools** — `teststudio` (8 ★, "prototype"), `EduTrack` (5 ★), `sam-lms` (4 ★),
`Student-Management-System` (3 ★), `campuscore-API` (2 ★).

🟢 **So the platforms already in this file — Moodle, Open edX, Canvas, OpenEduCat, Frappe Education,
Sakai, Kolibri, BigBlueButton, H5P — remain the complete deployable set**, and a nine-fold
widening of discovery did not add one. For an engagement this is good news stated plainly: **the
build-versus-adopt question at the platform layer has a settled answer**, and the work is the AI
layer on top, which is what every pattern in `compose/patterns.md` assumes.

### 🔵 What the channel *did* contain: 136 personal LMS clients, 127 of them under three stars

The sweep surfaced a dense stratum of **Canvas and Moodle client-side tools** — `canvas_syncer`
(Rust, async file sync), `canvas-pull`, `CanvasBar` (macOS menu bar), `canvas-today` (Linux/Windows
desktop widget), `Moodle-Offline`, `gulms` (terminal LMS client), `uab-campus-mcp` and
`MUSTer_MCP` (MCP servers onto campus systems), `sjtu-qq-bot`. **136 unheld, permissive, live
repositories match; 127 have two stars or fewer.**

🔵 **This is `intel/trends.md` `T30` measured instead of inferred.** The LMS-to-agent bridge really
is being built per-institution on the user's own credentials, by one person, at a scale this base
had only sampled. **Its commercial reading is unchanged and now better supported:** these tools
prove the *seam* is reachable without procurement, and their uniform tininess proves **none of them
is a dependency you can adopt**. Build the bridge as part of the engagement, using these as design
references — `P53` is the pattern, and `artevelde-uas/canvas-lms-app` and `dbosk/canvaslms` remain
the two rows in this base solid enough to actually build on.

🔴 **One category warning for anyone designing assessment on these platforms.** The same sweep
returned three permissively licensed **LMS auto-solvers**: `Gavri-dev/kAIhoot` (MIT, 14 ★, Kahoot
auto-answer extension), `QuercusAlba15924/moodle-tampermonkey-auto-solver` (MIT, 8 ★, Gemini-driven
Moodle solver) and `bsuryaprakash06/Moodle-Quiz-Automation` (MIT, 3 ★, Playwright). They install in
minutes and target exactly the quiz surfaces these platforms ship. **An in-browser quiz on any
platform in this file cannot be the graded artefact** — that is `P55` (integrity by architecture),
and these three URLs are the reason.


## 🆕 `p927` — a Brazilian state university's own academic system, and Canvas you can actually stand up

Two rows from the 35-leg topic sweep (`agents/trending.md` `927-F1`), grants byte-read 2026-11-19.

| Platform | Repo | Licence (byte-read) | Where it is strong | AI layering seam |
|---|---|---|---|---|
| **Harpia** | https://github.com/uemanet/harpia | **MIT** (`LICENSE@main`, 1,063 B, `sha256₁₂ afa9cfe1dcb6`) | 🟢 **The academic system of Universidade Estadual do Maranhão** — a Brazilian **state** university — open since **2017-12-21** and still pushed (2026-11-15), 28 ★. 🔵 **This is the row that corrects `926-G2`.** That pass measured eleven Spanish- and Portuguese-language rows, found none permissively licensed, and published *"the default licence state is no licence at all"* as a fact about LATAM. It was a fact about one leg list. 🟢 **The corrected claim is more useful to a studio:** LATAM permissive supply is concentrated in **institutional** software — a public university's own registrarial spine, maintained for nine years — and not in the general-purpose tutor, where `p904` measured a 6 ★ ceiling. | Registrarial data under a permissive grant is exactly what `compose/patterns.md` **P12** needs and has been scoping against `UniTime` alone. Pair it with the BNCC curriculum cluster in `repos/foundations.md` for a Brazil engagement that is permissive end to end. |
| **Canvas LMS, dockerised** | https://github.com/ahamana/canvas-lms-docker | **MIT** (`LICENSE@main`, 1,071 B, `sha256₁₂ 21ba971d464e`) | Self-hosted **Canvas** configuration, 21 ★, created 2022-12-20, pushed 2026-11-19. 🔵 `instructure/canvas-lms` is **AGPL-3.0** and notoriously heavy to stand up; this is the MIT-licensed *deployment* of it. **The container recipe is not a derivative work of the LMS**, which is why the grants differ and why this row is usable in a closed engagement even though what it deploys is not. | Stand up a throwaway Canvas, attach `vishalsachdev/canvas-mcp` or `boyuchengz/canvas-mcp` (both MIT) and demo against a real gradebook instead of a mock. This is the missing first step of `compose/patterns.md` **P26**. |

🟡 **`mrlvsb/kelvin`** (MIT, 35 ★ — **VŠB–TU Ostrava's production code examinator**) is the third
deployable system from this sweep; its full row is in `repos/foundations.md` under the
delivery-format tier, because it is used as a component more often than as a platform.


## What you inherit when you deploy one of these — measured `p905`

A vertical platform is chosen on features and deployed with its dependency tree. This section records
the second half, byte-read from each platform's manifests on its real default branch.

| Platform | Licence | Direct deps you take on | Rebuildable from its manifests? | Third-party grants disclosed? |
|---|---|---|---|---|
| **Moodle** | GPL-3.0 | **316 resolved** composer packages + 73 npm | 🟢 yes (`composer.lock`) | 🔴 none |
| **Open edX** (`openedx/openedx-platform`) | AGPL-3.0 | **311** Python | 🟢 **yes — 311/311 exactly pinned** | 🔴 none |
| **Canvas LMS** | AGPL-3.0 | **348** npm + gems | 🔴 no lockfile on paths read | 🔴 `COPYRIGHT` is its own AGPL notice |
| **Sakai** | ECL-2.0 | **272** Maven modules | 🟡 Maven resolution | 🔴 none |
| **OpenOLAT** | Apache-2.0 (byte-read, see below) | **183** Maven dependencies | 🟡 Maven resolution | 🔴 none |
| **Gibbon** | GPL-3.0 | **355 resolved** composer packages | 🟢 yes (`composer.lock`) | 🔴 none |
| **OpenEduCat** | LGPL-3 (addon manifest) | **5 Odoo core modules** (`board`, `hr`, `web`, `website`, `contacts`) | n/a — inherits Odoo | 🔴 none |
| **Odoo** (`20.0`) | LGPL-3.0-only | **60** Python | 🔴 unpinned | 🔴 `COPYRIGHT` names zero deps |
| **Tutor** (Open edX distro) | AGPL-3.0 | **28** Python | 🟡 partial | 🔴 none (`dependabot.yml` only) |

🔵 **Two practical consequences for an engagement.**

1. **The licence answer a client's procurement office wants is not in any of these repositories.**
   Not one of the nine discloses the grants of what it bundles, while Moodle and Gibbon alone resolve
   316 and 355 packages. Budget a dependency-grant scan (`scancode-toolkit`, Apache-2.0 — retrieved
   for this purpose at `p531`) as a **named first-week task**, and say so in the proposal rather than
   answering it during an audit.
2. **Rebuildability differs by platform and decides the exit clause.** Open edX, Moodle and Gibbon
   can be handed over as a pinned artefact. Canvas, Odoo and the two flagship tutors cannot, from
   their manifests alone — the lockfile is work the studio does, and it belongs in the estimate —
   scoped as `compose/patterns.md` **P24**.

### OpenOLAT's Apache-2.0, byte-read for the first time (`p905`)

OpenOLAT is this base's main recommendation for a client who needs a **proprietary derivative** of a
full LMS, and its grant had never been read. `master/LICENSE` is **10,982 B**
(`sha256₁₂ 6dbc5b605ed0`) against canonical Apache-2.0 at **11,358 B** (`cfc7749b96f6`).

- 🟢 **All nine numbered sections present and verbatim** — every operative grant (§2 copyright,
  §3 patent, §4 redistribution, §5 contributions) plus §6–§9. **Verdict Apache-2.0 holds; the
  recommendation stands, now on evidence.**
- 🔴 `END OF TERMS AND CONDITIONS` is **absent** and the APPENDIX is removed; two
  **"Additional license statement"** provenance paragraphs (University of Zurich / OLAT Zentrum;
  frentix GmbH / OLAT 7.1) take their place. They grant nothing and restrict nothing.
- 🔴 **Say both of these before a legal review, not after.** A scanner hashing `LICENSE` against
  canonical Apache-2.0 will flag it, GitHub's own detector already reports `NOASSERTION` for exactly
  this reason, and a reviewer meeting the words *"Additional license statement"* inside a licence
  file will stop and ask.

## Restored in `p908`, plus `p907`'s deferred appliance row

🔴 This file carried **280 distinct repository addresses into the `2026-11-17` (`p871`) rewrite and
89 out** ([`delivery-attrition.2026-11-19-p908.tsv`](../evidence/delivery-attrition.2026-11-19-p908.tsv)).
Four of the rows below were named in trending-log promotion claims pointing at
`verticals/solutions.md` and were absent from it. The fifth is the row `p907` measured and explicitly
deferred. Grants byte-read in `p908`.

| Platform | Repo | Licence (byte-read) | ★ | Last push | Where it is strong | AI layering seam |
|---|---|---|---|---|---|---|
| **Apache OpenMeetings** | https://github.com/apache/openmeetings | **Apache-2.0** (`50,907 B`) | 691 | 2026-11-16 | Self-hosted **live classroom**: rooms, whiteboard, polls, recording. Apache-governed, so the licence will not move | 🟢 The **recording** is the seam: transcript → per-student summary → assessment items. Permissive end to end, which no other live-classroom row in this file is. 🔵 SPDX reports `NOASSERTION`; the `50,907 B` payload opens *"Apache License"* |
| **Open TutorAI (CE)** | https://github.com/Open-TutorAi/open-tutor-ai-CE | **BSD-3-Clause** (`1,531 B`, three numbered conditions read) | 119 | 2026-06-26 | Avatar-fronted tutoring platform, Community Edition | Pedagogy and persona are configuration, so the seam is the model backend. 🟡 Last push `2026-06-26` — **five months quiet**; verify maintenance before it anchors a build |
| **ClassroomIO** | https://github.com/classroomio/classroomio | 🔴 **AGPL-3.0** (`34,523 B`) | 1,750 | 2026-11-18 | Customer-training / academy platform — the *corporate* academy shape, not K-12 | 🔴 **AGPL is network copyleft: hosting a derivative as a service triggers the source obligation.** Usable as a deployed platform, unusable as the base of a closed product |
| **FenixEdu Academic** | https://github.com/FenixEdu/fenixedu-academic | 🔴 **LGPL-3.0** (`7,652 B`) | 175 | 🔴 **2023-06-14** | A full open **SIS** — degrees, enrolment, curricular plans — built and run at IST Lisbon (EMEA 🇵🇹) | 🔴 **Three and a half years without a push.** Filed as a *reference data model* for European registrarial structure, **not as a deployment target**. The honest use is reading its domain model, not running it |
| **TurnKey Canvas** | https://github.com/turnkeylinux-apps/canvas | 🔴 **no licence file** (`README.rst` `200`; Canvas itself is AGPL-3.0) | 13 | 2026-11-16 | Pre-built **Canvas LMS appliance** — the fastest path to a running Canvas for a demo or a pilot | 🟡 The appliance *build scripts* carry no grant; the platform it installs is AGPL. Fine for a time-boxed evaluation environment, not a distribution base. **`p907` measured and deferred this row; `p908` read it and files it with the licence gap stated** |

🔵 **Why `terracotta` is in [`repos/foundations.md`](../repos/foundations.md) and not here.** Its
promotion claim named both files. It is an **LTI tool that runs randomised controlled trials inside
someone else's LMS** — it is instrumentation for proving an intervention worked, not a platform a
client would deploy as their learning environment. One row, in the file where an engagement would
actually look for it.

## Who actually buys this in EMEA — measured `p909`

A platform shortlist is only useful if it is pointed at the buyer, and for Europe this base had
named **no** buyer and **no** vendors. `p909` closes that with a denominator and a named cohort.

🔵 **The buyer is national, not the school.** An analysis of **390 public AI-in-education tenders
across 25 countries** finds **central government ran 124** of them; **individual schools, school
trusts and colleges ran 11**. A platform strategy aimed at per-school procurement in Europe is
aimed at roughly 3% of the public money. 🟡 Two independent searches carried this figure; no
primary source could be fetched (see below).

🟢 **The UK is the concrete, named instance — and it ships an open specification.** The **AI
Tutoring Tools Pioneer Programme** (Find a Tender notice `056738-2026`) awarded **8 contracts of
£300,000 each**, £2.4m in total, to **Medly AI, Zero Gravity Tech, Learn Anything Education,
Flint, Pearson Education, ElevenLabs, Eedi and Google UK**. Scope: **Years 9–10**, English, maths,
science and modern foreign languages, aimed at pupils from underrepresented backgrounds. Awards
summer 2026; national availability is a **2027 ambition, not a deadline**.

🔵 **The clause that matters for a studio: the standard co-designed under these contracts is owned
by DSIT/i.AI and will be shared with the wider market.** That is a public tutoring specification
arriving ahead of the products that must meet it — the same position `T9` describes, where the
buyer writes the spec and the integrator who read it first wins. 🟡 **One secondary source reports
six winners from 53 applications** instead of eight awards; the eight-award figure comes from the
tender notice's awardee listing and is the one carried here. The conflict is recorded, not
resolved.

🔴 **Two EMEA programmes that did *not* survive corroboration, and are therefore not platform
rows.** Poland's AI-lab framework (**12,000 kits** — 8,000 primary, 4,000 secondary — six
suppliers, early 2026) and France's **P2IA** (six AI services tested in classrooms since January
2026) each appeared on **one** source and **failed a second, targeted search that returned nothing
on either**. They are open leads, with the failed query recorded so the next pass does not
re-derive the absence.

🔴 **Channel limit, stated plainly.** `WebFetch` failed DNS (`ENOTFOUND`) on every primary source
tried this pass — `lumination.ai`, `algoritmos.uniandes.edu.co`, `acento.com.do` — because those
hosts are outside this session's allowed network domains. **No primary-source channel existed**,
so every figure in this section rests on search snippets and is labelled with how many
independent searches carried it. Nothing here was promoted to a table row.

## National-examination delivery platforms — added `p910`

🔵 **Why these are here and not in `repos/foundations.md`.** They are *applications a client can
stand up*, not libraries to compose with. 🔴 **And the honest framing first: this is the weakest
platform tier in this file.** `p910` measured the national-exam channel across 14 markets and
found **no SIS, no LMS and no exam platform of institutional scale** — 255 live repositories,
63.9% with no `LICENSE` at all, 46% with zero stars (see [`repos/trending.md`](../repos/trending.md)
`p910`). The four rows below are the permissive applications that exist. They are small. Their
value is that the **national exam format is already encoded in them**, which is the part a studio
would otherwise spend a discovery phase reconstructing.

| Platform | Repo | Licence (byte-read `p910`) | ★ · last push | Where it is strong | AI layering seam |
|---|---|---|---|---|---|
| **hanabira.org** | https://github.com/tristcoil/hanabira.org | 🟢 **MIT** — `main/LICENSE`, 1,061 B, `sha256₁₂ fb81a218ce1c` | 436 ★ · 🔴 2025-03-26 | **Self-hostable Japanese *and* Korean learning portal**: vocabulary, grammar, reading, spaced review. Self-hosting is a stated goal, so the deployment story is already written — and it covers **two** national-exam markets (JLPT, TOPIK) in one codebase. | 🟢 The grammar and reading surfaces are where a tutor agent attaches; the review scheduler is where `fsrs4anki`'s FSRS-6 replaces whatever is built in. 🔴 **20 months idle** — treat as a fork base and budget the upgrade, not as a maintained upstream. |
| **cat-snbt-skd** | https://github.com/DeJavi08/cat-snbt-skd | 🟢 **MIT** — `main/LICENSE`, 1,077 B, `sha256₁₂ e6e7edb3e2b8` | 1 ★ · 2026-09-03 | **CAT (Computer-Assisted Test) simulator for Indonesia's SNBT/UTBK *and* the CPNS civil-service SKD** — the two highest-stakes exams in the country, in one delivery engine with the real timing and scoring rules. | 🟢 The item bank is the seam: keep the CAT engine, feed it generated items, and add explanation generation on review. 🟡 1 ★ — adopt the **exam-rule encoding**, expect to rewrite the UI. |
| **DSE-ICT-Master** | https://github.com/SISUBEN/DSE-ICT-Master | 🟢 **MIT** — `main/LICENSE`, 1,065 B, `sha256₁₂ c20159ff7a53` | 1 ★ · 🔴 2025-12-17 | **HKDSE ICT** study platform with paper-structured practice. Hong Kong's co-termed ceiling is 17 repositories; this is the one with a grant and a platform shape. | 🟢 Subject-scoped, so it is a template: the DSE paper structure generalises across subjects once the item source is swapped. |
| **BillyStreet HKDSE Math Mock** | https://github.com/Goodbilly/BillyStreet-HKDSE-Math-Mock-Platform | 🟡 **MIT grant text, 1,059 B, `sha256₁₂ cd35957e7f35` — but the copyright holder line reads `GitHub, Inc.`** (`910-G2`) | 0 ★ · 🔴 2025-11-17 | **HKDSE Mathematics Paper 1 / Paper 2 mock platform** — the exam's two-paper split encoded in the delivery flow. | 🟡 The grant is MIT and the named licensor is a company that does not own the work — an unedited template default. Usable in substance; **expect counsel to stop on it**, so get the holder line corrected upstream before it goes into a client build. |

🔴 **Barred, and named so the absence is not read as coverage.** Jordan's most complete Tawjihi
platform ([`jacoubsmairat/TawjihiQuiz`](https://github.com/jacoubsmairat/TawjihiQuiz) — full
question-bank management) carries **no licence file**, and neither do the two Malaysian KSSM
applications. Singapore's machine-readable **MOE 2021 Primary Mathematics syllabus**
([`davidzbot/singapore-primary-math-syllabus`](https://github.com/davidzbot/singapore-primary-math-syllabus))
is **CC BY-NC 4.0** while GitHub's field says `NOASSERTION` — **NonCommercial, so it is barred from
a paid engagement**, and the syllabus spine must be re-authored (`compose/patterns.md` **P29**).

## National-examination delivery — the CBT tier, added `p911`

🔵 **Why this section exists next to `p910`'s**: `p910` added national-examination *platforms* from
the APAC/EMEA-UK terms. This is the **computer-based-testing delivery** tier from the six markets
`906-G2` named, and it is concentrated almost entirely in **Nigeria** — because Nigeria is the one
market in this pass with a **dated national CBT transition** behind it (WAEC and NECO to full
computer-based WASSCE, objective *and* essay, reported for May–June 2026; `intel/market.md` EMEA).

| Platform | Repo | Licence | ★ | Last push | What it is |
|---|---|---|---|---|---|
| **cbt-app-updates** | https://github.com/Kirchhoff-dev/cbt-app-updates | 🟢 MIT (1,071 B · `9f194f984482`) | 1 | **2026-11-14** | **Offline** JAMB, WAEC and Post-UTME CBT simulator spanning 30+ subjects. 🟢 **Offline is the feature, not a limitation**: the CBT-centre proprietors' own objection to Nigeria's transition is the cost of networked computers in schools, so an offline-capable simulator is aimed at the actual constraint. Pushed five days before this pass. |
| **TTL_CBT** | https://github.com/idrismukthar/TTL_CBT | 🟢 MIT (1,087 B · `30062651a966`) | 1 | 2026-01-09 | School examination platform for **termly internal** exams rather than the national board. 🔵 **The institutional rung below the board** — a school's own assessment cycle is where a studio can deliver without a ministry procurement, and it is the same software shape. |
| **cbt-app** | https://github.com/Toochidennis/cbt-app | 🟢 MIT (1,073 B · `093eb2efcb60`) | 1 | 2026-01-10 | JAMB CBT **desktop** application. 🟡 Carried as the third independent Nigerian implementation of the same requirement — three permissive CBT codebases from one market is a signal about demand, not about quality. |
| **SIMIC** | https://github.com/Dramoscuello/simic | 🟢 Apache-2.0 (11,357 B · `c71d239df917`) | 2 | 2026-07-23 | Open-source platform for **generating, administering and analysing** assessments (Spanish). 🟢 **The most complete LATAM assessment platform this KB has found**, and it covers the full item lifecycle rather than practice delivery alone. 🔵 Pairs with `theteacherbot/ICFES-Exam-Engine` (`agents/top.md`) as generator plus delivery for a Colombian engagement. |

🔴 **What is not here, stated so a later pass does not re-search it:** **no board-grade examination
delivery or marking platform** was found under any licence for WAEC, NECO, KNEC, PAES, EXANI or the
Abitur. The four rows above are **candidate simulators and an assessment platform**; the
national-delivery tier is a **build**, and that is the finding rather than a gap in the search
(`911-G1`).

## The examination boards themselves — measured `p912`, and they are registered and empty

`p911` added the national-examination **delivery** tier above and registered `911-G1`: no
board-grade examination delivery or marking platform exists under any licence. `p912` probed the
boards directly, because a board that publishes its own platform would be the thing to adopt.

| Board | Market | GitHub namespace | Public repositories | What a studio should read into it |
|---|---|---|---|---|
| **WAEC** — West African Examinations Council | Nigeria, Ghana, Sierra Leone, Gambia, Liberia | 🟢 exists | 🔴 **0** | The board running the WASSCE's move to full CBT with essay components in 2026 (`intel/market.md` EMEA) publishes **nothing**. The CBT tier serving it is entirely third-party and permissive — four independent Nigerian implementations in `p911` — so **integration is with a board that has no public interface**. |
| **NECO** — National Examinations Council | Nigeria | 🔴 taken by an unrelated account | 🔴 n/a | `github.com/neco` is a Ruby PBX and ticketing shop last touched in 2010. A probe that trusted the search index would have reported **5 repositories** for Nigeria's examinations council. |
| **NABTEB** — National Business and Technical Examinations Board | Nigeria | 🟢 exists (as `NabTeb`) | 🔴 **0** | The technical-and-vocational board, named here for the first time in this KB: same posture. |
| **JAMB** — Joint Admissions and Matriculation Board | Nigeria | 🟢 exists, indexed | 🔴 **0** | `edunelsonit/Jambora` (Apache-2.0) in `agents/top.md` is a **third party** building for JAMB, not JAMB building. |
| **KNEC** — Kenya National Examinations Council | Kenya | 🟢 exists | 🔴 **0** | Kenya's `KNEC` examination-management system in `p911` was a **live and ungranted third-party Django build**, and the board itself publishes nothing — so the licence-request candidate `p911` named has no upstream to defer to. |
| **CENEVAL** — Centro Nacional de Evaluación para la Educación Superior | Mexico | 🟢 exists | 🔴 **0** | Reinforces `p911`'s Mexico finding from the other side: Mexico's examination supply is one student repository **and** its evaluation centre publishes nothing. |
| **DEMRE** | Chile | 🔴 taken by an unrelated personal account | 🔴 n/a | `github.com/demre` holds a Next.js site template, a movie app and a profile config. Chile's PAES supply is `matmiidu/paes-ensayos` (MIT) and nothing from the body that sets the examination. |
| **UNEB** — Uganda National Examinations Board | Uganda | 🟡 ambiguous | 🔴 1, idle since 2014 | A single `0 ★` `unhackthon` repository. Treat as unclaimed. |

🟢 **The commercial reading is the opposite of discouraging.** Every board in the table has either
claimed its namespace or had it claimed by someone else, and **not one has published a platform,
an API client, a question schema or a results format**. There is no incumbent open artefact to
displace and no board-published interface to conform to, which means the integration surface is
defined by whoever builds it first — and `compose/patterns.md` **`P30`** scopes that build.
🔴 **The risk is the mirror image**: with no published schema, every CBT implementation in `p911`'s
Nigerian cluster is integrating against an **undocumented** target, so portability between boards
cannot be assumed and should be priced. Evidence:
`evidence/p912-board-owner-channel.2026-11-19-p912.tsv`.


### 🔴 Re-measured in `p913` with a committed classifier — and four of the eight cells above were not supportable

`912-G2` registered the instrument this section needed: an owner's affiliation must be adjudicated
from its repositories' **payloads**, never from its name matching an acronym (`912-F4`). It is now
committed as **`ingest/p913-owner-affiliation.sh`** and it carries a negative control
(`zzqqxxnotanowner913zz`, a name chosen not to exist) that runs on **every** invocation; the script
refuses to emit if the control does not behave. Running it produced a correction to the table above.

🔴 **The owner channel has three states, not two, and `p912` published the wrong one for four
boards.** `gh api search/repositories -f q="user:X"` answers:

| Channel response | What it means | Reachable? |
|---|---|---|
| **HTTP 422** `Validation Failed` — *"the listed users and repositories cannot be searched either because the resources do not exist **or** you do not have permission to view them"* | X does **not** exist, or is invisible to this token. **Not** "registered and empty." | 🟢 yes — p913's negative control returns exactly this |
| **HTTP 200**, `total_count` **0** | X **exists** and publishes nothing. *This* is "registered and empty." | 🟢 yes — `jamb`, `moe-ethiopia` |
| **HTTP 200**, `total_count` **N>0** | X exists and is occupied → adjudicate the payloads | 🟢 yes — `moodle` (12), `neco` (5), `demre` (4) |

| Board | `p912` published | `p913` measured | Verdict |
|---|---|---|---|
| **WAEC** | 🟢 exists / 0 repositories | **HTTP 422** | 🔴 `ABSENT-OR-INVISIBLE` — **not established as registered** |
| **NABTEB** (`NabTeb`) | 🟢 exists / 0 repositories | **HTTP 422** | 🔴 `ABSENT-OR-INVISIBLE` |
| **KNEC** | 🟢 exists / 0 repositories | **HTTP 422** | 🔴 `ABSENT-OR-INVISIBLE` |
| **CENEVAL** | 🟢 exists / 0 repositories | **HTTP 422** | 🔴 `ABSENT-OR-INVISIBLE` |
| **JAMB** | 🟢 exists, indexed / 0 | **HTTP 200, `total_count` 0** | 🟢 `REGISTERED-EMPTY` — **the only board whose "registered and empty" cell was supportable** |
| **NECO** | taken by an unrelated account | **HTTP 200 / 5**, 2 READMEs read, **0 of 10** domain terms in metadata or prose | 🟢 `OCCUPIED-UNRELATED` — confirms `p912` |
| **DEMRE** | taken by an unrelated account | **HTTP 200 / 4**, 2 READMEs read, **0 of 10** | 🟢 `OCCUPIED-UNRELATED` — confirms `p912` |
| **UNEB** | 🟡 ambiguous, 1 idle repository | **HTTP 200 / 1**, **0 READMEs readable**, 0 of 10 | 🟡 `OCCUPIED-UNRELATED`, **on metadata alone** — the instrument reports `readmes_read=0`, so the absence claim here rests on the description and topics only |
| `moe-ethiopia` (ministry, not a board) | 0 repositories (`intel/market.md`) | **HTTP 200 / 0** | 🟢 `REGISTERED-EMPTY` — `p912`'s cell was right |
| `NEAEA` (Ethiopia's examinations agency) | "does not resolve as an owner at all" | **HTTP 422** | 🟢 confirms `p912` |

🔴 **How this got published, and it is the part worth carrying.** `p912` **used the distinction
correctly in one file and conflated it in another, in the same pass.** `intel/market.md` says
*"`moe-ethiopia` resolves on the search index with `0` repositories; `NEAEA` does not resolve as an
owner at all"* — that is exactly the 200/0-versus-422 distinction, applied correctly. The table
above then recorded `🟢 exists / 0 public repositories` for four boards that return **422**.
🔵 `gate-shelf-consistency` could not catch it because that gate compares **licence** cells across
files; **owner-state cells are not gated at all**. Registered as `913-G2`.

🔴 **`p912`'s named second owner channel does not work here, and it fails in the worst possible
shape.** `p912` records *"plain HTTPS GET of the GitHub profile page"* as a second, independent
owner channel. In this environment the session's git proxy answers **every** `github.com/<anything>`
with an identical **403** JSON body (`"sessions are bound to their configured repositories"`), 249
bytes — for `moodle`, for `waec`, and for the nonexistent control alike. 🔵 **A channel that returns
one answer for every input corroborates nothing**, and because the body is well-formed JSON rather
than a transport error it reads like a result. It must not be cited as a second channel in this base
again.

🟢 **The commercial reading changes, and in a direction that matters.** `p912` concluded that *"every
board in the table has either claimed its namespace or had it claimed by someone else."* Measured:
**three** are demonstrably occupied by unrelated parties, **one** (JAMB) is demonstrably registered
and empty, and **four are not established as registered at all.** Two consequences:
🔴 **An unregistered namespace for a national examination board is an impersonation exposure**, not a
neutral fact — a studio building a board-facing integration should expect to advise the board to
claim it, and should not publish under a name that implies board endorsement. 🔵 **And there is no
intent signal to read**: "the board registered a namespace" was the closest thing this section had
to evidence of institutional intent, and for four of the five it is withdrawn. The conclusion that
**there is no incumbent open artefact to displace** survives intact and is now better supported, not
worse. Evidence: `evidence/p913-owner-affiliation.2026-11-19-p913.tsv`,
`evidence/p913-owner-ethiopia.2026-11-19-p913.tsv`.

## Commercial-LMS seams — re-measured `p914`, and the D2L seam is closed

The table earlier in this file records, for each commercial LMS a client may already run, the open
bridge that exists against it. One of those rows was the weakest in the file: D2L Brightspace's
only bridge was `GuanmingQiao/POLITEMALL-MCP`, a **two-system, Singapore-specific** adapter.

| Platform | Open source? | Seam as at `p914` |
|---|---|---|
| **D2L Brightspace** | 🔴 No — commercial | 🟢 **Closed this pass.** https://github.com/RohanMuppa/brightspace-mcp-server — **MIT** (`main/LICENSE`, 1,068 B, `sha256₁₂ 047079fbd491`), 68 ★, pushed 2026-11-18, TypeScript. States it works with **any** school rather than one tenant. `POLITEMALL-MCP` remains the better reference for a *Singapore* engagement because it already speaks to two national systems. |
| **Canvas** | 🔴 No — commercial for the hosted product; `instructure/canvas-lms` is AGPL-3.0 | Unchanged — `vishalsachdev/canvas-mcp` (MIT, 334 ★) and `boyuchengz/canvas-mcp` (MIT, 118 ★), plus `SonAIengine/ku-portal-mcp` (MIT, 13 ★, added `p914`) which speaks Canvas **and** a Korean campus portal in one server |
| **Blackboard (Ultra / classic)** | 🔴 No — commercial | Unchanged — `andrsnrua/universidad-pacifico-mcp` (ISC), `bolgerru/blackboard-mcp` |
| **PowerSchool** (SIS) | 🔴 No — commercial | Unchanged — `cculb/schoolconnect` (MIT), parent-facing only |
| **Moodle** (self-hosted, GPL-3.0 — listed here for the plugin estate, not as a commercial product) | 🟢 Yes | 🆕 `Berserk-hub150/moodle-ai-skill-navigator` (**GPL-3.0**, 279 ★) and `saylordotorg/moodle-local_ai_course_assistant` (**GPL-3.0**, 21 ★, published by Saylor Academy). Both copyleft — correct for a Moodle plugin, and both therefore outside a closed deliverable. `SaadRahman01/claude-moodle-dev` (**MIT**, 42 ★) is the permissive piece: it is the *development* toolkit, not the shipped plugin |

🔵 **Why the D2L row matters more than its star count.** Brightspace is a North American and
Canadian higher-ed incumbent, and this base's North America leg has repeatedly recorded the buyer
as policy-driven and procurement-gated. A tenant-agnostic MIT bridge is the difference between
"we can demo against your LMS" and "we can demo against a Singapore polytechnic's". It is 68 ★ and
nine days from its last push — treat it as a credible starting point to be read, not as a
dependency to pin. See `compose/patterns.md` `P33`.

## The authoring tier as a deployable system — added `p915`

A client producing its own course content is running an authoring tool, and this file had no row
for one. Both halves of each pair were byte-read in `p915`.

| Platform | Repo | Licence | Where it is strong | AI layering seam |
|---|---|---|---|---|
| **Adapt** | https://github.com/adaptlearning/adapt_authoring | 🔴 **GPL** (byte-read, 35,140 B) | 🔵 **The largest open-source e-learning authoring tool there is** — 563 ★, plus its runtime `adapt_framework` at 636 ★. Responsive HTML course production with SCORM/xAPI output; widely used in corporate and public-sector L&D | Plugin architecture on the runtime; generate Adapt JSON course structures from a source corpus. 🔴 **No closed, branded derivative** — deploy-and-extend only. GPL-3.0 has no network-use clause (`913-F1`), so **serving** authored output is unaffected |
| **CourseCode** | https://github.com/course-code-framework/coursecode · https://github.com/course-code-framework/coursecode-desktop | 🟢 **MIT** both halves (1,069 B each) | 🟢 **The only permissively licensed authoring path measured in this base.** Course-as-code with a desktop editor and SCORM output | No layering needed on the licence side — it can be white-labelled outright. 🟡 **7 ★ and 5 ★, created 2026-02-12: a starting point that exists, not a mature upstream.** `P34` wires it up with that caveat in the recipe |

🔴 **Read this against `914-F5`, which is the reason the row exists.** H5P's runtime is GPL-3.0 and
**both of its editors carry no grant at all**, so an H5P *authoring* feature cannot lawfully be
shipped. Adapt and CourseCode are the two answers: Adapt if the deliverable may be copyleft and
capability matters, CourseCode if the deliverable must be closed. 🟢 `915-F3` also establishes that
the unlicensed-editor problem is **specific to H5P** — five authoring surfaces were measured in
`p915` and all five are licensed.

## The national-SIS bridge — one EMEA instance, added `p915`

| Repo | Licence | System it bridges | Note |
|---|---|---|---|
| https://github.com/QkeleQ10/Study-Tools | 🔴 **AGPL-3.0** (byte-read `p915`, `main/LICENSE`, **34,523 B** — 🟢 exactly `p913`'s measured true-AGPL byte count, a positive control) | **Magister**, the Dutch student information system | 32 ★, pushed 2026-11-08, Netherlands. A browser extension improving the SIS interface for students |

🔵 **Why it is in this file: it is `T30` against a *national SIS* rather than an LMS.** `T30`
describes the LMS-to-agent bridge being built per-institution on the **user's own credentials**,
needing no institutional consent. Every prior instance in this base bridged a *learning* platform.
This one bridges the system that holds grades and enrolment for a whole country's schools, built by
an individual, running in the student's browser. 🔴 **AGPL-3.0 and a browser extension is a real
constraint** — distribution triggers source disclosure — so this is a pattern to learn from, not a
component to bundle. 🟡 It is one instance; do not read a trend off it.

## Digital credentials and micro-credentialing — added `p916`, and the tier is an archaeological site

Micro-credentials are a live commercial category in every market report this base holds. The
open-source supply side is **not** live. `"open badge"` returns 347 repositories and the
stars-ranked head is uniformly Mozilla-era and self-declared dead.

🔵 **Prior art, stated first:** `p817` ran `learner credential wallet` (11) and
`open badges verifiable credential` (6), and this base holds `credential-lens` from that leg. But
**this file contained the string "Open Badges" zero times** before `p916`, so the tier has had no
deployable row — `916-R1`'s `logged-not-shelved` pathology again.

| Platform | Repo | Licence (byte-read) | ★ | Last push | State and AI seam |
|---|---|---|---|---|---|
| **Open Badge Passport** (community edition) | https://github.com/openbadgefactory/salava | 🟢 **Apache-2.0** (9,720 B, `sha256₁₂ e9852865aedf`) | 22 | 🔴 2020-10-02 | **The tier's only permissive platform**, from **Discendum, Finland** (**EMEA**, from README). Issue, earn, store and share badges with a public passport surface. 🟡 **Idle five years** — read it as a permissive *fork point*, which is exactly what a client needing a closed credential product has to do, because nothing else permissive is current |
| **Open Badges Platform** | https://github.com/gdgguadalajara/open-badges-platform | 🔴 **AGPL-3.0** | 9 | 🟢 **2026-08-31** | **LATAM — Guadalajara, Mexico** (from README). *"Sovereign, immutable and standard-compliant recognition."* 🟢 **The only actively-developed standalone open-source Open Badges platform this base can find, in any region.** AGPL-3.0, so deploy-and-extend or reference architecture — not white-label |
| **Open Badges for Moodle** | https://github.com/totara/openbadges | 🔴 GPL-3.0 | 26 | 🔴 2016-03-14 | Badge issuance wired into Moodle. Dead upstream, but the **integration shape** is the reusable part for a client already on Moodle |
| *(standard)* **Open Badges specification** | https://github.com/1EdTech/openbadges-specification | 🔴 **UNGRANTED AT FOUR LAYERS — re-probed `p917`.** No licence file (16 names × 3 branches), no grant header, no manifest field, and no licence section in the README | 206 | 🟢 **2026-11-13** | 🔴 **The specification the whole tier implements is actively maintained and carries no grant on GitHub.** `T25`'s licence trap, sitting on the standard itself. Implementing a published spec is not a derivative-work question, but **do not vendor this repository's text into a deliverable** |
| *(dead, recorded so they are not rediscovered)* | `mozilla/openbadges-badgekit` (123 ★, MPL-2.0, *"No Longer Maintained"*) · `mozilla/openbadges-discovery` (25 ★, MPL-2.0, *"INACTIVE"*) · `PRX/badges_engine` (37 ★, 🟢 **MIT CONFIRMED `p917` — the payload was found**, 1,048 B at `master/MIT-LICENSE`, a filename `p913`'s ladder did not carry; `916-F1` read it as *claimed, no payload* and the shelf's claim was right) · `openmichigan/open_badges` (25 ★, no licence file) · `mozilla/openbadges-backpack` (`NOASSERTION`, payload unresolved) | — | — | 2011–2020 | The Mozilla badging estate, in full |

🔴 **The delivery read, and it is a regional one.** For a **LATAM** engagement the live platform is
regionally authored, standards-compliant and AGPL-3.0 — an asset, and a sovereignty story a Mexican
or Colombian public client will recognise. For an engagement that needs a **closed** credential
product in **any** region there is nothing permissive and current: `salava` (Apache-2.0, 2020) is
the only permissive fork point that exists, and forking a five-year-idle Clojure codebase is a real
cost that belongs in the estimate. 🟢 For a client already on **Open edX**,
`openedx/frontend-app-learner-record` (AGPL-3.0, pushed 2026-11-16) is live and in-platform.

🔴 **The successor standard is not measurable yet.** `"verifiable credential" education` returns
**2** repositories; `p817`'s `open badges verifiable credential` returned **6**;
`learner credential wallet` returned **11**. Three shapes, three populations — and `916-F7` shows
query shape moves these numbers by orders of magnitude. **No count for the W3C VC education tier is
published here**, deliberately. `916-G4` registers the union measurement.

## The credential *infrastructure* under the badging tier — added `p917`

`p916` called the digital-credentials tier *"an archaeological site"* and it was right about the
**platforms**: the badging estate above is 2011–2020 Mozilla-era code with one live LATAM platform
and one permissive-but-idle Finnish one. `p917` discharged `916-G4` and found why that reading was
only half the picture. **The platforms are dead; the infrastructure beneath them is the most active,
most permissive tier in this base.**

| What a client asks for | Dead end to avoid | What `p917` shelved instead |
|---|---|---|
| *"issue verifiable diplomas"* | reviving `mozilla/openbadges-*` (MPL-2.0, *"No Longer Maintained"*) | `eu-digital-identity-wallet/eudi-srv-pid-issuer` + `eudi-lib-jvm-openid4vci-kt` (both Apache-2.0, official EU, pushed Nov 2026) |
| *"a wallet our learners install"* | building one from a badging platform | `procivis/one-wallet` or `wwWallet/wallet-frontend` (Apache-2.0 / BSD) — the second needs no app install |
| *"work on Android and iOS from one codebase"* | per-platform rewrites | `a-sit-plus/vck` — Kotlin Multiplatform, Apache-2.0, pushed 2026-11-19 |
| *"no jurisdiction decided yet"* | committing to an EU-specific stack early | `openwallet-foundation/multipaz` (Apache-2.0, 301 ★) — vendor-neutral, OpenWallet Foundation |

🔴 **The regional asymmetry is the commercial fact here.** In **EMEA** this is a *compliance*
conversation — Europass and eIDAS 2.0 give an EU institution a statutory reason to issue
machine-verifiable credentials, and the reference implementations are published by the European
Commission itself, so the build-versus-adopt question is already answered. In **North America**,
**APAC** and **LATAM** there is no equivalent mandate, so the same technology has to be sold on
employer-verification value instead, and the LATAM row above (`gdgguadalajara/open-badges-platform`,
AGPL-3.0, pushed 2026-08-31) remains the regionally-authored option. Full tier at
`repos/foundations.md`.

## Deployable systems from the paginated channel — added `p929`

Systems an institution could stand up and a studio could customise. All grants **byte-read** this
pass; none appears in `p928`'s haul.

| Platform | Repo | Licence | What it replaces | Notes |
|---|---|---|---|---|
| **Rexial** | https://github.com/TheCodeHeist-Coder/Rexial | MIT (byte-read `1,076 B`) | Kahoot, in the live-quiz slot | Host a live quiz, share a code, leaderboard moves as people answer; hosts upload their own question sets. 23 ★, pushed 2026-11-18. 🔴 **Read with `929-F2`:** two of the six auto-solvers exist specifically to defeat Kahoot, and an institution cannot change the mechanics of a product it does not run. Self-hosting the quiz surface is the only route to changing them. |
| **Quiz-LMS** | https://github.com/Gestusition/Quiz-LMS | MIT (byte-read `1,068 B`) | A small LMS with assessment built in | Role-based accounts, course and department management, question banks, timed quiz attempts, REST API. 🔵 Rare: **every major LMS in this file is AGPL or GPL.** |
| **AnkiBase** | https://github.com/Macro002/AnkiBase | MIT (byte-read `1,065 B`) | AnkiWeb / Quizlet hosting | Self-hosted Anki in browser, phone and desktop against a real Anki collection. 🟢 Makes the spaced-repetition tier deployable **inside** an institution rather than on a vendor's cloud — the student-data argument in one decision. |
| **Findle** | https://github.com/alexmodrono/Findle | Apache-2.0 (byte-read `11,353 B`) | The LMS web UI, for course materials | Mounts **Moodle and OpenLMS natively into macOS Finder** via the File Provider API; SQLite metadata cache, placeholder files hydrated on open. 19 ★. 🔵 A delivery surface nothing else in this base occupies: **the LMS as a filesystem**. |
| **study-assistant** | https://github.com/neuronection/study-assistant | Apache-2.0 (byte-read `10,173 B`) | A hosted study platform | Local-first workbench: PDFs, scans and notes → courses, quizzes, flashcards; desktop or browser, files never leave. Pushed 2026-11-19. |
| **ists** | https://github.com/aimerfeng/ists | MIT (byte-read `1,067 B`) | Commercial IELTS prep platforms | Single-user IELTS "learning operating system": vocabulary, practice, mock exams, analytics, AI coaching. 🔵 **High-stakes language certification — a segment this base had no permissive system for.** Single-user today; multi-user is the fork. |
| **PDFtoAudio** | https://github.com/Codexia-afk/PDFtoAudio | MIT (byte-read `1,067 B`) | Commercial document-accessibility services | PDFs, DOCX and eBooks → neural audiobooks, two-host AI podcasts, sentence-synchronised playback. 🟢 **Accessibility is a statutory procurement requirement in every region this base covers**, and this is the first permissive system here that addresses it directly. |

🟡 **How to use this section.** Stars run 4–23, which `928-F2` established is the normal condition
of this market. These are **substrates to fork**, not products to recommend. 🔴 For any of them
apply `904-G1` and `927-G1` before quoting a grant in a client document: find where the content
actually lives, probe *that* address, and read the README for a prose grant if there is no licence
file.

## Honest gaps

- **Unlicensed content corpora are the biggest trap in this category (added p891).** The largest
  education-tagged repo on GitHub, https://github.com/TapXWorld/ChinaTextbook (**84,728 ★**), has
  **no `LICENSE` or `COPYING` file on either `main` or `master`** — all four candidate paths
  return 404, and the GitHub API reports licence `NONE`. No licence means **all rights
  reserved**, and the contents are third-party-copyright PDF textbooks rather than code. It is
  larger than every platform in this file and usable in none of them. **Byte-read the licence of
  any content asset before it reaches a client deck** — curriculum corpora are where star count
  and usability diverge most sharply.

  **A second region, measured p895.** The highest-star African education repo this KB has found is
  https://github.com/Seunope/aloc-endpoints (**223 ★**, pushed 2026-11-17), a Nigerian
  **past-questions API** — self-described *"20,000 past questions API end points for POST-UTME,
  UTME, WASSCE, NECO"* — and it has **no licence on any of 8 candidate paths**
  (`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING` × `main`/`master`, all 404). Same shape as
  `ChinaTextbook` on a different continent: the most useful-looking asset in the category is the
  least usable, and it carries **third-party exam copyright on top of the licence absence**.
  **The rule generalises: for content, byte-read the licence *and* ask who owns the payload.**

- **No open-source education CRM — restated p899 with the measurement that sharpens it.**
  Student-recruitment and alumni CRM remains proprietary (Salesforce Education Cloud, Ellucian),
  and a studio can either build on a general open CRM or accept proprietary integration.
  🔴 **But the nearest thing is no longer "not found" — it is found and barred, which is a
  different fact.** https://github.com/canyongbs/advisingapp ("Advising App" by Canyon GBS) is an
  **AI conversational assistant for student advising and student success**, 339 ★, pushed
  2026-11-18 — exactly the registrarial/advising agent tier this file records as missing. It is
  **Elastic License 2.0**, byte-read p899 (`LICENSE@main`, 3,860 B, `sha256₁₂ 48255018b41f`):
  **source-available, not open source**, and it specifically forbids providing the software to
  third parties as a managed service — a direct description of what a studio does for a client.
  GitHub's SPDX field reports only `NOASSERTION`. **The category has an incumbent; it is just not
  one Globant can build on.** Recorded in `intel/measured-unusable.md`.
- **No open-source proctoring product worth deploying.** `openedx/edx-proctoring` is an
  integration shim, and the standalone candidates in earlier passes of this KB were
  student projects. Given that exam monitoring is EU AI Act Annex III high-risk, the absence
  of a credible, auditable open option is itself a market signal.
- **No open-source financial-aid or admissions-decisioning platform.** Also Annex III
  high-risk in the EU. Same signal, stronger.

## 🆕 The parsing layer under a deployed LMS, by language — added `p921`

Every platform in this file grades free text by handing it to a model. In seven of the ten language
tiers this base has now measured, there is a **maintained permissive library that should sit between
the student's answer and the model**; in three there is not, and that changes what a deployment
costs. This section exists because the distinction is invisible from the platform's side — Moodle,
Open edX and Canvas look identical in Turkish and in Indonesian.

| Deployment language | Put this under the LMS | Licence (byte-read `p921`/`p920`) | Seam |
|---|---|---|---|
| Turkish | https://github.com/ahmetaa/zemberek-nlp | 🟢 Apache-2.0 | JVM service behind an LTI 1.3 tool; **one `/analyze` endpoint** |
| Arabic | https://github.com/CAMeL-Lab/camel_tools | 🟢 MIT | Python, in-process with the grading tool; dialect-gate before marking |
| Mandarin / Japanese / Korean / Vietnamese / Thai | `HanLP` · `vibrato`/`nagisa` · `Kiwi` · `underthesea` · `pythainlp` | 🟢 Apache-2.0 / MIT | As **P42** |
| **Indonesian · Hindi/Indic · Portuguese** | 🔴 **nothing — measured, not assumed** | — | Budget a marked evaluation set and a curriculum glossary instead (**P44**) |

🔴 **The licence boundary that decides whether the result can be branded.** The platforms are
copyleft — Moodle and Chamilo GPL-3.0, Open edX and Canvas AGPL-3.0 — and every substrate named
above is Apache-2.0 or MIT. Keeping the parser in a **separate process reached over LTI 1.3 or MCP**
is what keeps your work a separate work; linking it into a platform plugin is what does not.
🔴 Do not reach for https://github.com/vngrs-ai/vnlp (Turkish, 291 ★): **AGPL-3.0** by byte-read, and
a hosted tutor calling it inherits the network-use disclosure duty.


## Localising a deployment: which substrate pairs with which platform — added `p922`

The platforms above are the *delivery* tier; `repos/foundations.md`'s twenty-tier table is the
*language* tier. An engagement needs both, and the pairing is where proposals go wrong: a Moodle
or Kolibri rollout in a `NOT DELIVERABLE` language is a materially different budget from the same
rollout in a `DELIVERABLE` one, because free-text marking, search and pronunciation feedback all
sit on the vernacular stack rather than on the LMS.

| Deployment | Language tier | Substrate to adopt | Licence seam to watch |
|---|---|---|---|
| **Kolibri** (MIT, offline) in Cambodia or Laos | 🔴 KM / LO **NOT DELIVERABLE** | none — `khmer-nltk` is 247 days idle, `LaoNLP` is 35 ★ | Budget a multilingual model plus your own evaluation set and glossary. 🔵 Lao fails on **stars alone**; one engagement's contribution to https://github.com/wannaphong/LaoNLP (Apache-2.0, maintained) would carry the tier |
| **Moodle** or **ILIAS** (GPL-3.0) across Central Europe | 🟢 CS **DELIVERABLE — WEAK COPYLEFT** | https://github.com/ufal/udpipe (MPL-2.0) — one binary covers Czech and ~100 other UD treebanks | 🟡 MPL-2.0 is **file-level** copyleft: changes to MPL files must be published, your own files need not be. It is GPL-compatible, so it composes with a Moodle/ILIAS plugin; MPL-**1.1** would not |
| **Moodle** in Finland or Hungary | 🟢 FI / HU **DELIVERABLE** | https://github.com/mikahama/uralicNLP (Apache-2.0) · https://github.com/huspacy/huspacy (Apache-2.0) | Both permissive. 🔴 Reach for https://github.com/flammie/omorfi only where **GPL-3.0** is acceptable in the deliverable |
| **Canvas** or **Open edX** in the Philippines | 🟢 TL **DELIVERABLE** | https://github.com/ljvmiranda921/calamanCy (MIT), drops into an existing spaCy pipeline | Clean MIT. The LMS above it is AGPL-3.0 — that is the binding constraint, not the substrate |
| **Chamilo** or **Moodle** in Bangladesh | 🟢 BN **DELIVERABLE** | https://github.com/sagorbrur/bnlp (MIT), 313 ★ | Clean MIT |
| **Kolibri** / **Moodle** in Ethiopia | 🟢 AM **DELIVERABLE** (tokenisation only) | https://github.com/sefineh-ai/Amharic-Tokenizer (MIT) | 🟡 Tokenisation is the *only* layer that passes. Downstream tagging and parsing are yours to build |
| Any deployment in **Kiswahili** or **Basque** | 🔴 SW / EU **NOT DELIVERABLE** | none — 9 ★ and 38 ★ / 339 days idle | As with KM/LO: multilingual model plus your own eval set |

🔴 **One caveat this section inherits from `922-F5`, and it applies to the platform rows above as
much as to the substrate rows.** A repository's `LICENSE` file is not always a licence: `omorfi`
serves **seven bytes** reading `COPYING`, and the real grant — GPL-3.0 — is in the file it names.
Several platforms in this file use the same convention (Moodle's grant is in `COPYING.txt`).
🔵 **Read the file the pointer names before quoting a licence in a proposal**; this base's grant
authority now follows the pointer, but a human reading the repository in a browser will not.

## 🆕 The research-side deployable stack — what a higher-education client already runs, added `p965`

🔵 This tier answers a question the teaching-side verticals cannot: **when a university engagement starts, what is already installed on the research side, and what may a studio legally put on top of it?** Measured `2026-11-28`; every grant below is read as served bytes (full evidence in `repos/foundations.md`, `p965`).

| System | What it is | Licence, measured | Customisable with AI on top? | Region of origin |
|---|---|---|---|---|
| **DSpace** — [`DSpace/DSpace`](https://github.com/DSpace/DSpace) + [`dspace-angular`](https://github.com/DSpace/dspace-angular) | The institutional repository. **>3,300 recorded installations.** `10.0` (May/June 2026) absorbed DSpace-CRIS: item-level audit trails, Crossref DOI registration, a `Dataset` entity type. `11.0` planned May/June 2027. | 🟢 **BSD-3-Clause** `1,504 B` `baf9ee18d437` (+ a `91,354 B` third-party manifest) | 🟢 **Yes, and this is the most permissive large deployed base in education full stop.** REST API + OAI-PMH; build beside it, relicense freely. | Global (LYRASIS, US-hosted) |
| **Dataverse** — [`IQSS/dataverse`](https://github.com/IQSS/dataverse) | Research-data repository; Harvard's production archive. `6.11` shipped `2026-07-01`. | 🟢 **Apache-2.0** `10,889 B` `194b865caa80` 🔴 (API says `NOASSERTION`; default branch is **`develop`**) | 🟢 Yes. Native API for deposit and metadata; the UI is a separate Apache-2.0 repo. | North America |
| **InvenioRDM** — [`inveniosoftware/invenio-app-rdm`](https://github.com/inveniosoftware/invenio-app-rdm) | Turn-key RDM platform; the software under **Zenodo**. `14.0` shipped `2026-08-07`. Needs Python 3.14, Node 24+, PostgreSQL 15+, OpenSearch 2.12+. | 🟢 **MIT** `1,244 B` `5bc24a42896d` © CERN | 🟢 **Yes — MIT, so a studio may fork, modify and relicense.** The strongest legal position in this tier. | EMEA (CERN) |
| **Open Journal Systems** — [`pkp/ojs`](https://github.com/pkp/ojs) | The journal platform most non-commercial journals run; **the operational backbone of LATAM diamond OA**. `1,049` forks. | 🔴 **GPL-3.0** `35,149 B` `3972dc9744f6` | 🟡 **Deploy, configure and build plugins — do not embed.** Plugin boundary is the safe seam; the whole PKP plugin ecosystem is GPL-3.0 too. | Global (PKP, Canada) |
| **Janeway** — [`openlibhums/janeway`](https://github.com/openlibhums/janeway) | Journals + **preprints** + proceedings + books in one platform. | 🔴 **AGPL-3.0** `34,520 B` `57c8ff33c9c0` | 🔴 **Hosting it is distribution.** An AI layer offered as a service over Janeway inherits the AGPL obligation. Use only where the client accepts that, or keep the AI strictly out-of-process. | EMEA (UK) |
| **Hyrax / Hyku** — [`samvera/hyrax`](https://github.com/samvera/hyrax), [`samvera/hyku`](https://github.com/samvera/hyku) | Rails engine for building a repository; Hyku is the multi-tenant form (one deployment, many institutions). | 🟢 Hyrax **Apache-2.0** `11,565 B` `a6f86c647017`; 🟡 Hyku Apache-2.0 **by appendix notice only**, `682 B` `76f849a868d5` © Stanford | 🟢 Yes. 🟢 **Hyku is the right substrate for a consortium or ministry engagement** — many institutions, one stack. | North America |
| **SciELO stack** — [`scieloorg/packtools`](https://github.com/scieloorg/packtools), [`opac`](https://github.com/scieloorg/opac), [`scielo-manager`](https://github.com/scieloorg/scielo-manager) | XML production (SciELO PS/JATS), the public catalogue, and journal cataloguing — offered to member journals **as a service**. | 🟢 **BSD-2-Clause**, three *different* notices: `1,289 B` / `1,294 B` / `1,328 B` | 🟢 Yes, with the most permissive grant in this plane. 🔴 `opac`'s mainline is **14.7 months** behind its `pushed_at`; `scielo-manager`'s default branch is **`beta`**; `scieloorg/Web` is **ungranted**. | LATAM (Brazil) |
| **DMPRoadmap / DMPTool** — [`DMPRoadmap/roadmap`](https://github.com/DMPRoadmap/roadmap), [`CDLUC3/dmptool`](https://github.com/CDLUC3/dmptool) | Data-management-plan authoring against funder templates — the document a grant application now requires. | 🟢 **MIT** `1,186 B` `91a3b5bff2fd`, **byte-identical across both national instances** | 🟢 Yes, and this is the clearest *configure-don't-fork* case in the base: one MIT codebase, a UK/Edinburgh instance and a University-of-California instance. | Global |
| **GROBID** — [`grobidOrg/grobid`](https://github.com/grobidOrg/grobid) | Scholarly **PDF → structured TEI**. `5,249★` — the most-starred artefact in this plane. | 🟢 **Apache-2.0** `11,189 B` `83559ecf8fcf` | 🟢 Yes. 🟢 **This is the ingestion floor: no agent in this plane should be fed raw PDF bytes when GROBID exists.** | EMEA (France) |
| **OpenAIRE IIS** — [`openaire/iis`](https://github.com/openaire/iis) | The inference service linking EU publications, datasets and funding records. | 🟢 **Apache-2.0** `11,358 B` `cfc7749b96f6` | 🟢 Yes — and it is the **EMEA compliance graph** a studio joins against for Horizon Europe reporting. | EMEA |
| **ROR** — [`ror-community/ror-api`](https://github.com/ror-community/ror-api) | Affiliation string → stable institutional identifier. | 🟢 **MIT** `1,079 B` `3b427452506f` © Crossref | 🟢 Yes. 🔵 **Resolve the institution here before a model is allowed to name it** — the same rule `P500` applies to school URNs via GIAS. | Global |
| **Unpaywall / OpenAlex** — [`ourresearch/oadoi`](https://github.com/ourresearch/oadoi), [`openalex-guts`](https://github.com/ourresearch/openalex-guts) | DOI → legally free full text; and the open catalogue of scholarship. | 🟢 **MIT** `1,079 B` `6f1472c95b46` / `1,068 B` `233592e3c6b9` | 🟢 Yes. These are the two registers an open-access compliance agent cannot be built without. | North America |

🔴 **What is NOT in this tier, and must not be sold as if it were.** There is **no open-source research-integrity system of record** — the instruments that publishers and funders actually use (Wiley's Paper Mill Detection Service, the STM Integrity Hub, Clear Skies' Papermill Alarm) are closed, and the most-cited academic screener, the **Problematic Paper Screener**, has no repository this pass could locate. There is also **no open CRIS/RIMS** measured here (VIVO, Pure, Symplectic, Converis unprobed — declared in `repos/foundations.md`), and **Crossref's own tooling has left GitHub for GitLab**, so any GitHub-only census of this tier understates it.

🟡 **Deployment note for a studio, stated as a rule rather than a preference.** In this tier the licence sorts the *engagement shape*, not the technology: **BSD/MIT/Apache platforms** (DSpace, Dataverse, InvenioRDM, Hyku, SciELO, GROBID) permit a *product*; **GPL** (OJS) permits a *plugin*; **AGPL** (Janeway) permits an *operation*. Quote the three differently.

## 🆕 The money layer as a deployable system — what a client already runs, added `p966`

All grants byte-read on the `ls-remote`-resolved default branch, `2026-11-29`. ⚠️ **Read the default branch column before you clone anything here: five of these nine deploy from a version-named branch, and `git clone` without `-b` gives you whatever the project calls default, which in this estate is frequently not the newest line.**

| System | Repo | Grant, byte-read | Default branch | What it covers in the bursar's office | Verdict for a studio |
|---|---|---|---|---|---|
| **Education ERP on Odoo** | `openeducat/openeducat_erp` `916★` | 🔴 **LGPL-3.0** `8,241 B` `528f84036800` | **`19.0`** | Admissions, fees, invoicing, scholarships as Odoo modules | 🟡 **Deployable.** LGPL-3.0 + Odoo's module boundary means your modules stay separate works. API reported `NOASSERTION`; the bytes are Lesser GPL v3. |
| **School management** | `frappe/education` `719★` | ⚫ **a 19-byte claim**, `License: GNU GPL V3`, `1fcecf395312` | **`develop`** | Student records, fee schedules, payment entries | 🔴 **Do not adopt on this grant.** There is no licence text in the repository. Ask upstream for a real `LICENSE` before any client work touches it. |
| **The ERP underneath it** | `frappe/erpnext` `41,720★` | 🔴 GPL-3.0 `35,149 B` `3972dc9744f6` (`license.txt`) | **`develop`** | Accounting, receivables, the general ledger behind student fees | 🟡 Deploy as a system; never link. Byte-identical grant to `p965`'s `pkp/ojs`. |
| **Core banking / loan book** | `apache/fineract` `2,680★/3,031f` | 🟢 **Apache-2.0** `12,315 B` `7e3b13f42d05` at **`LICENSE_SOURCE`** | **`develop`** | Education-loan portfolios, interest subvention, repayment schedules | 🟢 **The strongest permissive system in this plane.** The PM-Vidyalaxmi shape in open code. |
| **Subscription billing** | `killbill/killbill` `5,873★` | 🟢 Apache-2.0 `11,357 B` `58d1e17ffe51` | `master` | Tuition instalment plans, invoices, dunning, payment retries | 🟢 **Adopt.** Mature, permissive, and it removes the one component institutions always build badly. |
| **G2P benefit delivery** | `OpenG2P/openg2p-registry` `9★/42f` + `openg2p-program` `6★/29f` | 🔴 LGPL-3.0 `7,652 B` `e3a994d82e64` (identical in both) | **`develop`** / **`17.0-develop`** | Beneficiary registry, programme cycles, entitlement runs for scholarships | 🟡 Deployable; the reference shape for **scholarship-as-social-programme**. Low stars, high forks — integrator-driven, not community-driven. |
| **Social protection platform** | `OpenSPP/openspp-modules` `37★/24f` + `OpenSPP2` `7★/12f` | 🔴 LGPL-3.0 `7,427 B` `ed4d84ce3547` (identical in both) | **`17.0`** / **`19.0`** | Registrant management, eligibility cycles, grant disbursement | 🟡 Same posture as OpenG2P. `OpenSPP2` is the Odoo 19 line and is live (`pushed 2026-11-24`). |
| **Payment scheme ledger** | `mojaloop/central-ledger` `60★/95f` | 🟢 Apache-2.0, **stated by hyperlink** `756 B` `c655d345b00f` | `main` | Scheme-level settlement when aid is disbursed across many banks or wallets | 🟢 Permissive. ⚠️ The grant is a prose reference with no canonical text — see `T92`. |
| **Eligibility as declarative rules** | `IRS-Public/fact-graph` `431★` + `form-builder` + `form-builder-template` | 🟢 **US-Gov public domain + CC0 1.0** `1,308 B` / `1,369 B` | `main` | Statutory eligibility expressed as a fact graph, with a generated UI | 🟢 **Public domain, and the most reusable artefact in two passes.** ⚠️ Built for tax law; whether it expresses means-testing is **untested** (`966-G4`). |

### 🔴 What is NOT here, stated so nobody reads the table as the market

- **No open system administers student aid.** Not one of Federal Student Aid, Brazil's MEC/FNDE, India's PM-Vidyalaxmi portal or any EU body publishes code for it. Every permissive row above was published by a **tax authority, a health-payments agency, a payments foundation or the ASF** (`T91`).
- **`scholarship management system stars:>10` → 0.** The category does not exist as open software.
- **`PESC`**, the US student-records interchange standards body, scores **0** word-boundary hits in this corpus and `org:PESCStandards` returns **HTTP 422**. Its organisation was not located; recorded as **unmeasured**.

## The teacher-workforce platform tier — real systems you can customise with AI on top. Added `p975`

🔵 **The question this tier answers:** when a ministry, an awarding body or a large school group asks for an AI layer over *teacher* administration, what existing system does it sit on? 🔴 **The answer splits cleanly by licence, and the split is the opposite of what the plane's star counts suggest.**

### 🔴 The staff system of record is uniformly copyleft — integrate, never embed

| Platform | Licence (byte-read) | Scale | What it already does | How AI lands on it |
|---|---|---|---|---|
| **Frappe HR** — https://github.com/frappe/hrms | 🔴 **GPL-3.0** `34,916 B` `f333043685c8` | `9,134★`, pushed `2026-11-29` | Employee lifecycle, leave, attendance, appraisal, **payroll**, expense claims. The Odoo-equivalent for HR, on the Frappe framework | 🟢 **Outside the GPL boundary, over its REST API.** Frappe's own app model would pull a studio's code into GPL-3.0 if built as an in-process app — so build a separate service, not a Frappe app |
| **Horilla HR** — https://github.com/horilla/horilla-hr | 🔴 **LGPL-2.1** `26,526 B` `20c17d8b8c48` | `1,531★`, pushed `2026-11-28`, default branch **`2.0`** | Recruitment, onboarding, **appraisal and performance**, attendance, payroll, offboarding. Django | 🟡 **LGPL-2.1 is the friendliest copyleft here** — linking is permitted, so a separate AI service plus unmodified Horilla is clean. Modify Horilla itself and the changes are LGPL |
| **OrangeHRM** — https://github.com/orangehrm/orangehrm | 🔴 **GPL-3.0** `35,823 B` `230184f60bae` | `1,164★`, pushed `2026-11-20` | The longest-standing open HRIS: PIM, leave, time, recruitment, performance | 🟢 Integration only, over its API |
| **iHRIS** — https://github.com/iHRIS/iHRIS | 🔴 **LGPL-3.0** `7,652 B` `e3a994d82e64` | `41★`, pushed `2026-11-16` | 🟢 **The reference *public-sector workforce registry*.** Built for health ministries — cadres, posts, qualifications, licensure, deployment to facilities | 🟢 **The closest existing analogue to a national teacher registry outside the UK**, and the right starting point for a ministry that wants one and is not in England. 🔵 Byte-identical LGPL-3.0 to `OpenG2P/openg2p-program` |

### 🟢 The education record spine — this is where the permissive platforms are

| Platform | Licence (byte-read) | Scale | Why it matters for the teacher plane |
|---|---|---|---|
| **Ed-Fi ODS** — https://github.com/Ed-Fi-Alliance-OSS/Ed-Fi-ODS | 🟢 **Apache-2.0** `10,172 B` `59899c6091b5` | `28★`, pushed `2026-11-27`; org has **32 repos**, all Apache-2.0 | 🟢 **The data standard has a first-class `Staff` domain** — `StaffEducationOrganizationAssignmentAssociation`, credentials, assignments. **North America's teacher-as-employee model is specified and permissive**; what is missing is any ministry service implementing it |
| **OpenEMIS Core** — https://github.com/OpenEMIS/core | 🔴 **GPL-2.0** `15,518 B` `b6f03c6715ee` | `24★`, pushed `2026-11-26` | The UNESCO-backed ministry EMIS deployed across dozens of education systems, holding institution, student **and teacher** records. 🔴 **GPL-2.0 — integration target, never substrate.** 🔵 Renamed from `openemis-core`; the old slug is live on git and 404s on `raw` |
| **DHIS2** — https://github.com/dhis2/dhis2-core | 🟢 **BSD-3-Clause** `1,517 B` `4fc00af93f1b` | `362★`, pushed `2026-11-28`, University of Oslo | 🟢 **The most permissive national-scale platform in this file.** Used for education indicators in several ministries; its tracker model fits teacher deployment and CPD attendance reporting directly |
| **Sunbird / DIKSHA** — https://github.com/Sunbird-Ed/SunbirdEd-portal | 🟢 **MIT** `1,072 B` `7dde06716f25` | `41★` at this slug, pushed `2026-02-21`; `Sunbird-Ed` **58 repos** + `project-sunbird` **77 repos** | 🟢 **APAC's answer, and it is permissive.** The stack behind **India's national teacher-training platform**. ⚠️ This slug is ~9 months idle; the org estate is live |
| **Moodle** — https://github.com/moodle/moodle | 🔴 GPL-3.0 (grant in `COPYING.txt`, per earlier passes) | `7,664★` | 🟡 **Where teacher CPD is actually delivered today.** Plugin surface is the AI landing zone, and plugins are GPL |

### 🟢 Teacher deployment, CPD evidence and credentials — the permissive layer worth building on

| Platform | Licence (byte-read) | Scale | Role |
|---|---|---|---|
| **Timefold Solver** — https://github.com/TimefoldAI/timefold-solver | 🟢 **Apache-2.0** `11,358 B` `cfc7749b96f6` | `1,886★`, pushed `2026-11-28` | 🟢 **Ships first-party *employee-rostering* and *school-timetabling* quickstarts.** The OptaPlanner successor, and the engine for teacher deployment, daily cover and timetable repair |
| **UniTime** — https://github.com/UniTime/unitime | 🟢 **Apache-2.0** `11,357 B` `58d1e17ffe51` | `365★`, pushed `2026-11-24` | 🟢 **Production university timetabling including *instructor assignment*** — an Apereo Foundation project that is Apache-2.0. `NOTICE` `22,526 B` `20e02f144d65` |
| **SQL LRS** — https://github.com/yetanalytics/lrsql | 🟢 **Apache-2.0** `11,357 B` `c71d239df917` | `144★`, pushed `2026-11-14` | 🟢 **The CPD evidence ledger.** xAPI Learning Record Store: every teacher training interaction as an auditable statement — which is exactly what an inspectorate or an awarding body asks for |
| **DCC Learner Credential Wallet** — https://github.com/digitalcredentials/learner-credential-wallet | 🟢 **MIT** `1,092 B` `1032f65dd2f6` | `91★`, pushed `2026-10-15` | 🟢 W3C Verifiable Credentials wallet from **MIT's Digital Credentials Consortium**. A teacher's licensure and CPD record, portable between employers and jurisdictions |
| **Open Badges validator** — https://github.com/1EdTech/openbadges-validator-core | 🟢 **Apache-2.0** `13,185 B` `ba1f153bdba3` | `61★`, pushed `2025-11-04` | Badge validation from the standards body. ⚠️ **~13 months idle** — usable as a spec oracle, not as a maintained dependency. 🔴 And the reference Open Badges *server* (`badgr-server`) has **no public address** this pass could find |
| **European Learning Model** — https://github.com/european-commission-empl/European-Learning-Model | 🟡 **EUPL-1.2** `13,865 B` `6e5399ad2f45` | `54★`, pushed `2024-02-14` | The EU credential schema behind Europass. ⚠️ ~21 months idle. 🔴 Grant at all-lowercase **`license`**, next to a **badge image** a filename detector will mistake for the grant |

### 🔴 What is NOT in this tier, stated so nobody reads the table as the market

- **No open system manages a teacher workforce end to end.** The UK DfE estate is the closest thing that exists, and it is **nine separate 7–37★ services**, not a platform. Every row above is either a generic HRIS that knows nothing about teachers, or an education platform that knows nothing about employment.
- **`teacher payroll` → 71 results, 0 above 2★.** **`teacher registry` → 51, one row at 4★ (coursework, 2021).** **`teacher licensure` → 13, nothing at usable scale.** The categories do not exist as open software.
- 🔴 **`workforce-data-initiative/skills-ml` `178★` must not be used.** It is the most-starred skills-taxonomy library in the plane and it is **not open source**: University of Chicago terms granting use *"for educational and not-for-profit research purposes"* which *"**excludes any service or part of selling a service**"*. `LICENSE.md` `1,976 B` `2cc582006b14`, read in full. **Disqualifying for a services business.**
- 🟡 **`nestauk/skills-taxonomy-v2`** `43★` **MIT** `1,096 B` `2a9487954c37` is genuinely permissive — and **pushed `2022-10-12`, four years idle.** Usable as method, not as a dependency. **`tabiya-tech/taxonomy-model-application`** `20★` **MIT** `1,062 B` `ba0f37a9ceeb`, pushed `2026-11-28`, is the live permissive option for an ESCO-derived taxonomy.
- 🔴 **No equivalent estate was located in LATAM.** Six ministry handles returned HTTP 422; five Spanish/Portuguese queries returned coursework. Per `975-G3`, that is the absence of a GitHub *handle*, not proof there is no code — national GitLab and self-hosted forges were not probed.

## National assignment systems — the real platforms on the mechanism plane, added `p978`

🔵 These are the systems that actually allocate school and university places to children at national or metropolitan scale. **None of them is open source** — that is the plane's defining asymmetry (`978-R6`) — but they are the systems an engagement integrates with, builds alongside, or is procured to replace, and their *mechanism* is the input `P512` requires.

### `978-V1` The production tier, by region
| System | Region | Scale | Mechanism (as documented) | Source posture |
|---|---|---|---|---|
| **SAE** — Sistema de Admisión Escolar | **LATAM** (Chile) | National, all subsidised schools | **Student-proposing DA**, run grade by grade from higher to lower. 🔵 **2026 cycle: the random lottery (*tómbola*) was replaced by a deterministic tie-break derived from the student's RUT/IPE and the school's RBD** — fixed, repeatable, reproducible. Legal priorities retained: siblings, priority students, children of staff, former students | 🟡 Closed code; **algorithm documented and anonymised cycle data published annually**. Assignment code was maintained 2022–24 by contractor **ConsiliumBots** (Java/.NET). Tie-break instrument: **Mineduc Decree 70, 23 May 2025**, taken up by the Contraloría; designed by U. de Chile + PUC academics |
| **MySchools** — NYC middle/high school match | **North America** (USA) | ~Largest district in the USA | **Student-proposing DA** (Gale–Shapley), single ranked list submitted Oct–Nov | 🔴 Closed. Listed in NYC OTI's statutory **algorithmic-tools report** as the tool running centralized admissions matching. Audited by the NY State Comptroller (`sga-2025-22n7`) — 🟡 report not retrievable from this session, see declared gaps |
| **Amsterdam central lottery & matching** | **EMEA** (Netherlands) | City-wide secondary | 🔴 **Contested and changed repeatedly**: adaptive **Boston** pre-2015 → **DA-MTB** 2015 → **DA-STB** 2016 → city research group says **RSD since 2017**, school-boards' 2024 report says **DA-STD**. Students submit **12** schools and receive a random number | 🔴 Closed. 🔴 **Not strategy-proof even where it is DA**, because the *placement guarantee* (manual placement when all 12 are full) restores a strategic payoff |
| **COMIPEMS** | **LATAM** (Mexico, metro Mexico City) | Metropolitan public upper-secondary | **Serial dictatorship on a standardised exam score** — students processed in score order, each to the highest-ranked listed school with a seat | 🔴 Closed. 🟡 A 2025 paper documents a **mechanism error** and a **tie-break that is not algorithm-based** |
| **JoSAA** — Joint Seat Allocation Authority | **APAC** (India) | IITs, NITs, IIITs + CFTIs, national | **DA with quotas**, multi-round, with **freeze / float / slide** between rounds, against an institute-supplied **seat matrix** | 🔴 Closed. 🟢 **Business rules published annually** (2026 rules public); an arXiv technical report documents the algorithm. 🔴 No code released |
| **SISU** | **LATAM** (Brazil) | National university admissions | **DA**, candidates submit up to **two** programme choices | 🔴 Closed |
| **RTE 25 % quota** | **APAC** (India) | Statutory, private unaided schools | **Lottery** against reserved seats (BPL/EWS/SC/ST/OBC-NCL/DA) | 🔴 Closed, locally administered. 🔵 **Separate from JoSAA** — a different plane of the same statute, and conflating them is a real error |
| **England coordinated admissions** | **EMEA** (UK) | National, every local authority | 🔵 **Not a matching algorithm but a legal ranking**: each school's **published oversubscription criteria** under the **School Admissions Code 2021**, run through an **equal-preference** coordinated scheme per LA / pan-London | 🔴 No central code. 🟢 **The rules are statutory and public**, which makes this the most machine-readable mechanism in the set |

### `978-V2` 🟢 The buyer-side artefact, and it is the requirements document for this plane
The **Inter-American Development Bank** publishes *Centralized Student Assignment Systems: Implementation Guide* — a funder-authored specification for standing up exactly these systems, with pilots documented in **Pernambuco (Brazil), Ecuador and Peru** in 2020–21 (the Pernambuco pilot used a sibling-priority lottery over a single family-facing platform).

🔵 **Why this matters more than any repository on the plane.** `978-R6` establishes that no deliverable platform exists: an assignment engagement is a **build**, not an adoption. A build needs a requirements document, and here the development bank that *funds* LATAM education ministries has already written it. 🟢 **For a LATAM public-sector pursuit this is both the specification and the procurement context** — and it is the reason LATAM leads this plane rather than trails it (`978-M4`).

### `978-V3` 🔵 Where AI goes on top of these systems, and where it must not
🟢 **Supported:** cycle simulation under alternative mechanisms and tie-breaks (authority-side); congestion and seat-scarcity reporting; admission-probability estimation **about supply**; post-hoc explanation of a completed assignment; machine-reading England's published oversubscription criteria into a checkable rule set.

🔴 **Refused:** a family-facing agent that recommends a **ranking**. It is EU AI Act **Annex III point 3** high-risk in the EU (*determining access or admission*), and it carries the `978-A2` inversion — correct advice under DA is a lost seat under immediate acceptance, and the mechanism is not inferable from the form the family is filling in.

---

## `p979` — Platforms a school-feeding client may already run, and the three that can carry AI on top

⏱️ **Measurement window `2026-11-30T18:41Z` – `2026-11-30T18:51Z`.** Licences byte-read at root in that window; see `repos/foundations.md` `p979` for lengths and digests.

### `979-V1` 🟢 Tier 1 — Deployable today, permissive, and customisable into a closed deliverable
| Platform | Repo | Licence (byte-read) | What it runs | How AI goes on top |
|---|---|---|---|---|
| **Grocy** | https://github.com/grocy/grocy | 🟢 **MIT** (`master/LICENSE.md`, 1,096 B `8ed5277fef47`) | Stock by batch with **expiry dates**, barcode intake, consumption logging, products/locations/quantity-units, recipes, REST API | The closest thing to a school-kitchen inventory system under a permissive licence. An agent consumes the API to forecast stockouts, flag batches against the Indonesian **4-hour** dispatch rule, and cost a menu from on-hand stock. 9,725 ★, pushed 2026-11-29 |
| **Cooklang** (`cookcli` + `cooklang-rs`) | https://github.com/cooklang/cookcli | 🟢 **MIT** (`main/LICENSE`, 1,078 B `af27681b98fd`) | Recipe-as-code: plain-text recipes with machine-readable ingredients, quantities and scaling; CLI plus embedded web server | Makes the **menu** a diffable artefact a model can reason over and a solver can consume. A scaled 1,200-cover recipe becomes a procurement list without a human retyping it |
| **PANTS** | https://github.com/dylanleigh/PriceAndNutritionTrackingSystem | 🟢 **Apache-2.0** (`master/LICENSE`, 11,357 B `c71d239df917`) | Django app tracking ingredients, recipes and meals by **both cost and nutrition**, with targets and per-100 g / per-serving views | The only permissive platform whose data model already holds the school-meal constraint pair (money, nutrients). Use it as the costing model rather than inventing one |

### `979-V2` 🟡 Tier 2 — Run it, integrate over its API, do **not** embed it
| Platform | Repo | Licence (byte-read) | What it runs | The licence constraint |
|---|---|---|---|---|
| **Mealie** | https://github.com/mealie-recipes/mealie | 🔴 **AGPL-3.0** (`mealie-next/LICENSE`, 34,523 B `0d96a4ff68ad`) | Self-hosted recipe manager and **meal planner** with a REST API, 14,057 ★, pushed 2026-11-30 | AGPL reaches network use. Deploy it as the client's menu system and talk to it over HTTP — `rldiao/mealie-mcp-server` (MIT) is the ready-made agent bridge (`979-F6`). Linking it into a proprietary deliverable forecloses that deliverable |
| **OpenLMIS** | https://github.com/OpenLMIS/openlmis-ref-distro | 🔴 **AGPL-3.0** (`master/LICENSE`, 34,520 B `76a97c878c9c`) | Requisitions, stock management, cold-chain equipment, last-mile distribution across facilities — a national commodity pipeline, in production in health ministries | Structurally the right shape for school-feeding distribution (central kitchen → school → consumption record). Same AGPL rule: a **separate service behind an API**, never in-process |
| **Open Food Facts** | https://github.com/openfoodfacts/openfoodfacts-server | 🔴 **AGPL-3.0** server (34,523 B `0d96a4ff68ad`), 🟢 **Apache-2.0** app (11,357 B `c71d239df917`) | Global packaged-food database: ingredients, allergens, Nutri-Score, barcodes | 🔴 **Two licences in one project and a third on the data**: the product database is **ODbL**, which share-alikes a derived database. For allergen checking of *branded* supplier products this is the only open corpus — treat the data licence as the binding one |
| **farmOS** | https://github.com/farmOS/farmOS | 🔴 **GPL-2.0** (`4.x/LICENSE.txt`, 18,092 B `8177f9751321`) | Farm records: plantings, harvests, logs, assets, areas — 1,393 ★, pushed 2026-11-27 | The **smallholder supply side** that Brazil's PNAE (family-farming minimum) and Africa's Home-Grown School Feeding both require. GPL-2.0 specifically — not 3 — so check compatibility before combining with GPL-3.0-only code |

### `979-V3` 🔵 Tier 3 — The ERP route, and where it sits relative to this base's existing shelf
This base already holds **Odoo (LGPL-3.0)** and **OpenEduCat (LGPL-3.0)** as the SIS/ERP tier with a closed-derivative route (README fact 1, refined `p937`). For school feeding that matters more than usual: Odoo's **Inventory**, **Purchase** and **Point of Sale** modules are a working canteen back office — stock by lot with expiry, supplier purchase orders, till-side service — and **under LGPL a proprietary module that links the platform is permitted**. 🟢 **So the canteen-operations build has a closed-derivative path (Odoo + a proprietary feeding module) that the LMS tier does not.** The trade-off is that nothing in Odoo knows what a *nutrient standard* or an *entitlement* is; those come from Layer 2 and Layer 1 of `repos/foundations.md` `p979`.

### `979-V4` 🔴 What is **not** here, stated so nobody looks for it twice
- **No school-feeding programme platform exists under any licence.** No open equivalent of PrimeroEdge, Titan, LINQ, Nutrikids or Health-e Pro — the US K-12 vendors — nor of Brazil's municipal PNAE systems. `979-F7` exists *because* that is true: the only way to get menu data out of Health-e Pro is to scrape it.
- **No open implementation of a national programme's compliance rules.** PNAE's family-farming minimum, CEP's reimbursement arithmetic (partially, in `mealscount`), PM POSHAN's reporting formats, MBG's safety window: all policy, no code.
- **No open allergen-matrix system**, which is the one thing a dated statute now requires (England, 1 September 2026).
- **No open cold-chain or dispatch-window monitor**, which is the binding constraint in the largest school-feeding programme ever attempted (Indonesia's MBG, ~58 M recipients, with a mandated 4-hour consumption window after 560 recorded poisoning incidents).
- **Probed and not found: DHIS2 and ODK for nutrition.** `org:dhis2 nutrition` returned **0** repositories. Both platforms are real and widely used for health data collection, but no nutrition- or school-feeding-specific module was located in this window, so neither is listed above. That is an **informed gap**, not a verdict on the platforms.

## `p983` — The home-to-school journey: the vertical exists, has the module, and is LGPL-3 with a 404 in its own licence

⏱️ Window `2026-12-01T06:05Z` – `06:49Z`. Licence read by bytes.

Unlike the cruise plane in the travel base — where the recommendation had to be *"there is no vertical"* — **this plane has a real one.**

| Platform | Licence (byte-read) | ★ | Forks | Pushed | Transport scope |
|---|---|---|---|---|---|
| [`openeducat/openeducat_erp`](https://github.com/openeducat/openeducat_erp) | 🔴 **LGPL-3** · 8,241 B · `sha256 528f84036800` (API label: `NOASSERTION`) | 918 | 798 | 2026-11-25 | Bus routes, stop assignment, vehicle tracking, driver assignment, transport-fee billing — in the free community edition |

**What the bytes say, in its own words:** *"OpenEduCat is published under the GNU LESSER GENERAL PUBLIC LICENSE, Version 3 (LGPLv3), as included below."* It opens by directing the reader to a `COPYRIGHT` file for copyright information — **and that file returns 404.** So the holder of the 918-star education ERP is, as published, unnamed by the document that claims to name it. The grant itself is intact and readable; the attribution it promises is missing.

🟢 **Verdict — usable, with the boundary drawn at the module, not inside it.** LGPL-3 is weak copyleft: it reaches the *module* you link into it, not your whole stack. OpenEduCat is built on the Odoo framework, so the practical boundary is the one the framework already gives you — keep Globant work in **separate Odoo modules and behind the HTTP/RPC boundary**, and do not vendor OpenEduCat source into a proprietary deliverable. A second option on the same terms exists: the Odoo 19 app `sds_school_management` (LGPL-3) carries its own transport module with routes, pickup points, monthly fares and per-student route subscriptions, but it is distributed through `apps.odoo.com` rather than a verifiable git address, so **it is named here and deliberately not tabled** — this shelf only tables addresses that `git ls-remote` resolved.

🔴 **The gap the vertical does not close, and it is the billable half.** OpenEduCat's transport module manages *routes, vehicles, drivers and fees* — the **operation**. It does not model **entitlement**: who is statutorily *owed* a journey, on what distance or safety ground, from which qualifying school, with what appeal trail. In England that determination is national law (`983-M-EMEA`); in Brazil it is a per-capita census count that sets the money (`983-M-LATAM`). Every verified open artefact that touches entitlement is ungranted (`983-A2`). So the stack is:

> **OpenEduCat LGPL-3 (behind a module boundary) for the operation + `or-tools`/`vroom`/`valhalla`/`osrm` permissive for the journey + `traccar` Apache-2.0 for the vehicle + ENTITLEMENT WRITTEN FROM SCRATCH.**

This is the third consecutive plane across this fleet where the permissive substrate is strong, the vertical is at best weak-copyleft, and the layer carrying the legal obligation has to be built — and the first where the vertical actually exists and still does not cover it.

## The attendance seam: every vertical records the register, none computes the duty — added `p987` (pase 20)

🔵 **`p987` (2026-12-01) — fourth consecutive plane where the vertical covers the operation and leaves the obligation on the table, and this time the split is unusually clean.** Every SIS and LMS in this file already **records attendance**: a mark, per student, per period, with a code. That is the **numerator**, and it is solved, free and mature. **Not one of them computes the duty** — the enrolment-interval denominator, the statutory window, the code-to-category map, the scope breaks, or the determination that follows. See `compose/patterns.md` `P525`–`P528` and `intel/market.md` `987-M1`–`987-M4`.

| Platform | Repo | Licence (byte-read) | What it already does for attendance | What it does **not** do |
|---|---|---|---|---|
| **RosarioSIS** | https://github.com/francoisjacquet/rosariosis | **GPL-2.0** — `master` · `LICENSE`, 15,214 B · `d954e14e5c75` | Daily and period attendance with configurable codes; attendance reports and a chart module. **659★, 399 forks, pushed `2026-11-25`** — the most alive permissive-adjacent SIS on the plane | No statutory window, no enrolment-interval denominator, no penalty or conditionality logic |
| **openSIS Classic** | https://github.com/OS4ED/openSIS-Classic | **GPL-2.0** — `master` · **`docs/License.txt`**, 17,286 B · `224ac3d403e3` (reproduced, `p941`) | Period attendance, codes, teacher completion tracking. **353★, 292 forks, pushed `2026-10-26`** | Same gap. 🟡 GitHub's API reports the licence as `NONE`; the grant is real but **outside root** |
| **OpenEduCat** | https://github.com/openeducat/openeducat_erp | LGPL-3 (recorded earlier in this file) | Attendance registers tied to the student record, courses and faculty | Same gap; and the entitlement/determination half is absent, as `pase 19` found for transport |
| **Moodle** | https://github.com/moodle/moodle | GPL-3.0 (`COPYING.txt`) | The `mod_attendance` ecosystem: sessions, statuses, percentage-per-student reporting | Session percentages are **course**-scoped, not **enrolment**-scoped — which is the exact denominator the US defect turns on |

🔴 **The commercially important consequence.** A client asking for "attendance analytics" is asking for something all four already ship. The billable artefact is one layer up and nobody ships it: **the denominator ledger** — enrolment intervals, the statutory window, the code map and every scope break, each stamped and re-derivable. `Ed-Fi` and `CEDS` (both **Apache-2.0**, `repos/foundations.md` `987-F2`) are the only place those elements exist as a licensed schema, and **neither is a vertical** — they are standards with reference implementations, which is why they belong on the foundations shelf and not in this table.

🟡 **One mandated vertical is genuinely open and genuinely abandoned, and it is deliberately not tabled here.** Brazil's **Busca Ativa Escolar** (`institutotim/busca-ativa-escolar-web`/`-mobile`, **AGPL-3.0**) is the out-of-school-children platform whose adoption is a **mandatory Systemic Result of the Selo UNICEF** — but both repositories were **last pushed 2018-03-09**, so it is not a platform a studio can present as a living ecosystem. It is on the foundations shelf (`987-F1`) as what it is: licensed source for a live obligation, frozen. 🔵 **Licence posture if you integrate it:** AGPL-3.0 is stronger than the LGPL-3 boundary this fleet accepted for OpenEduCat, and Odoo's HTTP/RPC limit does not rescue it — **integrate by RPC from a separate service and do not vendorise source into a proprietary deliverable.**

## The language-access seam: every platform stores the language field, none discharges the duty — added `p988` (pase 21)

🔵 **The seam.** Every school platform below records a *language* attribute on the learner, and England's **school census** carries a `first language` field in its published technical specification. Not one of them translates a notice, tracks whether a family received it in a language they understand, schedules an interpreter, or produces the evidence that any of that happened. **The field exists everywhere; the duty exists nowhere.** That is the integration point.

### `988-V1` 🟢 Tier 1 — permissive, embeddable, ships inside a closed deliverable

| Platform | What it is | ★ | Branch | Grant (bytes, `sha256`) |
|---|---|---|---|---|
| [`oppia/oppia`](https://github.com/oppia/oppia) | Interactive lesson platform, built for low-bandwidth and multilingual learners; has a first-class translation/voiceover workflow | 7,015 | `develop` | 🟢 **Apache-2.0** — `11,358 B` `cfc7749b96f6` |
| [`box/mojito`](https://github.com/box/mojito) | Continuous-localisation automation over XLIFF | 387 | `master` | 🟢 **Apache-2.0** — `9,574 B` `c666b2511719` |
| [`argosopentech/argos-translate`](https://github.com/argosopentech/argos-translate) | Offline MT engine | 6,708 | `master` | 🟢 **MIT** — `1,085 B` `f90866ab74c1` |
| [`machinelearningZH/simply-simplify-language`](https://github.com/machinelearningZH/simply-simplify-language) | Plain-language simplifier, published by the **Canton of Zurich** | 51 | `main` | 🟢 **MIT** — `1,159 B` `53a4fb0911d6` |

🔵 **`oppia/oppia` is the under-used one on this plane.** It is the only Apache-2.0 *learning* platform measured whose data model already treats a lesson as something translated and voiced into other languages, rather than as English content with a locale switch bolted on. Pushed `2026-12-01`.

### `988-V2` 🟡 Tier 2 — run it, integrate over its API, do **not** embed it

| Platform | What it is | ★ | Branch | Grant (bytes, `sha256`) |
|---|---|---|---|---|
| [`moodle/moodle`](https://github.com/moodle/moodle) | The LMS a very large share of public education already runs; multilingual content filter + full language packs | 7,672 | `main` | 🔴 **GPL-3.0** — `COPYING.txt` `35,147 B` `8ceb4b9ee5ad` |
| [`instructure/canvas-lms`](https://github.com/instructure/canvas-lms) | The other incumbent LMS | 6,934 | `master` | 🔴 **AGPL-3.0** — `34,520 B` `57c8ff33c9c0` |
| [`chamilo/chamilo-lms`](https://github.com/chamilo/chamilo-lms) | LMS with strong Spanish/French-speaking public-sector deployment — relevant to LATAM and francophone EMEA | 1,032 | `master` | 🔴 **GPL-3.0** — `35,147 B` `8ceb4b9ee5ad` |
| [`WeblateOrg/weblate`](https://github.com/WeblateOrg/weblate) | Translation workflow with VCS history — the audit trail, for free | 6,195 | `main` | 🔴 **GPL-3.0** — `35,149 B` `91426ca32752` |
| [`LibreTranslate/LibreTranslate`](https://github.com/LibreTranslate/LibreTranslate) | Self-hosted MT API | 17,898 | `main` | 🔴 **AGPL-3.0** — `34,523 B` `8486a10c4393` |

🔴 **Note what the byte reads show about GPL-3.0 on this tier.** Moodle and Chamilo carry the **identical** grant file — `35,147 B`, `8ceb4b9ee5ad` — while Weblate carries GPL-3.0 at `35,149 B` `91426ca32752` and MetaTerm at `35,149 B` `3972dc9744f6`. **Three distinct byte-forms of one licence across five repositories in a single pass.** AGPL-3.0 likewise runs to three forms: `34,520` (Canvas), and `34,523` at two different hashes (LibreTranslate, TranslateBooksWithLLMs). See `988-R2` in `repos/trending.md`.

### `988-V3` 🔴 The ERP route, and two broken references inside one licence file

[`openeducat/openeducat_erp`](https://github.com/openeducat/openeducat_erp) — **918★**, pushed `2026-11-25`, default branch **`19.0`** (a version number: neither `main` nor `master`). Its `LICENSE` is `8,241 B` `528f84036800` and states it is **LGPLv3**. Two references inside that file do not resolve:

1. Its **first line** reads *"For copyright information, please see the COPYRIGHT file."* — `COPYRIGHT` on branch `19.0` returns **HTTP 404 with a 14-byte body**. This confirms `p983`'s finding on this exact vertical by bytes, and the 14-byte body is the same HTTP-404 signature `p975` recorded.
2. It states the LGPL *"is a set of additional permissions on top of the GPL, the text of the GPL is included at the bottom as well."* **It is not.** At `8,241 B` the file cannot contain a GPL-3.0 text, which measures `35,147`–`35,149 B` on this very page. The promised inclusion is absent.

🔵 Taken with `988-A5`, that is **two** dangling in-document references in one pass — one in a LATAM research corpus, one in the leading open education ERP. The failure form is not a curiosity; it is how licence text actually decays.

### `988-V4` 🔴 A 19-byte grant on a live school-ERP module

[`frappe/education`](https://github.com/frappe/education) — **723★**, pushed `2026-11-30`, default branch **`develop`**. The GitHub API reports `NOASSERTION`. A root ladder of seven conventional uppercase filenames reports **nothing**. The grant is real, and it is this, in full:

```
license.txt   19 bytes   sha256 1fcecf395312
License: GNU GPL V3
```

Nineteen bytes, **lowercase filename**, no licence text, and **no `-only` / `-or-later` disambiguation** — which is the one distinction that decides whether a derivative may later move to GPL-4. Three instruments disagreed about this repository: the API said `NOASSERTION`, a case-sensitive uppercase ladder said *absent*, and a clone-plus-glob said *GPL v3, unspecified variant*. Only the third is right.

🟢 **Operational rule for this shelf:** raw-URL probing is **case-sensitive**, so `license.txt` is invisible to a ladder built from `LICENSE*`. Resolve verticals by `git clone --depth 1` plus `find -iname '*licen*'`, never by URL guessing.

### `988-V5` 🔴 What is **not** here, stated so nobody looks twice

- **No platform, in any tier, records whether a notice was delivered in a language the family understands.** The language attribute is stored; the *delivery-and-comprehension* event is not modelled anywhere measured.
- **No open interpreter-scheduling module** in Moodle, Canvas, Chamilo, OpenEduCat or Frappe Education; `school interpreter` as a search term returns compiler coursework (`988-A2`).
- **No open home-language-survey form** in any of them — the intake instrument that classifies a learner and triggers the whole statutory chain.
- **No translation-memory or glossary store bound to statutory vocabulary.** XLIFF tooling exists (`box/mojito`, `vslavik/poedit`); nothing binds it to an education term base.

---

## `2026-12-03` (p1006) — La capa de plataforma: **el estado migratorio del alumno es un `Char(64)`**

Dos plataformas abiertas reales, medidas por clonación y `grep` sobre el árbol completo, no por su página de producto.

| Plataforma | Repo | ★/forks | Licencia (bytes · sha256) | Rama | Último push | Ficheros | Modelo migratorio |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **OpenEduCat** (ERP educativo sobre Odoo) | `openeducat/openeducat_erp` | 918★/798f | **LGPL-3.0** · `LICENSE` 8.241 B · `528f84036800` | **`19.0`** | 2026-11-25 | 1.348 | `visa_info = fields.Char('Visa Info', size=64)` |
| **openSIS Classic** (SIS) | `OS4ED/openSIS-Classic` | 353★/292f | **GPL-2.0** · `docs/License.txt` 17.286 B · `224ac3d403e3` | `master` | 2026-10-26 | 5.656 | ninguno |

### `1006-V1` — ★★★ LA REFUTACIÓN MEDIDA DE UNA AFIRMACIÓN DE PRODUCTO

La página de OpenEduCat para gestión de escuelas internacionales **publicita «immigration document tracking» con alertas de vencimiento, pista de auditoría y «SEVIS reporting»**. Cloné la rama por defecto (`19.0`) y conté sobre **1.348 ficheros versionados**:

| Término buscado | Ficheros que lo contienen | Veredicto |
| --- | --- | --- |
| `SEVIS` (cualquier caja) | **0** | La capacidad publicitada **no existe en el código** |
| `CRICOS` | **0** | Ausente |
| `immigration` | **0** | Ausente |
| `I-20` | **0** | Ausente |
| `visa` | 26 | **Un solo campo real**, repetido en vistas |
| `passport` | 18 | Un desplegable de **finalidad de certificado** |

Toda la capacidad migratoria de OpenEduCat es **una cadena de texto libre de 64 caracteres**: `visa_info = fields.Char('Visa Info', size=64)` en `openeducat_core/models/student.py:88` y, idéntica, en `openeducat_core/models/faculty.py:55`, expuesta en `openeducat_core/views/student_view.xml:162`. Y los 18 hits de `passport` son `openeducat_core/wizard/bonafide_certificate_wizard.py`, donde `'passport': 'Passport Application'` es **la finalidad por la que el alumno pide una constancia a secretaría** — es decir, **el flujo va en la dirección contraria al deber**: la institución escribe una carta *para* el alumno, no un reporte *sobre* el alumno al Estado.

Es el patrón `gozer` de retail 23 (el comprador publica el transporte y declina la adjudicación) trasladado al marketing: **la ficha de producto nombra el régimen regulatorio y el árbol no lo contiene**. Para un estudio esto no es trivia: **si el discovery se hace leyendo páginas de producto, OpenEduCat entra al backlog como «ya resuelto»** y el cliente descubre en UAT que su obligación de 21 días vive en un campo de 64 caracteres.

### `1006-V2` — El atributo y la obligación, **quinto plano consecutivo**

`T114` de `p988` quedó enunciada así: *sobre seis plataformas medidas, todas guardan el atributo de idioma y ninguna modela el evento de entrega-y-comprensión; el atributo es una columna, la obligación es un flujo con una firma.* **Este plano la reproduce con una precisión que no se puede pedir:**

- **La columna existe y está dimensionada**: `Char(64)`.
- **La obligación que debería soportar** es un **historial de eventos fechados** —inicio de programa, matrícula, baja de carga completa con fecha y motivo, transferencia, finalización, cambio de PDSO/DSO— **cada uno con un vencimiento de 21 días y un actor responsable nombrado**.
- Un `Char(64)` **no puede contener un historial**. No es que el modelo esté incompleto: **es de la categoría equivocada**.

`openSIS` no tiene ni la columna. Cinco planos seguidos en esta KB (notificación, asistencia, admisiones, acceso lingüístico, patrocinio) terminan en la misma frase: **los sistemas educativos incumbentes registran el atributo y nunca el deber.** Ya se puede afirmar como propiedad de la industria y no como hallazgo: **la brecha entre un SIS abierto y una obligación estatutaria nunca es un campo que falta; es un flujo con firma, vencimiento y responsable que el SIS no sabe representar.**

### `1006-V3` — Lo que esto implica para la concesión

**Ninguna de las dos plataformas es permisiva.** OpenEduCat es **LGPL-3.0** —no MIT, pese a lo que sugiere su posicionamiento «open source»— y su `LICENSE` de 8.241 B **confirma por bytes el defecto que `p988` registró**: afirma que el texto de la GPL «is included at the bottom as well» y **no puede estarlo**, porque la GPL-3.0 mide 35.147-35.149 B y el fichero completo son 8.241 B; su primera línea delega además en un `COPYRIGHT` que devuelve 404. openSIS es **GPL-2.0**.

Consecuencia de ingeniería, no de opinión: **el módulo de patrocinio no se forkea dentro de OpenEduCat si el entregable tiene que ser propietario.** LGPL permite enlazar desde código propietario, pero un módulo Odoo **no enlaza: deriva**. El patrón que sí cierra es el de `P533`: **el expediente de cumplimiento como servicio propio del estudio, con la plataforma operada para el cliente y leída por API**, nunca extendida en el árbol.

## El expediente de acoso y violencia de género — plataformas reales — añadido `p1061`

**Pase 23, 2026-12-04.** La capa de plataforma de este plano es **la más desequilibrada que esta
ficha ha registrado**: los incumbentes son propietarios y están consolidándose, y el único
sistema abierto del lado de la institución tiene una estrella.

| Platform | Repo | Licence | Where it is strong | AI layering seam |
|---|---|---|---|---|
| **GlobaLeaks** | https://github.com/globaleaks/globaleaks-whistleblowing-software | **AGPL-3.0 + §7(b)/(c)** | El canal de recepción anónima: Tor, buzones por destinatario, custodia cifrada. Implantado en administraciones y universidades de EMEA | Receptor de la denuncia; el triaje se acopla **por fuera**, leyendo su API. 🔴 **No se puede marcar blanco ni retirar «Powered by GlobaLeaks» sin consentimiento escrito, y un fork con 6 meses de retraso debe autodeclararse posiblemente insegura en cada pantalla** |
| **SecureDrop** | https://github.com/freedomofpress/securedrop | **AGPL-3.0** (etiquetada `NOASSERTION`) | Entrega anónima con el modelo de amenaza más duro del sector; estación de trabajo sobre Qubes | Sólo recepción. Útil como **referencia del modelo de amenaza** cuando el denunciante teme a la propia institución — el caso que distingue este plano del de salvaguarda |
| **Convive** | https://github.com/albertogalvez-dev/Convive | **MIT** | Comunicación sin cuenta + expediente interno con **protocolo territorial citado** (19 jurisdicciones españolas, fuente · autoridad · versión · URI) | 🟢 **La única costura permisiva del plano.** El catálogo de tareas por territorio es el punto de inyección natural de un asistente que *redacta* y *nunca determina* — su propia regla «citation, not decision» ya lo exige |
| **Maxient** | 🔴 propietario, sin repositorio | propietaria | **El incumbente de facto en EE.UU.**; se le atribuyen **1 400+ instituciones de educación superior**. Expediente de conducta, bienestar y Title IX | Sin costura abierta. Se integra por exportación; es el sistema **a cuyo lado** se construye, no el que se sustituye |
| **Symplicity Advocate** | 🔴 propietario, sin repositorio | propietaria | Conducta y Title IX; el proveedor declara **350+ clientes**, mientras una página anterior suya decía **270+** 🔴 (**autoinforme inconsistente del propio proveedor**) | 🔴 **Hecho de estructura de mercado, feb-2026: Advocate pasó a VOLARIS, grupo operativo de CONSTELLATION SOFTWARE** — el nº 2 del plano está dentro de un adquirente serial, con lo que eso implica para precio y hoja de ruta |
| **Case IQ** | 🔴 propietario, sin repositorio | propietaria | Comercializa expediente **Title IX** junto a conducta y adaptaciones curriculares | Sin costura abierta |
| **Culture Shift** / **Elker** | 🔴 propietarios, sin repositorio | propietarias | Nicho **regulatorio** y es lo que los hace relevantes: Culture Shift se posiciona explícitamente sobre la **condición E6 del OfS** (Reino Unido) y Elker sobre el **Código GBV** australiano | Sin costura abierta. 🔵 **Su existencia es la prueba de mercado del plano: hay proveedor dedicado POR RÉGIMEN, lo que confirma que el régimen —no la pedagogía— es lo que se compra** |
| **Moodle · Canvas · Open edX** | https://github.com/moodle/moodle · https://github.com/instructure/canvas-lms | GPL-3.0 / AGPL-3.0 | El LMS es donde ya está la identidad del estudiante y el grupo-clase | 🔴 **Hueco declarado, NO medido en este pase:** no se comprobó si existe *plugin* de expediente disciplinario para ninguno de los tres. El LMS **no** es el sistema de expediente y no se debe vender como tal |

### `1061-V1` — Ninguna plataforma abierta del plano produce el ARTEFACTO que el regulador pide

**Medido, y es la asimetría que define la capa.** Los cuatro regímenes de este plano exigen cosas
distintas y **ninguna de ellas es "un buzón"**: el OfS pide una **«single comprehensive source of
information»** publicada; el Código australiano fija **7 estándares exigibles** con penalizaciones
civiles; la norma estadounidense de 2020 exige **audiencia en vivo con contrainterrogatorio**; la
Ley Micaela exige **constancia de formación obligatoria por persona**.

🟢 `GlobaLeaks` y `SecureDrop` resuelven **la recepción**, que es la parte que ya estaba resuelta.
🔴 **Ninguno de los dos produce el expediente, ni la publicación, ni el registro de formación, ni
la estadística anual** — y ésos son los artefactos sancionables. `Convive` es el único que modela
el expediente, y lo hace para **un** régimen (España, por comunidad autónoma). **=> El hueco de la
capa de plataforma no es el canal: es TODO LO QUE PASA DESPUÉS DEL CANAL.**

### `1061-V2` — El gate de este plano es el QUINTO del catálogo, y es el INCUMBENTE A ÉXITO

Aplicando el catálogo de la flota (acreditación · incorporación/nacionalidad ·
certificación/lista aprobada · incumbente a éxito · artefacto de esquema de un tercero): **aquí no
hay barrera legal ni certificación — cualquiera puede escribir un sistema de expediente.** La
barrera es que **el comprador ya tiene uno, es el sistema de registro de un dato jurídicamente
sensible, y migrarlo implica mover expedientes abiertos con obligaciones de retención y
confidencialidad**. Es el gate de `retail 23`, el **incumbente a éxito**, en su forma más dura:
`Maxient` con 1 400+ instituciones y ahora `Advocate` respaldado por Constellation.
🔵 **Se dislodga por el borde, no por el centro: el régimen NUEVO (Código australiano para
proveedores no universitarios desde 2027, E6 del OfS) es donde no hay sistema instalado todavía.**

## El estado del inmueble escolar: CMMS y modelo de edificio — añadido `p1062`

Un colegio o un campus no gestiona su edificio con el LMS ni con el SIS: lo gestiona con un
**CMMS** (gestión de mantenimiento y órdenes de trabajo) y, cada vez más, con un **modelo IFC**.
Ambas categorías tienen plataforma abierta real y personalizable con IA encima — que es
exactamente el criterio de este fichero (Odoo para ERP, OpenMRS para salud, Moodle para LMS).
🟢 **Y a diferencia del tier LMS, aquí el permisivo tiene mantenimiento.**

🔵 **Cómo se encontraron, porque la lección es reutilizable:** `topic:cmms` devuelve **160**
repositorios; la frase `open source CMMS maintenance management` devuelve **7**, y sus primeros
resultados llevan muertos entre 10 y 14 años. **Factor 23×. Cuando la categoría tiene etiqueta
canónica, la faceta `topic:` mide la categoría y la prosa mide la prosa.**

| plataforma | licencia (leída por bytes `2026-12-04`) | ★ | último push | qué es, y qué permite encima |
|---|---|---|---|---|
| [`Grashjs/cmms`](https://github.com/Grashjs/cmms) (Atlas CMMS) | **AGPL-3.0** · `34 522` B · `4df3c306ddda` | **883★** | `2026-11-30` | El CMMS abierto más completo: web + móvil autoalojado, activos, órdenes de trabajo, mantenimiento preventivo, piezas, proveedores. **La pieza «cliente ya lo corre» de este plano.** 🔴 **AGPL-3.0: integrar por API, no forkear** — un derivado cerrado no es posible, igual que en el tier Open edX/Canvas |
| [`liberusoftware/project-maintenance-laravel-filament`](https://github.com/liberusoftware/project-maintenance-laravel-filament) | **MIT** · `1 072` B · `646ce5c70c0e` | 75★ | **`2026-12-04`** | CMMS en Laravel 13 / PHP 8.5 con panel Filament. **La ruta a producto cerrado y marcado.** 🔴 **La concesión está en `LICENSE.md`, no en `LICENSE`** |
| [`SuperCMMS/Open-Source-CMMS`](https://github.com/SuperCMMS/Open-Source-CMMS) | **MIT** · `1 066` B · `d8ab557c05da` | 46★ | `2026-05-31` | CMMS permisivo genérico, base mínima |
| [`DougTrier/trier-os`](https://github.com/DougTrier/trier-os) | **MIT** · `1 067` B · `4b3d1aa45cfe` | 19★ | `2026-09-18` | **Offline-first**, *scan-to-execute*, órdenes de trabajo de planta. **La variante para el colegio sin red fiable** — y por tanto la que sirve al parque rural de LATAM, India y África |
| [`LTplus-AG/ifc-lite`](https://github.com/LTplus-AG/ifc-lite) | **MPL-2.0** · `16 726` B · `3f3d9e0024b1` | **505★** | `2026-12-04` | El modelo del edificio como plataforma: lectura, consulta, validación y exportación de IFC, visor WebGPU, **servidor MCP con más de 100 herramientas**. 🟢 **MPL-2.0 es copyleft por fichero: un módulo propio que lo consume no se contamina** |
| [`OmarEhab007/cafm-backend`](https://github.com/OmarEhab007/cafm-backend) | **MIT** · `1 065` B · `4826e4c2a864` | 1★ | `2025-08-31` | **El único CAFM escrito explícitamente para colegios** (Spring Boot 3.3, Java 23, multi-tenant). Se cita por ser el único de su clase, **no** como plataforma madura |

🔴 **El hueco de esta tabla, dicho: ninguna de las seis es un producto de educación.** Cinco son
genéricas de instalaciones y una es de AEC. **No existe el «Moodle del inmueble escolar».** Lo que
existe es una plataforma genérica sólida más un deber sectorial muy detallado (ver
`intel/market.md`), y el trabajo de estudio es el **mapeo** entre los dos — que es precisamente lo
revendible. Recetas en `compose/patterns.md` **P542**–**P546**.

🔵 **Y el aviso de integración que vale para todo este tier:** `Grashjs/cmms` es **AGPL-3.0** y las
tres MIT son proyectos de uno o pocos mantenedores. **Para un cliente que exige derivado cerrado,
la combinación defendible es `trier-os` o la de Laravel como base propia + `ifc-lite` (MPL-2.0)
como motor de modelo, dejando Atlas CMMS detrás de una API cuando el cliente ya lo corre.**

## El expediente de vacunación en la plataforma: cada sistema guarda el campo, ninguno computa el deber — añadido `p1063`

🔵 **La pregunta de este pase a la capa de plataforma:** ¿qué plataforma escolar o sanitaria real
puede, hoy, decidir si un niño puede matricularse según el requisito vacunal de su jurisdicción?

| plataforma | licencia (bytes leídos hoy) | ★/forks | último push | qué hace y qué NO hace en este plano |
|---|---|---|---|---|
| [`dhis2/dhis2-core`](https://github.com/dhis2/dhis2-core) | **BSD-3-Clause** · `1 517` B · `4fc00af93f1b` | 362★/411f | `2026-12-05` | 🟢 **La mejor base del plano y la única permisiva.** Es el registro de inmunización de facto en buena parte de África y Asia, con paquetes de metadatos EIR listos. 🔴 Pero es **sanitario**: no tiene matrícula, ni curso, ni la noción de «requisito de admisión». Y el paquete `IMM_EIR` que lo especializa **no tiene licencia** |
| [`openmrs/openmrs-core`](https://github.com/openmrs/openmrs-core) | **MPL-2.0** · `18 199` B · `cdac49b80fab` | 2.011★/4.511f | `2026-12-04` | Historia clínica con inmunizaciones. 🔴 Igual que DHIS2: el niño es paciente, no alumno. Copyleft por fichero |
| [`openemr/openemr`](https://github.com/openemr/openemr) | **GPL-3.0** · `35 147` B · `8ceb4b9ee5ad` | 5.662★/3.165f | `2026-12-05` | EHR completo con seguimiento de inmunización e informes. 🔴 **GPL-3.0**: útil como sistema desplegado, inviable para incrustar en producto cerrado |
| [`moodle/moodle`](https://github.com/moodle/moodle) | **GPL-3.0** | 7.685★/7.725f | `2026-12-04` | 🔴 **LMS: no tiene expediente de salud en absoluto.** Se nombra para cerrar la pregunta, no como candidato |
| [`frappe/education`](https://github.com/frappe/education) | `NOASSERTION` (fichero de 19 B, cuestión abierta ya registrada en este fichero) | 722★/511f | `2026-12-04` | SIS con admisión y matrícula. 🔴 Ninguna evidencia de campo de inmunización; la concesión sigue sin resolver desde `p942` |

★★★ **LA COSTURA, y es la misma de `pase 20` y `pase 21` en un dato más sensible: LOS DOS LADOS
EXISTEN Y SON MADUROS, Y NO SE HABLAN.** El lado sanitario (DHIS2, OpenMRS, OpenEMR) tiene el
expediente vacunal y el motor de evaluación clínica; el lado educativo (Moodle, frappe/education,
OpenEduCat, openSIS) tiene la matrícula, el curso y el expediente del alumno. 🔴 **El único artefacto
de integración registro↔plataforma que existe en el mundo es
[`openhie/openhim-mediator-timr-dhis2-tz`](https://github.com/openhie/openhim-mediator-timr-dhis2-tz)
— 2★, SIN LICENCIA, inactivo desde `2023-07-27`, y conecta dos sistemas SANITARIOS entre sí
(TImR→DHIS2), no uno sanitario con uno educativo.** 🔵 **El puente escuela↔registro de inmunización
no existe en ninguna licencia, en ninguna región. Ese es el producto.**

🟢 **El incumbente comercial, nombrado para que no se descubra en la reunión:** **Magnus Health** se
describe como plataforma de salud escolar en la nube centrada en seguimiento, verificación y gestión
del expediente vacunal para K-12, campamentos de verano y organizaciones juveniles. Es
**propietario**. 🔵 **Que el único producto vertical identificado del plano sea cerrado, y que el
motor de reglas sea LGPL de un departamento de salud municipal, define la posición: no se compite con
Magnus en producto, se entrega el puente y el mapeo normativo que Magnus no publica.**
⚠️ Magnus se identificó a partir de un *listicle* de directorio de software, no de su propia
documentación; no se verificó su alcance ni su precio.

🔴 **Y la ausencia estructural que un escáner de licencias no ve:** ninguna de las cinco plataformas
de la tabla publica un **modelo de requisito vacunal por jurisdicción** — ni esquema, ni fichero, ni
tabla. El único del mundo es el de `ChikaraHealthRecords/immunization-validator`, que tiene cero
estrellas y ninguna licencia. ⚠️ **Esto se establece por censo de vocabulario sobre el plano y por
lectura del README de los candidatos, NO abriendo los cinco esquemas de base de datos; se etiqueta
como inferencia fuerte, no como medición.**

## La idoneidad del personal en la plataforma: en Inglaterra es UNA CATEGORÍA DE PRODUCTO ENTERA, y en abierto no existe — añadido `p1064`

🔵 **El hallazgo vertical del pase es una asimetría de mercado, no una lista de plataformas.** El
*Single Central Record* (SCR) —el registro que la ley inglesa obliga a cada colegio a mantener con
todas las verificaciones de su personal— **sostiene un sector de proveedores propio**, con producto
específico para grupos de colegios (MAT). En abierto: **cero**.

### Tier A — El SCR como categoría comercial (EMEA · Inglaterra)

| Plataforma | Qué resuelve | Lectura |
|---|---|---|
| **School SCR** (`schoolscr.co.uk`) | SCR dedicado con panel para **MAT** (grupos de colegios) | Declara **auditoría automática cada 24 h** del registro, alertas por discrepancia y **pedido de verificaciones desde la propia plataforma**. Declara integración **en tiempo real con Arbor** |
| **Online SCR** (`onlinescr.co.uk`) · **SkoolSpot** (`skoolspot.com`) | SCR como producto autónomo | Competidores directos: el nicho tiene al menos tres proveedores |
| **The Access Group — HR for Education** | SCR como módulo de un RRHH sectorial | El SCR vive en RRHH, no en el SIS. Ésa es la frontera que rompe el dato |
| **Zelt** | SCR desde RRHH generalista | Entra al nicho desde fuera del sector |

⚠️ **Todas estas lecturas provienen de páginas de marketing de los propios proveedores, varias de
hace 1–2 años. Las capacidades declaradas NO están verificadas.** Se fichan porque **prueban que el
nicho existe y se paga**, no porque se recomiende ninguna. 🔴 **Y no se pudo confirmar** si Bromcom,
CPOMS/Raptor o Every tienen módulo SCU propio: la consulta no devolvió nada sobre ellos.

### Tier B — Lo que hay en abierto para montar esto encima

| Plataforma / pieza | Licencia (bytes leídos) | Rol posible | Límite honesto |
|---|---|---|---|
| [`DFE-Digital/check-childrens-barred-list`](https://github.com/DFE-Digital/check-childrens-barred-list) | 🟢 **MIT** · 1.091 B · `5a22fb5576a5` | **El consultante**: servicio Rails de grado producción, con PII cifrada y rotable, `search_log` y DfE Sign-in | Es **el lado del REGULADOR**, no el del colegio: resuelve *responder* la consulta, no *gestionar el expediente* del centro |
| [`SFDO-Community-Sprints/au-credential-check`](https://github.com/SFDO-Community-Sprints/au-credential-check) | 🟢 **BSD-3-Clause** · 1.549 B · `9bee6dfb5f0c` | **El modelo de datos**: `Credential__c` / `Credential_Type__c` / `Credential_Request__c` sobre Salesforce NPSP | 0★, un mes de vida, y arrastra Salesforce entero como dependencia de plataforma |
| **Moodle · OpenEduCat · Odoo · Frappe/HRMS** (ya fichados en esta base) | varias, ver sus fichas | El SIS/LMS donde vive la persona | 🔴 **NINGUNO tiene módulo de idoneidad del personal.** Verificado por ausencia en las ocho consultas de sustrato de `1064-F1` |

### El hueco, dicho con precisión porque es el entregable

🔴 **No existe en el mundo una implementación abierta del Single Central Record.** Y el registro no es
una tabla trivial: KCSIE obliga a consignar, por persona y por rol, **qué verificación se hizo, cuándo,
quién la vio y qué se concluyó**, con la lista de inhabilitados como comprobación separada de la
verificación ampliada.

🔵 **La forma de la oportunidad, y por qué es de plataforma y no de consultoría:** los cuatro regímenes
del pase piden **el mismo objeto con cuatro relojes distintos** — Victoria obliga a *registrar y
reportar* al regulador desde el `2026-10-19`; Ponta Grossa plantea renovación **cada seis meses**;
Japón da hasta el **2029-12-24** para la plantilla preexistente; Chile distingue inhabilidad
**perpetua** de **temporal hasta 10 años**. => **Lo que se construye una vez es el modelo
credencial–tipo–vencimiento con cadencia PARAMETRIZADA POR JURISDICCIÓN; lo que se configura por
cliente es el reloj.** Un SCR cableado al calendario inglés no sirve en Victoria y es ilegal de
asumir en Brasil.

## El tier vertical del reconocimiento del título extranjero: **dos redes continentales, un registro nacional y un raspador de Windows** — añadido `p1065`

🔵 Los sistemas reales que una autoridad competente puede desplegar o integrar hoy, con la concesión leída por bytes. **No hay ningún «Odoo del reconocimiento»: lo que existe son REDES DE INTERCAMBIO (EMEA) y REGISTROS DE PUBLICACIÓN (North America); el expediente de decisión en sí no tiene implementación abierta en ninguna región.**

| Sistema | Repo | Licencia | Qué es, y qué resuelve exactamente |
|---|---|---|---|
| **EMREX / ELMO** | [`emrex-eu/elmo-schemas`](https://github.com/emrex-eu/elmo-schemas) | 🔴 **MIT *y* EUPL-1.2, en conflicto** (`1.061` B / `13.793` B) | El **esquema XML** del expediente académico transferible entre instituciones europeas, con firma `xmldsig` y países ISO de Europass. `12` ficheros: `schema.xsd`, tres ejemplos (`example.xml`, `-de`, `-nl`), `CHANGELOG`. **Es el formato, no el flujo.** |
| **EMREX (norma + pasarela)** | [`emrex-eu/standard`](https://github.com/emrex-eu/standard), [`emrex-eu/emrex-gateway`](https://github.com/emrex-eu/emrex-gateway) | 🟡 **EUPL-1.2** | La especificación EMREX y, lo relevante en 2026, **la pasarela entre EMREX y la cartera DC4EU** — el puente entre el intercambio académico europeo y la credencial digital de la UE. `push=2026-07-22`. |
| **Erasmus Without Paper (EWP)** | [`erasmus-without-paper/ewp-registry-service`](https://github.com/erasmus-without-paper/ewp-registry-service) + `ewp-reference-connector` + specs | 🟢 **MIT** (`1.183` / `1.184` B) | La **red interinstitucional** completa: servicio de registro (descubrimiento de quién expone qué API), conector de referencia, y specs por dominio — **acuerdos interinstitucionales (`iias`), acuerdos de aprendizaje (`omobility-las`) y expedientes de notas (`imobility-tors`)**. 🟢 **`push=2026-12-02`, cuatro días antes de este pase: está VIVO.** ⚠️ Ramas `stable-vN`, nunca `main`. |
| **Credential Engine / CTDL** | [`ChelseaKR/ctdl-validate`](https://github.com/ChelseaKR/ctdl-validate) | 🟢 **Apache-2.0** (`11.358` B) | **Validación estructural determinista de CTDL JSON-LD antes de publicar** al Credential Registry de EEUU. `188` ficheros, `50` módulos de test, `10` comprobaciones, `v0.2.1` desde etiqueta firmada, en PyPI, y **ejecutable en el navegador por WebAssembly para que el payload no publicado no salga de la pestaña**. `push=2026-12-04`. |
| **CTDL (extracción + puente de calidad)** | [`Cooperation-org/ctdl-extract-demo`](https://github.com/Cooperation-org/ctdl-extract-demo) · [`EQAR/deqar2ctdl`](https://github.com/EQAR/deqar2ctdl) | 🟢 **MIT** (`1.089` B) · 🔴 **SIN LICENCIA (probada)** | Extracción determinista de catálogos de cursos a CTDL; y **el puente DEQAR↔Credential Engine**, es decir **el único artefacto que conecta el registro europeo de agencias de calidad con el registro estadounidense de credenciales — y NO TIENE CONCESIÓN.** |
| **Learning and Employment Records** | [`skybridgeskills/ler-interoperabilty-tests`](https://github.com/skybridgeskills/ler-interoperabilty-tests) | 🟢 **MIT** (`1.073` B) | Tests de interoperabilidad LER orientados a desarrollador. `push=2026-10-09`. La capa de verificación del lado del empleador en North America. |
| **DigiLocker (verificación con prueba de conocimiento cero)** | [`YadlaMani/wisk`](https://github.com/YadlaMani/wisk) · [`anon-aadhaar/anon-digilocker`](https://github.com/anon-aadhaar/anon-digilocker) | 🟢 **MIT** (`1.085` / `1.076` B) | India: verificación de documentos de DigiLocker con **pruebas SNARK y divulgación selectiva**. ⚠️ `anon-digilocker` sin tocar desde `2024-08-16`. **Es el único tier regional que ataca el problema por criptografía en vez de por consulta a un registro.** |
| **Plataforma Carolina Bori (Brasil)** | [`PvMDragonic/graduacoes-scraper`](https://github.com/PvMDragonic/graduacoes-scraper) | 🟢 **Apache-2.0** (`11.357` B) | 🔴 **Un RASPADOR Selenium de la plataforma federal brasileña de revalidación de diplomas — `4` ficheros, y `import winreg` en el ámbito del módulo lo hace SOLO-WINDOWS (no llega ni a importar en Linux).** Automatiza la *consulta de procesos*, no la decisión. |
| **Revalidação (Brasil, hecho a propósito)** | [`luvanz-code/revalida`](https://github.com/luvanz-code/revalida) | 🔴 **SIN LICENCIA (probada: 8/8 → 404)** | *"Aplicação web para revalidação de diplomas de graduação estrangeiros"*. **El único artefacto del mundo hecho expresamente para el deber en LATAM, y nadie puede usarlo.** |

🔴 **★★★ LA ASIMETRÍA QUE VENDE EL PLANO, Y ES LA SEGUNDA CONFIRMACIÓN INDEPENDIENTE DEL EJE DE `p1064`.** `p1064` concluyó: *«el obligado no tiene API, así que raspa — y raspar es incompatible con los datos que maneja»*. **Aquí vuelve a aparecer, en un plano distinto y peor: el obligado brasileño no raspa un formulario municipal, raspa UNA PLATAFORMA FEDERAL, y lo hace con automatización de navegador de escritorio atada a Windows y al registro de Windows.** ⇒ 🔴 **EMEA resolvió esto con una RED (EWP: registro de descubrimiento + APIs por dominio + conector de referencia, todo MIT y vivo). LATAM lo resuelve con Selenium. North America lo resuelve con un REGISTRO publicable y un validador determinista. **La pregunta de apertura de cualquier compromiso en este plano es: ¿su jurisdicción expone una API de reconocimiento, o lleva años conduciendo un navegador contra un portal estatal?**

⚠️ **Lo que NINGUNO de estos sistemas hace, y es el hueco nombrable del pase:** **ninguno implementa el EXPEDIENTE DE DECISIÓN** — la resolución motivada de equivalencia, con su autoridad, su plazo, su fundamento normativo y su vía de recurso. EMREX/EWP mueven el expediente académico; CTDL/LER publican y verifican la credencial; DigiLocker prueba su autenticidad. **La decisión administrativa de equivalencia no tiene implementación abierta en ninguna de las cuatro regiones.**

## El tier vertical de la primera infancia: **no hay plataforma desplegable, y el techo del tier es una ficha de licencia FALSA** — añadido `p1066`

🔵 Tier de plataformas del plano del **registro / licencia del proveedor de cuidado infantil**. Medido por censo de consulta con techo de estrellas y concesión leída por bytes, no por catálogo.

| Consulta | `total_count` | Techo ★ | Qué hay realmente | Adoptable |
|---|---|---|---|---|
| `nursery management system` | **426** | 12★ | 🔴 **Viveros de PLANTAS** en el 1.º, 3.º y 4.º puesto por estrellas | 🔴 no |
| `kindergarten management system` | **172** | **17★** | 🔴 [`Gracelaura/kindergarten-management-system-frontend`](https://github.com/Gracelaura/kindergarten-management-system-frontend) — **`MIT` según la API, SIN fichero de licencia en 8 rutas de su `main` resuelta**. Y es *frontend* solo | 🔴 **no** |
| `childcare management system` | 83 | 2★ | 🔴 `jerrolt/childcare`, `MohamedSaid16/NurseryManagementSystem`, `dexitional/childcare360` — sin concesión | 🔴 no |
| `creche management system` | 13 | 2★ | 🟡 `Tech4socialsector/ShishuGhar_Mobile` / `_Web` (India, sector social) — sin concesión | 🔴 no |
| `daycare management open source` | 3 | 3★ | 🔴 El 1.º es **alojamiento CANINO** (`redhat-beyond/Hotails`, MIT `1.071` B `afa488765dc6`). El único con concesión es [`PierAlbertoPierini/ChildCareManagementSystem`](https://github.com/PierAlbertoPierini/ChildCareManagementSystem) (**MIT** `1.092` B `4426f86753c9`, 1★, `push=2025-08-21`) | 🟡 **sólo ése** |
| `odoo childcare` | 1 | 2★ | 🔴 [`vertelab/odoo-project_childcare`](https://github.com/vertelab/odoo-project_childcare) — módulo **Odoo real**, pero **sin concesión** (`master` resuelta) | 🔴 no |

🔴 **Siete filas de censo y una sola candidata adoptable, a `1★` y sin tocar en 15 meses.** `NadunKulatunge/KidsCave` (9★) es `NOASSERTION` y tampoco sirve fichero en `master`. ⇒ **El veredicto de `928-R1` para este fichero —*«no new deployable platform appeared»*— se extiende a la primera infancia, y con un agravante: aquí no hay ni siquiera un tier copyleft que forkear. No hay Moodle de las guarderías.**

🔴 **★★ EL AVISO QUE MÁS DINERO AHORRA EN ESTE TIER, Y ES NUEVO.** El techo del tier (`17★`) **pasa cualquier filtro mecánico de licencia**: su ficha de GitHub dice `MIT`. Probado contra su rama por defecto **resuelta** en 8 rutas, **no sirve concesión alguna**. 🔵 Y el defecto **inverso** vive en el mismo plano: `CanaryInAMine/Canary` dice `NOASSERTION` y sirve MIT íntegro. ⇒ **Un tier vertical no se puede cribar por el campo `license`. En este plano habría dado exactamente el repo equivocado como primera recomendación.** Cuenta completa en `agents/trending.md` `1066-A4` y `repos/trending.md` `1066-R2`.

🔵 **Y el homónimo de este tier es el nombre británico del objeto regulado.** En Inglaterra el centro se llama **`nursery`**, y en GitHub `nursery` significa **vivero**: `426` repos con el techo de estrellas entero en horticultura. ⇒ **Regla de búsqueda del tier, y vale más allá de este plano: mide por el nombre del RÉGIMEN (`Ofsted`, `ACECQA`, `CCDF`, `SGB VIII`), nunca por el nombre local del sitio.** Es el desplazamiento semántico de `transcript` (`p1065`) en segunda instancia, y ahora con dos casos es patrón (`T170`).

🟢 **Lo que SÍ se compone, y es la lectura comercial de este tier.** La plataforma no existe, pero **sus tres insumos sí y son permisivos**: transporte de registros públicos vía MCP ([`equinoxaifinance-rgb/civicdataforge-mcp`](https://github.com/equinoxaifinance-rgb/civicdataforge-mcp), MIT), comparación documento-contra-norma ([`BackPR/carerules`](https://github.com/BackPR/carerules), Apache-2.0) y lectura de calificaciones del regulador ([`aussiedatagal/childcare-quality-ratings`](https://github.com/aussiedatagal/childcare-quality-ratings), MIT). ⇒ **El entregable del estudio es el expediente de cumplimiento del operador, no un SIS de guardería.** Recetas en `compose/patterns.md` `P562`–`P565`.

## El tier vertical del cierre del proveedor: **no hay plataforma, y los cuatro términos jurídicos del plano están OCUPADOS por vocabulario de programador** — añadido `p1067`

🔵 **Censo del `2026-12-07` por `gh api search/repositories`, con el denominador ENUMERADO y cada techo de estrellas ATRIBUIDO uno por uno antes de escribir.**

| Consulta | Repos | Techo ★ | Qué devuelve de verdad | ¿Plataforma del plano? |
|---|---|---|---|---|
| `provider default` | **692** | `cyberpapiii/chipotlai-max` **1.598★** | 🔴 **CONFIGURACIÓN DE SOFTWARE.** «Proveedor por defecto» de LLM/API: el 1.º es un *fork* de OpenCode, el 3.º un *«default multi-provider LLM adapter»*. **Cero del plano** | 🔴 no |
| `diploma digital` | **392** | `CyberSortir936/stm32digitalReverb` **18★** | 🔴 **UN PEDAL DE REVERB PARA GUITARRA** (STM32). Le siguen cursos: *ASICs_Design_Diploma*, *Diploma of Digital and Interactive Games*. **`diploma` en GitHub = curso que alguien aprobó, no documento que una institución expide** | 🔴 no |
| `acervo academico` | **60** | `AIExxplorer/ACERVO_DE_MEDICINA_VETERINARIA` **19★** | 🔴 ★★★ **REFERENTE INVERTIDO.** Para el MEC es *el archivo del registro ACERCA de los alumnos*; en GitHub es *la colección de apuntes PARA los alumnos* (`unifal-cc-acervo` 15★: «provas e outros materiais») o un **catálogo de biblioteca** | 🔴 no |
| `student protection plan` | **13** | `Sfedfcv/redesigned-pancake` **287★** | 🔴 **VOLCADOS DE CONTENIDO AJENO.** El 1.º es un **raspado de las páginas de documentación de GitHub** (su descripción empieza *«Skip to content github / docs…»*); el 2.º (`jettbrains/-L-`, 178★) es un **informe del W3C**. **Cero es el instrumento de la OfS** | 🔴 no |
| `closed school records` | **4** | `traoremakan483-prog/maison-espoir-app` **1★** | 🔴 CRUD escolar corriente (centro de logopedia en Bamako; un *Student Record Manager* de consola). **Ninguno trata el cierre** | 🔴 no |
| `acervo academico digital` | **7** | `RafaelSinhorini/Biblioteca_Acervo_digital_vers3` **0★** (MIT) | 🔴 **7 de 7 son trabajos de clase de BIBLIOTECA**; uno empujado el **`2026-12-03`**, cuatro días antes de este pase, y sigue siendo coursework | 🔴 no |
| `administrador de cierre` | **3** | `JuanCVO/restaurante-saas` **1★** | 🔴 **CIERRE DE CAJA.** Punto de venta y «cierre diario» de micronegocios. **El término de arte EXACTO de la Ley 20.800 chilena devuelve software de caja registradora** | 🔴 no |
| `teach-out plan` | **1** | `VinayNarne/whiteboard-tutor` **0★** (MIT) | 🔴 **ACCIDENTE DE TOKENIZACIÓN:** *«An AI tutor that **teaches out** loud while it draws on a whiteboard»*. **El único acierto del término CENTRAL del plano es un adverbio partido** | 🔴 no |

🔴 **Ocho filas de censo y CERO candidatas adoptables.** Más los nilos limpios: `tuition protection` → **`0`**, `transcript custodian` → **`0`**, `orderly wind-down education` → **`0`**, `institutional closure higher education` → **`0`**, `plan de cierre universidad` → **`0`**, `termo de aceite acervo` → **`0`**, `学校 閉校 記録` → **`0`**, `ESOS tuition protection service` → **`0`**, `CRICOS provider default` → **`0`**. ⇒ **La plataforma del cierre no existe en ningún idioma medido.**

🔴 ★★★ **EL AVISO QUE MÁS TIEMPO AHORRA EN ESTE TIER, Y ES UNA ESPECIE NUEVA DE HOMÓNIMO.** Las especies que esta KB ya tenía eran **de dominio ajeno** (`nursery` → horticultura, `p1066`) y **de sector nuevo** (`transcript` → registro de chat, `p1065`). **Aquí la colisión es por REFERENTE INVERTIDO DENTRO DEL MISMO DOMINIO Y EL MISMO IDIOMA:** `acervo acadêmico` significa, para el regulador brasileño, **el archivo de la secretaría sobre los alumnos**, y para el desarrollador brasileño **la colección de materiales de los alumnos**. **Las mismas dos palabras, el mismo idioma, el mismo sector, el poseedor al revés.** ⇒ **No se detecta con un filtro de dominio ni de idioma: sólo atribuyendo los primeros resultados uno por uno.**

🟡 **Y el techo de `student protection plan` revela una especie de ruido que conviene nombrar aparte: EL REPOSITORIO-VOLCADO.** `redesigned-pancake` (**287★**) y `jettbrains/-L-` (**178★**) no son software ni documentación propia: son **páginas ajenas pegadas en un repositorio** (la documentación de GitHub; un informe del W3C). Acumulan cientos de estrellas y encabezan por relevancia textual cualquier consulta de prosa jurídica. ⇒ **Descártense ANTES de contar, igual que el decoy CJK: su firma es una descripción que empieza con la navegación de la página de origen («Skip to content…»).**

🟢 **Lo que SÍ se compone, y es la lectura comercial de este tier.** La plataforma no existe, pero el plano **no necesita una plataforma educativa: necesita una tubería archivística**, y ésa está completa y medida (`repos/foundations.md`, 8 filas): **OCR (`tesseract`, Apache-2.0) → legibilidad (`OCRmyPDF`, MPL-2.0) → conformidad PDF/A (`veraPDF`, eligiendo MPL) → cotejo de metadatos (`apache/tika`, Apache-2.0) → destino institucional (`DSpace`, BSD-3-Clause)**. 🔴 **La única pieza que falta —el empaquetado con manifiesto— tiene implementación de referencia a `279★` y SIN concesión (`bagit-python`), así que se reimplementa el formato (`1067-G10`).** ⇒ **El `verticals` de este plano es, por primera vez en este árbol, una ESTANTERÍA PRESTADA que funciona mejor que la propia.**

⚠️ **Y una comparación de sistema personalizable, por honestidad de alcance:** de todo lo medido, el único sistema **desplegable y completo** que hace el trabajo del plano es **`archivematica`** — y es **AGPL-3.0**, copyleft de red. ⇒ **Se despliega para el cliente y se le entrega la operación; NO se empotra ni se revende como producto propio. Esa decisión hay que tomarla en la propuesta, no en el *sprint* 3.**

## El tier vertical de la garantía financiera de entrada: **no hay plataforma del plano en ningún sitio, y el análogo funcional más cercano es de OTRO SECTOR, de UN país, y SIN concesión** — añadido `p1068`

🔵 **Pase 30 (`p1068`, 2026-12-07).** Buscado el tier de plataformas desplegables del plano de la garantía financiera de entrada al mercado educativo. **Resultado: no existe.** No hay ningún Odoo/OpenMRS/Moodle de este deber — ni comercial abierto ni público.

### El análogo funcional, y lo que le falta

| Plataforma / artefacto | Repo | Licencia (MEDIDA) | Sector | Por qué es el análogo |
|---|---|---|---|---|
| Simulador de pólizas de cumplimiento | [`HelmerH7319/Simulador-polizas-cumplimiento-Colombia`](https://github.com/HelmerH7319/Simulador-polizas-cumplimiento-Colombia) | ⛔ **NINGUNA** — ausencia probada con **68 sondas** (17 nombres × 4 ramas) | **Obra civil, Colombia** | **Cotiza las pólizas de fianza que exigen los contratos**: es exactamente el acto del plano, en otro oficio |
| Raspador del registro CRICOS | [`ruby-journal/cricos_scrape.rb`](https://github.com/ruby-journal/cricos_scrape.rb) | **MIT** ✅ `1.070 B` / `3badaeaa2890` | Educación internacional, Australia | Único artefacto con concesión que toca el registro donde vive la garantía |
| Panel de cambios CRICOS 2025-2026 | [`pdparker/cricos-dashboard-2025-2026`](https://github.com/pdparker/cricos-dashboard-2025-2026) | ⛔ **NINGUNA** — ausencia probada con **68 sondas** | Educación internacional, Australia | El artefacto más FRESCO del plano (empuje **2026-07-27**) y no se puede adoptar |

🔴 **Las tres filas son reales y verificadas; son tres porque hay tres. Dos de las tres no tienen concesión, y la que la tiene lleva 5 años sin empuje (2021-09-13).**

### El patrón del tier, y es el TERCER pase consecutivo con la misma forma

**`p1065` (reconocimiento del título) encontró «inventario, no integración». `p1066` (registro del proveedor de primera infancia) encontró que el único artefacto del lado del regulador no tenía concesión. `p1068` encuentra las dos cosas a la vez:** lo que existe de este plano es **INVENTARIO** (raspar y mostrar el registro), nunca **CUMPLIMIENTO** (calcular, constituir y mantener la garantía), **y lo más fresco no tiene concesión.**
⇒ 🟢 **Lectura comercial: el tier vertical de este plano no se COMPONE, se CONSTRUYE — pero no desde cero, porque el sustrato contable existe y es permisivo** (ver `repos/foundations.md` de este pase, diez filas medidas). **La capa ausente no es un producto: es un MODELO DE DATOS de pocos campos más una tabla de decisión por jurisdicción.**

### Los cuatro términos jurídicos del plano, y quién ocupa su nombre

**Ninguno de los cuatro está libre en el espacio de nombres abierto:** `surety` → **818** repos (seguros, *bail bonds*, *fintech*); `bank guarantee` → **196** (banca); `fianza` → **165** (**dos de los ocho primeros son bonos de la ECONOMÍA DE AGENTES de IA**); `ESOS` → capturado a la vez por **External Secrets Operator** de Kubernetes y por el pronombre español **«esos»**. ⇒ ⚠️ **Consecuencia práctica para quien busque proveedores o talento: NO se puede cribar este plano por palabra clave. Hay que cribar por JURISDICCIÓN y por REGISTRO.**


## El tier vertical del seguro obligatorio: **CERO plataformas del plano en el mundo abierto, y el análogo funcional más cercano es de SALUD, lleva la AGPL por referencia y elige foro en Berna**

🔵 **Pase 31 (`p1069`, 2026-12-07).** Buscado el tier de plataformas desplegables y personalizables del plano del seguro obligatorio del proveedor educativo. **Resultado medido: NINGUNA plataforma de gestión escolar del mundo abierto tiene módulo de seguros, pólizas o riesgo.** Lo digo como medición, no como impresión: lo busqué por plataforma y por módulo, y **lo único con «seguro» dentro es `openIMIS`, que es financiación SANITARIA.**

| Plataforma | Repo | Licencia (medida hoy) | ¿Módulo de seguro / póliza / riesgo? | Papel realista |
|---|---|---|---|---|
| **Moodle** | https://github.com/moodle/moodle | 🟢 **GPL-3.0** `COPYING.txt` · 35.147 B · `sha256:8ceb4b9ee5ad` | ⛔ **No** | LMS. No es el sistema donde vive una póliza. |
| **Gibbon** | https://github.com/GibbonEdu/core | ⚠️ **GPL-3.0** `main/LICENSE` · 35.121 B · `sha256:93178a43d6d3` | ⛔ **No** | 🟢 **El mejor candidato de ACOPLE: es el sistema de registro del centro, y una póliza es un registro con vigencia, importe y titular.** |
| **OpenEduCat** | https://github.com/openeducat/openeducat_erp | 🔴 **LGPL-3.0, DOS referencias ROTAS** · 8.241 B · `sha256:528f84036800` | ⛔ **No** | ERP sobre Odoo. **Concesión incompleta tal como se distribuye: ver `repos/foundations.md`.** |
| **Frappe Education** | https://github.com/frappe/education | 🔴 **«GPL-3.0» en 19 B** · `sha256:1fcecf395312` | ⛔ **No** | Módulo sobre Frappe. **El fichero de licencia es un PUNTERO, no una concesión.** |
| **openIMIS** | https://github.com/openimis/openimis-dist_dkr | 🔴 **AGPL-3.0 por referencia + FORO EN BERNA** · 1.852 B · `sha256:aaff36f690e0` | 🟡 **Sí, pero de SALUD** | **El análogo funcional más cercano del mundo: gestiona esquemas de seguro, afiliación, cobertura y siniestros. NO es educación, y su rider de foro es un bloqueo comercial declarado.** |

⇒ 🔴 **EL HUECO VERTICAL, FORMULADO COMO SE VENDE: no falta un «módulo de seguros». Falta el REGISTRO DEL REQUISITO.** Las cinco plataformas saben quién es el alumno, quién el centro y quién el titular; **ninguna sabe qué cobertura le exige SU jurisdicción, por cuánto, con qué vigencia y contra qué norma.** Y eso cambia por región de una manera que ninguna plantilla cubre: **una CIFRA en Florida (`100.000` / `300.000` USD), un ARTÍCULO del código civil en Argentina (art. 1767, con el importe delegado al regulador de seguros), una ORDENANZA MUNICIPAL en España, y un reglamento estatal CON EL IMPORTE AÚN SIN FIJAR en Guanajuato.**
⇒ 🟢 **Por tanto el entregable vertical es de `~6` campos sobre `Gibbon` (jurisdicción · norma · tipo de cobertura · importe mínimo · vigencia · prueba documental), no un producto.** **Es la misma forma que `p1068` encontró para el registro del actor sobre Dependency-Track: la capa ausente es un MODELO DE DATOS.**

⚠️ **CERO PERMISIVAS EN EL TIER VERTICAL, y es la cuarta vez que este árbol lo mide así.** `Moodle` y `Gibbon` son GPL, `OpenEduCat` LGPL con la concesión rota, `Frappe Education` un puntero de 19 B y `openIMIS` AGPL con rider. **Para un entregable cerrado, el acople es por INTEGRACIÓN (API/plugin), nunca por fork.**

## El tier vertical del deber de notificar la brecha: **CERO plataformas del plano, el único artefacto EDUCATIVO del tier concede su licencia POR REFERENCIA EN `738 B`, y el análogo funcional más cercano es de SANIDAD** — añadido `p1070`

🔵 **Pase 32 (`p1070`, 2026-12-07).** Buscada una plataforma vertical que gestione el **ciclo de la brecha de datos del alumno** (detección → registro → evaluación de riesgo → aviso a la autoridad → aviso a la familia → reclamación al proveedor). **No existe en ningún sitio del mundo abierto.** **Es el cuarto pase consecutivo con esta forma** (`p1067`, `p1068`, `p1069`, `p1070`), y por la regla de esta casa se escribe el NIL con lo que se buscó, en vez de rellenarlo.

### Los NIL, con la consulta exacta que los produjo

| Consulta (`search/repositories`) | `total_count` | Atribución |
|---|---|---|
| `school incident reporting GDPR` | **0** | Nada. Ni un repositorio en el mundo. |
| `breach notification letter generator` | **0** | Nada. **El artefacto más obvio del plano —generar la carta— no existe.** |
| `PII redaction agent education` | **0** | Nada. |
| `student data privacy agreement` | **3** | **Los tres son ruido:** un volcado de documentación del W3C (`178★`, GPL-3.0), un repo-basura de `287★` sin licencia, y un comparador de métodos de evaluación (MIT, sin relación). |
| `consent management education` | **9** | **UNO** sirve (`terracotta`, abajo); el resto es sanidad genética, un «remote access tool» y dos productos sin licencia. |

### El único artefacto EDUCATIVO del tier, y su concesión hay que corregirla

**[`zavora-ai/mcp-student-records`](https://github.com/zavora-ai/mcp-student-records)** — servidor MCP de expediente del alumno (alumnos, cursos, matrícula, notas) **con registro de accesos FERPA como característica de primera clase**, en Rust, `1★`, push 2026-08-13. **Es la única pieza del tier que sabe qué es un alumno.**

🔴 **Esta base lo publica como «🟢 Apache-2.0 (payload-read)». CORREGIDO HOY CON BYTES: `main/LICENSE` = `738 B` · `sha256:b3886fcd4f82`, y leído COMPLETO es el ENCABEZADO de la Apache-2.0, no la licencia** — título, versión, la URL `apache.org/licenses/LICENSE-2.0`, el descargo `AS IS` y `Copyright 2026 Zavora AI`. **`738 B` no pueden contener un texto de `11.357 B`.** ⇒ **La concesión es POR REFERENCIA.** 🟢 **No es una reversión: el ánimo es Apache-2.0 y la incorporación por URL es corriente y por lo general eficaz.** ⚠️ **Pero la ficha debe decirlo, y explica por qué la API dice `NOASSERTION`.** **Tercer caso de concesión por referencia de esta base** — tras `openIMIS` (AGPL por referencia **+ foro en Berna**) y `openeducat` (LGPL que promete la GPL *«al final»* y no la incluye) — **y el único de los tres SIN cláusula añadida: es el caso BENIGNO de la especie, y sirve de control.**

### El análogo funcional, y está en el sector equivocado

**[`The-Swarm-Corporation/MedGuard`](https://github.com/The-Swarm-Corporation/MedGuard)** — MIT limpia (`1.074 B` · `187603d159fb`), `20★` — *«ensures HIPAA compliance for LLM agents»*. ⇒ 🔴 **Existe la pieza que garantiza el régimen de datos sensibles de UN sector sobre agentes LLM, y ese sector es SANIDAD.** **El equivalente educativo —el mismo patrón sobre FERPA/RGPD/LGPD y el expediente del alumno— NO EXISTE.** ⇒ ★★ **Y eso es una especificación de producto, no una queja: el hueco tiene una plantilla probada a la que mirar, en MIT, en el sector vecino.**

**[`terracotta-education/terracotta`](https://github.com/terracotta-education/terracotta)** — Apache-2.0 (`11.323 B` · `6dc0e068dcf3`, **variante histórica auténtica del apéndice con llaves**, ver `repos/trending.md`), `22★`, push 2026-12-04 — *plug-in* de LMS para ensayos controlados aleatorizados en educación, **con gestión de consentimiento de participantes**. 🔵 **Es lo más cerca que el tier llega: una plataforma educativa real, permisiva, que ya modela CONSENTIMIENTO del alumno.** ⚠️ **Pero su objeto es la investigación educativa, no la brecha: no tiene registro de incidentes, ni reloj, ni cadena de encargados.**

### El patrón del tier, por cuarta vez y ahora con una causa nueva

⚠️ **CERO PERMISIVAS DESPLEGABLES DEL PLANO, y la causa aquí NO es la que este árbol viene midiendo.** En `p1067`–`p1069` el tier estaba vacío porque **el deber era raro y de nicho**. Este plano es lo contrario: **`student data privacy` da `356` repos y `FERPA` `292`.** ⇒ 🔴 **El tier está vacío NO POR ESCASEZ DE SUMINISTRO SINO POR DESALINEACIÓN: hay centenares de piezas de privacidad y ninguna está envuelta como plataforma para un centro educativo.** **Lo que falta no es código: es el ENVOLTORIO SECTORIAL.**

⇒ 🟢 **Por tanto el entregable vertical es CONCRETO y es de ~7 campos sobre una plataforma educativa ya instalada (`Gibbon`, `Moodle` por LTI/REST, o el propio `terracotta`): `jurisdicción · rol (responsable/encargado) · reloj legal · destinatario del aviso · umbral de riesgo · evidencia de detección · reclamación al proveedor`.** **No es un producto de seguridad: es el EXPEDIENTE de la notificación, y es lo que un regulador pide y lo que ningún LMS tiene.** Ver `compose/patterns.md` **`P578`**.

## El tier vertical del quinto vértice: **CERO plataformas educativas del plano, y el hallazgo es que las TRES grandes LMS abiertas ya TOMAN decisiones automatizadas sobre el alumno sin ser tratadas como sistemas de alto riesgo** — añadido `p1071`

🔵 **El plano busca plataformas reales, personalizables, que decidan sobre el alumno.** No hay ninguna construida PARA eso. **Pero el acto regulado ya ocurre dentro de las plataformas que esta base lleva midiendo desde el principio**, y ésa es la lectura que el tier aporta.

| Plataforma | Licencia | Dónde TOMA ya una decisión automatizada | Lectura regulatoria |
|---|---|---|---|
| **Moodle** (`moodle/moodle`) | **GPL-3.0** verificada — `COPYING.txt` **`35.147 B` / `8ceb4b9ee5ad`** | *Analytics API* con **modelos de predicción de abandono** («students at risk of dropping out») que emiten *insights* accionables; finalización de actividad y restricción de acceso por reglas automáticas | 🔴 **Predicción de abandono es EXACTAMENTE el caso del Annex III pt. 3 y del art. 22 si de ella cuelga una consecuencia.** La predicción se entrega al docente ⇒ hay humano, pero **el humano sólo ve el resultado, no el motivo** |
| **Open edX** (`openedx/edx-platform`) | **AGPL-3.0** verificada — `35.136 B` / `e12d78569742` | Calificación automática de ejercicios y **certificación por umbral de nota** sin intervención humana | 🔴 **Un certificado denegado por umbral automático es un efecto jurídicamente significativo.** Candidato directo a art. 22 |
| **Canvas LMS** (`instructure/canvas-lms`) | **AGPL-3.0** verificada — `34.520 B` / `57c8ff33c9c0` | *Quiz* autocalificado, `SpeedGrader`, y **publicación de nota final por regla de ponderación** | ⚠️ Mismo patrón: el docente **puede** intervenir; que intervenga no está registrado |

**`3` filas reales. Contadas: `3`.** **⚠️ Las TRES son copyleft (GPL-3.0 / AGPL-3.0 ×2): el tier vertical de este plano NO TIENE NI UNA OPCIÓN PERMISIVA.**

### 🔴 El hallazgo del tier, y no estaba en ningún sitio de esta KB

**EL ACTO REGULADO NO HAY QUE CONSTRUIRLO: YA ESTÁ DESPLEGADO, EN SOFTWARE LIBRE, EN MILES DE CENTROS, Y SIN EXPEDIENTE.** Moodle lleva años con una API de analítica que predice abandono; Open edX emite certificados por umbral. **Ninguna de las tres se presenta como «sistema de IA de alto riesgo» ni trae tarjeta de modelo, registro de inferencias ni vía de revisión.** ⇒ ★★★ **El encargo más grande del plano NO es «implántenos un calificador con IA»: es «dígame si lo que YA tengo encendido es un sistema de alto riesgo, y constrúyame el expediente que le falta».** **Eso es una AUDITORÍA DE LO INSTALADO, es facturable desde el primer día, no requiere vender ningún modelo nuevo, y el `2027-12-02` europeo le pone fecha.**

### ⚠️ El aviso de concesión que este tier arrastra

Las tres plataformas son **copyleft de red o fuerte**. **El expediente, los informes y la tarjeta de modelo son ARTEFACTOS DE DATOS, no obras derivadas del LMS**, así que pueden ser propiedad del cliente o IP del estudio. 🔴 **Pero un PLUGIN de Moodle es obra derivada GPL-3.0, y un cambio en el núcleo de Canvas u Open edX cae bajo AGPL-3.0 con su cláusula de red.** ⇒ **Regla de diseño del plano: el expediente vive FUERA del LMS y lee por API. En cuanto se implementa DENTRO, la licencia del entregable deja de ser una elección.**

### 🔵 Dos mediciones de concesión que este tier aporta al protocolo de la flota

- ★★ **`COPYING.txt` HAY QUE AÑADIRLO A LOS NOMBRES DE SONDA DE LA FLOTA.** `moodle/moodle` **NO TIENE** `LICENSE`, `LICENSE.txt`, `LICENSE.md` ni `COPYING` en `main` ni en `master`: **sus primeras sondas devolvieron ausencia.** La concesión vive en **`COPYING.txt`**, y mide **`35.147 B` / `8ceb4b9ee5ad`**, **idéntica en las TRES ramas probadas** (`main`, `master`, `MOODLE_405_STABLE`). ⇒ **Un pase que hubiera parado en las sondas canónicas habría publicado «sin licencia» sobre la LMS más desplegada del mundo.** **Misma lección que `apache-2.0.LICENSE` en `technology-29`: la ausencia sólo se declara con las sondas AGOTADAS, y la lista de nombres sigue estando incompleta.**
- ★★★ **GPL-3.0 TIENE CUATRO TEXTOS MEDIDOS, Y LOS CUATRO SON ESTABLES:** `35.141 B` / `589ed823e9a8` (`nusnlp/nea`) · **`35.147 B` / `8ceb4b9ee5ad` (`moodle`, en 3 ramas)** · `35.149 B` / `3972dc9744f6` (`ModelOriented/fairmodels` **y** `marcos862/SaturdaysAI_Project_T2`, sin relación entre sí) · `35.572 B` (`technology-29`). **`431 B` de dispersión, misma concesión.** Y **AGPL-3.0 da DOS en este mismo pase**: `35.136 B` / `e12d78569742` (Open edX) contra `34.520 B` / `57c8ff33c9c0` (Canvas), **`616 B` aparte**. ⚠️ **Canvas queda a `−3 B` del `34.523` que midió la flota: NO NORMALIZADO, por la ley `technology-29` §128 — sumar o restar para hacer coincidir una constante puede MANUFACTURAR una identidad inexistente.**

## El tier vertical del fundamento lícito: **CERO plataformas del plano, y el hallazgo es que las TRES grandes LMS abiertas ya tratan el dato de discapacidad SIN una condición del art. 9(2) escrita en ninguna parte** — añadido `p1072`

| # | plataforma | licencia LEÍDA (bytes / `sha256`) | qué hace con el dato de discapacidad | ¿condición del art. 9(2) declarada? |
|---|---|---|---|---|
| 1 | [`moodle/moodle`](https://github.com/moodle/moodle) (`7.691★` / `7.723` forks) | **GPL-3.0** · `COPYING.txt` `35.147 B` / `8ceb4b9ee5ad` (medido en `p1071`) | Almacena ajustes de accesibilidad y perfiles de usuario; el *Analytics API* predice abandono sobre la misma base de alumnos | 🔴 **no** |
| 2 | Open edX ([`openedx/edx-platform`](https://github.com/openedx/edx-platform)) | **AGPL-3.0** | Alojamiento de cursos y certificación por umbral; `open edx accessibility` → ⛔ **`3` repos en TODO GitHub** | 🔴 **no** |
| 3 | Canvas (Instructure) | **AGPL-3.0** | Nota por regla de ponderación y alertas; ajustes de plazo por acomodación | 🔴 **no** |
| 4 | [`openedx/paragon`](https://github.com/openedx/paragon) (`141★`) | **Apache-2.0** · `10.174 B` / `0d542e0c8804` | Sistema de diseño accesible: la única capa de accesibilidad SERIA del ecosistema Open edX | n/a (es UI) |
| 5 | [`wiris/moodle-filter_wiris`](https://github.com/wiris/moodle-filter_wiris) (`17★`) | **GPL-3.0** · `34.880 B` / `e8817b4f2d75` | Matemática accesible (MathML) dentro de Moodle; empujado `2026-12-04` | n/a |
| 6 | [`ponlawat-w/moodle-local_accessibility`](https://github.com/ponlawat-w/moodle-local_accessibility) (`3★`) | ⛔ **sin licencia declarada por la API** | El único *plugin* de accesibilidad de Moodle del plano, y tiene `3` estrellas | 🔴 **no** |
| 7 | [`ckeditor/ckeditor5`](https://github.com/ckeditor/ckeditor5) (`10.518★`) | **GPL-2.0-or-later O comercial** · `3.173 B` / `f2e8b78facd3` | La superficie de autoría embarcada en Moodle: donde el contenido accesible se produce | n/a |

### 🔴 El hallazgo del tier, y no estaba en ningún sitio de esta KB

**`moodle accessibility plugin` → `28` repos. `open edx accessibility` → `3`.** Para las dos LMS abiertas más desplegadas del planeta. ⇒ **La capa de accesibilidad de las plataformas que los clientes YA EJECUTAN es, medida en repositorios, inexistente** — mientras el tier genérico de *checkers* web tiene `1.207`. **El esfuerzo abierto se ha concentrado donde el obligado es un sitio web corporativo y se ha evaporado donde el obligado es una escuela.**

🔴🔴 **Y la consecuencia es más dura que un hueco de suministro: las tres grandes LMS abiertas TRATAN el dato de discapacidad —lo almacenan, lo usan para ajustes, y en el caso de Moodle lo tienen dentro del conjunto sobre el que corre predicción de abandono— y NINGUNA declara una condición del art. 9(2) del RGPD para hacerlo.** Esta KB ya había establecido en `p1071` que las tres **deciden** sobre el alumno sin tratarse como sistemas de alto riesgo. **Este pase añade la capa de abajo: tampoco tienen escrito POR QUÉ les está permitido tener el dato.** ⇒ **El primer encargo del plano no es construir ni auditar el modelo: es RECONSTRUIR EL FUNDAMENTO DE UN TRATAMIENTO QUE YA LLEVA AÑOS CORRIENDO.**

### ⚠️ El aviso de concesión que este tier arrastra

**Las tres plataformas son copyleft fuerte (GPL-3.0 / AGPL-3.0 × 2) y la superficie de autoría es de COMPRA.** ⇒ **El expediente del fundamento lícito vive FUERA del LMS y lee por API o LTI 1.3**; dentro, la licencia del entregable deja de ser una elección. **Y si el cliente quiere ese expediente en un producto cerrado con autoría conforme a WCAG, CKEditor hay que LICENCIARLO: su rama abierta es GPL-2.0-or-later y su propio fichero dice que bajo términos comerciales se puede borrar la copia de la GPL.**

### 🔵 La medición de concesión que este tier aporta al protocolo de la flota

**`ponlawat-w/moodle-local_accessibility` se queda en este fichero con la licencia SIN adjudicar por bytes, y se declara así en vez de afirmarse.** La API dice `NOASSERTION`; **no corrí las `33` sondas sobre él** porque entró al estante por su papel vertical y no por su concesión. ⇒ **Ítem abierto `1072-G8`, y es trabajo de un minuto para el pase 35.** **Mejor un hueco nombrado que una licencia inferida.**

## El plano de la EJECUCIÓN DEL BORRADO visto desde la plataforma que el cliente YA CORRE: **¿puede ejecutar una solicitud de supresión, y con qué licencia?** `8` filas, **todas con la máquina VERIFICADA POR RUTA (`200`), no por prosa de vendedor** — añadido `p1073`

🔵 **Por qué este estante y no otro.** La pregunta del plano no se contesta comprando: se contesta **mirando si el LMS/SIS que ya está instalado trae la máquina de borrar**. Así que aquí no hay rúbrica de producto: hay **sondas de ruta sobre el árbol de código**, y cada `200` está nombrado para que se pueda repetir.

| # | plataforma | ★ / forks | licencia LEÍDA (bytes / `sha256`) | máquina de borrado VERIFICADA (ruta → `200`) | veredicto para un derivado cerrado |
|---|---|---|---|---|---|
| 1 | [`moodle/moodle`](https://github.com/moodle/moodle) | `7.691` / `7.722` | **GPL-3.0** · `COPYING.txt` `35.147 B` / `8ceb4b9ee5ad` | 🟢 **LA MÁS COMPLETA, Y ESTÁ EN EL NÚCLEO:** `admin/tool/dataprivacy/version.php` · `admin/tool/dataprivacy/classes/expired_contexts_manager.php` · `privacy/classes/manager.php` — **las tres `200` en `MOODLE_500_STABLE` y `MOODLE_405_STABLE`.** Trae **caducidad automática de contextos**, que es ejecución del reloj, no sólo atención de solicitudes | 🔴 **no (GPL-3.0) — integrar por LTI 1.3 o MCP** |
| 2 | [`oppia/oppia`](https://github.com/oppia/oppia) | `7.024` / `6.000` | **Apache-2.0** · `11.358 B` / `cfc7749b96f6` | 🟢🟢 `core/domain/wipeout_service.py` (`76.149 B`, docstring *«Service for handling the user deletion process»*) · `core/domain/wipeout_domain.py` · **`core/domain/wipeout_service_test.py`** — **la única del estante cuya máquina de borrado tiene PRUEBAS.** ⚠️ **PSEUDONIMIZA, no borra:** su modelo central es `pseudonymizable_entity_mappings` | 🟢🟢 **SÍ — Y ES LA ÚNICA PLATAFORMA EDUCATIVA PERMISIVA DEL MUNDO CON SERVICIO DE SUPRESIÓN PROBADO** |
| 3 | [`instructure/canvas-lms`](https://github.com/instructure/canvas-lms) | `6.939` / `3.068` | **AGPL-3.0** · `34.520 B` / `57c8ff33c9c0` | 🟡 `app/models/purgatory.rb` `200` — modelo de «purgatorio» para material borrado (retención blanda con restauración), **no un orquestador de supresión** | 🔴 **no — AGPL-3.0** |
| 4 | [`openedx/edx-platform`](https://github.com/openedx/edx-platform) + [`openedx/tubular`](https://github.com/openedx/tubular) | *(adopción no medible, ver `repos/foundations.md`)* | **AGPL-3.0** · `35.136 B` / `e12d78569742` y `35.119 B` / `a28ed4f09e68` | 🟡 **Tubería de retiro por etapas (OEP-30):** `openedx/core/djangoapps/user_api/accounts/views.py` · `scripts/retirement_bulk_status_update.py` · `scripts/retirement_partner_report.py` — las tres `200`. ⚠️ **Los endpoints del LMS NO BASTAN: hacen falta los trabajos de retiro aparte, y sin ellos el dato NO se elimina** | 🔴 **no — AGPL-3.0 en las dos piezas** |
| 5 | [`learningequality/kolibri`](https://github.com/learningequality/kolibri) | `1.197` / `1.073` | **MIT** · `1.097 B` / `3c056b34a476` | 🟢 `kolibri/core/auth/management/commands/deleteuser.py` `200` — **orden de borrado de usuario de primera clase**, en el único LMS MIT del estante; empujado `2026-12-06` | 🟢 **SÍ — la ruta más corta a un producto cerrado con borrado real** |
| 6 | [`OpenEduCat/openeducat_erp`](https://github.com/OpenEduCat/openeducat_erp) | — | **LGPL-3.0** · `8.241 B` / `528f84036800` | 🟡 `openeducat_core/models/student.py` `200` en `master` **y** en `17.0` — el expediente vive en Odoo; el borrado es el del ORM, no un servicio declarado | 🟡 **SÍ POR ENLACE — y esto CONFIRMA `p937` por byte-lectura: OpenEduCat es LGPL-3.0, así que un módulo propietario que la enlace está permitido** |
| 7 | [`frappe/education`](https://github.com/frappe/education) | `725` / `512` | 🔴🔴 **`license.txt` DE `19 BYTES`** · `1fcecf395312` · contenido ÍNTEGRO: **`License: GNU GPL V3`** (sin salto de línea final) — GitHub la sirve como **`NOASSERTION`** | 🟡 `education/education/doctype/student/student.py` y `student.json` `200` | 🔴 **NO SIN PREGUNTAR AL MANTENEDOR — ver abajo** |
| 8 | [`ponlawat-w/moodle-local_accessibility`](https://github.com/ponlawat-w/moodle-local_accessibility) | `3` / `11` | 🟢 **GPL-3.0 RESUELTA** · `LICENSE.md` `35.178 B` / `ccb349b4132e` (formateada en Markdown) — GitHub la servía como **`NOASSERTION`** | *(fuera del plano: capa de accesibilidad en Moodle)* | 🔴 no (GPL-3.0), **pero la fila SE QUEDA: ver `1072-G8`** |

### 🔴🔴 El hallazgo de este estante, y da una QUINTA forma a `1072-R4`: **NOMBRAR NO ES CONCEDER**

`frappe/education` es el ERP educativo de la pila Frappe/ERPNext, `725★`, y **su fichero de licencia ocupa `19 bytes`**. Dice `License: GNU GPL V3` y **nada más**: no reproduce el texto de la GPL-3.0, no apunta a una URL donde esté, y el `README.md` no menciona licencia en ninguna línea. 🔵 **Sólo lo encontré porque `1072-R2` obliga a sondear en minúsculas: el fichero es `license.txt`, y las `12` sondas en mayúsculas de la lista heredada devuelven `404` en las cuatro ramas.** Confirmado en `develop` (por defecto), `master` y `version-15`, mismo `sha256`, **`48` sondas**.

⇒ ★★★ **`1072-R4` tenía TRES formas (CONCEDE · APUNTA · SUPLEMENTA). Este pase añade DOS, y las dos engañan a un lector automático en direcciones opuestas:**
- **PROHÍBE** — `mattermost-plugin-legal-hold` (`2.551 B`): el fichero está donde debe, se lee como una licencia, y **retira** el derecho de distribuir.
- **NOMBRA** — `frappe/education` (`19 B`): **declara una intención sin conceder nada.** La GPL-3.0 exige que el texto acompañe a la obra; `19 bytes` no son ese texto. **No es un repo sin licencia —hay una intención escrita y verificable— pero tampoco es una concesión que legales pueda aceptar tal cual.**

🔵 **Regla de tamaño, AMPLIADA (`1073-R3`).** `1072-R4` decía *«un `LICENSE` de menos de ~`500 B` que no sea MIT/BSD es sospechoso»*. **Añádase el suelo: por debajo de ~`100 B` no hay licencia posible de ningún tipo — es un NOMBRE, y hay que tratarlo como `NOASSERTION` con nota, no como la licencia que nombra.** Los tres tamaños medidos de este tipo en la flota: **`19 B` (nombra) · `586 B` y `748 B` (apuntan) · `2.551 B` (prohíbe)**.

### 🟢 Las dos filas que un encargo debe usar, y no son las más adoptadas
1. **`oppia/oppia` (Apache-2.0) para el núcleo pedagógico.** Única plataforma educativa **permisiva** con servicio de supresión **y pruebas**. ⚠️ **Pero pseudonimiza en vez de borrar, y eso hay que escribirlo en la propuesta:** bajo el RGPD la pseudonimización **no** extingue el dato personal, así que satisface un deber de archivo, **no** una solicitud del art. 17 por sí sola.
2. **`learningequality/kolibri` (MIT) para despliegue de baja conectividad.** Licencia MIT **y** una orden de borrado real — la combinación que el resto del estante no ofrece.
🔴 **Y la lectura incómoda: las dos plataformas que el cliente probablemente YA corre (Moodle `7.691★`, Canvas `6.939★`) tienen la mejor y la peor máquina del estante, y las dos son copyleft.** ⇒ **Moodle es la mejor noticia del plano: la máquina ya está pagada, está en el núcleo y hace caducidad automática. El trabajo no es construirla, es CONFIGURARLA y PROBAR QUE CORRIÓ — y eso es consultoría, no desarrollo.**

### ⛔ `1072-G8`, DISCHARGED EN FULL Y CON CIFRA
`ponlawat-w/moodle-local_accessibility`: **`48` sondas** (`12` nombres × `4` ramas, lista `1072-R2`, rama por defecto `master` PRIMERO). **Licencia ENCONTRADA: `LICENSE.md`, `35.178 B` / `ccb349b4132e`, cabecera `GNU GENERAL PUBLIC LICENSE Version 3, 29 June 2007`.** ⇒ 🟢 **La fila SE QUEDA y el `NOASSERTION` de GitHub queda RESUELTO como GPL-3.0.** **`p1072` pidió `33` sondas y la instrucción era retirar la fila si el pase 35 no las corría; se corrieron `48` y el resultado es el contrario al temido.** ★ **Y el `35.178 B` es un tamaño GPL-3.0 NUEVO para la flota, causado por el formateo Markdown (subrayados `===`) del mismo texto.**

## El plano de la DECLARACIÓN DE ACCESIBILIDAD visto desde la plataforma que el cliente YA CORRE: **¿trae la plataforma una declaración de conformidad que el integrador pueda firmar?** `7` filas, todas con licencia LEÍDA EN BYTES y **la respuesta medida es CERO de `7`** — añadido `p1074`

🔵 **Qué se midió exactamente, y sobre la rama de CÓDIGO resuelta aparte (`1073-R5`).** Para cada plataforma se sondearon de `6` a `8` rutas de artefacto de declaración (`ACCESSIBILITY.md`, `accessibility.md`, `docs/accessibility.md`, `VPAT.md`, `vpat.md`, `ACR.md`, `doc/accessibility.md`, `.github/ACCESSIBILITY.md`). **Ninguna plataforma sirve ninguna.**

| # | plataforma | ★ / forks | licencia LEÍDA (bytes / `sha256`) | declaración de conformidad en el repo (ruta → `200`) | veredicto para un derivado cerrado |
|---|---|---|---|---|---|
| 1 | [`moodle/moodle`](https://github.com/moodle/moodle) | `7.691` / `7.723` | **GPL-3.0** · `COPYING.txt` `35.147 B` / `8ceb4b9ee5ad` | ⛔ **NINGUNA** — `0` de `6` rutas en `MOODLE_500_STABLE` (rama de CÓDIGO) ni en `main` | 🔴 **copyleft fuerte: la plataforma no se absorbe. El entregable va AL LADO, no dentro** |
| 2 | [`instructure/canvas-lms`](https://github.com/instructure/canvas-lms) | `6.941` / `3.070` | **AGPL-3.0** · `34.520 B` / `57c8ff33c9c0` — 🟢 **REPRODUCE EXACTO el valor que `p1073` publicó** | ⛔ **NINGUNA** — `0` de `8` rutas en `master` | 🔴 **AGPL: ni absorber ni ofrecer como servicio sin liberar** |
| 3 | [`openedx/edx-platform`](https://github.com/openedx/edx-platform) | ⚠️ **NO MEDIDO** (`search/repositories` con `repo:` → `422`, reproduce `1073-G4`) | **AGPL-3.0** · `35.136 B` / `e12d78569742` — 🟢 **REPRODUCE EXACTO el valor de `p1073`** | ⛔ **NINGUNA** — `0` de `6` rutas en `open-release/sumac.master` | 🔴 **AGPL.** ⚠️ **Y SEGUNDA INSTANCIA INDEPENDIENTE DE `1073-R5`: `master` sirve `README.rst` → `200` pero `setup.py` → `404`; el CÓDIGO vive en `open-release/<nombre>.master`. Una sonda sobre `master` habría concluido «la ruta no existe»** |
| 4 | [`sakaiproject/sakai`](https://github.com/sakaiproject/sakai) | `1.247` / `1.026` | **ECL-2.0** · `11.120 B` / `0688f62d04f1` — *Educational Community License*, derivada de Apache-2.0, **`238 B` por debajo de ella**; primera lectura COMPLETA de ECL-2.0 de la flota (`p1073` sólo la tenía POR PUNTERO, `748 B`) | ⛔ **NINGUNA** — `0` de `8` rutas en `master` | 🟢 **la ÚNICA plataforma grande del sector con licencia permisiva de hecho: ECL-2.0 permite derivado cerrado. Es el sustrato de plataforma menos citado y el más libre** |
| 5 | [`learningequality/kolibri`](https://github.com/learningequality/kolibri) | `1.197` / `1.073` | **MIT** · `1.097 B` / `3c056b34a476` — 🟢 **REPRODUCE EXACTO el techo de la banda MIT que publicó `p1073`** | ⛔ **NINGUNA** — `0` de `8` rutas en `develop` | 🟢 **MIT: absorbible. Y su caso de uso (baja conectividad) es justo donde la accesibilidad se incumple más** |
| 6 | [`chamilo/chamilo-lms`](https://github.com/chamilo/chamilo-lms) | `1.034` / `576` | 🔵 **DOS FICHEROS: `LICENSE` `35.147 B` / `8ceb4b9ee5ad` (GPL-3.0) *y* `license.txt` `1.614 B` / `0aaf39205490`** (aviso propio de BeezNest, `2008-2018`) | ⛔ **NINGUNA** — `0` de `8` rutas en `master` | 🔴 **GPL-3.0.** ⚠️ **SEGUNDA DOBLE LECTURA DEL PASE: otra vez `LICENSE` precede a `license.txt` alfabéticamente, y otra vez pararse en el primer `200` habría ocultado el segundo fichero** |
| 7 | [`oppia/oppia`](https://github.com/oppia/oppia) | `7.029` / `6.007` | **Apache-2.0** · `11.358 B` / `cfc7749b96f6` — 🥇 **el par canónico, confirmado por mí de forma independiente** | ⛔ **NINGUNA** — `0` de `6` rutas en `develop`. ⚠️ **Y NO SIRVE `README` en `develop` en `3` grafías: su existencia se verificó por `develop/LICENSE` → `200`** | 🟢 **Apache-2.0: absorbible, con aviso de cambios** |

### 🔴🔴 El hallazgo de este estante, y es el que vende el plano: **LA PLATAFORMA ESTÁ EN EL ÁMBITO DEL DEBER Y NO LE DA AL INTEGRADOR NADA QUE FIRMAR**

- **`0` de `7` plataformas** trae una declaración de conformidad en su repositorio. **`0` de `7`.** Y las siete son el software con el que una universidad pública —sujeto directo del Título II en EE. UU. y de la Directiva 2016/2102 en EMEA— sirve su docencia.
- ⇒ ★★★ **ESTO INVIERTE EL REPARTO DE TRABAJO DE `p1073`, Y CONVIENE DECIRLO JUNTOS PORQUE SON EL MISMO CLIENTE.** Para el BORRADO, `p1073` midió que **la máquina ya está instalada en casa del cliente** (Moodle trae `admin/tool/dataprivacy` en el núcleo; Oppia trae `wipeout_service.py` con pruebas) y concluyó: *«el trabajo no es construir la máquina, es CONFIGURARLA»*. **Para la DECLARACIÓN la medición da lo contrario: la máquina NO está, no en el núcleo ni en la documentación del repositorio, en ninguna de las siete.** ⇒ **Dos deberes, el mismo cliente, la misma plataforma, y conclusiones de construir-o-configurar OPUESTAS. La pregunta «¿está ya en el núcleo?» hay que hacerla POR DEBER, nunca por plataforma.**
- 🔵 **Y la asimetría de licencia aprieta justo donde duele:** las plataformas que un centro público corre de verdad son **GPL-3.0 / AGPL-3.0** (`moodle`, `canvas`, `openedx`, `chamilo`: `22.700★` combinadas), así que el entregable **no puede vivir dentro** de ellas. ⇒ **El artefacto de declaración tiene que ser un servicio o un paso de CI que observe la plataforma desde fuera — que es exactamente la forma de `Technika11y/vpat-generator` (Apache-2.0) y `plexusone/openacr-go` (MIT).** **La restricción de licencia y la arquitectura correcta coinciden, y eso casi nunca pasa.**

### 🟢 Las dos filas que un encargo debe usar, y no son las más adoptadas

- **`sakaiproject/sakai` (ECL-2.0, `1.247★`)** es, medida en bytes, **la única plataforma educativa grande cuya licencia permite un derivado cerrado**. La flota la tenía sólo por puntero (`748 B`); ahora está leída entera (`11.120 B` / `0688f62d04f1`). **Si un encargo necesita una base de LMS que se pueda cerrar, es ésta, y no se la suele considerar.**
- **`learningequality/kolibri` (MIT, `1.097 B` / `3c056b34a476`)** es absorbible y su dominio —**baja conectividad**— es donde la accesibilidad falla por partida doble (ancho de banda y tecnología de apoyo). ⇒ **Es la base natural de un piloto de declaración en LATAM y APAC, donde el acceso sigue siendo el problema de fondo que el BID documenta.**

### 🔵 La medición de concesión que este estante aporta al protocolo de la flota

- 🥇 **PRIMERA REPRODUCCIÓN EXACTA DE UN GPL-3.0 ENTRE DOS PROYECTOS SIN RELACIÓN: `moodle/moodle` (`COPYING.txt`) y `chamilo/chamilo-lms` (`LICENSE`) dan `35.147 B` Y EL MISMO `sha256` `8ceb4b9ee5ad`.** Dos LMS, dos países, dos equipos, el mismo fichero byte a byte. ⇒ **`35.147`/`8ceb4b9ee5ad` pasa a constante publicable, junto al `35.149`/`3972dc9744f6` que la flota ya tenía.**
- 🟢 **TRES valores heredados de `p1073` REPRODUCEN EXACTO** medidos por mí sin mirar los suyos primero: `canvas-lms` `34.520`/`57c8ff33c9c0`, `edx-platform` `35.136`/`e12d78569742`, `kolibri` `1.097`/`3c056b34a476`. ⇒ **La práctica de publicar bytes+hash de esta KB es REPRODUCIBLE entre pases, y eso es lo que la separa de una nota de lectura.**
- 🔵 **ECL-2.0 leída entera por primera vez: `11.120 B` / `0688f62d04f1`.** Se añade a la tabla de la flota, que sólo la tenía como puntero de `748 B`.

## El plano de la COPIA EN FORMATO ACCESIBLE visto desde la plataforma que el cliente YA CORRE: **¿puede la LMS producir y ENTREGAR una copia en formato accesible, y a quién?** — añadido `p1075`

🥇 **EL HALLAZGO DEL TIER VERTICAL, Y ES EL OPUESTO AL DE `p1074`: aquí la plataforma NO es el problema — el problema es que la plataforma no sabe QUIÉN es el beneficiario.** Las tres LMS abiertas ya almacenan el libro de texto, ya lo sirven y ya tienen roles; ninguna tiene el concepto de **«persona beneficiaria»** del art. 3 del Tratado ni de **«entidad autorizada»** del art. 2(c). ⇒ **La copia se puede fabricar dentro de la plataforma y no se puede ACREDITAR dentro de la plataforma.**

| Plataforma | Repo | Licencia (leída byte a byte) | `★` | ¿Sirve al plano? |
|---|---|---|---|---|
| **Moodle** | https://github.com/moodle/moodle | **GPL-3.0** · `35.147 B`/`8ceb4b9ee5ad` | `7.693` | 🟢 **La más desplegable.** Guarda el recurso y el rol. 🔴 Copyleft fuerte: **se despliega para el cliente, NO se empotra.** |
| **Open edX** | https://github.com/openedx/edx-platform | ⚠️ **AGPL-3.0 + AÑADIDO de `614 B`** · `35.136 B`/`e12d78569742` | n/d (índice `422`) | 🟢🟢 **LA SALIDA DEL PLANO.** Su añadido exime la comunicación por RPC ⇒ **un servicio propietario puede hablarle sin contagio.** Ver abajo. |
| **Canvas LMS** | https://github.com/instructure/canvas-lms | **AGPL-3.0** · `34.520 B`/`57c8ff33c9c0` | `6.941` | 🔴 **AGPL SIN añadido.** Desplegable, **no** empotrable. Último empuje `2026-11-10`. |

**`3` filas reales, `3` con licencia leída, `3` vivas. `0` de `3` conoce al beneficiario del tratado.**

### 🥇🥇 La diferencia que decide la arquitectura entre dos AGPL, y son `614 B`

`canvas-lms` y `edx-platform` llevan **la misma etiqueta SPDX** (`AGPL-3.0`) y **no conceden lo
mismo**:

- `instructure/canvas-lms` → AGPL-3.0 **tal cual**. Un servicio propietario que la invoque por red
  entra en el alcance del art. 13 de la AGPL.
- `openedx/edx-platform` → AGPL-3.0 **más una cláusula añadida** que declara que la comunicación
  entre servicios, **RPC incluido**, *no* es obra derivada, y que el *Corresponding Source* no
  incluye el código de los servicios que sólo la sirven.

⇒ ***!!! **SI EL ENCARGO NECESITA QUE UN COMPONENTE PROPIETARIO HABLE CON LA LMS, LA RESPUESTA NO
ES «NINGUNA AGPL»: ES OPEN EDX. Y la etiqueta SPDX —el campo que casi todo el mundo consulta—
borra justo la diferencia que lo permite.*** !!!

📌 **Regla: ante DOS plataformas con la misma etiqueta de copyleft, leer los dos ficheros. El que
pesa más puede ser el más permisivo.** Ejecutable y probado: `compose/code/p1075-licence-identity`.

### 🔴 Lo que NINGUNA de las tres trae, medido y no supuesto

Censo de `gh api search/repositories` del `2026-12-08`:

| Lo que el tratado exige acreditar | Término censado | Repos | En plano |
|---|---|---|---|
| Entidad autorizada (art. 2(c)) | `"authorized entity"` | `11` | **`0`** |
| Persona beneficiaria (art. 3) | `"print disabled"` / `"print disability"` | `8` / `6` | `3` |
| El propio instrumento | `"Marrakesh Treaty"` | **`0`** | — |
| La Directiva de la UE | `"2017/1564"` | **`0`** | — |

⇒ 🟢 **CONSECUENCIA COMERCIAL, Y ES LA MÁS BARATA DEL PLANO: la máquina de fabricar ya está
instalada en casa del cliente (Moodle/Canvas/Open edX + `tesseract` + `ace`), y lo que falta es un
REGISTRO DE ELEGIBILIDAD y una COMPUERTA DE SALIDA.** No es un motor: es un plugin con una tabla,
una verificación y un registro de entregas. **Semanas, no trimestres.** Recetas **P600** y **P602**.

### ⚠️ No hay plataforma del plano, y el análogo funcional más cercano es de OTRO OFICIO

**`0` plataformas de «entidad autorizada» en el mundo abierto.** Lo más cercano es
`internetarchive/openlibrary` (**AGPL-3.0**, `7.007★`), que resuelve **la identidad de la obra**
(obra ↔ edición ↔ ISBN) — que es el primer campo que un expediente de entidad autorizada necesita
y el que nadie más da abierto. 🔴 **Pero es AGPL-3.0 sin añadido: desplegable, no empotrable.**

🔵 **El servicio real del plano NO es software libre y conviene decirlo: el *ABC Global Book
Service* de la OMPI es el intercambio transfronterizo que el tratado habilita, y es un servicio
centralizado, no un repositorio.** Cifras en `intel/market.md`, con su conflicto declarado.

### ⚠️ HUECOS DECLARADOS de este tier vertical

- **NO se midió** si Moodle, Canvas u Open edX traen exportación a EPUB accesible *validada*
  (p. ej. pasando `w3c/epubcheck` o `daisy/ace`). Es la comprobación más valiosa que queda abierta.
- **NO se midió** ninguna LMS de origen APAC o LATAM en este plano.
- 🔴 **Open edX no da `★` por el `422` del índice de búsqueda.** Está vivo (`git ls-remote` → `0`);
  **la estrella no se escribe porque no se midió**, no porque sea cero.

## El plano de la ATESTACIÓN DE LA CREDENCIAL ACADÉMICA visto desde la plataforma que el cliente YA CORRE: **¿puede la LMS emitir un título verificable, y puede ACEPTAR uno?** `7` filas, y la respuesta medida por RASTRO DE CÓDIGO es que **sólo UNA de las tres grandes sabe algo del asunto** — añadido `p1076`

> **Medido por `gh api search/code` contra el repositorio real, NO por prosa de
> vendedor.** ⚠️ **Y con un límite declarado antes del resultado: `0` resultados en
> búsqueda de código puede significar «no indexado para ese repo», no «ausente». Por eso
> abajo se publica el CONTRASTE entre repos con la MISMA forma de consulta, que es lo
> único que esta medición soporta.**

| Plataforma | Repo | Licencia | `openbadges` | `verifiable` | `eidas` | Veredicto |
|---|---|---|---|---|---|---|
| Moodle | https://github.com/moodle/moodle | GPL-3.0 `35.147 B`/`8ceb4b9ee5ad` (anclada `p1075`) | **5** | **12** | **5** | 🥇 **La ÚNICA de las tres con rastro, y la única que menciona `eidas`** |
| Canvas LMS | https://github.com/instructure/canvas-lms | AGPL-3.0 `34.520 B`/`57c8ff33c9c0` (anclada `p1075`) | **0** | n/m | n/m | 🔴 Cero con la misma forma de consulta |
| Open edX | https://github.com/openedx/edx-platform | AGPL-3.0 **+ AÑADIDO** `35.136 B`/`e12d78569742` | **0** | n/m | n/m | 🔴 Cero. 🟢 Pero su añadido de red lo hace **más permisivo que su etiqueta** |
| Frappe Education | https://github.com/frappe/education | NOASSERTION (no leída) | n/m | n/m | n/m | ERP educativo; licencia **sin leer**, no se recomienda hasta leerla |
| OpenCerts | https://github.com/OpenCerts/opencerts-website | Apache-2.0 | — | — | — | 🥇 Sistema **nacional** (Singapur). 🔴 **Su motor está archivado** |
| Sunbird RC | https://github.com/Sunbird-RC/sunbird-rc-core | MIT `1.182 B`/`8686530ab5c7` | — | — | — | Registro de credenciales, origen India |
| NL Wallet | https://github.com/MinBZK/nl-wallet | REUSE: EUPL + CC0 + `non-free` | — | — | — | Wallet **estatal**; el lado del TITULAR, no de la LMS |

⇒ ***!!! **LA PLATAFORMA QUE EL CLIENTE EUROPEO YA CORRE NO PUEDE ACEPTAR UNA CREDENCIAL
EL 24 DE DICIEMBRE, Y LA QUE MÁS CERCA ESTÁ ES LA COPYLEFT FUERTE. Moodle es GPL-3.0 y
Canvas y Open edX son AGPL-3.0: en las tres, el integrador ENTREGA el módulo al cliente
y NO lo incorpora a un SaaS propietario. En este plano no hay una sola LMS permisiva.*** !!!

📌 **Y eso invierte la conclusión comercial respecto de `p1074`.** Allí el entregable era
una declaración que el integrador podía firmar. **Aquí el entregable es un módulo
copyleft dentro de la plataforma del cliente**, así que el modelo de negocio no es
licencia: es **implantación y operación**. Dígase antes de la propuesta.

### El hueco de plataforma, dicho como medición

- 🔴 **`0` de las tres grandes LMS trae un verificador de wallet.** El deber del
  **2026-12-24** recae sobre el **organismo del sector público** —la universidad pública
  es uno— y lo que tiene que hacer es **ACEPTAR**. Ninguna de las tres sabe hacerlo.
- 🟢 **El remediador existe, es permisivo y está vivo:**
  `eu-digital-identity-wallet/eudi-srv-verifier-endpoint` (Apache-2.0, `push 2026-12-08`)
  más `eudi-web-verifier` (Apache-2.0). **Se despliega AL LADO de la LMS, no dentro**, y
  así el copyleft de la LMS no contamina nada. Receta `P606`.
- ⚠️ **`badges repo:moodle/moodle path:badges` → `0`**, lo cual contradice el `5` de
  `openbadges` en el mismo repo. 📌 **El cualificador `path:` NO es fiable en este canal;
  no se concluya ausencia de un directorio a partir de él.** Se publica el fallo porque
  es un instrumento que otro pase usaría a ciegas.
- ⚠️ **NO se midió** ninguna LMS de origen LATAM, y es la región con el único deber de
  emisión en vigor.

## El plano de la VERIFICACIÓN DE LA EDAD visto desde la plataforma que el cliente YA CORRE: **la mitad del tier se dispara al SERVIR y no al DISTRIBUIR, y `p1076` las trató como equivalentes** — añadido `p1077`

Censo del tier «la plataforma que el cliente YA CORRE», con la licencia **leída del fichero** y no del campo de la API:

| Plataforma | Repo | Licencia leída | ★ | `push` |
|---|---|---|---|---|
| Moodle | https://github.com/moodle/moodle | GPL-3.0 · crudo `35.147 B` · **`md5₁₂(normalizado, 34.041 B)` = `c1806a92d806`** | 7.701 | 2026-12-08 |
| Canvas LMS | https://github.com/instructure/canvas-lms | **AGPL-3.0** · crudo `34.520 B` · **`md5₁₂(normalizado, 33.447 B)` = `4ad9e6f3b0d3`** | 6.945 | 2026-11-10 |
| Frappe LMS | https://github.com/frappe/lms | **AGPL-3.0** · crudo `33.893 B` · **`md5₁₂(normalizado, 33.447 B)` = `4ad9e6f3b0d3`** | 3.472 | 2026-12-09 |
| Chamilo | https://github.com/chamilo/chamilo-lms | GPL-3.0 · crudo `35.147 B` · **`md5₁₂(normalizado, 34.041 B)` = `c1806a92d806`** | 1.052 | 2026-12-09 |
| Gibbon | https://github.com/GibbonEdu/core | GPL-3.0 | 648 | 2026-12-09 |
| ILIAS | https://github.com/ILIAS-eLearning/ILIAS | GPL-3.0 · crudo `35.147 B` · **`md5₁₂(normalizado, 34.041 B)` = `c1806a92d806`** | 514 | 2026-12-09 |
| OpenEduCat | https://github.com/openeducat/openeducat_erp | 🟢 **LGPL-3.0** · LEÍDA en `p1110` · `8.241 B` · `sha256₁₂ 528f84036800` | 919 | 2026-11-25 |
| openSIS Classic | https://github.com/OS4ED/openSIS-Classic | 🔴 **NINGUNA** | 355 | 2026-10-26 |

### 🥇🥇🥇 El hallazgo: **el disparador de la obligación, no la fuerza del copyleft**

| Familia | Disparador | Repos | ★ | ¿Se puede bifurcar en casa y servir sin publicar? |
|---|---|---|---|---|
| GPL-3.0 | **DISTRIBUIR** | `4` | `9.915★` | 🟢 **SÍ** |
| AGPL-3.0 | **SERVIR POR RED** (§13 *Remote Network Interaction*) | `2` | `10.417★` | 🔴 **NO** |

⇒ ***!!! **`AGPL : GPL = 10.417 : 9.915 = 1,05 : 1`. UNA MONEDA AL AIRE. Y la diferencia no es de grado: la GPL-3.0 se dispara al ENTREGAR el binario, la AGPL-3.0 al SERVIRLO por red. Un cliente que corre Moodle puede bifurcarlo, meterle IA y servir a sus alumnos sin publicar nada. El MISMO trabajo sobre Canvas o Frappe LMS obliga a ofrecer la fuente a esos mismos alumnos, porque usarlo por red ES el acto que dispara el deber.*** !!!

📌 **§174, y EXTIENDE el §168 de `p1076` desde los deberes regulatorios hasta las licencias.** `p1076` estableció que el VERBO del deber —emitir / aceptar / conservar / publicar— selecciona la mitad del tier. **Aquí el mismo patrón gobierna la ARQUITECTURA:** el verbo que dispara la licencia —distribuir / servir— decide si el entregable puede ser un *fork* interno o tiene que ser **un servicio al lado**. Mismo entregable, dos arquitecturas, y **lo selecciona un campo de licencia**.

### 🔴 Corrección de un dato heredado de `p1076`

`p1076` escribió: «Moodle es GPL-3.0 y Canvas y Open edX son AGPL-3.0: **en las tres**, el integrador ENTREGA el módulo al cliente y NO lo incorpora a un SaaS propietario». **Las familias están bien; la consecuencia agrupada NO.** «En las tres» es operativamente falso: en la GPL-3.0 el SaaS propietario sobre una bifurcación **no publicada** es lícito, porque no hay distribución; en la AGPL-3.0 no lo es, por el §13. ⇒ **La decisión de arquitectura se toma POR PLATAFORMA, no por «las LMS son copyleft».** Lo corrijo aquí en vez de heredarlo.

### 🔴 El hueco de integración, medido con control en los dos sentidos

**¿Sabe alguna de las plataformas que el cliente ya corre hablar el protocolo del deber?**

| Término | Moodle | Canvas | Frappe LMS | Chamilo |
|---|---|---|---|---|
| **`OpenID4VP`** (el protocolo del art. 5f) | **`0`** | **`0`** | **`0`** | **`0`** |
| `age verification` | `3` ⚠️ | `0` | `0` | `4` ⚠️ |
| `eidas` | `5` ⚠️ | `0` | `0` | `1` ⚠️ |
| `mdoc` | `86` ⚠️ | `2` | `5` | `80` ⚠️ |
| **control `user`** | **14.976** | **7.440** | **740** | **5.024** |
| **control `course`** | **6.976** | **6.656** | **826** | **5.240** |

⇒ **`OpenID4VP` = `0` en las cuatro, con controles en MILES en el mismo canal y el mismo repo. El cero es real.** Ninguna plataforma educativa que un cliente realmente corra puede consumir una credencial de edad.

### 🔴🔴 §172 — LA REGLA DE LA DEPENDENCIA VENDORIZADA, y corrige otra cifra de `p1076`

**Los no-ceros de la tabla de arriba son FALSOS, y lo probé atribuyendo POR RUTA:**

- **Los `5` hits de `eidas` en Moodle están los `5` bajo `public/lib/aws-sdk/`** (`DecryptionTraitV2.php`, `EncryptionTraitV3.php`, `DecryptionTraitV3.php`, `TextractClient.php`, `EntityResolutionClient.php`). **Es el SDK de AWS vendorizado. Nada que ver con eIDAS.** ⚠️ **`p1076` publicó «sólo moodle responde: `openbadges` 5, `verifiable` 12, `eidas` 5» — el `eidas 5` es `5` de `5` falsos positivos de una dependencia de terceros. Corregido.**
- **De los `86` hits de `"mdoc"` en Moodle, `44` (`51 %`) caen bajo `/lib/` o `/vendor/`**; el resto son conversores `backup/converter/imscc*` y `backup/cc/`. **Ninguno es el mdoc de ISO 18013-5.**
- De los `100` hits recuperados de `"minor"` en Moodle, **`70` (`70 %`) son vendorizados.**
- Los `4` de `"age verification"` en Chamilo son `SystemUpdate.vue`, `SystemUpdateController.php` y **dos ficheros de traducción** (`id_ID.json`, `ms_MY.json`): cadenas de actualización del sistema y locales, no funcionalidad.

⇒ ***!!! **UN MONOLITO LMS VENDORIZA SUS DEPENDENCIAS DENTRO DEL REPO, ASÍ QUE UNA BÚSQUEDA `repo:`-scoped MIDE LAS DEPENDENCIAS Y NO EL PROYECTO. Toda cuenta `repo:`-scoped que esta KB haya publicado sobre Moodle, Canvas o Chamilo es una COTA SUPERIOR, no una medición.*** !!! 📌 **Extiende la regla heredada «atribuye por RUTA, nunca por nombre de repo»: el discriminador no es sólo el nombre del repo sino el DIRECTORIO VENDORIZADO (`/lib/`, `/vendor/`, `node_modules`). Y conviene aplicarla retroactivamente.**

### El hueco de plataforma, dicho como medición

- 🟢 **El remediador existe, es permisivo y está vivo**, y es el mismo patrón que la receta `P606` de `p1076`: `av-srv-verifier-endpoint` + `av-web-verifier-ui` + `av-srv-trust-validator` (los tres **Apache-2.0**). **Se despliegan AL LADO de la LMS, nunca dentro** — y en el caso AGPL eso deja de ser una preferencia de diseño y pasa a ser **la condición para no disparar el §13**.
- 🔴 **`topic:lms license:apache-2.0 stars:>300` = `0`**, con control positivo `topic:lms stars:>300` = `24` y control negativo inventado = `0`. **No hay una sola plataforma LMS Apache-2.0 de tamaño en GitHub.**
- 🔴 **`copyleft : permisiva = 20.332 : 1.808 = 11,2 : 1`** en este tier.
- ⚠️ **NO se midió** ninguna plataforma LMS de origen LATAM ni APAC, ni si alguna de las `4` filas permisivas puede alojar un verificador como módulo.

## El plano de la LICENCIA ILEGIBLE visto desde la plataforma que el cliente YA CORRE: **hay una SEXTA plataforma institucional y es la única permisiva, pero no sabe hablar el protocolo del deber** — añadido `p1078`

**La pregunta de este plano: ¿qué plataforma puede Globant bifurcar y SERVIR sin publicar el resultado?** `p1077` contestó «ninguna de las permisivas es una plataforma completa» y construyó el selector `fork`/`sidecar` sobre esa base. **La respuesta cambia al leer un fichero.**

| plataforma | ★ | licencia operativa | disparo del deber | ¿bifurcable y servible sin publicar? |
|---|---|---|---|---|
| `github.com/OpenOLAT/OpenOLAT` | `454` | **Apache-2.0 (fichero)** | ninguno | **SÍ — y es institucional completa** |
| `github.com/moodle/moodle` | `7.703` | GPL-3.0 | DISTRIBUIR | sí, si no se distribuye el binario |
| `github.com/chamilo/chamilo-lms` | `1.054` | GPL-3.0 | DISTRIBUIR | sí, mismo razonamiento |
| `github.com/ILIAS-eLearning/ILIAS` | `514` | GPL-3.0 | DISTRIBUIR | sí, mismo razonamiento |
| `github.com/instructure/canvas-lms` | `6.946` | AGPL-3.0 | **SERVIR** | **NO** |
| `github.com/frappe/lms` | `3.477` | AGPL-3.0 | **SERVIR** | **NO** |
| `github.com/openeducat/openeducat_erp` | `919` | **LGPL-3.0 (fichero)** | **ENLAZAR** | **sí para el módulo propio, NO para el núcleo modificado** |

⇒ ***!!! **OpenOLAT es la única fila que es a la vez PLATAFORMA COMPLETA y PERMISIVA, y era invisible: `topic:lms license:apache-2.0 stars:>300` = `0` mientras el repo lleva `topic:lms`, `454★` y Apache-2.0 `§1`-`9` idéntico al canon. El encargo que esta KB declaraba imposible es posible.*** !!!

**Pero el plano del deber NO lo sigue.** Rastro de código en OpenOLAT, con controles:

| sonda | hits | lectura |
|---|---|---|
| `"OpenBadges"` | **`272`** | **sabe de credenciales abiertas, y mucho** |
| `"mdoc"` | `9` | rastro mínimo |
| `"OpenID4VP"` | **`0`** | **no habla el protocolo del deber** |
| `"verifiable credential"` | `0` | — |
| `"course"` | `6.088` | control positivo |
| `"zzzqqq999notarealstring"` | `0` | control negativo |

⇒ **La SEXTA plataforma confirma el hallazgo de `p1077` en vez de romperlo: `OpenID4VP` = `0` en Moodle, Canvas, Frappe, Chamilo **y ahora OpenOLAT**. `5` de `5` plataformas que un cliente educativo realmente corre no saben hablar el protocolo de la verificación de la edad.** 🟢 **Pero OpenOLAT tiene `272` hits de OpenBadges ⇒ el camino de integración NO es partir de cero: es extender el subsistema de credenciales que YA EXISTE.** ⚠️ **Las `6` cuentas de arriba son `repo:`-scoped sobre un repo que puede vendorizar, así que son COTA SUPERIOR y no medición (§172); no las atribuí por ruta (`G1078-4`).**

⚠️ **La LGPL-3.0 de OpenEduCat obliga a una advertencia operativa que esta KB no tenía: su fichero `LICENSE` PROMETE el texto de la GPL-3.0 «at the bottom» y NO LO INCLUYE (`5` marcadores de la GPL a `0`). Un encargo sobre OpenEduCat no puede determinar sus obligaciones leyendo el repositorio: hay que traer la GPL-3.0 de fuera y dejar constancia de qué versión se aplicó.**


## El plano del REGISTRO AUTOMÁTICO visto desde la plataforma que el cliente YA CORRE: **¿puede la LMS conservar los registros seis meses? En Moodle la respuesta es que NO HAY NINGÚN AJUSTE QUE SEAN SEIS MESES, y en Norteamérica no hay ninguno que cumpla, punto** — añadido `p1079`

La pregunta que un cliente educativo hace de verdad no es «¿existe un agente de
cumplimiento?». Es: **«el art. 26(6) me obliga a conservar los registros seis
meses; ¿puede la LMS que ya corro hacerlo?»** Se mide en el fichero de ajustes,
no en el folleto.

### La respuesta, medida en el código de Moodle

`moodle/moodle`, `public/admin/tool/log/store/standard/settings.php`, `HEAD` =
`f9d73c4aefc3`. El ajuste es `logstore_standard/loglifetime`, un
`admin_setting_configselect` — **una lista CERRADA**, no un campo libre:

`0`(=nunca borrar, **y es el valor por omisión**), `1000`, `365`, `180`, `150`,
`120`, `90`, `60`, `35`, `10`, `5`, `2` días.

🥇🥇🥇 **Seis meses naturales son `181`–`184` días, nunca `180`** (calculado sobre
toda fecha de inicio posible en `compose/code/p1079-seis-meses/`, controles
dentro del bucle). Por tanto:

| Opción | ¿Cumple el piso de seis meses? | Nota |
|---|---|---|
| `0` (nunca borrar) | sí, cualquier piso | ⚠️ choca con el art. 5(1)(e) RGPD |
| `1000 d` | sí | sobre-retiene `5,4×` |
| `365 d` | sí | sobre-retiene `2×` |
| **`180 d`** | ⛔ **NO** | **corta entre `1` y `4` días, SIEMPRE** |
| `150`…`2 d` | ⛔ no | de `31` a `182` días cortos |

⛔ **`9` de `12` opciones rompen el piso. `0` opciones caen DENTRO de la banda.**
Y la trampa es la que un administrador bienintencionado pisa: **`180 d` es el
valor que cualquiera LEE como «seis meses» y es el único que está corto por poco
—entre uno y cuatro días— lo bastante poco para que nadie lo note en una
auditoría de diseño y lo bastante para incumplir.**

📌 **Y es UN SOLO ajuste GLOBAL para todo el almacén de registros, sin
distinguir CLASES.** El colegio no puede conservar seis meses los registros del
sistema de alto riesgo y borrar antes los demás: el mismo número gobierna los
dos. **La dirección del RGPD (suprimir pronto) y la del art. 26(6) (conservar
≥ 6 meses) pasan por el mismo selector y no se pueden satisfacer a la vez.**

### 🥇 La inversión regional, que es el hallazgo vendible del tier

**Norteamérica es la región MÁS estricta, no la más laxa.** El piso de 3 años de
la Colorado SB 26-189 son **`1.095`–`1.096` días**, así que **`1000 d` —la opción
finita más grande de la escalera— también se queda corta, y NINGUNA opción finita
cumple.** El único ajuste conforme de Moodle en Norteamérica es **`0` = no borrar
nunca**. Añádase que el registro de divulgaciones de FERPA (34 CFR 99.32) se
conserva *mientras se conserve el expediente*, que varias universidades clasifican
como PERMANENTE, y el resultado es que **en Norteamérica la ley y la escalera
empujan juntas hacia «no borrar nunca», mientras en la UE eso mismo es un riesgo
de minimización.** Misma plataforma, mismo ajuste, dos lecturas legales opuestas.

### ¿Nombra alguna plataforma el deber? El censo, con control POR REPOSITORIO

| Plataforma | ★ | Licencia (`API`) | `2024/1689` | `Article 12`/`26`/`26(6)` | ¿Medible? |
|---|---|---|---|---|---|
| [`moodle/moodle`](https://github.com/moodle/moodle) | `7.705` | `GPL-3.0` | `0` | `0` | ✅ sí (`loglifetime`=10) |
| [`instructure/canvas-lms`](https://github.com/instructure/canvas-lms) | `6.947` | `AGPL-3.0` | `0` | `0` | ✅ sí (`ActiveRecord`=918) |
| [`frappe/lms`](https://github.com/frappe/lms) | `3.479` | `AGPL-3.0` | `0` | `0` | ✅ sí (`frappe`=1.190) |
| [`chamilo/chamilo-lms`](https://github.com/chamilo/chamilo-lms) | `1.055` | `GPL-3.0` | **`1`** | `0` | ✅ sí (`Chamilo`=6.616) |
| [`ILIAS-eLearning/ILIAS`](https://github.com/ILIAS-eLearning/ILIAS) | `515` | `GPL-3.0` | `0` | `0` | ✅ sí (`ilias`=12.992) |
| [`OpenOLAT/OpenOLAT`](https://github.com/OpenOLAT/OpenOLAT) | `454` | `NOASSERTION`→**Apache-2.0 real** (`p1078`) | `0` | `0` | ✅ sí (`olat`=18.496) |
| [`openedx/edx-platform`](https://github.com/openedx/edx-platform) | — | — | **SIN MEDIR** | **SIN MEDIR** | ⛔ **NO — ver `§184`** |

**De las `6` plataformas MEDIBLES: `0` nombran un artículo del Reglamento, y
exactamente `1` —Chamilo, en una plantilla de ajustes— nombra el Reglamento.**
La capacidad del art. 12 existe en todas (todas registran eventos); **lo que no
existe en ninguna es la noción de que ese registro tenga un plazo debido.**

⚠️ **Open edX está VIVO y NO ES MEDIBLE por este canal, y eso no es lo mismo que
un cero** (`§184`). Lo declaro sin medir, no ausente — la regla de `p1078` sobre
«no lo leí» frente a «no existe».

🔴 **Y los `37` aciertos de `AI Act` en Moodle, los `14` de Chamilo y los `8` de
OpenOLAT están CONTADOS Y NO LEÍDOS** (`G1079-6`). Sí leí los `5` de `six
months` en Moodle, y **los cinco están en librerías de terceros VENDORIZADAS**
(`public/lib/phpspreadsheet/`, `public/lib/google2-service/`): ninguno es código
de Moodle y ninguno habla de retención. **Si los hubiera contado en vez de
leerlos, habría publicado «Moodle menciona seis meses 5 veces», que es falso.**

## El plano del REGISTRO AUTOMÁTICO desde la pregunta que hace el cliente: **«¿puede la plataforma que YA CORRO conservar los registros seis meses?» — en `6` de `7` la respuesta es NO POR CONFIGURACIÓN, y en `4` es NO EXISTE EL AJUSTE** — añadido `p1080`

`p1079` contestó esta pregunta para Moodle: **no hay ningún ajuste que sean seis
meses**. La contesto para las otras seis y el resultado invierte la severidad del
pase anterior. 📌 **El problema de Moodle —una escalera cerrada cuyo valor más
cercano está corto entre `1` y `4` días— es el problema de la ÚNICA plataforma
del censo que tiene escalera. En las demás no hay nada que esté corto porque no
hay nada.**

| Plataforma | ¿Hay ajuste? | Tipo | Unidad | Por omisión | ¿Cumple `≥ 6` meses por omisión? | ¿Es satisfacible **por configuración**? |
|---|---|---|---|---|---|---|
| **Moodle** | Sí | **Escalera cerrada** (12 opciones) | días | `0` = **no borrar nunca** | ⚠️ sí, pero **conservando para siempre** | ✅ Sí — `365` o `1000` |
| **Canvas** | Sí | Entero libre | **meses** | `14` | ✅ Sí | ⚠️ Sí, pero **fuera de ámbito** |
| **OpenOLAT** | Sí | Entero libre | días | `365` | ✅ Sí | ⚠️ Sí, pero **fuera de ámbito** |
| **Chamilo** | Sí | Entero libre (`1`–`87600`) | horas | `720` (= 30 d) | ❌ No | ⚠️ Sí, pero **fuera de ámbito** |
| **ILIAS** | **No** | — | — | — | ❌ **No medible** | ❌ **No** |
| **Open edX** | **No** | — | — | — | ❌ **No medible** | ❌ **No** |
| **Sakai** | **No** | — | — | — | ❌ **No medible** | ❌ **No** |
| **Frappe LMS** | **No** | — | — | — | ❌ **No medible** | ❌ **No** |

🟢 **Ocho plataformas censadas. `1` tiene control del registro GENERAL. `3` lo
tienen sobre una clase estrecha que NO es el registro automático del art. 12. `4`
no tienen control de ningún tipo.** Verificado en código: `compose/code/p1080-retention-denominator/`,
**`PASS=44 / FAIL=0`**, con 14 controles negativos.

### El dato que cambia la conversación comercial

⚠️ **«Fuera de ámbito» no es un matiz: es la diferencia entre un ajuste y un
entregable.** Un centro que ponga `auditor_partitions_keep_months = 6` en Canvas
conserva seis meses de **seis tablas auditor** (altas de cuenta, autenticación,
curso, cambio de nota, feature flag, seudónimo) y **cero meses** del registro de
eventos del sistema de IA que el art. 12 obliga a emitir. 📌 **Un informe de
conformidad que cite ese ajuste como prueba del art. 26(6) está citando el
fichero equivocado**, y la puerta de `compose/` lanza `ScopeError` justamente ahí.

### El denominador, y por qué corrige a `p1079`

`p1079` tituló su pase «el primero en que el piso legal y el control de
ingeniería están en **UNIDADES DISTINTAS**» — meses naturales frente a días
enteros. 🔴 **Eso es cierto de Moodle y FALSO como generalización del dominio:
el control de Canvas está denominado en MESES** (`auditor_partitions_keep_months`),
de modo que «seis meses» se expresa **exacto y para toda fecha de inicio**, sin
conversión y sin banda de `181`–`184` días.

| Unidad del ajuste | ¿Expresa «6 meses» exacto? | Valor seguro para TODA fecha |
|---|---|---|
| **meses** (Canvas) | ✅ Sí, por construcción | `6` |
| **días** (Moodle, OpenOLAT) | ❌ No — sólo aproxima | **`≥ 184`** |
| **horas** (Chamilo) | ❌ No — sólo aproxima | **`≥ 4.416`** |

📌 **La conformidad depende del DENOMINADOR del ajuste, no de la buena voluntad
del administrador.** Y la plataforma que mejor lo expresa (Canvas) es la de
Norteamérica, **que es la región donde no hay deber que expresar**.

### Y el techo del RGPD, que el pase anterior no contó

El art. 5(1)(e) RGPD obliga a que la conservación sea **finita**. La omisión de
Moodle, `0` = *no borrar nunca*, **satisface el piso del art. 26(6) incumpliendo
el techo del RGPD**. ⛔ **De las `12` opciones de la escalera, sólo `2` (`365` y
`1000`) son lícitas bajo AMBOS deberes a la vez** — el mismo par que `p1079`
contó para el piso, pero por una razón más: no basta que sean `≥ 184`, hace falta
que **no sean infinitas**. 🔵 **Y la opción que un administrador LEE como «seis
meses», `180 d`, sigue siendo ilícita por el piso.**

## El plano de la CUOTA DE PLATAFORMA desde la pregunta que hace el cliente: **«¿cuál es MI plataforma, y puede conservar los registros seis meses?» — en `13` de `15` la respuesta es NO POR CONFIGURACIÓN, y en `9` es NO EXISTE EL AJUSTE** — añadido `p1081`

**La pregunta real del cliente** no es «¿qué LMS es mejor?». Es: **«corro esto
desde 2014; ¿me sirve para el art. 26(6) o tengo que construir algo?»**. El
censo de `15` responde eso, plataforma a plataforma, con la evidencia por bytes
detrás de cada fila.

### El censo completo, ordenado por lo que el cliente puede hacer mañana

| Plataforma | Repo | Licencia medida | ¿Cumple el art. 26(6) por configuración? | Qué tiene que hacer el estudio |
|---|---|---|---|---|
| **Moodle** | `moodle/moodle` | `GPL-3.0` | **Configurable, pero la escalera es CERRADA** | la escalera no tiene valor en `181`–`184`; hay que subir a `365 d` y justificar el exceso ante el art. 5(1)(e) RGPD |
| **Frappe framework** | `frappe/frappe` | `MIT`, `1.118 B` | **SÍ, campo libre en DÍAS** | poner **`≥ 184`**, nunca `180`; omisión `30 d` |
| OpenOLAT | `OpenOLAT/OpenOLAT` | `Apache-2.0` | **No** — audit log de la API REST | capa externa |
| Canvas | `instructure/canvas-lms` | `AGPL-3.0` | **No** — `6` clases auditor | capa externa |
| Chamilo | `chamilo/chamilo-lms` | `GPL-3.0` | **No** — papelera de reciclaje | capa externa |
| **Gibbon** | `GibbonEdu/core` | `GPL-3.0`, `35.121 B` | **No** — y por una razón nueva | ver abajo: el control es una **FECHA**, no un plazo |
| ILIAS | `ILIAS-eLearning/ILIAS` | `GPL-3.0` | **No existe el ajuste** | capa externa |
| Open edX | `openedx/edx-platform` | `AGPL-3.0` | **No existe el ajuste** | capa externa |
| Sakai | `sakaiproject/sakai` | `ECL-2.0` | **No existe el ajuste** | capa externa |
| Frappe LMS | `frappe/lms` | `AGPL-3.0`, `license.txt` | **No existe el ajuste** | **el framework sí lo tiene; la app no** |
| OpenEduCat | `openeducat/openeducat_erp` | `LGPL-3.0` ⚠️ incompleta | **No existe el ajuste** | capa externa **+ revisar la licencia** |
| Claroline | `claroline/Claroline` | `AGPL-3.0`, `34.616 B` | **No existe el ajuste** | capa externa |
| RosarioSIS | `francoisjacquet/rosariosis` | `GPL-2.0`, `15.214 B` | **No existe el ajuste** | capa externa |
| openSIS-Classic | `OS4ED/openSIS-Classic` | **sin licencia en el árbol** | **No existe el ajuste** | capa externa **+ pedir la licencia por escrito** |
| Fedena | `projectfedena/fedena` | **sin licencia en el árbol** | **No existe el ajuste** | capa externa **+ pedir la licencia por escrito** |

### 🥇 Gibbon: el único control del censo que es una FECHA y no un PLAZO

`modules/System Admin/dataRetention.php` + `src/Domain/System/DataRetentionGateway.php`
+ `dataRetentionProcess.php` + un test de aceptación. **Es un control de
retención real y bien construido**, pero leído por dentro:

> `Cutoff Date` — *«Include users with an end date preceding this date. Last
> login is used as a fallback.»*

⇒ 🔴 **Tres desajustes contra el art. 26(6), y los tres importan:**
1. **Es una FECHA DE CORTE, no un plazo.** El deber dice «conservar al menos seis
   meses»; esto pide «borra lo anterior a tal día». **No hay ningún campo donde
   escribir `184`.** Un administrador diligente que lo ejecute cada trimestre
   puede borrar registros de `2` meses de antigüedad sin violar ningún ajuste.
2. **El sujeto son USUARIOS, no el registro de actividad del art. 12.** El
   ámbito lo fija `dataRetentionDomains`: datos personales.
3. **El verbo es BORRAR.** Es una herramienta de supresión RGPD, es decir el
   deber CONTRARIO al del art. 26(6).

📌 **Y es el caso más instructivo del censo para una propuesta: la plataforma que
PARECE tenerlo resuelto —tiene un módulo llamado literalmente «Data Retention»—
es la que puede llevar al cliente a un incumplimiento con más confianza.** 🥇 **Un
grep por el nombre del módulo da un falso positivo de conformidad. Hay que leer
el campo.**

### 🥇🥇 La pregunta de licencia que el cliente no sabe que está haciendo

**`frappe/frappe` es MIT y `frappe/lms` es AGPL-3.0.** El cliente dice «corro
Frappe». **Son dos respuestas opuestas:**

- Si el estudio extiende el **framework** (MIT) → puede entregar propietario.
- Si toca la **app LMS** (AGPL-3.0) → copyleft de red, y servirla por HTTP ya
  dispara la obligación.

⇒ 📌 **Antes de prometer un entregable propietario sobre «Frappe», hay que
preguntar QUÉ Frappe.** Y lo mismo, en otra dirección, con `openSIS` y `Fedena`:
**sin fichero de licencia en el árbol no hay concesión que invocar**, así que lo
que el estudio necesita no es un análisis, es **una licencia por escrito del
titular**. 🔵 **Eso es trabajo de contrato, no de ingeniería, y conviene
descubrirlo en la semana 1 y no en la 9.**

### Lo que esto significa para un compromiso, por tipo de cliente

- **Cliente con Moodle** (el caso más común en EMEA y LATAM): tiene el control,
  **no tiene el valor**. Trabajo pequeño y bien definido: subir a `365 d` y
  documentar la minimización. **No vender un proyecto; vender un informe.**
- **Cliente con Open edX, ILIAS, Sakai, Claroline, RosarioSIS, openSIS, Fedena u
  OpenEduCat** (`9` de `15`): **no hay ajuste que poner.** La capa externa de
  `P630` es la única vía, y las licencias copyleft de la mayoría obligan a que
  viva **fuera** del proceso de la plataforma.
- **Cliente con Gibbon o Canvas**: tiene algo que se llama como el deber y no lo
  cumple. **El entregable más valioso es la lista de lo que su control NO
  cubre.**

## El plano de la INTEGRIDAD DE LA CONCESIÓN desde la pregunta que hace el cliente: **«¿puedo usar esto, y qué tengo que conservar si lo uso?» — en `2` de `10` agentes la respuesta es NO, y en `55` de `56` copias de un mismo Apache-2.0 el texto que se redistribuye NO es el texto de Apache** — añadido `p1082`

**Por qué este plano es de plataforma y no sólo de agentes.** Una plataforma de
educación se entrega *con* su inventario de terceros: el LMS, los módulos, y
ahora los agentes que se le cuelgan encima. El artefacto que decide si esa
entrega es legal no es el código: es el fichero de texto que se copia al lado.
Este pase midió ese fichero en `56` copias de un mismo upstream y en `10`
agentes, y la respuesta cambia según **cuál** de las dos preguntas se haga.

### Las plataformas y el sustrato, ordenados por lo que el cliente puede hacer mañana

| Sistema | ★ | Licencia POR BYTES | ¿Puede un estudio relicenciar el derivado? | ¿Qué obliga a conservar? |
|---|---|---|---|---|
| [`CAHLR/OATutor`](https://github.com/CAHLR/OATutor) | `292` | **MIT** | **sí** | aviso de copyright + texto MIT |
| [`ArnaudGuiovanna/tutor-mcp`](https://github.com/ArnaudGuiovanna/tutor-mcp) | `119` | **MIT** | **sí** | aviso de copyright + texto MIT |
| [`ideas-edu/ideas`](https://github.com/ideas-edu/ideas) | `28` | **Apache-2.0 canónico** | **sí** | `NOTICE` + avisos + cambios marcados |
| [`GeminiLight/gen-mentor`](https://github.com/GeminiLight/gen-mentor) | `138` | **CC0-1.0** (renuncia) | **sí, sin condiciones** | nada — es renuncia, no concesión |
| [`HKUDS/DeepTutor`](https://github.com/HKUDS/DeepTutor) | `67.023` | Apache-2.0 **MUTADO** | sí, con cautela | 🔴 el aviso de **HKU** y el texto **TAL CUAL LO RECIBIÓ** |
| [`moodle/moodle`](https://github.com/moodle/moodle) | `7.710` | **GPL-3.0** | no: derivado GPL | código fuente del derivado |
| [`frappe/lms`](https://github.com/frappe/lms) | `3.484` | **AGPL-3.0** | no: copyleft **de red** | fuente incluso sirviéndolo por red |
| [`HugeCatLab/ChatTutor`](https://github.com/HugeCatLab/ChatTutor) | `1.334` | **AGPL-3.0** | no: copyleft de red | fuente incluso sirviéndolo por red |
| [`JushBJJ/Mr.-Ranedeer-AI-Tutor`](https://github.com/JushBJJ/Mr.-Ranedeer-AI-Tutor) | `29.521` | ⛔ **NINGUNA** | **NO. Nada.** | todos los derechos reservados |
| [`Nutlope/llamatutor`](https://github.com/Nutlope/llamatutor) | `2.055` | ⛔ **NINGUNA** | **NO. Nada.** | todos los derechos reservados |

🔴 **La lectura que cambia una propuesta: el eje NO es permisivo-contra-copyleft
en este plano, es CONCEDE-contra-NO-CONCEDE.** Las dos piezas con más estrellas
después de DeepTutor —`31.576★` juntas— no conceden nada. **Un cliente que
llegue con «queremos algo como Mr. Ranedeer» está pidiendo una pieza que no se
puede usar, y eso se le dice en la primera reunión, no en la auditoría previa al
despliegue.**

### 🥇 La pregunta que el cliente no sabe que está haciendo

Cuando un cliente pregunta «¿es Apache-2.0?», la respuesta útil tiene **dos**
partes, y este pase mide que la segunda casi nunca se da:

1. **¿Qué licencia es?** — la contesta `license.spdx_id`, gratis, y acierta.
2. **¿Es el texto de esa licencia SIN MODIFICAR, y conserva la atribución?** —
   no la contesta nadie por defecto, y en el censo de este pase la respuesta es
   **NO en `55` de `56` copias** para la primera mitad y **NO en `2` de `56`**
   para la segunda.

**Por qué importa, en términos del contrato y no de la ideología:** Apache-2.0
`§4` obliga a entregar *una copia de esta Licencia* y a conservar los avisos de
copyright y atribución. Si lo que se redistribuye es un Apache-2.0 con tres
palabras cambiadas en `§1` y `§4(d)`, **lo que se ha entregado al cliente no es
«una copia de esta Licencia»**, y el SBOM que dice `Apache-2.0` describe un
documento que no existe con ese nombre. El riesgo no es que alguien demande: es
que **la cadena de atribución que el cliente firma no reproduce**, y eso sale a
la luz en la *due diligence* de la ronda siguiente o de la adquisición.

### Lo que esto significa para un compromiso, por tipo de cliente

- **Universidad o ministerio (compra pública, auditoría formal).** Exigirán
  inventario con licencia **y** procedencia. 🔴 **Un `Apache-2.0` mutado pasa el
  escáner y falla la auditoría documental**, porque el auditor compara el texto
  entregado con el texto de referencia, no con el upstream. ⇒ Usar `P632` en la
  puerta de entrada y archivar el hash canónico, no el del upstream.
- **EdTech privada que va a levantar capital.** El problema real son las `2`
  piezas sin concesión: **`31.576★` de tracción que no se puede incorporar.** Si
  ya están dentro, hay que sacarlas antes de la *due diligence*, no después.
- **Cliente que quiere SaaS multi-inquilino.** `frappe/lms` y `ChatTutor` son
  **AGPL-3.0**: servir por red dispara la obligación de fuente. `moodle` es
  GPL-3.0, que no la dispara al servir pero sí al distribuir. **La diferencia
  entre las dos decide la arquitectura, así que se decide antes de escribirla.**
- **Cliente que sólo quiere un piloto.** `OATutor` (MIT, Berkeley, `pushed_at`
  2026-12-12) y `tutor-mcp` (MIT) son las dos únicas piezas del censo que un
  estudio puede copiar, modificar y relicenciar sin condiciones de reciprocidad
  — y `tutor-mcp` además ya habla MCP, así que entra en una composición de
  agentes sin capa de adaptación.

## El plano de la CAPA EXTERNA desde la pregunta que hace el cliente: **«¿cuánta capa de agentes existe YA para MI plataforma?» — en `3` de `12` la respuesta es CERO, y son justamente tres de las que no tienen ajuste de retención** — añadido `p1083`

Cuatro pases de este árbol terminan en la misma frase: *«hay que poner una capa
externa»*. Ningún pase había medido **cuánta capa existe ya**. Medido hoy,
exigiendo `mcp` en el nombre del **repositorio** y no del dueño (para no comer
el barrido de `full_name` de `#259`):

| ¿Qué corre el cliente? | Servidores MCP | ¿Cumple el art. 26(6) por configuración? | Qué significa para el estudio |
|---|---|---|---|
| **Moodle** | **`79`** | 🟡 configurable, sin valor entre `181`–`184 d` | 🟢 **ecosistema maduro: el trabajo es ELEGIR e integrar, no construir** |
| **Canvas** | **`69`** | 🔴 no — `6` clases auditor | 🟢 maduro, **pero la pieza más capaz (`54` herramientas) NO TIENE LICENCIA** |
| Blackboard *(propietaria)* | `49` | n/a | 🟡 hay capa, no hay código de la plataforma |
| Google Classroom *(gratis-cerrada)* | `47` | n/a | 🟡 capa abundante, `63 %` **sin licencia usable** |
| Brightspace *(propietaria)* | `41` | n/a | 🟡 `RohanMuppa/brightspace-mcp-server`, `75★`, **MIT por bytes** |
| **ILIAS** | `7` | ⛔ **no existe el ajuste** | 🔴 **construir**, y es EMEA (DE/CH) |
| **Sakai** | `5` | ⛔ **no existe el ajuste** | 🔴 **construir** |
| **Open edX** | `4` | ⛔ **no existe el ajuste** | 🔴 **construir**, y es el despliegue nacional de APAC |
| **OpenOLAT** | `2` | 🔴 no — audit log de la API REST | 🔴 **construir**, y es EMEA (CH `46 %`, DE `25 %`) |
| **Chamilo** | **`0`** | 🔴 no — papelera de reciclaje | 🔴🔴 **CERO. `95.000+` portales declarados y ni una pieza. Es el caso LATAM.** |
| **Claroline** | **`0`** | ⛔ **no existe el ajuste** | 🔴🔴 **CERO** |
| **RosarioSIS** | **`0`** | ⛔ **no existe el ajuste** | 🔴🔴 **CERO** |

### 🥇 La frase que se puede decir en una primera reunión, y está medida

**«Si corre Moodle o Canvas, el problema es de integración: hay `79` y `69`
piezas y el trabajo es elegirlas y auditarles la licencia. Si corre Chamilo,
Claroline o RosarioSIS, no hay nada que elegir: hay `0`, y el trabajo es
construir.»**

Y el reparto de esfuerzo que se deriva, también medido: **`90` servidores para
las dos plataformas propietarias (Blackboard `49` + Brightspace `41`) contra
`18` para las siete abiertas juntas (`5,0 : 1`).** ⇒ 📌 **LA CAPA EXTERNA SIGUE
EL TAMAÑO DE MERCADO, NO LA NECESIDAD TÉCNICA.** El art. 26(6) muerde más
fuerte justo donde la oferta es `0`.

### 🔴 Y una plataforma del censo cambió de categoría: hay una LMS abierta «AI-native» con licencia permisiva

[`Selleo/mentingo`](https://github.com/Selleo/mentingo) — `120★`, **MIT leída
por bytes (`1.062 B` / `ceb97717de1f`)**, autoalojable, con mentor de IA y
*role-play* incorporados. **Es la primera fila que este árbol encuentra que no
envuelve una LMS sino que la SUSTITUYE, y la única permisiva del grupo.**
⚠️ **Dicho con la cautela que merece: `120★` no es una plataforma institucional.
Las `15` del censo mueven matrículas nacionales; ésta no ha demostrado todavía
que aguante una.** **No se propone como reemplazo de Moodle; se propone como
punto de partida cuando no hay plataforma heredada que respetar.**

### 🔴 El riesgo que un cliente de Canvas tiene que oír este trimestre

La cifra de instalaciones más precisa que existe hoy para Canvas —**`8.809`
clientes en `50` países**— **no viene de un rastreador: viene del análisis de
los datos de una filtración**. Instructure descubrió la intrusión el
**`2026-04-29`**; `ShinyHunters` reclamó **`9.000` centros y `275 M` usuarios**
(cifras **no confirmadas** por Instructure), con un archivo de `3,65 TB`.
Instructure **sí ha confirmado** exposición de nombres, correos, identificadores
de alumno y algunos mensajes privados, y una **segunda** vía de acceso el
`2026-05-07`. Es el **segundo** compromiso confirmado por el mismo actor en unos
ocho meses. ⇒ 📌 **PARA UN ENCARGO SOBRE CANVAS, LA ROTACIÓN DE CREDENCIALES DE
API Y EL INVENTARIO DE CUENTAS *Free-For-Teacher* SON TRABAJO DE LA SEMANA 1, NO
DE LA FASE 2** — y en K-12 arrastran FERPA y COPPA. ⚫ **Todo este párrafo es
SECUNDARIO: no se ha leído la página de incidencia de Instructure, que no
resuelve en esta sesión** (`G1083-1`).

## El corte de versión que decide un encargo sobre Chamilo — añadido `p1084`

**Chamilo es la celda que `p1083` señaló como la única donde coinciden deber,
parque y vacío total** (`95.000+` portales declarados, capa externa en `0`).
Este pase mide la plataforma antes de proponer nada, y encuentra que **la
decisión de arquitectura se toma en la elección de RAMA, no en el lenguaje.**

| línea | rama | API de retención | estado |
|---|---|---|---|
| **`1.11.x`** | `1.11.x` | `main/inc/lib/webservices/Rest.php`, **`184.343 B`**, `5` acciones de retención | 🟢 **es donde está el parque** |
| `2.x` | `2.0` | API Platform (`src/CoreBundle/ApiResource/`) | 🟡 reescritura |
| `3.x` | `3.0` / `master` | API Platform, `14.070` ficheros, etiquetas hasta **`v3.0.2`** | 🟡 lo nuevo, sin parque |

🔴 **Clonar `master` para «ver la API» devuelve una plataforma que casi ningún
portal del parque está ejecutando.** ⇒ 📌 **PARA UN ENCARGO DE CHAMILO, LA
PRIMERA PREGUNTA AL CLIENTE NO ES «¿QUÉ QUIERE AUTOMATIZAR?» SINO «¿QUÉ VERSIÓN
CORRE?», Y LA RESPUESTA CAMBIA EL PRODUCTO ENTERO.** Es la misma forma que esta
KB ya publicó para el ajuste de retención: **el deber muerde igual en las dos
líneas, y el instrumento para cumplirlo existe sólo en una.**

### 🥇 Las plataformas abiertas de este plano, con su capa de integración RE-MEDIDA

`p1083` publicó que la capa externa sigue al tamaño de mercado. Con el
instrumento de *plugins* —el que lleva veinte años construido— **el orden es el
contrario**:

| Plataforma | licencia del anfitrión | `<nombre> plugin` | lectura |
|---|---|---|---|
| **Moodle** | GPL-3.0 *(bytes)* | **`4.761`** | 🥇 directorio y API de *plugins*; el ecosistema más grande del plano |
| **ILIAS** | GPL-3.0 *(bytes)* | **`213`** | 🥇 precisión `8/8`; *plugins* de universidades alemanas con nombre |
| **Open edX** | AGPL-3.0 *(`35.136 B`, bytes)* | `147` | 🟢 ecosistema real |
| **Sakai** | ECL-2.0 | `20` | 🟡 pequeño |
| **Claroline** | GPL-3.0 | `19` | 🔴 **el anfitrión lleva sin *commit* desde `2021-07-13`** |
| **Chamilo** | GPL-3.0 | `15` | 🔴 **`15` *plugins* y `1` pieza de capa de agentes** |
| **RosarioSIS** | GPL-2.0 | `4` | 🔴 mínimo |
| **OpenOLAT** | **Apache-2.0 (`10.982 B`, leída por bytes)** | `1` | 🔴 mínimo; ⚠️ **la API dice `NOASSERTION`: FALSO NEGATIVO** |
| Blackboard *(propietaria)* | — | `55`, **precisión `1/10`** | ⚫ el crudo está inflado por homónimos |
| Brightspace *(propietaria)* | — | `8` | ⚫ |

📌 **`7` abiertas `419` contra `2` propietarias `63`: `6,65 : 1` A FAVOR DE LAS
ABIERTAS**, justo el signo contrario al `5,0 : 1` que midió MCP. **La capa de
AGENTES sigue al mercado; la de INTEGRACIÓN sigue a la EXTENSIBILIDAD.** Para
Globant la consecuencia es directa: **sobre una plataforma abierta no se parte de
cero, se parte de un directorio de *plugins*; lo que falta no es la integración,
es la capa de AGENTES encima de ella.**

### 🔴 Y la pieza de IA que ya existe sobre una plataforma abierta, con su cláusula

**`github.com/surlabs/AIChatForILIAS`** — chat de IA para los usuarios de ILIAS,
**AGPL-3.0 leída por bytes (`34.523 B`)**. ⚠️ **AGPL tiene cláusula de red: un
despliegue SaaS para un cliente obliga a ofrecer el código fuente a los usuarios
del servicio.** ⇒ 📌 **Es la única capa conversacional sobre plataforma abierta
de este censo y su licencia es la más exigente del plano. Eso se dice en la
primera reunión, no en la novena** — es el mismo aviso que esta KB dio para
`DMontgomery40/mcp-canvas-lms`, pero por la razón opuesta: **allí no hay
concesión; aquí la hay y es fuerte.**

### 🔴🔴 Y una corrección a esta propia KB, encontrada al verificar los anfitriones

**`OpenOLAT/OpenOLAT` lleva `Apache License Version 2.0` LEÍDA POR BYTES
(`LICENSE`, `10.982 B`, `26.248` ficheros) y el campo de la API dice
`NOASSERTION`.** Es un **FALSO NEGATIVO sobre una de las `15` plataformas del
censo**, no sobre un repositorio marginal, y reproduce por enésima vez la ley que
esta KB tiene publicada: **ese campo comete los dos errores opuestos.**

🥇🥇 **Y de paso cierra el asunto del «ancla Apache» con TRES tamaños de TRES
proyectos distintos: `9.986 B` (`p1082`), `10.982 B` (OpenOLAT) y `11.358 B`
(`jasp-nerd/courseforge`).** ⇒ 📌 **Apache-2.0 NO TIENE UN TAMAÑO CANÓNICO, y la
causa está en su propio texto: el `APPENDIX: How to apply the Apache License to
your work` es la parte que el licenciante está INSTRUIDO a editar. La identidad
por bytes vale para MIT —`12` de `12` colapsan— y NO vale para Apache-2.0.**

## Pase 47 (`p1085`, 2026-12-17) — El cuarto filtro sobre las plataformas ABIERTAS, y por qué la tabla de `p1084` no se puede completar

### 🥇🥇🥇 `P1085-1` ACERTADA: en `8` de las `10` plataformas abiertas la tasa de atadura NO SE PUEDE CALCULAR

El sobre sellado nombró, antes de medir, una clase que la nominación `#1` no
contemplaba: **`(D)` LA TASA INDEFINIDA**. Es la que se come el plano.

| Plataforma abierta | Capa MCP censada | En plano (leída) | Atados | Tasa | Veredicto del instrumento |
|---|---|---|---|---|---|
| **ILIAS** | `12` | `9` | `4` | **`44,4 %`** | 🟢 calculable |
| **Sakai** | `7` | `5` | `1` | **`20,0 %`** | 🟡 calculable, **`1` repo decide** |
| **Open edX** | `3` | `2` | `0` | `0,0 %` | 🔴 **CUANTIZADA** (`n=2` ⇒ sólo `0/50/100 %`) |
| **OpenOLAT** | `2` | `2` | `1` | `50,0 %` | 🔴 **CUANTIZADA** |
| **Chamilo** | `1` | `1` | `0` | `0,0 %` | 🔴 **CUANTIZADA** (`n=1` ⇒ sólo `0/100 %`) |
| **Claroline** | **`0`** | `0` | — | **INDEFINIDA** | 🔴🔴 `0/0` |
| **RosarioSIS** | **`0`** | `0` | — | **INDEFINIDA** | 🔴🔴 `0/0` |
| **openSIS** | **`0`** | `0` | — | **INDEFINIDA** | 🔴🔴 `0/0` |
| **Gibbon** | **`0`** | `0` | — | **INDEFINIDA** | 🔴🔴 `0/0` |
| **frappe/education** | **`0`** | `0` | — | **INDEFINIDA** | 🔴🔴 `0/0` |

🔴 **`5` indefinidas (`0/0`) + `3` cuantizadas (`n ≤ 2`) = `8` de `10`.**
🔴🔴 **Y el error que esto fabrica es el PERMISIVO, el peligroso: un *pipeline*
ingenuo imprime `0/0` como `0 %` y archiva CINCO plataformas junto a Canvas
(`4,2 %`), es decir, como «capa genérica y embarcable», cuando lo que dicen no
es «no hay atadura» sino «NO HAY CAPA».**

### 🥇🥇🥇 La prueba que `p1084` llamó «la más decisiva del árbol» NO SE PUEDE CORRER

La nominación `#1` fijó el experimento: *«si Open edX —autoalojado pero
desplegado por consorcios grandes— se parece a Canvas, la ley es del TAMAÑO DEL
DESPLIEGUE, no del modelo»*. **Open edX salió `0/2` = `0 %`, que es
Canvas-like.** 🔴 **Y no decide nada: con `n = 2` los únicos valores
expresables son `0 %`, `50 %` y `100 %`. El `18,3 %` de Moodle NO ES
EXPRESABLE en ninguna plataforma con menos de `6` repositorios en plano.**
⇒ **La hipótesis `(A)`/`(B)` de `§225` es, en `8` de `10` plataformas, NO
FALSABLE con este instrumento** — y eso no es un resultado negativo, es un
defecto de diseño del experimento que sólo se ve al correrlo.
📌 **En Sakai, `1` solo repositorio (`Joeboy77/ug-sakai-mcp`, Universidad de
Ghana) mueve la tasa de `0 %` a `20 %`.** La cifra que más se parece al
`18,3 %` de Moodle la decide **una persona en Accra**.

### 🥇 `P1085-2` ACERTADA POR EL SIGNO: la partición «autoalojado vs SaaS» NO se reproduce

Las `5` plataformas con capa son **TODAS autoalojadas**, así que `§225` predice
que todas se parezcan a Moodle (`18,3 %`). Medido: **`0 %`, `0 %`, `20 %`,
`44,4 %`, `50 %`** — un rango de `0` a `50` puntos **dentro de una sola clase**.
**ILIAS (`44,4 %`) y OpenOLAT (`50 %`) están a `2,4×` y `2,7×` de Moodle**, y
las dos son plataformas de universidades germanófonas, cada una desplegada por
unas decenas de instituciones distintas.
🔧 **`§225` no se borra: se le pone ÁMBITO.** Vale para contrastar un extremo
SaaS con un extremo autoalojado a `n = 120`; no ordena las autoalojadas entre sí.

### 🔴 La clase `(F)` del sobre, CONFIRMADA: `0 %` de atadura que no es ecosistema

Las `2` filas de Open edX son **del mismo dueño**, `blend-ed`, cuyos `15`
repositorios (`tutor-contrib-*`, `frontend-app-*`, `frontend-component-header`)
son **una línea de producto de un proveedor de servicios Open edX, toda
AGPL-3.0**. El filtro dice `0 %` atado = «genérico». 🔴 **Pero un ecosistema de
un solo fabricante no es un ecosistema, y la AGPL-3.0 impone exactamente la
obligación que `P497` manda mantener FUERA del proceso del cliente.**

### 🔵 Lo que este plano NO dice

- **No midió si alguna de las `23` piezas FUNCIONA.** `0` de `23` ejecutados, por
  política (`15.º` pase). El filtro mide atadura DECLARADA y, ahora, atadura
  LEÍDA EN CÓDIGO en `3` casos; no funcionamiento.
- **No re-censó Blackboard (`115`), Google Classroom (`61`) ni Brightspace (`57`)**
  con el cuarto filtro: son plataformas PROPIETARIAS, así que su capa no es
  sustrato que Globant pueda construir, y sus recuentos están contaminados
  (`blackboard` es palabra común inglesa).

## Pase 48 (`p1086`, 2026-12-18) — La capa externa de cada plataforma, re-adjudicada POR CÓDIGO, y una tasa de `p1085` se cae

`p1085` publicó tasas de atadura por plataforma calculadas sobre la
**descripción**. Leído el código de las `20` filas, las tasas se mueven y una
plataforma cambia de veredicto.

| Plataforma abierta | En plano | Atados `p1085` | Atados `p1086` (código) | Tasa `p1086` | Qué cambió |
|---|---|---|---|---|---|
| **ILIAS** | `9` | `4` | `4` | **`44,4 %`** | 🟡 **misma cifra, distintas filas**: entra `DenizAltunkapan`, sale `wiestju` |
| **Sakai** | `5` | `1` | **`3`** | **`60,0 %`** | 🔴 **`pius-code` y `BuriAhmad` re-adjudicados** |
| **Open edX** | `2` | `0` | `0` | `0,0 %` | 🔴 sigue **CUANTIZADA** (`n=2`) |
| **OpenOLAT** | `2` | `1` | **`2`** | **`100 %`** | 🔴🔴 **`vctrchappot` atado en el manifiesto** |
| **Chamilo** | `1` | `0` | `0` | `0,0 %` | 🔴 sigue **CUANTIZADA** (`n=1`) |
| Claroline · RosarioSIS · openSIS · Gibbon · `frappe/education` | `0` | — | — | **INDEFINIDA** | 🔴🔴 `0/0`, sin cambio |

🥇🥇 **ILIAS es el caso que más enseña y el que un informe de cliente habría
ocultado: la tasa NO se mueve (`44,4 %` antes y después) y sin embargo DOS de
sus cuatro filas son distintas.** Entra `DenizAltunkapan/ilias-mcp` (defecto
Stuttgart en `config.py:72`) y sale `wiestju/ilias-mcp` (KIT es `1` de `2`
proveedores). 📌 **Una tasa estable sobre una población re-adjudicada es la
forma más cara de acertar: el número habría «validado» el instrumento que
acababa de fallar dos veces.** ⇒ 🔧 **Obligación: cuando se re-mide una tasa,
se compara la PERTENENCIA fila a fila, no el valor.**

🔴 **OpenOLAT pasa a `100 %` (`2` de `2`) y eso NO es una tasa**: con `n = 2`
los únicos valores expresables son `0`, `50` y `100`. **Se publica con su `n`
pegado, como manda `§238`**, y lo que significa no es «OpenOLAT ata más» sino
**«las dos únicas piezas de OpenOLAT que existen están atadas a una escuela
suiza cada una»** — UZH y BMS Winterthur.

🔴 **Sakai sube de `20,0 %` a `60,0 %` (`3` de `5`) y la causa es una cota
inferior resuelta, no una medición nueva**: `pius-code/sakai-mcp` no tenía
descripción y `p1085` lo contó como cota inferior; su `test.py` apunta a
`sakai.ug.edu.gh`. 🥇 **Y entonces aparece el hecho de negocio: `2` de los `5`
clientes de Sakai del mundo abierto apuntan a LA MISMA universidad, la de
Ghana** (`Joeboy77` y `pius-code`, dueños distintos, sin relación aparente).
📌 **Dos implementaciones independientes del mismo campus es la señal más
fuerte de demanda no atendida que este plano ha producido** — y la Universidad
de Ghana no estaba en ninguna lista de este sector.

### 🥇 El único genérico LIMPIO del plano, medido en código, y es japonés

`sayt25606-rgb/sakai-tasks-mcp` (Apache-2.0, `1 ★`) declara
**`SAKAI_HOST: str = ""`** en `src/config.py:66` — **cadena vacía, sin defecto
de campus en ninguna parte** — y su interfaz pide el dominio al usuario con una
lista de ejemplo (`docs/index.html`). Las apariciones de
`tact.ac.thers.ac.jp` están **todas en pruebas y documentación**.
📌 **Es el patrón de referencia:** si el objetivo es embarcabilidad, el defecto
correcto es **vacío**, no «el campus del autor». 🔴 **Y obliga a corregir la
región del plano: ver `intel/market.md`, APAC.**

### 🔵 Lo que este plano sigue sin decir

- **Blackboard, Google Classroom y Brightspace siguen sin re-censar**
  (`G1085-4`, segunda vez declarada): propietarias y con recuento contaminado.
- **`5` plataformas siguen a `0/0`** y el error que eso fabrica sigue siendo el
  permisivo (`P1085-1`).
- **`0` de `23` ejecutados.** Las tasas miden atadura **leída**, no
  funcionamiento.

## Pase 49 (`p1087`, 2026-12-19) — La capa externa por PLATAFORMA, contada por despliegues servidos: Sakai adelanta a ILIAS y la causa no es el tamaño del mercado

`p1083` midió la capa externa **por número de repositorios** y `p1084`–`p1086`
por **atadura**. Este pase la cuenta por **despliegues reales empaquetados**
(`instancias_servidas`), que es la magnitud que decide si una pieza se puede
embarcar en un encargo sin reescribirla.

| plataforma | piezas en el plano | Σ instancias reales empaquetadas | instancias POR PIEZA | pieza con el registro mayor | licencia, leída por bytes |
|---|---|---|---|---|---|
| **Moodle** | `4` | **`8`** | 🥇 **`2,00`** | `nialvape/utn-mcp` (`4` probadas) | **ISC** `748 B` `2ad14eb14513` |
| **Sakai** | `5` | **`6`** (+ `1` pieza `∀`) | **`1,50`** sobre las `4` con entero | `sayt25606-rgb/sakai-tasks-mcp` (`4`) | **Apache-2.0** `11.357 B` `c71d239df917` |
| **ILIAS** | `9` | **`9`** | 🔴 **`1,00` exacto** | `smlfg/ilias-cli` (`3`) | **MIT** `1.069 B` `c428be647d34` |
| **OpenOLAT** | `2` | **`2`** | **`1,00`** | `vctrchappot/OpenOLAT-MCP` (`1`) | *(sin medir este pase)* |
| **Open edX** | `2` | **`∀`** (fabricante) | — | `blend-ed/openedx-mcp` | *(sin medir este pase)* |
| *genérico sin plataforma* | `1` | **`∀`** | — | `minchiox/studium` | *(sin medir este pase)* |

🥇🥇 **El hallazgo no es un orden, es una CONSTANTE: ILIAS da `1,00` instancias
por pieza, exacto, con `9` piezas y `9` instancias.** Nueve repositorios
distintos, nueve despliegues distintos, **ni un solo registro compartido**. La
causa es estructural y ya estaba escrita en `p1084`: **ILIAS se autoaloja, así
que cada estudiante escribe el cliente de SU campus.** Lo nuevo es que ahora
tiene número y el número es la unidad.
⇒ 🔧 **El recuento de REPOSITORIOS mide ESFUERZO DUPLICADO; el de INSTANCIAS mide
ALCANCE.** ILIAS es la plataforma con MÁS piezas (`9` de `23`) y la de MENOR
alcance por pieza. **Moodle, con menos de la mitad de piezas, dobla su alcance**
— y lo dobla por una sola razón: **sus dos piezas argentinas sirven a
instituciones que son multi-campus por construcción.**

🔴 **Open edX no cabe en la columna y eso es el hallazgo, no un hueco.** Sus dos
piezas son del FABRICANTE (`blend-ed`) y sirven a *cualquier* despliegue: su
`instancias_servidas` es **`∀`**, que **no es comparable con `4` ni con `1`**. Una
tabla que lo forzara a un entero mentiría en la dirección cara: parecería la
plataforma peor cubierta cuando es la única con cobertura universal.

### 🔵 Lo que este plano sigue sin decir

- **Blackboard, Google Classroom y Brightspace siguen sin re-censar**
  (`G1085-4`, TERCERA vez declarada): propietarias y con recuento contaminado.
- **`0` de `23` ejecutados.** Las cifras miden alcance **leído**, no funcionamiento.
- 🔴 **La corrección por precisión de las `9` razones de *plugins* (`G1084-4`)
  NO se ha hecho, y por mandato de la propia nominación de `p1086` se DEGRADA
  AQUÍ a decisión explícita y se RETIRA de la lista de nominaciones.** Cuatro
  pases arrastrándola la convirtieron en adorno. Ver `intel/trends.md` `§259`.

## Pase 50 (`p1088`, 2026-12-19) — La capa externa `∀` separada por concesión: qué plataforma deja embarcar y cuál no

La adjudicación de este pase cruza **cobertura universal** con **concesión**, y para una
`studio` las dos columnas juntas deciden más que cualquiera por separado.

| plataforma | pieza `∀` medida | concesión | ¿embarcable en un derivado cerrado? |
|---|---|---|---|
| **Sakai** (Apereo, Apache-2.0) | `jtayped/sakai-mcp` | **MIT** | 🟢 **Sí** — y la guarda de mismo origen ya viene probada |
| **Moodle** (GPL) / genérico | `minchiox/studium` | **MIT** | 🟢 **Sí** — trae su propio LMS simulado; el núcleo Moodle sigue siendo `GPL` y no se toca si se integra POR API |
| **Open edX** (AGPLv3) | `blend-ed/openedx-mcp` | **AGPL-3.0** | 🔴 **No sin abrir el derivado** — copyleft de red, y la plataforma de abajo ya es `AGPLv3` |
| **Open edX vía `tutor`** | `blend-ed/tutor-contrib-openedxmcp` | **AGPL-3.0** (fichero idéntico al anterior) | 🔴 **No** — y además su `∀` depende de que el cliente ya corra `tutor` |
| **Moodle (UTN, Argentina)** | `NicolasViruel/moodle-utn-mcp` | 🔴 **SIN FICHERO DE LICENCIA** (clon verificado) | ⛔ **No, y no por copyleft: por ausencia de concesión.** Sin permiso expreso no hay derecho de uso que heredar |

🥇 **La regla de venta que sale de esta tabla, y es nueva porque antes la columna de
cobertura y la de concesión se miraban por separado: la cobertura universal NO compra nada
si la concesión no deja embarcar.** Las `2` piezas `AGPL` de `blend-ed` son `∀` **reales**
—están parametrizadas y una está probada— y aun así son las menos utilizables de las `4`
para un encargo que entregue binario cerrado. Al revés, `minchiox/studium` y
`jtayped/sakai-mcp` son `∀` **y** `MIT`: **son las dos únicas piezas de las `23` que
combinan cobertura universal con concesión permisiva**, y por eso son el punto de partida
por defecto de esta KB para un encargo multi-institución.

⚠️ **Lo que esta tabla NO dice:** que Open edX esté descartado. Dice que **la capa MCP de
`blend-ed` no se puede cerrar**. Integrar Open edX por API desde una capa propia sigue
siendo posible; lo que no se puede es derivar de `openedx-mcp` y no publicar.

🟢 **CONTROL POSITIVO de este pase, declarado en esta misma sección (obligación `H1` de
`p1087`): los `5` repositorios reales se clonaron **VIVOS** por el mismo canal y en el mismo
momento (`HEAD` `80812ad` · `92b4a51` · `1c5424d` · `77fe4e4` · `b498ab2`), mientras el
control conocido-falso `gmilano/repo-inventado-control-1088` salió **MUERTO**. ⇒ **Las
ausencias publicadas en esta sección (`0` promesas, `0` ficheros de prueba, `0` repositorios
nuevos, la licencia ausente) son del MUNDO y no del instrumento.**

## Pase 51 (`p1089`, 2026-12-20) — Qué plataforma deja al cliente poner su propio *host*, y cuál lo deja arrancar contra el de otro

La pregunta que llega al estudio no es «¿está parametrizado?» sino **«si mi equipo se olvida
una variable, ¿contra qué campus arranca esto?»**. Medido sobre las `23` capas externas, por
plataforma:

| Plataforma | licencia del núcleo | capa externa `∀` SIN respaldo | capa externa `∀` CON respaldo | capa ATADA |
|---|---|---|---|---|
| **Open edX** | AGPL-3.0 | 🥇 `1` (`tutor-contrib-openedxmcp`) | `1` (`openedx-mcp`) | `0` |
| **ILIAS** | GPL-3.0 | 🥇 `1` (`pascalhubacher`) | `2` (`DenizAltunkapan`, `keremilgaz`) + `1` por extensión (`wiestju`) | 🔴 `1` (`Arudchayan`, guarda de origen) |
| **Sakai** | Apache-2.0 | `0` | `1` (`Joeboy77`) | 🔴 `1` (`pius-code`, cableado) |
| **Moodle** | GPL-3.0 | `0` | `1` (`CaioCastro1`) | 🔴 `1` (`NicolasViruel`, y **sin concesión**) |
| **OpenOLAT** | Apache-2.0 | `0` | `1` servidor (`vctrchappot`) | 🔴 `1` extensión (el MISMO repo) |

🥇🥇 **La lectura de venta, y va contra la intuición de tamaño de mercado:** la plataforma con
mejor postura de embarque **no es la más grande, es la que tiene FABRICANTE** — Open edX es la
única cuyas dos capas salen del mismo dueño (`blend-ed`) y la única sin una sola fila atada.
**ILIAS, que es la que más capa tiene, es también la que contiene la atadura más dura del
plano** (`Arudchayan/adam-mcp` compara `origin` y descarta cualquier otro *host*).

🔴 **Y el aviso que un encargo necesita oír antes de firmar:** `8` de las `23` capas arrancan
con un campus concreto si falta la variable. **Eso no es un defecto del repositorio —es su
defecto declarado— pero sí es un riesgo de despliegue**, y en `Arudchayan` y `pius-code` ni
siquiera hay variable que olvidar. **La comprobación cuesta una línea y está en `P662`.**

🟡 **Sin pieza nueva de plataforma en este pase, declarado y no rellenado.** No se censó
ninguna plataforma que esta KB no tuviera ya (`12` medidas desde `p1083`); este pase re-leyó
la capa EXTERNA, no el núcleo. **Chamilo, Claroline y RosarioSIS siguen en `0` capa de
agentes desde `p1083`, y ese cero no se re-midió hoy** (`G1089-2`).

## Pase 52 (`p1090`) — los dos LMS propietarios que este fichero nombra y nunca había medido

🔵 **Este fichero habla de plataformas que un estudio puede personalizar, y por eso los LMS
propietarios han estado bien ausentes de la tabla: Moodle, Open edX, Sakai, ILIAS, OpenOLAT y
Chamilo se pueden desplegar; D2L Brightspace y Blackboard Learn NO.** Lo que `p1090` añade no
es una fila de plataforma sino **el mapa de lo que se puede construir ENCIMA de ellos sin
licencia del fabricante**, que hasta hoy esta KB tenía en blanco.

🔴 **La diferencia es comercial y conviene decirla sin rodeos.** Sobre Moodle u Open edX un
estudio controla el despliegue y puede relicenciar lo que escribe encima dentro de lo que
permita el copyleft del anfitrión. **Sobre Brightspace y Blackboard el cliente NO controla la
instancia**: la capa sólo puede hablar por la web de sesión del usuario o por la API que el
fabricante conceda. Las ocho capas medidas este pase **sin excepción** entran por la primera
vía (sesión del navegador + *scraping* o SSO), no por API oficial.

| plataforma | gobierno | se puede desplegar | capa abierta medida en `p1090` | licencia de esa capa |
|---|---|---|---|---|
| D2L Brightspace | propietaria (D2L) | 🔴 no | `NorthProt-Inc/brightspace-mcp` (genérica), `viftode4/my-tudelft-mcp`, `LiamVDB1/ufora-ai`, `MattModeCode/avenue-sync` | **MIT** las cuatro |
| Blackboard Learn / Ultra | propietaria (Anthology) | 🔴 no | `jsyzlbw/bbwatch`, `Suiseiseki-2016/PKU-All-in-One` | **MIT** las dos |
| Blackboard Ultra | propietaria (Anthology) | 🔴 no | `voftec/blackboard-mcp` | 🔴 **«Voftec License 1.0», NO comercial — inservible para un encargo** |

🟢 **Para un encargo esto se traduce en una regla corta:** si el cliente trae Brightspace,
**`NorthProt-Inc/brightspace-mcp` es el punto de partida** porque exige el *host* del cliente y
se niega a arrancar sin él (`config.py:14-19`); las otras tres son **lecturas**, no
dependencias, porque cada una cablea su campus. Si el cliente trae Blackboard, hay **dos
lecturas MIT y ninguna pieza genérica** — la cadena SSO está leída entera en
`Suiseiseki-2016/PKU-All-in-One` y es el mejor punto de copia.

⚠️ **Y una advertencia de intake que este fichero ya ha pagado tres veces con licencias
aplanadas:** `voftec/blackboard-mcp` **aparece como `NOASSERTION` en GitHub, no como
propietaria.** Quien lo filtre por el campo de licencia de la API lo verá como «sin
determinar» y puede embarcarlo. **Sólo abrir el fichero lo distingue**, que es lo que manda
`62-L4` de `technology` y lo que `P58` exige en su puerta de entrada.

## Pase 53 (`p1091`, 2026-12-20) — Canvas entra en este fichero con cifra propia, y el eje de federación reordena qué plataforma deja embarcar

Los pases 49–52 contaron la capa externa **por plataforma** y **por despliegues servidos**. Este
pase añade el estrato que faltaba por medir con operador declarado —**Canvas LMS**— y corrige el
criterio de orden: lo que decide la embarcabilidad no es a cuántos despliegues llega una capa,
sino **sobre qué eje federa**.

| plataforma | licencia de la plataforma | capa externa medida este pase | contaminación del censo | lo embarcable |
|---|---|---|---|---|
| **Canvas** (Instructure) | AGPL-3.0 (edición abierta) | **15** filas reales de **1.664** resultados | **85 %** | `zs-andy/lms-cli` (MIT) y `vishalsachdev/canvas-mcp` (MIT, 352★) |
| **Moodle** | GPL-3.0 | `387` resultados, no desglosados este pase | no medida | `smlfg/ilias-cli` cubre Moodle **y** ILIAS |
| **ILIAS** | GPL-3.0 | `smlfg/ilias-cli` (MIT) | — | 🟢 perfiles de instancia en `config.toml` |
| **Blackboard** | propietaria | `117` resultados (`p1090`: 85 % homógrafo) | 85 % | `zs-andy/lms-cli` la cubre también |
| **Brightspace** (D2L) | propietaria | `57` resultados (`p1090`) | — | `NorthProt-Inc/brightspace-mcp` |

🥇 **El hallazgo que cambia la recomendación de plataforma:** la única capa externa que cubre
**tres plataformas a la vez** (`zs-andy/lms-cli`: Canvas, Blackboard, Moodle) es también la única
con **cero literales de *host* reales** — y lo consigue **descubriendo** por la API pública del
producto en vez de enumerar instituciones. 📌 **Para un encargo multi-plataforma eso es más
valioso que cualquier recuento de estrellas: el cliente pone su despliegue y no hereda el de
nadie.**

🔴 **La cara fea del estrato Canvas, dicha con número:** **`6` de `15`** filas **no declaran
licencia** —dos confirmadas por clon, no por API— así que la mayor concentración de agentes
Canvas que existe hoy es, en su mayoría reutilizable, **más pequeña de lo que el censo aparenta**.

🔵 **Nota de plataforma propietaria, para no inflar:** Canvas tiene edición abierta (AGPL-3.0),
pero autoalojarla es operacionalmente mucho más caro que Moodle; **las 15 filas de arriba hablan
con la API de Canvas alojado, no con una instalación propia.** Blackboard y Brightspace siguen
siendo propietarias y sus capas externas sólo pueden hablar por API.

## Pase 54 (`p1092`, 2026-12-20) — La plataforma más grande del censo nuevo es la que NO se puede vender, y el hueco de SIS bajo licencia permisiva sigue abierto

### Plataformas verticales nuevas, con la licencia leída de los bytes

| plataforma | licencia (BYTES del clon) | qué es | disposición comercial para un encargo de Globant |
|---|---|---|---|
| [`Ubanillx/NovaCloudEdu`](https://github.com/Ubanillx/NovaCloudEdu) | 🔴 **CC BY-NC-SA 4.0** (1.323 B) | Plataforma AI+SaaS de educación completa: gestión de cursos y clases, lector de libros electrónicos, seguimiento de progreso, multi-dispositivo. **5.566 ficheros**, con `backend`, `web`, `app`, `docker`, `rtc-service`, `ppt-service`. | 🔴 **EXCLUIDA.** `NonCommercial` ⇒ un encargo de cliente es uso comercial por la definición de la propia licencia. `ShareAlike` obligaría a publicar el derivado en los mismos términos. **Y es, además, una licencia de OBRA aplicada a SOFTWARE: sin concesión de patentes y sin términos de distribución de fuente.** |
| [`hhh123014/tianji`](https://github.com/hhh123014/tianji) | ✅ MIT (1.066 B) | Sistema de educación en línea en microservicios (Spring Cloud Alibaba) con centro de agentes, enrutado de intención por LangGraph y orquestación multiagente. **1.087 ficheros.** | ✅ **Utilizable y personalizable.** Es la alternativa permisiva al anterior y el armazón de plataforma más completo que esta KB ha medido con licencia MIT. |
| [`zlj317/enterprise-agent-platform`](https://github.com/zlj317/enterprise-agent-platform) | 🔴 ninguna declarada (API) | Plataforma multiinquilino de agentes para **formación profesional y simulación ferroviaria**: ayudante de prácticas, diagnóstico de averías y evaluación, montados por configuración. | 🔴 sin licencia ⇒ no reutilizable. **Se ficha por el NICHO, no por el código**: es el único caso de FP/simulación industrial que esta KB ha visto, y el nicho sí es vendible. |

### El hueco que este pase NO cerró, y se dice en vez de rellenarlo

🔴 **La pata de prosa `open source platform education LMS SIS MIT Apache self-hosted` devolvió
CERO SIS bajo licencia permisiva, por 48.º pase consecutivo.** Lo que devolvió, y su licencia real:
**Sakai** (Apache-2.0, Apereo — el único que cumple el requisito Apache), **Open edX** (AGPLv3,
origen MIT/Harvard, hoy Axim Collaborative — origen MIT, licencia NO), **Moodle** (GPLv3),
**Canvas LMS** (AGPLv3 el núcleo, comercial el alojado), **OpenEduCat** (LGPLv3, el único que junta
LMS **y** SIS en una pieza autoalojable), **Chamilo** (GPLv3), **ILIAS** (GPLv3).
📌 **Para LMS + SIS combinados bajo MIT o Apache no hay candidato, y es un hueco REAL del ecosistema,
no de este censo**: el estrato está cubierto por copyleft fuerte. **Sakai es el único punto de
partida Apache-2.0, y sigue siendo la recomendación cuando el encargo exige licencia permisiva en
el LMS.** Buena parte de los resultados de esa pata fueron páginas de marketing de un solo
proveedor (`openeducat.org` en siete idiomas), lo que se declara para que no se lea como censo.

## Pase 55 (`p1093`, 2026-12-20) — Moodle es la plataforma de Hispanoamérica, medido y no supuesto; y la BNCC es una plataforma aunque no lo parezca

Este fichero lleva 54 pases nombrando Moodle como el LMS de referencia. **Este es el primer pase
que lo mide sobre el sustrato de una región concreta** en vez de heredarlo del mercado global.

### Moodle, contado sobre el censo LATAM

De las **ocho** piezas hispanoamericanas de puente a plataforma que devolvió el censo en español,
**cinco puentean Moodle** (UNALM · Perú, Aula USM · Chile, UCSP · Perú, Tu Aula Virtual UNAM ·
México, FCEFyN-UNC · Argentina) y **tres un SIS propio** (MIeL de la UNLaM, SIA de la Universidad
Nacional de Colombia, el portal de la CESMAG). ⇒ 🟢 **Moodle no es «una opción» en Hispanoamérica:
es la plataforma sobre la que la comunidad está escribiendo sus conectores de IA, y lo está
haciendo por MCP, no por LTI.**

📌 **Consecuencia para un encargo:** la pregunta de descubrimiento en Hispanoamérica no es «¿qué
LMS usan?» sino **«¿qué versión de Moodle y con qué servicios web habilitados?»**, porque la mitad
del trabajo de integración ya está escrita y es MIT — sólo que apuntando al campus de otro.

### La BNCC: una plataforma que no tiene servidor

**La Base Nacional Comum Curricular de Brasil funciona, para efectos de ingeniería, como una
plataforma vertical**: hay un dato canónico, hay APIs y paquetes que lo sirven, hay un banco de
pruebas de calidad sobre él, y hay productos construidos encima. Lo que no hay es un servidor que
administrar. Entra en este fichero por la misma razón que entra Odoo: **es un sistema que el
cliente ya «tiene» y sobre el que se puede poner IA.**

| capa | pieza | licencia | papel |
|---|---|---|---|
| dato canónico | [`bncc-dev/bncc-dados`](https://github.com/bncc-dev/bncc-dados) | MIT | 1.721 aprendizajes, JSON/SQLite/CSV |
| acceso | [`eumakerdev/bncc_api`](https://github.com/eumakerdev/bncc_api) · [`bncc-dev/bncc-pacotes`](https://github.com/bncc-dev/bncc-pacotes) | — / NOASSERTION | REST y npm/PyPI + MCP |
| control de calidad | [`bncc-dev/bncc-benchmark`](https://github.com/bncc-dev/bncc-benchmark) | NOASSERTION | 15.300 respuestas de 17 modelos sobre alucinación BNCC |
| producto | [`Juinuuuuw/OpenBNCC`](https://github.com/Juinuuuuw/OpenBNCC) | **MIT (bytes)** | consulta local sobre SQLite, sin *host* |

🔴 **Dos de las cuatro capas salen `NOASSERTION`.** `62-L4` (`technology`) dijo que `NOASSERTION`
es señal de «ábrelo» y `p1092` encontró **CC BY-NC-SA** detrás de una. **Esta KB ya tiene la forma
correcta desde `p939`: `NOASSERTION` es un PUNTERO, no una licencia, y no tiene signo.** Para un
encargo brasileño **hay que abrir esos dos ficheros antes de prometer nada**, y este pase **no los
abrió**: `G1093-3`.

### La plataforma danesa que entró por la puerta de atrás

[`Casperjuel/aula-mcp`](https://github.com/Casperjuel/aula-mcp) (94 ★, MIT) puentea **`Aula`, la
plataforma escolar NACIONAL de Dinamarca** (autenticación MitID). Es **EMEA**. Aparece aquí porque
es el único caso del censo de un conector de IA a un LMS **de país entero** en vez de **de campus**,
y por tanto el único con una pregunta de federación a escala nacional. **Para EMEA es una
referencia de arquitectura; para LATAM es el contraejemplo útil: así se ve un sustrato cuando la
plataforma es nacional y no por universidad.**

## Pase 56 (`p1094`, 2026-12-20) — SIAKAD es una categoría de plataforma, no un producto; y la licencia que no se ve por API

Este fichero existe para nombrar **sistemas reales que se pueden personalizar con IA
encima** —Moodle, Open edX, OpenEduCat— y lleva dos pases declarando abierto el hueco
de **SIS bajo licencia permisiva**. El censo indonesio de este pase lo llena.

### SIAKAD — la categoría que faltaba

**`siakad`** (*Sistem Informasi Akademik*) no es un producto: es **la categoría
indonesia de SIS**, con 4.698 repositorios y una docena de implementaciones con
tracción real. A diferencia de Moodle o de Open edX **no hay un proyecto canónico**:
hay un patrón de aplicación —Laravel o CodeIgniter, PostgreSQL o MySQL, matrícula +
horarios + asistencia + notas + boletines— reimplementado una y otra vez por centro.

| plataforma | licencia (bytes del clon) | ★ | pila | ¿personalizable con IA encima? |
|---|---|---|---|---|
| [`adhiariyadi/Sistem-Informasi-Akademik-Sekolah-Laravel`](https://github.com/adhiariyadi/Sistem-Informasi-Akademik-Sekolah-Laravel) | **MIT** (1.069 B) | 529 | PHP / Laravel | sí — **MIT, la más permisiva del estrato** |
| [`ryandaaa/siakad`](https://github.com/ryandaaa/siakad) | **MIT** (1.063 B) | 138 | Laravel 12 + Tailwind + Alpine | sí — la pila más moderna |
| [`nitinegoro/siakad-terpadu`](https://github.com/nitinegoro/siakad-terpadu) | **Apache-2.0** (11.358 B) | 36 | PHP | sí — **única Apache-2.0 del estrato** |
| [`lacsapadnan/Sistem-Informasi-Sekolah`](https://github.com/lacsapadnan/Sistem-Informasi-Sekolah) | **MIT** (1.069 B) | 60 | Laravel | sí |
| [`gludugbanyu/cbt-eschool`](https://github.com/gludugbanyu/cbt-eschool) | **MIT** (1.063 B) | 33 | PHP 8 / MySQL | sí — evaluación (CBT/AKM) |
| [`ikhsan3adi/absensi-sekolah-qr-code`](https://github.com/ikhsan3adi/absensi-sekolah-qr-code) | **GPL-3.0** (35.149 B) | 504 | web multi-rol | 🔵 copyleft: sólo si el derivado se publica |
| [`MuaraAI/Mira`](https://github.com/MuaraAI/Mira) | **AGPL-3.0** (34.524 B) | 12 | PWA + REST + **MCP** | 🔴 AGPL: **no embarcable en producto cerrado** |
| [`sira313/rapkumer`](https://github.com/sira313/rapkumer) | 🔴 **a medida, NO COMERCIAL** (3.140 B) | 19 | SvelteKit | ⛔ **NO. Prohíbe cobrar por instalación o soporte** |

### 🔴 La plataforma que parece disponible y no lo está

[`sira313/rapkumer`](https://github.com/sira313/rapkumer) aparece en GitHub como
`NOASSERTION`. Su fichero de licencia es una **licencia a medida escrita en
indonesio** cuya §3 (`LARANGAN PENGGUNAAN KOMERSIAL`) prohíbe el uso comercial en
cualquier forma — **incluida explícitamente la de ofrecer servicios de instalación,
configuración o soporte teniéndola como producto principal**, que es literalmente el
modelo de negocio de una consultora.

📌 **Es la primera entrada de este fichero que hay que marcar como PROHIBIDA en vez de
como restrictiva**, y la ficha de GitHub no lo dice. Clase nueva:
**`NON_COMMERCIAL_BESPOKE`**.

### La capa estatal: Dapodik y PDDIKTI

Lo que no tiene equivalente en ninguna otra región catalogada por esta KB: **dos
sistemas de Estado con los que todo centro indonesio está obligado a hablar, y SDK
abiertos para hacerlo** — `dapodix/dapodik` (MIT, Python, en PyPI) para **Dapodik**
(censo nacional de centros) y `virbo/yii2-wsfeeder` (GPL-3.0) para **PDDIKTI Feeder**
(reporte obligatorio de universidades).

⇒ **Una plataforma SIAKAD + el SDK de Dapodik + una capa de IA encima es, hoy, un
producto completo que nadie ha empaquetado.** Es el hueco mejor delimitado de este
fichero: la obligación legal existe, la integración abierta existe y **la capa
agentica está vacía**.

### Lo que NO se afirma

🔴 Ninguna de estas plataformas se **ejecutó** (`56-P12`, 18.º pase: límite del
entorno). Lo verificado es **licencia por bytes del clon, existencia por clon y pila
por lectura de ficheros**. Leer no es ejecutar y la diferencia se dice.
🔴 El **eje de federación no es aplicable** a cinco de ellas por tamaño: ver `56-L2`.

## Pase 57 (`p1095`, 2026-12-20) — Pronote es una plataforma CERRADA, y por eso el estrato francés es de clientes; más la clase de plataforma que el eje de federación nunca supo nombrar

🔴 **El hallazgo de plataforma del pase no es un producto nuevo: es una CLASE que faltaba.** Esta KB lleva 57 pases clasificando software por «¿apunta a un campus o es portable?». Medido este pase, esa pregunta tiene **cuatro** respuestas, no dos, y dos de ellas son clases de PLATAFORMA distintas:

| clase | qué es el *host* | ejemplo medido | ¿se re-apunta por cliente? | qué vende Globant |
|---|---|---|---|---|
| **`CAMPUS_WIRED`** | una institución concreta | `aula.lamolina.edu.pe` (UNALM, Perú) | **sí, siempre** | **portación** — trabajo facturable |
| **`NATIONAL_ENDPOINT`** | un servicio del Estado, idéntico para todo el país | `basenacionalcomum.mec.gov.br` (MEC, Brasil) · `data.education.gouv.fr` (Francia) | **NO** | **adopción + capa encima**; el dato es público y estable |
| **`AUTHOR_API`** | el servicio que publica el propio autor | `api.enem.dev` · `api-territoire.fr` | **NO — se SUSTITUYE** | **re-implementación del backend** |
| **`VENDOR_TOOLING`** | cadena de herramientas o proveedor de modelo | `astral.sh` · `generativelanguage.googleapis.com` | **NO — no se toca** | nada: no es un eje de portabilidad |

📌 **`NATIONAL_ENDPOINT` es la clase comercialmente decisiva y esta KB no la tenía.** Un repositorio cableado al MEC brasileño o al portal de datos del Ministerio francés **no es un problema de portabilidad: es una ventaja**, porque el endpoint es público, estatal y el mismo para cualquier cliente de esa jurisdicción. El eje de `p1091`–`p1094` lo contaba como `INSTITUTION`, es decir, **exactamente igual que un campus que sí hay que re-apuntar.**

### Plataformas francesas — y la frontera de licencia dibujada

| plataforma | licencia | modelo | qué significa para un encargo |
|---|---|---|---|
| **Pronote** (Index-Éducation) | 🔴 **propietaria** | producto cerrado, dominante en los centros franceses | **no se puede construir SOBRE ella**: todo el código abierto del estrato son clientes de su API, que el proveedor puede cortar |
| [`xFufly/fossnote`](https://github.com/xFufly/fossnote) | 🔴 **AGPL-3.0** (34.651 B por bytes) | **sustituto** libre y auto-alojable de Pronote | el único que ataca la plataforma en vez de consultarla; **AGPL ⇒ no embarcable en producto cerrado de cliente** |
| **ENT regionales** (`monlycee.net`, Île-de-France) | variable por región | portal público por región educativa | 🔵 **`psn.monlycee.net` es el único *host* de campus real medido en el estrato**, vía [`thomasgreissler/pronote-mcp`](https://github.com/thomasgreissler/pronote-mcp) — que **no tiene fichero de licencia** |
| **Parcoursup** (Ministerio) | plataforma estatal; el clon [`Naereen/ParcourSup.py`](https://github.com/Naereen/ParcourSup.py) es **MIT** (1.169 B) | admisión universitaria nacional | `NATIONAL_ENDPOINT`: un solo integrador sirve a todos los centros |
| **`data.education.gouv.fr`** | datos abiertos del Ministerio | centros, índice IPS, Parcoursup | 🥇 **la base más limpia para un encargo francés**: pública, estatal, sin re-apuntar; la explota [`Hug0x0/mcp-french-school-map`](https://github.com/Hug0x0/mcp-french-school-map) (**MIT**, 1.063 B, empujado 2026-12-18) |

🔴 **Y el hueco de SIS permisivo que `p1094` cerró con Indonesia NO se cierra en Francia:** el único sustituto de plataforma del estrato (`fossnote`) es **AGPL-3.0**. ⇒ **Para un cliente francés que quiera producto cerrado, el estrato abierto francés no ofrece núcleo de plataforma embarcable: ofrece clientes de API.**

## Pase 58 (`p1096`, 2026-12-20) — Madrasati y Massar son plataformas ESTATALES cerradas, y por eso el estrato árabe es de extensiones, no de productos

`p1095` encontró que Pronote es una plataforma **cerrada** y que por eso el estrato francés era de
*clientes*. **El canal árabe repite la forma y la agrava: aquí el dueño de la plataforma no es un
proveedor privado, es un ministerio.**

| plataforma | país | qué es | ¿código abierto? | lo que se puede construir encima |
|---|---|---|---|---|
| **Madrasati** (منصة مدرستي) | Arabia Saudí | LMS nacional de educación general del Ministerio de Educación | 🔴 **NO** — plataforma estatal cerrada | extensiones de navegador y automatizaciones del lado del usuario: [`iYsood/madrasati-timetable-extension`](https://github.com/iYsood/madrasati-timetable-extension) (**MIT por bytes**) |
| **Massar / Moutamadris** (مسار) | Marruecos | SIS nacional (matrícula, notas, boletines) del Ministerio de Educación | 🔴 **NO** — plataforma estatal cerrada | clientes y generadores: [`Ayman0x03/massar-py`](https://github.com/Ayman0x03/massar-py) (**GPL-2.0 por bytes**), [`AbderrahmanL/mTT`](https://github.com/AbderrahmanL/mTT) (**Apache-2.0 por bytes**) |
| **Alef Education** | EAU | plataforma de aprendizaje adaptativo de K-12, contratada por el ministerio | 🔴 **NO** — producto comercial | 🔴 **nada**: el *token* `alef education` devuelve **12** repos y **ninguno es la plataforma** — son pruebas técnicas de selección de personal |
| **Egyptian Knowledge Bank (EKB)** | Egipto | banco nacional de contenidos educativos | 🔴 **NO** | 🔴 **nada medible: el *token* devuelve CERO repositorios** |

🔴 **La asimetría con el estrato indonesio de `p1094` es el hallazgo de plataforma de este pase.**
SIAKAD es una **categoría** de producto —muchas universidades, muchas implementaciones, y por eso
`siakad` devolvió **4.698** repositorios con software real reutilizable—. **Madrasati y Massar son
INSTANCIAS ÚNICAS operadas por un ministerio**: hay un solo Madrasati y un solo Massar, así que no
puede existir un ecosistema de implementaciones, sólo uno de **extensiones sobre la instancia
oficial**. ⇒ 📌 **`58-L6`: el tamaño del ecosistema reutilizable de una plataforma educativa no lo
fija su número de usuarios sino su número de INSTANCIAS — y una plataforma nacional estatal tiene
exactamente una.** Arabia Saudí tiene más alumnos en Madrasati que Indonesia universidades con
SIAKAD, y aun así su estante reutilizable es de **1 fila** contra **896 *slugs* nuevos**.

🔵 **Lo que esto significa para un encargo del Golfo o del Magreb, dicho sin adornos:** no hay
plataforma que *forkear*. La vía es **(a)** integrarse contra la instancia oficial del ministerio
—y eso es una conversación con el ministerio, no una decisión técnica—, o **(b)** desplegar una
plataforma de las que esta KB ya tiene catalogadas (**Moodle** GPL-3.0, **OpenEduCat/Odoo**
LGPL-3.0 con ruta a derivado cerrado, **Kolibri** MIT, **Artemis** MIT) y **localizarla al árabe**,
que es trabajo de RTL, calendario hijri y nomenclatura ministerial. **Ninguna de las dos es
«adoptar un repo».**

🔵 **Y una pieza nueva que sí es de plataforma, aunque pequeña:**
[`mair-community/madrasa`](https://github.com/mair-community/madrasa) — **MIT por bytes (1.082 B,
`925d16209de5`)**, titular **«Moroccans in AI Research»**, *push* 2026-11-30. No es un LMS: es un
**catálogo curado de programas e investigación en IA educativa**, y es el único artefacto del
censo cuyo titular es **una comunidad regional identificable** en vez de una persona suelta. **Para
una alianza de entrada en el Magreb, un titular colectivo vale más que diez repos de 0★.**

## Pase 59 (`p1097`, 2026-12-20) — India invierte el patrón árabe: la plataforma estatal SÍ es de código abierto, y lo cerrado es el dato

`p1096` midió que Madrasati y Massar son plataformas **estatales cerradas**, y por eso el estrato
árabe resultó ser de extensiones y no de productos. **India es el caso contrario y conviene
nombrarlo, porque cambia la forma del encargo.**

| plataforma | qué es | código | licencia verificada | cómo se le pone IA encima |
|---|---|---|---|---|
| **DIKSHA / Sunbird** | repositorio nacional de contenido escolar (NCTE/NDEAR) | **ABIERTO** — `Sunbird-Lern/sunbird-lms-service` (865 ficheros) | **MIT**, leída del fichero servido | es un LMS entero: se extiende con servicios propios, no se raspa |
| **Sunbird (documentación y specs)** | la pila sobre la que DIKSHA está construida | `project-sunbird/project-sunbird.github.io`, `project-sunbird/sunbird-commons`, `VC-Specs/vc-specs` | **MIT** (las tres) | `vc-specs` da credenciales verificables: base para titulación |
| **SWAYAM / NPTEL** | MOOC nacional (educación superior) | 🔴 **CERRADO** | — | el ecosistema real son **repos de material de curso** y automatizadores (`Hackerbone/nptel-automate`) |
| **UDISE+** | censo escolar nacional (~1,6 M de centros) | 🔴 **portal CERRADO** | — | el ecosistema son **raspadores y extractores** (ver `repos/foundations.md`) |
| **ePathshala** | libros de texto digitales del NCERT | 🔴 **CERRADO** | — | 33 repos, **todos** clones de clase o proyectos de asignatura |

📌 **`59-L4` — el eje «estatal abierto / estatal cerrado» predice la FORMA del ecosistema, y es el
mismo eje que `p1096` midió en árabe con el signo invertido.** Donde la plataforma estatal es
abierta (DIKSHA/Sunbird, MIT) **no hay cúmulo de raspadores**: hay un LMS que se extiende. Donde
es cerrada (UDISE+, SWAYAM, ePathshala) **el ecosistema entero es de extracción**: raspadores,
descargadores, automatizadores de portal. ⇒ **Para un encargo, lo que decide la arquitectura no es
el país ni la lengua: es si el Estado publicó el código.**

🔴 **Y la asimetría que importa para vender: DIKSHA publica el CÓDIGO y no el DATO; UDISE+ publica
el DATO (en PDF, tras un portal) y no el código.** Por eso coexisten un LMS MIT con 865 ficheros
y nueve raspadores del censo escolar. **Ninguna de las dos mitades sirve sola.**

### La fila que se mide y se desacredita

`udisepluslogin/udise-plus` se describe como «**Official UDISE Plus Platform** — India's largest
education data management» y tiene **1★**. 🔴 **No se acredita como plataforma oficial y se dice
por qué: el nombre de usuario es `udisepluslogin`, el repositorio no tiene código de plataforma y
el portal oficial de UDISE+ no se publica en GitHub.** Clasificada `ESCUELA_UNICA` (educativa, NO
reutilizable) en la puerta de este pase. **Una autodescripción no es una credencial.**

## Pase 60 (`p1098`, 2026-12-20) — Alemania NO tiene una plataforma: tiene DIECISÉIS, una por Land, todas cerradas salvo la de Renania del Norte-Westfalia — y por eso el estrato es de clientes

`p1095` midió Francia y encontró **una** plataforma cerrada (Pronote) con un ecosistema de clientes
no oficiales. `p1096` midió el mundo árabe y encontró plataformas **estatales** cerradas
(Madrasati, Massar) con un estrato de extensiones. `p1097` midió India y encontró lo contrario: la
plataforma estatal **abierta** y el **dato** cerrado. **Alemania es el cuarto caso y es el de
Francia multiplicado por la estructura federal: la competencia educativa es de los *Länder*, así
que no hay una plataforma nacional sino una por Estado federado.**

### Las plataformas del estrato alemán, y quién las controla

| plataforma | ámbito | ¿abierta? | ecosistema medido en este pase |
|---|---|---|---|
| **WebUntis** (Untis GmbH, Austria) | horarios y sustituciones, DE/AT/CH | 🔴 **CERRADA, comercial** | **el mayor del estrato**: 30 clientes no oficiales, `214★` el mayor |
| **IServ** (IServ GmbH, Braunschweig) | servidor escolar completo | 🔴 **CERRADA, comercial** | 13 clientes no oficiales, varios declarados *«unofficial»* |
| **LOGINEO NRW** | LMS estatal de Renania del Norte-Westfalia | 🔴 **CERRADA** (el LMS) | 6 conversores y clientes, todos `0★`, casi todos GPL-3.0 |
| **mebis** / **ByCS** | plataforma estatal de Baviera | 🔴 **CERRADA** | 6 clientes; *token* contaminado por el **MEB turco** |
| **LernSax** (WebWeaver / DigiOnline) | plataforma estatal de Sajonia | 🔴 **CERRADA** | 10 clientes, el mayor `14★` MIT |
| **Schulportal Hessen** (LANIS) | portal estatal de Hesse | 🔴 **CERRADA** | `lanis-mobile/lanis`, **98★ GPL-3.0**, escrita por alumnos |
| 🥇 **SVWS-NRW** | **interfaz de administración escolar** de Renania del Norte-Westfalia | 🟢 **ABIERTA, BSD-3-Clause** | `SVWS-NRW/SVWS-SchuelerOnline2.0`, titular `Schulverwaltung NRW` |

📌 **`60-L6` — LA FEDERACIÓN NO MULTIPLICA EL ECOSISTEMA, LO FRAGMENTA.** Seis plataformas
estatales distintas producen **seis estratos de clientes de `0★` a `14★`**, mientras que **una
sola plataforma comercial pan-germánica (WebUntis) produce un estrato de `214★`**. ⇒ **El tamaño
del ecosistema de clientes no lo fija que la plataforma sea cerrada —todas lo son— sino CUÁNTOS
CLIENTES COMPARTEN LA MISMA API.** Extiende el eje de federación de `p1091`–`p1094` del lado del
*host* al lado del PRODUCTO.

### Lo que esto significa para un encargo, dicho sin adornos

🟢 **Construible hoy, sin pedir permiso:** la capa de **conector**. `SchoolUtils/WebUntis` (MIT),
`Leo-Aqua/IServAPI` (MIT), `okok7711/lernsax` (MIT), `IsAvaible/dart-webuntis` (BSD-3-Clause),
`MoFa-Development/plan-b` (Apache-2.0) y, en la capa de plataforma, **sólo `SVWS-NRW`
(BSD-3-Clause)**.

🔴 **NO construible sin decisión jurídica:** toda la capa de plataforma de verdad. Moodle
**GPL-3.0**, Open edX **AGPL-3.0**, Canvas **AGPL-3.0**, Chamilo **GPL-3.0**, Odoo y OpenEduCat
**LGPL-3.0** — **las seis leídas POR BYTES en este pase, no por la columna de la API**. ⚠️ **Y
una advertencia concreta: las páginas de producto de OpenEduCat describen la edición comunitaria
como «Open Source, 100 % free» y su propio glosario presenta Odoo como «marco de código abierto»
SIN nombrar licencia; la búsqueda web de este pase no devolvió NI UNA fuente que confirmara
MIT o Apache para ninguna de las dos. El fichero dice LGPL-3.0 en ambos casos.**

🔵 **Por abrir antes de decidir:** `python-webuntis/python-webuntis` (**83★**) sale `NOASSERTION`.
**`62-L4` de `technology` lo dejó escrito: `NOASSERTION` no es señal de riesgo, es señal de
«ábrelo» —allí una colección `NOASSERTION` resultó ser CC0-1.0, la concesión más permisiva que
existe—, y esta KB no tiene medida propia que lo contradiga.** Este pase no lo abrió y lo declara como laguna `G1098-5`.

## Pase 61 (`p1099`, 2026-12-20) — Los tres LMS de siempre se vuelven CLIENTES MCP, y Polonia enseña que el diario electrónico es una categoría de plataforma por derecho propio

### 1. La capa MCP ya no la ponen sólo terceros: la ponen las plataformas

Lo medido en pases anteriores era que **MCP expone el LMS a tu agente igual que LTI mete tu
herramienta en el LMS** (`compose/patterns.md` P11), con servidores MCP **de comunidad**. Lo que
reportan las fuentes de este pase es un cambio de autor: **las plataformas se están volviendo
clientes MCP ellas mismas.**

| plataforma | licencia del núcleo | lo reportado (TERCERO, sin verificar desde esta sesión) |
|---|---|---|
| **Open edX** | **AGPL-3.0** | *AI Extensions Framework* con integración MCP, con **Open edX actuando de CLIENTE MCP**; la *release* **Ulmo** obtiene la certificación **LTI Advantage Complete**; un MCP de comunidad anunciado el **2026-09-24** (Blend-ed + comunidad) |
| **Canvas (Instructure)** | **AGPL-3.0** (núcleo abierto) | *IgniteAI Agent* en Canvas Next, con migración gradual de parte de su infraestructura a **MCP** (cambio publicado el **2026-08-17**) |
| **Moodle** | **GPL-3.0** | Subsistema de IA **en el núcleo** como base de integración; **Gemini y Assignments LTI de Google llegan a Moodle el 2026-05-11**. 🔴 **Ningún MCP propio de Moodle aparece en las fuentes de este pase** — los siete servidores MCP de Moodle que esta KB ya tiene censados siguen siendo **de comunidad** |

🔴 **Fuentes en conflicto, y se declara:** una de ellas sostiene que Open edX tenía **cero**
implementaciones MCP, lo que contradice el anuncio de septiembre de 2026 de la propia comunidad
Open edX. **Se cita el conflicto y no se resuelve: ninguna de las dos se ha verificado desde esta
sesión** (`G1099-5`). Lo único verificado por bytes aquí es que el núcleo de Canvas y el de
Open edX son **AGPL-3.0**, y eso no ha cambiado.

📌 **La consecuencia de licencia NO cambia y conviene repetirla:** que la plataforma hable MCP
**no** te libera del copyleft si tocas la plataforma. Integra **por MCP o por LTI 1.3** y tu
herramienta sigue siendo obra separada; **bifurca** Moodle/Open edX/Canvas y no.

### 2. 🆕 El diario electrónico (*e-register*) es una categoría de plataforma, y esta KB no la tenía

El censo polaco de este pase obliga a abrir una categoría que llevaba cuatro pases apareciendo
disfrazada de «capa de clientes». **Alemania (WebUntis, IServ, LernSax, mebis), Polonia (Librus
Synergia, VULCAN UONET+, Mobidziennik) y Francia (Pronote) tienen todos lo mismo: un producto
CERRADO de registro escolar con una capa de clientes no oficiales encima.** No es un LMS: no sirve
contenido. Es el **sistema de registro** — notas, asistencia, mensajería, horario.

| país | producto dominante | ¿abierto? | capa de clientes medida |
|---|---|---|---|
| Polonia | **Librus Synergia** | 🔴 cerrado | **86** filas (`54,4 %` del estrato educativo) |
| Polonia | **VULCAN UONET+** | 🔴 cerrado | **68** filas (`43,0 %`) |
| Alemania | **WebUntis / IServ** | 🔴 cerrados | **64** de las **119** filas de clase A (`p1098`) |
| Francia | **Pronote** | 🔴 cerrado | 3 filas en el *snapshot* de las 17 (`p1095`) |
| Renania del N.-Westfalia | **SVWS-NRW** | 🟢 **BSD-3-Clause** | la ÚNICA plataforma permisiva de la capa, y la publica un Estado |

⇒ 📌 **`61-L10`: en el tramo del diario electrónico no hay nada que «personalizar con IA encima»
como se hace con Odoo o Moodle, porque el producto es cerrado en los cuatro países medidos. Lo que
hay es un INTERFAZ que la comunidad ya ha reconstruido** (API no oficial, SDK, cliente móvil,
integración Home Assistant y —desde este pase— **servidor MCP**). **Para un encargo, el punto de
entrada no es el producto: es esa capa, y su licencia.**

### 3. Lo que esto cambia en la recomendación de plataforma

- **Si el cliente quiere IA sobre el expediente del alumno** en PL/DE/FR: **no** se parte de la
  plataforma. Se parte de la capa de clientes permisiva —
  [`kapi2289/vulcan-api`](https://github.com/kapi2289/vulcan-api) (MIT, 81 ★),
  [`krzysztofbury/librus-mcp`](https://github.com/krzysztofbury/librus-mcp) (**MIT por bytes**),
  [`SchoolUtils/WebUntis`](https://github.com/SchoolUtils/WebUntis) (**MIT por bytes**, 214 ★) —
  y se asume que el contrato de API no es estable porque **no es oficial** (`G1099-6`).
- **Si el cliente quiere un LMS abierto**: no cambia nada de lo que esta KB ya dice. Moodle
  (GPL-3.0), Open edX (AGPL-3.0), Canvas (AGPL-3.0) para integrar; **Artemis (MIT)**,
  **Kolibri (MIT)**, **Oppia (Apache-2.0)**, **OpenOLAT (Apache-2.0)** y **Mentingo (MIT)** para
  derivar cerrado.
- **Si el cliente es un ministerio y quiere la plataforma en abierto**: el único precedente medido
  sigue siendo **SVWS-NRW en BSD-3-Clause**, y conviene citarlo porque es un Estado, no un
  proveedor.

## Pase 62 (`p1100`, 2026-12-20) — África tiene una capa de PLATAFORMA propia (no de clientes), y la frontera de reutilización no la marca la licencia sino la AUSENCIA de fichero

Los pases 57-61 dejaron una regla implícita: donde hay plataforma cerrada dominante (Pronote en
Francia, Madrasati/Massar en el mundo árabe, WebUntis/IServ en Alemania, Librus/VULCAN en Polonia)
el estrato abierto es de **clientes y extensiones**. **Oriente Medio y África rompe el patrón: no
hay plataforma dominante que orbitar, y lo que aparece son PLATAFORMAS COMPLETAS, escritas desde
cero contra el currículo nacional.**

| plataforma | qué es | licencia POR BYTES | personalizable con IA encima |
|---|---|---|---|
| [Moha-abshir/SMS](https://github.com/Moha-abshir/SMS) | Gestión escolar multi-rol para el **Competency-Based Curriculum keniano**; SMS por Africa's Talking | **MIT** | 🟢 **sí, y es el mejor punto de partida del bloque** |
| [SamuelEusabius/radicore](https://github.com/SamuelEusabius/radicore) (ElimuCore) | Django **multi-inquilino**: admisiones, internado, finanzas, M-Pesa, 40+ plantillas PDF | 🔴 **sin fichero** | 🔴 no, hasta que su autor publique uno |
| [infojktechcode/School-Management-System](https://github.com/infojktechcode/School-Management-System) | React + Express + Prisma, multi-inquilino, **CBC y 8-4-4**, 14 roles, pago de tasas M-Pesa | 🔴 **sin fichero** | 🔴 no |
| [mwangaza12/school-management-system](https://github.com/mwangaza12/school-management-system) | Laravel/Filament para secundaria keniana | 🔴 **sin fichero** | 🔴 no |
| [easamuel/sms](https://github.com/easamuel/sms) (ES-Schools) | PHP para infantil/primaria/secundaria de **Nigeria y África** | 🔴 **sin fichero** | 🔴 no |
| [Rwanda-AI-Network/SomaAI](https://github.com/Rwanda-AI-Network/SomaAI) | RAG sobre el **currículo ruandés** (FastAPI · Qdrant · PostgreSQL · Groq) | **Apache-2.0** | 🟢 **sí — ya ES la capa de IA, no hace falta ponerla** |
| [frappe/education](https://github.com/frappe/education) | Gestión escolar sobre Frappe/ERPNext, no regional | 🔴 **GPL-3.0** declarado en 19 B (ver `T341`) | ⚠️ sólo por proceso separado |

📌 **`62-L8` — la capa de IA africana ya existe y está por ENCIMA de la capa de plataforma, al
revés que en Europa.** En Alemania y Polonia lo abierto son clientes que leen una plataforma
cerrada **sin IA**; en Ruanda, `SomaAI` **nace siendo RAG sobre currículo** y la plataforma de
gestión es lo que falta. ⇒ **Para un encargo africano la pregunta no es «¿qué LMS adaptamos?» sino
«¿quién pone el sistema de registro bajo el asistente que ya funciona?».**

🔴 **Y la recomendación operativa, que es incómoda y hay que darla igual: de las cuatro plataformas
de gestión más completas del bloque, NINGUNA es reutilizable hoy.** Las cuatro están vivas, son
recientes (sep-dic 2026) y no tienen fichero de licencia. **Para una propuesta eso significa: o se
parte de `Moha-abshir/SMS` (MIT, menos completo), o se le escribe al autor de `ElimuCore`.** Lo
segundo cuesta un *issue* y esta sesión **no lo ha hecho** (ver `G1100-7`).

**Lo que NO cambia de los pases anteriores:** para integrar sigue valiendo Moodle (GPL-3.0),
Open edX (AGPL-3.0) y Canvas (AGPL-3.0); para derivar cerrado, Artemis (MIT), Kolibri (MIT),
Oppia (Apache-2.0), OpenOLAT (Apache-2.0) y Mentingo (MIT), **a los que este pase añade
`Moha-abshir/SMS` (MIT) y `SomaAI` (Apache-2.0)**. El único precedente de plataforma estatal
publicada en abierto sigue siendo **SVWS-NRW en BSD-3-Clause**.

## Pase 63 (`p1101`, 2026-12-20) — Norteamérica invierte el patrón africano: la plataforma estatal canadiense SÍ es abierta y la mexicana es un PDF

**Lo que un cliente de esta región ya está corriendo, medido y no supuesto:**

| Plataforma | Repo / sede | Licencia (POR BYTES) | Dónde manda | Personalizable con IA encima |
|---|---|---|---|---|
| **MyEducation BC** (el SIS provincial) | `github.com/bcgov/EDUC-STUDENT-ADMIN` · `EDUC-INSTITUTE-API` · `EDUC-SOAM-API` · `EDUC-EDX-API` | **Apache-2.0** (11.357/11.358 B) | Los 60 distritos públicos de Columbia Británica, K-12 | 🟢 **Sí, y es el mejor caso de la región:** Apache-2.0 concede patentes, permite derivado cerrado y el estado publica el API del intercambio de datos. Un agente se cuelga de `EDUC-EDX-API` sin tocar el núcleo |
| **SIGED** (el SIS federal mexicano) | `sigedqa.sep.gob.mx` — **sin repositorio** | 🔴 **CERRADO** | Todas las escuelas de México; la boleta y el certificado salen de aquí | 🔴 **No desde el código.** La vía es el dato publicado y la integración por la cara pública, no la extensión |
| **OpenEduCat** | `github.com/openeducat/openeducat_erp` | 🔴 **LGPL-3.0** (8.241 B · `528f84036800`) | ERP educativo sobre **Odoo**: admisión, asistencia, aula, biblioteca, examen | 🟡 **Con cuidado.** LGPL-3.0 es *copyleft* débil: un módulo Odoo que ENLAZA puede quedarse cerrado, pero un **fork del propio ERP** no. Su web anuncia localización mexicana con `CURP` y «exportación compatible con SIGED» — 🔴 **eso es una AFIRMACIÓN DE MARKETING: no está verificada contra el código y no se cita como capacidad** |

🔴 **Tres avisos de licencia que este pase paga en el triaje, y ninguno es inferido:**

1. **`openeducat_erp` dice `LGPL-3.0` y lo dice a su manera:** su `LICENSE` arranca con
   `For copyright information, please see the COPYRIGHT file.` y el cuerpo nombra
   `LESSER GENERAL PUBLIC LICENSE` · `Version 3`. **Leído por bytes, no por insignia.** Para un
   producto cerrado de Globant es el límite exacto: *módulos* sí, *fork* no.
2. **`BC-Policy-Framework-For-GitHub` es `CC-BY-4.0`.** No es plataforma y no es dependencia: es el
   **precedente de gobernanza** con el que un gobierno justifica publicar. Sirve en la conversación
   con un ministerio, no en el `package.json`.
3. 🥇 **La frontera `copyleft`/permisivo de esta KB se mantiene pero cambia de dueño.** Los cuatro
   hechos del `README` dicen «las plataformas son *copyleft*; la herramienta es permisiva» (Moodle
   GPL-3.0, Open edX y Canvas AGPL-3.0). **Columbia Británica es la EXCEPCIÓN MÁS GRANDE medida
   hasta ahora: una plataforma de registro escolar PROVINCIAL ENTERA bajo Apache-2.0.** ⇒ **Se
   añade al `README` como quinto hecho cuando algún pase lo edite: en Norteamérica la plataforma
   pública puede ser permisiva, y entonces el argumento de «integra por LTI para no contagiarte» no
   aplica — ahí se puede FORKEAR.**

🔵 **Recomendación de encargo, dicha sin adornos:** en una cuenta canadiense de K-12, el punto de
entrada es `EDUC-EDX-API` + `EDUC-INSTITUTE-API` (dato de institución y de intercambio, Apache-2.0,
*commits* de diciembre de 2026). En una cuenta mexicana **no hay punto de entrada por código**: hay
que entrar por el dato público y por la integración con el portal, y el presupuesto de «extender la
plataforma» sencillamente no existe.

## Pase 64 (`p1102`, 2026-12-20) — La plataforma que dice hablar mexicano no lo habla, y el LMS permisivo de ancla sigue sin existir por CUARTO pase

🔴 **`64-P9` ACERTADA y es el cuarto pase consecutivo que la confirma** (`p939`, `p941`, `p942`, éste). La pata vertical obligatoria —`open source platform education LMS SIS MIT Apache`, escrita para encontrar exactamente eso— **no nombró NINGÚN LMS de ancla bajo MIT o Apache-2.0**, y devolvió el mismo escalafón de siempre: **Open edX `AGPL-3.0`** (origen MIT/Harvard, hoy Axim Collaborative), **Canvas** núcleo `AGPL-3.0` con doble licencia comercial, **Moodle `GPL-3.0`**, **OpenEduCat `LGPL-3.0`** y **Sakai**, que una fuente de este pase vuelve a dar como «Apache 2.0».

🔴 **Y es la CUARTA vez que esta KB caza el aplanamiento de licencia en la misma celda: Sakai es `ECL-2.0`, no Apache-2.0** — la Educational Community License es Apache-2.0 **con una cláusula de patentes orientada a educación**, y la diferencia importa justo en la cláusula que un cliente institucional pregunta. 🔵 **El error vuelve a redondear hacia lo MÁS permisivo, que es la dirección comercialmente peligrosa, y vuelve a nacer del mismo sitio: la fuente lee «consorcio de Michigan, Indiana, MIT y Stanford» y escribe licencia.** **MIT ahí es una universidad, no una concesión.** Puerta de admisión: **`P58`**.

🥇🥇🥇 **El hallazgo del pase en esta capa: `OpenEduCat` anuncia localización mexicana en su web y su código no la tiene.** `G1101-13` pedía comprobarlo y costaba un clon y dos `grep`. **Medido sobre `OpenEduCat/openeducat_erp`, *commit* `b6c44d18` (2026-12-17):**

| sonda sobre el árbol ENTERO del clon | resultado |
|---|---|
| `grep -ri 'CURP'` (identificador poblacional mexicano) | 🔴 **0 líneas** — ni código, ni vista, ni `.po`, ni README |
| `grep -ri 'SIGED'` (sistema de información de la SEP) | 🔴 **0 líneas** |
| `grep -ri 'mexic\|méxic'` | **4 líneas, las CUATRO datos DEMO** |
| `es_MX` · `l10n_mx` · `SEP ` | **0 · 0 · 0** |

🔴 **Las cuatro «coincidencias mexicanas» son direcciones de ejemplo**: `<field name="city">Mexico City</field>` en `openeducat_admission/demo/admission_demo.xml`, `openeducat_core/demo/student_demo.xml` y `openeducat_core/demo/faculty_demo.xml`, más un comentario que referencia `base.state_mx_mor` (Morelos), **que es un registro del módulo `base` de Odoo, no localización de `openeducat`**. ⇒ 📌 **`64-L4`: la afirmación de la web es MARKETING, y se publica así. `64-P1`, `64-P2` y `64-P3` se firmaron ANTES de medir.**

🟢 **La licencia, en cambio, está limpia y confirmada por DOS canales independientes:** `LICENSE` de **8.241 B**, `sha256₁₂ 528f84036800`, **`LGPL-3.0`** declarado en su primera línea útil, **y los 14 `__manifest__.py` del árbol declaran `'license': 'LGPL-3'` sin una sola discrepancia.** **`64-P4` ACERTADA.** 🔵 **Que los dos canales CONCUERDEN aquí es exactamente lo que hace significativo que en `claude-education-skills` DISCREPEN** — el control negativo de la puerta lo exige (`C6` verde).

🔴 **Defecto de higiene hallado de paso, no predicho, y de coste cero para el fabricante:** la primera línea del `LICENSE` de OpenEduCat dice *«For copyright information, please see the COPYRIGHT file»* y **`find -iname 'COPYRIGHT*'` sobre el árbol entero no devuelve NADA**. El titular de derechos de una base `LGPL-3.0` es una **referencia colgante**. 🔵 **No invalida la concesión —el texto LGPL-3.0 íntegro está ahí— pero deja sin arbitrar quién la otorga,** que es la pregunta que hace el departamento legal de un cliente.

📌 **Consecuencia de entrega, sin cambios y ahora con un motivo más:** la capa de IA va **FUERA** del proceso del LMS y se integra por frontera de servicio LTI/REST, de modo que la obligación de *copyleft* se quede con la plataforma. **Para México, tras `64-L4`, OpenEduCat sigue siendo una opción de plataforma perfectamente válida — pero se vende como ERP educativo genérico que habrá que localizar, NO como producto ya localizado.** Recetas `P712` y `P713`.

## Pase 65 (`p1103`, 2026-12-20) — Entra una plataforma de SIS nueva y viva, y con ella la primera licencia de FUENTE DISPONIBLE que esta KB cataloga

🟢 **La categoría «sistema de información escolar» gana una plataforma que esta KB no tenía: `OpenEMIS`, de UNESCO + KORDIT.** Y entra con el código medido, no con la nota de prensa: **`OpenEMIS/core`, 64.345 ficheros, GPL-2.0 por bytes (15.518 B), *commit* `2026-12-09`.** Ver `repos/foundations.md` de este pase para el camino —el *slug* evidente es una cáscara de 2020 sin licencia— y para el séptimo defecto de instrumento que se cazó en su `LICENSE`.

| plataforma | capa | licencia medida | personalizable con IA encima | veredicto de encargo |
|---|---|---|---|---|
| **OpenEMIS Core** ([`OpenEMIS/core`](https://github.com/OpenEMIS/core)) | SIS / EMIS nacional | **GPL-2.0** (fichero, 15.518 B) | sí: CakePHP + `api/`, y ya existe un MCP de terceros | ⚠️ **`sidecar`, NUNCA `fork` embebido** |
| **Open edX** (*release* Ulmo) + [`blend-ed/openedx-mcp`](https://github.com/blend-ed/openedx-mcp) | LMS | plataforma **AGPL-3.0**; el MCP **AGPL-3.0** (34.524 B) | sí, por MCP de administración y autoría | ⚠️ **AGPL: la obligación se dispara al SERVIR** |
| **EduBase** + [`EduBase/MCP`](https://github.com/EduBase/MCP) | evaluación / cuestionarios | el MCP **MIT** (1.064 B); **la plataforma es de pago** | sí, pero contra un SaaS cerrado | 🟢 **el MCP es reutilizable; la plataforma NO es sustrato** |
| **OpenEMIS + `openemis-mcp`** | SIS + capa agéntica | ⛔ **`BUSL-1.1`** (647 B) sobre `MIT` declarado | — | ⛔ **DESCARTADA hasta `2029-01-01`** |

🔴 **LA NOVEDAD DE CATÁLOGO, Y HAY QUE DECIRLA EN LA TABLA Y NO EN UNA NOTA: esta KB cataloga por primera vez una licencia de FUENTE DISPONIBLE que NO es código abierto.** `tixuz/openemis-mcp` sirve una **Business Source License 1.1** que concede *«non-production evaluation and internal testing only»* y **prohíbe por nombre ofrecer el trabajo como servicio alojado comercial o embeberlo en un producto comercial**, con `Change Date: 2029-01-01` y `Change License: MIT`. **Su `package.json` declara `MIT`.** ⇒ 📌 **El eje de clasificación de esta tabla deja de ser «permisiva ↔ copyleft» y pasa a ser «abierta ↔ FUENTE DISPONIBLE ↔ cerrada», porque la fuente disponible se LEE como abierta en todos los canales automáticos.**

🟢 **`65-P9` ACERTADA, y es el QUINTO pase consecutivo: la pata vertical NO nombró ningún LMS de ancla MIT o Apache-2.0.** La búsqueda `open source platform education ERP CRM MIT Apache` devolvió **páginas de marketing del propio OpenEduCat y ninguna licencia**, y `openeducat` ya está medido en `LGPL-3.0` por bytes desde `p1102`. ⇒ 📌 **Cinco pases midiendo lo mismo convierten esto en estructura, no en racha: el estrato de PLATAFORMA de esta industria es copyleft (GPL-2.0 OpenEMIS · AGPL-3.0 Open edX · LGPL-3.0 OpenEduCat · GPL-3.0 Moodle) y lo permisivo vive en la capa de CLIENTES y de MCP, no en el núcleo.** 🔵 **Para vender: el ancla permisiva no existe y prometerla es mentir; lo que se vende es la capa `sidecar` permisiva SOBRE un núcleo copyleft, que es un patrón distinto y tiene precio distinto.**

## Pase 66 (`p1104`, 2026-12-20) — El SIS abierto más citado de la capa vertical no tiene fichero de licencia, y el ERP educativo que sí la tiene es LGPL

**La pata vertical de este pase fue por el ángulo de la nominación `#2` (fuente disponible) y acabó midiendo la capa de PLATAFORMA que un encargo despliega.** `66-P9` predijo que no aparecería un LMS de ancla `MIT`/`Apache-2.0`. **Acertada, SEXTO pase consecutivo** ⇒ `T361` se confirma como estructura.

| plataforma | repo | licencia por BYTES | canal API | lo que dice el FABRICANTE | ¿desplegable como abierto? |
|---|---|---|---|---|---|
| **openSIS Community** | https://github.com/OS4ED/openSIS-Classic | 🔴 **NINGÚN fichero de licencia en la raíz** (lo único llamado `LICENSE.md` está dentro del CKEditor empaquetado) | `NONE` | *«free and open source under the GNU General Public License»* | 🔴 **NO hasta que haya fichero** — `355 ★`, empujado `2026-12-14` |
| **OpenEduCat** | https://github.com/openeducat/openeducat_erp | 🟢 **LGPL-3.0** · `LICENSE` `8.241 B` · `528f84036800` | `NOASSERTION` | *«Community: Open Source, 100% free»* + edición Enterprise de pago | 🟡 **SÍ, con copyleft débil** — `921 ★`, empujado `2026-12-17` |
| **Moodle** | https://github.com/moodle/moodle | **GPL-3.0** · `COPYING.txt` `35.147 B` · `8ceb4b9ee5ad` (anclada desde `p1071`) | `GPL-3.0` | GPL | 🟡 **se despliega, no se empotra** — `7.732 ★` |
| **Open edX** | https://github.com/openedx/openedx-platform | **AGPL-3.0** | `AGPL-3.0` | AGPL | 🟡 **AGPL: el servicio en red cuenta como distribución** — `8.273 ★` |
| **AlekSIS** | 🔴 el proyecto **no vive en GitHub** (está en GitLab de Teckids) | n/d | `EUPL-1.2` en el único *fork* de GitHub (`deepanshumehtaa/AlekSIS-Core`, `0 ★`, último empuje **2021-12-30**) | EUPL-1.2 | 🔴 **no medible desde este ámbito** |
| **frappe/education** | https://github.com/frappe/education | **GPL-3.0** por puntero de `19 B` | `NOASSERTION` | GPL-3 | 🟡 **sí, copyleft fuerte** — `735 ★` |

🔴🔴 **EL HALLAZGO DE LA CAPA VERTICAL: `openSIS` es el sistema de información escolar abierto que más aparece en comparativas de 2026 («7 Best Open Source Student Information Systems in 2026», SourceForge, getapp…), y el repositorio no concede nada.** Tres canales, tres lecturas, **y el único que concede es el de márketing.** 📌 **Consecuencia de encargo, dicha sin adornos: si una propuesta apoya un SIS en `openSIS` porque «es GPL», esa frase viene de una página de producto y no de un fichero. Pídase el fichero antes de firmar.**

🟡 **Y la lectura comercial de `OpenEduCat`, que es el candidato real de esta capa:** `LGPL-3.0` es **copyleft débil** — permite enlazar y construir módulos propietarios encima, que es exactamente el patrón Odoo, **pero las modificaciones del propio núcleo vuelven**. ⚠️ **No es `MIT`/`Apache` y por tanto no es ancla; es sustrato desplegable.** 🔵 **La distinción importa porque la edición Enterprise existe: el *open core* está declarado por el fabricante, no escondido.**

🟢 **`66-P6` cerró con `0` piezas de fuente disponible ADICIONALES, y la razón es que esta capa ya estaba censada:** `mattermost-plugin-legal-hold` (Source Available), `Arize-ai/phoenix` (ELv2), `BerriAI/litellm` (núcleo MIT + `litellm/enterprise/` comercial) y `CaviraOSS/PageLM` (comunidad, no comercial) **ya constaban aquí con sus bytes**. ⇒ 📌 **Para un encargo: la categoría «se lee como abierto en todos los canales automáticos y no lo es» tiene en esta KB al menos CINCO miembros contando `tixuz/openemis-mcp`, y los cinco se sirven con `NOASSERTION`. El filtro barato es: `NOASSERTION` ⇒ ábrelo (`65-L3`).**

## Pase 67 (`p1105`, 2026-12-20) — Nueve plataformas educativas europeas, siete en GitHub y dos que esta sesión NO PUEDE VER: el «cero EMEA» era del instrumento

**Esto paga la nominación `#3` de `p1104`, la única que medía MUNDO, y CORRIGE la laguna `G1104-7`
en vez de heredarla.** El sobre declaró el tamaño del barrido (**`N ≥ 8`**) y el umbral (**entre 1 y 4
plataformas fuera de GitHub, excluida `AlekSIS` por estar ya medida**) **antes de mirar**.

**Barrido: `N = 9` plataformas educativas de origen europeo ya nombradas en esta KB.** Instrumento:
`git ls-remote --exit-code --heads` por host candidato — **sirve refs o falla, no hay cuerpo de
rechazo que leer como verdadero**, que fue la mina de `p1104`.

| plataforma | país | forja del núcleo | veredicto |
|---|---|---|---|
| [`ILIAS-eLearning/ILIAS`](https://github.com/ILIAS-eLearning/ILIAS) | Alemania | GitHub | 🟢 **EN-GITHUB** |
| [`OpenOLAT/OpenOLAT`](https://github.com/OpenOLAT/OpenOLAT) | Suiza | GitHub | 🟢 **EN-GITHUB** |
| [`chamilo/chamilo-lms`](https://github.com/chamilo/chamilo-lms) | España/Bélgica | GitHub | 🟢 **EN-GITHUB** |
| [`claroline/Claroline`](https://github.com/claroline/Claroline) | Bélgica | GitHub | 🟢 **EN-GITHUB** |
| [`edu-sharing/Edu-Sharing`](https://github.com/edu-sharing/Edu-Sharing) | Alemania | GitHub | 🟢 **EN-GITHUB** |
| [`opencast/opencast`](https://github.com/opencast/opencast) | Alemania/UE | GitHub | 🟢 **EN-GITHUB** |
| [`hpi-schul-cloud/schulcloud-server`](https://github.com/hpi-schul-cloud/schulcloud-server) | Alemania | GitHub | 🟢 **EN-GITHUB** |
| **Stud.IP** | Alemania | `develop.studip.de` | 🔴 **AUSENTE-DE-GITHUB + FUERA-DE-ALCANCE** |
| **Opigno** | Bélgica/Suiza | `git.drupalcode.org` | 🔴 **AUSENTE-DE-GITHUB + FUERA-DE-ALCANCE** |

⇒ 📌 **`67-P5` ACIERTA: son `2`, dentro del rango declarado de 1 a 4.**

### 🥇🥇🥇 El titular, y es mucho más fuerte que lo que la nominación pedía

`G1104-7` decía que esta KB «sólo mira GitHub» y lo llamaba **sesgo sistemático contra EMEA**. Medido,
**no es una elección de esta KB: es un LÍMITE DEL ENTORNO**, y las cuatro forjas autoalojadas probadas
dan **el mismo 403**:

| host | qué aloja | respuesta |
|---|---|---|
| `git.drupalcode.org` | Opigno | 🔴 `403 connect_rejected` del proxy |
| `develop.studip.de` | Stud.IP | 🔴 `403 connect_rejected` del proxy |
| `gitea.studip.de` | Stud.IP (espejo) | 🔴 `403 connect_rejected` del proxy |
| `edugit.org` | **`AlekSIS`** | 🔴 `403 connect_rejected` del proxy |
| `gitlab.com` | — | 🟢 **`301`, ALCANZABLE** |
| `github.com` | — | 🟢 alcanzable |

🥇 **Y esto deshace la propia frase de `p1104`: `AlekSIS` NO «vive en GitLab».** Vive en **`edugit.org`,
una instancia de GitLab AUTOALOJADA**, y `gitlab.com` —que sí es alcanzable— no la sirve. **La frontera
no es «GitHub contra GitLab»: es ALOJADO contra AUTOALOJADO.**

⇒ 📌 **`67-L3` (corrige `G1104-7`): desde esta sesión, «no está en GitHub» y «está en un host que el
proxy rechaza» son INDISTINGUIBLES al nivel de `git` — los dos salen como un fallo pelado de
`ls-remote`. Por tanto TODO «cero EMEA» publicado por un censo hecho sólo con GitHub es INFALSABLE
desde aquí: no es evidencia de ausencia, es ausencia de instrumento.** 🔴 **El número de plataformas
europeas desarrolladas fuera de GitHub NO SE PUEDE ACOTAR desde este entorno — sólo se pueden NOMBRAR.**

🔴 **Lo que este pase NO afirma, y es la mitad honesta de la medida.** Se afirma que el **núcleo de
Stud.IP y de Opigno NO está en GitHub**, y eso **sí** es medible desde el lado de GitHub:

- **Stud.IP** — la organización `studip` existe en GitHub pero lo único que sirve es
  [`studip/studip-rest.ip`](https://github.com/studip/studip-rest.ip) (`GPL-2.0`, último empuje
  **2017-11-17**): un complemento REST de hace nueve años, **no el núcleo**. 🔵 **Lo que sí está vivo
  en GitHub es su ECOSISTEMA DE COMPLEMENTOS, y está vivísimo:**
  [`elan-ev/studip-opencast-plugin`](https://github.com/elan-ev/studip-opencast-plugin) (`GPL-2.0`,
  empuje **2026-12-17**, hace tres días) y
  [`elan-ev/studip-meeting`](https://github.com/elan-ev/studip-meeting) (`AGPL-3.0`, **2026-12-15**).
  ⚠️ **Un ecosistema de complementos empujado esta misma semana es indicio FUERTE de un núcleo vivo,
  pero es INDICIO, no medida: el núcleo está tras un 403.**
- **Opigno** — en GitHub sólo hay **bifurcaciones y contenedores de terceros**, todas paradas y casi
  todas **sin fichero de licencia**: `vabue/opigno-docker` (2022, sin licencia),
  `devekko/opigno` (2015, `GPL-2.0`), `platformsh-templates/drupal8-opigno` (2023, sin licencia).
  **Ninguna es el núcleo.**

⇒ 🟡 **`67-P6` se cobra como PARCIAL, no como acierto.** La mitad «no está en GitHub» está **medida**;
la mitad «existe fuera de GitHub» **NO es verificable desde este entorno**, porque los hosts que lo
dirían están rechazados. 🔴 **NO SE DECLARA INEXISTENTE NINGUNA DE LAS DOS, y el instrumento tiene un
control negativo (`C5`) cuyo único trabajo es impedir que un rechazo del proxy se escriba como
ausencia.**

**Instrumento: `compose/code/p1105-emea-forge-reach/`, `gate.py` + `test_gate.py` + `snapshot.json`,
ESCRITO Y EJECUTADO — 18 asertos, 18 verdes, 0 rojos, 5 CONTROLES NEGATIVOS.**

### La pata vertical, por séptima vez, no trae un LMS de ancla permisivo

**`67-P7` ACIERTA — séptimo pase consecutivo (`T361`).** La búsqueda de plataformas devolvió
`GegoK12` y `Academico` como los únicos candidatos MIT y `OLAT`/`Fedena` como los únicos Apache, **y
los cinco están ya retenidos en este árbol**. Lo que sigue sin existir es un **LMS maduro con ancla
MIT o Apache-2.0**: el campo sigue siendo `Moodle` (`GPL-3.0`), `Chamilo` (`GPL-3.0`), `ILIAS`
(`GPL-3.0`), `OpenEduCat` (`LGPL-3.0`, sobre Odoo) y `frappe/education` (`GPL-3.0` en 19 bytes).
🟢 **La excepción permisiva real sigue siendo `OpenOLAT` (Apache-2.0), y este pase le ha verificado la
concesión en la región `§1`-`§9` — pero su licencia no tiene línea de cierre, así que el encargo que
lo tome debe reproducir TAMBIÉN sus dos «Additional license statement».**

## Plataformas verticales con licencia LEÍDA DEL FICHERO, y el reparto por artefacto que cambia qué se puede tomar — añadido `p1106`

**Regla de este tramo, heredada y re-confirmada hoy: cuando el metadato de la API y el fichero
discrepan, en derecho vale el FICHERO.** Las `11` plataformas siguientes se verificaron por bytes en
este pase (`git ls-remote` `LIVE` en las 11; control inventado `DEAD`).

| plataforma | repo | licencia (del fichero) | bytes / `sha256[0:12]` | qué es y qué permite |
|---|---|---|---|---|
| **Moodle** | https://github.com/moodle/moodle | **`GPL-3.0`** | `35.147` / `8ceb4b9ee5ad` | el LMS más instalado; `COPYING.txt`, no `LICENSE`. 🔴 **Un detector de subcadena lo marca AGPL: es GPL-3.0** |
| **Open edX** | https://github.com/openedx/edx-platform | `AGPL-3.0` | `35.136` / `e12d78569742` | LMS de MIT/Harvard; AGPL obliga a publicar el servicio en red |
| **Sakai** | https://github.com/sakaiproject/sakai | **`ECL-2.0`** | `11.120` / `0688f62d04f1` | 🔵 **NO es Apache-2.0 como repite la prensa de sector: es Educational Community License 2.0** |
| **ILIAS** | https://github.com/ILIAS-eLearning/ILIAS | **`GPL-3.0`** | `35.147` / `8ceb4b9ee5ad` | LMS alemán; **fichero BYTE-IDÉNTICO al de Moodle** |
| **OpenOLAT** | https://github.com/OpenOLAT/OpenOLAT | `Apache-2.0` | `10.982` / `6dbc5b605ed0` | LMS suizo; 🔴 **le falta `END OF TERMS AND CONDITIONS`** (ver `G1104-10`) |
| **OpenEduCat** | https://github.com/openeducat/openeducat_erp | `LGPL-3.0` | `8.241` / `528f84036800` | **ERP+SIS+LMS sobre Odoo**: matrícula, cuotas, app de familias |
| **Frappe LMS** | https://github.com/frappe/lms | `AGPL-3.0` | `33.893` / `db1a87ba81e8` | LMS sobre Frappe/ERPNext; `license.txt` en minúsculas |
| **PrairieLearn** | https://github.com/PrairieLearn/PrairieLearn | `AGPL-3.0` **(sólo CE)** | `37.237` / `548cbfae567a` | 🔴 **`apps/course-agent/` y `ee/` son EE PROPIETARIA por suscripción** |
| **TAO** | https://github.com/oat-sa/tao-core | `GPL-2.0` | `18.025` / `a01259a1b522` | plataforma de evaluación QTI (exámenes de alto riesgo) |
| **Numbas** | https://github.com/numbas/Numbas | `Apache-2.0` | `11.357` / `c71d239df917` | evaluación matemática en navegador, sin servidor |
| **Flowise** | https://github.com/FlowiseAI/Flowise | `Apache-2.0` **(parcial)** | `10.541` / `eb8cc244c81e` | 🔴 **`packages/server/src/enterprise` es Licencia Comercial** |

### Lo que esto cambia para una tubería de AI Studios

🔵 **La capa que se puede personalizar con IA encima SIN contaminar el producto del cliente son las
Apache/ECL/LGPL** (`OpenOLAT`, `Sakai`, `Numbas`, `TAO` con matices de GPL-2.0, `OpenEduCat`).
🔴 **Las AGPL (`Open edX`, `Frappe LMS`, `PrairieLearn CE`) obligan a entregar la fuente del SERVICIO
EN RED, que es exactamente la forma en que un estudio entrega una plataforma educativa** — no las
descarta, pero decide el modelo de contrato y hay que decirlo ANTES de la propuesta, no después.
🔴 **Y dos de las once reparten concesión por DIRECTORIO (`PrairieLearn`, `Flowise`): en esas, «¿qué
licencia tiene?» es una pregunta MAL PLANTEADA — hay que preguntar «¿qué licencia tiene la CARPETA
que voy a tocar?».**

### El sustrato de interoperabilidad, que es lo que hace integrable todo lo anterior

| estándar | repo | licencia | artefactos legibles por máquina |
|---|---|---|---|
| **Ed-Fi Data Standard** | https://github.com/Ed-Fi-Alliance-OSS/Ed-Fi-Data-Standard | `Apache-2.0` (`10.173` / `a6cba85bc92e`) | **383** (`.json`, `.xsd`, `.yaml`…) |
| **xAPI / TinCan** | https://github.com/adlnet/xAPI-Spec | `Apache-2.0` (`11.525` / `a1587287ff04`) | **0** — la norma es PROSA |
| **Open Badges** | https://github.com/1EdTech/openbadges-specification | 🔴 **ninguna** (21 sondas, 0 `200`) | **81** |
| **LTI 1.3 (core)** | https://github.com/oat-sa/lib-lti1p3-core | `GPL-2.0` (`18.091` / `f9c375a1be4a`) | — |
| **earthmover (ETL a Ed-Fi)** | https://github.com/edanalytics/earthmover | `Apache-2.0` (`11.349` / `428201d4f1cd`) | — |

## Pase 69 (`p1107`, 2026-12-20) — El LMS permisivo de ancla sigue sin existir por SEXTO pase, y la capa vertical confirma que el reparto por carpeta es de *open core*, no de la industria

🔵 **Nada entra en la tabla de plataformas este pase, y se dice por qué.** Las búsquedas de
plataforma devolvieron los mismos siete nombres que esta KB ya cataloga —**Moodle** (GPL-3.0),
**Open edX** (AGPL-3.0), **Canvas LMS** (AGPL-3.0 + SaaS comercial), **Sakai** (**ECL-2.0**, no
«Apache 2.0» como repiten los agregadores), **Chamilo** (GPL-3.0), **OpenEduCat** (LGPL-3.0) y
**RosarioSIS**— y **ninguna fuente nueva aporta una plataforma institucional permisiva.**
🔴 **SEXTO pase consecutivo sin LMS de ancla MIT/Apache/BSD, y la única excepción sigue siendo
`OpenOLAT/OpenOLAT` (Apache-2.0 por fichero, `10.982 B` / `6dbc5b605ed0`, re-leído HOY por bytes).**

⚠️ **Y el aplanamiento de licencia vuelve a aparecer en la misma dirección peligrosa.** Las fuentes
de este pase presentan **Sakai como «la opción Apache 2.0»**: es **ECL-2.0**, Apache-2.0 con cláusula
de patentes orientada a la educación. **Cuarta observación de la clase, y siempre redondea hacia lo
MÁS permisivo**, que es el sentido comercialmente peligroso. 🟢 **La puerta de admisión de `P58` lo
caza; el intake sigue siendo obligatorio.**

### El eje ARTEFACTO, medido sobre la capa vertical y no sólo sobre lo que se descargó

`p1106` abrió el eje con `3` de `28` (`10,7 %`) y recomendó preguntar siempre *«¿qué licencia tiene la
CARPETA que voy a tocar?»*. **Este pase lo midió sobre `56` ficheros de licencia de los estantes
curados: `1` solo reparte concesión por directorio, `PrairieLearn/PrairieLearn` ⇒ `1,8 %`.**

| capa | ¿reparte por carpeta? | caso |
|---|---|---|
| Plataformas LMS/SIS de esta tabla | 🟢 **ninguna** | la concesión es del repositorio entero |
| Piezas y *plugins* del estante | 🟢 **ninguna** | — |
| Evaluación con edición *enterprise* | 🔴 **sí** | `PrairieLearn`: `apps/prairielearn/src/ee/` y `apps/course-agent/` bajo suscripción |
| Plataformas agénticas generalistas (fuera de esta capa) | 🔴 **sí** | `FlowiseAI/Flowise`, `chatwoot/chatwoot` — medidas por `p1106` |

⇒ 📌 **`69-L6` — EL REPARTO POR CARPETA ES RASGO DEL MODELO DE NEGOCIO (*open core*), NO DE LA
INDUSTRIA.** Donde no hay edición *enterprise* que vender, no hay carpeta reservada.
🔵 **Consecuencia de venta, y es buena noticia para un estudio: en la capa de plataforma educativa el
riesgo no es la carpeta escondida, es el COPYLEFT del repositorio entero.** `P728` sigue siendo la
receta correcta, pero se aplica a la capa agéntica y a la de evaluación, **no a la de LMS**.

### 🔴 Un estándar de esta capa sigue sin fichero de licencia, y ahora cuesta 8 sondas comprobarlo

**`1EdTech/openbadges-specification`** — **`81` artefactos legibles por máquina** (el sustrato de
credenciales de toda esta capa) y **`0` × `200` en 8 sondas de nombre de fichero.**
🟢 **Reproduce `G1106-6` con un instrumento tres veces más barato que sus 21 sondas.**
🔴 **Sustrato técnico bueno, certeza jurídica ninguna: no se puede recomendar a un cliente que
construya sobre él sin pedirle a `1EdTech` que publique la concesión.** **`G1104-10`, 27.º pase.**

**El sustrato de interoperabilidad de esta capa, re-leído hoy en su parte medible:** `Ed-Fi Data
Standard` (Apache-2.0, **383** artefactos) y `adlnet/xAPI-Spec` (Apache-2.0, **0** — la norma es
PROSA) se mantienen; **`numbas/Numbas`** entra como confirmación de la constante Apache servida
(`11.357 B` / `c71d239df917`) y es, además, una pieza de evaluación matemática tomable.

## Pase 70 (`p1108`, 2026-12-20) — El LMS permisivo de ancla sigue sin existir por SÉPTIMO pase, y ahora el tier está clasificado por CONCESIÓN, no por etiqueta

🟢 **`70-P9` ACERTADA.** La pata vertical obligada (`open source platform education LMS SIS ERP MIT
Apache 2026`) volvió a ir a buscar exactamente un LMS MIT o Apache **y no nombró ninguno a escala de
ancla.** Medido hoy por API y, donde el fichero existe, **por bytes y por clase de concesión**:

| plataforma | ★ (p1108) | licencia (API) | `grant_id2` medida | bytes | qué obliga a un estudio |
|---|---|---|---|---|---|
| [`moodle/moodle`](https://github.com/moodle/moodle) | **7.732** | `GPL-3.0` | **`59602efb3508`** | `35.147` (`COPYING.txt`) | ⛔ copyleft fuerte |
| [`openedx/edx-platform`](https://github.com/openedx/edx-platform) | — (ausencia falsa, 3.ª vez) | `AGPL-3.0` | **`0649ae4c33c0`** | `35.136` | ⛔ copyleft de red **+ añadido de edX** |
| [`sakaiproject/sakai`](https://github.com/sakaiproject/sakai) | **1.249** | **`ECL-2.0`** | `a34377fc71aa` | `11.120` | ⚠️ Apache-2.0 **con cláusula de patente educativa** |
| [`chamilo/chamilo-lms`](https://github.com/chamilo/chamilo-lms) | **1.062** | `GPL-3.0` | **`59602efb3508`** + `eaf101f60aa8` | `35.147` **y** `1.816` | ⛔ copyleft, **y sirve DOS ficheros** |
| [`openeducat/openeducat_erp`](https://github.com/openeducat/openeducat_erp) | **921** | `NOASSERTION` | `c3e1fd8fc807` | `8.241` | ⚠️ LGPL-3.0 por lectura, no por API |
| [`ILIAS-eLearning/ILIAS`](https://github.com/ILIAS-eLearning/ILIAS) | **519** | `GPL-3.0` | **`59602efb3508`** | `35.147` | ⛔ copyleft fuerte |
| [`OpenOLAT/OpenOLAT`](https://github.com/OpenOLAT/OpenOLAT) | — | `Apache-2.0` | `96c2748d9b3d` + `c382c732e930` | `10.982` + `14.412` | ✅ permisiva, **con `NOTICE` obligatorio** |

🔴 **Siete plataformas, y la única permisiva de verdad mide tres órdenes de magnitud menos de
comunidad que la copyleft más pequeña de la lista.** El tier no ha cambiado: **lo que cambia es que
ahora `moodle`, `chamilo` e `ILIAS` se publican como la MISMA clase de concesión (`59602efb3508`),
medida, en vez de como tres filas que *dicen* «GPL-3.0».**

### 🥇 El hallazgo del tier: `chamilo/chamilo-lms` sirve DOS ficheros de concesión con contenido distinto

**`LICENSE` (`35.147 B`, GPL-3.0 canónica, clase `59602efb3508`) y `license.txt` (`1.816 B`, clase
`eaf101f60aa8`) conviven en la raíz.** Esta KB sólo tenía fijado uno.
⚠️ **Para una entrega esto importa:** cuál de los dos gobierna no lo decide un recuento de bytes, y
**ninguno de los dos canales automáticos de esta KB lo señalaba** — el de API devuelve una etiqueta
única y el crudo devuelve dos pares sin decir que son del mismo repositorio.
⇒ **Se declara como laguna `G1108-2`, no se resuelve: hace falta leer los dos textos y decidir, y
eso es trabajo de abogado, no de `grep`.**

### 🔴 Y el añadido de Open edX deja de ser una curiosidad y pasa a ser la razón de la etapa 3 de `P497`

`grant_id2` **mantiene a `openedx/edx-platform` SEPARADO del AGPL-3.0 limpio** porque su fichero
trae *«EdX Inc. wishes to state, in clarification of the above license terms…»*.
🟢 **Es la única separación de este pase que el normalizador conserva a propósito**, y conservarla
es lo correcto: **un estudio que tratara Open edX como «AGPL genérica» se saltaría la aclaración que
el propio titular quiso poner.** Consecuencia de entrega sin cambios y con tercer apoyo: **la capa de
IA va FUERA del proceso del LMS, por frontera LTI/REST** — `compose/patterns.md` **`P497`** etapa 3.

### 🟢 El sustrato de interoperabilidad, re-medido

[`adlnet/xAPI-Spec`](https://github.com/adlnet/xAPI-Spec) y
[`adlnet/xAPIWrapper`](https://github.com/adlnet/xAPIWrapper) (`10.273 B`, clase `0bed67f063c8`) y
[`IQSS/dataverse`](https://github.com/IQSS/dataverse) (`10.889 B`, `LICENSE.md`, clase
`37dd7116c393`) siguen sirviendo concesión y siguen siendo lo que hace integrable todo lo anterior.
🔴 **Un estándar de esta capa sigue sin fichero de licencia por sexto pase** — el de Open Badges,
con 81 artefactos dentro (`G1104-10`). **No se ha movido y no se puede mover sin una persona.**

## Pase 71 (`p1109`, 2026-12-20) — El LMS permisivo de ancla sigue sin existir por OCTAVO pase, y el hueco que sí se mueve es el del SIS

**`71-P8` acertada.** En la capa de plataforma vertical no hay novedad de concesión: `OpenOLAT`
(Apache-2.0, `10.982 B`, `sha256₁₂ 6dbc5b605ed0`) sigue siendo el único LMS permisivo de ancla y los
cinco grandes siguen en copyleft.

🥇 **Donde sí se mueve el tier es en el sistema de información de estudiantes, y a favor del estudio:**

| plataforma | repo | concesión (leída del fichero, obligación 86) | qué permite |
|---|---|---|---|
| **eduTrac SIS** | [`parkerj/eduTrac-SIS`](https://github.com/parkerj/eduTrac-SIS) | 🥇 **MIT** — `LICENSE.md`, `1.114 B`, `sha256₁₂ 8f8a3e4bfffc` / `gitblob₁₂ 8a16fbe7074a` | **SIS de educación superior personalizable y RE-LICENCIABLE: capa de IA encima sin contaminar el producto del cliente** |
| **Gibbon** | [`GibbonEdu/core`](https://github.com/GibbonEdu/core) | ⛔ GPL (familia) — `35.121 B`, `sha256₁₂ 93178a43d6d3` | SIS escolar maduro; **personalizar sí, cerrar no** |
| **RosarioSIS** | [`francoisjacquet/rosariosis`](https://github.com/francoisjacquet/rosariosis) | ⛔ GPL (familia) — `15.214 B`, `sha256₁₂ d954e14e5c75` | SIS escolar con despliegue real en LATAM |
| **openSIS Classic** | [`OS4ED/openSIS-Classic`](https://github.com/OS4ED/openSIS-Classic) | 🔴 **SIN FICHERO** — `11` nombres × `main`+`master` = `404`, `355★`, `115` ramas | **vivo y hoy no vendible** ⇒ `G1104-10` |
| **OpenOLAT** | [`OpenOLAT/OpenOLAT`](https://github.com/OpenOLAT/OpenOLAT) | 🟢 **Apache-2.0** — `10.982 B`, `sha256₁₂ 6dbc5b605ed0` | el LMS de ancla permisivo, **8.º pase como único** |

📌 **La consecuencia de encargo, dicha en una línea:** hasta hoy esta KB no tenía ninguna pieza de
**registro académico** que un cliente pudiera llevarse a un producto cerrado. **Ahora tiene una, y es
MIT.** ⚠️ **Con la cautela de `71-L4` pegada al lado: un mantenedor, y la API de GitHub ni la
devuelve. Para un encargo serio, el plan de soporte es parte del diseño, no una nota al pie.**

🔴 **Y el aviso de método que este pase deja sobre esta propia tabla:** `openSIS-Classic` casi entra
aquí con la frase *«ni siquiera tiene `main` ni `master`»*, que es **falsa** — tiene `115` ramas y
`master` es la de por defecto. **El error era un `head -8` sobre una lista alfabética** (`71-L3`).
**Lo que sí se sostiene es la ausencia de concesión, que se midió por nombre de fichero, no por rama.**

## Pase 72 (`p1110`, 2026-12-20) — El LMS permisivo de ancla sigue sin existir por NOVENO pase, y se cierra el último `NOASSERTION` sin leer de este tier

**`72-P8` acertada.** `OpenOLAT` (Apache-2.0) sigue siendo el único LMS permisivo de ancla y los
cinco grandes siguen todos en copyleft. **Lo que sí cambia en este tier es que ya no queda ninguna
fila con la licencia sin leer.**

### 🟢 `OpenEduCat` resuelto por bytes — llevaba `NOASSERTION` desde que entró

| repo | fichero | bytes | `sha256₁₂(crudo)` | concesión LEÍDA | consecuencia |
|---|---|---|---|---|---|
| [`openeducat/openeducat_erp`](https://github.com/openeducat/openeducat_erp) | `LICENSE` (rama **`20.0`**) | `8.241` | `528f84036800` | 🟢 **LGPL-3.0** | **copyleft DÉBIL: se puede enlazar desde módulo propietario, no forkar cerrado** |

**Primera línea del fichero:** *«OpenEduCat is published under the GNU LESSER GENERAL PUBLIC LICENSE,
Version 3 (LGPLv3), as included below.»*
📌 **La diferencia con el resto del tier importa y es comercial:** `moodle` (GPL-3.0),
`canvas-lms` / `frappe/lms` (AGPL-3.0) y `chamilo` / `ILIAS` (GPL-3.0) son copyleft **FUERTE**;
`openeducat_erp` es **LGPL-3.0**, y eso permite el patrón «módulo propietario que enlaza» que las
otras cinco no permiten. ⚠️ **Lo que NO permite: cerrar el propio `openeducat_erp`.**
🔴 **Y su rama por defecto es `20.0`** — un escalón que sólo mirase `main`/`master` lo habría dado por
«sin fichero de concesión» por tercera vez.

### El tier de plataforma, por lo que la concesión DEJA hacer

| plataforma | concesión leída | ¿fork cerrado? | ¿módulo propietario enlazado? | ¿capa de IA encima sin tocar el núcleo? |
|---|---|---|---|---|
| [`OpenOLAT/OpenOLAT`](https://github.com/OpenOLAT/OpenOLAT) | **Apache-2.0** | 🟢 **sí** | 🟢 sí | 🟢 sí |
| [`openeducat/openeducat_erp`](https://github.com/openeducat/openeducat_erp) | **LGPL-3.0** | 🔴 no | 🟢 **sí** | 🟢 sí |
| [`moodle/moodle`](https://github.com/moodle/moodle) · [`chamilo/chamilo-lms`](https://github.com/chamilo/chamilo-lms) · [`ILIAS-eLearning/ILIAS`](https://github.com/ILIAS-eLearning/ILIAS) | **GPL-3.0** | 🔴 no | 🔴 no | 🟢 **sí, y es el patrón que se vende** |
| [`instructure/canvas-lms`](https://github.com/instructure/canvas-lms) · [`frappe/lms`](https://github.com/frappe/lms) | **AGPL-3.0** | 🔴 no | 🔴 no | 🟡 **sí, pero servir ya dispara la obligación** |
| [`portabilis/i-educar`](https://github.com/portabilis/i-educar) | **GPL-2.0** | 🔴 no | 🔴 no | 🟢 sí |

🔵 **Léase la última columna: en las cinco filas de copyleft la respuesta es la misma, y es la que
esta KB lleva nueve pases repitiendo.** El valor que un estudio puede licenciar como quiera está en
la **CAPA** de IA que se acopla por API, no en el núcleo. **`P741` y `P743` son esa capa.**

### El tier de EVALUACIÓN, que es donde el plano brasileño muerde

| pieza | concesión | por qué importa AHORA |
|---|---|---|
| [`Submitty/Submitty`](https://github.com/Submitty/Submitty) | 🟢 **BSD-3-Clause** (`1.542 B`) | **entrega de tareas + corrección automatizada, permisiva.** La pieza sobre la que se puede construir la firma docente que exige la norma brasileña |
| [`matheussilvano/mooose`](https://github.com/matheussilvano/mooose) | 🥇 **Apache-2.0** (`11.358 B`) | **corrector de redacción del ENEM** — y por eso mismo cae DE LLENO bajo la regla 4 de la `Resolución CNE/CP n.º 1/2026` |
| [`numbas/Numbas`](https://github.com/numbas/Numbas) | Apache-2.0 (`11.357 B`) | evaluación matemática, ya censada |

🔴 **El aviso que acompaña a `mooose` y que un estudio NO puede omitir:** corregir redacción es
exactamente lo que la norma brasileña prohíbe hacer sin corrección docente. **La pieza es permisiva y
usable; lo que NO es usable es su salida como NOTA.** Ver `P743`.

### 🔴 Las piezas que siguen sin concesión — `G1104-10`, trigésimo primer pase

Re-comprobadas HOY con el escalón de 13 nombres sobre la rama real:

| pieza | ★ | veredicto |
|---|---|---|
| [`OS4ED/openSIS-Classic`](https://github.com/OS4ED/openSIS-Classic) | `355` | 🔴 **sin fichero de concesión** (rama `master`) |
| [`EasyRoc/edu-rag`](https://github.com/EasyRoc/edu-rag) | `77` | 🔴 **sin fichero de concesión** (rama `master`) |
| [`justinhunt/moodle-mod_readaloud`](https://github.com/justinhunt/moodle-mod_readaloud) | — | 🔴 **sin fichero de concesión** (rama `master`) |
| [`Nutlope/llamatutor`](https://github.com/Nutlope/llamatutor) | — | 🔴 **sin fichero de concesión** — **NUEVA en el inventario** |
| [`SidneyBissoli/educabR`](https://github.com/SidneyBissoli/educabR) | `19` | 🔴 **plantilla de `61 B`, sin concesión nombrada** — **NUEVA** |

⇒ **El inventario pasa de `8` a `10` piezas vivas e intocables.** 🔵 **Sigue necesitando a una
persona: son correos a mantenedores, no consultas.** **Cero acciones hacia fuera en este pase.**

## Pase 73 (`p1111`, 2026-12-20) — El LMS permisivo de ancla sigue sin existir por DÉCIMO pase, y por fin se dice por qué eso ha dejado de ser la pregunta

🟢 **`73-P6` ACERTADA y el hallazgo la deja casi irrelevante.** Ningún LMS del nivel de
`moodle`/`openedx` aparece bajo MIT, Apache-2.0 ni BSD: **décimo pase consecutivo.** Pero este pase
leyó el fichero del ancla en vez de su etiqueta y encontró que **la pregunta útil no es «¿es
permisivo?» sino «¿me obliga el §13 a liberar MI *tier* de IA?».**

| plataforma | concesión LEÍDA en el fichero | ¿obliga a liberar un *tier* de IA externo que habla por RPC/REST? |
|---|---|---|
| [`openedx/openedx-platform`](https://github.com/openedx/openedx-platform) | `AGPL-3.0` **+ excepción de servicio en red de edX Inc.** (`35.136 B`) | 🟢 **NO, por declaración escrita del titular** |
| [`moodle/moodle`](https://github.com/moodle/moodle) | `GPL-3.0` (`35.147 B`, `COPYING.txt`) | 🟢 **NO — la GPL-3.0 no tiene §13; el riesgo es el PLUGIN en proceso, no el servicio** |
| [`chamilo/chamilo-lms`](https://github.com/chamilo/chamilo-lms) | `GPL-3.0` (`35.147 B`) | 🟢 **NO, mismo razonamiento** |
| [`ILIAS-eLearning/ILIAS`](https://github.com/ILIAS-eLearning/ILIAS) (rama `release_11`) | `GPL-3.0` (histórico de esta KB) | 🟢 **NO** |
| [`frappe/lms`](https://github.com/frappe/lms) (rama `develop`) | `AGPL-3.0` (histórico de esta KB) | 🔴 **SÍ — AGPL pelada, sin excepción conocida** |
| [`portabilis/i-educar`](https://github.com/portabilis/i-educar) (rama `2.12`) | `GPL-2.0` (`18.092 B`) | 🟢 **NO** |
| [`portabilis/i-diario`](https://github.com/portabilis/i-diario) (rama `1.6`) | `AGPL-3.0` en portugués (`35.326 B`) | 🔴 **SÍ — AGPL pelada** |

⇒ 📌 **El *tier* queda reordenado por lo que de verdad decide una entrega.** 🟢 **Open edX, Moodle,
Chamilo, ILIAS e i-educar admiten un *tier* de IA propietario al lado.** 🔴 **`frappe/lms` e
`i-diario` NO, y son justo las dos que un equipo elegiría por modernas o por locales.**
⚠️ **El SIS sigue siendo el hueco que se mueve (`G1109`): `i-educar` (`GPL-2.0`, `732★`) es el único
SIS de ancla con concesión leída, y es copyleft.**

🔴 **OpenEduCat, que la pata de verticales volvió a devolver como «ERP de educación de código
abierto», NO se promueve a este *tier* en este pase:** la búsqueda devolvió **sólo material del propio
vendedor** (`openeducat.org` en siete idiomas), **ninguna página declara la licencia**, y el `LGPL`
que esta KB le atribuye por herencia de Odoo **no se ha verificado leyendo el fichero en este pase**.
**Se declara como no verificado en vez de repetirlo: `G1111-3`.**

## Pase 74 (`p1112`, 2026-12-20) — Se paga `G1111-3`: OpenEduCat es `LGPL-3.0` LEÍDA, y su fichero de licencia promete algo que no contiene

**El LMS permisivo de ancla sigue sin existir por UNDÉCIMO pase.** Lo que sí se mueve este pase es el
*tier* de ERP vertical, que llevaba desde el principio citado **por herencia**.

### `G1111-3` PAGADA — y hubo que resolver la rama para poder pagarla

🔴 **El *slug* no es el que esta KB venía insinuando y la rama no es `main` ni `master`:**

| probado | `git ls-remote --symref … HEAD` |
|---|---|
| `openeducat/openeducat` | 🔴 no resuelve |
| `openeducat/OpenEduCat` | 🔴 no resuelve |
| `openeducat/openeducat-erp` | 🔴 no resuelve |
| 🟢 `openeducat/openeducat_erp` | **`20.0`** |

🟢 **Concesión LEÍDA en `https://raw.githubusercontent.com/openeducat/openeducat_erp/20.0/LICENSE`:
`8.241 B`, `sha256₁₂ 528f84036800`, identidad `a83b8e1ea3e5`.** Texto servido:

> *OpenEduCat is published under the GNU LESSER GENERAL PUBLIC LICENSE, Version 3 (LGPLv3), as
> included below. Since the LGPL is a set of additional permissions on top of the GPL, the text of
> the GPL is included at the bottom as well.*

⇒ 🟢 **El `LGPL-3.0` que esta KB le atribuía por herencia de Odoo RESULTA CORRECTO, y a partir de hoy
está MEDIDO.** **`74-P10` acertada. La pieza se promueve al *tier* con digest.**

### 🔴🔴 PERO el fichero MIENTE sobre su propio contenido, y es un defecto jurídico real

El propio texto dice que **el texto de la GPL va incluido al final**. **No va.** Medido:

| control | resultado |
|---|---|
| tamaño total del `LICENSE` | `8.241 B` |
| tamaño de la GPL-3.0 completa, sola | `35.147 B` (medido en `moodle` y `chamilo` este mismo pase) |
| `grep -c '^ *GNU GENERAL PUBLIC LICENSE'` | 🔴 **`0`** |
| `grep -c 'TERMS AND CONDITIONS'` | 🔴 **`0`** |
| última línea del fichero | termina a mitad de la LGPL, en la cláusula de versiones futuras |

⇒ 📌 **`74-L6`: la LGPL-3.0 es, por su propio texto, un conjunto de PERMISOS ADICIONALES SOBRE LA
GPL-3.0. Un `LICENSE` que incorpora la LGPL y promete la GPL sin adjuntarla deja la concesión
INCOMPLETA POR SU PROPIA DESCRIPCIÓN.** 🟢 **Operativamente no es un bloqueo —el texto que falta es
público, canónico y está en este mismo repositorio (`35.147 B`, identidad `0366f6619935`)— pero
quien entregue a cliente debe adjuntarlo él, y conviene decirlo antes y no después.**
⚠️ **Aviso de abogado, igual que en `P747`: esto es lectura de fichero, no dictamen.**
🔎 **Detalle menor que confirma que el fichero está editado a mano y no es texto de origen: contiene
la errata `publishedunder` (sin espacio) en su cuarto párrafo.**

### Estado del *tier* LMS/SIS/ERP tras este pase

| pieza | papel | concesión **leída** | disposición comercial |
|---|---|---|---|
| [`openedx/edx-platform`](https://github.com/openedx/edx-platform) | LMS | `AGPL-3.0` **+ excepción de red** (`+616 B`) | 🟢 *tier* de IA por RPC viable — ver `P747` |
| [`moodle/moodle`](https://github.com/moodle/moodle) | LMS | `GPL-3.0` (`COPYING.txt`) | 🟡 capa externa, sin enlazar |
| [`instructure/canvas-lms`](https://github.com/instructure/canvas-lms) | LMS | `AGPL-3.0` stock, **sin excepción** | 🔴 bloqueo de red |
| [`frappe/lms`](https://github.com/frappe/lms) | LMS | `AGPL-3.0` stock, **sin excepción** | 🔴 bloqueo de red |
| [`chamilo/chamilo-lms`](https://github.com/chamilo/chamilo-lms) | LMS | `GPL-3.0` | 🟡 capa externa |
| [`openeducat/openeducat_erp`](https://github.com/openeducat/openeducat_erp) | ERP vertical (LMS+SIS) | 🟢 **`LGPL-3.0` MEDIDA** | 🟢 **la más permisiva del *tier*: módulos propios enlazables** |
| [`portabilis/i-educar`](https://github.com/portabilis/i-educar) | SIS público (BR) | 🔴 **`GPL-2.0`**, no v3 | 🟡 capa externa; **sin cláusula de red** |
| [`portabilis/i-diario`](https://github.com/portabilis/i-diario) | diario de clase (BR) | `AGPL-3.0` **en portugués** | 🔴 bloqueo de red |

🥇 **El hallazgo comercial del pase, dicho en una línea: `openeducat_erp` es, con la concesión por fin
leída, LA PIEZA MÁS PERMISIVA DE TODO EL *TIER* — `LGPL-3.0` permite módulos propietarios enlazados,
que es algo que ni Open edX con su excepción permite.** ⚠️ **Y lleva `921★` frente a los `7.733` de
Moodle: es la pieza infravalorada del plano, no la popular.**

### 🔴 Por qué «el LMS permisivo de ancla no existe» ha dejado de ser la pregunta útil

**Décimo pase consecutivo buscándolo y undécimo sin encontrarlo.** 📌 **Este pase propone RETIRAR la
búsqueda: `74-L6` más `P747` muestran que la pregunta accionable no es «¿hay un LMS MIT?» sino
«¿qué permite EXACTAMENTE el fichero de ESTE LMS?» — y esa sí tiene respuesta distinta para cada una
de las ocho piezas de la tabla de arriba.** **Se declara como propuesta, no como decisión tomada.**

## Pase 75 (`p1113`, 2026-12-21) — El LMS permisivo de ancla sigue sin existir por UNDÉCIMO pase, y la pata obligatoria vuelve a aplanar Sakai en la misma dirección de siempre

🔴 **Undécimo pase consecutivo sin un LMS permisivo a escala de ancla.** La pata vertical obligatoria
(`open source platform education LMS SIS ERP MIT Apache`) devolvió **el *tier* establecido, sin una
sola pieza nueva**: Open edX `AGPL-3.0`, Moodle `GPL`, Chamilo `GPL-3.0`, Canvas `AGPL-3.0`
(núcleo abierto, SaaS comercial), Sakai, OpenEduCat `LGPL-3.0`, openSIS Community.
🔵 **Ningún LMS MIT o Apache por encima de `1.000★` fue nombrado por ninguna fuente de la pata.**

🔴 **Y el aplanamiento de Sakai reaparece por CUARTA vez, con la misma dirección.** Una fuente de
esta pata vuelve a listar Sakai como **«Apache 2.0»**; Sakai es **`ECL-2.0`** (Apache-2.0 con
cláusula de patentes orientada a educación). 🟢 **Esta vez la propia fuente se corrige a sí misma en
la misma página** («verify the exact license before relying on it»), lo cual es nuevo y se anota a
su favor. 📌 **Pero el patrón de `p941` se confirma otra vez: cuando una fuente secundaria aplana
una licencia de este *tier*, redondea hacia LO MÁS PERMISIVO.** Ver la puerta de admisión `P58`.

🔴🔴 **Y aquí está el contraste que hace este pase distinto, porque la MISMA dirección NO se sostiene
un nivel más abajo.** Medido sobre los `11` repositorios iberófonos de `G1111-2`, el aplanamiento
va hacia **lo RESTRICTIVO**: de «sin concesión» a GPL-3.0, y de «sin concesión» a un acuerdo
**propietario de Sun** (ver `75-L2`, clase `CONCESIÓN VENDIDA`).
⇒ 📌 **La regla «siempre redondea hacia lo permisivo» era una regla sobre las FUENTES SECUNDARIAS de
plataforma, no sobre el aplanamiento en general. Donde el error lo comete un INSTRUMENTO que lee
ficheros, el signo depende de qué fichero vendorizado encuentre.** **Las dos direcciones hacen daño
opuesto y las dos están ahora medidas en esta KB.**

| dirección del aplanamiento | dónde se midió | qué le pasa al estudio |
|---|---|---|
| hacia **lo permisivo** | fuentes secundarias sobre Sakai, Chamilo, Open edX (`p939`, `p941`, y este pase) | 🔴 construye sobre algo que la licencia no permite |
| hacia **lo restrictivo** | barrido por nombre sobre concesiones vendorizadas (`p1113`) | 🔴 **descarta algo que sí podía reutilizar** |

🟢 **La disposición comercial de este fichero NO cambia y la recomendación sigue siendo la misma:**
mantener la capa de IA **fuera** del proceso del LMS e integrar por frontera de servicio LTI/REST,
de modo que la obligación copyleft se quede en la plataforma (`P497` etapa 3). **Y la pieza más
permisiva del *tier* sigue siendo OpenEduCat `LGPL-3.0`, que permite módulos propietarios
ENLAZADOS** — ni Open edX con su excepción de red llega a eso (`P754`).

## Pase 76 (`p1114`, 2026-12-21) — Plataformas verticales: la capa de registro es copyleft y la capa agentica es permisiva, y conviene no mezclarlas

| plataforma | repo | concesión | procedencia | papel en una propuesta |
|---|---|---|---|---|
| **Moodle** | https://github.com/moodle/moodle | **GPL-3.0** (`35.147 B`, `COPYING.txt@master`) | 🟢 LEÍDA | LMS más desplegado del mundo: **sistema de registro**, se despliega aparte |
| **ILIAS** | https://github.com/ILIAS-eLearning/ILIAS | **GPL-3.0** (`35.147 B`, `LICENSE@release_11`) | 🟢 LEÍDA | LMS con fuerte implantación en EMEA (sector público DE/AT/CH) |
| **Open edX** | https://github.com/openedx/edx-platform | AGPL-3.0 | 🔵 heredada de pases previos de esta KB | MOOC a escala; 🔴 **AGPL: copyleft DE RED, el más exigente para SaaS** |
| **Sakai** | https://github.com/sakaiproject/sakai | Apache-2.0 | 🔵 heredada / por releer | 🟢 **el único LMS de peso con licencia PERMISIVA** — candidato preferente si el entregable es cerrado |
| **OpenEduCat** | https://github.com/OpenEduCat/openeducat_erp | LGPL-3.0 | 🔵 heredada | **LMS + SIS + cuotas sobre Odoo**: la pieza ERP-ish del sector |
| **H5P** | https://github.com/Lumieducation/H5P-Nodejs-library | GPL-3.0 (`35.146 B`) | 🟢 LEÍDA | contenido interactivo embebible en Moodle/edX |
| **Gibbon** | https://github.com/GibbonEdu/core | GPL-3.0 (`35.121 B`) | 🟢 LEÍDA | SIS escolar ligero |
| **Companion-Space** | https://github.com/Johnson-Durui/Companion-Space | **Apache-2.0** (`11.357 B`) | 🟢 LEÍDA | 🥇 **la capa AGENTICA permisiva que faltaba**: RAG sobre material propio + FSRS |

🟢 **`8` filas, `8` repos reales. `4` concesiones leídas en bytes en ESTE pase; las `4` heredadas van
marcadas como heredadas y no se presentan como medidas hoy.**

### 📌 La receta vertical que sale de esta tabla, y por qué es distinta de la del pase anterior

**El eje útil NO es «qué LMS es mejor», es DÓNDE CAE LA FRONTERA DE LICENCIA.**

- **Capa de registro (alumnos, matrícula, notas, cumplimiento):** `Moodle` o `ILIAS`, **GPL-3.0,
  desplegada como servicio propio**. El copyleft se queda ahí y no toca el entregable.
- **Capa agentica (tutoría, generación, repaso):** `Companion-Space` (Apache-2.0) o `Sakai`-side
  tooling, **permisiva, es la que se personaliza y se entrega**.
- **Frontera:** API/LTI entre las dos. 🔴 **Si la capa agentica se compila dentro del artefacto GPL,
  el entregable hereda GPL-3.0.** Es la decisión que hay que tomar en la semana 1, no en la auditoría.

🔴 **Y una corrección de rumbo para esta KB:** durante varios pases esta estantería recomendó Open edX
por capacidad. **Con la frontera arriba explícita, `Open edX` (AGPL) es la PEOR opción cuando el
cliente quiere SaaS cerrado, y `Sakai` (Apache-2.0) es la que nadie estaba mirando.**
🔵 **`G1114-7`: la concesión de `Sakai` y `Open edX` NO se releyó en bytes en este pase.** Se marcan
como heredadas, y **releerlas es trabajo barato para el `p1115`** — `curl` a dos ficheros.

## Pase 77 (`p1115`, 2026-12-21) — El LMS permisivo de ancla NO EXISTE, y esta vez no es por décimosegunda vez: es porque el que creíamos permisivo nunca lo fue

🔴 **Se paga `G1114-7` y el resultado DESTRUYE la recomendación que esta estantería venía haciendo.**
El `p1114` cerró pidiendo releer en bytes la concesión de `Sakai` y `Open edX` — «trabajo barato para
el `p1115`, `curl` a dos ficheros». Se hizo, costó dos peticiones, y **las dos respuestas cambian la
tabla**.

| Plataforma | Repo | SPDX LEÍDO | Bytes | Digest norm. | Veredicto de arquitectura |
|---|---|---|---|---|---|
| **Moodle** | https://github.com/moodle/moodle | `GPL-3.0` | `35.147` | `fa13086d743e` | capa de REGISTRO, desplegada aparte |
| **ILIAS** | https://github.com/ILIAS-eLearning/ILIAS | `GPL-3.0` | `35.147` | `fa13086d743e` | capa de REGISTRO, perfil europeo |
| **Open edX** | https://github.com/openedx/edx-platform | `AGPL-3.0` **+ `615 B`** | `35.136` | `e6d9b0aae75f` ⚠️ | 🥇 **REVALORIZADA: lleva carve-out RPC explícito** |
| **Sakai** | https://github.com/sakaiproject/sakai | 🔴 **`ECL-2.0`** | `11.120` | `39cd7a8d5001` | 🔴 **NO es `Apache-2.0`. Nunca lo fue.** |
| **OpenEduCat** | https://github.com/OpenEduCat/openeducat_erp | `LGPL-3.0` | heredada `p1112` | — | LMS + SIS + cuotas sobre Odoo |
| **H5P** | https://github.com/Lumieducation/H5P-Nodejs-library | `GPL-3.0` | `35.146` | `fa13086d743e` | contenido interactivo embebible |
| **Gibbon** | https://github.com/GibbonEdu/core | `GPL-3.0` | `35.121` | `fa13086d743e` | SIS escolar ligero |
| **Companion-Space** | https://github.com/Johnson-Durui/Companion-Space | `Apache-2.0` | `11.357` | `09ae9bf1886f` | 🔴 **capa agentica permisiva — PERO ver profundidad** |

🟢 **`8` filas, `8` repos reales. `6` concesiones leídas en bytes HOY; `1` heredada marcada como tal;
`1` (`OpenEduCat`) sin releer y declarada.**

### 🔴🔴🔴 `Sakai`: once pases recomendando una licencia que su proveedor de datos nunca afirmó

El fichero empieza, literalmente, por: **`Educational Community License, Version 2.0 (ECL-2.0)`**, y
su línea 9 dice que **«la `ECL` consiste en la licencia `Apache` 2.0 … »** con el párrafo de patentes
REESCRITO para contribuciones hechas por personal de **una institución u organización** (líneas
96–99). **Y `gh api` de GitHub devuelve `license.spdx_id = "ECL-2.0"` — correcto.**

⇒ 📌 **`77-L1`, y es incómoda: el defecto NO fue de GitHub. Fue de esta KB, que escribió
`Apache-2.0 | 🔵 heredada` y lo arrastró sin re-medir mientras lo ascendía a «el único LMS de peso con
licencia PERMISIVA — candidato preferente si el entregable es cerrado».** El `p1114` generalizó que
«la etiqueta SPDX de GitHub no es citable para una decisión de reutilización»; **en el caso de más
consecuencia de toda la estantería, la etiqueta de GitHub era la única fuente CORRECTA, y la nuestra
la equivocada.**

🔵 **¿Qué cambia en la práctica? Menos de lo que asusta, y conviene decirlo sin dramatizar.** `ECL-2.0`
es permisiva, aprobada por OSI y compatible con entregable cerrado: **`Sakai` sigue siendo usable.**
Lo que cambia es que **hay que nombrarla bien en el expediente de cumplimiento del cliente**, porque
su cláusula de patentes no es la de `Apache-2.0` y un auditor que busque «Apache» no la encontrará.

### 🔴🔴 `Companion-Space`: la capa agentica que esta KB recomendó, auditada en PROFUNDIDAD por fin (`G1114-6`)

`git clone --depth 1` + `ls-tree -r`: **`2.410` ficheros, `8` ficheros de licencia** — y el `NOTICE`
de la raíz remite a un registro de activos que dice, con todas las letras:

> *«This directory is **outside the source-code Apache-2.0 license grant**.»*

**`assets/avatars/LICENSES.md` mide `310.083 B` y cataloga `1.058` activos:**

| Régimen | Filas | ¿Redistribuible? |
|---|---|---|
| `Apache-2.0` | **571** | 🟢 `allow_redistribution: true` |
| `Google AI Terms` | **308** | 🔴 `allow_redistribution: false` |
| `MiniMax H3 Community License` | **124** | 🔴 mayoritariamente `false` |
| `See pack manifest` | **52** | ⚠️ indeterminado sin abrir el manifiesto |
| `Microsoft Azure/Edge TTS Terms` | **3** | 🔴 `false` |

🔴 **Censo exacto del flag: `487` × `allow_redistribution: false` frente a `571` × `true`. El
`46,0 %` de los activos de la pieza agentica estrella NO puede redistribuirse.**

⇒ 📌 **`77-L8`: `77-P8` predijo que `Companion-Space` no tendría un segundo fichero de licencia.
FALLÓ, y falló en la dirección peligrosa — tiene ocho, uno de ellos un registro de 310 KB que excluye
explícitamente un directorio entero del permiso Apache.** 🟢 **Lo honroso del repo: lo DOCUMENTA él
mismo, campo por campo, con generador y procedencia. No esconde nada; éramos nosotros los que no
miramos.**

### 📌 La receta vertical corregida, y las DOS fronteras que ahora hay que dibujar

El `p1114` dejó una sola frontera (registro copyleft ↔ agentico permisivo). **Son dos, y la segunda
es la que muerde:**

1. **Frontera de CÓDIGO — sin cambios de fondo.** `Moodle`/`ILIAS` (`GPL-3.0`) o `Open edX`
   (`AGPL-3.0`) como sistema de registro **desplegado aparte**; la capa agentica permisiva
   (`Companion-Space`, `ai-shifu`, `teacher-to-skills`, los tres `Apache-2.0` **canónicos
   verificados**) hablándole por API/LTI.
   🥇 **NOVEDAD: con el carve-out RPC leído, `Open edX` deja de ser la peor opción para SaaS cerrado y
   pasa a ser la ÚNICA de las tres cuyo titular ha escrito por qué el RPC no contamina.**
2. 🔴 **Frontera de ACTIVOS — nueva, y no estaba en ningún pase anterior.** Iconos, avatares, clips,
   fuentes y voces **no viajan con la licencia del código**. `Companion-Space` tiene `487` activos no
   redistribuibles; `DeepTutor` tiene un directorio `CC BY-NC 4.0`. **Regla operativa: el entregable
   se arma con el código de estos repos y con activos PROPIOS o de licencia verificada, nunca con los
   del repo por defecto.**

🔵 **Coste real de aplicar la regla 2: bajo.** Son iconos y avatares sustituibles. **El coste de NO
aplicarla es una cláusula no comercial dentro de un entregable facturado**, y eso no se arregla en la
auditoría.

## Pase 78 (`p1116`, 2026-12-21) — El LMS permisivo de ancla SIGUE sin existir (decimotercer pase), y ahora se sabe que la capa de registro es además la que esconde lo propietario

🟢 **Plataformas verticales reales, con la concesión de raíz LEÍDA EN BYTES y la auditoría del ÁRBOL al
lado.** Esta es la primera vez que esta tabla distingue las dos cosas.

| Plataforma | Qué es | Repo | Concesión de RAÍZ | Árbol auditado | Restricción OCULTA |
|---|---|---|---|---|---|
| `Moodle` | LMS de referencia mundial (~`200.000` sitios activos) | https://github.com/moodle/moodle | `GPL-3.0` (`COPYING.txt`, `35.147 B`) | 🟢 `68.814` ficheros | 🟢 no (`102` concesiones, `6` familias) |
| `Open edX` | plataforma MOOC de referencia (MIT + Harvard) | https://github.com/openedx/edx-platform | `AGPL-3.0` + excepción de red de `615 B` | 🟢 `9.079` ficheros | 🟢 no (`21` concesiones, `6` familias) |
| `Sakai` | LMS universitario | https://github.com/sakaiproject/sakai | `ECL-2.0` (**no `Apache-2.0`**, `p1115`) | 🟢 `18.580` ficheros | 🔴 **SÍ — `4` contratos binarios de Sun** |
| `ILIAS` | LMS europeo orientado a cumplimiento | https://github.com/ILIAS-eLearning/ILIAS | `GPL-3.0` (`35.147 B`) | 🟢 `17.117` ficheros | 🟢 no — pero `0,41` concesiones/millar, **el último de los `8`** |
| `Chamilo` | LMS centrado en facilidad de uso y accesibilidad | https://github.com/chamilo/chamilo-lms | `GPL-3.0` (`35.147 B`, `8ceb4b9ee5ad`) | ⚪ no auditado este pase | ⚪ indeterminado |
| `Koha` | sistema integrado de biblioteca (ILS) | https://github.com/Koha-Community/Koha | `GPL-3.0` (`35.151 B`, `e79e9c8a0c85`) | ⚪ no auditado (**es un *mirror***) | ⚪ indeterminado |
| `Gibbon` | SIS escolar ligero | https://github.com/GibbonEdu/core | `GPL-3.0` | 🟢 `3.853` ficheros | 🟢 no (`6` concesiones, `4` familias) |
| `H5P` (Nodejs) | contenido interactivo embebible | https://github.com/Lumieducation/H5P-Nodejs-library | `GPL-3.0` | 🟢 `913` ficheros | 🟢 no (`3` concesiones, `1` familia) |

🟢 **`8` filas, `8` repos reales, `8` concesiones de raíz establecidas, `6` árboles auditados en
profundidad, `2` declarados como indeterminados. `0` filas de ejemplo.**

### 🔴 DECIMOTERCER pase sin LMS permisivo de ancla, y esta vez con el censo cerrado para probarlo

**De las `8` plataformas verticales, `8` son copyleft**: `6` × `GPL-3.0`, `1` × `AGPL-3.0`,
`1` × `ECL-2.0` (la única permisiva, y es la que esconde lo propietario). **No existe en este censo un
LMS o SIS de adopción seria bajo `MIT`, `Apache-2.0` o `BSD`.** 🔵 **Ya no se promete buscarlo otra vez:
trece pases es evidencia suficiente de que la capa de plataforma educativa es copyleft por norma, y el
patrón de composición tiene que asumirlo en vez de esperar que cambie.**

### 🥇 El hallazgo que reordena la recomendación de arquitectura

El `p1114` escribió que «la capa de registro es copyleft y la capa agéntica es permisiva, y conviene no
mezclarlas». **Este pase añade el dato que faltaba y que cambia el motivo:** la capa de registro no es
sólo copyleft — **es la que acumula concesiones de terceros**, hasta `170` ficheros y `6` familias en
`Sakai`, incluidos `4` contratos propietarios. La capa agéntica (`tutor-gpt`, `ChatTutor`, `studyai`,
`OpenTutor`) tiene **`1` sola familia y `1` solo fichero** cada una.
⇒ 📌 **`78-L6`: la razón para no mezclar las capas no es la incompatibilidad de concesiones, es la
ASIMETRÍA DE DILIGENCIA. Auditar un tutor permisivo cuesta leer un fichero; auditar el LMS que lo aloja
cuesta clasificar ciento setenta.** 🔵 **Eso es una cifra de PRESUPUESTO para una fase de *due
diligence*, y es lo que hay que decirle al cliente antes de prometer plazos.**

### 🔵 Lo que esto significa para un encargo con `Sakai` de por medio

**No es un veto.** Es un orden de trabajo: (1) confirmar si los `4` artefactos de Sun siguen en el
*build* actual o son residuo histórico del árbol; (2) si siguen, sustituirlos por las implementaciones
de Jakarta EE, que son `EPL-2.0`/`Apache-2.0`; (3) documentar la sustitución antes de firmar.
🔴 **Los tres pasos los tiene que validar asesoría legal: esta KB lee ficheros, no da asesoría.**

## Pase 79 (`p1117`, 2026-12-21) — 🥇🥇🥇 LOS `4` CONTRATOS DE SUN DE `Sakai` SON RESIDUO DEL ÁRBOL: `0` DE `4` ESTÁN EN EL *BUILD*, Y EL HALLAZGO DEL `p1116` SE DEGRADA A «DOCUMENTA UN ÁRBOL»

🟢 **El censo de plataformas verticales queda CERRADO: `10` de `10` árboles auditados en profundidad**
(`8` en el `p1116`, los `2` indeterminados en éste). La tabla sustituye las dos filas `⚪` del `p1116`.

| Plataforma | Qué es | Repo | ★ | Concesión de RAÍZ | Árbol auditado | Restricción OCULTA |
|---|---|---|---|---|---|---|
| `Moodle` | LMS de referencia mundial | https://github.com/moodle/moodle | `7.733` | `GPL-3.0` (`COPYING.txt`, `35.147 B`) | 🟢 `68.814` ficheros | 🟢 no |
| `Open edX` | plataforma MOOC de referencia | https://github.com/openedx/edx-platform | — | `AGPL-3.0` + excepción de red `615 B` | 🟢 `9.079` ficheros | 🟢 no |
| `Sakai` | LMS universitario | https://github.com/sakaiproject/sakai | `1.249` | `ECL-2.0` (no `Apache-2.0`, `p1115`) | 🟢 `18.580` ficheros | 🟡 **`4` contratos de Sun EN EL ÁRBOL, `0` EN EL *BUILD*** |
| `ILIAS` | LMS europeo orientado a cumplimiento | https://github.com/ILIAS-eLearning/ILIAS | — | `GPL-3.0` (`35.147 B`) | 🟢 `17.117` ficheros | 🟢 no |
| `Chamilo` | LMS centrado en facilidad de uso y accesibilidad | https://github.com/chamilo/chamilo-lms | `1.062` | `GPL-3.0` (`35.147 B`, `8ceb4b9ee5ad`) | 🟢 **`14.472` ficheros** | 🔴 **SÍ — cabecera NO COMERCIAL en `chat.js`, encolada en ejecución** |
| `Koha` | sistema integrado de biblioteca (ILS) | https://github.com/Koha-Community/Koha | `602` | `GPL-3.0` (`35.151 B`, `e79e9c8a0c85`) | 🟢 **`8.598` ficheros** | 🟢 **no** |
| `Gibbon` | SIS escolar ligero | https://github.com/GibbonEdu/core | — | `GPL-3.0` | 🟢 `3.853` ficheros | 🟢 no |
| `H5P` (Nodejs) | contenido interactivo embebible | https://github.com/Lumieducation/H5P-Nodejs-library | — | `GPL-3.0` | 🟢 `913` ficheros | 🟢 no |

🟢 **`8` filas, `8` repos reales, `8` concesiones de raíz establecidas, `8` árboles auditados,
`0` indeterminados, `0` filas de ejemplo.**

### 🥇🥇🥇 `Sakai`: la pregunta que decidía si bloquea o sólo documenta, RESUELTA Y EN LA DIRECCIÓN BUENA

El `p1116` dejó escrito el orden de trabajo: *«(1) confirmar si los `4` artefactos de Sun siguen en el
*build* actual o son residuo histórico del árbol»*. **Se ha hecho, sobre los `449` `pom.xml` del árbol
clonado.**

| `artifactId` de Sun (contrato binario en `licenses/`) | ¿En algún `pom.xml`? | Qué hay hoy en su lugar |
|---|---|---|
| `servlet` (`servlet.license.txt`, `12.816 B`) | 🟢 **`0` de `449`** | `jakarta.servlet-api` × **`183`** |
| `activation` (`activation.license.txt`, `10.760 B`) | 🟢 **`0` de `449`** | `jakarta.activation-api` × **`16`** |
| `jta` (`jta.license.txt`, `9.830 B`) | 🟢 **`0` de `449`** — y el token `jta` da **`0` apariciones en todo el volcado** | nada: la dependencia desapareció |
| `jdbc2_0-stdext` (`jdbc2_0-stdext.license.txt`, `7.934 B`) | 🟢 **`0` de `449`** | `spring-jdbc` × `15`, `ojdbc17` × `1` |

🟢 **Los `4` ficheros de licencia SIGUEN en el árbol** (`ls-tree` los encuentra, `1` cada uno), **pero
ninguno de los `4` artefactos se resuelve ya.** `Sakai` **ya hizo** la migración a Jakarta EE que el
`p1116` prescribía como paso (2).

⇒ 🔴 **`79-P13` es un FALLO DECLARADO de mi sobre: predije `≥ 1` en el *build* y son `0`.** Y el sobre
escribió por adelantado qué hacer con ese resultado, así que se hace con esas palabras:
📌 **el hallazgo del `p1116` sobre `Sakai` pasa de «bloquea un encargo» a «documenta un árbol».**
🔵 **Para un encargo esto es la buena noticia: `Sakai` NO necesita el orden de trabajo de tres pasos que
el `p1116` escribió. Necesita una nota de que `licenses/` conserva contratos de dependencias ya
sustituidas, y nada más.** 🔴 **Lo sigue teniendo que validar asesoría legal: esta KB lee ficheros.**

⚠️ **Lo único del espacio de nombres de Sun que QUEDA en el *build*:
`com.sun.istack:istack-commons-runtime:4.1.1`.** 🔵 **No es uno de los `4` contratos: `istack-commons`
se mantiene hoy bajo el paraguas EE4J de la Fundación Eclipse. Se nombra para que nadie lo descubra
después y crea que se ocultó.** ⚠️ **Su concesión NO se ha leído en bytes en este pase** (`G1117-4`).

### 🔴 Y el relevo: el que bloquea ahora es `Chamilo`, no `Sakai`

**La tabla cambia de riesgo, no lo pierde.** `Sakai` se despeja y `Chamilo` se complica: su raíz es
`GPL-3.0` pero embarca `chat/js/chat.js` con *«may be used for non-commercial purposes only»*, y el
fichero **se encola en ejecución** desde `template.lib.php:489` y `:657`.
🔵 **Orden de trabajo para un encargo con `Chamilo` de por medio:** (1) comprobar si el módulo de chat
está activado en el despliegue del cliente —el fichero se encola sólo en esas dos ramas—; (2) si lo
está, sustituir el componente de chat o adquirir la licencia comercial que el propio encabezado ofrece
(`anant.garg@inscripts.com`); (3) documentarlo antes de firmar. 🔴 **Igual que con `Sakai`: los tres
pasos los valida asesoría legal.**

### 🔴 DECIMOCUARTO pase sin LMS permisivo de ancla — y ya no se busca

`8` de `8` plataformas siguen siendo copyleft: `6` × `GPL-3.0`, `1` × `AGPL-3.0`, `1` × `ECL-2.0`.
🔵 **El `p1116` dejó de prometer que buscaría otro; este pase no lo reabre.** Lo que SÍ añade es que
**la única permisiva del censo (`Sakai`, `ECL-2.0`) ya no es la que esconde lo propietario** — y eso
invierte la lectura del `p1116`: **la asimetría de diligencia (`78-L6`) sigue en pie como cifra de
presupuesto, pero la correlación «permisiva ⇒ esconde contratos» era de `n = 1` y acaba de caerse.**

## Pase 80 (`p1118`, 2026-12-21) — 🥇🥇 El LMS permisivo de ancla SIGUE sin existir (decimocuarto pase), y este pase añade la razón de ingeniería que faltaba: la capa de ASSETS puede ser más restrictiva que el código, y encima por TERRITORIO

🔵 **La medición de siempre, repetida y no heredada:** de los `10` núcleos verticales auditados,
**`0` son `MIT`, `Apache-2.0` o `BSD`**. El reparto medido es `GPL-3.0` (`moodle`, `chamilo`, `Koha`,
`GibbonEdu`), `AGPL-3.0` (`openedx`, `H5P`, `ChatTutor`, `tutor-gpt`), `GPL-2.0`/`AGPL-3.0` (`ILIAS`)
y `ECL-2.0` (`sakai`, la única del conjunto que es permisiva de verdad —derivada de `Apache-2.0`—
**y la única con restricción embarcada documentada**).
⇒ 🔴 **Decimocuarto pase consecutivo sin ancla permisiva. No es una laguna del censo: es la forma del
mercado, y a estas alturas repetirlo sin añadir nada sería relleno. Lo que este pase añade es otra
cosa.**

### 🥇🥇🥇 Lo nuevo: en la capa agentica, la licencia puede depender de la JURISDICCIÓN DEL CLIENTE

Hasta el `p1117` esta sección razonaba sobre **una** dimensión de riesgo: la familia de la licencia
del código (copyleft vs permisiva). `Companion-Space` obliga a añadir una segunda, y es de otra
naturaleza:

| Capa del artefacto | Qué gobierna | Instrumento que lo ve | Riesgo típico |
|---|---|---|---|
| Código fuente | la familia de la licencia | `LICENSE` en la raíz; campo de la API | copyleft que contamina el entregable |
| Dependencias | el cierre transitivo | manifiestos (`pom.xml`, `package.json`, `requirements.txt`) | una dependencia más restrictiva que la raíz |
| Ficheros embarcados en el árbol | cabeceras de terceros | censo por CONTENIDO | 🔴 `chamilo`: cláusula no comercial de 2009 |
| **Assets generados por modelo** | **los términos del MODELO que los generó** | **catálogo de assets del propio repo** | 🔴🔴 **no redistribuible, y EXCLUIDO POR TERRITORIO** |

🔴 **El caso medido:** `Johnson-Durui/Companion-Space` es `Apache-2.0` en el código y embarca `124`
clips bajo **MiniMax H3 Community License, que excluye UE, Reino Unido, Corea y EE. UU.**, más `308`
bajo Google AI Terms y `3` de Azure/Edge TTS, todos `allow_redistribution: false`.
⇒ **Un encargo EMEA o norteamericano no puede redistribuir esos assets; uno LATAM o de buena parte de
APAC, sí.** 🟢 **El proyecto lo documenta correctamente en su `NOTICE`: el fallo está en quien lee el
campo de licencia de la API y cree que describe el artefacto entero.**

### Lo que esto cambia en la oferta, concretamente

🟢 **La capa de assets es la MÁS fácil de sustituir y la que más riesgo concentra.** Un tutor con
avatar no necesita *esos* avatares: necesita *un* avatar. ⇒ **El patrón de entrega pasa a ser
«adopta el código, regenera los assets»**, y eso es un entregable con alcance cerrado:
inventario de assets por régimen, sustitución de los `487` no redistribuibles por material propio o
`CC0`, y un expediente de procedencia por fichero. 🔵 **El propio `Companion-Space` enseña el formato
del expediente: una tabla por asset con generador, autor, términos y `allow_redistribution`.
Es copiable como plantilla aunque sus assets no lo sean.**

### Plataformas verticales reales, con su estado medido (sin filas de ejemplo)

| Plataforma | Qué es | Repo | Licencia | Personalizable con IA encima |
|---|---|---|---|---|
| Moodle | LMS, el de más instalaciones del mundo | `github.com/moodle/moodle` | `GPL-3.0` | 🟢 sí, vía plugin; el núcleo no se toca |
| Open edX | LMS de escala universitaria (origen MIT/Harvard) | `github.com/openedx/edx-platform` | `AGPL-3.0` | 🟢 sí, vía XBlock y plugin de LMS |
| Chamilo | LMS con implantación fuerte en LATAM | `github.com/chamilo/chamilo-lms` | `GPL-3.0` | 🟡 sí, **pero audita `chat/js/chat.js` antes** |
| Sakai | LMS de consorcio universitario | `github.com/sakaiproject/sakai` | `ECL-2.0` | 🟢 sí; la única base permisiva del conjunto |
| ILIAS | LMS de referencia del sector público germanófono | `github.com/ILIAS-eLearning/ILIAS` | `GPL-2.0`/`AGPL-3.0` | 🟢 sí |
| Gibbon | SIS / ERP escolar K-12 | `github.com/GibbonEdu/core` | `GPL-3.0` | 🟢 sí |
| Koha | ILS de biblioteca académica | `github.com/Koha-Community/Koha` | `GPL-3.0` | 🟢 sí, vía plugin Perl |
| H5P (Node) | motor de contenido interactivo embebible | `github.com/Lumieducation/H5P-Nodejs-library` | `AGPL-3.0` | 🟢 sí; es la capa de contenido de Moodle y Open edX |

## Pase 81 (`p1119`, 2026-12-21) — 🥇🥇🥇 `G1118-2` ADJUDICADA, Y LA LECTURA «CONSERVADORA» DEL `p1118` ERA LA EQUIVOCADA: LO QUE RESUELVE UNA CONTRADICCIÓN DE LICENCIA ES UN *TEST*, NO UN FICHERO DE LICENCIA

🔒 **Sobre sellado antes de medir: `8.167 B`, `sha256_12 c725177bfb80`, `2026-12-21T06:35:34Z`.**

### 🥇🥇🥇 El `p1118` declaró `52` assets INDETERMINADOS. No lo están, y el árbitro estaba en `services/api/tests/`

El `p1118` encontró que el índice `assets/avatars/LICENSES.md` de `Johnson-Durui/Companion-Space`
marca `allow_redistribution: false` sobre `52` assets mientras que `4` `manifest.json` dicen `true`
sobre los MISMOS ficheros, y concluyó: *«son INDETERMINADOS, y la lectura conservadora (`false`) es
la que gobierna un encargo»*. **Este pase leyó un fichero que ningún pase anterior había mirado:**

**`services/api/tests/test_avatar_asset_licenses.py` (`3.696 B`) — un test de CI que el propio
proyecto ejecuta en cada commit.** Lo que ASEVERA, literal:

- `assert active_files <= rows.keys()` — **todo asset activo tiene que estar registrado** en el índice.
- Si el GENERADOR de un asset casa `"minimax h3"` ⇒ `assert "allow_redistribution: false" in redist_col`.
- Si el generador de un `manifest.json` casa `"minimax h3"` ⇒ `assert lic.get("allow_redistribution") is False`.

🥇🥇🥇 **El proyecto NO tiene dos fuentes que se contradicen: tiene UNA regla, aplicada por
GENERADOR, y verificada por máquina.** Los `4` packs que dicen `true` (`tutor-panda`, `tutor-rabbit`,
`tutor-hero`, `tutor-robot`) son los **«Four Original Layered Puppets», declarados Apache-2.0** en
`assets/THIRD_PARTY_NOTICES.md`, con **cero fotogramas derivados de MiniMax**. Los `false` son los
derivados de MiniMax H3 y de Google Flow Omni. **Describen conjuntos DISTINTOS de ficheros.**

🔴 **⇒ `G1118-2` NO era una contradicción, y la «lectura conservadora» habría tirado `52` assets
`Apache-2.0` perfectamente redistribuibles.** El error es caro en la dirección que no se suele
vigilar: **un falso NEGATIVO de reutilización, que no rompe nada y por eso nadie lo audita.**
📌 **`81-L8`: cuando dos fuentes de licencia DEL MISMO repositorio parecen discrepar, el árbitro no
es la más restrictiva — es la INVARIANTE QUE EL PROYECTO VERIFICA EN CI, porque es la única que
alguien paga por mantener cierta en cada commit. En `81` pases esta KB nunca había buscado la
respuesta a una pregunta de licencia en el directorio de tests.**

### 🥇🥇 Y la restricción territorial de `80-L3` tiene INTERRUPTOR, documentado y con nombre

`assets/THIRD_PARTY_NOTICES.md` (`15.786 B`, leído entero) documenta la cláusula con una precisión
que el `p1118` no había alcanzado, **y además la salida de ingeniería**:

| Familia de assets | Generador | Licencia | Redistribuible | Restricción territorial |
|---|---|---|---|---|
| `297` clips `.mp4` + `11` atlas de visemas | **Google Flow Omni 1.2 Flash** | **Google AI Terms**, NO Apache-2.0 | `false` | **ninguna** |
| `4` packs `.webm` + `12` WAV de referencia de voz | **MiniMax H3-Base** local | **MiniMax H3 Community License (2026-08-02)** | `false` | 🔴 **Sección V.4: excluidos UE, Reino Unido, Corea del Sur y EE. UU.** |
| Retratos ancla y *stills* de expresión | OpenAI Images 2.6 / Gemini Nano Banana 3 | **Apache-2.0** | `true` | ninguna |
| `4` *layered puppets* + rig 2.5D | originales del proyecto | **Apache-2.0** | `true` | ninguna |
| Fuentes `Geist`, `Noto Sans SC` | — | **SIL OFL 1.1** | — | ninguna |

🟢 **EL INTERRUPTOR: `scripts/build-portable.ps1 -ExcludeVideoClips`** — documentado en el propio
`THIRD_PARTY_NOTICES.md` como la forma de *«omit all restricted video clips and voice references
cleanly while running built-in tutors on Apache-2.0 portraits, stills, and layered puppets»*.
🥇🥇 ⇒ 📌 **`81-L9` AFINA `80-L3` en vez de repetirlo: la región no es una propiedad del
REPOSITORIO, es una propiedad del ARTEFACTO QUE CONSTRUYES. El mismo árbol produce un entregable
inutilizable en EMEA y Norteamérica y otro perfectamente utilizable, y lo que los separa es UNA
BANDERA DE COMPILACIÓN. Para un encargo la pregunta deja de ser «¿podemos usar este repo en la UE?»
y pasa a ser «¿con qué bandera lo compilamos, y quién lo verifica en el *pipeline*?».**
🔴 **Y la restricción `V.3` NO tiene interruptor: los `12` WAV de voz no pueden usarse para
entrenar ni afinar ningún modelo, se compile como se compile. Esa sí es dura.**

### El LMS permisivo de ancla SIGUE sin existir — decimoquinto pase, y la cifra no se mueve

🔴 **Censo heredado y RE-DECLARADO, no re-medido este pase** (se dice cuál es cuál):

| Plataforma | Licencia | Permisiva para Globant | Nota |
|---|---|---|---|
| **Moodle** | **GPL-3.0** | 🔴 no | el más desplegado del mundo; cifras de sitios y usuarios **en conflicto entre fuentes** (`~200.000` sitios / `350 M+` usuarios frente a `>150.000` / `>400 M`) ⇒ **no se cita ninguna como verificada** |
| **Sakai** (Apereo) | 🟢 **Apache-2.0** | 🟢 **sí** | **el único LMS de ancla con licencia permisiva**, y el `p1117` ya midió que sus `4` contratos de Sun son residuo del árbol y `0` de `4` están en el *build* |
| **Open edX** | **AGPL-3.0** | 🔴 no | origen MIT/Harvard, pero hoy copyleft de red |
| **Canvas LMS** | **AGPL-3.0** + SaaS comercial | 🔴 no | doble licencia; autoalojarlo es notablemente más complejo que Moodle |
| **ILIAS** | **GPL-3.0** | 🔴 no | — |
| **Chamilo** | **GPL-3.0** | 🔴 no | y el `p1117` midió que **embarca una cabecera «non-commercial only» que el *framework* encola** |
| **OpenEduCat** | **LGPL-3.0** | 🟡 parcial | el único que une LMS + SIS sobre una sola base de datos |

🔴 **Ninguna de estas licencias se ha re-leído en bytes en ESTE pase: son herencia de los pases
`p1104`–`p1118` y se marcan como tal.** Lo medido hoy en bytes son las `31` licencias de la cohorte
de agentes, no las de los LMS.
🟢 **Lo que el plano SÍ gana este pase: el patrón de integración.** Las fuentes de esta pasada
coinciden en que **ningún LMS de ancla trae SIS** y en que la integración real se hace por
**LTI** (lanzamiento de curso) y **OneRoster** (sincronización de matrícula). **Ésos son los dos
contratos sobre los que se enchufa un agente sin tocar el núcleo GPL del LMS** — y por tanto la
forma de usar Moodle en un encargo sin heredar su copyleft. Ver `P781`.

## Pase 82 (`p1120`, 2026-12-21) — 🥇🥇🥇 LA CAPA DE PLATAFORMA NO MUEVE SU CONCESIÓN Y LA CAPA DE AGENTE SÍ: `0` DE `8` PLATAFORMAS FRENTE A `4` DE `6` AGENTES, Y LOS CUATRO VAN HACIA EL COPYLEFT

🔵 **El `p1119` dejó abierta la nominación 1: ¿el relicenciamiento de `DeepTutor` es una CLASE o un
SINGLETON? El umbral se declaró en el sobre ANTES de medir: `≥ 3` de la población ⇒ CLASE.**
🟢 **Medido sobre `17` árboles: `5` cambiaron de concesión ⇒ `29,4 %` ⇒ CLASE. `82-P1` ACIERTO.**

**Y el corte no cae donde se esperaba. Cae entre las dos CAPAS de este plano:**

| Capa | Árboles censados | Con cambio de concesión |
|---|---|---|
| Plataforma / LMS / SIS / ERP | `8` (`chamilo`, `openeducat_erp`, `GibbonEdu/core`, `H5P-Nodejs-library`, `PrairieLearn`, `kolibri`, `openSIS-Classic`, `frappe/education`) | 🟢 **`0`** |
| Agente educativo | `6` (`DeepTutor`, `tutor-gpt`, `ChatTutor`, `human-skill-tree`, `OATutor`, `BloomTutor`) | 🔴 **`4`** |
| Caso a caballo | `1` (`frappe/lms`: aplicación joven sobre *framework* maduro) | 🔴 **`1`** |

📌 **`82-L5`: la rotación de licencia es propiedad de la CAPA, no del plano. Un LMS que lleva una
década sirviendo el mismo `GPL-3.0` es un activo con riesgo de concesión ESTABLE; un agente de dos
años no lo es, y la diligencia que basta para el primero NO basta para el segundo.** 🔴 **Para un
encargo esto se traduce en una frase: la licencia permisiva de un agente educativo es un HECHO de
hoy, no una propiedad del proyecto.**

### Los cinco cambios, con fecha y dirección

| Repo | De | A | Cuándo | Dirección |
|---|---|---|---|---|
| `HKUDS/DeepTutor` | `AGPL-3.0` (`34.523 B`) | `Apache-2.0` (`11.408 B`) | `2026-03-24`, en un commit titulado «update» | 🟢 hacia permisiva |
| `frappe/lms` | `MIT` (`License: MIT`, `12 B`) | `AGPL-3.0` (`34.523 B`) | `2021-05-03` → `2021-10-27` | 🔴 hacia copyleft |
| `plastic-labs/tutor-gpt` | `MIT` (`1.069 B`) | `GPL-3.0` (`35.149 B`) | `2023-06-12`, **`13` días después de publicar el primero** | 🔴 hacia copyleft |
| `HugeCatLab/ChatTutor` | `MIT` | `AGPL-3.0` (`34.522 B`) | — | 🔴 hacia copyleft |
| `24kchengYe/human-skill-tree` | `MIT` | `AGPL-3.0` (**`1.134 B`: forma CORTA, no el cuerpo canónico**) | — | 🔴 hacia copyleft |

🥇🥇 **`82-P2` ACIERTO Y POR GOLEADA: predije `≥ 1` cambio en dirección permisiva→copyleft y hay
`4` de `5`. El caso de `DeepTutor`, que el `p1119` tituló, es el ÚNICO que va al revés — es decir, el
pase anterior generalizó desde la excepción.** 🔴 **Se dice sin suavizarlo: el titular del `p1119` era
correcto en el hecho y engañoso en la forma, porque presentaba como tendencia lo que la población
completa muestra como contracorriente.**

🟢 **`13` días es el dato más accionable de la tabla.** `plastic-labs/tutor-gpt` publicó `MIT` el
`2023-05-30` y `GPL-3.0` el `2023-06-12`. **Una diligencia hecha en esa ventana habría registrado
`MIT` y habría sido cierta y obsoleta a la vez.** ⇒ 📌 **Obligación nueva que este pase propone para
la KB: toda celda de licencia de un agente lleva la FECHA en que se leyeron los bytes, no sólo la
concesión.**

### 🔴 `82-P4` ACIERTO: contar *commits* sobre el fichero sobrestima los cambios de concesión

**`PrairieLearn/PrairieLearn` tiene `9` commits que tocan `LICENSE` y `0` cambios de concesión**
(crece el preámbulo de copyright: `36.939 B` → `36.983 B` → `37.237 B`, `AGPL-3.0` las tres veces).
**`learningequality/kolibri`: `7` commits, `0` cambios, `MIT` constante.** ⇒ **`16` commits que un
censo por recuento habría publicado como `16` relicenciamientos.**

🔴 **Y estos dos casos cazaron un defecto de MI PROPIO ARREGLO (mina `#412`): anclar el clasificador
al título en las primeras `6` líneas falla cuando el proyecto pone un preámbulo de copyright ENCIMA
del título, que es justo lo que hacen `PrairieLearn` y `kolibri`. La primera versión del arreglo los
marcó como CAMBIO. Se corrigió marcando la respuesta degradada con el sufijo `?cuerpo` y tratándola
como la MISMA concesión base** (asertos `N4`, `N4b`, `N4c`). **El arreglo de `#409` fabricó `#412`:
es la tercera vez en esta KB que un arreglo de clasificador engendra su propio falso positivo.**

### Plataformas: lo que un encargo puede tomar hoy, con la concesión leída por TÍTULO

| Plataforma | Repo | Licencia leída por TÍTULO | Nota para Globant |
|---|---|---|---|
| Moodle | `github.com/moodle/moodle` | `GPL-3.0` (`COPYING.txt`, `35.147 B` canónico) | LMS de referencia; el *plugin* nuevo de este pase se enchufa aquí |
| Chamilo | `github.com/chamilo/chamilo-lms` | `GPL-3.0` | **`3` nombres de fichero de licencia a lo largo de su historia** (`LICENSE`, `LICENSE.md`, `license.txt`) |
| OpenEduCat | `github.com/openeducat/openeducat_erp` | `LGPL` | ERP/SIS/LMS sobre Odoo; `LGPL` es más manejable que `GPL` para módulos |
| Gibbon | `github.com/GibbonEdu/core` | 🔴 **`GPL-3.0`, NO `AGPL-3.0`** (corregido este pase) | SIS escolar |
| H5P (Node) | `github.com/Lumieducation/H5P-Nodejs-library` | 🔴 **`GPL-3.0`, NO `AGPL-3.0`** (corregido este pase) | contenido interactivo embebible |
| openSIS Classic | `github.com/OS4ED/openSIS-Classic` | 🔴 **`GPL-3.0`, NO `AGPL-3.0`** (corregido este pase) | SIS |
| PrairieLearn | `github.com/PrairieLearn/PrairieLearn` | `AGPL-3.0` (con preámbulo propio encima del título) | evaluación con generación de variantes |
| Kolibri | `github.com/learningequality/kolibri` | 🟢 **`MIT`**, constante en `7` commits | **la única plataforma PERMISIVA del censo, y es la pensada para baja conectividad** |
| learnhouse | `github.com/learnhouse/learnhouse` | 🔴 `AGPL-3.0` (`34.523 B`) | **nueva este pase**; copyleft de red ⇒ no vale de base SaaS |
| Wisepen | `github.com/Oriole-FDU/Wisepen` | 🔴 **`BUSL-1.1` — NO es código abierto** | **nueva este pase**; se autodescribe «open-source» y no lo es |

🟢 **El ancla permisiva sigue siendo `kolibri`, y el decimoquinto pase consecutivo sin un LMS
permisivo de porte completo se confirma: de `10` plataformas, `1` es permisiva.**

## Pase 83 (`p1121`, 2026-12-21) — 🥇🥇 EL LMS PERMISIVO DE ANCLA SIGUE SIN EXISTIR (DECIMOSÉPTIMO PASE), Y ESTE PASE AÑADE POR QUÉ EL ERP EDUCATIVO TAMPOCO LO ES: LA PIERNA DE PLATAFORMA DEL DISPARADOR DEVUELVE UN SOLO PROVEEDOR Y ES `LGPL-3.0`

🔵 Pase a 22 minutos del `p1120`. Sobre sellado: `compose/predicciones_p1121.md`
(`6.879 B`, `sha256₁₂ d2120c727b5e`).

### La pierna `open source platform education ERP CRM MIT Apache` — medida, no resumida

El disparador ordena esta búsqueda literal para encontrar «plataformas reales tipo Odoo». Medido:
**`14` de los `15` resultados devueltos apuntan al mismo dominio, `openeducat.org`, que es el sitio
de marketing del propio proveedor** (sus variantes `/ar/`, `/fr/`, `/de/`, `/es/`, `/pt-BR/` cuentan
como resultados distintos). El decimoquinto es una ficha de `G2` que **no declara licencia**.

⇒ 📌 **`83-L7`: la pierna de plataforma del disparador no mide el mundo, mide el SEO de un
proveedor. Un operador cuyos resultados colapsan en un solo dominio al 93 % (`14/15`) no es un
censo de plataformas: es la página de producto de OpenEduCat servida en seis idiomas. Esto no
refuta que OpenEduCat exista ni que sea relevante — refuta que esta pierna pueda decir qué MÁS
existe.**

🔴 **Y lo que sí se midió de OpenEduCat confirma el hueco de siempre: es `LGPL-3.0`, no `MIT` ni
`Apache-2.0`.** Copyleft débil sobre un núcleo **Odoo**. Sigue siendo integrable por enlace, pero
no es el ancla permisiva que esta KB lleva diecisiete pases sin encontrar.

### Estado del hueco estructural — sin cambio, y se dice sin adornarlo

| Capa | ¿Existe ancla permisiva (`MIT`/`Apache-2.0`/`BSD`)? | Lo que hay, con su concesión real | Pases consecutivos sin ancla |
|---|---|---|---|
| LMS / plataforma de aprendizaje | 🔴 **NO** | `openedx/openedx-platform` `AGPL-3.0` (`8.272 ★`), Moodle `GPL-3.0`, `frappe/lms` | **17** |
| ERP / SIS educativo | 🔴 **NO** | OpenEduCat `LGPL-3.0` sobre Odoo; `OS4ED/openSIS-Classic` `GPL-3.0`; `GibbonEdu/core` `GPL-3.0` | **17** |
| Contenido interactivo | 🔴 **NO** | `Lumieducation/H5P-Nodejs-library` `GPL-3.0` | 17 |
| Evaluación / *autograding* | 🟡 parcial | `PrairieLearn`; `CAHLR/OATutor` **`MIT`** (`293 ★`) pero es tutor, no plataforma | — |
| Capa de agente sobre plataforma | 🟢 **SÍ** | `CaviraOSS/PageLM`, `molly554/whiteboard-ai-tutor` **`MIT`** (`641 ★`), `Li-Evan/BloomTutor` **`MIT`** (`383 ★`) | — |

⇒ **El patrón que esta KB viene midiendo aguanta un pase más y ahora con la causa nombrada: la capa
de PLATAFORMA es copyleft sin excepción medida, la capa de AGENTE es permisiva, y por eso la única
arquitectura vendible sigue siendo agente permisivo HABLANDO con plataforma copyleft por API
—nunca forkeándola.** Es exactamente lo que `compose/patterns.md` `P2` formaliza.

🟡 **Contraste medido este pase, y va en la misma dirección:** de las `5` no poseídas genuinamente
educativas que apareció el censo de agentes, **`1` es `GPL-3.0` (`obi-tutor`), `2` son `NONE`
(`jee-ai-tutor`, `EduLeap`), `1` es `NOASSERTION → All rights reserved` (`rabbithole`) y sólo `1` es
`MIT` (`RobotLearnLab`, `3 ★`).** En el suelo del plano la proporción permisiva se DERRUMBA:
`1` de `5` frente a los `MIT` que dominan la capa de agente establecida. **La permisividad no es
propiedad de la capa: es propiedad de la MADUREZ dentro de la capa.** Los proyectos de aula
individuales se publican sin pensar la licencia (o sin ninguna); los que llegan a miles de
estrellas han tenido que resolverla.

## Pase 84 (`p1122`, 2026-12-21) — 🔴 EL LMS DE ANCLA PERMISIVO SIGUE SIN EXISTIR (DECIMOCTAVO PASE), Y ESTE PASE AÑADE EL DATO QUE FALTABA: LA CAPA DE PLATAFORMA ES COPYLEFT **Y ADEMÁS** NO MUEVE SU CONCESIÓN

**Instrumento: `search/repositories` para licencia y cifra (control negativo `422`, positivo
`total_count 1`); `git ls-remote --exit-code` para vida (`13/13` ALIVE, `2/2` controles DEAD).**
🔴 **`curl -sI` descartado por medición propia: `403` a vivo y a inventado por igual.**

### Censo de plataforma, re-medido este pase

| Plataforma | Repo | Licencia | ★ | Qué aporta a un encargo |
|---|---|---|---|---|
| **Moodle** | https://github.com/moodle/moodle | ⚠️ `GPL-3.0` | — | LMS dominante del sector público; **la capa de IA se le monta ENCIMA, no dentro** (`P2`) |
| **Open edX** | https://github.com/openedx/openedx-platform | ⚠️ `AGPL-3.0` | `8.272` | LMS de escala universitaria; **copyleft de red** |
| **OpenEduCat** | https://github.com/OpenEduCat/openeducat_erp | ⚠️ `LGPL-3.0` | — | **El único ERP/CRM educativo que la pierna del disparador devuelve**; sobre **Odoo** |
| **moodle-ai-skill-navigator** | https://github.com/Berserk-hub150/moodle-ai-skill-navigator | ⚠️ `GPL-3.0` | `281` | *Plugin* de IA para Moodle — **la vía «encima», ya catalogada y NO permisiva** |

🔴 **Cero `MIT` / `Apache-2.0` / `BSD` en la capa de plataforma, por decimoctavo pase consecutivo.**
**`84-P10` ACERTADA.** La consecuencia de venta no cambia y conviene no suavizarla: **un encargo que
necesite producto cerrado NO puede forkear el LMS; tiene que integrarse por API/plugin y dejar el
núcleo copyleft intacto** — que es exactamente lo que `P2` («capa de IA gobernada sobre Moodle o
Canvas, sin fork») lleva pases diciendo.

🟢 **Lo que este pase añade sobre el `p1120`:** aquel midió que **la capa de plataforma NO mueve su
concesión y la de agente SÍ** (`0` de `8` frente a `4` de `6`). Este pase lo **corrobora por un
camino distinto y más barato**: las cuatro plataformas de arriba conservan exactamente la concesión
que esta KB les tenía anotada, **y la única variación de bytes hallada en toda la capa no es un
relicenciamiento sino un BOM** (`moodle-ai-skill-navigator`, `3` bytes invisibles; véase
`compose/code/gpl3-bom-delta/`). ⇒ 📌 **La estabilidad de la capa de plataforma es tan alta que el
ÚNICO cambio detectable a nivel de byte en un pase entero es invisible a la vista.**

## Pase 85 (`p1123`, 2026-12-21) — 🔴 EL LMS DE ANCLA PERMISIVO SIGUE SIN EXISTIR (DECIMONOVENO PASE), Y ESTE PASE AÑADE ALGO PEOR QUE UNA LAGUNA: ESTE FICHERO PUBLICA DOS CONCESIONES INCOMPATIBLES PARA EL MISMO REPO

🔵 **La pierna de plataforma del disparador** (`open source platform education LMS SIS ERP MIT
Apache`) **volvió a no nombrar ni un LMS permisivo de ancla.** Decimonoveno pase consecutivo.
🔴 **Y la calidad de la fuente empeora: `10` de los `10` enlaces devueltos eran el MISMO sitio
comparativo de un proveedor** (`openeducat.org`, en ocho idiomas distintos) **que se compara a sí
mismo y cuyas propias cifras de usuarios se contradicen entre páginas** (`>400 M` usuarios y
`150.000` sitios en una, `~200.000` sitios activos y `350 M+` usuarios en otra). ⇒ **cero fuentes
independientes en la pierna; se declara y no se cita ninguna de sus cifras.**

🟢 **El reparto medido por API, que es lo que sí se cita** (detalle en `repos/trending.md` `p1123`):
`GPL-3.0` en Moodle (`7.733★`), Chamilo (`1.062★`) e ILIAS (`519★`); `AGPL-3.0` en Open edX
(`8.272★`) y Canvas (`6.949★`); **`ECL-2.0`** en Sakai (`1.249★`) — **Apache-2.0 con cláusula de
patentes educativa, que NO es Apache-2.0 a secas y la pierna volvió a aplanarlo**; `LGPL-3.0` en el
único ERP educativo (`openeducat_erp`, `921★`); `NOASSERTION` explicado en OpenOLAT (`455★`);
`GPL-2.0` fuera de la raíz en openSIS (`355★`); y la concesión **sin resolver** de
`frappe/education` (`737★`). ⇒ **`10/10` reproducen lo que esta KB ya publicaba. Ninguno se movió.**

### 🔴 `G1123-1` — este fichero se contradice a sí mismo sobre `frappe/education`

En la región VIVA de ESTE fichero, `frappe/education` sale **`7` veces**. La línea **`70`** dice
🔴 **«UNRESOLVED — do not record as GPL-3.0»**; la línea **`134`** dice **«GPL-3.0 (`license.txt`:
"License: GNU GPL V3")»**. **Están a `64` líneas, en el mismo fichero, las dos vivas, y la primera
prohíbe literalmente lo que la segunda afirma.** Las otras cinco (`992`, `1328`, `1500`, `1603`,
`1733`) concuerdan con la `70` ⇒ **censo `6` a `1`.**

🔴 **Por qué ocurrió, y no es descuido de nadie: el `p942` AÑADIÓ la fila corregida y no podía
RETIRAR la obsoleta**, porque este fichero es `append-only`. 📌 **`1123-L4`: una corrección añadida
reduce la tasa de error del fichero y NO reduce su superficie de error — quien lea la tabla de ERP
en vez de la de plataformas se lleva la versión equivocada, y nada en la fila `134` le avisa de que
hay una `70`.** 🔴 **Dirección del error, cuarta vez en esta KB: hacia lo MÁS permisivo** (concesión
GPL-3.0 resuelta donde sólo hay un puntero de `19 B`), que es la dirección comercialmente peligrosa.
⛔ **La fila `134` NO se borra** — se declara como laguna `G1123-1` y queda abierta. 🟢 **Puerta de
admisión que esta KB puede pagar ya, sin reescribir nada: ante `N` celdas para el mismo *slug*, el
veredicto es el de la celda MÁS RESTRICTIVA, no el de la primera que se encuentre** (receta `P797`).

### 🔴 Un segundo «puntero» entra en el catálogo, y éste tiene `1.171★`

`GarethManning/education-agent-skills` **no entra en la tabla de plataformas** — son `503` ficheros
`SKILL.md`, no un sistema — pero sí entra en el aviso de concesiones, porque repite la forma del
`license.txt` de `19 B` de `frappe/education` a otra escala: **`1.230 B` de aviso legible de
`CC BY-SA 4.0` que remite los términos operativos a una URL externa.** 🔴 **Y es *ShareAlike*: un
estudio que construya encima y lo distribuya tiene que publicarlo bajo la misma licencia.** Para un
encargo eso no es un detalle de abogados, es una decisión de arquitectura: **se consume como
material de referencia, no se embarca dentro de un entregable propietario.**

## Pase 86 (`p1124`, 2026-12-21) — 🥇🥇🥇 `G1123-1` CERRADA CON BYTES, Y EL TITULAR QUE ESTE FICHERO LLEVA CINCO PASES PUBLICANDO ES FALSO TAL Y COMO ESTÁ ESCRITO: EL LMS PERMISIVO SÍ EXISTE, SE LLAMA `kolibri` Y ESTÁ EN ESTE MISMO FICHERO DESDE LA LÍNEA `63`

🔵 Sobre `compose/predicciones_p1124.md` (`6.809 B`, `sha256₁₂ 763bea08f1c5`), sellado antes de
buscar. Este pase **no reescribe ni una línea** — `append-only` es `append-only`.

### 🔴 La contradicción que este fichero tiene consigo mismo, y NO es la de `frappe/education`

La laguna `G1123-1` era real y queda cerrada abajo. **Pero medir para cerrarla destapó una mayor**,
y ésta no es de una fila: es del ENCABEZADO de los últimos tres pases de este fichero.

| Línea | Pase | Afirmación publicada, VIVA |
|---|---|---|
| `63` | tabla LMS original | `Kolibri` · `https://github.com/learningequality/kolibri` · **`MIT`** · «Offline-capable» |
| `3936` | `82` (`p1120`) | «`Kolibri` · 🟢 **`MIT`**, constante en `7` commits · **la única plataforma PERMISIVA del censo**» |
| `3940` | `82` (`p1120`) | «**El ancla permisiva sigue siendo `kolibri`**, y el decimoquinto pase consecutivo sin un LMS permisivo **de porte completo** se confirma» |
| `3943` | `83` (`p1121`) | «EL LMS PERMISIVO **DE ANCLA** SIGUE SIN EXISTIR (DECIMOSÉPTIMO PASE)» |
| `3989` | `84` (`p1122`) | «EL LMS DE ANCLA PERMISIVO SIGUE SIN EXISTIR (DECIMOCTAVO PASE)» |
| `4018` | `85` (`p1123`) | «EL LMS DE ANCLA PERMISIVO SIGUE SIN EXISTIR (DECIMONOVENO PASE)» |

🔴 **El `p1120` escribió la frase VERDADERA y los tres pases siguientes la copiaron sin su
calificativo.** «Sin un LMS permisivo **de porte completo**» es cierto y vendible; «el LMS permisivo
de ancla **no existe**» es falso y esta KB tiene el contraejemplo byte-verificado **en `149`
ficheros y `1.573` apariciones**. 📌 **`86-L1`: la deriva de predicado es invisible a la
re-medición** —`kolibri` reproduce `1.097 B` / `3c056b34a476` pase tras pase— **y sólo se ve
diffeando la frase contra su versión anterior. El mundo no se movió; la oración sí.**

⛔ **Las cuatro líneas NO se borran.** Lo que se publica es el veredicto correcto, y la regla:

🟢 **VEREDICTO VIGENTE DEL ESTRATO PLATAFORMA (pase 86), medido hoy:**

| Plataforma | Repo | Licencia (API) | ★ | Permisiva | Porte |
|---|---|---|---|---|---|
| **Kolibri** | https://github.com/learningequality/kolibri | **`MIT`** | `1.217` | 🟢 **SÍ** | medio (*offline-first*) |
| **Oppia** | https://github.com/oppia/oppia | **`Apache-2.0`** | `7.067` | 🟢 **SÍ** | medio (lecciones) |
| **Moodle** | https://github.com/moodle/moodle | `GPL-3.0` | `7.733` | 🔴 no | **completo** |
| **Frappe LMS** | https://github.com/frappe/lms | `AGPL-3.0` | `3.493` | 🔴 no (copyleft de red) | completo |
| **open-event-server** | https://github.com/fossasia/open-event-server | `GPL-3.0` | `2.998` | 🔴 no | eventos |
| **Kiwix** | https://github.com/kiwix/kiwix-tools | `GPL-3.0` | `1.040` | 🔴 no | contenido *offline* |
| **OpenEduCat** | https://github.com/openeducat/openeducat_erp | `NOASSERTION` (`LGPL` por el vendor) | `921` | 🟡 condicional | ERP/SIS/LMS sobre Odoo |
| **openSIS Classic** | https://github.com/OS4ED/openSIS-Classic | `NONE` | `355` | ⛔ sin concesión | SIS |
| **H5P (PHP)** | https://github.com/h5p/h5p-php-library | `GPL-3.0` | `157` | 🔴 no | contenido embebible |
| **Open edX (front)** | https://github.com/openedx/frontend-app-learning | `AGPL-3.0` | `72` | 🔴 no | completo |

📌 **La frase correcta, y la que debe ir a un cliente: `2` de `10` son permisivas (`kolibri`,
`oppia`) y NINGUNA de las dos es de porte completo; los `3` de porte completo son `GPL-3.0` o
`AGPL-3.0`. La laguna es de PORTE, no de PERMISIVIDAD, y lleva cinco pases contada al revés.**

### 🟢 `G1123-1` — CERRADA, adjudicada por el árbol y con la receta `P797` corriendo sobre sí misma

`git clone --depth 1` de `frappe/education` + raíz listada: el fichero es **`license.txt`**, ocupa
**`19 B`**, `sha256₁₂ **1fcecf395312**`, y su contenido ÍNTEGRO es `License: GNU GPL V3` sin salto
final. 🟢 **Ninguna tercera concesión aparece** ⇒ **`86-P8` ACIERTO.** El censo de `P797` corrido
tal cual está escrito reproduce **exacto** lo que el `p1123` publicó: **`7` celdas vivas (corte de
región viva en la línea `2289`), `6` «sin resolver» contra `1` `GPL-3.0` pelado (línea `134`)**.
⇒ **Veredicto por la celda MÁS RESTRICTIVA: `frappe/education` es SIN RESOLVER. La línea `134`
queda formalmente desautorizada y no se borra.**

### 🔴 `86-L2` — UN CENSO POR TOKEN NO SABE LEER UN VEREDICTO NEGADO, Y SE EQUIVOCÓ CONTRA `G1123-1`

Mi primer instrumento fue `grep -ioE 'GPL-3.0|NOASSERTION|sin resolver'` sobre TODAS las líneas con
`frappe/education`. Dio **`12` `GPL-3.0` contra `6` `NOASSERTION` + `1` «sin resolver»** ⇒ parecía
que `G1123-1` había invertido el signo. **Lo invertido era mi censo, por DOS causas independientes:**

1. 🔴 **Ceguera a la negación.** La línea `70` dice «**do not record as GPL-3.0**» y la `1500` dice
   «`«GPL-3.0» en 19 B` … es un PUNTERO, no una concesión». **Para `grep` las dos contienen
   `GPL-3.0`; para un lector las dos lo NIEGAN.** Un censo por token cuenta la negación como
   afirmación.
2. 🔴 **Ceguera al corte de región viva.** `P797` cuenta sólo filas de tabla (`^|`) **antes** del
   primer `## Pase NN` (línea `2289`). Mi `grep` barrió también los `1.700` líneas de narrativa
   histórica, donde cada pase que comentó el caso suma apariciones.

📌 **`86-L2`: en una base cuyo estilo de casa es publicar correcciones en PROSA NEGADA
(«no registrar como X»), la frecuencia de un token NO estima la frecuencia del veredicto, y puede
dar el signo contrario. El operador correcto ya estaba escrito en `P797` y bastaba con ejecutarlo
en vez de improvisar uno.** 🥇 **Hallazgo de 2.º orden: la receta que el pase anterior dejó escrita
era más fiable que el instrumento que yo inventé para comprobarla.**

## Pase 87 (`p1125`, 2026-12-21) — 🥇🥇 LA PIERNA DE PLATAFORMA DEVUELVE UN ÚNICO PROVEEDOR POR TERCER PASE Y ES `LGPL-3.0`, Y SUS DOS CIFRAS DE VENTA NO TIENEN FUENTE LOCALIZABLE — MÁS UN RENOMBRADO QUE MUEVE UNA FILA DE ESTE FICHERO A `ECL-2.0`

🔵 Sobre `compose/predicciones_p1125.md` (`7.403 B`, `sha256₁₂ 8dd2741ac0d3`) sellado antes de la
primera búsqueda. Ruido local `#438`–`#443`, siguiente `#444`.

🔴 **La pierna de plataforma del disparador (`open source platform education ERP CRM MIT Apache`)
vuelve a devolver UN SOLO PROVEEDOR, y vuelve a ser copyleft: OpenEduCat sobre Odoo, `LGPL-3.0`.**
TERCERA reproducción exacta del resultado (`p1121`, `p1123`, hoy). 🔴 **Y la reproducción trae algo
que los dos pases anteriores no midieron: de `10` resultados devueltos, los `10` son material del
PROPIO proveedor** —glosario y páginas de producto en siete idiomas— **y la consulta, que pide
literalmente `MIT Apache`, NO DEVOLVIÓ NI UNA CIFRA DE LICENCIA.**

🔴 **Dos cifras de venta de ese material se dejan FUERA DE CITABLE, con el motivo dicho:** el
**`60-80 %` de ahorro de coste total de propiedad** y la **«EDUCAUSE research»** que su web invoca
**no tienen fuente localizable desde esta sesión**. 📌 **Un estudio citado sin referencia no es una
fuente secundaria: es una cifra sin dueño, y en una propuesta la paga el estudio que la repite.**

🟢 **El `87-P1` cierra, en cambio, el titular que este fichero llevaba cinco pases publicando mal, y
hoy se escribe en positivo:** el LMS permisivo de ancla **existe, se llama
[`learningequality/kolibri`](https://github.com/learningequality/kolibri)**, hoy reproduce `MIT`,
`1.217★`, **empujado `2026-12-21`** — y lleva en este fichero desde la línea `63`. Lo que derivó no
fue el mundo, fue el PREDICADO (`86-L1`).

### Corrección de fila por renombrado de organización

🔴 **`apereo/opencast` está RANCIO: el proyecto vive en
[`opencast/opencast`](https://github.com/opencast/opencast) (`514★`), y su concesión es `ECL-2.0`.**
Importa para este fichero más que un cambio de URL: **`ECL-2.0` es Apache-2.0 con cláusula de
patentes educativa**, la misma familia que **`Sakai`**, y esta KB ya tiene medido —tres veces— que
los agregadores la aplanan a «Apache 2.0» **y que el aplanamiento siempre redondea hacia lo más
permisivo**. 🔵 Para una captura de clase en vídeo con capa de IA encima, `ECL-2.0` es **la
posición más cómoda de toda la capa de plataforma de este fichero**, y hasta hoy estaba publicada
bajo un *slug* que ya no resuelve. Igual corrección en `repos/foundations.md`:
**`IMSGlobal/…` → `1EdTech/openbadges-validator-core`** (`Apache-2.0`, `61★`).

### 🔴 Lo que este fichero NO puede ofrecer todavía, y ahora tiene nombre

`G1125-1`: **`4` plataformas/repositorios PERMISIVOS de Oriente Medio y África, censados en el pase
62 con licencias leídas por bytes, nunca promovidos a este fichero** porque la laguna que los
contenía se reabrió cuatro veces como «vacía» (`G1117-6`, `G1118-6`, `G1120-3`, `G1124-2`) después
de haberse CERRADO (`G1099-3`). **No se suben a la tabla sin re-resolver *slug* y releer bytes**, y
por eso hoy no entran: una fila de este fichero se presenta a clientes.

## Pase 88 (`p1126`, 2026-12-21) — 🥇🥇 DOS SIS **MIT** ENTRAN A LA TABLA, Y UNO DE ELLOS LLEGA CON LA ADVERTENCIA MÁS CARA QUE ESTA KB HA PUBLICADO: SU LICENCIA DEPENDE DE LA RAMA

🔵 Sobre `compose/predicciones_p1126.md` (`5.361 B`, `sha256₁₂ 2842e2354d33`) sellado antes de la
primera búsqueda y de la primera llamada a la API.

🟢 **La escasez de LMS permisivo que este fichero afirma sigue en pie tras un CUARTO asalto directo**
—la pierna de plataforma devolvió otra vez el mismo estante (`OpenEduCat` `LGPL-3.0`, `Open edX`
`AGPL`, `Moodle`/`Chamilo`/`RosarioSIS` `GPL`, `Sakai` `ECL-2.0`, `Frappe Education` `AGPL-3.0`)—
🥇 **pero la capa SIS sí da permisivo, y este pase sube DOS filas con la RAMA declarada, que es una
columna que ninguna fila anterior de este fichero tiene:**

| plataforma | repo | ref leído | concesión POR BYTES | bytes | `sha256₁₂` | ★ | empujado | qué permite montar encima |
|---|---|---|---|---|---|---|---|---|
| **Academico** | [`academico-sis/academico`](https://github.com/academico-sis/academico) | `main`/`LICENSE` | 🟢 **MIT** | 1.094 | `6051a15f4d44` | 417 | 2026-12-16 | SIS/gestión escolar en Laravel + Filament. **MIT ⇒ la capa de IA puede vivir DENTRO del proceso** sin arrastrar obligación de publicación — lo que `Moodle`, `Chamilo` y `H5P` (`GPL-3.0`) NO permiten y que obliga al rodeo de `P497` Stage 3 |
| **etSIS** | [`nomadicjosh/etsis`](https://github.com/nomadicjosh/etsis) | `main`/`LICENSE.md` | ⚠️ **MIT en `main`, `GPL-3.0` en `master`** | 1.114 | `8f8a3e4bfffc` | 49 | 2026-12-20 | SIS de educación superior (admisiones, expedientes, matrícula). **NO se clone `master`** |

### 🔴 `G1126-3` — la advertencia va en la tabla porque una fila de este fichero SE PRESENTA A CLIENTES

**`nomadicjosh/etsis` sirve dos concesiones distintas en dos ramas vivas**, y no es un fichero
duplicado: `main/LICENSE.md` = **MIT**, `1.114 B`, `sha256₁₂ 8f8a3e4bfffc`; `master/LICENSE` =
**GNU GPL v3**, `35.146 B`, `sha256₁₂ c53a65c2fd56`; **`main/LICENSE` → `404` y `master/LICENSE.md`
→ `404`.** Ramas: `develop`, `main` (por defecto), `master`. **La API informa `MIT`** porque lee la
rama por defecto. ⇒ 📌 **`88-L3`: una licencia es propiedad del par (repo, RAMA).** 🔴 **Un estudio
que clone `master` se lleva `GPL-3.0` creyendo que tiene `MIT`, y falla en la dirección
COMERCIALMENTE PELIGROSA — la misma en la que este fichero lleva midiendo fallar a los agregadores
desde el `p939`: siempre redondean hacia lo más permisivo.**

⚠️ **Y la corrección de la pierna, de la clase «licencia por asociación» de este mismo fichero:** la
pierna afirmó **«eduTrac SIS es MIT»**. El *slug* `eduTrac` resuelve a **`vb2005xu/eduTrac`,
`GPL-3.0`, `0 ★`, último empujón `2014-09-11`**. El proyecto MIT vivo del mismo autor se llama
**`etsis`**. **Cierto sobre el linaje, falso sobre el *slug*** — y el *slug* es lo que se clona.

### 🔵 Los cuatro de `G1125-1` NO entran en esta tabla, y se dice por qué

`Moha-abshir/SMS`, `Daveson012009/openlearn-africa`, `Rwanda-AI-Network/SomaAI` y
`masakhane-io/masakhane-mt` **quedan verificados `4/4` vivos y `4/4` byte a byte** y **suben a
`repos/foundations.md`**, pero **no a esta tabla**: por el mismo criterio que el `p942` aplicó al
estado del DfE británico y a Oak National Academy, **son repositorios de servicio, no plataformas ni
ecosistemas**, y **ninguno tiene recuento de estrellas obtenible con los operadores de esta sesión**
(`G1103-5` sigue abierta). **Presentar uno a un cliente como ecosistema sería exactamente el error
que este fichero documenta en `argile-agency/edonis`.** 🟢 **`G1125-1` se cierra igualmente: la
laguna pedía promoción al estante, y al estante han subido.**

## Pase 89 (`p1127`, 2026-12-21) — 🥇🥇🥇 `G1126-3` PAGADA EN EL FICHERO QUE SE PRESENTA A CLIENTES: DE `324` SLUGS VIVOS, `111` NO TIENEN `main` Y `17` NO TIENEN NI `main` NI `master`

Nominación 2 del `p1126`: *«declara la rama en toda fila de concesión; empieza por las filas de
`verticals/solutions.md`, que son las que se presentan a clientes»*. **Hecho, y primero se midió
cuánto pesaba el problema antes de escribir una sola fila.**

### El censo, con operador declarado y control que discrimina

`git ls-remote --heads https://github.com/<slug>` sobre **los `322` *slugs* distintos que este
fichero cita**, más `3` controles. Código y salida en
`compose/code/p1127-branch-grant/` (`census.sh`, `branch_census.tsv`).

| Resultado | Cuenta | % de los vivos |
|---|---|---|
| Vivos (`exit 0`, `≥1` rama) | `324` | — |
| Muertos / no visibles (`exit 128`) | `1` | — |
| Sólo `main` | `188` | `58,0 %` |
| 🔴 **Sólo `master`** | **`111`** | **`34,3 %`** |
| ⚠️ `main` **y** `master` | `8` | `2,5 %` |
| 🔴 **Ni `main` ni `master`** | **`17`** | **`5,2 %`** |

🟢 **Controles:** `THU-MAIC/OpenMAIC` → `exit 0`, `514` ramas, tiene `main`; `nomadicjosh/etsis` →
`exit 0`, `3` ramas, tiene las dos; `masakhane-io/masakhane-mt` → `exit 0`, `41` ramas, **sólo
`master`**; `gmilano/repo-inventado-control-p1127` → **`exit 128`, `0` ramas — MUERTO**.
🔴 **Y un defecto de medición propio, declarado:** mi primera versión leía `$?` **después de una
tubería**, así que medía el código de salida de `head`, no el de `git`. **Fallaba PERMISIVO** —
exactamente la clase del `88-TITULAR 4` del `technology` 62. El censo de arriba está hecho con el
código de salida capturado **sin tubería intermedia**.

### 🔴 Los `17` que no tienen ni `main` ni `master`, con su rama real

Resueltos por **`git ls-remote --symref <url> HEAD`**, que da la rama por defecto **sin tocar la
API** y por tanto funciona en repositorios fuera del ámbito de la sesión.

| Plataforma | Repo | Rama por defecto REAL |
|---|---|---|
| Kolibri (LMS sin conexión) | `github.com/learningequality/kolibri` | `develop` |
| Oppia (lecciones interactivas) | `github.com/oppia/oppia` | `develop` |
| Oppia Android | `github.com/oppia/oppia-android` | `develop` |
| Opencast (vídeo académico) | `github.com/opencast/opencast` | `develop` |
| Frappe Education (SIS) | `github.com/frappe/education` | `develop` |
| Frappe HR | `github.com/frappe/hrms` | `develop` |
| SecureDrop | `github.com/freedomofpress/securedrop` | `develop` |
| ILIAS (LMS) | `github.com/ILIAS-eLearning/ILIAS` | 🔴 `release_11` |
| AIChatForILIAS | `github.com/surlabs/AIChatForILIAS` | 🔴 `release_10` |
| Claroline | `github.com/claroline/Claroline` | 🔴 `15.0` |
| i-Educar (SIS, Brasil) | `github.com/portabilis/i-educar` | 🔴 `2.12` |
| ELMO schemas (EMREX) | `github.com/emrex-eu/elmo-schemas` | 🔴 `v2.1.2` |
| farmOS | `github.com/farmOS/farmOS` | `4.x` |
| Sensei (LMS WordPress) | `github.com/Automattic/sensei` | `trunk` |
| LifterLMS | `github.com/gocodebox/lifterlms` | `trunk` |
| GlobaLeaks | `github.com/globaleaks/globaleaks-whistleblowing-software` | `stable` |
| Mealie | `github.com/mealie-recipes/mealie` | `mealie-next` |

🥇🥇🥇 **Y aquí está el hallazgo que `88-L3` no contenía: `5` de esas `17` ramas por defecto son
NÚMEROS DE VERSIÓN** (`release_11`, `release_10`, `15.0`, `2.12`, `v2.1.2`). ⇒ 📌 **`89-L5`: una fila
de concesión anclada a la rama por defecto de ILIAS, Claroline o i-Educar caduca SOLA en la próxima
publicación, porque el NOMBRE de la rama se mueve con la versión.** `88-L3` decía que la licencia es
propiedad del par (repo, rama); **este pase añade que la rama misma puede ser propiedad del par
(repo, MOMENTO).** Para esas filas, la única cita estable es **(rama, *commit*)** — la misma
conclusión que `88-L8` sacó para las citas por número de línea, ahora sobre la capa de producto.

### ⚠️ Los `8` que tienen `main` Y `master`: la concesión medida en LAS DOS

| Repo | `main` | `master` | ¿Difiere? |
|---|---|---|---|
| `github.com/nomadicjosh/etsis` | MIT `1.114 B` `8f8a3e4bfffc` | 🔴 GPL-3.0 `35.146 B` `c53a65c2fd56` | **SÍ** |
| `github.com/parkerj/eduTrac-SIS` | MIT `1.114 B` `8f8a3e4bfffc` | 🔴 GPL-3.0 `35.146 B` `c53a65c2fd56` | **SÍ** |
| `github.com/DMPRoadmap/roadmap` | MIT `1.185 B` `c160849f9e58` | MIT `1.185 B` `c160849f9e58` | no |
| `github.com/Udayraj123/OMRChecker` | MIT `1.103 B` `87be8a065c2f` | MIT `1.103 B` `87be8a065c2f` | no |
| `github.com/opensacorg/learning-blocks` | MIT `1.075 B` `26a742d8dfd9` | MIT `1.075 B` `26a742d8dfd9` | no |
| `github.com/uemanet/harpia` | MIT `1.063 B` `afa9cfe1dcb6` | MIT `1.063 B` `afa9cfe1dcb6` | no |
| `github.com/sira313/rapkumer` | `3.139 B` sin cabecera reconocida | 🔴 **sin fichero** | **SÍ** (sólo en `main`) |
| `github.com/turnkeylinux-apps/canvas` | 🔴 sin fichero | 🔴 sin fichero | — (ninguna) |

⇒ **`89-P2` ACIERTO, y se dice por qué apenas:** predije *«entre `0` y `2` sirven una concesión
distinta según la rama»* y salieron **`2`** — el tope del intervalo. 🔴 **Pero `2` de `8` es el
`25 %` de esa población: es una TASA, no una rareza, y el intervalo sólo aguantó porque la población
con las dos ramas es diminuta (`8` de `324`).** La segunda mitad (*«`≥1` sirve su licencia sólo en
`master`»*) acierta por un margen absurdo: **`111`**.

### 🟢 Lo que un cliente debe leer en este fichero a partir de hoy

**Toda fila de concesión de este fichero se lee como «la concesión de LA RAMA DECLARADA en la fecha
de verificación».** Donde no hay rama declarada todavía, se lee como la rama **por defecto**, que en
`1` de cada `3` casos **no es `main`** y en `5` casos **es un número de versión que cambiará**.
🔴 **`G1127-2`: quedan `299` de los `324` *slugs* vivos de este fichero sin columna de rama.** Este
pase paga **`25`** — los `17` sin `main` ni `master` más los `8` que tienen las dos (el linaje
`etsis`/`eduTrac-SIS` está DENTRO de esos `8`, no aparte) — y deja el resto declarado en vez de
silenciado. **La aritmética se escribe entera porque la primera versión de este párrafo decía `27`
y `297` sumando dos veces el mismo linaje.**

## Pase 90 (`p1128`, 2026-12-21) — 🥇🥇 EL FICHERO QUE SE PRESENTA A CLIENTES TIENE UNA FILA QUE NADIE PUEDE LEER COMO LA LEE ESTA KB: SU RAMA POR DEFECTO ES `20.0`

🔵 Sobre `compose/predicciones_p1128.md` (`7.139 B`, `sha256₁₂ 1bc4f69762be`) sellado antes de la
primera búsqueda y de la primera llamada a la API.

El `p1127` pagó `G1126-3` midiendo que de `324` *slugs* vivos, `111` no tienen `main` y `17` no tienen
ni `main` ni `master`. Este pase encuentra el caso que esa medición no podía nombrar, porque no es una
ausencia sino una **tercera forma**:

| *Slug* | Rama por defecto | Por qué importa a este fichero |
|---|---|---|
| [`openeducat/openeducat_erp`](https://github.com/openeducat/openeducat_erp) | 🔴 **`20.0`** | **un número de versión.** Leer su licencia contra `main` o `master` da `404`; esta KB no tiene registrada ninguna lectura contra `20.0` |
| [`opencast/opencast`](https://github.com/opencast/opencast) | `develop` | `514★`, **`ECL-2.0`** — reproduce exacto lo que publicó el `p1125` |
| [`1EdTech/openbadges-validator-core`](https://github.com/1EdTech/openbadges-validator-core) | `develop` | `61★`, **`Apache-2.0`** — reproduce exacto; y el *slug* viejo `IMSGlobal/...` **sigue resolviendo** |

⇒ 📌 **`90-L5`: la rama por defecto no tiene tres valores posibles (`main`, `master`, `develop`), tiene
los que el dueño quiera, un número de versión incluido. Se RESUELVE con `--symref`; no se supone.**

### 🔴 Lo que este fichero debe decir a un cliente, y hoy no dice

Este es el fichero que entra en una propuesta. Tres de sus filas apuntan a proyectos cuya **concesión
sólo existe fuera de `main`**, y la tabla no lo indica en ninguna celda. **`G1128-3` queda ABIERTA con
objeto conocido:** columna de rama leída, empezando por las tres de arriba.

### 🟢 Plataforma vertical de la pierna de este pase — una sola, y con la advertencia delante

La pierna `open source platform education ERP CRM MIT Apache student information system` devolvió
**un único proveedor con sitio propio, `OpenEduCat`**, y 🔴 **la fuente es otra vez el comparativo del
propio proveedor**, que se compara consigo mismo — **sexto pase consecutivo con esa misma limitación**.
`eduTrac SIS` sale como **`GPLv3` según SourceForge**, y 🔴 **esa cifra contradice los bytes**: el
repositorio que esta KB mide (`parkerj/eduTrac-SIS` ≡ `nomadicjosh/etsis`) sirve **`MIT` en `main` y
`GPL-3.0` en `master`**. ⇒ **El agregador publica UNA licencia donde el repositorio sirve DOS, y
acierta la restrictiva** — la dirección contraria al sesgo que `p941` midió en los agregadores de
`ECL-2.0`. **Se publica la contradicción sin adjudicarla** (`G1128-4`).

## Pase 91 (`p1129`, 2026-12-21) — la pierna de plataforma vuelve a dar el MISMO proveedor, y es el séptimo pase consecutivo

La pierna obligada por el disparador
(`open source platform education ERP CRM MIT Apache student information system`) devolvió **otra vez un
único proveedor con sitio propio: `OpenEduCat`**, y 🔴 **otra vez la fuente dominante es el comparativo
del propio proveedor, que se compara consigo mismo — SÉPTIMO pase consecutivo con esa misma
limitación.** 📌 **Ya no se publica como hallazgo: se publica como propiedad estable del plano.** La
pierna dice que OpenEduCat Community Edition es *«fully open source»* y cubre SIS, asistencia y finanzas
en un sistema integrado, **pero ninguna fuente de la pierna nombra su licencia**; esta KB la tiene
medida como **`LGPL-3.0`** y la pierna no la contradice ni la confirma.

### 🔴 `G1128-4` sigue SIN ADJUDICAR, y ahora con TRES ramas medidas en vez de dos

La contradicción del `p1128` se reproduce exacta y se amplía:

| Fuente / rama | Licencia que declara | Bytes · `sha256₁₂` |
|---|---|---|
| SourceForge (agregador), para `eduTrac SIS` | **`GPLv3`** | — (página, no bytes) |
| `nomadicjosh/etsis` rama `develop` | **GPL-3.0** por bytes | `35.146 B` · `c53a65c2fd56` |
| `nomadicjosh/etsis` rama `master` | **GPL-3.0** por bytes | `35.146 B` · `c53a65c2fd56` |
| `nomadicjosh/etsis` rama `main` (la **por defecto**) | **MIT** por bytes, en `LICENSE.md` | `1.114 B` · `8f8a3e4bfffc` |

⇒ **El agregador publica UNA licencia donde el repositorio sirve DOS, y acierta la restrictiva.** 🔵 **Lo
nuevo de este pase es que el fichero cambia de NOMBRE además de contenido (`LICENSE` → `LICENSE.md`), así
que una puerta que sólo pruebe `LICENSE` sobre la rama por defecto ve `404` y concluye «sin licencia» en
un repositorio que sirve dos concesiones distintas.** 🔴 **Se sigue publicando sin adjudicar: decidir cuál
rige es una pregunta para un abogado, no para un censo. Lo que el censo puede decir es que un cliente que
instale desde `master` y uno que instale desde `main` NO reciben la misma concesión.**

### 🟢 La plataforma que SÍ cambia de estado este pase

| Plataforma | Repo | ★ | Licencia | Rama por defecto | Último empuje | Nota de entrega |
|---|---|---|---|---|---|---|
| Moodle | [`moodle/moodle`](https://github.com/moodle/moodle) | `7.735` | `GPL-3.0` | `main` | 2026-12-15 | copyleft: la capa de IA va FUERA del proceso, vía LTI/REST (`P497` etapa 3) |
| Frappe Education | [`frappe/education`](https://github.com/frappe/education) | `738` | `NOASSERTION` | 🔴 **`develop`** | **hoy** | 🔴 su fichero de licencia de `19 B` sigue sin resolver la pregunta |
| Opencast | [`opencast/opencast`](https://github.com/opencast/opencast) | `514` | `ECL-2.0` | 🔴 **`develop`** | **hoy** | `ECL-2.0` = Apache-2.0 con cláusula de patente educativa; **no es Apache-2.0** |
| OpenEduCat ERP | [`openeducat/openeducat_erp`](https://github.com/openeducat/openeducat_erp) | — | `LGPL-3.0` | 🔴 **`20.0`** | — | 🟢 concesión byte-idéntica en `6` ramas de versión (`G1128-3` cerrada) |

🔴 **Tres de cuatro no sirven su rama por defecto en `main`, y una la sirve en un NÚMERO DE VERSIÓN.**
La puerta `P812` no es una precaución teórica en este plano: es la diferencia entre leer la concesión y
leer un `404`.

### 🔴 La escasez permisiva de plataforma SIGUE INTACTA tras `23` pases

Ninguna pierna de este pase nombró un LMS ni un SIS de escala de ancla bajo **MIT, Apache-2.0 o BSD**.
🔵 **Lo que este pase añade al diagnóstico no es otra búsqueda, es un número: de las `16` filas del
estante agéntico, `9` están por debajo de `40★` y el ancla está `133×` por encima de la segunda.** ⇒
📌 **La escasez no es de licencia: es de TIER MEDIO. No falta un LMS permisivo, falta cualquier cosa
permisiva de tamaño institucional entre `514★` y `68.585★`** — y eso es lo que un estudio tiene que
construir, no buscar.

## Pase 92 (`p1130`, 2026-12-21) — 🔴 EL FICHERO QUE SE PRESENTA A CLIENTES PUBLICA UNA LICENCIA QUE ES LA MITAD DE LA VERDAD, Y LA MITAD QUE FALTA ES JUSTO LA REUTILIZABLE

**Esto es un hallazgo de ESTE fichero, no de los estantes técnicos: aquí es donde un cliente lee «esta
pieza es GPL-3.0» y decide.**

### 🔴 La corrección que un estudio tiene que leer antes de proponer nada

`programadores-obreros/Agente-editor-inet` (INET, Argentina) se publica en esta casa como **`GPL-3.0`**.
**Medido hoy en su propio `README`:** licencia **doble por tipo de fichero** — **código** → `GPLv3`
(`LICENSE`); **contenido educativo** (*skills*, agente, comandos, documentación `.md`) → **`CC BY-SA
4.0`**, en un fichero **`LICENSE-CONTENT`** que la puerta de `5` rutas de `P816` **no prueba y nunca
probó**. 🔵 **Las dos son copyleft, así que la postura de riesgo no cambia de signo; lo que cambia es que
el material docente —lo que un estudio adapta para un cliente— está bajo una licencia de CONTENIDO, no
de código, y las obligaciones de atribución y de compartir-igual son distintas.**

### ⚠️ La fila que se contradice consigo misma, publicada sin adjudicar

`CAHLR/OATutor` (UC Berkeley, `293★`): **`MIT` en el fichero de licencia** y **`CC BY 4.0` declarado en
el `README`** para *«this repository»*, en la misma rama. **Para una propuesta: el banco de problemas y
el código pueden no estar bajo la misma concesión, y aquí nadie puede decir cuál manda.** 🔵 **La acción
recomendada es preguntar al autor, y se escribe así en vez de elegir una por conveniencia.**

### La pierna de plataforma del disparador — OCTAVO pase con el MISMO proveedor y el mismo cero

Consulta obligada `open source platform education ERP CRM MIT Apache student information system`.
**Devuelve, un pase más:** [OpenEduCat](https://openeducat.org/open-source-education-erp/) (ERP+CRM+SIS
de escuelas y universidades, **LGPL-3**, sobre Odoo), **eduTrac SIS** (**GPL-3.0**), **openSIS Community
Edition**, y **Gosfem**/**Unifiedtransform** sin licencia declarada en la fuente.
🔴 **CERO ERP/SIS educativo bajo MIT o Apache-2.0, por octavo pase consecutivo.** 🔵 **Y el buscador lo
dice él mismo esta vez:** *«the search didn't turn up any education ERP/CRM/SIS project under MIT or
Apache licensing»*. ⇒ 📌 **No es una laguna del censo: es la forma del plano. Quien quiera un SIS
permisivo no lo compra, lo construye — y por eso el valor del estudio está en la capa de IA ENCIMA del
SIS copyleft, con la frontera de proceso fuera (ver `P815`, `P819`).**

### 🔵 Lo que este pase añade a la puerta `P816`, paso `1`, con censo nuevo

De los `24` repositorios de la población de hoy, la rama por defecto REAL fue **`main` en `20`**,
**`develop` en `3`** (`1EdTech/openbadges-validator-core`, `opencast/opencast`, `oppia/oppia`) y
**`master` en `1`** (`TapXWorld/ChinaTextbook`). 🔴 **Y en la población de `Apache-2.0` apareció un valor
que esta KB no había visto nunca: `IBMa/equal-access` sirve su rama por defecto en
`main-4.x`** — un nombre con número de versión, como el `20.0` que el `p1128` encontró. ⇒ **Quien pruebe
`main` a ciegas recibe `404` y publica «sin licencia» sobre un repositorio que concede Apache-2.0.**

## Pase 93 (`p1131`, 2026-12-21) — 🥇🥇 NOVENO PASE DE LA PIERNA DE PLATAFORMA Y NOVENO CERO PERMISIVO ENTRE LOS LMS/SIS — PERO EL CERO YA NO ES TODA LA RESPUESTA: HAY DOS `MIT` VIVOS QUE HACEN EL TRABAJO DE UN SIS Y NO SON PLATAFORMAS

🔵 Sobre `compose/predicciones_p1131.md` (`7.909 B`, `sha256₁₂ d175237e3400`). Detalle en
`repos/trending.md` `93-R1`.

### El cero permisivo de la capa de plataforma, medido otra vez y sin adornar

La consulta de plataforma (`open source platform education ERP CRM MIT Apache`, reformulada hacia
SIS/LMS autoalojado) devuelve **noveno pase consecutivo `0` plataformas bajo `MIT` o `Apache-2.0`**:

| Plataforma | Licencia | Entra en la tabla de arriba | Nota |
|---|---|---|---|
| `Gibbon` | **GPL-3.0** | sí (ya estaba) | SIS escolar maduro |
| `RosarioSIS` | **GPL-2.0** | sí (ya estaba) | SIS escolar maduro |
| `openSIS` Community | **GPL** | sí (ya estaba) | v9.3, README fechado `06/02/2026` |
| `OpenEduCat` | **LGPL-3.0** | sí (ya estaba) | SIS + LMS sobre Odoo |
| `frappe/education` | **AGPL-3.0** | sí (ya estaba) | sobre ERPNext |
| `Moodle` | **GPL-3.0** | sí (ya estaba) | `COPYING.txt`, reproducido en el `p942` |
| `Sakai` | **ECL-2.0** | sí (ya estaba) | **NO es Apache-2.0**, lleva cláusula de patentes educativa |
| `Chamilo` | **GPL-3.0** | sí (ya estaba) | **NO es Apache-2.0** |

📌 **Conclusión de encargo, inalterada y ahora con nueve mediciones detrás: la capa de PLATAFORMA educativa
es copyleft de punta a punta. Un estudio que necesite re-licenciar NO parte de un LMS.**
🔴 **Y la trampa de la capa agregadora sigue viva:** una fuente volvió a llamar *«MIT»* a
*«Genius School Management»* sin *slug* verificable. **Sin *slug* no entra: no se publica.**

### 🥇🥇 Lo que SÍ apareció, y por qué NO entra en la tabla de plataformas

| Repo | Licencia (bytes) | Qué es | Por qué no es plataforma |
|---|---|---|---|
| [`iblai/sis`](https://github.com/iblai/sis) | **MIT** `1.089 B` · `969b7073d1c4` | registro de alumnos, matrícula, notas, expedientes | **`326` ficheros de un FABRICANTE**, sin comunidad medible |
| [`iblai/ontology`](https://github.com/iblai/ontology) | **MIT** `1.070 B` · `13029f084e13` | capa de datos que consulta SIS/LMS existentes **in situ** | **`301` ficheros**, idem |

🟢 **Es el suministro permisivo que este fichero llevaba meses declarando que no tenía**, y por primera vez
cubre la función de SISTEMA DE REGISTRO, no sólo utilidades de borde.
🔴 **Se publica con su reserva, igual que el `p942` hizo con el estado del DfE británico: son repositorios
de servicio de un fabricante, NO ecosistemas, y esta sesión no puede medir su adopción
(`gh api` → `HTTP 403`). Nadie debe presentarlos a un cliente como «el Odoo de la educación».**
📌 **Lo que sí se puede decir con los bytes delante: se pueden copiar, modificar y RE-LICENCIAR, y ningún
LMS de la tabla de arriba lo permite.**

## Pase 94 (`p1132`, 2026-12-21) — DÉCIMO PASE DE LA PIERNA DE PLATAFORMA Y DÉCIMO CERO PERMISIVO, PERO EL CERO YA TIENE CAUSA ESTRUCTURAL Y NO SÓLO ORDINAL

🔵 Sobre `compose/predicciones_p1132.md` (`9.597 B`, `sha256₁₂ ce70a8779229`, `2026-12-21T19:36:54Z`).

### La consulta del encargo, corrida y fechada

`open source platform education ERP CRM MIT Apache` → **décima medición, `0` plataformas nuevas bajo
MIT/Apache**. Lo que devuelve es, por décima vez, **material de marketing de un solo proveedor**:
`OpenEduCat`, ERP educativo construido **sobre Odoo**. 📌 **`94-P7` ACERTADA también aquí.**

### 🔵 Lo que sí se midió, porque el proveedor ya estaba en casa y la pregunta era la LICENCIA

| Plataforma | Repo | Rama por defecto | Fichero de concesión (BYTES LEÍDOS) | Veredicto para un encargo |
|---|---|---|---|---|
| OpenEduCat (ERP educativo) | [`openeducat/openeducat_erp`](https://github.com/openeducat/openeducat_erp) | 🔴 **`20.0`**, no `main` | `LICENSE` · **`8.241 B`** · `sha256₁₂ 528f84036800` · *«For copyright information, please see the COPYRIGHT file.»* | ⚠️ **NO permisiva.** Edición Community sobre pila Odoo ⇒ **extensible con IA encima, NO absorbible** |
| Odoo (el marco sobre el que se apoya) | [`odoo/odoo`](https://github.com/odoo/odoo) | 🔴 **`20.0`**, no `main` | `LICENSE` · **`43.529 B`** · `sha256₁₂ abc09dad5f84` | ⚠️ **copyleft de red/biblioteca; el techo legal de OpenEduCat lo pone ODOO, no OpenEduCat** |

🔴 **Lectura comercial directa, y es la que un encargo necesita antes que cualquier estrella:** el ERP
educativo de código abierto más visible del mercado **hereda su techo legal del marco**, así que la
pregunta «¿puedo absorber OpenEduCat en un producto de cliente?» **no se responde leyendo OpenEduCat**.
📌 Reproduce y generaliza `93-F1` (la concesión DOBLE de `Agente-editor-inet`): **la licencia de un módulo no es la licencia de
la pila.**

### 🥇 `94-M7` — una mina de censo que esta pierna destapó sola, y afecta a TODO recuento por propietario

`git ls-remote` resuelve **`openeducat/openeducat_erp` Y `OpenEduCat/openeducat_erp`** y sirve
**el fichero IDÉNTICO** (`8.241 B`, `sha256₁₂ 528f84036800`): **los nombres de propietario de GitHub son
INSENSIBLES A MAYÚSCULAS.** ⇒ 🔴 **Un censo que cuente propietarios por cadena literal cuenta DOS donde
hay UNO**, y esta KB tiene tablas con ambas grafías. 🟢 **El arreglo ya está escrito en casa y no hace
falta inventarlo: `Pattern 65` —deduplicar por `HEAD`, nunca por nombre—; lo que aporta este pase es
que el defecto NO necesita dos repositorios distintos para morder: basta una mayúscula.**

### 🔴 La ausencia que esta pierna lleva diez pases publicando, dicha con su forma y no sólo con su número

Diez pases consultando el canal de plataformas devuelven **`0` LMS/SIS bajo MIT o Apache-2.0**: Moodle
(`GPL`), Chamilo (`GPL`), Sakai (`ECL`), OpenOLAT (declaración propia), Odoo/OpenEduCat (copyleft).
⇒ 📌 **La ausencia NO es de suministro, es de MODELO DE NEGOCIO: quien construye una plataforma
educativa completa la licencia para proteger el servicio, y quien publica permisivo publica una PIEZA,
no una plataforma.** 🟢 **Y eso ya no es sólo teoría en esta KB: las dos anclas MIT que el `p1132`
encontró por FUNCIÓN** (`automatic-grading-using-llm`, `rag_sql_quiz_generation`)
**son exactamente PIEZAS — corrección e ítems —, no plataformas.**
🔵 **Consecuencia de arquitectura para el estudio, y es la recomendación que se lleva un cliente:
la plataforma se EXTIENDE (plugin, módulo, servicio lateral) y la capacidad de IA se ABSORBE.
Invertir los dos verbos es lo que convierte un encargo en una auditoría de licencias.**

## Pase 95 (`p1133`, 2026-12-21) — 🥇🥇 UNDÉCIMO PASE DE LA PIERNA DE PLATAFORMA, Y EL CERO PERMISIVO SE ROMPE POR FIN — PERO NO EN LMS/SIS, SINO EN LA CAPA QUE NADIE HABÍA PREGUNTADO

🔵 Sobre `compose/predicciones_p1133.md` (`9.085 B`, `sha256₁₂ 257951d5b4bf`, `2026-12-21T20:36:02Z`).

🔴 **EL CERO QUE SE MANTIENE, DICHO PRIMERO PARA QUE NO PAREZCA QUE SE VENDE LO QUE NO HAY:** entre las
plataformas **LMS y SIS** conocidas de este estante —Moodle, Canvas, Open edX, Odoo, OpenEduCat— **sigue
sin haber NINGUNA bajo MIT / Apache-2.0 / BSD. Undécimo pase consecutivo.** La causa estructural que el
`p1132` dejó escrita en este mismo fichero **no se reabre: se confirma sin volver a medirla.**

🥇🥇 **LO QUE SÍ CAE ES EL SUPUESTO DE QUE «PLATAFORMA» SIGNIFICA «LMS O SIS».** La pierna por FUNCIÓN
—orientación académica y alerta temprana— devuelve una plataforma real, desplegada en *colleges*
norteamericanos, con integración de SIS, **y bajo Apache-2.0**:

| Plataforma | Repo | Concesión (verificada esta sesión) | Capa | Qué hace y qué le falta |
|---|---|---|---|---|
| **SSP — Student Success Plan** | https://github.com/Jasig/SSP | **Apache-2.0** (`11.359 B`, `1.416` palabras, `head 711244dc0d6d`, rama `master`) | orientación académica, gestión de casos, alerta temprana | 🟢 **PRIMERA plataforma permisiva de este estante en once pases.** Construye listas de seguimiento desde el SIS y dispara alerta temprana; adoptada por *community colleges* (Stanly, Jefferson). 🔴 **Rama `master` y dueño `Jasig` —el nombre ANTERIOR de Apereo— son dos señales de proyecto antiguo. NO se publica actividad: `gh api` sobre repos fuera de ámbito da `403` (`G1131-3`), así que esta fila trae CONCESIÓN y VIDA DE REFERENCIA, no comunidad** |
| **Lichen** | https://github.com/Submitty/Lichen | **BSD 3-Clause** (`1.500 B`, `head ceb38bea2e68`, rama `main`) | integridad académica dentro del sistema de entregas | 🟢 Módulo de **Submitty**, la plataforma de entrega y corrección automática usada en universidades. 🔵 Permite componer integridad académica **sin tocar el LMS**, que es justo lo que `P2` pide |
| **UDOIT** | https://github.com/ucfopen/UDOIT | **GPL-3.0** (`35.147 B`, `sha256₁₂ 8ceb4b9ee5ad`) | accesibilidad de contenido de curso | 🔵 **Fila PREEXISTENTE, re-verificada, sin cambio de veredicto**: copyleft ⇒ `DELIVERABLE — COPYLEFT` como máximo. Se repite aquí sólo porque este pase descubrió que su `GPL-3.0` **no es el único texto canónico** (ver `repos/foundations.md` `p1133`) |

🔴 **LA ADVERTENCIA QUE ACOMPAÑA A LA FILA BUENA, Y VA EN ESTE FICHERO PORQUE ES EL QUE SE ENSEÑA A
CLIENTES:** `SSP` resuelve la **concesión**, no la **modernidad**. Antes de proponerlo en una propuesta hay
que medir lo que esta sesión NO puede medir: último *commit*, dependencias y si arranca. **Se publica como
ancla de licencia y de arquitectura, no como recomendación de despliegue.**

🥇 **Y la mina que explica once pases de cero en la pierna de orientación (`#502`): `Unicon/SSP`,
`Apereo/SSP` y `apereo/ssp` devuelven los tres `rc=128`. El proyecto vive bajo `Jasig/SSP`, el nombre que
la fundación dejó de usar.** ⇒ 📌 **Un cero de esta KB puede ser un cambio de nombre de organización. `3`
de `4` rutas plausibles eran tumbas.**

## Pase 96 (`p1134`, 2026-12-21) — 🔴 DUODÉCIMO PASE DE LA PIERNA DE PLATAFORMA Y EL CERO PERMISIVO AGUANTA, PERO AHORA TIENE SU CONTRAPARTE MEDIDA EN LA MISMA PASADA

**Consulta de la pierna (la del encargo, sin cambiar):** `open source platform education ERP CRM MIT Apache`.
**Resultado: `0` plataformas permisivas.** 🟢 **`96-P8` ACIERTO.**

| Plataforma | Repo / sede | Concesión | Capa | Veredicto para Globant |
|---|---|---|---|---|
| **OpenEduCat** | `https://github.com/openeducat/openeducat_erp` | 🔴 **LGPL-3.0** (declarada por el proveedor; **NO** MIT ni Apache) | ERP/SIS académico sobre Odoo | ⚠️ **Personalizable, pero el módulo derivado hereda LGPL.** Admisiones, finanzas, RRHH, biblioteca y **CRM de matriculación** en un solo *pipeline* |
| **Odoo** (sustrato de la anterior) | `https://github.com/odoo/odoo` | 🔴 LGPL-3.0 (Community) | ERP generalista | ⚠️ Base real, misma herencia |

🔴 **Reserva de canal, dicha sin adorno:** las páginas de OpenEduCat son **material de proveedor**. Lo
verificable desde aquí es la concesión; **las afirmaciones de funcionalidad NO se han contrastado contra el
código y se publican como lo que son, marketing.**

### 🥇🥇 Lo NUEVO del pase: el cero de plataforma deja de ser un cero suelto y pasa a ser la mitad de un contraste

El mismo pase midió la capa de AGENTE con el mismo umbral (`≥100`★) y el mismo instrumento:

| Capa | Censo del pase | Permisivas | Proporción |
|---|---|---|---|
| **PLATAFORMA** (LMS / SIS / ERP educativo) | la pierna de `12` pases | **`0`** | 🔴 **`0 %`** |
| **AGENTE / TUTOR** (`q='AI tutor education stars:>=100'`) | `13` repositorios | **`11`** (`8` MIT · `2` Apache-2.0 · `1` BSD-3) | 🟢 **`85 %`** |

⇒ 📌 **`Pattern 72` (abajo, en `compose/patterns.md`): en educación lo permisivo vive en la capa de AGENTE
y el *copyleft* vive en la capa de SISTEMA.** 🔵 **Consecuencia de venta, concreta: una propuesta que
prometa «personalizamos vuestro LMS con IA» entra en LGPL/AGPL por el sustrato; una que prometa
«montamos agentes POR ENCIMA de vuestro LMS, hablando con su API» no toca la herencia.** **El cero de once
pases no era una laguna del censo: era la mitad barata de una regla de arquitectura.**

🟢 **Y el suministro permisivo de la capa de agente está VERIFICADO**, no citado: `LICENSE` ⇒ `200` por
`raw` en `Li-Evan/BloomTutor`, `liangxiao777/TeachMeCoding` y `zjmdong/studypal`.

## Pase 97 (`p1135`, 2026-12-21) — 🔴 DECIMOTERCER PASE DE LA PIERNA DE PLATAFORMA, DECIMOTERCER CERO PERMISIVO — Y HOY EL CERO TRAE DOS MEDICIONES NUEVAS, UNA DE ELLAS UN CANDIDATO QUE PARECÍA MIT

🟢 **`97-P5` ACIERTO.** La pregunta es la de siempre y la respuesta no se hereda: se volvió a medir en código
(`compose/code/p1135-anclas/verificar.sh`, dos canales: `git ls-remote` y `curl -sf` sobre `raw`, con `5`
nombres de fichero × `2` ramas).

| Plataforma | `ls-remote` | Fichero de licencia servido | Bytes | Familia |
|---|---|---|---|---|
| [`moodle/moodle`](https://github.com/moodle/moodle) | VIVO | 🆕 **`main/COPYING.txt`** (NO `LICENSE`) | `35.147` | **GPL-3.0** |
| [`openedx/edx-platform`](https://github.com/openedx/edx-platform) | VIVO | `master/LICENSE` | `35.136` | **AGPL-3.0** |
| [`OpenEduCat/openeducat_erp`](https://github.com/OpenEduCat/openeducat_erp) | VIVO | `master/LICENSE` | `8.241` | **LGPL-3.0** |
| [`odoo/odoo`](https://github.com/odoo/odoo) | VIVO | `master/LICENSE` | `43.529` | **LGPL-3.0** |
| 🆕 [`changeweb/Unifiedtransform`](https://github.com/changeweb/Unifiedtransform) | VIVO | `master/LICENSE` | **`35.148`** | 🔴 **GPL-3.0** |
| 🆕 [`OS4ED/openSIS-Classic`](https://github.com/OS4ED/openSIS-Classic) | VIVO | 🔴 **ninguno: `404` × `10`** | — | 🔴 **sin concesión servida** |

🔴 **PRIMERA MEDICIÓN NUEVA, Y ES UNA CORRECCIÓN DE EXPECTATIVA: `changeweb/Unifiedtransform` es
`GPL-3.0`.** El canal de búsqueda lo presentó como proyecto de gestión escolar «construido con PHP, MySQL y
herramientas de código abierto», sin licencia declarada, y era el candidato con mejor pinta para romper el
cero. **Su `LICENSE` servido son `35.148` B de GPL-3.0 íntegra** (`5.641` palabras normalizadas,
idénticas a las de Moodle). ⇒ **No rompe nada: el cero aguanta por decimotercera vez.**

🔴 **SEGUNDA MEDICIÓN NUEVA, Y ES PEOR QUE UNA LICENCIA RESTRICTIVA: `OS4ED/openSIS-Classic` está VIVO y
NO SIRVE NINGÚN FICHERO DE LICENCIA.** Probados `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `LICENCE`,
`COPYING`, `LICENSE.TXT` y `license.txt` en `main` y en `master`: **`404` en todos.** El canal de búsqueda
lo describe como «la edición oficial de openSIS mantenida por Open Solutions for Education, Inc.».
⚠️ **El nombre `openSIS` aparece `458` veces en esta KB, pero eso es `grep` por NOMBRE CORTO
(mina `#517`): no es un censo de *slug* y no acredita que nadie haya mirado su concesión.**
🔵 **Consecuencia para una propuesta: openSIS NO puede ofrecerse como base reutilizable mientras su
concesión no aparezca en el repositorio, por mucho que su web diga «open source».**

### 📌 `97-L8` — EL CERO PERMISIVO DE PLATAFORMA DEJA DE SER UN ORDINAL Y PASA A TENER DOS CAUSAS MEDIDAS

Trece pases diciendo «cero» era una cuenta. Hoy hay un reparto:

| Causa | Plataformas | Qué significa para el cliente |
|---|---|---|
| **Copyleft expreso** | Moodle (GPL-3.0) · Open edX (AGPL-3.0) · OpenEduCat y Odoo (LGPL-3.0) · UnifiedTransform (GPL-3.0) | 🟢 **Se puede trabajar: la obligación es conocida y `Pattern 72` la resuelve integrando por API** |
| 🔴 **Ausencia de concesión** | openSIS-Classic · (y fuera de plataforma, `nnrg/opennero`, `wanjunshe/Python-Tensorflow-`) | 🔴 **NO se puede trabajar: sin texto no hay permiso, y el riesgo no se mitiga con arquitectura** |

🔵 **Y esto cambia la frase de venta, que llevaba doce pases siendo defensiva:** el problema del estante de
plataforma **no es que sea copyleft** —eso es gobernable y `Pattern 72` lo gobierna— **sino que una parte
del estante no ha concedido nada.** 🟢 **La due diligence de licencia deja de ser un trámite y pasa a ser
el primer entregable de cualquier compromiso sobre SIS/LMS abierto.**

🔴 **`Pattern 72` SE MANTIENE SIN CAMBIO y se ha vuelto a comprobar, no a copiar:** ninguna de las seis
plataformas es permisiva, de modo que la regla sigue siendo **hablar con el LMS/SIS por su API documentada
y dejar los agentes permisivos fuera del árbol copyleft.** 🆕 **Se le añade un paso cero: comprobar que la
plataforma CONCEDE algo, antes de razonar sobre qué concede.**

## Pase 98 (`p1136`, 2026-12-21) — 🥇🥇 EL PASO CERO DE `Pattern 72` SE VUELVE EXIGIBLE: «CONCEDE ALGO» NO BASTA, HAY QUE COMPROBAR QUE CONCEDE **ESO**

El `p1135` añadió a `Pattern 72` un paso cero: *comprobar que la plataforma CONCEDE algo, antes de razonar
sobre qué concede.* 🔴 **Este pase mide que el paso cero es insuficiente, y lo mide sobre el propio
estante de plataformas.**

### 🟢 `sakaiproject/sakai` — la ficha de esta casa queda CONFIRMADA DESDE LOS BYTES, no desde la ficha

El `p941` corrigió a los agregadores que llamaban *«Apache 2.0»* a Sakai y dejó escrito que es **`ECL-2.0`**.
🥇 **Hoy eso se re-deriva sin mirar la ficha:** el fichero servido tiene **`1.472`** palabras operativas
frente a las `1.406` del canónico de la ASF, y las **`+66`** son, textualmente, el párrafo
*«Any patent license granted hereby with respect to contributions by an individual employed by an
institution or organization is limited to patent claims…»* ⇒ **la limitación de patente institucional que
define `ECL-2.0`.** 🟢 **Cuarta sesión de esta KB que lo dice y la PRIMERA que lo demuestra por diferencia
contra el emisor.**

🔵 **Consecuencia práctica para una entrega sobre Sakai:** `ECL-2.0` **no** es `Apache-2.0`. La concesión de
patente es **más estrecha** para contribuciones de personal universitario, que es exactamente el perfil del
contribuyente de Sakai. **Un estudio que presente Sakai a un cliente como «Apache 2.0» está prometiendo una
cobertura de patente que el fichero no da.**

### 🔴 Una plataforma del estante cambia de licencia al leerla: `chimple/bahama`

| Qué publicaba esta KB | Qué sirve el repositorio | Diferencia para el cliente |
|---|---|---|
| `Apache-2.0` | **Mozilla Public License 2.0** | 🔴 **copyleft POR FICHERO**: los ficheros modificados de la plataforma deben publicarse, cosa que `Apache-2.0` no exige |

🟢 **`MPL-2.0` sigue siendo gobernable por `Pattern 72`** —es copyleft de fichero, no de proyecto, y la
frontera de servicio lo contiene— **pero es una obligación que no estaba en la ficha, y `Pattern 72` se
eligió contra una licencia equivocada.**

### 🔴 LA TRAMPA NUEVA DEL ESTANTE: LA CABECERA COMPLETA CON EL ARTICULADO AUSENTE

[zavora-ai/mcp-education](https://github.com/zavora-ai/mcp-education) sirve un `LICENSE` de **`738` B**
cuyo encabezado es el título íntegro *«Apache License / Version 2.0, January 2004»* y cuyo cuerpo son
**`85` de `1.413` palabras**: el aviso por referencia y nada más. **Ni §2, ni §3, ni §4, ni
`END OF TERMS AND CONDITIONS`.**

⇒ 📌 **El paso cero de `Pattern 72` queda REDACTADO ASÍ, y es la aportación de este pase al patrón:**

1. ¿Existe fichero de licencia? *(paso del `p1135`)*
2. 🆕 **¿El fichero contiene el ARTICULADO, o sólo el TÍTULO y un puntero?** Control: contar palabras y
   exigir las cláusulas `2.`, `3.`, `4.` y `END OF TERMS AND CONDITIONS`, **no** la cabecera.
3. 🆕 **¿El articulado es el del EMISOR?** Control: `diff` contra `apache.org`, no contra otra ficha.

🔵 **Para la forma por referencia la respuesta de negocio no es «rechazar»** —la concesión es real y el
emisor es estable— **sino `fijar la versión`: el texto vive en un servidor de un tercero y puede cambiar de
redacción sin que el repositorio se entere.** 🔴 **Eso, para un contrato, es materialmente distinto de
tener el texto en el árbol, y hoy el estante tiene `4` plataformas y herramientas en esa situación.**

## 🥇 PASE 99 (`p1137`) — LA PIEZA PERIFÉRICA ES MÁS PERMISIVA QUE EL NÚCLEO, Y AHORA ESTÁ MEDIDA EN LOS DOS ANCLAS DEL ESTANTE

Este fichero lleva meses publicando que **no hay LMS permisivo a escala de ancla** y que la respuesta de
entrega es mantener la capa de IA FUERA del proceso del LMS (`P497`). 🟢 **El `p1137` añade el dato que
faltaba para que ese consejo sea accionable en vez de defensivo: la periferia de los dos LMS grandes SÍ es
permisiva, y es la periferia lo que un encargo toca.**

| Plataforma | Núcleo | Pieza periférica | Concesión de la pieza, BYTE-LEÍDA |
|---|---|---|---|
| [Open edX](https://github.com/openedx/edx-platform) | `AGPL-3.0` | [openedx/XBlock](https://github.com/openedx/XBlock) (`471`★) | **`Apache-2.0` canónico byte a byte** (`master/LICENSE.TXT`, `11.358 B`, `sha256₁₂ cfc7749b96f6`, NS `1.413`) |
| [Open edX](https://github.com/openedx/edx-platform) | `AGPL-3.0` | [openedx/xblock-sdk](https://github.com/openedx/xblock-sdk) (`69`★) | **`Apache-2.0` canónico byte a byte** (mismo `sha256₁₂`) |
| [Moodle](https://github.com/moodle/moodle) | `GPL-3.0` | [moodlehq/moodleapp](https://github.com/moodlehq/moodleapp) | **`Apache-2.0` canónico byte a byte** (`main/COPYING.txt`, `11.358 B`, mismo `sha256₁₂`) |

🔴 **Las tres estaban en la lista de «`9` no obtenidos» del `p1136`, es decir: el estante no podía afirmar
nada sobre ellas hace un día.** 🟢 **Las tres conceden, y conceden el texto íntegro sin mutar.**

⇒ 📌 **Consecuencia de posicionamiento, y conviene decirla con cuidado porque es la que se lleva a una
reunión:** un estudio puede escribir, distribuir y relicenciar **`XBlock`s** y **plugins de app móvil** sin
heredar el copyleft de la plataforma que los ejecuta. **No** puede hacerlo con el núcleo. 🔴 **Eso NO
convierte a Open edX ni a Moodle en «plataformas permisivas», y presentarlas así sería el mismo
aplanamiento de licencias que este fichero lleva cuatro pases documentando** (`Sakai` = `ECL-2.0`, no
Apache; `Chamilo` = `GPL-3.0`, no Apache). **La frontera es el proceso, y ahora tiene bytes detrás.**

### 🔴 Y un aviso de intake que sale del censo MIT de este pase

El `p1137` midió **`176` ficheros de licencia de repositorios que GitHub etiqueta `license:mit`** en el
dominio educativo (ver `repos/trending.md` `99-L2`). **`5` de los `142` que dan el recuento canónico de
`164` palabras NO son el texto canónico**, y uno de ellos cambia una cláusula operativa:
`ai-infra-curriculum/ai-infra-engineer-learning` dice **«*The above **consent** notice […] shall be
included in all copies*»** donde el canónico dice **«*copyright notice*»**.

⇒ 📌 **Para el paso cero de `Pattern 72` esto añade un escalón que ningún pase había escrito:** la
etiqueta SPDX y el recuento de palabras pueden coincidir los dos con el canónico y **aun así** el
articulado estar tocado. **El único control que lo ve es el `diff` de secuencia de palabras contra el
emisor** — y para MIT el emisor citable es
[`spdx/license-list-data`](https://github.com/spdx/license-list-data) (`text/MIT.txt`), porque
`opensource.org` **no es alcanzable desde este entorno** (`403 connect_rejected` del proxy, declarado).

## 🥇🥇🥇 PASE 100 (`p1138`) — LA PLATAFORMA LÍDER DEL VERTICAL PUBLICA UN FICHERO DE CONCESIÓN QUE AFIRMA ALGO FALSO SOBRE SU PROPIO CONTENIDO, Y LO QUE FALTA ES LA LICENCIA BASE DE LA QUE DEPENDE LO QUE SÍ ESTÁ

🔵 Sobre: `compose/predicciones_p1138.md` (`9.197 B`, `sha256₁₂ 7c4956932143`).
🔴 **DECIMOSÉPTIMO pase de la pierna de plataforma. El cero permisivo AGUANTA** — ni un ERP/LMS/SIS
educativo con concesión `MIT`/`Apache-2.0`/`BSD` en la raíz. **Hoy el cero trae el mejor caso medido.**

### 🥇🥇🥇 `OpenEduCat` — `NOASSERTION` en la ficha, `LGPL-3.0` en el texto, y una promesa incumplida

[`openeducat/openeducat_erp`](https://github.com/openeducat/openeducat_erp) — **`921`★**, el ERP educativo
sobre Odoo que el canal de resumen de este pase devolvió como respuesta a `open source platform education
ERP CRM MIT Apache`. **Licencia LEÍDA DEL ÁRBOL (`git clone --depth 1` + `ls` de la raíz), nunca de la
ficha:**

| Hecho | Valor medido | Operador |
|---|---|---|
| Ficha de la API | 🔴 **`NOASSERTION`** | `gh api search/repositories -f q='repo:openeducat/openeducat_erp'` |
| Fichero en la raíz | `LICENSE`, **`8.241 B`** | `clone --depth 1` + `ls -A` |
| Lo que el texto DICE conceder | **`GNU LESSER GENERAL PUBLIC LICENSE, Version 3 (LGPLv3)`**, literal en la línea `4` | `grep -m6 -n .` |
| `NS` bajo el normalizador de la casa | `1.316` | `compose/code/p1138-transcripcion/n3.py` |

🔴 **Y aquí está el hallazgo. El propio fichero dice, en sus líneas `5`-`7`:** *«Since the LGPL is a set of
additional permissions on top of the GPL, the text of the GPL is included at the bottom as well.»*
**NO ESTÁ.** Medido sobre el fichero servido:

| Marcador que tendría que aparecer si el `GPL-3.0` estuviera incluido | Ocurrencias |
|---|---|
| Cabecera `GNU GENERAL PUBLIC LICENSE` exacta | **`0`** |
| `END OF TERMS AND CONDITIONS` | **`0`** |
| `How to Apply These Terms` | **`0`** |
| `Additional permissions` | **`0`** |

**Y la aritmética lo cierra sin necesidad de buscar: `8.241 B` no pueden contener los `34.674 B` del
`GPL-3.0` canónico.** El fichero termina en la cláusula `6` del `LGPL` (*«permanent authorization for you
to choose that version for the Library»*). ⇒ 🔴 **Falta exactamente la parte de la que la parte presente
declara depender: el `LGPLv3` está redactado como un conjunto de permisos ADICIONALES sobre el `GPL-3.0`,
de modo que el texto servido es incompleto por diseño del propio `LGPL`, y el fichero promete resolverlo y
no lo resuelve.**

⇒ 🎯 **Lo que esto significa para un compromiso de cliente, dicho sin dramatizar:** no es que OpenEduCat
no conceda —concede `LGPL-3.0`, y lo dice con todas las letras—, es que **la concesión servida no es
autosuficiente y su propio fichero afirma lo contrario.** **Para un estudio: `LGPL-3.0` permite enlazar
desde código propietario y NO permite derivar la biblioteca sin reciprocidad. El módulo de IA que Globant
construya ENCIMA es defendible; el `fork` del núcleo no lo es sin publicar.** 🔵 **Y es un hecho
verificable en `1` clon, que es lo que lo hace citable.**

### 🥇🥇 Tercer caso de `62-L4`, y ahora el indicador apunta también al copyleft débil

🔴 **`NOASSERTION` vuelve a NO tener signo.** La causa aquí es la MISMA que en `Ischca/awesome-agents-md`
(`technology` 62): **unas líneas de prosa antepuestas al texto rompen el casado exacto del clasificador.**
Con `opensourcepos` (`retail` 62, restrictiva), `LetsFG` (`travel` 80, neutra), `awesome-agents-md`
(`CC0-1.0`, la más permisiva que existe) y ahora **`openeducat_erp` (`LGPL-3.0`, copyleft DÉBIL)**, el
indicador ha apuntado a los dos extremos, al centro y a un intermedio.
⇒ 📌 **`62-L4` se confirma por cuarta vez y se refuerza: `NOASSERTION` es señal de «ábrelo», y descartar
por él habría tirado la plataforma líder del vertical.**

### 🔵 Fila nueva del estante de plataforma

| Plataforma | Repo | ★ | Licencia (leída del árbol) | Qué es | Reserva |
|---|---|---|---|---|---|
| OpenEduCat | [openeducat/openeducat_erp](https://github.com/openeducat/openeducat_erp) | `921` | **`LGPL-3.0`** (ficha: `NOASSERTION`) | ERP/SIS educativo sobre Odoo: admisiones, matrícula, asistencia, examen, biblioteca | 🔴 **El `GPL-3.0` base que el fichero promete NO está incluido** |
| OCA vertical-education | [OCA/vertical-education](https://github.com/OCA/vertical-education) | `45` | **`AGPL-3.0`** (ficha concuerda) | Módulos educativos de la Odoo Community Association | 🔴 **Copyleft FUERTE y de red: `45`★, bajo el umbral. Censo, NO material reutilizable** |

🔴 **Las cifras de coste que publica el sitio de OpenEduCat (`10K`–`50K` USD a `5` años frente a
`500K`–`2M+` de Oracle/Ellucian para `5.000` alumnos) son MARKETING DEL PROPIO FABRICANTE y se citan como
tales, no como dato de mercado.** 🟢 **Lo citable de esta sección es la licencia, porque está leída del
árbol y es reproducible con un clon.**


## 🥇🥇🥇 PASE 101 (`p1139`) — LA PLATAFORMA `Apache-2.0` DE ESTE VERTICAL NO ES `Apache-2.0`: ES `ECL-2.0`, Y LO QUE LE CAMBIARON ES EXACTAMENTE LA CONCESIÓN DE PATENTE

🔵 Sobre `compose/predicciones_p1139.md` (`10.034 B`, `sha256₁₂ 3a7ff84d8e85`). **Pierna de plataforma:
`18.º` pase consecutivo.** 🔴 **Declarado de antemano: la nominación `6` del `p1138` marcaba esta pierna
como NO VIRGEN, y se corre porque el *prompt* la manda. El cero permisivo se repite — pero esta vez el
pase NO se limita a declararlo: mide en el árbol las `7` plataformas vivas del estante.**

### 🔴 La licencia de cada plataforma, MEDIDA EN EL ÁRBOL y no copiada de una comparativa de proveedor

**Operador:** clon parcial + `ls-tree` de la raíz + `cat-file` de un blob + `clasificar.py` (`N3`).
**Ninguna de estas filas viene de una página de *marketing*.**

| Plataforma | *slug* | Licencia EN EL ÁRBOL | Fichero | Bytes | ¿Permisiva? |
|---|---|---|---|---|---|
| **Sakai** | [`sakaiproject/sakai`](https://github.com/sakaiproject/sakai) | 🔴 **`ECL-2.0`** (`sha256₁₂ 0688f62d04f1`) | `LICENSE` | `11.120` | ⚠️ **casi** — ver abajo |
| **Open edX** | [`openedx/edx-platform`](https://github.com/openedx/edx-platform) | **`AGPL-3.0`** | `LICENSE` | `35.136` | ❌ *copyleft* de red |
| **Moodle** | [`moodle/moodle`](https://github.com/moodle/moodle) | **`GPL-3.0`** | `COPYING.txt` | `35.147` | ❌ |
| **ILIAS** | [`ILIAS-eLearning/ILIAS`](https://github.com/ILIAS-eLearning/ILIAS) | **`GPL-3.0`** | `LICENSE` | `35.147` | ❌ |
| **OpenEduCat** (LMS+SIS) | [`OpenEduCat/openeducat_erp`](https://github.com/OpenEduCat/openeducat_erp) | **`LGPL-3.0`** | `LICENSE` | `8.241` | ⚠️ enlazable |
| **Frappe LMS** | [`frappe/lms`](https://github.com/frappe/lms) | **`AGPL-3.0`** | `license.txt` | `33.893` | ❌ *copyleft* de red |
| **Oppia** | [`oppia/oppia`](https://github.com/oppia/oppia) | 🟢 **`Apache-2.0`** | `LICENSE` | `11.358` | 🟢 **SÍ** |

🟢 **Control de instrumento: `apereo/opencast` sale MUERTO por `ls-remote`** (el *slug* vivo es otro) ⇒ el
canal discrimina y el `7/8` no es un redondeo.

### 🥇🥇🥇 `101-L5` — `ECL-2.0` ES `Apache-2.0` CON EL §3 ESTRECHADO, Y EL ESTRECHAMIENTO ES JUSTO EL QUE LE IMPORTA A UN INTEGRADOR

Toda comparativa de proveedor que esta KB había visto da Sakai como «*Apache 2.0 license*». **Es falso, y
el propio fichero lo dice en su primera línea:**

> `Educational Community License, Version 2.0 (ECL-2.0)` … *«The Educational Community License version 2.0
> ("ECL") consists of the Apache 2.0 license, **modified to change the scope of the patent grant in section
> 3** to be specific to the needs of the education communities using this license.»*

**Y lo que el §3 añade, citado del árbol:**

> *«Any patent license granted hereby with respect to contributions by an individual employed by an
> institution or organization is **limited to patent claims where the individual that is the author of the
> Work is also the inventor** of the patent claims licensed, and **where the organization or institution
> has the right to grant such license under applicable grant and research funding agreements**. No other
> express or implied licenses are granted.»*

⇒ 📌 **`101-L5`: la paz de patentes que un integrador cree comprar con `Apache-2.0` NO es la que obtiene de
`ECL-2.0`. En `ECL-2.0` la concesión de patente de una contribución universitaria queda condicionada a (a)
que el autor sea además el inventor y (b) a lo que permitan los acuerdos de financiación de investigación
de su institución — dos hechos que un tercero NO PUEDE COMPROBAR.** 🔴 **Para una `due diligence` eso no es
una licencia permisiva equivalente: es una permisiva con una incógnita en el lado de patentes, y la
incógnita vive en contratos de financiación que no son públicos.**
🟢 **Consecuencia práctica y accionable: Sakai sigue siendo integrable y sigue siendo la plataforma más
permisiva del estante después de Oppia; lo que cambia es que el riesgo de patente NO se puede cerrar
leyendo el repositorio, y por tanto la pieza no debe venderse como «Apache-2.0» en una propuesta.**

### 🥇 `101-L6` — EL CLASIFICADOR ACERTÓ AL DECIR «NO SÉ», Y ESO ES EL HALLAZGO

`clasificar.py` devolvió **`DESCONOCIDA`** para Sakai en la corrida en que aún no conocía `ECL-2.0`.
🟢 **Es el comportamiento CORRECTO y es lo que el aserto `A9` de la puerta existe para proteger: un
clasificador de licencias debe poder negarse a adivinar.** 🔴 **Un clasificador que hubiera probado
`Apache-2.0` sobre el TEXTO COMPLETO habría absorbido el `ECL` —su cuerpo ES el de Apache— y habría
publicado «Apache-2.0», perdiendo el §3 estrechado sin dejar rastro.**
⇒ 📌 **Es el MISMO defecto que `101-L1` (la `GPL-3.0` que menciona a la `AGPL` en su §13), encontrado en el
mismo pase por el otro extremo: las licencias SE CITAN UNAS A OTRAS, de modo que la clasificación por
subcadena sobre el texto completo es sistemáticamente insegura.** **Dos instancias independientes en un
solo pase convierten `101-L1` de anécdota en regla.** 🟢 **`ECL-2.0` queda cableado en `clasificar.py` y
en la puerta (`A11`, más el control negativo `A12`); la puerta cierra `12/12` VERDE.**
📌 **Minas `#538` y `#539` del pase; ésta es la `#540`: «el cuerpo de X es el cuerpo de Y» no implica
«X es Y», y en licencias la diferencia suele estar en el párrafo que NO comparten.**

### 🔵 El cero permisivo de la pierna, dicho con su número

**Consulta del *prompt* corrida tal cual (`open source platform education LMS SIS MIT Apache`).**
🔴 **`0` plataformas LMS+SIS bajo `MIT` o `Apache-2.0`, por `18.ª` vez.** La única LMS+SIS integrada del
censo (**OpenEduCat**) es `LGPL-3.0`; la única `Apache-2.0` limpia (**Oppia**) **no es una LMS ni una SIS**,
es una plataforma de lecciones interactivas. ⇒ **El hueco estructural del vertical sigue intacto y ahora
está medido en el árbol: quien quiera una LMS+SIS permisiva no la tiene, la construye.**

## 🥇🥇🥇 PASE 102 (`p1140`) — EL ESTANTE DE PLATAFORMAS QUEDA UTILIZABLE OTRA VEZ: LAS SEIS QUE ESTA KB DABA POR NO ADOPTABLES CONCEDEN, Y CADA UNA CONCEDE DISTINTO

**Por qué importa aquí y no sólo en `repos/`:** este fichero es el que un *studio* abre al empezar un
compromiso para decidir **sobre qué plataforma se construye**. Durante los pases anteriores decía, sobre
las seis plataformas más grandes del vertical, que no tenían concesión — y una fila de este fichero
que dice «sin concesión» es una plataforma que **nadie propone**. Medido hoy sobre el fichero vivo:

| Plataforma | Repo | Licencia REAL | Qué se puede hacer con ella en un compromiso | Qué NO |
|---|---|---|---|---|
| **Moodle** | https://github.com/moodle/moodle | **`GPL-3.0`** | *Plugins* y temas propios; despliegue gestionado; integrar IA por servicio externo | Enlazar código propietario DENTRO del árbol y distribuirlo cerrado |
| **Canvas LMS** | https://github.com/instructure/canvas-lms | **`AGPL-3.0`** | Despliegue y extensión | 🔴 **Ofrecerlo como servicio con modificaciones SIN publicar la fuente** — el §13 muerde por RED |
| **Open edX** | https://github.com/openedx/edx-platform | **`AGPL-3.0`** | *XBlocks* propios; despliegue nacional | ídem: SaaS modificado y cerrado |
| **Sakai** | https://github.com/sakaiproject/sakai | **`ECL-2.0`** | 🥇 **Lo más cómodo del estante para producto cerrado**: permisiva, estilo `Apache-2.0` | Suponer que la concesión de PATENTE es la de `Apache-2.0`: el `§3` está ESTRECHADO (`101-L5`) |
| **Chamilo** | https://github.com/chamilo/chamilo-lms | **`GPL-3.0`** | Igual que Moodle; fuerte en LATAM y África francófona | ídem Moodle |
| **Kolibri** | https://github.com/learningequality/kolibri | **`MIT`** | 🥇🥇 **Todo: embeber, cerrar, redistribuir.** Aprendizaje SIN CONEXIÓN | Nada relevante salvo conservar el aviso |
| **Oppia** | https://github.com/oppia/oppia | **`Apache-2.0`** | Lecciones interactivas; concesión de patente EXPRESA | Usar la marca |

### 📌 La regla de selección que sale de la tabla, y que antes no se podía escribir

**El eje que decide no es «abierto o no», son TRES escalones de obligación**, y en este vertical los tres
están ocupados por plataformas de primera línea:

1. **Permisiva (`MIT` / `Apache-2.0` / `ECL-2.0`) → Kolibri, Oppia, Sakai.** Se puede construir producto
   cerrado encima. **Es donde va una propuesta con componente propietario.**
2. **Copyleft de distribución (`GPL-3.0`) → Moodle, Chamilo.** Se puede operar como servicio sin publicar;
   lo que no se puede es distribuir binario cerrado enlazado.
3. **Copyleft de RED (`AGPL-3.0`) → Canvas, Open edX.** 🔴 **Un SaaS modificado obliga a publicar.**
   **Es la decisión más cara del vertical y se toma en la primera semana o no se toma.**

🥇 **Y el dato que lo vuelve accionable: los dos LMS más usados del mundo (`Moodle`, `Chamilo`) están en
el escalón `2`, no en el `3`.** El clasificador ingenuo los ponía en el `3` (`AGPL-3.0`) — es decir,
**prohibía exactamente el modelo de negocio que sí está permitido.** Ver `102-L4`.

### 🔴 Lo que sigue SIN concesión en este estante, y por tanto sigue sin proponerse

`OS4ED/openSIS-Classic` (SIS, `0` de `15` nombres en `HEAD`) y `LibraryOfCongress/bagit-python`
(implementación de referencia de BagIt; su `CC0` vive como *badge* del `README`, `p1139`).
**Confirmados, no corregidos: `22` de las `30` fichas `NINGUNA` resisten el re-censo.**

## 🔴 PASE 103 (`p1141`) — UNA FILA DE PLATAFORMA DECÍA `MIT` SOBRE UN FICHERO QUE HOY ES `AGPL-3.0`, Y LAS SEIS GRANDES SIGUEN DONDE EL `p1140` LAS DEJÓ

🔴 **Corregida en sitio:** la ficha de [`SJRiz/pytogether`](https://github.com/SJRiz/pytogether) de este
fichero publicaba `MIT (1.073 B, 7d90ce36bb2a)`; el fichero servido hoy es **`AGPL-3.0` (34.523 B,
`0d96a4ff68ad`)**. **Estaba duplicada en `repos/foundations.md` con el mismo valor equivocado**, y es el
caso que mejor enseña por qué duplicar una ficha entre estantes duplica también el error.

🟢 **El plantel de plataformas no se mueve, y esta vez con adjudicación fila a fila.** El re-censo de la
población «afirma licencia» confirma contra el fichero servido hoy:

| Plataforma | Esta casa afirmaba | Fichero servido hoy | Veredicto |
|---|---|---|---|
| [`moodle/moodle`](https://github.com/moodle/moodle) | `GPL-3.0` **y** `AGPL-3.0` en filas distintas | `GPL-3.0` | 🟢 gana `GPL-3.0`; la celda `AGPL` era sobre-restrictiva |
| [`instructure/canvas-lms`](https://github.com/instructure/canvas-lms) | `AGPL` / `AGPL-3.0` | `AGPL-3.0` | 🟢 sólo granularidad |
| [`openedx/edx-platform`](https://github.com/openedx/edx-platform) | `AGPL-3.0` **y** `MIT` | `AGPL-3.0` | 🟢 gana `AGPL-3.0`; la celda `MIT` era la peligrosa |
| [`sakaiproject/sakai`](https://github.com/sakaiproject/sakai) | `Apache-2.0` **y** `ECL-2.0` | `ECL-2.0` | 🟢 gana `ECL-2.0` — cuarta vez que el aplanamiento a «Apache» aparece |
| [`OS4ED/openSIS-Classic`](https://github.com/OS4ED/openSIS-Classic) | `AGPL-3.0`, `GPL-2.0` **y** `LGPL-3.0` | `GPL-2.0` | 🟢 gana `GPL-2.0` |
| [`GibbonEdu/core`](https://github.com/GibbonEdu/core) | `AGPL-3.0` **y** `GPL-3.0` | `GPL-3.0` | 🟢 gana `GPL-3.0` |
| [`frappe/education`](https://github.com/frappe/education) | `AGPL-3.0` **y** `GPL-3.0` | `DESCONOCIDA` | 🔴 **no la adjudica ninguna** — el fichero de `19 B` del `p942` sigue sin resolver |
| [`odoo/odoo`](https://github.com/odoo/odoo) · [`openeducat/openeducat_erp`](https://github.com/openeducat/openeducat_erp) | `LGPL` / `LGPL-3.0` | `LGPL-3.0` | 🟢 sólo granularidad |

📌 **Para la mesa de propuesta, la lectura es la de siempre y ahora con número:** **ninguna de las
plataformas grandes de este vertical es permisiva**, la pierna de plataforma MIT/Apache vuelve a no
nombrar ninguna a escala de ancla (`20.º` pase), y la arquitectura que sigue siendo correcta es
**mantener la capa de IA FUERA del proceso del LMS e integrar por LTI 1.3 / REST**, de modo que la
obligación copyleft se quede del lado de la plataforma. Ver `compose/patterns.md` **`P497`** y **`P850`**.

## 🥇🥇🥇 PASE 104 (`p1142`) — EL PASO CERO DE `Pattern 72` SE CAE POR DONDE NADIE LO MIRABA: NO ES QUE LA PLATAFORMA NO CONCEDA, ES QUE EL SONDEO LA PIERDE A `-P 10`

El `p1140` devolvió al estante las seis plataformas grandes que esta casa daba por no adoptables. **Este
pase cierra la otra mitad del problema: de las piezas de plataforma que seguían en `SIN-FICHERO`, `12` de
`22` vuelven con la MISMA escalera sin más cambio que bajar la concurrencia de `10` a `3`.**

### Piezas de plataforma cuya concesión queda LOCALIZADA en este pase

🔵 **Se declara el alcance: «localizada» significa que el fichero existe y el canal lo sirve `200`. Las
cuatro primeras filas NO se re-clasificaron por texto en este pase; su familia es la que esta KB ya
afirmaba y queda PENDIENTE de adjudicación por bytes.** Las tres últimas sí se clasificaron (ver
`repos/foundations.md`).

| Pieza de plataforma | Nombre del fichero | Cómo se perdía | Familia (estado) |
|---|---|---|---|
| [`openedx/codejail`](https://github.com/openedx/codejail) — caja de ejecución de código de Open edX | `LICENSE.txt` | 🔴 **Nombre YA en la escalera**; `404` por concurrencia | `Apache-2.0` — afirmada, pendiente de bytes |
| [`codelitdev/courselit`](https://github.com/codelitdev/courselit) — LMS/`creator` autoalojable | `LICENSE.md` | 🔴 **Nombre YA en la escalera**; el `p1141` lo clasificó «ruta muerta, ni `README`» y **clona sin problema** | `AGPL-3.0` — afirmada, pendiente de bytes |
| [`OpenOLAT/qtiworks`](https://github.com/OpenOLAT/qtiworks) — motor `QTI` de evaluación | `LICENSE.txt` | 🔴 **Nombre YA en la escalera**; `404` por concurrencia | `BSD-3-Clause` — afirmada, pendiente de bytes |
| [`eu-digital-identity-wallet/av-app-ios-wallet-ui`](https://github.com/eu-digital-identity-wallet/av-app-ios-wallet-ui) — cartera de verificación de edad de la UE | `LICENSE.txt` + `NOTICE.txt` | 🔴 **Nombre YA en la escalera**; `404` por concurrencia | `EUPL-1.2` — afirmada, pendiente de bytes |
| [`openedx/XBlock`](https://github.com/openedx/XBlock) — el contrato de componente de Open edX | `LICENSE.TXT` | 🟡 **Extensión en MAYÚSCULAS**, fuera de la escalera | 🟢 `Apache-2.0` **adjudicada por bytes** (`11.358` B) |
| [`openedx/xblock-sdk`](https://github.com/openedx/xblock-sdk) — andamio para escribir `XBlock`s | `LICENSE.TXT` | 🟡 **Extensión en MAYÚSCULAS** | 🟢 `Apache-2.0` **adjudicada por bytes** (`11.358` B, idéntico al anterior) |
| [`Lumieducation/Lumi`](https://github.com/Lumieducation/Lumi) — escritorio `H5P` | — | 🟢 El sondeo era correcto | 🔴 **NINGUNA en la raíz**, y el `README` tiene `22` bytes |

🥇 **Lo que esto cambia para una propuesta.** Las tres piezas que un proyecto de Open edX necesita de
verdad para extender la plataforma sin tocar el núcleo —`XBlock`, `xblock-sdk` y `codejail`— **las tres
conceden `Apache-2.0`, y las tres estaban publicadas aquí como «sin concesión localizada»**. Es decir:
📌 **la ruta de extensión gobernada de Open edX estuvo bloqueada en esta KB durante `103` pases por un
defecto de sondeo, no por una restricción del mundo.**

🔴 **Y lo que NO cambia: `Lumieducation/Lumi` sigue sin conceder.** El núcleo `H5P-Nodejs-library` de la
misma casa es `GPL-3.0` (adjudicado en el `p1141`), pero **la aplicación de escritorio no lleva fichero de
concesión y su `README` son `22` bytes**. Para una propuesta de autoría de contenido, el núcleo es
utilizable bajo copyleft y **el escritorio no es utilizable en absoluto** hasta que alguien pregunte.

## 🔵 PASE 105 (`p1143`) — EL SONDEO REGIONAL NO DEVUELVE NINGUNA PLATAFORMA NUEVA, Y ESO SE PUBLICA COMO MEDICIÓN, NO COMO SILENCIO

El `p1143` construyó la primera población seleccionada **POR** región de las `105` pasadas (`132` *slugs*
únicos, `116` no censados, `11` vivos adjudicables). **Para este estante el resultado es un cero, y es un
cero informativo:** de los `11`, **`0` son plataformas verticales**. Son `3` *skills*/manuales con `MIT`,
`3` obras bajo Creative Commons, `4` sin fichero de concesión y `1` con negación expresa de derechos.

| Lo que el sondeo regional SÍ devolvió | Lo que este estante necesita |
|---|---|
| *Claude Skills*, manuales interactivos, bancos de ejercicios | LMS, SIS, ERP escolar, plataformas de evaluación |
| Artefactos de `1.057`–`19.127` B de concesión, `5★`–`344★` | Sistemas con comunidad, *roadmap* y punto de extensión |

📌 **`105-L5`: el discriminante regional encuentra la capa de CONTENIDO y de *SKILL*, no la capa de
PLATAFORMA.** La plataforma de educación es un objeto **global** —`Moodle`, `Canvas`, `Open edX`, `Sakai`,
`Chamilo`, `Kolibri`, `OpenEduCat`, `Frappe/Education`— y se localiza *después*, por idioma y por
cumplimiento, no se origina en la región. **Por eso el sondeo regional es el instrumento correcto para
`agents/` y el instrumento equivocado para `verticals/`: lo que mide no vive aquí.**

🔵 **`OpenEduCat` — lo que el *prompt* preguntó y lo que se puede afirmar.** La consulta
`open source platform education ERP CRM MIT Apache` devolvió casi sólo páginas de *marketing* del propio
`OpenEduCat`, que se describe como «100 % open source» y construido sobre `Odoo` (ORM, framework web, motor
de informes, modelo de seguridad) — **pero ninguna de esas páginas nombra licencia.** 🔴 **Este pase NO
adjudica la concesión de `OpenEduCat`: la afirmación del vendedor no es un fichero servido, y el fichero no
se sondeó en este pase.** Queda como `G1143-2`. **Las cifras de coste comparado que publica
(`10K`–`50K` USD a `5` años frente a `500K`–`2M+` de `Oracle`/`Ellucian`) son del vendedor y NO son
citables** — se registran como lo que son, no como dato de mercado.

## Pase 106 (`p1144`, 2026-12-22) — 🥇🥇🥇 `G1143-2` QUEDA SALDADA EN BYTES: `OpenEduCat` ES `LGPL-3.0`, Y LA PREGUNTA DEL *PROMPT* («`ERP`/`CRM` con `MIT`/`Apache`») SIGUE SIN RESPUESTA EN ESTE VERTICAL

El *prompt* de esta rotación pide plataformas verticales tipo `Odoo` con concesión `MIT`/`Apache-2.0`.
El `p1143` dejó `OpenEduCat` sin adjudicar (`G1143-2`) porque **ninguna de sus páginas nombraba licencia** y
la afirmación del vendedor no es un fichero servido. **Este pase sondeó el fichero.**

| Sonda sobre `openeducat/openeducat_erp` | Código |
|---|---|
| 🟢 **`HEAD/LICENSE`** | **`200`** |
| `HEAD/LICENSE.txt` · `.md` · `COPYING` · `COPYING.txt` · `license.txt` · `LICENSE_OPENEDUCAT` | `404` |
| **control inventado `openeducat/repo-inventado-p1144`** | `404` ⇒ **discrimina** |

**Cuerpo servido: `8.241 B`, `sha256₁₂ 528f84036800`**, y abre literalmente con
*«OpenEduCat is published under the GNU LESSER GENERAL PUBLIC LICENSE, Version 3 (LGPLv3), as included
below. Since the LGPL is a set of additional permissions…»* — `11` apariciones de `LESSER`/`LGPL`.

⇒ 🔴 **`OpenEduCat` es `LGPL-3.0`. `106-P8` ACIERTO: NO es `MIT` ni `Apache-2.0`.** 🟢 **Y la página del
vendedor decía exactamente eso («LGPL v3»), de modo que aquí el vendedor NO redondeó hacia lo permisivo** —
vale la pena decirlo porque esta casa lleva tres avistamientos de la clase contraria (agregadores llamando
`Apache-2.0` a `Sakai`/`ECL-2.0` y a `Chamilo`/`GPL-3.0`). **La clase «aplanamiento hacia lo permisivo» es
de los AGREGADORES, no de los fabricantes.**

**Qué significa `LGPL-3.0` para un *engagement*, dicho sin adornos:** un módulo `Odoo` que *enlaza* con
`OpenEduCat` puede mantenerse propietario; **una modificación DEL PROPIO `OpenEduCat` se devuelve bajo
`LGPL-3.0`.** Es más manejable que la `GPL-3.0` de `Moodle` y mucho más que la `AGPL-3.0` de `Open edX`,
pero **no es lo que el *prompt* pide y no debe presentarse a un cliente como si lo fuera.**

📌 **Saldo del vertical de plataforma tras `106` pases: NINGÚN `ERP`/`SIS`/`LMS` de escala en este fichero
concede bajo `MIT` o `Apache-2.0`.** `Moodle` `GPL-3.0` · `Open edX` `AGPL-3.0` · `Sakai` `ECL-2.0` ·
`Chamilo` `GPL-3.0`-o-posterior · `openSIS` `GPL-2.0` · `Koha` `GPL-3.0` · `OpenEduCat` `LGPL-3.0` ·
`frappe/education` sin adjudicar. 🟢 **Lo permisivo de este vertical NO está en la capa de plataforma: está
en los puntos de extensión (`openedx/XBlock` y `xblock-sdk`, `Apache-2.0`, `11.358 B`, `cfc7749b96f6`) y en
el estado público (`DfE`/`Oak National Academy`, `MIT` bajo Crown Copyright, `p942`).** **Ésa es la frase
que debe ir en una propuesta, y no «hay LMS open source permisivos».**

### 🟡 `chamilo/chamilo-lms` — la fila se corrige de signo, no de familia

Esta casa anotaba sus `1.816 B` como *«NO es un texto de licencia»*. **Lo que el cuerpo contiene es el aviso
operativo de la `GPL`**: *«you can redistribute it and/or modify it under the terms of the GNU General
Public License … either version 3 of the License, or (at your option) any later version»*, con el articulado
remitido a `documentation/license.html`, más `15` líneas de titularidad (`BeezNest`, `Université de
Grenoble`, `VUB`, `UGent`, `UCL`…). ⇒ 🟢 **Chamilo CONCEDE, y concede `GPL-3.0`-o-posterior.** Nace la clase
**`#570` `CONCESIÓN-SIN-TEXTO`**, espejo exacto de `#561` `LICENCIA-QUE-NIEGA`. **Ver `agents/top.md`
`106-L6`: «no hay texto» y «no hay concesión» son proposiciones distintas.**

## Pase 107 (`p1145`, 2026-12-22) — 🔴 LA PREGUNTA DEL *PROMPT* (`ERP`/`CRM` CON `MIT`/`Apache`) SIGUE SIN RESPUESTA POR `3.ER` PASE, Y ESTE SE DICE POR QUÉ: LA PIERNA VERTICAL DEVUELVE UN SOLO PRODUCTO Y SON SUS PROPIAS PÁGINAS DE MARKETING

La pierna vertical obligatoria (`open source platform education ERP CRM MIT Apache`) se corrió tal cual.
🔴 **De `10` resultados, `10` son del dominio `openeducat.org`** — `7` traducciones de la misma página de
glosario (`ar`, `fr`, `de`, `es`, `pt-BR`…) más `3` de producto. **No hay una segunda plataforma en el
resultado. Esto no es un mercado consultado: es un sitio consultado.**

📌 **Y lo que la pierna afirma, medido contra lo que esta casa ya tiene en bytes:**

| Afirmación de la fuente | Verificación de esta KB | Veredicto |
|---|---|---|
| OpenEduCat es «Open Source, 100% free» (edición Community) | `openeducat/openeducat_erp`, `HEAD/LICENSE`, **`8.241 B`**, `528f84036800`, `11` apariciones de `LESSER`/`LGPL` (`p1144`) | 🔴 **`LGPL-3.0`, NO `MIT` ni `Apache-2.0`.** «Open source» ≠ permisiva |
| «El núcleo del framework es Odoo» | Odoo Community es **`LGPL-3.0`**; Odoo Enterprise es propietaria | 🟢 Coherente, y **refuerza** el copyleft: la base y el vertical comparten familia |
| «Más de 70 módulos: expediente, LMS, finanzas; CRM de admisiones» | No verificado por bytes en este pase | 🟡 **Declarado como no comprobado** |
| «$10K–$50K a 5 años para 5.000 alumnos vs $500K–$2M+ con Oracle/Ellucian» | Cifra **del propio vendedor** | 🔴 **NO CITABLE a cliente sin fuente independiente** |

⇒ 🔴 **`T663`: `0` plataformas de escala de este vertical conceden bajo `MIT` o `Apache-2.0`, confirmado
por tercer pase consecutivo y ahora con la CAUSA del vacío documental añadida: la consulta canónica del
*prompt* devuelve un único vendedor hablando de sí mismo.** La restricción es real y es de LICENCIA, y la
consecuencia de entrega no cambia: **mantener la capa de IA FUERA del proceso de la plataforma, integrando
por frontera de servicio `LTI`/`REST`**, de modo que la obligación de copyleft se quede en la plataforma
(ver `compose/patterns.md` `P497` etapa `3` y `P855`).

### 🟢 Lo único que SÍ se mueve en este vertical este pase: la capa de EVALUACIÓN

🥇 **[`OpenOLAT/qtiworks`](https://github.com/OpenOLAT/qtiworks) — `BSD-3-Clause`** (`LICENSE.txt`,
`2.058 B`, `a5c692f12090`, **University of Edinburgh**), motor **QTI** de entrega y corrección de ítems.
🔴 **No es una plataforma y no entra en la tabla de arriba** —es un motor, no un ecosistema, y presentarlo a
un cliente como un LMS sería el error que el `p941` nombró con `argile-agency/edonis`. 🟢 **Lo que es: la
pieza de *assessment* con la concesión MÁS PERMISIVA de este estante, y la primera que permite a un studio
copiar, modificar y relicenciar en la capa de evaluación — cosa que NINGÚN LMS de este fichero permite.**
Estaba clasificada `SIN-FICHERO` desde el `p1141` y era falso (`107-R5`).

⚠️ **Advertencia de intake, cuarta vez que se paga en este fichero:** `OpenOLAT` (el LMS, `Apache-2.0`) y
`OpenOLAT/qtiworks` (el motor QTI, `BSD-3-Clause`) **son dos artefactos distintos del mismo dueño, con dos
licencias distintas y dos tamaños de comunidad distintos.** No se citan como si fueran uno.

## Pase 108 (`p1146`, 2026-12-22) — 🔴 LA PREGUNTA DEL *PROMPT* (`ERP`/`CRM` CON `MIT`/`Apache`) CIERRA SIN RESPUESTA POR `20.º` PASE, Y ESTA VEZ LA CONSULTA DEVOLVIÓ CASI SÓLO AL PROPIO VENDEDOR

**La pierna vertical mandada por el *prompt*** (`open source platform education ERP CRM MIT Apache`)
**devolvió `10` resultados y `10` de `10` son páginas de `openeducat.org`** —glosario en `ar`, `es`, `fr`,
`de`, `pt-BR` y la página de producto—, **es decir, el sitio del propio vendedor en seis idiomas.**
🔴 **Ninguna fuente de la consulta afirma una licencia `MIT` ni `Apache-2.0` para `OpenEduCat` ni para
`Odoo`,** y la propia respuesta del buscador lo declara como laguna. 🟢 **Esta casa ya tiene el valor
medido y no lo re-abre: `OpenEduCat` es `LGPL-3.0`, byte-leído en el pase `106` (`G1143-2`).**

📌 **Lo que sí aporta la consulta, y conviene registrarlo como lo que es —una afirmación de VENDEDOR, no
un referencial—:** `openeducat.org` publica que un despliegue de `5.000` alumnos cuesta
**`10.000`–`50.000 US$` a `5` años con `OpenEduCat`** frente a **`500.000`–`2.000.000+ US$` con Oracle o
Ellucian**, y nombra como alternativas propietarias a **Oracle Campus Solutions, Ellucian Banner, SAP for
Higher Education y Workday Student**, con tarificación por alumno. ⚠️ **Es marketing del interesado y se
cita con esa etiqueta; no hay comparativa independiente en la consulta.** 🟢 **Aun así el mapa de
competidores propietarios es útil para una conversación de cliente y no estaba escrito así en este
fichero.**

🔴 **Balance de `20` pases sobre la misma pregunta: NINGUNA plataforma de escala de este vertical concede
bajo `MIT` o `Apache-2.0`.** El tier establecido sigue donde estaba —Open edX (`AGPL-3.0`), Moodle
(`GPL`, en `COPYING.txt`), Chamilo (`GPL-3.0`), Sakai (`ECL-2.0`), OpenEduCat (`LGPL-3.0`), OpenOLAT
(`Apache-2.0`, `451★`, el único permisivo y NO de escala)—. ⇒ **La consecuencia de entrega no cambia y ya
va por su cuarta confirmación: la capa de IA va FUERA del proceso del LMS, integrada por LTI/REST, para
que la obligación copyleft se quede en la plataforma** (`compose/patterns.md` `P497` escalón `3`).

🟡 **Y una pieza de evaluación que este pase vuelve a señalar porque es la excepción permisiva real:**
`OpenOLAT/qtiworks` (`BSD-3-Clause`, University of Edinburgh) **está en la capa de EVALUACIÓN, no en la de
plataforma** — y es, junto a las `3` `MIT` de LATAM de este pase, lo único construible sin pedir permiso.

## Pase 109 (`p1147`, 2026-12-23) — 🔴 LA PREGUNTA DEL *PROMPT* (`ERP`/`CRM` CON `MIT`/`Apache`) CIERRA SIN RESPUESTA POR `21.º` PASE, Y ESTE PASE MIDE POR QUÉ LA CONSULTA NO PUEDE CONTESTARLA

**La consulta del *prompt* corrida tal cual —`open source platform education ERP CRM MIT Apache`—
devolvió `10` resultados y `10` de `10` son del MISMO dominio: `openeducat.org`**, en ocho idiomas
distintos (`ar`, `de`, `fr`, `es`, `zh`, `pt-BR`, `en` ×2 y dos páginas de producto). ⇒ 🔴 **La consulta
no devuelve un mercado: devuelve el SEO multilingüe de un solo proveedor.** **Segundo pase consecutivo
en que la pierna vertical se agota en las páginas de marketing de su propio vendedor** (el `p1145` lo
midió primero, el `p1146` lo repitió, éste lo CUANTIFICA: `10/10`, un dominio).

### 🔴 `109-V1` — EL ESTADO DE LA PREGUNTA, SIN MOVERSE

| Plataforma | Qué es | Concesión | ¿Responde a la pregunta del *prompt*? |
|---|---|---|---|
| [`OpenEduCat`](https://github.com/openeducat/openeducat_erp) | ERP educativo sobre Odoo (alumnos, LMS, finanzas, CRM de admisiones) | **`LGPL-3.0`** (adjudicada en bytes en el `p1144`) | 🔴 **NO** — `LGPL`, ni `MIT` ni `Apache` |
| [Odoo](https://github.com/odoo/odoo) (base) | *framework* ERP modular: contabilidad, `CRM`, `RRHH` | **`LGPL-3.0`** | 🔴 **NO** |
| [`frappe/education`](https://github.com/frappe/education) | módulo educativo sobre Frappe/ERPNext | `AGPL-3.0` | 🔴 **NO** — copyleft de red |
| [`Koha`](https://github.com/Koha-Community/Koha) | ILS bibliotecario, vertical educativo real | `GPL-3.0` | 🔴 **NO** |
| [`OS4ED/openSIS-Classic`](https://github.com/OS4ED/openSIS-Classic) | SIS escolar | `GPL-2.0` | 🔴 **NO** |
| [`FenixEdu/fenixedu-academic`](https://github.com/FenixEdu/fenixedu-academic) | gestión académica universitaria | `LGPL-3.0` | 🔴 **NO** |

⇒ **`109-P7` ACIERTO por `21.º` pase: no existe el ancla LMS/ERP permisiva (`MIT`/`Apache`/`BSD`,
`≥1.000★`, plataforma de verdad).** 📌 **Y la conclusión operativa para un encargo, que es lo que esta
KB debe entregar: en el vertical de PLATAFORMA educativa, «código abierto» significa COPYLEFT, no
permisivo. Quien necesite `MIT`/`Apache` en la capa de plataforma no lo va a encontrar: lo que encuentra
es `LGPL`/`GPL`/`AGPL`, y la decisión es de ESTRUCTURA DE PRODUCTO (servicio gestionado, módulo
separable, integración por API), no de búsqueda.** ⚠️ **Lo permisivo está en la capa de AGENTE y de
CORPUS, no en la de plataforma — y esta KB lo lleva midiendo `21` pases en la misma dirección.**

### 🟢 `109-V2` — LO QUE SÍ SE MUEVE: LA CAPA DE GOBERNANZA, Y LAS CUATRO REGIONES PIDEN LA MISMA

**El `T664`/`p1146` dijo que las cuatro regiones tienen el USO resuelto y la GOBERNANZA no. Este pase lo
confirma por TERCERA vez y con números NUEVOS en tres de las cuatro:** NA **«la mitad de los centros no
tiene política NINGUNA»** y `>4` de cada `5` adolescentes ya usa IA (jun. `2026`); EMEA suma el informe
**BCG de abr. `2026`** cuya tesis es que **la restricción NO es tecnológica sino de alineación entre
ministerios**; LATAM añade **`200` instituciones de educación superior en `19` países** medidas por
UNESCO-IESALC; APAC lo dice como **`3.000+` actores y `0` normas propias**.

📌 **Producto que el vertical NO tiene y las cuatro regiones piden: capa de POLÍTICA Y EVALUACIÓN
institucional —inventario de usos, traducción de norma a política de centro, registro de decisiones,
medición de activación— montada SOBRE la plataforma copyleft que ya tienen, no en lugar de ella.**
**Es exactamente el hueco que `109-V1` explica: la plataforma no se puede relicenciar, pero la capa de
gobernanza es software NUEVO y se escribe con la licencia que uno quiera.** (Receta: `Pattern 85`.)

## Pase 110 (`p1148`, 2026-12-23) — 🔴 LA PREGUNTA DEL *PROMPT* (`ERP`/`CRM` CON `MIT`/`Apache`) CIERRA SIN RESPUESTA POR `22.º` PASE, Y ESTE PASE MIDE QUE LA CONSULTA DEVUELVE **SÓLO** AL VENDEDOR

### 🔴 `110-V1` — EL ESTADO DE LA PREGUNTA, SIN MOVERSE

La consulta mandada por el encargo, `open source platform education ERP CRM MIT Apache`, se corrió tal cual.
**De los `10` resultados devueltos, `10` son páginas del dominio `openeducat.org`** — el propio vendedor, en
siete idiomas distintos (`ar`, `fr`, `de`, `es`, `pt-BR` y dos en inglés). **Cero fuentes independientes, cero
ficheros de licencia, cero repositorios.**

| Hecho | Valor |
|---|---|
| Resultados del dominio del vendedor | **`10` de `10`** |
| Licencia nombrada por el vendedor en esas páginas | **ninguna** |
| Afirmación de coste del vendedor (NO verificada) | `10K$`–`50K$` a `5` años para `5.000` alumnos frente a `500K$`–`2M$+` de Oracle/Ellucian |

🔴 **`110-P7` ACIERTO: el LMS/ERP permisivo de ancla (`MIT`/`Apache`/`BSD`, `≥1.000★`, ERP o LMS de verdad)
sigue SIN EXISTIR tras `22` pases.** Y la razón vuelve a medirse, no a suponerse: **la consulta no puede
contestarla porque el único actor que se nombra a sí mismo «open source education ERP» es quien vende**, y su
propia página no dice bajo qué licencia. **Lo ya medido y cerrado en bytes no se reabre:** `OpenEduCat`
`LGPL-3.0`, `Odoo` `LGPL-3.0`, `frappe/education` `AGPL-3.0`, `Koha` `GPL-3.0`, `openSIS-Classic` `GPL-2.0`,
`fenixedu-academic` `LGPL-3.0`. **Todo copyleft; ninguno entregable como base propietaria.**

### 🟢 `110-V2` — LO QUE SÍ SE MUEVE ES LA CAPA DE GOBERNANZA, Y AHORA HAY UN COMPRADOR CON FECHA

El `p1147` dijo que las cuatro regiones piden la misma capa. **Este pase le pone FECHAS DE OBLIGACIÓN, que es
lo que convierte una capa en un presupuesto:**

| Región | Obligación con fecha | Fuente nombrada |
|---|---|---|
| North America | Illinois `S.B. 1920`: guía estatal de IA para escuelas **antes del `2026-07-01`**; Boston exige alfabetización en IA a TODO el bachillerato **desde sept. `2026`** | ECS · PIE Network · Stateline |
| EMEA | Deberes de auditoría escolar bajo el `AI Act`; `AILit` (UE-OCDE, jun. `2026`) `4` dominios / `19` competencias, **voluntario** | Comisión Europea · Consejo de Europa |
| APAC | **China: plan de acción nacional `2026-04-02`**; **India: IA y Pensamiento Computacional obligatorios desde `3.º` curso en el ciclo `2026-27`** | MoE China (vía CSET) · NEP 2020 |
| LATAM | **ninguna fecha de obligación localizada** | UNESCO-IESALC · BID |

🔵 **La oportunidad de vertical de este pase no es un ERP: es que `3` de las `4` regiones ya tienen una FECHA
y ningún producto permisivo que la cumpla.** La receta concreta queda en `compose/patterns.md` **`Pattern 86`**.

## Pase 111 (`p1149`, 2026-12-24) — 🔴 LA PREGUNTA DEL *PROMPT* (`ERP`/`CRM` CON `MIT`/`Apache`) CIERRA SIN RESPUESTA POR `23.º` PASE, Y ESTE PASE LA CONTESTA EN BYTES EN VEZ DE EN CONSULTAS: LO PERMISIVO Y LO VERTICAL NO SE SOLAPAN

### 🔴 `111-V1` — LA CONSULTA, OTRA VEZ, DEVUELVE AL VENDEDOR; PERO ESTA VEZ NO ES LO ÚNICO QUE SE MIDE

La pierna vertical del encargo (`open source platform education ERP CRM MIT Apache`) se corrió tal
cual. 🔴 **`8` de `10` resultados son `openeducat.org`, el sitio de marketing del propio producto**, en
siete idiomas distintos de la misma página de glosario. **`23.º` pase consecutivo sin respuesta, y
`3.ª` vez consecutiva en que la causa medida es que la consulta devuelve al vendedor.** La pierna
tampoco afirma licencia: *«The results don't state OpenEduCat's or Odoo's license type»*.

🟢 **Lo que este pase añade es que la pregunta SÍ tiene respuesta, sólo que no por esa vía.** Se
adjudicaron en bytes las cinco plataformas verticales que esta base ya tiene, y el resultado es
limpio y negativo:

| Plataforma | Ruta | Concesión leída en bytes | Bytes · `sha256₁₂` |
|---|---|---|---|
| **Moodle** | https://github.com/moodle/moodle | `GPL-3.0` (`COPYING.txt`, `674` líneas) | `35.147` · `8ceb4b9ee5ad` |
| **Open edX** | https://github.com/openedx/edx-platform | `AGPL-3.0` | `35.136` · `e12d78569742` |
| **OpenEduCat** | https://github.com/openeducat/openeducat_erp | `LGPL-3.0` | `8.241` · `528f84036800` |
| **OCA vertical-education** (Odoo) | https://github.com/OCA/vertical-education | `AGPL-3.0` | `34.523` · `0d96a4ff68ad` |
| **H5P (Node)** | https://github.com/Lumieducation/H5P-Nodejs-library | `GPL-3.0` (`673` líneas) | `35.146` · `c53a65c2fd56` |
| **Frappe Education** | https://github.com/frappe/education | 🔴 `UNRESOLVED` — `license.txt` de `19 B`, `0` líneas | `19` · `1fcecf395312` |

⇒ 🔑 **`111-L4`: `5` de `5` plataformas verticales con concesión legible son COPYLEFT, y la sexta no
tiene concesión legible. No hay ni un `MIT`/`Apache` de plataforma en esta capa, y ya no es una
conjetura de `23` pases: es una medición en bytes de este pase.** 📌 **La respuesta correcta a la
pregunta del encargo no es «todavía no lo hemos encontrado», es «lo permisivo de esta industria vive
en la capa horizontal —agentes, cursos, especificaciones— y la capa de plataforma es copyleft
entera».** Eso cambia la conversación comercial: **no se busca un ERP permisivo, se construye la capa
permisiva ENCIMA de un ERP copyleft y se mantiene el seam limpio.** Receta: `compose/patterns.md`
**`P866`** y **`Pattern 87`**.

### 🟢 `111-V2` — Y AHORA HAY UN COMPRADOR MÁS, EN LA REGIÓN QUE SE DABA POR VACÍA

El `p1148` dejó escrito que `3` de las `4` regiones tienen fecha de obligación y **LATAM no**. Este
pase aplicó a LATAM el remedio por país y ministerio del `p1148` y **apareció el primer instrumento
LATAM con fecha, subnacional**: la reforma del **art. `61` de la Ley de Educación del Estado de
México** (comisiones unidas por unanimidad, abril `2026`; pleno `2026-04-27` según una fuente),
**media superior y superior, con la básica EXCLUIDA expresamente**. 🔴 **Vigencia NO confirmada: no se
localizó la publicación en el Periódico Oficial.** Detalle y la ley que sale de ahí (`111-L3`,
altitud administrativa) en `repos/trending.md` `111-G1`.

**Cuadro de compradores con fecha, actualizado:**

| Región | Fecha de obligación | Altitud a la que aparece |
|---|---|---|
| North America | Illinois `2026-07-01`; Boston sept. `2026`; Virginia `S.B. 394` | 🔵 **estatal / distrital** |
| EMEA | deberes de auditoría escolar bajo el `AI Act`; UAE `25` prohibiciones (feb. `2026`) | 🔵 supranacional + nacional |
| APAC | **China `2026-04-08`**; **India ciclo `2026-27`**; 🔴 **Corea: REVERSIÓN en vigor `2026`** | 🔵 nacional |
| LATAM | 🟡 **Estado de México, art. `61`, abril `2026` — vigencia sin confirmar** | 🔵 **subnacional** |

📌 **La columna que importa es la tercera, y es nueva: `North America` y `LATAM` entregan a la MISMA
altitud, y esta casa venía preguntándoles a altitudes distintas.**
