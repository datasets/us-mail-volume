"""Build data/*.csv from the USPS files in archive/.
    python3 scripts/build.py        (standard library; needs pdftotext from poppler)

  data/us-mail-history.csv  USPS Historian, "Pieces of Mail Handled, Number of Post Offices, Income, and
                            Expenses Since 1789" (PDF, February 2021): one row per year, 1789-2020
  data/us-mail-recent.csv   USPS "Postal Facts" table: revenue and volume by mail class, 2016-2025
                            (billions, rounded to 0.1 by USPS)
  data/us-mail-volume.csv   one series of pieces of mail per year, 1789-2025: the Historian's figures to
                            2020, then Postal Facts' mail volume for 2021-2025
Each Historian line has four numbers (pieces, post offices, income, expenses) or three (no pieces count).
The build stops if a line has another count, a year is missing or repeated, or the two sources disagree
by more than 0.1 billion pieces on an overlapping year.
"""
import csv, html, pathlib, re, subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent
A = ROOT / "archive"


def fail(msg):
    raise SystemExit(f"build: {msg}")


text = subprocess.run(["pdftotext", "-layout", str(A / "pieces-of-mail-since-1789.pdf"), "-"], capture_output=True, text=True, check=True).stdout
hist = {}
for line in text.splitlines():
    m = re.match(r"\s*(1[789]\d\d|20\d\d)\s+(.*)$", line)
    if not m:
        continue
    nums = [t.replace(",", "") for t in m[2].replace("$", " ").split()]
    if not all(re.fullmatch(r"\d+", t) for t in nums) or len(nums) not in (3, 4):
        fail(f"unexpected line: {line.strip()}")
    y = int(m[1])
    if y in hist:
        fail(f"repeated year {y}")
    pieces = nums[0] if len(nums) == 4 else ""
    hist[y] = {"year": y, "pieces_of_mail": pieces, "post_offices": nums[-3], "income_usd": nums[-2], "expenses_usd": nums[-1],
               "note": "income and expenses for three months only" if y == 1789 else ""}
if sorted(hist) != list(range(1789, 2021)):
    fail(f"Historian years {min(hist)}-{max(hist)}, {len(hist)} rows")

page = (A / "table-facts.html").read_text(encoding="utf-8", errors="replace")
table = re.findall(r"<table.*?</table>", page, re.S)[0]
cells = [[html.unescape(re.sub(r"<[^>]+>", "", c)).strip() for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", r, re.S)] for r in re.findall(r"<tr.*?</tr>", table, re.S)]
years = [int(y) for y in cells[0][1:]]
LABELS = {"Annual operating revenue": "operating_revenue_billion_usd", "Mail volume": "mail_volume_billion", "First-Class Mail volume": "first_class_billion",
          "Shipping/Package volume***": "shipping_packages_billion", "Marketing mail volume": "marketing_mail_billion"}
recent = {y: {"year": y} for y in years}
for row in cells[1:]:
    col = LABELS.get(row[0])
    if not col:
        continue
    for y, v in zip(years, row[1:]):
        m = re.fullmatch(r"\$?([\d.]+) B", v)
        if not m:
            fail(f"Postal Facts {row[0]} {y}: {v!r}")
        recent[y][col] = m[1]
for y in recent:
    if set(recent[y]) != {"year", *LABELS.values()}:
        fail(f"Postal Facts {y}: missing a row")
for y in set(recent) & set(hist):
    if hist[y]["pieces_of_mail"] and abs(int(hist[y]["pieces_of_mail"]) / 1e9 - float(recent[y]["mail_volume_billion"])) > 0.11:
        fail(f"{y}: Historian {hist[y]['pieces_of_mail']} vs Postal Facts {recent[y]['mail_volume_billion']} billion")

combined = [{"year": y, "pieces_of_mail": int(r["pieces_of_mail"]), "source": "USPS Historian"} for y, r in sorted(hist.items()) if r["pieces_of_mail"]]
combined += [{"year": y, "pieces_of_mail": round(float(recent[y]["mail_volume_billion"]) * 1e9), "source": "USPS Postal Facts (rounded to 0.1 billion)"}
             for y in sorted(recent) if y > 2020]


def write(name, rows):
    with open(ROOT / "data" / name, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"data/{name}: {len(rows)} rows")


write("us-mail-history.csv", [hist[y] for y in sorted(hist)])
write("us-mail-recent.csv", [recent[y] for y in sorted(recent)])
write("us-mail-volume.csv", combined)
