"""Gambar 4 (hlm 3) | Cadangan devisa, November 2025 sampai November 2026 (US$ miliar)."""
from gaya import *

s = data_grafik("gambar_04_cadangan_devisa").miliar_usd
g = Gambar(760, 262.5, 3164)
ax = g.bidang(16, 0, 760, 236, (-.604, 12.62), (142, 159.42))
ax.plot(s.index, s, color=NAVY, lw=2.6, marker="o", ms=7.5)
for i, v in enumerate(s):
    penting = i in (1, 6, 12)
    label(ax, i, v, angka(v), MERAH if i == 6 else NAVY, tebal=penting, geser=(-6 if i == 0 else 14 if i in (2, 3, 4) else 3 if i == 5 else 0, 12.5))
sumbu_x(ax, s.index, ["Nov 25", "Des", "Jan 26"] + BULAN[1:11])
g.simpan("Hal03_Gambar04")
