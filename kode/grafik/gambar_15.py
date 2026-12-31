"""Gambar 15 (hlm 11) | Imbal hasil 10 tahun Indonesia dan AS, serta selisihnya dalam basis poin."""
from gaya import *

d = data_harian()["2024-01-01":]
s = (d.sbn10 - d.ust10) * 100
batas = (pd.Timestamp("2024-01-02"), pd.Timestamp("2026-12-23"))
g = Gambar(760, 423.5, 3076)
a = g.bidang(49, 20, 666, 191.5, batas, (3, 9.243), range(4, 10))
b = g.bidang(49, 240, 666, 396.3, batas, (0, 360), (100, 200, 300))
for k, nama, warna, tulisan, y in (("sbn10", "SBN", NAVY, NAVY, 46.5), ("ust10", "US Treasury", MUDA, BIRU, 134)):
    a.plot(d.index, d[k], color=warna, lw=2.7)
    g.teks(672, y, nama, tulisan, tebal=True)
    g.teks(672, y + 17, angka(d[k].iloc[-1], 2), tulisan, tebal=True)
b.fill_between(s.index, s, color="#F3D9DB", lw=0)
b.plot(s.index, s, color=MERAH, lw=2.7)
g.teks(672, 264, angka(s.iloc[-1], 0), MERAH, tebal=True)
g.teks(589.5, 363.5, f"30 Sep: {angka(s['2026-09-30'], 0)}", ha="center")
g.kanvas().plot([599, 616], [344.5, 320], color="#777777", lw=1.1)
sumbu_y(a, range(3, 10))
sumbu_y(b, (0, 100, 200, 300))
sumbu_x(b, pd.to_datetime(["2024-07-01", "2025-01-01", "2025-07-01", "2026-01-01", "2026-07-01"]), ["Jul 2024", "Jan 2025", "Jul 2025", "Jan 2026", "Jul 2026"])
g.teks(49, 16.5, "Imbal hasil 10 tahun (%)", ukuran=14.1, tebal=True)
g.teks(49, 221.5, "Selisih (bps)", ukuran=14.1, tebal=True)
g.simpan("Hal11_Gambar15")
