# India's Loss and Damage System

**Live page: https://ashwask.github.io/india-loss-damage/**

"Relief is set by rule. Recovery money is mostly not released." A public page on how India pays for climate loss and damage: what the system warns about, counts, pays for and leaves open. Every figure is verified against official documents as of 21 November 2026. The livestock, insurance, global fund and COP31 rows were added on 17 December 2026, and the whole page was rechecked in a second adversarial check that day.

## What is on the page

The page opens with three headline figures, then six tabs: System, Money, Losses, Livestock and insurance, Open, and Sources. The Sources tab lists every document, grouped by publisher; each section also links its own sources. Each tab is a stack of cards, and each card opens with a one-line takeaway. The tab name is in the address (for example `#money`), so a tab can be linked directly.

| Movement | Sections |
|---|---|
| I. The system | The system map first: 81 tiles marked as exists, partial or missing, with lenses for laws, institutions, money, data and warning, and global; then the journey of a loss (warn, count, pay, recover) with a live warnings strip |
| II. The record | One year's death counts from three official publications; cattle lost over three years as reported by states; slow and widely spread losses, with charts on livestock insured against the herd and Nagaland's parametric payout curve |
| III. The bill | Follow the money: a flow of the 2026-31 award from source to fund to holder, and a ledger by level (national, state, district, city, village) of who is in the chain, the disaster money each controls, and what is not published; Relief rates before and after the 2026 revision, with charts on relief per dead animal and on relief against loss in Wayanad; what each of 19 states asked the national fund for, beside what the Union released to it in the same period, 2020 to 2024 (releases follow fixed relief norms; asks do not); money set aside against money released; eleven place cases on a map, each with bars for loss, ask, approval and release, and livestock losses where a PDNA or memorandum records them |
| IV. The choice | Twenty-six documented absences; eight open questions, each resting on an official document; dated items to watch |

Detail is collapsed until opened: tile figures, place cases, gaps, the document list and the list of figures left out.

## How it works

- `data/facts.md` is the verified fact sheet. Every row in its first section rests on an official document or a named independent source that was opened and read. Its last section lists figures left out, and why.
- `python3 build.py` turns the fact sheet into `data.js` and the state outlines (`data/india_states.geojson`) into `india.js`. It fails if an em-dash or en-dash appears in the data.
- `index.html` reads both files and renders the page. There is no other build step and no script library.

To change a figure: edit `data/facts.md`, run `python3 build.py`, open `index.html` to check, then run `python3 check_sources.py --update` if a source address changed.

## Live elements

Two parts of the page update on each visit. Both are labelled as live and not verified, and both hide themselves if the feed cannot be reached.

- **Stage 1, right now** (section 2): official alerts from NDMA's SACHET feed, read through [mugilu](https://mugilu.live) (`/warnings.json`), newest first.
- **Now** line on each place card (section 9): modelled weather and any returned official warning at the marker's coordinates (`/c/{lat},{lon}.json`). A card with no warning shown does not mean no warning is in force.

Everything else is fixed to the verification date.

## Weekly source check

The page never updates a figure by itself. Instead, two scheduled jobs check whether the source documents have changed, and open or comment on an issue labelled `source-check` when one has changed or returns 404. A person then re-reads the document, corrects `data/facts.md` if needed, and refreshes the baseline (`data/sources.lock.json`) with `python3 check_sources.py --update`.

| Job | When | Reach |
|---|---|---|
| GitHub workflow `.github/workflows/source-check.yml` | Mondays 09:00 IST, or on manual trigger | 47 of 53 sources |
| `scripts/local_check.sh` on a computer in India | Mondays 09:30 with the macOS schedule in `scripts/` | 53 of 53 sources |

How `check_sources.py` compares:

- PDFs and other downloads are compared by SHA-256. Web pages are checked for reachability only.
- When a site refuses automated requests, the script asks the Internet Archive's public API for its latest capture and compares that capture's digest. This lags: it only moves when the Archive crawls the document again.
- Some sites (for example ndmindia.mha.gov.in) refuse connections from GitHub's servers altogether but answer from an Indian connection, which is why the local job exists.

To set up the local job on macOS: copy `scripts/local_check.sh` to `~/Library/Application Support/india-loss-damage/`, copy the plist to `~/Library/LaunchAgents/`, and load it with `launchctl bootstrap gui/$(id -u) <path to the plist>`. It needs `git`, `python3` and a logged-in `gh`. It logs to `~/Library/Logs/india-loss-damage-source-check.log`.

## Rules for content

- Sourced, verified data only. If a figure cannot be confirmed in a primary document it is left out, or shown as "not found".
- Figures reported by a news outlet or a named speaker appear only in the place cases and are labelled as reported.
- The "Figures left out, and why" list on the page records widely circulated numbers that failed verification.
- The page records open questions from official documents. It does not make recommendations.
- No em-dashes or en-dashes anywhere.

## Known limits

- The livestock relief rates and cattle camp norms come from the scanned Home Ministry letter of 26 October 2026, read by OCR and checked by eye against the page images. The previous rates come from the letter of 10 October 2022.
- The Himachal Pradesh PDNA is cited through an Internet Archive capture because the state site refuses connections.

- Several Home Ministry documents are scans read by OCR. The death and housing relief figures were checked by eye; other amounts from those letters were not.
- The Home Ministry damage table for 2025-26 does not sum to its printed totals. The page shows this as printed, with the caveat.
- COP31 is cited through its decision on the loss and damage fund (advance unedited version). The fund's site refuses automated requests; its press release of 17 December 2026 was read through an Internet Archive capture.
- The places map uses approximate markers; state-wide events are marked at one city. State outlines are simplified and for orientation only.
- Weather on the place cards is modelled, not measured, and describes the marker point only.
- NCRB deaths use the 2022 edition. The 2023 edition (6,444 deaths from forces of nature, per the press) is not on the page: the NCRB site returned 503 on 17 December 2026 and no archived copy exists. It is listed under figures left out until the official report is read.
- Some sources refuse automated checks (frld.org, unfccc.int and, at times, PIB and DAHD). They are read through Internet Archive captures.

## Adversarial checks

The page has been attacked twice on purpose, to find what a hostile reader would find first.

| Date | What was checked | Result |
|---|---|---|
| 17 December 2026, first | Links, credit, counts, dates, labels | Fixed in PR #18 |
| 17 December 2026, second | Every fact sheet row against its source (93 rows); every chart and money figure on the page (about 170); a framing read as a Union official, a state official and a fact checker; build, tabs, links and colour contrast | 53 issues fixed in PRs #19 and #20 |

Main corrections from the second check:

- Cyclone Fani: the national fund approved Rs 3,338.22 crore in August 2019 (PIB). The card now shows 64% of the ask approved.
- State asks: the World Bank annex prints totals that do not match its own rows. The page uses the row sums and names both.
- The ledger now states the period of each figure. City and village money is national mitigation fund projects, not money they hold.
- Loan relief: the Act no longer provides it, but bank relief after a calamity continues under an RBI Master Direction (2018).
- The headline and hero no longer carry advocacy. Wording that went beyond its source was brought back to the source.

## Workflow

Changes go through a branch and a pull request. Nothing is pushed directly to `main`.

## Credit

A Studio Ikigai project (https://www.thestudioikigai.com/). The credit strip sits at the bottom of the page.

## Licence

Code: MIT, see `LICENSE`. The source documents cited keep their own terms. State boundaries (`data/india_states.geojson`): Local Government Directory (https://lgdirectory.gov.in/), published by yashveeeeeeer/india-geodata and downloaded from bharatlas (layer `lgd_states`, States 2024), licence CC0-1.0 / CC-BY-4.0; simplified with mapshaper, small islands dropped. Live data comes from mugilu and its upstream sources (NDMA SACHET, IMD, Open-Meteo), each under its own licence.
