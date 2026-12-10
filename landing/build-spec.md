# druggai landing versions: build spec

## Competitor-positioned batch v61–v70

Each page takes on one competitor's approach and mixes two of the user's reference sites (neon.com, mintlify.com, bem.ai, zed.dev, pinecone.io, clutch.security, spectrum.life, mistral.ai).

**Naming and claims**
- Per §1.8 and S18 of the brief, no competitor is named in visible text, titles, meta, ARIA or the Versions menu. The competitor is named only in head comments, and every comparison block sits under a `CONFIRM: comparative claim` comment.
- Comparisons only restate the brief's §3.2 research, dated December 2026, and credit the other approach where it is stronger.
- v64 treats audit prep as a category, because the brief names BatchRx as druggai's pricing-API supplier.

**Pages**

| Page | Takes on | Design mix | Hero |
|---|---|---|---|
| v61 Net vs Purchase Price | PrimeRx MARKET | Neon×bem | H03 |
| v62 Buy Well, Bill Better | Pharmacy Marketplace | Pinecone×Mintlify | H01 |
| v63 Catch It Today | RxDelta | Clutch×Neon | H10 |
| v64 Audit Headroom | audit prep | Mistral×bem | H12 |
| v65 Report to Decision | Pharmacy Audit Pro | Spectrum×Pinecone | H08 |
| v66 Side-by-Side to Verdict | SureCost | Zed×Clutch | H14 |
| v67 Keep PrimeRx | PioneerRx | Mintlify×Spectrum | H06 |
| v68 Close the Loop | PharmaFlow | bem×Clutch | H05 |
| v69 Watch, Stop, Check | Bicentra | Mistral×Zed, light | H04 |
| v70 Margin, You Decide | TJM Labs | Spectrum×Neon | H07 |

Lineups, palettes and borrowed elements are in lineups.md.

## Reference exploration v59 · Glean Frame

Standalone file `v59.html` follows glean.com closely: navy dotted announcement bar, white nav with black pill CTA, mono eyebrow over a large centred headline, a wide glass-art panel (inline SVG ribbons and grain) holding a Pharmacy Assistant box with sample questions, a hairline-framed page with a "works with" strip, a two-column statement with a hatched stat card and four ruled features, a beige/streak split with numbered cards, a dotted-grid statement, a mono six-figure grid of B6 sourced numbers with footnotes, a tabbed review screen (NDC Swaps / Claims Queue / Worklist / Aberrant) beside glass-art mocks, a role accordion, a beige bento of the four steps, a dark dotted safety band and Glean's CTA strip and ruled footer. Palette white, ink #111111, blue #343CED, beige #F8F4F1, dark #141210; Geist / Geist Mono. Glean's customer logos, testimonials, customer-story stats, certification badges and awards are replaced by honest equivalents: a plain-text "works with" strip, role facts about the product, and sourced industry figures.

Lineup: NAV › H07 › S17 › S08 › S12 › S21 › S23 › S30 › S05 › S16 › S45 › S46. Hero question chips swap the sample answer and open the matching review-screen tab. Tabs follow the ARIA tab pattern with arrow keys; Approve & Swap on Rx 610482 opens the Clinical Safety Gate over the panel with Abort focused (Escape aborts, Tab stays in the gate); Approve shows "Applied" and "Sync PrimeRx Claims" resets. No real pharmacy connection or data mutation. Deliberate deviation: Glean's rounded pills and panels (6–14px, pills 999px), so `check.py` reports radius errors only.

## Reference exploration v60 · Paddle

Standalone `v60.html` follows Paddle's homepage composition: a beige announcement bar with a yellow "New" pill, a warm off-white canvas, a centred two-line condensed-serif hero with a dark "Book a demo" button (yellow arrow square) beside a sand secondary button, a row of plain-text product facts in place of customer logos, three stacked beige product cards (NDC Swaps, Claims Queue, Aberrant) whose app windows bleed off the card edge, a beige band with four step cards and three sourced figures in large serif numerals, an "Our rules" icon grid, a yellow CTA block with crosshair lines and a near-black three-column footer. Type is Instrument Serif / Inter / system mono. Corners stay at 4px (Paddle's are rounder) and there are no soft shadows, per section A4. Product mocks use the shared UI kit unchanged. Paddle's copy, logo, customer logos and figures are not used.

## Reference exploration v58 · Mixpanel

Standalone `v58.html` follows Mixpanel's product-led composition: oversized centred typography, five capability selectors, a large light workspace on a lavender surface, a sticky product-story navigation, detailed split feature sections, an assistant demonstration, an approval-to-verification workflow, a dark comparison band, FAQ and a broad closing CTA. Type is DM Sans / IBM Plex Mono. Product mocks retain the shared UI kit unchanged. All amounts and claims remain labelled sample data; customer claims, logos, ratings and certifications are not borrowed.

Lineup: NAV › H04 › S17 › S07 › S10 › S11 › S42 › S05 › S16 › S18 › S39 › S45 › S46. Two interactive NDC examples show both a swap and a keep decision. Three rejection reasons each reveal their own next step. The audit section intentionally reuses Rx 610482 to show that higher net and an audit flag must be reviewed together. Workspace tabs support keyboard navigation; the Clinical Safety Gate focuses Abort first; simulated approval and reset work from the workspace and comparison. Preset assistant answers and Stop / Continue controls are labelled demonstrations. No live pharmacy or AI service is connected.

## Reference exploration v56 · Railway

Standalone file `v56.html` follows railway.com's layout closely: announcement bar, a rounded night-sky hero panel (inline SVG stars, turbulence clouds, hills) with a serif headline, a large dark kit workspace and a Find / Compare / Approve / Verify / Stop switcher overlapping its bottom edge, a "works with" strip, then timeline sections on a left rail with a scroll-following capsule, a pilot-results placeholder panel, a flip-board for `Net = Payer pays − Cheapest cost`, a boarding-style CTA and Railway's footer layout. Palette purple-black #13111C with slate, teal and plum panels; IBM Plex Serif / Inter / IBM Plex Mono. Railway's customer logos, testimonials, usage counters and certification badges are replaced by honest equivalents (plain-text "works with" grid, pilot placeholders, sample-data board).

Lineup: NAV › H04 › S17 › S08 › S07 › S14 › S24 › S16 › S38 › S03 › S45 › S46. Workspace tabs and the stage switcher are keyboard-accessible buttons; Approve on Rx 610482 opens an in-window Clinical Safety Gate with Abort focused (Escape aborts); Approve simulates write/reopen/verify; Stop and Continue work in the Stop view; "Sync PrimeRx Claims" resets. No real pharmacy connection or data mutation. Deliberate deviation: Railway's rounded corners (6–28px), so `check.py` reports radius errors only.

## Reference exploration v54 · Zed

Standalone file `v54.html` follows Zed's light, precise visual direction: fine grid framing, a centred typographic hero, three product pillars, restrained blue controls, and a wide dark workspace using the shared app UI kit unchanged. All product data remains labelled sample data.

Lineup: NAV › H13 › S08 › S23 › S07 › S05 › S42 › S16 › S39 › S45 › S46. The workspace has keyboard-accessible NDC Swaps, Claims Queue, Worklist and Aberrant tabs. Review Rx 610482 from the workspace or comparison section to open the Clinical Safety Gate with Abort focused. Approve simulates apply/save/reopen/verify; Sync PrimeRx Claims resets it. Three assistant questions show preset explanations, clearly labelled as samples without a live AI service. No real pharmacy connection or data mutation. Registered in the Versions menu through `lineups.py` and `build_index.py`.

## Dark counterpart v53 · Interfere Dark

Standalone file `v53.html` preserves v52's layout, copy, section order and sample interactions. Charcoal canvas, layered slate surfaces, soft-white typography and status colors adjusted for dark backgrounds. The workspace, feature illustrations, comparison, ledger, mobile menu and approval dialog all use dark surfaces. Registered alongside v52 in the References gallery.

## Reference exploration v52 · Interfere

Standalone file `v52.html`, added alongside the existing concepts. White canvas, charcoal typography, a centred benefit-led hero and a large interactive review queue. The narrative moves from finding opportunities, to understanding the net, to approving and verifying a change. Keep the pharmacy product rules and labelled sample data; do not borrow Interfere's customer claims or copy.

Lineup: NAV › H04 › S02 › S08 › S07 › S05 › S16 › S39 › S45 › S46. The sample workspace has keyboard-accessible tabs for NDC Swaps, Claims Queue, Worklist and Aberrant. Rx 610482 opens an approval dialog with Abort focused; the simulated approved state can be reset using Sync PrimeRx Claims. No real pharmacy connection or data mutation.

Reference versions live in `REFERENCES` in `lineups.py` and appear under the gallery's References filter. They extend the original 50-version lineup plan without changing its distribution rules.

This spec turns the brief (`druggai-landing-50-versions-brief.md`) into build instructions for each page. The lineup table is in `lineups.md`. The brief is the source of truth: if this spec and the brief disagree, the brief wins.

---

## A. Rules every page follows

### A1. File and markup

- One file: `landing/vNN.html`. Plain hand-written CSS in one `<style>`, vanilla JS in one `<script>` at the end of `<body>`. **No Tailwind, no libraries.** Google Fonts `<link>` is the only external request. No images, no external image hotlinks: draw every mock in HTML/CSS/inline SVG.
- Start the file with:
  ```html
  <!DOCTYPE html>
  <!-- druggai landing vNN · <Name> · Lineup: NAV › H.. › S.. › … › S46 -->
  <!-- CONFIRM: third-party names (PrimeRx, McKesson, KeySource): usage permission not confirmed. Plain text only, no logos. -->
  ```
- `<html lang="en">`, `<meta charset>`, `<meta name="viewport" …>`, `<title>druggai: <short headline> (vNN <Name>)</title>`, `<meta name="description">`.
- **Every section in the lineup is one element carrying `data-section="CODE"`** (the nav gets `data-section="NAV"`, the hero its H code, the footer `S46`), in exactly the lineup order, and nothing else at top level carries a `data-section` attribute. Give each an `id` for anchors. A section may be visually combined with another only if both still exist as separate elements with their own codes.
- Exactly one `<h1>` (in the hero). `<h2>` per section, `<h3>` below that. Landmarks: `<header>`/`<nav>`, `<main>`, `<footer>`. A "Skip to content" link first in the body.
- Nav: wordmark **druggai** (lowercase, drawn in type, optionally with a tiny square SVG mark; no imitation of anyone's logo). Links based on the copy deck (How it works · What it finds · Review screen · Safety · FAQ) but **each must point to an anchor that exists on this page**; rename or drop links to fit the lineup. A primary CTA button. On mobile collapse the links behind an accessible menu button (`aria-expanded`), or let them scroll horizontally.

### A2. Product explanation (brief §1.7): every page answers all six

1. **What is it?** A desktop app (Windows 11 first, macOS too) that sits beside PrimeRx.
2. **What does it find?** All three: better-paying or cheaper equivalent NDCs (same GPI, same package size), rejected claims that can be rebilled, claims that raise PBM audit risk. If the lineup has no S08/S10/S11, cover the other two in the hero subhead, the S02 block, or callouts on a mock.
3. **How does it decide?** `Net = Payer pays − Cheapest cost` (use the real minus sign −), for the current NDC and every alternative in the same GPI. The formula must appear **as visible text** at least once.
4. **Who decides?** A pharmacist approves, skips or picks another NDC. Nothing is written without approval. The chat assistant cannot approve.
5. **What happens after approval?** druggai opens the Rx in PrimeRx, changes the NDC, saves, reopens it and checks the change was really saved.
6. **What is off-limits?** DAW 1–9, already-filled and controlled-substance Rx can't be swapped; blank DAW or unknown fill status must be confirmed first; a pending lookup is never shown as "no swap"; Emergency Stop any time.

Use the app's real labels, in quotes in prose and verbatim on mock buttons and pills: "Sync PrimeRx Claims", "Sync API", "Sync Prices", "Continue Prices (N)", "Approve & Swap", "Approve & Swap All (N)", "Apply Approved Swaps (N)", "Transmit Ready Claims", "Load Demo Swaps", "Import PMS CSV…", "Step through one Rx at a time", "Looking up…", "Lookup failed", "Go with the swap", "Stay with current", "Same net either way", tabs "NDC Swaps · Claims Queue · Worklist · Aberrant", page title "Billing, NDC Swaps & Claims Recovery", kicker "04 · Margin Optimization & NCPDP Recovery", "Clinical Safety Gate", "Abort" / "Approve", "Stop · Ctrl+Alt+Esc", "Retry N Failed", "Snap Right", "Operations Ledger".

### A3. Honesty (brief §1.8): hard rules

- No customers, testimonials, quotes, logos, user counts, ratings, awards, savings totals or "trusted by". Proof = "Pilot results coming soon" placeholders or the labelled sandbox.
- **Every mock or block that shows money gets a visible label** "Sample data" (or "Illustrative"), set as a small mono tag on the mock itself. Use the sample set in section B; nothing else.
- **No prices.** Pricing sections say "Pricing coming soon" / "[PRICE TBD]".
- **Name no competitors**, and do not name the pricing-API vendor: call it "the pricing API". Comparisons are against "manual checks" and "after-the-fact reconciliation reports". Name no real PBMs (use "PBM A / B / C").
- Market figures: only the list in B6, each with a footnote link to its source. Never the 20.9% margin or the 44% AI-use figure.
- No certifications (SOC 2, HITRUST…), no accuracy percentages, no "zero errors", never "HIPAA compliant", "HIPAA certified" or "BAA available". No onboarding durations.
- Placeholders in square brackets: `[contact email]`, `[company address]`, `[Founder name]`, `[photo]`, `[Privacy policy]`, `[Terms]`, `[social links]`.
- **CONFIRM comments.** Put an HTML comment immediately before **every** element that contains one of these:
  - `<!-- CONFIRM: "Free dry run on your data" offer is not yet confirmed -->` (every dry-run mention and button)
  - `<!-- CONFIRM: "HIPAA-minded" wording -->` (only if the page uses that wording)
  - the third-party-names comment at the top of the file (A1) plus `<!-- CONFIRM: trademark line, usage permission not confirmed -->` before the footer trademark line.
- **Footer trademark line, verbatim:** "PrimeRx, McKesson and KeySource are trademarks of their respective owners. druggai is not affiliated with or endorsed by them."
- Footer also has: product links, a safety link, `[contact email]`, `[company address]`, `[Privacy policy]` `[Terms]`, "© 2026 [Company legal name]", and one line "All figures in product mocks on this page are sample data."

### A4. Design (brief §1.6)

- Sharp: radius 0–4px everywhere, 1px hairline borders, precise grids. No blobs, no glows, no heavy shadows (at most a 1px offset line), no stock-photo imagery, no gradients used as decoration blobs.
- `font-variant-numeric: tabular-nums` on every price, NDC, Rx #, count and timestamp; money in the mono or tabular face.
- Status colours (adapt the shade for dark pages, keeping AA contrast): **green only for net gain** (`#067647` on light), **amber for pending / "Looking up…" / waiting** (`#B54708`), **red for blocked / failed / Stop / aberrant above limit** (`#D92D20`). Never use these hues as the page accent. In the app style, status is a dot + word.
- Each page has its own palette and type pairing from its version brief (section C). Load only the font weights you use, with `display=swap`.
- Desktop-first at 1440px and fully responsive: check 1440 / 1024 / 768 / 375. Wide mocks sit in a wrapper with `overflow-x:auto` and a min-width so they stay legible on mobile; no horizontal page scroll at 375px.
- Accessibility: AA contrast for text, visible `:focus-visible` outlines, real `<button>`s, labelled inputs, `aria-live="polite"` for interactive status changes, FAQ via `<details>/<summary>` or accessible buttons. Wrap every animation and transition in `@media (prefers-reduced-motion: no-preference)` or switch it off under `reduce`; JS animations check `matchMedia('(prefers-reduced-motion: reduce)')`.
- Animation is optional and subtle. Interactive bits work by keyboard.

### A5. Fixed component specs

**ROI calculator (S20).** Inputs, each a labelled `<input type="number">`:
1. Rx per day: default **211** with footnote "NCPA 2026 Digest average: 65,795 Rx in 2025 ≈ 211/day" linking the B6 source.
2. % of those that are DAW 0 and non-controlled: **empty**, placeholder "your estimate". Shows "eligible Rx/day" computed under it.
3. Swaps approved per day: **empty**. Warn inline if it exceeds eligible Rx/day.
4. Average net gain per approved swap ($): **empty, no default ever**. Hint: "from your own dry run or pilot; we don't publish a number yet".
5. Days open per month: default **26**, note "≈ 312 days a year, implied by NCPA's 65,795 Rx/yr ÷ 211 Rx/day; change it to yours".

Output: per day, per month and per year, shown as "—" until 3 and 4 are filled. Heading the result: "Estimate". Underneath, print every assumption as a list built from the live inputs, then: "This is an estimate from your inputs, not a measured druggai result."

**Confirmation gate (S14 or inside a mock).** Red eyebrow "Clinical Safety Gate"; title e.g. "Write new NDC to PrimeRx?"; rows Patient · Rx # · Drug · Old NDC → New NDC · $ gain; **Abort** (red, focused by default) and **Approve**. It should look like the most deliberate moment in the app. Small "Sample data" tag.

**Swap card (H02/S07).** Header: row #, checkbox, Rx #, patient, days supply, BIN · PCN · GROUP chips, payer, DAW, status (dot + word). Column A Current NDC; Column B Suggested NDC (same package size); Column C Decision: verdict, green "Nets $5.67 more." pill, one-line reason, "Est. net for this Rx", one action button "Approve & Swap". Optional GPI candidates list below with "Matching PKG Size" / "All" toggle and the "Approve & Swap writes this NDC" marker.

**Emergency Stop (S25).** Keycaps: Ctrl + Alt + Esc (Windows) and Cmd + Shift + Esc (macOS); text "halts a run instantly; resume from exactly where it stopped"; the after-stop state, e.g. "8 of 20 applied, 12 left" with Continue.

---

## B. Sample data (use only this, label it "Sample data")

All NDCs, GPIs, patients, plans and PBMs are fictional. Keep the fake `1000x-` pattern.

**B1. Swap rows (Billing › NDC Swaps)**

| Rx # | Drug | Patient | DAW | Current NDC: payer pays / cheapest cost / net | Suggested NDC: payer pays / cheapest cost / net | Verdict / state |
|---|---|---|---|---|---|---|
| 610482 | Atorvastatin 40 mg ×90 (90 DS) | Jane Doe (sample) | 0 | 10001-0412-90: $19.85 / $7.04 (KeySource) / +$12.81 | 10002-0412-90: $24.10 / $5.62 (McKesson) / +$18.48 | "Go with the swap" · Nets $5.67 more |
| 610487 | Metformin ER 500 mg ×180 | John Roe (sample) | 0 | 10003-0217-18: $12.80 / $4.95 / +$7.85 | best alternative 10008-0217-18: $11.40 / $5.30 / +$6.10 | "Stay with current" |
| 610491 | Amlodipine 10 mg ×30 | Ana Lee (sample) | 0 | 10004-0331-30: $7.90 / $1.92 / +$5.98 | 10005-0331-30: $9.40 / $1.18 / +$8.22 | "Go with the swap" · Nets $2.24 more |
| 610495 | Sertraline 50 mg ×30 | Sam Diaz (sample) | 0 | 10009-0150-30: $6.20 / $2.10 / +$4.10 | 10010-0150-30: $6.20 / $2.10 / +$4.10 | "Same net either way" |
| 610502 | Lisinopril 20 mg ×90 | Mo Khan (sample) | 0 | 10006-0108-90: — | — | "Looking up…" (amber) |
| 610507 | Omeprazole 20 mg ×30 | Ivy Park (sample) | 0 | 10011-0020-30: — | — | "Lookup failed" (red) + Retry |
| 610509 | Hydrochlorothiazide 25 mg ×90 | Lou Fox (sample) | blank | 10012-0025-90 | 10013-0025-90 | "Verify": confirm DAW 0 first (amber) |
| 610511 | Losartan 50 mg ×90 | Kim Ito (sample) | 1 | 10007-0520-90 | — | "Blocked · DAW 1" (red) |
| 610514 | (controlled substance, sample) | Ray Cole (sample) | 0 | — | — | "Blocked · Controlled" (red) |

Shared card details: GPI `9990-0412-0000-00` (fake), GPI CLASS "HMG-CoA reductase inhibitors"; BIN `000000` · PCN `DEMO` · GROUP `DEMO01`; payer "Sample Plan A"; "Payer pays" note "from the pricing API · 14 claims"; "Cheapest cost" note "lowest wholesaler price for 90 tabs".

**B2. Summary strip:** 48 scripts · 31 generic · 12 brand · 5 not known · 9 to swap · 27 to keep · 4 no swap match (3 no BIN · 1 only NDC in GPI) · 6 waiting for prices · 1 pkg size mismatch · Pricing synced 10:41 · Net gain if you swap +$61.40 · Est. net, 42 priced +$418.75.

**B3. Claims Queue:**
| # | Rx # | Patient | Drug & payer | NCPDP | Reason → next move | Recovery |
|---|---|---|---|---|---|---|
| 1 | 610540 | Dee Hart (sample) | Pantoprazole 40 mg · Sample Plan B | 65 | Patient not covered → bill next active insurance (COB) | $31.20 |
| 2 | 610543 | Al Ruiz (sample) | Rosuvastatin 10 mg · Sample Plan A | 75 | Prior authorization required → held as "PA required" | $48.90 |
| 3 | 610547 | Bo Chen (sample) | Levothyroxine 50 mcg · Sample Plan C | 79 | Refill too soon → held for the pharmacist | $12.40 |
| 4 | 610552 | Eve Moss (sample) | Montelukast 10 mg · Sample Plan B | — | Paid below cost → MAC appeal (Worklist) | $9.75 |

**B4. Aberrant (Audit risk):** Overall risk "Watch". PBM A: risk score 81 · share 23.2% / limit 25% · headroom 1.8 pts · High risk (red). PBM B: 54 · 18.4% / 25% · 6.6 pts · Watch (amber). PBM C: 22 · 9.1% / 20% · 10.9 pts · Low risk. One flagged claim: Rx 610482, Sample Plan A, Plan paid $24.10, Acquisition cost $5.62, Net margin +$18.48, Audit flag "Aberrant NDC (PBM A list)".

**B5. Run, ledger and assistant lines:**
- Run strip: "Reading Rx 12 of 40…" · "Swap lookup: 30 of 73 done · 2 failed" · "Pricing paused: sign in to McKesson in the supplier window, then press Continue Prices." · "Continue Prices (6)" · "Applying 3 of 8…" · "Stop · Ctrl+Alt+Esc" · after stop: "8 of 20 applied, 12 left" · after a run: "6 applied · 1 failed · 2 skipped" + "Retry 1 Failed" / "Reset".
- Run log / ledger: `10:38:02 Sync PrimeRx Claims · 48 Rx read` · `10:38:40 Sync API · 46 answered · 2 Looking up…` · `10:41:12 Sync Prices · McKesson, KeySource` · `10:44:57 Approved by pharmacist · Rx 610482` · `10:45:03 Applied · Rx 610482 · 10001-0412-90 → 10002-0412-90 · verified after reopen ✓`.
- Assistant panel: user "Why swap 610482?" → assistant "10002-0412-90 nets $18.48 vs $12.81 for the current NDC: payer pays $24.10, cheapest cost $5.62 at McKesson. Approving is yours to do in the review screen; I can't approve." Live steps: "Reading Rx 12 of 40…".
- Companion HUD: tiny always-on-top window "druggai · Applying 3 of 8… · Stop".

**B6. Sourced figures (the only market numbers allowed; footnote each with its link)**
- 18,988 independent community pharmacies in 2026; ~$103B market; nearly 37% of US retail pharmacies; 81% of Rx are generics: NCPA 2026 Digest release, https://ncpa.org/newsroom/news-releases/2026/10/04/ncpa-releases-2026-digest-report
- 65,795 Rx per location per year in 2025 ≈ 211 per day: NCPA 2026 Digest via https://www.cardinalhealth.com/content/dam/corp/web/documents/publication/cardinal-health-2026-NCPA-Digest.pdf
- 40.8% of surveyed owners were paid below NADAC on more than 40% of Part D prescriptions; 96.5% said Part D reimbursement threatened viability (NCPA member survey, Jan 2025, self-selected respondents): https://ncpa.org/sites/default/files/2025-01/1.27.2025-FinalExecSummary.NCPA_.MemberSurvey.pdf
- 47% declined at least one PBM contract for 2026 (NCPA survey Aug–Sep 2025, 405 responses): https://ncpa.org/sites/default/files/2025-09/Sept-2025-NCPAsurvey-MDPNPandFinancialHealth.pdf
- Since 1 Jan 2024, Part D pharmacy price concessions (incl. DIR) apply at the point of sale: CMS, https://www.cms.gov/files/document/pharmacypriceconcessionshpmsmemonovember2023final508g.pdf
- 2024 gross profit 18.2% of sales, a 10-year low: NCPA 2025 Digest, https://ncpa.org/sites/default/files/2026-01/2025-digest.pdf

---

## C. Version briefs (v01–v20)

Each brief gives the concept, the h1 (write fresh supporting copy; never reuse headlines from brief §4.3), palette, fonts and the lineup with the treatment for each section. Treatments matter: the same code must look different from version to version.

### v01 · Proof
- **Concept:** the page is a worked proof of one subtraction. Sections are numbered § with mono labels ("§3 · Lemma"), a right-hand sidenote column carries sources and definitions (Tufte style), hairline rules between paragraphs.
- **Palette:** paper `#F4EFE6`, ink `#1B1813`, muted `#6B6256`, rule `#D9D0C1`, accent ultramarine `#2F3FD0`. **Type:** Fraunces (display, use optical sizes + italic for variables), Public Sans (body), IBM Plex Mono.
- **h1:** "One subtraction, done for every prescription."
- **Lineup & treatments:** NAV › **H03** giant formula `Net = Payer pays − Cheapest cost` set in Fraunces with each term underlined and a sidenote saying where it comes from (pricing API / cheapest wholesaler price at McKesson or KeySource for the Rx quantity), then the worked example for Rx 610482, both NDCs, as a two-line equation (sample) › **S28** "Definitions" as a numbered definition list (Def. 1 Rx … Def. 15 Aberrant), two columns › **S09** "Lemma 1: a swap never leaves the GPI": statement + proof lines (same drug, strength, form, package size; DAW 0 only) and the three verdicts as cases › **S08** "Corollary: three leaks, one queue" as three numbered propositions with a mini figure each › **S26** "Lemma 2: where Cheapest cost comes from": wholesaler sign-in once in a supplier window, pause + "Continue Prices (N)" › **S07** "Worked example": swap card for 610482 with lettered annotations (a)–(k) explained beside it › **S05** "Method": four steps as numbered lines Sync → Price → Approve → Apply & verify, each with a tiny inline figure › **S16** "Constraints": allowed/blocked table typeset like a math table › **S20** "Your numbers": calculator styled as an equation you fill in › **S35** dry-run CTA "Run the proof on your own prescriptions" (read-only) + demo link › **S46**.

### v02 · Run Log
- **Concept:** a dark dev-tool page that reads as one run transcript. A fixed left gutter shows timestamps (10:38:02 …) for each section; headings look like log lines `[10:38:02] SYNC  …`. Text-first, mono everywhere, one accent.
- **Palette:** `#121110` bg, panels `#1B1A18`, text `#ECE7DF`, muted `#9A9389`, accent lavender `#B9A6FF`; status on dark: green `#4ADE80`, amber `#F5B544`, red `#F87060`. **Type:** Martian Mono (display + mono, sized carefully), Onest (body).
- **h1:** "Start a run. Help a patient. Come back to a reviewed queue." (two-tone: last sentence muted)
- **Lineup:** NAV › **H05** terminal panel streaming B5 log lines (respect reduced motion: show them all static), "Approve & Swap" waits for a person › **S15** run states as a horizontally scrolling row of small state cards (reading, "Looking up…", "Lookup failed" + retry, pricing paused "Continue Prices (6)", applying, stopped, finished with failures) › **S04** six steps as numbered log chapters `01 sync`, `02 lookup`… each with the real label and one paragraph › **S06** annotated review screen (dark mock of "Billing, NDC Swaps & Claims Recovery": header buttons, summary strip, tabs with counts, two swap cards) with numbered callouts down the side › **S03** formula band rendered as a computed expression: `net(610482, 10002-0412-90) = 24.10 − 5.62 = +18.48` › **S14** confirmation gate as a dialog over a dimmed log › **S25** Emergency Stop keycaps, big › **S24** Operations Ledger tail (`tail -f` style list) + "deleting a row in druggai changes nothing in PrimeRx" › **S31** batch timeline (30–200 Rx; the user goes to other work while it runs) as a horizontal time axis › **S17** works-with as a box-drawing diagram (PrimeRx ⇄ druggai ⇄ pricing API / McKesson / KeySource; Windows 11 · macOS) › **S36** demo CTA as a prompt line `> book a 20-min demo` with a real button › **S46**.

### v03 · Inline
- **Concept:** UI chips inside sentences. Headlines and paragraphs contain small inline components: NDC pills, "+$18.48" green net chips, "DAW 0" tags, a status dot "Looking up…". Light, airy, centred narrow column (≈880px) with wide mocks; faint 32px grid lines on the page; notched corners (clip-path) on big containers.
- **Palette:** white, grid lines `#F0F0F3`, ink `#0D0E12`, muted `#60646C`, accent azure `#0B5FFF`. **Type:** Funnel Display, Figtree, Fragment Mono.
- **h1 (H12):** "The better [NDC 10002-0412-90] was in the same [GPI] all along. Keep the [+$5.67 sample]." Chips are real inline elements; the money chip says "sample".
- **Lineup:** NAV › **H12** headline with chips, subhead, two CTAs, then a wide swap-row mock › **S19** before/after as a Cal.com-style stacked list: "Before: …" (struck-through grey) / "Now: …" pairs ("Checking NDCs by hand took a stack of browser tabs. Now it's one review screen.") › **S02** Reads / Finds / Writes as three sentences each with inline chips › **S07** swap card deep-dive with chip-style labels pointing to fields › **S10** rejected claims: three reject codes as inline chips in sentences, then the Claims Queue rows › **S11** aberrant: a horizontal gauge per PBM with headroom chips › **S13** "What druggai will never do" as a list where each item is a struck chip ("~~DAW 1–9~~") › **S41** status markers legend: all pills in a grid with one-line meaning › **S22** snap-right explainer: small diagram of a 1920px screen, 55% PrimeRx / 45% druggai (~860px), "works at 125–150% scaling" › **S40** big Q&A cards (3) › **S45** final CTA › **S46**.

### v04 · Router
- **Concept:** personalised entry. The hero asks "What would you like to fix?" with three big chips; picking one moves focus to that track and highlights it. The body is three tracks, then the shared machinery.
- **Palette:** pale sky `#EEF2F7`, white surfaces, navy ink `#0B1B33`, muted `#4E5D73`, accent plum `#7B2CBF`. **Type:** Red Hat Display (800), Red Hat Text, Red Hat Mono.
- **h1 (H07):** "What would you like to fix first?" Chips: "Better-paying NDCs" · "Rejected claims" · "Audit risk". Clicking a chip scrolls to the track and sets the S08 tab.
- **Lineup:** NAV › **H07** › **S08** three leaks as an accessible tablist (roles tab/tabpanel, arrow keys) with one mini mock per tab › **S09** track 1: NDC swaps explained with a GPI tree diagram (drug group → exact product) and the three verdicts › **S10** track 2: rejected claims, a table of reject code → what went wrong → next move (rebill, COB, PA follow-up, MAC appeal) › **S11** track 3: audit risk, a semicircle gauge "distance to the PBM aberrant limit" + PBM table (B4) › **S05** how it works as 4 large visuals in a row with connector lines › **S06** review screen as a Clerk-style tabbed demo using the real tabs NDC Swaps · Claims Queue · Worklist · Aberrant, each tab a different mock › **S12** pharmacist in control as 2×3 tiles › **S29** who it's for / not for, two columns with ✓/✗ › **S39** FAQ accordion › **S36** demo CTA band › **S46**.

### v05 · Dot Matrix
- **Concept:** a batch drawn as dots. Light grey page, black type, colour only in state dots. Numbered 01–08 feature grid. The dot-matrix display face (Doto) is used for large numerals and the h1; everything else is calm.
- **Palette:** `#ECECE8` bg, `#0E0E0E` ink, `#5E5E5A` muted, hairlines `#CFCFCA`; state colours: green (swap found, net gain), amber (looking up / waiting), red (blocked/failed), black (applied ✓ verified), grey (stay with current). **Type:** Doto (h1 + big numerals, ≥48px), Albert Sans (body), Azeret Mono.
- **h1 (H11):** "200 prescriptions. One dot each. Not one of them guessed."
- **Lineup:** NAV › **H11** a 20×10 grid of dots (sample batch of 200), coloured by state with counts in a legend; optional subtle shimmer of "Looking up…" dots (reduced motion: none) › **S41** status markers legend: dot → pill → meaning, as a precise table › **S31** batch timeline: the same dots shifting state across 5 timestamps (small multiples) › **S04** six steps as a numbered 01–06 grid (Warp), each cell with the real label › **S03** formula band with three dot clusters (payer, cost, net) › **S23** sandbox: "Load Demo Swaps" button loads a sample queue of 6 rows; approve/skip each; a mini dot grid updates; clearly labelled sample data › **S16** safety rules table with dot-coded allowed/blocked › **S26** wholesaler pricing pause: a row of dots stops amber at "sign in to McKesson", then "Continue Prices (6)" › **S43** Companion HUD teaser (small floating window over a PrimeRx silhouette) + one line on other pages (Operations Ledger, Purchasing draft carts only, Refills) › **S32** security & data: runs on the pharmacy's own workstation beside PrimeRx using access it already has; patient data stays on screen in the mocks › **S35** dry-run CTA › **S46**.

### v06 · Exhibit
- **Concept:** a museum catalogue. Vast whitespace, objects on dark plinths, small placards with accession numbers ("Cat. 04.1"), wall-text paragraphs, a catalogue index.
- **Palette:** gallery white `#FBFBF9`, charcoal plinth `#1C1C1E`, placard grey `#6E6E73`, accent indigo `#4338CA`. **Type:** Libre Caslon Display (headings), Jost (body, placards in small caps), DM Mono.
- **h1:** "Exhibit A: one prescription, priced two ways."
- **Lineup:** NAV › **H02** the swap card for 610482 displayed on a plinth, placard beside it (title, "medium: HTML, sample data", one-line description), CTAs below › **S07** catalogue entry: exploded swap card, each field numbered 04.1–04.12 with placard text › **S09** "Exhibit B": the GPI candidates list (6 NDCs ranked by net, "Matching PKG Size" toggle, "Approve & Swap writes this NDC" marker) with wall text on same-GPI, DAW 0 and the three verdicts › **S14** "Exhibit C": the confirmation gate behind glass › **S02** wall text "druggai in 30 seconds": Reads / Finds / Writes as three placards › **S27** "Exhibit D": transmit and secondary insurance, a small flow (coverage reject → next active insurance; other rejects held) with "optional, off by default" › **S13** "Do not touch" placards: what druggai will never do › **S38** "Gallery under construction": empty frames "Pilot results coming soon" › **S37** curator's note: `[photo]` halftone placeholder, `[Founder name]`, short placeholder note in brackets › **S45** final CTA › **S46**.

### v07 · Field Report
- **Concept:** problem-first editorial longform on a dark plum page: deck, byline placeholder, drop cap, footnote markers, a pull-quote formula, figures captioned "Fig. 1".
- **Palette:** `#1A1020` bg, `#F4ECF5` text, `#BBA9BE` muted, `#3A2A40` rules, accent pink `#FF7AB6` (links/markers only). Status colours tuned for dark. **Type:** DM Serif Display, Literata (body, 19–20px), JetBrains Mono.
- **h1 (H06):** "The money leaks at the billing counter, one prescription at a time." Then a short plain-language statement of the leak, then the product.
- **Lineup:** NAV › **H06** › **S21** sourced numbers as three big figures with footnote markers [1][2][3] and a footnote list (B6) › **S18** comparison as a typeset three-column table: manual checks / after-the-fact reconciliation reports / druggai (at billing time, net per Rx, writes back after approval) › **S02** "In 30 seconds" sidebar box › **S03** the formula as a full-width pull quote › **S06** "Fig. 1" annotated review screen with numbered captions › **S10** rejected claims article section with Claims Queue excerpt › **S11** audit risk section with a headroom chart per PBM › **S12** pharmacist in control as an inset "Rules of the road" box › **S32** security & data paragraph block › **S39** FAQ as a Q&A column › **S36** demo CTA as an end-of-article box › **S46**.

### v08 · Two Desks
- **Concept:** a persistent 50/50 split with a centre rule running the length of the page. Left desk "Before" in beige, pencil-grey type; right desk "With druggai" in white, ink type. Many sections show left/right counterparts.
- **Palette:** left `#E7E3DA`, right `#FFFFFF`, ink `#121417`, pencil `#5A5A55`, accent deep blue `#1F3A93`. **Type:** Epilogue (display 800 + body), Space Mono.
- **h1 (H10):** "Left: the spreadsheet. Right: one review screen."
- **Lineup:** NAV › **H10** before (CSS-drawn spreadsheet with sticky-note scribbles, tabs of wholesaler sites) | after (clean review screen) › **S18** comparison table with three columns: manual checks / after-the-fact reports / druggai › **S05** four steps, each shown as "before" ghost vs "after" › **S07** swap card deep-dive on the right desk, the spreadsheet row it replaces on the left › **S08** three leaks, left "three separate chores" vs right "one queue" › **S22** snap-right explainer: the two desks are literally PrimeRx (left) and druggai (right, 45%, ~860px, 125–150% scaling) › **S16** safety rules table › **S30** roles: pharmacist/billing tech (left) vs owner/manager (right) › **S20** ROI calculator › **S34** pricing placeholder: two plan columns "[PRICE TBD]", "Pricing coming soon" › **S45** final CTA › **S46**.

### v09 · Try It
- **Concept:** interactive first. Large product panels, few words, everything you can click is a real `<button>` and announces its result via `aria-live`.
- **Palette:** white, surfaces `#F5F6F8`, ink `#0F1115`, muted `#5C6370`, black buttons, focus/accent blue `#2563EB`. **Type:** Mona Sans (display + body), Fira Code.
- **h1 (H04):** "Press the button a pharmacist would press."
- **Lineup:** NAV › **H04** a sample swap row (610482) with "Approve & Swap"; clicking shows the gate summary inline, then a re-check animation "Writing… → Reopening Rx… → Checking NDC…" and ends "Applied ✓ verified"; a Reset link › **S23** sandbox: "Load Demo Swaps" fills a queue of the B1 rows; approve / skip / pick another NDC; blocked and "Looking up…" rows cannot be approved and say why; a running total labelled sample; tabs include small Claims Queue and Aberrant samples › **S14** interactive confirmation gate: Abort focused by default; Approve requires a deliberate click › **S25** Emergency Stop: a simulated run you can stop with a button or by pressing Ctrl+Alt+Esc / Cmd+Shift+Esc on the page; shows "8 of 20 applied, 12 left" and Continue › **S04** six steps as a vertical list with progress dots › **S03** formula band with a mini calculator for one Rx (edit payer pays and cost for both NDCs, see the verdict change) › **S15** run states gallery as a grid of small cards › **S42** assistant panel mock: it explains and searches, the "Approve" action is visibly absent and it says it can't approve › **S38** proof placeholder "Pilot results coming soon" with three empty stat slots › **S35** dry-run CTA › **S46**.

### v10 · Manifesto
- **Concept:** short, typographic, sure of itself. Huge numbered statements; the product visual comes straight after the hero; the hard limits get the most space. Monochrome bone page with one indigo accent.
- **Palette:** bone `#EDE8DD`, black `#0F0F0F`, grey `#5F5A50`, accent indigo `#2E2A8F`. **Type:** Gloock (display), Instrument Sans (body), Sometype Mono.
- **h1 (H13):** "It finds. You decide. It checks its own work."
- **Lineup:** NAV › **H13** three lines of huge type, one subhead, two CTAs › **S06** full-width annotated review screen with hairline leader lines to labels › **S13** "What druggai will never do": 6–8 statements, very large, numbered, each with a one-line reason › **S12** pharmacist in control as a two-column list of commitments › **S02** 30 seconds: Reads / Finds / Writes in three columns of large type › **S09** NDC swaps explained, short: same GPI, same package size, DAW 0 only, three verdicts › **S24** Operations Ledger: every change logged, deleting a druggai row changes nothing in PrimeRx; a printed-list look › **S29** who it's for / not for (today) › **S37** founder note placeholder in a signed-letter style, `[Founder name]` › **S36** demo CTA › **S46**.

### v11 · Side by Side
- **Concept:** the screen is the page. The hero is a full Windows 11 desktop at 1440 wide: PrimeRx mock on the left 55% (generic grey PMS UI labelled "PrimeRx (illustration)", no logo), druggai snapped right 45%. Following sections zoom into regions of that screen with matching numbered markers.
- **Palette:** desktop `#E9EDF2`, ink `#10151C`, muted `#566070`, accent system blue `#0A64C2`. **Type:** Host Grotesk (display + body), IBM Plex Mono.
- **h1 (H01):** "Built for the 45% of your screen PrimeRx isn't using."
- **Lineup:** NAV › **H01** headline + subhead + 2 CTAs + the desktop › **S22** snap-right explainer: 1920px diagram, "Snap Right" button, 45% ≈ 860px, 125–150% scaling, full screen also works › **S43** Companion HUD: floating always-on-top window while druggai is behind PrimeRx; plus a short list of other pages (Operations Ledger, eRx Data Entry, Purchasing draft carts only, Deliveries, Refills) › **S04** six steps on a horizontal track with connector lines › **S07** swap card deep-dive at 860px width › **S08** three leaks, three tab thumbnails › **S26** wholesaler pricing: the supplier window, sign in once, pause "Continue Prices (6)" › **S27** transmit & secondary insurance: "Transmit Ready Claims" in the "⋯" menu, off by default › **S17** works with: PrimeRx, McKesson, KeySource, Windows 11 · macOS as plain-text rows › **S16** safety rules table › **S33** onboarding: Install → connect PrimeRx → sign in to wholesalers → first dry run (no durations) › **S35** dry-run CTA › **S46**.

### v12 · Lifecycle
- **Concept:** a biography of Rx #610482. A sticky left rail shows its current state (pill + step number) and updates as the reader scrolls (IntersectionObserver; works without JS as a static list). Chapters titled "Chapter 1: Read".
- **Palette:** sand `#F1E9DC`, brown ink `#2A1F16`, muted `#75624F`, accent cerulean `#1E6FA8`. **Type:** Young Serif, Karla, DM Mono.
- **h1 (H08):** "The life of Rx #610482, in four states."
- **Lineup:** NAV › **H08** one Rx card shown four times in a row: "Looking up…" → suggested ("Go with the swap") → approved → "Applied" › **S04** six steps, the rail highlights each › **S07** swap card deep-dive of 610482 › **S14** its confirmation gate › **S24** its ledger entry, then the full ledger › **S15** "Other lives it could have had": run states gallery › **S41** status markers legend › **S10** "If it had been rejected": Claims Queue rows › **S11** "And the audit side": aberrant headroom for its PBM › **S40** open questions as big Q&A cards › **S45** final CTA › **S46**.

### v13 · Verdict
- **Concept:** a decision record. "In the matter of Rx #610482": numbered ¶ paragraphs, exhibits A/B, a ruling block with a signature line "Approved by: pharmacist".
- **Palette:** off-white `#F6F6F1`, black `#121212`, grey `#5C5C57`, accent violet `#6D28D9`. **Type:** Chivo (900 display, 400 body), Chivo Mono.
- **h1 (H14):** "Two NDCs. One verdict. Your signature."
- **Lineup:** NAV › **H14** two NDC panels side by side (current vs suggested, B1 row 610482) with a big verdict "Go with the swap" and "Nets $5.67 more." › **S03** "The rule": the formula as a framed statute › **S09** "Possible rulings": the three verdicts, with conditions › **S05** "Procedure": four steps › **S16** "Inadmissible": the safety table › **S06** "Exhibit C": annotated review screen › **S12** "Who signs": pharmacist in control › **S18** "Precedent": manual checks vs after-the-fact reports vs druggai › **S21** "Why it matters": sourced figures with footnotes › **S30** roles: pharmacist vs owner › **S39** FAQ › **S35** dry-run CTA › **S46**.

### v14 · Storyboard
- **Concept:** a film storyboard. Bordered frames with scene/shot numbers ("SC 02 · SH 03"), screenplay-style captions in Courier Prime, a kinetic three-word band "FIND IT. APPROVE IT. VERIFIED." (static under reduced motion).
- **Palette:** paper `#FFFDF6`, black `#111111`, grey `#6B6B6B`, accent electric blue `#2152FF`. **Type:** Bebas Neue (display, large), Atkinson Hyperlegible (body), Courier Prime (captions/mono).
- **h1 (H09):** "Billing, in four frames."
- **Lineup:** NAV › **H09** four frames: sync → "Looking up…" → review & approve → "Applied ✓", each with a shot caption › **S02** the logline: Reads / Finds / Writes › **S31** shot list: a batch of 30–200 Rx with times; "the pharmacist cuts away to the counter while it runs" › **S23** "Play the scene": a step-through sandbox (Next/Back buttons) over the sample queue; approve or skip › **S25** "Cut!": Emergency Stop keycaps, resume › **S15** "Alternate takes": run states › **S10** "Subplot: rejected claims" › **S27** "Epilogue: transmit" (optional, off by default) › **S13** "Never in the script": what druggai will never do › **S44** "Coming attractions": roadmap with only bracketed placeholders ("[Roadmap item: to be confirmed]") › **S36** demo CTA › **S46**.

### v15 · Transit Map
- **Concept:** the flow as a transit line: six stations on a thick navy line, a transfer interchange at the wholesalers, an optional dashed branch line for transmit. Sections are "stations"; each heading has a station roundel (square, not round: use a square badge).
- **Palette:** white, ink `#1A1A1A`, main line navy `#1B2A6B`, branch blue `#0091B3`, branch purple `#8E44AD`, grey `#6A6A6A`. **Type:** Overpass (display + body), Overpass Mono.
- **h1 (H12):** "From [Sync PrimeRx Claims] to [Applied ✓]: one line, six stops." with the bracketed labels as inline chips.
- **Lineup:** NAV › **H12** › **S04** the six steps as a horizontal line diagram with stations (vertical on mobile) › **S26** "Interchange: wholesalers": sign in once, pause and "Continue Prices (6)" › **S14** "Gate": confirmation gate › **S27** "Branch line: transmit" (dashed, off by default; coverage rejects → next active insurance) › **S11** "Audit risk": headroom per PBM drawn as a line chart to the limit › **S07** swap card deep-dive › **S17** "Connections": PrimeRx, McKesson, KeySource, Windows 11 · macOS › **S32** security & data › **S28** glossary set as a map legend › **S45** final CTA › **S46**.

### v16 · Owner's Memo
- **Concept:** a typeset memo for owners: header block (To: Owner / From: druggai / Re: … / Date: [date]), numbered paragraphs, a calculator set into the memo, initials line. Calm and businesslike.
- **Palette:** letter `#FAF8F3`, ink `#1C1B19`, grey `#6A665E`, rules `#DDD8CC`, accent navy `#1D2B53`. **Type:** Spectral (display + some body), Source Sans 3 (UI/body), Inconsolata.
- **h1 (H06):** "Re: the margin your counter gives away before anyone sees it."
- **Lineup:** NAV › **H06** memo header + problem statement + product in two paragraphs › **S20** ROI calculator, straight away, framed as "Your numbers, not ours" › **S30** roles: pharmacist / billing tech vs owner / manager › **S08** three leaks › **S05** four steps › **S06** annotated review screen › **S12** pharmacist in control › **S34** pricing placeholder: "Pricing coming soon", 3 columns "[PRICE TBD]" › **S38** proof placeholder › **S37** founder note placeholder signed `[Founder name]` › **S40** open questions as Q&A cards › **S36** demo CTA › **S46**.

### v17 · Board
- **Concept:** the batch as a kanban board. Columns: "Looking up…", "Suggested", "Verify", "Approved", "Applied", "Blocked". Cards are mini swap rows. A labelled sample "Batch activity" ticker sits above the board.
- **Palette:** fog `#F3F4F1`, white columns, ink `#16181D`, muted `#5B6070`, accent sky `#0284C7`. **Type:** Lexend (display + body), Roboto Mono.
- **h1 (H11):** "Pending is a column, not a “no”." with the dot-matrix batch visual (dots grouped by column) below.
- **Lineup:** NAV › **H11** dot batch grouped into state columns with counts › **S15** run states as board columns over time › **S23** sandbox: an interactive board; move a card from Suggested to Approved with an "Approve" button (keyboard), then "Apply Approved Swaps (N)" moves them to Applied after a check › **S02** Reads / Finds / Writes › **S16** safety rules: which column a blocked card goes to and why › **S25** Emergency Stop › **S10** rejected claims as their own swimlane (Claims Queue) › **S11** aberrant swimlane with gauges › **S24** ledger › **S42** assistant panel (cannot approve) › **S39** FAQ › **S35** dry-run CTA › **S46**.

### v18 · Checklist
- **Concept:** an aviation-style checklist (QRH). Every gate is CHALLENGE ........ RESPONSE with dotted leaders; tick boxes; "NORMAL PROCEDURES" headers; a big "Nothing is typed until every box is ticked."
- **Palette:** white, black `#0A0A0A`, grey `#5E5E5E`, accent safety blue `#0050B5`. **Type:** Saira Condensed (display, caps), Saira (body), Share Tech Mono.
- **h1 (H13):** "Nothing reaches PrimeRx until every box is ticked."
- **Lineup:** NAV › **H13** short typographic hero › **S14** confirmation gate full size as the strong product visual straight after › **S16** safety rules as a checklist (DAW 0 ✓, DAW 1–9 ✗, filled ✗, controlled ✗, blank DAW → confirm first) › **S07** swap card with a checklist beside it › **S04** six steps as "NORMAL PROCEDURES" › **S09** NDC swaps explained › **S03** formula band › **S41** status markers legend as an annunciator panel › **S22** snap-right explainer › **S33** onboarding checklist (no durations) › **S45** final CTA › **S46**.

### v19 · Six Questions
- **Concept:** six questions answer the whole product. The hero is the swap card with six numbered pins on it. A sticky left index lists the six questions and tracks progress; each following section answers one, with large outlined numerals 01–06.
- **Palette:** dark slate `#101418`, text `#E8EDF2`, muted `#9AA6B2`, rules `#26303A`, accent sky `#7CC4FF`; status tuned for dark. **Type:** Bodoni Moda (display), Golos Text (body), JetBrains Mono.
- **h1 (H02):** "Six questions. All answered on one card."
- **Lineup:** NAV › **H02** swap card with pins 1–6 › **S22** Q1 "What is it?": a desktop app beside PrimeRx, snap-right diagram › **S08** Q2 "What does it find?": three leaks › **S03** Q3 "How does it decide?": formula band › **S12** Q4 "Who decides?": pharmacist in control (assistant can't approve) › **S05** Q5 "What happens after approval?": apply & verify as 4 visuals › **S13** Q6 "What is off-limits?" › **S42** assistant panel › **S28** glossary › **S36** demo CTA › **S46**.

### v20 · Micro-UI Bento
- **Concept:** a bento of working micro-UIs. After an interactive hero, a trust strip, then tiles of different sizes, each containing a small working component.
- **Palette:** stone `#F5F5F4`, white tiles, ink `#0C0A09`, muted `#57534E`, hairlines `#E2E0DC`, accent deep teal-blue `#0E7490`. **Type:** Spline Sans (display + body), Spline Sans Mono.
- **h1 (H04):** "Click Approve. Watch it check its own work."
- **Lineup:** NAV › **H04** a compact interactive row: "Approve & Swap" → re-check steps → "Applied ✓ verified" › **S01** trust strip: "Built for PrimeRx" · "Nothing written without your approval" · "Windows 11 first · macOS" · "Emergency Stop any time" › **S05** bento tile set: four steps, each tile with a tiny live UI › **S08** three leak tiles (swap / reject / aberrant) › **S41** status pills tile (hover/focus shows meaning) › **S25** keycap tile (press the keys) › **S14** gate tile › **S20** calculator tile (wide) › **S17** works-with tile › **S32** security & data tile › **S44** roadmap tile with only bracketed placeholders › **S45** final CTA › **S46**.

---

## D. Self-check before you finish a page

- [ ] Lineup matches `lineups.md` exactly; `data-section` codes in order
- [ ] Single h1; all six questions answered; formula visible as text; real labels used
- [ ] Every money mock labelled "Sample data"; only section B data used
- [ ] No customers, testimonials, logos, prices, savings, competitors, real PBM names, pricing-API vendor name
- [ ] CONFIRM comments on every dry-run mention, any "HIPAA-minded", third-party names; trademark line in footer
- [ ] Radius ≤4px, hairlines, tabular-nums; this version's palette + fonts
- [ ] No horizontal page scroll at 375px; mocks scroll inside their wrapper
- [ ] Focus states, AA contrast, reduced motion, keyboard-usable interactions
- [ ] JS has no errors (guard every querySelector)

---

# BATCH 2 (v21–v40): professional direction

The user judged batch 1 (v01–v20) as looking like "pure vibe code". Batch 2 must look like credible, shipped, top-tier SaaS sites (Linear, Stripe, Vercel, Ramp, Mercury, Attio level). **Sections A, B, D and A5 still apply. Where section A4 or a batch-1 habit conflicts with section E, section E wins.**

## E. Professional quality bar (batch 2)

**E0. The test.** If an element would look out of place on linear.app, stripe.com, vercel.com, ramp.com, mercury.com or attio.com, it doesn't ship. Each version stays distinct through its layout system, type pairing and palette, never through a theme or a costume.

**E1. Product mocks come only from the UI kit.** Copy the CSS between `dg-kit:start` and `dg-kit:end` in `landing/ui-kit.html` into the page's `<style>` unchanged, then build every product mock from the kit's markup: window, header + flow, tabs, summary, swap card, rows, run strip, gate, claims table, aberrant, ledger, assistant, HUD, desk, keys. Wrap mocks in an element with class `dg` (add `dg-dark` on dark pages). You may compose, crop (fixed height with overflow hidden and a soft bottom fade), annotate and animate kit components; don't restyle them. Static mocks use `<span>`, not `<button>`. Interactive mocks use real `<button class="dg-btn …">`. Wrap wide mocks in `.dg-scroll`.
- Make the product the hero visual: large (the hero mock is ≥ 960px wide on desktop, or a full desk composition), straight-on (no 3D tilt), no glows.
- Annotations: small numbered markers (20–22px, accent fill, white number) placed on the mock, with a clean numbered legend beside or below. No arrows criss-crossing.
- Sample data: the kit's `.dg-sample` badge inside each mock, plus a quiet caption under major figures ("Sample data. NDCs, patients and prices are illustrative.").

**E2. Typography**
- Two families at most (display + text, or one family), plus at most one mono font used only for numbers, NDCs and code-like tokens. The kit's system UI font for mocks doesn't count.
- Desktop scale: h1 56–76px, weight 500–650, letter-spacing −0.03 to −0.04em, line-height 1.02–1.1, max ~16ch. h2 36–48px, −0.025em, line-height 1.1, max ~22ch. h3 18–22px, weight 600. Body 17–18px, line-height 1.6. Secondary 15–16px. Captions 13–14px. Mobile: h1 38–44px, h2 28–32px, body 16px.
- Sentence case everywhere. The only uppercase allowed is a small eyebrow (12–13px, tracking ≤ 0.08em), and at most one eyebrow per section, with one eyebrow style per page.
- Never mono for paragraphs or headings. No novelty, dot-matrix, condensed-poster or heavy slab faces. Two-tone headlines (second sentence muted) on at most three sections.
- Paragraph measure 55–68ch. Choose centred or left-aligned section headers per page and stay consistent.

**E3. Spacing and layout**
- 8px grid. Container max 1200–1240px with 24–32px gutters. Section padding 128–160px desktop, 96px tablet, 72px mobile. Gap from section header to content 48–64px.
- One idea per section: optional eyebrow, h2, a subhead of one or two sentences, then one primary visual or one grid.
- Grids of 2, 3 or 4 columns with equal heights and gaps of 24–32px. Card padding 24–32px. Never nest more than two levels of boxes. Prefer whitespace and surface fills to borders; when you use borders, 1px and light.
- Feature rows alternate text and visual (text 5 columns, visual 7 columns). Text blocks never stretch the full container width.

**E4. Colour.** A neutral base (white, off-white or near-black) and a single accent, used sparingly: primary CTA, links, one highlight per section, annotation markers. Greys come from one ramp. At most two surface tones (for example white plus `#F6F7F8` bands). Status colours appear only in mocks and state explanations. Accent hues: no green, amber/orange or red.

**E5. Components**
- Buttons: 44–48px tall, 18–22px horizontal padding, radius 4px, weight 500–600. Primary solid, secondary outline or subtle fill. Same styles across the page; arrow → on the primary is fine.
- Nav: 64–72px, sticky, solid or translucent with backdrop blur, hairline bottom border on scroll. Logo left, 4–5 links, one primary CTA (+ optional text link). Accessible mobile menu.
- Icons: inline SVG line icons, 1.5px stroke, 20–24px, one consistent set drawn per page. No emoji, no unicode symbols as icons (✓ and ✕ only inside mocks or tables).
- FAQ: accordion with hairline separators and a +/− icon.
- Footer: 4–5 link columns, small grey text, the trademark line and the sample-data line.
- Logo: the wordmark "druggai" in the display font, weight 600, optionally with a small square mark. No other ornaments.

**E6. Copy.** h1 ≤ 10 words, a plain benefit, no puns. Subhead ≤ 35 words (the copy-deck subhead is fine). h2 ≤ 9 words. Paragraphs of one to three sentences. Sound like a serious B2B product for pharmacists and owners. No theatrical labels ("Exhibit", "Scene", "Lemma", "Case", "Chapter", "§", "Memo") and no riddles. Put real UI labels in quotes in prose sparingly; they belong in the mocks.

**E7. Motion.** Optional subtle reveal: opacity 0→1 and 12px up, 400ms ease-out, once, only under `prefers-reduced-motion: no-preference`, and content must be visible without JS (gate the hidden state behind a `.js` class on `<html>`). Interactive demos animate only on user action. No marquees, tickers, typing effects or looping animation, except the kit's "Looking up…" spinner.

**E8. Instant fails.** Themed costumes or metaphors; marquees or tickers; dot-matrix, condensed-poster or novelty fonts; mono body copy; all-caps headings; rotated elements, stickers or stamps; borders 2px or heavier; hard offset shadows; dotted leaders; emoji; more than one accent colour; a text-heavy table as a section's main visual (tables only inside mocks, the comparison section or the safety table); tags and labels on everything; text under 13px outside mocks; walls of text; more than three font families; mocks not built from the kit.

**E9. Review loop (required).** For every page: screenshot the hero at 1440 and each section (see the iframe and section-isolation helpers used in batch 1, or hide earlier sections). Critique against E0–E8 as a strict design lead would: hierarchy, alignment, spacing rhythm, consistency of components, contrast, cramped or empty areas, and mobile stacking at 375. Fix, re-shoot, and repeat at least twice. Only then run check.py.

## C2. Version briefs (v21–v40)

Lineups are in `lineups.md` (unchanged, rule-checked). Section treatments below; kit components in brackets.

### v21 · Quiet Serif (Mercury-calm)
Palette: warm white `#FAF9F7`, ink `#1C1B1A`, grey `#6F6B66`, line `#E8E5E0`, indigo `#4049D8`. Type: Source Serif 4 (display, 400–500), Inter (text), JetBrains Mono (numbers). Left-aligned editorial grid, lots of air.
- **h1:** "From spreadsheet checks to one review screen."
- H10: headline block, then a full-width before/after composition: left "Before", a muted greyscale spreadsheet-and-browser-tabs drawing (HTML, light, low contrast); right "With druggai", [window, cropped: header, summary, one swap card]. A thin divider and two small captions.
- S21: three sourced figures in large serif numerals, footnote markers, footnote list in small grey type.
- S02: three columns Reads / Finds / Writes with line icons.
- S06: [full window] with 5 numbered markers, two-column legend below.
- S10: feature row, text left, [claims table] right.
- S11: feature row, [aberrant] left, text right.
- S18: clean three-column comparison table, druggai column on a subtle tint.
- S13: two-column list of hard limits with small ✕ line icons.
- S01: quiet band with four trust items and icons.
- S39: FAQ, heading left (sticky), accordion right.
- S36: centred serif CTA block.

### v22 · Midnight Product (Linear-dark)
Palette: `#0B0C0E` bg, `#141518` surfaces, text `#F7F8F8`, grey `#8A8F98`, line `#23252A`, accent periwinkle `#8B93FF`. Type: Inter Tight (display 600), Inter (text), Geist Mono. Centred hero, two-tone h2s, product-first. Kit in `dg-dark`.
- **h1:** "Where is your margin leaking?"
- H07: centred h1 + subhead, then three segmented choice buttons (Better-paying NDCs · Rejected claims · Audit risk). They switch a large [window] below between the NDC Swaps, Claims Queue and Aberrant views (tabs mirror the choice; keyboard accessible; `aria-pressed`).
- S42: text left, [window with dg-body asst + assistant] right; stress "it can't approve".
- S25: [keys] large, [run strip stopped state] + Continue.
- S04: six steps in a 3×2 grid of cards with number, quoted label, one line.
- S07: [swap card] large with numbered markers and legend.
- S41: [rows, every state] with a right-hand column of meanings.
- S14: [gate] centred on a soft panel, three short points beside.
- S24: [ledger] + copy.
- S32: three cards with icons.
- S33: four numbered onboarding steps in a row (no durations).
- S35: centred dry-run CTA.

### v23 · Airy Grid (Vercel-airy)
Palette: white, ink `#0A0A0A`, grey `#666`, grid lines `#EAEAEA`, accent black, link blue `#0B66E4`. Type: Instrument Sans (display 600 + text), IBM Plex Mono. Centred, framed by hairline grid lines with small corner crosses.
- **h1:** "Every prescription, from lookup to verified."
- H08: four framed cells in a row, each a [swap card fragment] of Rx 610482 in one state: "Looking up…" → "Go with the swap" → "Approved" → "Applied". Caption above each.
- S41: two-column grid of status + meaning.
- S15: 3×2 framed grid of [run strip] states.
- S05: four framed cells with small kit UI.
- S09: text + [cands list] (GPI candidates with "Matching PKG Size" toggle).
- S03: centred formula with the worked numbers under each term.
- S06: [full window] + markers.
- S16: clean allowed/blocked table.
- S28: three-column glossary.
- S29: for / not for, two columns.
- S45: framed final CTA.

### v24 · Polished Bands (Stripe-polish)
Palette: white and `#F6F8FA` bands, ink `#0F1B2D`, grey `#5B6B7F`, line `#E3E8EE`, cobalt `#1F5EFF`. Type: Hanken Grotesk (display 600 + text), JetBrains Mono.
- **h1:** "Get paid more for the prescriptions you already fill."
- H03: split. Left: h1, subhead, CTAs. Right: a polished formula card (Net = Payer pays − Cheapest cost, each term a soft chip) above a [swap card] for 610482 with the three numbers highlighted to match.
- S28: "Key terms" grey band, six terms in a 3×2 grid plus a `<details>` with the rest.
- S02: three columns.
- S04: interactive horizontal stepper (6 steps); the selected step shows a matching kit fragment.
- S07: [swap card] deep-dive with markers.
- S10 + S11: one band with two side-by-side cards, [claims table] and [aberrant].
- S12: 3×2 icon grid.
- S40: three large Q&A cards.
- S20: calculator in a polished two-pane card (inputs, result).
- S35: dark ink band CTA.

### v25 · Bold Bento (Ramp-bold)
Palette: white, ink `#111`, grey `#666`, surface `#F4F4F5`, violet `#6E44FF`. Type: DM Sans (display 600–700 + text), DM Mono. Left-aligned, big statements.
- **h1:** "One number decides every swap: net."
- H03: left-aligned large h1, then the formula on one line in large type with the worked example, then a wide [window, cropped] below.
- S19: two cards, "Today" (plain list of manual steps) and "With druggai" ([rows]).
- S20: large calculator card.
- S05: bento of four tiles (two large, two small), each with a kit fragment (run strip syncing, summary, swap card decision, applied row).
- S23: sandbox ("Load Demo Swaps" → approve/skip rows with real buttons, running total labelled sample).
- S26: [run strip paused] + "Continue Prices (6)" + copy.
- S16: table.
- S30: two role cards.
- S34: three plan cards "[PRICE TBD]".
- S36: CTA.

### v26 · Background Runs (dark split)
Palette: graphite `#0C0D10`, surfaces `#14161A`, text `#EDEEF0`, grey `#8B9099`, line `#24272D`, sky `#5AB4FF`. Type: Onest (display + text), JetBrains Mono. Kit in `dg-dark`.
- **h1:** "Runs in the background. Waits for your approval."
- H05: split. Left: h1, subhead, CTAs. Right: a [run strip] on top of a clean log panel (rows: time · step · detail · status dot, B5 lines; lines appear one by one on load unless reduced motion).
- S31: horizontal batch timeline (druggai working vs you on screen), clean bars and labels.
- S41: [rows] legend.
- S04: six steps as a vertical numbered list, sticky heading on the left.
- S06: [dark window] + markers.
- S25: [keys] + stopped state.
- S27: SVG flow (coverage reject → other insurance on file → bill next active; other rejects → held for the pharmacist), "optional, off by default".
- S14: [gate].
- S17: four plain-text cells (PrimeRx, McKesson, KeySource, Windows 11 · macOS).
- S39: FAQ.
- S45: final CTA.

### v27 · Guided Walkthrough (Attio-light)
Palette: white, ink `#1A1A1A`, grey `#6B6B6B`, surface `#F7F7F8`, blue `#0F62FE`. Type: Figtree (display 600 + text), Roboto Mono.
- **h1:** "Recover margin without leaving PrimeRx."
- H09: centred h1, then a four-step tab bar (1 Sync · 2 Price · 3 Approve · 4 Applied) above one large product frame that changes per step. Click or arrow-key; no autoplay.
- S30: two role cards with kit fragments (rows for the pharmacist, summary totals for the owner).
- S31: batch timeline.
- S02: three columns.
- S23: sandbox.
- S12: control grid.
- S15: run states grid.
- S43: [HUD] floating over a [desk] PMS illustration + short list of other pages.
- S37: founder-note placeholder card (`[photo]` square, `[Founder name]`, bracketed note).
- S35: CTA.

### v28 · Narrow Column (PlanetScale-rigor)
Palette: white, ink `#0A0A0A`, grey `#5F6368`, line `#E5E7EB`, navy `#1E3A8A`. Type: Public Sans (display 600 + text), IBM Plex Mono. A 680px reading column; figures break out to 1100px.
- **h1:** "Margin recovery that waits for your signature."
- H13: narrow left-aligned hero, then straight into S07.
- S07: full-width [swap card] with markers and a legend in the column.
- S03: equation block with term definitions.
- S04: six numbered paragraphs, each with a tiny kit snippet.
- S16: table.
- S13: list.
- S32: short text.
- S17: clean SVG diagram, PrimeRx ⇄ druggai ⇄ pricing API / McKesson / KeySource.
- S44: roadmap list with only bracketed placeholders.
- S39: FAQ.
- S36: CTA.

### v29 · Comparison-led (Cal.com-clean)
Palette: white, ink `#111827`, grey `#6B7280`, surface `#F3F4F6`, accent black. Type: Albert Sans (display 700 + text), Roboto Mono.
- **h1:** "Compare every NDC before you bill, not after."
- H14: h1, then two NDC panels side by side (kit columns: current vs suggested, B1 610482), a verdict bar "Go with the swap · Nets $5.67 more.", CTAs.
- S18: comparison table (manual checks / after-the-fact reconciliation reports / druggai).
- S19: before/now stacked pairs.
- S05: four steps with icons.
- S06: [window] + markers.
- S12: control grid.
- S20: calculator.
- S29: for / not for.
- S38: three empty metric cards, "Pilot results coming soon".
- S45: CTA.

### v30 · Answer-first (Plain-structured)
Palette: white, ink `#121212`, grey `#5E5E5E`, line `#E6E6E6`, deep navy `#14213D`. Type: Be Vietnam Pro (display 600 + text), Fira Code. Two-column sections with sticky left titles.
- **h1:** "What do you want to recover today?"
- H07: left: h1 + three large selectable cards (NDC swaps · Rejected claims · Audit risk) that jump to the matching answer. Right: [window].
- S40: three big Q&A cards.
- S39: FAQ (sticky title left).
- S02: three columns.
- S07: [swap card] + markers.
- S13: never-do list.
- S27: transmit flow.
- S10: [claims table] + copy.
- S33: onboarding steps.
- S35: CTA.

### v31 · Serif Night (Resend-like)
Palette: black `#050505`, surfaces `#111113`, text `#F5F5F4`, grey `#A3A3A3`, line `#222`, silver-lilac `#B9B4F5`. Type: Petrona (display 400–500), Rethink Sans (text), Geist Mono. Centred, calm. Kit in `dg-dark` (desk PMS stays light grey).
- **h1:** "Margin recovery that lives beside PrimeRx."
- H01: centred serif h1, subhead, CTAs, then a [desk]: PMS illustration left, dark druggai snapped right.
- S03: centred large serif formula.
- S08: three dark cards with kit minis.
- S07: [swap card] dark.
- S04: six steps.
- S14: [gate].
- S22: snap diagram (1920px screen, 55/45 split, ~860px, 125–150% scaling).
- S24: [ledger].
- S32: security cards.
- S37: founder-note placeholder.
- S36: CTA.

### v32 · Owner's Numbers (dashboard calm)
Palette: `#F7F7F5`, white cards, ink `#161616`, grey `#6B6B6B`, navy `#1D3A8A`. Type: Reddit Sans (display + text), Reddit Mono.
- **h1:** "Underpaid prescriptions don't announce themselves."
- H06: left: problem h1 + a short paragraph + the product in one sentence + CTAs. Right: an owner panel ([summary] + a small totals card, sample).
- S20: dashboard-like calculator, inputs left, result card right, assumptions under it.
- S21: sourced figures with footnotes.
- S05: four steps.
- S06: [window] + markers.
- S16: table.
- S34: pricing placeholder.
- S38: proof placeholder.
- S01: trust strip.
- S45: CTA.

### v33 · Inline Grid (Dub-precise)
Palette: white with a faint grid, ink `#171717`, grey `#737373`, line `#EDEDED`, violet `#7C3AED`. Type: Wix Madefor Display + Wix Madefor Text, Roboto Mono. Centred, framed cells.
- **h1:** "Better NDCs, fixed rejects, safer audits." Three small inline kit-style chips sit within or under the headline (an NDC pill, a "75" reject chip, a "1.8 pts headroom" chip), tasteful and aligned to the baseline.
- H12: then a wide [window].
- S02: three framed cells.
- S06: [window] + markers.
- S09: [cands].
- S10: [claims].
- S11: [aberrant].
- S12: control grid.
- S25: [keys].
- S28: glossary.
- S44: roadmap placeholders.
- S35: CTA.

### v34 · Dark Bento (Supabase-dark)
Palette: `#111214`, tiles `#17181B`, text `#EDEDED`, grey `#9A9A9A`, line `#26272B`, sky `#38BDF8`. Type: Hubot Sans (display + text), Source Code Pro. Kit in `dg-dark`.
- **h1:** "One card per prescription. One decision each."
- H02: centred h1, then the [swap card] large and centred as the hero, CTAs above it.
- S13: 3×2 tiles of hard limits.
- S19: two tiles, before and after.
- S04: bento of six step tiles with kit fragments.
- S31: timeline tile.
- S26: [run strip paused] tile.
- S24: [ledger] tile.
- S29: for / not for.
- S37: founder-note placeholder.
- S36: CTA.

### v35 · Hands-on (Raycast-craft)
Palette: `#0D0D0F`, surfaces `#16161A`, text `#EEEEF0`, grey `#9B9BA4`, line `#26262C`, violet `#A78BFA`. Type: Radio Canada Big (display), Golos Text (text), JetBrains Mono. Kit in `dg-dark`.
- **h1:** "Try the approval flow pharmacists use every day."
- H04: left h1 + subhead. Right: an interactive [swap card]: "Approve & Swap" → [gate] inline (Abort focused) → Approve → "Writing… → Reopening Rx… → Checking NDC…" → "Applied ✓ verified", then Reset.
- S25: a simulated run with a real Stop button and the Ctrl+Alt+Esc / Cmd+Shift+Esc shortcut; shows "8 of 20 applied, 12 left" and Continue.
- S14: interactive gate.
- S12: control grid.
- S05: four steps.
- S15: run states.
- S42: [assistant].
- S43: [HUD].
- S17: works with.
- S35: CTA.

### v36 · Editorial Light (Stripe Press)
Palette: `#FDFCFA`, ink `#1A1A1A`, grey `#6B6B6B`, line `#E7E4DE`, slate navy `#2B4C7E`. Type: Gelasio (display), Work Sans (text), IBM Plex Mono. Editorial columns with restrained sidenotes.
- **h1:** "Payer pays, minus cheapest cost. On every prescription."
- H03: left-aligned editorial hero; the formula typeset as an equation block with the 610482 worked example.
- S26: [run strip paused] + copy.
- S09: explanation + [cands].
- S07: [swap card].
- S02: three columns.
- S16: table.
- S11: [aberrant].
- S21: sourced figures with footnotes.
- S18: comparison.
- S45: CTA.

### v37 · Ops Console (Retool-polish)
Palette: `#F5F6F7`, white cards, ink `#121417`, grey `#5F6670`, line `#E3E5E8`, teal-blue `#0E7490`. Type: Familjen Grotesk (display), Inter (text), Roboto Mono.
- **h1:** "Every prescription in the batch, accounted for."
- H11: left h1 + subhead + CTAs. Right: a "Batch overview" card with a heat-grid of 200 small squares (8px, 3px gap, radius 1px) coloured by state, a legend with counts, and a [summary] row. Sample.
- S04: six procedure cards.
- S16: table.
- S06: [window] + markers.
- S13: list.
- S24: [ledger].
- S33: onboarding.
- S30: roles.
- S39: FAQ.
- S36: CTA.

### v38 · Frame Strip (Framer-black)
Palette: black `#000`, surfaces `#0E0E10`, text `#FFF`, grey `#8F8F95`, line `#1F1F23`, blue `#3B82F6`. Type: Outfit (display 600), Inter (text), Geist Mono. Kit in `dg-dark`.
- **h1:** "Four steps from unbilled queue to verified claim."
- H09: centred h1, then a horizontal strip of four product frames (dark kit fragments) with step captions underneath; scroll-snap on mobile.
- S05: four step cards.
- S23: sandbox.
- S10: [claims].
- S27: transmit flow.
- S03: formula.
- S14: [gate].
- S22: snap diagram.
- S40: Q&A cards.
- S45: CTA.

### v39 · Status Grid (Warp-light)
Palette: `#FAFAFA`, white cards, ink `#18181B`, grey `#71717A`, line `#E4E4E7`, accent black. Type: Space Grotesk (display + text), Space Mono (numbers only).
- **h1:** "A live view of every prescription in your run."
- H11: centred h1, then a status-grid card unlike v37: one row per state ("Looking up…", "Go with the swap", "Approved", "Applied", "Blocked", "Lookup failed"), each with its squares and a count on the right. Sample.
- S15: run states.
- S41: legend.
- S02: three columns.
- S07: [swap card].
- S12: control.
- S25: [keys].
- S43: [HUD].
- S44: roadmap placeholders.
- S35: CTA.

### v40 · Founder Story (warm, story-led)
Palette: warm `#F8F5F0`, ink `#201C18`, grey `#6E665D`, line `#E6DFD5`, violet `#5E3BEE`. Type: Commissioner (display + text), Inconsolata. Single centred column (720px) with wide figures.
- **h1:** "Independent pharmacies deserve better billing tools."
- H06: problem-first single column: h1, two short paragraphs (the leak, then the product), CTAs, then a wide [window].
- S37: founder note placeholder, letter-style (`[photo]` square, `[Founder name]`, bracketed note text).
- S40: Q&A cards.
- S02: three columns.
- S06: [window] + markers.
- S13: list.
- S29: for / not for.
- S34: pricing placeholder.
- S38: proof placeholder.
- S36: CTA.
