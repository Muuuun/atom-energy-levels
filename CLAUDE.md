# Atom energy-level diagram site — handoff notes

Site: https://muuuun.github.io/atom-energy-levels/ · Repo: https://github.com/Muuuun/atom-energy-levels (gh account `Muuuun`,
GitHub Pages from `docs/` on `main`). This folder is its own git repo, nested inside the untracked home-directory repo.
The owner reads Chinese; reply in Chinese and spell out abbreviations.

**Remaining work: see `PLAN.md` (written 2026-10-02) and follow it.**

## The owner's rules

- Numbers must be experimental or NIST wherever possible. Priority for every value:
  measurement (`data/literature/<El>.json`) > NIST ASD > high-accuracy theory from the literature > ARC model potential.
- Every literature value carries its citation and URL; every value carries a tier (`exp`, `nist`, `theory`, `semi`, `hfr`, `model`).
  On diagrams `*` marks theory and `≈` a model or semi-empirical value. Never present a calculated or derived number as measured.
- Semi-empirical rates (owner's decision 2026-10-07): Kurucz's Cowan-code line lists (`semi.py`; `python3 semi.py fetch` caches
  `gf<ZZ00>.pos` of 37 neutral atoms in `data/semi/`, git-ignored except `index.json` with URL and file date) fill a rate only where
  neither a measurement nor NIST gives one: for a drawn line (label and card then show ≈, source cites Kurucz 2011 and the file)
  and for the decay lines of the cycling analysis, so a leak becomes an estimate instead of a lower limit. Tier `semi`, ranked below
  `theory` and above `model`; it never replaces a NIST or literature rate, and lifetimes are not taken from Kurucz (25 % too short on
  average). Checked against NIST (14 elements): median offset < 0.1 dex, within a factor 2 for 80-100 % of NIST class A/B lines,
  60-80 % of C/D, 40-60 % of E; a weak line with strong cancellation can be off by a factor 10. Matching: energy within 0.5 cm^-1,
  same J, opposite parity; a level that fits two NIST levels is skipped. Not covered: Cu, Ag, Au, Cd, Hg, In, Cs, lanthanides, Hf-Pt,
  actinides (DREAM at Mons has neutral tables only for La I and Lu I, with mixed measured / calculated values: not used).
- Level energies (owner's decision, 2026-10-01): a direct measurement published within the last 20 years replaces the NIST
  energy (`Literature.energy` in `compute.py`, fields `measured_energy_cm` / `level_energy_measured`, `method: "experiment"`);
  older measurements leave NIST in place. A value from another isotope is used only where NIST is off by more than 2 cm^-1.
  The level keeps `E_nist`, and the page shows both. Apply the same age test before preferring any old measurement over NIST.
- Data read from publisher pages by an automated reader is kept, but must be verified against an independent printing
  (owner's decision, 2026-10-01); see `data/literature/verification_lifetimes_2026-10-01.md`.
- Each drawn transition is labelled with vacuum wavelength and reduced dipole matrix element |<J||er||J'>| (e·a0),
  convention A = ω³|d|²/(3πε₀ħc³(2J'+1)).

## Pipeline

    python3 fetch_all.py                  # cache NIST ASD tables for every neutral atom (data/nist)
    python3 semi.py fetch                 # cache Kurucz semi-empirical line lists (data/semi, 88 MB, git-ignored)
    python3 compute.py all|curated|auto|<key>...   # -> data/<key>/atom.json, levels.csv, transitions.csv, validation.txt
    python3 plot.py    all|curated|auto|<key>...   # -> docs/<slug>/diagram.svg|pdf, <slug>-energy-level-diagram.png, data.json
    python3 build_site.py                 # -> docs/index.html (periodic table), docs/<slug>/index.html, sitemap.xml
    python3 stats.py                      # -> data/provenance.md
    ./publish.sh "commit message" key1 key2 ...    # compute + plot + build + stats + commit + push

- `species.py`: 54 isotope pages (12 of them `_target` pages beside an element page), 29 curated (`kind="alkali"` uses ARC so every E1-allowed pair gets a matrix element;
  `kind="nist"` is NIST + literature). Every other element gets an automatic entry (`auto=True`, key = lowercase symbol,
  slug = element name): strongest classified NIST lines 1 nm – 2 µm, plus annotated literature lines.
- `_iso()` in `species.py` (added 2026-10-06: Er 166/167/168, Cr 52/53, Tm 169, Hg 199/201/202, Cd 111/113/114): isotope page
  of an automatically drawn element, same lines as the element page it replaces, hyperfine constants and measured
  frequencies of that isotope. `build_site.py` writes a forwarding page at `docs/<element>/` for every element that has
  only isotope pages (target: `PRIMARY`). Hg-199 has no hyperfine table: no measured constant could be opened (`Hg.json`).
- Isotope pages of one element are linked by the switch under the page title (`isotope_switch()` in `build_site.py`:
  mass number, boson / fermion from the neutron number, nuclear spin); the header no longer lists every isotope.
- `cycling.py` (added 2026-10-06): closed-transition analysis, called at the end of both builders in `compute.py`; writes
  `t["cyc"]` on every drawn E1 line. "closed" = no other level below the upper level with opposite parity and |ΔJ| ≤ 1 in the
  NIST level list (needs no rate); otherwise leak per scattered photon = 1 − branching ratio when the line's own ratio is in
  the literature file, else the sum over the other decay lines (drawn lines, undrawn NIST lines, literature lines beyond
  2 µm, Kurucz semi-empirical lines where nothing else gives a rate, for alkalis the full ARC set), flagged as a lower limit while a
  reachable level has no rate. Shown in the transition
  card (`cycleCard` in `viewer.js`), in the "Closed and nearly closed transitions" table (`cycling_section` in
  `build_site.py`, page only, not in the figure) and in the last columns of `transitions.csv`. These numbers are derived:
  their tag reads "from measured data" etc., never "measured". Fine structure only (no hyperfine / Zeeman dark states).
  While a line is pinned, `decayArrows()` in `viewer.js` draws the decay channels of its upper level as wavy arrows
  (spontaneous emission) labelled with their share, in the SVG group `#decay`: next to the straight arrow of a drawn line,
  bar to bar for a line that is not drawn; sizes follow the zoom so the shares stay readable in the full view. Pinned only,
  never on hover. Emphasis (2026-10-07, owner's request, the yttrium 414 nm card was unreadable): an arrow is classed by the share
  of the atoms it carries along the cascade (`w` in `cascade()`): 1 % and more full weight (`w-major`), 0.1-1 % lighter
  (`w-minor`), 0.01-0.1 % faint and without its share in the full view (`w-faint`), below 0.01 % drawn only once the view is
  zoomed in to the figure's own scale (`g <= 1`); the card tables keep every channel. `enlarge()` does the same for the label of the pinned line and the captions of its levels (a `transform`
  on `trl-i`, `lvn-k`, `lvd-k`, class `grown`): about 12 px on screen in the full view, back to the drawn size once zoomed in.
  Enlarging every label of the figure is not possible (they would overlap), and the fonts of the figure itself were not changed.
  Cascade (added 2026-10-06, owner's request): the decays are followed down to the ground level or to a level that no
  electric-dipole decay can leave ("long-lived"; a forbidden line of such a level is not followed). `cycling.py` writes
  `l["decay"]` on every drawn short-lived level (its decay lines as shares, normalised to at most 1) and `cyc["end"]` on every
  line (where the atom ends up, followed through levels that are not drawn too; `end_lost` = share the listed rates do not
  cover). `cascade(i)` in `viewer.js` turns this into the arrows (those of later steps in the group class `next`, at most 24,
  a share that has no room is hidden until the view is zoomed in) and into the card tables "Further decays" and "Where the
  atom ends up". The arrows of the pinned line's own upper level still come from `cyc` (leak = what the card states).
- `elements.py`: periodic-table layout. `atomlib.py`: NIST download/parsing, conversions, naming.
- `docs/assets/viewer.js`, `style.css`: hover-to-preview, click-to-pin, zoom/pan, filter by transition type.
  A pinned card changes on clicks only (diagram, rows and level names in the card, Back, ×, Esc); hovering changes only the
  emphasis in the diagram (`pinned` / `hover` / `rowHover`, classes `hl` strong and `sf` soft). Keep it that way.
  SVG ids: `tr-i` arrow, `trl-i` label, `hit-i` hover target, `lv-k` / `lvn-k` / `lvd-k` level.
  Picking a level (2026-10-07, owner's request: the bars are about 1 px thick in the full view): `target()` takes the nearest
  level within 8 screen px (16 for touch) of its bar or caption (`levelNear()`, `zones`), also over the lines that end there;
  a line label keeps its ground beyond 3 px, a short line the middle 30 % of its length. `frames()` draws a frame (`rect.lvbox`)
  around the level the pointer would pick (`.hov`) and around the pinned level (`.pin`). Hover follows `pointermove`.
  The list of lines in a level card is sorted by a click on a column head (`SORTS`, `lineTable()`: other level, wavelength,
  matrix element, Einstein A; second click reverses; lines without the value stay last); the order is kept from card to card.
- Use system `/usr/bin/python3` (ARC 3.9.0, pairinteraction 2.3.1 — only Rb tables cached, cannot download others).
- zsh does not word-split variables: pass keys explicitly or use the `auto` / `curated` keywords.
- `publish.sh` does `git add -A`, so half-written literature files of running subagents get committed too (harmless).

## Literature files

Schema and conventions: `data/literature/SCHEMA.md` (read it before briefing a research subagent).
Matching is by NIST level energy plus `J` / `lower_J` / `upper_J`; isotope-specific frequencies in `frequency_THz`
(with `isotope`) or `frequency_THz_<A>`; a source string containing "not verified" makes the pipeline skip that frequency.
Briefs for research subagents must say: do the research yourself (no delegation), no e-mail or personal identifier in
requests, mark derived / second-hand values, list conflicts.

## Status (2026-10-02, evening)

- All 118 cells of the periodic table open a page. 101 elements (hydrogen to einsteinium, fermium, nobelium) have a diagram
  page and a literature file; the 17 elements with no measured excited level (Md, Lr, Rf-Og) have a fact page (ground state,
  ionisation energy, calculated lines marked theory) built by `fact_pages()` in `build_site.py` from
  `data/literature/heaviest_elements.json`. Campaign log: `data/literature/QUEUE.md`.
- Pa-Es, Fm, No pages are built from `levels_not_in_nist`: NIST lists only their ground level. `meta.lit_levels` (most excited
  levels literature-only) switches the page wording to "from the literature". Fm and No are registered through `LIT_ONLY` in
  `species.py` (the owner reversed the earlier "do not add" decision on 2026-10-02).
- Lifetime limits carry `tau_bound` ("<" / ">"); calculated g factors carry `g_tier: "theory"` and are tagged on the page.
- Old measured rates (owner's decision 2026-10-02): where a measurement older than 20 years differs from the NIST rate of the
  same line, NIST is shown; `check_old_rates.py` lists candidates, `revert_old_rates.py` moves them to `A_s_older_measurement`.
- Round 6 (2026-10-02): an open-access hunt (repositories, theses, Wayback copies; no pirate sites) filled much of the 18 thin
  elements, each ingest re-read by a second agent. What is still closed is in `data/literature/待下载论文清单.md` (17 starred
  papers); only owner-supplied PDFs help now. PDFs live in `data/literature/pdf/` (git-ignored: never publish them).
- Useful routes found: Wayback copies of Optica abstract pages embed full tables; HAL serves PDFs to plain curl; OpenAlex and
  Semantic Scholar key-less quotas run out after a few hundred calls per day.
- Research subagents sometimes store 1/sum(A) from NIST as a "lifetime": move such values out of `lifetime` (see Hf.json).
  A second-hand lifetime with lifetime x sum(A_NIST) well above 1 is not shown (Xe 89860.015, Nd 21345.572).
- NIST attaches a few E1 lines to a level whose J forbids them (Nd 468.48 nm); `build_nist` moves such a line to the level
  within 1 cm^-1 that allows it, or drops it.
- The hyperfine isotope of an element page is chosen deterministically (abundance, number of levels, then heaviest).
- Web-search cap: a session can make at most 200 WebSearch calls, shared with every subagent; WebFetch / curl do not count.
  The owner can raise it with `CLAUDE_CODE_MAX_WEB_SEARCHES_PER_SESSION`. Do not change the owner's settings yourself.

## Decisions still owed by the owner

None. (Boron 249.75 nm isotope-shift sign: resolved 2026-10-02, Tables I and II of Maass et al. 2019 define nu(10B) - nu(11B)
and print it positive. Copper 4P3/2 lifetime: the direct 1968 measurement 318(16) ns is shown.)
Owner's decision 2026-10-02 (night): the elements whose papers stay closed are left as they are; do not run further
literature passes unless the owner supplies PDFs or asks. The sitemap still has to be submitted in Google Search Console by the
owner (Bing / IndexNow was notified on 2026-10-02; the key file is in `docs/`). Search Console ownership was verified on
2026-10-06 (URL-prefix property) through `docs/google94bc483eee0b4f32.html`: never remove that file.

## Status (2026-10-07)

- Kurucz semi-empirical rates added (see the owner's rules). Of the 7407 drawn E1 lines the cycling analysis classed 1709 as
  "open" and 3397 as a lower limit before; now 1348 and 1720. Pages of the 37 Kurucz elements: 2553 complete, 273 lower limits,
  16 open (reachable levels Kurucz did not compute). 176 drawn lines without any rate got a ≈ matrix element (Tc 58, Zn 37).

- Infrared decay channels (2026-10-07): `atomlib.nist_lines_ir()` caches the NIST lines from 2 µm to 1 mm
  (`<El>_I_lines_2000nm_to_1000000nm.tsv`, fetched by `fetch_all.py`); `compute.py` feeds the cycling analysis every NIST line from
  1 nm to 1 mm whatever range a page draws (curated pages used to start at 200 nm). Hydrogen and helium gained most.
- This site's own Cowan-code fits (owner's decision 2026-10-07): tier `hfr` ("HFR fit (this site)", ≈), ranked below `semi`
  (Kurucz) and above `model`; used only where nothing else gives a rate, lines with |cancellation factor| < 0.05 left out
  (`semi.cowan_rates()`, `data/cowan/<El>_lines.csv` + `index.json`, source string names the date and `cowan/<El>`). Done for
  19 elements: Hg, Cd, In, Ga, Tl, Cu, Ag, Au, Sn, Pb, Xe, Kr, Ge, Sb, Bi, Te, Se, Br, I (`cowan/README.md`: how the NIST Cowan package was built on this
  Mac, the pipeline `cowan/run_element.py` with a two-stage fit, the accuracy table: 50-100 % of the NIST-rated lines within x2
  after the cut, strong lines within 1.5; Se has no NIST-rated line to compare). Owner's instruction 2026-10-07: do not add the
  high Rydberg levels. A further element needs a configuration list in `run_element.py` and a look at
  `<El>/LEVELS1` and `fit_assignment.txt` before publishing. The compiled programs live outside the repo (scratchpad of
  2026-10-07); rebuilding takes 10 minutes with the README.

## Status (2026-11-16): lines that were missing

The owner found barium 877.551 nm (6s2 1S0 - 6s5d 1D2, E2) missing and asked for one uniform pass over every page.
What a page draws is NOT "every transition": an alkali page has every E1-allowed pair (ARC); every other page has NIST's classified
lines plus the lines of the literature file. Two gaps were closed, a third is left as designed:

- Ground level -> long-lived level (`build_nist` in `compute.py`, block before `used`): a level that no electric-dipole decay can
  leave (parity and J against every lower level of the NIST list; a lower level without J counts as a possible decay) gets its line
  from the ground level when that line is M1, E2, M2 or J = 0 - 0 (type `clock`) by J and parity and lies in the drawn range, the
  level being added to the page if it was not drawn. Wavelength from the level energies, no rate; the line carries
  `inferred: true` (card note in `viewer.js`, sentence in the page lead, `n_inf` in `build_site.py`) unless the literature file
  gives it a rate, a frequency or a `use`. |ΔJ| >= 3 (E3, M3: barium 1042.04 nm to 3D3) is not drawn. The column scheme of an
  automatic page is still decided from the levels of its NIST lines (`scheme_of`). 437 such lines on 66 elements (238 M1+E2, 154 E2, 25 M2, 11 M1, 9 J = 0 - 0), 258 levels added.
- Hand-set pages (Sr, Ba, Dy, Be, Mg, Ca; Yb already): `keep_unrated=True`, because their table is headed "All transitions below
  2 µm": NIST lines without a rate are drawn (Ba 81, Sr 37, Mg 3, Be 1, Ca 1), with a Kurucz semi-empirical rate (≈) where one exists.
- Left as designed: an automatic page draws the 70-90 strongest NIST lines only (its table is headed "Listed"); 3876 further NIST
  lines run between levels that are already drawn. Lifting the cap is the owner's call.
- Barium 877.55 nm: A = 4.0 s^-1 is 1 / (calculated lifetime of about 1/4 s, Migdalek & Baylis 1990, abstract), marked theory and
  derived in `Ba.json`; no measurement exists.
- Data search for that line (2026-11-17): no measurement of its rate, lifetime or frequency exists; the NIST compilation of Ba I
  transition probabilities (Klose, Fuhr, Wiese 2002) has forbidden lines only for Ba II; the 1990 tables and the supplement of
  arXiv:2607.11282 are closed. Independent check with this site's Cowan chain, E2 and M1 switched on (`cowan/Ba_forbidden/`, README
  there): A = 3.2-5.1 s^-1 (0.20-0.31 s) against the published 0.24-0.30 s; 3D2 31-56 s against 20-69 s in the literature; the M1
  line to 3D1 (1106.93 nm) comes out as zero. Barium is deliberately not in `data/cowan/`: nothing on the page is taken from this run.
- `multipole_me()` in `compute.py`: a pure E2 or M1 line with a rate gets its reduced matrix element from A (`t["q"]` in e a0^2,
  `t["mu"]` in mu_B; NIST line-strength formulas), shown in the line card. Check: barium 1085.13 nm gives 3.125, the amplitude Dzuba
  & Ginges print. 100 lines on 27 pages.
- `publish.sh` still writes an old model name in its commit trailer: commit by hand or correct it before use.

## Status (2026-11-18): search-engine housekeeping

- Dates: a page footer and the sitemap carry the day the page last changed (`changed_on()` in `build_site.py`: last commit of
  the file, or today while it has uncommitted changes), no longer the build date, so a rebuild does not touch unchanged pages.
- The preview image of a page is `docs/<slug>/<slug>-energy-level-diagram.png` (was `preview.png`; `image_name()`), listed in the
  sitemap as an image entry; the page states its real width and height.
- `transitions.csv`, `levels.csv` are copied into `docs/<slug>/` and linked there together with `data.json` (the links used to
  lead to GitHub's file viewer).
- "<atom> lines in brief" at the top of every page: up to 12 annotated lines (described ones and those from the ground level
  first; without annotations the 5 strongest lines from the ground level) as full sentences with wavelength, frequency, rate and
  lifetime and where each comes from. Generated from the same data as the tables: do not edit by hand.
- After a push that changes pages, tell Bing through IndexNow (key file in `docs/`, POST to api.indexnow.org with `keyLocation`).
- Seen 2026-11-18: DuckDuckGo (Bing's index) lists pages of the site; Google's state can only be read in the owner's Search
  Console (sitemap submission is not recorded anywhere here). Not done, owner's call: licence, citation file, own domain,
  visitor counter, an llms.txt (pointless below a sub-path).

## Status (2026-11-29): contact link and a full review

- Contact (owner's request): `CONTACT` in `build_site.py`; "Report a problem" in the header of every page and the address in every
  footer, as a mailto link whose subject and body name the page (`mail()`, `contact_line()`, `nav(page, url, home)`). README has it too.
- Privacy fix: the ionisation-limit `url` in `Cd.json`, `Hg.json`, `Sr.json`, `Zn.json` was a local file path (home folder name
  visible in 11 published data.json files); now the NIST levels form. Earlier commits still contain it (history not rewritten).
  A source URL must start with http: nothing checks this yet.
- Review of 2026-11-29 (three read-only reviewers; scripts in that day's scratchpad). Confirmed data errors, NOT yet fixed
  (waiting for the owner's go-ahead):
  1. Alkali NIST rates keyed by (E_lower, E_upper) rounded to 0.1 cm^-1 without J (`compute.py` ~229/302): Li-6/7 30 lines, Na 10,
     K 5 each show the rate of the other J component, tagged NIST (Li 2P3/2-3D5/2 610.53 nm shows 2.78 e a0, NIST gives 6.81).
     `validation.txt` flags them ("ARC differs") but `publish.sh` filters that warning out. This contradicts "Known limitations" below.
  2. Automatic pages: lines added after `auto_select` (literature lines, inferred ground -> long-lived lines) are never looked up in
     NIST: 73 lines on 20 elements show no rate or a Kurucz value where NIST has a rate; 39 lines marked "not a NIST line" are in NIST.
  3. FIXED 2026-12-04 (`Literature.applies()`, `long_lived()` in `build_nist`): a lifetime or rate the literature file tags with
     another isotope is not used for a level that no electric-dipole decay can leave, unless both isotopes have nuclear spin 0
     (hyperfine quenching depends on the isotope). Removed: Sr-84/86/88 3P0 118 s (87Sr); Hg-201/202 3P0 (199Hg); Yb-173/174 3P0
     21 s and 3P2 8.9 s (171Yb); Mg-24 3P0 (25Mg theory); Mg-25 3P2 (24Mg); Cd-111/113 3P2 ("bosonic"); Ra 3P0 (223Ra). Nothing
     else changed (all pages recomputed and compared).
  4. Hydrogen: NIST n-summed rows (no J) attached to fine-structure levels; 1s-3d3/2 shows A = 5.575e7 "NIST AAA" as E2 (true ~594).
  5. `compute.py:30` maps "compilation" to exp: N 13, O 11 calculated A_s and 9 lifetimes 1/sum(A) of N, O, F tagged measured.
  6. Old measured rates (> 20 years) still win over NIST in code (7 lines differ, e.g. Ar 542.29 nm); bounds misread (Yb 431 nm
     upper level "66 s with a lower bound of 20 s" read as > 66 s); bounds lost in CSV; g factors: NIST preferred over measurement.
  7. Selection rules unchecked: He 59.14 nm J 0-0 drawn as E1; Ag 234.98 nm 1/2-1/2 typed E2; 11-12 lines typed "clock" that are
     E2/M2; type spelled "M1+E2" / "E2+M1" / "E2 / M1" (two filter buttons for one class).
  Page text: notes printed raw and cut at 1500 characters mid-word (114 pages); citations cut at 89 characters, also in the Sources
  list (1523 of 2368 entries, duplicates look identical); descriptions promise hyperfine constants on spin-0 isotopes (24 pages) and
  lifetimes on 12 pages without any; duplicate level names (595 levels on 41 pages); README counts stale ("90 elements", "22 isotopes").
  Viewer: on phones the filter buttons sit under the card; the wheel always zooms (page cannot be scrolled over the 82 vh stage),
  pan unbounded; right / middle click pins; drag can stick (no e.button / e.buttons check, `dragging` left on pointercancel);
  a failed SVG fetch leaves a blank stage; keyboard focus lost when the card is rewritten; no print styles.
  Weight: landing loads 39 full 1800 px PNGs (26.9 MB); the PNG placeholder is ~80 % of a page's bytes; 359 of 414 MiB of git pack
  are PNG versions; PDF / SVG embed timestamps, so a re-plot rewrites them (restore with git checkout when only dc:date changed).
  Robustness: `publish.sh` pipes defeat `set -e` (a failing compute.py still commits and pushes); `compute.py` ~955 swallows errors
  on automatic pages; a fresh clone without data/semi silently loses all Kurucz rates.
  Checked correct: A <-> |d| for 6929 lines within 0.2 %; Rb, Sr, Ca, Cs, Yb benchmark lines; Ba 1085 nm E2 3.125; 6776 internal
  links; 840 "lines in brief" sentences; sitemap; rebuilding all 123 pages in memory reproduces the stored atom.json.

## Status (2026-12-04): ytterbium-176

- `yb176` in `species.py` (owner's request: 176Yb is the target isotope for lutetium-177 production). Same treatment as
  ytterbium-174: NIST level energies (no absolute frequency of 176Yb in the file), the measured 176-174 isotope shifts in the table.
  40 isotope pages now.
- Then (owner: "所有这种有不少同位素成熟产品的能谱你都画一遍"): `medical.py` lists enriched isotopes that are the target of a medical
  radionuclide in clinical use, by one rule written at the top of that file (IAEA TECDOC-1340, TRS-468, TRS-473, RRR-2 name the
  ENRICHED isotope as target of an established route; element with more than one natural isotope). 14 new pages: Yb-168, Cd-112
  (in their existing isotope families) and, made with `_target()` in `species.py`, Lu-176, Sm-152, Re-185, Re-187, W-186, Xe-124,
  O-18, Ni-64, Zn-68, Te-124, Tl-203, Mo-100. A `_target` page sits BESIDE the element page (flag `beside_element`; the element
  keeps its automatic page with the hyperfine data of its odd isotopes, no forwarding page); the isotope switch then shows the
  element page as "natural mixture". Every page in `MEDICAL` (also Yb-176, Dy-164) has a "Use in nuclear medicine" paragraph
  under the lead with the IAEA source; the landing page lists them (therapy / diagnosis), without image cards. Left out by the
  rule and why: see the docstring of `medical.py`. 54 isotope pages.

## Known limitations

- NIST lists some unresolved fine-structure doublets at one energy (B, O, Zn, Al, Be): levels are identified by their index in
  the NIST list and lines are matched with J, never by energy alone; the diagram draws one bar with a caption naming both J.

- Literature values were checked for format, level matching and unit convention, not value-by-value against the papers;
  subagent-reported doubts are in each file's `conflicts` / `notes`.
- NIST energies refer to the natural isotope mixture; minority-isotope wavelengths are off by the isotope shift unless a
  measured frequency exists.
- `docs/robots.txt` is not at the domain root, so crawlers ignore it; the sitemap must be submitted in Google Search
  Console by the owner.
