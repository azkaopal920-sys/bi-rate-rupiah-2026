"""Pengaruh kejutan BI-Rate terhadap rupiah: Gambar 22 dan Tabel 3 (hal. 15).
Jalankan dari folder utama: python kode/02_kejutan_birate.py
"""
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.api as sm

AKAR = Path(__file__).resolve().parents[1]
e = pd.read_csv(AKAR / "data" / "data_keputusan_bi.csv", parse_dates=["tanggal"])

# Kejutan = keputusan BI - konsensus. Dikali 4 supaya koefisien dibaca "per 25 bps".
JUDUL = {"xe_hari0": "Hari keputusan (XE)", "xe_hari0_bersih": "Bersih dari dolar dan Asia (XE)",
         "jisdor_hari1": "Satu hari kemudian (JISDOR)", "xe_hari5": "Lima hari kerja (XE)"}
baris = []
for y, judul in JUDUL.items():
    t = e[[y, "kejutan"]].dropna()
    m = sm.OLS(t[y], sm.add_constant(t.kejutan * 4)).fit(cov_type="HC3")
    lo, hi = m.conf_int().loc["kejutan"]
    baris.append([judul, len(t), m.params["kejutan"], lo, hi, m.pvalues["kejutan"]])
h = pd.DataFrame(baris, columns=["ukuran", "n", "efek_25bps", "bawah95", "atas95", "p"])
h.to_csv(AKAR / "hasil" / "gambar22_kejutan.csv", index=False, float_format="%.4f")
print(h.round(3).to_string(index=False))

# Tabel 3: rata-rata pada hari keputusan untuk setiap siklus kenaikan sejak 2018.
naik = e[(e.perubahan > 0) & (e.tanggal >= "2018")].copy()
naik["siklus"] = np.select([naik.tanggal.dt.year == 2018, naik.tanggal.dt.year <= 2024], ["2018", "2022-2024"], "2026")
print()
print(naik.groupby("siklus").xe_hari0.agg(["count", "mean"]).round(2))
