"""Check the aggregate tables without accessing any learner records."""
import csv
from collections import defaultdict
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
M = ("log_loss", "brier", "ece", "auc")
SPECS = [
    ("joint_configuration_means.csv", 77, ("configuration_id",), ("configuration_id", "history_code", "gate", "strength", *M, "pareto_flag")),
    ("joint_configuration_seeds.csv", 231, ("configuration_id", "seed"), ("configuration_id", "seed", *M)),
    ("three_source_seeds.csv", 240, ("source_code", "panel_code", "pipeline_code", "seed"), ("source_code", "panel_code", "pipeline_code", "seed", *M)),
]

def require(condition, detail):
    if not condition:
        raise ValueError(detail)

def main():
    hashes = dict(line.split(maxsplit=1)[::-1] for line in (ROOT/"SHA256SUMS").read_text().splitlines())
    tables = []
    for name, count, keys, header in SPECS:
        rel = "data/" + name
        file = ROOT/rel
        require(sha256(file.read_bytes()).hexdigest() == hashes[rel], name)
        with file.open(newline="", encoding="utf-8-sig") as src:
            reader = csv.DictReader(src)
            rows = list(reader)
            require(tuple(reader.fieldnames) == header, name)
        require(len(rows) == count == len({tuple(row[k] for k in keys) for row in rows}), name)
        for row in rows:
            require(all(re.fullmatch(r"[A-Za-z0-9.\-]+", val) or (key=="history_code" and re.fullmatch(r"C[0-9]+/[0-9]+d", val)) for key,val in row.items()), name)
            for metric in M:
                val = Decimal(row[metric])
                require(val.is_finite() and val >= 0 and (metric == "log_loss" or val <= 1), name)
        tables.append(rows)
    seeds = defaultdict(list)
    for row in tables[1]:
        seeds[row["configuration_id"]].append(row)
    require(len(seeds) == len(tables[0]), "missing grid configurations")
    for row in tables[0]:
        members = seeds[row["configuration_id"]]
        require(len(members) == 3, row["configuration_id"])
        for metric in M:
            mean = sum(Decimal(x[metric]) for x in members)/len(members)
            require(abs(mean-Decimal(row[metric])) <= Decimal("0.000001"), (row["configuration_id"], metric))
    print("Verified 548 aggregate rows, file checksums, and all 77 grid means.")

if __name__ == "__main__":
    main()
