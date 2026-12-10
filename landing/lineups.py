#!/usr/bin/env python3
"""Lineup plan for druggai landing versions plus reference explorations.
Writes lineups.json and lineups.md into the output dir given as argv[1]."""
import json, sys, itertools
from collections import Counter

# (num, name, concept, visual direction, lineup (body codes between nav and footer, hero first), borrowed from)
V = [
 (1, "Proof", "The page is a worked proof of one subtraction: definitions, lemmas, a worked example, constraints, then your own numbers.",
  "Warm paper #F4EFE6 · ink #1B1813 · ultramarine #2F3FD0 — Fraunces / Public Sans / IBM Plex Mono; Tufte-style sidenote column",
  "H03 S28 S09 S08 S26 S07 S05 S16 S20 S35", "Stripe two-tone headline; Neon numbered chapters; textbook sidenotes"),
 (2, "Run Log", "The whole page reads as one run transcript, with a timestamp gutter, from \"Sync PrimeRx Claims\" to \"Applied ✓ verified\".",
  "Charcoal #121110 · bone #ECE7DF · lavender #B9A6FF — Martian Mono / Onest / Martian Mono; log blocks with a fixed time gutter",
  "H05 S15 S04 S06 S03 S14 S25 S24 S31 S17 S36", "Warp mono headline; Raycast keycaps + horizontal cards; PlanetScale box-drawing diagram"),
 (3, "Inline", "UI chips live inside the copy: NDC pills, \"+$\" net chips and \"DAW 0\" tags sit in headlines and sentences.",
  "White with faint 32px grid · ink #0D0E12 · azure #0B5FFF — Funnel Display / Figtree / Fragment Mono; notched containers",
  "H12 S19 S02 S07 S10 S11 S13 S41 S22 S40 S45", "Cal.com inline headline chips + before/now list; Dub grid lines and inline icons"),
 (4, "Router", "Starts with \"What would you like to fix?\" and routes into three tracks: swaps, rejected claims, audit risk.",
  "Pale sky #EEF2F7 · navy ink #0B1B33 · plum #7B2CBF — Red Hat Display / Red Hat Text / Red Hat Mono; track switcher + tabbed demo",
  "H07 S08 S09 S10 S11 S05 S06 S12 S29 S39 S36", "Ramp personalisation chips; Clerk tabbed product demo"),
 (5, "Dot Matrix", "A batch drawn as dots: every Rx is one dot coloured by state, and the page explains each colour.",
  "Light grey #ECECE8 · black #0E0E0E · state colours only — Doto / Albert Sans / Azeret Mono; numbered 01–08 grid",
  "H11 S41 S31 S04 S03 S23 S16 S26 S43 S32 S35", "Warp dot-matrix status grid with legend; numbered feature grid"),
 (6, "Exhibit", "A museum catalogue: the swap card is Exhibit A on a plinth, every field gets a catalogue number and a placard.",
  "Gallery white #FBFBF9 · charcoal plinth #1C1C1E · indigo #4338CA — Libre Caslon Display / Jost / DM Mono; placards and accession numbers",
  "H02 S07 S09 S14 S02 S27 S13 S38 S37 S45", "Museum wall text; Vercel airy whitespace; Plain halftone placeholder"),
 (7, "Field Report", "Problem-first editorial longform with sourced, footnoted numbers, figures and a pull-quote formula.",
  "Deep plum #1A1020 · pale #F4ECF5 · pink #FF7AB6 — DM Serif Display / Literata / JetBrains Mono; magazine longform with footnotes",
  "H06 S21 S18 S02 S03 S06 S10 S11 S12 S32 S39 S36", "Resend serif-on-dark; Mercury footnote styling; editorial magazine layout"),
 (8, "Two Desks", "A persistent 50/50 split: the before desk (spreadsheets, guesswork) beside the after desk (one review screen).",
  "Split beige #E7E3DA / white #FFFFFF · ink #121417 · deep blue #1F3A93 — Epilogue / Epilogue / Space Mono; centre rule down the page",
  "H10 S18 S05 S07 S08 S22 S16 S30 S20 S34 S45", "RxDelta before/after; Railway \"Instead of…\" row"),
 (9, "Try It", "Interactive first: approve a sample row in the hero, then work a sample queue, a live gate and a stop button.",
  "White #FFFFFF · ink #0F1115 · focus blue #2563EB — Mona Sans / Mona Sans / Fira Code; large interactive panels",
  "H04 S23 S14 S25 S04 S03 S15 S42 S38 S35", "PharmaFlow approve-gate hero; bem try-it zone; Attio assistant panel"),
 (10, "Manifesto", "Short typographic statements, then the product straight after; the hard limits get the most space.",
  "Bone #EDE8DD · black #0F0F0F · indigo #2E2A8F — Gloock / Instrument Sans / Sometype Mono; huge numbered statements",
  "H13 S06 S13 S12 S02 S09 S24 S29 S37 S36", "PlanetScale text-first; monochrome with one accent"),
 (11, "Side by Side", "A Windows 11 desktop with PrimeRx on the left and druggai snapped into the right 45%; the page tours the screen.",
  "Cool desktop #E9EDF2 · ink #10151C · system blue #0A64C2 — Host Grotesk / Host Grotesk / IBM Plex Mono; screen-region callouts",
  "H01 S22 S43 S04 S07 S08 S26 S27 S17 S16 S33 S35", "Linear product-UI hero; the real 45% / 860px snap layout"),
 (12, "Lifecycle", "Follows one prescription, Rx #610482, through every state; a sticky rail shows where it is as you scroll.",
  "Sand #F1E9DC · brown ink #2A1F16 · cerulean #1E6FA8 — Young Serif / Karla / DM Mono; sticky scroll-linked state rail",
  "H08 S04 S07 S14 S24 S15 S41 S10 S11 S40 S45", "Sticky step indicator; Framer three-step strip"),
 (13, "Verdict", "A decision memo: two NDCs, the rule, the evidence, the ruling, and who signs it.",
  "Off-white #F6F6F1 · black #121212 · violet #6D28D9 — Chivo / Chivo / Chivo Mono; numbered ¶ paragraphs, exhibits",
  "H14 S03 S09 S05 S16 S06 S12 S18 S21 S30 S39 S35", "Legal decision record; Liveblocks analogy labels"),
 (14, "Storyboard", "Billing told as a film storyboard: frames, shot numbers, alternate takes and a \"Cut!\" for Emergency Stop.",
  "Paper #FFFDF6 · black #111111 · electric blue #2152FF — Bebas Neue / Atkinson Hyperlegible / Courier Prime; bordered frames",
  "H09 S02 S31 S23 S25 S15 S10 S27 S13 S44 S36", "Film storyboard; Sentry kinetic three-word band"),
 (15, "Transit Map", "The six steps drawn as a transit line with stations, a transfer at the wholesalers and an optional branch line.",
  "White · ink #1A1A1A · line navy #1B2A6B / branch blue #0091B3 / purple #8E44AD — Overpass / Overpass / Overpass Mono",
  "H12 S04 S26 S14 S27 S11 S07 S17 S32 S28 S45", "Transit diagram; Linear connector lines; bem pipeline"),
 (16, "Owner's Memo", "A typeset memo to the owner: the leak, your own numbers, who does what, and what we can't show yet.",
  "Letter paper #FAF8F3 · ink #1C1B19 · navy #1D2B53 — Spectral / Source Sans 3 / Inconsolata; memo header + numbered paragraphs",
  "H06 S20 S30 S08 S05 S06 S12 S34 S38 S37 S40 S36", "TJM assumptions under the number; RxDefense is/isn't; memo format"),
 (17, "Board", "The batch as a board: every Rx sits in a state column, and \"pending\" is a column, never a \"no\".",
  "Fog #F3F4F1 · ink #16181D · sky #0284C7 — Lexend / Lexend / Roboto Mono; kanban columns",
  "H11 S15 S23 S02 S16 S25 S10 S11 S24 S42 S39 S35", "Kanban boards; Mintlify activity ticker (labelled sample)"),
 (18, "Checklist", "An aviation-style checklist: challenge and response for every gate before a single keystroke reaches PrimeRx.",
  "White · black #0A0A0A · safety blue #0050B5 — Saira Condensed / Saira / Share Tech Mono; dotted-leader checklists",
  "H13 S14 S16 S07 S04 S09 S03 S41 S22 S33 S45", "Aviation checklists; Plain \"Set the rules / Stay in control\""),
 (19, "Six Questions", "The six questions a pharmacist asks, pinned onto one swap card and answered in order.",
  "Dark slate #101418 · #E8EDF2 · sky #7CC4FF — Bodoni Moda / Golos Text / JetBrains Mono; sticky question index",
  "H02 S22 S08 S03 S12 S05 S13 S42 S28 S36", "Neon outlined numerals; sticky index"),
 (20, "Micro-UI Bento", "A bento of working micro-UIs: approve in the hero, then pills, keycaps, the gate and a calculator in tiles.",
  "Stone #F5F5F4 · ink #0C0A09 · deep teal-blue #0E7490 — Spline Sans / Spline Sans / Spline Sans Mono; bento tiles",
  "H04 S01 S05 S08 S41 S25 S14 S20 S17 S32 S44 S45", "Stripe micro-UI cards; Supabase bento; Raycast keycaps"),
 # ---- batch 2 (professional direction; same rule-checked lineups) ----
 (21, "Quiet Serif", "Calm, finance-grade editorial: large light serif headlines, generous whitespace, a before/after product composition up top.",
  "Warm white #FAF9F7 · ink #1C1B1A · indigo #4049D8 — Source Serif 4 / Inter / JetBrains Mono; left-aligned editorial grid",
  "H10 S21 S02 S06 S10 S11 S18 S13 S01 S39 S36", "Mercury calm typography; Stripe footnoted figures"),
 (22, "Midnight Product", "Dark, product-led and precise: the app is the hero, two-tone headlines, crisp feature rows.",
  "Near-black #0B0C0E · #F7F8F8 · periwinkle #8B93FF — Inter Tight / Inter / Geist Mono; centred hero, full-width product",
  "H07 S42 S25 S04 S07 S41 S14 S24 S32 S33 S35", "Linear dark product pages; Ramp routing chips"),
 (23, "Airy Grid", "Black-and-white, very airy, framed by fine grid lines; every state of one Rx shown as clean product frames.",
  "White · #0A0A0A · black accent + link blue #0B66E4 — Instrument Sans / Instrument Sans / IBM Plex Mono; hairline grid frames",
  "H08 S41 S15 S05 S09 S03 S06 S16 S28 S29 S45", "Vercel whitespace and grid framing"),
 (24, "Polished Bands", "Alternating white and soft-grey bands, split hero with the formula worked on a real swap card.",
  "White / #F6F8FA · ink #0F1B2D · cobalt #1F5EFF — Hanken Grotesk / Hanken Grotesk / JetBrains Mono; banded sections",
  "H03 S28 S02 S04 S07 S10 S11 S12 S40 S20 S35", "Stripe banded layout and micro-UI cards"),
 (25, "Bold Bento", "Confident bold sans, big left-aligned statements and a bento of product moments.",
  "White · #111111 · violet #6E44FF — DM Sans / DM Sans / DM Mono; bento grid",
  "H03 S19 S20 S05 S23 S26 S16 S30 S34 S36", "Ramp bold statements; Supabase bento"),
 (26, "Background Runs", "Dark split hero with a run-log panel; the story is runs that work while you serve patients.",
  "Graphite #0C0D10 · #EDEEF0 · sky #5AB4FF — Onest / Onest / JetBrains Mono; split layout, log panel",
  "H05 S31 S41 S04 S06 S25 S27 S14 S17 S39 S45", "Vercel deployment logs; Warp status grid"),
 (27, "Guided Walkthrough", "Light product walkthrough: four step frames with tabs, then calm feature sections.",
  "White · #1A1A1A · IBM-style blue #0F62FE — Figtree / Figtree / Roboto Mono; step tabs + product frames",
  "H09 S30 S31 S02 S23 S12 S15 S43 S37 S35", "Attio product walkthrough; Framer three-step strip"),
 (28, "Narrow Column", "Text-first and exact: a narrow reading column, precise diagrams, the product shown at full width between paragraphs.",
  "White · #0A0A0A · navy #1E3A8A — Public Sans / Public Sans / IBM Plex Mono; 680px column + full-bleed figures",
  "H13 S07 S03 S04 S16 S13 S32 S17 S44 S39 S36", "PlanetScale text-first rigor"),
 (29, "Comparison-led", "Leads with the choice between manual checks, after-the-fact reports and druggai; clean tables and cards.",
  "White · #111827 · black accent, grey surfaces #F3F4F6 — Albert Sans / Albert Sans / Roboto Mono; comparison tables",
  "H14 S18 S19 S05 S06 S12 S20 S29 S38 S45", "Cal.com before/now; Railway \"alternative to\" rows"),
 (30, "Answer-first", "Two-column pages with sticky section titles; every answer pairs a short paragraph with product UI.",
  "White · #121212 · deep navy #14213D — Be Vietnam Pro / Be Vietnam Pro / Fira Code; sticky left headings",
  "H07 S40 S39 S02 S07 S13 S27 S10 S33 S35", "Plain structured sections; Mintlify FAQ depth"),
 (31, "Serif Night", "Serif on black, centred and calm; the snapped window sits quietly beside a PrimeRx illustration.",
  "Black #050505 · #F5F5F4 · silver-lilac #B9B4F5 — Petrona / Rethink Sans / Geist Mono; centred, generous",
  "H01 S03 S08 S07 S04 S14 S22 S24 S32 S37 S36", "Resend serif on black"),
 (32, "Owner's Numbers", "Owner-first: the estimator straight after a short problem statement, then proof of how numbers are made.",
  "#F7F7F5 · #161616 · navy #1D3A8A — Reddit Sans / Reddit Sans / Reddit Mono; dashboard-like split panels",
  "H06 S20 S21 S05 S06 S16 S34 S38 S01 S45", "Mercury dashboards; RxDelta honest estimator"),
 (33, "Inline Grid", "Fine grid lines and small inline UI chips in headlines; precise, centred composition.",
  "White grid · #171717 · violet #7C3AED — Wix Madefor Display / Wix Madefor Text / Roboto Mono; grid-line framing",
  "H12 S02 S06 S09 S10 S11 S12 S25 S28 S44 S35", "Dub grid lines; Cal.com inline chips"),
 (34, "Dark Bento", "Dark bento grid of product moments around a hero swap card.",
  "#111214 · #EDEDED · sky #38BDF8 — Hubot Sans / Hubot Sans / Source Code Pro; dark bento",
  "H02 S13 S19 S04 S31 S26 S24 S29 S37 S36", "Supabase dark bento"),
 (35, "Hands-on", "Dark, interactive panels: approve, stop and resume for real, with keycaps.",
  "#0D0D0F · #EEEEF0 · violet #A78BFA — Radio Canada Big / Golos Text / JetBrains Mono; interactive panels",
  "H04 S25 S14 S12 S05 S15 S42 S43 S17 S35", "Raycast keyboard-first craft"),
 (36, "Editorial Light", "Book-quality editorial: the formula typeset beautifully, restrained sidenotes, generous margins.",
  "#FDFCFA · #1A1A1A · slate navy #2B4C7E — Gelasio / Work Sans / IBM Plex Mono; editorial columns",
  "H03 S26 S09 S07 S02 S16 S11 S21 S18 S45", "Stripe Press editorial"),
 (37, "Ops Console", "Light-grey app-like page: tidy cards, data views and procedure steps for the ops-minded owner.",
  "#F5F6F7 · #121417 · teal-blue #0E7490 — Familjen Grotesk / Inter / Roboto Mono; card grid",
  "H11 S04 S16 S06 S13 S24 S33 S30 S39 S36", "Retool ops polish"),
 (38, "Frame Strip", "Black page; a horizontal strip of four product frames tells the flow, then crisp sections.",
  "Black · #FFFFFF · blue #3B82F6 — Outfit / Inter / Geist Mono; horizontal frame strip",
  "H09 S05 S23 S10 S27 S03 S14 S22 S40 S45", "Framer black product strip"),
 (39, "Status Grid", "Light, technical and calm: a refined status grid of the batch and clean state documentation.",
  "#FAFAFA · #18181B · black accent — Space Grotesk / Space Grotesk / Space Mono; status grid",
  "H11 S15 S41 S02 S07 S12 S25 S43 S44 S35", "Warp status grid"),
 (40, "Founder Story", "Warm, story-led single column with a founder-note placeholder and calm product figures.",
  "Warm #F8F5F0 · #201C18 · violet #5E3BEE — Commissioner / Commissioner / Inconsolata; single column story",
  "H06 S37 S40 S02 S06 S13 S29 S34 S38 S36", "Liveblocks/Railway founder-led pages"),
 # ---- planned (batch 3) ----
 (41, "Audit-aware", "Leads with audit headroom per PBM, then swaps and rebills in context.",
  "Slate #F4F6F8 · #0D1B2A · blue #2563EB — Geologica / Inter / Roboto Mono", "H14 S11 S08 S04 S07 S03 S16 S24 S21 S45", "Retool data views"),
 (42, "Method", "Calm method page: how each number is made, step by step.",
  "White · #1B2A41 · navy #233D8C — IBM Plex Serif / IBM Plex Sans / IBM Plex Mono", "H08 S03 S26 S09 S05 S23 S12 S31 S28 S35", "Stripe docs-grade clarity"),
 (43, "One Screen", "Short and complete: the whole story in one and a half screens.",
  "#F4F1EA · #1E1E1E · postal blue #00539F — Gantari / Gantari / DM Mono", "H01 S02 S03 S07 S13 S36", "Single-screen product pages"),
 (44, "Four Tabs", "The page follows the app's four tabs, each a polished product section.",
  "White · #18181B · #2563EB — Rethink Sans / Rethink Sans / Roboto Mono", "H12 S06 S08 S05 S09 S10 S11 S14 S15 S42 S39 S45", "Supabase tabbed dashboard"),
 (45, "Plain English", "Every term explained in plain words for owners, with product context.",
  "#FFFEF8 · #1A1A1A · #3F51B5 — Readex Pro / Readex Pro / Sometype Mono", "H10 S28 S02 S03 S07 S16 S30 S20 S29 S36", "Glossary-led clarity"),
 (46, "Verdict Gallery", "Every verdict and state shown as clean product frames with captions.",
  "#121212 · #FAFAFA · #9AA5FF — Karla / Karla / DM Mono", "H02 S09 S41 S15 S04 S12 S17 S38 S33 S35", "Retool wall of screens"),
 (47, "Sample Data Toggle", "Confident and lively, with a \"Sample data ON/OFF\" toggle that reveals labels.",
  "White · black · violet #5B2BE0 — Urbanist / Urbanist / Roboto Mono", "H04 S19 S13 S05 S18 S14 S01 S34 S37 S45", "Sentry marketing-mode toggle (tamed)"),
 (48, "Sticky Steps", "One long scroll with a sticky six-step indicator.",
  "#F5F7FA · #0B1220 · #3B5BDB — Inter Tight / Inter / JetBrains Mono", "H05 S04 S26 S06 S14 S24 S25 S27 S22 S39 S36", "Sticky step indicators"),
 (49, "Owner Dashboard", "Owner view: total $ impact, what's left to do, risk.",
  "#0E1116 · #E6EAF0 · #6EA8FE — Exo 2 / Inter / Fira Code", "H01 S30 S08 S11 S20 S05 S07 S12 S43 S44 S45", "Ops dashboards"),
 (50, "Quiet Clinical", "Accessibility-first, calm and large type.",
  "White · #1B1D21 · #3557C2 — Atkinson Hyperlegible Next / Atkinson Hyperlegible Next / Atkinson Hyperlegible Mono", "H14 S02 S23 S16 S12 S32 S21 S28 S40 S01 S35", "Clinical calm"),
]

ALL_S = [f"S{i:02d}" for i in range(1, 47)]
errs = []
rows = []
for num, name, concept, visual, lineup, borrowed in V:
    codes = lineup.split()
    hero, body = codes[0], codes[1:]
    full = ["NAV"] + codes + ["S46"]
    rows.append(dict(num=num, name=name, concept=concept, visual=visual, hero=hero,
                     body=body + ["S46"], lineup=full, borrowed=borrowed, built=num <= 40,
                     batch=1 if num <= 20 else (2 if num <= 40 else 3)))
    n = len(full)
    if not (8 <= n <= 16): errs.append(f"v{num:02d}: length {n}")
    if not hero.startswith("H") or any(c.startswith("H") for c in body): errs.append(f"v{num:02d}: hero")
    s = set(body) | {hero}
    if not s & {"S02", "S04", "S05"}: errs.append(f"v{num:02d}: no S02/S04/S05")
    if not s & {"S06", "S07", "H02", "H04", "S23"}: errs.append(f"v{num:02d}: no review/swap visual")
    if not s & {"S12", "S13", "S14", "S16"}: errs.append(f"v{num:02d}: no control section")
    if not s & {"S35", "S36", "S45"}: errs.append(f"v{num:02d}: no CTA block")
    if len(set(codes)) != len(codes): errs.append(f"v{num:02d}: duplicate code")

hc = Counter(r["hero"] for r in rows)
for h, c in hc.items():
    if c > 5: errs.append(f"{h} used {c}x")
first3 = Counter(tuple(r["lineup"][1:4]) for r in rows)
for k, c in first3.items():
    if c > 1: errs.append(f"first three repeated: {k}")
if len(set(tuple(r["lineup"]) for r in rows)) != len(rows): errs.append("duplicate lineup")
for a, b in zip(rows, rows[1:]):
    sa, sb = set(a["body"]), set(b["body"])
    share = len(sa & sb) / min(len(sa), len(sb))
    if share > 0.5: errs.append(f"v{a['num']:02d}/v{b['num']:02d} share {share:.0%}")
use = Counter(c for r in rows for c in r["body"])
for s in ALL_S:
    if use[s] < 2: errs.append(f"{s} used {use[s]}x")
skeleton = ["S01", "S02"]
for r in rows:
    if r["body"][:2] == skeleton: errs.append(f"v{r['num']:02d} resembles old skeleton")

print("hero use:", dict(sorted(hc.items())))
first20 = Counter(c for r in rows if r["built"] for c in r["body"])
print("unused in v01-v20:", [s for s in ALL_S if first20[s] == 0])
print("min section use across 50:", min(use[s] for s in ALL_S))
print("ERRORS:" if errs else "all lineup rules pass", *errs, sep="\n  ")

# Reference explorations extend the original 50-version plan without changing
# that plan's distribution rules. Keep them here so regeneration preserves them.
REFERENCES = [
    (51, "Mintlify", "An airy product-led page with an interactive sample workspace, safety rules and a calculator.",
     "White #FFFFFF · ink #0D0E12 · blue #2563EB — Inter / JetBrains Mono",
     "H01 S01 S08 S23 S16 S22 S20 S39 S35", "Mintlify: spacious type and a large product preview"),
    (52, "Interfere", "A clear review queue leads into three opportunities, the net comparison and an approval-to-verification workflow.",
     "White #FFFFFF · charcoal #202020 · soft grey #F7F7F6 — Inter / IBM Plex Mono",
     "H04 S02 S08 S07 S05 S16 S39 S45", "Interfere: centred promise, detailed app preview and a find / understand / act narrative"),
    (53, "Interfere Dark", "The Interfere layout in dark mode: the same centred hero, interactive review queue and pharmacist approval flow.",
     "Charcoal #101113 · soft white #F1F2F4 · slate #24272D — Inter / IBM Plex Mono",
     "H04 S02 S08 S07 S05 S16 S39 S45", "v52 Interfere: matching layout and interactions with a complete dark palette"),
    (54, "Zed", "A precise, light grid with a centred promise, three product pillars, a dark interactive workspace and an explanatory assistant.",
     "Cool white #FAFBFC · ink #202631 · blue #2457D6 — Inter / IBM Plex Mono",
     "H13 S08 S23 S07 S05 S42 S16 S39 S45", "Zed: fine grid framing, restrained typography, blue controls and a large product workspace"),
    (56, "Railway", "A night-sky hero around an interactive workspace, then a timeline of find, compare, approve, verify and safety sections.",
     "Purple-black #13111C · slate #1B2132 · violet #573E93 — IBM Plex Serif / Inter / IBM Plex Mono",
     "H04 S17 S08 S07 S14 S24 S16 S38 S03 S45", "Railway: illustrated hero panel, stage switcher under the app window, timeline rail, flip-board figures and boarding-style CTA"),
    (58, "Mixpanel", "A product-led pharmacy story: an interactive workspace, NDC comparisons, rejection next steps, audit context and approval-to-verification.",
     "White #FFFFFF · ink #191723 · purple #7856FF · lavender #EEEBFF — DM Sans / IBM Plex Mono",
     "H04 S17 S07 S10 S11 S42 S05 S16 S18 S39 S45", "Mixpanel: oversized centred type, five product selectors, purple product visuals, feature walkthroughs and a broad closing CTA"),
    (60, "Paddle", "Warm, editorial product page: a centred serif promise, stacked beige product cards for swaps, rejects and audit risk, a proof band of steps and sourced figures, an icon-grid of rules and a yellow CTA block.",
     "Warm off-white #F9F8F7 · beige #EBE7DF · ink #1C1A15 · yellow #FFD400 — Instrument Serif / Inter / system mono",
     "H13 S06 S10 S11 S05 S21 S12 S35", "Paddle: announcement bar, condensed-serif headlines, stacked product cards with bleeding app windows, big-number band, crosshair yellow CTA and dark three-column footer"),
    (59, "Glean Frame", "A framed, hairline-ruled page: an assistant hero on glassy art, numbered control cards, sourced figures, a tabbed review screen, role accordion and a bento of the four steps.",
     "White #FFFFFF · ink #111111 · blue #343CED · warm beige #F8F4F1 — Geist / Geist Mono",
     "H07 S17 S08 S12 S21 S23 S30 S05 S16 S45", "Glean: framed grid with hairlines, glass-art panels behind product cards, mono stat grid, tabbed industry panel, accordion stories, bento platform grid and dark institute band"),
    (61, "Net vs Purchase Price", "Answers purchase-price comparison at Rx entry (PrimeRx MARKET): purchase price is half the equation, so a formula hero, a both-halves toggle on one Rx and a fair comparison.",
     "Near-black #08090C · ink #F4F5F7 · blue #2F62F0 — Inter Tight / Inter / Geist Mono",
     "H03 S03 S18 S09 S07 S14 S16 S21 S39 S35", "Neon × bem: light-streak price bars, bottom-left headline, hairline column grid, numbered pipeline, net-breakdown panel, dot-matrix figure"),
    (62, "Buy Well, Bill Better", "Answers purchasing platforms (Pharmacy Marketplace): buying well is half of it, billing well is the other half; snap-right hero beside a generic PrimeRx window.",
     "White #FFFFFF · ink #121214 · electric blue #1C17FF — Instrument Sans / Inter / Fragment Mono",
     "H01 S30 S08 S22 S18 S05 S16 S20 S45", "Pinecone × Mintlify: halftone field, mono eyebrows, select-experience toggle, corner-bracket buttons, line waves behind a large product preview"),
    (63, "Catch It Today", "Answers after-the-fact reconciliation from uploaded files (RxDelta): catch it today, not in next month's report; before/after hero and a claim-lifecycle ruler.",
     "White #FFFFFF · ink #09090B · blue #004DFF · dark band #07080A — Inter Tight / Inter / Geist Mono",
     "H10 S02 S18 S31 S08 S10 S24 S16 S39 S35", "Clutch × Neon: framed column with hairline rails, two-tone centred headline, tiny severity bars, full-width tabs, one light-streak dark band"),
    (64, "Audit Headroom", "Complements audit-prep reports (category; BatchRx is druggai's pricing-API supplier): see each PBM's headroom while the swap is still waiting for approval.",
     "Near-black #101013 · cream #F2F1E8 · orange #FF7A0E (decoration only) — Host Grotesk / Fragment Mono",
     "H12 S11 S08 S07 S14 S12 S24 S40 S36", "Mistral × bem: CSS pixel stairs, split art cards, left list rail, sunset stripe, structured readout panels and mono chips"),
    (65, "Report to Decision", "Answers report-only audit tools (Pharmacy Audit Pro): from a report to a decision; one Rx shown in four states, then every state named.",
     "Lavender #F7F6FF / #DFDBFF · ink #122130 · violet #604AFF — Outfit / DM Sans / DM Mono",
     "H08 S01 S41 S15 S06 S11 S21 S29 S39 S45", "Spectrum × Pinecone: lavender hero block, heavy geometric headlines, huge violet numerals, selectable cards, navy band; mono eyebrows and hairline cell grids"),
    (66, "Side-by-Side to Verdict", "Answers vendor-price side-by-sides (SureCost): a side-by-side is a start, a verdict is the job; comparison hero ending in “Go with the swap”.",
     "Near-black #111216 / white · ink #0B0B0D · blue #2A62E0 — IBM Plex Serif italic / Inter / IBM Plex Mono",
     "H14 S09 S03 S26 S17 S07 S18 S16 S33 S35", "Zed × Clutch: dark grid hero with italic serif line and rising product window; light framed body, two-tone headlines, tiny-bar tables, tabs"),
    (67, "Keep PrimeRx", "Answers margin tools built into a different pharmacy system (PioneerRx): keep PrimeRx, add the margin work; problem-first hero, no switching.",
     "Warm white #F9F8F6 / lavender #EEEBFD · ink #151830 · indigo #5B47F5 — Plus Jakarta Sans / DM Sans / Geist Mono",
     "H06 S22 S29 S33 S05 S08 S32 S12 S39 S36", "Mintlify × Spectrum: dark hero with luminous line waves and rising window; lavender sections, selectable sector cards, big numerals, arrow-square buttons"),
    (68, "Close the Loop", "Answers reject-fixing tools that stop at a suggestion (PharmaFlow): a suggestion is half the loop; run-log hero, Claims Queue, clickable gate.",
     "Navy #0B0E14 / white · blue #2457F5 — Inter Tight / Inter / Geist Mono",
     "H05 S10 S27 S14 S24 S04 S41 S13 S39 S45", "bem × Clutch: dark hero with dot-matrix column and hairline grid, numbered pipeline with blue decision card; light framed tables and approach row"),
    (69, "Watch, Stop, Check", "Answers screen-reading claim agents (Bicentra): the same screen automation pointed at margin, with guardrails you can watch, stop and check.",
     "Cream #FBF8F1 · ink #17150F · blue #1D4FD7 · orange pixels (decoration only) — Inter Tight / IBM Plex Serif italic / IBM Plex Mono",
     "H04 S14 S25 S24 S15 S12 S16 S42 S40 S35", "Mistral × Zed: light Mistral palette, CSS pixel stairs and sunset stripe; Zed rails, fine-grid stage, italic serif accents, editor-like windows"),
    (70, "Margin, You Decide", "Answers screen-reading agents for front-office work (TJM Labs): not more agents, more margin with you deciding; question hero that switches the preview.",
     "Black #050507 / lavender #E4E0FF · ink #121A2B · indigo #5B45F5 — Plus Jakarta Sans / Inter / Geist Mono",
     "H07 S08 S42 S30 S12 S13 S21 S20 S34 S45", "Spectrum × Neon: black light-streak hero, white grotesk headline; heavy friendly section heads, lavender bands, large numerals, role cards"),
]
for num, name, concept, visual, lineup, borrowed in REFERENCES:
    codes = lineup.split()
    rows.append(dict(num=num, name=name, concept=concept, visual=visual,
                     hero=codes[0], body=codes[1:] + ["S46"],
                     lineup=["NAV"] + codes + ["S46"], borrowed=borrowed,
                     built=True, batch=4))

# Keep the original plan above for its historical distribution checks, but
# exclude discarded explorations from generated navigation and documentation.
REMOVED_VERSIONS = set(range(1, 20)) - {2}
rows = [row for row in rows if row["num"] not in REMOVED_VERSIONS]

# v01 is the default dark-mode Zed reference version, placed first in navigation.
_v01_codes = "H13 S08 S23 S07 S05 S42 S16 S39 S45".split()
rows.insert(0, dict(
    num=1,
    name="Zed Dark",
    concept="Dark-mode counterpart of Zed: obsidian architectural grid, interactive dark workspace with row-linked Assistant, live approval verification and Emergency Stop preview.",
    visual="Obsidian #0B0D11 · ink #EEF2F7 · blue #3B82F6 — Inter / IBM Plex Mono",
    hero=_v01_codes[0],
    body=_v01_codes[1:] + ["S46"],
    lineup=["NAV"] + _v01_codes + ["S46"],
    borrowed="v54 Zed: dark obsidian canvas, unified dark UI-kit windows, row-linked Assistant and live Emergency Stop demo",
    built=True,
    batch=4,
))

out = sys.argv[1] if len(sys.argv) > 1 else None
if out and not errs:
    json.dump(rows, open(f"{out}/lineups.json", "w"), indent=1, ensure_ascii=False)
    L = ["# druggai landing versions: lineup table", "",
         "_Batch 1: v02 and v20 retained. Batch 2: v21–v40, professional direction using the shared app UI kit (`ui-kit.html`). Batch 3: v41–v50, planned._", "",
         "Batch 4: v51–v54 are built reference explorations. The distribution rules below apply to the original v01–v50 plan.", "",
         "Codes refer to the section menu in brief §1.4. Every lineup starts with NAV and ends with S46 (footer).", "",
         "Rule check (brief §1.5): all pass. Each hero H01–H14 used ≤5 times; no two versions share the first three sections after the nav; consecutive versions share ≤50% of body sections; every section S01–S46 is used at least twice across the 50; none follows the old Figma skeleton.", "",
         "| # | Name | One-line concept | Visual direction (palette + type) | Section lineup | Borrowed from | Status |",
         "|---|---|---|---|---|---|---|"]
    for r in rows:
        L.append(f"| v{r['num']:02d} | {r['name']} | {r['concept']} | {r['visual']} | {' › '.join(r['lineup'])} | {r['borrowed']} | {('batch ' + str(r['batch'])) + (' · built' if r['built'] else ' · planned')} |")
    L += ["", "## Hero use", "", ", ".join(f"{h}: {c}" for h, c in sorted(hc.items())), "",
          "## Section use across all 50", "", ", ".join(f"{s}: {use[s]}" for s in ALL_S), ""]
    open(f"{out}/lineups.md", "w").write("\n".join(L))
    print("wrote lineups.md / lineups.json")
