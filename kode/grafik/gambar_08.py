"""Gambar 8 (hlm 5) | Penyumbang pelemahan rupiah per fase, model utama (poin log)."""
from gaya import *

d = pd.read_csv(HASIL / "kontribusi_fase.csv").query("model == '(2) Utama'").reset_index(drop=True)
g = Gambar(760, 241.2, 3226)
ax = g.kanvas()
S, NOL = 72.9, 219
for r, y, nama in ((d.loc[0], 45, ["Fase 1", "2 Jan–19 Mei"]), (d.loc[1], 163.5, ["Fase 2", "19 Mei–18 Des"])):
    kanan = kiri = NOL
    for k, warna in (("dolar", NAVY), ("asia", BIRU), ("tren", PUCAT), ("faktor_lain", MERAH)):
        lebar = abs(r[k]) * S
        x = kanan if r[k] > 0 else kiri - lebar
        ax.add_patch(plt.Rectangle((x, y), lebar, 61.5, color=warna, lw=0))
        if lebar < 30: g.teks(x - 6, y + 35.5, angka(r[k]), warna, tebal=True, ha="right")
        else: g.teks(x + lebar / 2, y + 35.5, angka(r[k]), TEKS if k == "tren" else "white", tebal=True, ha="center")
        kanan, kiri = (kanan + lebar, kiri) if r[k] > 0 else (kanan, x)
    g.teks(kanan + 9, y + 35.5, "Total " + angka(r.total), tebal=True)
    for i, t in enumerate(nama):
        g.teks(97, y + 29.5 + 15.6 * i, t, ha="right")
ax.plot([NOL, NOL], [37, 233.5], color="#555555", lw=1.3)
legenda(ax, [(101, NAVY, "Dolar global"), (218, BIRU, "Mata uang Asia"), (346, PUCAT, "Tren jangka panjang"), (508, MERAH, "Faktor lain")], 22)
g.simpan("Hal05_Gambar08")
