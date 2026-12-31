"""Gambar 16 (hlm 12) | Kenaikan yield 10 tahun 2026 (kiri) dan selisih CDS Indonesia dengan median 8 negara berkembang (kanan), bps."""
from gaya import *

y, c = data_grafik("gambar_16_yield_negara"), data_grafik("gambar_16_cds")
g = Gambar(380, 193.7, 1638)
ax = g.bidang(85, 9, 380, 189.5, (0, 240.6), (5.5, -.52))
ax.spines["bottom"].set_visible(False)
ax.barh(y.index, y.bps, .62, color=[MERAH if n == "Indonesia" else MUDA for n in y.negara])
for i, r in y.iterrows():
    label(ax, r.bps, i, angka(r.bps, 0, True), geser=(5, -5), ha="left")
    g.teks(80, 30.5 + 29.9 * i, r.negara, ha="right")
g.simpan("Hal12_Gambar16_kiri")
g = Gambar(380, 240.9, 1442)
ax = g.bidang(0, 12, 380, 211.5, (-.64, 2.545), (0, 52.2))
ax.spines["bottom"].set_visible(False)
ax.bar(c.index, c.bps, .55, color=[MUDA, MUDA, MERAH])
for i, r in c.iterrows():
    label(ax, i, r.bps, angka(r.bps, 0), geser=(0, 6))
sumbu_x(ax, c.index, c.waktu)
g.simpan("Hal12_Gambar16_kanan")
