---
industry: education
region: Global
updated: 2026-12-24
---

# Top AI agents — education

🔵 **`p942` (2026-11-23) — this base's licence fixtures are now adjudicated end to end, and the class `p940` opened here is closed with a number.** `p940` corrected **14** stripped fixtures in this file; `p941` swept the six live files and adjudicated **275**; `p942` swept the two append-only files and adjudicated **3,470** more, against each repository's own served bytes. 🟢 **Corpus total: 3,745 published fixtures, and no licence verdict has moved at any stage** — every defect was a digest computed one trailing newline short of the file as served, never a wrong grant. 🔴 **The rate is the finding:** **9.8%** stripped in the append-only files against **9.5%** in the live files, which **refutes** `p941`'s prediction of a higher rate and corrects this base's model of its own defect — the stripping shell was in the shared measurement path, **not** something two passes did to the narrative they were writing. 🟢 **The 218 are instrument-independent**: extracted twice by regexes that disagree about 366 fixtures, the stripped population came back identical (194 `(slug, hash)` pairs, symmetric difference **0**). 🔴 **And the byte-count defect does not exist** — this pass's own two instruments reported 62 then 14, and every one was the parser's, four distinct parser bugs including a new named class, `VERSION-GLUED BYTE COUNT` (`Apache-2.0, 11,356 B` parses as `2011356`). See `agents/trending.md` `p942`.

Every repo below was verified on 2026-11-18 on two independent channels:

1. **Existence + licence text** — fetched the actual `LICENSE`/`COPYING` file from
   `raw.githubusercontent.com` and read the grant. A `200` proves the repo exists; the text
   tells us the licence verbatim rather than from a badge.
2. **Stars, SPDX licence, last push** — `gh api search/repositories` with batched `repo:`
   qualifiers.

Where the two disagree, both are shown. `github.com` HTML returns `403` through this
environment's proxy and `api.github.com/repos/` is session-scoped, so these are the two
routes that work. Stars are as at 2026-11-18, **remeasured in pass p890** (DeepTutor
60,165 → 60,186; OpenMAIC 43,856 → 43,859; BloomTutor 313 → 315; whiteboard-ai-tutor
222 → 223; every other row unchanged).

**Latest sweep — `p901`.** `HKUDS/DeepTutor` **60,405** `Apache-2.0`, `THU-MAIC/OpenMAIC`
**43,894** `MIT`, `patchy631/ai-engineering-hub` **41,998** `MIT` (pushed `2026-11-01`),
`withmarbleapp/os-taxonomy` **7,725** 🔴 **`ODbL-1.0`** — a *database* licence on a
curriculum graph, correct for the asset and a trap for anyone who reads the repo as software.
🔴 **`openedx/edx-platform` returned `422` — "resources do not exist" — from
`search/repositories` in this sweep, while `raw.githubusercontent.com` returned `200` on
`master/README.rst`.** That is `p900`'s false-absence class landing on the AGPL anchor of the
whole LMS tier; the two-channel rule caught it. See `agents/trending.md` `901-F3`.

**Latest sweep — `p940` (2026-11-23). 🔴 Fourteen licence fixtures published in this table carried a `sha256` that nobody fetching the file could reproduce, because the instrument that wrote them stripped the grant's trailing newline before counting and hashing. All fourteen are corrected in this pass.** 🟢 **The diagnosis is exact, not inferred: for 14 of 14 rows the published pair reproduces byte-for-byte when the served payload is stripped of trailing newline(s) and reproduces under no other hypothesis.** `chadyi/StudyOnTV` published `1,042 B / fdc484954b1b`; the file as served is `1,043 B / 67ae8445017e`, and `printf '%s' "$(cat LICENSE)"` yields exactly `1,042 B / fdc484954b1b`. 🔵 **`xiaoyang111222/cn-math-taxonomy` is off by *two* bytes — `19,345` published against `19,347` served — and still reproduces exactly**, which identifies the mechanism as shell command-substitution stripping (`$(cat …)` removes *all* trailing newlines), not a single `rstrip`. 🟢 **No licence verdict moves**: the operative text is identical in every case, so the grant class, the commercial disposition and every `DELIVERABLE` call stand unchanged. What failed is **reproduction** — which is the only thing a published hash is for. 🔴 **`chadyi/StudyOnTV` is the regression case:** the correct pair was published from `p686` and byte-read in `p692` and twice in `p866`; `p925` overwrote it with the stripped pair, and `p937`, `p938` and `p939` each re-asserted that "the licence column holds". It held for licence *class*, which is what those passes tested; the fixture was never re-read. This is the *"older correct statement overwritten by a newer wrong one"* class that `p28`'s `ACTION A` named and predicted would dominate, caught live about 900 passes later. 🔵 **Of the other 23 fixtures measured, 19 reproduce as served and 4 cannot discriminate** — their grant files end without a trailing newline, so the stripped and served payloads are identical. Those four are recorded as indeterminate rather than clean. See `evidence/fixture-reproduction.2026-11-23-p940.tsv`, `agents/trending.md` `940-F1`–`940-F4` and `intel/trends.md` **`T80`**.

🟢 **Anchors re-measured this pass** (two days after `p939`): `HKUDS/DeepTutor` **61,917** `Apache-2.0` (**+700**), `THU-MAIC/OpenMAIC` **44,289** `MIT`, `patchy631/ai-engineering-hub` **42,085** `MIT`, `amosblomqvist/learnharness` **11,505** `AGPL-3.0` (**+692, +6.4%**), `xiaoyang111222/cn-math-taxonomy` **9,094** `NOASSERTION`, `openedx/openedx-platform` **8,249** `AGPL-3.0` (**−1**, and no `422` recurrence), `withmarbleapp/os-taxonomy` **7,795** `ODbL-1.0`, `CaviraOSS/PageLM` **2,071** (flat), `chadyi/StudyOnTV` **1,779**, `GarethManning/education-agent-skills` **1,016**, `molly554/whiteboard-ai-tutor` **556** (**+62, +12.6% in two days** — `T77`/`T79` growth holds), `Li-Evan/BloomTutor` **329**, `CAHLR/OATutor` **286**, `gnmyt/Quizzle` **37** (still pushed 2026-05-06), `kad-xyz/spbstu-mcp` **8** (decline halted, −58% from peak holds). None archived; the licence column holds on all sixteen. 🔴 **The four mandated English-prose legs returned zero unheld education repositories for the forty-seventh consecutive pass.** 🔵 **`iblai/sis` — the vendor-marketed "open source Agentic SIS" that an `ibl.ai` post dated 2026-11-16 is again presenting as a self-hostable SIS, and that search results now surface as current — measures `1 ★`.** This base already recorded it as an `MIT` *front end* whose README directs you to an enterprise licence for the backend; the star count is the cheapest available corroboration. See `agents/trending.md` `940-F5`–`940-F6`.

**Latest sweep — `p939` (2026-11-21), a second verification pass on the same day.** 🔵 **`rotation.json` *still* pointed at education after `p938` pushed its ingest at `10:47Z` without advancing it — the push-but-don't-advance half of the `p936` pattern, now seen a third time.** 🟢 **This pass reproduces `p938` and corrects nothing in it.** Twelve anchors re-measured ~3h later, all live, none archived, licence column holds: `HKUDS/DeepTutor` **61,217** `Apache-2.0`, `THU-MAIC/OpenMAIC` **44,053** `MIT`, `patchy631/ai-engineering-hub` **42,046** `MIT`, `amosblomqvist/learnharness` **10,813** `AGPL-3.0`, `openedx/openedx-platform` **8,250** `AGPL-3.0`, `withmarbleapp/os-taxonomy` **7,791** `ODbL-1.0`, `CaviraOSS/PageLM` **2,071** `NOASSERTION`, `molly554/whiteboard-ai-tutor` **494** `MIT`, `Li-Evan/BloomTutor` **324** `MIT`, `CAHLR/OATutor` **284** `MIT`, `kad-xyz/spbstu-mcp` **8** `MIT`, `gnmyt/Quizzle` **37** `MIT` (still pushed 2026-05-06). 🟢 **`molly554/whiteboard-ai-tutor` moved `491 → 494` in roughly three hours, which upgrades `T77` from a retrospective inference to a prospective observation** — `p938` reasoned backwards from a 42.3% star error to a growth rate; `p939` measured the rate directly. See `intel/trends.md` **`T79`**. 🟢 **Both `NOASSERTION` grants byte-read independently and 2 of 2 reproduce exactly** — `CaviraOSS/PageLM` is the bespoke **"PageLM Community License"** (non-commercial; a client engagement is Commercial Use by its own definition) and `xiaoyang111222/cn-math-taxonomy` is **`CC BY-NC 4.0`**; the rule that **a `NOASSERTION` SPDX is a pointer, not a licence** is evidenced twice more. 🟢 **670 distinct real addresses re-resolved, 670 live, zero dead**, and **1,228 of 1,228 header-shaped table lines proven to be followed by a separator row — zero placeholder rows live as data anywhere in this base.** 🔴 **The four mandated English-prose legs returned zero unheld education repositories for the forty-sixth consecutive pass** — all seven candidates they surfaced are already held, at 22 to 1,288 mentions each. 🔴 **The regulatory leg found the finding of the pass, and it is not about a repository: Vietnam is the only jurisdiction on this base's evidence with an enumerated education-AI high-risk list *and* a live filing portal** (`ai.dda.gov.vn`, operational since 2026-08-28; education is **3 of 46** listed systems), while the EU's Annex III education date stays in dispute — see `intel/trends.md` **`T78`** and `compose/patterns.md` **`P497`**. See `agents/trending.md` `939-F1`–`939-F5`.

**Latest sweep — `p938` (2026-11-21), a verification pass.** 🔵 **`rotation.json` still pointed at education while this base's remote already carried `p937`'s ingest — so this pass verified rather than rewrote, and the verification found two live defects in this table.** 🟢 **Every `github.com` address written across the six live content files was re-resolved: 683 distinct slugs, 682 live by `git ls-remote`, and the single non-resolving string is `OWNER/REPO` inside a prose sentence about a `curl` command, not a data row (line 1540).** 🔴 **`molly554/whiteboard-ai-tutor` was published here as `345 ★` and measures `491` — understated by 42.3%**, the largest single-cell star error this base has recorded, and it is the *fast-growing new entrant* the cell's own prose names: the faster a repo grows, the more a carried number errs **downward**. 🔴 **`kad-xyz/spbstu-mcp` has declined a third time — `19 → 10 → 8 ★`, −58% from peak** — while the repo stays alive (`MIT`, pushed 2026-11-19). Sustained un-starring over three measurements is no longer an anomaly; it is a signal, recorded as `intel/trends.md` **`T77`**. 🟢 **Eleven other anchors re-measured, all live, none archived, and the licence column holds** — `HKUDS/DeepTutor` **61,206** `Apache-2.0`, `THU-MAIC/OpenMAIC` **44,052** `MIT`, `patchy631/ai-engineering-hub` **42,045** `MIT`, `amosblomqvist/learnharness` **10,803** `AGPL-3.0`, `xiaoyang111222/cn-math-taxonomy` **8,798** `NOASSERTION`, `openedx/openedx-platform` **8,250** `AGPL-3.0`, `withmarbleapp/os-taxonomy` **7,791** `ODbL-1.0`, `CaviraOSS/PageLM` **2,071**, `chadyi/StudyOnTV` **1,742**, `Li-Evan/BloomTutor` **324**, `CAHLR/OATutor` **284**. 🟢 **`openedx/openedx-platform` resolved normally on `search/repositories` this sweep**, so `p901`'s `422` false-absence on the AGPL anchor of the whole LMS tier **did not recur** — the false-absence class is intermittent per repository, not a stable property of the slug, which is the characterisation to carry forward rather than the `422`. 🟡 **`gnmyt/Quizzle` — `p928`'s "largest genuine education repository in the entire haul" — holds at 37 ★ with its last push on 2026-05-06**, six and a half months quiet; the ceiling `p928` found is not merely low, it has stopped moving. 🔴 **The four mandated English-prose legs returned zero unheld education repositories for the forty-fifth consecutive pass** — the two global agent legs returned only general-purpose listicles (`dev.to`, `agenta.ai`, `nocobase.com`, `agnt.gg`) and, for education specifically, re-named `HKUDS/DeepTutor` and `amosblomqvist/learnharness`, both already on this shelf. See `agents/trending.md` `938-F1`–`938-F4`.

**Latest sweep — `p929` (2026-11-19).** 🔴 **`p927`'s published leg table dropped the qualifier that produced ten of its numbers.** `p928` compared itself only against the 20 legs `p927` ran unqualified; the other fifteen included **ten carrying an undisclosed `stars:>N` floor**, published as bare `topic:X` — `topic:quiz` as **139** against a true **7,230**, `topic:educational` as **176** against **7,505**, **27.4× concealed on the mean**. The floor is the filter `926-F2` ruled out and `p904` showed deletes the **6 ★** regional tail, which is `928-F2`'s ≤2 ★ finding seen from the other side (`929-F1`, gate `929-G1`, `T71`). 🔴 **`928-F5`'s auto-solver tier is six, not three** — the two it missed attack **the detectors** (Turnitin, GPTZero) and **all four major LMS platforms at once**, so neither switching platform nor falling back to detection is a mitigation (`929-F2`, `T72`, `P57`). 🟢 **40 grants byte-read, 40 of 40 resolved, zero 404s**; 31 of 31 addresses re-verified; **18 agent rows shelved below**, none of them in `p928`'s haul. See `agents/trending.md` `929-F1`–`929-F6`.

**Latest sweep — `p928` (2026-11-19).** 🟢 **`927-R1` asked for the page cap to be removed; `p928` removed it and the answer inverts four passes of expectation.** Star-band sharding (`compose/code/p928-starband-shard/`, **25 legs → 223 shards → 588 calls**) retrieved **21,238 unique repositories** — on the 20 legs `p927` ran unqualified, **7,446 of 7,965 (93.5%)** against `p927`'s **2,000 (25.1%)**. 🔴 **The 20,203 unheld rows contain 1,065 permissive, live, education-domain AI repositories, and 966 of them (90.7%) have two stars or fewer.** The largest genuine education repository in the entire haul is **`gnmyt/Quizzle` at 37 ★**; the only row above 200 ★ is a **homonym**. **Population rose 208-fold since `p925` and the ceiling did not move** — see `intel/trends.md` **`T68`**. 🟢 **13 rows shelved, 22 grants byte-read, zero 404s**; three agent rows added below, eight to `repos/foundations.md`. 🔴 **A control on `p927`'s 37 byte-read grants reported 32 divergences and every one was manufactured by the control itself** — `p927`'s grants are sound, **37 of 37 reproduce exactly** (`928-G1`, `T69`). 🔴 **`T70` is new and it bites this table's licence column: a Rust crate granting `MIT OR Apache-2.0` has no root `LICENSE`, and `search/repositories` flattens all three such repos found to plain `Apache-2.0`, always discarding the MIT half** — one published row (`RWTH-OS/eduOS-rs`) carried the flattened value and is corrected this pass.

**Latest sweep — `p927` (2026-11-19).** 🔴 **`p926` wrote `926-R1` — *a discovery channel is exhausted only against the vocabulary it was asked with* — and `p927` is the measurement that confirms it.** 35 topic words neither `p925` nor `p926` asked returned **2,298 repositories this base has never named**, against the 8,432 it has ever held: **3.8× `p926`'s own record**. 🔴 **And the number is a floor, not a measurement** — fifteen of the 35 legs reported a `total_count` larger than the 100-row page this base fetches (`topic:student-management` **1,651**, `topic:ai-tutor` **986**, `topic:study-tools` **817**). **36 grants byte-read, 36 of 36 resolved, zero 404s**; 34 rows shelved; **first `0BSD` row**. Anchors re-measured: `HKUDS/DeepTutor` **60,781**, `THU-MAIC/OpenMAIC` **43,953**, `amosblomqvist/learnharness` **10,465**, `openedx/openedx-platform` **8,247**, `withmarbleapp/os-taxonomy` **7,759** `ODbL-1.0`, `CAHLR/OATutor` **283** — no renames, none archived, licence column holds. 🔴 **One published row of this table is materially qualified: `CAHLR/OATutor`'s "open problem banks" live in a separate repository with no licence file at all — see `927-F3`.**

**Latest sweep — `p926` (2026-11-19).** 🟢 **`p925` opened the topic channel and emptied the five
topics it asked. `p926` measured the next layer down: inside that same channel, yield is governed by
*which topic words were asked*, not by supply.** Re-running `p925`'s own legs returns almost nothing
(`topic:edtech` **1** unheld, `topic:education topic:ai` **2**, `topic:ai-education` **0**,
`topic:lms` **2**, `topic:e-learning` **2**) — `p925`'s intake worked. Thirteen topics it never
asked return the rest: `topic:student-information-system` **81**, `topic:mooc` **81**,
`topic:knowledge-tracing` **73**, `topic:adaptive-learning` **67**,
`topic:open-educational-resources` **67**, `topic:language-learning` **39**, `topic:courseware`
**37**, `topic:teaching` **34**, `topic:curriculum` **22**, `topic:exam` **21**,
`topic:intelligent-tutoring-system` **18**, `topic:spaced-repetition` **14**, `topic:classroom`
**12**. **30 legs, 601 repositories this base has never held**
(`evidence/topic-vocabulary-yield.2026-11-19-p926.tsv`,
`evidence/unheld-backlog.2026-11-19-p926.tsv`). 🔵 **The operative rule — `926-R1`: a discovery
channel is exhausted only against the *vocabulary* it was asked with. `p925` retired "the shelf is
exhausted"; `p926` retires "the topic channel is exhausted" the same way, and the next pass should
assume the same of its own leg list.**

🟢 **24 grants byte-read, 24 of 24 resolved, 22 MIT + 2 Apache-2.0, zero 404s**
(`evidence/grant-byte-read.2026-11-19-p926.tsv`). Thirteen are shelved in this table below and seven
in `repos/foundations.md`; two platforms went to `verticals/solutions.md`.

🔴 **Two rows were measured and refused, and the reasons matter more than the rows.**
**`openaisolutions/AutodidactAI`** (MIT, 12 ★, pushed 2026-11-12) passed every mechanical filter this
base applies — permissive grant, byte-read, recently pushed, education description — and its own
README says it is *"a proposed AI-driven platform"*, *"currently a theoretical project"* providing
*"a conceptual framework"*. **There is no system.** 🔵 **A licence probe and a push date cannot tell
software from a proposal; only reading the README can**, and this base's intake had no step that
did. **`MLShukai/pamiq-core`** (MIT, 29 ★) is real and well-kept but is a general real-time adaptive
*agent framework*, not education software — off-domain, recorded so it is not re-proposed.

🟡 **Shelf re-measure, all 301 published rows** (`evidence/shelf-remeasure.2026-11-19-p926.tsv`):
**40 star cells moved**, **0 renames**, **0 newly archived**, and the licence column held — the only
three divergences from SPDX are the three this base already carries as known
(`adaptlearning/adapt_authoring` bare `GPL`→`GPL-3.0`, `jitsi/jitsi-meet` conjunctive, and
`yinuoguan/nengdou-ai-review-helper-web` `Apache-2.0`/`MulanPSL-2.0`). Largest movers:
`HKUDS/DeepTutor` **+299**, `amosblomqvist/learnharness` **+244**, `molly554/whiteboard-ai-tutor`
**+83**. 🔴 **`kad-xyz/spbstu-mcp` fell 19 → 10 ★ (−47%)** — the first star *decline* of size this
base has recorded; the repo is alive (`MIT`, pushed 2026-11-19), so this is un-starring, not
deletion. Two smaller declines: `boyuchengz/canvas-mcp` −2, `zuhairhalawa/studyai` −1.

🔴 **The false-absence class recurred, and this sweep puts a rate on it: 3 of 301 published rows
(1.0%), and 2 of the 3 were silent.** `mitodl/open-learning-ai-tutor` and
`DaRL-GenAI/instructional_agents` return `total_count: 0` **with no error**;
`tokenaii/horus-taleeq-0.2b-base` returns **HTTP 422**. All three serve `LICENSE` and `README.md`
`200` on `raw.githubusercontent.com` and all three are **MIT**
(`evidence/false-absence.2026-11-19-p926.tsv`). 🔵 **The batch sweep that found them reported
`errors: 0`.** A batched `repo:`-qualified query drops a missing row without saying so, so **a batch
count is not a liveness check** — reconcile the returned set against the requested set, which is how
these three surfaced.

**Latest sweep — `p925` (2026-11-19).** 🟢 **The forty-fourth consecutive English-prose nil is a
property of the query shape, not of the supply — and this pass measured that rather than reporting
it again.** The four mandated WebSearch legs ran and returned **zero** unheld education repositories
for the forty-fourth consecutive pass. The same budget spent on **topic-qualified repository search**
(`gh api search/repositories` over `topic:edtech`, `topic:ai-education`, `topic:education topic:ai`,
`topic:lms`, `topic:learning-management-system`, `topic:e-learning`,
`topic:intelligent-tutoring-system`, `topic:assessment topic:ai`, plus four prose qualifiers)
returned **141 repositories, 97 of which this base had never held**. 🔴 **So the standing sentence —
"the English-language agent shelf is exhausted" — was never measured against a topic-qualified
channel, and it is wrong.** Thirty-five were shortlisted and **35 of 35 had their grant byte-read**
from `raw.githubusercontent.com`; **19 are permissive and new** and are shelved below.
🔴 **Two high-star education repositories are licence traps that a star filter cannot see:**
`CaviraOSS/PageLM` (**2,070 ★**) publishes a bespoke *"PageLM Community License"* that forbids any
use "in connection with any business, revenue-generating activity" — **a consultancy engagement is
Commercial Use** — and `chadyi/StudyOnTV` (**1,779 ★**) is *"Source Available — Personal Use Only"*,
forbidding commercial use **and** redistribution. Both read `NOASSERTION` on the search channel.
🔴 **And `xiaoyang111222/cn-math-taxonomy` — 8,648 ★, 1,644 knowledge points, 2,403 prerequisite
edges — is `CC BY-NC 4.0`**: the APAC analogue of `withmarbleapp/os-taxonomy`, and the first
curriculum graph on this base carrying a *NonCommercial* term. 🔵 That is `intel/trends.md` **`T25`**
landing a second time, at eight thousand stars. See `agents/trending.md` `925-F1`–`925-F7`.

**Latest sweep — `p924` (2026-11-19).** 🔴 **No remeasure of this file's rows and no new agent rows
— the forty-third consecutive nil at the agent layer.** The eight mandated English legs returned
**zero repositories** and **21 of 24 named facts this base already holds**; the one repository the
legs named that is on this shelf, `ljvmiranda921/calamanCy`, re-read **hash-identical**
(1,095 B, `sha256₁₂ 09da5a2dfb62`) — a control, not a discovery. 🟢 **What changed for this file is
the authority that grades every licence cell in it.** `923-G1` asked whether `923-F1`'s defect — a
detector keyed on a family's *current* name — reaches other families. Run over **37 canonical
licence texts** through a primary legal-text channel that did not exist for this base yesterday
(`spdx/license-list-data` on `raw.githubusercontent.com`, 37/37 `200`), the unmodified authority
produced **seven defects**: 🔴 `AGPL-1.0` → **`GPL`** (the network-use disclosure clause vanishes
from the cell), 🔴 `LGPL-2.0` → **`GPL-2.0`** (weak copyleft published as full copyleft, *with a
version*, so the cell reads as finished), 🔴 **the Unlicense — a public-domain dedication — →
`NONCOMMERCIAL-TERM`**, 🔴 `CC-BY-3.0` → `CC-UNSPECIFIED`, 🔴 `Artistic` and `Zlib` invisible, and
🔴 **`BSD-4-Clause` indistinguishable from `BSD-2-Clause`** though only the first is
GPL-incompatible. 🔴 **The BSD defect has live blast radius on this base: 16 cells carry a bare
`BSD`.** The four named ones were re-read structurally this pass — **none is 4-clause**, so no live
cell is GPL-incompatible through the advertising clause, but two are BSD-3 and two are BSD-2, which
differ in the non-endorsement obligation a client inherits when they ship a branded derivative.
🔵 **And the sizes refute the cheap fix**: `apereo/java-cas-client` is **1,522 B and 2-clause-shaped**
while `christophse/django-lti-tool` is **1,524 B and 3-clause** — two bytes apart, different
licences, which is `920-G2`'s size axis failing one more time and `923-F3`'s structural method
working. The other six families have **no** live cell. See `agents/trending.md` `924-F1`–`924-F7`,
`924-F12` and `924-R1`.

**Latest sweep — `p922` (2026-11-19).** 🔴 **No remeasure of this file's rows and no new agent rows
— the forty-first consecutive nil at the agent layer**, and the budget went where `921-G5` said it
should. The eight mandated English legs returned **zero repositories** and **12 of 12 named facts
this base already holds**; the two substrate legs returned **18 repositories byte-read, 18 unseen**.
🟢 **What changed for this file is a rule, not a row.** `922-R1` — the role test `921-G3`
prescribed — is now binding on every tier verdict this base publishes: *the passing member must be
the tier's general artefact, not an adjacent single-purpose tool and not a catalogue, and a
copyleft pass is published as `DELIVERABLE — COPYLEFT`.* It re-grades Portuguese from DELIVERABLE
to **NOT**. 🔴 And `921-R1`, published one pass ago as the mechanism behind every tier verdict in
this base, **scored 4 of 10 against tiers chosen to break it and is retired** — along with the
successor `p922` pre-registered, which scored 1 of 4. See `agents/trending.md` `922-F1`/`922-F2`
and the twenty-tier table in `repos/foundations.md`.

**Latest sweep — `p921` (2026-11-19).** 🔴 **No remeasure of this file's rows this pass, and no
new agent rows — because the agent layer returned nothing again and the substrate layer returned
everything.** The four discovery legs were Turkish, Arabic, Indonesian and Indic *language
substrate*, not education agents: **16 repositories byte-read, 16 this base had never held**, against
the eight mandated English legs' **zero** (fortieth consecutive nil). 🟢 The result corrects a
sentence this file's companion shelf has carried since `p903` — *"at the agent tier in Arabic,
Persian, Hebrew and Turkish there is nothing to adopt"* — which is true **at the agent tier** and was
being read as the whole verdict: `ahmetaa/zemberek-nlp` is **1,379 ★, Apache-2.0 (byte-read; the
search channel says `NOASSERTION`), pushed 2026-11-17**. 🔵 **The operative rule for this file:
a tier verdict that does not name its layer is not a verdict** — see `agents/trending.md` `921-F3`
and `921-R1`.

**Latest sweep — `p919` (2026-11-19).** 🔴 **No full remeasure this pass — deliberately.** The `p918` sweep is hours old and `p894`'s cadence note stands: the largest intra-day move across ~30 tracked repos was +21 stars on a 60,000-star repo. Spot check only: `HKUDS/DeepTutor` **60,684** `Apache-2.0` (p918: 60,675). The budget went to `918-G7` instead, and it returned **14 repositories this base had never seen** against the global English leg's **zero** — the 39th consecutive nil at the top of the English-language shelf. New tier below: **Indonesia and Thailand**.

**Previous sweep — `p918` (2026-11-19).** 21 of 22 anchor rows re-resolved on `search`
([record](../evidence/shelf-remeasure.2026-11-19-p918.tsv)): `OpenHands/OpenHands` **93,816** `MIT`,
`microsoft/ai-agents-for-beginners` **80,443** `MIT`, `crewAIInc/crewAI` **61,093** `MIT`,
`HKUDS/DeepTutor` **60,675** `Apache-2.0` (p917: 60,661), `langchain-ai/langgraph` **45,154** `MIT`,
`THU-MAIC/OpenMAIC` **43,940** `MIT`, `patchy631/ai-engineering-hub` **42,021** `MIT`,
`withmarbleapp/os-taxonomy` **7,729** `ODbL-1.0`, `ls1intum/Artemis` **833** `MIT`,
`PrairieLearn/PrairieLearn` **533** `NOASSERTION`, `CAHLR/pyBKT` **292** `MIT`.
🔴 **`openedx/edx-platform` was absent on `search` for the third consecutive day** — `Validation
Failed` — while `raw.githubusercontent.com` serves `200` on `master/README.rst` *and*
`master/LICENSE`. Three days is not a transient; see `agents/trending.md` `918-F5`.

**Previous sweep — `p917` (2026-11-19).** All **199** addresses in this file re-probed.
`search/repositories` resolved **195**: `OpenHands/OpenHands` **93,811** `MIT`,
`microsoft/ai-agents-for-beginners` **80,437** `MIT`, `crewAIInc/crewAI` **61,093** `MIT`,
`HKUDS/DeepTutor` **60,661** `Apache-2.0` (p901: 60,405), `langchain-ai/langgraph` **45,152** `MIT`,
`THU-MAIC/OpenMAIC` **43,939** `MIT` (p901: 43,894), `patchy631/ai-engineering-hub` **42,021** `MIT`
(p901: 41,998). 🔴 **Three rows are live on `raw` and ABSENT on `search`** —
`DaRL-GenAI/instructional_agents` and `mitodl/open-learning-ai-tutor` return `total_count: 0` with
no error at all, `TokenAII/horus-taleeq-0.2b-base` returns `Validation Failed`, and all three serve
a `200` README. **`p916`'s `openedx/edx-platform` absence re-probed one day later and reproduced**,
in the same *loud* shape — so there are **two** absence shapes, not three, and the silent one is the
dangerous one. Rate on this shelf: **3 of 195 (1.5%)**. See `agents/trending.md` `917-F9`.

🔴 **`p902` refused three rows that would have landed in this file, and they were fabricated.**
`p901` recommended growing this base by auditing it against a stranger's curated list. `p902` ran
that method over five unaudited indexes. The most topically-relevant one —
`brandonhimpfen/awesome-ai-in-education`, republished byte-for-byte as
`awelist/awesome-ai-in-education` (both `sha256₁₂ 98e1aef693cd`) — has an **"Intelligent Tutoring
Systems" section in which all three entries are unusable**: `CTAT/CTAT` and
`tutoringkit/tutoringkit` **do not exist on any channel** (`404` on every `raw` path, `422` on repo
search, and for `tutoringkit` no such owner), and `github.com/khan` is an **owner page** described as
*"reference architectures and pedagogical prompt structures"*. The third fabricated slug,
**`CAI-BKT/pyBKT`, is a wrong-owner variant of `CAHLR/pyBKT` — which this base already holds, with a
byte-read MIT grant** — so an importing pass would have published a dead link beside the working row
for the same software. 🟢 **Nothing from that list entered this file.** The existence gate this
implies is `902-G2`; the full audit is `agents/trending.md` `902-F2` and
[the record](../evidence/curated-index-fabrication.2026-11-18-p902.tsv).

🟡 **`p902` also found the first repository this base can prove is real and cannot measure.**
`mwouts/jupytext` returns `raw` `200` with an `MIT License` title line and `422` from
`gh api search/repositories`, which is this base's only star channel. It is published in
`repos/foundations.md` with **stars recorded as `unmeasurable`, not estimated** — see `902-G3` for
the appendix change that makes that a first-class value.

**Latest sweep — `p909`, and it is the first census of *every* address in this file rather than a
cohort.** All **345** distinct repository addresses across this file, `repos/foundations.md` and
`verticals/solutions.md` were probed on both channels: **343 resolved**, 1 was a metasyntactic
artefact of the gate rather than a row (`909-G3`), and 1 returned `NORESOLVE` on a 9-path ladder
**while being alive** — `projectfedena/fedena`, `404` on `README.md`/`.gitignore`/`LICENSE` and
`200` on `Rakefile` (`909-F1`). 🔴 **The star-unmeasurable class `p902` opened with one
repository is seven**: `darl-genai/instructional_agents`, `mitodl/open-learning-ai-tutor`,
`mwouts/jupytext`, `digitalcredentials/learner-credential-wallet`, `longsightgroup/qti3`,
`openolat/qtiworks`, `tokenaii/horus-taleeq-0.2b-base` — every one `raw` `200`, every one `422`
from the only star channel **when queried individually**. They keep their rows and **none gets an
estimate**. 🔴 **SUPERSEDED IN `p930` FOR FOUR OF THE SEVEN.** A `422` on `repo:owner/name` means
*no repository at that address* — which a **rename** produces exactly as reliably as an index gap.
`git ls-remote` follows GitHub's rename redirect, so identical `HEAD` at a candidate address with
`fork=False` proves identity by commit SHA: `mwouts/jupytext` → **`jupytext/jupytext`** (7,281 ★),
`digitalcredentials/learner-credential-wallet` → **`ryjones/learner-credential-wallet`** (91 ★),
`jnehring/awesome-low-resource-languages` → **`commoncrawl/awesome-low-resource-languages`** (2 ★),
`tokenaii/horus-taleeq-0.2b-base` → **`tokenaillc/Horus-Taleeq-0.2B-Base`** (1 ★). **All four are
measurable at the new address.** Only `DaRL-GenAI/instructional_agents`, `OpenOLAT/qtiworks` and
`mitodl/open-learning-ai-tutor` are live *and* genuinely absent from the index — and each of those
three **owners** is indexed (15, 7 and 186 repositories), so the exclusion is per-repository. 🔵 **Both channels now have a measured failure direction**, which is why the
two-channel rule is load-bearing rather than belt-and-braces: `fedena` is search-measurable and
raw-unresolved; those seven are raw-alive and search-unmeasurable.

🟢 **The shelf's licence posture, measured for the first time (337 addresses the search channel
could read):** MIT **151**, Apache-2.0 **65**, BSD-3-Clause 13, ISC 3 → **232 permissive =
68.8%**. `NOASSERTION` **29** (8.6%, byte-read required — `906-G1` showed that field errs in
*both* directions), AGPL-3.0 26, **`NONE` 18**, GPL-3.0 16, LGPL-3.0 4, GPL-2.0 3, ECL-2.0 3,
MulanPSL-2.0 3, and ODbL-1.0/CC0-1.0/CC-BY-4.0 one each — 🟡 **those last three are data and
content licences, not software grants.** 🔴 **23.3% of this shelf is copyleft or carries no grant
at all**, which turns this base's long-standing impression that education's open supply is
licence-trapped into a measured share.

**Cadence note.** The largest intra-day move across ~30 tracked repos was +21 stars on a
60,000-star repo. Star counts are a **daily** metric; remeasuring hourly buys nothing and the
call budget belongs in regional research instead.

**p894 (this pass) attacked this file's own declared gaps instead of re-measuring known
cohorts, and two of them were wrong in the same direction.** Special education and automated
grading were both recorded here as categories with *nothing in them*; both are populated, and
both were measured in one batch today — **special education tops out at 1 ★, automated grading
at 0 ★, with three of seven grading repos carrying no licence at all.** The registrarial gap
turned out to be half wrong in a more useful way: the agent layer really is missing, but the
**permissive platform underneath it exists** (`UniTime/unitime`, Apache-2.0, 360 ★, pushed
2026-11-17) and had fallen out of `verticals/solutions.md` in the 2026-11-18 rewrite. All three
gap entries below are rewritten with today's measurements, and the detail is in
`agents/trending.md`. Spot check only on the giants (`DeepTutor` 60,258 → **60,274**, `OpenMAIC`
43,874 → **43,878**, `LearnHarness` 10,002 → **10,020**) — a fifth consecutive confirmation of
the daily cadence. **Full sweep still due 2026-11-19.**

🔴 **p900 added a third verification channel, and it changed what the first two mean.** The
two routes above answer *"what does GitHub's search index say about this repository"*. They do
**not** answer *"does this address resolve"* — and this base had been reading the first as the
second. Measured this pass over 50 addresses `search/repositories` reported as non-existent:
**22 of them (44%) return `200` on `raw.githubusercontent.com`**, four as rename redirects and
the rest simply absent from the search index. 🔵 **An existence claim now requires both
channels**, and where a repository is reachable but unindexed its row carries *"not in the
search index"* in the ★ column rather than a number — **an honest blank, not a zero.** Eight
such rows were promoted this pass out of this base's own `logged-not-shelved` ledger, where
they had been logged between 5 and 14 times and never given a row. Detail and the retraction of
p899's phantom are in `agents/trending.md` p900.


🔴 **p899 (this pass) added 18 rows — the largest single-pass addition this table has made — and
every one of them was already inside this KB.** Not one came from a new web search. They came
from two places: this base's own `evidence/logged-not-shelved.2026-11-16-p860.tsv` ledger, and a
**description-filtered** discovery leg run per `898-G2`'s acceptance test. **The finding is about
this KB's promotion step, not about the ecosystem.** Measured today: of the 40 most-logged
unshelved addresses, **36 are still unshelved**, and they include **`virgiliojr94/book-to-skill`
at 38,369 ★ under MIT** — which would rank **third in this table** — plus seven more permissively
licensed repositories above 1,000 ★. Meanwhile this table publishes rows at 0 ★, 4 ★, 10 ★ and
12 ★. **Discovery was never the bottleneck; promotion was.**

🔴 **A standing claim in this file was refuted by that measurement.** The "tutor as an agent
*skill*" cohort was recorded across two passes as *"topping out at 118 ★"* (later 125 ★). It tops
out at **38,369 ★**. The ceiling was an artefact of ranking a poisoned keyword, and `898-G2` had
already diagnosed the poisoning without anyone re-running the leg.

🟢 **Origin placement is now instrumented, and it rejected two of its own candidates.**
`compose/code/p899-origin-strip/` ships per `898-G1` with 36 controls and the `aula` README as a
named negative fixture. It placed three repositories on dispersed, exclusive-marker evidence
(spread ≥ 0.96) and **refused two that a naive reading would have placed** —
`book-to-skill` (Cyrillic, spread **0.001**: a language switcher) and `rumi-platform`
(Devanagari, spread **0.001**: a supported-languages list). A language list is evidence of
*translation* or of a *target market*; it is never evidence of origin.

**p897 (this pass) changed no row in the table below, and that is the finding.** It ran the job
`p896` left open — a licence re-read of every unresolved row — and **five of seven were wrong as
recorded**, but all five live in `repos/`, not here. It also ran the first **discovery leg** since
`p893` (`p896` ran none): three new MIT entrants, all byte-read, **none promoted** — `lynote-ai/ai-tutor`
(82 ★, two days old), `armanakh/atlas-of-intelligence` (38 ★) and `altuzar/OpenFounderSchool` (27 ★)
are all sub-100 ★ and under three weeks old, and this KB's own cohort evidence is that such repos
churn. They are in `agents/trending.md` with a watch condition. The same leg **replicated finding
`724-S`**: the highest-starred result for an education-agent query was a **stock-valuation tool**,
and 6 of 11 hits above 10 ★ were not education at all. Spot check only — `DeepTutor` 60,274 →
**60,323**, `OpenMAIC` 43,878 → **43,887**, `LearnHarness` 10,020 → **10,086** — a **sixth**
consecutive confirmation of the daily cadence. **Full sweep still due 2026-11-19.**

**p895 (this pass) ran the first dedicated *supply-side* leg on Africa and the Middle East — the
oldest standing gap in this file — and it moved three ways.** The Africa-origin agent two passes
had failed to locate **exists** (`Eddy-Emmanuel/EduNaija-LLM`) and is **unlicensed, 1 ★ and
eleven months idle**, so it earns no row; reading it **corrected this KB's own description of
the paper behind it**. The second standing lead, `AFRILANGTUTOR`, **is not on GitHub at all**.
And the "nothing from Africa" claim was refuted by this base's **own deleted row** —
`elimu-ai/webapp`, MIT, 41 ★ / 67 forks, pushed 2026-11-17, **absent from every live shelf**
though the history records it as placed. **That is the second consecutive pass to find a row
deleted by a rewrite** (p894 found the same for `UniTime/unitime`), which makes it a process
defect rather than an accident: the recommended next job is a shelf-vs-history slug diff in
`compose/code/`. The LATAM gap bullet was also **stale against the table directly above it**
and is corrected. No row was added to the table this pass.

**p893 ran a full discovery leg and it changed the table's shape.** Ten agents were
added — the largest single-pass addition this KB has made — including **LearnHarness
(AGPL-3.0, 10,002 ★)**, which did not exist on 16 October 2026 and is now the third-largest open
education agent in the world. p893 also closed the table's most embarrassing hole: **there was
no Moodle MCP server in it**, despite Moodle being the most-installed LMS on earth. There are
now two, MIT, read-only and read-write. The two giants were spot-checked rather than fully
swept (`DeepTutor` 60,235 → **60,258**, `OpenMAIC` 43,868 → **43,874**), consistent with the
daily cadence finding below. **Full sweep still due 2026-11-19.**

**p892 spot-checked again** (`DeepTutor` 60,210 → **60,235**, `OpenMAIC` 43,859 → **43,868**,
every row below 40k ★ unchanged) — a third consecutive confirmation of the daily cadence. p892
spent its budget on the two gaps `intel/market.md` named highest-value (**India**, **Saudi
Arabia**) plus an agent-discovery leg, which found the two rows marked *Added p892*. **Full
sweep due 2026-11-19.**

**p891 acted on that note.** This pass ran **no full star sweep** — it spent the budget on four
gap-directed regional legs instead (Article 4 / Africa / Middle East / Canada), all four of
which closed a declared gap in `intel/market.md` or `intel/trends.md`. One spot check:
`HKUDS/DeepTutor` 60,186 → **60,210** (+24 in a day), consistent with the cadence finding.
**Star figures in this table are therefore as at p890 unless marked otherwise**, and one agent
(`Claw-ED`) was added with freshly measured figures. Full sweep due next calendar day.

## Education-specific agents

Built for teaching, tutoring or assessment — not general frameworks pointed at a classroom.
Sorted by stars.

| Agent | Repo | Licence | ★ | Last push | What it does | Origin |
|---|---|---|---|---|---|---|
| **DeepTutor** | https://github.com/HKUDS/DeepTutor | Apache-2.0 | 61,206 | 2026-11-18 | Agentic personalised tutoring grounded in the student's own material, with persistent learning history. Hit #1 on GitHub trending 28 Oct 2026; first released Dec 2025. Paper: arXiv 2604.26962. **The single largest open education agent in existence.** 🔴 **Not reproducible from its own manifests (measured p905):** `requirements.txt` is a 104-byte `-r` pointer into `requirements/full.txt`, which fans out to 19 generated `requirements/modules/*.txt` files; **74 unique packages, 1 exactly pinned** (79 `>=`, 36 `<`). Vendoring it at a SHA pins the source and not the dependency set. 🔴 Its `LICENSE` is a hand-edited Apache-2.0 (`560-D`) and will trip a byte-identity scanner. | APAC — HKU Data Intelligence Lab |
| **OpenMAIC** | https://github.com/THU-MAIC/OpenMAIC | MIT | 44,052 | 2026-11-18 | Multi-agent AI classroom: agents generate slides, quizzes and project-based activities and grade quiz answers. `v1.4.2` (2026-11-09) added course-level undo for manual edits and agent runs. Relicensed to MIT at `v0.3.0`, Jun 2026. 🔴 **Not reproducible from its own manifests (measured p905):** `package.json` declares **178 npm packages** (145 prod + 33 dev) with no lockfile on any path probed. | APAC — Tsinghua University |
| **LearnHarness** | https://github.com/amosblomqvist/learnharness | **AGPL-3.0** | 10,803 | 2026-11-12 | Desktop agent harness that *measures* what the learner understands before it teaches: probe → dependency-map the route to the goal → teach one reasoning step at a time → separate retrieval-practice sessions, all carried across sessions by a persistent knowledge graph. **Added p893. Created 2026-10-16 — 0 → 10,002 ★ in 27 days, the fastest growth this KB has recorded for any education repo**, and now the third-largest open education agent in existence. **AGPL-3.0, byte-read from `LICENSE@main`. Not usable in a closed derivative** — read it as the reference design for learner-state modelling, the capability every other tutor in this table lacks. No published learning-outcome study; users report being tested before being taught. | Global |
| **frametell** | https://github.com/sitor-ai/frametell | **AGPL-3.0** | 513 | 2026-11-12 | Turns source material into explainer videos via an "AI director" agent. Local-first and model-agnostic. **Added p893.** The only open *content-production* agent in this table — courseware generation rather than tutoring. AGPL. | Global |
| **ai-shifu** | https://github.com/ai-shifu/ai-shifu | Apache-2.0 | 332 | 2026-11-18 | Author a course by typing it: the AI delivers the teaching and answers questions inside the flow the author scripted. **Added p893.** Permissive, pushed today, and the clearest open example of *authored* AI teaching — the script constrains the model, which is the control structure Oklahoma-style "no AI-only" rules actually require. | APAC |
| **Moodle-MCP** (Faixiang) | https://github.com/Faixiang/Moodle-MCP | MIT | 209 | 2026-11-01 | Zero-dependency MCP server over the Moodle Web Service API: courses, assignments, quizzes, deadlines, files. **Read-only by design.** **Added p893 — the first Moodle MCP server this table has ever carried**, which was a hole given Moodle is the most-installed LMS on earth. Ships a companion agent skill, https://github.com/Faixiang/Moodle-Course-Watch (MIT, 0 ★), that diffs new coursework and lists what is still unsubmitted. README localised into 10 languages. | APAC |
| **edumcp** | https://github.com/aieducations/edumcp | Apache-2.0 | 155 | 2025-05-05 | An attempt to standardise MCP for education applications. **Added p893 as a cautionary entry: 155 ★ and untouched since May 2025.** The idea was early and right; the project is dormant. Read the protocol sketch, do not depend on it. | Global |
| **gen-mentor** | https://github.com/GeminiLight/gen-mentor | **CC0-1.0** | 137 | 2026-10-23 | Reference implementation for *GenMentor* (WWW '25 oral): a multi-agent framework for goal-oriented, skill-gap-aware learning — it infers the gap between the learner's current skills and a target role, then plans content against it. **Added p893.** **Licence is CC0-1.0, byte-read** — a public-domain dedication, not a software licence, so it carries no patent grant and no warranty disclaimer. Legally the most permissive row here and the least conventional; have counsel confirm before shipping it. | APAC |
| **Mentingo** | https://github.com/Selleo/mentingo | MIT | 109 | 2026-11-18 | Self-hosted **AI-native LMS** with a built-in AI mentor and role-play, white-label and multi-tenant, Postgres + pgvector, one-click AWS Marketplace deploy. **Added p893.** Listed here *and* in `verticals/solutions.md` because it is genuinely both. **Its significance is the licence: an MIT LMS.** This KB's first structural finding is that the platforms clients run are copyleft — Mentingo is the counter-example, and therefore the shortest route to a closed, branded derivative. Corporate L&D and compliance training, not K-12. | EMEA — Poland |
| **canvas-mcp** (Sachdev) | https://github.com/vishalsachdev/canvas-mcp | MIT | 335 | 2026-11-18 | MCP server exposing Canvas LMS — courses, assignments, submissions — as agent tools. | North America — USA |
| **BloomTutor** | https://github.com/Li-Evan/BloomTutor | MIT | 324 | 2026-11-17 | Tutor that structures interaction around Bloom's taxonomy levels. | APAC |
| **OATutor** | https://github.com/CAHLR/OATutor | MIT (1,105 B, byte-read `p927`) | 284 | 2026-11-17 | Intelligent tutoring system with open problem banks and tutoring-effect instrumentation; built for A/B-testable learning research. 🔴 **`p927`: the problem banks are a *separate* repository — `CAHLR/OATutor-Content`, which has no licence file on 14 probed paths and reports SPDX `NONE`.** Its README states **CC BY 4.0** with attribution recorded **per JSON record**, per hint, scaffold and problem. Permissive and usable; the attribution is a **delivery obligation**, not a licence-table cell. See `927-F3`. | North America — UC Berkeley |
| **molly554/whiteboard-ai-tutor** | https://github.com/molly554/whiteboard-ai-tutor | MIT | 🔴 **491 — CORRECTED `p938`, was published here as `345` (+42.3%)** | 2026-11-17 | Whiteboard tutor with animated lessons and interactive playback. Created after Aug 2026 — one of the fastest-growing new entrants. | Global |
| **OpenPronounce** | https://github.com/OpenPronounce/OpenPronounce | 🔴 **AGPL-3.0 — CORRECTED `p913`, was published here as `MIT`** (byte-read `main/LICENSE`, 34,523 B, `sha256₁₂ 0d96a4ff68ad`; title line `GNU AFFERO GENERAL PUBLIC LICENSE / Version 3, 19 November 2007`) | 234 | 2026-11-09 | 🔴 **READ THE LICENCE BEFORE SCOPING THIS ROW.** It was carried as `MIT` and is **AGPL-3.0**: §13 imposes a **network-use source-disclosure obligation**, so offering this as a hosted pronunciation service means offering its source to the users of that service. `P1`, `P9` and `P16` all cite pronunciation or oral assessment — none of them can use this row as a *linked* component of a closed deliverable; it runs as a separate service or not at all (`G1`). Open pronunciation assessment — the language-learning niche where open source is genuinely competitive with commercial APIs. 🔵 **p900: this base logged `halleck45/openpronounce` 5× in its `logged-not-shelved` ledger and nearly promoted it as a second row.** It is a **transfer alias of this repository** — byte-identical `README.md` (`sha256₁₂ a005d079f571`) — caught by the duplicate-subject gate before publication. **The rename mechanism that causes false ABSENCES in the ledger causes false DUPLICATES on the shelf**; both need the canonical name resolved first. | Global |
| **OpenTutor** | https://github.com/zijinz456/OpenTutor | MIT | 182 | 2026-11-17 | Open tutoring agent. | APAC |
| **canvas-mcp** (Cheng) | https://github.com/boyuchengz/canvas-mcp | MIT | 116 | 2026-10-27 | **Read-only** MCP server connecting Claude/ChatGPT to Canvas LMS. A second, independent `canvas-mcp` — read-only by design, which is the safer default for a student-data pilot. | North America |
| **Open TutorAI (CE)** | https://github.com/Open-TutorAi/open-tutor-ai-CE | BSD-3-Clause | 119 | 2026-06-26 | Community edition of a self-hostable tutor platform. Licence text carries an "All rights reserved" header over a BSD-style grant; SPDX confirms BSD-3-Clause. | EMEA |
| **japanese-tutor-mugi** | https://github.com/brian901106/japanese-tutor-mugi | MIT | 105 | 2026-10-28 | Second-language conversation tutor with a **Chinese-language interface teaching Japanese** — the tutor UI and the target language are different, and neither is English. Its design contract is the reusable part: the LLM returns **structured JSON Schema** output with the Japanese line and the native-language hint as *separate fields*, rendered by partial-JSON parsing so the reply streams as it arrives. **Added p898**, MIT byte-read (`main/LICENSE`, 1,068 B, `sha256₁₂ b349f14f3e8e`). The only repo in this table implementing the separate-fields contract. | APAC |
| **belajar-ngoding-byGanzu** | https://github.com/itsme-ganzu/belajar-ngoding-byGanzu | MIT | 66 | 2026-10-27 | **Bahasa Indonesia** Python-from-zero course with a personal AI tutor that drills reasoning rather than handing over answers. **Added p898**, MIT byte-read (`main/LICENSE`, 1,062 B, `sha256₁₂ 410186335243`); placed **APAC** on 30 Bahasa markers in a stripped README. 🔵 **The first Indonesian-language row in this table** — Indonesia is the fourth-largest school system in the world, and this is the only vernacular-Indonesian education repo the KB has verified. Small and young; read it as evidence of where vernacular supply is appearing, not as substrate. | APAC |
| **tutor-mcp** | https://github.com/ArnaudGuiovanna/tutor-mcp | MIT | 107 | 2026-11-17 | MCP server that turns any LLM into an Intelligent Tutoring System — the ITS loop (learner model, next-item selection, graduated hints) exposed as **tools** rather than as an application. **Added p892.** The most actively developed member of the "tutor as an agent skill" cohort, and it was missing from the cohort p890/p891 measured — see `agents/trending.md`. | Global |
| **EduAgent** (`AI_Tutor_Release`) | https://github.com/Zenglian990/AI_Tutor_Release | MIT | 94 | 2026-11-10 | RAG tutor built specifically for **K-9** (grades 1–9), self-described as the first open-source RAG tutor targeted at that band in China. **Added p892.** Notable because it is **age-banded by design** — a product requirement under the UAE's under-13 prohibition and several US state statutes — and because it is retrieval-over-curriculum, not training-on-student-data. | APAC — China |
| **TeachMeCoding** | https://github.com/liangxiao777/TeachMeCoding | Apache-2.0 | 85 | 2026-10-30 | Local-first AI coding tutor: personalised roadmaps, lessons, hands-on practice with execution. | APAC |
| **aula** | https://github.com/luumlabs/aula | AGPL-3.0 | 68 | 2026-11-17 | Turns notes, slides and past exams into lessons. **AGPL — not usable in a closed derivative.** | Global |
| **Claw-ED** | https://github.com/SirhanMacx/Claw-ED | MIT | 65 | 2026-09-19 | Local-first AI teaching assistant: editable lesson drafts, student materials and slides, generated from the teacher's own curriculum with a model of their choice. Self-described teacher-reviewed beta. **Teacher-facing**, which this table is otherwise thin on, and **local-first + bring-your-own-model**, which is the posture EMEA sovereignty procurement now asks for. **Caveat: trending on stars through Oct 2026 while its last commit is 2026-09-19** — read it as a design reference, not a dependency. Licence byte-read from `LICENSE@main` (`Copyright (c) 2026 EDUagent Contributors`). | Global |
| **moodle-mcp** | https://github.com/G36maid/moodle-mcp | MIT | 30 | 2026-10-20 | Second Moodle MCP server, and the **read-write** counterpart to `Faixiang/Moodle-MCP`: it operates courses, assignments, forums and grades, and serves files as markdown. **Added p893.** The read-only/read-write split across two MIT servers is the useful part — pilot on the read-only one, graduate to this when the client accepts write scope. | APAC — Taiwan |
| **usp-mcp** | https://github.com/CaioCastro1/usp-mcp | MIT | 28 | 2026-11-13 | Portuguese-language MCP server over Universidade de São Paulo's student systems: e-Disciplinas (Moodle) coursework and deadlines, course catalogue, refectory menus. **Added p893.** **This is the second LATAM-origin education agent this KB has verified, and at 28 ★ it is nearly 3× the first** (`warleysr/ankipa`, 10 ★) — see `agents/trending.md` for what that does to the standing regional finding. | LATAM — Brazil |
| **wassce-benchmark** | https://github.com/acheamponge/wassce-benchmark | MIT | 4 | 2026-04-07 | Benchmark evaluating open LLMs on the **WASSCE**, the school-leaving exam about two million West Africans sit each year. **Added p893.** Not an agent — an eval gate, like `pedagogy-benchmark`. **It is the only African-curriculum open evaluation asset this KB has found**, and it is the thing to measure against before any West African claim. Licence byte-read MIT. | EMEA — Africa |
| **wenflow** | https://github.com/wenflow-org/wenflow | MIT | 72 | 2026-11-12 | Writing-feedback workflow agent. | APAC |
| **wiki-rag** | https://github.com/moodlehq/wiki-rag | BSD-3-Clause | 54 | 2026-06-15 | **Moodle HQ's own** RAG service over Moodle documentation. Low stars, high significance: the Moodle organisation shipping a first-party retrieval agent. | EMEA — Moodle HQ |
| **ECNU EduWork** | https://github.com/ECNU/EduWork | MulanPSL-2.0 | 381 | 2026-11-18 | Education workflow agent. **Licence note:** Mulan Permissive Software License v2 is OSI-approved and permissive, but it is not MIT/Apache — check your client's approved-licence list. | APAC — ECNU, China |
| **socratic-workshop** | https://github.com/smashburger-dev/socratic-workshop | MIT | 24 | 2026-10-28 | Socratic tutoring delivered **as a skill inside a coding agent** (Claude Code / Codex): learn a topic by explaining it. | Global |
| **ls1intum/edutelligence** | https://github.com/ls1intum/edutelligence | MIT | 17 | 2026-11-17 | Umbrella suite of AI services for the Artemis learning platform. **The production-grade reference for "AI integrated into a real LMS"** — star count badly understates it. | EMEA — TU Munich |
| **pedagogy-benchmark** | https://github.com/AI-for-Education/pedagogy-benchmark | MIT | 13 | 2026-11-16 | Benchmark for the *pedagogical* ability of LLMs, as distinct from subject knowledge. An eval gate, not an agent. | Global |
| **Pyris** | https://github.com/ls1intum/Pyris | MIT | 12 | 2026-06-03 | LLM microservice behind Artemis's *Iris* tutor. Clean separation of the LLM tier from the LMS — the pattern to copy when the model layer must stay swappable. | EMEA — TU Munich |
| **ankipa** | https://github.com/warleysr/ankipa | MIT | 10 | 2026-11-07 | Pronunciation assessment as an Anki add-on; the "agent inside an existing study tool" pattern. 🔴 **Claim corrected `p907`: this row read "the only LATAM-origin education agent verified in this pass", which was already stale against `usp-mcp`, `bncc-mcp`, `mooose`, `GenPrompt Pre-ICFES 11` and three further rows in this same table.** `p904` corrected the LATAM *gap bullet* and left the claim inside this row standing. Counted this pass: **seven** LATAM-origin rows stood in this table before `p907`, across **two** countries (Brazil 6, Colombia 1) — **eight across three** with the Peru row added below. | LATAM — Brazil |
| **EDU AI Agent Suite** | https://github.com/virtualryder/edu-ai-agents | MIT (SPDX: NOASSERTION; licence text reads MIT) | 4 | 2026-10-10 | Eight reference agent workflows with deny-by-default authorisation, student-PII masking, human-in-the-loop enforcement and tamper-evident audit, aligned to FERPA, COPPA, IDEA/504 and ADA Title II. **Grading uses a deterministic rubric service, not an LLM** — which is what makes it legally usable in several US states. Targets Amazon Bedrock. Tiny and new; valuable as an architecture, not as a dependency. | North America |
| **ai-tutor-agent** | https://github.com/vulinh1704/ai-tutor-agent | MIT | 0 | 2026-11-16 | FastAPI + LangGraph tutoring starter: Socratic hints, rubric grading, session memory, offline demo mode; checks every draft for answer leaks. Zero stars — a skeleton to read, not a dependency. | APAC — Vietnam |
| **Socratic-Education-System** | https://github.com/HowieWang1121/Socratic-Education-System | MIT | 137 | 2026-05-03 | Socratic-method tutoring system whose README argues education is a right to be guaranteed rather than an obligation, and targets students without access to paid tutoring. **Restored p896** — it was carried on this shelf and deleted by the 2026-11-18 cleanup without appearing in that pass's own list of removals. At 137 ★ it is the eighth-largest education-native agent here. **Caveat: last push 2026-05-03**, so read it as a design reference. | APAC — China |
| **education-skills** | https://github.com/flysheep-ai/education-skills | MIT | 126 | 2026-01-30 | Collection of education-specific **agent skills** (teaching, tutoring and study-support tools packaged for a coding agent). **Restored p896.** 🔴 **The standing claim attached to this row — that it is the largest member of the "tutor as an agent *skill*" cohort, which "two passes recorded as topping out at 118 ★" — was refuted in p899 and is retained here only to mark the correction.** Measured 2026-11-18, the skill cohort runs to **`book-to-skill` at 38,369 ★**, with `Papermorph` (1,775), `learn-from-materials` (1,455), `Claudemy` (706) and `universal-examprep-skill` (396) all above it. The ceiling was an artefact of a star-ranked keyword leg, not a property of the cohort — see `898-G2` in `intel/open-gaps.md`. Idle since 2026-01-30. | APAC — China |
| **civil-ai** | https://github.com/zhangl1001/civil-ai | MIT | 41 | 2026-11-08 | **Local-first** adaptive tutoring agent reference implementation for **iOS and Web**, applied to civil-service exam preparation. **Restored p896.** Two things make it worth a row despite 41 ★: it is one of very few open tutors with a **native mobile** target, and local-first inference is the posture that satisfies California AB 1159 and EMEA sovereignty procurement without a data-processing argument. | APAC — China |
| **book-to-skill** | https://github.com/virgiliojr94/book-to-skill | MIT | 38,474 | 2026-11-08 | Turns a technical book, document folder or PDF into a packaged agent skill you can then study against. **Added p899 — and it is the third-largest repository in this entire KB**, behind only DeepTutor and OpenMAIC and nearly 4× LearnHarness. MIT byte-read (`LICENSE.md@master`, 1,068 B, `sha256₁₂ be9b04bccfb4`). 🔴 **It sat in this KB's own `logged-not-shelved` ledger with 28 recorded mentions and no row.** Read it as the canonical *courseware-compilation* pattern: the source material becomes the skill, so the model is constrained by the book rather than recalling it. | Unplaced — see note below |
| **Papermorph** | https://github.com/DozenTwelve/Papermorph | MIT | 1,797 | 2026-11-16 | Turns books and papers into animated, narrated, interactive web explainers. **Added p899.** MIT byte-read (`LICENSE@main`, 1,069 B, `sha256₁₂ 41857092247a`). 🟡 **Procurement caveat: the copyright line reads `Copyright (c) 2026 TedKaczynski`** — a pseudonym. The grant is valid on its face, but there is no identifiable holder to obtain a CLA, warranty or indemnity from, which several enterprise clients will refuse. Read the technique, vendor the code knowingly. | Global |
| **Study-Mate** | https://github.com/Miaotofu01/Study-Mate | MIT | 1,502 | 2026-11-17 | Study companion that plans a route through a subject, teaches it, and builds projects alongside the learner. **Added p899.** MIT byte-read (`LICENSE@main`, 1,064 B, `sha256₁₂ dc1997d82189`). Placed APAC on a stripped-README CJK score of **1,490 with spread 0.971** — dispersed prose, not a language switcher (see `compose/code/p899-origin-strip/`). | APAC |
| **learn-from-materials** | https://github.com/dmoshehun-prog/learn-from-materials | MIT | 1,457 | 2026-10-19 | Turns PDFs, books and papers into interactive learning webpages. **Added p899.** 🔵 **Lineage finding:** its `LICENSE.md` carries **two** copyright lines — *"Copyright (c) 2025 virgiliojr94"* then *"Copyright (c) 2026 learn-from-materials"* — so it is an acknowledged derivative of the `book-to-skill` row above. The two together are 39,824 ★ of one lineage that this KB had never shelved. | Global |
| **get-it** | https://github.com/beltromatti/get-it | Apache-2.0 | 1,170 | 2026-06-29 | *"Read it. See it. Get it."* — turns study material into visual explanation. **Added p899.** Apache-2.0 byte-read (`LICENSE@main`, 11,359 B, `sha256₁₂ d0622ead9e49`) — **patent grant included**, which no MIT row here carries. Built at **GDG AI Hack Milan 2026**, which is where the EMEA placement comes from (event, not language). **Caveat: last push 2026-06-29, nearly five months idle.** | EMEA — Italy |
| **Claudemy** | https://github.com/assafkip/claudemy | MIT | 710 | 2026-10-29 | Self-described open-source alternative to Udemy/Coursera, built as an agent skill. **Added p899.** MIT byte-read (`LICENSE@main`, 1,069 B, `sha256₁₂ 262b47ee1fff`, *"Copyright (c) 2026 Assaf Kipnis"*). | Global |
| **universal-examprep-skill** | https://github.com/ZeKaiNie/universal-examprep-skill | MIT | 398 | 2026-10-27 | Exam-cram coach with cross-session memory and **source-traced handouts specifically to suppress hallucination** — every claim is tied back to the uploaded material. Runs as a skill in Claude Code, Cursor, Codex or Antigravity. **Added p899.** MIT byte-read (`LICENSE@main`, 1,065 B, `sha256₁₂ 21f44893f051`). 🔴 **This KB's own ledger records it logged 34 times and never shelved** — the single most-logged unshelved row with a verified permissive grant. | APAC |
| **deep-student** | https://github.com/helixnow/deep-student | **AGPL-3.0** | 324 | 2026-11-18 | Local-first AI learning workbench. **Added p899.** AGPL-3.0 byte-read (`LICENSE@main`, 34,532 B, `sha256₁₂ 894342980454`). **Not usable in a closed derivative**; local-first is the posture EMEA sovereignty and California AB 1159 procurement ask for, so read it as the reference architecture for on-device study tooling. | Global |
| **freelingo** | https://github.com/artcc/freelingo | **AGPL-3.0** | 295 | 2026-11-17 | Self-hosted language learning with **local or cloud LLMs, CEFR-aligned study plans** and a conversation tutor. **Added p899.** AGPL-3.0 byte-read (`LICENSE@main`, 34,514 B, `sha256₁₂ ea94d5765c59`). CEFR alignment is the part to reuse: it is the European reference framework a public-sector language contract will specify by name. AGPL. | Global |
| **universal-diagnostic-tutor-skill** | https://github.com/SenmuuuuW/universal-diagnostic-tutor-skill | MIT | 280 | 2026-11-11 | **Diagnosis-first** tutor for STEM and CS — it establishes what the learner has got wrong before selecting what to teach, with no mode switching. **Added p899.** MIT byte-read (`LICENSE@main`, 1,102 B, `sha256₁₂ a9ca00bcc7a5`). Placed APAC on CJK **1,564, spread 0.964**. The diagnosis-first contract is the same capability `LearnHarness` is credited with, at 1/36th the size and under MIT rather than AGPL. | APAC |
| **kaogong-skill** | https://github.com/KeWang0622/kaogong-skill | MIT | 251 | 2026-10-12 | Chinese **civil-service and public-institution** exam preparation (行测 / 申论 / 职测). **Added p899.** MIT byte-read (`LICENSE@main`, 1,083 B, `sha256₁₂ a6943096ffde`). Placed APAC — China on CJK **1,490, spread 0.971**, corroborated by the subject matter, which exists only in that jurisdiction. A worked example of **vernacular, exam-system-specific** supply (trend T20). | APAC — China |
| **ari** | https://github.com/nichochar/ari | MIT | 222 | 2026-11-12 | *"Learn stuff with pen + paper + AI"* — deliberately routes practice **off-screen**, using the model to set and mark handwritten work. **Added p899.** MIT byte-read (`LICENSE@main`, 1,073 B, `sha256₁₂ 9234cc62970c`). The only row in this table whose design goal is **less** screen time, which is the shape several K-12 statutes and parental-consent regimes are pushing toward. | Global |
| **feifei-companion** | https://github.com/SimonsTang/feifei-companion | Apache-2.0 | 117 | 2026-04-19 | 飞飞学伴 — **K-12** study companion, v4.0. **Added p899.** Apache-2.0 byte-read (`LICENSE@main`, 10,227 B, `sha256₁₂ 59a378bf23a0`). **Caveat: idle since 2026-04-19 (7 months).** Carried because K-12-targeted open agents are rare and age-banding is a regulatory requirement in several jurisdictions. | APAC — China |
| **lumen** | https://github.com/ahmedEid1/lumen | MIT | 94 | 2026-10-30 | Learning platform where a **multi-agent builder turns a one-sentence goal into a course**. **Added p899.** MIT byte-read (`LICENSE@main`, 1,076 B, `sha256₁₂ 3051d3f8c2c2`). Course *generation* rather than tutoring — the same side of the line as `frametell`. | Global |
| **PAIDEIA** | https://github.com/OPTIMETA/PAIDEIA | MIT | 93 | 2026-07-11 | Claude Code plugin that builds exam readiness **locally**. **Added p899.** MIT byte-read (`LICENSE@main`, 1,068 B, `sha256₁₂ 3a6a5a1963c8`). **Caveat: idle since 2026-07-11.** | Global |
| **Aila** (`oak-ai-lesson-assistant`) | https://github.com/oaknational/oak-ai-lesson-assistant | **MIT** (code) — see the multi-grant note | 35 | 2026-11-18 | 🟢 **The most institutionally significant row added in p899, and its 35 ★ are the least informative number in this table.** Aila is the AI lesson-planning assistant of **Oak National Academy**, England's publicly-funded national curriculum body, in production for teachers nationally since September 2024 and pushed **today**. 🔵 **This is a multi-grant repository and the distinction matters commercially:** the **code is MIT** (`LICENSE@main`, 1,077 B, `sha256₁₂ d150aadcccd2`, *"Copyright (c) 2024 Oak National Academy"*); the **documentation is Open Government Licence**; and **trademarks and logos are explicitly excluded from the MIT grant**. 🟡 **Posture caveat, stated in its own README:** *"intended primarily for internal use by Oak National Academy… there is no expectation for"* external contribution — it is **published, not maintained as a product**. An independent evaluation involving **NFER and EEF** ran June–September 2026. **Read it as the reference implementation of curriculum-aligned, nationally-governed lesson generation** — the exact artefact an EMEA ministry engagement asks for and the only one in this KB published by a national curriculum body. | EMEA — UK |
| **ai-tutor-app** | https://github.com/towardsai/ai-tutor-app | Apache-2.0 | 34 | 2026-10-22 | Agentic **RAG** tutor for applied AI/LLM/Python curricula, built on LangGraph. **Added p899.** Apache-2.0 byte-read (`LICENSE@main`, 11,386 B, `sha256₁₂ 7dc0f2a45a9e`) — patent grant included. Small, current, and the clearest *readable* LangGraph tutor wiring in this table. | Global |
| **Rumi** | https://github.com/Orenda-Project/rumi-platform | Apache-2.0 | 25 | 2026-11-12 | 🔵 **The delivery-channel outlier in this table, and the reason it earns a row at 25 ★.** An AI teaching assistant that runs **entirely on WhatsApp** — no app, no login, no training day — giving teachers classroom coaching, reading assessments and lesson plans by text and **voice note**, in **15 languages including a full Indian-language suite and Pakistan's regional languages**, with voice-note transcription via Meta's MMS-ASR. Explicitly built to be cloned and self-hosted on your own API keys. Apache-2.0 byte-read (`LICENSE@main`, 11,287 B, `sha256₁₂ c589d95090ce`). 🔴 **Origin deliberately UNPLACED:** its Devanagari score is **11 at spread 0.001** — a supported-languages list, which the p899 instrument rejects as a *target market*, not an origin. **Its significance for Globant is the channel, not the code:** WhatsApp is the dominant messaging surface in LATAM as well as South Asia, and this is the only open education agent in this KB that needs no device provisioning at all. | Global — target market South Asia |
| **Open Learning AI Tutor** | https://github.com/mitodl/open-learning-ai-tutor | **MIT** (`LICENSE@HEAD`, 1,068 B, byte-read p900) | *not in the search index* | — | **Added p900, out of this base's own ledger (logged 5×, never shelved).** MIT Open Learning's tutor backend — it helps students solve **their own course problems**, in production at `learn-ai.ol.mit.edu`, with the pedagogical engine published as a paper (`arXiv:2410.03781`). 🔵 **The rare agent here with an institutional owner, a live deployment and a published pedagogy.** 🔴 Stars unmeasurable: `search/repositories` does not index it (see `900-G2`) | North America — MIT |
| **Instructional Agents** | https://github.com/DaRL-GenAI/instructional_agents | **MIT** (`LICENSE@HEAD`, 1,066 B, byte-read p900) | *not in the search index* | — | **Added p900 (logged 6×).** Multi-agent **instructional design**: generates syllabus, slides and assessment as a faculty-workload reduction, not a student-facing tutor. Ships a no-code Studio and a PyPI package (`instructional-agents`). 🔵 **The supply side of this base's teacher-workload trend, which until now had demand evidence and no permissive implementation** | Unplaced — academic lab |
| **k12-teacher-skills** | https://github.com/anthropics/k12-teacher-skills | Apache-2.0 | 633 | 2026-10-14 | **Added p900 (logged 7×).** A skills pack for K-12 teachers rather than a runtime — lesson planning, differentiation and feedback as composable skill definitions. 🔵 Belongs to the *"tutor as an agent skill"* pattern this file already names below, and is the largest permissive example of it | North America |
| **anki-mcp-server** | https://github.com/ankimcp/anki-mcp-server | MIT | 568 | 2026-11-07 | **Added p900 (logged 10×).** MCP server over **Anki**, putting a learner's real spaced-repetition deck behind an agent — read, create and schedule cards. 🔵 Pairs with `fsrs4anki-helper` in `repos/foundations.md`: the scheduler and the agent seam are both permissive | Global |
| **Educhain** | https://github.com/satvik314/educhain | MIT | 387 | 2026-05-29 | **Added p900 — and this base has NAMED it since its second education cycle without ever giving it a row (logged 14×, the 4th-most-logged address in the rebuilt ledger).** Generates MCQs, lesson plans and full courses from source content, including YouTube. 🟡 **Idle since 2026-05-29** — a stable library, not a tracked upstream | APAC — India |
| **bncc-mcp** | https://github.com/dfdb76/bncc-mcp | **MIT** (byte-read `main/LICENSE`, 1,218 B) | 14 | 2026-07-24 | **Added p904, from the Portuguese-language channel no pass had run.** MCP server exposing the **1,721 learning objectives of Brazil's Base Nacional Comum Curricular** as agent tools, so a tutor or lesson-planner can look up an official curriculum code instead of recalling it. 🔴 **Its SPDX field reads `NOASSERTION`; the byte-read grant is plain MIT** — one of three `NOASSERTION` corrections in this cluster (`agents/trending.md` `904-F4`). 🔵 **Why it earns a row at 14 stars:** it is the *second, independently maintained* MCP server over the same national curriculum (the first ships inside `bncc-dev/bncc-pacotes`), which is the two-maintainer split this KB recorded for Moodle in `intel/trends.md` **T13**, now arriving on a curriculum instead of an LMS. Pair it with `bncc-dev/bncc-dados` (the dataset, `repos/foundations.md`) and the hallucination gate in `compose/patterns.md` **P23**. 🟡 Last push 2026-07-24 — read it as a working reference, and pin a commit. | **LATAM — Brazil** |
| **canvas-lms-mcp** | https://github.com/bruchris/canvas-lms-mcp | **MIT** (`LICENSE@HEAD`, 1,069 B, byte-read p900) | 10 | 2026-11-17 | **Added p900.** **165 tools** over Canvas — courses, assignments, submissions, gradebook history, rubrics, New Quizzes (LTI), enrolments. 🔴 **Reached via a rename:** this base logged it as `algorithm0r/canvas-lms-mcp` 5×, which `search/repositories` reports as non-existent; the canonical owner is `bruchris` (see `900-G2`). 🔵 The deepest permissive agent seam onto AGPL Canvas in this file | Unplaced |
| **mooose** | https://github.com/matheussilvano/mooose | **Apache-2.0** (byte-read `main/LICENSE`, 11,358 B) | 5 | 2026-11-17 | **Added p904.** Open-source **ENEM essay grader** built on LangGraph, and the clearest *bring-your-own-model* design in this table: it ships adapters for OpenRouter (free tier), Gemini, Groq, **Ollama**, OpenAI and Claude, so the inference provider is a deployment decision rather than an architectural one. 🔵 **That is exactly the property `intel/trends.md` T6 says EMEA and LATAM procurement is starting to require** — sovereign or local inference without a rewrite — implemented by a two-person project rather than a platform vendor. Grades against the ENEM's five official competencies, which makes it a worked example of rubric-bound grading rather than free-text feedback. Apache-2.0, so it can enter a closed derivative. 🟡 18 open issues and 0 forks at 5 ★: a reference implementation and a starting point, not a dependency. | **LATAM — Brazil** |
| **GenPrompt Pre-ICFES 11** | https://github.com/CREARED-EDU-CO/GenPrompt-Pre-ICFES-11 | **AGPL-3.0** (byte-read `main/LICENSE`, 34,523 B) | 4 | 2026-09-19 | **Added p904 — the first Colombia-origin entry in this table.** Generates large numbers of distinct exam-preparation prompts for **Saber 11 / ICFES**, Colombia's national secondary-school examination, for use against any chatbot. 🔵 **Read it as the cheapest possible form of the national-exam pattern:** no model, no hosting, no data processing — prompt templates bound to a national assessment, which is why it works in schools with no AI budget at all. Maintained by an education organisation (`CREARED-EDU-CO`), not an individual. 🔴 **AGPL-3.0: deployable and forkable, not embeddable in a closed product.** | **LATAM — Colombia** |
| **Horus Taleeq 0.2 Base** | 🔴 **ADDRESS CORRECTED `p930` → https://github.com/tokenaillc/Horus-Taleeq-0.2B-Base** (published here as `tokenaii/horus-taleeq-0.2b-base`, which still redirects) | **MIT** (`LICENSE@HEAD`, 1,079 B, byte-read p900) | 🔴 **1** — *measurable for the first time* (`930-F1`) | 2026-09-22 | **Added p900, and it answers a regional gap this base declared on the wrong side of itself.** An **Arabic-only small language model** — training code and reproducibility record — from **TokenAI**, *"a startup and nonprofit organization focused on open Arabic AI research"*. Scoped deliberately: base model only, no chat adapters, no teacher outputs, no private data. 🔵 `p899` recorded *"no supply-side leg for Africa or the Middle East"*; this was **logged 5× in its own ledger at the time**. 🟡 A base model is a starting point for continued pretraining, not a deployable tutor | EMEA — Middle East |
| **Mishkat** (`GT-MISHKATKIDS`) | https://github.com/SalehGNUTUX/GT-MISHKATKIDS | **GPL-3.0** | 3 | 2026-11-18 | Arabic-language learning system for ages 4-10 built on **inverted pedagogy: the child is the teacher**, re-teaching an amnesiac robot whose memory lights up as each lesson lands. The README names the mechanism outright — the **proteges effect**, *"we learn most deeply what we teach to others"* — and pairs it with a deliberate emotional design in which the child is the confident expert and the robot is the one who errs. **Added p903, from the Arabic-language channel this file had listed as untried.** 🔵 **Its delivery properties are why it earns a row at 3 stars: fully local, works offline, *no AI at runtime*, no cost, and the child's data never leaves the device** — shipped today as installable PWA, GNU/Linux AppImage/DEB/RPM and Android APK. That is the exact design this file criticises `EduNaija-LLM` for missing, and it is the only MENA-origin education agent found with a licence on any path. **GPL-3.0 (byte-read, 34,819 B): a reference implementation and a deployable system, not a component for a closed derivative.** Scoping caveat: the content sits in an explicit Islamic doctrinal frame with Qur'anic recitation as a first-class module — a feature for Gulf and North African work, a decision to make everywhere else. The architecture is portable independently of that content; see `compose/patterns.md` **P22**. | **EMEA — MENA, Arabic-language** |
| **AI-Skill Corretor de Redação ENEM** | https://github.com/migueldsants/AI-Skill-Corretor-Redacao-ENEM | **MIT** (byte-read `main/LICENSE`, 1,082 B) | 3 | 2026-09-07 | **Added p904.** Essay grading published as an **agent skill** rather than an application — the form this file tracks under *the tutor as an agent skill* below, appearing for the first time in Portuguese and bound to a national examination. By the same maintainer as `OpENEM` (`verticals/solutions.md`), which makes the pair a worked example of the same team shipping a platform and a skill over one curriculum. MIT, so it composes into a closed derivative. 🟡 3 ★, 0 forks: demo-kit material. | **LATAM — Brazil** |
| **GabirIA** | https://github.com/suellenferraz/Projeto-GabirIA | **MIT** (byte-read `main/LICENSE.md`, 1,085 B) | 3 | 2025-05-24 | **Added p904.** Study assistant for ENEM preparation. Included because its licence is byte-read MIT and its subject is a national examination; excluded from any recommendation because it is **18 months without a push** and its **README returns `404` on all three paths tried**, so the repository is readable only as code. 🟡 **Carried as evidence of the channel's shape, not as a starting point** — see `agents/trending.md` `904-F7`. | **LATAM — Brazil** |
| **nengdou AI review helper** | https://github.com/yinuoguan/nengdou-ai-review-helper-web | 🔴 **MulanPSL-2.0 — CORRECTED `p930`, was published here as `Apache-2.0`** (`HEAD/LICENSE`, **9,247 B**, `sha256₁₂ f0dade5c9337`, opening `木兰宽松许可证，第2版`). 🔵 **The payload was replaced, not misread**: `p906` byte-read 11,356 B of `Apache License / Version 2.0` at `sha256₁₂ 43070e2d4e53` and recorded a channel disagreement against the SPDX `MulanPSL-2.0`. `p930` re-read it and **both channels now say Mulan** — the disagreement resolved itself by the repository changing its own licence file. Still OSI-approved and permissive, so the build is unaffected; 🟡 **but the authoritative text is Chinese and it is drafted against Chinese law**, which is a different procurement review from Apache-2.0 in the EU or North America | 193 | 2026-04-29 | 能豆 — multi-subject AI homework-grading system for Chinese schools (Chinese, English, maths), automatic marking plus written feedback, on Vue 3 + Nest.js + MongoDB + DeepSeek. **Added p906, and it is the star ceiling of the entire Mandarin education channel.** 🔵 **The licence disagreement inverts the procurement answer and is the reason this row leads the cohort:** an SPDX-driven scanner routes it to legal review as Mulan PSL v2 (OSI-approved, permissive, but absent from many enterprise approved-licence lists), while the actual grant is **Apache-2.0 with its patent grant**, which is on every such list. Its licence file is byte-identical to `thinking-map`'s, which SPDX labels correctly. **Read the field, reject the software; read the bytes, ship it.** See `906-F4`. | APAC — China |
| **xl-frontend** (小鹿老师) | https://github.com/QwenStorm/xl-frontend | MIT (byte-read `master/LICENSE`, 1,061 B, `sha256₁₂ 2c309f3436b7`) | 50 | 2026-04-07 | K-12 AI education platform: AI paper composition, automatic homework marking, **essay marking**, OCR recognition of handwritten work and learning analytics, on Spring Boot + Vue 3. **Added p906.** The essay-marking and OCR pair is the part this table otherwise lacks — every other grading row here marks code or structured answers, not free prose on paper. 🟡 **Caveat: created and last pushed the same day, 2026-04-07** — a published snapshot, not a maintained project. Read the pipeline. | APAC — China |
| **tizhuang-agent-skills** | https://github.com/weishao2/tizhuang-agent-skills | MIT (byte-read `main/LICENSE`, 1,079 B, `sha256₁₂ 4108ad57ec2a`) | 42 | 2026-11-11 | 题庄 — packaged **agent skill** over a claimed 20-million-item K-12 past-paper bank: free registration, question sampling, textbook/chapter/knowledge-point retrieval, practice tests and AI paper composition. **Added p906.** 🔵 **Its significance is the shape, not the size: this is the question-bank-as-a-skill pattern**, the assessment counterpart to `book-to-skill`'s courseware compilation — the bank is the constraint, so the model selects items rather than inventing them. 🟡 The 20M figure is the project's own claim and is **not independently verified**; the bank is a hosted service behind the skill, so treat availability and terms as a dependency on a third party, not as something the MIT grant covers. | APAC — China |
| **econai-agent-platform** | https://github.com/ai-lingnan/econai-agent-platform | **AGPL-3.0** (byte-read `master/LICENSE`, 34,523 B, `sha256₁₂ 0d96a4ff68ad`) | 41 | 2026-07-17 | Economics and finance **course platform** where teachers publish assignments, students submit, and **two AI agents review each submission in parallel** before an automatic mark is issued. **Added p906.** 🔵 **The dual-agent parallel review is the reusable control:** two independent passes over the same work give a disagreement signal, which is the cheapest available proxy for grading reliability and the thing a human-in-the-loop rule can actually trigger on. **AGPL-3.0 — not usable in a closed derivative**; read it as the reference design. | APAC — China |
| **k12-smart-teacher** | https://github.com/shellery1988/k12-smart-teacher | MIT (byte-read `main/LICENSE`, 1,074 B, `sha256₁₂ 327facc37a63`) | 16 | 2026-06-29 | 智能老师辅导系统 — K-12 homework marking, **wrong-answer analysis, and generation of fresh analogous practice from the specific error made** (举一反三). **Added p906.** The error→targeted-practice loop is the pedagogically load-bearing step and is missing from every other grading row in this table, which stop at a mark and a comment. Small and MIT; read it as the loop, not as substrate. 🟡 Idle since 2026-06-29. | APAC — China |
| **ai-smart-homework-review** | https://github.com/wenliu3/ai-smart-homework-review | **MulanPSL-2.0** (byte-read `main/LICENSE`, 9,247 B, `sha256₁₂ f0dade5c9337`, Chinese text, `license.coscl.org.cn/MulanPSL2`) | 11 | 2026-09-06 | Full-stack teaching-assistant platform on FastAPI + Vue 3 + LangChain: pluggable multi-model access, AI marking, teaching assistant and **document similarity/plagiarism checking**. **Added p906.** 🟡 **Licence note — and this row is the honest counterpart to the `nengdou` row above:** here Mulan PSL v2 is what the bytes actually say. It is OSI-approved and permissive, but it is **not** MIT/Apache and the authoritative text is **Chinese**, with the English version explicitly non-controlling on conflict. Check your client's approved-licence list and expect a translation question from counsel. | APAC — China |
| **SchoolConnect** | https://github.com/cculb/schoolconnect | **MIT** (byte-read `p907`, `LICENSE@main`, 1,071 B) | 4 | 2025-12-28 | **Added `p907`, and it is the first *guardian-persona* agent in this table.** Scrapes, stores and analyses a student's academic record from **PowerSchool Parent Portal** into SQLite, and exposes it over an **MCP server** so an agent can answer a parent's questions. 🔵 Every other row here serves a learner, a teacher or an institution; this one serves the **parent**, which is a buyer segment this KB had no supply evidence for. 🟡 Scraping a portal is brittle and may breach the district's terms — read `compose/patterns.md` **P26**'s governance note. Idle since 2025-12-28 | North America |
| **universidad-pacifico-mcp** | https://github.com/andrsnrua/universidad-pacifico-mcp | **ISC** (byte-read `p907`, `LICENSE@main`, 748 B) | 1 | 2026-10-06 | **Added `p907` — the first Peru-origin entry in this table, and it refutes a declared gap.** `p904` recorded *"no Argentine, Peruvian or Central American origin repository in any query"*; this is Peru. MCP server over **Universidad del Pacífico**'s Aula Virtual (Blackboard Ultra, `aulavirtual.up.edu.pe`): **70 tools, 5 prompts**, covering courses, syllabi, announcements, assignments and grades, attendance, a **local library** that extracts text from PDF/DOCX/PPTX/XLSX, and private exports. 🔵 Uses *"el acceso y los permisos de tu propia cuenta"* — no institutional key. Self-declared **"proyecto comunitario no oficial"**. 🔵 It was invisible to `p904` not because the Spanish channel is flat but because its description is Spanish *infrastructure* prose that never says "IA" or "educación" | LATAM — Peru |
| **ExamGuardian** | https://github.com/andbriha/ExamGuardian | **MIT** (byte-read `p907`, `LICENSE@main`, 1,065 B) | 0 | 2026-11-14 | **Added `p907` for its design discipline, not its size**, and it is the most *regulator-ready* proctoring code this KB has read. Self-hosted exam attempts with identity checks, saved answers, camera/screen evidence and **human review**. 🔵 **It separates the two things the EU AI Act cares about: "the academic score is calculated from answers; the integrity verdict is a separate examiner decision"**, and its README states *"an observation is a reason to inspect context, not a calibrated probability of cheating"*. 🔵 It also **enumerates what it does not implement** (automatic integrity scoring, speaker attribution, micro-earpiece recognition, immutable PDF signing). Exam monitoring is high-risk under the AI Act from **2 Dec 2027** — this is the posture `compose/patterns.md` **P4** prescribes, written down by its author. 🟡 Self-described pilot; accuracy and classroom-scale capacity *"require measured validation"* | EMEA |
| **interactive-learning** | https://github.com/geekjourneyx/interactive-learning | **MIT** (byte-read `p909`, `LICENSE@HEAD`, 1,069 B, `sha256₁₂ 02b7dc1969f4`, *"MIT License / Copyright (c) 2026 geekjourneyx"*) | 52 | 2026-04-10 | **Added `p909`, and it was named in this base's log since `p907` with no row in any delivery file** — `908-F1`'s log/delivery divergence landing inside the agent-*skill* cohort that `p896` had already recorded as twice-declared-flat against an incomplete roster. Turns any text, link, document or question into a **verifiable learning path**, then exports a shareable **HTML checkpoint card**. Installed into an existing agent with `npx skills add`, so there is **no front end to build** and the learner already has the client. Its own framing is the sharpest statement of this cohort's thesis on these shelves: *"总结器解决压缩，解决不了误解"* — **a summariser solves compression, not misunderstanding**; it tests whether the learner understood rather than re-explaining. 🟡 Idle since 2026-04-10, and at 52 ★ it does **not** move the cohort ceiling, remeasured this pass at **126 ★** (`flysheep-ai/education-skills`, up from the 125 ★ `p896` recorded). | APAC — China (Chinese-language README) |
| **bandup** | https://github.com/BaijayantaRoy/bandup | **MIT** (byte-read `p910`, `LICENSE@main`, 1,071 B, `sha256₁₂ c4411a4cb83b`) | 2 | 2026-08-22 | **Added `p910`, and it is this KB's first Singapore-origin agent.** Open-source AI **marking assistant for Singapore exam essays** — PSLE composition and A-Level General Paper. 🔵 The national-exam channel (`910-F1`) produced exactly two AI-native builds across ten markets and this is the licensed one. 🟡 2 ★ and single-author: treat as a reference implementation of the *rubric* rather than a dependency — its value is that the marking criteria are the Singapore ones, which no general grader encodes. | APAC — Singapore |
| **jlpt-n1-Yomitaku** | https://github.com/Mocas-12/jlpt-n1-Yomitaku | **MIT** (byte-read `p910`, `LICENSE@main`, 1,065 B, `sha256₁₂ b17ceb82d82e`) | 31 | 2026-11-13 | **Added `p910`.** JLPT N1 読解 (reading) trainer covering **all six official question types**, timed practice, and explanations **classified by the trap the item sets**. 🟢 The trap taxonomy is the transferable asset: it is item-level pedagogical metadata of the kind `P23`'s hallucination gate needs, and it is rare in open repositories. | APAC — Japan |
| **immersive-memorize** | https://github.com/metrovoc/immersive-memorize | **MIT** (byte-read `p910`, `LICENSE@main`, 1,074 B, `sha256₁₂ 51ae850d5688`) | 29 | 2026-11-18 | **Added `p910`.** Chrome extension that highlights unseen **JLPT** vocabulary in Netflix or custom subtitles and turns the sentence into a flashcard. 🟢 **Capture-at-point-of-encounter**: the card is built from media the learner chose, so the corpus is the learner's own and no licensed deck is redistributed — which is `910-F4`'s way out of the CC BY-NC problem. Pushed the day before this pass. | APAC — Japan |
| **edubot-backend** | https://github.com/AriusKing/edubot-backend | **MIT** (byte-read `p910`, `LICENSE@main`, 1,065 B, `sha256₁₂ c115ae89efc8`) | 0 | 2026-07-01 | **Added `p910`.** Express.js backend for an **HKDSE** study super-app (unified auth, content and progress). 🟡 0 ★ and unproven; carried because Hong Kong's co-termed ceiling is 17 repositories and this is the only one of them with a server-side architecture and a grant. | APAC — Hong Kong |
| **israeli-bagrut-psychometric** | https://github.com/peleg-jpg/israeli-bagrut-psychometric | **MIT** (byte-read `p910`, `LICENSE@main`, 1,150 B, `sha256₁₂ 2b20dde3e647`) | 0 | 2026-05-11 | **Added `p910`, first Israel-origin row.** Guides a learner through the **Bagrut** matriculation and the **Psychometric** entrance exam. 🔵 Its licence carries two copyright lines — `skills-il contributors` and the packager "(security vetting and distribution)" — which is a **provenance-aware grant**, the shape `P24`'s handover tier argues for and the only instance of it this tree has found in the wild. | EMEA — Israel |
| **topik-shortcut** | https://github.com/summeraprx/topik-shortcut | 🔴 **NO GRANT** (byte-read `p910`: 8-path ladder on `main`, all `404`; field `NULL`) | 1 | 2026-10-20 | **Added `p910` as a barred row, deliberately.** AI study tool for **TOPIK II** built from real past exams: OCR pipeline → Korean NLP → practice items. 🟢 Architecturally it is the most interesting thing in the Korean leg and the only AI-native TOPIK build found. 🔴 **No licence file, so it cannot be used, forked or vendored** — it is recorded so that a later pass does not re-discover it as a find, and so that a Korea engagement knows the capability exists and must be rebuilt. 🔵 Worth one email: a single `LICENSE` commit by its author would move it to the table above. | APAC — Korea |
| **SAKSHI** (`namma-ai`) | https://github.com/ArushJain-697/namma-ai | MIT (byte-read `main/LICENSE`, 1,095 B, `sha256₁₂ 7bbee3d2e00e`) | 1 | 2026-11-16 | **Added p926.** An offline tutor that finds *the belief behind a wrong answer*: quizzes, knowledge tracing and spaced revision on a **Raspberry Pi 5 with the network off** — 176×220 screen, three buttons, USB camera to photograph a page. Ships its own small model, **GURU-0.6B** ("Grounded Understanding, Runs Unplugged"), as a release artefact. **Winner, Namma AI Hackathon 2026 (Arm × IIIT Bangalore × NASSCOM), Problem Statement 1 — AI for Inclusive Education.** 🔵 The significance is not the star count (1): it is the **only row in this table that is a complete, licensed, hardware-grounded answer to no-connectivity delivery**, and it documents its retention maths and design decisions in-repo. | APAC — India |
| **Rung** | https://github.com/siyegs/rung | MIT (byte-read `main/LICENSE`, 1,081 B, `sha256₁₂ fd3995809614`) | 0 | 2026-08-14 | **Added p926.** An SAT coach that runs **on the phone** — it infers *which specific mistake* a student keeps making and rebuilds the study plan around it, and the tutoring continues through airplane mode because none of the reasoning was ever server-side. Built for the AceSAT Education AI-Agent hackathon; live demo published. 🔵 Pairs with SAKSHI as the second independent on-device row: two unrelated teams, two continents, same architecture. | Global — exam market is North America |
| **AutoPPT** | https://github.com/xingjunm/autoppt | MIT (byte-read `main/LICENSE`, 1,092 B, `sha256₁₂ db50831211a3`) | 57 | 2026-11-02 | **Added p926, and it displaces a standing claim in this table.** AI lesson-preparation tool that generates **interactive courseware** — a week of slides at a time, no programming, all subjects — driven by **Claude Code or OpenAI Codex**. 🔴 This file has recorded `frametell` (**AGPL-3.0**) as "the only open *content-production* agent in this table". **AutoPPT is content production under MIT**, created 2026-11-02, which means courseware generation is now available to a closed, branded deliverable and was not before. | APAC — China |
| **NotebookLM AI Plugin** | https://github.com/proyecto26/notebooklm-ai-plugin | MIT (byte-read `main/LICENSE`, 1,068 B, `sha256₁₂ 775ec66aca27`) | 67 | 2026-11-04 | **Added p926.** Brings the full Google NotebookLM surface to **Claude Code, OpenClaw and any agent that can execute shell commands**: chat with a notebook, generate **9 artefact types** (slide decks, audio overviews, video), manage sources (URLs, YouTube, files), run fast/deep research. Declares conformance to the **Agent Skills** standard. 🟡 It is a client for a **hosted proprietary service** — the MIT grant covers the plugin, not NotebookLM; a deliverable built on it inherits Google's terms and availability. | Global |
| **Zusia** | https://github.com/firekern/zusia | MIT (byte-read `main/LICENSE`, 1,072 B, `sha256₁₂ e4572f44947f`) | 33 | 2026-11-18 | **Added p926 — the first row in this table that lives inside a reference manager.** A **Zotero 7–10** plugin putting a chat panel beside the PDF that has read the whole paper, answering with **LaTeX, drawings and numbered theorem boxes**. Drives **Claude Code, Codex, Antigravity or any ACP agent**, or a local Ollama model, and takes **no API keys**. 🔵 The higher-education research workflow — the tier every tutor in this table skips, because it serves the postgraduate reader rather than the K-12 learner. | Global |
| **teachback** | https://github.com/logitsolutionsai/teachback | MIT (byte-read `main/LICENSE`, 1,075 B, `sha256₁₂ 4a4f80cb0d46`) | 0 | 2026-11-14 | **Added p926.** "Learn a paper until you can rebuild it" — a **Socratic tutor agent skill** packaged for Claude Code, Codex and Cursor. 🔵 Shelved as a *shape*, not a dependency: it is the clearest worked example of the teach-by-reconstruction loop expressed as an agent skill rather than an application, which is the distribution channel `intel/trends.md` **T26** names and **T31** measured as empty for education. | Global |
| **Learn-Anything** | https://github.com/d-wwei/learn-anything | MIT (byte-read `main/LICENSE`, 1,063 B, `sha256₁₂ 163a805ef10a`) | 9 | 2026-05-15 | **Added p926.** A universal agent skill that turns a topic, URL, PDF or pasted text into a full adaptive course: collects and **filters sources by authority/recency/originality**, maps the field's expert mental models and live debates, asks diagnostic questions **before teaching**, then emits a learning map with per-module weight, difficulty and dependencies. Works with Claude Code, Codex, Gemini, OpenClaw or any system-prompt LLM. Bilingual EN/中文. | Global |
| **VuongEdu** | https://github.com/VuongPhan-09/vuongedu | MIT (byte-read `main/LICENSE`, 1,072 B, `sha256₁₂ 52ac0b85ef3b`) | 0 | 2026-11-19 | **Added p926 — the first Vietnam-origin agent this table has carried**, created and pushed the same day it was measured. Vietnamese high-school assistant: hybrid retrieval (**vector + BM25 fused with RRF**) over the student's own textbook PDFs **with page citations**, scanned pages OCR'd by Gemini vision and cached; generated quizzes with cross-checked answers; per-topic mastery weighted by difficulty and recency; **SM-2** spaced repetition over an **82-topic, 103-edge cross-grade prerequisite graph**; and a study-plan agent with 6 tools that runs **diagnose → plan → check and repair against explicit rules**. 🔵 The self-repair step is the transferable part: the plan is validated by deterministic rules rather than trusted from the model. | APAC — Vietnam |
| **Postgrad Study Engine** | https://github.com/wysking/postgrad-study-engine | MIT (byte-read `main/LICENSE`, 1,091 B, `sha256₁₂ 4e7a7ccdeb86`) | 1 | 2026-10-29 | **Added p926.** A study engine for **考研** (China's postgraduate entrance exam) and long-horizon self-study built on a different premise from every tutor above it: **the learner keeps asking an ordinary AI assistant questions, and the system preserves the actual working** — problems, reasoning, hints, errors, corrections, strategy — then periodically re-reads that archive and teaches with a new understanding of the learner. Fits a **per-learner forgetting curve (half-life, optionally FSRS)**, diagnoses error causes and probes prerequisites. Bilingual README. | APAC — China |
| **Memorwise** | https://github.com/robzilla1738/Memorwise | MIT (byte-read `main/LICENSE`, 1,069 B, `sha256₁₂ f141bdd69966`) | 48 | 2026-06-09 | **Added p926.** A **local-first alternative to NotebookLM**: drop in PDFs, images, audio, video, URLs or YouTube links, chunked and embedded **on the student's own machine**, then chat with the material using whichever LLM provider the institution permits. One command (`npx memorwise`). 🔵 The row above it (`notebooklm-ai-plugin`) is the hosted answer to the same brief; this is the one that survives a student-data policy that forbids sending coursework to a third party. | Global |
| **Litera-AI** | https://github.com/MuhammadLutfiMuzakiiVY/Litera-AI-Android | MIT (byte-read `main/LICENSE`, 1,103 B, `sha256₁₂ f98ead38d342`) | 16 | 2026-08-25 | **Added p926.** Indonesian-language literacy app as a monorepo: **Flutter** mobile client, **FastAPI** backend and an **adaptive decision engine**. Published as a matched pair with an iOS sibling (https://github.com/MuhammadLutfiMuzakiiVY/Litera-AI-iOS, MIT, 16 ★) — the same product shipped twice rather than cross-platform from one tree. | APAC — Indonesia |
| **one-tutor** | https://github.com/ChangjinHe2000/one-tutor | MIT (byte-read `main/LICENSE`, 1,071 B, `sha256₁₂ 68a1316b6627`) | 5 | 2026-06-25 | **Added p926.** Turns any study material into adaptive quizzes, feedback and spaced review. Implements a **Chinese→English translation loop** that checks tense, collocation and naturalness, with review prioritisation, anomalous-item exclusion and re-testing after repair. | APAC |
| **anki-cli** | https://github.com/ubermenchh/anki-cli | MIT (byte-read `main/LICENSE`, 1,069 B, `sha256₁₂ e8cf0ccc5dd2`) | 63 | 2026-11-11 | **Added p926.** Manage and study **Anki** decks from the terminal, over **AnkiConnect or direct SQLite**, with Anki search syntax. 🔵 Shelved for the SQLite path: it is an **agent-addressable seam into the spaced-repetition store** that the installed base already uses, with no GUI and no server in the way. | Global |

🔵 **`87` rows in the table above, re-counted mechanically in `p910`** (`81` at the close of
`p909`; **`p910` added 6** — five from the **national-examination English-metadata channel**
(`910-F1`), which is `906-G2`'s named instrument running for the first time, plus one **barred**
row kept visible on purpose. The six span four markets this table had thin or no coverage of:
**Singapore and Israel are first-ever rows**, Hong Kong gains its first server-side build, and
Korea's entry is the ungranted one, which is the honest shape of that market.)

🔵 **`80` rows in the table above, re-counted mechanically in `p907`** (`77` at the close of
`p906`; **`p907` added 3** — `SchoolConnect`, `universidad-pacifico-mcp` and `ExamGuardian`, all
three found by **global code search**, an instrument this base had recorded as unusable, and none of
them reachable by any repo-search query because their descriptions never say "AI" or "education".
`universidad-pacifico-mcp` is **the first Peru-origin row** and refutes a `p904` declared gap.) The
`p906` note is kept verbatim below because its lesson about drift is the reason the count is now
derived:

🔴 **`77` rows in the table above, counted mechanically in `p906`; `75` are agents and `2`
(`wassce-benchmark`, `pedagogy-benchmark`) are self-described eval gates rather than agents. The
figure previously stated here was `61`, and it was wrong before `p906` touched this file** — the
table held `71` rows when this pass opened it, so the prose had drifted `10` rows behind the data,
across several passes that each added rows and incremented the sentence by hand. The count is now
derived from the file rather than carried forward; **a pass that adds rows should re-count, not
add.** (**p906 added 6**, every one Mandarin-origin and every one previously logged-not-shelved, from the Chinese-language channel no pass had run: `nengdou-ai-review-helper-web`, `xl-frontend`, `tizhuang-agent-skills`, `econai-agent-platform`, `k12-smart-teacher` and `ai-smart-homework-review`. **This is the first pass to put a Chinese automated-grading cohort on this shelf**, a tier `repos/foundations.md` held as entirely Western; and `nengdou` is the first repository in this KB whose SPDX field is wrong in the *restrictive* direction — see `906-F4`.) (**p904 added 5**, all LATAM-origin, from the Spanish/Portuguese channel no pass had run: `bncc-mcp`, `mooose`, `GenPrompt-Pre-ICFES-11`, `AI-Skill-Corretor-Redacao-ENEM` and `GabirIA`. **This is the first pass to put a Colombia-origin row in this table, and it raises LATAM representation from one row to six.** Six further LATAM repositories were measured and **refused for having no licence on any of 12 byte-read paths** — including `namerico/antigravity-education-kit` at 6 ★, a modular Portuguese-language education agent framework, which is the most interesting thing this pass could not publish. See `agents/trending.md` `904-F7`.) (**p903 added 1** — `GT-MISHKATKIDS`, from the Arabic-language leg this file had carried as untried. That leg also produced Egypt's entire national curriculum as an agent-skill corpus, **and it is not in this table**: `revolover00/Bakloriya-AI-SKILLS` has **no licence on any of 12 byte-read paths**, so the p893 rule — this table carries only what a studio can actually build on — was applied rather than relaxed. It is reasoned about under the agent-*skill* heading below and in `agents/trending.md` `903-F2`.) (**p899 added 18** — the largest single-pass addition this table has made, and *not one of them came from a new web search*: every row above was already in this KB's own `agents/trending.md` history or its `logged-not-shelved` ledger, and was promoted only after a licence byte-read and a star measurement today. See `agents/trending.md` p899 for why that is a finding about this KB rather than about the ecosystem.)

(Earlier count: 37 at p896.) (p896 restored three —
`Socratic-Education-System`, `education-skills` and `civil-ai` — all of which this shelf had
carried before the 2026-11-18 cleanup; all three re-verified on both channels today.) (p894 added no rows: its four
legs produced 14 verified repositories, every one at 0–2 ★, and the p893 rule that this table
carries only what a studio can actually build on was applied rather than relaxed. They are
measured and reasoned about in `agents/trending.md`.) (22 at p891; `tutor-mcp` and
`EduAgent` added in p892; **ten added in p893** — `LearnHarness`, `frametell`, `ai-shifu`,
`Moodle-MCP`, `edumcp`, `gen-mentor`, `Mentingo`, `moodle-mcp`, `usp-mcp` and
`wassce-benchmark` — every one of them star-measured via batched `repo:` qualifiers and
licence byte-read from `raw.githubusercontent.com`.)

**Three of p893's ten are AGPL or CC0, not MIT/Apache.** The table is no longer
overwhelmingly permissive at the top, and the largest new entrant is the least usable one.
Read the licence column before the star column.

**How to read the star column.** The distribution is extremely bimodal: two repos above 40k,
then a cliff to the low hundreds. Stars here measure consumer discovery, not institutional
fitness — `edutelligence` (17 ★) and `Pyris` (12 ★) run in production at TU Munich, while
several repos above them are weekend projects. Treat stars as evidence of momentum and the
origin column as evidence of durability.

## National-examination agents — the six markets `906-G2` named, added `p911`

🟢 **Every grant below was byte-read on the default branch resolved from the search channel**
(`ingest/p880-licence-byteread.sh`, `2026-11-19`), and **one of the nineteen resolved on `master`**
(`lindnerju/ePaeko`) — the `884-G2` default-branch fix paying for the second consecutive pass.
🔴 **These are small.** The largest is `23 ★` and most are `0`–`3 ★`: `911-F3` measures that this
tier has **no concentration at all** — `4` of `205` education-context repositories clear `100 ★`
across all fourteen terms. 🔵 **Read them as reference implementations and starting points for a
named market, not as products to adopt** — which is precisely what a studio entering Nigeria,
Kenya, Chile, Colombia or an Indian state board needs and did not have in this KB before.

| Agent | Repo | Licence | ★ | Last push | What it does | Origin |
|---|---|---|---|---|---|---|
| **Jambora** | https://github.com/edunelsonit/Jambora | Apache-2.0 (11,357 B · `c71d239df917`) | 1 | 2026-03-24 | AI-powered CBT application for Nigeria's JAMB. 🟢 **The most commercially relevant row in this section**, because WAEC and NECO are moving the WASSCE to full computer-based testing with **essay components** in 2026 (`intel/market.md` EMEA) — this is an open starting point aimed at exactly that transition. 🔵 Standard unmodified Apache-2.0 payload, byte-identical to three other rows promoted this pass. | EMEA — Nigeria |
| **NAIJASCHOLAR** | https://github.com/ALIYUAAM10/NAIJASCHOLAR | MIT (1,082 B · `6fd3e72cd64d`) | 1 | **2026-11-19** | Free, open-source exam prep for Nigerian students across JAMB, WAEC and NECO. 🟢 **Pushed on the day of this pass** — the clearest evidence for `911-F3`'s claim that this tier is *live and ungranted* rather than abandoned, and this one **is** granted. | EMEA — Nigeria |
| **KCSE-predictor** | https://github.com/001kenji/KCSE-predictor | Apache-2.0 (11,357 B · `c71d239df917`) | 1 | 2026-01-05 | Predicts likely examination topics by analysing **20+ years of KCSE past papers**. 🔵 **The method is the asset, not the prediction**: a longitudinal corpus of a national board's own papers is the input a studio needs for item generation and blueprint analysis, and Kenya's National AI Strategy 2025–2030 puts higher-education institutions at the centre of implementation (`intel/market.md` EMEA). 🟡 No published accuracy evaluation — treat the predictive claim as unvalidated. | EMEA — Kenya |
| **ICFES-Exam-Engine** | https://github.com/theteacherbot/ICFES-Exam-Engine | MIT (1,067 B · `95927f6f69fa`) | 0 | 2026-08-01 | Generates Saber 11 / ICFES-style assessments. 🟢 **The first Colombian examination agent this KB has ever carried**, and `911-F4` finds Colombia has the deepest permissive exam tier of the four LATAM markets measured — ahead of both Brazil and Mexico, which inverts the order market size would suggest. | LATAM — Colombia |
| **paes-ensayos** | https://github.com/matmiidu/paes-ensayos | MIT (1,065 B · `db233fe3a19a`) | 0 | 2026-08-12 | Configurable PAES mock exams: the user chooses the test, the content axes and the number of items. 🟢 **The first Chilean `PAES` row in this KB.** 🔵 Chile is also the region's most advanced regulator — National AI Policy since 2021 with a law in discussion — so a Chilean engagement has both an open starting point and a published compliance target. | LATAM — Chile |
| **Study-assistant** | https://github.com/Reethureddy8/Study-assistant | MIT (1,069 B · `ff3eb0698f8a`) | 2 | 2026-10-28 | Grounded RAG study assistant over **NCERT Class 9 Science** that **cites its sources**. 🟢 **Citation-grounding is the property that matters here**, not the size: it is the acceptance test `P23` is built around and the control India's own coverage says is missing. | APAC — India |
| **RAG-Enhanced-NCERT-Tutor** | https://github.com/praj2408/RAG-Enhanced-NCERT-Tutor | MIT (1,072 B · `8a909947f61b`) | 6 | 🔴 2024-10-20 | AI tutor over the NCERT curriculum. 🔴 **Two years without a push** — carried as a worked reference for the retrieval layer over NCERT material, **not** as a maintained dependency. | APAC — India |
| **Ncert__RAG__Chatbot** | https://github.com/MichealQuelazar/Ncert__RAG__Chatbot | MIT (1,075 B · `13908cd9b08e`) | 1 | 🔴 2025-12-18 | Full-stack application turning NCERT textbooks into a conversational tutor. 🟡 Self-described as production-ready at `1 ★` with no push in eleven months; the **full-stack shape** is the useful part. | APAC — India |
| **Sanshodhan** | https://github.com/datastiltskin/Sanshodhan | MIT (1,073 B · `909fd4f320c0`) | 1 | 2026-10-21 | **A `git diff` for NCERT textbooks across editions** — shows what changed in the national curriculum over time. 🟢 **The most original artefact in this section and the one with no equivalent anywhere in this KB.** 🔵 **Why it matters commercially**: every curriculum-aligned product this KB scopes (`P22`, `P23`, `P29`) silently assumes the curriculum is static. India's AI-and-computational-thinking rollout changes the syllabus from Class 3 in 2026-27 and Classes 9–10 in 2027-28, so **curriculum drift is a live maintenance cost**, and this is an instrument for measuring it. | APAC — India |
| **ePäko** | https://github.com/lindnerju/ePaeko | MIT (1,086 B · `5a44d126d2e6`, on `master`) | 3 | 🔴 2024-01-24 | Interactive tool for choosing Abitur examination subjects (`Prüfungsfachwahl`). 🟡 **Germany's only promotable row from this channel, and it is a form-logic helper rather than an AI agent** — which is itself the finding: the `Abitur` leg returned the pass's worst collision rate and just `7` nominal hits when co-termed (`911-F2`), so German examination supply is **unreachable on this channel**, not merely absent. | EMEA — Germany |

🔴 **Ten rows, and the number is the finding rather than a shortfall.** `14` terms × `2` query forms
returned `491` distinct repositories and `205` with education context; `32` carried a permissive
licence *field*; `19` were byte-read; `10` are agents worth a row here and `9` went to
`repos/foundations.md` and `verticals/solutions.md`. 🔵 **Fewer real rows beat padding** — and the
funnel from `637,622` nominal hits to `10` published agent rows is the honest cost of this channel.

## Ethiopia's national-examination tier — added `p912`, discharging `911-G4`

`911-G4` registered Ethiopia as a market that **surfaced by accident and was never queried**: two
Ethiopian artefacts arrived on `p911`'s South-African `matric` legs, which is a homonym, not a
channel. It is queried now — five terms, bare and co-termed, `43` distinct repositories — and the
result is the **most ungranted and lowest-ceiling market this KB has measured** (`912-F3`).

🟢 **Every grant below was byte-read on the resolved default branch with
`ingest/p912-grant-family.sh`**, this pass's corrected authority instrument — not with
`p880-licence-byteread.sh`, which `912-F2` measures getting two of this cohort's five granted
repositories wrong. Per-row evidence: `evidence/p912-grant-family.2026-11-19-p912.tsv`.

| Agent | Repo | Licence | ★ | Last push | What it does | Origin |
|---|---|---|---|---|---|---|
| **Ethio-Adaptive-Learning** | https://github.com/DeepBlue-dot/Ethio-Adaptive-Learning | Apache-2.0 (11,357 B · `c71d239df917`) | 7 | 2026-05-31 | AI-driven adaptive learning for Ethiopia's Grade 12 national examination, in TypeScript. 🟢 **The ceiling of the entire Ethiopian cohort at `7 ★`** and the only row in it above `3`. 🔵 Standard unmodified Apache-2.0 payload — byte-identical to `Jambora` and `KCSE-predictor` above, which is what a stock `LICENSE` from GitHub's picker looks like. 🟡 **A diverged copy exists**: `abm74/Ethio-Adaptive-Learning` carries the byte-identical licence file but a **different HEAD** (`336bf17` vs `3ad39ba`, `git ls-remote --symref`, `2026-11-19`), so it is a fork with its own commits, **not** a fold-duplicate — do not collapse the two. | EMEA — Ethiopia |
| **ethioexam** | https://github.com/ElnatanAnbelu/ethioexam | MIT (1,072 B · `fba331165d0b`) | 0 | 2026-09-20 | **Offline** practice application for the Grade 9–12 Natural Science national examination (names both ESSLCE and EUEE). 🟢 **The offline property is why it earns a row at `0 ★`**: it is the only artefact in this cohort built for the constraint that actually governs Ethiopian deployment, and it belongs to the same class as `kolibri` and `iiab` in `verticals/solutions.md` — low-connectivity delivery — rather than to the tutor class. | EMEA — Ethiopia |
| **eaes-bot** | https://github.com/robelasefa/eaes-bot | MIT (1,067 B · `cb1a9de3b176`) | 1 | 2026-09-16 | Telegram bot that tracks EAES examination results and notifies students when they publish. 🔵 **The delivery surface is the finding, not the code** (`T22`): where a board publishes results as a web drop and candidates have no institutional account, the **messaging channel is the product**, and this is the cheapest worked example of it this KB holds. | EMEA — Ethiopia |

🔴 **Three rows out of 43 repositories, and the posture behind them is the commercial answer.**
`81.4%` of the cohort carries **no licence file at all**, `70%` sit at **zero stars**, **none**
clears `100 ★`, and the ceiling is `7`. 🟡 **It is not abandonment**: `40%` were pushed on or after
`2026-09-01` and three within the seven days to `2026-11-19`. 🔵 **So Ethiopia is a build, and the
build has a named substrate** — EUEE/ESSLCE past papers and the adaptive shape `Ethio-Adaptive-Learning`
already demonstrates — but **nothing here is a dependency**. Measured in
`evidence/p912-ethiopia-rows.2026-11-19-p912.tsv`; legs in `evidence/p912-ethiopia-legs.2026-11-19-p912.tsv`.

## The per-institution LMS bridge (class `T30`) — restored and extended in `p908`

🔴 **Read this heading as a repair notice.** `p908` audited every line in this KB's two trending
logs that uses the words *"Promoted to"* against the file it names. **Of 30 distinct
repo → delivery-file promotion claims, 20 name a repository that is not in the file it was
promoted into.** Six of them were promoted into *this file* by `p798`
(`falkenslab/miyagi`, `nialvape/utn-mcp`, `HyNuwa/UniMCP`, `jamestesting0/tum-mcp`,
`kad-xyz/spbstu-mcp`, `simonseifert/merlin-mcp`) and were absent from it until this pass. The
cause is measured, not guessed: the `2026-11-17` (`p871`) rewrite of this file carried
**783 distinct repository addresses in, and 118 out**. Record:
[`promotion-audit.2026-11-19-p908.tsv`](../evidence/promotion-audit.2026-11-19-p908.tsv),
[`delivery-attrition.2026-11-19-p908.tsv`](../evidence/delivery-attrition.2026-11-19-p908.tsv).

Every row below was verified in `p908` on the two channels this base trusts
(`907-F2`): the grant was **byte-read from `raw.githubusercontent.com`** at the repository's
default ref, and stars / SPDX / `pushed_at` come from `gh api search/repositories`. Licence bytes
for all 36 addresses touched this pass:
[`licence-bytes.2026-11-19-p908.tsv`](../evidence/licence-bytes.2026-11-19-p908.tsv).

| Agent | Repo | Licence (byte-read) | ★ | Last push | Institution / system | Region | In `p908` |
|---|---|---|---|---|---|---|---|
| **education-agent-skills** | https://github.com/GarethManning/education-agent-skills | 🔴 **CC BY-SA 4.0** `1,230 B` | 1,016 | 2026-11-03 | 165 evidence-grounded skills for teachers and school leaders — **not software, and ShareAlike** (`T32`) | Global | restored |
| **TutorAI** (NTNU) | https://github.com/CogitoNTNU/TutorAI | **MIT** `1,140 B` | 39 | 2026-11-16 | NTNU — RAG tutor that cites the curriculum it answers from | EMEA 🇳🇴 | restored |
| **spbstu-mcp** | https://github.com/kad-xyz/spbstu-mcp | **MIT** `1,064 B` | 🔴 **8 — third consecutive decline (19 → 10 → 8, `p938`)** | 2026-11-10 | SPbPU — institutional Moodle (`dl.spbstu.ru`), university mail **and the national `openedu.ru`** | EMEA 🇷🇺 | restored |
| **Skolverket-MCP** | https://github.com/isakskogstad/Skolverket-MCP | **MIT** `1,093 B` | 13 | 2026-04-22 | Sweden's **National Agency for Education** open data — a *national* source, not a campus | EMEA 🇸🇪 | restored |
| **utn-mcp** | https://github.com/nialvape/utn-mcp | **ISC** `748 B` | 13 | 2026-11-13 | UTN — aula virtual (Moodle) **+ Sysacad**; the best credential hygiene in this cohort | LATAM 🇦🇷 | restored |
| **udesa-mcp** | https://github.com/changazo/udesa-mcp | **Apache-2.0** `10,173 B` | 4 | 2026-11-17 | Universidad de San Andrés Campus Virtual (Moodle); preview-then-confirm on every write | LATAM 🇦🇷 | restored |
| **UniMCP** | https://github.com/HyNuwa/UniMCP | 🟡 **MIT + inherited ISC, conjunctive** `1,980 B` | 1 | 2026-11-14 | Argentine universities — Moodle **+ SIU Guaraní**; Guaraní read-only | LATAM 🇦🇷 | restored |
| **siu-guarani-mcp** | https://github.com/jpmanson/siu-guarani-mcp | **MIT** `1,074 B` | 1 | 2026-08-10 | **SIU-Guaraní** *autogestión docente* — the SIS the Argentine national university system runs | LATAM 🇦🇷 | restored |
| **tum-mcp** | https://github.com/jamestesting0/tum-mcp | **MIT** `1,092 B` | 1 | 2026-11-18 | TU München — Moodle **+ Artemis** (autograder) + TUM Live + TUMonline | EMEA 🇩🇪 | restored |
| **merlin-mcp** | https://github.com/simonseifert/merlin-mcp | **MIT** `1,070 B` | 1 | 2026-11-16 | **Merlin** — SRCE's *national* Moodle tenancy for Croatian universities. Read-only; phone-approved sends | EMEA 🇭🇷 | restored |
| **TutorIA** | https://github.com/LabSirius/TutorIA | **MIT** `1,069 B` | 0 | 2026-10-27 | Universidad Tecnológica de Pereira — autonomous tutor for **rural** higher education in Risaralda | LATAM 🇨🇴 | restored |
| **miyagi** | https://github.com/falkenslab/miyagi | **MIT** `1,078 B` | 0 | 2026-11-18 | Moodle course assistant on the **teacher's** side: grades to the teacher's own rubric, staffs the forum | Global | restored |
| **agente-bncc-professores** | https://github.com/GuilhermeScarpini/agente-bncc-professores | **MIT** `1,074 B` | 0 | 2026-10-21 | Lesson plans and exams anchored to **BNCC** skill codes, semantic search, Gemini or DeepSeek | LATAM 🇧🇷 | restored |
| **campus-cli** | https://github.com/alejooroncoy/campus-cli | **ISC** (API) | 13 | 2026-11-18 | UPC Aula Virtual — **Blackboard Learn**, terminal + MCP | LATAM 🇵🇪 | 🆕 filed |
| **UJI-MCP** | https://github.com/Victor-Blasco/UJI-MCP | **MIT** `1,063 B` | 1 | 2026-11-05 | Universitat Jaume I aula virtual (Moodle) + Google Tasks; targets four different agent clients | EMEA 🇪🇸 | 🆕 filed |
| **mcp-uned** | https://github.com/kta41/mcp-uned | **MIT** `1,071 B` | 1 | 2026-10-18 | **UNED** (`agora.uned.es`) — Europe's largest distance university by enrolment | EMEA 🇪🇸 | 🆕 filed |
| **autonoma-cli** | https://github.com/Just253/autonoma-cli | **MIT** `1,064 B` | 1 | 2026-11-17 | Campus Virtual course listing and file download. 🟡 **Names no country** — not placed | — | 🔴 **DEAD — withdrawn `p941`.** Address gone on all three channels (`git ls-remote` auth-prompt ×3, `raw` README `404`, absent from `search/repositories`). **Not a rename** — `ls-remote` follows rename redirects and this one does not resolve, so the repository was deleted or made private within 6 days of being filed at 1 ★. A same-named `SergioTijero/autonoma-cli` exists (0 ★, pushed 2026-08-01) and is **not** claimed as a successor |
| **DUTIC-mcp** | https://github.com/JOSETRA44/DUTIC-mcp | **MIT** `1,066 B` | 0 | 2026-11-07 | **DUTIC** aula virtual (UNSA, Arequipa) — *"for AI agents and humans"* | LATAM 🇵🇪 | 🆕 filed |
| **udb-copilot** | https://github.com/franc1sc0sv/udb-copilot | **MIT** `1,066 B` | 0 | 2026-10-25 | **Universidad Don Bosco, El Salvador** — cited notes, the teacher's method, Moodle + mail, daily digest | LATAM 🇸🇻 | 🆕 **first Central America row in this base** |
| **poli** | https://github.com/SebasB76/poli | **MIT** `1,065 B` | 0 | 2026-11-16 | **ESPOL** (Ecuador) — the only **Canvas**-protocol bridge in this cohort | LATAM 🇪🇨 | 🆕 filed |
| **IAula-Virtual-Uleam** | https://github.com/VxGM/IAula-Virtual-Uleam | **MIT** `1,061 B` | 0 | 2026-11-17 | ULEAM (Ecuador) Moodle monitor — novedades, tareas, descargas, NotebookLM hand-off | LATAM 🇪🇨 | 🆕 filed |
| **tuaulavirtual-unam-mcp** | https://github.com/alanmagno1/tuaulavirtual-unam-mcp | **MIT** `1,067 B` | 0 | 2026-09-09 | **UNAM** *Tu Aula Virtual* (Moodle) — Latin America's largest university | LATAM 🇲🇽 | 🆕 filed |
| **CampusUNSA** | https://github.com/MarcoXMarquez/CampusUNSA | **MIT** `1,130 B` | 0 | 2026-11-19 | UNSA (Peru) — **offline-first PWA + WhatsApp/Telegram** assistant over Classroom and DUTIC Moodle, `@unsa.edu.pe` SSO | LATAM 🇵🇪 | 🆕 filed |
| **Skill-Moodle** | https://github.com/Group-Active-IA/Skill-Moodle | **MIT** `1,079 B` | 0 | 2026-09-24 | UTN TUP campus navigator — shipped as a **Claude Code skill**, not a server (`T22`, `T31`) | LATAM 🇦🇷 | 🆕 filed |
| **aulasvirtuales-toolkit** | https://github.com/alexFiorenza/aulasvirtuales-toolkit | **MIT** `1,070 B` | 0 | 2026-08-26 | UTN FRBA `aulasvirtuales` — tools *"to interact through agentic tools"* | LATAM 🇦🇷 | 🆕 filed |
| **campus-usc** | https://github.com/PabloPC05/campus-usc | **MIT** `1,066 B` | 0 | 2026-11-18 | Universidade de Santiago de Compostela Campus Virtual in the terminal | EMEA 🇪🇸 | 🆕 filed |

🟢 **Region movement from this section alone: LATAM `+13` institutional rows across seven countries
(🇦🇷 🇧🇷 🇨🇴 🇪🇨 🇲🇽 🇵🇪 🇸🇻), EMEA `+7` across six (🇩🇪 🇭🇷 🇳🇴 🇷🇺 🇸🇪 🇪🇸).** An institutional agent
names its university, so **it places itself** — no region inferred from a README, which is the
property that makes this class the cheapest regional evidence in the base.

🔴 **Three repositories from the same cohort were found, measured and *not* filed, because they
carry no licence at all**: `PedroCarassale/utn-mcp` (UTN FRLP Moodle, 1 ★),
`A-F-V-A/unihelp-mcp-a2a` (university service-desk triage in four agent architectures, 0 ★) and
`MoonquantCap/agentes-ia-ucema` (UCEMA, 3 ★). All three return `README` `200` — they are real and
unusable. 🟡 **Four of the seven bridges in `907-F4` were unlicensed too, so the unlicensed share of
this class is now `7 / 30`.** The pattern holds: a bridge written by one student for one campus is
not published as supply.

## Adjacent: Open edX first-party AI

| Repo | Licence | ★ | Last push | Notes |
|---|---|---|---|---|
| https://github.com/openedx/openedx-ai-extensions | AGPL-3.0 | 17 | 2026-11 | **First-party Open edX AI extension point.** Newly surfaced this pass. AGPL, like the platform — fine for hosting, a problem for a closed derivative. |
| https://github.com/openedx/edx-ora2 | AGPL-3.0 | 64 | 2026-11-13 | Open-response assessment (peer/self/staff grading). The natural seam for an AI grading assist. |
| https://github.com/blend-ed/openedx-mcp | AGPL-3.0 | 3 | 2026-10-22 | Open edX admin operations (staff/superuser) as an MCP facade, native `openedx-platform` APIs only, targeting the **Ulmo** release. Paired with its Tutor plugin https://github.com/blend-ed/tutor-contrib-openedxmcp (AGPL-3.0, 2 ★). **Added p893 — and with a correction.** Secondary coverage of the September 2026 Open edX blog announcement reads as though this is a first-party `openedx/*` project. **It is not**: both repos live under `blend-ed`, a vendor org. It is announced-on-the-official-blog, which is not the same as governed-by-the-foundation. Treat it as a credible vendor contribution with no foundation maintenance guarantee. |

## General-purpose agents worth composing into education work

Not education products, but what an engagement will actually reach for.

| Agent / framework | Repo | Licence | ★ | Why it matters here |
|---|---|---|---|---|
| **CrewAI** | https://github.com/crewAIInc/crewAI | MIT | 61,103 | Role-based multi-agent orchestration — maps cleanly onto instructor / tutor / grader / reviewer splits. |
| **LangGraph** | https://github.com/langchain-ai/langgraph | MIT | 45,157 | Graph-structured orchestration. The right primitive when a tutoring policy must be auditable: policy checks become explicit nodes. |
| **AI Engineering Hub** | https://github.com/patchy631/ai-engineering-hub | MIT | 42,045 | Not an agent: a large collection of worked agent projects. Useful as staff-upskilling material. |
| **STORM** | https://github.com/stanford-oval/storm | MIT | 31,912 | Generates cited, structured long-form articles. Repurposes well for courseware drafting. **Last push 2025-09-30 — effectively dormant;** pin a version. |
| **GPT Researcher** | https://github.com/assafelovic/gpt-researcher | Apache-2.0 | 30,785 | Autonomous research agent with citation discipline — literature-review scaffolds in higher ed. |
| **OpenHands** | https://github.com/OpenHands/OpenHands | MIT | 93,841 | Coding agent; the practical choice for automating LMS plugin and migration work. 🔴 **Slug corrected in p896, and in the opposite direction to the earlier note.** `OpenHands/OpenHands` is the canonical repo (93,731 ★, pushed 2026-11-18); `All-Hands-AI/OpenHands` is a **rename alias** that `raw.githubusercontent.com` still serves, which is why earlier passes read it as canonical. The star count was recorded here as *unavailable* only because the alias was being queried. Org also ships https://github.com/OpenHands/software-agent-sdk (MIT). |
| **LibreChat** | https://github.com/LibreChat-AI/LibreChat | MIT | 47,349 | Multi-model chat front end with auth and per-user quotas; fastest route to a governed institutional chat tier. 🔴 **Slug corrected in p896**: `LibreChat-AI/LibreChat` is canonical (47,317 ★, pushed 2026-11-18); `danny-avila/LibreChat` is a rename alias. Same failure mode as the OpenHands row above — see `agents/trending.md` p896 for the gate that catches it. |

**Teaching assets, measured for the first time in p890.** Not agents and not education
products, but the two largest permissively licensed *curricula* relevant to this KB, and both
usable as client-enablement or staff-upskilling courseware that can be rebranded and extended:
https://github.com/microsoft/ai-agents-for-beginners (MIT, **80,197 ★**, pushed 2026-11-17 —
larger than any education agent that exists) and https://github.com/huggingface/agents-course
(Apache-2.0, **35,115 ★**, pushed 2026-11-17).

**🟢 Resolved in `p896`: the three "unavailable" star counts were never unavailable.** This note
used to record that `All-Hands-AI/OpenHands`, `danny-avila/LibreChat` and
`openedx/edx-platform` were *consistently absent from `search/repositories` across repeated
query shapes* while their `LICENSE` files returned `200` on `raw.githubusercontent.com` — and
left it as an unexplained limitation of the channel. **The anomaly was correctly measured and
wrongly diagnosed.** All three are **rename aliases**:

> `raw.githubusercontent.com` follows GitHub's rename redirects; the search API's `repo:`
> qualifier does not. A slug that serves `200` on raw but returns **0 hits** from `repo:` has
> been **renamed** — the canonical name is the one search can see.

| Alias | Canonical | Measured 2026-11-18 |
|---|---|---|
| `All-Hands-AI/OpenHands` | **`OpenHands/OpenHands`** | **93,731 ★**, MIT |
| `danny-avila/LibreChat` | **`LibreChat-AI/LibreChat`** | **47,317 ★**, MIT |
| `openedx/edx-platform` | **`openedx/openedx-platform`** | **8,242 ★**, AGPL-3.0 |

Run over all **172** live slugs in this KB, the gate returns exactly these three
(`evidence/rename-alias-gate.2026-11-18-p896.tsv`). **The symptom is diagnostic, not a dead end:
three identical anomalies had one cause, and it was recoverable with the channels already in
use.**

## Emerging pattern worth naming: the tutor as an agent *skill*

A distinct cohort of repos created since August 2026 delivers tutoring not as a web app but as
a **skill or MCP server inside an existing coding agent** — `ArnaudGuiovanna/tutor-mcp`
(MIT, 104 ★), `boyuchengz/canvas-mcp` (MIT, 118 ★), `BaronCyrus/dsh-aha-tutor` (MIT, 46 ★),
`smashburger-dev/socratic-workshop` (MIT, 24 ★), `bayshores/godspeed` (AGPL-3.0, 22 ★),
`Aisland-SJL/Aisland-teach` (MIT, 18 ★). All are small, but the direction is consistent and it
shortens time-to-pilot dramatically: no front end to build, and the learner already has the
client installed.

🔴 **p896 raises the cohort ceiling to 125 ★, and the member that raises it was deleted from
this shelf by this KB.** `flysheep-ai/education-skills` (MIT, **125 ★**) is a collection of
education agent skills — a cohort member by definition. It was carried in `agents/top.md`,
removed by the 2026-11-18 cleanup, and therefore absent from the set every subsequent
measurement enumerated. This is the **second** time this cohort has been declared flat against
an incomplete roster, and it is the worse of the two: in p892 the missing member had never been
found, whereas here it had been found, placed, and then dropped. **Re-enumerating from the live
shelf is not enough when the shelf is what changed** — enumerate from the shelf *and* its
history (`evidence/shelf-vs-history-diff.2026-11-18-p896.tsv`). The 1,000 ★ watch condition is
untouched: 125 is still an order of magnitude short.

**p892 revised this cohort's reading, and the revision is about method.** p890 and p891 both
measured the cohort, found every member unmoved, and concluded the form had no traction.
**`tutor-mcp` (104 ★) was not in the set either pass measured** — it was found this pass by a
fresh discovery search rather than by re-measuring known rows. Including it, the cohort maximum
was recorded as 118 ★ (now 125, above), but the cohort is **not** static: `tutor-mcp` was pushed 2026-11-17 while
`boyuchengz/canvas-mcp` has been idle since 2026-10-27. **Star traction is still absent;
development activity is not.** The lesson is that re-measuring a set you did not re-enumerate
produces "nothing changed" by construction. Watch condition unchanged — 1,000 ★ marks the form
established — but re-enumerate before re-measuring. Tracked in `agents/trending.md`.

🟢 **`p903` found this form executed against a national curriculum, and it changes what the
1,000 ★ watch condition is measuring.** Every cohort member above is a *tool* — a tutor delivered as
an MCP server or a skill, ceiling **125 ★**. `revolover00/Bakloriya-AI-SKILLS` (6 ★, **unlicensed**,
28,402 KB, EMEA — Egypt) is the same delivery form carrying **Egypt's complete approved 2026/2027
curriculum: 300 units across the Baccalaureate, General Secondary, Preparatory and Primary stages.**
It ships **no application at all** — no server, no model, no framework. There is an `AGENTS.md`
routing guide at a raw URL, and a prompt the student pastes into *any* model, which then walks
`skills/<stage>/<grade>/<term>/<subject>/` by itself. Its anti-hallucination control is a
**corpus-scoping instruction**, not a retrieval system: *stay inside the syllabus, do not mix grades
or terms.*

🔵 **The reading this forces.** This file's standing verdict — *"shortens time-to-pilot and belongs
in the demo kit; it does not belong on a client roadmap yet"* — was derived from a cohort of tools,
and **stars are the wrong instrument for a corpus.** A curriculum corpus is used by the students who
need that curriculum; 6 stars from Egyptian secondary students is not the same signal as 6 stars on
a developer tool, and a 1,000 ★ threshold will never fire on a national-curriculum repository no
matter how many learners it serves. **The watch condition stays at 1,000 ★ for the tool cohort and
is the wrong test for the corpus form, which needs a different one: curriculum coverage and
maintenance recency.** On those, `Bakloriya-AI-SKILLS` reads as complete and current (300/300 units,
pushed 2026-11-09) — and **unusable**, because it carries no grant. The pattern that takes the
schema and discards the content is `compose/patterns.md` **P22**.

🔴 **`p909` makes it three times this cohort has been enumerated incompletely, and this time the
missing member was in the log the whole time.** `geekjourneyx/interactive-learning` (**MIT**,
**52 ★**, byte-read `LICENSE@HEAD`, 1,069 B, `sha256₁₂ 02b7dc1969f4`) has been named in
`agents/trending.md`, `repos/trending.md`, `intel/market.md` and `intel/open-gaps.md` since
`p907` — and had **no row in any delivery file** when `p909` opened them. `p908`'s own supply leg
listed it among repositories *"all four already held"*: held in the **log**, not in **delivery**.
That is `908-F1`'s divergence landing inside the one cohort `p896` had already flagged for roster
incompleteness, which makes it the third instance rather than a new class. 🟢 **It now has a row
in the table above.** It is the cohort's clearest *pedagogical* statement rather than its largest
member: it refuses to be a summariser, converting material into a **verifiable learning path**
with an exportable **HTML checkpoint card**, on the explicit thesis that *"a summariser solves
compression, not misunderstanding."* 🟡 At 52 ★ it does not approach the ceiling, which `p909` **remeasured at 126 ★**
(`flysheep-ai/education-skills`, MIT, pushed `2026-01-30` — up 1 from the 125 ★ `p896` recorded);
`ArnaudGuiovanna/tutor-mcp` also moved, 104 → **107 ★**. The **1,000 ★** watch condition is
untouched — the cohort remains an order of magnitude short.

## Skill-packaged teaching agents and generic LMS bridges — added `p914`

Fourteen addresses added. Discovery channel: `gh api search/repositories` over seven
education-shaped queries bounded by `pushed:>2026-09-01`; grant adjudicated by
**`ingest/p913-grant-authority.sh`** (the corrected authority), byte-read on the resolved
branch. Metrics and grants per row:
`evidence/p914-new-supply-metrics.2026-11-19-p914.tsv`,
`evidence/p914-new-supply-grants.2026-11-19-p914.tsv`.

🔵 **Two channels, 24 addresses, zero family disagreements** on the 16 rows where the API named
a licence. That is not a contradiction of `p913`'s 15.4% change rate: `p913` re-adjudicated
*published cells* graded by a defective instrument, and this pass measured *fresh* addresses with
the corrected one. The channels disagree about **old verdicts**, not about bytes.

| Agent | Repo | Licence (byte-read `p914`) | ★ | Last push | What it does | Origin |
|---|---|---|---|---|---|---|
| **teacher-to-skills** | https://github.com/JuneYaooo/teacher-to-skills | **Apache-2.0** (`main/LICENSE`, 11,358 B, `sha256₁₂ cfc7749b96f6`) | 486 | 2026-11-07 | Distils a *named human teacher's* material into a source-backed agent skill that teaches until the learner is independent. Python. The retrieval contract is "source-backed", so the citation trail is a first-class output rather than a prompt instruction. | APAC — China |
| **WordLink** | https://github.com/orionsheep/wordlink | **MIT** (`main/LICENSE`, 1,093 B, `sha256₁₂ b0f3e0f68927`) | 429 | 2026-11-05 | Vocabulary learning on a **fine-tuned 1.5B model (SFT + DPO) that runs offline in the browser**. TypeScript. 🟢 The only row in this cohort that ships its own trained weights and needs no inference vendor at all. | APAC — China |
| **moodle-ai-skill-navigator** | https://github.com/Berserk-hub150/moodle-ai-skill-navigator | 🔴 **GPL-3.0** (`main/LICENSE`, 35,153 B, `sha256₁₂ ebdc0e5b7005`) | 279 | 2026-11-07 | Moodle plugin: tutoring, quiz generation, mind maps and RAG over course material. PHP. The most featured AI Moodle plugin measured in this base — and copyleft, which for a Moodle plugin is the *expected* posture, not a trap. | EMEA/Global — Moodle plugin estate |
| **AILearningGuide** | https://github.com/Fazmin/AILearningGuide | **MIT** (`main/LICENSE`, 1,081 B, `sha256₁₂ e29ef713b542`) | 259 | 2026-11-15 | Desktop app, **58 labs** across ML fundamentals, transformers, RAG, agents, fine-tuning and quantisation. TypeScript. Curriculum-as-application: the labs are the product, not documentation around one. | Global |
| **cram-engine** | https://github.com/liuliu667/cram-engine | **MIT** (`main/LICENSE`, 1,064 B, `sha256₁₂ c33ea68946e4`) | 181 | 2026-10-22 | Exam-cram skill built on **explicit learning-science stages** — four-phase interactive teaching under a hard time budget. Chinese-language. 🟢 States its pedagogy as the architecture, which is what `P23`'s acceptance test needs. | APAC — China |
| **SelfSemester** | https://github.com/munitkala/SelfSemester | **MIT** (`main/LICENSE`, 1,081 B, `sha256₁₂ f5fe104e348d`) | 108 | 2026-11-16 | Turns any subject into a **full scheduled, graded course** — built *and marked* by the user's own agent runtime. **Rust**, Windows. Created 2026-11-04: 108 ★ in twelve days. | Global |
| **brightspace-mcp-server** | https://github.com/RohanMuppa/brightspace-mcp-server | **MIT** (`main/LICENSE`, 1,068 B, `sha256₁₂ 047079fbd491`) | 68 | 2026-11-18 | MCP server for **D2L Brightspace**, stated to work with *any* school rather than one tenant. TypeScript. 🟢 **This closes the seam `verticals/solutions.md` recorded for D2L**, which until now had only `POLITEMALL-MCP` — a two-system Singapore-specific bridge. See `T42`. | North America — D2L's core market |
| **claude-moodle-dev** | https://github.com/SaadRahman01/claude-moodle-dev | **MIT** (`main/LICENSE`, 1,068 B, `sha256₁₂ df0b3e71710c`) | 43 | 2026-06-22 | Moodle **development** toolkit for coding agents: skills for XMLDB, Hooks API, PHPUnit, Behat, AMD, privacy/GDPR and security review. Python. Not a learner tool — it is the tier that makes a Moodle plugin engagement go faster, and it is permissive while Moodle is not. | Global |
| **Tov-learn** | https://github.com/TovTechOrg/Tov-learn | **MIT** (`master/LICENSE`, 1,064 B, `sha256₁₂ 092d389ac156`) | 36 | 2026-09-29 | Tutor skill with **spaced repetition**, personalised project examples and a visual progress dashboard. PowerShell. | EMEA — Israel |
| **chemdraw-mcp** | https://github.com/jurimaxam-dotcom/chemdraw-mcp | **Apache-2.0** (`main/LICENSE`, 11,358 B, `sha256₁₂ cfc7749b96f6`) | 32 | 2026-11-18 | MCP server that draws **structures, reactions, mechanisms, peptides and proteins locally**. Python. The first STEM-notation generator in this base: chemistry teaching needs a renderer, not a chat turn, and local rendering keeps student work off a vendor. | Global |
| **SOLA** (`moodle-local_ai_course_assistant`) | https://github.com/saylordotorg/moodle-local_ai_course_assistant | 🔴 **GPL-3.0** (`main/LICENSE`, 35,149 B, `sha256₁₂ 3972dc9744f6`) | 21 | 2026-11-19 | *Saylor Online Learning Assistant* — AI learning-coach Moodle plugin. PHP. 🟢 **Published by Saylor Academy itself**, a named non-profit provider, not by an individual. Pushed *today*. See `T42`: the institution-published limb. | North America — Saylor Academy |
| **liu-xiaoyan-skill** | https://github.com/tong666-bit/liu-xiaoyan-skill | **MIT** (`master/LICENSE`, 1,068 B, `sha256₁₂ 8626b7112026`) | 21 | 2026-10-09 | CET-4/6 and postgraduate-entrance English coach: reading evidence, listening review, long-sentence parsing, essay marking, revision plan. Styled after a named Chinese test-prep teacher, explicitly unofficial. | APAC — China |
| **ku-portal-mcp** | https://github.com/SonAIengine/ku-portal-mcp | **MIT** (`main/LICENSE`, 1,068 B, `sha256₁₂ aa35608133a4`) | 13 | 2026-10-03 | MCP server for **Korea University**'s KUPID portal *and* Canvas: notices, schedules, library seats, assignments, grades. Python. First Korean campus bridge in this base; the library-seat call is a reminder that the useful campus agent is mostly not academic. | APAC — South Korea |
| **ieee-mcp** | https://github.com/danieltyukov/ieee-mcp | **MIT** (`master/LICENSE`, 1,071 B, `sha256₁₂ fc20bfdfe931`) | 7 | 2026-11-14 | MCP server for **IEEE Xplore** — search, cite and read, with no IEEE API key, full text resolved **through the user's own university subscription**. TypeScript. 🔵 Same credential posture as `T30`: entitlement stays with the learner, so procurement is not on the critical path. | Global |

### 🔴 Refused this pass — four addresses that would have passed a star filter

| Repo | ★ | Why it is not in the table above |
|---|---|---|
| https://github.com/aaryansamanta/AI-Ethos | **497** | 🔴 **No licence payload.** 16 names over 3 branches, all `404`; API SPDX `NONE`. The highest-starred find of the pass, a 501(c)(3) delivering multilingual tutoring to underserved learners — and nothing in it can be redistributed. |
| https://github.com/jeremy-xuan/SocraticNovel | 32 | 🔴 **CC BY-NC-SA 4.0** (1,227 B, `sha256₁₂ 593122cbd00b`). **NonCommercial** — unusable in a client deliverable at any tier. An instance of `T32`. |
| https://github.com/vincenzo-afk/KingstonConnect | 41 | 🔴 **No licence payload** (16×3 ladder, all `404`). College management platform with an embedded StudyGPT. |
| https://github.com/Piyushtanwani/DAU-buddy | 7 | 🔴 **No licence payload** (16×3 ladder, all `404`). Campus MCP server for DA-IICT, India. |

### 🟡 Admitted with the grant split named — and `p640`'s size band earned its keep

Both rows below carry an **MIT title line outside the 1,000–1,250 B band**, which is exactly the
condition `p640` wrote the band to catch. The authority flagged both as `MIT-TITLE-OUT-OF-BAND`;
reading the payload confirmed a split grant in both. 🟢 **Two for two — a positive control for the
band, recorded because this base has never had one.**

| Repo | ★ | Payload | What the split actually is |
|---|---|---|---|
| https://github.com/aaryansamanta/NextGen-AI | 491 | 1,327 B · `31d2ea3bba94` | **MIT for source code only.** Brand assets, team photos, videos, logos and the top-level PDFs in `website/img`, `website/video` are reserved © NextGenAI and require written contact before reuse. 🟢 The *code* is usable; the org's identity material is not, which is the correct and unremarkable posture — it is only a trap for a scanner that reports one licence per repo. |
| https://github.com/Andiii208/seu-handbook-skill | 55 | 1,497 B · `965a0edb5701` | 🔴 **MIT on the code, CC BY-NC-SA 4.0 on `references/` and `data/`** — the Southeast University student handbook text, which *is* the product. The skill's whole value is the clause-level handbook corpus, and that corpus is **NonCommercial**. Ship the retrieval code, re-author the corpus, or do not ship. A textbook instance of `T25`, now with the MIT band as its detector. |

## Oral reading fluency, degree audit and advising agents — added `p916`

🔴 **The first four rows exist in a tier this base published as a *void*.** `P17`'s oral-reading-fluency
void was declared at the sixth pass and "reproduced exactly" as recently as `p890` at
`total_count = 4`. It was an artefact of query shape: `oral reading fluency assessment` AND-matches
four terms and returns **4**; `"reading fluency"` returns **102**. Every row below fails that AND on
a word, not on substance — `ReadPulse` even carries the phrase *"oral reading fluency"* verbatim and
is excluded because it says *"Assesses"* and not *"assessment"*. See `agents/trending.md` `916-F3` —
and note that *nothing about the tier changed*, only the question. Every grant below is byte-read on
the resolved branch with `ingest/p913-grant-authority.sh`; every **Origin** is from a byte-read
`README`, never from an owner name (`912-F4`), and where the README carries no country signal the
cell says so rather than guessing.

| Agent | Repo | Licence | ★ | Last push | What it does | Origin |
|---|---|---|---|---|---|---|
| **Poodll ReadAloud** | https://github.com/justinhunt/moodle-mod_readaloud | 🔴 **GPL-3.0-or-later — and there is no licence file.** Byte-read over 16 filenames × 3 branches: `404` on every one. The grant is in the `README` (*"License: GNU GPL v3 or later"*) **and in the full GNU header block of `version.php`, `lib.php` and `mod_form.php`**. See `916-F2` — 🟢 **independently reproduced `p917`** by `ingest/p917-header-layer.sh`, which discharges `916-G2` and makes this the general rule for the ecosystem: *for a Moodle plugin, `version.php` is the grant authority, not `LICENSE`* (2 of 2 plugins measured) | 6 | **2026-10-28** | Guided reading-fluency + comprehension activity for Moodle: student listens, practises line by line, reads aloud; **speech recognition scores words-per-minute and accuracy automatically**, then an optional comprehension quiz. The only actively-developed artefact in the tier | Global (Moodle plugin) |
| **AIRFluTe** | https://github.com/OSU-slatelab/AIRFluTe | 🟢 **Apache-2.0** | 3 | 2022-12-08 | *An Intelligent Reading Fluency Teacher.* Streaming deep models fine-tuned on **children's** speech; real-time visual tracking plus a teacher model that prompts with synthesised voice on a hard word | **North America** — Ohio State SLaTe lab (from README) |
| **LEPIC** | https://github.com/JambuOverflow/lepic | 🔴 GPL-3.0 | 7 | 2021-07-11 | Android/iOS app for teachers and literacy professionals: upload a student's read-aloud recording, mark the errors, get duration and words-per-minute. **Won the ICSE 2021 Student Contest on Software Engineering** | **LATAM** — Brazil, University of Pará (from README) |
| **ReadPulse** | https://github.com/dungnotnull/ReadPulse-AI-Agent | 🟢 **MIT** | 3 | 2026-09-15 | Virtual reading-specialist **voice agent** on AssemblyAI; assesses a read-aloud in conversation. Three months old — read it as a reference implementation, not an upstream | 🟡 not placed — README carries no country signal |
| **DegreeWorks CLI** | https://github.com/Aaryan-Kapoor/degreeworks-cli | 🟢 **MIT** | 5 | 2026-10-08 | Read-only CLI over **Ellucian DegreeWorks** that *"lets an AI agent build your exact semester schedule"* from real sections. 🔵 **Textbook `T30`**: a bridge to a commercial registrarial system, built per-institution on the **user's own credentials**, needing no institutional consent | **North America** — Kennesaw State (from README) |
| **Compass** | https://github.com/Kanjo-Elkamira-Ndi/Compass | 🟢 **MIT** | 11 | 2026-08-12 | *"Turns a standard student information system into an AI-powered academic advisor."* The advising tier's only permissive, currently-maintained agent | **EMEA** — **Cameroon** (from README). 🟢 The second Africa-origin row this base holds, after `elimu-ai` |

🔵 **Why the advising pair matters more than its star counts.** `degreeworks-cli` and `Compass`
bracket the same problem from opposite ends: one reaches *into* a commercial SIS/degree-audit
product on the student's own login, the other sits *on top* of whatever SIS an institution runs.
Both are MIT. For an engagement where the client's registrarial system is a vendor product with no
agent story — which is most of them — these are the two shapes available, and `P12`'s
UniTime-based pattern is the third.

🔴 **What this table does not contain.** No APAC-origin row. Eleven discovery legs produced none,
which is a statement about these eleven angles and not about APAC supply — `p906` measured a full
Mandarin tier at scale. It is written down because an unstated absence reads as coverage.

## Study, recall and grading-bridge agents — added `p915`

Nine addresses from twelve discovery legs (angles distinct from `p914`'s seven), every grant
byte-read on the resolved branch with `ingest/p913-grant-authority.sh`. The cohort's centre of
gravity is **spaced repetition** and **the grading bridge** — not the chat tutor.

🔴 **Two rows in this table are copyleft and the reason is structural, not incidental.** See `T42`:
`anki-mcp-server-addon` runs *inside* an AGPL-3.0 host and inherits its grant, while the same
owner's `anki-mcp-server` — which talks to Anki from outside the process — is MIT. The process
boundary is the licence boundary.

| Agent | Repo | Licence (byte-read `p915`) | ★ | Last push | What it does | Origin |
|---|---|---|---|---|---|---|
| **LearnKit** | https://github.com/ctrlaltwill/LearnKit | **MIT** (`main/LICENSE.md`, 1,068 B, `sha256₁₂ 38a90d0f7738`) | 185 | 2026-10-31 | Turns an **Obsidian vault** into a study system: flashcards, spaced repetition, review queue and analytics over notes the learner already wrote. TypeScript. 🔵 No content ingestion step — the corpus is the learner's own notes, which sidesteps the content-licence trap `T25` describes | Global |
| **flashcards-open-source-app** | https://github.com/kirill-markin/flashcards-open-source-app | **MIT** (`main/LICENSE`, 1,070 B, `sha256₁₂ 0e319ca9aaa9`) | 119 | 2026-11-19 | AI-generated flashcards for daily study across **iOS, macOS, Android and web** — exam prep and vocabulary. TypeScript. The only cross-platform-native row in this cohort | Global |
| **anki-mcp-server-addon** | https://github.com/ankimcp/anki-mcp-server-addon | 🔴 **AGPL-3.0** (`main/LICENSE`, **227 B**, `sha256₁₂ 34b58d896fdb`) — a **by-reference** grant, see `T43` | 104 | 2026-11-17 | An **Anki addon** implementing an MCP server, so an agent reaches the live deck from inside the application rather than over a side channel. Python. 🔴 **Inherits AGPL-3.0 from Anki itself; may not be bundled in a closed deliverable.** Use the MIT `anki-mcp-server` row above for that | Global |
| **true-recall** | https://github.com/pieralukasz/true-recall | **MIT** (`main/LICENSE`, 1,070 B, `sha256₁₂ 23444362494b`) | 68 | 2026-11-16 | Native spaced repetition for **Obsidian**: AI-generated cards, **FSRS v6** scheduling, image occlusion, retention analytics. TypeScript. 🟢 The most current scheduler generation measured in this base | Global |
| **studiamo** | https://github.com/NaEs25/studiamo | 🔴 **AGPL-3.0** (`main/LICENSE`, 33,880 B, `sha256₁₂ f0c3e444e06d`) | 27 | 2026-10-30 | Turns YouTube videos, PDFs and notes into active-recall flashcards with spaced repetition, **fact verification** and Telegram delivery. Python. 🔵 The fact-verification stage is what `P23`'s hallucination gate asks for, shipped as a pipeline step | 🟡 EMEA — Italian-language project name; **origin inferred from naming, not verified** |
| **ProcrastiLearn** | https://github.com/Vladyslav-Soldatenko/ProcrastiLearn | **Apache-2.0** (`master/LICENSE`, 11,351 B, `sha256₁₂ 45386cd5bf35`) | 25 | 2026-11-01 | Android app that **gates chosen apps** (TikTok and the like) behind flashcard reps — opening a gated app triggers a full-screen review. Kotlin. 🔵 Distribution mechanism rather than content: the intervention is placed where the attention already is | Global |
| **Exam_Intellect** | https://github.com/RakeshBabuGajula/Exam_Intellect | **MIT** (byte-read on `ExamIntellect/LICENSE`, 1,075 B, `sha256₁₂ a4e58d1074c9`; the identical payload is also on `master`) | 19 | 2026-10-15 | AI proctoring dashboard: live exam monitoring, student analytics, automated feedback. Python. 🟡 **There is no `main` branch** — content lives on `master` and on a second branch named `ExamIntellect` (both return 200), so a clone or submodule pin that assumes `main` will fail. 🔵 Measured, because `p915`'s grant ladder resolved it on the `ExamIntellect` branch and the default-branch assumption would have been wrong either way | Global |
| **gradescope-mcp** | https://github.com/Yuanpeng-Li/gradescope-mcp | **MIT** (`main/LICENSE`, 1,068 B, `sha256₁₂ 29d0f3f4463a`) | 8 | 2026-11-12 | 🟢 **The first Gradescope bridge in this base.** MCP server letting an agent **grade against a rubric**, review regrade requests and manage assignments. Python. 🟢 **Every write is previewed before it is applied** — the human-in-the-loop control Oklahoma SB 1734 and `T1`'s grading statutes require, shipped as a default rather than written into a policy document. `P35` is built on it | North America — Gradescope's core market |
| **Chinese-Teaching-AI-Agent** | https://github.com/forgemorrow/Chinese-Teaching-AI-Agent | **MIT** (`main/LICENSE`, 1,068 B, `sha256₁₂ 2e7ffdde3eb5`) | 8 | 2026-11-14 | Lesson-prep assistant for **K-12 Chinese-language teachers**, built on Streamlit with the MiMo/Anthropic SDK. Python. 🔵 Teacher-facing rather than learner-facing, and in-language — the shape `T29` found the vernacular supply tier to be missing | APAC — China |

🔴 **Three addresses were refused this pass and the refusals are recorded, not discarded.**
`narender-rk10/MyProctor.ai-…-PROCTORING-SYSYTEM` (**237 ★** — the pass's highest-starred find)
carries **no licence payload** on 16 filenames × 3 branches; `bahfahh/engram-quest` (33 ★) ships a
**bespoke `Engram Quest Plugin License Version 1.1, November 2026`** (2,701 B), which is not an OSI
grant; and `vosslab/vosslab-skills` (6 ★) is **unverifiable** — `search/repositories` reports it as
MIT while every licence filename returns `404` and the per-repository endpoint returns `403` under
this session's scoping. 🔵 The third is the one with a method consequence: **a search-reported
licence is not an independent second channel.** Full audit in `agents/trending.md` `915-F7`.

## Maths tutoring with retrieval — added `p917`

One row, and the ratio behind it is the finding. **28 discovery legs this pass produced exactly one
new education-specific agent.** The other eleven promotions are credential *infrastructure*
(`repos/trending.md` `917-R1`). New supply in this field is arriving as infrastructure, not as
agents, and this file should say so rather than pad.

| Agent | Repo | Licence (byte-read) | Stars | Last push | Origin | What it does |
|---|---|---|---|---|---|---|
| **llm-math-education** | https://github.com/DigitalHarborFoundation/llm-math-education | **MIT** (`main/LICENSE`, 1,073 B) | 47 | 2026-11-14 | **North America** — `digitalharbor.org` in `pyproject.toml` | Retrieval-augmented generation for **middle-school mathematics**: question answering and *hint* generation, with the retrieval corpus separated from the generator so a district can swap in its own curriculum |

🔵 **Why the hint path matters more than the answer path.** This base's grading and tutoring tiers
are full of systems that produce an answer; `llm-math-education` is built to produce a *hint*, which
is the output an intelligent-tutoring deployment actually needs and the one `CAHLR/OATutor`'s
scaffolded-hint design already assumes. It composes with OATutor's BKT mastery estimates without
either project knowing about the other — see `compose/patterns.md`.

🟡 **Placed on the manifest layer, not the README.** Its README carries no country signal at all.
The placement comes from an institutional e-mail domain in `pyproject.toml`, via the new
`ingest/p917-affiliation-manifest.sh`. That instrument's first cut was wrong in two ways and both
are recorded at `917-F6`: a consumer mail host (`gmail.com`, `posteo.me`) is not an affiliation, and
an npm version string (`pkg@1.0.1.patch`) is not an e-mail address.

## APAC vernacular education agents — added `p918`, discharging `917-G3`

🔴 **Tier verdict: `PRESENT — NOT DELIVERABLE`** under the threshold published in
`repos/trending.md` `918-R1` (≥ 50 ★ · a byte-read grant that is not `NONE` · pushed within
180 days). The estate is **157 repositories this base had never seen**, found by querying in
Mandarin, Japanese, Korean and Vietnamese rather than English — and its best permissive member is
**36 ★ and 383 days idle**. Every row below is real, and **none is adoptable as a dependency.**

🔵 **Read this table for the requirement, not for the code.** It is the first direct evidence in
this KB of what APAC teachers and institutions are actually building, in their own idiom — including
an **admissions advisor**, the category `README.md` names as the largest build-vs-adopt gap in the
industry and for which this base has found no open agent anywhere in the world.

| Agent | Repo | Licence (byte-read `p918`) | ★ | Last push | What it does | Origin |
|---|---|---|---|---|---|---|
| **AI-Course-Generator** | https://github.com/GitHubDaily/AI-Course-Generator | **MIT** (`main/LICENSE`, 1,068 B, `sha256₁₂ 5297e38c125c`) | 36 | 2025-11-01 | Teacher-facing course-outline and teaching-content generation, built on the **iFlytek Xingchen** agent platform. 🟡 **The highest-starred permissive, byte-read education agent in the entire APAC vernacular estate — and 383 days idle** | APAC (China) |
| **AI-LaBuddy** | https://github.com/kenoharada/AI-LaBuddy | **MIT** (1,067 B, `sha256₁₂ 807c3b4466ec`) | 22 | 2023-07-02 | Automates and streamlines research-laboratory tasks with LLMs and deep learning. 🔴 Three years idle — the *higher-education research lab* use case, which no other row in this file addresses | APAC (Japan) |
| **Dawn** | https://github.com/jetyu/Dawn | **Apache-2.0** (11,340 B, `sha256₁₂ bef48216cd56`) | 14 | 2025-07-20 | Spring Boot + Vue.js teaching platform with AI-assisted instruction built in. 🔵 The only **Apache-2.0** row in this tier — a patent grant, where the rest are MIT | APAC (China) |
| **AI-EduForge** | https://github.com/hapince-code/AI-EduForge | **MIT** (1,072 B, `sha256₁₂ 0a83fabb2ba6`) | 6 | 2026-05-11 | K-12 teacher resource generation: lesson PPTs, React interactive courseware, PDF test papers, textbook-aligned material. 🔵 **Multi-artefact output from one brief** — closer to the teacher's actual workflow than any single-artefact generator in this file | APAC (China) |
| **heuristic-learning-system** | https://github.com/SNOOPY-alt/heuristic-learning-system | **MIT** (1,067 B, `sha256₁₂ f0012497d3e1`) | 6 | 2025-05-04 | Heuristic guided-tutoring system built on the **Dify** platform. 🔵 Evidence that the vernacular tier builds on a *platform* rather than raw model calls — and 🔴 Dify is not OSI-permissive, so the harness is not inheritable with the agent | APAC (China) |
| **ai-admissions-platform** | https://github.com/cxkzai/ai-admissions-platform | **MIT** (1,065 B, `sha256₁₂ 811e88db2038`) | 5 | 2026-07-02 | Multi-role **AI admissions-advisor** platform for small and medium training institutions, v1 focused on K-12 coding education. 🔵 **The admissions gap, addressed — in Chinese, at 5 ★.** Read it as a requirements document for the studio IP `README.md` argues is the most defensible in the industry | APAC (China) |
| **course-tutor** | https://github.com/uczltw6/course-tutor | **MIT** (1,082 B, `sha256₁₂ f4f4a2cdaa54`) | 5 | 2026-04-23 | Course teaching-assistant workbench that **distils a named teacher's instructional style**, with local pre-processing to cut token spend. 🔵 Two ideas this file has not recorded elsewhere: style transfer from a specific instructor, and cost as a design constraint | APAC (China) |
| **MathMind** | https://github.com/MathMindCanvas/MathMind | **MIT** (1,071 B, `sha256₁₂ 0773606d562e`) | 5 | 2026-02-26 | Maths teaching aid combining a drawing canvas, geometric computation and AI assistance | APAC (China) |
| **Montessori-Agentic-AI-Tutor** | https://github.com/mousam100/Montessori-Agentic-AI-Tutor | **MIT** (1,064 B, `sha256₁₂ a1adc7ed2fc0`) | 2 | 2026-05-20 | **Safeguarding-aware** agentic tutor for Montessori-inspired personalised education, pairing learner-level adaptation with a teacher view. 🔵 The only row in this file that treats **safeguarding as an architectural concern** rather than a policy note | APAC (India) |

🔴 **Refused from this tier — the two most-starred repositories the legs returned.**
`liyupi/ai-code-helper` (**769 ★**) and `ophiraShen/EasyDS` (**43 ★**) both return
`NO-LICENCE-FILE-FOUND` across 25 candidate filenames on 3 branches. They are the top of the
measured estate and they are **ungranted**, which is `T34` landing again: in the vernacular tier,
popularity and licence hygiene move in opposite directions. `ai-code-helper` is additionally a
*programming-career* project, not an education one — a reminder that a vernacular leg buys recall
at the cost of precision.

🔵 **Languages that returned nothing.** `pendidikan AI agen belajar` (Bahasa Indonesia) → **0** and
`การศึกษา AI` (Thai) → **0**; `शिक्षा AI` (Hindi) and `教育 AI エージェント` (Japanese) → **3** each.
These are **declared nil results, not unsearched regions** — Indonesia and Thailand have no
vernacular open education-agent supply reachable on this channel at all, against an APAC demand
picture (~86% South-East Asian teacher use) that `intel/market.md` records as large. Japanese supply
is found by `学習 支援 AI` (**60**) and not by the loanword shape, which is `T45` reproducing inside
a single language.

## Indonesia and Thailand — `918-G7` discharged, added `p919`

🔴 **`p918` recorded ZERO supply for both countries. For Indonesia that was a property of the query,
not of the world.** Re-asked on the **national curriculum programme** (`Kurikulum Merdeka`) and the
**teacher-facing artefact** (`modul ajar`, `guru`) instead of on `AI tutor Indonesia`, the channel
returned **10 repositories, none previously seen by this base**. Both channels on every row;
[record](../evidence/apac-id-th-supply.2026-11-19-p919.tsv).

🔴 **0 of 10 pass `918-R1`** (≥ 50 ★ · byte-read grant ≠ `NONE` · pushed within 180 days). The tier is
**`PRESENT — NOT DELIVERABLE` at the agent layer** — Indonesia is the fourth consecutive vernacular
tier to answer that way.

| Agent | Repo | Licence | ★ | Last push | What it does | Origin |
|---|---|---|---|---|---|---|
| GURU / Arjuna Quiz Engine | https://github.com/anandpatikat/guru-latihan-dinamis | 🟢 **MIT — at the README layer. CORRECTED `p937`, was recorded as "none".** No licence file (re-probed `p937`: 6 names on `HEAD`, all `404` — that part of the earlier reading is confirmed), **but `README.md:166–171` states: *"This project is released under the MIT License. You are free to use, modify, and distribute it for any purpose—commercial or non-commercial—provided the original copyright notice is included."*** This base established the README as a valid grant layer in `p917` (`h5p-editor-php-library`, `moodle-mod_readaloud`); the rule simply was not applied here. 🔵 Weaker than a reproduced licence text (`905-G1`), but an explicit maintainer grant that names commercial use | 115 | 2026-11-19 | Generates printable curriculum-aligned assessments for Indonesian teachers. The most-starred Indonesian education agent this base has found — **and it is usable after all** | Indonesia (community publishing; roadmap through 2026–27 is the author's target, not delivered scope) |
| Kurikulum-AI | https://github.com/JMLcommunity/Kurikulum-AI | 🟢 MIT (1,081 B, `sha256₁₂ 879619fd1e3d`, byte-read `p919`) | 46 | 🔴 **2020-06-14** | An AI curriculum in Bahasa Indonesia — teaching *material*, not an agent. Idle 6.4 years | Indonesia |
| modul-ajar-generator | https://github.com/NgodingCik/modul-ajar-generator | 🔴 **CC BY-NC 4.0** (17,688 B, `sha256₁₂ 2b275bb77aa6`, byte-read `p919`) — **noncommercial, and a *content* licence applied to a web application** | 2 | 2026-05-17 | Lesson-module (RPP) generator for PAUD/TK teachers. 🔵 This is what a **true** noncommercial positive looks like — the term is in the licence's name; see `919-F3` | Indonesia |
| kurikulum-merdeka-asesmen-skills | https://github.com/y4zh/kurikulum-merdeka-asesmen-skills | 🟢 MIT (1,065 B, `sha256₁₂ 1e41d9c6af01`, byte-read `p919`) | 0 | 2026-11-17 | Agent **skills** for lesson modules, assessment writing and exam conversion, split by school level. 🔵 The best permissive grant in the Indonesian tier, and the one asset here worth reading — it is already packaged in the shape this file names in *"the tutor as an agent skill"* | Indonesia |
| ebook-generator | https://github.com/dikkayulianto/ebook-generator | 🟢 MIT (1,070 B, `sha256₁₂ ceb34bc8f5b0`, byte-read `p919`) | 0 | 2026-11-19 | Generates ebooks from source material | Indonesia |

🔴 **Five further Indonesian repositories were measured and are not given rows: they are 0 ★ *and*
carry no licence file at all** — `ianbandanesse24-ai/Project-Guru-Digital-2026`,
`eldorray/modulajar-ai`, `odifunan4-ux/Guruku-ID`, `msjasukses/kurikulum`,
`adrianatiwi06-collab/edtech-kurikulum-merdeka`. 🟡 **`eldorray/modulajar-ai`'s README states MIT and
there is no `LICENSE` file on any probed path** — the claim is unbacked and the repository is
ungranted in fact. A README is not a grant.

### Thailand — the nil reproduces at the agent layer and collapses one layer down

🔴 **No open-source Thai education agent exists on this channel**, after the same reshaped method
(`ONET`, `TCAS`, `ระบบการศึกษา`). That nil is **informed**, not silent. 🟢 **The language substrate
underneath it is deliverable**, which is a different and more useful answer:

| Asset | Repo | Licence | ★ | Last push | Layer | `918-R1` |
|---|---|---|---|---|---|---|
| PyThaiNLP | https://github.com/PyThaiNLP/pythainlp | 🟢 Apache-2.0 (11,357 B, `sha256₁₂ b40930bbcf80`, byte-read `p919`) | 1,175 | 2026-11-13 | substrate | 🟢 **PASS** |
| thai2transformers | https://github.com/vistec-AI/thai2transformers | 🟢 Apache-2.0 (11,357 B, `sha256₁₂ 58d1e17ffe51`, byte-read `p919`) | 125 | 🔴 2023-11-06 | models | ❌ recency |
| OpenThaiGPT | https://github.com/OpenThaiGPT/openthaigpt | 🟢 Apache-2.0 (595 B, `sha256₁₂ b2a8a8f529b3`, byte-read `p919`) — 🔴 the search channel reports `NOASSERTION` for this repo; the two channels disagree and the bytes win | 121 | 🔴 2023-05-26 | models | ❌ recency |

🔵 **Why the substrate matters more here than elsewhere: Thai is written without spaces between
words.** A tutor that marks free-text Thai answers cannot tokenise them with whitespace, so a
segmenter is not an optimisation, it is a precondition. `PyThaiNLP` is the maintained permissive one.

🔵 **The rule this produced.** `918-R1` is applied **per layer**, not per region, and the layer is
published with the verdict — otherwise *"tier empty"* is ambiguous between *nothing here* and
*nothing to fork, and a maintained stack to build on*. See `repos/trending.md` `919-R1`.

## Mexico — measured for the first time in `p920`, discharging `919-G6`

`919-G6` recorded that **Mexico had never been measured**: two consecutive North America legs
returned no Mexican source, and this base's "North America" was the United States plus one Canadian
employment-law reference. Four Spanish-language legs were run in the `917-F1`/`919-F5` shape —
the **national curriculum programme** and the **teacher-facing artefact**, not topic words:
`Nueva Escuela Mexicana`, `planeación didáctica`, `CONALEP`, `telesecundaria`
([record](../evidence/mx-supply.2026-11-19-p920.tsv)).

| Measure | Value |
|---|---|
| Distinct repositories returned | **74** |
| 🟢 Previously unseen by this base | **74 — all of them** |
| 🔴 **Largest repository in the entire Mexican supply** | **2 ★** |
| Carrying any licence on the search channel | **4 of 74** |
| 🔴 Passing `918-R1` (≥ 50 ★ · grant ≠ `NONE` · pushed within 180 days) | **0** |

Eight were byte-read for their grant: `arenasarmando1510-creator/LUMO_Engine` (MIT, 1,082 B),
`Eltruko/planeatron` (MIT, 1,078 B), `azcayel-glitch/Simulador-docentes-IA-NEM` (MIT, 1,071 B) and
`Staryuc2209/Propuestas-Formativas` (**CC0-1.0**, 7,048 B — a *content* dedication on pedagogical
material, which is the honest licence for what it is); the other four —
`serviciosinformaticos132-dot/planeanem-ia`, `lalotg/nemapp`, `ybridondanger/aulyx.mx`,
`adrianavilananez-code/gestor-docente` — carry **no licence file on any probed path**.

🔴 **Mexico is the fifth consecutive vernacular tier to come back `PRESENT — NOT DELIVERABLE`, and
it is the most extreme one measured.** Indonesia's leader was 115 ★ (`919-F5`); the Mandarin,
Japanese, Korean and Vietnamese tiers topped out at 36 ★ (`918-F2`); **Mexico's is 2 ★.** The demand
signal is unmistakable and entirely uncommercialised: these are working teachers publishing
*planeación didáctica* generators aligned to the Nueva Escuela Mexicana for their own classrooms,
several of them pushed within the last month.

🔵 **What this means for a Mexican engagement, and how it differs from Thailand.** `919-R1` says to
grade the agent layer and the substrate layer separately. For Thai and Japanese that split is
load-bearing because the language itself needs a tokeniser nobody else ships. **Spanish does not**:
the substrate layer for a Mexican engagement is the global one this base already holds, so unlike
Thailand there is no second shelf to fall back to and no second shelf that is needed. **Build the
agent; adopt the Nueva Escuela Mexicana vocabulary** — the *campos formativos* and *ejes
articuladores* that every one of these 74 repositories encodes by hand, and which is the part a
foreign-built tutor gets wrong.

## The topic-qualified channel — 19 permissive agents and platforms, added `p925`

🟢 **Why this section exists.** Forty-four passes of mandated English *prose* legs
(`top open source AI agents education 2026 github MIT` and its three siblings) have returned nothing
unheld. `p925` kept those legs *and* spent the same budget on GitHub's **topic** index. The prose
legs returned **0** unheld repositories; the topic legs returned **97**. The nil was the instrument.

**Method, and its limits.** Candidates came from `gh api search/repositories` with `sort=stars`;
every row below then had its `LICENSE`/`LICENSE.md`/`COPYING` fetched from
`raw.githubusercontent.com` and the **grant text read**, with byte size and `sha256₁₂` recorded.
`api.github.com/repos/` is session-scoped and returns *"GitHub access to this repository is not
enabled for this session"* for every third-party repo — **it is not an existence channel here**; the
two channels that work remain `search/repositories` and `raw`. Stars are as at **2026-11-19**.

🔴 **Region is the weak column, and it is weak for a measured reason — see `925-F7`.** Ten of these
repositories had `package.json` / `composer.json` / `pyproject.toml` probed for an `author`,
`homepage` or organisation field: **zero carried one that places the project**, and no README carried
a locale signal either. Only two hard signals exist — the **language of the repository description**
and a **recognisable institution inside the org name**. That hard-places **6 of 19**, weakly places
**2**, and leaves **11 unplaced**. Unplaced is written as unplaced below, not guessed.

### 🟢 Agent tier — built to teach, tutor, assess or simulate

| Agent | Repo | Licence (byte-read) | ★ | Last push | What it does | Origin |
|---|---|---|---|---|---|---|
| **StudentSim** | https://github.com/microsoft/StudentSim | MIT (1,074 B, `7df20dcdf919`) | 83 | 2026-11-19 | 🟢 **A research framework that builds *per-student simulators*** — a stand-in learner carrying a specific student's skill level and characteristic weaknesses, so a tutoring method can be tried against it before a human is involved. Its own README names the two properties it is graded on: **behavioural fidelity** (a simulator that answers better than the student has none of the gaps the tutoring targets) and **guidance responsiveness** (if it does not change its answer after tutoring the way that student did, it cannot tell you whether the guidance helped). 🔵 **This is the first artefact on this base that addresses evaluation of a tutor rather than delivery of one** — the gap `intel/trends.md` has recorded since the OECD "durable learning gains" line. | Global — `microsoft` org; project site bilingual EN/中文 |
| **Lynote Learning Path** | https://github.com/lynote-ai/ai-tutor | MIT (1,063 B, `7a1aecaf14eb`) | 124 | 2026-11-16 | Self-hosted tutor that turns notes, slides, PDFs and links into a chapter learning path plus quizzes. 🟢 **Its stated constraint is the interesting part: "it only teaches a sentence it can quote"** — extractive grounding as a product rule, not a prompt. Bring-your-own model key; Docker Compose. | APAC *(weak — ships a `README.zh-CN`; no manifest signal)* |
| **Mathua** | https://github.com/chuma-beep/mathua | MIT (1,074 B, `6bd7c2a354d5`) | 430 | 2026-11-18 | Adaptive maths engine: **3,015 concepts**, generated problems, **mastery gating** and **FSRS spaced review**, Go + Next.js, self-hostable. 🟢 The mastery-gate-plus-FSRS combination is the same architecture as `HKUDS/DeepTutor`'s learning paths, at a size a studio can actually read end to end. | EMEA *(weak — sponsor link is `selar.com`, a Nigerian payments host; a badge, not a manifest)* |
| **studyai** | https://github.com/zuhairhalawa/studyai | MIT (1,069 B, `24ef01c8186a`) | 239 | 2026-10-24 | **Local-first** study platform for university lectures: PowerPoint ingest, spaced repetition, exam generation, with the AI tutor **optional** and on a free-tier model. 🔵 The optionality is the design note worth keeping — the platform is useful with the model switched off. | 🔵 unplaced |
| **MindTrain** | https://github.com/shigella520/MindTrain | MIT (1,067 B, `8078815070f9`) | 129 | 2026-10-15 | Java knowledge-training platform with **pluggable schedulers**, agent-skill integration and optional **Anki/FSRS** backends. 🔵 A scheduler-pluggable trainer is the shape `compose/patterns.md` has been hand-wiring; this one ships the seam. | 🔵 unplaced |
| **DeepTutor-AILearning** | https://github.com/3yangyang9/DeepTutor-AILearning | Apache-2.0 (11,408 B, `cd2f54e1e506`) | 331 | 2026-10-09 | 🟢 **Multi-tenant learning platform for offline training institutions** — platform operator manages institutions, models and billing policy; institutions manage campuses; campuses manage teachers and students; students work through textbook assessment, gap remediation and knowledge-point study. 🔵 **The billing-and-tenancy layer is what this base has never had**: every other tutor here is single-tenant. 🔴 The name is *not* a fork of `HKUDS/DeepTutor` — different owner, different grant, different architecture. | APAC — repository description is in Chinese |
| **AI-Marker-Suite** | https://github.com/five-plus-one/AI-Marker-Suite | 🔴 **GPL-3.0** (35,154 B, `1ab858f515df`) | 192 | 2026-11-19 | Browser-based marking assistant for teachers: recognises **handwritten** answer sheets, scores against a rubric, supports trial marking, per-sub-question scoring, **double-marking arbitration** and export of marking history. 🔴 **Copyleft — `DELIVERABLE — COPYLEFT` only.** The double-marking-arbitration workflow is the part worth reading even if the grant rules out shipping it. | APAC — repository description is in Chinese |
| **kaogong-shuati** | https://github.com/ERRRC/kaogong-shuati | MIT (1,062 B, `449d0e5f8c86`) | 257 | 2026-09-24 | Civil-service exam practice app (国考 / 省考 / 事业单位): 行测 and 申论 question banks, wrong-answer book, AI explanations. 🔵 Joins the national-examination tier as its **second** permissive Mandarin member. | APAC — repository description is in Chinese |
| **AI-Powered-Video-Tutorial-Generator** | https://github.com/AkshitIreddy/AI-Powered-Video-Tutorial-Generator | MIT (1,070 B, `deffdff30dfd`) | 322 | 2026-09-21 | Generates and edits illustrated video lessons with expressive presenters, distinct voices and a native timeline; Windows desktop, **local models or cloud providers**. 🔵 The only video-generation artefact on this shelf with a permissive grant and a local-model path. | 🔵 unplaced |
| **Zoonk** | https://github.com/zoonk/zoonk | MIT (1,062 B, `800377a15e7c`) | 157 | 2026-11-19 | Turns a goal stated in the learner's own words into a **dated daily plan** — lessons, practice and reviews laid out to a target date. 🔵 Goal-to-schedule is a different primitive from material-to-path (`Lynote`) and from mastery-gating (`Mathua`); all three are MIT and compose. | 🔵 unplaced |
| **Feedbacksystem** | https://github.com/thm-mni-ii/feedbacksystem | Apache-2.0 (10,785 B, `65125d9e480b`) | 24 | 2026-11-19 | Personalised automated feedback for students, with a **published Helm chart on Artifact Hub** and CI/coverage in the open. 🟢 **Lowest star count on this shelf and the most deployable thing on it** — an institution-run system with a packaged install path, which is the gap `verticals/solutions.md` names under "what you inherit when you deploy one of these". | EMEA — org `thm-mni-ii` = TH Mittelhessen, Fachbereich MNI (Germany) |

### 🔴 Refused this pass — high-star education repositories that are not deliverable

Recorded because each one passes a star filter, a trending list and a topic query, and fails only on
the grant text. Every one was byte-read; none is shelved.

| Repo | ★ | Search channel says | Byte-read grant says | Why refused |
|---|---|---|---|---|
| https://github.com/CaviraOSS/PageLM | 2,071 | `NOASSERTION` | **"PageLM Community License"** (8,563 B, `c834209c5f33`) | Grants use for "personal, educational, or non-commercial research purposes" only, and defines **Commercial Use** as any use "in connection with any business, revenue-generating activity, or commercial purpose". 🔴 **A client engagement is Commercial Use.** |
| https://github.com/chadyi/StudyOnTV | 1,779 | `NOASSERTION` | **"Source Available License — Personal Use Only"** (1,043 B, `67ae8445017e`) | Personal, non-commercial, household use only; **redistribution in source or binary form to any third party is explicitly prohibited**, as is use of the name or branding. |
| https://github.com/xiaoyang111222/cn-math-taxonomy | 8,798 | `NOASSERTION` | **`CC BY-NC 4.0`** (19,347 B, `41003d4a7474`) | 🔴 A **NonCommercial** term on a curriculum graph of 1,644 knowledge points, 2,403 prerequisite edges and 6,723 aligned items. See `925-F3` — this is the second curriculum asset on this base with a non-software grant, and the first that is noncommercial. |
| https://github.com/Nutlope/llamatutor | 2,054 | `NONE` | *(no grant to read)* | No licence declared. Default copyright; not adoptable. |
| https://github.com/LearnPress/learnpress | 275 | `NONE` | 🔴 **no licence file on 18 probed paths** (3 branches × 6 filenames) | `readme.txt` returns `200` — the WordPress-plugin convention puts the grant in a `License:` header inside that file rather than in a licence file. Recorded with the grant **unresolved by file**; not shelved as permissive. See `925-F5`. |
| https://github.com/learning-commons-org/knowledge-graph | 169 | `NOASSERTION` | 🔵 **split grant** (5,789 B, `d849ffef4f98`) | Code is MIT; **datasets are licensed per dataset** across *Open*, *Open+Gated* and *Gated* tiers, and the licence states that Open+Gated and Gated content are "not covered by CC BY 4.0, CC0, or any other open license referenced here". 🔵 **One licence cell cannot represent this repository**, so it gets none. |

## The topic vocabulary, asked thirty-five more ways — 21 rows, added `p927`

🟢 **Why this section exists, and what it retires.** `p925` opened GitHub's **topic** index and
shelved 19 rows. `p926` re-ran `p925`'s legs, found them near-empty, asked thirteen words `p925`
never used and returned **601 unheld** repositories — then wrote `926-R1`: *a discovery channel is
exhausted only against the vocabulary it was asked with.* `p927` asked **35 more words**:
**2,298 unheld repositories**, deduplicated against the **8,432** slugs this base has ever named.
🔴 **Fifteen of the 35 legs reported a `total_count` larger than the 100-row page this base
fetches** — `topic:student-management` **1,651**, `topic:ai-tutor` **986**, `topic:study-tools`
**817** — so **2,298 is a floor and not a measurement.** Full yields:
`evidence/topic-vocabulary-yield.2026-11-19-p927.tsv`.

**Method.** `gh api search/repositories` for discovery; every row below then had its licence file
fetched from `raw.githubusercontent.com` across **14 probed paths** and the **grant text read**,
with byte size and `sha256₁₂` recorded. **36 probed, 36 resolved, 0 404s**
(`evidence/grant-byte-read.2026-11-19-p927.tsv`). Stars as at **2026-11-19**.

🟡 **Read the star column before you read anything else in this section.** Most of these rows are
0–10 ★ and weeks old. They are shelved because of **what they demonstrate**, not because they are
dependencies: three of them are the first compliant proctoring designs this base has seen, four
correct a regional claim this base published as fact, and one is the most permissive grant it has
ever recorded. **Treat them as reference designs and build-vs-buy evidence, not as a supply chain.**

### 🟢 `927-F4` Proctoring, local-first — the category this base called unadoptable

This base records proctoring as *"an **unadoptable** category — six open tools, the largest at 16 ★
and dormant since 2025, against an EU prohibition on emotion inference in force since 2 February
2025."* `topic:proctoring` returned **176 repositories and had never been asked.** 🔵 **The
prohibition is on emotion inference, not on video.** A browser-integrity signal that never infers
affect, and a vision pipeline whose frames never leave the candidate's machine, sit outside both
that prohibition and the privacy objection that made Canadian higher education refuse this tooling.

| Agent | Repo | Licence (byte-read) | ★ | Last push | What it does | Origin |
|---|---|---|---|---|---|---|
| **Local-Exam-Proctoring-Engine** | https://github.com/SHUBHJAIN139/Local-Exam-Proctoring-Engine | **MIT** (1,067 B, `91a47a93bbca`) | 0 | 2026-10-12 | 🟢 **Private, local-first, in-browser** exam proctoring: WebAssembly MediaPipe and TF.js vision running on the candidate's own machine. **No video leaves the device**, which removes the transfer that the privacy objection and most of the DPIA burden attach to. | 🔵 unplaced |
| **tinyproctorjs** | https://github.com/tanzir71/tinyproctorjs | **MIT** (1,085 B, `cc1b9d2387e8`) | 0 | 2026-11-17 | Integratable JS agent plus session dashboard for real-time **browser-integrity** monitoring — focus loss, tab switching, session state. 🟢 **It infers no affect at all**, which is the cleanest position relative to the EU prohibition of anything in this category. | 🔵 unplaced |
| **Examshield-AI** | https://github.com/Aryansh909/Examshield-AI | **MIT** (1,070 B, `75107b398587`) | 1 | 2026-08-01 | Real-time computer-vision proctoring: YOLOv8 object detection plus MediaPipe 468-point facial landmarks. 🟡 **The most capable and the most exposed of the three** — 468-point landmark tracking is the input affect inference is built from, so the compliance argument depends entirely on what is computed from it and where. Read it as the capability ceiling, and `tinyproctorjs` as the compliant floor. | 🔵 unplaced |

🔵 **What this changes for an engagement.** Proctoring moves from *"do not propose this"* to **a
build line with three reference designs and a stated compliance boundary**. It remains an EU
Annex III high-risk category; the architecture changes the privacy and emotion-inference exposure,
not the risk classification. `compose/patterns.md` **P55**.

### 🔴 `927-F5` LATAM — four permissive rows, and a correction to `926-G2`

`926-G2` measured eleven Spanish- and Portuguese-language rows in its backlog and found **none**
permissively licensed, and recommended *licensing and productising LATAM supply* on that basis. A
second vocabulary returns MIT rows with the grants byte-read. 🔵 **The finding was true of eleven
rows from one leg list and was published as a fact about a region** — the same failure `926-R1`
names, one level up. 🟢 **The corrected claim is sharper:** LATAM permissive supply exists and sits
in **institutional** software, not in general-purpose tutors, where `p904` already measured a 6 ★
ceiling. `p904`'s advice stands and its evidence is now stronger: **bring the tutor, adopt the
institutional spine.**

| Agent | Repo | Licence (byte-read) | ★ | Last push | What it does | Origin |
|---|---|---|---|---|---|---|
| **detector-ia** | https://github.com/alberto2005-coder/detector-ia | **MIT** (1,079 B, `d7766590a996`) | 2 | 2026-11-19 | Spanish-language detector for **AI-generated text *and* copying between submissions**, across Jupyter, PDF, DOCX, MD and TXT. 🔵 The cross-submission axis is the one most AI-detection tools omit, and it is the one an academic-integrity office actually asks for. | LATAM 🇪🇸 *(description in Spanish)* |
| **Learn-Quest** | https://github.com/DerickxP/Learn-Quest-Serious-Game | **MIT** (1,071 B, `da1aeec572db`) | 1 | 2026-10-22 | Unity/C# 2D educational game **for children with Down syndrome**, with OpenAI and speech recognition. 🟢 First accessibility-first row in this table, and the first serious game. | LATAM 🇧🇷 *(description in Portuguese)* |
| **KodlandFaster** | https://github.com/Gehiner/KodlandFaster | **MIT** (1,064 B, `61c63d0a04e1`) | 1 | 2026-10-06 | Chrome extension plus Python tooling that automates **tutor back-office** work. 🔵 The only row here aimed at the *operator* of tutoring rather than the learner. | LATAM 🇪🇸 *(description in Spanish)* |
| **harpia** | https://github.com/uemanet/harpia | **MIT** (1,063 B, `afa9cfe1dcb6`) | 28 | 2026-11-15 | 🟢 **The academic system of Universidade Estadual do Maranhão**, a Brazilian **state** university — open since 2017-12-21, still pushed. Full row in `verticals/solutions.md`; listed here because it is the evidence that carries `927-F5`. | LATAM 🇧🇷 |

### 🟢 Agent tier — the rest of the shelf

| Agent | Repo | Licence (byte-read) | ★ | Last push | What it does | Origin |
|---|---|---|---|---|---|---|
| **Smart-Quiz-Tutor** | https://github.com/xxinjie21/Smart-Quiz-Tutor | 🟢 **0BSD** (664 B, `2cb3ff984068`) | 10 | 2026-09-22 | AI quiz generation, **SM-2 spaced repetition**, wrong-answer tracking. 🟢 **First `0BSD` row in this base.** Zero-Clause BSD is public-domain-equivalent — **no attribution requirement at all**, the most permissive grant recorded here and the one class where `924-F1`'s *"grade on the clause"* warning cannot bite, because there are no clauses. | 🔵 unplaced |
| **geogebra-mcp** | https://github.com/haison8x/geogebra-mcp | **MIT** (1,065 B, `32508be1d078`) | 1 | 2026-10-20 | **MCP server** that lets an agent draw, check and fix **plane-geometry figures** live in GeoGebra. 🟢 The first row in this base where the agent's tool is a *construction* the learner can see, rather than text — and GeoGebra is already deployed in most EMEA and LATAM maths classrooms. | 🔵 unplaced |
| **mathos-webmcp** | https://github.com/fireheartjerry/mathos-webmcp | **MIT** (1,075 B, `2388ed41fa64`) | 0 | 2026-09-04 | A **shared live maths canvas** where learner and AI tutor edit the same objects, over **WebMCP**. 🔵 Pairs with `geogebra-mcp` as the two halves of a manipulable-maths seam; both MIT. | 🔵 unplaced |
| **self\_regulated\_learning\_copilot** | https://github.com/devissaputra/self_regulated_learning_copilot | **MIT** (1,076 B, `c10726bddc58`) | 2 | 2026-09-26 | **Agency-preserving** copilot for planning, monitoring and strategy adaptation — it coaches the learner's *process* and declines to do the task. 🟢 The design answer to the `little-socrates` problem this base has recorded: a tutor that solves the homework has taught nothing. | APAC 🇮🇩 *(author name and framing)* |
| **learning-methodologies** | https://github.com/siberius/learning-methodologies | **MIT** (1,072 B, `55b44f528c81`) | 4 | 2026-11-14 | Agent skill for **designing** educational apps: connects learning goals to activities, scaffolding and assessment. 🔵 Instructional design as a reusable artefact rather than as consultant knowledge. | 🔵 unplaced |
| **elifba** | https://github.com/nijataliyev7/elifba | **MIT** (1,069 B, `c79aae99a979`) | 2 | 2026-11-19 | Learn to read **Azerbaijani** through letter, syllable, word and sentence games, built for classroom use. 🟢 **First Azerbaijan-origin row in this base**, and the second early-literacy row after `elimu-ai`. | EMEA 🇦🇿 |
| **daskal.ai** | https://github.com/angel-georgiev/daskal.ai | **MIT** (1,071 B, `394e9f40c94d`) | 0 | 2026-11-13 | *Даскал AI* — assistant for the **Bulgarian** teacher: annual plans and lesson preparation in Bulgarian. 🟢 **First Bulgaria-origin row.** Joins the vernacular-teacher-preparation cohort with China and France. | EMEA 🇧🇬 |
| **MathDesk** | https://github.com/orangewk/MathDesk-snapshot | **MIT** (1,065 B, `92511e2244a8`) | 0 | 2026-06-01 | Open-source edition of an AI maths tutoring system **for Japanese high-school students**. 🟢 **First Japan-origin agent row.** `p890` confirmed Japan has no education-specific AI regime; this is the first supply-side evidence from the same market. | APAC 🇯🇵 |
| **exam-deep-seek** | https://github.com/WDMoonMoonBird/exam-deep-seek | **MIT** (1,089 B, `ebd20e036a20`) | 1 | 2026-11-02 | AI judging platform for **computer-science coursework**: automatic objective-question scoring and code-question assessment. | APAC 🇨🇳 *(description in Chinese)* |
| **BestTeach** | https://github.com/deeding2030-boop/bestteach-public | **MIT** (1,159 B, `3fae65c81ef1`) | 0 | 2026-05-26 | 贝特教 — lesson-preparation assistant for **Chinese K-12 teachers**, built on DeepSeek. 🔵 Joins `T11`'s teacher-capacity tier: the binding constraint in every statutory AI-literacy market is teacher time, not technology. | APAC 🇨🇳 |
| **autograder-py** | https://github.com/Apurba94/autograder-py | **MIT** (1,071 B, `2d870f5fb212`) | 0 | 2026-11-04 | Grades Python assignments in **isolated runs with resource limits**, hidden tests and partial marks. 🔵 Complements `nbgrader` and `otter-grader` in `repos/foundations.md` by being the one that assumes **no platform at all**. | 🔵 unplaced |
| **privacy-preserving-educational-telemetry** | https://github.com/CarlosEkRaigoza/privacy-preserving-educational-telemetry | **MIT** (1,117 B, `760d2ca71ae9`) | 0 | 2026-11-04 | Reference implementation of a **modular privacy-preserving telemetry architecture** for education. 🟢 **The only artefact in this base that treats learning analytics as a privacy-engineering problem with a published design** — directly addressable to **California AB 1159**, which bars training models on student data outright. | 🔵 unplaced |
| **openbridge** | https://github.com/JaneKoch/openbridge | **MIT** (1,080 B, `caa5e03bca02`) | 0 | 2026-11-19 | Open-source AI **reading tutor** with adaptive stories. 🟡 Created and pushed the day it was measured; shelved as a dated observation, not a recommendation. | 🔵 unplaced |
| **ReadU** | https://github.com/willfeldman/readu | **MIT** (1,069 B, `8fe5f43417ff`) | 0 | 2026-06-13 | Adaptive AI **reading comprehension** for middle schoolers, personalised by skill and interest. 🔵 With `openbridge` and `elifba`, reading is now the best-covered subject on this shelf after maths. | 🔵 unplaced |
| **faq-assistant** | https://github.com/uloya1234/faq-assistant | 🟡 **MPL-2.0** (16,726 B, `3f3d9e0024b1`) | 4 | 2026-07-30 | Local AI FAQ assistant running **entirely in the browser** via WebGPU and Transformers.js. 🟡 **File-level copyleft**: modifications to MPL files must be published, but it can be combined with proprietary code in a larger work. Usable in a closed deliverable **if the MPL files stay separable** — which is a build-system constraint, not a licence table entry. | 🔵 unplaced |
| **craft-your-textbook** | https://github.com/xx-hub/craft-your-textbook | 🟢 **MIT** (`LICENSE@main`, 1,089 B, `sha256₁₂ f987e7f53e06`) | 41 | 2026-11-16 | **An agent *skill*, not an application: a reusable procedure that walks a non-technical adult through authoring a textbook** — read the source material, fix the design, write one chapter to set the voice, fill the book, then review end to end. 🔵 **Its default output is explicitly a *teaching blueprint written to be read by a Socratic AI tutor*, with a human-readable narrative edition as the alternative.** That is the agent-skill tier from `T32` arriving in **education authoring**, and arriving under **MIT** rather than the Creative Commons grants `T32` was built on — see `928-F4`. Chinese-language documentation. | APAC — China |
| **math-rap-video** | https://github.com/Yari-tuber/math-rap-video | 🟢 **MIT** (`LICENSE@main`, 1,067 B, `sha256₁₂ 3adf69adbec0`) | 21 | 2026-11-12 | **Agent skill that turns one curriculum point into a mnemonic-rap explainer video**: persistent mnemonic on screen, figures animated in step with the lyrics, per-line subtitles. **v2.0 is model-agnostic** — generates audio via an API where one exists (ElevenLabs supported) and otherwise ships the prompts for Suno/Mureka; it separates vocals, force-aligns lyrics to the second, and checks which lines failed to sing. Runs under any file-and-shell agent (Claude Code, Codex, Gemini CLI, opencode, Cursor). 🔵 **Delivery-surface differentiation (`T22`) at its most literal** — the deliverable is a short-form video, not a chat turn. Chinese-language documentation. | APAC — China |
| **PlanYourTV** | https://github.com/heimi51168/planyourtv | 🟢 **MIT** (`LICENSE@main`, 1,110 B, `sha256₁₂ 6f725ade50a7`) | 74 | 2026-11-17 | **Android TV launcher for children built around time budgeting** — scheduled rules, daily allowances, per-app timers, a study mode, and **unlock-by-answering-questions backed by a local question bank with AI question generation**. Ad-free, local-first, built on Aerial; ships an APK. 🔵 **The only row in this table whose delivery surface is the *television*,** and a concrete instance of `T22`: the pedagogy is ordinary, the placement is the product. 🟡 Companion-grade AI — generation assists the question bank rather than tutoring the child. Chinese-language documentation, 32.6 KB README. | APAC — China |


### 🔴 `927-F3` Correction to a published row — `CAHLR/OATutor`'s problem banks are a separate, unlicensed repository

This file publishes **`CAHLR/OATutor`** (MIT, byte-read `1,105 B`, 283 ★, **UC Berkeley CAHLR**) as
an *"Intelligent tutoring system with **open problem banks**"*. **The problem banks are not in that
repository.** They are in **`CAHLR/OATutor-Content`** (9 ★, pushed 2026-11-13), and:

- 🔴 **No licence file on 14 probed paths**, and the search channel reports `NONE` — so the two
  channels **agree**, and no divergence check flags it.
- The grant exists **only as prose in the README**, byte-read this pass: *"All content in this
  repository is made available under the Creative Commons Attribution 4.0 International (CC BY 4.0)
  license. Attribution is given within each json file, indicating the authoring organization and
  license for each hint, scaffold, and problem."*
- So it is **not one grant**. The content is curated from **OpenStax** plus classroom syllabi across
  seven textbooks, and the README says the operative licence is recorded **per record**.

🟡 **The MIT code row stands** — `CAHLR/OATutor-Tooling` is MIT on the same byte-read, and CC BY 4.0
is permissive and attribution-only, so the content **is** usable. What changes is the delivery
obligation: **attribution is per hint, per scaffold and per problem**, which a studio has to build
for rather than record in a licence column. Probe:
`evidence/oatutor-content-licence-probe.2026-11-19-p927.tsv`. Gate: `compose/patterns.md`
**`927-G1`**, which extends `904-G1` from *probe the payload directory* to **probe the payload
repository, and read the README when there is no licence file.**

### 🔵 `927-G2` What the mandated legs returned

**Four prose legs, 0 unheld education repositories — the forty-sixth consecutive nil.** The only
repository they named that could plausibly have been unheld,
`GarethManning/education-agent-skills` (1,016 ★), **is already in this table**, and its grant was
re-byte-read this pass: unchanged at **CC BY-SA 4.0, `1,230 B`**, first line *"Creative Commons
Attribution-ShareAlike 4.0 International"*. The **vertical leg returned the OpenEduCat marketing
site for the fourth consecutive pass** and should not be re-run as written. The four **regional**
legs returned 0 unheld repositories but non-trivial new policy and adoption intel, written into
`intel/market.md`. `evidence/websearch-legs.2026-11-19-p927.tsv`.


## The paginated channel — 18 agent rows, added `p929`

🔵 **Complementary to `p928`'s shelf, not a replacement for it.** `p928` reached the topic channel
by star-band sharding; this pass reached it by paginating best-match ordering, and the two do not
return the same set. Every row below was **unheld after `p928`'s own intake**, its grant
**byte-read** this pass (40 probes, 40 × `200`, zero 404s —
`evidence/grant-byte-read.2026-11-19-p929.tsv`) and its address re-verified
(`evidence/url-verification.2026-11-19-p929.tsv`, 31 of 31).

🟡 **Read the star column against `928`'s finding, not against this table.** `928-F2` measured that
**90.7%** of the usable open education shelf sits at **two stars or fewer**; these rows are 2–23 ★
and that is the normal condition of this market, not a defect of this cohort. They are published
for their **design** and their **grant**, which is what a studio forks. None is an adoption
recommendation.

| Agent | Repo | Licence | ★ | Last push | What it does | Origin |
|---|---|---|---|---|---|---|
| **LectureDigest** | https://github.com/tridpt/LectureDigest | MIT (byte-read `1,063 B`) | 12 | 2026-11-07 | Any YouTube lecture or uploaded audio/video → summaries, quizzes, flashcards and mind maps in one pass. The most complete single-input→many-artefact pipeline in this cohort. | Global |
| **Lectern** | https://github.com/stegra05/Lectern | MIT (byte-read `1,072 B`) | 6 | 2026-11-17 | Lecture PDFs → Anki decks, agentic Gemini generation, **per-card provenance and a visible coverage map**. Tauri desktop app. 🟢 The provenance layer is the point: it is the first row in this base that answers *"which slide did this card come from, and what did you skip"* as a product feature rather than a promise. | EMEA — Germany |
| **faithful-lecture-notes** | https://github.com/Lintao-Lab/faithful-lecture-notes | MIT (byte-read `1,066 B`) | 2 | 2026-10-23 | Lecture notes from transcripts + slides, **engineered against hallucination**: one Architect LLM plans the structure, parallel Assemblers write each section from full source rather than from a summary. 🟢 Reference design for any generation step a client will not accept on trust. | APAC |
| **Tango** | https://github.com/AlphaNerdFx/Tango | MIT (byte-read `1,070 B`) | 7 | 2026-11-01 | YouTube transcript → Anki deck across **24 languages**, with offline dictionaries, pronunciation audio and images on concrete nouns. 🟢 The offline dictionary bundle makes it deployable where `T62`'s connectivity constraint binds. | Global |
| **pdfanki** | https://github.com/shbernal/pdfanki | MIT (byte-read `1,145 B`) | 4 | 2026-11-12 | Anki decks from PDF and EPUB via NLP + LLM. | Global |
| **pdf2md-study** | https://github.com/InHyunseo/pdf2md-study | MIT (byte-read `1,067 B`) | 2 | 2026-10-07 | Papers and lecture slides (PDF) → study-ready Markdown for LLMs, **keeping equations and code as images** and stripping logos and references. 🔵 A pre-processing step the rest of this cohort assumes and none of them ships. | APAC — Korea |
| **meta-capp** | https://github.com/cyyyp100/meta-capp | MIT (byte-read `1,069 B`) | 5 | 2026-11-18 | AI learning companion for educational PDFs, **100% offline** — a local Gemma via Ollama answers in context, quizzes, and builds flashcards. 🟢 `T62` and the student-data rules answered by architecture: nothing leaves the device. | APAC — China |
| **study-assistant** | https://github.com/neuronection/study-assistant | Apache-2.0 (byte-read `10,173 B`) | 4 | 2026-11-19 | Local-first AI study workbench: own PDFs, scans and notes → courses, quizzes and flashcards, desktop or browser, *"your files never leave"*. | Global |
| **Nomi** | https://github.com/Jasonsu22/Nomi | MIT (byte-read `1,065 B`) | 9 | 2026-11-16 | Native macOS app, **on-device** lecture transcription, translation and study. | Global |
| **AnkiBase** | https://github.com/Macro002/AnkiBase | MIT (byte-read `1,065 B`) | 11 | 2026-11-13 | Self-hosted Anki in the browser, on phone and desktop: studies a real Anki collection and plays Quizlet sets in every mode. 🟢 The self-hosting story is what makes the spaced-repetition tier deployable inside an institution rather than on a vendor's cloud. | Global |
| **MathMind** | https://github.com/AsadullahAlMunib/MathMind | Apache-2.0 (byte-read `11,351 B`) | 9 | 2026-05-24 | Gamified AI maths quiz with **offline fallback**, bilingual support, achievements and an Android APK. | APAC — Bangladesh |
| **PDFtoAudio** | https://github.com/Codexia-afk/PDFtoAudio | MIT (byte-read `1,067 B`) | 9 | 2026-08-10 | PDFs, DOCX and eBooks → neural audiobooks, two-host AI podcasts and sentence-synchronised playback. 🟢 **Accessibility, a category this base has carried almost nothing in** and a procurement requirement in every region it covers. | Global |
| **supertutor-skill** | https://github.com/cskwork/supertutor-skill | MIT (byte-read `1,064 B`) | 14 | 2026-10-21 | Feynman technique + Socratic method behind a **deterministic gate** — the learner does not advance until the explanation holds. `T32` agent-skill tier. | APAC — Korea |
| **agent-tutor** | https://github.com/Mohamed-El-Sharqawy/agent-tutor | MIT (byte-read `1,076 B`) | 9 | 2026-08-31 | Agent-agnostic AI tutor skill that writes into an **Obsidian vault**; claims Claude Code, Codex, Cursor, Windsurf and 70+ agents. 🔵 `T22`'s delivery-surface differentiation: the artefact outlives the session because it lands in the learner's own notes. | EMEA — Egypt |
| **literature-guide-read** | https://github.com/Liangzhen-Chen/literature-guide-read | MIT (byte-read `1,091 B`) | 10 | 2026-10-30 | Agent skill: a course PDF or paper → an **offline reading page** with the argument mapped and close/skim/skip marked per paragraph. | APAC — China |
| **syllabus-reader-skill** | https://github.com/JeromeWang6066/syllabus-reader-skill | MIT (byte-read `1,068 B`) | 2 | 2026-06-17 | Parses university syllabi into structured data with **proactive risk flagging** — grade traps, workload collisions, hidden pitfalls. 🟢 This is **advising**, not tutoring, and it is the cheapest advising artefact in this base. | Global |
| **Rexial** | https://github.com/TheCodeHeist-Coder/Rexial | MIT (byte-read `1,076 B`) | 23 | 2026-11-18 | Open-source real-time quiz platform — host a live quiz, share a code, watch the leaderboard move. 🔵 The **permissive** answer to Kahoot, which matters because two of the six tools in `928-F6` exist specifically to defeat Kahoot. | Global |
| **ists** | https://github.com/aimerfeng/ists | MIT (byte-read `1,067 B`) | 6 | 2026-07-18 | Single-user IELTS learning OS: vocabulary, practice, mock exams, analytics and AI coaching. 🔵 High-stakes **language certification**, a segment this base had no permissive row for. | APAC — China |

### 🔴 Measured and deliberately **not** shelved — the auto-solver tier, extended

`928-F5` hand-verified **three** LMS auto-solvers. This pass byte-read **six**, all MIT — adding
`im23b-busere/QuizGPT`, `Shahzaib-XVII/RMU-LMS-Auto-Quiz-Solver`, and the two that change the
argument: **`luvswallow-creator/gptzero-bypass-2026`**, which attacks **GPTZero and Turnitin** by
name, and **`rushilbh27/finish-my-work`**, which covers **Canvas, Moodle, Blackboard and Google
Forms in one tool**. 🔵 Listed here by name only, with no row and no link, so a later pass does not
rediscover them and shelve them by mistake. 🔵 **The operative fact for a client is that switching
LMS is not a mitigation and falling back to detection is not a mitigation.** `929-F2`,
`intel/trends.md` **`T72`**, `compose/patterns.md` **`P57`**.

## What we searched for and did not find

Recording gaps because an unrecorded gap looks exactly like coverage.

- 🔵 **Forty-second consecutive nil at the top of the English-language agent shelf (`p923`).** All
  four mandated global legs ran. Every repository they named — `GarethManning/education-agent-skills`,
  `SirhanMacx/Claw-ED`, `geekjourneyx/interactive-learning`, `TapXWorld/ChinaTextbook`, HKUDS'
  `DeepTutor` — **was already held**, and **39 named facts probed mechanically returned 36 already
  present** ([probe](../evidence/websearch-exhaustion-probe.2026-11-19-p923.tsv)). 🔴 This is a
  *measured* exhaustion of one channel, not of the subject: the same pass's catalogue legs returned
  **15 repositories this base had never held**. 🟢 Operative consequence, and it is `920-G3`'s
  standing instruction: **the discovery budget belongs on the language-supply side**, filed in one
  line here, with the detail in `repos/trending.md`.

- 🔴 **Five language tiers have no curated index at all (new `p923`): Tagalog, Czech, Amharic,
  Kiswahili and Basque.** Discovery returned nothing for any of them, while four of the five have a
  *maintained permissive library* (`calamanCy` MIT, `udpipe` MPL-2.0, `Amharic-Tokenizer` MIT).
  🔵 **A tier can have an adoptable stack and no curated index** — the inverse of the Khmer and
  Hungarian shape, where the ungranted catalogue is the tier's largest member and the library is
  dead. 🟡 Declared limit (`923-G4`): this nil rests on **one** query shape, and `921-F5` is this
  base's own precedent for how much a second leg can move a verdict.

- 🟡 **`923-R1` supersedes `922-R1` as the role predicate for grading a tier, and it is not yet
  applied here.** The five tests — Identity, Class, Domain, Generality, Grant shape — are written
  out in `repos/foundations.md`, each keyed to a real false positive this base produced (a
  **Chinese** catalogue returned by the **Thai** leg at 84,685 ★; a political repository returned by
  a ZH NLP leg; a Korean *spacing tool* returned as a catalogue). 🔴 The agent rows in this file
  were graded before it existed — `923-G5`.

- 🔴 **APAC produced nothing shelvable this pass, and that is stated rather than left as silence.**
  Of `p917`'s **17** promotion candidates, **zero** placed APAC on any channel — not the README, not
  a packaging manifest, not an institutional e-mail domain. The WebSearch leg for the region was
  not empty (EdTech Hub's ~86% teacher-use figure for Southeast Asia, the Philippines' DepEd
  `AGAP.AI` national programme launched January 2026), so the gap is **not** low AI activity: it is
  that the activity is not arriving as permissively-licensed public repositories this base can
  place. `917-G3`.

- 🟢 **The `OpenLiteracy` void CONFIRMED in a shape its original did not use (new `p917`).** This is
  the one of `p890`'s four remaining voids that survived re-measurement: `OpenLiteracy` → **0**,
  `"open literacy"` → **2**, `early literacy screener assessment` → **0**. The two hits are an AR
  Chinese character-recognition app with no grant and a newsroom *source-protection* literacy kit —
  neither is education literacy. 🔵 The other three voids were **refuted** by shape change alone
  (`agents/trending.md` `917-F1`), so a void that holds under a *different* instrument is now the
  only kind this file will publish.

- 🔴 **The five national examination boards `911-G1` named have all registered their GitHub
  namespace and published nothing into it (new `p912`).** `911-G1` prescribed the org channel as
  the cheap next probe — *"enumerate `WAEC`, `JAMB`, `KNEC`, `DEMRE` and `CENEVAL` as GitHub orgs
  before searching by acronym again"*. Run, on two channels, with a negative control:
  **`WAEC`, `KNEC`, `CENEVAL` and `NABTEB` all exist on GitHub and all four hold `0` public
  repositories**; `JAMB` is in the search index and also empty. 🔴 **`DEMRE`, `NECO` and `UNEB`
  resolve to accounts that are not the boards** — `demre` is a personal account holding a Next.js
  template and a movie app, `neco` is a Ruby PBX and ticketing shop whose every repository dates
  from 2009–2010, `UNEB` is a single `0 ★` hackathon repository idle since 2014. 🔵 **"Present and
  silent" is a better fact than "not found"**, and it is the one to take into a board conversation:
  the institution has already claimed its name on the platform, so the ask is publication, not
  onboarding. 🟡 **And the probe cannot be run on the channel this KB uses** — see `912-F1`:
  `search/repositories -f q='user:WAEC'` returns the **same `422` as a nonexistent owner**, so the
  prescribed enumeration needs the profile-page channel to mean anything. Evidence:
  `evidence/p912-board-owner-channel.2026-11-19-p912.tsv`.

- **No open-source *agent* for student information systems or registrarial workflow — but the
  permissive *platform* exists, and this file was wrong to imply otherwise (rewritten p894).**
  The agent half holds: a dedicated leg found only course-capstone prototypes
  (https://github.com/aabbiisshhaa/student-support-agent, **2 ★**, **no licence**, Makerere
  University, Uganda; https://github.com/vaibhav9895-lang/student-support-agent-assignment,
  0 ★, no licence; https://github.com/leechenwei/Ai-Agent-Timetable, 0 ★, no licence, idle
  since 2025-02-24). The platform half does not: **https://github.com/UniTime/unitime is
  Apache-2.0, 360 ★ and was pushed 2026-11-17** — Apereo's university course and exam
  timetabling and student scheduling system, designed to interface with an existing SIS or run
  standalone. It was verified and licence-hash-checked by an earlier pass, then dropped from
  `verticals/solutions.md` in the 2026-11-18 rewrite; it is restored there and in
  `repos/foundations.md` in this pass. **Caveat on the component licence:** its solver,
  https://github.com/UniTime/cpsolver, is **LGPL-3.0**, so a static link pulls the weaker grant
  into scope. This remains the clearest build-vs-adopt gap in the industry and the most
  defensible studio IP — **what you build is an agent tier over UniTime, not a platform.** See
  `compose/patterns.md` **P12**.
- **Special education and accessibility accommodation: a populated category with a 1 ★ ceiling
  (rewritten p894 — the previous "no dominant open agent" phrasing understated what is there and
  overstated what it is worth).** Measured today:
  https://github.com/robotros/California-IEP-AI-project-kit (MIT, **1 ★**, 2026-10-27),
  https://github.com/SudhanvaJ-bit/project-samarth (**no licence** at any candidate path, 1 ★,
  2026-11-15, 14-section IEP drafting baselined on India's RPwD Act 2016),
  https://github.com/dougdevitre/access-to-education (MIT, 0 ★, 2026-10-24) and
  https://github.com/AaronGrace978/EduHelp (**AGPL-3.0**, 0 ★, 2026-10-14). **Ceiling 1 ★; half
  the cohort unlicensed or AGPL.** None is a dependency and none earns a row above. The durable
  asset is one design rule, taken from `project-samarth` and already generalised into
  `compose/patterns.md` `P496-1`: **merge the statutory accommodation baseline into agent state
  so the model can add but cannot remove a required accommodation.** The build-vs-adopt answer
  here is *build*, from that rule. `virtualryder/edu-ai-agents` remains the only entry in the
  table above that names IDEA/504 and ADA Title II as design goals, and its deterministic WCAG
  pre-flight is the accessibility counterpart to the same idea.

- **Automated grading has zero open-source traction, and it is the one use case every
  jurisdiction regulates (new p894).** Seven repos measured in one batch:
  https://github.com/asu2304/auto-assessment-agent (MIT),
  https://github.com/macsnoeren/genai-open-assessment (**GPL-3.0**),
  https://github.com/biswal-prem-5677/Autonomous-Exam-Proctoring-Grading-Agent (MIT),
  https://github.com/littlecookie0722/AI-Teaching-Agent (MIT),
  https://github.com/Atmankhyar/AI-agent-for-automatic-exam-grading (**no licence**),
  https://github.com/omerbbbb/ai-graded-assessment-platform (**no licence**),
  https://github.com/timothyheeeee/Autonomous-Grading-Engine (**no licence**). **Every one is at
  0 ★ and three of seven have no licence.** Set that against the regulatory map — EU Annex III
  high-risk, Vietnam's high-risk list, Oklahoma's and Maryland's human-oversight rules — and the
  conclusion is commercial, not academic: **the most regulated education use case has nothing to
  adopt, so grading is a build and the regulation is its specification.** Two ideas in the cohort
  are worth more than its code, and both are already in this KB's patterns: confine the LLM to
  evidence extraction and keep scoring deterministic, and anchor evidence per criterion with a
  separate regrade path — the second is what makes an appeal procedure possible, which is what
  Annex III actually requires.
- **LATAM is not thin — the channel was never searched. Rewritten p904, and this is the largest
  single correction this file has made to a standing claim.** Through `p903` this bullet read
  *"LATAM supply is thin and Brazil-only... for a LATAM engagement, expect to localise an APAC- or
  EMEA-origin agent"*, resting on two rows (`warleysr/ankipa` 10 ★, `CaioCastro1/usp-mcp` 28 ★).
  🔴 **No pass had ever run a Spanish- or Portuguese-language repository search.** `p904` ran 26
  such queries, including LATAM national-examination names, and the claim does not survive:
  **six LATAM-origin rows now sit in the table above** (`bncc-mcp` 14 ★ MIT, `mooose` 5 ★
  Apache-2.0, `GenPrompt-Pre-ICFES-11` 4 ★ AGPL-3.0 — **the first Colombia-origin entry** —
  `AI-Skill-Corretor-Redacao-ENEM` 3 ★ MIT, `GabirIA` 3 ★ MIT, plus `ankipa`), with
  `usp-mcp` and a **five-repository Brazilian curriculum-data cluster** in
  `repos/foundations.md` and two AGPL platforms in `verticals/solutions.md`.
  🔵 **The corrected claim is more useful than the one it replaces, and it is a sales
  observation rather than a supply one: LATAM open source builds against the two artefacts every
  school in a country shares — the national examination and the national curriculum.** ENEM essay
  grading, ENEM mock exams, Saber 11 prompt generation, and the BNCC published as verified open
  data with a DOI. What LATAM does *not* produce is the general-purpose tutor: the
  Spanish-language tutor channel tops out at **6 ★ and unlicensed**, the Portuguese at 3 ★.
  So the localisation advice inverts — **bring the tutor, adopt the curriculum spine** — and
  `compose/patterns.md` **P23** is written for exactly that shape.
  🟡 **Three things remain true and should be said to a client.** (1) These are small projects:
  largest 26 ★, median 9 ★. (2) **Spanish-speaking Latin America is still almost absent**: Mexico
  returned a **0 ★ ceiling** on `EXANI examen` and no repository in any of the 26 queries, and
  Argentina, Peru and Central America returned nothing; Colombia's single entry is AGPL and
  Chile's single entry (`HuemulSolutions/Enola-AI`, BSD-3-Clause, 1 ★) has not been pushed since
  **2024-12-31**. (3) LATAM edtech *company* searches still return firms, not repos (Teachy,
  Vetto, Ginia). **The gap moved from "LATAM" to "Spanish-speaking LATAM outside Colombia", which
  is a gap a studio can actually act on.**
- **Africa: the agent layer is unlicensed, the platform layer is MIT — and this file's
  "nothing from Africa" was wrong (rewritten p895 after the first dedicated supply-side leg).**
  The previous text read *"Nothing from Africa or the Middle East ... so 'EMEA' coverage here
  is in practice European coverage."* Measured today:
  - 🟢 **The agent this KB hunted for two passes exists.**
    https://github.com/Eddy-Emmanuel/EduNaija-LLM is the code behind ACL AfricaNLP 2026's
    EduNaija AI Tutor (WAEC/NECO/JAMB; English, Nigerian Pidgin, Yorùbá, Igbo, Hausa),
    which `intel/open-gaps.md` recorded as *"code this pass could not locate at all."*
    **It earns no row: no licence on any of 8 candidate paths (8 × 404, byte-read), 1 ★,
    untouched since 2025-12-22.** Reading it also **corrected this KB's description of the
    paper** — three LangGraph nodes and Tavily *web* search, not "five agents and FAISS", and
    an evaluation the README itself calls *"design-based"*. **Grounding on general web search
    and requiring OpenAI + Tavily connectivity is the wrong design for the one region where
    offline capability decides deliverability.** Detail in `agents/trending.md` (p895).
  - 🔴 **`AFRILANGTUTOR`, the other standing lead, is not on GitHub** —
    `in:name,description,readme` returns **`total_count: 0`**. Closed, negatively.
  - 🟢 **The platform layer is real, permissive and was on no shelf.**
    https://github.com/elimu-ai/webapp — **MIT (byte-read, 1,065 B), 41 ★ / 67 forks, pushed
    2026-11-17**, created 2016 — plus eleven sibling repos, ten sharing that identical MIT
    text. **Restored to `repos/foundations.md` and `verticals/solutions.md` this pass**, with
    its region corrected from **APAC to EMEA**.
  - 🟡 **Exam-channel census: a ~1 ★ ceiling and almost nothing licensed.** `WAEC` 45 hits,
    `KCSE` 102 (mostly false positives), `BECE` 60, `CAPS`/`IEB` **3 in total**. The
    highest-star find, https://github.com/Seunope/aloc-endpoints (**223 ★**, pushed 2026-11-17),
    is a **20,000-question POST-UTME/UTME/WASSCE/NECO bank** with **no licence**. **`JAMB` is an unusable channel** — 415 hits headed by
    `awesome-newsletters` — so an exam-name leg needs a rare acronym or a country term.
  - **Build-vs-adopt, Africa:** adopt the platform, build the agent tier. Same verdict p894
    reached for registrarial work via UniTime, from the opposite direction. See
    `compose/patterns.md` **P14**.
- 🟢 **The Middle East supply gap: the channel named here as untried was run in `p903`, and the
  answer is not "nothing" — it is "populated, unlicensed, and capped at 6 stars" (rewritten p903).**
  The previous text read *"The untried channel is Arabic-language search (the `elimu` Swahili trick
  applied to `تعليم`); it was not run."* It has now been run, across four Arabic queries plus
  Persian, Hebrew and Turkish, with every licence byte-read on 12 candidate paths. Results:
  - 🟢 **Two MENA-origin education artefacts are real, and both were absent from this whole tree**
    (checked against all 5,790 repository references in it). `SalehGNUTUX/GT-MISHKATKIDS`
    (**GPL-3.0**, 3 ★, pushed 2026-11-18) is in the table above. The larger one is below.
  - 🔴 **The biggest find in the channel earns no row, for the same reason `EduNaija-LLM` earns
    none.** https://github.com/revolover00/Bakloriya-AI-SKILLS (**6 ★**, created 2026-10-17,
    pushed 2026-11-09, **28,402 KB**) is **Egypt's entire approved 2026/2027 curriculum across all
    four stages** — Egyptian Baccalaureate (78 units), General Secondary (102), Preparatory (42),
    Primary grades 1–6 (78): **300 units, its README's own table reporting "no chapter missing"** —
    decomposed per subject into `SKILL.md`, `glossary.md`, `patterns.md` (exam question patterns and
    solution keys), `cheatsheet.md` and a `chapters/` tree. **It has no licence on any of 12
    byte-read paths.** 28 MB of national curriculum content under default all-rights-reserved
    copyright cannot be vendored, redistributed or shipped in a client deliverable. What transfers
    is the **decomposition schema**, re-authored against a corpus the client owns or licenses.
  - 🟡 **The usable sub-channel is the exam name, not the education word.** `منصة تعليمية` returns
    3,468 hits and is unusable (developer awesome-lists); `تعليم` 2,302, `معلم` 1,828, `منهج` 728,
    all dominated by programming tutorials and certification memoirs — the same false-positive
    profile this file already graded for `JAMB`. **`الثانوية العامة` (525 hits) is what produced
    the Egyptian find.**
  - 🔴 **Saudi supply is now counted, and the count is the finding.** `قدرات تحصيلي` — the Qiyas
    battery — returns **12 repositories in total, every one at 0 ★ and every one unlicensed**,
    including the two on-target ones: https://github.com/ADELSPX/mawheb and
    `hjr24r7269-crypto/naqat`. Against the **demand** side this KB records for Saudi Arabia — 50 new
    curriculum units for 2026-27, **240,000 teachers in training** — twelve zero-star unlicensed
    repositories is **the sharpest build-not-adopt signal in this base.**
  - **Still nothing licensed from the Gulf, and nothing at all from the UAE on the supply side**
    in any of the four languages tried. Arabic is no longer an untried channel; **Urdu and
    Indonesian are**, and they are the next two to run.
- **No confirmed November 2026 *launch*.** The newest dated release artefact is OpenMAIC
  `v1.4.2` (2026-11-09). Re-checked in pass p890 across four global and four regional search
  legs: unchanged.
- **The "tutor as an agent skill" cohort has no traction.** The previous pass set a watch
  threshold of 1,000 ★. Remeasured in p890: the cohort maximum is **118 ★**
  (`boyuchengz/canvas-mcp`) and **not one member gained a single star** in the interval. The
  form shortens time-to-pilot and belongs in the demo kit; it does not belong on a client
  roadmap yet.
- **Open education agents originate from East-Asian and European universities — with one
  measured exception as of `p903`, and the exception is individual rather than institutional
  (rewritten p903).** p891 and p892 ran dedicated legs for Africa, the Middle East, Saudi Arabia and
  India and returned substantial policy evidence with **not one repository**; the previous text
  therefore read *"No open education agent originates from India, Africa or the Middle East."*
  **The Arabic-language leg falsifies that for the Middle East and North Africa.** Egypt produced
  `Bakloriya-AI-SKILLS` (6 ★, unlicensed, 300 curriculum units) and the MENA Arabic channel produced
  `GT-MISHKATKIDS` (GPL-3.0, 3 ★, pushed today). **India and the Gulf states remain unfalsified** —
  India mandates AI across Classes III–VIII from 2026–27 and Saudi Arabia is training 240,000
  teachers, and neither has produced a locatable open education agent in any pass or any language
  tried. 🔵 **The corrected pattern is sharper than the one it replaces, because the two exceptions
  share a shape:** both are **single-maintainer projects at 0 forks**, against the East-Asian and
  European entries that come out of named labs (HKU Data Intelligence Lab, Tsinghua, MIT Open
  Learning, Oak National Academy). So the finding is not that MENA produces nothing; it is that
  **MENA produces individuals and not institutions**, which is a different market: the asset to
  bring is the institutional engineering, not the pedagogy. 🔴 **The LATAM half of this comparison was retracted in `p904`:** the clause that stood here
  read *"with the standing LATAM result (`ankipa` 10 ★, `usp-mcp` 28 ★, both Brazil-only) that still
  defines the localisation market"*, and the Spanish/Portuguese channel falsified it — LATAM
  produces **institutions** (Profy Tecnologias Educacionais Ltda, `CREARED-EDU-CO`,
  `UnitedOpen-Source`) as well as individuals, which is the opposite of the MENA shape and is why
  the two regions need different offers. See the rewritten LATAM bullet below. It remains true that
  `compose/patterns.md` **P10** treats language and curriculum corpus as the swappable parts, and
  **P23** now shows what a client-owned curriculum spine looks like when it exists.
- **No locatable repository for `AcademiClaw`** (arXiv 2605.02661, students setting challenges
  for AI agents). Paper only. Recorded so a later pass does not re-chase it.

- **Global code search was run for the first time (`p907`), and its negative results matter as much
  as its finds.** The channel reaches *inside* repositories, so it finds education **interop**
  engineering that repo search cannot see — and it is **poisoned by security fuzzing wordlists**,
  which contain `moodle`, `canvas`, `qti`, `xapi` and `scorm` as dictionary entries, one token per
  line. Of the 212 novel repositories returned by a nine-query control batch on education standard
  tokens, the high-star tail was `LaTeX-Workshop` (12,416 ★), `xonsh` (9,704 ★), `fuzzDicts`
  (8,448 ★), `neomutt` (3,865 ★) and four more pentest dictionaries. **The education-native ceiling
  on this channel is 76 ★** (`swl10/pyslet`, and it has been dead since 2020). Full method and the
  exclusion rule in `agents/trending.md` `907-F3`.
- 🔴 **The generic agent-skill marketplaces have no education tier at all, and that is an
  opportunity rather than a gap in this file.** Probed `p907`: `sickn33/agentic-awesome-skills`
  (**49,962 ★**, MIT, 2,955+ skills) and `LeoYeAI/agent-master-skills` (**2,206 ★**, MIT, 2,700+
  skills). Their `curriculum` and `lesson plan` hits are incidental vocabulary in *marketing and
  product-design* skills — the returned paths are `skills/product-design-harness/`, `skills/offers/`,
  `skills/linkedin-profile-optimizer/SKILL.md`. **`tutor pedagogy` returns `0`.** The distribution
  channel for `intel/trends.md` **T26** exists, is permissive, is enormous, and is empty where
  education belongs.
- **Blackboard has no *licensed* row in this KB.** `p907` found exactly one piece of Blackboard
  agent code — https://github.com/bolgerru/blackboard-mcp (Trinity College Dublin, deadline
  tracker) — and it carries **no licence file**, so it is not shelved. The only Blackboard row
  anywhere in this base is the Peru row above, which reaches Blackboard Ultra through a university
  tenant rather than as a platform integration.
- **Argentina and Central America remain unrefuted** after `p907` refuted Peru. The channel that
  found Peru is code search; it should next be pointed at `aula virtual`, `campus virtual` and
  `sistema académico` tokens rather than at `educación` or `tutor`.

## Corrections made in `p913`

- 🔴 **`OpenPronounce/OpenPronounce` was published here as `MIT` and is `AGPL-3.0`.** Byte-read
  `main/LICENSE`, **34,523 B**, `sha256₁₂ 0d96a4ff68ad`, title line
  `GNU AFFERO GENERAL PUBLIC LICENSE / Version 3, 19 November 2007` — the canonical AGPL-3.0 text at
  its canonical length. 🔴 **This is the most commercially consequential cell this base has
  corrected**, because the error ran in the *dangerous* direction: AGPL-3.0 **§13 imposes a
  network-use source-disclosure obligation**, so a hosted pronunciation service built on this row
  owes its source to that service's users, and the cell said the opposite. `P1`, `P9` and `P16` all
  cite pronunciation or oral assessment. 🔵 Run `G1` before scoping any of them against this row;
  it is usable as a **separate service**, not as a linked component of a closed deliverable.
- 🟢 **Three Mandarin rows re-confirmed rather than changed, and the instrument is the reason.**
  `ECNU/EduWork` and `wenliu3/ai-smart-homework-review` already carried **MulanPSL-2.0** here from
  `p906`'s byte-reads, and `p913` independently reproduced both from the title line with a detector
  the previous two authority instruments did not have — `p880` and `p912` both report these payloads
  `UNKNOWN-TEMPLATE` (see `913-F5`). 🔵 **The cells were right and the authority could not see
  them**, which is the same asymmetry `913-F1` found in the GNU family and the reason gate
  `913-G1` now exists.
- 🟡 **`yinuoguan/nengdou-ai-review-helper-web` — the recorded channel conflict is resolved in favour
  of the SPDX field.** This row reads *"Apache-2.0 byte-read — GitHub SPDX says `MulanPSL-2.0`.
  Channels disagree."* `p913` byte-read `main/LICENSE` at **9,247 B** and the title line is the
  **Mulan Permissive Software License v2**; the 11,356 B Apache payload the conflict was recorded
  against is not what that path serves now. 🔵 The row is left **flagged rather than rewritten**,
  because two passes have read two different payloads at one address and that is a *provenance*
  question, not a licence question. Registered as `913-G5`.
- 🔵 **`summeraprx/topik-shortcut` — the `NO GRANT` cell stands, and is now corroborated.** `p910`
  reached it on an 8-path ladder; `p913`'s 16-name × 3-branch sweep also returns no payload. **Two
  independent absence sweeps, same answer.**

## What `p913` searched for and did not find — the 38th consecutive nil supply leg

All eight prescribed legs ran (four global, four regional) plus two dedicated Ethiopian legs.
🔴 **Not one returned a repository this shelf does not already hold**, and this is stated rather than
left silent because an unrecorded absence reads exactly like coverage.

- **Global legs** (`top open source AI agents education 2026 github MIT`,
  `github trending education AI 2026`, `open source platform education ERP CRM MIT Apache`,
  `AI education industry trends 2026`) surfaced `HKUDS/DeepTutor`, `LearnHarness`,
  `geekjourneyx/interactive-learning`, `SirhanMacx/Claw-ED`, `TapXWorld/ChinaTextbook`,
  `microsoft/ai-agents-for-beginners`, `OpenEduCat` and `eduTrac SIS`. 🔴 **Every one is already on
  this shelf or in `verticals/solutions.md`.** `Nous Hermes` was named as an education candidate by
  one aggregator with **no education-specific evidence**, and is not promoted on that basis.
- **Regional legs** returned **demand-side corroboration, not supply.** The one exception paid
  heavily: the **Ethiopian** legs produced the first demand-side measurement of that market
  (`intel/market.md` EMEA, `T39`, `P32`).
- 🟡 **Two LATAM facts are new and are recorded in `intel/market.md`**: an **EdTech Hub / Fundación
  Ceibal** partnership on AI in education (September 2026), and a **second independent estimate of
  the LATAM university governance gap** — *"roughly 30% of Latin American universities have
  published AI-use policies"* — which **converges** with IESALC's 26%-formal-strategy figure this
  base already carries. 🔵 Two instruments, two samples, four points apart: recorded as
  **corroboration**, not averaged.
- 🔴 **The channel limit, re-stated:** `aiagentsdirectory.com` claims to track *21+ open-source
  education AI agents* and the search channel returns the claim without the list. **This base has
  never been able to read that index**, and it is the single most likely location of supply this
  shelf is missing. Registered as `913-G6`.


## Corrections made in earlier passes

- 🔴 **`p907` — the `ankipa` row's claim was stale, and no pass had caught it inside the row.**
  That row read *"the only LATAM-origin education agent verified in this pass"*. It was already
  false when `p904` wrote six further LATAM rows into this same table: `usp-mcp` (Brazil, 28 ★),
  `bncc-mcp`, `mooose`, `GenPrompt Pre-ICFES 11` (Colombia), `AI-Skill Corretor de Redação ENEM`
  and `GabirIA`. `p904` corrected the LATAM **gap bullet** further down this file and left the
  sentence inside the row standing. 🔵 **Counted mechanically in `p907`: seven LATAM-origin rows
  before this pass, across two countries (Brazil 6, Colombia 1); eight across three with Peru
  added.** The lesson is the same one as the row-count drift: **a claim of uniqueness placed inside
  a row is invisible to the pass that falsifies it**, because that pass reads the gap list, not the
  rows.
- 🔵 **`p907` — the row count is re-derived, not incremented: `77` → `80`.** Per the `p906` rule
  recorded above.
- 🔴 **`p907` — `curl -sI https://github.com/OWNER/REPO` is not a usable existence check in this
  environment and must not be cited as one.** It returns `403` for every address, including three
  deliberately nonexistent controls. Existence in this KB is proved by `raw.githubusercontent.com`
  (`200` real / `404` absent, both controls run) plus the `search/repositories` measurement. See
  `agents/trending.md` `907-F2`.


- 🟢 **`p905` — star currency, and a reproducibility column added to the two flagship rows.**
  Re-measured 2026-11-18: `HKUDS/DeepTutor` **60,351 → 60,451**, `THU-MAIC/OpenMAIC`
  **43,889 → 43,899**. Both rows now carry what no pass had measured: whether the agent can be
  rebuilt from its own manifests. **Neither can.** `DeepTutor` declares 74 unique packages with
  **1 exact pin** across a three-level generated manifest tree whose root file is a 104-byte `-r`
  pointer; `OpenMAIC` declares 178 npm packages with no lockfile on any path probed. By contrast
  `openedx/openedx-platform` pins **311 of 311**. 🔵 The two measurements are orthogonal — the
  most-starred agents are the least vendorable — and the selection consequence is in
  `repos/foundations.md`, the trend in `intel/trends.md` **T28**, and the remediation tier in
  `compose/patterns.md` **P24**. Ledger:
  [`dep-grant-scan.2026-11-18-p905.tsv`](../evidence/dep-grant-scan.2026-11-18-p905.tsv).
- 🟡 **`p905` — a near-miss worth recording, because the guard that caught it is this page.** The
  `p905` dependency scan found `openedx/edx-platform` absent from `repo:` search but `200` on `raw`,
  and the first write-up called it a fresh instance of `p900`'s search-index-gap rule. **It is the
  `p896` rename**, already corrected on this page below: the canonical slug is
  `openedx/openedx-platform` (**8,244 ★**, AGPL-3.0, pushed 2026-11-18) and `raw` serves the old name
  only through GitHub's rename redirect. 🔵 **A `raw` `200` against a search `absent` has two causes
  — an index gap and a rename — and they call for opposite actions.** Distinguishing them costs one
  query against the suspected new name. New byte-identical pair recorded:
  `requirements/edx/base.txt` is **28,659 B** `sha256₁₂ 20f78eb076b4` on both names.

- 🔴 **Retracted in p896: `openedx/openedx-platform` *does* exist, and it is the canonical slug.**
  The p895 correction above was itself wrong, and it ran the wrong way. Measured 2026-11-18:
  `repo:openedx/openedx-platform` returns **8,242 ★, AGPL-3.0, pushed 2026-11-17**, while
  `repo:openedx/edx-platform` returns **nothing**. Both names serve byte-identical files on
  `raw.githubusercontent.com` (`LICENSE@master` = 35,136 B, `README.rst@master` = 12,381 B for
  both), because raw follows GitHub's rename redirects and the search channel does not.
  The "404 on every branch" that produced the p895 claim is reproducible only against
  **`main`** — this repo's default branch is **`master`**. Probe matrix:
  `evidence/openedx-slug-probe.2026-11-18-p896.tsv`.
- 🔴 **Generalised in p900: the p896 bullet above describes a MECHANISM, not one repository.**
  GitHub serves a renamed or transferred repository's old address as a redirect indefinitely;
  `raw.githubusercontent.com` follows it and `search/repositories` indexes only the canonical
  name. p896 recorded that for `openedx/edx-platform` and left the single-channel existence test
  running. **p900 measured what that cost: of 50 ledger addresses `search/repositories` reported
  as non-existent, 22 (44%) resolve on `raw`** — four of them renames
  (`Li-Evan/Bloom` → `BloomTutor`, `algorithm0r/canvas-lms-mcp` → `bruchris/…`,
  `aswanth9495/exam-guard` → `Scaler-Opensource/…`, plus openedx), the rest simply missing from
  the search index. 🔴 **`p899`'s "`Li-Evan/Bloom` does not exist" is retracted**: it returns 200
  and serves a README byte-identical to `BloomTutor`'s (`sha256₁₂ 8a74e9391a2b`).
  **No existence claim in this base should rest on one channel.** Record:
  `evidence/ledger-measured.2026-11-18-p900.tsv`.
- **Single-author student projects removed from this table.** Earlier passes listed dozens
  alongside institution-backed platforms, which made the table useless for picking a starting
  point. They were real — `Abdulrahman-hayatu/lessonplan-ng` (Apache-2.0, 0 ★),
  `mayuribagga/ai-worksheet-maker` (MIT, 0 ★), `bishoynabilanis/jessica` (MIT, 0 ★) all verify
  `200` — but a studio cannot build on them. Preserved in
  `archive/2026-11-18-pre-cleanup/agents-top.md` rather than deleted.
- **Star counts are now measured, not asserted.** Earlier passes of this KB recorded star
  figures later found to be inflated, then a later pass concluded stars were unmeasurable. Both
  were wrong: batched `repo:` qualifiers against `search/repositories` work in this session
  (a *single* `repo:` qualifier returns `422`, which is what made it look impossible).

## The research-and-scholarship agent tier — higher education's other half, measured for the first time in `p965`

🔵 **Plane:** *scholarly and research infrastructure* — institutional repositories, journal platforms, research data management, persistent identifiers, open-access compliance and research integrity. Every previous education pass has measured the **teaching** side of a university (LMS, courseware, assessment, admissions, entitlement). This is the first pass to measure the **research** side, which is where a higher-education client's compliance deadlines and its systems of record actually live. Probe before choosing the plane: `open access` → **0** hits in the six live files, `research data management` → **0**, `persistent identifier` → **0**, `paper mill` → **0**, `SciELO`/`Dataverse`/`Invenio` → **0 in the live files** (`Zenodo` appeared **once**, and only as a DOI attached to a Brazilian curriculum dataset). The plane was empty, not thin.

🔴 **Read this before the table, because it is the finding and the table is only its evidence.** The research side of a university runs on **open source systems of record** — not open-source *tools* beside closed systems, but the actual repository, the actual journal platform, the actual data archive (`repos/foundations.md`, this pass). **The agent tier on top of them is almost entirely absent.** Of 17 verified agent-shaped artefacts in this plane, **one** has engineering scale, **two** of the next five are *lists of prompts* rather than software, the median is `17★`, and the single most-starred thing after the leader is under a **bespoke non-commercial licence**. The sector opened its databases and did not open its agents. See `intel/trends.md` `T85`.

### Verified, `2026-11-28` — all 17 addresses resolved with `git ls-remote --symref … HEAD`, all 17 grants read as served bytes on the resolved default branch

| Agent / artefact | Licence — measured as served | ★ / forks | Default branch · HEAD | Region | What it actually does |
|---|---|---|---|---|---|
| [`ChaokunHong/MetaScreener`](https://github.com/ChaokunHong/MetaScreener) | 🟢 **Apache-2.0** · `11,238 B` · sha256₁₂ `8868b9851436` | **1,345★** / 50 | `main` · `532ee3cc10a7` · `2026-06-11` | Global | Abstract **and full-PDF** screening for systematic reviews. 🟢 **The only artefact in this plane with both scale and a permissive grant** — and the only one a studio could put in front of a research office without rewriting it. 🔴 HEAD and `pushed_at` agree at `2026-06-11`: **5.5 months** without a commit, so treat the leader as *stable*, not *active*. |
| [`KalarisLabs/research-agent-skills`](https://github.com/KalarisLabs/research-agent-skills) | 🟢 **MIT** · `1,216 B` · sha256₁₂ `0e5b3b9a6a64` · © 2026 Kalaris Labs — 🔴 **the API reported `NOASSERTION`** | 200★ / 20 | `main` · `a74b0dbe5fa8` · `2026-11-26` | Global | 280+ agent skills to turn a generic agent into a "research co-scientist". 🟡 Skills, i.e. **prompt and procedure text**, not an engine — bill it as content, never as a component. |
| [`YS0meone/Corvus`](https://github.com/YS0meone/Corvus) | 🟢 **MIT** · `1,065 B` · sha256₁₂ `46d3b67e6124` | 101★ / 15 | `main` · `7abcf9b96234` · `2026-02-28` | Global | Multi-agent paper discovery by semantic search **plus citation snowballing** — the one capability on this shelf that a keyword search cannot emulate. 🟡 9 months static. |
| [`O0000-code/awesome-academic-skills`](https://github.com/O0000-code/awesome-academic-skills) | 🟡 **CC0-1.0** · `7,048 B` · sha256₁₂ `2f976aeae6ab` | 77★ / 15 | `main` · `5975c4ee37f0` · 🟢 **`2026-11-28`, the day of this pass** | Global | An **index** of academic agent skills. 🔵 Public-domain dedication over a *list*; it grants nothing about what it links to. |
| [`brycewang-stanford/lit-review-agent-tools`](https://github.com/brycewang-stanford/lit-review-agent-tools) | 🟡 **CC0-1.0** · `7,048 B` · sha256₁₂ `2f976aeae6ab` — 🔵 **byte-identical to the row above** | 61★ / 8 | `main` · `cbda11cf2c52` · `2026-11-23` | North America | A second curated list of the same tier. 🔴 Two of the five most-starred artefacts in this plane are **lists**, and they ship the *same licence file to the byte*. |
| [`lstudlo/ScholarMCP`](https://github.com/lstudlo/ScholarMCP) | 🟢 **MIT** · `1,080 B` · sha256₁₂ `06276e38bb6d` | 35★ / 6 | `main` · `0d34ff55f4f6` · `2026-09-23` | Global | MCP server for literature search across several scholarly APIs. |
| [`Intersect-Collaborations-LLC/research-workflow-assistant`](https://github.com/Intersect-Collaborations-LLC/research-workflow-assistant) | 🟢 **MIT** · `1,102 B` · sha256₁₂ `66fdb310c05d` · © 2026 André van Zyl / Intersect Collaborations | 29★ / 7 | `master` · `bd05c69d05b6` · `2026-09-23` | Global | Research assistant for VS Code + Copilot, wired to PubMed and other registers. 🔵 Named holder is a company, not a university — see `T85`. |
| [`gallantlab/literature-review-toolkit`](https://github.com/gallantlab/literature-review-toolkit) | 🟢 **MIT** · `1,072 B` · sha256₁₂ `6d716686b828` · © 2026 Jack L. Gallant | 24★ / 2 | `main` · `26186e008846` · `2026-11-07` | North America | Topic-agnostic toolkit for driving an agent through a **structured** review. 🟢 Published by a named university lab (UC Berkeley) under its PI's own copyright — the only *academic-authored* permissive engine on this shelf. |
| [`aurumz-rgb/ReviewAid`](https://github.com/aurumz-rgb/ReviewAid) | 🟢 **Apache-2.0** · `11,340 B` · sha256₁₂ `3d1f6e5d0477` | 17★ / 11 | `main` · `008ba5f6182f` · `2026-11-19` | Global | Full-text screening **and data extraction** for systematic reviews and evidence synthesis. |
| [`AngelChen-HC/systematic-review-skill`](https://github.com/AngelChen-HC/systematic-review-skill) | 🟢 **Apache-2.0** · `11,357 B` · sha256₁₂ `c71d239df917` | 13★ / 0 | `main` · `1d7614d23fdb` · `2026-07-25` | Global | PRISMA-2020 review workflow as an agent skill. |
| [`Black-Lights/prisma-review-tool`](https://github.com/Black-Lights/prisma-review-tool) | 🟢 **MIT** · `1,079 B` · sha256₁₂ `e0206dd4adb5` | 12★ / 2 | `main` · `0faccf3b352d` · `2026-11-20` | Global | Automated PRISMA-2020 review with agent-assisted screening. |
| [`surendranb/find-research-papers-mcp`](https://github.com/surendranb/find-research-papers-mcp) | 🟢 **MIT** · `1,068 B` · sha256₁₂ `ee084ef40e2a` | 8★ / 1 | `main` · `1a3ab561debc` · 🟢 **`2026-11-28`, the day of this pass** | Global | MCP server for scientific grounding across arXiv, **OpenAlex**, **Crossref** and Semantic Scholar. 🟢 The cleanest demonstration that the open registers in `repos/foundations.md` are what the agent tier is actually reaching for. |
| [`exergyleizhou-ux/PaperGuard`](https://github.com/exergyleizhou-ux/PaperGuard) | 🟢 **MIT** · `1,080 B` · sha256₁₂ `1237210bae62` · © 2026 PaperGuard Contributors | 3★ / 0 | `main` · `0e24a41b7a38` · `2026-08-17` | Global | Statistical anomaly screener for tabular research data. 🟢 **Its own description says it "flags anomalies, never fraud"** — the most honest self-limitation measured in this plane, and the research-integrity analogue of the `needs_review` rule the technology pass recorded for accessibility agents. |
| [`bajianle/PaperGuard`](https://github.com/bajianle/PaperGuard) | 🟢 **Apache-2.0** · `11,560 B` · sha256₁₂ `3ddf9be5c28f` | 14★ / 6 | `main` · `84f30f3c7eb1` · `2026-11-15` | APAC | 🔴 **A different project with the same name.** See `965-F2` — "PaperGuard" resolves to **five** unrelated repositories. |
| [`htlin222/meta-pipe`](https://github.com/htlin222/meta-pipe) | ⛔ **NOT USABLE — bespoke "Academic and Non-Commercial Use License / 學術與非商業使用授權"** · `3,153 B` · sha256₁₂ `f64565c93cae` | **164★** / 66 | `main` · `5c5c3f0cc234` · `pushed 2026-11-21` / **HEAD `2026-09-23`** | APAC (Taiwan) | End-to-end meta-analysis automation driven by a coding agent. 🔴 **The second-most-starred artefact in this plane and a studio cannot bill a line of it.** The API said `NOASSERTION` and this time the API was *right*. |
| [`MikkelVembye/AIscreenR`](https://github.com/MikkelVembye/AIscreenR) | 🔴 **GPL-3.0** (copyleft) · `LICENSE.md` `34,904 B` · sha256₁₂ `585e25ef8f59` | 18★ / 5 | `main` · `917a3e5cb819` · `2026-11-25` | EMEA (Denmark) | AI screening for systematic reviews, **in R** — the only artefact here aimed at the statistical-methods community rather than at developers. |
| [`giladfeldman/torturedcheck`](https://github.com/giladfeldman/torturedcheck) | 🔴 **AGPL-3.0** (strong copyleft) · `34,524 B` · sha256₁₂ `8d56b405468a` | **0★** / 0 | `main` · `de4c8dab7b46` · `2026-11-19` | EMEA | Tortured-phrase (paper-mill paraphrase) detection built on the Problematic Paper Screener's signal. 🔵 Alive, nine days old at measurement, and **nobody has starred it** — recorded because a zero is a measurement. |

🟢 **Count stated plainly: 17 real rows, all 17 addresses resolved, all 17 grants read as bytes. 13 are usable (MIT/Apache-2.0/CC0), 2 are copyleft, 1 is non-commercial and unusable, 1 is a name collision.** No row on this shelf is a header, an example or a placeholder.

### `965-F2` 🔴 "PaperGuard" is a name, not an address — and the only open paper-mill detector the search layer recommended does not resolve to any of them

The industry-news leg surfaced **PaperGuard** on PyPI as *the* open-source paper-mill screener, with specific claims: version `2.17.0` stable, **41 built-in detectors**, 150+ tortured-phrase fingerprints, paper-mill citation-graph signatures, cross-checks against PubPeer and Retraction Watch. A repository search for the name returns **five** repositories called some case of `paperguard`, and **not one of them matches those claims**:

| Address | ★ | Grant, measured | What it is |
|---|---|---|---|
| [`bajianle/PaperGuard`](https://github.com/bajianle/PaperGuard) | 14★ | 🟢 Apache-2.0 `11,560 B` `3ddf9be5c28f` | no description published |
| [`UNITES-Lab/PaperGuard`](https://github.com/UNITES-Lab/PaperGuard) | 5★ | 🔴 `NOASSERTION` | ICML-2025 paper code on **attacking** AI reviewers |
| [`exergyleizhou-ux/PaperGuard`](https://github.com/exergyleizhou-ux/PaperGuard) | 3★ | 🟢 MIT `1,080 B` `1237210bae62` | tabular anomaly screener |
| [`SalehaSamreen/paperguard`](https://github.com/SalehaSamreen/paperguard) | 1★ | 🟢 MIT | citation/formatting reviewer |
| `LucasTHCRR/PaperProxy` | 2★ | GPL-3.0 | ⚫ a **Minecraft server proxy** — returned on the name alone |

🔵 **The rule, and it is the cheapest one in this job:** a package name on a registry is not an address. The claims a roundup repeats may belong to a project that has no public repository at all, and the name will still return five repositories that look like confirmations. 🟢 **Resolve the slug, read the grant, and if the claims and the slug do not meet, publish the *name* as unverified rather than publishing the *best-looking slug* as the project.** The 41-detector PaperGuard is recorded in this base as **ATTRIBUTED-UNVERIFIED, no repository located**.

### What `p965` searched for in this plane and did not find — the 49th consecutive nil-supply leg on the mandated English-prose legs

🔴 **All five mandated legs ran** (`top open source AI agents education 2026 github MIT`; `github trending education AI 2026`; `open source platform education ERP CRM MIT Apache`; `AI education industry trends 2026`; plus the four regional legs) **and produced zero repositories this base did not already hold.** They returned, again: `DeepTutor`, `GarethManning/education-agent-skills`, `TapXWorld/ChinaTextbook`, `microsoft/generative-ai-for-beginners`, `microsoft/AI-For-Beginners`, `OpenEduCat`, and general-purpose agent frameworks (`OpenHands`, `browser-use`, `CrewAI`, `Dify`, `Langflow`) that are not education artefacts at all. 🟢 **Every one of the 17 rows above came from register-specific heads** — `systematic review screening AI`, `literature review agent LLM`, `peer review AI agent open source`, `mcp server openalex semantic scholar`, `user:scieloorg`, `user:inveniosoftware`, `user:ourresearch` — which is `P210` holding for the **49th** consecutive pass.

🔴 **Not found, and written down as absent rather than left silent:**
- **No open-source *institutional* research-integrity screener.** The named instruments in this field — Wiley's Paper Mill Detection Service, the STM Integrity Hub, Clear Skies' Papermill Alarm — are **all closed**, and the one widely-cited academic instrument, the **Problematic Paper Screener** (Guillaume Cabanac, reported as sweeping ~130 M publications weekly), **has no repository this pass could locate**; the only open code that touches it is `torturedcheck`, at `0★`, and it consumes the Screener's output rather than reproducing it.
- **No agent anywhere in this plane wired to a repository's deposit API.** Screening, extraction and discovery are represented; **deposit, metadata-mapping and compliance-reporting are empty** — the exact gap `P501` is written against.
- **No LATAM-authored agent in this plane.** `0` of 17. The LATAM supply in this plane is **platform code**, not agent code (`repos/foundations.md`, `scieloorg/*`), which is the reverse of this base's `T462` finding for the skills register.
- **No APAC-authored permissive agent.** The two APAC artefacts are a name-collision repo and `meta-pipe`, whose licence forbids commercial use.

## The bursar's office — tuition, aid and disbursement, measured for the first time in `p966`

The plane: student finance. Tuition and fee billing, payment plans, aid and scholarship eligibility, disbursement and loan repayment. `p965` measured the research office; this is the office down the corridor that moves the money. Chosen by bounded probe over the six live files (`bursar` → 2, `"student finance"` → 2, `FAFSA` → 3, `scholarships` → 4, `tuition` → 13, `"course catalog"` → 0, `"National Student Clearinghouse"` → 0) against the systems of record this base already holds (`SIS` → 917, `OneRoster` → 761, `Ed-Fi` → 744, `Apereo` → 498, `CRM` → 468, `OpenSIS` → 455). 🔵 **The record layer was already shelved; the money layer was not.**

### 🔴 The agent tier of this plane is one repository, and it has zero stars

| Agent | Repo | Grant, read as served bytes | Branch | Notes |
|---|---|---|---|---|
| Federal student-loan repayment math for agents | `Finology-tech/finology-mcp` `0★/0f` | 🟢 **MIT** `1,074 B` `106bf57db208` | `main`, pushed `2026-11-06` | RAP, IBR, ICR, PSLF, plan eligibility. In the MCP Registry as `tech.finology/student-loan` and on npm as `@finology/mcp-server`. ⚠️ **See the caveat below — the open artefact is a client, not the engine.** |
| Same vendor, packaged as a Claude plugin | `Finology-tech/finology-student-loans` `0★/0f` | 🟢 **MIT** `1,069 B` `6afc51ec6add` | `main`, pushed `2026-10-08` | Repayment planning for financial advisers under the July 1 rules. |
| UK overseas student-loan thresholds | `edbonneville/overseas-slc-thresholds` `11★/2f` | 🟢 **MIT** `1,077 B` `ec1233b74e08` | `master`, pushed `2025-08-13` | R/Shiny calculator against overseas income thresholds. Single-purpose, ~15 months idle. 🇬🇧 EMEA. |
| Student personal assistant | `abenable/student-pa` `1★/0f` | 🔴 AGPL-3.0 `34,519 B` `738fa9469cb9` | `main`, pushed `2026-06-03` | Scheduling, writing, job applications. **Not a finance agent** — shelved only to mark that the one thing an industry source called a student-finance agent is not one. |

🔴 **Four rows, and that is the whole tier — written as four rather than padded to five.** The minimum-five rule yields to the base's own precedence: fewer real rows beat filler. What was searched and returned nothing is below.

### `966-F1` ⚠️ The caveat that decides adoption: `finology-mcp` is an MIT shell over a closed engine

Read from the repository's own README, not inferred: *"connects … directly to Finology Software's parity-verified federal repayment engine. Every number is computed **server-side** against current federal rules and returned with a `parityVerified` flag. No formulas are approximated, and **none are hardcoded into this package**."*

🟢 The design is honest and the reason for it is sound — the README's own example is that a Parent PLUS loan is not RAP-eligible and that a model asked for the best plan on a Parent PLUS balance *"will usually produce a RAP payment"*. 🔴 But for a studio the consequence is exact: **the MIT grant covers the client; the determinations are a hosted dependency on one vendor with no stars and no second implementation.** Shelve it as an integration, never as a substrate. This is the `T72`-adjacent shape inverted: not counter-detection sold as a product, but *regulatory arithmetic* sold as a product with an open wrapper.

### What `p966` searched for in this plane and did not find — the 50th consecutive nil-supply leg

🔴 All five mandated English-prose legs ran and returned **zero education repositories this base did not already hold**: `DeepTutor`, `GarethManning/education-agent-skills`, `TapXWorld/ChinaTextbook`, `microsoft/generative-ai-for-beginners`, `microsoft/AI-For-Beginners`, `OpenEduCat`, plus the general-purpose frameworks (`OpenHands`, `browser-use`, `CrewAI`, `Dify`, `Langflow`, `Flowise`) that are not education artefacts. **`P210` holds, 50-for-50.**

🔴 **The plane-specific nils, with the query written down so a successor can reproduce or refute them:**

- `student enrollment chatbot OR "student services" AI agent stars:>10` → **0**
- `scholarship management system stars:>10` → **0**
- `benefits eligibility screener OR "rules as code" stars:>20` → **2**, and neither is education (`aza-ali/onedoor-advocate` `43★`, a California benefits advocate; `DSACMS/iv-cbv-payroll`, shelved in `repos/foundations.md`)
- `student loan repayment calculator PSLF OR IBR stars:>3` → **1**, the UK Shiny app above
- `mcp server student OR university OR campus stars:>5` → **15,737**, and the first ten are MCP *directories* (`punkpeye/awesome-mcp-servers`, `github/github-mcp-server`, `microsoft/playwright-mcp` …). 🔵 The substring trap again: `campus` and `student` match generic infrastructure. No education-specific MCP server surfaced.
- `"financial aid" in:name stars:>3` → **17 total**, and ⚫ **seven of the top ten are Coursera and edX fee-waiver *application templates*** — `abdelrahmaan/Financial-aid-on-coursera-` `653★`, `connectaditya/Financial-AID-application-for-coursera-` `61★`, `ZeeshanMukhtar1/Coursera-Financial-Aid-Application` `25★` (MIT), `uhini0201/Coursera-Financial-Aid-Answers` `11★`. **The most-starred thing on GitHub called "financial aid" is a form letter asking a MOOC for a discount, not software that administers aid.**
- `student fee management system stars:>5` → **34**, and the tier is coursework: PHP/Laravel school projects, mostly GPL-3.0 or ungranted, median well under `60★`. 🔴 **And the top row is a false presence:** `search/repositories` served `Sfedfcv/redesigned-pancake` `284★` (ungranted, its "description" a pasted GitHub navigation bar), but on the post-write sweep **`git ls-remote` does not resolve it** — the index is serving an address that no longer exists. 🔵 `965-F*` and `T90` catalogue search-API **false absence**; this is the **inverse**, and it is why the re-resolution sweep runs *after* writing and not before.

### `966-F7` 🔴 Two attributions that do not resolve, and one repository refused

- ⚫ **`rubelw/osss`** — an industry source recommended it as an open K-12 student information system *"with accounting modules, built with AI in mind"*. `search/repositories user:rubelw osss` → **0**, and `git ls-remote https://github.com/rubelw/osss` returns a **credential prompt**, which is what this channel does for a repository that is absent or private. Published as **ATTRIBUTED-UNVERIFIED, no public repository located.** Same class as `965-F2`'s PaperGuard, and the second consecutive pass in which a named open artefact in a recommended list does not exist at the address implied.
- ⚫ **ibl.ai "Financial Aid Advisor"** — described by its vendor as self-hostable with *"files in a GitHub reference repo"*; **the source names no repository and none was located.** ATTRIBUTED-UNVERIFIED. 🔵 A vendor page saying "open" and "self-host" is not a grant and not an address.
- 🔴 **Refused: `aza-ali/onedoor-advocate` `43★`** — a conversational, any-language California benefits advocate, and the single most interesting *design* in the eligibility tier. **It has no licence file**: the filename ladder found none, and `search/code repo:… filename:LICENSE` → **0** and `filename:COPYING` → **0**. Two independent channels agree on absence, so this one is a real nil. Ungranted means unusable; named here so nobody shelves it later by description.

## The teacher-workforce agent tier — education's **employment** side, measured for the first time in `p975`

🔵 **Why this plane, and what the base already held.** A bounded word-boundary probe over the eight live files *before* any web search: `teacher` **1,183** hits, but `teacher workforce` **0**, `teacher registry` **0**, `teacher deployment` **0**, `teacher pay` **0**, `teacher salary` **0**, `teacher shortage` **0**, `workforce planning` **0**, `appraisal` **0**, `pension` **0**, `collective bargaining` **0**, `salary scale` **0**, `iHRIS` **0**, `Frappe HR` **0**; `HRIS` **3**, `CPD` **3**, `teacher certification` **3**, `OrangeHRM` **4**. 🟢 **The contrast that defines the plane: this base holds 1,183 mentions of the teacher as a *user* of AI and had almost none of the teacher as an *employee*.** 🔴 **Not zero, and the exception matters:** `p942` had already shelved `DFE-Digital/claim-additional-payments-for-teaching` — but as *"an eligibility-and-evidence workflow"*, filed for its shape, not as workforce code. The employment layer was present as one row and absent as a subject.

⚠️ **Substring discipline applied, per `p964`/`965-F*`/`p966`.** Raw `grep -c` was rejected as a coverage measure again: `SEND` → 53 word-boundary hits that are the English verb *send*; `union` → 325 that are *European Union*; `IEP` → 229 and `QTI` → 701, both already-covered standards rather than the special-education and assessment planes they look like. Every count above is `grep -riow`.

### `975-F1` 🔴 The headline: there is no teacher-workforce agent, in any region, at any scale

| Layer of the teacher's employment life | Open artefact that exists | Grant, read as served bytes | Published by | Open agent on top? |
|---|---|---|---|---|
| Statutory teaching record / register | `DFE-Digital/teaching-record-system` `8★` | 🟢 **MIT** `1,091 B` `d2fd3c4e1918` | **an education ministry** | 🔴 none |
| Licensure (QTS) | `DFE-Digital/apply-for-qualified-teacher-status` `7★` | 🟢 **MIT** `1,099 B` `494f4e762401` | **an education ministry** | 🔴 none |
| Initial training & trainee registry | `DFE-Digital/register-trainee-teachers` `12★` | 🟢 **MIT** `1,091 B` `af7b3fcaafcb` | **an education ministry** | 🔴 none |
| Induction (early career) | `DFE-Digital/early-careers-framework` `9★` | 🟢 **MIT** `1,091 B` `af7b3fcaafcb` | **an education ministry** | 🔴 none |
| CPD / professional qualification | `DFE-Digital/npq-registration` `8★` | 🟢 **MIT** `1,091 B` `af7b3fcaafcb` | **an education ministry** | 🔴 none |
| Vacancies / recruitment | `DFE-Digital/teaching-vacancies` `27★` | 🟢 **MIT** `1,092 B` `c561ea849ed6` | **an education ministry** | 🔴 none |
| Retention pay | `DFE-Digital/claim-additional-payments-for-teaching` `15★` | 🟢 **MIT** `1,099 B` `7d38b1b17881` | **an education ministry** | 🔴 none *(shelved `p942`)* |
| Staff HR / payroll system of record | `frappe/hrms` `9,134★`, `horilla/horilla-hr` `1,531★`, `orangehrm` `1,164★`, `iHRIS` `41★` | 🔴 **GPL-3.0 / LGPL-2.1 / GPL-3.0 / LGPL-3.0** | HR vendors + a health-workforce NGO | 🔴 none |
| Deployment / timetable / cover | `TimefoldAI/timefold-solver` `1,886★`, `UniTime/unitime` `365★` | 🟢 **Apache-2.0** `11,358 B` / `11,357 B` | **a solver vendor + Apereo** | 🔴 none |
| CPD evidence ledger | `yetanalytics/lrsql` `144★` | 🟢 Apache-2.0 `11,357 B` `c71d239df917` | an xAPI vendor | 🔴 none |
| Portable teacher credential | `digitalcredentials/learner-credential-wallet` `91★`, `1EdTech/openbadges-validator-core` `61★` | 🟢 **MIT** `1,092 B` / **Apache-2.0** `13,185 B` | **MIT's DCC + a standards body** | 🔴 none |

🔴 **Eleven layers, every one with an adoptable or at least readable implementation, and not one agent on any of them.** This is `T84`'s shape and `965-F*`'s shape in a third plane: the sector opens its systems of record and does not open — or build — the agents.

### `975-F2` ⚫ The agent nils, with the queries written down so nobody re-buys them

All run against `search/repositories` on `2026-11-29`. ⚠️ **Query length is itself an instrument defect — see `975-F3`** — so every query here is ≤3 tokens plus qualifiers.

| Query | `total_count` | What the rows actually were |
|---|---|---|
| `teacher payroll` | **71** | 🔴 **0 rows above 2★.** Entirely personal and coursework repositories |
| `teacher registry` | **51** | One row above 2★: `Simone-Alghisi/school-registry-web-app` `4★`, coursework, last pushed 2021 |
| `teacher licensure` | **13** | No row at any usable scale |
| `teacher recruitment stars:>5` | **3** | Only `DFE-Digital/bat-design-history` `13★` is real — and it is a *design history*, not a service |
| `teacher evaluation stars:>5` | **22** | 🔴 See `975-F4`: the top rows are tools to **auto-submit** teaching-evaluation questionnaires |
| `substitute teacher` | **223** | No staffing or cover-assignment system located |
| `user:DFE-Digital assistant` | **0** | The ministry with 516 MIT repositories publishes no assistant |
| `user:DFE-Digital chat` | **0** | — |

### `975-F3` 🔴 A long query returns a true zero: `search/repositories` matches **name, description and topics**, not README

`HRIS human resources information system stars:>50` → **`total_count: 0`**. `HRIS stars:>100` → **7 rows**, including `frappe/hrms` at **9,134★** and `horilla/horilla-hr` at **1,531★**. `employee rostering shift scheduling solver stars:>100` → **0**; the solvers exist and are shelved above.

🟢 **The rule, for every future pass: `search/repositories` ANDs its terms over name + description + topics only. Six words will return zero against a populated plane. Keep queries to ≤3 content tokens and vary them, and never record a long-query zero as an absence.** 🔵 This is a fourth shape for `T90`'s false-absence family, and it is the cheapest one to trip — it looks exactly like a careful, specific search.

### `975-F4` ⚫ The most-starred repository matching an administrative term is a tool for **evading** that process

`teacher evaluation stars:>5` top rows: `fondoger/buaa-teacher-evaluation` `31★`, `Lentinel/DUT_TeacherEvaluation_Auto_Submit_Tool` `29★`, `IrisUntainted/BUAA-Teacher-Evaluation` `23★` — **scripts that auto-complete the mandatory teaching-evaluation questionnaire at Chinese universities.** The institution's appraisal instrument has an open-source ecosystem, and all of it is on the students' side of the process.

🔵 **This is the second measured instance of one pattern.** `p966` found the most-starred repository named "financial aid" was `abdelrahmaan/Financial-aid-on-coursera-` `653★`, **a form letter asking a MOOC for a discount.** Two planes, two passes, same structure. Filed as `T97`. 🟢 **Operational consequence: in this industry a keyword search ranked by stars finds the *evasion* tier before the *administration* tier, so stars are an actively misleading sort order for an administrative plane.**

### `975-F5` 🟡 Real agent rows found this pass — none of them touch the workforce

Shelved because they are byte-verified and current, with the plane mismatch stated so nobody counts them as workforce coverage.

| Agent / bridge | Grant, read as served bytes | Branch · file | What it is |
|---|---|---|---|
| https://github.com/HKUDS/DeepTutor `64,278★` | 🟢 **Apache-2.0** `11,408 B` `cd2f54e1e506` | `main` · `LICENSE` | Lifelong personalised tutoring, HKU Data Science lab. Surfaced on GitHub Trending `2026-10-30`; pushed `2026-11-29`. 🔵 Ships `THIRD_PARTY_NOTICES.md` `5,165 B` `d59dc01b43d1` — a notice file that is *not* a grant, and the only one on this shelf that distinguishes the two |
| https://github.com/GarethManning/education-agent-skills `1,051★` | 🔴 **CC-BY-SA-4.0** `1,230 B` `f952182df4eb` — API says `NOASSERTION` | `main` · `LICENSE` | 165 skills for teachers and school leaders. **See `975-F6`: this is a *content* licence with a ShareAlike obligation, on the repository shape a studio is most likely to fork** |
| https://github.com/boyuchengz/canvas-mcp `90★` | 🟢 **MIT** `1,072 B` `4450dee7f762` | `main` · `LICENSE` | Canvas LMS MCP server |
| https://github.com/RohanMuppa/brightspace-mcp-server `70★` | 🟢 **MIT** `1,068 B` `047079fbd491` | `main` · `LICENSE` | D2L Brightspace MCP server; pushed `2026-11-29` |
| https://github.com/chrisryugj/schoolinfo-mcp `51★` | 🟡 **MIT** `1,067 B` `af5f2aced9ce` **for the code only** | `main` · `LICENSE` | Korean school-disclosure MCP server. 🔴 **Do not ship — see `975-F6`** |
| https://github.com/1alexandrer/moodle-mcp `18★` | 🟢 **MIT** `1,074 B` `ecc232c0b2aa` | `master` · `LICENSE` | Moodle MCP server |

🔵 **All six are class `T30` per-institution LMS bridges or student-facing tutors.** They are composable *into* a workforce product (a CPD assistant needs the LMS bridge) but none of them is workforce software.

### `975-F6` 🔴 Two grants that a permissive pipeline will read wrongly, and one of them is not open source at all

1. 🔴 **`workforce-data-initiative/skills-ml` `178★` is NOT OPEN SOURCE, and it is the most-starred skills-taxonomy library in the plane.** `LICENSE.md`, `1,976 B` `2cc582006b14`, byte-read in full. It opens *"BY DOWNLOADING skills-ml PROGRAM YOU AGREE TO THE FOLLOWING TERMS OF USE"* and grants permission *"for **educational and not-for-profit research purposes**"*, then states: *"For the avoidance of doubt, educational and not-for-profit research purposes **excludes any service or part of selling a service** that uses the Program."* Commercial licence via the University of Chicago's Polsky Center. 🔴 **This is disqualifying for Globant specifically, because Globant sells services.** 🟢 The API said `NOASSERTION` and **the API was right** — the inverse of `966-F4`'s false negative. ⚠️ **The trap is human, not mechanical:** the sentence *"Permission to use, copy, modify, and distribute this software … is hereby granted"* is BSD-shaped, and the exclusion is three clauses later in the same block. `T75` with the restriction moved into the grant sentence itself.
2. 🔴 **`chrisryugj/schoolinfo-mcp`'s scope limitation is written only in Korean.** `LICENSE` is clean MIT. The `NOTICE` (`1,962 B` `064dd1b88e28`) states — in Korean — that *"the MIT licence of this repository applies to code written by the author. It does not apply to the data below"*, and then scopes out: 학교알리미 school-disclosure data (**공공누리 제1유형**, KOGL Type 1, attribution required); the **NEIS** academic calendar under portal terms where *"the authentication key may be used only by the member to whom it was issued"*; and `src/admission.json`, recommended-subject data restructured from 47 universities' publications, where *"the MIT licence of this repository does not apply to that data."* 🔴 **Operational consequence: the MCP server cannot be shipped to a client as-is — the API key is non-transferable and the data payload is third-party.** 🟢 **And the finding that generalises: a licence pipeline keyed on English text reads `LICENSE` = MIT, `1,067 B`, clean, and ships it.** Filed as `T96`.

## The assignment mechanism — the agent tier is a measured nil, added `p978`

🔵 **Plane:** the function that turns ranked preferences + priorities + a tie-break into school seats. Measured `2026-11-30T11:38Z`–`12:12Z`. Chosen by word-boundary probe before any web search (`admissions` **174** hits vs `Gale-Shapley` **0**, `strategy-proof` **0**, `Boston mechanism` **0**, `seat allocation` **0**).

🔴 **There are no rows to add to this file for this plane, and that is the finding.** `school choice assistant LLM preference` returns **0** repositories; `sistema admision escolar chile` **0**; `RTE admission lottery` **0**; `school admission agent LLM` **1** (0★, unlicensed). Per this base's standing rule, **fewer real rows beat padding** — so the table below is the two artefacts that exist, both refused, stated with the reason.

| Repo | ★ | Pushed | Licence (10 paths probed) | Verdict |
|---|---|---|---|---|
| [BennedictQuanTon/BKAi-Multi-Agent-Admissions-Counseling-System](https://github.com/BennedictQuanTon/BKAi-Multi-Agent-Admissions-Counseling-System) | 5 | 2026-10-20 | 🔴 **none** | **Refused — no grant.** The only multi-agent admissions system found. Counselling, not assignment: nothing in it knows the mechanism its advice will be executed against |
| [KlausKUEKOU/llm-matching](https://github.com/KlausKUEKOU/llm-matching) | 0 | 2026-11-09 | 🔴 **none** | **Refused — no grant.** *"Preference elicitation from letters + deferred acceptance vs direct LLM assignment, scored on stability"* — precisely the right experiment, built three weeks before this window, unlicensed |

🔴🔴 **Before composing any agent into an admissions engagement, read this.** The highest-starred admissions artefact in this knowledge base is `alchaincyf/zhangxuefeng-skill` (**10,732★**), which `p927` filed as *"admissions-advisory reasoning with no data under it."* Every agent in this category emits **strategic ranking advice**, and the correctness of that advice **inverts with the mechanism**:

- Under **deferred acceptance**, truthful ranking is optimal — the mechanism is strategy-proof.
- Under the **Boston / immediate-acceptance** mechanism it is not: ranking an oversubscribed school *second* forfeits a seat that ranking it *first* would have won (NBER **w11965**; Boston abandoned the mechanism in 2005 for exactly this reason).

🔵 And two traps that defeat the obvious fix: the mechanism **cannot be inferred from the application form** (Amsterdam ran adaptive Boston → DA-MTB → DA-STB → RSD/DA-STD across one decade behind an unchanged ranked-list UI, with sources disagreeing today), and **"it is DA" does not imply strategy-proof** (Amsterdam's placement guarantee breaks the property while leaving the name intact). 🟢 **Strategy-proofness belongs to the whole system — mechanism + tie-break + priorities + fallback — never to the algorithm's name.** `compose/patterns.md` **`P512`** is the only safe composition: mechanism declared as a required input, and refusal to rank when it is absent.

🟢 **Where the agent belongs instead — authority-side, not family-side:** cycle simulation under alternative mechanisms (`Tekdirfan/Matching-Algorithms`, MIT, is the only permissive repo holding Boston *and* DA in one tree), congestion/risk reporting about supply rather than ranking, and post-hoc explanation of a completed assignment. All three are outside the `978-A2` liability; the family-facing ranker is inside it and is EU AI Act Annex III high-risk besides.

---

## `p979` — The school-meal plane: seven real agents, none of them operational, and two that look real and are catalogue output

⏱️ **Measurement window `2026-11-30T18:41Z` – `2026-11-30T18:51Z`.** Every ★, `pushed_at`, commit count and licence byte-read below was taken inside it. Nothing on this page was carried over from an earlier pass.

🔵 **Plane: the school meal as an operation** — entitlement, menu, nutrient compliance, procurement, kitchen dispatch, allergen evidence, waste. Chosen by a bounded word-boundary probe of the eight live files **before any web search**: `school meal` **1**, `canteen` **4**, `nutrition` **7**, `preschool` **9**, `kindergarten` **13** — against `assessment` **936**, `attendance` **121** and `admissions` **174**. The base held 229,533 lines about teaching children and one incidental line about feeding them.

### `979-F1`…`979-F7` — The agent shelf, byte-verified
Every row: root grant streamed with `curl -o` (never command substitution — `p975`/T94), length and `sha256` first 12.

| # | Repo | Licence (grant file · bytes · `sha256`) | ★ | Pushed | What it actually does |
|---|---|---|---|---|---|
| `979-F1` | [deadletterq/mcp-opennutrition](https://github.com/deadletterq/mcp-opennutrition) | 🟢 **MIT** · `main/LICENSE` · 1,056 B · `1126322e2cc8` | 216 | 2026-11-02 | MCP server over the OpenNutrition food database. The largest-starred food-data agent surface in any licence; read it as the nutrient-lookup tool a menu agent calls |
| `979-F2` | [plemio/ciqual-mcp](https://github.com/plemio/ciqual-mcp) | 🟢 **MIT** · `master/LICENSE` · 1,069 B · `55400b6aff88` | 9 | 2026-08-07 | MCP over **ANSES CIQUAL**, the French national food-composition table. The only agent in this shelf wired to a *state* nutrient reference — the EMEA menu-compliance primitive |
| `979-F3` | [akutishevsky/nutrition-mcp](https://github.com/akutishevsky/nutrition-mcp) | 🟢 **MIT** · `main/LICENSE` · 1,075 B · `60b869008a45` | 108 | 2026-11-26 | Remote MCP for meal logging and macro tracking. Personal-health framing, but the tool surface (log a meal → aggregate nutrients) is the same one a canteen needs |
| `979-F4` | [gorshunovr/arbor-guardian](https://github.com/gorshunovr/arbor-guardian) | 🟢 **MIT** · `main/LICENSE` · 1,072 B · `663215f025fb` | 0 | 2026-11-29 | Python-stdlib CLI **and agent skill** (`SKILL.md`) over the **Arbor UK** guardian portal: reads **meal-account spend by week**, invoices, top-ups and (experimental) **meal choices**. 11 commits / 2 authors, 2026-10-06 → 2026-11-29 |
| `979-F5` | [migueljulve/haccp-compliance-rag](https://github.com/migueljulve/haccp-compliance-rag) | 🟢 **MIT** · `main/LICENSE` · 1,068 B · `f63bbdae25bd` | 1 | 2026-08-17 | RAG over food-safety law, grounded in a corpus checked into the repo: eCFR **21 CFR 120/123**, the FSIS HACCP guidebook and **Codex CXC 1-1969**. 28 commits / 1 author |
| `979-F6` | [rldiao/mealie-mcp-server](https://github.com/rldiao/mealie-mcp-server) | 🟢 **MIT** · `main/LICENSE` · 1,068 B · `6b0d809b2401` | 169 | 2026-11-28 | MCP exposing a **Mealie** instance (recipes, meal plans, shopping lists) to an agent. The LMS/MCP pattern of this base's fact 1, applied to a kitchen |
| `979-F7` | [andrewdefilippis/my-school-menus](https://github.com/andrewdefilippis/my-school-menus) | 🟢 **MIT** · `main/LICENSE` · 1,077 B · `c3640779bb15` | 5 | 2026-11-28 | Pulls published school menus out of **Health-e Pro / My School Menus** and emits iCalendar. Not an agent — it is the *evidence* that US K-12 menu data is vendor-held and has to be scraped back out |

🔴 **What is missing is the whole operational middle.** Not one of the seven decides a portion, costs a menu against a budget, checks a dish against a nutrient standard, forecasts covers, or clears an allergen. Three are nutrient lookups, one is a recipe bridge, one is a parent-portal reader, one is a law-RAG, one is a scraper. The agent that a school-feeding authority would actually buy does not exist in any licence, in any region — which is **the twelfth consecutive plane** on which this base has found the substrate written and the agent absent (`p965` T85, `p966` 966-F1, `p975` T93).

### `979-A1` 🔴 The two "school meal agents" that exist are catalogue output, and every mechanical test says they are real
`school meal agent` returns **5** repositories worldwide. Two are on-plane, MIT, byte-clean and recent — and neither is a starting point.

| Repo | Licence (bytes · `sha256`) | ★ | Pushed | History | Why it is not shelf |
|---|---|---|---|---|---|
| [sbdnakashima/agentic-star-school-meal-allergen-check-agent](https://github.com/sbdnakashima/agentic-star-school-meal-allergen-check-agent) | **MIT** · 1,074 B · `134983626184` | 0 | 2026-09-25 | **1 commit / 1 author** | README headline is a catalogue id: *"**EDU-C2-053** — School Meal Allergen Evidence-Deficiency Router"* |
| [genkidesu7/agentic-star-school-meal-allergen-evidence-deficiency-router-agent](https://github.com/genkidesu7/agentic-star-school-meal-allergen-evidence-deficiency-router-agent) | **MIT** · 1,071 B · `e74683d915ae` | 0 | 2026-09-23 | **1 commit / 1 author** | *"**EDU-C2-072** — School Meal Allergen Evidence-Deficiency Router"*, and states outright: *"an agent template built with the **AGENTIC STAR** development platform… intended to be taken as a starting point"* |

🟡 **Two unrelated personal accounts, two days apart, published the same titled agent with the same skeleton** (`config/agent.yaml`, `src/graph/`, `src/nodes/`, `docs/02_design.md`, `docs/03_test_spec.md`), differing catalogue ids, 35 and 50 files, one commit each. A third repo on this plane has the same fingerprint: `codesphere-u/schoolmeal-opt` (MIT, 1,116 B `787081917c24`, FAO/WFP RDA verifier + two-phase simplex, full CI and issue templates) was **created and pushed 7 seconds apart** — `created_at 2026-11-26T00:03:34Z`, `pushed_at 2026-11-26T00:03:41Z` — and has 1 commit / 1 author.

🔵 **The discriminator, and it is mechanical:** commit count, distinct author count, and `created_at ≈ pushed_at`, measured on a **blobless clone with no `--depth`**. See `intel/trends.md` **T105** — a `--depth 1` clone reports `commits=1` for *every* repository, which is the instrument defect that made this population invisible to my own first measurement. The same gate re-scored the four repositories it was built to doubt: `BiteTracker-ML` **50 commits / 3 authors**, `arbor-guardian` **11 / 2**, `haccp-compliance-rag` **28 / 1**, and `DFE-Digital/eligibility-checking-engine` **2,422 commits / 30 authors**.

### `979-A2` 🔵 The only agents on this plane are allergen agents, and the only dated statutory duty on this plane is an allergen duty
England's new statutory school-allergy guidance (widely called **Benedict's Law**) takes effect **1 September 2026**, requiring whole-school allergy policies, trained catering staff and cross-checking supplier labels against the school's **allergen matrix** — on top of **Natasha's Law** (PPDS labelling, in force since October 2021), which already reaches school kitchens and canteens. The template authors aimed at the right target. Nobody has shipped it. `compose/patterns.md` **P517** is the build, and it refuses to clear a dish.

## `p983` — The home-to-school journey: the statutory layer exists in code, every piece of it is ungranted, and the only permissive eligibility artefact was published by a government that was not talking about schools

⏱️ **Measurement window `2026-12-01T06:05Z` – `2026-12-01T06:49Z`.** All ★, forks, `pushed_at`, `created_at` and licence byte-reads taken inside it. Frontmatter and commit date are the same day.

🔵 **Plane: the home-to-school journey as a statutory operation** — entitlement and eligibility, walking-distance measurement, route and vehicle assignment, shared-vehicle planning, driver supply, safety evidence. Chosen by a word-boundary census of the eight live files **before any web search**, against a corpus of 186,525 lines: `home-to-school` **0**, `home to school` **0**, `pupil transport` **0**, `transport eligib` **0**, `walking distance` **0**, `stop-arm` **0**, `Clean School Bus` **0**, `carpool` **0**, `crossing guard` **0**, `isochrone` **0**, `bell time` **0**, `Caminho da Escola` **0**, `bus route` **1**, `telematics` **1**, `GTFS` **2**, `school transport` **4**, `school bus` **5**.

🟡 **What was NOT virgin, and is declared so rather than resold as new:** the *solver and geocoding substrate* is already in this base — `Timefold` **71**, `OR-Tools` **41**, `OSRM` **15**, `Valhalla` **13**, `OptaPlanner` **12**, `VROOM` **9**, `GraphHopper` **7**, `geocod` **13**. Those arrived through the timetabling planes. This pass does not re-discover them; it measures what sits *between* them and a statutory duty.

🟡 **Two anchors looked non-zero and were not.** `508B` returned **4** and every one is hex inside a published `sha256` fixture, not the statute — the same substring trap as `IMO`/`port` in the travel base. `PNATE` returned **2** and both are one incidental line inside a Brazilian FNDE data repo listing transfer types; the programme has never been a plane here.

### `983-A1` 🔴 The agent tier, with the queries that produced it
| Query | Total | What actually came back |
|---|---|---|
| `school transport agent` | **3** | A Dutch `SKILL.md` bundle, a 2019 university shuttle, an MCP server for neighbourhood data. **Nothing operational.** |
| `school bus agent` | **12** | 🔴 Top result **by stars (230★)** is [`danderfer/Comp_Sci_Sem_2`](https://github.com/danderfer/Comp_Sci_Sem_2) — **the Bee Movie script**, 33.9 MB, created 2022-06-07. See `983-A4`. |
| `home to school transport` | **12** | Three genuinely on-plane (`983-A2`), all ungranted |
| `transport eligibility` | **18** | One permissive artefact and it is a national government's, for public-transport social fares, not schools (`983-A3`) |
| `pupil transport` | **4** | Nothing deliverable |
| `school bus electrification` | **4** | Nothing deliverable |

For contrast, inside the same window: `school bus tracking` **676** and `transporte escolar` **436**. The plane is not unpopulated — it is populated almost entirely by coursework CRUD trackers, and empty exactly where a statutory duty attaches.

### `983-A2` 🔴 The three repositories that do the statutory work — and the licence result is unanimous
| Repo | What it does | Licence (root, 2 branches × 4 names) | ★ | Created | Pushed |
|---|---|---|---|---|---|
| [`gingermuaz/home-to-school`](https://github.com/gingermuaz/home-to-school) | **"Route planner for SEND home-to-school transport: works out which pupils can share a vehicle"** — the exact lever ADEPT published in April 2026 | 🔴 **NO GRANT** — no `LICENSE`/`LICENSE.md`/`LICENSE.txt`/`COPYING` on `main` or `master` | 0 | **2026-11-28** | **2026-11-29** |
| [`Scipio94/LEA-Transportation-Milage-Project`](https://github.com/Scipio94/LEA-Transportation-Milage-Project) | Walking distance from a pupil's home address — the s508B measurement itself, via the Google Maps API | 🔴 **NO GRANT** | 1 | — | 2026-04-08 |
| [`Khyu21/municipal-transport-eligibility-system`](https://github.com/Khyu21/municipal-transport-eligibility-system) | Determines citizen eligibility for municipal transport assistance | 🔴 **NO GRANT** | 1 | — | 2026-06-07 |

🔴 **Three for three.** The code that touches the entitlement decision is the code with no licence on it. `gingermuaz/home-to-school` is the sharpest single artefact of this pass: **415 KB, created three days before the window, zero stars, and no grant** — somebody built the shared-vehicle planner that England's county-council best practice asks for, last week, and did not license it. It is not adoptable and it is not noise; it is demand with no grant attached.

### `983-A3` 🟢 The one permissive eligibility artefact in the window — and it is not about schools
| Repo | Licence (byte-read) | ★ | Pushed | What it is |
|---|---|---|---|---|
| [`betagouv/tous-a-bord-data`](https://github.com/betagouv/tous-a-bord-data) | 🟢 **Apache-2.0** · 11,324 B · `sha256 50e6751797c5` | 2 | 2025-06-27 | **French government** (`betagouv`) dataset of *eligibility criteria for social public-transport fares* |

This **refines, and does not break,** the pattern healthcare `c16` opened and travel `c18` qualified — *whoever publishes the norm licenses it properly*. Here a state **does** publish eligibility criteria, permissively, as data. It is simply a transport ministry publishing transport fares. **No education authority in the window publishes its home-to-school eligibility rules as licensed data** — and in England those rules are statutory, national, and identical across 150+ authorities. The pattern holds; the gap is that the obligated publisher is the one who has not published.

### `983-A4` 🟡 The collision, measured so the next pass does not pay for it again
`school bus agent` → **12**, and the top result by stars is the **Bee Movie script** (230★, 43 forks). Others in the same leg: a COVID-19 agent-based bus simulation, a 2020 bus-delay form, a business-profile app matched on "business". The single on-plane item in that leg, [`shanshanhli-oss/Holly-bus-agent`](https://github.com/shanshanhli-oss/Holly-bus-agent) ("automated bus reminder for school run"), is **0★ and ungranted**. In GitHub search, `agent` on this plane retrieves agent-*based simulation* and the word *business*, not LLM agents.

## The attendance-duty agent layer — added `p987` (pase 20)

🔴 **`p987` (2026-12-01) — the plane of school attendance as a *legal duty*, and the compliance-side agent layer is nil while the *evasion*-side agent layer is MIT, maintained and works.** `absenteeism agent LLM` → **1** repository on earth. `school attendance register compliance` → **0**. But `attendance agent` → **739**, and the token retrieves three populations that are not the duty: workforce time-clocks, biometric hardware, and — the finding — **agents built to defeat the attendance record**. See `agents/trending.md` `987-A1` and `compose/patterns.md` `P525`–`P528`.

🟡 **This is not a substring trap and `\b` does not filter it.** `automotive` c19 named *metaphor appropriation* (vehicle-recorder vocabulary borrowed by AI-agent observability); this is its adversarial inverse — the best-maintained agents on this plane's own search term exist to **falsify** the record the duty requires. It is filterable only by reading the description, which means it cannot be automated out of a repository census.

### `987-A1` 🟢 Seven new agent-layer rows, all byte-read, all URLs resolved by `git ls-remote`

All ten licence digests in this leg are **new to this corpus** (`grep -F` over the 294,519-line live corpus → 0 prior sightings each). Bytes are the **served** bytes: measured from a file on disk, never from a shell capture — see `987-A3`.

| Agent | Repo | Licence (byte-read) | Bytes · `sha256₁₂` | ★ | Last push | What it does | Origin |
|---|---|---|---|---|---|---|---|
| **Zooza MCP** | https://github.com/zooza-dev/zooza-mcp-server | **MIT** — *"Copyright (c) 2026 Zooza"* | 1,062 · `9d5c3f52801d` | 6 | 2026-11-30 | MCP server over a class-management platform: natural-language scheduling **and attendance**. The only MCP server located that exposes attendance as a tool surface rather than a report | EMEA — Slovakia |
| **Kicksite MCP** | https://github.com/sanjibani/kicksite-mcp | **MIT** | 1,075 · `a50e55547653` | 1 | 2026-09-15 | MCP server over a school-management API (attendance, enrolment, billing). Same author also published `procare-mcp` for a childcare platform | Global |
| **community-early-warning** | https://github.com/dyl-amnkwh/community-early-warning | **MIT** | 1,072 · `52f0addc2946` | 0 | 2026-11-23 | Tests whether **community context** improves school-level early-warning prediction, across 229 DC schools. The only repo in the leg that treats the *denominator's* context as a variable rather than a feature | NA — Washington DC |
| **Student-Dropout-Prediction** | https://github.com/shirish1357/Student-Dropout-Prediction | **MIT** | 1,064 · `ca6ee3036783` | 1 | 2026-01-20 | Early-warning classifier presented as a student-success service | APAC — India |
| **staged dropout predictor** | https://github.com/divyan-k/Student-dropout-prediction | **MIT** | 1,072 · `0ee3f32bf4dd` | 0 | 2026-11-23 | **Staged** prediction — at admission, after semester 1, after semester 2 — served as a Flask app with a REST API, and it explains its output. The most product-shaped of the EWS tier | Global |
| **explainable dropout risk** | https://github.com/carlcabalsi/Student-Dropout-Risk-Early-Warning-System | **MIT** | 1,068 · `dc1861d56ac5` | 0 | 2026-10-10 | Academic + mental-health + lifestyle indicators, explainable ML. Its own results name **attendance percentage among the strongest predictors** | Global |
| **Student-early-warning-system** | https://github.com/ABHIGYA-RAI/Student-early-warning-system | **MIT** | 1,065 · `d14701a4d25c` | 0 | 2026-12-01 | General dropout-prevention early-warning system; pushed during this window | APAC — India |

🔵 **MIT across these seven: seven repositories, six distinct byte counts, seven distinct digests** — and a **same-size/different-hash pair** at 1,072 B (`52f0addc2946` vs `0ee3f32bf4dd`), differing only in holder and year. This is the fourth sighting of that pair-class in this fleet. **Neither the SPDX label nor the byte count identifies a grant.**

### `987-A2` 🔴 Named and deliberately **NOT** tabled above — the agents that falsify the record

These are real, MIT, and maintained. They are listed so that a census does not rediscover them as compliance tooling, and they are **not** building blocks for any engagement on this plane.

- https://github.com/code-with-idrees/Google-Meet-AI-Attendence-Agent — **MIT**, 1,063 B · `545f85f88c0c`, **10★**, pushed 2026-03-13. *"Autonomous AI agent that joins Google Meet classes, marks attendance."*
- https://github.com/MutantCoder123/Ghost-System — **MIT**, 1,077 B · `168566aa2a4b`, 3★, pushed 2026-01-21. *"Automate your attendance. This agent uses an LLM to scroll, click…"*
- https://github.com/patrickschiller/openclockwork — **Apache-2.0**, 11,312 B · `982d22aec197`, 18★, pushed 2026-11-23. Genuine and well-kept, but it is **workforce** time-and-attendance, not a pupil register. The top `attendance agent` result by stars that is neither a fake nor a face-recognition rig.

🔴 **`dssg/student-early-warning` remains the plane's most-starred early-warning repository (70★) and remains NOT deliverable.** This base already adjudicated it; this pass **reproduces** the fixture rather than claiming it: `master/LICENSE`, **2,069 B · `11f9627267d7`**, a University of Chicago grant limited to *"academic research or other not-for-profit scholarly purposes"* which *"excludes any service or part of selling a service that uses the Program."* 🟡 **No change date exists** — unlike `automotive` c19's BSL-1.1 find (non-commercial until 2036, then MIT), this grant **never converts**. It is the strongest field-of-use restriction this fleet has recorded.

### `987-A3` 🟡 An instrument defect this pass committed and caught before publishing

The first probe reported `dssg/student-early-warning` at **2,068 B / `df2f17a33b4b`** — one byte short of this base's published **2,069 B / `11f9627267d7`**. The cause was `$(curl …)` command substitution, which **strips trailing newlines**; this is exactly the class `p941`/`p942` swept 3,745 published fixtures to close. 🟢 **The base's fixture was right and the new instrument was wrong.** Every digest in this pass was re-measured from a file on disk with `wc -c` and `sha256sum`, and the ten new digests above are post-correction. 🔵 The lesson is narrow and worth keeping: **a licence probe must never read its payload through a shell capture.**

## The language-access duty: the agent that speaks to the family — added `p988` (pase 21)

🔵 **Plane:** the school's duty toward the multilingual learner **and** toward the parent who does not read the school's language. Two halves, both statutory: *identify and assess* (home-language survey → annual proficiency assessment → programme placement → reclassification) and *communicate* (translated notices, interpreters at IEP and disciplinary meetings, enrolment). Measured `2026-12-02`. Virgin by word-boundary census over 187,280 lines before searching — `English learner` 0, `EAL` 0, `ELL` 0, `Title III` 0, `bilingual education` 0, `home language survey` 0, `translated notice` 0, `LibreTranslate` 0, `XLIFF` 0.

### `988-T1` 🟢 Ten agent rows for the shelf — all URLs resolved by `git ls-remote`, all grants read as bytes

| Agent | ★ | Pushed | Grant (bytes, `sha256`) | Use in a deliverable |
|---|---|---|---|---|
| [`machinelearningZH/simply-simplify-language`](https://github.com/machinelearningZH/simply-simplify-language) | 51 | `2026-11-18` | 🟢 MIT `1,159 B` `53a4fb0911d6` | **Yes, including closed.** Government-published (Canton of Zurich). The plain-language half of the duty. |
| [`danyuchn/iso-24495-skill`](https://github.com/danyuchn/iso-24495-skill) | 166 | `2026-08-13` | 🟢 MIT `1,075 B` `d3c674e85920` | **Yes.** ISO 24495-1 as an agent skill — makes "readable" an auditable standard, not an opinion. |
| [`andrewyng/translation-agent`](https://github.com/andrewyng/translation-agent) | 5,816 | `2024-08-04` | 🟢 MIT `1,066 B` `7d5351e06f58` | **Yes, as a pattern.** Reflection loop. Unpushed 2 y 4 m — copy the three prompts, do not take the dependency. |
| [`chaosen315/AIwork4translator`](https://github.com/chaosen315/AIwork4translator) | 21 | `2026-11-01` | 🟢 MIT `1,067 B` `a43420ac9302` | **Yes.** Glossary-constrained translation: the control that keeps one statutory term one word across every notice. |
| [`krillinai/OpenCreator`](https://github.com/krillinai/OpenCreator) | 14,634 | `2026-11-30` | 🟢 Apache-2.0 `11,358 B` `cfc7749b96f6` | **Yes.** Video/audio translation + dubbing, 120+ languages — the *recorded* notice and the parent meeting replay. |
| [`sioaeko/NLLB_translator`](https://github.com/sioaeko/NLLB_translator) | 19 | `2026-10-15` | 🟡 MIT `1,064 B` `1073b1472aa4` | **Code yes, engines separately.** Multi-engine router; the MIT covers the wrapper only. |
| [`xunbu/docutranslate`](https://github.com/xunbu/docutranslate) | 1,391 | `2026-11-25` | 🟡 MPL-2.0 `16,725 B` `86cf9656479f` | **Yes with care.** File-level copyleft: modified files stay open, the rest of the product does not. Handles `pdf/docx/epub/srt`. |
| [`hydropix/TranslateBooksWithLLMs`](https://github.com/hydropix/TranslateBooksWithLLMs) | 2,643 | `2026-11-27` | 🟡 AGPL-3.0 `34,523 B` `0d96a4ff68ad` | **Internal tool only.** AGPL reaches across the network: fatal for a hosted client deliverable. |
| [`The-Burnes-Center/a-iep`](https://github.com/The-Burnes-Center/a-iep) | 3 | `2026-11-23` | 🔴 **CC BY-NC 4.0** `22,335 B` `3339a5459e05` | **No — non-commercial.** The only IEP-explainer agent on earth. Read it as a **design reference**; the grant forbids the engagement. |
| [`taku629/school-notice-decoder`](https://github.com/taku629/school-notice-decoder) | 0 | `2026-11-09` | 🔴 **none** (triple-proven) | **No — ungranted.** The only purpose-built school-notice agent found. OCR → masking → on-device EN→ES. Study it, do not fork it. |

### `988-T2` 🔴 The two agents that sit exactly on the duty are the two Globant cannot ship

Of ten rows, the **eight** that are usable are *general-purpose* translation and simplification tooling. The **two** that were built for this duty specifically — explaining an IEP to a parent (`a-iep`) and decoding a school notice (`school-notice-decoder`) — are **CC BY-NC** and **ungranted**. That is the plane's whole shape in one sentence: the substrate is permissive and abundant; the duty-specific layer is one non-commercial research application and one unlicensed 0★ prototype.

🔵 `a-iep` is worth reading closely anyway: its README documents an **OpenAI + Mistral** pipeline (§ *"Analyze (75%): an OpenAI model writes the summary and pulls out the sections and abbreviations"*) and asserts *"Our AI providers do not train on this data."* For special-education records that is a **processor** question before it is a translation question — and it is the clause a Globant SOW must answer, whoever builds the agent.

### `988-T3` 🔴 The duty requires *competent* translation, which is why the agent is not the deliverable

Under Title VI and *Lau v. Nichols* (1974), with the EEOA at `§1703(f)`, US schools must take affirmative steps so that limited-English-proficient students can participate meaningfully; the **January 2015** joint DOJ/ED *Dear Colleague Letter* on EL students and LEP parents sets out ten compliance areas, one of which is giving LEP parents information **"in a language they understand."** Montana's OPI republishes an **OSEP** note specifically on *IEP translation*, so the document in `a-iep` is the document the federal guidance names.

🔴 **The boundary this implies is sharper than on any plane in this base.** The duty is not discharged by *producing text in the right language* — it is discharged by **competent** translation and **qualified** interpretation. A machine-translated special-education notice is simultaneously *compliant-looking* and *potentially a breach*, and the breach is invisible to the school precisely because nobody in the building reads the output language. So:

- 🟢 **The agent drafts, segments, pre-translates, enforces the glossary, flags the untranslatable, and routes.**
- 🔴 **A qualified human certifies.** The signature on a notice of IEP meeting, a disciplinary notice or a reclassification decision is an act with a deadline and a legal consequence, exactly as `p985` concluded for court filing. The agent's deliverable is a **certified-ready draft plus an audit trail of what the machine did**, never the sent notice.
- 🟡 **The audit trail is the product.** Which engine, which model version, which glossary revision, which human reviewed it, when. That artefact does not exist in any repository measured on this plane, in any region.

🔵 **Source grade.** The repository facts above (stars, forks, pushes, licence bytes, `sha256`) are **primary** — `github.com` and `raw.githubusercontent.com` resolve. Every legal date and every statistic is **secondary**: `www2.ed.gov` and `ncela.ed.gov` return HTTP `000` through this session's proxy, and `huggingface.co` is unreachable on both channels, so **no model-weight licence was read this pass**. One live caveat carried from the secondary sources and *not* resolved: a 2025 advocacy FAQ places the 2015 letter alongside a **March 2025 executive order designating English the official language**, so the current federal posture on this duty should be re-read from `ed.gov` before any US engagement relies on it — this base could not reach it.

---

## `2026-12-03` (p1006) — El plano del **derecho a matricular a un extranjero**: el deber es de la institución y todo el código es del estudiante

**Censo ancla CASE-SENSITIVE corrido ANTES de cualquier búsqueda**, sobre 187.786 líneas de esta KB: `SEVIS` 0 · `SEVP` 0 · `I-20` 0 · `DS-2019` 0 · `CRICOS` 0 · `ESOS` 0 · `PRISMS` 0 · `sponsor licence` 0 · `DLI` 0 · `study permit` 0 · `student visa` 0 · `provincial attestation` 0 · `Confirmation of Acceptance` 0 · `Basic Compliance Assessment` 0 · `ENIC-NARIC` 0 · `Lisbon Recognition` 0 · `credential evaluation` 0.

**Ruido medido y descartado antes de llamar virgen al plano** (la lección de `988-A2` y de retail 23): `CAS` daba 28 y **es Apereo CAS**, el SSO de Moodle/JVM/PHP; `Tier 4` daba 11 y **son las etiquetas de tier de esta propia KB**; `licensure` daba 17 y **es licenciatura docente**, el plano de empleo docente ya tomado. Ninguno pertenece a este plano.

### El tier de agentes, medido

Doce repos vivos (`git ls-remote` al momento de publicar, 0 muertos). Estrellas/forks/fechas por `search/repositories` con el calificador `repo:`; licencias **leídas por bytes** con `sha256`.

| Repo | ★/forks | Licencia (bytes · sha256) | Creado | Último push | A quién sirve | Qué hace |
| --- | --- | --- | --- | --- | --- | --- |
| `caijimiao345/study-abroad-planner` | 7★/0f | **CC BY-NC-SA 4.0** · 20.850 B · `e66c269d4819` | 2026-10-02 | 2026-11-20 | Estudiante | Skill de agente que busca programas de grado en todo el mundo y verifica requisitos |
| `log4j/sevis-tracker` | 5★/2f | **ninguna** (3 canales) | 2018-04-17 | 2019-04-12 | Estudiante | Sitio para que el estudiante siga su propio estado SEVIS |
| `Miao-Zinan/claude-campus-compass` | 2★/0f | **ninguna** (3 canales) | 2026-10-24 | 2026-10-25 | Estudiante | Guía basada en Claude para que el estudiante entienda las reglas migratorias de EE.UU. |
| `saarthvadalia26/International-Student-Compliance-Management-System` | 1★/0f | **NEGADA POR ESCRITO** (ver `1006-L13`) | 2026-07-09 | 2026-09-15 | **Institución** | Documentos migratorios, metadatos de cumplimiento, versiones, vencimientos, recordatorios, gobernanza |
| `SAM-AI-Agent-Infra-Hackathon/SAM` | 1★/0f | **ninguna** (3 canales) | 2025-08-13 | 2025-08-15 | Estudiante | Navegación de CPT, OPT, patrocinio laboral y cumplimiento de visa |
| `HAMZA-YET/ai-doc-simplifier-actions` | 1★/0f | **ninguna** (3 canales) | 2026-03-25 | 2026-05-30 | Estudiante | Simplifica documentos oficiales (visa) para estudiantes internacionales en **Corea** |
| `shahzeb-227-khan/TrueSeat` | 0★/0f | **ninguna** (3 canales) | 2026-10-16 | 2026-10-23 | Estudiante | Verifica cartas de admisión y de beca — el artefacto exacto que Canadá obliga a validar |
| `eakarsu/ai-international-student-compliance-operations` | 0★/0f | **ninguna** (3 canales) | 2026-10-02 | 2026-10-23 | Institución (declarado) | Operaciones de cumplimiento; sin descripción publicada |
| `nithyaraghu/visa-tracker` | 0★/0f | **ninguna** (3 canales) | 2026-05-19 | 2026-05-28 | Estudiante | Multi-agente LangGraph que vigila **el reloj de desempleo de OPT** y alerta por correo |
| `ummamajamal/ADMITCREW-Agentic-Teams-for-Admissions.` | 0★/0f | **ninguna** (3 canales) | 2026-10-08 | 2026-10-08 | **Consultora** | Equipos agénticos de admisiones para consultoras de estudio en el exterior |
| `Capstone25-26/USW-International-Student-Advisor` | 0★/0f | **ninguna** (3 canales) | 2026-09-02 | 2026-09-03 | Estudiante | Agente para aspirantes y familias; capstone universitario |
| `ronachel/international-student-compliance-analytics` | 0★/0f | **MIT** · 1.071 B · `4bb4c16a3e4e` | 2026-05-06 | 2026-05-27 | Analista | Analítica de elegibilidad y validación de cumplimiento, extremo a extremo |
| `Sathiyapriyakumar/International-Student-Enrollment-Compliance-Analytics` | 0★/0f | **MIT** · 1.071 B · `6e64929a8168` | 2026-07-04 | 2026-07-04 | Analista | Analítica de matrícula y cumplimiento de estudiantes internacionales |

### `1006-A1` — Lo que la tabla dice y ninguna lista ordenada por estrellas diría

**De trece repos, UNO sirve a la institución que carga con el deber, y es el único expresamente cerrado.** Los otros doce sirven al estudiante, a la consultora o al analista. El deber legal —reportar en SEVIS en 21 días, aprobar la Basic Compliance Assessment, reportar en PRISMS, verificar la carta de aceptación— recae **sin excepción sobre la institución**, y la institución es exactamente el actor sin código.

**Vidas medibles en días, no en meses** (la resolución que `p1005` abrió con EcoTrace a cuatro minutos): `claude-campus-compass` creado 2026-10-24 y empujado 2026-10-25 = **un día**; `SAM` 2025-08-13 → 2025-08-15 = **dos días**; `USW-International-Student-Advisor` 2026-09-02 → 2026-09-03 = **un día**; `ADMITCREW` creado y empujado **el mismo día**. Cuatro de trece murieron dentro de las 48 horas de nacer. **Ordenar por `created_at`, no por estrellas** — por estrellas este plano parece vacío; por fecha de creación está hirviendo y abortando.

**Diez de trece sin licencia alguna, verificado por tres canales** (glob sobre el clon, metadatos de paquete, README con cada hit atribuido). Las dos únicas MIT son **proyectos de portafolio de analítica**, no productos. Y la más estrellada del plano es **CC BY-NC-SA 4.0**: *NonCommercial* y *ShareAlike*. **Globant no puede usarla en trabajo de cliente**, y es la primera de la fila en cualquier búsqueda.

### `1006-A2` — El deber no se puede encontrar por su propio nombre, y esta vez las colisiones son de otra clase

`p988` registró once mecanismos de colisión en el plano del acceso lingüístico. Este plano añade una clase distinta: **el acrónimo que además es una palabra extranjera o una herramienta científica**. Medido, ordenando por estrellas:

| Término del deber | Primer resultado real en GitHub | ★ | Qué es en realidad |
| --- | --- | --- | --- |
| `SEVIS` | `SeanArchibald/sevish-vst` | 35★ | **Instrumento VST microtonal** (Pure Data + Camomile) |
| `SEVIS` (2.º tipo) | `jwedbrandy-ops/Wedoo-Store-` | 1★ | Tienda en **criollo haitiano**: «Bon pwodwi, bon pri, bon **sèvis**» |
| `CRICOS` | `node/circos` · GPL-3.0 | 10★ | **Circos**, el paquete de visualización bioinformática; su descripción empieza literalmente «Mirror of cricos» |
| `CRICOS` (3.er tipo) | `gusxdcxdxdxd/CRICO.github.io` | 0★ | `CRICO`, sin la S — aseguradora de mala praxis médica |
| `study permit` | `ITDProject/ERCOTTestSystem` · BSD-3-Clause | 29★ | Red eléctrica de Texas: «**permits** the dynamic **study** of…» |
| `visa document tracking student` | `ManojKumarPatnaik/Major-project-list` · MIT | 266★ | Lista genérica de proyectos de programación |

**Ninguna de estas seis se filtra con `\b`**: todas son coincidencia de palabra completa o de subcadena legítima. La defensa que funcionó es la de `p988`: **buscar el mecanismo, no el nombre del programa** (`international student compliance`, `immigration case management university`, `OPT CPT advising` devolvieron el tier real).

### `1006-A3` — El cluster de trabajos prácticos, un artefacto que no se había registrado

Seis de los repos del plano son **analítica de cumplimiento como tarea académica**, y dos son literalmente el mismo trabajo: `Chibuzor-Rosemary/SLU-International-Student-Compliance-Analytics` (creado 2026-06-07) y `Blessingkalu848/SLU-International-Student-Compliance-Analytics-` (creado 2026-06-09, con guion final) — **misma consigna, dos dueños, dos días de diferencia, 0★ ambos**. Añádanse `ronachel`, `Sathiyapriyakumar`, `eakarsu` y `cereena/Abroad-process-tracker`.

**Regla para el tier de agentes de cualquier industria:** cuando un plano aparece poblado sólo por repos de 0★ con nombres largos y descripciones que dicen «end-to-end … project», **no es un tier inmaduro: es un plan de estudios**. Mide `created_at` en ventanas de días y busca el nombre repetido con sufijos — si dos dueños distintos publican el mismo título en una semana, lo que se midió fue una materia, no un mercado.

## El plano del expediente — acoso, violencia de género y convivencia — añadido `p1061`

**Pase 23, 2026-12-04.** El deber institucional de **prevenir y responder** al acoso y a la
violencia de género, y de **tramitar un expediente** por ello. Censo anclado **antes** de
buscar (fichas vivas, excluido `archive/`): `Title IX` **0**, `harassment` **0**, `Clery` **0**,
`gender-based violence` **0**, `Ley Micaela` **0**, `grievance` **1** (y es un *cuadrante de
sustituciones* docente), `misconduct` **5** (y **los cinco son acoso ACADÉMICO** — plagio).

🔵 **Frontera declarada contra tres planos ya cubiertos de esta misma base**, porque el
vocabulario se solapa y la confusión sería invisible: **(a)** `p750`/`T760` cubrió el *tier* de
**salvaguarda y bienestar** (clasificadores de seguridad, autolesión, moderación) — allí el
artefacto es un modelo que puntúa texto; **(b)** la **integridad académica** está saturada
(`T10`) — allí el sujeto es el plagio; **(c)** `p771` cubrió el **registro clínico de enfermería
escolar** — allí el artefacto es la dosis y el medicamento. **Este plano es la máquina
administrativa del expediente**: quién informa, ante quién, en qué fase, con qué plazo citado y
con qué constancia de formación. Cero solape de artefacto, comprobado.

Ordenado por estrellas. **Nueve filas porque hay nueve activos reales verificados**, no cinco ni
quince; el *tier* de agentes LLM propiamente dicho de este plano está en **cero** y se dice en
`1061-A2` con las consultas y sus conteos.

| Agent | Repo | Licence | ★ | Last push | What it does | Origin |
|---|---|---|---|---|---|---|
| **SecureDrop** | https://github.com/freedomofpress/securedrop | **AGPL-3.0** (publicada como `NOASSERTION`) | 3 900 | 2026-12-03 | Canal de entrega anónima endurecido, el más implantado del mundo. 🔴 **DEFECTO DE METADATOS Nº 14 DE ESTA BASE, Y ES EL REPO MÁS ESTRELLADO DEL SUSTRATO DEL PLANO:** su `LICENSE` (`34 629` B, `sha256₁₂ f89cc87755a0`) es texto AGPL-3.0 **precedido por 108 B de aviso de copyright** (`"Copyright (C) 2013- Aaron Swartz, James Dolan, Freedom of the Press Foundation, and SecureDrop contributors"`); la cabecera AGPL cae en la **línea 4**. Por esos 108 bytes el clasificador de GitHub devuelve `NOASSERTION`. **La concesión es real y es copyleft de red; el campo de licencia es inservible en ambos sentidos.** | Global — Freedom of the Press Foundation |
| **GlobaLeaks** | https://github.com/globaleaks/globaleaks-whistleblowing-software | **AGPL-3.0 + Términos Adicionales §7(b) y §7(c)** | 1 531 | 2026-12-02 | El único sustrato de denuncia anónima **maduro y mantenido** del plano (355 forks; push el día anterior a este pase). 🔴 **★★★ EL HALLAZGO QUE MATA EL ENTREGABLE, Y ES INVISIBLE DETRÁS DE LA ETIQUETA `AGPL-3.0`:** su `LICENSE` son `41 172` B — **`34 604` B de AGPL y `6 568` B de Términos Adicionales leídos en su totalidad**. §7(b) exige conservar el logotipo **"Powered by GlobaLeaks"**, que al pulsarlo debe dirigir a `globaleaks.org`, con fuentes e iconos **proporcionados a la interfaz**; y «*Any party that wishes to remove the author attribution from the user interfaces is required to obtain **written consent from Whistleblowing Solutions I.S. SRL***». §7(c) exige que **toda versión modificada muestre en CADA PANTALLA** el *Modified Material Notice*; y si el fork lleva **más de 6 meses** sin actualizarse respecto a la versión oficial, ese aviso debe decir literalmente que el software «*has not been updated for more than 6 months and **might include security vulnerabilities***». **=> Un canal de denuncia *white-label* para una universidad NO ES POSIBLE sin consentimiento por escrito, y una rama que se retrase medio año queda obligada a decirle a cada denunciante que puede ser insegura.** | EMEA — Hermes Center + Whistleblowing Solutions I.S. SRL (IT) |
| **UniversityClinicGBVTracker** | https://github.com/zanele-kunene-01/UniversityClinicGBVTracker | 🔴 **SIN CONCESIÓN** | 22 | 2025-05-17 | Seguimiento de casos de violencia de género reportados en la clínica universitaria. **Es el repo de violencia de género universitaria más estrellado que existe** (`gender-based violence university` devuelve **4 resultados en total** y los cuatro carecen de licencia). 🔴 `10` sondas de nombre de fichero, `10` × `404` — **medido con la rama resuelta por `ls-remote`, no por la API**. 🔵 **22★ y 24 FORKS: más forks que estrellas, la firma de un trabajo de clase, no de adopción.** | EMEA/África — Sudáfrica |
| **Convive** | https://github.com/albertogalvez-dev/Convive | **MIT** (`1 079` B, `sha256₁₂ 3eb1c77ef1bf`) | 1 | 2026-11-30 | 🟢 **★★★ EL MEJOR ACTIVO TÉCNICO DEL PLANO Y EL ÚNICO PERMISIVO DEL LADO DE LA INSTITUCIÓN.** Comunicación de un estudiante **sin crear cuenta** + gestión interna del expediente por el personal. **Verificado en el árbol clonado (1 080 ficheros), no por su README:** `docs/architecture/diagrams/territorial-protocol-model.md` modela **19 jurisdicciones** — las 17 comunidades autónomas más Ceuta y Melilla — **cada una contra su protocolo publicado, «read in full, 27 to 88 pages»**; `WorkflowSourceVersion` lleva **`territory · authority · version · URI · dates`**; `CaseProtocolStage.php` es una máquina de **12 fases** (`identification`, `urgent_protection`, `inspection_communication`, …); i18n en **es, ca, ca-valencia, gl, eu y ar**. Infraestructura de producción real (Caddy, compose, systemd, backup con ejercicio de recuperación, observabilidad). 🔵 **Y re-deriva por su cuenta la regla de esta base:** «*Citation, not decision — a template states what the source says. It decides no obligation and computes no deadline… where a source sets none, none is invented*», con **20 tests de aislamiento territorial** en ambas direcciones. | EMEA — España (Alberto Gálvez Aguado) |
| **AI 校园防霸凌（智瞳卫盾）** | https://github.com/CaiMingshen/AI-School-Bullying-Prevention-Zhitong-Guardian-Shield---Based-on-ML.NET | **BSD-2-Clause** (`1 316` B, `sha256₁₂ e473bf8c15cd`) | 1 | 2025-08-19 | Prevención de acoso escolar con ML.NET. **El único activo permisivo de origen APAC del plano** y uno de los dos únicos repos reales que el término chino devuelve. Titular: `蔡明燊（CL 工作室）`. | APAC — China |
| **Capstone (multiestablecimiento)** | https://github.com/CvmiloM/Capstone | 🔴 **SIN CONCESIÓN** | 2 | 2026-12-03 | «Plataforma web multiestablecimiento para el seguimiento y la trazabilidad» de convivencia escolar. 🟢 **Push el día anterior a este pase — es el repo MÁS VIVO del canal hispanohablante del plano** y modela explícitamente el caso **multi-establecimiento**, que es la forma real de una red de colegios. 🔴 `10` × `404`: se copia la idea, no el código. | LATAM — Chile |
| **Questionario-Acoso-Escolar** | https://github.com/delpino10/Questionario-Acoso-Escolar | **Apache-2.0** (`11 357` B, `sha256₁₂ c71d239df917`) | 1 | 2025-01-14 | Cuestionario de cribado de acoso escolar en HTML/CSS/JS. Alcance mínimo y sin mantenimiento desde su creación, pero **permisivo y reutilizable como instrumento de cribado**. 🟢 **CALIBRACIÓN POSITIVA DEL INSTRUMENTO:** su `sha256₁₂` es el Apache-2.0 canónico `c71d239df917` que `enterprise p1004` registró 13 veces; **re-derivado aquí de forma independiente en una industria distinta**. | LATAM — hispanohablante |
| **Anonymous-Sexual-Harassment-Reporting-Platform** | https://github.com/ziming8431/Anonymous-Sexual-Harassment-Reporting-Platform | **MIT** (`1 078` B, `sha256₁₂ ef284a5a1755`) | 0 | 2025-08-08 | Plataforma de denuncia anónima de acoso sexual. Titular declarado **«SafeSpace Contributors»**, que no coincide con el nombre del repo ni con la cuenta. 🔵 **El único MIT de los cinco medidos cuyo cuerpo NO es byte-canónico: le falta el salto de línea final, y ese único byte ausente es todo el déficit** (ver `1061-A4`). | APAC — no declarado |
| **CleryData** | https://github.com/adamrossnelson/CleryData | **MIT** (`1 073` B, `sha256₁₂ 9195da499b2b`) | 1 | 2021-01-11 | Recolecta y ensambla los datos Clery (seguridad de campus EE.UU.) en Stata. 🔵 **Está del lado PUBLICADO, no del lado del DEBER** — consume el *Annual Security Report* agregado que el Estado difunde, no ayuda a producirlo. Sin push desde 2021: **referencia de parsing, no dependencia viva.** | North America — EE.UU. |

### `1061-A1` — Lo que la tabla dice y ninguna lista ordenada por estrellas diría

**La columna de licencia y la columna de estrellas apuntan en sentidos opuestos, y el cruce es el
producto.** Los dos activos con tracción real del plano (`3 900★` y `1 531★`) son **copyleft de
red**, y el segundo además lleva **6 568 B de términos adicionales que prohíben el *white-label***.
Los dos activos permisivos y correctos del plano (`Convive`, MIT; `智瞳卫盾`, BSD-2) tienen
**1 estrella cada uno**. 🔴 **Un estudio que ordene por estrellas y lea la etiqueta elegirá
exactamente los dos que no puede entregar.**

### `1061-A2` — El *tier* de agentes LLM de este plano está en CERO, medido y con las consultas dichas

No se rellena la tabla con *frameworks* genéricos apuntados al problema. **Cuatro de seis
consultas devuelven CERO repositorios en la Tierra:** `title ix agent LLM` **0**,
`harassment triage LLM` **0**, `case management AI agent compliance LLM` **0**,
`protocol compliance agent LLM education` **0**. `safeguarding AI agent school` devuelve **1**, y
es [`patsynwogu/GRID-Observatory-`](https://github.com/patsynwogu/GRID-Observatory-) (1★, **sin
concesión**, `10` × `404`) — un **modelo basado en agentes de la SUBNOTIFICACIÓN** de salvaguarda
en centros SEND, es decir una *simulación del fenómeno*, no un agente que tramite nada.
`disclosure triage agent` devuelve **7**, y los utilizables son **de otros dominios**: conflictos
de interés de subcontratistas, triaje de vulnerabilidades y divulgación financiera BIST/KAP
([`tvcuong1802/agentic-star-…-triage-agent`](https://github.com/tvcuong1802/agentic-star-subcontractor-conflict-disclosure-triage-agent),
**MIT** `1 068` B — composable como *patrón* de triaje, ajeno al plano como *dominio*).
🔵 **Formulación: en este plano no falta modelo, falta expediente. El agente no existe porque la
salida no es un texto, es una DETERMINACIÓN con plazo citado — y esa es, exactamente, la razón que
`P983` de esta misma base ya había dado para otro plano.**

### `1061-A3` — Quinta trampa de homónimo consecutiva de la flota, y ahora en CINCO IDIOMAS

El término central del plano **no se puede encontrar por su propio nombre en ningún idioma**:

| consulta | total | el hit MÁS estrellado | qué es en realidad |
|---|---|---|---|
| `title ix` | 60 | `sugeth/xxx` **78★** | **Una lista de canales IPTV** (`group-title="LOKAL"`); el segundo, `mdxedia/Awsome-Cash` **37★**, es *spam* de ofertas |
| `clery` | 66 | `adamrossnelson/CleryData` 1★ *(real)* | «Clery» es **un apellido**: `O'Clery et al.` (redes de producción global), `cleryberry`, `Ravak-clery` |
| `校园霸凌` | 19 | `Dujltqzv/Some-Many-Books` **26 885★** | **Una lista personal de libros**; el segundo, `cirosantilli/x86-bare-metal-examples` **5 475★**, es programación de sistemas x86 |
| `acoso escolar` | 53 | `delpino10/Questionario…` 1★ *(real)* | El resto: un **videojuego**, páginas de clase y repos de un solo commit |
| `sexual misconduct reporting` | **2** | — | **Ninguno de los dos es del plano** (una verificación de datos periodística y un repo de certificados) |

🔴 **El hit más estrellado del término clave del plano no tiene nada que ver con el plano en
tres de las cinco consultas, y en dos de ellas por un factor de 300×.** Serie de la flota:
`retail 23` (`tenan` → multi-tenant), `enterprise 35` (`egress` → red), `enterprise 36` (`GloBE`
→ el icono), `education 22` (`SEVIS` → sintetizador microtonal; `CRICOS` → Circos), y ahora
`education 23` en cinco idiomas a la vez. **Ya no es una anécdota: es una propiedad del método.
La sonda de control no ambigua de este plano fue `gender-based violence university` (4 resultados,
todos del plano) y el muestreo de aciertos, nunca el conteo.**

### `1061-A4` — ★ El instrumento `P1054` tenía una debilidad escrita por él mismo, y este pase la cierra

`compose/code/p1054-mit-plus-clause` fija una **banda de tamaño** para MIT canónico —
**`1 062`–`1 093` B sobre 15 concesiones verificadas** — y su propio README declara el defecto:
«*a licensor with a long institutional name adds bytes innocently, so size alone over-fires*».
**Medido en este pase sobre 5 concesiones MIT independientes, la banda se sustituye por una
IGUALDAD EXACTA:** borrando la línea de copyright, el cuerpo MIT restante es **`1 037` B y
`21` líneas**, constante.

| repo | `LICENSE` | línea de copyright | cuerpo sin esa línea | líneas |
|---|---|---|---|---|
| `safih16/agrinho_site` | `1 061` B | `Copyright (c) 2022 sahh` (23 B) | **`1 037`** | 21 |
| `tvcuong1802/agentic-star-…` | `1 068` B | `…2026 tvcuong1802` (30 B) | **`1 037`** | 21 |
| `adamrossnelson/CleryData` | `1 073` B | `…2018 Adam Ross Nelson` (35 B) | **`1 037`** | 21 |
| `albertogalvez-dev/Convive` | `1 079` B | `…2026 Alberto Gálvez Aguado` (41 B, con `á` a 2 B) | **`1 037`** | 21 |
| `ziming8431/Anonymous-…-Platform` | `1 078` B | `…2024 SafeSpace Contributors` (41 B) | 🔴 **`1 036`** | 21, 🔴 **sin `\n` final** |

**Las dos consecuencias, y la segunda es la que importa:** 🟢 **(a)** la resta elimina la
sobre-activación por nombre largo *porque los bytes del titular se van en la resta*, que es
precisamente el fallo que `P1054` no podía arreglar con una banda; 🔴 **(b) la banda de `P1054`
SUB-ACTIVA, y hay contraejemplo medido: `agrinho_site` son `1 061` B, UN BYTE POR DEBAJO del suelo
`1 062`, y es MIT genuino** — la banda lo habría dejado fuera. El único desvío de la igualdad
(`ziming8431`, `1 036` B) **se explica por una causa exacta: el fichero NO TERMINA EN SALTO DE
LÍNEA, y ese único `\n` ausente es el déficit completo** — los términos están intactos y restituir
el salto devuelve exactamente `1 037` B (hay un test que lo comprueba).

🔴 **Y la trampa que esto costó, registrada porque es de instrumento y reutilizable: `wc -l` CUENTA
SALTOS DE LÍNEA, NO LÍNEAS.** Sobre este fichero devuelve `20` e invita a la historia equivocada
(«una línea en blanco perdida»); `splitlines()` devuelve `21`, igual que los otros cuatro. **La
primera redacción de esta misma ficha dijo «20 líneas» y la suite de tests la refutó antes de
publicarse.** **=> La igualdad decide, la ausencia de `\n` final explica el único desvío, `wc -l`
no se usa para contar líneas, y el vocabulario de restricción de `P1054` sigue decidiendo la
usabilidad.**
Instrumento en `compose/code/p1061-mit-body-constant/`.

## El edificio escolar: el tier de agentes está en CERO y se dice con las consultas — añadido `p1062`

🔴 **★★★ No hay agente del edificio escolar. Las SEIS consultas del plano devuelven cero
repositorios en toda la Tierra**, medidas el `2026-12-04`:

| consulta | resultados |
|---|---|
| `school condition survey agent` | **0** |
| `estate safety compliance LLM` | **0** |
| `school building safety agent LLM` | **0** |
| `facility management agent LLM education` | **0** |
| `facility inspection agent LLM` | **0** |
| `building inspection AI agent compliance` | **0** |

**No se rellenó la tabla.** En todo el plano hay **tres** artefactos a los que pueda llamarse
agente o asistente, y se escriben los tres diciendo que son tres:

| repo | licencia (leída por bytes) | ★ | último push | qué es realmente |
|---|---|---|---|---|
| [`ArchSightLabs/archsight-aios`](https://github.com/ArchSightLabs/archsight-aios) | **Apache-2.0** · `10 240` B · `f3f5e56e8438` | 37★ / 8f | `2026-09-16` | **El único multi-agente real del plano**: *skills*, *workflow* y herramientas multi-agente para BIM, IFC, RAG, GraphRAG, trabajo de evidencia de proyecto y revisión de código normativo. 🔴 **Es de construcción, no de educación, y lleva sin push ~2,5 meses.** Se adopta como catálogo de *skills*, no como producto |
| [`liul85995-spec/smart-park-multimodal-emergency-drill`](https://github.com/liul85995-spec/smart-park-multimodal-emergency-drill) | **MIT** · `1 071` B · `899cd1b68ec0` | 0★ | `2026-10-20` | Promete *«multimodal large models, digital twin, real-time 3D»* para simulacros de colegio y fábrica. 🔴 **Son 6 ficheros en 1 commit: el README describe un sistema que el árbol no contiene** |
| [`raj-tyagi/fire-drill-assistant`](https://github.com/raj-tyagi/fire-drill-assistant) | **MIT** · `1 066` B · `7b6384304d2e` | 2★ / 2f | `2025-02-04` | Ruta de evacuación en edificio de varias plantas por **Dijkstra**. Honesto y sin modelo: es un algoritmo, no un agente |

🔵 **Dónde está de verdad el agente de este plano: una planta más abajo, y es nativo de MCP.**
`LTplus-AG/ifc-lite` (**MPL-2.0**, 505★) sirve **más de 100 herramientas MCP** sobre el modelo del
edificio con `--read-only`, y `permitzip/mutinybim` (**Apache-2.0**, 156★) sirve **168**, con un
ciclo de escritura de compuerta humana (`bim_check_output` → `bim_run_script` en máquina sellada →
`bim_apply_output` *«after the person approves»*). **Ambos empujaron el día de este pase.** Ficha
completa en `repos/foundations.md` `1062-F1`; recetas en `compose/patterns.md` **P542**–**P546**.

🔴 **Y la medida que impide confundir existencia con adopción: toda la capa del lado de educación
es de UN SOLO COMMIT** — `FixSchool` 2 ficheros/1 commit, `OKCPS-BTAM` 2/1,
`smart-park-…-drill` 6/1, `Economia-Social-Infraestrutura-Escolar` 9/1, `fca-reconcile` 27/1.
**Cinco de cinco.** Es la clase *«publication event, not a project»* que `p979` abrió con dos
repos; aquí se mide como propiedad de un **tier entero** (`1062-A5`).

## El expediente de vacunación escolar: el tier de agentes está en CERO, y las SEIS consultas lo dicen — añadido `p1063`

🔵 **Plano del pase 25:** el expediente de vacunación como condición de matrícula. Censo del tier de
agentes ejecutado con el mismo instrumento que `p1062`, pareando `total_count` con `stars:>=10`:

| consulta | repos | ≥10★ |
|---|---|---|
| `immunization agent LLM` | **1** | **0** |
| `immunization compliance agent` | **1** | **0** |
| `school health record agent LLM` | **0** | **0** |
| `vaccine record AI agent` | **0** | **0** |
| `school nurse AI agent` | **0** | **0** |
| `vaccination record OCR extraction` | **0** | **0** |

🔴 **Dos repositorios en el mundo entero sobre seis consultas, ninguno por encima de cero estrellas,
y NINGUNO DE LOS DOS ES DEL PLANO.** Se abrieron y se leen así, para que nadie los tabule como
cobertura:

| repo | ★ | licencia | último push | qué es realmente |
|---|---|---|---|---|
| [`singularity4/MultiScientist`](https://github.com/singularity4/MultiScientist) | 0★ | `NOASSERTION` | `2026-08-07` | Equipo multiagente LLM para **estrategias de inmunización críticas en tiempo** — es **epidemiología y asignación de dosis en campaña**, no el expediente de un niño. 🔴 Fuera de plano |
| [`AdrianaSusso/Nurse-Nova`](https://github.com/AdrianaSusso/Nurse-Nova) | 0★ | **sin licencia** | `2025-06-05` | *«Healthcare Compliance Agent»* para asegurar cumplimiento estatal y actualización de salud de **residentes** — es **geriátrico / residencias**, no escolar. 🔴 Fuera de plano |

🔵 **Es un cero más fuerte que el de `p1062`**, que obtuvo seis consultas a 0 resultados: aquí hay
dos artefactos, se abrieron, y la lectura de su contenido los excluye. **Un cero con dos candidatos
descartados por lectura vale más que un cero sin candidatos, porque demuestra que la consulta
funcionaba.**

🔴 **Y la razón por la que el tier está vacío no es falta de demanda: es que la tarea NO ES
AGÉNTICA.** Validar un expediente contra el requisito de un estado es una evaluación determinista
contra una tabla de reglas — exactamente lo que `cdsframework/ice` hace con Drools desde antes de los
LLM (ver `repos/foundations.md`). 🟢 **Donde un modelo sí aporta, y es el único sitio, es en los dos
extremos del flujo:** (a) **extraer** dosis y fechas de una **cartilla de papel fotografiada**,
manuscrita y en cualquier idioma — y `vaccination record OCR extraction` devuelve **0 repositorios**;
(b) **explicar a la familia** qué falta y cómo regularizarlo, que en Italia es el cuello de botella
medido (solo **35,2%** de los padres conoce el requisito, `intel/market.md` → EMEA) y que se compone
con el plano de acceso lingüístico de `pase 21`. 🔵 **Nómbrese así en una propuesta: el agente no
decide el cumplimiento, lee el papel y redacta el aviso. Lo que decide es una regla con licencia.**

⚠️ **Instrumento, y es la lección más transferible de este pase sobre el censo de un plano:
NINGUNA de las ocho consultas de sustrato ni de las seis de agentes encontró
[`cdsframework/ice`](https://github.com/cdsframework/ice), el motor de 21★ que es la pieza central
del plano.** Apareció solo al consultar el **acrónimo de producto** del proveedor
(`ICE immunization calculation engine`). 🔴 **Un censo por el sustantivo del plano puede declarar
desierto un plano que tiene un artefacto real, si ese artefacto se conoce por una marca.** Y `ICE`
es a su vez una trampa de homónimo severa (la agencia migratoria de EE. UU., y la palabra *hielo*),
de modo que es **incensable como término**: hay que buscar la frase completa.

## El expediente de idoneidad de quien trabaja con menores: el tier de agentes está en CERO, y las SEIS consultas lo dicen — añadido `p1064`

🔵 **Plano:** la consulta de antecedentes penales como **condición de empleo** en un centro
educativo. Quién debe ser verificado, contra qué registro, con qué vigencia, cada cuánto se renueva,
y **quién decide después** de leer el resultado.

⚠️ **Frontera, porque hay dos planos vecinos ya cubiertos en este árbol y éste no es ninguno:** el
`pase 23` (`p1061`) tomó el **incidente entre estudiantes**; la pasada `p772-I` tomó el **expediente
de protección infantil**. Éste toma la **idoneidad del adulto**.

### `1064-A` — El tier de agentes, medido y vacío

**No se publica ninguna fila de agente en este pase para este plano, porque no hay ninguna que sea
real.** Seis consultas, cinco en cero absoluto y una que es un homónimo íntegro:

| Consulta (`search/repositories`, `2026-12-05`) | `total_count` | Veredicto |
|---|---|---|
| `safeguarding agent LLM school` | **0** | Desierto |
| `vetting agent AI school staff` | **0** | Desierto |
| `DBS agent automation school` | **0** | Desierto |
| `criminal record check agent LLM` | **0** | Desierto |
| `child safety compliance agent school` | **0** | Desierto |
| `background check agent LLM` | **12** | 🔴 **Homónimo: `background` es ADVERBIO.** Las dos primeras por estrellas son agentes que corren *en segundo plano* ([`Raven-Scout/Scout`](https://github.com/Raven-Scout/Scout), **MIT**, 20★; [`qwwiwi/agent-jobs`](https://github.com/qwwiwi/agent-jobs), **MIT**, 10★). Cero relación con antecedentes penales. |

🟢 **Se dice así, y no «un agente encontrado», porque la diferencia entre CERO y UNO es la diferencia
entre vender construcción y vender integración.** Un tier de agentes de 30★ compuesto de homónimos
es peor que un tier vacío: el vacío es una oportunidad, el homónimo es un error de propuesta.

### `1064-B` — Lo que sí existe no es un agente: es un servicio, y lo publica el regulador

| Pieza | Repo | Licencia (bytes leídos) | ★ | Último push | Qué es | Región |
|---|---|---|---|---|---|---|
| **check-childrens-barred-list** | [`DFE-Digital/check-childrens-barred-list`](https://github.com/DFE-Digital/check-childrens-barred-list) | 🟢 **MIT** (`main/LICENSE`, **1.091 B**, `sha256₁₂ 5a22fb5576a5`) | **2** | `2026-12-04` | **El servicio del Departamento de Educación de Inglaterra** con el que empleadores y agencias consultan la *Children's Barred List*. 348 ficheros, Ruby 3.4.9/Rails, Postgres, Redis, Sidekiq, Terraform | EMEA — Inglaterra |
| **au-credential-check** | [`SFDO-Community-Sprints/au-credential-check`](https://github.com/SFDO-Community-Sprints/au-credential-check) | 🟢 **BSD-3-Clause** (`main/LICENSE`, **1.549 B**, `sha256₁₂ 9bee6dfb5f0c`) | 0 | `2026-03-09` | **El único MODELO DE DATOS del plano**: objetos `Credential__c`, `Credential_Type__c`, `Credential_Request__c` sobre Salesforce. 91 ficheros — 🔵 **su descripción dice *«initial empty»* y es falsa** | APAC — Australia |
| **wwc-tasmania** | [`mjec/wwc-tasmania`](https://github.com/mjec/wwc-tasmania) | 🟢 **MIT** (`master/LICENSE`, **1.084 B**, `sha256₁₂ d245fe51e30e`) | 0 | 🔴 `2017-07-22` · **ARCHIVADO** · rama `master` | Automatiza la verificación WWCC de Tasmania. Histórico, no reutilizable | APAC — Australia |
| **working-with-children-checker** | [`ryanBlewin/working-with-children-checker`](https://github.com/ryanBlewin/working-with-children-checker) | 🔴 **SIN FICHERO DE LICENCIA** (4 nombres probados; `ls-remote` = 2 refs, **no vacío**) | **3** | `2020-08-13` | Módulo Node + Selenium que raspa la validación de WWCC. **El más usado del tier privado y el que nadie puede usar legalmente** | APAC — Australia |
| **WWCCStatusChecker** | [`TechedJack/WWCCStatusChecker`](https://github.com/TechedJack/WWCCStatusChecker) | 🔴 **LICENCIA PROPIA** — `LICENSE.md` **2.072 B**, `sha256₁₂ eb1db448d1b6`, abre *«# WWCC Status Checker License»* | 0 | `2023-04-01` | Consulta de estado de tarjeta WWCC. *«First stable release coming soon!»* desde 2023 | APAC — Australia |
| **dbs-checklist** | [`office-ribbon/dbs-checklist`](https://github.com/office-ribbon/dbs-checklist) | 🔴 **SIN FICHERO DE LICENCIA** (`ls-remote` = 1 ref, **no vacío**) | 0 | `2026-03-03` | *日本版DBS認定申請チェックリスト* — 🔴 **el ÚNICO artefacto del mundo nombrado por el régimen japonés que entra en vigor el `2026-12-25`** | APAC — Japón |

🔵 **Seis filas, todas verificadas con `ls-remote` antes de escribirse, más un control negativo
deliberado que dio muerto.** Suman **5★**. Dos están archivadas, dos no tienen concesión de uso y
una tiene una licencia que su autor escribió a mano. **Un solo repositorio del plano —el del
regulador— es a la vez permisivo, vivo y de grado producción.**

### `1064-C` — Por qué el servicio del regulador es el plano entero, y es un argumento de arquitectura

Clonado y leído (348 ficheros), `check-childrens-barred-list` resuelve las tres cosas que ningún
raspador resuelve:

1. 🟢 **Trata la CONSULTA como dato sensible.** `app/lib/pii.rb`, `app/lib/pii/re_encryptor.rb` y
   `app/lib/pii/verifier.rb` — cifrado de campos con **ruta de rotación de clave y verificador**. Su
   **ADR 4, «Encrypt database fields» (2023-08-17)**, lo razona: *«the database is encrypted at rest
   but unauthorised access to a running database instance could still result in exposure of PII»*.
2. 🟢 **Registra quién preguntó por quién.** El modelo `search_log`. En este plano **la consulta
   misma es un hecho sensible**: saber que un empleador consultó a una persona es información sobre
   ambos.
3. 🟢 **Modela el FALLO de ingesta como entidad.** `failed_childrens_barred_list_entry` junto a
   `childrens_barred_list_entry`, con servicios `create` / `confirm` /
   `delete_unconfirmed_..._entries`. 🔵 **Una entrada *no confirmada* no es una entrada: el diseño
   admite que la carga del registro puede fallar parcialmente y no deja que eso se lea como
   «limpio».** Es exactamente el defecto que `1064-D` mide en Chile.

⚠️ **Detalle observado, menor pero real:** el fichero `adr/00004-encrypt-database-fields.md` lleva
por título *«# 8. Encrypt database fields»* — el número del fichero y el del encabezado no coinciden.
No cambia nada técnico; se anota porque **esta base cita ADRs por número** y el número es ambiguo.

### `1064-D` — El dato que ningún agente de este plano puede ignorar: «habilitado» no significa «sin condena»

🔴 En Chile, la **Ley 20.594** creó el *Registro de inhabilidades para trabajar con menores*,
consultable por cualquiera en `registrocivil.cl` y de consulta **obligatoria** para quien contrata
personal que trabaja con niños. Datos del Ministerio de Justicia citados en 2023: **13.492 personas
inscritas**. Pero un reportaje de **CIPER (2023)** detectó **al menos cuatro condenados por delitos
sexuales contra menores que NO figuraban en el registro**, y el Registro Civil atribuyó parte de los
casos a que **el tribunal no aplicó la inhabilidad**.

🔴 **La consecuencia es de diseño, no de calidad de datos: el registro es un derivado de un ACTO
JUDICIAL, no de la condena.** Si el juez no impone la pena accesoria, la condena existe y la
inscripción no. => **Un «habilitado» es evidencia de que no hay inscripción, NUNCA de que no hay
condena, y cualquier agente que lo presente como «sin antecedentes» está afirmando algo que la
fuente no dice.** ⚠️ Fuentes de 2023 o anteriores; **no se leyó `bcn.cl` ni `registrocivil.cl` de
primera mano** (ver `1064-G1`).

### `1064-E` — Y la regla de producto, que tres legisladores escribieron por separado

🟢 **Japón** (`こども性暴力防止法`): el antecedente **no prohíbe automáticamente** el empleo; el
empleador juzga en conjunto. 🟢 **Brasil** (Vera Cruz/RS, Ley Municipal 6.355/2026): *«a existência de
antecedentes criminais não implicará, automaticamente, impedimento ao exercício profissional»*.
🟢 **Inglaterra** (KCSIE 2026): la guía advierte contra exigir DBS **en bloque** sólo porque alguien
esté en el recinto.

🔵 **Tres jurisdicciones, tres familias jurídicas, la misma regla: el registro informa, la persona
decide.** Es la regla *«citation, not decision»* que esta base ya tenía escrita y que `p1061`
re-derivó por su cuenta — **ahora confirmada por tres legisladores a la vez**. => **El entregable es
un expediente de decisión con trazabilidad, jamás una puerta automática. Un agente que devuelva
`APTO`/`NO APTO` es inconstruible en los tres mercados a la vez.**

## El tier de agentes del reconocimiento del título extranjero: **CERO sobre seis consultas, y los dos no-ceros son homónimos** — añadido `p1065`

🔵 **El plano:** el **reconocimiento del título extranjero** — la convalidación, revalidación u homologación como **acto administrativo** de una autoridad competente. No es la *emisión* de la credencial (Open Badges, verifiable credentials: ya cubierto en esta base), ni el patrocinio migratorio del estudiante internacional (`p1063`, pase 22). Es la decisión sobre si un título extranjero **equivale** a uno nacional, y quién está facultado para tomarla.

🔴 **★★★ EL TIER DE AGENTES NO EXISTE, Y ESTA VEZ EL NÚMERO ESTÁ ATRIBUIDO ENTERO.** Seis consultas corridas contra `search/repositories`, de primera mano:

| Consulta | `total_count` | En-plano | Atribución del ruido |
|---|---|---|---|
| `credential recognition agent LLM` | **0** | 0 | — |
| `diploma equivalence agent` | **0** | 0 | — |
| `agente convalidacion titulos` | **0** | 0 | — |
| `credential evaluation automation LLM` | **0** | 0 | — |
| `foreign credential agent` | **1** | **0** | `Don-No7/Hack-SQL` (155★) — un **volcado SQLite**, sin licencia |
| `transcript evaluation AI agent` | **49** | **0** | ⚠️ **todos son transcripciones de CONVERSACIÓN de agentes**, no expedientes académicos |

🔴 **★★★ LA ESPECIE DE RUIDO ES NUEVA Y ES ESTRUCTURAL: EL SUSTANTIVO CENTRAL DEL PLANO FUE CAPTURADO POR LA PROPIA INDUSTRIA DE LA IA.** `transcript` ya no significa *expediente académico* en GitHub: significa *registro de chat*. Los seis primeros resultados por estrellas, atribuidos uno a uno: `gymaira1990-jpg/Mnemosyne-OS` (31★, *"Memory OS for AI agents — every conversation becomes a catalog card"*), `shubhamofbce/vaanieval` (23★, evaluación de agentes de voz), `safety-research/sleight-bench` (21★, *"Benchmark dataset for evaluating trusted monitors on AI agent transcripts"*), `safety-research/trusted-monitor` (2★, *"Evaluate AI agent transcripts for suspicious behavior"*), `KrishnaKakani-GitHub/aimee-evaluations-` (0★, transcripciones de agentes de voz). ⇒ 🔴 **DISTINTA de todas las especies registradas por esta flota: no es un acrónimo homónimo (`DBS`→bases de datos, `WWCC`→mod de Zelda, `ABC`→fintech nigeriana), ni una subcadena (`SEN` dentro de *present*), ni un decoy viral (el guion de Bee Movie). Es un **desplazamiento semántico del término técnico** causado por el auge de los agentes. Una consulta por `transcript` en este plano devuelve `49` resultados reales, vivos, en inglés y técnicamente correctos — y ninguno es del plano.** ⇒ **CONSECUENCIA OPERATIVA: en este plano hay que consultar por el INSTRUMENTO (`EMREX`, `ELMO`, `EWP`, `CTDL`, `Carolina Bori`), nunca por el objeto (`transcript`, `diploma`, `credential`).**

🟢 **Lo que SÍ existe, y es la razón por la que el plano se vende:** el sustrato de intercambio y validación, tabulado en `repos/foundations.md` de este mismo pase — **once filas reales verificadas por bytes**, de las cuales **nueve llevan concesión permisiva**. El plano no carece de software; carece de **capa agéntica**, y la sección de recetas (`P557`–`P561`) explica por qué eso es correcto y no una oportunidad.

⚠️ **Lo que NO se midió:** no se buscaron agentes en coreano, chino ni árabe para este plano (sí en japonés y portugués: ver la cosecha de homónimos en `repos/trending.md`). Declarado como hueco `1065-G4`, no como ausencia.

## El tier de agentes del registro del proveedor de primera infancia: **tres artefactos, CERO concesiones, y el techo del plano es `6★`** — añadido `p1066`

🔵 **Plano:** el **registro / licencia del proveedor de cuidado infantil** como acto administrativo — quién debe estar inscrito, quién inspecciona, qué suspende o cancela la inscripción, y qué recurso existe. Es la **tercera capa** de la primera infancia, y la única virgen: el derecho del progenitor lo cubre `p942`/`p979` (`repos/foundations.md:100`) y la idoneidad del personal la cubre `p1064`. Método y límites en `agents/top.md` (cabecera) y en `agents/trending.md` `1066-A1`–`1066-A7`.

| Agente | Repo | ★ | `push` | Concesión (bytes propios servidos) | Región | Qué hace |
|---|---|---|---|---|---|---|
| Surelock Homes | [`oso95/Surelock-Homes`](https://github.com/oso95/Surelock-Homes) | **6** | `2026-03-08` | 🔴 **ninguna** — 10 rutas en `main` (rama resuelta por `ls-remote --symref`) | North America | Investigador de fraude sobre *«physically impossible childcare claims»*: reclamaciones de subvención imposibles en el tiempo |
| AI Fraud Investigation | [`Guru1315/AI-Fraud-Investigation`](https://github.com/Guru1315/AI-Fraud-Investigation) | 1 | `2026-10-25` | 🔴 **ninguna** — 10 rutas, `main` | North America | **El mismo producto**: su propia descripción abre con *«Surelock Homes is an AI-powered fraud investigation agent»* |
| ACECQA Service Risk Agent | [`JackyFan0429/ACECQA_Service_Risk_Agent`](https://github.com/JackyFan0429/ACECQA_Service_Risk_Agent) | 0 | `2026-08-25` | 🔴 **ninguna** — 10 rutas, `main` | **APAC** (Australia) | Riesgo por servicio sobre el marco NQF. Declara *«NOT affiliated with or endorsed by ACECQA»* |
| Canary | [`CanaryInAMine/Canary`](https://github.com/CanaryInAMine/Canary) | 1 | `2026-01-05` | 🟢 **MIT** `1.077` B `3bf52014436d` (+ `462` B `6407d3884606` de descargo) | North America | Detección **local-first** de anomalías en registros públicos de cuidado infantil y de mayores |
| CivicDataForge MCP | [`equinoxaifinance-rgb/civicdataforge-mcp`](https://github.com/equinoxaifinance-rgb/civicdataforge-mcp) | 0 | `2026-10-15` | 🟢 **MIT** `1.071` B `eb368b003786` | North America | Herramientas **MCP** sobre registros públicos, licencias de guardería incluidas: la puerta de transporte del plano |
| carerules | [`BackPR/carerules`](https://github.com/BackPR/carerules) | 0 | `2026-10-28` | 🟢 **Apache-2.0** `11.358` B `cfc7749b96f6` | North America | Compara el **manual del operador** contra la **norma de licencia del Estado**: el acto previo a la inspección |

🔴 **Seis filas reales, y la lectura es la que importa: los TRES artefactos con forma de agente —las tres primeras filas— NO TIENEN CONCESIÓN, y el techo de estrellas de todo el plano es `6`, que es justamente uno de ellos.** 🟢 **Las tres filas permisivas son herramientas, no agentes**: un detector de anomalías, un transporte MCP y un comparador documento-contra-norma. ⇒ **El agente del plano hay que construirlo; lo que se puede adoptar son sus insumos.**

⚠️ **Y los dos defectos de licencia de este pase viven en esta tabla, en direcciones opuestas.** `CanaryInAMine/Canary` lo publica la API como `NOASSERTION` y sirve **MIT íntegro** con `462` B de descargo pegados tras un separador `---`; en cambio el techo del tier vertical (`Gracelaura/kindergarten-management-system-frontend`, **17★**) lo publica como **`MIT`** y **no sirve ningún fichero de licencia en 8 rutas** de su rama por defecto resuelta. ⇒ 🔴 **El campo `license` de la API no es ni suficiente ni necesario. Gradúa por los bytes servidos.** Cuenta en `agents/trending.md` `1066-A3` y `1066-A4`, banda y digests en `repos/trending.md` `1066-R1`.

🔵 **La frontera del producto, y en este plano es más dura que de costumbre.** La salida útil del agente es *«este operador presenta un patrón anómalo»* — una sospecha sobre una empresa con nombre, dirección y empleados. **El propio proveedor del único detector del plano escribió la restricción DENTRO de su fichero de licencia**: *«Flagged items indicate statistical anomalies, not wrongdoing… should not be used to harass individuals… Consult legal counsel before publishing or acting on findings.»* ⇒ **Un falso positivo aquí no es un bug: es difamación.** El entregable es **triaje con expediente** —qué registro se leyó, qué regla se aplicó, qué umbral se cruzó y qué inspector humano decide—, nunca un veredicto. Sexta llegada independiente de «el registro informa, la persona decide» (ver `intel/trends.md` `T167`–`T171`).

## El tier de agentes del cierre del proveedor educativo: **DOS artefactos temáticos, los DOS sin concesión, y el techo del plano es `0★`** — añadido `p1067`

🔵 **Medido el `2026-12-07`. 28 consultas corridas y atribuidas una por una** (globales, en inglés, español, portugués y japonés; detalle en `agents/trending.md` `p1067`). **Existencia por `git ls-remote --symref`; concesión por ESTADO HTTP + BYTES CRUDOS + `sha256`, sobre la rama por defecto RESUELTA, nunca supuesta.**

| Agente | Repo | ★ | `push` | Concesión (bytes propios servidos) | Región | ¿Del plano? | Qué hace |
|---|---|---|---|---|---|---|---|
| Closed School Discharge | [`openbankruptcyproject/closed-school`](https://github.com/openbankruptcyproject/closed-school) | **0** | `2026-04-27` | 🔴 **ninguna** — 10 rutas × `main` (resuelta) | North America | ✅ **sí** | Referencia sobre el ***Closed School Discharge*** del Departamento de Educación de EE. UU. para préstamos federales de quien estudiaba cuando su escuela cerró. Mantenido por una **501(c)(3), EIN 41-5159631** |
| False Certification Discharge | [`openbankruptcyproject/false-certification`](https://github.com/openbankruptcyproject/false-certification) | **0** | `2026-04-27` | 🔴 **ninguna** — 5 rutas × `main` (resuelta) | North America | ✅ **sí** | El **mismo producto** sobre la vía de *False Certification*: hermano del anterior en la misma organización |
| education-agent-skills | [`GarethManning/education-agent-skills`](https://github.com/GarethManning/education-agent-skills) | **1.103** | `2026-12-05` | ⚠️ **CC BY-SA 4.0** `1.230` B `f952182df4eb` — **la API dice `NOASSERTION`** | Global | 🔴 **no** | **`165` *skills* de IA** para docentes, dirección escolar y constructores de EdTech (*plugin* `educator-toolkit`). **Es la mayor alta de agentes de este árbol en muchos pases, y NO es del plano: se registra porque es real y porque su licencia es una trampa** |

🔴 **Dos filas reales del plano, contadas mecánicamente, y las DOS sin concesión. El techo de estrellas del plano es `0★`** — es decir: **el plano no tiene tier de agentes, tiene dos documentos de referencia sin licencia.** 🟢 **No se publican filas de relleno: 28 consultas, 2 aciertos, y se dice.**

🔴 ★★★ **EL DETALLE QUE DECIDE LA ADOPTABILIDAD, Y ES UNA ANOMALÍA DENTRO DE UNA SOLA ORGANIZACIÓN.** `openbankruptcyproject` tiene **`240` repositorios**. **Más de 25 de ellos —las guías de bancarrota por ciudad y por Estado— SÍ llevan `MIT`, y se empujaron TODAS el mismo día (`2026-10-28`)**; verificado por bytes en uno de ellos: `studentloanforgive.org` sirve **MIT `1.079` B `4572f44659c5`**. ⇒ **En la misma organización, en el mismo lote y con la misma plantilla, la concesión está puesta en las guías de SEO y FALTA justo en los dos repos que tratan la materia del plano.** ⇒ 🟢 **Pedir la licencia es la acción más barata de este pase: no hay que convencer a nadie de adoptar MIT —ya lo usan— sólo de aplicarlo a dos repos más** (`1067-G9`).

⚠️ **ADVERTENCIA DE INSTRUMENTO, y es la decimosexta corrección de un `NOASSERTION` de la API en esta KB — esta vez en la dirección PELIGROSA.** `education-agent-skills` figura como `NOASSERTION` y sirve **CC BY-SA 4.0**. **No es una licencia ausente: es un copyleft de documentación**, y el fichero mide `1.230` B, **`46` B por encima del techo de la banda MIT de esta base** (`1.048`–`1.184`). ⇒ **Un filtro por tamaño lo habría tomado por MIT.** Y su `LICENSE`, **leído COMPLETO**, termina diciendo: *«This is a human-readable notice. The full legal terms are available at: …/legalcode»* ⇒ **el fichero NO ES la licencia** (`T177`, `T178`). 🔴 **Veredicto de uso: permite explotación comercial de forma expresa («even commercially», dos veces), pero obliga a liberar lo adaptado bajo la MISMA licencia. Sirve como referencia de diseño; NO se empotra en un entregable propietario.**

🔵 **La frontera del producto en este plano, y es distinta de la de `p1066`.** Allí la salida útil era una sospecha sobre una empresa, y el riesgo era la difamación. **Aquí la salida útil es un ACTA: «estos `N` expedientes se entregaron a este custodio, con este formato, en esta fecha, con este *hash*».** El riesgo no es acusar a nadie: es **afirmar una entrega que no se puede probar**, y su víctima es el egresado que pide su certificado años después (ver `P569`). ⇒ **El agente inventaría, cotea y redacta el acta; la conformidad la firma una persona.**

## El tier de agentes de la garantía financiera de entrada: **DOS artefactos temáticos en el mundo abierto, los dos son *escrow* y NINGUNO es un agente; el techo del tier es `0★`** — añadido `p1068`

🔵 **Plano del pase 30 (`p1068`, 2026-12-07): qué garantía financiera se exige a un proveedor educativo AL ENTRAR al mercado.** Es el acto simétrico del plano del cierre (`p1067`), que midió qué pasa al SALIR. **Censo anclado y atribuido una por una antes de buscar: `surety bond`, `fianza` y `escrow` valían `3` cada uno en la KB y las nueve apariciones eran el propio bloque de nominación de `p1067`. Sustantivas: `0`.**

### Las dos filas reales, verificadas por bytes

| Nombre | Repo | Licencia (MEDIDA) | ★ | Último empuje | Descripción |
|---|---|---|---|---|---|
| Tuitio (frontend) | [`tetedu/tuitio-frontend`](https://github.com/tetedu/tuitio-frontend) | **Apache-2.0** ✅ `11.350 B` / `ed83bdc80fcb` · `grant188` **canónico** | `0★` | **2026-12-06** | *Web app* de *escrow* de matrícula liberado por hitos, sobre Stellar |
| Tuitio (contratos) | [`tetedu/tuitio-contract`](https://github.com/tetedu/tuitio-contract) | **Apache-2.0** ✅ `11.350 B` / `ed83bdc80fcb` (fichero idéntico) | `0★` | 2026-11-08 | Contratos Soroban del mismo *escrow* de matrícula |

**Son DOS filas porque sólo hay dos artefactos temáticos. No se rellena.** 🔵 **Y las dos son de la MISMA organización (`tetedu`), así que el plano no tiene dos proveedores: tiene uno.**

### Por qué no hay un tier de agentes, atribuido sobre consultas de primera mano

**`total_count` de `search/repositories`, medidos hoy:** `tuition protection` **0** · `letter of credit education` **0** · `composite score title iv` **0** · `school bond compliance` **0** · `surety bond calculator` **0** · `private postsecondary licensure` **0** · `school licensure bond` **0** · `fianza educativa` **0** · `garantia financiera` **8** (hipotecas, banca, gravámenes de vehículos — **cero educación**) · `poliza fianza` **3** (**obra civil colombiana**) · `tuition bond` **2** (**bengalí: «bondhu» = amigo**) · `surety bond` **59** (**cero del plano**) · `fianza` **165** (**cero del plano**).

⇒ 🔴 **El acto más caro de la entrada al mercado educativo —constituir y mantener una garantía financiera— no tiene NI UN agente ni UNA herramienta de cumplimiento en abierto.** 🟢 **Y a diferencia de otros planos de este árbol, aquí la ausencia es una OPORTUNIDAD LIMPIA y no un muro: el instrumento de North America es una FÓRMULA sobre estados financieros auditados, es decir, es computable. Ver `compose/patterns.md` `P570`–`P573`.**

⚠️ **Lo que NO es este tier: `escrow` de matrícula por hitos (lo que hacen los dos Tuitio) NO es la garantía regulatoria.** El *escrow* protege el pago de UN estudiante; la garantía regulatoria responde ante el REGULADOR por TODOS. **Son dos objetos distintos con el mismo vocabulario financiero, y confundirlos en una propuesta es un error de alcance.**


## El tier de agentes del seguro obligatorio del proveedor educativo: **`7` filas reales, CERO de educación, y la mejor del plano tiene `1` estrella — el sustrato lo construyó la gestión de proveedores de CONSTRUCCIÓN**

🔵 **Plano del pase 31 (`p1069`, 2026-12-07): qué SEGURO se le exige a un proveedor educativo para poder operar.** TERCER vértice del triángulo de este árbol: `p1068` midió la **ENTRADA** (garantía financiera), `p1067` la **SALIDA** (el cierre), y faltaba el riesgo **DURANTE** la operación — responsabilidad civil, indemnización profesional y cobertura de *safeguarding*. **Nominado `(b) ★★★` por `p1068` y tomado aquí.** El censo anclado y la atribución del ruido están en `agents/trending.md`; **el titular es que `insurance` medía `26` en esta KB y el plano estaba en CERO.**

🟢 **`7` filas, todas VIVAS por `git ls-remote`, todas con concesión medida hoy por ESTADO HTTP + BYTES CRUDOS + `sha256`.** No hay padding: **son siete porque encontré siete.**

| Agente / herramienta | Repo | Licencia (medida hoy) | ★ | Push | Qué hace · para quién |
|---|---|---|---|---|---|
| **coi-lint** | https://github.com/AagamS06/coi-lint | 🟢 **MIT** `main/LICENSE` · **1.067 B** · `sha256:9a6a637367af` | 1 | 2026-11-23 | Valida certificados de seguro (COI) **contra los requisitos declarados de un proyecto**. **La pieza funcionalmente más cercana del mundo abierto, y es permisiva.** |
| **ai-coi-agent-v3** | https://github.com/madezma-hub/ai-coi-agent-v3 | 🟢 **MIT** `main/LICENSE` · **1.056 B** · `sha256:1126322e2cc8` | 0 | 2026-09-16 | Cumplimiento de COI asistido por modelo. Autor único. |
| **ohs-document-parser** | https://github.com/stuartclark-ml/ohs-document-parser | 🟢 **MIT** `main/LICENSE` · **1.088 B** · `sha256:b760a3449a54` | 0 | 2026-04-07 | Extracción de documentos de cumplimiento de salud y seguridad (avisos HSE). Adyacente, **pero el único parser permisivo con dominio regulatorio real.** |
| **opencoi** | https://github.com/ajayasai/opencoi | ⚠️ **AGPL-3.0** `main/LICENSE` · **34.523 B** · `sha256:0d96a4ff68ad` | 1 | 2026-12-01 | Seguimiento de COI «explicable», OCR local. **El más fresco del plano.** ⚠️ Copyleft de red. |
| **Kababa-AI** | https://github.com/Mhorfaith/Kababa-AI | ⚠️ **MIT con el campo SIN EJECUTAR** `main/LICENSE.txt` · **1.069 B** · `sha256:7b5110d95597` | 0 | 2024-09-25 | Cotización automática de **indemnización profesional**. ⚠️ Sirve al ASEGURADOR, no al proveedor. |
| **coi-validator** | https://github.com/theonlyoneH/coi-validator | 🔴 **MIT DECLARADA DOS VECES EN EL `README`, FICHERO INEXISTENTE** (16 sondas + manifiestos) | 1 | 2026-04-07 | Extracción y validación automática de COI. |
| **CoiVerify** | https://github.com/jjacob03/CoiVerify | ⛔ **SIN CONCESIÓN**, ausencia probada en DOS ejes (16 sondas + `README` de 8.860 B íntegro + manifiestos) | 0 | 2026-09-02 | Parseo de **ACORD 25** —el formulario estándar de COI— y API de validación. **Nombra el estándar del plano y no se puede usar.** |

⇒ 🔴 **LA LECTURA QUE DECIDE EL ENCARGO: EL SUSTRATO EXISTE Y SIRVE AL COMPRADOR EQUIVOCADO.** Las siete piezas validan un COI **contra una cláusula de contrato de obra**. Un proveedor educativo necesita validarlo **contra una NORMA**: una cifra estatal (Florida), un artículo del código civil (Argentina), una ordenanza municipal (España) o un reglamento estatal cuyo importe **todavía no está fijado** (Guanajuato). ⇒ **La distancia no es de código, es el MODELO DE DATOS del requisito. Ése es el entregable, y no existe en ningún sitio del mundo abierto.**

⚠️ **TECHO DEL TIER, DICHO SIN ADORNO: el máximo del plano es `1★`.** Cuatro de las siete son de autor único y dos no tienen concesión usable. **Por la regla de `p1067` (cuando el plano no tiene software propio, el sustrato se toma de la estantería adyacente), el tier de agentes de este plano es IP DE ESTUDIO, no adopción.** Lo adoptable es el **parser** (`coi-lint`, MIT); lo que hay que construir es el **registro del requisito por jurisdicción**.

## El tier de agentes del deber de NOTIFICAR LA BRECHA: **`10` filas reales, la mejor es BRASILEÑA con `352★`, y la más exacta del plano tiene `0★` — el tier existe, pero CERO filas son de educación** — añadido `p1070`

🔵 **Plano del pase 32 (`p1070`): quién debe notificar una brecha de datos del alumno, en qué plazo y a quién.** Cuarto vértice de la figura (`p1068` entrada · `p1067` salida · `p1069` operación · **`p1070` información**). **Censo anclado y atribuido en `agents/trending.md` `p1070`: `breach notification` 0, `data protection officer` 0, `subprocessor` 0, `supervisory authority` 0 — y `FERPA` 145 QUE SON INSIGNIAS, NO DEBERES (`T201`).**

**Las `10` filas son `10`, contadas.** Concesiones por **ESTADO HTTP + BYTES CRUDOS + `sha256₁₂`** el **2026-12-07**; existencia por `git ls-remote` (**10 de 10 vivas**); estrellas y `pushed_at` por `search/repositories`.

| Agente / skill | Repo | Licencia (medida al byte) | ★ | push | Qué hace, y su límite |
|---|---|---|---|---|---|
| **LGPD Skills** | [`goul4rt/lgpd-skills`](https://github.com/goul4rt/lgpd-skills) | 🟢 **MIT** · `1.064 B` · `0e2a60d70047` · `(c) 2026 goul4rt` | **352** | 2026-11-30 | *Agent Skills* de conformidad **LGPD (Lei 13.709/2018) + resoluciones de la ANPD + ECA Digital (Lei 15.211/2025)**. ⭐ **El techo del tier, y es LATAM.** Cubre los tres instrumentos que este pase verificó para Brasil. ⚠️ Autor único. |
| **Remove Your Data** | [`k7cfo/remove-your-data`](https://github.com/k7cfo/remove-your-data) | 🟡 **Apache-2.0 NO canónica** · `11.358 B` · `cfc7749b96f6` · *(línea en blanco inicial, `1070-R3`)* | **307** | 2026-12-04 | *Skill* de borrado ante *data brokers*. **Es el lado DSAR/supresión del plano, no el de notificación.** 🔴 Su texto de licencia es la variante que `technology-29` midió en otra industria. |
| **GRC Skills (ISMS Copilot)** | [`better-isms/grcskills`](https://github.com/better-isms/grcskills) | 🟢 **MIT** · `1.063 B` · `f58a59b40847` · `(c) Better ISMS` | **67** | 2026-12-02 | *Skills* abiertas de GRC para agentes. **Sustrato de gobernanza; sin reloj de notificación propio.** |
| **Play Data Safety Skill** | [`wajahatkarim3/play-data-safety-skill`](https://github.com/wajahatkarim3/play-data-safety-skill) | 🟢 **MIT** · `1.070 B` · `76965dbf8ae6` · `(c) 2026 Wajahat Karim` | **29** | 2026-11-15 | Rellena el formulario *Data safety* de Google Play **leyendo el código real, no la memoria**. 🔵 **El único del tier que deriva una declaración de privacidad de EVIDENCIA y no de prosa — el patrón reutilizable del plano.** |
| **Claude Security Skills** | [`GoldenWing-360/claude-security-skills`](https://github.com/GoldenWing-360/claude-security-skills) | 🟢 **MIT** · `1.071 B` · `30b2835e4bd0` · `(c) 2026 GoldenWing-360` | **23** | 2026-10-27 | 25 *skills* defensivas, incluidas guardas para agentes. **Defensa, no notificación.** |
| **Vigil** | [`prathikcannotcode/Vigil`](https://github.com/prathikcannotcode/Vigil) | 🔴 **Apache-2.0 MUTADA** · `10.769 B` · `9daac0c3cc07` · *(3 ediciones de cuerpo + apéndice borrado, `1070-R1`)* | 3 | 2026-11-11 | Agente de conformidad **DPDP Act (India) + RGPD** para Claude Code, 20 *skills* que auditan código y citan artículos. ⭐ **El único del tier que cubre el régimen INDIO.** 🔴 **Su licencia es miembro de la familia de la paráfrasis: NO adoptar sin dictamen.** |
| **Incident Response Playbooks** | [`bizidwassim-design/incident-response-playbooks`](https://github.com/bizidwassim-design/incident-response-playbooks) | 🟢 **MIT** · `1.069 B` · `1e01f27e9f23` · `(c) 2026 Wassim Bizid` | 3 | 2026-11-01 | *Playbooks* de nivel gestor de incidentes (**brecha de datos**, amenaza interna, cadena de suministro, incidente de IA) con plantillas. 🔵 **Lo más cercano a un procedimiento de notificación listo para adaptar.** |
| **Cyber GRC Agent Skills** | [`smerphy/cyber-grc-agent-skills`](https://github.com/smerphy/cyber-grc-agent-skills) | 🟢 **MIT** · `1.092 B` · `b5e1ba1600dc` · `(c) 2026 Cyber GRC Agent Skills contributors` | 1 | 2026-09-20 | Evaluaciones de brecha, registros de riesgo, preparación de auditoría, agnóstico de LLM. |
| **Compliance Copilot (skill pack)** | [`ESR-style/compliance-copilot`](https://github.com/ESR-style/compliance-copilot) | 🟢 **MIT** · `1.088 B` · `a949085bd950` · `(c) 2026 Compliance Copilot Contributors` | 1 | 2026-06-21 | Pack de *skills* **DPDP + RGPD** para Claude Code y otras CLIs. |
| **GDPR Breach Response Sentinel** | [`oliverschmidtprietz/GDPR-Breach-Sentinel`](https://github.com/oliverschmidtprietz/GDPR-Breach-Sentinel) | ⛔ **AGPL-3.0** · `34.523 B` · `8486a10c4393` | **0** | 2026-10-31 | *Agent Skill* de **respuesta a brecha del RGPD: evaluación de severidad ENISA, casuística del EDPB**. ⭐⭐⭐ **ES EL ARTEFACTO MÁS EXACTAMENTE DEL PLANO QUE EXISTE EN EL MUNDO ABIERTO — y tiene CERO estrellas y copyleft de red.** |

🟢 **El `34.523 B` de la AGPL-3.0 REPRODUCE la constante de la flota en una industria nueva, y este pase le adjunta el hash: `8486a10c4393`.** (El mismo autor publica `GDPR-DPIA-Sentinel`, AGPL-3.0, byte-idéntica.)

### Las tres lecturas que este tier obliga

1. 🔴 **CERO DE LAS DIEZ ES DE EDUCACIÓN.** Ninguna menciona alumno, centro, distrito ni expediente académico. **El tier es de privacidad GENÉRICA**, y el trabajo pagable es traerlo al sector: el vocabulario del plano educativo da **`0` repos** en tres consultas distintas (`school incident reporting GDPR`, `PII redaction agent education`, `breach notification letter generator` — ver `repos/trending.md`).
2. ★★ **LA ADOPCIÓN Y LA PRECISIÓN ESTÁN EN EXTREMOS OPUESTOS.** `352★` para un pack LGPD generalista; `0★` para el único agente de respuesta a brecha del RGPD. ⇒ **Quien compre por estrellas se lleva lo que no es del plano; quien compre por tema se lleva AGPL y un autor sin comunidad.** **La recomendación honesta es COMPONER: el procedimiento de `incident-response-playbooks` (MIT) + el reloj por jurisdicción construido a mano (`P578`).**
3. 🔴 **DOS DE LAS DIEZ TIENEN LA CONCESIÓN COMPROMETIDA Y LAS DOS LA DECLARAN COMO `Apache-2.0`:** `Vigil` (cuerpo mutado) y `remove-your-data` (variante no canónica). **Por la regla de este pase, el portón ya no es sólo de huella: es de CLÁUSULA (`1070-R1`).**

⚠️ **TECHO Y FORMA DEL TIER, SIN ADORNO: `352★` arriba, `0★` abajo, SIETE de las diez por debajo de `30★`, y SEIS son de autor único.** Por la regla de `p1067` (cuando el plano no tiene tier propio, se dice en vez de inflarlo): **esto no es un ecosistema, es una repisa de piezas sueltas de privacidad, y ninguna sabe qué es un alumno.**

## El tier de agentes del QUINTO VÉRTICE — la decisión automatizada sobre el alumno: **`15` filas reales, el tier es MADURO Y PERMISIVO (`13`/`15` adoptables), y CERO filas son de educación — el instrumento que audita la decisión escolar lo construyeron la BANCA, los RR. HH. y la POLÍTICA PÚBLICA** — añadido `p1071`

🔵 **Plano:** calificar, admitir, expulsar o predecir abandono con un modelo, y el derecho del alumno a explicación/revisión. **Quinto y último vértice de la serie:** `p1068` la ENTRADA del proveedor, `p1067` la SALIDA, `p1069` la OPERACIÓN, `p1070` la INFORMACIÓN — los cuatro de riesgo del **PROVEEDOR**; **éste es el primero de riesgo del SISTEMA.**

⚠️ **Licencias verificadas UNA POR UNA por bytes crudos + `sha256` sobre `raw.githubusercontent.com`; existencia por `git ls-remote` (`21`/`21` vivas). Controles positivos de la flota EXACTOS.** 🔴 **NO se usó `curl -sI github.com`: en esta sesión devuelve `403` para todo repo, vivo o muerto (`1070-R5`).**

| Agente / librería | Repo | ★ | Licencia **verificada** | bytes / `sha256` | Qué hace en este plano |
|---|---|---|---|---|---|
| **InterpretML** | `github.com/interpretml/interpret` | `7.001` | **MIT** | `1.085 B` / `eef953090d96` | Modelos *glassbox* (EBM): la explicación **es** el modelo, no una reconstrucción posterior. **La pieza ancla del tier.** |
| **AIF360** | `github.com/Trusted-AI/AIF360` | `2.888` | **Apache-2.0** | `11.372 B` / `9efbcabb11e0` | `70+` métricas de equidad y `10+` mitigadores. El catálogo más amplio del plano. |
| **Alibi Explain** | `github.com/SeldonIO/alibi` | `2.648` | 🔴 **BSL — NO open source** | `4.435 B` / `fada84a8f7ef` | Explicaciones contrafactuales (*«qué nota necesitabas»*). **CONDICIONAL AL COMPRADOR: ver aviso abajo.** |
| **Fairlearn** | `github.com/fairlearn/fairlearn` | `2.314` | **MIT** | `1.168 B` / `d5256e70bf84` | Evaluación y reducción de disparidad por grupo. **Push `2026-12-06`: el más vivo del tier.** |
| **Responsible AI Toolbox** | `github.com/microsoft/responsible-ai-toolbox` | `1.870` | **MIT** | `1.141 B` / `c2cfccb812fe` | Cuadro de mando que **une** error, equidad y explicación en UNA vista — el formato de un expediente. |
| **AIX360** | `github.com/Trusted-AI/AIX360` | `1.811` | **Apache-2.0** | **`11.357 B` / `c71d239df917`** 🟢 canónico exacto | `8+` algoritmos de explicación con taxonomía de *a quién* se explica (alumno / docente / auditor). |
| **XAI** | `github.com/EthicalML/xai` | `1.270` | **MIT** | `1.091 B` / `812434fb2ff1` | Caja de herramientas de sesgo orientada a *pre-procesado* de datos. |
| **Aequitas** | `github.com/dssg/aequitas` | `780` | **MIT** | `1.083 B` / `ee81b28e292c` | **Auditoría de sesgo nacida para POLÍTICA PÚBLICA** (U. Chicago DSSG): su salida es un informe para un decisor, no un *notebook*. **La más cercana al entregable.** |
| **LiFT** | `github.com/linkedin/LiFT` | `174` | **BSD-2-Clause** | `1.317 B` / `0c6c0989ee82` | Equidad a escala Spark: el único del tier pensado para un padrón de matrícula entero. |
| **themis-ml** | `github.com/cosmicbboy/themis-ml` | `126` | **MIT** | `1.071 B` / `b7131b20351d` | Mitigación *«fairness-aware»*. 🔴 **MUERTO desde `2020-10-21`: se cita por sus métricas, no para depender.** |
| **responsibly** | `github.com/ResponsiblyAI/responsibly` | `103` | **MIT** | `1.079 B` / `bed3f9e1f674` | Auditoría de sesgo en *embeddings* (relevante en corrección automática de texto). 🔴 muerto `2023`. |
| **fairmodels** | `github.com/ModelOriented/fairmodels` | `85` | ⚠️ **GPL-3.0** | `35.149 B` / `3972dc9744f6` | Equidad en **R** — el lenguaje real de la investigación educativa. ⚠️ **Copyleft: no enlazar en producto cerrado.** |
| **dnikit** | `github.com/apple/dnikit` | `79` | **Apache-2.0** | `11.358 B` / `cfc7749b96f6` | Introspección de redes (Apple). Útil sobre modelos de *proctoring*. |
| **SageMaker Clarify** | `github.com/aws/amazon-sagemaker-clarify` | `76` | **Apache-2.0** | `10.142 B` / `09e8a9bcec80` | Sesgo pre/post entrenamiento + atribución SHAP. Librería usable **fuera** de SageMaker. |
| **ISF** | `github.com/intersectional-fairness/isf` | `20` | **Apache-2.0** | `11.358 B` / `cfc7749b96f6` | **Equidad INTERSECCIONAL** (no «género» o «renta», sino su cruce) — la única del tier que lo hace, y es el caso educativo real. |

**`15` filas reales. Contadas: `15`.** **Reparto de concesión: `8` MIT · `4` Apache-2.0 · `1` BSD-2-Clause · `1` GPL-3.0 · `1` BSL.**

### Las tres lecturas que este tier obliga

**1.ª — 🔴 `SeldonIO/alibi` NO ES ADOPTABLE POR GLOBANT, Y LO DICE SU PROPIA LICENCIA, POR SECTOR.** La API de GitHub la sirve como `NOASSERTION`. Leída completa (`4.435 B`, `51` líneas): es la **Business Source License**, que declara de sí misma ***«is not an Open Source license»***, con `Change License` Apache-2.0 y `Change Date` a **cuatro años de cada versión**. Su *Additional Use Grant* dice literalmente: ***«Non-profit educational institutions may use the Licensed Work for production use; provided, that such use does not include commercializing the Licensed Work or incorporating or including the Licensed Work into any models, products or services sold, licensed, marketed, or offered for sale to third-parties»***. ⇒ ★★★ **ESPECIE NUEVA: LA CONCESIÓN ACOTADA POR SECTOR. Es la primera licencia que esta base mide en la que el permiso se concede AL CLIENTE y se niega AL ESTUDIO.** **La universidad sin ánimo de lucro puede desplegarla; la consultora que se la implanta no puede incorporarla al entregable.** 🔵 **Uso legítimo que SÍ queda: recomendarla al cliente para que la despliegue ÉL, documentando que la licencia lo autoriza y Globant no la redistribuye. Es una recomendación, no una dependencia.**

**2.ª — ★★★ CERO DE LAS `15` FILAS ES DE EDUCACIÓN, Y ESO NO ES UN HUECO: ES EL ARGUMENTO DE VENTA.** El tier lo construyeron `interpretml` y `microsoft` (banca/general), `Trusted-AI` (IBM), `linkedin` y `aws` (RR. HH. y nube), `dssg` (política pública), `apple`. **Ninguno pensaba en un alumno.** ⇒ **Nadie va a entregar al sector educativo un AIF360 «para colegios»: la adaptación del vocabulario —grupo protegido = cohorte de beca, resultado adverso = no admisión, disparidad = brecha de aprobados— ES el trabajo, y es trabajo de dominio, no de ingeniería.** **Sustrato permisivo y maduro + vocabulario ausente = exactamente la forma de encargo que un estudio factura.**

**3.ª — 🔴 EL TIER QUE *TOMA* LA DECISIÓN NO EXISTE, Y LA LEY SÓLO REGULA ESE.** Medido el mismo día: `automated essay scoring` **`596`** repos con techo en `nusnlp/nea` (`207★`, **GPL-3.0**, **muerto desde `2018-01-17`**); `AI grading assistant teacher` **`85`** con techo en `dalexdavis/openmarker` (**`6★`**, MIT `1.062 B` / `e7486fefc2bb`, vivo `2026-04-03`); `early warning system student dropout` **`161`** con techo en `8★` GPL; y **`admissions screening` `42` repos cuyas CINCO primeras filas tienen `0★` y NINGUNA licencia.** ⇒ **No se puede comprar el componente regulado. Sólo se puede comprar el instrumento que prueba que se operó bien.** **El motor de decisión es a medida SIEMPRE; el expediente es adoptable.**

### 🔴 Rechazadas en este pase — tres direcciones que habrían pasado un filtro de estrellas

| repo | ★ | forks | licencia servida | por qué se rechaza |
|---|---|---|---|---|
| `DrJonaC/Pensieve` | `1.318` | `63` | MIT `1.064 B` / `caa5249bc065` | *«Copyright (c) 2026 DrJonaC»*: titular individual anónimo, sin organización ni procedencia, con `1.318★`. |
| `jc2744-fintech/taxguard-xai` | `985` | `17` | MIT `1.056 B` / `06dcddbb6908` | 🔴 **`«Copyright (c) 2025»` y nada más — MIT CON EL TITULAR VACÍO.** La MIT exige conservar el aviso; **no hay a quién atribuir.** |
| `Sfedfcv/redesigned-pancake` | `287` | `0` | **ninguna** | Encabezó `automated decision making audit` **y** `model card documentation`: dos consultas sin un término común. `0` forks, push `2021`. |

⇒ ⚠️ **`0` forks con cientos de estrellas es el indicador más barato de este catálogo: nadie que lo estrella lo USA.**

## El tier de agentes del FUNDAMENTO LÍCITO del dato de discapacidad: **`15` filas reales, `13` con licencia OSI LEÍDA BYTE A BYTE y `2` con AUSENCIA PROBADA, y el hallazgo es que la madurez del tier es INVERSAMENTE PROPORCIONAL A LA DISCAPACIDAD DEL USUARIO** — añadido `p1072`

🔵 **Plano (pase 34).** No es el documento (el IEP: medido en esta KB desde `p383`), ni el acto (la decisión automatizada: cerrado en `p1071`). Es **el PERMISO**: ¿con qué fundamento se puede tratar el dato de discapacidad de un alumno? **Censo anclado ANTES de buscar, corrido dos veces (`1071-R1`): `special category` `0`/`0`, `explicit consent` `0`/`0`, `substantial public interest` `0`/`0`, `legitimate interest` `0`/`0`, `child find` `0`/`0`, `least restrictive environment` `0`/`0`.** Plano virgen CONFIRMADO, no supuesto.

| # | agente / herramienta | ★ | licencia (bytes / `sha256`, leída en `raw.githubusercontent.com`) | qué hace | adoptable |
|---|---|---|---|---|---|
| 1 | [`IBMa/equal-access`](https://github.com/IBMa/equal-access) | `789` | **Apache-2.0** · `11.362 B` / `9da592e47301` | Motor IBM Equal Access: reglas WCAG automatizadas, CLI + extensión + API de servicio | 🟢 **sí** |
| 2 | [`blindpandas/bookworm`](https://github.com/blindpandas/bookworm) | `193` | 🔴 **DIVERGENTE POR RAMA** · `main`: MIT `1.074 B` / `7839d5ecaf33` · `master`+`develop`: **GPL-2.0-or-later** `18.693 B` / `26b07c6e1c1f` | Lector de documentos para personas ciegas y con baja visión | 🔴 **NO sin decidir rama: gobierna `develop` (por defecto) = GPL** |
| 3 | [`Godswill1234-ux/pursr-qa-tool`](https://github.com/Godswill1234-ux/pursr-qa-tool) | `166` | **MIT** · `1.069 B` / `c6be8a3de3a3` | QA visual + auditoría de accesibilidad + automatización de navegador; empujado `2026-12-07` | 🟢 **sí** |
| 4 | [`ASUCICREPO/PDF_Accessibility`](https://github.com/ASUCICREPO/PDF_Accessibility) | `138` | **MIT** · `1.064 B` / `5086e7f96808` | Remediación de accesibilidad de PDF; del **AI Cloud Innovation Center de Arizona State University** | 🟢 **sí — y es la única pieza de origen UNIVERSITARIO del tier** |
| 5 | [`Muhnad/a11y-checker`](https://github.com/Muhnad/a11y-checker) | `117` | **MIT** · `1.076 B` / `1c754b223002` | Escáner de accesibilidad *«for humans and AI agents»*; empujado `2026-12-05` | 🟢 **sí** |
| 6 | [`daisy/ace`](https://github.com/daisy/ace) | `102` | **MIT** · `LICENSE.txt` `1.073 B` / `1c70cf6f248b` | Validador de accesibilidad **EPUB** del **DAISY Consortium** — el organismo que escribe la norma; empujado `2026-12-07` | 🟢 **sí, y es la fila más alta del pase en relación calidad/riesgo** |
| 7 | [`aradzhabov/AbleMouse`](https://github.com/aradzhabov/AbleMouse) | `44` | **MIT** · `1.067 B` / `0e34b511d9de` | Control de puntero sin manos; alternativa abierta a soluciones de entrada asistida de pago | 🟢 **sí** |
| 8 | [`kinti/a11y-toolkit`](https://github.com/kinti/a11y-toolkit) | `29` | **MIT** · `1.083 B` / `9798e420f762` | Capa de accesibilidad **para agentes de código**: WCAG 2.2 estático y renderizado; empujado `2026-12-07` | 🟢 **sí** |
| 9 | [`open-source-accessibility/Open-Source-Assistive-Technology-Hackathon`](https://github.com/open-source-accessibility/Open-Source-Assistive-Technology-Hackathon) | `15` | **MIT** · `1.082 B` / `43433fb8ca32` | Corpus de proyectos de tecnología asistiva abierta surgidos de *hackathon* | 🟡 **sí, como catálogo — no es producto** |
| 10 | [`igoldstein19/waypoint-challenge`](https://github.com/igoldstein19/waypoint-challenge) | `3` | ⛔ **SIN LICENCIA — ausencia PROBADA con `33` sondas** (`9` nombres × `3` ramas + `3` minúsculas × `2`) | **Servidor MCP** para el reto de educación especial: el único artefacto MCP del plano | 🔴 **NO — sin concesión no hay derecho de uso** |
| 11 | [`revolutionarybukhari/ocula`](https://github.com/revolutionarybukhari/ocula) | `3` | **MIT** · `1.072 B` / `e76df35fc768` | Cursor por seguimiento ocular con webcam, sólo navegador: entrada asistida sin hardware | 🟢 **sí — y es EL TECHO del tier AAC** |
| 12 | [`dg13788/iep-system`](https://github.com/dg13788/iep-system) | `1` | **MIT** · `1.066 B` / `9062c6eb0c81` · © **`特教IEP`** | Sistema de gestión de IEP (*Individualized Education Program*) | 🟢 **sí — Y ES EL ÚNICO REPOSITORIO DE IEP DEL MUNDO CON LICENCIA OSI LEÍDA** |
| 13 | [`SubchiBeats/bol-sakhi-communication-board`](https://github.com/SubchiBeats/bol-sakhi-communication-board) | `1` | **MIT** · `1.068 B` / `9ceb4131aeb8` | Tablero AAC de pictogramas **bilingüe inglés + panyabí** | 🟢 **sí — pieza de origen APAC** |
| 14 | [`gary542/kindvoice-aac`](https://github.com/gary542/kindvoice-aac) | `1` | **MIT** · `1.079 B` / `54a8c4bd9736` | Tablero AAC *sensory-safe* con herramientas de dolor y angustia; empujado `2026-12-05` | 🟢 **sí** |
| 15 | [`100205ivan/EyeEP`](https://github.com/100205ivan/EyeEP) | `1` | ⛔ **SIN LICENCIA — ausencia PROBADA con `33` sondas** | Gestión de IEP asistida por IA | 🔴 **NO** |

### Las tres lecturas que este tier obliga

1. 🔴🔴 **LA MADUREZ DEL SUSTRATO ES INVERSAMENTE PROPORCIONAL A LA DISCAPACIDAD DEL USUARIO, Y ESTÁ MEDIDO.** El tier que comprueba si una **página** es accesible tiene `1.207` repositorios y un techo de `31.322★`. El tier que sirve al alumno que **no puede hablar** (`AAC communication board`, `63` repos) tiene un techo de **`3★`**, y detrás `1★`, `1★`, `1★`, `0★`, `0★`. El tier que gestiona el **plan individualizado** del alumno con discapacidad (`IEP generator`, `31` repos) tiene **una sola fila con licencia y tiene `1★`**. ⇒ **El esfuerzo abierto del mundo se concentra donde el obligado es una empresa con un sitio web, y se evapora donde el beneficiario es un niño sin voz.** **Comercialmente: no hay nada que comprar en el extremo caro del plano, así que todo encargo serio allí es a medida — y el presupuesto hay que defenderlo con estas cifras, no con adjetivos.**
2. ⚠️ **DOS DE LAS TRES PIEZAS MÁS ESPECÍFICAMENTE EDUCATIVAS DEL TIER NO TIENEN LICENCIA, y la ausencia está PROBADA, no supuesta.** `igoldstein19/waypoint-challenge` (el **único servidor MCP** del plano) y `100205ivan/EyeEP` no sirven concesión en `33` sondas cada uno. ⇒ **El patrón de la flota se repite con una vuelta de tuerca: aquí no es que el agente no exista — es que existe y NO SE PUEDE USAR.** **Un filtro por estrellas los habría descartado por pequeños; un filtro por licencia los descarta por ILÍCITOS, que es la razón correcta y la que sobrevive a una revisión de legales.**
3. 🟢 **LA FILA QUE HAY QUE USAR HOY ES `daisy/ace`, Y LA RAZÓN NO ES TÉCNICA SINO DE GOBERNANZA.** Es el único sub-tier del plano donde **quien ESCRIBE la norma (DAISY Consortium) también EMBARCA el validador bajo licencia permisiva** (MIT, en `LICENSE.txt`, empujado el mismo día de este pase). ⇒ **Riesgo de divergencia norma-herramienta ≈ 0.** Si el encargo toca material didáctico, **integrar, no construir.**

### 🔴 Rechazadas en este pase — tres direcciones que habrían pasado un filtro de estrellas
- ⛔ **`inkroom/iepub` (`11★`)** — primer resultado por estrellas de `IEP generator` y es **un generador de EPUB en Rust**: `IEP` ⊂ `iepub`. **Especie de ruido #30: el acrónimo de la educación especial colisiona con un formato de libro, en el mismo sector.**
- ⛔ **`FascoHub/IEP-Generator`, `FascoHub/New-IEP-Generator`, `FascoHub/Python-IEP-Generator`** (`1★` cada uno, **sin licencia, ausencia probada con `33` sondas en el primero**) — **el TRABAJO DE CURSO DUPLICADO, confirmado en TERCERA industria** tras `technology` («ToyCraft Tales») y `p1071`.
- ⛔ **`Manavarya09/design-extract` (`5.282★`) y `codingstella/Lightswind-UI-Library` (`1.296★`)** — encabezan `accessibility MCP server` (`824` repos) y **ninguno es del plano**: son extracción de Figma y una librería de UI. **Consulta SATURADA Y RETIRADA.**

## El tier de agentes de la EJECUCIÓN DEL BORRADO: **`19` filas reales, `12` con licencia OSI LEÍDA BYTE A BYTE, `6` con AUSENCIA PROBADA con `52` sondas y `1` que NO ES CÓDIGO ABIERTO aunque GitHub la publique como `NOASSERTION`** — añadido `p1073`

🔵 **Plano (pase 35).** No es el PLAZO —esta KB lo midió en `p772`–`p776` y tiene el reloj como unión etiquetada `{duration | purpose_test | none | unmeasured}`—, es **el ACTO**: ¿quién EJECUTA la destrucción, qué PRUEBA queda de que ocurrió, y qué la SUSPENDE? **Censo anclado ANTES de buscar y corrido DOS VECES (`1071-R1`, vivos/totales): `certificate of destruction` `0`/`0`, `legal hold` `0`/`0`, `right to erasure` `0`/`0`, `storage limitation` `0`/`0`, `crypto-shredding` `0`/`0`, `disposition schedule` `0`/`0`, `wipeout` `0`/`0` — SIETE términos en cero absoluto.** Plano virgen CONFIRMADO, no supuesto.

🔴🔴 **Y EL CENSO CONFIRMA EL HALLAZGO HEREDADO (§148) CON UN CASO LIMPIO, porque los MECANISMOS del plano SÍ estaban medidos y su DEBER no: `tool_dataprivacy` `23`/`87` y `retirement` `62`/`127` — pero ATRIBUIDOS UNO POR UNO, los `23` están `15` en `repos/trending.md` y `5` en `agents/trending.md`, y los SEIS ESTANTES CURADOS (`agents/top.md`, `repos/foundations.md`, `verticals/solutions.md`, `intel/market.md`, `intel/trends.md`, `compose/patterns.md`) suman `tool_dataprivacy` `0`, `erasure` `0` y `retirement` `2`.** ⇒ **La máquina de borrar del LMS más desplegado del mundo llevaba veinte pases VISTA en los registros append-only y NUNCA ESTANTERIADA.** ★★★ **REGLA NUEVA Y BARATA (`1073-R1`): un término con decenas de menciones puede seguir siendo plano virgen si TODAS viven en los registros de paso. CENSAR LOS ESTANTES CURADOS APARTE DE LOS REGISTROS — son dos cifras, no una, y sólo la primera dice si algo está REALMENTE en la KB.**

| # | agente / herramienta | ★ / forks | licencia (bytes / `sha256`, leída en `raw.githubusercontent.com`) | qué hace en el plano | adoptable |
|---|---|---|---|---|---|
| 1 | [`everest-engineering/axon-crypto-shredding-extension`](https://github.com/everest-engineering/axon-crypto-shredding-extension) | `10` / `3` | **Apache-2.0** · `11.345 B` / `e8732fa30a42` | *Crypto-shredding* para aplicaciones Axon de *event sourcing*: borra la CLAVE, no el evento — la única vía de borrado cuando el almacén es inmutable por diseño | 🟢 **sí — y es EL TECHO DE ESTRELLAS DEL PLANO CON LICENCIA OSI** |
| 2 | [`LangerSword/jverifydestroy`](https://github.com/LangerSword/jverifydestroy) | `5` / `0` | **MIT** · `1.072 B` / `94976fe1a2a1` | Verificación de destrucción de soporte; empujado `2026-11-11` | 🟢 **sí** |
| 3 | [`CyberKareem/SecureAutomatedPurge-USB`](https://github.com/CyberKareem/SecureAutomatedPurge-USB) | `4` / `0` | **MIT** · `1.072 B` / `d66e84cfb195` | Purga automatizada de soportes extraíbles alineada a NIST SP 800-88 | 🟢 **sí** |
| 4 | [`KodyDennon/DriveWipe`](https://github.com/KodyDennon/DriveWipe) | `3` / `2` | **Apache-2.0** · `LICENSE-APACHE` `11.358 B` / `cfc7749b96f6` | Borrado seguro de unidad con registro del resultado; empujado `2026-12-03` | 🟢 **sí** |
| 5 | [`mJIAYI1/Proof-of-Deletion`](https://github.com/mJIAYI1/Proof-of-Deletion) | `1` / `0` | **Apache-2.0** · `11.360 B` / `584d7b424888` | **Prueba criptográfica de borrado** — el artefacto que el deber exige y que ningún estatuto sabe pedir | 🟢 **sí** |
| 6 | [`elouahidiahmed/veripurge`](https://github.com/elouahidiahmed/veripurge) | `1` / `0` | **MIT** · `1.072 B` / `56b9a542ad00` | Verificación de purga con constancia; la pieza más cercana a un **certificado de destrucción** | 🟢 **sí** |
| 7 | [`noamrazbuilds/legal-hold-manager`](https://github.com/noamrazbuilds/legal-hold-manager) | `1` / `0` | **MIT** · `1.090 B` / `5c1168bd8375` | Crea, emite y sigue *legal holds* por custodio: **la ÚNICA implementación OSI de la SUSPENSIÓN del reloj** | 🟢 **sí — y no tiene competencia con licencia** |
| 8 | [`zentrung/atlassian-evidence`](https://github.com/zentrung/atlassian-evidence) | `1` / `0` | **MIT** · `1.068 B` / `cc6df8799c5c` | Exporta historial de Jira/Confluence/Bitbucket como evidencia *tamper-evident*, sólo lectura y verbatim | 🟡 **sí, pero es de pila corporativa, no educativa** |
| 9 | [`Paqads/crypto-shred-engine`](https://github.com/Paqads/crypto-shred-engine) | `0` / `0` | **MIT** · `1.073 B` / `992630a6f40e` | Motor de *crypto-shredding* + **prueba de borrado**: clave AES-256-GCM POR REGISTRO con cifrado de sobre | 🟢 **sí — y es el diseño de referencia del plano pese a `0★`** |
| 10 | [`myleshungerford/ferpa-guardrail`](https://github.com/myleshungerford/ferpa-guardrail) | `0` / `0` | **MIT** · `1.073 B` / `edd65a8496f1` | *Guardrail* FERPA para agentes de código: impide que el PII del alumno entre en el contexto del modelo; empujado `2026-12-04` | 🟢 **sí — Y ES LA ÚNICA PIEZA ESPECÍFICAMENTE EDUCATIVA DEL TIER** |
| 11 | [`JoshuaStorm1017/holdstuff`](https://github.com/JoshuaStorm1017/holdstuff) | `0` / `0` | **MIT** · `1.072 B` / `cea6331545b8` | *Legal hold* y preservación para *e-discovery*, autoalojado | 🟢 **sí** |
| 12 | [`samspade21/ThreadLight`](https://github.com/samspade21/ThreadLight) | `0` / `0` | **Apache-2.0** · `11.354 B` / `5054393c14b3` | *Legal hold* y revisión de Slack para equipos legales; empujado `2026-11-02` | 🟡 **sí, para el canal de mensajería del centro** |
| 13 | [`mattermost/mattermost-plugin-legal-hold`](https://github.com/mattermost/mattermost-plugin-legal-hold) | `7` / `7` | 🔴🔴 **NO ES CÓDIGO ABIERTO: «Mattermost Source Available License»** · `2.551 B` / `9c48deab8f3a` — GitHub la sirve como **`NOASSERTION`** | *Legal hold* sobre la mensajería del centro: **el artefacto de SUSPENSIÓN más adoptado del mundo abierto** | 🔴 **NO — prohíbe por escrito distribuir, y exige suscripción Enterprise para producción** |
| 14 | [`joelhagvall/data-wipe-mailer`](https://github.com/joelhagvall/data-wipe-mailer) | `53` / `9` | ⛔ **SIN LICENCIA — ausencia PROBADA con `52` sondas** (`13` nombres × `4` ramas, `1072-R2`) | Automatiza el aviso de borrado al interesado: **encabeza `right to erasure` en todo GitHub** | 🔴 **NO — sin concesión no hay derecho de uso** |
| 15 | [`DannnyzZ/CipherPurge`](https://github.com/DannnyzZ/CipherPurge) | `9` / `2` | ⛔ **SIN LICENCIA — `52` sondas** | Purga por cifrado; encabeza `NIST 800-88` | 🔴 **NO** |
| 16 | [`mustafakhaleddev/filament-record-freezer`](https://github.com/mustafakhaleddev/filament-record-freezer) | `3` / `2` | ⛔ **SIN LICENCIA — `52` sondas** | **«Congela» un registro** en un panel Filament: la primitiva exacta del *legal hold* a nivel de fila | 🔴 **NO — y es la pérdida más dolorosa del tier** |
| 17 | [`florian-trehaut/gdpr-crypto-shredding`](https://github.com/florian-trehaut/gdpr-crypto-shredding) | `3` / `0` | ⛔ **SIN LICENCIA — `52` sondas** | *Crypto-shredding* orientado explícitamente al RGPD | 🔴 **NO** |
| 18 | [`RafalW3bCraft/GhostAudit-Orchestrate-2026`](https://github.com/RafalW3bCraft/GhostAudit-Orchestrate-2026) | `1` / `0` | ⛔ **SIN LICENCIA — `52` sondas** | **Agente de auditoría asistido por IA que VERIFICA el borrado de datos personales en sistemas distribuidos**: el único artefacto de CLASE AGENTE del plano entero | 🔴 **NO — y es la ausencia de licencia más cara del pase** |
| 19 | [`Zubimendi/archive-vault`](https://github.com/Zubimendi/archive-vault) | `0` / `0` | ⛔ **SIN LICENCIA — `52` sondas; y NO sirve `README` ni licencia en su rama por defecto (`master`), así que su EXISTENCIA se verificó aparte con `master/.gitignore` → `200`** | 🔵 **La DESCRIPCIÓN ARQUITECTÓNICA más completa del plano entero, y es de un repo de `0★`:** retención como **configuración declarativa** (*«not scattered DELETE statements»*), **anonimización en cascada entre varios almacenes modelada como SAGA** (cada almacén es un paso con su propia compensación y reintento) y **claves de cifrado POR INQUILINO** para *crypto-shredding* | 🔴 **NO — sin concesión no hay derecho de uso, y es la pérdida de diseño más grande del pase** |

### Las cuatro lecturas que este tier obliga

1. 🔴🔴 **EL ARTEFACTO MÁS ADOPTADO DE LA SUSPENSIÓN DEL RELOJ NO ES CÓDIGO ABIERTO, Y GITHUB NO LO DICE.** `mattermost-plugin-legal-hold` (`7★`, el techo de `legal hold`) se sirve con el campo de licencia en **`NOASSERTION`**, que un filtro automático lee como *«desconocida»*. **Leído entero —`2.551 B`, lo exige `1072-R4`— dice literalmente: *«it is forbidden to copy, merge, publish, distribute, sublicense, and/or sell the Software»*, y condiciona el USO EN PRODUCCIÓN a tener una suscripción Mattermost Enterprise válida para el número correcto de usuarios.** ⇒ ★★★ **`1072-R4` NECESITA UNA CUARTA FORMA. Tenía CONCEDE · APUNTA · SUPLEMENTA; falta PROHÍBE: un fichero que ocupa el sitio de la licencia y RETIRA el derecho que el lector espera encontrar.** 🔴 **Y la tercera forma es la peligrosa en la dirección contraria a `bookworm`: allí el riesgo era llevarse copyleft creyendo permisiva; aquí es llevarse PROPIETARIA creyendo abierta, con `NOASSERTION` como única señal.**
2. 🔴 **EL TECHO DE ESTRELLAS DEL PLANO ENTERO (`53★`) NO TIENE LICENCIA, Y EL TECHO CON LICENCIA OSI ES `10★`.** Medido por consulta: `"right to erasure"` **`41` repos**, techo `53★` **sin licencia**; `"crypto-shredding"` **`95`**, techo `10★` Apache-2.0; `NIST 800-88` **`76`**, techo `9★` **sin licencia**; `"legal hold"` **`93`**, techo `7★` **source-available**; `"certificate of destruction"` **`8`**, techo `1★`; `"proof of deletion"` **`3`**, techo `1★`; `"disposition schedule"` **`1`**, `0★`, sin licencia. ⇒ **Compárese con el plano que `p1072` midió: `1.207` repos y techo `31.322★` para comprobar si una PÁGINA es accesible. El mundo abierto tiene tres órdenes de magnitud más de esfuerzo en COMPROBAR LA FACHADA que en DESTRUIR EL EXPEDIENTE.** **Comercialmente: no hay nada que comprar aquí, así que todo encargo de fin de vida del dato es a medida — y el presupuesto se defiende con estas siete cifras.**
3. 🟢 **LA FILA QUE HAY QUE USAR HOY ES `Paqads/crypto-shred-engine`, Y TIENE `0★`.** Es la única que resuelve las TRES preguntas del plano a la vez: borra (clave AES-256-GCM **por registro**), **prueba** que borró, y lo hace sin tocar el almacén inmutable. **La decisión no se toma por adopción —no hay adopción que medir en este plano— sino por ARQUITECTURA.** ⚠️ **`0★`/`0` forks: leer el código antes de depender de él; aquí la estrella no informa de nada.**
4. ⚠️ **`0` forks con estrellas sigue siendo el indicador más barato (`p1072`), pero este tier añade el complementario: `9` forks SIN LICENCIA (`data-wipe-mailer`) es PEOR que `0` forks, porque significa que nueve equipos ya se llevaron código que no tienen derecho a usar.**

### 🔴 Rechazadas en este pase
- ⛔ **`Sfedfcv/redesigned-pancake` (`287★`, sin licencia, `push 2021`)** — encabezó `retention policy as code`. **SEGUNDO PASE CONSECUTIVO que lo captura** (`p1072` lo rechazó por encabezar dos consultas sin término común). ⇒ ★ **Ya no es anécdota: es una ESPONJA DE DESCRIPCIÓN ESTABLE que cae en consultas de planos no relacionados. AÑÁDASE A UNA LISTA DE EXCLUSIÓN PERMANENTE en vez de volver a razonarla cada pase.**
- ⛔ **`"storage limitation"` (`22` repos, techo `131★` `agektmr/BrowserStorageAbuser`)** — **FALSO AMIGO TOTAL: `storage limitation` es el principio del art. 5(1)(e) del RGPD, pero en GitHub significa CUOTA DE ALMACENAMIENTO DEL NAVEGADOR.** Consulta RETIRADA. **Especie de ruido nueva: el término jurídico y el término de ingeniería son idénticos y no comparten ni un repositorio.**
- ⛔ **`"retention schedule"` (`41` repos, techo `8★` `giancarlopetrini/aws-snapshot-automation`)** — el techo es automatización de *snapshots* de AWS. **El término documental está colonizado por el término de infraestructura.** Consulta RETIRADA.
- ⛔ **`"records management" retention destruction` → `0` repos.** **No es que el techo sea bajo: la intersección NO EXISTE en GitHub.**

## El tier de agentes de la DECLARACIÓN DE ACCESIBILIDAD: **`23` filas reales, `19` con licencia LEÍDA BYTE A BYTE, `3` con AUSENCIA PROBADA con `56` sondas cada una, `1` MODIFICADA que GitHub sirve como canónica y `1` que SE DECLARA NO-OSI EN SU PRIMER PÁRRAFO** — añadido `p1074`

🔵 **Plano (pase 36).** No es COMPROBAR la accesibilidad —esta KB lo tiene estanteriado desde hace pases (`veraPDF` `19` menciones en estantes curados, `pa11y` `14`, `WCAG` `13`, `axe-core` `11`)—, es **DECLARARLA**: el artefacto firmado que un contrato público exige antes de comprar. **Censo anclado ANTES de buscar, con las DOS cifras que manda `1073-R1` (estantes curados / registros append-only): `accessibility conformance report` `0`/`0`, `declaración de accesibilidad` `0`/`0`, `PDF/UA` `0`/`7`, `accessibility statement` `2`/`0`, `VPAT` `4`/`2`. ⇒ **EL VERBO «DECLARAR» ESTÁ VIRGEN EN LOS SEIS ESTANTES CURADOS MIENTRAS EL VERBO «COMPROBAR» ESTÁ SATURADO.**

🥇🥇 **LA ASIMETRÍA DEL PLANO, MEDIDA EN GITHUB Y NO INFERIDA: `axe-core` `1.345` repositorios · `pa11y` `449` · `"WCAG" audit report` `217` · `"accessibility statement"` `107` · `VPAT accessibility` `63` · `"accessibility conformance report"` **`23`** · `"accessibility statement" generator` `17` · `"Section 508" report` `17` · `"declaración de accesibilidad"` **`1`**.** ⇒ ★★★ **`1.345 : 23` = **`58×`**. EL MUNDO ABIERTO TIENE CINCUENTA Y OCHO FORMAS DE COMPROBAR POR CADA UNA DE DECLARAR, Y LO QUE LA LEY PIDE ES LA DECLARACIÓN. El comprador público no compra un informe de `axe`: compra una afirmación fechada, versionada y firmada contra una norma nombrada. Ese artefacto es el hueco.**

| # | agente / herramienta | ★ / forks | licencia (bytes / `sha256`, leída en `raw.githubusercontent.com`) | qué hace en el plano | adoptable |
|---|---|---|---|---|---|
| 1 | [`GSA/openacr`](https://github.com/GSA/openacr) | `129` / `36` | 🔵 **LICENCIA PARTIDA (sexta forma, ver `1074-R1`)** · `LICENSE.md` `2.629 B` / `f19016be10ea` — **CC0-1.0 + dominio público de EE. UU. para el proyecto, W3C Software and Document Notice para los ficheros de datos de WCAG** | **EL formato legible por máquina del *Accessibility Conformance Report*.** Es el techo de estrellas del plano y el único artefacto con respaldo estatal (GSA, EE. UU.) | 🟡 **sí, pero LEER EL REPARTO: lo que más querrías reutilizar —la tabla de criterios WCAG— es justo la parte que NO está en dominio público** |
| 2 | [`CivicActions/accessibility`](https://github.com/CivicActions/accessibility) | `34` / `15` | **CC-BY-SA-4.0** · `LICENSE.md` `17.058 B` / `bf98f453ff49` (GitHub decía `NOASSERTION`) | Sitio de recursos de accesibilidad y VPAT para administración pública | 🟡 **es CONTENIDO, no código, y es SHARE-ALIKE: cítese, no se absorba en un entregable cerrado** |
| 3 | [`kinti/a11y-toolkit`](https://github.com/kinti/a11y-toolkit) | `30` / `1` | **MIT** · `1.083 B` / `9798e420f762` | Capa de accesibilidad WCAG 2.2 para agentes de código: auditoría estática y renderizada | 🟢 **sí — y empujado `2026-12-08`, el repositorio más fresco del tier** |
| 4 | [`GSA/openacr-editor`](https://github.com/GSA/openacr-editor) | `27` / `22` | 🔵 **LICENCIA PARTIDA** · `LICENSE.md` `2.207 B` / `0acf6dd26155` | **El editor que PRODUCE el ACR en formato OpenACR.** Razón forks/estrellas `0,81×`: se bifurca casi tanto como se marca, señal de uso real y no de colección | 🟢 **sí — es la pieza que el plano necesita y la que ya existe** |
| 5 | [`Nordic-Accessibility-Community-Group/en-301-549-resources-and-eaa-monitoring`](https://github.com/Nordic-Accessibility-Community-Group/en-301-549-resources-and-eaa-monitoring) | `22` / `14` | **MIT** · `1.093 B` / `e529b1022437` | Cómo se entiende la EN y **cómo MONITORIZA cada país** — el mapa de quién vigila la declaración | 🟢 **sí, y es la única fuente abierta que trata la VIGILANCIA y no la norma** |
| 6 | [`holmdigital/a11y-hd`](https://github.com/holmdigital/a11y-hd) | `9` / `1` | **MIT** · `1.072 B` / `24da7435221d` | **Mapea cada fallo WCAG a la EN 301 549 Y a la ley nacional de `17` jurisdicciones** | 🟢 **sí — ES LA PIEZA DE TRADUCCIÓN QUE EL PLANO PEDÍA, y es MIT** |
| 7 | [`AngComply/section-508-documentation-templates`](https://github.com/AngComply/section-508-documentation-templates) | `1` / `0` | **MIT** · `1.073 B` / `af520f4abc56` | Plantillas ACR/VPAT, auditoría y remediación para Section 508 | 🟢 **sí** |
| 8 | [`aaact-aatia/a11y-req`](https://github.com/aaact-aatia/a11y-req) | `4` / `4` | **MIT** · `1.068 B` / `47ca196ed86d` | **Generador de REQUISITOS de accesibilidad para CONTRATACIÓN de TIC** (programa AAACT, Canadá) — el único artefacto del plano que mira desde el lado del COMPRADOR | 🔴 **ARCHIVADO (`archived: true`, último empuje `2022-09-08`): úsese como especificación, no como dependencia** |
| 9 | [`accessibility-luxembourg/a11yStatementGen`](https://github.com/accessibility-luxembourg/a11yStatementGen) | `3` / `1` | **MIT** · `LICENSE.md` `1.090 B` / `5c7cef0db6b1` | Generador de declaración de accesibilidad **escrito por un gobierno** (Service information et presse, Luxemburgo) para su sector público | 🟢 **sí — procedencia ESTATAL y licencia permisiva: la mejor combinación del tier para una propuesta** |
| 10 | [`pisan-labs/acr-draft`](https://github.com/pisan-labs/acr-draft) | `2` / `0` | **MIT** · `1.068 B` / `d6dc3e9441c3` | Redacta un ACR **«honesto»** (VPAT 2.5, edición WCAG); empujado `2026-11-27` | 🟢 **sí — y la palabra «honesto» en su propia descripción es la tesis del plano** |
| 11 | [`glennphilp/a11y-analyzer`](https://github.com/glennphilp/a11y-analyzer) | `2` / `2` | **MIT** · `1.067 B` / `a20d9ae86ab1` | **ANALIZA** ACRs ya emitidos — el lado del comprador que lee la declaración del proveedor | 🟢 **sí, y no tiene competencia abierta en ese lado** |
| 12 | [`MihaelaAghirculesei/bfsg-scanner`](https://github.com/MihaelaAghirculesei/bfsg-scanner) | `2` / `0` | **MIT** · `1.077 B` / `fed68f0bade1` | Rastrea un sitio completo y **mapea cada hallazgo a EN 301 549 / BFSG** (ley alemana); empujado `2026-12-07` | 🟢 **sí** |
| 13 | [`vanctran/ra11y`](https://github.com/vanctran/ra11y) | `2` / `1` | 🔴🔴 **APACHE-2.0 MODIFICADA, Y GITHUB LA SIRVE COMO `Apache-2.0` A SECAS** · `11.290 B` / `82a31eddb100` — concesión (§2, §3) ÍNTEGRA, pero **se borra `reasonable and customary use in` de la cláusula de marcas y se retitula la §9 `Additional Liability` → `Support`** | Escáner multinorma: WCAG 2.2/2.1, Section 508, EN 301 549 | 🟡 **úsese, pero NO se copie su LICENSE a nada: la cláusula de marcas ya no es la de Apache. Detectado por DIFF DE SECUENCIA DE PALABRAS, no por tamaño** |
| 14 | [`EqualDoX/DoX-Validate`](https://github.com/EqualDoX/DoX-Validate) | `2` / `0` | 🔴 **LICENCIA PROPIA QUE SE AUTODECLARA NO-OSI (séptima forma, `1074-R2`)** · `13.404 B` / `b7f4c9658f15` — `LicenseRef-EqualDoX-Attribution-1.0`: *«it is not approved by the Open Source Initiative, and it is not compatible with the GNU General Public License»* | Validador de accesibilidad de PDF (EqualDoX UG, Mannheim) | 🟡 **permite uso comercial gratuito PERO exige enlace público y cita científica, y es INCOMPATIBLE CON GPL: usable, no componible** |
| 15 | [`Technika11y/vpat-generator`](https://github.com/Technika11y/vpat-generator) | `0` / `0` | **Apache-2.0** · `11.341 B` / `453bce2dbc9e` — **`17 B` POR DEBAJO del canónico, y el diff prueba que la ÚNICA diferencia es el apéndice RELLENADO (`[yyyy] [name of copyright owner]` → `2026 Technika11y`)** | **Genera un ACR/VPAT WCAG 2.2 A PARTIR DE LOS RESULTADOS DE CRITERIOS** — exactamente el eslabón que falta entre el comprobador y la declaración; empujado `2026-11-30` | 🟢 **sí — ES LA PIEZA CENTRAL DEL PLANO pese a `0★`** |
| 16 | [`plexusone/openacr-go`](https://github.com/plexusone/openacr-go) | `0` / `0` | **MIT** · `1.076 B` / `9dd59288d1b6` | Biblioteca Go para leer y escribir documentos OpenACR | 🟢 **sí — el SDK que `GSA/openacr` no da con licencia permisiva limpia** |
| 17 | [`raymond8505/storybook-addon-acrs`](https://github.com/raymond8505/storybook-addon-acrs) | `0` / `0` | **MIT** · `1.079 B` / `d4d772bf0580` | *Addon* de Storybook que **genera ACRs desde el sistema de diseño** | 🟢 **sí — y es el único que produce la declaración DESDE EL COMPONENTE, no desde la página** |
| 18 | [`VREAD-corp/declaration-accessibilite`](https://github.com/VREAD-corp/declaration-accessibilite) | `0` / `0` | **MIT** · `1.072 B` / `5fab2c589024` | Generador de declaración **RGAA (Francia) + BFSG (Alemania) + EAA**, todo en el navegador; empujado `2026-10-24` | 🟢 **sí — cubre las dos leyes nacionales EMEA que más se piden** |
| 19 | [`likeBloodMoon/eaa-kit`](https://github.com/likeBloodMoon/eaa-kit) | `0` / `0` | **MIT** · `1.071 B` / `efb2e525ff24` | Auditor WCAG 2.2 AA + generador de declaración para **siete países** de la UE; empujado `2026-12-06` | 🟢 **sí** |
| 20 | [`conveyal/acr`](https://github.com/conveyal/acr) | `0` / `0` | **CC0-1.0** · `7.048 B` / `a2010f343487` — **tamaño y `sha256` que CONFIRMAN la constante CC0 de la flota** | ACRs publicados de un producto real: un EJEMPLO TRABAJADO, no una herramienta | 🟢 **sí, como plantilla de referencia** |
| 21 | [`BIK-BITV/BIK-Web-Test`](https://github.com/BIK-BITV/BIK-Web-Test) | `99` / `25` | ⛔ **SIN LICENCIA — ausencia PROBADA con `56` sondas** (`14` nombres × `4` ramas); existencia verificada aparte por `main/README.md` → `200` | **El procedimiento de prueba ALEMÁN de referencia contra WCAG 2.1 / EN 301 549** (BITV-Test). Empujado `2026-12-07` | 🔴 **NO — y es la pérdida más cara del tier: `99★`, metodología oficial de facto en EMEA, y sin concesión no hay derecho de uso** |
| 22 | [`openstax/accessibility-conformance-reports`](https://github.com/openstax/accessibility-conformance-reports) | `0` / `0` | ⛔ **SIN LICENCIA — `56` sondas**; existencia por `main/README.md` → `200` | **ACRs de OpenStax en el formato legible por máquina OpenACR de la GSA** — el único editor educativo del mundo que publica su declaración como DATO | 🔴 **NO como código, 🟢 SÍ como PRUEBA DE QUE EL PATRÓN YA SE PRACTICA EN EDUCACIÓN** |
| 23 | [`leenabathUSHE/ushe.edu-accessibility-acr`](https://github.com/leenabathUSHE/ushe.edu-accessibility-acr) | `0` / `0` | ⛔ **SIN LICENCIA — `56` sondas**; existencia por `main/README.md` → `200` | Pruebas, seguimiento de incidencias y documentación del **ACR 2026 del Utah System of Higher Education** | 🔴 **NO como código, 🟢 SÍ como PRECEDENTE: un sistema universitario estatal de EE. UU. llevando su ACR en Git** |

### Las cuatro lecturas que este tier obliga

- 🥇 **LA PIEZA QUE FALTA NO FALTA: ESTÁ EN `0★`.** El eslabón comprobador→declaración existe (`Technika11y/vpat-generator`, Apache-2.0, `0★`) y el SDK existe (`plexusone/openacr-go`, MIT, `0★`). **Las dos piezas centrales del plano tienen cero estrellas y licencia permisiva.** ⇒ **Un filtro por adopción las habría descartado a las dos y el plano habría parecido vacío.** Es la tercera vez que esta KB mide lo mismo (`Paqads/crypto-shred-engine` `0★` en `p1073`, `Zubimendi/archive-vault` `0★`); **ya no es anécdota, es la forma del mercado: lo que la ley exige y nadie vende todavía vive en repositorios sin estrellas.**
- 🔴 **EL TECHO DE ADOPCIÓN DEL PLANO NO ES ADOPTABLE, Y POR TRES RAZONES DISTINTAS EN TRES FILAS.** `BIK-BITV` (`99★`) **no concede**; `GSA/openacr` (`129★`) **concede a medias y justo la mitad que importa es la que no**; `CivicActions` (`34★`) **concede con *share-alike* sobre contenido**. ⇒ **Las tres primeras filas por estrellas del plano son las tres que un entregable cerrado NO puede absorber. La cuarta (`kinti/a11y-toolkit`, `30★`, MIT) es la primera utilizable.**
- 🔵 **EDUCACIÓN YA TIENE DOS PRECEDENTES PROPIOS Y NINGUNO TIENE LICENCIA.** `openstax/...-conformance-reports` y `leenabathUSHE/ushe.edu-accessibility-acr`: un editor de libros de texto abierto y un sistema universitario estatal, ambos llevando su declaración en Git, ambos con ausencia de licencia probada a `56` sondas. ⇒ **El patrón del entregable está validado por el propio sector; lo que no está resuelto es el derecho a reutilizar sus plantillas.** **Es la pregunta de licencia más barata que esta KB puede hacer y se nomina para `p1075`.**
- ⚠️ **`VPAT` ES ACRÓNIMO Y SE CENSÓ COMO TAL CON SU ESPACIO DE COLISIÓN MIRADO.** `VPAT accessibility` da `63` y la lectura una a una no encontró homónimos (a diferencia de `ETA`/`ESTA` en travel o `EAA`, que en esta KB mide `0` en estantes y `10` en registros por ser subcadena). **Pero `"declaración de accesibilidad"` mide `1` en TODO GitHub: la forma castellana del artefacto prácticamente no existe como código.**

### 🔴 Rechazadas en este pase

- **`1handcoding/Game-ACR-Example`**, **`examinecom/vpat`**, **`ioppublishing/iopscience-vpat`**, **`arad2904/VPAT-Sample---ACR`**, **`TechDynamism/Network2Work-ACR`**, **`jeff-accessiblu/jeff-accessiblu.github.io`**: son **ACRs PUBLICADOS de un producto concreto**, no herramientas ni plantillas reutilizables. 🔵 **Se citan como denominador —el formato SÍ se practica fuera de educación— y se descartan como fila: un documento de un tercero sobre su propio producto no es un artefacto adoptable.**
- **`goodwitch/ACRT`** (MIT): último empuje **`2019-08-01`**. **Siete años sin tocar y el formato VPAT ha cambiado de versión dos veces desde entonces** ⇒ descartada por rancia, no por licencia.
- **`OpenMandrivaAssociation/texlive-tex-vpat`**: es el VPAT de TeX Live empaquetado para una distribución. **Fuera de plano.**

## El tier de agentes de la COPIA EN FORMATO ACCESIBLE: **`12` filas reales, `9` con licencia LEÍDA BYTE A BYTE, y NINGUNA de las doce nombra el tratado que la vuelve lícita** — añadido `p1075`

> **Ordenado por estrellas, porque en este plano la estrella mide quién fue ADOPTADO y el hallazgo es QUIÉN lo publicó.**

🥇🥇 **EL HALLAZGO DEL TIER, Y ES SOCIOLÓGICO ANTES QUE TÉCNICO: LOS DOS MEJORES AGENTES DEL PLANO LOS PUBLICÓ UNA UNIVERSIDAD, NO UN PROVEEDOR.** `ASUCICREPO/PDF_Accessibility` (**`138★`**, MIT, Arizona State University AI Cloud Innovation Center) y `CUNY-AI-Lab/pdf-accessibility` (MIT) son el techo y la cola del mismo artefacto. ⇒ ***!!! **EN ESTE VÉRTICE EL COMPRADOR ES EL PROVEEDOR. No se entra vendiendo la herramienta: se entra integrando la que el cliente ya escribió, y el `12` de este tier dice que la escribió sin licencia o con una que no es suya.*** !!!

| Agente | Repo | Licencia (leída) | `★` | Qué hace, y qué NO |
|---|---|---|---|---|
| **PDF Accessibility (ASU CIC)** | https://github.com/ASUCICREPO/PDF_Accessibility | **MIT** · `1.064 B`/`5086e7f96808` · titular **ASU CIC** | `138` | Remediación de PDF a escala sobre AWS; etiquetado estructural automatizado. **El techo del plano.** No conoce beneficiario ni frontera. |
| **AI-Powered PDF Accessibility** | https://github.com/AIScientists-Dev/AI-Powered-PDF-Accessibility | 🔴 **NINGUNA** (sondeada) | `11` | Remediación PDF/UA vía **MCP**. 🔵 El único del tier con superficie de agente estándar. **Sin concesión ⇒ no adoptable.** |
| **pdf_accessibility (motor)** | https://github.com/adamopoulosa1980/pdf_accessibility | **Apache-2.0** · `11.358 B`/`cfc7749b96f6` | `9` | Motor de remediación con etiquetado estructural por IA. 🟢 **Su licencia es BYTE-IDÉNTICA a la de `tesseract` (`77.831★`): la misma concesión canónica en un repo de `9★`.** |
| **Omni Describer** | https://github.com/audioses/omni-describer | **MIT** · `1.065 B`/`39ffeeff6b55` | `5` | Audiodescripción de vídeo, imagen y PDF. Es la pieza de **AUDIO**, que el resto del tier no cubre. |
| **alt-text-generator (Vinkle)** | https://github.com/svinkle/alt-text-generator | **MIT** · `1.069 B`/`98b9faa1cfce` | `2` | Descripciones de imagen «objetivas» con IA progresiva. |
| **alt-text-generator (Sugg)** | https://github.com/jsugg/alt-text-generator | **MIT** · `1.072 B`/`34ea4ebd2552` | `2` | Servicio web de texto alternativo automático. ⚠️ **MISMO NOMBRE que la fila anterior, OTRO DUEÑO, los dos vivos.** |
| **pdf-accessibility (CUNY)** | https://github.com/CUNY-AI-Lab/pdf-accessibility | 🔴 **MIT de OTRO** · `1.064 B`/`5086e7f96808` · titular **`ASU CIC`** | `1` | Remedia a WCAG 2.1 AA sobre AWS. **Ver el aviso de abajo: el licenciante no es CUNY.** |
| **ai-accessibility-agent** | https://github.com/vincentcostet/ai-accessibility-agent | **MIT** · `1.070 B`/`cbe1e9ef4010` | `0` | Agente de accesibilidad con generación de texto alternativo. |
| **web-accessibility-harness** | https://github.com/gverafei/web-accessibility-harness | **MIT** · `1.076 B`/`13475e7adf70` | `0` | **Arnés** LLM: contratos de intervención y orquestación de agentes. 🔵 El único que trata la remediación como experimento medible. |
| **accessible-ai-agents** | https://github.com/Swanand33/accessible-ai-agents | **MIT** · `1.082 B`/`0a95b10486f3` | `0` | Multi-agente para accesibilizar contenido (visión). |
| **a11y-agent** | https://github.com/ravibellamkonda/a11y-agent | ⚠️ **AGPL-3.0** · `34.523 B`/`8486a10c4393` | `0` | Acelera la remediación de accesibilidad. 🔴 **El único COPYLEFT FUERTE del tier: desplegable para un cliente, NO empotrable en un SaaS propietario.** |
| **nmnh_image_accessibility** | https://github.com/sidatasciencelab/nmnh_image_accessibility | **MIT** · `1.090 B`/`67a3b571177f` · titular **Smithsonian OCIO Data Science Lab** | `0` | Descripciones de imagen por IA para colecciones del Smithsonian. **El museo, no la escuela.** |

**`12` filas reales. `168★` en total — el `82 %` en una sola fila.** `9`/`12` MIT, `1` Apache-2.0, `1` AGPL-3.0, `1` SIN CONCESIÓN.

### 🔴🔴 El aviso que cambia a quién se cita: `CUNY` sirve la licencia de `ASU`, y GitHub no lo muestra

`CUNY-AI-Lab/pdf-accessibility` sirve un `LICENSE` **byte-idéntico** al de ASU, con la titularidad
literal **`Copyright (c) 2025 ASU CIC`**. **`fork=false` en los DOS.** ASU se creó **2024-09-13**;
CUNY, **2026-03-05**, dieciocho meses después. Pesan **`112.150 KB`** y **`110.590 KB`**.

⇒ 🔴 **El grafo de forks de GitHub NO muestra la dependencia, y lo único que la delata es la
identidad byte a byte del fichero de licencia.** ⇒ 🟢 **CONSECUENCIA: quien adopta «la
herramienta de CUNY» adopta la concesión de ASU, y los arreglos de aguas arriba NO van a llegar
solos porque no existe la arista.** 📌 **Citar el `owner/name` del LICENCIANTE, que aquí no es el
del repositorio.** Ejecutable: `compose/code/p1075-licence-identity` (`same_file()`).

### 🥇🥇 EL CERO QUE DEFINE EL PLANO: **`0` de `12` agentes sabe QUIÉN puede recibir la copia**

Censo del `2026-12-08`, `gh api search/repositories`, el término entre comillas:

| Término | Repos | En plano | Precisión |
|---|---|---|---|
| `"Marrakesh Treaty"` | **`0`** | — | — |
| `"Accessible Books Consortium"` | **`0`** | — | — |
| `"2017/1564"` (la Directiva de la UE) | **`0`** | — | — |
| `"17 U.S.C. 121"` | **`0`** | — | — |
| `"authorized entity"` | `11` | **`0`** | **`0 %`** |
| `"print disabled"` | `8` | `3` | `37,5 %` |
| `"accessible format"` | `292` | no atribuido | — |

⇒ ***!!! **LOS DOCE AGENTES AUTOMATIZAN EL ART. 4(2)(a) DEL TRATADO —HACER LA COPIA— Y NINGUNO
IMPLEMENTA EL 4(2)(b) NI EL 4(2)(c), QUE SON LAS CONDICIONES PARA CONSERVAR LA LIBERTAD:
comprobar que el destinatario es beneficiario, limitar la distribución a beneficiarios y otras
entidades autorizadas, y respetar la integridad de la obra. El tier fabrica la copia y no sabe a
quién puede dársela.*** !!!

📌 **Y eso es exactamente el entregable vendible, porque es la mitad que nadie ha escrito:** no el
remediador (hay `138★` de remediador y está en MIT), sino **la compuerta de elegibilidad** que
decide si esa copia puede salir, y hacia qué país. Receta **P600**.

### ⚠️ Lo que el censo NO dice, dicho para que no se lea como cobertura

- 🔴 **`"Marrakesh" agent` devuelve `3` repos y la precisión es `0 %`**: `laatabix/MarraSIM`
  (simulador de tráfico de la CIUDAD de Marrakech), un *benchmark* de QAOA y un repo de talleres.
  **Serie de ruido #33**, abajo en `intel/trends.md`.
- ⚠️ **`arthurpanhku/DocSentinel` (`92★`, MIT) NO está en la tabla a propósito.** Sale en
  `document remediation LLM agent` y es **ciberseguridad documental**, no accesibilidad. **Atribuido
  y descartado**, no contado.
- 🔴 **`6` de los `8` repos de `"accessibility remediation" agent` están SIN LICENCIA y TODOS a
  `0★`** (`simple2226/a11y-agent`, `sushmitha-krithika/accessibility-agent-poc`,
  `gaurav-nelson/CapyA11y`, `Handsomeboy990/curb`, `NehaChawdipande/accessibility-remediation-agent`,
  `Muneebwasikhan/a11y-agent`). Vivos y recientes; **inservibles por falta de concesión, no por
  calidad**.
- ⚠️ **NO se midió** si alguno de los doce corre dentro de Moodle, Canvas u Open edX. Pendiente.

## El tier de agentes de la ATESTACIÓN DE LA CREDENCIAL ACADÉMICA: **`24` filas reales, `22` con licencia LEÍDA BYTE A BYTE, `2` con AUSENCIA PROBADA con `19` sondas cada una, y el desequilibrio NO está en la calidad sino en el LADO DEL DEBER** — añadido `p1076`

> **Ordenado por el LADO DEL DEBER y luego por estrellas, porque en este plano el lado
> decide:** el deber europeo que entra en vigor el **2026-12-24** obliga a **ACEPTAR** una
> credencial, no a emitirla, y el tier está construido para **EMITIR**. En la propia
> organización de la Comisión Europea la razón es `590★` de emisor contra `132★` de
> verificador — **`4,47:1`**.

🔴🔴 **EL CERO QUE DEFINE EL PLANO, Y NO ES UN CERO DE CAPACIDAD: `1` de los `24` nombra
el instrumento que obliga.** `"2024/1183"` → **`1` repo en todo GitHub**
(`L3-iGrant/eudi-wallet-compliance`, `1★`), y `"eIDAS" diploma` → **`1`**, de
**`2018-09-11`** y sin licencia, es decir anterior a eIDAS 2. El tier sabe hacer
credenciales verificables; **no sabe que el 24 de diciembre alguien tiene que aceptarlas.**

### El lado que el deber OBLIGA: VERIFICAR / aceptar la credencial

| Agente | Repo | Licencia (leída) | ★ | Papel y qué le falta |
|---|---|---|---|---|
| EUDI Verifier Endpoint | https://github.com/eu-digital-identity-wallet/eudi-srv-verifier-endpoint | Apache-2.0 `9.425 B`/`30251107b551` | 68 | **El verificador de referencia de la UE.** `push 2026-12-08`. ⚠️ Estaba en `eudi-srv-web-verifier-endpoint-23220-4-kt`: **renombrado**, mismo `HEAD 545d3c743586` |
| EUDI Web Verifier | https://github.com/eu-digital-identity-wallet/eudi-web-verifier | Apache-2.0 | 38 | Front del verificador. `push 2026-12-08` |
| EUDI Multiplatform Verifier UI | https://github.com/eu-digital-identity-wallet/eudi-app-multiplatform-verifier-ui | **EUPL-1.2** `13.961 B`/`7fe97aa18fcf` | 16 | 🔴 **COPYLEFT**: es app, no librería. No se cierra en un producto propietario |
| EUDI Android Verifier Core | https://github.com/eu-digital-identity-wallet/eudi-lib-android-verifier-core | Apache-2.0 | 5 | ⚠️ `push 2026-07-30`: **el más quieto del lado que obliga** |
| Blockcerts verifier | https://github.com/blockchain-certificates/cert-verifier-js | MIT `1.067 B`/`6ff9a4636560` | 114 | Verifica credenciales académicas. Titular literal `Blockcerts`. `push 2026-12-08` |
| OA Verify | https://github.com/Open-Attestation/oa-verify | Apache-2.0 | 7 | 🔴 **`archived=true`**. Es el verificador del sistema **nacional** de Singapur |
| EUDI wallet compliance | https://github.com/L3-iGrant/eudi-wallet-compliance | Apache-2.0 **VARIANTE** `11.289 B`/`ad44693fcd3e` | 1 | 🥇 **EL ÚNICO REPO DEL MUNDO QUE NOMBRA EL REGLAMENTO.** Autodiagnóstico de conformidad. 🔴 Y su licencia está EDITADA (ver abajo) |

**Suma del lado que obliga: `249★` en `7` filas.** Una de las siete está **archivada** y
otra sirve una Apache-2.0 **modificada en sus cláusulas operativas**.

### El lado que el deber NO obliga: EMITIR / portar la credencial

| Agente | Repo | Licencia (leída) | ★ | Papel |
|---|---|---|---|---|
| ACA-Py | https://github.com/openwallet-foundation/acapy | Apache-2.0 `11.402 B`/`177aa43a6265` | 495 | El agente de credenciales más adoptado. Titular **Province of British Columbia**. ⚠️ Estaba en `hyperledger/aries-cloudagent-python` |
| Blockcerts cert-issuer | https://github.com/blockchain-certificates/cert-issuer | MIT `1.096 B`/`06d87bf42a0a` | 429 | **La imprenta de diplomas del mundo abierto.** Titular `Media Lab Learning Initiative`. 🔴 `blockcerts/cert-issuer` es un **404** |
| Credo-TS | https://github.com/digital-credential-frameworks/credo-ts | Apache-2.0 `11.606 B`/`3821bd64c075` | 364 | Marco de agentes TS. ⚠️ **Ha cambiado de dueño DOS veces** |
| walt.id identity | https://github.com/walt-id/waltid-identity | Apache-2.0 `11.357 B`/`c71d239df917` | 332 | Emisor + verificador + wallet. 🟢 **Reproduce la constante Apache de `p1073`** |
| EUDI Wallet (Android) | https://github.com/eu-digital-identity-wallet/eudi-app-android-wallet-ui | **EUPL-1.2** `13.961 B`/`7fe97aa18fcf` | 245 | La app de referencia. 🔴 Copyleft **con BOM de UTF-8** |
| Bifold Wallet | https://github.com/digital-credential-frameworks/bifold-wallet | Apache-2.0 | 203 | Wallet de titular sobre Credo |
| Procivis One Core | https://github.com/procivis/one-core | Apache-2.0 `11.340 B`/`d3685c06c1d8` | 163 | Pila completa. Titular `Procivis AG` |
| Procivis One Wallet | https://github.com/procivis/one-wallet | Apache-2.0 | 153 | Wallet Apache-2.0 — alternativa **no copyleft** a la app de la UE |
| EUDI Wallet (iOS) | https://github.com/eu-digital-identity-wallet/eudi-app-ios-wallet-ui | **EUPL-1.2** `13.961 B`/`7fe97aa18fcf` | 93 | Byte-idéntica a la Android |
| Identus Cloud Agent | https://github.com/hyperledger-identus/cloud-agent | Apache-2.0 | 96 | Agente de credenciales |
| Learner Credential Wallet | https://github.com/digitalcredentials/learner-credential-wallet | MIT `1.092 B`/`1032f65dd2f6` | 91 | 🥇 **Del MIT Digital Credentials Consortium: el único wallet escrito PARA educación** |
| CREDEBL | https://github.com/credebl/platform | Apache-2.0 `11.380 B`/`080a73226bf8` | 75 | Plataforma de credenciales |
| Sphereon SSI-SDK | https://github.com/sphereon-opensource/SSI-SDK | Apache-2.0 | 75 | SDK. ⚠️ `push 2026-07-03` |
| Open Attestation | https://github.com/Open-Attestation/open-attestation | Apache-2.0 `11.370 B`/`3a932454c909` | 64 | 🔴🔴 **`archived=true`, `push 2025-03-04`.** Titular `Government Technology Agency` (SG) |
| OpenCerts (web) | https://github.com/OpenCerts/opencerts-website | Apache-2.0 | 24 | 🥇 **El sistema NACIONAL de certificados académicos de Singapur.** `push 2026-12-07` |
| OpenCerts (schema) | https://github.com/OpenCerts/open-certificate | Apache-2.0 | 37 | Esquema del certificado. `push 2026-11-20` |
| Sunbird RC | https://github.com/Sunbird-RC/sunbird-rc-core | MIT `1.182 B`/`8686530ab5c7` | 28 | Registro de credenciales. Titular `International Institute of Information Technology` (India) |
| ELMO schemas | https://github.com/emrex-eu/elmo-schemas | 🔴 **DOBLE**: MIT `1.061 B` **+ EUPL-1.2** `13.793 B` | 15 | 🥇 **El esquema del intercambio europeo de expedientes.** GitHub dice sólo MIT |
| Koski → EDC | https://github.com/FindyFi/koski2edc | Apache-2.0 `11.350 B`/`3d4e754b1811` | 0 | Convierte el expediente nacional finlandés a European Digital Credentials. Titular `Findynet Cooperative` |
| PHP European Learning Model | https://github.com/ild-thl/php-european-learning-model | GPL-3.0 | 0 | 🔴 Copyleft fuerte. Construye y valida el European Learning Model |
| APAAR-SETU | https://github.com/DD1370/APAAR-SETU | **NINGUNA** | 0 | Ciclo académico integrado con DigiLocker (India). **Inservible por falta de concesión** |
| Pramaan APAAR Student Hub | https://github.com/Lakshya-16/Pramaan-APAAR-Student-Hub | **NINGUNA** | 0 | ABC/APAAR verificable criptográficamente. `push 2026-12-07` |
| Open Badges spec | https://github.com/1EdTech/openbadges-specification | 🔴 **SIN FICHERO** (19 sondas) | 206 | **El estándar fundacional de la insignia educativa, y no concede nada por escrito** |
| e-Diploma Supplement (eIDAS) | https://github.com/uaegean-i4mLab/e-Diploma-Supplement-Service-web-app | **NINGUNA** | 0 | ⚠️ El ÚNICO repo que une `eIDAS` y `diploma`, y es de **`2018-09-11`**: anterior a eIDAS 2 |

### Lo que este tier NO tiene, dicho como medición

- 🔴 **`0` de los `24` implementa el art. 5f(2)**, que es el que obliga a las partes
  usuarias privadas de los sectores listados a aceptar el wallet desde **2027-12-24**.
- 🔴 **`0` de los `24` emite en el formato que exige la ÚNICA jurisdicción con deber de
  EMISIÓN en vigor.** Brasil pide **XML + XAdES + certificado ICP-Brasil A3 o superior**;
  el censo da `"diploma digital" XAdES` → **`0`**, `"ICP-Brasil" diploma` → **`0`**,
  `XAdES diploma` → **`0`**, `"Portaria 554"` → **`0`**. **Cuatro ceros limpios.**
- ⚠️ **NO se midió** si alguno de los `24` corre dentro de Moodle, Canvas u Open edX
  como módulo instalable. Se midió sólo el rastro en el código de las LMS (ver
  `verticals/solutions.md`).
- ⚠️ **NO se midió** ninguna pieza de origen africano ni de Oriente Medio en este plano.

## El tier de agentes de la VERIFICACIÓN DE LA EDAD: **`14` filas reales, `14` con URL y licencia verificadas hoy, y `6` de ellas en el lado que la ley obliga** — añadido `p1077`

**El DÉCIMO VÉRTICE de esta KB.** `p1076` lo nominó con el censo a medias y escribió «NO HAY QUE BUSCARLO, HAY QUE MEDIRLO». Medido: la organización `eu-digital-identity-wallet` tiene **`83` repos** y contiene **dos planos**; el segundo es `av-*` (*age verification*), **`14` repos, `480★`**, y el censo de `p1076` se reproduce **exactamente**.

| Pieza | Repo | Licencia | ★ | Papel y estado medido |
|---|---|---|---|---|
| AV wallet (Android) | https://github.com/eu-digital-identity-wallet/av-app-android-wallet-ui | EUPL-1.2 | 310 | 🥇 **El repo #1 del plano, y es del lado TITULAR, no del que obliga.** `push 2026-11-07` |
| AV technical specification | https://github.com/eu-digital-identity-wallet/av-doc-technical-specification | 🔴 **NOASSERTION** | 99 | **El repo #2 y el más citable, con la licencia ILEGIBLE.** Fichero NO leído (`G1077-3`). `push 2026-09-02` |
| ZKP de edad sobre ICAO | https://github.com/eu-digital-identity-wallet/av-lib-android-zkp-age-icao | Apache-2.0 `11.357 B`/`b529026153b1` | 20 | 🥇 **Prueba de conocimiento cero contra el chip del pasaporte (ICAO MRTD).** Leído del fichero. `push 2026-05-21` |
| AV wallet (iOS) | https://github.com/eu-digital-identity-wallet/av-app-ios-wallet-ui | EUPL-1.2 | 20 | Gemelo iOS del repo #1. `push 2026-10-15` |
| Verificador web (UI) | https://github.com/eu-digital-identity-wallet/av-web-verifier-ui | Apache-2.0 | 15 | **Lado VERIFICADOR.** La pieza más estrellada de la mitad que obliga, con `15★`. `push 2026-06-22` |
| Emisor de referencia (Python) | https://github.com/eu-digital-identity-wallet/av-srv-web-issuing-avw-py | Apache-2.0 | 5 | Lado EMISOR. `push 2026-05-15` |
| Verifier endpoint (viejo) | https://github.com/eu-digital-identity-wallet/av-srv-web-verifier-endpoint-23220-4-kt | Apache-2.0 | 4 | 🔴🔴 **`archived=true`. `HEAD 4dc5b926e3f0`.** Conserva las estrellas que su sustituto no tiene. `push 2026-01-26` |
| Longfellow ZKP (iOS) | https://github.com/eu-digital-identity-wallet/av-lib-ios-longfellow-zkp | Apache-2.0 | 4 | 🟢 **`push 2026-12-08` — el día antes de medir. Borde vivo del plano.** ZKP sobre mdoc |
| W3C Digital Credentials API (iOS) | https://github.com/eu-digital-identity-wallet/av-lib-ios-w3c-dc-api | Apache-2.0 | 2 | 🟢 **`push 2026-12-08`, también de ayer.** La API del navegador |
| Verificador de cine | https://github.com/eu-digital-identity-wallet/av-verifier-frontend-cinema | Apache-2.0 | 1 | Lado VERIFICADOR. El caso de uso de referencia (sala de cine). `push 2026-06-22` |
| DC API backend | https://github.com/eu-digital-identity-wallet/av-dc-api-backend | Apache-2.0 | 0 | Lado VERIFICADOR **a `0★`**. `push 2026-07-01` |
| Trust validator | https://github.com/eu-digital-identity-wallet/av-srv-trust-validator | Apache-2.0 | 0 | 🔴 **Lado VERIFICADOR a `0★`, y es el validador de CONFIANZA.** `push 2026-10-12` |
| Verifier endpoint (nuevo) | https://github.com/eu-digital-identity-wallet/av-srv-verifier-endpoint | Apache-2.0 | 0 | 🔴 **El sustituto VIVO del archivado, a `0★`. `HEAD 130befc0ee8d` — DISTINTO del viejo.** `push 2026-09-14` |
| Demo bancaria de oferta | https://github.com/eu-digital-identity-wallet/av-banking-demo-credential-offer-app-android | 🔴 **NINGUNA** | 0 | **La única `app` del plano SIN licencia** — rompe la regla `apps = EUPL`. `push 2026-05-05` |

### La aritmética por VERBO, que es el hallazgo del pase

| Lado | Repos | ★ | Archivados | A `0★` |
|---|---|---|---|---|
| MONEDERO (titular) | `2` | `330★` | `0` | `0` |
| EMITIR | `2` | `5★` | `0` | `1` |
| **VERIFICAR (parte usuaria — la que obliga el art. 5f)** | **`6`** | **`20★`** | **`1`** | **`3`** |
| Librerías ZKP / API | `3` | `26★` | `0` | `0` |
| Especificación | `1` | `99★` | `0` | `0` |
| **TOTAL** | **`14`** | **`480★`** | **`1`** | **`4`** |

⇒ ***!!! **`MONEDERO : VERIFICAR = 330 : 20 = 16,50 : 1`. `p1076` midió en el plano de identidad `EMITIR : VERIFICAR = 590 : 132 = 4,47 : 1`. **LA ASIMETRÍA ES `3,7×` PEOR AQUÍ**, y la verificación de la edad es justamente el plano donde el deber recae sobre la PARTE USUARIA. El tier no está sólo construido en la mitad equivocada: **está tanto más sesgado cuanto más obliga esa mitad.*** !!!

🟢 **La regla de licencia por rol de `p1076` SE REPRODUCE en un segundo plano de la misma organización, y sin excepción en las piezas de referencia:** `apps = EUPL-1.2` (**2 de 2**), `librerías = Apache-2.0` (**3 de 3**), `servidores = Apache-2.0` (**4 de 4**). 📌 **La consecuencia de arquitectura heredada se confirma: se construye sobre las LIBRERÍAS (Apache-2.0, permisiva), no partiendo de la app de referencia (EUPL-1.2, recíproca).** ⚠️ **La única excepción es `av-banking-demo-credential-offer-app-android`: una `app` con licencia NINGUNA, no con EUPL. La regla cubre las apps de referencia, no todo lo que se llame `app`.**

### Identidad: un MODO NUEVO para esta KB — SUSTITUCIÓN POR REESCRITURA

`p1076` ancló tres modos (traspaso de dueño, un repo con dos nombres, la organización de marca sin artefactos) y `technology-pase32` ancló el traspaso frente al fork por el sha compartido. **Aquí aparece el cuarto:**

- `av-srv-web-verifier-endpoint-23220-4-kt` → `exit=0`, **`HEAD 4dc5b926e3f0`**, `archived=true`, `4★`
- `av-srv-verifier-endpoint` → `exit=0`, **`HEAD 130befc0ee8d`**, vivo, `0★`

**Los dos resuelven y los HEAD son DISTINTOS**, así que no es un traspaso (en un traspaso el sha es el MISMO en las dos direcciones) ni un renombrado. Es una **reescritura que sustituye**. ⇒ 📌 **Y el filo práctico: LAS ESTRELLAS NO MIGRAN EN UNA REESCRITURA. Ordenar este lado del plano por estrellas selecciona el repo ARCHIVADO.** ⚠️ **El motivo del archivado NO está establecido y no lo afirmo (`G1077-5`).**

### Lo que este tier NO tiene, dicho como medición

- 🔴 **`0` de las `14` filas es consumible por una LMS.** `OpenID4VP` → **`0` en Moodle, Canvas, Frappe LMS y Chamilo**, con controles en el mismo canal y repo en **miles** (`user` = 14.976 / 7.440 / 740 / 5.024). **El cero es real, no un fallo de canal.** Ver `verticals/solutions.md`.
- 🔴 **`0` filas de origen LATAM, APAC, africano o de Oriente Medio.** Las `14` son de un solo titular: la Comisión Europea. **Este plano no tiene segunda fuente.**
- ⚠️ **NO se leyó el CÓDIGO de ninguna de las `14`** (`G1077-4`): licencia, metadatos, `HEAD`, `archived`, `pushed_at` y descripción solamente.
- ⚠️ **NO se midió** si la ZKP de `av-lib-android-zkp-age-icao` o de `av-lib-ios-longfellow-zkp` resuelve el predicado «mayor de N» sin revelar la fecha de nacimiento — **que es el único diseño que hace vendible este plano en contexto de menores.** Nominado para `p1078`.

## El tier de agentes de la LICENCIA ILEGIBLE: **`11` filas reales, las `11` con licencia LEÍDA DEL FICHERO o del campo de la API, y la fila más valiosa del tier estaba INVISIBLE para el filtro `license:` de esta KB** — añadido `p1078`

**El verbo del deber de este plano es CLASIFICAR, y lo ejerce un tercero que no es ni el cliente ni el integrador: el clasificador de licencias de la plataforma de alojamiento.** Cuando se rinde escribe `NOASSERTION`, y toda consulta `license:`-scoped de esta flota trata ese acuse como si fuera un hecho sobre los derechos. No lo es.

**Agentes educativos permisivos — censo de hoy, licencia del campo de la API, vivacidad por `exit` de `git ls-remote` (`0` en las `5`, control negativo inventado `128`).**

| agente | repo | ★ | licencia | lenguaje | push | qué hace |
|---|---|---|---|---|---|---|
| AI-For-Beginners | `github.com/microsoft/AI-For-Beginners` | `71.714` | MIT | Jupyter | `2026-12-03` | Currículo de `12` semanas / `24` lecciones; base para un tutor de contenidos propio |
| DeepTutor | `github.com/HKUDS/DeepTutor` | `66.730` | **Apache-2.0** | Python | **`2026-12-10`** | Tutoría personalizada permanente; topics `ai-tutor`, `multi-agent-systems`, `interactive-learning` |
| OpenMAIC | `github.com/THU-MAIC/OpenMAIC` | `46.622` | MIT | TypeScript | **`2026-12-10`** | Aula interactiva multiagente de un clic (lab MAIC, Tsinghua) |
| ai-engineering-hub | `github.com/patchy631/ai-engineering-hub` | `42.351` | MIT | Jupyter | `2026-11-01` | Tutoriales de LLM, RAG y agentes; topics `mcp`, `rag`, `agents` |
| 500-AI-Agents-Projects | `github.com/ashishpatel26/500-AI-Agents-Projects` | `41.248` | MIT | Python | `2026-11-24` | Catálogo de casos de agente por industria, educación incluida |

🟢 **Las `5` son MIT o Apache-2.0 ⇒ las `5` son construibles por Globant sin disparar copyleft.** ⚠️ **Y las dos empujadas HOY son de APAC (HKUDS en Hong Kong, Tsinghua en Pekín): el borde vivo del tier de AGENTES es APAC, mientras el borde vivo del tier de DEBER es EMEA. Dos geografías, y esta KB las venía tratando como un frente único.**

**El lado VERIFICADOR del plano de la edad, ahora medido en CÓDIGO y no sólo en estrellas** (nominación `2` de `p1078`, ejecutada). `6` filas, todas de `github.com/eu-digital-identity-wallet/`:

| repo | ★ | licencia | tamaño | estado | lectura |
|---|---|---|---|---|---|
| `av-web-verifier-ui` | `15` | Apache-2.0 | `270 KB` | live | front de verificación |
| `av-srv-verifier-endpoint` | `0` | Apache-2.0 | `2.195 KB` | live | endpoint vivo (reescritura del archivado) |
| `av-verifier-frontend-cinema` | `1` | Apache-2.0 | `2.606 KB` | live | caso de uso sectorial |
| `av-srv-trust-validator` | `0` | Apache-2.0 | **`339 KB`** | live | **NO está vacío: contesta la especulación de `p1077`** |
| `av-dc-api-backend` | `0` | Apache-2.0 | **`142.053 KB`** | live | **el mayor cuerpo de código del plano, a CERO estrellas** |
| `av-srv-web-verifier-endpoint-23220-4-kt` | `4` | Apache-2.0 | `1.436 KB` | **ARCHIVADO** | sustituido por reescritura, `push 2026-01-26` |

⇒ ***!!! **`MONEDERO : VERIFICADOR` es `16,50 : 1` en estrellas (reproduce a `p1077` exactamente, y su `20★` incluía el archivado) y **`4,72 : 1` en bytes** (`695.402 KB` contra `147.463 KB` vivos). **Las estrellas sobrevaloran la asimetría `4,37×`.** El lado que la ley obliga está hambriento de ATENCIÓN, no de CÓDIGO.*** !!! 📌 **Para dimensionar un encargo, mide BYTES; para medir adopción, mide ESTRELLAS. `p1077` dimensionó con la métrica de adopción.**

⚠️ **NO MEDIDO en estas `6` filas: sigo sin leer el CÓDIGO (`G1077-4` permanece abierto) — tengo tamaño, licencia, HEAD y estado, que es más que `p1077` pero no es el código.** ⚠️ **El MOTIVO del archivado sigue sin establecerse (`G1077-5`); el `push 2026-01-26` y el HEAD distinto sí están verificados.**


## El tier de agentes del REGISTRO AUTOMÁTICO: **`10` filas reales, `6` con licencia LEÍDA DEL ÁRBOL byte a byte, y la fila más grande del tier —`222★`— está licenciada para PROHIBIR exactamente el negocio que un estudio construiría sobre ella** — añadido `p1079`

**El plano.** El duodécimo vértice: el deber de CONSERVAR los registros que el
sistema genera por sí mismo. Tres artículos, tres sujetos distintos del
Reglamento (UE) 2024/1689: **art. 12** obliga al PROVEEDOR a *diseñar* la
capacidad de registro automático; **art. 19(1)** obliga al PROVEEDOR a
*conservar* lo registrado al menos seis meses; **art. 26(6)** obliga al
RESPONSABLE DEL DESPLIEGUE —el colegio, la universidad— a conservar al menos
seis meses los registros que estén bajo su control. Para el Anexo III punto 3
(educación) **se aplica desde el 2027-12-02**, no desde 2026-08-02: el Digital
Omnibus, Reglamento (UE) 2026/1744, lo aplazó, y esta KB ya lo tenía medido.

⚠️ **La asimetría que define el plano, y es nueva respecto de los once vértices
anteriores: el deber de CONSERVAR recae sobre quien NO construye la capacidad de
EMITIR.** Un colegio no puede cumplir el art. 26(6) salvo que su proveedor haya
cumplido el art. 12 antes. No es un plano de dos lados desequilibrados; es un
plano en el que **un lado depende de que el otro ya haya actuado**.

### Las filas

Columna `Licencia` : **`FICHERO`** = leída del árbol byte a byte por este pase;
**`API`** = sólo el campo de la API de GitHub, **fichero NO leído**, declarado
sin medir. La distinción es obligatoria en esta KB desde `p1078`.

| Agente / repo | ★ | Licencia | Fuente | Qué hace en el plano |
|---|---|---|---|---|
| [`el1ght/aulite`](https://github.com/el1ght/aulite) | `222` | ⛔ **BUSL-1.1** `3.483 B`/`77f3f82ba159` | `FICHERO` | Proxy de cumplimiento delante de las llamadas al LLM: audita petición y respuesta y las escribe en una traza. **NO es código abierto** — ver el aviso de abajo. |
| [`systima-ai/aiact-audit-log`](https://github.com/systima-ai/aiact-audit-log) | `9` | **MIT** `1.064 B`/`bbf9f9303ff8` | `FICHERO` | Implementación de referencia del registro del art. 12 para el Vercel AI SDK. **La mayor del tier que un estudio puede usar de verdad.** |
| [`policyrails/infrarails`](https://github.com/policyrails/infrarails) | `5` | `NOASSERTION` | `API` | Carriles de política sobre infraestructura de IA. Licencia **SIN MEDIR** (`G1079-5`). |
| [`AiAgentKarl/agent-audit-trail-mcp`](https://github.com/AiAgentKarl/agent-audit-trail-mcp) | `1` | **MIT** `1.068 B`/`2b723d4e5521` | `FICHERO` | Traza de auditoría de agentes expuesta como servidor MCP. |
| [`Rmasood1122/evidence-verify`](https://github.com/Rmasood1122/evidence-verify) | `1` | `Apache-2.0` | `API` | Verificación de evidencia de cumplimiento. Fichero **SIN LEER**. |
| [`attestly/attestly`](https://github.com/attestly/attestly) | `0` | **Apache-2.0** `11.351 B`/`43b31b5c5021` | `FICHERO` | Atestación de evidencia. ⚠️ **Lleva DOS Apache y sólo una está intacta** — ver `§182`. |
| [`VouchRail/VouchRail`](https://github.com/VouchRail/VouchRail) | `0` | ⚠️ **Apache-2.0 MODIFICADA** `11.309 B`/`9fbcecdb0651` | `FICHERO` | Carriles de evidencia verificable. **GitHub la declara `Apache-2.0` limpia y no lo es** (`§182`). |
| [`synthetic-data-news/ai-decision-logging-spec`](https://github.com/synthetic-data-news/ai-decision-logging-spec) | `0` | **MIT** `1.069 B`/`24314e00c536` | `FICHERO` | Especificación de registro de decisiones de IA. Empujada el 2026-12-09. |
| [`obielin/agenttrace`](https://github.com/obielin/agenttrace) | `0` | `NOASSERTION` | `API` | Trazado de agentes. Licencia **SIN MEDIR**. |
| [`iambilotta/spring-aiact`](https://github.com/iambilotta/spring-aiact) | `0` | `NOASSERTION` | `API` | Arranque del AI Act para Spring. Licencia **SIN MEDIR**. |

**Diez filas, todas con URL comprobada hoy por `git ls-remote` con control
positivo (`torvalds/linux` VIVO) y control negativo (`gmilano/invented-p1079-negative-control`
MUERTO) DENTRO del mismo bucle: `24/24` vivas.** Seis licencias leídas del árbol,
cuatro declaradas sin medir. No hay fila de cabecera ni fila de ejemplo.

### ⛔ El aviso que vale más que la tabla

**`el1ght/aulite` tiene `222★` —`24,7×` más que el siguiente— y un estudio de
servicios NO PUEDE construir sobre ella.** Su `LICENSE.md` es una **Business
Source License 1.1**, y su *Additional Use Grant* dice literalmente que puedes
usar la obra **salvo** para un «Compliance Proxy Service», definido como «a
commercial offering that allows third parties to access the functionality of the
Licensed Work by providing AI request/response compliance auditing as a managed
service». 📌 **Es exactamente el negocio que Globant construiría.** Permite uso
interno, autoalojado para operaciones propias, y uso no comercial, académico y
educativo — **lo que sí sirve a un cliente educativo que se la despliega a sí
mismo, y no al estudio que se la quiere revender como servicio.**

🔵 **Y la fecha importa más que la cláusula:** el `Change Date` es **2029-03-21**,
con `Change License` Apache-2.0. El deber se aplica el **2027-12-02**. **La obra
se vuelve permisiva QUINCE MESES DESPUÉS de que el deber entre en vigor**, es
decir, justo cuando la urgencia de cumplimiento ya ha pasado. El `package.json`
lo dice sin rodeos (`license: BUSL-1.1`, `private: true`), y `src/license.ts` +
`src/license-public.pem` son un verificador de firma RSA con planes `free`/`pro`.

🥇 **Consecuencia metodológica, y es la inversa de `p1078`:** GitHub le asigna
`NOASSERTION`, y **esta vez `NOASSERTION` ES CORRECTO**. `p1078` demostró que el
campo produce ceros FALSOS (OpenOLAT: Apache-2.0 byte-idéntica marcada
`NOASSERTION`). Este pase demuestra que **también produce ceros VERDADEROS**, y
que sólo leer el fichero distingue un caso del otro. El canal más barato y
decisivo fue el MANIFIESTO: `package.json` dice `BUSL-1.1` de frente.

## El tier de OBSERVABILIDAD del registro automático, con la licencia leída del árbol: **`G1079-5` cerrado, y las dos piezas que la laguna señalaba como «las que más importan» (`51.125★`) NO son permisivas — una es Elastic License 2.0 y prohíbe el servicio gestionado, la otra es MIT con exclusión por directorio bajo copyright de ClickHouse, Inc.** — añadido `p1080`

`G1079-5` declaró que **cuatro licencias del tier de agentes y las cinco del tier
de observabilidad** estaban publicadas **por campo de la API, sin leer el
fichero**, y nombró `langfuse` y `phoenix` como «las dos que más importan». Las
he leído. 🔴 **La premisa de la laguna era del revés:** temía un **falso
positivo** del campo, y el campo dice **`NOASSERTION`** en las dos — es decir,
**no afirmó nada falso**. El riesgo real era leer ese `NOASSERTION` como
«desconocido, probablemente bien», y hacerlo habría puesto en una arquitectura de
cliente una pieza que **prohíbe por contrato el negocio del estudio**.

Licencias leídas byte a byte por `raw.githubusercontent.com` el **2026-12-11**,
con **canario de liveness de `raw` por repositorio** (9/9 vivos) y un control
inventado que devolvió `NO LICENCE FILE IN 7 NAMES x 3 BRANCHES`. Estrellas por
`search/repositories` el mismo día.

| Agente / herramienta | ★ | Licencia **LEÍDA DEL ÁRBOL** | bytes / `sha256₁₂` | Campo API | Posición en el plano |
|---|---|---|---|---|---|
| `langflow-ai/langflow` | 157.236 | **MIT** | `1.065 B` / `48d4a7496209` | `MIT` | Orquestación visual; permisiva de punta a punta |
| `browser-use/browser-use` | 123.238 | **MIT** | `1.069 B` / `135c57671b0e` | `MIT` | Control de navegador para el agente verificador |
| `HKUDS/DeepTutor` | 66.893 | **Apache-2.0** (apéndice destrozado, `§6` intacta) | `11.408 B` / `cd2f54e1e506` | `Apache-2.0` | Tutoría; el campo acierta pese al `+51 B` |
| `agno-agi/agno` | 43.465 | **Apache-2.0** (delta `−14 B` inerte) | `11.343 B` / `7504bf0fe32a` | `Apache-2.0` | Marco de agentes |
| `langfuse/langfuse` | 38.500 | ⛔ **MIT con exclusión POR DIRECTORIO** + EE comercial | `1.646 B` / `9ee6ca42e813` · `ee/LICENSE` `2.633 B` / `760f5202be4f` | `NOASSERTION` | Traza de LLM. Las rutas `ee/`, `web/src/ee/`, `worker/src/ee/`, `packages/shared/src/server/ee/` exigen acuerdo con **ClickHouse, Inc.** |
| `Arize-ai/phoenix` | 12.625 | ⛔ **Elastic License 2.0 — NO es open source** | `3.794 B` / `1c5916f5112e` | `NOASSERTION` | Evaluación/traza. **«You may not provide the software to third parties as a hosted or managed service»** |
| `traceloop/openllmetry` | 7.571 | 🟢 **Apache-2.0 BYTE-IDÉNTICA al canon** | `11.357 B` / `c71d239df917` | `Apache-2.0` | **El sustituto permisivo del par anterior** |
| `openlit/openlit` | 3.151 | 🟢 **Apache-2.0** (delta `−11 B` inerte) | `11.346 B` / `ff5c9af5dcef` | `Apache-2.0` | Segundo sustituto permisivo |
| `All-Hands-AI/OpenHands` | **sin publicar** | **MIT** | `1.096 B` / `e1d1fa9f3a8d` | **`422`** | Agente de ingeniería. **No indexable: su ★ no se publica** |

### Las dos prohibiciones, con sus palabras

- **`Arize-ai/phoenix` (ELv2):** *«You may not provide the software to third
  parties as a hosted or managed service, where the service provides users with
  access to any substantial set of the features or functionality of the
  software.»* 📌 **Es la MISMA forma de prohibición que `p1079` encontró en la
  `BUSL-1.1` de `aulite`** («prestar auditoría de cumplimiento de IA como
  servicio gestionado»). **Segunda aparición en dos pases, en el mismo plano, en
  dueños distintos: no es una rareza, es el modelo de negocio del tier.**
- **`langfuse/langfuse`:** el `LICENSE` raíz concede **«MIT Expat»** sólo al
  contenido **fuera** de cuatro directorios nombrados, y remite a `ee/LICENSE`,
  que exige *«a valid Langfuse Enterprise License»* con **Langfuse GmbH o
  ClickHouse, Inc. (including any successor or permitted assignee)»*.
  🔵 **Clase de licencia nueva para esta KB: MIT CON EXCLUSIÓN POR DIRECTORIO.**
  No es open core declarado en prosa: está en el fichero de licencia, y el
  escáner no puede resolverlo porque la frontera es una **ruta**, no un texto.

⚠️ **Lo que NO medí:** `G1079-5` nombraba **nueve** filas (cuatro del tier de
agentes, cinco del de observabilidad). He leído **nueve licencias**, pero no son
necesariamente las mismas nueve: elegí las dos que la laguna priorizaba más siete
vecinas del plano. **Las filas concretas que `G1079-5` enumeraba siguen sin
cotejar una a una** — ver `G1080-6`.

## El tier de agentes de la CUOTA DE PLATAFORMA: **`7` filas reales, las `7` con licencia LEÍDA DEL ÁRBOL byte a byte y `ls-remote` vivo, y el detector de GitHub comete en este tier el error EXACTAMENTE OPUESTO al que comete en el tier de plataformas** — añadido `p1081`

**Qué se buscaba.** Agentes que un estudio pueda poner **encima** de la
plataforma que el cliente ya corre, dado que el `§201` mide que `13` de `15`
plataformas no pueden satisfacer el art. 26(6) por configuración: si el deber no
es satisfacible dentro de la LMS, el agente y su traza viven fuera.

**Cómo se verificó cada fila.** `search/repositories` para ★/licencia/rama por
omisión/`pushed_at` (`gh api repos/{owner}/{repo}` sigue dando `403` en
repositorios no adjuntos, **18.ª confirmación**), `git ls-remote` para liveness,
y **`raw.githubusercontent.com` para los bytes de la licencia**, sondeando
`7` nombres de fichero (`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `license.txt`,
`COPYING`, `mit.LICENSE`, `LICENCE`) sobre la **rama por omisión real**.

| Agente | Repo | ★ | Licencia (API) | Licencia (bytes del fichero) | Titular | Qué hace |
|---|---|---|---|---|---|---|
| DeepTutor | `github.com/HKUDS/DeepTutor` | `66.951` | `Apache-2.0` | `11.408 B` / `cd2f54e1e506` | `Copyright 2025 Data Intelligence Lab, The University of Hong Kong` | Tutoría personalizada permanente; el proyecto educativo más grande del plano |
| OpenMAIC | `github.com/THU-MAIC/OpenMAIC` | `46.902` | `MIT` | `1.065 B` / `ba2525637432` | `Copyright (c) 2026 THU-MAIC` | Aula multiagente: genera diapositivas, cuestionarios y actividades, con corrección y realimentación |
| BloomTutor | `github.com/Li-Evan/BloomTutor` | `362` | `MIT` | `1.069 B` / `7d574cf3632e` | `Copyright (c) 2026 Li Zhengping` | Tutor socrático adaptativo; skill de Claude Code **y** app web autoalojable |
| ai-tutor | `github.com/lynote-ai/ai-tutor` | `209` | `MIT` | `1.063 B` / `7a1aecaf14eb` | `Copyright (c) 2026 Lynote` | Convierte apuntes y PDF en itinerario y cuestionario; **sólo enseña frases que puede citar** |
| lms-front | `github.com/guillermoscript/lms-front` | `52` | `MIT` | `1.072 B` / `49fe7bbe74ba` | `Copyright (c) 2026 Guillermo Marin` | LMS multiinquilino con tutor por **MCP**; el único del tier que es una LMS entera |
| ai-tutor-agent | `github.com/vulinh1704/ai-tutor-agent` | `0` | `MIT` | `1.071 B` / `e70d1d08d60a` | `Copyright (c) 2026 Vu Linh Truong` | Arranque FastAPI + LangGraph con pistas socráticas y **corrección por rúbrica** |
| AI-Teaching-Agent | `github.com/littlecookie0722/AI-Teaching-Agent` | `0` | `MIT` | `1.069 B` / `297c4cba7b33` | `Copyright (c) 2026 littlecookie` | Lado docente: genera prácticas, exámenes y flujos de corrección con DSL y revisión humana |

⚠️ **`2` de las `7` filas tienen `0★`** (`ai-tutor-agent`, `AI-Teaching-Agent`).
**Van en la tabla porque están verificadas, no porque tengan tracción**: repo
vivo, licencia leída por bytes, titular con nombre. **No se recomiendan para
producción; se listan como arranques.** Son `0★`, y decirlo vale más que
inflar el tier.

### La regla de las dos comprobaciones: `7/7` pasan la concesión, `7/7` pasan la atribución

`technology` (`T37-1b`) midió un tier donde `3/3` pasaban el hash de la
concesión y `0/3` la atribución. **Aquí pasan las dos**, y es la primera vez en
la flota: las `6` MIT van de `1.063` a `1.072 B`, **difieren sólo en su línea de
copyright**, y las `6` nombran a un titular **con año** (`2026`). Ningún
`purl authors`, ningún colectivo sin año, ninguna plantilla sin rellenar.

### 🥇🥇🥇 El hallazgo del tier: el MISMO detector comete los DOS errores opuestos, medidos en el mismo pase

`HKUDS/DeepTutor` declara `Apache-2.0` y **la API lo da por LIMPIO**. Medido
contra la constante Apache-2.0 que `p1080` fijó
(`traceloop/openllmetry`, `11.357 B` / `c71d239df917`), el fichero tiene
**`+51 B`** y **`4` mutaciones, `3` de ellas DENTRO del texto normativo**
(concesión `§1`–`§9`: canon `10.145 B` / `6ccaba228d51` vs DeepTutor
`10.152 B` / `b54f5cc1b32f` — **NO son byte-idénticas**):

| Dónde | Canon | DeepTutor | Clase |
|---|---|---|---|
| título | `Apache License` | un espacio inicial más | cosmética |
| `§1` Definiciones | `submitted to Licensor` | `submitted to **the** Licensor` | artículo insertado |
| `§1` Definiciones | `received by Licensor` | `received by **the** Licensor` | artículo insertado |
| `§4(d)` cláusula NOTICE | `excluding **those** notices` | `excluding **any** notices` | **sustitución léxica en texto normativo** |
| apéndice (no normativo) | «We also recommend that a file or class name and description of purpose be included…» | «Please also get an **"Alarm or alarm"** copyright header… (**Alarm is the umbrella trademark for a collection of Open Source projects**)» | **texto de OTRO proyecto** |

⇒ 🔴 **Contrástese con el `§205`: `claroline/Claroline` es AGPL-3 semánticamente
IDÉNTICA (3 bytes de `http`→`https`) y la API dice `NOASSERTION`; `DeepTutor`
lleva `4` mutaciones, una en `§4(d)`, y la API dice `Apache-2.0` limpio.**
**El mismo detector, en el mismo pase, falso-negativo en un caso y
falso-positivo en el otro.** 📌 **Confirma `T37-1` de `technology` —`license.spdx_id`
es un detector de NOMBRE DE FICHERO Y FORMATO, no de licencia— y le añade la
dirección que faltaba: tolera mutaciones del cuerpo y rechaza títulos.**

⚠️ **Y no cierra `G1080-7`.** `p1080` buscaba el origen común de una plantilla
Apache corrupta cuya mutación era una **supresión** en `§6 Trademarks`
(`reasonable and customary use in`). La de aquí es de **otra clase**: inserciones
de artículo y un sinónimo, que es la huella de un texto **re-escrito o
re-generado**, no de un `find-and-replace`. 🪙 **Pero deja una pista nueva y
barata: el apéndice nombra un paraguas llamado «Alarm». Buscar ese término en
ficheros `LICENSE` es una consulta y podría dar el origen común que `G1080-7`
persigue.**

## El tier de agentes de la INTEGRIDAD DE LA CONCESIÓN: **`10` filas reales, las `10` con licencia LEÍDA DEL ÁRBOL byte a byte y `ls-remote` vivo, y el agente MÁS ESTRELLADO del tier —`29.521★`— NO TIENE LICENCIA NINGUNA, probado por `clone --depth 1` + `find` y no por un `404`** — añadido `p1082`

**Qué pregunta responde este tier y qué pregunta NO responde el campo de la
API.** `license.spdx_id` contesta «¿qué licencia es esto, aproximadamente?».
Un estudio necesita contestar otra: **«¿es este texto la licencia SIN
MODIFICAR, y conserva la atribución que esa licencia exige?»** Son preguntas
distintas y este pase mide la distancia entre las dos.

⚠️ **Y hay una TERCERA pregunta que este tier tampoco responde: si el agente
FUNCIONA.** `G1082-2`: no ejecuté ninguno de los `10`. Lo medido aquí son
ficheros de texto y metadatos de repositorio, no comportamiento en ejecución.
**Nada de esta tabla dice que `DeepTutor` tutorice bien, ni que `OATutor`
despliegue.** Para eso hace falta un pase de ejecución que esta KB no ha hecho.

Las `10` filas: `ls-remote` vivo el **2026-12-12** (`24/24` handles publicados
vivos, con `2/2` controles inventados correctamente muertos), licencia
descargada con la puerta `-w '%{http_code}'` contra `200`, ref `HEAD` —nunca
`/main/`—, y la familia determinada **por los bytes**, no por el campo.

### Las filas

| Agente | ★ | Rama | Fichero de concesión | Bytes | `sha256₁₂` | Familia POR BYTES | `license.spdx_id` | Veredicto de integridad |
|---|---|---|---|---|---|---|---|---|
| [`HKUDS/DeepTutor`](https://github.com/HKUDS/DeepTutor) | `67.023` | `main` | `LICENSE` | `11.408` | `cd2f54e1e506` | Apache-2.0 | `Apache-2.0` | 🔴 **`3` MUTACIONES NORMATIVAS** · concesión `9.992`/`4c0ec2ec1571` |
| [`JushBJJ/Mr.-Ranedeer-AI-Tutor`](https://github.com/JushBJJ/Mr.-Ranedeer-AI-Tutor) | `29.521` | `main` | — | — | — | **NINGUNA** | `None` | ⛔ **SIN CONCESIÓN** · ausencia PROBADA (12 ficheros, `0` coincidencias) |
| [`Nutlope/llamatutor`](https://github.com/Nutlope/llamatutor) | `2.055` | `main` | — | — | — | **NINGUNA** | `None` | ⛔ **SIN CONCESIÓN** · ausencia PROBADA (46 ficheros, `0` coincidencias) |
| [`HugeCatLab/ChatTutor`](https://github.com/HugeCatLab/ChatTutor) | `1.334` | `main` | `LICENSE` | `34.522` | `20b067f86de3` | AGPL-3.0 | `AGPL-3.0` | ⚠️ `3 B` de `http:`→`https:` · colapsado `33.690`/`2cd0fb7883a3` |
| [`plastic-labs/tutor-gpt`](https://github.com/plastic-labs/tutor-gpt) | `938` | `main` | `LICENSE` | `35.149` | `3972dc9744f6` | GPL-3.0 | `GPL-3.0` | ⚠️ `4 B` de `https` + deriva de URL · colapsado `34.283`/`972a178adada` |
| [`CAHLR/OATutor`](https://github.com/CAHLR/OATutor) | `292` | `main` | `LICENSE` | `1.105` | `5baaaf977a28` | MIT | `MIT` | 🟢 **permisiva y coherente** |
| [`GeminiLight/gen-mentor`](https://github.com/GeminiLight/gen-mentor) | `138` | `main` | `LICENSE` | `7.048` | `a2010f343487` | CC0-1.0 | `CC0-1.0` | 🟢 renuncia, no concesión — ver el aviso de abajo |
| [`ArnaudGuiovanna/tutor-mcp`](https://github.com/ArnaudGuiovanna/tutor-mcp) | `119` | `main` | `LICENSE` | `1.073` | `1e05c9440068` | MIT | `MIT` | 🟢 **permisiva y coherente** |
| [`TinyPandaGame/deeptutor-mobile`](https://github.com/TinyPandaGame/deeptutor-mobile) | `41` | `main` | `LICENSE` | `11.375` | `32fac82add94` | Apache-2.0 | `Apache-2.0` | 🔴 **estirpe DeepTutor: las `3` mutaciones** |
| [`ideas-edu/ideas`](https://github.com/ideas-edu/ideas) | `28` | `master` | **`LICENSE.txt`** | `11.558` | `49bbe9114e49` | Apache-2.0 | `Apache-2.0` | 🟢 **CANÓNICO** · concesión `9.986`/`b3d6253ef414` |

🔵 **`ideas-edu/ideas` sólo está en la tabla porque la escalera probó
`LICENSE.txt`.** Con el nombre `LICENSE` a secas da `404`. Es la fila que
sostiene `§209` y la razón por la que esta KB deja de censar con `path:LICENSE`.

### La regla de las DOS comprobaciones: `8/8` pasan concesión; la atribución se mide en OTRA población

De las `8` filas CON fichero de licencia, las `8` contienen una cláusula
operativa y una familia determinable. **La atribución es otra cosa, y se midió sobre una población DISTINTA**: el
censo completo de la estirpe DeepTutor (`56` portadores, de los que sólo `2`
están en la tabla de arriba). Ahí **`54/56` conservan el aviso y `2/56` —el
`3,6 %`— lo despojan, con la API declarando a los dos `Apache-2.0` limpios** (`Nguyen1976/master-everything` lo sustituye por el suyo;
`ldcr6/Skat` lo borra). ⇒ 📌 **Comprobar la concesión y parar es insuficiente:
la concesión puede ser byte a byte perfecta en un fichero que incumple
`§4(a)`/`§4(c)`.** Implementado como `attribution_kept()` en
`compose/code/p1082-grant-integrity/`.

### 🥇🥇🥇 El hallazgo del tier: el detector NO se equivoca — contesta otra pregunta, y el umbral está PUBLICADO EN SU CÓDIGO

`p1081` concluyó que `license.spdx_id` «detecta NOMBRE DE FICHERO Y FORMATO, no
licencia». **Este pase mide el mecanismo y la conclusión se vuelve más útil y
menos acusatoria.** El detector de GitHub es
[`licensee/licensee`](https://github.com/licensee/licensee) (`921★`, **MIT**,
`LICENSE.md` `1.088 B` / `90b6aa3feb94`), y su propio código dice:

- `lib/licensee.rb:22` → **`CONFIDENCE_THRESHOLD = 98`**
- `lib/licensee/matchers/dice.rb` → emparejador por **coeficiente de Dice**
  sobre conjuntos de palabras, con un **suelo de bigramas** a la mitad del
  umbral «para rechazar contenido barajado adversarialmente»
- `lib/licensee/content_helper.rb:58,63,77` → **normaliza y RE-AJUSTA las
  líneas** antes de hashear

⇒ **Un texto que coincide en `≥ 98 %` se declara esa licencia.** Las `3`
palabras mutadas de DeepTutor, sobre `1.607` palabras de fichero, dejan la
similitud en:

| Normalización | Similitud Dice | ¿Supera el umbral `98`? |
|---|---|---|
| Sólo la concesión normativa (`3` palabras cambiadas de `1.419`) | **`99,8592 %`** | **sí**, por `1,86` puntos |
| Fichero completo (incluye el apéndice sustituido y el copyright) | **`98,0769 %`** | **sí**, por `0,08` puntos |

📌 **Las dos cotas superan el umbral, así que el veredicto «`Apache-2.0`
limpio» es COMPORTAMIENTO ESPERADO, no un defecto del detector.** El detector
está contestando «¿qué licencia es, aproximadamente?» y acierta. El error es de
quien lee esa respuesta como «el texto está sin modificar».
⚠️ **Y el margen del fichero completo es de `0,08` puntos: con el umbral en
`98,1` la estirpe entera se caería del lado del rechazo.** Un veredicto que
depende de la tercera cifra decimal de una constante ajena no es una base sobre
la que un estudio deba firmar nada.
🔴 **`G1082-1`: NO EJECUTÉ `licensee`.** Los dos porcentajes son MI
reimplementación de su estadística, con el umbral **leído de su fuente**; su
normalización real descarta título, versión y copyright y re-ajusta líneas, y
eso **no** lo repliqué. Instalar la gema fue **denegado** en este entorno. **La
conclusión cualitativa —`3` palabras de `1.607` no pueden tumbar un umbral del
`98 %`— es robusta a cualquier normalización razonable; los dos decimales NO
son citables como «la confianza de GitHub».**

### ⛔ El aviso que vale más que la tabla

🔴 **`31.576★` de este tier —el `31,1 %` de sus `101.489★`— están en repos SIN
NINGUNA CONCESIÓN, y son el `91,6 %` si se descuenta `DeepTutor`.** `Mr.-Ranedeer-AI-Tutor` (`29.521★`) y `llamatutor`
(`2.055★`) no tienen fichero de licencia, ni mención de licencia en el README,
ni `NOTICE`. **Sin concesión expresa el derecho de autor por defecto reserva
TODOS los derechos**: un estudio no puede copiarlos, modificarlos ni
redistribuirlos, por mucho que estén en GitHub y por muchas estrellas que
tengan. **El agente de tutoría más popular del ecosistema es inutilizable
comercialmente.**

🟢 **Y aquí el campo de la API acierta donde mi instrumento habría dudado:
`None` significó AUSENCIA REAL en `2` de `2`.** Con `p1081` (`2` de `2`) van
**`4` de `4`**: 📌 **`null` = no hay fichero. `NOASSERTION` = hay fichero y el
detector no lo nombra. NO son el mismo cubo, y sólo el segundo necesita que
alguien lea bytes.**

⚠️ **Cómo se probó la ausencia, porque el método importa más que el resultado:**
`curl` por `12` nombres de fichero (`LICENSE`, `LICENSE.md`, `LICENSE.txt`,
`LICENCE`, `license.txt`, `license`, `LICENSE-MIT`, `COPYING`, `COPYING.txt`,
`LICENSE.rst`, `docs/License.txt`, `mit.LICENSE`) da `404` doce veces, y **doce
`404` NO prueban ausencia** —podría ser un nombre decimotercero—. Lo que la
prueba es `git clone --depth 1` + `find -iname '*licen*' -o -iname '*copying*'
-o -iname 'NOTICE*' -o -iname '*reuse*'` sobre el árbol completo: **`0`
coincidencias en `12` ficheros rastreados y `0` en `46`**, más `0` menciones de
licencia en el README. 📌 **Regla heredada de `p1081` y confirmada: el único
instrumento que prueba una ausencia es el árbol entero.**

🟢 **`gen-mentor` es el caso que corrige a este pase, no al detector.** Su
`LICENSE` de `7.048 B` es un **CC0 1.0 Universal** legítimo, y mi propio
clasificador lo llamó `NO-ES-LICENCIA` en la primera ejecución porque **CC0 no
CONCEDE: RENUNCIA**, y no contiene ninguna de las cuatro fórmulas de concesión
que la puerta buscaba. **El campo de la API decía `CC0-1.0` y tenía razón; el
instrumento equivocado era el mío.** Corregido con una familia de RENUNCIA y
fijado como aserción de regresión. ⇒ 📌 **En el pase cuya tesis es «el detector
falla», el detector acertó y el instrumento propio falló. Por eso el arnés se
EJECUTA y no se lee.**

## El tier de agentes de la CAPA EXTERNA DE LA PLATAFORMA: **`15` filas reales, las `15` con `ls-remote` VIVO y `9` con la licencia LEÍDA POR BYTES vía `raw.githubusercontent.com`, y el tier está `79 : 0` a favor de la plataforma que MENOS necesita la capa** — añadido `p1083`

Este tier es la respuesta material a lo que esta KB lleva cuatro pases
recetando. `p1080`, `p1081` y `p1082` publicaron que **en `13` de `15`
plataformas el art. 26(6) no se puede cumplir por configuración** y que por
tanto *«hay que poner una capa externa»*. **La capa existe.** Este es su censo.

| Agente | ★ | Plataforma que toca | Licencia | Cómo se determinó | `ls-remote` |
|---|---|---|---|---|---|
| [`vishalsachdev/canvas-mcp`](https://github.com/vishalsachdev/canvas-mcp) | `349` | **Canvas** | **MIT** | 🟢 **bytes** `1.071 B` / `5385a26e2fac` | VIVO |
| [`Berserk-hub150/moodle-ai-skill-navigator`](https://github.com/Berserk-hub150/moodle-ai-skill-navigator) | `280` | **Moodle** | `GPL-3.0` | 🟡 campo de la API | VIVO |
| [`Faixiang/Moodle-MCP`](https://github.com/Faixiang/Moodle-MCP) | `211` | **Moodle** | **MIT** | 🟢 **bytes** `1.065 B` / `86d287c1708f` | VIVO |
| [`infinitimeless/LMStudio-MCP`](https://github.com/infinitimeless/LMStudio-MCP) | `175` | ⛔ **NINGUNA — falso positivo** | **MIT** | 🟡 campo | VIVO |
| [`boyuchengz/canvas-mcp`](https://github.com/boyuchengz/canvas-mcp) | `120` | **Canvas** (sólo lectura) | **MIT** | 🟢 **bytes** `1.072 B` / `4450dee7f762` | VIVO |
| [`Selleo/mentingo`](https://github.com/Selleo/mentingo) | `120` | **es una LMS entera, no una capa** | **MIT** | 🟢 **bytes** `1.062 B` / `ceb97717de1f` | VIVO |
| [`DMontgomery40/mcp-canvas-lms`](https://github.com/DMontgomery40/mcp-canvas-lms) | `104` | **Canvas** (`54` herramientas) | ⛔ **NINGUNA** | 🟡 campo = `None` | VIVO |
| [`RohanMuppa/brightspace-mcp-server`](https://github.com/RohanMuppa/brightspace-mcp-server) | `75` | **Brightspace (D2L)** | **MIT** | 🟢 **bytes** `1.068 B` / `047079fbd491` | VIVO |
| [`loyaniu/moodle-mcp`](https://github.com/loyaniu/moodle-mcp) | `64` | **Moodle** | ⛔ **NINGUNA** | 🟡 campo = `None` | VIVO |
| [`kaorii-ako/Shiori-v1`](https://github.com/kaorii-ako/Shiori-v1) | `49` | **Google Classroom** (sync) | `MIT` **sin verificar** | 🔴 **campo dice MIT y NO hay fichero en `main` bajo `5` nombres** | VIVO |
| [`peancor/moodle-mcp-server`](https://github.com/peancor/moodle-mcp-server) | `46` | **Moodle** | **MIT** | 🟢 **bytes** `1.064 B` / `845ac6ac9e57` | VIVO |
| [`SaadRahman01/claude-moodle-dev`](https://github.com/SaadRahman01/claude-moodle-dev) | `46` | **Moodle** (desarrollo) | **MIT** | 🟢 **bytes** `1.068 B` / `df0b3e71710c` | VIVO |
| [`G36maid/moodle-mcp`](https://github.com/G36maid/moodle-mcp) | `32` | **Moodle** | **MIT** | 🟢 **bytes** `1.064 B` / `5da1fff0a1db` | VIVO |
| [`CaioCastro1/usp-mcp`](https://github.com/CaioCastro1/usp-mcp) | `30` | **USP (Brasil)** — en portugués | **MIT** | 🟢 **bytes** `1.107 B` / `3bf0a0b64f7d` | VIVO |
| [`onbirdev/moodle-webservice_mcp`](https://github.com/onbirdev/moodle-webservice_mcp) | `23` | **Moodle** (plugin de servicio web) | `GPL-3.0` | 🟡 campo | VIVO |
| [`saylordotorg/moodle-local_ai_course_assistant`](https://github.com/saylordotorg/moodle-local_ai_course_assistant) | `22` | **Moodle** (SOLA, de Saylor) | `GPL-3.0` | 🟡 campo | VIVO |

**`16` filas servidas, de las cuales `15` tocan de verdad una plataforma: la
`17.ª` del censo bruto, `harrystaley/open-source-data-science-degree-python`
(`28★`), es un CURRÍCULUM y no un agente, y queda fuera declarada.**

### 🔴 Las dos filas que hay que leer antes de prometer nada

- **`infinitimeless/LMStudio-MCP` (`175★`) NO TOCA NINGUNA PLATAFORMA
  EDUCATIVA.** Entró en el censo porque la consulta `lms mcp server` casó
  `LMS` con **LM Studio**, que es un ejecutor local de modelos. **La dejo en la
  tabla, marcada, porque borrarla destruiría la prueba del modo de fallo**
  (`#265`): quien repita este censo la volverá a ver.
- **`Selleo/mentingo` (`120★`, MIT por bytes) NO ES UNA CAPA: ES UNA LMS
  COMPLETA, «AI-native», autoalojable.** Es la única fila del tier que compite
  con las `15` plataformas en vez de envolverlas, y por eso es la más
  interesante comercialmente **y la que más hay que mirar antes de recomendar**:
  sustituir una LMS institucional no es poner una capa.

### 🟢 Lo embarcable, dicho sin adornos

**`10` de `16` son MIT** y `9` de esas `10` con el texto leído del fichero.
`3` son `GPL-3.0` (los dos plugins que viven DENTRO de Moodle lo son por
obligación: un plugin de Moodle hereda la GPL del anfitrión). **`2` no tienen
licencia ninguna** —`DMontgomery40/mcp-canvas-lms` (`104★`, `54` herramientas,
la pieza más capaz del lado Canvas) y `loyaniu/moodle-mcp`— ⇒ 🔴 **la fila más
funcional del lado Canvas no se puede embarcar, y hay que decirlo en la primera
reunión, no en la novena.**

### 🥇 Y la asimetría que convierte este tier en una propuesta

| Plataforma | servidores MCP | ¿puede cumplir el art. 26(6) por configuración? |
|---|---|---|
| Moodle | **`79`** | 🟡 configurable, pero la escalera no tiene valor entre `181` y `184 d` |
| Canvas | **`69`** | 🔴 no |
| Blackboard *(propietaria)* | `49` | n/a |
| Google Classroom *(gratis-cerrada)* | `47` | n/a |
| Brightspace *(propietaria)* | `41` | n/a |
| ILIAS | `7` | ⛔ **no existe el ajuste** |
| Sakai | `5` | ⛔ **no existe el ajuste** |
| Open edX | `4` | ⛔ **no existe el ajuste** |
| OpenOLAT | `2` | 🔴 no |
| **Chamilo** | **`0`** | 🔴 no |
| **Claroline** | **`0`** | ⛔ **no existe el ajuste** |
| **RosarioSIS** | **`0`** | ⛔ **no existe el ajuste** |

📌 **LA CAPA DE AGENTES SIGUE EL TAMAÑO DE MERCADO, NO LA NECESIDAD TÉCNICA:
`90` servidores para las dos propietarias contra `18` para las siete abiertas
(`5,0 : 1`), y `0` para las tres en que el deber muerde más fuerte.** Es la
laguna más limpia que ha medido este árbol, y **Chamilo es el caso de negocio
de LATAM**: `95.000+` portales declarados por su editor y **cero** capa externa.

⚠️ **`G1083-4`: las licencias marcadas 🟡 vienen del CAMPO de la API, y esta KB
tiene publicado (`p1081`, `p1082`) que ese campo comete los dos errores
opuestos. No son licencias leídas y no deben citarse como tales.**

## El tier de LO EMBARCABLE: `120` + `120` censados y los cuatro filtros aplicados — añadido `p1084`

**Cerrando la nominación `#2` de `p1083` (`G1083-2`).** `p1083` publicó los
RECUENTOS (`79`, `69`); esto censa las POBLACIONES: `3` páginas por plataforma,
**`120` repositorios únicos cada una**, `gh api search/repositories`,
`sort=stars`, `2026-12-15`. **Existencia de cada fila re-verificada con
`git ls-remote` DESPUÉS de escribirla; licencia leída POR BYTES del árbol
completo (`git ls-tree -r` + `cat-file`), no del campo de la API.**

### 🥇 Lado Moodle — filas con licencia LEÍDA DEL FICHERO

| Agente | Repo | Licencia (bytes) | ★ | último *commit* | Señal |
|---|---|---|---|---|---|
| Moodle-MCP | `github.com/Faixiang/Moodle-MCP` | MIT (`1.065 B`, `canon 7c9b48b52dec`) | `211` | `2026-12-09` | 🥇 sin dependencias, sólo lectura; la cabeza del plano |
| moodle-mcp-server | `github.com/peancor/moodle-mcp-server` | MIT (`1.064 B`, `canon 7c9b48b52dec`) | `46` | `2026-02-22` | 🟡 vivo pero `9` meses quieto |
| claude-moodle-dev | `github.com/SaadRahman01/claude-moodle-dev` | MIT *(campo; árbol con `LICENSE`)* | `46` | `2026-12-09` | 🥇 herramientas de DESARROLLO Moodle (XMLDB, Behat, privacidad) |
| moodle-mcp | `github.com/G36maid/moodle-mcp` | MIT (`1.064 B`, `canon 7c9b48b52dec`) | `32` | `2026-12-01` | 🟢 cursos, foros, notas, ficheros a *markdown* |
| moodle-mcp *(plantilla)* | `github.com/1alexandrer/moodle-mcp` | MIT (`1.074 B`, `canon 7c9b48b52dec`) | `18` | `2026-04-21` | 🟢 plantilla de arranque |
| ictexam-mcp | `github.com/ictinnovations/ictexam-mcp` | MIT (`1.114 B`, `canon 7c9b48b52dec`) | `17` | `2026-10-26` | 🟢 **el único de dueño EMPRESA** del lado Moodle |
| lms-cli | `github.com/zs-andy/lms-cli` | MIT (`1.077 B`, `canon 7c9b48b52dec`) | `13` | `2026-12-14` | 🥇 **multi-plataforma** (Canvas + Blackboard + Moodle); ver aviso de BOM |
| moodle-mcp | `github.com/IsaacAnwar/moodle-mcp` | MIT (`1.068 B`, `canon 7c9b48b52dec`) | `12` | `2026-11-16` | 🟢 sólo lectura, instalación guiada |
| moodle-webservice_mcp | `github.com/onbirdev/moodle-webservice_mcp` | GPL-3.0 (**`COPYING.txt`**, `35.147 B`) | `23` | `2026-11-18` | 🔴 *plugin* DENTRO de Moodle ⇒ copyleft heredado |

### 🥇 Lado Canvas — filas con licencia LEÍDA DEL FICHERO

| Agente | Repo | Licencia (bytes) | ★ | último *commit* | Señal |
|---|---|---|---|---|---|
| canvas-mcp | `github.com/vishalsachdev/canvas-mcp` | MIT (`1.071 B`, `canon 7c9b48b52dec`) | `350` | `2026-12-14` | 🥇🥇 `102` herramientas, `455` ficheros; la pieza más grande del plano |
| canvas-mcp | `github.com/boyuchengz/canvas-mcp` | MIT (`1.072 B`, `canon 7c9b48b52dec`) | `120` | `2026-12-04` | 🥇 **sólo lectura por diseño** |
| canvas-mcp | `github.com/r-huijts/canvas-mcp` | MIT (`1.065 B`, `canon 7c9b48b52dec`) | `13` | `2026-09-21` | 🟢 servidor MCP limpio |
| canvas-lms-mcp | `github.com/bruchris/canvas-lms-mcp` | MIT (`1.070 B`, `canon 7c9b48b52dec`) | `10` | `2026-12-15` | 🥇 **escribe notas y comentarios** ⇒ Anexo III, ver `§232` |
| courseforge | `github.com/jasp-nerd/courseforge` | **Apache-2.0 (`11.358 B`)** | `4` | `2026-07-19` | 🟢 sílabo → curso importable (IMSCC); **rompe el ancla Apache** |

### 🔴 Lo que NO se puede embarcar, y ahora está PROBADO por árbol completo

| Repo | ★ | árbol | veredicto |
|---|---|---|---|
| `github.com/DMontgomery40/mcp-canvas-lms` | `104` | `36` ficheros, **`0` de licencia** | 🔴 **SIN licencia, PROBADO** — y es la pieza de `54` herramientas |
| `github.com/loyaniu/moodle-mcp` | `66` | `21` ficheros, **`0` de licencia** | 🔴 **SIN licencia, PROBADO** |
| `github.com/srsolutionsag/H5P` | `15` | `725` ficheros, `6` de licencia, **`0` en la raíz** | 🔴 **las `6` son de `vendor/`: NO es su concesión** |
| `github.com/fluxapps/LiveVoting` | `15` | `2.950` ficheros, **`17`** de licencia, **`0` en la raíz** | 🔴🔴 **`17` de `17` son de terceros** |

⇒ 📌 **`p1083` dijo «el campo dice `NONE`». Este pase lo eleva a PROBADO para los
dos primeros, y descubre dos casos NUEVOS en que un detector ingenuo habría
dicho que SÍ tienen licencia** (`§226`).

### 🥇 La capa que SÍ existe sobre una plataforma ABIERTA, que `§221` daba por ausente

| Pieza | Repo | Licencia (bytes) | ★ | Señal |
|---|---|---|---|---|
| AIChatForILIAS | `github.com/surlabs/AIChatForILIAS` | **AGPL-3.0** (`34.523 B`) | `10` | 🔴 **AGPL: cláusula de red.** Un SaaS encima OBLIGA a publicar fuente |
| Ilias.RESTPlugin | `github.com/hrz-unimr/Ilias.RESTPlugin` | GPL (`35.122 B`) | `10` | 🟢 API REST para ILIAS, **Universidad de Marburgo** |
| InteractiveVideo | `github.com/DatabayAG/InteractiveVideo` | GPL (`35.141 B`) | `30` | 🟢 vídeo interactivo, dueño EMPRESA |
| moodle-report_lpmonitoring | `github.com/StudiUM/moodle-report_lpmonitoring` | GPL-3.0 | `7` | 🥇🥇 **retención real: planes de aprendizaje y estadística por competencia. `@copyright 2016 Université de Montréal`, `MATURITY_STABLE`, `10` bifurcaciones** |

⚠️ **`AIChatForILIAS` es la fila que hay que decir en la primera reunión: es la
ÚNICA capa de IA conversacional sobre una plataforma abierta de este tier, y es
AGPL-3.0. Para un despliegue SaaS de cliente, eso no es un detalle de licencia,
es una decisión de arquitectura.**

### 🥇🥇 Y la asimetría de `p1083` RE-MEDIDA, que se INVIERTE

| Plataforma | `<nombre> mcp` | `<nombre> plugin` | precisión pág. 1 |
|---|---|---|---|
| Moodle | `369` | **`4.761`** | `12/12` *(`in:name`)* |
| Canvas | `165` | `57` | `1/12` *(`in:name`)* |
| Blackboard *(propietaria)* | `116` | `55` | **`1/10`** 🔴 |
| Google Classroom *(gratis-cerrada)* | `60` | `11` | no medida |
| Brightspace *(propietaria)* | `57` | `8` | no medida |
| D2L *(propietaria)* | `36` | no medida | no medida |
| ILIAS | `12` | **`213`** | **`8/8`** 🥇 |
| Sakai | `7` | `20` | no medida |
| Open edX | `3` | `147` | no medida |
| OpenOLAT | `2` | `1` | no medida |
| **Chamilo** | **`1`** | `15` | no medida |
| **Claroline** | **`0`** | `19` | no medida |
| **RosarioSIS** | **`0`** | `4` | no medida |

📌 **`2` propietarias `:` `7` abiertas = `173 : 25` (`6,92 : 1`) en MCP y
`63 : 419` (`1 : 6,65`) en *plugins*. EL SIGNO SE INVIERTE.** La capa de AGENTES
sigue al mercado; **la capa de INTEGRACIÓN sigue a la EXTENSIBILIDAD** (`§227`).
⚠️ **Y Chamilo deja de ser `0`: tiene `1`, `github.com/minchiox/studium` (`0★`,
MIT `1.077 B`, `canon 7c9b48b52dec`, `2026-11-08`). Un `1` con cero estrellas no
cambia la oportunidad, pero sí convierte un «no existe» en un «existe y nadie lo
usa», que es una frase distinta ante un cliente.**

### 🔴 El filtro que decide el proyecto y que no estaba medido

**`22` de `120` filas del lado Moodle (`18,3 %`) están ATADAS A UNA INSTITUCIÓN
CONCRETA** —`usp-mcp` ×`2`, `utn-mcp` ×`2`, `udesa-mcp`, `itu-mcp`,
`spbstu-mcp`, `tuwel-mcp`, `uab-campus-mcp`, `vgu-mcp`, `monash-study-kit`,
`mcp-sliit-courseweb`, `mydy-lms-helper`, `MMU-Academic-Agent`,
`unnc-moodle-mcp`, `courses-mcp`— **frente a `5` de `120` (`4,2 %`) en Canvas:
razón `4,4 ×`.** ⇒ 📌 **Moodle se autoaloja ⇒ la capa se ata al campus.
Canvas es SaaS ⇒ la capa es genérica** (`§225`). **En Moodle el entregable es
CONFIGURACIÓN Y DESPLIEGUE; en Canvas es SELECCIÓN.**
⚠️ **`G1084-1`: el detector casa instituciones que el autor conoce, así que
`18,3 %` y `4,2 %` son COTAS INFERIORES. Lo robusto es la razón.**

## Pase 47 (`p1085`, 2026-12-17) — El CUARTO FILTRO aplicado a las plataformas que `p1084` no censó, y lo que mide no es lo que decide

**Nominación `#1` de `p1084`, hecha como pedía.** `p1084` midió la ATADURA A
INSTANCIA sólo en Moodle (`18,3 %`) y Canvas (`4,2 %`), y dejó dicho que aplicar
ese filtro a las `13` plataformas restantes era «la prueba más barata y más
decisiva del árbol». Se aplicó. **La prueba es barata y NO es decisiva, por una
razón que no estaba en la lista de hipótesis.**

### 🥇🥇🥇 El plano completo, leído fila a fila (`23` filas, ninguna de cabecera)

Censo propio con `gh api search/repositories`, una consulta por plataforma,
**todas las filas LEÍDAS** antes de publicar su recuento (obligación `§233-5`).
Licencia **leída por bytes** desde `raw.githubusercontent.com` pidiendo
`default_branch` ANTES (deuda `7` de `p1084`), y clasificada con el instrumento
commiteado `evidence/licence-gate.p1085.py`.

| Agente / servidor MCP | Repo | Licencia (bytes) | ★ | Plataforma | ¿Atado a instancia? |
|---|---|---|---|---|---|
| `ilias-mcp` | https://github.com/DenizAltunkapan/ilias-mcp | MIT (`1.073 B`) | 14 | ILIAS | 🟢 genérico |
| `ilias-mcp` (Konstanz) | https://github.com/keremilgaz/ilias-mcp | MIT (`1.068 B`) | 2 | ILIAS | 🔴 **Universidad de Konstanz** |
| `ilias-mcp` (ILIAS/Moodle) | https://github.com/smlfg/ilias-mcp | MIT (`1.078 B`) | 1 | ILIAS | 🟢 genérico |
| `adam-mcp` | https://github.com/Arudchayan/adam-mcp | GPL-3.0 (`35.149 B`) | 2 | ILIAS 10 | 🔴 **Universidad de Basilea (ADAM)** |
| `ilias-cli` | https://github.com/smlfg/ilias-cli | MIT (`1.069 B`) | 1 | ILIAS | 🟢 genérico |
| `ilias-mcp` (descarga) | https://github.com/pascalhubacher/ilias-mcp | GPL-3.0 (`35.149 B`) | 0 | ILIAS | 🟢 genérico |
| `ilias-mcp` (KIT) | https://github.com/wiestju/ilias-mcp | MIT (`1.069 B`) | 0 | ILIAS | 🔴 **KIT, vía Shibboleth** |
| `ilias_portal` | https://github.com/Lectio-Lab/ilias_portal | MIT (`1.067 B`) | 0 | ILIAS | 🟢 genérico |
| `studium-autopilot` | https://github.com/studium-autopilot/app | MIT (`1.070 B`) | 0 | ILIAS | 🔴 **Universidad de Tubinga** |
| `ug-sakai-mcp` | https://github.com/Joeboy77/ug-sakai-mcp | MIT (`1.095 B`) | 3 | Sakai | 🔴 **Universidad de Ghana** |
| `sakai-mcp` | https://github.com/jtayped/sakai-mcp | MIT (`1.068 B`) | 2 | Sakai | 🟢 genérico |
| `sakai-mcp` | https://github.com/pius-code/sakai-mcp | **NONE** | 0 | Sakai | 🔵 sin descripción ⇒ cota inferior |
| `sakai-mcp` (Azure) | https://github.com/BuriAhmad/sakai-mcp | **NONE** | 0 | Sakai | 🟢 genérico |
| `sakai-tasks-mcp` | https://github.com/sayt25606-rgb/sakai-tasks-mcp | Apache-2.0 (`11.357 B`) | 1 | Sakai | 🟢 genérico |
| `openedx-mcp` | https://github.com/blend-ed/openedx-mcp | AGPL-3.0 (`34.524 B`) | 3 | Open edX | 🟡 **genérico pero de FABRICANTE** |
| `tutor-contrib-openedxmcp` | https://github.com/blend-ed/tutor-contrib-openedxmcp | AGPL-3.0 (`34.524 B`) | 2 | Open edX | 🟡 **mismo fabricante** |
| `OpenOLAT-MCP` | https://github.com/vctrchappot/OpenOLAT-MCP | MIT (`1.068 B`) | 1 | OpenOLAT | 🟢 genérico |
| `olat-mcp` | https://github.com/patrickemoore/olat-mcp | Apache-2.0 (`11.358 B`) | 0 | OpenOLAT | 🔴 **OLAT de la UZH** |
| `studium` | https://github.com/minchiox/studium | MIT (`1.077 B`) | 0 | Chamilo | 🟢 genérico (italiano) |
| `utn-mcp` | https://github.com/nialvape/utn-mcp | **ISC** (`748 B`) | 14 | Moodle | 🔴 UTN — **y es el MÁS genérico del plano** |
| `usp-mcp` | https://github.com/CaioCastro1/usp-mcp | MIT (`1.107 B`) | 30 | Moodle | 🔴 **`edisciplinas.usp.br` EN EL CÓDIGO** |
| `usp-mcp` | https://github.com/iDavi/usp-mcp | GPL-3.0 (`35.149 B`) | 6 | *(no es Moodle)* | 🔴🔴 **atado a `heidy-backend.fly.dev`, del propio autor** |
| `moodle-utn-mcp` | https://github.com/NicolasViruel/moodle-utn-mcp | **NONE** | 2 | Moodle | 🔵 **`0` ficheros indexados** |

**`23` filas reales, `0` filas de ejemplo, `0` cabeceras como dato.**
**`23/23` verificadas vivas con `git ls-remote`** (⚠️ `curl -sI` NO discrimina,
ley de `technology` p52) contra **`1/1` control inventado MUERTO**.

### 🥇🥇🥇 Lo que el cuarto filtro mide, y lo que de verdad decide: discrepan EN LOS DOS SENTIDOS

El filtro pregunta **«¿la descripción nombra una institución?»**. Esa pregunta
tiene **cuatro respuestas distintas que se imprimen iguales**, y sólo una es
buena noticia:

1. 🔴 **ATADURA HONESTA EN CÓDIGO** — `CaioCastro1/usp-mcp` lleva
   `https://edisciplinas.usp.br` escrito en `usp_mcp/moodle/cliente.py`. El
   filtro acierta.
2. 🥇 **ATADURA QUE GENERALIZA** — `nialvape/utn-mcp` nombra la UTN **y está
   parametrizado sobre `30` campus** (`src/aula-virtual/client/regionals.ts`),
   con SSO por regional y sondeo de capacidad. **El filtro lo DESCARTA y es la
   pieza más embarcable del plano.**
3. 🔴🔴 **ATADURA QUE EL FILTRO NO VE, Y ES LA PEOR** — `iDavi/usp-mcp` no habla
   con Moodle: envuelve `https://heidy-backend.fly.dev`, **un backend del propio
   autor en capa gratuita**. El filtro lo lee como genérico. **Un campus al menos
   sobrevive al alumno; una cuenta `fly.dev` personal, no.**
4. 🟡 **GENÉRICO PORQUE ES DE UN SOLO FABRICANTE** — las `2` filas de Open edX
   son de `blend-ed`, cuyos `15` repositorios (`tutor-*`, `frontend-app-*`) son
   **una línea de producto AGPL-3.0**. `0 %` de atadura y aun así no es
   ecosistema.

🥇 **LA LEY: el cuarto filtro lee la DESCRIPCIÓN; la embarcabilidad vive en el
CÓDIGO, y las dos discrepan en ambos sentidos.** El repositorio que más alto
grita el nombre de un campus es el más reutilizable, y uno que no nombra
ninguno está atado a un *free tier* personal.
📌 **El predictor no es «¿se nombra una institución?» sino «¿CUÁNTOS DESPLIEGUES
corre la institución nombrada?».** La UTN *es* `30` campus, así que nombrarla
OBLIGÓ a la multi-tenencia.

### 🔴 Y el homónimo nuevo que el censo de `ILIAS` regala

`ilias` casa **`Ilia`/`Ilias`, nombre propio griego y ruso**:
`snowwhiteman42/snowwhiteman42` es el README de perfil de *Ilia Smirnov*.
Y `sakai` casa la **plantilla `sakai-ng` de PrimeNG**
(`OsmosysSoftware/osmosys-portal-generator`) y `Sakaira`. **`3` de `12` filas de
ILIAS y `2` de `7` de Sakai fuera de plano, descartadas POR LECTURA.**

## Pase 48 (`p1086`, 2026-12-18) — Las `20` filas que `p1085` clasificó POR DESCRIPCIÓN, leídas AHORA EN CÓDIGO: cambia la mitad

**Nominación `#1` de `p1085`, hecha como pedía, incluido lo que pedía de
verdad: el SIGNO sellado antes de medir.** `p1085` cerró su pase con `3` de `23`
ataduras leídas en código y `20` clasificadas por la descripción, que es el
instrumento que su propio `§237` acababa de desacreditar «en los dos sentidos».
Este pase lee las `20`.

**Instrumento, y hubo que componerlo porque los dos canales obvios están
cerrados:** `codeload.github.com` da **`403`** (canal de árbol completo
**NUEVO y caído**) y `gh api repos/.../git/trees` da **`403`** fuera de
`gmilano/*` (**`13.ª` vez**). Lo que SÍ compone un lector de bytes es
**`search/code` como ENUMERADOR** —consultando el término `http`, que devuelve
exactamente los ficheros que contienen una URL— **más `raw.githubusercontent.com`
como LECTOR**. Resultado: **`691` ficheros leídos por bytes, `691` de `691` a
`200`** (`3` dieron `429` y entraron al reintentar), `default_branch` pedido
ANTES a `search/repositories` (`3` de `23` no son `main`: `blend-ed/*` y
`pius-code/sakai-mcp` son `master`).

### 🥇🥇🥇 El veredicto fila a fila (`20` filas reales, `0` de cabecera, `0` de ejemplo)

| Repo | `p1085` (descripción) | `p1086` (código) | ¿Cambia? | Dónde está la prueba |
|---|---|---|---|---|
| https://github.com/DenizAltunkapan/ilias-mcp | 🟢 genérico | 🔴 **defecto `ilias3.uni-stuttgart.de`** | **SÍ** | `src/core/config.py:72` |
| https://github.com/keremilgaz/ilias-mcp | 🔴 Konstanz | 🔴 confirmado `ilias.uni-konstanz.de` | no | `README.md` |
| https://github.com/smlfg/ilias-mcp | 🟢 genérico | 🥇 **multi-instancia, `2` plataformas** | **SÍ** | `tests/test_server.py:100` |
| https://github.com/Arudchayan/adam-mcp | 🔴 Basilea | 🔴 confirmado `adam.unibas.ch` | no | varios |
| https://github.com/smlfg/ilias-cli | 🟢 genérico | 🥇 **registro de `3` instituciones** | **SÍ** | `src/ilias_core/config.py:77` |
| https://github.com/pascalhubacher/ilias-mcp | 🟢 genérico | 🥇🥇 **`28` IdP de SWITCH-AAI** | **SÍ** | `README.md` + `.env.example` |
| https://github.com/wiestju/ilias-mcp | 🔴 KIT | 🟡 **falsa atadura: KIT es `1` de `2` proveedores** | **SÍ** | `src/ilias_mcp/providers/kit.py:17` |
| https://github.com/Lectio-Lab/ilias_portal | 🟢 genérico | 🔵 **sólo `localhost`: sin despliegue** | **SÍ** | `README.md` |
| https://github.com/studium-autopilot/app | 🔴 Tubinga | 🔴🔴 confirmado **y más estrecho: UNA facultad** | no | `README.md:3,76` |
| https://github.com/Joeboy77/ug-sakai-mcp | 🔴 Ghana | 🔴 confirmado **+ capa gratuita** | no | `src/ug_sakai_mcp/config.py:6` |
| https://github.com/jtayped/sakai-mcp | 🟢 genérico | 🟢 confirmado (sólo `sakai.example.edu`) | no | varios |
| https://github.com/pius-code/sakai-mcp | 🔵 cota inferior | 🔴 **ATADO a Ghana — cota RESUELTA** | **SÍ** | `test.py:8` |
| https://github.com/BuriAhmad/sakai-mcp | 🟢 genérico | 🔵 **no es cliente: infra Azure de desarrollo** | **SÍ** | `README.md:5` |
| https://github.com/sayt25606-rgb/sakai-tasks-mcp | 🟢 genérico | 🟢🥇 confirmado: `SAKAI_HOST = ""` | no | `src/config.py:66` |
| https://github.com/blend-ed/openedx-mcp | 🟡 fabricante | 🟡 confirmado | no | varios |
| https://github.com/blend-ed/tutor-contrib-openedxmcp | 🟡 fabricante | 🟡 confirmado (`lms:8000`/`cms:8000`) | no | varios |
| https://github.com/vctrchappot/OpenOLAT-MCP | 🟢 genérico | 🔴🔴 **atado a `olat.bms-w.ch` EN EL MANIFIESTO** | **SÍ** | `extension/manifest.json:8` |
| https://github.com/patrickemoore/olat-mcp | 🔴 UZH | 🔴 confirmado **+ capa gratuita** | no | varios |
| https://github.com/minchiox/studium | 🟢 genérico | 🟢 confirmado: URL en el primer arranque | no | `README.md:55` |
| https://github.com/NicolasViruel/moodle-utn-mcp | 🔵 `0` ficheros indexados | 🔴 **ATADO, y TIENE código** | **SÍ** | `.env.example` + `src/index.ts` |

**`10` de `20` veredictos CAMBIAN = `50,0 %`** (`n = 20`, granularidad `5` puntos).
🥇 **`P1086-8`, la única cifra sellada, ACERTADA y por el doble: sellé `≥ 25 %`
(`≥ 5` filas) y salieron `10`.**
**`23/23` direcciones del plano siguen vivas** por `git ls-remote`, **`0`
archivadas**, **`0` incidencias `422`** en `search/repositories` esta barrida, y
**la columna de licencia de `p1085` SE SOSTIENE en `23` de `23`** contra el campo
SPDX de la API.

### 🥇🥇🥇 El SIGNO: la asimetría sale `2 : 1` como sellé — y la clase que DOMINA no es ninguna de las dos

El sobre predijo que las **ataduras ocultas** (declarado genérico, atado en
código) superarían a las **falsas ataduras** (declarado atado, genérico en
código) **al menos `2:1`**, con este mecanismo declarado antes de medir: *la
descripción es material de venta, así que sesga hacia proclamar genericidad.*

| clase de corrección | filas | cuáles |
|---|---|---|
| 🔴 atadura OCULTA (genérico → atado) | **`2`** | `DenizAltunkapan`, `vctrchappot` |
| 🟡 atadura FALSA (atado → genérico) | **`1`** | `wiestju` |
| 🥇 **genérico → MULTI-INSTANCIA** | **`3`** | `smlfg/ilias-cli`, `smlfg/ilias-mcp`, `pascalhubacher` |
| 🔵 cota inferior → resuelta a ATADO | `2` | `pius-code`, `NicolasViruel` |
| 🔵 reclasificado fuera de la clase | `2` | `Lectio-Lab`, `BuriAhmad` |

🥇 **`P1086-1` ACERTADA EN EL BORDE EXACTO (`2:1`) Y SE COBRA CON SU LETRA
PEQUEÑA: la corrección más frecuente no vive en el eje que la nominación
nombró.** Son `3` filas de **«declarado genérico, medido MULTI-INSTANCIA»**, más
que cualquiera de los dos sentidos del eje atado/genérico.
📌 **LA LEY: el error dominante de la descripción no es equivocar SI hay
atadura, es equivocar CUÁNTAS INSTANCIAS hay.** El filtro es binario y la
magnitud que decide es un RECUENTO: `1` campus · `3` instituciones ·
`28` IdP · `30` campus. `p1085` lo rozó al cerrar —*«¿CUÁNTOS DESPLIEGUES corre
la institución nombrada?»*— y este pase lo mide: **la casilla binaria no puede
expresar la respuesta, así que la columna «¿atado?» está mal construida, no mal
rellenada.**

### 🔴 `P1086-2` REFUTADA, y se cobra sin maquillar

Sellé que la atadura oculta dominante **no sería un campus** sino `localhost` y
capas gratuitas del desarrollador. **Falso: las `2` ataduras ocultas son
campus** (Stuttgart y BMS Winterthur). Las capas gratuitas **existen —
`vercel.app`, `pages.dev`, `trycloudflare.com`, `workers.dev`, `klare.app`,
`fly.dev` en `3` repositorios— pero NUNCA solas**: siempre encima de un campus ya
declarado. ⇒ 🥇 **Eso no es la clase `(A)` del sobre, es la clase `(F)` que el
propio sobre nombró: la DOBLE ATADURA.** `Joeboy77/ug-sakai-mcp` apunta a
`sakai.ug.edu.gh` **y** publica su propio puente en `ug-sakai.vercel.app`;
`patrickemoore/olat-mcp` hace lo mismo con `olat-mcp.student.workers.dev`.
📌 **Para un encargo esto es peor que la atadura simple: el campus sobrevive al
alumno, y la cuenta gratuita que hace de puente, no — y es la que está en la
ruta de datos.**

### 🔴🔴 `(C)` NO ERA UN CASO, ERAN `7`, Y «`0` FICHEROS INDEXADOS» NO SIGNIFICA «`0` FICHEROS»

El sobre nombró la clase `(C)` —el repositorio sin código— con **un** caso
esperado. **`search/code` devolvió `0` ficheros para `7` de las `23` filas**:
`keremilgaz`, `pascalhubacher`, `Lectio-Lab`, `studium-autopilot`, `BuriAhmad`,
`minchiox` y `NicolasViruel`.
🥇🥇 **Y al sondear rutas estándar por `raw`, `5` de esas `7` SÍ tienen código
servido.** `NicolasViruel/moodle-utn-mcp` —que `p1085` publicó como «`0` ficheros
indexados» y leyó como título sin código— **sirve `src/index.ts` (`8.162 B`),
`package.json`, `.env.example` y `README.md`, y su `.env.example` apunta a
`tup.sied.utn.edu.ar`.**
🔧 **LEY, y es la de `enterprise` pase 58 bajando un nivel: «no indexado» y «no
existe» son afirmaciones distintas, y eso vale para los FICHEROS igual que para
los repositorios.** `search/code` contesta desde un índice; sólo `raw` contesta
desde el contenido. **`p1085` convirtió un silencio del índice en un hecho sobre
el autor, y este pase lo retira.**

### 🥇🥇 `(D)` CONFIRMADA Y DECISIVA: las dos ataduras más importantes NO están en el código fuente

- **`vctrchappot/OpenOLAT-MCP`** fija `olat.bms-w.ch` en
  **`extension/manifest.json` → `host_permissions`** y en `.env.example`. Un
  `host_permissions` **no es una variable de entorno**: cambiarlo obliga a editar
  y volver a empaquetar la extensión. **Es la atadura más dura del plano y vive
  en un fichero que un `grep` de `.ts`/`.py` no mira.**
- **`pascalhubacher/ilias-mcp`** lleva su registro de `28` IdP **en el
  `README.md`**.

⇒ 🔧 **`P645` se extiende en `P649`: sus cuatro `grep` miraban fuentes.**
`.env.example`, `manifest.json`, `docker-compose.yml` y `README.md` son
**donde la convención de MCP manda poner la URL del servidor**, así que un
detector de atadura que no los lea **tiene un punto ciego colocado justo donde
está el dato.**

## Pase 49 (`p1087`, 2026-12-19) — Las `23` filas con la casilla binaria convertida en RECUENTO, y el recuento resulta no ser un entero

🥇🥇🥇 **La nominación `#1` de `p1086` mandó re-emitir la columna «¿atado?» como
`instancias_servidas: N`. Se ha hecho sobre las `23` filas, leyendo los bytes
servidos de cada repositorio, y el resultado cumple la predicción sellada y a la
vez DESCALIFICA EL VOCABULARIO QUE LA NOMINACIÓN PROPUSO.**

**Definición publicada, para que el número sea auditable:**
`instancias_servidas: N` = número de DESPLIEGUES REALES Y DISTINTOS del LMS
anfitrión a los que el repositorio sirve **tal como viene empaquetado**, contado
desde su configuración o su registro.
`0` = ningún despliegue real (sólo `localhost`, o infraestructura de desarrollo
del propio autor) · `1` = exactamente un despliegue real · `N ≥ 2` = registro de
`N` despliegues reales · **`∀` = parametrizado SIN ninguna instancia real
empaquetada, es decir sirve a cualquier despliegue.**

🔴 **`∀` NO ESTABA EN LA NOMINACIÓN, y es `5` de `23`.** La nominación escribió el
vocabulario `0` / `1` / `N`, que no tiene casilla para «todos». Es la clase `(C)`
del sobre sellado, y su aparición **obliga a declarar incompleta la propia
nominación que este pase obedece.**

### Las `23` filas, recontadas

| repo | lo que `p1086` publicó | `instancias_servidas` | clase | dónde se lee |
|---|---|---|---|---|
| https://github.com/DenizAltunkapan/ilias-mcp | 🟢 genérico, defecto Stuttgart | `1` | — | `src/core/config.py` + `.env.example` → `ilias3.uni-stuttgart.de` |
| https://github.com/keremilgaz/ilias-mcp | 🔴 Konstanz | `1` | — | `README.md` + `tests/test_server.py` → `ilias.uni-konstanz.de` |
| https://github.com/smlfg/ilias-mcp | 🥇 multi-instancia, `2` plataformas | `0` propias · **hereda `3`** | — | sin *host* propio; el registro vive en `ilias-cli` |
| https://github.com/Arudchayan/adam-mcp | 🔴 Basilea | `1` | — | `.env.example` + `README.md` → `adam.unibas.ch` |
| https://github.com/smlfg/ilias-cli | 🥇 registro de `3` instituciones | **`3`** | — | `src/ilias_core/config.py` → `hs-heilbronn`, `uni-mannheim`, `hs-mannheim` |
| https://github.com/pascalhubacher/ilias-mcp | 🥇🥇 «`28` IdP de SWITCH-AAI» | **`1` LMS / `28` IdP** | **`(C)`** | `.env.example:1` `ILIAS_URL=https://ilias.unibe.ch`; los `28` son `ILIAS_INSTITUTION` |
| https://github.com/wiestju/ilias-mcp | 🟡 falsa atadura: KIT `1` de `2` | `1` | **`(B)`** | `providers/kit.py` es real; `providers/base.py` lleva `ilias.example.edu`, un marcador |
| https://github.com/Lectio-Lab/ilias_portal | 🔵 sólo `localhost` | **`0`** | **`(A)`** | `README.md` + `docker-compose.yml`, sin un solo FQDN de despliegue |
| https://github.com/studium-autopilot/app | 🔴🔴 Tubinga, UNA facultad | `1` **por lectura** | — | `README.md:3` — la atadura es un NOMBRE, no un FQDN |
| https://github.com/Joeboy77/ug-sakai-mcp | 🔴 Ghana + capa gratuita | `1` | — | `src/ug_sakai_mcp/config.py` → `sakai.ug.edu.gh` |
| https://github.com/jtayped/sakai-mcp | 🟢 genérico (`sakai.example.edu`) | **`∀`** | **`(C)`** | sólo marcador; ninguna instancia empaquetada |
| https://github.com/pius-code/sakai-mcp | 🔴 atado a Ghana | `1` | — | `test.py:8` → `sakai.ug.edu.gh` |
| https://github.com/BuriAhmad/sakai-mcp | 🔵 no es cliente: infra Azure | **`0`** | **`(A)`** | `README.md:3,5` — «future MCP services», «do not deploy code to Azure» |
| https://github.com/sayt25606-rgb/sakai-tasks-mcp | 🟢🥇 genérico, `SAKAI_HOST = ""` | **`4`** | **`(B)`** | `src/config.py:58` `UNIVERSITY_PRESETS` — OCHO líneas sobre el `SAKAI_HOST` que se leyó |
| https://github.com/blend-ed/openedx-mcp | 🟡 fabricante | **`∀`** | **`(C)`** | sin instancia empaquetada: sirve a cualquier Open edX |
| https://github.com/blend-ed/tutor-contrib-openedxmcp | 🟡 fabricante | **`∀`** | **`(C)`** | ídem, como *plugin* de `tutor` |
| https://github.com/vctrchappot/OpenOLAT-MCP | 🔴🔴 atado en el manifiesto | `1` | — | `extension/manifest.json` → `olat.bms-w.ch` (+ `landingpage.bmsw-server.ch`, misma organización) |
| https://github.com/patrickemoore/olat-mcp | 🔴 UZH + capa gratuita | `1` | — | `README.md` → `lms.uzh.ch` |
| https://github.com/minchiox/studium | 🟢 URL en el primer arranque | **`∀`** | **`(C)`** | `README.md:55` |
| https://github.com/NicolasViruel/moodle-utn-mcp | 🔴 **ATADO**, y tiene código | **`2`** | **`(B)`** | `README.md:3,12` — `tup.sied.utn.edu.ar` **y** `utnsannicolas.quinttos.com`, en lista blanca forzada |
| https://github.com/nialvape/utn-mcp | 🥇 «`30` campus» | **`4` / `7` / `30`** | **`(C)`** | `README.md:132` — `4` regionales PROBADAS, `7` NOMBRADAS, `30` campus de la INSTITUCIÓN |
| https://github.com/iDavi/usp-mcp | 🔴 `heidy-backend.fly.dev` | `1` | — | `tests/test_server.py` → `edisciplinas.usp.br` (el *backend* del autor no es un LMS) |
| https://github.com/CaioCastro1/usp-mcp | 🔴 atadura honesta, `2` sistemas | **`1` institución / `2` sistemas** | **`(C)`** | `README.md` + `.env.example` → `edisciplinas.usp.br`; `uspdigital` NO es un LMS |

**Reparto: `N = 1` → `12` · `N = 0` → `3` · `N = ∀` → `4` · `N > 1` → `4`.** Suman `23`.
🟢 **La clase MODAL es `N = 1` con `12` de `23`**, y **`N > 1` sale exactamente `4`**,
que es el suelo que `p1086` escribió y que este pase selló sin tocarlo.

🔴 **ERROR DE PADRÓN DE ESTE PASE, DECLARADO Y CORREGIDO ANTES DEL *COMMIT* (`G1087-6`).**
Armé las `23` como «las `20` filas de la tabla de `p1086` más `3` inferidas», y una de
las tres la inferí mal: metí `peancor/moodle-mcp-server` —que esta KB sí sigue, pero en
OTRO censo— y dejé fuera **`CaioCastro1/usp-mcp`**, que `p1086` cuenta explícitamente
entre las `4` de LATAM. 🟢 **Lo cazó cuadrar mi recuento regional contra el de `p1086`:
yo daba `3` de LATAM y `p1086` daba `4`, y la diferencia era la fila que faltaba.**
🔧 **Un padrón armado por inferencia desde una tabla y no por lectura del padrón es el
mismo defecto que `§254` describe un nivel más abajo: conté sin declarar de dónde salía
la lista.** La fila de `peancor` se retira de esta tabla; su medida (`∀`,
`README.md` → `your-moodle.com`) queda aquí dicha **y marcada como FUERA del plano de
las `23`**, porque se midió y borrarla sería peor que declararla.

🥇 **Y `CaioCastro1/usp-mcp` refuerza `T285` con un tercer caso de unidad ambigua:**
`p1086` lo publicó como «`2` sistemas» (`edisciplinas.usp.br` + `uspdigital.usp.br`).
**Son `2` SISTEMAS de UNA institución, y sólo uno es un LMS** — `e-Disciplinas` es el
Moodle de la USP; `uspdigital` es el sistema académico. ⇒ **`1` despliegue de LMS
servido, `2` sistemas integrados: otra vez dos números correctos contando cosas
distintas.** MIT verificado por bytes (`1.107 B`, `sha256_12 3bf0a0b64f7d`, idéntico al
fixture ya publicado), **`30 ★`**, *push* `2026-12-04`.

### 🥇🥇🥇 `(C)` CONFIRMADA Y DECISIVA: `N` no es una propiedad del repositorio

Dos filas lo prueban con los mismos bytes leídos dos veces:

- **`nialvape/utn-mcp` admite TRES enteros defendibles.** `README.md:132` nombra
  Buenos Aires (FRBA), Córdoba (FRC), Resistencia (FRRE) y Tucumán (FRT) como
  **«ya están probadas»** ⇒ `4`. Añade el aula del SIED (TUP), Haedo (FRH) y San
  Nicolás (FRSN) con su mecánica de *login* descrita ⇒ `7`. Y la UTN **es** `30`
  campus, que es de donde `p1086` sacó su cifra ⇒ `30`. **Ninguno de los tres es
  un error: responden a tres preguntas distintas** (¿cuántas probadas? ¿cuántas
  nombradas? ¿cuántas tiene la institución?).
- **`pascalhubacher/ilias-mcp` da `1` y `28`, y cuentan COSAS DISTINTAS.**
  `.env.example` fija `ILIAS_URL=https://ilias.unibe.ch` —**UN** ILIAS— y
  `ILIAS_INSTITUTION` es el IdP Shibboleth, del que el `README` tabula `28`.
  **`p1086` puso `28` en la columna de instancias; `28` es el tamaño del registro
  de IDENTIDAD, no el de despliegues servidos.**

⇒ 🔧 **LEY `T285`: sustituir un BOOLEANO por un RECUENTO no cura la casilla, le
sube la resolución al mismo defecto. El recuento es una propiedad del par
(repositorio, PREGUNTA), y una tabla que publique `N` sin publicar la pregunta
es tan inadjudicable como el booleano que vino a sustituir.** La obligación que
sale de aquí: **todo `instancias_servidas` publicado por esta KB declara, en la
misma fila, QUÉ se cuenta.** Las filas de arriba lo hacen en la columna «dónde se
lee».


## Pase 50 (`p1088`, 2026-12-19) — La clase `∀` adjudicada POR LAS PRUEBAS: `0` de `4` son promesa, y el literal de *host* resulta ser la prueba de lo CONTRARIO

Nominación `#1` de `p1087` (🥇🥇🥇) pagada. Se **clonaron** las `4` piezas de cobertura
universal y se leyeron **sus pruebas**, no su configuración — que es lo que la nominación
mandaba y la diferencia con `p1086`/`p1087`, que adjudicaron por la **presencia de una
cadena de *host***.

🔴 **MI PROPIO SOBRE SELLÓ `≥3` PROMESAS Y SALEN `0`.** El suelo ajeno que `p1087` escribió
(«yo mediría `3`») **está refutado en la dirección cómoda**: el plano está MEJOR construido
de lo que `p1087` creía, exactamente como su nominación admitía que podía pasar.

| repo | licencia (bytes del CLON, no de la API) | pruebas | `∀` | **ROL de la evidencia** (lo que decide) |
|---|---|---|---|---|
| https://github.com/minchiox/studium | MIT · `1.077 B` · `sha256_12 56d234edf2b1` | **`13`** ficheros + `apps/mock-lms` | 🥇🥇🥇 **PROBADO — el más fuerte del plano** | contrato contra un **LMS simulado propio** (`apps/mock-lms/test/contract.test.ts`, puerto sustituido en ejecución) **y `registrableDomain` con lista de sufijos públicos** (`packages/core/src/discovery.ts:3`) |
| https://github.com/jtayped/sakai-mcp | MIT · `1.068 B` · `sha256_12 505a6234b02c` | `4` ficheros | 🥇🥇 **PROBADO** | `BASE` es **parámetro** (`tests/test_server.py:11`) y `test_same_host_rejects_other_origins` **RECHAZA** otros orígenes (`:35-39`), incluido el homógrafo `sakai.example.edu.evil.example` |
| https://github.com/blend-ed/openedx-mcp | **AGPL-3.0** · `34.524 B` · `sha256_12 8d56b405468a` | `10` ficheros | 🟢 **PROBADO por CONFIGURACIÓN** | el *host* se **inyecta** en el test: `settings.OPENEDX_MCP_PUBLIC_URL = "https://mcp.example.com/mcp"` (`tests/test_admin.py:17`, afirmado en `:34`) |
| https://github.com/blend-ed/tutor-contrib-openedxmcp | **AGPL-3.0** · `34.524 B` · **fichero IDÉNTICO al anterior** (`cmp` sin diferencia) | **`0`** | 🟡 **`(G)` DELEGACIÓN — ni promesa ni prueba** | el *host* lo pone el **orquestador** (`tutor`), no el repositorio: no hay prueba que fijar ni que parametrizar |

**Reparto de las `4`: `∀` PROBADO → `3` · DELEGACIÓN → `1` · PROMESA → `0`.**

🥇🥇🥇 **EL HALLAZGO QUE PAGA EL PASE, y es sobre el INSTRUMENTO de los dos pases
anteriores: un literal de *host* dentro de una prueba NO es evidencia de atadura — lo
decide su ROL.** En `3` de las `4`, el literal está ahí **justamente para demostrar que el
*host* es un parámetro validado**: en `jtayped` el `sakai.example.edu` que `p1086` habría
leído como marcador es el `BASE` **contra el que se rechazan los demás orígenes**; en
`minchiox` el `lms.uni.ac.uk` es un **vector de lista de sufijos públicos**; en `blend-ed`
el `mcp.example.com` lo **pone el propio test**. ⇒ 📌 **`50-L1`: la presencia de una cadena
de *host* es el instrumento equivocado para «¿atado?», y falla INFRAVALORANDO la cobertura
— la misma dirección en la que `p1087` ya lo cazó dos veces (`sayt25606-rgb`,
`NicolasViruel`). Tres casos en dos pases: no es anécdota, es el sesgo del instrumento.**

🔴 **`(G)` DELEGACIÓN ROMPE LA CASILLA BINARIA DE LA PROPIA NOMINACIÓN, igual que `(C)` rompió
la de `p1086`.** `∀`-PROBADO / `∀`-PROMESA **no tiene casilla** para una pieza cuyo `∀` lo
sostiene el orquestador. **Segundo pase consecutivo en que una casilla de dos valores se
rompe al medirla**, y esta vez estaba pre-registrada en el sobre (`P1088-2`, clase `(G)`).

⚠️ **LAS DOS DE `blend-ed` NO SE MIDEN IGUAL, y mi sobre acertó a medias:** `openedx-mcp`
**sí** se adjudica con el mismo criterio que `jtayped` y `minchiox` (parametrizada y
probada); sólo el *plugin* de `tutor` delega. **`P1088-3` PARCIAL, y la mitad fallada se
dice.**

🔵 **Licencias: `p1087` y anteriores YA las tenían bien.** Las `4` coinciden con lo que esta
KB publicaba (`AGPL-3.0` ×2, `MIT` ×2); **se re-verificaron por bytes del clon y no se
movió ninguna.** 🔧 **Lo nuevo es que las dos de `blend-ed` llevan el MISMO fichero byte a
byte**, lo que explica por qué el *plugin* hereda la postura `AGPL` del servidor sin
declararla aparte. **Para una `studio`: `minchiox` y `jtayped` son las dos únicas piezas
`∀` embarcables sin contaminar el cliente; las de `blend-ed` son `AGPL` y lo siguen siendo.**

🟢 **CONTROL DEL INSTRUMENTO, en la misma sección que el hallazgo (obligación de `H1`):** las
`5` direcciones de este pase **se clonaron** (`HEAD` `80812ad` · `92b4a51` · `1c5424d` ·
`77fe4e4` · `b498ab2`), y el control conocido-falso
`gmilano/repo-inventado-control-1088` **MUERTO en el mismo canal y en el mismo momento**.

🟢 **CONTROL POSITIVO de este pase, declarado en esta misma sección (obligación `H1` de
`p1087`): los `5` repositorios reales se clonaron **VIVOS** por el mismo canal y en el mismo
momento (`HEAD` `80812ad` · `92b4a51` · `1c5424d` · `77fe4e4` · `b498ab2`), mientras el
control conocido-falso `gmilano/repo-inventado-control-1088` salió **MUERTO**. ⇒ **Las
ausencias publicadas en esta sección (`0` promesas, `0` ficheros de prueba, `0` repositorios
nuevos, la licencia ausente) son del MUNDO y no del instrumento.**

## Pase 51 (`p1089`, 2026-12-20) — El ROL del literal de *host*, aplicado HACIA ATRÁS: `7` de `12` filas suben, y el literal resulta tener LOS DOS SIGNOS

🥇🥇🥇 **La nominación `#1` de `p1088` se paga entera y `G1088-1` queda CERRADA.** Las `12`
filas que `p1087` publicó con `instancias_servidas = 1` se re-leyeron **clonando y leyendo el
punto de CONSUMO**, no la presencia de la cadena. Resultado medido por la puerta
`compose/code/p1089-host-role-gate/` (escrita **y ejecutada**, `4/4` en verde):
**`7` suben de veredicto · `3` cambian parcialmente · `2` se CONFIRMAN atadas.**

🔴 **Y el hallazgo que corrige a `p1088`: `50-L1` sólo acertó la mitad.** `p1088` concluyó que
un literal de *host* dentro de una prueba es evidencia de LO CONTRARIO. Este pase mide que el
literal **no tiene un signo propio: tiene el signo de su ROL, y el rol va en ambos sentidos.**
En `Arudchayan/adam-mcp` el literal vive en una **guarda de origen** —
`url.origin !== "https://adam.unibas.ch"` devuelve `undefined`— y ahí el literal **ata MÁS
fuerte que la prosa**, porque existe para RECHAZAR cualquier otro *host*. ⇒ 📌 **`51-L1`: la
presencia de un literal no infravalora ni sobrevalora la cobertura por sistema; el sesgo lo
fija el ROL, y hay roles que atan y roles que liberan.**

### Las `12` filas de `instancias_servidas = 1`, re-emitidas POR EL ROL DEL LITERAL

Censo completo en [este registro](../evidence/host-literal-role.2026-12-20-p1089.tsv). Los
`13` repositorios de la tabla se **CLONARON** y se leyeron por bytes en este pase; ninguna
licencia se re-afirma aquí porque ninguna se movió respecto de lo que esta KB ya publicaba.

| repo | `p1087` publicó | ROL del literal | dónde se lee | `p1089` |
|---|---|---|---|---|
| https://github.com/DenizAltunkapan/ilias-mcp | `1` | 🟢 **DEFECTO SOBREESCRIBIBLE** | `src/core/config.py:72` — `os.getenv("ILIAS_BASE_URL", "https://ilias3.uni-stuttgart.de")`; `ILIAS_CLIENT_ID` también | 🥇 **`∀`** ⬆️ |
| https://github.com/keremilgaz/ilias-mcp | `1` | 🟢 **DEFECTO + TABLA `ENV`→CAMPO** | `config.py:80` defecto, `:195` `"ILIAS_BASE_URL": ("base_url", str)`, `:206` lectura | 🥇 **`∀`** ⬆️ |
| https://github.com/Arudchayan/adam-mcp | `1` | 🔴🔴 **CABLEADO EN GUARDA DE ORIGEN** | `provider-browser/src/ui-items.ts:84`, `weblink.ts:24` — compara `origin` y DESCARTA lo demás | 🔴 **`1`, y ATA MÁS** ✅ |
| https://github.com/pascalhubacher/ilias-mcp | `1` LMS / `28` IdP | 🥇 **ENTRADA OBLIGATORIA** | `server.py:36` — `os.environ["ILIAS_URL"]`, **`KeyError` si falta**; `.env.example` es PLANTILLA | 🥇 **`∀`** ⬆️ |
| https://github.com/wiestju/ilias-mcp | `1` | 🟢 **DEFECTO POR PROVEEDOR + PUNTO DE EXTENSIÓN** | `providers/kit.py:17` defecto de clase; `base.py:36` acepta `base_url`; *entry-point* `ilias_mcp.providers` | 🥇 **`∀` por EXTENSIÓN** ⬆️ |
| https://github.com/studium-autopilot/app | `1` *(por lectura)* | 🟡 **FIXTURE + COMENTARIO** | `uni/gate.test.ts:18`, `mail/connect.ts:3` (comentario); existe `selfhost/mcp/` | 🟡 **`∀` parcial** ⬆️ |
| https://github.com/Joeboy77/ug-sakai-mcp | `1` | 🟢 **DEFECTO SOBREESCRIBIBLE** | `config.py:6` `DEFAULT_BASE_URL`, `:26` `{**read_env_file(), **os.environ}` | 🥇 **`∀`** ⬆️ |
| https://github.com/pius-code/sakai-mcp | `1` | 🔴 **CABLEADO EN CÓDIGO DE PRODUCCIÓN** | `utils/sakai_login.py:12` — literal de argumento, sin `env` en `main.py` | 🔴 **`1`** ✅ |
| https://github.com/vctrchappot/OpenOLAT-MCP | `1` | 🟡🔴 **PARTIDO POR ARTEFACTO** | `src/config.ts:22` `env.OLAT_BASE_URL ?? …` **(`∀`)** vs `extension/manifest.json` + `store.js` **(cableado)** | 🟡 **`∀` servidor / `1` extensión** ⬆️ |
| https://github.com/patrickemoore/olat-mcp | `1` | 🔴 **PROSA + PARTICULARIDAD DE INSTANCIA CODIFICADA** | `settings.py:21` `base_url: str` **sin defecto**; pero `client/ajax.py:69` codea una rareza de `lms.uzh.ch` | 🟡 **`∀` de config, NO portable** ⬆️ con reserva |
| https://github.com/iDavi/usp-mcp | `1` | 🟢 **DEFECTO SOBREESCRIBIBLE DOCUMENTADO** | `client.py:18` + `server.py:44` `os.environ.get("HEIDY_BASE_URL", …)`; el *docstring* lo dice | 🟡 **`∀` sobre el BACKEND**, que no es un LMS ⬆️ |
| https://github.com/CaioCastro1/usp-mcp | `1` inst. / `2` sist. | 🟢 **DEFECTO SOBREESCRIBIBLE** | `moodle/server.py:48` `_URL_PADRAO`, `:699` `os.environ.get("MOODLE_URL", …)`; `CLAUDE.md` ya nombra UNICAMP | 🥇 **`∀` sobre Moodle** ⬆️ |

### 🥇🥇🥇 `51-L2` — `N` NO ES PROPIEDAD DEL REPOSITORIO, ES PROPIEDAD DEL ARTEFACTO

`vctrchappot/OpenOLAT-MCP` responde **dos cosas distintas a la misma pregunta**: su servidor
MCP toma `OLAT_BASE_URL` del entorno y sirve a cualquier OpenOLAT; su **extensión de
navegador** lleva `olat.bms-w.ch` dentro de `manifest.json` y de `store.js`, y cambiarlo exige
**re-empaquetar y re-publicar la extensión**. Un repositorio, dos veredictos, ninguno falso.
⇒ 📌 **Extiende la ley `(C)` de `p1087` un nivel más abajo: no basta con declarar la PREGUNTA,
hay que declarar el ARTEFACTO sobre el que se pregunta.**

### 🥇🥇 `51-L3` — LA FILA MÁS PARAMETRIZADA DEL PLANO ES DE LAS MENOS PORTABLES

`patrickemoore/olat-mcp` es, por superficie de configuración, **la más parametrizada de las
`23`**: `base_url: str` es un campo **OBLIGATORIO sin defecto**, estrictamente más abierto que
cualquier `getenv(…, "defecto")`. Y aun así es de las menos embarcables, porque
`src/olat_mcp/client/ajax.py:69` documenta y codea una conducta propia de `lms.uzh.ch` («OLAT
answers events from outside its own page scripts with the wrapped form»). ⇒ 📌 **La
portabilidad no vive en la superficie de configuración: vive en el PARSEO. Un detector que
mire la configuración tiene el punto ciego colocado justo donde se decide el encargo** — es la
misma forma del hallazgo `(D)` de `p1086`, una capa más adentro.

### 🥇🥇 `51-L4` — `G1088-2` CERRADO: LA DELEGACIÓN, VERIFICADA EN EL PUNTO DE CONSUMO

La nominación `#2` pedía comprobar que `tutor` parametriza el *host* **donde el *plugin* lo
consume**, en vez de inferirlo. Cadena leída entera en `blend-ed/tutor-contrib-openedxmcp`
(`HEAD` `77fe4e4`):

1. `tutoropenedxmcp/plugin.py:35` — `"ENDPOINT": "mcp.{{ LMS_HOST }}"`, con `LMS_HOST` del propio `tutor`.
2. `plugin.py:51` — todos los defectos se publican prefijados `OPENEDXMCP_…`.
3. `templates/…/openedxmcp/client.py:47` — `base_url = base_url or os.environ.get("OPENEDXMCP_LMS_BASE_URL")`.
4. `client.py:49` — **`raise RuntimeError("OPENEDXMCP_LMS_BASE_URL is not set.")`**.

🥇 **Es `∀` PROBADO y además MÁS FUERTE que un `∀` por defecto: no hay *host* al que caer.**
Un servidor con `getenv(…, "https://algo.edu")` arranca contra el campus de otro si te olvidas
la variable; éste **se niega a arrancar**. ⇒ 📌 **Al criterio de corte de `p1088`
(`∀`-PROBADO / DELEGACIÓN / PROMESA) se le añade un grado: `∀` SIN RESPALDO, y es el único
que no puede fallar en silencio contra una instancia ajena.**

🥇 **Hallazgo de segundo orden, y le quita el signo a otro literal:** `plugin.py:40` lleva
`"LMS_BASE_URL": "http://lms:8000"`. Un detector de literales lo marcaría como *host*
cableado — y es **el valor MÁS portable del fichero**, porque `lms` es el nombre del servicio
de Docker y vale idéntico en todo despliegue de `tutor`. ⇒ 📌 **`51-L1` otra vez, en su forma
más incómoda: hay literales de *host* que son portables PRECISAMENTE por estar cableados.**

## Pase 52 (`p1090`) — la segunda pregunta, y el estrato Brightspace/Blackboard que faltaba

**`G1089-1` cerrada.** `p1089` midió en las `23` capas externas si el cliente puede poner su
*host*; este pase mide si el cliente puede **funcionar** contra él. Las dos preguntas **no son
la misma medida**, y la tabla de `p1089` se lee mal sin esta: de las **`11`** filas con
`∀` y variable de entorno, **6 rompen contra otra instancia, 2 sólo parcialmente y 1 es limpia**.
Adjudicación fila a fila, con fichero y línea, en
[`evidence/portabilidad-pregunta-dos.2026-12-20-p1090.tsv`](../evidence/portabilidad-pregunta-dos.2026-12-20-p1090.tsv);
el razonamiento, en `agents/trending.md` `p1090`.

🔴 **Antes de la tabla, la corrección:** la evidencia que `p1089` publicó para la única fila que
ya daba por no portable (`patrickemoore/olat-mcp`, `src/olat_mcp/client/ajax.py:69`) **está
dentro de un *docstring***. El veredicto no cambia; la línea sí: las que atan son
`src/olat_mcp/client/safety.py:22` y `ts/src/client/safety.ts:12`, `BASE_URL = "https://lms.uzh.ch"`.
**Es el mismo error que `p1089` acababa de corregir en `wiestju` y que `p1086` cometió con un
comentario `#:`** — tercera aparición de la clase, y la primera vez que se arregla en el
INSTRUMENTO y no sólo en la fila (`compose/code/p1090-permissive-absence/`, aserto `F3`).

### Filas nuevas — el estrato D2L Brightspace / Blackboard Learn

Esta KB llevaba 52 pases con `0` filas sobre los dos LMS propietarios más extendidos después de
Canvas. Las de abajo están **clonadas, con licencia leída de los bytes del clon** y con la
segunda pregunta ya medida. **Sólo la primera es embarcable; las demás se publican con su
atadura a la vista precisamente para que nadie las ofrezca como genéricas.**

| agente | repo | licencia (bytes · `sha256₁₂`) | plataforma | región | portabilidad medida |
|---|---|---|---|---|---|
| `brightspace-mcp` | https://github.com/NorthProt-Inc/brightspace-mcp | **MIT** (`1.071 B` · `54fccabdba00`) | D2L Brightspace | Global | 🥇🥇 **`∀` SIN RESPALDO** — `config.py:14-19` lanza `ValueError` si falta `BRIGHTSPACE_URL`; el ejemplo es `your-school`, no un campus real |
| `my-tudelft-mcp` | https://github.com/viftode4/my-tudelft-mcp | **MIT** (`1.082 B` · `87ade0df0465`) | D2L Brightspace | EMEA (TU Delft) | 🔴 `brightspace-cc.tudelft.nl` en código; 🟢 usa `brightspace.invalid` como guarda de prueba |
| `ufora-ai` | https://github.com/LiamVDB1/ufora-ai | **MIT** (`1.076 B` · `40e92eeac97e`) | D2L Brightspace (Ufora) | EMEA (UGent) | 🔴 `src/ufora_cli/core.py:12` `UFORA_HOST = "https://ufora.ugent.be"` |
| `avenue-sync` | https://github.com/MattModeCode/avenue-sync | **MIT** (`1.069 B` · `b2dbfae1676e`) | D2L Brightspace (Avenue) | North America (McMaster) | 🔴 `avenue.cllmcmaster.ca` en código |
| `bbwatch` | https://github.com/jsyzlbw/bbwatch | **MIT** (`1.064 B` · `27d3ded0a60e`) | Blackboard Learn | APAC (CUHK-Shenzhen) | 🔴 `bb.cuhk.edu.cn` y su ruta SSO |
| `PKU-All-in-One` | https://github.com/Suiseiseki-2016/PKU-All-in-One | **MIT** (`1.084 B` · `8653e14f3f76`) | Blackboard Learn | APAC (Pekín) | 🔴 `course.pku.edu.cn/webapps/bb-sso-BBLEARN/` |
| `itu-mcp` | https://github.com/yatuk/itu-mcp | **MIT** (`1.072 B` · `d2132b8e1002`) | académico propio İTÜ | EMEA (Turquía) | 🔴 `akademi.itu.edu.tr` + `298` selectores de *scraping* |
| `ai-study-agent` | https://github.com/lynote-ai/ai-study-agent | **MIT** (`1.063 B` · `7a1aecaf14eb`) | agnóstico (*skill* de estudio) | Global | 🟡 sin LMS: no hay instancia a la que atarse, y tampoco datos del alumno que leer |

🔴 **DOS CANDIDATOS MEDIDOS Y RECHAZADOS, publicados como rechazo y no omitidos:**
**`voftec/blackboard-mcp`** (Blackboard Ultra, `palermo.blackboard.com`) sale `NOASSERTION` en
GitHub y su fichero de `1.527 B` (`f1de562ad32d`) es una **«Voftec License — Version 1.0» que
concede uso «personal, non-commercial»** ⇒ **un estudio NO puede construir sobre él**; y
**`erchosky/classroom-mcp`** (Google Classroom, descripción en castellano) **no tiene fichero de
licencia**, así que hoy nadie puede reutilizarlo legalmente. 🔵 **Los dos son LATAM, y es la
primera vez que LATAM aporta filas a este plano: aporta dos, y ninguna embarcable.**

📌 **`52-L1` — LA ATADURA TIENE SUJETO, Y SON TRES.** A una **INSTITUCIÓN** (Tubinga, Ghana, USP,
UGent, McMaster, Pekín), a una **FEDERACIÓN** de identidad (SWITCH-AAI, edu-ID) o a un **TERCERO
PRIVADO**: `iDavi/usp-mcp` es `∀` sobre su *backend* y el valor apunta a
`heidy-backend.fly.dev`, **un servicio alojado por el propio autor**. **Para un encargo la
tercera es la peor de las tres: la institución y la federación las sustituye el cliente; el
servicio del autor hay que reescribirlo.**

## Pase 53 (`p1091`, 2026-12-20) — El eje de federación, y por qué el registro que sirve a MÁS campus es el MENOS portable

🥇🥇🥇 **HALLAZGO CENTRAL: la portabilidad de un registro federado la predice su EJE de
federación, no el NÚMERO de instancias que sirve.** `p1086` y `p1087` construyeron el modelo
del RECUENTO (`instancias_servidas: N`) y lo usaron para ordenar la embarcabilidad. Este pase
mide tres registros con el mismo instrumento y el orden sale **INVERTIDO respecto del recuento**:

| repositorio | licencia (por BYTES del clon) | instancias que sirve | literales de *host* REALES | eje | coste de la instancia `N+1` |
|---|---|---|---|---|---|
| [`zs-andy/lms-cli`](https://github.com/zs-andy/lms-cli) | MIT | **∀** (Canvas + Blackboard + Moodle) | **0** de 19 | `PLATFORM_PURE` | **nada**: el *host* se da en ejecución |
| [`smlfg/ilias-cli`](https://github.com/smlfg/ilias-cli) | MIT | **3** nombradas + ∀ por configuración | **3** de 3 | `PLATFORM_SEEDED` | **una entrada de `config.toml`, 0 líneas de código** |
| [`nialvape/utn-mcp`](https://github.com/nialvape/utn-mcp) | ISC | **50** (30 campus + 20 autogestiones) | **49** de 50 | `INSTITUTION` | **editar el código fuente**; fuera de la UTN, **un paquete nuevo** |

📌 **El que sirve a 50 instancias tiene 49 *hosts* reales cableados; el que sirve a cualquiera
tiene 0.** La relación entre «instancias servidas» y «portabilidad» no es débil: es **inversa**.

🔵 **La causa, leída en código y no inferida:** `lms-cli` no cablea nada porque **descubre** —
`src/platforms/canvas/discovery.ts:4` consulta `https://canvas.instructure.com/api/v1/accounts/search`,
que es el *host* del PRODUCTO y es el mismo para todo cliente. `ilias-cli` trae tres perfiles
semilla (`BUILTIN_INSTANCES` en `src/ilias_core/config.py:77-97`) y resuelve
`--instance` > `config.toml` > `hhn`; su propio mensaje de error dice al usuario
«*Eigene Instanzen in {config_file} unter [instances.{selected}] anlegen*», es decir **la cuarta
institución se añade sin tocar código**. `utn-mcp` enumera: `packages/sysacad-asp/src/regionals.ts`
es una tabla de 20 regionales **en TypeScript**, y su comentario documenta las rarezas una por una
(FRA con reCAPTCHA v2, FRRo con desafío JS, FRRa y FRSC **sólo HTTP — la clave viajaría en claro**,
FRTL con certificado HTTPS inválido, `frbb` con `passwordMaxLength: 11` «porque el formulario dice
12 pero hay regionales que truncan sin avisar»).

🔴 **Y la particularidad que la federación NO absorbió está en el IDENTIFICADOR, no en el *host*:**
`regionals.ts` lleva tres formatos de legajo DISTINTOS para tres regionales de la MISMA
institución — `"Legajo sin el 23-"` (FRD), `"Legajo sin el 30, 4 caracteres"` (FRGP) y
`"Legajo sin facultad ni dígito: 12-4141-2 → 4141"`. ⇒ **`52-L1` no queda refutada: queda
EXTENDIDA. La federación no elimina la particularidad de instancia; la REUBICA de una constante
a una TABLA, y lo que protege al cliente es dónde vive esa tabla — en CONFIGURACIÓN o en CÓDIGO.**

### Censo `canvas mcp` — el estrato Canvas, con el OPERADOR declarado ANTES de contar

🔬 **Operador: `GET search/repositories?q="canvas mcp"`, sin cualificadores, el mismo de
`p1090`.** `total_count` = **1.664** (4,3× los **387** de `moodle mcp`). **Contaminación medida
sobre los 100 primeros: 85 %** — sólo **15** filas son Canvas LMS, 28 son el homógrafo del
`<canvas>` de HTML5 y 57 no clasifican. 🥇 **`53-P4` ACERTADA y además clava la magnitud: el
85 % es IDÉNTICO al de `blackboard mcp` que midió `p1090`.**

| agente | licencia (API) | ★ | qué hace |
|---|---|---|---|
| [`vishalsachdev/canvas-mcp`](https://github.com/vishalsachdev/canvas-mcp) | MIT ✅ *verificada por clon* | 352 | servidor MCP de Canvas LMS: hasta 102 herramientas y 8 *skills* de agente |
| [`boyuchengz/canvas-mcp`](https://github.com/boyuchengz/canvas-mcp) | MIT | 120 | servidor MCP de **sólo lectura** que conecta Claude y ChatGPT a Canvas |
| [`DMontgomery40/mcp-canvas-lms`](https://github.com/DMontgomery40/mcp-canvas-lms) | **NINGUNA** 🔴 *confirmado por clon (36 ficheros, 0 de licencia)* | 104 | v2.2, 54 herramientas sobre la API de Canvas |
| [`lucanardinocchi/canvas-mcp`](https://github.com/lucanardinocchi/canvas-mcp) | **NINGUNA** 🔴 | 29 | gestión de trabajos de curso desde Claude |
| [`r1ckyIn/canvas-ed-mcp`](https://github.com/r1ckyIn/canvas-ed-mcp) | MIT | 18 | Canvas LMS + Ed Discussion |
| [`plyght/canvas-mcp`](https://github.com/plyght/canvas-mcp) | **NINGUNA** 🔴 *confirmado por clon (17 ficheros)* | 14 | servidor MCP de Canvas LMS |
| [`r-huijts/canvas-mcp`](https://github.com/r-huijts/canvas-mcp) | MIT | 13 | servidor MCP para Canvas LMS |
| [`SonAIengine/ku-portal-mcp`](https://github.com/SonAIengine/ku-portal-mcp) | MIT | 13 | portal KUPID de la **Universidad de Corea** + Canvas LMS — **la única fila APAC del estrato** |
| [`zs-andy/lms-cli`](https://github.com/zs-andy/lms-cli) | MIT | 13 | CLI y MCP **multi-escuela** Canvas + Blackboard + Moodle, por defecto de sólo lectura |
| [`aryankeluskar/canvas-mcp`](https://github.com/aryankeluskar/canvas-mcp) | ISC | 12 | consulta de cursos, recursos y entregas próximas |
| [`mbcrosiersamuel/canvas-mcp`](https://github.com/mbcrosiersamuel/canvas-mcp) | **NINGUNA** 🔴 | 12 | detalle de tareas de Canvas / Instructure |
| [`bruchris/canvas-lms-mcp`](https://github.com/bruchris/canvas-lms-mcp) | MIT | 10 | cursos, tareas, entregas y rúbricas |
| [`akshsgaur/CMUCanvasMCPSErver`](https://github.com/akshsgaur/CMUCanvasMCPSErver) | **NINGUNA** 🔴 | 8 | Canvas LMS + Claude Desktop (Carnegie Mellon) |
| [`NoahWeiss123/CanvasMCP-Poke`](https://github.com/NoahWeiss123/CanvasMCP-Poke) | **NINGUNA** 🔴 | 6 | servidor local de sólo lectura |
| [`JohannsenLum/canvas-api-mcp`](https://github.com/JohannsenLum/canvas-api-mcp) | MIT | 3 | 16 herramientas curadas de estudiante más una compuerta |

**Son 15 filas reales y se dicen 15.** `17/17` *slugs* de este pase **VIVOS** por `git ls-remote`
en el mismo instante; conocido-falso `gmilano/known-false-control-p1091-does-not-exist` **MUERTO**.
🔴 **`★` y licencia de las filas no clonadas salen de `search/repositories`: se publican como
«lo que devuelve esa API», no como tracción ni como concesión verificada (`G1090-2`, sigue abierta
como `G1091-2`).** 🟢 **Las cuatro que sí se clonaron (`vishalsachdev`, `DMontgomery40`, `plyght`
más los tres registros) llevan el veredicto calculado sobre los BYTES del clon, y los tres
veredictos coinciden con la API.**

🔴 **`6` de `15` filas Canvas no tienen fichero de licencia** — y dos de ellas lo tienen
confirmado por clon, no por API. **Para un encargo son inservibles tal cual: nadie puede
reutilizarlas sin pedir permiso al autor.**

⚠️ **LO QUE ESTE CENSO NO APORTA, Y SE DICE EN VEZ DE VENDERLO: `0` de los `15` *slugs* son
NUEVOS para esta KB.** Los 15 ya estaban citados (de 7 a 562 ficheros cada uno) sobre un total de
**6.761** *slugs* distintos ya citados en los ficheros vivos. ⇒ 🔴 **`53-P5` FALLA EN SU SEGUNDA
MITAD y el fallo corrige a `p1090`: la API NO está «sin saturar» en general. Lo que `p1090`
encontró virgen fue el estrato **Brightspace/Blackboard**, que faltaba de verdad; **Canvas nunca
faltó.** La saturación es propiedad del ESTRATO, no del CANAL.**

## Pase 54 (`p1092`, 2026-12-20) — El eje de federación NO se puede leer del `README`, y el caso que lo decide tiene la prosa ACTIVAMENTE equivocada

La nominación `#1` de `p1091` preguntaba por el valor del propio instrumento: **si el eje
(`PLATFORM_PURE` / `PLATFORM_SEEDED` / `INSTITUTION`) se puede leer del `README`, el paso de
clonado de `P667` sobra.** Se selló la regla `R` en `compose/predicciones_p1092.md`
(**5.717 B**, `sha256_12 9a53aa8d568a`, `2026-12-20T03:36:41Z`) **antes de la primera búsqueda
web**, y luego se clonaron las tres filas y se corrió la puerta.

### Veredicto: `2` de `3`, y el desacuerdo cae EXACTAMENTE donde el sobre dijo que refutaría `R`

| repositorio (fila Canvas NO clonada por `p1091`) | ★ | licencia (por BYTES del clon) | eje por `R` (sólo `README`) | eje por la PUERTA (clon) | ¿coinciden? |
|---|---|---|---|---|---|
| [`boyuchengz/canvas-mcp`](https://github.com/boyuchengz/canvas-mcp) | 120 | MIT (1.072 B) | `PLATFORM_PURE` | `PLATFORM_PURE` (0 *hosts* reales) | ✅ |
| [`SonAIengine/ku-portal-mcp`](https://github.com/SonAIengine/ku-portal-mcp) | 13 | MIT (1.068 B) | `INSTITUTION` | `INSTITUTION` (11 *hosts* reales, 11/11 clavados) | ✅ |
| [`akshsgaur/CMUCanvasMCPSErver`](https://github.com/akshsgaur/CMUCanvasMCPSErver) | 8 | 🔴 **NINGUNA** *(14 ficheros, raíz sin fichero de licencia)* | `PLATFORM_PURE` | 🔴 **`INSTITUTION`** | 🔴 **NO** |

🔴 **`54-P3` REFUTADA, Y ERA LA PREDICCIÓN QUE MÁS PAGABA.** El sobre selló que un desacuerdo
sería `PURE`-contra-`SEEDED` y **«nunca un error en el eje `INSTITUTION`»**, y declaró que un
desacuerdo en ese eje **refuta `R` por completo**. Es justo lo que pasó. ⇒ 📌 **`54-L1`: el eje
NO se puede leer del `README`. El paso de clonado de `P667` NO sobra — es lo único que cazó un
`README` que describe mal su propia portabilidad.** El instrumento queda demostrado por el camino
caro: intentando sustituirlo y fallando.

### El mecanismo: el **MANDO MUERTO** (`54-L3`, clase nueva y con nombre)

`akshsgaur/CMUCanvasMCPSErver` dice **dos veces** que funciona con cualquier Canvas —
`"built for Carnegie Mellon University but works with any Canvas instance"` (línea 45) y
`"works with any Canvas installation"` (línea 191)— y documenta `CANVAS_BASE_URL` en su guía de
instalación. **Medido sobre el clon:**

- `src/canvas_api.py:15` → `def __init__(self, base_url: str = "https://canvas.cmu.edu", ...)`
- `src/canvas_server.py:31` → `self.canvas_api = CanvasAPI()` — **sin argumentos**
- `grep -rn 'CANVAS_BASE_URL' --include=*.py` → **CERO coincidencias**. La variable aparece
  **1 vez en el `README` y 0 veces en el código.**

⇒ 🔴 **El `README` documenta un mando que NINGUNA línea lee.** Quien lo despliegue creyendo que
lo reapuntó **arranca callado contra el campus de Carnegie Mellon**. 📌 **`54-L3`: un MANDO MUERTO
es estrictamente PEOR que un defecto sembrado (`PLATFORM_SEEDED`), porque el defecto sembrado se
ve en la configuración y el mando muerto se ve sólo leyendo el código.** Extiende el patrón
«arranca callado contra el campus de otro» de `p1089`: allí el literal era una guarda; aquí es una
promesa incumplida. **Reapuntar exige editar `canvas_api.py:15` ⇒ `instance_table_in_code = True`
⇒ `INSTITUTION`.**

🥇 **Hallazgo de segundo orden, y se dice aunque me deje mal: MI SELLO ACERTÓ EL EJE QUE `R`
FALLÓ, Y POR LA RAZÓN EQUIVOCADA.** Sellé `INSTITUTION` para esta fila leyendo el NOMBRE del
repositorio (`CMUCanvasMCPSErver`), no aplicando `R`. Contra la verdad medida mi sello va **3 de
3** y `R` va **2 de 3**. ⇒ **`54-L2` (HIPÓTESIS, no ley — `n = 3`): el NOMBRE del repositorio
llevaba la señal de institución que la prosa del `README` NEGABA.** No se promueve a ley con tres
casos; se deja nominada para medirse en población.

### Lo que el estrato Canvas gana en filas de licencia

🟢 **`54-P4` ACERTADA:** predije **≥1 de 3 sin licencia** (tasa base del estrato 6/15 = 40 % medida
por `p1091`) y sale **1 de 3**, adjudicada **por los bytes de la raíz del clon**, no por la API
(obligación 67). Con esto, de las 6 filas Canvas sin licencia que `p1091` dejó, **tres están ya
confirmadas por clon** (`DMontgomery40/mcp-canvas-lms`, `plyght/canvas-mcp`, y ahora
`akshsgaur/CMUCanvasMCPSErver`) y **tres siguen sólo por API** (`G1092-2`).

### Agentes nuevos del censo CJK — `G1091-3` PAGADA (ver `repos/trending.md` `p1092`)

Licencia **verificada por los BYTES del clon** en las seis filas de abajo; `★` de
`search/repositories` el 2026-12-20.

| agente | licencia (por BYTES del clon) | ★ | qué hace | ¿embarcable? |
|---|---|---|---|---|
| [`Ubanillx/NovaCloudEdu`](https://github.com/Ubanillx/NovaCloudEdu) | 🔴 **CC BY-NC-SA 4.0** (1.323 B) — la API decía `NOASSERTION` | 145 | plataforma AI+SaaS de educación: gestión de cursos y clases, lector de libros, seguimiento de progreso; 5.566 ficheros con `backend`, `web`, `app`, `rtc-service` | 🔴 **NO.** `NonCommercial` ⇒ un encargo de cliente es uso comercial por su propia definición; `ShareAlike` contaminaría el derivado |
| [`GuanZhuiGuo/open-character-memory`](https://github.com/GuanZhuiGuo/open-character-memory) | Apache-2.0 (11.364 B) | 0 | *runtime* de memoria rol-usuario para agentes de rol y de TUTORÍA | ✅ sí |
| [`hhh123014/tianji`](https://github.com/hhh123014/tianji) | MIT (1.066 B) | 0 | microservicios de educación en línea + centro de agentes: Spring Cloud Alibaba, enrutado de intención con LangGraph, orquestación multiagente | ✅ sí |
| [`xby-skill/xby-mathematical-visualization`](https://github.com/xby-skill/xby-mathematical-visualization) | MIT (1.056 B) | 0 | servidor MCP sobre JSXGraph, 13 herramientas de visualización matemática para educación | ✅ sí |
| [`clownjee/knowledge-import-pipeline`](https://github.com/clownjee/knowledge-import-pipeline) | Apache-2.0 (11.357 B) | 20 | extracción de conocimiento y grafo interactivo sobre libros de texto de educación obligatoria: parseo PDF, extracción de puntos, recuperación vectorial, relaciones de prerrequisito y consulta por MCP | ✅ sí |
| [`TaoYu-ds/TutorMesh`](https://github.com/TaoYu-ds/TutorMesh) | 🔴 **NINGUNA** (143 ficheros, raíz sin fichero de licencia) | 1 | tutoría multiagente para educación en línea: triple reconocimiento de intención, enrutado agente principal/auxiliar, RAG estructurado, memoria jerárquica | 🔴 no reutilizable hasta que su autor añada una |

🔵 **Tercer dato sobre `NOASSERTION`, y esta vez el signo es NEGATIVO.** `technology` 62 (`62-L4`)
corrigió a `travel` 80 diciendo que `NOASSERTION` no es señal de riesgo sino señal de «ábrelo»:
allí escondía **CC0**, la concesión más permisiva que existe. Aquí esconde **CC BY-NC-SA 4.0**,
que es de las más restrictivas, **sobre código de aplicación, no sobre datos**. ⇒ **La regla
sobrevive en la forma en que `p939` ya la tenía escrita en esta KB —`NOASSERTION` es un PUNTERO,
no una licencia— y lo que queda refutado es cualquier intento de darle signo.** Una licencia
Creative Commons sobre una plataforma con `backend` y `rtc-service` es, además, el mismo género de
trampa que el `ODbL-1.0` de `withmarbleapp/os-taxonomy`: correcta para una obra, equivocada para
software.

## Pase 55 (`p1093`, 2026-12-20) — Los agentes de educación que esta KB no veía porque preguntaba en el vocabulario equivocado, y el primer `VACUOUS_NO_CODE` del censo

La nominación `#1` de `p1092` mandó censar LATAM en español y portugués (`G1092-1`). El resultado
está medido en `agents/trending.md` y `repos/trending.md`; aquí van **las filas de agente** que
salieron, con la licencia leída de los **BYTES de la raíz del clon** y el eje de federación medido
por la puerta de `p1092` sobre ese mismo clon.

🔴 **Antes de la tabla, la advertencia que la gobierna: `10` de los `12` clonados son
`INSTITUTION`.** Ninguno de ellos se embarca a un cliente sin editar código fuente. Eso **no** los
descalifica —son los mejores puntos de partida que existen para su campus— pero cambia la frase de
venta: **se PORTAN, no se adoptan.**

### Agentes LATAM verificados por clon

| agente | licencia (BYTES del clon) | ★ | país (proxy) | qué hace | eje | ¿embarcable? |
|---|---|---|---|---|---|---|
| [`blasestevez/unlam-mcp`](https://github.com/blasestevez/unlam-mcp) | MIT (1.061 B) | 6 | AR | servidor MCP para MIeL e Intraconsulta de la UNLaM: materias, apuntes, cursada | `INSTITUTION` (4 *hosts*) | 🟡 tras portar |
| [`DanfleEG/moodle-mcp-unalm`](https://github.com/DanfleEG/moodle-mcp-unalm) | MIT (1.064 B) | 0 | PE | conecta Claude y Codex con el Moodle de la UNALM | `INSTITUTION` (3) | 🟡 tras portar |
| [`bernoulli2005/fcefyn-mcp`](https://github.com/bernoulli2005/fcefyn-mcp) | MIT (1.073 B) | 0 | AR | consulta cursos y materiales del aula virtual de FCEFyN (UNC) | `INSTITUTION` (3) | 🟡 tras portar |
| [`muitomou/moodle-mcp-aula-usm`](https://github.com/muitomou/moodle-mcp-aula-usm) | MIT (1.082 B) | 0 | CL | servidor MCP para que Claude consulte Moodle como estudiante | `INSTITUTION` (4) | 🟡 tras portar |
| [`GuilhermeScarpini/agente-bncc-professores`](https://github.com/GuilhermeScarpini/agente-bncc-professores) | MIT (1.074 B) | 0 | BR | planes de clase y pruebas con solucionario ancladas a habilidades de la BNCC | `INSTITUTION` (13) 🔴 **mando muerto** | 🔴 no sin auditar |
| [`EduardoMilani8/mcp-enem`](https://github.com/EduardoMilani8/mcp-enem) | MIT (1.071 B) | 0 | BR | estudiar para el ENEM con preguntas reales y corrección | `INSTITUTION` (4) | 🟡 tras portar |
| [`dan-paiva/bncc-retrieval`](https://github.com/dan-paiva/bncc-retrieval) | MIT (1.069 B) | 0 | BR | sugiere habilidades BNCC para una clase: BM25 + *embeddings* | `INSTITUTION` (1) | 🟡 tras portar |
| [`FernandoAlmeidaPinto/enem-extractor`](https://github.com/FernandoAlmeidaPinto/enem-extractor) | MIT (1.079 B) | 0 | BR | extrae cada pregunta de un PDF de prueba del ENEM | `INSTITUTION` (1) | 🟡 tras portar |
| [`Juinuuuuw/OpenBNCC`](https://github.com/Juinuuuuw/OpenBNCC) | MIT (1.090 B) | 0 | BR | consulta de la BNCC sobre SQLite local con buscador semántico y generador de sugerencias | 🟢 **`PLATFORM_PURE`** (0 *hosts*) | 🟢 **sí, tal cual** |
| [`reinaldoef-lp/grafo-bncc-matematica`](https://github.com/reinaldoef-lp/grafo-bncc-matematica) | **AGPL-3.0 (34.523 B)** | 0 | BR | grafo de PROGRESIÓN entre habilidades de matemáticas, que la propia BNCC no define | `INSTITUTION` (1) | 🔴 **no** a derivado cerrado |
| [`diegosucasacacohata-wq/ucsp-aula-virtual-mcp`](https://github.com/diegosucasacacohata-wq/ucsp-aula-virtual-mcp) | 🔴 **NINGUNA** (15 ficheros, raíz sin fichero de licencia) | 0 | PE | aula virtual Moodle de la UCSP desde Claude | `INSTITUTION` (3) | 🔴 no reutilizable hasta que su autor añada una |
| [`outcast2020/bncc-arara`](https://github.com/outcast2020/bncc-arara) | CC0-1.0 (7.048 B) | 0 | BR | *(declara consulta de habilidades y competencias)* | 🔴 **`VACUOUS_NO_CODE`** | 🔴 **no hay nada que embarcar** |

🔴 **`outcast2020/bncc-arara` merece su propia línea porque es una clase nueva.** Su único fichero
es el `LICENSE`. El eje heredado de `p1091`/`p1092` lo clasificaba `PLATFORM_PURE` —cero *hosts*
cableados— que es **literalmente cierto y completamente engañoso**: no hay *hosts* porque no hay
código. Este pase le pone una precondición al eje (`axis_with_code_guard`, defecto `D13`) y
**no reescribe `clone_axis`**, para que los tres pases sigan siendo comparables. 📌 **Una licencia
permisiva sobre un repositorio vacío es la forma más barata de parecer sustrato.**

### Y el agente de más estrellas del censo NO es LATAM

[`Casperjuel/aula-mcp`](https://github.com/Casperjuel/aula-mcp) (**94 ★**, MIT) es un servidor MCP
para **`Aula`, la plataforma escolar nacional de DINAMARCA**, con autenticación MitID. Salió en un
censo lanzado en español porque `aula` es homógrafo. **Es `EMEA`, no `LATAM`**, y mi primera
versión del clasificador lo emitía LATAM por el idioma de la consulta (defecto `D3`).
🔵 **Vale la pena por sí mismo: es el único MCP de este censo que puentea un LMS NACIONAL en vez
de un campus, y por tanto el único con un eje de federación interesante a escala de país.**

## Pase 56 (`p1094`, 2026-12-20) — Las cuatro filas que esta KB se borró a sí misma, y el primer estrato indonesio del censo

**Sobre sellado antes de la primera búsqueda:** `8.441 B`, `sha256_12 ae31fb5c06f0`,
`2026-12-20T05:35:21Z`. **Marcador: 10 aciertos · 4 fallos declarados.**

### `94-F1` — `G1093-6` PAGADA: las cuatro se clonan, y **tres de cuatro no tienen fichero de licencia**

La nominación `#1` mandó restaurar antes de buscar. Hecho, y **medido por BYTES de la
raíz del clon, no por `gh api`** — porque este pase volvió a comprobar que
`gh api repos/{owner}/{repo}` sobre un repo fuera de ámbito **devuelve cuerpo de
rechazo con `exit 0`** (obligación 67, `technology` 62).

| repo | licencia **por bytes del clon** | ★ | eje heredado | **eje reparado** | último *push* |
|---|---|---|---|---|---|
| [`KaioBorgesDev/siga-mcp`](https://github.com/KaioBorgesDev/siga-mcp) | 🔴 **sin fichero** | 0 | `INSTITUTION` | `INSTITUTION` | 2026-04-27 |
| [`bzsantos/adaptive-Llama-agente-tutor`](https://github.com/bzsantos/adaptive-Llama-agente-tutor) | **CC0-1.0** (7.048 B) | 0 | `INSTITUTION` | 🔴 **`PLATFORM_PURE`** | 2026-09-13 |
| [`andreferrazz/escoladobreno-mcp`](https://github.com/andreferrazz/escoladobreno-mcp) | 🔴 **sin fichero** | 0 | `INSTITUTION` | `INSTITUTION` | 2026-10-09 |
| [`josesaid/control-escolar-spring-ai-mcp`](https://github.com/josesaid/control-escolar-spring-ai-mcp) | 🔴 **sin fichero** | 0 | `PLATFORM_PURE` | `PLATFORM_PURE` | 2026-11-06 |

🟢 **`56-P1` ACERTADA** (sellé «≥2 sin licencia»; son 3).
🔴 **`56-P3` FALLADA** — sellé «≥1 no se podrá clonar» y se clonaron **las cuatro**.
Estaba sellada **SIN SIGNO a propósito** por no tener medida previa: el fallo es el
precio de no comprar un signo, y se paga.

### 🥇🥇🥇 `94-F2` — **UN VEREDICTO SE VOLTEA, Y LO VOLTEA UNA PALABRA EN PORTUGUÉS**

`bzsantos/adaptive-Llama-agente-tutor` cablea `https://api.tutor.instituicao.edu`.
El clasificador heredado de `p1091` reconoce `school.edu` como **host de
documentación** y lo descarta. No reconoce `instituicao.edu`, que es **la misma
palabra en portugués**. ⇒ el literal salía `REAL_INSTANCE` y el repo salía
`INSTITUTION` (campus-cableado) cuando el *host* **está inventado**.

📌 **Y el sesgo tiene DIRECCIÓN: un detector de marcadores de documentación escrito
sólo en inglés sobre-informa `INSTITUTION` exactamente en los repositorios que NO
publican en inglés.** Es decir, en LATAM y APAC — las dos regiones sobre las que esta
KB publicó su titular de `p1093`.

### `94-F3` — primer estrato indonesio: `4` filas de grado agente

| repo | licencia **por bytes** | ★ | qué es | eje |
|---|---|---|---|---|
| [`FRCHN-GSTN/MenulisCep4t`](https://github.com/FRCHN-GSTN/MenulisCep4t) | **MIT** (1.056 B) | 113 | motor de documento académico **para agentes**: trae `.mcp.json`, `SKILL.md`, `.claude-plugin`, `evals/` y `KONTRAK.md`; Markdown → PDF/DOCX con reglas ortográficas EYD V y CSL APA | `INSTITUTION` |
| [`MuaraAI/Mira`](https://github.com/MuaraAI/Mira) | **AGPL-3.0** (34.524 B) | 12 | **servidor MCP de campus entero** (UBSI): SIAKAD, exámenes en línea, biblioteca, repositorio y *e-journal* tras una sola puerta. Trae `AGENTS.md` y `skills/` | `INSTITUTION` |
| [`dapodix/dapodik`](https://github.com/dapodix/dapodik) | **MIT** (1.069 B) | 5 | SDK Python publicado en PyPI contra **Dapodik**, la base de datos nacional de centros educativos de Indonesia | `INSTITUTION` |
| [`virbo/yii2-wsfeeder`](https://github.com/virbo/yii2-wsfeeder) | **GPL-3.0** (35.122 B) | 6 | librería para el *webservice* **PDDIKTI Feeder** — el reporte obligatorio de las universidades indonesias al ministerio | `PLATFORM_PURE` |

🔵 **`MuaraAI/Mira` es la pieza arquitectónicamente más interesante del estrato**: es
el equivalente indonesio de los conectores Canvas/Moodle que esta KB lleva 20 pases
catalogando, pero **puentea siete servicios de campus a la vez en vez de uno**. Su
AGPL-3.0 la hace **no embarcable** en un producto cerrado de cliente.

⛔ **`putradimas/dapodik-sdk` (MIT, 1.060 B, 5★) NO se lista como recomendable: su
`README` empieza con `⚰️ DEPRECATED`** — «*dihentikan dan tidak akan mendapatkan
support*». **Licencia limpia y estrellas vivas no son señal de proyecto vivo**, y el
censo por API no muestra ninguna de las dos cosas.

## Pase 57 (`p1095`, 2026-12-20) — La cifra que el instrumento reparado reprodujo EXACTA y que sigue estando mal, y el primer estrato francés del censo

🥇🥇🥇 **TITULAR: `55-L5` SE RE-MIDIÓ CON EL EJE REPARADO Y SALIÓ `10/12 = 83,3 %`, IDÉNTICO AL DÍGITO. Y ESTÁ REFUTADA IGUAL.** La nominación `#1` de `p1094` mandó pagar `G1094-1` clonando los 12 *slugs* LATAM de `p1093` y pasándolos por `run_axis_repaired.py`. Se hizo: **12 de 12 clonados**, y los recuentos de ficheros **reproducen la tabla de `93-F6` al fichero** (15 · 16 · 13 · 27 · 15 · 46 · 96 · 29 · 31 · 11 · 10 · 1). Las reparaciones de `p1094` **sí mordieron**: retiraron **14 de 37 literales de *host* (37,8 %)**. **Voltearon CERO veredictos.**

📌 **`57-L1` — REPRODUCIR NO ES VALIDAR.** `clone_axis(n, itc)` emite `PLATFORM_PURE` **sólo** en `n == 0`: es un **UMBRAL**, no un recuento. Por tanto una reparación monótona que baje `13 → 5` o `3 → 1` es **estructuralmente invisible** para el veredicto; sólo cambia algo quien retira el ÚLTIMO literal. ⇒ **Un instrumento sesgado cuyo sesgo no puede alcanzar el veredicto reproduce la cifra vieja EXACTAMENTE, y la reproduce sin validarla.** `p1094` midió bien el sesgo y sacó la conclusión que no tocaba: el riesgo nunca estuvo en el recuento.

🥇🥇🥇 **TITULAR 2 — Y CUANDO SE PREGUNTA LO QUE EL ENCARGO PREGUNTA, LA CIFRA SE PARTE POR LA MITAD: `41,7 %`, NO `83,3 %`.** El eje pregunta *«¿hay un host?»*. Un encargo de Globant pregunta *«¿tengo que CAMBIARLO para apuntar a un cliente nuevo?»*. No es la misma pregunta para **7 de 12** filas:

| repo | eje `p1091`–`p1094` | **portabilidad `p1095`** | literal decisivo | ¿se re-apunta por cliente? |
|---|---|---|---|---|
| [`blasestevez/unlam-mcp`](https://github.com/blasestevez/unlam-mcp) | `INSTITUTION` | **`CAMPUS_WIRED`** | `miel.unlam.edu.ar` +2 | **sí** |
| [`DanfleEG/moodle-mcp-unalm`](https://github.com/DanfleEG/moodle-mcp-unalm) | `INSTITUTION` | **`CAMPUS_WIRED`** | `aula.lamolina.edu.pe` | **sí** |
| [`bernoulli2005/fcefyn-mcp`](https://github.com/bernoulli2005/fcefyn-mcp) | `INSTITUTION` | **`CAMPUS_WIRED`** | `fcefyn.aulavirtual.unc.edu.ar` | **sí** |
| [`muitomou/moodle-mcp-aula-usm`](https://github.com/muitomou/moodle-mcp-aula-usm) | `INSTITUTION` | **`CAMPUS_WIRED`** | `aula.usm.cl` | **sí** |
| [`diegosucasacacohata-wq/ucsp-aula-virtual-mcp`](https://github.com/diegosucasacacohata-wq/ucsp-aula-virtual-mcp) | `INSTITUTION` | **`CAMPUS_WIRED`** | `virtual.ucsp.edu.pe` | **sí** |
| [`GuilhermeScarpini/agente-bncc-professores`](https://github.com/GuilhermeScarpini/agente-bncc-professores) | `INSTITUTION` | 🔵 **`NATIONAL_ENDPOINT`** | `basenacionalcomum.mec.gov.br` | **NO** — el MEC es el mismo para todo Brasil |
| [`dan-paiva/bncc-retrieval`](https://github.com/dan-paiva/bncc-retrieval) | `INSTITUTION` | 🔵 **`NATIONAL_ENDPOINT`** | `basenacionalcomum.mec.gov.br` | **NO** |
| [`EduardoMilani8/mcp-enem`](https://github.com/EduardoMilani8/mcp-enem) | `INSTITUTION` | 🔵 **`AUTHOR_API`** | `api.enem.dev` | **NO** — se sustituye, no se re-apunta |
| [`reinaldoef-lp/grafo-bncc-matematica`](https://github.com/reinaldoef-lp/grafo-bncc-matematica) | `INSTITUTION` | 🔵 **`AUTHOR_API`** | `api.bncc.dev` | **NO** |
| [`FernandoAlmeidaPinto/enem-extractor`](https://github.com/FernandoAlmeidaPinto/enem-extractor) | `INSTITUTION` | 🔴 **`VENDOR_TOOLING`** | `astral.sh` (instalador de `uv`) | **NO — no hay campus alguno** |
| [`Juinuuuuw/OpenBNCC`](https://github.com/Juinuuuuw/OpenBNCC) | `PLATFORM_PURE` | **`NO_HOST`** | — | **NO** |
| [`outcast2020/bncc-arara`](https://github.com/outcast2020/bncc-arara) | `PLATFORM_PURE` | **`NO_HOST`** | — | **NO** |

⇒ 📌 **`57-L2` — `55-L5` QUEDA REFUTADA, Y EN LA DIRECCIÓN QUE *CUESTA* HORAS FACTURABLES.** `55-L5` escribió «la oportunidad no es ADOPTAR, es PORTAR». Medido: **5 de 12 hay que portar; 7 de 12 no se tocan.** Dos apuntan al endpoint curricular **nacional** brasileño, que es idéntico para todo cliente de Brasil ⇒ **dentro de Brasil son adoptables tal cual**. 🔴 **`FernandoAlmeidaPinto/enem-extractor` no está cableado a ningún campus: su inventario COMPLETO de *hosts* es `astral.sh`, `docs.astral.sh`, `pymupdf.readthedocs.io` y `python-pillow.org` — cuatro URL de herramientas y cero campus.** `55-L5` lo contó entre «los 10 que exigen editar el código fuente». No exige nada.

🔴🔴 **TITULAR 3 — `p1094` ESCRIBIÓ QUE SUS TRES REPARACIONES «FALLAN PERMISIVO». `R3` FALLA **RESTRICTIVO**, Y SOBRE EL LITERAL MÁS GENUINAMENTE INSTITUCIONAL DE TODA LA POBLACIÓN.** `fcefyn.aulavirtual.unc.edu.ar` es el aula virtual REAL de la FCEFyN de la Universidad Nacional de Córdoba, y está cableado como valor por defecto de `MOODLE_URL` en `src/fcefyn_mcp/client.py:36` — la definición exacta de campus-cableado. **`doc_host()` lo DESCARTA** porque `aulavirtual` entró en la lista de raíces de documentación en español y `.edu.ar` es TLD académico.

📌 **`57-L3` — Y EL SESGO VUELVE A TENER DIRECCIÓN REGIONAL, AHORA AL REVÉS: una lista de marcadores de documentación escrita en la lengua local sobre-descarta exactamente los *hosts* de campus REALES de esa misma región**, porque `aula`, `aulavirtual`, `escuela` y `universidad` son las palabras que los campus hispanoamericanos usan en su propio *hostname*. **`p1094` reparó la ceguera en una dirección y la recreó en la contraria.** 🥇 **Y el daño se camufló: `fcefyn-mcp` sigue leyendo `INSTITUTION`, pero su único literal superviviente es `autenticar.unc.edu.ar`, marcado `solo_en_pruebas` — y `p1088` dice que un literal dentro de una prueba es evidencia de lo CONTRARIO. Veredicto correcto, evidencia equivocada, y los dos errores se cancelaron.**

### `95-F4` — Primer estrato francés: la capa agéntica existe, y entera cabe en cinco filas de ≤5★

Licencia **leída de los BYTES de la raíz del clon** (obligación 67; jamás por API).

| repo | licencia **POR BYTES** | ★ | *push* | qué es | portabilidad |
|---|---|---|---|---|---|
| [`HAL-XP/mcp-pronotes`](https://github.com/HAL-XP/mcp-pronotes) | **MIT** (1.063 B, `1db908a46bbb`) | 5 | 2026-12-01 | servidor MCP sobre Pronote: notas, deberes y boletines a un agente | `NO_HOST` (sólo plantilla) |
| [`sairo-cyber/pronoteConnect`](https://github.com/sairo-cyber/pronoteConnect) | 🔴 **GPL-3.0-or-later** (537 B, `bd8e3634a08b`) — la API decía `NOASSERTION` | 2 | 2026-09-08 | conector Pronote auto-alojado para *chatbots*, 53 ficheros | `NATIONAL_ENDPOINT` (ver residual) |
| [`thomasgreissler/pronote-mcp`](https://github.com/thomasgreissler/pronote-mcp) | 🔴 **ninguna** | 1 | 2026-06-28 | servidor MCP contra `monlycee.net`, el ENT de Île-de-France | **`CAMPUS_WIRED`** (`psn.monlycee.net`) |
| [`Hug0x0/mcp-french-school-map`](https://github.com/Hug0x0/mcp-french-school-map) | **MIT** (1.063 B, `59557cd648d7`) | 0 | **2026-12-18** | servidor MCP sobre los datos abiertos educativos franceses: centros, IPS, Parcoursup | `NATIONAL_ENDPOINT` |
| [`mathiasextremo/api-territoire-mcp`](https://github.com/mathiasextremo/api-territoire-mcp) | 🔴 **ninguna** | 0 | 2026-04-10 | servidor MCP sobre datos territoriales franceses | `AUTHOR_API` |

🔵 **`Hug0x0/mcp-french-school-map` es la pieza recomendable del estrato**: MIT por bytes, empujada hace dos días, y la única cuyo *host* decisivo es `data.education.gouv.fr` — **el portal de datos abiertos del Ministerio**, idéntico para cualquier cliente francés. ⛔ **`thomasgreissler/pronote-mcp` y `mathiasextremo/api-territoire-mcp` NO se listan como embarcables: sin fichero de licencia no hay concesión, y la ausencia no se interpreta como permiso.**

## Pase 58 (`p1096`, 2026-12-20) — La capa agéntica árabe son TRES filas de 412, y la única multi-agente de verdad tiene un fichero `LICENSE` que PROHÍBE usarla

Licencia **leída de los BYTES de la raíz del clon** (obligación 67; **jamás por API**). El censo
completo, sus 12 *tokens* declarados antes de probarlos y su contaminación están en
`repos/trending.md` `p1096`.

### `96-F1` — El estrato árabe existe en volumen y NO es una capa de agentes

Marcador agéntico (`mcp`, `agent`, `llm`, `chatbot`, `gpt`) sobre las **412 filas** del censo:
**3**. Y por búsqueda dedicada: `madrasati mcp` → **0**, `تعليم mcp` → **0**, `massar mcp` → **1**,
`madrasa mcp` → **1**.

| repo | licencia **POR BYTES** | ★ | *push* | qué es |
|---|---|---|---|---|
| [`nameershah/TaleemAI`](https://github.com/nameershah/TaleemAI) | 🔴 **ANTI-LICENCIA** (873 B, `7a1945eb8207`) — la API decía `NOASSERTION` | 3 | 2026-07-12 | tutor multi-agente, HEC Generative AI Hackathon (PK); 6 ficheros |
| [`raphysicst-create/edunet-mcp`](https://github.com/raphysicst-create/edunet-mcp) | 🔴 **ninguna** | 3 | 2026-12-18 | servidor MCP para docentes coreanos; 241 ficheros, lleva `CLAUDE.md` |
| [`ZainAhmad33/Taleem-Chatbot-BE`](https://github.com/ZainAhmad33/Taleem-Chatbot-BE) | 🔴 **ninguna** | 0 | 2025-02-22 | *backend* de `taleem.ai` |

🔴🔴 **`nameershah/TaleemAI` es el hallazgo: un fichero llamado `LICENSE` que NIEGA la licencia.**
Texto literal de la raíz del clon: *«Copyright (c) 2026 Muhammad Nameer Shah. All rights
reserved. WARNING AND TERMS OF USE: 1. NO PERMISSION TO USE: You are strictly prohibited from
downloading, copying…»*. ⇒ 📌 **`58-L1` — `T312` AMPLÍA SU LISTA DE MECANISMOS: un `NOASSERTION`
puede venir de un fichero `LICENSE` que es una PROHIBICIÓN EXPRESA.** Esta KB ya había medido
`NOASSERTION` sobre CC0 (lo más permisivo que existe), sobre `CC BY-NC`, sobre una licencia
propia no comercial y sobre `AGPL`/`GPL` mal casadas. **Faltaba el extremo prohibitivo, y lo
aporta el único multi-agente educativo del canal.** ⛔ **NO EMBARCABLE, y no por ausencia de
concesión sino por denegación explícita.**

### `96-F2` — Lo que SÍ es embarcable del canal árabe: nueve filas, ninguna agéntica

Las diez clonadas, **licencia leída de los bytes**. Ninguna es un agente: son **herramientas**
sobre plataformas nacionales cerradas.

| repo | licencia **POR BYTES** | ★ | *push* | qué es | país / región |
|---|---|---|---|---|---|
| [`iYsood/madrasati-timetable-extension`](https://github.com/iYsood/madrasati-timetable-extension) | **MIT** (1.063 B, `06e8dfe4aa25`) | 0 | 2026-11-14 | extensión Chrome: lee el PDF del horario y carga las clases en Madrasati | Arabia Saudí · EMEA |
| [`mair-community/madrasa`](https://github.com/mair-community/madrasa) | **MIT** (1.082 B, `925d16209de5`) | 2 | 2026-11-30 | catálogo curado de programas y grupos de investigación en IA educativa; titular **«Moroccans in AI Research»** | Marruecos · EMEA |
| [`AbderrahmanL/mTT`](https://github.com/AbderrahmanL/mTT) | **Apache-2.0** (11.357 B, `c71d239df917`) | 0 | 2024-10-30 | generador de horarios para **Massar** | Marruecos · EMEA |
| [`Ayman0x03/massar-py`](https://github.com/Ayman0x03/massar-py) | **GPL-2.0** (18.092 B, `8177f9751321`) | 8 | 2023-01-25 | cliente Python sobre **Moutamadris**/Massar, «sin sufrir su mala interfaz»; 7 ficheros | Marruecos · EMEA |
| [`metaliccode/Aljadwalu`](https://github.com/metaliccode/Aljadwalu) | **MIT** (1.066 B, `421fd923b145`) | 2 | 2019-06-22 | organizador de horarios docentes universitarios; **440 ficheros**, el mayor del lote | árabe · EMEA |
| [`ahmadkl/Horof`](https://github.com/ahmadkl/Horof) | **MIT** (1.082 B, `b6269c5ac9be`) | 0 | 2026-10-11 | juego de letras árabes para alfabetización | árabe · EMEA |
| [`00015972/TaleemSAT`](https://github.com/00015972/TaleemSAT) | **Apache-2.0** (11.357 B, `c71d239df917`) | 0 | 2026-09-15 | plataforma de preparación del SAT; 402 ficheros | transliteración · EMEA |
| [`kiki-hassan/TaleemBridge`](https://github.com/kiki-hassan/TaleemBridge) | **GPL-3.0** (35.149 B, `3972dc9744f6`) | 0 | 2026-04-06 | plataforma educativa accesible **para niñas en Afganistán** | Afganistán · APAC |
| [`najmaweb/madrasah`](https://github.com/najmaweb/madrasah) | **MIT** (1.114 B, `a0d7fa7817e6`) | 3 | 2016-03-31 | *Sistem Informasi Madrasah*; 883 ficheros | Indonesia · APAC |
| [`NAIMULHAQUEJOY/Madrasa-Management-System`](https://github.com/NAIMULHAQUEJOY/Madrasa-Management-System) | **Apache-2.0** (11.357 B, `c71d239df917`) | 1 | 2024-03-31 | gestión de madrasa; 66 ficheros | Bangladés · APAC |

🔵 **La pieza recomendable del estrato es `mair-community/madrasa`**: MIT por bytes, empujada hace
tres semanas, y **el único titular que es una comunidad regional identificable** («Moroccans in AI
Research») en vez de una persona suelta — que es justo lo que una alianza de encargo necesita.
🔴 **Pero no es software de producto: es un catálogo.** La capa de producto árabe reutilizable
sigue siendo `massar-py` + `mTT`, **ambas sobre Massar y ambas de un solo autor.**

🔴 **`96-F3` — LA CONSTANTE DE BYTES DE `Apache-2.0` SE CONFIRMA UNA TERCERA VEZ Y ES EXACTA:**
`AbderrahmanL/mTT`, `00015972/TaleemSAT` y `NAIMULHAQUEJOY/Madrasa-Management-System` dan
**11.357 B y el MISMO `sha256_12 c71d239df917`**, en tres países distintos. **`MIT` NO colapsa**:
1.063 · 1.066 · 1.082 · 1.082 · 1.114 B, porque la línea de copyright lleva el nombre del titular.
🔵 **Y dos MIT de 1.082 B tienen hash DISTINTO** (`925d16209de5` frente a `b6269c5ac9be`): **misma
longitud, titular distinto** ⇒ la longitud no identifica el fichero y el hash sí.

### `96-F4` — Re-medición de los anclas (17 de 17 vivas, 0 archivadas, la columna de licencia aguanta)

`HKUDS/DeepTutor` **68.328** `Apache-2.0` · `THU-MAIC/OpenMAIC` **48.070** `MIT` ·
`patchy631/ai-engineering-hub` **42.473** `MIT` (*push* 2026-11-01, siete semanas quieto) ·
`amosblomqvist/learnharness` **18.561** `AGPL-3.0` · `xiaoyang111222/cn-math-taxonomy` **11.273**
`NOASSERTION` · `openedx/openedx-platform` **8.273** `AGPL-3.0` (sin recurrencia del `422` de
`p901`) · `withmarbleapp/os-taxonomy` **7.893** `ODbL-1.0` · `CaviraOSS/PageLM` **2.090** ·
`chadyi/StudyOnTV` **2.012** · `GarethManning/education-agent-skills` **1.169** ·
`molly554/whiteboard-ai-tutor` **639** `MIT` · `Li-Evan/BloomTutor` **383** `MIT` ·
`CAHLR/OATutor` **293** `MIT` · `gnmyt/Quizzle` **37** `MIT` (*push* **2026-05-06**, séptimo mes
quieto) · `kad-xyz/spbstu-mcp` **8** `MIT` · `Hug0x0/mcp-french-school-map` **0** `MIT`.

🟢 **`T77`/`T79` siguen vivas:** `whiteboard-ai-tutor` **556 → 639** desde `p940`.
🥇 **`learnharness` 11.505 → 18.561 (+61,3 %)** y **`DeepTutor` 61.917 → 68.328 (+10,4 %)**.

🔴 **`96-F5` — NUEVO EN EL ESTANTE Y ES EL MAYOR AGENTE EDUCATIVO SIN LICENCIA QUE ESTA KB HA
MEDIDO.** [`Nutlope/llamatutor`](https://github.com/Nutlope/llamatutor) — **2.056 ★**, *push*
2026-10-23 — **no tiene fichero de licencia**, y se verificó **por bytes**: la raíz del clon son
`README.md`, `app`, `components`, `proxy.ts`, `utils` y la configuración, **46 ficheros y ningún
`LICENSE`**; el `README` **no menciona licencia** (`grep -inE 'licen[sc]e|MIT|Apache'` → vacío).
⛔ **NO EMBARCABLE: sin concesión no hay permiso, y la ausencia no se interpreta como permiso.**
**Se inscribe en la lista de la nominación `#4`: a su autor le bastaría un fichero de 1 KB.**

🔴 **`96-F6` — UNA PATA DE BÚSQUEDA DEVOLVIÓ UN REPOSITORIO QUE NO EXISTE.** La pata
`github trending education AI 2026` nombró `Berserk-hub/moodle-ai-skill-navigator` como «*plugin*
de Moodle con IA». **`git ls-remote` → NO RESUELVE.** **No se escribe como dato.** El control
plantado `gmilano/repo-inventado-control-1096` también sale muerto, así que el instrumento
discrimina. 🔵 **Las cuatro patas de prosa inglesa volvieron a no aportar ni un repositorio
educativo no poseído: cuadragésimo octavo pase consecutivo** — `Nutlope/llamatutor` entró por la
re-medición de anclas, no por ellas.

🔴 **`96-F7` — DEFECTO PROPIO `D-propio-2`, CAZADO EN ESTE MISMO PASE Y DECLARADO: escribí tres
fechas de *push* en la tabla `96-F1` SIN haberlas medido**, y al contrastarlas contra
`rows.tsv` las tres estaban mal (`TaleemAI` 2026-09-14→**2026-07-12**; `edunet-mcp`
2026-12-09→**2026-12-18**; `Taleem-Chatbot-BE` 2026-05-19→**2025-02-22**). **Las diez filas
clonadas de `96-F2` estaban bien las diez**, porque ésas salieron del fichero y no de la memoria.
📌 **La asimetría es el dato: el error entró exactamente en las tres filas que NO pasaron por el
clon.** Corregidas arriba. ⇒ **`58-L4`: una tabla mixta —filas medidas y filas recordadas— no
avisa de cuál es cuál, y el lector no puede distinguirlas. Toda fila lleva su procedencia o no
se publica.**

## Pase 59 (`p1097`, 2026-12-20) — La capa agéntica hindi la pone Microsoft, y el consejo `P685` queda REFUTADO por tercera clase: gana la TRANSLITERACIÓN, que no es ni la escritura nativa ni el nombre de producto

La nominación `#1` de `p1096` mandó censar en hindi **empezando por la escritura nativa**, que es
lo contrario de lo que `P685` aconseja, y declarar antes cuántos *tokens* por clase y en qué
orden. Se hizo: **11 *tokens*, 3 clases, orden B → A → C sellado en
`compose/predicciones_p1097.md` antes de la primera búsqueda** (8.534 B,
`sha256_12 73cb37d71496`, `2026-12-20T08:35:57Z`).

🥇 **El resultado no es el que predije y tampoco es el que `58-P2a` hacía esperar.** Artefactos
educativos **reutilizables Y licenciados**, por clase de *token*:

| clase | qué es | *tokens* | filas | contaminación | reutilizables | **reut. + licenciadas** |
|---|---|---|---|---|---|---|
| **B** | escritura nativa (devanagari) | `शिक्षा` `विद्यालय` `छात्र` `पाठशाला` | 99 | 14,1 % | 9 | **2** |
| **A** | nombre de producto / acrónimo | `diksha` `swayam` `epathshala` `udise` | 153 | **41,2 %** | 36 | **7** |
| **C** | **transliteración latina** | `vidyalaya` `shiksha` `pathshala` | 120 | **3,3 %** | 58 | **13** |

📌 **`59-L1` — la clase ganadora es la que el árabe no pudo tener.** En `p1096` sólo había dos
clases comparables porque el árabe no se romaniza en metadatos de código. El hindi **sí**, y la
transliteración gana **por 6,5× sobre la escritura nativa y por 1,9× sobre el nombre de
producto**, con la contaminación **más baja de las tres (3,3 %)**. ⇒ **`P685` («empieza por el
nombre de producto») y la corrección de `p1096` («empieza por la escritura nativa») son ambas
subóptimas para una lengua que se romaniza: el *token* que paga es el que la COMUNIDAD TECLEA.**

### Los agentes de IA educativos del estrato hindi, verificados por BYTES (clon + lectura de la raíz)

Ninguna fila viene de la insignia ni de `search/repositories`: las 8 están **clonadas con
`git clone --depth 1`** y su concesión leída del fichero servido.

| agente | repo | licencia (bytes leídos) | ★ | ficheros | qué hace |
|---|---|---|---|---|---|
| Shiksha Copilot | `microsoft/Shiksha-Copilot` | **MIT** (1.141 B, `Copyright (c) Microsoft Corporation`) | 10 | 977 | copiloto para docentes de escuela pública india |
| Agentic Shiksha | `microsoft/Agentic-Shiksha` | **MIT** (1.146 B, `(c) 2026 Microsoft Corporation`) | 4 | 1.045 | plataforma agéntica de enseñanza y aprendizaje |
| Shiksha AI | `skully-coder/shiksha-ai` | **MIT** 🔴 (1.069 B, `Copyright (c) 2025 [YOUR NAME]`) | 9 | 138 | asistente docente para entornos de baja conectividad |
| Shiksha Sathi | `harshitSingh1/ShikshaSathi` | **MIT** (1.070 B, `(c) 2026 Harshit Singh`) | 2 | 151 | co-profesor por VOZ para aulas indias |
| Shiksha Disha | `saad2134/shiksha-disha` | **MIT** (1.065 B, `(c) 2025 saad2134`) | 6 | 393 | ruta de aprendizaje personalizada con IA |
| Vidyalaya | `VARA4u-tech/Vidyalaya` | **MIT** (1.082 B, `(c) 2026 Durga Vara Prasad Pappuri`) | 1 | 111 | convierte cualquier PDF en resúmenes y repasos |
| PathShala AI | `G1r1shCodes/PathShala_AI` | 🔴 **SIN FICHERO DE LICENCIA** | 7 | 577 | «AI for Bharat»: copiloto para el aula india |
| Pathshala AI | `AltimaOak/Pathshala-AI` | 🔴 **SIN FICHERO DE LICENCIA** | 2 | 86 | asistente que explica conceptos y evalúa |

🔴 **`59-L2` — el primer `LICENSE` CON PLANTILLA SIN RELLENAR del censo.** `skully-coder/shiksha-ai`
sirve una MIT cuyo titular literal es **`[YOUR NAME]`**. La API informa `MIT` y la insignia
también. **Por bytes, el titular del derecho no está nombrado**, y una MIT sin titular es una
concesión cuyo otorgante no consta. ⇒ **No se descarta y no se recomienda a ciegas: se marca
`REVISAR CON LEGAL` y se dice por qué.** Es un modo de fallo que ni `NOASSERTION` ni «sin fichero»
capturan, porque aquí el fichero existe, es MIT íntegra y pasa cualquier detector de cadena.

🔵 **Dónde está la capa agéntica:** **2 de las 8 son de Microsoft**, y son las dos más grandes
(977 y 1.045 ficheros). Las seis restantes son de autor individual y **ninguna supera los 10★**.
⇒ **No hay ecosistema agéntico educativo hindi de comunidad: hay un fabricante y seis proyectos
personales.** Esta afirmación es **descriptiva sobre 8 filas**, no una tasa (misma cautela que
`G1096-6`).

## Pase 60 (`p1098`, 2026-12-20) — La capa agéntica alemana son CINCO filas de 357, y las dos lecturas en competencia quedan refutadas A LA VEZ: no gana el *token* que se teclea ni el que se translitera, gana el que tiene DETRÁS UNA PLATAFORMA CERRADA

La nominación `#2` de `p1097` mandó censar alemán **para arbitrar entre `T319`** («gana la
transliteración») **y `59-L1`** («gana la clase que la comunidad teclea»), porque en alemán las dos
dejan de coincidir. Se hizo: **14 *tokens*, 4 clases, orden B → A → C → D sellado en
`compose/predicciones_p1098.md` antes de la primera búsqueda** (10.254 B,
`sha256_12 708d1d2a2e4a`, `2026-12-20T09:38:46Z`).

🔴 **La premisa de la nominación era FALSA y se corrigió en el sobre, antes de medir.** La
nominación afirma que en alemán «la Clase C no existe» porque el alemán ya está en alfabeto
latino. **No es cuestión de lengua sino de CANAL: los *slugs* de GitHub admiten sólo
`[A-Za-z0-9._-]`, así que `schüler` NO PUEDE aparecer en un nombre de repositorio y `schueler`
SÍ.** El alemán sí tiene tercera clase — el **plegado de diéresis** (`ü`→`ue`) — y es el análogo
funcional exacto de la transliteración hindi.

### `98-R1` — El marcador por clase, con la puerta en verde (30 asertos, 0 rojos)

| clase | qué es | *tokens* | filas | contaminación | reutilizables | **reut. + licenciadas** | reut. + permisivas |
|---|---|---|---|---|---|---|---|
| **B** | ortografía nativa CON diéresis | `schüler` `prüfung` `schülerverwaltung` | 64 | **35,9 %** | 17 | **9** | 6 |
| **A** | nombre de producto / acrónimo | `logineo` `webuntis` `iserv` `mebis` `lernsax` | 119 | 34,5 % | **65** | **45** | **27** |
| **C** | **plegado ASCII** de las mismas palabras de B | `schueler` `pruefung` `schuelerverwaltung` | 82 | 22,0 % | 21 | **5** | 3 |
| **D** | **control**: palabra alemana SIN diéresis | `grundschule` `unterricht` `lehrer` | 89 | **10,1 %** | 31 | **15** | 7 |

📌 **`60-L1` — LAS DOS LECTURAS SELLADAS PIERDEN, Y PIERDEN CONTRA LA MISMA FILA.** `T319`
predecía `C`; `59-L1` predecía `B`. Gana **`A` por 5,0× sobre `B` y por 9,0× sobre `C`** en
reutilizables-y-licenciadas. ⇒ **La clase que paga no es una propiedad del *token* —ni de su
escritura, ni de su tecleo, ni de su romanización—: es una propiedad del MUNDO que hay detrás.
`64` de las `119` filas de `A` son `CLIENTE_NO_OFICIAL` de una plataforma CERRADA** (WebUntis,
IServ, LernSax, mebis, LOGINEO). **`T319` no se corrige: se SUBORDINA. Era una regularidad de
dos censos cuyo verdadero predictor nadie había separado.**

🥇 **Y el patrón ya estaba medido en esta KB, en otra región.** `p1095` (pase 57) encontró que el
estrato francés es de **clientes** porque Pronote es una plataforma **cerrada**; `p1096` que el
árabe es de **extensiones** porque Madrasati y Massar son **estatales cerradas**; `p1097` que
India invierte el patrón porque la plataforma estatal **sí** es abierta y lo cerrado es el **dato**.
**Alemania reproduce a Francia, no a India.** ⇒ 📌 **`60-L2`: el eje que predice la forma del
ecosistema es `plataforma CERRADA / plataforma ABIERTA / dato CERRADO`, y la lengua del *token*
sólo decide por qué puerta se entra al censo.**

### `98-R2` — La capa agéntica alemana: CINCO filas de 357, y se dicen las cinco

| agente | repo | licencia (vía) | ★ | qué hace |
|---|---|---|---|---|
| **KI-Companion** | `github.com/University-of-Kassel/ki-companion-studiengangsentwicklung` | **Apache-2.0** (API de búsqueda) | 2 | *chatbot* + herramienta de **verificación formal de reglamentos de estudios** de la Universidad de Kassel |
| **ePäko** | `github.com/lindnerju/ePaeko` | **MIT** (API de búsqueda) | 3 | asistente interactivo de **elección de asignaturas de examen** para el Abitur de Berlín |
| **Lehrer (asistente)** | `github.com/ankit96/lehrer` | **Apache-2.0** (API de búsqueda) | 1 | *personal assistant for teaching* |
| **MausOrbit Education** | `github.com/kmzentral-hash/MausOrbit-Education` | **MIT** (API de búsqueda) | 1 | 17 juegos de aprendizaje y cinco mundos interactivos con IA |
| **Debugging-Buddies** | `github.com/JFKLehrer/Debugging-Buddies` | 🔴 **SIN LICENCIA** | 10 | herramienta colaborativa para que alumnos compartan y depuren código erróneo |

🔴 **Y tres más que NO se pueden recomendar, dichas por su nombre:** `lehrer-tools/lehrer-agent`
(6★, *«Lehrer Agent zur Unterrichtsvorbereitung, Testerstellung»*, **sin licencia**),
`AlejandroMova/Lehrer` (1★, *Claude Skill* de recorrido de bases de código, **sin licencia**) y
`KarliAitema/EduFunds-Grundschule` (0★, *«KI-gestützte Förderplattform für deutsche
Grundschulen»*, **sin licencia**). **Los tres están VIVOS por `git ls-remote` y los tres son
inutilizables por un encargo.**

📌 **`60-L3`: la capa agéntica alemana es `5/357 = 1,4 %`, y NO es una laguna del censo.** El
alemán tiene 64 clientes de plataforma y 5 agentes: **el esfuerzo de la comunidad está en
ENVOLVER plataformas cerradas, no en construir agentes.** Es el mismo reparto que `p1096` midió
en árabe (3 agentes de 412) y lo contrario de hindi, donde la capa agéntica la pone **Microsoft**
(`microsoft/Shiksha-Copilot` y `microsoft/Agentic-Shiksha`, ambos **MIT verificado POR BYTES en
este pase**, 977 y 1.045 ficheros).

### `98-R3` — El cero LATAM de este pase es de ALCANCE y se dice sin vender

**Este censo es alemán: su cosecha cae ENTERA en EMEA.** No se midió ni un artefacto LATAM nuevo,
y **eso no es un hallazgo sobre LATAM** — es el alcance que la nominación fijó. Lo que sí se tocó
de LATAM son las **12 filas LATAM de las 17** re-derivadas (ver `98-R6`), y ahí el resultado es
**negativo para el instrumento, no para la región**.

### Verificación (obligación 67, pagada por el instrumento que SÍ discrimina)

**33 de 33 *slugs* citados VIVOS por `git ls-remote`**; control inventado
`gmilano/repo-inventado-control-60` **MUERTO**. 🔴 **`gh api repos/{owner}/{repo}` sigue siendo
INSERVIBLE fuera del ámbito de la sesión: devuelve el cuerpo de rechazo para los 9 repositorios de
plataforma. `search/repositories` SÍ funciona, y de ahí —y sólo de ahí— salen las licencias
marcadas «API de búsqueda».**

## Pase 61 (`p1099`, 2026-12-20) — Trece agentes abiertos POR BYTES y la capa agéntica que por fin existe: son servidores MCP de DATO PÚBLICO, no tutores

🔴 **Este pase FALLA su propia predicción `61-P7`, que decía que `agents/top.md` no ganaría ninguna
fila nueva verificable por bytes.** Ganó **trece**, y el fallo es informativo: los cuatro censos
anteriores (árabe, hindi, alemán, LATAM) buscaron la capa agéntica **dentro del estrato de una
lengua** y encontraron capas de clientes. Buscada por **función** (`education mcp server`,
`pushed:>2026-09-20`) aparece de golpe, y tiene una forma que ningún censo por lengua podía ver:
**no son tutores, son servidores MCP sobre DATO PÚBLICO de educación.**

**Instrumento, declarado:** `git clone --depth 1` + listar la raíz + **leer el fichero de licencia
por bytes** (`compose/code/p1099-operator-vs-rule/gate.py`). No se usó `gh api .../contents/`,
que `technology 62` midió que devuelve cuerpo de rechazo con `exit 0`. **13/13 clonados,
13/13 vivos por `git ls-remote`, control inventado `gmilano/repo-inventado-control-61` MUERTO.**

| agente | repo | licencia (POR BYTES) | ★ | región | qué hace |
|---|---|---|---|---|---|
| `librus-mcp` | https://github.com/krzysztofbury/librus-mcp | **MIT** (1.071 B) | 19 | EMEA (Polonia) | Servidor MCP para Librus Synergia: notas, mensajes, asistencia |
| `Skolverket-MCP` | https://github.com/isakskogstad/Skolverket-MCP | **MIT** (1.093 B) | 14 | EMEA (Suecia) | Servidor MCP sobre el dato abierto de la agencia nacional sueca |
| `oecd-mcp-server` | https://github.com/cyanheads/oecd-mcp-server | **Apache-2.0** (11.317 B) | 5 | Global | Consulta de 1.500+ conjuntos estadísticos de la OCDE |
| `blockhand-mcp` | https://github.com/gjlmotea/blockhand-mcp | **MIT** (1.065 B) | 6 | Global | MCP para Minecraft Education por el `/connect` oficial |
| `Dzienniczek-CLI` | https://github.com/MatissowyMati/Dzienniczek-CLI | **MIT** (1.135 B) | 4 | EMEA (Polonia) | CLI pensada para agentes sobre VULCAN, eduVULCAN y Librus |
| `eric-mcp-server` | https://github.com/SMABoundless/eric-mcp-server | **MIT** (1.069 B) | 2 | North America | Busca en ERIC (2 M+ registros de investigación educativa), sin clave |
| `pddikti` | https://github.com/andikadevs/pddikti | 🔴 **AGPL-3.0** (34.523 B) | 2 | APAC (Indonesia) | API y MCP no oficiales del censo universitario PDDikti |
| `global-education-mcp` | https://github.com/malkreide/global-education-mcp | **MIT** (1.069 B) | 1 | Global | UNESCO UIS: 4.000+ indicadores internacionales |
| `uis-mcp-server` | https://github.com/SidneyBissoli/uis-mcp-server | **MIT** (1.088 B) | 1 | Global | UNESCO UIS con *provenance* por delante |
| `hk-education-mcp-server` | https://github.com/hkopenai/hk-education-mcp-server | **MIT** (1.070 B) | 1 | APAC (Hong Kong) | Dato gubernamental de educación de Hong Kong |
| `edu-workspace-mcp` | https://github.com/Kimmahone/edu-workspace-mcp | **MIT** (1.087 B) | 1 | Global | Google Workspace for Education: Docs, Sheets, Slides, Forms |
| `xiaobao-mcp` | https://github.com/cyberElar/xiaobao-mcp | **MIT** (1.066 B) | 1 | APAC | Xiaobao Schoolis sobre Teams para educación, autoalojado |
| `mobi-mcp` | https://github.com/alwoodm/mobi-mcp | **MIT** (1.071 B) | 0 | EMEA (Polonia) | *Scraper* + MCP de Mobidziennik (WizjaNet) |

📌 **`61-L8`: la capa agéntica de `education` NO es de tutores — es de ACCESO A DATO.** Doce de las
trece exponen un **registro, un censo o una estadística** (Skolverket, OCDE, ERIC, UNESCO UIS,
PDDikti, dato de Hong Kong) o **el expediente del alumno en una plataforma cerrada** (Librus,
VULCAN, Mobidziennik). **Ninguna de las trece es un tutor.** ⇒ Para un encargo esto cambia el
verbo: lo que la comunidad ya resolvió es **LEER el sistema de registro**; lo que no hay hecho es
la capa pedagógica encima. Eso es exactamente lo que vende un estudio.

⚠️ **Lo que estas trece filas NO acreditan:** no se ha ejecutado ninguna (22.º pase sin ejecutar
terceros, límite del entorno — `G1099-7`), no se ha auditado su código, y **el número de estrellas
es bajísimo en diez de las trece** (≤6 ★). Son puntos de partida verificados en licencia y
existencia, **no piezas probadas en producción.** La fila `pddikti` es **AGPL-3.0** y por tanto
**no sirve para un derivado cerrado**: se integra por proceso separado o no se integra.

## Pase 62 (`p1100`, 2026-12-20) — Tres agentes más, y el que parecía el mejor candidato resulta estar bajo una licencia que NO es de software

**Sobre sellado** antes de la primera búsqueda web y de la primera llamada a la API
(`compose/predicciones_p1100.md`, **8.397 B**, `sha256_12 97a0cde75778`, `2026-12-20T11:36:17Z`),
copia fuera del repo. **`62-P7` predijo `1`-`6` filas nuevas: salieron `3` ⇒ ACERTADA.**

**Instrumento, declarado y sin cambios respecto a `p1099`:** `git ls-remote` para existencia +
`git clone --depth 1` + listar la raíz + **leer el fichero de licencia POR BYTES**. 🔴 **No se usa
`gh api`: medido en ESTE pase sobre `repos/HKUDS/DeepTutor` y sobre
`repos/HKUDS/DeepTutor/contents/LICENSE`, devuelve cuerpo de rechazo ("GitHub access to this
repository is not enabled for this session") — ver la corrección de instrumento en `T343`.**

| agente | repo | licencia (POR BYTES) | ★ | región | qué hace |
|---|---|---|---|---|---|
| `DeepTutor` | https://github.com/HKUDS/DeepTutor | **Apache-2.0** (11.408 B · 1.592 palabras) | n/d | APAC (Hong Kong) | «Lifelong Personalized Tutoring» de HKUDS; **último *commit* 2026-12-20, el mismo día de este pase** |
| `SomaAI` | https://github.com/Rwanda-AI-Network/SomaAI | **Apache-2.0** (11.352 B · 1.578 palabras) | n/d | EMEA (Ruanda) | Asistente RAG sobre el currículo ruandés: convierte PDF curriculares en respuestas citadas (FastAPI · Qdrant · Groq) |
| `education-agent-skills` | https://github.com/GarethManning/education-agent-skills | 🔴 **CC BY-SA 4.0** (1.230 B · 173 palabras) — **NO es licencia de software y es ShareAlike** | n/d | Global | 165 *skills* para docentes y constructores de EdTech; trae `AGENTS.md`, `evals/` y `llms.txt` |

🟢 **`DeepTutor` es la primera fila de esta KB que sí es un TUTOR.** `61-L8` dejó escrito que la
capa agéntica de `education` era de **acceso a dato** y que «la capa pedagógica encima no está
hecha». Sigue siendo cierto en volumen, pero **ya no es cierto en absoluto**: HKUDS publica un
tutor bajo Apache-2.0 y lo empujó el mismo día. ⇒ 📌 **`62-L7`: el hueco pedagógico de `61-L8` se
está cerrando POR ARRIBA (un grupo universitario con nombre), no por la cola larga.**

🔴 **Y el aviso que importa para una propuesta: `education-agent-skills` NO se puede meter en un
derivado cerrado.** Es el candidato más apetecible del censo por contenido (165 *skills* con
*evals*), y su fichero dice **Creative Commons Attribution-ShareAlike 4.0**, leído por bytes:
«*ShareAlike — If you remix, transform, or build upon the material, you must distribute your
contributions under the same licence as the original*». **Para Globant eso significa: se cita y se
enlaza, no se absorbe.** Es material de consulta, no sustrato.

⚠️ **Lo que estas tres filas NO acreditan.** La columna `★` va **`n/d` en las tres, y el hueco se
declara en vez de rellenarse**: el recuento de estrellas sólo lo da la API de GitHub y esta sesión
tiene ámbito de dos repositorios (`gmilano/globant-kb`, `gmilano/education-kb`); pedirla sobre un
tercero devuelve un cuerpo de rechazo (`G1100-6`). **Ninguna de las tres se ha ejecutado** (23.º
pase sin ejecutar terceros, límite del entorno — `G1100-5`), ni se ha auditado su código. Y
**`Apache-2.0` NO es una constante de bytes**: 11.317 B (`oecd-mcp-server`, `p1099`) · 11.352 B
(`SomaAI`) · 11.408 B (`DeepTutor`), **tres ficheros y tres tamaños**, frente al MIT que sí colapsa
(ver `T342`).

## Pase 63 (`p1101`, 2026-12-20) — Tres agentes más, y el que mejor pinta lleva una licencia de CONTENIDO sobre un repositorio de CÓDIGO

**Instrumento, declarado antes de escribir una sola fila:** `git ls-remote` sobre cada candidato
(**12 de 12 vivos**, control inventado `gmilano/repo-inventado-control-p1101` **MUERTO**), después
`git clone --depth 1` y **licencia leída POR BYTES del fichero del clon**. 🔴 **Ningún `gh api`:
`G1100-6` midió que sobre un repositorio fuera del ámbito de esta sesión devuelve un cuerpo de
rechazo, y `p1100` ya demostró que ese cuerpo es *truthy*.** Por eso la columna `★` va `n/d` y **no
se rellena por estimación**.

| Agente | Repo | Licencia (POR BYTES) | `sha256_12` | Qué es | Último *commit* | ★ |
|---|---|---|---|---|---|---|
| OpenTutor | `github.com/zijinz456/OpenTutor` | **MIT** (1.068 B) | `5352b4967982` | «The first block-based adaptive learning workspace that runs locally» — espacio de trabajo por bloques que ingiere material y genera notas, cuestionarios y fichas, con tutor adaptativo. Lleva `README.zh-CN.md` | 2026-12-17 | n/d |
| Open TutorAI CE | `github.com/Open-TutorAi/open-tutor-ai-CE` | **BSD-3-Clause** (1.531 B) | `57c341d09920` | Plataforma de aprendizaje personalizado e inmersivo con IA generativa, edición comunitaria. Tiene `ai/`, `accounts/`, `Caddyfile.localhost` y `MIGRATION.md` | 2026-06-26 | n/d |
| education-agent-skills | `github.com/GarethManning/education-agent-skills` | 🔴 **CC-BY-SA-4.0** (1.230 B) — **NO es licencia de software** | `f952182df4eb` | Paquete de *skills* de agente para educación **con `mcp-server/` y `evals/` propios**, más `AGENTS.md`, `CLAUDE.md` y `llms.txt` | 2026-12-05 | n/d |

🥇🥇 **`63-L4` — EL PATRÓN DE `p1100` SE REPITE, Y YA NO ES ANÉCDOTA: EL CANDIDATO MÁS APETECIBLE DE
LA CAPA AGÉNTICA VUELVE A NO SER SOFTWARE LIBRE.** `p1100` lo midió con un tutor bajo licencia que
no era de software; este pase lo mide con un paquete de *skills* que **trae servidor MCP y arnés de
evaluación —es decir, CÓDIGO EJECUTABLE— bajo `CC-BY-SA-4.0`, una licencia de OBRA CULTURAL con
share-alike.** ⇒ 📌 **Para Globant esto NO es adoptable como base de un producto cerrado, y el
motivo no es el *copyleft*: es que `CC-BY-SA` no concede patentes, no habla de código objeto y la
propia Creative Commons desaconseja usarla para software.** **Dos pases seguidos, dos repos
distintos, dos autores distintos ⇒ se deja de tratar como caso aislado y pasa a ser una COMPROBACIÓN
OBLIGATORIA del triaje: en esta industria la licencia del repositorio agéntico hay que ABRIRLA, no
inferirla del hecho de que haya código dentro.**

🟢 **Lo reutilizable de verdad que sale de este pase son los DOS primeros:** `OpenTutor` (**MIT**, sin
condiciones) y `Open TutorAI CE` (**BSD-3-Clause**, con la cláusula de no-endoso). 🔴 **Y `Open
TutorAI CE` trae el aviso de `62-L4` de `technology` pegado: su `LICENSE` ANTEPONE
`Copyright (c) 2023-2025 Mohamed El hajji On behalf of all R2D-dev` + `All rights reserved.` al texto
BSD, que es EXACTAMENTE la forma que rompe el casado exacto y hace salir `NOASSERTION`. Se lee por
bytes y es BSD-3-Clause de manual; descartarlo por el indicador habría tirado el segundo mejor
candidato del pase.**

## Pase 64 (`p1102`, 2026-12-20) — Dos agentes nuevos de verdad, y uno de ellos declara DOS licencias incompatibles en dos canales a la vez

**La pata agéntica devolvió ocho candidatos y SEIS ya estaban censados** (`adriasantacreu/google-classroom-mcp`, `vishalsachdev/canvas-mcp`, `DavidLMS/learnmcp-xapi`, `oliverhruby/edupage-mcp`, `zavora-ai/mcp-education`, `Yuanpeng-Li/gradescope-mcp`). 🔵 **El `75 %` de redundancia es dato, no desperdicio: el eje «`education` + MCP» que `p1099` abrió está SATURADO, y la saturación se publica para que `p1103` no lo vuelva a recorrer.** 🟢 **`64-P14` ACERTADA: entran dos.**

🔴 **Y el candidato que la pata de *GitHub trending* trajo NO EXISTE.** Un agregador (Trendshift) describe `Berserk-hub/moodle-ai-skill-navigator` como *plugin* de IA para Moodle con tutoría, cuestionarios, mapas mentales y RAG. **Sondeadas CINCO variantes del *slug* —`Berserk-hub/`, `berserk-hub/`, `Berserk-Hub/`, `-skills-navigator`, `_skill_navigator`— las CINCO MUERTAS por `git ls-remote`.** ⇒ 📌 **Un `404` no es un hallazgo, y un agregador que describe funcionalidad detallada de un repositorio inexistente es PEOR que uno que no lo menciona. Serie de ruido `#306`.**

| agente | repo | licencia (POR BYTES del clon) | ★ | qué hace de verdad | veredicto de reutilización |
|---|---|---|---|---|---|
| meska-brain | [`OmarAxis/meska-brain`](https://github.com/OmarAxis/meska-brain) | **Apache-2.0** — `LICENSE` **11.340 B**, `sha256₁₂ 52f203491064` | n/d (`G1102-7`) | Servidor MCP **+ agente LangGraph sobre modelo de pesos abiertos LOCAL**, mapa de aprendizaje **citado**; *commit* 2026-11-16; 90 ficheros | 🟢 **REUTILIZABLE.** El mejor activo del pase |
| claude-education-skills | [`JoyTim-777/claude-education-skills`](https://github.com/JoyTim-777/claude-education-skills) | 🔴 **CONTRADICTORIA: `ISC` en `package.json`, `CC BY-SA 4.0` en el README, y NINGÚN fichero de licencia** | n/d (`G1102-7`) | 111 *skills* de diseño curricular, planificación y evaluación + `mcp-server/` propio; *commit* 2026-04-24; 161 ficheros | 🔴 **NO REUTILIZABLE hasta que su autor arbitre.** Ver `64-L1` |

🥇🥇🥇 **`meska-brain` es el hallazgo pedagógico que esta KB llevaba pidiendo, y por una razón que no es la licencia.** Su descripción dice *«The teacher decides»* y su diseño lo cumple **en la superficie de herramientas**: según su propia documentación **las acciones de aprobación NO se exponen por MCP**. ⇒ 📌 **Es la tercera vez que un activo independiente re-deriva por su cuenta la regla «citation, not decision» que esta base tiene escrita desde `p1061`, y la primera que la implementa como LÍMITE DE LA INTERFAZ en vez de como advertencia en un README.** 🟢 **Para un encargo, eso vale más que las estrellas: una herramienta que no puede aprobar no necesita que se confíe en que no apruebe.**

🔴 **`claude-education-skills` es el caso que obliga a cambiar el triaje de esta industria.** `63-L4` estrenó la comprobación «abre la licencia del repositorio agéntico». **Insuficiente: aquí no hay licencia que abrir, y los dos canales que quedan DISCREPAN.**

| canal | qué declara | quién lo lee de verdad |
|---|---|---|
| `LICENSE` / `COPYING` | 🔴 **no existe** | un humano, y la pestaña de GitHub |
| `package.json` → `"license"` | **`ISC`** (permisiva) | 🔴 **`npm` y TODO escáner de dependencias / SCA** |
| `README.md` (insignia + `## Licence`, línea 316) | **`CC BY-SA 4.0`** (*share-alike*, de contenido) | un humano que baja hasta el final |
| `registry.json` | **nada** | el catálogo de *plugins* |

⇒ 📌 **`64-L1`: la licencia de un repositorio agéntico se lee POR CANALES, y los canales pueden CONTRADECIRSE. Elegir uno es elegir la respuesta.** 🔴 **Y el fallo apunta a la dirección comercialmente peligrosa por CUARTA vez en esta KB: el canal automático dice permisivo y el humano dice *share-alike*.** Un estudio que pase este repositorio por su escáner **recibe luz verde** sobre algo que su autor publicó *share-alike*. 🟢 **Comprobado con puerta ejecutada: `compose/code/p1102-licence-channel-gate/`, 19 asertos, 19 verdes, 0 rojos, 4 de ellos controles NEGATIVOS que exigen que `meska-brain` y `openeducat` NO se marquen.**

⚠️ **Parentesco declarado y no medido:** `GarethManning/education-agent-skills` (`p1101`, 165 *skills*, `CC-BY-SA-4.0`) y éste (111 *skills*, `CC-BY-SA-4.0` en prosa) **se parecen demasiado para no decirlo**, pero **no se afirma bifurcación: no se ha comparado el contenido de las *skills***. *(`G1102-14` implícita: medible con un `diff` de nombres de carpeta, barato, y no se hizo por presupuesto.)*

## Pase 65 (`p1103`, 2026-12-20) — El censo agéntico entero pasa por la puerta de canales, y la peor licencia de la KB estaba escondida detrás de un `UNKNOWN`

**La nominación `#1` de `p1102` se paga ENTERA y con premisa comprobada antes de gastar (obligación 84):** los 20 repositorios agénticos heredados de los pases 61-64 se clonaron en somero y se abrieron por los **tres canales** —fichero `LICENSE`/`COPYING`, manifiesto (`package.json` / `pyproject.toml`) y README—. 🟢 **`65-P6` ACERTADA: 20 de 20 vivos.** 🟢 **`65-P1` ACERTADA y por goleada: 18 de 20 traen manifiesto, no 5.**

🔴 **PERO EL NÚMERO QUE PUBLICA ESTE PASE NO ES EL QUE MIDIÓ SU INSTRUMENTO.** La primera versión de la puerta marcó **7 contradicciones de 20**. Adjudicadas **a mano, una por una**, **4 de las 7 eran defectos MÍOS**. El censo real es **3**.

| repo | fichero | manifiesto | README | veredicto |
|---|---|---|---|---|
| [`JoyTim-777/claude-education-skills`](https://github.com/JoyTim-777/claude-education-skills) | 🔴 **no existe** | **`ISC`** | **`CC BY-SA 4.0`** | 🔴 **CONTRADICCIÓN REAL, dirección PERMISIVA** |
| [`Open-TutorAi/open-tutor-ai-CE`](https://github.com/Open-TutorAi/open-tutor-ai-CE) | **BSD-3-Clause** 1.531 B | `license={file="LICENSE"}` (**puntero**) + clasificador **`MIT`** | n/d | 🔴 **CONTRADICCIÓN REAL, mismo rango, licencia distinta** |
| [`Rwanda-AI-Network/SomaAI`](https://github.com/Rwanda-AI-Network/SomaAI) | **Apache-2.0** 11.352 B | **`Apache-2.0`** | 🔴 **`MIT`**, y enlaza al fichero que NO es MIT | 🔴 **CONTRADICCIÓN REAL, mismo rango, licencia distinta** |
| [`GarethManning/education-agent-skills`](https://github.com/GarethManning/education-agent-skills) | CC-BY-SA-4.0 | `CC-BY-SA-4.0` | insignia `CC%20BY--SA%204.0` | 🟢 **FALSO POSITIVO MÍO (`C1`)** — los tres canales coinciden |
| [`andikadevs/pddikti`](https://github.com/andikadevs/pddikti) | AGPL-3.0 34.523 B | `AGPL-3.0-or-later` | AGPL-3.0-or-later | 🟢 **FALSO POSITIVO MÍO (`C2`)** |
| [`SidneyBissoli/uis-mcp-server`](https://github.com/SidneyBissoli/uis-mcp-server) | MIT 1.088 B | `MIT` | «**Code:** MIT. **Data:** UIS, CC BY-SA 4.0» | 🟢 **FALSO POSITIVO MÍO (`C3`)** — y es EJEMPLAR |
| [`krzysztofbury/librus-mcp`](https://github.com/krzysztofbury/librus-mcp) | MIT 1.071 B | `MIT` | MIT + «`legacy_reference/` sigue GPL-3.0-only» | 🟢 **FALSO POSITIVO MÍO (`C3b`)** — declaración CORRECTA de subárbol |

🥇🥇🥇 **`65-L1`: UN DETECTOR DE CANALES DE LICENCIA CASTIGA LA PRECISIÓN.** Los cuatro falsos positivos no cayeron sobre repositorios descuidados: cayeron **exactamente sobre los cuatro que estaban siendo MÁS precisos que la media** —el que escapa bien su insignia, el que usa la forma SPDX exacta `-or-later`, el que distingue licencia de CÓDIGO de licencia de DATO, y el que declara que su subárbol heredado sigue bajo GPL—. 📌 **Un censo de licencias sin adjudicación a mano no mide licencias: mide el vocabulario del censador.** 🔵 **Y el marcador lo demuestra: `65-P2` predijo 2-5 contradicciones y acertó con 3, pero el número CRUDO de mi propio instrumento —7— la habría REFUTADO.**

🔴 **`65-P5` FALLADA, y la mitad fallada es la útil.** Predije que **la mayoría** de las contradicciones apuntaría en dirección permisiva. **Solo 1 de 3 (33 %) lo hace.** Las otras dos discrepan sobre **CUÁL** licencia permisiva, no sobre **CUÁNTA** libertad se concede. ⇒ 📌 **`65-L2`: la contradicción de canal típica es un error de IDENTIDAD, no de CONCESIÓN — y sigue importando, porque BSD-3-Clause lleva cláusula de no-respaldo y Apache-2.0 obliga a `NOTICE`, deberes que no se cumplen si el integrador cree que tiene un MIT.**

### El hallazgo que no estaba en el sobre: `BUSL-1.1` detrás de un `MIT`

**La pata de candidatos nuevos trajo 5 repositorios vivos, y uno rompe la escala.**

| agente | repo | licencia POR BYTES del clon | *commit* | ★ | qué hace | veredicto |
|---|---|---|---|---|---|---|
| openemis-mcp | [`tixuz/openemis-mcp`](https://github.com/tixuz/openemis-mcp) | 🔴🔴 **`BUSL-1.1` — `LICENSE.md` 647 B, `sha256₁₂ 4dead97d8aaf`. NO ES CÓDIGO ABIERTO.** `package.json` dice **`MIT`** | 2026-06-16 | n/d (`G1103-5`) | MCP sobre **OpenEMIS**, el SIS escolar de UNESCO/KORDIT; 136 ficheros | ⛔ **PROHIBIDO PARA ENCARGO. Ver abajo** |
| EduBase MCP | [`EduBase/MCP`](https://github.com/EduBase/MCP) | **MIT** — 1.064 B, `sha256₁₂ f5bcc2420b01`, **norma `89b846adb1df`** | **2026-12-19** (ayer) | n/d | MCP del fabricante EduBase: cuestionarios, cursos, usuarios; 76 ficheros | 🟢 **REUTILIZABLE**, y es de FABRICANTE |
| openedx-mcp | [`blend-ed/openedx-mcp`](https://github.com/blend-ed/openedx-mcp) | **AGPL-3.0** — 34.524 B, `sha256₁₂ 8d56b405468a` | 2026-10-22 | n/d | MCP de administración y autoría para Open edX (versión Ulmo); 64 ficheros | ⚠️ **AGPL: `sidecar`, nunca `fork` embebido** |
| arxiv-mcp-server | [`blazickjp/arxiv-mcp-server`](https://github.com/blazickjp/arxiv-mcp-server) | **Apache-2.0** — 11.344 B, **norma `6e31c1c038c4` = CANÓNICA** | 2026-12-11 | n/d | Búsqueda y lectura de artículos de arXiv; 115 ficheros | 🟢 **REUTILIZABLE** (adyacente: investigación, no aula) |
| edu_data_mcp_server | [`ckz/edu_data_mcp_server`](https://github.com/ckz/edu_data_mcp_server) | **MIT** — 1.060 B, **norma `89b846adb1df`** | 🔴 **2025-03-22 (21 meses)** | n/d | API de datos educativos del Urban Institute; **8 ficheros** | ⚠️ **VIVO PERO PARADO**, y `package.json` **no lleva campo `license`** |

🥇🥇🥇 **`tixuz/openemis-mcp` ES EL PEOR CASO QUE ESTA KB HA MEDIDO, Y ES PEOR QUE `64-L1` POR TRES RAZONES SIMULTÁNEAS.** Su `LICENSE.md` es una **Business Source License 1.1**: *«You may use the Licensed Work for **non-production evaluation and internal testing only**»*, *«you may not offer the Licensed Work as a commercial hosted service or embed it in a commercial product without a separate commercial licence»*, `Change Date: 2029-01-01`, `Change License: MIT`. Y su `package.json` declara **`MIT`**.

1. 🔴 **No es copyleft mal elegido: NO ES CÓDIGO ABIERTO EN ABSOLUTO.** `64-L1` encontró `ISC` frente a `CC BY-SA` —dos concesiones reales en conflicto—. Aquí el canal automático concede **todo** y el fichero concede **nada** para uso comercial.
2. 🔴 **Prohíbe EXACTAMENTE lo que un estudio hace.** Embeber en un producto comercial de cliente y ofrecerlo como servicio alojado son las dos cosas vetadas por nombre. **Un escáner SCA lee `package.json`, ve `MIT` y da luz verde.**
3. 🔴 **El `Licensed Work` se llama `openemis-mcp-pro`, que NO es el nombre del repositorio** — hay un producto comercial detrás del mismo árbol.

⛔ **Para un encargo: este repositorio NO se integra, NO se forkea y NO se cita como opción abierta antes del 2029-01-01.** 🔵 **Lo que SÍ vale: leerlo para entender la superficie de OpenEMIS, que es lo que una licencia de fuente disponible permite.**

🥇 **Y el modo en que apareció es la lección de instrumento:** mi identificador devolvió **`UNKNOWN`**, no `BUSL-1.1`, porque la BSL no estaba en su tabla. ⇒ 📌 **`65-L3`: `UNKNOWN` de un identificador de texto significa «ÁBRELO A MANO», nunca «no hay licencia» — y en este pase ese `UNKNOWN` era la licencia más consecuente de los 25 repositorios.** 🔵 **Esto EXTIENDE el `62-L4` de `technology` (`NOASSERTION` apuntaba a los dos extremos) a una conclusión más fuerte: el valor nulo de un clasificador de licencias es el que MÁS hay que abrir, no el que menos.** 🟢 **`BUSL-1.1` queda añadida a `gate.py` con rango 0 y bandera `not_open_source` separada del rango, y con 5 asertos que impiden perder la detección.**

🟢 **`65-P13` ACERTADA en las dos mitades: entra ≥ 1 agente nuevo y NINGUNO de los cinco es un tutor** — son cuatro servidores de acceso a dato (SIS, plataforma, estadística, artículos) y un MCP de fabricante. **`61-L8` sigue viva: la capa agéntica de `education` es de DATO.**

⚠️ **`G1103-5`: ninguna columna `★` lleva número.** El ámbito GitHub de esta sesión son dos repositorios más los adjuntados, así que **no hay recuento de estrellas obtenible y NO se estima** (hereda `G1102-7`). 🟢 **`65-P12` ACERTADA, y es un acierto barato: era una restricción conocida del entorno.**

## Pase 66 (`p1104`, 2026-12-20) — Las estrellas vuelven a ser medibles, y el censo de `AILit` son cuatro currículos y cero herramientas

**Lo que este pase añade a esta tabla no es un agente nuevo: es la COLUMNA `★` de vuelta.** `G1103-5` daba el recuento de estrellas por inobtenible y `p1104` lo predijo otra vez (`66-P10`). **Falso: `gh api search/repositories` con calificadores `repo:` lo devuelve, junto con `license.spdx_id` y `pushed_at`.** La predicción queda **FALLADA y es el fallo más útil del pase.**

### Anclas re-medidas el 2026-12-20 (`66-P10` fallada — estas cifras SÍ son medidas, no estimadas)

| agente | repo | licencia (canal API) | ★ 2026-12-20 | ★ anterior (pase) | empujado |
|---|---|---|---|---|---|
| **DeepTutor** | https://github.com/HKUDS/DeepTutor | `Apache-2.0` | **68.389** | 61.917 (`p940`) · **+10,5 %** | 2026-12-20 |
| **OpenMAIC** | https://github.com/THU-MAIC/OpenMAIC | `MIT` | **48.126** | 44.289 (`p940`) | 2026-12-20 |
| **Open edX** | https://github.com/openedx/openedx-platform | `AGPL-3.0` | **8.273** | 8.249 (`p940`) | 2026-12-20 |
| **PageLM** | https://github.com/CaviraOSS/PageLM | `NOASSERTION` (bytes: PageLM Community License, no comercial) | **2.090** | 2.071 (`p940`) | 2026-12-20 |
| **whiteboard-ai-tutor** | https://github.com/molly554/whiteboard-ai-tutor | `MIT` | **639** | 556 (`p940`) · **+14,9 %** | 2026-12-18 |
| **BloomTutor** | https://github.com/Li-Evan/BloomTutor | `MIT` | **383** | 329 (`p940`) | 2026-12-02 |
| **OATutor** | https://github.com/CAHLR/OATutor | `MIT` | **293** | 286 (`p940`) | 2026-12-20 |
| **openemis-mcp** | https://github.com/tixuz/openemis-mcp | `NOASSERTION` (bytes: **BUSL-1.1**, `p1103`) | **4** | 1 (`p940`, vía tercero) | 2026-06-16 |

🟢 **La columna de licencia AGUANTA en las ocho, y `molly554/whiteboard-ai-tutor` sostiene `T77`/`T79` por cuarta medición consecutiva.** 🔴 **`CaviraOSS/PageLM` y `tixuz/openemis-mcp` siguen siendo el recordatorio de `65-L3`: el canal automático dice `NOASSERTION` y los bytes dicen «no comercial» y «BUSL-1.1». Las estrellas vuelven; el `spdx_id` sigue sin servir para decidir.**

### `AILit` — la nominación `#3`, y la capa de conformidad NO existe

**El marco `AILit` (`Empowering Learners for the Age of AI`, OCDE + Comisión Europea, presentado el 18 de junio de 2026) tiene 4 dimensiones y 19 competencias, y su adopción queda EXPRESAMENTE en manos de cada Estado miembro: no hay obligado.** El sobre declaró el umbral antes de medir: **≤ 2 artefactos de software que lo citen y sean buscables en GitHub, perdiendo con ≥ 3.**

| repo | licencia (bytes) | ficheros | ficheros de CÓDIGO | ¿cita `AILit`/OCDE? | qué es en realidad |
|---|---|---|---|---|---|
| https://github.com/iwyusdaz/ai-literacy-program | **CC-BY-4.0** · `18.657 B` · `9ba9550ad484` | 70 | **2** (`docs/.../script.js`, `quiz.js`) | 🟢 sí — 35 × `AILit`, 14 × `OECD`, 3 × «19 competences» | **currículo** con dos *widgets* de navegador; `package.json` **sin campo `license`** |
| https://github.com/barbaraannazielonka-commits/ailiteracyframework | **Apache-2.0** · `11.357 B` · `c71d239df917` | 5 | **0** | 🟢 sí — 5 × `AILit`, 5 × `OECD` | documento. 🔴 **Licencia DE SOFTWARE sobre un repositorio con CERO código** |
| https://github.com/apisit-man/ailiteracy | 🔴 **ninguna** | 2 | **0** | 🟢 sí — 2 × `AILit`, 2 × `OECD` | esbozo de dos ficheros |
| https://github.com/jeanniejoshi/ailiteracy-governance-playbook | **CC0-1.0** · `7.048 B` · `a2010f343487` | 3 | **0** | 🔴 **NO** — sólo su propio *slug* | *playbook*; **falso positivo del *token***, no es un artefacto de `AILit` |

🟢 **`66-P8` ACERTADA Y EN DOS CANALES (el sobre exigía dos para no publicar un cero de instrumento):** la búsqueda web dice *«None of the results mention a GitHub repository or implementation tool»* y `search/repositories` devuelve **4** candidatos, de los cuales **3 citan el marco** y **0 son herramientas**. **Artefactos de software que lo citen: `1` si se cuentan dos `.js` incrustados en `docs/`, `0` si se pide una herramienta.** Ambas lecturas caen bajo el umbral.

⇒ 🥇🥇🥇 **`66-L4`: `62-L1` de `technology` se EXTIENDE a una segunda industria y a un método mucho más blando. `AILit` tiene contenido pedagógico abundante (19 competencias, escenarios de aula, expectativas de aprendizaje) y CERO criterios de conformidad exigibles; seis meses después de publicarse, la capa de herramientas es inexistente y lo que existe son CURRÍCULOS.** 📌 **Y el matiz que `technology` no pudo ver: cuando un método sin obligado sí genera artefactos, los genera en la forma de su propio contenido —material de enseñanza bajo licencia de CONTENIDO—, no en la de un validador. `62-L1` predecía la ausencia de la capa de conformidad; `66-L4` dice además qué aparece EN SU LUGAR.**

🔴 **Y la propia muestra reproduce el defecto que esta KB audita en sí misma:** `barbaraannazielonka-commits/ailiteracyframework` pone **Apache-2.0 sobre cero código** y `iwyusdaz/ai-literacy-program` pone **CC-BY-4.0 sobre un repositorio con `package.json`**. **Las dos direcciones del desajuste licencia/contenido, en cuatro repositorios.**

## Pase 67 (`p1105`, 2026-12-20) — Cero agentes nuevos por cuadragésima novena vez, y el único veredicto malo de 1.673 tenía la causa escrita DENTRO de la propia licencia

**Lo que entra de agentes en este pase: NADA, y se dice antes que nada.** Las cuatro patas de prosa en
inglés del disparo devolvieron **cero** repositorios de `education` no retenidos ya: `HKUDS/DeepTutor`,
`THU-MAIC/OpenMAIC`, `patchy631/ai-engineering-hub` y `TapXWorld/ChinaTextbook` están **los cuatro**
censados en este árbol desde pases anteriores (comprobado con `grep -rl` sobre `agents/`, `repos/`,
`verticals/` e `intel/`). ⇒ **`67-P8` ACIERTA y es el 49.º pase consecutivo.** 🔵 **`THU-MAIC/OpenMAIC`
salió en la búsqueda que precedió al sello del sobre y por eso NO puntúa en ningún sentido** — queda
como pista declarada, no como hallazgo.

🥇🥇🥇 **EL HALLAZGO DEL PASE SOBRE EL CENSO AGÉNTICO: LOS «DESACUERDOS» DE LICENCIA ERAN ANOTACIONES
DE CANAL, Y 14 DE 18 SE DISUELVEN SIN TOCAR UN SOLO BYTE.** `p1104` dejó 18 desacuerdos supervivientes
comparando `(slug, token)`. Este pase reescribió la unidad a **`(slug, canal, veredicto)`** y los pasó
otra vez. La premisa de la obligación 84 se pagó **antes** de gastar: **756 filas** de esta KB anotan
canal explícito (`API` 211 · `LICENSE` 469 · `COPYING` 34 · `package.json` 12 · README 98 · insignia 7
· *badge* 24), **muy por encima del umbral de 30** ⇒ **`67-P1` ACIERTA y la nominación `#1` ERA
PAGADERA.**

| desacuerdo de `p1104` | canal A | canal B | ¿se disuelve? |
|---|---|---|---|
| `frappe/education` | **BYTES** `GPL-3.0` (`license.txt` 19 B) | **API** `NOASSERTION` | 🟢 sí — las dos ciertas |
| `OpenOLAT/OpenOLAT` | **BYTES** `Apache-2.0` | **API** `NOASSERTION` | 🟢 sí |
| `openeducat/openeducat_erp` | **BYTES** `LGPL-3.0` | **API** `NOASSERTION` | 🟢 sí |
| `Naereen/ParcourSup.py` | **BYTES** `MIT` | **API** `NOASSERTION` | 🟢 sí |
| `apereo/java-cas-client` | **BYTES** `Apache-2.0` | **API** `NOASSERTION` | 🟢 sí |
| `xFufly/fossnote` | **BYTES** `AGPL-3.0` | **API** `NOASSERTION` | 🟢 sí |
| `GarethManning/education-agent-skills` | **BYTES** `CC-BY-SA-4.0` | **API** `NOASSERTION` | 🟢 sí |
| `bncc-dev/bncc-pacotes` | **BYTES** `MIT` | **API** `NOASSERTION` | 🟢 sí |
| `learning-commons-org/knowledge-graph` | **BYTES** `MIT` | **API** `NOASSERTION` | 🟢 sí |
| `ahmetaa/zemberek-nlp` · `langfuse/langfuse` · `JoyTim-777/claude-education-skills` · `bncc-dev/bncc-benchmark` · `bncc-dev/bncc-dados` | — | — | 🟢 sí (5 más) |
| `openfoodfacts/openfoodfacts-server` | **BYTES** `AGPL-3.0` (*server*) | **BYTES** `Apache-2.0` (*app*) | 🔴 **no** |
| `pascalhubacher/ilias-mcp` | **BYTES** `GPL-3.0` | **sin canal** `AGPL-3.0` | 🔴 **no** |
| `tixuz/openemis-mcp` | **BYTES** `BUSL-1.1` | **MANIFIESTO** `MIT` | 🔴 **no** |
| `ufal/udpipe` | **BYTES** `MPL-2.0` | **sin canal** `GPL-3.0` | 🔴 **no** |

**Recuento: 14 se disuelven · 4 sobreviven** ⇒ 📌 **`67-P2` ACIERTA** (predijo entre 6 y 16; pierde con
≤ 5 o con 17-18). **Instrumento: `compose/code/p1105-channel-comparator/`, `gate.py` + `test_gate.py`,
ESCRITO Y EJECUTADO — 28 asertos, 28 verdes, 0 rojos, de los cuales 14 son CONTROLES NEGATIVOS.**
🔴 **El control negativo que de verdad importa es `C3`: dos filas que dicen `LICENSE` y discrepan NO
deben disolverse. Si ese aserto se pusiera verde, el comparador estaría disolviéndolo todo y el 14
no valdría nada.**

### 🥇🥇 Y de los 4 supervivientes, 3 son defectos de INSTRUMENTO y sólo 1 era del mundo

| superviviente | qué es de verdad | de quién es el defecto |
|---|---|---|
| `openfoodfacts/openfoodfacts-server` | **DOS ARTEFACTOS bajo un *slug***: *server* `AGPL-3.0` (34.523 B) y *app* `Apache-2.0` (11.357 B), **ambos verificados por bytes y ambos ciertos** | 🔴 **MÍO** — el eje «canal» no basta: hace falta `(slug, ARTEFACTO, canal, veredicto)` |
| `ufal/udpipe` | La fila de `verticals/solutions.md:948` dice **«Moodle o ILIAS (GPL-3.0)»**: el `GPL-3.0` **no es de `udpipe`**, es de Moodle/ILIAS en la MISMA fila | 🔴 **de `p1104`** — y lo agrava que `ufal/udpipe` **ya estaba en su propia lista `multi`** de 31 filas multi-*slug* y aun así puntuó como desacuerdo |
| `tixuz/openemis-mcp` | La celda **afirma `BUSL-1.1`** y *informa* que `package.json` dice `MIT`. **La KB publica lo restrictivo y documenta lo permisivo como la trampa** | 🔴 **MÍO** — mi detector no distingue «la KB AFIRMA X» de «la KB INFORMA que el canal C dice X» |
| `pascalhubacher/ilias-mcp` | **El único error real**, y `p1104` lo halló | 🟢 **del mundo, y YA REPARADO EN ESTE PASE** |

⇒ 📌 **Conflictos reales supervivientes tras adjudicación a mano: `1` de `18`.** Y 🟢 **`67-P3`
ACIERTA: CERO celdas publican una licencia MÁS PERMISIVA que la que concede el canal autoritativo.**
🔴 **El detector marcó `tixuz/openemis-mcp` como «peligro» y era FALSO POSITIVO — la dirección del
fallo vuelve a ser CONSERVADORA, que es la buena.**

### 🔴 El único veredicto malo de 1.673 tenía la causa escrita DENTRO de la propia licencia

`p1104` midió que `pascalhubacher/ilias-mcp` se publicaba como `AGPL-3.0` donde los bytes dicen
`GPL-3.0`, **y dejó la fila sin tocar**. Este pase la ha reparado en `repos/foundations.md:3836` y
**ha vuelto a verificar el fichero por bytes antes de hacerlo**: `LICENSE` **35.149 B** ·
`sha256₁₂ 3972dc9744f6` — **reproduce EXACTO el *fixture* de `p1104`** — y su línea de título es
`GNU GENERAL PUBLIC LICENSE`, **sin `AFFERO`**.

🥇 **Pero la palabra `Affero` SÍ aparece tres veces en el fichero, y las tres están en el `§13` del
propio texto de GPL-3.0:**

| línea | texto |
|---|---|
| `552` | `13. Use with the GNU Affero General Public License.` |
| `556` | `under version 3 of the GNU Affero General Public License into a single` |
| `559` | `but the special requirements of the GNU Affero General Public License,` |

⇒ 📌 **`67-L1`: el único error en 1.673 veredictos no fue descuido — fue que GPL-3.0 NOMBRA A AGPL
TRES VECES EN SU PROPIO CUERPO, así que cualquier detector de subcadena sobre el texto de la licencia
devuelve `AGPL-3.0` para un fichero `GPL-3.0`.** **Es reproducible, es de todas las industrias de la
flota, y la defensa es barata: leer la LÍNEA DE TÍTULO, no el cuerpo.**

⚠️ **Las filas `repos/foundations.md:4513` y `:4521` siguen diciendo `AGPL-3.0` Y DEBEN SEGUIR
DICIÉNDOLO: son el REGISTRO DE AUDITORÍA de `p1104`, que describe el defecto y cita `:3836` como su
sitio. Reparar el registro sería borrar la prueba.**

## Pase 68 (`p1106`, 2026-12-20) — 🥇🥇🥇 El agente de PrairieLearn es la pieza PROPIETARIA, y la «discrepancia» de licencia que esta KB arrastraba eran DOS VERDADES sobre DOS artefactos

**Quincuagésimo pase consecutivo con `0` agentes educativos NUEVOS, y esta vez el cero NO es el
hallazgo: el hallazgo es que uno de los que YA estaban catalogados no se puede usar.** `68-P5`
acertó (ver sobre). Las búsquedas globales devolvieron plataformas, currículos y marcos de política;
los únicos nombres agénticos que salieron (`DeepTutor`, `education-agent-skills`,
`open-tutor-ai-ce`, `llamatutor`) **ya estaban los cuatro en este fichero** (`33` · `14` · `6` · `8`
apariciones medidas con `grep -ic`).

### Lo que se midió sobre el eje ARTEFACTO (nominación `#1` de `p1105`, PAGADA)

**`PrairieLearn/PrairieLearn` no tiene UNA licencia: tiene TRES, y la tercera no estaba en esta KB.**
El `LICENSE` de la raíz (`37.237 B` / `548cbfae567a`, leído por bytes hoy) reparte concesión **POR
DIRECTORIO**:

| artefacto dentro del *slug* | concesión | fichero / prueba |
|---|---|---|
| Community Edition (todo fuera de `ee/` y `course-agent/`) | **AGPL-3.0** | `LICENSE` raíz, línea 14 |
| JavaScript de cliente (servido, compilado o combinado) | **AGPL-3.0** | `LICENSE` raíz, línea 11 |
| `apps/prairielearn/src/ee/` | 🔴 **EE propietaria, por suscripción** | `ee/LICENSE`, `2.538 B` |
| `apps/course-agent/` | 🔴 **EE propietaria, por suscripción** | `course-agent/LICENSE`, **byte-idéntico al anterior (`cmp` verde)** |

🔴 **Y el directorio propietario es justamente el AGENTE.** La concesión EE dice literalmente
*«may only be used in production, if you … have agreed to … a valid PrairieLearn Enterprise Edition
subscription»* y *«it is forbidden to copy, merge, publish, distribute, sublicense, and/or sell the
Software»*. ⇒ **Para AI Studios: la plataforma de evaluación se puede tomar y el `course-agent` NO.
Decir «PrairieLearn es AGPL-3.0» es cierto de la CE y FALSO del agente.**

📌 **`68-L1` — UNA FILA `(slug, licencia)` NO PUEDE SER VERDADERA NI FALSA CUANDO EL *SLUG* REPARTE
CONCESIÓN POR DIRECTORIO.** Las dos filas que esta KB tenía para `PrairieLearn` (`AGPL-3.0` y `MIT`)
**no se contradicen: las dos son ciertas de artefactos distintos, y las dos juntas siguen siendo
INCOMPLETAS porque ninguna recoge la EE.** El comparador de `p1105` disolvía desacuerdos por CANAL;
este eje disuelve otros por ARTEFACTO, **y además destapa concesiones que ningún canal reportó.**

### El censo del eje, con su propia tasa de contaminación declarada

De los **28** *slugs* verificados por bytes en este pase, **3** reparten concesión por
directorio/artefacto: `PrairieLearn/PrairieLearn`, `FlowiseAI/Flowise` (`enterprise/` comercial, el
resto Apache-2.0) y `chatwoot/chatwoot`. **`3` de `28` = `10,7 %`.**

🔴 **`68-P1` SE PIERDE ENTERA Y SE DICE AQUÍ, NO EN UNA NOTA AL PIE.** Predije población
`[12, 40]` y salieron **68**; predije `≤ 6` supervivientes tras normalizar canal y salieron **33**;
predije que el eje ARTEFACTO explicaría **exactamente 1** y declaré que perdía con `≥ 3` — **son 3**.
🟢 **La nominación queda PAGADA de todos modos, y por el camino que NO dependía de la lectura que
falló: el censo de *slugs* repetidos.**

### Tabla de agentes y piezas verificadas HOY por bytes (licencia leída del FICHERO, no del metadato)

| pieza | repo | licencia (del fichero) | bytes / `sha256[0:12]` | para qué sirve |
|---|---|---|---|---|
| **DeepTutor** | https://github.com/HKUDS/DeepTutor | `Apache-2.0` | `11.408` / `cd2f54e1e506` | tutoría personalizada; ya catalogado, licencia RE-VERIFICADA hoy |
| **open-tutor-ai-ce** | https://github.com/open-tutorai/open-tutor-ai-ce | `BSD-3-Clause` | `1.531` / `57c341d09920` | tutor desplegable; permisiva CONFIRMADA |
| **education-agent-skills** | https://github.com/GarethManning/education-agent-skills | `CC-BY-*` | `1.230` / `f952182df4eb` | 🔴 licencia de CONTENIDO, no de código: no habilita reutilizar software |
| **llamatutor** | https://github.com/Nutlope/llamatutor | 🔴 **ninguna** | — | **21 sondas de nombre de fichero, 0 `200`: ausencia PROBADA, no supuesta** |
| **PrairieLearn (CE)** | https://github.com/PrairieLearn/PrairieLearn | `AGPL-3.0` | `37.237` / `548cbfae567a` | evaluación automática; **el `course-agent` queda FUERA, ver arriba** |
| **OpenHands** | https://github.com/All-Hands-AI/OpenHands | `MIT` | `1.096` / `e1d1fa9f3a8d` | agente generalista, base para tutor de programación |

**Los `6` *slugs* de esta tabla dan `LIVE` por `git ls-remote`; el control inventado
`gmilano/repo-inventado-control-68` da `DEAD`.** ⚠️ **`curl -sI` NO se usó como prueba y la razón
está en `repos/trending.md` de este pase: en este entorno devuelve `403` para los `28`, vivos y
muertos por igual.**

## Pase 69 (`p1107`, 2026-12-20) — 🥇🥇🥇 Quincuagésimo primer pase sin agentes nuevos, y el censo agéntico se re-verifica con un instrumento que `p1106` había dado por muerto entero

🟢 **`69-P5` ACERTADA, y esta vez el cero se midió ANTES de escribirlo.** Las búsquedas globales de
este pase devolvieron **cinco** nombres agénticos —`DeepTutor`, `education-agent-skills`,
`llamatutor`, `open-tutor-ai-ce` y `moodle-ai-skill-navigator`— y **los cinco ya estaban en este
fichero**, medido con `grep -ic`: **`50` · `18` · `7` · `5` · `4`** apariciones respectivamente.
⚠️ **El que más podría parecer nuevo, `Berserk-hub/moodle-ai-skill-navigator`, lleva `4` apariciones
aquí y `93` en la KB entera: no es un hallazgo, es un recordatorio de que este estante ya lo tenía.**

🔴 **Lo que sigue sin existir es la capa, no la pieza.** Cincuenta y un pases consecutivos sin un
agente educativo nuevo no es un fallo del censo: es la medida. Lo que las búsquedas devuelven en esta
industria son **cursos, currículos y colecciones de *prompts***, no agentes desplegables.

### La tabla, re-verificada HOY por bytes con `raw.githubusercontent.com`

🔵 **Cambio de instrumento, y es el hallazgo lateral del pase.** `p1106` escribió que `curl -sI` es
«un instrumento muerto en este entorno» tras recibir `403` para los 28 *slugs* que probó.
🟢 **Lo que estaba muerto era UN HOST, no la herramienta.** Medido en este pase:

| canal | repositorio que existe | control inventado | ¿discrimina? |
|---|---|---|---|
| HTML de `github.com` | `403` | `403` | 🔴 **no** |
| `raw.githubusercontent.com` | **`200`** | **`404`** (`gmilano/repo-inventado-control-69`) | 🟢 **sí** |

⚠️ **Y la mina que trae consigo: el cuerpo de rechazo de `raw` mide `14 B` y es *truthy*.** Quien
decida por el cuerpo y no por el código HTTP informará presencia donde hay ausencia — es la misma
clase que `technology` midió con `gh api` y que aquí reaparece en otro instrumento.

| pieza | repo | licencia (del fichero) | estado en este pase | para qué sirve |
|---|---|---|---|---|
| **DeepTutor** | https://github.com/HKUDS/DeepTutor | `Apache-2.0` | 🟢 `LIVE`, fichero servido `200` | tutoría personalizada; ya catalogado |
| **open-tutor-ai-ce** | https://github.com/open-tutorai/open-tutor-ai-ce | `BSD-3-Clause` | 🟢 `LIVE` | tutor desplegable; permisiva |
| **education-agent-skills** | https://github.com/GarethManning/education-agent-skills | `CC-BY-*` | 🟢 `LIVE` | 🔴 licencia de CONTENIDO: no habilita reutilizar software |
| **llamatutor** | https://github.com/Nutlope/llamatutor | 🔴 **ninguna** | 🔴 **8 sondas de nombre de fichero, 0 `200`** — ausencia REPRODUCIDA con instrumento más barato que las 21 sondas de `p1106` | tutor sobre Llama; **no tomable** |
| **PrairieLearn (CE)** | https://github.com/PrairieLearn/PrairieLearn | `AGPL-3.0` | 🟢 `LIVE`; **único del censo con reparto por directorio** | evaluación automática; el `course-agent` sigue FUERA |
| **OpenHands** | https://github.com/All-Hands-AI/OpenHands | `MIT` | 🟢 `LIVE` | agente generalista, base para tutor de programación |
| **moodle-ai-skill-navigator** | https://github.com/Berserk-hub150/moodle-ai-skill-navigator | 🔴 `GPL-3.0` (`35.153 B` / `ebdc0e5b7005`, `grant_id b419706f2d6b`) | 🟢 `LIVE` **con el dueño CORRECTO** | *plugin* de Moodle; **ya catalogado y NO permisivo** — ver la corrección de abajo |

🔴 **Dos *slugs* agénticos del estante NO tienen fichero de licencia, y el censo de este pase lo
reproduce con 8 sondas por *slug*:** `NicolasViruel/moodle-utn-mcp` y `pius-code/sakai-mcp`.
**Con `Nutlope/llamatutor`, son TRES piezas agénticas sin certeza jurídica ninguna.**

### 🔴 Corrección hecha DENTRO del pase: escribí un *slug* que NO EXISTE, y lo cazó mi propia auditoría de vivacidad ANTES del *commit*

**Lo que pasó, sin suavizarlo.** La búsqueda `github trending education AI 2026` devolvió el *plugin*
de Moodle bajo el dueño **`Berserk-hub`**. Lo escribí en la tabla de arriba con un **🟢 `LIVE`** que
**nunca medí**: lo di por vivo porque el nombre tenía `4` apariciones en este fichero.
🔴 **`git ls-remote` dice `DEAD`, `raw` dice `404`, y las tres variantes de caja también.**

🥇 **Y el agravante es que esta KB YA LO SABÍA.** `agents/top.md` tiene escrito, de un pase anterior:
*«el candidato que la pata de GitHub trending trajo NO EXISTE. Un agregador (Trendshift) describe
`Berserk-hub/moodle-ai-skill-navigator`…»*. **El dueño real lleva un sufijo numérico:
`Berserk-hub150`.** ⇒ **Reproduje el error del agregador que esta base ya había diagnosticado, y mi
`grep` por NOMBRE me dio la confianza para hacerlo.**

⇒ 📌 **`69-L7` — `grep -ic` DE UN NOMBRE DICE QUE LA PIEZA ESTÁ CATALOGADA; NO DICE QUE EL *SLUG* SEA
EL CORRECTO.** Las `4` apariciones que conté estaban **bajo otro dueño**, y una de ellas era
precisamente el acta de que ese dueño no existe. **El instrumento de `69-P5` (contar nombres)
responde a «¿es nuevo?» y NO responde a «¿la dirección es buena?» — son dos preguntas y hacían falta
dos instrumentos.** 🔵 **Regla operativa: todo *slug* que se escribe se resuelve, aunque el nombre ya
estuviera en el fichero. Un nombre conocido es justo el caso en el que uno se salta la comprobación.**

🟢 **El *slug* correcto, verificado HOY en dos canales y por bytes:**
`Berserk-hub150/moodle-ai-skill-navigator` → `LIVE` por `ls-remote`, `200` por `raw`, licencia
**`GPL-3.0`** de **`35.153 B` / `ebdc0e5b7005`** — **byte a byte lo que esta KB ya publicaba**, con
clase de concesión versionada **`b419706f2d6b`**.
🔴 **Y la consecuencia comercial que la fila mala escondía: es GPL-3.0, no permisiva.** Un estudio que
la hubiera tomado de mi tabla original —sin columna de licencia— habría construido sobre copyleft
creyendo que no había dato. **La celda vacía era peor que un dato malo: no invitaba a preguntar.**

⚠️ **`69-P5` NO cambia de veredicto: la pieza seguía catalogada y sigue sin haber agentes nuevos
(51.º pase). Lo que cambia es la confianza en su instrumento, y eso se dice aquí y no en el marcador.**

## Pase 70 (`p1108`, 2026-12-20) — 🥇🥇🥇 Quincuagésimo segundo pase sin agentes nuevos, y esta vez el cero se midió con el canal que SÍ discrimina

🔴 **Las cuatro patas obligadas en prosa inglesa devolvieron CUATRO candidatos, y los cuatro ya
estaban en esta KB.** Medido por recuento de menciones antes de gastar una sola petición:

| candidato que devolvió la búsqueda | ★ medidas hoy | licencia (API) | ¿nuevo? |
|---|---|---|---|
| [`THU-MAIC/OpenMAIC`](https://github.com/THU-MAIC/OpenMAIC) | **48.161** | `MIT` | ❌ **ya en esta tabla desde `p901`** |
| [`HKUDS/DeepTutor`](https://github.com/HKUDS/DeepTutor) | **68.407** | `Apache-2.0` | ❌ 1.406 menciones en la KB |
| [`GarethManning/education-agent-skills`](https://github.com/GarethManning/education-agent-skills) | **1.170** | `NOASSERTION` | ❌ 221 menciones |
| [`SirhanMacx/Claw-ED`](https://github.com/SirhanMacx/Claw-ED) | **76** | `MIT` | ❌ 155 menciones |

🟢 **`70-P8` ACERTADA**, y con el falsador que se selló: *«un solo agente con ancla ≥ 1.000 ★ y
licencia permisiva que esta KB no tenga»*. **Cero.** ⇒ **quincuagésimo segundo pase consecutivo.**

🔵 **Pero el cero de este pase vale más que los 51 anteriores, por el instrumento.** 🔴 **`gh api
repos/{owner}/{repo}` devolvió RECHAZO DE ÁMBITO para las 18 anclas** — un pase que midiera por ahí
publicaría 18 ancas muertas, que es el mismo modo de fallo PERMISIVO que `p1107` documentó en su
titular 4. 🟢 **`gh api -X GET search/repositories` las devuelve enteras.** ⇒ **mina `#343`: el
ámbito de la sesión restringe el *endpoint* de repositorio y NO el de búsqueda.**

### 🔴 La excepción, y es reincidente

**`openedx/edx-platform` no vuelve por NINGUNO de los dos canales** — ni por `repos/{slug}` (ámbito)
ni por `search/repositories` (ausencia). **Es la ausencia falsa intermitente que esta KB documenta
desde `p901` sobre el ancla `AGPL` de toda la capa LMS, vista ahora por TERCERA vez.**
🟢 **Su concesión sí se leyó por bytes este pase** (`35.136` / `grant_id2 0649ae4c33c0`), que es la
razón por la que el canal de bytes es el que decide y la API sólo corrobora.

### 🥇 Lo que sí cambió en la tabla: nada de licencia, mucho de masa

**`amosblomqvist/learnharness` `11.505 → 18.629 ★`, `+61,9 %` en 29 días.** Es la mayor subida
medida sobre un ancla propia de esta KB, **y es `AGPL-3.0`**. ⇒ 📌 **El artefacto que más crece en
educación es el que un estudio NO puede empotrar sin liberar su propio código.** La consecuencia de
entrega no cambia y ahora tiene un tercer apoyo: **la capa de IA va FUERA del proceso, integrada por
frontera de servicio LTI/REST** — `compose/patterns.md` **`P497`** etapa 3.

### 🟢 Concesiones de esta tabla re-leídas por bytes y CLASIFICADAS, no sólo fijadas

Las filas de esta tabla que entraron en la cosecha de `p1108` quedan con clase de concesión además
de par crudo. **La clase es lo que decide si dos filas conceden lo mismo; el par crudo sólo decide
si son el mismo FICHERO.**

| repo | fichero | bytes | `sha256₁₂` crudo | `grant_id2` (clase) | concesión |
|---|---|---|---|---|---|
| [`All-Hands-AI/OpenHands`](https://github.com/All-Hands-AI/OpenHands) | `LICENSE` | `1.096` | — | **`fe2a9817987f`** | MIT ✅ |
| [`HKUDS/DeepTutor`](https://github.com/HKUDS/DeepTutor) | `LICENSE` | `11.408` | — | `5f729d21a8d9` | Apache-2.0 ✅ |
| [`plastic-labs/tutor-gpt`](https://github.com/plastic-labs/tutor-gpt) | `LICENSE` | `35.149` | — | **`59602efb3508`** | ⛔ GPL-3.0 |
| [`HugeCatLab/ChatTutor`](https://github.com/HugeCatLab/ChatTutor) | `LICENSE` | `34.522` | — | **`425193beb817`** | ⛔ AGPL-3.0 |
| [`CAHLR/OATutor`](https://github.com/CAHLR/OATutor) | — | — | — | — | MIT ✅ (API, sin re-lectura este pase) |
| [`ideas-edu/ideas`](https://github.com/ideas-edu/ideas) | `LICENSE.txt` | `11.558` | — | **`04679f751831`** | Apache-2.0 ✅ |

🔵 **`All-Hands-AI/OpenHands` es la fila que justifica el pase entero:** su `LICENSE` medía una clase
PROPIA bajo `p1075` y **es MIT corriente**. Lo único que lo separaba de los otros siete MIT eran
**el título (`The MIT License (MIT)`) y las comillas tipográficas de `“Software”`** — y sus dos
formas normalizadas **miden exactamente 1.020 caracteres**. ⇒ 📌 **Una longitud que coincide no
prueba identidad, y una huella sin normalizador declarado no prueba diferencia.**
🔵 **`ideas-edu/ideas` cae en la MISMA clase que otros diez Apache-2.0** cuyos bytes van de `11.308`
a `11.558` — **250 B de dispersión, una sola concesión.**

## Pase 71 (`p1109`, 2026-12-20) — 🥇🥇🥇 Quincuagésimo tercer pase sin agentes nuevos, y por primera vez el cero se acompaña del número que lo hace soportable

**`71-P7` acertada: no entra ningún agente educativo NUEVO de `≥1.000★` con licencia permisiva.**
🔵 **Pero el cero se publica con su matiz, porque sin él miente:** el agente permisivo grande de este
plano **ya está en esta estantería y está creciendo rápido**, así que el cero mide *«nada nuevo»*, no
*«nada»*.

### Re-medida del ancla agéntica, con fecha

| pase | fecha | `HKUDS/DeepTutor` ★ | delta |
|---|---|---|---|
| `p901` | 2026-11-18 | `60.405` | — |
| `p939` | 2026-11-21 | `61.917` | `+1.512` |
| **`p1109`** | **2026-12-20** | **`68.408`** | **`+6.491` (`+10,5 %` en 29 días)** |

**Concesión releída por bytes hoy:** `LICENSE`, `11.408 B`, **`sha256₁₂(raw) cd2f54e1e506`**,
**`gitblob_sha1₁₂(raw) ae1dbfc5e74c`**, `Apache-2.0`.
🟢 **El `sha256` reproduce EXACTO lo que `p1108` dejó escrito** — y eso importa más de lo normal en un
pase cuyo hallazgo central es que esta KB venía confundiendo dos funciones de hash en una columna.

### 🔴 La corrección de censo que este pase debe a su propia estantería

**Toda fila de `agents/top.md` que publique un digest sin decir su FUNCIÓN queda bajo sospecha de
`71-L2`, y la sospecha no es retórica: está medida.** Sobre `moodle/moodle`, **tres** de los cuatro
digests que esta KB publicaba como `sha256` del mismo fichero resultaron ser
`sha256(raw)`, **`sha1` del blob de `git`** y `sha256(sin salto final)` — **el mismo fichero, tres
operadores**. Ver `agents/trending.md` de este pase y la puerta
`compose/code/p1109-hashfn-vs-time/` (`11/11` asertos en verde).
📌 **OBLIGACIÓN 86, desde este pase: todo digest lleva función y ámbito, o no se publica.**
⚠️ **No se reescriben las filas antiguas en este pase: se DECLARA el defecto y se fija la obligación.
Reescribir 4.800 líneas de digests heredados sin re-medirlos uno a uno sería fabricar precisión.**

### El plano agéntico de `education`, sin cambios de forma

| pieza | repo | concesión | papel |
|---|---|---|---|
| [`HKUDS/DeepTutor`](https://github.com/HKUDS/DeepTutor) | `HKUDS/DeepTutor` | **Apache-2.0** ✅ | tutoría personalizada; **el único agente educativo grande y permisivo del censo** |
| [`EasyRoc/edu-rag`](https://github.com/EasyRoc/edu-rag) | `EasyRoc/edu-rag` | 🔴 **ninguna** (`11` nombres × su única rama `master` = `404`) | RAG docente K-12, `77★`, **vivo y hoy intocable** ⇒ `G1104-10` |

🔴 **`EasyRoc/edu-rag` es la pieza que un encargo de K-12 querría y no puede tomar.** Vivo por
`ls-remote`, `README.md` de `25.309 B` servido en `master`, **y cero ficheros de concesión.**
Se suma al inventario de `G1104-10`, que **sigue necesitando a una persona: pedir la licencia es un
acto hacia fuera y esta ejecución no tiene a nadie mirando en vivo.**

## Pase 72 (`p1110`, 2026-12-20) — 🥇🥇🥇 Quincuagésimo cuarto pase sin agentes nuevos, y el censo agéntico encuentra DOS `NOASSERTION` que apuntan a extremos OPUESTOS en la misma pasada

**`72-P7` acertada.** Ningún agente educativo NUEVO de `≥1.000★` con licencia permisiva. Lo que sí
trae este pase es un **instrumento que funciona** donde `p1109` lo había declarado muerto, y con él
un censo agéntico re-medido por bytes.

### 🥇🥇🥇 El canal que SÍ responde sobre repositorios fuera del ámbito de la sesión

🔴 **`gh api repos/{owner}/{repo}` devuelve un CUERPO DE RECHAZO con `exit 0`** — el mismo modo de
fallo *truthy* que `technology` 62 publicó como su titular 4, **reproducido aquí en `education`**:

```
$ gh api repos/HKUDS/DeepTutor
{"message":"GitHub access to this repository is not enabled for this session. ..."}   # exit 0
```

🟢 **El canal que discrimina es `search/repositories` con el calificador `repo:`**, y devuelve
metadatos completos, estrellas y `spdx_id` incluidos:

```bash
gh api -X GET search/repositories -f q="repo:$SLUG" -f per_page=1
```

⇒ 📌 **`72-L3`: la mina `#348` de `p1109` («`gh api search/repositories` devuelve `422` sobre
repositorios demostrablemente vivos») NO REPRODUCE en este pase.** Lo que sí reproduce es una
invisibilidad **POR REPOSITORIO**, no por canal: `parkerj/eduTrac-SIS` sigue devolviendo
`total_count` vacío mientras los otros diez del censo responden. **`72-P6` queda FALLADA, y el fallo
es una ganancia: esta KB recupera la medición de estrellas que llevaba dos pases sin poder publicar.**

### Censo agéntico re-medido — estrellas por el canal que responde, concesión por BYTES

| agente / pieza | ★ | `push` | `spdx_id` de la API | concesión LEÍDA del fichero (obligación 86) | veredicto |
|---|---|---|---|---|---|
| [`HKUDS/DeepTutor`](https://github.com/HKUDS/DeepTutor) | **`68.409`** | `2026-12-20` | `Apache-2.0` | `LICENSE` · `11.408 B` · `sha256₁₂ cd2f54e1e506` · **Apache-2.0** | 🟢 **el ancla agéntica permisiva, y sigue siendo la única grande** |
| [`GarethManning/education-agent-skills`](https://github.com/GarethManning/education-agent-skills) | **`1.170`** | `2026-12-05` | 🔴 `NOASSERTION` | `LICENSE` · `1.230 B` · `sha256₁₂ f952182df4eb` · **CC BY-SA 4.0** | 🔴 **NO es permisiva y NO es de software: licencia de CONTENIDO con *ShareAlike*** |
| [`Open-TutorAi/open-tutor-ai-CE`](https://github.com/Open-TutorAi/open-tutor-ai-CE) | `126` | `2026-06-26` | `BSD-3-Clause` | `LICENSE` · `1.531 B` · `sha256₁₂ 57c341d09920` · **BSD-3-Clause** | 🟡 **permisiva de verdad, pero `126★` y seis meses sin empujar** |
| [`anthropics/k12-teacher-skills`](https://github.com/anthropics/k12-teacher-skills) | *(sin dato por el canal)* | — | — | `LICENSE` · `11.357 B` · `sha256₁₂ 58d1e17ffe51` · **Apache-2.0** | 🟢 byte-idéntico al Apache-2.0 canónico de `seanmcww/uk-english-lesson-planning` |
| [`Nutlope/llamatutor`](https://github.com/Nutlope/llamatutor) | *(sin dato por el canal)* | — | — | 🔴 **SIN FICHERO DE CONCESIÓN en 13 nombres × rama `main`** | ⛔ **intocable hoy ⇒ se suma a `G1104-10`** |

🟢 **Control negativo `gmilano/repo-inventado-control-72`: `MUERTO/404`** por `git ls-remote`.

### 🥇🥇 `NOASSERTION` NO TIENE SIGNO, y este pase lo prueba con los DOS extremos a la vez

`technology` 62 cerró su `62-L4` diciendo que `NOASSERTION` no es señal de riesgo sino señal de
«ábrelo», tras encontrar detrás una concesión **CC0**, la más permisiva que existe. **Este pase
encuentra las dos direcciones en la MISMA pasada y sobre la MISMA industria:**

| pieza | `spdx_id` | lo que había dentro al abrirlo | dirección del error |
|---|---|---|---|
| [`OpenOLAT/OpenOLAT`](https://github.com/OpenOLAT/OpenOLAT) | `NOASSERTION` | **Apache-2.0** (`10.982 B`, `sha256₁₂ 6dbc5b605ed0`) | 🟢 **más permisiva de lo que la etiqueta sugiere** |
| [`GarethManning/education-agent-skills`](https://github.com/GarethManning/education-agent-skills) | `NOASSERTION` | **CC BY-SA 4.0** (`1.230 B`) | 🔴 **MÁS restrictiva, y además de otra FAMILIA (contenido, no software)** |

⇒ 📌 **`72-L4`, que refuerza `62-L4` y le añade el borde que le faltaba: `NOASSERTION` no es un
indicador con signo NI con familia.** Descartar por él habría tirado `OpenOLAT`, el único LMS
permisivo de ancla de esta estantería; **fiarse de él habría metido una licencia *ShareAlike* de
contenido en una entrega de software.** **El único instrumento válido sigue siendo abrir el fichero.**

### 🔴 El caso que un estudio debe mirar dos veces: `education-agent-skills`

Es la pieza de `1.170★` que los agregadores de tendencia listan como «colección de *skills* de IA
para docentes y constructores de EdTech», y **es exactamente el tipo de artefacto que un estudio
querría vendorizar.** **Su concesión es CC BY-SA 4.0:** obliga a licenciar la obra derivada bajo la
misma licencia. ⚠️ **Un *prompt pack* no es código, pero sí es obra, y el *ShareAlike* viaja con
él.** 🔵 **Uso seguro: consultarla y citarla. Uso que hay que negociar con el titular: integrarla en
un producto cerrado.** No se publica aquí como bloqueo, se publica como **condición que alguien tiene
que leer antes de prometer.**

## Pase 73 (`p1111`, 2026-12-20) — 🥇🥇🥇 Quincuagésimo quinto pase sin agentes nuevos, y el censo iberófono REFUTA la hipótesis que lo motivó: el punto ciego no es la LENGUA

**Operador declarado antes de medir:** `git ls-remote --symref <url> HEAD` para la rama REAL
(obligación de `P739`), después `curl` contra `raw.githubusercontent.com/<slug>/<rama>/<nombre>` sobre
`10` nombres de fichero, y el patrón multilingüe de `P746` sobre los primeros `200 B`. **Una petición
de rama y hasta diez de fichero por *slug*, CERO clones.** Censo completo en
`evidence/censo-iberofono.2026-12-20-p1111.tsv`.

### 🔴 `73-P4` CONFIRMADA — cero agentes de educación nuevos, por quincuagésimo quinto pase

Las cuatro patas en prosa inglesa obligatorias devolvieron **listículos generalistas** (`dev.to`,
`nocobase.com`, `aiagentsdirectory.com`, `flowith.io`, `libhunt.com`) y, para educación, re-nombraron
piezas **que esta KB ya retiene**. Comprobado EN CÓDIGO contra el propio árbol, no de memoria:

| pieza re-nombrada por la búsqueda | ficheros de esta KB que ya la mencionan | ¿nueva? |
|---|---|---|
| `HKUDS/DeepTutor` | ancla histórica de esta estantería | 🔴 no |
| `GarethManning/education-agent-skills` | censada en el pase 72 (CC BY-SA 4.0) | 🔴 no |
| `Nutlope/llamatutor` | censada en el pase 72 (sin concesión, `G1104-10`) | 🔴 no |
| `moodle-ai-skill-navigator` | **37** | 🔴 no |
| `learning-commons-org/knowledge-graph` | **94** / **91** | 🔴 no |
| `microsoft/generative-ai-for-beginners` | **32** | 🔴 no |
| `microsoft/AI-For-Beginners` | **37** | 🔴 no |

⇒ **Siete candidatos, siete ya retenidos.** 🟢 **El cero se vuelve a acompañar del número que lo hace
soportable (`71`): no es que no se busque, es que el canal en prosa inglesa está agotado para esta
industria y el agotamiento está MEDIDO.**

### 🥇🥇 El censo iberófono completo — `27` *slugs*, `27` VIVOS, y UN solo fichero traducido

**`73-P1` ACERTADA en el número y resuelta en la rama que su propio umbral mandaba escribir.** El
sobre predijo `≤ 2` traducidos excluyendo `i-diario` y declaró por adelantado qué haría con cada
resultado. **El resultado es `0`.**

| resultado del censo | cuenta | lectura |
|---|---|---|
| *slugs* vivos (rama real resuelta) | **27 de 27** | 🟢 **cero muertos — `73-P3` acierta por la otra mitad de su disyunción** |
| con fichero de concesión servido | **16** | — |
| 🔴 **SIN fichero de concesión en `10` nombres** | **11** | **la causa dominante, como predijo `73-P2`** |
| 🟡 **con la concesión TRADUCIDA** | **1** (`portabilis/i-diario`) | **el caso original, y ninguno más** |

⇒ 📌 **`73-L1`: `72-L5` BAJA A ANÉCDOTA DE `i-diario`, y se escribe así porque el umbral estaba
declarado antes de mirar.** El censo por huella de licencia **no** es monolingüe en la práctica: de
`26` piezas iberófonas distintas de `i-diario`, **`0` sirven su concesión traducida**, y las `16` que
sirven fichero lo sirven **en inglés**. 🔴 **La KB llevaba un pase entero creyendo que medía LATAM con
una regla rota por el idioma. No era por el idioma.**

### 🥇🥇🥇 Pero el punto ciego EXISTE y es PEOR: la misma licencia tiene VARIAS ediciones en inglés

**Lo que rompe el censo por digest no es la traducción, es que la FSF migró sus propias URL de
`http://` a `https://` y dejó dos ediciones del MISMO texto circulando.** Medido byte a byte:

| fichero | bytes | `sha256₁₂` | URL de la FSF |
|---|---|---|---|
| [`chamilo/chamilo-lms`](https://github.com/chamilo/chamilo-lms) `LICENSE` | `35.147` | `8ceb4b9ee5ad` | `http://fsf.org/` |
| [`baladon-lucas-pardinas/NMT-Translation-gn-es`](https://github.com/baladon-lucas-pardinas/NMT-Translation-gn-es) `LICENSE` | `35.149` | `3972dc9744f6` | `https://fsf.org/` |

🟢 **Y la diferencia RECONCILIA EXACTAMENTE, no se estima:** `diff` da cuatro líneas, tres de ellas
`http`→`https` (**+1 B** cada una) y la cuarta cambia además `/philosophy/` por `/licenses/` en
`why-not-lgpl.html` (**−1 B**). **`+1+1+1−1 = +2`, y `35.149 − 35.147 = 2`.** ⇒ 📌 **`73-L2`: dos
ficheros con `sha256` distintos pueden ser la MISMA versión de la MISMA licencia en el MISMO idioma.
La tabla de `P746` listaba `35.147`/`35.148` para GPL-3.0; `35.149` es una TERCERA y la causa es la
migración de la propia FSF, no el repositorio.**

🔴 **Corolario que corrige la dirección del esfuerzo de `p1110`: el eje que rompe el censo por digest
es GLOBAL (toda pieza GPL/AGPL del planeta), no LATAM.** Perseguir el eje lingüístico costaba una
petición por *slug* y rindió `0`; este se vio con un `diff`.

### 🔴 `voftec/blackboard-mcp` — un `NOASSERTION` que esconde una licencia PROPIETARIA hecha a mano

`spdx_id` **`NOASSERTION`**, `5★`, último empuje `2026-11-24`. El fichero servido (`1.527 B`) es la
**«Voftec License — Version 1.0»**, redactada a medida. **Leída entera, no inferida del badge:**

| cláusula | lo que dice literalmente |
|---|---|
| uso | sólo **personal y NO COMERCIAL** |
| modificación | permitida **sólo para uso personal**; distribuir versiones modificadas **PROHIBIDO** |
| venta / uso comercial | **PROHIBIDO** sin permiso escrito previo de Voftec |
| redistribución | **PROHIBIDA** salvo enlazar al repositorio original |

⛔ **Inservible para cualquier entrega de cliente, y la plantilla engaña:** abre con *«Permission is
hereby granted, free of charge, to any person obtaining a copy…»*, que es el íncipit literal de la
**MIT**, y a los tres renglones la contradice. ⇒ 📌 **`73-L3`, que añade el tercer vértice a `72-L4`:
`NOASSERTION` ya apuntaba a lo más permisivo (`CC0`, `technology` 62) y a lo más restrictivo
(`CC BY-SA`, pase 72); ahora apunta a algo que NO ES OPEN SOURCE EN ABSOLUTO y que además IMITA EL
TEXTO DE LA MIT EN SU PRIMERA FRASE.** **Un revisor que lea sólo la primera línea lo clasifica MIT.**

🟢 **Control negativo `gmilano/repo-inventado-control-73`: `MUERTO/404`** por `git ls-remote`.

### Anclas re-medidas este pase (`gh api search/repositories`, `73-P5`)

| *slug* | estrellas | `spdx_id` | último empuje |
|---|---|---|---|
| [`HKUDS/DeepTutor`](https://github.com/HKUDS/DeepTutor) | **68.411** | `Apache-2.0` | `2026-12-20` |
| [`THU-MAIC/OpenMAIC`](https://github.com/THU-MAIC/OpenMAIC) | **48.168** | `MIT` | `2026-12-20` |
| [`openedx/openedx-platform`](https://github.com/openedx/openedx-platform) | **8.273** | `AGPL-3.0` 🔴 **y la etiqueta MIENTE por omisión — ver `repos/foundations.md`** | `2026-12-20` |
| [`chamilo/chamilo-lms`](https://github.com/chamilo/chamilo-lms) | **1.062** | `GPL-3.0` | `2026-12-20` |
| [`portabilis/i-educar`](https://github.com/portabilis/i-educar) | **732** | 🔵 **`GPL-2.0`, no v3** (`18.092 B`) | `2026-12-16` |
| [`voftec/blackboard-mcp`](https://github.com/voftec/blackboard-mcp) | **5** | `NOASSERTION` ⛔ propietaria | `2026-11-24` |

🟢 **`73-P5` ACERTADA:** `DeepTutor` por encima de `62.000★` (**68.411**, **+6.494** sobre el pase 72)
y `OpenMAIC` `MIT` por encima de `44.000★` (**48.168**, **+3.879**). 🟢 **`openedx/edx-platform`
—el *slug* hermano— respondió `200`: el `422` de falsa ausencia de `p901` sigue sin reproducir.**

## Pase 74 (`p1112`, 2026-12-20) — 🥇🥇🥇 Quincuagésimo sexto pase sin agentes nuevos, y por primera vez el candidato que lo habría roto NO EXISTE

**Censo agéntico de este pase: `0` agentes de educación nuevos que pasen el listón de esta KB**
(concesión **leída en el fichero servido**, no en el *badge*). **El 55.º fue `p1111`; éste es el 56.º.**

🟢 **Pero este pase sí trae el dato que a los cinco anteriores les faltaba: el nombre del candidato
que se evaluó y por qué cayó.** La búsqueda de tendencia devolvió **`Edu-RAG`**, descrito por un
agregador de terceros como marco ligero de RAG para asistente docente de K12. **Se intentó resolver
bajo tres *slugs* plausibles y NINGUNO existe:**

| *slug* probado | `git ls-remote --symref … HEAD` |
|---|---|
| `Edu-RAG/Edu-RAG` | 🔴 no resuelve |
| `wzhouad/Edu-RAG` | 🔴 no resuelve |
| `edu-rag/edu-rag` | 🔴 no resuelve |

⇒ 🔴 **`74-L1`: un agregador de tendencias puede publicar la DESCRIPCIÓN de un repositorio sin
publicar un *slug* resoluble, y esta KB no escribe lo que no resuelve.** **Un `404` no es un
hallazgo, y una descripción sin `slug` tampoco.** 📌 **Se declara como `G1112-1` y no se rellena.**

### El otro candidato era real y aun así NO es un agente

`microsoft/generative-ai-for-beginners` — **`125.724★`, `MIT`, empujado `2026-12-20`** (medido por
`gh api search/repositories`). 🔴 **No entra en este fichero porque es un CURRÍCULO, no un agente:
no tiene bucle, ni herramientas, ni estado.** Va a `repos/foundations.md`, que es su sitio.
🔎 **Mina del material secundario, declarada:** las dos fuentes de tendencia daban **`105,6k`** y
**`118k`** estrellas. **El valor medido es `125.724`, por encima de AMBAS.** ⇒ **un recuento de
estrellas de segunda mano no está sólo desfasado: está desfasado SIEMPRE A LA BAJA, y por un margen
que crece con el tiempo desde la captura.** (Serie de ruido local **`#366`**.)

### Re-medida del censo heredado — canal `gh api search/repositories` con `repo:`, `11/12`

| repo | ★ `p1112` | `spdx_id` de la API | concesión **leída en el fichero** | empujado |
|---|---|---|---|---|
| [`HKUDS/DeepTutor`](https://github.com/HKUDS/DeepTutor) | `68.412` | `Apache-2.0` | `Apache-2.0` 🟢 | `2026-12-20` |
| [`THU-MAIC/OpenMAIC`](https://github.com/THU-MAIC/OpenMAIC) | `48.173` | `MIT` | `MIT` 🟢 | `2026-12-20` |
| [`CAHLR/OATutor`](https://github.com/CAHLR/OATutor) | `293` | `MIT` | `MIT` 🟢 | `2026-12-20` |
| [`moodle/moodle`](https://github.com/moodle/moodle) | `7.733` | `GPL-3.0` | `GPL-3.0` (`35.147 B`) | `2026-12-15` |
| [`instructure/canvas-lms`](https://github.com/instructure/canvas-lms) | `6.949` | `AGPL-3.0` | `AGPL-3.0` (`34.520 B`) | `2026-11-10` |
| [`frappe/lms`](https://github.com/frappe/lms) | `3.492` | `AGPL-3.0` | `AGPL-3.0` (`33.893 B`) | `2026-12-18` |
| [`chamilo/chamilo-lms`](https://github.com/chamilo/chamilo-lms) | `1.062` | `GPL-3.0` | `GPL-3.0` (`35.147 B`) | `2026-12-20` |
| [`openeducat/openeducat_erp`](https://github.com/openeducat/openeducat_erp) | `921` | 🔴 `NOASSERTION` | 🟢 **`LGPL-3.0`, LEÍDA** (`8.241 B`) | `2026-12-17` |
| [`portabilis/i-educar`](https://github.com/portabilis/i-educar) | `732` | `GPL-2.0` | 🔴 **`GPL-2.0`** (`18.092 B`) | `2026-12-16` |
| [`portabilis/i-diario`](https://github.com/portabilis/i-diario) | `118` | 🔴 `NOASSERTION` | 🟢 **`AGPL-3.0` EN PORTUGUÉS** (`35.326 B`) | `2026-12-09` |
| [`withmarbleapp/os-taxonomy`](https://github.com/withmarbleapp/os-taxonomy) | `7.896` | `ODbL-1.0` | `ODbL-1.0` ⚠️ licencia de BASE DE DATOS | `2026-11-30` |

🔴 **`openedx/edx-platform` volvió a NO aparecer en `search/repositories`** (`11` de `12` devueltos)
**mientras `raw.githubusercontent.com` servía su `LICENSE` con `200` en la misma pasada.** **Se
confirma el comportamiento que esta KB ya tenía anotado, ahora en un tercer pase.**

### 🥇🥇🥇 DOS `NOASSERTION` EN EL MISMO CENSO, Y NINGUNO ES SEÑAL DE RIESGO

Las dos piezas que la API marca `NOASSERTION` resultaron, **al abrir el fichero**, ser una
`LGPL-3.0` y una `AGPL-3.0`. **Causa aislada en cada caso, que es lo que convierte la anécdota en
regla:**

- `openeducat_erp` → **antepone un bloque de prosa propio** («*For copyright information, please see
  the COPYRIGHT file*») antes del texto de la licencia ⇒ rompe el casado exacto.
- `i-diario` → **el texto está TRADUCIDO** ⇒ ningún casador que compare contra el inglés lo reconoce.

⇒ 📌 **`74-L2`, que CONFIRMA `62-L4` por tercera vez y le añade una causa nueva: `NOASSERTION` es
una ORDEN DE ABRIR EL FICHERO. Descartar por él habría tirado el ERP vertical de ancla de esta KB
y el único diario de clase iberófono que sirve concesión.**

## Pase 75 (`p1113`, 2026-12-21) — 🥇🥇🥇 Quincuagésimo séptimo pase sin agentes nuevos, y por primera vez se publica el descarte CANDIDATO POR CANDIDATO con la razón de cada uno

🔴 **`57.º` pase consecutivo sin un agente de educación NUEVO a escala de ancla** (≥`100★`,
concesión permisiva LEÍDA EN EL FICHERO, específico de educación, *slug* resoluble).
🟢 **Lo que cambia este pase no es el cero: es que el cero se desglosa.** `p1112` publicó por primera
vez el nombre de UN candidato descartado; este publica los CINCO que devolvieron las patas
obligatorias, con el motivo medido de cada uno.

| candidato | `★` · forks · `push` | estado MEDIDO | por qué NO entra |
|---|---|---|---|
| `Berserk-hub/moodle-ai-skill-navigator` | — | 🔴 **NO RESUELVE** (`git ls-remote --symref`) | **el *slug* no existe**; un agregador publicó descripción sin repositorio ⇒ `G1113-1` |
| [`GarethManning/education-agent-skills`](https://github.com/GarethManning/education-agent-skills) | `1.170★` · `159` · `2026-12-05` | 🟢 **VIVO y REAL** | 🔴 **no es un agente**: es una colección de *skills* para docentes. Y su concesión es **`CC-BY-SA-4.0`** (`1.230 B`, `sha256₁₂ f952182df4eb`), **compartir-igual** ⇒ un estudio no construye propietario encima |
| [`Nutlope/llamatutor`](https://github.com/Nutlope/llamatutor) | `2.056★` · `343` · `2026-10-23` | 🟢 vivo | 🔴 **SIN concesión**: `0` ficheros tipo-licencia en TODO el árbol (clon sin blobs + `ls-tree -r`) |
| [`TapXWorld/ChinaTextbook`](https://github.com/TapXWorld/ChinaTextbook) | `86.034★` · `19.554` · `2026-10-26` | 🟢 vivo | 🔴 **SIN concesión** (`license` `null` por API) y **no es un agente ni es IA**: son libros de texto |
| [`microsoft/generative-ai-for-beginners`](https://github.com/microsoft/generative-ai-for-beginners) | ~`105.577★` (segunda mano) | 🟢 vivo, **`MIT`** (`1.141 B`, `c2cfccb812fe`) | 🔴 **es un CURSO**, no un agente — homógrafo de categoría |

⇒ 📌 **`75-L4`: la racha de `57` pases no mide escasez de repositorios de educación con IA; mide
escasez de AGENTES con concesión permisiva. De los cinco candidatos, uno no existe, dos no tienen
concesión, uno es un curso y el único real y licenciado es una colección de contenido con
compartir-igual.** 🔵 **El cero se sostiene, y ahora es auditable fila a fila.**

🔴 **Segundo pase consecutivo en que una pata de tendencia devuelve un *slug* que no existe**
(`Edu-RAG` en `p1112`, `moodle-ai-skill-navigator` aquí). 📌 **Deja de ser anécdota: `75-L5` — los
agregadores de tendencia de este dominio publican descripciones sin comprobar que el repositorio
exista, y `git ls-remote --symref` es el filtro más barato que existe contra eso. Cuesta una
petición.**

### 🥇🥇 `NOASSERTION` por CUARTA vez, y esta vez apunta a un punto NUEVO de la escala

`GarethManning/education-agent-skills` sale **`NOASSERTION`** en `spdx_id` de la API y su fichero
dice **Creative Commons Attribution-ShareAlike 4.0 International**, leído.

| pase | pieza | `NOASSERTION` resultó ser | dirección |
|---|---|---|---|
| `retail` 62 | `opensourcepos` | restrictiva | 🔴 |
| `travel` 80 | `LetsFG` | neutra | ⚪ |
| `technology` 62 | `Ischca/awesome-agents-md` | **CC0-1.0, la más permisiva que existe** | 🟢 |
| **`education` 75** | **`education-agent-skills`** | **`CC-BY-SA-4.0`: licencia de CONTENIDO con compartir-igual** | 🔵 **punto nuevo** |

⇒ 📌 **`62-L4` CONFIRMADA POR CUARTA VEZ y ampliada: el indicador ya ha apuntado a permisivo,
restrictivo, neutro Y AHORA a contenido-con-compartir-igual, que no es ninguno de los tres
anteriores. `NOASSERTION` no transporta información sobre la concesión; transporta «ábrelo».**
🔵 **Y aquí la causa es estructural, no un error de formato: las licencias Creative Commons no están
en el catálogo que el clasificador de la API casa, así que un repo CC bien licenciado sale
`NOASSERTION` por diseño.**

🟢 **Anclas de esta KB re-verificadas en este pase, sin que ninguna se mueva:**
`HKUDS/DeepTutor` **`68.414★`** `Apache-2.0` (`push 2026-12-20`), `CAHLR/OATutor` **`293★`** `MIT`
(`push 2026-12-20`). **Ambas siguen siendo los motores recomendables, y siguen sin ser de educación
el primero.**

## Pase 76 (`p1114`, 2026-12-21) — 🥇🥇🥇 SE ROMPE LA RACHA DE 57 PASES SIN AGENTES NUEVOS, Y EL ANCLA DE `68.423★` RESULTA SERVIR UN APACHE-2.0 QUE NO ES EL APACHE-2.0

🔴 **Dos hallazgos de este pase van en contra de lo que yo mismo sellé antes de buscar, y los dos se
declaran como fallos míos, no como descubrimientos afortunados.**

### 🥇 1. El agente que rompe la racha

**`Johnson-Durui/Companion-Space`** — `1.028★`, **`Apache-2.0` LEÍDA EN BYTES** (`main/LICENSE`,
`11.357 B`, HTTP `200`), creado `2026-08-18`, empujado `2026-12-13`, origen **APAC** (descripción en
chino e inglés). Tutor **local-first**: RAG sobre el material propio del docente, repaso espaciado
**FSRS**, `19` tutores, demo sin clave de API, `ollama` + `fastapi` + `react`.

🟢 **Por qué SÍ pasa el listón de esta KB cuando 57 pases de candidatos no pasaron:** concesión
permisiva **leída en el fichero** (no inferida del badge), auto-alojable, sin dependencia de
proveedor, y resuelve la pieza que esta KB lleva pidiendo desde el `p1090` —**ingesta del material
del propio centro**— en vez de ser otro envoltorio de un modelo remoto.
🔴 **`G1114-6`: su ÁRBOL no se auditó. Se afirma que su RAÍZ está limpia, NO que la pieza lo esté.**
**Recomendarla sin mirar dependencias vendorizadas sería justo el defecto `75-L2`.**

### 🔴 2. El ancla de `68.423★` no sirve el Apache-2.0 canónico

| fichero | bytes | palabras | `sha256₁₂` | SPDX que declara GitHub |
|---|---|---|---|---|
| `Companion-Space` `main/LICENSE` | **`11.357`** | `1.581` | `0ffddef9e48f` | `Apache-2.0` |
| `HKUDS/DeepTutor` `main/LICENSE` | **`11.408`** | `1.592` | `1b0a7e619445` | `Apache-2.0` |

**`3` líneas del CUERPO NORMATIVO difieren palabra por palabra** (más `1` *hunk* en el apéndice y una
línea en blanco inicial; `19` líneas divergentes en `5` *hunks* en total):

| § | canónica dice | `DeepTutor` dice |
|---|---|---|
| Definiciones | `submitted to Licensor for inclusion` | `submitted to **the** Licensor for inclusion` |
| Definiciones | `received by Licensor and` | `received by **the** Licensor and` |
| Redistribución | `excluding **those** notices that do not` | `excluding **any** notices that do not` |

⇒ 📌 **`76-L4` — `license.spdx_id` ES UN VEREDICTO DE FAMILIA, NO DE TEXTO.** GitHub clasifica como
`Apache-2.0` un fichero cuyo cuerpo normativo NO coincide con el canónico. **Esta KB lleva muchos
pases publicando `Apache-2.0` para `DeepTutor` y la etiqueta nunca fue falsa — simplemente no decía
lo que la KB creía que decía.**
🔵 **Lo que NO se afirma, y se dice explícitamente:** los tres cambios son de carácter **editorial**
(`the` ×2, `any`/`those` ×1) y **esta KB NO afirma que tengan efecto jurídico alguno.** Eso es
cuestión de asesoría legal, no de un censo. **Lo que sí se afirma es lo medible: el texto no es el
canónico, y quien necesite los términos exactos tiene que leer el fichero, no el badge.**
🔴 **`G1114-4`: no se sabe DESDE CUÁNDO.** No se consultó el historial. **Nominación `#1` del `p1115`.**

### Censo agéntico de este pase — `16` piezas, concesión por canal declarado

🔴 **Columna «concesión» con su PROCEDENCIA, que es la lección del pase: `LEÍDA` = bytes del fichero
descargado; `API` = `license.spdx_id` de GitHub, que acaba de demostrarse veredicto de FAMILIA.**

| agente | repo | ★ | concesión | procedencia | empujado | región | nota |
|---|---|---|---|---|---|---|---|
| **Companion-Space** | https://github.com/Johnson-Durui/Companion-Space | **1.028** | **Apache-2.0** | 🟢 **LEÍDA** (`11.357 B`) | 2026-12-13 | APAC | 🥇 **rompe la racha**; local-first, RAG, FSRS |
| **DeepTutor** | https://github.com/HKUDS/DeepTutor | **68.423** | `Apache-2.0` **NO canónica** | 🟢 **LEÍDA** (`11.408 B`) | 2026-12-20 | APAC | 🔴 `3` líneas normativas alteradas |
| **Study-Mate** | https://github.com/Miaotofu01/Study-Mate | 1.693 | MIT | 🔵 API | 2026-12-16 | APAC | compañero de estudio |
| **education-agent-skills** | https://github.com/GarethManning/education-agent-skills | 1.170 | `NOASSERTION` → **CC-BY-SA-4.0** | 🟢 LEÍDA en `p1113` | 2026-12-05 | EMEA | licencia de CONTENIDO, no de código |
| **Companion de examen** (`universal-examprep-skill`) | https://github.com/ZeKaiNie/universal-examprep-skill | 699 | MIT | 🔵 API | 2026-12-04 | APAC | preparación de exámenes |
| **whiteboard-ai-tutor** | https://github.com/molly554/whiteboard-ai-tutor | 640 | MIT | 🔵 API | 2026-12-18 | APAC | pizarra tutorizada |
| **anki-mcp-server** | https://github.com/ankimcp/anki-mcp-server | 620 | MIT | 🔵 API | 2026-12-18 | Global | MCP sobre Anki: repaso espaciado |
| **ai-study-agent** (Lynote) | https://github.com/lynote-ai/ai-study-agent | 514 | MIT | 🔵 API | 2026-12-18 | APAC | permisos dirigidos por tabla |
| **teacher-to-skills** | https://github.com/JuneYaooo/teacher-to-skills | 503 | Apache-2.0 | 🔵 API | 2026-11-07 | APAC | convierte material docente en *skills* |
| **ari** | https://github.com/nichochar/ari | 431 | MIT | 🔵 API | 2026-11-20 | North America | asistente de aprendizaje |
| **freelingo** | https://github.com/artcc/freelingo | 387 | **AGPL-3.0** | 🔵 API | 2026-12-20 | EMEA | 🔴 copyleft de red: NO para SaaS cerrado |
| **BloomTutor** | https://github.com/Li-Evan/BloomTutor | 383 | MIT | 🔵 API | 2026-12-02 | APAC | taxonomía de Bloom; ya en la KB (`324★`→`383★`) |
| **OATutor** | https://github.com/CAHLR/OATutor | 293 | MIT | 🟢 LEÍDA en `p927` | 2026-12-20 | North America | ITS con BKT; ancla estable |
| **llamatutor** | https://github.com/Nutlope/llamatutor | 2.056 | 🔴 **SIN CONCESIÓN** | 🔵 API (`NULL`) | 2026-10-23 | North America | 🔴 no reutilizable |
| **edu-rag** | https://github.com/EasyRoc/edu-rag | 77 | 🔴 **SIN CONCESIÓN en raíz** | 🟢 **LEÍDA** (`4` nombres `404`) | 2026-12-05 | APAC | K-12 chino; `README.md` `200` como control |
| **sage** | https://github.com/kruthvik/sage | 6 | MIT | 🟢 **LEÍDA** (`1.074 B`) | 2026-12-20 | North America | alfa; **se publica por honestidad del censo, NO se recomienda a `6★`** |

🟢 **`16` filas, `16` repos reales, `0` filas de ejemplo, `0` cabeceras como dato.** `6` concesiones
**leídas en bytes**, `9` por API **declaradas como tales**, y `1` heredada de un pase anterior con su
pase citado.
🔴 **`TapXWorld/ChinaTextbook` (`86.035★`) NO entra en esta tabla**: su raíz está vacía (`8` nombres,
`404`, con `README.md` `200` de control) y **su profundidad no se pudo verificar** — `G1114-2`.
**Un repo sin concesión verificable no es un agente del censo: es una laguna con estrellas.**

🟢 **Anclas re-medidas sin que se muevan:** `HKUDS/DeepTutor` **`68.423★`** (`≥68.414` del `p1113`),
`CAHLR/OATutor` **`293★`** `MIT`. **`76-P5` acierta en el SPDX y falla en lo que no predijo: el texto.**

## Pase 77 (`p1115`, 2026-12-21) — 🥇🥇🥇 EL ERROR NO ERA DE GITHUB, ERA NUESTRO: `Sakai` NUNCA FUE `Apache-2.0`, Y LA CELDA LO DECÍA «HEREDADA» DESDE HACE ONCE PASES

🔴 **TITULAR, Y VA CONTRA LA TESIS DEL PASE ANTERIOR.** El `p1114` concluyó que «la etiqueta de
licencia de GitHub no es citable». Este pase fue a medirlo sobre toda la estantería permisiva y
encontró lo contrario en el caso que más duele: **`sakaiproject/sakai` sirve la `Educational Community
License, Version 2.0 (ECL-2.0)`, NO `Apache-2.0`** — y **`gh api` de GitHub dice `ECL-2.0`,
correctamente, desde siempre.** La celda equivocada era **la de esta KB**, marcada `🔵 heredada` y
jamás re-medida. ⇒ 📌 **`77-L1`: una celda marcada «heredada» no es un dato, es una afirmación sin
verificar; y esta KB recomendó durante once pases «el único LMS de peso con licencia PERMISIVA»
nombrando una licencia que su propio proveedor de datos nunca afirmó.**

### Las `20` concesiones LEÍDAS EN BYTES en este pase

🟢 **Operador:** `curl` a `raw.githubusercontent.com`, `2` ramas × `5` nombres de fichero, byte count
+ `sha256`, y después normalizado con `compose/code/pass1115-license-normalization/gate.py`.
**`20` de `21` ficheros a `200`; el que falta no existe y se dice cuál.**

| Agente | Repo | ★ | SPDX declarado | Bytes CRUDOS | Digest NORMALIZADO | Veredicto | Región |
|---|---|---|---|---|---|---|---|
| **DeepTutor** | https://github.com/HKUDS/DeepTutor | **68.437** | `Apache-2.0` | `11.408` | `5f7cd6cdb8a4` | 🔴 **NO canónica: `3` palabras** | APAC |
| **ChatTutor** | https://github.com/HugeCatLab/ChatTutor | **1.334** | `AGPL-3.0` | `34.522` | `e6d9b0aae75f` | 🟢 canónica | APAC |
| **Companion-Space** | https://github.com/Johnson-Durui/Companion-Space | **1.028** | `Apache-2.0` | `11.357` | `09ae9bf1886f` | 🟢 **canónica** | APAC |
| **tutor-gpt** | https://github.com/plastic-labs/tutor-gpt | **938** | `GPL-3.0` | `35.149` | `fa13086d743e` | 🟢 canónica | North America |
| **universal-examprep-skill** | https://github.com/ZeKaiNie/universal-examprep-skill | 699 | `MIT` | `1.065` | `7c9b48b52dec` | 🟢 canónica | APAC |
| **whiteboard-ai-tutor** | https://github.com/molly554/whiteboard-ai-tutor | 641 | `MIT` | `1.089` | `7c9b48b52dec` | 🟢 canónica | APAC |
| **frametell** | https://github.com/sitor-ai/frametell | **583** | `AGPL-3.0` | `34.523` | `e6d9b0aae75f` | 🟢 canónica | Global |
| **anki-mcp-server** | https://github.com/ankimcp/anki-mcp-server | 620 | `MIT` | `1.074` | `7c9b48b52dec` | 🟢 canónica | Global |
| **ai-study-agent** (Lynote) | https://github.com/lynote-ai/ai-study-agent | 514 | `MIT` | `1.063` | `7c9b48b52dec` | 🟢 canónica | APAC |
| **teacher-to-skills** | https://github.com/JuneYaooo/teacher-to-skills | 503 | `Apache-2.0` | `11.358` | `09ae9bf1886f` | 🟢 **canónica** | APAC |
| **ari** | https://github.com/nichochar/ari | 431 | `MIT` | `1.073` | `7c9b48b52dec` | 🟢 canónica | North America |
| **freelingo** | https://github.com/artcc/freelingo | 387 | `AGPL-3.0` | `34.514` | `7273f0e9634f` | 🔴 **NO canónica: `2` erratas** | EMEA |
| **BloomTutor** | https://github.com/Li-Evan/BloomTutor | 383 | `MIT` | `1.069` | `7c9b48b52dec` | 🟢 canónica | APAC |
| **ai-shifu** | https://github.com/ai-shifu/ai-shifu | **333** | `Apache-2.0` | `11.342` | `09ae9bf1886f` | 🟢 **canónica** | APAC |
| **AI-Powered-Video-Tutorial-Generator** | https://github.com/AkshitIreddy/AI-Powered-Video-Tutorial-Generator | 324 | `MIT` | `1.070` | `7c9b48b52dec` | 🟢 canónica | APAC |
| **Study-Mate** | https://github.com/Miaotofu01/Study-Mate | 1.693 | `MIT` | `1.064` | `7c9b48b52dec` | 🟢 canónica | APAC |
| **OATutor** | https://github.com/CAHLR/OATutor | 293 | `MIT` | `1.105` | `7c9b48b52dec` | 🟢 canónica | North America |
| **sage** | https://github.com/kruthvik/sage | 6 | `MIT` | `1.074` | `7c9b48b52dec` | 🟢 canónica | North America |
| **Mr.-Ranedeer-AI-Tutor** | https://github.com/JushBJJ/Mr.-Ranedeer-AI-Tutor | **29.515** | 🔴 `NULL` | — | — | 🔴 **SIN fichero: `10` rutas probadas** | Global |
| **education-agent-skills** | https://github.com/GarethManning/education-agent-skills | 1.170 | `NOASSERTION` → `CC-BY-SA-4.0` | heredado `p1113` | — | 🔵 licencia de CONTENIDO | EMEA |

🟢 **`20` filas, `20` repos reales, `0` filas de ejemplo, `0` cabeceras como dato.** `18` concesiones
leídas en bytes HOY, `1` heredada con su pase citado, `1` que **no existe y se publica como ausencia
medida, no como hueco**.

### 🥇🥇🥇 El hallazgo que reordena la tabla: `UN RECUENTO DE BYTES NO IDENTIFICA UNA LICENCIA`

**La KB llevaba tres pases publicando «`GPL-3.0` canónica = `35.147 B`».** Medido este pase sobre
**CINCO repositorios sin relación entre sí**: `35.121` · `35.146` · `35.147` · `35.149` y
`35.147` — **dispersión de `28 B`** — y sin embargo **los cinco dan el MISMO digest normalizado
`fa13086d743e` (`31.619 B`).** ⇒ 📌 **`77-L2`: `35.147 B` nunca fue la constante de `GPL-3.0`; era el
tamaño crudo de `ILIAS`. El invariante es el DIGEST NORMALIZADO, y se confirma igual en las tres
familias: `MIT` = `7c9b48b52dec` (`1.032 B`, **`10` de `10`**), `Apache-2.0` = `09ae9bf1886f`
(`9.101 B`, **`3` dueños distintos**), `GPL-3.0` = `fa13086d743e` (**`5` repos**).**

🔴 **Y la dispersión cruda de `MIT` (`1.063`–`1.105 B`, `42 B`) es ENTERAMENTE la línea de copyright:
`CAHLR/OATutor` es el fichero MÁS LARGO en crudo y colapsa al mismo digest que el más corto.**

### 🔴 Los `3` cambios de `DeepTutor`, por fin NOMBRADOS uno a uno — y son menos graves de lo que el `p1114` dio a entender

| # | canónico | `DeepTutor` | ¿toca el significado? |
|---|---|---|---|
| 1 | `submitted to Licensor` | `submitted to **the** Licensor` | 🟢 **No**: artículo |
| 2 | `received by Licensor` | `received by **the** Licensor` | 🟢 **No**: artículo |
| 3 | `excluding **those** notices` | `excluding **any** notices` | 🔴 **Sí**: amplía qué avisos puede excluir quien redistribuye del fichero `NOTICE` (§4) |

⇒ 📌 **`77-L3` CORRIGE AL `p1114`: «`3` líneas normativas alteradas» era una exageración del
instrumento. Son `3` palabras, `2` de ellas gramaticalmente inertes, y **una sola** con efecto legal.
La diferencia entre «`3` cambios» y «`1` cambio sustantivo» es exactamente la diferencia entre
descartar el repo y negociar una cláusula.**

### 🔴🔴 LA LAGUNA QUE NINGUNA FILA DE ARRIBA CONFIESA: `DeepTutor` TIENE `47` FICHEROS DE LICENCIA

Clon `--depth 50` + `git ls-tree -r`: **`47` ficheros de licencia en el árbol**, no uno.
**`34` × `MIT No Attribution` (MIT-0, MÁS permisiva que MIT)**, **`11` × `MIT License`**, la raíz
`Apache-2.0` alterada… y **`1` × `Attribution-NonCommercial 4.0 International` (`CC BY-NC 4.0`,
`19.346 B`) en `web/public/provider-icons/LICENSE.llama-brand`.**

🔴 **`NonCommercial`. En el repo de `68.437★` que esta KB puso de ancla.** Cubre un directorio de
`73` ficheros de iconos de proveedor. ⇒ 📌 **`77-L4`: es la PRIMERA cláusula NO COMERCIAL que esta KB
encuentra dentro de un repositorio cuya raíz es permisiva, y no se habría visto nunca sin bajar al
árbol. `75-L2` deja de ser una deuda teórica: tiene un caso con nombre, ruta y bytes.**
🔵 **Consecuencia práctica, y es acotada, no catastrófica: el código es utilizable; lo que NO puede
viajar en un entregable comercial son esos iconos. Se sustituyen y el problema desaparece — pero hay
que SABERLO antes de la semana 1, no en la auditoría.**

🔴 **`G1115-1`: NO se pudo determinar si la alteración de `Apache-2.0` entró en el commit inicial.**
Se intentó: `git log --follow -- LICENSE` sobre el clon somero devolvió **`10` commits cuyos mensajes
no tocan `LICENSE`**, y el control lo cazó — el clon tiene **`10` commits de frontera (`.git/shallow`)**
y en esa frontera git da por «añadido» todo fichero. **Sin `--follow` sale `1` commit, y también es de
frontera. ⇒ La pregunta NO es contestable con un clon somero, y se declara sin contestar en vez de
contestarla mal.** 📌 **`77-L5`: `--follow` sobre un clon somero fabrica historial; úsese sólo con
`--depth` suficiente para contener el commit inicial, o no se use.**

## Pase 78 (`p1116`, 2026-12-21) — 🥇🥇 SEGUNDO PASE CONSECUTIVO CON AGENTES NUEVOS, Y UNO DE ELLOS NO ES MIT AUNQUE LO PAREZCA

🟢 **Operador y su control:** `gh api -X GET search/repositories -f q="repo:<slug>"` para existencia +
estrellas + `spdx_id`, y **`curl` a `raw.githubusercontent.com` para LEER EL FICHERO EN BYTES**. 🔴 **Las
dos cosas son necesarias y la segunda manda: el campo `spdx_id` de la API es una AFIRMACIÓN de GitHub,
no el texto. Esta KB ya publicó un `Apache-2.0` falso por fiarse de él (`Sakai`, pase 77).**

| Agente | Repo | ★ | Concesión LEÍDA EN BYTES | Bytes | `sha256_12` | Último empuje | Lectura |
|---|---|---|---|---|---|---|---|
| `DeepTutor` — tutoría personalizada vitalicia, agéntica | https://github.com/HKUDS/DeepTutor | `68.451` | `Apache-2.0` | — | heredado `p1115` | `2026-12-20` | 🟡 **HEREDADA, no releída este pase — y se marca** |
| `studyai` — plataforma de estudio *local-first* para clases universitarias, tutor opcional | https://github.com/zuhairhalawa/studyai | `226` | `MIT` | `1.069` | `24ef01c8186a` | `2026-12-16` | 🟢 LEÍDA HOY |
| `OpenTutor` — espacio de aprendizaje adaptativo por bloques, local, 10+ proveedores de LLM | https://github.com/zijinz456/OpenTutor | `214` | `MIT` | `1.068` | `5352b4967982` | `2026-12-20` | 🟢 LEÍDA HOY |
| `open-tutor-ai-CE` — plataforma educativa colaborativa con IA | https://github.com/Open-TutorAi/open-tutor-ai-CE | `126` | 🔴 **`BSD-3-Clause`, NO MIT** | `1.531` | `57c341d09920` | `2026-06-26` | 🟢 LEÍDA HOY |
| `Smart-Study-Agent` — agente de estudio con RL para la acción y FSRS para el calendario | https://github.com/HumphreySun98/Smart-Study-Agent | `52` | `MIT` | `1.067` | `ca229b6dc765` | `2026-08-16` | 🟢 LEÍDA HOY |

🟢 **`5` filas, `5` repos reales, `4` concesiones LEÍDAS EN BYTES HOY, `1` marcada HEREDADA, `0`
inferidas, `0` filas de ejemplo, `0` filas de cabecera como dato.**

### 🔴 La fila que justifica el operador doble: `open-tutor-ai-CE` no es MIT

Las otras tres concesiones nuevas miden `1.067`–`1.069 B`: son `MIT` de titulares de longitud casi
idéntica. **`open-tutor-ai-CE` mide `1.531 B`** y el texto leído empieza por
`Copyright (c) 2023-2025 Mohamed El hajji On behalf of all R2D-dev` + `All rights reserved.`, seguido de
`Redistribution and use in source and binary forms…` con **tres** condiciones numeradas.
⇒ 📌 **Es `BSD-3-Clause`.** 🔵 **Para Globant da igual en la práctica —las tres son permisivas y
embarcables— pero la ficha tiene que decir cuál es, porque la cláusula 3 de BSD prohíbe usar el nombre
de los titulares para promocionar derivados y MIT no dice nada de eso.**

⚠️ **`All rights reserved` aparece en este fichero y NO es señal de restricción: es la fórmula habitual
de BSD.** La puerta de este pase lo fija como control negativo (`C4`), porque un censo que marque
«propietario» por esa cadena da `515` falsos positivos sólo en `moodle`.

### 🔴 Atribución regional: NO se hace, y se dice por qué

`gh api users/{login}` responde **`HTTP 403` — «This GitHub API path is not available: sessions are
bound to their configured repositories»** (reconfirmado este pase, `78-P13`). ⇒ **`G1115-7` NO está
pagada y no se puede pagar por este canal.** Las cuatro concesiones nuevas se publican **SIN región**;
la única atribución regional defendible del pase es `DeepTutor`→APAC, y lo es por la institución del
propietario (`HKUDS`, Universidad de Hong Kong), no por un campo de la API.

## Pase 79 (`p1117`, 2026-12-21) — 🥇🥇🥇 EL TAMAÑO DE UN FICHERO `MIT` NO ES UNA CONSTANTE: ES `1.057 B + len(TITULAR)`, Y SALE EXACTO `5` DE `5`

🟢 **Operador y su control, los mismos del `p1116` y por la misma razón:** `gh api -X GET
search/repositories` para existencia + estrellas + `spdx_id`, y **`curl` a `raw.githubusercontent.com`
para LEER EL FICHERO EN BYTES.** 🟢 **Control negativo EJECUTADO y DISCRIMINA: `8/8` *slugs* reales
`HTTP 200` frente a `2/2` inventados `HTTP 404`** (`gmilano/repo-inventado-control-79`,
`yijiejiang/kaogong-school-inventado`). 🔴 **No se usa `search/repositories` como censo de vivacidad:
la mina `#390` del `p1116` midió que un cuerpo `422` leído con `--jq` informa MUERTO un repo vivo.**

| Agente | Repo | ★ | Concesión LEÍDA EN BYTES | Bytes | `sha256_12` | Último empuje | Lectura |
|---|---|---|---|---|---|---|---|
| `kaogong-school` — sistema multiagente *local-first* de preparación de oposiciones chinas (国考/省考): análisis de material, mapa de competencias, RAG, generación y corrección de exámenes | https://github.com/yijiejiang/kaogong-school | `220` | `MIT` | `1.067` | `536abf708df1` | `2026-12-20` | 🟢 LEÍDA HOY |
| `studypal` — tutor multimodal: el alumno señala un paso en el papel, pregunta en voz alta y recibe una pista de ESE paso | https://github.com/zjmdong/studypal | `106` | `Apache-2.0` | `11.358` | `cfc7749b96f6` | `2026-12-17` | 🟢 LEÍDA HOY |
| `good-learning` — *agent skill* para planes de estudio estructurados, lecciones diarias y repaso de errores | https://github.com/yoli-mi/good-learning | `449` | `MIT` | `1.064` | `ab76adc704d0` | `2026-09-24` | 🟢 LEÍDA HOY |
| `whiteboard-ai-tutor` — tutor de pizarra: dibuja mientras explica | https://github.com/molly554/whiteboard-ai-tutor | `641` | `MIT` (**`1.089 B` y SÍ es MIT** — ver abajo) | `1.089` | `ed7406a62bcb` | `2026-12-18` | 🟢 LEÍDA HOY |
| `ai-study-agent` — tutor con permisos dirigidos por tabla | https://github.com/lynote-ai/ai-study-agent | `514` | `MIT` | `1.063` | `7a1aecaf14eb` | `2026-12-18` | 🟢 LEÍDA HOY |
| `BloomTutor` — tutor socrático adaptativo por niveles de Bloom | https://github.com/Li-Evan/BloomTutor | `383` | `MIT` | `1.069` | `7d574cf3632e` | `2026-12-02` | 🟢 LEÍDA HOY |

🟢 **`6` filas, `6` repos reales, `6` concesiones LEÍDAS EN BYTES HOY, `0` heredadas, `0` inferidas,
`0` filas de ejemplo, `0` filas de cabecera como dato.**
🔵 **De las `6`, DOS son nuevas en esta KB (`0` apariciones previas medidas con `grep -rl`):
`kaogong-school` y `studypal`, las dos `≥ 100★`** ⇒ `79-P11` cumplida y **tercer pase consecutivo con
agentes nuevos**. Las otras cuatro ya estaban citadas y aquí reciben por primera vez su concesión
leída en bytes.

### 🥇🥇🥇 El hallazgo del pase: la «constante MIT» no existe, y la fórmula que la sustituye sale exacta

Esta KB venía publicando que un `MIT` mide `1.067`–`1.069 B` y usando esa banda para sospechar de lo que
se saliera. **`whiteboard-ai-tutor` mide `1.089 B` y mi propio sobre predijo que por tanto NO sería
MIT. Es MIT.** El `diff` contra el de `1.067 B` devuelve **una sola línea**:

```
< Copyright (c) 2026 yijiejiang
> Copyright (c) 2026 Whiteboard AI Tutor contributors
```

| Repo | Bytes | `len(titular)` | Titular | **BASE = bytes − len** |
|---|---|---|---|---|
| `yijiejiang/kaogong-school` | `1.067` | `10` | `yijiejiang` | **`1.057`** |
| `yoli-mi/good-learning` | `1.064` | `7` | `yoli-mi` | **`1.057`** |
| `lynote-ai/ai-study-agent` | `1.063` | `6` | `Lynote` | **`1.057`** |
| `molly554/whiteboard-ai-tutor` | `1.089` | `32` | `Whiteboard AI Tutor contributors` | **`1.057`** |
| `Li-Evan/BloomTutor` | `1.069` | `12` | `Li Zhengping` | **`1.057`** |

⇒ 📌 **`79-L2`: el tamaño de un fichero `MIT` es `1.057 B + len(titular)`, con varianza CERO en `5` de
`5`. El nombre del titular es TODA la varianza.** 🔵 **La banda `1.067`–`1.069` nunca midió la licencia:
midió que tres titulares tenían longitud parecida.** 🟢 **Y la fórmula RESCATA el acierto del `p1116`:
`open-tutor-ai-CE` con `1.531 B` exigiría un titular de `474` caracteres, que es absurdo ⇒ la sospecha
era correcta, pero por la razón equivocada.**
🔴 **Obligación nueva: una concesión NO se identifica por bytes crudos. Se identifica normalizando
fuera la línea de copyright y comparando después** — que es exactamente lo que el pase 62 de
`technology` concluyó con su normalizador (`62-L6`) y lo que esta KB no había aplicado a MIT.

### 🟢 `Apache-2.0` sí tiene constante, y se confirma en dos árboles sin relación

`zjmdong/studypal` mide **`11.358 B`**, y el `LICENSE.txt` de `public/fonts/opensans/` dentro de
`chamilo-lms` mide **`11.358 B`** también. **Dos proyectos sin ninguna relación, misma cifra exacta.**
🔵 **Causa probable y declarada como HIPÓTESIS, no medida: `Apache-2.0` no lleva el nombre del titular
en el cuerpo de la concesión, sino en el apéndice «How to apply», que la mayoría de los proyectos no
rellena.** ⚠️ **No se afirma como ley con `n = 2`.**

### 🔴 Atribución regional: `G1115-7` sigue SIN pagar, y el canal sigue cerrado

`gh api users/{login}` responde **`HTTP 403` — «sessions are bound to their configured repositories»**
(reconfirmado, `79-P6`). ⇒ **Las `6` filas se publican SIN región.** 🔵 **El único indicio regional
defendible del pase es `kaogong-school`→APAC, y lo es por el CONTENIDO (descripción en chino, dominio
de oposiciones a la función pública china), no por un campo de la API.** 🔴 **Un indicio de LENGUA no
es una región: el `p1111` ya midió que ese proxy falla, y se dice aquí en vez de cobrarlo como dato.**

## Pase 80 (`p1118`, 2026-12-21) — 🥇🥇🥇 EL REPO QUE LA API LLAMA `Apache-2.0` EMBARCA 124 ASSETS CUYA LICENCIA EXCLUYE A LA UE, REINO UNIDO, COREA Y EE. UU. POR TERRITORIO

🔒 **Sobre sellado ANTES de la primera búsqueda y de la primera llamada a la API: `7.778 B`,
`sha256_12 245d00e38fbd`, `2026-12-21T05:36:05Z`**, copia fuera del repo.

### `G1116-6` CERRADA tras CUATRO pases de mencionarla sin abrirla — y el hallazgo es de primer orden

`Johnson-Durui/Companion-Space` (**`1.028★`**, `topic:ai-tutor` puesto 3) aparece en la API con
`license.spdx_id` = **`Apache-2.0`**. **Clonado y leído**, su catálogo
`assets/avatars/LICENSES.md` (**`310.083 B`, `1.058` filas de asset**) declara **CINCO familias de
licencia, no una**:

| Familia declarada en el catálogo de assets | Assets | `allow_redistribution` | Qué implica para un encargo |
|---|---|---|---|
| `Apache-2.0` | `571` | `true` | redistribuible; sólo exige declarar que es generado por IA |
| Google AI Terms | `308` | `false` | **no redistribuible**: los clips de movimiento de Flow Omni |
| MiniMax H3 Community License | `124` | `false` | 🔴 **no redistribuible Y con EXCLUSIÓN TERRITORIAL: UE / Reino Unido / Corea / EE. UU. excluidos** |
| «See pack manifest» | `52` | `false` en el índice | 🔴 **contradicho por su propio manifiesto, que dice `true`** |
| Microsoft Azure/Edge TTS Terms | `3` | `false` | voces de síntesis, no redistribuibles |

🔴 **`487` de `1.058` assets (`46,0 %`) están marcados `allow_redistribution: false`.** El código
sí es `Apache-2.0` y el `NOTICE` del propio proyecto lo dice con todas las letras
(*«This directory is outside the source-code Apache-2.0 license grant»*): **el fallo no es del
proyecto, es de cualquiera que lea el campo de licencia de la API y crea que describe el
artefacto.** El campo describe **el código fuente**; en un agente que embarca avatares, vídeo y voz,
**el riesgo no está en el código.**

🥇🥇🥇 **Y esto es lo que ningún pase anterior de esta KB había encontrado: por primera vez en `80`
pases la REGIÓN es propiedad de la CONCESIÓN, no del mercado.** Las `79` pasadas previas trataban la
región como «quién regula y quién compra». Aquí **el mismo repositorio es utilizable en LATAM y en
casi toda APAC, y NO lo es en EMEA ni en Norteamérica**, por una cláusula territorial del modelo con
el que se generaron `124` ficheros. ⇒ 📌 **`80-L3`: en un artefacto que embarca salida de modelos
generativos, la licencia puede ser FUNCIÓN DE LA JURISDICCIÓN DEL CLIENTE, y entonces el mapa
regional de esta KB deja de ser sólo comercial y pasa a ser una restricción de ingeniería.**

🟢 **Los `52` manifiestos (`G1115-6`/`G1116-6`) RESUELTOS, uno por uno:** difieren a `4` packs
(`tutor-hero`, `tutor-panda`, `tutor-rabbit`, `tutor-robot`) y los cuatro `manifest.json` dicen
`"allow_redistribution": true` con términos *«OpenAI Images 2.6 (Apache-2.0)»*.
🔴 **Pero el índice los marca `false`. Las dos fuentes del MISMO repositorio se contradicen sobre los
MISMOS `52` ficheros ⇒ son INDETERMINADOS, y la lectura conservadora (`false`) es la que gobierna un
encargo.** **No se adjudica a favor del manifiesto: se nombra la contradicción** (`G1118-2`).

### Agentes NUEVOS de este pase — `3` filas, y las `3` con licencia LEÍDA EN BYTES

🔵 **Censo previo medido en código antes de buscar: `695` *slugs* distintos ya en este fichero.**
Las tres filas siguientes NO estaban entre ellos. **Existencia verificada con `git ls-remote`,
NO con `curl -sI` — ver `80-L1`.**

| Agente | Repo | ★ | Licencia (leída en bytes) | Qué hace y para qué sirve en un encargo |
|---|---|---|---|---|
| Algo Sensei | `github.com/karanb192/algo-sensei` | `312` | **MIT**, `LICENSE` de `1.081 B`, titular *Algo Sensei Contributors* | mentor de algoritmos y estructuras de datos como *skill* de Claude Code; base limpia para tutoría técnica evaluada por ejercicios |
| InterviewMentor | `github.com/PrepLabsAI/InterviewMentor` | `123` | **MIT**, `LICENSE` de `1.071 B`, titular *Pratik Singhal* | simulacros de entrevista técnica con agentes; encaja en empleabilidad y *bootcamps* |
| Human Skill Tree | `github.com/24kchengYe/human-skill-tree` | `618` | 🔴 **la API dice `NOASSERTION`; el fichero es una REFERENCIA de `1.134 B` a `AGPL-3.0`, no la licencia** | árbol de competencias de K-12 a carrera profesional, `30+` *skills*; útil como ONTOLOGÍA, **no como código a integrar** |

🔴 **`24kchengYe/human-skill-tree` merece la advertencia completa, porque el campo de la API invita
justo al error contrario al que corresponde:** `NOASSERTION` parece «licencia desconocida, habrá que
mirarlo», y al mirarlo resulta ser **la concesión MÁS restrictiva de toda la cohorte nueva**
(`AGPL-3.0`, copyleft de red). **El `AGPL-3.0` completo mide `34.522 B` y `660` líneas** —medido este
mismo pase sobre `HugeCatLab/ChatTutor`—, **frente a los `1.134 B` y `29` líneas de este fichero:
factor `30×`.** ⇒ **Es un AVISO que invoca la licencia («either version 3 or any later version»), no
el texto de la concesión.** 📌 **`80-L4` corrige la dirección de `62-L4` de `technology`:
`NOASSERTION` no apunta a «permisivo», apunta a «indeterminado» — y en este caso lo indeterminado
era lo peor, no lo mejor. Sigue significando «ábrelo», pero NO «ábrelo porque probablemente te
conviene».**

### 🥇🥇 La constante MIT del `p1117` REPLICA FUERA DE MUESTRA: `2` de `2`, exactas al byte

El `p1117` midió que un `LICENSE` MIT pesa **`1.057 B + len(TITULAR)`** y lo verificó en `5` repos de
su propia cohorte. **Este pase la prueba en `2` repos NUEVOS, de otros dueños, encontrados por otro
operador:**

| Repo | Titular en la línea de copyright | `len` | Predicho `1057 + len` | Medido | ¿Exacto? |
|---|---|---|---|---|---|
| `karanb192/algo-sensei` | `Algo Sensei Contributors` | `24` | `1.081 B` | `1.081 B` | 🟢 **sí** |
| `PrepLabsAI/InterviewMentor` | `Pratik Singhal` | `14` | `1.071 B` | `1.071 B` | 🟢 **sí** |

⇒ **`7` de `7` acumulado, y por primera vez con casos que NO se usaron para construir la fórmula.**
📌 **La constante deja de ser un ajuste dentro de muestra y pasa a ser una regla con poder
predictivo: dado el titular, el tamaño del fichero MIT es calculable, y un fichero MIT que NO cumpla
la fórmula está ALTERADO y hay que leerlo entero.**

### Lo que este pase NO encontró, dicho antes de que parezca cobertura

🔴 **`G1118-3`: los `5` agentes del censo con `≥ 100★` que la consulta devolvió como «nuevos» eran
`3`, no más.** `0` filas nuevas habría sido un resultado publicable; `3` lo es igual. **No se rellena.**
🔴 **`G1118-4`: ninguno de los `3` agentes nuevos tiene marcador regional propio** más allá del
proxy de lengua, que esta KB ya midió que NO es la región (`p1050`, `p1051`).

## Pase 81 (`p1119`, 2026-12-21) — 🥇🥇🥇 EL AGENTE EDUCATIVO MÁS ESTRELLADO DEL MUNDO SE RELICENCIÓ DE `AGPL-3.0` A `Apache-2.0` EN UN COMMIT TITULADO «update», Y SU `Apache-2.0` CITA UNA MARCA QUE NO EXISTE

🔒 **Sobre sellado ANTES de la primera búsqueda y de la primera llamada a la API: `8.167 B`,
`sha256_12 c725177bfb80`, `2026-12-21T06:35:34Z`**, copia fuera del repo.

### `G1116-5` CERRADA EN POSITIVO tras SEIS pases mencionándola — y lo que había dentro no era «una alteración»

El `p1118` la dejó escrita por quinta vez con la nota «o se paga en el `p1119` o se declara
RETIRADA». **Se ha pagado, y la predicción `81-P5` —que decía que NO se podía datar— está
REFUTADA por un operador que esta KB tenía delante desde el `p1116`.**

`HKUDS/DeepTutor` (**`68.476★`**, el primero de `topic:ai-tutor` y el repositorio educativo más
estrellado que esta KB ha censado en `81` pases) **tiene exactamente DOS commits sobre `LICENSE`**:

| Commit | Fecha (autor) | Autor | Asunto | `LICENSE` | Qué es |
|---|---|---|---|---|---|
| `fbb0b15c` | `2025-12-28 23:35:55 +0800` | Pancake | `Initial commit` | **`34.523 B` / `661` líneas** | **`AGPL-3.0`** — copyleft de red |
| `06cdc0b8` | **`2026-03-24 18:33:11 +0800`** | Bingxi Zhao (Frank) | **`update`** | **`11.408 B` / `202` líneas** | **`Apache-2.0`** — permisiva |

🥇🥇🥇 **No es una alteración: es un RELICENCIAMIENTO COMPLETO de copyleft de red a permisiva, y el
mensaje del commit dice «update».** **`378` de los `5.132` commits del repositorio son ANTERIORES a
esa fecha.** ⇒ 📌 **`81-L1`: el campo `license.spdx_id` de la API describe el `HEAD` de HOY y NADA
MÁS. Quien bifurcó, copió o vendorizó `DeepTutor` entre el `2025-12-28` y el `2026-03-24` tiene
código `AGPL-3.0` en las manos, y ni la API ni el fichero actual se lo dirán.** Para un encargo esto
no es trivia: **la pregunta de diligencia no es «qué licencia tiene» sino «qué licencia tenía el día
que lo copiamos».**

🔵 **Lo que este pase NO afirma, y se dice:** un relicenciamiento de `AGPL-3.0` a `Apache-2.0`
requiere el consentimiento de todos los titulares de copyright. **Este pase NO ha comprobado si se
obtuvo** —no hay artefacto en el repositorio que lo acredite ni se ha preguntado a los autores— y
por tanto **no se afirma ni que sea válido ni que no lo sea.** Se afirma la FECHA y el CONTENIDO del
cambio, que es lo medido. **Queda como `G1119-1`.**

### 🥇🥇🥇 Y el `Apache-2.0` que puso ese commit NO es el texto canónico: cita «Alarm», una marca que no existe

Medido contra el `Apache-2.0` de `Johnson-Durui/Companion-Space`, de la MISMA cohorte
(**`11.357 B` / `201` líneas**, canónico):

| | Canónico (`Companion-Space`) | `DeepTutor` (`HEAD`) |
|---|---|---|
| Tamaño | **`11.357 B`** | **`11.408 B`** (`+51 B`) |
| Líneas | `201` | `202` (`+1`) |
| Apéndice, frase final | *«We also recommend that a file or class name and description of purpose be included on the same "printed page" as the copyright notice for easier identification within third-party archives.»* | 🔴 *«Please also get an **"Alarm or alarm"** copyright header and make that the reference to the Apache License and the Disclaimer of Warranty (**Alarm** is the umbrella trademark for a collection of Open Source projects).»* |
| Línea de copyright | `Copyright [yyyy] [name of copyright owner]` | `Copyright 2025 Data Intelligence Lab, The University of Hong Kong` |

🔴 **El `diff` tiene exactamente DOS trozos y ninguno más: la frase del apéndice y la línea de
copyright.** Rellenar el marcador `[yyyy] [name of copyright owner]` es práctica NORMAL y no es
hallazgo. **La frase sustituida sí lo es: «Alarm» no es una marca paraguas de ningún proyecto de
código abierto, y la frase no existe en el `Apache-2.0`.**
🔵 **CAUSA NO DETERMINADA, y se declara en vez de inventarse.** La forma —una palabra sustituida de
manera consistente dentro de una sola frase— es compatible con una sustitución de texto automática,
pero **este pase no ha encontrado el artefacto que lo pruebe y por tanto no lo afirma.** Lo medido es
la desviación, su fecha (**entró en `06cdc0b8` y NO se ha tocado en los `9` meses siguientes**: el
blob de `06cdc0b8:LICENSE` y el de `HEAD:LICENSE` miden los dos `11.408 B`) y que
**`api.github.com` sigue diciendo `Apache-2.0`**, porque su clasificador casa el CUERPO y el apéndice
le da igual.

🥇🥇 **Y esto GENERALIZA `P778` de `MIT` a `Apache-2.0`:** el fichero se detecta como ALTERADO **por
el TAMAÑO SOLO** (`11.408 ≠ 11.357`), sin leer una palabra. 📌 **`81-L2`: para toda licencia de
texto fijo existe un tamaño canónico, y el residuo respecto de él mide los bytes insertados.
`Apache-2.0` canónico = `11.357 B`; `MIT` = `1.057 B + len(TITULAR EN BYTES)`;
`AGPL-3.0` ≈ `34.52x B` (`34.523` aquí, `34.522` medido por el `p1118` en `HugeCatLab/ChatTutor`:
**`1 B` de diferencia, que es la primera vez que esta constante se mide en dos repos distintos**).**

### 🥇🥇 `P778` no sólo DETECTA: CUANTIFICA. Y el sobre falló el mecanismo

Se usó la constante `MIT` como DETECTOR (nominación `3` del `p1118`) sobre **`19` ficheros `MIT`
nuevos** de dos cohortes. **Aparecieron `2` incumplidores, y son de naturaleza OPUESTA:**

| Repo | Titular | `len` chars | Predicho | Medido | Residuo | Veredicto tras LEERLO EN BYTES |
|---|---|---|---|---|---|---|
| `github.com/ozerozdas/sprigo` | `Mehmet Özer Özdaş` | `17` | `1.074 B` | `1.077 B` | `+3` | 🟢 **NO está alterado: MI UNIDAD estaba mal.** `Ö`,`Ö`,`ş` son multibyte en UTF-8 ⇒ `len` en BYTES es `20` y `1.057 + 20 = 1.077` **EXACTO** |
| `github.com/olele114/teach-to-learn` | `Matt Pocock` | `11` | `1.068 B` | `1.096 B` | `+28` | 🔴 **ALTERADO DE VERDAD: lleva DOS líneas de copyright**, `Matt Pocock` y `olele114`, y `len("Copyright (c) 2026 olele114\n")` = **`28` EXACTOS** |

🥇🥇🥇 **El residuo no es ruido: es la medida del injerto.** En `teach-to-learn` la fórmula no sólo
dijo «está alterado», dijo **CUÁNTO** y al abrirlo los `28` bytes eran exactamente la línea añadida.
📌 **`81-L3` corrige `P778` en la UNIDAD y lo asciende de regla a INSTRUMENTO: la fórmula es
`1.057 + len(TITULAR.encode("utf-8"))`, y el residuo respecto de ella mide los bytes insertados.
El sobre `81-P3` predijo que el incumplidor aparecería (ACIERTO) y predijo que la causa sería
`CRLF` (🔴 **FALLO**: fue UTF-8 multibyte en un caso y una línea de copyright añadida en el otro).**
🔵 **Acumulado con el `p1117` (`5`) y el `p1118` (`2`): `26` ficheros `MIT`, `25` conformes bajo la
unidad de BYTES y `1` alterado Y DETECTADO. No se declara cerrada:** `26` ficheros producidos casi
todos por el mismo generador (el selector de licencias de GitHub) siguen siendo **una muestra de un
generador, no del mundo** — y por eso `teach-to-learn`, que NO salió de él, es el caso que más vale.

### `80-L4` gana un TERCER caso, y ahora dice algo más preciso que «ábrelo»

`pruettlazaro143-a11y/smc-ai-tutor` (`55★`) sale **`NOASSERTION`** en la API. **Leído en bytes: su
`LICENSE` mide `19.018 B` / `170` líneas y es `Creative Commons Attribution-NonCommercial-ShareAlike
4.0 International`.** 🔴 **`NonCommercial` ⇒ INUTILIZABLE en un encargo de cliente, y la API no lo
dice.**

| Caso | Pase / KB | Qué resultó ser el `NOASSERTION` | Dirección |
|---|---|---|---|
| `Ischca/awesome-agents-md` | `technology` 62 | **CC0 1.0** | lo MÁS permisivo que existe |
| `24kchengYe/human-skill-tree` | `education` `p1118` | referencia a **`AGPL-3.0`** | copyleft de red |
| `pruettlazaro143-a11y/smc-ai-tutor` | **`education` `p1119`** | **CC BY-NC-SA 4.0** | **no comercial** |

📌 **`81-L4` afina `80-L4`: `2` de los `3` casos son licencias de CONTENIDO (Creative Commons), no de
software. La señal de `NOASSERTION` no es «indeterminado» a secas — es «aquí hay un fichero que el
clasificador de GitHub no reconoce PORQUE PROBABLEMENTE NO ES UNA LICENCIA DE SOFTWARE», y en
educación eso es exactamente lo que cabe esperar de un repositorio cargado de material didáctico.**

### Agentes NUEVOS de este pase — `1` fila, y se dice por qué no son más

🔵 **Censo previo medido en código ANTES de buscar: `697` *slugs* distintos ya en `agents/top.md`.**
🔴 **Los `20` primeros de `topic:ai-tutor` están SATURADOS: `0` de `20` son nuevos.** El `p1118` sacó
`3` filas de esa misma cabeza; este pase saca `0`. **`81-P7` predijo `2`–`4` ⇒ FALLO DECLARADO.**
🟢 **Y NO se cambió de operador para rescatar la predicción**, porque la mina `#401` del `p1118` ya
midió que cada operador fabrica un mundo distinto. **Lo que sí se hizo, y se declara: BAJAR EN EL
MISMO OPERADOR, de la posición `20` a la `40`.** A `≥ 100★`, que es la barra del sobre, eso da
**exactamente `1` repositorio nuevo:**

| Agente | Repo | ★ | Licencia (leída en bytes) | Qué hace y para qué sirve en un encargo |
|---|---|---|---|---|
| SmartKBS | `github.com/youufis/SmartKBS` | `138` | 🔴 **`AGPL-3.0`** (`LICENSE` presente en raíz; la API coincide) | base de conocimiento inteligente para centros educativos; **copyleft de red ⇒ NO sirve de punto de partida permisivo para Globant**, sólo como referencia de arquitectura |

🔴 **Una sola fila, y la barra se respeta.** Por debajo de `100★` las posiciones `21`–`40` tienen
`9` repositorios más sin censar (`55★`–`96★`), **y NO se publican como si cumplieran la barra**: se
dejan nombrados en `G1119-2` con su cota de estrellas. **`G1118-3` se paga por el método, no por el
número.**

## Pase 82 (`p1120`, 2026-12-21) — 🥇🥇🥇 LA SATURACIÓN DEL CENSO NO ES DEL MUNDO, ES DEL *TOPIC*: `0` AGENTES NUEVOS EN LOS `40` PRIMEROS DE `topic:ai-tutor` Y `5` EN CUANTO SE CAMBIA DE OPERADOR

🔵 **Censo previo medido EN CÓDIGO antes de buscar: `700` *slugs* distintos ya en este fichero.**

🔴 **El `p1119` midió `0` de `20` nuevos en la cabeza de `topic:ai-tutor` y lo llamó «primera señal
MEDIDA de saturación del censo de agentes». Este pase bajó a las posiciones `21`–`40` del MISMO
operador y la señal se confirma y se agrava: `0` de `40` por encima de la barra de `100★`.** Los `8`
que quedan sin censar están todos por debajo (`51★`–`96★`) y son exactamente los nombrados en
`G1119-2`, de modo que la laguna se cierra sin añadir una sola fila inventada.

🥇🥇🥇 **Y aquí está el hallazgo, porque la conclusión del `p1119` era DEMASIADO FUERTE.** La unión de
otros `7` operadores de la misma familia (`topic:ai-education`, `topic:education-ai`,
`topic:ai-teacher`, `topic:tutoring-agent`, `topic:lms topic:ai`, `topic:grading ai`,
`topic:ai-agent topic:education`) da **`10` candidatos nuevos por encima de `100★`**, de los cuales
**`5` son educación de verdad.** ⇒ 📌 **`82-L1`: «el censo está saturado» no es un enunciado sobre el
mundo, es un enunciado sobre el PAR (mundo, OPERADOR). `topic:ai-tutor` está agotado; el plano NO lo
está. Extiende la mina `#401` del `p1118` con el primer caso en que el operador agotado y el operador
fértil son de la MISMA familia.**

🔴 **CONTAMINACIÓN DECLARADA Y MEDIDA, no estimada: `5` de los `10` candidatos no son educación** —
`SWE-agent/SWE-agent` (`21.010★`, agente de *issues* de código), `edmozley/freeitsm` (`149★`, ITSM),
`pguso/agents-from-scratch` (`1.096★`, tutorial de arquitectura), `ystemsrx/sql-to-ER` (`196★`,
conversor SQL→ER) y `brycewang-stanford/Auto-Empirical-Research-Skills` (`5.663★`, metodología de
investigación empírica, que es academia pero no entrega docente). **Tasa de contaminación del
operador ampliado: `50 %`. Se publica el número, no la impresión.**

### Agentes NUEVOS de este pase — `5` filas, todas con la licencia LEÍDA EN BYTES

| Agente | Repo | ★ | Licencia (leída en bytes) | Región | Qué hace y para qué sirve en un encargo |
|---|---|---|---|---|---|
| moodle-ai-skill-navigator | `github.com/Berserk-hub150/moodle-ai-skill-navigator` | `281` | 🔴 **`GPL-3.0`** (`LICENSE`, **`35.153 B`**, con BOM UTF-8) | EMEA | *plugin* de Moodle en PHP: tutoría, cuestionarios, mapas mentales y RAG sobre el material del curso. **El único de los cinco que se enchufa a un LMS que Globant ya despliega**; copyleft ⇒ sirve de referencia de integración, no de base propietaria |
| PhysicsOS | `github.com/122-syf-wcy/PhysicsOS` | `296` | 🟢 **`Apache-2.0`** (`LICENSE`, **`11.356 B`**, canónica exacta) | APAC | agente de física de secundaria que combina comprensión del enunciado con un motor físico y convierte el proceso abstracto en escena interactiva. **Permisivo y con apéndice intacto ⇒ punto de partida real** |
| stardust-agent | `github.com/cuic19053-hue/stardust-agent` | `190` | 🟢 **`MIT`** (`LICENSE`, **`1.070 B`** = `1.057 + 13`) | APAC | banco de trabajo para material de convocatorias universitarias (`35` escenarios): lee la convocatoria, localiza el fundamento textual, redacta por capítulos y exporta Word editable. **Patrón de «documento con fundamento citado» reutilizable fuera de educación** |
| learnhouse | `github.com/learnhouse/learnhouse` | `2.558` | 🔴 **`AGPL-3.0`** (`LICENSE`, **`34.523 B`**) | EMEA | plataforma de aprendizaje de nueva generación en Python. **Copyleft de red ⇒ NO sirve de base para un SaaS de cliente** |
| Wisepen | `github.com/Oriole-FDU/Wisepen` | `126` | 🔴 **`BUSL-1.1`** — **NO ES CÓDIGO ABIERTO** (`LICENSE`, `4.539 B`) | APAC | plataforma de conocimiento y colaboración de agentes para docencia e investigación (equipo Oriole, Universidad Fudan) | 

🔴🔴 **TITULAR DE LICENCIA DEL PASE, Y ES COMPROBABLE EN UN SOLO CAMPO: `Oriole-FDU/Wisepen` se
describe a sí mismo como «Open-source platform for education and research» en su propio campo
`description` de GitHub, y el fichero que sirve es una `Business Source License 1.1`.** Medido en
bytes: `Licensor: Fudan University Oriole Team and WisePen contributors`, **`Additional Use Grant:
You may make non-production use of the Licensed Work`**, restricción explícita de **«Any commercial
or revenue-generating production use»**, y `Change License: Apache License, Version 2.0` a **cuatro
años** de cada versión. ⇒ 📌 **`82-L2` EXTIENDE `81-L4` A LA TERCERA DIRECCIÓN: `NOASSERTION` ya
apuntó a lo MÁS permisivo que existe (`CC0`, `technology` `p1119`) y a licencias de CONTENIDO
(`CC BY-NC-SA`, `education` `p1119`); hoy apunta a **source-available que NO es código abierto**. El
indicador no tiene signo en NINGÚN sentido, y la palabra «open-source» en la descripción de un
repositorio NO es un dato de licencia: es *marketing* que el clasificador no lee.**

🟢 **Para un encargo, el número que importa: de los `5` agentes nuevos, `2` son permisivos
(`Apache-2.0` y `MIT`), `2` son copyleft (`GPL-3.0` y `AGPL-3.0`) y `1` no es código abierto.
`40 %` utilizable como punto de partida — y eso se sabe por haber leído cinco ficheros, no cinco
insignias.**

### 🔴 CORRECCIÓN AL PROPIO CENSO: tres filas de esta KB dicen `AGPL-3.0` donde el título dice `GPL-3.0`

🥇🥇🥇 **El clasificador de concesión que esta KB venía usando casa el NOMBRE de la licencia en
cualquier posición del fichero. El cuerpo canónico de `GPL-3.0` CITA a la AGPL por su nombre en su
sección 13 («Use with the GNU Affero General Public License»).** ⇒ **cualquier `GPL-3.0` íntegro se
clasifica como `AGPL-3.0`.** Medido sobre bytes servidos: `plastic-labs/tutor-gpt` (`35.149 B`),
`GibbonEdu/core`, `Lumieducation/H5P-Nodejs-library` y `OS4ED/openSIS-Classic` salen **`GPL-3.0`**
leídos por TÍTULO, no `AGPL-3.0`. **La diferencia no es cosmética: `AGPL` obliga sobre el uso en RED
y `GPL` no, que es exactamente la pregunta que un encargo SaaS hace primero.**
🔴 **Y el defecto es simétrico: mi propio `grep -c 'AFFERO'` sobre ese mismo fichero devolvió `0`,
porque el texto dice `Affero` y el `grep` iba sensible a la caja. DOS instrumentos equivocados en
DIRECCIONES OPUESTAS sobre EL MISMO fichero.** Mina `#409`, con control negativo en rojo en
`compose/code/p1120-grant-time-series/test_gate.py` (asertos `N1`, `N1b`, `N1c`, `N2`, `N2b`).

## Pase 83 (`p1121`, 2026-12-21) — 🥇🥇🥇 CAMBIAR DE OPERADOR NO ENCUENTRA AGENTES NUEVOS: SUBE LA CONTAMINACIÓN. `8` PIERNAS, `232` FILAS, `51` NO POSEÍDAS Y `0` AGENTES EDUCATIVOS VIABLES — Y EL `p1120` LEYÓ SU PROPIA TASA DE CONTAMINACIÓN COMO DESCUBRIMIENTO

🔵 **Contexto que este pase declara ANTES de nada: el `p1120` cerró su ingesta a las `08:10:25Z` de
HOY (`9fdeb2e`) y NO adelantó el puntero de la flota. Este pase arranca a las `08:32Z`, 22 minutos
después, y el disparador lo manda otra vez a `education` porque `rotation.json` sigue en `next: 8`,
no porque `education` lo necesite.** Es la decimoséptima parada consecutiva y el tercer pase que
mide **el mismo commit** `519eb1f`. Sobre `compose/predicciones_p1121.md` **SELLADO antes de la
primera búsqueda web y de la primera llamada a la API** (`6.879 B`, `sha256₁₂ d2120c727b5e`,
`2026-12-21T08:36:48Z`).

### El hallazgo central — el `82-L1` se INVIERTE, no se confirma

El `p1120` midió `0` agentes nuevos en los `40` primeros de `topic:ai-tutor` y `5` en cuanto cambió
de operador, y concluyó que **«la saturación es del *topic*, no del mundo»**. Este pase corrió
**ocho** piernas de operador sobre el mismo plano y clasificó **cada fila no poseída una por una**:

| Pierna | Operador | Filas | No poseídas | De ellas, agentes educativos | Clase de la contaminación |
|---|---|---|---|---|---|
| A | `topic:ai-tutor` (top 30 ★) | 30 | **0** | 0 | — (limpia) |
| F | `topic:ai-tutor stars:>50` | 40 | **0** | 0 | — (limpia) |
| H | `tutoring agent in:name,description stars:>50` | 6 | **0** | 0 | — (limpia, y sólo hay 6 en el mundo) |
| B | `topic:education topic:ai-agent` | 30 | 4 | **0** | *benchmark* de seguridad, *jailbreak* de prompts, CRM, asistente genérico |
| C | `topic:intelligent-tutoring-system` | 30 | 5 | **5** | educación REAL, pero `1`–`3 ★`: suelo de ruido |
| D | `topic:education stars:>100` | 40 | 17 | **0** | «enseña a programar» — `Learn-Vim`, `30-seconds-of-css`, `raspberry-pi-os`, `hacker101` |
| E | `ai tutor in:name,description stars:>100` | 40 | 18 | **0** | 🔴 **HOMÓGRAFO: `18` de `18` son `tutorial`, no `tutor`** |
| G | `topic:e-learning stars:>100` | 16 | 7 | **0** | clones de web de cursos y placas de insignias |
| **Σ** | **8 operadores** | **232** | **51** | **5** | — |

⇒ 📌 **`83-L1`: cambiar de operador NO sube el rendimiento de agentes educativos reales por encima
de cero — sube la CONTAMINACIÓN. De `51` filas no poseídas, `46` no son agentes educativos en
absoluto y las `5` que sí lo son están en `1`–`3 ★`. Y lo que es peor para el método del `p1120`:
las TRES piernas que devuelven `0` no poseídas son exactamente las TRES piernas LIMPIAS — las
únicas cuyas filas son todas agentes educativos de verdad. El `0` de `topic:ai-tutor` no es la
ceguera del operador: es la lectura HONESTA del mundo en la línea de viabilidad. Un censo que
cuente el rendimiento de un cambio de operador como descubrimiento está midiendo su propia tasa
de contaminación.**

🔴 **MINA `#414`, la más cara del pase y la que el propio disparador ordena.** El operador en prosa
libre `ai tutor` casa **`tutorial`** porque `tutor` es prefijo de `tutorial`: `Tensorflow-Tutorial`
(`4.328 ★`), `airflow-tutorial` (`978 ★`), `stable-diffusion-tutorial` (`1.700 ★`),
`Vitis-AI-Tutorials` (`521 ★`)… **`18` de `18` no poseídas de la pierna E son tutoriales y NINGUNA
es un tutor.** El disparador manda buscar en prosa; la prosa, sobre este plano, es el peor
instrumento que existe.

🔴 **MINA `#413`: `topic:education` no quiere decir «software para el sector educativo», quiere
decir «material que enseña».** `17` de `40` no poseídas, hasta `37.789 ★`
(`FreeCodeCampChina/freecodecamp.cn`), y **`0` son software de sector.** **MINA `#415`:
`topic:e-learning` devuelve clones de Udemy en Laravel. MINA `#416`: añadir `topic:ai-agent` a
`topic:education` trae un *jailbreak* de GigaChat y un CRM. MINA `#417`: `topic:intelligent-
tutoring-system` es el único operador sucio que trae educación de verdad, y la trae a `1`–`3 ★`.**
**MINA `#418` y `#419` salen LIMPIAS y por eso dan `0`.** **MINA `#420`: `gh api repos/{o}/{r}`
sobre repos fuera de ámbito devuelve el MISMO cuerpo de rechazo con `exit 0` para el vivo
(`HKUDS/DeepTutor`) y para el inventado (`gmilano/repo-inventado-control-1121`) — reproducción, no
hallazgo nuevo.** Serie de ruido LOCAL: uso **`#413`–`#420`**, siguiente libre **`#421`**;
⚠️ **`#408` quedó SIN USAR por el `p1120` pese a declararlo «siguiente libre» — se declara el hueco
y NO se rellena.** `noise_series_next` compartida: **400, INTACTA.**

### 🥇🥇 El segundo hallazgo: la diversidad REGIONAL vive en el suelo de ruido

Las `5` no poseídas que **sí** son tutores educativos están todas por debajo de `3 ★` — y son las
únicas filas no-APAC-dominantes que este plano ha producido en código:

| Agente | Repo | Licencia (SPDX) | ★ | Región | Qué es, medido en su propia descripción |
|---|---|---|---|---|---|
| `obi-tutor` | https://github.com/MariaCarolinass/obi-tutor | **GPL-3.0** (`LICENSE`, `35.149 B`, `sha256₁₂ 3972dc9744f6`, 1.ª línea `GNU GENERAL PUBLIC LICENSE`) | 2 | **LATAM** | Sistema tutor inteligente «Olimpio» que enseña fundamentos de Python a 1.º y 2.º de *Ensino Médio* con desafíos de la **OBI** (Olimpíada Brasileira de Informática); descripción en portugués |
| `RobotLearnLab` | https://github.com/yuzhang-zhong/RobotLearnLab | **MIT** | 3 | **APAC** | Tutor de *example-tracing* **sobre CTAT** para diagnóstico de caídas de robot humanoide; descripción bilingüe chino/inglés |
| `jee-ai-tutor` | https://github.com/goelanmol124/jee-ai-tutor | 🔴 **NONE** (sin concesión) | 1 | **APAC** | Tutor adaptativo para **IIT JEE** (India): grafo de conceptos, *knowledge tracing*, selector 80/20, diagnóstico paso a paso de desarrollo manuscrito |
| `rabbithole` | https://github.com/rabbithole-school/rabbithole | 🔴 **NOASSERTION → «All rights reserved»** (`LICENSE`, `773 B`, `sha256₁₂ c381633ae825`) | 1 | **North America** | Tutor socrático **en uso diario en un colegio K–8 de Honolulu**, con el profesor dirigiéndolo en vivo; su propia descripción dice *«Source-available»* |
| `EduLeap` | https://github.com/Tarak-D/EduLeap | 🔴 **NONE** (sin concesión) | 1 | **Global** | Plataforma de tutoría personalizada que se adapta a lagunas y ritmo del alumno; sin señal regional |

⇒ 📌 **`83-L2`: en el plano del agente educativo la diversidad regional está INVERSAMENTE
correlacionada con las estrellas. La cabeza del censo (`DeepTutor` `68.495 ★`, `OpenMAIC`
`48.308 ★`) es APAC y ya está poseída; el suelo de `1`–`3 ★` contiene el ÚNICO agente educativo
de origen LATAM que esta KB ha visto en CÓDIGO y el ÚNICO tutor desplegado en un colegio
norteamericano real. Un censo con umbral de viabilidad por encima de `~50 ★` es estructuralmente
ciego a LATAM y a la NA de aula. El `p1120` descartó esas filas como «ruido» y mi propio sobre
`83-P3` razonaba igual: los dos nos equivocábamos por la misma razón.**

⚠️ **Y la consecuencia comercial se dice sin adornarla: `4` de las `5` NO son adoptables.**
`GPL-3.0` contamina, `NONE` no concede nada y `NOASSERTION → All rights reserved` es lo contrario
de abierto. **El valor de estas filas es de INTELIGENCIA (dónde está la demanda regional), no de
reutilización.** Ninguna entra en la estantería recomendada de esta KB.

### 🥇 Tercer hallazgo: `NOASSERTION` ya cubre el eje ENTERO, de `CC0` a «All rights reserved»

`rabbithole-school/rabbithole` sale `NOASSERTION` en la API y su fichero, **leído byte a byte**,
empieza por `Copyright (c) 2026. All rights reserved.` en `773 B`. Con lo ya medido en esta KB
(`CaviraOSS/PageLM` = licencia propia no comercial; `xiaoyang111222/cn-math-taxonomy` = `CC BY-NC
4.0`) y lo traído de `technology` `p62` (`Ischca/awesome-agents-md` = **`CC0-1.0`, la concesión más
permisiva que existe**):

⇒ 📌 **`83-L3`: `NOASSERTION` abarca ahora el eje COMPLETO de permisividad — `CC0-1.0` en un
extremo y «All rights reserved» en el otro — luego transporta EXACTAMENTE CERO bits sobre si algo
es adoptable, y sólo se resuelve leyendo el fichero. Nótese además cuál es la fuente honesta:
`rabbithole` se autodescribe «Source-available» en su propia descripción. El que no informa no es
el autor: es el campo SPDX.**

### Re-medición de anclas — `17` de `17` vivas, y `83-P13` FALLA

Instrumento: `git ls-remote --exit-code` para vida (control negativo
`gmilano/repo-inventado-control-1121` = **DEAD**, `3` de `3` intentos) y
`gh api -X GET search/repositories -f q='repo:OWNER/NAME'` para las cifras (control negativo =
**HTTP `422`**, control positivo `gmilano/education-kb` = `total_count 1`).

| Ancla | ★ ahora | SPDX | Último *push* | Δ vs. última cifra publicada aquí |
|---|---|---|---|---|
| `HKUDS/DeepTutor` | **68.495** | `Apache-2.0` | 2026-12-20 | `68.451` → **+44** |
| `THU-MAIC/OpenMAIC` | **48.308** | `MIT` | 2026-12-21 | `48.173` → **+135** |
| `amosblomqvist/learnharness` | **18.691** | `AGPL-3.0` | 2026-12-20 | fila viva aún en `10.803` (del `p938`) → **+72,9 %, celda OBSOLETA** |
| `patchy631/ai-engineering-hub` | **42.480** | `MIT` | 2026-11-01 | — |
| `xiaoyang111222/cn-math-taxonomy` | **11.368** | `NOASSERTION` | 2026-12-21 | fila viva aún en `8.798` (del `p938`) → **+29,2 %, celda OBSOLETA** |
| `openedx/openedx-platform` | **8.272** | `AGPL-3.0` | 2026-12-21 | sin `422` este barrido |
| `withmarbleapp/os-taxonomy` | **7.899** | `ODbL-1.0` | 2026-11-30 | `7.896` → **+3** |
| `CaviraOSS/PageLM` | **2.091** | `NOASSERTION` | 2026-12-20 | — |
| `Nutlope/llamatutor` | **2.056** | 🔴 `NONE` | 2026-10-23 | `2.054`/`2.055` → **+1/+2; la celda «ausencia PROBADA» AGUANTA** |
| `chadyi/StudyOnTV` | **2.015** | `NOASSERTION` | 2026-12-21 | `1.779` → **+236** |
| `GarethManning/education-agent-skills` | **1.171** | `NOASSERTION` | 2026-12-05 | `1.170` → **+1** |
| `molly554/whiteboard-ai-tutor` | **641** | `MIT` | 2026-12-18 | — |
| `Li-Evan/BloomTutor` | **383** | `MIT` | 2026-12-02 | — |
| `CAHLR/OATutor` | **293** | `MIT` | 2026-12-20 | `293` → **0** |
| `Berserk-hub150/moodle-ai-skill-navigator` | **281** | `GPL-3.0` | 2026-12-16 | `280` → **+1** |
| `gnmyt/Quizzle` | **37** | `MIT` | **2026-05-06** | `37` → **0**, séptimo mes y medio quieto |
| `kad-xyz/spbstu-mcp` | **8** | `MIT` | 2026-12-14 | `8` → **0**, el declive `19→10→8` se ha DETENIDO |

🔴 **`83-P13` ES UN FALLO DECLARADO, Y LA CAUSA ES MEJOR QUE LA PREDICCIÓN.** Predije que, al correr
a 22–40 minutos del `p1120`, **`≥8` de `~12` anclas estarían iguales o en `±1`.** Medido: de las
`5` anclas con cifra previa fiable y comparable, **sólo `2` caen en `±1`** (`OATutor` `0`,
`education-agent-skills` `+1`) y dos se movieron materialmente en **≈40 minutos** (`DeepTutor`
`+44`, `OpenMAIC` `+135`). ⇒ 📌 **`83-L5`: «apenas se ha movido» NO es propiedad del INTERVALO, es
propiedad del TAMAÑO. A `48.000 ★` el plano crece a ~`3 ★`/minuto y una cifra transportada caduca
en una hora; a `293 ★` es estable durante semanas. Esto sustituye la formulación de `T77` («cuanto
más rápido crece, más por DEBAJO yerra la cifra transportada») por una cuantificada: el error de
una celda crece con `★ × Δt`, no con `Δt`.**

🔴 **Y la consecuencia inmediata: DOS celdas vivas de esta tabla están OBSOLETAS por más del 29 %**
(`learnharness` `10.803` vs `18.691`; `cn-math-taxonomy` `8.798` vs `11.368`), ambas heredadas del
`p938` y **nunca refrescadas en los 182 pases posteriores pese a que el ancla se re-mide cada
pase.** El defecto no es de medición, es de ESCRITURA: se mide el ancla y se anota en la sección
nueva sin corregir la fila vieja. Se declara; no se reescribe la fila histórica porque las filas de
pases anteriores son registro, pero **la obligación nace: `OB-76` — toda ancla re-medida cuyo valor
difiera `>10 %` de la celda viva más reciente se anota EXPLÍCITAMENTE como celda obsoleta, con
ambas cifras.**

### Las cuatro piernas en prosa inglesa que el disparador ordena — `83-P1` y `83-P2`, ACIERTO

🔴 **CERO repositorios educativos no poseídos, por cuadragésimo-séptimo pase consecutivo.** Los
ocho nombres que devolvieron las piernas globales **ya estaban en esta estantería**, con `16` a
`928` menciones cada uno: `GarethManning/education-agent-skills` (295), `Nutlope/llamatutor` (84),
`TapXWorld/ChinaTextbook` (88), `microsoft/generative-ai-for-beginners` (96),
`microsoft/AI-For-Beginners` (16), `HKUDS/DeepTutor` (928), `amosblomqvist/learnharness` (63),
`Berserk-hub/moodle-ai-skill-navigator` (19). El resto fue listículo genérico de agentes
(`dev.to`, `nocobase`, `geekflare`, `gumloop`, `toolradar`) sin una sola fila educativa.

⚠️ **Y se reproduce un defecto de TERCERO que esta KB ya tenía fichado: la pierna de *GitHub
trending* volvió a entregar `Berserk-hub/moodle-ai-skill-navigator` — dueño EQUIVOCADO.** Medido:
ese *slug* da **DEAD** en `3` de `3` intentos de `ls-remote`, mientras que el real,
`Berserk-hub150/moodle-ai-skill-navigator`, da **ALIVE** (`281 ★`, `GPL-3.0`). **El agregador
(Trendshift) sigue publicando el dueño mal más de veinte pases después de que esta KB lo
documentara**, y la búsqueda web lo relaya sin corregirlo.

## Pase 84 (`p1122`, 2026-12-21) — 🥇🥇🥇 `G1121-1` CERRADA: LOS `4` BYTES SON UN BOM INVISIBLE DE `3 B` MÁS UN SALTO DE LÍNEA, Y ESTA KB YA TENÍA ESCRITA UNA EXPLICACIÓN DE `4 B` QUE ENCAJA EN MAGNITUD Y ES FALSA EN MECANISMO

**Instrumentos de este pase, con control negativo, medidos ANTES de sellar el sobre y
re-medidos al cerrarlo:** `curl -sI` —el que el disparador ordena— devuelve **`403 Forbidden`
tanto para `moodle/moodle` (vivo) como para `gmilano/control-inventado-84b` (inventado)**, igual
que a `HKUDS/DeepTutor` y a `gmilano/repo-inventado-control-1122` al abrir. **Cuarta medición
consecutiva con CERO bits discriminantes, y la dirección del fallo vuelve a ser CONSERVADORA**
(el `p1120` midió `403`/`403`, el `p1121` midió `200`/`200`, este vuelve a `403`/`403`).
🟢 **Ninguna URL de este pase se verificó con `curl -sI`, y se dice por qué.** El que discrimina es
`git ls-remote --exit-code`: **`13` de `13` ALIVE y `2` de `2` controles inventados DEAD.** Cifras
y licencias por `gh api -X GET search/repositories -f q='repo:O/N'`, **control negativo HTTP `422`,
control positivo `total_count 1`.**

### Censo de anclas re-medido ENTERO este pase (`10` filas, todas verificadas)

| Agente / artefacto | Repo | Licencia (API) | ★ (`p1122`) | Último *push* | Región | Qué es |
|---|---|---|---|---|---|---|
| **DeepTutor** | https://github.com/HKUDS/DeepTutor | `Apache-2.0` | `68.508` | 2026-12-21 | APAC | Tutoría personalizada «de por vida»; **cabeza del plano educativo mundial** |
| **OpenMAIC** | https://github.com/THU-MAIC/OpenMAIC | `MIT` | `48.322` | 2026-12-21 | APAC | Pila docente multiagente de Tsinghua; **la concesión más reutilizable del tramo alto** |
| **learnharness** | https://github.com/amosblomqvist/learnharness | ⚠️ `AGPL-3.0` | `18.695` | 2026-12-20 | EMEA | Arnés de evaluación de aprendizaje. ⚠️ **Copyleft de red: inservible en producto cerrado** |
| **Open edX** | https://github.com/openedx/openedx-platform | ⚠️ `AGPL-3.0` | `8.272` | 2026-12-21 | NA | Plataforma LMS de referencia; **no es permisiva** |
| **PageLM** | https://github.com/CaviraOSS/PageLM | 🔴 `NOASSERTION` | `2.091` | 2026-12-20 | Global | Apuntes/cuestionarios desde documentos; **concesión sin resolver por la API** |
| **education-agent-skills** | https://github.com/GarethManning/education-agent-skills | 🔴 `NOASSERTION` (= `CC BY-SA 4.0`) | `1.171` | 2026-12-05 | Global | `165` «*skills*» para docentes — **no es software y es ShareAlike** |
| **tutor-gpt** | https://github.com/plastic-labs/tutor-gpt | ⚠️ `GPL-3.0` | `938` | 2026-02-20 | NA | Tutor socrático. **Cuerpo de licencia canónico de este pase (`35.149 B`)** |
| **whiteboard-ai-tutor** | https://github.com/molly554/whiteboard-ai-tutor | `MIT` | `641` | 2026-12-18 | Global | Tutor sobre pizarra; **permisivo y vivo** |
| **OATutor** | https://github.com/CAHLR/OATutor | `MIT` | `293` | 2026-12-20 | NA | Tutor adaptativo de Berkeley (CAHLR); **el permisivo con pedigrí académico** |
| **moodle-ai-skill-navigator** | https://github.com/Berserk-hub150/moodle-ai-skill-navigator | ⚠️ `GPL-3.0` | `281` | 2026-12-16 | Global | *Plugin* Moodle. **Su `LICENSE` lleva BOM y es el sujeto de `G1121-1`** |

🔴 **Las cuatro piernas EN PROSA INGLESA que el disparador ordena volvieron a rendir CERO
repositorios educativos no poseídos ya por esta KB — cuadragésimo OCTAVO pase consecutivo.**
Devolvieron, otra vez: `DeepTutor`, `GarethManning/education-agent-skills` (**que ya está en esta
tabla desde hace pases, en la línea `575`, con su `CC BY-SA 4.0` ya leída**), `Nutlope/llamatutor`,
`microsoft/generative-ai-for-beginners`, `microsoft/AI-For-Beginners`, `OpenEduCat`, y marcos de
agente de propósito general (`OpenHands`, `Ollama`, `Pydantic AI`, `Dify`, `Langflow`) que **no son
artefactos educativos**. ⇒ **`84-P1` y `84-P2` ACERTADAS, y `84-P2` acierta con dato: el único
nombre que parecía nuevo ya estaba en la estantería, y bastó un `grep` de la propia KB para verlo
antes de gastar una sola llamada a la API.**

### 🥇🥇🥇 `G1121-1` PAGADA — y la causa NO es la que esta KB ya tenía escrita

El `p1121` dejó **`4` bytes sin explicar** entre dos cuerpos `GPL-3.0` (`35.153` vs `35.149 B`) y
**se negó a afirmar la causa sin medirla**. Medida ahora, con los dos árboles **clonados en somero
y leídos por bytes**:

| Qué | `A` = `moodle-ai-skill-navigator` | `B` = `tutor-gpt` |
|---|---|---|
| Bytes | `35.153` | `35.149` |
| `sha256₁₂` crudo | `ebdc0e5b7005` | `3972dc9744f6` |
| BOM UTF-8 (`ef bb bf`) | 🔴 **SÍ** | **no** |
| CRLF | `0` | `0` |
| Líneas con espacio final | `0` | `0` |
| Palabras (`wc -w`) | `5.644` | `5.644` |
| **Tras quitar BOM + línea en blanco final** | **`35.149 B` · `3972dc9744f6`** | **`35.149 B` · `3972dc9744f6`** |

⇒ 🟢 **Los `4` bytes son `3` de BOM invisible más `1` de salto de línea final sobrante. Cero
diferencia de contenido normativo: normalizados, los dos ficheros son EL MISMO fichero.**
⇒ **`84-P6` ACERTADA** (mismo conteo de palabras, la diferencia es de formato).
🟡 **`84-P7` PARCIAL y la mitad fallada se dice: predije «finales de línea o newline final, NO
espacios intermedios». El salto de línea final SÍ está, pero `3` de los `4` bytes son un **BOM**, y
el BOM no lo nombré. Acierto en la familia, fallo en el mecanismo dominante.**

🔴🔴 **Y aquí está el hallazgo que vale más que la laguna: esta KB YA TENÍA ESCRITA una explicación
de `4` bytes, y transplantarla habría sido un error.** `agents/top.md` línea `3039`, para **otro**
par, dice «**`4 B` de `https` + deriva de URL**». Medido este pase: **`https://` aparece `4` veces
en AMBOS ficheros y `http://` `0` veces en ambos** ⇒ la cuenta de `https` es **idéntica en los dos
lados y no puede explicar ningún delta**. **La magnitud encaja (`4 B` ↔ `4` × `https://`) por pura
coincidencia aritmética; el mecanismo no encaja en absoluto.**
⇒ 📌 **`84-L1`: lo que encuentras escrito en tu propia KB es una HIPÓTESIS, no una medición, salvo
que venga con su instrumento. `66-L3` manda hacer `grep` de la KB antes de nominar una búsqueda —
y acierta, porque el `grep` ahorró el pase entero en `84-P1`—; `84-L1` es su corolario obligatorio:
lo hallado se vuelve a medir antes de citarse. Un delta de bytes está EXPLICADO sólo cuando una
normalización NOMBRADA y REVERSIBLE deja los dos cuerpos byte a byte iguales.**

🟢 **Puerta escrita Y EJECUTADA** (convención propia de esta KB): `compose/code/gpl3-bom-delta/`
(`gate.py`, `test_gate.py`, `README.md`), **`9` de `9` asertos en verde** más una corrida contra los
dos ficheros reales (`explained: true`, `bom: [true, false]`, `words: [5644, 5644]`).

🥇 **Hallazgo de 2.º orden, cazado por un aserto en ROJO de mi propia puerta y CONSERVADO en ella:**
la primera versión de `word_count()` contaba sobre bytes crudos y declaró que los dos cuerpos
**diferían** en palabras, contradiciendo a `wc -w`, que los da **iguales**. **Causa: `wc -w` en
locale UTF-8 trata `U+FEFF` como espacio en blanco y `bytes.split()` no tiene esa noción**, así que
pega el BOM a la primera palabra: `5.645` contra `5.644`, **mismos ficheros**. ⇒ 📌 **`84-L2`: el
«conteo de palabras» de un fichero es propiedad del par (fichero, OPERADOR), no del fichero —
tercera forma de medida que esta KB ve partirse por el operador, tras el orden (`62-L2`) y la
vida/tamaño (`83`).** El caso vive en `test_C1` en vez de haberse borrado.

🔴 **RESULTADO NEGATIVO QUE MATA LA VENTA FÁCIL, Y SE PUBLICA IGUAL:** la conclusión apetecible era
«un BOM invisible rompe la identificación automática de licencia y así nacen los `NOASSERTION`».
**Se comprobó y es FALSA:** `moodle-ai-skill-navigator` sale **`GPL-3.0` limpio** en la API **pese
al BOM**. Los `NOASSERTION` de este plano (`PageLM`, `education-agent-skills`) vienen de
**licencias no-software o no casadas**, no de bytes invisibles. **El detector de GitHub normaliza
el BOM; mi puerta tuvo que aprender a hacerlo, él ya sabía.**

## Pase 85 (`p1123`, 2026-12-21) — 🥇🥇🥇 CERO AGENTES NUEVOS POR DECIMONOVENO PASE, Y ESTA VEZ EL CERO VIENE CON SU PROPIA PRUEBA: LOS `8` NOMBRES DEVUELTOS TENÍAN YA ENTRE `31` Y `189` FICHEROS EN ESTA KB

🔵 **Las dos piernas de agentes del disparador** (`top open source AI agents education 2026 github
MIT` y `github trending education AI 2026`) **devolvieron `8` nombres identificables. Los `8` ya
estaban aquí.** Medido con `grep -ril` ANTES de llamar a la API, que es el orden que manda la receta
`P794` de esta KB:

| Nombre devuelto por la pierna | Ficheros de esta KB que ya lo mencionan |
|---|---|
| `DeepTutor` | `189` |
| `education-agent-skills` | `101` |
| `moodle-ai-skill-navigator` | `39` |
| `ai-engineering-hub` | `38` |
| `AI-For-Beginners` | `37` |
| `llamatutor` | `34` |
| `generative-ai-for-beginners` | `32` |
| `ChinaTextbook` | `31` |

⇒ 🔴 **`85-P3` ACIERTO: cero agentes educativos nuevos, vivos y permisivos. Decimonoveno pase.**
🔵 **El cero es de SATURACIÓN DE PIERNA, no del mundo, y la diferencia importa para la venta:** no
se afirma que no existan agentes educativos nuevos, se afirma que **estas dos consultas ya no los
encuentran**, cosa que el `p1120` y el `p1121` midieron por otra vía (cambiar de operador sube la
contaminación en vez de descubrir).

### Las filas que este pase SÍ verifica de cero, con bytes

Sólo se publican filas con *slug* resuelto, vida por `git ls-remote --exit-code`, cifras por
`gh api search/repositories` y concesión leída del árbol clonado. **Son `3`, y se dice que son `3`.**

| Agente | Repo | Concesión REAL (leída) | ★ / `pushed_at` | Qué hace y qué limita |
|---|---|---|---|---|
| **DeepTutor** | https://github.com/HKUDS/DeepTutor | `Apache-2.0` (API; relicenciado desde `AGPL-3.0`, fichado en el `p1119`) | `68.519` / `2026-12-21` | Tutoría personalizada de por vida (HKUDS). 🟢 **El agente educativo más estrellado del mundo y permisivo.** ⚠️ `321 MB` de árbol: clonar `--depth 1` o no clonar |
| **education-agent-skills** | https://github.com/GarethManning/education-agent-skills | 🔴 **`CC BY-SA 4.0`** — `LICENSE` de `1.230 B`, `sha256₁₂ f952182df4eb`, sin BOM | `1.171` / `2026-12-05` | **`503` ficheros `SKILL.md`** (medido con `find`, no los «165» que dicen las fuentes) para docentes y dirección escolar. 🔴 ***ShareAlike*: todo paquete derivado se publica bajo la misma licencia.** 🔴 El fichero se autodenomina *«human-readable notice»* y remite los términos operativos a `creativecommons.org/…/legalcode` ⇒ **es un PUNTERO, no una concesión** |
| **moodle-ai-skill-navigator** | https://github.com/Berserk-hub150/moodle-ai-skill-navigator | `GPL-3.0` — cuerpo canónico reproducido al byte (`35.149 B` / `3972dc9744f6` tras quitar BOM y **exactamente un** salto final; crudo `35.153 B` / `ebdc0e5b7005`) | `281` / `2026-12-16` | *Plugin* de Moodle: tutoría, cuestionarios, mapas mentales y RAG sobre materiales del curso. 🔴 **Copyleft: vive DENTRO del proceso Moodle, así que arrastra la obligación — ver `P497` etapa 3** |

⚠️ **Dueño equivocado, cuarta reproducción y ahora por una fuente nueva.** La pierna web volvió a
devolver `Berserk-hub/moodle-ai-skill-navigator`, que da **DEAD** por `ls-remote`. El real lleva
`150` en el nombre del dueño. 🔵 **Hasta hoy esta KB atribuía el defecto a Trendshift; hoy viaja
también por la búsqueda web ⇒ la fuente del error es MÚLTIPLE y no se corrige aguas arriba.**

### Lo que NO entra en la tabla, y por qué se nombra igual

🔴 **`TapXWorld/ChinaTextbook` (`86.057★`) y `Nutlope/llamatutor` (`2.056★`) NO tienen fichero de
licencia** (`NONE` por API, confirmado por `ls-remote` vivo + raíz listada). El primero son
`43,5 GB` de libros de texto chinos; el segundo lleva **dos meses sin empujar**. 🔵 **Ninguno es
adoptable y los dos suman `88.113★`:** en esta muestra **el recuento de estrellas no correlaciona
con la reutilizabilidad**, y presentarlos a un cliente por popularidad sería el error.
🔵 `microsoft/generative-ai-for-beginners` (`125.758★`, `MIT`), `microsoft/AI-For-Beginners`
(`72.104★`, `MIT`) y `patchy631/ai-engineering-hub` (`42.481★`, `MIT`) **son currículo y
tutoriales, no agentes**, y ya estaban clasificados así en esta KB.

## Pase 86 (`p1124`, 2026-12-21) — 🥇🥇🥇 EL «LMS PERMISIVO DE ANCLA QUE NO EXISTE» LLEVA MESES EN ESTA KB, EN `149` FICHEROS Y `1.573` APARICIONES: `kolibri` ES `MIT`, TIENE `1.217★` Y SE EMPUJÓ HOY — LO QUE CAMBIÓ NO FUE EL MUNDO, FUE EL PREDICADO

🔵 Sobre sellado ANTES de la primera búsqueda y de la primera llamada a la API:
`compose/predicciones_p1124.md` (**`6.809 B`**, `sha256₁₂ 763bea08f1c5`, `2026-12-21T11:35:07Z`),
copia fuera del repo, re-verificada byte a byte al cerrar.
**Serie de ruido LOCAL: usadas `#432`–`#437`, siguiente `#438`.** La compartida
`noise_series_next` sigue en **`400` y NO se toca** (14.ª pasada consecutiva de la flota).

### 🔴 El titular, y es un FALLO de predicción propio, pre-registrado y byte-verificado

El sobre escribió `86-P1` con criterio EXPLÍCITO: «LMS permisivo de ancla (MIT/Apache/BSD,
`≥1.000★`, LMS de verdad) **seguirá sin existir**: vigésimo pase. **FALLA si la pierna de
plataforma nombra uno y se byte-verifica.**» 🔴 **Se nombró y se byte-verificó:**

| Repo | Concesión LEÍDA del árbol | ★ / `pushed_at` | ¿LMS de verdad? — evidencia del árbol clonado |
|---|---|---|---|
| https://github.com/learningequality/kolibri | **`MIT`** — `LICENSE` de **`1.097 B`**, `sha256₁₂ 3c056b34a476`, cuerpo `MIT License` + `Copyright (c) 2021 Learning Equality and other contributors`, sin BOM | **`1.217`** / **`2026-12-21`** | 🟢 **Sí.** `kolibri/plugins/` contiene `coach`, `learn`, `facility`, `device`, `epub_viewer`, `h5p_viewer`, `media_player` ⇒ gestión de docente, de alumno y de centro |

🟢 **Y los bytes REPRODUCEN EXACTO lo que esta KB publicó en el `p1073` y re-midió en el `p1120`**
(`1.097 B` / `3c056b34a476`). **No es un hallazgo nuevo del mundo: es un activo que esta KB ya
tenía medido, con hash, y que seguía contando como laguna.**

### 📌 `86-L1` — UN PREDICADO QUE SE DESPLAZA CONVIERTE EL ACTIVO DE UNA KB EN SU PROPIA LAGUNA

Medido en el propio fichero `verticals/solutions.md`, dos afirmaciones VIVAS a la vez:

| Pase | Texto publicado | Qué afirma |
|---|---|---|
| `82` (`p1120`, línea `3940`) | «**El ancla permisiva sigue siendo `kolibri`**, y el decimoquinto pase consecutivo sin un LMS permisivo **de porte completo** se confirma: de `10` plataformas, `1` es permisiva» | el ancla **EXISTE y se llama kolibri**; lo que falta es **porte completo** |
| `83` (`p1121`, línea `3943`) | «EL LMS PERMISIVO **DE ANCLA** SIGUE SIN EXISTIR (DECIMOSÉPTIMO PASE)» | el ancla **NO EXISTE** |
| `85` (`p1123`, línea `4018`) | «EL LMS **DE ANCLA** PERMISIVO SIGUE SIN EXISTIR (DECIMONOVENO PASE)» | el ancla **NO EXISTE** |

🔴 **La palabra `ancla` cambió de bando entre el `p1120` y el `p1121`: pasó de NOMBRAR lo que existe
(`kolibri`) a CALIFICAR lo que no existe.** El calificativo que hacía verdadera la frase del `p1120`
—**«de porte completo»**— se cayó, y la frase resultante dejó de ser verdadera sin que ninguna
medición cambiara. ⇒ 📌 **`86-L1`: la deriva de un predicado no se detecta remidiendo el mundo,
porque el mundo reproduce; se detecta diffeando la FRASE contra su propia versión anterior.**
🟢 **Lo correcto, y lo que esta KB sostiene con bytes:** existe UN LMS permisivo (`kolibri`, `MIT`,
`1.217★`) y **no existe ninguno permisivo de PORTE COMPLETO** — Moodle `GPL-3.0` (`7.733★`),
Open edX y Canvas `AGPL-3.0`, Sakai `ECL-2.0`, Chamilo e ILIAS `GPL-3.0`. **Las dos cosas son
ciertas y la segunda es la vendible; la primera lleva cinco pases contada como ausencia.**

### La pierna de agentes — `0` agentes nuevos por VIGÉSIMO pase, y el cero viene con su censo

`17` candidatos devueltos por `topic:ai-tutor` (`TOTAL=1.377`) y por la pierna de término.
**Censo por fichero contra esta KB, no por memoria — `17` de `17` YA PRESENTES**, con entre `5` y
`149` ficheros y entre `9` y `1.573` apariciones cada uno. Filas reales, medidas hoy por
`gh api -X GET search/repositories`:

| Agente / repo | Repo | Licencia (API) | ★ / `pushed_at` | Ficheros en esta KB |
|---|---|---|---|---|
| **DeepTutor** | https://github.com/HKUDS/DeepTutor | `Apache-2.0` | `68.527` / `2026-12-21` | ya presente |
| **Study-Mate** | https://github.com/Miaotofu01/Study-Mate | `MIT` | `1.696` / `2026-12-16` | `55` |
| **Companion-Space** | https://github.com/Johnson-Durui/Companion-Space | `Apache-2.0` | `1.031` / `2026-12-13` | `8` |
| **universal-examprep-skill** | https://github.com/ZeKaiNie/universal-examprep-skill | `MIT` | `702` / `2026-12-04` | `56` |
| **whiteboard-ai-tutor** | https://github.com/molly554/whiteboard-ai-tutor | `MIT` | `641` / `2026-12-18` | `13` |
| **anki-mcp-server** | https://github.com/ankimcp/anki-mcp-server | `MIT` | `620` / `2026-12-18` | `70` |
| **human-skill-tree** | https://github.com/24kchengYe/human-skill-tree | `NOASSERTION` | `618` / `2026-03-25` | `46` |
| **ai-study-agent** | https://github.com/lynote-ai/ai-study-agent | `MIT` | `513` / `2026-12-18` | `5` |
| **teacher-to-skills** | https://github.com/JuneYaooo/teacher-to-skills | `Apache-2.0` | `503` / `2026-11-07` | `20` |
| **ari** | https://github.com/nichochar/ari | `MIT` | `431` / `2026-11-20` | `19` |
| **freelingo** | https://github.com/artcc/freelingo | `AGPL-3.0` | `388` / `2026-12-21` | `55` |
| **BloomTutor** | https://github.com/Li-Evan/BloomTutor | `MIT` | `384` / `2026-12-02` | `15` |
| **kaogong-skill** | https://github.com/KeWang0622/kaogong-skill | `MIT` | `319` / `2026-12-10` | `42` |
| **algo-sensei** | https://github.com/karanb192/algo-sensei | `MIT` | `312` / `2026-10-02` | `26` |
| **universal-diagnostic-tutor-skill** | https://github.com/SenmuuuuW/universal-diagnostic-tutor-skill | `MIT` | `308` / `2026-11-11` | `47` |
| **aula** | https://github.com/luumlabs/aula | `AGPL-3.0` | `141` / `2026-12-19` | `32` |

**Son `16` filas y se dice que son `16`** — el decimoséptimo candidato (`oppia/oppia`, `7.067★`,
`Apache-2.0`) es plataforma, no agente, y va en `verticals/solutions.md`, donde ya estaba.

### 🔎 Minas de este pase

- **`#432`** — `topic:education+ai+agent` devuelve **`TOTAL=0`**. No es que no haya agentes
  educativos: **una conjunción de `topic:` exige los tres topics a la vez** y casi ningún repo se
  autoetiqueta con los tres. **El cero es del OPERADOR.**
- **`#433`** — `AI tutor agent education in:name,description` da `87`, y las `15` primeras por
  estrellas van de **`72★` a `0★`**, casi todas proyectos de clase. ⇒ **contaminación alta en
  cuanto se abandona `topic:`.**
- **`#434`** — `grep -P '[\x{4e00}-...]'` **falló** con `character code point value in \x{} is too
  large` en este entorno. El recuento CJK sólo salió con `python3 -I` y `re`. **Un cero de `grep -P`
  sobre CJK en esta sesión NO es un cero del mundo.**
- **`#435`** — `search/repositories` con `13` cualificadores `repo:` devolvió **`TOTAL=12` sin
  nombrar al ausente** (`openedx/edx-platform`). **Es una sub-notificación SILENCIOSA: `exit 0`,
  JSON válido, un repo menos.**

## Pase 87 (`p1125`, 2026-12-21) — 🥇🥇🥇 `86-L1` ES UNA CLASE: UNA SEGUNDA AUSENCIA FALSA, CERRADA CON IDENTIFICADOR EN EL PASE 62 Y REABIERTA CUATRO VECES — Y EL CENSO DE AGENTES DA `0` NUEVOS POR VIGÉSIMO PRIMER PASE CON `16/16` YA PRESENTES

🔵 Sobre sellado antes de buscar: `compose/predicciones_p1125.md` (`7.403 B`,
`sha256₁₂ 8dd2741ac0d3`, `2026-12-21T12:35:24Z`). Ruido local `#438`–`#443`, siguiente `#444`.

🔴 **`87-P3` ACIERTO — `0` agentes educativos nuevos, vivos y permisivos, por VIGÉSIMO PRIMER
pase.** Y el cero viene con su censo, no como afirmación: `topic:ai-tutor` **`TOTAL=1.381`** (ayer
`1.377`, `+4` en 24 h), ordenado por estrellas, **los `16` primeros contrastados uno a uno contra
esta KB por nombre de repositorio.** **`16` de `16` ya presentes**, con entre `6` y `576` ficheros.

| Repo | ★ | Licencia | `pushed_at` | Ficheros en esta KB |
|---|---|---|---|---|
| [`HKUDS/DeepTutor`](https://github.com/HKUDS/DeepTutor) | `68.537` | `Apache-2.0` | `2026-12-21` | `187` |
| [`Miaotofu01/Study-Mate`](https://github.com/Miaotofu01/Study-Mate) | `1.697` | `MIT` | — | `74` |
| [`GarethManning/education-agent-skills`](https://github.com/GarethManning/education-agent-skills) | `1.172` | `NOASSERTION` | `2026-12-05` | `102` |
| [`Johnson-Durui/Companion-Space`](https://github.com/Johnson-Durui/Companion-Space) | `1.031` | `Apache-2.0` | — | `12` |
| [`ZeKaiNie/universal-examprep-skill`](https://github.com/ZeKaiNie/universal-examprep-skill) | `703` | `MIT` | — | `64` |
| [`molly554/whiteboard-ai-tutor`](https://github.com/molly554/whiteboard-ai-tutor) | `642` | `MIT` | — | `15` |
| [`ankimcp/anki-mcp-server`](https://github.com/ankimcp/anki-mcp-server) | `620` | `MIT` | — | `85` |
| [`24kchengYe/human-skill-tree`](https://github.com/24kchengYe/human-skill-tree) | `618` | `NOASSERTION` | — | `56` |
| [`lynote-ai/ai-study-agent`](https://github.com/lynote-ai/ai-study-agent) | `514` | `MIT` | — | `6` |
| [`JuneYaooo/teacher-to-skills`](https://github.com/JuneYaooo/teacher-to-skills) | `503` | `Apache-2.0` | — | `23` |
| [`nichochar/ari`](https://github.com/nichochar/ari) | `431` | `MIT` | — | `576` ⚠️ `#440` subcadena |
| [`artcc/freelingo`](https://github.com/artcc/freelingo) | `388` | `AGPL-3.0` | — | `65` |
| [`Li-Evan/BloomTutor`](https://github.com/Li-Evan/BloomTutor) | `385` | `MIT` | — | `17` |
| [`KeWang0622/kaogong-skill`](https://github.com/KeWang0622/kaogong-skill) | `320` | `MIT` | — | `51` |
| [`karanb192/algo-sensei`](https://github.com/karanb192/algo-sensei) | `312` | `MIT` | — | `34` |
| [`SenmuuuuW/universal-diagnostic-tutor-skill`](https://github.com/SenmuuuuW/universal-diagnostic-tutor-skill) | `309` | `MIT` | — | `52` |

🔵 **Lectura honesta de la tabla, que no es la que invita el titular:** `9` de las `16` son `MIT` y
están VIVAS, así que **el plano no carece de licencia permisiva — carece de AGENTES NUEVOS**. La
saturación es del censo, no del mundo, y el `p1120` ya lo midió: **cambiar de operador sube la
contaminación en vez de encontrar agentes** (`p1121`, `232` filas, `51` no poseídas, `0` viables).

🔴 **`GarethManning/education-agent-skills` merece una línea propia porque la pierna de *trending*
la devolvió HOY como novedad y no lo es:** `1.172★`, `NOASSERTION`, empujado `2026-12-05`, **y está
en `102` ficheros y `1.041` apariciones de esta KB.** 🔵 Su `NOASSERTION` **no se lee como riesgo**:
`62-L4` de `technology` midió que el indicador apunta a los dos extremos y al centro, y que
descartar por él tira colecciones `CC0`. **Se publica como pregunta abierta, no como veredicto.**

🔴 **`Nutlope/llamatutor` (`2.056★`, empujado `2026-10-23`) sigue SIN fichero de licencia (`NONE`)
y por eso sigue fuera del estante.** Es la fila que más estrellas tiene de todas las no publicadas,
y el motivo de su exclusión es el mismo desde que se censó: **sin concesión no hay nada que
componer.**

⚠️ **Operadores declarados, porque el recuento es propiedad del par (mundo, operador) —`62-L2`:**
las cifras salen de `gh api -X GET search/repositories -f q="topic:ai-tutor" -f sort=stars -f
per_page=100`; la presencia en la KB, de `grep -rl <nombre> --include='*.md'`. 🔴 **`gh api
repos/{owner}/{repo}` NO sirve en esta sesión: devuelve `403` incluso para `kolibri`, que esta KB
byte-verificó ayer** (`#438`). 🔴 **Y `curl -sI`, que el disparador ORDENA, da `403` a los cuatro
controles incluido el inventado: cero bits** (`87-P7`, cuarto pase).

## Pase 88 (`p1126`, 2026-12-21) — 🥇🥇🥇 EL CERO AGÉNTICO CUMPLE VEINTIÚN PASES Y POR FIN TIENE DENOMINADOR: LA CAPA DE PRODUCTO DE ESTA INDUSTRIA ES DOS ÓRDENES DE MAGNITUD MAYOR QUE LA AGÉNTICA

🔵 Sobre sellado antes de la primera búsqueda y de la primera llamada a la API:
`compose/predicciones_p1126.md` (`5.361 B`, `sha256₁₂ 2842e2354d33`, `2026-12-21T13:36:15Z`).

### 🔴 `88-P3` ACIERTO — `0` agentes nuevos de ancla, por VIGÉSIMO PRIMER pase, y esta vez el cero se publica con el censo que lo mide

**NO se añade ninguna fila a la tabla de este fichero, y se dice en vez de rellenarla.** Las cuatro
piernas globales y las cuatro regionales no devolvieron **ni un solo agente de IA específico de
educación a escala de ancla (`≥1.000 ★`) que esta KB no tuviera ya**.

**Censo por *topic*, operador declarado `gh api -X GET search/repositories -f q=<token>`, serie de
ruido `#444`–`#449`:**

| `#` | token | `total_count` | lectura |
|---|---|---|---|
| `#444` | `topic:agentic-education` | **1** | 🔴 la capa agéntica educativa, por su propio nombre, es **un** repositorio |
| `#445` | `topic:lesson-planner` | **10** | la tarea docente más obvia para un agente |
| `#446` | `topic:grading-automation` | **2** | la segunda más obvia |
| `#447` | `topic:student-information-system` | **220** | 🟢 la capa de **PRODUCTO** |
| `#448` | `AGENTS.md education` | **9** | el plano de instrucción de agente, cruzado con la industria |
| `#449` | `topic:ai-curriculum` | **9** | currículo |

⇒ 📌 **`88-L6`: `220` contra `1`. La capa de producto de esta industria es dos órdenes de magnitud
mayor que su capa agéntica, medido por *topic* y con los seis tokens publicados.** **El cero
agéntico de veintiún pases no es un fallo del instrumento: es la forma real del mercado**, y por
primera vez se le puede enseñar a un cliente con números en vez de con una ausencia.
⚠️ **Contaminación declarada ANTES de leer el número:** `topic:*` es un censo por **etiqueta
declarada por el dueño**, no por contenido; `AGENTS.md education` es una consulta de **texto libre**
y por tanto la menos limpia de las seis. **Ninguno de los seis se suma a los otros.**

### 🟢 La prueba de que el cero no es ceguera: los `6` de ancla que devolvieron las piernas ya estaban los `6` aquí

`HKUDS/DeepTutor` (**`68.554 ★`**, `Apache-2.0`, empujado **HOY**, `2026-12-21T09:28:29Z`) ·
`microsoft/generative-ai-for-beginners` (**`125.772 ★`**, `MIT`) · `microsoft/AI-For-Beginners`
(**`72.107 ★`**, `MIT`) · `Nutlope/llamatutor` (**`2.056 ★`**, 🔴 `NONE`) ·
`GarethManning/education-agent-skills` (**`1.172 ★`**, ⚠️ `NOASSERTION`) · `SirhanMacx/Claw-ED`
(`76 ★`, `MIT`). **Presencia en esta KB comprobada por `grep -rl` sobre `*.md`: `6` de `6`
presentes.** ⇒ **Las piernas reprodujeron el estante; no lo ampliaron.**

### 🔴 El aviso de reutilización que este pase deja en este fichero, y vale para toda fila de abajo

**`88-L3`: una licencia es propiedad del par (repo, RAMA), y NINGUNA fila de este fichero declara de
qué rama se leyeron los bytes.** `nomadicjosh/etsis` sirve **MIT en `main`** y **GPL-3.0 en
`master`**, con un fichero distinto en cada una y `404` cruzado. `masakhane-io/masakhane-mt` **no
tiene `main`**: su `MIT` sólo existe en `master`. ⇒ **Hasta que `G1126-3` se pague con una columna
de rama, cualquier fila de concesión de esta KB debe leerse como «la concesión de la rama por
defecto EN LA FECHA DE VERIFICACIÓN», y así se dice a un cliente.**

⚠️ **Operadores declarados (`62-L2`):** estrellas, licencia declarada y `pushed_at` por
`gh api -X GET search/repositories -f q="repo:<slug>"`; **liveness por `git ls-remote <url> HEAD`**,
que **discrimina** (control inventado `gmilano/repo-inventado-control-p1126` → MUERTO); concesiones
por **bytes servidos** de `raw.githubusercontent.com`. 🔴 **`gh api repos/{owner}/{repo}` NO está
averiado como publicó el `p1125`: está ACOTADO al ámbito de la sesión** — funciona para
`gmilano/globant-kb` y responde `not enabled for this session` fuera (`88-L4`). ⛔ **`curl -sI` no se
corrió: cuarto pase medido a `403` incluido el control inventado ⇒ cero bits; `p1125` lo marcó NO
REABRIR y este pase lo respeta y lo declara.**

## Pase 89 (`p1127`, 2026-12-21) — 🥇🥇🥇 EL CERO AGÉNTICO LLEGA A VEINTIDÓS PASES Y HOY SE SABE QUE NO ES PROPIEDAD DEL ESTANTE: UN ANCLA MIT DE `48.409★` VOLVIÓ HOY Y **NINGUNA** DE LAS SEIS PIERNAS DEL `p1126` LA HABÍA DEVUELTO

🔵 Sobre sellado antes de la primera búsqueda y de la primera llamada a la API:
`compose/predicciones_p1127.md` (**`7.146 B`**, `sha256₁₂ 0fea7d76e4a5`, `2026-12-21T14:36:40Z`),
copia fuera del repositorio. **Serie de ruido LOCAL: usadas `#450`–`#455`, siguiente `#456`.**
`noise_series_next` sigue en **`400`, INTACTA** (17.ª pasada consecutiva de la flota que la respeta).

### 🟢 `89-P3` ACIERTO — `0` agentes de ancla ausentes, y esta vez con el nombre del que casi lo rompe

La pierna global devolvió **`THU-MAIC/OpenMAIC`** — *«Open Multi-Agent Interactive Classroom»*,
**`48.409 ★`**, **`MIT`**, rama por defecto `main`, **empujado a las `14:11:20Z` de HOY**, concesión
por bytes `LICENSE` **`1.065 B`**, `sha256₁₂ ba2525637432`. **Es un sistema MULTIAGENTE específico de
aula, permisivo y a escala de ancla: exactamente el objeto que el cero agéntico dice que no existe.**

🔴 **Y sin embargo el cero AGUANTA, porque ya estaba aquí:** `grep -ril 'OpenMAIC\|THU-MAIC'
--include='*.md'` → **`136` ficheros** (control positivo del mismo operador: `DeepTutor` `189`;
control de nombre inventado: `0`). **`89-P3` ACIERTO: `0` ausentes.**

### 🥇🥇🥇 PERO EL HALLAZGO ESTÁ EN LA OTRA DIRECCIÓN, Y CORRIGE CÓMO ESTA KB COBRA SUS CEROS

El `p1126` publicó su cero con esta prueba: *«los `6` repos de ancla que las piernas devolvieron
estaban YA los `6` en esta KB ⇒ las piernas reprodujeron el estante»*. **Esos `6` eran `DeepTutor`,
`generative-ai-for-beginners`, `AI-For-Beginners`, `llamatutor`, `education-agent-skills` y
`Claw-ED`. `OpenMAIC` NO está entre ellos** — y es el **segundo mayor** de toda esa lista, `MIT`, y se
empujó ayer y hoy. ⇒ 📌 **`89-L1`: «`0` nuevos» no es una propiedad del ESTANTE, es una propiedad del
par (estante, PIERNA). El `p1126` midió recall de búsqueda y lo publicó como forma del mercado.**
**La prueba es constructiva, no retórica: hoy la misma consulta, otro día, devolvió un ancla que
aquella no vio.** Extiende `62-L2` y `88-L3` — la variable ya no es el operador de un censo de
ficheros ni la rama de una licencia, **es el RECALL de la pierna**, que esta KB nunca declaró.

### La tabla, y por primera vez CON LA COLUMNA DE RAMA (`G1126-3`, nominación 2 del `p1126`)

Concesión leída **por bytes servidos** de `raw.githubusercontent.com/<slug>/<RAMA>/<fichero>`, con la
rama por defecto resuelta por **`git ls-remote --symref <url> HEAD`** — operador nuevo de este pase,
**sin API y por tanto válido fuera del ámbito de sesión**.

| Agente / recurso | Repo | ★ | Rama leída | Fichero | Bytes | `sha256₁₂` | Concesión por BYTES | Declarada por API |
|---|---|---|---|---|---|---|---|---|
| OpenMAIC — aula multiagente | `github.com/THU-MAIC/OpenMAIC` | `48.409` | `main` | `LICENSE` | `1.065 B` | `ba2525637432` | **MIT** | `MIT` ✅ |
| DeepTutor — tutoría personalizada | `github.com/HKUDS/DeepTutor` | `68.568` | `main` | `LICENSE` | `11.408 B` | `cd2f54e1e506` | **Apache-2.0** | `Apache-2.0` ✅ |
| generative-ai-for-beginners | `github.com/microsoft/generative-ai-for-beginners` | `125.772` | `main` | `LICENSE` | `1.141 B` | `c2cfccb812fe` | **MIT** | `MIT` ✅ |
| AI-For-Beginners | `github.com/microsoft/AI-For-Beginners` | `72.109` | `main` | `LICENSE` | `1.141 B` | `c2cfccb812fe` | **MIT** | `MIT` ✅ |
| OATutor — tutor con *courseware* abierto | `github.com/CAHLR/OATutor` | `293` | `main` | `LICENSE` | `1.105 B` | `5baaaf977a28` | **MIT** | `MIT` ✅ |
| education-agent-skills | `github.com/GarethManning/education-agent-skills` | `1.172` | `main` | `LICENSE` | `1.230 B` | `f952182df4eb` | 🔴 **Creative Commons** | `NOASSERTION` ⚠️ |
| llamatutor | `github.com/Nutlope/llamatutor` | `2.056` | `main` | — | `0 B` | — | 🔴 **SIN FICHERO DE LICENCIA** | `NULL` ✅ |

⚠️ **Dos filas que cambian la lectura comercial, y las dos salieron de los BYTES, no de la API:**

- 🔴 **`education-agent-skills` (`1.172★`) no está bajo licencia de software: está bajo Creative
  Commons.** La API dice `NOASSERTION`, que no dice nada. **Para un estudio que quiera INCORPORAR
  esas `165` habilidades a un entregable, CC no es MIT/Apache y la diferencia es de abogado, no de
  ingeniero.** ⇒ Confirma y afina `62-L4` de `technology` (*«`NOASSERTION` no tiene signo»*): aquí
  el signo resultó ser **restrictivo para el uso que esta KB le daba**, al revés que en `travel` 80.
- 🟢 **`llamatutor` NO es un fallo de la API: no hay fichero que leer.** El `NULL` es correcto. **Se
  dice porque esta KB lleva pases tratando `NULL` y `NOASSERTION` como el mismo aviso, y no lo son.**

### 🔴 El aviso de reutilización de este fichero, actualizado con número

El `p1126` dejó escrito que ninguna fila declara su rama. **Este pase midió el tamaño del problema
sobre `verticals/solutions.md`: de `324` slugs vivos, `111` (`34,3 %`) NO TIENEN `main` — sólo
`master`; y `17` (`5,2 %`) no tienen ninguna de las dos.** ⇒ **Una herramienta que adivine `main`
falla en `1` de cada `3` filas de esta KB.** Detalle y censo en
`compose/code/p1127-branch-grant/branch_census.tsv`.

## Pase 90 (`p1128`, 2026-12-21) — 🥇🥇🥇 EL CERO AGÉNTICO SE ROMPE EN EL PASE VEINTITRÉS, Y NO LO ROMPE EL MUNDO: LO ROMPE UNA CONSULTA CON VOCABULARIO QUE NADIE HABÍA PEDIDO

🔵 Sobre `compose/predicciones_p1128.md` (**`7.139 B`**, `sha256₁₂ 1bc4f69762be`, `2026-12-21T15:35:42Z`)
sellado **antes** de la primera búsqueda web y de la primera llamada a la API, copia fuera del repo,
re-verificado byte a byte al cerrar. Ruido local `#456`–`#460`, siguiente libre **`#461`**.

### 🔴 `90-P3` FALLA, Y EL FALLO ERA EL PREMIO: el sobre decía *«ese fallo valdría más que el acierto»*

Veintidós pases consecutivos publicaron **`0` agentes de educación de escala de ancla ausentes de esta
KB**. Este pase encuentra **uno**, y resiste las cuatro comprobaciones que esta KB exige:

| Repo | ★ | Rama por defecto | Concesión por BYTES | Bytes · `sha256₁₂` | API dice | Empujado |
|---|---|---|---|---|---|---|
| [`xiao-zaiyi/illa-helper`](https://github.com/xiao-zaiyi/illa-helper) | `2.918` | 🔴 `master` | **MIT** | `1.067 B` · `9737a105ddfb` | `MIT` | `2026-07-02T09:03:20Z` |

Descripción, literal y **en chino**: *«浸入式学语言助手 (Immersive Language Learning Assistant)»*.
🔴 **`main` da `404`; la licencia sólo existe en `master`**, que es su rama por defecto — si esta KB lo
hubiera leído contra `main`, como hace con la mayoría de sus filas, habría publicado «sin fichero de
licencia» sobre un **MIT** limpio.

⇒ 📌 **`90-L1`: los veintidós ceros no eran una propiedad del MUNDO, eran una propiedad del
VOCABULARIO.** Salió con `learning assistant in:name,description stars:>=500` — dos palabras que
ningún pase de esta KB había pedido nunca. **`926-R1` («un canal se agota sólo contra el vocabulario
con que se le preguntó») queda confirmada a escala de ancla y casi doscientos pases después de
escribirse.** 🔴 **Y la segunda mitad es más incómoda: el objeto estaba descrito en chino, y las ocho
piernas de prosa inglesa que esta KB corre desde hace cuarenta y siete pases no pueden verlo.**

### 🥇🥇 `90-L2` — UN CENSO QUE INDEXA POR *SLUG* CUENTA REPOSITORIOS DE MÁS: `18` *SLUGS* SON `15` REPOSITORIOS

Deduplicado por `git ls-remote <url> HEAD`, que es la única identidad que no depende del nombre:

| `HEAD` | *Slugs* que lo sirven | ¿Lo sabía esta KB? |
|---|---|---|
| `99adcfc873bc` | `openedx/edx-platform` · `openedx/openedx-platform` | 🟢 sí — `89-L2` |
| `0a66b52a8a0b` | `IMSGlobal/openbadges-validator-core` · `1EdTech/openbadges-validator-core` | 🟢 sí — `p1125` |
| `4bae0b5dc18d` | `parkerj/eduTrac-SIS` · `nomadicjosh/etsis` | 🔴 **NO** |

🔴 **El `p1127` publicó esas dos como FILAS SEPARADAS de la misma tabla** — una viva (`49★`) y otra
«`422` / no indexado» — **con bytes y `sha256₁₂` idénticos (`1.114 B · 8f8a3e4bfffc`) y la misma
rareza de licencia por rama, y no lo diagnosticó.** 🔴 **Y la consecuencia muerde el titular del
`p1126`: la «licencia dependiente del par (repo, rama)» que `88-L3` elevó a ley está medida sobre UN
repositorio contado DOS veces.** No se afirma que `88-L3` sea falsa — se afirma que **su único
testigo es la mitad de los casos que creía tener.**

⇒ 📌 **`90-L2`: todo censo de esta KB se deduplica por `HEAD`, no por *slug*. Dos nombres distintos,
de dueños distintos, pueden ser el mismo repositorio, y el índice de GitHub sólo conoce uno.**

### 🥇🥇 `90-L3` — EL `422` SÍ DICE ALGO, Y POR FIN ES ALGO POSITIVO: ES UN **DETECTOR DE RENOMBRADO**

El `p1127` dejó `422` caracterizado en negativo («no es una lápida»). Medido aquí: pedidos los `15`
*slugs* **canónicos** a `search/repositories` en una sola consulta, **`total_count = 15`, cero `422`**.
⇒ 🔵 **Un `422` sobre un *slug* que `git ls-remote` SÍ resuelve no es ruido: significa «este nombre es
un ALIAS, y el canónico es el que tiene el índice», y el canónico se encuentra casando `HEAD`.**
**`G1127-1` queda PAGADA con instrumento y con regla, no sólo con una lista.**

### 🥇 `90-L4` — RENOMBRAR LA ORGANIZACIÓN DEJA REDIRECCIÓN; MOVER EL PROYECTO A OTRO *NAMESPACE*, NO

El `p1125` metió dos casos en la misma clase («rancio por renombrado de organización»). El operador
los **separa**:

| *Slug* publicado | `exit` | Rama por defecto | Veredicto |
|---|---|---|---|
| `IMSGlobal/openbadges-validator-core` | `0` | `develop` | 🟢 **VIVO** — `HEAD` idéntico a `1EdTech/...` ⇒ la organización se renombró y `git` sigue la redirección |
| `apereo/opencast` | `128` | `NULL` | 🔴 **NO RESUELVE**, mientras `opencast/opencast` vive (`f94200ee7bf4`) ⇒ el proyecto salió a otro *namespace* y **no quedó redirección** |

⚠️ **Y el límite se dice: por `64-L3`, `exit 128` sostiene «no resuelve anónimamente», NO «no existe».**
La causa de `apereo/opencast` queda **sin adjudicar** por este operador (`G1128-2`).

### 🥇 `90-L5` — UNA RAMA POR DEFECTO PUEDE SER UN NÚMERO DE VERSIÓN

`openeducat/openeducat_erp` → rama por defecto **`20.0`**. Ni `main`, ni `master`, ni `develop`.
🔴 **Toda lectura de licencia por bytes contra `main` o `master` sobre ese repositorio da `404`**, y
esta KB lo tiene en `verticals/solutions.md`. ⇒ **La rama por defecto se RESUELVE, nunca se supone.**

### 🟡 Una fila MEDIDA Y RECHAZADA, con la razón por delante

[`huytieu/COG-second-brain`](https://github.com/huytieu/COG-second-brain) — `1.605★`, **MIT por bytes**
(`1.065 B` · `9ebc8ed3df90`), empujado `2026-12-16` — **pasa todos los filtros mecánicos y NO entra.**
Su propia descripción lo define como *«self-evolving second brain with 35 AI skills, 10 agents, and
people CRM … works with Claude Code, Cursor, Kiro, Gemini CLI, Codex»*: es un **arnés de agentes de
propósito general**, no software de educación. **Misma clase que `MLShukai/pamiq-core`, que el `p926`
rechazó por lo mismo.** Se registra para que ningún pase lo vuelva a proponer.

### 🟢 Anclas re-medidas — `15` repositorios distintos, `15` vivos, `0` archivados, la columna de licencia AGUANTA

`HKUDS/DeepTutor` **68.575** `Apache-2.0` (**+7** sobre el `p1127`), `THU-MAIC/OpenMAIC` **48.425**
`MIT` (**+16**), `openedx/openedx-platform` **8.272** `AGPL-3.0` (plano), `moodle/moodle` **7.735**
`GPL-3.0`, `oppia/oppia` **7.069** `Apache-2.0` (**+1**, rama `develop`), `Nutlope/llamatutor`
**2.056** `NULL`, `sakaiproject/sakai` **1.249** `ECL-2.0`, `learningequality/kolibri` **1.217** `MIT`,
`GarethManning/education-agent-skills` **1.172** `NOASSERTION`, `frappe/education` **738**
`NOASSERTION`, `opencast/opencast` **514** `ECL-2.0`, `masakhane-io/masakhane-mt` **334** `MIT`,
`CAHLR/OATutor` **293** `MIT`, `1EdTech/openbadges-validator-core` **61** `Apache-2.0`,
`nomadicjosh/etsis` **49** `MIT`. 🟢 **Las dos correcciones de *slug* del `p1125` reproducen exactas**
(`opencast/opencast` `514` `ECL-2.0`; `1EdTech/...` `61` `Apache-2.0`).

### 🔴 `90-P1` — FALLO DECLARADO, CONTADO CONTRA LA UNIDAD QUE YO MISMO SELLÉ

Véase `agents/trending.md` `p1128`: bajo la unidad sellada (*slug* `owner/repo`) **unión = intersección = `0`**,
que es exactamente la condición de derrota que el sobre escribió. **No se reinterpreta la unidad
después de ver el número.** Lo que sale en su lugar — que la variabilidad vive en el RESUMEN y no en
la RECUPERACIÓN — vale más, pero **no se cobra como acierto de `90-P1`**.

## Pase 91 (`p1129`, 2026-12-21) — el estante agéntico, con la concesión BYTE-LEÍDA y la base de atribución regional DECLARADA FILA A FILA

**Canal de verificación de este pase, y por qué es distinto del de los `22` anteriores.** `gh api
repos/{owner}/{repo}` devuelve **`403`** sobre repositorios fuera del ámbito de la sesión (`12` de `12`),
pero **`gh api -X GET search/repositories -f q='repo:owner/name …'` devuelve `200`** con `★`, licencia
SPDX, rama por defecto y `pushed_at` sobre esos MISMOS repositorios (`91-L4`), y
**`raw.githubusercontent.com` responde `200`** (`91-L3`). ⇒ **Cada fila de abajo tiene: identidad por
`git ls-remote <url> HEAD`, rama por defecto por `git ls-remote --symref`, `★`/licencia declarada por
`search/repositories`, y la concesión LEÍDA EN BYTES con su tamaño y `sha256₁₂`.** Todo medido
**2026-12-21**.

🔴 **La columna «base de atribución» no es decorativa.** Los pases `50` y `51` midieron que **la lengua no
es la región** y lo vieron fallar en los dos sentidos. Aquí cada región dice de qué prueba sale, y
**`ORG` (la institución del dueño) vale más que `LENGUA` (el idioma de la descripción).** Una fila
atribuida por `LENGUA` es una conjetura publicada como tal.

| Agente | ★ | Licencia (BYTES) | Bytes · `sha256₁₂` | Rama leída | Qué hace | Región | Base de atribución |
|---|---|---|---|---|---|---|---|
| [`HKUDS/DeepTutor`](https://github.com/HKUDS/DeepTutor) | `68.585` | **Apache-2.0** | `11.408 B` · `cd2f54e1e506` | `main` | tutoría personalizada de por vida (*lifelong personalized tutoring*) | **APAC** | `ORG` — HKUDS, Univ. de Hong Kong |
| [`lynote-ai/ai-study-agent`](https://github.com/lynote-ai/ai-study-agent) | `514` | **MIT** | `1.063 B` · `7a1aecaf14eb` | `main` | *skill* de tutor de IA de código abierto para estudio | **Global** | 🔴 ninguna prueba regional — se declara sin región |
| [`CAHLR/OATutor`](https://github.com/CAHLR/OATutor) | `293` | **MIT** | `1.105 B` · `5baaaf977a28` | `main` | tutoría adaptativa con banco de problemas abierto | **North America** | `ORG` — CAHL research lab, UC Berkeley |
| [`bigdata-ustc/Agent4Edu`](https://github.com/bigdata-ustc/Agent4Edu) | `105` | 🔴 **SIN FICHERO DE LICENCIA** (`404` en `5` rutas) | — | `main` | genera datos de respuesta del alumno con perfiles de aprendiz basados en LLM | **APAC** | `ORG` — USTC, Univ. de Ciencia y Tecnología de China |
| [`GitHubDaily/AI-Course-Generator`](https://github.com/GitHubDaily/AI-Course-Generator) | `37` | **MIT** | `1.068 B` · `5297e38c125c` | `main` | genera temario y contenido docente sobre la plataforma de agentes iFlytek Spark | **APAC** | `LENGUA` + plataforma china nombrada |
| [`EduAgentX-Remake/EduAgentX-BackEnd`](https://github.com/EduAgentX-Remake/EduAgentX-BackEnd) | `31` | 🔴 **SIN FICHERO DE LICENCIA** (`404` en `5` rutas) | — | `main` | backend de agentes educativos: Spring AI + LangGraph4j + RAG + `7` microservicios | **APAC** | `LENGUA` |
| [`THU-MAIC/SimClass`](https://github.com/THU-MAIC/SimClass) | `21` | 🔴 **SIN FICHERO DE LICENCIA** (`404` en `5` rutas) | — | `main` | simulación de aula multi-agente (artículo NAACL 2025) | **APAC** | `ORG` — Univ. Tsinghua |
| [`XueHua-s/ouchn-learn`](https://github.com/XueHua-s/ouchn-learn) | `20` | **MIT** | `1.066 B` · `f9e894362fbc` | `main` | agentes para la Universidad Nacional Abierta de China (国开大) | **APAC** | `ORG` — institución estatal nombrada |
| [`KayvanShah1/VirtuTA`](https://github.com/KayvanShah1/VirtuTA) | `10` | **MIT** | `1.068 B` · `9182ffc261fc` | `main` | ayudante docente virtual que responde dudas de curso | **Global** | 🔴 ninguna prueba regional |
| [`jmatias2411/Taller-AgenteIA`](https://github.com/jmatias2411/Taller-AgenteIA) | `8` | **MIT** | `1.077 B` · `f594c3d75802` | `main` | «Orion», agente de IA local con herramientas, material de taller | **LATAM** | `LENGUA` (castellano) |
| [`forgemorrow/Chinese-Teaching-AI-Agent`](https://github.com/forgemorrow/Chinese-Teaching-AI-Agent) | `8` | **MIT** | `1.068 B` · `2e7ffdde3eb5` | `main` | preparación de clase de lengua china para K-12 | **APAC** | asignatura nacional nombrada |
| [`microsoft/Agentic-Shiksha`](https://github.com/microsoft/Agentic-Shiksha) | `5` | **MIT** | `1.146 B` · `2b452eff3b3f` | `main` | enseñanza y aprendizaje agéntico (*shiksha* = educación) | **APAC** | nombre en sánscrito/hindi; 🔴 dueño es `microsoft`, **no** una entidad india |
| [`AidanandMe/ai-literacy-guardian`](https://github.com/AidanandMe/ai-literacy-guardian) | `4` | **MIT** | `1.061 B` · `087c5e273423` | `main` | sistema multi-agente que enseña alfabetización en IA | **Global** | 🔴 ninguna prueba regional |
| [`programadores-obreros/Agente-editor-inet`](https://github.com/programadores-obreros/Agente-editor-inet) | `4` | **GPL-3.0** | `35.149 B` · `3972dc9744f6` | `main` | «Tecnia Bot», asistente educativo para enseñar Arduino y ESP32 | **LATAM** | `ORG` — INET, Inst. Nacional de Educación Tecnológica (Argentina) |
| [`OrlandContreras/rag-agent-crew`](https://github.com/OrlandContreras/rag-agent-crew) | `1` | **MIT** | `1.084 B` · `939e79e1a619` | `main` | multi-agente RAG educativo 100 % local: CrewAI + Ollama + Qdrant | **LATAM** | `LENGUA` (castellano) |
| [`LabSirius/TutorIA`](https://github.com/LabSirius/TutorIA) | `0` | **MIT** | `1.069 B` · `346d7b5d3913` | `main` | agente tutor virtual autónomo para **educación superior rural** | **LATAM** | `LENGUA` + objeto declarado (rural) |

**`16` filas. `11` con concesión byte-leída, `3` sin fichero de licencia en `5` rutas probadas, `2`
declaradas sin región.** 🔴 **Ninguna fila es de cabecera ni de ejemplo.**

### 🔴 Lo que este estante NO demuestra, dicho antes de que nadie lo venda

**`19` de los `20` repositorios que las piernas de vocabulario devolvieron YA ESTABAN en esta KB**
(`grep -rF` *slug* a *slug*). El único nuevo es `datawhalechina/Agent-Learning-Hub` y **no es un agente**
(ficha en `repos/foundations.md`). ⇒ 📌 **`91-L1`: el cero agéntico de los `22` pases anteriores NO era
del vocabulario. `90-L1` queda corregida.** 🔴 **Y la forma del estante lo confirma: entre `DeepTutor`
(`68.585★`) y el siguiente (`514★`) hay un factor de `133×`, y de las `16` filas, `9` están por debajo de
`40★`.** **No hay capa media. Hay un ancla y una cola de proyectos de una persona**, y presentarlo como
«ecosistema» a un cliente sería falso.

### 🟢 La remedida que sí mueve un número

`HKUDS/DeepTutor` pasó de **`60.684★` (`p919`, 2026-11-19)** a **`68.585★` hoy**: **`+7.901`, `+13,0 %` en
`32` días**, con empuje de hoy mismo. 🔵 **Es la única ancla de esta KB que crece.** Las otras nueve
remedidas se mueven `+1` o `0`. 🔴 **Y una lleva parada `4` años y `6` meses:
`masakhane-io/masakhane-mt`, último empuje `2022-06-14`** — se mantiene en el estante por ser el único
activo africano permisivo, **con la fecha delante y sin presentarlo como proyecto vivo.**

## Pase 92 (`p1130`, 2026-12-21) — 🥇🥇🥇 TRES INSTRUMENTOS INDEPENDIENTES DICEN «SIN LICENCIA» SOBRE UN REPOSITORIO QUE CONCEDE MIT EN TEXTO COMPLETO, Y EL QUE LO DESTAPA ES LA CONSTANTE DE `164` PALABRAS DEL `p1129`

🔵 Sobre `compose/predicciones_p1130.md` (**`11.310 B`**, `sha256₁₂ 968a1e079209`, `2026-12-21T17:38:59Z`)
sellado **antes** de la primera búsqueda web y de la primera llamada a la API de GitHub; copia fuera del
repo. Ruido local `#467`–`#472`, siguiente libre **`#473`**. Instrumento:
`compose/code/p1130-license-outside/` (cinco etapas, las cinco conservadas) y
`compose/code/p1130-apache-constant/`.

**La nominación `1` del `p1129` pedía una pregunta medible y barata: de los `24` del estante, cuántos
declaran licencia FUERA del fichero de licencia. El sobre dijo `5`. Son `15`.** El recuento se falló por
`10`; **lo que importa no es el recuento, es UNA de las filas.**

### 🥇🥇🥇 `92-L1` — LA AUSENCIA DE FICHERO DE LICENCIA NO ES AUSENCIA DE CONCESIÓN, Y TRES CANALES SE EQUIVOCAN A LA VEZ

`EduAgentX-Remake/EduAgentX-BackEnd` (`31★`) está publicado en esta KB desde el `p1129` como
🔴 **«SIN FICHERO DE LICENCIA (`404` en `5` rutas)»**. Hoy, en su `README.md` de **`33.991 B`**, línea
`1138`, hay una sección `## 许可证` y dentro, entre vallas de código, **el texto ÍNTEGRO de la licencia
MIT** con su titular (`Copyright (c) 2025 LuciusWan`).

**La prueba de que es una CONCESIÓN y no una MENCIÓN es el instrumento que el `p1129` creó para otra
cosa:** el normalizador de `P817` sobre ese bloque en línea da **`164` palabras**, el valor exacto que el
`p1129` midió en `10` de `11` ficheros MIT de cuatro regiones. 📌 **`91-L2` deja de ser una descripción y
pasa a ser un DETECTOR: un bloque de texto que normaliza a `164` palabras ES la concesión MIT, esté donde
esté.**

**Y los tres canales que fallan son independientes entre sí:**

| Canal | Qué dice de `EduAgentX-BackEnd` | Por qué falla |
|---|---|---|
| La puerta de `5` rutas de `P816` (`LICENSE`, `.md`, `.txt`, `COPYING`, `LICENCE`) | `404` en las `5` ⇒ «sin licencia» | sólo mira nombres de fichero de licencia |
| `gh api search/repositories` (el canal que `91-L4` abrió) | `license.spdx_id` = **`null`** | la API lee el FICHERO, no el `README` |
| Esta KB, desde el `p1129` | «SIN FICHERO DE LICENCIA» | heredó la conclusión del primero |

🔴 **Nótese la trampa: los tres coinciden, y la coincidencia parece corroboración. No lo es — los tres
leen la misma cosa.** ⇒ 📌 **`92-L1`: cuando varios instrumentos comparten el mismo predicado, su acuerdo
no añade evidencia. `P816` necesita un SEXTO paso, y está escrito en `P819`.**

### 🥇🥇 `92-L2` — UNA FILA DE ESTE ESTANTE TIENE DOS CONCESIONES POR TIPO DE FICHERO, Y ESTA KB PUBLICA SÓLO LA MITAD QUE NO SIRVE

`programadores-obreros/Agente-editor-inet` (`4★`, LATAM, INET Argentina) está publicado como
**`GPL-3.0`**, leído de su `LICENSE`. Su `README` declara, en su propia sección de licencia, **licencia
doble por tipo de fichero**: **código** (`opencode/tool/*.ts`, `install/*.{sh,ps1}`) → **GPLv3**;
🟢 **contenido educativo (skills, agente, comandos, docs `.md`) → `CC BY-SA 4.0`, en un fichero
`LICENSE-CONTENT` que la puerta de `5` rutas NO prueba.**

🔴 **La mitad que esta KB publicaba es la que menos sirve a un estudio.** Lo reutilizable de un material
docente es el CONTENIDO, y ese lado es `CC BY-SA 4.0`. 🔵 **Ambas son copyleft, así que el riesgo no
cambia de signo; lo que cambia es QUÉ obliga a qué, y eso es lo que se pone en una propuesta.**

### 🔴 `92-L3` — UNA FILA SE CONTRADICE A SÍ MISMA ENTRE CANALES, Y NO SE ADJUDICA: SE PUBLICA LA CONTRADICCIÓN

`CAHLR/OATutor` (`293★`, UC Berkeley): su fichero de licencia dice **MIT** (`1.105 B`, byte-leído en el
`p1129`); su `README`, línea `59`, dice literalmente que *«this repository is made available under the
Creative Commons Attribution 4.0 International (CC BY 4.0) license»*. ⚠️ **Dos concesiones distintas
sobre el mismo repositorio y en la misma rama `main`.** 🔵 **No se elige una. Se publican las dos con su
localización exacta y se dice que quien reutilice debe preguntar al autor** — que es lo que un estudio
tiene que hacer de todos modos.

### Las filas del estante que CAMBIAN por lo medido hoy

| Agente | ★ (hoy) | Lo que esta KB decía | Lo que hoy está MEDIDO | Dónde vive la concesión |
|---|---|---|---|---|
| [`EduAgentX-Remake/EduAgentX-BackEnd`](https://github.com/EduAgentX-Remake/EduAgentX-BackEnd) | `31` | 🔴 sin fichero de licencia | 🟢 **MIT concedida** (`164` palabras normalizadas) | `README.md` línea `1138`, sección `## 许可证` |
| [`programadores-obreros/Agente-editor-inet`](https://github.com/programadores-obreros/Agente-editor-inet) | `4` | `GPL-3.0` | 🟢 **doble: `GPL-3.0` (código) + `CC BY-SA 4.0` (contenido)** | `LICENSE` + **`LICENSE-CONTENT`** |
| [`CAHLR/OATutor`](https://github.com/CAHLR/OATutor) | `293` | `MIT` | ⚠️ **`MIT` en el fichero y `CC BY 4.0` en el `README`** | `LICENSE` vs `README.md` línea `59` |
| [`HKUDS/DeepTutor`](https://github.com/HKUDS/DeepTutor) | **`68.587`** | `Apache-2.0` (`11.408 B`) | ⚠️ **Apache-2.0 NO canónica: `2` palabras añadidas** | `LICENSE`, `1.396` palabras frente a `1.394` |

**`4` filas cambian. Ninguna fila es de cabecera ni de ejemplo.** 🔵 **Las `12` restantes del estante del
`p1129` se mantienen tal cual y no se reescriben.**

### 🔴 El cero agéntico cumple VEINTICUATRO pases, y hoy se mide con dos piernas de prosa

Las dos consultas que el disparador obliga (`top open source AI agents education 2026 github MIT` y
`github trending education AI 2026`) devolvieron **`0` agentes educativos nuevos**. Lo que devolvieron:
`OpenHands`, `Hermes`, `OpenClaw`, `Browser-Use`, `Aider` — **agentes genéricos, ninguno educativo**
(novena medición de la primera consulta, y el resultado no se mueve). Los dos *slugs* con pinta de
nuevos **ya estaban en esta KB**: `GarethManning/education-agent-skills` en **`89` ficheros** y
`Berserk-hub/moodle-ai-skill-navigator` en **`7`**. ⇒ 📌 **La nominación `5` del `p1129` tenía razón y el
disparador ordena una pierna agotada; se paga una vez y se dice.**

### 🔴 `92-L4` — ESTA KB PUBLICA EN `7` FICHEROS UN *SLUG* QUE NO EXISTE, Y UNA BÚSQUEDA DE HOY LO SIGUE RECOMENDANDO

`Berserk-hub/moodle-ai-skill-navigator`: `git ls-remote … HEAD` ⇒ **`rc=128`, `sha` vacío** — **la misma
firma exacta que el control inventado `gmilano/repo-inventado-control-p1130`**, mientras
`GarethManning/education-agent-skills` da `rc=0` y `sha 17b648edd3ae` ⇒ el instrumento discrimina.
🔴 **Y el canal que lo trajo lo trajo HOY: la búsqueda de prosa lo describe como *«AI-powered Moodle
plugin for tutoring, quizzes, mind maps, RAG»* en presente.** ⇒ 📌 **Un buscador describe en presente
repositorios que ya no resuelven; la prosa no tiene instrumento de vida y `git` sí.**

## Pase 93 (`p1131`, 2026-12-21) — 🥇🥇🥇 EL CERO AGÉNTICO CUMPLE VEINTICINCO PASES, Y HOY LO ACOMPAÑA UNA CORRECCIÓN QUE AFECTA A TODAS LAS FILAS DE ESTE FICHERO: EL NÚMERO CON EL QUE ESTA CASA CLASIFICA CONCESIONES ESTABA MUTILADO

🔵 Sobre `compose/predicciones_p1131.md` (`7.909 B`, `sha256₁₂ d175237e3400`, `2026-12-21T18:37:01Z`),
sellado antes de la primera búsqueda y de la primera llamada a la API. Detalle completo en
`agents/trending.md` `p1131` y `repos/trending.md` `p1131`.

### 🔴 El cero agéntico educativo, DÉCIMA medición de la misma consulta

`top open source AI agents education 2026 github MIT` → **`0` anclas educativas nuevas** (décima vez).
Lo que devuelve es agentes **generales** (`OpenHands` MIT, `Flowise` MIT, `browser-use`, `Agno`,
`Dify` con Apache *modificada*, `Aider` Apache-2.0) y directorios que no publican licencia por fila.
`github trending education AI 2026` → `0` nuevos; **todo lo nombrado ya está en casa**.
📌 **No se añade ninguna fila de agente este pase, y se dice por qué: no se encontró ninguna.
Menos filas reales siempre es mejor que relleno.**

### 🥇🥇🥇 `93-L1` — LA CORRECCIÓN QUE TOCA A TODO ESTE FICHERO

El normalizador heredado (`62-L6`) borraba **cualquier línea que empezara por «copyright»**, y en un
`Apache-2.0` canónico el ajuste de línea pone esa palabra al principio de **la concesión de §2** y de la
cola de la definición de **«Work»** (§1). ⇒ **`1.394` no era la constante: era el texto operativo menos
`22` palabras.** La constante real, con el normalizador corregido, es **`1.416`**, y se sostiene **`13` de
`13`** ficheros canónicos. **`MIT` nunca sufrió el defecto** (la palabra sólo encabeza la línea del
titular) y su constante corregida es **`165`**, confirmada `4` veces hoy.
🔴 **Lección transportable a toda la KB: un sesgo CONSTANTE es indistinguible de una CONSTANTE.**

### Las filas del estante que CAMBIAN por lo medido hoy

Cinco filas publicaban ausencia de licencia y **no era cierto** (censo completo de `57` en
`repos/trending.md` `93-R3`). Adjudicadas contra los bytes servidos:

| Repo | Decía | Concede de verdad | Bytes · `sha256₁₂` | Para un encargo |
|---|---|---|---|---|
| [`CAHLR/OATutor`](https://github.com/CAHLR/OATutor) | sin licencia | **MIT** | `1.105` · `5baaaf977a28` | 🟢 usable y re-licenciable |
| [`Cooperation-org/ctdl-extract-demo`](https://github.com/Cooperation-org/ctdl-extract-demo) | sin licencia | **MIT** | `1.089` · `6c81c0117d62` | 🟢 usable y re-licenciable |
| [`eecs-autograder/autograder-server`](https://github.com/eecs-autograder/autograder-server) | sin licencia | **LGPL** | `7.652` · `b96e8c21c928` | ⚠️ enlazable, no absorbible |
| [`ponlawat-w/moodle-local_accessibility`](https://github.com/ponlawat-w/moodle-local_accessibility) | sin licencia | **GPL-3.0** | `35.178` · `ccb349b4132e` | ⚠️ copyleft fuerte |
| [`sira313/rapkumer`](https://github.com/sira313/rapkumer) | sin licencia | 🔴 **a medida, NO COMERCIAL** | `3.140` · `20fd75bb90bb` | 🔴 **descartar para cliente** |

🔴 **`93-L7`: «sin licencia» no es un hueco neutro, es un riesgo de signo desconocido** — y en `rapkumer`
el signo era el peligroso (§3 `LARANGAN PENGGUNAAN KOMERSIAL`, prohibición expresa de uso comercial).

### 🔴 La ficha de `Agente-editor-inet` estaba a medias

[`programadores-obreros/Agente-editor-inet`](https://github.com/programadores-obreros/Agente-editor-inet)
(`143` refs, vivo) concede **DOBLE**: **`GPL-3.0` íntegra** para el código (`LICENSE`, `35.149 B`,
`sha256₁₂ 3972dc9744f6`) y **`CC BY-SA 4.0`** para el contenido (`LICENSE-CONTENT`, `20.138 B`,
`sha256₁₂ 28a9529c7d0b`, **`2.218`** palabras operativas). ⇒ **`G1130-2` CERRADA.** **Quien lo tratara como
«el repo CC BY-SA» estaría ignorando que el código es copyleft fuerte.**

## Pase 94 (`p1132`, 2026-12-21) — 🥇🥇🥇 EL CERO AGÉNTICO SE ROMPE EN EL PASE VEINTISÉIS, Y LO ROMPE CAMBIAR EL OBJETO DE LA PREGUNTA DE «AGENTE» A «FUNCIÓN»

🔵 Sobre `compose/predicciones_p1132.md` (**`9.597 B`**, `sha256₁₂ ce70a8779229`, `2026-12-21T19:36:54Z`),
sellado antes de la primera búsqueda web y de la primera llamada a `raw`; copia fuera del repo.
Detalle completo en `agents/trending.md` `p1132` y `repos/trending.md` `p1132`.
Instrumentos: `compose/code/p1132-constante-barrido/` (**tres clasificadores de sección, `v1` y `v2`
FALLIDOS y conservados**, `17` asertos en verde), `compose/code/p1132-funcion-agentes/` y
`compose/code/p1132-apache-segunda-poblacion/` (**`v1` FALLIDO y conservado**).

### 🔴 Las consultas que el encargo manda, con su ORDINAL — un cero repetido con denominador es información

`top open source AI agents education 2026 github MIT` → **undécima** medición, **`0`** anclas educativas
nuevas. Devuelve agentes **generales** (`OpenHands` MIT `86.9k★`, `Flowise` MIT `51k★`, `Pydantic AI`,
`Ollama`, `Langflow`) y directorios que no publican licencia por fila; `Dify` **no es MIT** (licencia
propia basada en Apache-2.0 con condiciones añadidas). `github trending education AI 2026` → **`0`**
nuevos: `DeepTutor`, `education-agent-skills`, `moodle-ai-skill-navigator`, `llamatutor`,
`generative-ai-for-beginners`, `AI-For-Beginners` **ya están todos en casa**.
📌 **`94-P7` ACERTADA en las tres piernas saturadas.**

### 🥇🥇🥇 `94-L3` — Y SIN EMBARGO EL CERO CAE, PORQUE LA PREGUNTA ERA EL PROBLEMA

Aplicada la lección `93-L8` (cambiar el OBJETO, no el método), se preguntó por **FUNCIÓN** y no por
«agente educativo»: `automated grading`, `exam question generation`, `dropout prediction`.
**Nadie publica un repositorio llamándolo «agente educativo»: lo llama por la TAREA.**
Umbral declarado en el sobre: `≥2` ⇒ el cero era de vocabulario. **Medido: `2`.**

| Agente / función | Repo | Licencia (BYTES LEÍDOS) | Palabras norm. | Vivo | Para un encargo |
|---|---|---|---|---|---|
| Corrección automática de tareas con LLM | [`anand-kamble/automatic-grading-using-llm`](https://github.com/anand-kamble/automatic-grading-using-llm) | **MIT** · `1.069 B` · `sha256₁₂ 65f28d5ea9be` | **`165`** ✅ | 🟢 `main` | 🟢 **usable y re-licenciable**; proyecto de máster, `0★`, **empuje rancio** ⇒ sirve de ARRANQUE, no de base |
| Generación de ítems de examen sobre RAG | [`tinbyte/rag_sql_quiz_generation`](https://github.com/tinbyte/rag_sql_quiz_generation) | **MIT** · `1.077 B` · `sha256₁₂ aa2b8ff63be6` | **`165`** ✅ | 🟢 `main` | 🟢 **usable y re-licenciable**; opción múltiple + abierta con dificultad parametrizable |
| Corrección asistida con humano en el bucle (OMR + LaTeX) | [`Integrated-Intelligence-Lab/llm_assisted_grading`](https://github.com/Integrated-Intelligence-Lab/llm_assisted_grading) | 🔴 **NINGUNA** — escalera de `9` rutas Y **clon completo** Y `README` de `194` líneas | — | 🟢 `main`, **`86` ficheros, último commit `2026-02-06`** | 🔴 **NO usable: sin concesión, todos los derechos reservados por defecto** — y es el más sustancial de los cinco |
| Generación de contenido y preguntas (NUS) | [`AY2324S2-DSA4213-TeamBloopers/Intelli-Exam`](https://github.com/AY2324S2-DSA4213-TeamBloopers/Intelli-Exam) | 🔴 **NINGUNA** (clon, `31` ficheros) | — | 🟢 `main`, último commit `2024-08-03` | 🔴 **NO usable**, y además su propio `README` (línea `126`) declara un límite de **derechos sobre el CONTENIDO** |
| Generación de exámenes desde PDF/diapositivas | [`sam-k0/ExamGen`](https://github.com/sam-k0/ExamGen) | 🔴 **CC BY-NC 4.0** · `LICENSE.md` `19.341 B` · `sha256₁₂ c342eb23b484` | `2.647` | 🟢 `master` | 🔴🔴 **DESCARTAR PARA CLIENTE: NonCommercial. Y el buscador lo dio como «licencia no mostrada».** |

🟢 **Control de instrumento en la misma corrida:** `gmilano/repo-inventado-control-1132` → `rc=128`,
**MUERTO**. El oráculo discrimina, así que los cinco `rc=0` son existencia, no cortesía.
🔴 **Método, y es el de esta casa, no uno nuevo: `git ls-remote --symref` como ÚNICO oráculo de
existencia (`Gap 253`), `rc` capturado SIN tubería (`93-L6`), bytes por `raw` con el CÓDIGO HTTP como
discriminador (`P823`), y clon cuando la escalera dice «ninguno» (`92-L1`).**
⚠️ **Dos de las cinco ramas por defecto NO son `main`** (`master` en `ExamGen`): iterar `main`/`master`
a ciegas habría fabricado un falso «sin concesión» justo en el repositorio NO COMERCIAL, que es el
peligroso.

### 🔴 `94-L4` — EL CANAL QUE DA SUMINISTRO DA TRAMPAS AL MISMO RITMO, Y HAY QUE DECIRLO ASÍ

De `5` candidatos nuevos: **`2` usables**, **`2` sin concesión**, **`1` NO COMERCIAL disfrazado de
hallazgo**. ⇒ **la tasa de aprovechamiento de la pierna por función es `2/5`, no `5/5`**, y el
resumen del buscador describía los cinco en presente y sin signo. **Segunda trampa NonCommercial de
esta KB tras `sira313/rapkumer` (`p1131`)** ⇒ 📌 **`93-L7` se refuerza con un caso de OTRA región y
OTRO canal: «licencia no mostrada» no es un hueco neutro, es riesgo de signo desconocido.**

### 🟢 Y de paso, tercera y cuarta confirmación de la constante `MIT = 165` FUERA de las tablas de esta KB

`1.069 B` (titular *Anand Kamble*, 2024) y `1.077 B` (titular *BOUHLALI Abdelfattah*, 2025) son
**`8 B` distintos** y dan **el MISMO `165`**. ⇒ **la línea del titular era toda la diferencia, otra vez**
(`62-L6` / `93-L1`), y ahora medido sobre dueños que esta KB no había tocado nunca.

## Pase 95 (`p1133`, 2026-12-21) — 🥇🥇🥇 LA NOMINACIÓN MANDÓ CLASIFICAR `590` CASOS Y ESA POBLACIÓN NO EXISTE BAJO NINGÚN OPERADOR: EL PROPIO GUION DEL `p1132`, SOBRE EL CORPUS QUE EL `p1132` DEJÓ COMMITEADO, DEVUELVE `1.336`

🔵 Sobre `compose/predicciones_p1133.md` (`9.085 B`, `sha256₁₂ 257951d5b4bf`, `2026-12-21T20:36:02Z`),
sellado ANTES de la primera búsqueda web y de la primera llamada a la API de GitHub, copia fuera del repo.

🔴 **VIGÉSIMO SÉPTIMO pase consecutivo sin un agente educativo nuevo bajo concesión permisiva, y por
primera vez el cero se publica junto a la razón de que la pregunta de este pase NO era por agentes.**
La nominación `3` del `p1132` ordenó preguntar por **FUNCIÓN**, no por «agente». Las cinco funciones que
quedaban rindieron **`2` anclas permisivas vivas y nuevas** — y **ninguna de las dos es un agente**: son un
detector determinista y una plataforma de gestión de casos. 📌 **Se apunta como SUMINISTRO, no como capa
agéntica, y la distinción se mantiene aunque abulte menos.**

| Artefacto | Repo | Concesión (verificada en esta sesión) | Función | Qué es y qué NO es |
|---|---|---|---|---|
| **Lichen** | https://github.com/Submitty/Lichen | **BSD 3-Clause** (`1.500 B`, `LICENSE`, `head ceb38bea2e68`, rama `main`) | detección de plagio | 🟢 **ANCLA NUEVA PARA ESTA KB** (`0` apariciones previas, medido). Detector de similitud del sistema de entregas **Submitty**. 🔴 **NO es un agente**: no hay modelo de lenguaje ni bucle de decisión. 🔵 Su `Copyright (c) 2018,` está **VACÍO de titular** — y aun así la concesión es completa |
| **SSP (Student Success Plan)** | https://github.com/Jasig/SSP | **Apache-2.0** (`11.359 B`, `head 711244dc0d6d`, rama `master`, **`1.416` palabras bajo el normalizador de esta casa**) | orientación académica / alerta temprana | 🟢 **ANCLA NUEVA Y LA MÁS VALIOSA DEL PASE** (`0` apariciones previas). Gestión de casos de orientación con alerta temprana e integración con el SIS. 🔴 **NO es un agente** y 🔴 **su actividad NO se publica**: `gh api` sobre repos fuera de ámbito da `403` (`G1131-3`) |
| **Dolos** | https://github.com/dodona-edu/dolos | **MIT** (`1.084 B`, `head 75751e523cb8`, `164` palabras por partición de espacio) | detección de plagio | 🔵 **YA EN LA KB** (`37` apariciones, medidas antes de buscar). Re-verificado este pase por el único canal admitido. Universidad de Gante |
| **JPlag** | https://github.com/jplag/JPlag | **GPL-3.0** (`35.141 B`, `sha256₁₂ 589ed823e9a8`) | detección de plagio | 🔴 **COPYLEFT ⇒ no es base para producto cerrado.** 🥇 **Y es el hallazgo lateral del pase: su GPL-3.0 NO es byte-idéntica a la de `ucfopen/UDOIT` (`35.147 B`) — difieren `6 B`** (ver `repos/foundations.md` `p1133`) |

🔴 **LO QUE NO RINDIÓ, DICHO CON EL SLUG Y EL CÓDIGO DE SALIDA, QUE ES LO ÚNICO QUE DISTINGUE UN CERO DE UN
SILENCIO:** `generación de IEP` ⇒ `IEPCoPilot/IEPCoPilot.AI` **`rc=128`** (no existe; el único hallazgo de
la pierna era una cita de tercero, no un repositorio). `remediación de accesibilidad` ⇒ el único artefacto
educativo real es `ucfopen/UDOIT`, **GPL-3.0 y YA en la KB**. `horario y calendario` ⇒ `UniTime/unitime`,
**Apache-2.0 y YA en la KB con puerta propia**.

🥇 **MINA `#502`, Y ES LA MÁS CARA DEL PASE PARA QUIEN COMPRE ESTA KB: UN CAMBIO DE NOMBRE DE
ORGANIZACIÓN CONVIERTE UN PROYECTO VIVO EN TRES TUMBAS.** `Unicon/SSP`, `Apereo/SSP` y `apereo/ssp` dan
los tres **`rc=128`**; el proyecto vive en **`Jasig/SSP`**. ⇒ 📌 **`3` de `4` rutas plausibles son
sepulcros y la pierna de orientación llevaba pases declarándose vacía por buscar bajo el dueño de hoy en
vez del de 2013.** 🔴 **Esta KB NO puede afirmar que otras lagunas suyas no sean del mismo tipo: lo que
está medido es este caso.**

## Pase 96 (`p1134`, 2026-12-21) — 🥇🥇🥇 EL CENSO DE AGENTES SE CIERRA POR UN CANAL QUE ESTA CASA CREÍA PROHIBIDO, Y LOS `13` QUE SUPERAN EL UMBRAL YA ESTABAN TODOS DENTRO

🔵 **Canal nuevo y declarado (`96-L4`):** `gh api -X GET search/repositories`. **`G1131-3` decía «métricas por
API de GitHub ⇒ `403`» y es DEMASIADO ANCHO: el `403` es del endpoint `/repos/{owner}/{repo}` sobre repos
fuera de ámbito; `/search/repositories` responde sin problema desde esta sesión.** ⇒ 📌 **Un hueco
declarado contra «la API» cerró un canal que estaba abierto. La lección de la obligación `75` otra vez:
se declara el ENDPOINT, no «la API».**

**Operador del censo, declarado:** `q='AI tutor education stars:>=100'`, `per_page=100`; concesión por el
campo `license.spdx_id` del buscador, **y en `3` casos contrastada contra `raw.githubusercontent.com`
(`LICENSE` ⇒ `200` en los tres)**. Vida por `git ls-remote --symref`. **Control inventado
`gmilano/repo-inventado-control-96` ⇒ MUERTO**, luego el instrumento discrimina.

| Agente / tutor | Repo | ★ | Licencia | Qué es | Apariciones previas en esta KB |
|---|---|---|---|---|---|
| Mr. Ranedeer AI Tutor | `https://github.com/JushBJJ/Mr.-Ranedeer-AI-Tutor` | 29.515 | 🔴 **NONE** | Tutor personalizable por *prompt*, el más estrellado del umbral | `86` |
| ChatTutor | `https://github.com/HugeCatLab/ChatTutor` | 1.334 | 🔴 AGPL-3.0 | Tutor conversacional; copyleft de red ⇒ **no componible por Globant sin abrir** | `149` |
| tutor-gpt | `https://github.com/plastic-labs/tutor-gpt` | 938 | 🔴 GPL-3.0 | Tutor con teoría de la mente | `148` |
| Open TutorAI CE | `https://github.com/Open-TutorAi/open-tutor-ai-CE` | 127 | 🟢 **BSD-3-Clause** | Edición comunitaria de plataforma tutora | `203` |
| BloomTutor | `https://github.com/Li-Evan/BloomTutor` | 385 | 🟢 **MIT** | Tutor guiado por taxonomía de Bloom; `LICENSE` `200` verificado | `68` |
| whiteboard-ai-tutor | `https://github.com/molly554/whiteboard-ai-tutor` | 644 | 🟢 **MIT** | Tutor sobre pizarra compartida | `63` |
| OpenTutor | `https://github.com/zijinz456/OpenTutor` | 214 | 🟢 **MIT** | Tutor abierto de propósito general | `453` |
| AI-Powered-Video-Tutorial-Generator | `https://github.com/AkshitIreddy/AI-Powered-Video-Tutorial-Generator` | 323 | 🟢 **MIT** | Genera videotutoriales desde texto | `32` |
| ai-study-agent | `https://github.com/lynote-ai/ai-study-agent` | 514 | 🟢 **MIT** | Agente de estudio con plan y seguimiento | `15` (por *slug* completo) |
| TeachMeCoding | `https://github.com/liangxiao777/TeachMeCoding` | 225 | 🟢 **Apache-2.0** | Tutor de programación; `LICENSE` `200` verificado | `2` (por *slug* completo) |
| universal-examprep-skill | `https://github.com/ZeKaiNie/universal-examprep-skill` | 706 | 🟢 **MIT** | Habilidad de preparación de exámenes | `126` |
| studypal | `https://github.com/zjmdong/studypal` | 125 | 🟢 **Apache-2.0** | Compañero de estudio; `LICENSE` `200` verificado | `4` (por *slug* completo) |
| kaogong-school | `https://github.com/yijiejiang/kaogong-school` | 223 | 🟢 **MIT** | Preparación de oposición pública china | `5` (por *slug* completo) |

🔴 **`96-PW` FALLA, Y FALLA EN EL SIGNO CONTRARIO AL DECLARADO.** El sobre pre-registró **`2` repositorios
permisivos nuevos (≥`100`★) ausentes de la KB** y declaró que, si fallaba, fallaría **por defecto**.
**Medido: `0` de `13` son nuevos — los trece ya estaban, con `2` a `453` apariciones.** ⇒ **Error `−2`:
sobreestimación, no subestimación.** **La dirección declarada queda REFUTADA y no se reescribe el umbral.**

🟢 **Lo que sí vale para vender:** de los `13`, **`10` son permisivos** (`8` MIT, `2` Apache-2.0) **más `1`
BSD-3**, y **`3` son inservibles para composición cerrada** (`NONE`, AGPL-3.0, GPL-3.0). **La proporción
permisiva del estante de TUTORES (`11/13`) es la inversa de la del estante de PLATAFORMAS (`0/n`, duodécimo
pase).** 📌 **Regla de venta derivada: en educación lo permisivo está en la capa de AGENTE, no en la de
SISTEMA; cualquier propuesta que prometa personalizar el LMS choca con copyleft, y la que se monte por
encima del LMS no.**

🔎 **MINA `#504` — MI PROPIO `grep` DE NOVEDAD CUENTA DE MÁS POR NOMBRE Y DE MENOS POR *SLUG*.**
`grep -ioF` del nombre corto da `4`, `8` y `13` apariciones para `TeachMeCoding`, `studypal` y
`kaogong-school`; por *slug* completo dan **`2`, `4` y `5`**. **El nombre corto casa texto que no es el
repositorio.** 🟢 **La conclusión NO cambia (todos siguen presentes), pero el número publicado es el del
*slug*, que es el que identifica.**

🔎 **MINA `#505` — `total_count` del buscador es sensible a la FORMA de la consulta, no sólo al idioma.**
`AI tutor education` ⇒ `1.851`; `education artificial intelligence teachers` ⇒ `25`. **Cuatro palabras de
contenido en el mismo idioma hunden el censo dos órdenes de magnitud.** ⚠️ **Se declara ANTES de usar
ninguna de las dos como base de una afirmación regional.**

## Pase 97 (`p1135`, 2026-12-21) — 🥇🥇🥇 EL CENSO CJK QUE LLEVABA CINCO PASES «CERRADO POR CANAL» DA `31` FILAS SOBRE `100`★, Y DOS DE SUS TRES PIERNAS SON LA MISMA PIERNA

🟢 **`G1134-3` PAGADO Y CERRADO, que era la nominación `1` del `p1134`.** `911-G3` llevaba **cinco pases**
declarada inalcanzable «por la API de GitHub»; el `96-L4` demostró que el *endpoint* `/search/repositories`
estaba abierto, y este pase lo usa. **Instrumento escrito y ejecutado: `compose/code/p1135-cjk/censo.sh`
+ `extraer.sh`.** Las tres consultas respondieron **`rc=0`, ningún `403`** ⇒ 🟢 **`97-P1` ACIERTO, tercera
confirmación de `96-L4`.**

| Pierna | Consulta | `total_count` | Filas ≥ `100`★ en página | Veredicto |
|---|---|---|---|---|
| **Japonés** | `教育 AI` | **`1.353`** | **`21`** | 🔴 **NO es una pierna japonesa — ver abajo** |
| **Chino** | `教育 人工智能` | **`133`** | **`10`** | 🟢 Pierna real |
| **Coreano** | `교육 인공지능` | **`47`** | **`0`** | 🟢 Pierna real, y da CERO |

🔴 **PRIMER HALLAZGO, Y DESCALIFICA UN TERCIO DEL ENCARGO: `教育` ES LA MISMA CADENA EN JAPONÉS Y EN
CHINO.** Medido con `comm -12` sobre los `100` primeros de cada pierna: **`16` *slugs* compartidos**, y la
cabeza ≥ `100`★ es **la misma** (`fighting41love/funNLP` `85.173`★, `Dujltqzv/Some-Many-Books` `27.589`★,
`cirosantilli/china-dictatorship` `3.418`★, `gege-circle/.github` `2.171`★). 🟢 **Control que lo prueba:
`comm -12` entre coreano y chino da `0`** — el *hangul* sí separa. ⇒ 📌 **Las «tres piernas CJK» de
`911-G3` son DOS: una ideográfica (ja+zh confundidas) y una coreana. Un plano escrito en caracteres Han no
se puede dividir por país con una consulta de texto.**

### 🔵 Filas NUEVAS que el censo aporta — `6`, todas con *slug* vivo y licencia servida verificada

**Canal `A`: `git ls-remote --heads` ⇒ VIVO. Canal `B`: `curl -sf` sobre `raw.githubusercontent.com`,
`5` nombres de fichero × `2` ramas. Instrumento: `compose/code/p1135-anclas/verificar.sh`.**

| Repo | ★ | Licencia | `LICENSE` servido | Palabras norm. | Qué es |
|---|---|---|---|---|---|
| [`nicejade/gpt-wordbook`](https://github.com/nicejade/gpt-wordbook) | `216` | **MIT** | `200`, `1.076` B | **`165`** | Vocabulario de inglés generado por LLM; análisis léxico profundo por palabra |
| [`liangdabiao/AI-generated-English-podcast-videos`](https://github.com/liangdabiao/AI-generated-English-podcast-videos) | `197` | **MIT** | `200`, `1.061` B | **`165`** | Genera vídeo educativo corto de inglés: diálogo a dos voces, locución e imágenes |
| [`Haleshot/Deep-ML`](https://github.com/Haleshot/Deep-ML) | `104` | **MIT** | `200`, `1.065` B | **`165`** | Plataforma de retos de *deep learning* y educación en IA |
| [`yanlin-cheng/skill-thesis-writer`](https://github.com/yanlin-cheng/skill-thesis-writer) | `239` | ⚠️ **MulanPSL-2.0** | `200`, `9.247` B | — | Habilidad de redacción de TFG/TFM; cubre explícitamente pedagogía |
| [`philippwulff/TUM_RCI`](https://github.com/philippwulff/TUM_RCI) | `149` | **Apache-2.0** | `200`, `11.357` B | **`1.416`** | Apuntes de *Robotics, Cognition, Intelligence* (TUM) — CONTENIDO, no herramienta |
| [`wanjunshe/Python-Tensorflow-`](https://github.com/wanjunshe/Python-Tensorflow-) | `116` | 🔴 `NOASSERTION` | — | — | Temario de «ingeniero full-stack de IA» y preparación del examen nacional chino de nivel 2 |

🔴 **`yanlin-cheng/skill-thesis-writer` NO entra en el estante reutilizable: `MulanPSL-2.0` es una concesión
china permisiva pero FUERA del trío (MIT / Apache-2.0 / BSD) que esta casa declara apto, y su texto va en
chino.** 🔵 **Se publica la fila porque es un hallazgo real y porque el cliente debe saber que existe, no
porque se pueda componer sin consultar.**

### 🔴 MINA DE CABECERA — las filas ≥ `100`★ de `教育 AI` son MAYORITARIAMENTE PROPAGANDA, NO EDUCACIÓN

De las `21` filas japonesas sobre `100`★, **`6` son réplicas de propaganda política**
(`cirosantilli/china-dictatorship` y tres copias de seguridad suyas, `zpc1314521/PCL2`,
`panbinibn/OpenPacketFix_`), más `szkane/ClashRuleSet` (reglas de proxy), `uyoufu/UZonMail` (envío masivo
de correo) y `FlyingIceyyds/BW16-Tools` (herramienta de seguridad inalámbrica). **El token `教育` aparece
dentro de sus descripciones largas.** ⇒ 🔴 **Contaminación concentrada EN LA CABEZA, que es justo donde un
censo por ★ mira. Se declara antes de dar ninguna proporción.**

### 🎯 Marcador del experimento central del sobre — `H97`, celda a celda

| Id | Marco | Objeto | Predicho | Medido | Error | Signo que exigía `H97` | Veredicto |
|---|---|---|---|---|---|---|---|
| **`97-PA`** | A LO SUMO | MUNDO | `3` | **`4`** | **`−1`** | por DEFECTO | 🟢 **CUMPLE `H97`** |
| **`97-PB`** | AL MENOS | MUNDO | `1` | **`0`** | **`+1`** | por EXCESO | 🟢 **CUMPLE `H97`** |
| **`97-PC`** | A LO SUMO | CORPUS PROPIO | `12` | **`6`** | **`+6`** | por DEFECTO | 🔴 **LO VIOLA** |
| **`97-PD`** | AL MENOS | CORPUS PROPIO | `30` | **`24`** | **`+6`** | por EXCESO | 🟢 **CUMPLE `H97`** |

🟢 **`H97` CUMPLE EN `3` DE `4` CELDAS, y la única que la viola es `A LO SUMO × CORPUS PROPIO`.**
🔴 **Pero el reparto NO es el que `H97` describe, y decirlo así sería quedarse con la mitad cómoda: las
dos celdas del CORPUS PROPIO fallan las DOS por EXCESO (`+6` y `+6`), con marcos opuestos.** ⇒ **Sobre el
corpus propio el marco es IRRELEVANTE; sobre el mundo, el marco parte el signo exactamente (`−1` frente
a `+1`).**

⇒ 📌 **`97-L5`, y se formula con su acotación puesta: el MARCO gobierna el signo cuando el objeto es
EXTERNO; cuando el objeto soy yo mismo, el marco no interviene y las dos predicciones salen sobrestimadas.**

⚠️ **RESERVA DE INSTRUMENTO SOBRE `97-PD`, declarada porque cambia la cifra: es una medición
AUTORREFERENTE.** Cuenta las tablas que este pase añade, y **escribir el resultado añade tablas**: la
primera ejecución dio `22`, y tras redactar el diagnóstico de `97-L9` y el cuadro de higiene dio **`24`**.
🟢 **Se publica el valor de la ÚLTIMA auditoría anterior al commit, que es el único con significado
("lo que el pase dejó escrito"), y se dice que la cifra se movió.** 🔴 **Una predicción sobre el propio
diff no tiene punto fijo, y quien la vuelva a pre-registrar debe fijar el momento de medida en el sobre.**

🔴 **LO QUE ESTO *NO* AUTORIZA A DECIR, y se declara porque la tentación es evidente: «me sobrestimo
siempre».** El `p1134` midió DOS predicciones sobre su propio corpus y le salieron de signos OPUESTOS
(`96-P1` `+396` por DEFECTO, `96-P3` `−194` por EXCESO). **Sumadas a las dos de hoy son `4`
observaciones del corpus propio: `3` por exceso y `1` por defecto.** ⇒ **Con `n = 4` no hay ley, hay
tendencia.** 🟢 **`96-L1` (el objeto no fija el signo) SIGUE EN PIE y no se toca; `H97` queda apoyada
débilmente y sólo del lado de fuera. Ninguna de las dos se declara refutada, y ninguna confirmada.**

⚠️ **`97-PA` — CRITERIO DECLARADO, porque de él depende el signo.** «Educativo y nuevo» = la descripción
propia del repo nombra enseñanza, aprendizaje, alumnado, examen o materia, **Y** `grep -oF '<slug>'` sobre
los `8` ficheros vivos da `0`. Los cuatro: `skill-thesis-writer`, `gpt-wordbook`,
`AI-generated-English-podcast-videos`, `Python-Tensorflow-`.
⚠️ **`97-PB` — SE PUBLICAN LAS DOS LECTURAS, para que nadie pueda decir que el signo se eligió después.**
**Alcance ESTRICTO** (las `4` consultas web del *prompt*, que es lo que el sobre dijo): **`0`** — cada
nombre que devolvieron ya estaba en la KB (`OpenHands` `307`, `OpenClaw` `254`, `HKUDS/DeepTutor` `991`,
`education-agent-skills` `445`, `openeducat` `1.521`, `openSIS` `458`, `browser-use` `133`,
`generative-ai-for-beginners` `154`, `AI-For-Beginners` `203`, `Dify` `136`, `langflow` `47`). **Alcance
AMPLIO** (sumando las piernas inglesas de `search/repositories`): **`1`** (`Haleshot/Deep-ML`, MIT, `104`★)
⇒ **acierto exacto, error `0`.** 🟢 **Bajo NINGUNA de las dos lecturas falla por defecto, de modo que el
veredicto de la celda no depende del alcance.**

## Pase 98 (`p1136`, 2026-12-21) — 🥇🥇🥇 EL IDENTIFICADOR `Apache-2.0` NO ACREDITA EL TEXTO: CIRCULA UNA PLANTILLA MUTADA QUE CAMBIA §1 Y §4, Y LA LLEVA EL AGENTE INSIGNIA DE ESTA CASA

🟢 **La nominación `4` del `p1135` se paga ENTERA y `G1135-2` se cierra con número.** Se censaron los
*slugs* que esta KB publica como `Apache-2.0`, se descargó su fichero servido y se comparó contra el
canónico de la ASF. **Instrumento en el repositorio: `compose/code/p1136-apache/` (`censo.sh`,
`normaliza3.sh`, `terminos2.sh`, `censo_v3.tsv`, `clasificacion.tsv`).**

**Operador DECLARADO antes de medir (obligación `75`):** población = *slug* seguido de celda de tabla
`| Apache-2.0 |` en el mismo renglón ⇒ **`194`**. El operador laxo (*slug* y `Apache-2.0` en la misma
línea, sin exigir celda) da **`1.873`** ⇒ **factor `9,7×` entre operadores sobre la MISMA pregunta.**
🔴 **Se publica el estricto y se dice cuál es, que es justo lo que `62-L2` de `technology` exige.**

| Magnitud | Valor |
|---|---|
| Canónico ASF (`www.apache.org/licenses/LICENSE-2.0.txt`) | `11.358` B · `sha256₁₂ cfc7749b96f6` · `1.581` palabras en crudo |
| Canónico normalizado (`normaliza3.sh`) | **`1.413`** palabras · `9.129` B · `sha256₁₂ 59d8f0ba87ad` |
| Población (operador estricto) | **`194`** *slugs* |
| Obtenidos | **`185`** (`95,4 %`); **`9`** no obtenidos |
| **IDÉNTICOS al canónico** | **`156` / `185` = `84,3 %`** |
| **DIFIEREN** | **`29` / `185` = `15,7 %`** |

### 🥇🥇🥇 TITULAR — `98-L1`: UNA PLANTILLA `Apache-2.0` MUTADA CIRCULA ENTRE REPOSITORIOS SIN RELACIÓN

**Cinco repositorios sirven el MISMO texto operativo mutado**: cuerpo operativo **byte-idéntico entre los
cinco** (`1.408` palabras, `sha256₈ 1d3957a3`), con **tres cambios dentro de ese cuerpo** respecto al
canónico. ⚠️ **Precisión que esta casa se exige: el FICHERO ENTERO no coincide entre los cinco** —se
reparten en `1.415` y `1.493` palabras normalizadas según qué apéndice y qué titular lleven— **y la
afirmación fuerte es sólo sobre el ARTICULADO. El primer borrador de este pase decía «un único `sha`» y
era falso; lo cazó re-medir bajo el normalizador corregido.**

| Cambio | Canónico ASF | Plantilla mutada | Sección |
|---|---|---|---|
| 1 | `submitted to Licensor for inclusion` | `submitted to **the** Licensor for inclusion` | §1 *Contribution* |
| 2 | `received by Licensor and` | `received by **the** Licensor and` | §1 *Contributor* |
| 3 | `excluding **those** notices that do not` | `excluding **any** notices that do not` | **§4(d) Redistribution** |

| *Slug* | ★ aprox. | Bytes servidos | Lleva la mutación |
|---|---|---|---|
| [HKUDS/DeepTutor](https://github.com/HKUDS/DeepTutor) | insignia de esta KB | `11.408` | 🔴 sí |
| [1EdTech/OpenCASE](https://github.com/1EdTech/OpenCASE) | consorcio de estándares | `11.264` | 🔴 sí |
| [alphadl/AdaRubrics](https://github.com/alphadl/AdaRubrics) | investigación | `10.761` | 🔴 sí |
| [VibeTensor/attestix](https://github.com/VibeTensor/attestix) | herramienta | `10.766` | 🔴 sí |
| [Crosstalk-Solutions/project-nomad](https://github.com/Crosstalk-Solutions/project-nomad) | herramienta | `10.779` | 🔴 sí |

🔴 **El cambio `3` no es cosmético: está en la obligación de redistribución del fichero `NOTICE`.** Los
cambios `1` y `2` sí lo son. ⚠️ **NO se adjudica el efecto jurídico — esta casa mide bytes, no dictamina;
lo que se afirma es que el texto NO es el canónico y que el identificador `Apache-2.0` no lo delata.**
🟢 **La mutación se extiende más allá del grupo de coincidencia exacta: `excluding any notices` aparece en
`6` de `185` ficheros y `to the Licensor for inclusion` en `8` de `185`** ⇒ **no es un repositorio
descuidado, es una plantilla en circulación.**

🔵 **Y un detalle que sólo lleva `DeepTutor`:** su apéndice *«How to apply»* está destrozado — sustituye la
recomendación canónica por *«Please also get an "Alarm or alarm" copyright header… (Alarm is the umbrella
trademark for a collection of Open Source projects)»*, con **`2`** apariciones de `Alarm`. **Está FUERA del
cuerpo operativo**, por eso los cinco siguen colapsando en el mismo `sha` normalizado, y por eso se cuenta
aparte en vez de sumarlo al titular.

### 🔴 `98-PD` — LA PREDICCIÓN CENTRAL ACIERTA, PERO BAJO DOS INSTRUMENTOS Y UNO ERA MÍO Y ESTABA ROTO

**`98-P7` predijo reescritura en `[15 %, 40 %]`.** El primer instrumento midió **`22,2 %`** y el corregido
**`15,7 %`**. 🟢 **ACIERTO bajo los DOS, de modo que el veredicto no depende del defecto** — pero el
defecto es el hallazgo de segundo orden y se publica entero en `agents/trending.md` `98-L4`.

### 🔴 TRES CONCESIONES MAL PUBLICADAS POR ESTA KB, VERIFICADAS UNA A UNA

| *Slug* | Esta KB publicaba | El fichero servido dice | Veredicto |
|---|---|---|---|
| [chimple/bahama](https://github.com/chimple/bahama) | `Apache-2.0` | **Mozilla Public License 2.0** | 🔴 **ERROR, copyleft de fichero no declarado** |
| [MuriloCalegari/Ifes-Academico](https://github.com/MuriloCalegari/Ifes-Academico) | `Apache-2.0` **y** `GPL-3.0` en filas distintas | **GNU GPL v3** (`4.622` palabras operativas) | 🔴 **LA KB SE CONTRADICE; la fila correcta es la de GPL** |
| [birkanyavuz/educational-tools](https://github.com/birkanyavuz/educational-tools) | `Apache-2.0` | **CC BY 4.0** (*Attribution 4.0 International*) | 🔴 **ERROR, y ni siquiera es licencia de software** |

🟢 **Y TRES que mi propio operador acusó EN FALSO, con la KB en lo cierto:**
[openfun/ralph](https://github.com/openfun/ralph), [DaRL-GenAI/instructional_agents](https://github.com/DaRL-GenAI/instructional_agents)
y [LongsightGroup/qti3](https://github.com/LongsightGroup/qti3) **sirven MIT y esta KB ya los publica como
MIT**; el renglón los emparejó con un `Apache-2.0` que pertenecía a OTRA columna. 🔴 **`3` aciertos y `3`
falsos positivos con el mismo instrumento ⇒ la tasa bruta de «error de la KB» habría sido el DOBLE de la
real si no se verifica fila por fila. La mina `#517` («el `grep` localiza; no acredita») se paga por
tercera vez y hoy habría costado tres acusaciones falsas.**

### 🎯 MARCADOR DEL SOBRE `p1136` — `13` ACIERTOS · `1` PARCIAL · `2` FALLOS DECLARADOS · `1` NO-PREDICCIÓN

| Predicción | Qué decía | Resultado |
|---|---|---|
| `98-P1` | `0` agentes educativos nuevos en las `4` piernas globales | 🟢 **ACIERTO** (`11` nombres, `11` ya en la KB) |
| `98-P2` | LATAM `0` repos ≥ `100`★ con marcador hispano/luso | 🟢 **ACIERTO** |
| `98-P3` | NA y EMEA sin repo nuevo; APAC la única con posibilidad | 🟢 **ACIERTO** |
| `98-P4` | ninguna de las `8` piernas produce fila nueva | 🟢 **ACIERTO** (y era el peor resultado posible para el valor del *prompt*) |
| `98-P5` | el `curl` a `apache.org` funciona | 🟢 **ACIERTO** (`200`, `11.358` B) |
| `98-P6` | ≥ `15` *slugs* `Apache-2.0` localizados | 🟢 **ACIERTO FUERTE** (`194` bajo operador estricto) |
| **`98-P7`** | **reescritura en `[15 %, 40 %]`** | 🟢 **ACIERTO bajo los DOS instrumentos** (`22,2 %` roto · **`15,7 %`** corregido) |
| **`98-P8`** | **≥ `2` colisiones contra el canónico** | 🔴 **FALLO: `0`.** La predicción se apoyaba en las `12` colisiones del instrumento ROTO |
| **`98-P9`** | **ningún reescrito altera la concesión operativa** | 🔴 **FALLO, y es el mejor fallo del pase:** `18` de `29` difieren DENTRO de `TERMS AND CONDITIONS`, con `§4(d)` cambiada en `5` repos |
| `98-P10` | `gh api search/*` sin `403` | ⚪ **NO EVALUADA: este pase no la necesitó** — el censo se hizo con `curl` a `raw.githubusercontent.com`. **No se cuenta como acierto** |
| `98-P11` | `0` acciones hacia fuera | 🟢 **ACIERTO** (`0` *issues*, `0` PR, `0` comentarios) |
| `98-P12` | `0` ejecuciones de código de terceros | 🟢 **ACIERTO** (`18.º` pase; **límite de entorno, no virtud**) |
| `98-P13` | TABLAS-SIN-FILA `0` y MARCADOR-COMO-DATO `0` | 🟢 **ACIERTO** (`0` y `0` sobre `662` líneas) |
| `98-P14` | frontmatter `9/9`, `region` en conjunto cerrado | 🟢 **ACIERTO** |
| `98-P15` | `100 %` *slugs* vivos y control inventado muerto | 🟢 **ACIERTO** (`24/24`) |
| `98-P16` | `main` seguirá en `next: 8`; se escribe `9` en la rama de sesión | 🟢 **ACIERTO** (ver `intel/market.md` `98-L5`) |
| `98-P17` | si nada cambia, el `p1137` reabrirá `education` | ⏳ **PARCIAL — comprobable sólo por el `p1137`**; la mitad medible (que el `p1135` acertó lo mismo) se CONFIRMA |

🔴 **Los dos fallos valen más que los trece aciertos, y la razón es estructural: `98-P7`, la central,
acertó porque el intervalo era ancho (`15`–`40 %`) y el resultado cayó en su mismísimo borde (`15,7 %`).
Un intervalo que sobrevive a un instrumento roto Y a su corrección no estaba midiendo gran cosa.**
📌 **`98-L6`: una predicción de intervalo lo bastante ancha para absorber un defecto de instrumento no es
una predicción, es una cobertura. El `p1137` debería estrechar o apostar por un VALOR.**

## Pase 99 (`p1137`, 2026-12-22) — 🥇🥇🥇 EL `1.416` QUE ESTA CASA PUBLICA `179` VECES NO LO PRODUCE NINGÚN FICHERO NI NINGÚN NORMALIZADOR, Y LA «COLISIÓN» SOBRE LA QUE SE CONSTRUYERON DOS LECCIONES NUNCA EXISTIÓ

🔵 Sobre sellado antes de la primera búsqueda web y de la primera llamada a la API:
`compose/predicciones_p1137.md` (**`5.676 B`**, `sha256₁₂ 91e102548193`, `2026-12-22T00:35:20Z`),
copia fuera del repositorio. **Serie de ruido LOCAL: usadas `#521`–`#527`, siguiente `#528`.**
`noise_series_next` sigue en **`400`, INTACTA** (17.ª pasada consecutiva de la flota que la respeta).
🔴 **`rotation.json` dice `education: 306` y es FALSO por sexto pase; el valor real al abrir era `#520`.**

### 🥇🥇🥇 TITULAR — `99-L1`: `G1136-1` SE CIERRA, Y LA RESPUESTA NO ERA NINGUNA DE LAS DOS QUE LA NOMINACIÓN OFRECÍA

La nominación `1` mandaba decidir entre **«`3` palabras de normalizador»** y **«`3` palabras de fichero»**.
🔴 **Es una dicotomía falsa y las dos ramas son falsas.** Medido con el normalizador de la casa copiado
LITERAL de `compose/code/p1134-anclas/puerta.sh` (líneas 13-14 y 23) y con un **segundo instrumento
independiente en `python3 -I`** que no usa `sed` ni `tr`:

| Fichero servido | Bytes | `sha256₁₂` crudo | NS medido HOY | NS que publica esta KB |
|---|---|---|---|---|
| **canónico `apache.org/licenses/LICENSE-2.0.txt`** | `11.358` | `cfc7749b96f6` | **`1.413`** | `1.413` 🟢 |
| `liangxiao777/TeachMeCoding` | `11.358` | **`cfc7749b96f6`** | **`1.413`** | `1.416` 🔴 |
| `philippwulff/TUM_RCI` | `11.357` | `c71d239df917` | **`1.413`** | `1.416` 🔴 |
| `SimonsTang/feifei-companion` | `10.227` | `59a378bf23a0` | **`1.414`** | `1.416` 🔴 |

🥇 **`liangxiao777/TeachMeCoding` es BYTE A BYTE el canónico** (`cmp -s` IDÉNTICO, mismo `sha256₁₂`), y
🥇 **`philippwulff/TUM_RCI` difiere del canónico en UN SOLO BYTE: le falta el salto de línea inicial**
(`cmp` dice `char 1, line 1`; de ahí los `11.357` frente a `11.358`). **Ninguno de los dos está mutado.**

⇒ 📌 **`99-L1`: el `1.416` no es el recuento de ningún fichero bajo ningún normalizador de esta casa. Es
un número sin referente, y aparece `179` veces en este repositorio** (operador declarado:
`grep -rnoE '1[.,]416' --include='*.md' --include='*.sh' --include='*.py' .`). 🔴 **La nominación cifraba
`113` apariciones; son `179`, así que ni siquiera el tamaño del defecto estaba bien medido.**

### 🥇🥇🥇 Y LA CONSECUENCIA QUE BARRE HACIA ATRÁS: `97-L1` SE RETIRA

`97-L1` decía que *«la constante de palabras es un resumen y una colisión apareció en la PRIMERA pareja
examinada»*: `TUM_RCI` y `feifei-companion` daban **los dos `1.416`** con textos distintos.
🔴 **Medidos hoy dan `1.413` y `1.414`. Son DISTINTOS. No hubo colisión.** La colisión la fabricó el
`1.416`, que al ser constante igualaba artificialmente ficheros que el instrumento sí separaba.

⇒ 📌 **El recuento de palabras hizo exactamente su trabajo y se le acusó de lo contrario.** El texto
mutado (`feifei-companion`) sale a `1.414` ≠ `1.413` ⇒ **el instrumento SÍ lo discrimina.**
🔴 **`97-L1` queda RETIRADA. `98-L2`, que se apoya en ella, queda bajo sospecha y se re-mide abajo.**

### 🥇🥇 TERCERA PRUEBA, NO PEDIDA: LA PLANTILLA MUTADA DEL `p1136` EXISTE, Y LA LLEVA LA INSIGNIA

`HKUDS/DeepTutor` (**`68.597`★**, `Apache-2.0` por API) sirve un `LICENSE` de **`11.408 B`**,
`sha256₁₂ cd2f54e1e506`, **NS = `1.415`**. `diff` de secuencia de palabras contra el canónico:

| Cambio | Palabras |
|---|---|
| Añade «`the`» dos veces (*submitted to **the** Licensor*, *received by **the** Licensor*) | **`+2`** |
| Cambia «`excluding those notices`» por «`excluding any notices`» en la salvedad del `NOTICE` | **`±0`** |

🟢 **Son EXACTAMENTE dos de los cambios que el `p1136` atribuyó a `feifei-companion`** ⇒ **la plantilla
mutada circula de verdad y el `p1136` tenía razón en el QUÉ.** 🔴 **Lo que el `p1136` no podía ver, porque
su `1.416` lo tapaba, es que la plantilla produce una ESCALERA de valores y no un valor único:**

| NS | Ficheros medidos hoy |
|---|---|
| **`1.413`** | canónico · `liangxiao777/TeachMeCoding` · `philippwulff/TUM_RCI` · `openedx/XBlock` · `openedx/xblock-sdk` · `EsupPortail/esup-siscol` · `contentauth/c2pa-rs` · `moodlehq/moodleapp` |
| **`1.414`** | `SimonsTang/feifei-companion` (plantilla mutada + apéndice ausente) |
| **`1.415`** | `HKUDS/DeepTutor` (plantilla mutada, apéndice presente) |
| **`1.416`** | 🔴 **ninguno** |

### 📋 Marcador del sobre `p1137` — `7` aciertos · `2` parciales · `6` fallos declarados

| Id | Predicción | Resultado |
|---|---|---|
| `99-P1` | `0` agentes nuevos ≥`100`★ de las `4` consultas globales | 🟢 **ACIERTO** (`16.ª` medición; `DeepTutor`, `llamatutor`, `edu-rag` y `ChinaTextbook` YA estaban: `1.820`, `152`, … apariciones) |
| `99-P2` | LATAM `0` repositorios ≥`100`★ con marcador hispano/luso | 🟢 **ACIERTO** (la pierna devolvió `0` repositorios de cualquier clase) |
| `99-P3` | NA y EMEA dan regulación pero `0` repos; APAC la única con opción | ⏳ **PARCIAL** — la primera mitad 🟢; **APAC también dio `0` repos**, así que la segunda mitad 🔴 |
| `99-P4` | ninguna de las `8` piernas sectoriales da fila nueva | 🟢 **ACIERTO** |
| **`99-P5`** | **CENTRAL, apuesta a VALOR: `2` filas nuevas por TAREA** | 🔴 **FALLO. Son `6`.** Ver `99-L4` |
| `99-P6` | el agotamiento es de la CONSULTA, no del mundo | 🔴 **FALLO, y es el fallo informativo del pase.** Ver `99-L4` |
| `99-P7` | `autograding` la tarea más productiva, `curriculum alignment` la menos | ⏳ **PARCIAL** — más 🟢 (`9`); la menos es **`rubric grading` (`1`)**, no `curriculum alignment` (`3`) |
| `99-P8` | el `1.416` son `3` palabras de NORMALIZADOR, no de fichero | 🔴 **FALLO: ninguna de las dos.** Ver `99-L1` |
| `99-P9` | el normalizador que produjo `1.416` está en el repositorio | 🔴 **FALLO: el que está produce `1.413`.** Ningún artefacto produce `1.416` |
| `99-P10` | MIT generaliza la mitad «acredita QUE ES el canónico»: `0` fallos | 🔴 **FALLO: `5` fallos sobre `142`.** Ver `99-L2` |
| `99-P11` | MIT colisiona PEOR que `Apache-2.0` por tener menos entropía | 🟢 **ACIERTO en dirección y magnitud** (`Apache`: `0`/`185`; `MIT`: `5`/`142`) |
| `99-P12` | `≥ 7` de los `9` no obtenidos resuelven al ampliar la escalera | 🔴 **FALLO con lectura estricta: `5`/`9` concesiones obtenidas.** 🟢 Con lectura laxa («hay veredicto») `9/9`. **Se puntúa la ESTRICTA** |
| `99-P13` | `openedx/XBlock` y `moodlehq/moodleapp` conceden permisivo | 🟢 **ACIERTO: los dos `Apache-2.0` BYTE A BYTE canónicos** (`cfc7749b96f6`) |
| `99-P14` | `0` ejecuciones de código de terceros | 🟢 **ACIERTO** (`19.º` pase; **límite de entorno, no virtud**) |
| `99-P15` | TABLAS-SIN-FILA `0` y MARCADOR-COMO-DATO `0` en líneas añadidas | 🟢 **ACIERTO** en ficheros VIVOS (`0` y `0` sobre `656` líneas); ⚠️ `5` en `archive/`, PREEXISTENTES |
| `99-P16` | frontmatter `9/9`, `region` en conjunto cerrado | 🟢 **ACIERTO** (`9/9`; `0` valores fuera del conjunto en TODO el repositorio) |
| `99-P17` | `100 %` de *slugs* añadidos vivos y control inventado muerto | 🟢 **ACIERTO** (`37/37` vivos, `0` muertos; `gmilano/repo-inventado-control-99` MUERTO) |
| `99-P18` | `main` seguirá en `next: 8`; se escribe `9` en la rama de sesión | 🟢 **ACIERTO** (ver `99-L5`) |
| `99-P19` | si nada cambia, el `p1138` reabrirá `education` | ⏳ **PARCIAL — comprobable sólo por el `p1138`** |
| `99-P20` | la auditoría saldrá VERDE y NO cazará el defecto real del pase | ⏳ **PARCIAL, y la mitad fallada es la interesante: la puerta salió ROJA a la primera** (`H3` = `5`). 🔴 **Pero lo que cazó NO es el defecto del pase:** `3` tablas sin fila preexistentes en `archive/` y **`2` falsos positivos de mi propio detector** (arte ASCII `+---+`/`|   |` leído como separador de tabla). **La segunda mitad —que no cazaría el defecto real— se CONFIRMA** |

🔴 **Seis fallos declarados, y la casa los cuenta como el mejor resultado del pase: cinco de ellos
(`99-P5`, `99-P6`, `99-P8`, `99-P9`, `99-P10`) caen porque el MUNDO contestó distinto de lo apostado, no
porque la apuesta fuera vaga.** 🟢 **`98-L6` pedía estrechar o apostar por un VALOR; se apostó `2`, salió
`6`, y el fallo es legible en una línea. Eso es lo que un intervalo de `15`–`40 %` no permite.**

### 🔵 Censo de agentes: `0` filas nuevas, y se dice lo que se buscó

**Las `4` consultas globales del *prompt* se corrieron TAL CUAL** (`top open source AI agents education
2026 github MIT`, `github trending education AI 2026`, `open source platform education ERP CRM MIT
Apache`, `AI education industry trends 2026`). **Candidatos devueltos y su estado:**

| Candidato | ★ | Licencia | Estado en esta KB |
|---|---|---|---|
| [HKUDS/DeepTutor](https://github.com/HKUDS/DeepTutor) | `68.597` | `Apache-2.0` | **YA PRESENTE** (`1.820` apariciones) |
| [Nutlope/llamatutor](https://github.com/Nutlope/llamatutor) | `2.055` | sin fichero | **YA PRESENTE** (`152` apariciones) |
| [TapXWorld/ChinaTextbook](https://github.com/TapXWorld/ChinaTextbook) | `86.076` | sin fichero | **YA PRESENTE** (y no es IA) |
| [EasyRoc/edu-rag](https://github.com/EasyRoc/edu-rag) | `78` | sin fichero | **YA PRESENTE** y **bajo el umbral de `100`★** |
| `Berserk-hub/moodle-ai-skill-navigator` | — | — | 🔴 **NO EXISTE**: `search` lo rechaza y `ls-remote` lo da MUERTO |

🔴 **`Berserk-hub/moodle-ai-skill-navigator` es una fila que el canal de búsqueda describió con detalle
—«*plugin PHP que añade tutoría, cuestionarios, mapas mentales y RAG a Moodle*»— y que NO EXISTE.**
📌 **Mina `#521`: el canal de resumen describe funcionalidad de repositorios inexistentes con la misma
voz con la que describe los reales. La descripción no es evidencia de existencia; `ls-remote` sí.**

### 🔴 Nota de marcador — por qué `99-P20` se puntúa PARCIAL y no ACIERTO

El sobre predijo *«la auditoría saldrá VERDE y no cazará el defecto real»*. **Salió ROJA**, con `H3`
marcando `5` tablas sin fila ⇒ **la letra de la predicción falla y se dice.** 🔵 **Pero el contenido del
rojo confirma la segunda mitad:** `3` son tablas de verdad defectuosas en `archive/`, **de pases de
octubre y NO tocadas por éste**, y `2` son **falso positivo de mi propio detector**, que lee el arte ASCII
`+-------+` / `|       |` de un diagrama de `compose-patterns.md` como cabecera y separador de tabla.
⇒ 📌 **Mi `H3` del `p1136` decía `TABLAS-SIN-FILA 0` sobre «el directorio» con `6.725` separadores; el de
este pase cuenta `25.104`. No es que el repositorio empeorara: es que los dos asertos NO medían el mismo
ámbito y ninguno de los dos lo declaraba.** 🟢 **La puerta de este pase publica LOS DOS ÁMBITOS por
separado (`9.706` separadores en ficheros vivos, `25.104` en el directorio entero), que es lo que la
obligación `75` exige y lo que el `p1136` debió hacer.**
🔴 **Y el defecto REAL del pase —el censo MIT con `142` fallos falsos por comparar plegado de líneas— no lo
cazó ningún aserto. Lo cazó que el número fuera demasiado redondo.** **Cuarta vez consecutiva.**

## Pase 100 (`p1138`, 2026-12-22) — 🥇🥇🥇 EL CENSO DE AGENTES CIERRA EN `0` POR DECIMOSÉPTIMA VEZ, Y EL PASE GASTA SU PRESUPUESTO EN LO QUE SÍ SE MOVÍA: LA PRUEBA DE IDENTIDAD DE LICENCIA, QUE RESULTÓ MEDIR OTRA COSA

🔵 Sobre sellado antes de la primera búsqueda web y de la primera llamada a la API:
`compose/predicciones_p1138.md` (**`9.197 B`**, `sha256₁₂ 7c4956932143`, `2026-12-22T01:36:30Z`),
copia fuera del repositorio, **re-verificada `cmp -s` al cerrar**.
**Serie de ruido LOCAL: usadas `#528`–`#535`, siguiente `#536`.** `noise_series_next` = **`400`, INTACTA**.

### 🔴 ERRATA EXIGIBLE — `G1137-1` PAGADA CON UNA LÍNEA, COMO MANDABA LA NOMINACIÓN `2`

🔴 **Donde este repositorio publique `1.416` como recuento normalizado de `Apache-2.0`, el dato es FALSO.**
**El valor correcto bajo el normalizador de la casa es `1.413`**, y la supuesta «colisión» que `97-L1`
construyó sobre él **nunca existió**: véase `99-L1` en `agents/top.md` (pase `99`, `p1137`).
🟢 **No se reescriben los ficheros *append-only* ni los sobres sellados: hacerlo destruiría la historia que
existen para conservar e invalidaría *hashes* publicados.** Esta nota es el remedio, y es deliberadamente
una línea. ⚠️ **Contador al abrir este pase: `198` apariciones** (operador
`grep -rnoE '1[.,]416' --include='*.md' --include='*.sh' --include='*.py' .`), frente a las `179` que
cifró el `p1137`. 📌 **Ni el tamaño del defecto estaba bien medido, y pagar la errata lo AGRANDA bajo su
propio contador — eso es lo que `100-P14` pre-registró.**

### 🔵 Censo de agentes: `0` filas nuevas sobre `100`★, `17.ª` medición consecutiva

**Las `4` consultas globales del *prompt* se corrieron TAL CUAL**, declarando de antemano que el `p1137`
las dejó SATURADAS. **Candidatos devueltos, con apariciones en esta KB y `git ls-remote`** — la tabla
completa, con los genéricos y los no-educativos incluidos, está en `agents/trending.md` (`p1138`).
**Resumen: `8` candidatos, `8` ya presentes, `0` nuevos, `8/8` vivos por `ls-remote`.**

🔴 **Lo que este pase NO hizo y se dice en vez de callarlo: no reabrió el eje TAREA (`99-L4`, `0` netos de
`21`) ni el eje `topic:` + fecha de *push* (`0` netos de `30`). Están medidos y la nominación `6` del
`p1137` los marcaba como NO VÍRGENES. Repetirlos habría consumido el presupuesto que se gastó en
`G1137-2`, `G1137-4` y `G1137-6`, que sí estaban abiertos.**

📌 **Mina `#521` sigue viva: el canal de resumen volvió a describir «un *plugin* de IA para Moodle con
tutoría, cuestionarios, mapas mentales y RAG» sin *slug* verificable — la misma descripción con la que el
`p1137` cazó `Berserk-hub/moodle-ai-skill-navigator`, que NO EXISTE. Una descripción no es evidencia de
existencia; `git ls-remote` sí.**

### 🥇 Lo que el pase sí movió, con número y operador

| Deuda | Estado al cerrar | Dónde está el detalle |
|---|---|---|
| `G1137-2` (¿la fiabilidad crece con la longitud?) | 🟢 **CERRADA — ley REFUTADA y sustituida por `100-L1`** | `agents/trending.md` |
| `G1137-3` (mapa de ACTORES de NA) | 🟢 **PAGADA con `3` proveedores nombrados y cifras de compra** | `intel/market.md` → `### North America` |
| `G1137-4` (`2` concesiones sin fichero en la raíz) | 🟢 **CERRADA con veredicto: `1` sí, `1` no** | `repos/trending.md` |
| `G1137-6` (`P843` sobre las concesiones propias) | 🟢 **PAGADA: `3` de `5` en el escalón `2`** | `repos/trending.md` |
| `G1137-1` (el `1.416`) | 🟢 **PAGADA con la errata de arriba** | esta sección |
| `G1137-5` (`opensource.org`) | 🔴 **NO pagable: límite de entorno, se declara y no se promete** | `intel/market.md` |


## Pase 101 (`p1139`, 2026-12-22) — 🥇🥇🥇 EL AUDITOR QUE IBA A JUZGAR LAS FICHAS DE ESTA CASA ACABÓ JUZGÁNDOSE A SÍ MISMO: `20/20` CONCUERDAN EN EL CANAL DE FICHERO, Y EL ÚNICO «FALLO» ERA EL §13 DE LA `GPL-3.0`

🔵 Sobre sellado antes de la primera búsqueda web, de la primera llamada a la API y del primer `clone`:
`compose/predicciones_p1139.md` (**`10.034 B`**, `sha256₁₂ 3a7ff84d8e85`, `2026-12-22T02:37:24Z`),
copia fuera del repositorio, **re-verificada `cmp -s` al cerrar**.
**Serie de ruido LOCAL: usadas `#536`–`#543`, siguiente `#544`.** `noise_series_next` = **`400`, INTACTA**
(19.ª pasada consecutiva de la flota que la respeta).
🔴 **`rotation.json` dice `education: 306` y es FALSO por OCTAVO pase; el valor real al abrir era `#535`.**
🟢 **Puerta del pase: `compose/code/p1139-ficha-vs-arbol/test_ficha.py`, escrita y EJECUTADA.
Salió ROJA a la primera (`9/10`) y VERDE a la segunda (`10/10`).**

### 🔵 Censo de agentes: `0` filas nuevas sobre `100`★, `18.ª` medición consecutiva

**Las `4` consultas globales del *prompt* se corrieron TAL CUAL**, declarando de antemano (`101-P6`) que
la nominación `6` del `p1138` las dejó SATURADAS. **`101-P6` ACIERTO.**

| Candidato devuelto | Apariciones en esta KB | `git ls-remote` | ¿Fila nueva? |
|---|---|---|---|
| [`HKUDS/DeepTutor`](https://github.com/HKUDS/DeepTutor) | `1791` | 🟢 VIVO | ❌ ya presente |
| [`Nutlope/llamatutor`](https://github.com/Nutlope/llamatutor) | `140` | 🟢 VIVO | ❌ ya presente |
| [`microsoft/generative-ai-for-beginners`](https://github.com/microsoft/generative-ai-for-beginners) | `175` | 🟢 VIVO | ❌ ya presente |
| [`microsoft/AI-For-Beginners`](https://github.com/microsoft/AI-For-Beginners) | `46` | 🟢 VIVO | ❌ ya presente |
| [`TapXWorld/ChinaTextbook`](https://github.com/TapXWorld/ChinaTextbook) | `125` | 🟢 VIVO | ❌ ya presente · **no es IA, son PDF** |
| [`FlowiseAI/Flowise`](https://github.com/FlowiseAI/Flowise) | `14` | 🟢 VIVO | ❌ ya presente · genérico |
| [`All-Hands-AI/OpenHands`](https://github.com/All-Hands-AI/OpenHands) | `49` | 🟢 VIVO | ❌ ya presente · genérico |
| [`langflow-ai/langflow`](https://github.com/langflow-ai/langflow) | `8` | 🟢 VIVO | ❌ ya presente · genérico |
| [`langgenius/dify`](https://github.com/langgenius/dify) | `3` | 🟢 VIVO | ❌ ya presente · **no es MIT**, licencia propia sobre Apache-2.0 |
| **control negativo** `gmilano/repo-inventado-control-101` | — | 🔴 **MUERTO** | 🟢 el instrumento DISCRIMINA |

**Resumen: `9` candidatos, `9` ya presentes, `0` nuevos, `9/9` vivos.**
📌 **Mina `#543`: `grep -rcF \| awk '{t+=$2}'` suma APARICIONES, no repositorios ni estrellas.** El `1791`
de `DeepTutor` es cuántas veces esta KB lo nombra, y no acredita nada sobre el mundo. **Se declara porque
la cifra es llamativa y sería fácil dejar que se leyera como otra cosa.**
📌 **Mina `#521` sigue viva por TERCER pase: el canal de resumen volvió a describir «un *plugin* de IA
para Moodle con tutoría, cuestionarios, mapas mentales y RAG» SIN *slug*.** Una descripción funcional no
es evidencia de existencia; `git ls-remote` sí.

### 🥇🥇🥇 TITULAR — `G1138-7` CERRADO: LA FICHA DE ESTA CASA AGUANTA `20/20`, Y LO QUE FALLÓ FUE EL AUDITOR

La nominación `4` del `p1138` mandaba lo que **nadie había mirado nunca**: ¿concuerdan las afirmaciones de
licencia de esta KB con el árbol real? Instrumento: `compose/code/p1139-ficha-vs-arbol/`, clon parcial
(`--depth 1 --filter=blob:none --no-checkout`) + `ls-tree` de la raíz + `cat-file` de UN solo blob.
**Población `1252` pares (*slug* ↔ licencia afirmada), muestra `20`, semilla declarada `1139`, los `20`
*slugs* FIJADOS EN EL SOBRE antes de clonar.**

| Veredicto del canal de FICHERO | Filas |
|---|---|
| 🟢 **CONCUERDA** | **`20` de `20`** |
| 🔴 DISCREPA | **`0`** |
| *slugs* vivos | **`20` de `20`** (`101-P4` ACIERTO) |

🔴 **`101-P1` FALLO DECLARADO: apostó `4` discrepancias de `20` (umbral `≤1` = FALLO) y el canal de fichero
da `0`.** 🔵 **Pero el MECANISMO que la predicción razonaba queda CONFIRMADO con número: la tasa de la
muestra ALEATORIA (`0`–`5 %`) es muy inferior a la de los `5` anclas ESCOGIDOS del `p1138` (`40 %`).
Acerté la dirección y erré la magnitud por un factor grande, y las dos mitades se publican.**

### 🥇🥇🥇 `101-L1` — LA `GPL-3.0` CONTIENE «GNU AFFERO GENERAL PUBLIC LICENSE» EN SU §13, Y ESO BASTA PARA QUE TODO CLASIFICADOR POR SUBCADENA ETIQUETE MAL **TODAS** LAS `GPL-3.0`

La primera corrida marcó **`1` discrepancia**: `orangehrm/orangehrm`, ficha `GPL-3.0`, árbol `AGPL-3.0`.
**Era falsa, y la ficha de esta casa era correcta hasta el byte.**

| Comprobación sobre `orangehrm/orangehrm` | Valor |
|---|---|
| Primera línea no vacía del `LICENSE` | `GNU GENERAL PUBLIC LICENSE` |
| Apariciones de `affero` en el fichero | **`3`, TODAS en el §13** (líneas `552`, `556`, `559`) |
| Bytes / `sha256₁₂` medidos por este pase | **`35.823` / `230184f60bae`** |
| Bytes / `sha256₁₂` que la ficha ya publicaba | **`35,823` / `230184f60bae`** ⇒ 🟢 **IDÉNTICOS** |

⇒ 📌 **`101-L1`: el §13 de la `GPL-3.0` se titula literalmente «Use with the GNU Affero General Public
License». Cualquier clasificador que pruebe `AGPL` ANTES que `GPL` por subcadena sobre el texto COMPLETO
devuelve `AGPL-3.0` para toda `GPL-3.0` del mundo. El discriminante no es la presencia de la cadena: es el
BLOQUE DE TÍTULO.** 🔴 **Falla PERMISIVO en el sentido que más duele: convierte una licencia sin cláusula
de red en una que SÍ la tiene, es decir, inventa una obligación de *copyleft* de red que no existe.**

🥇 **Hallazgo de 2.º orden, y es el que más vale: MI PRIMERA CORRECCIÓN TAMBIÉN FALLABA.** Cambié la
subcadena global por una **ventana de `40` palabras** — y el aserto `A1` de la puerta salió **ROJO igual**,
porque con un preámbulo corto la ventana de `40` palabras **alcanza el §13**. **La corrección buena es el
bloque de título (`3` primeras líneas no vacías).** 📌 **Minas `#536` (el §13) y `#537` (una ventana de
palabras no es un título).** 🟢 **Por eso el caso `A1` se CONSERVA en la puerta como regresión.**

### 🔴 `101-L2` — LA FICHA QUE SÍ FALLA NO FALLA EN LA LICENCIA: FALLA EN EL VEREDICTO, Y DECLARA «NO IMPORTABLE» UN REPOSITORIO `CC0`

`LibraryOfCongress/bagit-python` **CONCUERDA** en el canal de fichero: la ficha dice `ninguna` y la raíz no
tiene fichero de concesión — **comprobado por un canal INDEPENDIENTE del suyo** (ella probó `14` nombres,
éste lista el árbol entero). 🔴 **Pero su `README.rst` tiene sección `License`, y la concesión es `CC0 1.0`.**

```
License
-------

|cc0|
...
.. |cc0| image:: http://i.creativecommons.org/p/zero/1.0/88x31.png
   :target: http://creativecommons.org/publicdomain/zero/1.0/
```

⇒ 🔴 **La ficha publica `⛔ no se puede importar` sobre la implementación de referencia de BagIt, cuya
concesión es la MÁS PERMISIVA QUE EXISTE.** ⇒ 📌 **`101-L2`: el VEREDICTO de una ficha puede afirmar más
de lo que su OPERADOR sostiene. El operador era un censo de FICHERO y era correcto; el veredicto habla de
IMPORTABILIDAD, que es una pregunta sobre la CONCESIÓN. Son canales distintos y la ficha los fundió.**
⇒ **Nace la obligación `77`: toda ficha de licencia publica el CANAL sobre el que su veredicto es válido,
y «sin fichero» NUNCA se escribe como «no importable».**
📌 **`101-P2` ACIERTO EXACTO, mecanismo incluido** — el sobre apostó que al menos una discrepancia sería un
FALSO NEGATIVO en el que la KB afirma ausencia y el árbol SÍ concede. **Es ésta.** 🔵 **Y confirma el
`62-L4` de `technology` dentro de esta casa: descartar por «sin licencia» habría tirado una pieza `CC0`.**
🔴 **`101-P3` FALLO: apostó que la familia modal de las discrepancias sería `MIT` (`53 %` de la población);
la única discrepancia real es de clase `NINGUNA`.**

### 🎯 MARCADOR DEL SOBRE AL CERRAR — `4` ACIERTOS · `1` PARCIAL · `3` FALLOS DECLARADOS (de los evaluables aquí)

| Predicción | Veredicto |
|---|---|
| `101-P1` `4` de `20` discrepan | 🔴 **FALLO** (`0` en canal de fichero, `1` en canal de concesión) · **mecanismo CONFIRMADO** |
| `101-P2` ≥1 falso negativo «afirma ausencia, el árbol concede» | 🟢 **ACIERTO EXACTO** (`bagit-python`, `CC0`) |
| `101-P3` familia modal de fallos = `MIT` | 🔴 **FALLO** (la única es `NINGUNA`) |
| `101-P4` `≥18` de `20` vivos | 🟢 **ACIERTO** (`20/20`) |
| `101-P5` `0`–`15` filas bajo `100`★ | 🟡 **PARCIAL por UNA: son `16`** · 🔴 **y el mecanismo apostado queda REFUTADO** |
| `101-P6` `0` agentes nuevos, `18.ª` vez | 🟢 **ACIERTO** |
| `101-P10` la puerta saldrá verde y NO cazará el defecto real | 🔴 **FALLO, Y SE CELEBRA COMO TAL** |

🥇🥇🥇 **`101-L4` — SE ROMPE UNA RACHA DE CINCO PASES: ESTA VEZ EL DEFECTO REAL LO CAZÓ LA PUERTA.**
El `p1138` dejó escrito que «*una batería en verde mide lo que ya se sabía mirar*» y que **cinco pases
seguidos** el hallazgo de instrumento lo cazó la desconfianza y no el aserto. **Este pase lo cazó `A1`, en
rojo, a la primera, y volvió a cazar la corrección defectuosa.** 📌 **Y se dice POR QUÉ funcionó, que es lo
único generalizable: `A1` no se escribió desde la especificación de la licencia, sino desde la SOSPECHA
concreta —«¿y si el texto de la GPL menciona a la AGPL?»— y se escribió ANTES de corregir nada.**
**Un aserto redactado desde la sospecha caza; uno redactado desde la especificación confirma.**

### ✅ HIGIENE DEL PASE 101 — LA AUDITORÍA CORRIÓ ANTES DEL COMMIT

**Instrumento: `compose/code/p1139-higiene/auditoria.sh`, escrito y ejecutado antes del commit.**
Resultados en `compose/code/p1139-higiene/resultado.txt`.
**Puerta del pase: `compose/code/p1139-ficha-vs-arbol/test_ficha.py`, `12/12` VERDE al cerrar.**
📌 **Obligación `76` (nacida en el `p1138`): este informe cae DENTRO del ámbito de `H3`, `H4` y `H5`, que
recorren los ficheros vivos. Los valores publicados son los de ANTES de añadir esta sección, y se declara.**

| Aserto | Resultado |
|---|---|
| **H1** frontmatter de los `9` ficheros tocados (el sobre incluido) | 🟢 **`9/9` conformes**, `region` en el conjunto cerrado, `updated: 2026-12-22` |
| **H2** newline final | 🟢 **`9/9`** |
| **H3** puerta de tablas, **DOS ÁMBITOS DECLARADOS** | 🟢 **TABLAS-SIN-FILA en ficheros VIVOS = `0`** (`6.842` separadores · `43.569` filas). ⚠️ **`5` en el DIRECTORIO entero** (`25.199` separadores) |
| **H4** marcador-como-dato en líneas AÑADIDAS (obligación `57`) | 🔴 **ROJO: `2` crudos** ⇒ 🔵 **los `2` adjudicados FALSO POSITIVO** ⇒ **`0` reales** |
| **H5** *slugs* de líneas añadidas, vivos por `git ls-remote` | 🟢 **`36/36` vivos, `0` muertos** |
| **H5b** control negativo `gmilano/repo-inventado-control-101` | 🟢 **MUERTO ⇒ el instrumento discrimina** |
| **H6** vocabulario de `region` en TODO el repositorio | 🟢 **`0` fuera del conjunto** (`510` × Global, `9` × EMEA, `6` × North America, `6` × LATAM, `5` × APAC) |
| **H7** empalmes regionales, caminando HACIA ARRIBA hasta su `###` | 🟢 **censo `1/1/1/1/1`, `0` extraviados** |
| **H8** sobre contra la copia de fuera del repositorio | 🟢 **`cmp -s` IDÉNTICO, `10.034 B`, `sha256₁₂ 3a7ff84d8e85`** |
| **H9** recuento de las tres series | 🟢 **`T616` · `P847` · `Pattern 77` · pase `101`**, coinciden con lo escrito |
| **H10** puerta del pase, re-ejecutada | 🟢 **`12/12` VERDE** |
| **H11** 🆕 orden de los `trending` (las fechas deben BAJAR) | 🟢 **VERDE en los dos**: `199` y `196` fechas, descendentes, primera `2026-12-22` |

**`839` inserciones / `0` supresiones.** ⚠️ **Cero supresiones porque las ocho líneas `updated:` YA decían
`2026-12-22`: el `p1138` cerró `27` minutos antes que la apertura de éste, el MISMO día natural. No se lea
como cambio de disciplina.**

🔵 **`H4` adjudicado, y `101-P11` ACIERTA con su mecanismo.** Los `2` crudos son:
`| **control negativo** \`gmilano/repo-inventado-control-101\` | … |` —marcado **porque el *slug* contiene
la subcadena `repo`**, siendo una fila de datos legítima— y
`| Primera línea no vacía del \`LICENSE\` | \`GNU GENERAL PUBLIC LICENSE\` |` —una **tabla transpuesta
CLAVE/VALOR**, la categoría exacta que el `p1138` ya había identificado. ⇒ 📌 **Se confirma `100-L4`: la
obligación `57` no es comprobable por la FORMA de la fila. Y el pase NO arregla el detector, y dice por
qué: distinguir CAMPO de ETIQUETA no lo hace ningún `grep`.** 🥇 **Pero sí añade un dato nuevo: el detector
también se dispara por una subcadena dentro de un *slug*, que es un tercer modo de fallo que el `p1138` no
había visto.**

🔵 **`H3` adjudicado, y REPRODUCE el veredicto del `p1138` desde un detector distinto.** Las `5` están
TODAS en `archive/` y NINGUNA en ficheros vivos: `3` son tablas realmente defectuosas
(`intel-market.md:1047`, `repos-foundations.md:1665`, `intel-market.md:5649`) y **`2` son arte ASCII**
(`compose-patterns.md:4262` y `4268`, el diagrama `+---+` / `|   |` de `DeepTutor`↔`instructional_agents`).
⇒ 🟢 **El `p1138` publicó `3` tras adjudicar `2` falsos positivos de arte ASCII; este pase publica `5`
crudos y adjudica los mismos `2`. Los dos pases COINCIDEN, y la aparente discrepancia `3`-vs-`5` es
crudo-vs-adjudicado — exactamente lo que la obligación `75` manda declarar.**

🔴 **DECLARADO Y NO HECHO — `0` acciones hacia fuera, `41.ª` pasada consecutiva** (`101-P12` ACIERTO):
`0` *issues*, `0` PR, `0` comentarios. **Y el caso vuelve a ser real: a la Library of Congress le bastaría
un fichero `LICENSE` con el texto `CC0` para que su implementación de referencia dejara de catalogarse como
no reutilizable, y Sakai podría declarar `ECL-2.0` en su `README` para que nadie siga vendiéndolo como
`Apache-2.0`. NADIE MIRA ESTA EJECUCIÓN EN VIVO ⇒ se declara y no se hace.**
🔵 **`101-P14` ACIERTO: `0` ejecución de código de terceros, `21.er` pase.** 🟢 **Lo que SÍ se hizo: `27`
repositorios CLONADOS y sus ficheros LEÍDOS — leer no es ejecutar, y la diferencia se dice.**

## Pase 102 (`p1140`, 2026-12-22) — 🥇🥇🥇 LA NOMINACIÓN PIDIÓ LOS NÚMEROS CORRECTOS AL INSTRUMENTO EQUIVOCADO: EL CORREGIDO DA `0/549` Y NO PRUEBA NADA, EL SIN CORREGIR DA `147/147` Y LO PRUEBA TODO

🔵 **Sobre sellado antes de la primera búsqueda web y de la primera llamada a la API** (`8.027 B`,
`sha256_12 a1c2152d7b3f`, `2026-12-22T03:37:39Z`), copia fuera del repositorio.
🔴 **Y con una IMPUREZA DECLARADA POR DELANTE: NO se selló antes del primer `clone`**, porque las
convenciones de esta casa se miden sobre el árbol y sin árbol no hay nada que medir. El `p1139` pudo
prometer las tres cosas; este pase sólo dos, **y por eso dijo dos.**

### 🥇🥇🥇 `102-L1` — LA FALACIA DEL INSTRUMENTO CORREGIDO

La nominación `1` del `p1139` era buena: falsable, barata y con los dos números predichos a valor
(**`≥1` desacuerdos en `GPL-3.0`, `0` en `MIT`**). **Nombró el operador equivocado.** Mandaba correr
`clasificar.py`, que es el instrumento **YA CORREGIDO** por el propio `p1139` — el que sustituyó la
subcadena global por el bloque de título. Correrlo da esto:

| Familia asignada por `license:` de GitHub | Con texto | Concuerdan | Desacuerdos | Sin texto (`404`) |
|---|---|---|---|---|
| `MIT` | `350` | `350` | **`0`** | `6` |
| `GPL-3.0` | `147` | `147` | **`0`** | `1` |
| `BSD-3-Clause` | `52` | `52` | **`0`** | `3` |
| **Total** | **`549`** | **`549`** | **`0`** | **`10`** |

⇒ 📌 **`0/549` no confirma `101-L1` ni la refuta: la corrección eliminó exactamente el defecto bajo
examen, y un instrumento no puede exhibir el fallo que su parche quitó.** El test que SÍ toca la
hipótesis corre el instrumento **SIN corregir**. Reconstruido como `ingenuo.py` —subcadena global, `AGPL`
antes que `GPL`, que es el anti-patrón que esta misma casa documentó— sobre **los mismos `549` ficheros**:

| Familia asignada | `n` | Desacuerdos del INGENUO | % | Cómo los etiqueta mal |
|---|---|---|---|---|
| `MIT` | `350` | **`0`** | `0,0 %` | — |
| `GPL-3.0` | `147` | **`147`** | **`100,0 %`** | **todas a `AGPL-3.0`** |
| `BSD-3-Clause` | `52` | **`0`** | `0,0 %` | — |

⇒ 🥇🥇🥇 **`101-L1` queda CONFIRMADA EN SU FORMA MÁS FUERTE, y no «≥1» sino `147` de `147`: el §13 de la
`GPL-3.0` no es una rareza de algunos ficheros, está en el `100 %` de la familia.** Y el criterio que la
nominación escribió (`≥1` en `GPL-3.0`, `0` en `MIT`) **se cumple EXACTAMENTE — pero lo cumple el
instrumento que la nominación NO nombró.**

📌 **`102-L1`: una prueba pre-registrada vale lo que vale el OPERADOR que nombra. Si un pase corrige un
instrumento y el siguiente prueba la hipótesis con el instrumento CORREGIDO, no mide la hipótesis: mide
el éxito del parche. Los dos instrumentos estaban en el MISMO repositorio y la nominación eligió el que
no podía fallar.** Extiende `62-L2` de `technology` (una restricción es propiedad del par mundo-operador)
al caso en que **el operador equivocado es la versión ARREGLADA del correcto.**

### 🥇🥇 `102-L4` — Y EL ERROR DEL INGENUO APUNTA A LA DIRECCIÓN CARA

Los `147` no se pierden en ruido: **`GPL-3.0` → `AGPL-3.0`** es pasar de copyleft de distribución a
copyleft **de red**. Sobre los dos LMS que este vertical más usa, el ingenuo dictamina:

| Repo | Licencia REAL (medida) | Veredicto del INGENUO | Consecuencia del error |
|---|---|---|---|
| https://github.com/moodle/moodle | **`GPL-3.0`** (`COPYING.txt`, `35.147 B`) | `AGPL-3.0` | **Prohíbe lo permitido**: obliga a publicar el servicio |
| https://github.com/chamilo/chamilo-lms | **`GPL-3.0`** (`LICENSE`, `35.147 B`) | `AGPL-3.0` | ídem |
| https://github.com/sakaiproject/sakai | **`ECL-2.0`** (`LICENSE`, `11.120 B`) | **`DESCONOCIDA`** | se cae del estante entero |

⇒ 📌 Es la clase de error que esta KB ya nombró como la más cara y silenciosa: **no rompe nada, no genera
incidente, sólo encarece la arquitectura para siempre.** 🟢 **Y `moodle` y `chamilo` dan `35.147 B`
EXACTOS los dos ⇒ mismo texto canónico `GPL-3.0`, medido y no supuesto.**

### 🥇 CORROBORACIÓN INDEPENDIENTE DE `101-L5`, Y NO SE BUSCÓ

`clasificar.py` sobre el `LICENSE` VIVO de `sakaiproject/sakai` devuelve **`ECL-2.0`**, no `Apache-2.0`.
El `p1139` lo había hallado LEYENDO; este pase lo obtiene por MÁQUINA sobre los bytes descargados hoy, y
por un canal distinto. **Dos operadores independientes, mismo veredicto.**

### 🎯 MARCADOR DEL SOBRE: `7` ACIERTOS · `1` PARCIAL · `4` FALLOS · `1` NO COMPROBADA

| # | Veredicto | Qué pasó |
|---|---|---|
| `102-P1` | ✅ **ACIERTO** | `raw.githubusercontent.com` da `200`. El bloqueo de `#541` es de TERCEROS, no de GitHub. |
| `102-P2` | ⚠️ **PARCIAL, y la mitad fallada se dice** | `0` en `MIT` ✅; **`≥1` en `GPL-3.0` ❌ — fueron `0`.** |
| `102-P3` | 🔴 **FALLO** | Predijo `[1,12]` desacuerdos `GPL-3.0` con el corregido; fueron **`0`**. |
| `102-P4` | 🔴 **FALLO** | Predijo que `BSD-3` desacordaría más; **`0` en las tres familias.** |
| `102-P5` | 🔴 **FALLO** | Predijo `≥1` `DESCONOCIDA`/`VACIO` entre los `549`; **`0`.** |
| `102-P6` | ✅ **ACIERTO** | `≥5` rutas muertas: **`10` de `559`.** |
| `102-P7` | ✅ **ACIERTO** | `51` pases de `education` desde el `2026-12-20`, puntero sin adelantar. |
| `102-P8` | ⚪ **NO COMPROBADA, Y SE DICE POR QUÉ** | Comprobarla exigía ATAR `automotive-kb`, que este pase no tiene tarea para tocar. **No se adjunta un repositorio para ganar un punto de marcador.** |
| `102-P9` | ✅ **ACIERTO** | El `last_status` sí dice «PUNTERO ADELANTADO A 8 Y VERIFICADO», y es cierto para `8` y nunca se repitió. |
| `102-P10` | ✅ **ACIERTO** | `19.ª` medición de las `4` consultas globales: **`0` agentes nuevos publicables.** `moodle-ai-skill-navigator`, único candidato, **ya está en esta KB (`29` menciones en este fichero)**. |
| `102-P11` | ✅ **ACIERTO** | LATAM sin fila propia de agente; aporta gobernanza y adopción. |
| `102-P12` | ✅ **ACIERTO** | `grandviewresearch.com`, `kenresearch.com` y `holoniq.com` → **`403 connect_rejected` los tres.** |
| `102-P13` | ✅ **ACIERTO** | `0` acciones hacia fuera, `42.ª` pasada. |
| `102-P14` | ✅ **ACIERTO** | `0` ejecución de código de TERCEROS, `22.º` pase. |

🟢 **Los `4` fallos y el parcial son TODOS del mismo bloque §1 y tienen UNA causa común: el sobre creyó
que el instrumento corregido podía fallar.** Ese error es precisamente `102-L1`, de modo que **el sobre
cayó en la falacia que el pase acabó nombrando** — y se publica así, no se maquilla.

🔴 **DECLARADO Y NO HECHO — `0` acciones hacia fuera, `42.ª` pasada consecutiva.** Y el caso vuelve a ser
real: a `OS4ED/openSIS-Classic` y a `LibraryOfCongress/bagit-python` les bastaría un fichero `LICENSE`
para dejar de catalogarse como no reutilizables. **NADIE MIRA ESTA EJECUCIÓN EN VIVO ⇒ se declara y no se
hace.** 🔵 **Lo que SÍ se hizo: `559` + `30` ficheros de concesión DESCARGADOS y LEÍDOS por máquina —
leer no es ejecutar, y la diferencia se dice.**

## Pase 103 (`p1141`, 2026-12-22) — 🥇🥇🥇 LAS `28` FICHAS EN QUE ESTA KB SE CONTRADICE A SÍ MISMA, ADJUDICADAS UNA A UNA POR EL FICHERO SERVIDO

**Hallazgo que no estaba en el sobre y que no necesitó red para aparecer.** Al censar la población
«afirma una licencia» (`1.307` *slugs* distintos, `2.428` filas de tabla) el extractor encontró **`28`
*slugs* para los que ESTA MISMA KB afirma DOS o TRES familias distintas en filas distintas**. No es un
desacuerdo con el mundo: es un desacuerdo interno, y se podía haber visto cualquier día de los últimos
`103` pases con `sort -u` sobre el par `(slug, familia)`.

🟢 **`26` de los `28` quedan adjudicados por el fichero servido hoy. `2` NO los adjudica ninguna de sus
afirmaciones, y las dos causas son distintas:** `frappe/education`, cuyo fichero de concesión clasifica
`DESCONOCIDA` (es el fichero de `19 B` que el `p942` publicó como pregunta abierta, y sigue abierta), y
`openfisca/openfisca-france`, que salió `SIN-FICHERO` en los `15` peldaños **y cuyo repositorio está vivo**
(`103-F4`) ⇒ **no es que no conceda: es que esta casa no sabe mirar donde concede.**
🔴 **Esta cifra la corrigió la propia puerta de higiene de este pase: la primera redacción decía `27` y `1`,
y el recuento de filas de la tabla publicada decía `28` con `2` sin adjudicar. Se declara el fallo en vez de
ajustar la prosa en silencio.**

🔴 **El reparto por clase importa más que el total:**

- **`7` son sólo GRANULARIDAD** (`LGPL` contra `LGPL-3.0`, `AGPL` contra `AGPL-3.0`): no hay error de
  familia, sólo celdas de precisión distinta. **No son defectos y no se cuentan como tales.**
- **`21` son familia DISTINTA.** De ellas, **`5` son `GPL` contra `AGPL`** —la clase de daño que `102-L4`
  nombró— y 🥇 **en las `5` gana `GPL`**: `moodle/moodle`, `GibbonEdu/core`,
  `Lumieducation/H5P-Nodejs-library`, `pascalhubacher/ilias-mcp` y `plastic-labs/tutor-gpt` **son GPL y
  esta casa guardaba a la vez la afirmación correcta y la sobre-restrictiva.**
- **`6` son `MIT` contra `AGPL`, la separación máxima posible**, y ahí el fichero reparte: gana `MIT` en
  `PrairieLearn/PrairieLearn` y `zs-andy/lms-cli`; gana `AGPL-3.0` en `frappe/lms`,
  `openedx/edx-platform`, `24kchengYe/human-skill-tree` y `HugeCatLab/ChatTutor`.

📌 **`103-L6`: una KB que APENDE no converge sola.** Cada pase añadió su fila sin leer la del pase
anterior, de modo que la contradicción no es un error de medición sino **una propiedad estructural de la
disciplina de apéndice**. El `p1140` midió `8/30` contra el mundo; esto mide `21/1.307` contra **sí
misma**, y la segunda cifra no la habría encontrado ninguna cantidad de red.
🔵 **Control barato que debería correr cada pase y hasta hoy no corría:** agrupar `(slug, familia)` sobre
los tres estantes y exigir cardinalidad `1`. Está escrito en
`compose/code/p1141-recenso-afirmadas/extraer_afirmadas.py` y **corre**.

### Tabla de adjudicación — las `28`, con el operador declarado

Operador: `extraer_afirmadas.py` agrupa `(slug, familia)` sobre los tres estantes y retiene cardinalidad `>1`;
`comparar.py` + `clasificar_v2.py` clasifican el fichero servido hoy vía `raw.githubusercontent.com/{slug}/HEAD/{nombre}`.

| Repo | Lo que esta KB afirmaba (dos o tres celdas) | Fichero servido hoy | Gana | Clase del desacuerdo |
|---|---|---|---|---|
| [`24kchengYe/human-skill-tree`](https://github.com/24kchengYe/human-skill-tree) | `AGPL-3.0` / `MIT` | `AGPL-3.0` (vía `LICENSE`) | `AGPL-3.0` | 🔴🔴 **MIT vs AGPL** — máxima separación posible |
| [`GibbonEdu/core`](https://github.com/GibbonEdu/core) | `AGPL-3.0` / `GPL-3.0` | `GPL-3.0` (vía `LICENSE`) | `GPL-3.0` | 🔴 **GPL vs AGPL** — la clase de daño `102-L4` |
| [`HKUDS/DeepTutor`](https://github.com/HKUDS/DeepTutor) | `AGPL-3.0` / `Apache-2.0` | `Apache-2.0` (vía `LICENSE`) | `Apache-2.0` | 🔴 familia distinta |
| [`HugeCatLab/ChatTutor`](https://github.com/HugeCatLab/ChatTutor) | `AGPL-3.0` / `MIT` | `AGPL-3.0` (vía `LICENSE`) | `AGPL-3.0` | 🔴🔴 **MIT vs AGPL** — máxima separación posible |
| [`Lumieducation/H5P-Nodejs-library`](https://github.com/Lumieducation/H5P-Nodejs-library) | `AGPL-3.0` / `GPL-3.0` | `GPL-3.0` (vía `LICENSE`) | `GPL-3.0` | 🔴 **GPL vs AGPL** — la clase de daño `102-L4` |
| [`OS4ED/openSIS-Classic`](https://github.com/OS4ED/openSIS-Classic) | `AGPL-3.0` / `GPL-2.0` / `LGPL-3.0` | `GPL-2.0` (vía `docs/License.txt`) | `GPL-2.0` | 🔴 familia distinta |
| [`PrairieLearn/PrairieLearn`](https://github.com/PrairieLearn/PrairieLearn) | `AGPL-3.0` / `MIT` | `MIT` (vía `LICENSE`) | `MIT` | 🔴🔴 **MIT vs AGPL** — máxima separación posible |
| [`bigbluebutton/bigbluebutton`](https://github.com/bigbluebutton/bigbluebutton) | `LGPL` / `LGPL-3.0` | `LGPL-3.0` (vía `LICENSE`) | `LGPL-3.0` | 🟡 GRANULARIDAD (misma familia, distinta precisión) |
| [`eecs-autograder/autograder-server`](https://github.com/eecs-autograder/autograder-server) | `LGPL` / `LGPL-3.0` | `LGPL-3.0` (vía `LICENSE.txt`) | `LGPL-3.0` | 🟡 GRANULARIDAD (misma familia, distinta precisión) |
| [`eu-digital-identity-wallet/eudi-srv-pid-issuer`](https://github.com/eu-digital-identity-wallet/eudi-srv-pid-issuer) | `Apache-2.0` / `MPL-2.0` | `Apache-2.0` (vía `LICENSE`) | `Apache-2.0` | 🔴 familia distinta |
| [`frappe/education`](https://github.com/frappe/education) | `AGPL-3.0` / `GPL-3.0` | `DESCONOCIDA` (vía `license.txt`) | 🔴 **NINGUNA DE LAS DOS** | 🔴 **GPL vs AGPL** — la clase de daño `102-L4` |
| [`frappe/lms`](https://github.com/frappe/lms) | `AGPL-3.0` / `MIT` | `AGPL-3.0` (vía `license.txt`) | `AGPL-3.0` | 🔴🔴 **MIT vs AGPL** — máxima separación posible |
| [`instructure/canvas-lms`](https://github.com/instructure/canvas-lms) | `AGPL` / `AGPL-3.0` | `AGPL-3.0` (vía `LICENSE`) | `AGPL-3.0` | 🟡 GRANULARIDAD (misma familia, distinta precisión) |
| [`jtayped/sakai-mcp`](https://github.com/jtayped/sakai-mcp) | `Apache-2.0` / `MIT` | `MIT` (vía `LICENSE`) | `MIT` | 🔴 familia distinta |
| [`moodle/moodle`](https://github.com/moodle/moodle) | `AGPL-3.0` / `GPL-3.0` | `GPL-3.0` (vía `COPYING.txt`) | `GPL-3.0` | 🔴 **GPL vs AGPL** — la clase de daño `102-L4` |
| [`nomadicjosh/etsis`](https://github.com/nomadicjosh/etsis) | `GPL-3.0` / `MIT` | `MIT` (vía `LICENSE.md`) | `MIT` | 🔴 familia distinta |
| [`odoo/odoo`](https://github.com/odoo/odoo) | `LGPL` / `LGPL-3.0` | `LGPL-3.0` (vía `LICENSE`) | `LGPL-3.0` | 🟡 GRANULARIDAD (misma familia, distinta precisión) |
| [`openeducat/openeducat_erp`](https://github.com/openeducat/openeducat_erp) | `LGPL` / `LGPL-3.0` | `LGPL-3.0` (vía `LICENSE`) | `LGPL-3.0` | 🟡 GRANULARIDAD (misma familia, distinta precisión) |
| [`openedx/edx-platform`](https://github.com/openedx/edx-platform) | `AGPL-3.0` / `MIT` | `AGPL-3.0` (vía `LICENSE`) | `AGPL-3.0` | 🔴🔴 **MIT vs AGPL** — máxima separación posible |
| [`openfisca/openfisca-france`](https://github.com/openfisca/openfisca-france) | `AGPL` / `AGPL-3.0` | `SIN-FICHERO` (vía `0-de-15`) | 🔴 **NINGUNA DE LAS DOS** | 🟡 GRANULARIDAD (misma familia, distinta precisión) |
| [`pascalhubacher/ilias-mcp`](https://github.com/pascalhubacher/ilias-mcp) | `AGPL-3.0` / `GPL-3.0` | `GPL-3.0` (vía `LICENSE`) | `GPL-3.0` | 🔴 **GPL vs AGPL** — la clase de daño `102-L4` |
| [`plastic-labs/tutor-gpt`](https://github.com/plastic-labs/tutor-gpt) | `AGPL-3.0` / `GPL-3.0` / `MIT` | `GPL-3.0` (vía `LICENSE`) | `GPL-3.0` | 🔴 familia distinta |
| [`sakaiproject/sakai`](https://github.com/sakaiproject/sakai) | `Apache-2.0` / `ECL-2.0` | `ECL-2.0` (vía `LICENSE`) | `ECL-2.0` | 🔴 familia distinta |
| [`scieloorg/opac`](https://github.com/scieloorg/opac) | `BSD-2-Clause` / `BSD-3-Clause` | `BSD-2-Clause` (vía `LICENSE`) | `BSD-2-Clause` | 🟡 GRANULARIDAD (misma familia, distinta precisión) |
| [`smlfg/ilias-cli`](https://github.com/smlfg/ilias-cli) | `GPL-3.0` / `MIT` | `MIT` (vía `LICENSE`) | `MIT` | 🔴 familia distinta |
| [`ufal/udpipe`](https://github.com/ufal/udpipe) | `GPL-3.0` / `MPL-2.0` | `MPL-2.0` (vía `LICENSE`) | `MPL-2.0` | 🔴 familia distinta |
| [`wannaphong/LaoNLP`](https://github.com/wannaphong/LaoNLP) | `Apache-2.0` / `MIT` | `Apache-2.0` (vía `LICENSE`) | `Apache-2.0` | 🔴 familia distinta |
| [`zs-andy/lms-cli`](https://github.com/zs-andy/lms-cli) | `AGPL-3.0` / `MIT` | `MIT` (vía `LICENSE`) | `MIT` | 🔴🔴 **MIT vs AGPL** — máxima separación posible |

## Pase 104 (`p1142`, 2026-12-22) — 🥇🥇🥇 EL CENSO DE AGENTES CIERRA EN `0` POR `21.ª` VEZ, Y LO QUE SÍ SE MOVIÓ ES QUE EL `SIN-FICHERO` DE ESTA CASA ERA `55 %` INVENTO DE SU PROPIA CONCURRENCIA

**Las `4` consultas globales del *prompt* se corrieron tal cual, por `21.ª` vez consecutiva, y dieron
`0` agentes nuevos adoptables.** El agotamiento ya no es noticia; lo que este pase aporta es que **los `2`
nombres que los agregadores presentaron como novedad ya estaban censados aquí, y uno de ellos ni siquiera
sirve `README`.** ⇒ `104-P6` **ACIERTO**.

### Los `4` candidatos que las consultas globales devolvieron, adjudicados uno a uno

Operador: `grep -ril <nombre>` sobre `agents/`, `repos/`, `verticals/`, `compose/patterns.md` e `intel/`
para la pertenencia; escalera de nombres sobre `raw.githubusercontent.com/{slug}/HEAD/{nombre}` para la
concesión; `README.md` por el mismo canal para la existencia.

| Repo | Concesión servida hoy | ¿Ya estaba en esta KB? | Veredicto de este pase |
|---|---|---|---|
| [`HKUDS/DeepTutor`](https://github.com/HKUDS/DeepTutor) | `Apache-2.0` (adjudicado en el `p1141` vía `LICENSE`) | **Sí**, en los `8` ficheros | 🔵 **No es nuevo.** Entró con la tendencia de `2026-10-30`; el agregador lo reofrece `53` días después |
| [`Nutlope/llamatutor`](https://github.com/Nutlope/llamatutor) | `MIT` | **Sí**, en los `8` ficheros | 🔵 **No es nuevo** |
| [`GarethManning/education-agent-skills`](https://github.com/GarethManning/education-agent-skills) | 🔴 **`CC-BY-SA-4.0`** (`LICENSE`, `200`) | **Sí**, en los `8` ficheros, `intel/measured-unusable.md` incluido | 🔴 **No es una concesión de software.** Es contenido bajo `CC-BY-SA`: `Globant` no puede embarcarlo como código y la cláusula `SA` contamina la obra derivada |
| [`Berserk-hub/moodle-ai-skill-navigator`](https://github.com/Berserk-hub/moodle-ai-skill-navigator) | 🔴 **ninguna: `README.md` da `404`** | **Sí**, en `7` ficheros | 🔴 **El agregador lo lista y el canal no lo sirve.** Renombrado, movido o privado — y la lista que lo anuncia no lo comprueba |

📌 **`104-L1`: un agregador de tendencias no es un censo, es una caché.** De `4` nombres presentados como
novedad de `2026`, `4` ya estaban aquí, `1` no tiene concesión de software y `1` no existe por el canal
que lo publicita. **El coste de volver a mirar es bajo; el de creérselo, no.**

🔴 **Lo que este pase NO midió, dicho para que no se lea como cobertura:** no se buscó agente nuevo por
otro discriminante que los `4` del *prompt*. El `p1137` ya midió que cambiar el discriminante a tarea
duplica las filas y sigue dando `0`, y por eso aquí no se gastó presupuesto: **se gastó en la capa de
concesión, que era donde había movimiento.** Ver `repos/foundations.md` y `T633`–`T640`.

## Pase 105 (`p1143`, 2026-12-22) — 🥇🥇🥇 EL CERO DE `21` PASES ERA PROPIEDAD DEL **DISCRIMINANTE GLOBAL**, NO DEL MUNDO: UNA POBLACIÓN SELECCIONADA **POR** REGIÓN DEVUELVE `3` CONCESIONES `MIT` AL PRIMER INTENTO

**Las `4` consultas globales del *prompt* se corrieron tal cual, por `22.ª` vez, y volvieron a dar `0`
agentes nuevos adoptables** (`105-P1` **ACIERTO**): los nombres que los agregadores presentan como novedad
—`HKUDS/DeepTutor`, `Nutlope/llamatutor`, el *plugin* de Moodle— ya estaban censados aquí.
🥇 **Pero este pase recogió la nominación `G1142-6` —en `104` pasadas NINGUNA había sondeado una población
seleccionada *POR* región, todas atribuían región a una población global— y el resultado cambia la lectura
del cero.**

### El experimento, con su operador por delante

Población construida **desde** el discriminante regional: `gh api -X GET search/repositories` con `12`
consultas, `3` por región, con tokens propios de cada una (`FERPA`, `Common Core`, `Ed-Fi` · `Abitur`,
`baccalauréat`, `GCSE` · `gaokao`, `CBSE`, `JEE NEET` · `educación escuela`, `ENEM`, `matrícula escolar`).
Pertenencia al censo por `grep -ril <slug>` sobre los `8` ficheros. Concesión por escalera de `12` nombres
sobre `raw.githubusercontent.com/{slug}/HEAD/{nombre}`, **a `-P 3`**.

| Medida | Valor |
|---|---|
| Filas devueltas | `134` → `132` *slugs* únicos |
| Ya censados en esta KB | **`16`** |
| **NO censados** | **`116`** |
| No censados, `≥5★` y empujados en `2026` | **`11`** ⇒ población adjudicable |

📌 **`105-L1` (y `105-P2` ACIERTO FUERTE): el cero de `21` pases no mide el mundo, mide la consulta.**
El *prompt* pregunta en inglés por «AI agents education» y el mundo que responde está en inglés y ya está
censado. Preguntar por `gaokao` o por `matrícula escolar` devuelve población viva que este censo **nunca
había visto**, y lo hace al primer intento. **El agotamiento era del instrumento.**

### Los `11` adjudicados uno a uno, contra los bytes servidos

| Repo | Concesión servida hoy | Veredicto | Región |
|---|---|---|---|
| [`nanfeng081/ShiJieMath`](https://github.com/nanfeng081/ShiJieMath) | **`MIT`** (`LICENSE`, `200`, `1.080` B) | 🟢 **ADOPTABLE** · `170★` · `HTML` · manual interactivo de matemáticas de bachillerato para el nuevo `gaokao` `2027`, offline y sin anuncios, con suite de creación asistida | APAC |
| [`YADUNANDAN-SINGH/exam-paper-predictor`](https://github.com/YADUNANDAN-SINGH/exam-paper-predictor) | **`MIT`** (`LICENSE`, `200`, `1.073` B) | 🟢 **ADOPTABLE** · `8★` · *Claude skill* que predice el próximo examen a partir de exámenes reales anteriores y **se retro-valida contra años pasados** | APAC |
| [`wuxidixi053-a11y/gaokao-volunteer-skill`](https://github.com/wuxidixi053-a11y/gaokao-volunteer-skill) | **`MIT`** (`LICENSE`, `200`, `1.057` B) | 🟢 **ADOPTABLE** · `6★` · `Python` · *skill* de diligencia debida sobre centro y titulación para la solicitud del `gaokao`, con verificación contra dato oficial | APAC |
| [`maxingan2412/MathInsight`](https://github.com/maxingan2412/MathInsight) | 🔴 **Creative Commons** (`LICENSE`, `200`, `19.127` B) | 🔴 **NO es concesión de software** · `344★` · análisis de aprendizaje con modelo de Rasch sobre banco de `gaokao` | APAC |
| [`yulaoshizuikeai/Physics-Note`](https://github.com/yulaoshizuikeai/Physics-Note) | 🔴 **Creative Commons** (`LICENSE`, `200`, `16.304` B) | 🔴 **NO es concesión de software** · `5★` | APAC |
| [`XucroYuri/lever-gaokao`](https://github.com/XucroYuri/lever-gaokao) | 🔴 **Creative Commons** (`LICENSE`, `200`, `1.207` B) | 🔴 **NO es concesión de software** · `12★` · agente de relleno de solicitud | APAC |
| [`Samielakkad/AI-EdTech-Sovereign-School-OS`](https://github.com/Samielakkad/AI-EdTech-Sovereign-School-OS) | 🔴🔴 **`LICENSE` que NIEGA** (`200`, `688` B) | 🔴🔴 **CERO DERECHOS** — ver `105-L2` · `5★` | NA |
| [`SvalTech/studylocus`](https://github.com/SvalTech/studylocus) | **ninguna en la escalera de `12`** (`404` ×12) | 🔴 `SIN-FICHERO` · `8★` · panel de preparación `JEE/NEET` | APAC |
| [`beenhow/ESW`](https://github.com/beenhow/ESW) | **ninguna en la escalera de `12`** | 🔴 `SIN-FICHERO` · `7★` | APAC |
| [`cvgoudartrain/notebooklm-education-hub`](https://github.com/cvgoudartrain/notebooklm-education-hub) | **ninguna en la escalera de `12`** | 🔴 `SIN-FICHERO` · `11★` | APAC |
| [`eomeyer777/redacao-parana`](https://github.com/eomeyer777/redacao-parana) | **ninguna en la escalera de `12`** | 🔴 `SIN-FICHERO` · `5★` · único hallazgo LATAM del sondeo | LATAM |

**`3` de `11` sirven concesión permisiva = `27 %`** ⇒ `105-P3` **ACIERTO** (predijo `<50 %`).

### 🔴🔴 `105-L2` — UN FICHERO LLAMADO `LICENSE` QUE SIRVE `200` PUEDE SER LA NEGACIÓN EXACTA DE UNA CONCESIÓN

`Samielakkad/AI-EdTech-Sovereign-School-OS` sirve `LICENSE` con `200` y `688` B. Su cuerpo dice, literal:

> `Copyright (c) 2026 Sami El Akkad. All rights reserved.` … `NO PERMISSION is granted to use, copy,
> modify, merge, publish, distribute, sublicense, sell, train machine-learning models on, or create
> derivative works from any part of this repository`

📌 **Nace la clase `#561`: `LICENCIA-QUE-NIEGA`.** Hasta hoy esta casa trataba `ladder == 200` como
«concesión localizada» y pasaba a clasificar el cuerpo; un `200` en el nombre correcto **no es evidencia de
concesión, puede ser su opuesto exacto.** 🔴 **Toda afirmación de «concesión localizada» pagada en pases
anteriores por `200` en la escalera SIN leer el cuerpo queda NO COMPROBADA para esta clase** — no se afirma
que esté mal, se afirma que no está comprobado. **Y el `prompt` la cazaría menos aún: `license.spdx_id` de
la API dice `NOASSERTION` para este repo, igual que para un `CC0`.**

### 📌 `105-L3` — `NOASSERTION` NO TIENE SIGNO, Y AHORA SE SABE QUE ABARCA TAMBIÉN EL EXTREMO NEGATIVO

`technology` `62-L4` concluyó que `NOASSERTION` es señal de «ábrelo» tras encontrar un `CC0` (la concesión
más permisiva que existe). Este pase encuentra, bajo la **misma** etiqueta: `CC-BY` ×3 (contenido, no
software) y **un «todos los derechos reservados» explícito**. ⇒ **El indicador abarca de la concesión
máxima a la concesión nula. Sigue siendo señal de «ábrelo» — pero abrirlo puede devolver un `NO`.**

🔴 **Lo que este pase NO midió, dicho para que no se lea como cobertura:** no se sondeó población regional
con discriminante de **lengua** (el pase `50` ya midió que la lengua no es la región, y el `51` lo vio
fallar al revés); no se buscó agente nuevo por discriminante de tarea (el `p1137` ya lo midió). Ver
`repos/foundations.md`, `T641`–`T648` y `compose/patterns.md` `Pattern 81`.

## Pase 106 (`p1144`, 2026-12-22) — 🥇🥇🥇 `G1143-1` SE SALDA REFUTANDO A LA CLASE QUE LA CREÓ: `0` DE `9` CUERPOS NIEGAN, Y LO QUE ESTABA MAL MEDIDO ERA LA PUERTA, QUE NO TIENE RAMA `GPL`

**Las `4` consultas globales del *prompt*, por `23.ª` vez: `0` agentes nuevos adoptables.** Los `13`
candidatos devueltos están censados los `13` (`grep -ril` sobre los `8` ficheros más `intel/open-gaps.md`
e `intel/measured-unusable.md`). ⇒ `106-P1` **ACIERTO**.

🔴 **`106-P2` REFUTADA, y se publica como refutación y no como matiz.** Corrida la puerta `P854` sobre las
`13` filas de esta KB cuya concesión vive en ruta **NO raíz** —la población exacta que `G1143-1` declaró
`NO COMPROBADA`— **ninguno de los `9` cuerpos servidos niega derechos**. `LICENCIA-QUE-NIEGA` (`#561`)
**no se reproduce fuera de su caso de descubrimiento**. 📌 **`106-L1`: `G1143-1` no era deuda de las FILAS.
Las filas estaban bien; el instrumento con el que se iban a comprobar es el que estaba mal.**

### 🔴 La puerta que esta casa escribió hace un pase es ciega en el centro de su propio vertical

| Familia | ¿Rama en `P854`? | Peso en esta KB |
|---|---|---|
| `Apache-2.0` · `MIT` · `BSD` | 🟢 sí | alto |
| `AGPL-3.0` | 🟢 sí | medio (`Open edX`) |
| `Creative Commons` | 🟢 sí | bajo |
| 🔴 **`GPL-3.0`** | **NO** | **`Moodle` · `Koha` · `Chamilo`** |
| 🔴 **`GPL-2.0`** | **NO** | **`openSIS` · `course-tencent-cloud`** |
| 🔴 **`LGPL-3.0`** | **NO** | **`OpenEduCat`** |

**`5` de `9` cuerpos cayeron a `UNKNOWN-LEER-A-MANO`; leídos a mano, `4` eran `GNU GPL` inequívoco desde el
primer renglón.** 🟢 Añadidas las ramas (**`P855`**), `4` de los `5` clasifican solos. 📌 **`106-L2`: una
puerta de licencias sin rama `GPL` no falla en los bordes; falla en el centro del vertical educativo, donde
el copyleft fuerte es la norma y no la excepción.** ⚠️ **Y la escribió el pase inmediatamente anterior, que
la dio por «demostrada» sobre una población de `1`.**

### Veredictos de la puerta, las `13` filas, con el control en el mismo lote

| Fila | Ruta publicada | Paso 1 | Paso 2 (cuerpo servido) | Bytes · `sha256₁₂` |
|---|---|---|---|---|
| `moodle/moodle` | `main/COPYING.txt` | `200` | 🟢 `GPL-3.0` | `35.147` · `8ceb4b9ee5ad` |
| `moodlehq/moodleapp` | `main/COPYING.txt` | `200` | 🟢 `Apache-2.0` | `11.358` · `cfc7749b96f6` |
| `OS4ED/openSIS-Classic` | `master/docs/License.txt` | `200` | 🟢 `GPL-2.0` (con `BOM`) | `17.286` · `224ac3d403e3` |
| `xiaochong0302/course-tencent-cloud` | `v2/LICENSE` | `200` | 🟢 `GPL-2.0` | `18.092` · `8177f9751321` |
| `openedx/XBlock` | `master/LICENSE.TXT` | `200` | 🟢 `Apache-2.0` | `11.358` · `cfc7749b96f6` |
| `openedx/xblock-sdk` | `master/LICENSE.TXT` | `200` | 🟢 `Apache-2.0` | `11.358` · `cfc7749b96f6` |
| `PRX/badges_engine` | `master/MIT-LICENSE` | `200` | 🟢 `MIT` | `1.048` · `631d3ebded87` |
| `digitalcredentials/learner-credential-wallet` | `LICENSE@HEAD` | `200` | 🟢 `MIT` | `1.092` · `1032f65dd2f6` |
| `chamilo/chamilo-lms` | `master/license.txt` | `200` | 🟡 **`CONCESIÓN-SIN-TEXTO`** | `1.816` · `25ecbae7c778` |
| `frappe/education` | `develop/license.txt` | `200` | 🔴 declaración de `19 B`, no concesión | `19` · `1fcecf395312` |
| `Koha-Community/Koha` | `main/COPYING` | 🔴 `404` | 🟢 **resuelto en `HEAD/LICENSE`** | `35.151` · `e79e9c8a0c85` |
| `mozilla/openbadges-badgekit` · `-discovery` | *(no publicaban esa ruta)* | `404` | — mina de MI extractor | — |
| **control `gmilano/control-inventado-p1144`** | `main/LICENSE` | `404` | `SIN-FICHERO` | — |

### 🟡 Nace `#570`: `CONCESIÓN-SIN-TEXTO`, el espejo exacto de `#561`

`chamilo/chamilo-lms` sirve `1.816 B` que esta casa tenía anotados como *«NO es un texto de licencia»*.
**Es cierto y es engañoso.** El cuerpo no lleva el articulado, pero sí lleva el aviso operativo:
*«This program is free software: you can redistribute it and/or modify it under the terms of the GNU
General Public License … either version 3 of the License, or (at your option) any later version»*, y
remite el articulado a `documentation/license.html`. ⇒ 🟢 **Chamilo concede, y concede `GPL-3.0`-o-posterior
(más permisiva en versión que una `GPL-3.0` seca).** 📌 **`106-L6`: «no hay texto de licencia» y «no hay
concesión» son proposiciones distintas y esta casa las tenía pegadas. `#561` niega con texto; `#570` concede
sin texto. Un censo que sólo mire si el fichero «parece una licencia» se equivoca en los DOS sentidos.**

### 🟢 `9` altas regionales, todas con concesión leída en bytes servidos

Detalle, cifras y el control inventado en `agents/trending.md` `p1144`. **`8` APAC (`gaokao`) + `1` LATAM
(`dvzvd/corretor-enem`, `MIT`, corrector de redacción `ENEM` por `5` competencias, agnóstico de agente,
calibrado sobre `11.147` redacciones)**. 🔴 **De `23` «nuevos» que ofreció el canal regional, `15` son
homógrafos: `ENEM` casa con la subcadena «enemy» y `NEET` con el usuario `neet` y la marca *NeetCode*.**

🔴 **Lo que este pase NO midió, dicho para que no se lea como cobertura:** no se sondeó la población
`agents/top.md` completa (sólo las filas de ruta no raíz); no se re-censó África (`G1142-3` sigue abierta);
no se ejecutó código de terceros; `gh api repos/{slug}` **está RECHAZADO fuera del ámbito de la sesión**, de
modo que toda la metadata de las `9` altas viene de `search/repositories` con `repo:` y de `raw`, nunca del
*endpoint* de repositorio. Ver `repos/foundations.md`, `T649`–`T656` y `compose/patterns.md` `Pattern 82`.

## Pase 107 (`p1145`, 2026-12-22) — 🥇🥇🥇 EL CENSO DE AGENTES CIERRA EN `0` POR `22.ª` VEZ, PERO EL DISCRIMINANTE REGIONAL ENTREGA LA PRIMERA PIEZA `MIT` DE EMEA CON ADOPCIÓN REAL (`206★`)

**Las `4` consultas globales del *prompt*, por `24.ª` vez: `0` agentes nuevos adoptables** (`107-P1`
ACIERTO; los `12` candidatos están censados, comprobado por `grep -ril`). **Y el censo de AGENTES de
educación cierra en `0` por `22.ª` vez consecutiva — se publica como medición repetida, no como silencio.**

🔴 **DECLARACIÓN DE ALCANCE, POR DELANTE: ninguna de las `10` altas de este pase es un AGENTE.** Son corpus,
temarios, simuladores de acceso y gestión de expedientes. **Esta casa lleva `22` pases midiendo que la capa
agentica de este vertical está vacía fuera de los `13` nombres ya censados, y el modo honesto de informarlo
es seguir diciéndolo mientras se publica lo que SÍ hay.** El mínimo de `5` filas del *prompt* **no se paga
con filas inventadas**: se paga con las `10` piezas reales de abajo, declarando qué son.

### 🥇 Altas de EMEA y MENA — el cuarto instrumento regional (`107-F1`)

Concesión **leída en bytes servidos** por `raw`, sondeo acoplado al código de estado; `SIN-FICHERO`
confirmado por **`git clone --depth 1` + listado de raíz**, no por la escalera de nombres (`107-L4`).

| Nombre | Repo | Licencia (bytes servidos) | ★ | Región | Qué es, y qué NO es |
|---|---|---|---:|---|---|
| MATURA-INFORMATYKA | [`wernexnrs/MATURA-INFORMATYKA`](https://github.com/wernexnrs/MATURA-INFORMATYKA) | 🟢 **`MIT`** · `1.107 B` · `e8bc4641b315` | **`206`** | EMEA | Algoritmos y teoría del temario oficial de la *Matura* polaca de informática, en Python. **Corpus de contenido, NO un agente** |
| getLearn | [`Pixel48/getLearn`](https://github.com/Pixel48/getLearn) | 🔴 `GPL-3.0` · `35.149 B` · `3972dc9744f6` | `20` | EMEA | Estudio en grupo orientado a *Matura*. **Copyleft fuerte** |
| Matemáticas Selectividad | [`DanielSevillano/matematicas-selectividad`](https://github.com/DanielSevillano/matematicas-selectividad) | 🔴 `GPL-3.0` · `35.149 B` · `3972dc9744f6` | `1` | EMEA | Exámenes de Selectividad de matemáticas de Andalucía |
| EE-09 | [`jankupczyk/EE-09`](https://github.com/jankupczyk/EE-09) | ⛔ **`All Rights Reserved`** · `537 B` · `89ffbb22b022` | `41` | EMEA | Arkusze resueltos del examen profesional polaco. **NO IMPORTABLE: niega todos los derechos** (clase `#561`) |
| Física 2.º Bach PAU | [`jeroarenas/fisica-2bach-pau`](https://github.com/jeroarenas/fisica-2bach-pau) | ⛔ **`CC BY-NC-SA 4.0`** · `19.018 B` · `600ca4e25fe1` | `1` | EMEA | Apuntes de física para la PAU. **`NonCommercial` ⇒ inservible en *engagement* de cliente** |
| Matura-Informatyka | [`Chr1skyy/Matura-Informatyka`](https://github.com/Chr1skyy/Matura-Informatyka) | 🔴 **SIN FICHERO** (clon: `20` en raíz, `0` de licencia) | `37` | EMEA | *Matura* de informática. **Ausencia REAL, confirmada por clon** |
| Tawjihi School Records | [`sondosaabed/Tawjihi-School-Records`](https://github.com/sondosaabed/Tawjihi-School-Records) | 🔴 **SIN FICHERO** (clon: `7` en raíz) | `11` | EMEA | Gestión de expedientes escolares en Java/JavaFX, Palestina |
| tawjihi-plain-data | [`Yousefjb/tawjihi-plain-data`](https://github.com/Yousefjb/tawjihi-plain-data) | 🔴 **SIN FICHERO** (clon: `9` en raíz) | `3` | EMEA | Resultados del *Tawjihi* palestino `2005`–`2020` |
| MADARIK | [`bahaa-amjad/MADARIK`](https://github.com/bahaa-amjad/MADARIK) | 🔴 **SIN FICHERO** (clon: `17` en raíz) | `2` | EMEA | App de estudio para alumnos de *Tawjihi* |
| Asesoría automática de carrera | [`blazzqueezz/Asesoria-automatica-de-carrera-universitaria`](https://github.com/blazzqueezz/Asesoria-automatica-de-carrera-universitaria) | 🔴 **SIN FICHERO** (clon: `11` en raíz) | `1` | EMEA | Simulador de acceso universitario `EBAU` con ponderaciones y plan B |

🟢 **`10` de `10` son ALTAS** (`censado_en = 0` comprobado antes de escribir). 🔴 **Y el reparto de concesión
es el titular incómodo: de `10` piezas, `1` es adoptable (`MIT`), `2` son copyleft fuerte, `2` están
expresamente cerradas y `5` no tienen licencia. `1` de `10` reutilizable.**

### 🎯 `107-L1` — el `0` de EMEA era del OPERADOR, y la causa es el VOLUMEN DEL TOKEN

El `p1143` y el `p1144` dejaron EMEA en `0` en el eje de código bajo **tres** instrumentos disjuntos. El
cuarto —preguntar por el examen nacional **en la lengua nacional**— lo rompe. 🔴 **La causa medida no es
«Europa no programa»: es que la flota eligió `Abitur` (token RARO, `0` resultados) y no `Matura` (token
COMÚN, `2.848`).** ⇒ **Obligación 76: un `0` regional no se publica como hecho sobre la región hasta haber
probado `≥2` tokens de VOLUMEN distinto.** Es `62-L2` de `technology` («una restricción de orden es
propiedad del par (mundo, OPERADOR)») aplicada a un CERO en vez de a un orden.

### 🎯 Marcador del sobre `p1145` — `7` ACIERTOS · `1` PARCIAL · `4` FALLOS DECLARADOS

Sobre sellado **antes** de la primera búsqueda web y de la primera llamada a la API de GitHub:
`compose/predicciones_p1145.md`, **`8.511 B`**, `sha256₁₂ 68cfffac1bcc`, `2026-12-22T09:35:28Z`.

| # | Veredicto | Qué pasó |
|---|---|---|
| `107-P1` | 🟢 **ACIERTO** | `24.ª` vez: `0` agentes nuevos de las `4` consultas globales |
| `107-P2` | 🟢 **ACIERTO** | `GPL-3.0`: `3` valores de palabra / `7` de byte. `AGPL-3.0`: `2` / `6`. ⚠️ `GPL-2.0` con `n=3`: test degenerado, **no se presenta como confirmación** |
| `107-P3` | 🔴 **FALLO DECLARADO** | Predije `≥70 %` sirviendo `https://`. **Son `3` de `8` = `37,5 %`: `http://` es MAYORÍA.** La migración de la FSF es minoritaria en este corpus porque **un fichero de licencia copiado no se actualiza cuando la FSF cambia su web** |
| `107-P4` | 🟢 **ACIERTO EXACTO** | `http→https` aporta `4 B` de `702 B` = `0,57 %`, y hay **`4` causas más**, no `2` |
| `107-P5` | 🔴 **FALLO DECLARADO, y el que más paga** | Predije `0` de `3` declarando procedencia. **Son `3` de `3`**, una con registro de `1.189` fichas |
| `107-P6` | 🟢 **ACIERTO** | Predije `≥1` con fichero en raíz; **salieron `7` de `7`** |
| `107-P7` | 🟡 **PARCIAL, y la mitad fallada es MÍA** | `next: 8` sigue ✅; pero el umbral de «`3` días» era **aritméticamente imposible** (mina `#583`) |
| `107-P8` | 🔴 **FALLO DECLARADO, y es EL TITULAR** | Predije EMEA en `0`. **Devolvió `10` altas, con `206★` bajo `MIT`** |
| `107-P9` | 🟢 **ACIERTO** | `0` leyes nacionales de IA en educación de `2026` en LATAM |
| `107-P10` | 🟢 **ACIERTO** | `5` de `7` minas son defecto de mi propio instrumento |
| `107-P11` | 🔴 **FALLO** | Ramas `3.190` → `3.190`: **no crecieron** en los `~25` min del pase |
| `107-P12` | 🟢 **ACIERTO** | Banner `656` = recuento `656`. **Deriva CERO, primera vez en ocho pases** |

📌 **Los `4` fallos valen más que los `7` aciertos, y conviene decirlo: `107-P8` abrió una región entera,
`107-P5` evitó que esta casa escribiera una advertencia legal de cosecha propia sobre un corpus que ya
traía registro, y `107-P3` descubrió que un fichero de licencia es una FOTOGRAFÍA fechada de la web de la
FSF, no un documento vivo.**

## Pase 108 (`p1146`, 2026-12-22) — 🥇🥇🥇 EL CENSO DE AGENTES CIERRA EN `0` POR `25.ª` VEZ, Y LA LEY QUE EXPLICABA LOS CEROS REGIONALES SE CAE CON UNA RESTA

**Las `4` consultas globales del *prompt*, corridas tal cual, por `25.ª` vez consecutiva: `0` agentes
nuevos adoptables para esta tabla.** Devolvieron el mismo conjunto ya censado (`OpenHands`, `hermes-agent`,
`Flowise`, `Langflow`, `Dify`, `HKUDS/DeepTutor`, `Nutlope/llamatutor`, `microsoft/AI-For-Beginners`,
`generative-ai-for-beginners`, `moodle-ai-skill-navigator`, `TapXWorld/ChinaTextbook`, `OpenEduCat`),
comprobado por `grep -ril` sobre los `8` ficheros más `intel/open-gaps.md`. ⇒ **`108-P1` ACIERTO.**

🔴 **Y se repite lo que el `p1145` ya dijo: el acierto NO es información.** `25` pases con el mismo
resultado miden el AGOTAMIENTO DE LA CONSULTA, no el vacío del mundo. **La capa agéntica de este vertical
sigue sin tener un solo agente nuevo adoptable que entre por la puerta del *prompt*.**

### 🔵 Lo único agéntico que tocó este pase, y ya estaba censado

`thalleskayke6/skill-professor-concurso-publico` (`18★`, `NOASSERTION`) apareció por el token
`concurso público` y **es literalmente una *skill* de tutoría de examen para Claude Code y ChatGPT** —es
decir, exactamente la clase de artefacto que esta tabla busca—, **pero `censado_en = 1`: esta casa ya lo
tenía.** 🟢 **Se declara para que no se cuente como alta.**

### 🥇🥇🥇 `108-L1` — LA LEY NUEVA, Y REFUTA A LA DEL PASE ANTERIOR CON UNA RESTA

El `p1145` cerró con `107-L1`: *«un `0` regional es propiedad del VOLUMEN del token»*, y archivó `Abitur`
como **«`0`, y ahora se sabe que por RARO»**. **Medido este pase con el mismo instrumento: `Abitur` =
`803` y `baccalaureat` = `434`.** El token declarado demasiado raro es **`1,85×` MÁS GRANDE** que uno que
en este pase rinde **`6` de `6`** en plano. ⇒ 📌 **`107-L1` REFUTADA. La sustituye `108-L1`: el
rendimiento en-plano lo predice si el token es PREFIJO DE UNA PALABRA CORRIENTE EN ALGÚN IDIOMA**
(`Abitur`→`Abiturient` ru/az, `prova`→`provable` en, `simulado`→`simulador` pt/es,
`Matura`→`maturador` pt), **no su volumen.** Tabla de los `9` tokens y atribución de los `6` primeros de
`Abitur` en `agents/trending.md` `108-F1`.

📌 **Consecuencia para esta tabla, y es de método: la obligación `76` del `p1145` («un `0` regional no se
publica como hecho sobre la región hasta haber probado `≥2` tokens de VOLUMEN distinto») queda MAL
ESPECIFICADA y se corrige — lo que hay que variar no es el volumen, es la MORFOLOGÍA: `≥2` tokens de los
cuales al menos uno NO sea prefijo de palabra corriente.**

### 🎯 Marcador del sobre `p1146` — `5` aciertos · `1` parcial · `3` fallos declarados

| Predicción | Veredicto | Nota |
|---|---|---|
| `108-P1` — `0` agentes nuevos de las `4` consultas | 🟢 **ACIERTO** | `25.ª` vez; el acierto ya no informa |
| `108-P2` — `≤150` fichas tras el cruce `permitted × local` | 🔴 **FALLO** | Son **`597`**, el `100 %`. Confundí `status` con `availability` |
| `108-P3` (central) — LATAM se cae con token COMÚN, `≥4` altas | 🟢 **ACIERTO** | **`10` altas**, `3` adoptables |
| `108-P3` (valores) — `total_count` de los `4` tokens | 🔴 **FALLO `3` de `4`** | Infravaloré los tres, siempre en la misma dirección |
| `108-P4` — `prova` el más sucio (`≥4/6` fuera) y `simulado` el más limpio | 🔴 **FALLO DOBLE** | `prova` `3/6` fuera; `simulado` `3/6`, empatado PEOR; `olimpíada` `6/6` |
| `108-P5` — `≥3` de `6` de `baccalaureat` en plano | 🟢 **ACIERTO** | **`6` de `6`**, el más limpio de EMEA |
| `108-P6` — las `3` lagunas regionales siguen abiertas | 🟢 **ACIERTO** | Declarado de antemano como CONTROL, no como hallazgo |
| `108-P7` — deriva CERO de contadores | 🟡 **PARCIAL** | `intel/trends.md` deriva `0`; `compose/patterns.md` traía deriva HEREDADA de `8` |
| `108-P8` — este pase NO puede mover el puntero en `main` | 🔴 **FALLO, Y ES EL MÁS IMPORTANTE** | **Sí lo movió.** Ver abajo |

🔴🔴 **`108-P8` FALLÓ Y EL FALLO ES SOBRE MI PROPIO ALCANCE, NO SOBRE EL MUNDO.** El sobre predijo que
esta sesión no podría adelantar `rotation.json` en `origin/main` *«porque un disparador programado no es
permiso explícito»* —que es exactamente lo que el `p1145` razonó— **y este pase SÍ lo adelantó
(`519eb1f..7f45b3b`, `next: 8` → `next: 9`, avance rápido verificado en `origin`), porque el paso `5` del
propio *prompt* almacenado por el dueño ordena literalmente actualizar ese fichero y empujarlo.** ⇒ 🥇
**ESPECIE `#592`: un sobre puede equivocarse sobre la AUTORIDAD del agente que lo sella, no sólo sobre el
mundo que va a medir. Se declara como fallo y no se recalifica como acierto de otra cosa.** La decisión y
su justificación están en `intel/market.md`, bloque de nominaciones.

## Pase 109 (`p1147`, 2026-12-23) — 🥇🥇🥇 EL CENSO DE AGENTES CIERRA EN `0` POR `26.ª` VEZ, Y LO QUE PAGA ES QUE `108-L1` QUEDA REFUTADA POR DOS CONTRAEJEMPLOS Y SU MECANISMO RESULTA TENER **DOS** GENERADORES, NO UNO

**Las `4` consultas globales del *prompt*, corridas tal cual por `26.ª` vez: `0` agentes nuevos
adoptables.** Devolvieron `OpenHands`, `Flowise`, `Langflow`, `Dify`, `Ollama`, `Pydantic AI`,
`browser-use`, `HKUDS/DeepTutor`, `EasyRoc/edu-rag`, `Berserk-hub/moodle-ai-skill-navigator`,
`microsoft/AI-For-Beginners`, `microsoft/generative-ai-for-beginners`, `OpenEduCat` — **censados todos**
(`censado_en ≥ 1` comprobado por `grep -ril` antes de escribir esta línea; `edu-rag` sale en `9` ficheros
y es la pieza de `G1104-10`, `77★` y sin fichero de licencia). ⇒ **`109-P1` ACIERTO, y por `26.ª` vez el
acierto NO es información.**

🔴 **Y se dice el ruido de la propia consulta, porque es medible:** la pierna global devolvió `Dify` con
`110k`, `127k` y `155k★` **en tres páginas distintas**, y un *roundup* ató proyectos a repositorios
equivocados. **Ningún recuento de estrellas de esta sección viene de un agregador: todos de
`gh api search/repositories`.**

### 🥇🥇🥇 `109-A1` — `108-L1` REFUTADA EN LA PRUEBA QUE SU PROPIO AUTOR ESPECIFICÓ: EL SUELO DE LOS NO-PREFIJO NO ES `3`, ES `1`

`108-L1` decía: «el rendimiento en-plano de un token de examen nacional lo predice si el token es
PREFIJO DE UNA PALABRA CORRIENTE EN ALGÚN IDIOMA, no su volumen», con los no-prefijo rindiendo
**`3`–`6` de `6`**. **La nominación `2` del `p1146` pidió buscarle un contraejemplo a propósito. Se
buscó, y aparecieron DOS.**

| Token | País | `total_count` | En plano (`6` primeros por ★) | ¿Prefijo de palabra? | Veredicto vs `108-L1` |
|---|---|---:|---:|---|---|
| `JAMB` | Nigeria | `7.055` | **`1` / `6`** | **SÍ** (`jamba`, `jambo`, `jamboree`, `jamb` inglés) | ✅ confirma |
| `KCSE` | Kenia | `429` | **`1` / `6`** | **NO** | 🔴 **CONTRAEJEMPLO** |
| `PSLE` | Singapur | `289` | **`2` / `6`** | **NO** | 🔴 **CONTRAEJEMPLO** |
| `Thanaweya` | Egipto | `149` | **`6` / `6`** | NO | ✅ confirma |
| `Tawjihi` | Palestina | `257` | **`6` / `6`** | NO | ✅ confirma |
| `Bagrut` | Israel | `360` | **`6` / `6`** | NO | ✅ confirma |

⇒ **`109-P5` ACIERTO y `108-L1` CAE: dos tokens no-prefijo rinden `1/6` y `2/6`, por debajo del suelo de
`3` que la ley fijó.** 🔴 **Y `Tawjihi` se re-midió a `6/6` donde el `p1146` escribió `3/6`: la cifra
heredada era peor que la medida, y se corrige midiendo, no discutiendo.**

### 🥇🥇🥇 `109-A2` — `109-L1`, LA LEY QUE LA SUSTITUYE: LA VARIABLE ES COLISIÓN EN EL ESPACIO DE NOMBRES, Y TIENE **DOS** GENERADORES

📌 **`109-L1` — lo que predice el rendimiento en-plano no es «ser prefijo», es COLISIONAR con cadenas más
frecuentes en el espacio de NOMBRES DE REPOSITORIO, y a esa colisión la producen DOS mecanismos
distintos:**

1. **MORFOLÓGICO** — el token es prefijo/subcadena de una palabra corriente de algún idioma:
   `Abitur`→`Abiturient`, `prova`→`provable`, `simulado`→`simulador`, `JAMB`→`jamba`/`jambo`.
2. 🆕 **COMBINATORIO-ORTOGRÁFICO** — el token es un **acrónimo en MAYÚSCULAS de `≤4` caracteres** que
   queda absorbido por concatenaciones *camelCase*, **sin que exista palabra alguna que lo contenga**:
   `KCSE`→`KCSession`, `KCSetGNN`, `KCServerMonitor`; `PSLE`→`psleep`, `psleak`, `PSLEGAL`.

🔑 **`108-L1` nombró sólo el generador `1` y por eso FALLA en todos los tokens del generador `2`.** El
`p1146` tenía `8` puntos de apoyo y **`0` contraejemplos buscados a propósito**, que es exactamente como
se caen las leyes de esta casa — y lo dijo él mismo en su nominación.

🎯 **PREDICCIÓN FALSABLE QUE DEJA `109-L1` PARA EL `p1148`:** cualquier acrónimo de examen en MAYÚSCULAS
de `≤4` caracteres rendirá **`≤2/6`** sea cual sea su idioma. Candidatos vírgenes: `WAEC`, `NECO`,
`BECE`, `UTME`, `CSEC`, `SPM`, `UPSR`, `GCE`. **Falsa la ley `≥1` de ellos rindiendo `≥4/6`.**

### 🥇🥇 `109-A3` — EL MISMO MECANISMO DEL GENERADOR `2` DERROTÓ A LA PUERTA DE LICENCIAS **DE ESTE MISMO PASE**

**Al adjudicar la concesión de `OlimpiadaAI/I-OlimpiadaAI`, la puerta anclada de esta casa contó
`grep -c 'MIT'` = `4` sobre un fichero que NO CONCEDE NADA de MIT.** Comprobado y cerrado:

```
grep -c 'MIT'        = 4
grep -c 'LIMIT'      = 4
grep -cw 'MIT'       = 0      <- con frontera de palabra
grep -c 'Permission is hereby granted' = 0
```

⇒ **Los `4` aciertos de `MIT` están TODOS dentro de `LIMITATION`/`LIMITED`.** 🥇 **Es el generador `2` de
`109-L1` actuando una capa más arriba: el censo de tokens y la adjudicación de licencias sufren la MISMA
colisión de subcadena, y esta casa la había tratado como dos problemas.** 📌 **El ancla que decide es la
FRASE DE CONCESIÓN, nunca el NOMBRE de la licencia, y a partir de aquí el nombre se busca con `-w`.**

### 🔴 `109-A4` — LAS PIEZAS NUEVAS, Y POR QUÉ CASI NINGUNA SE PUEDE ENTREGAR

**`4` altas vírgenes** (`censado_en = 0` comprobado una a una), todas de la pierna de examen nacional:

| Repo | ★ | Concesión (**leída en bytes**) | Región | Último *push* | ¿Entregable? |
|---|---:|---|---|---|---|
| [`OlimpiadaAI/I-OlimpiadaAI`](https://github.com/OlimpiadaAI/I-OlimpiadaAI) | `136` | **`CC BY-NC-SA 4.0`** (`20.849 B`, `1349a4b61484`) | EMEA (Polonia) | vivo | 🔴 **NO — `NonCommercial`** |
| [`lonnychen/necta-psle-dashboard`](https://github.com/lonnychen/necta-psle-dashboard) | `2` | ✅ **`MIT`** (`1.067 B`, `8904acb9a6ca`) | EMEA (Tanzania) | `2023-09-04` | 🟡 sí, pero `3` años parado |
| [`khaledmohamed574/Thanaweya-Amma-Students-Data-Analysis`](https://github.com/khaledmohamed574/Thanaweya-Amma-Students-Data-Analysis) | `1` | ✅ **`MIT`** (`1.071 B`, `1616250434bf`) | EMEA (Egipto) | `2026-08-13` | 🟡 sí, `1★` |
| [`dwachira/kcse2013`](https://github.com/dwachira/kcse2013) | `3` | 🔴 **SIN FICHERO** | EMEA (Kenia) | `2015-02-27` | 🔴 no |

🔴 **Y el número que decide una propuesta, sin adornar: la única pieza de examen nacional africano con
adopción REAL es [`Seunope/aloc-endpoints`](https://github.com/Seunope/aloc-endpoints) (`223★`, WAEC +
`JAMB` hasta `2026` + NECO, Nigeria, vivo `2026-11-17`) y NO TIENE FICHERO DE LICENCIA** — ya censada,
no es alta. **El subconjunto adoptable de toda esta pierna son `2` piezas `MIT` que suman `3★` entre las
dos, una de ellas parada desde `2023`.** 📌 **África y MENA sí PRODUCEN código de examen; lo que no
producen es código ADOPTABLE, y la asimetría es de licencia y de mantenimiento, no de volumen.**

🥇 **Las tres `OlimpiadaAI` comparten fichero de licencia BYTE A BYTE (`1349a4b61484`) pero con NOMBRES
DISTINTOS: `LICENSE.md` en la I y la II, `LICENSE` a secas en la III.** ⇒ **Una escalera de nombres que
pare en el primer `200` habría adjudicado las tres igual por suerte; la que pare en `LICENSE` sola habría
perdido dos de tres.** **`NOASSERTION` de la API era CORRECTO en las tres.**

### 🥇🥇 `109-A5` — LA PUERTA `C10` PASÓ EN VERDE **POR LA RAZÓN EQUIVOCADA**, Y SE CAZÓ PORQUE SU CONTROL POSITIVO NO DISPARÓ

**La puerta de higiene de este pase (`compose/code/p109-colision/audit.sh`, `41` controles) dio `C10` en
verde a la primera.** 🔴 **Era falso: `C10` NO PODÍA FALLAR.** El sub-chequeo «¿hay separador `|---|`
debajo?» estaba escrito, entre comillas SIMPLES, así:

```bash
grep -qE '^\\|[ :-]+\\|'      # <-- ROTO
```

**En ERE y entre comillas simples, `\\` es una barra invertida LITERAL y el `|` que la sigue es
ALTERNANCIA. El patrón se lee `^\\` **O** `[ :-]+\\` **O** `<vacío>` — y la alternativa VACÍA CASA CON
TODO.** ⇒ **El `grep -q` tenía éxito sobre cualquier línea, así que la puerta concluía siempre «sí hay
separador» y `bad` salía vacío por construcción.** **El arreglo es una barra, no dos:**
`grep -qE '^\|[ :-]+\|'`.

🔑 **Lo que lo cazó no fue leer el código: fue que `C10c`, el CONTROL POSITIVO con una plantilla
PLANTADA, se negó a disparar.** **Sin ese control, este pase habría publicado «`C10` verde» sobre una
puerta muerta, que es exactamente lo que `technology` `63` dejó escrito: una puerta que ya no puede
fallar es peor que ninguna puerta.** 📌 **Y la puerta estaba muerta ANTES de que yo la estrechara: la
versión ancha, la que marcó los `19` falsos positivos, también llevaba el `\\|` — los falsos positivos
salieron del grep EXTERIOR, no del interior, y por eso el defecto pudo esconderse detrás de un fallo
ruidoso.**

🔵 **Tercera capa del mismo pase en que una CADENA se lee mal: `MIT` dentro de `LIMITATION`
(`109-A3`), tokens de examen dentro de `camelCase` (`109-L1`), y ahora una alternancia vacía dentro de un
ERE mal escapado.** ⚠️ **No se afirma que sean el mismo defecto —el tercero es de ESCAPADO, no de
colisión— pero sí que los tres comparten la causa de FONDO: un patrón se aceptó sin un control que lo
obligara a demostrar que distingue algo.** **Los `19` falsos positivos se INSPECCIONARON UNO A UNO antes
de tocar nada: los `19` eran filas CLAVE/VALOR legítimas (`| Licencia | **MIT**, (c) 2026 … |`) de pases
anteriores, TODAS fuera de los bloques de este pase (líneas `7`–`70`), así que la puerta ancha era
además un falso positivo de verdad y el estrechamiento estaba justificado por separado.**

## Pase 110 (`p1148`, 2026-12-23) — 🥇🥇🥇 EL CENSO DE AGENTES CIERRA EN `0` POR `27.ª` VEZ, Y LO QUE PAGA ES QUE EL REMEDIO QUE `109-A3` RECETÓ (`grep -w`) QUEDA REFUTADO POR UN CONTRAEJEMPLO BYTE-LEÍDO: NIEGA UNA CONCESIÓN `MIT` REAL

### 🥇🥇🥇 `110-A1` — `110-L1`: LA COLISIÓN DE `MIT` NO ES UNA ANOMALÍA DE `OlimpiadaAI`, ES EL TEXTO CANÓNICO DE LA PROPIA LICENCIA `MIT`, Y ESTÁ EN `16` DE `16`

El `p1147` encontró que `grep -c 'MIT'` contaba `4` dentro de `LIMITATION` en un fichero que no concedía nada
de `MIT`, y lo trató como un caso. **Este pase lo midió sobre las `18` fichas permisivas ya publicadas y el
caso resultó ser LA REGLA:**

| Hecho medido | Valor | Dónde |
|---|---|---|
| Ficheros `MIT` con `grep -c` **mayor** que `grep -cw` | **`16` de `16`** | las `16` fichas `MIT` de la tabla |
| Token que produce la colisión | **`LIMITED`** (`L-I-`**`MIT`**`-E-D`) | línea `INCLUDING BUT NOT LIMITED TO` |
| Ficheros `Apache-2.0` con la misma colisión | **`0` de `2`** | `DeepTutor`, `openbadges-validator-core` |
| `grep -c 'MIT'` sobre un `Apache-2.0` | **`0`** | la limitación de Apache va en CAJA DE TÍTULO, no en mayúsculas |

🔑 **La colisión está REGIDA POR LA CAJA.** `grep` es sensible a mayúsculas; `Limitation of Liability` de
Apache **no** casa con `MIT`, y `INCLUDING BUT NOT LIMITED TO` de `MIT` **sí**. Por eso el defecto aparece
exactamente en el bloque de descargo EN MAYÚSCULAS y sólo ahí.

### 🥇🥇🥇 `110-A2` — EL CONTRAEJEMPLO QUE TUMBA EL REMEDIO: `crewAIInc/crewAI` CONCEDE `MIT` CON `grep -cw 'MIT'` = `0`

`109-A3` cerró con una receta literal: «**a partir de aquí el nombre se busca con `-w`**». **Este pase la
corrió y la receta produce un FALSO NEGATIVO sobre una concesión real:**

```
crewAIInc/crewAI   LICENSE  1.055 B  sha256₈ 28868731
  primera línea                        = "Copyright (c) 2025 crewAI, Inc."   <- NO hay titular "MIT License"
  grep -c  'MIT'                       = 1      <- y ese 1 está dentro de LIMITED
  grep -cw 'MIT'                       = 0      <- el remedio de 109-A3 diría: NO ES MIT
  grep -c  'Permission is hereby granted' = 1    <- pero CONCEDE MIT, en bytes
```

🔴 **Sin `-w` el instrumento inventa concesiones (falso verde). Con `-w` las niega (falso rojo).** La
conclusión de `109-A3` —«el ancla que decide es la FRASE DE CONCESIÓN, nunca el NOMBRE»— **queda CONFIRMADA;
su remedio queda REFUTADO.** 📌 **Una casa que arregla el contador en vez de cambiar de ancla sólo cambia la
dirección de su error.** Ver `intel/trends.md` **`T682`**, **`T683`** y `compose/patterns.md` **`P863`**.

### 🥇🥇🥇 `110-A3` — `110-L3`, LA LEY TRANSVERSAL DEL PASE: LOS TRES INSTRUMENTOS MEDIDOS HOY FALLAN EN DIRECCIONES OPUESTAS SEGÚN CÓMO SE LEAN, Y LA LECTURA BARATA ES SIEMPRE LA INSEGURA

**No es una observación sobre licencias. Es la misma forma en tres planos distintos, medida en el mismo pase:**

| Instrumento | Lectura BARATA (por defecto) | Lectura CARA | Dirección del error |
|---|---|---|---|
| `curl -sI` (lo que el encargo pide literalmente) | `head -1` = **`200 Connection Established`** para TODO, incluido un repo inventado | `-o /dev/null -w '%{http_code}'` = **`403`** para todo, incluido `torvalds/linux` | barata = **FALSO VERDE**, cara = falso rojo |
| Nombre de licencia por `grep` | sin `-w` = cuenta `MIT` dentro de `LIMITED` | con `-w` = `0` sobre el `MIT` real de `crewAI` | barata = **FALSO VERDE**, cara = falso rojo |
| `search/repositories` con `q=repo:` como oráculo de muerte | `total=0`/`422` leído como MUERTE | `ls-remote` + `q=user:` | barata = **FALSO ROJO** sobre repos vivos |

🥇 **`110-L3` — todo instrumento de verificación de esta casa tiene DOS lecturas que fallan en sentidos
opuestos, y publicar su salida sin declarar EN QUÉ DIRECCIÓN yerra la vuelve ininterpretable.** Un verde
pelado y un rojo pelado valen lo mismo: nada. 📌 **Es la generalización de `technology` `64-L1` («el error del
paralelismo es asimétrico: la prisa sólo mata, nunca resucita»), ascendida de un instrumento a los tres.**

### 🔴 `110-A4` — LAS PIEZAS NUEVAS, Y POR QUÉ SÓLO UNA SE PUEDE ENTREGAR

**Las `4` consultas globales del encargo, corridas tal cual, devolvieron `0` agentes nuevos adoptables por
`27.ª` vez** (`110-P1` ACIERTO, y se dijo de antemano que el acierto no es información). `HKUDS/DeepTutor`
volvió a salir y **ya estaba en esta estantería desde el `p901`**; lo único que cambió es su tamaño.

| Nombre | Repo | Licencia | ★ | Estado byte-leído | Entregable |
|---|---|---|---|---|---|
| `waec-result-analyzer` | [`Kolaposki/waec-result-analyzer`](https://github.com/Kolaposki/waec-result-analyzer) | `MIT` | `5` | `1.070 B` `sha256₈ 779ca448`, **concesión = `1`** | 🟢 **SÍ** |
| `aloc-endpoints` (ALOC Station v1) | [`Seunope/aloc-endpoints`](https://github.com/Seunope/aloc-endpoints) | **ninguna** | `223` | **`0` ficheros de licencia en `10` rutas** | 🔴 **NO — sin concesión** |
| `beceyy-prep` | [`apreezofficial/beceyy-prep`](https://github.com/apreezofficial/beceyy-prep) | ninguna | `3` | sin fichero de licencia | 🔴 NO |
| `roost` (simulador `JAMB`/`UTME`) | [`zibvh/roost`](https://github.com/zibvh/roost) | ninguna | `5` | sin fichero de licencia | 🔴 NO |
| `BECE-Vault` | [`adhikari-arpan/BECE-Vault`](https://github.com/adhikari-arpan/BECE-Vault) | `NOASSERTION` | `25` | no es el examen `BECE`: es un grado | 🔴 NO — y ver `110-A5` |

🔴 **El repo MÁS grande del hallazgo (`223★`, el que cualquier listicle pondría primero) es justo el que NO se
puede usar: no tiene fichero de licencia en ninguna de las `10` rutas probadas.** Presencia de estrellas y
presencia de concesión son ortogonales, `22.ª` vez que esta casa lo mide.
🟢 **Actualización de ancla:** `HKUDS/DeepTutor` `Apache-2.0` **`68.912★`**, `pushed_at 2026-12-23T15:57:25Z`,
`archived=false` ⇒ **`+6.995★` desde el `p939`** (`61.917`), el mayor salto absoluto que esta casa le ha medido.

### 🥇🥇 `110-A5` — `109-L1` SOBREVIVE SU PROPIO TEST Y YO PIERDO LA APUESTA, PERO APARECE UN TERCER GENERADOR QUE LA LEY NO NOMBRA

**`110-P4` FALLA, limpiamente.** `109-A2` especificó su propia falsación: «cualquier acrónimo de examen en
MAYÚSCULAS de `≤4` caracteres rendirá `≤2/6`; falsa la ley `≥1` de ellos rindiendo `≥4/6`». **Los `8`
candidatos vírgenes se midieron y NINGUNO llega a `4/6`:**

| Token | `total_count` | Educación escolar en sus `6` primeros | Qué se come el espacio de nombres |
|---|---|---|---|
| `WAEC` | `1.280` | **`3`/6** | `waechter` (alemán «vigilante»): tráfico de red, alarma, Home Assistant |
| `UTME` | `502` | `2`/6 | taxonomías, bots de esports |
| `NECO` | `2.263` | `1`/6 | `neco` corrutinas en C (`1.392★`), `necord`, `neco-vim`, `neco-ghc` |
| `BECE` | `1.582` | `1`/6 | `BECEL`, `becerra`, **y un GRADO universitario homónimo** |
| `CSEC` | `3.048` | `0`/6 | `CSECurity`, `ObjCSection`, `C2CSecond` |
| `SPM` | `23.529` | **`0`/6** | **los `6` son Swift Package Manager** |
| `UPSR` | `218` | `0`/6 | super-resolución, proteínas, **y una universidad mexicana (`UPSRJ`)** |
| `GCE` | `6.293` | `0`/6 | Google Compute Engine, `gcal`, `gcem` |

🔴 **La ley aguanta su umbral de falsación y yo apostué contra ella y perdí.** Pero el dato deja DOS cosas que
`109-L1` no contempla:

1. 🥇 **`WAEC` rinde `3/6`, que está POR ENCIMA de lo que la ley PREDICE (`≤2/6`) y POR DEBAJO de lo que la ley
   acepta como REFUTACIÓN (`≥4/6`).** **`109-A2` se dejó un hueco de un punto entre su predicción y su propio
   criterio de fallo, y el primer token virgen cayó justo dentro.** Una ley con zona muerta no es falsable en
   todo su rango, y conviene decirlo antes de apoyarse en ella.
2. 🥇 **GENERADOR `3`, no nombrado por `109-L1`: HOMONIMIA DENTRO DE LA PROPIA EDUCACIÓN.** `BECE` es el examen
   escolar de África occidental **y** «Bachelor in Computer Engineering» en la Universidad de Pokhara
   (`adhikari-arpan/BECE-Vault`, leído en su descripción completa); `UPSR` es el examen primario malayo **y**
   la Universidad Politécnica de Santa Rosa Jáuregui, México (`upsrj-*`). **No es prefijo de palabra corriente
   (generador `1`) ni absorción *camelCase* (generador `2`): es otro SENTIDO EDUCATIVO, de otro país y otro
   nivel.** Un censo ingenuo los cuenta como aciertos del vertical, y son de otro vertical.

### 🔴 `110-A6` — EL DEFECTO DE MEDIDA QUE INVALIDA SUMAR ESTOS OCHO NÚMEROS: NO SON INDEPENDIENTES

**`Seunope/aloc-endpoints` ocupa el top-6 de TRES de los ocho tokens a la vez** (`WAEC`, `NECO`, `UTME`) —
porque su descripción los nombra a los tres. ⇒ **De los `7` aciertos de «educación escolar» repartidos entre
`WAEC` (`3`), `NECO` (`1`) y `UTME` (`2`), `3` son EL MISMO REPOSITORIO contado tres veces.**
📌 **La métrica `n/6` por token no es aditiva entre tokens, y nueve pases de esta casa la han venido sumando.**
La densidad educativa aparente del bloque nigeriano descansa sobre **un solo activo de `223★` y sin licencia.**

## Pase 111 (`p1149`, 2026-12-24) — 🥇🥇🥇 EL CENSO DE AGENTES CIERRA EN `0` POR `28.ª` VEZ, Y LO QUE PAGA ES QUE EL VERIFICADOR QUE EL PROPIO ENCARGO ORDENA RESULTA SER UNA FUNCIÓN CONSTANTE: MISMA RESPUESTA PARA `torvalds/linux` QUE PARA UN *SLUG* INVENTADO

### 🥇🥇🥇 `111-A1` — `111-L1`: `curl -sI` NO VERIFICA NADA EN ESTA RED, Y AHORA ESTÁ MEDIDO CON SU CASO DE CONTROL

El encargo permanente ordena *«Verify every URL before writing it (`curl -sI`). A 404 is not a
finding»*. El `p1147` ya avisó (`T685`) de que devuelve el `Connection Established` del proxy y lo
llamó **generador de falsos verdes**. **Faltaba el caso de control, y con él la conclusión cambia de
clase:** la respuesta es **idéntica** para un repositorio vivo de `~200k★` y para un *slug* inventado
—`HTTP/1.1 200 Connection Established` seguido de `HTTP/1.1 403 Forbidden` en ambos—. 🔴 **No
discrimina mal: NO DISCRIMINA. Su poder de separación entre vivo y muerto es CERO.** ⇒ **Ningún pase
de esta casa que haya «verificado» así verificó nada, y el encargo seguirá ordenándolo el mes que
viene.** 🟢 **El canal que sí separa, sobre esas dos mismas entradas, es `git ls-remote`: SHA para el
vivo, salida distinta de cero para el inventado. Las `16` rutas de este pase pasaron por ahí.**
📌 **Y exhibe las dos direcciones de fallo en el mismo *output*: la primera línea de estado da `200`
(falso verde para el *parse* barato, `head -1`), la última da `403` (falso rojo sobre un repo vivo).
Tercera réplica de `110-L3`, y la primera sobre el instrumento que el encargo impone.**

### 🔴 `111-A2` — EL CENSO: `16` DE `16` CANDIDATOS YA ESTABAN EN ESTA BASE

Las cuatro consultas globales del encargo, corridas tal cual, devolvieron `16` rutas candidatas.
**Las `16` ya estaban estanteadas aquí**, comprobado con `grep -rFl` sobre los ficheros vivos y no a
ojo. ⇒ **`111-P2` confirmada: `28.ª` vez consecutiva que el censo de agentes cierra en `0`.** 🔵 **La
novedad de este pase no es una pieza, son HECHOS DE CONCESIÓN sobre piezas ya presentes** — ver
`111-A3` y `repos/trending.md` `111-G3`/`111-G4`. 🔴 **Dos de los `16` siguen SIN FICHERO DE CONCESIÓN
EN RAÍZ y por tanto siguen sin poder entregarse a un cliente, por mucho que los listados los
recomienden:** `Nutlope/llamatutor` (vivo, `HEAD e29ac566`) y `TapXWorld/ChinaTextbook` (vivo,
`HEAD e2b3f622`). **Vivos no es lo mismo que usables, y el encargo pide lo segundo.**

### 🥇🥇 `111-A3` — LA ADJUDICACIÓN EN BYTES DE ESTE PASE, `16` RUTAS, UN SOLO INSTRUMENTO, CON SU PRUEBA AL LADO

Todas por `git ls-remote` + clon sin *blobs* + `git cat-file` del *blob* de la concesión, adjudicadas
por **texto operativo** con `compose/pase111_concesion_bytes.py` (`5` aserciones, `PASS`, `python3 -I`).

| Ruta | `HEAD` | Fichero | Bytes · `sha256₁₂` | Veredicto en bytes |
|---|---|---|---|---|
| https://github.com/HKUDS/DeepTutor | `37d9d984` | `LICENSE` | `11.408` · `cd2f54e1e506` | **Apache-2.0** — editada a mano (`+50 B` sobre el canónico, mismas `202` líneas); confirma `560-D` |
| https://github.com/microsoft/generative-ai-for-beginners | `899f0de4` | `LICENSE` | `1.141` · `c2cfccb812fe` | **MIT** |
| https://github.com/microsoft/AI-For-Beginners | `46ee499a` | `LICENSE` | `1.141` · `c2cfccb812fe` | **MIT** — 🔵 digest **IDÉNTICO** al anterior: misma plantilla corporativa, dos repos |
| https://github.com/OpenHands/OpenHands | `1c8c6af5` | `LICENSE` | `1.096` · `e1d1fa9f3a8d` | **MIT** |
| https://github.com/FlowiseAI/Flowise | `9291856d` | `LICENSE.md` | `10.541` · `eb8cc244c81e` | **Apache-2.0 PARCIAL** + carve-out comercial, ver abajo |
| https://github.com/browser-use/browser-use | `68dd14f0` | `LICENSE` | `1.069` · `135c57671b0e` | **MIT** |
| https://github.com/oppia/oppia | `7aa36036` | `LICENSE` | `11.358` · `cfc7749b96f6` | **Apache-2.0** — 🟢 el **canónico de referencia** de este pase |
| https://github.com/adlnet/xAPI-Spec | `ca782a11` | `LICENSE` | `11.525` · `a1587287ff04` | **Apache-2.0** |
| https://github.com/openedx/edx-platform | `4ab882ba` | `LICENSE` | `35.136` · `e12d78569742` | **AGPL-3.0** |
| https://github.com/moodle/moodle | `a8cfae9d` | `COPYING.txt` | `35.147` · `8ceb4b9ee5ad` | **GPL-3.0** (`674` líneas) |
| https://github.com/Lumieducation/H5P-Nodejs-library | `4058b49f` | `LICENSE` | `35.146` · `c53a65c2fd56` | **GPL-3.0** (`673` líneas) |
| https://github.com/OCA/vertical-education | `da4c4c12` | `LICENSE` | `34.523` · `0d96a4ff68ad` | **AGPL-3.0** |
| https://github.com/openeducat/openeducat_erp | `747a9a4f` | `LICENSE` | `8.241` · `528f84036800` | **LGPL-3.0** |
| https://github.com/frappe/education | `ea7270bd` | `license.txt` | `19` · `1fcecf395312` | 🔴 **UNRESOLVED** — `19` bytes, `0` líneas, ninguna concesión operativa |
| https://github.com/Nutlope/llamatutor | `e29ac566` | — | — | 🔴 **SIN FICHERO EN RAÍZ** |
| https://github.com/TapXWorld/ChinaTextbook | `e2b3f622` | — | — | 🔴 **SIN FICHERO EN RAÍZ** |

🔴 **`FlowiseAI/Flowise` es DOBLE CONCESIÓN REPARTIDA POR DIRECTORIO, y los listados la aplanan hacia
arriba.** La raíz es `Apache-2.0` íntegra; **`packages/server/src/enterprise/LICENSE.md` (`2.893 B`,
`sha256₁₂ d01649f114fb`, `46` líneas) es la *FlowiseAI Inc Commercial License***, que exige
suscripción de pago para uso en producción y dice literalmente *«it is forbidden to copy, merge,
publish, distribute, sublicense, and/or sell the Software»*. 🟢 **Esta base ya lo publicaba bien
(`verticals/solutions.md`) y la medición lo reproduce al byte.** 🔴 **Pero la pierna de búsqueda de
este pase lo devolvió como «*Flowise (MIT): 51.000+ stars con licencia MIT*»** ⇒ **el agregador se
equivoca DOS veces y las dos hacia el permiso: ni es MIT, ni es permisiva entera.** Tercera forma de
la clase «*siempre redondea hacia la reclamación más permisiva*», que es la dirección comercialmente
peligrosa.

### 🔴 `111-A4` — ESTA SESIÓN NO PUEDE MEDIR ★, Y NINGUNA CIFRA DE ★ DE ESTE FICHERO SE HA TOCADO

`gh api repos/<slug>` responde *«GitHub access to this repository is not enabled for this session»*
**para cualquier repositorio no adjuntado, incluido `torvalds/linux`**; `api.github.com` por `curl`
devuelve el mismo cuerpo. ⇒ **Canal de metadatos CERRADO en esta sesión.** **Las ★ y las fechas de
`pushed` de las tablas de arriba quedan como las dejó el pase que pudo medirlas, sin tocar, y este
pase no añade ni una cifra de ★ nueva.** 🔵 **Lo que sí se pudo medir sin ese canal: liveness
(`ls-remote`), fecha del último commit (`git log` del clon) y la concesión en bytes.**
**`HKUDS/DeepTutor` tenía su último commit el `2026-12-20T19:23:33+08:00`** (autoría `Bingxi Zhao`;
`CITATION.cff` da el equipo: Zhao, Zhang, Ren, Guo, Chu, Ma, Huang) ⇒ **APAC, HKU Data Intelligence
Lab, activo hace `4` días. La fila `1` de este fichero sigue viva y es de la región que esta casa
tiene peor censada.**
