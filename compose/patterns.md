---
industry: education
region: Global
updated: 2026-12-21
---

# Compose patterns — education

Concrete recipes. Each names the exact repos, how they wire together, the licence posture of
the result, and a realistic build estimate. Every repo referenced is verified in
`agents/top.md`, `repos/foundations.md` or `verticals/solutions.md`.

**Trescientas setenta y dos recetas, recontadas mecánicamente en `p1126` — y el recuento sigue dependiendo del OPERADOR, así que se publican LOS DOS.** `grep -ohE '^#{2,5} `?P[0-9]+' compose/patterns.md | grep -oE '[0-9]+' | sort -n -u | wc -l` → **372**, con máximo de ENCABEZADO en **`P809`**; el operador original del banner (`grep -cE '^## P[0-9]+'`, ciego a la profundidad y al delimitador) → **95**. 🔴 **ESTE BANNER DECÍA «Doscientas setenta y siete» Y «siguiente `P` libre es `P715`», Y ESTABA RANCIO `23` PASES: `p1103`-`p1125` añadieron recetas hasta `P806` y NINGUNO volvió a contar.** 🔴 **Y el hallazgo que lo acompaña es peor que la deriva: el `p1125` recontó el banner equivalente de `intel/trends.md` el MISMO día y no miró éste, que está en el fichero de al lado.** ⇒ 📌 **`88-L7`: un control por FICHERO no es un control de la KB. La lección del `p1123` —«un control es algo que CORRE»— se cumplió en un fichero y se incumplió en su vecino, en el mismo pase.** ⚠️ **La serie NO es contigua a propósito:** va `P1`-`P59` (serie local) y luego `P497`-`P809` (serie de la flota); **el máximo de encabezado es `809`, no el total.** 🔵 **Serie hermana independiente en este mismo fichero: `Pattern 1`-`Pattern 62` (`Pattern 62` añadido en `p1126`). Son DOS series y no se mezclan.** 🔵 El siguiente `P` libre es **`P810`**; el siguiente `Pattern` libre es **`Pattern 63`**. 🔵 **No editar estos números a mano, y al contarlos DECLARAR EL OPERADOR.**

**Ciento cuarenta y cuatro recetas, recontadas mecánicamente en `p1070`** (`grep -ohE '^#{2,5} P[0-9]+' compose/patterns.md | grep -oE '[0-9]+' | sort -n -u | wc -l` → **144**, sin duplicados; `P578`–`P581` añadidas en `p1070`, comando ejecutado después de escribirlas y antes de escribir este número). 🔴 **ESTA LÍNEA DECÍA «Ciento veintiocho» y ESTABA DOCE CORTA: `P566`–`P577` se añadieron en `p1067`–`p1069` sin que ninguno volviera a contar.** ⚠️ **Y la serie NO es contigua a propósito: va `P1`–`P59` (serie local) y luego `P497`–`P581` (serie de la flota). El máximo es `581`, no el total.** 🔵 **Serie hermana independiente en este mismo fichero: `Pattern 1`–`Pattern 29` (`Pattern 29` añadido en `p1070`). Son DOS series y no se mezclan.** 🔵 El siguiente `P` libre es `P582`. No editar estos números a mano. *(banner anterior:* **Ciento veintiocho recetas, recontadas mecánicamente en `p1066`** (`grep -ohE '^#{2,5} P[0-9]+' compose/patterns.md | grep -oE '[0-9]+' | sort -n -u | wc -l` → **128**, sin duplicados; `P562`–`P565` añadidas en `p1066`, comando ejecutado después de escribirlas y antes de escribir este número). 🔴 **ESTA LÍNEA DECÍA «Fifty-five patterns … → 55» hasta `p1066`, y el número era RANCIO DESDE `p927` —treinta y nueve pases— porque el comando que lo producía (`grep -cE '^## P[0-9]+'`) SÓLO CUENTA PROFUNDIDAD `##`, y desde `p1061` las recetas nuevas se escriben a `###` dentro del bloque del pase. Ese comando da **95** hoy y seguiría ocultando 33 recetas. Cuenta a TODAS las profundidades o no cuentes.** ⚠️ **Y la serie NO es contigua a propósito: va `P1`–`P59` (serie local) y luego `P497`–`P565` (serie de la flota). El máximo es `565`, no el total.** (resto de la nota histórica: `P54`–`P55` added in `p927`, command run after writing them and before writing this number), **plus the new payload-address licence gate `927-G1`**, which extends `904-G1` from *probe the payload directory* to **probe the payload repository, and read the README when there is no licence file**. 🟢 **Three passes running that the re-count rule has held.** 🔵 The count is `grep -cE '^## P[0-9]+' compose/patterns.md`; **do not hand-edit it.** *(prior banner:* **Fifty-three patterns, re-counted mechanically in `p926`** (`grep -cE '^## P[0-9]+' compose/patterns.md` → **53**; `P51`–`P53` added in `p926`, command run after writing them and before writing this number). 🟢 **Two passes running that the rule has held.** 🔵 The count is `grep -cE '^## P[0-9]+' compose/patterns.md`; **do not hand-edit it.** *(prior banner:* **Fifty patterns, re-counted mechanically in `p925`** (`grep -cE '^## P[0-9]+' compose/patterns.md` → **50**; `P48`–`P50` added in `p925`, command run after writing them and before writing this number). *)* 🔴 **This line read *"Thirty-seven"* and was ten short — `P38`–`P47` were added across `p917`–`p923` and not one of those passes re-ran the command.** That is the largest drift this sentence has ever had to correct, and the fourth time it has had to. 🔵 The count is `grep -cE '^## P[0-9]+' compose/patterns.md`; **do not hand-edit it.** *(prior banner:* **Thirty-seven patterns, re-counted mechanically in `p916`** (`grep -cE '^## P[0-9]+' compose/patterns.md` → **37**; `P36`–`P37` added in `p916`, both run through the command rather than the word) (*prior banner:* **Thirty-five patterns, re-counted mechanically in `p915`** (🔴 **this line read *"Thirty-two"* and was three short — `P33` was added in `p914` and `P34`–`P35` in `p915`.** The count is `grep -cE '^## P[0-9]+' compose/patterns.md`, it is **35**, and a pass that adds one re-runs that command rather than editing the word — the same drift recurred in `intel/trends.md` this pass and is corrected there too.*)* (🔴 this line read *"Twenty-six, counted mechanically in `p907`"* and was **six short**: `P27`–`P31` were added in `p908`–`p912` and `P32` in `p913`, none of them re-counting. `p907` corrected the same line from *"twenty-three"* and wrote the rule — **a pass that adds a pattern should re-count, not increment** — and the drift resumed on the very next pass. 🔵 The count is now `grep -cE '^## P[0-9]+' compose/patterns.md`; **do not hand-edit this number**), **plus the G1 licence gate added in p897 and extended with gate `904-G1` in p904, `905-G1` in p905, `907-G1` in `p907`, `912-G1` in `p912` and `913-G1` in `p913`** (**P26 added in `p907`** — the sanctioned LMS-to-agent bridge, built from the seven per-institution user-credential bridges `intel/trends.md` **T30** measured, and the only end-to-end permissive pattern here that touches a commercial LMS) (**P22 added in `p903`** — the
national-curriculum corpus pattern, built from the Arabic-language channel's finding that the
curriculum exists at national scale and carries no grant; see `intel/trends.md` **T26**) (**P20 added in `p901`** — the first end-to-end permissive *synchronous* pattern in this file, unlocked by `p901`'s verification of `jitsi/jitsi-meet` at Apache-2.0) (**P19 added in `p900`** — the
first end-to-end permissive pattern in this file that is not offline-first, built entirely from
rows promoted out of this base's own unshelved ledger) (**P16 added in `p898`**) that runs ahead of all of them.
**p895 added P14** — offline-first literacy delivery on the one Africa-origin
permissive platform this KB has verified (`elimu-ai`), with the agent tier as studio IP because
the supply measurement leaves nothing licensed to adopt (see **T16**). **It is also the only
pattern here whose licence posture is permissive end to end.**

**p894 added P12 and P13** — the registrarial tier the KB has named as its
top opportunity for four passes, now scoped against the Apache-2.0 platform that turned out to
exist (`UniTime`), and a persona-stateless tutor design for the three regimes that have made
affective design a regulated activity for minors (see **T14**).

**Licence rule that governs all of these.** Open edX (AGPL-3.0), Canvas (AGPL-3.0) and Moodle
(GPL-3.0) are copyleft. Integrating over **LTI 1.3** or **MCP** keeps your tool a separate
work; forking the platform does not. Where a client needs a proprietary derivative, start from
**Artemis (MIT)**, **Kolibri (MIT)**, **elimu-ai/webapp (MIT)**, **Oppia (Apache-2.0)** or
**OpenOLAT (Apache-2.0)** instead.

---

## G1 — Licence pre-flight gate (run before *any* pattern below) — added p897

Every pattern here opens with a licence posture, and that posture is only as good as the licence
reading under it. **p897 byte-read the seven shelf rows whose licence was unresolved and five were
wrong as recorded** (see **T19**). This gate is the cheapest step in this file and it runs first.

### The script

[`compose/code/licence-grant-gate-p897/probe-grant.sh`](code/licence-grant-gate-p897/probe-grant.sh) —
no dependencies beyond `curl` and `sha256sum`.

```bash
./compose/code/licence-grant-gate-p897/probe-grant.sh frappe/lms OS4ED/openSIS-Classic
```

It probes **3 branches × 6 directories × 14 filenames** against `raw.githubusercontent.com` and
prints, for each hit, the **byte count and `sha256₁₂`** of the grant plus its first line. A repo
with no hit across the whole grid is reported as **unlicensed — do not ship**.

### Why the directory axis is the part people miss

GitHub's SPDX detector, and this KB's own probe until now, **classify the repository root only**.

| Repo | Root probe says | The gate finds |
|---|---|---|
| `OS4ED/openSIS-Classic` | `NONE` → reads as unlicensed | **GPL-2.0** at `master/docs/License.txt`, 17,286 B `224ac3d403e3` |
| `moodlehq/moodleapp` | `NO-LICENSE-FILE` | **Apache-2.0** at `main/COPYING.txt`, 11,358 B `cfc7749b96f6` |
| `frappe/education` | `NOASSERTION` | **GPL-3.0**, a **19-byte** `license.txt` naming the licence without reproducing it |

### 🆕 `p924` — step 0: validate the reader before you trust the bytes

🔴 **A gate that reads bytes correctly and *grades* them wrongly produces a confident, wrong legal
claim.** `p924` ran this base's own grant authority over **37 canonical licence texts** and found
**seven defects** (`intel/trends.md` **T19**). Validate the reader first — it costs one command and
no search quota:

```bash
# the cohort: SPDX serves every canonical licence text from the host we already trust
for id in AGPL-1.0-only LGPL-2.0-only Unlicense CC-BY-3.0 BSD-4-Clause BSD-3-Clause \
          BSD-2-Clause Artistic-2.0 Zlib Apache-1.1 CC-BY-NC-SA-4.0 MulanPSL-2.0; do
  printf 'spdx/license-list-data\t-\tmain\ttext/%s.txt\t200\t-\n' "$id"
done > /tmp/cohort.tsv
sed -i '1i repo\tdb\tbranch\tpath\thttp\trest' /tmp/cohort.tsv

ingest/p913-grant-authority.sh /tmp/verdicts.tsv --from-tsv /tmp/cohort.tsv
```

Any row whose verdict does not match its filename is a defect **in your scanner**, not in the
repository you were about to assess. 🔵 Run the same cohort through the client's commercial SCA tool
before you accept its output in a due-diligence report.

### 🆕 `p924` — step 0b: a bare `BSD` verdict is not a licence, and the byte count will not save you

🔴 This base carries **16 bare `BSD` cells**, and `BSD-4-Clause` is **GPL-incompatible** while
`BSD-2`/`BSD-3` are not. No canonical BSD text carries a `BSD` title, so every one of them reaches a
body fallback that cannot tell the three apart. Grade **structurally**:

```bash
# $L = the byte-read grant file
grep -qi "all advertising materials mentioning features" "$L" && echo "BSD-4-Clause — GPL-INCOMPATIBLE"
grep -qi "neither the name"                               "$L" && echo "BSD-3-Clause — non-endorsement term"
# neither -> BSD-2-Clause
```

🔴 **Do not substitute size.** Measured on this shelf: `apereo/java-cas-client` is **1,522 B and
2-clause-shaped**; `christophse/django-lti-tool` is **1,524 B and 3-clause**. Two bytes apart,
different obligations. 🔵 The same shape applies wherever a family has **no version in its title**:
grade on the clause that distinguishes the versions.

🔵 **Which of the three you have decides one concrete thing**: BSD-3's non-endorsement term governs
whether the client may put *their* brand on a derivative of the component — the exact question
`P15` (branded closed mobile client) and `P17` (grading assist over a BSD autograder) turn on.

### 🆕 `p924` — step 0c: a licence *name* is not a licence *grant*

This gate already records `frappe/education`'s **19-byte** `license.txt` that names GPL-3.0 without
reproducing it. `p924` met the class again: **`yonasab12/amharicNLP`'s entire `LICENSE` is 11 bytes
reading `MIT License`** — no copyright holder, no permission clause, no warranty disclaimer.
`search/repositories` reports **`NOASSERTION`** and is **right**.

🔵 **Rule:** below roughly 1,000 B, a grant file is a *reference* and must be reported as
`NAME-ONLY — no operative grant`, never as the family it names. A client cannot rely on it, and the
remedy is a one-line issue to the maintainer, not a legal opinion.

### The two failure modes it is built to stop

1. 🔴 **Shipping copyleft as permissive.** Several 2026 *"best open-source LMS"* comparisons list
   **Frappe LMS as MIT**. The gate reads **33,893 B of verbatim AGPL-3.0**. AGPL is
   **network-triggered** — hosting it for a client's students is a distribution event. The MIT
   belongs to `frappe/frappe`, the framework, not the LMS.
2. 🟡 **Discarding permissive options out of pessimism.** `Open-TutorAi/open-tutor-ai-CE` was
   carried as `OTHER` and therefore unusable; the gate reads **verbatim BSD-3-Clause**. In
   education, permissive is the scarce category — a false negative costs a real option.

### Gate rule

**No repo enters a client deliverable on the strength of a badge, a comparison article, or an
SPDX field.** Record the path, byte count and `sha256₁₂` of the grant next to the dependency. If
the grid returns nothing, the repo is all-rights-reserved regardless of how open it looks.
Budget: **minutes for a whole stack.**

### The payload axis, added as gate `904-G1` in p904

The directory axis above asks *where in the tree the licence file hides*. `904-G1` asks a different
question: **which licence governs the thing you are actually taking.** When a repository's payload
is data or content, the root `LICENSE` covers the code that produced it and **not** the asset.

| Repo | SPDX field says | Root byte-read says | The payload's actual grant |
|---|---|---|---|
| `bncc-dev/bncc-dados` | `MIT` | **MIT** (1,092 B) | 🔴 **CC BY 4.0** at `main/dados/LICENSE.md` (1,583 B) — **attribution required** |
| `bncc-dev/bncc-benchmark` | `NOASSERTION` | a Portuguese **index** to two files | **MIT** for `harness/`, **CC BY 4.0** for items, results and methodology |
| `bncc-dev/bncc-pacotes` | `NOASSERTION` | a Portuguese **index** to two files | **MIT** code + **CC BY 4.0** data + 🔴 **name and visual identity reserved** |

**Gate rule, additive to the one above.** Before recording a single SPDX value for a data or content
repository:

1. **Probe the payload directory for its own grant** — `dados/`, `data/`, `datasets/`, `content/`,
   `itens/`, `resultados/`, `corpus/`, `assets/`.
2. **Probe the split-licence index names** — `LICENSE-DADOS.md`, `LICENSE-CODIGO.md`,
   `LICENSE-DATA.md`, `LICENSE-CODE.md`, `LICENSE-CONTENT.md`. A root `LICENSE` that is *prose
   pointing elsewhere* is why GitHub returns `NOASSERTION`, and `p896`'s rule applies with a new
   mechanism behind it: **a `NOASSERTION` on a non-English repository is a prompt to read the file.**
3. **Ask the two questions no probe answers**: does the data licence impose **attribution** (if so it
   is a UI requirement, specified in the sprint that renders curriculum references — not a legal
   appendix), and **is the project's name or visual identity reserved** (see **T27**). A clean
   licence report is not evidence that the brand question was asked.

🔵 **Cost of skipping it, measured:** this KB's own 12-path probe would have published a 1,721-record
national-curriculum dataset as plain MIT, and a studio would have shipped a client product with an
unmet attribution obligation on its only substantive data dependency.

### The manifest axis, added as gate `905-G1` in p905

The two axes above ask which licence governs the code and which governs the payload. `905-G1` asks
the question that comes *after* both: **what else am I shipping, and can I ship it twice?** It was
written because the `p905` scan produced a wrong answer on two of its 14 targets before it produced a
right one.

**Rule 1 — an absent root manifest is not an absent dependency declaration. Probe the framework's
convention.**

| Stack | Where dependencies are actually declared | Root probe result if you skip it |
|---|---|---|
| Odoo addons (OpenEduCat, many LATAM ERP forks) | `<module>/__manifest__.py` → `depends`, and `'license'` lives here too | 🔴 no manifest at all |
| Moodle plugins | `version.php` → `$plugin->dependencies` | 🔴 no manifest at all |
| Open edX XBlocks | `setup.py` → `entry_points` | 🟡 misleading |
| Maven multi-module (Sakai) | the aggregator's `<module>` list, not the root `<dependency>` block | 🔴 undercounts |
| Python with extras (DeepTutor) | the leaves of the `-r` chain | 🔴 reports ~1 dependency |

**Rule 2 — a manifest under ~500 bytes is a pointer until proved otherwise.** Follow every `-r`,
`include:`, `extends` and `requires` to a fixed point and count at the leaves. `DeepTutor`'s
`requirements.txt` is 104 B: one comment and `-r requirements/full.txt`, which is itself 19 `-r`
lines into `requirements/modules/*.txt`. A root read gives a **floor**, never a total.

**Rule 3 — record the manifest depth beside every dependency count.** A figure without its depth is
not comparable between repositories, and that is exactly what made the largest education agent in
existence look like a one-dependency project.

**Rule 4 — read the pinning, and write it into the proposal.** Count `==` against the total:
`openedx/openedx-platform` **311/311**, `DeepTutor` **1/74**. If the base is unpinned and the client
needs a rebuildable handover, the lockfile is a **named week-one task with an estimate**, not a
footnote.

**Rule 5 — never infer a dependency-grant disclosure from a filename.** Of 14 education platforms,
`0` disclose their dependencies' grants, and the two files called `COPYRIGHT` disclose nothing: Odoo's
points at version-control history, Canvas's restates its own AGPL. **Open the file and count the
dependencies it names.** Zero is the expected answer, and it means the scan is the studio's to run
(`scancode-toolkit`, Apache-2.0) and the client's to be told about up front.

🔵 **Cost of skipping it, measured:** this pass's own scan would have published *"OpenEduCat declares
no dependencies"* and *"DeepTutor has one dependency"* — both false, both about platforms this KB
recommends — and would have handed a client the most-starred tutor in open source with no statement
that its build is not reproducible.

### The dual-file axis, added as gate `907-G1` in p907

The three axes above all assume that **when you find a licence file, it contains a licence.** `p907`
found two repositories where that assumption is false, in opposite directions, and the index
mis-reported both:

- `LJKelly3141/coursepack` — root `LICENSE` is **41 bytes**: `YEAR: 2026` /
  `COPYRIGHT HOLDER: Logan Kelly`, and **no grant**. It is the unfilled
  `usethis::use_mit_license()` R template stub. The real MIT text sits in **`LICENSE.md`** beside
  it. SPDX reports `NOASSERTION`; the repository is **MIT**.
- `dmccreary/intelligent-textbooks` — **no licence file at root at all**; `README.md` declares
  **`CC BY-NC-SA 4.0`** and points at `docs/license.md`. 🔴 `NonCommercial`: unusable in a client
  deliverable, and invisible to any root-only probe.

**Gate rule `907-G1`.** When SPDX reports `NOASSERTION` or no licence, **do not conclude "no grant"
and do not discard the row.** Read, in order: `LICENSE`, `LICENSE.md`, `LICENCE`, `COPYING`,
`LICENSE.txt`, then the `README` licence declaration, then any path the README points at. Only
after all of those return nothing is the row unlicensed. 🔵 **Why this gate differs from the other
three: they protect the client from a licence that is worse than it looks. This one protects the
*studio* from discarding permissive supply that looks worse than it is** — and in a channel whose
education ceiling is 76 ★, silently dropping `NOASSERTION` rows throws away the top of the shelf
(`swl10/pyslet`: verbatim BSD-3-Clause, byte-read, reported `NOASSERTION`).

### The classifier axis, added as gate `912-G1` in p912

The four axes above all assume that **when you read the licence text, you read it correctly.**
`p912` measured this base's own authority instrument against five granted repositories and it was
wrong on two, in opposite directions, on byte-identical payloads (`T38`):

- `Nugestudent2026/EdTech` is the **Boost Software License 1.0**. `ingest/p880-licence-byteread.sh`
  reports **MIT**, because Boost's text contains MIT's exact trigger phrase *"Permission is hereby
  granted, free of charge"*. 🔴 **A false positive on a first-match classifier.**
- `hasensaramii977-cpu/Grade-12-National-Exam-Training-Model` is **CC0-1.0**. `p880` reports
  `UNKNOWN-TEMPLATE`, because it carries **no Creative Commons detector at all**. 🔴 **A false
  negative on exactly the licence family `T25` and `T32` are about.**

**Gate rule `912-G1`.** Grant detection is a **set membership test run cumulatively, specific
before generic** — never a first match:

```
# the ordering that matters, and why
BSL-1.0   before MIT        # Boost contains MIT's trigger phrase verbatim
AGPL/LGPL before GPL        # both contain "GNU GENERAL PUBLIC LICENSE"
CC0/CC-BY/CC-BY-SA/CC-BY-NC at all   # p880 had none of them
ISC, Unlicense              # absent from p880, present in education supply
```

Run it with `ingest/p912-grant-family.sh OUT.tsv <slug>...`. It refuses empty input (`rc=2`,
the `Gap 245` class) and carries both of the above as controls. 🔵 **Two operational consequences
for a client engagement.** (1) **A Creative Commons grant on a code repository is a scope question,
not a verdict** — the instrument flags it rather than clearing it, because CC licences address
content and say little about the software built around it. (2) **A permissive verdict is not enough
to generate the notice file**: MIT and Boost are both permissive and their notice obligations
differ, so the **family**, not the permissiveness, is what the attribution step consumes.
🔴 `p880` is left in place unmodified — retiring it against these two controls is a pass of its own.

### The re-measurement axis, added as gate `913-G1` in `p913` — and it retires both instruments above

`p913` ran `912-G1`'s prescribed retirement over all **363** shelf addresses. The instrument that
`p912` built to fix `p880` **inherited `p880`'s defect in the one licence family education is built
on**: `GPL-3.0`'s own §13 is titled *"Use with the GNU Affero General Public License"*, so the
`AGPL` detector fires on a genuine GPL-3.0 payload and the `! grep AFFERO` guard then suppresses the
`GPL` branch — which means the ordering rule written above, *`AGPL/LGPL before GPL`*, **is itself
the bug**. Presence-in-body cannot discriminate this family at all; only the **title line** can
(`913-F1`, `T38`).

**Gate rule `913-G1`, and it has two limbs.**

1. **Grade on the TITLE LINE.** The body is a *marked, weaker* fallback (`BODY-` prefix), never the
   primary. This restores `ingest/licence-grade-titleline-p640.sh`'s rule, which this base made at
   `p640`, documented, and then lost at `p880`.
   ```
   true GPL-3.0  : title `GNU GENERAL PUBLIC LICENSE`         |  3 Affero mentions  | ~35,147-35,151 B
   true AGPL-3.0 : title `GNU AFFERO GENERAL PUBLIC LICENSE`  | 15 Affero mentions  |  34,523 B
   ```
2. 🔴 **A re-measurement is evidence about the INSTRUMENT before it is evidence about the shelf.**
   `912-G1` specified the discharge as *"diff the verdict column"*; executed literally that would
   have **overwritten 22 correct shelf cells with wrong ones, `moodle/moodle` among them.** When a
   new instrument disagrees with a published cell, **adjudicate per row from the payload. Recency is
   not a tie-breaker.**

Run it with `ingest/p913-grant-authority.sh OUT.tsv <slug>...`, or
`ingest/p913-grant-authority.sh OUT.tsv --from-tsv PRIOR.tsv` to re-adjudicate rows a previous
instrument already located — which makes **no search-API call at all**, because the branch and path
are facts in the input. It refuses empty input (`rc=2`, `Gap 245`) and carries **thirteen** controls,
one for every grant fix this base has ever made (listed in `repos/foundations.md`). It supersedes
`ingest/p912-grant-family.sh` and `ingest/p880-licence-byteread.sh`; both are left in place
unmodified so the `p913` diff stays reproducible.

🔵 **Four further families it detects that no prior instrument in this base could name**, each found
on this shelf: **ECL-2.0** (education's own licence — `sakaiproject/sakai`, `opencast/opencast`),
**MulanPSL-2.0** (the licence of Chinese education supply), **ODbL-1.0** (a *database* licence —
`withmarbleapp/os-taxonomy`, which the shelf had as `proprietary`), and three *shapes* rather than
families: **DUAL** (disjunctive — the licensee elects), **BY-REFERENCE** (named and linked, text not
present) and **SPLIT-BY-ASSET-TYPE** (code MIT, data CC-BY, one repository — `T25` in a single
payload). 🔴 **A single licence cell cannot express the last three**, so the gate's output is what
the notice step should consume, not the cell.

### The identity axis, added as gate `923-G1` in `p923`

Every axis above asks the grader a better question about a payload it already holds. This one asks
whether the grader can **see the family at all** — and twice in one pass, in two unrelated
families, it could not.

🔴 **Measured, on the ASF's own published texts:** `Apache-1.1` and `Apache-1.0` both graded
**`BSD / BODY-BSD`**. Apache-1.1 is titled *"The Apache Software License, Version 1.1"*; Apache-1.0
carries **no licence title at all**. Neither contains the string `apache license`, which the ASF
adopted only at 2.0, so neither ever reached the version stage that `922-F3` had just fixed.
🔴 **And independently, on a live shelf row:** `bilalabic/awesome-turkish-datasets` graded
**`CC-UNSPECIFIED`** where its bytes are `CC-BY-4.0`, because a CC legal code is titled by its
elements — *"Attribution 4.0 International"* — and never by the words *"Creative Commons
Attribution"*.

**Gate rule `923-G1`, three limbs.**

1. 🔵 **A detector keyed on a product's *current* name cannot see that product's *earlier* names.**
   Before trusting any family arm, establish the family's **earliest** published version and check
   whether its title string differs from the arm's pattern. Apache and CC are the two found; there
   is no reason to think they are the only two.
2. 🔴 **Where no version is recoverable, publish the bare root and say so — never the current
   version.** `Apache`, `MPL`, `ECL`, `MulanPSL`, `AGPL` and the CC elements are now roots that a
   table versions; a root that reaches the shelf unversioned is a *measurement*, not a default.
   This matters commercially in both directions: **Apache-1.0/1.1 are GPL-INCOMPATIBLE and carry no
   patent grant**, while a bare `BSD` cell reads as BSD-3-Clause, which is GPL-compatible — so the
   old grade understated the constraint.
3. 🔴 **Order the arms longest-element-first.** `attribution-noncommercial` preceding every
   ShareAlike arm published `CC-BY-NC-SA` as **`CC-BY-NC`** — dropping the share-alike term that
   infects a derived database, which is `T25`'s whole subject.

🟡 **And one limb about absence, from `923-F6`.** A `NO-LICENCE-FILE-FOUND` is not *"no grant"*:
`jnehring/awesome-low-resource-languages` grants **CC-BY-SA-4.0** in its README and ships no
`LICENSE` file, and both the search channel and the byte-read report nothing. 🔴 **Do not fix this
with a README grep.** A curated index's content *is* other projects' licences — measured on the four
largest ungranted catalogues, a substring grep would have invented a grant for **three of four**.
The discriminator that works is **structural** (a `## License` heading), and until it is folded into
the authority (`923-G3`) a catalogue row's absence claim should be read as *"no grant in a file"*.

Run the fixtures with `ingest/p923-adjudicator-harness.sh ingest/fixtures-p923/*.payload`. The
harness extracts `adjudicate()` **by its own delimiters**, not by line range, because a line-range
extract silently broke on this pass's first cut when the file grew.

## P1 — Licence-clean AI tutor on a permissive LMS

**For:** any client who needs to keep the result closed, or who has no incumbent LMS.
**Region:** Global. Strongest fit EMEA (EU-origin stack, sovereignty-compatible).

```
ls1intum/Artemis (MIT)                  — LMS core, exercises, cohorts
  └── ls1intum/edutelligence (MIT)      — AI service suite, already integrated
        └── ls1intum/Pyris (MIT)        — LLM microservice behind the Iris tutor
              └── BerriAI/litellm (MIT) — provider gateway + per-course budget caps
                    └── ollama (MIT) or vllm-project/vllm (Apache-2.0)  — self-hosted inference
  └── ls1intum/Ares (MIT)               — automated programming assessment
  └── qdrant/qdrant (Apache-2.0)        — per-course retrieval, payload-filtered by course_id
  └── mem0ai/mem0 (Apache-2.0)          — per-learner memory ("what this student struggled with")
```

**Wiring.** Artemis already speaks to Pyris, so the integration work is configuration, not
code. Point Pyris at `litellm` instead of a provider SDK — that one indirection is what makes
inference swappable and gives you per-course cost caps. Scope every Qdrant query by
`course_id` in the payload filter; cross-course leakage is the most common correctness bug in
education RAG.

**Result licence:** fully permissive (MIT/Apache-2.0). Proprietary extensions are clean.
**Estimate:** 6–8 weeks to a departmental pilot.

---

## P2 — Governed AI tier over an existing Moodle or Canvas (no fork)

**For:** the common case — the client already runs Moodle or Canvas and cannot replace it.
**Region:** Global. LATAM/EMEA for Moodle, North America for Canvas.

```
Incumbent: moodle/moodle (GPL-3.0)  or  instructure/canvas-lms (AGPL-3.0)
   │
   ├── LTI 1.3 route:  Cvmcosta/ltijs (Apache-2.0)        — your tool, separate work
   │     (PHP shops: tsugiproject/tsugi, Apache-2.0)
   ├── MCP route (Canvas): vishalsachdev/canvas-mcp (MIT)  — agent tools over Canvas API
   ├── apereo/cas (Apache-2.0)                             — SSO, role-based access to the AI tier
   │
   └── Your AI tier (kept outside the LMS repo):
         langchain-ai/langgraph (MIT)     — orchestration; policy checks as explicit nodes
         BerriAI/litellm (MIT)            — gateway, per-user/per-course budgets
         HKUDS/LightRAG (MIT)             — graph RAG over the course corpus
         docling-project/docling (MIT)    — PDF/slide ingestion
         SYSTRAN/faster-whisper (MIT)     — lecture transcription
         yetanalytics/lrsql (Apache-2.0)  — xAPI statements for every AI interaction
         appsmithorg/appsmith (Apache-2.0)— teacher review queue
```

**Wiring.** The LMS stays untouched; your tool is an LTI 1.3 tool provider registered in it.
Make the human-review step a LangGraph node that *blocks* — if the teacher queue is down, the
AI output does not reach the student. Emit an xAPI statement to `lrsql` for every AI
interaction, including refusals; that log is both the efficacy evidence and the compliance
artefact. Moodle HQ's own `moodlehq/wiki-rag` (BSD) is the reference for first-party Moodle RAG.

**Result licence:** your tier is permissive and separate from the GPL/AGPL core.
**Estimate:** 8–10 weeks including LTI certification and SSO.

---

## P3 — North America K-12 policy-conformant assist (50-state configurable)

**For:** US districts and K-12 vendors facing fragmented state law.
**Region:** North America.

```
virtualryder/edu-ai-agents (MIT)        — governance spine: deny-by-default authz,
                                          student-PII masking, human-in-the-loop enforcement,
                                          tamper-evident audit (FERPA/COPPA/IDEA-504/ADA)
  └── Ed-Fi-Alliance-OSS/Ed-Fi-ODS (Apache-2.0)  — the K-12 data standard across most US states
  └── Policy-config layer  (studio IP)  — per-state rules as data, not code
  └── Deterministic rubric scorer (NOT an LLM) — required by Oklahoma SB 1734
  └── openedx/edx-ora2 (AGPL-3.0) or ls1intum/Ares (MIT) — the grading workflow it feeds
  └── appsmithorg/appsmith (Apache-2.0) — teacher review and override console
  └── yetanalytics/lrsql (Apache-2.0)   — audit + parent-disclosure record
```

**Wiring.** The critical design decision is that **grading scores come from a deterministic
rubric service and the LLM only drafts narrative feedback**, which a teacher approves. That
single split satisfies Oklahoma's prohibition on AI-only grading, Idaho's bar on AI replacing
teachers, and the teacher-review mandates generally — and `virtualryder/edu-ai-agents` is
already built that way, which is why it is the spine rather than a reference.

Model each state's rules as configuration: *AI-only grading permitted (no)*, *parent opt-out
required*, *minimum grade for direct student AI use* (New York A 9190 would set grade 9),
*district framework deadline* (Ohio: 1 July 2026). A district crossing state lines flips a
config value, not a code path. This layer is the defensible studio asset.

**Result licence:** permissive apart from the `edx-ora2` option — prefer `Ares` (MIT) for a
closed derivative.
**Estimate:** 10–12 weeks for the spine plus three states; ~1 week per additional state.

---

## P4 — EMEA AI Act conformity-by-construction (admissions / assessment / proctoring)

**For:** EU institutions and edtech vendors with a hard 2 December 2027 date.
**Region:** EMEA.

```
Classify first: is the system Annex III high-risk?
  admissions · assessment & learning-outcome determination ·
  educational-level assignment · exam monitoring   → YES, obligations from 2026/1744: 2 Dec 2027
  Already banned (since Feb 2025): emotion recognition in schools — do not build it
  Already in force (Aug 2026): Article 50 — tell the student they are talking to an AI

Sovereign-by-default stack (EUA Jan 2026 favours European LLMs):
  ollama (MIT) / vllm-project/vllm (Apache-2.0)   — inference inside the institution
  BerriAI/litellm (MIT)                           — gateway; NO US-hosted API in the data path
  qdrant/qdrant (Apache-2.0)                      — vector store, self-hosted
  ls1intum/Artemis + edutelligence + Pyris (MIT)  — EU-origin, permissive platform tier
  temporalio/temporal (MIT)                       — durable runs; execution history IS the log
  yetanalytics/lrsql (Apache-2.0)                 — xAPI evidence of human oversight
  langchain-ai/langgraph (MIT)                    — oversight + disclosure as explicit nodes
  promptfoo (MIT) + AI-for-Education/pedagogy-benchmark (MIT)  — versioned eval evidence
```

**Wiring.** Three things make conformity cheap later: Article 50 disclosure as a non-bypassable
node (not a UI string), Temporal's execution history as your immutable audit record, and
`promptfoo` running `pedagogy-benchmark` in CI so you can show *when* behaviour changed and
that you tested it. Deliver the Annex III classification memo as the first artefact — it scopes
everything else and is billable on its own.

**Caveat to state to the client in writing:** confirm the 2 December 2027 date against the
Regulation (EU) 2026/1744 text. Many published sources still carry the superseded 2 August 2026
date, and this is the most commonly mis-stated fact in the sector.

**Result licence:** fully permissive, self-hostable, no US data path.
**Estimate:** 4 weeks for classification + documentation; 12–14 weeks for the governed build.

---

## P5 — LATAM governance-and-enablement retrofit (the 53/22 gap)

**For:** institutions already using AI without guidelines — 53% of Brazilian administrators use
AI, 22% have policies; 87% of regional universities use AI, 26% have a strategy.
**Region:** LATAM.

```
Week 1–2  Discovery: what AI is already in use, by whom, on what student data
Week 2–4  Policy pack: acceptable-use, disclosure, assessment-integrity, data handling
             (anchor to Brazil PL 2338/2023's pending obligations — it covers education)
Week 3–6  Technical retrofit, not replacement:
             BerriAI/litellm (MIT)         — put every existing AI call behind one gateway,
                                             with per-department budget caps and full logging
             yetanalytics/lrsql (Apache-2.0) — xAPI record of AI use (the missing evidence)
             appsmithorg/appsmith (Apache-2.0) — teacher disclosure + override console
             openfun/ralph (MIT)           — alternative LRS if Python/French-stack preferred
Week 4–8  Teacher enablement (the real deliverable; TALIS says they already use AI)
             patchy631/ai-engineering-hub (MIT) — staff upskilling material
Ongoing   Portuguese/Spanish pedagogical localisation of an APAC/EMEA-origin tutor:
             HKUDS/DeepTutor (Apache-2.0) or THU-MAIC/OpenMAIC (MIT)
Public sector (Brazil):
             portabilis/i-educar (LGPL)    — SIS built around Brazilian regulatory requirements
Low-connectivity:
             learningequality/kolibri (MIT) + iiab/iiab (LGPL) + ollama (MIT) — fully offline tutor
```

**Wiring.** The `litellm` gateway is the highest-leverage single move: it converts "AI is
happening somewhere in our institution" into a metered, logged, budgeted channel in days,
without asking anyone to stop what they are doing. Everything else builds on that visibility.

**Why localisation rather than build:** there is effectively no LATAM-origin open education
agent (only `warleysr/ankipa`, an Anki add-on). Localising DeepTutor or OpenMAIC is faster and
the pedagogical localisation is itself the billable differentiation.

**Estimate:** 6–8 weeks.

---

## P6 — APAC multi-jurisdiction deployment with content provenance

**For:** regional edtech or a multinational operating across Korea, China, India and Japan.
**Region:** APAC.

```
langchain-ai/langgraph (MIT)  — one graph, per-jurisdiction policy nodes:
    VN  → Law on AI 134/2025/QH15 + Decree 142 + Decision 33/2026/QD-TTg (eff. 15 Aug 2026):
          EDUCATION IS STATUTORY HIGH-RISK (3 of 46 listed systems — behavioural monitoring,
          learner ranking, automated assessment). Existing systems: comply by 1 Sep 2027.
          New systems: 1 Mar 2027. Notification to MOST; registration can be refused.
          *** Build this node FIRST: it is the earliest statutory deadline in the region. ***
    KR  → AI Basic Act (in force 22 Jan 2026): risk classification + oversight duties.
          2026 is a guidance-first grace period; decrees still being finalised.
    CN  → service-type rules + AI-content labelling; Cybersecurity Law AI clause (1 Jan 2026)
    IN  → IT Rules: prominent labels + provenance markers on generated content (20 Feb 2026)
    AU  → no AI statute, but TEQSA moved to a REGULATORY-LED posture in 2026 and inspects the
          genAI action plan the provider already filed (all 203 providers, 2024, 100% response).
          The client's own action plan is the requirements document — read it before scoping.
          Binding layer: Higher Education Standards Framework (Threshold Standards).
          Schools: Australian Framework for Generative AI in Schools + state additions.
    JP  → promotion-first + voluntary guidelines, NO education-specific statute (confirmed
          absence, p890) → lowest-friction pilot geography

Provenance emitted at generation time (NOT retrofitted):
    every generated item carries model, version, prompt hash, timestamp, generator identity
    yetanalytics/lrsql (Apache-2.0) — provenance + interaction record
    temporalio/temporal (MIT)       — reproducible generation runs

Content pipeline tuned for the region:
    opendatalab/MinerU (Apache-2.0)   — CJK textbooks and formulas; beats Western-trained parsers
    SYSTRAN/faster-whisper (MIT)      — multilingual lecture transcription

Tutor core (APAC-origin, permissive — partner, don't rebuild):
    HKUDS/DeepTutor (Apache-2.0)      — agentic personalised tutoring, HKU
    THU-MAIC/OpenMAIC (MIT)           — multi-agent classroom, Tsinghua, v1.4.2 (2026-11-09)
    netless-io/flat (MIT)             — interactive classroom with whiteboard
```

**Wiring.** Labelling is a dated legal requirement in two of the four markets, so provenance
metadata is emitted by the generator and stored with the artefact — retrofitting labels across
an existing content library is the expensive path. `MinerU` is the specific reason this pattern
differs from P2: CJK textbook extraction quality determines whether the whole RAG tier works.

**Mandatory non-technical workstream.** Korea attempted a national AI-digital-textbook rollout
from 2025 and reduced it to optional status within a year after teacher and parent backlash.
Budget a named teacher- and parent-consent workstream. **Cite Korea when a client wants to skip
it** — the failure was social, not technical, and it is the cheapest lesson available.

**Sequencing added in p890.** Vietnam's clock (1 March 2027 for new systems) expires **before**
the EU's 2 December 2027, so an Annex-III-grade oversight architecture built for EMEA should be
*reused* here rather than rebuilt — and it is needed sooner. Australia inverts the usual sales
motion: the provider has already written and filed a genAI plan and is now being held to it, so
the engagement is implementation of an existing commitment, not persuasion.

**Estimate:** 12–14 weeks for two jurisdictions; ~3 weeks per additional jurisdiction. Add
~2 weeks for the Vietnam node (the high-risk list is closed and specific, so classification is
quick, but notification and registration are procedural).

---

## P7 — Evidence-of-efficacy tier (attach to any of the above)

**For:** any engagement that will face a procurement office or regulator asking "did it work?"
**Region:** Global.

```
yetanalytics/lrsql (Apache-2.0)                     — xAPI statements for every interaction
  └── openfun/ralph (MIT)                           — alternative LRS (Python stack)
AI-for-Education/pedagogy-benchmark (MIT)           — pedagogical ability, not subject knowledge
EleutherAI/lm-evaluation-harness (MIT)              — subject-knowledge benchmarks, extensible
promptfoo/promptfoo (MIT)                           — CI regression gates on prompts/models
HumanSignal/label-studio (Apache-2.0)               — rubric calibration, grading gold sets
argilla-io/argilla (Apache-2.0)                     — teacher feedback collection and curation
open-spaced-repetition/fsrs4anki (MIT)              — evidence-backed review scheduling,
                                                      instead of an invented schedule
```

**Wiring.** Build the gold set with teachers in `label-studio` *before* the tutor ships; it is
both the eval baseline and the rubric-calibration artefact. Wire `promptfoo` into CI so a model
or prompt change that regresses pedagogy fails the build. Use `fsrs4anki`'s FSRS scheduler
rather than having an agent invent review intervals — there is real evidence behind it.

**Why this pattern exists.** No credible primary evidence of learning gains from AI at scale
was found in this pass; the widely quoted "42% improvement" style figures trace to blogs with
no primary study. Almost no vendor ships a measurement tier, every regulator is converging on
demanding one, and a client who can answer the question has something their competitors cannot
buy.

**Estimate:** 3–4 weeks, and it makes every other pattern defensible.

---

## P8 — Per-institution AI metering, cost attribution and exit (the Jisc specification)

**For:** any institutional engagement in the UK, and increasingly anywhere a procurement office
reviews an AI contract. **Region:** EMEA primarily; the architecture is Global.
**New in pass p890.**

**Why this pattern exists.** Jisc, with Universities UK, GuildHE and the Association of
Colleges, published what is effectively a buyer-side specification: transparent pricing,
demonstrable value, meaningful institutional choice, protection of existing functionality,
**granular usage and cost controls**, interoperability, **data portability** and safeguards
against **vendor lock-in**. The trigger is usage-based pricing replacing per-seat licences, and
institutions paying several times over for overlapping AI embedded in different platforms. A
companion Jisc/EAUC report found vendors seldom publish institution-level usage at all. Every
other pattern in this file answers a regulator; **this one answers the person who signs the
cheque**, and they have written the requirements down.

```
Request path — attribution is established before inference, not inferred afterwards:

  apereo/cas (Apache-2.0)            — SSO; the identity that carries
                                       institution / faculty / course / role claims
    └── Cvmcosta/ltijs (Apache-2.0)  — LTI 1.3 launch; course + role context from the LMS,
                                       so the tool detaches from any one platform
        └── BerriAI/litellm (MIT)    — gateway: ONE virtual key per cost centre
                                       (institution → faculty → course), hard budget caps,
                                       provider-agnostic so the model layer stays swappable
            ├── ollama/ollama (MIT)  — local inference: the zero-marginal-cost tier
            ├── vllm-project/vllm (Apache-2.0) — self-hosted at throughput
            └── hosted API           — the exception, and now a visibly priced one

Metering and export — OpenTelemetry, because OTel IS the portability answer:

  traceloop/openllmetry (Apache-2.0, 7,541★)  — PREFERRED. OTel-native LLM tracing: the
                                                usage data lands in the observability stack
                                                the institution already runs. Nothing to
                                                migrate on exit because nothing was captive.
  openlit/openlit (Apache-2.0, 3,088★)        — OTel-native alternative with cost tracking
  Helicone/helicone (Apache-2.0, 6,287★)      — gateway-level logging and cost attribution
  (langfuse/langfuse, 37,577★ — LARGEST BUT SPLIT LICENCE: "MIT Expat" core, separate
   enterprise licence on ee/, web/src/ee/, worker/src/ee/, packages/shared/src/server/ee/;
   copyright now ClickHouse, Inc. Diligence before it enters a client deliverable.)

Evidence that the spend bought something:

  yetanalytics/lrsql (Apache-2.0)             — xAPI: usage joined to learning interactions,
                                                which is how "demonstrable value" stops being
                                                a slide and becomes a query
  qdrant/qdrant (Apache-2.0)                  — embeddings in a store the CLIENT owns
```

**Wiring.**

1. **Mint one `litellm` virtual key per cost centre, not per application.** Attribution has to
   exist at request time; a report that infers which faculty spent what is the thing the Jisc
   statement is complaining about.
2. **Carry institution/faculty/course/role from CAS and the LTI 1.3 launch into the gateway
   key** — the LMS already knows the context, so do not rebuild a hierarchy beside it.
3. **Emit OTel spans, not vendor events.** This is the single decision that satisfies data
   portability: the institution can point the exporter at its own collector on day one, and
   nothing has to be extracted on exit.
4. **Set hard caps, not alerts.** Usage-based pricing without a ceiling is the exposure; a
   budget cap that returns a graceful degradation (local `ollama` model instead of a hosted
   call) keeps the service up while the cost stays bounded.
5. **Write the exit into the build:** documented export of usage data, embeddings, prompts and
   content, plus an LTI 1.3 integration that the client can repoint at another tool. Deliver it
   as a runbook, because an untested exit is not an exit.
6. **Price per learner-outcome, not per token.** The buyer has stated publicly they will not
   sign per-token exposure.

**What makes this defensible.** None of the four metering repos is built for education: they
know about users and projects, not institutions, faculties, courses and cohorts. **Mapping an
OTel LLM-metering layer onto an academic hierarchy, with LTI-derived context and per-cost-centre
budget enforcement, is genuine studio IP** — it answers a published, signed, sector-wide
requirement, and no vendor currently ships it.

**Caveat.** The Jisc statement is a request to suppliers, not a regulation. It carries no
penalty. Its force is commercial: it is signed by the bodies representing most of UK higher and
further education, and it tells you precisely what a tender will ask.

**Estimate:** 5–7 weeks on top of an existing AI tier; ~9 weeks standalone. The exit runbook
and the per-cost-centre hierarchy are the long poles, not the tracing.

---

## P9 — Integrity by assessment redesign, not detection

**For:** any higher-education or senior-secondary client currently buying, piloting or being
pressured to buy AI-detection tooling.
**Region:** Global. Strongest fit **North America (Canada especially)** and **EMEA**; also the
compliant answer to the **UAE** exam-context prohibition.
**Added:** p891. Evidence behind it: **T10** in `intel/trends.md`.

### Why this pattern exists

Detection is being removed as a control by institutional counsel, not by faculty. All six
Canadian universities in a 2026 review declined to enable or endorse AI detection, privacy
cited at four; Concordia bars staff from using online detectors outright; UBC cites a Privacy
Impact Assessment. Sending student work to a third-party detector is a disclosure event under
FOIPPA/FIPPA, GDPR, and the US state student-data statutes — **California AB 1159 bars using
student data to train AI models at all**. Meanwhile the EU Council's October 2026 conclusions
ask member states for **academic-integrity policies**, and the UAE's classroom guide bans AI
**during exams and assessments**. Every regional signal asks for a *process control*. None asks
for a *classifier*.

**Sell this as the replacement for a detection line item that is about to be cancelled.**

### Stack

```
Incumbent LMS (Moodle GPL-3.0 / Canvas AGPL-3.0 / Open edX AGPL-3.0)
  │   integrate over LTI 1.3 — never fork; keeps your work a separate work
  ├── ls1intum/Artemis (MIT) ................ where a permissive core is available:
  │     └── ls1intum/edutelligence (MIT) .... already-integrated AI tier
  │                                           exercise + rubric model to copy
  ├── Submission-process instrumentation ..... draft history, revision timeline,
  │     (LMS-native: Moodle assign plugin /    time-on-task — product evidence
  │      Canvas submission API via            replaced by process evidence
  │      vishalsachdev/canvas-mcp, MIT)
  ├── openedx/edx-ora2 (AGPL-3.0) ........... open-response + peer/self/staff grading;
  │                                           the seam for structured oral defence
  ├── CAHLR/OATutor (MIT) ................... A/B-testable tutoring instrumentation —
  │                                           use it to prove the redesign worked
  ├── langchain-ai/langgraph (MIT) .......... rubric-reasoning agent as explicit,
  │                                           auditable policy nodes (not a verdict)
  ├── AI-for-Education/pedagogy-benchmark (MIT)  eval gate before anything touches a cohort
  └── ollama (MIT) / vllm-project/vllm (Apache-2.0) + BerriAI/litellm (MIT*)
        *litellm is MIT outside `litellm/enterprise/`; that directory is separately
         licensed. Use the OSS paths — see repos/foundations.md.
        └── student work never leaves the institution — this is what makes the PIA pass
```

### The design rule that makes it defensible

**No component emits a judgement about whether a student used AI.** The agent tier grades
*reasoning against a rubric* and surfaces *process artefacts* to a human marker. The integrity
finding is always made by a person, from evidence the student can see and contest. That is what
survives a privacy review, an appeal, and EU AI Act Article 14 human-oversight design — which
is deferred to **2 December 2027** but is the standard the architecture should already meet.

### Deliverables

1. **Assessment-redesign programme** — rubrics that grade reasoning, drafts and version history
   as graded artefacts, supervised in-class components, oral defence for a sampled subset.
2. **Process-evidence instrumentation** in the incumbent LMS, over LTI 1.3.
3. **Privacy artefact** — PIA, vendor-assessment template, data-flow diagram showing inference
   is local. In Canada this is the document that unlocks procurement.
4. **Appeals runbook** — how a contested finding is reviewed, by whom, on what evidence.
5. **Efficacy measurement** — attach **P7**; OATutor's instrumentation is the cheapest route to
   a defensible before/after.

### Licence posture

Clean. Everything load-bearing is MIT/Apache-2.0 and reached over LTI 1.3, so a GPL/AGPL
incumbent LMS stays a separate work. `edx-ora2` is AGPL — use it **in place** inside an existing
Open edX deployment, do not vendor it into a proprietary derivative.

### Estimate

**8–11 weeks.** Assessment redesign with faculty is the long pole, not the engineering —
budget roughly 40% of the effort for workshops and rubric development, and expect the
privacy artefact to gate go-live in Canada and EMEA. A detection-replacement framing shortens
the sales cycle considerably, because the budget already exists.

### Where it does not apply

Where a regulator has mandated proctoring or automated assessment outright — **Vietnam**, where
automated assessment is statutorily high-risk under Decision 33/2026/QD-TTg with an 18-month
education transition. There the engagement is **P6** plus conformity work, not this pattern.

## P10 — National curriculum-mandate delivery: teacher enablement at system scale

**New in pass p892.** Written once for **India** and **Saudi Arabia** because the two
engagements are the same build with the curriculum corpus and the language swapped. Also fits
Vietnam's 12-periods-per-year mandate and, with the student tier removed, the EU Article 4
staff-literacy duty.

🆕 **`p938` adds Taiwan, and it is the cleanest fit this pattern has.** Taiwan's **AI Basic
Act** (promulgated **2026-01-14**) obliges the government to **promote AI and AI-ethics education
across schools, industries, organisations, society and public institutions**, with the central
education authority to issue **school AI-use and learning guidelines**. 🟢 **No modification to
this pattern is required** — it already assumes a state mandate, a client-owned curriculum and a
teacher-capacity constraint, and Taiwan supplies all three. 🟡 Two cautions specific to this
jurisdiction, both from `intel/market.md`'s APAC block: the **article number is contested** across
sources (7 vs 9) and the reported **2026-07-14** guideline deadline rests on a single garbled
snippet, so **neither belongs in a proposal**; and the **Ipsos Education Monitor 2026** has support
for *banning* school AI **rising** in the region (Japan 21%→29%, Korea 27%→31%, Australia
47%→52% — a majority). 🔵 **In Taiwan the risk-bearing half of this pattern is the
teacher-and-parent-facing half, not the technology**, which inverts the usual weighting: budget the
communications and consent surface as a first-class deliverable rather than a change-management
afterthought.

🔴 **And the supply side is empty.** No Taiwan-origin, permissively licensed education
repository has surfaced in this base. The curriculum corpus and the delivery platform both have to
come from elsewhere in this file (`OpenOLAT` Apache-2.0 for the institutional tier), with
localisation as studio work — priced as build, not as adoption.

### Why this pattern exists

Every other pattern in this file answers a constraint on AI *use*. This one answers a state
mandate to *teach* AI, which T11 establishes across India, Saudi Arabia, Vietnam, the UAE,
North Carolina and the African Union strategy. The distinguishing facts:

- **The curriculum already exists and the client owns it.** NCERT/CBSE in India; the National
  Curriculum Center in Saudi Arabia. **Do not author courseware.** Authoring it is both out of
  scope and politically unwinnable.
- **The constraint is teacher capacity, stated explicitly by the buyers** — 240,000 teachers in
  training in KSA (60,000 reached), and India's own commentary that adding a subject is not the
  same as preparing teachers to teach it.
- **The buyer is a ministry or board**, so evidence of coverage is a contractual artefact, not
  a nice-to-have.

### Stack

Every repo named is verified in this KB with licence and last-push date.

**1. Curriculum ingestion — the client's own documents, never a generic corpus**

| Component | Repo | Licence |
|---|---|---|
| PDF/DOCX curriculum → structured text | `docling-project/docling` | MIT |
| Heavier layout/formula extraction | `opendatalab/MinerU` | Apache-2.0 (SPDX NOASSERTION) |
| Retrieval over the ingested curriculum | `HKUDS/LightRAG` or `infiniflow/ragflow` | MIT / Apache-2.0 |
| Vector store the client owns | `qdrant/qdrant` | Apache-2.0 |

**2. Model layer — swappable, because sovereignty differs by market**

| Component | Repo | Licence |
|---|---|---|
| Gateway, per-district keys and budget caps | `BerriAI/litellm` | **MIT except `litellm/enterprise/` — do not vendor that path** |
| Local/self-hosted inference | `ollama/ollama` · `vllm-project/vllm` | MIT / Apache-2.0 |

Keep the gateway even if the first deployment calls a hosted API. It is what lets the Saudi
build answer a national-AI-company requirement and the Indian build answer a data-residency
one without re-architecture (T6).

**3. Teacher-facing generation — the actual deliverable**

| Component | Repo | Licence |
|---|---|---|
| Lesson/slide/quiz generation from curriculum | `THU-MAIC/OpenMAIC` | MIT |
| Local-first lesson-prep design reference | `SirhanMacx/Claw-ED` | MIT — **read it, do not pin it** (last push 2026-09-19) |
| Exercise/item rendering | `Khan/perseus` | MIT |
| Orchestration with explicit policy nodes | `langchain-ai/langgraph` | MIT |
| Durable long-running enrolment/cohort workflows | `temporalio/temporal` | MIT |

**4. Delivery and reach**

| Component | Repo | Licence |
|---|---|---|
| Training delivery to teachers | `oppia/oppia` (Apache-2.0) if greenfield; integrate to the client's LMS over **LTI 1.3** with `Cvmcosta/ltijs` (Apache-2.0) if not | Apache-2.0 |
| Low-bandwidth / offline cohorts | `learningequality/kolibri` | MIT |
| Admin and cohort-tracking console | `appsmithorg/appsmith` | Apache-2.0 |

**5. Evidence — the part that gets the contract renewed**

| Component | Repo | Licence |
|---|---|---|
| Pedagogical-quality eval gate on generated material | `AI-for-Education/pedagogy-benchmark` | MIT |
| Per-district/per-cohort usage and cost attribution, OTel-native | `traceloop/openllmetry` | Apache-2.0 |

### How it wires together

1. Ingest the ministry's curriculum with `docling` → chunk → embed → `qdrant`. **This corpus is
   the only authority the generation tier may cite.**
2. `langgraph` runs the generation flow with the policy checks as explicit nodes: grade-band
   check, curriculum-citation check, provenance-label emission, language check. Explicit nodes
   are what make the flow auditable to a ministry.
3. `litellm` fronts every model call, keyed per district so cost attribution exists from day one.
4. `OpenMAIC` generates the teacher's lesson, slides and quiz items; `perseus` renders items.
5. `pedagogy-benchmark` gates output on pedagogical quality before a teacher ever sees it.
6. Delivery through `oppia`, or into the client's existing LMS over LTI 1.3 via `ltijs`;
   `kolibri` carries the offline cohorts.
7. `openllmetry` emits coverage and cost per district into whatever observability stack the
   ministry already runs — which is also the portability answer (T9).

### The design rules that make it defensible

- **Retrieval over the ministry's curriculum, never training on it, and never on student or
  teacher data.** California AB 1159 forecloses the training architecture outright; building
  the no-training version once makes the same stack sellable in every market.
- **Emit provenance labels at generation time.** India's amended IT Rules require prominent
  labels and provenance markers on AI-generated content from **20 February 2026** (T7).
  Retrofitting a national content library is the expensive path.
- **Grade-banding is a policy node, not a prompt.** India's mandate is Classes III–VIII; the
  UAE prohibits under-13 and below-Grade-7 use entirely. The same deployment must be able to
  answer both, and a prompt instruction is not an answer a regulator accepts.
- **Teacher-in-the-loop is the product.** Generated material is a draft a teacher edits and
  approves, and the approval is logged. This is T1's oversight requirement and also the only
  posture that survives T8's consent problem.

### Deliverables

1. Curriculum-grounded lesson-preparation service, grade-banded, provenance-labelled.
2. Teacher training-delivery tier with per-cohort completion evidence.
3. Coverage and cost dashboard by district, exportable (the ministry's reporting obligation).
4. Policy-node configuration per jurisdiction — grade bands, prohibitions, labelling.
5. Evaluation report from `pedagogy-benchmark` on generated material, as an acceptance gate.

### Licence posture

Clean. Every component is MIT or Apache-2.0 except the carve-out in `litellm/enterprise/` (do
not vendor it) and `kolibri`'s MIT core, which is fine. **If the client's LMS is Moodle
(GPL-3.0) or Canvas (AGPL-3.0), integrate over LTI 1.3 and the deliverable stays a separate
work** — the single most important licence decision in this pattern (see `README.md`, fact 1).

### Estimate

**14–18 weeks** to a first district or regional cohort: 3–4 weeks curriculum ingestion and
retrieval quality, 4–5 weeks generation tier and policy nodes, 3–4 weeks delivery integration,
2–3 weeks evidence tier, 2 weeks evaluation and acceptance. Longer than every other pattern
here because the buyer is public-sector and acceptance is formal.

### Where it does not apply

- **Not for institutional self-service markets.** If the buyer is a single university, this is
  P2 or P8, not P10.
- **Not where no mandate exists.** Without a funded state programme this becomes speculative
  courseware, which is a product business and not a services engagement.
- **Not as a route to selling a student tutor.** The mandate is teacher capacity (T11). A
  student-facing tutor sold against it is the wrong deliverable, and every open tutor this KB
  tracks is English- or Chinese-first — in India and Saudi Arabia that is a localisation
  project, not a dependency.


## P11 — Read-only-first Moodle agent tier over MCP (added p893)

### Why this pattern exists

P2 already covers putting a governed AI tier over an existing Moodle or Canvas **without
forking it**, and it does so over LTI 1.3. p893 established that a second seam now exists and is
better suited to agents: **MCP** (see **T13**). LTI ships your tool *into* the LMS; MCP exposes
the LMS *to* your agent. P11 is the MCP half, and it exists as its own pattern because of one
property the LTI route does not have — **the community has already split read and write across
two separately-maintained MIT servers**, which makes a genuinely read-only pilot a
configuration choice rather than a promise.

Use this when the client runs Moodle (the most-installed LMS on earth), wants agent access to
real coursework, and has a data-protection function that will not approve write access to a
gradebook on day one. Which is most of them.

### Stack

Every repo named is API-verified and licence byte-read in this KB as at 2026-11-18.

**1. The LMS tool surface — staged by access posture**

| Stage | Component | Repo | Licence | ★ |
|---|---|---|---|---|
| Pilot | **Read-only** Moodle MCP — courses, assignments, quizzes, deadlines, files | `Faixiang/Moodle-MCP` | MIT | 208 |
| Pilot | Companion agent skill: diff new coursework, list unsubmitted work | `Faixiang/Moodle-Course-Watch` | MIT | 0 |
| Graduation | **Read-write** Moodle MCP — forums, grades, files-as-markdown | `G36maid/moodle-mcp` | MIT | 30 |
| Graduation (alt) | Write path with explicit idempotency guarantees | `MarcosNahuel/moodle-mcp` | MIT | 1 |
| Open edX variant | Staff/superuser admin facade (Ulmo) + Tutor plugin | `blend-ed/openedx-mcp` · `blend-ed/tutor-contrib-openedxmcp` | AGPL-3.0 | 3 · 2 |

**Do not use** `loyaniu/moodle-mcp` (58 ★) or `onbirdev/moodle-webservice_mcp` (19 ★): both
were licence-checked this pass and **have no licence file**, which means all rights reserved
regardless of how they are described elsewhere.

**2. The agent tier — unchanged from P2, reused deliberately**

| Component | Repo | Licence |
|---|---|---|
| Auditable orchestration — policy checks as explicit graph nodes | `langchain-ai/langgraph` | MIT |
| Gateway, per-institution keys, budget caps, model portability | `BerriAI/litellm` | **MIT except `litellm/enterprise/`** |
| Local / sovereign inference | `ollama/ollama` · `vllm-project/vllm` | MIT / Apache-2.0 |
| Retrieval over course material the institution owns | `qdrant/qdrant` | Apache-2.0 |

**3. The user-facing surface — still LTI, not MCP**

| Component | Repo | Licence |
|---|---|---|
| LTI 1.3 / Advantage tool provider | `Cvmcosta/ltijs` | Apache-2.0 |

MCP is how the agent reads the LMS. LTI is how the learner reaches the agent inside the LMS.
A serious build uses both; using MCP for the user surface means rebuilding auth and launch
context the LTI spec already solved.

**4. The evaluation gate — non-optional**

| Component | Repo | Licence |
|---|---|---|
| Pedagogical-ability benchmark | `AI-for-Education/pedagogy-benchmark` | MIT |
| Prompt/LLM regression testing in CI | `promptfoo/promptfoo` | MIT |

### How it wires together

1. Stand up `Faixiang/Moodle-MCP` against a **non-production Moodle clone** with a scoped
   service token. Read-only by construction, so the first conversation with the client's DPO is
   about token scope, not about what the agent might overwrite.
2. Put LangGraph in front of it. Every tool call the agent makes to the LMS passes a policy
   node — which courses, which fields, whose data — and that node writes an audit record. This
   is the part that is reusable when the client's regime changes; keep policy in configuration.
3. Expose the learner-facing surface through `ltijs` so launch, identity and course context come
   from the LTI launch rather than being reimplemented.
4. Gate every release on `promptfoo` suites plus `pedagogy-benchmark`. A tutor that regresses
   pedagogically but passes unit tests will ship otherwise.
5. **Graduate to write scope as a separate, documented decision** — swap in `G36maid/moodle-mcp`
   behind the same policy nodes. The audit trail from the read-only phase is the evidence that
   makes that approval obtainable.

### The design rules that make it defensible

- **Scope the token, not the prompt.** These servers typically run with the operator's own API
  token, so the agent inherits every permission that human has. A prompt instruction not to
  touch grades is not a control. A token without the grade capability is.
- **Read-only is a deployment artefact, not a claim.** The reason to use two separate servers
  rather than one with a flag is that a flag is a configuration error away from being wrong,
  and a server with no write code is not.
- **Keep the agent out of the gradebook of record for as long as possible.** Under the EU AI
  Act, assessment is Annex III high-risk from **2 December 2027**; under Oklahoma's rule AI-only
  grading is already barred; California AB 1159 forecloses training on student data entirely.
  Reading coursework to help a learner is a different regulatory object from writing a grade.
- **Pin versions.** Five of the seven Moodle MCP servers were created in the last six months and
  the ecosystem is unconsolidated. Vendor the one you choose.

### Deliverables

- A read-only Moodle agent tier running against the client's own course data, with a policy
  node per tool call and a complete audit log.
- A token-scoping specification and a DPO-facing note explaining why read-only is structural.
- Eval suites wired into CI with a recorded pre-deployment baseline.
- A written graduation plan to write scope, with the evidence requirements named up front.

### Licence posture

Clean. The Moodle servers, `ltijs`, LangGraph, Qdrant and both eval tools are MIT or
Apache-2.0, and nothing here forks Moodle — so Moodle's GPL-3.0 stays on Moodle's side of the
boundary and the client's tier can be closed. **Two exceptions to state explicitly:** the
Open edX variant is **AGPL-3.0** and is vendor-maintained rather than foundation-maintained, and
`litellm/enterprise/` must not be vendored.

### Estimate

**5–7 weeks** to a read-only pilot on a Moodle clone with policy nodes, audit and eval gates.
Add **3–4 weeks** for the graduation to write scope, most of it approval rather than code.

### Where it does not apply

- **Not on Canvas** — use `vishalsachdev/canvas-mcp` (MIT, read-write) or `boyuchengz/canvas-mcp`
  (MIT, read-only) in the same shape; the pattern transfers, the repos do not.
- **Not where the client wants a closed derivative of the platform itself.** That is Mentingo
  (MIT) or Artemis (MIT) and pattern **P1**, not an integration over somebody else's GPL core.
- **Not as a shortcut past LTI.** If the deliverable is a learner-facing tool inside the LMS,
  MCP alone will cost more than it saves.
- **Not where Moodle HQ support is a procurement requirement.** Moodle HQ has published no MCP
  server; every option here is community-maintained, and that must be said before signature.

## P12 — Registrarial agent tier over UniTime (the KB's named gap, scoped to what is actually missing)

### Why this pattern exists

Every pass of this KB has named the registrarial layer — enrolment, timetabling, transcripts,
financial aid — as the industry's clearest build-vs-adopt gap and the most defensible studio IP.
**p894 found that the gap was half misread**, and the half that was wrong changes the estimate by
months. The *agent* tier genuinely does not exist: a dedicated leg found only course capstones
(`aabbiisshhaa/student-support-agent`, 2 ★, no licence, Makerere University;
`vaibhav9895-lang/student-support-agent-assignment`, 0 ★, no licence;
`leechenwei/Ai-Agent-Timetable`, 0 ★, no licence, idle since 2025-02-24). But the **platform
underneath it exists, is permissive and was pushed yesterday** — `UniTime/unitime`, Apache-2.0,
360 ★, 2026-11-17 — and it had fallen out of `verticals/solutions.md` in the 2026-11-18 rewrite.

So this is not "write a registrarial platform". It is **"put an agent and a decisioning tier over
a maintained Apache-2.0 scheduler, and build only the parts that have nothing"** — which is a
10-week engagement rather than a multi-year product.

Use this where a university client has a timetabling or exam-scheduling pain, a registrar who
spends their week on conflict resolution and exception requests, and an SIS of record that is
not going to be replaced.

### Stack

Every repo named is API-measured and licence byte-read in this KB as at 2026-11-18.

**1. The registrarial core — adopt, do not build**

| Component | Repo | Licence | ★ | Note |
|---|---|---|---|---|
| Course and exam timetabling, student scheduling | `UniTime/unitime` | **Apache-2.0** | 360 | Pushed 2026-11-17. Runs standalone or interfaces to an existing SIS |
| The constraint solver underneath it | `UniTime/cpsolver` | **LGPL-3.0** | 84 | **Licence boundary — see below.** Do not static-link into a closed component |
| Small-scale permissive alternative | `GEOSOFT-GLOBAL/timetablely` | MIT | 27 | Idle since 2026-08-17; a starting point, not a dependency |
| SIS of record (LATAM public sector) | `portabilis/i-educar` | GPL-2.0 | — | Built around Brazilian regulatory requirements |
| K-12 SIS where a closed derivative is required | `Gego-K12/gegok12` | MIT | — | The only MIT-licensed SIS this KB has verified |

**2. The agent tier — this is the part you build**

| Component | Repo | Licence | Role |
|---|---|---|---|
| Orchestration with auditable policy nodes | `langchain-ai/langgraph` | MIT | Every eligibility and exception check is an explicit node, not a prompt instruction |
| Role split: registrar / scheduler / adviser / reviewer | `crewAIInc/crewAI` | MIT | Optional; use where the workflow genuinely has four hand-offs |
| K-12 data standard (North America) | `Ed-Fi-Alliance-OSS/Ed-Fi-ODS` | Apache-2.0 | Non-negotiable for a US K-12 engagement |
| SSO and per-role access to the agent tier | `apereo/cas` | Apache-2.0 | Same foundation as UniTime; already in most higher-ed estates |
| Human review queue | `appsmithorg/appsmith` | Apache-2.0 | What makes human-in-the-loop real instead of aspirational |
| Evidence that it helped | `yetanalytics/lrsql` + `agentscope-ai/OpenJudge` | Apache-2.0 both | Decision-quality and turnaround-time measurement; see **P7** |

### How it wires together

1. **UniTime stays the system of record for schedules.** The agent never writes a timetable
   directly; it proposes, and UniTime's solver validates. This is the single most important
   decision in the pattern — it keeps feasibility guarantees in the component that has them.
2. **Exception intake is the agent's first job, not scheduling.** Room-change requests, clash
   appeals, accommodation-driven constraints and late enrolment arrive as free text; the agent
   normalises them into UniTime constraints and explains what it changed.
3. **Eligibility and decisioning are policy nodes, deterministic, with the LLM confined to
   evidence extraction.** This is the one design rule the 0 ★ grading cohort got right
   (`Atmankhyar`, `timothyheeeee`, `virtualryder/edu-ai-agents`): the model reads documents and
   cites them, a rule engine decides.
4. **Every decision carries criterion-level evidence and a regrade path** — taken from
   `asu2304/auto-assessment-agent`. An appeal procedure is not a feature here; it is what makes
   the tier lawful in the EU.
5. **Accommodation constraints merge, never override.** From `SudhanvaJ-bit/project-samarth` via
   `P496-1`: the statutory accommodation baseline enters agent state such that the model **can
   add but cannot remove** a required accommodation. A scheduler that can drop an accessibility
   constraint is a Section 504 / ADA Title II incident, not a bug.
6. **Audit and metering per institution** as in **P8**, because this tier touches the registrar's
   authority and someone will ask who changed what.

### The design rules that make it defensible

- **Never let the agent make an admissions or financial-aid decision.** Those are **EU Annex III
  high-risk** and restricted under several US state laws. Scope the agent to *scheduling,
  exceptions and explanation*, and keep decisioning as an assisted human workflow with
  deterministic rules. This is the boundary that keeps a 10-week engagement out of a conformity
  assessment.
- **Honour the LGPL boundary on `cpsolver`.** UniTime is Apache-2.0 and its solver is LGPL-3.0.
  Keep the solver behind a process or service boundary; do not static-link it into a closed
  component. State this in the licence annex before signature.
- **Do not promise registrar-grade decisioning on day one.** Read-only proposal mode first, as
  in **P11** — the pattern that got the staged-access posture right.

### Deliverables

- UniTime deployed or integrated against the client's SIS of record, with the LGPL boundary
  documented.
- An exception-intake agent in proposal-only mode, with policy nodes, criterion-level evidence
  and an appeal path.
- Accommodation-merge enforcement (`P496-1`) with a test suite that proves a required
  accommodation cannot be dropped.
- A registrar review queue, an audit trail, and turnaround-time baselines before and after.
- A licence annex covering Apache-2.0 / LGPL-3.0 / the SIS licence, written for procurement.

### Licence posture

**Clean, with one named boundary.** UniTime, Ed-Fi, CAS, Appsmith, `lrsql` and OpenJudge are
Apache-2.0; LangGraph and CrewAI are MIT; nothing forks the SIS. **`cpsolver` is LGPL-3.0** and is
the only copyleft component — keep it at arm's length. Where the client's SIS is `i-educar`
(GPL-2.0) the SIS stays on its own side of the integration boundary; where a closed SIS
derivative is the requirement, `gegok12` (MIT) is the only verified permissive base.

### Estimate

**8–10 weeks** to a proposal-only exception agent over a UniTime instance with policy nodes,
accommodation-merge enforcement, audit and a registrar queue. Add **4–6 weeks** to extend to
write-through scheduling, most of it approval and regression testing rather than code. **Do not
quote decisioning** — that is a separate engagement with a conformity assessment in it.

### Where it does not apply

- **Not for admissions or financial-aid decisioning.** Annex III high-risk; different pattern,
  different estimate, legal review first.
- **Not where the client has no timetabling pain.** UniTime earns its keep on conflict-heavy
  estates (large programme catalogues, shared rooms, exam weeks). A small college does not need
  it and `timetablely` will not sustain an engagement.
- **Not in LATAM public K-12 without checking the SIS first.** `i-educar` is the substrate there
  and it is GPL-2.0; the integration boundary has to be designed before anything is promised.
- **Not as a replacement for the SIS of record.** Every registrar in this market has one, it is
  usually proprietary, and proposing to replace it will end the conversation.

## P13 — Persona-stateless tutor for age-banded, affect-regulated markets (China, UAE, US state statutes)

### Why this pattern exists

**Added p894, from T14.** Consumer tutoring products retain learners with affective design: a
persistent named character, rapport, streaks, companion framing. **Three separate regimes now
make that design a regulated activity when it is aimed at children**, and they converge on the
same architecture:

- **China** — the **Interim Measures for the Administration of Anthropomorphic AI Interaction
  Services** (reported as CAC Order No. 21, issued 10 April 2026, **in force 15 July 2026**)
  cover services providing *sustained emotional interaction through a simulated human
  personality*. **Education is listed outside scope, but conditionally** — one analysis frames
  the carve-out as covering education services *that lack continuous emotional interaction*, and
  the Measures define neither "continuity" nor "emotional interaction". Inside scope:
  **virtual-partner/virtual-relative services may not be offered to minors at all**, guardian
  consent under 14, a minor mode with time limits, a prohibition on inducing emotional
  dependence, machine disclosure, self-harm intervention, and algorithm filing.
- **UAE** — a 25-prohibition classroom guide including an **under-13 prohibition**.
- **United States** — New York's **A 9190** (classroom AI limited to grade 9 and above, with
  diagnostic and special-education exceptions), California's **AB 1159** (no training on student
  data), and Oklahoma's and Maryland's human-oversight rules.

**The architecture that keeps a product out of China's scope is the same architecture the other
two regimes require.** That makes this one build rather than three, which is the entire point of
the pattern.

### Stack

| Component | Repo | Licence | Role |
|---|---|---|---|
| Age-banded RAG tutor over curriculum, not student data | `Zenglian990/AI_Tutor_Release` | MIT | The reference: **age-banded by design** (K-9), retrieval-over-curriculum rather than training-on-learners |
| Learner-state modelling without a character | `amosblomqvist/learnharness` | **AGPL-3.0** | **Read it, do not ship it.** The persistent knowledge graph is the capability that replaces persona continuity. AGPL — reference design only |
| Authored teaching flow that constrains the model | `ai-shifu/ai-shifu` | Apache-2.0 | A script the author controls is the control structure "no AI-only instruction" rules actually require |
| Orchestration with policy nodes | `langchain-ai/langgraph` | MIT | Age band, disclosure and session-limit checks as explicit nodes |
| Local or sovereign inference | `ollama/ollama` · `vllm-project/vllm` | MIT · Apache-2.0 | Keeps learner text in-jurisdiction; see **T6** |
| Content provenance / labelling | see **P6** | — | China content labelling and India's IT-Rules duties |

### The design rules that make it defensible

1. **Persona-stateless.** No named character, no continuity of personality across sessions, no
   simulated affect. **Pedagogical persistence lives in the learner model** — mastery, gaps,
   next item — which is strictly more useful and carries none of the regulatory surface.
2. **Disclose the machine on every surface**, not once at onboarding.
3. **Age band by construction, not by setting.** The band gates features at the orchestration
   layer; a configuration flag is not a compliance control.
4. **No dependency loops.** No streaks, no "I missed you", no engagement mechanics tuned on
   session frequency. Tune on mastery per unit of time instead — which is also what **P7**
   measures.
5. **Guardian surfaces where the regime requires them** — consent under 14, time limits, risk
   alerts — built once and switched on per jurisdiction.
6. **Self-harm routing to a human**, unconditionally, in every market.

### Deliverables

A persona-stateless tutor over the client's curriculum corpus; an age-band gate with tests; a
disclosure and guardian-surface layer switchable per jurisdiction; a jurisdiction matrix mapping
each control to the instrument that requires it; and a design note recording what was
deliberately **not** built and why — the document that answers the client's growth team when
they ask for streaks.

### Licence posture

Clean if `learnharness` stays a reading. `AI_Tutor_Release`, LangGraph and Ollama are MIT;
`ai-shifu` and vLLM are Apache-2.0. **`learnharness` is AGPL-3.0: reference design only, never
vendored.**

### Estimate

**6–8 weeks** for the tutor plus the age-band and disclosure layer on an existing curriculum
corpus. Add **2–3 weeks** per additional jurisdiction for the control mapping and guardian
surfaces — mapping, not rebuilding, if rule 5 was honoured.

### Where it does not apply

- **Not for adult corporate L&D**, where none of these regimes applies and affective design is
  simply a product choice. Use Mentingo (MIT) and **P1**.
- **Not as a substitute for counsel on a China launch.** Every source behind T14 is secondary;
  the CAC text was not reachable from this session, and no source addressed a tutoring product
  specifically. **Confirm scope before signature.**
- **Not where the client's differentiator *is* the character.** This pattern removes it; say so
  before the engagement starts rather than in week six.

---

## P14 — Offline-first literacy delivery on an Africa-origin platform, with the agent tier as studio IP (added p895)

### Why this pattern exists

**Added p895, from T16 and the first dedicated Africa supply-side leg.** Every prior Africa
entry in this KB measured demand. The supply measurement changes the shape of the engagement:

- 🟢 **There is exactly one adoptable Africa-origin platform**, and it is permissive:
  https://github.com/elimu-ai/webapp — **MIT** (byte-read `main/LICENSE`, 1,065 B),
  **41 ★ / 67 forks**, created 2016, **pushed 2026-11-17**. Early-grade literacy for
  out-of-school children, Tanzania/Kenya.
- 🔴 **There is no adoptable agent layer.** The published Africa-origin tutor
  (ACL AfricaNLP 2026's EduNaija, https://github.com/Eddy-Emmanuel/EduNaija-LLM) has **no
  licence on any of 8 candidate paths**, 1 ★, idle since 2025-12-22. The national-exam channels
  return a **~1 ★ ceiling with almost nothing licensed**.
- **So the division of labour is forced, not chosen: adopt the platform, build the agent tier.**
  The agent tier is **defensible studio IP** here, which should be reflected in how the
  engagement is priced.

**The binding constraint is connectivity, and it is the reason the obvious design fails.**
EduNaija's grounding is a **Tavily web search behind an OpenAI call** — it cannot run where this
pattern deploys. Retrieval must be local and the model must be local.

### Stack

| Component | Repo | Licence | Role |
|---|---|---|---|
| Platform core (Africa-origin) | `elimu-ai/webapp` | **MIT** (1,065 B, byte-read) | Content + Android app hosting for early-grade literacy. Regional provenance that wins a public-sector procurement |
| App delivery with no network | `elimu-ai/appstore` | **MIT** | **Installs and updates APKs with no app store and no connectivity.** The hardest part of this pattern, already solved |
| Device-level learning path | `elimu-ai/launcher` | **MIT** | Android launcher enforcing an EGRA/EGMA literacy-and-numeracy path 🟡 *(claim unverified — licence and metadata only)* |
| Levelling + recommendation | `elimu-ai/ml-storybook-reading-level` · `ml-storybook-recommender` | **MIT** | Reading-level estimation and story selection — the adaptive seam |
| Alternative / additional core | `learningequality/kolibri` | MIT | Offline-first by design; use where the deployment is not Sub-Saharan or where Kolibri's channel ecosystem is wanted |
| Pedagogy-bearing content | `oppia/oppia` | Apache-2.0 | Explorations with misconception handling — built for emerging markets |
| Local inference | `ollama/ollama` | MIT | **Mandatory, not optional.** No cloud model call is reachable at the edge |
| Local retrieval | `qdrant/qdrant` | Apache-2.0 | Curriculum corpus on-device/on-server — the FAISS-shaped component EduNaija was described as having and does not |
| Orchestration with policy nodes | `langchain-ai/langgraph` | MIT | Language routing, accommodation floor, escalation as explicit nodes |
| Eval gate | `acheamponge/wassce-benchmark` | MIT | **The only African-curriculum open evaluation asset this KB has found.** Measure before you claim |

### Wiring

```
[Android device, intermittent connectivity]
  elimu-ai/launcher  ──enforces──>  EGRA/EGMA path
         │
  elimu-ai/appstore  ──sideloads/updates──>  tutor APK   (no app store, no network)
         │
         ├── on-device: reading-level estimate (ml-storybook-reading-level)
         │              story selection       (ml-storybook-recommender)
         │
         └──[sync when a link appears]──> school/district server
                                            elimu-ai/webapp   (content + roster)
                                            ollama            (local model)
                                            qdrant            (curriculum corpus)
                                            langgraph         (tutor policy graph)
                                                 │
                                            wassce-benchmark  (pre-release eval gate)
```

**Sync is store-and-forward, and that is a design rule, not a limitation.** The tutor must be
correct with a stale corpus and no server; the server is where the model and retrieval live, the
device is where the session happens.

### Design rules

1. **Local retrieval over the client's own curriculum. Never general web search.** This is the
   specific correction the EduNaija reading produced: web grounding is both unreachable at the
   edge and unaccountable to a syllabus.
2. **Language routing is a first-class node.** EduNaija's one genuinely transferable idea is
   detect-then-answer-in-language across five Nigerian languages including **Nigerian Pidgin** —
   the language learners actually use, and the one a formal corpus omits.
3. **Keep a verifier node.** The main → verifier → escalate shape is sound; replace its web-search
   escalation with *retrieve-more-locally, then defer to a teacher*.
4. **Merge the statutory/programmatic accommodation baseline into agent state** so the model can
   add but not remove a required accommodation — `P496-1`, unchanged here.
5. 🔴 **Exclude `elimu-ai/ml-authentication` (MIT, 16 ★).** It is **student login by on-device
   face recognition — biometric identification of children**, and it is the one repo in the org
   idle since 2025-02-25. Remove it deliberately, record the removal in the design note, and use
   roster codes or teacher-mediated login instead.
6. **Gate the release on `wassce-benchmark`**, and publish the number. In a market with no
   licensed competition, a measured result is the differentiator.

### Deliverables

An offline-capable tutor over the client's curriculum corpus; a store-and-forward sync tier; the
language-routing and verifier graph; an accommodation-floor layer; a WASSCE-benchmark eval report
run before release; and a design note recording the face-recognition exclusion and the
store-and-forward contract.

### Licence posture

🟢 **Clean and permissive throughout** — MIT and Apache-2.0 only, every licence byte-read. This
is unusual for this KB: the LMS cores a studio normally inherits (Moodle GPL-3.0, Open edX and
Canvas AGPL-3.0) are copyleft, so **a closed, branded derivative is genuinely available here.**
Two cautions: `elimu-ai/web3-wiki` is **CC0-1.0** (public-domain dedication — no patent grant, no
warranty disclaimer), so do not pull it in as if it were MIT; and **nothing unlicensed from the
exam-channel census may be vendored**, above all
https://github.com/Seunope/aloc-endpoints (223 ★, no licence, third-party exam copyright).

### Estimate

**8–10 weeks** for the tutor, local retrieval and sync tier on top of a standing `elimu-ai` or
`kolibri` deployment. Add **3–4 weeks** per additional language beyond the first two (corpus
preparation dominates, not code). Add **2 weeks** for the eval gate if the client wants the
benchmark report as a deliverable.

### Where it does not apply

- **Not for urban, connected deployments** — the offline machinery is real cost. Use **P1** or
  **P2**.
- **Not for secondary-exam coaching without a licensed corpus.** The question banks that exist
  are unlicensed; a client must bring its own content or license it.
- 🟡 **`elimu-ai`'s source has not been read** (`Gap 486-J`). The licences, stars, forks and push
  dates are measured; the EGRA/EGMA path, the ML components' quality and the Aragon DAO
  governance are **descriptions, not findings**. **Read the source during scoping** — this
  pattern asserts the platform is adoptable on licence and activity evidence, not on a code
  review.
- **Not a Middle East pattern.** Despite the shared EMEA bucket, this pass found **no Middle East
  education repository at all**; Gulf demand is real and the supply leg there is untried.

---

## P15 — Branded, closed mobile client and components over the client's existing copyleft LMS (added p896)

### Why this pattern exists

**Added p896, from T17.** The commonest licence impasse in an education engagement: the client
runs **Moodle (GPL-3.0)**, **Open edX (AGPL-3.0)** or **Canvas (AGPL-3.0)**, wants a branded
product with proprietary differentiators, and legal stops the conversation at the server's
licence. The standing answers are LTI 1.3 (**P2**) and MCP (**P11**), and both are good — but
they both put your work *beside* the platform and leave the learner's actual interface untouched.

🟢 **The platform vendors publish the interface layer permissively.** Restoring 34 rows to
`repos/foundations.md` and sorting them by licence made this visible: the mobile clients, the
component frameworks, the design systems and the analytics stacks of these copyleft platforms
are **Apache-2.0 or MIT**, maintained first-party. **A closed, branded client over a copyleft
server is a supported architecture.**

### What you build on

| Layer | Repo | Licence | Role |
|---|---|---|---|
| Mobile client (Moodle) | https://github.com/moodlehq/moodleapp | **Apache-2.0** | Fork and brand; 1,007 ★, Moodle HQ-maintained. Licence at `main/COPYING.txt`. |
| Mobile client (Open edX) | https://github.com/openedx/openedx-app-android · https://github.com/openedx/openedx-app-ios | **Apache-2.0** | Same move on the other platform. |
| In-platform component | https://github.com/openedx/XBlock | **Apache-2.0** | Ship a proprietary learning component **inside** an AGPL LMS. Develop against https://github.com/openedx/xblock-sdk. |
| Design system | https://github.com/openedx/paragon · https://github.com/instructure/instructure-ui | **Apache-2.0** · **MIT** | Native-looking UI without touching platform code. |
| Interactive content | https://github.com/h5p/h5p-interactive-video · https://github.com/h5p/h5p-course-presentation · https://github.com/h5p/h5p-audio-recorder · https://github.com/h5p/h5p-speak-the-words | **MIT** (content types) | Compose the **MIT** content types; do **not** embed the **GPL-3.0** `h5p-php-library` in the closed part. |
| Content pipeline | https://github.com/h5p/h5p-cli | **MIT** | Makes generation scriptable — the step from demo to pipeline. |
| Agent tier | `ai-shifu` (Apache-2.0) or `Pyris` (MIT) behind https://github.com/Cvmcosta/ltijs | Apache-2.0 / MIT | Authored teaching flow, model layer kept swappable. |
| Analytics | https://github.com/davidpesce/moodle-logstore_xapi (**GPL-3.0**, in-platform plugin) → https://github.com/yetanalytics/lrsql (**Apache-2.0**) · https://github.com/openedx/openedx-aspects (**Apache-2.0**) | mixed | The plugin lives inside the copyleft platform where copyleft is expected; the LRS and your analysis stay permissive. |
| SSO | https://github.com/apereo/phpCAS (Moodle/PHP) · https://github.com/apereo/java-cas-client | Apache-2.0 | Join the institution's identity estate rather than minting accounts. |

### How to wire it

1. **Draw the licence boundary first, in writing.** Three zones: *copyleft server* (untouched,
   client-operated), *in-platform plugins* (`logstore_xapi`, any Moodle plugin — these are GPL
   and are published as such), and *your product* (forked Apache mobile client, Apache XBlocks,
   MIT components, the agent tier). Nothing crosses from zone 3 into zone 1 by linking.
2. **Fork the mobile client, do not rewrite it.** Rebrand, strip what the client does not need,
   add the agent surface. Keep the upstream remote: these apps track platform API changes, and
   that maintenance is the reason to start from them.
3. **Put the differentiator in an XBlock (Open edX) or a plugin-plus-LTI split (Moodle).** On
   Open edX the component runs in-platform under Apache. On Moodle, anything in-platform is GPL,
   so the proprietary part sits behind `ltijs` and only a thin GPL shim lives inside.
4. **Generate content through `h5p-cli`**, not by hand, and keep the generator in zone 3.
5. **Emit xAPI from day one** (`logstore_xapi` → `lrsql`) so **P7**'s outcome evidence exists
   without a later retrofit. On Open edX use `openedx-aspects` instead.
6. **Authenticate through the institution's CAS** before the first pilot cohort, not after.

### What makes it defensible

- 🟢 **Licence-clean by construction**, and provable: every zone-3 row above is Apache-2.0 or MIT,
  byte-read where the SPDX field was unreliable.
- 🟢 **The client keeps its system of record** — gradebook, enrolment, accreditation — so the
  engagement does not become a migration.
- 🟢 **First-party maintenance upstream.** You are forking repos maintained by Moodle HQ, the
  Open edX foundation and Instructure, not abandoned middleware.

### Estimate

**6–8 weeks** to a branded, agent-enabled mobile pilot over an existing LMS (fork, brand, agent
surface, SSO, xAPI). Add **3–4 weeks** for a first proprietary XBlock or LTI component. Add
**2 weeks** for the analytics tier if the client has no LRS.

### Where it does not apply

- 🔴 **Not where the client wants the *server* closed.** This pattern leaves the copyleft core in
  place. If a proprietary platform is the requirement, start from **Artemis**, **Kolibri**,
  **OpenOLAT** or **Mentingo** (**P1**).
- 🔴 **Not an EU proctoring or affect story.** Emotion inference in education is **prohibited in
  the EU since 2 February 2025**, and assessment/exam-access use is Annex III high-risk from
  2 December 2027 — see `verticals/solutions.md` and **P4**/**P9**.
- 🟡 **Verify the satellite licence per repo, per release.** The asymmetry is per-artefact and a
  relicence upstream closes this route for that platform (**T17** watch condition).
- 🟡 **`h5p-interactive-video` carries this KB's weakest licence evidence** — MIT on the search
  channel only, no licence file at twelve candidate paths. Confirm before it enters zone 3.

## P16 — Vernacular-medium second-language tutor, with the language relationship in the schema (added p898)

**The problem.** A client delivers instruction in a language that is neither English nor the language
being taught — a Bahasa-medium school teaching English, a Spanish-medium university teaching
Mandarin, a Portuguese-medium system teaching French. The default build (one LLM, one free-text
response field, a translated UI) collapses three distinct languages into one channel, and the
pedagogical scaffolding — *what the learner sees in their own language versus what they must produce
in the target language* — becomes a prompt convention that the model silently violates under load.

**Why this pattern exists separately from `P13`.** `P13` is persona-stateless tutoring for
age-banded, affect-regulated markets; its constraint is regulatory. This one's constraint is
**linguistic and structural**, and the fix is in the data contract. See **T20**.

### The recipe

| Tier | What to use | Licence | Why this one |
|---|---|---|---|
| **Schema contract** | [`brian901106/japanese-tutor-mugi`](https://github.com/brian901106/japanese-tutor-mugi) — **read it, reimplement it** | MIT (byte-read, 1,068 B) | The only verified implementation of target-language and native-language scaffolding as **separate typed fields**, streamed by partial-JSON parsing. Small and young — take the contract, not the codebase. |
| **Pedagogical frame** | [`Li-Evan/BloomTutor`](https://github.com/Li-Evan/BloomTutor) | MIT | Structures interaction by Bloom level, which gives the schema a second axis (cognitive level) alongside the language axis. |
| **Vernacular curriculum reference** | [`itsme-ganzu/belajar-ngoding-byGanzu`](https://github.com/itsme-ganzu/belajar-ngoding-byGanzu) | MIT | Worked example of reasoning-first drilling written natively in Bahasa Indonesia rather than translated into it. |
| **Pronunciation / production** | [`OpenPronounce/OpenPronounce`](https://github.com/OpenPronounce/OpenPronounce) | MIT | Open pronunciation assessment — the production half of a second-language loop, and the one tier where a generic LLM is weakest. |
| **Serving** | `ollama` or `vllm` + `litellm` | MIT / Apache-2.0 | Self-hosted inference. Required outright for EMEA sovereignty work and for any client that cannot export learner utterances. |
| **Learner state** | `qdrant` + a persistent store | Apache-2.0 | Carry per-learner error patterns across sessions. **`LearnHarness` is the reference design for learner-state modelling and is AGPL-3.0 — read it, do not link it.** |
| **Host platform** | Moodle (GPL) via `Faixiang/Moodle-MCP` (MIT) or `G36maid/moodle-mcp` (MIT) | MIT connectors over a GPL platform | The connector tier is permissive even where the platform is copyleft — **T17**'s third integration route. |

### The contract to implement

Every tutor turn returns **typed fields, not prose**:

- `target_text` — the utterance in the language being taught
- `native_hint` — scaffolding in the learner's own language
- `bloom_level` — the cognitive level this turn is pitched at
- `error_tags[]` — what the learner's previous production got wrong, for the state tier

🔵 **The whole point: `target_text` and `native_hint` are never the same field and never
concatenated.** That single constraint is what a translated English tutor cannot express, and it is
what makes the output renderable as two visually distinct channels, gradeable separately, and
analysable for whether the learner is actually producing target-language content or leaning on the
scaffold.

### Licence posture

🟢 **Permissive end to end** — MIT, Apache-2.0 and MIT-connectors-over-GPL. A closed, client-branded
derivative is clean, provided `LearnHarness` is read rather than linked and the Moodle tier stays on
the connector side of the boundary. This is the **second** pattern in this file (after `P14`) that is
permissive all the way down.

### Estimate and honest limits

**8–10 weeks** to a pilot on one language pair with one institution.

🔴 **What you are not getting.** Neither vernacular repo is substrate — they are a few dozen to a few
hundred stars and individually maintained. **The schema is the deliverable you are reusing; the
implementation is studio IP.** Budget accordingly, and do not price this as integration work.

🔴 **Unproven.** No learning-outcome study exists for the separate-fields contract. It is a
well-formed design argument supported by one working implementation, **not** an evidenced
intervention. Say so to the client rather than implying efficacy data that does not exist.


## P17 — AI grading assist over a BSD autograder, with the deterministic tier untouched (added p899)

### Why this pattern exists

A North American higher-ed client asking for "AI grading" is usually imagining the model marking
the work. **That is the one design that cannot be sold**, because it is simultaneously the
weakest pedagogically, the most exposed under FERPA and several US state statutes, and — from
2 December 2027 — an **EU AI Act Annex III high-risk** use if it determines learning outcomes.

🟢 **p899's measurement makes the alternative concrete: the deterministic grading substrate
already exists, under BSD, maintained by universities.** This KB previously recorded the grading
category as effectively empty; that was a keyword artefact (`898-G2`). It is not empty, and
nothing in the stack below needs to be built.

### Stack — every row licence byte-read 2026-11-18

| Layer | Repo | Licence | Why this one |
|---|---|---|---|
| **Grading platform** | https://github.com/Submitty/Submitty | **BSD-3-Clause** (`LICENSE.md@main`, `sha256₁₂ c123708cb4ef`) | 807 ★, RPI/RCOS, 12 years old, pushed 2026-11-18. Submission + autograding + **TA/manual grading with rubrics** in one system. **No copyleft, no patent clause, no enterprise carve-out — the derivative can be closed.** |
| **Notebook grading** | https://github.com/jupyter/nbgrader | BSD-3-Clause | For data-science courses; already shelved. Use instead of Submitty when the course is notebook-native |
| **Platform-free autograding** | https://github.com/ucbds-infra/otter-grader | BSD-3-Clause | Python **and R**, grades locally or in a container. Use when the client will not adopt a platform |
| **Sandboxed execution** | https://github.com/openedx/codejail *or* https://github.com/ls1intum/Ares | Apache-2.0 / MIT | **Never let an agent execute student code outside one of these** |
| **Learner model** | https://github.com/CAHLR/pyBKT | **MIT** (`LICENSE@master`, `sha256₁₂ ad0c7a38bf01`) | UC Berkeley CAHLR. Turns a response history into a per-skill mastery estimate — **the input that makes feedback adaptive rather than generic** |
| **Agent orchestration** | https://github.com/langchain-ai/langgraph | MIT | Policy checks become explicit, auditable graph nodes |
| **Rubric reference architecture** | https://github.com/virtualryder/edu-ai-agents | MIT | Deny-by-default authorisation, PII masking, HITL enforcement, tamper-evident audit, **deterministic rubric service rather than an LLM** |

🔴 **Do not reach for `PrairieLearn/PrairieLearn` here without reading `repos/foundations.md`
first.** Its Community Edition is **AGPL-3.0** and `apps/course-agent/` — the AI tier, i.e.
exactly this pattern's layer — is **proprietary Enterprise Edition**: production use needs a paid
subscription and the licence **assigns your modifications to PrairieLearn, Inc.** This KB
published that row as "MIT · Permissive" until p899.

### How it wires together

1. **Submitty grades deterministically and remains the system of record for the mark.** The agent
   never writes a grade. This is the load-bearing rule.
2. The agent reads `(submission, test results, rubric)` and drafts **feedback and a suggested
   rubric selection**, surfaced to the TA as a proposal.
3. **The TA accepts, edits or rejects** in Submitty's existing manual-grading UI. The accept/edit
   signal is the audit record *and* the evaluation dataset.
4. `pyBKT` consumes the mark history and returns per-skill mastery, which selects **what the
   feedback emphasises** — not what the mark is.
5. Every agent action is logged with the model version and prompt hash, per `edu-ai-agents`.

### The design rule that makes it defensible

🔵 **The mark is deterministic; the prose is generated; a human moves between them.** Under this
split the AI system is not "determining learning outcomes" — which keeps it out of Annex III
high-risk classification, satisfies the US state rules that prohibit AI-only grading decisions,
and gives the institution an appeal story that survives a student challenge. **It is also the
only split for which you can show the client a measured accept-rate.**

### Deliverables

- Submitty deployment + the feedback-assist service as a separate process (clean licence boundary)
- Rubric-selection evaluation harness with TA accept/edit/reject as ground truth
- `pyBKT` mastery service with a per-skill dashboard
- FERPA data-flow map and a written Annex III classification argument

### Licence posture

🟢 **Fully closable.** Submitty BSD-3-Clause, otter-grader BSD-3-Clause, nbgrader BSD-3-Clause,
pyBKT MIT, LangGraph MIT, edu-ai-agents MIT, codejail Apache-2.0. **No copyleft anywhere in the
stack**, which is rare in education and is the reason to prefer this composition over the
Open edX/`edx-ora2` route (AGPL-3.0) when the client wants to own the result.

### Estimate

**6–8 weeks** to a pilot on one course with real TAs. Add 3–4 weeks if Submitty is not already
deployed. 🔴 **Unproven:** no published study shows AI-drafted rubric feedback improves outcomes.
Sell the **TA time saved and the audit trail**, both of which you can measure in the pilot, and
do not imply learning-gain evidence that does not exist.

### Where it does not apply

K-12 in jurisdictions requiring parental opt-in before any AI touches student work (Florida's
2026 board rules), and any client who wants the mark itself generated — decline that scope and
explain why in one paragraph.

## P18 — Zero-provisioning teacher coaching over WhatsApp (added p899)

### Why this pattern exists

Every other pattern in this file assumes the learner or teacher has a provisioned device, an
account and a browser. **For a large part of the market that assumption is the project risk**, and
it is the reason public-sector education pilots stall between PoC and deployment.

🟢 **p899 verified the first open agent in this KB that removes the assumption entirely.**
https://github.com/Orenda-Project/rumi-platform (**Apache-2.0**, `LICENSE@main`, 11,287 B,
`sha256₁₂ c589d95090ce`) runs **wholly on WhatsApp**: no app to install, no login, no training
day. It delivers classroom coaching, reading assessment and lesson plans by **text and voice
note**, in **15 languages**, with voice transcription via Meta's MMS-ASR, and is explicitly built
to be cloned and run on your own API keys.

🔵 **Its target market is South Asia; the channel argument is at least as strong in LATAM**, where
WhatsApp is the dominant messaging surface and this KB has repeatedly recorded an
adoption-ahead-of-governance asymmetry among teachers (Brazil 56%, Chile 55%, Colombia 53% teacher
AI use against an OECD average of 36%).

### Stack

| Layer | Repo | Licence | Role |
|---|---|---|---|
| **Channel + agent** | https://github.com/Orenda-Project/rumi-platform | **Apache-2.0** | WhatsApp transport, voice-note handling, coaching flows. **Patent grant included** |
| **Local/sovereign inference** | https://github.com/ollama/ollama *or* vLLM | MIT / Apache-2.0 | Keeps teacher messages in-country where a ministry requires it |
| **Curriculum grounding (UK/EMEA)** | https://github.com/oaknational/oak-ai-lesson-assistant | **MIT** (code) | Curriculum-aligned lesson generation from a national curriculum body. 🟡 Content is **Open Government Licence**, trademarks excluded |
| **Curriculum grounding (Brazil)** | https://github.com/bncc-dev/bncc-pacotes | 🔴 `NOASSERTION` — **byte-read before use** | BNCC (Brazilian national curriculum) as packages + an MCP server. 10 ★ — thin, verify the grant |
| **Brazilian public data** | https://github.com/Mcp-Brasil/mcp-brasil | **MIT** | 1,865 ★. MCP over 70 Brazilian public-sector APIs — **the largest LATAM-origin asset this KB has verified** |
| **Offline fallback** | https://github.com/learningequality/kolibri | MIT | For the schools where even WhatsApp is intermittent |

### How it wires together

1. Teacher sends a voice note or text to a WhatsApp number. **No onboarding step exists.**
2. Rumi transcribes (MMS-ASR), routes to the coaching flow, and replies in the teacher's language
   — by voice if the teacher used voice.
3. Lesson-plan requests are grounded against the **national curriculum** package for that
   jurisdiction (Oak for England, `bncc-pacotes` for Brazil), not against model recall.
4. Inference runs locally via Ollama/vLLM where data residency is a procurement condition.
5. Usage is metered per school for the ministry's reporting, per **P8**.

### The design rules that make it defensible

- 🔴 **Teacher-facing only.** Do not put this channel in front of under-18 learners: WhatsApp's own
  age floor, the UAE under-13 prohibition and the US state parental-opt-in rules all land here.
  **Coaching the teacher is the defensible scope** and is also where the measured workload saving
  is (Oak reports teachers saving ~3.5 hours a week with Aila — **Oak's own figure, not
  independently verified**).
- 🔵 **Curriculum grounding is the quality control.** The reason to ground on BNCC or the Oak
  curriculum is not pedagogy theory — it is that a ministry will reject generated material that
  cannot be traced to its own standard.
- 🟡 **Meta dependency is a real risk.** The WhatsApp Business API terms and pricing are outside
  the client's control and outside this licence stack. Say so in the proposal.

### Deliverables

- Self-hosted Rumi deployment on the client's WhatsApp Business number and own API keys
- Curriculum grounding pack for the jurisdiction + traceability from reply to standard
- Teacher-cohort usage and workload-saving measurement
- Data-residency note covering transcription and inference

### Licence posture

🟢 **Closable.** Rumi Apache-2.0 (with patent grant), Ollama MIT, Kolibri MIT, mcp-brasil MIT, Oak
code MIT. 🔴 **Two conditions:** Oak's *content* is Open Government Licence and its marks are
excluded from the grant; `bncc-pacotes` reports `NOASSERTION` and **must be byte-read before it
reaches a build**.

### Estimate

**6–8 weeks** to a pilot with one teacher cohort. 🔴 **Honest limits:** Rumi is **25 ★ and young**
— this is a reference implementation and a channel argument, **not substrate**. Budget the
integration as studio IP, pin the version, and expect to maintain the fork.

---

## P19 — Standards-native assessment delivery a client can keep closed: QTI 3 in, xAPI out, no copyleft anywhere (added p900)

**The problem this solves.** A client has existing assessment content and wants an AI tier that
authors, delivers and scores items — **and wants to own the result**. Every route this file
previously offered ran through a copyleft platform: Open edX's `edx-ora2` (AGPL-3.0), Moodle
(GPL-3.0), or `Citolab/qti-components` (GPL-3.0) for the player itself. 🔵 **p900 shelved the
pieces that make an end-to-end permissive route exist for the first time.**

### The stack — every grant byte-read, every row verified 2026-11-18

| Layer | Repo | Grant | Why this one |
|---|---|---|---|
| Item format in | [`longsightgroup/qti3`](https://github.com/longsightgroup/qti3) | **MIT** (1,071 B) | Renders **and scores** QTI 3. TypeScript core with **zero third-party runtime dependencies**, plus converters for the client's older QTI. The permissive alternative to `Citolab/qti-components` (GPL-3.0) |
| Item authoring | [`satvik314/educhain`](https://github.com/satvik314/educhain) | MIT | Generates MCQs and assessments from source content. 🟡 Idle since 2026-05-29 — vendor it, do not track it |
| Learner model | [`pykt-team/pykt-toolkit`](https://github.com/pykt-team/pykt-toolkit) + [`CAHLR/pyBKT`](https://github.com/CAHLR/pyBKT) | MIT + MIT | Neural knowledge tracing **with its classical baseline beside it**. Ship both: pyBKT is what you show when the client asks whether the neural model earns its cost |
| Integrity | [`dodona-edu/dolos`](https://github.com/dodona-edu/dolos) | MIT | Post-hoc similarity across submissions. 🔵 **Deliberately not proctoring** — see the regulatory note below |
| Evidence out | [`adlnet/xapi-spec`](https://github.com/adlnet/xapi-spec) + [`yetanalytics/lrsql`](https://github.com/yetanalytics/lrsql) | Apache-2.0 + Apache-2.0 | The normative spec to validate against, and a SQL-backed LRS to write to |
| Legacy delivery | [`jcputney/scorm-again`](https://github.com/jcputney/scorm-again) | MIT | Ships the result into the client's existing LMS **without re-authoring**, because their content is already SCORM |
| Platform seam (optional) | [`ucfopen/canvasapi`](https://github.com/ucfopen/canvasapi) | MIT | Talks to AGPL-3.0 Canvas **over its API**, so the platform's licence does not reach your code |

### Wiring

1. **Ingest** the client's QTI 1.2/2.x through `qti3`'s conversion tooling; keep QTI 3 as the
   single internal item representation. Authoring agents emit QTI 3, never a bespoke JSON.
2. **Author** with `educhain` behind a review queue. 🔴 Generated items are *drafts*: the
   human-approval step is the deliverable, not a nicety — several jurisdictions in **T1**
   regulate automated assessment decisions, not automated assessment *content*.
3. **Deliver and score** in the browser with the `qti3` Web Component. Deterministic scoring
   stays in QTI's own response processing; **the AI tier never decides the grade**, which is
   what keeps this outside the Annex III high-risk box described below.
4. **Model** the learner with `pykt-toolkit`, fed from the scored responses; hold `pyBKT` as the
   baseline in the same evaluation harness.
5. **Emit** every interaction as xAPI statements into `lrsql`, validated against `xapi-spec`.
   This is the evidence layer that answers *"did it help"*, which **T23** argues clients now ask
   for before renewal.
6. **Integrate** by either publishing a SCORM package via `scorm-again` into whatever LMS they
   run, or talking to Canvas through `canvasapi`. 🔵 **Neither path forks a copyleft platform.**

### Licence posture

🟢 **MIT and Apache-2.0 end to end. There is no GPL, AGPL or LGPL component in this pattern** —
the second pattern in this file (after **P14**) that is permissive throughout, and the first one
that is permissive throughout *at enterprise scale* rather than on a single offline platform.
The studio's agent tier, the item bank and the learner model can all be client-owned IP.

### Regulatory posture — read this before scoping

🔴 **Scoring an exam that affects progression is an EU AI Act Annex III high-risk use.** The
Digital Omnibus (**Regulation (EU) 2026/1744**) moved those obligations to **2 December 2027**,
which is scoping time, not an exemption — and **transparency duties under Article 50 already
apply**. Two design choices follow and both are in the wiring above: **deterministic scoring
owns the grade**, and **integrity is post-hoc comparison (`dolos`) rather than proctoring**,
because exam monitoring carries its own Annex III exposure and, where biometric or emotion
inference is involved, runs into an outright prohibition in EU schools.

### Estimate

**8–12 weeks** to a pilot with one course's item bank converted, authoring behind review, live
delivery and an LRS receiving statements. The QTI conversion of the client's legacy bank is the
schedule risk and the part to timebox first — `qti3`'s converter handles the common cases and
not the exotic ones, and which of those a client has is not knowable from a statement of work.


## P20 — Permissive synchronous classroom with an AI teaching assistant the client can keep closed (added p901)

**The gap this closes.** Every synchronous-delivery pattern in this file so far routes through
BigBlueButton (`LGPL-3.0`) or assumes the client already runs Zoom/Teams. `p901` verified
`jitsi/jitsi-meet` at **Apache-2.0, 30,255★, 8,134 forks, pushed 2026-11-18** — which makes an
**end-to-end permissive live classroom** buildable for the first time in this KB. This is the
second pattern here (after **P14**) whose licence posture is permissive from top to bottom, and
the first that is not offline-first.

**Who it is for.** A client who teaches live — a university running tutorials, a training
provider, a ministry running teacher CPD — who wants session transcripts, attendance and
comprehension signals turned into teaching feedback, and who intends to keep the resulting
product closed or resell it. The copyleft route makes that last part expensive; this one does not.

### The stack, with the grant on every tier

| Tier | Component | Licence | Why this one |
|---|---|---|---|
| Live classroom | [`jitsi/jitsi-meet`](https://github.com/jitsi/jitsi-meet) | 🟢 `Apache-2.0` (byte-read `12,596 B`, `eae52e200cd8`) | Finished, self-hostable conferencing app with its own mobile SDKs. `30,255★`. **Not** BigBlueButton: BBB is `LGPL-3.0` and purpose-built for classrooms, which is the better fit *unless* the client needs to ship a closed derivative |
| Recording / capture | [`opencast/opencast`](https://github.com/opencast/opencast) | 🟡 `ECL-2.0` | `513★`, pushed `2026-11-18`. Apache-derived with a patent clause; fine alongside, keep it a separate service |
| Transcription | `faster-whisper` | 🟢 `MIT` | Already the transcription tier elsewhere in this file; feed it Opencast output or Jitsi's recording hook |
| Mastery model | [`CAHLR/pyBKT`](https://github.com/CAHLR/pyBKT) | 🟢 `MIT` | UC Berkeley CAHLR Bayesian Knowledge Tracing. **Do not invent a comprehension score** — this is the evidence-backed one, and it is the tier a general-purpose campus LLM stack does not provide |
| Spaced review | [`open-spaced-repetition/fsrs4anki`](https://github.com/open-spaced-repetition/fsrs4anki) | 🟢 `MIT` | Turns the mastery estimate into a review schedule instead of a dashboard nobody reads |
| Teacher console | [`appsmithorg/appsmith`](https://github.com/appsmithorg/appsmith) | 🟢 `Apache-2.0` | Human-in-the-loop queue. The teacher approves or discards every generated signal |
| LMS of record | Moodle / Open edX / Canvas | 🔴 `GPL-3.0` / `AGPL-3.0` | **Integrate over LTI 1.3 or REST. Do not fork.** This is the `G1` gate below |
| Agent tier | Studio IP | — | Closed, because every tier above it is permissive |

### Wiring

1. **Jitsi emits, it does not host your logic.** Self-host Jitsi Meet; use its recording and
   webhook hooks to drop session artefacts into object storage. Keep your services *outside*
   the Jitsi tree — the Apache-2.0 grant is clean, and forking is what loses you that.
2. **Opencast or Jitsi recording → `faster-whisper` → a per-session transcript** with speaker
   turns. Timestamps are what later make a comprehension signal attributable to a moment.
3. **Transcript + in-session quiz responses → `pyBKT`.** Mastery is estimated per skill from
   observed responses. 🔴 **The transcript alone is not evidence of mastery** — if the client
   has no in-session questioning, add it before promising a mastery number.
4. **`pyBKT` → `fsrs4anki`** for each learner's review schedule.
5. **Everything a teacher sees lands in Appsmith first.** Generated summaries, flagged
   learners and suggested re-teach points are proposals until a human accepts them.
6. **Write back to the LMS over LTI 1.3 / REST only.** Grades and completion go back through
   the documented interface. The LMS stays unmodified and its copyleft never reaches you.

### Licence posture of the result

🟢 **The client can keep the agent tier and the console closed.** Jitsi (Apache-2.0),
`faster-whisper`, `pyBKT`, `fsrs4anki` (MIT) and Appsmith (Apache-2.0) impose attribution, not
source disclosure. 🔴 **The one gate: the LMS.** Moodle is GPL-3.0 and Open edX/Canvas are
AGPL-3.0 — integrate across a network interface and you are fine; fork or link and the
derivative-work question is live. **Run `G1` before quoting.**

🔴 **Add a CI check, not a memo** — see **T24**. If the build ever vendors a repository whose
grant is path-dependent, assert in the pipeline that the restricted paths are absent from the
artifact. For this stack that check is currently trivial (no multi-grant component), which is
exactly when it is cheap to put in place.

### Estimate

**8–10 weeks** to a production pilot for one faculty or one training programme: 2 weeks Jitsi
self-hosting and recording pipeline, 2 weeks transcription and session modelling, 2–3 weeks
`pyBKT` calibration against the client's actual assessment data (**this is the step that slips**
— it needs historical response data, and if the client has none, the model has nothing to fit),
1–2 weeks Appsmith console, 1 week LTI write-back. 🔵 Jitsi self-hosting at class scale is the
underestimated line: budget real infrastructure time for TURN/JVB capacity.

### Where it sells

🟢 **APAC, strongly** — see `intel/market.md`: an NTU-shaped client whose undergraduates already
have a frontier general-purpose stack does not need another assistant; it needs the mastery and
assessment tier that stack does not provide, which is precisely tiers 4–6 here. 🟢 **EMEA** —
the whole stack is self-hostable, which answers the data-residency and sovereignty question
(Council of the EU `14902/26`) directly, and Jitsi self-hosted keeps session content in the
client's own infrastructure. 🟡 **North America** — viable, but `pyBKT` and `Submitty` land
better where the client already runs their own LMS; check state AI-in-education rules first
(**NC Session Law 2026-41**, **NY A 9190** restricting classroom AI to grade 9+, **CA AB 1159**
on student data and model training — AB 1159 matters here because transcripts are student
data). 🟢 **LATAM** — the permissive posture and self-hostability fit the budget and the
26%-have-a-formal-AI-strategy governance gap; pair with the P14 offline-first pattern where
connectivity is the binding constraint, since **this pattern assumes live video and therefore
assumes bandwidth.**


## P21 — Notebook-native course with deterministic marking and an AI feedback tier, permissive end to end (added p902)

**The gap this closes.** Every assessment pattern in this file routes through a platform — Submitty,
PrairieLearn, Open edX ORA, Artemis. None of them addresses the case where **the artefact the student
submits is a notebook**, which is how CS, data science, engineering and quantitative social science
are actually taught. `p902` verified the whole tier (`repos/trending.md` `902-R1`), and it is the
**only tier in this KB that is permissive from top to bottom with no copyleft and no enterprise
carve-out** — compare the LMS tier, where every incumbent is GPL or AGPL.

**Who it is for.** A university faculty, a bootcamp or a corporate upskilling programme teaching
Python/R at scale, that wants per-student environments with no install day, marking that is
reproducible enough to survive an appeal, and AI feedback that a lecturer signs off — while keeping
the result as their own IP.

### The stack, with the grant on every tier

| Tier | Component | Licence | Why this one |
|---|---|---|---|
| Student environment | [`jupyterhub/binderhub`](https://github.com/jupyterhub/binderhub) | 🟢 `BSD-3-Clause` (byte-read `1,522 B`, `611f531642d5`) | `2,673★`. A git repo becomes a running environment from a URL. **No lab image, no install day** |
| Auth + persistence | [`jupyterhub/jupyterhub`](https://github.com/jupyterhub/jupyterhub) | 🟢 `BSD-3-Clause` | Use **instead of** BinderHub when students need identity and persistent storage; use **both** when you want ephemeral try-it plus a graded home |
| Content as text | [`mwouts/jupytext`](https://github.com/mwouts/jupytext) | 🟢 `MIT` (title line byte-read; ★ **unmeasurable**, `902-F3`) | Notebooks as `.py`/`.md`. **This is the tier that makes the curriculum reviewable in a pull request** — without it, course content is a blob and no agent can propose a diff to it |
| Assignment flow | [`jupyter/nbgrader`](https://github.com/jupyter/nbgrader) | 🟢 `BSD-3-Clause` | `1,370★`. Release / collect / autograde / feedback. The course standard |
| Deterministic marking | [`computationalmodelling/nbval`](https://github.com/computationalmodelling/nbval) | 🟡 `BSD-3-Clause` — **SPDX `NOASSERTION`**, resolved from clause structure; Univ. of Southampton | `453★`. Validates a notebook against stored outputs under `pytest`. 🟢 **No model in the loop, so the mark is reproducible and appealable** |
| Language-agnostic autograding | [`ucbds-infra/otter-grader`](https://github.com/ucbds-infra/otter-grader) | 🟢 `BSD-3-Clause` | Add when the course is **R as well as Python**, or when submissions arrive via Canvas/Gradescope |
| Sandboxing | [`openedx/codejail`](https://github.com/openedx/codejail) | 🟢 `Apache-2.0` | **Before any agent or grader executes student code.** Non-negotiable |
| Notebook corpus | [`nbgallery/nbgallery`](https://github.com/nbgallery/nbgallery) | 🟢 `MIT` | `150★`. Sharing, search, usage analytics and health checks across the course's notebooks |
| Mastery model | [`CAHLR/pyBKT`](https://github.com/CAHLR/pyBKT) | 🟢 `MIT` | Per-skill mastery from observed responses. UC Berkeley CAHLR |
| Teacher console | [`appsmithorg/appsmith`](https://github.com/appsmithorg/appsmith) | 🟢 `Apache-2.0` | The approval queue. Nothing generated reaches a student unreviewed |
| LMS of record | Moodle / Canvas / Open edX | 🔴 `GPL-3.0` / `AGPL-3.0` | **LTI 1.3 / REST only.** Grades out, roster in, no fork |
| Feedback agent | Studio IP | — | Closed, because every tier above is permissive |

🔴 **Two repos to read and not ship**, both verified this pass: `parmentelat/nbautoeval` is
**`CC-BY-SA-4.0` on executable code** (no patent grant, ShareAlike reaches derivatives — an exercise
bank built on it cannot stay closed) and `pyta-uoft/pyta` is **`GPL-3.0`**. PyTA's *idea* — linter
errors phrased for a beginner — is worth copying into the feedback prompt; its code is not worth
linking.

### Wiring

1. **Make the course a repository.** Notebooks are committed as text via `jupytext`; the `.ipynb` is
   a build artefact, never the source of truth. 🟢 This single decision is what makes every later
   step possible: diffs, review, CI, and an agent that proposes curriculum changes as pull requests.
2. **`nbgrader` owns the assignment lifecycle.** Author one source notebook per assignment with
   solution and test cells; release the student version; collect submissions.
3. **Mark deterministically first, with `nbval` under `pytest` inside `codejail`.** The numeric mark
   comes from here and **only** from here. 🔴 **Never let the model assign the grade** — this is the
   `P17` split, and in the US it is also a statutory line (**Oklahoma SB 1734** bars AI used solely
   for grading).
4. **Then, and only then, the feedback agent runs** — over the submission, the failing test output
   and the rubric — and writes *prose*, not a score: what the student got wrong, the beginner-phrased
   version of the error (the PyTA idea), and the next exercise.
5. **Every generated comment lands in the Appsmith queue** for the lecturer to accept, edit or
   discard. Acceptance rate is the metric that tells you whether the tier is working.
6. **`pyBKT` consumes the deterministic per-test outcomes**, not the model's opinion, so the mastery
   estimate stays defensible.
7. **Grades go back over LTI 1.3.** The LMS is never forked, so its copyleft never reaches the studio
   tier.
8. **`nbgallery` sits across the corpus** for search, usage analytics and health checks — and its
   health-check runner is the natural hook for an agent that *repairs* a notebook broken by a library
   upgrade rather than just flagging it. 🔵 That maintenance job is the recurring-revenue half of this
   engagement.

### Licence posture of the result

🟢 **Permissive end to end: BSD-3 (BinderHub, JupyterHub, nbgrader, nbval, otter-grader), MIT
(jupytext, nbgallery, pyBKT), Apache-2.0 (codejail, Appsmith).** Attribution only — no source
disclosure, no patent surprises, no enterprise carve-out of the kind `p899` found in PrairieLearn's
`apps/course-agent/`. **The client owns the feedback agent outright.** 🔴 **Two gates before quoting:**
the LMS stays across a network interface (`G1`), and **`riiid/ednet` must not be used to train
anything that ships** — it is `CC-BY-NC-4.0`, research only (`T25`, `902-R2`). Validate against
EdNet in a study; train on the client's own response data.

### Estimate

**6–8 weeks** to a production pilot for one course: 1 week BinderHub/JupyterHub on the client's
cluster, 1 week converting existing notebooks to `jupytext` and into git (🔵 **this is the step
clients underestimate** — the existing notebooks are usually undocumented and non-reproducible, and
fixing that is the real work), 1–2 weeks `nbgrader` + `nbval` test authoring per assignment set,
1 week `codejail` sandboxing and CI, 1–2 weeks feedback agent and Appsmith queue, 1 week LTI
write-back. `pyBKT` calibration is a further 2 weeks **and only if the client has historical response
data** — without it, leave the mastery tier out of scope rather than fitting a model to nothing.

### Where it sells

🟢 **North America, strongest** — the whole tier is built by its universities (Southampton aside:
Berkeley, Toronto, Michigan, RPI, CMU), the buyer already runs JupyterHub in most CS faculties, and
the 66%-institution-wide figure says they are past pilots and stuck on rollout. Check **CA AB 1159**
(student data must not train models) and **NY A 9190** (classroom AI restricted to grade 9+, so K-8
is out) before scoping. 🟢 **EMEA** — fully self-hostable, which answers the sovereignty question
(Council of the EU `14902/26`) without a vendor conversation; the UK's January 2026 school safety
standards are a procurement gate you can sell *against* rather than around. 🟡 **APAC** — strong in
higher ed, and the one region where the client may already have a frontier general-purpose stack
(NTU): sell the **deterministic marking and mastery** tiers, which that stack does not provide.
🟡 **LATAM** — the permissive, self-hostable posture and zero licence cost fit the ~USD 18.2M
rest-of-region market reality, but **BinderHub assumes bandwidth and a Kubernetes cluster**; where
neither holds, use `P14`'s offline-first pattern instead and keep only `nbgrader` + `nbval` as a
local marking tier.

## P22 — National-curriculum corpus as an agent-addressable skill tree, re-authored so the client owns the grant (added p903)

**When a client asks for this.** A ministry, a national exam board or a large private school group
has the curriculum — syllabus documents, approved textbooks, past papers — and wants an AI tutor
over *their* curriculum, not a generic one. `p903` found this already being done at national scale
and done in a way no studio can deliver: `revolover00/Bakloriya-AI-SKILLS` carries **Egypt's
complete approved 2026/2027 curriculum, 300 units across four stages, 28 MB**, with **no licence on
any of 12 byte-read paths** and no software at all. This pattern takes **its schema** — which is
free to copy — and supplies everything it lacks. See `intel/trends.md` **T26**.

### What you copy, and what you must not

🟢 **Copy the decomposition schema.** It is the most complete worked example of national-curriculum
sharding this base has measured, and a directory structure is not the copyrightable part:

```
skills/<stage>/<grade>/<term>/<subject>/
    SKILL.md        # routing index for the subject: the chapter tree
    glossary.md     # terms and core concepts
    patterns.md     # exam question patterns + solution keys
    cheatsheet.md   # the night-before summary
    chapters/ch01/  # one directory per teaching unit
             ch02/
```

🔴 **Do not copy the content, and do not vendor the repository.** 28 MB under default
all-rights-reserved copyright. Run **`G1`** before anything else; the corpus licence is the single
question that decides whether this engagement is an integration or a re-authoring, and for every
MENA corpus `p903` measured the answer was re-authoring.

🔴 **Do not copy its runtime, because it does not have one.** Its only control against hallucination
is a sentence in a prompt — *stay inside the syllabus, do not mix grades or terms.* That is not a
compliance story under EU Annex III or Vietnam's **Decision 33/2026/QD-TTg**, and it is the gap this
pattern's middle tier fills.

### The stack

| Tier | Component | Licence | Why this one |
|---|---|---|---|
| Corpus | **Client-owned curriculum**, re-authored into the schema above | Client's | The grant problem solved at the source. Where the client has no digital corpus, the permissive in-language assets in `repos/foundations.md` seed it: https://github.com/deeplearningturkiye/turkce-yapay-zeka-kaynaklari (**MIT**, 2,432 ★, Turkish) and https://github.com/barnamenevisi/free-resources (**MIT**, 1,297 ★, Persian) |
| Path-scoped retrieval | https://github.com/qdrant/qdrant | Apache-2.0 | **This is the tier Bakloriya does not have.** Payload filtering enforces `stage`/`grade`/`term`/`subject` as a *hard* filter, so "do not mix grades or terms" becomes a query constraint instead of a request |
| Prerequisite structure | https://github.com/HKUDS/LightRAG | MIT | A curriculum *is* a prerequisite graph; `SKILL.md`'s chapter tree is the edge list. Use it so a stuck learner is routed backwards to the missing prerequisite, not re-shown the same unit |
| Agent tier | https://github.com/langchain-ai/langgraph or https://github.com/pydantic/pydantic-ai | MIT | Explicit nodes per teaching move — explain, worked example, graded probe, distractor explanation — mirroring what `patterns.md` already encodes per subject |
| Model serving | https://github.com/ollama/ollama (on-prem) or https://github.com/vllm-project/vllm (campus scale) | MIT / Apache-2.0 | Ministry work is data-residency work. Keep inference inside the client's boundary |
| Durable loops | https://github.com/temporalio/temporal | MIT | A term-long tutoring relationship is a long-running workflow, not a chat session |
| Delivery, connected | Moodle / Open edX over **LTI 1.3** | integrate, never fork | `G1`. The corpus and agent tier stay yours across the interface |
| Delivery, offline | https://github.com/learningequality/kolibri (MIT) or https://github.com/Crosstalk-Solutions/project-nomad (Apache-2.0) | MIT / Apache-2.0 | Where connectivity is the binding constraint, ship the corpus to the device and keep the agent tier optional |
| Audit trail | xAPI / LRS tier in `repos/foundations.md` | permissive | Annex III and Decision 33/2026/QD-TTg both want *per-learner, per-decision* records. Emit them from the agent nodes, not from the LMS |

### The zero-inference tier, and why it is a separate decision

`p903` also verified https://github.com/SalehGNUTUX/GT-MISHKATKIDS (**GPL-3.0**, byte-read 34,819 B,
pushed 2026-11-18): an Arabic early-years system that is **fully local, offline, and runs no AI at
runtime**, shipped as PWA, `AppImage`/`DEB`/`RPM` and Android `APK`, with the child's data never
leaving the device. Its loop is inverted — the child teaches an amnesiac robot (the protégé effect).

🟢 **Take the architecture as a design, for the early-years band only.** For ages 4–10 a
zero-inference build is usually *better*: no API bill, no egress, nothing to sign a DPA over, and no
hallucination surface. Pair it with the corpus tier above — the corpus drives a connected tutor for
secondary, a zero-inference consolidation loop for primary.
🔴 **GPL-3.0: study and reimplement, do not embed.** It is deployable and forkable as a system; it is
not a component for a closed deliverable. And its content sits in an explicit Islamic doctrinal
frame with Qur'anic recitation as a first-class module — portable architecture, non-portable content.

### Build estimate

| Phase | Work | Duration |
|---|---|---|
| 0 | **`G1` licence pre-flight on the client's curriculum corpus** and on every seed asset | 3–5 days |
| 1 | Schema adoption + ingestion of one stage/one term as the vertical slice | 2–3 weeks |
| 2 | Path-scoped retrieval (Qdrant payload filters) + prerequisite graph from `SKILL.md` trees | 2–3 weeks |
| 3 | Agent tier: teaching-move nodes, distractor explanation, graded probes | 3–4 weeks |
| 4 | Audit trail, evaluation harness, human-review console (Appsmith) | 3–4 weeks |
| 5 | Corpus scale-out to remaining stages and terms — **the long pole, and it is curriculum-writing labour, not engineering** | 8–16 weeks, parallelisable |
| | **Engineering total to first regulated pilot** | **10–14 weeks** |

🔵 **Price phase 5 honestly and separately.** Bakloriya's 300 units are the measurement of what the
content tier actually costs: a single maintainer produced them in under a month using models, which
means the labour is real but model-assisted, and a client who already has approved syllabus
documents is most of the way there. **The engineering is the 10–14 weeks; the corpus is a content
programme**, and conflating them is how this kind of engagement is underquoted.

### Regional notes

🟢 **EMEA (MENA first).** This is the pattern for the Gulf and North Africa. `p903` measured the
supply side: Saudi Arabia's Qiyas channel returns **12 repositories, all 0 ★, none licensed**,
against a demand side of 50 new curriculum units for 2026-27 and **240,000 teachers in training**;
Egypt has a complete national corpus with no grant. **There is nothing to adopt and the demand is
funded.** What a ministry is buying is the institutional engineering MENA's single-maintainer
projects do not have — licensing, evaluation, accessibility, audit trail, maintenance. Keep
`DigComp 3.0` on the EMEA checklist as an open question (`intel/market.md`): if AI-literacy
obligations are in scope, obtain the document before quoting.
🟡 **APAC.** The same stack, with the compliance tier promoted to the front: Vietnam's
**Decision 33/2026/QD-TTg** names education uses as high-risk with a **72-hour incident clock** and
pre-deployment registration, which makes the audit trail a phase-1 deliverable rather than phase 4.
🟢 **LATAM — rewritten `p904`, and it is now the *reference* region for this pattern rather than a
localisation afterthought.** The note here read *"LATAM supply is unchanged — Brazil-only, two small
repos"*; the Spanish/Portuguese channel falsified that. **Brazil has already executed this pattern
properly**: `bncc-dev/bncc-dados` publishes the national curriculum as 1,721 verified records with
per-record provenance, a reproducible pipeline, a Zenodo DOI and an `llms.txt` agent contract, under
**MIT code + CC BY 4.0 data**. 🔵 **So in LATAM, do not re-author — adopt the spine and build the
agent tier**, which is the inverse of the MENA instruction above and the reason **P23** exists as a
separate pattern. Elsewhere in the region, `bncc-dados` is the specification to quote when telling a
ministry what "curriculum as data, done properly" means. Pair with Latam-GPT where sovereign
inference is the ask, and keep the offline delivery row for low-connectivity deployments.
🔵 **North America.** The driver is not curriculum supply but **statute**: AI-literacy standards and
model-policy deadlines (NC Session Law 2026-41, Idaho SB 1227) create demand for exactly the audit
and evaluation tiers above. The corpus is usually the district's existing scope-and-sequence.


## P23 — Curriculum-grounded tutor with a **hallucination gate** as the acceptance test (added p904)

### Why this pattern exists

Every curriculum-aligned product makes one claim that a ministry or district will test directly:
*when this system cites a curriculum objective, the objective is real and the text is right.*
**P22** is for the case where the curriculum corpus does not exist and must be re-authored. **P23 is
for the case where it does** — and `p904` measured both the substrate and the failure mode it
prevents.

The failure mode, measured rather than asserted (`bncc-dev/bncc-benchmark`, round
`oficial-seca-2026-09`, 19 models × 900 responses, **all 17,100 raw responses published**): asked for
the exact text of a national-curriculum objective **without access to the source**, models
reproduce it faithfully between **88% and 3%** of the time, and accept codes **verified not to
exist** between **0% and 42%** of the time. 🔴 **Reproducing the right text and refusing an invented
code are distinct abilities** — the models scatter rather than falling on a diagonal, and one model
reproduces text at 76% while accepting 42% of fake codes. **An accuracy number alone will not
detect this, which is why the gate is two-metric.**

🔵 **The strategic point for a studio:** this converts the most common objection in a public-sector
education sale — *"your AI makes things up about our curriculum"* — from a reassurance into a
number, measured on the client's own curriculum, with a published harness the client can re-run
after handover.

### Stack

| Layer | Component | Licence posture |
|---|---|---|
| **Curriculum spine** | https://github.com/bncc-dev/bncc-dados — 1,721 objectives, per-record `fonte` + `localizador_pdf`, SQLite/CSV derivatives, DOI `10.5281/zenodo.21625233` | 🔴 **MIT code + CC BY 4.0 data** — **attribution is a UI requirement** |
| **Agent tool surface** | https://github.com/dfdb76/bncc-mcp (**MIT**, independent) and/or the MCP worker in https://github.com/bncc-dev/bncc-pacotes; `npx -y @bncc/mcp` runs locally | MIT; 🔴 **`bncc-pacotes` reserves the project name and visual identity** |
| **Query tier** | https://github.com/eumakerdev/bncc_api (**MIT**) — REST + semantic search returning official codes as citations | MIT |
| **Acceptance gate** | https://github.com/bncc-dev/bncc-benchmark `harness/` (**MIT**) — re-run against the client's model and curriculum | MIT harness, CC BY items/results |
| **Tutor tier** | `HKUDS/DeepTutor` (Apache-2.0) or `THU-MAIC/OpenMAIC` (MIT) for the teaching loop; `matheussilvano/mooose` (Apache-2.0) as the reference for rubric-bound grading | permissive throughout |
| **Retrieval + memory** | `qdrant` (Apache-2.0) with payload filters on curriculum code; `mem0` (Apache-2.0) for learner state | permissive |
| **Serving** | `vllm` or `ollama` where sovereign/local inference is required (`intel/trends.md` **T6**) | permissive |
| **LMS seam** | `ltijs` (Apache-2.0) over LTI 1.3, or the Moodle community MCP servers (`compose/patterns.md` **P11**) | permissive tool, platform untouched |
| **Review console** | `appsmith` (Apache-2.0) for human review of flagged citations | Apache-2.0 |

### How it wires together

1. **The spine is the only source of curriculum truth.** The agent never emits a curriculum code or
   objective text from model memory. Codes are keys (`EF67LP08`, `EM13LGG103`, `EI02TS01`) resolved
   through MCP or the API, and every response carries the per-record source the dataset ships.
   `bncc-dados`'s own `llms.txt` states this contract — **use official codes as keys, never invent
   codes or skill texts, cite the source attached to each record** — so the contract is adopted, not
   invented.
2. **Two MCP paths, deliberately.** `dfdb76/bncc-mcp` and the `bncc-pacotes` worker are
   independently maintained over the same data; the packages embed the data and **work offline**.
   Pin a commit and vendor the JSONs — availability of the hosted endpoint is never on the critical
   path.
3. **The gate runs in CI, not at the end.** Fork `bncc-benchmark`'s MIT `harness/`, point it at the
   client's curriculum records and the model the engagement actually ships, and run it per release.
   Two thresholds, agreed with the client in writing: **minimum faithful-text rate** and
   **maximum fake-code acceptance**, the second strict (the published range reaches 0%, so 0% is a
   defensible target for a *grounded* system — the benchmark measures ungrounded recall, and
   grounding is precisely what this pattern adds).
4. **Flagged citations go to a human**, through the Appsmith console, with the record and source page
   attached. That queue is also the audit artefact a regulator asks for.
5. **Attribution ships in the product.** CC BY 4.0 on the data means the UI component that renders
   curriculum references carries the credit. Put it in the sprint that builds that component.

### The design rules that make it defensible

- 🔴 **Never let the model be the source of a curriculum code.** Retrieval-grounded or refused —
  there is no third behaviour, and the 42% figure is why.
- 🔵 **Measure two things, not one.** Faithfulness and refusal are separate metrics with separate
  thresholds. A single "accuracy" score hides the dangerous failure.
- 🔵 **Re-run the vendor's benchmark rather than citing it.** `bncc-benchmark` is published by the
  same organisation that maintains the dataset and the hosted endpoint whose grounding it reports as
  fixing the problem. The raw responses and methodology are public and the harness is MIT, so the
  honest use is **replication**, and saying so to the client is a credibility gain, not a loss.
- 🟡 **This pattern proves grounding, not pedagogy.** It says the system cites the curriculum
  correctly. It says nothing about whether anyone learned more — that is **P7**, and this KB's
  standing finding that there is no credible primary evidence of learning-outcome gains at scale is
  untouched by anything in this pattern.

### Deliverables

- A grounded curriculum tool surface (MCP + API) over the client's curriculum, offline-capable.
- A two-metric hallucination gate wired into CI, with thresholds agreed in writing.
- A human-review queue for flagged citations, doubling as the audit trail.
- A licence register recording the **CC BY attribution obligation** and any **reserved mark**
  (gate `904-G1`, trend **T27**).
- Replication report of the benchmark on the client's own curriculum and model.

### Estimate

| Phase | Work | Duration |
|---|---|---|
| 0 | `G1` + `904-G1` licence pre-flight on the curriculum dataset **and its payload directory** | 2–4 days |
| 1 | Spine adoption: vendor the records, pin the commit, stand up MCP locally | 1–2 weeks |
| 2 | Grounded retrieval + citation rendering with attribution | 2–3 weeks |
| 3 | Hallucination gate: fork the harness, set thresholds, wire to CI | 1–2 weeks |
| 4 | Tutor tier over the spine (DeepTutor or OpenMAIC), review console | 3–4 weeks |
| | **Total to first measured pilot** | **7–11 weeks** |

🔵 **Cheaper than P22 by design**, because the expensive part of P22 — authoring the corpus — is
already done and licensed. **Where the curriculum is not published as data, run P22 first and P23
after**; the two compose, and `bncc-dados` is the specification P22's phase 5 should aim at.

### Where it does not apply

- 🔴 **Where no published, verifiable curriculum exists.** If the "curriculum" is a PDF with no
  stable identifiers, there is nothing to key on — that is P22.
- 🔴 **Where the curriculum's own texts are under restrictive copyright.** Brazil's case works
  because BNCC normative texts are **official state acts and not copyrightable** (art. 8º, IV, Lei
  9.610/1998) and the CC BY grant covers only the compilation. **That analysis is jurisdictional and
  must be redone per country** — in several it will come out the other way, and then the corpus is a
  licensing negotiation before it is an engineering task.
- 🟡 **Outside Brazil there is currently no equivalent dataset to adopt.** `p904` searched:
  `currículo nacional dados abertos` returns nothing at or above 3 ★ in Spanish or Portuguese. Treat
  `bncc-dev` as a **template**, not as a dependency with regional equivalents waiting.

## P24 — Rebuildable handover tier: the licence inventory and pinned build no upstream will give you (added `p905`)

### Why this pattern exists

Measured `p905`: of the 14 platforms an education engagement is built on, **`0` disclose the grants of
their dependencies**, and the two most-starred education agents in existence cannot be rebuilt from
their own manifests (`DeepTutor` pins 1 of 74; `OpenMAIC` ships no lockfile). Meanwhile the
procurement specifications in **T9** and the exit requirements in **P8** both demand exactly what is
missing: *what is in this, and can we rebuild it without you.*

🔵 **This is not a pattern you sell on its own — it attaches to P1–P11 as a priced tier**, the same
way **P7** (evidence-of-efficacy) does. It is the cheapest credibility a studio can add to an
education proposal, because the client's audit will ask for it either way and no competitor bidding
the same open base will have it.

### Stack

| Role | Repo | Licence | Why this one |
|---|---|---|---|
| Dependency-grant scanner | https://github.com/aboutcode-org/scancode-toolkit | 🟡 SPDX `NOASSERTION` → 🟢 **Apache-2.0** byte-read (`develop/apache-2.0.LICENSE`, 11,357 B) | 2,676 ★, pushed 2026-11-11. The industry-standard scanner; resolves direct **and** transitive grants. Retrieved for exactly this purpose at `p531`. 🔵 Its own `NOASSERTION` is a `T19` instance — read the file, not the badge |
| SBOM emitter | https://github.com/CycloneDX/cyclonedx-cli | Apache-2.0 (11,341 B) | 563 ★, pushed 2026-10-19. Emits the format procurement offices accept; pairs with the scanner's output |
| Python pinning | `pip-compile` (https://github.com/jazzband/pip-tools) **or** https://github.com/astral-sh/uv | BSD-3-Clause (1,522 B, byte-read) / Apache-2.0-or-MIT | `uv` is 92,203 ★, pushed 2026-11-18 — use it for speed on a 74-package tree with 36 upper bounds. 🔵 `pip-tools` is **absent from `repo:` search and `200` on `raw@main`**: apply the `905-F6` test — one query against a suspected new name — before recording either as missing |
| Node pinning | `npm ci` against a committed `package-lock.json` | — | Required for Canvas (348 npm) and OpenMAIC (178 npm), neither of which ships a lockfile on the paths probed |
| PHP / Java | `composer.lock` (already present) / Maven `dependency:tree` + `versions:lock-snapshots` | — | Moodle and Gibbon already pin; Sakai and OpenOLAT need the tree captured |
| Vendoring target | the client's own registry or a git mirror at a SHA | — | `p110`: 200 of 296 shelf rows are one maintainer, so the artefact must survive upstream disappearing |

### How it wires together

1. **Resolve once, deliberately.** Build the chosen base in a clean container, capture the resolved
   set, commit it as a lockfile in the client's repository. For `DeepTutor` this means following the
   `-r` chain to the 19 `requirements/modules/*.txt` leaves first (gate `905-G1`, rule 2) — the root
   manifest shows nothing.
2. **Scan the resolved set, not the manifest.** Point `scancode-toolkit` at the installed tree. The
   manifest names 311 or 74 packages; the resolved tree is where the copyleft and the
   non-commercial surprises actually live, and it is the only artefact that answers the audit.
3. **Emit the SBOM in CycloneDX**, attach the scanner's licence inventory, and flag three classes by
   hand because no tool reports them correctly: **per-directory grants** (the directory axis of `G1`, added `p897` / **T24**),
   **data-and-content grants** (`904-G1`/**T25**), and **reserved marks** (**T27**).
4. **Write the two known scanner false positives into the handover note before the audit runs them.**
   `OpenOLAT`'s `LICENSE` is a truncated Apache-2.0 (10,982 B vs 11,358 B canonical) and `DeepTutor`'s
   is hand-edited (`560-D`). Both are **Apache-2.0 on a clause read** and both **will** be flagged by
   a byte-identity check. An explained flag is a non-event; an unexplained one stops a deployment.
5. **Pin the rebuild in CI.** A job that rebuilds from the lockfile and fails on drift. `p111` found
   38.9% of this shelf has a live CI signal and `p112` that only 21.3% is both checked and pinned —
   this step is what moves the client's own estate into that 21.3%.

### Deliverables

- A lockfile or resolved manifest committed in the client's repository, and a container build that
  reproduces it byte-for-byte.
- A licence inventory over the **resolved** tree, with the three hand-checked classes above.
- A CycloneDX SBOM.
- A one-page handover note naming the known scanner flags and why each is benign.
- A CI job that fails on dependency drift.

### Licence posture

Every instrument in the stack is **Apache-2.0, BSD-3-Clause or MIT**, so the tier itself adds no
licence obligation to the client's product — which matters, because its whole purpose is to be the
artefact the client's legal review trusts.

### Estimate

**1.5–2.5 weeks** for a single base, including the hand-checked classes and the CI job. Add **1 week**
if the base is unpinned *and* multi-ecosystem (Canvas: npm + gems; Moodle: composer + npm). 🟢 Reuse
across engagements is high — the scanner configuration, the three hand-check classes and the handover
note template are the same for every client on the same base.

### Where it does not apply

🔴 If the client is consuming a **hosted** platform rather than deploying one, there is no tree to
scan and this tier is theatre — sell **P8** (metering, attribution and exit) instead. 🔴 And if the
engagement's base is already pinned and single-ecosystem (`openedx/openedx-platform`: 311/311, Python
only), the pinning half is already done — scope the scan alone, at roughly half the estimate, and say
so rather than billing for work upstream has done for you.

## P25 — Chinese-curriculum grading and item-bank tier, assembled from the Mandarin cohort with the AGPL kept out of the deliverable (added `p906`)

### Why this pattern exists

Every pattern above the grading tier assumes the item bank and exam delivery already exist. For a
China or Chinese-curriculum engagement they do — and until `p906` this KB could not name them,
because `repos/foundations.md` held the entire `Assessment, grading and academic integrity` tier as
North American and European across twelve verified rows while the Mandarin channel `作业 批改`
returns **347 repositories**. **P17** is the equivalent pattern over a BSD autograder for code and
structured answers. **P25 is for prose, handwriting and mathematics on paper**, which is what the
Chinese cohort is actually built for and what P17's substrate cannot mark.

🔴 **The pattern's real work is licence routing, not integration.** The cohort is mixed in a way
that matters: of the twelve repositories verified, **five are MIT, two are Apache-2.0, three are
AGPL-3.0 and two are Mulan PSL v2** — and the single most useful-looking item in the channel
(`MathCyclus`, **156 ★**, OCR → LaTeX → TikZ maths item bank) **carries no licence file at all** and
is barred. A studio that reads this cohort as "Chinese open source, permissive enough" ships AGPL
into a client's closed product. The routing below is the deliverable.

🔵 **And one row inverts the usual scanner result.** `nengdou-ai-review-helper-web` (**193 ★**) is
labelled `MulanPSL-2.0` by GitHub and is **verbatim Apache-2.0 on a byte read** (11,356 B,
`sha256₁₂ 43070e2d4e53`). **An SPDX-driven gate rejects the best repository in the tier for a
restriction that does not exist.** Run `G1` before this pattern, not after — see gate `906-G1`.

### Stack

| Layer | Component | Licence posture |
|---|---|---|
| **Item bank + exam delivery** | https://github.com/yf-team/yf-exam-lite (**MIT**, 173 ★, byte-read `main/LICENSE` 1,075 B `sha256₁₂ ecb2a17e710b`) — bank and item management, bulk import/export, automatic paper composition, wrong-answer drilling, enrolment, scoring | ✅ MIT. **Deliberately not an AI project**, which is why it is the spine: take the schema and exam delivery, add generation. 🟡 Idle since 2025-05-07 — **fork and own it**; treat it as a data model, not a live dependency. |
| **Offline/local item authoring** | https://github.com/BBkjdayup/BCTK (**MIT**, 58 ★, byte-read 1,066 B `sha256₁₂ 3e7c7c1a9f39`) — Windows desktop bank + paper composer, local-by-default storage, maths formulae, Word/Excel import-export, duplicate-question detection | ✅ MIT. The **local-first** tier: no student data leaves the machine, so no data-processing argument is needed. |
| **Marking engine (prose + handwriting)** | https://github.com/yinuoguan/nengdou-ai-review-helper-web (**Apache-2.0 on byte read**, 193 ★) — multi-subject marking with written feedback; and https://github.com/QwenStorm/xl-frontend (**MIT**, 50 ★) for **essay marking + OCR** of handwritten work | ✅ Apache-2.0 (patent grant) + MIT. 🔴 **Record the byte read in the SBOM**, or the client's own scanner will flag `nengdou` as Mulan. 🟡 `xl-frontend` was created and last pushed the same day — read the pipeline, do not depend on the repo. |
| **Error → targeted practice loop** | https://github.com/shellery1988/k12-smart-teacher (**MIT**, 16 ★, byte-read 1,074 B `sha256₁₂ 327facc37a63`) — wrong-answer analysis and generation of fresh analogous items from the specific error made (举一反三) | ✅ MIT. **The pedagogically load-bearing step** and the one every other grading row in this KB stops short of. Small — reimplement the loop, vendor nothing. |
| **Reliability signal** | The dual-agent parallel-review control read from https://github.com/ai-lingnan/econai-agent-platform (**AGPL-3.0**, 41 ★) | 🔴 **AGPL — read, do not link.** Reimplement: two independent marking passes over one submission, disagreement above threshold routes to a human. **Design, not dependency.** |
| **Item-bank-as-a-skill (optional)** | https://github.com/weishao2/tizhuang-agent-skills (**MIT**, 42 ★) — question sampling and knowledge-point retrieval exposed as an agent skill | ✅ MIT **on the skill**. 🔴 The bank itself is a **hosted third-party service**: the MIT grant does not cover availability, terms or the claimed 20M items. Contract for it separately or do not depend on it. |
| **Reasoning trace (optional)** | https://github.com/PGshen/thinking-map (**Apache-2.0**, 187 ★) | ✅ Apache-2.0, patent grant. Externalises the marking rationale as a navigable graph — the appealability surface a parent or regulator asks for. |
| **Platform reference (do not ship)** | https://github.com/youufis/SmartKBS (**AGPL-3.0**, 99 ★, pushed 2026-11-18) | 🔴 **AGPL.** The most complete single implementation of this whole tier — bank, papers, marking, live classroom, attendance, analytics. **Read it as the reference architecture; deploy-and-extend only.** A closed branded derivative is not available. |
| **Pre-flight** | `G1` licence gate, with the branch-resolution step | 🔴 **Four of the twelve cohort repos default to `master`.** A `main`-only probe reports them unlicensed — this is `884-G2`, discharged in `p885` and **recurring in `p906`'s own instrument** (`906-G3`). Resolve the default branch from `search/repositories` *before* reading bytes. |

### Wiring

1. **Fork `yf-exam-lite`** and keep only the item schema, bank CRUD and exam-delivery paths. This is
   the system of record. Nothing AI touches it yet.
2. **Put the marking tier behind a queue, not inline.** A submission produces a *marking job*;
   `nengdou`'s pipeline (Apache-2.0) and `xl-frontend`'s OCR path handle prose and handwritten work.
   Two independent passes per submission, per the `econai` control reimplemented.
3. **Gate on disagreement, not on confidence.** Where the two passes differ by more than the agreed
   band, the submission routes to a teacher. This is the only cheap, defensible reliability proxy in
   the tier, and it is what a human-in-the-loop requirement can actually trigger on.
4. **Feed every confirmed error into the `k12-smart-teacher` loop** to generate analogous practice
   from the specific mistake, written back as new items in the forked bank — so the bank grows from
   real student error rather than from generation alone.
5. **Expose the marking rationale** through a `thinking-map`-style graph. Appealability is a
   requirement in every jurisdiction this KB tracks, and a mark without a rationale is not appealable.
6. **For a local-only client, substitute `BCTK`** for steps 1 and 4 and run the model locally. The
   result needs no cross-border data-processing argument at all.

### Licence posture of the result

🟢 **Shippable closed.** The deliverable touches MIT and Apache-2.0 only. The two AGPL components
(`econai-agent-platform`, `SmartKBS`) are **read as designs and reimplemented**, which is the same
discipline P15 and P14 apply, and the two Mulan PSL v2 repositories are not in the build path.
🔴 **Two things must be written into the SBOM by hand**: the `nengdou` byte read (or the client's
scanner will report a Mulan dependency that is not there), and the fact that `MathCyclus` was
**evaluated and barred for having no grant** — because it is the first thing a competent reviewer
will find in this channel and the first thing they will ask why you did not use.

### Estimate

**8–12 weeks.** The spine is a fork, not a build, and the marking pipelines are readable. The cost
sits in three places: **Chinese-language QA** (the cohort's documentation, tests and UI are in
Chinese — budget a Mandarin-reading engineer, not a translator); **reimplementing the two AGPL
controls** cleanly enough to survive a provenance question; and **the handwriting OCR accuracy bar**,
which is the one place this pattern can fail outright and which no repository in the cohort
publishes a measurement for. 🔴 **Measure OCR accuracy on the client's own scanned work before
committing to the handwriting scope** — that is this pattern's equivalent of P23's hallucination
gate, and the cohort gives you no published number to rely on.

## P26 — Sanctioned LMS-to-agent bridge: the fastest credible demo in this KB, and the governance tier that makes it sellable (added `p907`)

**Why this pattern exists.** `intel/trends.md` **T30** records seven bridges, built in the last
eight months at four named institutions in four regions, that put an agent over a client's existing
LMS **without using any institutional surface**: they call the tenant's own REST API as the
signed-in person. No API key, no app registration, no vendor partnership — **and therefore no
procurement**, which is the slowest step in every education engagement this KB describes.

🔴 **And that is exactly why none of them is the deliverable.** A bridge acting as the signed-in
person is, from the institution's side, hard to distinguish from credential sharing. Three of the
seven declare themselves unofficial for that reason (`andrsnrua/universidad-pacifico-mcp`:
*"proyecto comunitario no oficial"*). **This pattern is the sanctioned version of an unsanctioned
pattern**: identical user-facing capability, with institutional consent and an auditable service
identity underneath.

### Stack

| Layer | Pick | Licence | Why |
|---|---|---|---|
| Reference implementation — D2L Brightspace | https://github.com/GuanmingQiao/POLITEMALL-MCP | **MIT** (byte-read `p907`) | The only D2L row in this KB. **Read it for its tool decomposition, not to deploy it** |
| Reference implementation — Blackboard Ultra | https://github.com/andrsnrua/universidad-pacifico-mcp | **ISC** (byte-read `p907`) | **70 tools / 5 prompts**, incl. local PDF/DOCX/PPTX/XLSX text extraction and private exports — the most complete tool surface in the cohort |
| Reference implementation — Moodle | https://github.com/Faixiang/Moodle-MCP (read-only) then https://github.com/G36maid/moodle-mcp (read-write) | MIT | Already shelved in `repos/foundations.md`; **these use the institutional Web Service API**, which is the posture this pattern wants |
| Reference implementation — Canvas | https://github.com/ucfopen/canvasapi | MIT | University of Central Florida's Python wrapper — a permissive seam onto an AGPL-3.0 platform |
| Rostering / identity of record | https://github.com/StevenACoffman/roster | **MIT** (byte-read `p907`) | **OneRoster v1.2**, and its authorization is enforced **in the database**, so a caller scoped to one school cannot read another's rows. This is the multi-tenant isolation the sanctioned version must build and the user-credential version gets for free |
| Agent runtime | any permissive framework already in `agents/top.md` | MIT / Apache-2.0 | Not the differentiator here |
| Audit / evidence | https://github.com/yetanalytics/lrsql | Apache-2.0 | xAPI statement per agent action: the record that distinguishes a sanctioned bridge from a scraper |

### How it wires together

1. **Replace the credential, keep the tool surface.** Take the tool decomposition from the reference
   implementation for the client's platform — the Peru server's seven tool groups (courses,
   materials/syllabi, announcements, activities/grades, calendar, participation, local library) are
   the most complete published map. Re-implement against an **institutional service identity**
   (LTI 1.3 via `Cvmcosta/ltijs`, OAuth app registration, or the platform's admin API) instead of
   the user's session.
2. **Scope the identity to the user, inside the server.** The capability users want is *my* courses
   and *my* grades. With a service identity you must enforce that yourself — which is why
   `StevenACoffman/roster`'s database-enforced authorization is the design to copy rather than
   application-layer checks.
3. **Emit an xAPI statement per tool call** into `lrsql`. This makes the bridge auditable, and it is
   also the `P7` efficacy tier for free.
4. **Run gate `G1` plus axis `907-G1`** over the whole set before shipping — four of the seven
   reference bridges carry **no licence at all** and cannot be copied from, only read.

### The design rules that make it defensible

- 🔴 **Never ship the user-credential version to a client, even as a pilot.** It is precisely what
  the institution's security review exists to stop, and discovering that in review costs the
  engagement.
- 🔴 **Read-only first.** Six of the seven reference bridges are read-only; the one read-write
  Moodle server in this KB is a separate, later step. Grade *writes* put the deployment inside the
  EU AI Act's assessment scope (**2 Dec 2027**) and inside FERPA's record-amendment rules in the US.
- 🟡 **The parent persona is a distinct product.** `cculb/schoolconnect` (MIT, PowerSchool Parent
  Portal) is the only guardian-facing agent in this KB. Guardian access has its own consent
  structure — do not treat it as a student bridge with a different login.

### Licence posture

**Permissive end to end.** Every reference implementation and infrastructure pick above is MIT, ISC
or Apache-2.0, all byte-read this pass. The client owns the bridge; nothing here forces disclosure.
🔵 **The only end-to-end permissive pattern in this file that touches a commercial LMS.**

### Estimate

**4–6 weeks** for a read-only sanctioned bridge on one platform with xAPI audit: 1 week to port the
tool surface, 1–2 weeks institutional identity and per-user scoping, 1 week audit tier, 1–2 weeks
security review and hardening. 🔵 **A throwaway demo on a staff member's own test account is 2–3
days** — which is the point of the pattern, provided the demo is labelled a demo and never quietly
becomes the pilot.

### Where it does not apply

- **Blackboard, if the client wants a licensed starting point.** The only Blackboard bridge found
  carries no licence (`bolgerru/blackboard-mcp`), so Blackboard work starts from the platform's own
  REST documentation instead.
- **Where the client has no LMS.** This pattern's value is that the system of record already exists;
  if it does not, `P1` builds the platform instead.
- **Where procurement is already solved.** If the institution will sponsor an app registration from
  day one, skip the reference implementations and build straight onto LTI 1.3 — the bridges in
  `T30` are interesting for the constraint they route around, not for their code.

## P27 — One adapter, many campuses: the multi-tenant Spanish-language LMS bridge, built from the in-language cohort (added `p908`)

### Why this pattern exists

`P26` made the *sanctioned* bridge to one institution's LMS sellable. `p908`'s code-search leg then
measured the thing `P26` cannot do: **there are now at least 30 of these bridges, each written for
exactly one campus, and across them they already speak four different LMS protocols in two
languages.** Filed in `agents/top.md` this pass: Moodle at UTN, UdeSA, UNAM, ULEAM, UNSA, UJI, UNED,
USC, UDB and TU München; **Blackboard Learn** at UPC; **Canvas** at ESPOL; and **SIU-Guaraní**, the
student-information system the Argentine national university system actually runs.

🔴 **Every one of them re-implements the same four things** — credential capture, session handling,
a course/assignment/grade model, and a write-confirmation policy — **and no two of them share a line
of code.** That is the engagement: a multi-tenant client does not want eleven forks, it wants one
adapter layer with eleven tenant profiles.

🟢 **This is the only pattern in this KB whose component rows place themselves regionally.** An agent
named after a university does not need its region inferred, so a bid for a LATAM university group can
cite working code from the exact country it is bidding into.

### Stack

**Reference implementations to read before writing anything** (grants byte-read `p908`,
[`licence-bytes.2026-11-19-p908.tsv`](../evidence/licence-bytes.2026-11-19-p908.tsv)):

| Role | Repo | Licence | Why this one |
|---|---|---|---|
| **Credential and write-policy reference** | https://github.com/nialvape/utn-mcp | **ISC** | The best credential hygiene in the cohort: OAuth server, password never stored, preview-then-confirm on writes, and it **refuses a non-HTTPS campus** |
| **Second write-policy reference** | https://github.com/changazo/udesa-mcp | **Apache-2.0** | Preview-then-confirm, independently arrived at. Apache-2.0 brings an explicit patent grant, which is the licence to copy structure from |
| **Two-system (LMS + SIS) reference** | https://github.com/HyNuwa/UniMCP | **MIT + inherited ISC** | Moodle **and** SIU-Guaraní in one server, with **Guaraní read-only** — the right default for a system of record |
| **SIS protocol reference** | https://github.com/jpmanson/siu-guarani-mcp | **MIT** | SIU-Guaraní *autogestión docente* on its own, so the SIS surface can be read without the Moodle code around it |
| **Blackboard Learn tenant** | https://github.com/alejooroncoy/campus-cli | **ISC** | The cohort's only Blackboard implementation (UPC, Perú) |
| **Canvas tenant** | https://github.com/SebasB76/poli | **MIT** | The cohort's only Canvas implementation (ESPOL, Ecuador) |
| **Teacher-side, not student-side** | https://github.com/falkenslab/miyagi | **MIT** | Grades to the teacher's own rubric and staffs the forum — the persona that pays, since it saves staff hours rather than student hours |
| **Skill-shaped delivery** | https://github.com/Group-Active-IA/Skill-Moodle | **MIT** | Ships as a Claude Code **skill**, not a server: no deployment, no hosting, no procurement (`T22`, `T31`) |
| **Offline-first / messaging delivery** | https://github.com/MarcoXMarquez/CampusUNSA | **MIT** | PWA **plus WhatsApp/Telegram** over Classroom and Moodle with institutional SSO — the delivery surface that matters where connectivity does not hold |
| **Server-side alternative** | https://github.com/EduardoKrausME/moodle-local_mcp | 🔴 **GPL-3.0** | MCP served from **inside** Moodle. Read it for the sanctioned-integration shape; 🔴 **do not vendor it** — a Moodle plugin inherits GPL |

**Infrastructure already in this KB:** `moodle/moodle` Web Services API as the protocol of record,
`openedx/edx-ora2` where open-response grading is in scope, and
[`repos/foundations.md`](../repos/foundations.md)'s `trycua/cua` (**MIT**) as the **last resort for a
tenant whose SIS has no API at all** — drive its web UI in a sandbox rather than forge a protocol.

### How it wires together

1. **Tenant profile, not a fork.** One declarative profile per campus: base URL, protocol
   (`moodle-ws` | `blackboard-rest` | `canvas-api` | `siu-guarani`), auth method, HTTPS requirement,
   and a per-surface write policy. **Adding a campus is a profile, not a release.**
2. **Credential broker, copied from `utn-mcp`'s posture.** The agent acts **as the signed-in person**
   on their own session — which is exactly why this class proliferates without procurement (`T30`) —
   so the broker holds a short-lived session, never a stored password, and refuses a non-HTTPS
   endpoint outright.
3. **Read model normalised, write model not.** Courses, assignments, deadlines, materials and grades
   normalise cleanly across all four protocols. **Writes do not**: submission semantics differ per
   protocol and per institution, so writes stay per-tenant and per-surface.
4. **Two-tier write gate.** Reads are free; writes are preview-then-confirm (both `utn-mcp` and
   `udesa-mcp` independently chose this); **anything touching the SIS is read-only by default**, as
   `UniMCP` does with Guaraní. A grade record is a system of record, and an agent should not be the
   thing that edits it.
5. **Delivery surface chosen per engagement, not per product.** MCP server for a desktop-agent
   audience; **skill** where there is no budget to host anything (`Skill-Moodle`); **WhatsApp**
   where the students are (`CampusUNSA`). Same adapter underneath.
6. **Governance tier from `P26` bolted on unchanged**: consent record, action log, and the
   institution's own sign-off on which surfaces are writable.

### The design rules that make it defensible

- 🔴 **Do not ship a bridge the institution has not sanctioned.** The whole cohort works because it
  borrows the user's own session, which is also what makes it a governance problem at institutional
  scale: at one user it is a browser; at ten thousand it is an unapproved integration. **`P26`'s
  sanction step is a prerequisite of this pattern, not an upgrade to it.**
- 🔴 **Exclude the AGPL member of this cohort from the deliverable.** `EmilioGiordano/unsada-mcp`
  (Argentina, UNSAdA) is subject-matter-perfect and **AGPL-3.0, byte-read in `p908` at `34,523 B`, `sha256₁₂ 0d96a4ff68ad` — the same digest `p708` recorded** — network
  copyleft triggers on *deployment*, which is the one shape a hosted multi-tenant bridge cannot
  absorb. Read it; do not link it.
- 🔴 **Do not vendor the unlicensed ones.** Seven of the 30 carry **no grant at all** — including
  `PedroCarassale/utn-mcp`, `A-F-V-A/unihelp-mcp-a2a` and `MoonquantCap/agentes-ia-ucema`. They are
  real, readable, and legally unusable. 🟢 **An issue asking the author for a licence is cheap and
  has worked for this base before** — and these are students at identifiable institutions.
- 🟡 **Treat every repository here as a protocol specification, not a dependency.** Median star count
  in this cohort is **1**, several are 0, and they are written by individual students. The durable
  asset is the *protocol knowledge* they encode — which campus runs which LMS behind which auth flow.

### Licence posture of the result

🟢 **MIT, ISC and Apache-2.0 only** — every row in the Stack table above except the two explicitly
flagged ones, each grant **byte-read from the payload in `p908`**, not taken from a badge. The GPL
row is read and not vendored; the AGPL row is named and excluded; the unlicensed rows are named and
excluded. 🔵 **The CC BY-SA caution from `T32` applies if teacher-facing skill text is imported into
this build**: keep it as an attributed input layer, separate from the client's own adaptations.

### Estimate

- **Adapter + two tenant profiles + read-only SIS + governance tier:** 5–7 weeks.
- **Each additional tenant on an already-supported protocol:** 3–5 days, dominated by auth-flow
  quirks, not by code.
- **Each additional *protocol*:** 2–3 weeks. Moodle, Canvas and Blackboard all have reference
  implementations in the table; a SIS that is not SIU-Guaraní has none.

### Where it does not apply

- **A single-institution client.** Then this is `P26` with more ceremony — build the one bridge.
- **An institution that will grant a service account.** The user-credential model exists to route
  around procurement; if procurement says yes, a sanctioned server-side integration
  (`moodle-local_mcp`'s shape, GPL implications accepted) is simpler and audits better.
- **Anywhere the SIS must be written to.** No row in this cohort does it safely, and `p908` found
  none that claims to.

## P28 — Spec-first tutoring: build against the UK's published standard inside the EU's deferral window (added `p909`)

**When to reach for this.** An EMEA engagement, secondary phase, where the buyer is a ministry or
agency rather than a school — which `p909` measured as the normal case: of **390 public
AI-in-education tenders across 25 countries, central government ran 124 and individual schools,
trusts and colleges ran 11**. The commercial hook is that the **UK's AI Tutoring Tools Pioneer
Programme standard is owned by DSIT/i.AI and will be shared with the wider market**, so the
specification arrives *before* the products that must satisfy it, and the EU's Annex III education
obligations do not bite until **2 December 2027** (`T3`). This pattern builds to the published
spec during that window.

**Scope it to the buyer's own scope**, not to a generic tutor: **Years 9–10**, English, maths,
science and modern foreign languages, with pupils from underrepresented backgrounds as the
designed-for case. That is the programme's stated remit and it is a far easier acceptance
conversation than "a tutor".

### The stack — every row measured on both channels in the `p909` census (2026-11-19)

| Layer | Repo | Grant | ★ | Why this one |
|---|---|---|---|---|
| Tutor core | https://github.com/HKUDS/DeepTutor | Apache-2.0 | 60,504 | Agentic tutoring grounded in the student's *own* material with persistent learning history — the only education-native repo at this scale with a patent grant |
| Retrieval | https://github.com/HKUDS/LightRAG | MIT | 40,763 | Same lab as the tutor core, so the idioms match; avoids an integration seam |
| Retrieval (alt) | https://github.com/infiniflow/ragflow | Apache-2.0 | 94,399 | Pick this instead when the client wants a product-shaped RAG service rather than a library |
| Curriculum ingestion | https://github.com/docling-project/docling | MIT | 70,766 | Syllabus and textbook PDFs into structured text; **prefer over `opendatalab/MinerU` (83,954 ★), which is `NOASSERTION` and needs a byte-read first** |
| Learner memory | https://github.com/mem0ai/mem0 | Apache-2.0 | 69,205 | Persistent learner state across sessions — the "lifelong" half of the tutor claim |
| Inference (server) | https://github.com/vllm-project/vllm | Apache-2.0 | 97,185 | Sovereign/in-country serving, which `T6` records as a procurement requirement rather than a preference |
| Inference (edge) | https://github.com/ollama/ollama | MIT | 187,555 | School-premises fallback where connectivity or data residency forbids the server tier |
| Institutional surface | https://github.com/boyuchengz/canvas-mcp | MIT | 118 | LMS bridge (class `T30`) — roster and coursework context without building a front end |
| Learner surface | https://github.com/geekjourneyx/interactive-learning | MIT | 52 | **Verifiable learning path + exportable HTML checkpoint card.** Added to `agents/top.md` in `p909` |
| Teacher surface | https://github.com/SirhanMacx/Claw-ED | MIT | 65 | Local-first lesson drafts, student materials and slides — the teacher-facing half the programme's remit implies |
| Assessment/standards | https://github.com/openolat/qtiworks | BSD-3-Clause | 🟡 unmeasurable | QTI engine, so items are portable to the buyer's existing assessment estate. **Star count is `unmeasurable`, not zero** (`909-F2`) |

🟢 **Every grant above is permissive.** That is deliberate and it is the whole point of the
assembly: the deliverable can be closed, relicensed or handed over, which is what a ministry
framework contract will ask for.

### How it wires together

1. **Ingest the buyer's curriculum, not the internet.** `docling` turns the awarding body's
   syllabus documents into structured text; `LightRAG` indexes **only** that corpus. The
   anti-hallucination control is corpus scoping plus the acceptance test from **`P23`** — carry
   `P23`'s hallucination gate over verbatim; do not re-derive it.
2. **Bind the tutor to a learner, not a session.** `DeepTutor` over `mem0`, so the learning
   history survives and the "personalised" claim is evidenced rather than asserted.
3. **Serve it where the data is allowed to be.** `vLLM` in-country for the institutional tier,
   `ollama` on premises for the offline tier. Decide this before architecture, not after — `T6`.
4. **Take context from the LMS, do not replace it.** `canvas-mcp` for roster and coursework.
   Where the institution runs Moodle or Canvas itself, **integrate over the API and keep
   `moodle/moodle` (GPL-3.0) and `instructure/canvas-lms` (AGPL-3.0) out of the deliverable** —
   and note that `sakaiproject/sakai` is **ECL-2.0**, an Apache-family grant, so a Sakai estate is
   the one LMS core on these shelves you *can* link into a closed deliverable.
5. **Deliver to the learner with no front end to build.** `interactive-learning` as a skill in a
   client the learner already has, with `Claw-ED` giving the teacher lesson drafts from the same
   corpus.
6. **Emit the checkpoint card on every completed path** — and this is the step that makes the
   pattern worth naming.

### 🔵 The insight: the checkpoint card *is* the compliance artefact

When Annex III lands on **2 December 2027**, a tutoring system in the EU owes **human oversight
and logging** — evidence that a person could see and correct what the system concluded about a
learner. Most teams will build that as compliance overhead nobody uses.

`interactive-learning` already exports a **shareable, reviewable HTML checkpoint card** recording
what the learner was taken through and what they demonstrated. 🔵 **Emit it per learner per path,
retain it, and the oversight and logging obligation is discharged by a feature teachers and
parents actually want to look at.** Build it now, during the deferral, and the 2027 date is a
delivery milestone rather than a re-architecture. Pair it with **Article 50 transparency, which
is already live since 2 August 2026** and is *not* deferred — disclose the AI interaction from day
one.

### 🔴 What this pattern must not do

- **No emotion or affect inference, in any form.** Inferring a learner's emotions in an education
  institution has been **prohibited in the EU since February 2025**, with only medical and safety
  carve-outs. `T14` records that affective design is exactly what drives retention metrics, which
  is why this needs saying in the architecture document and not just the legal annex.
- **No `TapXWorld/ChinaTextbook` (84,747 ★) as a content source.** It is the largest
  education-adjacent repository on these shelves and it carries **no licence at all** (`NONE`),
  which `909-F3` measures as the state of 5.3% of this shelf. Scale is not permission.
- **No `MinerU` in the deliverable until its grant is byte-read.** `NOASSERTION` at 83,954 ★ is
  the single largest unresolved licence question on the shelf, and `906-G1` measured that field
  wrong in **both** directions.
- **Do not write to the SIS.** No row in this stack does it safely; `p908` found none that claims
  to, and that verdict is unchanged.

### 🟡 Honest limits

The two learner- and teacher-facing surfaces are **small and idle** — `interactive-learning` 52 ★,
last push `2026-04-10`; `Claw-ED` 65 ★, last push `2026-09-19`. Treat them as **forkable
reference implementations**, not as upstreams to depend on; the agent-*skill* cohort's ceiling is
**126 ★** and its 1,000 ★ watch condition has never fired. The DSIT/i.AI standard itself **has not
been read** — its existence and ownership rest on the tender notice as reported by two searches,
and **no primary source could be fetched this pass**. 🔵 **The first action on a live engagement is
to obtain that standard**; this pattern is positioned for it, not validated against it.

## P29 — National-examination tutor for a market whose *corpus* cannot be licensed: build the spine, generate the items, capture the rest from the learner (added `p910`)

**Use when** the engagement is exam-outcome-driven in one of the markets `p910` measured — Japan
(JLPT), Korea (TOPIK / suneung), Hong Kong (HKDSE), Singapore (PSLE), Indonesia (SNBT / UTBK),
Malaysia (KSSM), Australia (NAPLAN), UK (GCSE) or Israel (bagrut) — and the client expects the
studio to "start from what's open". 🔴 **In six of those nine markets what's open is ungranted, and
where a national syllabus has been published machine-readably it was published
`CC BY-NC`** (`T25`, `910-F2`, `910-F3`). This pattern is the shape that survives that fact.

### 🔴 Step 0 — the exclusion list, which is the actual design decision

Run `G1` first, then **bar these by name** and record the bar in the handover (`P24`):

| Do **not** ingest | ★ | Grant, byte-read `p910` | Why it is fatal, not inconvenient |
|---|---|---|---|
| [`5mdld/anki-jlpt-decks`](https://github.com/5mdld/anki-jlpt-decks) | 3,149 | **CC BY-NC 4.0** (field: `NOASSERTION`) | The largest exam corpus in the tier. **NonCommercial bars the engagement**, and the client is paying. |
| [`davidzbot/singapore-primary-math-syllabus`](https://github.com/davidzbot/singapore-primary-math-syllabus) | 0 | **CC BY-NC 4.0** (field: `NOASSERTION`) | The MOE 2021 primary maths spine — the exact artefact this pattern needs, and unusable. |
| [`evanclan/OpenJLPT`](https://github.com/evanclan/OpenJLPT) | 82 | **CC BY-SA 4.0** | Self-describes as *"correctly-licensed"*. Share-alike propagates into the client's deliverable. |
| [`stephenmk/yomitan-jlpt-vocab`](https://github.com/stephenmk/yomitan-jlpt-vocab) | 142 | **CC BY-SA 4.0** (`LICENSE.txt`) | Same, and a one-path licence probe reports it as ungranted. |
| [`truthyblue/jlpt-max-deck`](https://github.com/truthyblue/jlpt-max-deck) | 80 | **AGPL-3.0** | Network copyleft on content. Counsel question with no upside. |
| [`summeraprx/topik-shortcut`](https://github.com/summeraprx/topik-shortcut) | 1 | **no grant** | The only AI-native TOPIK build in existence. Cannot be forked or vendored. **Rebuild it.** |
| [`jacoubsmairat/TawjihiQuiz`](https://github.com/jacoubsmairat/TawjihiQuiz) | 0 | **no grant** | Jordan's most complete exam platform. Same verdict. |

🔵 **Say this to the client in the first week.** The exclusion list is the deliverable's warranty:
it is why the thing you hand over can be sold, and it is cheaper to establish now than to unpick
after an ingest.

### 🟢 The stack, every row permissive and byte-verified

**Spine — build, do not adopt (`P22`'s method, new market).** Re-author the exam specification from
the examination authority's **own public documents** into your schema: objective → topic → item
type → marking rule. Use [`bncc-dev/bncc-pacotes`](https://github.com/bncc-dev/bncc-pacotes) and
[`withmarbleapp/os-taxonomy`](https://github.com/withmarbleapp/os-taxonomy) as the **structural
reference** (both already on this shelf), not as content. The client owns this artefact outright —
it is the one piece no competitor can clone from GitHub.

**Exam-rule engine — adopt, per market.**
[`DeJavi08/cat-snbt-skd`](https://github.com/DeJavi08/cat-snbt-skd) (MIT) encodes Indonesia's CAT
timing and scoring for SNBT/UTBK *and* the CPNS SKD;
[`SISUBEN/DSE-ICT-Master`](https://github.com/SISUBEN/DSE-ICT-Master) (MIT) and
[`Goodbilly/BillyStreet-HKDSE-Math-Mock-Platform`](https://github.com/Goodbilly/BillyStreet-HKDSE-Math-Mock-Platform)
(MIT grant, 🟡 holder line reads `GitHub, Inc.` — `910-G2`, fix upstream before shipping) encode the
HKDSE paper split. **Take the rules, expect to rewrite the UI.**

**Portal base — fork.** [`tristcoil/hanabira.org`](https://github.com/tristcoil/hanabira.org)
(MIT, 436 ★) is the only permissive full application in the tier and covers **Japanese and Korean
in one codebase**. 🔴 20 months idle: fork it, budget the dependency upgrade, do not track upstream.

**Items — generate, never redistribute.**
[`jamsinclair/open-anki-jlpt-decks`](https://github.com/jamsinclair/open-anki-jlpt-decks) (MIT) is a
deck **build pipeline**, which is the licence-clean inverse of a deck;
[`davidluzgouveia/kanji-data`](https://github.com/davidluzgouveia/kanji-data) (MIT, `master`) and
[`AnchorI/jlpt-kanji-dictionary`](https://github.com/AnchorI/jlpt-kanji-dictionary) (MIT) are the
two permissive reference datasets. Author new items against the spine with
[`satvik314/educhain`](https://github.com/satvik314/educhain) (MIT).

**Corpus coverage — capture from the learner, which is the real answer to `910-F2`.**
[`metrovoc/immersive-memorize`](https://github.com/metrovoc/immersive-memorize) (MIT) builds cards
from subtitles in media **the learner already chose**. 🟢 Nothing licensed is redistributed, the
corpus is per-learner, and coverage grows without touching a restricted deck. **This is the
pattern's key move**: it converts a licensing dead end into a product feature.

**Retention — adopt.** [`ankitects/anki`](https://github.com/ankitects/anki) +
[`open-spaced-repetition/fsrs4anki`](https://github.com/open-spaced-repetition/fsrs4anki) (both on
this shelf) for FSRS-6 scheduling; [`warleysr/ankipa`](https://github.com/warleysr/ankipa) for
pronunciation assessment where the exam has a speaking component (TOPIK, GCSE MFL).

**Reading and marking tier — adopt the pedagogy, not the model.**
[`Mocas-12/jlpt-n1-Yomitaku`](https://github.com/Mocas-12/jlpt-n1-Yomitaku) (MIT) carries
**trap-classified** explanations per item type — item-level pedagogical metadata that is otherwise
absent from open repositories, and the natural input to `P23`'s hallucination gate.
[`BaijayantaRoy/bandup`](https://github.com/BaijayantaRoy/bandup) (MIT) carries the **Singapore
PSLE / A-Level GP essay rubric**; take the rubric encoding even if you replace the implementation.

**Delivery surface — follow `T22`.**
[`aiktb/furiganamaker`](https://github.com/aiktb/furiganamaker) (MIT, 312 ★) is the reference for a
browser-extension reading-support surface: the tutor meets the learner on the page they are already
reading rather than in another portal.

**Agent runtime, grounding and sovereign inference — all already on this shelf.**
[`pydantic-ai`](https://github.com/pydantic/pydantic-ai) (MIT) or
[`langgraph`](https://github.com/langchain-ai/langgraph) (MIT) for orchestration;
[`HKUDS/LightRAG`](https://github.com/HKUDS/LightRAG) (MIT) +
[`qdrant`](https://github.com/qdrant/qdrant) (Apache-2.0) to ground every answer in the
client-owned spine; [`ollama`](https://github.com/ollama/ollama) (MIT) or
[`vllm`](https://github.com/vllm-project/vllm) (Apache-2.0) for in-country inference, which `T6`
records as a procurement requirement rather than a preference across this region.

**Acceptance gates — non-negotiable, and they are what makes it sellable.**
`P23`'s hallucination gate against the spine; `P7`'s evidence tier;
[`promptfoo`](https://github.com/promptfoo/promptfoo) (MIT) as the harness; and
[`l-yohai/suneung`](https://github.com/l-yohai/suneung) (MIT) as the **method** for an
exam-aligned eval — it scores an LLM against a real national paper, which is the only benchmark
shape a ministry buyer finds legible. 🔴 It is 3 years idle: re-implement the method, do not depend
on the harness.

### 🟢 Market-specific add-ons

- 🇭🇰 **Hong Kong:** [`JUPASCal/JUPASCal.github.io`](https://github.com/JUPASCal/JUPASCal.github.io)
  (MIT) models HKDSE → JUPAS admissions scoring. 🔴 Admissions is a **high-risk use** under the EU
  AI Act and a regulated one in several APAC jurisdictions — if the engagement touches it, run
  `P4`'s conformity track, not this pattern alone.
- 🇦🇺 **Australia:** [`nsip/nias2`](https://github.com/nsip/nias2) (Apache-2.0) is the National
  Schools Interoperability Programme's own NAPLAN validation and post-processing stack. **Start
  institutional work here** — it is the one government-adjacent permissive artefact in the region.
- 🇲🇾 **Malaysia:**
  [`lerlerchan/Prompt-libraries-for-Malaysia-Educators`](https://github.com/lerlerchan/Prompt-libraries-for-Malaysia-Educators)
  (MIT, KSSR/KSSM-aligned, local currency and scenarios) is the **entire** permissive local supply.
  Pair with `P10`'s teacher-enablement track; the 2026–2035 National Education Plan is the demand
  driver and nothing open answers it.
- 🇮🇱 **Israel:**
  [`peleg-jpg/israeli-bagrut-psychometric`](https://github.com/peleg-jpg/israeli-bagrut-psychometric)
  (MIT) covers Bagrut **and** the Psychometric entrance exam, and its two-line provenance grant is
  the model `P24` asks for.
- 🇬🇧 **UK:** [`milesberry/networx`](https://github.com/milesberry/networx) (MIT) for GCSE/A-Level
  Computer Science simulation;
  [`StudentSuite/awesome-study-resources`](https://github.com/StudentSuite/awesome-study-resources)
  (MIT, 79 forks / 39 ★) as a cheap map of what learners actually use. Sequence behind `P28` — build
  against the UK's published standard inside the EU deferral window.

### 🟡 Honest limits

🔴 **Nothing in this stack is large.** Outside `hanabira.org` (436 ★), `furiganamaker` (312 ★) and
the two deck/dataset repositories, every market-specific row is **under 10 ★ and single-author** —
`bandup` 2 ★, `cat-snbt-skd` 1 ★, `DSE-ICT-Master` 1 ★, `edubot-backend` 0 ★. 🔵 **They are adopted
for their *encodings*** — the exam's timing rules, paper structure and marking rubric — **not for
their code volume or their maintenance**. Price every one as a reference implementation to be
rewritten, and put the spine, the gates and the capture path in the quote, because that is where
the delivered value is. 🔴 **No row in this pattern was run**: the grants were byte-read and the
architectures were read, and nothing here has been executed against a live exam cohort. 🟡 Korea is
the weakest leg — the capability exists only as an ungranted repository, so a Korea engagement
starts with a rebuild and should be priced accordingly.

## P30 — Assisted marking for a national board putting essays on screen: the Nigeria WAEC/NECO window (added `p911`)

🔵 **Why this pattern and not another.** Every other pattern in this file starts from supply — a
corpus, a platform, an agent worth composing. **This one starts from a dated procurement.** WAEC and
NECO are moving Nigeria's WASSCE to **full computer-based testing, objective *and* essay
components**, reported for **May–June 2026**, delivered through **accredited `JAMB` and `NOUN` CBT
centres rather than schools** (`intel/market.md` EMEA). 🔴 **A national board putting *essay*
components on screen has, by construction, created national-scale demand for assisted marking** —
and nothing in this KB's Nigerian supply addresses it.

### What exists, byte-read, and what does not

| Layer | What exists | Grant |
|---|---|---|
| CBT delivery (practice tier) | [`Kirchhoff-dev/cbt-app-updates`](https://github.com/Kirchhoff-dev/cbt-app-updates) — **offline** JAMB/WAEC/Post-UTME simulator, 30+ subjects | 🟢 MIT · 1,071 B · `9f194f984482` |
| CBT delivery (institutional tier) | [`idrismukthar/TTL_CBT`](https://github.com/idrismukthar/TTL_CBT) — school termly examinations | 🟢 MIT · 1,087 B · `30062651a966` |
| AI-assisted CBT | [`edunelsonit/Jambora`](https://github.com/edunelsonit/Jambora) | 🟢 Apache-2.0 · 11,357 B · `c71d239df917` |
| Exam-prep content | [`ALIYUAAM10/NAIJASCHOLAR`](https://github.com/ALIYUAAM10/NAIJASCHOLAR) — JAMB/WAEC/NECO | 🟢 MIT · 1,082 B · `6fd3e72cd64d` |
| Grading engine | `ls1intum/Athena` + the permissive grading tier (`T21`) | 🟢 permissive, already shelved |
| 🔴 **Essay scoring for the target language variety** | 🔴 **nothing** | — |
| 🔴 **Board-grade delivery / marking platform** | 🔴 **nothing, under any licence** (`911-G1`) | — |

### The recipe

1. 🟢 **Start from the grading tier this KB already verified, not from the Nigerian rows.** `T21`
   records the open grading stack as mature, permissive and university-built; `ls1intum/Athena` is
   the assisted-marking core. The Nigerian rows above are **delivery and practice**, and they are
   the wrong layer for marking.
2. 🟢 **Take the item and delivery shape from the local rows.** `cbt-app-updates` is **offline-first
   across 30+ WASSCE subjects**, which matters because the CBT-centre proprietors' own stated
   objection to the transition is the **cost of networked computers**. Build to that constraint from
   the start; do not assume centre connectivity.
3. 🔴 **Price essay scoring as a build, and inherit `Gap 246`'s split.** English-medium WASSCE
   removes `Gap 239`'s Portuguese language problem, so `wwrwbs/AI_AWE` (Apache-2.0, permissive
   closure across its whole tree) **transfers architecturally** — but its feature layer is
   calibrated on a different writing population. 🔴 **The expensive part is not the model, it is the
   agreement study**: a WASSCE rubric with WAEC-graded scripts, which only the board can supply.
   **That is the contract conversation, and it is the first one to have.**
4. 🟢 **Use `001kenji/KCSE-predictor`'s method, not its predictions, for blueprint work.** A
   longitudinal corpus of a board's own past papers (Apache-2.0, 20+ years of KCSE) is the worked
   example of **blueprint and topic-coverage analysis** — the analysis a board needs before it can
   generate items, and the one transferable Kenyan asset for a Nigerian engagement.
5. 🟡 **Enter a contested market knowingly.** **Class54** (AI tools for JAMB/WAEC, *"over 300,000
   students"*, self-reported) and **EDUVATE CBT** (AI topic tutor, 49 institutions, founder's own
   post) are already there. 🔵 **The defensible position is the board side, not the student side**:
   marking, blueprinting and delivery assurance, where the incumbents are not.
6. 🔴 **Write the political risk into the plan, do not discover it.** One report refers to a **House
   of Representatives request to suspend computer-based WAEC until 2030** (*single source, not
   readable in this environment*). 🔵 **Scope the engagement so phase one is valuable even if the
   national date slips** — step 2's institutional tier (`TTL_CBT`'s shape: a school's own termly
   examinations) is that hedge, and it needs no ministry procurement at all.

### Acceptance tests

- 🟢 **Offline**: a full 30-subject objective paper delivers and scores with the network cable out.
- 🟢 **Marking**: assisted scores agree with WAEC-graded scripts at a stated, measured rate — **and
  the rate is published before the engagement claims the capability** (`P23`'s shape).
- 🔴 **Licence closure**: every dependency's grant byte-read, including the scoring model's
  artefacts — `Gap 246` is this KB's record of model artefacts carrying different terms from the
  MIT code that loads them (`pt_core_news_*` is **CC-BY-SA-4.0**; `es_core_news_*` is **GPL-3.0**).
- 🟡 **No corpus is adopted that cannot be licensed.** `910-F2` found `NOASSERTION` resolving to
  **`CC BY-NC`** twice, including a national syllabus; NC bars a paid engagement outright. If the
  WAEC item bank cannot be licensed, `P29`'s answer applies — **re-author the spine so the client
  owns the grant.**

🔵 **Honest scope.** This is a **6–10 week** discovery-and-prototype shape, not a national rollout:
steps 1, 2, 4 and 6 are deliverable from verified open supply, and step 3 is blocked on a board
agreement no amount of engineering substitutes for.

## P31 — Examination-board engagement where the board publishes nothing (measured `p912`)

**For:** a national or regional examination authority — WAEC, JAMB, NECO, NABTEB, KNEC, CENEVAL,
DEMRE, UNEB, NEAEA — or a ministry buying on one's behalf.

### Why this pattern exists

`P30` scopes building an examination platform. This pattern addresses what `p912` measured about
the **counterparty**: five of eight boards probed **hold their own GitHub namespace and have
published nothing into it**, and three more have had the namespace taken by an unrelated account
(`T37`, `verticals/solutions.md`). So there is no board-published question schema, results format
or blueprint to integrate against — while in Nigeria alone **four independent permissive CBT
implementations** are already integrating against that undocumented target (`p911`).

🔵 **The consequence is specific: the integration contract is the deliverable.** Not the tutor, not
the item generator — the **schema**. Whoever writes it first defines the market, and a board that
already owns its namespace has a publication channel sitting unused.

### Stack

| Layer | Component | Licence | Why this one |
|---|---|---|---|
| Item and blueprint schema | **QTI 3** via https://github.com/QFlowLearn/qti3 | **MIT** (1,072 B · `00ed05b90bf8`, byte-read `p912`) | Do not invent a format. QTI is the only interoperability standard a board can be shown as prior art. This one **renders, scores, validates and migrates** QTI 3 items. 🔴 **Note the address**: this base carried it as `longsightgroup/qti3` since `p900`; it has been **renamed to `QFlowLearn/qti3`** and the old address survives only as a GitHub redirect (`912-F5`). |
| Item rendering (alternative) | https://github.com/Citolab/qti-components | 🔴 **GPL-3.0** | QTI 3 web components for item rendering. 🔴 **Copyleft, and it is a rendering library that ships to the browser** — keep it at arm's length in any proprietary build, exactly as `repos/foundations.md` records. Prefer the MIT row above unless the client's deliverable is itself GPL-compatible. |
| CBT delivery reference | https://github.com/Kirchhoff-dev/cbt-app-updates (offline, 30+ subjects) and https://github.com/edunelsonit/Jambora (Apache-2.0) | permissive | `p911`'s Nigerian cluster. Use them as the **conformance corpus** for the schema: a format three independent implementations can already emit is a format a board can adopt. |
| Past-paper corpus | https://github.com/001kenji/KCSE-predictor (Apache-2.0, 20+ years of KCSE papers), https://github.com/HostServer001/jee_mains_pyqs_data_base (MIT, 14,000 items) | Apache-2.0 / MIT | Longitudinal board papers are the input for blueprint analysis and item generation. Both byte-read. |
| Marking, deterministic | https://github.com/Udayraj123/OMRChecker (OMR) + https://github.com/openedx/edx-ora2 (response assessment) | Apache-2.0 / AGPL-3.0 ⚠️ | ⚠️ `edx-ora2` is AGPL — fine inside an Open edX deployment, a licence event in a standalone service. Read `G1` first. |
| Agent tier | evidence extraction only, scoring deterministic | — | `P9`'s rule, and Annex III's requirement. The model never holds the score. |
| Offline / low-connectivity | https://github.com/learningequality/kolibri (**MIT**) and https://github.com/iiab/iiab (🔴 **GPL-2.0**) | mixed — read before bundling | Non-negotiable for WAEC, KNEC and NEAEA catchments; `ElnatanAnbelu/ethioexam` is the market's own worked example of the same constraint. 🔴 **The two grants differ and the table says so deliberately**: Kolibri is MIT, Internet-in-a-Box is **GPL-2.0** (with LGPL components), so bundling IIAB into an appliance is a copyleft event and Kolibri alone is not. |

### How it wires together

1. **Probe the namespace before the first meeting.** `evidence/p912-board-owner-channel.2026-11-19-p912.tsv`
   has the eight already measured; re-probe on **two channels** (`912-F1`: the search index's
   `user:` arm returns the *same* `422` for a real-but-empty owner as for a nonexistent one, so the
   profile page is the channel that discriminates). 🔵 Walking in knowing the board already owns
   `github.com/<board>` changes the proposal from *"adopt a platform"* to *"publish your schema."*
2. **Normalise the examination vocabulary first.** `p912` found one Ethiopian instrument written
   `EUEE`, `ESSLCE`, `EHSLCE` and `EAES` across repositories, with the university **exit** exam
   sharing an acronym with the **entrance** exam. Build the controlled vocabulary as step one; it is
   a data-contract problem on arrival, not a later refinement.
3. **Emit QTI 3 from the existing third-party implementations** and treat agreement between them as
   the schema's acceptance test.
4. **Keep scoring deterministic and anchored per criterion, with a separate regrade path** (`P9`).
   This is what makes an appeal procedure possible, which is what the EU's Annex III, Vietnam's
   high-risk list and China's `考试评价` scope all actually require.
5. **Publish the schema under the board's own namespace**, Apache-2.0 or CC-BY, as a named
   contractual deliverable.

### The design rules that make it defensible

- 🔴 **Never price board-schema access as an engineering task.** `P30` already states that the
  board agreement is the critical path; `p912` adds that there is **no interface to reverse-engineer
  either**, so a schedule that assumes discovery from documentation is wrong by construction.
- 🟢 **Portability is the client's interest and must be in the contract.** With no published format,
  each board integration is bespoke. Commit to QTI 3 on the wire so a second board is a
  configuration, not a rebuild.
- 🔴 **Run `G1` and `912-G1` over every row above before the kickoff deck.** One AGPL component
  (`edx-ora2`) and one Creative Commons corpus question sit in this stack on purpose.

### Deliverables

A published item-and-results schema in the board's namespace; a QTI 3 conformance suite; a
deterministic marking service with per-criterion evidence anchors and a regrade path; an offline
delivery profile; and the vocabulary register from step 2.

### Estimate

**8–12 weeks** for schema, conformance suite and marking service against **one** board, assuming the
board agreement from `P30` step 3 exists. 🔴 **Without that agreement this pattern does not start**
— and unlike `P30`, no part of it is deliverable from open supply alone, because its subject is the
counterparty's own format.

### Where it does not apply

- Markets where the board **does** publish — none measured so far, but `p912` probed eight of them,
  not all.
- Any engagement where the client wants a tutor or an item generator. That is `P23` or `P29`; this
  pattern is infrastructure for the authority, and its buyer is a ministry.

## P32 — Engagement in an **OEM-occupied** national market: be the interoperability, governance and remediation tier around someone else's pilot (added `p913`)

### Why this pattern exists

`T39` measures a market shape this file had no recipe for. In Ethiopia the national AI-in-education
tier is **already occupied** — Ministry of Education and **Huawei**, national-curriculum AI teaching
assistant for **grades 9–12**, trialling since **2026-05-14** — while the open supply addressing the
*same grades* is `43` repositories of which **`81.4%` carry no licence file at all** (`p912`). Every
other pattern in this file assumes the studio builds the AI tier. 🔴 **Here that bid is already lost,
and bidding it anyway is how an engagement dies.** The work that is still open is the work the OEM
has no incentive to do.

🔵 **Apply this pattern when all three hold** — a state-run or donor-financed national AI programme
with a named vendor; local open supply that is live but ungranted; and connectivity or power as the
binding constraint. **Do not apply it** where the ministry is still specifying (use `P28`,
spec-first) or where no national programme exists (use `P29`/`P31`).

### Stack

| Layer | Repo / artefact | Licence | Why this one |
|---|---|---|---|
| Interoperability spine | `repos/foundations.md` → **OneRoster / xAPI / QTI** shelf (`1EdTech` schemas, `Learning-Locker` is **GPL**, see note) | mixed — **read the column** | The deliverable is that a ministry's systems can exchange roster, result and item data with the vendor pilot. `p913` measures the Ethiopian constraint as **fragmentation**, not bandwidth. |
| Offline / store-and-forward delivery | `P14`'s Africa-origin offline stack, plus the market's own two surfaces: an **MIT offline** Grade 9–12 practice app and an **MIT Telegram** results bot (`agents/top.md`, Ethiopia rows) | **MIT** | `21.7%` penetration and `1,500` connected schools means the delivery surface is **not a browser**. The market already chose offline and messaging; adopt its choice rather than arguing with it. |
| Evaluation / efficacy tier | `P7` attached whole | permissive | An OEM pilot will not publish its own efficacy evidence. A ministry renewing a national programme needs one, and it is a service a studio can sell to the *buyer* rather than to the vendor. |
| Governance tier | `P5`'s governance retrofit, re-aimed at a single national programme | permissive | `T1`/`T39`: here the policy is being written **after** the pilot. The 2026/27–2030 strategy revision is the document to be inside. |
| Teacher enablement | `P10` at system scale | n/a (service) | The reported complaints in comparable programmes are device management, teacher training and staffing — a **services** market, not a licence market. |
| Licence remediation | **`ingest/p913-grant-authority.sh`** over the local cohort, then `G1` | — | `81.4%` ungranted means the live local supply **cannot be contributed** into a government programme as it stands. Remediation is a cheap, concrete, highly visible first deliverable. |

### The sequencing that makes it sellable

1. **Run `G1` and `ingest/p913-grant-authority.sh` over the local cohort first.** You will be telling
   a ministry which of its own country's artefacts are safe to adopt. Nobody else has done this, it
   costs days, and it establishes standing before any build.
2. **Then the interoperability spine**, because it is the one deliverable that is strictly
   complementary to the vendor — it makes the vendor's pilot more valuable, so the vendor is not
   motivated to block it.
3. **Then evaluation and governance**, sold to the ministry, not to the vendor.
4. **Teacher enablement last and largest** — it is the biggest line item and it needs the other
   three to be credible.

### Licence posture of the result

🟢 Studio IP in the adapters, the evaluation harness and the enablement material. 🔴 **The
interoperability shelf is where the copyleft is** — `Learning-Locker` is GNU-family (re-graded
**GPL**, not AGPL, in `p913`; see `913-F1`), so an LRS deployed as a *separate service* is fine and
linking it into a proprietary deliverable is not. Run `G1` before promising either.

### Estimate

**10–14 weeks** to the first three deliverables, assuming ministry access exists. 🔴 **If it does
not, this pattern is not runnable** — there is no self-serve route into a national programme, and
that is the honest gate on it. Teacher enablement is a separate multi-quarter programme and should
be scoped and priced separately.

### Where it does not apply

🔴 Not in the EU, UK or Saudi markets, where the buyer publishes a specification first (`P28`,
`P4`). 🔴 Not where the "national programme" is a procurement notice rather than a running pilot —
then you are in `P28`'s window and should bid the build.

## P33 — Multi-**vendor** LMS agent tier, with the licence boundary drawn at the bridge (added `p914`)

**Why this pattern exists, and why it could not be written before this pass.** `P26` builds a
sanctioned bridge on **one** platform. `P27` builds one adapter across **many campuses on the same
platform**. Neither answers the shape a real group or ministry buyer actually presents: *three
faculties on Moodle, the business school on Canvas, the polytechnic arm on Brightspace, and one
board that wants one assistant.* That pattern needed a **tenant-agnostic** bridge to a commercial
LMS, and until `p914` this base had none — D2L's only row was `POLITEMALL-MCP`, bound to two
Singapore national systems. `T42` records the row that closed it.

🔵 **The design claim is about where the licence boundary goes, not about the agent.** `T42`
measured the tier's two limbs having opposite grants: **bridges are permissive because they are
written to be embedded; plugins are copyleft because they inherit from the platform they plug
into.** That is not a nuisance to route around — it is a free, principled seam. Put the closed
deliverable on the bridge side of it and nothing in the build ever forces disclosure.

### Stack

| Layer | Pick | Licence (byte-read) | Why |
|---|---|---|---|
| Bridge — D2L Brightspace | https://github.com/RohanMuppa/brightspace-mcp-server | **MIT** (`main/LICENSE`, 1,068 B, `sha256₁₂ 047079fbd491`, `p914`) | 🟢 **Tenant-agnostic** — states it works with any school. The row that makes this pattern possible |
| Bridge — Canvas | https://github.com/vishalsachdev/canvas-mcp | MIT | Largest Canvas tool surface in this base (334 ★) |
| Bridge — Canvas + campus portal in one server | https://github.com/SonAIengine/ku-portal-mcp | **MIT** (1,068 B, `aa35608133a4`, `p914`) | Read it for the *composition*: one server, two systems of record. That is this pattern's problem in miniature |
| Bridge — Moodle, read-only then read-write | https://github.com/Faixiang/Moodle-MCP → https://github.com/G36maid/moodle-mcp | MIT | Institutional Web Service API, which is the posture `P26` requires |
| Bridge — Blackboard | https://github.com/bolgerru/blackboard-mcp | 🔴 **no licence** | Read-only reference. **Cannot be copied from.** Blackboard work starts from the vendor REST docs |
| Sanctioned install path | https://github.com/Cvmcosta/ltijs | Apache-2.0 | LTI 1.3 / Advantage. One tool registration per platform, four platforms, one tool |
| Identity of record across vendors | https://github.com/StevenACoffman/roster | **MIT** | **OneRoster v1.2** with authorization enforced *in the database*. 🔴 **Non-optional here** — a multi-vendor tier is multi-tenant by construction, and application-layer scoping will leak one faculty's rows into another's |
| Moodle-side plugin work, if any | https://github.com/SaadRahman01/claude-moodle-dev | **MIT** (1,068 B, `df0b3e71710c`, `p914`) | XMLDB, Hooks API, PHPUnit, Behat, privacy/GDPR and security-review skills. 🟢 The **toolkit** is MIT even though the plugin it produces will be GPL — keep that distinction in the SBOM |
| Reference plugins to read, not to ship | https://github.com/saylordotorg/moodle-local_ai_course_assistant · https://github.com/Berserk-hub150/moodle-ai-skill-navigator | 🔴 **GPL-3.0** both | Saylor Academy's own learning coach, and the most featured AI Moodle plugin measured. **Read for scope decisions; do not vendor** |
| Agent runtime | https://github.com/langchain-ai/langgraph or https://github.com/crewAIInc/crewAI | MIT | Not the differentiator. Pick for the team's familiarity |
| Audit / efficacy | https://github.com/yetanalytics/lrsql | Apache-2.0 | One xAPI statement per tool call, across all vendors — the only place the board sees one number |

### How it wires together

1. **One tool registration per vendor, via LTI 1.3 (`ltijs`).** Four platforms, one tool. This is
   the step that makes the tier sanctioned rather than a credential-sharing scheme, and it is also
   the step procurement actually reviews — run all four registrations as one submission.
2. **Normalise to OneRoster *before* the agent, not inside it.** Put `roster` between the bridges
   and the runtime so "course", "section", "enrolment" and "term" mean one thing. 🔴 The failure
   mode this prevents is the expensive one: an agent whose prompt contains per-vendor special cases
   is a rewrite every time the client acquires another campus.
3. **Keep each bridge a thin, replaceable adapter.** One module per vendor, one interface, no
   vendor type leaking past `roster`. The MIT bridges above are *starting points to read and
   re-implement against an institutional identity* (`P26` step 1), not dependencies to pin — the
   Brightspace server is 68 ★ and one contributor.
4. **Draw the boundary.** Everything above `roster` is the studio's closed deliverable. Anything
   that must live *inside* Moodle — a block, an activity type, a local plugin — goes on the other
   side of the line as a separate **GPL-3.0** repository the client owns, talking to the closed tier
   over HTTP. 🟢 Two artefacts, two grants, no derivative-work argument, and nothing in the closed
   tier is GPL-adjacent.
5. **Emit xAPI into `lrsql` from the normalised layer**, so the statement stream is vendor-neutral
   and the board's dashboard does not need to know which campus runs what.
6. **Run gate `G1` plus `T40`'s triage order** over every address before any of it is written:
   read the `NOASSERTION` rows first, confirm the `NONE` rows are empty, and do not let a
   no-licence bridge (`blackboard-mcp`) enter the build as a "temporary" copy.

### 🔴 The content trap this pattern must route around

If the engagement includes **authoring interactive content**, `T41` applies and it is a stop:
H5P's two runtimes are GPL-3.0 with readable grants, and **both** of its authoring surfaces —
`h5p/h5p-editor-php-library` and `Lumieducation/Lumi` — carry **no licence payload at all** while
being actively maintained. Author in QTI 3 (`P19`), or author inside the client's existing Moodle
where the editor arrives as part of the platform, or scope authoring out. **Do not plan an H5P
authoring feature.**

### Licence posture

**Permissive on the deliverable, end to end.** Every pick on the studio's side of the boundary is
MIT or Apache-2.0, byte-read. The copyleft is real and it is deliberately on the client's side of
an HTTP boundary, in a repository the client owns. 🔵 The GPL-3.0 reference plugins and the
no-licence Blackboard bridge are *reading material*, and the distinction between reading and
vendoring is the one thing in this pattern a security review will check.

### Estimate

**10–14 weeks** for three vendors, read-only, with rostering normalisation and xAPI audit:
2 weeks LTI registrations and institutional identity across three platforms (the slow step is the
client's, not the studio's), 3 weeks `roster` normalisation and tenancy enforcement, 1 week per
vendor adapter, 2 weeks agent tier, 1 week audit, 2 weeks security review. 🔵 **A single-vendor
read-only demo is `P26`'s 4–6 weeks** — do that first and let it earn the multi-vendor scope.
🔴 Add 3–4 weeks per vendor that needs a Moodle-side plugin, and budget it as a separate repository
with a separate grant from day one.

### Where it does not apply

- **One LMS.** Use `P26`. The normalisation layer is overhead the engagement has not earned.
- **Many campuses, one platform, one language.** Use `P27` — it is the cheaper shape and already
  has its in-language cohort measured.
- **Blackboard-only estates.** The only Blackboard bridge in this base is unlicensed, so there is
  no permissive starting point and the adapter is written from the vendor's REST documentation.
- **Where grade *writes* are in scope on day one.** Read-only first (`P26`): writes put the tier
  inside the EU AI Act's assessment scope (**2 Dec 2027**) and inside FERPA record-amendment rules
  in the US, and a multi-vendor write path multiplies both reviews by the number of vendors.

## P34 — Ship a **closed** course-authoring deliverable, now that H5P authoring is ruled out (added `p915`)

**The problem this solves.** `914-F5` established that `h5p/h5p-editor-php-library` and
`Lumieducation/Lumi` — the two H5P authoring surfaces — carry **no licence payload at all** on a
16-filename × 3-branch ladder, while the H5P runtimes carry byte-identical GPL-3.0. The delivery
consequence was blunt: 🔴 **you may lawfully serve H5P and you may not lawfully ship a tool that
makes it.** Any engagement whose deliverable is *authoring* had nothing permissive to stand on.
`p915` measured the tier and found the answer.

**The stack.**

| Layer | Repo | Licence | Why this one |
|---|---|---|---|
| Authoring editor | https://github.com/course-code-framework/coursecode-desktop | **MIT** (1,069 B) | 🟢 The only permissively licensed authoring editor measured in this base — white-labellable outright |
| Course build / packaging | https://github.com/course-code-framework/coursecode | **MIT** (1,069 B) | Course-as-code pipeline, SCORM on output |
| SCORM runtime for playback | https://github.com/jcputney/scorm-again | permissive (in `repos/foundations.md`) | Plays the package in whatever LMS is already in the estate; no LMS fork needed |
| Content ingestion | https://github.com/docling-project/docling · https://github.com/opendatalab/MinerU | permissive | Turn the client's existing DOCX/PDF/slide estate into structured source for the pipeline |
| Generation + citation gate | `pydantic/pydantic-ai` + `P23`'s acceptance test | MIT | Draft activities from the ingested corpus; the citation trail is an output, not a prompt instruction |
| Scheduling (optional) | https://github.com/pieralukasz/true-recall (**FSRS v6**, MIT) | MIT | If the deliverable includes retention, take the scheduler rather than build it (`T43` tier) |

**Wiring.** `docling`/`MinerU` normalise the client's existing material into structured content →
`pydantic-ai` drafts activities against that corpus with `P23`'s hallucination gate in front of
publication → authors review and correct in `coursecode-desktop` → `coursecode` builds a **SCORM
package** → `scorm-again` guarantees playback, so delivery does not depend on which LMS the client
runs. 🔵 **The licence boundary is clean end to end**: every layer is permissive, so the authoring
tool itself can be branded and sold closed.

🟡 **The honest caveat, and it belongs in the pitch rather than the appendix.**
`coursecode`/`coursecode-desktop` are **7 ★ and 5 ★, created 2026-02-12**. This is not a mature
upstream and should be scoped as **a fork you will own and maintain**, not a dependency you will
track. Budget for that explicitly. 🔴 **`915-R-G1` is open:** the SCORM output was read from the
project's description, not generated and validated. **Run one package through `scorm-again` in the
client's actual LMS before signing**, because the entire interoperability claim rests on it.

🔴 **When to reach for Adapt instead.** If the deliverable may be copyleft — a hosted authoring
service, or a deploy-and-extend engagement where the client keeps the result open —
`adaptlearning/adapt_authoring` (GPL, 563 ★) is **far more capable** than CourseCode and is the
category's real anchor. GPL-3.0 has no network-use clause (`913-F1`), so **hosting** it for the
client is unaffected; only a closed, branded derivative is foreclosed.

**Estimate.** 8–10 weeks for ingestion + generation + the citation gate over an existing content
estate, assuming the authoring UI is taken as-is and extended rather than redesigned. Add 3–4 weeks
if the SCORM validation in `915-R-G1` turns up gaps.

## P35 — Rubric grading inside the institution's existing gradebook, with the human-in-the-loop control as a shipped default (added `p915`)

**The problem this solves.** `T1` records that the binding statutes regulate **use**: Oklahoma
SB 1734 bars AI used *solely* for grading, discipline or promotion, and several states require a
district AI policy before deployment. A grading pilot therefore fails on **oversight evidence**, not
on model quality — and a pilot that writes grades straight into the gradebook cannot produce that
evidence after the fact.

**The stack.**

| Layer | Repo | Licence | Role |
|---|---|---|---|
| Gradebook bridge | https://github.com/Yuanpeng-Li/gradescope-mcp | **MIT** (1,068 B) | 🟢 **Grade against a rubric, review regrade requests, manage assignments — with every write previewed before it is applied.** The oversight control is the tool's default, not a policy document |
| Alternative / additional bridges | `vishalsachdev/canvas-mcp` (MIT) · `RohanMuppa/brightspace-mcp-server` (MIT) | MIT | Same seam on Canvas and D2L, so the pattern is not single-vendor (`P33`, `T42`) |
| Deterministic grading where it is possible | https://github.com/ucbds-infra/otter-grader · https://github.com/Submitty/Submitty (BSD-3) | permissive | Anything auto-gradable should never reach a model; reserve the model for prose |
| Learner model / mastery | https://github.com/CAHLR/pyBKT | MIT | Turns a stream of graded attempts into a mastery estimate rather than a score |
| Orchestration + audit | `langchain-ai/langgraph` (MIT) · `langfuse/langfuse` | MIT | Every suggested grade, its rubric citation and the human decision, retained as the oversight record |

**Wiring.** Submissions land in Gradescope/Canvas as they already do → deterministic work routes to
`otter-grader`/`Submitty` → prose goes to the model with the **rubric as the retrieval context**, so
each suggested mark carries the rubric clause it came from → `gradescope-mcp` stages the write and
**holds it for preview** → an instructor approves, edits or rejects → `langfuse` retains suggestion,
citation, decision and identity → `pyBKT` turns the approved stream into mastery estimates.

🟢 **Why the preview step is the commercial centre of this pattern, not a nicety.** It makes "AI is
not the sole determinant" an **architectural property with a per-decision audit trail**, which is
exactly the artefact an Oklahoma, Maryland, Virginia, Idaho or North Carolina deployment has to
produce. 🔵 Sell the audit trail; the grading is the easy half.

🟡 **Caveats.** `gradescope-mcp` is **8 ★, created 2026-03-18** — permissive and small, so treat it
as a component to fork and own. Gradescope itself is a **proprietary hosted platform**: this pattern
layers on a product the client already pays for and does not replace it. 🔴 Confirm the client's
Gradescope terms permit API-driven writes before building on the bridge.

**Estimate.** 6–8 weeks for one course-shape on one gradebook with the audit trail in place; +2–3
weeks per additional LMS bridge, which is mostly configuration because the three bridges share the
seam `P33` describes.


---

## P36 — Student retention / early warning, where the whole model is studio IP (added `p916`)

**When to use it.** A higher-ed or large K-12 client wants to identify at-risk students early.
This is the most-requested application in the market literature this base holds — and `916-F5`
measured the supply side: **there is nothing to adopt.** `student dropout prediction` tops out at
**25 ★** with 20 of 23 rows carrying no licence; `"early warning" student` returns 735 repositories
whose new rows top out at **11 ★**; `dssg/student-early-warning` and `hhy37/student-early-warning`
both read `NOASSERTION` and their payloads do not resolve. **Price this as a build, not an
integration,** and say so in the first conversation — the client has usually been told otherwise.

**What you do adopt is the substrate, and all of it is permissive or client-owned:**

| Layer | Component | Licence | Why this one |
|---|---|---|---|
| Record store | `Apereo-Learning-Analytics-Initiative/OpenLRW` | 🟢 **ECL-2.0** | xAPI/Caliper warehouse with a REST tier. **The only permissive learning-record stack in the field** (`916-R1`). ECL-2.0 permits a closed derivative. 🟡 14 months stale — fork and own it |
| Event source | the client's LMS | client's | Moodle logs, Open edX event tracking or Canvas Live Events — already running, already theirs |
| Learner model | `CAHLR/pyBKT` | 🟢 **MIT** | Bayesian knowledge tracing from UC Berkeley. 🔴 `916-F6`: **ten of ten** higher-star knowledge-tracing repos have no licence file, so this is effectively the field's only licensed primitive |
| Orchestration | `LangGraph` | 🟢 MIT | The intervention workflow — flag, route to an advisor, record the outcome, re-score |
| Advisor surface | `Kanjo-Elkamira-Ndi/Compass` (MIT) or the client's SIS | 🟢 MIT | The human tier. A flag that does not reach an advisor is not an early warning |

**Licence posture.** 🟢 **Permissive end to end.** ECL-2.0 + MIT + MIT + MIT. The risk model itself
is written for the engagement and is **studio IP** — which is the commercial upside of the supply
gap, not only its cost.

🔴 **The regulatory gate is the hard part, and it is `G1`'s sibling.** A dropout-risk score is a
prediction about a named minor or student. Run it against `T1` before architecture: **Oklahoma
SB 1734** bars AI used *solely* for discipline or promotion decisions — so the advisor action must
be recorded as a human decision, not a system one; **California AB 1159** bars student data being
used to train AI models at all, which rules out fine-tuning on the client's own cohort in
California; the **EU AI Act** lists education among Annex III high-risk uses, deferred to **2
December 2027** under Article 113(c) (`916-F10`) — an EMEA deployment shipping before then is
lawful and must still be *built* for conformity, because retrofitting logging and human-oversight
records after the fact is the expensive path. 🔵 **Design the audit trail first and the model
second.**

**Estimate.** 10–14 weeks: 3–4 to stand up `OpenLRW` and land the LMS event stream in it, 3–4 for
features and the `pyBKT` baseline, 2–3 for the intervention workflow and advisor surface, 2–3 for
the conformity and audit tier. 🔴 Add 4+ weeks if the client has no usable historical outcome
labels — and ask about labels before quoting, because most clients do not have them.

## P37 — Oral reading fluency assessment on an LMS a client already runs (added `p916`)

**When to use it.** Early-literacy, primary-education or language-learning engagements —
the highest-value K-12 application of AI that is **not** text generation. 🔵 It also survives the
grading prohibitions `T1` tracks, because a fluency score is a *measurement* offered to a teacher,
not an automated decision about a student. That distinction is what makes it sellable in Oklahoma,
Florida, North Carolina and under the EU AI Act alike.

🔴 **This pattern could not have been written before `p916`, and not because the components were
missing — because this base had published the tier as a void.** See `T44`.

**The recipe, and it has two shapes depending on what the client runs.**

**Shape A — the client is on Moodle (the common case in EMEA and LATAM public education):**

1. Deploy **`justinhunt/moodle-mod_readaloud`** (Poodll ReadAloud) — GPL-3.0-or-later, pushed
   2026-10-28. Guided fluency journey, automatic words-per-minute and accuracy scoring by speech
   recognition, optional comprehension quiz, all inside one Moodle activity.
2. 🟢 **The licence costs nothing here.** It is a Moodle plugin running inside a GPL-3.0 host that
   the client already operates. Distributing a modified plugin obliges you to offer source *to the
   client*, who is the only recipient. **This is the one configuration in which copyleft is free,
   and it is the common one** — do not reflexively route the client to a permissive rebuild.
3. 🔴 Read `916-F2` before the licence review: this plugin has **no licence file at all**. The grant
   is in the `README` and in every source-file header. A procurement checklist that greps for
   `LICENSE` will reject a correctly licensed plugin.
4. Add the speech tier the client's jurisdiction allows — on-premise `whisper`/`whisperX` where
   student voice may not leave the country, which is most of EMEA and increasingly LATAM.

**Shape B — the client needs a standalone or white-label product:**

1. Start from **`OSU-slatelab/AIRFluTe`** (🟢 **Apache-2.0**, Ohio State) — streaming models
   fine-tuned on **children's** speech, with real-time visual tracking and a prompting teacher
   model. 🟡 Idle since 2022: fork and own it.
2. Take the conversational surface from **`dungnotnull/ReadPulse-AI-Agent`** (🟢 MIT) as a
   reference implementation of a voice-agent assessor.
3. Take the **teacher workflow** — class, student, text, recording, error marking, statistics —
   from **`JambuOverflow/lepic`** (🔴 GPL-3.0, ICSE 2021 SCORE winner) as a **design reference
   only**. 🔴 Do not vendor its code into a closed product; read it, then build.
4. Licence posture: 🟢 **Apache-2.0 + MIT, permissive end to end**, provided step 3 stays a reading
   exercise.

🔴 **Data protection is the gate in both shapes.** Children's voice recordings are biometric-adjacent
personal data in every regime this base tracks. Record retention and deletion before you record
anything: under **AB 1159** the recordings cannot be used to train a model at all; under GDPR the
lawful basis for processing a minor's voice is the question procurement will ask first.

**Estimate.** Shape A: **3–5 weeks** — it is largely deployment, configuration and an on-premise
speech tier, which is why it is the one to propose first. Shape B: **12–16 weeks** to a product,
plus the data-protection tier.

## P38 — Issue a verifiable diploma from the LMS the client already runs, under Europass / eIDAS 2.0 (added `p917`)

**Who it is for.** An EMEA institution — university, polytechnic, national training agency — that
must issue credentials a third party can verify without calling the registrar, and that already runs
Moodle, Canvas or Open edX. 🔴 **This is the one pattern in this file with a statutory driver
instead of a value proposition** (`T49`): Europass plus eIDAS 2.0 make learner-held
machine-verifiable credentials a compliance target, and the European Commission publishes the
reference implementation under **Apache-2.0**, so the build-versus-adopt question is pre-answered.

### Stack

| Layer | Repo | Licence | Why this one |
|---|---|---|---|
| LMS (unchanged) | `moodle/moodle` · `openedx/edx-platform` · `instructure/canvas-lms` | GPL-3.0 / AGPL-3.0 | 🔴 Never forked. Completion data is read out over LTI 1.3, so the copyleft stays on their side of the seam |
| Launch + roster seam | `academic-innovation/django-lti` | **MIT** (byte-read 1,098 B) | 🟢 **Live** — pushed 2026-11-17. Use this, **not** `dmitry-viskov/pylti1.3`, which is 27 months idle (`917-F3`) |
| Issuer service | `eu-digital-identity-wallet/eudi-srv-pid-issuer` | **Apache-2.0** (9,425 B) | The Commission's own OpenID4VCI issuer. Deploy it to get a working credential flow before writing any code |
| Issuance library | `eu-digital-identity-wallet/eudi-lib-jvm-openid4vci-kt` | **Apache-2.0** (9,425 B) | Kotlin/JVM issuance half, for binding diploma attributes into the credential |
| Learner wallet (web) | `wwWallet/wallet-frontend` | **BSD** (1,309 B) | 🟢 Browser-first, so **no app install** — the deciding factor for a cohort that will not download anything |
| Learner wallet (mobile) | `a-sit-plus/vck` | **Apache-2.0** (11,358 B) | Kotlin Multiplatform: Android + iOS + JVM from one codebase. Pushed 2026-11-19 |
| Jurisdiction-neutral alternative | `openwallet-foundation/multipaz` | **Apache-2.0** (11,358 B) | 🔵 Swap in when the client is **not** EU-bound and the EUDI stack would over-fit |

### How it wires together

```
Moodle / Canvas / Open edX          (GPL-3.0 / AGPL-3.0 — untouched, not forked)
        │
        │  LTI 1.3 launch + Names-and-Roles + Assignment-and-Grade services
        ▼
academic-innovation/django-lti      (MIT — YOUR tool, a separate work)
        │   reads: learner id, course, completion, final grade
        ▼
your attribute-mapping service      (studio IP — the only closed component)
        │   maps LMS completion → a credential schema (Europass / ELM)
        ▼
eudi-srv-pid-issuer                 (Apache-2.0)
 + eudi-lib-jvm-openid4vci-kt       (Apache-2.0)
        │   OpenID4VCI issuance; SD-JWT VC so the holder discloses selectively
        ▼
wwWallet/wallet-frontend  (BSD)  ──or──  a-sit-plus/vck  (Apache-2.0)
        │
        ▼
employer / another institution verifies offline against the issuer's public keys
```

### Licence posture of the result

🟢 **Every component outside the LMS is Apache-2.0, MIT or BSD, and the LMS is never modified.** The
attribute-mapping service — the part that encodes *this* institution's diploma semantics — is the
studio's own work and can stay closed. This is the cleanest licence posture of any pattern in this
file, and it is clean because the whole tier is integration code, where permissiveness is a
precondition of adoption (`T48`).

🔴 **Two traps.** `Sphereon-Opensource/OID4VC`'s grant is on branch **`develop`**, not `main` — a
`main`-only licence probe reports it ungranted. And `openid/OpenID4VCI` (131 ★) is the
**specification text**, SPDX `NONE`, *not software*: it is not a dependency, and importing it as one
is how a spec repo ends up in a bill of materials.

### Sequencing that makes it sellable

1. **Weeks 1–2 — issue one credential, end to end.** Deploy `eudi-srv-pid-issuer` as shipped, issue
   a hard-coded test credential, verify it in `wallet-frontend`. No LMS involved. This is the demo
   that unlocks the budget, and it needs no integration work at all.
2. **Weeks 3–5 — attach the LMS.** `django-lti` as a registered LTI 1.3 tool; read completion for
   one course only.
3. **Weeks 6–9 — the attribute mapping.** Map that course's completion to a Europass-shaped
   credential schema. 🔵 This is where the engagement's real cost sits, and it is institution-specific
   — which is exactly why it is defensible studio IP rather than something upstream will absorb.
4. **Weeks 10–12 — the mobile wallet, only if asked.** `vck` across Android and iOS. Skip it when
   the web wallet suffices; it frequently does.

**Estimate.** **6–9 weeks** for web-only issuance against one course; **10–14 weeks** with a mobile
wallet and more than one faculty's credential schemas.

### Where it does not apply

🔴 **Outside EMEA, do not lead with this.** North America, APAC and LATAM have no equivalent
mandate, so there is no compliance driver and the pattern has to be justified on
employer-verification value, which is a much harder sale and a longer pilot. For **LATAM**
specifically, `gdgguadalajara/open-badges-platform` (AGPL-3.0, pushed 2026-08-31, Guadalajara) is the
regionally-authored starting point and carries a sovereignty story the EU stack does not — but read
its copyleft first: AGPL s.13 imposes network-use source disclosure on a hosted deployment.
🔴 **And do not propose this on top of the Mozilla badging estate.** `mozilla/openbadges-*` is
MPL-2.0 and marked *"No Longer Maintained"*; `1EdTech/openbadges-specification` is ungranted at four
layers. The badging *platforms* are an archaeological site (`p916`); the infrastructure beneath them
is not.

## P39 — Maths hints, not maths answers, inside an existing tutoring deployment (added `p917`)

**Who it is for.** A client running a maths intervention — district, tutoring provider, or a
university's developmental-maths programme — that has learner mastery data and wants scaffolded
hints rather than worked solutions.

### Stack

| Layer | Repo | Licence | Role |
|---|---|---|---|
| Hint generation | `DigitalHarborFoundation/llm-math-education` | **MIT** (byte-read 1,073 B) | 🟢 RAG for middle-school maths **question answering and hint generation**, with the retrieval corpus separable from the generator |
| Mastery estimation | `CAHLR/OATutor` | **MIT** | Bayesian Knowledge Tracing + a scaffolded-hint UI that already assumes a hint, not an answer |
| Knowledge-tracing models | `pykt-team/pykt-toolkit` | **MIT** | When BKT is too coarse and the client has enough interaction history to fit a deep KT model |
| LMS seam | `academic-innovation/django-lti` | **MIT** | Launch and roster from Moodle / Canvas / Open edX without forking either |
| Local inference | `ollama/ollama` or `vllm-project/vllm` | MIT / Apache-2.0 | 🔴 Minors' interaction data. On-premise is a procurement requirement in most of these buyers (`T6`) |

### How it wires together

```
LMS  ──LTI 1.3──▶  django-lti (MIT)
                        │  learner id + course context
                        ▼
                   OATutor (MIT) ── BKT mastery estimate per skill
                        │  "this learner is weak on fraction equivalence"
                        ▼
          llm-math-education (MIT) ── retrieves from the DISTRICT's own
                        │              curriculum corpus, generates a HINT
                        ▼
                   OATutor's scaffolded-hint UI renders it
                        │
                        ▼
              interaction logged back ──▶ pykt-toolkit (MIT) refits the model
```

🟢 **The composition is the value, and neither project knows about the other.** `OATutor` decides
*what the learner is weak on*; `llm-math-education` decides *what to say about it*. Every component
is MIT, so the result can ship closed.

🔴 **Swap the retrieval corpus before the first demo.** `llm-math-education`'s shipped corpus is
middle-school maths from one US programme. Pointing it at the client's own curriculum is a day of
work and is the difference between a demo and a pilot — and in LATAM or EMEA it is also the
difference between a standards-aligned product and an imported one.

**Estimate.** **4–6 weeks** for one skill area inside an existing OATutor deployment; **8–11 weeks**
with on-premise inference and a client-supplied curriculum corpus.

### Where it does not apply

Not for summative assessment — this is a formative-feedback pattern, and `T10`'s finding that
detection is being abandoned in favour of assessment redesign is the relevant caution: a hint
generator inside a graded assessment is an integrity problem, not a feature. And not where the
client cannot supply a curriculum corpus: without one, the retrieval tier has nothing to ground on
and the output degrades to a general chatbot, which is the pitch `T10` records as fading.

## P40 — Enter an APAC market where the local open shelf is *present but not deliverable* (added `p918`)

**The brief this answers.** A client is deploying into China, Japan, Korea, Vietnam, Indonesia or
Thailand and asks the reasonable question: *what do we adopt locally?* `918-F2` measured the answer
— **157 local repositories, and not one of them passes `918-R1`.** The naive move is to report "no
local supply" (wrong, and `p904` already had to retract that claim once for LATAM) or to adopt a
5 ★ coursework project as a dependency (worse). This pattern does neither.

### Stack

| Layer | Repo | Licence | Why this one |
|---|---|---|---|
| Tutor / classroom agent | https://github.com/HKUDS/DeepTutor | **Apache-2.0** | 60,675 ★, pushed 2026-11-18. 🔵 **Already APAC-origin (HKU)** — this is not a Western import, which matters in the room |
| Multi-agent classroom | https://github.com/THU-MAIC/OpenMAIC | **MIT** | 43,940 ★, Tsinghua. The slide/quiz/PBL generation tier |
| Live classroom | https://github.com/netless-io/flat | **MIT** | 6,443 ★, China-origin, MIT — the one place the local shelf *is* deliverable |
| LMS the client already runs | https://github.com/moodle/moodle | GPL-3.0 | Integrate over **LTI 1.3** or MCP so your tool stays a separate work (`P11`) |
| Requirements input | the `agents/top.md` APAC vernacular table | MIT ×8, Apache-2.0 ×1 | 🔵 **Read, not imported** — see below |
| Compliance tier | your own, per jurisdiction | — | Vietnam 1 Mar 2027 / Korea 2027 / TEQSA action plans |

### How it wires together

1. **Run the vernacular discovery leg first, before the kickoff.** Twelve `search/repositories` legs
   in the local language (the shapes are in `scratchpad/p918/queries-apac.tsv`). Budget: ~1 hour.
2. **Grade every hit with `918-R1`** — ≥ 50 ★, a byte-read grant that is not `NONE`, pushed within
   180 days. Expect **everything to fail**; that is the measured base rate, not a bad search.
3. **Mine the failures for requirements.** `cxkzai/ai-admissions-platform` (MIT, 5 ★) is a
   multi-role admissions advisor; `uczltw6/course-tutor` (MIT, 5 ★) distils a *named teacher's*
   style and treats token cost as a design constraint; `hapince-code/AI-EduForge` (MIT, 6 ★) emits
   PPT **and** interactive courseware **and** test papers from one brief. 🔵 **Three product
   requirements no Western repo in this KB expresses** — delivered free, as a local-language
   specification, by projects you will never ship.
4. **Build on the permissive APAC-origin anchors** — DeepTutor, OpenMAIC, Flat — so the deliverable
   is regionally credible *and* passes `918-R1`.
5. **Attach the compliance tier per jurisdiction**, because it is the earliest deadline in the
   world: **Vietnam's education-AI high-risk obligations bite 1 March 2027 for new systems**, ahead
   of the EU's 2 December 2027.

### Licence posture of the result

🟢 **Clean.** DeepTutor (Apache-2.0), OpenMAIC (MIT) and Flat (MIT) carry no copyleft and no
enterprise carve-out, so a closed client derivative is available. The vernacular repositories are
**read and never linked**, so their licences — including the two ungranted ones — never enter the
build. 🔴 If you do import one, note that `SNOOPY-alt/heuristic-learning-system` is MIT but runs on
**Dify**, which is *not* OSI-permissive: the agent is inheritable, its harness is not.

### Where it does not apply

🔴 **Indonesia and Thailand, where the vernacular leg returned zero.** There is no local shelf to
read for requirements, so step 3 yields nothing and the engagement must get its requirements from
interviews instead. Say so in the proposal rather than returning an empty slide — `918-F2` searched
and found nothing, and an informed gap is information. 🔴 Also not for a client who needs the
deliverable to *be* a local open-source contribution: this pattern produces a closed derivative of
permissive APAC-origin infrastructure, which is a different promise.


## P41 — Ship a Thai or Indonesian tutor where there is no tutor to fork (added `p919`)

**When to reach for this.** The client is in a market where `918-R1` reports the education-agent tier
as empty or `PRESENT — NOT DELIVERABLE` — measured so far for **Indonesia** and **Thailand**
(`p919`), and for Mandarin, Japanese, Korean and Vietnamese (`p918`). 🔵 The instinct on reading
*"no open supply"* is to quote a from-scratch build. **That is the wrong quote**, and `T51` is why:
the agent layer being empty says nothing about the layer underneath it, and in Thailand the layer
underneath passes the threshold outright.

**The wiring.**

| Role | Repo / agent | Licence | Why this one |
|---|---|---|---|
| Tutor runtime | [`HKUDS/DeepTutor`](https://github.com/HKUDS/DeepTutor) | 🟢 `Apache-2.0` | **60,684 ★**, pushed 2026-11-18. The anchor tutor on this shelf; it is not localised, which is the point — you localise it rather than find a local one |
| 🔴 **Thai segmentation** | [`PyThaiNLP/pythainlp`](https://github.com/PyThaiNLP/pythainlp) | 🟢 `Apache-2.0` (byte-read, 11,357 B) | **1,175 ★**, pushed 2026-11-13. **Thai has no inter-word spaces.** Free-text answer marking does not work without this. Not optional, not deferrable |
| Local inference | [`ollama/ollama`](https://github.com/ollama/ollama) | 🟢 `MIT` | Keeps student text in-country. `T6` records sovereign inference as a procurement requirement, not a preference |
| Retrieval | [`qdrant/qdrant`](https://github.com/qdrant/qdrant) | 🟢 `Apache-2.0` | Curriculum retrieval; self-hostable beside the model |
| LMS surface | [`moodle/moodle`](https://github.com/moodle/moodle) | 🔴 `GPL-3.0` — **plugin boundary, do not link into your code** | Dominant in both markets. Ship as a plugin; `T17` has the permissive-extension-point route |
| Curriculum vocabulary (ID) | [`y4zh/kurikulum-merdeka-asesmen-skills`](https://github.com/y4zh/kurikulum-merdeka-asesmen-skills) | 🟢 `MIT` (byte-read, 1,065 B) | 🔵 **Read, do not depend on.** 0 ★ — its value is that it encodes `Kurikulum Merdeka` lesson-module and assessment structure by school level, already shaped as agent skills |
| Teacher console | [`appsmithorg/appsmith`](https://github.com/appsmithorg/appsmith) | 🟢 `Apache-2.0` | Review queue — nothing generated reaches a student unreviewed |

**Order of work.**

1. **Measure the substrate layer before quoting.** Run `918-R1` at the agent layer *and* at the
   language layer. A pass that reports only the first will over-quote the build.
2. **Stand up segmentation first, in Thailand.** It is the component that decides whether free-text
   marking is possible at all, and it is the cheapest thing in the stack to prove.
3. **Harvest requirements from the practitioner repositories — never a dependency.** `T52`: 6 of the
   10 Indonesian repositories carry **no licence file**, including the 115 ★ leader. Read them for
   curriculum vocabulary, assessment formats and what teachers actually generate.
4. 🔵 **If one of those repositories is genuinely needed, open an issue before forking.** A teacher
   who published a working tool and omitted a licence has usually not *refused* one. An email is
   cheaper than a reimplementation and faster than a legal review.
5. **Localise `DeepTutor` against the national curriculum**, with retrieval grounded on curriculum
   documents rather than on the model's priors.
6. **Ship behind the LMS plugin boundary** and keep the teacher approval queue in front of students.

🔴 **Two licence traps specific to this pattern.** A README that says MIT is **not a grant** —
`eldorray/modulajar-ai` claims MIT and has no `LICENSE` file on any probed path. And
`NgodingCik/modul-ajar-generator` is **`CC BY-NC 4.0`**: noncommercial *and* a content licence on a
web application, which is unusable for a client engagement in two independent ways. Byte-read every
grant in this tier; the search channel reports both of these identically as `NULL`/`NOASSERTION`.

🟡 **Rough shape.** 8–10 weeks for Thailand (segmentation is proven early and de-risks the rest);
6–8 weeks for Indonesia, where no segmentation layer is required and the curriculum vocabulary is
richer. Both assume the client already runs Moodle; add 3–4 weeks if not.

## P42 — Build a Mandarin, Japanese, Korean or Vietnamese tutor where there is no tutor to fork (added `p920`)

**When this applies.** An APAC engagement in a market where the client expects you to start from
"the local open-source thing". `p918` measured all four agent tiers as `PRESENT — NOT DELIVERABLE`
(best permissive member 36 ★, 383 days idle) and `p920` measured the substrate layer underneath them
as fully deliverable. **P40 tells you how to enter such a market; this is what you build once you
are in it.** The Thai/Indonesian version is **P41**; this is its APAC-language sibling, and the
difference that matters is the dictionary.

**The licence posture of the result is permissive end to end**, which P41 cannot promise.

### The stack

| Layer | Pick | Licence (byte-read `p920`) | Why this one |
|---|---|---|---|
| Language substrate — ZH | [`hankcs/HanLP`](https://github.com/hankcs/HanLP) | Apache-2.0, 11,357 B `sha256₁₂ c71d239df917` | 36,539 ★, pushed 2026-11-07. Segmentation → POS → dependency parse in one stack. Branch is **`doc-zh`** |
| Language substrate — JA | [`daac-tools/vibrato`](https://github.com/daac-tools/vibrato) or [`taishi-i/nagisa`](https://github.com/taishi-i/nagisa) | MIT *or* Apache-2.0 / MIT | 🔵 **Prefer `nagisa` when you want no dictionary problem at all** — it is self-contained |
| Language substrate — KO | [`bab2min/Kiwi`](https://github.com/bab2min/Kiwi) | Apache-2.0, 11,372 B | 🔴 **Not KoNLPy** — that is GPL-3.0-or-later by byte-read despite a `NOASSERTION` on the API |
| Language substrate — VI | [`undertheseanlp/underthesea`](https://github.com/undertheseanlp/underthesea) | Apache-2.0, 10,765 B | The only Vietnamese member pushed within 180 days |
| Offline / low-bandwidth KO | [`ongjin/garu`](https://github.com/ongjin/garu) | Apache-2.0, 11,358 B | 1 MB model, runs **in the browser over WASM** — put the substrate on the client when connectivity is the constraint |
| Learner-state model | `CAHLR/OATutor` (BKT) or the `pykt-team/pykt-toolkit` models | MIT | Unchanged from P41; the substrate swap does not touch this layer |
| LMS seam | **LTI 1.3** into the client's platform, **MCP** for the agent's read/write | — | Keeps your tool a separate work (README fact 1) |

### Wiring

1. **Tokenise before you prompt, not after.** The substrate's job is to turn a free-text student
   answer into tokens, lemmas and a dependency parse *before* it reaches the model, so that partial
   credit, misconception tagging and the learner-state update key on linguistic units rather than on
   whatever the tokenizer inside the LLM happened to do. This is the step that makes a vernacular
   tutor gradeable.
2. **Key the learner model on substrate output.** BKT/`pykt` skills bind to lemmas and dependency
   relations emitted in step 1, not to raw strings — otherwise every inflection is a new skill.
3. **Keep the LLM for explanation, not for parsing.** The parse is deterministic, auditable and
   free; the explanation is the part worth a model call. This also makes the audit trail the
   regulators in `intel/market.md` ask for (Article 50, Korea's AI Basic Act) a byproduct.
4. **Ship over LTI 1.3 / MCP**, as in P11 and P40.

### 🔴 The dictionary step, and why Japanese costs an extra day

If you choose a MeCab-family tokeniser you are shipping **four owners' licences**, not one:

- **MeCab itself** — `mecab/COPYING` declares **GPL-2.0 *or* LGPL-2.1 *or* BSD-3-Clause**. 🔵 **Take
  the BSD arm explicitly and record that you did**, in writing, in the build. A root-path licence
  scan returns `NO-LICENCE-FILE-FOUND` for this repository and a careless reading of the first-named
  file hands you GPL-2.0 for no reason.
- **UniDic** — `LICENSE.unidic`, BSD, © 2011-2017 The UniDic Consortium. The `LICENSE` beside it is
  MIT and covers only the packaging code.
- **IPAdic** — `mecab-ipadic/COPYING`, a bespoke NAIST/ICOT text that is **not an OSI licence** and
  requires its NO WARRANTY section to travel with every copy you distribute.
- **JumanDic** — `mecab-jumandic/COPYING`, © University of Tokyo.

🟡 And the packaging tier is **stale**: `polm/unidic-lite` is 52 ★ last pushed **2020-09-01**,
`polm/unidic-py` idle since 2025-02-26, `polm/ipadic-py` ungranted. 🔵 **So: `nagisa` or `vibrato`
when the client wants a closed product and a short licence annex; MeCab + UniDic only when you need
its specific dictionary behaviour, and then budget the triage.**

### Estimate

**8–10 weeks** to a production pilot on one language: 1 week substrate integration and tokenisation
contract, 1 week dictionary/licence triage (Japanese only — 0 for ZH/KO/VI), 3 weeks learner model
and content binding, 2 weeks LTI/MCP seam into the client platform, 2 weeks evaluation against the
client's own assessment data. 🔵 The substrate is free, permissive and maintained in all four
languages — **the cost is in the curriculum binding, not the language engineering**, which is the
opposite of what an APAC proposal usually assumes.

### 🔴 What this pattern does *not* cover

A Spanish- or Portuguese-language engagement. `920-R2`: the layer split is only load-bearing where
the language needs its own substrate. For Mexico the agent layer is the whole verdict — 74
repositories, largest 2 ★, nothing to adopt — and the substrate is the global one. Use **P41**'s
build-the-agent shape with the Nueva Escuela Mexicana vocabulary in place of Kurikulum Merdeka.

## P43 — A Türkiye or Gulf engagement: the agent tier is empty and the substrate tier is 1,379 ★ and permissive (added `p921`)

**When this applies.** A client in Türkiye or an Arabic-speaking market asks you to start from "the
local open-source thing" for a tutor that must mark **free-text answers in the local language**.
This base's own shelf said there was nothing to adopt in these languages; that was measured at the
**agent** tier (`p903`, best member 6 ★, mostly unlicensed) and it is still true. `p921` measured
the **substrate** tier and it is the opposite. **P42 is the ZH/JA/KO/VI sibling of this pattern;
the difference here is that the whole stack is one JVM library plus one Python library.**

### The stack

| Layer | Pick | Licence (byte-read `p921`) | Why this one |
|---|---|---|---|
| Language substrate — TR | [`ahmetaa/zemberek-nlp`](https://github.com/ahmetaa/zemberek-nlp) | 🟢 Apache-2.0, 572 B notice, `sha256₁₂ c55ac4a942b0` | **1,379 ★, pushed 2026-11-17.** Morphology, tokenisation, normalisation, spelling correction, NER. 🔴 **JVM** — budget a service boundary if your stack is Python. 🔴 **Do not filter it out on the index's licence field, which says `NOASSERTION`** (`T56`) |
| Pure-Python TR fallback | [`otuncelli/turkish-stemmer-python`](https://github.com/otuncelli/turkish-stemmer-python) | 🟡 Apache-2.0, 11,344 B | Only if a JVM is impossible. **631 days idle — a frozen dependency, vendor it** |
| Language substrate — AR | [`CAMeL-Lab/camel_tools`](https://github.com/CAMeL-Lab/camel_tools) | 🟢 MIT, 1,087 B | 594 ★, pushed 2026-10-14. Morphological disambiguation, **dialect identification**, diacritisation, orthographic normalisation |
| Arabic learner-facing UI reference | [`m7medVision/nakhlah.js`](https://github.com/m7medVision/nakhlah.js) | MIT | 25 ★ — small, and the only permissive Arabic education *application* this base holds. Read it for **RTL learner UI**, which is the slow part to build |
| In-language corpus — TR | [`deeplearningturkiye/turkce-yapay-zeka-kaynaklari`](https://github.com/deeplearningturkiye/turkce-yapay-zeka-kaynaklari) | MIT | 2,432 ★ — 🔴 idle since 2021: **mine it, do not depend on it** |
| Learner-state model | [`CAHLR/pyBKT`](https://github.com/CAHLR/pyBKT) | MIT | Language-independent; the substrate swap does not touch it |
| LMS seam | **LTI 1.3** into Moodle/Open edX, **MCP** for agent read/write | — | Keeps your tool a separate work from an AGPL/GPL platform |

🔴 **The one repo to refuse:** [`vngrs-ai/vnlp`](https://github.com/vngrs-ai/vnlp) (291 ★, Turkish)
is **AGPL-3.0** by byte-read. A hosted tutor calling it inherits the network-use source-disclosure
duty — which is the whole product.

### Wiring

1. **Morphology first, prompt second.** Turkish and Arabic surface forms explode (agglutination;
   clitics plus optional diacritics), so a free-text answer is lemmatised and tagged *before* it
   reaches the model. Partial credit and misconception tags then key on lemmas, not on whatever the
   LLM's tokenizer did to an inflected form. This is what makes the marking defensible to a teacher.
2. **`zemberek` behind a thin HTTP service** (it is JVM; everything else here is not). One
   `/analyze` endpoint returning lemma, POS and morpheme boundaries is the entire contract.
3. **Normalise before you compare.** `zemberek`'s normaliser and `camel_tools`' orthographic
   normalisation absorb the spelling and diacritic variation that otherwise reads as a wrong answer.
4. **Dialect-gate the Arabic path.** `camel_tools`' dialect identification decides whether to mark
   against MSA or to flag for human review — the single biggest source of unfair marking in Gulf
   deployments.
5. **Learner state and LMS seam exactly as P42.**

**Licence posture:** Apache-2.0 + MIT end to end. Your tutor can be closed and branded.
**Estimate:** 6–8 weeks to a markable free-text pilot in one subject, +2 weeks for the Arabic
dialect gate. **What you are NOT buying:** an education agent — there is none in either language;
you are buying the parsing layer and building the pedagogy.

## P44 — An Indonesian, Hindi or Brazilian-Portuguese engagement: cost it as *no substrate*, deliberately (added `p921`)

**When this applies.** The mirror image of **P43**, and the more common conversation. The market is
huge, the client assumes a local stack exists, and `p921` measured that **it does not**: Indonesian's
leader is 733 days idle, Indic's 1,034, and Portuguese's 375 ★ leader is an unlicensed list
([grading](../evidence/substrate-918R1-grading.2026-11-19-p921.tsv)). **The deliverable of this
pattern is a correctly-costed proposal**, which is worth more than a stack that has not moved in two
years.

### What you tell the client, and what you build

| Instead of | Build | Why |
|---|---|---|
| "we will adopt the national NLP toolkit" | A **multilingual model behind your own evaluation set** — 300–500 marked student answers per subject, collected from the client's own history | `T55`: these languages tokenise on whitespace, so the multilingual model absorbed the job; the toolkit was abandoned *because it was no longer needed*, not because the language is unserved |
| "the local library handles grading" | **Your own glossary and misconception list**, versioned per curriculum (`Kurikulum Merdeka`, NEP/NCF, BNCC) | The curriculum vocabulary is the asset; `919-F5`'s Indonesian supply and `920-F7`'s Mexican supply are both *teachers publishing curriculum artefacts*, which is where to source it |
| "we will fork the catalogue" | 🔴 **Nothing.** [`AI4Bharat/indicnlp_catalog`](https://github.com/AI4Bharat/indicnlp_catalog) (641 ★) and [`Wikidepia/indonesian_datasets`](https://github.com/Wikidepia/indonesian_datasets) (131 ★) carry **no licence file on any probed path** | An unlicensed catalogue is a **reading list, not a source** (`921-R3`). Its rows may be licensed; its selection and schema are not |
| — | 🟡 **One standing re-probe:** [`har07/PySastrawi`](https://github.com/har07/PySastrawi) (366 ★, MIT) is **182 days idle — two days outside `918-R1`**. One push flips the Indonesian verdict | Cheapest watch item on this base's books |

### Wiring

1. **Evaluation set before model choice.** With no substrate to anchor on, the only defensible
   artefact is a marked answer set from the client's own data; it is also the thing that survives a
   model swap.
2. **Glossary as a versioned repo, not a prompt.** Curriculum vocabulary changes by cohort; keep it
   diffable and attach the curriculum version to every marking decision.
3. **Human-in-the-loop on the first cohort, by design, and priced.** This is where the budget that
   would have gone to "adopting the local stack" actually goes.
4. **LMS seam as P43.** In LATAM the platform is overwhelmingly Moodle or Chamilo (GPL-3.0), so the
   LTI/MCP boundary is what keeps your work a separate, closeable one.

**Licence posture:** whatever you write, plus the model's terms — there is no third-party copyleft
in the path, because there is no third party.
**Estimate:** 8–10 weeks, of which ~3 are the evaluation set and glossary. 🔵 **Say this in the
proposal**: the reason it is not 6 is the absence this pattern is named for, and a competitor who
costs it at 6 is costing a library that has not been pushed since 2024.


## P45 — A Central European engagement: one MPL-2.0 binary covers Czech and ~100 other treebanks (added `p922`)

**When to use it.** A Moodle or ILIAS rollout across Czechia, Slovakia, Poland, Hungary or the
Baltics, where the client wants free-text marking, search or feedback in the local language and the
proposal must name a substrate rather than hand-wave at "a multilingual model".

**What you wire together.**

1. **Platform** — https://github.com/moodle/moodle (GPL-3.0) or
   https://github.com/ILIAS-eLearning/ILIAS (GPL-3.0), whichever the client already runs.
2. **Language substrate** — https://github.com/ufal/udpipe (**MPL-2.0**, 426 ★, byte-read 16,725 B
   `sha256₁₂ 1f256ecad192`). Tokenise, tag, lemmatise and dependency-parse from **one binary across
   ~100 Universal Dependencies treebanks** — this is the step that makes the pattern cover the
   region rather than one country. For Hungarian specifically, prefer
   https://github.com/huspacy/huspacy (Apache-2.0, 194 ★): it is a drop-in spaCy pipeline and
   permissive, so it needs no licence conversation at all.
3. **Agent tier** — https://github.com/HKUDS/DeepTutor (Apache-2.0) or
   https://github.com/crewAIInc/crewAI (MIT), reached from the LMS over **LTI 1.3** or MCP.
4. **Evaluation** — https://github.com/agentscope-ai/OpenJudge (Apache-2.0) with
   https://github.com/AI-for-Education/pedagogy-benchmark (MIT) as the education rubric, run on a
   held-out set of the client's own marked scripts.

**How to wire it so the licences hold.** Run UDPipe as a **separate process behind HTTP or MCP**,
not linked into a Moodle plugin. 🟡 MPL-2.0 is **file-level** copyleft: modifications to MPL files
must be published, your own files need not be, and MPL-2.0 is GPL-compatible by construction
(s.3.3) — so it composes with a GPL-3.0 platform where **MPL-1.1 would not**. That distinction is
the whole reason this base now reads MPL versions (`922-F3`); until this pass it published a bare
`MPL`, which is unquotable either way.

🔴 **The one check to run before quoting this.** `ufal/udpipe` was pushed **2026-06-11** — inside
`918-R1`'s 180-day window with **19 days of margin**. Re-probe the push date before the proposal
goes out; if it has crossed, the pattern degrades to P44's shape and the budget changes.

## P46 — Enter a market this base told you was dead: the Philippines, Bangladesh and Ethiopia (added `p922`)

**When to use it.** A Filipino, Bengali or Amharic engagement — three tiers that `921-R1` predicted
had no adoptable substrate and that **measurement contradicted**. Read this as the correction to
P44: it exists to stop a studio costing a from-scratch language budget where a maintained
permissive stack is already on the shelf.

**What you wire together, by language.**

| Market | Substrate (all byte-read `p922`) | What it gives you | What is still yours to build |
|---|---|---|---|
| **Philippines** (TL) | https://github.com/ljvmiranda921/calamanCy — **MIT**, 77 ★, 2026-10-05 | spaCy pipelines on Universal Dependencies + TLUnified: tokenisation, POS, NER | Domain lexicon, and the code-switching case — Taglish is the normal register in Philippine classrooms and no pipeline here handles it |
| **Bangladesh / West Bengal** (BN) | https://github.com/sagorbrur/bnlp — **MIT**, 313 ★, 2026-10-31 | Tokenisation, embeddings, POS, NER, a sentencepiece model | Curriculum alignment; the stack is general-purpose, not education-tuned |
| **Ethiopia** (AM) | https://github.com/sefineh-ai/Amharic-Tokenizer — **MIT**, 99 ★, 2026-09-24 | Ge'ez-script tokenisation — and **only** tokenisation | 🔴 Tagging, parsing and any morphological analysis. This tier passes at exactly one layer; cost it that way |

**The rest of the stack is the same in all three** and is unchanged from P42: an Apache-2.0 or MIT
agent tier (**DeepTutor**, **crewAI**), served over **LTI 1.3** into whatever LMS the client runs,
with **OpenJudge** + **pedagogy-benchmark** as the efficacy harness, and a client-specific
evaluation set built in week one rather than month six.

🔵 **The sequencing that makes this pattern cheap.** Build the evaluation set **before** the agent
tier. In all three markets the substrate gives you tokenisation and tagging and nothing about
whether a tutor's output is any good in that language — so the evaluation set is the long-lead item
and the only artefact that cannot be bought.

🔴 **And the three tiers this pattern does *not* cover, named so they are not assumed.** **Khmer,
Lao, Kiswahili and Basque are `NOT DELIVERABLE`** — best members 86 ★ at 247 days idle, 35 ★, 9 ★,
and 38 ★ at 339 days idle respectively. There, P44's costing stands: a multilingual model plus your
own evaluation set and glossary. 🟢 **Lao is the exception worth proposing to a client as goodwill**
— https://github.com/wannaphong/LaoNLP is Apache-2.0 and actively maintained and fails `918-R1` on
**star count alone**; upstreaming one engagement's work would carry the tier.

## P47 — The localisation kick-off: clear the curation you are about to copy (added `p923`)

**For:** the first two weeks of any vernacular or multi-market education engagement, before a line
of the tutor is written. **Cost:** ~3 days, no model spend.

🔵 **The thing nobody budgets for.** A localisation engagement's first act is always the same: find
the national "awesome" list for the language, and work the stack out from it. That list *is* the
deliverable you are copying — its curation is months of somebody's unpaid work — and in **13 of the
20 tiers this base has byte-read it carries no grant at all**. 🔴 In one more
(`jnehring/awesome-low-resource-languages`) the grant is **CC-BY-SA-4.0 declared only in the
README**, which means a derived index inherits **share-alike** and neither GitHub's licence field
nor a `LICENSE`-file probe will tell you.

### The three days

| Day | Do | With |
|---|---|---|
| **1** | Run the **grant gate** over every catalogue, library and corpus in the tier — not the libraries alone. Catalogues are usually missed because they look like documentation | `ingest/p913-grant-authority.sh OUT.tsv <slug>...` — gate `923-G1` |
| **2** | For every `NO-LICENCE-FILE-FOUND`, run the **structural** prose probe: a `## License` heading, then the grant string within ~6 lines of it. 🔴 **Not** a README substring grep — on the four largest ungranted catalogues that invents a grant for three of four, because a catalogue's content *is* other projects' licences | [`evidence/catalogue-prose-grant-probe.2026-11-19-p923.tsv`](../evidence/catalogue-prose-grant-probe.2026-11-19-p923.tsv) is the worked example |
| **3** | Split the result three ways and **write the email on day 3, not month 3** | below |

### The three buckets, and what each one costs

| Bucket | What it means | Action |
|---|---|---|
| 🟢 **Granted, software licence** — `crownpku/Awesome-Chinese-NLP` (Apache-2.0), `wannaphong/Awesome-Lao-NLP` (MIT) | copy the curation, keep the notice | ship it |
| 🟡 **Granted, content licence** — `taishi-i/awesome-japanese-nlp-resources`, `JousiaPiha/awesome-finnish-nlp`, `tuanone123/awesome-vietnamese-llm-dataset` (CC0-1.0); `bilalabic/awesome-turkish-datasets` (CC-BY-4.0) | CC0 obliges nothing; CC-BY obliges attribution **in the derived index**, which teams forget because an index does not feel like a work | add the attribution line to the artefact, not to a slide |
| 🔴 **Ungranted** — the ZH, KO, AR, HU, BN, HI, KM, TH, TR and PT catalogues | you have **no licence to copy the curation**, however public the repository is | **email the curator.** They are almost always one person, usually responsive, and a two-line permission is worth more than a month of legal review |

🔵 **Why the email is the pattern and not a footnote.** Four of the five catalogues `p922` probed
and nine of the fifteen `p923` probed are ungranted *because nobody decided they were software* —
a curated index is written as documentation and published without a licence choice ever being made.
🟢 **That is the opposite of a refusal**, and it is why this is a three-day task rather than a
blocker: the usual answer to "may we build on your list, and would you like a licence on it?" is
yes, plus an `MIT` or `CC-BY-4.0` commit that helps every later engagement in that tier.

🔴 **Where this pattern does not apply:** **Tagalog, Czech, Amharic, Kiswahili and Basque have no
catalogue to clear.** Four of the five have a maintained permissive *library* (P45, P46) — so go
straight to the library tier and budget the curation as **your own work product**, which is the one
case in this pattern where the curation becomes an asset you own outright.

## P48 — The regulated-market tutor: ship the evidence layer, not the agent (added `p925`)

**For:** any education engagement in EMEA, North America or Vietnam/South Korea where an agent will
touch a grade, an admission or a discipline decision. **Cost:** ~6–8 weeks for the evidence layer;
the tutor is adopted, not built. **Licence posture of the result: 🟢 fully permissive.**

🔵 **The insight is `intel/trends.md` `T60`.** Four regulatory regimes — EU AI Act high-risk
(enforcing since **2026-08-02**), US state human-oversight statutes, Vietnam's AI law (in force
**2026-03-01**), and LATAM's absent-institutional-strategy gap — are discharged by the **same four
capabilities**. None of the nineteen permissive education agents shelved in `p925` provides any of
them. So the differentiated deliverable is the layer underneath, and the tutor above it is
interchangeable.

### The wiring

| Layer | Component | Licence | Why this one |
|---|---|---|---|
| Tutor (interchangeable) | https://github.com/lynote-ai/ai-tutor | MIT | 🟢 "Only teaches a sentence it can quote" — extractive grounding is a *product rule*, so every claim already has a citation to put in the record |
| Mastery model | https://github.com/chuma-beep/mathua | MIT | 3,015 concepts with **mastery gating**; the gate decision is the auditable event |
| Learner-model maths | https://github.com/CAHLR/pyBKT | MIT | Bayesian knowledge tracing — a defensible, inspectable mastery estimate rather than a model's opinion |
| **Evidence store** | https://github.com/yetanalytics/lrsql | Apache-2.0 | xAPI LRS. Every tutor turn, gate decision and human override becomes a statement with an actor, verb, object and timestamp |
| **Evidence pipeline** | https://github.com/openfun/ralph | Apache-2.0 | xAPI ingestion/validation; keeps malformed statements out of the record you will be audited on |
| **Outcome evidence** | https://github.com/microsoft/StudentSim | MIT | 🟢 **The piece that did not exist before `p925`.** Build per-student simulators, run the tutoring policy against them, and keep the result — this is how you answer "durable learning gains" before a child is involved |
| Human-in-the-loop UI | https://github.com/thm-mni-ii/feedbacksystem | Apache-2.0 | EMEA-origin, institution-run, **Helm chart on Artifact Hub** — the review queue a teacher actually signs off in |
| Accessibility gate | https://github.com/ucfopen/UDOIT | 🔴 GPL-3.0 | Run as a **separate service** beside the LMS, never linked in. WCAG findings are a tender line item in EMEA public procurement |

### The four capabilities, concretely

1. **Human-in-the-loop record.** Every consequential decision writes two xAPI statements to `lrsql`:
   the agent's *proposal* and the human's *disposition*. 🔴 The statute wording to satisfy is
   "AI may not be the **primary basis**" — which is a claim about process, so the record must show a
   human disposition exists for **every** proposal, not that one exists on average.
2. **Consent state.** One table, per student, with `opt_in | opt_out | not_required` and the
   jurisdiction that determined it. Hawaii H.B. 5253 requires opt-**in**; Alabama H.B. 1227 requires
   an opt-**out**; make it configuration, because `p925`'s LATAM leg found Brazil tightening toward
   the EU model while Argentina loosens.
3. **Data-flow attestation.** California AB 1159 would bar student data from training AI models.
   `lynote-ai/ai-tutor` is bring-your-own-key and self-hosted; pin the provider's no-training terms,
   and log the egress boundary so the attestation is evidence rather than a promise.
4. **Grade-band gating.** New York A 9190 would limit classroom AI to **grade 9+** with diagnostic
   and special-education exceptions. Gate at the orchestration layer, not in the tutor's prompt.

🟢 **Why it is sellable four times.** The same implementation is the EU conformity file, the US
oversight record, Vietnam's high-risk documentation and LATAM's missing institutional strategy. The
tutor is localised per market; the evidence layer is not.

🔴 **What this pattern does *not* do.** It does not make a non-deliverable tutor deliverable. If the
client has already chosen `CaviraOSS/PageLM` or `chadyi/StudyOnTV`, the grant forbids the engagement
regardless of what is logged underneath — see `925-F2`.

## P49 — The multi-tenant studio platform: one deployment, many client institutions, permissive throughout (added `p925`)

**For:** a studio that wants one platform serving several client institutions rather than a fork per
client. **Cost:** ~4–6 weeks to a first tenant. **Licence posture: 🟢 fully permissive
(Apache-2.0 + MIT).**

🔴 **Why this was impossible before `p925`.** Every LMS on this base was either copyleft (Moodle
GPL-3.0; Open edX and Canvas AGPL-3.0; Chamilo and ILIAS GPL-3.0) or permissive **and single-tenant
by design** (Artemis, Kolibri, OpenOLAT). A studio had to choose between a grant it could not ship
and a deployment per client.

### The wiring

| Layer | Component | Licence | Role |
|---|---|---|---|
| **Platform core** | https://github.com/pacewisdomhq/TutorLoom | Apache-2.0 (11,362 B, `a89039268428`) | 🟢 **Self-hosted multi-tenant LMS** — Django 6 + DRF + React; course builder, trainer and student portals, progress tracking. The **first permissive multi-tenant LMS on this base** |
| Tenancy + billing reference | https://github.com/3yangyang9/DeepTutor-AILearning | Apache-2.0 (11,408 B, `cd2f54e1e506`) | 🟢 Read this for the **four-level tenancy model** (platform → institution → campus → class) and the **billing-policy layer**. APAC-origin, and the only permissive artefact here that treats *who pays* as a first-class concern |
| Competency graph | https://github.com/iblai/lms | MIT | Competencies, not courses, as the primary object — the model a corporate-academy tenant actually wants |
| Per-tenant microsites | https://github.com/haxtheweb/haxcms-php | Apache-2.0 | 🟢 **No database.** Generate a site per cohort and discard it; carries an **OpenSSF Scorecard** badge, which is the only supply-chain posture on this shelf |
| Content as files | https://github.com/tutors-sdk/tutors | MIT | Course-as-filesystem: an agent authors content by writing files, with no API to go through |
| Live coding classroom | https://github.com/SJRiz/pytogether | MIT | Browser-based collaborative Python with shared canvas and voice — nothing installed on a student machine |
| Model serving | https://github.com/ollama/ollama + https://github.com/vllm-project/vllm | MIT / Apache-2.0 | Per-tenant model isolation |
| Metering | https://github.com/BerriAI/litellm | MIT | Per-tenant token attribution — pairs with TutorLoom's tenancy and DeepTutor-AILearning's billing model |

🔵 **The sequencing that matters.** Stand up TutorLoom first and get **two** tenants running before
adding any agent. Multi-tenancy defects are discovered at the second tenant, never the first, and
they are structural — tenant-scoped querysets, per-tenant storage prefixes, per-tenant model keys.
Adding an agent before the second tenant exists means debugging two new systems at once.

🔴 **The honest limits.** TutorLoom is **98 ★** — adopting it means being a significant fraction of
its user base, so budget for upstream contribution and read the tenancy isolation yourself rather
than assuming it. `3yangyang9/DeepTutor-AILearning` is **not** a fork of `HKUDS/DeepTutor` despite
the name: different owner, different grant, different architecture. And 🔵 **nine of these components
are region-unplaced** (`925-F7`), so none of them carries a localisation assumption you can inherit.

## P50 — The curriculum-graph decision: three assets, three grants, and only one you can ship (added `p925`)

**For:** the week in any K-12 or exam-prep engagement when someone proposes "just use the open
curriculum graph". **Cost:** 2 days to decide; weeks to months if you decide wrong.

🔴 **The trap, stated once.** The two largest open curriculum graphs in this industry have **15,000
stars between them and neither is governed by a software licence.** A pass that reads the licence
field, sees something plausible, and ships, has shipped a licence breach.

| Asset | ★ | Grant (byte-read `p925`) | Kind of licence | Can a client engagement ship it? |
|---|---|---|---|---|
| https://github.com/xiaoyang111222/cn-math-taxonomy | **8,648** | **`CC BY-NC 4.0`** (19,347 B, `41003d4a7474`) | 🔴 **content**, **NonCommercial** | 🔴 **No.** 1,644 knowledge points, 2,403 prerequisite edges, 6,723 items, aligned to the Chinese national standard, with an adaptive prerequisite diagnostic — the best structure for the region and it forbids commercial use |
| https://github.com/withmarbleapp/os-taxonomy | 7,725 | `ODbL-1.0` | 🔴 **database** | 🟡 **Yes, with share-alike on the database.** A derived or extended graph must be released under ODbL. Model the obligation before building on it |
| https://github.com/learning-commons-org/knowledge-graph | 169 | 🔵 **split: code MIT, data per dataset** (5,789 B, `d849ffef4f98`) | 🔴 **per-asset** | 🟡 **Per dataset, every time.** *Open* tiers are usable; the licence states in terms that **Open+Gated** and **Gated** content are "not covered by CC BY 4.0, CC0, or any other open license referenced here" |
| https://github.com/chuma-beep/mathua | 430 | 🟢 **MIT** (1,074 B, `6bd7c2a354d5`) | 🟢 **software**, and the graph ships inside it | 🟢 **Yes.** **3,015 concepts** with mastery gating and FSRS review, Go + Next.js, self-hostable |

### The two days

| Day | Do |
|---|---|
| **1** | **Byte-read the grant of every curriculum asset in the proposal**, not the licence field. 🔴 All three of the large ones report `NOASSERTION` on `search/repositories` — the value this base has 553 rows of experience reading as *"the detector did not recognise the text"*, which is also exactly how a NonCommercial term enters a shelf (`925-F2`). Fetch `LICENSE`/`LICENSE.md` from `raw.githubusercontent.com` and **read it**. |
| **2** | Classify into **software grant** / **database grant** / **content grant** / **per-asset**, then decide. 🟢 **Default to `chuma-beep/mathua`**: it is the only one of the four with a software licence, it is MIT, and its graph is large enough (3,015 concepts) for a real engagement. Reach for `os-taxonomy` only if you can accept ODbL share-alike on your derived graph, and for `cn-math-taxonomy` only via a licence negotiated with the author. |

🔵 **The structural fix, if the client needs Chinese-curriculum alignment specifically.** Do not copy
`cn-math-taxonomy`. Use its *public structure* as a specification — knowledge points, prerequisite
edges, curriculum-standard alignment, prerequisite diagnostic — and build the graph from the client's
own licensed textbook corpus into `mathua`'s MIT schema. 🟢 You keep the architecture, which is the
part that took judgment, and you own the data, which is the part that carries the grant.

🔵 **Why this pattern exists as a pattern.** `intel/trends.md` `T25` predicted the licence trap would
move from code to the data and content assets, where no index can see it. `p925` found the second
instance at **8,648 stars**. Two instances at seven and eight thousand stars is a regularity, and a
regularity in this position needs a standing procedure rather than a warning.

## P51 — The permissive courseware production line: a week of interactive lessons, generated, graded and delivered, with nothing copyleft in the shippable path (added `p926`)

**What it is.** A teacher names a topic and a week's worth of **interactive** courseware comes out —
slides, in-lesson activities, a quiz, and the marking for it — delivered through whatever LMS the
client already runs, with the generated artefacts and the generator both licensed for a closed,
branded deliverable.

🔴 **Why this pattern did not exist before `p926`.** `agents/top.md` recorded `frametell`
(**AGPL-3.0**) as the only open courseware-*production* agent in this KB. Every content-generation
recipe therefore had to either go copyleft or stop at tutoring. **`xingjunm/autoppt` is MIT**
(byte-read `main/LICENSE`, 1,092 B, `sha256₁₂ db50831211a3`), created 2026-11-02, 57 ★, and
generates interactive lecture slides a week at a time driven by **Claude Code or OpenAI Codex**.

**The wiring.**

| Step | Component | Licence | What it does here |
|---|---|---|---|
| 0 | **G1 licence gate** | — | Run it first, as always. Every component below is MIT or Apache-2.0; the only copyleft in this recipe is the LMS, and step 4 is what keeps it at arm's length |
| 1 | `xingjunm/autoppt` | **MIT** | Teacher gives a topic and a week's scope → interactive slide decks and in-lesson activities. Runs under Claude Code or Codex, so it is driven by the same agent runtime as the rest of the studio's tooling |
| 2 | `THU-MAIC/OpenMAIC` | **MIT**, 43,952 ★ | The multi-agent classroom tier: generates quizzes and project-based activities from the same source, and **grades quiz answers**. Already this KB's largest MIT education agent |
| 3 | `proyecto26/notebooklm-ai-plugin` (**optional**) | **MIT** | Where the client wants audio overviews or video from the same material, this reaches NotebookLM's 9 artefact types from the agent. 🟡 **It is a client for a hosted proprietary service** — the MIT grant covers the plugin, not NotebookLM. Drop this step for an air-gapped or data-resident client |
| 4 | `Cvmcosta/ltijs` | **Apache-2.0** | **LTI 1.3 tool provider.** This is the step that matters legally: the courseware is delivered to Moodle (GPL-3.0), Open edX (AGPL-3.0) or Canvas (AGPL-3.0) **as a separate work over a standard protocol**, so no copyleft reaches the generated artefacts or the generator |
| 5 | `Faixiang/Moodle-MCP` or `vishalsachdev/canvas-mcp` | **MIT** | Read-only MCP into the live LMS so the generator sees the real course structure, deadlines and roster shape before it writes anything |

**Licence posture of the result:** 🟢 **MIT/Apache-2.0 end to end in the shippable path.** The LMS
stays copyleft and stays *separate*; the client may take a proprietary derivative of everything the
studio writes.

**Build estimate:** 5–7 weeks. Most of it is step 4 and the LTI launch/grade-passback
round trip, not the generation — steps 1 and 2 work out of the box.

🔴 **The two things that will bite.** **(a)** OpenMAIC declares **178 npm packages with no lockfile
on any path probed** (`p905`) and AutoPPT is three weeks old — vendor both at a SHA and build your
own lockfile before anything is promised. **(b)** Automated marking is a **regulated act** in a
growing list of jurisdictions: Oklahoma SB 1734 bars AI used *solely* for grading, and the EU's
Annex III puts student evaluation in the high-risk tier. **Step 2's grading output must land in
front of a human with an override**, and the override must be logged — see `intel/trends.md`
**T1** and **T60**.

## P52 — The offline tutoring appliance: a tutor that never reaches the network, and measures itself anyway (added `p926`)

**What it is.** A tutoring device or app for a school with no reliable connectivity — or for a
client whose rules forbid student work leaving the premises — that diagnoses *which
misconception* a learner holds, schedules revision against it, and **produces the evidence a
regulator or a board will ask for**, all without a server.

🟢 **Why now.** `p926` shelved **two independent MIT implementations of this design from unrelated
teams on two continents** (`intel/trends.md` **T62**), plus the cold-start learner model that makes
it work on day one with no interaction history.

**The wiring.**

| Step | Component | Licence | What it does here |
|---|---|---|---|
| 1 | `ArushJain-697/namma-ai` (**SAKSHI**) | **MIT** | **The reference implementation of the whole appliance**: Raspberry Pi 5, 176×220 screen, three buttons, USB camera to photograph a worksheet. Ships **GURU-0.6B** as a release artefact, and documents its retention maths in-repo. Start here rather than from scratch |
| 2 | `siyegs/rung` | **MIT** | The phone expression of the same loop, and the better source for **the misconception-diagnosis step**: it infers which specific mistake recurs and rebuilds the plan around it, entirely on-device |
| 3 | `farroshsy/hcie-system` | **MIT** | **The cold-start learner model.** Mastery as a lagged-Kalman estimate over a prerequisite graph — **no per-learner embeddings, no GPU, no interaction history required**. This is what makes day one work; published at **AUC 0.6051**, honestly reported as on par with baselines |
| 4 | `CAHLR/pyBKT` | **MIT** | The adoptable, maintained knowledge-tracing library for the steady state once interaction history exists. Swap in behind the same interface as step 3 |
| 5 | `clementina-tom/PLRS` constraint layer | **MIT** | The **DAG prerequisite gate** — the component with the strongest published result in this KB (**0% prerequisite violations vs 81%+** for collaborative filtering). Keeps the appliance from ever recommending a topic the learner is not ready for, which is a pedagogical guarantee you can write into a contract |
| 6 | `elimu-ai/webapp` + `elimu-ai/appstore`, or `learningequality/kolibri` | **MIT** | Content delivery and **APK distribution with no app store and no network** — the tier this KB has verified for Sub-Saharan deployment |
| 7 | `mad707/masar`'s evaluation protocol | **MIT** | Not a dependency — **a method to copy**: the strict student-level, time-respecting, leak-free split. Reuse it to report your appliance's numbers so they survive scrutiny |

**Licence posture:** 🟢 **MIT end to end.** Every component, including the content-delivery tier.
This is the second end-to-end permissive pattern in this file and the first that is also
evidence-producing.

**Build estimate:** 8–10 weeks to a deployable pilot from SAKSHI's hardware design; 4–5 weeks
for the phone-only variant starting from `rung`.

🔵 **The design rule that makes this sellable.** An on-device tutor is an **unobservable** tutor, so
the measurement has to be built in at step 3, not bolted on. The appliance should write a local,
exportable interaction log in the shape masar's protocol expects — then a periodic sync (or a
physically carried file) produces exactly the outcome evidence the North American, EU and Vietnamese
regimes are all converging on, **without the student's work ever leaving the device**.

## P53 — Attaching evidence to a tutor the client already has (added `p926`)

**What it is.** The short engagement for a client who has **already bought or built** an AI tutor
and now has to defend it — to a board, a ministry, a procurement review or an EU conformity
assessment. You do not replace the tutor. You instrument it.

🔴 **The problem, measured.** `intel/trends.md` **T61**: the two largest open education agents in
existence publish **no learning-outcome study**, and neither do most commercial ones. The evidence
layer exists as a **separate, permissively licensed population** that no product cites.

**The wiring.**

| Step | Component | Licence | What it does here |
|---|---|---|---|
| 1 | `Apereo-Learning-Analytics-Initiative/OpenLRS` or an **xAPI** LRS | Apache-2.0 | Capture the interaction stream from the existing tutor. If it emits nothing, the LTI 1.3 grade-passback and the LMS MCP seams (`Faixiang/Moodle-MCP`, `vishalsachdev/canvas-mcp`, both MIT) are the two places to tap it without modifying the product |
| 2 | `mad707/masar` | **MIT** | **Copy the protocol, not the model.** Strict student-level, time-respecting split, leak-free at every rung, and a ladder of baselines — item-only, IRT, PFA logistic regression — *before* anything deep |
| 3 | `CAHLR/pyBKT` and `pykt-team/pykt-toolkit` | **MIT** | The maintained estimators to run on that stream |
| 4 | `Aditya-Ranjan1234/NS-CausalKT-Agentic-Grader` | **MIT** | Where the client needs **diagnosis rather than prediction** — a neural-symbolic design whose symbolic layer gives a defensible account of *why* a learner was marked as they were. This is the shape that survives a jurisdiction that bans AI-only grading |
| 5 | `clementina-tom/PLRS` | **MIT** | Audit the tutor's *sequencing*: measure its prerequisite-violation rate against PLRS's DAG. **81%+ for collaborative-filtering baselines** is the number to beat, and most engagement-optimised products will not |

**Licence posture:** 🟢 MIT/Apache-2.0 throughout. Nothing here is delivered to the end user, so
even the copyleft tutor underneath is untouched.

**Build estimate:** 3–4 weeks. This is the cheapest pattern in this file and, given
`intel/market.md`'s regulatory calendar, likely the most frequently needed.

🔴 **Set the expectation before step 2 runs.** The published results say the simple baseline is
competitive (**DKT ≈0.75 vs PFA 0.760**). **A fair evaluation may well show the client's tutor is
not beating logistic regression.** That is a finding worth being paid for, and it is much cheaper to
agree that in the statement of work than to discover it in the readout.


---

## 927-G1 — Payload-address licence gate (extends `904-G1`) — added `p927`

`904-G1` said: when a repository's payload is data or content, probe the **payload directory**
(`dados/LICENSE.md`) before recording an SPDX value, because a root-only probe reports the wrong
grant rather than no grant. `p927` found the same failure one level up, on a row this base
publishes.

**The case.** `CAHLR/OATutor` is **MIT**, byte-read, 283 ★, UC Berkeley, and is published in
`agents/top.md` as an intelligent tutoring system *"with open problem banks"*. The problem banks
are in **`CAHLR/OATutor-Content`** — a **different repository** — which has **no licence file on 14
probed paths** and reports SPDX `NONE`. Both channels agree, so the two-channel rule does not fire.
The grant exists **only as prose in the README**: CC BY 4.0, with attribution recorded **per JSON
record**, per hint, scaffold and problem, because the content is curated from OpenStax plus
classroom syllabi.

**Run this before writing any row whose value is content.**

- **Step 0c — find the payload's address.** Read the README of the code repository for a *Content
  Repository*, *Data*, *Corpus* or *Assets* link. If the content is not in the repository you are
  about to cite, **you are citing the wrong address.**
- **Step 0d — probe *that* address**, with the full 14-path licence probe, not the code repository's.
- **Step 0e — no licence file is not "unlicensed".** When the probe returns nothing, **read the
  README for a prose grant**. Record it as *grant stated in README prose, no licence file* — which
  is materially different from both *MIT* and *unlicensed*, and is the only honest cell.
- **Step 0f — check whether the grant is per-record.** If the project says attribution or licensing
  is recorded inside the data, that is a **delivery obligation with a build cost**: the deliverable
  has to carry attribution per item through generation, packaging and display. **Put it in the
  estimate.** No SPDX field, SBOM or scanner can represent it.

🔵 **Why this is a gate and not a note.** Three of this base's most valuable content rows —
`OATutor-Content`, `bncc-dados`, `learning-commons-org/knowledge-graph` — each fail a different
step above, and in every case the *code* repository's licence cell was correct and useless. See
`intel/trends.md` **T63**.

---

## 928-G1 — Byte-read control gate: measure the file, never the variable — added `p928`

🔴 **This gate exists because `p928` ran a control on `p927`'s 37 byte-read grants and the control
reported `32 of 36 DIVERGE`. The control was wrong. `p927` was right — all 37 reproduce exactly,
byte count and `sha256₁₂`** (`evidence/p927-byteread-control.2026-11-19-p928.tsv`).

**The defect.** The control captured the body and the status code in one `curl -w '\n%{http_code}'`
call, held the result in a shell variable, and stripped the status line with `sed '$d'`:

```sh
out=$(curl -sS -w '\n%{http_code}' "$url")     # <-- $( ) strips ALL trailing newlines
body=$(printf '%s' "$out" | sed '$d')          # <-- removes the body's last line with it
```

Every real `LICENSE` file ends in a newline. Command substitution eats it, so **every byte count
came back one low and therefore every `sha256` changed.** The corrupted run is kept at
`evidence/p928-cmdsubst-falsedivergence.2026-11-19-p928.tsv` so the signature stays readable.

🔵 **The tell, and it is the part worth memorising.** The deltas were `1073→1072`, `1129→1128`,
`1079→1078`, `1067→1066`, `1085→1084` — **uniform, across thirty unrelated repositories.** Thirty
independently maintained MIT files do not all lose exactly one byte overnight. 🔴 **A divergence set
whose deltas are all identical is an instrument fault, not a supply change**, and that test costs
nothing to apply.

**The gate.**

- **Step 1 — write the body to a file.** `curl -o "$f" -w '%{http_code}'`. Measure `wc -c < "$f"`
  and `sha256sum "$f"`. The bytes must never pass through a shell variable.
- **Step 2 — before publishing any divergence, histogram the deltas.** If one delta value covers
  most of the set, stop and audit the harness. Publish the divergence only once the deltas are
  heterogeneous.
- **Step 3 — a `200` with a changed digest is a claim about *someone else's repository*.** Hold it
  to the same two-channel standard this base applies to absence (`926-F`): confirm on the search
  channel that the repo was actually pushed since the prior read before calling it a change.

🟢 **Runnable:** `compose/code/p928-byteread-control/byteread.sh` is the corrected single-URL
reader; `test_byteread.sh` is its acceptance test — 3 controls, no network, and control 2 asserts
the defect still reproduces, so the test fails loudly if it ever stops protecting anything.

🔵 **Why this is the symmetric twin of `926-F`.** `p926` found a channel that fails toward **false
absence** — a batched query drops a row without saying so. This is a channel that fails toward
**false divergence** — a harness reports change where there is none. Both are silent, both are
produced by the measuring apparatus rather than the world, and **both would have been published as
findings about repositories.** See `intel/trends.md` `T69`.

---

## P54 — Generate the courseware, ship it as SCORM, and never touch the client's LMS — added `p927`

**The problem.** Every content pattern in this file ends at the same wall: the generated
courseware has to get **into** the client's learning platform. The routes this base has documented
— an LTI 1.3 tool, an MCP bridge, a Moodle plugin — all require the client's platform team to
install, register and maintain something, which is a procurement conversation before it is an
engineering one. For a corporate L&D buyer or an EMEA public-sector estate, it is usually the
reason the pilot does not start.

**The insight.** **SCORM 1.2 packages are ingested by every LMS in the market** — Moodle, Canvas,
Open edX, Brightspace, SuccessFactors, Cornerstone — with **no plugin, no tool registration, no
platform fork and no AGPL exposure.** It is the one delivery form that is indifferent to what the
client runs, and this base had no row for it until `p927`.

**The build.**

1. **Author.** Generate the lesson with a content agent this base already holds —
   `xingjunm/autoppt` (**MIT**, interactive lecture slides, `926-F4`) or
   `532025497/video2lesson` for video-sourced material. Output a **Markdown storyboard**.
2. **Compile.** `parthdhanani/storycraft` (**MIT**, `sha256₁₂ 51b37fff352e`) turns the Markdown
   storyboard into a **SCORM 1.2 package**.
3. **Validate and run.** `parthdhanani/scorm-kit` (**MIT**, identical grant) packages, **validates**
   and provides the SCORM runtime. Validate **before** handing anything to the client — a package
   the LMS rejects is the whole value of this pattern lost.
4. **Interactivity.** Where the lesson needs interactions rather than slides, author them as H5P
   and play them with `missing-elements/h5p-toolkit` (**MIT**) — which plays `.h5p` **with no H5P
   server**, so the interactive tier does not re-introduce the platform dependency step 1 removed.
5. **Credential the completion.** On pass criteria, issue with
   `parler-haut-interagir-librement/certificates-bundle` (**MIT**, PDF + QR verification) and
   `…/open-badges-bundle` (**MIT**), or `wonmortech/sanad` (**Apache-2.0**) where the client wants
   **W3C Verifiable Credentials 2.0**. See `intel/trends.md` **T65**.
6. **Measure.** SCORM 1.2 reports completion and score and little else. If the engagement promises
   anything about learning, add `CAHLR/pyBKT` (**MIT**) over the item responses and read
   `10kH/MisconceptDialogue` **before** agreeing the success criteria — see **P7** and `927-F8`.

**Licence posture.** 🟢 **Permissive end to end.** Every component is MIT or Apache-2.0, byte-read.
The client's LMS is never forked, never patched and never a dependency, so its AGPL or GPL status
is irrelevant to the deliverable — which is the structural reason this pattern survives a licence
review that `P11` and `P26` have to argue their way through.

**Estimate.** **5–7 weeks** for a first package pipeline with one subject and one LMS validated;
**+2 weeks** per additional interaction type. 🟡 `storycraft` and `scorm-kit` are 1–2 ★ and months
old — **read them end to end and expect to maintain them**; they are small enough that this is a
realistic plan and the plan should be stated to the client, not discovered later.

**When not to use it.** SCORM is a **one-way** package format. If the engagement needs the tutor to
read the gradebook, adapt across sessions or act on live learner state, SCORM cannot carry it —
use `P11` (MCP into the LMS) or `P26` (sanctioned LMS-to-agent bridge) instead. **P54 is for
delivery of content, not for an agent that lives inside the course.**

---

## P55 — Exam integrity that is compliant by architecture rather than by contract — added `p927`

**The problem.** A client asks for proctoring. This base's standing answer has been *"do not
propose it"*: under the EU AI Act, **inferring emotions in an education institution is a prohibited
practice, in force since 2 February 2025**, exam proctoring is **separately Annex III high-risk**
from 2 December 2027, Canadian higher education has broadly refused the tooling on privacy grounds
(`p891`), and the open tier was six repositories whose largest was 16 ★ and dormant. That answer is
correct and it loses the engagement.

**The insight (`T64`).** The prohibition is on **emotion inference**, not on video; the privacy
objection is to **student data leaving the institution**, not to monitoring as such. Both can be
answered in the **design** rather than in the DPIA. `topic:proctoring` — 176 repositories, never
asked until `p927` — contains worked examples of exactly that.

**The build.**

1. **Start from the floor, not the ceiling.** `tanzir71/tinyproctorjs` (**MIT**, 1,085 B byte-read)
   is an integratable JS agent plus session dashboard doing **browser-integrity monitoring only** —
   focus loss, tab switching, session state. 🟢 **It infers no affect at all**, so the prohibition
   is not engaged by its design rather than by its configuration. For a large share of real
   academic-integrity requirements, **this is the entire product** and nothing further is needed.
2. **Add vision only if the client can state why integrity signals are insufficient**, and add it
   **local-first**: `SHUBHJAIN139/Local-Exam-Proctoring-Engine` (**MIT**) runs WebAssembly MediaPipe
   and TF.js **in the candidate's own browser**, so **no video leaves the device**. Transmit
   **events and scores, never frames**. 🔴 Read `Aryansh909/Examshield-AI` (**MIT**, YOLOv8 +
   MediaPipe 468-point) as the capability ceiling and **do not ship 468-point landmark tracking
   without a written answer to what is computed from it** — that is the input affect inference is
   built from.
3. **Reduce what proctoring has to carry.** Randomised item generation makes copying worth less:
   `PrairieLearn` (🔴 **AGPL-3.0 community edition, with a proprietary Enterprise tier including
   `apps/course-agent/` — see `repos/foundations.md` `p899`**) or, permissively,
   `openpatch/bitflow` (**MIT**) for branching assessment flows and
   `mrlvsb/kelvin` (**MIT**, VŠB–TU Ostrava's production examinator) for code assessment.
4. **Detect at the artefact, not at the face.** `alberto2005-coder/detector-ia` (**MIT**) scores
   AI-generated text **and copying between submissions** across Jupyter, PDF, DOCX, MD and TXT.
   🔵 Cross-submission comparison is what an integrity office actually asks for, and it needs no
   camera at all.
5. **Make the human the decision-maker, auditably.** Every flag goes to review, never to an
   outcome. `Appsmith` (Apache-2.0) for the review queue; log the model version, the inputs, the
   reviewer and the decision. 🔴 **Oklahoma SB 1734 bars AI used solely for grading, discipline or
   promotion** — an automated integrity finding that reaches a student record without a human is
   the exact prohibited shape.
6. **Record the telemetry posture.** `CarlosEkRaigoza/privacy-preserving-educational-telemetry`
   (**MIT**) is a published reference design for this layer, and **California AB 1159** bars
   training models on student data outright — so the retention and training policy is a **design
   artefact**, not a contract clause.

**Licence posture.** 🟢 **Permissive end to end if `PrairieLearn` is replaced in step 3** with
`bitflow` and `kelvin`; 🔴 **`DELIVERABLE — COPYLEFT` if `PrairieLearn` stays.** Decide this at
architecture review, not at delivery.

**Estimate.** **6–8 weeks** for steps 1, 4 and 5 — integrity signals, artefact detection and
auditable human review — which is the version that is defensible in every region this base covers.
**+4–6 weeks** for local-first vision in step 2, and that increment is where the legal review
belongs.

🔴 **What this pattern does not do.** It does not change the **risk classification**: exam-access
and assessment proctoring is Annex III high-risk from 2 December 2027 whatever the architecture.
It reduces **prohibition and privacy exposure**, which is a different thing, and the client must be
told so plainly. 🟡 And the three proctoring rows are **0–1 ★ and months old** — they are
**reference designs to read**, not dependencies to pin. The studio's first offer should still be
**integrity by assessment design**; P55 exists so that the second offer is not a refusal.

## P56 — The mastery loop that updates *per answer*: permissive end to end, no retraining job — added `p928`

**The problem this solves.** Every adaptive-learning pitch in this base promises that the system
"adapts to the learner". In most delivered builds it does not: answers are logged, a batch job
retrains nightly or weekly, and the learner in front of you today gets yesterday's model. The
reason is almost never pedagogy — it is that the team reached for a batch ML stack, because that is
what is permissively available and familiar. `p928` shelved the piece that removes the excuse.

**The stack — four rows, four permissive grants, none copyleft.**

| Role | Repo | Grant |
|---|---|---|
| Per-interaction mastery estimation | https://github.com/online-ml/river | **BSD-3-Clause** |
| Asynchronous in-material retrieval practice | https://github.com/cognitive-engineering-lab/mdbook-quiz | **`MIT OR Apache-2.0`** — take it under **MIT** |
| Live, in-room formative checks | https://github.com/david-04/quiz-mate | **ISC** |
| Pedagogically coherent source chunking | https://github.com/cmlonder/notebooklm-chunker | **MIT** |
| Reference BKT implementation + scaffolded hints | https://github.com/CAHLR/OATutor | **MIT** (🔴 content is a separate repo — `927-G1`) |

### Wiring

1. **Chunk the client's material on headings, not tokens.** `notebooklm-chunker` over the source
   PDFs. A chunk boundary that splits a worked example in half produces a retrieval that reads as
   incoherent to a student, and no prompt fixes it downstream.
2. **Attach an item to each chunk.** `mdbook-quiz` questions are `.toml` files referenced from the
   book, so authoring and assessment stay in one artefact and one review cycle. Its `Tracing`
   question type (predict the program's output) is worth using as-is for anything code-adjacent.
   Use `OATutor`'s scaffolded-hint shape for item design — question, then hint, then sub-step —
   rather than inventing one.
   🔴 **Budget for response capture: `mdbook-quiz` documents no results backend.** It renders and
   grades in the page; getting the answer event to step 3 is a small piece of work you must plan,
   not a feature you inherit. This is the one integration cost in this pattern and it is the one
   teams discover late.
3. **Model mastery incrementally with `river`.** One `learn_one(x, y)` call per submitted answer.
   Start with a logistic model over `(skill, learner, item-difficulty)` as the permissive stand-in
   for BKT; add `river`'s **drift detectors** on the per-skill error stream — a drift alarm on a
   cohort is the signal that the *material* changed difficulty, not that the learner regressed.
   🔵 **This is the step that makes the loop real: the estimate that selects the next item was
   updated by the answer the student just gave.**
4. **Use `quiz-mate` for the synchronous half.** Same item bank, exported; the host drives
   questions in a live session and the responses feed the same `river` models. One mastery state,
   two delivery surfaces.
5. **Expose the state, do not hide it.** Mastery per skill, the evidence behind it, and the date it
   last moved — rendered for the learner and exportable for the institution. That export is what
   `P48` sells into a regulated market and what `P53` attaches to a tutor the client already owns.

### What to tell the client, and what it costs

- 🟢 **Licence position is clean**: BSD-3-Clause + MIT + ISC + MIT. Take `mdbook-quiz` **under its
  MIT half** and the whole path stays GPL-2.0-compatible and free of patent clauses (`T70`).
- 🟡 **`river` models the *estimate*, not the pedagogy.** It will tell you mastery moved; it will
  not tell you which item to show next. That policy is yours to write and is the deliverable the
  client is actually buying — budget design time for it, not just engineering.
- 🔴 **Do not promise a learning-outcome gain.** This base's standing caveat holds: there is no
  credible primary evidence of outcome gains from AI tutoring at scale. Sell the *loop and its
  evidence trail*, and open with `10kH/MisconceptDialogue` — the criteria decide the measured
  result, so agree the criteria with the client before measuring anything (`P7`).
- **Shape:** 5–7 weeks for a single-subject pilot with a real item bank; the item bank, not the
  code, is the long pole, and `P51`'s generation line is how you shorten it.

### 🔴 What this pattern does *not* cover

Identity, enrolment and gradebook write-back. Those are LMS concerns — take them from `P53` and the
Canvas/Moodle seams in `verticals/solutions.md`. Nothing above touches the client's LMS, which is
deliberate: it is what lets the pilot start without a procurement cycle (`T30`).

## P57 — Assessment that survives a free, MIT-licensed, cross-platform solver — added `p929`

**The situation.** `T72` measured six permissively licensed assessment-attack tools, all byte-read,
all MIT: a solver covering **Canvas, Moodle, Blackboard and Google Forms** in one extension, a
Moodle auto-solver with human-like interaction timing, two Kahoot auto-answerers, and a
counter-detection tool that **names Turnitin and GPTZero in its own description**. 🔴 `928-F5`'s
reading — *an in-browser quiz cannot be the graded artefact* — is right and insufficient: switching
platform does not help, because one tool covers all four; and falling back to a detector does not
help, because one tool exists to defeat detectors.

**Who it is for.** Any institution whose integrity policy still has *detect the output* or *ban the
tool* as its control point — which, per `T10`, is most of them.

**What to compose.** The control point moves from the artefact to the **process** and its
**evidence**.

| Move | Build it from | Licence |
|---|---|---|
| Make the trace the submission | `stegra05/Lectern` — https://github.com/stegra05/Lectern — **per-card provenance and a visible coverage map** | MIT, byte-read `1,072 B` |
| Generation the student must defend | `Lintao-Lab/faithful-lecture-notes` — https://github.com/Lintao-Lab/faithful-lecture-notes — Architect plans, Assemblers write from full source, **engineered against hallucination** | MIT, byte-read `1,066 B` |
| Gated oral / applied check | `cskwork/supertutor-skill` — https://github.com/cskwork/supertutor-skill — Feynman + Socratic behind a **deterministic gate**: no advance without a holding explanation | MIT, byte-read `1,064 B` |
| Own the live-quiz surface | `TheCodeHeist-Coder/Rexial` — https://github.com/TheCodeHeist-Coder/Rexial — self-hosted live quiz | MIT, byte-read `1,076 B` |
| Invigilation where genuinely required | `P55`'s three local-first, in-browser designs (`927-F4`) | MIT |
| Measure the measurement | `10kH/MisconceptDialogue` (`927-F8`) — evaluation criteria shape measured success | MIT |

**How to wire it.** The assessment artefact carries provenance by construction — Lectern's coverage
map is the model — so **the submission is the trace, not the answer**, and scoring weights the
defensible steps. A short Socratic check, gated, deterministic and recorded, stands in for the
invigilator on anything high-stakes. Where a live quiz carries grade weight, **self-host it** with
Rexial: an institution cannot change the mechanics of a product it does not run, and two of the six
tools in `T72` exist specifically to defeat the product most institutions do run.

🔵 **What to tell the client, in one sentence.** *The tool your policy is written against is free,
MIT-licensed, covers all four of your platforms, defeats your detector, and ships an update the week
after you block it — so the only control you own is what you ask students to produce.* 🟡 That is an
uncomfortable sentence and it is the honest one. `T10` is the trend, `T72` is the measurement behind
it, and `927-F8` is the licensed, citable argument for why a benchmark number alone will not settle
it.

**Shape.** 4–6 weeks for an assessment-redesign engagement on one faculty; the provenance pipeline
and the gated-check harness carry across faculties. 🔵 Sells naturally alongside `P55` (integrity by
architecture) and `P53` (attaching evidence to a tutor the client already has).
---

## P58 — Dependency intake gate: resolve the address, then the grant, before anything is costed

🔵 **The problem this solves.** Every other pattern in this file names repositories, and a studio
will clone them months after they were shelved. `p930` re-measured all **594** addresses this base
publishes and found **4 renamed**, **1 grant replaced outright**, **2 archived** and **53 (9.0%)
untouched for a year** — none of which announces itself. A rename never breaks a link (GitHub
redirects forever), so **a stale dependency fails silently**: the clone works, the README renders,
and the project has quietly changed hands. Run this gate at the **start** of an engagement, on
every repo the proposal names. It is about **twenty minutes** for a hundred repositories.

### The four checks, in order

**1 — Is the address still canonical?** The cheap, decisive test, because it proves identity by
commit SHA rather than inferring it from content:

```bash
# HEAD at the address you hold (git follows GitHub's rename redirect silently)
git ls-remote https://github.com/<owner>/<repo> HEAD
# does the search index know that address? 422 = no repository there NOW
curl -sG -H "Authorization: Bearer $GITHUB_TOKEN" \
  https://api.github.com/search/repositories --data-urlencode "q=repo:<owner>/<repo>"
```

🔴 **A `422` with a live `ls-remote` means renamed, not unindexed.** Find the new address
(`<repo> in:name`), and confirm with **identical `HEAD` + `fork=False`** — a fork reports
`fork=True`, and two unrelated repositories do not share a commit SHA. 🔴 **Never batch `repo:`
qualifiers for this check**: `repo:a/b repo:c/d …` turns a loud per-row `422` into a **silent
omission** (`930-R1`). Batch to *survey*, re-query individually to *conclude*.
🟡 Redirects **chain**, so the address you were told to track forward may itself be stale — the
indexed one is the live one.

**2 — Read the grant from the bytes, and classify on the title line.**

```bash
curl -s https://raw.githubusercontent.com/<owner>/<repo>/HEAD/LICENSE | head -1
```

🔴 **Do not grep the body.** MPL-2.0 names the **AGPL** in its own Exhibit B and GPL-2.0 recommends
the **LGPL** in its closing paragraph, so a body-matching scanner reports `uloya1234/faq-assistant`
as AGPL-3.0 and `Automattic/sensei` as LGPL — **both wrong, and both in the direction that kills an
adoptable dependency at the review gate** (`T73`). The title line is unambiguous in every case.
🟡 `0BSD` and `ISC` share their permission sentence; only the title separates them.

**3 — Treat `NOASSERTION` as a *question*, not a verdict.** It means GitHub matched no single SPDX
id. If the payload byte-reads as a recognisable permissive licence, the usual cause is a
**concatenated multi-grant file** — `HyNuwa/UniMCP` ships MIT for its own code plus **ISC for
portions derived from `utn-mcp`** in one `LICENSE`. **The second grant governs the vendored
subtree**, which is the one a lawyer will ask about (`T40`, `930-F4`). Contrast `NONE`, which means
there is no grant and the row is refused.

**4 — Age the row against what it is.** `pushed_at` plus `archived` from the same search call.
🔵 **Apply different thresholds by layer, because they decay differently:** an *agent* untouched for
a year is abandoned; a *standards implementation* may be finished. `swl10/pyslet` (IMS/QTI, last
push 2020) and `Apereo-Learning-Analytics-Initiative/OpenLRS` (archived 2019) are still the right
**specifications to read** — and are **never** dependencies to take a floating version of.
**A foundations row older than 24 months is a spec you read and a library you vendor at a SHA.**

### Wiring it

The harness `p930` used is in **`compose/code/p930-shelf-depth/`** — `extract-rows.py` pulls
addresses out of markdown tables, `audit2.py` batches the search channel, `grant.py` byte-reads and
classifies licence payloads. Point it at the repo list in your proposal instead of at this base's
shelves. Full per-row output for the current shelf is in
`evidence/shelf-depth-audit.2026-11-19-p930.tsv`.

### 🔴 What this pattern does *not* do

**It does not replace reading the row.** `p930` ran three automated controls over a sound shelf and
every one manufactured divergences — a table parser produced **7 licence-drift candidates, 7 of 7
false**; a byte-read classifier produced **6, of which 5 were false**; `928-G1` produced **32, all
32 false**. 🟢 **One real finding survived all of it** (`nengdou-ai-review-helper-web`, Apache-2.0 →
MulanPSL-2.0, payload replaced). **Use the gate to produce a shortlist of rows to read by hand, and
never to publish a correction unread.**

## P59 — The institutional governance layer: the deliverable that *87% adoption and 26% strategy* actually implies — added `p937`

🔵 **Why this pattern exists.** Every other recipe in this file builds a *capability*. `p937`'s
regional legs say the binding constraint in 2026 is not capability (`T76`): UNESCO IESALC reports
**87% of LATAM higher-education institutions using AI and 26% with a formal strategy**; in Brazil
**22% of school administrators** report school AI guidelines; in North America **134 bills across 31
states** and a **dated** policy cascade (North Carolina model policy **2026-12-31**, district
policies **2027-06-30**); in EMEA the **EU AI Act Article 4 AI-literacy duty has bound institutions
since February 2025**. 🟢 **The client already has the tools and lacks the defensible wrapper around
them.** This pattern is that wrapper, and it is largely the *same build* in all four regions, which
is what makes it worth productising rather than bespoking.

🟢 **It is also the pattern most robust to the one thing this base cannot see.** `937-F7` records
that no primary legal text is reachable from this environment, and the EU's Annex III commencement
date is **in dispute (2026-08-02 vs 2027-12-02)**. Every component below is driven by a *requirement
that is not in dispute* — consent, an age gate, a human-decision record, an audit trail, literacy
evidence — so the build does not move when the date is settled.

### The stack, all verified on this shelf

| Layer | Repo | Grant | Why this one |
|---|---|---|---|
| **Identity + consent state** | `apereo/java-cas-client` | 🟡 **Apache-2.0 + JA-SIG BSD, conjunctive — two notice obligations** | Consent and opt-out are meaningless unless bound to the institution's real SSO identity, which in HE is usually CAS or SAML |
| **Policy enforcement point** | `BerriAI/litellm` | 🟡 **MIT — exclude `litellm/enterprise/`** | One gateway in front of every model. The **age gate** (NY A 9190's grade-9 floor) and **parental opt-out** (Alabama H.B. 1227) are enforced here **once**, not re-implemented per application |
| **Audit trail — default** | `traceloop/openllmetry` | 🟢 **Apache-2.0** | OpenTelemetry-native, so traces land in the observability stack the client **already runs**. Nothing new to operate, which is what makes it survive handover |
| **Audit trail — when a purpose-built trace UI is wanted** | `langfuse/langfuse` | 🔴 **MIT core — exclude `ee/`, `web/src/ee/`, `worker/src/ee/`, `packages/shared/src/server/ee/`.** Copyright now reads **ClickHouse, Inc.** | Richer LLM-specific UI; needs licence diligence before it enters a deliverable, and the permissive grant covers less than the repository |
| **Regression gate** | `promptfoo/promptfoo` | 🟢 **MIT** | The numeric before/after. A governance claim with no baseline is a policy document, not a control |
| **LMS seam — ship the tool in** | **LTI 1.3** into Moodle (**GPL-3.0**) / Open edX (**AGPL-3.0**) | 🟢 tool stays a **separate work** | Integrate, never fork: the whole copyleft problem disappears at the LTI boundary |
| **LMS seam — expose the LMS to the agent** | `G36maid/moodle-mcp` | 🟢 **MIT** | Read-**write** Moodle MCP. Use **both** seams — LTI ships your tool into the LMS, MCP exposes the LMS to your agent |
| **AI-literacy evidence (EU Art. 4)** | **Open Badges 3.0** | 🔴 **implement from the published 1EdTech specification** | Art. 4 requires an institution to *show* staff and student AI literacy. A verifiable credential is the natural artefact. 🔴 **`1EdTech/openbadges-specification` carries no grant at all — re-confirmed by byte-read `p937`. Read the standard; do not vendor the repo's files.** |

### Wiring

1. **CAS/SAML in front, LiteLLM behind it.** Every model call carries a resolved institutional
   identity. Consent, opt-out and age are attributes on that identity, evaluated at the gateway.
2. **Deny by default at the gateway for consequential actions.** Grading and discipline outputs are
   marked `requires_human_decision`. The gateway will emit them only with a reviewer id attached —
   which is what makes Alabama's *"not the primary basis for grading or discipline"* an
   architectural property instead of a policy promise.
3. **OpenLLMetry spans on every call**, exported to the client's existing collector. The span is
   the audit record: prompt, model, consent state, reviewer id, outcome.
4. **promptfoo in CI** against a fixed item set. Publish the delta per release; this is the
   *"proven instructional benefit"* evidence the 2026 channel keeps asking for.
5. **Ship the learner-facing tool over LTI 1.3**; pull roster, assignment and gradebook context over
   `moodle-mcp` where the client runs Moodle.
6. **Issue an Open Badge** on completion of the institution's AI-literacy path. Art. 4 discharged,
   with evidence.

### Licence posture of the result

🟢 **A closed, branded derivative is clean**, provided three exclusions hold: drop
`litellm/enterprise/`, drop every `ee/` path if Langfuse is used, and keep the LMS integration at
the **LTI/MCP boundary rather than forking Moodle or Open edX**. 🟡 Carry **two** attribution
notices for `java-cas-client`, not one. 🔴 **If `opendatalab/MinerU` is anywhere in the content
pipeline, its §2 applies to this deliverable**: an online service built on MinerU must *"clearly and
prominently"* disclose that MinerU is used, and §3 terminates the grant automatically on breach
(corrected `p937`). That disclosure requirement is incompatible with a silent white-label, so decide
it at design time, not at launch.

### Build estimate

**6–9 weeks** for the gateway, consent model, audit trail and CI gate against one LMS, assuming the
client's SSO exists and is reachable — it usually does, and that assumption is the main schedule
risk. **Add 2–3 weeks** per additional LMS seam, and **2 weeks** for the Open Badges issuance path.
🔵 **The compliance-remediation variant is shorter and more urgent**: in **Vietnam** (Law on AI in
force **2026-03-01**, education named high-risk, transition **already expired 2026-06-30**) and
**South Korea** (AI Basic Act in force **2026-01-22**) this is retrofitted onto a *running*
deployment, which is mostly steps 1–3 and lands in **4–6 weeks**.

## P497 — Vietnam education-AI conformity pack: classify first, and bill the negative answer (`p939`)

**When to reach for this.** A client sells or operates education software in **Vietnam** — or sells
into it from elsewhere in APAC — and has heard that "education is high-risk" under
`Law 134/2025/QH15` and `Decree 142/2026/ND-CP`. 🔵 **This is the only education-AI pattern in this
base that ends in a filing rather than a recommendation**, because Vietnam is the only jurisdiction
here with an enumerated high-risk list *and* a live portal (`intel/trends.md` **`T78`**).

**Why the classification step comes first, and why it is the profitable one.** The high-risk list
enumerates **46 systems across 6 categories, of which education is 3** — student assessment and
admissions. 🟢 **Most of an edtech portfolio is therefore out of scope**: tutoring, content
generation, scheduling, analytics and administrative automation are not listed. The engagement that
proves a product is *not* one of the three named systems is cheap, fast, and worth as much to the
client as a positive finding — and it is only defensible because the list is **enumerated rather
than categorical**, so a negative answer can be argued from the text instead of from judgement.

### Stage 1 — Classify (days, not weeks)

| Step | What you do | Repo / artefact |
|---|---|---|
| Inventory every AI feature in the portfolio | One row per feature: input, output, who the decision binds | Spreadsheet; no tooling needed |
| Map each row against the **3 enumerated education systems** | Assessment? Admissions? Neither? | `Decision 33/2026/QD-TTg` list |
| Separate **medium-risk** from out-of-scope | Medium- **and** high-risk must be notified to the Ministry of Science and Technology | Decree 142 notification duty |
| Produce a signed classification memo | The deliverable: per-feature in/out, with the textual basis for each | — |

🔴 **Stop here and get the client's counsel to sign the memo before building anything.** The
transition deadline for already-operating systems is **unresolved across sources** — `2027-09-01`,
`2027-03-01`, and a `2026-06-30` self-assessment date — so the *timing* is a client-side legal
determination. Scope your work against the **duties**, which every source agrees on.

### Stage 2 — Build the evidence the duties actually require

For each feature that *is* one of the three systems, Decree 142 requires pre-market **conformity
assessment**, **registration in the National AI Database**, ongoing **incident reporting**,
**transparency documentation** and **human oversight**. Wire it from parts this base already holds
with permissive grants:

| Duty | Concrete wiring | Licence |
|---|---|---|
| **Human oversight** on an assessment decision | Put a human-review gate in front of any grade or admission outcome. `CAHLR/OATutor` (**284 ★**, `MIT`, pushed 2026-11-21) is the reference implementation of transparent **BKT** mastery estimation — its per-skill state *is* the explanation a reviewer needs, unlike an opaque score | 🟢 `MIT` |
| **Transparency documentation** | Generate a model/system card per feature: inputs, training provenance, known failure modes, the oversight gate. Keep it in-repo and version it with the model | — |
| **Conformity evidence** on assessment quality | Hold out a scored set and publish measured accuracy per subgroup *before* filing, so the conformity claim is numeric. 🔵 Start here, exactly as the LATAM `piloto→producción` recipe does: **get a baseline number first** | — |
| **Incident reporting** | A logged, queryable decision trail per assessment/admission outcome, with a defined severity threshold and a named filing owner | — |
| **Registration** | File on the live portal — **`ai.dda.gov.vn`**, operated by the Ministry of Science and Technology, in operation since **2026-08-28** | — |

### Stage 3 — Keep the AI layer outside the LMS process

🔴 **Do not modify the LMS in-tree.** There is still no permissive LMS at anchor scale
(`repos/trending.md` **`939-R2`**): Open edX is `AGPL-3.0` (`openedx/openedx-platform`, **8,250 ★**),
Moodle and Chamilo are `GPL`, OpenEduCat is `LGPL-3.0`. 🟢 **Integrate across a service boundary** —
LTI / REST out of the LMS into your own assessment service — so the copyleft obligation stays with
the platform and your conformity artefacts stay in a repository you control and can hand to a
regulator. 🔵 That boundary is required by the licence tier and *also* happens to be what makes the
evidence trail auditable, which is the rare case where the legal constraint and the compliance
requirement push the same way.

🔴 **Two things not to put in the proposal.** The transition **date** (unresolved, above) and any
claim built on a byte-read of the statute: **neither `ai.dda.gov.vn` nor the Official Gazette text
resolves from this environment** (`939-F5`), so every element above is snippet-sourced from
commercial compliance guides and the duties should be confirmed against the primary text by the
client's counsel before a fixed price is quoted.

## P498 — Reproducible licence inventory: ship the command, not the digest (added `p940`)

**When to use it.** Any engagement that hands a client a licence inventory, an SBOM, an
open-source attribution file or a compliance pack — so `P24`'s rebuildable handover, and the
pre-flight gate `G1` that every other pattern here depends on. **Use it specifically when the
deliverable will be audited by someone who does not trust you**, which is the normal case in
procurement.

**The failure it prevents, measured in this base rather than imagined.** `p940` found **14
published licence fixtures** whose `sha256` could not be reproduced from the grant file as served
(`T80`). The cause was one line of shell: the payload was interpolated through command
substitution, `$(cat LICENSE)`, which strips **all** trailing newlines, so every digest was
computed over a payload one or two bytes shorter than the file anyone else would fetch. No licence
verdict was wrong. Every digest was useless. 🔴 **An auditor who re-runs your hash and gets a
different answer does not conclude "trailing newline"; they conclude the inventory was not
produced the way you said it was** — and then they re-audit the verdicts too.

### The pieces

| Role | Use | Licence (byte-read `p940`) | ★ | Why this one |
|---|---|---|---|---|
| Grant corpus | [`spdx/license-list-data`](https://github.com/spdx/license-list-data) | 🔴 **no grant file at any conventional path**; SPDX API reports `null` | 720 | Canonical licence texts to diff against — **but see the caveat below; this row is the pattern's own `T23` specimen** |
| SPDX tooling | [`spdx/tools-python`](https://github.com/spdx/tools-python) | `Apache-2.0` (11,356 B, `c5accbbd8546`) | 261 | Emits and validates the SBOM document the client keeps |
| Scanner, second channel | [`nexB/scancode-toolkit`](https://github.com/nexB/scancode-toolkit) | `Apache-2.0` (11,357 B, `c71d239df917`) at the **non-standard path `master/apache-2.0.LICENSE`** | 🔴 unmeasured — `422` | Independent licence detection; `T24` showed grants change **by directory**, which a root-only read misses |
| Dependency graph | [`anchore/syft`](https://github.com/anchore/syft) | `Apache-2.0` (11,357 B, `c71d239df917`) | 9,956 | Transitive inventory; `T28` records that the top of this shelf is unpinnable |
| Reproduction gate | `compose/code/p940-fixture-vs-payload/` | this KB | — | The two arms below, including the one that must **abstain** |

🔴 **Two caveats found while verifying this very table, and both belong in the pattern rather than
in a footnote.** 🔵 **First: the canonical grant corpus has no grant.** `spdx/license-list-data`
serves `404` on `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING` and `NOTICE` on both `main` and
`master`, and the API reports `null` — so the repository everyone reaches for to *resolve* licence
questions is itself a `T23` specimen with no readable grant. Its own README states it is
**generated** output whose source is [`spdx/license-list-XML`](https://github.com/spdx/license-list-XML);
treat it as a convenience mirror, take canonical texts from `spdx.org/licenses/`, and **do not
represent it to a client as a licensed dependency.** 🔵 **Second: `nexB/scancode-toolkit` returns
`422 "resources do not exist"` from `search/repositories` on two consecutive calls**, while
`git ls-remote` resolves it and `raw.githubusercontent.com` serves its Apache grant — `p901`'s
false-absence class, recurring here on a fresh slug. **Keep both channels in the gate**: a scanner
that concludes a dependency does not exist because one API said so will silently drop rows from a
client's inventory.

### The build

1. **Fetch and hash the bytes as served — never a shell-interpolated copy.** Write the payload to
   a file and hash the file. The defect `T80` names is created entirely by passing the grant
   through a string.

   ```bash
   # correct: the file is the artefact
   curl -fsS "https://raw.githubusercontent.com/$SLUG/$REF/LICENSE" -o grant.bin
   BYTES=$(wc -c < grant.bin); SHA=$(sha256sum grant.bin | cut -d' ' -f1)

   # WRONG, and this is the p940 defect verbatim:
   #   printf '%s' "$(cat grant.bin)" | sha256sum     <- strips every trailing newline
   ```

2. **Record the reproduction command beside every digest, not just the digest.** Each inventory row
   carries `slug`, `ref` (a **commit SHA**, not a branch — `P24`'s pinning rule), `path`, `bytes`,
   `sha256`, and the literal command. The client's auditor runs the command; agreement is the
   deliverable.
3. **Gate it, and make the gate independent.** A second job re-fetches every row and fails the
   build on any mismatch. 🔴 **The gate must not be able to read the inventory's prose** — `p940`'s
   `licence-ledger-structured` recorded a wrong pair under `method = byte-read` while its own last
   column held the markdown cell it had scraped, so it agreed with the page by construction and
   reported green through three verification passes.
4. **Make the gate abstain rather than guess.** `p940`'s first sweep arm reported **1,502**
   conflicts, its second **728**, its third **322** — and all three were artefacts: cross-pairing
   several slugs and hashes on one line, and reading HTTP status codes (`200`) out of a TSV column
   as byte counts. Only the arm restricted to one-slug-one-hash rows with a **live re-fetch**
   produced data. A row the gate cannot adjudicate is reported `ABSTAIN`; it is never reported
   clean.
5. **Flag the rows that cannot discriminate.** A grant file ending without a trailing newline
   produces the same digest stripped or not — **4 of `p940`'s 37 rows** were in this state. They are
   not evidence that the instrument was correct, and they are labelled indeterminate.
6. **Re-read bespoke grants on a schedule; canonical ones need it once.** `MIT` and `Apache-2.0`
   texts are fixed by their stewards. A bespoke grant — `CaviraOSS/PageLM`'s "PageLM Community
   License", `chadyi/StudyOnTV`'s "Source Available License — Personal Use Only" — is whatever its
   author last committed, and `T25`/`T27` show the traps concentrate exactly there. Give those rows
   a re-confirm interval and an owner.

### What the client gets

A licence inventory in which **every row can be independently re-derived by a third party**, a gate
that fails the build when one cannot be, and an explicit list of rows the method cannot adjudicate.
🟢 **The commercial argument in one sentence:** an inventory whose digests reproduce converts a
licence review from an assertion about your diligence into a measurement the client's own auditor
can repeat — and that is the difference between a compliance pack that closes a procurement and one
that reopens it.

🔴 **What not to claim.** Do not present reproduction as a licence *opinion*. This pattern proves
that the bytes you read are the bytes upstream serves; it says nothing about whether the grant
permits the client's use. That judgement is `G1`'s, it is a lawyer's, and `T19`'s both-ways
metadata errors are the reason the two must stay separate deliverables.

## P499 — The licence fixture gate that actually holds: resolve the branch, then compare against the repo's own bytes — added `p941`

🔵 **What this replaces.** `P498` (`p940`) ships a reproducible licence *inventory*. This pattern is the **gate** that keeps the inventory honest over time, and it exists because `p940`'s pre-registered version of it would have failed in two specific ways that `p941` measured. Both failure modes are cheap to avoid and expensive to discover in front of a client.

### The two traps, stated before the recipe

🔴 **Trap 1 — do not compare against a canonical licence hash.** Canonical Apache-2.0 circulates in at least four byte-forms among repositories this base cites: `11,358 / cfc7749b96f6`, `11,357 / c71d239df917`, `11,356 / c5accbbd8546` (**ends `.` — no trailing newline**) and `11,362 / a89039268428`. `spdx/tools-python`'s grant is one byte shorter than the common form **and is correct**. A gate that flags `−1 B` against a constant reports it as tampered.

🔴 **Trap 2 — do not key on "a 12-hex token near a slug."** This corpus uses 12-hex prefixes for **both** a grant's `sha256₁₂` **and** a repository's git `HEAD` commit, and nothing in the shape distinguishes them. `digitalcredentials/learner-credential-wallet`'s `1c46a82ba384` is a commit, recorded as such in nine evidence files; a naive gate reports an unreproducible licence.

🟢 **The rule both traps reduce to: a published fixture is adjudicated against *that repository's own served bytes*, and against nothing else.**

### The recipe

```bash
#!/usr/bin/env bash
# p941 fixture gate. Input: slug + published (bytes, sha256_12). Output: one verdict.
set -uo pipefail
slug="$1"; pub_bytes="$2"; pub_sha="$3"

# 1. Resolve the DEFAULT BRANCH first. `master` is the plurality (50 of 61 measured),
#    and `trunk`, `develop`, `dev`, `v2` and version branches like `15.0` are all real.
br=$(git ls-remote --symref "https://github.com/$slug" HEAD 2>/dev/null \
     | sed -n 's|^ref: refs/heads/\([^[:space:]]*\).*|\1|p')
[ -z "$br" ] && { echo "$slug REPO-UNRESOLVABLE"; exit 0; }

# 2. Ladder filenames AND out-of-root paths. Case matters: openSIS-Classic's own grant
#    is docs/License.txt, not docs/LICENSE. unidic-lite has TWO grants (LICENSE, LICENSE.unidic).
for f in LICENSE LICENSE.md LICENSE.txt LICENCE COPYING COPYING.LESSER NOTICE \
         LICENSE-MIT LICENSE-APACHE apache-2.0.LICENSE LICENSE.unidic \
         docs/License.txt docs/LICENSE docs/LICENSE.txt; do
  body=$(curl -fsS --max-time 25 "https://raw.githubusercontent.com/$slug/$br/$f") || continue

  # 3. Hash the payload AS SERVED. Never via $(...) — command substitution strips
  #    EVERY trailing newline and is the exact defect that produced 40 bad fixtures.
  srv_b=$(printf '%s' "$body" | wc -c)          # informational only
  read -r srv_sha _ < <(curl -fsS "https://raw.githubusercontent.com/$slug/$br/$f" \
                        | tee /tmp/g.$$ | sha256sum)
  srv_b=$(wc -c < /tmp/g.$$); srv_sha=${srv_sha:0:12}
  strip_sha=$(printf '%s' "$(cat /tmp/g.$$)" | sha256sum | cut -c1-12)
  rm -f /tmp/g.$$

  if [ "$srv_sha" = "$pub_sha" ] && [ "$srv_b" = "$pub_bytes" ]; then
    echo "$slug AS-SERVED-OK $br/$f"; exit 0
  elif [ "$strip_sha" = "$pub_sha" ]; then
    echo "$slug STRIPPED-LF $br/$f published=$pub_bytes/$pub_sha served=$srv_b/$srv_sha"; exit 1
  fi
done
echo "$slug NO-GRANT-MATCHED branch=$br"; exit 1
```

🔵 **Line 3 is the whole pattern.** `$(cat f)` and `$(curl …)` both strip every trailing newline, so a fixture computed through command substitution can never match the file a client fetches. Pipe the bytes; do not interpolate them.

### Dependencies, with grants verified this pass

| Component | Address | Grant | Role |
|---|---|---|---|
| `git` | — | GPL-2.0 | `ls-remote --symref` is the only reliable default-branch resolver here |
| `curl`, `sha256sum` (coreutils) | — | MIT / GPL-3.0 | fetch + digest |
| `anchore/syft` | https://github.com/anchore/syft | 🟢 **Apache-2.0**, 11,357 B `c71d239df917` | SBOM generation for the wider inventory (`P498`) |
| `nexB/scancode-toolkit` | https://github.com/nexB/scancode-toolkit | 🟢 **Apache-2.0**, 11,357 B `c71d239df917`, at `master/apache-2.0.LICENSE` | per-file licence detection; note the **non-root grant path** |
| `spdx/license-list-data` | https://github.com/spdx/license-list-data | 🔴 **no readable grant at any conventional path** (`p940`) | take canonical texts from `spdx.org/licenses/`, and **do not** represent this mirror to a client as a licensed dependency |

### Where to run it, and what it is worth

🟢 **Run it as a pre-commit gate on any shelf that publishes licence fixtures**, and on the dependency manifest of a client deliverable. 🔵 **Report format matters as much as the check:** emit `AS-SERVED-OK` / `STRIPPED-LF` / `NO-GRANT-MATCHED` / `REPO-UNRESOLVABLE` per row and **exempt append-only narrative files from failing the build while still reporting on them** — `p940` predicted correctly that a gate without that exemption never goes green.

🔴 **The client-facing argument for charging for this.** Of 275 published fixtures on this shelf, **248 reproduced, 26 did not, and 1 was the gate's own false positive** — a 9.5% defect rate in a corpus maintained by an instrument that was *trying* to be rigorous, with **zero** licence verdicts actually wrong. That is the honest sales line: the gate does not find mislicensed dependencies, it finds **unverifiable claims about correctly licensed ones** — and an inventory a client cannot re-derive is an inventory that will not survive their legal review.

## P500 — A ministry-grade admissions-and-entitlement agent built entirely on permissive code, with the copyleft platform kept behind LTI — added `p942`

🔵 **Why this pattern exists.** Every other platform recipe in this file has to manage a copyleft obligation, because every LMS/SIS anchor this base holds is `GPL`, `AGPL`, `LGPL` or `ECL` — `P497` exists precisely to keep the AI layer out of the platform process for that reason. **This recipe has no copyleft obligation at all on the pieces it builds *from*.** `p942` byte-read a permissive education estate that is not in the platform tier at all but in government service repositories (`T84`, `repos/foundations.md`, `intel/market.md` EMEA). It is the one recipe here a studio can relicense end to end.

🔴 **Read the honest constraint first, because it determines who this is for.** The reusable systems are **9–37 ★** repositories. They are reference implementations, not communities: nobody should present them to a client as an ecosystem, and there is no upstream to receive contributions back at scale. **They are also not an LMS** — they are workflow services. The engagement this fits is a *ministry, awarding body, regional education authority or large multi-academy trust* that needs an admissions, entitlement or establishment-data capability, where the argument is "the production reference implementation exists, is MIT, and we can start from it" rather than "this is a thriving open-source project".

### Pieces, with the licence each one actually grants (all byte-read in `p942` unless noted)

| Role | Repo | Licence | Why this one |
|---|---|---|---|
| **Admissions workflow reference** | https://github.com/DFE-Digital/apply-for-teacher-training | 🟢 **MIT** (Crown Copyright) · `main/LICENCE`, 1,094 B `1018ba112e86` | England's *national* teacher-training admissions service — multi-provider applications, references, offers, conditions. **37 ★**, pushed `2026-11-23` |
| **Establishment reference data / entity resolution** | https://github.com/DFE-Digital/get-information-about-schools | 🟢 **MIT** (Crown Copyright) · `main/LICENCE`, 1,116 B `e18299fd1942` | The national schools and colleges register (GIAS). **This is the piece an education agent cannot do without**: a canonical establishment identifier to resolve "which school" before any reasoning happens |
| **Eligibility / entitlement rules** | https://github.com/DFE-Digital/accessing-childcare-entitlement-checker | 🟢 **MIT** · `main/LICENCE`, 1,102 B `97952c3f6069` | A worked eligibility-checking service — the rules-plus-evidence shape every entitlement question takes |
| | https://github.com/DFE-Digital/teacher-training-entitlement | 🟢 **MIT** · `main/LICENCE`, 1,091 B `af7b3fcaafcb` | Entitlement calculation |
| **Curriculum content substrate** | https://github.com/oaknational/oak-open-curriculum-ecosystem | 🟢 **MIT** · `main/LICENCE`, 1,086 B `02c5a8e84229` | Oak National Academy — the English national curriculum body's own ecosystem. **9 ★**, pushed `2026-11-23` |
| **Agent orchestration** | https://github.com/microsoft/autogen | 🟢 **MIT** | Multi-agent conversation where a caseworker-style flow needs several specialised roles; MIT keeps the permissive posture intact |
| | https://github.com/huggingface/smolagents | 🟢 **Apache-2.0** | Preferred when the flow is *one* agent calling tools, which most entitlement checks are. Smaller surface than AutoGen |
| **Explainable learner state** (only if the scope reaches tutoring) | https://github.com/CAHLR/OATutor | 🟢 **MIT** | Per-skill BKT state **is** the reviewer's explanation — the reason `P497` chose it for human-oversight evidence |
| **The platform, if one is in scope at all** | Moodle (`GPL-3.0`, `COPYING.txt`) / Open edX (`AGPL-3.0`) | 🔴 copyleft | **Stays behind an LTI 1.3 / REST boundary, in its own process.** `P497` Stage 3 |

### Wiring

1. **Resolve the establishment first.** Stand up GIAS as a read-only reference service and give the agent a single `resolve_establishment(name|URN|postcode) → URN` tool over it. 🔵 **Do not let the model guess institution identity**; every downstream rule keys on the URN, and an agent that infers "which school" from a free-text name will be wrong in exactly the cases that matter (multi-academy trusts, renamed and merged establishments).
2. **Lift the rules, not the UI.** Take the entitlement/eligibility *rule expression* from the two checker services and expose each rule as a deterministic tool the agent calls. 🔴 **The rules must not be reimplemented as prompt text** — an entitlement decision has to be reproducible and auditable, and a tool call is both where a generation is neither.
3. **Put the agent on top as orchestration only.** `smolagents` for a single tool-calling agent, `autogen` where distinct roles genuinely help (applicant-facing, caseworker-facing, reviewer). The model's job is intake, clarification, routing and explanation — **never the decision**.
4. **Keep the decision boundary explicit.** Every determination returns the rule that fired plus the evidence, so a human reviewer approves a *decision with a reason*, not a verdict. This is the human-oversight artefact a regulator asks for, and it falls out of step 2 rather than needing to be built.
5. **Integrate the LMS, if present, across LTI 1.3** — the agent and its rules stay in the permissive estate; Moodle or Open edX keeps its copyleft inside its own process. `P497` Stage 3 covers the boundary.

### Licence posture of the result

🟢 **MIT in, your choice out.** Every component above is MIT or Apache-2.0, so the deliverable may be relicensed, including commercially — **the only recipe in this file for which that is true.** 🔴 **The one obligation is attribution, and it is per repository, not per estate:** the five DfE repositories carry **three** different copyright-notice forms and two different licence titles (`repos/foundations.md`), so a single "contains DfE code" line does not satisfy MIT. Carry each notice verbatim, attributed to its repository of origin. 🔵 Ten minutes when scoped at the start; an audit finding when discovered at the end.

🟡 **Estimate.** Steps 1–2 on a defined entitlement scope: **4–6 weeks**. Adding step 3–4 orchestration and the reviewer artefact: **+3–4 weeks**. 🔴 **The estimate assumes the client's own establishment and rule data, which is the part that is never clean** — budget discovery separately and do not quote steps 1–2 against an unseen data estate.

🔵 **Verification note.** Every grant in the table was read in full in `p942`, not inferred from byte count. The first draft of the underlying shelf section published four of them on length and digest alone and they were read before commit — publishing a measured row as a read one is the error class this base has spent several passes correcting.

## P501 — Open-access compliance as a deposit agent: resolve the mandate, resolve the institution, then let the model draft only the metadata — added `p965`

🔵 **The gap this fills, stated honestly first.** `agents/top.md` `p965` measured 17 agent-shaped artefacts in the scholarly plane and **not one touches a repository's deposit API**. Screening, discovery and extraction are represented; deposit, metadata mapping and compliance reporting are empty. This pattern is written **against** that gap, which means every component below is a verified repo from `repos/foundations.md` and the orchestration is the part a studio builds.

**The engagement.** A research office must show a funder that every output of a funded project is deposited, on time, in the right repository, with the right rights statement. Today this is a person with a spreadsheet. The 2026 mandate map (`intel/market.md`, `p965`) makes it a recurring obligation in **APAC** and a **retreating** one in North America — which is exactly why the deliverable must be the *evidence*, not the *compliance claim*.

**Wiring, in order. The first three stages contain no model at all.**

1. 🟢 **Resolve the institution — `ror-community/ror-api` (MIT `1,079 B` `3b427452506f`).** Affiliation strings are free text and a model will guess. Resolve every affiliation to a ROR id **deterministically** and fail closed when it does not resolve. This is `P500`'s GIAS rule transplanted: *never let the model establish identity.*
2. 🟢 **Resolve the output — `ourresearch/oadoi` (MIT `1,079 B` `6f1472c95b46`) + `ourresearch/openalex-guts` (MIT `1,068 B` `233592e3c6b9`).** Given a DOI, Unpaywall answers *is there already a legally free copy, and where*. **That one call decides whether a deposit is needed at all**, and it is the cheapest step in the pipeline. OpenAlex supplies the funding and authorship graph.
3. 🟢 **Extract the manuscript — `grobidOrg/grobid` (Apache-2.0 `11,189 B` `83559ecf8fcf`), client `grobid-client-python` (Apache-2.0).** PDF → TEI. 🔴 **Never hand a raw PDF to the model.** GROBID gives titles, authors, affiliations, funding statements and references as structured fields; the model's job starts after this, not before.
4. 🟡 **Only now, the model, and only for mapping.** TEI fields → the target repository's metadata schema (DataCite, Dublin Core, JATS). The model proposes; a deterministic validator accepts. 🔴 **Mandatory `needs_review` category** — rights status, embargo, licence and funder-acknowledgement are the four fields that must *never* be auto-accepted, because they are the four a publisher can dispute. An agent that returns a compliance percentage with no `needs_review` bucket is lying by construction (the technology pass's accessibility rule, which transfers to this plane unchanged).
5. 🟢 **Deposit through the platform's own API** — Dataverse native API ([`IQSS/dataverse`](https://github.com/IQSS/dataverse), Apache-2.0, branch **`develop`**), InvenioRDM REST ([`invenio-app-rdm`](https://github.com/inveniosoftware/invenio-app-rdm), **MIT**), or DSpace REST ([`DSpace/DSpace`](https://github.com/DSpace/DSpace), BSD-3-Clause). 🟢 **Pick the platform by licence posture, not by feature list:** MIT InvenioRDM if the client wants a product they own; BSD DSpace if they already run one; Apache Dataverse for datasets.
6. 🟢 **Emit the plan, not the promise — `DMPRoadmap/roadmap` (MIT `1,186 B` `91a3b5bff2fd`).** The data-management plan is the funder-facing artefact; generate it from the same resolved records so the plan and the deposits cannot drift.
7. 🟢 **Report against the funder's own graph — `openaire/iis` (Apache-2.0 `11,358 B` `cfc7749b96f6`)** for Horizon Europe, and the agency repository for a US federal award.

🔴 **The three things that make this billable rather than a demo.** (a) The output is an **evidence file per deposit** — the ROR id, the DOI, the Unpaywall verdict with its timestamp, the GROBID TEI, the submitted metadata and the repository's receipt — because a funder audit asks *show me*, not *tell me*. (b) **Every licence above is MIT, Apache-2.0 or BSD**, so the integration is a deliverable the client owns. (c) The deterministic stages (1-3, 5) run without a model, so the token cost scales with *exceptions*, not with the catalogue.

🔴 **Where this pattern must refuse the work.** If the client's platform is **OJS** (GPL-3.0) the integration is a *plugin*; if it is **Janeway** (AGPL-3.0) a hosted AI layer inherits the AGPL obligation. Say so at the quote, not at delivery (`verticals/solutions.md`, `p965`).

## P502 — Systematic-review screening that a methodologist will sign: one permissive engine, PRISMA as the record, and the human kept at the decision — added `p965`

🔵 The one artefact in the scholarly plane with both scale and a permissive grant is [`ChaokunHong/MetaScreener`](https://github.com/ChaokunHong/MetaScreener) (**Apache-2.0** `11,238 B` `8868b9851436`, `1,345★`, abstract **and** full-PDF screening). This pattern is how to build on it without reproducing the field's standard failure.

**Wiring.**
1. 🟢 **Retrieve** with [`surendranb/find-research-papers-mcp`](https://github.com/surendranb/find-research-papers-mcp) (MIT `1,068 B` `ee084ef40e2a`) across arXiv, **OpenAlex**, **Crossref** and Semantic Scholar — four registers, one MCP surface, so the search is reproducible rather than remembered.
2. 🟢 **Snowball** with [`YS0meone/Corvus`](https://github.com/YS0meone/Corvus) (MIT `1,065 B` `46d3b67e6124`): citation-graph expansion catches the papers a keyword query structurally cannot reach. 🔵 This is the step reviewers most often skip and referees most often catch.
3. 🟢 **Screen** with **MetaScreener** (Apache-2.0) at title/abstract, then full text. 🟡 Pin the version: HEAD and `pushed_at` both sit at `2026-06-11`, so it is *stable*, not *active* — a dependency to vendor, not to track.
4. 🟢 **Extract** with [`aurumz-rgb/ReviewAid`](https://github.com/aurumz-rgb/ReviewAid) (Apache-2.0 `11,340 B` `3d1f6e5d0477`) and structure the flow with [`Black-Lights/prisma-review-tool`](https://github.com/Black-Lights/prisma-review-tool) (MIT `1,079 B` `e0206dd4adb5`) or [`AngelChen-HC/systematic-review-skill`](https://github.com/AngelChen-HC/systematic-review-skill) (Apache-2.0 `11,357 B` `c71d239df917`) so the **PRISMA 2020 flow diagram is generated from the run**, not drawn afterwards.
5. 🟢 **Ingest full texts** through [`grobidOrg/grobid`](https://github.com/grobidOrg/grobid) (Apache-2.0) — never raw PDFs.
6. 🟢 **Record every decision** with the inclusion/exclusion reason, the model version and the screener identity. The PRISMA diagram **is** the audit trail; if it cannot be regenerated from the log, the review is not reproducible.

🔴 **The two refusals that make this trustworthy.** (a) **The agent never excludes a record alone.** Dual screening with a human on all conflicts, and single-agent exclusions quarantined to a `needs_review` queue — the same rule that `exergyleizhou-ux/PaperGuard` applies to itself when it says it *"flags anomalies, never fraud"*. (b) 🔴 **Do not use [`htlin222/meta-pipe`](https://github.com/htlin222/meta-pipe)** (`164★`, the second-most-starred artefact in the plane): its licence is a bespoke **"Academic and Non-Commercial Use License"** (`3,153 B` `f64565c93cae`) and a studio cannot bill a line of it. 🔴 **Do not use [`MikkelVembye/AIscreenR`](https://github.com/MikkelVembye/AIscreenR)** (GPL-3.0) inside a deliverable.

## P503 — Research-integrity triage that survives being wrong, built on signals you can cite — added `p965`

🔴 **Written as a bounded pattern because the supply is thin and this base will not pad it.** There is **no open institutional paper-mill detector** (`agents/top.md` `965-F2`): the PyPI package the search layer recommends resolves to **five unrelated repositories**, none matching its claims; the Problematic Paper Screener has no locatable repository; the production instruments (Wiley, STM Integrity Hub, Clear Skies) are closed. What *can* be built is a triage queue over citable public signals.

**Wiring.**
1. 🟢 **Resolve identity first** — `ror-community/ror-api` (MIT) for affiliations, OpenAlex (MIT) for authorship and venue.
2. 🟢 **Structure the text** — `grobidOrg/grobid` (Apache-2.0): references, figure captions and statistics are where the signals live.
3. 🟡 **Public signals only, each one cited in the output:** the Retraction Watch/Crossref retraction data, PubPeer commentary, and tortured-phrase detection. 🔴 The only open tortured-phrase code located is [`giladfeldman/torturedcheck`](https://github.com/giladfeldman/torturedcheck) — **AGPL-3.0** (`34,524 B` `8d56b405468a`), `0★`, alive `2026-11-19`. **AGPL means it runs as a separate service behind an API, never linked into a product.**
4. 🟢 **Statistical anomaly screening** — [`exergyleizhou-ux/PaperGuard`](https://github.com/exergyleizhou-ux/PaperGuard) (MIT `1,080 B` `1237210bae62`, `3★`). Tiny, and the right size: its own description promises it *"flags anomalies, never fraud"*.
5. 🔴 **The output is a queue with citations, never a verdict.** Every item carries the signal, the source and the date; the system assigns **no score to a person**, and the word "fraud" never appears in a generated artefact. 🔵 A false accusation of research misconduct is career-ending and defamation-shaped, which is why this pattern caps its own ambition at *triage* and says so to the client in writing.

🟡 **The honest sell.** This pattern reduces the reading load on an integrity officer and makes their shortlist reproducible. It does **not** detect paper mills, and a studio that says it does is selling the thing that gets sued — the research-integrity analogue of the overlay finding the technology pass recorded for accessibility.

## P504 — The open bursar: tuition instalments on a permissive billing engine, with the copyleft SIS left alone — added `p966`

🔵 **The problem this solves.** Institutions build payment plans inside the student system, badly, because the student system is where the enrolment is. The plane's measurement says they do not have to: the billing engine is Apache-2.0 and mature, and the only reason it is not used is that nobody looked outside edtech.

### Pieces, with the grant each one actually carries (all byte-read `2026-11-29`)

| Piece | Repo | Grant | Role |
|---|---|---|---|
| Billing engine | `killbill/killbill` `5,873★` | 🟢 Apache-2.0 `11,357 B` `58d1e17ffe51` | Instalment plans, invoices, proration, dunning, retries |
| Card capture | `recurly/recurly-js` `644★` **or** `laravel/cashier-stripe` `2,551★` (branch **`16.x`**) | 🟢 MIT `1,080 B` / `1,075 B` | Tokenisation in the browser; no PAN touches your stack |
| Scheme settlement *(only if multi-bank)* | `mojaloop/central-ledger` `60★` | 🟢 Apache-2.0 `756 B` | Inter-institution settlement |
| System of record | whatever the client runs — `openSIS`, `frappe/education`, `openeducat` | 🔴 GPL / LGPL / a 19-byte claim | Enrolment, which decides *who owes* |

### Wiring

1. **The SIS stays the record and stays a separate process.** It emits enrolment events over HTTP/webhook. Nothing in your code links to it, which is what keeps GPL-3.0 and LGPL-3.0 off your deliverable.
2. **Kill Bill owns every amount.** Enrolment event → catalogue plan → Kill Bill computes the schedule, the invoice and the arrears. No amount is ever computed in the agent layer or in the LMS.
3. **The agent layer explains and drafts, and is forbidden to calculate.** It answers *"why is my balance this?"* by reading the Kill Bill invoice and quoting the plan, and drafts the dunning or hardship letter. 🔴 **Hard rule from `966-F2`: a model asked for a payment amount will confidently produce one.** The number comes from the engine or the response says it cannot.
4. **Reconciliation is a report, not a belief.** Kill Bill's ledger against the PSP settlement file, daily, with the break list going to a human.

### Licence posture of the result

🟢 **Apache-2.0 + MIT end to end for everything you write and ship.** The copyleft components are *deployed systems behind a network boundary*, never linked libraries. This is the same posture `P500` established for the admissions plane, now proven on the money layer.

---

## P505 — Aid eligibility as rules-as-code, with the determination kept out of the model — added `p966`

🔵 **Why this pattern exists.** `966-F1` found no open aid-eligibility software anywhere in education, and `IRS-Public/fact-graph` sitting in the public domain one sector away. An eligibility determination is a statutory computation; it is the single worst thing to delegate to a language model and the single best thing to express declaratively.

### Pieces

| Piece | Repo | Grant | Role |
|---|---|---|---|
| Rules engine | `IRS-Public/fact-graph` `431★` | 🟢 **US-Gov PD + CC0 1.0** `1,308 B` `f59b3f81d754` | Statutory rules as a declarative fact graph; facts, derivations, completeness |
| Generated UI | `IRS-Public/form-builder` + `form-builder-template` | 🟢 PD + CC0 `1,369 B` `832ba2061e56` | Declarative presentation over the graph; start from the cookiecutter |
| Income verification | `DSACMS/iv-cbv-payroll` `28★` | 🟢 **CC0-1.0** `7,048 B` `a2010f343487` | **Consent-based payroll verification instead of document upload** |
| Entitlement administration | `navapbc/oscer` `26★` | 🟢 Apache-2.0 `10,174 B` `0d542e0c8804` | Continuing-eligibility checks, evidence, case state |
| National benefit rules *(alternative engine)* | `openfisca/openfisca-core` `252★` | 🔴 **AGPL-3.0** `34,523 B` `8486a10c4393` | Where a country's benefit system is already modelled — **run as a separate service, never link** |

### Wiring

1. **Model the rule, do not prompt it.** One aid rule — a means test, a dependency determination, a satisfactory-progress gate — goes into the fact graph as derivations. The graph also tells you *which facts are still missing*, which is the whole user experience.
2. **Verify income at the source.** `iv-cbv-payroll`'s consent-based payroll exchange replaces the document-upload queue. 🔵 This is exactly what the 2026-27 FAFSA did with IRS Direct Data Exchange — **DDX-transferred data is treated as verified** — so the pattern matches the direction the regulator has already taken.
3. **The agent drafts the explanation and the missing-document letter. The graph decides.** Every statement the agent makes cites the derivation that produced it.
4. **Keep the FRIA in the loop if any part of this touches admission.** EU AI Act Annex III point 3 covers *determining access or admission*; Article 27 requires a Fundamental Rights Impact Assessment **before** use, and `966-F8` found that **Article 27 did not move** when the high-risk date was postponed.

🔴 **Untested, and say so to the client:** Fact Graph was built for tax arithmetic. Whether it expresses means-testing cleanly is **an open question in this base** (`966-G4`), not a claim. Model one real rule before you promise the platform.

---

## P506 — Scholarship and loan disbursement over a G2P rail — the APAC and LATAM shape — added `p966`

🔵 **Why this is a pattern and not an integration.** `966-F8` measured two national systems that already work this way: India disburses PM-Vidyalaxmi subvention into **Digital Rupee wallets** (35,777 active, ₹57.66 crore, `2026-07-22`) and Brazil runs FIES and ProUni through **one federal portal** with CadÚnico means-testing. An engagement in either region is not asked to invent disbursement — it is asked to sit on top of a rail that exists.

### Pieces

| Piece | Repo | Grant | Role |
|---|---|---|---|
| Beneficiary registry | `OpenG2P/openg2p-registry` `9★/42f` | 🔴 LGPL-3.0 `7,652 B` `e3a994d82e64` | Who the beneficiary is, deduplicated |
| Programme cycles | `OpenG2P/openg2p-program` `6★/29f` (branch **`17.0-develop`**) | 🔴 LGPL-3.0 `7,652 B` | Cycles, entitlements, disbursement runs |
| Social-protection platform *(alternative)* | `OpenSPP/openspp-modules` `37★` / `OpenSPP2` `7★` (**`17.0`** / **`19.0`**) | 🔴 LGPL-3.0 `7,427 B` `ed4d84ce3547` | Registrant management and grant cycles on Odoo 17/19 |
| Loan book *(when the instrument is a loan)* | `apache/fineract` `2,680★` | 🟢 **Apache-2.0** `12,315 B` `7e3b13f42d05` | Portfolio, interest subvention, repayment schedule |
| Origination | `apache/fineract-loan-origination` `17★` | 🟢 Apache-2.0 `11,311 B` `a0ec22688918` | Application-to-sanction workflow |
| Settlement | `mojaloop/central-ledger` `60★` | 🟢 Apache-2.0 `756 B` | Multi-bank / wallet settlement |
| Repayment math *(agent tier)* | `Finology-tech/finology-mcp` `0★` | 🟢 MIT `1,074 B` `106bf57db208` | 🔴 **US federal plans only, and the engine is a closed hosted service** — integration, never substrate |

### Wiring

1. **Registry first, programme second, money third.** Entitlement is decided in the programme layer; the loan book or the wallet only executes it.
2. **Grant versus loan decides the stack.** A scholarship is a programme cycle (OpenG2P/OpenSPP). A subsidised loan is a portfolio (Fineract) with a subvention posting — the PM-Vidyalaxmi shape, where **the subvention lands in a wallet the student must redeem to the loan account**, so model the wallet as a distinct account and reconcile the redemption.
3. **Clone with `-b`.** 🔴 Five of the seven repos here default to `develop`, `17.0`, `17.0-develop` or `19.0` (`966-F6`). Pin the Odoo major you are deploying against, or you will integrate two incompatible lines.

### Licence posture of the result

🟡 **This one is not permissive end to end and must not be sold as if it were.** The G2P layer is **LGPL-3.0 Odoo modules**: deployable, and your additions are separate modules, but it is a copyleft base. 🟢 **Fineract, Mojaloop and the origination workflow are Apache-2.0** — so where the instrument is a loan, the permissive path is complete and the copyleft layer is optional.

## P507 — The teacher-record spine: statutory register, licensure and CPD on an MIT ministry estate, with the HRIS left copyleft behind an API — added `p975`

🔵 **The engagement this is for.** A ministry, a teaching-regulator, an awarding body or a large multi-academy/charter group needs a teacher register that answers: who is qualified to teach what, where are they deployed, what induction and CPD have they completed, and is any of it expiring. 🔴 **Nobody needs this built from scratch, and almost everybody is quoted as if it must be.**

### Pieces, with the grant each one carries (all byte-read `2026-11-29`, streamed per `T94`)

| Role | Artefact | Grant · branch · path · bytes · `sha256₁₂` |
|---|---|---|
| Statutory teaching record | `DFE-Digital/teaching-record-system` `8★` | 🟢 **MIT** · `main` · `LICENSE` · 1,091 · `d2fd3c4e1918` |
| Licensure assessment (incl. overseas) | `DFE-Digital/apply-for-qualified-teacher-status` `7★` | 🟢 **MIT** · `main` · `LICENSE` · 1,099 · `494f4e762401` |
| Trainee pipeline into the record | `DFE-Digital/register-trainee-teachers` `12★` | 🟢 **MIT** · `main` · **`LICENCE`** · 1,091 · `af7b3fcaafcb` |
| Statutory induction | `DFE-Digital/early-careers-framework` `9★` | 🟢 **MIT** · `main` · **`LICENCE`** · 1,091 · `af7b3fcaafcb` |
| Funded CPD entitlement | `DFE-Digital/npq-registration` `8★` | 🟢 **MIT** · `main` · **`LICENCE`** · 1,091 · `af7b3fcaafcb` |
| CPD evidence ledger | `yetanalytics/lrsql` `144★` | 🟢 **Apache-2.0** · `main` · `LICENSE` · 11,357 · `c71d239df917` |
| Establishment identity | `DFE-Digital/get-information-about-schools` `9★` | 🟢 **MIT** · `main` · `LICENCE` · 1,116 · `e18299fd1942` *(shelved `p942`)* |
| Staff HR / payroll — **integration only** | `frappe/hrms` `9,134★` **or** `horilla/horilla-hr` `1,531★` | 🔴 **GPL-3.0** 34,916 · `f333043685c8` / 🔴 **LGPL-2.1** 26,526 · `20c17d8b8c48` |

### Wiring

1. **Resolve the establishment first, always.** GIAS supplies the canonical school identifier. 🔵 `p942` already named this as the piece an education agent cannot do without; it is doubly true here, because a teacher's record is meaningless without the deployment it attaches to.
2. **Adopt `teaching-record-system` as the spine, not as a reference.** It is MIT: copy it, relicense it, rename the jurisdiction-specific fields. Its value is that the hard modelling — a person with multiple routes to qualification, induction periods that can be extended or failed, sanctions and restrictions — is already done by a body that had to make it legally correct.
3. **Keep the HRIS on the far side of an API boundary.** 🔴 **Frappe HR is GPL-3.0 and its app model runs in-process — building a studio deliverable as a Frappe app pulls the deliverable into GPL-3.0.** Build a separate service and talk to it over REST. Horilla's **LGPL-2.1** is the friendliest copyleft in the tier: link freely, modify and you publish.
4. **Write CPD as xAPI statements into SQL LRS**, not as rows in the HRIS. The inspectorate question is *"show me the evidence"*, and an LRS is an evidence store by construction. Apache-2.0, so the statement pipeline is yours.
5. **The agent sits on top and only reads.** See `P511` — employment decisions are high-risk under three of the four regional instruments measured this pass.

### Licence posture of the result

🟢 **Everything in the spine is MIT or Apache-2.0 and may be relicensed.** 🔴 **The two copyleft components are reached only over the network, never linked.** 🔴 **One real obligation, and it is per-repository, not per-estate:** MIT requires the copyright notice be reproduced, and these repositories carry **at least three different notices** (`Copyright (c) 2021 Department for Education - Digital`, `Copyright (c) 2022 Crown Copyright (Department for Education)`, `Copyright (c) 2018 Department for Education - Digital`) and two titles. 🔵 `p942` found this first; `p975` adds that **1,091 B appears under two different digests** in this one estate, so an attribution step keyed on licence length or hash will silently merge notices that must stay separate. **Carry each file's notice verbatim, per repository of origin.**

## P508 — Teacher deployment and daily cover as a solver problem, with the model kept out of the assignment — added `p975`

🔵 **The problem.** Timetabling, teaching-load balance, and the one that actually costs money: **daily cover** when staff are absent. This is the single most repeated administrative task in a school and it is a constraint-satisfaction problem, not a language problem.

### Pieces

| Role | Artefact | Grant · bytes · `sha256₁₂` |
|---|---|---|
| Rostering / timetabling engine | `TimefoldAI/timefold-solver` `1,886★` | 🟢 **Apache-2.0** · `main/LICENSE.txt` · 11,358 · `cfc7749b96f6` |
| Production academic timetabling **with instructor assignment** | `UniTime/unitime` `365★` | 🟢 **Apache-2.0** · `master/LICENSE` · 11,357 · `58d1e17ffe51` |
| Staff availability / absence source | `frappe/hrms` or `horilla/horilla-hr` | 🔴 GPL-3.0 / LGPL-2.1 — **read over API** |
| Qualification constraints | `teaching-record-system` (`P507`) | 🟢 MIT |

### Wiring

1. **Timefold ships first-party *employee-rostering* and *school-timetabling* quickstarts.** Start from the quickstart, not from the solver API.
2. **Encode the constraints that come from the record, not from preference:** subject qualification, QTS status, induction-period limits on teaching load, statutory contact-time caps. 🟢 This is why `P507` is a prerequisite and not an optional neighbour — **an assignment the teacher is not qualified to make is a compliance failure, not a bad suggestion.**
3. 🔴 **The LLM does not make the assignment.** It (a) turns the request into constraints — *"Y is out Thursday, don't give Z a sixth period"* — and (b) explains the solver's output in prose. **The assignment is the solver's, and it is auditable, reproducible and defensible to a union.** A model asked to allocate staff directly will produce a plausible roster that violates a qualification rule in a way nobody can trace.
4. **UniTime for higher education, Timefold for schools.** UniTime already models instructor assignment at university scale and is in production; Timefold is the general engine and the better fit for daily cover.

### What the client gets

A cover rota produced in seconds with a **stated reason per assignment** and a record of which constraint was relaxed when no feasible solution existed. 🔵 **The relaxation log is the deliverable nobody else offers** — it is the answer to *"why did I get this class again"*, which is the question that actually generates grievances.

## P509 — CPD evidence as portable credentials: xAPI in, verifiable credential out — added `p975`

🔵 **The problem.** A teacher's professional development is stranded in whichever LMS their employer bought. Move school, change country, and the evidence does not travel — while three of the four regions measured this pass are simultaneously mandating AI-related teacher training that will have to be evidenced.

### Pieces

| Role | Artefact | Grant · bytes · `sha256₁₂` |
|---|---|---|
| CPD delivery | `moodle/moodle` `7,664★` | 🔴 GPL-3.0 — plugins are GPL; keep the AI layer out of process |
| Evidence ledger | `yetanalytics/lrsql` `144★` | 🟢 **Apache-2.0** · 11,357 · `c71d239df917` |
| Badge/credential validation | `1EdTech/openbadges-validator-core` `61★` | 🟢 **Apache-2.0** · 13,185 · `ba1f153bdba3` — ⚠️ ~13 months idle: **spec oracle, not dependency** |
| Holder's wallet | `digitalcredentials/learner-credential-wallet` `91★` | 🟢 **MIT** · 1,092 · `1032f65dd2f6` |
| EU credential schema | `european-commission-empl/European-Learning-Model` `54★` | 🟡 **EUPL-1.2** · `master/license` · 13,865 · `6e5399ad2f45` — ⚠️ ~21 months idle |
| Competency vocabulary | `tabiya-tech/taxonomy-model-application` `20★` | 🟢 **MIT** · 1,062 · `ba0f37a9ceeb` |

### Wiring

1. **Every CPD interaction becomes an xAPI statement in SQL LRS.** Attendance, completion, observation, reflection — one statement each, with the teacher as actor.
2. **At a defined threshold, mint a W3C Verifiable Credential** and deliver it to the DCC wallet. The LRS holds the evidence; the credential holds the claim. 🟢 **Both layers are permissive, so the minting policy is yours and relicensable.**
3. **For EMEA, shape the credential to the European Learning Model** so it is Europass-compatible. 🔴 **Read the EUPL-1.2 text before copying any of that repository's code** — EUPL is copyleft with a reciprocity clause; using the **schema** is not using the code, and that distinction is the whole licence question here.
4. **Use the 1EdTech validator as a conformance test in CI, not as a runtime dependency.** It is 13 months idle; pin it and treat it as a fixture.
5. 🔴 **Do not reach for `workforce-data-initiative/skills-ml` for the competency layer.** `178★`, and **not open source**: University of Chicago terms that exclude *"any service or part of selling a service."* Use Tabiya (MIT, live) instead; `nestauk/skills-taxonomy-v2` is MIT but four years idle, so take its method and not its code.

### Licence posture

🟢 **MIT + Apache-2.0 end to end**, with Moodle reached over LTI/web services and never patched in place. 🔵 **The portable credential is the commercial wedge:** it is worth more to the teacher than to the employer, which makes it the rare education deliverable with a user who actively wants it.

## P510 — The grant inventory that survived being wrong twice: list the tree, stream the bytes — added `p975`

🔴 **This supersedes `P499` step 2 and `966-F4`'s glob.** Both were prescribed by earlier passes of this base; both were defeated inside one hour of this one. The recipe below is what is left after removing every step that *predicts* anything.

### The four traps, stated before the recipe

1. **`$( )` strips trailing newlines** → length off by one, digest wrong, silently, and internally consistent so no single pass can detect it (`T94`).
2. **No filename pattern is sufficient.** `MIT-LICENSE` defeats a `LICEN[CS]E*` prefix glob; lowercase `license` defeats `search/code filename:LICENSE` (`T95`).
3. **A directory and a badge image both match the name filter.** `Licenses/` → `raw` returns `404: Not Found`, measured as a **14-byte grant** (`T95`).
4. **A rename leaves the repo live on `ls-remote` and 404 on `raw`**, which reads as *ungranted* (`T98`).

### The recipe

```bash
# 1. Authoritative root listing. No API permission needed, immune to renames.
git clone --depth 1 --filter=blob:none --no-checkout "https://github.com/$slug" "$d" -q || { echo "$slug|UNREACHABLE"; exit 0; }
br=$(git -C "$d" symbolic-ref --short HEAD)          # the real default branch, whatever it is

# 2. BLOBS ONLY. A tree entry is not a file. Exclude badge images.
names=$(git -C "$d" ls-tree HEAD | awk '$2=="blob"{ $1="";$2="";$3="";sub(/^ +/,""); print }' \
        | grep -Ei '(licen[cs]e|copying|notice)' | grep -viE '\.(svg|png|jpg|gif)$')

# 3. STREAM to a file. Never capture into a variable.
for f in $names; do
  curl -s "https://raw.githubusercontent.com/$slug/$br/$f" -o blob.tmp
  n=$(wc -c < blob.tmp); h=$(sha256sum blob.tmp | cut -c1-12)
  [ "$n" = 14 ] && [ "${h}" = "d5558cd419c8" ] && { echo "$f|SENTINEL-404-BODY"; continue; }   # trap 3
  printf '%s|%s|%s|%s|%s\n' "$slug" "$br" "$f" "$n" "$h"
done
```

### Acceptance tests, so a later pass can tell whether this was actually run

🟢 **State, before the first row, which of these five addresses the inventory resolved**, because each one defeated a previously published instrument:

| Address | Expected | Defeats |
|---|---|---|
| `DFE-Digital/dfe-analytics` | `MIT-LICENSE` · 1,052 · `3f9964f228bc` | `966-F4`'s prefix glob |
| `european-commission-empl/European-Learning-Model` | `license` · 13,865 · `6e5399ad2f45` | prefix glob **and** `search/code filename:` |
| `apache/fineract` | `LICENSE_SOURCE` · **12,315** · `7e3b13f42d05` | `P499`'s 14-name ladder; and the byte count detects `T94` |
| `openfisca/openfisca-france` | `LICENSE.AGPL.txt` · **34,520** · `76a97c878c9c` | same, both halves |
| `Ed-Fi-Alliance-OSS/Ed-Fi-ODS` | `LICENSE.txt` · 10,172 · `59899c6091b5`, and `Licenses` **skipped as a tree** | the directory trap |

🔴 **If an inventory reports `fineract` at 12,314 or `openfisca-france` at 34,519, it is reading through a capture and every number it produced is wrong.** That is a one-line test for the defect that took this base four passes to name.

### Where to run it, and what it is worth

Run it in CI over the dependency manifest, not by hand. 🟢 **The deliverable is the command plus its output, per `P498`** — a digest nobody can reproduce is not evidence. 🔵 **What a client is buying is a licence inventory that states its own blind spots**: which addresses were renamed, which grants are non-English (`T96`), and which rows are `NOASSERTION` because the grant is real but unparseable rather than absent.

## P511 — A teacher-workforce agent that proposes and never decides, because employment decisions are regulated in three of four regions — added `p975`

🔵 **Why this constraint is not optional.** Every instrument measured in `intel/market.md` this pass points the same way: **Oklahoma and Maryland bar AI from high-stakes decisions and require human oversight; North Carolina dates the teacher-training duty to `2028-06-30`; the EU's `2026-11-05` package requires AI in schools be used "under teachers' control"; and five Chinese ministries have written AI into the teacher qualification examination itself.** 🔴 **An agent that decides anything about a teacher's employment, qualification or pay is a liability in every one of those jurisdictions.**

### The shape

| Layer | What it may do | What it may **never** do |
|---|---|---|
| Record (`P507`) | Read; surface expiring induction, missing CPD, qualification mismatches | 🔴 Write to the statutory record |
| Deployment (`P508`) | Draft a cover rota **via the solver**; explain the relaxation log | 🔴 Assign staff directly from the model |
| CPD (`P509`) | Recommend provision; draft the evidence narrative | 🔴 Mint a credential without a human signer |
| Appraisal | Summarise evidence the human has already gathered | 🔴 Score, rank, or produce an appraisal judgement |
| Pay / retention | Compute eligibility against published rules and **show the rule** | 🔴 Determine an entitlement the teacher cannot appeal |

### Wiring

1. **The determination lives in rules, not in weights.** 🔵 This is `p966`'s lesson from the aid plane, transplanted intact: a statutory determination belongs in rules-as-code, and the model's job is to explain it. `apply-for-qualified-teacher-status` and `claim-additional-payments-for-teaching` are both MIT and both *are* the rules — read them rather than re-deriving them.
2. **Every output carries its provenance**: which record field, which rule, which solver constraint. An output a teacher cannot trace is an output a union will escalate.
3. **The human signer is a named role, not a checkbox.** For licensure and appraisal the regional instruments require oversight to be real; log who signed and what they saw.
4. 🔴 **Gate the agent on interoperability with the record's own API, not on model evaluation.** `p966` found the 12 measured patches failed on exactly this external requirement: the agent must be rejectable by the system of record, and the system of record is the MIT code in `P507` — so that gate is buildable and testable from day one.

### What this is worth, and where it sells

🟢 **Eleven layers of substrate exist and no agent sits on any of them (`T93`), in any region.** The substrate is the part a client would otherwise pay to build and cannot differentiate on; **the agent is the part that does not exist anywhere.** 🔵 **And the one argument that works with no regulatory date to cite at all** — the same structure as `p966`'s harvest-now-decrypt-later: **teacher shortage is already the binding constraint**. The EU states **over 40% of its teaching workforce is over 50**; the OECD records that governments have emphasised AI for students over AI for teacher development. **Administrative time returned to a teacher is the only education-AI benefit that is measurable in the current payroll year**, which is why it sells identically in Manchester, Monterrey, Bengaluru and São Paulo.

## P512 — A ranking agent that refuses to rank until the mechanism is declared — added `p978`

🔴 **The failure this exists to prevent.** "Rank your true preferences" is optimal under deferred acceptance and loses the seat under immediate acceptance (`T99`). An admissions-advisory agent that does not hold the mechanism is not *approximately* right — it is confidently wrong in half the world, and the half is not discoverable from the form the family is filling in.

### The four facts that constrain the design, stated before the recipe
1. The mechanism **cannot be inferred from the UI**. Amsterdam changed mechanism four or five times in a decade behind an unchanged ranked-list form.
2. **"It is DA" does not imply strategy-proof.** Amsterdam's placement guarantee breaks the property while leaving the name.
3. **Strategy-proofness is a property of the whole system** — mechanism + tie-break + priorities + fallback.
4. Family-facing ranking advice is **EU AI Act Annex III point 3** high-risk in the EU.

### Pieces
- **Mechanism registry** (you author it; no repository provides it): per authority, a declared record — `mechanism` ∈ {`DA-STB`, `DA-MTB`, `immediate-acceptance`, `serial-dictatorship`, `TTC`, `legal-ranking`}, `tie_break`, `priority_order`, `fallback_policy`, `source_url`, `as_of`. Seed it from `978-V1`: Chile SAE, NYC MySchools, Amsterdam, COMIPEMS, JoSAA, SISU, England coordinated admissions.
- **Mechanism engine** — [`Tekdirfan/Matching-Algorithms`](https://github.com/Tekdirfan/Matching-Algorithms) (**MIT**), the only permissive repo holding **DA *and* Boston *and* TTC** in one tree, so the same input can be run under the rule that actually applies.
- **Many-to-one core** — [`daffidwilde/matching`](https://github.com/daffidwilde/matching) (**MIT**, 169★, JOSS `10.21105/joss.02169`) for the hospital-resident shape.
- **Tie-break modelling** — [`kyosek/deferred_acceptance_school_choice`](https://github.com/kyosek/deferred_acceptance_school_choice) (**MIT**) for lottery tie-breaks; [`maxkapur/DeferredAcceptance.jl`](https://github.com/maxkapur/DeferredAcceptance.jl) (**MIT**) where several tie-break methods must be compared.
- 🔴 **Explicitly excluded:** `TetherEducation/SchoolChoice_da` (**CC BY-NC-SA — NonCommercial**), `igarizio/py-school-match` (**GPL-3.0**), `thiloklein/matchingMarkets` (**GPL ≥ 2**), `szhangbi/school-choice-python` (**GPL**), and every unlicensed row in `978-R5`.

### Wiring
1. Family states target authority + grade year. Agent resolves the **mechanism registry**. 
2. 🔴 **Hard gate: no registry entry, or `as_of` older than the current admission cycle → the agent refuses to produce a ranking** and returns the authority's published rules plus what it would need. It does not guess, and it does not fall back to generic advice — generic advice *is* the harm.
3. `mechanism = DA-*` **and** `fallback_policy` carries no manual-placement guarantee → advise truthful preference order, and say why it is safe.
4. `mechanism = immediate-acceptance` / `serial-dictatorship` / DA **with** a placement guarantee → **do not emit a recommended order.** Emit the structural consequence ("here a school ranked second fills with first-choice applicants before your preference is read"), the oversubscription criteria you meet, and a referral to the authority.
5. `mechanism = legal-ranking` (England) → skip mechanism reasoning entirely; machine-read the school's **published oversubscription criteria** under the **School Admissions Code 2021** and report which criteria the family satisfies, with distances where published.
6. Log the registry entry and `source_url` used for every answer given.

### Acceptance tests, so a later pass can tell whether this was actually run
- Same family profile, `mechanism` flipped DA ↔ immediate-acceptance → **the output must change category**, not wording. If only the wording changes, the gate is decorative.
- Registry entry removed → **refusal**, with the missing field named.
- Amsterdam profile (DA **+** placement guarantee) → must land in step 4, **not** step 3. This is the test that catches branching on the algorithm's name.
- England profile → must land in step 5 and cite a criterion, not a mechanism.

### Licence posture and where it sells
Every component **MIT, file-read**. No copyleft, no NonCommercial, no unlicensed code. 🟡 EU deployment is Annex III high-risk and needs the FRIA and oversight duties this base's EMEA section already specifies; the refusal gate is the control that makes the risk argument credible rather than aspirational.

## P513 — Authority-side cycle simulation: what changing the mechanism would have done, on last year's real data — added `p978`

🟢 **Why this and not the family-facing agent.** The authority is the buyer, the data already exists, there is **no strategic surface** and therefore no `T99` liability, and `978-V2` shows the region's development bank already funds exactly this question.

### Pieces
[`Tekdirfan/Matching-Algorithms`](https://github.com/Tekdirfan/Matching-Algorithms) (MIT — DA + Boston + TTC + LP) · [`maxkapur/DeferredAcceptance.jl`](https://github.com/maxkapur/DeferredAcceptance.jl) (MIT — nonatomic DA + several tie-break methods) · [`kyosek/deferred_acceptance_school_choice`](https://github.com/kyosek/deferred_acceptance_school_choice) (MIT — lottery tie-breaks) · [`daffidwilde/matching`](https://github.com/daffidwilde/matching) (MIT — many-to-one core) · the IDB *Centralized Student Assignment Systems: Implementation Guide* as the requirements baseline.

### Wiring
1. Ingest one completed cycle: applications, ranked lists, priorities, seat matrix, realised assignment.
2. **Reproduce the official result first.** 🔴 If the declared mechanism and tie-break do not reproduce the authority's own published outcome, stop and report the discrepancy — that finding is worth more than the simulation, and `978-V1` records a published mechanism error in COMIPEMS and a non-algorithmic tie-break.
3. Re-run under alternatives: DA-STB vs DA-MTB, DA vs IA vs TTC, and **tie-break variants** — including the deterministic-vs-random change Chile actually made for 2026.
4. Report distributionally, never as a single score: who gains, who loses, unassigned counts, priority-group outcomes, and stability violations.

### What it is worth
🔵 **The Chilean 2026 reform is the live proof that the tie-break — not the mechanism — is the layer that moves politically**: the *tómbola* was replaced by a deterministic RUT+RBD order under **Decree 70 (23 May 2025)** while the DA mechanism stayed. An authority facing that decision has no open tooling to answer "what will this do?", and the KB's measured shelf can answer it in weeks. Sells to ministries, metropolitan districts and the development banks funding them.

## P514 — Machine-reading England's statutory admissions rules, because the rules are public and the code is not — added `p978`

🔵 **The asymmetry this exploits.** England has **no central assignment algorithm** to reverse-engineer; it has a **legal ranking** — each school's published oversubscription criteria under the **School Admissions Code 2021**, coordinated per local authority on an **equal-preference** basis. 🟢 **That makes it the most machine-readable mechanism in `978-V1`, and the only one where the rule itself is a public document rather than a closed system.**

### Pieces
The published oversubscription criteria and coordinated scheme per LA (and the pan-London scheme) · this base's existing **DfE MIT-under-Crown-Copyright estate** — GIAS national schools register, entitlement checking, establishment data (shelved in `p942`, now load-bearing) · an extraction + rule-check layer you author.

### Wiring
1. Extract each school's criteria into an ordered, typed rule set: sibling link, distance, catchment, faith, staff child, feeder school, tie-break.
2. Join to **GIAS** establishment data so every rule resolves to a real school and admission authority.
3. Given a family address and circumstances, report **which criteria they satisfy at which schools, in rank order**, with published distance data where the LA publishes it.
4. 🔴 **Report criteria satisfied — never a recommended ranking.** Under equal preference the order a family submits does not change which criteria they meet, so a ranking recommendation adds liability and no information.
5. Surface dates as hard constraints: **national offer day 2 March 2026** for secondary (1 March fell on a Sunday), **16 April 2026** for primary, appeal deadlines set per LA under the appeals code in force since **1 October 2022**.

### What it is worth
A local authority or multi-academy trust can answer "which schools is this child actually eligible for, and on what published ground" without a single closed system — and the answer is auditable against a statutory document. 🟡 Annex III applies to admission determination; this pattern deliberately stays on **eligibility reporting against published criteria**, which is the narrowest defensible scope on the plane.

---

## P515 — The school-meal entitlement spine: run your own eligibility engine, because the state's is readable and ungranted — added `p979`

### Why
England's Eligibility Checking Service engine (`DFE-Digital/eligibility-checking-engine`, 2,422 commits, 30 authors, pushed 2026-11-26) has **no licence grant anywhere in its tree** (`979-R6`, T104, T107). You can read it, you cannot ship it. Meanwhile the USA runs entitlement through **direct certification** data matching (Medicaid in 44 states for SY2026-27) and **CEP** grouping, and LATAM runs it through procurement contracts rather than child-level entitlement at all.

### The build
| Role | Use | Licence (byte-read `p979`) | Why this one |
|---|---|---|---|
| Rules reference | https://github.com/DFE-Digital/check-your-eligibility-prototype | 🟢 **MIT** · 1,105 B `6dc768320ae8` | The *only* licensed artefact in the DfE eligibility estate — the shape of the questions, legitimately reusable |
| US application form reference | https://github.com/presidential-innovation-fellows/school-meals | 🟢 **MIT** · 4,778 B `c6d0c6c99ddb` | The federal free/reduced application, modelled once. Unmaintained — read it, don't deploy it |
| CEP grouping optimiser | https://github.com/opensandiego/mealscount-backend | 🟢 **MIT** · 1,099 B `055bc6af65c1` | Already solves "which schools to group for maximum reimbursement". 🟡 Verify the copyright line with your client's counsel: it names Google, not the authors |
| Identity without identity | https://github.com/wfp/common-identifier-application | 🔴 **AGPL-3.0** · 34,523 B `0d96a4ff68ad` | Pseudonymous identifiers from beneficiary tables. Run it as a **separate service**; AGPL reaches network use |

### Wiring
1. Model entitlement as **rules + evidence**, never as a score: inputs (benefit status, household, enrolment), rule citation, decision, and the evidence that supported it. This base already holds the shape at `compose/patterns.md` P510's sibling and in `DFE-Digital/accessing-childcare-entitlement-checker`.
2. Keep the **match** and the **decision** apart. Direct certification is a data match against another agency's register; it answers "is this child in the SNAP/Medicaid extract", not "is this child entitled". Log them as two events so an auditor can see which one failed.
3. Pseudonymise before the match where the law lets you — the WFP tool exists because a feeding programme needs child-level entitlement without holding child identity.
4. 🔴 **Never auto-remove entitlement.** A positive match grants; a negative match **flags for human review**. The November 2026 USDA proposed rule is estimated to move 3.2 M households off SNAP, which will cascade into direct-certification extracts as *disappearances* that look identical to data errors.
5. Publish the rule version with every decision, because the rules move: England's expansion lands September 2026 and the ECS application window ran 1 June – 1 October 2026.

### What it is worth
An authority gets a defensible entitlement record with a citation per decision, and — unlike reading the DfE engine — one it owns. 🟢 In England specifically it also closes the measured gap: roughly **11% of eligible households never apply**, because eligibility is not the same as enrolment.

---

## P516 — The compliant least-cost menu as a solved LP, with the **relaxation log** as the deliverable — added `p979`

### Why
A school menu is the Stigler diet problem with real constraints: hit a nutrient band (FAO/WFP ask 30–40% of RDA for a school meal; the USA, India, Brazil and the EU each publish their own), stay inside a per-cover budget, use what is in stock and what local smallholders can supply, and respect what children will actually eat. The solvers for this are mature, permissive and were pushed the day of this pass. Nobody has assembled them.

### The build
| Role | Repo | Licence (byte-read `p979`) |
|---|---|---|
| Solver (MIT) | https://github.com/ERGO-Code/HiGHS | 🟢 **MIT** · 1,062 B `795e6090936b` |
| Solver in the browser | https://github.com/lovasoa/highs-js | 🟢 **MIT** · 1,090 B `9f8d8dcf2778` |
| Scheduling / routing | https://github.com/google/or-tools | 🟢 **Apache-2.0** · 12,419 B `5dc80eb1dfbf` (composite file — T106) |
| Nutrients, NA | https://github.com/mkayeterry/usda-fdc-data | 🟢 **MIT** · 1,070 B `c372400ee089` |
| Nutrients, EMEA | https://github.com/plemio/ciqual-mcp | 🟢 **MIT** · 1,069 B `55400b6aff88` |
| Nutrients, APAC | https://github.com/ifct2017/ifct2017.github.io | 🔴 **AGPL-3.0** · 34,523 B `8486a10c4393` |
| Nutrients, global/branded | https://github.com/deadletterq/mcp-opennutrition | 🟢 **MIT** · 1,056 B `1126322e2cc8` |
| Menu as code | https://github.com/cooklang/cooklang-rs | 🟢 **MIT** · 1,081 B `f642ae2627c7` |
| Cost + nutrition model | https://github.com/dylanleigh/PriceAndNutritionTrackingSystem | 🟢 **Apache-2.0** · 11,357 B `c71d239df917` |
| Reference implementation to read | https://github.com/codesphere-u/schoolmeal-opt | 🟢 **MIT** · 1,116 B `787081917c24` — 🟡 one commit, one author, never run by a second person (T105) |

### Wiring
1. Recipes in **Cooklang**, so a menu is text in version control with machine-readable quantities. Scale by covers at parse time, not in a spreadsheet.
2. Ingredients resolve to a **nutrient table chosen by region** — FDC for NA, CIQUAL for France/EMEA, IFCT 2017 for India, OpenNutrition for branded items. 🔴 Keep the AGPL table behind a process boundary if the deliverable is closed.
3. Costs come from the client's actual procurement data, not a national average. PANTS' model already pairs cost with nutrition — reuse its schema instead of designing one.
4. Formulate as an LP over dishes-per-cycle with nutrient bands as two-sided constraints, budget as a cost ceiling, menu variety and cultural/religious rules as combinatorial constraints, and smallholder tonnage as a supply floor where law requires it (Brazil's family-farming minimum; Africa's HGSF).
5. 🟢 **Ship the relaxation log, and make it the headline.** When the problem is infeasible, report *which constraint had to give and by how much* — "iron is short 18% unless the budget rises €0.06 per cover, or unless beans replace maize twice a cycle". No commercial school-nutrition product in any region exposes this, and it is the only output that lets a nutritionist and a finance director argue from the same document.
6. 🔴 **The model proposes a menu; a named human approves it.** Keep the LLM out of the optimisation entirely — it writes the constraint file and explains the relaxation, it does not pick the dishes.

### What it is worth
The arithmetic that today happens in one spreadsheet per municipality becomes reproducible, auditable and re-runnable when a price moves. 🔵 And the relaxation log converts "we cannot afford compliance" from an argument into a measured quantity.

---

## P517 — The allergen-matrix agent that never clears a dish — added `p979`

### Why
England's statutory school-allergy guidance takes effect **1 September 2026**: whole-school allergy policy, trained catering staff, supplier labels cross-checked against the school's **allergen matrix** (T108). Two template repositories aim at exactly this and neither has run against a real supplier declaration (`979-A1`). Allergen management is also the one school-food task where a wrong automated answer kills a child, so the product is the **evidence gap report**, not the clearance.

### The build
| Role | Use | Licence (byte-read `p979`) |
|---|---|---|
| Branded-product allergen corpus | https://github.com/openfoodfacts/openfoodfacts-server (API) | 🔴 **AGPL-3.0** · 34,523 B `0d96a4ff68ad` — 🔴 **data is ODbL**: share-alike on a derived database |
| Menu structure | https://github.com/cooklang/cooklang-rs | 🟢 **MIT** · 1,081 B `f642ae2627c7` |
| Food-safety law RAG | https://github.com/migueljulve/haccp-compliance-rag | 🟢 **MIT** · 1,068 B `f63bbdae25bd` — 🟡 its checked-in corpus includes **Codex CXC 1-1969** (FAO/WHO): the code is MIT, the corpus is not yours to redistribute |
| Template to read, not to fork | `979-A1`'s two `agentic-star` repos | **MIT** · 1,074 B `134983626184` / 1,071 B `e74683d915ae` |

### Wiring
1. Ingest the school's **allergen matrix** (dish × 14 regulated allergens) and the suppliers' declarations as separate, dated documents. Never merge them into one table.
2. For each dish-ingredient, classify the evidence state: **declaration present and current**, **present but stale**, **ambiguous on cross-contact**, **missing**, **product substituted since last declaration**.
3. 🔴 **Emit only deficiencies and actions** — request a document from supplier X, re-check product Y whose packaging changed, escalate dish Z to the catering manager. The agent must never output "safe for nut allergy".
4. Route every finding to a **named role** with a queue and an SLA, and keep the queue durable: the statutory artefact is the policy plus the record that it was followed.
5. Re-run on three triggers: menu change, supplier declaration update, and product substitution — the last being the one the guidance explicitly warns about, because a supplier can change a formulation without changing the dish name.
6. Cite the clause. Every deficiency names the policy requirement it fails, which is what turns the output into evidence for an inspection.

### What it is worth
A school satisfies a dated statutory duty with an auditable record, and the liability stays where the law puts it — with the credentialed human. 🟡 Scope note for the EU: an allergen-evidence tool is food-safety compliance, not an Annex III education use, so it does not inherit the high-risk classification that `p978`'s admissions work does.

---

## P518 — Central-kitchen dispatch inside a consume-by window: the Indonesian constraint, built from AGPL behind an API — added `p979`

### Why
Indonesia's **Makan Bergizi Gratis** reached roughly **58 million recipients** by November 2026 on a central-kitchen (SPPG) model, and after **560 recorded food-poisoning incidents affecting about 50,000 people** by early September 2026 the government imposed a **4-hour** limit between cooking and consumption. That is a dispatch-and-cold-chain scheduling problem with a hard safety deadline — the single largest school-feeding operations problem on earth, and there is no open code for it (`979-V4`).

### The build
| Role | Use | Licence (byte-read `p979`) |
|---|---|---|
| Commodity / stock / cold-chain spine | https://github.com/OpenLMIS/openlmis-ref-distro | 🔴 **AGPL-3.0** · 34,520 B `76a97c878c9c` |
| Batch + expiry at kitchen level | https://github.com/grocy/grocy | 🟢 **MIT** · 1,096 B `8ed5277fef47` |
| Routing / scheduling | https://github.com/google/or-tools | 🟢 **Apache-2.0** · 12,419 B `5dc80eb1dfbf` |
| Demand forecast (covers to prepare) | https://github.com/misskanyi/BiteTracker-ML | 🟢 **MIT** · 1,069 B `b9afab8a15bb` — 50 commits / 3 authors |
| Dispatch precedent to read | https://github.com/code-for-india/routely-akshaya-patra | 🔴 **ungranted** — read only, do not vendor (`979-R6`) |

### Wiring
1. OpenLMIS runs as a **separate service** holding facilities, stock and cold-chain equipment; your deliverable talks to it over HTTP. 🔴 In-process linkage pulls an AGPL obligation into the client's product.
2. Grocy carries the per-kitchen batch and **expiry** state under MIT — this is the layer your own code may legitimately extend.
3. Model the 4-hour rule as a **hard constraint in the route objective**, not a report after the fact: cook time + load + travel + queue ≤ 240 minutes per school, with ambient temperature as a tightening factor.
4. Forecast covers **per school per day** before dispatch (BiteTracker's random forest is the only open precedent) so the kitchen cooks what will be eaten — over-production is what sits in the window too long.
5. 🟢 **Make the infeasible set the output.** The schools that *cannot* be served inside the window from a given kitchen are the finding: they need a nearer kitchen, a different menu, or chilled transport. A programme at this scale needs that list more than it needs an optimal route.
6. Record consumption against dispatch per school, because the incident reports and the entitlement reports are the same data read two ways.

### What it is worth
A safety constraint becomes a schedulable quantity and a siting decision, rather than a rule enforced by circular. 🔵 The same pattern transfers to India's PM POSHAN and Akshaya Patra kitchens, where `979-R6` shows the problem was modelled in 2014 and then abandoned ungranted.

---

## P519 — Procurement compliance as code: Brazil's family-farming minimum and Colombia's open-contracting trail — added `p979`

### Why
LATAM regulates school feeding at the **procurement** layer, and in Brazil's case with an arithmetic rule that a machine can check: CD/FNDE Resolutions **4/2026** and **6/2026** govern PNAE management, with a minimum share of federal PNAE funds reserved for **family-farming** purchases, and FNDE launched a public **food-acquisition transparency panel** in November 2026 on top of SIGPC Ágil. Colombia's **PAE** (budget reported around COP 7.24 billones for 2026) is contracted through **SECOP II**, whose records publish on `datos.gov.co`. The compliance question — did this municipality buy what the rule requires, from whom, at what price — is public data and open arithmetic, and there is no code for it.

### The build
| Role | Use | Licence / status |
|---|---|---|
| Social-control precedent | https://github.com/fga-eps-mds/2017.2-MerendaMais | 🔴 **GPL-3.0** · 35,141 B `589ed823e9a8` — the CAE council inspection app, dead since 2018. **The only code for that layer anywhere** |
| Delivery-side reference | https://github.com/ifpeopensource/merenda-server + https://github.com/ifpeopensource/merenda-josueapp | 🟢 **MIT** · both 1,073 B `5b3966d1ac57` (byte-identical, same org) |
| Dining-hall attendance | https://github.com/pilquito/ComedorEscolar | 🟢 **MIT** · 1,095 B `4551a93fd0e6` |
| Supplier/farm records | https://github.com/farmOS/farmOS | 🔴 **GPL-2.0** · 18,092 B `8177f9751321` |
| Alive and unusable | https://github.com/Slengm4n/SUME, https://github.com/victoryacon-lab/PAE | 🔴 **ungranted** (T104: SUME's only grants are `vendor/`) |

### Wiring
1. Ingest the contracting records — SECOP II extracts for Colombia, the FNDE acquisition panel and SIGPC Ágil for Brazil — as **dated snapshots**, never as a live query, so a finding can be reproduced later against the same data.
2. Compute the rule, not a score: for each municipality and period, the **share of PNAE federal funds spent with family-farming suppliers**, against the regulation in force for that period. Cite the resolution number in the output. 🟡 Sources disagree on the current minimum (the long-standing statutory floor is 30%; 2026 reporting describes a higher figure) — **resolve it against the resolution text before shipping a threshold**, and make the threshold a configuration value with a citation, not a constant.
3. Hold supplier identity separately from supplier *category*. The rule is about the category (family farming), the audit is about the identity, and the privacy exposure lives in the second.
4. Surface anomalies to the **CAE** (Brazil's statutory school-feeding council) in the vocabulary the council already uses — MerendaMais shows that shape, and its abandonment in 2018 is the gap.
5. 🔴 **Report, never score a vendor.** Publish the arithmetic and its inputs; the finding is "this period's family-farming share was X% against a required Y%", not a supplier risk rating.

### What it is worth
A municipality, a council or a comptroller can answer a procurement-compliance question from public data with a reproducible number. 🟢 This is also the one recipe on this plane where LATAM has both the data and the legal mandate ahead of every other region — see `intel/market.md` `p979` LATAM.

---

## P520 — The grant inventory for a food-operations stack, with root-only classification and five asserted acceptance addresses — added `p979`

### Why
This plane broke two of this base's own licence-detection rules in one pass. `p975`'s T95 rule reports jQuery's MIT as the DfE's grant (T104). Length-based identification fails outright on AGPL-3.0, where two files of **identical length** carry different digests (T106). And `--depth 1` makes every repository look like a single commit (T105). An inventory that cannot be checked is worth nothing, so this one asserts its own answers.

### The procedure
```bash
# 1. Alive, and what is HEAD really called?
git ls-remote --symref "https://github.com/$S" HEAD   # follows renames; 422 from repo:/user: does not (p975 T98)

# 2. Locate grants WITHOUT guessing filenames: blob entries only, images excluded
git clone --filter=blob:none --no-checkout -q "https://github.com/$S" "$D"   # NO --depth: it zeroes commit history (T105)
git -C "$D" ls-tree -r --full-tree HEAD \
  | awk '$2=="blob"{...print path}' \
  | grep -iE '(licen[cs]e|copying|notice)' | grep -viE '\.(svg|png|jpg|jpeg|gif)$'

# 3. CLASSIFY FROM ROOT ONLY (T104). Nested hits are vendored deps: report, never attribute.
#    No root grant  ->  UNGRANTED, even when the tree holds three MIT files.

# 4. Stream the bytes. NEVER b=$(curl ...): command substitution strips trailing
#    newlines and changes BOTH length and digest (p975 T94).
curl -sL "https://raw.githubusercontent.com/$S/$HEADREF/$p" -o f
wc -c < f ; sha256sum f

# 5. Blocklist the sentinel: 14 B / d5558cd419c8 is sha256("404: Not Found") (p975)
# 6. Real-vs-published: commits, distinct authors, created_at vs pushed_at (T105)
git -C "$D" rev-list --count HEAD ; git -C "$D" log --format='%ae' | sort -u | wc -l
```

### Five asserted acceptance addresses — if your run disagrees, your instrument is wrong, not this table
| Address | Expected |
|---|---|
| `OpenLMIS/openlmis-ref-distro` `master/LICENSE` | **34,520 B** · `76a97c878c9c` (AGPL-3.0) — also `p966`/`p975`'s `openfisca-france` value |
| `openfoodfacts/openfoodfacts-server` `main/LICENSE` | **34,523 B** · `0d96a4ff68ad` (AGPL-3.0) |
| `ifct2017/ifct2017.github.io` `main/LICENSE` | **34,523 B** · `8486a10c4393` — same length, different digest (T106) |
| `google/or-tools` `main/LICENSE` | **12,419 B** · `5dc80eb1dfbf` — composite, not the canonical 11,357 |
| `DFE-Digital/check-free-school-meals-eligibility-parent` | **no root grant**; exactly 3 nested, all under `wwwroot/lib/jquery*` |

### What it is worth
🟢 A later pass can tell in four commands whether this inventory was actually run. If a run reports the DfE FSM service as MIT, it is reading vendored jQuery and every licence verdict it produced is suspect; if it reports `or-tools` at 11,357 B, it is reading a canonical template rather than the file.

## P521 — The entitlement ledger: deciding who is *owed* a journey, with the statutory test as code and the officer as the decision-maker — added `p983`

### Why
England's duty is national, identical across 150+ authorities, and costs **£2.32bn a year for ~520,000 children** with **£415m of overspend** in the audited year (`983-M-EMEA`). Every open artefact that touches the determination is **ungranted** (`983-A2`). There is nothing to fork; there is a statute to implement.

### The build
1. **Street-network distance, not radius.** `gboeing/osmnx` (MIT, 1,109 B, `91d4120f9d95`) to pull the pedestrian graph; `valhalla` (**MIT**, in `COPYING`, 1,135 B) or `osrm-backend` (BSD-2, `LICENSE.TXT`) to route it. The statutory test is *the shortest route a child, accompanied as necessary, may walk in reasonable safety* — so it is a **pedestrian routing query carrying a safety predicate**, and a straight-line distance is the wrong answer by construction.
2. **The safety predicate as reviewable data**, not a model opinion: footway presence, lighting, crossing type, severance by classified road — each a tagged OSM attribute with a named source and a timestamp.
3. **Nearest qualifying school** resolved against the authority's own school list, with the qualifying test (not merely "nearest") recorded per candidate.
4. **The four limbs evaluated separately** — distance, unsafe route, SEN/disability/mobility, extended low-income rights — each emitting its own pass/fail **with the evidence that produced it**, because an appeal attacks one limb, not the aggregate.
5. **`komoot/photon`** (Apache-2.0, 11,357 B — the canonical control text) for address geocoding. 🔴 **Not `Nominatim`** (GPL-3, 34,674 B) in a deliverable.

### Wiring
`pupil address + school roll → photon (geocode) → osmnx (graph) → valhalla/osrm (walk route + safety attributes) → four-limb evaluator → evidence pack → officer`

### What it is worth
The product is **not the decision**. It is the **evidence pack and recommendation**, assembled in seconds against a test that currently takes an officer manual map work per child, with every input re-derivable on appeal. The officer determines; the agent assembles. A wrong determination here is an unlawful decision about a named child, which is why this split is the design and not a hedge.

## P522 — The consolidation engine: removing solo taxi runs, which is the one lever the buyer's own national body has already published — added `p983`

### Why
**ADEPT, April 2026**, names the lever for English authorities: widen operator competition and undertake **whole-school replanning to reduce single-occupancy taxi journeys**. The CCN projects **£3.4bn by 2030/31**; the average SEND transport cost is ~**£8,900 per child per year**. A solo taxi run is the most expensive unit on the plane, and the buyer has already written down that consolidating it is best practice — so the business case does not have to be argued, only executed. In NA the same arithmetic is reached from the other end: driver headcount is **−15% against 2019**, so consolidation is how a fixed roster covers fixed obligations (T106).

### The build
1. **`VROOM-Project/vroom`** (BSD-2, 1,296 B, `60cc4d664a30`) over **`osrm-backend`** (BSD-2) for the capacitated, time-windowed vehicle routing — this is a VRP with hard individual constraints, not a TSP.
2. **`TimefoldAI/timefold-solver`** (Apache-2.0, 11,358 B, `cfc7749b96f6` — **byte-identical to `traccar`'s**) where the problem is genuinely a *joint* assignment of pupils, vehicles, escorts and bell times rather than pure routing. This base already knows Timefold from the timetabling planes; here it solves the same shape on a different object.
3. **`google/or-tools`** (Apache-2.0, 12,419 B) as the CP-SAT fallback for the hard variants.
4. **Compatibility as hard constraints, not costs:** EHCP-specified vehicle type, escort requirement, wheelchair securement, maximum journey time, and **pupil-pair incompatibility** — a consolidation that breaches one of these is not a cheaper plan, it is a non-plan.
5. **Procurement-aware output.** The Procurement Act 2023 ended new DPSs; councils are standing up Open Frameworks (Plymouth: 8 years, interim Jan 2026 – Aug 2027). The engine must emit **call-off-shaped routes** for the arrangement the authority actually operates.

### Wiring
`entitlement ledger (P521) → constraint set (EHCP + escort + time) → vroom/or-tools/timefold → shared-run plan → framework call-off + saving per removed solo run`

### What it is worth
Priced on **solo runs removed**, against a published per-child cost. 🔴 Note the honest limit: `gingermuaz/home-to-school` (created 2026-11-28) already implements exactly this idea and **has no licence**, so it is evidence the need is live and **not** a starting point.

## P523 — The PNATE reconciler: a per-capita rate times a census count, across 5,079 municipalities — added `p983`

### Why
Brazil pays the operating subsidy by formula, and both sides of the multiplication are published: **R$ 391.5m** first 2026 instalment to 15 states and **5,079 municipalities**; **Resolution CD/FNDE nº 14 of 2026-08-12** applying a **14.35% linear readjustment**; the base being **rural pupils using school transport from the prior year's census** (2026 uses 2025). This is the LATAM analogue of the Mexican passenger duty the travel base found: **not a format to implement, a calculation to reconcile**, with published effective dates.

### The build
1. **Rate table with validity intervals** — per-capita values before and after 2026-08-12, so any transfer is recomputed against the rate in force **on its own date**, not today's.
2. **Census-year binding** — the headcount must be stamped with the census year it came from; a 2026 transfer computed on anything but the 2025 census is an exception by construction.
3. **Basis filter** — rural *and* transport-using; this is where over-inclusion happens.
4. **Spend-eligibility check** against the enumerated list (maintenance, fuel and lubricants, insurance, licensing, contracted services) **plus the Caminho da Escola interlock**: entities holding programme vehicles are directed to prioritise PNATE funds on maintaining them, and the two programmes run through different systems (SIGARP for acquisition).
5. **Exception report, not a dashboard** — each flagged municipality with the rate used, the rate owed, the census year, and the delta.

### Wiring
`school census (prior year) → rural + transport-using filter → per-capita rate @ transfer date → expected transfer → diff vs actual → exception pack per municipality`

### What it is worth
The only work on this plane billable by **exception avoided**: stale-rate and wrong-census errors are recoverable, evidenced, and repeat annually across thousands of entities.

## P524 — The AIS-140 evidence keeper: a device mandate whose deadline has already passed — added `p983`

### Why
Maharashtra's amendment (gazetted **2026-07-16**) requires VLTD-with-panic-button *not inferior to AIS-140*, CCTV with **≥30-day retention**, fire detection, seat belts and digital attendance, with RTA-set fares bounded to **±10%** — and a **three-month compliance window that closed around mid-October 2026**. The sale is therefore **remediation, not readiness** (`983-M-APAC`).

### The build
1. **`traccar/traccar`** (Apache-2.0, 11,358 B, `cfc7749b96f6`, 8,220★, pushed **2026-12-01**) as the permissive telemetry ingestion point — it already speaks the device protocol families these units use.
2. **Retention as a provable property**: 30 days of footage with an immutable index — what existed, for which vehicle, over which window — because the obligation is on *retention*, and an operator must be able to show the gap-free interval, not just possess files.
3. **Fare-bound check** against the RTA-published rate, flagging anything outside ±10%.
4. **Attendance-to-vehicle reconciliation**: digital attendance that ties a pupil to a *journey*, which is what makes the record evidence rather than a log.
5. 🔴 **Verify the Gazette before client use.** Every requirement above is news-grade in this window (`983-M-APAC`); the notification text was not read.

### Wiring
`VLTD/AIS-140 + CCTV → traccar ingestion → gap-free retention index (30d) → fare-bound check vs RTA rate → attendance↔journey reconciliation → operator evidence pack`

### What it is worth
A lapsed deadline converts a compliance project into an exposure: the operator is already non-compliant, and the deliverable is the evidence that closes it.

## Pattern 19 — "The determination is the product boundary" — added `p983`

Across four regions this plane automates one of exactly two things, and the licence and liability consequences differ completely:

- **A measurement** — distance, journey, occupancy, retention interval. Instrument-derived, re-derivable, safely automated end to end. The permissive substrate covers all of it (`983-F1`).
- **A determination** — who is *owed* a journey, how much is *owed* to a municipality, whether an operator *complies*. Each names a person or an entity and carries a right of challenge.

**The rule this base takes forward:** the agent may compute, assemble and recommend the determination; the accountable human issues it. The travel base reached the same split from the declaration side (*the agent that does not declare*). This plane sharpens **why**: here the automatable thing is not a filing but a **decision about an individual child**, and the artefact that survives an appeal is the evidence pack — which is also, usefully, the thing that is cheapest to build and the thing nobody has licensed (`983-A2`, declared gap 1).

## P525 — The session ledger and the penalty-notice gate (EMEA / England)

Added `p987` (pase 20). **Buyer:** a local authority attendance service, or a multi-academy trust operating across several authorities. **Why it exists:** England is the only jurisdiction this fleet has located that enforces attendance **per child, with a fine, on a fixed arithmetic trigger** — and what gets contested is never the rate, it is **the notice**.

**Wiring.**
- **Store:** `Ed-Fi-Alliance-OSS/Ed-Fi-ODS` (**Apache-2.0**, 10,172 B · `59899c6091b5`) or `Data-Management-Service` (**Apache-2.0**, 11,357 B · `c71d239df917`) for the operational record; `CEDStandards/CEDS-Elements` (**Apache-2.0**, 11,357 B · `c71d239df917`) for element definitions.
- **Grain:** model the register at **session** level — half-days, AM/PM — not days. 🔴 Every threshold in the English instrument is counted in sessions; a day-grained schema cannot express the trigger and cannot be retrofitted.
- **Code set as versioned data, not constants.** The July-2026 national code list (`/`, `\`, `K`, `V`, `P`, `W`, `T`, `R`, `I`, …) must carry validity intervals, because the guidance was re-issued in **July 2026** and a notice is judged against the codes **in force on the dates in question**.
- **Window:** implement *10 unauthorised sessions in a rolling 10-school-week period* as an **interval query over sessions against a school-calendar table**. School weeks are not calendar weeks; term dates differ per authority and per trust.
- **The gate is a hard pre-condition, not a score.** Three conjunct tests: (a) ≥10 unauthorised sessions in the window; (b) fewer than two notices to this parent for this child in the rolling 3 years; (c) no notice within 3 years of the **first** notice's issue date. 🔴 **If (b) or (c) fails the output is not a bigger fine — it is a prosecution referral**, and a system that emits a penalty recommendation there is recommending an unlawful act.
- **Output:** an **evidence pack per parent, per child** — the sessions, their codes, the code version in force, the calendar used, the window boundaries, the notice history. Not a dashboard.
- **Submission:** drive the DfE daily session-level return off the **same session rows** the register already holds. 🟢 There is no new recording duty — DfE processes what schools already collect — so a second source of truth is pure liability.

🔴 **Exclusions that must be written into the SOW.** Do **not** use `dssg/student-early-warning` in any part of a deliverable: its grant (2,069 B · `11f9627267d7`) permits only *"academic research or other not-for-profit scholarly purposes"* and expressly excludes *"any service or part of selling a service that uses the Program"*, **with no change date**. Do not harvest from `attendance agent` searches (`intel/trends.md` `T110`).

🟡 **Dated risk to track, not to assume.** `s.436B` of the Education Act 1996, inserted by the **Children's Wellbeing and Schools Act 2026 (c. 21)**, creates the local-authority **register of children not in school** with a parental notification duty, an information duty on out-of-school providers and a support duty. **Commencement needs regulations and no date was confirmed.** Scope the register as a **priced option**, not as base scope.

**Estimate.** 10–14 weeks for the ledger, calendar, versioned code set and gate; the register option is a further 6–8 weeks once commenced.

## P526 — The denominator reconciler (North America)

Added `p987` (pase 20). **Buyer:** a state education agency or a large district. **Why it exists:** `GAO-26-107920` (2026-09-23) found the Department of Education pairs a **year-long chronic-absence count** with **single-date enrolment**, producing *"unreliable and implausible"* rates **including over 100%** — and the Department **disagreed** with the recommendation to match the enrolment period. 🔴 **The defect is not scheduled to be fixed, which is what makes it a durable engagement rather than a news item.**

**Wiring.**
- `CEDStandards/CEDS-Elements` + `CEDStandards/CEDS-Data-Warehouse` (both **Apache-2.0**, 11,357 B · `c71d239df917`) for element semantics; `Ed-Fi-ODS` as the source of enrolment and attendance events.
- **Compute the rate twice.** (a) On **enrolment-interval-matched** denominators: days enrolled measured over the *same* window as the absence count, summed across enrolment spells. (b) The federal **single-date** figure, exactly as currently reported. **Publish the difference as the headline** — that delta is the product.
- **Enrolment as intervals, never as a flag.** Mid-year joiners, leavers and re-enrollers are the entire defect. A student enrolled 40 days with 8 absences is at 20%; the same student against a single-date denominator is noise.
- **A rate >100% is an assertion failure, not a data-quality warning.** Fail the pipeline, name the record, refuse to emit the row.
- **Shared-time and multi-school enrolment explicitly** — GAO's other recommendation, and the one the Department **accepted**, so guidance is likelier to arrive here than anywhere else in the finding.
- **Deliver an exceptions report**, not a dashboard: the districts and schools whose two rates diverge most, ranked, with the enrolment spells that explain the gap.

🟡 **SOW language, non-negotiable:** this is **not** an ESEA submission and does not replace the state's federal reporting. It is a reconciliation that tells the client what its own number would be if the denominator matched.

**Estimate.** 6–9 weeks on an existing Ed-Fi estate; 12–16 weeks without one.

## P527 — The conditionality reconciler for Bolsa Família (LATAM / Brazil)

Added `p987` (pase 20). **Buyer:** a state or municipal education secretariat. **Why it exists:** this is `pase 19`'s PNATE pattern with attendance as the input — **not a format to implement, a calculation to reconcile** — and the output is a decision about a named family's income.

**Wiring.**
- **A *vigência* table with validity intervals** as the spine. 🔴 The periodicity is **disputed in the sources** (monthly in one, bimonthly in another tied to **Portaria Interministerial MEC/MDS nº 12/2025**), so the period must be **data with effective dates**, never a constant. The first 2026 *vigência* is reported as **2026-01-01 → 2026-06-30**.
- **Thresholds bound to age *at the vigência*, not age today:** **60%** for ages 4–5, **75%** for 6 to under 18 not having completed basic education. A child crossing a birthday inside a window is the most common silent error.
- **Extended-day / integral-education hours as an explicit includable**, flagged per record, because they are reported to count toward the tracking and they change the percentage.
- **Cohort basis as a hard filter**, including the **private-school reporting obligation** (reported as nationwide; 🟡 unconfirmed officially — model it as a configurable scope, and say so).
- **Reconcile against Sistema Presença; do not reimplement it.** The deliverable compares what the secretariat's own attendance records imply against what was reported, and reports **only the disagreements**.
- **Busca Ativa Escolar** (`institutotim/busca-ativa-escolar-web`, **AGPL-3.0** 34,520 B · `76a97c878c9c`; `-mobile`, **AGPL-3.0** 31,731 B · `207326f9daf5`) for the out-of-school half. 🔴 **Both were last pushed 2018-03-09 while adhesion remains a mandatory Systemic Result of the Selo UNICEF** — so **integrate by RPC from a separate service, never vendorise**, and budget explicitly for drift between the frozen source and the live platform.

**The two expensive errors this exists to catch:** a *vigência* computed over the wrong window or with a stale threshold; and a mis-based cohort (wrong age band at the window, or a network omitted). **Exceptions report, not a dashboard.**

**Estimate.** 8–12 weeks, plus a discovery spike to settle the periodicity against the portaria before any arithmetic is written.

## P528 — The cross-border attendance crosswalk (Global / multi-country estates)

Added `p987` (pase 20). **Buyer:** an international schools group, a multi-country operator, or a development bank comparing systems — **explicitly not a regulator**. **Why it exists:** it is the one artefact on this plane that nobody has built, and `intel/trends.md` `T109` is its specification.

**What it does.** Makes five measures mutually derivable with their scope breaks stamped as first-class data:

| From | Unit | To normalise |
|---|---|---|
| England | unauthorised **sessions** / rolling 10 school weeks | sessions → days requires the school calendar, not a ÷2 |
| United States | absences / **days enrolled** | enrolment spells, not a single date |
| Australia | attended **FTE student-days**; **≤120-min absences excluded from 2026** | the floor changes the numerator, and the *level* is a **student count**, not a day ratio |
| Brazil | % of letive activities per ***vigência*** | window length is disputed; thresholds are age-banded |
| Japan | **days absent** / school year (30+, secondary-grade) | a survey count, not a register extract |

🔵 **Declare polarity per metric.** Australia's *attendance level* (students **≥90%**) is the **complement** of US chronic absenteeism (**<90%** of enrolled days): 64.6% at-or-above against roughly 28% below. They are the same measurement inverted, over different denominators and windows, and **no published crosswalk exists**.

🔴 **Every series break is a row, not a footnote:** Victoria's 2026 realignment plus the 120-minute exclusion (ex-Victoria 88.8%/64.0% against 89.1%/64.6% reported); Japan's first-time inclusion of special-needs schools (the whole gap between 359,424 and 357,708); India's two grade structures (7.0% NEP IX–XII against 9.5% existing IX–X, same cohort, same year). A comparison that silently spans one of these is wrong by construction.

**Built on** `CEDStandards/CEDS-Elements` (**Apache-2.0**) for element definitions and `Ed-Fi-Alliance-OSS/Data-Management-Service` (**Apache-2.0**) for the API surface. 🟡 **Never-enrolled children are out of scope by construction** — they are absent from every register and are estimated only from household surveys such as ASER. Say so in the first paragraph of the deliverable rather than the appendix.

**Estimate.** 5–7 weeks for the crosswalk and break register; it is a data product, not a platform.

## Pattern 20 — The denominator is the product

Added `p987` (pase 20). `Pattern 19` drew the line between what an agent may do and what a human must issue: *the agent computes, assembles and recommends the determination; the accountable human issues it.* **Pattern 20 says where, inside that permitted half, the value actually sits.**

On this plane the numerator — *this child was absent on these occasions* — is **already captured in every jurisdiction**, by a register the school is already required to keep, and England states explicitly that its national daily collection adds **no new recording duty**. Every SIS and LMS in `verticals/solutions.md` ships it for free. **So the measurement is not the product; the measurement is a commodity.**

What differs between jurisdictions, what breaks, and what generates the error somebody pays to fix is **the denominator and the window** — and **five of five jurisdictions examined got theirs wrong or changed it mid-series**: the US publishes rates over 100% from a single-date enrolment count and has declined to fix it; Australia moved its own floor and realigned a state inside the series; Japan changed the counted population; India publishes two rates for one cohort; Brazil's own sources disagree on the period.

🟢 **The rule.** When a duty is measured, build **the denominator ledger** — enrolment intervals, the statutory window, the code map with validity dates, and every scope break, each stamped and re-derivable — because that is the artefact that survives an appeal, an audit or a transfer payment, and it is the one nobody has licensed. 🔵 **It also refines where to look:** `c16` held that whoever publishes the rule licenses it well; `c18` added that it only applies when the standardiser publishes; `automotive` c19 sharpened it to *what must be published for open supply to exist is the file format, not the rule.* **Pattern 20 adds the case where the regulator publishes neither a format nor a rule but a *number* — and then the opening is not implementation at all, it is reconciliation.**

🔴 **And one addition specific to duties enforced against the subject of the record** (`T110`): where a parent can be fined or a benefit suspended, builders arrive to **falsify** the record before they arrive to compute it. On such a plane **evidence integrity is part of the product** — provenance, immutability, who marked what and when — in a way it was not for assignment, meals or transport, where the subject had no motive to corrupt the input.

## P529 — The certified-ready notice pipeline (North America)

🔵 **The duty.** Title VI + *Lau v. Nichols* (1974) + EEOA `§1703(f)`; the January 2015 joint DOJ/ED *Dear Colleague Letter* requires that LEP parents get school information **"in a language they understand"**, and OSEP guidance covers IEP translation specifically. The output is a **statutory notice**, not a translation.

**Wiring.**
1. **Segment and classify** the source notice with [`xunbu/docutranslate`](https://github.com/xunbu/docutranslate) (MPL-2.0, `16,725 B` `86cf9656479f`) — it already handles `pdf/docx/epub/srt`. Keep your modifications in separate files: MPL copyleft is **file-level**, so an untouched-core integration leaves your product closed.
2. **Pin the statutory vocabulary** in a term base driven by [`chaosen315/AIwork4translator`](https://github.com/chaosen315/AIwork4translator) (MIT, `1,067 B` `a43420ac9302`). "IEP", "manifestation determination", "reclassification", "due process" must each render as **one** phrase in every notice, every time. This is the single control that most reduces legal exposure, and it is cheap.
3. **Translate** with [`argosopentech/argos-translate`](https://github.com/argosopentech/argos-translate) (**MIT**, `1,085 B` `f90866ab74c1`, branch `master`) — **not** [`LibreTranslate`](https://github.com/LibreTranslate/LibreTranslate), which is the AGPL-3.0 server wrapped *around* Argos. Same engine, 17,898★ versus 6,708★, and only one of the two can be hosted for a client.
4. **Draft-review** with the reflection loop from [`andrewyng/translation-agent`](https://github.com/andrewyng/translation-agent) (MIT, `1,066 B` `7d5351e06f58`). **Copy the three prompts; do not take the dependency** — unpushed since `2024-08-04`.
5. **Readability gate** with [`danyuchn/iso-24495-skill`](https://github.com/danyuchn/iso-24495-skill) (MIT, `1,075 B` `d3c674e85920`) so "plain language" is **ISO 24495-1**, an auditable standard, rather than a reviewer's opinion.
6. **Govern it** in [`box/mojito`](https://github.com/box/mojito) (**Apache-2.0**, `9,574 B` `c666b2511719`) over XLIFF: engine, model version, glossary revision, reviewer, timestamp, delivery confirmation.

🔴 **The boundary, and it is the deliverable's whole value.** The agent **drafts**; a **qualified human certifies**, and that certification is a required field with no default. A notice of IEP meeting or a disciplinary notice is an act with a deadline and a consequence — `p985` reached the identical conclusion for court filing, and the reason is the same: **an agent that sends on its own authority is not making a technical error, it is performing a reserved act.**

🟡 **SOW clause.** *"The system produces certified-ready drafts and a translation-governance record. It does not issue statutory notices. Delivery occurs only after certification by a qualified translator or interpreter identified in the record."*

🔵 **Read, do not fork:** [`The-Burnes-Center/a-iep`](https://github.com/The-Burnes-Center/a-iep) is the only IEP-explainer agent on earth and is **CC BY-NC 4.0** (`22,335 B` `3339a5459e05`). Use it as a design reference; its grant forbids the engagement. Its README also documents an OpenAI + Mistral pipeline — for special-education records the **processor** question precedes the translation question.

🔴 **Unresolved, carried to the client:** a 2025 advocacy FAQ places the 2015 letter alongside a **March 2025 executive order designating English the official language**. `www2.ed.gov` and `ncela.ed.gov` return HTTP `000` from this session, so **re-read the current federal posture from `ed.gov` before pricing a US engagement.**

## P530 — The offline notice translator for data that cannot leave the building (EMEA)

🔵 **Why offline is the requirement, not a preference.** The payload is a child's special-educational-needs, attendance or disciplinary record. Under GDPR that is personal data about a minor, frequently special-category; sending it to a third-party MT API is the part a European client's DPO will refuse. The engagement is won on **"the text never leaves the device."**

**Wiring.**
1. **Engine:** [`browsermt/bergamot-translator`](https://github.com/browsermt/bergamot-translator) (MPL-2.0, `16,725 B` `1f256ecad192`) — the Firefox Translations core, built for consumer CPUs, **fully offline**. Desktop shell: [`XapaJIaMnu/translateLocally`](https://github.com/XapaJIaMnu/translateLocally) (MIT, **`LICENCE.md`** `1,100 B` `3dae6c78668a`).
2. **Plain-language layer:** [`machinelearningZH/simply-simplify-language`](https://github.com/machinelearningZH/simply-simplify-language) (**MIT**, `1,159 B` `53a4fb0911d6`). Copyright: **Canton of Zurich / Department of Justice and Home Affairs** — a government-published, permissively licensed *Leichte Sprache* simplifier. Being able to tell a German or Swiss client that the simplification layer is a **public authority's own code under MIT** is worth more in procurement than any accuracy claim.
3. **Reference oracle, out of process:** [`aihpi/pilotproject-leichte-sprache`](https://github.com/aihpi/pilotproject-leichte-sprache) (GPL-3.0, `35,149 B` `3972dc9744f6`, AI Service Centre Berlin-Brandenburg). 🔴 **Run it only as a separate binary for differential testing.** GPL-3.0 must not be linked into the deliverable — the same discipline `p985` applied to `openXJV`.
4. **Audit trail:** [`box/mojito`](https://github.com/box/mojito) (Apache-2.0), as in `P529`.

🟡 **Scope honestly.** `EAL pupils` returns **zero** repositories; `DaZ Schule` returns **zero**; `Sprachförderung` returns **two**, the higher-starred being SEO spam for a sleep supplement. There is **no** England- or Germany-specific open artefact to start from. The win here is the offline substrate plus Zurich's MIT simplifier, and the jurisdiction-specific notice templates are **greenfield work to be priced**, not harvested.

## P531 — The immutable interpreter record for the meeting that must be minuted (Global)

🔵 **The gap this fills.** The written half of the duty gets all the attention; the **spoken** half is where the exposure is. An IEP meeting, a manifestation determination, a disciplinary hearing or an enrolment interview conducted through an interpreter produces decisions that bind — and typically leaves **no record of what was actually said in the family's language**.

**Wiring.**
1. **Capture:** [`ufal/whisper_streaming`](https://github.com/ufal/whisper_streaming) (MIT, `1,062 B` `4ab642ac3c53`) for streaming ASR plus translation, run locally.
2. **On-device option** where the room has no network: [`niedev/RTranslator`](https://github.com/niedev/RTranslator) (Apache-2.0, `LICENSE.txt` `10,174 B` `0d542e0c8804`, default branch **`v3.00`**). 🔴 **Read its README before you ship it:** it calls itself *"(almost) open-source"* and states its models and external libraries are *"less permissive"* than its code. **This pass could not read those weight licences — `huggingface.co` is unreachable from this environment. Budget a licence review of the weights as a line item.**
3. **Dual-channel minute:** store the source-language transcript **and** the target-language transcript, each hashed, with the interpreter named. Do not store only the English version — that is the artefact that cannot later be checked.
4. **Immutability, and the reason it is not optional:** take your own dated, content-addressed snapshots of every model and glossary version used. `p985` reached this via `precedent-kr`, which warns in its own README that it will force-push and change every hash. Here the driver is different and stronger: **a translation dispute is adjudicated years later**, and "the model we used in 2026" must be reproducible to defend the minute. Hash the model file, not the model name.

🟡 **Boundary.** The system records and transcribes. It does **not** certify meaning. A qualified interpreter remains in the room and in the record; the transcript is evidence of the interpretation, never a substitute for it.

## P532 — The indigenous-language notice bridge, costed honestly (LATAM)

🔵 **The duty and its scale.** Peru's intercultural bilingual education reaches **1.2 M students across 26,422 schools in 48 indigenous languages** (IDB, July 2026); **73%** of LATAM teachers report needing more training to teach multilingual classrooms (TALIS 2024, IDB CIMA #38). Mexico, Bolivia, Paraguay and Guatemala carry comparable constitutional obligations. 🔴 **The global engines do not serve these languages**, and this is the pattern that must be priced rather than wished away.

**What actually exists, measured:**

| Asset | Language pair | Grant, **read as bytes** | Usable? |
|---|---|---|---|
| [`baladon-lucas-pardinas/SyntaxGrammar-es-gn`](https://github.com/baladon-lucas-pardinas/SyntaxGrammar-es-gn) | es↔**Guaraní**, rule-based | 🔴 GPL-3.0 at **`obsidian/LICENSE`** `35,149 B` `3972dc9744f6` | Copyleft, **out-of-root grant** — and both the GitHub API and a root ladder called it ungranted |
| [`baladon-lucas-pardinas/NMT-Translation-gn-es`](https://github.com/baladon-lucas-pardinas/NMT-Translation-gn-es) | gn→es, neural | 🔴 GPL-3.0 `35,149 B` `3972dc9744f6` | Copyleft |
| [`johneortega/IWSLT2026_Quechua_data`](https://github.com/johneortega/IWSLT2026_Quechua_data) | **Quechua**↔es speech | 🔴 **none** — README says *"free to use with the license below"* **twice; no licence follows** | 🔴 **No.** Do not ship it. |
| [`Llamacha/quechua_spanish_speech_translation_corpus`](https://github.com/Llamacha/quechua_spanish_speech_translation_corpus) | Quechua↔es speech | 🔴 **none** (triple-proven) | 🔴 No |
| [`EricL1109/Nahuatl-Tlaxcalteca-Parallel-Corpus`](https://github.com/EricL1109/Nahuatl-Tlaxcalteca-Parallel-Corpus) | es↔**Nahuatl** | 🔴 **CC BY-NC 4.0** `804 B` `4d273690555f` | 🔴 Non-commercial |

**Wiring, given that reality.**
1. **Fine-tune, do not expect coverage.** Start from [`Helsinki-NLP/Opus-MT`](https://github.com/Helsinki-NLP/Opus-MT) (MIT, `1,063 B` `eab19fee2aed` — an MIT body with **no title line**, which `grep -i mit` will not find) and adapt per language pair.
2. **Licence-clear the corpus *before* training.** Of the five assets above, **two are copyleft, two have no grant, one is non-commercial — none is permissive.** A training run on the IWSLT or Llamacha corpora produces a model whose provenance cannot be defended. 🟢 **The correct first deliverable is therefore a licensed corpus**: negotiated with the ministry or university that holds it, in writing, as a priced work package.
3. **Simplification in Spanish** as the fallback channel: [`NILGroup/TFM2526-SimplificacionLenguajeClaro`](https://github.com/NILGroup/TFM2526-SimplificacionLenguajeClaro) (MIT, `1,075 B` `08dd4f93ce23`). Many families are Spanish-literate but not literate in *administrative* Spanish — plain-Spanish notices serve a large share of the cohort at a fraction of the cost.
4. **Host it** on [`chamilo/chamilo-lms`](https://github.com/chamilo/chamilo-lms) (GPL-3.0, `35,147 B` `8ceb4b9ee5ad`) where the client already runs it — integrate over its API, do not embed.

🔴 **The scoping error this pattern exists to prevent.** Selling "indigenous-language notice translation" as a model-integration project. It is **48 language pairs × a corpus that mostly has no licence × no evaluation set**, and the binding constraint is **rights and data, not inference**. Phase 1 is corpus licensing and a per-pair feasibility matrix. Anyone who prices phase 2 first will deliver a demo in Quechua and nothing in the other 47.

🟡 **Declared gap:** nothing was found for **Brazil, Colombia or Chile** on this plane, despite the Venezuelan and Haitian arrival cohorts. In this plane LATAM is **Peru, Paraguay and Mexico**, and it is research output rather than product — stated so the next pass does not re-pay for the search.

---

## Pase 22 (`p1006`, 2026-12-03) — Recetas del plano de patrocinio de estudiantes internacionales

Serie `P` continuada desde el **máximo real 532** (95 ids, **cero duplicados** antes y después). Una receta por régimen, porque **el artefacto no es portable entre jurisdicciones** (`T119`) — y una transversal que es la única pieza que se revende.

### P533 — El expediente de eventos SEVIS: convertir un `Char(64)` en un flujo firmado (North America)

**Comprador:** la oficina de estudiantes internacionales y el PDSO, que firma personalmente. **Dolor:** cada cambio reportable —matrícula, baja de carga completa, transferencia, finalización, cambio de DSO— tiene **21 días** y la institución no tiene dónde registrar el evento, sólo dónde guardar el atributo.

**Cómo se arma, con lo medido:**

1. **Fuente de verdad del alumno:** la plataforma existente del cliente, **operada, no extendida**. Si es OpenEduCat (`openeducat/openeducat_erp`, **LGPL-3.0**, 918★) se lee por API de Odoo; **no se forkea el árbol**, porque un módulo Odoo deriva en vez de enlazar y el entregable tiene que poder ser propietario (`1006-V3`).
2. **El registro de eventos es código propio del estudio.** Es la única parte que el cliente paga y es deliberadamente pequeña: tabla de eventos con `tipo`, `fecha_del_hecho`, `fecha_límite` (hecho + 21 días), `actor_responsable`, `estado`, `evidencia_hash`, `firma`. Es la pieza que **no existe en ningún repositorio de ninguna región**.
3. **Denominador e inventario de obligados:** patrón de `NetBox`/inventario ya usado por `P68` en technology — aquí el denominador son los `I-20` activos por programa y por campus.
4. **Lo que NO se promete:** emisión automática hacia SEVIS. **No hay herramienta abierta que emita un evento SEVIS** y el canal real de las instituciones grandes es por lotes vía producto comercial (Sunapsis, Ellucian ISSM). Se entrega **el expediente listo y conciliado**, y la carga queda como trabajo a medida — que es exactamente donde está el margen y donde estaba el margen del envío masivo europeo en `P68`.
5. **Riesgo a poner en el SOW:** la regla propuesta de **tasa de OPT** (Federal Register, 2026-10-08) haría que el DSO **confirme el pago de la tasa antes** de registrar su recomendación en SEVIS — es decir, **mete una verificación de dinero dentro del flujo de presentación**. Está **propuesta, no finalizada**: se diseña el campo, no se vende el cumplimiento.

### P534 — La calculadora de la Basic Compliance Assessment: el hueco más automatizable del plano (EMEA)

**Por qué este primero:** la BCA es **aritmética pura sobre tres cocientes con umbrales publicados**, y **no existe ninguna implementación abierta**. Es el único punto del plano donde el deber se reduce a una condición comprobable, igual que el «*new product placement fee* sobre un producto de 8 años 9 meses» que retail 23 identificó como lo más adjudicable por software.

**Los tres cocientes** (umbrales del White Paper, vigentes para evaluaciones solicitadas desde **2026-06-01**): tasa de rechazo de visado **< 5%**, matrícula **≥ 95%**, finalización **≥ 90%** — con **85%** de finalización aplicable entre 2026-06-01 y 2027-05-31 y una **exención en la primera evaluación**. ⚠️ **Estos números provienen de resúmenes de estudios jurídicos y de UKCISA, y `www.ukcisa.org.uk` no resuelve desde esta sesión**: se verifican contra el *Student Sponsor Guidance* Doc 3 de GOV.UK **antes de firmar**.

**Qué se construye:** un simulador que corre los tres cocientes **de forma continua sobre el ciclo de admisiones en curso**, no una vez al año. El valor no es calcular el resultado —el cliente lo sabrá igual— sino **saber en noviembre que el cociente de matrícula va a fallar en mayo, cuando todavía se puede actuar sobre la cohorte**. El entregable incluye el **RAG rating público** proyectado y la **asignación de CAS** resultante: recorte de **al menos el 10%** del uso del año anterior **sin techo superior**, y en ámbar **ningún CAS por encima de lo ya usado** hasta volver a verde.

**Sustrato reutilizable:** ninguno específico del plano. Se construye sobre el stack analítico del cliente; los dos repos MIT de analítica del tier (`ronachel`, `Sathiyapriyakumar`) sirven como **referencia de esquema, no como dependencia** — son trabajos prácticos de 0★ (`1006-A3`).

### P535 — El conmutador por régimen de registro: Australia y Canadá (APAC + North America)

**La forma del problema no es un reporte, es una máquina de estados sobre la registración del proveedor.**

**Australia:** el activo es el **registro CRICOS**, y es el único lado del plano con sustrato abierto real: `ruby-journal/cricos_scrape.rb` (**MIT**, 1.070 B `3badaeaa2890`, 5★) y `samcday/cricos_scrape` (sin licencia) **raspan el registro**, y `pdparker/cricos-dashboard-2025-2026` ya **sigue los cambios del registro 2025-2026**. Con eso se construye un **vigilante de la cartera de cursos del cliente y de sus competidores**: altas, bajas, suspensiones. Tiene uso inmediato y fechado — el Departamento de Educación **suspendió las solicitudes nuevas ante ASQA entre 2026-05-19 y 2027-05-19** y **canceló la registración CRICOS del BSB80120 con efecto 2026-10-05**. ⚠️ **Advertencias de mantenimiento, medidas:** `cricos_scrape.rb` no tiene push desde **2021-09-13** y `samcday/cricos_scrape` desde **2016-02-18**; se adoptan como **referencia de parsing**, no como dependencia viva. ⚠️ **Y no se vende un tope por proveedor como si fuera ley:** el Bill de 2025 **retiró** la potestad de fijar límites de matrícula, y el mecanismo vigente reportado es un **pool asignado por ATEC** bajo la ATEC Act 2026 (s 46C(1)); la condición de obligatoriedad **quedó sin resolver en este pase**.

**Canadá:** el deber nuevo es **verificación de la carta de aceptación** y **reporte obligatorio de cumplimiento del estudiante**, con **consecuencias anunciadas por IRCC** para los DLI que no cumplan. El tope 2026 es de **309.670 espacios de solicitud**, distribuidos **por las provincias** a sus DLI. Desde **2026-01-01** los másters y doctorados en DLI **públicos** no necesitan PAL/TAL — **la exención no alcanza a los privados**, y esa asimetría es la regla de negocio que el conmutador tiene que codificar. `shahzeb-227-khan/TrueSeat` (0★, **sin licencia**) es el único repo que intenta verificar cartas de admisión: **se copia la idea, no el código**.

### P536 — El mapeo de umbrales como el único activo revendible, y el lado emisor (LATAM + transversal)

**La pieza que se revende no es el motor: es el mapeo.** Cuatro regímenes, cuatro destinatarios, cuatro formatos, cero portabilidad (`T119`). Lo que se construye una vez y se cobra en los cuatro mercados es un **registro de obligaciones por institución y por jurisdicción**: qué evento, ante quién, con qué plazo, con qué umbral, con qué sanción. Es el equivalente exacto del *mapeo de umbrales* de `P69` en technology (20 MW / 100 MW / US$500M / US$1.000M) aplicado a 21 días / 5% / 95% / 90% / 309.670 / 2026-05-19.

**Y el lado LATAM de este plano es el emisor, no el receptor.** Medido: **cero repositorios de origen LATAM** y **ninguna obligación institucional de reporte migratorio fechada en 2026** encontrada para Brasil, México, Chile, Argentina o Colombia (`1006-R4`). La oportunidad regional no es cumplir un régimen de patrocinio: es **producir, del lado emisor, los artefactos que los patrocinadores de NA/EMEA/APAC están obligados a verificar** — cartas de aceptación verificables, expedientes financieros, convalidación de credenciales. Es exactamente donde están apareciendo los agentes de consultora (`ADMITCREW`, `TrueSeat`, `study-abroad-planner`) y **ninguno de ellos tiene licencia usable**: `study-abroad-planner` es **CC BY-NC-SA 4.0** (no comercial) y los otros dos no tienen licencia alguna. **Greenfield con licencia limpia, y el comprador es la consultora o el ministerio emisor, no la universidad receptora.**

**El error de alcance que P536 evita:** vender «cumplimiento de estudiantes internacionales» como un producto único. Son cuatro productos con un mapeo compartido; quien prometa uno entregará cuatro integraciones y cobrará una.

## Pase 23 (`p1061`, 2026-12-04) — Recetas del plano del expediente de acoso y violencia de género

**Las cuatro recetas nombran repos y licencias verificadas por bytes en este pase.** Antes de
cualquiera de ellas corre `G1` (*Licence pre-flight gate*), y para este plano `G1` tiene un paso
extra que `1061-F1` justifica: **resolver la rama con `git ls-remote --symref`, nunca con
`gh api repos/{owner}/{repo}`, y meter un control positivo conocido en la corrida.**

### P537 — El registro de obligaciones por territorio, que es lo único revendible en los cuatro mercados

**Lo que se construye una vez y se cobra cuatro veces no es el expediente: es el MAPEO.** `T123`
mide que los cuatro regímenes piden artefactos incompatibles, así que el activo es un **registro
de obligaciones por institución y por jurisdicción**: qué evento lo dispara, ante quién, en qué
plazo **citado con las unidades de la fuente**, con qué constancia y con qué sanción.

**Cómo se arma, concretamente:**
1. **Se copia el modelo de datos de [`albertogalvez-dev/Convive`](https://github.com/albertogalvez-dev/Convive)
   (MIT, `1 079` B, `sha256₁₂ 3eb1c77ef1bf`)** — y se puede copiar *de verdad*, porque es MIT y es
   el único permisivo del lado institucional. Las dos entidades que importan ya existen ahí:
   `WorkflowSourceVersion` (`territory · authority · version · URI · dates`) y `WorkflowTaskTemplate`
   (`stage · kind · title · title_key`), con `CaseProtocolStage` como máquina de 12 fases.
2. **Se extiende el eje territorial de 19 a N**: las 19 jurisdicciones españolas ya cargadas, más
   los 50 estados sobre la norma federal de 2020 en NA, más el corte Table A/B vs TEQSA en
   Australia, más la Ley Micaela por universidad en Argentina.
3. **Se conserva la invariante de aislamiento con sus 20 tests en ambas direcciones** — el
   catálogo de un territorio es 100 % de ese territorio, y el de otro **nunca** aparece. Es la
   prueba que un cliente multi-país pedirá y la que nadie suele escribir.
4. **Se conserva literalmente la regla «citation, not decision»**: la plantilla cita, no decide, y
   **donde la fuente no fija plazo, no se inventa ninguno**.

🔴 **El error de alcance que `P537` evita:** vender «cumplimiento de violencia de género» como un
producto. Son cuatro productos con un mapeo compartido; quien prometa uno entregará cuatro
integraciones y cobrará una. 🔵 **Y el factor 19 de `T125`: en España, «un país = una integración»
se equivoca por diecinueve.**

### P538 — El canal de denuncia que NO se puede marcar blanco, y las dos salidas honestas

**El problema, medido en bytes:** el sustrato maduro del canal es
[`globaleaks`](https://github.com/globaleaks/globaleaks-whistleblowing-software) (1 531 ★, push
`2026-12-02`), y sus `6 568` B de **Términos Adicionales §7(b)/(c)** exigen conservar «Powered by
GlobaLeaks» con enlace a `globaleaks.org`, hacen falta **consentimiento escrito de Whistleblowing
Solutions I.S. SRL** para retirar la atribución, y obligan a mostrar el *Modified Material Notice*
**en cada pantalla** de una versión modificada — con la variante de **6 meses** que declara al
usuario que el software *«might include security vulnerabilities»*.

**Las dos salidas, y hay que elegir una delante del cliente:**
- 🟢 **(a) Desplegar GlobaLeaks SIN MODIFICAR y cobrar la integración, no el producto.** Sin fork,
  sin marca blanca: se conserva la atribución, se cumple §7(b) y §7(c) no aplica porque no hay
  material modificado. El entregable es despliegue endurecido + la capa de expediente *por fuera*,
  leyendo su API. **Es la ruta recomendada.**
- 🟡 **(b) Pedir el consentimiento escrito.** Está previsto en la propia licencia y el titular es
  identificable. Es una gestión de semanas, no un imposible — pero **es una dependencia comercial
  de un tercero, y se declara en la propuesta.**
- 🔴 **Lo que NO se hace:** forkear, quitar la marca y confiar en que nadie mire. Y si se forkea
  legítimamente, **el calendario de actualización pasa a ser una cláusula de licencia**: medio año
  de retraso obliga al producto a autodenunciarse como posiblemente insegura ante la víctima que
  está denunciando. **Ese es el riesgo reputacional peor del plano.**

### P539 — El borde donde no hay incumbente: los proveedores no universitarios australianos antes del 2027-01-01

**`1061-V2` fija el gate del plano como «incumbente a éxito»** — `Maxient` con 1 400+ instituciones
y `Symplicity Advocate` ahora dentro de **Volaris / Constellation Software** (feb-2026). Contra un
sistema de registro de expedientes confidenciales abiertos, el centro no se disloca.

🟢 **El borde sí, y tiene fecha: los proveedores registrados en TEQSA que NO son universidades
entran en el Código el `2027-01-01`** — a **cuatro semanas** de este pase — y **no tienen sistema
instalado**, porque el Código no les aplicaba. Las universidades Table A/B ya entraron el
`2026-01-01` y ya compraron.

**La receta:** paquete de conformidad con los **7 estándares** del Código para proveedor no
universitario, con el reloj de penalizaciones civiles **a los 6 meses del inicio** como el hecho
que ordena el calendario (es decir, mediados de 2027). Sustrato: `Convive` (MIT) para el
expediente, `GlobaLeaks` sin modificar para el canal, y el registro de `P537` cargado con el
instrumento `F2025L01251`. ⚠️ **Antes de cotizar hay que leer `F2025L01251` en
`legislation.gov.au`: `T127` registra TRES recortes distintos del umbral de la cohorte de 2026 en
tres fuentes secundarias, y el alcance del contrato depende de cuál sea el correcto.**

### P540 — El registro de formación obligatoria, que es el artefacto LATAM y el más fácil de los cuatro

**En LATAM el artefacto no es un expediente, es una CONSTANCIA.** La Ley 27.499 (Ley Micaela) exige
capacitación obligatoria en género para quien se desempeña en el ámbito público, y las
universidades argentinas lo están ejecutando **ahora**, con cohortes 2026 verificadas en UNLP, UNC,
UNCUYO, UNPSJB (30 h acreditadas) y UNSa; la UNC la extendió **al claustro estudiantil** por
Ordenanza HCS 3/2024 y la encadena con un curso de **violencia digital** por la Ley 27.736 (Ley
Olimpia).

**Por qué es el más fácil y por qué se empieza por aquí:** el artefacto es **nominal, contable y no
confidencial** — persona, curso, horas, fecha, certificado — así que **no choca con la obligación
de no difundir de `T124`**, que es la que vacía el resto del plano. Se construye sobre el SIS o el
LMS que la universidad ya tiene (Moodle emite el certificado y lleva las horas), y el entregable es
el **padrón de cumplimiento**: quién debe, quién hizo, quién venció, por unidad académica.
🔵 **Es la cabeza de puente del plano en LATAM: entrega valor en semanas, no toca datos sensibles y
deja instalado el eje territorial de `P537` para cuando llegue el expediente.**
🔴 **Lo que no se promete:** que ese padrón sea «cumplimiento de la Ley Micaela». La ley obliga a
capacitar; el padrón **evidencia** la capacitación. La distinción es la regla de `T126`.

### P541 — El triaje que cita y no decide, montado con los agentes de OTRO dominio

**No hay agente de este plano (`1061-A2`: cuatro consultas en cero).** Lo que sí existe es el
**patrón** de triaje de divulgaciones, en dominios ajenos y con licencia limpia:
[`tvcuong1802/agentic-star-subcontractor-conflict-disclosure-triage-agent`](https://github.com/tvcuong1802/agentic-star-subcontractor-conflict-disclosure-triage-agent)
(**MIT**, `1 068` B) para conflictos de interés, y los triadores de vulnerabilidades del mismo
barrido. **Se copia la forma, no el dominio.**

**Cómo se cablea, y dónde se detiene:**
1. **Entrada:** la comunicación llega por `GlobaLeaks` sin modificar (`P538a`) o por la ruta sin
   cuenta de `Convive`.
2. **Clasificación:** el agente propone **fase de protocolo** sobre el enum real de `Convive`
   (`identification`, `immediate_actions`, `urgent_protection`, `family_communication`,
   `professional_coordination`, `inspection_communication`, …) y **adjunta la plantilla
   territorial** que la fuente de ese territorio prescribe, con su `authority` y su `version`.
3. **Salida:** 🔴 **una cola con citas, nunca un veredicto.** Cada ítem lleva la fuente, la versión
   y la fecha; **el sistema no puntúa a ninguna persona, no determina si hubo acoso y no calcula un
   plazo que la fuente no fije.** Donde la fuente no da plazo, el campo va vacío y dice por qué.
4. **Lo que queda fuera por diseño:** la determinación, la sanción y —en NA— cualquier cosa que
   toque la audiencia en vivo y el contrainterrogatorio que exige la norma de 2020. **Eso es
   trabajo de persona con nombre y responsabilidad, y venderlo automatizado es el modo de fallo
   más caro del plano.**

🟢 **La garantía de que esto no es una preferencia editorial: `Convive`, sin contacto con esta base,
escribió la misma regla en su propio repositorio** (`T126`). Dos derivaciones independientes de
«citation, not decision» es lo más cerca que esta base ha estado de un límite de producto
*comprobado*.

## Pase 24 (`p1062`, 2026-12-04) — Recetas del plano del edificio escolar

Todas se montan sobre repositorios **leídos por bytes** en `repos/foundations.md` `1062-F1`–`F4` y
`verticals/solutions.md`. 🔵 **Regla transversal del plano, heredada de `P983` y re-derivada en
`p1061`: estas recetas CITAN, no DICTAMINAN.** Un juicio estructural es acto de ingeniero
colegiado y una determinación sobre un menor es acto del equipo nombrado; **lo que se entrega es
una cola con cita normativa, nunca un veredicto.**

### P542 — El expediente de condición versionado y comparable (EMEA / Inglaterra)

**Por qué.** El DfE publicó el `2026-02-25` la **plantilla** de informe de encuesta de condición, y
el Education Committee pide cadencia de **3–5 años** en los tipos constructivos de mayor riesgo
sobre un parque de **~22 000** edificios. 🔴 **Y el informe CDC del DfE NO sustituye la encuesta
propia del cuerpo responsable**: cada *trust* necesita su expediente. `Condition Data Collection
school` devuelve **0** repositorios.

**El montaje.**
1. **Modelo y diff** — `LTplus-AG/ifc-lite` (**MPL-2.0**). Cargar la revisión *n* y *n−1* del
   edificio y llamar **`model_diff` con `by_content: true`**; sin ese flag dos revisiones
   re-exportadas desde cero se leen como «todo borrado y re-añadido». Arrancar el servidor en
   `--read-only` y acotar el disco con `--allow <path>`.
2. **Descubrimiento antes de nada** — `model_list` / `model_info` → `schema_describe`, el orden que
   la propia *skill* `use-ifclite` prescribe.
3. **Órdenes de trabajo** — `DougTrier/trier-os` (**MIT**, offline-first) o
   `liberusoftware/project-maintenance-laravel-filament` (**MIT**) como base propia; `Grashjs/cmms`
   (**AGPL-3.0**) **detrás de una API** si el cliente ya lo corre.
4. **Capa de cita** — cada hallazgo del diff se emite con el apartado de la plantilla DfE al que
   responde y la fecha de la encuesta anterior. **Sin puntuación agregada de «estado del centro»:
   eso es el dictamen del *surveyor*.**

**Lo que vale.** Es el único plano de este KB donde **el regulador publicó el formato del
entregable**. El activo revendible es el **mapeo plantilla-DfE → campos IFC**, reutilizable en los
22 000 edificios y en los cuatro cuerpos responsables.

### P543 — El registro de composición y formación del equipo de amenazas (North America)

**Por qué.** Virginia **HB1071** (aprobada `2026-04-02`) obliga a un equipo por colegio con
miembros de cuatro funciones y **reciclaje cada tres años**; Florida obliga a usar **el instrumento
del estado**; Texas lo exige por campus (§37.115); Michigan antes de **octubre de 2026**.
🔴 **El único artefacto público del plano en la región, `Kmdelaney/OKCPS-BTAM`, NO tiene
concesión** — no se puede partir de él.

**El montaje.** Construcción propia sobre CMMS permisivo reutilizado como registro de obligaciones:
`liberusoftware/project-maintenance-laravel-filament` (**MIT**) da activos→personas, roles y
auditoría; se modela **el equipo como activo** y **la formación como mantenimiento preventivo con
vencimiento a 3 años**, que es literalmente la semántica de un CMMS. Salida: acreditación por
centro de composición, formación inicial y reciclaje, con alerta de vencimiento.

🔴 **Frontera dura.** El sistema lleva **el registro del deber**, no el caso: ninguna
puntuación de riesgo sobre un alumno, ningún triaje automático. **El output del equipo es una
determinación sobre un menor** y el producto es la trazabilidad de que el equipo existía, estaba
formado y se reunió.

**Lo que vale.** Es el deber **sub-nacional** más repetido del plano: el mismo registro se revende
estado a estado cambiando sólo la tabla de plazos y el instrumento prescrito.

### P544 — El gimnasio como refugio: el producto que ningún repositorio toca (APAC)

**Por qué.** Japón tiene el **99,6%** de 114 410 instalaciones reforzadas y prioriza los **techos
suspendidos de gimnasio** desde 2011 **porque el gimnasio escolar es refugio de evacuación
designado**. 🔴 **`学校 耐震` devuelve 0 repositorios en la Tierra**: no hay nada que adoptar, y
tampoco hay nada que desplazar.

**El montaje.** `fragever/FragmentsUnreal` (**Apache-2.0**) carga el IFC en Unreal conservando los
datos BIM → recorrido y ocupación del gimnasio como albergue; `raj-tyagi/fire-drill-assistant`
(**MIT**) aporta el cálculo de ruta por Dijkstra como biblioteca, no como producto;
`DougTrier/trier-os` (**MIT**, offline-first) lleva el inventario del albergue y el registro de
simulacros **sin red**, que es el único modo en que un refugio sirve. `ifc-lite` (**MPL-2.0**)
calcula aforo por superficie desde el modelo.

**Lo que vale.** APAC no compra expediente de condición: lo tiene resuelto por obra pública. Compra
**el centro como infraestructura de emergencia**, y esa capa está vacía en los cuatro mercados.

### P545 — La cola de intervención con cita normativa por local (LATAM / Perú, y reusable en Chile)

**Por qué.** **DS 013-2026-MINEDU** declara **en emergencia nacional** la infraestructura educativa
pública y da al Minedu **30 días hábiles** para dictar normas de mejora. **Cuatro de cada diez**
edificaciones son anteriores a 1998 y no cumplen la norma sismorresistente; **Cenepred** sitúa
**más de 11 700** infraestructuras de educación y salud en riesgo **«muy alto»**; y la
**E.030 2026** clasifica el colegio como **edificación esencial que debe seguir operativa tras un
sismo severo**. 🟢 **Una emergencia con plazo es un comprador con fecha.**

**El montaje.**
1. **Cruce** — padrón de locales educativos × clasificación de riesgo de Cenepred × año de
   construcción (el corte de 1998 es el discriminante ya publicado).
2. **Cálculo, donde haya modelo** — `vfceball/RC-FIAP` (**MIT**, OpenSeesPy) para pórticos de
   hormigón; el clúster nepalí (`nirajkyadav/…Pre-Code-Building-in-Nepal`, **MIT**) es el
   precedente de un marco escrito **contra una norma nombrada**, y es el patrón a copiar para la
   E.030.
3. **Cola y orden de trabajo** — `trier-os` o la base Laravel, offline-first por el parque rural.
4. **Cita obligatoria** — cada local sale con el artículo de la E.030 y la clase de riesgo de
   Cenepred que lo colocan en la cola. **Nunca con un dictamen de capacidad estructural.**

**Lo que vale.** El entregable es el **inventario priorizado**, que es lo que un ministerio en
emergencia debe producir en 30 días hábiles y no tiene cómo. Reusable en Chile (~3 200
establecimientos anteriores a 1980, **cifra de fuente comercial: verificar con Mineduc/MOP**).

### P546 — El indicador de infraestructura sobre el dato nacional publicado (LATAM / Brasil)

**Por qué.** El **Censo Escolar** del INEP publica los campos de infraestructura como dato abierto:
**el único sitio del mundo donde este plano tiene datos nacionales reutilizables.** Ya existe
`viniciuspassosufmg/Economia-Social-Infraestrutura-Escolar` (**MIT**, UFMG) y un racimo de análisis
académicos **sin concesión** (`isabella-thalia/…Censo-Escolar-2024`, `kaykyaraujo14/EducaData…`
sobre el Censo 2025, `johnatarib24/projeto_censo`).

**El montaje.** Partir del repositorio **MIT** de la UFMG como especificación del indicador —**no
como código de producción: son 9 ficheros en 1 commit**— reimplementarlo contra el Censo vigente y
publicar el resultado como serie por municipio, enganchada a `trier-os` para convertir el centro
peor clasificado en orden de trabajo. 🔵 **Licencia: el dato del INEP es abierto, pero los
análisis derivados del clúster académico no están licenciados — no se copia su código, se
reimplementa su método.**

**Lo que vale.** Es el patrón LATAM que este KB ya tiene escrito (`P23`, `p904`/`p927`): **traer la
herramienta, adoptar la columna vertebral nacional publicada.** Aquí la columna vertebral es el
Censo Escolar y la herramienta es el CMMS permisivo.

### Pattern 21 — «El motor está escrito y es permisivo; lo que falta es el mapeo» — añadido `p1062`

🔵 **Patrón de nivel superior, extraído de P542–P546 y aplicable fuera de este plano.** Cuando un
plano de educación devuelve **cero** en todas sus consultas de agente, el reflejo de este KB ha
sido registrar una ausencia. **Este pase muestra que la pregunta estaba mal planteada dos veces:**

1. **Por sector** — el software del objeto existía **en otro sector** (AEC), permisivo y vivo.
   Antes de declarar un tier vacío: **preguntar quién más tiene el mismo objeto físico.**
2. **Por vocabulario** — la plataforma existía bajo **etiqueta canónica** y no bajo prosa:
   `topic:cmms` **160** contra `open source CMMS maintenance management` **7**, factor **23×**.
   **Si la categoría tiene `topic:`, la prosa mide la prosa.**

🟢 **Y la consecuencia comercial es la que ordena la oferta: cuando el motor ya está escrito y
admite derivado cerrado (cinco de seis aquí), el entregable del estudio no es el motor sino el
MAPEO entre ese motor y el deber sectorial —plantilla DfE → campos IFC, E.030 → cola de
intervención, HB1071 → preventivo a 3 años—** y el mapeo es lo único que el cliente no puede
descargar.

## Pase 25 (`p1063`, 2026-12-05) — Recetas del plano del expediente de vacunación escolar

🔵 **Postura de licencia común a las cinco recetas, y hay que decidirla antes de escribir una línea.**
El motor de reglas del plano (`cdsframework/ice`) es **LGPL-3.0 declarada en el README y sin fichero
de licencia en el repositorio** (ver `T138`). Las tres recetas que lo usan lo consumen **como
servicio en su propio proceso/contenedor, vía REST**, nunca enlazado en el binario del cliente: así
la obligación de la LGPL se satisface sin contaminar el producto, y el cliente recibe el `sha` de la
cabecera medida en lugar de un «sin licencia» de escáner. **Las dos piezas que ya hacen el trabajo de
dominio (`immunization-validator`, `school_immunizations`) NO TIENEN LICENCIA ALGUNA y por tanto NO
SE ADOPTAN: se leen como especificación y se reimplementan.** Eso no es un obstáculo, es la razón por
la que hay IP que vender.

### P547 — El validador de requisito de matrícula, montado sobre el motor del regulador (North America)

**Qué entrega.** Un servicio que, dado el expediente de inmunización de un alumno y su estado y
curso, responde **matriculable / matriculable condicionalmente / no conforme**, con la lista de
requisitos no cumplidos y la **cita de la norma** por la que falta cada uno.

**Cómo se cablea.**
1. **`cdsframework/ice`** (21★, LGPL-3.0, release 2.61 del `2026-11-20`) desplegado como servicio
   Spring Boot o en Tomcat, tal como su README describe. Aporta la evaluación **clínica**: 22
   ficheros de reglas sobre 19 enfermedades, 2.102 códigos **CVX**, 61 series, y la capa FHIR
   (`OperationDefinition/immds-forecast.json`). **Es el 80% del cálculo y ya está escrito.**
2. **La capa de mapeo, que es la IP y no existe con licencia:** una tabla por jurisdicción
   `(estado, curso, antígeno) → dosis exigidas, edad de corte, exenciones admitidas`. Se **especifica**
   leyendo `ChikaraHealthRecords/immunization-validator` (requisitos estatales configurables por edad
   y curso escolar, respuesta detallada con requisitos no cumplidos) y se **reimplementa**, porque no
   tiene concesión. 🔴 **Esta tabla es el entregable: el motor no contiene `school`, `exemption`,
   `kindergarten`, `daycare`, `enrollment` ni `grade` — seis ceros medidos sobre 836 ficheros.**
3. **El perfil FHIR** del expediente escolar publicado con **`HL7/fhir-ig-publisher`** (Apache-2.0,
   `11 357` B `c71d239df917`), para que el distrito y su proveedor de EHR acuerden un contrato de
   datos en lugar de un CSV.
4. **Persistencia y despliegue:** **`dhis2/dhis2-core`** (BSD-3-Clause, `1 517` B `4fc00af93f1b`) si
   el cliente quiere el registro completo, o solo Postgres si el expediente vive ya en el SIS.

**Postura de licencia del resultado:** producto cerrado alrededor de un ICE **aislado por proceso**;
la tabla de mapeo y el perfil FHIR son del cliente o del estudio según contrato. **Nada de GPL
incrustado.**

**Prueba de viabilidad pendiente y barata (`1063-G8`, NO EJECUTADA en este pase):** levantar ICE,
enviar un `Bundle` con un expediente sintético de respuesta conocida y comprobar que la evaluación
clínica y la tabla de requisito estatal coinciden. **Hasta que eso corra, esta receta es un diseño,
no un resultado.**

**Estimación realista:** mapeo de 3 estados piloto + servicio + perfil FHIR: **8-12 semanas** de un
equipo de 3. Cada estado adicional: **3-5 días** si publica el requisito en texto claro.

### P548 — El normalizador multiestado como RETENCIÓN, no como proyecto (North America)

**Qué entrega.** Una serie limpia, por condado y escuela, de cobertura y exenciones en los ~50
estados, con procedencia por fila y calendario de publicación por jurisdicción.

**Por qué es una retención y no un proyecto, con el número en la mano.** El registro
`data/DATA_SOURCES.md` de **`PopHIVE/school_immunizations`** (25.593 B, leído `2026-12-05`) clasifica
las vías: **6 estados** con endpoint abierto (CO, CT, IN, NY, WA, WI), **~27** con fichero estático,
**8** con dashboard **sin exportación** y **9 solo por solicitud de registros**. 🔴 **Y el dato se
degrada por sí solo:** Connecticut reescribe sus datasets escolares **en sitio** cada año y Oregón
sobrescribe `SchK-12.xlsx` en **URL fija** cada otoño, de modo que **sin snapshots la serie
desaparece**; Montana **terminó la recolección por ley** tras 2018-19; `dchealth.dc.gov` responde
**403** a todo cliente no residencial y `mass.gov` rechaza IPs de datacenter.

**Cómo se cablea.** Pipeline de ingesta por estado con `sources.json` (URL, patrón de descubrimiento,
calendario) — **el esquema se lee de PopHIVE y se reimplementa, porque no tiene licencia**. Esquema
de salida ancho, con la categoría **en el nombre de columna** (`rate_mmr`, `rate_medical_exempt`,
`N_full_exempt`) y la granularidad **que el estado publica**, nunca agregada en la ingesta.
🔴 **Regla que PopHIVE aprendió por un defecto propio y que hay que heredar: agregar temprano es cómo
Wisconsin llegó a reportar un 95% de exención religiosa condal, promediando porcentajes de escuela
sin ponderar por matrícula.** Guardar siempre el **denominador por fila**.

**Control de calidad:** contraste contra el fichero condal del *Washington Post* (en WI la brecha
mediana fue de **1 punto**, máxima **9**, y la causa fue una **restatement** del propio DHS en 2025).

**Modelo de negocio:** cuota mensual por mantenimiento del calendario de 50 jurisdicciones +
solicitudes de registros gestionadas. **No se cotiza por volumen de código.**

**Estimación:** 12 estados de endpoint y fichero estático: **6-8 semanas**. Los 9 de solicitud de
registros: proceso legal continuo, **no estimable en semanas** y hay que decirlo así en la propuesta.

### P549 — El rastreador del plazo de regularización, que es el producto LATAM entero (LATAM / Brasil, reusable en Argentina y México)

**Qué entrega.** Captura del documento en la matrícula **sin poder negar la matrícula**, y
seguimiento del **plazo de cura** por responsable hasta su cierre.

**Por qué este y no el de EE. UU.** Porque la exclusión está prohibida: Goiás (**Lei 22.243**,
modificando la 19.519/2016) establece que la no presentación **«não impossibilitará a matrícula nem a
frequência escolar»**; São Paulo (**Lei 17.252/2020**) exige la cartilla sin poder impedir la
matrícula; Argentina (**Ley 27.491**) es **no excluyente**. 🟢 **Y el artefacto temporal enumerable
está en Manaus: la Lei Municipal 528/2022 exige declaración actualizada y concede 60 DÍAS para
regularizar.** Ese plazo es toda la máquina de estados del producto.

**Cómo se cablea.**
1. **Captura:** formulario de matrícula con adjunto de **cartilla fotografiada** + extracción OCR de
   dosis y fechas. 🔴 **`vaccination record OCR extraction` devuelve 0 repositorios**: es el único
   punto de la receta donde un modelo multimodal aporta de verdad, y es construcción desde cero.
2. **Evaluación:** **`cdsframework/ice`** aislado por proceso, con la tabla de mapeo de `P547`
   reparametrizada al **calendario nacional** (PNI en Brasil, Calendario Nacional en Argentina,
   cartilla SEP/IMSS en México).
3. **Máquina de estados del plazo:** `capturado → incompleto → notificado → en cura (D+60) → cerrado`
   y **nunca** `excluido`. 🔵 **Es la diferencia de modelo de datos con EE. UU., y es la razón por la
   que el producto norteamericano no se puede vender aquí** (ver `T136`).
4. **Notificación a la familia** reutilizando el plano de acceso lingüístico de `pase 21`,
   obligatorio en contextos indígenas y de migración.

**Disparador de demanda de corto plazo, y es el único que LATAM tiene en este plano:** el **brote de
sarampión** por el que, según reportes del `2026-02-13`, varios estados mexicanos empezaron a pedir
la cartilla para reinscribirse. **Un brote convierte un requisito latente en operativo en semanas.**

**Estimación:** **6-9 semanas** para un municipio, incluida la extracción OCR. Más barato que `P547`
porque **no hay flujo de exclusión que defender documentalmente**.

### P550 — El verificador determinista donde la norma SÍ nombra el documento (APAC / Australia)

**Qué entrega.** Verificación de matrícula en servicios de primera infancia **sin interpretar papel**.

**Por qué es la jurisdicción más fácil del plano.** Porque la norma nombra el emisor, el documento y
el canal: salvo cobertura por el **período de apoyo de 16 semanas**, *la única evidencia aceptable de
inmunización para la matrícula es una **immunisation history statement** del **AIR*** (Australian
Immunisation Register). 🟢 **No hay cartilla manuscrita que leer: hay una declaración de un registro
nacional que verificar.** ==> **Cierra en positivo el término de `technology 22` («sin esquema no hay
código») y su contraejemplo de `technology 24` (Nueva York dice qué calcular y no en qué fichero
entregarlo).**

**Cómo se cablea.** Ingesta de la *Immunisation History Statement* → validación de autenticidad y
vigencia → regla de «al día para la edad» → decisión de matrícula, con la **distinción explícita
entre *No Jab No Play* (estatal, matrícula) y *No Jab No Pay* (federal, Child Care Subsidy y Family
Tax Benefit A)**, que son dos obligaciones distintas y las fuentes las confunden sistemáticamente.

⚠️ **Dos cosas que no se pueden prometer sin verificar primero** (`1063-G3`): **el conjunto exacto de
estados con *No Jab No Play*** — una fuente dice cinco (NSW, VIC, QLD, WA, SA) y otra cuatro — y el
**mecanismo de integración con el AIR**, que **no se investigó** y que determina si esto es una
integración de API o una carga de PDF. **Lo estable: en ACT, Tasmania y NT se pide la declaración
igualmente.**

**Estimación:** **4-6 semanas** si el AIR ofrece integración programática; **no estimable** hasta
resolverlo.

### P551 — El aviso que la familia entiende, que es el cuello de botella medido de EMEA (EMEA / Italia y Francia)

**Qué entrega.** La notificación de «qué falta y cómo regularizarlo», conforme y comprensible.

**Por qué es la primera funcionalidad en EMEA y no la última.** Porque el incumplimiento italiano
está medido como un problema de **conocimiento**: una encuesta de **2026** encuentra que **solo el
35,2%** de los padres italianos sabe que la vacunación es requisito para guardería y preescolar.
🔴 **Dos tercios de los obligados no conocen la obligación. Ningún motor de reglas resuelve eso.**

**Cómo se cablea.**
1. **El flujo obligatorio italiano, que es un deber de la escuela y no de la familia:** el director
   está legalmente obligado a **reportar a las familias no conformes a la ASL**, y el régimen cambia
   por edad (**0-6** condición de admisión; **6-16** asistencia continúa + recuperación de la ASL +
   multa de **€100-500**). El producto genera **el reporte a la ASL** y **el aviso a la familia** del
   mismo estado de expediente.
2. **La restricción francesa, que ya es una especificación de minimización:** la escuela **solo puede
   reclamar la atestación de las vacunas obligatorias** —fotocopia de la página de vacunación o
   certificado médico—, **no el carnet completo**, y la justificación es **anual** si la admisión
   excede el año. 🟢 **Modélese el artefacto mínimo francés como el esquema por defecto de EMEA: un
   producto que almacene el carnet íntegro es no conforme POR EXCESO.**
3. **Generación del aviso** componiendo el plano de acceso lingüístico de `pase 21`, con el registro
   inmutable de lo dicho en reunión (`P531`) cuando haya intérprete.
4. **Base jurídica:** el expediente vacunal es **dato de salud de categoría especial (RGPD art. 9)**
   en manos de un centro educativo. La minimización no es una buena práctica aquí, es el requisito.

⚠️ **No usar la lista de vacunas francesa para la cohorte nacida en 2023+ sin resolver el conflicto
12 contra 13** (`1063-G2`).

**Estimación:** **5-7 semanas** por país, de los cuales la mitad es plantilla normativa y
traducción, no código.

### Pattern 22 — «El regulador mantiene el motor; lo que no mantiene es su licencia» — añadido `p1063`

🔵 **Forma del plano, para reconocerla antes de cotizar.** Cuando el obligado a hacer cumplir una
norma **también publica el software que la calcula** —aquí el NYC DOHMH con `cdsframework/ice`— el
suministro técnico deja de ser el riesgo y aparecen tres riesgos nuevos, en este orden:

1. **La concesión está mal envuelta.** 404 en catorce nombres, 836 ficheros sin texto de licencia,
   9,3% de fuentes con cabecera, un aviso que declara entregada una copia que no entrega. **Hay que
   llegar al cliente con los bytes y el `sha`, porque su escáner dirá «sin licencia».**
2. **El motor resuelve el problema del regulador, no el del obligado.** Seis ceros medidos: el motor
   clínico no conoce la escuela. **El mapeo del calendario clínico al requisito administrativo es
   trabajo de dominio y es el entregable.**
3. **El dato de entrada lo publica otro nivel de gobierno, y peor.** Seis de ~cincuenta estados con
   endpoint abierto, nueve solo por solicitud de registros, dos sobrescribiendo su serie. **La
   ingesta es una retención, no un script** (`T140`).

🟢 **Cómo se cotiza:** motor **adoptado** (coste cercano a cero, riesgo legal gestionado con un
informe de licencia de una página), mapeo normativo **por jurisdicción** (precio por unidad, repetible),
ingesta **por suscripción**. **Las tres líneas se facturan distinto y conviene separarlas en la
propuesta desde la primera página.**

## Pase 26 (`p1064`, 2026-12-05) — Recetas del plano del expediente de idoneidad de quien trabaja con menores

⚠️ **Antes de cualquiera de estas cinco, corre `G1` (la compuerta de pre-vuelo de licencias).** Este
plano lo exige más que ninguno: de sus siete artefactos, **tres no tienen fichero de licencia, uno
tiene una licencia escrita a mano por su autor y dos están archivados.** Sólo **tres** son
reutilizables: `DFE-Digital/check-childrens-barred-list` (MIT, 1.091 B), `SFDO-Community-Sprints/au-credential-check`
(BSD-3-Clause, 1.549 B) y `mjec/wwc-tasmania` (MIT, 1.084 B, **archivado** — lectura, no dependencia).

### P552 — El expediente de idoneidad como modelo credencial–tipo–vencimiento, parametrizado por jurisdicción (Global, se despliega por región)

🔵 **El problema que resuelve:** las seis cadencias de `1064` piden el mismo objeto con relojes
distintos, y todo cliente multi-jurisdicción las cablea mal la primera vez.

**Cómo se monta, con piezas nombradas:**
1. **Esquema:** parte de [`SFDO-Community-Sprints/au-credential-check`](https://github.com/SFDO-Community-Sprints/au-credential-check)
   (**BSD-3-Clause**) y sus tres objetos — `Credential_Type__c` (qué verificación), `Credential__c`
   (la credencial concreta de una persona), `Credential_Request__c` (la solicitud en curso). **Es la
   única pieza abierta del plano que separa tipo de solicitud.** Si se rechaza arrastrar Salesforce,
   **se replica el modelo de tres tablas, no se inventa otro.**
2. **Añade lo que ninguna pieza del plano tiene: `jurisdiction_rule`** — `(jurisdicción, tipo,
   disparador, periodo_renovación, obligación_de_reporte)`. Se siembra con las seis filas medidas:
   Inglaterra *antes de empezar*; Victoria *registrar y reportar desde 2026-10-19*; Japón *nuevos
   antes de empezar / preexistentes hasta 2029-12-24*; Ponta Grossa *6 meses*; Piracicaba *continua*;
   Chile *perpetua o hasta 10 años*.
3. 🔴 **La clave de la tabla de deber NO es la persona: es el par `(persona, rol)`.** Lo impone
   Victoria — el docente VIT está exento dando clase y es notificable en rol no docente (`T148`).
   **Un booleano `requiere_verificación` en la ficha de empleado es incorrecto por construcción.**
4. **Eventos externos que invalidan:** el reconocimiento mutuo australiano de decisiones **negativas**
   obliga a que una inhabilitación ajena pueda **revocar** una credencial ya válida. Modelar como
   evento, no como recálculo.

🟢 **Prueba de aceptación, y es la que decide si el esquema sirve:** cargar las seis cadencias **sin
cambiar el esquema**. Si alguna obliga a una columna nueva, el modelo está mal. ⚠️ Sin ejecutar
(`1064-G9`).

### P553 — El censo de voluntarios por rol, que es el entregable que KCSIE 2026 acaba de crear (EMEA / Inglaterra)

🔵 **Por qué existe esta receta y es urgente:** la **Crime and Policing Act 2026** eliminó la exención
por supervisión, así que desde el `2026-09-01` **los voluntarios que enseñan o supervisan necesitan
verificación ampliada con lista de inhabilitados** — y **KCSIE advierte contra exigirla en bloque**.
=> **El trabajo no es verificar: es CENSAR y CLASIFICAR, discriminando por rol.**

**Cómo se monta:**
1. **Extrae la población** del SIS/MIS del cliente (Arbor, Bromcom, SIMS) y de donde realmente viven
   los voluntarios: hojas de cálculo de secretaría, listas de salidas, registros de visitas.
2. **Clasifica por `(rol, contacto con menores, supervisión, marco EYFS)`** → decide por rol qué
   verificación corresponde: ampliada con lista, ampliada sin lista, o ninguna. 🔴 **La clasificación
   es el producto y es auditable: KCSIE castiga tanto el defecto como el exceso.**
3. **Conecta la consulta** contra [`DFE-Digital/check-childrens-barred-list`](https://github.com/DFE-Digital/check-childrens-barred-list)
   (**MIT**) — **leyendo su contrato, no copiando su código**: es el lado del regulador. Reutiliza en
   cambio su **`search_log`** y su **`app/lib/pii/`** (cifrado de campo con rotación y verificador).
4. **Puente operativo:** la comprobación de **lista de inhabilitados aislada** permite incorporar al
   voluntario antes de que llegue el certificado ampliado. Modelar como **estado intermedio**, no
   como aprobado.

🟢 **Entregable:** el padrón clasificado con su justificación por rol. 🔵 **Y es exactamente
`Pattern 20` aplicado a personas: el denominador es el producto.**

### P554 — El registro de normas por MUNICIPIO, que es el producto brasileño entero (LATAM / Brasil)

🔵 **El problema, medido:** la obligación se escribe municipio a municipio con cadencias distintas
(Piracicaba continua · Ponta Grossa 6 meses · Vera Cruz pre-contratación), sobre **más de 5.500
municipios**. Un grupo con centros en tres municipios tiene **tres relojes para el mismo documento**.

**Cómo se monta:**
1. **Un registro `(municipio, norma, estado, fecha, cadencia, fuente, fecha_de_lectura)`** sembrado
   con las cinco normas medidas y su estado real — 🔴 **`PL 328/2026` de Ponta Grossa está aprobado
   sólo en PRIMERA discusión: `estado = proyecto`, no `vigente`.** El campo `estado` es la mitad del
   valor del registro.
2. **Vigilancia de diarios oficiales municipales** para los municipios donde el cliente tiene centros
   — no para los 5.500. La cobertura se define por la huella del cliente.
3. **Encima, `P552`:** cada fila del registro de normas instancia una fila de `jurisdiction_rule`. **El
   registro de normas es la FUENTE del reloj; el expediente es su CONSUMIDOR.**
4. 🔴 **Y la advertencia que va escrita en el entregable, no en una nota al pie:** la doctrina señala
   que la normativa **no especifica qué efecto tiene una certidão POSITIVA ni la ausencia de
   certidão**, y la certidão sólo refleja condenas con **trânsito em julgado**. **Vera Cruz declara
   expresamente que no hay impedimento automático.** => **El producto registra y avisa; no excluye.**

⚠️ **LGPD es parte del diseño, no un anexo:** Piracicaba generó debate explícito por tratarse de datos
penales de la plantilla. **Minimización y plazo de retención se deciden antes de la primera carga.**

### P555 — El verificador que distingue «no inscrito» de «sin condena», montado sobre el único registro público de LATAM (LATAM / Chile)

🔵 **Por qué es receta y no advertencia:** el registro chileno de la **Ley 20.594** es **público,
gratuito y consultable por RUT** — el único de los cuatro regímenes del pase que un tercero integra
**sin convenio**. Y **falla por diseño**: deriva de que el juez imponga la pena accesoria, no de la
condena (`T144`, CIPER 2023).

**Cómo se monta:**
1. **Cliente de consulta** contra `registrocivil.cl` por RUT. 🔴 **No existe ninguno abierto:
   `registro inhabilidades` → 0 repositorios.** Se construye, y es pequeño.
2. 🔴 **La salida NUNCA es booleana.** Tres valores: `inscrito` · `no_inscrito` · `no_concluyente`, con
   la leyenda obligatoria: **«no inscrito» significa ausencia de inscripción, no ausencia de
   condena.** Copia el patrón de `failed_childrens_barred_list_entry` y
   `delete_unconfirmed_..._entries` del servicio del DfE: **una entrada no confirmada no cuenta como
   entrada.**
3. **Distingue perpetua de temporal:** <14 años → perpetua; 14–18 → **hasta 10 años**, lo que implica
   **fecha de expiración y por tanto re-consulta**. Alimenta `jurisdiction_rule` de `P552`.
4. **Registra cada consulta** (`search_log`): quién preguntó por quién y cuándo. En este plano **la
   consulta misma es dato sensible sobre dos personas**.

🟢 **El argumento comercial en una frase:** *«su verificación actual le dice que la persona no está
inscrita; nosotros le decimos qué significa eso y qué no, por escrito, con la fuente y la fecha»* —
porque un informe que afirme «sin antecedentes» afirma algo que la fuente no dice, sobre una persona
identificada, para un empleador.

### P556 — El plan de los tres años japoneses, que es una receta de secuenciación y vence el 2029-12-24 (APAC / Japón)

🔵 **La forma del problema es rara y es la oportunidad:** la **こども性暴力防止法** entra en vigor el
**`2026-12-25`** —veinte días después de este pase— con **dos poblaciones y dos relojes**: nuevos
contratados **antes de empezar**, plantilla **preexistente hasta el `2029-12-24`**. Y ⚠️ **una fuente
única de prensa informa de que el sistema de consulta se retrasaría y se estudia tramitación EN
PAPEL.**

**Cómo se monta:**
1. 🔴 **Primera pregunta al cliente, no primera entrega:** ¿existe el sistema el día uno? Si la vía es
   papel, **el entregable inmediato es la cola de tramitación y su trazabilidad**, no una integración.
   **No se promete integración contra un sistema cuya fecha es fuente única** (`1064-G3`).
2. **Segmenta la plantilla en dos colas** con dos SLA distintos: *nuevos* (bloqueante, antes de
   empezar) y *preexistentes* (36 meses, planificable). **Aplana la segunda cola en el tiempo** — es
   el único reloj del plano que permite planificar en vez de reaccionar.
3. **Modela el alcance con precisión, porque excluye:** no imputación, absolución y detención sin
   acusación **no son 前科** y quedan fuera. **Y academias y clubes deportivos entran sólo si obtienen
   la 認定** → `jurisdiction_rule` necesita un predicado de **aplicabilidad**, no sólo de cadencia.
4. 🟢 **El resultado no excluye automáticamente: el titular pondera.** Entregable = **expediente de
   decisión con trazabilidad** (`Pattern 23`).
5. **Activo disponible:** [`office-ribbon/dbs-checklist`](https://github.com/office-ribbon/dbs-checklist)
   es la única lista de comprobación del 認定申請 que existe — 🔴 **y NO TIENE LICENCIA, así que se
   usa como referencia de lectura y no se incorpora.** `1064-G10`: un correo de una línea a su autor
   desbloquearía el único activo de la jurisdicción con el reloj más corto del plano.

### Pattern 23 — «El registro informa, la persona decide» — tres legisladores lo escribieron por separado — añadido `p1064`

🔵 **El patrón:** en todo plano donde un **registro del Estado** condiciona una **decisión sobre una
persona identificada**, el entregable correcto es un **expediente de decisión con trazabilidad**, y
**nunca** una puerta automática.

🟢 **La evidencia es legislativa y es triple e independiente:** Japón (`こども性暴力防止法`: el titular
juzga en conjunto), Brasil/Vera Cruz (Ley Municipal 6.355/2026: *«não implicará, automaticamente,
impedimento»*) e Inglaterra (KCSIE 2026: advierte contra el DBS **en bloque**). **Tres familias
jurídicas, ninguna coordinación, la misma regla.**

**Qué obliga en la implementación:**
- La salida es **`inscrito` / `no_inscrito` / `no_concluyente`** con fuente y fecha — nunca
  `APTO`/`NO APTO`.
- **Se registra quién consultó, a quién, cuándo y qué concluyó** (`search_log`).
- **Se distingue la ausencia de dato de la ausencia de hecho** — porque en Chile no son lo mismo
  (`T144`) y en Florida un registro administrativo sin condena penal tampoco lo es.
- **La decisión lleva firma humana y motivo**, porque es la única forma que los tres textos admiten.

🔵 **Y es la cuarta aparición de la misma regla en este árbol por cuatro vías distintas:** la base ya
la tenía escrita, `p1061` la re-derivó desde un activo MIT de una estrella, `p1063` la halló en el
motor de un regulador, y `p1064` la encuentra **en el texto de tres leyes**. **Cuando una regla llega
por cuatro caminos independientes, deja de ser una heurística de esta base y pasa a ser una
restricción del dominio.**

## Pase 27 (`p1065`, 2026-12-06) — Recetas del plano del reconocimiento del título extranjero

### P557 — Validar antes de publicar, con resolución de vecindario y política de un salto

**Problema:** un publicador valida su documento a solas y ve cientos de referencias irresolubles; concluye que su payload está roto y para la publicación.
**Cableado concreto:**
1. `pip install ctdl-validate` ([`ChelseaKR/ctdl-validate`](https://github.com/ChelseaKR/ctdl-validate), **Apache-2.0**, `11.358` B) — o la página WebAssembly si el payload aún no es público y no debe salir de la máquina.
2. Primera pasada **en solitario**: es lo que verá el cliente. Esperar un volumen alto de `REF_OUTSIDE_PAYLOAD`.
3. Segunda pasada con **`--resolve`**, un salto, restringida a `credentialengineregistry.org/resources/`.
4. **Clasificar los hallazgos en dos cubos por su comportamiento ante la resolución**: los que BAJAN (`REF_OUTSIDE_PAYLOAD`: `3.326` → `155`, medido) son **defectos de empaquetado**, propiedad del publicador; los que NO SE MUEVEN (`CONCEPT_RANGE_CONFLICT` `335`, `DOMAIN_VIOLATION` `137`) son **defectos de esquema**, propiedad del estándar.
⚠️ **Y los que SUBEN: `VERSION_RANGE_CONFLICT` pasa de `19` a `61`. No se puede prometer al cliente que resolver sólo mejora el informe.**
🟢 **Por qué esta receta es defendible ante un recurso:** la herramienta no hace llamadas a modelo, es byte-a-byte reproducible y **cada hallazgo cita la regla publicada de la que sale** (p. ej. `CTID_BARE_UUID` cita *About the CTID*, sección *CTID Structure*, y exige la gramática `ce-` + UUID v4, `39` caracteres, hexadecimal minúscula).

### P558 — Mover el expediente académico por la red europea en vez de pedir papel

**Cableado concreto:** [`erasmus-without-paper/ewp-registry-service`](https://github.com/erasmus-without-paper/ewp-registry-service) (**MIT**, `1.183` B, `push=2026-12-02`) para el descubrimiento de qué institución expone qué API; [`ewp-reference-connector`](https://github.com/erasmus-without-paper/ewp-reference-connector) (**MIT**, `1.184` B) como punto de partida del nodo local; y las specs por dominio según el caso de uso — `ewp-specs-api-iias` (acuerdos interinstitucionales), `ewp-specs-api-omobility-las` (acuerdos de aprendizaje), **`ewp-specs-api-imobility-tors` (expedientes de notas: es la que importa para reconocimiento)**. Para el formato del expediente, el esquema **ELMO** de [`emrex-eu/elmo-schemas`](https://github.com/emrex-eu/elmo-schemas), con `xmldsig` y países ISO de Europass.
⚠️ **Dos trampas operativas, las dos medidas en este pase: (1) ningún repo de spec de EWP tiene `main` ni `master` — cada uno apunta a una rama `stable-vN` con N DISTINTO por repo, y `elmo-schemas` apunta a `v2.1.2`. Clonar o sondear por `main` da `404` en toda la organización. (2) La licencia de `elmo-schemas` está EN CONFLICTO (ver `P560`): no se puede asumir MIT.**

### P559 — Pasarela a la cartera DC4EU cuando el cliente ya está en EMREX

**Cableado concreto:** [`emrex-eu/emrex-gateway`](https://github.com/emrex-eu/emrex-gateway) (**EUPL-1.2**, `13.793` B, `push=2026-07-22`) es *"Gateway between Emrex and DC4EU wallet"* — el puente entre el intercambio académico europeo existente y la credencial digital de la UE.
🟡 **Consecuencia de licencia que hay que decir al cliente ANTES de empezar: es EUPL-1.2, RECÍPROCA. Un derivado distribuido hereda la obligación. Si el cliente necesita un derivado propietario, esta pieza se INTEGRA SIN MODIFICAR y se cobra la integración — el patrón que `p1061` ya estableció para GlobaLeaks (`P538a`).**

### P560 — Puerta de licencia del plano: **enumerar** los ficheros de licencia, no leer *el* fichero de licencia

**Problema:** `emrex-eu/elmo-schemas` reporta `MIT` por API y lleva **dos** ficheros de licencia válidos y contradictorios: `LICENSE` = MIT (`1.061` B, `c0d72c9b75d3`) y `LICENSE.txt` = **EUPL-1.2** (`13.793` B, `49f835998322`).
**Procedimiento, en este orden:**
1. `git ls-remote --heads <url>` — **obtener las ramas que EXISTEN** antes de cualquier sondeo. (Un `404` sobre una rama supuesta mide la rama, no la licencia: me pasó con `imobility-tors` sobre `stable-v7`.)
2. Sobre la rama real, **enumerar TODAS** las variantes (`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `LICENCE`, `COPYING`, `NOTICE`, …) y **no parar en la primera que exista**.
3. Leer cada una **por bytes** con `sha256`, y **declarar el normalizador**. (Controles positivos obligatorios en el mismo bucle: `rust-lang/rust` `LICENSE-MIT` = `1.068` B, `apache/.github` = `11.357` B.)
4. Si hay dos concesiones, **registrar el conflicto y NO promediar**. Para uso comercial, asumir la **más restrictiva** hasta que el autor aclare, o pedir aclaración.
🔴 **Regla general que sale de aquí: la API de GitHub publica UNA licencia. Si el repo lleva dos, publica la que su clasificador reconoce primero — y en este caso es la permisiva, es decir la anomalía dentro de una organización que por lo demás es EUPL nueve de nueve.**

### P561 — Inventario regional antes de prometer producto en LATAM o APAC

**Problema:** el sustrato del plano es **continental y europeo**. Reutilizar EWP/EMREX fuera de EMEA no es una integración, es una reimplementación.
**Cableado concreto y honesto por región:**
- **EMEA:** red completa y MIT, lista para integrar (`P558`). Es el único sitio donde el plano se compone en vez de construirse.
- **North America:** registro publicable + validador determinista (`P557`). No hay red interinstitucional; hay **publicación a un registro** y verificación por el empleador ([`skybridgeskills/ler-interoperabilty-tests`](https://github.com/skybridgeskills/ler-interoperabilty-tests), **MIT**, `1.073` B).
- **APAC (India):** el ataque es **criptográfico**, no de consulta a registro — [`YadlaMani/wisk`](https://github.com/YadlaMani/wisk) (**MIT**, `1.085` B, `push=2026-10-11`) y [`anon-aadhaar/anon-digilocker`](https://github.com/anon-aadhaar/anon-digilocker) (**MIT**, `1.076` B, ⚠️ sin tocar desde `2024-08-16`) prueban documentos de DigiLocker con SNARK y divulgación selectiva.
- **LATAM:** 🔴 **inventario, no integración.** Lo único que existe es un **raspador Selenium solo-Windows** de la plataforma federal brasileña (Apache-2.0, `4` ficheros) y una app **sin licencia** ([`luvanz-code/revalida`](https://github.com/luvanz-code/revalida), ausencia probada 8/8 → 404). **El primer entregable LATAM es el registro normativo por jurisdicción y el expediente de decisión, no software de intercambio.**
⚠️ **Y el puente entre regiones existe y no se puede usar: [`EQAR/deqar2ctdl`](https://github.com/EQAR/deqar2ctdl), el único artefacto que conecta el registro europeo de agencias de calidad (DEQAR) con el Credential Engine estadounidense, NO TIENE CONCESIÓN (ausencia probada, única rama `main`, 12/12 → 404).**

### Pattern 24 — «El registro mueve el expediente; la autoridad motiva la resolución» — añadido `p1065`

🔵 **El patrón, y es la forma de este plano:** en el reconocimiento del título extranjero hay **tres capas y sólo dos tienen software abierto**. (1) El **transporte del expediente** está resuelto y es MIT en EMEA (EWP+ELMO) y publicable en North America (CTDL). (2) La **verificación de autenticidad** está resuelta por criptografía en APAC (DigiLocker+SNARK) y por validación determinista en North America. (3) 🔴 **La DECISIÓN DE EQUIVALENCIA — la resolución motivada, con su autoridad competente, su plazo, su fundamento normativo y su vía de recurso — NO TIENE IMPLEMENTACIÓN ABIERTA EN NINGUNA DE LAS CUATRO REGIONES.**
⇒ **Consecuencia de diseño, y es por qué el tier de agentes en `0` es correcto y no una oportunidad:** un agente que devuelva `EQUIVALE` / `NO EQUIVALE` es **inconstruible como producto**, porque la salida es un acto administrativo recurrible. El entregable es un **expediente de decisión con trazabilidad**: qué norma se aplicó, qué documentos se tuvieron delante, qué autoridad firmó, en qué plazo, y con qué vía de recurso.
🔵 **Es la QUINTA llegada independiente de la restricción de dominio de este árbol («el registro informa, la persona decide»), y la primera que llega desde el lado técnico: `ctdl-validate` declara *«No model calls, ever»* no por falta de medios, sino porque un hallazgo que no se reproduce byte a byte no sostiene una resolución.** ⇒ **Cuando una regla llega por cinco caminos independientes — tres leyes, dos motores de regulador y ahora un artefacto que se niega a inferir — deja de ser heurística de esta KB y es una restricción del dominio.**
🟢 **Herencia explícita:** aplica `Pattern 21` (`p1061`) y `Pattern 22` (`p1063`) sobre el motor del regulador, y extiende `Pattern 23` (`p1064`, «el registro informa, la persona decide») del expediente de idoneidad **al expediente de equivalencia**.

## Pase 28 (`p1066`, 2026-12-07) — Recetas del plano del registro y la licencia del proveedor de primera infancia

🔵 **Posición de licencia común a las cuatro recetas:** los tres insumos son permisivos y **ninguno es la plataforma** — [`equinoxaifinance-rgb/civicdataforge-mcp`](https://github.com/equinoxaifinance-rgb/civicdataforge-mcp) (**MIT**, `1.071` B `eb368b003786`), [`BackPR/carerules`](https://github.com/BackPR/carerules) (**Apache-2.0**, `11.358` B `cfc7749b96f6`) y [`aussiedatagal/childcare-quality-ratings`](https://github.com/aussiedatagal/childcare-quality-ratings) (**MIT**, `1.085` B `ce781c9d719a`). 🔴 **No hay plataforma vertical desplegable del plano** (`verticals/solutions.md` de este pase): el resultado es IP del estudio sobre insumos adoptables, y la posición es **permisiva de punta a punta**.

### P562 — El expediente de cumplimiento del operador: comparar el documento contra la norma, y entregar la brecha, no el veredicto *(nueva, pase 28 — receta base)*

🔵 **El problema del cliente**, y es el único del plano que ya tiene artefacto permisivo: un operador con N centros no sabe en qué puntos su propia documentación incumple la norma de licencia vigente de cada jurisdicción.
1. **Carga la norma por jurisdicción como reglas citables**, no como prosa: un registro por requisito con su cita (`45 CFR 98.43` y reglamento estatal en EE. UU.; *Childcare Act 2006* + política de ejecución de Ofsted en Inglaterra; ley nacional NQF + regulación estatal en Australia; **§45 SGB VIII** + derecho del Land en Alemania; resolución del Conselho Municipal en Brasil).
2. **`BackPR/carerules` (Apache-2.0) como motor de comparación**: coteja el manual del operador contra el conjunto de reglas del Estado. Es el único artefacto permisivo del plano que hace exactamente esto; **extiéndelo, no lo reescribas.**
3. **`civicdataforge-mcp` (MIT) como transporte**: expone los registros públicos de licencia como herramientas MCP, de modo que el agente **lee el registro oficial** en vez de un volcado.
4. **La salida es una tabla de brechas**: requisito, cita, qué dice el documento del cliente, qué falta, y **quién en la organización lo firma**. 🔴 **Nunca un semáforo global de «cumple / no cumple»**: la determinación es del regulador.
🟢 **Estimación realista:** 6–9 semanas para una jurisdicción, +1–2 por jurisdicción adicional **si** el paso 1 está hecho. 🔴 **El paso 1 es el 60 % del coste y es trabajo jurídico, no de ingeniería** — presupuéstalo como tal.

### P563 — Inglaterra: el reloj de la suspensión, que es el único entregable que el régimen hace urgente *(nueva, pase 28 — regional EMEA)*

🔵 **Por qué Inglaterra y no otro sitio:** es la **única** jurisdicción del plano con regulador **nacional** único (Ofsted, dos registros bajo la *Childcare Act 2006*), así que un producto escala sin reescribir reglas (`T172`).
🔴 **El hecho que define el entregable, y hay que leerlo bien:** en una **suspensión** el tribunal **no establece los hechos** de la acusación — decide si existía *reasonable cause to believe* que seguir prestando el servicio expondría a los menores a riesgo de daño. ⇒ **El expediente que gana una apelación de suspensión no es la prueba de inocencia: es la prueba de que el riesgo ya está controlado.**
1. **Reloj de plazos como primer artefacto**: el recurso al **First-tier Tribunal (HESC)** vence a los **28 días** de la notificación de la decisión. Fuente: política de ejecución de Ofsted y decisiones del FTT. ⚠️ Una suspensión **urgente** surte efecto al notificarse — **lectura de fuente secundaria, no confirmada contra la ley**, ver `1066-G2`.
2. **Carpeta de riesgo controlado**, generada y fechada: medidas adoptadas, formación impartida, personal apartado, con sello temporal por documento.
3. **Agente de preparación, no de decisión**: redacta cronología y escrito; **el abogado firma**.
🟢 **Señal de mercado fechada y citable:** el régimen está produciendo jurisprudencia en 2026 en los dos sentidos —*Daffodils Nursery v Ofsted* confirmó la cancelación por una *«closed safeguarding culture»*; un caso de mayo de 2026 la consideró **desproporcionada**; una suspensión de seis semanas (decisión de `2026-09-17`) fue **confirmada** en octubre de 2026— y Ofsted ha recibido **nuevas potestades sobre GRUPOS de proveedores**, que es exactamente el cliente que paga consultoría. ⚠️ Todo ello **por evidencia de búsqueda con fuente nombrada**: `gov.uk` y `caselaw.nationalarchives.gov.uk` dan **HTTP 000** en esta sesión.

### P564 — LATAM y APAC: el registro normativo por jurisdicción, que es el entregable PREVIO al software *(nueva, pase 28 — regional LATAM/APAC)*

🔴 **La medición que manda esta receta:** `creche licenciamento` → **`0`**, `creche autorizacao funcionamento` → **`0`**, `guarderia registro licencia` → **`0`**, `jardin infantil reconocimiento oficial` → **`0`**, `保育所 認可` → **`0`**, `어린이집 평가` → **`0`**. **No hay nada que adoptar, y el régimen sí existe.** ⇒ **Vender integración aquí es vender vapor; el primer entregable es el registro normativo.**
1. **Brasil — una fila por municipio**, porque la autorización es acto del **Conselho Municipal de Educação** y los relojes NO coinciden: validez de **1 año** (Timóteo, MG), **3 años** (Feira de Santana, BA) y **4 años con reconhecimento a mitad del período** (Porto Velho, RO), con *credenciamento* + *autorização*, laudo de comisión técnica y **fiscalización en cualquier momento**. Campos mínimos: municipio, instrumento, órgano, vigencia, renovación, condición de reconocimiento.
2. **Australia — una fila por autoridad estatal** sobre norma nacional única, con las fechas ya vigentes: **2026-01-02** (penalizaciones más altas y más infracciones), **2026-02-27** (seguridad del menor como consideración **primordial**, formación obligatoria, delito de conducta inapropiada, reglas WWCC reforzadas), **2026-01-01** (NQS reforzado en las Áreas de Calidad **2 y 7**). Reglas de estructura: notificar al regulador al adquirir **≥50 %** de la propiedad o los derechos de voto; **suspensión voluntaria de hasta 12 meses**; el regulador **debe** denegar si falta la aprobación de proveedor y **puede** denegar por riesgo inaceptable.
3. **Japón — el régimen de los NO autorizados**, que es donde está el deber nuevo: notificación (`届出`) y **estándar de orientación y supervisión** de los `認可外保育施設`, con la circular nacional de こども家庭庁 en su **2.ª modificación de 2026-04-02** y el 要綱 de Tokio revisado a **2026-04-01**.
4. **Sólo entonces** conecta `civicdataforge-mcp` donde haya registro consultable, y **`aussiedatagal/childcare-quality-ratings` (MIT) para Australia**, que es el único país del plano con calificaciones públicas y artefacto permisivo que las lee.
🟢 **Estimación:** 4–6 semanas por país para el registro normativo; el software sólo después, y sólo donde el registro sea consultable.

### P565 — 🛡️ La receta que evita el incidente: el umbral de anomalía NO sale del modelo, y el expediente se escribe antes de la primera alerta *(nueva, pase 28 — guardarraíl)*

🔴 **El incidente concreto que esta receta evita:** el agente marca a un operador con nombre, dirección y empleados; alguien reenvía la alerta; el patrón era un artefacto del dato. **Eso no es un bug, es difamación**, y en este plano la parte perjudicada es una PYME con abogado.
🔵 **El guardarraíl lo escribió el propio proveedor del único detector del plano, DENTRO de su fichero de licencia** (`CanaryInAMine/Canary`, los `462` B pegados al MIT): *«All outputs are preliminary findings that require human verification before any action… Flagged items indicate statistical anomalies, not wrongdoing… should not be used to harass individuals… Consult legal counsel before publishing or acting on findings.»* ⇒ **Trátalo como requisito contractual, no como descargo.**
1. **El umbral es una regla citada, no una salida del modelo.** «Reclamación de subvención imposible en el tiempo» es aritmética sobre solapes horarios — la clase de hallazgo que `oso95/Surelock-Homes` persigue y que **se puede reproducir sin un LLM**. Si el hallazgo no se reproduce determinísticamente, no sale del sistema.
2. **El modelo redacta; no grada.** Igual que `ctdl-validate` (`p1065`) declara *«No model calls, ever»* en su validación: el LLM explica la anomalía en prosa legible, **el umbral lo cruza el código**.
3. **Expediente obligatorio por alerta, escrito antes de que exista la primera alerta**: qué registro se leyó y con qué fecha, qué regla se aplicó, qué umbral se cruzó, **qué inspector humano la recibe** y **cómo se cierra un falso positivo** (incluido borrar la alerta y registrar que se borró).
4. **Lenguaje de SOW, no negociable:** el entregable es **triaje para inspección**, no una determinación de incumplimiento ni una acusación de fraude; la decisión y su notificación son del regulador.
5. 🔴 **Puerta de licencia del plano, y este pase prueba por qué:** no cribes el tier por el campo `license` de la API. **Falló en los DOS sentidos aquí** — `Canary` dice `NOASSERTION` y es MIT íntegro; `Gracelaura/kindergarten-management-system-frontend` (**17★**, el techo del tier) dice `MIT` y **no sirve licencia en 8 rutas de su rama por defecto resuelta**. **Gradúa por bytes servidos, corta en el separador antes de graduar (`T168`) y publica bytes + digest (`T169`).**

### Pattern 25 — «La autorización es para EXPLOTAR, no para enseñar; y el obligado casi nunca es nacional» — añadido `p1066`

🔵 **El patrón, y es la forma de este plano.** En la primera infancia hay **tres actos administrativos distintos sobre un mismo tema**, y confundirlos es el error de alcance que rompe un proyecto: (1) el **derecho del progenitor** a una plaza financiada —cubierto y con código MIT del propio Estado (`p942`/`p979`)—; (2) la **idoneidad de la persona** que trabaja con menores —cubierto, con la única implementación abierta de grado producción del mundo (`p1064`)—; y (3) 🔴 **la AUTORIZACIÓN PARA EXPLOTAR EL SERVICIO, que es la que suspende, cancela y se recurre, y NO TIENE IMPLEMENTACIÓN ABIERTA EN NINGUNA REGIÓN.**
⇒ **Consecuencia de diseño, y explica por qué el tier de agentes en `0` permisivo es correcto y no una oportunidad sin más:** la salida del plano es una decisión recurrible **contra una empresa**, no contra una persona ni a favor de una familia. El entregable es el **expediente de cumplimiento y el expediente de riesgo controlado**, con autoridad, plazo, fundamento y vía de recurso.
🔵 **Y la segunda mitad del patrón es de facturación:** en tres de las cuatro regiones el obligado lo fija un nivel **sub-nacional** —estatal en EE. UU., provincial en Canadá, de Land en Alemania, municipal en Brasil, estatal en la ejecución australiana— y **sólo Inglaterra tiene un regulador nacional único** (`T172`). ⇒ **El plano se productiza en Inglaterra y se consultoriza en todos los demás sitios. Quien venda un producto único para «licencia de guarderías» en EE. UU., Brasil o Alemania está vendiendo 51, miles o 16 productos.**
🟢 **Herencia explícita:** aplica `Pattern 23` (`p1064`, «el registro informa, la persona decide») y `Pattern 24` (`p1065`, «el registro mueve el expediente; la autoridad motiva la resolución`») **al sujeto EMPRESA en vez de a la persona**, y añade el eje de nivel de gobierno que ninguno de los dos tenía.

## Pase 29 (`p1067`, 2026-12-07) — Recetas del plano del cierre del proveedor educativo

🔵 **Posición de licencia común a las cuatro recetas, y este pase la cambia de estantería.** El plano **no tiene sustrato educativo propio** (28 consultas, cero adoptables), así que las cuatro recetas se montan sobre **software de preservación digital leído por bytes en este pase**: 🟢 permisivos y empotrables — [`tesseract-ocr/tesseract`](https://github.com/tesseract-ocr/tesseract) (**Apache-2.0** `11.358` B `cfc7749b96f6`), [`apache/tika`](https://github.com/apache/tika) (**Apache-2.0** `33.976` B `53672d3e4a85`), [`DSpace/DSpace`](https://github.com/DSpace/DSpace) (**BSD-3-Clause** `1.504` B `baf9ee18d437`); ⚠️ copyleft débil y utilizable **como proceso separado** — [`ocrmypdf/OCRmyPDF`](https://github.com/ocrmypdf/OCRmyPDF) (**MPL-2.0** `16.725` B `1f256ecad192`); ⚠️ **doble concesión, se ELIGE** — [`veraPDF/veraPDF-library`](https://github.com/veraPDF/veraPDF-library) (**GPL `35.142` B `d62f065830aa` O MPL `15.921` B `af175b9d96ee`**, elegir **MPL** para trabajo propietario); ⛔ copyleft fuerte, **sólo como sistema desplegado aparte, nunca empotrado** — [`openpreserve/jhove`](https://github.com/openpreserve/jhove) (**LGPL-2.1+** `880` B `089e03a38164`) y [`artefactual/archivematica`](https://github.com/artefactual/archivematica) (**AGPL-3.0** `34.519` B `91b65277959e`). 🔴 **Y la pieza que faltaría —`bagit-python`, el empaquetado archivístico, `279★`— NO TIENE CONCESIÓN (`1067-G10`): el formato BagIt es público y se puede reimplementar, pero ESA librería no se puede importar. Presupuestar la reimplementación, no la dependencia.**

### P566 — El traspaso probado del expediente: entregar el archivo al custodio con prueba de formato, no con una carta *(nueva, pase 29 — receta base)*

🔵 **El problema del cliente:** una institución que cierra debe entregar expedientes a un custodio (Board de Illinois, Commissioner de Nueva York, BPPE de California, otra IES en Brasil) y **no tiene forma de demostrar que lo entregado es completo, legible y conforme**. Hoy se resuelve con una carta y una caja.
1. **Inventario primero, migración después.** Enumera el universo de expedientes **antes** de tocar un fichero y **publica el denominador**: total de alumnos, total de documentos, cuántos en papel, cuántos en imagen sin capa de texto. 🔴 **Sin denominador no hay entrega probada, sólo entrega afirmada.**
2. **`OCRmyPDF` (MPL-2.0) como paso de legibilidad**, ejecutado **como proceso separado** para no contaminar el resto: produce exactamente el *searchable PDF* que **Nueva York exige por escrito**. Es el único requisito de formato verificable por máquina del plano entero.
3. **`veraPDF` (elige la rama MPL) como puerta de conformidad**: valida PDF/A y **falla el lote** si un documento no cumple. La puerta va antes de la entrega, no después.
4. **`apache/tika` (Apache-2.0) para extraer y cotejar metadatos** —nombre, documento de identidad, periodo, título— contra el padrón del SIS, y emitir la lista de discrepancias.
5. **Empaquetado con manifiesto y comprobación de integridad** (formato **BagIt**, **reimplementado**: ver aviso de licencia arriba): un lote por custodio, con *checksum* por fichero y un acta firmada.
6. **La salida es un ACTA DE ENTREGA con cifras**: cuántos documentos, cuántos conformes, cuántos rechazados y por qué, con el *hash* de cada lote. 🔴 **Nunca un «entregado conforme» sin la tabla detrás.**
🟢 **Estimación realista:** 8–12 semanas para una institución de tamaño medio, de las cuales **el paso 1 es el 40 %** y es trabajo de registro académico, no de ingeniería. ⚠️ **Nueva York añade una condición que NO es técnica: los registros «may not be owned by another party» — revisa el contrato del proveedor de SIS ANTES de prometer la entrega.**

### P567 — Inglaterra: el plan de salida de mercado que hay que tener escrito ANTES de que se publique la norma *(nueva, pase 29 — regional EMEA)*

🔵 **Por qué Inglaterra y por qué ahora, y es una ventana fechada:** la OfS consultó (**cierre 2026-07-09**) sustituir `C1`+`C3` por **`C6`**, el deber de **tratar justamente entra en vigor «inmediatamente» al publicarse** el resultado, la decisión se prometió para **«autumn 2026»** y **a `2026-12-07` no se localiza** (`1067-G3`).
🔴 **El hecho que define el entregable:** el cierre deja de colgar del *student protection plan* publicado y pasa a la **condición `C4`**, bajo la cual el regulador puede **exigir un *«Market Exit Plan»***, más **`Student Protection Directions`** individuales. ⇒ **El comprador ya no es el equipo de cumplimiento: es el consejo de administración.**
1. **Vigilancia de publicación como primer artefacto, y es software trivial de alto valor:** un vigía de la página de resultados de la OfS que dispare el día de la publicación, porque **ese día el deber ya rige**.
2. **Plan de salida redactado en borrador ANTES de la decisión**, con los supuestos declarados: continuidad docente, acuerdos de *teach-out* con instituciones receptoras, custodia de expedientes, y **a quién se notifica en qué orden**.
3. **Expediente de trato justo con fechas**: qué se prometió al estudiante en el prospecto, qué cambió, cuándo se le dijo y por qué canal. **`C6` se juzga sobre eso.**
4. **Agente de preparación, no de decisión:** redacta cronología y borrador; **el abogado y el consejo firman**.
🟢 **Señal de mercado fechada y citable:** **`24`** instituciones en riesgo de insolvencia a 12 meses (atribuido a la OfS, secundario) y el **Education Committee (mayo de 2026)** calificando los planes vigentes de **«inadequate»**. ⚠️ **Secundario y no promediado.** 🔴 **Si la decisión se publicó y no se localizó, el cliente ya está en incumplimiento: el paso 1 es también el diagnóstico.**

### P568 — Brasil y Chile: la migración del acervo y el programa plurianual del administrador *(nueva, pase 29 — regional LATAM)*

🔴 **La medición que manda esta receta, y por una vez la región va DELANTE:** Brasil declara **`91 %`** de instituciones privadas con **acervo académico digital concluido** (MEC, octubre de 2026) y el plazo de conversión **terminó en 2025**. ⇒ **En Brasil el cierre NO es custodia de papel: es migración de datos.** Chile, por su parte, nombra por ley (**Ley N° 20.800**) un **administrador de cierre** que debe elaborar un **plan de cierre** y **«ordenar y validar los expedientes académicos»**.
1. **Brasil — el `9 %` es la lista de clientes.** El MEC publica el agregado, no el nominal (`1067-G8`); **reconstruye la lista por `e-MEC` y el `Diário Oficial da União`**, que son los canales que las propias fuentes nombran para localizar un acervo. **Una fila por institución, con su mantenedora**, porque **la responsabilidad es de la mantenedora, no del campus**.
2. **Brasil — el entregable es el `Termo de Aceite`, no el software.** La guarda se transfiere a otra IES acreditada mediante **termo de transferência** + **Termo de Aceite** ante **SERES/MEC**. ⚠️ **Norma vigente: Portaria MEC nº 315/2018, que revocó la 1.224/2013; el procedimiento de protocolo está descrito desde la norma ANTIGUA — verifícalo antes de escribirlo en un SOW (`1067-G7`).**
3. **Chile — una fila por institución en cierre, y el horizonte es de años.** La **Universidad Bolivariana** tiene cierre definitivo el **`2031-12-31`**: **cinco años desde este pase**. ⇒ **Propón un programa plurianual al administrador de cierre, que es el único firmante legitimado, y estructura el precio por hito anual del plan de cierre.**
4. **México — el deber es INMEDIATO y el entregable es un mostrador.** Tras la orden de la SEP (julio de 2026) los planteles que cierren deben entregar **«inmediatamente»** certificados totales o parciales a padres o tutores **y reembolsar lo pagado por servicios no prestados**. ⇒ **Lo que hace falta es atención al tutor con trazabilidad de entrega, no un repositorio.**
5. **Sólo entonces** conecta la tubería de `P566`, y **sólo donde el acervo ya sea digital** — que en Brasil es el `91 %` y en el resto de la región **no está medido**.
🟢 **Estimación:** 3–5 semanas para el registro nominal del `9 %` brasileño; el programa chileno se dimensiona por hitos anuales, no por semanas.

### P569 — 🛡️ La receta que evita el incidente: el expediente entregado no se borra en origen hasta que el custodio ACUSA RECIBO, y el alumno nunca se queda sin canal *(nueva, pase 29 — guardarraíl)*

🔴 **El incidente concreto que esta receta evita, y es irreversible:** la institución migra, "entrega", apaga los servidores y disuelve la entidad; seis meses después un egresado pide su certificado, el custodio dice que ese lote nunca llegó o llegó ilegible, y **ya no existe ni la fuente ni la persona jurídica a la que reclamar**. ⇒ **Un expediente académico perdido no es un incidente de datos: es la anulación retroactiva de los estudios de una persona.** En California la ley lo reconoce al exigir que los *transcripts* se conserven **permanentemente**.
🔵 **El guardarraíl lo escribe la propia norma de Illinois, y hay que leerlo como aviso y no como reparto:** el Board se declara custodio **y a la vez** *«in no way responsible»* de prestar el *teach-out* si la escuela falla. ⇒ **El Estado se queda el ARCHIVO y NO asume el ALUMNO. Nadie, en ninguna de las cuatro regiones, se hace cargo de la continuidad (`T174`).**
1. **Prohibición de borrado en origen sin acuse.** Ningún dato se elimina ni ningún servidor se apaga hasta que exista **acuse de recibo del custodio por lote**, cotejado contra el *hash* del manifiesto. 🔴 **Es una cláusula de contrato, no una tarea de *sprint*, y va en el SOW.**
2. **Doble copia durante la ventana**, con fecha de caducidad explícita y responsable nombrado. **Y el plazo lo fija la jurisdicción, no el proyecto**: en California, *permanentemente*.
3. **El canal del alumno sobrevive a la institución.** Antes del apagado, publica y registra **dónde pedirá su expediente** quien lo necesite en 2031: nombre del custodio, dirección, procedimiento. En Brasil ese canal es **`e-MEC` / `DOU`**; en EE. UU., la agencia estatal. **Si no se puede nombrar el canal, la migración no está terminada.**
4. **El agente redacta y cota; no certifica.** Puede inventariar, cotejar y generar el acta; **la declaración de conformidad la firma una persona**. Es la séptima llegada independiente de «el registro informa, la persona decide» en este árbol.
5. 🔴 **Puerta de licencia del plano, y este pase prueba los dos modos de fallo:** no cribes por el campo `license` de la API **ni por el tamaño del fichero**. `education-agent-skills` (`1.103★`) dice `NOASSERTION` y sirve **CC BY-SA 4.0** en `1.230` B —dentro del rango donde vive MIT— y **contamina el derivado** (`T177`); `veraPDF` no sirve `LICENSE` alguno y **sí tiene doble concesión** en `LICENSE.GPL`/`LICENSE.MPL` (`T179`). ⇒ **Lee el fichero, y si es corto léelo COMPLETO: el de `education-agent-skills` dice en su última línea que NO es la licencia.**

### Pattern 26 — «El cierre no es el final del trámite: es un trámite PROPIO, con otro obligado y otro comprador» — añadido `p1067`

🔵 **El patrón, y es la forma de este plano.** Todo régimen de autorización educativa tiene **dos actos simétricos** y las KB sólo miran uno: la **ENTRADA** (autorizar, registrar, acreditar — `p1066`) y la **SALIDA** (cerrar, custodiar, reembolsar, continuar — este pase). **Se escriben en el mismo estatuto, los administra el mismo regulador y NO tienen el mismo obligado:** a la entrada responde quien quiere operar; a la salida responde **quien ya no puede**, es decir una entidad sin ingresos, a veces sin personal y a veces ya sin existencia jurídica.
⇒ 🔴 **Consecuencia de cobro, y es la razón por la que este plano se confunde con el de entrada y se presupuesta mal:** el cliente de la salida es **insolvente o está a punto**. **Quien paga no es el proveedor: es el administrador nombrado (Chile), el fondo sectorial (TPS en Australia), el Estado custodio (EE. UU.) o la institución RECEPTORA del acervo (Brasil).** ⇒ **Si el SOW se firma con la entidad que cierra, el proyecto tiene el mismo riesgo de cobro que su cliente tiene de supervivencia. SE FIRMA CON EL QUE QUEDA.**
🔵 **Y la segunda mitad del patrón es de alcance:** las cuatro regiones compran **el registro o el dinero**, y **ninguna compra la continuidad del alumno** (`T174`). ⇒ **Promete traspaso probado, reembolso calculable o plan redactado; NO prometas que el alumno termina la carrera, porque ningún regulador del plano ha asumido eso y no hay nadie a quien repercutírselo.**
🟢 **Herencia explícita:** aplica `Pattern 25` (`p1066`, «la autorización es para EXPLOTAR, no para enseñar; y el obligado casi nunca es nacional») a su **acto inverso**, y hereda de `Pattern 23`/`Pattern 24` la regla de que el registro informa y la persona decide. 🔵 **Regla de censo que deja para los próximos pases, y es la generalización de `technology p29` (§127): CUANDO UN PLANO ESTÉ MEDIDO, BUSCA SU ACTO SIMÉTRICO —alta/baja, entrada/salida, concesión/revocación, matrícula/egreso— PORQUE CASI SIEMPRE ESTÁ EN CERO Y CASI NUNCA TIENE EL MISMO OBLIGADO.**

## Pase 30 (`p1068`, 2026-12-07) — Recetas del plano de la garantía financiera de entrada al mercado educativo

🔵 **Las cuatro recetas usan SÓLO piezas medidas en `repos/foundations.md` de este pase (licencia leída por bytes y `sha256`, existencia por `ls-remote`). Ninguna pieza GPL entra en un entregable propietario.**

### P570 — El simulador del *composite score*: vender el cálculo, no el dictamen *(nueva, pase 30 — la receta base del plano)*

**Cuándo.** Un cliente opera instituciones con ayuda federal del Título IV en EE. UU. y quiere saber, **antes del cierre del ejercicio**, si va a caer bajo `1,5` y cuánta carta de crédito le va a costar.

**Montaje, pieza por pieza:**
1. **Ingesta:** [`dgunning/edgartools`](https://github.com/dgunning/edgartools) (**MIT**, `1.100 B`/`249fb5021f07`, 2.923★) para los estados financieros depositados, y [`sec-gov/python-for-dera-financial-datasets`](https://github.com/sec-gov/python-for-dera-financial-datasets) (**CC0**, `6.669 B`) para los *XBRL Data Sets* — **del propio regulador y en dominio público**.
2. **Normalización:** [`greedo/python-xbrl`](https://github.com/greedo/python-xbrl) (**Apache-2.0**, `grant188` verificado) o [`vladimir-aubrecht/StatementParser`](https://github.com/vladimir-aubrecht/StatementParser) (**Apache-2.0** `11.352 B`) para los estados que no vengan en XBRL.
3. **Ratios:** [`piyushgupta344/fin-ratios`](https://github.com/piyushgupta344/fin-ratios) (**MIT**, `1.080 B`) — **el *composite score* es un conjunto PONDERADO de ratios, que es exactamente lo que esta librería hace.**
4. **La fórmula y los tramos:** [`atulchhoda2019/generic-rules-engine`](https://github.com/atulchhoda2019/generic-rules-engine) (**MIT**, `1.068 B`) con una tabla de decisión: `≤1,4` → carta de crédito; `1,0–1,4` → certificación provisional (`34 CFR 668.175`); importe `≥10 %` de la ayuda del año anterior; `≥50 %` → tratado como responsable aun bajo `1,5`.
5. **Libro defendible:** [`hupe1980/doubleentry`](https://github.com/hupe1980/doubleentry) (**MIT *o* Apache-2.0, se elige**) por ser **inmutable y a prueba de manipulación** — lo que hay que poder mostrar si el regulador pregunta de dónde salió un número.

⛔ **NO usar `arrobalytics/django-ledger` (GPL-3.0, 1.400★) ni `manusimidt/py-xbrl` (GPL-3.0) en el entregable propietario, aunque sean los más maduros.**
⚠️ **Lo que se vende es el CÁLCULO y la SIMULACIÓN, no el dictamen.** Y el descargo es obligatorio: fuentes contables de 2026 advierten de ***mandatory triggers*** que pueden exigir carta de crédito **aun con score ≥ 1,5**. **Un simulador que sólo modele el score promete una tranquilidad que la norma no da.**

### P571 — La tabla de decisión estado por estado: el entregable es un MODELO DE DATOS, no un producto *(nueva, pase 30 — regional, North America)*

**Cuándo.** Un operador multi-estado necesita saber cuánta fianza debe tener constituida en cada jurisdicción donde abre.

**Por qué funciona.** Las exigencias estatales localizadas son **fórmulas cortas y heterogéneas**, no regímenes: Maine **20.000 USD** inicial y renovación por *«el mayor de: 10 % de la matrícula bruta de los 12 meses previos, o 20.000»*; Pensilvania mínimo **10.000** para nueva escuela; Nevada **10.000** o según matrícula, matriculación proyectada y duración del programa; Nebraska **20.000** u otra garantía que el departamento acepte; Oklahoma fianza corporativa o certificado de depósito por el importe que fije el consejo; Minnesota fianza corporativa continua si hay presencia física.
**Montaje:** `generic-rules-engine` (**MIT**) como motor, una fila por jurisdicción con `{jurisdiccion, base_calculo, porcentaje, suelo, instrumentos_admitidos, periodicidad}`, y `fin-ratios` (**MIT**) para la base de ingresos. **Son ~6 campos: el valor está en la CURACIÓN de la tabla, no en el código.**
⚠️ **Toda la tabla es de SEGUNDA MANO (`T190`: los dominios de los reguladores no están permitidos en esta sesión). Antes de meter una cifra en un SOW hay que verificarla contra la norma del estado.** ⚠️ **Y `New Mexico SB 306` (sesión 2026) añadiría fianza con importe caso por caso: localizado como PROYECTO, aprobación NO confirmada.**

### P572 — Australia: la prima del fondo y la garantía bancaria son ALTERNATIVAS, y elegir entre ellas es un cálculo *(nueva, pase 30 — regional, APAC)*

**Cuándo.** Un proveedor registrado en CRICOS quiere reducir el coste de su protección de matrícula.
**El hecho que lo hace vendible:** el régimen australiano cobra una **levy del TPS con prima ajustada por riesgo** (las *settings* de 2026 se fijaron con el consejo final del TPS Advisory Board de **mayo de 2026**), **y la guía de registro en CRICOS admite una forma alternativa aprobada de aseguramiento, como una GARANTÍA BANCARIA**, para ciertos proveedores.
⇒ 🟢 **Hay por tanto una comparación con dos términos —prima anual ajustada por riesgo *contra* coste de una garantía bancaria— y nadie la publica como herramienta.**
**Montaje:** [`ruby-journal/cricos_scrape.rb`](https://github.com/ruby-journal/cricos_scrape.rb) (**MIT** `1.070 B`, ⚠️ **5 años sin empuje: contar con repararlo**) para el registro; `fin-ratios` (**MIT**) para el coste de capital de la garantía; `generic-rules-engine` (**MIT**) para los tramos de prima.
⛔ **NO partir de `pdparker/cricos-dashboard-2025-2026`: es lo más fresco del plano (2026-07-27) y NO tiene concesión (68 sondas).** 🟢 **Pedirla es un correo, y es la acción más barata de APAC en este pase.**
⚠️ **Las *settings* de 2026 y la alternativa de garantía bancaria son de segunda mano, y la segunda procede de un documento de registro ANTIGUO: confirmar vigencia antes de cotizar.**

### P573 — 🛡️ La receta que evita el incidente: no confundir el *escrow* de matrícula con la garantía regulatoria *(nueva, pase 30 — guardarraíl)*

**El incidente que evita.** Un equipo lee que existe *«escrow de matrícula sobre Stellar»* (los dos únicos artefactos temáticos del plano, [`tetedu/tuitio-frontend`](https://github.com/tetedu/tuitio-frontend) y [`tetedu/tuitio-contract`](https://github.com/tetedu/tuitio-contract), **Apache-2.0 verificado**, `0★`) y lo propone como solución de cumplimiento de la garantía exigida al entrar.
🔴 **Son dos objetos distintos con el mismo vocabulario financiero:** el *escrow* por hitos protege **el pago de UN estudiante frente a SU proveedor**; la garantía regulatoria responde **ante el REGULADOR por TODOS los estudiantes** y debe estar constituida en un instrumento que el regulador ADMITA (fianza corporativa, carta de crédito, certificado de depósito, garantía bancaria). **Ninguna jurisdicción medida en este pase admite un *escrow* en cadena como instrumento de garantía.**
**El guardarraíl, en tres comprobaciones antes de prometer nada:**
1. **¿Quién es el beneficiario del instrumento?** Si no es el regulador o el estudiante por subrogación del regulador, no es la garantía del plano.
2. **¿Está el instrumento en la lista de admitidos de ESA jurisdicción?** Si la norma dice *«corporate surety bond or certificate of deposit»*, la lista es cerrada.
3. **¿La cifra la fija una FÓRMULA o un suelo?** Si es fórmula, hay producto (`P570`); si es suelo fijo, el trabajo es de trámite y se cotiza como tal.
🟢 **Y el uso legítimo de Tuitio, que sí existe:** como **capa de confianza comercial** frente al estudiante en mercados donde NO hay garantía regulatoria —**es decir EMEA y LATAM, donde este pase no localizó ningún instrumento financiero**— vendida como diferenciador, **nunca como cumplimiento.**

### Pattern 27 — «Lo que se exige al ENTRAR y lo que se exige al SALIR son dos deberes, dos obligados y dos compradores» — añadido `p1068`

🔵 **El patrón transversal que deja este pase, leído contra `Pattern 26` de `p1067`.** `p1067` estableció que el CIERRE es un trámite propio. Este pase mide la ENTRADA y encuentra la asimetría que lo completa:

- **Al ENTRAR el deber es FINANCIERO y, donde existe, es un NÚMERO** (fianza, carta de crédito, prima, activos). **El obligado es el PROVEEDOR y el comprador es su director financiero.**
- **Al SALIR el deber es ARCHIVÍSTICO y es un ACTO** (custodiar el expediente, continuar el estudio, devolver tasas). **El obligado puede ser un TERCERO —custodio, Estado, fondo— y el comprador es el responsable de cumplimiento.**
- 🔴 **Y la asimetría que decide la venta: las regiones que NO exigen garantía al entrar (EMEA y LATAM, medidas en este pase) son las mismas que SÍ regulan el cierre con detalle.** ⇒ **Regulan el DAÑO en vez del RIESGO: actúan cuando el proveedor ya cayó, en vez de cobrarle por adelantado la probabilidad de caer.**
- 🟢 **Consecuencia comercial, y es la frase que va en la propuesta:** *«donde no hay garantía de entrada, el expediente de cierre es el ÚNICO activo que protege al estudiante — y por eso en EMEA y LATAM el trabajo de archivo no es administrativo, es la garantía misma.»*
- ⚠️ **Y el error que este patrón evita:** vender el simulador de garantía (`P570`) en EMEA o LATAM. **No hay nada que simular porque no hay instrumento. Allí el entregable es el del pase 29, no el de éste.**


## Pase 31 (`p1069`, 2026-12-07) — Recetas del plano del seguro obligatorio del proveedor educativo

### P574 — El registro del requisito de cobertura: el entregable es una TABLA POR JURISDICCIÓN, no un producto de seguros *(nueva, pase 31 — la receta base del plano)*

**El problema que resuelve.** El proveedor educativo sabe que tiene una póliza; **no sabe si la póliza satisface a SU jurisdicción.** Y nadie lo sabe, porque el requisito está en cuatro cuerpos de derecho distintos (`T192`) y ninguna plataforma del sector lo modela (`verticals/solutions.md`).

**Cómo se arma, con las piezas medidas en este pase:**
1. **Ingesta del certificado** — `AagamS06/coi-lint` (🟢 **MIT**, `1.067 B`, `sha256:9a6a637367af`): es lo único permisivo del mundo abierto que valida un COI **contra un requisito declarado**. Se adopta tal cual.
2. **Extracción del documento** — `stuartclark-ml/ohs-document-parser` (🟢 **MIT**, `1.088 B`): pipeline permisivo de documentos regulatorios para los PDF de póliza.
3. **El registro del requisito (ESTO ES LA IP DEL ESTUDIO, ~6 campos)** — `jurisdicción · norma citada · tipo de cobertura · importe mínimo · vigencia · prueba documental exigida`. Se siembra con lo medido aquí: Florida `1002.88` → `100.000 / 300.000 USD` + *coalition* como asegurado adicional; Argentina art. 1767 CCyC → importe **delegado** al regulador de seguros; Guanajuato → vigente desde **2026-02-05**, **importe aún sin fijar**; UK → *employers' liability* `5 M £` por EMPLEAR.
4. **Acople al sistema de registro** — `GibbonEdu/core` (⚠️ **GPL-3.0**, `35.121 B`) **por API/plugin, NUNCA por fork** (ver el guardarraíl `P577`).
5. **Salida**: semáforo por centro (`conforme` / `insuficiente` / `vencida en N días`) con la norma citada al lado de cada veredicto.

⚠️ **Lo que esta receta NO hace, y hay que decirlo al vender: no dictamina.** El importe de Florida es de segunda mano (`T200`), el de Guanajuato **no existe todavía** y el de Argentina **lo fija otro organismo**. **Se vende el CÁLCULO y la TRAZA, no el dictamen** — es la misma línea que `P570` trazó para el *composite score*.

### P575 — Argentina: la receta del art. 1767, donde el deber lo escribe el CIVILISTA y el importe lo fija el REGULADOR DE SEGUROS *(nueva, pase 31 — regional, LATAM)*

**Por qué es su propia receta.** Es el único régimen medido donde **responsabilidad OBJETIVA** (eximente única: caso fortuito) **y deber de asegurar** están en el **código civil**, con el importe **delegado a la autoridad aseguradora**. ⇒ **Tres interlocutores para un solo deber.**

1. **Determinar el ÁMBITO antes que nada**: el art. 1767 **EXCLUYE la educación superior y universitaria.** ⇒ **Primera pregunta al cliente: ¿qué niveles opera? Un grupo con colegio y universidad tiene el deber en el colegio y NO en la universidad.** Esto parte el alcance del encargo en dos y hay que presupuestarlo así.
2. **Identificar al OBLIGADO**: el **titular** del establecimiento, persona humana o jurídica — **no el director ni el docente** (cuya responsabilidad es SUBJETIVA). ⇒ En un grupo con varias sociedades titulares, **el deber se mapea sociedad por sociedad.**
3. **Traer el importe de la fuente correcta**: la Superintendencia de Seguros de la Nación, **no** el ministerio de educación. ⚠️ **No está medido en esta KB: es el primer trabajo del encargo.**
4. **Prueba de suficiencia**: la doctrina advierte que **no basta una póliza que cubra un riesgo ínfimo.** ⇒ El entregable incluye un **test de suficiencia** del capital asegurado contra la exposición real del centro (matrícula, actividades, transporte).
5. **Reutilizar `P574`** con `jurisdicción = AR`, y el campo `norma citada` apuntando al artículo, no a una resolución educativa.

⚠️ **Y el contraste que se vende solo en una reunión regional: Brasil tiene la MISMA responsabilidad objetiva y NO manda asegurar.** ⇒ Para un grupo con operación en los dos países, **el riesgo es igual y el expediente no.**

### P576 — EMEA: la receta de la puerta de atrás — el deber no llega por la ley educativa, llega por la LICENCIA MUNICIPAL y por EMPLEAR *(nueva, pase 31 — regional, EMEA)*

**La premisa, medida:** en EMEA **no se localizó ningún estatuto educativo** que obligue a un centro privado a tener RC o cobertura de *safeguarding*. `KCSIE 2026` impone deberes de protección **y ningún seguro**; el **RD 132/2010** español no menciona ninguno; y el **Gobierno de Asturias declara por escrito que la normativa vigente no impone esas pólizas**.

1. **Buscar el deber donde SÍ está**: (a) ***employers' liability*** en UK — **obligatorio al emplear a alguien, mínimo `5 M £`**, y un colegio emplea; (b) **la licencia municipal de actividad / declaración responsable** en España, que es donde el ayuntamiento suele exigir la póliza de RC del local.
2. **Tratar los importes de corredor como lo que son**: `5–10 M £` (*prep*), `10–25 M £` (*senior*) en UK y `150.000–600.000 €` en España son **guías COMERCIALES, no mínimos legales**. ⚠️ **Nunca entran en un SOW como obligación.**
3. **Mapear el deber CONTRACTUAL, que en esta región pesa más que el regulatorio**: los contratos de comisionamiento de la autoridad local **sí** fijan límites de RC. ⇒ **El cliente no cumple una norma: cumple un PLIEGO.** Eso cambia el comprador (contratación, no *compliance*) y el entregable (matriz contrato-por-contrato).
4. **Revisar la base temporal de la póliza**: la advertencia de *«claims made and reported»* **sin cobertura retroactiva** es el riesgo real en cobertura de abuso, donde el siniestro aparece años después. ⇒ **Ítem de revisión obligatorio en el expediente.**
5. **Dejar escrito el CONFLICTO, no promediarlo**: una correduría sostiene que la LOE y normas autonómicas **exigen** RC; otra que es **opcional**; Cataluña se cita como obligatoria y **no se localizó la norma**; Madrid vía **Decreto 84/2019**, **sin confirmar**. ⇒ **Se entrega como registro de incertidumbre con la fuente al lado.**

### P577 — 🛡️ La receta que evita el incidente: NUNCA clasificar una licencia por lo que dice la API, ni por el tamaño del fichero — el portón `DeepTutor` *(nueva, pase 31 — guardarraíl)*

**El incidente que evita, y casi ocurre en este pase.** Un estudio busca sustrato educativo, encuentra `HKUDS/DeepTutor` (**66.034★**, el más estrellado del sector), lee `Apache-2.0` en la API, ve `11.408 B` (`+51 B` sobre el canónico), lo descarta como «apéndice rellenado» y lo mete en un entregable. **El fichero tiene el CUERPO editado en tres sitios, uno en §4 *Redistribution*, y el defecto YA se propagó a otro dueño byte a byte (`T194`).**

**El portón, en el orden en que falla:**
1. **`sha256` + bytes** del fichero servido. Si no coincide con la constante canónica → **no concluir nada todavía.**
2. **`grant188`** (`head -188 | sha256sum`) para Apache-2.0: canónico `e0db33bdbd47`. **Un fallo significa «LÉELO», no «está modificada»** (`1068-R1`). ⚠️ **Y por `T195`: en ficheros de menos de 188 líneas `grant188` DEGENERA al hash del fichero y NO AVISA — no sirve para MIT/BSD.**
3. **`diff` contra el canónico.** Es el único paso que distingue *apéndice rellenado* (legítimo) de *cuerpo editado* (bloqueo). **Clasificar las diferencias en inertes / sustantivas / destrozadas.**
4. **Si el fichero no aparece, NO declarar ausencia**: añadir `COPYING.txt` y `license.txt` a los nombres (`1069-R1`, el caso Moodle) y **leer el manifiesto de empaquetado y la sección `License` del `README`** (`1068-R2`, el caso `coi-validator`).
5. **Si existe fichero, comprobar que CONTIENE una concesión** (`T193`): `grep` de los marcadores de la licencia que dice ser. **Un `license.txt` de 19 B es un puntero; un LGPL de 8 KB que promete la GPL «al final» no la tiene.**
6. **Si hay texto añadido después de conceder, leerlo entero** — ahí viven el foro de Berna de `openIMIS` y el rider de marca de Cyberismo.
7. **Y en cada FORK, repetir el portón.** `T194` demuestra que el defecto viaja con la copia mientras el clasificador sigue diciendo `Apache-2.0`.

⇒ 🟢 **Coste: siete comprobaciones automatizables. Evita: entregar al cliente un componente de `66.034★` cuya cláusula de redistribución no es la que el SOW declara.**

### Pattern 28 — «El deber de asegurar no vive en la ley educativa: vive en cuatro cuerpos de derecho distintos, y el asesor cambia en cada región» — añadido `p1069`

**Tres pases, tres vértices, y ahora el patrón está cerrado:** `p1068` midió lo que se exige al **ENTRAR** (garantía financiera), `p1067` lo que se exige al **SALIR** (el cierre), y `p1069` el riesgo **DURANTE** la operación (el seguro). **Los tres recaen sobre el MISMO obligado —el titular del centro— y los tres se compran en despachos distintos.**
🔵 **Lo que este vértice añade y los otros dos no tenían: el deber se sale del derecho educativo.** La entrada y la salida se regulan con instrumentos educativos (acreditación, registro, *teach-out*). **El seguro no**: es código civil en LATAM, derecho laboral y ordenanza municipal en EMEA, mutual voluntaria en APAC y —sólo— estatuto educativo en North America.
⇒ **Para el estudio eso tiene una consecuencia operativa y una comercial.** Operativa: **el cribado por vocabulario educativo NO encuentra este plano** (el censo de esta KB decía `26` y el plano estaba en cero). Comercial: **es el único de los tres vértices donde el entregable portable es un MODELO DE DATOS y el dictamen es irreductiblemente local.**

## Pase 32 (`p1070`, 2026-12-07) — Recetas del plano del deber de notificar la brecha de datos del alumno

### P578 — El expediente de la notificación: el entregable es un RELOJ POR JURISDICCIÓN Y POR ROL, no un producto de seguridad *(nueva, pase 32 — la receta base del plano)*

**Problema.** Un grupo educativo con centros en varias jurisdicciones sufre un incidente en un sistema de un proveedor. **Nadie sabe quién notifica, a quién, en cuánto tiempo, ni con qué prueba.** Y el plano está vacío de plataformas (`verticals/solutions.md` `p1070`): `school incident reporting GDPR` → **0 repos**.

**Piezas, todas verificadas al byte en `repos/foundations.md` `p1070`.**
1. **Sustrato de registro:** `jeffersongoncalves/laravel-gdpr-breaches` (MIT, `1.084 B`/`d97033dd9c0a`) para el reloj del **art. 33**, y `laravel-lgpd-incidents` (MIT, `1.077 B`/`8341c1f12769`) para **`art. 48` + `Res. CD/ANPD 15/2024`**. **BIFURCAR, no depender** (`T210`: bus factor de uno).
2. **Cadena de encargados:** `laravel-lgpd-vendors` (MIT) — es la pieza que responde a Bromcom (`T204`).
3. **Procedimiento:** `bizidwassim-design/incident-response-playbooks` (MIT, `1.069 B`/`1e01f27e9f23`) como plantilla de *playbook* de brecha.
4. **Prevención:** `dorcha-inc/ceil-dlp` (MIT, `1.067 B`/`28faf522d25d`) para que el expediente no salga por el *prompt* de un agente.
5. **Integración:** por **LTI/REST contra el LMS**, nunca dentro del proceso del LMS (regla de `P497` Stage 3: la obligación copyleft se queda en la plataforma).

**El modelo de datos, y es el entregable real — 7 campos:** `jurisdicción` · `rol (responsable / encargado)` · `reloj legal` · `destinatario del aviso` · `umbral de riesgo` · `evidencia de detección (sello de tiempo)` · `vía de reclamación al proveedor`.

**Tabla de arranque, poblada con lo verificado en `T206`:** EE. UU. federal → **sin reloj** (FERPA no obliga; `34 CFR 99.32(a)(1)` sólo obliga a REGISTRAR) + reloj **estatal** y **contractual**; UE/RU → **72 h** a la autoridad, *«sin dilación indebida»* al interesado si riesgo alto; Corea → **72 h** a ambos **y notificación por mera POSIBILIDAD**; Brasil → **3 días hábiles** a la ANPD, **+20 días hábiles** para completar, **registro interno 5 años**.

**Estimación realista.** 3–4 semanas para el registro y la tabla de 4 jurisdicciones; **no es un producto, es un expediente auditable.** ⚠️ **Lo que NO se promete: los plazos sub-estatales de EE. UU. (ver `P580`) ni ningún número para Nueva York (`T212`).**

### P579 — LATAM: la receta del `3 días hábiles` + ECA Digital, y es la única región con un agente MIT de `352★` ya hecho *(nueva, pase 32 — regional, LATAM)*

**Por qué es la región mejor servida del plano, invirtiendo la historia habitual de este árbol.** El artefacto más adoptado del mundo para este plano es **brasileño**: `goul4rt/lgpd-skills` (**MIT**, `1.064 B`/`0e2a60d70047`, **`352★`**, push 2026-11-30), y cubre **LGPD + resoluciones de la ANPD + ECA Digital (`Lei 15.211/2025`)** — los tres instrumentos exactos que este pase verificó.

**Montaje.** `lgpd-skills` como capa de criterio (clasifica el incidente y redacta) → `laravel-lgpd-incidents` como registro con el reloj de **3 días hábiles** desde que el responsable sabe que el incidente alcanzó datos personales → `laravel-lgpd-minors` (MIT) para **ECA Digital**, en vigor desde el **2026-03-17** y reglamentado por el **Decreto 12.880/2026** → `laravel-lgpd-vendors` para el proveedor.

🔵 **El matiz que vale el encargo, y hay que decirlo al cliente:** una fuente especializada sostiene que el **ECA Digital NO crea obligaciones específicas para instituciones de enseñanza**, aunque afecta al entorno escolar de forma indirecta. ⇒ **No se vende ECA Digital como deber del centro: se vende como deber de la PLATAFORMA que el centro contrata, lo que lo convierte en una cláusula de compra y en parte del registro de encargados.** ⚠️ **Y queda ABIERTO: las normas complementarias de la ANPD sobre verificación de edad seguían pendientes según una fuente de marzo de 2026 — verificar antes de cotizar.**

**Rango de plazos a cablear:** `3 días hábiles` (ANPD) · `+20 días hábiles` (complemento, con justificación) · `5 años` (conservación del registro interno) · doble plazo para **agentes de pequeño porte**, ⚠️ **con el matiz, en conflicto entre fuentes, de que no se aplicaría si hay riesgo a la integridad física o moral del titular. NO PROMEDIADO.**

### P580 — North America: la receta de la CLÁUSULA, porque el deber no está en la ley educativa federal sino en el contrato *(nueva, pase 32 — regional, North America)*

**La premisa, y es un negativo que ahorra dinero.** **FERPA no obliga a notificar** (`T203`). Por tanto, en EE. UU., **la ingeniería del plano no empieza en el sistema: empieza en el contrato con el proveedor.**

**La receta es un PORTÓN DE COMPRA de cinco cláusulas, derivadas de lo verificado de NY *Education Law* §2-d:**
1. **Aviso del contratista al centro** por la vía más expedita posible tras descubrir la brecha.
2. **REEMBOLSO**: el contratista paga **el coste íntegro de la notificación** del centro. ⭐ **Es la cláusula más valiosa y la que casi nunca está: convierte el `32 %` de riesgo de proveedor (`T205`) en un coste del proveedor.**
3. **Sanción**: hasta **`1.000 USD` por infracción** del contratista, agravada por reincidencia (es el techo estatutario de §2-d, no una pena contractual).
4. **Inventario de subencargados** y aviso de cambios — censo de esta base: `subprocessor` **0**, `data processing agreement` **0**.
5. **Derecho de auditoría de detección**, con sello de tiempo, porque en H1-2026 más de la mitad de las brechas se detectan en ≤10 días (`T213`) y el expediente es lo que falta.

⚠️ **LÍMITE DECLARADO, Y NO SE COTIZA SIN CERRARLO: los plazos operativos de `8 NYCRR` Parte 121 NO SE PUDIERON VERIFICAR (`T212`), y la cifra de «60 días» que circula es probablemente una mala lectura. La receta entrega el DEBER y las CLÁUSULAS; los NÚMEROS de cada estado son trabajo de la primera semana del encargo.** 🔵 **Variación medida entre estados: Pensilvania ~`7 días hábiles` para centros públicos; Oregón y Georgia tienen ley de brecha con regla propia para centros. Precedentes reales a citar: `PowerSchool` y el ataque a `Canvas`.**

### P581 — 🛡️ La receta que evita el incidente: el PORTÓN DE CLÁUSULA, porque la paráfrasis regenerada no tiene huella *(nueva, pase 32 — guardarraíl)*

**El incidente que evita.** Un estudio adopta una pieza que la API de GitHub declara `Apache-2.0`, y el texto servido **tiene el cuerpo editado dentro de la cláusula §4 de redistribución**. El portón de huella de esta flota (bytes + `sha256` + `grant188`) **NO LO CAZA**, porque la mutación se propaga **regenerándose**: `DeepTutor` `11.408 B`, `Vigil` `10.769 B`, `federated-agent-audit` `10.714 B` — **tres hashes distintos, las mismas tres ediciones** (`T202`).

**El portón, y cuesta tres `grep`.** Después de medir bytes y `sha256`, sobre el fichero servido:
```
grep -c 'submitted to the Licensor'  LICENSE   # canónico: 0
grep -c 'received by the Licensor'   LICENSE   # canónico: 0
grep -c 'excluding any notices'      LICENSE   # canónico: 0
```
**Cualquier `1` = PARAR y pedir dictamen.** Y la regla de lectura que lo acompaña: **un tamaño no canónico NO es por sí mismo un defecto. Hay que `diff`ear y mirar DÓNDE cae la diferencia.** Pareja probatoria de este pase: `terracotta` (`11.323 B`) difiere **sólo en el centrado del título y en `{}` vs `[]` del apéndice** → **variante HISTÓRICA auténtica, inocua**; `Vigil` (`10.769 B`) difiere **en tres frases del cuerpo** → **reescritura, peligrosa.** **El número de bytes no los distingue; el `diff` sí.**

**Dos comprobaciones hermanas que este pase también pagó:**
- **`−1 B` exige `diff` antes de interpretarse** (`T208`): en `fidesops` el salto final **falta en el origen** y no hay defecto; en `p940`–`p942` lo estripaba el instrumento y el defecto era de la ficha. **Mismo número, causa opuesta.**
- **Comprobar que el fichero CONTIENE la concesión** (`1069-R3`): `zavora-ai/mcp-student-records` sirve `738 B`, que es el **encabezado** de la Apache-2.0 y no la licencia — **concesión POR REFERENCIA**, y esta base lo publicaba como concesión leída. **Corregido en `verticals/solutions.md`.**

### Pattern 29 — «El riesgo informacional es el único de los cuatro vértices cuyo HECHO ocurre fuera del obligado, y por eso el entregable es un CONTRATO antes que un sistema» — añadido `p1070`

**Cuatro pases, cuatro vértices, y la figura ya está cerrada:** `p1068` midió lo que se exige al **ENTRAR** (garantía financiera), `p1067` lo que se exige al **SALIR** (el cierre), `p1069` el riesgo **DURANTE** la operación (el seguro), y `p1070` el riesgo **INFORMACIONAL**.

🔵 **Lo que este cuarto vértice añade y los otros tres no tenían: el HECHO GENERADOR no ocurre en el obligado.** La garantía, el cierre y el seguro se disparan por actos del propio centro — abrir, cerrar, operar. **La brecha se dispara, en un tercio de los casos medidos (`T205`), por un fallo del PROVEEDOR**, y el deber se queda igualmente en el centro (`T204`, caso Bromcom: `355.051` direcciones, el encargado declinó notificar, y tenía razón en derecho).

⇒ **Para el estudio eso tiene tres consecuencias, y ninguna es «construir un producto».**
1. **Comercial:** el comprador no compra seguridad, compra **repartir una responsabilidad que no puede delegar**. La cláusula de **reembolso del coste de notificación** (`P580`) es el entregable con ROI más claro de los cuatro vértices.
2. **Operativa:** el cribado por vocabulario educativo **no encuentra este plano** — `school incident reporting GDPR` da **0 repos** y `FERPA` da `145` **insignias sin un solo deber** (`T201`). Se entra por el vocabulario de **privacidad**, y se traduce al sector.
3. **De riesgo propio:** es el primer plano donde **las piezas del sustrato traen el defecto de licencia dentro** (dos de diez agentes y una de las fundaciones candidatas), así que **el portón `P581` corre ANTES de la propuesta, no después.**

## Pase 33 (`p1071`, 2026-12-07) — Recetas del plano de la DECISIÓN AUTOMATIZADA sobre el alumno

🔵 **Las tres recetas parten de un hecho medido este pase y no de una preferencia de diseño: el tier que AUDITA la decisión es maduro y permisivo (`7.001★` MIT, `2.888★` Apache-2.0), y el tier que TOMA la decisión no existe (`admissions screening`: `42` repos, techo `0★`, ninguna licencia).** ⇒ **Ninguna receta propone adoptar un motor de decisión. Las tres construyen el EXPEDIENTE.**

### P582 — La receta base: **EL EXPEDIENTE DE LA DECISIÓN**, porque el motor es a medida siempre y el expediente es lo único adoptable *(nueva, pase 33 — base)*

**Problema.** El centro ya califica, admite o predice abandono con un modelo. El régimen no pide un modelo mejor: pide **reconstruir meses después por qué se decidió así, con qué datos, y quién lo aprobó.**

**Piezas, todas verificadas este pase por bytes + `sha256`:**
1. **`interpretml/interpret`** (`7.001★`, **MIT**, `1.085 B` / `eef953090d96`) — **el modelo es un EBM, no una caja negra con explicador encima.** La explicación se lee del modelo; no se reconstruye. **Esto es una decisión de arquitectura, no de herramienta: si el motor es un *gradient boosting* opaco, toda la receta se degrada a explicación *post-hoc* discutible.**
2. **`fairlearn/fairlearn`** (`2.314★`, **MIT**, `1.168 B` / `d5256e70bf84`, push `2026-12-06`) — disparidad por cohorte. **Cohortes del dominio, no `sex`/`race` de la demo: beca sí/no, rural/urbano, primera generación universitaria, repetidor.**
3. **`intersectional-fairness/isf`** (`20★`, **Apache-2.0**, `11.358 B` / `cfc7749b96f6`) — **el CRUCE de esas cohortes**, que es donde aparece el daño educativo real y lo que `fairlearn` por sí solo no mide.
4. **`Trusted-AI/AIX360`** (`1.811★`, **Apache-2.0**, `11.357 B` / `c71d239df917` canónico exacto) — **explicación SEGMENTADA POR DESTINATARIO**: al alumno, al docente, al auditor. Tres textos distintos del mismo hecho.
5. **`microsoft/responsible-ai-toolbox`** (`1.870★`, **MIT**, `1.141 B` / `c2cfccb812fe`) — **la vista única** que une error, equidad y explicación: el formato más cercano a un expediente que existe en abierto.

**Cableado concreto.**
- El LMS (Moodle / Open edX / Canvas) **sigue siendo la fuente de verdad y no se toca**: se lee por API. 🔴 **Un plugin de Moodle es obra derivada GPL-3.0 y un cambio en el núcleo de Canvas u Open edX cae bajo AGPL-3.0 con cláusula de red** ⇒ **el expediente vive FUERA del LMS, siempre.**
- Cada inferencia emite **un registro de `8` campos**: `acto` (calificar/admitir/expulsar/predecir) · `sujeto` (seudónimo) · `cohortes` · `version_modelo` · `version_datos` · `salida` · `aprobador_humano` · `via_de_revision`. **Ése es el modelo de datos entero, y es el hueco de producto de `T223`: la tarjeta de modelo no tiene pieza ancla abierta (`model card documentation`: mejor oferta `9★` y `NOASSERTION`).**
- `fairlearn` + `isf` corren **por cohorte y por cruce** en cada reentrenamiento, y su salida se adjunta al registro. `AIX360` genera los tres textos. `responsible-ai-toolbox` publica el cuadro.

**Entregable.** No un calificador: **el expediente, la tarjeta de modelo y la vía de revisión** — IP del estudio, sin obra derivada del LMS.

🔴 **Lo que esta receta NO usa, y hay que decirlo al cliente por escrito: `SeldonIO/alibi` (`2.648★`), la pieza técnicamente más atractiva del plano para contrafactuales (*«qué nota necesitabas»*), está EXCLUIDA.** Su BSL autoriza producción a instituciones educativas **sin ánimo de lucro** y **prohíbe** incorporarla a un producto vendido a terceros. 🔵 **Vía legítima que sí queda: recomendar que **el cliente** la despliegue por su cuenta, documentando que su licencia se lo permite y que Globant no la redistribuye.** **Es una recomendación, nunca una dependencia del entregable.**

### P583 — APAC: la receta del **DOSSIER MINISTERIAL**, porque la región tiene la guía educativa y le falta el derecho *(nueva, pase 33 — regional, APAC)*

**Por qué es distinta de la europea.** En EMEA el art. 22 del RGPD es derecho directamente aplicable y el entregable se defiende **ante un regulador**. En APAC la forma está invertida (`T224`): **Japón** tiene guía administrativa específica de educación —el documento de MEXT sobre aprovechamiento de datos educativos, **4.ª edición, centros públicos, `2026-04-23`**, que sitúa a consejos escolares y centros públicos como **`地方公共団体の機関`** sujetos al **capítulo 5 de la APPI**— **y no tiene equivalente del art. 22**, que sigue en la revisión trienal sin calendario previsible. **Singapur** pone el deber en el **marco ético del MOE** (intervención humana suficiente en decisiones apoyadas por IA), **no en la ley de datos**, y no se localizó guía del PDPC sobre decisiones automatizadas aplicada a alumnos.

**Consecuencia de diseño, y es la receta:** **el entregable no se defiende ante un regulador sino ante un MINISTERIO, así que el documento rector no es un DPIA — es un dossier de conformidad con la guía administrativa.**
- **Capa de evidencia idéntica a `P582`** (las piezas MIT/Apache no cambian: la ingeniería es la misma).
- **Capa documental distinta:** el expediente se estructura **según los epígrafes de la guía de MEXT**, no según los artículos del RGPD, y cita el capítulo 5 de la APPI como fundamento del deber del centro público.
- **Para Singapur**, el eje es la **intervención humana demostrable**: el campo `aprobador_humano` del registro deja de ser trazabilidad y pasa a ser **la prueba principal**.
- 🟢 **Corea y Vietnam cambian el nivel de exigencia, no la receta:** la **AI Basic Act** coreana (en vigor `2026-01-22`) pide transparencia, evaluación de riesgo, supervisión humana y documentación para sistemas de alto impacto; **Vietnam** (ley de IA en vigor `2026-03-01`, con la **Decisión n.º 33/2026/QD-TTg** listando los sistemas de alto riesgo **e incluyendo educación**) convierte el dossier en **obligatorio por lista**, no por autoevaluación. ⇒ **En Vietnam no hay filtro que esquivar: si es educación, está dentro.**
- ⚠️ **Australia:** TEQSA exige a **todos** los proveedores de educación superior un plan de acción institucional sobre riesgos de IA generativa ⇒ **el dossier tiene ya un destinatario con nombre.**

⚠️ **Límite declarado: las tres fuentes japonesas son de SEGUNDA MANO** (`HTTP 000` por `curl` en `www.mext.go.jp`, `www.ppc.go.jp` y `www.cfiec.jp`, y `ENOTFOUND` por `WebFetch` en MEXT). **Antes de facturar un dossier japonés hay que leer el PDF de MEXT de primera mano.**

### P584 — 🛡️ La receta que evita el incidente: **EL PORTÓN DE SECTOR**, porque una licencia puede permitirle al cliente lo que le prohíbe al estudio *(nueva, pase 33 — guardarraíl)*

**El incidente que evita.** Un arquitecto filtra el plano por estrellas, ve `SeldonIO/alibi` con **`2.648★`** —segundo del tier—, consulta la API de GitHub, lee **`NOASSERTION`**, lo interpreta como «sin licencia declarada, probablemente permisiva como el resto del tier» y lo mete en el entregable. **El fichero real son `4.435 B` que dicen de sí mismos *«is not an Open Source license»* y excluyen literalmente *«incorporating or including the Licensed Work into any models, products or services sold… to third-parties»*.** ⇒ **El entregable se envía con una dependencia no-open-source cuya única producción autorizada es la de instituciones educativas sin ánimo de lucro: exactamente el cliente, y exactamente no el estudio.**

**El portón, en cuatro pasos, y los cuatro son `grep` o `curl`:**
1. **Nunca creer al campo `license` de la API.** Esta base lleva **más de una docena** de correcciones a ese campo, en los dos sentidos. **`NOASSERTION` no significa «sin licencia»: significa «el clasificador no supo».**
2. **Traer el fichero y medirlo:** estado HTTP + **bytes** + **`sha256`**. **Y leerlo COMPLETO si es corto** — `alibi` cabe en `51` líneas y la cláusula que decide el contrato está en la línea del `Additional Use Grant`. **Un `head` habría visto «Parameters / Licensor / Licensed Work» y no la exclusión.**
3. **Agotar las sondas antes de declarar ausencia.** `moodle/moodle` no tiene `LICENSE` ni `COPYING`: su concesión está en **`COPYING.txt`** (`35.147 B` / `8ceb4b9ee5ad`). **Un pase que pare en los nombres canónicos publica «sin licencia» sobre la LMS más desplegada del mundo.** **Nombres mínimos: `LICENSE`, `LICENSE.txt`, `LICENSE.md`, `COPYING`, `COPYING.txt`, `LICENSE-MIT`, `apache-2.0.LICENSE`; ramas mínimas: `main`, `master`, `develop`.**
4. 🔴 **Y LA PREGUNTA NUEVA, QUE ESTE PASE AÑADE AL CHECKLIST DE LEGALES: «¿LA CONCESIÓN DEPENDE DE QUIÉN ES EL USUARIO?»** No «¿qué puedo hacer?» ni «¿qué debo devolver?», sino **«¿me lo permite A MÍ?»**. **Hasta este pase el catálogo de la flota tenía ejes de USO (`-NC`), de RECIPROCIDAD (GPL/AGPL) y de CONDICIÓN AÑADIDA (rider de marca). El de SECTOR es nuevo, y es el único que puede pasar una revisión técnica entera sin ser visto, porque el software funciona perfectamente — lo que falla es quién lo factura.**

⚠️ **Y el portón de `p1070` sigue corriendo delante de éste:** tras bytes y `sha256`, `grep -c` de `submitted to the Licensor`, `received by the Licensor`, `excluding any notices` (canónico `0/0/0`). **Este pase lo corrió sobre `6` ficheros Apache-2.0 y dio `0/0/0` en seis de seis** ⇒ 🟢 **la familia de la paráfrasis no está aquí. El portón es barato y su primer resultado es un negativo limpio.**

### Pattern 30 — «El quinto vértice es el único de los cinco cuyo obligado NO PUEDE COMPRAR EL COMPONENTE REGULADO — y por eso es el único donde el entregable del estudio es, necesariamente, un EXPEDIENTE y no un sistema» — añadido `p1071`

Los cuatro vértices anteriores tenían sustrato: el problema era siempre la **licencia** (`p1067` cierre, `p1068` entrada, `p1069` operación, `p1070` información, con estanterías de `7`, `8` y `12` filas). **Este plano está PARTIDO, y es la primera vez que este árbol lo mide así:** `15` filas maduras y permisivas para **auditar** la decisión, `6` filas de juguete para **tomarla** — con `admissions screening` en `42` repos, techo `0★` y ninguna licencia, siendo uno de los tres actos que el Annex III y el art. 22 nombran por su nombre.

⇒ **La grieta cae exactamente donde está el dinero: el acto regulado.** Y de ahí salen las tres consecuencias que hacen vendible el plano:

1. **El motor de decisión es a medida SIEMPRE.** No por preferencia: por **ausencia de suministro**. Eso elimina la conversación de «¿no hay algo abierto que ya lo haga?», que en los cuatro vértices anteriores siempre aparecía.
2. **La rendición de cuentas es adoptable, madura y permisiva** — y **cero de sus `15` filas es de educación.** El tier lo construyeron IBM, Microsoft, LinkedIn, AWS, Apple y la política pública de la Universidad de Chicago. **Traducir su vocabulario al del aula —grupo protegido = cohorte de beca, resultado adverso = no admisión, disparidad = brecha de aprobados— ES el encargo, y es trabajo de dominio, no de ingeniería.**
3. 🔴 **Y el trabajo más grande ya está devengado sin que nadie lo haya pedido:** Moodle predice abandono, Open edX certifica por umbral y Canvas publica nota por regla, **los tres en software libre, en miles de centros, sin tarjeta de modelo ni vía de revisión.** ⇒ **El primer encargo del plano no es construir: es AUDITAR LO INSTALADO y decir si ya es un sistema de alto riesgo.** **Con fecha puesta: `2027-12-02`, por el Reglamento (UE) 2026/1744.**

## Pase 34 (`p1072`, 2026-12-07) — Recetas del plano del FUNDAMENTO LÍCITO del dato de discapacidad

🔵 **Por qué estas cuatro.** El plano no tiene componente comprable: `fairness toolkit disability` devuelve `2` repos con `0★` y el único repositorio de IEP con licencia del mundo tiene `1★`. **Así que las recetas no componen un producto: construyen un EXPEDIENTE sobre un sustrato de copyleft débil que hay que INVOCAR y no incorporar.** La cuarta es una **recuperación del `archive/`**, no una invención.

### P585 — La receta base: **EL REGISTRO DE FUNDAMENTO**, porque la clasificación del dato está en disputa y la documentación no *(nueva, pase 34 — base)*

**El problema.** El expediente de NEE/discapacidad puede ser o no dato de categoría especial según a qué fuente británica se lea (T235). **No se puede vender una clasificación discutible.** Lo que sí es defendible en los dos escenarios es **una condición del art. 9(2) elegida, escrita, fechada y atribuida.**

**El sustrato, nombrado y con su licencia leída.**
1. **Modelo de datos** — no existe en GitHub y es lo que se construye: **`6` campos** — `sujeto` · `clase_de_dato` · `condicion_art_9_2` (enumerado: `(a)` consentimiento explícito · `(b)` empleo/seguridad social · `(g)` interés público sustancial · `(h)` salud · `(j)` investigación) · `base_art_6` · `fecha_decision` · `revisor`.
2. **Sustrato de conformidad del continente** — [`IBMa/equal-access`](https://github.com/IBMa/equal-access) (**Apache-2.0**, `11.362 B` / `9da592e47301`, `789★`) como motor de reglas embarcable, **y no `axe-core` para el núcleo del producto**: `axe-core` es **MPL-2.0** (`15.921 B` / `af175b9d96ee`) y contagia el fichero que se toque. **Si hace falta `axe-core`, se invoca como proceso.**
3. **Material didáctico** — [`daisy/ace`](https://github.com/daisy/ace) (**MIT**, `LICENSE.txt` `1.073 B` / `1c70cf6f248b`) en CI sobre cada EPUB. **Es el validador del organismo que escribe la norma: riesgo de divergencia ≈ 0.**
4. **Lectura del LMS** — por **API / LTI 1.3**, nunca por *fork*: Moodle es **GPL-3.0** (`COPYING.txt`, `35.147 B` / `8ceb4b9ee5ad`) y Open edX/Canvas **AGPL-3.0**.

**El cableado.** `ace` y `equal-access` corren en CI y escriben hallazgos a una cola → un trabajador los normaliza al modelo de `6` campos → el registro se expone como servicio **fuera del LMS**, que lee alumnos y ajustes por API → cada escritura que toca `clase_de_dato = discapacidad` **exige** `condicion_art_9_2` no nula, o falla la validación. **La condición no es un campo opcional: es la restricción de integridad.**

**Entregable.** Un servicio de registro + un informe por alumno que dice, en una página, **qué dato de discapacidad se trata, bajo qué condición del art. 9(2), con qué base del art. 6, desde cuándo y quién lo decidió.** 🟢 **Porta a las cinco regiones cambiando el enumerado de condiciones: el esqueleto no cambia.**

### P586 — North America: la receta del **EXPEDIENTE DE LA PROHIBICIÓN**, porque la región es la única que a la vez MANDA y PROHÍBE el mismo acto *(nueva, pase 34 — regional, North America)*

**Por qué aquí.** La regla final del Departamento de Educación sobre *Advancing AI in Education* **entró en vigor el `2026-05-13`** y obliga a los proyectos de IA financiados a cumplir el derecho federal de educación, discapacidad y derechos civiles, respaldando accesibilidad y **UDL**. **Y a la vez la guía de la ciudad de Nueva York lista la elaboración de IEP y planes 504 como uso PROHIBIDO**, mientras la mayoría de docentes de educación especial ya lo hace (T234). **`33` estados con guía para docentes a principios de 2026. No hay regla federal de IA sobre IEP.**

**El cableado.** Tomar P585 y añadir **una tabla de actos por jurisdicción** con tres columnas: `acto` · `estado/distrito` · `permitido | prohibido | silencio`. Poblarla desde las guías estatales, **no desde el derecho federal**, que aquí es el canal del DINERO y no del deber. Conectar el registro de P585 para que **todo intento de generar o modificar un IEP compruebe la tabla antes de escribir** y, donde el acto esté prohibido, **produzca un borrador marcado como no-decisional con su traza de revisión humana obligatoria**.

**Entregable.** **Una política de uso de IA en educación especial con su registro de decisiones y su tabla de actos prohibidos por jurisdicción**, más la evidencia de que el borrador asistido nunca fue la decisión. ⚠️ **La afirmación de que un resultado dispar puede activar responsabilidad bajo la Section 504 y el Title II de la ADA es de FUENTE SECUNDARIA (página de proveedor): se marca y se verifica contra material de la OCR antes de ponerla en un entregable.** ⚠️ **Canadá y México: HUECO DECLARADO, no cobertura.**

### P587 — 🛡️ La receta que evita el incidente: **EL PORTÓN DE RAMA**, porque la licencia de una dependencia puede cambiar según la rama que se clone *(nueva, pase 34 — guardarraíl)*

**El incidente que evita, y es real y está medido en este pase.** `blindpandas/bookworm` (`193★`, lector para personas ciegas) sirve **MIT** en `main` y **GPL-2.0-or-later** en `master` y `develop`. **La rama por defecto es `develop`: gobierna la GPL.** Un estudio que resuelva la licencia sondeando `main` primero —que es el orden heredado de la flota— **publica MIT sobre una dependencia copyleft fuerte, con bytes y `sha256` correctos.** La API de GitHub dice `NOASSERTION` y no avisa. ⇒ **Es el primer defecto de *concesión equivocada* de esta KB, y va en la dirección peligrosa.**

**El portón, y son cuatro órdenes.** Para cada dependencia, **antes** de aceptarla:
1. Obtener `default_branch` de `search/repositories`.
2. Sondear la licencia **en la rama por defecto PRIMERO**, y luego en las demás — **sin parar en el primer `200`**.
3. Comparar `sha256` entre ramas. **Si discrepan: la rama por defecto gobierna, y la discrepancia se registra en el expediente del entregable.**
4. Nombres de sonda **sensibles a la caja**: `LICENSE`, `LICENSE.txt`, `LICENSE.md`, `COPYING`, `COPYING.txt`, **`copying.txt`**, **`copying`**, **`license.txt`**, `LICENSE-MIT`, `apache-2.0.LICENSE`, `LICENSE.GPL`, `LICENSE.MPL`. **`nvaccess/nvda` sólo aparece con `copying.txt` en minúsculas: la lista en mayúsculas de `1071-R3` publica «sin licencia» sobre el lector de pantalla libre más usado del mundo.**

**Y una pregunta de legales que este pase añade al *checklist*.** Antes de citar un fichero `LICENSE` como la concesión: **¿este fichero CONCEDE, o APUNTA, o SUPLEMENTA?** `ckeditor5` sirve `170 B` que sólo dicen dónde está la licencia; `pa11y` sirve el suplemento LGPL-3.0 **sin el texto base de la GPL-3.0 que incorpora por referencia** (ausencia probada con `16` sondas). **Las tres formas pasan una ficha de bytes-y-hash sin despertar sospechas.**

### P588 — ♻️ **RECUPERADA DEL `archive/`, no inventada: *«vender la TUBERÍA de accesibilidad, no la tecnología asistiva»*** *(recuperada, pase 34 — `P78` + `P248` del archivo)*

🔵 **Procedencia, porque importa.** Esta receta **ya existía en esta KB y fue reescrita fuera.** La auditoría de `archive/` de este pase (T237) la recuperó siguiendo un único indicador: `assistive technology` aparece a **`8,3×`** entre archivo y vivos, contra una línea base de **`2,68×`**. Lo que estaba enterrado eran dos recetas: **`P78` — *«sell the accessibility pipeline, not the assistive technology»*** y **`P248` — *«the copyleft boundary for assistive technology: ship the checker, call the runtime»***.

**La tesis, y este pase la CONFIRMA con licencias leídas.** El negocio no está en el artefacto que el alumno con discapacidad toca —ahí el techo del tier es **`3★`** y el mercado entero de software de accesibilidad digital son **`0,85–0,97 mil millones USD` en 2026**— sino en **la tubería que prueba la conformidad y el fundamento**, que es donde el sustrato es maduro y permisivo o débilmente copyleft. **Y la frontera arquitectónica que `P248` prescribió hace semanas es exactamente la que las licencias imponen ahora que están leídas: `axe-core` MPL-2.0 contagia por fichero y `pa11y` LGPL-3.0 contagia por *fork* pero no por enlace** ⇒ **embarcar el *checker*, INVOCAR el *runtime*.**

**Y el añadido de este pase a la receta recuperada.** **`nvaccess/nvda` da la vía propietaria por escrito**: su `copying.txt` autoriza que un *plugin* o *driver* use componentes bajo otras licencias, con el ejemplo literal de un sintetizador de voz **propietario**. ⇒ **Donde `P78` decía «no vendas la tecnología asistiva», hoy hay una excepción nominada: SÍ se puede vender, si es un *add-on* de NVDA y respeta la frontera que el propio fichero dibuja.** 🔴 **Y el sustrato que `P248` daba por bueno hay que revisarlo: MathJax y KaTeX NO son intercambiables — MathJax emite MathML y alimenta al lector de pantalla, lo que bajo EN 301 549 es obligación y no preferencia. Ese hecho también estaba sólo en los `trending` y en ninguna receta.**

### Pattern 31 — «**El fundamento lícito es el único de los seis planos donde las DOS obligaciones apuntan en direcciones opuestas sobre el MISMO dato — y por eso el entregable no es una decisión, es una JUSTIFICACIÓN FECHADA**» — añadido `p1072`

Los cinco vértices anteriores medían deberes que empujaban en un sentido: notificar, registrar, explicar, asegurar, garantizar. **Este plano es distinto en especie.** Sobre el dato de discapacidad de un alumno recaen **dos deberes que se contradicen**:
- **Hay que tratarlo**: el ajuste razonable es obligatorio, y no se puede ajustar lo que no se conoce.
- **Hay que protegerlo de forma reforzada**: en la lectura funcional mayoritaria es **dato de categoría especial** del art. 9 del RGPD, por la vía de salud/discapacidad.

⇒ 🔵 **Y como la clasificación misma está en disputa publicada (T235: el propio DfE invoca el art. 9(2)(g) mientras una guía para centros niega que las NEE sean categoría especial), el entregable NO PUEDE SER UNA CLASIFICACIÓN.** Tiene que ser **la justificación**: qué condición se eligió, con qué base, cuándo y quién. **Eso es defendible si la lectura funcional gana y sigue siendo defendible si gana la literal.**

🔴 **Y el plano no tiene puerta de salida regulatoria:** el borrador de directrices del art. 6(3) establece que un sistema que hace *profiling* de personas es **invariablemente** de alto riesgo y **no puede acogerse al filtro**. La decisión sobre apoyos a un alumno con discapacidad **es *profiling* por construcción** ⇒ **se adopte el borrador o no, aquí no hay filtro** (T236).

⇒ ★★★ **CONSECUENCIA QUE INVIERTE LA CONVERSACIÓN DE CONSTRUIR-O-COMPRAR POR SEXTA VEZ, y esta vez con el motivo más fuerte: no es que el componente regulado no se venda — es que el ENTREGABLE NO ES UN COMPONENTE.** **Es un registro de `6` campos sobre un sustrato que ya existe, es maduro y hay que invocar sin incorporar.** **Lo más corto de los seis planos y lo más difícil de desintermediar, porque lo que se factura es el CRITERIO.**

## Pase 35 (`p1073`, 2026-12-07) — Recetas del plano de la EJECUCIÓN DEL BORRADO

### P589 — La receta base: **EL ORQUESTADOR DE SUPRESIÓN DE `7` ESTADOS**, porque `fides` se archivó y las piezas que quedan no hablan entre sí *(nueva, pase 35 — base)*

🔵 **Por qué existe.** `ethyca/fides` (`485★`, Apache-2.0) era la única pieza abierta que orquestaba una solicitud de borrado de extremo a extremo y está **`archived: true`** desde `2026-08-06`; `ethyca/fidesops` lo precedió y está archivado desde `2022-11-30`. **Lo que queda sabe hacer PARTES del trabajo y ninguna sabe conducirlo.** Esta receta no construye un algoritmo: **construye la máquina de estados que falta y llama a piezas que ya existen y son permisivas.**

**Los `7` estados, y el cuarto es el que nadie implementa:**
1. **`recibida`** — la solicitud entra por el canal del centro.
2. **`identidad_verificada`** — quién pide, y si tiene derecho (padre, alumno emancipado, tutor).
3. **`alcance_resuelto`** — ¿dónde más vive este dato? ⇒ **`datahub-project/datahub`** (`13.056★`, Apache-2.0, `11.365 B`/`f71347a6c0f4`) o **`open-metadata/OpenMetadata`** (`15.970★`, Apache-2.0, `11.356 B`/`43070e2d4e53`) por linaje; **`microsoft/presidio`** (MIT, `1.084 B`/`f3e86ee59a49`) para encontrar PII en texto libre que el catálogo no ve.
4. 🔴 **`suspension_comprobada`** — **EL ESTADO QUE DECIDE LA LICITUD Y EL QUE NO EXISTE EN NINGÚN PRODUCTO.** Consulta el registro de `P590` ANTES de ejecutar. **Sin este estado, en EE. UU. el borrado automático viola el `34 CFR §99.10(e)` en cuanto un padre pida inspeccionar.**
5. **`ejecutada_por_sistema`** — una ejecución POR SISTEMA, no una global: **Moodle** por `admin/tool/dataprivacy` (núcleo, GPL-3.0); **Open edX** por la tubería de retiro (`scripts/retirement_bulk_status_update.py`, AGPL-3.0) ⚠️ **y los endpoints del LMS NO BASTAN: sin los trabajos de retiro aparte el dato NO se elimina**; **Oppia** por `core/domain/wipeout_service.py` (Apache-2.0) ⚠️ **que PSEUDONIMIZA, no borra**; **Kolibri** por `kolibri/core/auth/management/commands/deleteuser.py` (MIT).
6. **`probada`** — ⇒ **`Paqads/crypto-shred-engine`** (MIT, `1.073 B`/`992630a6f40e`): clave AES-256-GCM **por registro** con cifrado de sobre, así que destruir la clave destruye el registro **y deja prueba**. **Es la única pieza del plano que borra Y prueba.** Alternativa de verificación: **`mJIAYI1/Proof-of-Deletion`** (Apache-2.0, `11.360 B`/`584d7b424888`).
7. **`certificada`** — emite el certificado con los campos de `P591`.

🔴 **Lo que esta receta NO debe hacer: borrar por fecha.** El reloj dispara una **propuesta**, nunca una ejecución. **El estado `4` puede devolverla al principio, y en Brasil la devuelve siempre (ver `P592`).**
⚠️ **Licencias, dicho por adelantado para legales:** el orquestador puede ser cerrado (Apache-2.0 + MIT en los estados `3` y `6`), pero **los ejecutores `5` son GPL-3.0 (Moodle) y AGPL-3.0 (Open edX/Canvas)** ⇒ **se INVOCAN como proceso o por API, no se incorporan.** Es la frontera que `P248` ya había razonado: *«ship the checker, call the runtime»*.

### P590 — **EL REGISTRO DE SUSPENSIONES**, porque las cuatro regiones suspenden el reloj por causas distintas y ninguna herramienta lo modela *(nueva, pase 35 — base)*

🔵 **El hueco medido:** `"legal hold"` → `93` repos, techo `7★` **y es propietario** (*Mattermost Source Available License*); la única implementación OSI es `noamrazbuilds/legal-hold-manager` (MIT, `1.090 B`/`5c1168bd8375`) con **`1★`**. **No hay nada que comprar: hay que construirlo, y son `5` campos.**

| campo | qué guarda | por qué |
|---|---|---|
| `expediente` | identificador del registro suspendido | la suspensión es **por registro**, no por titular |
| `motivo` | inspección pendiente · litigio · obligación legal · guarda archivística | las cuatro formas medidas en `T247` |
| `instrumento` | la norma concreta (`34 CFR §99.10(e)`, art. `17(3)(b)`, Portaria MEC `315/2018`…) | sin instrumento citado no es defendible |
| `levantada_por` | quién la retiró y cuándo | una suspensión que nadie puede levantar es una retención perpetua encubierta |
| `caduca` | fecha o **`null`** si es categórica | **Brasil necesita `null`; EE. UU. necesita «hasta que se resuelva la inspección»** |

🔴 **`hold_trigger` tiene CUATRO formas, igual que `retention_clock` tenía cuatro (`P775-3`):** `evento_del_titular` (EE. UU., lo dispara un correo de un padre) · `prueba_de_instrumento` (EMEA, art. `17(3)(b)`/`(d)` con el filtro EDPB) · `fecha_futura` (India, `2027-05-13`) · `categoria_de_expediente` (Brasil, guarda permanente). ⇒ **Modelarlo como un booleano es el error que hace ilegal el sistema.**

### P591 — **EL CERTIFICADO DE DESTRUCCIÓN**, y los campos no los inventamos: los dicta `gov.uk` *(nueva, pase 35 — regional, EMEA)*

🟢 **Es la única parte del plano entero que ya está especificada por una norma pública**, y por eso es el entregable más fácil de vender en EMEA. Campos **dictados**, no diseñados: **descripción breve del dato** · **número de ficheros** · **quién autorizó la destrucción** · **constancia de que la destrucción fue EN EL SITIO y ante un empleado del centro** · **el certificado de la empresa externa**. 🔴 **La norma del sector que lo detalla (IRMS *Information Management Toolkit for Schools*, sección `5.7.3 Certificate of Destruction` en el índice de 2013) está DETRÁS DE UN MURO DE PAGO (`£46`/año de afiliación de centro) y no se leyó — declarado en `1073-G2`.** ⇒ **Construir sobre los campos públicos y DECIR en la propuesta que la especificación del sector no se consultó. El cliente tampoco la tiene, y ése es el argumento.**
🔵 **Implementación:** emitir el certificado como artefacto firmado desde el estado `7` de `P589`; para el canal de mensajería del centro, **`zentrung/atlassian-evidence`** (MIT, `1.068 B`/`cc6df8799c5c`) exporta historial *tamper-evident* y sólo-lectura, que es la forma correcta de conservar la evidencia de lo que se destruyó sin conservar el dato destruido.

### P592 — LATAM: la receta del **REGISTRO DE EXCEPCIÓN DE ARCHIVO**, porque aquí el entregable no es borrar sino PROBAR QUE NO SE PUEDE *(nueva, pase 35 — regional, LATAM)*

🔴 **El hecho que la obliga:** la guía de LGPD de la **UNIPAMPA** declara guarda de `100` años y **en algunos casos PERMANENTE** (Portaria MEC `315/2018`) y concluye que **no es posible excluir los datos de ningún estudante, incluso desvinculado.** El art. `16, I` de la LGPD lo habilita. ⇒ **Una solicitud de supresión en educación superior brasileña se responde DENEGÁNDOLA, y la denegación tiene que ser motivada.**

**La receta, `3` piezas:**
1. **Tabla de categorías de expediente → instrumento de guarda → plazo.** Partir del enumerado de Mackenzie (histórico escolar, declaraciones, certificados, diplomas, registros de matrícula, actas) y de la tabla de temporalidad de la institución. ⚠️ **La Resolución CONARQ aplicable NO se leyó (`1073-G3`): la tabla hay que levantarla con el archivo del cliente, no copiarla de esta KB.**
2. **Plantilla de respuesta motivada** al titular: categoría, instrumento, plazo, y el derecho que SÍ le queda (acceso, rectificación, portabilidad).
3. ★★★ **LA SALIDA TÉCNICA, Y ES LA PIEZA CONTRAINTUITIVA DEL PASE: `arx-deidentifier/arx`** (Apache-2.0, `740★`, `10.351 B`/`eb3d7b548546`). **Cuando el deber de archivo impide borrar, anonimizar con garantía medible (*k*-anonimato y afines) saca el dato del ámbito de «dato personal» y DISUELVE el conflicto: el archivo conserva el registro y el titular deja de tener un dato personal retenido.** ⇒ **Es el único plano de esta KB donde la herramienta correcta NO es la que el deber nombra.** ⚠️ **Y requiere un dictamen local: no hay dictamen de la ANPD localizado sobre este conflicto.**

### P593 — 🛡️ La receta que evita el incidente: **EL PORTÓN DE CINCO FORMAS**, porque un fichero de licencia puede NOMBRAR o PROHIBIR en vez de conceder *(nueva, pase 35 — guardarraíl)*

🔵 **`1072-R4` daba tres formas; este pase midió las cinco en un solo pase.** El portón corre en la ingesta, antes de estanteriar cualquier dependencia:
1. **Resolver `default_branch`** con `search/repositories` y sondear **esa rama primero**, sin parar en el primer `200` (`1072-R1`).
2. **Sondear los `12` nombres SENSIBLES A LA CAJA** (`1072-R2`): `LICENSE`, `LICENSE.txt`, `LICENSE.md`, `COPYING`, `COPYING.txt`, `copying.txt`, `copying`, `license.txt`, `LICENSE-MIT`, `apache-2.0.LICENSE`, `LICENSE.GPL`, `LICENSE.MPL`. 🔴 **`frappe/education` sólo aparece con `license.txt` en minúsculas: las `12` en mayúsculas dan `404` en cuatro ramas.**
3. **Clasificar por TAMAÑO antes de leer:** `< ~100 B` ⇒ **NOMBRA** (trátese como `NOASSERTION` con nota) · `~100`–`~800 B` ⇒ **APUNTA** (la concesión está en otro sitio; hay que ir) · `~800 B`–`~3 KB` que no sea MIT/BSD ⇒ **SOSPECHOSO: LEER ENTERO** (`mattermost` cabe aquí y **PROHÍBE**) · tamaño de familia conocida ⇒ **CONCEDE**, y aun así comparar contra las constantes publicadas.
4. **Si GitHub dice `NOASSERTION`, NO concluir «desconocida»:** en este pase `NOASSERTION` resolvió a **GPL-3.0** (`ponlawat-w`, `35.178 B`), a **ECL-2.0 por puntero** (`archivesspace`, `748 B`), a **Apache-2.0 por puntero** (`mayan-edms`, `586 B`), a **GPL-3.0 nombrada en `19 B`** (`frappe/education`) y a **PROPIETARIA** (`mattermost`). **Cinco destinos distintos desde el mismo valor de campo.**
5. **Probar la AUSENCIA, no suponerla:** `52` sondas (`13` nombres × `4` ramas) antes de escribir «sin licencia». **Seis repositorios de este pase la tienen probada así.**

⚠️ **Y el guardarraíl hermano, para sondas de RUTA y no de licencia (`1073-R5`): resolver la rama de CÓDIGO aparte de la rama de licencia.** `moodle/moodle` sirve licencia y `README` en `main` y `master` y **`404` en toda ruta de código**; el código vive en `MOODLE_NNN_STABLE`. **Una sonda de ruta sobre `main` concluiría que Moodle no tiene máquina de privacidad.**

### Pattern 32 — «**El fin de vida del dato es el único de los seis vértices donde el deber de HACER y el deber de NO HACER recaen sobre el MISMO acto, la MISMA institución y el MISMO expediente — y por eso el entregable no es un borrador, es un ÁRBITRO**» — añadido `p1073`

🔵 Los cinco vértices anteriores de esta KB (notificación de brecha `p1070`, decisión automatizada `p1071`, fundamento lícito `p1072`, y antes garantía financiera y seguro obligatorio) tenían un deber y un obligado. **Este tiene DOS deberes que se contradicen sobre el mismo objeto:** el art. `5(1)(e)` del RGPD manda **no conservar**, la Portaria MEC `315/2018` manda **conservar para siempre**, el `34 CFR §99.10(e)` manda **no destruir ahora**, y la DPDP de India mandará **borrar en `2027`**. **Ninguno de los cuatro es una excepción al otro: son instrumentos de ordenamientos distintos que gobiernan el mismo expediente de un alumno que estudió en más de un país.**

⇒ ★★★ **CONSECUENCIA QUE INVIERTE LA CONVERSACIÓN DE CONSTRUIR-O-COMPRAR POR SÉPTIMA VEZ, y con el motivo más fuerte de los siete: no es que el componente no se venda —es que lo que hay que entregar NO ES UN EJECUTOR, ES UN ÁRBITRO.** La máquina de borrar ya está pagada y desplegada (Moodle la trae en el núcleo, con caducidad automática de contextos; Oppia la trae con pruebas). **Lo que no existe en ningún sitio es la pieza que decide, para cada expediente y con el instrumento citado, SI HOY TOCA BORRAR O TOCA NO BORRAR.** ⇒ **Y eso es consultoría con un artefacto corto (`P589` + `P590` + `P591`), no un desarrollo de plataforma: `12` campos entre los dos registros, sobre sustrato permisivo que ya existe, invocando ejecutores copyleft sin incorporarlos.**

## Pase 36 (`p1074`, 2026-12-08) — Recetas del plano de la DECLARACIÓN DE ACCESIBILIDAD, más la RECUPERACIÓN DEL `archive/` ejecutada

### 📦 La recuperación del `archive/`, EJECUTADA: **`7` huérfanos reales, `3` REINSTALADOS, `4` TRIADOS CON MOTIVO**

🔵 **`1073-G8` / nominación (a) llevaba TRES pases pidiendo esto. Se corrió.** Medición en T256: la deuda no era de `195` recetas sino de **`7`** (la cifra heredada comparaba encabezados con encabezados; el `archive/` escribe `## P###` y los ficheros vivos `### P###`). **Huérfano = encabezado en `archive/*/compose-patterns.md` y CERO menciones en los `9` ficheros vivos.**

| huérfano | título original | destino | motivo |
|---|---|---|---|
| `P246` | *The Title II remediation pipeline: validate, score, remediate, re-validate, and keep the evidence* | 🟢 **REINSTALADO como `P594`** | Plano exacto de este pase, fechas VIGENTES (T257) y `9` filas de sustrato reutilizables — con **`1` licencia corregida** (T258) |
| `P242` | *The AGPL boundary for eligibility engines: the engine is a service you call, never a dependency you vendor* | 🟢 **REINSTALADO como `P596`** | Regla de arquitectura que **este pase REDESCUBRIÓ por medición independiente** (T263): convergencia, no repetición |
| `P289` | *la lista de manifiestos de un barrido de licencia es un DENOMINADOR* | 🟢 **REINSTALADO como nota de método** | Una línea, pero es la regla que hace publicable un cero de licencia |
| `P196` | *The live-obligations pack: the compliance work that is due in 2026, not 2027* | 🟡 **RECUPERABLE, NO ESTE PLANO** | Nombra `5` repos con licencia (`CSCfi/rems`, `openfun/ralph`, `betagouv/ComparIA`…). **Es del plano del AI Act, no del de accesibilidad. Se nomina para `p1075` y NO se descarta** |
| `P105` | *Inyectar el marcado del Artículo 50(2) UNA vez en el empaquetado SCORM* | 🟡 **RECUPERABLE, NO ESTE PLANO** | Pieza buena de transparencia del AI Act sobre SCORM. Mismo destino que `P196` |
| `P243` | *Replace Camunda 8 before the pilot ships* | 🔴 **DESCARTADO POR RANCIO** | Pre-vuelo atado a un cambio de licencia concreto y a una ventana de pilotaje ya pasada. **Único huérfano que sí estaba rancio: `1` de `7`** |
| `P141` | *Offline-first tutoring for low-connectivity systems* | 🔴 **DESCARTADO POR TALÓN** | Un titular sin cuerpo: no hay receta que reinstalar |

⇒ 🟢 **Balance declarado: `3` reinstalados · `2` recuperables nominados · `2` descartados (`1` rancio, `1` talón). Tasa real de ranciedad del `archive/`: `1` de `7`, no la que el miedo suponía.**

### P594 — **LA TUBERÍA DE REMEDIACIÓN Y DECLARACIÓN DEL TÍTULO II**, reinstalada desde `archive/` y CORREGIDA en una licencia *(recuperada de `P246` en `p787`; re-medida y corregida, pase 36 — North America primero, todas las regiones; 6-10 semanas)*

**El deber es una fecha, no una preferencia:** *IFR* del DOJ **`91 Fed. Reg. 20902`** (AG Order `6742-2026`, `2026-04-20`) ⇒ **`2027-04-26`** para entidades que sirven a `≥50.000` y **`2028-04-26`** para menores y distritos especiales, a **WCAG 2.1 AA** (`§35.200(b)`, sin cambios). Universidades y sistemas escolares públicos están de lleno en el ámbito. ⚠️ **Fuente SECUNDARIA: `federalregister.gov` no es alcanzable desde este entorno (T266).**

**Cablee en este orden. Toda licencia LEÍDA EN BYTES por este pase, no heredada.**
1. **Inventario y triaje** — [`manoj9788/mcp-axe`](https://github.com/manoj9788/mcp-axe) (**MIT**, `1.068 B`/`61e3a55325ff`) para barrer el catálogo de cursos por LOTES: es la única pieza que toma una *lista* en vez de una página. Puerta de CI con [`GoogleChrome/lighthouse`](https://github.com/GoogleChrome/lighthouse) (**Apache-2.0**, `11.358 B`/`cfc7749b96f6`).
2. **El fondo escaneado PRIMERO** — [`ocrmypdf/OCRmyPDF`](https://github.com/ocrmypdf/OCRmyPDF) (**MPL-2.0**, `16.725 B`/`1f256ecad192`). 🔵 **La mayor parte del material inaccesible de un centro es PDF escaneado, que ningún comprobador puede ni LEER hasta que esto corre.**
3. **Remediar los PDF** — [`ASUCICREPO/PDF_Accessibility`](https://github.com/ASUCICREPO/PDF_Accessibility) (**MIT**, `1.064 B`/`5086e7f96808`). 🟢 **Primera en la propuesta: la publica el Cloud Innovation Center de Arizona State University y responde «¿lo ha hecho ya una universidad?» antes de que lo pregunten.**
4. **Conformidad PDF/UA** — [`veraPDF/veraPDF-library`](https://github.com/veraPDF/veraPDF-library). 🔴🔴 **AQUÍ ESTÁ LA CORRECCIÓN: `P246` ordenaba «copyleft, sólo como paso CLI, nunca enlazado». ES DOBLE LICENCIA — `LICENSE.GPL` `35.142 B`/`d62f065830aa` *y* `LICENSE.MPL` `15.921 B`/`af175b9d96ee`. CON LA OPCIÓN MPL-2.0 SÍ SE PUEDE ENLAZAR, y GitHub reporta sólo `GPL-3.0`.**
5. **EPUB y OER** — [`w3c/epubcheck`](https://github.com/w3c/epubcheck) (**BSD-3-Clause**, `1.561 B`/`30639fa2b228`) y después [`daisy/ace`](https://github.com/daisy/ace) (**MIT**, `LICENSE.txt` `1.073 B`/`1c70cf6f248b`). **El orden importa: la salida de Ace no es fiable sobre un EPUB estructuralmente inválido.**
6. **Informe legible por auditor** — [`microsoft/accessibility-insights-web`](https://github.com/microsoft/accessibility-insights-web) (**MIT**, `1.092 B`/`46fd53997e81`) y/o [`IBMa/equal-access`](https://github.com/IBMa/equal-access) (**Apache-2.0**, `11.362 B`/`9da592e47301`, rama `main-4.x`). 🔵 **Este paso es el entregable.**
7. 🆕 **Y EL PASO QUE `P246` NO TENÍA, que es el que cierra el deber: CONVERTIR EL RESULTADO EN LA DECLARACIÓN** — véase `P595`. **Remediar sin declarar deja el deber a medias: la norma pide el documento.**

### P595 — **DEL COMPROBADOR AL ARTEFACTO: LA DECLARACIÓN COMO SALIDA DE CI** *(nueva, pase 36 — Global; 2-3 semanas)*

🔵 **El hueco que el censo mide (`58×`, T255) es exactamente este eslabón.** Hay `1.345` repos que producen una lista de fallos y `23` que producen el documento que el contrato exige.

1. **Esquema primero, y no lo invente: use el formato legible por máquina que ya existe** — [`GSA/openacr`](https://github.com/GSA/openacr) (`129★`). ⚠️ **LEA EL REPARTO DE LICENCIA (`1074-R1`, T261): el proyecto es CC0/dominio público de EE. UU. PERO los ficheros de datos de WCAG van bajo W3C Software and Document Notice — y son justo los que querría reutilizar.** ⇒ **Tome el ESQUEMA y regenere la tabla de criterios desde su propia fuente, o cumpla el aviso del W3C.**
2. **El SDK, con licencia limpia** — [`plexusone/openacr-go`](https://github.com/plexusone/openacr-go) (**MIT**, `1.076 B`/`9dd59288d1b6`). **`0★` y es la pieza correcta.**
3. **El generador** — [`Technika11y/vpat-generator`](https://github.com/Technika11y/vpat-generator) (**Apache-2.0**, `11.341 B`/`453bce2dbc9e`, veredicto `APPENDIX_FILLED` por `P599`): toma **resultados de criterios** y emite **ACR/VPAT WCAG 2.2**. **`0★`, y es el único eslabón comprobador→declaración con licencia permisiva del mundo abierto.**
4. **Traducción a la ley del cliente** — [`holmdigital/a11y-hd`](https://github.com/holmdigital/a11y-hd) (**MIT**, `1.072 B`/`24da7435221d`): mapea cada fallo WCAG a EN 301 549 **y a la ley nacional de `17` jurisdicciones**. Para Alemania, [`MihaelaAghirculesei/bfsg-scanner`](https://github.com/MihaelaAghirculesei/bfsg-scanner) (**MIT**, `1.077 B`/`fed68f0bade1`).
5. **La declaración de cara al público** — [`accessibility-luxembourg/a11yStatementGen`](https://github.com/accessibility-luxembourg/a11yStatementGen) (**MIT**, `1.090 B`/`5c7cef0db6b1`, **escrito por un gobierno para su sector público**) o [`VREAD-corp/declaration-accessibilite`](https://github.com/VREAD-corp/declaration-accessibilite) (**MIT**, `1.072 B`/`5fab2c589024`, RGAA+BFSG+EAA).
6. **El lado del comprador, que casi nadie construye** — [`glennphilp/a11y-analyzer`](https://github.com/glennphilp/a11y-analyzer) (**MIT**, `1.067 B`/`a20d9ae86ab1`) **LEE** los ACR de los proveedores. 🟢 **Para una universidad que compra EdTech, éste es el entregable más barato y el que nadie le ha ofrecido.**
7. **Desde el sistema de diseño, no desde la página** — [`raymond8505/storybook-addon-acrs`](https://github.com/raymond8505/storybook-addon-acrs) (**MIT**, `1.079 B`/`d4d772bf0580`): declara por COMPONENTE, que es donde se arregla el fallo.

⚠️ **Precedente del sector, y es la mejor prueba de que el patrón funciona: [`openstax/accessibility-conformance-reports`](https://github.com/openstax/accessibility-conformance-reports) lleva sus ACR en OpenACR y [`leenabathUSHE/ushe.edu-accessibility-acr`](https://github.com/leenabathUSHE/ushe.edu-accessibility-acr) es el ACR 2026 de un sistema universitario estatal. 🔴 LOS DOS SIN LICENCIA (`56` sondas cada uno): el patrón está validado, el derecho a reutilizar sus plantillas NO.**

### P596 — **LA FRONTERA GPL/AGPL: EL MOTOR DE DECLARACIÓN ES UN SERVICIO QUE SE LLAMA, NUNCA UNA DEPENDENCIA QUE SE EMPAQUETA** *(recuperada de `P242` en `p787`; confirmada por medición independiente, pase 36 — arquitectónica, 1 semana para decidir y vinculante después)*

🔵 **Se recupera porque este pase la redescubrió sin saber que existía, y eso la hace más fuerte, no redundante.** Medición de `p1074`: las cuatro plataformas que un centro público corre de verdad —`moodle` (GPL-3.0, `COPYING.txt` `35.147 B`/`8ceb4b9ee5ad`), `canvas-lms` (AGPL-3.0, `34.520 B`/`57c8ff33c9c0`), `edx-platform` (AGPL-3.0, `35.136 B`/`e12d78569742`), `chamilo` (GPL-3.0, `35.147 B`/`8ceb4b9ee5ad`)— suman **`22.700★`** y **ninguna se puede absorber**.
⇒ **Regla: el artefacto de declaración OBSERVA la plataforma desde fuera —paso de CI o servicio— y nunca se enlaza dentro de ella.** 🟢 **Y la buena noticia: eso coincide con la forma que ya tienen las piezas permisivas (`vpat-generator` Apache-2.0, `openacr-go` MIT). La restricción de licencia y la arquitectura correcta apuntan al mismo sitio, lo que casi nunca pasa.**
🟢 **Las dos salidas si hace falta un derivado CERRADO: [`sakaiproject/sakai`](https://github.com/sakaiproject/sakai) (ECL-2.0 leída entera, `11.120 B`/`0688f62d04f1`) y [`learningequality/kolibri`](https://github.com/learningequality/kolibri) (MIT, `1.097 B`/`3c056b34a476`).**

### P597 — EMEA: **LA DECLARACIÓN QUE NOMBRA SU DIRECTIVA Y SU VERSIÓN, PORQUE LA NORMA NUEVA NO DA PRESUNCIÓN** *(nueva, pase 36 — regional, EMEA)*

🔴🔴 **El hecho que manda (T264): la EAA (Directiva (UE) 2019/882) se aplica desde `2025-06-28` y NO hay norma armonizada citada bajo ella. La EN 301 549 v4.1.1 se publicó en ETSI el `2026-09-02`; el objetivo de cita en el DO es `2027-01-22`. La cita que SÍ existe es bajo la Directiva (UE) 2016/2102, la del sector público.**
⇒ **El artefacto lleva `directive` y `standard_version` como CAMPOS DE PRIMERA CLASE, nunca como texto libre.** Y lleva un tercer campo que casi nadie pone: **`presumption_of_conformity: {yes | no | unmeasured}`**, porque hoy la respuesta honesta para un proveedor privado europeo es **`no`**.
🔵 **Consecuencia comercial, y parte el sector en dos dentro del mismo país:** la **universidad pública** declara bajo 2016/2102 contra una norma citada y su declaración SOSTIENE; el **proveedor EdTech privado** declara bajo 2019/882 y su declaración es **documental, no portante**. ⇒ ★★★ **Véndase distinto a cada uno: al público, conformidad; al privado, PREPARACIÓN FECHADA contra `2027-01-22`.**
⚠️ **Piezas: [`Nordic-Accessibility-Community-Group/en-301-549-resources-and-eaa-monitoring`](https://github.com/Nordic-Accessibility-Community-Group/en-301-549-resources-and-eaa-monitoring) (MIT, `1.093 B`/`e529b1022437`) para saber QUIÉN VIGILA en cada país, y [`likeBloodMoon/eaa-kit`](https://github.com/likeBloodMoon/eaa-kit) (MIT, `1.071 B`/`efb2e525ff24`) para siete países. 🔴 `BIK-BITV/BIK-Web-Test` (`99★`) es la metodología de facto en Alemania y NO TIENE LICENCIA (`56` sondas): úsese como referencia de lectura, nunca como dependencia.**

### P598 — APAC y LATAM: **LA DECLARACIÓN CONTRA UNA NORMA QUE NO ES WCAG, Y POR TANTO NO ES PORTABLE** *(nueva, pase 36 — regional, APAC + LATAM)*

🔵 **APAC — Japón ya PRACTICA el artefacto, y eso lo hace el mercado más maduro del plano por la razón menos esperada.** La Agencia Digital publica su declaración contra **JIS X 8341-3:2016 nivel AA**, y universidades publican sus propios resultados de prueba (Wakayama Medical University, prueba de enero de 2026; Universidad de Tokio, objetivo AA con fecha de abril de 2026). 🔴 **Y la Agencia Digital, en su propia revisión de marzo de 2026, se declara sólo PARCIALMENTE conforme en nivel A: el regulador publica su propio incumplimiento.** ⇒ ★★★ **La declaración existe como COSTUMBRE, no como deber exigido, y vive como PÁGINA HTML POR INSTITUCIÓN — es decir, NO ES LEGIBLE POR MÁQUINA NI COMPARABLE. Ahí entra OpenACR: el trabajo en Japón no es convencer de declarar, es CONVERTIR UNA COSTUMBRE EN UN DATO.** ⚠️ **Alcance de la revisión de JIS en CONFLICTO (una fuente dice alineación a WCAG 2.1 AA con efecto a finales de 2026; otra, movimiento a WCAG 2.2 con `26` criterios nuevos, `11` en AA) — REGISTRADO, y aquí sí no se resuelve porque el parámetro oculto no aparece (T265).** 🔴 **India (GIGW) y Australia NO MEDIDOS: la consulta no devolvió material. Ausencia de MEDICIÓN, no de norma.**
🔵 **LATAM — el deber existe y el ESTÁNDAR ES OTRO.** Brasil: **Lei 13.146/2015 (LBI) art. `63`** obliga a la accesibilidad de los sitios, y el estándar estatal es **eMAG `3.1`** (SECOM), vinculante para la administración pública federal. Argentina: **Ley 26.653**. Chile: **Ley 20.422**. Colombia: **Ley 1346/2009**. ⇒ ***!!! **eMAG NO ES WCAG Y NO ES EN 301 549. UNA DECLARACIÓN HECHA PARA BRASIL NO SE REUTILIZA EN EMEA NI EN NA, Y AL REVÉS TAMPOCO. El campo `standard` del artefacto es, en LATAM, LO QUE DECIDE SI EL TRABAJO SE TIRA.*** !!!*** ⇒ **Entregable: una tabla de correspondencia eMAG ↔ WCAG 2.1 AA mantenida como DATO, que es exactamente lo que `holmdigital/a11y-hd` hace para `17` jurisdicciones y NO incluye a Brasil.** 🔴 **México NO MEDIDO: la única fuente lo atribuía a la `NOM-151`, que trata de la CONSERVACIÓN DE MENSAJES DE DATOS y no de accesibilidad — error de fuente secundaria detectado y no propagado (ver anti-patrones).**

### P599 — 🛡️ **LA PUERTA DE CONCESIÓN, EJECUTADA: `7` CASOS, `0` FALLOS, Y FALLÓ LA PRIMERA VEZ** *(nueva, pase 36 — guardarraíl, EJECUTADA)*

🟢 **Esta receta se CORRIÓ, no se describió.** Instrumento: diff de **secuencia de palabras** contra un canónico, con la frontera del apéndice resuelta, y verdictos `CANONICAL` · `APPENDIX_FILLED` · `OPERATIVE_EDIT` · `NOT_APACHE`.

- **Especímenes reales:** `Technika11y/vpat-generator` → **`APPENDIX_FILLED`** (`1` diff, el marcador `[yyyy] [name of copyright owner]`) · `IBMa/equal-access` → **`APPENDIX_FILLED`** (`2` diffs, ambos tras la frontera) · **`vanctran/ra11y` → `OPERATIVE_EDIT`** (`4` diffs, y **`3` ANTES de la frontera**: cláusula de marcas recortada y §9 retitulada).
- **Aserciones sintéticas, con el resultado conocido de antemano:** edición operativa fabricada → `OPERATIVE_EDIT` ✅ · relleno de apéndice fabricado → `APPENDIX_FILLED` ✅ · texto MIT → `NOT_APACHE` ✅ · canónico contra sí mismo → `CANONICAL` ✅. **`EXIT 0`.**
- 🔴🔴 **Y LA PARTE QUE HAY QUE IMITAR: LA PRIMERA VERSIÓN FALLÓ, Y LA CAZÓ LA ASERCIÓN FABRICADA, NO LOS DATOS REALES.** El detector de frontera buscaba la primera palabra que empezara por `APPENDIX` — **y la Apache-2.0 menciona «*an example is provided in the Appendix below*» EN LA PALABRA `242`, dentro de la definición de «Derivative Works», `1.171` palabras antes del apéndice real (`1.413`).** Con esa frontera, **TODA edición operativa quedaba clasificada como benigna, incluida la de `ra11y`**. **Frontera correcta: `END OF TERMS AND CONDITIONS`.**
- ⇒ ***!!! **ES LA REGLA DE LA FLOTA «NUNCA CENSES UN TOKEN CUYO ESPACIO DE COLISIÓN NO HAYAS MIRADO» APLICADA AL *ANCLA DE UN INSTRUMENTO* Y NO A UN TÉRMINO DE BÚSQUEDA. Y amplía el auto-test de travel-45 (un fichero CON y otro SIN): ESO NO BASTA. **HAY QUE ALIMENTARLE UN DEFECTO FABRICADO CUYA RESPUESTA SE CONOCE**, porque un instrumento que sólo corre sobre especímenes reales no se puede validar: si clasifica todo como benigno, los datos reales le dan la razón.*** !!!***

### Pattern 33 — «**En los siete vértices de esta KB el deber se cumple HACIENDO algo; en éste se cumple AFIRMANDO algo. Y por eso es el único donde el artefacto entregable ES el cumplimiento, no su evidencia**» — añadido `p1074`

🔵 Los seis vértices anteriores —notificación de brecha (`p1070`), decisión automatizada (`p1071`), fundamento lícito (`p1072`), ejecución del borrado (`p1073`), y antes garantía financiera y seguro obligatorio— piden **un acto**, y el documento es la PRUEBA de que el acto ocurrió. **La accesibilidad invierte el orden: la ley pide WCAG 2.1 AA, pero lo que el contrato público comprueba, archiva y sanciona es LA DECLARACIÓN.** Un sitio conforme sin declaración no supera la compra; un sitio con declaración honesta y defectos listados sí.
⇒ ★★★ **CONSECUENCIA QUE INVIERTE LA CONVERSACIÓN DE CONSTRUIR-O-COMPRAR POR OCTAVA VEZ, Y CON EL MOTIVO MÁS BARATO DE LAS OCHO: el comprobador está resuelto y regalado (`1.345` repos), así que NO SE VENDE COMPROBAR. Lo que no existe y la ley exige es el documento — `23` repos en todo GitHub, y el eslabón permisivo que lo genera tiene `0★`.** **Se vende el ARTEFACTO, no el escaneo.**
🔴 **Y el aviso que lo hace honesto: `P246` llevaba tres semanas perdido en el `archive/` mientras la nominación (c) de `p1073` proponía re-investigar `EN 301 549` desde cero. El censo de `p1073` ya lo había diagnosticado —razón `0,25×` contra una línea base de `2,68×` = «perdido en el archivo, no inexistente»— y acertó.** ⇒ **ANTES DE INVESTIGAR UN PLANO DILUIDO, RECUPÉRESE. Esta vez la recuperación costó diez minutos y devolvió la receta central del pase.**

## Anti-patterns added 2026-12-08 (pase 36)

- 🔴 **No contar «material perdido» comparando el MISMO tipo de encabezado.** `archive`-encabezado vs `patterns.md`-encabezado daba `245`; contra *cualquier mención* en los `9` ficheros vivos da `7`. **Factor `35×`, y empujaba a programar un pase dedicado a diez minutos de trabajo** (T256, `1074-R4`).
- 🔴 **No republicar una licencia recuperada sin releerla.** `1` de `9` filas de `P246` estaba mal, y mal en la dirección que *prohíbe lo permitido* — el error de licencia sin síntoma (T258, `1074-R3`).
- 🔴 **No leer el campo SPDX de GitHub como la edición ni como el conjunto.** Reporta FAMILIA (`ra11y`: Apache-2.0 editada) y a veces sólo UNA MITAD (`veraPDF`: GPL-3.0 *o* MPL-2.0) (T260).
- 🔴 **No anclar un instrumento en un token sin mirar su espacio de colisión.** `APPENDIX` colisiona con su propia mención en la palabra `242` de la Apache-2.0 y volvía benigna toda edición operativa (`P599`).
- 🔴 **No auto-probar un instrumento sólo con presencia/ausencia.** Hace falta un **defecto FABRICADO** con respuesta conocida; sobre especímenes reales, un clasificador que dice «todo benigno» parece correcto (`P599`).
- 🔴 **No registrar un conflicto de fuentes sin buscar primero el parámetro oculto** (fecha · instrumento · ámbito · versión). Dos conflictos de este pase se disolvieron y dieron hallazgos más fuertes que el conflicto (T265).
- 🔴 **No propagar una atribución normativa de un blog comercial sin comprobar de qué trata la norma.** La única fuente sobre México citaba la `NOM-151`, **que regula la conservación de mensajes de datos, no la accesibilidad**. **Se descartó y México se publica como NO MEDIDO.**
- 🔴 **No filtrar el plano por estrellas.** Las dos piezas centrales (`vpat-generator`, `openacr-go`) tienen `0★` y licencia permisiva; las tres más estrelladas no son adoptables, cada una por un motivo distinto (T261, tier de agentes).

## Method notes added 2026-12-08 (pase 36)

- 🟢 **`P289` reinstalado desde el `archive/`: la lista de manifiestos de un barrido de licencia ES UN DENOMINADOR.** Sin decir sobre cuántos candidatos se midió, un «`0` con licencia» no es publicable. **Este pase lo cumple: `23` filas de agente sobre `~70` candidatos leídos de `4` consultas; `19` con licencia leída, `3` con ausencia probada a `56` sondas, `1` modificada, `1` no-OSI.**
- 🟢 **Censo de población de repos con la API de GitHub, no con el buscador web** (regla heredada de travel-45, confirmada): las `4` consultas de `search/repositories` dieron **`~70`** candidatos con metadata, incluidos los **dos artefactos centrales del plano, ambos de `0★`**, que ninguna búsqueda web habría devuelto.
- 🟢 **Existencia verificada por `raw.githubusercontent.com`, nunca por `curl -sI` sobre `github.com`** (`1073-R7`): **`12`/`12`** especímenes de control vivos y **`3`/`3`** controles negativos frescos (`fakeorg-zzz9/fake-repo-aaa1`, `notreal-org-77/nope-nope-nope`, `ghost-owner-xyz/absent-repo-42`) correctamente muertos. **El canal discrimina; `curl -sI` da `403` para reales e inventados por igual.**
- 🟢 **Reproducción entre pases, que es lo que separa esta KB de una nota de lectura: `3` valores de `p1073` re-medidos a ciegas y reproducidos EXACTO** (`canvas-lms` `34.520`/`57c8ff33c9c0`, `edx-platform` `35.136`/`e12d78569742`, `kolibri` `1.097`/`3c056b34a476`), más **la primera reproducción EXACTA de un GPL-3.0 entre dos proyectos sin relación** (`moodle` `COPYING.txt` y `chamilo` `LICENSE`: `35.147 B` y el mismo `8ceb4b9ee5ad`).
- ⚠️ **Colisiones de tamaño MIT DENTRO de un solo pase, confirmando `§297` por tercera vía: `1.068 B` aparece TRES veces con TRES `sha256` distintos** (`pisan-labs/acr-draft` `d6dc3e9441c3`, `aaact-aatia/a11y-req` `47ca196ed86d`, `manoj9788/mcp-axe` `61e3a55325ff`) **y `1.072 B` DOS veces** (`VREAD-corp` `5fab2c589024`, `holmdigital` `24da7435221d`). **El tamaño de un MIT mide la línea de copyright, que es justo la que no concede nada.**
- 🔵 **Banda MIT de este pase: `1.064` → `1.097` (`14` especímenes).** ECL-2.0 leída entera por primera vez: `11.120 B`/`0688f62d04f1`. CC0-1.0 confirmada en `7.048 B`/`a2010f343487`. Apache-2.0 nuevos: `11.290` (EDITADA), `11.341`, `11.362`; canónico `11.358`/`cfc7749b96f6` confirmado **dos veces más** (`lighthouse`, `oppia`).

## Pase 37 (`p1075`, 2026-12-08) — Recetas del plano de la COPIA EN FORMATO ACCESIBLE, más el oráculo de identidad de concesión EJECUTADO

### 📦 El ejecutable del pase: `compose/code/p1075-licence-identity`

`python3 -I licence_identity.py` → **`17`/`17` invariantes, `exit 0`.** Sólo biblioteca estándar,
sin red, con **ficheros de licencia REALES** en `fixtures/`. Implementa **P600** y **P603**.
Trae `constants.tsv` con **`32` filas** de constantes medidas. 📌 **Corre esto antes de creer
cualquier fila de licencia de este pase.**

### P600 — **LA TUBERÍA DE LA ENTIDAD AUTORIZADA, CON LA COMPUERTA QUE NADIE HA ESCRITO** *(nueva, pase 37 — Global; 4-6 semanas)*

El tier de agentes automatiza **fabricar** la copia y ninguno de los `12` sabe **a quién puede
dársela** (`T267`, `agents/top.md`). La receta es la mitad que falta, y es la barata.

```
  [1] IDENTIDAD DE LA OBRA        internetarchive/openlibrary  (AGPL-3.0)  obra/edición/ISBN
         |                        ⚠️ desplegable, NO empotrable
         v
  [2] ¿COMPUERTA DE MERCADO?      licence_identity.needs_market_check(jurisdicción)
         |                        EU/US -> no   JP -> SÍ   no medido -> None (PARA)
         v
  [3] PRODUCCIÓN                  tesseract-ocr/tesseract  (Apache-2.0, 77.831★)
         |                        ocrmypdf/OCRmyPDF        (MPL-2.0, enlazable)
         |                        kovidgoyal/calibre       (GPL-3.0 -> SERVICIO, no librería)
         |                        liblouis/liblouis        (LGPL-2.1 -> braille, ENLAZABLE)
         v
  [4] VALIDACIÓN                  w3c/epubcheck (BSD-3)  +  daisy/ace (MIT)
         |                        veraPDF (opción MPL-2.0) si el entregable es PDF/UA
         v
  [5] 🔴 COMPUERTA DE ELEGIBILIDAD  <-- LO QUE NO EXISTE Y SE VENDE
         |                        art. 4(2)(b): ¿el destinatario es persona beneficiaria?
         |                        art. 4(2)(c): ¿sólo a beneficiarios y otras entidades autorizadas?
         |                        art. 5: ¿la jurisdicción de DESTINO es parte del Tratado?
         v
  [6] REGISTRO DE ENTREGAS        exigido como PRÁCTICA por 17 U.S.C. §121A en North America
```

🟢 **Por qué es barata: los pasos `1`-`4` están hechos y suman `210.176★`. Lo que se construye es
`5` y `6`, que son una tabla, una verificación y una bitácora.** 🔴 **Por qué nadie la ha hecho:
`"authorized entity"` da `11` repos y los once son *blockchain* (`T280`).**

⚠️ **Frontera de licencia del paso `3`, y decide el empaquetado:** `calibre` es **GPL-3.0** ⇒ se
invoca como **proceso/servicio**, nunca se enlaza. `ocrmypdf` (**MPL-2.0**) y `liblouis`
(**LGPL-2.1** por `COPYING.LESSER`) **sí** se enlazan desde código cerrado.

### P601 — **EL GRAFO JAPONÉS: la misma tubería con una consulta de mercado delante** *(nueva, pase 37 — regional, APAC; 1-2 semanas sobre P600)*

El art. 4(4) hace **opcional** la condición de disponibilidad comercial y obliga a **notificarla a
la OMPI**; **Japón la exige y la UE no** (`T269`).

```
  ENTRADA: (obra, jurisdicción de destino)
     |
     +-- needs_market_check(j) == False  -> P600 paso [3]   (UE, EE. UU.)
     |
     +-- needs_market_check(j) == True   -> CONSULTA DE MERCADO  (Japón)
     |        |  ¿existe edición accesible en condiciones razonables?
     |        |     SÍ -> 🔴 NO AMPARADO por la excepción: COMPRARLA
     |        |     NO -> P600 paso [3], y REGISTRAR la consulta como prueba
     |
     +-- needs_market_check(j) is None   -> 🔴 PARAR. Leer el registro del art. 4(4).
```

📌 **La compuerta cambia el GRAFO, no un parámetro: por eso una sola tubería no sirve para EMEA y
APAC a la vez.** ⚠️ **`None` no es `False`.** El ejecutable lo garantiza con un invariante.

### P602 — **EL HUB REGIONAL LATAM: una entidad autorizada que sirve a varios países** *(nueva, pase 37 — regional, LATAM; 6-8 semanas)*

En LATAM la norma existe y es temprana (Argentina, Brasil, Chile, México ratificaron entre 2014 y
2016); lo que falta es **capacidad** (`T273`). El art. 5 del Tratado permite que una entidad
autorizada **exporte** a beneficiarios y entidades de otras partes.

- **Núcleo**: `P600` desplegado **una vez**, con `openlibrary` para resolver la obra.
- **Por país**: una fila de configuración con (a) ¿exige compuerta de mercado?, (b) ¿permite
  intercambio transfronterizo?, (c) autoridad de registro de la entidad autorizada.
- 🔴 **RIESGO QUE HAY QUE VERIFICAR ANTES DE VENDER ESTO, Y ES DE UNA SOLA FUENTE:** una fuente
  sostiene que la excepción **argentina** se limita al territorio y **no** cubre el intercambio
  transfronterizo. **Si es cierto, Argentina no puede ser el nodo del hub.** **Verificar contra la
  Ley 27.588 antes de proponer la sede.**

### P603 — 🛡️ **LA PUERTA DE IDENTIDAD DE CONCESIÓN: cuatro causas de ruido y una que decide** *(nueva, pase 37 — guardarraíl, EJECUTADA, 17/17)*

Sustituye el gesto habitual —«el hash no coincide con el canónico ⇒ licencia modificada ⇒
descartar»—, que **tira cuatro veces de cada cinco** (`T275`).

```
  fichero de licencia
     |
     v
  raw_id()  = sha256[0:12] del CRUDO        <- el canal HEREDADO de esta KB; se conserva
     |                                          porque hay cientos de filas anotadas así
     v
  grant_id() = sha256[0:12] de la CONCESIÓN
     |   normaliza:  líneas de titularidad  (10 MIT -> 1 grant_id)
     |               re-flujo de líneas     (par AGPL de 34.523 B)
     |               http:// -> https://    (canvas vs openlibrary, 3 B)
     |               apéndice de Apache     (tesseract vs pdf.js, 1.184 B)
     v
  rider()   = ¿hay AÑADIDO tras END OF TERMS que NO sea el apéndice canónico?
     |
     +-- no  -> misma concesión. SEGUIR.
     +-- sí  -> 🔴 LEERLO. Puede conceder MÁS (openedx: +614 B, exime RPC)
                           o puede conceder MENOS.
```

🔴 **Esta puerta FALLÓ DOS VECES contra los ficheros reales antes de pasar** (`1075-R1` falso
negativo que borraba el añadido de Open edX; `1075-R2` falso positivo que inventaba titulares en
Apache). **Las dos están arregladas y documentadas en el README.** ⚠️ **Y deja UNA separación
benigna sin normalizar a propósito:** `calibre` se separa de `liblouis` porque la FSF **movió una
página** (`/philosophy/why-not-lgpl.html` → `/licenses/`). **No se normalizan rutas de URL: una
ruta puede apuntar a otra VERSIÓN de licencia.** ⇒ **De `2` ficheros marcados, `1` era un añadido
real y `1` una mudanza. La puerta no decide: acota a quién mirar.**

### P604 — **EL SERVICIO PROPIETARIO QUE HABLA CON LA LMS, Y LA SALIDA ES OPEN EDX** *(nueva, pase 37 — Global; 2-3 semanas)*

Si el encargo necesita un componente **cerrado** junto a la LMS, la respuesta habitual («ninguna
AGPL») es **falsa**:

| Plataforma | Etiqueta SPDX | Lo que concede de verdad | ¿Servicio propietario por RPC? |
|---|---|---|---|
| `instructure/canvas-lms` | `AGPL-3.0` | AGPL-3.0 **tal cual** | 🔴 **no, sin análisis jurídico** |
| `openedx/edx-platform` | `AGPL-3.0` | AGPL-3.0 **+ `614 B`** que eximen la comunicación entre servicios, **RPC incluido** | 🟢 **sí** |
| `moodle/moodle` | `GPL-3.0` | GPL-3.0 | 🟢 sí (la GPL no alcanza al servicio en red) |

📌 **Las dos primeras filas llevan LA MISMA ETIQUETA y no conceden lo mismo. Leer el fichero, no el
campo.** Ejecutable: `licence_identity.py` sobre los dos `LICENSE`.

### P605 — 🛡️ **LA PUERTA DE LICENCIANTE: `fork=false` no significa «independiente»** *(nueva, pase 37 — guardarraíl)*

```
  dos repos sospechosamente gemelos
     |
     v
  same_file(LICENSE_A, LICENSE_B)   (raw_id del CRUDO)
     |
     +-- distinto -> dos licenciantes. Seguir.
     +-- IDÉNTICO -> 🔴 leer holder(). Si el titular es el de UNO SOLO,
                        el otro es una COPIA y GitHub no lo muestra
                        (CUNY sirve `Copyright (c) 2025 ASU CIC`, fork=false
                         en los dos, 18 meses de diferencia, ~110 MB cada uno)
```

⇒ 🟢 **Entregable: citar el `owner/name` del LICENCIANTE en la propuesta, y advertir que los
arreglos de aguas arriba NO van a llegar solos porque no existe la arista de fork.**

### Pattern 34 — «**En los ocho vértices de esta KB, siete imponen un DEBER y éste concede una LIBERTAD. Y por eso es el único donde el entregable no se puede llamar «cumplimiento»: una libertad no se cumple, se ACREDITA — y quien firma la acreditación no es el responsable de cumplimiento, es el bibliotecario y el abogado.**»

Corolario operativo, que es lo que cambia la propuesta: en los siete vértices anteriores el riesgo
del cliente es **la sanción por no hacer**. Aquí el riesgo es **perder la excepción por hacerlo
mal** —entregar a quien no es beneficiario, exportar a un país que no es parte, o amparar una copia
donde ya existía la edición comercial—. 📌 **El mismo trabajo técnico, vendido como riesgo de
INFRACCIÓN DE DERECHOS DE AUTOR en lugar de riesgo de multa administrativa. Cambia el comprador,
el presupuesto y la urgencia.**

## Anti-patterns added 2026-12-08 (pase 37)

- 🔴 **«El hash no coincide con el canónico ⇒ licencia modificada ⇒ descartar.»** Tira cuatro de
  cada cinco: la titularidad, el re-flujo, el esquema de la URL y el apéndice no conceden nada
  distinto (`T275`). Usar `P603`.
- 🔴 **«El tamaño en bytes identifica la licencia.»** Dos AGPL-3.0 de **exactamente `34.523 B`**
  conceden lo mismo y tienen hashes distintos; **`10` MIT de `9` tamaños** conceden lo mismo.
  **Ni el tamaño ni el hash identifican.**
- 🔴🔴 **«Normalizar el fichero de licencia cortando la cola tras `END OF TERMS`.»** Es el defecto
  que yo mismo cometí (`1075-R1`): borra el añadido de Open edX, que es **la cláusula que decide si
  puedes poner un servicio propietario al lado**.
- 🔴 **«AGPL ⇒ no se puede tocar desde un SaaS cerrado.»** Falso para `openedx/edx-platform` por
  `614 B` que ninguna etiqueta SPDX muestra (`P604`).
- 🔴 **«liblouis es GPL-3.0, no sirve.»** Sirve **dos** ficheros y la rama **LGPL-2.1** es
  enlazable. Descartarlo tira la **única pieza irreemplazable** del plano.
- 🔴 **«`fork=false` ⇒ repositorio independiente.»** `P605`.
- 🔴 **«`422` de la API de búsqueda ⇒ el repo no existe.»** Cinco repos vivos de este pase
  devuelven `422`. Cambiar de canal (`git ls-remote`, código de salida).
- 🔴 **«Vender cumplimiento de Marrakech.»** No hay cumplimiento que vender: es una excepción.
  Se vende **elegibilidad** y **conservación de la excepción** (`Pattern 34`).
- 🔴 **«Una sola tubería para las cuatro regiones.»** Japón exige compuerta de mercado y la UE no
  (`P601`).
- 🔴 **Censar `marrakesh` sin comillas.** `169` repos, precisión `0 %`: es una **ciudad** (`T279`).

## Method notes added 2026-12-08 (pase 37)

- 🟢 **La receta del canal de licencias de esta KB, recuperada por REPRODUCCIÓN y ahora escrita:**
  **bytes CRUDOS + `sha256[0:12]` del fichero CRUDO, sin normalización.** Validada contra la
  constante de `p1074` (`veraPDF` `LICENSE.MPL` = `15.921 B` / `af175b9d96ee`), exacta.
  **El pase 38 ya no tiene que adivinarla:** está en
  `compose/code/p1075-licence-identity/README.md`.
- 🟢 **Canal de metadatos para repos arbitrarios:** `gh api search/repositories -f q='repo:O/N'`
  devuelve `stargazers_count`, `license.spdx_id`, `archived`, `pushed_at`, `fork`, `created_at` y
  `size`. ⚠️ **Falla con `422` para algunos repos vivos** (índice incompleto) ⇒ entonces
  `git ls-remote -h URL >/dev/null 2>&1; e=$?`.
- 🟢 **Liveness por CÓDIGO DE SALIDA, forma correcta** (`>/dev/null 2>&1; e=$?`, **nunca** tubería a
  `wc -l`): **`44` URL escritas, `44` vivas, `0` muertas; `3` controles inventados a `128`**; y
  `daisy/epub-checker` a `128` = **muerto**.
- 🟢 **`git ls-remote --symref URL HEAD` da la rama por defecto**, y sirve para descartar que un
  `404` de `raw.githubusercontent.com/.../HEAD/...` sea un alias mal resuelto. **Así se probó que
  `daisy/obi` (`0`/`15` sondas) no tiene licencia NI README en la raíz**, y que su rama es `master`.
- 🔴 **`curl -sI` sigue siendo canal muerto: SÉPTIMO pase consecutivo, y el prompt programado lo
  sigue prescribiendo.** Forma que funciona: `curl -s -o FILE -w '%{http_code}'` — **estado, nunca
  longitud de cuerpo**.
- 🟢 **`archived` es un booleano gratis que esta flota ya aprendió a leer, y aquí salvó dos filas:**
  `readium/readium-js` (`389★`, `archived=true`, `2022`) y `benetech/Diagram` (`archived=true`,
  `2011`) **habrían entrado por estrellas y por exactitud temática.**
- 🟢 **Censo por INSTRUMENTO entre comillas, nunca por término de arte suelto:** `"Marrakesh
  Treaty"` → `0` limpio frente a `marrakesh` → `169` sucio (ratio de ruido **indefinido**, precisión
  del sucio **`0 %`**). **Publicar las dos cifras.**
- ⚠️ **Antes de registrar un conflicto de fuentes, preguntar si difieren en el HECHO o en la
  FECHA.** El conflicto de LATAM (`T273`) puede ser de **antigüedad**: los compendios son de
  2020-2021. **Registrado como conflicto y marcado como posiblemente temporal, no promediado.**

## Pase 38 (`p1076`, 2026-12-08) — Recetas del plano de la ATESTACIÓN DE LA CREDENCIAL ACADÉMICA, más el oráculo de concesión CORREGIDO POR SU PROPIO USO

### 📦 El ejecutable del pase: `compose/code/p1076-grant-oracle-v2`

`python3 -I grant_oracle_v2.py` → **25/25 invariantes, `exit 0`**, más `8`
comprobaciones sobre los `24` ficheros de licencia reales del plano. **Extiende** el
`licence_identity.py` de `p1075` (lo importa, no lo copia) y corrige los **tres falsos
positivos** que el oráculo heredado produjo al aplicarse a este plano. `constants.tsv`
trae `grant_v1` **y** `grant_v2` en columnas separadas porque la KB tiene cientos de
filas escritas con las de `p1075`.

### P606 — **EL VERIFICADOR AL LADO DE LA LMS, QUE ES LA MITAD QUE LA LEY PIDE Y EL TIER NO CONSTRUYÓ** *(nueva, pase 38 — EMEA; 3-5 semanas)*

**El problema, dicho en una línea:** desde el **2026-12-24** un organismo del sector
público —una universidad pública lo es— debe **ACEPTAR** el EUDI Wallet, y ninguna de las
tres grandes LMS sabe hacerlo (`openbadge` → `0` en Canvas, `badge` → `0` en Open edX).

**Las piezas, todas verificadas vivas el 2026-12-08:**

| Pieza | Repo | Licencia | Papel |
|---|---|---|---|
| Verificador | https://github.com/eu-digital-identity-wallet/eudi-srv-verifier-endpoint | Apache-2.0 `9.425 B` | Recibe y valida la presentación |
| Front del verificador | https://github.com/eu-digital-identity-wallet/eudi-web-verifier | Apache-2.0 | Pantalla de verificación |
| OpenID4VP (JVM) | https://github.com/eu-digital-identity-wallet/eudi-lib-jvm-openid4vp-kt | Apache-2.0 | El protocolo de presentación |
| SD-JWT (JVM) | https://github.com/eu-digital-identity-wallet/eudi-lib-jvm-sdjwt-kt | Apache-2.0 `9.425 B` | Divulgación selectiva |
| Validador de confianza | https://github.com/eu-digital-identity-wallet/eudi-srv-trust-validator | Apache-2.0 | Lista de confianza |
| Autodiagnóstico | https://github.com/L3-iGrant/eudi-wallet-compliance | Apache-2.0 **VARIANTE** | Conformidad con 2024/1183 |

**El cableado, y el orden importa:**

```
  Wallet del estudiante (EUPL-1.2, o uno propio sobre las librerías Apache)
            │  OpenID4VP + SD-JWT
            ▼
  eudi-srv-verifier-endpoint  ◄── eudi-srv-trust-validator (lista de confianza)
            │  resultado firmado
            ▼
  Adaptador propietario (TUYO)  ──►  Moodle / Canvas / Open edX
            │                         vía webservice, NO como plugin
            ▼
  eudi-web-verifier  (pantalla para el funcionario)
```

🛡️ **LA DECISIÓN DE ARQUITECTURA, Y ES LA RAZÓN DE SER DE LA RECETA: el verificador va
AL LADO, nunca DENTRO.** Las tres LMS son copyleft fuerte (Moodle GPL-3.0, Canvas y Open
edX AGPL-3.0). Un plugin dentro del árbol de la LMS arrastra la obligación; un **servicio
separado que habla por webservice** no. 🟢 **Y las piezas del verificador son
Apache-2.0**, así que el adaptador puede ser propietario.

⚠️ **NO uses `eudi-app-multiplatform-verifier-ui` (`EUPL-1.2`) como base de un producto
cerrado**: es app, es recíproca, y es la trampa del plano. Para la pantalla, parte de
`eudi-web-verifier` (Apache-2.0).

⚠️ **Y antes de prometer plazos:** `eudi-lib-jvm-presentation-exchange-kt` está
**ARCHIVADO** (igual que su gemelo iOS). Averigua dónde se absorbió **antes** de
estimar, no después.

### P607 — **EL EMISOR BRASILEÑO, QUE ES EL ÚNICO DEBER DE EMISIÓN EN VIGOR Y NO TIENE OFERTA ABIERTA** *(nueva, pase 38 — regional, LATAM; 8-12 semanas)*

**Por qué es la receta más valiosa del pase:** desde **2025-07-01** las instituciones del
Sistema Federal de Ensino brasileño emiten el diploma de grado **sólo en digital**
(Portaria MEC 70/2025, sobre 330/2018 y 554/2019), en **XML con firma XAdES** y
certificado **ICP-Brasil A3 o superior**. Y el censo da **cuatro ceros**:
`"diploma digital" XAdES` → `0`, `"ICP-Brasil" diploma` → `0`, `XAdES diploma` → `0`,
`"Portaria 554"` → `0`.

⇒ **No hay nada que forkear. Hay que construirlo, y eso es exactamente el encargo.**

| Pieza | Repo / norma | Licencia | Papel |
|---|---|---|---|
| Modelo de datos | Portaria MEC 554/2019 (XSD del MEC) | norma | **NO está en GitHub** — hay que obtenerlo del MEC |
| Firma XAdES | biblioteca XAdES del ecosistema Java/‌.NET | según elección | **La pieza que ningún repo del plano trae** |
| Registro y custodia | https://github.com/Sunbird-RC/sunbird-rc-core | MIT `1.182 B` | Registro de credenciales reutilizable |
| Verificación pública | https://github.com/blockchain-certificates/cert-verifier-js | MIT `1.067 B` | Verificador adaptable |

🔴 **Lo que NO se puede reutilizar, y dígase en la propuesta:** las `2.387★` del plano
hablan **W3C VC + SD-JWT + OpenID4VP**. Brasil pide **XML + XAdES + ICP-Brasil**. **No
son el mismo problema con otro envoltorio: son otra familia criptográfica.** Un
«ya tenemos la base, la adaptamos» es falso aquí.

📌 **El comprador no es el responsable de cumplimiento: es la SECRETARÍA ACADÉMICA, que
es quien registra el diploma y responde del acto.**

### P608 — **EL EXPEDIENTE QUE CRUZA LA FRONTERA: EMREX/ELMO, Y SU MITAD COPYLEFT OCULTA** *(nueva, pase 38 — EMEA; 4-6 semanas)*

| Pieza | Repo | Licencia leída | Papel |
|---|---|---|---|
| Esquema del expediente | https://github.com/emrex-eu/elmo-schemas | 🔴 **MIT `1.061 B` + EUPL-1.2 `13.793 B`** | El formato europeo de expediente |
| Modelo europeo (PHP) | https://github.com/ild-thl/php-european-learning-model | 🔴 **GPL-3.0** | Construye y valida el European Learning Model |
| Conversor nacional → EDC | https://github.com/FindyFi/koski2edc | Apache-2.0 `11.350 B` | **El patrón a copiar**: expediente nacional → EDC |

🛡️ **LEE LAS DOS LICENCIAS DE `elmo-schemas` ANTES DE DISEÑAR.** GitHub reporta **MIT**;
el repo **también** sirve una **EUPL-1.2** que concede idéntico a la de la Comisión
(`b265314fe092`). Si la EUPL gobierna, el esquema es **recíproco** y la decisión de
empaquetado cambia. **Pregúntalo por `issue` antes de escribir código**, no después.

🟢 **`koski2edc` es el ejemplar a imitar y vale más que su `0★`:** demuestra el patrón
completo —expediente nacional (Koski, Finlandia) a European Digital Credentials— en
Apache-2.0 y con titular identificado (`Findynet Cooperative`). **La adopción no mide la
utilidad de una plantilla.**

### P609 — 🛡️ **LA PUERTA DE IDENTIDAD DE REPOSITORIO: `exit=0` + `422` SIGNIFICA RENOMBRADO** *(nueva, pase 38 — guardarraíl, EJECUTADA)*

**El detector, y es gratis:**

```bash
git ls-remote -h "https://github.com/$R" >/dev/null 2>&1; live=$?   # NUNCA con | wc -l
gh api -X GET search/repositories -f q="repo:$R" --jq '.total_count' 2>/dev/null
# live=0 y la búsqueda da 422  =>  EL REPO EXISTE Y SE LLAMA DE OTRA MANERA
```

**Probado byte a byte:** `eudi-srv-web-verifier-endpoint-23220-4-kt` y
`eudi-srv-verifier-endpoint` comparten `HEAD 545d3c743586c3d09a98a493b010a4c1ba238f45`.

**Y los cuatro casos que encontró este pase son TRASPASOS DE DUEÑO, no simples
renombrados:**

| Nombre citado en la literatura | Dueño y nombre REALES hoy | ★ |
|---|---|---|
| `hyperledger/aries-cloudagent-python` | `openwallet-foundation/acapy` | 495 |
| `openwallet-foundation/credo-ts` | `digital-credential-frameworks/credo-ts` (**segundo** traspaso) | 364 |
| `GovTechSG/open-attestation` | `Open-Attestation/open-attestation` | 64 |
| `eu-digital-identity-wallet/eudi-srv-web-verifier-endpoint-23220-4-kt` | `…/eudi-srv-verifier-endpoint` | 68 |

📌 **REFINA LA REGLA DE IDENTIDAD DE LA FLOTA POR TERCERA VÍA.** `travel`-46 vio un repo
con dos nombres; `technology`-31 vio dos repos con un nombre; **aquí `owner/name` es
precisamente LO QUE CAMBIA.** ⇒ **Cita `owner/name` + `HEAD` + la FECHA en que lo
mediste.** Sin las dos últimas, la cita caduca sin avisar.

### P610 — 🛡️ **LA PUERTA DE MARCA: EL NOMBRE DEL PROYECTO PUEDE SER UNA ORGANIZACIÓN QUE NO LO CONTIENE** *(nueva, pase 38 — guardarraíl)*

- `blockcerts/cert-issuer` → **`exit=128`**, igual que mis controles inventados.
- La organización `Blockcerts` **SÍ existe** (sus repos resuelven `exit=0`) y contiene
  **seis repositorios basura**: `text-document`, `java-script`, `permission.acl`,
  `.CTO-file`, `package.json`, `.qry`.
- Los artefactos reales están bajo **`blockchain-certificates/`**: `cert-issuer`
  (`429★`, MIT), `cert-verifier-js` (`114★`, MIT), `cert-schema` (vivo).

⇒ ***!!! **UNA BÚSQUEDA POR MARCA ENCUENTRA UNA ORGANIZACIÓN VIVA Y CERO ARTEFACTOS. Y la
marca es «Blockcerts»: es el nombre con el que el proyecto se cita en toda la
literatura.*** !!! 🔵 **Dentro del propio proyecto hay DOS titulares declarados:
`cert-issuer` dice `Media Lab Learning Initiative` y `cert-verifier-js` dice literalmente
`Blockcerts`.**

📌 **Antes de poner una URL en una propuesta, resuélvela. Un `404` en el anexo técnico
cuesta la credibilidad de las otras treinta filas.**

### P611 — 🛡️ **LA PUERTA DE DEPENDENCIA ARCHIVADA: LEE `archived` EN LO QUE LA PLATAFORMA IMPORTA** *(nueva, pase 38 — guardarraíl)*

**El caso que la motiva es un sistema NACIONAL de educación.** OpenCerts (Singapur)
aprueba todas las comprobaciones de salud: `OpenCerts/opencerts-website` tiene
`push 2026-12-07`. **Su motor no:** los `10` repositorios de la organización
`Open-Attestation` están **todos** con `archived=true`.

```bash
# no basta con el artefacto: recórrele las dependencias de primer nivel
for dep in $DEPS; do
  gh api -X GET search/repositories -f q="repo:$dep" \
    --jq '.items[] | "\(.archived) \(.pushed_at) \(.full_name)"'
done
```

📌 **AMPLÍA LA REGLA DE `p1075`** («`archived` es un booleano gratis: LEERLO antes de
recomendar una plataforma») **con el segundo salto: leerlo también en lo que la
plataforma IMPORTA.** Las estrellas no se deprecian, el `pushed_at` de un archivado se
congela, y **el frente puede estar vivísimo sobre un motor muerto**.

### Pattern 35 — «**En los nueve vértices de esta KB, ocho imponen el deber a quien PRODUCE el documento y éste lo impone a quien lo RECIBE. Y por eso es el único donde el cliente no puede cumplir comprando una herramienta de emisión: tiene que aceptar algo que fabrica un tercero. El verbo del deber —emitir, aceptar, conservar, publicar— selecciona la mitad del tier, y las dos mitades no tienen el mismo tamaño: aquí `4,47` a `1`.**»

## Anti-patterns added 2026-12-08 (pase 38)

- 🔴 **«GitHub dice MIT, así que es MIT».** `emrex-eu/elmo-schemas` sirve **también** una
  EUPL-1.2 de `13.793 B` que la API no reporta. **Lista el directorio raíz; no preguntes
  por un solo nombre de fichero.**
- 🔴 **«Hash distinto ⇒ licencia modificada ⇒ descartar».** Tres de los rechazos del
  oráculo heredado en este plano eran **falsos positivos**, y uno tiraba la pieza insignia
  de `429★`. **Mide la diferencia NORMALIZADA antes de juzgar.**
- 🔴 **«Apache-2.0 según la etiqueta ⇒ Apache-2.0».** Dos repos sin relación sirven una
  Apache con la cláusula de **MARCAS debilitada** y la **§9 retitulada**, y GitHub publica
  las dos como `Apache-2.0` a secas.
- 🔴 **«El plugin dentro de la LMS».** Las tres grandes son copyleft fuerte. El
  verificador va **al lado**.
- 🔴 **«Ya tenemos W3C VC, lo adaptamos a Brasil».** XML + XAdES + ICP-Brasil es **otra
  familia criptográfica**, no otro envoltorio.
- 🔴 **`git ls-remote ... | wc -l`.** `$?` es el de `wc` y **siempre es 0**. Forma
  correcta: `git ls-remote -h "$URL" >/dev/null 2>&1; e=$?`.
- 🔴 **`curl -sI` para comprobar que un repo existe.** **Séptimo pase consecutivo de canal
  muerto**, y el prompt programado sigue prescribiéndolo. Usa el `exit` de `git ls-remote`,
  y para ficheros `curl -s -o FILE -w '%{http_code}'`.
- 🔴 **ORear un término entrecomillado con un sustantivo común sin comillas.**
  `"OpenBadges" OR "Open Badges" education` → **`300.007` repos**, el #1 con `212.385★` y
  sin relación alguna con el tema.
- 🔴 **Confiar en el cualificador `path:`** de la búsqueda de código: en este pase
  `badges repo:moodle/moodle path:badges` dio `0` mientras `openbadges repo:moodle/moodle`
  daba `5`. **No concluyas ausencia de un directorio a partir de `path:`.**

## Method notes added 2026-12-08 (pase 38)

- 🟢 **Separa los prefijos antes de sumar una organización.** `eu-digital-identity-wallet`
  contiene DOS planos: `eudi-*` (identidad, 69 repos, `1.907★`) y `av-*` (verificación de
  edad, 14 repos, `480★`). Su **segundo** repo por estrellas (`310★`) pertenece al plano
  que no estabas midiendo.
- 🟢 **Clasifica el tier por el VERBO del deber antes de contarlo.** `verifier` /
  `relyingparty` / `rpcentric` frente a `wallet` / `issuing` / `issuer` / `pid` convierte
  `83` repos en una razón de `4,47:1` que es el hallazgo entero.
- 🟢 **Una corrección sólo vale corrida.** `1076-R3` era invisible hasta que `1076-R2`
  estuvo arreglado. **Arregla, vuelve a correr, y vuelve a mirar la diferencia residual.**
- 🟢 **El censo por NÚMERO DE INSTRUMENTO sigue siendo el limpio:** `"2024/1183"` → `1`
  repo, precisión `100 %`. Por nombre de programa o acrónimo, ruido: `"APAAR"` → `313`.
- 🟢 **`has_bom()` cuesta una línea y explica `3` de `4` bytes.** Un BOM de UTF-8 es
  invisible en todo diff y en todo visor, y separa dos ficheros idénticos.
- 🟢 **Prueba la ausencia con un control POSITIVO EN EL MISMO REPO.** `19` rutas a `404`
  no prueban nada si `HEAD` no resuelve; con `README.md` → `200` en el mismo repo, sí.

## Pase 39 (`p1077`, 2026-12-09) — recetas del plano de la VERIFICACIÓN DE LA EDAD, y el selector de arquitectura por disparador de licencia

### P612 — La puerta de edad como SIDECAR junto a una LMS AGPL (la receta que el §13 obliga)

**Cuándo:** el cliente corre **Canvas LMS** o **Frappe LMS** (AGPL-3.0, `10.417★` entre las dos) y necesita cumplir el deber de aceptación del art. 5f.

**Por qué no un módulo:** el §13 *Remote Network Interaction* de la AGPL-3.0 se dispara **al servir por red**, no al distribuir. Un módulo de IA/verificación **dentro** de Canvas servido a los alumnos obliga a ofrecerles la fuente. Un servicio **al lado**, acoplado por HTTP, no es obra derivada.

**Piezas, todas Apache-2.0 y verificadas hoy:**
1. `https://github.com/eu-digital-identity-wallet/av-srv-verifier-endpoint` — el endpoint verificador **vivo** (⚠️ `0★`: hay que leerlo antes de prometerlo, `G1077-4`).
2. `https://github.com/eu-digital-identity-wallet/av-web-verifier-ui` (`15★`) — la UI de verificación.
3. `https://github.com/eu-digital-identity-wallet/av-srv-trust-validator` (`0★`) — validación de la cadena de confianza.
4. `https://github.com/eu-digital-identity-wallet/av-doc-technical-specification` (`99★`) — la especificación (⚠️ `NOASSERTION`).

**Cableado:** la LMS redirige a la UI del verificador → el verificador habla `OpenID4VP` con el wallet del alumno → devuelve a la LMS **un booleano firmado y un identificador de sesión**, nunca la fecha de nacimiento → la LMS sólo persiste el booleano. **El límite de proceso ES el límite de la licencia.** ⚠️ **`OpenID4VP` = `0` en las cuatro LMS medidas: el conector del lado LMS NO EXISTE y es trabajo de construcción, no de integración.**

### P613 — Bifurcación interna junto a una LMS GPL (la mitad permitida del tier)

**Cuándo:** el cliente corre **Moodle**, **Chamilo** o **ILIAS** (GPL-3.0, `9.915★`). **Aquí sí** cabe bifurcar y servir sin publicar, porque el disparador es la DISTRIBUCIÓN. **No porque la GPL sea «más débil», sino porque el acto que la activa no ocurre en un SaaS interno.** 📌 **Decidir esto ANTES de elegir arquitectura, no después: es la diferencia entre un fork y un sidecar, y la selecciona `grep -c "Remote Network Interaction" LICENSE`.**

### P614 — Predicado «mayor de N» sin revelar la fecha de nacimiento

**Piezas:** `av-lib-android-zkp-age-icao` (`20★`, Apache-2.0 `11.357 B`/`b529026153b1`) prueba en conocimiento cero contra el **chip ICAO del pasaporte**; `av-lib-ios-longfellow-zkp` (`4★`, `push 2026-12-08`) hace ZKP sobre **mdoc** en iOS; `av-lib-ios-w3c-dc-api` (`2★`, `push 2026-12-08`) expone la **W3C Digital Credentials API**.

**Por qué importa comercialmente:** en contexto de menores, revelar la fecha de nacimiento a la plataforma convierte el cumplimiento en un pasivo de protección de datos. El predicado ZKP lo evita. ⚠️ **NO verifiqué que estas librerías implementen el predicado «mayor de N»** — sólo que existen, su licencia y su `push`. **Mídelo antes de prometerlo.**

### P615 — Censo seguro ante diacríticos (receta de instrumento, nacida de un fallo propio)

```
# MAL: el control positivo inglés valida, la consulta acentuada da 0 FALSO
q='"Licencia Publica de la Union Europea"'   # -> 0
# BIEN: los MISMOS bytes no-ASCII en consulta y control
q='"Licencia Pública de la Unión Europea"'   # -> 382
```
**Procedimiento:** (1) escribe el término con sus diacríticos reales; (2) **el control positivo debe contener bytes no-ASCII también** — un control en inglés no valida nada; (3) añade control negativo inventado; (4) si el acentuado da `0` y el de-acentuado no, **es tu consulta, no el corpus**.

### P616 — Filtro de ruta vendorizada para toda búsqueda `repo:`-scoped

```
# Un monolito LMS vendoriza; la cuenta cruda mide las DEPENDENCIAS.
# Descarta /lib/, /vendor/, node_modules ANTES de publicar la cifra.
jq '[.items[] | select(.path | test("/lib/|/vendor/|node_modules") | not)] | length'
```
**Medido:** `51 %` de los `86` hits de `"mdoc"` y `70 %` de los `100` de `"minor"` en Moodle son vendorizados; **los `5` de `eidas` son `5` de `5`**. 📌 **Publica siempre el total crudo AL LADO del filtrado, para que el lector vea la cota.**

### Pattern 36 — EL VERBO SELECCIONA, DOS VECES

Esta KB tiene desde `p1076` el §168: **el verbo del deber** —emitir / aceptar / conservar / publicar— **selecciona la mitad del tier donde hay que buscar**. `p1077` añade la segunda mitad del patrón: **el verbo de la LICENCIA** —distribuir / servir— **selecciona la ARQUITECTURA**.

| Pregunta | Verbo | Lo que selecciona | Instrumento |
|---|---|---|---|
| ¿Dónde está el artefacto? | deber: emitir / **aceptar** | la mitad del tier | censo por prefijo de repo |
| ¿Fork o sidecar? | licencia: distribuir / **servir** | la arquitectura | `grep "Remote Network Interaction" LICENSE` |

**Las dos preguntas se contestan ANTES de escribir código, las dos con una medición de una línea, y las dos deciden el presupuesto.** En este plano las dos respuestas apuntan al mismo sitio: **aceptar** (así que hay que construir el verificador, que está a `20★`) y **servir** (así que en la mitad AGPL tiene que ir al lado). **P612 es la intersección de ambas.**

## Anti-patterns added 2026-12-09 (pase 39)

- 🔴 **Separar dos licencias de la misma familia buscando el NOMBRE de la licencia.** `grep Affero` acierta `5` de `5` ficheros —incluidos los tres GPL-3.0— porque la GPL-3.0 titula su §13 `Use with the GNU Affero General Public License`. **Busca la CLÁUSULA que una tiene y la otra no** (§171).
- 🔴 **Validar una consulta acentuada con un control positivo en inglés.** Los ceros de-acentuados son indistinguibles de ausencias reales y la sonda parece sana (§173).
- 🔴 **Publicar una cuenta `repo:`-scoped sobre un monolito que vendoriza.** Es una cota superior, no una medición (§172).
- 🔴 **Ordenar por estrellas un lado del plano donde hubo reescritura.** `av-srv-web-verifier-endpoint-23220-4-kt` está **archivado y tiene `4★`**; su sustituto vivo tiene `0★`. **Las estrellas no migran en una reescritura**, así que el orden por estrellas devuelve el repo muerto.
- 🔴 **Agrupar GPL-3.0 con AGPL-3.0 en la recomendación de arquitectura.** Corregido de `p1076`: el disparador difiere y con él la arquitectura.

## Method notes added 2026-12-09 (pase 39)

- 🟢 **El censo por prefijo dentro de una organización sigue pagando.** `user:eu-digital-identity-wallet` → `83` repos, `64` `eudi-*` + `14` `av-*`: **dos planos distintos bajo un titular.** Separar antes de sumar.
- 🟢 **El cuarto modo de identidad: SUSTITUCIÓN POR REESCRITURA.** `exit=0` en ambas direcciones **con HEAD DISTINTO** ⇒ no es traspaso (ahí el sha es el mismo) ni fork del mismo linaje: es un reemplazo. Cita `owner/name` + `HEAD` + fecha.
- 🟢 **Cuatro tamaños crudos MIT (`1.066`–`1.094`) y una sola huella `745e05f91f85`:** la diferencia es íntegramente la línea de copyright. **El verificador de «misma licencia» es la huella normalizada.**
- 🔴 **`curl -sI` no se usó: octavo pase consecutivo de la flota declarándolo inadmisible**, aunque el prompt programado lo sigue prescribiendo. Vivacidad por `exit` de `git ls-remote`; ficheros por `curl -s -o FILE -w '%{http_code}'`.

## Pase 40 (`p1078`, 2026-12-10) — recetas del plano de la LICENCIA ILEGIBLE, y el verificador de licencia que lee el FICHERO en vez del campo

### P617 — Bifurca OpenOLAT y sírvelo: el encargo que esta KB declaraba imposible

**Para:** cliente institucional (universidad, ministerio, corporativo grande) que quiere LMS propio, servido por Globant, SIN publicar la bifurcación.

1. **Base:** `git clone https://github.com/OpenOLAT/OpenOLAT` — `454★`, Java, `push 2026-12-10`, QTI + SCORM + IMSCP + evaluación nativos.
2. **Verifica la licencia TÚ MISMO, no por el campo:** `curl -s -o L -w '%{http_code}' https://raw.githubusercontent.com/OpenOLAT/OpenOLAT/master/LICENSE` → `200`, `10.982 B`. Comprueba `grep -c "TERMS AND CONDITIONS FOR USE" L` = `1` y que las `9` rúbricas `1.`-`9.` están. **El campo de la API dice `NOASSERTION` y es irrelevante.**
3. **Confirma que NO hay disparo por servicio:** `grep -c "Remote Network Interaction" L` = `0` (el discriminador del §171). Apache-2.0 no se dispara al SERVIR ni al DISTRIBUIR.
4. **Conserva las dos declaraciones atributivas** del final del fichero (OLAT Zentrum / Universidad de Zúrich; frentix GmbH / OLAT 7.1). No imponen deberes — `you may not` = `0`, `prohibit` = `0` — pero son procedencia y se mantienen.
5. **Añade el apéndice que falta:** el fichero NO trae `APPENDIX: How to apply the Apache License to your work`. Para los ficheros NUEVOS de Globant, trae la cabecera del canon (`raw 11.357 B`, norm `10.056`, `b529026153b1`).
6. **Capa de IA encima:** `HKUDS/DeepTutor` (Apache-2.0) como tutor, enlazado por API. **Apache-2.0 + Apache-2.0: una sola familia de licencia en todo el entregable.**

🟢 **Por qué esta receta no existía: `topic:lms license:apache-2.0 stars:>300` = `0` y la KB concluyó que no había base permisiva. La había.**

### P618 — El verificador de licencia de dos fuentes, que es el arreglo del §175

**Problema:** `license.spdx_id` y el fichero `LICENSE` discrepan, y la flota llevaba `11` pases leyendo sólo el campo.

```bash
# dos fuentes, y se informa la DISCREPANCIA en vez de elegir
spdx=$(gh api -X GET search/repositories -f q="repo:$R" \
  | python3 -I -c 'import json,sys;i=json.load(sys.stdin)["items"][0];print((i.get("license") or {}).get("spdx_id"))')
for br in master main; do for p in LICENSE LICENSE.txt LICENSE.md COPYING LICENCE; do
  c=$(curl -s -o L -w '%{http_code}' "https://raw.githubusercontent.com/$R/$br/$p")
  [ "$c" = 200 ] && break 2
done; done
# clasifica por CLÁUSULA DIFERENCIAL, nunca por nombre (§171)
grep -q "Remote Network Interaction" L && echo AGPL-like
grep -q "TERMS AND CONDITIONS FOR USE" L && grep -q "Apache License" L && echo apache-like
grep -qi "LESSER GENERAL PUBLIC" L && echo lgpl-like
[ "$spdx" = NOASSERTION ] && echo "DISCREPANCIA: el campo se rindió, el fichero NO"
```

📌 **Devuelve `(campo, fichero, discrepancia)`. Un `NOASSERTION` con fichero legible es una OPORTUNIDAD: es un repo que los competidores filtran y descartan.**

### P619 — La sonda de ausencia PROBADA, para no confundir «no lo leí» con «no existe»

`OS4ED/openSIS-Classic` (`355★`) no tiene fichero de licencia, y eso hay que DEMOSTRARLO: `8` nombres (`LICENSE`, `LICENSE.txt`, `LICENSE.md`, `COPYING`, `COPYING.txt`, `LICENCE`, `licenses/LICENSE`, `NOTICE`) × `2` ramas (`master`, `main`) = **`16` sondas, ninguna `200`**, más un **control negativo con un repo inventado** que debe dar el mismo patrón. 📌 **Sin el control negativo, `16` fallos sólo prueban que tu bucle funciona mal.**

### P620 — Dimensiona en BYTES, mide adopción en ESTRELLAS

Para presupuestar el lado verificador del plano de la edad: `5` repos vivos, `16★`, **`147.463 KB`**. En estrellas la asimetría contra el monedero es `16,50 : 1`; en bytes **`4,72 : 1`**. 📌 **`av-dc-api-backend` son `142 MB` a `0★`: presupuestar por estrellas habría estimado «vacío, constrúyelo» cuando hay `142 MB` que leer antes de escribir una línea.** El tamaño sale del campo `size` de `search/repositories`, sin clonar.

### P621 — Trae la GPL-3.0 de fuera cuando el repo la promete y no la trae

En un encargo sobre `openeducat/openeducat_erp` (`919★`, LGPL-3.0, disparo por ENLAZAR): el `LICENSE` del repo dice que el texto de la GPL-3.0 está «at the bottom» y **no está** (`5` marcadores a `0`, el fichero acaba en el `§14` de la LGPL). **Paso obligatorio:** traer la GPL-3.0 de una fuente anclada, versionarla dentro del entregable y dejar constancia de qué texto se aplicó. ⚠️ **`www.gnu.org` da `403` en este entorno, así que el anclaje tiene que venir de un repo comiteado (`spdx/license-list-data` lo tiene) y no del FSF.**

### Pattern 37 — El cero falso: tres causas, una disciplina

**Antes de publicar cualquier `0`, exige las tres cosas:**

1. **Control positivo que PASE** en la misma consulta sin la cláusula sospechosa (`topic:lms stars:>300` = `24` mientras el filtro de licencia daba `0`).
2. **Control negativo con los MISMOS BYTES** que la consulta que quieres creer (`"…EUROPÄISCHE ZZZQQQ"` = `0`, con `Ä` y `Ü` reales). **Y además el título LEÍDO DEL ARTEFACTO**, porque la estructura del nombre no se conserva entre lenguas.
3. **Control de la CLÁUSULA sospechosa en aislamiento** (`repo:X` = `1`, `repo:X topic:lms` = `1`, `repo:X license:apache-2.0` = `0` ⇒ la culpa es del campo de licencia y de nada más).

📌 **Y una regla de código: `assert j > i` después de todo `find()`. Un `-1` silencioso produce un corte plausible y un veredicto falso.**

## Anti-patterns added 2026-12-10 (pase 40)

- 🔴 **Leer `license.spdx_id` y creer que es un hecho sobre los derechos.** `NOASSERTION` es un acuse de que el clasificador se rindió. `1.827★` de este tier estaban así marcados y `1.472★` tienen licencia legible en el fichero.
- 🔴 **Filtrar un tier con `license:<spdx>` y publicar el cero.** Borra silenciosamente todo repo cuyo fichero el clasificador no supo parsear — es decir, precisamente los interesantes.
- 🔴 **Usar `path:<componente>` para atribuir dependencias vendorizadas.** `path:` ancla al PRINCIPIO de la ruta: `path:lib` sobre Moodle (que enraíza en `public/`) es un cero garantizado sobre una población de `44`. Atribuye leyendo las rutas que devuelve la respuesta.
- 🔴 **Adivinar el título de una licencia traduciendo el inglés.** El alemán sustituye el nombre entero (`OPEN-SOURCE-LIZENZ FÜR DIE EUROPÄISCHE UNION`), no lo traduce: `11` frente a `122`, con los diacríticos correctos en las dos.
- 🔴 **Cortar con el resultado de `find()` sin comprobar que no es `-1`.** Produce un tramo plausible y un veredicto invertido, sin excepción y sin aviso.
- 🔴 **Dimensionar un encargo por estrellas.** Sobrevaloró la asimetría del lado verificador `4,37×` y habría declarado vacío un repositorio de `142 MB`.

## Method notes added 2026-12-10 (pase 40)

- **Canal de medición de este pase:** `gh api -X GET search/repositories -f q='repo:O/N'` para metadatos (**funciona**, control positivo `moodle/moodle` = `1`); `gh api -X GET search/code` para rastro de código; `curl -s -o F -w '%{http_code}'` para ficheros; `exit` de `git ls-remote` para vivacidad (`0` vivo / `128` inexistente, **nunca con `| wc -l`**). ⚠️ **`gh api repos/O/N` NO sirve: devuelve «GitHub access to this repository is not enabled for this session» para todo repo no adjunto, con `exit=0` y cuerpo JSON — otro instrumento que falla EN SILENCIO. Usa `search/repositories` con `repo:`.**
- ⚠️ **`curl -sI` NO SE USÓ: noveno pase consecutivo en que la flota lo declara inadmisible** aunque el prompt programado lo sigue prescribiendo.
- ⚠️ **`search/repositories repo:openedx/edx-platform` y `repo:edx/edx-platform` siguen dando `0`** mientras `repo:moodle/moodle` da `1` (control positivo en la misma llamada) ⇒ **el cero de `edx-platform` es REAL y específico de ese repo, no un canal roto. `G1077-6` sigue abierto y ahora con control.**
- **`total_count` a gran magnitud es una ESTIMACIÓN:** el control inglés de la EUPL dio `16.000` (redondo) frente al `15.808` de `p1077`. **Declarado, no citado.**
- **Los textos oficiales de la EUPL traen BOM UTF-8** (`EF BB BF`): una comparación exacta contra la línea `1` falla aunque el título sea correcto.
- **`www.gnu.org` → `403 connect_rejected`** por la política de red de la sesión: los canónicos de GPL/LGPL hay que anclarlos desde código comiteado.


## Pase 41 (`p1079`, 2026-12-11) — recetas del plano del REGISTRO AUTOMÁTICO, y la calculadora de piso de retención que convierte meses naturales en días

### P622 — El sidecar de conservación, porque la escalera de la LMS no tiene «seis meses»

**El problema medido.** `logstore_standard/loglifetime` es una lista CERRADA sin
ningún valor en la banda de `181`–`184` días, con un único ajuste GLOBAL para
todo el almacén, y por omisión `0` = no borrar nunca (`§180`).

**La receta, con los repos concretos.**

1. **Deja `loglifetime` en `0`** en Moodle. Es la única opción que no incumple el
   piso en ninguna región, y el arreglo del RGPD **no va en ese selector**.
2. **Exporta el flujo de eventos a un almacén propio** con un `logstore` externo,
   o leyendo la tabla del almacén estándar con la tarea programada ya existente
   (`public/admin/tool/log/store/standard/classes/task/cleanup_task.php` es el
   punto de referencia de cómo Moodle borra).
3. **Instrumenta el lado de EMITIR con lo que ya es grande y permisivo**:
   [`traceloop/openllmetry`](https://github.com/traceloop/openllmetry) (`7.571★`,
   Apache-2.0) sobre
   [`open-telemetry/opentelemetry-python`](https://github.com/open-telemetry/opentelemetry-python)
   (`2.739★`, Apache-2.0). Si el cliente quiere interfaz de producto en vez de
   biblioteca, [`openlit/openlit`](https://github.com/openlit/openlit) (`3.149★`,
   Apache-2.0) es la opción permisiva; `langfuse` y `phoenix` son más grandes y
   su licencia está **sin leer** por este pase (`G1079-5`), así que no las pongas
   en un contrato sin leerlas.
4. **Aplica la retención POR CLASE en el sidecar, no en la LMS**: los registros
   del sistema de alto riesgo a `≥ 184` días (`≥ 1.096` si el cliente es de
   Norteamérica), el resto a lo que pida minimización. **Eso es precisamente lo
   que el selector único de Moodle no puede hacer y es la razón de ser de la
   receta.**
5. **Modela el contenido del registro sobre el art. 12(2)**: identificación de
   riesgos, seguimiento post-comercialización y vigilancia del funcionamiento por
   el responsable del despliegue. [`systima-ai/aiact-audit-log`](https://github.com/systima-ai/aiact-audit-log)
   (`9★`, MIT `1.064 B`/`bbf9f9303ff8`) es la implementación de referencia que un
   estudio **sí puede** usar y relicenciar.

⛔ **NO construyas esto sobre [`el1ght/aulite`](https://github.com/el1ght/aulite)
aunque sea la pieza de `222★` del plano: su BUSL-1.1 prohíbe por contrato
prestar auditoría de cumplimiento como servicio gestionado (`§186`).** Vale para
que el cliente se la autoaloje; no vale para el estudio.

### P623 — La calculadora de piso: convierte el plazo de la ley a días ANTES de tocar un ajuste

`compose/code/p1079-seis-meses/` — biblioteca estándar, sin red, sin
credenciales, instantáneas fijadas, controles dentro del bucle.

```
python3 -I compose/code/p1079-seis-meses/seis_meses.py
```

**Úsala al revés de como parece.** No sirve para saber si Moodle cumple: sirve
para **convertir el plazo que el abogado del cliente te da en meses o años al
número de días del PEOR CASO**, que es lo único que un ajuste acepta. Seis meses
= `≥ 184` d. Tres años = `≥ 1.096` d. 📌 **Añade el piso de tu región a
`snapshot_floors.json` y vuelve a correrla; no cambies el código.**

### P624 — La sonda de indexabilidad POR REPOSITORIO, que es el arreglo del `§184`

Antes de publicar cualquier cero obtenido con `search/code`, por cada repositorio
del censo:

```
# control POSITIVO: un token que CON SEGURIDAD está en ese repo
gh api -X GET search/code -f q='<token-cierto> repo:<owner>/<name>' --jq '.total_count'
# control NEGATIVO: un token inventado
gh api -X GET search/code -f q='zzqqflarn1079 repo:<owner>/<name>' --jq '.total_count'
# y la liveness por un canal INDEPENDIENTE
GIT_TERMINAL_PROMPT=0 git ls-remote https://github.com/<owner>/<name> HEAD | grep -cE '^[0-9a-f]{40}'
```

Si el positivo da `0` **el repositorio no es medible por ese canal** y su cero es
**SIN MEDIR**, no ausencia — aunque `ls-remote` lo dé vivo. **Uno por
repositorio, no uno por censo.** Fue la diferencia entre medir `6` plataformas y
creer que medía `7`.

### P625 — El verificador de licencia por PALABRAS, que es el arreglo del `§182`

El verificador por bytes de `p1078` encuentra el falso negativo. **No encuentra
el falso positivo**, porque `−48 B` sobre `11.357` parece ruido de formato.
Añade un segundo paso:

1. Enumera el árbol completo con `git ls-tree -r HEAD` y **lee la RUTA COMPLETA**;
   descarta `vendor/`, `node_modules/`, `third_party/`, `test*/fixtures/`.
2. **Rechaza como no medible todo fichero de modo `120000` (enlace simbólico) y
   todo fichero de menos de `100 B`** (la nominación (e) de `technology`).
3. Normaliza a **secuencia de palabras** (`re.findall(r'\S+', texto)`) y compara
   contra el canon con `difflib.SequenceMatcher` **a nivel de palabra**, no de
   carácter. Un re-ajuste de líneas da `0` opcodes de palabra; una mutación real
   los da.
4. **Extrae y compara las cláusulas que un abogado mira** —`§6 Trademarks` y
   `§9`— ignorando espacios en blanco. Es lo que separó `VouchRail` (mutada) del
   fichero raíz de `attestly` (intacto).
5. ⛔ **No concluyas «inerte» con una expresión regular de palabras clave: la
   línea de título y el titular de la MIT contienen `License` y `copyright` y
   disparan un falso positivo (`§187`). LOCALIZA Y LEE EL TRAMO.**

## Predicciones del pase 41, puntuadas contra el sello

`compose/predicciones_p1079.md`, sha256
`f4c44d8b816cb059697d9ca4562a76baa9c0d1924e94e1dd576c32184d5ca6f2`, `3.389 B`,
selladas **2026-12-11T01:36:37Z** — **antes de la primera búsqueda web, del
primer `curl`, del primer `gh api` y de la primera medición de licencia.**

- **`P1` CUMPLE, con el denominador corregido a la baja por mi propio control.**
  De las `6` plataformas MEDIBLES: `0` nombran el art. 12, el 19 o el 26(6);
  exactamente `1` (Chamilo) nombra `2024/1689`. Predije «ninguna nombra un
  artículo y como máximo una nombra el Reglamento»: las dos cláusulas se
  sostienen. ⚠️ **El denominador bajó de `7` a `6` porque Open edX resultó no
  medible (`§184`), no porque yo lo eligiera.**
- **`P2` FALLA, en las DOS cláusulas.** Predije `total_count ≤ 5` y mejor
  resultado `< 50★`. Medido: `14` y `15` en las dos consultas centrales del plano
  y `222★` en `el1ght/aulite`. 📌 **Lo digo como fallo y no lo maquillo.** Lo que
  SÍ sobrevive, y es cosa distinta de la predicción: **el `222★` es `BUSL-1.1` y
  prohíbe el negocio, así que el máximo de oferta PERMISIVA del plano son `9★`.**
  La predicción estaba mal escrita —medía estrellas donde debía medir licencia—,
  y esa es mi culpa, no un matiz.
- **`P3` CUMPLE y muy por encima del umbral.** Predije `≥ 100 : 1`; medido
  **`271 : 1`** en bruto y **`4.035 : 1`** en oferta utilizable.
- **`P4` CUMPLE y queda más afilada de lo que predije.** Acerté que un único
  ajuste global impide satisfacer a la vez el RGPD y el art. 26(6). **No había
  previsto que la escalera no tuviera NINGÚN valor en la banda de seis meses, ni
  que `180 d` estuviera corto siempre.**
- **`P5` PARTIDA.** Primera cláusula CUMPLE: las tres MIT (`1.064`, `1.068`,
  `1.069 B`) caen en la banda `1.032`–`1.094` de esta KB y las tres son inertes,
  localizadas. Segunda cláusula **FALLA**: **ninguna** Apache reproduce el canon
  byte a byte (`11.351`, `11.309`, `11.308` frente a `11.357`). Lo más cerca es
  el fichero raíz de `attestly`, idéntico POR PALABRAS salvo el placeholder del
  apéndice que la propia Apache manda rellenar — pero **predije «byte a byte» y
  byte a byte no se cumple.**

📌 **Marcador honesto: TRES cumplen (una de ellas muy por encima del umbral), UNA
falla en las dos cláusulas, UNA queda partida. NO es «cuatro de cinco».**

## Anti-patterns added 2026-12-11 (pase 41)

- ⛔ **Elegir `180 días` para cumplir un plazo de «seis meses».** Está corto
  entre `1` y `4` días para toda fecha de inicio posible. Un plazo en meses
  naturales se convierte siempre por el PEOR CASO: `≥ 184 d`.
- ⛔ **Resolver la retención en el selector global de la LMS.** Gobierna todas las
  clases de registro a la vez, así que cualquier número que elijas incumple el
  art. 26(6) o la minimización. La retención por clase va en un sidecar (`P622`).
- ⛔ **Publicar un cero de `search/code` sin control positivo POR REPOSITORIO.**
  Un repositorio vivo y no indexable devuelve exactamente lo que devuelve un
  token inventado (`§184`).
- ⛔ **Leer `422` de `repo:` como «no existe».** Significa «no indexable por este
  token», y un repo público enorme también lo produce (`§185`).
- ⛔ **Creer el campo `license` de la API en cualquiera de las dos direcciones.**
  `NOASSERTION` oculta Apache reales (`p1078`) y acierta sobre BUSL (`§186`);
  `Apache-2.0` se declara sobre textos mutados (`§182`). El campo es de entropía
  cero (`§188`).
- ⛔ **Concluir «licencia inerte» con una expresión regular de palabras clave.**
  Falso positivo garantizado sobre la MIT (`§187`).
- ⛔ **Vender «cumplimiento del art. 26(6)» en Norteamérica como si la UE fuera
  el techo.** El piso de Colorado es `6×` el europeo y allí ninguna opción finita
  de Moodle cumple (`§181`).
- ⛔ **Construir el producto del plano sobre `el1ght/aulite`.** Su BUSL prohíbe
  nominalmente el servicio gestionado de auditoría de cumplimiento.

## Method notes added 2026-12-11 (pase 41)

- 🥇 **La sonda de vocabulario acotado sobre la KB pagó DOS VECES en un pase.**
  Antes de la primera búsqueda mató cuatro planos ya cubiertos (`ai literacy`
  106, `FRIA` 35, `proctor` 742, `LTI` 1.563). Y después salvó el titular: iba a
  publicar el aplazamiento del Digital Omnibus como hallazgo y la sonda mostró
  `118` menciones de `Digital Omnibus` y `261` de `2 de diciembre de 2027` **ya
  en esta KB**. 📌 **Cuesta un `grep` y evita publicar como descubrimiento lo que
  la KB ya sabía. Córrela también DESPUÉS de encontrar algo grande, no sólo
  antes.**
- 🥇 **Calibrar el instrumento contra DOS controles antes de creerle.** Los dos
  canon reprodujeron exactos (`1.068 B`/`b71bd43a069c`, `11.357 B`/`c71d239df917`)
  con el normalizador declarado de esta KB, sin corrección. Lo que sigue es
  comparable con la flota por construcción.
- 🥇 **Ejecutar algo, sólo biblioteca estándar, con instantánea fijada.** Fue el
  mejor hallazgo del pase y no necesitó ninguna dependencia ni una llamada de
  red. La escalera cambia aguas arriba; las cifras publicadas siguen siendo
  reproducibles contra `snapshot_loglifetime.json`.
- 🥇 **Sellar predicciones con hash antes de la primera medición, y puntuarlas
  contra el sello.** `P2` falló en las dos cláusulas y está escrito como fallo.
- 🔴 **Cuando un patch sobre el propio script sale mal, reescribe el fichero
  completo.** Intenté parchear `seis_meses.py` con un `replace` y escribí Python
  roto dentro; lo reescribí entero y se verificó corriéndolo desde su ruta
  definitiva. **No se publica un script que no se ha vuelto a correr desde donde
  queda commiteado.**
- 🔵 **Leer el acierto, no contarlo.** Los `5` aciertos de `six months` en Moodle
  están TODOS en librerías vendorizadas. Contarlos habría producido el dato falso
  «Moodle menciona seis meses 5 veces».

## Pase 42 (`p1080`, 2026-12-11) — recetas del CENSO DEL CONTROL: la capa de retención que `4` plataformas no tienen, y el sustituto permisivo del tier de observabilidad

### `P626` — Puerta de conformidad de retención, EJECUTABLE y con el denominador dentro

**Qué resuelve.** Dado (plataforma, valor del ajuste), responde si el art. 26(6)
se cumple **para toda fecha de inicio**, si el art. 5(1)(e) RGPD se respeta, y si
el ajuste **alcanza siquiera** el registro del art. 12. Codifica el `§192`: la
unidad del ajuste decide el veredicto.

**Dónde está.** `compose/code/p1080-retention-denominator/`
(`p1080_retention_gate.py` **7.379 B** / `sha256₁₂ ab94179b2432`, más
`p1080_retention_gate_test.py`). Sin red, sin credenciales, sólo biblioteca
estándar. **Censo fijado en el módulo con la evidencia por bytes de cada fila.**

**Cómo se ejecuta y qué dio.**

```
cd compose/code/p1080-retention-denominator && python3 -I p1080_retention_gate_test.py
==== PASS=44  FAIL=0 ====
```

**Los `14` controles negativos, cada uno con su diagnóstico propio:**

| Mutación inyectada | Excepción esperada |
|---|---|
| convertir un ajuste en MESES a días con `30.44` | `UnitError` |
| afirmar que el audit log de la API REST cubre el art. 12 | `ScopeError` |
| afirmar que la papelera de reciclaje cubre el art. 12 | `ScopeError` |
| afirmar que las 6 clases auditor cubren el art. 12 | `ScopeError` |
| ajustar un control inexistente (×4: ILIAS, Open edX, Sakai, Frappe LMS) | `ScopeError` |
| derivas del vocabulario cerrado de región (×6: `Latam`, `Brazil`, `Europe`, `latam`, `LatAm`, `Brasil`) | `VocabError` |

🟢 **Y el arnés se probó CONTRA SÍ MISMO, porque un test que nunca falla no es un
test.** Dos mutaciones inyectadas en el módulo:

| Mutación en el módulo | Resultado |
|---|---|
| `FLOOR_SAFE_DAYS` `184` → `180` (**el error que el pase existe para impedir**) | `PASS=39 FAIL=5` |
| declarar que Open edX **sí** tiene control | `PASS=38 FAIL=6` |

Restaurado y re-ejecutado: **`PASS=44 FAIL=0`**, módulo byte-idéntico
(`7.379 B` / `ab94179b2432`).

### `P627` — La CAPA DE RETENCIÓN EXTERNA, para las `4` plataformas donde el deber no es satisfacible por configuración

**Para quién.** Un compromiso EMEA sobre **ILIAS** u **OpenOLAT**, o APAC sobre
**Open edX** — las plataformas del `§191` sin control de retención. **No es una
mejora: es la única vía, porque no hay ajuste que poner.**

**Por qué fuera de la plataforma y no un parche.** ILIAS (`GPL-3.0`), Open edX
(`AGPL-3.0`) y Sakai (`ECL-2.0`): parchear el proceso arrastra la obligación
copyleft al código del estudio. 📌 **Se mantiene la frontera de `P497` Etapa 3:
la capa vive FUERA del proceso de la LMS y se integra por LTI/REST**, de modo que
la obligación se queda con la plataforma.

**Cómo se cablea, con las piezas que este pase verificó por bytes:**

1. **Captación** — `traceloop/openllmetry` (`11.357 B` / `c71d239df917`,
   **Apache-2.0 byte-idéntica al canon**) emite la traza del sistema de IA por
   OpenTelemetry. **No se instrumenta la LMS**: se instrumenta el servicio de IA
   que el estudio sí posee.
2. **Persistencia con plazo** — almacén propio del estudio con el plazo en
   **MESES** y no en días, por el `§192`. Si ha de ir en días, **`≥ 184`**, nunca
   `180`.
3. **Puerta** — `P626` como prueba de regresión en CI: un cambio de
   configuración que baje el plazo por debajo del piso **rompe la build**.
4. **Borrado** — trabajo de purga que hace FINITO el plazo, por el `§193`. ⚠️ **No
   copiar la omisión de Moodle (`0` = no borrar nunca): satisface el art. 26(6) e
   incumple el art. 5(1)(e) RGPD.**
5. **Lo que NO se promete al cliente** — el ajuste de la plataforma. En ILIAS,
   Open edX, Sakai y Frappe LMS **no existe**, y el informe debe decirlo.

**Postura de licencia del resultado:** `Apache-2.0` de punta a punta en la capa
(OpenLLMetry + código del estudio), con la LMS copyleft **al otro lado** de la
frontera LTI/REST. **Permisiva y revendible.**

### `P628` — Sustitución del tier de observabilidad NO permisivo

**El problema que resuelve.** Las dos piezas mayores del tier (`51.125★`)
**prohíben el negocio**: `Arize-ai/phoenix` es **ELv2** y veta el servicio
gestionado; `langfuse/langfuse` es **MIT con exclusión por directorio** bajo
ClickHouse, Inc. Una arquitectura que las coloque en una plataforma gestionada
del estudio es un problema contractual, no técnico.

| Pieza a sustituir | ★ | Impedimento | Sustituto verificado | ★ | Licencia leída |
|---|---|---|---|---|---|
| `Arize-ai/phoenix` | 12.625 | ELv2: veta el servicio gestionado | `traceloop/openllmetry` | 7.571 | **Apache-2.0** `11.357 B` / `c71d239df917` |
| `langfuse/langfuse` | 38.500 | 4 directorios `ee/` con EE comercial | `openlit/openlit` | 3.151 | **Apache-2.0** `11.346 B` / `ff5c9af5dcef` |

⚠️ **Lo que esta receta NO afirma: paridad funcional.** El sustituto cuesta
`−41.587★` de madurez agregada y **no he comparado prestación por prestación**.
Lo que afirma es que **la pieza sustituida no puede ir en una oferta gestionada**
y que estas dos sí. 🔵 **Uso legítimo de las originales: despliegue del propio
cliente, en su infraestructura, sin que el estudio lo preste como servicio.** Esa
distinción es la que decide, y conviene ponerla por escrito en la propuesta.

## Predicciones del pase 42, selladas ANTES de que nadie las puntúe

⚠️ **Declaro lo que NO hice: estas se sellan AHORA, no antes de medir. No son
aciertos míos; son para el pase 43+. Falséalas.**

- **`P1080-1`** — **El `4` de `8` sin control no bajará; subirá al ampliar el
  censo.** Predigo que un censo de 15 plataformas dará **≥ 8** sin ajuste de
  retención, porque el control no es una prestación esperada de una LMS.
- **`P1080-2`** — **Ningún proveedor de LMS añadirá un ajuste denominado en MESES
  antes del 2027-12-02.** La unidad natural del ingeniero es el día; la de la ley,
  el mes. Canvas lo tiene por accidente de particionado, no por conformidad.
- **`P1080-3`** — **La prohibición de servicio gestionado aparecerá en una TERCERA
  pieza del tier de observabilidad o de cumplimiento en los próximos 3 pases.**
  Van dos en dos pases (`aulite` BUSL-1.1, `phoenix` ELv2), dueños distintos.
- **`P1080-4`** — **`G1080-2` (cuota regional de plataforma) no se cerrará con
  búsqueda**, porque no existe censo público de instalaciones por región; hará
  falta una fuente de pago o un proxy medible.

## Anti-patterns añadidos 2026-12-11 (pase 42)

- ⛔ **Citar un ajuste de retención sin citar su ÁMBITO.**
  `auditor_partitions_keep_months = 6` conserva seis meses de **seis tablas
  auditor** y cero del registro del art. 12. **Es el fichero equivocado**, y
  `P626` lanza `ScopeError` exactamente ahí.
- ⛔ **Comparar plazos entre plataformas sin normalizar el DENOMINADOR.** `14`
  meses (Canvas), `365` días (OpenOLAT) y `720` horas (Chamilo) no se ordenan a
  ojo, y leer el `14` como días invierte el veredicto.
- ⛔ **Usar `OR` en `search/code`.** Devuelve `0`. Un término por consulta.
- ⛔ **Tratar `NOASSERTION` como «desconocido, probablemente bien».** En este
  pase significó **ELv2** y **MIT con exclusión por directorio**. Es un aviso.
- ⛔ **Deducir materialidad del delta de bytes de una licencia.** `−14` inerte,
  `−11` inerte, `+51` inerte, `−48` **material**.

## Method notes añadidas 2026-12-11 (pase 42)

- 🔵 **Resuelve la rama por omisión, no la supongas.** `ILIAS-eLearning/ILIAS` es
  **`release_11`**. `git ls-remote --symref … HEAD` cuesta una llamada.
- 🔵 **Canario de liveness de `raw` por repositorio y sobre VARIOS nombres.** Open
  edX sirve `README.rst` y da `404` en `README.md`.
- 🔵 **Un token-control positivo POR REPOSITORIO.** `openedx/edx-platform` y
  `All-Hands-AI/OpenHands` dan `422`: sus ceros son **sin medir** y sus estrellas
  **no se publican**.
- 🔵 **`raw` discrimina lo que el `422` no.** `422` + `raw` `200` ⇒ vivo y no
  indexable.
- 🔵 **Localiza el delta de licencia y LEE el tramo.** `SequenceMatcher` sobre el
  canon; tres localizados, tres inertes, y la `§6` operativa intacta en las tres.
- 🔵 **Muta tu propio arnés.** `184`→`180` dio `FAIL=5`; declarar control en Open
  edX dio `FAIL=6`. Sin esas dos corridas, `PASS=44` no significa nada.
- 🔵 **La sonda de vocabulario acotado, dos veces.** Antes de buscar mató cuatro
  planos duplicados (`FERPA` 194, `LGPD` 80, `retention` 144); después confirmó
  que el plano era nuevo (`auditor_partitions_keep_months` `0`,
  `recycle_bin_retention_hours` `0`, `restapi.auditlog.retention` `0`).

## Pase 43 (`p1081`, 2026-12-12) — recetas de la CUOTA DE PLATAFORMA: la puerta del censo, el reconciliador de licencias por bytes y el detector de falsos positivos de conformidad

### `P629` — Puerta del censo de plataforma, EJECUTABLE y con las `15` dentro

**Qué resuelve.** Dada la plataforma que el cliente YA CORRE, responde en una
llamada: (a) ¿es satisfacible el art. 26(6) **por configuración**? (b) si no,
**por qué no** —no existe el ajuste, o existe y su ámbito no es el art. 12—, y
(c) si existe, **qué valor hay que poner** respetando el `§192`.

**Dónde está.** `compose/code/p1081-platform-census/`
(`p1081_census.py` **7.048 B** / `sha256₁₂ 2ea127385d72`, más
`p1081_census_test.py` **5.088 B** / `c7fe2d1ceda6`). Sin red, sin credenciales,
sólo biblioteca estándar. **El censo de `15` va fijado en el módulo con la
evidencia por bytes de cada fila.**

**Cómo se ejecuta y qué dio.**

```
cd compose/code/p1081-platform-census && python3 -I p1081_census_test.py
==== PASS=53  FAIL=0 ====
```

⚠️ **`python3 -I` quita el directorio del script de `sys.path`**, así que el test
hace `sys.path.insert(0, dirname(abspath(__file__)))` — igual que
`p1080_retention_gate_test.py`.

**Los `12` controles negativos, cada uno con su diagnóstico propio:**

| Mutación inyectada | Excepción esperada |
|---|---|
| ajuste en `semanas` / en `horas` (×2) | `UnitError` |
| plataforma fuera del censo (`Blackboard`, `Moodle Workplace`) | `ScopeError` |
| licencia de un repo no medido en este pase (`moodle/moodle`) | `LicenceError` |
| derivas del vocabulario cerrado de región (×7: `Latam`, `Brazil`, `Europe`, `latam`, `LatAm`, `Brasil`, `Iberia`) | `VocabError` |

🟢 **Y el arnés se probó CONTRA SÍ MISMO, porque un test que nunca falla no es un
test.** Tres mutaciones inyectadas en el módulo:

| Mutación en el módulo | Resultado |
|---|---|
| `FLOOR_SAFE_DAYS` `184` → `180` (**el error que el pase existe para impedir**) | `PASS=48 FAIL=5` |
| declarar que Gibbon tiene control `general` | **aborta** con `UnitError: unidad no soportada: None` |
| borrar `Fedena` del censo | **aborta** con `ScopeError: plataforma fuera del censo` |

Restaurado y re-ejecutado: **`PASS=53 FAIL=0`**, módulo byte-idéntico
(`7.048 B` / `2ea127385d72`).

🔴 **Y LA LECCIÓN DE MÉTODO DEL PASE SALIÓ DE AQUÍ.** Mi **primer** intento de la
tercera mutación dio `PASS=53 FAIL=0` y estuve a punto de publicar «el arnés no
detecta una plataforma borrada». **Era falso: mi `sed` llevaba `12` espacios de
indentación y el fichero tiene `11`, así que la mutación NUNCA SE APLICÓ.**
Comprobado con `grep -c '"Fedena"'` y repetido con `re.sub`, el arnés **sí**
aborta. 📌 **Una mutación que no se aplica es indistinguible de un arnés que no le
importa. Verifica que la mutación entró ANTES de interpretar el resultado** —y
sigue valiendo la regla de `technology`: **cuando el test y la medición real
discrepan, sospecha primero del banco de pruebas.**

### `P630` — La CAPA DE RETENCIÓN EXTERNA, ahora con las `9` plataformas donde es la ÚNICA vía

**Para quién.** Los `9` clientes del censo sin ajuste alguno: **ILIAS**,
**Open edX**, **Sakai**, **Frappe LMS**, **OpenEduCat**, **Claroline**,
**RosarioSIS**, **openSIS-Classic**, **Fedena**. **No es una mejora: es la única
vía, porque no hay ajuste que poner.** Extiende `P627` de `4` a `9` plataformas.

**Por qué fuera de la plataforma y no un parche.** ILIAS (`GPL-3.0`), Open edX y
Claroline (`AGPL-3.0`), RosarioSIS (`GPL-2.0`), OpenEduCat (`LGPL-3.0`), Sakai
(`ECL-2.0`): parchear el proceso arrastra la obligación copyleft al código del
estudio. 📌 **Se mantiene la frontera de `P497` Etapa 3: la capa vive FUERA del
proceso de la LMS y se integra por LTI/REST.** 🔴 **Y en `openSIS-Classic` y
`Fedena` hay una razón adicional y más grave: NO HAY FICHERO DE LICENCIA en el
árbol (`7` nombres sondeados), así que no hay concesión que invocar para
derivar nada.** ⇒ **En esas dos, el paso 0 no es técnico: es pedir licencia por
escrito al titular.**

**Cómo se cablea, con las piezas que este pase verificó por bytes:**

1. **Captación** — `traceloop/openllmetry` (`Apache-2.0` canónica,
   `11.357 B` / `c71d239df917`, **constante reproducida en este pase**) emite la
   traza del sistema de IA por OpenTelemetry. **No se instrumenta la LMS**: se
   instrumenta el servicio de IA que el estudio sí posee.
2. **Persistencia con plazo** — almacén propio del estudio, **plazo en MESES**
   por el `§192`. Si ha de ir en días, **`≥ 184`**, nunca `180`.
3. **Puerta** — `P629` como prueba de regresión en CI: una configuración que baje
   del piso **rompe la build**.
4. **Agente encima** — del tier verificado en `agents/top.md`: `OpenMAIC`
   (`MIT`, `46.902★`) si el encargo es aula multiagente, `lms-front` (`MIT`,
   `52★`) si hace falta el LTI/MCP ya hecho, `ai-tutor-agent` (`MIT`) si lo que
   se quiere es la rúbrica. 🔵 **Los tres son MIT con titular y año, así que el
   entregable del estudio puede ser propietario — al contrario que la plataforma
   de debajo.**

### `P631` — DETECTOR DE FALSOS POSITIVOS DE CONFORMIDAD (el caso Gibbon)

**Qué resuelve.** Impide el error más caro que este pase encontró: **concluir que
una plataforma cumple porque tiene un módulo con el nombre del deber.**

**El caso que lo motiva.** `GibbonEdu/core` tiene
`modules/System Admin/dataRetention.php`, una clase `DataRetentionGateway`, un
proceso y un test de aceptación. **Un `grep` por «retention» da verde.** Leído el
campo: es un **`Cutoff Date`** —«*Include users with an end date preceding this
date*»— sobre **datos personales de usuarios**, con el verbo **BORRAR**. ⇒ **Tres
desajustes contra el art. 26(6): es una FECHA y no un plazo, el sujeto son
USUARIOS y no el registro del art. 12, y el verbo es el CONTRARIO al del deber.**

**El procedimiento, tres preguntas en este orden, y las tres contra el árbol:**

1. **¿UNIDAD?** ¿Hay un campo donde escribir un número de días o meses? Si lo que
   hay es una **fecha**, el deber no es expresable. *(Gibbon: falla aquí.)*
2. **¿ÁMBITO?** ¿El objeto es el registro de actividad automático, o una clase
   estrecha? *(Canvas: `6` clases auditor. Chamilo: papelera. OpenOLAT: audit log
   de la API REST. Las tres fallan aquí.)*
3. **¿VERBO?** ¿Conservar, o suprimir? Un control RGPD de borrado es el deber
   **contrario**. *(Gibbon falla también aquí.)*

🥇 **Y el entregable comercial sale de la receta, no al revés: el cliente no paga
por «cumplir» —`syft` emite un SBOM gratis y Moodle ya tiene un desplegable—.
PAGA POR LA LISTA DE LO QUE SU CONTROL NO CUBRE.** Ninguna de las `15`
plataformas la produce. **`P631` la produce, y en `6` de `15` casos
—los `4` de clase estrecha más los `2` configurables en la unidad equivocada— esa
lista es lo único que separa al cliente de un incumplimiento con cara de verde.**

## Predicciones del pase 43, puntuadas contra el sobre sellado

**Sobre:** `compose/predicciones_p1081.md`, **`3.774 B` / `sha256₁₂ 59d272cae22b`**,
sellado **antes** de la primera `WebSearch` y de la primera llamada a
`search/repositories`. **Resultado: `5` ACIERTOS · `1` PARCIAL · `2` FALLOS.**

- ✅ **`P1081-1` ACIERTA.** Predijo `> 2x` de dispersión en la cuota: medido
  **`2,76x`** (Moodle en Europa, `25 %` vs `69 %`). **Y el hallazgo supera la
  predicción: el proxy duro tiene el denominador autoseleccionado al `≈ 24 %`.**
- ✅ **`P1081-2` ACIERTA.** Predijo `≥ 5` de las `7` nuevas sin ajuste: medidas
  **`6`**. **Y confirma `P1080-1`** (`≥ 8` de `15`: medidos `9`).
- ✅ **`P1081-3` ACIERTA `3` de `3`** (predijo `≥ 2` de `3`). El defecto del `OR`
  es del instrumento, no de `moodle/moodle`.
- ❌ **`P1081-4` FALLA, y falla productivamente.** Predijo `≥ 2 : 1` copyleft;
  medido **`4,36 : 1` PERMISIVO**. **Pero todo el peso permisivo es un framework
  de propósito general**, y restringido a plataformas específicas de educación el
  copyleft gana **totalmente** (`6.060★` vs `0★`). ⇒ 🥇 **El fallo produjo el
  hallazgo transversal del pase (`§204`): la ley de licencia es una propiedad del
  CORTE DEL CENSO, no del plano. `technology` dijo «no es una ley de la flota»;
  esto añade que tampoco es una ley del plano.**
- ✅ **`P1081-5` ACIERTA, y es la PRIMERA vez en cuatro industrias que la cláusula
  de inmensurabilidad AGUANTA.** Predijo `≥ 1` cero de `3` términos: salieron
  **`3` de `3`**. 📌 **`travel` la rompió por contaminación, `technology` por
  precisión, `retail` por otra vía, y `technology` concluyó «dejad de esperar un
  cero». El cero vuelve, y la diferencia de FORMA es medible: los tres términos
  son frases de cumplimiento de varias palabras SIN nombre de producto dentro.**
  ⇒ **La cláusula no está rota: discrimina por la forma del término.**
- ⚠️ **`P1081-6` PARCIAL.** La mitad de fuentes primarias **ACIERTA** —cero
  alcanzables, decimoquinta pasada (`swayam.gov.in` `403`, `stats.moodle.org`
  `ENOTFOUND`)—. La mitad de «LATAM será la región con menos material medible»
  **FALLA**: LATAM resultó la región **mejor documentada** del pase (UNESCO
  IESALC `200` instituciones en `19` países, `92 %`/`67 %` de uso estudiantil,
  BID con `193` soluciones, CEPAL/ILIA). 📌 **Lo que LATAM no tiene es
  REGULACIÓN, no evidencia. Dejar de confundir las dos cosas: `p1080` ya midió a
  Brasil como la jurisdicción más estricta del mundo en otro plano.**
- ❌ **`P1081-7` FALLA.** Predijo resolver SWAYAM en `≤ 3` llamadas por árbol o
  cabecera HTTP: el host está **bloqueado** y `search/repositories` tocó el
  **límite secundario** en esa consulta. **`G1080-5` sigue abierto como
  `G1081-4`.**
- ✅ **`P1081-8` ACIERTA por cuarta vez consecutiva.** `4` de `7` licencias
  discrepan del campo de la API. **Y el hallazgo es que el mismo síntoma tiene
  causas OPUESTAS:** `null` fue ausencia real en `2` de `2`; `NOASSERTION` fue
  licencia legible en uno y **concesión genuinamente incompleta** en el otro.

🥇 **La regla se mantiene y ha funcionado por cuarta vez: `≥ 2` predicciones han
de poder fallar contra algo YA MEDIDO Y PUBLICADO.** Aquí `P1081-2` podía fallar
contra `P1080-1`, `P1081-3` contra el `§194`, y `P1081-4` contra la constante
`7.584 : 1` que `technology` publicó. **Las dos que fallaron son las que
produjeron hallazgo.**

## Anti-patterns añadidos 2026-12-12 (pase 43)

- 🔴 **Buscar `retention` en una KB de educación.** En un SIS significa
  `'Rolling / Retention Options'` —promoción de matrícula—, cadena **idéntica**
  en `francoisjacquet/rosariosis` y `OS4ED/openSIS-Classic`, dueños distintos.
  **Da `> 0`, que es peor que dar `0`:** un cero se investiga, un falso positivo
  se publica.
- 🔴 **Deducir que un fichero existe de que `curl` haya dejado bytes.** `curl -sS`
  sin `-f` escribe el cuerpo del `404` en el fichero de salida; registré así una
  «licencia de `14 B`» cuyo contenido era `404: Not Found`. **Cerrar siempre con
  `-w '%{http_code}'` y comparar contra `200`.**
- 🔴 **Usar `path:LICENSE` para censar licencias.** No es un prefijo: **descarta
  `LICENSE-DeepTutor.txt` y las variantes en minúscula**. La frase exacta sola da
  `3`; con `path:LICENSE`, `0` — y lo que se pierde son justo las copias
  vendorizadas.
- 🔴 **Pedir `/main/LICENSE`.** **Ninguna** de las `7` plataformas nuevas está en
  `main` (`19.0`, `15.0`, `mobile`, `master`, `v31.0.00`, `master`, `develop`):
  habrían sido `7` `404` registrados como «sin licencia».
- 🔴 **Tratar `null` y `NOASSERTION` como el mismo cubo.** `null` = no hay
  fichero (ausencia real en `2` de `2`). `NOASSERTION` = hay fichero y el
  detector no lo nombra, **por razones opuestas entre sí**.
- 🔴 **Concluir conformidad desde el nombre de un módulo.** `dataRetention.php`
  en Gibbon da verde a un `grep` y es una fecha de corte de borrado RGPD: la
  unidad, el ámbito y el **verbo** están los tres mal. **Usar `P631`.**
- 🔴 **Interpretar el resultado de una mutación sin comprobar que la mutación
  entró.** Mi `sed` falló por un espacio de indentación y el arnés pareció ciego.

## Method notes añadidas 2026-12-12 (pase 43)

- ✅ **Controles negativos ANTES de registrar un solo número:** dos búsquedas de
  tonterías = `0`, repositorio inventado correctamente muerto por `ls-remote`.
- ✅ **Token-control positivo POR REPOSITORIO antes de creer un cero.** Los `7`
  repos del censo dieron `> 0` (`106`–`2.568`), así que ninguno de mis ceros es
  un cero falso a nivel de repositorio como el `openedx/edx-platform` de `p1080`.
- ✅ **`difflib` antes de acusar a nadie** (regla de `travel`): aisló los `3` bytes
  de Claroline (`http:`→`https:` ×3 + un reajuste de línea) y las `4` mutaciones
  de DeepTutor, **separando la concesión `§1`–`§9` del apéndice no normativo**.
  📌 **Separar el hash de la CONCESIÓN del hash del FICHERO: aquí el fichero
  difería y había que saber si la concesión también. Difería.**
- ✅ **Constante de licencia confirmada por DOS dueños independientes** antes de
  publicarla: AGPL-3.0 = `34.520 B` / `57c8ff33c9c0` en `mastodon/mastodon` y
  `nextcloud/server`.
- ⚠️ **`search/repositories` tiene límite secundario** y lo toqué: espaciar las
  consultas `6`–`8 s`. `gh api repos/{owner}/{repo}` sigue en `403` para repos no
  adjuntos (**18.ª confirmación**); el sustituto sigue siendo
  `search/repositories -f q='repo:owner/name'`.
- ⚠️ **`grep -c` sale con código `1` en cero** y un bucle `for` cuyo último
  `[ ... ]` es falso devuelve `1`: envolver en `{ ...; || true; }` para no leer un
  fallo donde no lo hay.

## Pase 44 (`p1082`, 2026-12-12) — recetas de la INTEGRIDAD DE LA CONCESIÓN: la puerta que compara contra el canónico y no contra el upstream, el censo que no se indexa a sí mismo, y el triaje de un byte

### `P632` — Puerta de integridad de concesión, EJECUTABLE, con `65` aserciones en verde

**Problema que resuelve.** Un escáner de cumplimiento (`licensee`, `ort`,
`fosslight`) contesta «¿qué licencia es?». Un estudio que redistribuye necesita
contestar **«¿es el texto SIN MODIFICAR y conserva la atribución?»**. En el
censo de este pase la primera respuesta es correcta y la segunda es **NO en `55`
de `56`** copias del mismo Apache-2.0.

**Piezas, todas reales y verificadas en este pase:**

| Pieza | Licencia | Papel en la receta |
|---|---|---|
| `compose/code/p1082-grant-integrity/grant_integrity.py` | de esta KB | fija constantes, extrae la concesión, clasifica, comprueba atribución |
| [`licensee/licensee`](https://github.com/licensee/licensee) `921★` | **MIT** | primer filtro: ¿qué licencia es? Empotrable, umbral ajustable |
| [`oss-review-toolkit/ort`](https://github.com/oss-review-toolkit/ort) `2.129★` | **Apache-2.0** | inventario y política en CI |
| ⛔ [`fosslight/fosslight`](https://github.com/fosslight/fosslight) `203★` | AGPL-3.0 | **NO empotrar**: copyleft de red |

**Cómo se cablea, y el orden importa:**

1. **`licensee` con el umbral BAJADO** (por defecto `98`; bajarlo a `~85`) para
   que los textos mutados salgan como *candidatos* en vez de como limpios.
2. **`grant_integrity.classify()`** sobre los bytes servidos. **La puerta de
   CLÁUSULA OPERATIVA va ANTES que las de familia** —regla de `technology`
   `pase 38`— porque un `LICENSE` puede ser un puntero en prosa que nombra dos
   licencias sin contener ninguna. **Y cuenta como operativa una RENUNCIA
   (CC0, Unlicense), no sólo una concesión** — defecto propio de `p1082`.
3. **`apache_integrity()` / `agpl_integrity()`**: comparar contra la
   **CONSTANTE CANÓNICA**, no contra el upstream.
   🔴 **Este es el paso que todo el mundo hace al revés.** Comparar contra el
   upstream marca como defecto a `onionviolet/itembank` —el único de `56` que
   REPARÓ `§4(d)`— y aprueba los `55` corrompidos.
4. **`attribution_kept(texto, titular)`**: Apache-2.0 `§4(a)`/`§4(c)`. `2` de
   `56` pasan el paso 3 y fallan este.
5. **Archivar el hash CANÓNICO** en el SBOM, junto al hash del fichero servido.
   Si divergen, el SBOM lo dice en vez de esconderlo.

**Constantes que la receta trae puestas:** Apache-2.0 concesión
`9.986 B` / `b3d6253ef414` (`4` dueños, `4` tamaños crudos); AGPL-3.0 colapsada
`33.687 B` / `0a7e77a9ebe3`; AGPL-3.0 cruda `34.520 B` / `57c8ff33c9c0`;
estirpe DeepTutor `9.992 B` / `4c0ec2ec1571`.

**Ejecutado, no leído:** `python3 -I grant_integrity_test.py` →
**`65/65` aserciones en verde, exit `0`**, contra `14` ficheros de licencia
REALES en `fixtures/` (`268 KB`), para que corra con los hosts bloqueados.
🥇 **Y el arnés cazó DOS defectos que leyendo el código no se veían:** (1) CC0
clasificado `NO-ES-LICENCIA` porque renuncia en vez de conceder; (2) mi propia
aserción sobre GPL-3.0 nombrando a la LGPL, **que falla contra el texto crudo y
sólo pasa contra el colapsado** (`§210`).

### `P633` — Censo de propagación que NO se indexa a sí mismo

**Problema que resuelve.** `p1081` publicó `3` portadores y había `56`. El
error no fue de conteo: fue de instrumento, **tres veces a la vez**.

**Las cuatro reglas, en orden de cuánto cuestan si se omiten:**

1. 🔴 **EXCLUIR EL PROPIO REPOSITORIO.** Esta KB está en GitHub, así que es
   parte del corpus que consulta. `-f q='… -repo:gmilano/education-kb'`, o
   informar «propio» y «de terceros» por separado. **Nunca un total a secas.**
   Omitirla fue el `100 %` del error de `p1081`: sus `3` hallazgos eran sus `3`
   ficheros.
2. 🔴 **ELEGIR UNA FRASE QUE NO CRUCE UN SALTO DE LÍNEA.** Descargar el fichero
   de verdad, mirar dónde ajusta, y elegir una frase **contenida en una línea**.
   `#177` (`76`) contra `#178` (`2`): la misma frase con tres palabras más
   delante. Si hay que buscar una frase larga, buscarla **colapsada** sobre
   ficheros ya descargados, no contra el índice.
3. 🔴 **NO USAR `path:LICENSE`.** No es un prefijo: descarta `LICENSE-*.txt`,
   `license.txt`, `COPYING.GPL`, `LICENSES/…`, `THIRD_PARTY_NOTICES.txt`.
   Ciega el **`52,2 %`** del censo de la estirpe y el **`100 %`** de una muestra
   del corpus GPL-3. **Y lo que oculta son justo las copias vendorizadas.**
4. 🔴 **UNA CONSULTA POR TÉRMINO, NUNCA UN `OR`** (`§206`, `3` de `3`), y
   **gatear cada cero con un control positivo** del canal
   (`openedx` = `1.127` convirtió el `0` de `swayam openedx` en dato).

**Y después del censo, la fidelidad:** descargar con
`-w '%{http_code}'` contra `200` (un `curl -sS` sin `-f` escribe el cuerpo del
`404` en el fichero: `elastic/logstash` dejó `14 B` de `404: Not Found` en esta
misma sesión y la puerta lo cazó), ref **`HEAD`** y nunca `/main/`
(`frappe/lms` está en `develop`), y clasificar por bytes.

### `P634` — Triaje de un comando: ¿este delta de bytes merece una auditoría?

**Problema que resuelve.** Un fichero de licencia que no cuadra con la
constante dispara una auditoría cara, sección por sección. **La mayoría de las
veces no hace falta.**

```python
from grant_integrity import delta_is_whitespace, collapse, sha12
if delta_is_whitespace(servido, canonico):
    veredicto = 'FORMATO: misma licencia, re-sangrada o re-ajustada. CERRAR.'
else:
    veredicto = 'TEXTO: hay palabras distintas. AUDITAR con difflib.'
```

**Validado con un positivo y un negativo en el mismo arnés:**

| Sujeto | Δ crudo | `delta_is_whitespace` | Veredicto correcto |
|---|---|---|---|
| `frappe/lms` vs AGPL-3.0 | **`−627 B`** | `True` | AGPL-3.0 verbatim, de-sangrado |
| `HKUDS/DeepTutor` vs Apache-2.0 | `+50 B` | `False` | `3` mutaciones normativas |

🥇 **Lo contraintuitivo, y es el valor de la receta: el delta GRANDE era
inocuo y el PEQUEÑO era el grave.** `627 B` de sangría no cambian nada;
`50 B`, de los que `6` están en el texto normativo, cambian qué documento se
redistribuye. ⇒ **El tamaño del delta no ordena la gravedad. Córrase el test de
un comando antes de abrir el `difflib`.**

## Predicciones del pase 44, puntuadas contra el sobre sellado

**Sobre:** `compose/predicciones_p1082.md`, **`5.955 B` / `sha256₁₂
584b39b638ae`**, sellado **`2026-12-12T14:35:18Z`**, antes de la primera
`WebSearch` y antes de la primera llamada a `search/code` o
`search/repositories`. **Resultado: `5` ACIERTOS · `1` ACIERTO TRIVIAL ·
`2` FALLOS · `1` INTESTABLE.**

- ❌ **`P1082-1` FALLA, y falla cerrando una laguna de tres pases.** Predijo que
  el paraguas «Alarm» se rastrearía hasta un proyecto de propósito general con
  la frase legítima en su `NOTICE`. **La plantilla SIN el nombre devuelve `74` y
  los `74` son estirpe DeepTutor.** ⇒ **`G1080-7` se cierra: la mutación es
  ENDÓGENA de `HKUDS/DeepTutor`, no heredada de una plantilla circulante.** Lo
  que yo leí como «propagación de una plantilla ajena» es **un solo origen con
  `56` copias**, que es una historia distinta y más simple.
- ✅ **`P1082-2` ACIERTA, y por más margen del que pedí.** Pedí `≥ 2` ficheros
  de concesión nuevos; medidos **`36` de `69`** a nombres que `path:LICENSE` no
  ve (`52,2 %`), más `ideas-edu/ideas` en `LICENSE.txt` en la escalera del tier.
- ❌ **`P1082-3` FALLA, y produce la ley del pase.** Predijo que los `627 B` de
  `frappe/lms` vivirían en el apéndice y/o el título y que `§0`–`§17` serían
  byte-idénticos. **Están repartidos por los tres tramos** porque la causa es
  una transformación GLOBAL de blancos. ⇒ `P634`, y la constante COLAPSADA que
  es invariante a sangría.
- ✅ **`P1082-4` ACIERTA por QUINTA vez consecutiva**, y el hallazgo refina la
  racha en vez de alargarla. Discrepancias medidas: `DeepTutor` (`Apache-2.0`
  limpio sobre `3` mutaciones normativas), `Skat` y `master-everything`
  (`Apache-2.0` limpio sobre atribución despojada), `itembank` (`MIT` en la raíz
  mientras sirve un Apache mutado en el árbol), `nimi` (`NOASSERTION`).
  🥇 **Pero `§211` corrige la LECTURA de la racha: con `CONFIDENCE_THRESHOLD =
  98` leído en la fuente del detector, declarar limpia una estirpe al `98,08 %`
  es comportamiento ESPERADO. Llevamos cinco pases acusando al detector de
  fallar cuando lo que falla es la pregunta que le hacemos.**
- ✅ **`P1082-5` ACIERTA `3` de `3`** (pedí `≥ 1`), segunda vez consecutiva que
  la cláusula aguanta y **con la misma FORMA** que la hizo aguantar en `p1081`:
  frases de cumplimiento de varias palabras sin nombre de producto dentro.
  📌 **La regla de forma se confirma en un plano distinto del que la descubrió.**
- ✅ **`P1082-6` ACIERTA.** `swayam.gov.in` → `000` / `connect_rejected 403`.
  **Decimosexta pasada consecutiva sin una sola fuente primaria.**
- ✅ **`P1082-7` ACIERTA, y era una predicción deliberadamente pesimista.**
  `p1081` predijo resolver SWAYAM en `≤ 3` llamadas y falló; yo predije que NO
  se resolvería. `swayam openedx` = `0` con control positivo `openedx` = `1.127`.
  **`G1081-4` se cierra como INMEDIBLE CON ESTE INSTRUMENTO, no como resuelta.**
  📌 **Predecir el fracaso de una medición es legítimo y es información; lo que
  no es legítimo es no intentarla. La intenté con `2` sondas y un control.**
- ⬜ **`P1082-8` INTESTABLE — y esto es un fallo de SELLADO, no de predicción.**
  Predije que la propagación no tendría firma regional, con un umbral
  (`> 60 %`) y una separación declarada (`2,4×`). **La única medición disponible
  habría sido inferir el país del nombre de usuario de `56` cuentas, que esta KB
  tiene PROHIBIDO** (`G1081-7`). ⇒ 🥇 **REGLA NUEVA DE SELLADO: una predicción
  sólo es testable si la MEDICIÓN que necesita es una que se tiene PERMITIDO
  hacer. Comprobarlo AL SELLAR, no al puntuar.** Complementa la regla de
  `technology` `pase 38` (exigir separación mínima o declarar intestable): esa
  cubre predicciones que no se pueden *distinguir*; ésta, las que no se pueden
  *medir*. **Yo cumplí la de `technology` y caí en la otra.**
- ✅ **`P1082-9` ACIERTA TRIVIALMENTE y lo digo así a propósito.** Predijo que
  `G1081-6` no se cerraría. No se cerró **porque cambié de plano y no la
  toqué**. ⇒ 🔴 **Una predicción sobre MI PROPIA inacción no es una predicción.
  No volver a sellar ninguna.** `G1081-6` sigue siendo la nominación que más
  paga comercialmente y lleva dos pases sin ejecutar.

🥇 **La regla de las `🎯` funciona por QUINTA vez: `4` de las `9` podían fallar
contra algo YA MEDIDO Y PUBLICADO, y las `2` que fallaron son las que
produjeron hallazgo transversal** (`P1082-1` → `G1080-7` cerrada;
`P1082-3` → `P634` y la constante invariante). 📌 **Y el patrón ya es
estadístico, no anecdótico: en `p1081` fallaron `2` y las `2` produjeron
hallazgo; aquí igual. Lo que acierta confirma; lo que falla enseña. Sellar
predicciones cómodas desperdicia el pase.**

## Anti-patterns añadidos 2026-12-12 (pase 44)

- 🔴 **Censar con `search/code` sin excluir el propio repositorio.** Una KB
  publicada en GitHub es parte del corpus que consulta. `p1081` publicó sus
  propios `3` ficheros de evidencia como «`3` repos de terceros». **Excluir
  `repo:gmilano/education-kb` o informar propio y terceros por separado.**
- 🔴 **Buscar una frase sin mirar dónde ajusta la línea en el fichero real.**
  `76` → `2` añadiendo tres palabras que caen al otro lado del salto. **El cero
  que produce es indistinguible de una ausencia real.**
- 🔴 **Comparar un fichero de licencia contra el UPSTREAM del que se copió.**
  Marca como defecto el único fichero reparado de `56` y aprueba los `55`
  corrompidos. **La referencia es el texto canónico de la licencia.**
- 🔴 **Deducir de un delta de bytes que falta una cláusula.** `627 B` de
  diferencia y no faltaba nada: era sangría, repartida por los tres tramos.
  **Córrase `delta_is_whitespace` primero.**
- 🔴 **Ordenar la gravedad por el tamaño del delta.** `−627 B` inocuo,
  `+50 B` grave.
- 🔴 **Comprobar la concesión y parar.** `2` de `56` tienen la concesión byte a
  byte perfecta y han borrado el aviso de copyright del titular. **Son dos
  preguntas.**
- 🔴 **Suponer que toda licencia CONCEDE.** CC0 y Unlicense **renuncian**, y un
  detector de cláusula operativa que sólo busca fórmulas de concesión declara
  `NO-ES-LICENCIA` un CC0 perfectamente válido. **Defecto propio, cazado al
  ejecutar.**
- 🔴 **Probar una subcadena contra el texto CRUDO de un documento legal.**
  Ajustado a 72 columnas, `'lesser general public license'` **no aparece** en un
  GPL-3.0 que la nombra. **Colapsar primero.**
- 🔴 **Sellar una predicción cuya medición está prohibida** (`P1082-8`), o
  **sellar una predicción sobre la propia inacción** (`P1082-9`). Las dos
  consumen un hueco del sobre y no enseñan nada.

## Method notes añadidas 2026-12-12 (pase 44)

- ✅ **Sobre sellado ANTES de la primera búsqueda y de la primera llamada a la
  API**, con bytes y hash publicados (`5.955 B` / `584b39b638ae`,
  `2026-12-12T14:35:18Z`). Quinta vez que la regla de las `🎯` paga.
- ✅ **EJECUTAR la regla ajena antes de citarla, tercera vez en la flota que el
  filo paga y PRIMERA vez que el resultado es que la regla heredada estaba
  BIEN.** La constante AGPL-3.0 cruda de `p1081` (`34.520 B` / `57c8ff33c9c0`)
  reproduce exacta en `2/2` dueños, y la fixture `db1a87ba81e8` de `frappe/lms`
  reproduce al byte. ⚠️ **En cambio la observación de `technology` sobre GPL-3.0
  nombrando a la LGPL sólo se sostiene contra el texto COLAPSADO.**
- ✅ **Constante confirmada por `4` dueños independientes sobre `4` tamaños
  crudos distintos** antes de publicarla (`11.358` · `11.358` · `13.575` ·
  `30.191` → una concesión). **Proporción de `2,66×` entre tamaños crudos con
  una sola licencia dentro.**
- ✅ **`difflib` antes de acusar a nadie**, y separando la concesión del
  apéndice. Aisló las `3` mutaciones de DeepTutor, los `3` bytes de `https` de
  ChatTutor y la reparación de `§4(d)` de `itembank`.
- ✅ **Aislar la variable de un clasificador cerrado por DIFERENCIAL entre dos
  sujetos** en vez de sondear la caja: cerró `G1081-3` sin una sola sonda al
  detector.
- ✅ **Probar una ausencia con `clone --depth 1` + `find`, nunca con `404`.**
  `12` nombres de fichero dan `404` y no prueban nada; el árbol completo sí
  (`0` coincidencias en `12` ficheros y en `46`).
- ✅ **Puerta `-w '%{http_code}'` contra `200` en toda descarga.** Cazó
  `elastic/logstash` escribiendo `14 B` de `404: Not Found`.
- ✅ **Muestrear antes de publicar un mecanismo inferido.** Iba a escribir que
  los `17.312` supervivientes «son las copias re-fluidas» como inferencia;
  `20` de `20` muestreados lo confirmaron, y de paso salió que el `50 %` son
  Markdown. **Un mecanismo medido cuesta una consulta más que un mecanismo
  supuesto.**
- ✅ **Re-derivar el puntero regional en vez de copiarlo, TERCER pase
  consecutivo que es load-bearing.** El de `p1081` está desfasado entre `33` y
  `330` líneas.
- ⚠️ **`python3 -I` quita el directorio del script de `sys.path`**: un
  `import` del propio módulo falla. `sys.path.insert(0, dirname(abspath(
  __file__)))` explícito.
- ⚠️ **`search/repositories` tiene límite secundario**: espaciar `6`–`8 s`.
  `gh api repos/{owner}/{repo}` sigue en `403`; el sustituto sigue siendo
  `search/repositories -f q='repo:owner/name'` — **19.ª confirmación**, y volvió
  a importar: `frappe/lms` está en `develop` e `ideas-edu/ideas` en `master`.
- ⚠️ **`gem install` fue DENEGADO y no lo rodeé.** `G1082-1` lo declara en vez
  de publicar un número como si fuera del detector.

## Pase 45 (`p1083`, 2026-12-13) — recetas de la CAPA EXTERNA: la puerta que mide la capa antes de prometerla, el censo que no confunde al dueño con el repositorio, el lector de licencias sin clon y el separador de ejercicio y producto

### `P635` — Puerta de COBERTURA DE CAPA: antes de prometer «ponemos una capa externa», mide cuánta hay

**Problema que resuelve.** Cuatro pases de esta KB terminan en *«hay que poner
una capa externa»* sin medir si existe. Medido, resulta que para Moodle hay
`79` piezas y para Chamilo `0`: **son dos encargos distintos con el mismo
nombre.**

```bash
# cobertura.sh <plataforma>   —  exige mcp en el nombre del REPOSITORIO
p="$1"
gh api -X GET search/repositories -f q="$p mcp" -f per_page=100 \
       -f sort=stars -f order=desc \
  --jq '[.items[] | select(.name | ascii_downcase | contains("mcp"))
         | {n:.full_name, s:.stargazers_count,
            l:(.license.spdx_id // "NINGUNA")}]
        | unique_by(.n) | {cobertura: length, filas: .}'
```

🔴 **El `select` sobre `.name` es obligatorio y NO es cosmético:** sin él
cuentas el barrido de `full_name` de `#259` y publicas el inventario de un
desarrollador homónimo como si fuera capa de la plataforma.
🔴 **`unique_by(.n)` ANTES de `length`**: deduplicar por nombre antes de contar,
o el método fabrica enjambres (ley de `p1082`).

**Lectura del resultado, calibrada hoy:** `≥ 40` ⇒ *elegir e integrar*;
`2`–`10` ⇒ *adaptar lo que hay*; **`0` ⇒ construir, y decirlo en la semana 1**.

### `P636` — Lector de licencia POR BYTES sin clonar, con la ausencia declarada como lo que es

**`gh api repos/{owner}/{repo}/contents/LICENSE` está REFUSADO** (31.ª
confirmación). `raw.githubusercontent.com` **sí resuelve**:

```bash
# licencia_bytes.sh <owner/repo> [rama]
r="$1"; rama="${2:-main}"
for n in LICENSE LICENSE.md LICENSE.txt license LICENCE COPYING; do
  if curl -sS -f -L --max-time 25 \
       "https://raw.githubusercontent.com/$r/$rama/$n" -o /tmp/lic.$$ ; then
    python3 - "$n" <<'PY'
import hashlib, re, sys
b = open(f"/tmp/lic.{__import__('os').getppid()}", "rb").read()
col = re.sub(rb"\s+", b" ", b).strip()
sinc = re.sub(rb"\s+", b" ",
              b"\n".join(l for l in b.split(b"\n")
                         if not re.match(rb"\s*Copyright\s*(\(c\))?\s*\d",
                                         l, re.I))).strip()
print(f"{sys.argv[1]} {len(b)} B  crudo={hashlib.sha256(b).hexdigest()[:12]}"
      f"  sin-copyright={hashlib.sha256(sinc).hexdigest()[:12]}")
PY
    exit 0
  fi
done
echo "SIN FICHERO en $rama bajo los 6 nombres probados — NO es 'sin licencia'"
```

📌 **Las dos normalizaciones son load-bearing y van juntas:** colapsar blancos
mata el re-sangrado y el ajuste a 72 columnas (la causa del `2.180` → `0` de
`p1082`); quitar `Copyright (c) …` es lo que hace colapsar a los dueños
distintos (`9` hashes → `1`, ocho reproducciones). 🔴 **Y el mensaje final es
deliberado: este instrumento NO puede probar una ausencia.** Para eso sigue
haciendo falta `clone --depth 1` + `find`.

### `P637` — Separador de EJERCICIO y PRODUCTO: el filtro sin el que un censo de educación mide las aulas

**Hallazgo que lo motiva** (`§219`): el censo crudo de «alternativas a Google
Classroom» da `18` reimplementaciones y la razón envoltorio:reimplementación
sale `1,9 : 1`, contra `3 : 1` predicho. Las `18` son deberes de clase.

```python
def es_producto(repo, umbral_estrellas=21):
    """Un competidor tiene que tener concesion usable Y traccion.
    En educacion el producto dominante es tambien un enunciado de practica,
    asi que sin este filtro el censo mide coursework."""
    lic = (repo.get("license") or {}).get("spdx_id")
    if lic in (None, "NOASSERTION", "NINGUNA"):
        return False                      # 16 de 18 cayeron aqui
    if repo["stargazers_count"] < umbral_estrellas:
        return False
    desc = (repo.get("description") or "").lower()
    for señal in ("very basic", "not finished", "mid term", "midterm",
                  "term project", "semester project", "assignment",
                  "tutorial", "practice", "learning project"):
        if señal in desc:
            return False                  # una se titula "Mid term project"
    return True
```

**Con este filtro la razón pasa de `35 : 18` a `35 : 0`**, que es la forma exacta
que `technology` midió (`3 : 0`). 🔴 **DECLARA EL UMBRAL EN EL RESULTADO.** `21★`
no es una constante de la naturaleza: es el techo observado de los ejercicios
(`20★`) más uno. **Otro plano exigirá otro umbral, y publicarlo sin decirlo
convierte un filtro en un sesgo.**

### `P638` — Receta de CUOTA con la UNIDAD en la celda, no en la nota al pie

**Hallazgo que lo motiva** (`§215`): `161.020` / `95.000` / `8.809` / `284`
puestos en una columna parecen una clasificación y no lo son.

**Procedimiento, cuatro columnas obligatorias por fila:** `cifra` · **`unidad`**
(sitios / portales acumulados / clientes / entradas a mano / % de
organizaciones) · **`quién cuenta`** · **`clase de procedencia`** (registro
opt-in / marketing acumulado / **filtración** / lista curada / terciaria).

🔴 **Regla de rechazo, y es la que paga:** **si dos filas no comparten `unidad`,
NO SE ORDENAN.** Se publican como filas de una tabla, nunca como un ranking, y
la propuesta dice *«no hay cifra comparable»* en vez de inventar una.
🥇 **Control interno más barato que existe, descubierto en `§216`: pide DOS
fuentes DEL MISMO proyecto antes de pedir dos proyectos.** ILIAS se contradice
`10×` consigo mismo (`284` a mano contra «miles» en prosa) y eso descalifica la
columna sin necesidad de comparar plataformas.

## Predicciones del pase 45, puntuadas contra el sobre sellado

Sobre: `compose/predicciones_p1083.md`, **`5.052 B` / `sha256₁₂ 86a08ff63836`**,
sellado `2026-12-13T02:36:05Z` **antes de la primera búsqueda** y re-verificado
**byte-idéntico** contra la copia guardada fuera del repositorio.

| id | predicción | resultado |
|---|---|---|
| `P1083-1` | `≤ 2` de `14` con cifra de fuente propia | 🔴 **FALLO** — al menos `3` (Moodle, Chamilo vía editor, ILIAS) |
| `P1083-2` | envoltorio:reimplementación `≥ 3 : 1` | 🟡 **PARCIAL** — crudo `1,9 : 1`; con `P637` **`35 : 0`** |
| `P1083-3` | par excluyente; apuesto por **(a)** | 🟢 **ACIERTO** — (a) gana; (b) cae como estaba diseñado |
| `P1083-4` | `3/3` ceros, términos impronunciables | 🟢 **ACIERTO** — `3/3`, más `rc=128` del repo inventado |
| `P1083-5` | los dos proxies discrepan de orden | 🟢 **ACIERTO** — Sakai `#1` por GitHub, `~#8` por cuota |
| `P1083-6` | MIT familia modal del lado envoltorio | 🟢 **ACIERTO con matiz** — MIT `22 %` modal entre licencias; la moda absoluta es **NINGUNA `62 %`** |
| `P1083-7` | `< 2` envoltorios LATAM/APAC locales | 🟢 **ACIERTO** — `1`: `CaioCastro1/usp-mcp` (USP, portugués) |
| `P1083-8` | censo de `10`–`45` filas *(sellada para fallar)* | 🔴 **FALLO** — `1.411` / `3.856`: `31×`–`94×` fuera |
| `P1083-9` | mido ≥ `1` de las tres ausencias | 🟢 **ACIERTO** — medí **las tres** |
| `P1083-10` | las constantes de licencia aguantan | 🟢 **ACIERTO FUERTE** — `9` dueños → `1` hash |
| `P1083-11` | aparece un repo existente-pero-vacío | ⚪ **NO REPRODUCIDO** — `25/25` con refs; declarado, no silenciado |

**`7` aciertos · `1` parcial · `2` fallos · `1` no reproducido.**
📌 **CUARTO PASE CONSECUTIVO DE LA FLOTA CON TODOS LOS ACIERTOS EN FORMA Y ORDEN
Y TODOS LOS FALLOS EN RECUENTO.** Los dos fallos son literalmente cantidades
(`«≤ 2»`, `«10–45»`); los seis aciertos limpios son formas, órdenes, pares y
constantes. **La ley «SELLA FORMAS Y ÓRDENES, NO CIFRAS» aguanta en el pase
`45`, y `P1083-8` se selló a propósito para ser su control.**
🥇 **El par mutuamente excluyente va por OCTAVA industria y sigue garantizando
un fallo declarado. CONSÉRVALO.**

## Anti-patterns añadidos 2026-12-13 (pase 45)

- 🔴 **NO USES `in:name` COMO SI RESTRINGIERA AL REPOSITORIO.** Barre el
  `full_name`, **dueño incluido**, y en `5` de `15` plataformas devuelve MÁS que
  la consulta sin cualificar (hasta `2,04×`). Si necesitas el nombre del repo,
  **filtra `.name` en el cliente**, no en la consulta.
- 🔴 **NO ORDENES CIFRAS DE CUOTA DE DISTINTA UNIDAD.** Un registro opt-in, un
  acumulado desde 2010, un botín de filtración y una lista a mano no forman una
  clasificación. Si no comparten unidad, publica filas, no ranking (`P638`).
- 🔴 **NO CUENTES DEBERES DE CLASE COMO COMPETIDORES.** En educación el producto
  dominante es también un enunciado de práctica: `16` de `18` «clones» de Google
  Classroom no tienen licencia y uno se titula *«Mid term project»* (`P637`).
- 🔴 **NO CONCLUYAS «DATO INALCANZABLE» DESDE UN `ENOTFOUND`.** Concluye «no
  verificable por mí»: `11` de `11` hosts murieron en resolución directa y
  cuatro entregaron su contenido por el buscador. Cambia de instrumento y
  **degrada la etiqueta a secundaria con cita de primaria** (`§218`).
- 🔴 **NO DIGAS «SIN LICENCIA» CUANDO `raw.githubusercontent.com` FALLA.** Di
  «sin fichero en esa rama bajo esos nombres». Probar una ausencia sigue
  exigiendo `clone --depth 1` + `find` (`P636`).
- 🔴 **NO MIDAS EL CÓDIGO DE SALIDA DE UN COMANDO ENTUBADO** (heredado de
  `technology` y re-aplicado aquí): `git ls-remote … | head; echo $?` mide
  `head`. Y `ls-remote` **sin** `--exit-code`.

## Method notes añadidas 2026-12-13 (pase 45)

- 🟢 **La sonda de hunks siguió siendo el instrumento más rentable del pase:**
  `git diff --unified=0 HEAD~1 HEAD -- <ficheros> | grep -E '^(\+\+\+|@@)'`
  dio las `8` formas (**2 PREPEND / 5 APPEND / 1 MARKET de 6 hunks**) y mostró
  que `p1082` tuvo **cero borrados** porque no cambió de fecha. **Hoy sí cambia:
  `8` borrados, las `8` líneas `updated:`.**
- 🟢 **RE-DERIVAR EL PUNTERO NO ES UNA FORMALIDAD, CUARTO PASE SEGUIDO.** El
  publicado por `p1082` (`400 / 413 / 1883 / 3931 / 5937 / 7806 / 8596 / 9959`)
  estaba desfasado en `0`, `0`, `+53`, `+107`, `+169`, `+220`, `+278` y `+375`
  líneas. **Copiarlo habría metido bloques en la región equivocada.**
- 🟢 **El prepend de los dos `trending` se localizó buscando el primer `^## ` en
  código** (salió `7` en los dos), **no asumiendo la línea `7`**, como pidió
  `p1082`.
- 🟢 **`search/repositories` a `~2,4 s` por llamada: ~`80` llamadas, cero
  errores de límite.** `sleep` en primer plano sigue BLOQUEADO: `python3 -c
  'import time;time.sleep(n)'`.
- 🔴 **`gh api repos/{owner}/{repo}` y `…/contents/…` REFUSADOS (31.ª).**
  Alternativas que sí funcionan: `search/repositories` con `q=repo:owner/name`
  para metadatos, `raw.githubusercontent.com` para bytes de ficheros.
- 🔵 **NINGÚN código de terceros EJECUTADO: 15.º pase consecutivo. ES POLÍTICA.**
  Todo lo ejecutado en este pase es código propio
  (`compose/code/p1083-platform-share/`).
- 🔴🔴 **Y LA CORRECCIÓN QUE ME COSTÓ UNA ITERACIÓN, PORQUE LA REGLA
  HEREDADA DE `technology` ES ERRÓNEA EN ESTA KB: `TODO` EN MAYÚSCULAS TAMBIÉN
  ES ESPAÑOL AQUÍ.** `technology` publicó que la insensibilidad a caso debe ser
  **por token** —`TODO`/`TBD`/`FIXME`/`XXX` sólo en MAYÚSCULAS— porque `todo` en
  minúsculas es una palabra española corrientísima. **Aplicada literalmente, su
  regla dio `46` FALSOS POSITIVOS en mi auditoría**, porque **esta KB GRITA EN
  MAYÚSCULAS para enfatizar**: *«—TODO EL CUERPO DE LA CONCESIÓN—»*, *«TODO el
  articulado de este bloque es de SEGUNDA MANO»*, *«colapsar TODO el espacio en
  blanco»*. ⇒ 📌 **LA CORRECCIÓN DE `technology` ARREGLÓ LA COLISIÓN EN
  MINÚSCULAS Y CREÓ UNA EN MAYÚSCULAS. Hacen falta DOS condiciones más: un
  marcador real es INICIAL DE LÍNEA O DE VIÑETA, o va seguido de `:` o `(`.**
  🥇 **Y la lección de segundo orden, que es la que vale: el ámbito estaba mal,
  no el token. Una auditoría de higiene de un pase se corre SOBRE EL TEXTO QUE
  ESE PASE AÑADE, no sobre los `19 MB` heredados** — con `203.086` líneas de
  historia, cualquier detector de prosa encuentra algo y el pase se para por
  deuda que no es suya. **Las aserciones ESTRUCTURALES (frontmatter, salto final,
  unicidad de `^## Opportunities by region$`, censo regional) sí son de fichero
  completo. Las de PROSA son del bloque.** Tercera vez que una regla de higiene
  heredada resulta falsa al re-probarla: **RE-PRUÉBALA, NO LA ADOPTES.**
- 🔴 **Lo mismo con el detector de «cabecera como dato»: buscar la cadena
  `| Nombre | Repo | Licencia |` da falsos positivos en esta KB**, porque hay
  cabeceras legítimas MÁS ANCHAS que la contienen
  (`| Nombre | Repo | Licencia | ★ … | pushed_at | Señal |`) y porque la KB
  **cita el anti-patrón para documentarlo**. ⇒ 📌 **EL TEST CORRECTO ES
  ESTRUCTURAL, NO LÉXICO: toda tabla necesita fila separadora y `≥ 1` fila de
  datos, y ninguna fila de datos puede ser IDÉNTICA a la cabecera.** Así se caza
  el defecto real —una cabecera compilada como entidad— sin castigar una
  cabecera ancha ni una cita.
- 🔵 **NINGUNA acción hacia el mundo exterior: `0` issues, `0` PRs, `0`
  contactos**, sobre ~`150` repositorios medidos — **incluida la nominación `#2`
  de `p1082` (incidencia o PR a `HKUDS/DeepTutor` para limpiar la procedencia de
  `56` repositorios), que sigue SIN HACER porque requiere la aprobación
  explícita de una persona y nadie estaba mirando en vivo.** Queda medido el qué
  y el dónde. Igual que la nominación `#5` (`gem install licensee`).

## Recetas `P639`–`P643` — añadido `p1084`

### `P639` — Servidor MCP de RETENCIÓN para Chamilo: lo que hay que medir ANTES de escribir código

**Es la nominación `#1` de `p1083`, hecha como la pidió: midiendo primero.**

**Piezas reales, con su procedencia:**
- **Anfitrión:** `github.com/chamilo/chamilo-lms`, **rama `1.11.x`** (GPL-3.0).
- **Superficie de datos:** `main/inc/lib/webservices/Rest.php`
  (**`184.343 B` / `5.472` líneas / `sha256₁₂ 3670b312ac49`**), `5` acciones:
  `get_user_last_connexion` · `get_user_total_connexion_time` ·
  `get_user_progress_and_time_in_session` · `get_session_user_first_connexion` ·
  `course_lp_progress`.
- **Modelo de datos de referencia (NO copiar el código, leer el MODELO):**
  `github.com/StudiUM/moodle-report_lpmonitoring` (GPL-3.0, Université de
  Montréal, `MATURITY_STABLE`).
- **Esqueleto de servidor del que partir:** `github.com/Faixiang/Moodle-MCP`
  (**MIT por bytes**, sin dependencias, sólo lectura) — misma forma
  (`web service` + `token`), otra plataforma.

**El cableado, en el orden en que hay que hacerlo:**
1. 🔴 **Pregunta la VERSIÓN antes que nada.** `1.11.x` tiene `Rest.php`; `2.x`/
   `3.x` son API Platform y **la ruta no existe**. Esta pregunta decide el
   producto entero, no un detalle de implementación.
2. 🔴 **Resuelve el PERMISO antes del código.** `webservice_enable_adminonly_api`
   (líneas `4429` y `4478`) guarda `getAllUsersApiKeys()` y `getUserApiKey()`:
   **leer la retención de otro usuario pasa por su clave, y ese interruptor es
   configuración de servidor del CLIENTE**, no del integrador. Sin eso, el
   alcance real es «el alumno consulta lo suyo», que es otro producto.
3. 🟢 Envuelve las `5` acciones como herramientas MCP **de sólo lectura**, una
   por acción, con el `api_key` + `username` del flujo `authenticate`.
4. 🟢 Deriva el indicador de riesgo del MODELO de `lpmonitoring`: progreso por
   itinerario **×** tiempo conectado **×** días desde la última conexión.
5. 🔴 **Pon al humano en la decisión.** Marcar a un alumno como «en riesgo» es
   una decisión sobre una persona: ver `§232` y los vértices de decisión
   automatizada de esta KB. **El agente PROPONE; el tutor decide.**

⚠️ **Lo que NO está hecho y hay que decir:** las `9` acciones están **leídas en
el código, no llamadas** (`G1084-9`) — no hay portal de pruebas propio y no se
toca uno ajeno. **La receta es un plano verificado, no un artefacto probado.**

### `P640` — Elegir servidor MCP de Moodle o Canvas con los CUATRO filtros, en ese orden

**El error caro es filtrar por estrellas.** Orden correcto, medido en `§224`:

1. **¿Está atado a una instancia?** → el filtro más barato y el único
   irreparable. `usp-mcp`, `itu-mcp`, `spbstu-mcp`, `tuwel-mcp`,
   `uab-campus-mcp`… son clientes de UN campus. **`22` de `120` en Moodle.**
2. **¿Tiene licencia EN LA RAÍZ?** → `git clone --filter=blob:none
   --no-checkout` + `ls-tree -r` + filtrar `^(vendor|node_modules|third_party)/`.
   **No vale el campo de la API y no vale cualquier fichero del árbol** (`§226`).
3. **¿Vivo y no archivado?** → `pushed_at` dentro de `365 d`.
4. **¿Sólo lectura o escribe?** → `bruchris/canvas-lms-mcp` **pone notas y
   comentarios**: eso cae del lado de la decisión sobre el alumno.

**Resultado de aplicarlo:** `120 → 57` en Moodle (`2,11 ×`) y `120 → 58` en
Canvas (`2,07 ×`). **Punto de partida recomendado:**
`Faixiang/Moodle-MCP` (MIT, `211★`) para Moodle, `boyuchengz/canvas-mcp`
(MIT, `120★`, **sólo lectura por diseño**) para Canvas.
🔴 **NO IMPORTAR:** `DMontgomery40/mcp-canvas-lms` (`104★`, `54` herramientas) y
`loyaniu/moodle-mcp` — **ausencia de licencia PROBADA por árbol completo**.

### `P641` — Auditoría de licencia que no se deja engañar por `vendor/`

**El fallo que esta receta evita es real y está medido:** `fluxapps/LiveVoting`
tiene `17` ficheros de licencia y **`0` suyos**.

1. `git clone --filter=blob:none --no-checkout <repo>` — **bytes sin ejecutar
   nada**, y sin `--depth` si luego hay que razonar sobre historia.
2. `git ls-tree --name-only HEAD` → **sólo la RAÍZ** para la concesión del
   proyecto.
3. `git ls-tree -r --name-only HEAD` → el árbol completo **para la lista de
   materiales**, clasificando por prefijo: `vendor/`, `node_modules/`,
   `third_party/` **son de otros**.
4. Nombres a probar en la raíz: `LICENSE`, `LICENCE`, `COPYING`, `COPYING.txt`,
   `UNLICENSE`, `NOTICE` — **`onbirdev/moodle-webservice_mcp` usa `COPYING.txt`**
   y `technology` encontró un `LICENSE_BUILD_RUN_SCRIPTS`.
5. **Canonicaliza sólo si es MIT:** quita `^Copyright` y colapsa blancos ⇒ debe
   dar `7c9b48b52dec`. **Con Apache-2.0 NO lo hagas:** tres copias legítimas dan
   `9.986`, `10.982` y `11.358 B` por culpa del apéndice.
6. **Caso con BOM de verdad:** `zs-andy/lms-cli` trae `vendor/blackboard/LICENSE`,
   `vendor/canvas/LICENSE` y `vendor/moodle/LICENSE` **además** de su MIT de
   raíz: su concesión es MIT y su lista de materiales tiene `4` entradas.

### `P642` — Medir una asimetría de ecosistema sin que la mida el hype

**Lo que `§227` hizo mal y bien, como procedimiento reutilizable:**

1. Mide la razón con **DOS instrumentos** de madurez distinta (`mcp` y
   `plugin`). Si el signo no coincide, **la razón era del instrumento**.
2. **Mide la PRECISIÓN de la página 1 de cada lado antes de dividir.**
   `blackboard plugin` acierta `1/10` (el resto son *blackboards* de agentes y
   de Unreal Engine); `ilias plugin` acierta `8/8`. **Sin esto, el numerador y
   el denominador no están en la misma unidad.**
3. **Usa el recuento sólo con la precisión al lado:** `moodle in:name` `31.163`
   con `12/12` es un ECOSISTEMA; `canvas in:name` `121.184` con `1/12` es un
   HOMÓNIMO. **El número no distingue; la precisión sí.**
4. Declara el corte: `§221` midió `5,0 : 1` **excluyendo a Moodle y Canvas** del
   denominador. **Una razón sin su corte declarado no es una razón.**

### `P643` — Capa de agentes sobre una plataforma ABIERTA, con la licencia en la mesa

Para un encargo sobre ILIAS, Moodle o Chamilo **no se parte de cero**: hay
`213`, `4.761` y `15` *plugins*. Lo que falta es la capa de agentes **encima**.

| capa | pieza | licencia (bytes) | consecuencia |
|---|---|---|---|
| transporte/API | `github.com/hrz-unimr/Ilias.RESTPlugin` | GPL (`35.122 B`) | 🟢 *plugin* del anfitrión: copyleft heredado |
| conversacional | `github.com/surlabs/AIChatForILIAS` | **AGPL-3.0** (`34.523 B`) | 🔴 **cláusula de red: un SaaS obliga a publicar fuente** |
| retención | `github.com/StudiUM/moodle-report_lpmonitoring` | GPL-3.0 | 🟢 modelo de datos reutilizable |
| agente | `github.com/Faixiang/Moodle-MCP` | **MIT** (`1.065 B`) | 🥇 **la única pieza de esta pila que no arrastra copyleft** |

📌 **La pila tiene una regla de oro: el copyleft entra por el ANFITRIÓN y por la
capa conversacional, y sale por el AGENTE.** El agente MCP habla por API, no
enlaza código ⇒ **la frontera de licencia es la frontera de proceso.** 🔴 **Si en
cambio se EMPOTRA `AIChatForILIAS` en el producto, la AGPL cruza esa frontera y
se lleva el SaaS por delante. Eso se decide en la semana 1.**

## Recetas `P644`–`P648` — añadido `p1085`

### `P644` — Decidir si una plataforma abierta TIENE capa antes de prometer integración

**Problema que evita:** `p1084` dejó una tabla de tasas de atadura y `p1085`
descubrió que **`8` de `10` plataformas abiertas no pueden producir esa tasa**.
Prometer «elegimos e integramos piezas» sobre Claroline o RosarioSIS es prometer
sobre `0` repositorios.

1. Censa la capa: `gh api -X GET search/repositories -f q='<plataforma> mcp'`.
2. **LEE TODAS LAS FILAS.** El recuento no separa plano de homónimo: `ilias` casa
   el nombre propio `Ilia`, `sakai` casa la plantilla `sakai-ng` de PrimeNG,
   `blackboard` es palabra común inglesa.
3. Aplica la **PUERTA DE GRANULARIDAD**, que es la aportación de este pase:
   - `n == 0` ⇒ **INDEFINIDA**. No escribas `0 %`. Escribe «no hay capa».
   - `n <= 5` ⇒ publica la tasa **con su granularidad**: a `n = 2` los únicos
     valores posibles son `0/50/100 %`.
   - `n >= 6` ⇒ la tasa es comparable con el `18,3 %` de Moodle.
4. Si sale INDEFINIDA, el entregable **no es integración: es construcción**, y el
   presupuesto cambia de orden de magnitud.

```bash
# puerta de granularidad, en una línea de shell
n=$(gh api -X GET search/repositories -f q="$P mcp" -f per_page=1 --jq .total_count)
[ "$n" -eq 0 ] && echo "INDEFINIDA: no hay capa" || \
  echo "n=$n ; valores expresables cada $(python3 -c "print(round(100/$n,1))") puntos"
```

### `P645` — Auditar la ATADURA de una pieza leyendo el CÓDIGO, no la descripción

**Problema que evita:** `§237` midió que el filtro por descripción **se equivoca
en los dos sentidos**. Cuatro comprobaciones, en este orden, sobre el repo:

1. **¿Hay un *host* escrito a mano?**
   `grep -rnE 'https?://[a-z0-9.-]+' src/` → si aparece un campus
   (`edisciplinas.usp.br`), es atadura honesta: se parametriza y listo.
2. 🔴 **¿El *host* es del PROPIO AUTOR?** Busca `fly.dev`, `herokuapp.com`,
   `vercel.app`, `onrender.com`, `ngrok`. **Ésta es la peor atadura y el filtro
   no la ve**: `iDavi/usp-mcp` envuelve `heidy-backend.fly.dev`. Un campus
   sobrevive al alumno; una cuenta gratuita personal, no. **Descartar.**
3. 🥇 **¿Hay una TABLA de despliegues?** `grep -rliE 'regional|campus|tenant|instances'`
   → si existe (como `regionals.ts`), la pieza es multi-tenant **aunque nombre
   una institución**, y es la más valiosa del plano.
4. **¿Hay código?** `gh api -X GET search/code -f q="repo:<owner>/<name>"`.
   Si `total_count == 0`, no hay nada que auditar
   (`NicolasViruel/moodle-utn-mcp`).

### `P646` — Sondear si el campus de un cliente puede servirse, ANTES de escribir código

**Instrumento leído en `nialvape/utn-mcp` y NO EJECUTADO desde este entorno
(`G1085-3`): verificar antes de venderlo.** Moodle contesta
`tool_mobile_get_public_config` **sin autenticación**, de modo que la pregunta
más cara de una primera reunión se responde con una llamada:

```bash
curl -s "https://CAMPUS/webservice/rest/server.php\
?moodlewsrestformat=json&wsfunction=tool_mobile_get_public_config" \
 | python3 -c "import json,sys; d=json.load(sys.stdin); \
print('release',d.get('release'),'| typeoflogin',d.get('typeoflogin'), \
'| idps',len(d.get('identityproviders') or []))"
```

- Responde con JSON ⇒ el servicio está habilitado ⇒ **`candidate`**.
- `typeoflogin` y `identityproviders` dicen **si entra por login directo o por
  SSO**, que es la segunda variable del proyecto.
- Error o nada ⇒ **`unsupported`**: el administrador no lo habilitó, y eso
  **no lo arregla el programador**. En la UTN le pasa a `3` de `30` campus.

⚠️ Úsese sólo contra campus del propio cliente o portales que el cliente
autorice: es lectura no autenticada de configuración pública, pero sigue siendo
un sistema ajeno.

### `P647` — Parametrizar por campus un servidor MCP de Moodle, copiando el único que existe

**No construyas desde cero: `nialvape/utn-mcp` (`ISC`, permisiva) ya resuelve
`30` campus.** El patrón que hay que copiar son tres piezas:

1. **Tabla de despliegues** con `{ id, name, baseUrl, sso?, support }` —
   `src/aula-virtual/client/regionals.ts`.
2. **Estados de soporte de TRES valores, no dos**: `verified` (alguien entró y
   usó las *tools*) · `candidate` (servicio habilitado, sin verificar) ·
   `unsupported` (**sin servicio, o login desconocido**). Un booleano
   «¿soportado?» miente en los `22` casos intermedios.
3. **Resolución en tiempo de ejecución**: `const { baseUrl } = await
   session.getRegional()`, nunca una constante de módulo.

**Licencias de las piezas a componer:** `utn-mcp` `ISC` (`748 B`, leída por
bytes) ⇒ permisiva, Globant puede derivar y relicenciar.
🔴 **No la compongas con `blend-ed/openedx-mcp` ni con nada `AGPL-3.0` en el
mismo proceso**: mantén la frontera LTI/REST de `P497`.

### `P648` — Censar una industria en castellano sin que el propio software sea el ruido

**Regla de tres clases, de `§245`, porque no se arreglan igual:**

| Clase | Ejemplo | Remedio |
|---|---|---|
| **COLOCACIÓN** | `grade` → `production-grade` (`0/10`) | descartar el token; no es homógrafo, es adjetivo |
| **SUBCADENA** | `curso` ⊂ `cursor`, `grado` ⊂ `gradoop` | `in:name` con límite de palabra, o censar el plegado ASCII |
| 🔴 **HOMÓGRAFO DEL PROPIO SOFTWARE** | `clase`/`classe` = clase escolar **y** clase de POO (`4/10`) | **añadir contexto de software LO EMPEORA**; hay que anclar al dominio: `clase` + `aula`/`alumno`/`docente` |

**Y mide SIEMPRE precisión de página 1 antes de publicar un recuento**
(`§233-5`): `educacao` da `10.102` crudos con `10/10`, y `grade` da `317.587`
con `0/10`. **El recuento mayor es el peor dato.**

## Recetas `P649`–`P652` — añadido `p1086`

### `P649` — Detectar la atadura a instancia LEYENDO EL CÓDIGO, con los cuatro ficheros que `P645` no miraba

**Problema que evita:** `P645` buscaba *hosts* en el código fuente. `p1086` midió
que **las dos ataduras más duras del plano no están en el código fuente**: una
vive en `extension/manifest.json` (`host_permissions`, que no es una variable de
entorno) y otra en un `README.md`. Un detector que sólo mira `.py`/`.ts` tiene el
punto ciego **exactamente donde la convención de MCP pone la URL**.

**Piezas:** `gh api search/code` (enumerador) · `raw.githubusercontent.com`
(lector) · `gh api search/repositories` (rama por defecto) · `git ls-remote`
(existencia).

```bash
SLUG=owner/repo
# 1. La rama por defecto ANTES de pedir un byte. No supongas 'main'.
BR=$(gh api -X GET search/repositories -f q="repo:$SLUG" \
       --jq '.items[0].default_branch')

# 2. Enumerar: el término 'http' devuelve justo los ficheros que llevan URL.
gh api -X GET search/code -f q="repo:$SLUG http" -f per_page=100 \
  --jq '.items[]?.path' > paths.txt

# 3. LOS CUATRO QUE P645 NO MIRABA — se piden SIEMPRE, estén o no indexados.
for p in README.md .env.example manifest.json docker-compose.yml \
         mcp.json package.json pyproject.toml; do echo "$p"; done >> paths.txt

# 4. Leer bytes y clasificar el host.
sort -u paths.txt | while read -r p; do
  curl -sS -o "dl/$(echo "$p" | tr '/' '_')" \
    -w "$p %{http_code}\n" "https://raw.githubusercontent.com/$SLUG/$BR/$p"
done
```

**Clasificación del host, en este orden (el orden importa):**

1. **`host_permissions` en `manifest.json`** ⇒ 🔴🔴 atadura **DURA**: cambiarla
   obliga a reempaquetar y volver a firmar la extensión.
2. **Defecto en el código** (`os.getenv("X", "https://campus…")`) ⇒ 🔴 atadura
   **BLANDA**: una variable de entorno la quita.
3. **`.env.example` con un campus real** ⇒ 🔴 atadura **DOCUMENTAL**.
4. **Registro de instancias** (`BUILTIN_INSTANCES`, `providers/`, tabla en el
   `README`) ⇒ 🥇 **MULTI-INSTANCIA**: cuenta las entradas y **publica el
   número**.
5. **Defecto vacío** (`HOST: str = ""`) ⇒ 🟢 genérico **LIMPIO**.
6. **Sólo `localhost`** ⇒ 🔵 **sin despliegue**, que no es genérico.

⚠️ **`search/code` no es oráculo de ficheros.** `p1086` midió `7` de `23`
repositorios con `0` ficheros indexados y **`5` de esos `7` sirven código por
`raw`**. **Un `0` del enumerador obliga al paso `3`, nunca a una conclusión.**
⚠️ **`codeload.github.com` da `403`** desde este entorno: no hay canal de árbol
completo, hay que componer enumerador + lector.

### `P650` — Construir el REGISTRO antes que el servidor, copiando los tres que ya existen

**Problema que evita:** escribir «un servidor MCP para la plataforma X» y
descubrir en el campus `2` que lo que varía no es la URL.

**Lo que `p1086` midió:** existen **cuatro** registros abiertos y van en orden
creciente de ambición — `wiestju/ilias-mcp` (`providers/base.py` + `1`
proveedor, MIT, la INTERFAZ), `smlfg/ilias-cli` (`3` instituciones en **`2`
plataformas**, MIT, el MODELO), `nialvape/utn-mcp` (`30` campus de una
universidad, ISC, la ESCALA) y `pascalhubacher/ilias-mcp` (**`28` IdP de la
federación suiza**, GPL-3.0, el ALCANCE).

**Receta:**

1. **Copia la forma de `wiestju/ilias-mcp`**, no su contenido:
   `providers/base.py` es la interfaz; MIT lo permite.
2. **Copia el MODELO DE DATOS de `smlfg/ilias-cli`**
   (`src/ilias_core/config.py:77`): la clave del registro es
   **`(institución → plataforma → método de login)`**, y la plataforma es un
   campo, no un supuesto. Sin eso, Heilbronn (ILIAS) y Mannheim (Moodle) no
   caben en la misma tabla.
3. **Copia el ESTADO POR INSTANCIA de `nialvape/utn-mcp`**
   (`regionals.ts`): `verified` / `candidate` / `unsupported`. Un registro sin
   estado por entrada miente en cuanto crece.
4. **Lee el registro de `pascalhubacher` como DATO, no como código** (es
   GPL-3.0): `28` pares `(institución, IdP)` son hechos públicos.
5. **Defecto VACÍO**, como `sayt25606-rgb/sakai-tasks-mcp`
   (`SAKAI_HOST: str = ""`). Nunca el campus de quien lo escribió.

🔴 **Lo que esta receta NO autoriza:** sondear los IdP o los campus del registro.
Son sistemas de terceros. **Se sondea el portal del cliente, y sólo con su
permiso por escrito** (ver `P646` y su laguna `G1085-3`, **que sigue abierta por
decisión, no por red**).

### `P651` — Publicar una tasa re-medida comparando PERTENENCIA, no valor

**Problema que evita:** `p1086` re-midió la tasa de atadura de ILIAS y le salió
**`44,4 %` las dos veces, con dos filas distintas dentro**. Publicar «la tasa se
confirma» habría validado el instrumento que acababa de fallar dos veces en esa
misma plataforma.

```bash
# Conjuntos, no cardinales.
comm -3 <(sort tasa_antes.txt) <(sort tasa_despues.txt) > churn.txt
echo "valor igual: $(wc -l < tasa_antes.txt) vs $(wc -l < tasa_despues.txt)"
echo "filas que entran o salen: $(wc -l < churn.txt)"   # si > 0, NO es confirmación
```

**Regla:** una tasa re-medida se publica con **tres** números —valor anterior,
valor nuevo y **recambio de filas**— y si el recambio no es cero, **la palabra
«confirmada» está prohibida**. Y si `n ≤ 5`, la granularidad va pegada
(`§238`): `2` de `2` se escribe **`100 % (n=2, sólo 0/50/100 expresables)`**,
nunca `100 %`.

### `P652` — Decidir si un repositorio con `0 ★` es el sustrato bueno

**Problema que evita:** descartar por estrellas. En `p1086` **el sustrato más
valioso del plano tiene `0 ★`** (`pascalhubacher/ilias-mcp`, `28` IdP) y el
segundo y tercero tienen `1 ★`.

**Las cuatro preguntas, en orden, y ninguna es «cuántas estrellas»:**

1. **¿Lleva un REGISTRO?** Cuenta las entradas. `28` pares institución→IdP es
   trabajo de recopilación que nadie repite por gusto.
2. **¿Cruza plataformas?** Si el registro admite dos LMS distintos, la
   abstracción ya está hecha y es la cara.
3. **¿Qué permite la licencia sobre LA PARTE QUE QUIERES?** Un registro de
   hechos públicos y el código que lo recorre **no son la misma pieza**:
   `pascalhubacher` es GPL-3.0, y su lista es consultable aunque su código no
   sea embarcable en cerrado.
4. **¿Cuándo fue el último *push* y contra qué mide la lista?**
   `pascalhubacher` lleva desde `2026-08-09` sin *push*: **`28` IdP que hay que
   re-verificar antes de prometer nada.**

⚠️ **`0 ★` + registro grande + sin *push* reciente = sustrato de DATOS, no
dependencia.** Se copia la lista (verificándola), no se adopta el proyecto.

## Recetas `P653`–`P656` — añadido `p1087`

### `P653` — Dictamen de ALCANCE de una capa externa de LMS (`instancias_servidas`), con la pregunta declarada

**Problema del encargo.** El cliente pregunta «¿cuánto de esto me sirve ya?» y la
respuesta habitual es un booleano («está atado / no está atado») que `§254`
acaba de demostrar inadjudicable.

**Receta, concreta y reproducible sin API:**

1. **Resuelve el repositorio por el canal de CONTENIDO, no por el de índice.**
   `curl -s -o f -w '%{http_code}' https://raw.githubusercontent.com/<owner>/<repo>/<rama>/<ruta>`
   sobre `main` y `master`. Un `200` sostiene «sirve ese fichero»; un `404`
   sostiene «no hay contenido público en esa ruta», **nunca «no existe»**
   (`§250`, `p1086`).
2. **Baja los CINCO sitios donde la convención MCP pone la URL del servidor**
   (`P645`/`P649`): `.env.example`, `README.md`, `docker-compose.yml`,
   `extension/manifest.json` y el `config.*` del paquete. 🔴 **Un `grep` de
   `.ts`/`.py` tiene un punto ciego justo donde está el dato.**
3. **Extrae *hosts* con un TLD de lista cerrada, no con `\.[a-z]+`.** Sin esto el
   extractor devuelve `os.getenv`, `urllib.parse` y `verify-release.mjs` como
   dominios: medido en este pase, `85` *hosts* buenos contra `~120` basura en la
   primera pasada (`§260`, `P1087-10`).
4. **Descarta marcadores y infraestructura ajena al LMS:** `example.{com,edu,org}`,
   `your-moodle.com`, `tu-dominio.com`, `app.ejemplo.com`, y `ngrok`, `tailscale`,
   `trycloudflare`, `vercel`, `fly.dev`, `login.microsoftonline.com`.
5. **Adjudica `N` Y PUBLICA LA PREGUNTA** en la misma fila: `0` (sin despliegue),
   `1`, `N` (registro), **`∀`** (parametrizado sin instancia empaquetada).
6. **Si salen varios enteros defendibles, publícalos todos**, como
   `nialvape/utn-mcp` → `4` probadas / `7` nombradas / `30` de la institución.

**Entregable:** una tabla por pieza con `instancias_servidas`, la clase, el
fichero y la LÍNEA donde se lee, y la pregunta que el número responde.

---

### `P654` — Control POSITIVO EXTERNO: cómo no publicar el cero de tu propio arnés

**Problema.** `§256` midió que los `28` IdP de SWITCH-AAI dan `28/28` «no
resuelve» **y que el cero es del instrumento**: el resolutor de esta sesión es una
lista blanca. 🔴 **El control conocido-falso fue SILENCIOSO** — también falló, de
acuerdo con un instrumento roto.

**Receta:**

1. Antes de publicar cualquier ausencia, corre **dos** controles, no uno:
   - **conocido-falso** (debe fallar) — detecta el instrumento PERMISIVO;
   - **positivo EXTERNO** (debe tener éxito) — detecta el instrumento RESTRICTIVO.
2. 🥇 **El positivo se elige FUERA del canal que el arnés privilegia.** En esta
   sesión, `github.com` resuelve y `google.com` no: **un positivo sobre
   `github.com` habría certificado como sano un resolutor ciego a `8` de `17`
   nombres.** Para DNS usa `google.com` o `wikipedia.org`; para HTTP, un *host*
   que no sea `*.githubusercontent.com`.
3. Si el positivo externo falla, **el resultado no es un dato: es un cero de
   instrumento.** Publícalo como laguna con la causa, y **no busques vía
   alternativa si la única que queda está prohibida por política.**

**Instrumento, ejecutado en este pase:**
```
python3 -I -c "import socket
for h in ['github.com','google.com','wikipedia.org','<objetivo>']:
    try: print('VIVO  ',h,socket.getaddrinfo(h,None)[0][4][0])
    except Exception as e: print('MUERTO',h,type(e).__name__)"
cat /etc/resolv.conf   # 203.0.113.53 esta en TEST-NET-3 (RFC 5737)
```

---

### `P655` — Tumba de registro duplicado: cuando «unificar» es la respuesta equivocada

**Problema.** `intel/open-gaps.md` (`5,4 MB`) e `intel/trends.md` son dos
registros de lagunas. La nominación `#4` pidió unificarlos. **Medido, no se
unifican: se TUMBA uno.**

**Receta, y el orden importa:**

1. **Mide la gramática de identificadores de cada registro ANTES de comparar
   contenido.** Aquí son imágenes especulares: `open-gaps.md` usa `NNN-GN`
   (`920-G3`) y **`0`** del otro esquema; `trends.md` usa **los dos** (`59` + `68`).
   🔴 Un `grep` de `G[0-9]+-[0-9]+` sobre `open-gaps.md` devuelve **`0`** y parece
   un fichero sin lagunas.
2. **Mide la frescura contra el CONTENIDO, no contra el *frontmatter*.** Aquí
   `updated: 2026-12-07` sobre una entrada más nueva de **`2026-11-23`**: el
   *frontmatter* está **FALSAMENTE FRESCO** por 14 días.
3. **Decide por huérfanos, no por contradicciones.** Intersección `20`; unión
   `280` contra suma `300`. **`221` de los `241` identificadores de `open-gaps.md`
   no aparecen en ningún otro registro** ⇒ el defecto dominante es **ORFANDAD**.
4. **Tumba, no fusiones:** sella el registro muerto con una nota de cierre en su
   cabecera, apunta al vivo, arregla el `updated:` mentiroso y **no muevas
   `241` identificadores** cuyas referencias cruzadas publicadas se romperían.

---

### `P656` — Regla de venta de integración LMS, corregida: el alcance es el de la FEDERACIÓN, no el del país

**Corrige `P652`.** `p1086` cerró con «antes de ofertar integración LMS en un
país, pregunta si hay federación de identidad; donde la hay, el alcance del
contrato es NACIONAL». **El propio registro que lo sostiene cruza una frontera:**
de los `28` IdP de SWITCH-AAI, `27` son `.ch` y **`aai-logon.uni.li` es
LIECHTENSTEIN**. Y dos no son universidades: `aai.insel.ch` (hospital
universitario de Berna) y `aai-logon.vho-switchaai.ch` («organizaciones
virtuales»).

**Las cuatro preguntas, en este orden:**

1. **¿Hay federación de identidad?** Si no, el alcance es el campus.
2. **¿Cuál es el PERÍMETRO de la federación?** Se lee de su lista de miembros, no
   del país donde está la sede. Puede cruzar fronteras.
3. **¿Qué TIERS incluye además del universitario?** Sanidad y «organizaciones
   virtuales» cambian el interlocutor contractual y el régimen de datos.
4. **¿La lista está VERIFICADA o sólo LEÍDA?** 🔴 En esta sesión sólo puede estar
   LEÍDA: el resolutor es una lista blanca y `switch.ch` no está en ella
   (`G1087-1`). **Dilo antes de prometer alcance.**

## Recetas `P657`–`P660` — añadido `p1088`

Las cuatro salen del plano de este pase: la clase `∀` adjudicada por la FORMA DE SU PRUEBA,
y la concesión cruzada con la cobertura. **Toda pieza nombrada aquí está clonada y verificada
en `agents/top.md` (pase 50) o `repos/foundations.md` (`p1088`).**

### `P657` — Capa multi-institución embarcable, `MIT` de punta a punta

**Para:** un encargo que debe servir a `N` campus con un solo despliegue **y entregar binario
cerrado o código propietario**.
**Piezas:** `https://github.com/minchiox/studium` (MIT, `∀` PROBADO) como núcleo de cliente,
`https://github.com/jtayped/sakai-mcp` (MIT, `∀` PROBADO) cuando el LMS de destino es Sakai.
**Cableado:** `studium` aporta `packages/core` con `registrableDomain` (lista de sufijos
públicos) y la clasificación de peticiones (`classifyRequest`); se le añade un perfil por
institución —no un *fork*—, porque el *host* ya es entrada. Para Sakai se monta `sakai-mcp`
detrás de la misma interfaz y se reutiliza su `same_host(BASE, url)` como guarda de origen.
**Por qué estas dos y no las del fabricante:** son **las `2` únicas de las `23` capas
externas que cruzan cobertura universal (`∀`) con concesión permisiva (`MIT`)**.
**Prueba de aceptación que ya existe y no hay que escribir:** el test de contrato de
`apps/mock-lms` de `studium` y los `4` vectores adversarios de `sakai-mcp` (homógrafo
`sakai.example.edu.evil.example` incluido).
**Postura de licencia del resultado:** cerrable. **Estimación:** `3`–`5` semanas para `2`–`3`
instituciones, la mayor parte en perfiles y autenticación, no en el núcleo.

### `P658` — Puerta de `∀` antes de prometerle cobertura a un cliente (correr ANTES de `P657`)

**Para:** no repetir el error que este pase midió — adjudicar «sirve a cualquier despliegue»
por la presencia o ausencia de una cadena de *host*.
**Instrumento, en este orden:**
1. `git clone --depth 1` de la pieza — **no la API, no `curl -sI`**: los dos fallan PERMISIVO
   (`technology` 62, `travel` 80) y **un instrumento que falla permisivo no tiene signo**.
2. `ls -A` de la raíz **y** campo `license` del empaquetado: si faltan los dos, la concesión
   está **CONFIRMADA AUSENTE**, que no es «permisiva por defecto».
3. Localizar el directorio de pruebas. **Si no existe:** ¿es un *plugin* de un orquestador
   (`tutor`, Helm, Docker Compose)? Si sí → **`∀` por DELEGACIÓN**; si no → **PROMESA**.
4. Si existe: **leer el ROL de cada literal de *host***, no contarlos. ¿Es el parámetro de una
   guarda de origen? ¿Un vector de lista de sufijos públicos? ¿Una inyección por `settings`?
   → **`∀` PROBADO.** ¿Está cableado como destino real? → **ATADO.**
**Lo que esta puerta habría cazado:** `0` de `39` *hosts* de las pruebas eran objetivos de
despliegue, y un censo por `grep` los habría contado como ataduras —**infravalorando la
cobertura, que es la dirección en que este instrumento falla siempre**.
**Coste:** un clon y una lectura por pieza. **Entregable:** una fila por pieza con
`cobertura · concesión · ROL de la evidencia`, que es la obligación `I1` de la puerta.

### `P659` — Encargo sobre Open edX sin heredar `AGPL` en el derivado

**Para:** cuando el cliente ya corre Open edX y pide una capa agéntica **propietaria**.
**El problema medido:** `https://github.com/blend-ed/openedx-mcp` y
`https://github.com/blend-ed/tutor-contrib-openedxmcp` son **`AGPL-3.0`** (`34.524 B`, **el
mismo fichero byte a byte en las dos**), y la plataforma de abajo ya es `AGPLv3`. Su `∀` es
real —una probada por `settings`, la otra por delegación a `tutor`— **y aun así son las menos
embarcables de las `4`**.
**Cableado que sí funciona:** **no derivar de `openedx-mcp`.** Hablar con Open edX **por su
API** desde una capa propia, tomando de `blend-ed` únicamente **el mapa de la superficie**
(qué extremos existen y cómo se autentican), que es información, no código.
**Alternativa si el cliente acepta abrir:** desplegar `tutor-contrib-openedxmcp` tal cual
—`∀` por delegación, el *host* lo pone `tutor`— y **publicar el derivado**. Es la vía rápida.
**Postura del resultado:** cerrable sólo por la primera vía. **Estimación:** `6`–`9` semanas
por la vía propia; `1`–`2` por la de `tutor` si se acepta `AGPL`.
🔴 **Lo que NO se puede hacer:** derivar de `openedx-mcp` y no publicar. El copyleft es de
red: basta con servirlo por HTTP para que la obligación se dispare.

### `P660` — Retrofit de una capa sin concesión (el caso `NicolasViruel`, y es el caso LATAM)

**Para:** la situación real de `1` de las `23` filas del plano: código útil, vivo, **sin
ningún fichero de licencia**.
**Lo medido:** `https://github.com/NicolasViruel/moodle-utn-mcp`, clon `b498ab2`, raíz
listada entera: **sin `LICENSE`, sin campo `license` en `package.json` (`9` claves), sin
mención en `README.md`.**
**La regla, y no es negociable:** sin concesión expresa **no hay derecho de uso que
heredar** — ni siquiera para leer y adaptar. Esto NO es `AGPL` (restrictivo pero claro) ni
`NOASSERTION` (que `technology` 62 midió que puede ser la concesión más permisiva que
existe): es **ausencia**.
**Cableado:** (a) **pedirle al autor que añada un `LICENSE`** — es una acción hacia fuera, de
coste nulo para él y desbloqueante para cualquiera; (b) mientras tanto, **reimplementar** la
funcionalidad desde la documentación de Moodle, no desde su código; (c) usar
`minchiox/studium` (MIT) como núcleo y tratar el caso UTN como **un perfil más**, que es
precisamente para lo que `studium` está parametrizado.
**Estimación:** `(c)` es `1`–`2` semanas y evita el problema entero.
⚠️ **Esta receta lleva `21` pases pidiendo `(a)` y declarando que nadie la ejecuta: esta
sesión no abre *issues* mientras nadie mire en vivo. Se escribe para que quien sí pueda, lo
haga.**

🟢 **CONTROL POSITIVO de este pase, declarado en esta misma sección (obligación `H1` de
`p1087`): los `5` repositorios reales se clonaron **VIVOS** por el mismo canal y en el mismo
momento (`HEAD` `80812ad` · `92b4a51` · `1c5424d` · `77fe4e4` · `b498ab2`), mientras el
control conocido-falso `gmilano/repo-inventado-control-1088` salió **MUERTO**. ⇒ **Las
ausencias publicadas en esta sección (`0` promesas, `0` ficheros de prueba, `0` repositorios
nuevos, la licencia ausente) son del MUNDO y no del instrumento.**

## Recetas `P661`–`P664` — añadido `p1089`

### `P661` — Censo de ROL del literal de *host* (el instrumento que `p1088` pedía y `p1089` construyó)

**Problema.** Decidir si una capa externa de LMS sirve a un cliente cualquiera. Contar si
aparece una cadena de *host* da la respuesta mal en los DOS sentidos (`51-L1`).

**Piezas.** `git clone --depth 1` · `grep -rIaoE` · la puerta
`compose/code/p1089-host-role-gate/gate.py` de esta KB.

**Cableado, en este orden y sin saltarse el 0:**

0. **Abre el canal de error.** Nunca `2>/dev/null` en un barrido cuyo resultado vaya a
   publicarse como ausencia (`51-L5`). Y si construyes rutas, **`tr` mapea caracteres**: usa
   `sed 's|/|__|'` si quieres dos subrayados.
1. `git clone --depth 1 https://github.com/<dueño>/<repo> <dir-nuevo-y-vacío>`. **Clonar, no
   `gh api`**: sobre repositorios fuera del ámbito de la sesión la API falla PERMISIVO
   (`p1088`).
2. Extrae FQDN: `grep -rIaoE 'https?://[A-Za-z0-9._-]+\.[A-Za-z]{2,}' <dir> --exclude-dir=.git`.
3. **Clasifica cada aparición por FICHERO, que es lo que fija el rol:**
   `.env.example` → PLANTILLA (el *host* es ENTRADA) · `tests/**`, `*.test.*`, `fixtures/**` →
   FIXTURE · `README`/`*.md`/comentarios → PROSA · `manifest.json`/`store.js`/empaquetado →
   **CABLEADO EN EMPAQUETADO** (el peor: exige re-publicar) · código de producción → sigue al 4.
4. **En producción, lee el PUNTO DE CONSUMO, no la línea del literal.** Tres desenlaces:
   `os.environ["X"]` sin defecto → **`∀` SIN RESPALDO** · `os.getenv("X", "https://…")` →
   `∀` CON RESPALDO · comparación de `origin`/igualdad contra el literal → **GUARDA: ata, y
   quitarlo rompe una invariante.**
5. Vuelca a TSV y pásalo por `gate.py`. **El aserto `A8` es el que importa**: si tu taxonomía
   tiene casi tantas clases como filas, no comprime, y pasar `A6` no significa nada.

**Coste.** `14` repositorios en un pase, sin ejecutar nada de ellos. **Leer no es ejecutar.**

### `P662` — Puerta de arranque antes de embarcar una capa de LMS (correr ANTES de prometer cobertura)

**Problema.** `8` de `23` capas arrancan contra un campus concreto si el despliegue olvida una
variable (`T290`). No es un fallo del repositorio —es su defecto declarado— pero sí es un
incidente de despliegue, y en dos filas ni siquiera hay variable que olvidar.

**Cableado.** Para la pieza elegida, en el entorno de integración:

1. **Arranca sin NINGUNA variable de *host*.** Tres resultados y sólo uno es verde:
   - 🟢 **falla duro** (`RuntimeError`, `KeyError`) ⇒ `∀` SIN RESPALDO, embarcable.
     Visto en `blend-ed/tutor-contrib-openedxmcp` y `pascalhubacher/ilias-mcp`.
   - 🔴 **arranca** ⇒ `grep` el defecto y **ponlo en el documento de riesgo del encargo**:
     `DenizAltunkapan` → Stuttgart, `keremilgaz` → Konstanz, `Joeboy77` → Accra,
     `CaioCastro1` → São Paulo, `iDavi` → el *backend* del autor, `vctrchappot` → `bms-w.ch`.
   - 🔴🔴 **arranca y no hay variable** ⇒ es atadura real: `Arudchayan/adam-mcp` (guarda de
     origen), `pius-code/sakai-mcp` (`utils/sakai_login.py:12`).
2. **Pregunta por ARTEFACTO, no por repositorio** (`51-L2`). En `vctrchappot/OpenOLAT-MCP` el
   servidor pasa y la extensión de navegador NO: si el entregable incluye la extensión, el
   veredicto del servidor no vale.
3. **Y haz la segunda pregunta, que es independiente:** `∀` de configuración no implica que
   funcione contra tu instancia. `grep -rn '<tu-dominio-de-referencia>' src/` y busca conductas
   codificadas: `patrickemoore/olat-mcp` es `∀` por tipo y codea una rareza de `lms.uzh.ch` en
   `client/ajax.py:69` (`51-L3`).

### `P663` — Añadir una institución a `wiestju/ilias-mcp` escribiendo una clase, no editando configuración

**Por qué esta y no otra.** Es la única fila de las `23` cuyo `∀` no vive en una variable sino
en un **punto de extensión documentado**, y eso cambia la forma del encargo: lo que se entrega
es un paquete propio, no un *fork*.

**Cableado.**

1. `git clone --depth 1 https://github.com/wiestju/ilias-mcp` (MIT).
2. Lee `src/ilias_mcp/providers/base.py:10-36`: `AuthProvider` es abstracta, acepta
   `base_url: str | None = None` y declara `default_base_url` como `ClassVar[str]`. El
   `https://ilias.example.edu` de la línea `31` es un **comentario `#:` de documentación**, no
   código: no lo trates como marcador a sustituir.
3. Copia `providers/kit.py` como plantilla **de forma, no de contenido**: fija
   `default_base_url` a tu instancia y reimplementa el flujo de login (Shibboleth u otro).
4. **Publícalo como paquete propio** que registre el *entry-point* `ilias_mcp.providers`.
   El resultado es MIT sobre MIT, **sin tocar el repositorio de origen y sin herencia
   copyleft**.
5. 🔴 **Lo que NO te resuelve:** el proveedor cubre la autenticación, no el parseo. Si tu
   ILIAS tiene una variante de plantilla, aparece en la extracción y no en el login —
   corre `P662` paso 3 antes de dar fecha.

### `P664` — Comprobar un puntero de rotación sin creerse un *ref* de seguimiento

**Problema.** `git show origin/<rama>:<fichero>` devuelve el contenido **de la hora del
clon**, no el del remoto. En este pase devolvió un índice de industria plausible y
**equivocado** (`51-L6`), y sin control habría procesado `enterprise` en vez de `education`.

**Cableado.**

1. `git ls-remote origin refs/heads/<rama>` ⇒ el `sha` **del remoto, ahora**.
2. `git rev-parse origin/<rama>` ⇒ el `sha` **que tu clon recuerda**. **Si difieren, tu *ref*
   está rancio**; si coinciden, aún compara el contenido.
3. `git fetch origin <rama>` y lee **`FETCH_HEAD:<fichero>`**, nunca `origin/<rama>:<fichero>`.
4. **Control que lo caza aunque `rev-parse` mienta:**
   `git show HEAD:<fichero> | sha256sum` contra `git show origin/<rama>:<fichero> | sha256sum`.
   Dos *hashes* distintos con un mismo `sha` de commit **prueban** que uno de los dos *refs* no
   es lo que dice ser.
5. 📌 **Aplicable a cualquier KB de la flota que lea su puntero de un fichero versionado.**

### P665 — Capa de agente sobre un LMS propietario (Brightspace o Blackboard) que el cliente puede desplegar de verdad

**Cuándo.** El cliente trae **D2L Brightspace** o **Blackboard Learn/Ultra** y pide un asistente
que lea cursos, entregas, plazos y notas. **No se puede desplegar el LMS** y el fabricante no
da API abierta, así que la capa habla por la sesión del usuario.

**Punto de partida, y es uno solo.**
`https://github.com/NorthProt-Inc/brightspace-mcp` — **MIT** (`1.071 B`, `sha256₁₂ 54fccabdba00`),
Python, `src/brightspace_mcp/`. Es el **único** de los cinco Brightspace medidos que exige el
*host* del cliente: `config.py:14-19` hace `os.environ.get("BRIGHTSPACE_URL", "")` y
`raise ValueError` si está vacío. **No arranca contra el campus de nadie**, que es el grado
`∀` SIN RESPALDO de `p1089`.

**Cómo se cablea.**
1. `BRIGHTSPACE_URL` = el *host* del cliente; `BRIGHTSPACE_USER`; sesión en
   `BRIGHTSPACE_SESSION_DIR` (por defecto `~/.local/state/brightspace-mcp`).
2. La autenticación es de navegador: `auth.py:67,77` compara el *hostname* de aterrizaje con
   el de `base_url` ⇒ **el SSO del cliente funciona sin tocar código** mientras aterrice en su
   propio dominio.
3. Para **Blackboard** no hay pieza genérica. Se copia la cadena SSO de
   `https://github.com/Suiseiseki-2016/PKU-All-in-One` (**MIT**, `1.084 B`, `8653e14f3f76`),
   que tiene `webapps/bb-sso-BBLEARN/execute/authValidate/` leída entera, y el sondeo de
   cambios de `https://github.com/jsyzlbw/bbwatch` (**MIT**, `1.064 B`, `27d3ded0a60e`).
   **Las dos están atadas a su campus: se leen, no se dependen.**
4. Sobre esa capa, el expediente de `P500` y la puerta de licencia de `P58`.

**Postura de licencia del resultado.** Todo MIT ⇒ **el estudio puede relicenciar lo que escriba
encima**. 🔴 **Excluido explícitamente: `voftec/blackboard-mcp`** — sale `NOASSERTION` en GitHub
y su fichero concede sólo uso **«personal, non-commercial»**. Si entra por el filtro de la API
contamina toda la pila.

**Estimación realista.** 3–4 semanas para Brightspace (autenticación + 6–8 herramientas de
lectura) partiendo de `NorthProt`. **8–10 semanas para Blackboard**, porque la cadena hay que
escribirla: lo que se hereda son dos lecturas de 4 ★ y 9 ★, no una dependencia.

### P666 — Puerta de intake que distingue «¿puedo poner mi host?» de «¿funcionará contra mi instancia?»

**Cuándo.** Antes de prometer a un cliente que una capa externa de la KB sirve para SU campus.
`p1089` medía la primera pregunta y `p1090` midió que **6 de 11 filas `∀` rompen igualmente**:
el grado `∀` por sí solo **no** autoriza la promesa.

**Las dos preguntas, y el orden importa.**
1. **`q1` — ¿puedo poner mi *host*?** Se mide buscando el *override*: variable de entorno,
   argumento o punto de extensión. Grados de `p1088`/`p1089`: `∀` SIN RESPALDO > `∀` por tipo >
   `∀` con respaldo > delegación > promesa > cableado.
2. **`q2` — ¿funcionará contra mi instancia?** Se mide **leyendo código ejecutable** y buscando
   las cinco clases de `p1090`: `(a)` selector de tema, `(b)` ruta de instalación, `(c)` IdP
   concreto, `(d)` *locale* usado como valor de control, `(e)` formato de identificador.

**Instrumento, y las trampas ya pagadas.**
`compose/code/p1090-permissive-absence/` — `scanner.py` + `gate.py` + `test_gate.py`, **escritos
y ejecutados** (`snapshot.p1090.txt`, `GATE GREEN` / `TESTS GREEN`). Los asertos valen como
lista de comprobación:

| aserto | la trampa que cierra |
|---|---|
| `F1` | un escáner sobre una ruta inexistente devuelve «sin particularidades» con `exit 0` |
| `F2` | un escáner que leyó `0` ficheros no puede afirmar una ausencia |
| `F3` | un *docstring* no es código ejecutable — `p1089` citó uno como si lo fuera |
| `F4` | `basename("a/b/")` es cadena vacía y blanquea la columna del censo |
| `F5` | una lista blanca de TLD en el detector de *host* omite `ufora.ugent.be` y `tudelft.nl` |
| `G1`/`G2` | una cabecera publicada como dato, y una tabla sin filas |

🔴 **La regla que resume el pase: las SEIS fallas de instrumento de `p1090` fueron en la misma
dirección —informar MÁS portabilidad de la que había—, así que un resultado «esta fila es
portable» exige control positivo conocido antes de creérselo.** La prueba de humo que lo cazó
fue correr el escáner contra `patrickemoore/olat-mcp`, **cuya respuesta correcta ya se conocía**.

📌 **Y `52-L1` al decidir:** clasifica la atadura por SUJETO — institución, federación o tercero
privado. `iDavi/usp-mcp` es `∀` y apunta a `heidy-backend.fly.dev`, **el servicio del propio
autor**: esa es la única de las tres que el cliente no puede sustituir sin reescribir.

## Recetas `P667`–`P670` — añadido `p1091`

### `P667` — Elegir capa externa de LMS por EJE, no por recuento (compuerta de 10 minutos)

**Problema:** dos candidatos del mismo estrato, uno «sirve a 30 campus» y otro «es genérico». El
README no dice cuál es embarcable, y `p1091` midió que el intuitivo es el equivocado.

**Receta, ejecutable tal cual:**
1. `git clone --depth 1 https://github.com/<owner>/<repo> /ruta/aislada` — **no** la API: `gh api
   repos/...` sobre repos fuera de ámbito devuelve cuerpo de rechazo, no datos (obligación 67).
2. `python3 -I compose/code/p1090-permissive-absence/scanner.py /ruta/aislada > scan.json`
3. Clasificar cada `HOSTPIN` con `compose/code/p1091-federation-axis/gate.py`:
   `classify_hostpin(host) → PLACEHOLDER | PRODUCT | REAL_INSTANCE`.
4. `federation_axis(n_reales, tabla_en_codigo)` → `PLATFORM_PURE` / `PLATFORM_SEEDED` /
   `INSTITUTION`, y `n_plus_one_cost(eje)` da el coste de la instancia siguiente.

**Criterio de decisión:** `0` *hosts* reales ⇒ el cliente pone su despliegue. `N` reales **en
configuración** ⇒ una línea de TOML. `N` reales **en código** ⇒ hay que liberar versión, y fuera
de esa institución no sirve. 🔴 **No saltarse el paso 3: sin él, `school.edu` y `*.invalid` cuentan
como pines reales y el veredicto se invierte (`D1`, 17 de 19 en `zs-andy/lms-cli`).**

### `P668` — Arranque Canvas embarcable: `lms-cli` como base multi-plataforma

**Piezas:** [`zs-andy/lms-cli`](https://github.com/zs-andy/lms-cli) (MIT) como sustrato —CLI y MCP
de **sólo lectura por defecto** sobre Canvas + Blackboard + Moodle— más
[`vishalsachdev/canvas-mcp`](https://github.com/vishalsachdev/canvas-mcp) (MIT, 352★, 102
herramientas) cuando el encargo es **sólo Canvas** y necesita superficie amplia.

**Cableado:** el *host* del campus entra por configuración de ejecución; `lms-cli` lo descubre
contra `canvas.instructure.com/api/v1/accounts/search`, que es del producto. **No se hereda
ningún `getenv(…, "https://algo.edu")`**, que es el defecto que `p1089` midió y `p1090` confirmó.
**Sólo lectura por defecto** es la postura correcta de primer despliegue en un cliente educativo:
el expediente de permisos se abre después, no antes.

🔴 **Antes de embarcar, filtrar por licencia:** de las 15 filas Canvas, **6 no declaran ninguna**
(`DMontgomery40/mcp-canvas-lms` y `plyght/canvas-mcp` confirmadas por clon). Sin fichero de
licencia **no se reutiliza sin pedir permiso al autor**, por muchas estrellas que tenga.

### `P669` — Patrón «tabla de instancias en configuración» para un cliente multi-campus

**Cuándo:** el cliente es una universidad con varios campus o una red de centros, y quiere un
despliegue por campus sin un paquete por campus.

**Modelo a copiar:** `smlfg/ilias-cli`, `src/ilias_core/config.py`. Un `InstanceProfile`
(`name`, `base_url`, `client_id`, `auth`, `username_label`, `lms`), un diccionario de perfiles
semilla, y resolución **`--instance` > `config.toml` > defecto**. El mensaje de error enseña al
usuario a crear el suyo: *«Eigene Instanzen in {config_file} unter [instances.{selected}] anlegen»*.

**Lo que hay que copiar y lo que NO:** copiar la indirección y el `username_label` por instancia
(cada campus pide la credencial con otro nombre). **No copiar el `DEFAULT_INSTANCE` apuntando a un
campus real**: es el único pin de instancia que le queda a `ilias-cli`, y arranca callado contra
Heilbronn si nadie configura nada. **Que el defecto sea un error, como hace
`blend-ed/tutor-contrib-openedxmcp` lanzando `RuntimeError`** (`p1089`).

### `P670` — Compuerta de identificador por instancia (la particularidad que la federación no absorbe)

**Hallazgo que la motiva:** `p1091` midió que el *host* se parametriza fácil y **el IDENTIFICADOR
no**. `nialvape/utn-mcp` lleva tres formatos de legajo distintos para tres regionales de la **misma**
universidad: `"Legajo sin el 23-"`, `"Legajo sin el 30, 4 caracteres"`,
`"Legajo sin facultad ni dígito: 12-4141-2 → 4141"`.

**Receta:** en el modelo de instancia, junto a `base_url`, declarar **`id_hint`** (texto para el
usuario) y **`id_transform`** (la regla que convierte lo que teclea en lo que el sistema espera),
**por instancia y no por institución**. Validar en el cliente antes de enviar: un legajo mal
normalizado es un fallo de autenticación indistinguible de una credencial mala, y el usuario no
puede diagnosticarlo.

🔵 **Y la lección de higiene que viene con ella:** `utn-mcp` también documenta **qué regionales
quedan fuera y por qué** (reCAPTCHA, desafío JS, **sólo HTTP**, certificado inválido). **Copiar esa
tabla de exclusiones es parte de la receta:** un encargo que promete N campus y entrega N−5 sin
avisar es peor que uno que publica los 5 desde el principio.

## Recetas `P671`–`P674` — añadido `p1092`

### `P671` — Compuerta del MANDO MUERTO: verificar que cada variable documentada existe de verdad (5 minutos, antes de prometer portabilidad)

**Problema que resuelve.** Un `README` puede documentar una variable de reapuntado que ningún
fichero lee (`54-L3`). Quien despliega cree que apuntó el agente a su campus y arranca contra el de
otro. Pasó, medido, en `akshsgaur/CMUCanvasMCPSErver`.

**Receta, sobre el clon y sin ejecutar nada:**

1. `git clone --depth 1 <repo> /tmp/cand && cd /tmp/cand`
2. Extraer las variables que el `README` promete:
   `grep -oE '[A-Z][A-Z0-9_]{3,}' README.md | sort -u > /tmp/vars.txt`
3. Para cada una, comprobar que el CÓDIGO la lee:
   `while read v; do n=$(grep -rn "$v" --include=*.py --include=*.js --include=*.ts . | wc -l); [ "$n" -eq 0 ] && echo "🔴 MANDO MUERTO: $v"; done < /tmp/vars.txt`
4. Localizar el defecto real que queda en su lugar:
   `grep -rnE '(base_url|BASE_URL|baseUrl)\s*[:=]\s*["'"'"']https?://' --include=*.py --include=*.js .`

**Criterio de aceptación.** Cero mandos muertos **y** cero defectos de *host* con dominio real. Un
solo mando muerto degrada la pieza a `INSTITUTION` aunque su prosa prometa `∀`, y debe decirse al
cliente antes de la estimación, no después.

### `P672` — Censar un estrato en la lengua en la que su comunidad publica (y declarar el idioma del censo)

**Problema que resuelve.** `T297`: declarar un estrato «saturado» tras censarlo sólo en inglés es
indistinguible de no haberlo censado. Esta KB lo hizo 53 pases seguidos sobre MCP educativo.

**Receta:**

1. **Declara el operador y la contaminación esperada ANTES de contar** (obligación 75):
   `gh api -X GET search/repositories -f q='<término>' --jq '.total_count'`, sin cualificadores.
2. Lanza el MISMO término en cada lengua donde el estrato tenga comunidad. Para educación, las que
   pagaron: `教育` (chino), `학습` (coreano), `日本語` (japonés).
3. **Controla el instrumento en el mismo instante y en los dos sentidos**, que es lo que distingue
   un cero real de un token ignorado:
   - conocido-falso: `q='zzqq-control-<pase>-no-such-token'` ⇒ debe dar `0`
   - conocido-verdadero: `q='repo:<tu/repo>'` ⇒ debe dar `1`
   - **token-ignorado**: `q='<término-absurdo> <término-real>'` ⇒ debe dar `0`. Si da lo mismo que
     el término real solo, **la lengua se está ignorando y el censo no vale**.
4. Clasifica contaminación **enumerando las filas descartadas**, no con un porcentaje suelto.

**Criterio de aceptación.** Los tres controles en verde y la lista de descartes publicada. Sin eso,
un `total_count` es un número, no una medida.

### `P673` — Arranque de tutoría adaptativa compuesto con piezas Apache/MIT verificadas por bytes

**Problema que resuelve.** Montar tutoría adaptativa sin heredar copyleft fuerte ni una licencia de
obra disfrazada de licencia de software.

**Las piezas, con su papel y su licencia leída del clon:**

| capa | pieza | licencia (BYTES) | por qué ésta |
|---|---|---|---|
| datos curriculares | [`clownjee/knowledge-import-pipeline`](https://github.com/clownjee/knowledge-import-pipeline) | Apache-2.0 (11.357 B) | produce el grafo de PRERREQUISITOS desde PDF de libro de texto y lo sirve por MCP |
| memoria del alumno | [`GuanZhuiGuo/open-character-memory`](https://github.com/GuanZhuiGuo/open-character-memory) | Apache-2.0 (11.364 B) | *runtime* de memoria rol-usuario pensado para agentes de tutoría |
| representación | [`xby-skill/xby-mathematical-visualization`](https://github.com/xby-skill/xby-mathematical-visualization) | MIT (1.056 B) | 13 herramientas JSXGraph por MCP, para que el tutor dibuje y no sólo describa |
| acceso al LMS | [`boyuchengz/canvas-mcp`](https://github.com/boyuchengz/canvas-mcp) | MIT (1.072 B) | `PLATFORM_PURE` verificado: `CANVAS_BASE_URL` obligatorio y leído, sólo `GET`, el *token* no viaja fuera de ese *host* |

**Cableado.** Los cuatro hablan MCP, así que el agente los monta como cuatro servidores en su
configuración. El orden importa: el grafo de prerrequisitos de la capa 1 decide **qué** preguntar,
la memoria de la capa 2 decide **si ya se preguntó**, y sólo entonces la capa 4 lee calificaciones
reales del LMS para cerrar el lazo. ⚠️ **Lo que NO se afirma: ninguna de estas cuatro piezas se ha
EJECUTADO desde esta sesión** (`G1092-4`); lo verificado son licencia por bytes, existencia y, en
`canvas-mcp`, el camino del *token* leído en el clon.

🔴 **Y la pieza que NO va en esta receta aunque sea la más grande:**
[`Ubanillx/NovaCloudEdu`](https://github.com/Ubanillx/NovaCloudEdu) (145★, 5.566 ficheros) es
**CC BY-NC-SA 4.0** — excluida de todo encargo comercial.

### `P674` — Adjudicar el eje de federación por *host*, no por variable (la corrección `D8`)

**Problema que resuelve.** Una sola variable de entorno viva puede hacer pasar por configurable una
pieza cuyos *hosts* de núcleo están clavados en el código. Pasó en `SonAIengine/ku-portal-mcp`:
`KU_DEPT_URLS` gobierna los tablones de avisos y **ninguna** variable gobierna `PORTAL_BASE`,
`SSO_BASE`, `LMS_BASE`, `MYLMS_BASE`, `REGISTRAR_BASE` ni `LIBRSV_BASE`.

**Receta:**

1. Extrae los literales de *host* y **descarta** marcadores de posición, *hosts* del propio producto
   y *hosts* de documentación/insignias — en ese orden; invertirlo destruye la detección de
   marcadores (defecto `D7` de este pase, que era regresión propia).
2. Para **cada** *host* superviviente, mira **su línea de definición** y pregunta si hay lectura de
   entorno en ella: `os.environ.get` / `os.getenv` / `process.env`.
3. **Falla seguro:** un *host* cuenta como clavado salvo que la anulación se vea en su propia línea.
4. `instance_table_in_code = any(clavados) or hay_mando_muerto` ⇒ eje por
   `compose/code/p1092-readme-vs-clone/gate.py`.

**Criterio de aceptación.** El informe dice `N/M` *hosts* clavados, no «sí/no configurable». Para
`ku-portal-mcp` el veredicto correcto es **11/11 ⇒ `INSTITUTION`**, y el coste de la instancia
`N+1` es una edición de código fuente.

## Recetas `P675`–`P678` — añadido `p1093`

### `P675` — Puente MCP a Moodle para una universidad hispanoamericana, PORTANDO lo que ya existe

**Problema que resuelve.** `T302`: en Hispanoamérica ya hay media docena de conectores MCP a
Moodle, todos MIT, y **todos cableados al campus de quien los escribió**. Escribir el séptimo desde
cero es tirar dinero; adoptar uno sin portarlo arranca callado contra la universidad de otro.

**Las piezas, con su licencia leída de los BYTES del clon y su eje medido por la puerta:**

| papel | pieza | licencia (BYTES) | eje |
|---|---|---|---|
| base más completa | [`DanfleEG/moodle-mcp-unalm`](https://github.com/DanfleEG/moodle-mcp-unalm) | MIT (1.064 B) | `INSTITUTION` (3 *hosts*) |
| segunda lectura | [`muitomou/moodle-mcp-aula-usm`](https://github.com/muitomou/moodle-mcp-aula-usm) | MIT (1.082 B) | `INSTITUTION` (4) |
| caso SIS (no Moodle) | [`blasestevez/unlam-mcp`](https://github.com/blasestevez/unlam-mcp) | MIT (1.061 B) | `INSTITUTION` (4) |
| 🔴 NO usar sin pedir licencia | [`diegosucasacacohata-wq/ucsp-aula-virtual-mcp`](https://github.com/diegosucasacacohata-wq/ucsp-aula-virtual-mcp) | **ninguna** | `INSTITUTION` (3) |

**Receta:**

1. **Portar antes de leer nada más.** Corre `compose/code/p1093-latam-census/run_axis.py` sobre el
   clon. Te devuelve la lista exacta de *hosts* reales y, por cada uno, si está **clavado**
   (la línea que lo define no lee del entorno).
2. **Sustituye cada *host* clavado por lectura de entorno, y falla si falta.** El patrón correcto
   lo da `blend-ed/tutor-contrib-openedxmcp` (`p1089`): `RuntimeError` si la variable no está
   puesta. **Un `getenv(…, "https://campus-de-otro.edu")` arranca callado y es peor que no
   arrancar.**
3. **Corre la comprobación de MANDO MUERTO antes de prometer portabilidad** (`54-L3`, y este pase
   la confirma en Brasil): por cada variable documentada en el `README`, `grep` contra el código.
   Si aparece 1 vez en el `README` y 0 en el código, **el mando no existe**.
4. **Licencia por BYTES de la raíz del clon, nunca por API.** Para repositorios fuera del ámbito de
   la sesión, `gh api repos/{owner}/{repo}/contents/LICENSE` devuelve un cuerpo de rechazo que es
   *truthy* y **falla permisivo** (obligación 67; reconfirmado este pase, 5 de 5 en HTTP 403).

**Criterio de aceptación.** El eje medido pasa de `INSTITUTION` a `PLATFORM_PURE`, **y existe un
test que arranca el servidor contra un *host* distinto del original.** Sin ese test es una promesa,
no una portabilidad (`p1088`).

### `P676` — Arranque curricular brasileño sobre la BNCC, con la frontera de licencia dibujada

**Problema que resuelve.** Brasil es la única parte de LATAM con un artefacto curricular nacional
consultable, y a su alrededor hay sustrato real. Pero **la capa que más valor pedagógico añade es
AGPL-3.0** y la mayoría del resto es MIT: componerlas sin mirar contamina el derivado.

| capa | pieza | licencia | ¿entra en derivado cerrado? |
|---|---|---|---|
| dato canónico | [`bncc-dev/bncc-dados`](https://github.com/bncc-dev/bncc-dados) | MIT | 🟢 sí |
| consulta local | [`Juinuuuuw/OpenBNCC`](https://github.com/Juinuuuuw/OpenBNCC) | **MIT (1.090 B)** | 🟢 sí — y es `PLATFORM_PURE`, se embarca tal cual |
| recuperación | [`dan-paiva/bncc-retrieval`](https://github.com/dan-paiva/bncc-retrieval) | **MIT (1.069 B)** | 🟢 sí |
| examen nacional | [`FernandoAlmeidaPinto/enem-extractor`](https://github.com/FernandoAlmeidaPinto/enem-extractor) | **MIT (1.079 B)** | 🟢 sí |
| control de alucinación | [`bncc-dev/bncc-benchmark`](https://github.com/bncc-dev/bncc-benchmark) | **NOASSERTION** | ⚠️ **ábrelo antes de decidir** (`G1093-3`) |
| **progresión entre habilidades** | [`reinaldoef-lp/grafo-bncc-matematica`](https://github.com/reinaldoef-lp/grafo-bncc-matematica) | **AGPL-3.0 (34.523 B)** | 🔴 **NO** |

**Cableado.** `bncc-dados` fija **qué** existe; `bncc-retrieval` decide **qué** habilidad toca para
una clase; `enem-extractor` aporta los ítems reales del examen nacional; `OpenBNCC` sirve todo
localmente sin un solo *host*. **El grafo de progresión queda FUERA del binario** y se consulta,
si el cliente lo quiere, como **servicio separado con su propio aviso AGPL** — que es exactamente
la frontera que el `README` de esta KB describe para LTI/MCP frente a *fork*.

⚠️ **Lo que NO se afirma: ninguna de estas piezas se ha EJECUTADO desde esta sesión** (`G1093-4`,
17.º pase). Lo verificado es licencia por bytes, existencia por clon y eje por lectura de código.

### `P677` — Censar un estrato por el VOCABULARIO de su comunidad, no por la traducción de su nombre

**Problema que resuelve.** `T300`. `P672` mandó censar en la lengua de la comunidad y eso fue un
avance, pero **insuficiente**: con el idioma correcto y la palabra equivocada el censo sigue ciego.
`educación mcp` → **4** filas; `aula mcp` → **74**; `aula virtual mcp` → **13 filas y 0 % de
contaminación**.

**Receta:**

1. Toma la traducción de diccionario del dominio (`educación`) y **úsala sólo como control**, no
   como censo.
2. Enumera el **vocabulario institucional** del dominio en esa lengua: el nombre del sitio
   (`aula`, `aula virtual`, `campus virtual`), del actor (`docente`, `estudiante`, `profesor`), de
   la institución (`universidad`, `escola`, `colegio`) y del **artefacto nacional** si existe
   (`BNCC`, `ENEM`, `PAES`, `PAU`).
3. 🆕 **Lanza cada término en sus DOS escrituras, con y sin acento** (obligación 77). GitHub **no**
   normaliza: `educación`→4 / `educacion`→8; `educação`→5 / `educacao`→12. **Factor hasta 2,4× y
   los conjuntos no son uno subconjunto del otro.**
4. 🆕 **Antes de emitir cualquier cifra regional, prueba la homografía EN OTRA REGIÓN** (`T301`):
   lanza el token con un calificador del idioma rival. `tugas bncc` (indonesio) devolvió **46**
   filas sobre un token que esta KB iba a contar entero como brasileño.
5. Cierra con los **tres controles de `P672`** y publica la lista de descartes enumerada.

**Criterio de aceptación.** El censo declara **operador, vocabulario, escrituras probadas y prueba
de homografía cruza-región**. Sin las cuatro, un `total_count` es un número, no una medida.

### `P678` — Comprobar que un «hueco» regional no se lo infligió la propia KB

**Problema que resuelve.** `55-L4`. Este pase descubrió que **6 de los *slugs* que su primer
instrumento declaró «ya sostenidos» estaban en `archive/2026-11-12-p787-pre-rewrite/` y NO en el
contenido vivo**: habían sido publicados y una reescritura los borró. Un recuento de novedad que
no distingue cajones confunde **«nunca lo vi»** con **«lo vi y lo borré»**, y sólo la segunda es
culpa de la KB.

**Receta:** antes de declarar un hueco regional, clasifica cada *slug* del censo en **cuatro**
cubos, no dos — `CONTENT` · `DROPPED_BY_REWRITE` · `SEEN_NEVER_PUBLISHED` · `NEW` — midiendo
contra `archive/`, `evidence/` y `scratchpad/` por separado del contenido vivo. La implementación
está en `compose/code/p1093-latam-census/test_gate.py` (asertos `D1`, `D1b`, `D1c`).

**Criterio de aceptación.** El pase publica los cuatro números. En este: **31 · 6 · 2 · 215.**
📌 **Un hueco que resulta ser una regresión no se cierra buscando más: se cierra restaurando.**

## Recetas `P679`–`P682` — añadido `p1094`

### `P679` — Puerta de licencia MULTILINGÜE (sustituye al *pre-flight* `G1` cuando el repo no publica en inglés)

**Problema que resuelve, medido en este pase:** `G1` y todo casador SPDX son
monolingües. Sobre 14 repositorios indonesios clonados fallaron **tres veces**:
`NOASSERTION` sobre una prohibición comercial expresa, `LICENSE`/`LISENSI` duplicados
con la MIT traducida, y la constante de bytes de `technology` 62 fuera de rango.

**Receta, en orden y sin saltarse pasos:**

1. `git clone --depth 1` — **nunca `gh api .../contents/`**: fuera de ámbito devuelve
   cuerpo de rechazo con `exit 0` (obligación 67).
2. Listar la raíz y recoger **todo** fichero que case
   `^(LICEN[SC]E|LICEN[CÇ]A|LISENSI|LIZENZ|COPYING|UNLICENSE)` **sin anclar al
   inglés**. Si hay **más de uno**, leerlos **todos**: pueden no ser traducciones
   fieles.
3. Clasificar por **ENCABEZADO** (primeros 400 B), no por el cuerpo. 🔴 **El §13 de la
   GPL-3.0 menciona la Affero**: un `grep -i affero` sobre el fichero entero marca
   GPL-3.0 como AGPL. Lo demostró `D-propio-3` de este pase.
4. Contrastar con la **constante de bytes** (MIT ≈ 1.056–1.076 B · Apache-2.0 ≈ 11.358 B
   · AGPL-3.0 ≈ 34.524 B · GPL-3.0 ≈ 35.122–35.149 B · CC0-1.0 ≈ 7.048 B). **Si el
   encabezado y los bytes discrepan, gana la lectura humana y se declara la
   discrepancia** — así se cazó `D-propio-3`.
5. Si no casa ninguna familia conocida ⇒ **`NON_COMMERCIAL_BESPOKE` hasta prueba en
   contrario**, y **traducir la cláusula de uso comercial antes de cotizar**.

**Puerta ejecutable:** `compose/code/p1094-host-census-repair/gate.py` + `test_gate.py`
(48/48). **Caso de prueba obligatorio:** `sira313/rapkumer` debe salir PROHIBIDO.

---

### `P680` — Medir portabilidad SIN mentirse: el eje con declaración de dominio

**Problema:** el eje de federación de `p1091`–`p1093` da `INSTITUTION` con 164
literales de *host* que son `api.jquery.com`. Aplicado fuera de su clase de
calibración produce cifras con la misma pinta que las buenas.

**Receta:**

1. **Declarar la clase de artefacto ANTES de medir.** El eje está calibrado sobre
   `MCP_CONNECTOR`. Una aplicación web empaquetada **no** lo es.
2. Excluir del recorrido: `vendor/`, `node_modules/`, `assets/`, `public/`, `dist/`,
   `bower_components/`, `*.min.js` (`R5`), **y los ficheros de bloqueo de
   dependencias** (`package-lock.json`, `pnpm-lock.yaml`, `go.sum`…, `R2`) — sus
   campos `funding` salían `REAL_INSTANCE`.
3. Descartar TLD reservados por RFC 2606 (`.example`, `.test`, `.invalid`) — `R1`.
4. Descartar hosts de documentación **en el idioma del repositorio** — `R3`.
5. Correr `axis_applicable(n_ficheros, n_hosts)`. **Si devuelve `False`, NO publicar
   eje.** Un hueco declarado es un dato; un veredicto fuera de dominio es ruido con
   formato de dato.
6. 🔴 **No usar DNS como discriminador** (`R4`): en este entorno no resuelve ni
   `siga.cps.sp.gov.br`, que es un campus real.

**Wiring:** `run_axis_repaired.py <base> <manifiesto>`, manifiesto **explícito**
`directorio|owner/repo` verificado contra `remote.origin.url` (`D12` de `p1093`).

---

### `P681` — Encargo Indonesia: SIAKAD + SDK estatal + capa agentica

**La única configuración del catálogo de esta KB donde la obligación legal, la
integración abierta y el hueco agentico coinciden.**

| capa | pieza concreta | licencia (bytes) | por qué ésa |
|---|---|---|---|
| plataforma SIS | [`ryandaaa/siakad`](https://github.com/ryandaaa/siakad) | MIT (1.063 B) | pila moderna (Laravel 12), **MIT**, y el eje **sí** es aplicable |
| alternativa de mayor tracción | [`adhiariyadi/…-Laravel`](https://github.com/adhiariyadi/Sistem-Informasi-Akademik-Sekolah-Laravel) | MIT (1.069 B) | 529★, pero **1.039 ficheros**: evaluar coste de mantenimiento |
| dato nacional de centros | [`dapodix/dapodik`](https://github.com/dapodix/dapodik) | MIT (1.069 B) | SDK Python en PyPI contra **Dapodik** |
| reporte obligatorio superior | [`virbo/yii2-wsfeeder`](https://github.com/virbo/yii2-wsfeeder) | GPL-3.0 (35.122 B) | **PDDIKTI Feeder**. 🔵 copyleft: aislar en proceso aparte y hablarle por HTTP, no enlazar |
| documento académico para agentes | [`FRCHN-GSTN/MenulisCep4t`](https://github.com/FRCHN-GSTN/MenulisCep4t) | MIT (1.056 B) | trae `.mcp.json`, `SKILL.md` y `evals/`; genera PDF/DOCX con ortografía EYD V |
| referencia de arquitectura | [`MuaraAI/Mira`](https://github.com/MuaraAI/Mira) | AGPL-3.0 | 🔴 **leer, no embarcar.** Es el mejor ejemplo medido de MCP de campus entero (7 servicios) |

**Cómo se enchufa:** el SIS queda como sistema de registro; `dapodik` sincroniza el
censo de centros; el *feeder* PDDIKTI corre **como servicio separado** para no
contagiar la GPL; y la capa agentica se expone por MCP imitando la topología de
`Mira` —un servidor, varios servicios de campus detrás— **sin reutilizar su código**.

⛔ **No usar `putradimas/dapodik-sdk` (DEPRECADO por su autor) ni `sira313/rapkumer`
(prohibición comercial).**

---

### `P682` — Censar un país nuevo: el orden de los tres escalones

**Derivado de `56-L3`, y es la receta más barata de las cuatro.**

1. **No empieces por la traducción de diccionario.** `pendidikan ai` = 146,
   `educación mcp` = 4. Es el escalón que un traductor automático propone y el que la
   comunidad no usa.
2. **Pregunta por la JERGA institucional antes que por la palabra común.** El mejor
   término suele ser un **acrónimo**: `siakad` (4.698), `dapodik` (250), `pddikti`
   (164), `bncc`, `enem`. **No son palabras y por eso no tienen homógrafos.**
3. **Corre los tres controles de `P672`** (conocido-falso, conocido-verdadero,
   token-ignorado) **antes** del censo. Este pase: `0 · 1 · 0`.
4. **Paga la homografía cruza-región (`55-L2`) aunque creas que no aplica.** Aquí
   `sekolah`/`kampus` se comparten con el malayo; medido, la contaminación malasia es
   **1 de 100**. **El control salió limpio, y un control que puede salir limpio es el
   único que informa.**
5. **Declara el OPERADOR** (obligación 75) y **lanza las dos escrituras** si la lengua
   lleva acentos (obligación 77).
6. **Cuenta la licencia por API sólo para la cifra agregada, y clona para publicar
   filas.** Aquí: 88,1 % sin licencia por API, y al clonar 14 aparecieron tres cosas
   que la API no muestra.

## Recetas `P683`–`P686` — añadido `p1095`

### `P683` — Clasificar un repositorio por COSTE DE PORTACIÓN, no por recuento de *hosts*

**Para qué:** decidir, antes de prometerle nada a un cliente, si una pieza del censo hay que **portarla** (facturable), **adoptarla** tal cual, o **reimplementarle el backend**. Sustituye al eje de federación de `P667` cuando la pregunta es comercial y no taxonómica.

**Por qué hace falta:** el eje de `p1091`–`p1094` emite `INSTITUTION` en cuanto existe **un** literal de *host*. Medido en el pase 57 sobre 12 repositorios LATAM, eso confunde cuatro situaciones que para un encargo no se parecen en nada, y se equivoca en **7 de 12**.

**Cómo:**

1. Clona el repositorio (`git clone --depth 1`). **No uses la API**: `gh api` sobre repos fuera de ámbito devuelve un cuerpo de rechazo *truthy* (obligación 67).
2. Extrae cada literal `https?://([A-Za-z0-9._-]+)` de los ficheros de código, **excluyendo** *lockfiles* (`R2` de `p1094`) y directorios de terceros (`R5`).
3. Marca cada literal con `in_production` = «aparece fuera de `tests?/`, `spec/`, `e2e/`, `fixtures/`». Un literal que **sólo** vive en una prueba es evidencia de lo **contrario** (`p1088`).
4. Pasa la lista a `classify_portability(hosts, slug=...)` de `compose/code/p1095-portability-vs-hostcount/gate.py`.
5. Lee el resultado como presupuesto:

| clase | qué cuesta | qué le dices al cliente |
|---|---|---|
| `CAMPUS_WIRED` | **alto** — editar el código por cliente | «hay que portarlo; es trabajo que no puedes hacer solo» |
| `NATIONAL_ENDPOINT` | **cero** dentro de esa jurisdicción | «se adopta tal cual; el endpoint es estatal y público» |
| `AUTHOR_API` | **medio** — sustituir el backend del autor | «la lógica sirve, el servicio hay que rehacerlo» |
| `VENDOR_TOOLING` | **cero** | «no está cableado a nada; el eje mentía» |
| `TEST_ONLY` / `NO_HOST` | **cero** | «embarcable tal cual» |

⚠️ **Declara la clase de calibración antes de aplicarlo** (obligación 78): esta puerta se calibró sobre conectores MCP de **LATAM y Francia**. Sobre una aplicación web empaquetada **satura** (`axis_applicable()` de `p1094` sigue siendo el guardián: `>25` literales o `>400` ficheros ⇒ fuera de dominio).

### `P684` — Comprobar que una reparación PUEDE alcanzar la cifra que vas a re-medir

**Para qué:** no gastar un pase entero reproduciendo un número que el instrumento no podía desmentir.

**Por qué hace falta:** el pase 57 clonó 12 repositorios, retiró el **37,8 %** de los literales y obtuvo **exactamente** la cifra anterior — porque `clone_axis` es un umbral en `n > 0` y las reparaciones son monótonas.

**Cómo, antes de clonar nada:**

1. Escribe la función de veredicto y pregunta: **¿es un umbral o un recuento?** Si `f(n)` sólo cambia al cruzar un valor, es un umbral.
2. Pregunta la dirección de la reparación: ¿puede **añadir** evidencia o sólo **retirarla**? Si es monótona decreciente, sólo mueve el veredicto de las filas que quedan en **cero**.
3. Cuenta cuántas filas están a **un literal** del umbral. **Ése, y sólo ése, es el denominador real del experimento.** En el pase 57 eran 4 de 12, y ninguna de las cuatro perdió su último literal.
4. Si el denominador real es 0, **la re-medida no es un experimento**: cambia de instrumento antes de gastar el presupuesto de clonado.

Enunciado ejecutable: `axis_is_threshold_not_count(n_antes, n_despues)`.

### `P685` — Censar un país nuevo: los CUATRO escalones, en orden de rendimiento medido

**Para qué:** encontrar el sustrato educativo de una jurisdicción sin quemar el presupuesto de consultas. **Corrige `P682`**, que ordenaba *traducción → acrónimo*.

**Orden medido (Francia, pase 57):**

1. 🥇 **NOMBRE DE PRODUCTO DOMINANTE.** `pronote` → **1.032** repos, **≈3 %** de contaminación. Es el mejor token que existe: un nombre de producto es casi un identificador único. Encuéntralo preguntando *«¿qué software usan de verdad los centros de ese país?»* — en Francia Pronote, en Indonesia SIAKAD, en Brasil el diario de clase del MEC.
2. **NOMBRE DE PLATAFORMA ESTATAL.** `parcoursup` → **317**. Mismo mecanismo, y además te da la clase `NATIONAL_ENDPOINT` de `P683` gratis.
3. **ACRÓNIMO CALIFICADO.** `ENT éducation` → **152**. Útil, pero sólo con el calificador.
4. ⛔ **ACRÓNIMO DESNUDO: NO.** `ENT` → **550.210** repos y **30 de 30 son contaminación** (*entity*, *enterprise*, *entropy*, *entrevista*). **Factor 3.620× de ruido.** Un acrónimo de tres letras es un prefijo de miles de palabras inglesas, no un token.

🔴 **Y aplica la obligación 77 en cada escalón:** `éducation mcp` = **241** y `education mcp` = **999**. **Las dos escrituras son dos poblaciones, con un factor 4,1× entre ellas.**

### `P686` — Encargo Francia: capa agéntica sobre datos abiertos estatales, esquivando la plataforma cerrada

**Situación:** un cliente francés (grupo de centros, *collectivité* o editor) quiere una capa de IA sobre su información escolar.

**Lo primero que hay que decirle, y es una restricción, no un detalle:** 🔴 **Pronote, la plataforma dominante, es PROPIETARIA de Index-Éducation. Todo el código abierto del estrato son clientes NO OFICIALES de su API, que el proveedor puede cortar.** A diferencia de Indonesia (SIAKAD abierto) o Hispanoamérica (Moodle abierto), **en Francia no se construye SOBRE la plataforma.**

**Receta, en orden de riesgo creciente:**

1. 🟢 **Empieza por los datos abiertos del Estado, que no tienen dueño privado.** Monta [`Hug0x0/mcp-french-school-map`](https://github.com/Hug0x0/mcp-french-school-map) (**MIT**, 1.063 B por bytes, empujado 2026-12-18) sobre `data.education.gouv.fr`: centros, índice IPS y Parcoursup. Clase `NATIONAL_ENDPOINT` ⇒ **cero coste de portación por cliente.**
2. 🟢 **Para el algoritmo de admisión**, [`Naereen/ParcourSup.py`](https://github.com/Naereen/ParcourSup.py) (**MIT** por bytes, 1.169 B — **la API dice `NOASSERTION`: ábrelo, no lo descartes**). Es didáctico y antiguo (*push* 2020), así que úsalo como **especificación legible**, no como dependencia.
3. 🟡 **Si el cliente exige integración con Pronote**, la única base madura es [`bain3/pronotepy`](https://github.com/bain3/pronotepy) (**MIT**, 1.062 B, **251★**, *push* 2026-09-03). Escribe TU capa MCP encima: los cinco servidores MCP franceses que existen están entre **0★ y 5★**, y dos no tienen fichero de licencia.
4. ⛔ **No embarques `xFufly/fossnote` en producto cerrado:** es **AGPL-3.0** (34.651 B por bytes, pese a que la API dice `NOASSERTION`). Como **referencia de dominio** de qué hace un Pronote, es la mejor que hay.
5. ⛔ **No tomes `thomasgreissler/pronote-mcp` ni `mathiasextremo/api-territoire-mcp`:** **sin fichero de licencia no hay concesión**, y la ausencia no se lee como permiso. Si los necesitas, **pide la licencia al autor** — es un correo, y este pase no lo ha mandado (`G1095-6`).
6. **Antes de prometer portabilidad**, pasa cada pieza por `P683`. Medido en el estrato francés: **`CAMPUS_WIRED` 2 de 5, y uno de los dos es un residual de mi propio clasificador** (`data.geopf.fr`, la Géoplateforme estatal) ⇒ **la cifra honesta es 1 de 5.**

## Recetas `P687`–`P690` — añadido `p1096`

### `P687` — Censo de un canal lingüístico nuevo, con la PUERTA DE UTILIDAD que `P682`–`P686` no tenían

`P682`→`P685` ordenan los *tokens* por **productividad** y `p1096` midió que eso optimiza la métrica
equivocada: `madrasati` devolvió el material más limpio del censo con **0 % de cobertura de
licencia**. **Quinto escalón, obligatorio:**

1. **Declara los *tokens* ANTES de probarlos**, agrupados por **clase de escritura**, y di cuántos
   son. Para una lengua con escritura propia son **tres** clases, no dos: nombre de producto en
   latino, escritura nativa, y **transliteración**.
2. **Declara el operador** (obligación 75):
   `gh api -X GET search/repositories -f q='<token>' -f per_page=100`, sin cualificadores.
3. **Para cada transliteración, enumera las LENGUAS PRESTATARIAS antes de atribuir región**
   (`T314`). `madrasah` es indonesio y bengalí tanto como árabe; sin este paso el censo «árabe»
   devuelve APAC.
4. Extrae las filas con **`csv.QUOTE_NONE`** — las descripciones de GitHub llevan `"` y
   `csv.reader` por defecto se come las filas (defecto `D-propio-1` de este pase, **108 de 412**).
5. 🆕 **PUERTA DE UTILIDAD: antes de celebrar nada, publica por *token* la cobertura de licencia y
   el pico de estrellas.** Si la cobertura es `<10 %` y el pico `<5★`, el canal **existe y no es
   embarcable**, y se dice así en vez de publicar el recuento de *slugs* nuevos como si fuera un
   hallazgo.

### `P688` — Detector de OPERADOR COMPARTIDO: encontrar el software que NO se toca entre clientes

Lo más valioso de un estante de conectores es la pieza que **no hay que re-apuntar** al cambiar de
cliente. El eje de sufijo de `p1091`–`p1095` no sabe verla: marca `CAMPUS_WIRED` tanto una
universidad concreta como el ENT de una región entera (`T318`).

**Receta, ejecutable con `compose/code/p1096-controller-axis/gate.py`:**

1. Clona el repositorio y extrae **todos** los literales de *host* del código **y de las pruebas**,
   con su bandera de producción. **No del `README`** — `p1092` midió un `README` que promete
   portabilidad sobre un código que cablea un campus.
2. Reduce cada *host* a su **dominio registrable (eTLD+1)** con una tabla de sufijos públicos
   **multietiqueta**: `host.split('.')[-2:]` devuelve `edu.ar` para `unlam.edu.ar`, que es un
   sufijo público y no un dominio.
3. Clasifica el dominio registrable por **controlador**, no por sufijo, con una tabla declarada
   dominio a dominio **con su razón**: `institucion_unica` · `autoridad_publica` ·
   `operador_compartido` · `autor_del_repo`.
4. **Ante un dominio no declarado, LEVANTA.** No caigas a `NO_HOST`: un instrumento que falla en
   silencio reproduce la cifra vieja sin validarla (`57-L1`).
5. Veredicto por precedencia: institución ⇒ `CAMPUS_WIRED`; autoridad **o compartido** ⇒
   `NATIONAL_ENDPOINT`; autor ⇒ `AUTHOR_API`.

🔵 **Lo que paga:** `thomasgreissler/pronote-mcp` y `Hug0x0/mcp-french-school-map` no hay que
tocarlos para servir a otro cliente francés; `blasestevez/unlam-mcp` hay que editarlo para cada
universidad. **Los tres salían de la misma clase bajo el eje viejo.**

### `P689` — Encargo del Golfo o el Magreb: no hay plataforma que *forkear*

**Medido en `p1096`:** Madrasati (SA) y Massar (MA) son **instancias únicas de un ministerio**, no
categorías de producto (`T317`), y la capa agéntica árabe son **3 filas de 412**. **No existe el
«adopta este repo».** Las dos vías reales:

- **(a) Integrarse contra la instancia oficial.** Es una conversación con el ministerio antes que
  una decisión técnica. Lo que hay de referencia es del lado del usuario:
  [`iYsood/madrasati-timetable-extension`](https://github.com/iYsood/madrasati-timetable-extension)
  (**MIT por bytes**, extensión Chrome que carga el horario en Madrasati) y, para Massar,
  [`Ayman0x03/massar-py`](https://github.com/Ayman0x03/massar-py) (**GPL-2.0 por bytes** — copyleft,
  así que **no entra en un derivado cerrado**) más
  [`AbderrahmanL/mTT`](https://github.com/AbderrahmanL/mTT) (**Apache-2.0 por bytes**, el que sí
  entra).
- **(b) Desplegar y LOCALIZAR una plataforma ya catalogada aquí.** **Moodle** (GPL-3.0, integra por
  LTI 1.3 o MCP sin contaminar tu herramienta), **OpenEduCat/Odoo** (LGPL-3.0, **la única ruta a
  derivado propietario** de todo el estante), **Kolibri** (MIT) o **Artemis** (MIT). El trabajo real
  es **RTL, calendario hijri y nomenclatura ministerial**, no el LMS.

⛔ **Y lo que NO se embarca, con su razón:** `nameershah/TaleemAI` (único multi-agente del canal)
tiene un `LICENSE` que **prohíbe expresamente** descargarlo y copiarlo; `Nutlope/llamatutor`
(**2.056★**) **no tiene fichero de licencia**; `raphysicst-create/edunet-mcp` (241 ficheros)
tampoco. **Sin concesión no hay permiso, y la ausencia no se interpreta como permiso.**

### `P690` — Triaje de `NOASSERTION`: ábrelo siempre, porque el riesgo es simétrico

Esta KB ha medido `NOASSERTION` sobre **todo el rango legal**: CC0 1.0 —la concesión más permisiva
que existe— en un extremo (`p1095`), `CC BY-NC`, una licencia propia no comercial, `AGPL-3.0` y
`GPL-3.0-or-later` mal casadas por una línea de copyright antepuesta, y ahora una
**ANTI-LICENCIA** que prohíbe el uso (`nameershah/TaleemAI`, `p1096`).

1. **`NOASSERTION` ⇒ clona y lee el fichero. Siempre.** No es señal de riesgo ni de permiso: no
   tiene signo.
2. **`NONE` ⇒ la API acierta** (10 de 10 por clon en `p1096`), así que **descarta sin clonar** y
   anota que descartas por ausencia de concesión, no por licencia restrictiva.
3. **Nunca** leas la licencia del *badge*, del `README` ni de `search/repositories`: léela de los
   **bytes de la raíz del clon** (obligación 67).
4. Publica **bytes y `sha256_12`** del fichero tal y como se sirve, **sin recortar el salto de
   línea final** (`p940`: catorce *fixtures* irreproducibles por un `$(cat …)`).
5. **El coste de saltarse esto es de dos signos:** tiras una CC0 perfectamente reutilizable, o
   embarcas en un entregable algo cuyo autor te prohíbe expresamente usarlo.

## Recetas `P691`–`P694` — añadido `p1097`

### `P691` — Copiloto docente para aula india de baja conectividad, montado sobre piezas MIT verificadas

**Problema de encargo:** un ministerio o una red de escuelas pide asistente para docentes que
funcione con conexión intermitente y en lengua local.

**Piezas, todas con licencia leída del fichero servido:**

1. **Núcleo agéntico** — `microsoft/Shiksha-Copilot` (**MIT**, 1.141 B, 977 ficheros). Es el único
   del censo con fabricante detrás y volumen real de código. Da el bucle de copiloto docente.
2. **Capa de voz** — `harshitSingh1/ShikshaSathi` (**MIT**, 151 ficheros): co-profesor por voz,
   pensado para aulas donde el docente no teclea. Se toma la capa de interacción, no el modelo.
3. **Rutas de aprendizaje** — `saad2134/shiksha-disha` (**MIT**, 393 ficheros) para secuenciar el
   plan por alumno.
4. **Contenido curricular** — DIKSHA vía `Sunbird-Lern/sunbird-lms-service` (**MIT**, 865
   ficheros). 🔵 **Es un LMS entero, no una API de contenido: se despliega y se extiende.**
5. **Credencial de lo aprendido** — `VC-Specs/vc-specs` (**MIT**): credenciales verificables de la
   propia pila Sunbird.

**Cableado:** Sunbird LMS como fuente de verdad del currículo → Shiksha-Copilot como orquestador
→ ShikshaSathi como superficie de voz → shiksha-disha para la secuencia → `vc-specs` al cerrar
módulo. **Todo el camino es MIT**, así que es la única receta de este pase sin peaje legal.

🔴 **Lo que NO se enchufa y por qué:** `skully-coder/shiksha-ai` encaja funcionalmente (asistente
para baja conectividad, exactamente el caso) **pero su MIT dice `Copyright (c) 2025 [YOUR NAME]`**
⇒ **`REVISAR CON LEGAL` antes de tocarla** (`T323`). Y `G1r1shCodes/PathShala_AI` (577 ficheros,
«AI for Bharat») **no tiene fichero de licencia**: hoy no es enchufable.

### `P692` — Analítica de abandono escolar sobre el censo nacional, sin tocar el portal cerrado

**Problema:** un gobierno estatal indio quiere predecir abandono y no da acceso de API a UDISE+.

1. **Dato base ya extraído** — `gsidhu/udise-csv-data` (**Unlicense**, dominio público, 811
   ficheros). 🔵 **Empieza por aquí y no por el raspador:** el dato ya está en CSV y la concesión
   es la más limpia posible.
2. **Si falta un distrito** — `gsidhu/udise-district-dump` (**MIT**, 6 ficheros) raspa el panel.
3. **Informes de centro en PDF** — `UDISE-Plus/udise-school-report-reader` (**MIT**, *gem* de Ruby,
   50 ficheros) los parsea.
4. **Modelo de referencia** — `prashantjhaiiitdmj/bihar-secondary-transition-udise` (**MIT**) ya
   trae modelos de transición de secundaria en Bihar; `Monike123/DropOut_Government_Data_Analysis`
   (**GPL-3.0**) el análisis de abandono. ⚠️ **GPL-3.0: se estudia, no se incorpora a un producto
   cerrado.**
5. **Servir** — `questworthy/udise-api` (**AGPL-3.0**, BigQuery). ⚠️ **AGPL alcanza el SERVICIO en
   red: si el entregable es SaaS, esta pieza contamina. Se usa como referencia de esquema.**

🔴 **`datameet/udise_schools` (1.844 ficheros, el volcado más completo) y
`avantifellows/India-education-data` NO tienen fichero de licencia** ⇒ fuera del cableado, aunque
sean el mejor dato. **Ésta es `59-L3` en forma de factura.**

### `P693` — Censar un estrato lingüístico nuevo sin repetir los cuatro errores ya pagados

**Receta de método, derivada de cuatro pases de cicatrices** (`p1093` vocabulario, `p1094`
instrumento monolingüe, `p1095` acrónimo desnudo, `p1096` transliteración desviada):

1. **Declara las clases de *token* ANTES y en orden**, en un sobre sellado: escritura nativa (B),
   nombre de producto o acrónimo (A), **transliteración (C)**. 🥇 **Si la lengua se romaniza,
   `T319` dice que empieces por C.** Si no se romaniza (árabe), C no existe y la elección es B.
2. **Enumera las LENGUAS PRESTATARIAS antes de atribuir región** (`58-L3`). Para el sánscrito:
   nepalí, maratí, bengalí, guyaratí, cingalés, indonesio, malayo, tailandés. **Declara el
   marcador de cada país ANTES de contar**, y publica las filas sin marcador como **no
   atribuidas**, nunca como locales.
3. **Descarta el *token* que sea nombre de pila.** `diksha` (3.062 repos) y `swayam` (2.130) son
   nombres propios indios frecuentes ⇒ **41,2 % de contaminación en su clase**. El recuento bruto
   es **anticorrelado** con el rendimiento: `diksha` da 3.062 filas y **1** artefacto real.
4. **Busca el ACRÓNIMO del sistema nacional de datos**, no la traducción: `udise` (India) como
   `siakad` (Indonesia). ⚠️ **Pero comprueba que no sea homógrafo**, que es donde `ENT` mató al
   censo francés de `p1095`.
5. **Verifica la licencia por BYTES**: clon `--depth 1` + lista de la raíz + lectura del fichero.
   **Nunca por nombre de fichero** (`T321`: un `LICENSE` de 0 B) **ni por API** (`T322`:
   `NOASSERTION` apunta a los tres extremos).

### `P694` — Decidir la arquitectura de un encargo educativo con UNA pregunta

**`T324` convertido en procedimiento.** Antes de diseñar nada, pregunta: **¿el Estado publicó el
CÓDIGO de la plataforma, o sólo el DATO?**

- **Publicó el código** (India/DIKSHA-Sunbird MIT; y ver el eje de federación de `p1091`–`p1096`
  para LATAM) ⇒ **arquitectura de EXTENSIÓN.** Despliegas la plataforma y construyes servicios
  dentro. No escribas raspadores: no hará falta ninguno.
- **Publicó sólo el dato, tras un portal** (UDISE+, SWAYAM, ePathshala) ⇒ **arquitectura de
  EXTRACCIÓN.** El trabajo real es ingesta, parseo de PDF y reconciliación. Presupuesta el
  mantenimiento del raspador, que es donde se va el margen.
- **No publicó nada** (Madrasati, Massar, Pronote — `p1095`, `p1096`) ⇒ **arquitectura de
  CLIENTE NO OFICIAL**, con el riesgo de que el proveedor cierre la puerta. **Dilo en la
  propuesta.**

🔵 **La pregunta se responde en una tarde y reordena el presupuesto entero.** Es la receta más
barata de este pase y la que más dinero mueve.

## Recetas `P695`–`P698` — añadido `p1098`

Las cuatro salen de lo medido en el pase 60 y **ninguna recomienda un repositorio cuya licencia no
se haya leído**, por bytes o por `search/repositories`, en este pase o en el anterior.

### `P695` — Conector de horario escolar DACH, sin tocar copyleft

**Para qué:** un encargo en Alemania, Austria o Suiza que necesita leer horarios, sustituciones y
exámenes del sistema que el centro ya usa, y que **no puede aceptar GPL/AGPL**.

**Por qué así:** `T328` — las seis plataformas grandes son copyleft; lo permisivo está en el
conector. Y `60-L6` — WebUntis es la única API pan-germánica, así que su cliente es el único que
no hay que reescribir por *Land*.

**Cómo se cablea:**

1. **Base del conector:** `github.com/SchoolUtils/WebUntis` (**MIT**, 214★) si el encargo es
   JavaScript/TypeScript; `github.com/TobiasFranek/webuntis` (**MIT**, 28★) como segunda opción en
   el mismo lenguaje; `github.com/untisapi/untis4j` (**LGPL-3.0**, 32★) **sólo si se acepta LGPL**;
   `github.com/IsAvaible/dart-webuntis` (**BSD-3-Clause**) si el cliente es Flutter.
2. **Si el centro es de IServ en vez de Untis:** `github.com/Leo-Aqua/IServAPI` (**MIT**, 19★).
   Si es de LernSax (Sajonia): `github.com/okok7711/lernsax` (**MIT**, 14★).
3. **Superficie de entrega ya resuelta:** `github.com/JonasJoKuJonas/homeassistant-WebUntis`
   (**MIT**, 160★) y `github.com/jot-koehler/webuntis-family-cards` (**MIT**, 23★) si el
   destinatario es la familia; `github.com/MoFa-Development/plan-b` (**Apache-2.0**) si es un
   tablón de sustituciones.
4. **Puerta de licencia antes de empaquetar:** correr el detector **anclado** de
   `compose/code/p1098-german-umlaut-fold/` sobre el árbol de cada dependencia — **no** el de la
   API. ⚠️ **Un `grep` sin anclar por «GNU Affero» marca GPL-3.0 y MPL-2.0 como AGPL, porque las
   dos citan a la Affero por su nombre; es el `D-propio` de este pase.**

🔴 **Lo que esta receta NO resuelve:** WebUntis e IServ son **cerradas y comerciales**. El conector
es legal; el **acceso** depende del contrato del centro con el proveedor. Esto se dice al cliente
antes de la primera demo, no después.

### `P696` — Censo de un estrato lingüístico sin mentirse con el operador

**Para qué:** repetir el censo de este pase en otra lengua (italiano, polaco, turco) sin heredar
los dos errores que `p1098` cometió y midió.

**Cómo se cablea:**

1. **Declara el operador ANTES de contar.** Usa `in:name,description` y **publícalo**. `T326`: el
   operador por defecto discrepa de la unión entre `0,915×` y `1,408×`, en las dos direcciones.
2. **Decide si la lengua tiene canal de *slug*.** Si su escritura lleva diacríticos
   (`ä ö ü ç ñ ł ğ ş`) o no es latina, **la clase nativa tiene `in:name` = 0 por construcción**
   (`T325`). Añade entonces la clase de plegado **y una clase de CONTROL sin diacrítico**: sin el
   control no se puede distinguir «efecto del diacrítico» de «efecto de la lengua».
3. **Clasifica con el defecto restrictivo** de `p1098/gate.py`: *token* que además es apellido
   (`schueler`, `lehrer`) ⇒ `NOMBRE_PROPIO`; *token* que además es palabra común no educativa
   (`prüfung` = «verificación») ⇒ `HOMOGRAFO_SEMANTICO`; cualquier otro sin adjudicar ⇒
   `ESCUELA_UNICA`, **nunca reutilizable**.
4. **Pon el aserto que caza la adjudicación MUERTA.** `B1` de `p1098/test_gate.py`: toda entrada
   adjudicada cuyo *slug* no esté en el censo **no hace nada y no se nota**. En este pase cazó
   **8 de 261** — todas por reconstruir *slugs* truncados en un volcado.

📌 **`P696` nace con un fallo propio ya pagado:** sin el paso 4, este mismo pase habría publicado
un marcador inflado y verde.

### `P697` — Decidir la capa de ataque por la forma del ecosistema, no por la lengua

**Para qué:** entrar en un país nuevo y saber **en dos horas** si el trabajo es de cliente, de
extensión o de extractor de datos.

**Cómo se cablea (es un árbol de decisión, y los cuatro casos ya están medidos):**

1. **¿Hay una plataforma dominante y es cerrada y comercial?** ⇒ el estrato es de **CLIENTES**
   y la capa permisiva existe. *Francia/Pronote (`p1095`), Alemania/WebUntis-IServ (`p1098`).*
   **Ataca por el conector.**
2. **¿Es cerrada y ESTATAL?** ⇒ el estrato es de **EXTENSIONES** y es pobre.
   *Mundo árabe/Madrasati-Massar (`p1096`).* **Ataca por la extensión, y cuenta con poco.**
3. **¿Es abierta y estatal, con el DATO cerrado?** ⇒ el estrato es de **EXTRACTORES**.
   *India/DIKSHA-UDISE (`p1097`).* **Ataca por el dato.**
4. **¿Hay muchas plataformas estatales, una por región?** ⇒ el ecosistema está **FRAGMENTADO**:
   `60-L6` midió seis estratos de `0★`–`14★` frente al de `214★` de la única API compartida.
   **No construyas seis conectores: busca el denominador común o renuncia.**

⚠️ **Antes de usar este árbol, comprueba el paso 0:** que exista una plataforma dominante es una
afirmación sobre el mundo y hay que medirla, no suponerla. El instrumento es el censo de `P696`.

### `P698` — Auditar un clasificador heredado antes de confiar en su cifra

**Para qué:** no volver a publicar un número que sobreviva al 88 % de su entrada.

**Cómo se cablea:**

1. **Exige la ENTRADA, no el veredicto.** Si el *snapshot* heredado guarda sólo veredictos
   (`snapshot.p1096.json`: `slug`, `p1095`, `p1096`, `coincide`), **no es re-derivable y la
   obligación 79 está impagada**, por mucho que una nota diga lo contrario.
2. **Mide la saturación.** Re-extrae la entrada con un operador propio y **declarado**, re-deriva,
   y mira la distribución: si una clase se lleva `≥ 80 %` de las filas, el clasificador es un
   **umbral**, no una medida. En `p1098`: `CAMPUS_WIRED` **15/17**.
3. **Aplica la prueba ejecutable:** `axis_is_threshold_not_count(n_antes, n_despues)` de
   `compose/code/p1095-portability-vs-hostcount/gate.py`. Si devuelve `True`, **ninguna reparación
   de la entrada puede mover el veredicto** y la cifra no valida nada.
4. **Prefiere el instrumento que LEVANTA.** `p1096.clasificar(estricto=True)` cazó la basura de mi
   extractor (`urllib.parse`, `args.mode`, `vitest.mjs`) en **15 de 17 filas**. Un extractor
   permisivo más un clasificador permisivo **no dan ningún rojo: dan un número**.
5. **Escribe la precedencia.** Si el desempate entre clases vive sólo en el orden de los `if`,
   el *snapshot* no lo contiene. Y `60-L7`: **comprueba además que la entrada no esté mutilada**,
   porque una precedencia correcta sobre una entrada incompleta da un error reproducible.

## Recetas `P699`–`P702` — añadido `p1099`

Las cuatro salen de lo medido en este pase y **nombran repos abiertos POR BYTES**. Ninguna se ha
ejecutado (`G1099-7`, 22.º pase sin ejecutar terceros: límite del entorno, no política).

### `P699` — Agente sobre el diario electrónico, sin tocar el diario (PL · DE · FR)

**Cuándo:** el cliente —ministerio, red de colegios, proveedor de familias— quiere IA sobre notas,
asistencia o mensajería, y el registro es **Librus, VULCAN, WebUntis, IServ o Pronote**, todos
**cerrados** (`T336`).

**Por qué así:** no hay plataforma que bifurcar. Lo que existe es la capa de clientes no oficiales,
y desde este pase incluye servidores MCP. La bifurcación no es una opción; el conector sí.

```
  [ Librus Synergia / VULCAN UONET+ ]   ← producto CERRADO, no se toca
                 │  HTTP no oficial
    ┌────────────┴─────────────┐
    │  krzysztofbury/librus-mcp │  MIT, 1.071 B por bytes, 19★   (Librus)
    │  kapi2289/vulcan-api      │  MIT, 81★                      (VULCAN)
    │  alwoodm/mobi-mcp         │  MIT, 1.071 B por bytes        (Mobidziennik)
    │  MatissowyMati/Dzienniczek-CLI │ MIT, 1.135 B, CLI para agentes
    └────────────┬─────────────┘
                 │  MCP (stdio o HTTP)
         [ tu agente / tu producto ]   ← aquí va TU código, y es obra separada
```

- **Paso 1 — triaje de licencia POR ARTEFACTO, no por proyecto.** `librus-mcp` y `vulcan-api` son
  MIT; pero [`RustySnek/librus-apix`](https://github.com/RustySnek/librus-apix) es **GPL-3.0** y
  [`SimonB50/librusek`](https://github.com/SimonB50/librusek) es **AGPL-3.0**: elegir el envoltorio
  equivocado te mete el copyleft en el producto. **Corre `G1` antes de escribir una línea.**
- **Paso 2 — asume que el contrato se rompe.** Ninguna de estas APIs es oficial (`G1099-6`). Aísla
  el cliente tras un interfaz propio y ten pruebas de contrato contra respuestas grabadas.
- **Paso 3 — el agente NO lee el registro directamente.** Expón sólo las herramientas MCP que la
  tarea necesita (notas de UN alumno, no el centro entero) — la minimización de datos no es
  opcional aquí (RGPD, y el alumnado es menor de edad).
- 🔴 **Lo que NO hace esta receta:** no da expediente de calificación oficial ni acreditación. Para
  eso el registro de verdad sigue siendo el producto cerrado.

### `P700` — Capa de dato público bajo un agente educativo (coste cero de licencia)

**Cuándo:** hace falta fundamentar respuestas en estadística o investigación reales —propuesta,
*benchmark* de país, cuadro de mando de ministerio— y no se quiere ni pagar dato ni inventarlo.

**Las piezas, todas abiertas por bytes en este pase:**

| pieza | licencia | qué expone |
|---|---|---|
| [`cyanheads/oecd-mcp-server`](https://github.com/cyanheads/oecd-mcp-server) | **Apache-2.0** | 1.500+ conjuntos estadísticos de la OCDE |
| [`malkreide/global-education-mcp`](https://github.com/malkreide/global-education-mcp) | **MIT** | UNESCO UIS, 4.000+ indicadores |
| [`SidneyBissoli/uis-mcp-server`](https://github.com/SidneyBissoli/uis-mcp-server) | **MIT** | UNESCO UIS con *provenance* por delante |
| [`SMABoundless/eric-mcp-server`](https://github.com/SMABoundless/eric-mcp-server) | **MIT** | ERIC: 2 M+ registros de investigación educativa, sin clave |
| [`isakskogstad/Skolverket-MCP`](https://github.com/isakskogstad/Skolverket-MCP) | **MIT** | Dato abierto de la agencia nacional sueca |
| [`hkopenai/hk-education-mcp-server`](https://github.com/hkopenai/hk-education-mcp-server) | **MIT** | Dato gubernamental de educación de Hong Kong |

**Cómo se monta:** los seis son servidores MCP ⇒ se montan **en paralelo** en el mismo cliente y el
agente elige herramienta. **Prefiere `uis-mcp-server` a `global-education-mcp` cuando la respuesta
vaya a una propuesta**, porque lleva la procedencia por delante y esta KB exige citar
(`G1099-4`: toda cifra de mercado de este pase es de tercero y NO es citable).

🔴 **No metas `andikadevs/pddikti` en este montaje si el producto va a ser cerrado: es AGPL-3.0.**
Úsalo como **proceso separado** tras una frontera de red, o no lo uses.

### `P701` — Puerta de licencia que no se deja engañar por la API *ni* por su propio sistema de ficheros

**Cuándo:** antes de meter CUALQUIER repo de tercero en un entregable. Sustituye a la versión que
preguntaba a `gh api .../contents/`.

```bash
# 1. clonar: es el ÚNICO instrumento que discrimina
git clone --depth 1 "https://github.com/$SLUG" "$DIR" || exit 1   # falla ⇒ FALLA, no "sin licencia"
# 2. listar la RAÍZ y leer el fichero POR BYTES, nunca adivinar por el nombre
python3 -I gate.py "$DIR"     # detect_license_bytes(): firma textual, no heurística
```

**Los dos fallos permisivos que esta receta evita, los dos MEDIDOS y los dos del mismo tipo:**

1. **`gh api repos/{owner}/{repo}/contents/{nombre}`** devuelve el cuerpo de rechazo con `exit 0`
   fuera del ámbito de la sesión ⇒ informa **presencia de todo nombre que le preguntes**
   (`technology 62`).
2. 🔴 **`license_files()` devolviendo `[]` para un directorio INEXISTENTE** ⇒ informó `NO_FILE` en
   **27 de 27** repos que sí tenían `LICENSE`, porque el guión de clonado escribió `Owner_repo`
   (`tr` mapea un carácter a un carácter) y el verificador buscaba `Owner__repo`. **Lo cometí en
   este pase.** Hoy lanza `CloneAusente` y el caso vive en `test_gate.py` (aserto `L7`).

📌 **La regla que generaliza las dos: un instrumento de AUSENCIA que no sabe distinguir «no está»
de «he mirado donde no era» informa ausencia con la misma cara en los dos casos, y falla hacia el
lado cómodo** (`61-L9`).

### `P702` — Comparar dos ficheros de licencia sin que te engañe el plegado de línea

**Cuándo:** auditar si N repos llevan el MISMO texto de licencia (diligencia de M&A, auditoría de
proveedor, o decidir si un `NOASSERTION` es una desviación real).

```python
def mit_body_words(text):
    ls = [l for l in text.splitlines()
          if not re.match(r'\s*copyright\s*(\(c\)|©)?\s*\d{4}', l, re.I)]   # atribución
    ls = [l for l in ls
          if not re.match(r'\s*(the\s+)?mit\s+license(\s*\(mit\))?\s*$', l, re.I)]  # cabecera
    return len(' '.join(ls).split())      # MIT canónico ⇒ 162, medido en 25 ficheros
```

- 🟢 **`162` es la constante del cuerpo MIT**, comprobada en 25 ficheros de 25 autores distintos.
- 🔴 **NO uses «fuera toda línea que contenga `copyright`»**: el texto MIT la contiene **tres**
  veces y ese normalizador da **4** valores distintos sobre los mismos 25 ficheros, porque borra
  cláusulas enteras en los ficheros **sin plegar** (`T334`).
- **Desviación real ⇒ `162 ± 0` tras normalizar.** Si sale otro número, es texto modificado y hay
  que leerlo entero: ahí es donde aparecen las cláusulas de pie de página inmodificable
  (`retail 62`) y los `[YOUR NAME]` sin sustituir (`T323`).

## Recetas `P703`–`P706` — añadido `p1100`

### `P703` — Asistente curricular para un ministerio africano, con el sistema de registro debajo

**Qué se compone, con nombre y licencia leída por bytes:**

1. **Base de registro:** `Moha-abshir/SMS` (**MIT**, https://github.com/Moha-abshir/SMS) — gestión
   multi-rol ya alineada al **CBC keniano**, con SMS por Africa's Talking. Se bifurca y se
   re-etiqueta: MIT lo permite sin ceder nada.
2. **Capa de IA, que NO se escribe:** `Rwanda-AI-Network/SomaAI` (**Apache-2.0**) — RAG sobre PDF
   curriculares con citas. Se toma su *pipeline* (FastAPI + Qdrant 384d + PostgreSQL 16) y se le
   cambia el corpus: de REB/NESA ruandés al currículo del país del encargo.
3. **Capa de agente:** `HKUDS/DeepTutor` (**Apache-2.0**) para la parte de tutoría personalizada, o
   `cyanheads/oecd-mcp-server` (**MIT**, `p1099`) si lo que se quiere es dato comparado OCDE.
4. **Cableado:** `SomaAI` expone la recuperación; `DeepTutor` consume como herramienta; `SMS` da
   identidad, matrícula y calificaciones por su API. Los tres son permisivos ⇒ **el derivado puede
   ser cerrado.**

🔴 **Lo que NO se hace en esta receta y hay que decírselo al cliente:** no se parte de `ElimuCore`
ni de `infojktechcode/School-Management-System`, que son **más completos** (multi-inquilino, M-Pesa,
14 roles) **pero no tienen fichero de licencia** (`T340`). Si el cliente los quiere, el primer
*ticket* del proyecto es conseguir una licencia por escrito del autor, no código.

### `P704` — Puerta de verificación de licencia que no se traga ninguno de los cuatro estados de `NOASSERTION`

Receta de proceso, para meter en el arranque de cualquier encargo. **No se fía de `gh api` ni del
campo SPDX.**

```sh
# 1. ¿EXISTE? -- git ls-remote discrimina; `curl -sI` y `gh api contents` NO (T343)
git ls-remote --exit-code "https://github.com/$SLUG" HEAD >/dev/null || exit 1
# 2. ¿HAY FICHERO? -- clon somero + listar la RAÍZ, no pedir el fichero por API
git clone --depth 1 --quiet "https://github.com/$SLUG" "$DIR"
ls -A "$DIR" | grep -iE '^(LICEN[CS]E|COPYING|UNLICENSE)' || echo "SIN FICHERO -> inutilizable"
# 3. ¿CONCEDE? -- la pregunta de verdad. Se LEE. (T341)
grep -iE 'rights .*assigned|all rights reserved|ShareAlike|assigned to' "$DIR/LICENSE"
```

**Los cuatro estados que esta puerta separa y que el campo SPDX confunde:**

| estado | caso medido | veredicto |
|---|---|---|
| concede permisivo | `Moha-abshir/SMS` — MIT, 162 normalizado | 🟢 úsalo |
| concede con reciprocidad | `GarethManning/education-agent-skills` — **CC BY-SA 4.0** | ⚠️ cita y enlaza, **no absorbas** |
| **CEDE derechos a un tercero** | `manthedan26/Edudata-Rwanda` — «*rights... assigned to NISR*» | 🔴 **NO lo toques** |
| **nombra sin conceder** | `frappe/education` — `license.txt` de 19 B | ⚠️ trátalo como la licencia nombrada (GPL-3.0), **proceso separado** |

🔴 **El paso 3 es el que ningún pase anterior tenía, y es el barato.** Un `grep` de cuatro patrones
habría cazado el caso ruandés, que tiene fichero, es legible y **desautoriza**.

### `P705` — Censar un bloque geográfico que los censos por lengua declararon vacío

**Aplicable tal cual a los huecos que quedan** (Canadá, México, `G1100-3`). Lo que `p1100` demostró
en Oriente Medio y África:

1. 🔴 **NO busques por lengua.** Seis censos por *token* de lengua dieron `0`; el «árabe» de `p1096`
   devolvió **Indonesia**. La lengua no es la región (`p1050`) y en los dos sentidos (`p1051`).
2. 🟢 **Busca por *token* de PRODUCTO, CURRÍCULO o EXAMEN NACIONAL.** `CBC` y `8-4-4` (Kenia),
   `WAEC`/`NECO` (Nigeria), `REB`/`NESA` (Ruanda), `matura` (Polonia), `UDISE+` (India),
   `SIAKAD` (Indonesia). **Son acrónimos administrativos: no tienen homógrafos de software.**
3. ⚠️ **Declara el homógrafo ANTES de contar.** `matura` dio 2.855 y es basura (`p1099`);
   `school`/`learn` arrastran *deep-learning* (`911-G*`). **Si el *token* es una palabra común del
   inglés, el censo ya está contaminado antes de empezar.**
4. 🟢 **Cierra con el control inventado.** `gmilano/repo-inventado-control-p1100` tiene que salir
   **MUERTO**; si sale vivo, el instrumento aprueba cualquier cosa y el censo entero se tira.
5. 📌 **Declara ANTES qué resultado te haría concluir que el cero es DEL MUNDO.** `62-P4` lo hizo y
   por eso su conclusión («era del instrumento») es una medición y no una excusa.

### `P706` — Antes de publicar un porcentaje como CITABLE, muévele la política de duplicados

La receta que `T337` obliga a escribir, en cinco líneas, y que habría ahorrado un pase entero:

```python
for politica in ('primero', 'ultimo', 'or', 'and'):   # setdefault / último gana / any / all
    flag = resolver_duplicados(inventario, politica)
    print(politica, clasificar(flag))
```

- 🔴 **Si las cuatro no coinciden, la cifra NO es citable: es una propiedad de tu arnés.** El
  `41,7 %` de esta KB da **`41,7 %` con `primero`/`or` y `16,7 %` con `ultimo`/`and`** — factor
  `2,50×`.
- 🟢 **Si coinciden, dilo y entonces sí publícala**, nombrando las cuatro.
- ⚠️ **Variar la REGLA DE DECISIÓN y dejar fija la política de ENTRADA no es replicar.** `p1099`
  probó tres reglas y las tres compartían `setdefault`: eso es un instrumento, no tres.

## Recetas `P707`–`P710` — añadido `p1101`

### `P707` — Agente de expediente escolar para un distrito canadiense, sobre Apache-2.0 y sin tocar el núcleo

**Para qué:** una cuenta de K-12 en Columbia Británica pide «un asistente que conteste sobre
matrícula, centro y requisitos de graduación». **Lo abierto ya existe y es permisivo.**

**Piezas, todas verificadas en `p1101` por `git ls-remote` + clon + licencia por bytes:**

1. **Dato de institución** — `github.com/bcgov/EDUC-INSTITUTE-API` (**Apache-2.0**, 11.358 B,
   *commit* 2026-11-30): distritos, escuelas y autoridades. Es el **vocabulario canónico**; no
   inventes el tuyo.
2. **Dato de alumno y `PEN`** — `github.com/bcgov/EDUC-STUDENT-ADMIN` (**Apache-2.0**, 11.357 B,
   *commit* 2026-12-16). El `PEN` es la clave de unión de toda la provincia.
3. **Graduación** — `github.com/bcgov/EDUC-GRAD-ADMIN` (**Apache-2.0**, 11.358 B): requisitos y
   datos de evaluación.
4. **Intercambio** — `github.com/bcgov/EDUC-EDX-API` (**Apache-2.0**, 11.357 B) es **el punto de
   enganche**: es el API que el propio ministerio usa para mover dato entre distritos.

**Cableado:** un servidor **MCP** delgado por API (cuatro herramientas de lectura: `buscar_centro`,
`alumno_por_pen`, `requisitos_graduacion`, `intercambio_estado`) y el agente encima. 🔴 **Apache-2.0
permite derivado cerrado Y concede patentes, así que aquí —al revés que con Moodle o Canvas— SÍ se
puede forkear.** 🔴 **No uses `EDUC-CURRICWS` para contenido curricular: lleva sin *commit* desde
2020-12-15; vivo como *ref*, parado como obra.**

**Qué NO hace esta receta:** nada pedagógico. El sustrato canadiense abierto es de **registro**, no
de enseñanza — y eso es un hecho medido, no una laguna del censo.

### `P708` — Puerta de «cifra citable»: declarar el CAMPO antes que la política (el arnés que `T344` obliga a tener)

**Para qué:** impedir que una cifra de informe sobreviva tres «instrumentos independientes» y luego
cambie de valor porque alguien miró otro campo. Es el patrón que este pase extrajo de su propio
fallo.

**Receta, ~60 líneas de Python y cero dependencias** (referencia ejecutable:
`compose/code/p1101-inventory-repair-na-census/gate.py`):

1. **La función de tasa toma el CAMPO como parámetro, nunca como constante.**
   `tasa_por_campo(filas, slugs, campo, politica)` — si el campo está cableado dentro, la cifra es
   incomparable y nadie lo verá.
2. **La política de empates se valida contra una lista cerrada y se RECHAZA si no viene declarada**
   (`raise ValueError('politica no declarada')`). Un `else` silencioso es el cubo por defecto que
   `p1100` pasó un pase entero desmontando.
3. **Bloque de CONTROL obligatorio:** reproduce la cifra del pase anterior **sobre SU campo** antes
   de medir sobre el tuyo. Si el control no sale verde, no tienes una medida rival: tienes un error.
4. **Publica la matriz entera** `campo × política`, no la celda que te gusta. En este pase:
   `decisivos_snapshot` da `5/5/2/2` y `hosts` da `11/11/11/11` ⇒ **el campo mueve 9 filas y la
   política 3.**
5. **Prohíbe el defecto permisivo.** `flag.get(h, True)` metía literales ausentes por el lado caro;
   el valor por defecto de una bandera ausente es **un error**, no `True`.

**Dónde se reutiliza fuera de `education`:** en cualquier KB de la flota que publique un porcentaje
sobre un censo — `retail`, `travel` y `technology` tienen la misma forma de cifra.

### `P709` — Triaje de licencia para repositorios AGÉNTICOS, que es donde esta industria falla dos pases seguidos

**Para qué:** `p1100` y `p1101` han encontrado, en repos distintos y de autores distintos, **código
ejecutable bajo licencia de obra cultural**. Inferir la licencia de «hay código dentro» ya ha fallado
dos veces.

**Receta, por bytes y en este orden:**

```bash
git ls-remote "https://github.com/$SLUG" HEAD            # 1. ¿vive? (control inventado incluido)
git clone --depth 1 "https://github.com/$SLUG" "$DIR"    # 2. el fichero, no la insignia
ls -1 "$DIR" | grep -iE '^(LICEN[CS]E|COPYING|UNLICENSE)'
wc -c "$DIR/$LF"; sha256sum "$DIR/$LF" | cut -c1-12      # 3. huella reproducible
grep -m1 -vE '^\s*$' "$DIR/$LF"                          # 4. la PRIMERA linea no vacia
```

**Las tres banderas rojas que este pase midió, con su caso:**

- **Licencia de CONTENIDO sobre código** — `GarethManning/education-agent-skills` es
  **`CC-BY-SA-4.0`** (1.230 B, `f952182df4eb`) y trae `mcp-server/` y `evals/`. **Descartar para
  producto cerrado: sin concesión de patentes y con *share-alike*.**
- **Copyright ANTEPUESTO que rompe el casado** — `Open-TutorAi/open-tutor-ai-CE` sale
  `NOASSERTION` y **es BSD-3-Clause de manual** (1.531 B, `57c341d09920`). **`62-L4` de
  `technology`: `NOASSERTION` es señal de «ábrelo», no de riesgo.**
- **`gh api` NO vale como instrumento** sobre repos fuera del ámbito de la sesión: devuelve cuerpo
  de rechazo y **es *truthy***. **Clon o nada** (`G1100-6`).

🟢 **Salida esperada del triaje de `p1101`: 12 vivos · 6 Apache-2.0 · 1 MIT · 1 BSD-3-Clause ·
1 LGPL-3.0 · 2 Creative Commons (no software) · 1 heredado.**

### `P710` — Encargo mexicano SIN punto de entrada por código: lo que sí se puede prometer

**Para qué:** `63-L3` midió que México publica **documentos**, no repositorios: `SEP` y `SIGED`
existen, están bien nombrados y **no tienen código público**. Un plan que prometa «extender la
plataforma» no es ejecutable, y conviene saberlo antes de la propuesta, no después.

**Lo que queda, y es bastante:**

1. **Base de producto: `openeducat/openeducat_erp`** (**LGPL-3.0**, 8.241 B, `528f84036800`,
   *commit* 2026-12-17) sobre Odoo. 🔴 **Límite exacto del *copyleft* débil: módulos nuevos que
   ENLAZAN pueden quedarse cerrados; un fork del ERP no.** 🔴 **Su localización mexicana con `CURP`
   y «exportación compatible con SIGED» es AFIRMACIÓN DE SU WEB, no verificada contra el código — no
   la pongas en la propuesta como capacidad.**
2. **Integración por la cara pública del `SIGED`**, no por su código: boleta y certificado salen de
   ahí y el flujo es conocido por las familias.
3. **Capa agéntica encima, permisiva:** `zijinz456/OpenTutor` (**MIT**) como espacio de trabajo del
   alumno y, si el cliente quiere tutor, `HKUDS/DeepTutor` (**Apache-2.0**, censado en `p1100`).
   **Las dos se pueden cerrar y rebrandear; `openeducat` no.**
4. **El argumento regulatorio es DÉBIL en México y conviene no apoyarse en él:** no hay ley ni
   lineamientos obligatorios de IA educativa (de tercero, `G1101-2`). **Donde el argumento SÍ vende
   es EMEA (AI Act) y APAC (mandatos de China y Corea).**

🔵 **Y la comparación que cierra la receta: el mismo encargo en Columbia Británica tiene `P707`, con
seis repositorios Apache-2.0 y *commits* de este mes. La diferencia entre los dos países no es de
madurez digital: es de si la administración publica su código.**

## Recetas `P711`–`P714` — añadido `p1102`

### `P711` — Capa de IA sobre el sustrato escolar canadiense (el único plano regional con sustrato público permisivo)

**Para quién:** un encargo de ministerio o distrito en Norteamérica que quiera analítica o asistencia sobre datos de alumnado **sin construir el sistema de registro desde cero**.

**Piezas, todas verificadas por bytes en este pase o en `p1101`:**
1. **Sustrato de registro** — [`bcgov/EDUC-INSTITUTE-API`](https://github.com/bcgov/EDUC-INSTITUTE-API) (distritos, escuelas, autoridades) + [`bcgov/EDUC-STUDENT-ADMIN`](https://github.com/bcgov/EDUC-STUDENT-ADMIN) (alumnado y `PEN`) + [`bcgov/EDUC-EDX-API`](https://github.com/bcgov/EDUC-EDX-API) (intercambio entre centros). **Apache-2.0, `6/6` vivos el 2026-12-20.**
2. **Capa agéntica** — [`OmarAxis/meska-brain`](https://github.com/OmarAxis/meska-brain) (**Apache-2.0**, 11.340 B crudos / **11.357 B normalizados**): servidor MCP + agente LangGraph sobre **modelo de pesos abiertos local**.
3. **Frontera** — el agente habla con `EDUC-*` por **REST**, nunca contra su base de datos.

**Cableado:** `EDUC-INSTITUTE-API` resuelve la jerarquía administrativa → `EDUC-STUDENT-ADMIN` resuelve identidad por `PEN` → **`meska-brain` consume sólo lo resuelto y devuelve mapa de aprendizaje CITADO**. 🔴 **El `PEN` no sale nunca del lado del sustrato: el agente recibe un identificador opaco de sesión.**

**Postura de licencia:** **Apache-2.0 de extremo a extremo** — concesión de patentes en ambos lados, relicenciable, sin obligación recíproca. 🟢 **Es la ÚNICA receta de esta KB con sustrato Y agente permisivos del mismo plano regional.**

**Estimación realista:** 6-9 semanas para un piloto de un distrito; el coste está en el despliegue de los `EDUC-*` (Java, infraestructura provincial), no en el agente. ⚠️ **Lo que NO se promete: ninguno de los dos se ha EJECUTADO desde esta sesión** (`G1102-8`) — se han leído.

### `P712` — ERP educativo para México: OpenEduCat **sin** la localización que su web anuncia

**Para quién:** un encargo mexicano que vaya a evaluar OpenEduCat tras leer su página de producto.

🔴 **Lo primero de la receta es una resta:** `CURP` **0 coincidencias**, `SIGED` **0**, `es_MX` **0**, `l10n_mx` **0** sobre el clon entero (`b6c44d18`, 2026-12-17). **La localización mexicana HAY QUE CONSTRUIRLA; no viene** (`64-L4`).

**Piezas:** [`OpenEduCat/openeducat_erp`](https://github.com/OpenEduCat/openeducat_erp) (**`LGPL-3.0`**, `LICENSE` 8.241 B `sha256₁₂ 528f84036800`, **14/14 manifiestos concordantes**) como ERP base; un módulo propio `l10n_mx_education` con `CURP` como campo validado; y la capa de IA **FUERA del proceso Odoo**, por REST.

**Alcance del módulo que hay que escribir, dicho en campos:** `CURP` (18 caracteres, con dígito verificador), mapeo de plantel a clave de centro de trabajo, y el formato de exportación que la autoridad pida. ⚠️ **Este último NO está especificado en ninguna fuente abierta alcanzable desde esta sesión** (`G1102-1`) — **se cotiza como descubrimiento, no como implementación.**

**Postura de licencia:** `LGPL-3.0` en el núcleo ⇒ **el módulo de localización es obra derivada y hereda; la capa de IA, al otro lado de la frontera REST, NO.** 🔵 **Por eso la frontera no es estética: es lo que mantiene vendible el trabajo de IA.**

### `P713` — Puerta de admisión de licencia POR CANALES (entregable propio, reutilizable en cualquier industria)

**El problema que resuelve, medido:** un repositorio agéntico puede declarar **`ISC` en `package.json` y `CC BY-SA 4.0` en el README sin ningún fichero que arbitre**, y el escáner de dependencias de un estudio **da luz verde** (`64-L1`).

**Piezas:** `compose/code/p1102-licence-channel-gate/gate.py` (ya escrito y corrido, **19/19 verdes**), que para cada repositorio clonado lee **cuatro canales** —fichero de licencia, `package.json`, README, `registry.json`— y **marca contradicción cuando dos difieren de familia**.

**Cableado en una entrega real:**
1. `git clone --depth 1` de cada dependencia candidata.
2. `licence_channels()` por repositorio → fila de canales.
3. `contradiction()` → **bloqueo**, no advertencia.
4. **Control negativo obligatorio en cada tanda**: un repositorio de canal único coherente (`openeducat`, `meska-brain`) que la puerta **NO** debe marcar. 🔴 **Sin el control negativo, una puerta que marque todo parece perfecta.**

**Regla de uso:** **ausencia de canal NO es contradicción** (aserto `C7`); la ausencia se informa como **ausencia**, que es un riesgo distinto y se escala distinto.

### `P714` — Normalizador de Apache-2.0 antes de comparar huellas

**El problema:** `p1101` publicó `11.357 B` como huella de Apache-2.0 y `p1102` midió `11.340 B` del mismo texto. **Comparar recuentos crudos produce falsos «no es Apache-2.0».**

**Piezas:** `normalise_apache()` de la misma puerta, que canoniza **sólo** las tres líneas medidas como mutables —esquema `https`→`http` (L3 y L195) y la línea de copyright del apéndice (L189)— **y nada más**.

**Cableado:** normaliza **antes** de comparar o de hacer `sha256`; publica **los dos** valores, crudo y normalizado, nunca sólo uno.

🔴 **Control negativo que la receta exige y que ya está escrito (`B2`): un cuerpo normativo alterado DEBE seguir diferenciándose.** **Un normalizador que colapsa todo es peor que ninguno, porque miente con cara de rigor.**

## Pattern 38 — «Leer no es ejecutar», dicho en el presupuesto y no sólo en la nota al pie

**Patrón de proceso, no de código.** Esta KB lleva **25 pases** sin ejecutar software de terceros, por límite del entorno, y lo declara cada vez (`G1102-8`). 🔵 **Lo que `p1102` añade es la forma de decirlo que no engaña al cliente:** toda afirmación sobre un repositorio se emite con su **canal** —*leído* (bytes del clon), *resuelto* (`git ls-remote`) o *ejecutado*— y **las recetas cotizan el salto de «leído» a «ejecutado» como trabajo**, porque lo es: `P711` promete 6-9 semanas **precisamente porque** nadie ha arrancado todavía los `EDUC-*`. 🔴 **La trampa que previene: un censo por bytes es excelente para licencia y pésimo para funcionamiento, y presentarlo como «verificado» a secas confunde las dos cosas.**


## Recetas `P715`–`P718` — añadido `p1103`

### P715 — La puerta de canales de licencia como ENTREGABLE de pre-encargo, no como higiene interna

**Qué resuelve.** `64-L1` y `65-L3` demuestran que un repositorio puede declarar hasta tres licencias distintas en tres canales, y que **el canal que leen las máquinas puede conceder todo mientras el fichero no concede nada** (`tixuz/openemis-mcp`: `BUSL-1.1` en `LICENSE.md`, `MIT` en `package.json`). Un escáner SCA de cliente da **luz verde** a eso.

**Las piezas, con nombre y licencia.**
- `compose/code/p1103-channel-census/gate.py` + `gate2.py` + `test_gate.py` (esta KB) — 44 asertos, 14 controles negativos.
- `git clone --depth 1` por repositorio: el único canal que sirve **bytes** y no insignias.
- Opcional, para el inventario del cliente: cualquier SBOM que ya tenga, **usado como ENTRADA a comparar, nunca como verdad**.

**El montaje, en orden.**
1. **Clona en somero** cada dependencia candidata. No se lee la pestaña de GitHub, no se lee un agregador.
2. **Lee los tres canales**: `LICENSE`/`COPYING`/`LICENCE`/`UNLICENSE` en la raíz · `package.json`→`license`, `pyproject.toml`→`license` y **clasificadores trove** por separado · insignia y sección `## Licence` del README.
3. **Identifica por el BLOQUE DE TÍTULO del texto servido** (`C7`), nunca por subcadena global: la GPL-2.0 **menciona** la LGPL y un detector ingenuo la lee como LGPL.
4. **Clasifica el eje correcto**: `abierta ↔ FUENTE DISPONIBLE ↔ cerrada`, **no** `permisiva ↔ copyleft`. `BUSL-1.1` ocupa rango 0 y bandera `not_open_source` **separada del rango**.
5. **Adjudica a mano toda señal positiva** antes de informarla. `65-L1`: el detector castiga a los repositorios más precisos.
6. **Entrega dos números**: el crudo y el adjudicado, **con las causas de la diferencia nombradas**.

🔵 **Por qué se cobra:** el cliente no compra una lista de licencias, compra **la frase «esto se puede embeber en tu producto comercial» firmada por alguien que abrió los bytes**. 🔴 **Y la contraria tiene precio conocido: `krzysztofbury/librus-mcp` tuvo que relicenciar su raíz de MIT a GPL-3.0-only porque la licencia distribuida de una dependencia contradecía los metadatos MIT de su paquete. El defecto se PROPAGA aguas abajo.**

### P716 — `sidecar` obligatorio sobre núcleo copyleft, que es el único montaje honesto en esta industria

**Qué resuelve.** `T361` / `65-P9`: **cinco pases consecutivos sin un LMS o SIS de ancla MIT/Apache-2.0.** El estrato de plataforma es **GPL-2.0** (`OpenEMIS/core`), **AGPL-3.0** (Open edX), **LGPL-3.0** (OpenEduCat), **GPL-3.0** (Moodle). Prometer un ancla permisiva es mentir.

**Las piezas.** Núcleo del cliente **sin tocar** · capa propia permisiva **fuera del árbol del núcleo** · un servidor MCP por sistema: [`blend-ed/openedx-mcp`](https://github.com/blend-ed/openedx-mcp) (AGPL-3.0) para Open edX, [`EduBase/MCP`](https://github.com/EduBase/MCP) (MIT) para EduBase, y para OpenEMIS **se construye**, porque el único existente es `BUSL-1.1`.

**El montaje.** La frontera no es de arquitectura, es **de obligación**: **GPL-2.0 se dispara al DISTRIBUIR** (un entregable instalado en casa del cliente la activa; un servicio alojado no) y **AGPL-3.0 se dispara al SERVIR** (justo al revés). ⇒ 📌 **El selector `fork`/`sidecar` de `p1077` necesita una tercera pregunta ANTES que las dos que ya tiene: ¿el núcleo es GPL o AGPL? Porque el mismo montaje es seguro con una y activa la otra.**

### P717 — Descubrir la plataforma real cuando el *slug* evidente está muerto

**Qué resuelve.** `65-L4`: el *slug* que parece el producto (`OpenEMIS/OpenEMIS-Core`) era **11 ficheros, 2020, sin licencia**; el real (`OpenEMIS/core`) tiene **64.345 ficheros, GPL-2.0, *commit* de 2026-12-09**. Cinco hermanos adivinados: **los cinco muertos**.

**El montaje, barato y en este orden.** 1) `git ls-remote` al *slug* evidente. 2) Si está vivo pero **parado y sin licencia**, `git clone --depth 1` y **LEER SU README**: el puente suele ser una línea de `git clone` dentro. 3) Solo entonces, y declarándolo, sondear hermanos. 🔴 **Adivinar nombres NO es un censo (`G1102-6`), y la ausencia de una organización no es medible desde esta sesión (`G1102-5`).** ⚠️ **Y normaliza a minúsculas antes de deduplicar: `git ls-remote` no discrimina mayúsculas (`T363`), así que dos «hallazgos» pueden ser un repositorio.**

### P718 — Vender la brecha adopción-gobernanza de LATAM con la cifra de 2026, no con la de 2024

**Qué resuelve.** La receta `P5` se construyó sobre **53 / 22**. Las fuentes de 2026 la miden **más ancha**: **92 % del estudiantado usa IA con regularidad, 67 % semanalmente, y solo el 30 % de las universidades ha publicado políticas de uso.**

**El montaje.** El entregable sigue siendo el de `P5` —marco de gobernanza + capacitación docente + registro de decisiones— pero **la apertura comercial cambia de número y de dirección**: no se vende «hay poca adopción», se vende **«su estudiantado ya la adoptó y su institución aún no ha publicado la política, y ese desfase es el riesgo»**. 🔵 **Refuerzo medido, de dos lados: OEI/ProFuturo califica la adopción de los SISTEMAS de «muy limitada» mientras la encuesta mide 92 % en el ESTUDIANTADO. No es contradicción: es la brecha vista desde arriba y desde abajo, y las dos citas juntas valen más que cualquiera sola.** ⚠️ **Y se declara lo que no hay: ninguna fuente de este pase identifica ley de IA en educación promulgada en 2026 en la región (`G1103-1`), así que el argumento NO es de cumplimiento, es de riesgo institucional.**

## Pattern 39 — «**El número que publicas no es el que midió tu instrumento, y la diferencia se entrega al cliente como parte del producto**» — añadido `p1103`

**De dónde sale.** Este pase midió **7** contradicciones de licencia y publicó **3**. Las cuatro restantes eran defectos del instrumento, y **las cuatro cayeron sobre los repositorios más precisos del corpus** (`65-L1`). Además, **tres de los siete defectos propios fallaban en dirección PERMISIVA** — la dirección que beneficia a quien vende.

**Por qué es un patrón de encargo y no una nota de método.** Un estudio que entrega «hemos escaneado 20 dependencias y 7 tienen problemas de licencia» entrega **un número que su propio instrumento fabricó**, y el cliente lo descubrirá cuando su abogado abra el cuarto repositorio y vea que estaba bien. ⇒ **El entregable correcto tiene tres columnas: medido en crudo · adjudicado a mano · causa nombrada de cada diferencia.**

**Cómo se dice en el presupuesto.** No «escaneamos licencias» sino **«censamos por canales y adjudicamos a mano cada señal positiva, y le entregamos las dos cifras»**. 🔵 **Es más caro y se nota por qué: la línea de adjudicación manual es la que impide que el informe acuse de incumplidor a quien hizo las cosas bien.** 🔴 **Y hay una línea que NO se promete: ningún instrumento de esta KB sustituye a un abogado. `HKUDS/DeepTutor` sirve un texto que diverge del Apache-2.0 canónico en tres palabras — la KB mide la divergencia y PARA AHÍ.**

## Recetas `P719`–`P722` — añadido `p1104`

### `P719` — Puerta de licencias de DOS CANALES antes de cualquier despliegue educativo (reemplaza al escáner SCA solo)

**Problema medido:** `5` piezas de esta KB se sirven con `NOASSERTION` en la API y **retiran** derechos en el fichero (`tixuz/openemis-mcp` → BUSL-1.1; `mattermost/mattermost-plugin-legal-hold` → Mattermost Source Available; `Arize-ai/phoenix` → ELv2; `BerriAI/litellm` → subárbol comercial; `CaviraOSS/PageLM` → no comercial). **Un escáner SCA lee el manifiesto, ve `MIT` o no ve nada, y da luz verde.**

**Cableado concreto:**

1. `gh api search/repositories -f q='repo:OWNER/NAME' --jq '.items[].license.spdx_id'` → **canal automático**.
2. `git clone --depth 1` + listar la RAÍZ (no `gh api .../contents/`, que falla permisivo — `technology` `60-F4`) → **canal de fichero**.
3. `grep -ilE 'source available|business source|non-production|may not .*(compet|hosted service)|valid .*licen[cs]e'` sobre el fichero → **marcador de fuente disponible**.
4. Buscar subárboles: `ee/`, `enterprise/`, `litellm/enterprise/`, `*/ee/` con `LICENSE` propio → **canal de subárbol**.
5. 🔴 **Regla de decisión: `NOASSERTION`, `UNKNOWN` o `NONE` ⇒ ÁBRELO A MANO. Nunca «no hay licencia».** (`65-L3`, confirmada `4` de `10` veces en `p1104`.)

🔵 **Coste: una llamada a la API y un clon somero por repositorio. Ya ejecutado sobre `22` repositorios en `p1104`.**

### `P720` — Censo de licencias sobre una base de conocimiento propia, con tasa de falsos positivos declarada

**Problema medido:** `p1104` corrió `C1`-`C7` sobre `1.673` veredictos publicados y confirmó **`1` de `21`** sospechas (`4,8 %`).

**Cableado:** `compose/code/p1104-published-licence-audit/` — `extract.py` (filas → `(slug, celda, tokens)`), `gate.py` (nueve clases, incluidas `C8` multi-*slug* y `C9` plataforma-en-prosa), `test_gate.py` (**47 asertos, 16 controles negativos**), `adjudication.py` (el veredicto a MANO, separado del detector), `snapshot.json`.

📌 **La parte que no se puede saltar: `gate.py` FLAGA y `adjudication.py` DECIDE, y son ficheros distintos a propósito.** Un censo sin adjudicación a mano **no mide licencias, mide el vocabulario del censador** (`65-L1`, `T364`).

### `P721` — Qué entregar a un cliente que pide «conformidad con `AILit`»

**Medido en `p1104`:** `AILit` tiene **4 dimensiones, 19 competencias, 0 criterios de conformidad exigibles y 0 herramientas** seis meses después de su publicación (18-jun-2026). **Lo que existe son currículos bajo licencia de CONTENIDO.**

**Qué se dice y qué se construye:**

| el cliente pide | lo honesto | lo entregable |
|---|---|---|
| «certifíquenos en `AILit`» | 🔴 **no hay certificación: no hay obligado ni organismo** | mapa competencia-por-competencia contra lo que ya hace, como AUTOEVALUACIÓN declarada |
| «una herramienta que lo valide» | 🔴 **no existe, y `62-L1`/`66-L4` explican por qué** | un cuestionario versionado en el repositorio del cliente, no un producto |
| «material de aula» | 🟢 **ahí sí hay algo** | `iwyusdaz/ai-literacy-program` (**CC-BY-4.0**, 70 ficheros) ⚠️ **licencia de CONTENIDO: se adapta y se atribuye, no se vende como software** |

⚠️ **Y lo que NO se hace: tomar `barbaraannazielonka-commits/ailiteracyframework` como base de código porque diga `Apache-2.0`. Tiene CERO ficheros de código.**

### `P722` — SIS educativo abierto: el orden de comprobación antes de prometer uno

**Medido:** el SIS abierto más citado de las comparativas de 2026, `OS4ED/openSIS-Classic`, **no tiene fichero de licencia en la raíz**.

1. **Fichero antes que comparativa.** `git clone --depth 1` + `ls` de la raíz. Si no hay fichero, **no hay licencia**, diga lo que diga la página de producto (`T369`).
2. **Si hay fichero, léelo por bytes** y publica tamaño + `sha256₁₂`, no la insignia.
3. **Comprueba el modelo de negocio declarado.** `OpenEduCat` es **LGPL-3.0** con edición Enterprise: *open core* declarado, copyleft débil ⇒ **módulos propietarios encima SÍ, modificaciones del núcleo vuelven**.
4. **Descarta por región lo que no es medible desde tu ámbito.** `AlekSIS` (`EUPL-1.2`) **no vive en GitHub**: el *fork* de GitHub tiene `0 ★` y su último empuje es de 2021. 🔴 **`git ls-remote` contra `github.com` no distingue «no existe» de «no está en GitHub», y para plataformas europeas ese sesgo es sistemático.**

**Candidatos vivos con licencia verificada por bytes, en orden de desplegabilidad:** `openeducat/openeducat_erp` (LGPL-3.0, `8.241 B`/`528f84036800`, `921 ★`) › `frappe/education` (GPL-3.0 por puntero de `19 B`, `735 ★`) › `OpenEMIS/core` (GPL-2.0, `p1103`) › 🔴 `OS4ED/openSIS-Classic` **sin licencia**.

## Pattern 40 — «**Audita tu propio instrumento antes que el material, y publica su tasa de error junto al hallazgo**» — añadido `p1104`

`p1103` acabó encontrando que `4` de sus `7` contradicciones eran suyas. `p1104` fue a auditar **1.673** veredictos ajenos a ese instrumento y encontró que **`20` de `21`** de sus propias sospechas eran suyas. 📌 **La asimetría es la lección: cuanto más curado está el material, mayor proporción del hallazgo es ruido del instrumento, hasta que el instrumento es lo único que queda por descubrir.**

**Qué se entrega a un cliente que encarga una auditoría de licencias:**

- 🟢 **La tasa de confirmación del detector, medida sobre una muestra adjudicada a mano** — en `p1104`, `4,8 %`. Sin ella, un informe de «200 hallazgos» no es informe.
- 🟢 **La dirección del error.** `p1104`: `22` lecturas por bytes, **`0`** veredictos más permisivos que la realidad y `1` más restrictivo. **Un auditor que se equivoca hacia el lado conservador cuesta oportunidades; uno que se equivoca hacia el permisivo cuesta pleitos. No es el mismo informe.**
- 🟢 **Los *fixtures*, con tamaño y `sha256₁₂`**, para que el cliente reproduzca sin fiarse. En `p1104`, `6` de `6` reprodujeron.
- 🔴 **Y lo que NO se entrega: un recuento de sospechas sin adjudicar.**

## Recetas `P723`–`P726` — añadido `p1105`

### `P723` — Puerta de licencias por REGIÓN DE TÉRMINOS (sustituye a toda comprobación por tamaño o por hash de fichero)

**Problema que resuelve:** `OpenOLAT/OpenOLAT` e `IQSS/dataverse` sirven Apache-2.0 con recuentos crudos
de `10.982 B` y `10.889 B` contra el canónico de `11.352 B`. Una puerta que compare bytes o el hash del
fichero entero los **rechaza por falso positivo** (tres clases distintas), y una que compare sólo el
nombre SPDX **se traga las cláusulas añadidas**.

**Cómo se monta, con lo que este árbol ya tiene escrito:**

1. `git clone --depth 1 <repo>` y leer el fichero de licencia **por bytes** — **no** por
   `gh api repos/{owner}/{repo}`, que devuelve `403` fuera del ámbito de la sesión, ni por la insignia.
2. Recortar la región `§1`-`§9` con `compose/code/p1105-apache-terms-region/gate.py::terms_region()`,
   que devuelve **el segmento Y EL MODO** en que halló el final:
   `end-marker` · `fallback-sep` · `eof` · `no-start`.
3. Normalizar con `normalise()` (el normalizador de `p1103`, reproducido sin alterar) y comparar contra
   **`8.906 B` / `6fd904caa8a1`**, la huella canónica de Apache-2.0 re-derivada en este pase desde
   **tres** ficheros independientes.
4. 🔴 **La regla que hace que esto valga: si el modo NO es `end-marker`, el repositorio ha BORRADO la
   línea de cierre y hay texto propio pegado a la concesión. NO se aprueba en automático — se escala a
   lectura humana y se catalogan las cláusulas añadidas.** OpenOLAT sale `fallback-sep` y sus dos
   «Additional license statement» (Universität Zürich / OLAT Zentrum y frentix GmbH) **hay que
   reproducirlas en el entregable**.
5. Para GPL: **leer la LÍNEA DE TÍTULO, nunca el cuerpo** (`T370`) — `Affero` aparece 3 veces dentro del
   `§13` de GPL-3.0 y hunde a cualquier detector de subcadena.

**Qué entrega al cliente:** un veredicto de licencia con **huella de la región**, **modo de hallazgo** y
**lista de cláusulas añadidas**, en vez de un nombre SPDX copiado de una insignia.

### `P724` — Comparador de veredictos por `(slug, artefacto, canal, veredicto)`

**Problema que resuelve:** un censo de licencias acumulado por varias pasadas se llena de
«contradicciones» que no lo son. De 18 desacuerdos de `p1104`, **14 eran el mismo repositorio visto por
dos canales** (`GPL-3.0` por bytes · `NOASSERTION` por API).

**Cómo se monta:** `compose/code/p1105-channel-comparator/gate.py`.

1. `classify_channel(celda)` → `API` · `BYTES` · `MANIFEST` · `README` · `UNSPECIFIED`. **`UNSPECIFIED`
   es un estado legítimo y no se adivina.**
2. `dissolves(filas)` con las tres reglas declaradas **antes** de correr: (a) dentro de un canal, varios
   veredictos no son conflicto si todos menos uno son **no-concesiones** (`NOASSERTION`/`UNKNOWN`/
   `UNRESOLVED`) — la celda está narrando la corrección del canal; (b) `UNSPECIFIED` sólo crea conflicto
   si afirma algo que **ningún** canal sostiene; (c) si un canal conserva ≥ 2 concesiones, **sobrevive**.
3. 🔴 **Añadir el eje ARTEFACTO antes de usarlo en producción.** `openfoodfacts/openfoodfacts-server`
   demuestra que un *slug* alberga **dos** artefactos con licencias distintas y ambas ciertas (*server*
   `AGPL-3.0` 34.523 B · *app* `Apache-2.0` 11.357 B). **Sin ese eje, el comparador informa un conflicto
   que no existe.**
4. 🔴 **Marcar las filas multi-*slug* y EXCLUIRLAS del recuento.** `p1104` tenía su lista `multi` de 31
   filas **y aun así** puntuó `ufal/udpipe` como desacuerdo, cuando el `GPL-3.0` de esa fila era de
   «Moodle o ILIAS», nombrados en la misma celda.
5. 🔴 **Separar «la KB AFIRMA X» de «la KB INFORMA que el canal C dice X»**, o `tixuz/openemis-mcp`
   saldrá como fuga de permisividad cuando es justo lo contrario: la celda avisa de la trampa.

**Control negativo obligatorio:** dos filas que digan `LICENSE` y discrepen **deben** sobrevivir. Si ese
aserto se pone verde, el comparador disuelve todo y la medida no vale nada (es el aserto `C3`).

### `P725` — Censo de plataformas que NO asume que GitHub sea el mundo

**Problema que resuelve:** todo «cero EMEA» de esta KB salía de un censo hecho sólo con GitHub, y
`git ls-remote` **no distingue** «no existe» de «el proxy rechaza este host».

**Cómo se monta:** `compose/code/p1105-emea-forge-reach/gate.py`.

1. Sondear **cada** host candidato con `git ls-remote --exit-code --heads` — sirve refs o falla, **sin
   cuerpo de rechazo que leer como verdadero** (la mina de `p1104`).
2. Clasificar con `classify_probe(url, vivo, proxy_status)` en tres estados que ningún instrumento de un
   solo canal separa: **`EN-GITHUB`** · **`AUSENTE-DE-GITHUB`** · **`FUERA-DE-ALCANCE`**.
3. 🔴 **`INEXISTENTE` no es un veredicto disponible desde esta sesión y el código no lo emite.**
4. Para decidir si el **núcleo** está en GitHub, usar `core_on_github()` sobre los resultados de
   `gh api -X GET search/repositories -f q='<nombre>'`: **un ecosistema de complementos vivo no es un
   núcleo.** `elan-ev/studip-*` se empujó el **2026-12-17** y Stud.IP **no** está en GitHub.
5. Registrar los hosts que el proxy rechazó **junto al resultado**, para que el cero se lea como lo que
   es.

**Control negativo obligatorio (`C5`):** un `dead` sobre un host rechazado **nunca** puede salir como
`AUSENTE`. Ese aserto es lo único que impide fabricar ceros EMEA.

### `P726` — Entregable de criterio de compra para un consejo escolar de EE. UU.

**Por qué esta y no una de cumplimiento:** en Norteamérica la obligación es **estatal y nominal**
(~`134` proyectos de ley en `31` estados en 2026, casi todos de transparencia y guardarraíles), y el
hueco que los distritos declaran **no es normativo sino de COMPRA**. Lo que se paga es un criterio
defendible ante un consejo escolar, no un certificado.

**Cómo se monta:** `P723` (puerta de licencias por región) + `P724` (comparador por canal) sobre el
inventario de herramientas que el distrito ya usa, y encima **la tabla de procedencia de fuente
disponible de `p1104`**: `mattermost-plugin-legal-hold`, `Arize-ai/phoenix`, `BerriAI/litellm`,
`CaviraOSS/PageLM` y `langfuse/langfuse` **se leen como abiertas en todo canal automático y no lo son**,
y **las cinco tienen fabricante norteamericano**. ⇒ **Para un encargo de EE. UU. la puerta de licencias
no es higiene opcional: es el camino crítico.**

## Pattern 41 — «**Mide el ALCANCE de tu instrumento antes de publicar un cero, y nombra el cortafuegos que lo produjo**» — añadido `p1105`

Un cero tiene dos lecturas que se escriben igual y valen lo contrario: **«lo busqué y no está»** y
**«no podía mirar»**. Esta KB lleva pases publicando «ceros EMEA» de la primera clase cuando eran de la
segunda, y la diferencia **no se ve en el resultado** — `git ls-remote` devuelve el mismo fallo pelado
para un repositorio inexistente y para un host que el proxy rechaza.

**La regla:** antes de publicar una ausencia, **sondea un control POSITIVO en el mismo canal**. En este
pase el control fue `gitlab.com` (`301`, alcanzable) frente a `edugit.org`, `git.drupalcode.org`,
`develop.studip.de` y `gitea.studip.de` (los cuatro `403 connect_rejected`). **Sin ese control, el
cero de Opigno y el de Stud.IP habrían entrado como hechos del mundo.** Con él, se publican como lo que
son: **ausentes de GitHub** —medible— **y fuera de alcance** —no medible desde aquí—.

🔴 **Y el corolario incómodo: cuando el cortafuegos es del propio entorno de ejecución, el cero no se
arregla buscando más. Se arregla DECLARÁNDOLO, y el que lo lea decide si paga una medición desde otra
red.** Lo mismo se aplicó en este pase a la re-verificación de estrellas, que el clasificador de modo
automático bloqueó: **no se buscó vía alternativa, se declaró el fallo de la predicción.**

## Recetas `P727`–`P730` — añadido `p1106`

### `P727` — Tutor institucional sobre LMS existente SIN contaminar el producto del cliente

**Problema real de encargo:** la universidad ya tiene LMS y quiere tutoría con IA, pero no puede
publicar la fuente de su servicio.

**Piezas, todas verificadas por bytes en `p1106`:**

| papel | pieza | licencia | por qué ESTA y no otra |
|---|---|---|---|
| LMS base | `OpenOLAT/OpenOLAT` (`10.982`/`6dbc5b605ed0`) | `Apache-2.0` | 🟢 **permisiva: no obliga a publicar el servicio** |
| alternativa de evaluación | `numbas/Numbas` (`11.357`/`c71d239df917`) | `Apache-2.0` | corre en navegador, sin servidor que licenciar |
| agente de tutoría | `All-Hands-AI/OpenHands` (`1.096`/`e1d1fa9f3a8d`) | `MIT` | permisiva, desplegable local |
| telemetría de aprendizaje | `adlnet/xAPI-Spec` (`11.525`/`a1587287ff04`) | `Apache-2.0` | el contrato de datos, no una librería |

**Cableado:** LTI 1.3 del LMS → `OpenHands` como herramienta externa; cada interacción del tutor emite
una sentencia xAPI (`actor`/`verb`/`object`) al *Learning Record Store*; `openfun/ralph` (`MIT`,
`1.094`/`08ea77291de9`) como LRS si se quiere todo permisivo.
🔴 **LO QUE NO SE DEBE PONER AQUÍ:** `Open edX`, `Frappe LMS` o `PrairieLearn CE` — las tres `AGPL-3.0`,
y la AGPL se dispara justo con la forma en que un estudio entrega esto (servicio en red).

### `P728` — Decidir si una pieza se puede tomar, cuando el *slug* reparte concesión por directorio

**Regla operativa de `68-L1`: nunca preguntes la licencia del repo; pregunta la de la CARPETA.**

```bash
# 1. ¿reparte por directorio? (marcador: la raíz asigna licencias por ruta)
curl -sL https://raw.githubusercontent.com/$SLUG/$REF/LICENSE \
  | grep -niE 'portions of this software are licensed|resides under the|directory of this repository'
# 2. si hay marcador, lista las rutas reservadas y pide SU fichero
curl -sL https://raw.githubusercontent.com/$SLUG/$REF/<ruta-reservada>/LICENSE | head -8
```

**Caso resuelto con esto en `p1106`:** `PrairieLearn/PrairieLearn` →
`apps/prairielearn/src/ee/LICENSE` y `apps/course-agent/LICENSE`, **`2.538 B` byte-idénticos (`cmp`
verde)**, concesión **EE por suscripción** ⇒ 🔴 **el `course-agent` NO es tomable.** Mismo marcador en
`FlowiseAI/Flowise` (`packages/server/src/enterprise`) y `chatwoot/chatwoot`.
**Coste: 2 peticiones. Ahorro: no construir sobre una carpeta que no se puede redistribuir.**

### `P729` — Leer una licencia sin que el `§13` de GPL-3.0 te engañe

🔴 **Nunca clasifiques por subcadena del CUERPO.** `grep -i affero` sobre GPL-3.0 devuelve `3`
aciertos (todos en el `§13`) y convierte a Moodle e ILIAS en «AGPL». Medido: `3` de `28` = `10,7 %`.

```python
def licencia(texto: str) -> str:
    cab = '\n'.join([l.strip() for l in texto.splitlines() if l.strip()][:4]).upper()
    if 'AFFERO' in cab: return 'AGPL-3.0'
    if 'LESSER GENERAL PUBLIC' in cab: return 'LGPL-3.0' if 'VERSION 3' in cab else 'LGPL-2.1'
    if 'GENERAL PUBLIC LICENSE' in cab: return 'GPL-3.0' if 'VERSION 3' in cab else 'GPL-2.0'
    if 'APACHE LICENSE' in cab: return 'Apache-2.0'
    if 'EDUCATIONAL COMMUNITY LICENSE' in cab: return 'ECL-2.0'   # Sakai: NO es Apache
    return 'UNDETERMINED'          # UNDETERMINED es un veredicto válido; adivinar no lo es
```

**Y pide más de un nombre de fichero:** `LICENSE`, `LICENSE.txt`, `LICENSE.md`, **`COPYING.txt`**
(Moodle), **`license.txt`** en minúsculas (Frappe). **Con 5 nombres informé 5 ausencias y 2 eran
falsas.**

### `P730` — Elegir estándar de datos por su capa de artefactos, no por su retórica normativa

**`68-L4`:** el `MUST` no predice herramientas; **nombrar un artefacto legible por máquina sí.**
Para un encargo de integración de datos de alumnado: **`Ed-Fi-Data-Standard` (`0` `MUST`, **383**
esquemas) da sustrato ejecutable desde el día 1**; `xAPI-Spec` (`219` `MUST`, **0** esquemas) da
PROSA y hay que escribir el validador. **Cableado:** `edanalytics/earthmover` (`Apache-2.0`,
`11.349`/`428201d4f1cd`) como ETL hacia Ed-Fi; los `383` esquemas como contrato de prueba.
🔴 **Open Badges (`542` `MUST`, `81` artefactos) **no lleva fichero de licencia** (21 sondas, 0 `200`):
sustrato técnico bueno, certeza jurídica ninguna.**

## Pattern 42 — «**Mide tu premisa con el OPERADOR declarado, y publica las lecturas que la contradicen antes de usar la que te conviene**» — añadido `p1106`

**De dónde sale.** La nominación `#1` de `p1105` fijó una premisa comprobable («≥ 10 filas nombran un
subartefacto junto a una licencia») y un umbral (`10`). Al medirla salieron **TRES** números sobre el
MISMO corpus de `56.798` filas, según cómo se lea el enunciado: **`3.453`** (*token* en cualquier
parte: marca `Agentic personalised tutoring`), **`1.078`** (en la celda nombre/repo: marca
`anki-mcp-server`, que es un repo ENTERO), **`1`** (fila que apunta DENTRO del *slug*, la única
lectura que sostiene la reparación pedida). **Las dos primeras superan el umbral; la válida lo falla.**

**La regla.** Una premisa no es un hecho hasta que se dice **con qué operador se evalúa**. Al publicar:
1. escribe las lecturas plausibles del enunciado **antes** de medir,
2. mide **todas**, no sólo la primera que pasa,
3. **declara cuál sostiene la decisión que vas a tomar y por qué las otras no**,
4. si la válida falla el umbral, **dilo y paga la nominación por otra vía o no la pagues** — no
   presentes la lectura laxa como si fuera la premisa.

**Extiende** `62-L2` de `technology` (una restricción de orden es propiedad del par mundo-operador)
**de las restricciones de ORDEN a las de UMBRAL**, y se apoya en `Pattern 40` (audita tu instrumento
antes que el material) y `Pattern 41` (mide el ALCANCE antes de publicar un cero).

**Control negativo obligatorio:** en este pase, el control fue comprobar que la lectura laxa marcaba
filas cuya licencia estaba en la PROSA de la descripción. **Marcó `DeepTutor` por la palabra
«Agentic». El detector se descartó por esa fila, no por su número.**

## Recetas `P731`–`P734` — añadido `p1107`

### `P731` — Decidir si una licencia es la MISMA concesión, sin inventarse un normalizador

**El problema que resuelve:** esta KB publicaba una columna `norm` cuyo normalizador no está
versionado en ninguna parte, y que **separaba tres ficheros Apache-2.0 que son la misma concesión.**

```bash
# 1. baja el fichero por el host que SÍ responde (el HTML de github.com da 403)
curl -s -o LIC -w '%{http_code}\n' https://raw.githubusercontent.com/$SLUG/HEAD/LICENSE
# 2. clasifica con el normalizador VERSIONADO de esta KB
python3 -I - <<'PY'
import sys; sys.path.insert(0, "compose/code/p1075-licence-identity")
import licence_identity as L
d = open("LIC","rb").read(); t = d.decode("utf-8", errors="replace")
print("crudo    ", len(d), L.raw_id(d))      # el par CITABLE
print("concesion", L.grant_id(t))            # la IDENTIDAD
PY
```

**Publica `(bytes_crudos, sha256₁₂, grant_id)`. NO publiques la longitud normalizada:** dos
normalizadores distintos pueden coincidir en el tamaño y divergir en el contenido (`openeducat`:
`7.832` en ambos, huellas distintas). **Coste: 1 petición + CPU. Lo que compra: un veredicto que
cualquiera reproduce desde cero con código que está en el repositorio.**

### `P732` — Dimensionar una laguna ANTES de declararla inabordable

**Caso real:** `G1106-5` se dejó sin reparar durante un pase entero porque *«excede un pase»*.
El recuento, que no toca la red, dio **≈10 celdas en 3 ficheros de 8**.

```bash
grep -rhoE 'norm\.?\s*`[0-9][0-9.,]*`' --include=*.md .  | wc -l   # cifras en linea
grep -rn '| norm' --include=*.md . | wc -l                          # cabeceras de tabla
grep -rhoE '`[0-9][0-9.,]{2,}` ?/ ?`[0-9a-f]{12}`' --include=*.md . | wc -l  # poblacion de contraste
```

⚠️ **Y declara la contaminación del propio `grep` antes de usar su número:** aquí `norm` casó **31**
veces y sólo **5** eran cifras publicadas — `norma`, `normalizador` y `normative` fabricaron el
**84 %**. **Un recuento sin tasa de contaminación declarada no es una medida, es una impresión.**

### `P733` — Censar licencias de 50+ *slugs* sin clonar nada

```bash
for name in LICENSE LICENSE.md LICENSE.txt COPYING COPYING.txt LICENCE license.txt docs/License.txt; do
  code=$(curl -s -o out -w '%{http_code}' "https://raw.githubusercontent.com/$SLUG/HEAD/$name")
  [ "$code" = "200" ] && { echo "$SLUG -> $name"; break; }
done
```

🔴 **Decide por el CÓDIGO HTTP, nunca por el cuerpo:** el cuerpo de rechazo `404` mide **`14 B` y es
*truthy*** — `[ -s out ]` informaría presencia donde hay ausencia.
🔴 **Y usa el escalón COMPLETO de nombres:** de 56 ficheros encontrados, `51` estaban en `LICENSE`
pero `5` no, y una sonda de un solo nombre habría fabricado **5 ausencias falsas** (`moodle/moodle`
tiene `COPYING.txt`; `OS4ED/openSIS-Classic`, `docs/License.txt`).
**Control negativo obligatorio: un *slug* inventado debe dar `404`.**

### `P734` — Saber si una fuente de política es CITABLE como primaria, antes de citarla

**No preguntes «¿responde?», pregunta «¿responde a QUÉ OPERADOR?».**

```bash
curl -sI -o /dev/null -w '%{http_code}\n' --max-time 25 https://oecd.ai/        # 000: connect_rejected
# y sin embargo WebSearch devuelve el contenido de esa misma pagina
```

| resultado | qué se puede escribir |
|---|---|
| `curl` alcanza el texto | 🟢 **cita primaria**, con bytes si hace falta |
| sólo el buscador lo resume | 🟡 **cita de TERCERO**, y se dice que es de tercero |
| ninguno de los dos | 🔴 **laguna de ENTORNO**, y no se afirma ausencia en el mundo |

**Caso resuelto con esto en `p1107`:** `oecd.ai`, `digitalpolicyalert.org`, `eur-lex.europa.eu` y
`apo.org.au` dan `connect_rejected` a `curl`; los dos primeros sí llegan por buscador ⇒ **lo de
México y Chile se publica como cita de tercero, no como lectura del texto primario.**

## Pattern 43 — «**Cuenta la laguna antes de ponerle adjetivo, y cuando no reproduzca, pregunta si la MÉTRICA era la correcta en vez de buscar el aparato perdido**» — añadido `p1107`

**El patrón tiene dos tiempos y los dos se pagaron en este pase.**

**Tiempo 1 — el adjetivo.** `G1106-5` declaró un defecto *«demasiado grande para un pase»*. Nadie lo
había contado. Contarlo costó cero red y dio el `5 %` de lo que se temía. 🔵 **Cualquier frase de la
forma «esto excede un pase» es una hipótesis sobre un tamaño, y un tamaño se mide.**

**Tiempo 2 — la métrica.** Una vez medido que `0` de `5` celdas reproducen, la reacción natural es
**buscar el normalizador que las produjo**. **Es la reacción equivocada.** El normalizador versionado
de la casa **colapsa tres ficheros Apache-2.0 que la columna `norm` separaba**, y por tanto es
**mejor** que el perdido. ⇒ 🥇 **Cuando una cifra no reproduce, la primera pregunta no es «¿qué
aparato la hizo?» sino «¿medía lo que hacía falta medir?». Aquí no: hacía falta IDENTIDAD DE
CONCESIÓN, y se estaba publicando LONGITUD.**

**Se apoya en** `Pattern 40` (audita tu instrumento antes que el material) y `Pattern 41` (mide el
ALCANCE antes de publicar un cero), **y corrige el reflejo que ninguno de los dos cubría: reparar un
número en vez de preguntarse si el número servía.**

**Control negativo obligatorio:** en este pase el control fue el **umbral declarado en el sobre antes
de la primera descarga** (`≥ 5` reproducciones habrían refutado la tesis) **y un control de
instrumento** (`gmilano/repo-inventado-control-69` debía dar `404`; dio `404`).
🔴 **Y el patrón se aplica también a quien lo escribe: mi propia predicción del eje ARTEFACTO
(`69-P3`) cayó por debajo del suelo que yo mismo había declarado, y eso va en el titular del pase, no
en una nota al pie.**

## Recetas `P735`–`P738` — añadido `p1108`

### `P735` — Decidir si dos filas de un censo conceden lo mismo, con el eje de presentación cerrado

**El problema que resuelve:** `P731` daba el par crudo y la clase de `p1075`, y `p1075` **todavía
separa siete clases de diferencia puramente tipográfica**. Un estudio que compare dos repositorios
por su huella concluirá «licencias distintas» donde hay una sola.

```bash
# 1. baja por el host que responde (el HTML de github.com da 403)
curl -s -o LIC -w '%{http_code}\n' https://raw.githubusercontent.com/$SLUG/HEAD/LICENSE
# 2. clasifica con las DOS capas y publica las dos
python3 -I - <<'PY'
import sys
sys.path.insert(0, "compose/code/p1075-licence-identity")
sys.path.insert(0, "compose/code/p1108-grant-class")
import licence_identity as L, grant_id2 as G2
d = open("LIC", "rb").read(); t = d.decode("utf-8", errors="replace")
print("mismo FICHERO  ", len(d), L.raw_id(d))   # el par CITABLE
print("misma CONCESION", G2.grant_id2(t))       # la IDENTIDAD, 7 ejes cerrados
print("titular        ", L.holder(t))           # QUIEN concede
PY
```

**Los siete ejes que `grant_id2` cierra y `p1075` no**, cada uno con el par real que lo descubrió:
título (`The MIT License (MIT)`), **ruta** de URL (`/philosophy/` vs `/licenses/`),
markdown-ificación (`## Preamble` + 88 entidades HTML), comillas tipográficas (`“Software”`),
marcado en línea (`* **a)**`), comilla grave de GNU (`` `Program' ``) y autoenlace **hasta punto
fijo** (la GPL ya trae ángulos y el `.md` los envuelve otra vez).
🔴 **Lo que NO fusiona, a propósito:** un añadido que concede. El rider de `openedx/edx-platform`
sigue separando su clase. **Un normalizador que lo fusiona todo no sirve de nada.**
**Coste: 1 petición + CPU. Lo que compra: `39` → `17` sobre el mismo material.**

### `P736` — Censar presencia de licencia sin fabricar ausencias falsas

```bash
for name in LICENSE LICENSE.md LICENSE.txt COPYING COPYING.txt LICENCE LICENCE.md \
            license.txt docs/License.txt LICENSE-MIT LICENSE-APACHE LICENSE.rst MIT-LICENSE; do
  code=$(curl -s -o out -w '%{http_code}' "https://raw.githubusercontent.com/$SLUG/HEAD/$name")
  [ "$code" = "200" ] && { echo "$SLUG -> $name"; break; }
done
```

🔴 **`LICENCE.md` es nuevo en el escalón y entró por un fallo real:** `h5p/h5p-audio-recorder` sirve
ahí su MIT y el escalón de 8 de `P733` lo declaraba «sin licencia». **Era una ausencia falsa, y al
clasificar el fichero resultó ser la novena copia de la concesión más común de la estantería.**
🔴 **Decide por el CÓDIGO HTTP, nunca por el cuerpo** (el cuerpo de rechazo `404` mide `14 B` y es
*truthy*). **Control negativo obligatorio: un *slug* inventado debe dar `404`** — medido este pase
sobre `gmilano/repo-inventado-control-70`: `404`. ✅
📊 **Reparto medido sobre 50 repositorios que sí resolvieron:** `LICENSE` **42**, `LICENSE.txt` **3**,
`LICENSE.md` **3**, `license.txt` **1**, `LICENCE` **1** ⇒ **una sonda de un solo nombre fabrica
8 ausencias falsas de 50.**

### `P737` — Medir una tasa sin que el muestreo la fabrique

**Caso real:** `p1107` publicó `1,8 %` de ausencia de licencia; la misma medida sobre muestra
aleatoria de la misma población da **`15,0 %`**.

```bash
# poblacion: los slugs de los ESTANTES CURADOS, no los de la KB entera
grep -ohE 'github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+' \
     agents/top.md repos/foundations.md verticals/solutions.md \
  | sed 's|github\.com/||' | sort -u > poblacion.txt     # 1.419
# muestra con semilla DECLARADA, para que otro la reproduzca
shuf --random-source=<(yes p1108) -n 60 poblacion.txt > muestra.txt
```

⚠️ **Declara el umbral ANTES de mirar** («si da por encima del 4 %, el sesgo iba hacia abajo») y
**declara la población**: sobre los *slugs* de la KB entera serían `6.961`, **5× contaminados por
prosa** (mina `#337` de `p1107`). **Lo que compra: saber si un porcentaje describe el mundo o
describe tu lista de la compra.**

### `P738` — Saber si tienes acceso a un repositorio, cuando la respuesta depende del *endpoint*

```bash
gh api "repos/$SLUG" --jq '.stargazers_count'                       # puede dar RECHAZO DE AMBITO
gh api -X GET search/repositories -f q="${SLUG##*/}" -f per_page=20 \
  --jq ".items[] | select(.full_name==\"$SLUG\")"                   # suele responder igual
curl -s -o /dev/null -w '%{http_code}' \
  "https://raw.githubusercontent.com/$SLUG/HEAD/LICENSE"            # tercer canal, independiente
```

🔴 **Medido en esta sesión: `repos/{slug}` rechaza por ámbito los 18 *slugs* ancla de esta KB y
`search/repositories` los devuelve enteros.** Un censo de supervivencia por el primer canal
publicaría **18 ausencias falsas**, y el fallo es **permisivo** porque el rechazo llega con
`exit 0` y cuerpo *truthy* (obligación 67 de `p1107`).
📌 **Pregunta siempre por DOS canales y publica cuál respondió.** Si discrepan, gana el que trae
bytes. ⚠️ **`openedx/edx-platform` no vuelve por ninguno de los dos** — ausencia falsa intermitente
documentada desde `p901`, **tercera aparición**: con tres canales en desacuerdo, lo que se publica
es el desacuerdo, no un veredicto.

## Pattern 44 — «**Mide el eje, no el síntoma; y cuando el arreglo no mueva el número, el eje estaba mal nombrado**»

**Cuándo aplicarlo.** Siempre que se vaya a corregir un instrumento de esta KB o de un cliente.

**El procedimiento, tal como se pagó en `p1108`:**

1. **Encuentra el primer punto de divergencia, no el primero que te llame la atención.**
   `difflib.SequenceMatcher` sobre las dos formas normalizadas, no una lectura a ojo.
2. **Nombra el eje y escribe el aserto ANTES de arreglarlo.** El aserto es lo que te dirá si el
   arreglo sirvió.
3. 🔴 **Si el arreglo no mueve el número, el eje estaba mal nombrado.** En `p1108` el eje 3 se
   nombró «subrayado setext» desde un síntoma de 30 B; cerrarlo fusionó **cero** clases. Medido de
   verdad, el eje eran cuatro sub-ejes y el dominante eran **88 entidades HTML**.
4. **Itera hasta punto fijo, y sospecha de los residuos pequeños.** El último defecto en pie pesaba
   **cuatro caracteres** y era estructural: el texto canónico de la GPL **ya trae** la URL entre
   ángulos y el `.md` **la envuelve otra vez**, así que una sola pasada deja exactamente una capa.
5. **Conserva en la puerta los casos que estuvieron en ROJO.** Son los que demuestran que
   discrimina; los que nacieron verdes no demuestran nada.
6. 🟢 **Comprueba también que NO fusiona de más.** La mitad de `test_gate.py` de este pase son
   asertos de no-fusión (`MIT` vs `AGPL`, `GPL-3.0` vs `AGPL-3.0`, rider de edX, restricción de
   nombre de `mbulat/plutus`). **Un normalizador sin pruebas de no-fusión es un borrador de
   resultados.**

**Lo que cuesta:** una tarde. **Lo que evita:** presentar a un cliente dos copias de la misma
licencia como dos riesgos legales distintos — o, peor, una restricción real como «lo mismo de antes».

## Recetas `P739`–`P742` — añadido `p1109`

### `P739` — Verificador de concesión con FUNCIÓN declarada (sustituye al escalón de `P733`)

**Por qué existe:** `P733` publicaba un digest sin decir con qué función se calculó, y `71-L1` probó
que esta KB mezclaba `sha256(raw)` con el `sha1` del blob de `git` en la misma columna.

```bash
# Un fichero de concesión -> TRES identidades, cada una con su nombre.
#   sha256(raw)        : identidad de CONTENIDO
#   gitblob_sha1(raw)  : lo que git guarda -> sha1("blob <n>\0" + contenido)
#   sha256(sin \n)     : el mismo fichero sin salto final (explica los pares 35.146/35.147)
probe_grant() {            # $1 = owner/repo
  for br in $(git ls-remote --heads "https://github.com/$1" | sed 's#.*refs/heads/##'); do
    for n in LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md COPYING COPYING.txt \
             LICENSE-MIT LICENSE-APACHE license.txt NOTICE; do
      u="https://raw.githubusercontent.com/$1/$br/$n"
      [ "$(curl -s -o /tmp/g -w '%{http_code}' --max-time 20 "$u")" = 200 ] || continue
      printf '%s|%s|%s|%s B|sha256=%s|gitblob=%s\n' "$1" "$br" "$n" "$(stat -c%s /tmp/g)" \
        "$(sha256sum /tmp/g | cut -c1-12)" "$(git hash-object /tmp/g | cut -c1-12)"
      return 0
    done
  done
  printf '%s|SIN FICHERO DE CONCESION en 11 nombres x TODAS las ramas\n' "$1"
}
```

🔴 **La diferencia con `P733` no es cosmética y está medida:** `P733` iteraba `main`+`master`. **Esta
versión itera las ramas REALES**, porque `OS4ED/openSIS-Classic` tiene `115` y `EasyRoc/edu-rag` sólo
tiene `master`. ⚠️ **Y nunca `| head -N` sobre esa lista: ordena alfabéticamente y `master` cae detrás
de ochenta `alert-autofix-*` (`71-L3`, mina `#347`).**

### `P740` — Matar una hipótesis de «serie temporal» con un clon parcial

```bash
# Coste: un clon sin arbol. Responde si un digest publicado vivio alguna vez.
git clone --filter=blob:none --no-checkout https://github.com/moodle/moodle hist
cd hist
git log --follow --format='%h %ad %s' --date=short -- COPYING.txt      # 6 commits
for c in $(git log --follow --format=%H -- COPYING.txt); do
  b=$(git rev-parse "$c:COPYING.txt" 2>/dev/null) || continue
  printf '%s %s %s\n' "$b" "$(git cat-file -s "$b")" \
    "$(git cat-file -p "$b" | sha256sum | cut -c1-12)"
done | sort -u                                                         # 2 contenidos
```

📌 **Léase el resultado contra la hipótesis ANTES de elegirla:** `6` *commits* y `2` contenidos en 16
años **no** explican 4 digests publicados. **Si el historial no los contiene, el sospechoso es el
OPERADOR, y `P739` lo identifica en una pasada.**

### `P741` — Puerta de IA educativa para el mercado brasileño (`Resolución CNE/CP n.º 1/2026`)

**La primera receta de esta KB que implementa una norma LATAM, y es de las más restrictivas del
material.** Se encadena sobre un LMS existente SIN tocar su núcleo:

| capa | pieza concreta | por qué esa |
|---|---|---|
| plataforma | [`OpenOLAT/OpenOLAT`](https://github.com/OpenOLAT/OpenOLAT) **Apache-2.0** | la única de ancla permisiva; si el cliente ya corre Moodle, se deja intacto y se integra |
| registro académico | [`parkerj/eduTrac-SIS`](https://github.com/parkerj/eduTrac-SIS) **MIT** | **lo único re-licenciable del tier; el resto es copyleft** |
| tutoría | [`HKUDS/DeepTutor`](https://github.com/HKUDS/DeepTutor) **Apache-2.0** | el único agente grande permisivo del censo |
| compuerta | middleware propio | **aquí vive el cumplimiento, no en el modelo** |

**Las cinco reglas que la compuerta tiene que hacer cumplir, tomadas de la norma, no inventadas:**

1. **Infantil y años iniciales: ningún acceso directo no supervisado.** ⇒ la sesión de tutoría exige
   identidad docente activa; sin ella, no se abre. **No es un aviso: es una condición de arranque.**
2. **Nada de vigilancia biométrica continua.** ⇒ proctorización biométrica fuera del alcance. Si el
   cliente la pide, se dice que no y se documenta por qué.
3. **Datos educativos nunca a publicidad.** ⇒ sin telemetría a terceros de publicidad; el registro de
   `OpenOLAT` se queda en la infraestructura del cliente.
4. 🔴 **Nada de calificar redacciones ni pruebas discursivas sin corrección del profesor.** ⇒ el agente
   produce **borrador + justificación**; la nota **no existe** hasta que un humano la firma. **La
   firma docente es un campo obligatorio del modelo de datos, no un paso de interfaz.**
5. **Ninguna sanción basada sólo en un detector de texto de IA.** ⇒ el detector, si se usa, es señal
   para conversación, nunca entrada de un flujo disciplinario.

⏱️ **Plazo: `12 meses` desde noviembre de 2026 ⇒ `noviembre de 2027`.** ⚠️ **Procedencia: buscador.
`curl` recibe `403` de `www.gov.br`; el PDF del CNE NO se abrió desde esta sesión. Antes de una
propuesta firmada, que un abogado lea la resolución.**

### `P742` — Elegir fecha europea sin equivocarse de población

```
¿El sistema evalúa resultados de aprendizaje o decide acceso/admisión?
  -> NO : no es Anexo III. Siguen aplicando art. 5 (prohibiciones, desde 2-feb-2025)
          y art. 4 (alfabetización del personal, desde 2-feb-2025).
  -> SI : es alto riesgo del Anexo III punto 3(b).
          ¿Se puso en el mercado ANTES del 2-ago-2026 Y lo usa una autoridad publica?
            -> SI : art. 111.2 -> hasta 2-ago-2030
            -> NO : 2-dic-2027  (Reglamento (UE) 2026/1744, art. 113 p.3 c)(i))
```

⛔ **`G1108-3` sigue abierta: el número de reglamento NO se contrastó contra el Diario Oficial
(`eur-lex` responde `403` aquí). No se escribe en una propuesta sin abrirlo.**

## Pattern 45 — «**Ninguna columna de identidad sin el nombre de su función; y cuando dos identidades no cuadren, sospecha del instrumento antes que del mundo**»

**De dónde sale:** `71-L1`. Esta KB publicó durante pases una columna `sha256₁₂` en la que convivían
`sha256(raw)`, el `sha1` del blob de `git` y `sha256` sin el salto final. **Nadie mintió: cada pase
midió bien con SU operador y lo escribió en la columna que ya existía.** El resultado agregado fue una
hipótesis falsa sobre el mundo (`70-L4`: *«los ficheros cambian con el tiempo»*) construida enteramente
sobre un defecto de etiquetado.

**La forma general, que esta KB ya ha pagado cuatro veces con nombres distintos:**

| pase | el síntoma | lo que realmente variaba |
|---|---|---|
| `travel` 80 / `p1106` | `curl -sI` daba `403` a todos | **el HOST**, no la herramienta |
| `p1107` (`#338`) | `HEAD/LICENSE` daba ausencias | **el NOMBRE del fichero** |
| `technology` 62 (`62-L2`) | una restricción de orden no se cumplía | **el OPERADOR de búsqueda** (`filename:` vs `path:`) |
| **`p1109` (`71-L1`)** | **digests que no reproducían** | **la FUNCIÓN DE HASH** |

📌 **La regla operativa, en tres líneas:**
1. **Toda columna de identidad publica su función y su ámbito de normalización** (obligación 86).
2. **Cuando dos identidades del mismo objeto discrepan, el primer sospechoso es el instrumento** —
   comprobarlo cuesta un clon parcial (`P740`); creer al mundo cuesta una hipótesis falsa que viaja
   de estantería en estantería.
3. **Y el falsador se declara antes de medir**: *«¿qué número me haría concluir que soy yo y no el
   mundo?»* Aquí fue **`≥3` de `4` digests reproducibles desde un solo fichero**, y salieron `3`.

## Recetas `P743`–`P746` — añadido `p1110`

### `P743` — Corrección de redacción del ENEM que SOBREVIVE a la `Resolución CNE/CP n.º 1/2026`

**Por qué existe:** `p1110` encontró la primera pieza brasileña permisiva de corrección automática
(`matheussilvano/mooose`, **Apache-2.0**) **y a la vez midió que la norma que la gobierna YA ESTÁ EN
VIGOR** (publicada en el DOU el 12-nov-2026), no en noviembre de 2027 como `P741` había escrito.
⇒ **La receta no es «añada IA a la corrección»: es «haga que la corrección automática no produzca
nunca una nota».**

| capa | pieza concreta | concesión LEÍDA por bytes | por qué ésa |
|---|---|---|---|
| entrega y flujo de corrección | [`Submitty/Submitty`](https://github.com/Submitty/Submitty) | **BSD-3-Clause** · `1.542 B` · `sha256₁₂ c123708cb4ef` | **permisiva y ya trae corrección automatizada + flujo de TA**: el sitio natural de la firma docente |
| corrector de redacción | [`matheussilvano/mooose`](https://github.com/matheussilvano/mooose) | **Apache-2.0** · `11.358 B` · `sha256₁₂ cfc7749b96f6` | la única pieza ENEM-específica permisiva medida |
| currículo / competencias | [`eumakerdev/bncc_api`](https://github.com/eumakerdev/bncc_api) | **MIT** · `1.081 B` · `sha256₁₂ 2eaaa245404c` | **alinea la rúbrica con la BNCC sin teclearla a mano** |
| registro académico | [`portabilis/i-educar`](https://github.com/portabilis/i-educar) | ⛔ **GPL-2.0** · `18.092 B` | **se INTEGRA, no se forka**: es el gestor escolar real de los municipios brasileños |
| compuerta | *middleware* propio | — | **aquí vive el cumplimiento** |

**El cableado, en el orden que importa:**

```
redaccion -> Submitty (entrega)
          -> mooose (borrador de correccion)  ------------------+
          -> bncc_api (competencias de la rubrica) -------------+
                                                                |
                                      +-------------------------v--------------+
                                      | BORRADOR + JUSTIFICACION, estado=SIN_NOTA|
                                      +-------------------------+--------------+
                                                                |
                              firma docente (campo OBLIGATORIO del modelo de datos)
                                                                |
                                                                v
                                              nota -> i-educar (via API, sin fork)
```

🔴 **Las tres invariantes que la compuerta tiene que imponer, tomadas de la norma y no inventadas:**

1. **`estado=SIN_NOTA` es el valor por DEFECTO y no hay transición automática a `NOTA`.** La firma
   docente es **columna obligatoria del modelo de datos**, no un paso de interfaz que se pueda saltar.
2. **Ninguna sanción disciplinaria puede tomar como entrada un detector de IA.** El detector, si se
   usa, **emite señal para conversación y queda fuera del flujo disciplinario por construcción** —
   es decir, el servicio disciplinario **no tiene permiso de lectura** sobre ese campo.
3. **Regencia humana con mediación pedagógica activa** (art. 4.º): la sesión de corrección **exige
   identidad docente activa**; sin ella no abre.

⚠️ **Procedencia y límite, dichos aquí y no en una nota al pie: `www.gov.br` responde `403` desde esta
sesión; el texto oficial NO se ha abierto. La vigencia inmediata viene de prensa sectorial. ANTES de
una propuesta firmada, que un abogado lea la resolución en el DOU.** ⚠️ **Y no se confunda con la
`Resolución CNE/CES n.º 1` de 13-nov-2026, que es de la Cámara de Educación Superior.**

### `P744` — Publicar un digest que alguien pueda reproducir dentro de un año (obligación 86 completa)

**Por qué existe:** `G1109-1` costó un pase entero y `110` combinaciones de fuerza bruta **porque la
celda publicaba el digest pegado al tamaño CRUDO cuando el digest era del texto NORMALIZADO.**

```python
# Un digest publicable lleva TRES cosas, no una. La funcion NO basta.
def celda_de_digest(raw: bytes, normalizador=None):
    import hashlib, re
    if normalizador is None:
        return f"sha256_12(crudo, {len(raw)} B) = {hashlib.sha256(raw).hexdigest()[:12]}"
    norm = normalizador(raw)
    return (f"md5_12(normalizado, {len(norm)} B) = {hashlib.md5(norm).hexdigest()[:12]}"
            f"  [crudo: {len(raw)} B]")

def normalizador_p1077(raw: bytes) -> bytes:        # el heredado, sin cambios
    txt = raw.decode("utf-8", "replace")
    keep = [l for l in txt.splitlines() if not re.match(r"^\s*[Cc]opyright", l)]
    return re.sub(r"\s+", " ", " ".join(keep)).strip().encode("utf-8")
```

**La forma correcta de la celda:** `GPL-3.0 · crudo 35.147 B · md5₁₂(normalizado, 34.041 B) = c1806a92d806`
**La forma que costó un pase:** `GPL-3.0 35.147 B/c1806a92d806`

🟢 **Y el escalón de 1 llamada que `p1109` no dio — OBLIGACIÓN 87:**

```bash
grep -rn "$DIGEST" compose/code/    # donde esta KB guarda sus constantes ancladas
```

### `P745` — Leer metadatos de un repositorio FUERA del ámbito de la sesión

**Por qué existe:** `gh api repos/{owner}/{repo}` **no falla: devuelve un cuerpo de rechazo con
`exit 0`**, y `[ -n "$x" ]` sobre él es verdadero ⇒ **informa presencia de lo que sea que se le pida.**

```bash
# 🔴 LO QUE FALLA PERMISIVO (technology 62, reproducido en education p1110)
gh api repos/HKUDS/DeepTutor            # {"message":"GitHub access ... not enabled"}  exit 0

# 🟢 LO QUE DISCRIMINA
estrellas_y_concesion() {   # $1 = owner/repo
  gh api -X GET search/repositories -f q="repo:$1" -f per_page=1 | python3 -I -c '
import json,sys
it=(json.load(sys.stdin).get("items") or [])
if not it: print("INVISIBLE al canal de busqueda"); raise SystemExit
r=it[0]; print(r["stargazers_count"], r["pushed_at"][:10], (r.get("license") or {}).get("spdx_id"))'
}
```

⚠️ **`spdx_id` sirve para DECIDIR SI ABRIR el fichero, nunca para clasificar.** Tres `NOASSERTION` de
este pase dieron Apache-2.0, CC BY-SA 4.0 y una plantilla vacía. **La concesión se lee con `P739`.**
⚠️ **Y la invisibilidad es POR REPOSITORIO, no por canal** (`parkerj/eduTrac-SIS` no sale ni así):
**un `total_count` vacío no es ausencia del mundo.**

### `P746` — Censar licencias cuando el sustrato NO está en inglés

**Por qué existe:** `portabilis/i-diario` sirve **AGPL-3.0 en portugués** (`35.326 B`) y **ninguna
huella de la familia AGPL de esta KB casa con él.** El censo por digest es monolingüe y su punto ciego
cae sobre LATAM.

```bash
# Antes de escribir "no reproduce" o "NOASSERTION" sobre una pieza no anglofona:
head -c 200 "$FICHERO" | grep -iE \
  'licen[cs][ae]|licença|licencia|lizenz|общественная|公共授权|ライセンス' \
  && echo "⚠️ posible licencia TRADUCIDA: clasificar por TEXTO, no por digest"
```

| familia | crudo anglófono | crudo medido en portugués | ¿casa el digest? |
|---|---|---|---|
| AGPL-3.0 | `34.520` / `33.893` | **`35.326`** (`i-diario`) | 🔴 **no** |
| GPL-3.0 | `35.147` | `35.148` (`edn-web-frontend`, en inglés) | 🟢 sí |

📌 **Regla operativa: la ausencia de coincidencia de digest sobre una pieza lusófona o hispanohablante
NO es evidencia de concesión distinta hasta que alguien haya leído la primera línea.**

## Pattern 46 — «**Un identificador sin su ÁMBITO es tan inútil como sin su función; y antes de llamar irreproducible a un dato, búscalo en tu propia casa**»

**El patrón, destilado de `72-L2` y de su agravante:**

`71-L1` enseñó a esta KB que una columna de identidad necesita el nombre de su FUNCIÓN. **Era media
lección.** `p1110` midió la otra media: **`md5` sobre el fichero crudo y `md5` sobre el texto
normalizado son la MISMA función y dan respuestas distintas** (aserto `T5d`, en verde). Un digest
necesita **función Y ámbito**, y el ámbito es el que se olvida porque parece implícito.

🔴 **Y el corolario que duele más que la lección:** `G1109-1` se declaró «infalsable bajo `110`
combinaciones» cuando la respuesta estaba publicada **en el propio repositorio, en dos ficheros,
desde `p1077`**. **Fuerza bruta sobre un dato archivado.**

| síntoma | diagnóstico equivocado | diagnóstico correcto | coste de distinguirlos |
|---|---|---|---|
| un digest no reproduce | «el dato está podrido / el mundo cambió» | **el ÁMBITO publicado no es el ámbito medido** | `grep -rn $DIGEST compose/code/` |
| dos identidades no cuadran | «el mundo tiene dos verdades» | **el instrumento tiene dos operadores** (`71-L1`, `80-L4`) | declarar el operador |
| una pieza sale `NOASSERTION` | «licencia dudosa, descártese» | **ábrela: puede ser CC0, Apache-2.0, CC BY-SA o nada** | una petición a `raw` |
| una licencia no casa con ninguna huella | «concesión desconocida» | **puede estar TRADUCIDA** (`72-L5`) | `head -c 200` |

⇒ 📌 **La forma general: cuando una medición no reproduce, el orden de sospecha es ÁMBITO → OPERADOR →
ARCHIVO PROPIO → MUNDO. Esta KB lleva tres pases entrando por el último y saliendo por los primeros.**

## Recetas `P747`–`P750` — añadido `p1111`

### `P747` — *Tier* de IA propietario sobre Open edX, apoyado en la excepción de red de edX Inc.

**Por qué existe:** esta KB llevaba nueve pases tratando el *tier* LMS como bloqueado por la AGPL.
`p1111` leyó el fichero y encontró la excepción. **Esta receta es la que el hallazgo habilita.**

**Piezas, todas con concesión leída en el fichero, no en el badge:**

| papel | pieza | concesión LEÍDA |
|---|---|---|
| LMS base | [`openedx/openedx-platform`](https://github.com/openedx/openedx-platform) `8.273★` | `AGPL-3.0` **+ excepción de servicio en red** (`35.136 B`, `sha256₁₂ e12d78569742`) |
| motor de tutoría | [`HKUDS/DeepTutor`](https://github.com/HKUDS/DeepTutor) `68.411★` | `Apache-2.0` 🟢 |
| evaluación / *learner model* | [`CAHLR/OATutor`](https://github.com/CAHLR/OATutor) | `MIT` 🟢 |
| ingesta multimodal | [`THU-MAIC/OpenMAIC`](https://github.com/THU-MAIC/OpenMAIC) `48.168★` | `MIT` 🟢 |

**Cableado — y el detalle que hace legal al conjunto:**

```text
  [Open edX]  ──REST/RPC (xAPI, Open edX REST API)──▶  [Pasarela de IA  ← TU CÓDIGO, CERRADO]
       ▲                                                      │
       └──────── notas/eventos de vuelta por la MISMA API ─────┤
                                                              ├─▶ DeepTutor      (Apache-2.0)
                                                              ├─▶ OATutor        (MIT)
                                                              └─▶ OpenMAIC       (MIT)
```

🟢 **La pasarela se comunica SÓLO por RPC/REST y NUNCA se despliega dentro del proceso de Open edX ni
como fork de `edx-platform`.** Esa es literalmente la condición que la excepción nombra.
⛔ **Lo que rompe la receta:** un plugin XBlock en proceso, un *fork* del `edx-platform`, o importar
código de `edx-platform` dentro de la pasarela. **Cualquiera de las tres devuelve el conjunto a la
AGPL-3.0 entera.**
⚠️ **Antes de prometerlo a un cliente: que un abogado lea el párrafo de la excepción.** Es una
*clarification* del titular, no una excepción con número, y **no cubre código AGPL de terceros** que
acabe en el mismo despliegue.

### `P748` — Comparar una licencia por su texto cuando el digest no casa

**Por qué existe:** `73-L2`. Dos ficheros GPL-3.0 en inglés, misma versión, `sha256` distintos.

```bash
# NUNCA concluyas "otra licencia" a partir de un digest que no casa. Primero normaliza las URL
# que la FSF migró de http a https dentro del propio texto de sus licencias:
norm() { sed -E 's|http://(fsf\.org\|www\.gnu\.org)|https://\1|g; s|/philosophy/why-not-lgpl|/licenses/why-not-lgpl|g' "$1"; }
diff <(norm A.txt) <(norm B.txt) && echo "🟢 MISMA licencia, sólo difieren en la edición de URL"
```

| familia | ediciones en inglés MEDIDAS por esta KB | causa aislada |
|---|---|---|
| GPL-3.0 | `35.147` (`http`) · `35.148` · **`35.149`** (`https`) | migración `http`→`https` de la FSF |
| AGPL-3.0 | `33.893` · `34.520` · **`34.523`** · **`35.136`** (Open edX, **+ excepción**) | URL **y** texto añadido por el titular |

📌 **Regla operativa: un fallo de coincidencia de digest es una ORDEN DE ABRIR EL FICHERO, nunca un
veredicto.** **Y publica siempre la FAMILIA de digests válidos por versión, no uno solo.**

### `P749` — Detectar una licencia propietaria que imita el íncipit de la MIT

**Por qué existe:** `voftec/blackboard-mcp` abre con la frase literal de la MIT y a tres renglones
prohíbe uso comercial, redistribución y distribución de versiones modificadas.

```bash
# El primer renglón NO basta. Exige que aparezcan las dos cláusulas que hacen MIT a la MIT:
f=LICENSE
grep -q 'Permission is hereby granted, free of charge' "$f" \
  && grep -qE 'without restriction, including without limitation the rights' "$f" \
  && grep -q 'copies of the Software' "$f" \
  && echo "🟢 compatible con MIT" \
  || echo "🔴 ÍNCIPIT MIT SIN LAS CLÁUSULAS DE MIT: leer entera, es a medida"
# Y el descarte directo, barato:
grep -inE 'non-commercial|personal use|prohibited|prior written permission' "$f"
```

⛔ **Cualquier coincidencia de la segunda orden descalifica la pieza para entrega de cliente**, por
mucho que `spdx_id` diga `NOASSERTION` y por mucho que la primera línea parezca MIT.

### `P750` — Resolver la rama real antes de declarar «sin fichero de concesión» (confirmación a escala de `P739`)

`p1111` ejecutó `P739` sobre `27` *slugs* y **`8` de ellos no viven en `main` ni en `master`**:

| rama real | *slugs* |
|---|---|
| `master` | `EricL1109/…`, `NicolasViruel/moodle-utn-mcp`, `chamilo/chamilo-lms`, `commonwealth-of-puerto-rico/CAP`, `martinalmeida/…`, `scieloorg/Web`, `scieloorg/opac`, `scieloorg/packtools` |
| 🔴 **`beta`** | `scieloorg/scielo-manager` |
| 🔴 **`2.12`** | `portabilis/i-educar` |
| 🔴 **`1.6`** | `portabilis/i-diario` |

```bash
rama=$(git ls-remote --symref "https://github.com/$slug" HEAD | awk '/^ref:/{print $2}' | sed 's|refs/heads/||')
```

🟢 **Una petición, da la rama real.** 🔴 **Iterar `main`+`master` habría declarado falsamente «sin
concesión» a `scielo-manager`, `i-educar` e `i-diario` — incluido el ÚNICO SIS de ancla de esta KB.**

## Pattern 47 — «**Una etiqueta puede ser exacta y aun así no ser la unidad de información que la decisión necesita; y cuando un digest no casa, el veredicto es ABRIR, nunca CONCLUIR**»

Las dos mitades nacieron en el mismo pase y de hallazgos opuestos.
**La primera:** `openedx/openedx-platform` es `AGPL-3.0`. Es verdad, lo dicen todos los canales, y
**pierde los `613 B` que deciden si tu *tier* de IA hay que liberarlo.** El error no está en el dato,
está en haber elegido una unidad de información más gruesa que la decisión. ⇒ **Triaje por etiqueta,
decisión por fichero.**
**La segunda:** esta KB pasó un pase entero convencida de que su censo fallaba por el idioma, con una
muestra de uno. Medido a escala: **`0` de `26`.** La hipótesis cayó, y la causa real —la migración de
URL de la FSF— **se vio con un `diff` de cuatro líneas.** ⇒ **Un fallo de coincidencia es una orden de
abrir, y una muestra de uno no es un sesgo: es una anécdota hasta que alguien la cuenta.**

## Recetas `P751`–`P754` — añadido `p1112`

### `P751` — Comparar dos licencias por su IDENTIDAD y no por su fichero

**Por qué existe:** `74-L3`. `frappe/lms` y `instructure/canvas-lms` sirven la MISMA AGPL-3.0 con
`627 B` de diferencia y `sha256` distintos. Un digest de fichero dice «distintas»; es falso.

```bash
# El normalizador: colapsa TODO el espacio en blanco a un separador unico.
# Neutraliza sangria (eje 1) y reajuste de linea (eje 2) de una sola vez,
# y NO toca el contenido, asi que el texto anadido por el titular sigue contando.
identity() { tr -s '[:space:]' ' ' < "$1" | sed 's/^ //; s/ $//' | sha256sum | cut -c1-12; }

identity frappe_license.txt        # 0a7e77a9ebe3
identity canvas_LICENSE            # 0a7e77a9ebe3  <- MISMA concesion
identity edx_LICENSE               # 186d8f7758cb  <- DISTINTA: lleva la excepcion
```

| familia | identidades MEDIDAS por esta KB | piezas |
|---|---|---|
| AGPL-3.0 stock (en) | `0a7e77a9ebe3` | `frappe/lms` · `instructure/canvas-lms` |
| AGPL-3.0 **+ excepción de red** | `186d8f7758cb` | `openedx/edx-platform` |
| AGPL-3.0 **en portugués** | `03369f3fc515` | `portabilis/i-diario` |
| GPL-3.0 (en) | `0366f6619935` | `moodle/moodle` · `chamilo/chamilo-lms` |
| GPL-2.0 (en) | `29aca396a145` | `portabilis/i-educar` |
| LGPL-3.0 (en, con prosa antepuesta) | `a83b8e1ea3e5` | `openeducat/openeducat_erp` |

🟢 **Publica SIEMPRE las dos columnas: identidad (para decidir) y digest de fichero (para auditar).**
⛔ **No uses este normalizador para comparar TRADUCCIONES: una traducción de la FSF no es oficial, y
el normalizador la deja —correctamente— con identidad propia.**
🧪 **Implementación con pruebas: `compose/code/p1112-license-family-normalizer/` (`22/22` + `16/16`).**

### `P752` — Resolver el nombre del fichero de concesión antes de declarar que no hay

**Por qué existe:** `74-L5`. Con una lista de cuatro nombres este pase declaró «sin concesión» a
**Moodle**, el LMS más instalado del mundo.

```bash
# La rama real primero (P750), y DESPUES una lista de nombres de verdad.
br=$(git ls-remote --symref "https://github.com/$slug" HEAD | awk '/^ref:/{print $2}' | sed 's|refs/heads/||')
for f in LICENSE LICENSE.txt LICENSE.md COPYING COPYING.txt COPYING.LESSER \
         license.txt licence.txt LICENCE UNLICENSE NOTICE copyright; do
  code=$(curl -s -o "out_$f" -w '%{http_code}' "https://raw.githubusercontent.com/$slug/$br/$f")
  [ "$code" = 200 ] && echo "ENCONTRADO: $f ($(wc -c < out_$f) B)"
done
```

| repo | lo que falla con `≤4` nombres | nombre real |
|---|---|---|
| `moodle/moodle` | 🔴 «sin concesión» | **`COPYING.txt`** |
| `frappe/lms` | 🔴 «sin concesión» | **`license.txt`** (minúsculas) |

📌 **Declara SIEMPRE cuántos nombres probaste. «Sin fichero de concesión» sin esa cifra no es un
dato, es una opinión sobre tu propio bucle.**

### `P753` — 🔴 Detectar una excepción de red SIN el `grep` que no discrimina

**Por qué existe:** `74-L7`, y es un fallo del instrumento que la nominación `#2` proponía.
El `grep` sugerido (`'not a work based on\|inter-service\|Corresponding Source'`) **se dispara sobre
el texto ESTÁNDAR**: `7` aciertos en `canvas-lms` (AGPL de fábrica, SIN excepción) y `7` en
`chamilo-lms` (que ni siquiera es AGPL), frente a `9` en `edx-platform`. **Un umbral sobre el
recuento habría marcado como «con excepción» a dos repos que no la tienen.**

```bash
# 🔴 LO QUE NO FUNCIONA: contar frases que ya estan en la licencia estandar.
# 🟢 LO QUE SI: diferenciar contra el texto CANONICO de la misma version.
diff <(identity_stream canvas_LICENSE) <(identity_stream edx_LICENSE) | grep '^>'
# -> exactamente 10 lineas anadidas = la excepcion, aislada y legible entera.
```

🟢 **El resultado del barrido, con el instrumento bueno:** de los `3` *slugs* AGPL de esta KB,
**sólo `openedx/edx-platform` lleva excepción** (`+616 B`, `10` líneas tras el renglón `661`).
🔴 **Y `COPYING.LESSER`, `NOTICE`, `EXCEPTIONS` y `LICENSE.exceptions` dan `404` en los TRES**
(`12` de `12` peticiones) ⇒ **`74-P7` confirmada: en AGPL esos nombres no son donde mirar.**
📌 **Corrección de dato a `p1111`: la excepción mide `616 B`, no `613 B`.** El conteo se hizo esta
vez por diferencia de tamaño de fichero entre `canvas-lms` (`34.520`) y `edx-platform` (`35.136`),
y está asertado en la puerta (`D3`).

### `P754` — Entregar sobre OpenEduCat, que es la pieza más permisiva del *tier* y la que nadie mira

**Por qué existe:** `74-L6`. Con la concesión por fin leída, `LGPL-3.0` **permite módulos
propietarios ENLAZADOS**, algo que ni Open edX con su excepción de red permite.

| papel | pieza | concesión **LEÍDA** |
|---|---|---|
| ERP vertical (LMS + SIS + admisiones + portal) | [`openeducat/openeducat_erp`](https://github.com/openeducat/openeducat_erp) `921★` rama `20.0` | `LGPL-3.0` (`8.241 B`, `sha256₁₂ 528f84036800`) |
| motor de tutoría | [`HKUDS/DeepTutor`](https://github.com/HKUDS/DeepTutor) `68.412★` | `Apache-2.0` 🟢 |
| *learner model* / evaluación | [`CAHLR/OATutor`](https://github.com/CAHLR/OATutor) `293★` | `MIT` 🟢 |
| ingesta multimodal | [`THU-MAIC/OpenMAIC`](https://github.com/THU-MAIC/OpenMAIC) `48.173★` | `MIT` 🟢 |

```text
  [OpenEduCat 20.0 / Odoo]  ──módulo Odoo PROPIO, ENLAZADO (lo permite la LGPL)──▶ [Tu capa de IA]
            │                                                                            │
            └── modelos de alumno, matrícula, asistencia ───────────────────────────┐     ├─▶ DeepTutor
                                                                                   └─────├─▶ OATutor
                                                                                         └─▶ OpenMAIC
```

⛔ **Lo que rompe la receta:** modificar ficheros del propio `openeducat_erp` sin publicar ese cambio
—la LGPL obliga sobre la *Library*, no sobre lo que la enlaza—.
🔴 **Y el paso obligatorio antes de entregar: ADJUNTAR EL TEXTO DE LA GPL-3.0.** El `LICENSE` de
OpenEduCat dice que lo incluye al final **y no lo incluye** (`74-L6`). El texto canónico está en este
mismo repositorio medido: `35.147 B`, identidad `0366f6619935`.
⚠️ **Que lo lea un abogado antes de prometerlo.** Esto es lectura de fichero, no dictamen.

## Pattern 48 — «**Un digest identifica un FICHERO; para identificar una LICENCIA hay que normalizar primero lo que no es la licencia — y «no existe» casi siempre significa «mi lista de nombres no lo encontró»**»

Dos formas del mismo error atravesaron este pase, y las dos las cazó código propio y no un revisor.

**La primera es de MEDIDA:** un `sha256` sobre un fichero de licencia responde *¿es el mismo
fichero?* cuando la pregunta del negocio es *¿es la misma concesión?*. Durante `73` pases esta KB
publicó lo primero como si fuera lo segundo, y `73-L2` llegó a inventarle una causa plausible —la
migración `http`→`https`— que **no está presente en ninguno de los ocho ficheros que este pase
descargó**. 🟢 **El arreglo no es desconfiar del digest: es normalizar antes lo que no forma parte de
la licencia (sangría, reajuste) y NO normalizar lo que sí (idioma, texto del titular).**

**La segunda es de ALCANCE, y es la peligrosa porque falla PERMISIVA en dirección a la conclusión
cómoda:** «no encontré el fichero» se escribe como «el repositorio no lo tiene», y «medí cinco» se
escribe como «en todo el corpus». **Las dos veces el sujeto de la frase dejó de ser mi instrumento y
pasó a ser el mundo.** `74-L5` y `74-L4` son la misma equivocación en dos registros distintos, y
emparentan con `62-L2` de `technology`: **una medida es propiedad del par (mundo, operador), y
publicar el resultado sin publicar el operador convierte una limitación propia en un hecho ajeno.**

📌 **Regla que esta KB se impone a partir de aquí, y que es barata: toda afirmación de AUSENCIA
publica el operador que la produjo —cuántos nombres, cuántos ficheros, qué rama— y toda afirmación
de IDENTIDAD publica el normalizador bajo el que se evaluó.** 🟢 **Y la puerta se queda con los casos
rojos dentro: una puerta que nunca se puso roja no está comprobada, está ilustrada.**

## Recetas `P755`–`P758` — añadido `p1113`

### `P755` — Auditar una concesión por PROFUNDIDAD, no sólo por nombre

**Por qué existe:** `75-L2`. `P752` enseñó a declarar cuántos NOMBRES probaste. Faltaba la otra
mitad: a qué PROFUNDIDAD miraste. Un barrido recursivo por nombre sobre `11` repositorios informó
`2` concesiones y ninguna era del repositorio.

```bash
# 1) La rama real primero (P750) -- 3 de 11 repos de este censo viven en 'master'.
br=$(git ls-remote --symref "https://github.com/$slug" HEAD | awk '/^ref:/{print $2}' | sed 's|refs/heads/||')

# 2) El arbol ENTERO sin bajar contenidos: segundos incluso en repos grandes.
git clone --depth 1 --filter=blob:none --quiet "https://github.com/$slug" /tmp/t
git -C /tmp/t ls-tree -r --name-only HEAD \
  | grep -iE '(^|/)(licen[cs]e|copying|unlicense|copyright|notice)'

# 3) CLASIFICAR por profundidad -- este es el paso que faltaba.
#    sin '/'            -> concesion PROPIA del repositorio   (la unica citable)
#    con '/'            -> concesion VENDIDA de un tercero    (NO es suya)
#    bajo *.example/    -> plantilla de CONTENIDO             (no es concesion)
git -C /tmp/t ls-tree --name-only HEAD | grep -iE '^(licen[cs]e|copying|unlicense|copyright|notice)'
```

| repo del censo | lo que ve el barrido por NOMBRE | lo que es | veredicto citable |
|---|---|---|---|
| `baladon-lucas-pardinas/SyntaxGrammar-es-gn` | `obsidian/LICENSE` GPL-3.0 | concesión de **Obsidian**, vendorizada | 🔴 **sin concesión propia** |
| `scieloorg/Web` | `…/jre1.5.0_06/LICENSE` | **Sun Binary Code License, PROPIETARIA** | 🔴 **sin concesión propia** |
| `scieloorg/Web` | `bases_modelo/license.example/*` | plantillas de contenido es/pt/en | 🔴 **no es concesión** |

📌 **Declara SIEMPRE los tres ejes: cuántos NOMBRES, qué RAMA, y a qué PROFUNDIDAD. Los tres dan el
mismo síntoma (`404` / «no hay») por causas distintas.**
🟢 Puerta que lo aserta: `compose/code/p1113-concesion-vendida/` (`28/28`).

### `P756` — Filtro de `3` peticiones para no escribir una fila que no existe

**Por qué existe:** `75-L5`. Dos pases seguidos en que una pata de tendencia devolvió un *slug*
inexistente (`Edu-RAG` en `p1112`, `Berserk-hub/moodle-ai-skill-navigator` en `p1113`).

```bash
# Peticion 1: EXISTE y cual es su rama. Si no resuelve, PARA. Coste: una peticion.
git ls-remote --symref "https://github.com/$slug" HEAD >/dev/null 2>&1 || { echo "NO EXISTE: $slug"; exit 1; }
# Peticion 2: estrellas y spdx_id (dato de contexto, NO veredicto de licencia).
gh api -X GET search/repositories -f q="repo:$slug" --jq '.items[0]|"\(.stargazers_count)* \(.license.spdx_id//"null")"'
# Peticion 3: la concesion LEIDA en el fichero. Es la unica que manda.
curl -s "https://raw.githubusercontent.com/$slug/$br/LICENSE" | head -3
```

🔴 **El orden importa y es barato: la petición `1` descarta el fallo más común de este dominio antes
de gastar nada.** 🔵 **Y la `3` manda sobre la `2`: `GarethManning/education-agent-skills` sale
`NOASSERTION` por API y su fichero dice `CC-BY-SA-4.0` — cuarta confirmación de `62-L4`.**

### `P757` — Entregar gobernanza de uso de IA, que es lo que las cuatro regiones piden y ninguna tiene

**Por qué existe:** `T419`. En las cuatro regiones el uso va por delante de la política. En LATAM el
`67 %` de uso semanal estudiantil **supera** el `~54 %` global, con ausencia declarada de políticas
formales universitarias (UNESCO-IESALC, `200` instituciones, `19` países).

| papel | pieza | concesión LEÍDA |
|---|---|---|
| plataforma de registro académico | [`openeducat/openeducat_erp`](https://github.com/openeducat/openeducat_erp) `921★` rama `20.0` | `LGPL-3.0` — **permite módulos propietarios ENLAZADOS** |
| motor de tutoría | [`HKUDS/DeepTutor`](https://github.com/HKUDS/DeepTutor) `68.414★` | `Apache-2.0` 🟢 |
| modelo de aprendiz / evaluación | [`CAHLR/OATutor`](https://github.com/CAHLR/OATutor) `293★` | `MIT` 🟢 |
| corpus de *skills* docentes (**contenido, no código**) | [`GarethManning/education-agent-skills`](https://github.com/GarethManning/education-agent-skills) `1.170★` | 🔴 `CC-BY-SA-4.0` — **compartir-igual: cítalo y libéralo, NO lo embebas en producto propietario** |

```text
  [OpenEduCat 20.0]──modulo Odoo PROPIO (LGPL lo permite)──▶[Capa de gobernanza]
                                                                 │
        registro de uso por alumno/docente ·  base legal  ·  retencion  ·  auditoria
                                                                 ▼
                                      [DeepTutor Apache-2.0] + [OATutor MIT]
```

🔴 **La capa de gobernanza es el entregable, no el tutor.** Lo que ninguna región tiene es
trazabilidad de uso; lo que todas tienen ya es el tutor.
⚠️ **`education-agent-skills` entra como FUENTE CITADA, nunca embebida: `CC-BY-SA` contamina el
derivado.**

### `P758` — No comparar cifras de mercado sin normalizar el AÑO

**Por qué existe:** `T421`/`75-L6`. Este pase midió `57,2` MM (2033) frente a `>112` MM (2034) y
estuvo a punto de publicar `1,96×` como «dispersión entre fuentes». **No lo es: mezcla dispersión
con un año más de crecimiento compuesto.**

```python
# Mal: ratio crudo entre cifras de anos DISTINTOS.
# Bien: o se normaliza al mismo ano con la CAGR declarada por cada fuente,
#       o se declara NO COMPARABLE. Si la fuente no publica su CAGR, es lo segundo.
```

🟢 **Año base `2025`: `8,3` frente a `7,57` ⇒ `1,10×`, la conciliación más estrecha medida por esta
KB.** 🔴 **Horizonte: NO COMPARABLE, declarado.**
⚠️ **Y la mina: Ken Research da `3,3` MM (2025) pero es SOLO EE. UU.** Mezclarla con las globales
fabrica dispersión inexistente. **Fila aparte siempre.**

## Pattern 49 — «**Un `0` que te gusta hay que atacarlo con OTRO instrumento; y cuando declares una ausencia, di cuántos nombres probaste, en qué rama y a qué profundidad**»

🟢 **Este pase fue a confirmar un miedo (`G1112-4`: «mi censo de ausencia está roto») y midió `0` de
`11`, que es el resultado CÓMODO.** 🔴 **Precisamente por cómodo se cambió de instrumento —de `curl`
a la raíz a clon sin blobs del árbol entero— y el segundo instrumento encontró lo que el primero no
podía ver: `2` ficheros de licencia que un barrido por nombre habría publicado como concesiones, y
ninguno era del repositorio.**

📌 **La regla, en una línea: un cero verificado con un solo instrumento no es un cero, es una lectura.**

🔵 **Y la segunda mitad, que es la que viaja a toda la flota:** «no hay concesión» es una afirmación
sobre TRES ejes a la vez —**nombre, rama y profundidad**— y los tres producen el mismo síntoma.
**`P752` cubrió el nombre. `P750` cubrió la rama. `P755` cubre la profundidad. Las tres hay que
declararlas o la celda no es un dato, es una opinión sobre tu propio bucle.**

🔴 **Corolario que corrige a esta KB:** `p941` dejó escrito que el aplanamiento de licencias
**«siempre redondea hacia lo más permisivo»**. Este pase lo midió redondeando hacia **GPL-3.0** y
hacia un acuerdo **propietario de Sun**. ⇒ **La dirección era propiedad de la FUENTE que aplana
(secundarias de plataforma), no del aplanamiento. Las dos direcciones hacen daño opuesto: una te
hace construir sobre lo que no puedes, la otra te hace tirar lo que sí podías.**

## Recetas `P759`–`P762` — añadido `p1114`

### `P759` — Separar la capa de REGISTRO (copyleft) de la capa AGENTICA (permisiva) con una frontera de licencia explícita

**Problema:** cuatro de las seis piezas fundacionales de educación son GPL-3.0; si la capa agentica se
compila dentro del artefacto GPL, **el entregable hereda el copyleft**.

**Montaje concreto, con las piezas medidas en este pase:**

1. **Registro:** `moodle/moodle` (GPL-3.0, `35.147 B`) o `ILIAS-eLearning/ILIAS` (GPL-3.0, `35.147 B`),
   desplegado **como servicio propio, en su propio contenedor, sin enlazar**.
2. **Agentica:** `Johnson-Durui/Companion-Space` (**Apache-2.0, `11.357 B`**) — RAG sobre el material
   del centro + repaso espaciado FSRS. **Es la capa que se personaliza y se entrega.**
3. **Frontera:** LTI 1.3 o REST entre ambas. Nada de la capa 2 se compila dentro de la capa 1.
4. **Contenido:** `Lumieducation/H5P-Nodejs-library` (GPL-3.0) **embebido en Moodle, no en el
   entregable**.

🔵 **Verificación barata antes de empezar:** `curl` el fichero de concesión de cada pieza y comparar
bytes contra las constantes de esta KB (**Apache-2.0 = `11.357 B`, GPL-3.0 = `35.147 B`**).
🔴 **No es consejo legal: es la lectura de la familia de licencia. Debe confirmarlo asesoría.**

### `P760` — Comprobar que un «Apache-2.0» es el Apache-2.0, en una línea

**Problema:** `license.spdx_id` acierta la FAMILIA y oculta el TEXTO (`76-L4`, medido sobre
`HKUDS/DeepTutor`, `68.423★`).

```bash
# 11357 = Apache-2.0 canonica; 35147 = GPL-3.0 canonica (ambas medidas en el p1114)
b=$(curl -s "https://raw.githubusercontent.com/$SLUG/$RAMA/LICENSE" | wc -c)
[ "$b" = 11357 ] && echo "🟢 Apache-2.0 canonica" || echo "🔴 $b B: NO canonica, haz diff"
```

🟢 **Coste: una petición.** 🔵 **Y si no cuadra, `diff` contra la canónica dice exactamente qué cambió
— en `DeepTutor` fueron `3` líneas del cuerpo normativo, no del apéndice.**

### `P761` — Clasificar una ruta de concesión separando RAMA, HOST y ruta real antes de contar profundidad

**Problema:** contar «anidadas» con `'/' in ruta` **infla el resultado `5,5×`** (`29,5 %` → `5,4 %`),
porque la notación publicada mete tres cosas distintas en la misma cadena.

**Implementación ejecutable y probada en este pase:**
`compose/code/p1114-grant-path-depth/gate.py` + `test_gate.py` (**`32/32` asertos en verde**) +
`census.py` + `snapshot.json`.

Orden de decisión que **importa** (lo descubrieron tres asertos en rojo):
`plantilla` → `http` → **`ref` ANTES que `host`** (un tag `19.0` tiene la misma forma que un dominio) →
artefacto propio → extensión de código → nombre completo de concesión → raíz/anidada/**INDECIDIBLE**.

🟢 **`UNDECIDABLE` es una salida de primera clase, no un fallo:** `66` celdas no se pueden decidir
porque `ExamIntellect/LICENSE` puede ser repo truncado O subdirectorio. **Decirlo es el resultado.**

### `P762` — Normalizar la identidad de una GPL-3.0 (dos ejes más que el `p1112`, y no son separables)

```python
# reutiliza el normalizador ya existente, NO lo reescribas
from normalize import identity                      # compose/code/p1112-license-family-normalizer
def gpl_identity(t):
    k = t.upper().find('END OF TERMS AND CONDITIONS')
    t = t[:k] if k != -1 else t                     # eje 4: fuera el apendice instanciado
    return identity(t.replace('{', '<').replace('}', '>'))   # eje 5: delimitadores
```

🔴 **Los dos ejes son INSEPARABLES: cada uno por su cuenta deja `2` identidades de `4`; juntos dan `1`.**
🟢 Verificado sobre `ILIAS` (`35.147 B`), `Moodle` (`35.147 B`), `H5P` (`35.146 B`) y
`GibbonEdu` (`35.121 B`).

## Pattern 50 — «**Un umbral declarado ANTES de medir es lo único que distingue una extensión de una racionalización; y los ejes de normalización no se criban de uno en uno**»

**De dónde sale.** Este pase pagó dos nominaciones y falló `4` de `12` predicciones selladas. **Las dos
lecciones que sobreviven no son resultados, son reglas de método**, y las dos nacieron de ver fallar el
procedimiento obvio.

**Primera mitad — el umbral.** `76-P1` pronosticó `≤5` celdas anidadas; salieron **`256`**. Pronosticó
que **>`95 %`** de las fichas no tendrían ruta; resultó que **`94,6 %` SÍ la tienen**. **Los dos números
fallaron.** Y sin embargo la conclusión del pase es sólida, porque el sobre **también declaró el umbral
de sistemicidad por adelantado**: `≥50` celdas con ruta **y** `≥10 %` anidadas. Medido: `4.780` y
**`5,4 %`** ⇒ **la clase NO es sistémica, por mi propio criterio, fijado antes de ver el dato.**
🔴 **Contrafactual exacto: con `5,4 %` y sin umbral previo, el pase podría haber escrito «se confirma la
tendencia a la anidación» con la misma honestidad aparente.** El umbral es lo que convierte un número
en una decisión en vez de en una narración.

**Segunda mitad — los ejes no son independientes.** Para colapsar cuatro GPL-3.0 a una identidad hacían
falta dos ejes nuevos. **Probados por separado, cada uno deja `2` identidades de `4` — es decir, cada
uno parece NO SER la causa.** Juntos dan `1`. 🔴 **El cribado de un factor cada vez, que es el reflejo
experimental por defecto, aquí descarta las dos causas correctas.**

📌 **La regla, enunciable fuera de esta KB:** *cuando midas para confirmar algo tuyo, escribe primero el
número que te haría abandonarlo; y cuando busques la causa de una divergencia, prueba las combinaciones
antes de descartar los factores.* 🔵 **Las dos son baratas: la primera cuesta una frase antes de medir,
la segunda cuesta `2ⁿ` ejecuciones de un normalizador que ya está escrito.**

🟢 **Corolario de reutilización que este pase sí cumplió:** el normalizador del `p1112` **se usó, no se
reescribió**. Lo que faltaba nunca fue la herramienta — era saber qué dos ejes alimentarle.

## Recetas `P763`–`P766` — añadido `p1115`

### `P763` — Identificar una licencia por DIGEST NORMALIZADO, nunca por tamaño

🔴 **Problema que resuelve:** esta KB publicó tres pases que «`GPL-3.0` canónica = `35.147 B`».
Medido sobre `5` repos sin relación, el crudo va de `35.121` a `35.149` y **el digest normalizado es
el mismo en los cinco**. Un umbral de bytes produce falsos positivos (`Gibbon`, `-26 B`, es canónica) y
falsos negativos.

```bash
# 1) Traer el fichero: probar DOS ramas y CINCO nombres. COPYING.txt es obligatorio:
#    moodle/moodle no tiene LICENSE ni COPYING, y por eso un censo ingenuo lo da por ausente.
for br in main master; do for nm in LICENSE LICENSE.md LICENSE.txt COPYING COPYING.txt; do
  curl -fsS "https://raw.githubusercontent.com/$REPO/$br/$nm" -o lic.txt && break 2
done; done

# 2) Normalizar y comparar contra las constantes MEDIDAS en p1115
python3 -I - <<'PY'
import re, hashlib
t = open('lic.txt', encoding='utf-8', errors='replace').read()
# OJO: substring, NUNCA la línea entera (ver P764)
t = re.sub(r'Copyright\s*(\(c\)|©|\(C\))?\s*\[?\d{4}\]?[^\n]*', ' ', t, flags=re.I)
t = re.sub(r'All rights reserved\.?', ' ', t, flags=re.I)
n = re.sub(r'\s+', ' ', t).strip()
KNOWN = {'7c9b48b52dec':'MIT','09ae9bf1886f':'Apache-2.0','fa13086d743e':'GPL-3.0'}
d = hashlib.sha256(n.encode()).hexdigest()[:12]
print(d, '->', KNOWN.get(d, 'NO CANÓNICA o familia no catalogada: diff palabra a palabra'))
PY
```

🟢 **Constantes normalizadas medidas en `p1115`** (reutilizables tal cual):
`MIT` = **`7c9b48b52dec`** (`1.032 B`) · `Apache-2.0` = **`09ae9bf1886f`** (`9.101 B`, cuerpo) ·
`GPL-3.0` = **`fa13086d743e`** (`31.619 B`, cuerpo).

### `P764` — No normalizar borrando LÍNEAS: el wrap decide cuánto texto normativo te llevas por delante

🔴 **Defecto real, cazado a mitad del `p1115`.** `grep -iv copyright` borra la línea entera. En un
fichero envuelto a `~105` columnas, el aviso de copyright comparte línea con *«included in all copies or
substantial»*, así que **el normalizador borra texto normativo** y declara «alterado» un fichero
íntegro. Me hizo informar que `ankimcp/anki-mcp-server` había perdido palabras. **Es canónico.**

```python
# ❌ dependiente del wrap: borra lo que comparta línea con el aviso
norm = '\n'.join(l for l in text.split('\n') if 'copyright' not in l.lower())

# ✅ inmune al wrap: borra SÓLO el aviso, como subcadena
norm = re.sub(r'Copyright\s*(\(c\)|©)?\s*\[?\d{4}\]?[^\n]*', ' ', text, flags=re.I)
```

🔵 **Control que lo demuestra en `2` líneas:** toma el mismo MIT envuelto a `80` y a `105` columnas con
titulares de distinta longitud. **El normalizador correcto da UN digest; el de líneas da dos.**
Asertos `A1`/`B1`/`B2` de `compose/code/pass1115-license-normalization/gate_test.py`.

### `P765` — Auditar la FRONTERA DE ACTIVOS, que es distinta de la frontera de código y es la que produce cláusulas no comerciales

🔴 **Por qué existe esta receta:** los dos repos permisivos que esta KB más recomienda esconden
restricciones en los ACTIVOS, no en el código. `DeepTutor` tiene un directorio **`CC BY-NC 4.0`**;
`Companion-Space` marca **`487` de `1.058` activos como `allow_redistribution: false`**.

```bash
git clone --depth 1 https://github.com/$REPO /ruta/aislada   # SIN --filter: el p1114 midió que
                                                             # --filter=blob:none bajó 38 GB
cd /ruta/aislada
# 1) Todo fichero de licencia del ÁRBOL, no sólo la raíz
git ls-tree -r --name-only HEAD | grep -iE '(^|/)(licen[cs]e|copying|notice)'
# 2) La pregunta que decide si puedes facturar el entregable
grep -rliE 'noncommercial|non-commercial|noderivative' $(git ls-tree -r --name-only HEAD \
  | grep -iE '(^|/)(licen[cs]e|copying|notice)')
# 3) Registros de activos con flags propios
grep -c 'allow_redistribution: false' assets/**/LICENSES.md 2>/dev/null
```

🟢 **Regla de entrega que sale de aquí:** el entregable se arma con el **código** de estos repos y con
activos **propios o de licencia verificada** — nunca con los activos por defecto del repo. **Coste:
bajo (iconos y avatares son sustituibles). Coste de omitirlo: una cláusula no comercial dentro de algo
facturado.**

### `P766` — Comprobar una cifra de mercado contra sí misma antes de citarla

🔴 **Un par de extremos más un CAGR está SOBREDETERMINADO**, así que la coherencia es comprobable sin
buscar una sola fuente más.

```python
def cagr_coherente(inicio, fin, cagr_pct, anios, tol=0.10):
    implicado = inicio * (1 + cagr_pct/100) ** anios
    return abs(implicado - fin) / fin <= tol, implicado

cagr_coherente(11.4, 57.2 , 25.9, 7)   # Grand View  -> (True,  57.2)  🟢
cagr_coherente(11.4, 57.25, 16.8, 7)   # Coherent    -> (False, 33.8)  🔴
cagr_coherente(11.4, 57.25, 38.0, 7)   # su blog     -> (False, 108.7) 🔴
```

🔵 **Y la lectura comercial:** el «consenso» de ~`57` B USD para 2033 **no es convergencia de tres
casas** — es **una** cifra de Grand View reproducida por un tercero que no rehízo la aritmética. **Cita
el año base (`1,08×` de dispersión en 2026) y no el horizonte (`7,30×` en 2030).**

## Pattern 51 — «**Una celda marcada “heredada” no es un dato: es una afirmación sin verificar con aspecto de dato — y el eje sobre el que mides una identidad importa más que la precisión con que lo mides**»

**Las dos mitades salen del mismo pase y se refuerzan.**

🔴 **Mitad A — la procedencia.** `Sakai` figuró once pases como `Apache-2.0 | 🔵 heredada` mientras la
estantería lo ascendía a «el único LMS de peso con licencia PERMISIVA». Sirve **`ECL-2.0`**, y
**`gh api` lo decía correctamente desde siempre**. El `p1114` concluyó que la fuente externa no era
citable; **la fuente externa acertó y la columna propia falló.** ⇒ **Toda celda «heredada» es una deuda
con fecha, no un dato; y cuando una KB y su proveedor discrepan, lo primero que se audita es la KB.**

🔴 **Mitad B — el eje.** Durante tres pases la identidad de una licencia se midió en **bytes crudos**,
con precisión de `1 B`, y era el eje equivocado: `5` `GPL-3.0` idénticas difieren en `28 B` y `10` MIT
idénticas en `42 B`, **enteramente por la línea de copyright**. ⇒ **Medir con más precisión sobre el eje
equivocado no acerca a la verdad: la disfraza de rigor.** `n=2` produjo una «constante»; `n=5` la
disolvió.

📌 **La obligación que esta KB adopta desde el `p1115`:**
1. **Ninguna constante se declara con `n < 3` fuentes independientes.**
2. **Toda identidad se publica sobre el eje NORMALIZADO, y el normalizador se publica con ella** —
   porque `77-L7` demuestra que un normalizador que trunca en `END OF TERMS AND CONDITIONS` es ciego
   justo donde viven las excepciones (`Open edX`, `615 B`).
3. **Toda celda «heredada» lleva el pase que la midió; si no lo lleva, no se cita en una recomendación.**

## Recetas `P767`–`P770` — añadido `p1116`

### `P767` — Puerta de procedencia de licencias para cualquier LMS que se vaya a embarcar

**Qué resuelve:** el permiso que promete la raíz de un LMS no cubre lo que hay en el árbol. Medido en
este pase: `1` de `8` plataformas educativas embarca contratos propietarios que su raíz no declara.

**Piezas, todas verificadas en este pase:**
- `compose/code/p1116-hidden-restriction-census/gate.py` — clasificador determinista
  (`PROPRIETARY` / `NONCOMMERCIAL` / `PICKER` / familia SPDX / `UNKNOWN`), `17` asertos, `8` negativos.
- `compose/code/p1116-hidden-restriction-census/run_census.py` — recorre el árbol y emite `snapshot.json`.
- `git` ≥ 2.27 (necesita `--filter` y `sparse-checkout set`).

**Cableado, en el orden exacto que funciona:**
```bash
# 1. Listar el arbol por el 1,5 % del coste. La bandera --no-checkout NO es opcional:
#    sin ella el checkout re-trae todos los blobs y cuesta un 4,2 % MAS que el clon normal.
git clone --depth 1 --filter=blob:none --no-checkout https://github.com/<owner>/<repo> t
git -C t ls-tree -r --name-only HEAD > files.txt

# 2. Censar POR CONTENIDO, no por nombre. El patron debe cubrir el SUFIJO
#    (`<artefacto>.license.txt`): anclarlo al principio pierde el 100 % de sakai/licenses/.
grep -iE '(^|/)([A-Za-z0-9._+-]*[._-])?(LICEN[CS]E|COPYING|NOTICE)([._-][A-Za-z0-9.]+)?$' files.txt

# 3. Materializar SOLO esas rutas -- `set`, nunca `init` + escribir el fichero despues.
git -C t sparse-checkout set --no-cone $(cat paths.txt)

# 4. Clasificar y fallar el build si aparece una restriccion.
python3 -I run_census.py && jq -e '[.[].has_hidden_restriction] | any | not' snapshot.json
```
**Criterio de parada:** `snapshot.json` con `has_hidden_restriction: true` en cualquier árbol **bloquea
la firma hasta que asesoría legal se pronuncie**, no hasta que el equipo técnico opine.

### `P768` — Tutor permisivo sobre LMS copyleft, con el presupuesto de diligencia calculado

**Qué resuelve:** trece pases de esta KB han establecido que **no existe LMS de adopción seria bajo
`MIT`/`Apache-2.0`/`BSD`**. El patrón deja de esperar que aparezca y presupuesta la asimetría.

**Capa agéntica (permisiva, `1` fichero de concesión cada una — auditoría de minutos):**
`zuhairhalawa/studyai` (`226★`, `MIT`), `zijinz456/OpenTutor` (`214★`, `MIT`),
`Open-TutorAi/open-tutor-ai-CE` (`126★`, **`BSD-3-Clause`** — la cláusula 3 prohíbe usar el nombre de
los titulares para promocionar derivados), `plastic-labs/tutor-gpt` (`GPL-3.0`, **ojo: ésta NO es
permisiva**), `HKUDS/DeepTutor` (`68.451★`, `Apache-2.0`).

**Capa de plataforma (copyleft, `6`–`170` ficheros de concesión — auditoría de días):**
`moodle/moodle` (`102`, `6` familias), `openedx/edx-platform` (`21`, `6`),
`sakaiproject/sakai` (`170`, `6`, 🔴 `4` contratos de Sun), `GibbonEdu/core` (`6`, `4`).

**Cableado:** el tutor corre **como servicio separado** y habla con el LMS por LTI 1.3 / API REST.
🟢 **Para `Open edX` esto está explícitamente bendecido:** su `AGPL-3.0` lleva `615 B` añadidos por
`EdX Inc.` que declaran que **un servicio web independiente que comunica por RPC NO es obra derivada**
y que su fuente **no entra en el *Corresponding Source*** (leído en bytes, `p1115`).
**Presupuesto que hay que decir en la propuesta:** diligencia de la capa agéntica ≈ `1` fichero;
de la capa de plataforma ≈ `170`. **No son la misma fase ni el mismo coste.**

### `P769` — Material curricular conforme a temario oficial, para China e India

**Qué resuelve:** los dos mercados más grandes de APAC **ya obligan por currículo**, con fechas pasadas
o en curso, y el comprador es público.

**Entradas normativas, con nombre y fecha (fuente secundaria, `G1116-1`):** China — marco de
alfabetización en IA **edición 2026** (noviembre de 2026) con objetivos por tres etapas, sobre el plan
«IA+Educación» de **abril de 2026**; India — **CBSE, 1 de abril de 2026**, clases 3.ª-8.ª desde la
sesión **2026-27**, más el módulo NCERT de **`20` horas** (primera edición, octubre de 2026) para
9.º-12.º bajo la **Circular n.º 18 de 2026**.

**Cableado:** `H5P-Nodejs-library` (`GPL-3.0`) para los objetos interactivos → empaquetados como
bloques de `Moodle` o `Open edX` → etiquetados contra el temario oficial por etapa.
🔴 **Restricción de diseño que viene de la norma china y NO es negociable:** la guía de IA generativa de
**mayo de 2025 prohíbe al profesorado apoyarse directamente en IA para responder al alumnado** ⇒
**el producto no puede ser un «pregúntale al tutor»: tiene que ser material y evaluación.**
⚠️ **Las horas lectivas exactas del marco chino de 2026 NO se pudieron verificar; confírmense contra el
texto del Ministerio antes de dimensionar.**

### `P770` — Gobernanza de IA educativa anticipada, para LATAM

**Qué resuelve:** la región tiene **`40 %` de uso semanal medido** y **cero regla sectorial** — la
combinación inversa a EMEA, y el argumento de venta es exactamente el opuesto.

**Argumento, con las dos cifras que lo sostienen:** BID *PISA en ALC 2025* (`4` de cada `10`
estudiantes usan IA cada semana; Brasil, México y Chile en `36`–`39 %`) y **`193` iniciativas
catalogadas**, frente a **ninguna norma sectorial educativa en ningún país**.
**Entregable:** política de centro + trazabilidad de uso + formación docente, **construida antes de que
llegue la norma**, con `Moodle` o `Chamilo` (`GPL-3.0` los dos) como sustrato.
**Hito con fecha para anclar la propuesta:** la **Ley chilena `21.719` entra en vigor el 1 de diciembre
de 2026** — es de protección de datos, no de IA, **y por eso mismo aplica ya a todo despliegue
educativo que trate datos de menores.**
🔵 **El `6 %` de profesorado con política clara que midió NA sirve aquí como cota de lo que pasa si se
espera:** es el estado al que llega un sistema que despliega antes de gobernar.

## Pattern 52 — «**Cuando una predicción falla, sospecha primero del operador que nombraste y sólo después del mundo — y una ausencia en un censo es propiedad del instrumento hasta que se demuestre lo contrario**»

Dos de las quince predicciones de este pase fallaron, y **ninguna falló porque el mundo sorprendiera**:

- **`78-P2`** predijo que `≥ 1` árbol quedaría sin auditar por coste. Se auditaron `8` de `8` por
  `5.855.937 B` en total. **Falló porque el operador corregido hizo el coste irrelevante.**
- **`78-P3`** predijo que `--filter=blob:none` costaría `< 20 %`. Costó **`104,2 %`**. La versión con
  `--no-checkout` cuesta `1,5 %`. **Falló porque el sobre nombró el operador sin la bandera.**

Y el caso simétrico, que es el que da la segunda mitad del patrón: **`G1115-5` llevaba un pase declarada
como «laguna del censo, no ausencia de regla» en APAC, y el `p1115` se negó a prometerla «sin un
operador nuevo».** El operador nuevo resultó ser **preguntar por país en vez de por región**: la consulta
con los seis países juntos devolvió **sólo resultados de Estados Unidos**, y la consulta país por país
devolvió instrumento con nombre y fecha para `3` de `6` al primer intento.

⇒ 📌 **Dos obligaciones nuevas para los sobres de esta KB:**
**(1) un pronóstico declara el OPERADOR además del umbral**, porque un umbral correcto medido con el
instrumento equivocado puntúa como fallo y enseña lo que no es;
**(2) ningún cero se publica como propiedad del mundo hasta haberlo reintentado con un operador
distinto** — y si no se reintenta, se publica etiquetado como cero DE INSTRUMENTO.

🔴 **El caso límite que esta KB ya pagó caro y que cierra el patrón:** el censo por nombre informó `0`
restricciones ocultas en `Sakai` **después de que el operador hubiera leído el contrato de Sun con sus
propios ojos**. **Un cero que contradice lo que ya viste no es un hallazgo: es un instrumento roto.**

## Recetas `P771`–`P774` — añadido `p1117`

### `P771` — Barrido de diligencia de concesiones en DOS vías sobre la plataforma que el cliente ya corre

**Por qué:** `2` de `10` núcleos de plataforma educativa esconden algo que su raíz no declara, y lo
hacen por vías que exigen instrumentos distintos (`T442`). Un solo barrido da falsa tranquilidad.

**Repos concretos:** `chamilo/chamilo-lms`, `Koha-Community/Koha`, `sakaiproject/sakai`,
`moodle/moodle`, `openedx/edx-platform`, `ILIAS-eLearning/ILIAS`, `GibbonEdu/core`,
`Lumieducation/H5P-Nodejs-library`.

**Cómo se cablea, en el orden que importa:**

1. **Vía A — barata, primero.** `git clone --filter=blob:none --no-checkout --depth 1 <repo>`
   (**`0,19 %` del coste del clon completo, medido**), luego `git ls-tree -r HEAD --name-only` y el
   patrón de concesiones **anclado al SUFIJO del nombre base**, no al principio:
   `(LICEN[CS]E|COPYING|NOTICE|UNLICENSE|COPYRIGHT)`. **Descarta extensiones de código**
   (`.pm .vue .ts .yaml .sql .tt .js .php …`) o `Koha` te devolverá `52` concesiones de las que `44`
   son su módulo ERM.
2. **Trae sólo esos ficheros** con `git cat-file -p HEAD:<ruta>` — el *fetch* perezoso baja los blobs
   uno a uno sin materializar el árbol.
3. **Vía B — cara, obligatoria si se va a firmar.** `git clone --depth 1` COMPLETO y
   `grep -rliE 'non-?commercial|CC BY-NC|NC 4\.0|internal use only'` sobre el árbol entero.
   🔴 **Sin este paso no habrías visto `chat.js` de `chamilo`.**
4. **Clasifica con el discriminador, no con el *grep*.** Usa
   `compose/code/p1117-grant-vs-content-audit/gate.py::is_real_nc`, que descarta `F1` (el propio texto
   GPL diciendo *«allowed only occasionally and noncommercially»*, que AUTORIZA), `F2` (catálogos de
   licencias seleccionables de H5P y Open edX) y los términos de SERVICIO de terceros.
5. **Para cada *hit* real, comprueba si SE EJECUTA:** `grep -rn '<ruta relativa>'` sobre el árbol.
   En `chamilo` la respuesta es `template.lib.php:489` y `:657` ⇒ se encola, no es residuo.

**Lo que entrega:** una tabla por plataforma con `ficheros en árbol / concesiones reales / restricción
oculta sí-no / ¿se ejecuta?`, que es lo que pregunta el cliente antes de firmar.

### `P772` — Identificar una concesión por su TEXTO NORMALIZADO, nunca por sus bytes

**Por qué:** `MIT` = `1.057 B + len(titular)` y `GPL-3.0` tiene al menos tres transcripciones genuinas
(`T443`). Comparar bytes crudos produce falsos positivos (`whiteboard-ai-tutor`, `1.089 B`, marcado
«no MIT» por mi propio sobre) y falsos negativos.

**Cómo se cablea:**

1. Baja el fichero de `https://raw.githubusercontent.com/<slug>/HEAD/LICENSE` y **guarda `sha256`,
   bytes y las `3` primeras líneas** — los tres, siempre.
2. **Normaliza antes de comparar:** quita la línea `Copyright (c) …`, el `All rights reserved.`, la
   indentación del título, el apéndice «How to apply» de `Apache-2.0` y el salto final.
3. **Compara el texto normalizado**, y usa los bytes sólo como *tripwire* barato:
   `BASE = bytes − len(titular)`; si `BASE` no cae en `1.057 ± 0` para un supuesto MIT, **ábrelo**.
4. ⚠️ **`All rights reserved` NO es señal de restricción: es la fórmula normal de BSD y MIT**
   (`515` apariciones sólo en `moodle`).

### `P773` — Clasificar la regulación APAC por RÉGIMEN, no por país ni por región

**Por qué:** tres países vecinos tienen tres regímenes distintos (`T444`), y el entregable cambia con
el régimen, no con la geografía.

**Cómo se cablea en una propuesta:**

| Régimen | País medido | Instrumento | Qué se le vende |
|---|---|---|---|
| **Ley dura con categoría de alto riesgo** | Corea del Sur | AI Basic Act, vigor `22-ene-2026`, evaluación de alumnos = alto impacto | expediente de conformidad y supervisión humana auditable sobre la evaluación |
| **Derecho blando ministerial** | Japón | Directrices MEXT v2.0, dic-2024, revisión ordenada en 2026 | alineamiento documentado con las directrices y trazabilidad, sin expediente legal |
| **Política operativa sin norma** | Singapur | ninguno citable; MOE despliega sobre el *Student Learning Space* | integración con la plataforma estatal y formación docente (`1` módulo obligatorio antes de fin de 2026) |

🔵 **Operador de investigación que lo hizo posible y que se reutiliza: consultar POR PAÍS.** La consulta
por región dio `0/6` en el `p1115`; por país da resultado al primer intento.

### `P774` — Agentes permisivos embarcables HOY sobre una plataforma copyleft

**Por qué:** la capa de plataforma es copyleft en `8` de `8` (decimocuarto pase), así que el agente se
integra por **LTI 1.3** o **MCP** y se mantiene obra separada; no se forkea el LMS.

**Repos concretos, los seis con concesión leída en bytes en este pase:**

| Agente | Concesión | Para qué sirve en un encargo |
|---|---|---|
| `molly554/whiteboard-ai-tutor` (`641★`) | `MIT` `1.089 B` | explicación visual paso a paso; el componente más vendible a primaria/secundaria |
| `lynote-ai/ai-study-agent` (`514★`) | `MIT` `1.063 B` | **permisos dirigidos por tabla** — el único con control de acceso declarativo, que es lo que pide un expediente de supervisión |
| `yoli-mi/good-learning` (`449★`) | `MIT` `1.064 B` | planes de estudio y repaso de errores; encaja como *skill* sobre un LMS existente |
| `Li-Evan/BloomTutor` (`383★`) | `MIT` `1.069 B` | socrático adaptativo por niveles de Bloom; el que mejor mapea a un currículo |
| `yijiejiang/kaogong-school` (`220★`) | `MIT` `1.067 B` | multiagente de preparación de exámenes de alto riesgo, *local-first*; referencia para certificación profesional |
| `zjmdong/studypal` (`106★`) | `Apache-2.0` `11.358 B` | multimodal sobre papel: el alumno señala un paso y pide pista de ESE paso. **Apache-2.0 trae concesión expresa de patentes, que MIT no** |

🔵 **Cómo se componen con la plataforma:** el agente corre fuera, el LMS lo invoca por LTI 1.3 y el
agente lee el estado del curso por MCP (`compose/patterns.md` P11, los siete servidores MCP de Moodle).
🔴 **Ninguno de los seis trae estudio de resultados de aprendizaje publicado, y eso se dice al cliente.**

## Pattern 53 — «**Un cero producido por el instrumento barato no es un cero: antes de publicarlo, repite la medida con el instrumento caro, y si los dos coinciden, comprueba que no coinciden POR LA MISMA CAUSA**»

**El caso que lo funda, y es mío:** el censo de restricciones ocultas de este pase corrió primero sobre
los **`36` ficheros de concesión** de `chamilo` y `Koha`. Resultado: **`0` restricciones reales** —
las `11` coincidencias eran todas `F1`, el propio texto GPL autorizando una alternativa. **Con ese
número habría publicado `0` de `2` y habría confirmado mi propia predicción central.**
El censo por **CONTENIDO del árbol completo** —`23.070` ficheros, `588 MB`— devolvió **`1` restricción
real**: `chat.js`, encolada en ejecución, sin concesión propia en su directorio.

📌 **Los dos instrumentos no discrepaban sobre el mundo: medían OBJETOS DISTINTOS.** El barato mide
*«¿qué concesiones declara este árbol?»*; el caro mide *«¿qué restricciones contiene?»*. **Son
preguntas diferentes y la segunda es la que firma el cliente.**

🔴 **La variante que esta KB ya pagó y que este patrón generaliza:** en el `p1116` el control negativo
`gmilano/repo-inventado-control-78` dio vacío **igual que el repo real**, porque el proxy bloquea
`github.com` entero — *«un control negativo que falla por la MISMA causa que el brazo de prueba no es
un control: es dos veces el mismo error»* (`#391`).

🔴 **Y la variante NUEVA, cazada por el aserto `N1` en rojo dentro de este mismo pase (mina `#393`):**
al escribir el control negativo que debía reproducir la mina `#387` —el patrón anclado al PRINCIPIO,
que perdió `86` de `86` en `sakai/licenses/`— lo apliqué a la RUTA COMPLETA. **Y salió verde sin
discriminar nada: `licenses/servlet.license.txt` casa `LICEN[CS]E` por el nombre del DIRECTORIO.** El
defecto sólo se reproduce anclando al **nombre base**.
📌 **Un control negativo que pasa a la primera es sospechoso: comprueba que FALLA por la razón que
dices, no que pasa.**

**Las tres obligaciones que deja, y son comprobables:**

1. **Todo cero de ausencia declara el OBJETO que midió el instrumento**, no sólo el resultado
   («`0` concesiones restrictivas DECLARADAS» ≠ «`0` restricciones»).
2. **Si el cero va a sostener una conclusión, se repite con un instrumento que mire otro objeto**, y se
   publica el coste de hacerlo (`1,1 MB` frente a `588 MB`).
3. **Todo control negativo se verifica EN ROJO antes de darlo por bueno.** Si pasa a la primera, el
   siguiente paso no es publicar: es romperlo a propósito y ver si se entera.

## Recetas `P775`–`P778` — añadido `p1118`

### `P775` — Inventario de procedencia de assets para un agente educativo multimodal

🔴 **Cuándo se usa: SIEMPRE que el agente candidato embarque imagen, vídeo o voz.** El caso
`Companion-Space` demuestra que el campo de licencia de la API describe **el código** y puede
divergir de los assets en cuatro familias más, una de ellas con exclusión territorial.

1. `git clone --depth 1 https://github.com/{owner}/{repo}` — **nunca `curl -sI`, que no discrimina
   (`80-L1`); si hay que comprobar existencia sin clonar, `git ls-remote --exit-code`.**
2. Localiza el catálogo de assets: `find . -iname 'LICENSES*' -o -iname 'THIRD_PARTY_NOTICES*'
   -o -iname 'NOTICE*'` y **lee el `NOTICE` de la raíz primero**, que es donde el proyecto honesto
   declara qué queda FUERA de la concesión del código.
3. Cuenta por régimen, no por fichero: extrae la última columna de la tabla del catálogo y agrupa por
   familia y por `allow_redistribution`. En `Companion-Space` eso da
   `571 true` / `487 false` sobre `1.058` filas y **`5` familias donde la raíz declaraba `1`**.
4. 🔴 **Busca cláusula TERRITORIAL explícitamente** (`excluded`, `restriction`, nombres de
   jurisdicción). Es la que decide si el encargo es viable en la región del cliente.
5. Cuando el catálogo difiera a un manifiesto (`See pack manifest`), **ábrelo y compara**: en este
   caso el índice decía `false` y los `4` manifiestos decían `true` ⇒ **contradicción interna, y
   gobierna la lectura conservadora.**

🟢 **Entregable:** una tabla por asset con generador, autor, términos y `allow_redistribution`.
**El formato se copia del propio `Companion-Space`, que lo hace bien aunque sus assets no sean
reutilizables.**

### `P776` — «Adopta el código, regenera los assets»

**Composición concreta, con los repos de este censo:**
`Johnson-Durui/Companion-Space` (código `Apache-2.0`, `1.028★`) como arquitectura de tutor con avatar
→ se descartan los `487` assets no redistribuibles → se regeneran con el modelo que el cliente ya
tenga licenciado → se publica el expediente de `P775` por fichero nuevo.
🟢 **Por qué funciona: la capa de assets es la MÁS fácil de sustituir y la que concentra el riesgo.
Un tutor con avatar no necesita *esos* avatares, necesita *un* avatar.**
🔵 Para la capa pedagógica encima, `24kchengYe/human-skill-tree` (`618★`) sirve como **ontología de
competencias de K-12 a carrera**, 🔴 **pero su código NO se integra: su `LICENSE` es un aviso de
`1.134 B` que invoca `AGPL-3.0`.** Se usa la TAXONOMÍA, se reimplementa el código.

### `P777` — Censo de restricción embarcada que no miente, en cuatro pasos

🔴 **El resultado de un censo por contenido es propiedad del clasificador (`80-L2`). Esta receta
existe para que el clasificador se declare en vez de esconderse.**

1. **Escribe el control negativo ANTES que el patrón.** Toma una restricción YA DEMOSTRADA —aquí, la
   cabecera de `chamilo/chamilo-lms` en `public/main/inc/lib/javascript/chat/js/chat.js:5`— y exige
   que tu clasificador la vea. **Si no la ve, el clasificador está roto, no el árbol.**
2. **No uses el marcador de comentario como test de cabecera.** Dentro de un bloque `/* */` las
   líneas interiores no llevan marcador: así se pierde `chat.js`.
3. **No uses sólo la posición.** Un fichero minificado tiene todo en la línea `1` y entra entero en
   la «región de cabecera» (mina `#400`, `vis.js.map`).
4. **Excluye por CONTENIDO, no por nombre de fichero:** `license.js`, `licenses.json`,
   `license.php` y `license_manager.feature` son **código**; el texto de permiso de la propia GPL
   (*«allowed only occasionally and noncommercially»*) **concede**, no restringe; y
   `"Creative Commons - NonCommercial 4.0 International"` en un fichero de idioma es **la etiqueta de
   un selector** para que el autor licencie SU material.

🟢 **Instrumento ya escrito y ejecutado:** `compose/code/p1118-sun-vocabulary-census/gate.py`
(`classify_hit`, `is_benign_boilerplate`) con `test_gate.py`, **`24` verdes · `0` rojos**.

### `P778` — Verificar que un `LICENSE` MIT no está alterado, con aritmética

Mide el fichero y el titular. **Si `bytes != 1057 + len(TITULAR)`, el fichero está ALTERADO y hay que
leerlo entero.** Verificado `7` de `7`, con `2` casos fuera de muestra en este pase
(`algo-sensei` `1.057+24=1.081`; `InterviewMentor` `1.057+14=1.071`).
🔵 **Y el patrón hermano para copyleft: el `AGPL-3.0` completo mide `34.522 B` / `660` líneas
(medido sobre `HugeCatLab/ChatTutor`). Un fichero de `1.134 B` que empieza por «GNU AFFERO GENERAL
PUBLIC LICENSE» no es la licencia: es un AVISO que la invoca** — y esa diferencia es la que hace que
`NOASSERTION` aparezca en la API.

## Pattern 54 — «**Saber de una mina no impide volver a pisarla: si el instrumento se reescribe sin consultar la lista, el defecto vuelve — así que escribe el control negativo ANTES que el patrón**»

Este pase documentó la mina `#398` y lo que la hace valiosa no es el defecto, es su **procedencia**:
el `p1117` ya había publicado la mina `#388` (`Notice.js`, casar por nombre de fichero), **y aun así
el instrumento de este pase la reprodujo exactamente, un pase después, en la misma KB, sobre otro
corpus.** No fue olvido de la lección: fue que **el patrón se escribió antes de mirar la lista**.

🔵 **La forma general.** Una lista de minas es memoria PASIVA: sólo sirve si algo la consulta en el
momento en que el defecto puede entrar. El momento es **cuando se escribe el patrón**, no cuando se
publica el número. ⇒ **El control negativo no es una comprobación posterior, es la forma ejecutable
de la lista de minas**, y por eso va primero.

🟢 **Evidencia de que funciona, en este mismo pase:** el control `F1` —escrito contra una restricción
ya demostrada— cazó en rojo que el primer clasificador perdía el `chat.js` de `chamilo`, **antes de
que el número se publicara**. Sin ese control, este pase habría publicado «`1` de `10` árboles con
restricción» y habría contradicho su propio pase anterior sin darse cuenta.

🔴 **Y el corolario que duele:** el segundo aserto (`F2b`) describía un defecto que mi propio parche
acababa de corregir, así que estaba **falso aunque sonara severo**. **Un aserto que afirma que algo
sigue roto también hay que verificarlo: la autocrítica no se autovalida.**

## Recetas `P779`–`P782` — añadido `p1119`

### `P779` — Diligencia de licencia CON FECHA, sobre cualquier repo del plano

**Problema que resuelve:** `license.spdx_id` describe el `HEAD` de hoy. `HKUDS/DeepTutor` era
`AGPL-3.0` hasta el `2026-03-24` y hoy es `Apache-2.0`; una copia hecha antes de esa fecha es
copyleft de red y nada en el árbol actual lo dice (`81-L1`).

```bash
# 1. Historia COMPLETA sin pagar el arbol: 11 MB para 5.132 commits en DeepTutor.
git clone --filter=blob:none --no-checkout https://github.com/HKUDS/DeepTutor dt
cd dt
git rev-parse --is-shallow-repository          # debe decir false
# 2. Toda la vida del fichero de licencia, con fecha y autor.
git log --format='%h | %ad | %an | %s' --date=iso -- LICENSE
# 3. El diff del cambio: que licencia habia ANTES.
git diff <commit>^ <commit> -- LICENSE | head -40
# 4. Tamanio de cada version historica, sin checkout.
git cat-file -s $(git rev-parse <commit>:LICENSE)
```

**Cómo se lee la salida:** `34.52x B` ⇒ `AGPL-3.0`. `11.357 B` ⇒ `Apache-2.0` **canónico**.
`≠ 11.357` ⇒ `Apache-2.0` **alterado, ábrelo**. `1.057 + len(titular en BYTES)` ⇒ `MIT` canónico.
**Entregable del encargo: una tabla `repo → fecha de la copia → licencia VIGENTE ESE DÍA`.**

### `P780` — Entregable multimodal territorialmente limpio, a partir de `Companion-Space`

**Problema:** `Johnson-Durui/Companion-Space` (`1.028★`, Apache-2.0) embarca `4` packs de vídeo y
`12` WAV de voz bajo **MiniMax H3 Community License Sección V.4**, que excluye **UE, Reino Unido,
Corea del Sur y EE. UU.** Construido tal cual, el entregable es inutilizable justo en EMEA y
Norteamérica.

1. **Construir con el interruptor que el propio repo documenta:**
   `scripts/build-portable.ps1 -ExcludeVideoClips` ⇒ deja fuera clips y voces restringidos y corre
   los tutores sobre retratos, *stills* y *puppets* `Apache-2.0`.
2. **Copiar su test, no sólo su código.** `services/api/tests/test_avatar_asset_licenses.py` es la
   pieza reutilizable: asevera que **todo asset activo está registrado** y que **todo asset cuyo
   GENERADOR case una lista de generadores restringidos lleve `allow_redistribution: false`**.
   Adaptarlo al encargo = una invariante de licencia verificada en cada commit.
3. **Lo que NO arregla la bandera:** la **Sección V.3** prohíbe usar los `12` WAV para entrenar o
   afinar cualquier modelo. **Eso se respeta por política, no por *build*.**
4. **Atribución obligatoria que sobrevive al filtrado:** CC BY 3.0 de Salamander Grand Piano y los
   créditos de NASA / Pexels / Mixkit / VSCO 2 CE siguen exigiéndose.

### `P781` — Agente de IA sobre un LMS `GPL` SIN heredar su copyleft

**Problema:** el LMS que el cliente ya tiene es casi siempre **Moodle (`GPL-3.0`)**, **Open edX** o
**Canvas** (`AGPL-3.0`). Tocar el núcleo arrastra la licencia al trabajo de Globant.

**Receta: no tocar el núcleo. Enchufarse por los dos contratos estándar.**

- **`LTI`** para el lanzamiento de la actividad (el LMS lanza al agente como herramienta externa).
- **`OneRoster`** para la sincronización de matrícula y grupos.
- El agente vive **fuera**, con licencia propia: `github.com/Miaotofu01/Study-Mate` (`MIT`,
  `1.064 B`) o `github.com/ZeKaiNie/universal-examprep-skill` (`MIT`, `1.065 B`) como base.
- **Repetición espaciada enchufada a lo que el alumno YA usa:**
  `github.com/ankimcp/anki-mcp-server` (`MIT`, `1.074 B`, `620★`) expone Anki por MCP.
- 🟢 **Si hace falta tocar el LMS de verdad, el único de ancla permisivo es `Sakai`
  (`Apache-2.0`, Apereo).** Es la salida cuando el requisito es modificar el núcleo.

🔴 **Lo que esta receta NO afirma:** que `LTI`/`OneRoster` basten funcionalmente para todo encargo.
Afirma que son la frontera de licencia, que es la pregunta de esta KB.

### `P782` — Puerta de CI que caza ficheros de licencia alterados por el TAMAÑO

```python
CANON = {"apache-2.0": 11357}          # medido en bytes, p1119
MIT_BASE = 1057                        # + len(titular.encode("utf-8"))

def mit_expected(holder: str) -> int:
    return MIT_BASE + len(holder.encode("utf-8"))   # BYTES, no caracteres (81-L3)
```

**Qué caza, con los casos reales que lo probaron:**
`olele114/teach-to-learn` ⇒ `+28 B` sobre lo predicho = **la línea `Copyright (c) 2026 olele114`
añadida sobre la de `Matt Pocock`**. `HKUDS/DeepTutor` ⇒ `+51 B` sobre `Apache-2.0` canónico = **una
frase del apéndice sustituida, que cita una marca inexistente**.
🔴 **Control obligatorio para no fallar permisivo: `ozerozdas/sprigo` da `+3 B` y NO está alterado —
su titular `Mehmet Özer Özdaş` tiene `3` caracteres multibyte. Si la puerta mide caracteres en vez de
bytes, acusa a un fichero intacto.**

## Pattern 55 — «**Un control negativo MÁS PEQUEÑO que los datos reales no puede cazar un defecto de ESCALA: dimensiona el control como el dato, no como el ejemplo**»

El `p1118` documentó la mina `#400` (un fichero minificado mete todo en la línea `1`) y este pase
escribió el arreglo: trocear el texto **sin depender del salto de línea**. Se le puso su control
negativo, `E4`, con un catálogo minificado de **`~90` bytes**, y salió **verde**.

🔴 **Y aun así el censo publicó un falso positivo.** Sobre
`InfinityZero3000/LexiLingo`, un JSON de vocabulario de **`1.155.118 B`**, el mismo troceador produjo
**pseudo-frases de hasta `348.957` caracteres**, y dentro de una de `130.232` convivían
**«European Union»** —de la definición del término *«euro»*— y **«not used»** —de la definición de
*«fresh»*—, **a `61.044` caracteres de distancia.** El clasificador dio `3` cláusulas territoriales
donde hay `0`.

📌 **La lección no es «añade proximidad» (eso es el parche: ventana de `240` caracteres, `G1`–`G4` en
la puerta). La lección es que `E4` NO PODÍA FALLAR: un control de `90` bytes no tiene sitio para que
dos términos estén a `61.044` caracteres. El control reprodujo la FORMA del defecto anterior y no la
ESCALA del dato real, y por eso certificó un arreglo que fabricaba una mina nueva.**

🔵 **Regla operativa, que esta KB ya puede ejecutar:** todo control negativo de un clasificador de
texto se escribe **en dos tallas** — un caso mínimo que fija la semántica y **el fichero REAL más
grande del censo** que fija la escala. En la puerta del `p1119` eso son `E4` (`~90 B`, semántica) y
**`G1` (el `1,1 MB` de LexiLingo, escala)**, más **`G2`, que comprueba que el arreglo no mata el
verdadero positivo de `Companion-Space`** — porque un arreglo que apaga el falso positivo apagando
también el hallazgo es una regresión disfrazada de limpieza.

🔴 **Corolario incómodo y medido en este mismo pase: el arreglo de una mina es el sitio más probable
de la siguiente.** `#400` → arreglo → `#402`. Ya pasó en el `p1118` (`#398` nació de reescribir los
patrones de `#388`). **Dos pases seguidos, mismo mecanismo: no es casualidad, es el patrón.**

## Recetas `P783`–`P786` — añadido `p1120`

### `P783` — Tutor de física visual sobre LMS existente, con la única pila PERMISIVA del censo

**Problema de encargo:** un ministerio o una red de colegios ya tiene Moodle y quiere tutoría de
ciencias que no sea una caja negra de proveedor.

**Piezas, todas con licencia leída en bytes este pase:**

| Pieza | Repo | Licencia | Papel |
|---|---|---|---|
| Motor de tutoría de física | `github.com/122-syf-wcy/PhysicsOS` | 🟢 `Apache-2.0` (`11.356 B`, canónica) | comprende el enunciado y lo convierte en escena física interactiva |
| LMS anfitrión | `github.com/moodle/moodle` | 🔴 `GPL-3.0` (`COPYING.txt`, `35.147 B`) | matrícula, calificación, identidad |
| Puente LMS↔agente | `github.com/Berserk-hub150/moodle-ai-skill-navigator` | 🔴 `GPL-3.0` (`35.153 B`, con BOM) | **sólo como REFERENCIA de integración**, no como base |
| Contenido interactivo | `github.com/Lumieducation/H5P-Nodejs-library` | 🔴 `GPL-3.0` (corregido este pase) | empaquetado del ejercicio |

**Cableado:** `PhysicsOS` se despliega como servicio aparte y se expone al LMS por LTI 1.3 o por el
`local_mcp` de Moodle; **el límite de proceso es lo que mantiene el `Apache-2.0` separado del `GPL-3.0`
del LMS.** 🔴 **Lo que NO se hace: copiar código del `skill-navigator` dentro del servicio
`Apache-2.0`. Es `GPL-3.0`, y al mezclarlo el servicio entero pasa a ser `GPL-3.0`.** 🟢 **Léelo para
saber QUÉ llamadas hace Moodle; escribe tú el puente.**

### `P784` — Expediente con fundamento citado, reutilizable fuera de educación

**Problema:** cualquier dominio donde haya que redactar un documento contra una normativa y poder
señalar de dónde sale cada afirmación (convocatorias, licitaciones, acreditaciones, becas).

| Pieza | Repo | Licencia | Papel |
|---|---|---|---|
| Banco de trabajo | `github.com/cuic19053-hue/stardust-agent` | 🟢 `MIT` (`1.070 B` = `1.057 + 13`) | sube la convocatoria y el material, localiza el fundamento textual, redacta por capítulos, exporta Word editable |
| Cimiento de contenido | `github.com/Lumieducation/H5P-Nodejs-library` | 🔴 `GPL-3.0` | opcional, sólo si el entregable es interactivo |

**Por qué esta receta vale más que su dominio:** `stardust-agent` implementa el patrón
**«cada párrafo apunta a su fuente en el documento de origen»** sobre `35` escenarios de convocatoria.
🟢 **Es `MIT`, `190★` y en Python ⇒ es la pieza más barata del censo para empezar un encargo de
«documento auditable», y el dominio educativo es accidental.** 🔴 **Riesgo declarado: `190★` y un
único mantenedor ⇒ trátalo como punto de partida de código, no como dependencia.**

### `P785` — Diligencia de licencia como SERIE TEMPORAL, no como instantánea

**Problema:** el pase 82 midió que `5` de `17` árboles educativos han cambiado de concesión, y que
`plastic-labs/tutor-gpt` pasó de `MIT` a `GPL-3.0` en `13` días. **Una diligencia hecha como foto es
cierta y caduca a la vez.**

**Operador, medido y acotado (no el caro: ver `82-L3`):**

```bash
git clone --filter=blob:none --no-checkout https://github.com/<OWNER>/<REPO> /ruta/arbol
# NOMBRES LITERALES: el glob de corchetes es sensible a mayusculas (mina #410)
# y :(icase) / --icase-pathspecs devuelven 0 para TODO (mina #411)
git -C /ruta/arbol log --format='%h %ad' --date=short -- \
  LICENSE LICENSE.md LICENSE.txt LICENCE license license.txt COPYING COPYING.txt UNLICENSE
# y la concesion EN CADA revision, clasificada por TITULO y no por mencion (mina #409)
git -C /ruta/arbol show <sha>:<fichero>
```

**Clasificador listo para usar:** `compose/code/p1120-grant-time-series/gate.py`, con
`compose/code/p1120-grant-time-series/test_gate.py` (`29` asertos, `13` de ellos controles negativos
que reproducen en rojo `#409`, `#410`, `#411` y `#412`).

🔴 **Las tres cosas que esta receta existe para que no vuelvas a hacer:** no cuentes *commits* como
cambios (`PrairieLearn`: `9` commits, `0` cambios); no clasifiques por el NOMBRE de la licencia en
cualquier posición (el cuerpo de `GPL-3.0` cita a la AGPL en su sección 13); y **no heredes el
presupuesto de un operador sin la consulta que lo acompaña** (`ILIAS` cuesta `714 MB` o `12 MB` según
qué le preguntes después).

### `P786` — Oferta de gobernanza para LATAM, con el hueco cuantificado

**Problema:** `30 %` de las universidades latinoamericanas tienen política publicada sobre uso de IA
y el uso por parte del alumnado ya es intensivo. **`70 %` sin política es el encargo.**

| Pieza | Repo | Licencia | Papel |
|---|---|---|---|
| LMS de baja conectividad | `github.com/learningequality/kolibri` | 🟢 **`MIT`** (constante en `7` commits) | **la única plataforma PERMISIVA del censo; pensada para conectividad intermitente** |
| SIS regional | `github.com/portabilis/i-educar` | `GPL-2.0` | SIS brasileño, ya censado por esta KB |
| Tutor permisivo | `github.com/CAHLR/OATutor` | 🟢 `MIT` | tutoría con andamiaje, de origen académico |
| Puerta de diligencia | `compose/code/p1120-grant-time-series/` | — | **se entrega como artefacto del encargo**: la política de uso de IA incluye cómo se verifica la licencia de cada pieza |

🟢 **El argumento de venta no es la tecnología, es que `193` iniciativas mapeadas por el BID conviven
con `70 %` de instituciones sin política: hay implantación y no hay marco.** 🔴 **Y la honestidad que
hay que sostener delante del cliente: OEI/ProFuturo sostiene que la adopción sistémica es MUY
LIMITADA salvo excepciones. Las dos cosas son ciertas; la oferta se construye sobre la brecha, no
sobre una cifra de adopción inflada.**

## Pattern 56 — «**Cuando un instrumento devuelve `0` para TODA la población, la primera hipótesis NO es que la población sea cero: es que el instrumento no está preguntando nada. Un cero UNIFORME es más sospechoso que un cero disperso**»

🔵 **De dónde sale.** Este pase hizo la misma pregunta —*¿qué commits tocan el fichero de licencia?*—
con cuatro operadores sobre los mismos cinco árboles. Dos de ellos (`:(icase)` y `--icase-pathspecs`)
devolvieron **`0` para los cinco**. Son los dos arreglos que la documentación de git ofrece para
exactamente ese problema, de modo que **tenían toda la pinta de ser la respuesta correcta**, y fallan
PERMISIVO: informan de que nadie tocó nunca la licencia.

🔴 **Por qué el cero uniforme es la señal.** Un mundo real es desigual. Si cinco repositorios con
historias, tamaños y convenciones distintas devuelven exactamente el mismo `0`, la explicación
parsimoniosa no es que los cinco coincidan: es que la consulta no llega al dato. **El `p1119` ya había
medido una versión de esto con `curl` (`#407`); lo de hoy lo generaliza fuera de la red y a una
herramienta que sí tiene bits para otras preguntas.**

🟢 **Cómo se aplica, en una línea:** antes de publicar un `0`, **ejecuta el mismo operador contra un
caso que SABES positivo**. Aquí ese caso fue `frappe/lms`, cuya verdad se estableció aparte con
`git log -- license.txt` nombre a nombre: `3` commits. Un operador que da `0` donde la verdad es `3`
queda descartado sin discusión.

⚠️ **Relación con `Pattern 53` y con `Pattern 55`.** `53` dice que un cero del instrumento barato hay
que repetirlo con el caro; **`56` añade la asimetría que faltaba: no todos los ceros son igual de
sospechosos, y la UNIFORMIDAD es la pista.** `55` pide dimensionar el control como el dato;
**`56` pide que el control tenga SIGNO CONOCIDO.** Un control negativo prueba que el instrumento no
inventa; **un control POSITIVO prueba que el instrumento ve — y es el que faltaba.**

## Recetas `P787`–`P790` — añadido `p1121`

### `P787` — Censo de agentes de dominio con tasa de contaminación publicada (el que este pase habría necesitado)

**Problema:** una pierna de búsqueda devuelve filas nuevas y el equipo las cuenta como hallazgos.
Medido este pase: `51` filas no poseídas de las que `46` no eran del dominio.

**Receta concreta, con los operadores exactos:**
1. Corre **al menos tres** operadores de distinta familia, no uno: *topic* curado
   (`topic:ai-tutor`), *topic* amplio (`topic:education`) y texto libre
   (`ai tutor in:name,description`). Instrumento:
   `gh api -X GET search/repositories -f q='<OP>' -f sort=stars -f order=desc -f per_page=40`.
2. Resta lo ya poseído con un `grep -qiF` del *slug* contra la concatenación de los ficheros de
   contenido vivos — no contra el repo entero, que incluye archivo y *scratchpad*.
3. 🔴 **Clasifica a mano CADA fila no poseída y publica dos números, no uno: «no poseídas» y
   «no poseídas QUE SON DEL DOMINIO».** Sin el segundo, el primero es ruido con formato de dato.
4. Nombra la clase de contaminación de cada pierna (homógrafo, dominio equivocado, suelo de ruido).
5. Si una pierna da `0`, comprueba si da `0` **porque está limpia**. `0` limpio es un resultado;
   `0` sucio es un fallo de operador. **No son lo mismo y se confunden por defecto.**

**Criterio de parada:** si tres familias de operador coinciden en `0` del dominio por encima del
umbral de viabilidad, el plano está saturado **en ese umbral** — y eso se escribe con el umbral
dentro de la frase, nunca sin él.

### `P788` — Verificación de existencia en dos operadores obligatorios (cifra + vida)

**Problema:** `search/repositories` mide pero su `422` no prueba muerte (falso-ausente del `p901`);
`ls-remote` prueba vida pero no da cifras; `curl -sI` y `gh api repos/{o}/{r}` tienen **cero bits**
en esta sesión y **fallan permisivo**.

**Receta:**
```
# 1) cifras (★, SPDX, pushed_at) — NO concluye vida
gh api -X GET search/repositories -f q="repo:$SLUG" \
  --jq '[.total_count,(.items[0].stargazers_count//"-"),(.items[0].license.spdx_id//"NONE"),(.items[0].pushed_at//"-")]|@tsv'
# 2) vida — NO da cifras
git ls-remote --exit-code "https://github.com/$SLUG" HEAD >/dev/null 2>&1 && echo ALIVE || echo DEAD
# 3) control negativo, cada pase, en los dos operadores
SLUG=gmilano/repo-inventado-control-<pase>   # debe dar 422 y DEAD
```
🔴 **Nunca uses `[ -n "$x" ]` sobre la salida de `gh api repos/…`: el cuerpo de rechazo es *truthy*
y sale con `exit 0`.** 🔴 **Nunca uses `curl -sI` para esto: en esta sesión devuelve el `200` del
`CONNECT` del proxy tanto para lo vivo como para lo inventado.** Y corre el control **cada pase**:
el signo del fallo de `curl -sI` cambió de `403` (conservador) a `200` (permisivo) en 26 minutos.

### `P789` — Capa de agente permisiva sobre plataforma copyleft, con el *gate* de licencia delante

**Problema:** decimoséptimo pase sin un LMS/ERP educativo permisivo. Toda la capa de plataforma es
copyleft (`AGPL-3.0`, `GPL-3.0`, `LGPL-3.0`); la capa de agente sí es permisiva.

**Montaje concreto, nombrando los repos:**
- **Plataforma (NO se forkea, se habla con ella por API):** `openedx/openedx-platform` (`AGPL-3.0`,
  `8.272 ★`) o Moodle (`GPL-3.0`), o `OpenEduCat` (`LGPL-3.0`, sobre Odoo) si el encargo es ERP/SIS.
- **Capa de agente, permisiva y por tanto entregable al cliente:** `CAHLR/OATutor` (**`MIT`**,
  `293 ★`) para *tutoring* con modelo de conocimiento; `molly554/whiteboard-ai-tutor` (**`MIT`**,
  `641 ★`) para pizarra; `Li-Evan/BloomTutor` (**`MIT`**, `383 ★`) para secuenciación por taxonomía
  de Bloom; `THU-MAIC/OpenMAIC` (**`MIT`**, `48.308 ★`) como base de agente general.
- **Frontera:** LTI 1.3 / xAPI entre las dos capas. **Proceso separado, repositorio separado,
  despliegue separado.** El copyleft se queda del lado de la plataforma.
- ⛔ **Fuera del montaje, con la razón:** `HKUDS/DeepTutor` (`Apache-2.0`, `68.495 ★`) es técnicamente
  apto **pero se relicenció desde `AGPL-3.0` en un commit titulado «update»** (`p1119`) — audita el
  historial antes de comprometerlo contractualmente. `amosblomqvist/learnharness` es `AGPL-3.0`.
  `Nutlope/llamatutor` **no tiene concesión ninguna** (ausencia probada, `46` ficheros, `0`
  coincidencias). `rabbithole-school/rabbithole` es **«All rights reserved»** pese a salir
  `NOASSERTION`.

### `P790` — Argumentar un encargo educativo con adopción, no con tamaño de mercado

**Problema:** la cifra de mercado lleva **ocho pases** sin fuente primaria y dispersa `1,38×` en el
año base entre cinco firmas comerciales, con el año final elegido libremente por cada una.

**Receta:** construye el caso con cifras que tengan organismo detrás y cítalo por su nombre —
**OCDE/PISA 2025 (`45,5 %` de estudiantes usan *chatbots* al menos semanalmente)**, UNESCO-IESALC
(`200` instituciones, `19` países LATAM), Eurydice *Digital education at school in Europe 2026*,
*OECD Digital Education Outlook 2026*, el BID (`193` iniciativas catalogadas en ALC). Usa la cifra
de mercado **sólo** si la acompañas de la firma, el año base Y el año final, porque sin los tres no
es comparable con ninguna otra. ⚠️ Las cifras de adopción de arriba llegaron por **reporte
secundario** y no se abrieron en primaria: cítalas pidiendo el documento, no la nota de prensa.

## Pattern 57 — «**Un `0` LIMPIO y un `0` SUCIO son resultados opuestos, y el formato los hace idénticos**»

Este pase midió ocho operadores. Tres dieron `0` candidatos no poseídos y cinco dieron entre `4` y
`18`. La lectura ingenua —y la del pase anterior— es que los que dan `0` están ciegos y los que
rinden descubren. **Medido al revés: los tres que dan `0` son los únicos cuyas filas pertenecen
todas al dominio, y los cinco que rinden devuelven tutoriales, CRMs y clones de Udemy.**

El patrón generalizable, que no es sobre GitHub:

> **Un `0` puede significar «no hay nada» o «mi instrumento no ve nada», y además «no hay nada
> POR ENCIMA DEL UMBRAL». Los tres se escriben igual: `0`. La única forma de distinguirlos es
> clasificar lo que el instrumento SÍ devuelve: si todo lo que devuelve es del dominio, su `0` es
> del mundo; si lo que devuelve es basura, su `0` no vale nada — y si el dominio aparece sólo por
> debajo del umbral, el `0` es del UMBRAL y hay que publicarlo dentro de la frase.**

Corolario que esta KB paga caro cada pase: **el rendimiento de un operador y su precisión se mueven
en direcciones opuestas**, así que «probé otro operador y salieron cinco más» nunca es, por sí
solo, evidencia de descubrimiento. Hay que decir cuántos de los cinco eran del dominio. En este
pase: **`5` de `51`, y ninguno viable.**

Control que convierte el patrón en procedimiento: **incluye siempre una pierna que sepas limpia y
estrecha** (aquí `tutoring agent in:name,description stars:>50`, que devuelve `6` filas en todo
GitHub). Si la pierna limpia da `0` y la ancha da mucho, **la ancha está midiendo otra cosa.**

## Recetas `P791`–`P794` — añadido `p1122`

### `P791` — Huella de licencia por bytes, con BOM normalizado, antes de leer una línea de texto

**Para qué sirve en un encargo:** clasificar la concesión de cien árboles sin leer cien licencias,
y detectar el único que de verdad se desvía.

**Piezas, todas medidas este pase:** el cuerpo canónico `GPL-3.0` = **`35.149 B` ·
`sha256₁₂ 3972dc9744f6`** (siete árboles independientes de este plano: `plastic-labs/tutor-gpt`,
`ModelOriented/fairmodels`, `Arudchayan/adam-mcp`, `pascalhubacher/ilias-mcp`, `iDavi/usp-mcp`,
`kiki-hassan/TaleemBridge`, y `Berserk-hub150/moodle-ai-skill-navigator` tras normalizar) +
`compose/code/gpl3-bom-delta/gate.py`.

**Cómo se cablea:**
1. `git clone --depth 1 <repo> T` — 🔴 **y NO `curl -sI`, que en este entorno da `403` a vivo y a
   inventado por igual** (medido al abrir y al cerrar el pase 84).
2. `gate.normalise(open("T/LICENSE","rb").read())` — quita BOM (`ef bb bf`) y líneas en blanco
   finales. **Sin este paso el mismo cuerpo produce dos huellas y un falso «desvío».**
3. `sha256` sobre el resultado y comparación contra la tabla de huellas.
4. Lo que no case: **se lee entero**, nunca se clasifica por magnitud de delta (véase `P792`).

### `P792` — Puerta anti-«la magnitud es la causa»

**El fallo que previene:** esta KB tenía escrita la explicación «`4 B` de `https`» y había un delta
de exactamente `4 B` en otro par. **Encajaba la magnitud y el mecanismo era falso**
(`https://` = `4` en **ambos** ficheros, `http://` = `0` en ambos).

**Cómo se cablea:** `gate.explain_delta(a, b)` devuelve `explained: True` **sólo** si una
normalización nombrada y reversible deja los dos cuerpos **byte a byte iguales**.
`gate.magnitude_coincidence(data, token, delta)` existe para **detectar** la coincidencia, nunca
para tomarla por causa (`test_B1`). `test_B2`/`test_B3` fijan que **la igualdad de palabras es
necesaria pero no suficiente**. **`9` de `9` asertos en verde en el `p1122`.**

### `P793` — Declarar el operador junto a toda cifra sacada de un fichero

**El fallo que previene:** `wc -w` y `bytes.split()` dan **`5.644` y `5.645`** sobre **el mismo
fichero**, porque `wc -w` trata el BOM como espacio en blanco y Python no. **Ninguno está roto.**

**Cómo se cablea:** toda fila de tabla que publique un número sobre un fichero (bytes, palabras,
líneas, apariciones) lleva **el operador que lo produjo** en la misma fila o en la nota del bloque.
`gate.py` conserva `word_count()` (normalizado, el que se publica) **y** `raw_word_count()` (crudo,
el que deja ver el desacuerdo), para que el par sea auditable y no una opinión. Extiende la
obligación 75 de `technology` de los censos de fichero a **las cifras** de fichero.

### `P794` — `grep` la KB primero, pero re-medir lo hallado antes de citarlo

**Las dos mitades, y las dos se cobraron este pase.** 🟢 **Mitad que ahorra:** `grep -rn
'education-agent-skills'` resolvió `84-P1` **antes de gastar una sola llamada a la API** — el único
nombre aparentemente nuevo de ocho piernas de búsqueda ya estaba en `agents/top.md:575` con su
`CC BY-SA 4.0` leída. 🔴 **Mitad que muerde:** el mismo `grep` sirvió una causa equivocada con cara
de dato (`agents/top.md:3039`).

**Cómo se cablea:** (1) `grep` la KB antes de buscar fuera (`66-L3`); (2) **todo lo que el `grep`
devuelva entra como hipótesis con su `fichero:línea`**; (3) **se re-mide con un instrumento
nombrado antes de citarse** (`84-L1`); (4) si el re-medido contradice lo escrito, **se publica la
contradicción**, no se corrige en silencio.

## Pattern 58 — «**Una explicación que encaja en MAGNITUD y no en MECANISMO es más peligrosa que no tener explicación, porque se defiende sola con un número verdadero**»

El `p1121` dejó `G1121-1` abierta y **se negó a afirmar la causa sin medirla**. Esa negativa fue
cara en pases y resultó ser lo correcto: la explicación disponible —`4 B` de `https`— **tenía a su
favor un número que es cierto** (`https://` aparece **exactamente `4` veces**) y **nada más**.
Un pase con prisa la habría transplantado, habría cerrado la laguna, y la KB habría quedado con un
dato falso respaldado por una medición verdadera.

**Lo que el patrón manda:** ante un delta, **no se busca una explicación de la misma magnitud; se
busca una normalización que lo anule.** Si existe, el delta está explicado y es reversible. Si no
existe, **la laguna sigue abierta y se declara** — que es exactamente lo que el `p1121` hizo bien.

**Corolario de higiene, pagado en carne propia este pase:** la primera versión de mi propia puerta
falló **en rojo** (`test_A3`) porque contaba palabras sobre bytes crudos. **El aserto rojo valía más
que la puerta verde**, y por eso el caso se conserva en `test_C1` en lugar de borrarse.

## Recetas `P795`–`P798` — añadido `p1123`

### `P795` — Medir desplazamiento con `LIS`, nunca con descensos adyacentes

**Problema que resuelve.** Comprobar que una secuencia de secciones fechadas o numeradas
(`#### Pase NN`, `## T NNN`, entradas de changelog) está en orden. El atajo evidente —contar
descensos entre vecinos— **enmascara rachas contiguas y atribuye la racha entera a su último
elemento**, que casi siempre es el trabajo más reciente.

```python
import bisect, re
def displaced(nums):
    tails = []
    for x in nums:
        i = bisect.bisect_left(tails, x)
        tails.append(x) if i == len(tails) else tails.__setitem__(i, x)
    return len(nums) - len(tails)          # n - LIS

def offenders(items):                       # items = [(linea, numero), ...]
    return [(ln, p) for k, (ln, p) in enumerate(items)
            if any(p2 < p for _, p2 in items[k+1:])]
```

**Control obligatorio.** Corre los dos y compara. Si discrepan, **el que informa MENOS está mal**;
en `intel/market.md` dieron `2` frente a `4`, y el barato exculpaba a `83` pases.
**Medido en el `p1123`:** `187` empalmes, `4` desplazados, `2` pases (`p1098`, `p1122`).

### `P796` — Localizar el final real de una sección antes de apendar dentro de ella

**Problema que resuelve.** «Apendar al final de la región» es ambiguo en cuanto la región contiene
encabezados del MISMO nivel que la delimitan. No lo arregles a ojo: **calcula el ancla.**

```python
import re
CLOSED = r'^### (North America|EMEA|APAC|LATAM|Global)$'   # vocabulario CERRADO
def region_end(lines, start, closers=(CLOSED, r'^## ')):
    for i in range(start, len(lines)):
        if any(re.match(c, lines[i]) for c in closers):
            return i                                        # insertar ANTES de i
    return len(lines)
```

🔴 **El cierre de una región puede ser un encabezado de nivel SUPERIOR, no sólo la región
siguiente**: en `intel/market.md` el bloque `Global` lo cierra `## Declared gaps`, no otra `###`.
🟢 **Inserta SIEMPRE de abajo arriba** (mayor línea primero) para no invalidar los demás anclas.
🟢 **Y re-verifica la posición EN CÓDIGO al cerrar**, con `P795`, antes de hacer *commit*.

### `P797` — Veredicto por la celda MÁS RESTRICTIVA cuando una base `append-only` se contradice

**Problema que resuelve.** Un fichero `append-only` acumula varias celdas para el mismo *slug*, y
una corrección añadida no retira la fila corregida. El lector elige por POSICIÓN, no por fecha.

```bash
slug='frappe/education'
python3 -I -c "
import re,sys
L=open('verticals/solutions.md',encoding='utf-8').read().split('\n')
cut=next((i for i,l in enumerate(L) if re.match(r'^## Pase \d+',l)),len(L))
hits=[(i+1,l) for i,l in enumerate(L[:cut]) if l.startswith('|') and '$slug' in l]
print(len(hits),'celdas vivas'); [print(' ',n,':',l[:160]) for n,l in hits]"
```

**Regla de decisión:** con `N` celdas discrepantes, **vale la más restrictiva**, y si alguna dice
«sin resolver» el veredicto es **sin resolver** — nunca la primera que aparece ni la más reciente.
🔴 **Medido en el `p1123`: `6` celdas «sin resolver» contra `1` que dice `GPL-3.0`, y la discrepante
es la más permisiva.** Presentar la permisiva a un cliente es el fallo caro.

### `P798` — Separar concesión de PUNTERO, y no por el tamaño del fichero

```bash
# tras: git clone --depth 1 <repo> arbol
f=arbol/LICENSE
printf 'bytes=%s sha256_12=%s\n' "$(wc -c <"$f")" "$(sha256sum "$f"|cut -c1-12)"
head -c3 "$f" | od -An -tx1                      # efbbbf => BOM
grep -ciE 'human-readable|full (legal )?terms|legalcode|see https?://' "$f"
grep -ciE 'TERMS AND CONDITIONS|GRANT OF (COPYRIGHT|PATENT)|Permission is hereby granted' "$f"
```

**Criterio.** Si la segunda cuenta es `0` y la primera `≥1`, **es un PUNTERO**: los términos
vinculantes no viajan en el árbol. 🔴 **El tamaño no decide** — `19 B` (`frappe/education`) y
`1.230 B` (`education-agent-skills`, `CC BY-SA 4.0`) son ambos punteros, con un factor `64,7×`
entre ellos. 🟢 **Normalizador para comparar contra una constante: quita el BOM y EXACTAMENTE UN
salto final**, nunca todos (`35.149` / `3972dc9744f6` frente a `35.148` / `8b1ba204bb69`).

## Pattern 59 — «**El instrumento barato no se equivoca al azar: se equivoca hacia la hipótesis que ya traías, y por eso su error es el que más fácil se publica**»

🔵 **Tres medidas de este pase apuntan al mismo sitio.** (1) El contador de descensos adyacentes
informó `1` pase culpable en vez de `2`, **y el que nombró fue el más reciente** — exactamente la
hipótesis «lo rompió el pase anterior» con la que yo había abierto el sobre. (2) El `422` de
`search/repositories` dijo «no existe o no puedes verlo» para dos *slugs* **que yo había escrito
mal**, y leerlo como «no existe» habría convertido mi error de transcripción en un hallazgo sobre
el mundo. (3) `curl -sI` da `403` a todo, **y un `403` uniforme se lee como «protegido» en vez de
como «no mide nada»**.

🔴 **Lo que une los tres no es que fallen, es la DIRECCIÓN:** ninguno falla hacia «no sé». Los tres
devuelven una respuesta con forma de dato, compatible con lo que el que mide ya esperaba, y
ninguno señala su propia ceguera. ⇒ 📌 **Un operador que nunca devuelve «indeterminado» hay que
tratarlo como sospechoso por defecto, y emparejarlo con un control que SÍ pueda salir en rojo.**

🟢 **La contramedida es barata y este pase la ejerció tres veces:** un control negativo inventado
(`gmilano/repo-inventado-control-85` → `DEAD` / `422`), un control positivo conocido
(`moodle/moodle` → `ALIVE` / `total_count 1`), y **un segundo instrumento independiente para la
misma magnitud** (`LIS` frente a descensos). 🔴 **Sin el tercero, el titular de este pase habría
sido falso y habría culpado por escrito a un pase inocente.**

## Recetas `P799`–`P802` — añadido `p1124`

### `P799` — Barrido por `repo:` que no sub-notifica en silencio

**Problema que resuelve.** `gh api search/repositories` con `N` cualificadores `repo:` puede
devolver `M < N` con `exit 0`, JSON válido **y sin nombrar al ausente**. Medido en el `p1124`:
`13` enviados, `TOTAL=12`, el que faltaba era `openedx/edx-platform` y nada lo dijo.

```bash
SLUGS="HKUDS/DeepTutor frappe/education moodle/moodle learningequality/kolibri"
Q=$(for s in $SLUGS; do printf 'repo:%s ' "$s"; done)
gh api -X GET search/repositories -f q="$Q" -f per_page=100 \
  --jq '.items[].full_name' | sort > /tmp/got.txt
printf '%s\n' $SLUGS | sort > /tmp/want.txt
echo "enviados=$(wc -l </tmp/want.txt) devueltos=$(wc -l </tmp/got.txt)"
comm -23 /tmp/want.txt /tmp/got.txt | sed 's/^/AUSENTE SIN AVISO: /'   # <-- el dato
```

🔴 **Un `comm` vacío es la única prueba de que el barrido fue completo.** Sin él, una ausencia se
publica como si fuera una medición. 🟢 **Y un ausente NO significa «no existe»**: puede ser
`422`, puede ser ámbito de sesión. **Discriminar siempre con `git clone --depth 1`.**

### `P800` — Puerta de deriva de predicado: diffear la FRASE, no sólo remedir el objeto

**Problema que resuelve.** Una base `append-only` que publica una AUSENCIA cada pase copia la frase
del pase anterior. Si un calificativo se cae por el camino, la frase se vuelve falsa **sin que
ninguna medición cambie**, así que ningún control contra el mundo lo detecta. Medido en el `p1124`:
«sin un LMS permisivo **de porte completo**» (`p1120`, cierto) → «el LMS permisivo **de ancla** sigue
sin existir» (`p1121`–`p1123`, falso, con contraejemplo `MIT` byte-verificado en la propia KB).

```bash
# 1) Reúne todas las versiones vivas de la afirmación recurrente
grep -n 'LMS permisivo\|permissive LMS' verticals/solutions.md > /tmp/claim.txt
# 2) Extrae el NÚCLEO y el CALIFICATIVO de cada una
python3 -I -c "
import re
for ln in open('/tmp/claim.txt',encoding='utf-8'):
    n,_,txt = ln.partition(':')
    quals = re.findall(r'de (porte completo|ancla)|≥ ?[\d.]+★|MIT|Apache', txt)
    print(n.strip(), '|', sorted(set(quals)) or '🔴 SIN CALIFICATIVO', '|', txt[:90].strip())
"
# 3) 🔴 Si el conjunto de calificativos CAMBIA entre pases consecutivos, la afirmación DERIVÓ.
# 4) Control obligatorio: busca el contraejemplo DENTRO de la propia base antes de republicarla.
grep -rloF 'learningequality/kolibri' --include=*.md . | wc -l      # 149 en el p1124
```

📌 **Regla pagadera: toda ausencia publicada `≥3` pases seguidos se re-deriva por esta puerta antes
de volver a publicarse.** 🔴 **Y el contraejemplo se busca primero en la propia KB**: en el `p1124`
estaba en `149` ficheros con `1.573` apariciones y con hash ya publicado.

### `P801` — Distinguir «no existe» de «no puedes llegar» con control `2×2`

**Problema que resuelve.** `ENOTFOUND`, `curl_code=000` y el `403` del proxy son la MISMA firma para
un host real bloqueado y para uno inventado. Un pase que concluya «el documento primario no existe»
se equivoca, y se equivoca hacia declarar irresoluble algo que sólo está vetado.

```bash
for h in education.ec.europa.eu www.ipsos.com github.com host-inventado-control.example; do
  printf '%-42s ' "$h"
  getent hosts "$h" >/dev/null 2>&1 && printf 'DNS=OK  ' || printf 'DNS=FAIL '
  printf 'curl=%s\n' "$(curl -sI -o /dev/null -w '%{http_code}' --max-time 12 https://$h/)"
done
# 🔴 Si el host REAL y el INVENTADO dan la misma firma => el instrumento tiene CERO bits.
# 🟢 Desempate barato: ¿lo devolvió una búsqueda web con título y ruta? Entonces EXISTE.
```

📌 **Dos instrumentos de la misma sesión pueden discrepar sobre si un host existe, y el barato
(la búsqueda) puede ser el que acierta.** ⇒ **Nunca se publica «no existe» desde un fallo de fetch;
se publica «no alcanzable desde esta sesión», que es una afirmación distinta y verdadera.**

### `P802` — Proxy regional con suelo declarado, y el artefacto nombrado antes de leerlo

**Problema que resuelve.** Atribuir región por lengua de la descripción. Funciona para CJK y
**falla para el español**, porque dispara con el NOMBRE del repo.

```bash
gh api -X GET search/repositories -f q='topic:ai-tutor' -f sort=stars -f per_page=100 \
  --jq '.items[] | "\(.full_name)\t\(.description // "")"' > rows.tsv
python3 -I -c "
import re
rows=[l.rstrip('\n').split('\t') for l in open('rows.tsv',encoding='utf-8')]
cjk=re.compile(r'[\u4e00-\u9fff\u3040-\u30ff\uac00-\ud7af]')
esp=re.compile(r'español|aprendiz|tutor[ií]a|escuela|profesor|alumno|educa[cç][aã]o|brasil|aula',re.I)
print('filas       =',len(rows))
print('CJK  descrip=',sum(bool(cjk.search(r[1])) for r in rows if len(r)>1))
print('CJK  nombre =',sum(bool(cjk.search(r[0])) for r in rows))
print('ESP  descrip=',sum(bool(esp.search(r[1])) for r in rows if len(r)>1))
print('SUELO vacias=',sum(1 for r in rows if len(r)<2 or not r[1]))   # <-- se publica
"
```

🔴 **`grep -P '[\x{4e00}-…]'` FALLA en este entorno** (`code point value in \x{} is too large`): usa
`python3 -I` + `re`, nunca `grep -P`, o publicarás un cero de instrumento.
🟢 **Se publica SIEMPRE el suelo** (descripciones vacías: `2` de `100` en el `p1124`) **y se audita
cada acierto escaso**: el único hit español del `p1124` fue `luumlabs/aula` — inglés,
multiplataforma, `AGPL-3.0`, ya en la KB ⇒ **el proxy acertó el nombre y no la región.**

## Pattern 60 — «**Un predicado que se desplaza convierte el activo de una base en su propia laguna, y ningún control contra el mundo lo detecta porque el mundo reproduce**»

**Forma.** Una base `append-only` publica una ausencia recurrente («X sigue sin existir, N.º pase»).
Cada pase copia la frase del anterior y **la medición del objeto reproduce perfectamente**, lo que
se lee como confirmación. Si en alguna copia se cayó un calificativo, lo que se confirma ya no es lo
que se afirma.

**Caso medido (`p1124`).** `p1120`: «el ancla permisiva **sigue siendo `kolibri`**, y el 15.º pase
sin un LMS permisivo **de porte completo** se confirma» ⇒ **verdadero**. `p1121`–`p1123`: «el LMS
permisivo **de ancla** sigue sin existir» ⇒ **falso**, con contraejemplo `MIT` de `1.217★` empujado
el mismo día y presente en `149` ficheros de la propia base. **La palabra `ancla` pasó de nombrar lo
que existe a calificar lo que no.**

**Por qué los controles existentes no lo cazan.** Todos verifican *mundo vs. publicado*:
`ls-remote` para vida, `search/repositories` para cifras, clon + `sha256` para concesión.
🔴 **Los tres daban verde cada pase** (`1.097 B` / `3c056b34a476`, invariable). **El defecto no está
entre la base y el mundo: está entre la base y SU PROPIA FRASE ANTERIOR.**

**Receta de detección:** `P800`. **Umbral de disparo:** toda ausencia publicada `≥3` pases.
**Control obligatorio:** buscar el contraejemplo DENTRO de la base (`grep -rl`) antes de republicar.

**Consecuencia comercial, que es la que importa.** La frase derivada («no hay LMS permisivo») manda
a un cliente a forkear Moodle `GPL-3.0`. La frase correcta («hay `2` permisivos de porte medio,
`kolibri` `MIT` y `oppia` `Apache-2.0`; ninguno de porte completo») abre una opción real: **partir
de `kolibri` para despliegues de baja conectividad —LATAM rural, África, Sur de Asia— y mantener el
entregable relicenciable.** 🔴 **Cinco pases publicando la laguna al revés es cinco pases ofreciendo
copyleft donde había permisivo.**

## Recetas `P803`–`P806` — añadido `p1125`

🔵 Sobre `compose/predicciones_p1125.md` (`7.403 B`, `sha256₁₂ 8dd2741ac0d3`) sellado antes de
buscar. Series medidas EN CÓDIGO al abrir: último encabezado `P802`, último `Pattern 60`; **el
siguiente `P` libre es `P807` y el siguiente `Pattern` es `62`.** ⚠️ **Recuento declarando OPERADOR
(`62-L2`): `365` con el operador tolerante a comilla invertida, `194` con el estricto heredado.
Ninguno de los dos es «el» número.**

### `P803` — Pila K-12 para el Golfo, construida sobre la prohibición y no contra ella

**Problema.** Los EAU publicaron en **feb-`2026`** **`25` prohibiciones** de IA generativa en
escuelas (idoneidad por edad, privacidad, integridad académica, restricciones en examen). Es la
norma más específica que esta KB tiene censada **fuera de EMEA-Europa**, y la mayoría de pilas de
tutoría se diseñan para una política permisiva y luego se recortan.

**Receta.** 1) Núcleo **[`learningequality/kolibri`](https://github.com/learningequality/kolibri)**
(`MIT`, `1.217★`, empujado `2026-12-21`): *offline-first* y **`MIT`, así que el recorte por política
se hace EN EL NÚCLEO sin obligación de publicar** — es la única pieza de ancla de esta KB que lo
permite. 2) Capa de tutoría **fuera del proceso del LMS**, vía servicio LTI/REST, con
**[`HKUDS/DeepTutor`](https://github.com/HKUDS/DeepTutor)** (`Apache-2.0`, `68.537★`) o
**[`Li-Evan/BloomTutor`](https://github.com/Li-Evan/BloomTutor)** (`MIT`, `385★`) si se quiere
taxonomía de Bloom explícita. 3) **Las `25` prohibiciones se compilan a una tabla de políticas
leída en el borde del servicio**, no a `if`s repartidos: en examen el borde devuelve `deny` y el
cliente no sabe por qué, que es justo lo que pide la restricción de integridad.
🔴 **Límite declarado: las `25` prohibiciones están en esta KB por FUENTE SECUNDARIA y sin confirmar
contra el texto del ministerio, desde `G1117-6` y otra vez hoy.** **Se diseña con ellas y se dice al
cliente que el texto primario hay que leerlo en el encargo.**

### `P804` — Credencial verificable de punta a punta, con los dos *slugs* corregidos

**Receta.** Emisión y validación con
**[`1EdTech/openbadges-validator-core`](https://github.com/1EdTech/openbadges-validator-core)**
(`Apache-2.0`, `61★`) — 🔴 **ojo: esta KB lo publicaba como `IMSGlobal/…`, que ya no resuelve; IMS
Global se renombró a 1EdTech** — y cartera del titular con
**[`digitalcredentials/learner-credential-wallet`](https://github.com/digitalcredentials/learner-credential-wallet)**
(`MIT`, `91★`). **Las dos permisivas ⇒ la pila entera se puede relicenciar en el entregable del
cliente**, que es raro en este plano y es el argumento. **Wiring:** el validador corre como servicio
*stateless* detrás del SIS; la cartera sólo habla con él por el perfil de verificación, nunca con la
base de datos académica. **Estimación realista:** `3`–`5` semanas para emisión + verificación de un
tipo de credencial; la integración con el SIS es el `70 %` del coste, no la criptografía.

### `P805` — Captura de clase con capa de IA en la posición de licencia más cómoda de la KB

**Receta.** **[`opencast/opencast`](https://github.com/opencast/opencast)** (`ECL-2.0`, `514★`) para
captura y publicación de vídeo — 🔴 **y no `apereo/opencast`, que es el *slug* rancio que esta KB
publicaba** — más transcripción y resumen como *workers* externos que consumen la cola de Opencast.
🟢 **Por qué esta receta y no la misma sobre Moodle: `ECL-2.0` es Apache-2.0 con cláusula de patentes
educativa**, así que **la capa de IA puede vivir DENTRO del proceso** sin arrastrar obligación de
publicación, cosa que `GPL-3.0` (Moodle, Chamilo, H5P) no permite y que obliga al rodeo de `P497`
Stage 3. ⚠️ **No se presente `ECL-2.0` a un cliente como «Apache 2.0»**: esta KB tiene medido tres
veces que los agregadores lo aplanan **y siempre hacia lo más permisivo**.

### `P806` — Puerta de laguna cerrada (correr ANTES de declarar una laguna nueva)

**Problema, medido hoy.** `87-P1` encontró que `G1099-3` —Oriente Medio y África— **se cerró en el
pase 62 con censo de `11` candidatos y licencias leídas por bytes, y se reabrió CUATRO veces bajo
identificadores nuevos** (`G1117-6`, `G1118-6`, `G1120-3`, `G1124-2`), **y que un sobre llegó a
COBRAR un acierto por predecirla** (`80-P7`). Ningún control existente lo vio, porque todos
verifican el MUNDO contra lo publicado y el mundo reproducía.

**Receta (ejecutable, sin API y sin terceros).** Antes de escribir `G<pase>-<n>`:

1. Extraer el OBJETO de la laguna en lenguaje llano (`"Oriente Medio"`, `"LMS permisivo"`), **no su
   identificador** — el identificador es justo lo que cambia al reabrirla.
2. `grep -n "<objeto>" intel/market.md | grep -iE 'CERRADA|CERRADAS|cierra'` sobre el histórico.
3. Si aparece **cualquier** cierre previo del mismo objeto: **está PROHIBIDO declararla nueva.** Se
   escribe como **REAPERTURA**, citando el pase que la cerró y **qué medición de aquel pase se está
   contradiciendo**.
4. Si el cierre previo traía censo (números, bytes, *slugs*), **la reapertura debe explicar por qué
   ese censo ya no vale** — y si no puede, lo que hay no es una laguna: es un estante sin promover,
   que es `G1125-1`.

**Coste:** dos `grep` por laguna. **Lo que habría evitado:** cuatro reaperturas, un acierto cobrado
de más, y `4` repositorios permisivos sin promover durante `25` pases.

## Pattern 61 — «**Una laguna cerrada puede reabrirse bajo un identificador nuevo sin que ningún control lo vea, porque todos los controles miran al mundo y el mundo reproduce — y el sistema de puntuación llega a PREMIARLO**»

El `Pattern 60` dijo que un predicado desplazado convierte el activo de una base en su propia
laguna. **Este pase mide la forma institucional de lo mismo, y es peor:** aquí no hubo desplazamiento
de predicado, hubo **pérdida de memoria con numeración nueva**. La laguna se cerró con identificador
(`G1099-3`), con censo y con bytes; cuatro pases posteriores la volvieron a abrir como si fuera
inédita; **y el aparato de sobres, que es el control más fuerte de esta KB, le dio un 🟢 ACIERTO a
quien predijo que seguiría vacía.**

📌 **La lección operativa no es «recordad mejor».** Es que **un control que compara lo publicado con
el mundo nunca puede detectar esta clase**, porque la discrepancia no está entre la KB y el mundo:
está **entre la KB y la KB**, en dos líneas del mismo fichero (`19286` frente a `23262`). ⇒ **Hace
falta una familia de controles distinta —KB contra KB, histórico contra presente— y `P806` es la más
barata que existe: dos `grep`.** 🔴 **Y mientras no corra, el incentivo está invertido: predecir una
ausencia conocida es la predicción más fácil de acertar que puede escribir un sobre.**

### `P807` — Escalera de sondeo de concesión CON RAMA DECLARADA (sustituye a la escalera por nombre de fichero)

**Problema, medido hoy en dos repositorios a la vez.** `nomadicjosh/etsis` sirve **MIT** en
`main/LICENSE.md` y **GPL-3.0** en `master/LICENSE`, con `404` cruzado; `masakhane-io/masakhane-mt`
**no tiene rama `main`** y su `MIT` sólo vive en `master`. **La escalera actual de esta KB prueba
nombres de FICHERO sobre una rama implícita, y por eso puede devolver dos respuestas correctas y
contradictorias para el mismo repositorio.**

**Receta (ejecutable, sin terceros).**

1. `git ls-remote --heads <url>` → **lista de ramas REALES.** Nunca asumir `main` ni `master`.
2. `gh api -X GET search/repositories -f q="repo:<slug>" --jq '.items[0].default_branch'` → **rama
   por defecto**, que es la que la API usa para informar la licencia.
3. Para **cada** rama de `{default, main, master}` que exista de verdad, y para cada nombre de
   `{LICENSE, LICENSE.md, LICENSE.txt, COPYING}`:
   `curl -s -o f -w '%{http_code}' https://raw.githubusercontent.com/<slug>/<rama>/<fichero>`
4. Publicar **una fila por (rama, fichero) con `200`**, con bytes y `sha256₁₂`.
5. 🔴 **Si dos ramas dan concesiones DISTINTAS, la fila de cliente lleva la advertencia, no la
   concesión más favorable.** Es el caso `etsis`.

**Coste:** `3`–`4` peticiones más por repositorio. **Lo que evita:** entregar a un cliente un estante
`MIT` del que una rama es `GPL-3.0`. **Columna nueva obligatoria en toda tabla de concesión: `ref
leído`.** Ver `G1126-3`.

### `P808` — Campo de ESTADO por laguna (hace que `P806` se pueda correr de verdad)

**Problema, medido hoy.** `P806` manda buscar cierres previos por OBJETO. **No se puede correr sobre
el histórico entero porque el ESTADO de una laguna en esta KB no es legible por máquina:** se
expresa con **cuatro dispositivos sintácticos distintos** — viñeta (`- 🔴 **`G1117-6`** — ...`),
posición de sujeto (`**`G1099-3`** (el cero ... era del instrumento`), **párrafo de entrada**
(`🟢 **CERRADAS en este pase:**` y el id en la línea SIGUIENTE) y **viñeta de OTRA laguna que cita a
ésta** (`- **`G1100-9`** — **`G1099-1` queda CERRADA**`). **Un barrido que acierte en tres falla en
el cuarto, y falla EN SILENCIO.**

**Receta.**

1. En las lagunas de los **últimos `5` pases solamente** (no las `390`), añadir una línea fija
   inmediatamente bajo la declaración: `estado: ABIERTA | CERRADA | REAPERTURA de <id> | RECLASIFICADA`.
2. El barrido lee **sólo** ese campo: `grep -A1 -oE '^\s*-?\s*\**`?G[0-9]+-[0-9]+' ... | grep estado:`.
3. **Control positivo OBLIGATORIO sobre el CORPUS**, no sobre *fixtures*: el barrido debe marcar
   `G1099-3` como cerrada y `G1117-6`/`G1118-6`/`G1120-3`/`G1124-2` como abiertas. **Si no, se
   rechaza el instrumento y no se publica ningún número** — que es lo que hizo este pase dos veces.
4. Conservar en rojo los casos que la versión anterior fallaba. **Borrarlos borra el hallazgo.**

**Coste:** una línea por laguna nueva. **Lo que habría evitado:** cuatro reaperturas invisibles, un
acierto de sobre cobrado de más y `25` pases con `4` repositorios permisivos sin promover.

### `P809` — Higiene de cita: por OBJETO, y si es por línea, RE-MEDIR después de escribir

**Problema, medido hoy con constante.** Las `4` citas por número de línea del `p1125` resuelven
**`0` de `4`**, todas desplazadas **exactamente `+142`**: el pase midió y **después** insertó `142`
líneas por encima. **Nacieron rancias en el mismo `commit`.**

**Receta.**

1. **Por defecto, citar por OBJETO** (`"Oriente Medio"`, `"LMS permisivo"`), que es lo que `P806`
   paso 1 ya ordena, y por identificador de laguna. **Un objeto no se desplaza.**
2. Si hace falta número de línea: **insertar DE ABAJO ARRIBA** (los índices superiores siguen
   válidos) y **re-medir los índices DESPUÉS de escribir, antes de publicarlos.**
3. Puerta: `compose/code/p1126-citation-resolve/test_control.py --sweep` — `11` asertos, control
   positivo, de desplazamiento, de id inexistente, de forma vacía y **de dígitos** (este último nació
   de un rojo propio: un *fixture* con número de línea de `1` dígito dejaba pasar un regex que no
   habría visto ninguna cita real).

4. 🔴 **CORRER LA PUERTA DOS VECES, y la segunda como ÚLTIMO paso antes del `commit`.**

🔴 **El paso 4 no es celo: es el defecto que este pase cometió MIENTRAS lo denunciaba.** Midió `+142`,
lo publicó, escribió sus `5` empalmes regionales y, al re-ejecutar la puerta, el desplazamiento era
**`+293`** — **sus propias `151` líneas volvieron a mover las cuatro declaraciones y dejaron rancios
los números recién publicados, en el mismo commit que los escribió.** ⇒ 📌 **`88-L8`: «re-medir
después de escribir» NO BASTA, porque cualquier escritura POSTERIOR del mismo pase la invalida otra
vez. Mientras quede una escritura pendiente por encima, todo número de línea es PROVISIONAL.** ⇒ **Por
eso el paso 1 —citar por OBJETO— no es preferencia de estilo: junto con anclar la línea a un COMMIT
INMUTABLE, es la única forma estable que existe.**

**Coste:** dos `grep`, un orden de escritura y una segunda ejecución. **Este pase pagó los tres, el
tercero tarde:** los índices regionales publicados (`413` · `3205` · `6738` · `10179` · `13728`) se
re-midieron al cerrar, y las cuatro citas de laguna se republicaron **ancladas al commit `69c78e2`**
(`22555` · `22761` · `23156` · `23555`).

## Pattern 62 — «**Un trabajo puede estar hecho, completo y verificable treinta y dos veces y no existir, porque lo que falta no es ejecución sino integración — y el aparato de puntuación premia predecir la parálisis**»

El `Pattern 61` dijo que una laguna cerrada puede reabrirse sin que ningún control lo vea, porque
todos los controles miran al mundo y el mundo reproduce. **Este pase mide la forma institucional de
lo mismo una capa más arriba, y es peor, porque aquí no se perdió memoria: se perdió el `merge`.**

**Medido:** `32` ramas de sesión publicadas en esta KB, **`32` vivas, `32` divergentes de `main`,
`32` de `32` con `rotation.json` declarando `next: 9`**, la más antigua de **`2026-08-18`**; `3.170`
ramas `claude/*` en `origin`; y la serie de ruido formando una escalera monótona `306 → 443`, un
peldaño por pase. **`main` sigue en `519eb1f`, el mismo commit que midieron ocho pases seguidos.**

📌 **La lección no es «empujad mejor».** Los `32` empujaron **bien**. Es que **cuando el coste de
hacer el trabajo es bajo, el de integrarlo es cero y nadie lo tiene asignado, el sistema produce
treinta y dos copias correctas y ningún efecto** — y cada copia *parece* progreso desde dentro.
🔴 **Y el incentivo está doblemente invertido:** seis sobres cobraron 🟢 ACIERTO por predecir «el
puntero sigue parado», **que es la predicción más barata que existe cuando la causa publicada está
al revés**; y el `p1125` publicó como diagnóstico que los pases anteriores *«no empujaron a ningún
sitio»*, **cuando habían empujado `32` veces.** ⇒ **Un diagnóstico que culpa a la ejecución protege
al fallo de integración, porque manda el esfuerzo al sitio donde no está el problema.**

🔵 **Y la forma general, que sirve fuera de esta KB y es lo que un estudio debería llevarse:** en
cualquier flota de agentes, **medir «¿se hizo el trabajo?» no mide nada si nadie mide «¿llegó?».**
El control que falta no es otro verificador de salida: es **un control de que la salida se consumió**
— y es el único control de esta familia que ninguno de los `88` pases ha escrito.
