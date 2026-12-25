# simulasi-zonasi-ppdb-spmb

Simulasi PPDB/SPMB: penempatan siswa dengan mekanisme deferred acceptance Gale-Shapley, perbandingan zonasi vs prestasi, metrik keadilan, dan API Flask.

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
