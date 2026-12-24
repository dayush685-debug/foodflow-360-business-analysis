"""Read-only quality check of the whole repository. Prints actual results and exits 1 if anything fails.

Usage: python -I check_repository.py "<repository root>"      (standard library only)

Checks: inventory, links and anchors, cited IDs, CSV shape, story/criterion/test/UAT links, RTM v3.0,
KPI arithmetic, values that must agree across documents, wrong-claim phrases, PDFs, secrets, private notes.
It cannot judge whether a link is *meaningful*; that needs a person reading both ends.
"""
import collections, csv, pathlib, re, subprocess, sys
ROOT = pathlib.Path(sys.argv[1]).resolve(); fails = []
def check(name, bad, detail=""):
    bad = list(bad) if not isinstance(bad, (list, int)) else bad; n = bad if isinstance(bad, int) else len(bad)
    print(f"{'PASS' if not n else 'FAIL'}  {name}{'  ' + detail if detail else ''}")
    if n: fails.append(name); print("      ", bad if isinstance(bad, int) else bad[:12])
files = [ROOT / p for p in subprocess.run(["git", "-C", str(ROOT), "ls-files", "-co", "--exclude-standard", "-z"], capture_output=True, text=True).stdout.split("\0") if p]
files = [f for f in files if f.exists()]
rel = lambda p: p.relative_to(ROOT).as_posix()
text = {rel(f): f.read_text(encoding="utf-8") for f in files if f.suffix in (".md", ".csv", ".html", ".py", ".js", ".sql")}
md = {k: v for k, v in text.items() if k.endswith(".md")}
doc = lambda pat: next(v for k, v in text.items() if re.search(pat, k))
rows = lambda pat: list(csv.DictReader(open(ROOT / next(k for k in text if re.search(pat, k)), encoding="utf-8-sig", newline="")))
kinds = collections.Counter(f.suffix or f.name for f in files); print("INFO  files:", len(files), dict(kinds))
check("no empty files", [rel(f) for f in files if f.stat().st_size == 0])

def slug(h):
    h = re.sub(r"\[([^]]*)\]\([^)]*\)", r"\1", re.sub(r"[*`]", "", h.strip().lower()))
    return re.sub(r" ", "-", re.sub(r"[^\w\- ]", "", h))
links, broken = 0, []
for f, t in md.items():
    for tgt in re.findall(r"\]\(([^)\s]+)\)", t):
        if tgt.startswith(("http", "mailto")): continue
        links += 1; p, _, a = tgt.partition("#"); full = (ROOT / f).parent / p if p else ROOT / f
        if not full.exists(): broken.append(f"{f} -> {tgt}"); continue
        if a and full.suffix == ".md" and a not in {slug(x) for x in re.findall(r"^#+ (.*)$", full.read_text(encoding="utf-8"), re.M)}: broken.append(f"{f} -> {tgt}")
check("internal links and anchors", broken, f"{links} checked")

sets = {"BRU": (r"\bBRU-\d\d\b", doc(r"FF-BRC-001")), "FR": (r"(?<!N)FR-(?:CUS|RES|RID|DSP|ADM|INT)-\d\d", doc(r"FF-FRD-001")), "US": (r"(?<!X-)\bUS-\d{3}\b", doc(r"FF-US-001_")),
        "AC": (r"(?<!X-)\bAC-\d{3}-\d\d\b", doc(r"FF-AC-001")), "NFR": (r"NFR-[A-Z]+-\d\d", doc(r"FF-NFRD-001"))}
for n, (pat, src) in sets.items():
    known = set(re.findall(pat, src)); check(f"cited {n} IDs exist", sorted({f"{f}: {x}" for f, t in md.items() for x in set(re.findall(pat, t)) - known}), f"{len(known)} defined")
names = " ".join(rel(f) for f in files); cited = {i for t in md.values() for i in re.findall(r"\bFF-[A-Z]+(?:-REVIEW|-AUDIT|-RELEASE|-DOCUMENT-CONSISTENCY|-ISSUE-REGISTER|-REFINEMENT|-BA-REVIEW|-QUALITY-REPORT)*-\d{3}[A-Z]?\b", t)}
check("cited document IDs have a file", sorted(i for i in cited if i not in names and i not in ("FF-UAT-001", "FF-CLOSURE-001", "FF-INTERVIEW-DEFENCE-001")), f"{len(cited)} cited")
bad = []
for k in (k for k in text if k.endswith(".csv")):
    r = list(csv.reader(open(ROOT / k, encoding="utf-8-sig", newline="")))
    if len({len(x) for x in r if len(x) > 1}) != 1 or any(len(x) == 1 for x in r[1:]): bad.append(k)   # a one-cell banner is allowed in row 1
check("CSV files have consistent columns", bad)

tc, uat, rtt, rtm = rows(r"FF-TC-001.*csv"), rows(r"FF-UATC-001.*csv"), rows(r"FF-RTT-001.*csv"), rows(r"12_Closure/FF-RTM-001.*csv")
stories = {m[0]: m[1] for m in re.findall(r"^\| (US-\d{3}) \|.*?\| (Must|Should|Could) \|", doc(r"FF-US-001_"), re.M)}
must = {s for s, p in stories.items() if p == "Must"}; acs = doc(r"FF-AC-001")
check("every story has acceptance criteria or a recorded reason", [s for s in stories if f"**{s} " not in acs], f"{len(stories)} stories")
tested = {u for r in tc for u in re.findall(r"US-\d{3}", r["Requirement ID"])}; check("Must stories have a system test", sorted(must - tested), f"{len(must & tested)}/{len(must)}")
check("Must criteria (Gate 8 baseline) have a test", [r["Acceptance criterion"] for r in rtt if r["MoSCoW"] == "Must" and not r["Test cases"].startswith("TC")], f"{sum(r['MoSCoW']=='Must' for r in rtt)} criteria")
check("every test cites a requirement", [r["Test Case ID"] for r in tc if not re.search(r"US-|BRU-|NFR|RCD-", r["Requirement ID"])], f"{len(tc)} tests")
check("every UAT case cites a requirement", [r["UAT Case ID"] for r in uat if not re.search(r"BR-\d\d|US-\d{3}|KPI", r["Requirement refs"])], f"{len(uat)} cases")
check("RTM v3.0 has no TBD and every R1.0 row has a test", [r["FR"] for r in rtm if "TBD" in str(r) or (r["Release"] == "R1.0" and r["System Tests"] == "–")], f"{len(rtm)} rows")
frs = set(re.findall(sets["FR"][0], doc(r"FF-FRD-001"))); check("every FR appears in the RTM", sorted(frs - {r["FR"] for r in rtm}), f"{len(frs)} FRs")
brs = {f"BR-{i:02d}" for i in range(1, 32)}; brd = doc(r"FF-BRD-001_"); check("BRD, register and RTM share the same BRs", [b for b in brs if b not in brd or b not in doc(r"FF-BRR-001") or b not in {r["BR"] for r in rtm}], "31 BRs")
rules = set(re.findall(r"BRU-\d\d", doc(r"FF-BRC-001"))); check("BRD covers every catalogued rule", sorted(rules - set(re.findall(r"BRU-\d\d", brd))), f"{len(rules)} rules")

k = doc(r"FF-KPI-001"); tot = re.search(r"\| \*\*Total\*\* \| \*\*(\d+)\*\* \| \*\*(\d+)\*\* \| \*\*(\d+)\*\* \| \*\*(\d+)\*\* \| \*\*(\d+)\*\* \(([\d /]+)\) \| \*\*(\d+)\*\*", k)
s, placed, pre, cod, canc, causes, deliv = tot.groups(); placed, pre, cod, canc, deliv = map(int, (placed, pre, cod, canc, deliv))
check("KPI data reconciles", [x for x, ok in {"prepaid+COD": pre + cod == placed, "delivered+cancelled": deliv + canc == placed, "causes": sum(map(int, causes.split("/"))) == canc, "payments": f"{pre} of" in k}.items() if not ok])
obj = doc(r"FF-OBJ-001"); same = {"KPI-05 starts at search": "dispatch search started" in obj and "search start → rider accepts" in brd, "KPI-07 target": all("≥ 94" in x for x in (obj, brd, k)),
  "grace-period cost": "**Yes** *(v1.1, D-16)*" in brd, "location interval": "AC-016-01" in doc(r"FF-NFRD-001"), "support channel": "chat or call" not in doc(r"FF-BUM-001"), "margin": "≈ 5.50" in obj and "₹5.50" in brd and "₹5.50" in doc(r"FF-RISK-001")}
check("values agree across documents", [x for x, ok in same.items() if not ok], f"{len(same)} checked")
live = {f: t for f, t in md.items() if not re.search(r"FF-(DEEP|FINAL|QUALITY|TRACEABILITY-AUDIT|CROSS|PORTFOLIO-REF|SENIOR)", f)}
phr = r"written by me|scripts I wrote|my own work|my real work|just finished a 12-week|Project Mentor|added at Gate 6\.|asked a practising BA|APNs|iOS 16|\| Pending \|"
check("withdrawn claims are gone", sorted({f"{f}: {m}" for f, t in live.items() for m in re.findall(phr, t) if '"All my own work"' not in t or m != "my own work"}))
src = ["FF-PORT-001", "FF-PORT-002", "FF-PORT-003", "FF-PORT-004_", "FF-PORT-005", "FF-PORT-006", "FF-MENTOR-REVIEW-001", "FoodFlow_360"]
check("a PDF exists for each portfolio document", [x for x in src if not any(x in rel(f) and f.suffix == ".pdf" for f in files)], f"{kinds['.pdf']} PDFs")
sec = r"ghp_[A-Za-z0-9]{20,}|github_pat_|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY|sk-[A-Za-z0-9]{20,}|xox[bp]-|(?i:password\s*[:=]\s*['\"][^'\"]+)|[A-Z]:\\\\Users|/home/[a-z]+/"
check("no secrets or local paths", sorted({f"{f}: {m[:40]}" for f, t in text.items() if "check_repository" not in f for m in re.findall(sec, t)}))
mail = {f"{f}: {m}" for f, t in text.items() for m in re.findall(r"[\w.+-]+@[\w-]+\.\w+", t)}; print("INFO  email addresses in files:", sorted(mail) or "none")
check("private notes are not in the file list", [rel(f) for f in files if "_private" in f.parts])
check("licence is CC BY 4.0", 0 if "Attribution 4.0 International" in (ROOT / "LICENSE").read_text(encoding="utf-8") else 1)
print(f"\nRESULT: {'all checks passed' if not fails else str(len(fails)) + ' failed: ' + ', '.join(fails)}"); sys.exit(bool(fails))
