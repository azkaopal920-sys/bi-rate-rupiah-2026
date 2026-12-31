"""Gambar 11 (hlm 8) | Impor minyak Triwulan II terhadap Triwulan I (%) dan harga Brent rata-rata bulanan."""
from gaya import *

m, h = data_grafik("gambar_11_impor_minyak"), data_grafik("gambar_11_brent").usd_per_barel
g = Gambar(760, 413.2, 3226)
a = g.bidang(80, 33, 380, 385.5, (-15 / 3.28, 285 / 3.28), (2.4, -.4))
a.spines["bottom"].set_visible(False)
a.barh(m.index, m.perubahan_persen, .55, color=[MUDA, MERAH, NAVY])
a.axvline(0, color="#555555", lw=1.3)
for i, v in enumerate(m.perubahan_persen):
    label(a, max(v, 0), i, angka(v, 0, True) + "%", geser=(6, -4), ha="left")
    g.teks(73, 90 + 125.6 * i, m.ukuran[i], ha="right")
b = g.bidang(415, 60, 738, 385.5, (-.67, 11.7), (0, 131.9))
b.spines["bottom"].set_visible(False)
b.bar(h.index, h, .72, color=[MERAH if v > 100 else MUDA for v in h])
for i, v in enumerate(h):
    label(b, i, v, angka(v, 0), ukuran=12.6, tebal=False, geser=(0, 5.5))
sumbu_x(b, h.index, BULAN, 12.6, 17)
g.teks(79, 24, "Impor minyak, Tw II thd Tw I", ukuran=14.1, tebal=True)
g.teks(408.5, 24, "Harga Brent (US$/barel)", ukuran=14.1, tebal=True)
g.simpan("Hal08_Gambar11")
