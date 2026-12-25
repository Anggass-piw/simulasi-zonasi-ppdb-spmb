"""Metrik keadilan penempatan siswa: zonasi vs prestasi."""
import numpy as np
from distance_matcher import ZONE_RADIUS_KM
from deferred_acceptance import run_simulation


def compute_metrics(res, radius_km=ZONE_RADIUS_KM):
    students = res["students"]; D = res["D"]
    matched = {i: j for i, j in res["matching"].items() if j is not None}
    dist = np.array([D[i, j] for i, j in matched.items()])
    inside_zone = [D[i, j] <= radius_km for i, j in matched.items()]
    score = students["score"].to_numpy()
    q = np.quantile(score, [0.25, 0.75])
    low = {i for i in matched if score[i] <= q[0]}
    high = {i for i in matched if score[i] >= q[1]}
    return {"mode": res["mode"], "n_matched": len(matched),
            "pct_inside_zone": round(100 * float(np.mean(inside_zone)), 1),
            "mean_distance_km": round(float(dist.mean()), 2),
            "p90_distance_km": round(float(np.percentile(dist, 90)), 2),
            "pct_low_score_matched": round(100 * len(low) / max(int((score <= q[0]).sum()), 1), 1),
            "pct_high_score_matched": round(100 * len(high) / max(int((score >= q[1]).sum()), 1), 1),
            "mean_score_matched": round(float(score[list(matched.keys())].mean()), 2)}


def compare_modes():
    return [compute_metrics(run_simulation(mode)) for mode in ("zonasi", "prestasi")]


if __name__ == "__main__":
    for row in compare_modes():
        print(row)
