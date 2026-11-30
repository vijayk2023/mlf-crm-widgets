"""P14 duplicate-contact report (read-only, offline).

Input : a Zoho Contacts export (.zip as downloaded, or the .csv inside it), "All Fields" or a view
        holding at least Record Id, a name, Email and Lifetime Giving Total.
Output: data/duplicates_review.xlsx (git-ignored: holds personal data).

Groups Contacts by email (Email and Secondary Email, lower-cased, trimmed) and classifies each group
of 2+ Contacts:
  A  no-gift + donor   - a Contact with no giving shares the email with a donor (the P14 case)
  B  split giving      - 2+ Contacts with giving share an email (history split across records)
  C  no gifts          - nobody in the group has giving (low priority)
A "shared mailbox?" flag marks groups whose Contacts have different last names (often a household,
company or team inbox rather than one person).

Run: python -I scripts/duplicate_report.py <export.zip|export.csv>
"""
import csv
import io
import sys
import zipfile
from collections import defaultdict
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter

HERE = Path(__file__).resolve().parent.parent
OUT = HERE / "data" / "duplicates_review.xlsx"

# header aliases (Zoho uses field labels in exports; labels can change)
COLS = {
    "id": ["Record Id", "Contact Id", "Id"],
    "first": ["First Name"],
    "last": ["Last Name"],
    "full": ["Full Name", "Contact Name"],
    "email": ["Email"],
    "email2": ["Secondary Email"],
    "life": ["Lifetime Giving Total", "Lifetime Giving"],
    "soft": ["Soft Credit Total"],
    "last_gift": ["Last Donation Date"],
    "first_gift": ["First Donation Date"],
    "etap": ["eTapestry contact ID", "eTapestry Contact ID", "eTapestry  contact ID"],
    "account": ["Account Name"],
    "owner": ["Contact Owner", "Owner"],
    "created": ["Created Time"],
}


def read_rows(path: Path):
    if path.suffix.lower() == ".zip":
        with zipfile.ZipFile(path) as z:
            names = [n for n in z.namelist() if n.lower().endswith(".csv")]
            if not names:
                sys.exit("No .csv inside the zip (export as CSV, not XLSX).")
            raw = z.read(names[0])
    else:
        raw = path.read_bytes()
    text = raw.decode("utf-8-sig", errors="replace")
    return list(csv.DictReader(io.StringIO(text)))


def pick(header, key):
    norm = {h.strip().lower(): h for h in header}
    for alias in COLS[key]:
        if alias.lower() in norm:
            return norm[alias.lower()]
    return None


def money(v):
    try:
        return float(str(v).replace(",", "").replace("£", "").strip() or 0)
    except ValueError:
        return 0.0


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    rows = read_rows(Path(sys.argv[1]))
    if not rows:
        sys.exit("Export is empty.")
    header = list(rows[0].keys())
    col = {k: pick(header, k) for k in COLS}
    missing = [k for k in ("id", "email", "life") if not col[k]]
    if missing:
        sys.exit(f"Missing columns {missing}. Headers seen: {header[:40]}")

    def g(r, k):
        c = col[k]
        return (r.get(c) or "").strip() if c else ""

    contacts = []
    for r in rows:
        rid = g(r, "id").replace("zcrm_", "")
        name = g(r, "full") or " ".join(x for x in (g(r, "first"), g(r, "last")) if x)
        c = {
            "id": rid, "name": name, "last": g(r, "last") or (name.split()[-1] if name else ""),
            "email": g(r, "email"), "email2": g(r, "email2"),
            "life": money(g(r, "life")), "soft": money(g(r, "soft")),
            "last_gift": g(r, "last_gift"), "first_gift": g(r, "first_gift"),
            "etap": g(r, "etap"), "account": g(r, "account"), "owner": g(r, "owner"),
            "created": g(r, "created"),
        }
        c["donor"] = c["life"] > 0 or c["soft"] > 0 or bool(c["last_gift"])
        contacts.append(c)

    by_email = defaultdict(dict)  # email -> {id: contact}
    for c in contacts:
        for e in (c["email"], c["email2"]):
            e = e.strip().lower()
            if e and "@" in e:
                by_email[e][c["id"]] = c

    groups = []
    for e, members in by_email.items():
        if len(members) < 2:
            continue
        ms = sorted(members.values(), key=lambda c: (-c["life"] - c["soft"], c["name"]))
        donors = [m for m in ms if m["donor"]]
        if donors and len(donors) < len(ms):
            cls = "A no-gift + donor"
        elif len(donors) >= 2:
            cls = "B split giving"
        else:
            cls = "C no gifts"
        lasts = {m["last"].strip().lower() for m in ms if m["last"]}
        shared = "yes" if len(lasts) > 1 else ""
        groups.append((cls, e, shared, ms))
    groups.sort(key=lambda g_: (g_[0], g_[2], -sum(m["life"] + m["soft"] for m in g_[3])))

    OUT.parent.mkdir(exist_ok=True)
    wb = Workbook()
    ws = wb.active
    ws.title = "Summary"
    counts = defaultdict(lambda: [0, 0, 0])
    for cls, _, shared, ms in groups:
        counts[cls][0] += 1
        counts[cls][1] += len(ms)
        counts[cls][2] += 1 if shared else 0
    ws.append(["P14 duplicate-contact report", f"source: {Path(sys.argv[1]).name}"])
    ws.append(["Contacts in export", len(contacts)])
    ws.append(["Contacts with an email", sum(1 for c in contacts if c["email"] or c["email2"])])
    ws.append([])
    ws.append(["Class", "Email groups", "Contacts", "of which shared mailbox?"])
    for cls in sorted(counts):
        ws.append([cls, *counts[cls]])
    ws.append([])
    ws.append(["A = the P14 case: likely the same person; merge the no-gift record into the donor (keep the donor's Record Id)."])
    ws.append(["B = giving split across records: merge, then the nightly refresh recalculates the survivor."])
    ws.append(["Shared mailbox? = different last names: check before merging (household, company or team inbox)."])
    ws["A1"].font = Font(bold=True, size=13)

    d = wb.create_sheet("Groups")
    head = ["Group", "Class", "Email", "Shared mailbox?", "Record Id", "Name", "Lifetime Giving",
            "Soft Credit Total", "First gift", "Last gift", "eTapestry ID", "Account", "Owner",
            "Created", "Suggested action"]
    d.append(head)
    fills = [PatternFill("solid", fgColor="F2F2F2"), PatternFill("solid", fgColor="FFFFFF")]
    for n, (cls, e, shared, ms) in enumerate(groups, 1):
        for m in ms:
            if cls.startswith("A"):
                act = "keep (donor)" if m["donor"] else "merge into donor?"
            elif cls.startswith("B"):
                act = "merge? (giving split)"
            else:
                act = "low priority"
            d.append([n, cls, e, shared, m["id"], m["name"], m["life"], m["soft"], m["first_gift"],
                      m["last_gift"], m["etap"], m["account"], m["owner"], m["created"], act])
            for cell in d[d.max_row]:
                cell.fill = fills[n % 2]
    for c in d[1]:
        c.font = Font(bold=True)
    d.freeze_panes = "A2"
    d.auto_filter.ref = d.dimensions
    for i, w in enumerate([7, 18, 34, 10, 20, 28, 12, 12, 11, 11, 11, 24, 18, 18, 20], 1):
        d.column_dimensions[get_column_letter(i)].width = w
    for r in range(2, d.max_row + 1):
        d.cell(r, 5).number_format = "@"
        d.cell(r, 7).number_format = d.cell(r, 8).number_format = "£#,##0.00"
    wb.save(OUT)

    print(f"Contacts: {len(contacts)}; email groups with 2+ Contacts: {len(groups)}")
    for cls in sorted(counts):
        g_, c_, s_ = counts[cls]
        print(f"  {cls}: {g_} groups, {c_} Contacts, {s_} shared mailbox?")
    print(f"Written: {OUT}")


if __name__ == "__main__":
    main()
