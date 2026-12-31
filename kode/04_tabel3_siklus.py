"""Tabel 3 (hlm 15): gerak USD/IDR setelah BI-Rate naik, rata-rata per siklus (%).
Jalankan dari folder utama: python kode/04_tabel3_siklus.py
Dihitung dari sehari sebelum keputusan. Hari kerja = Senin sampai Jumat, hari tanpa data memakai kurs terakhir.
"""
from pathlib import Path
import pandas as pd

AKAR = Path(__file__).resolve().parents[1]
d = pd.read_csv(AKAR / "data" / "data_harian.csv", parse_dates=["tanggal"], index_col="tanggal").idr_xe.asfreq("B").ffill()
k = pd.read_csv(AKAR / "data" / "data_keputusan_bi.csv", parse_dates=["tanggal"])
k = k[(k.perubahan > 0) & (k.tanggal >= "2018")].copy()
k["siklus"] = ["2018" if t.year == 2018 else "2026" if t.year == 2026 else "2022-2024" for t in k.tanggal]


def gerak(t, hari):
    n = d.index.get_loc(t)
    return (d.iloc[n + hari] / d.iloc[n - 1] - 1) * 100 if n + hari < len(d) else float("nan")


for h in (20, 21):   # Tabel 3 di naskah cocok dengan 21 hari
    k[f"hari_{h}"] = [gerak(t, h) for t in k.tanggal]
t = k.groupby("siklus").agg(jumlah=("tanggal", "size"), hari_keputusan=("xe_hari0", "mean"), hari_20=("hari_20", "mean"), hari_21=("hari_21", "mean"))
t.round(3).to_csv(AKAR / "hasil" / "tabel3_siklus.csv")
print(t.round(2).to_string())
