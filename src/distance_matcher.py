"""Perhitungan jarak siswa-sekolah dan pembentukan preferensi berbasis zonasi."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
ZONE_RADIUS_KM = 3.0


def haversine(lat1, lon1, lat2, lon2):
    r = 6371.0
    p1, p2 = np.radians(lat1), np.radians(lat2)
    a = np.sin((p2 - p1) / 2) ** 2 + np.cos(p1) * np.cos(p2) * np.sin(np.radians(lon2 - lon1) / 2) ** 2
    return 2 * r * np.arcsin(np.sqrt(a))


def load_data():
    schools = pd.read_csv(ROOT / "data/schools.csv")
    students = pd.read_csv(ROOT / "data/students.csv")
    return schools, students


def distance_matrix(students, schools):
    return haversine(students["lat"].to_numpy()[:, None], students["lon"].to_numpy()[:, None],
                     schools["lat"].to_numpy()[None, :], schools["lon"].to_numpy()[None, :])


def zoning_preferences(dist, zone_radius_km=ZONE_RADIUS_KM):
    """Siswa memprioritaskan sekolah di dalam zona, lalu yang terdekat."""
    prefs = {}
    for i in range(dist.shape[0]):
        order = np.argsort(dist[i])
        in_zone = [int(j) for j in order if dist[i, j] <= zone_radius_km]
        out_zone = [int(j) for j in order if dist[i, j] > zone_radius_km]
        prefs[i] = in_zone + out_zone
    return prefs


if __name__ == "__main__":
    schools, students = load_data()
    D = distance_matrix(students, schools)
    prefs = zoning_preferences(D)
    print("siswa:", len(students), "| sekolah:", len(schools), "| contoh preferensi:", prefs[0])
    print("siswa dengan >=1 sekolah dalam zona:", int((D <= ZONE_RADIUS_KM).any(axis=1).sum()))
