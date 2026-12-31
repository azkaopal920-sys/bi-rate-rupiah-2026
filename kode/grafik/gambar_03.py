"""Gambar 3 (hlm 3) | BI-Rate dan suku bunga The Fed akhir bulan (kiri), selisihnya dalam basis poin (kanan)."""
from gaya import *

fed = data_grafik("gambar_03_the_fed").set_index("bulan").the_fed_batas_atas
bi = data_keputusan().bi_rate.resample("ME").last().ffill()["2023":"2026-12"]
selisih = (bi.values - fed.values) * 100
x = np.arange(48)
g = Gambar(760, 286.7, 3147)
a = g.bidang(26, 0, 355, 257, (-2.36, 49.4), (3, 7.054), (4, 5, 6, 7))
b = g.bidang(420, 0, 750, 257, (-2.9, 49.9), (0, 253.4), (50, 100, 150, 200, 250))
for y, nama, warna, tulisan, tinggi in ((bi, "BI-Rate", NAVY, NAVY, 41), (fed, "The Fed", MUDA, BIRU, 165)):
    a.step(x, y, where="post", color=warna, lw=2.7, solid_joinstyle="miter")
    g.teks(340, tinggi, f"{nama} {angka(y.iloc[-1], 2)}", tulisan, tebal=True, ha="right")
b.bar(x, selisih, .8, color=[MERAH if i >= 40 else MUDA for i in x])
g.teks(722, 46, angka(selisih[-1], 0), MERAH, tebal=True, ha="center")
sumbu_y(a, range(3, 8))
sumbu_y(b, range(0, 251, 50))
for ax in (a, b):
    sumbu_x(ax, range(0, 49, 12), range(2023, 2028))
g.simpan("Hal03_Gambar03")
