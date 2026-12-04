# `P1061` — the MIT body constant

**Pase 23, 2026-12-04 (`p1061`).** Opened while reading the grant layer of the
**harassment / gender-based-violence case-file plane**, where four of the five permissive
assets are MIT and the usability verdict turned on bytes.

## What it closes

`compose/code/p1054-mit-plus-clause` discriminates a narrowed MIT with two signals, one of
which is **size**: canonical MIT *"clusters at `1 062`–`1 093` B"* across the 15 grants
verified at `p187`. Its own README names the weakness:

> a licensor with a long institutional name adds bytes innocently, so size alone over-fires
> *(there is a test for exactly this)*

🟢 **The band is unnecessary.** The variable part of an MIT file is the copyright line.
Delete that line and what remains is a **constant**, so the band becomes an **equality**:

```
BODY_BYTES = 1037      # MIT text with the copyright line removed
BODY_LINES = 21
```

## Measured, 5 independent MIT grants

| repo | `LICENSE` | copyright line | body | lines |
|---|---|---|---|---|
| `safih16/agrinho_site` | `1 061` B | `Copyright (c) 2022 sahh` (23 B) | 🟢 `1 037` | 21 |
| `tvcuong1802/agentic-star-…-triage-agent` | `1 068` B | `…2026 tvcuong1802` (30 B) | 🟢 `1 037` | 21 |
| `adamrossnelson/CleryData` | `1 073` B | `…2018 Adam Ross Nelson` (35 B) | 🟢 `1 037` | 21 |
| `albertogalvez-dev/Convive` | `1 079` B | `…2026 Alberto Gálvez Aguado` (41 B, `á` at 2 B) | 🟢 `1 037` | 21 |
| `ziming8431/Anonymous-…-Platform` | `1 078` B | `…2024 SafeSpace Contributors` (41 B) | 🔴 `1 036` | 21 |

Five different totals, **one body size**. Payloads are in `fixtures/`.

## The two results that matter

🟢 **(a) The over-fire `P1054` could not fix disappears**, because the holder's bytes are
removed *by the subtraction* rather than tolerated by a wider band.

🔴 **(b) `P1054`'s band also UNDER-fires, and there is a measured counter-example.**
`safih16/agrinho_site` is **`1 061` B — one byte below the `1 062` floor — and is genuine
MIT.** The band would have dropped it; the equality classifies it `MIT-BODY:canonical`.
`test_band_under_fires_on_a_genuine_mit_grant` pins this.

## The single deviation, and the instrument trap it cost

`ziming8431` is `1 036` B — one byte short. The cause is exact: **the file has no final
newline.** Restoring it yields exactly `1 037` B. **Terms are unaltered.**

🔴 **`wc -l` counts newlines, not lines.** It reports `20` for this file and invites the
wrong story — *"a dropped blank line"* — which is what the first draft of
`agents/top.md` `1061-A4` actually said. `splitlines()` returns `21`, as for the other
four. **The test suite refuted the prose before it was published**
(`test_wc_l_would_tell_the_wrong_story`). Count lines, not newlines.

## Scope — read this before using a verdict

🔴 **This instrument is about BYTES ONLY. It never decides usability.** A file can be
byte-canonical MIT and still be unusable; `P1054`'s **restriction vocabulary decides**, and
this equality only replaces its size signal. Verdicts:

| verdict | meaning |
|---|---|
| `MIT-BODY:canonical` | body `1 037` B, `21` lines — the body is stock MIT |
| `MIT-BODY:no-final-newline` | `1 036` B, `21` lines, no trailing `\n` — benign, terms intact |
| `MIT-BODY:unexpected-size` | MIT-shaped but the body is not stock — **hand to a human** |
| `NOT-MIT-SHAPED` | no MIT grant sentence, or no copyright line at position 3 |

## Running it

```
python3 -m unittest discover -s compose/code/p1061-mit-body-constant -v     # 11 tests
python3 -I -m unittest discover -s compose/code/p1061-mit-body-constant     # also passes
```

🔵 **`P241` portability note.** `p1054`'s suite documents `python3 -I`, and `-I` strips the
script's own directory from `sys.path`, so its `from mit_plus import …` dies with
`ModuleNotFoundError` from any other working directory — the mechanical reason a working
gate stayed a one-off. **This suite inserts its own directory explicitly and passes under
`-I` and from the repository root**, which is the condition for entering `make hooks`.
