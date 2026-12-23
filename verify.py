"""Verify the aggregate tables in this release. Python 3.9+ standard library."""
import csv
import hashlib
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def check(ok, label):
    if not ok:
        raise ValueError("Check failed: " + label)

def rows(name):
    with (ROOT / name).open(encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))

def count(value):
    return int(value.replace(",", ""))

def verify_release():
    sums = (ROOT / "SHA256SUMS.txt").read_text(encoding="utf8").splitlines()
    for line in sums:
        sha, path = line.split("  ", 1)
        check(hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == sha, path)
    catalog = rows("index.csv")
    for entry in catalog:
        data = rows(entry["file"])
        check(len(data) == int(entry["rows"]), entry["file"])
        check(all(None not in row and None not in row.values() and
                  len(row) == int(entry["columns"]) for row in data), entry["file"])
    print("Checksums and dimensions verified for", len(catalog), "result tables.")

def verify_tables():
    a = rows("tables/A2.csv")
    check(len(a) == 8 and sum(count(x["Workers"]) for x in a) == 9673
          and sum(count(x["Coping"]) for x in a) == 7997, "Appendix A counts")
    b = rows("tables/B1.csv")
    check([count(b[1]["Total"]), count(b[-1]["Full regulation failed"])] == [772, 175],
          "Fixed-rule failures")
    for r in rows("tables/T4.csv"):
        gain = (count(r["PSY successes"]) - count(r["Base successes"])
                - 0.01 * count(r["All overrides"])) / count(r["Pairs"])
        check(abs(gain - float(r["Net gain per pair"])) <= 0.00000501,
              "Table 4, " + r["Task and base"])
    first = [r for r in rows("results/tasks_tier1/14_ablation_results.csv")
             if r["ablation"] == "FIRST_ACTION_ONLY"]
    def signs(r):
        return [float(r["delta_" + key + "_full_minus_ablation"])
                for key in ("success", "utility")]
    check(len(first) == 6 and all(float(r["lambda_evaluation"]) == 0.01 for r in first)
          and sum(min(signs(r)) > 0 for r in first) == 5
          and sum(all(abs(x) < 1e-10 for x in signs(r)) for r in first) == 1,
          "Repeated decisions")
    maintenance = rows("results/maintenance/paired_net_benefit.csv")
    m = [r for r in maintenance if r["base"] == "B_DEMAND_TRACK"
         and r["scenario"] == "STEADY" and float(r["fee"]) == 0.01]
    check(len(m) == 1 and int(m[0]["scenes"]) == 1024 and
          [round(1024*float(m[0][k])) for k in ("baseline_success", "psy_success")] == [0, 29],
          "Maintenance, steady demand")
    means = rows("results/milling_150/arm_fee_shock.csv")
    deliveries = {r["method"]: int(r["successes"]) for r in means
                  if r["base"] == "B_NOMINAL" and r["shock"] == "STEADY"
                  and float(r["fee"]) == 0.01 and int(r["n_scenes"]) == 1024}
    check(deliveries == {"BASE": 89, "PSY": 177, "STOCHASTIC_DP": 194}, "Milling deliveries")
    t9 = {(r["Task"],r["Comparator"]):r for r in rows("tables/T9.csv")}
    for depth, _, source, success, charges in [
        ("0.75", "075", "milling_075/arm_outcomes.csv","success_count","actual_override_total"),
        ("1.5", "150", "milling_150/arm_fee_shock.csv","successes","total_overrides")]:
        settings = defaultdict(dict)
        for r in rows("results/" + source):
            if r.get("physical_law","HELD_OUT") == "HELD_OUT":
                settings[r["base"], r["shock"], r["fee"]][r["method"]] = r
        for comp, label in [("BASE","Base alone"),("STOCHASTIC_DP","Planner")]:
            pairs = []
            for (_, _, fee), arms in settings.items():
                a, b = arms["PSY"], arms[comp]
                ds = int(a[success]) - int(b[success])
                du = ds - float(fee) * (int(a[charges])-int(b[charges]))
                pairs.append((ds,du))
            x = t9["Milling " + depth + " mm",label]
            check(len(pairs) == int(x["Settings"]) == 56, "Milling settings")
            for j, key in enumerate(("Success rate","Net utility")):
                values = [p[j] for p in pairs]
                h = sum(v > 1e-10 for v in values)
                l = sum(v < -1e-10 for v in values)
                check([h, len(values)-h-l, l] == list(map(int,x[key].split("/"))),
                      "Table 9, " + depth + " mm " + label + " " + key)
            check(sum(ds > 0 and du > 1e-10 for ds,du in pairs) == int(x["Both higher"]),
                  "Joint direction counts")
    print("Survey totals, workload, repeated decisions, production and milling checks passed.")

if __name__ == "__main__":
    verify_release()
    verify_tables()

