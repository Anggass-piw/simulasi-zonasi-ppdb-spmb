"""Mekanisme deferred acceptance Gale-Shapley untuk penempatan siswa (PPDB)."""
import numpy as np
from distance_matcher import load_data, distance_matrix, zoning_preferences, ZONE_RADIUS_KM


def deferred_acceptance(preferences, priorities, capacities):
    """preferences[i] = urutan sekolah yang dilamar siswa i; priorities[j] = skor prioritas siswa per sekolah."""
    offers = {j: [] for j in capacities}
    next_choice = {i: 0 for i in preferences}
    free = list(preferences.keys())
    while free:
        i = free.pop(0)
        while next_choice[i] < len(preferences[i]):
            j = preferences[i][next_choice[i]]
            next_choice[i] += 1
            offers[j].append(i)
            offers[j].sort(key=lambda s: -priorities[j][s])
            if len(offers[j]) > capacities[j]:
                rejected = offers[j].pop()
                if rejected == i:
                    continue
                free.append(rejected)
            break  # i diterima di j
    matches = {i: None for i in preferences}
    for j, lst in offers.items():
        for i in lst:
            matches[i] = j
    return matches


def run_simulation(mode="zonasi"):
    schools, students = load_data()
    D = distance_matrix(students, schools)
    capacities = {j: int(schools.loc[j, "capacity"]) for j in schools.index}
    n_students = len(students)
    score = students["score"].to_numpy()
    if mode == "zonasi":
        prefs = zoning_preferences(D)
        priorities = {j: {i: -D[i, j] + 0.001 * score[i] for i in range(n_students)} for j in schools.index}
    else:  # prestasi: preferensi siswa berbasis akreditasi sekolah, sekolah memilih skor tertinggi
        accreditation = schools["accreditation"].to_numpy()
        prefs = {i: list(np.argsort(-(accreditation * 10 - D[i] * 0.05))) for i in range(n_students)}
        priorities = {j: {i: score[i] for i in range(n_students)} for j in schools.index}
    matching = deferred_acceptance(prefs, priorities, capacities)
    dist_assigned = np.array([D[i, j] if j is not None else np.nan for i, j in matching.items()])
    return {"mode": mode, "matching": matching, "distance": dist_assigned, "data": (schools, students, D),
            "preferences": prefs, "schools": schools, "students": students, "D": D}


def match_zone_name(i, j, schools, students):
    return schools.loc[j, "name"] if j is not None else None


if __name__ == "__main__":
    res = run_simulation("zonasi")
    matched = sum(v is not None for v in res["matching"].values())
    print("mode:", res["mode"], "| siswa tertampung:", matched, "| rata-rata jarak (km):", round(float(np.nanmean(res["distance"])), 2))
