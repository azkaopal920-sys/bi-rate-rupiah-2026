"""Uji ketahanan faktor lain Fase 1 (hlm 6) dan korelasi mingguan 2026 (hlm 13).
Jalankan dari folder utama: python kode/05_uji_ketahanan.py
"""
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.api as sm

AKAR = Path(__file__).resolve().parents[1]
d = pd.read_csv(AKAR / "data" / "data_harian.csv", parse_dates=["tanggal"], index_col="tanggal")
A, Z = pd.Timestamp("2026-01-02"), pd.Timestamp("2026-05-19")
UTAMA = ["dolar", "asia"]


def data(kurs="jisdor"):
    x = pd.DataFrame({"rupiah": 100 * np.log(d[kurs]), "dolar": (100 * np.log(d.dolar_luas)).shift(1),
                      "asia": 100 * np.log(d[["myr", "thb", "php", "inr"]]).mean(axis=1), "brent": 100 * np.log(d.brent),
                      "vix": 100 * np.log(d.vix), "ust2": d.ust2, "selisih": d.sbn10 - d.ust10.shift(1), "ihsg": 100 * np.log(d.ihsg)})
    return x[x.dolar.notna()]


def latih(x, var, awal="2017-02", akhir="2025-12-31"):
    L = x.diff(5).loc[awal:akhir].iloc[::5].dropna(subset=["rupiah"] + var)
    return sm.OLS(L.rupiah, sm.add_constant(L[var])).fit().params


def faktor_lain(kurs="jisdor", var=UTAMA, awal="2017-02", akhir="2025-12-31"):
    x = data(kurs)
    b, u, hari = latih(x, var, awal, akhir), x.loc[Z] - x.loc[A], x.index.get_loc(Z) - x.index.get_loc(A)
    return u.rupiah - sum(u[v] * b[v] for v in var) - b["const"] * hari / 5


# 1. Ubah satu pilihan setiap kali
UJI = {"Model utama": {}, "Kurs XE": {"kurs": "idr_xe"}, "Dilatih 2017-2019": {"akhir": "2019-12-31"}, "Dilatih 2020-2025": {"awal": "2020-01"},
       "Dilatih 2022-2025": {"awal": "2022-01"}, "Dolar saja": {"var": ["dolar"]}, "Ditambah Brent, VIX, UST": {"var": UTAMA + ["brent", "vix", "ust2"]},
       "Ditambah selisih imbal hasil": {"var": UTAMA + ["selisih"]}, "Ditambah IHSG": {"var": UTAMA + ["ihsg"]},
       "Ditambah selisih dan IHSG": {"var": UTAMA + ["selisih", "ihsg"]}, "Selisih dan IHSG, kurs XE": {"kurs": "idr_xe", "var": UTAMA + ["selisih", "ihsg"]}}
h = pd.Series({k: faktor_lain(**v) for k, v in UJI.items()}, name="faktor_lain_fase1")
h.round(2).to_csv(AKAR / "hasil" / "uji_ketahanan.csv", index_label="uji")
print(h.round(2).to_string())
tanpa = h[[k for k in h.index if "IHSG" not in k]]
print(f"\nTanpa IHSG: {tanpa.min():.1f} sampai {tanpa.max():.1f} poin")

# 2. Seberapa sering sisa sebesar ini muncul pada jendela sepanjang Fase 1, 2017-2025
x, b = data(), latih(data(), UTAMA)
hari = x.index.get_loc(Z) - x.index.get_loc(A)
sisa = x.rupiah - x.dolar * b.dolar - x.asia * b.asia
g = (sisa.diff(hari) - b["const"] * hari / 5).loc["2017-02":"2025-12-31"].dropna()
print(f"Jendela {hari} hari dengan sisa sebesar Fase 1 atau lebih: {(g >= h['Model utama']).mean():.1%}")

# 3. Mingguan 2026, untuk kelima pilihan hari mulai: korelasi dengan selisih imbal hasil dan beda rata-rata sisa antarfase
for i in range(5):
    w = x.diff(5).loc["2026-01-02":].iloc[i::5].dropna()
    s = w.rupiah - b["const"] - w.dolar * b.dolar - w.asia * b.asia
    p = sm.OLS(s, sm.add_constant((w.index > Z).astype(float))).fit().pvalues.iloc[1]
    print(f"Hari mulai {i + 1}: korelasi dengan selisih {s.corr(w.selisih):+.2f}, p beda antarfase {p:.2f}")
