# simulasi-zonasi-ppdb-spmb

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Pendidikan-3B82F6?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Simulasi PPDB/SPMB: penempatan siswa dengan mekanisme deferred acceptance Gale-Shapley, perbandingan zonasi vs prestasi, metrik keadilan, dan API Flask.

![Preview simulasi-zonasi-ppdb-spmb](assets/preview.png)

## Struktur Proyek

```
simulasi-zonasi-ppdb-spmb/
├── .gitignore
├── app.py
├── requirements.txt
├── data/
│   ├── schools.csv
│   ├── students.csv
├── src/
│   ├── deferred_acceptance.py
│   ├── distance_matcher.py
│   ├── equity_metrics.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python app.py
python -c "import app; print(app.app.test_client().get('/health').get_json())"
```


## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
