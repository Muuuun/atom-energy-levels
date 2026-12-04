# Atomic energy level diagrams

**Interactive site: https://muuuun.github.io/atom-energy-levels/**

Interactive Grotrian diagrams for the periodic table. The landing page is a clickable periodic table: 90 elements have a
page built from the NIST Atomic Spectra Database (strongest classified lines below 2 µm, with wavelengths and dipole matrix
elements derived from NIST transition rates). Twelve elements used in cold-atom, tweezer, clock and ion-trap labs
(Li, Be, Na, Mg, K, Ca, Rb, Sr, Cs, Ba, Yb, Dy; 22 isotopes) additionally carry measured lifetimes, transition rates,
hyperfine constants and isotope shifts with citations. On every page: hover a line or a level to isolate it, click to pin,
filter by transition type (E1, intercombination, M1, E2, M2, Rydberg).

Which lines a page draws: no page shows every transition of an atom. The alkali pages draw every electric-dipole-allowed pair of
their levels; the isotope pages of Be, Mg, Ca, Sr, Ba, Yb and Dy draw every classified NIST line between 200 nm and 2 µm below the
page's energy limit, plus the lines of the cited literature; every other page draws the 70 to 90 strongest classified NIST lines.
On all of them, a level that no electric-dipole decay can leave is joined to the ground level by its forbidden line (M1, E2, M2 or
J = 0 – 0) even where NIST lists none: drawn from the level energies, marked as such, with a rate only where NIST or the literature
gives one.

![Rubidium-87](docs/rubidium-87/rubidium-87-energy-level-diagram.png)

Isotopes used to make medical radionuclides (enriched targets named in the IAEA production manuals, listed in `medical.py`):
lutetium-177 from ytterbium-176 and lutetium-176, samarium-153 from samarium-152, rhenium-186 / -188 from rhenium-185 / -187 and
tungsten-186, ytterbium-169 from ytterbium-168, holmium-166 from dysprosium-164, iodine-125 / -123 from xenon-124, fluorine-18 from
oxygen-18, copper-64 from nickel-64, gallium-67 from zinc-68, technetium-99m from molybdenum-100, indium-111 from cadmium-112,
iodine-124 / -123 from tellurium-124 and thallium-201 from thallium-203. Each has its own page with the IAEA source of the route.

## Pipeline

    python3 fetch_all.py       # download / cache the NIST ASD tables of every neutral atom
    python3 compute.py all     # (or: curated | auto | <key> ...)  NIST ASD + data/literature/*.json (+ ARC, pairinteraction for alkalis) -> data/<key>/atom.json, *.csv
    python3 plot.py all        # -> docs/<slug>/diagram.svg|pdf, <slug>-energy-level-diagram.png, data.json
    python3 build_site.py      # -> docs/**/index.html, sitemap.xml
    python3 stats.py           # -> data/provenance.md  (which source supplied how many numbers)

`species.py` lists the curated species; every other element gets an automatic NIST-only entry. Adding a curated one is a dictionary entry: `kind="nist"` needs only the element symbol, an energy
cut and the isotope; `kind="alkali"` additionally uses ARC so that every E1-allowed pair gets a matrix element.

## Where the numbers come from

Priority for every number: measurement (`data/literature/<El>.json`, each value with citation and URL) > NIST ASD >
high-accuracy theory quoted in the literature > ARC model potential (alkalis only). Each value carries its tier in the
CSV files and on the site (`measured`, `NIST`, `theory`, `model calc.`); on the diagrams `*` marks theory and `≈` a model value.

| Quantity | Source |
|---|---|
| Level energies, wavelengths, frequencies | NIST ASD level energies; measured isotope-specific frequencies where available |
| Transition rates, matrix elements | measured > NIST ASD > all-order theory (UDel portal, Safronova et al.) > ARC |
| Lifetimes | measured > theory > ARC sum of rates (alkalis) |
| Hyperfine constants, isotope shifts | measurements (Allegrini et al. 2022 survey, Steck, original papers) |
| Rydberg term energies | pairinteraction (Rb); ARC quantum defects hung from the NIST ionisation limit (other alkalis) |

Current counts are in [`data/provenance.md`](data/provenance.md); per-species cross-checks in `data/<key>/validation.txt`.

Known caveats: NIST level energies refer to the natural isotope mixture, so wavelengths of minority isotopes are off by the
isotope shift (listed where measured); conflicts between sources are recorded in the `notes` / `conflicts` fields of the
literature files; some old lifetime measurements (Cs n ≥ 8) are probably less accurate than modern theory but are kept as primary.

## Contact

Questions, errors or missing lines: mu.q.phys@gmail.com (also linked as "Report a problem" at the top of every page).
