"""Regresi utama kajian "Ketika BI-Rate Tidak Cukup Ampuh Meredam Pelemahan Rupiah".
Menghasilkan Tabel 1 (hal. 6), kontribusi Gambar 8 (hal. 5), dan Gambar 18 (hal. 13).
Jalankan dari folder utama: python kode/01_regresi_utama.py
Butuh: pandas, numpy, statsmodels
"""
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.api as sm

AKAR = Path(__file__).resolve().parents[1]
d = pd.read_csv(AKAR / "data" / "data_harian.csv", parse_dates=["tanggal"], index_col="tanggal")

# 1. Ubah ke poin log (100 x log). Suku bunga tetap dalam persen.
x = pd.DataFrame(index=d.index)
x["rupiah"] = 100 * np.log(d.jisdor)
x["asia"] = 100 * np.log(d[["myr", "thb", "php", "inr"]]).mean(axis=1)
x["dolar"] = (100 * np.log(d.dolar_luas)).shift(1)   # jeda 1 hari: JISDOR terbit sebelum pasar AS buka
x["brent"] = 100 * np.log(d.brent)
x["vix"] = 100 * np.log(d.vix)
x["ust2"] = d.ust2
x["selisih"] = d.sbn10 - d.ust10.shift(1)
x["ihsg"] = 100 * np.log(d.ihsg)
x = x[x.dolar.notna()]

# 2. Perubahan 5 hari kerja yang tidak saling tumpang tindih, hanya 2017-2025.
latih = x.diff(5).loc["2017-02":"2025-12-31"].iloc[::5]

MODEL = {
    "(1) Dolar": ["dolar"],
    "(2) Utama": ["dolar", "asia"],
    "(3) Global": ["dolar", "asia", "brent", "vix", "ust2"],
    "(4) Sentimen": ["dolar", "asia", "selisih", "ihsg"],
    "Utama + selisih": ["dolar", "asia", "selisih"],
    "Utama + IHSG": ["dolar", "asia", "ihsg"],
}
FASE = {"Fase 1": ("2026-01-02", "2026-05-19"), "Fase 2": ("2026-05-19", "2026-12-18")}

koef, kontribusi = [], []
for nama, var in MODEL.items():
    hasil = sm.OLS(latih.rupiah, sm.add_constant(latih[var])).fit(cov_type="HAC", cov_kwds={"maxlags": 4})
    for v in ["const"] + var:
        koef.append([nama, v, hasil.params[v], hasil.bse[v], hasil.pvalues[v], hasil.rsquared, int(hasil.nobs)])
    # 3. Terapkan koefisien ke 2026. Faktor lain = aktual - perkiraan.
    for fase, (a, z) in FASE.items():
        ubah = x.loc[z] - x.loc[a]
        hari = x.index.get_loc(z) - x.index.get_loc(a)
        bagian = {v: ubah[v] * hasil.params[v] for v in var}
        bagian["tren"] = hasil.params["const"] * hari / 5
        kontribusi.append({"model": nama, "fase": fase, "total": ubah.rupiah, **bagian,
                           "faktor_lain": ubah.rupiah - sum(bagian.values())})

koef = pd.DataFrame(koef, columns=["model", "variabel", "koefisien", "galat_baku", "p", "r2", "n"])
kontribusi = pd.DataFrame(kontribusi)
koef.to_csv(AKAR / "hasil" / "tabel1_koefisien.csv", index=False, float_format="%.4f")
kontribusi.to_csv(AKAR / "hasil" / "kontribusi_fase.csv", index=False, float_format="%.4f")
print(koef.round(3).to_string(index=False))
print()
print(kontribusi.round(2).fillna("").to_string(index=False))
