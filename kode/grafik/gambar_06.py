"""Gambar 6 (hlm 4) | Pelemahan mata uang Asia terhadap dolar per fase (%), kurs akhir hari XE."""
from gaya import *

d = data_harian()
NAMA = {"inr": "India", "idr_xe": "Indonesia", "php": "Filipina", "thb": "Thailand", "myr": "Malaysia"}
fase = [(d.loc[z] / d.loc[a] - 1)[list(NAMA)] * 100 for a, z in (("2026-01-02", "2026-05-19"), ("2026-05-19", "2026-12-18"))]
g = Gambar(760, 265.9, 2907)
for kiri, kanan, s in ((150, 440, fase[0]), (450, 760, fase[1])):
    nol = 227.3 if kiri == 150 else 598.5
    ax = g.bidang(kiri, 2, kanan, 256, ((kiri - nol) / 21.75, (kanan - nol) / 21.75), (4.55, -.55))
    ax.spines["bottom"].set_visible(False)
    ax.barh(range(5), s, .62, color=[MERAH if k == "idr_xe" else MUDA for k in s.index])
    ax.axvline(0, color="#555555", lw=1.3)
    for i, v in enumerate(s):
        label(ax, v, i, angka(v, 1, True), geser=(6 if v > 0 else -6, -5), ha="left" if v > 0 else "right")
for i, t in enumerate(NAMA.values()):
    g.teks(73, 36 + 49.9 * i, t, ha="right")
g.simpan("Hal04_Gambar06")
