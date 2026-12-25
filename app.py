"""Aplikasi Flask simulasi zonasi PPDB/SPMB: bandingkan zonasi dan prestasi."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / "src"))
from flask import Flask, jsonify
from equity_metrics import compare_modes
from deferred_acceptance import run_simulation

app = Flask(__name__)


@app.get("/health")
def health():
    return jsonify({"status": "ok"})


@app.get("/simulasi/<mode>")
def simulasi(mode):
    if mode not in ("zonasi", "prestasi"):
        return jsonify({"error": "mode harus zonasi atau prestasi"}), 400
    res = run_simulation(mode)
    return jsonify({"mode": mode, "n_matched": sum(v is not None for v in res["matching"].values()),
                    "mean_distance_km": round(float(__import__("numpy").nanmean(res["distance"])), 2)})


if __name__ == "__main__":
    for row in compare_modes():
        print(row)
