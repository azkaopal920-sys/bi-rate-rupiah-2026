"""Gambar 19 (hlm 13) | Indeks keyakinan konsumen, Januari 2025 sampai November 2026."""
from gaya import *

s = data_grafik("gambar_19_keyakinan_konsumen").indeks
g = Gambar(760, 248.8, 3226)
ax = g.bidang(39, 5, 745, 222.9, (-1.115, 23.115), (95, 132.8), (110, 120, 130))
ax.axhline(100, color=MERAH, lw=1.6, ls=(0, (4, 2.5)))
ax.plot(s.index, s, color=NAVY, lw=2.6, marker="o", ms=7.5)
for i in (0, 8, 12, 18, 22):
    label(ax, i, s[i], angka(s[i]), geser=(0, 11 if i not in (8, 18) else -21))
g.teks(71.5, 188, "100 = batas optimistis", MERAH)
sumbu_y(ax, (100, 110, 120, 130))
sumbu_x(ax, range(0, 22, 3), ["Jan 25", "Apr 25", "Jul 25", "Okt 25", "Jan 26", "Apr 26", "Jul 26", "Okt 26"])
g.simpan("Hal13_Gambar19")
