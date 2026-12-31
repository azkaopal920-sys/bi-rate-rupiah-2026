"""Gambar 10 (hlm 7) | Neraca perdagangan migas dan nonmigas, September 2025 sampai Oktober 2026 (US$ miliar)."""
from gaya import *

d = data_grafik("gambar_10_neraca_perdagangan")
g = Gambar(760, 294.5, 3226)
ax = g.bidang(16, 30, 744, 262, (-1.01, 14.01), (-4.95, 7))
ax.spines["bottom"].set_visible(False)
ax.bar(d.index, d.nonmigas, .68, color=MUDA)
ax.bar(d.index, d.migas, .68, color=MERAH)
ax.axhline(0, color="#555555", lw=1.3)
ax.plot(d.index, d.nonmigas + d.migas, color=NAVY, lw=2.3, marker="o", ms=7)
for i, r in d.iterrows():
    label(ax, i, r.nonmigas, angka(r.nonmigas), ukuran=12.6, tebal=False, geser=(0, 6))
    label(ax, i, r.migas, angka(r.migas), MERAH, 12.6, r.migas < -3.7, geser=(0, -14.5))
sumbu_x(ax, d.index, ["Sep 25", "Okt", "Nov", "Des", "Jan 26"] + BULAN[1:10], jarak=19)
bebas = g.kanvas()
bebas.plot([26, 53], [16.5, 16.5], color=NAVY, lw=2.3, marker="o", ms=7, markevery=[]), bebas.scatter([39.5], [16.5], s=49, color=NAVY)
g.teks(62.5, 21, "Neraca total", ukuran=12.6)
legenda(bebas, [(161, MUDA, "Nonmigas"), (282, MERAH, "Migas")], 21)
g.simpan("Hal07_Gambar10")
