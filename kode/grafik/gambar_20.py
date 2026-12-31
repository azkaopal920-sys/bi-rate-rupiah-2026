"""Gambar 20 (hlm 14) | Imbal hasil SRBI 12 bulan dan BI-Rate, 2026 (%)."""
from gaya import *

s = data_grafik("gambar_20_srbi").assign(tanggal=lambda d: pd.to_datetime(d.tanggal)).set_index("tanggal").srbi_12_bulan
bi = data_keputusan().bi_rate["2025-12":]
bi[pd.Timestamp("2026-12-22")] = bi.iloc[-1]
g = Gambar(760, 277.3, 3138)
ax = g.bidang(40.2, 6, 644.7, 252.2, (tgl(0), tgl(354.4)), (4, 8.308), (5, 6, 7, 8))
ax.fill_between(s.index, bi.reindex(s.index, method="ffill"), s, color="#E3ECF6", lw=0)
ax.step(bi.index, bi, where="post", color=MERAH, lw=2.9, solid_joinstyle="miter")
ax.plot(s.index, s, color=NAVY, lw=2.7, marker="o", ms=5.3)
for y, nama, v, warna in ((49.5, "SRBI 12 bulan", s.iloc[-1], NAVY), (122, "BI-Rate", bi.iloc[-1], MERAH)):
    g.teks(651, y, nama, warna, tebal=True)
    g.teks(651, y + 17, angka(v, 2), warna, tebal=True)
g.teks(332, 31, f"19 Jun: {angka(s['2026-06-19'], 2)}", NAVY, tebal=True, ha="center")
sumbu_y(ax, range(4, 9))
sumbu_x(ax, *awal_bulan())
g.simpan("Hal14_Gambar20")
