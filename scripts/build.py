"""Build data/ipos-per-year.csv from Tables 1, 1a and 4 of Ritter's IPO statistics (archive/IPO-Statistics.txt)."""
import csv, os, re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
TXT = open(os.path.join(ROOT, "archive", "IPO-Statistics.txt"), encoding="utf-8").read()


BODY = TXT.index("Table 24: Long-run Returns for Dual Class") + 60  # skip the contents list


def table(start, end):
    """Text from the first `start` after the contents list up to the next `end`."""
    i = TXT.index(start, BODY)
    return TXT[i:TXT.index(end, i + len(start))]


B = r"\$([\d,.]+) billion"
P = r"(-?[\d.]+)%"
rows = {}
t1 = table("Table 1: Mean First-day Returns and Money Left", "Table 1a (")
for m in re.finditer(rf"^\s+(\d{{4}})\s+([\d,]+)\s+{P}\s+{P}\s+{P}\s+{B}\s+{B}\s*$", t1, re.M):
    y = int(m[1])
    rows[y] = {"year": y, "ipos": int(m[2].replace(",", "")), "mean_first_day_return": m[3], "proceeds_weighted_first_day_return": m[4],
               "median_first_day_return": m[5], "money_left_on_table_bn": m[6].replace(",", ""), "proceeds_bn": m[7].replace(",", "")}
t1a = table("Table 1a (", "Table 2")
for m in re.finditer(rf"^\s+(\d{{4}})\s+([\d,]+)\s+{P}\s+{P}\s+{P}\s+{B}\s+{B}\s*$", t1a, re.M):
    r = rows[int(m[1])]
    # Tables 1 and 1a disagree slightly for a few years (1991, 2001, 2011, 2017); Table 1 is used.
    assert int(m[2].replace(",", "")) == r["ipos"], m[0]
    assert abs(float(m[3]) - float(r["mean_first_day_return"])) <= 1.0 and abs(float(m[6].replace(",", "")) - float(r["proceeds_bn"])) <= 0.1, m[0]
    r.update(share_negative_first_day=m[4], share_zero_first_day=m[5], market_value_bn=m[7].replace(",", ""))
t4 = table("Table 4 (updated", "Table 4a (")
# A few rows carry stray digits from the PDF before a percentage (e.g. "46 7 57%"): allow one and check against the counts.
S = r"(?:\d\s+)?"
for m in re.finditer(rf"^\s+(\d{{4}})\s+([\d,]+)\s+(\d+)\s+([\d,]+)\s+{S}(\d+)%\s+([\d,]+)\s+{S}(\d+)%\s+([\d,]+)\s+(\d+)%\s*$", t4, re.M):
    y = int(m[1])
    r = rows[y]
    n, vc, bo = int(m[2]), int(m[4]), int(m[6])
    assert n == r["ipos"], m[0]
    assert abs(vc / n * 100 - int(m[5])) <= 1.5 and abs(bo / n * 100 - int(m[7])) <= 1.5, m[0]
    r.update(median_age=int(m[3]), vc_backed=vc, buyout_backed=bo, tech_ipos=int(m[8]))

years = sorted(rows)
assert years == list(range(1980, years[-1] + 1)), years
for y in years:
    assert "market_value_bn" in rows[y] and "median_age" in rows[y], y
cols = ["year", "ipos", "proceeds_bn", "money_left_on_table_bn", "mean_first_day_return", "proceeds_weighted_first_day_return", "median_first_day_return",
        "share_negative_first_day", "share_zero_first_day", "market_value_bn", "median_age", "vc_backed", "buyout_backed", "tech_ipos"]
with open(os.path.join(ROOT, "data", "ipos-per-year.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, cols, lineterminator="\n")
    w.writeheader()
    for y in years:
        w.writerow(rows[y])
print(len(years), "years", years[0], years[-1])
