"""Recompute the December tables offline using Python 3.9+."""
import csv
from collections import Counter
import hashlib
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "results"


def read(name, digest):
    path = ROOT / "data" / name
    # Normalize line endings for checkouts that convert LF to CRLF.
    data = path.read_bytes()
    if digest not in {hashlib.sha256(b).hexdigest() for b in
                      (data, data.replace(b"\r\n", b"\n"), data.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"))}:
        raise ValueError(f"{name} differs from the published snapshot")
    return list(csv.DictReader(data.decode("utf-8").splitlines()))


def save(name, table):
    with (OUT / name).open("w", newline="", encoding="utf-8") as file:
        csv.writer(file, lineterminator="\n").writerows(table)


def main():
    price = read("wedding-venue-study.csv",
                 "bbd53371b2680e299f7a8971e0003da81d8f6aa0782e1f9311afacebc9ae23bb")
    index = read("wedding-venue-industry-index.csv",
                 "1120435bcbe9022b473447fefb69d1e2de66926115abec2e6bf6127fbcf1daa5")
    states = Counter(r["state"] for r in price)
    assert len(states) == 10 and set(states.values()) == {100}
    assert len(set(r["site"] for r in price)) == len(price)
    assert all(re.fullmatch(r"[A-Z]{2}[0-9]{3}", r["site"]) and
               1 <= int(r["pages"]) <= 4 for r in price)
    indicators = ["quote", "dates", "fees"]
    counts = Counter(tuple(int(r[k]) for k in indicators) for r in price)
    assert set(counts) == {(q,d,f) for q in (0,1) for d in (0,1) for f in (0,1)}
    by_site = [indicators + ["sites"]]
    for key in sorted(counts, reverse=True):
        by_site.append([*key, counts[key]])
    total = sum(v for (q,d,f),v in counts.items() if q)
    print(f"{len(price):,} sites, {sum(int(r['pages']) for r in price):,} pages")
    for label, n in [("Saturday price", total),
                     ("Also availability wording", counts[1,1,0]+counts[1,1,1]),
                     ("Also fee wording", counts[1,0,1]+counts[1,1,1]),
                     ("Also both", counts[1,1,1])]:
        denominator = len(price) if label == "Saturday price" else total
        print(f"{label}: {n}/{denominator} ({n/denominator:.1%})")

    # The US total is already inclusive. Never add it to the area rows.
    us, = [r for r in index if r["area"] == "US"]
    others = [r for r in index if r["area"] != "US"]
    for field in list(us)[1:8]:
        assert sum(int(r[field]) for r in others) == int(us[field])
    guest = [["website_guest_figures","forms","strict_guest_field","broader_wording"]]
    for name in ("none","single","several"):
        guest.append([name] + [int(us[name+"_"+f]) for f in ("forms","guest_field","broad_hint")])
    forms = int(us["wedding_forms"])
    assert sum(row[1] for row in guest[1:]) == forms
    shown = sum(row[1] for row in guest[2:])
    strict = sum(row[2] for row in guest[2:])
    broad = sum(row[3] for row in guest[2:])
    print(f"{int(us['sites']):,} sites, {forms:,} selected forms mentioning weddings")
    for label,n,den in [("Strict, among all forms",strict,forms),
                        ("Broad, among all forms",broad,forms),
                        ("Strict, among sites with guest figures",strict,shown)]:
        print(f"{label}: {n}/{den} ({n/den:.1%})")
    print(f"Sites with a guest figure but no strict field match: {shown-strict}")
    OUT.mkdir(exist_ok=True)
    # Compare signals within one snapshot. Do not combine with the other sample.
    signals = [["area", "sites", "four_digit_amount", "saturday_quote",
                "amount_without_saturday_quote", "saturday_near_amount_without_quote"]]
    for area in ["Sample"] + sorted(states):
        group = [r for r in price if area == "Sample" or r["state"] == area]
        assert all(int(r["quote"]) <= int(r["sat_amount"]) <= int(r["amount"])
                   for r in group)
        amount, quote, near = (sum(int(r[k]) for r in group)
                               for k in ("amount", "quote", "sat_amount"))
        signals.append([area, len(group), amount, quote, amount-quote, near-quote])
    assert signals[1][1:] == [sum(row[i] for row in signals[2:]) for i in range(1,6)]
    print("Pricing signals:", signals[1])
    save("pricing-signals.csv", signals)
    save("saturday.csv", by_site)
    save("guest-count.csv", guest)


if __name__ == "__main__":
    main()
