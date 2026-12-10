#!/usr/bin/env python3
"""Static checks for druggai landing pages against build-spec.md.
Usage: python3 -I check.py v01.html [v02.html ...]   (run from the landing folder or pass paths)"""
import json, re, sys, os
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
PLAN = {f"v{r['num']:02d}": r for r in json.load(open(os.path.join(HERE, "lineups.json")))}

FORBIDDEN = [
    r"HIPAA[- ]compliant", r"HIPAA[- ]certified", r"\bBAA\b", r"SOC ?2", r"HITRUST", r"zero errors",
    r"BatchRx", r"RxDelta", r"Pharmacy Audit Pro", r"RxDefense", r"PharmaFlow", r"PillPilot", r"Datascan",
    r"Bicentra", r"TJM", r"PAAS", r"Inmar", r"SureCost", r"ScriptServe", r"Pharmacy Marketplace", r"Datarithm",
    r"Amplicare", r"Express Scripts", r"Caremark", r"OptumRx", r"20\.9", r"\b44%", r"testimonial",
    r"trusted by", r"cdn\.tailwindcss",
]
TRADEMARK = "PrimeRx, McKesson and KeySource are trademarks of their respective owners. druggai is not affiliated with or endorsed by them."


class P(HTMLParser):
    def __init__(self):
        super().__init__()
        self.sections, self.h1, self.imgs, self.ids = [], 0, 0, []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "data-section" in a: self.sections.append(a["data-section"])
        if tag == "h1": self.h1 += 1
        if tag == "img": self.imgs += 1
        if "id" in a: self.ids.append(a["id"])


def check(path):
    name = os.path.basename(path)[:3]
    html = open(path, encoding="utf-8").read()
    text = re.sub(r"<!--.*?-->", " ", html, flags=re.S)
    p = P(); p.feed(html)
    errs, warns = [], []
    plan = PLAN.get(name)
    if plan:
        want = plan["lineup"]
        if p.sections != want:
            errs.append(f"data-section order {p.sections} != plan {want}")
    if p.h1 != 1: errs.append(f"{p.h1} <h1> elements")
    if p.imgs: errs.append(f"{p.imgs} <img> tags (draw mocks in HTML/SVG)")
    dup = {i for i in p.ids if p.ids.count(i) > 1}
    if dup: errs.append(f"duplicate ids {sorted(dup)}")
    for pat in FORBIDDEN:
        m = re.search(pat, text, re.I)
        if m: errs.append(f"forbidden text: {m.group(0)!r}")
    if TRADEMARK not in re.sub(r"\s+", " ", text): errs.append("footer trademark line missing or altered")
    if "CONFIRM: third-party names" not in html: errs.append("missing third-party-names CONFIRM comment")
    if "CONFIRM: trademark line" not in html: errs.append("missing trademark-line CONFIRM comment")
    # every dry-run mention needs a CONFIRM comment shortly before it
    for m in re.finditer(r"dry run|dry-run", text, re.I):
        pass
    dry_total = len(re.findall(r"free dry run", text, re.I))
    dry_conf = len(re.findall(r"CONFIRM: \"Free dry run", html))
    if dry_total and dry_conf == 0: errs.append("dry-run offer used without CONFIRM comment")
    elif dry_total > dry_conf: warns.append(f"{dry_total} 'free dry run' mentions, {dry_conf} CONFIRM comments")
    if re.search(r"HIPAA-minded", text) and "CONFIRM: \"HIPAA-minded\"" not in html:
        errs.append("HIPAA-minded used without CONFIRM comment")
    if not re.search(r"Net\s*=\s*Payer pays\s*(−|&minus;|&#8722;)\s*Cheapest cost", text):
        errs.append("formula 'Net = Payer pays − Cheapest cost' not found as text (use the real minus sign)")
    if not re.search(r"sample data", text, re.I): errs.append("no 'Sample data' label")
    if "prefers-reduced-motion" not in html: errs.append("no prefers-reduced-motion handling")
    if "tabular-nums" not in html: errs.append("no tabular-nums")
    if "focus-visible" not in html: warns.append("no :focus-visible styles")
    for m in re.finditer(r"border-radius\s*:\s*([^;}\"]+)", html):
        for v in re.findall(r"([\d.]+)(px|rem|em|%)", m.group(1)):
            n, u = float(v[0]), v[1]
            px = n * 16 if u in ("rem", "em") else (999 if u == "%" and n > 0 else n)
            if px > 4 and not (u == "%" and n == 50):
                errs.append(f"border-radius too large: {m.group(0).strip()}"); break
        else:
            continue
    if re.search(r"border-radius\s*:\s*50%", html): warns.append("border-radius 50% used (ok only for status dots / keycap details)")
    for label in ["Approve & Swap", "Looking up…", "Sync PrimeRx Claims"]:
        if label not in text and label.replace("&", "&amp;") not in text:
            warns.append(f"label not found: {label}")
    if "Windows 11" not in text: warns.append("'Windows 11' not mentioned (Q1)")
    for word, q in [("Claims Queue|reject", "Q2 rejects"), ("Aberrant|audit", "Q2 audit risk"),
                    ("reopen", "Q5 reopen & check"), ("DAW 1", "Q6 DAW 1–9"), ("controlled", "Q6 controlled"),
                    ("Emergency Stop", "Q6 Emergency Stop"), ("cannot approve|can't approve|can’t approve", "Q4 assistant can't approve")]:
        if not re.search(word, text, re.I): warns.append(f"maybe missing: {q}")
    # ---- batch 2 (v21+): professional bar, build-spec.md section E ----
    num = int(name[1:3]) if re.match(r"v\d\d", name) else 0
    if num >= 21:
        if "dg-kit:start" not in html or "dg-kit:end" not in html:
            errs.append("UI kit CSS not copied in (dg-kit:start … dg-kit:end from ui-kit.html)")
        if "dg-win" not in html and "dg-card" not in html:
            errs.append("no UI-kit product mock used (dg-win / dg-card)")
        fams = {f for f in re.findall(r"family=([A-Za-z0-9+]+)", html)}
        if len(fams) > 3: errs.append(f"{len(fams)} Google font families (E2 allows 3)")
        own = re.sub(r"/\* dg-kit:start.*?dg-kit:end[^*]*\*/", "", html, flags=re.S)
        up = len(re.findall(r"text-transform\s*:\s*uppercase", own))
        if up > 3: warns.append(f"{up} uppercase rules outside the kit (E2: one eyebrow style)")
        if re.search(r"border(?:-(?:top|right|bottom|left|block|inline)(?:-(?:start|end))?)?(?:-width)?\s*:\s*(?:[2-9]|\d\d)px", own): warns.append("border of 2px or more outside the kit (E8)")
        if re.search(r"marquee|ticker", own, re.I): errs.append("marquee/ticker (E8)")
        for pat in [r"\bExhibit\b", r"\bLemma\b", "§", r"\bScene\b", r"\bChapter \d", r"\bMemorandum\b"]:
            m = re.search(pat, text)
            if m: errs.append(f"theatrical label {m.group(0)!r} (E6)")
    ext = set(re.findall(r"(?:src|href)=\"(https?://[^\"]+)\"", html))
    bad = [u for u in ext if not re.match(r"https://fonts\.(googleapis|gstatic)\.com", u)
           and not re.match(r"https://(ncpa\.org|www\.cardinalhealth\.com|www\.cms\.gov)/", u)]
    if bad: errs.append(f"unexpected external URLs: {bad}")
    return errs, warns


if __name__ == "__main__":
    bad = 0
    for f in sys.argv[1:]:
        e, w = check(f)
        print(f"{os.path.basename(f)}: {'OK' if not e else 'FAIL'}" + (f" ({len(w)} warnings)" if w else ""))
        for x in e: print("   ERROR", x)
        for x in w: print("   warn ", x)
        bad += bool(e)
    sys.exit(1 if bad else 0)
