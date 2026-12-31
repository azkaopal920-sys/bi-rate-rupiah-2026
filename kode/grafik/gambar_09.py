"""Gambar 9 (hlm 7) | Neraca pembayaran 2026 dan penyumbang pelebaran defisit transaksi berjalan (US$ miliar)."""
from gaya import *

n, p = data_grafik("gambar_09_neraca_pembayaran"), data_grafik("gambar_09_penyumbang")
g = Gambar(760, 280.1, 3107)
a = g.bidang(4, 60, 338, 250, (-.53, 2.526), (-14.65, 15.2))
a.spines["bottom"].set_visible(False)
for geser, k, warna in ((-.2, "transaksi_berjalan", MERAH), (.2, "modal_dan_finansial", NAVY)):
    a.bar(n.index + geser, n[k], .38, color=warna)
    for i, v in enumerate(n[k]):
        label(a, i + geser, v, angka(v, 1, v > 0), geser=(0, 6 if v > 0 else -16))
a.axhline(0, color="#555555", lw=1.3)
for i, t in enumerate(n.triwulan):
    g.teks(62 + 109.3 * i, 271, t, ha="center")
b = g.bidang(480, 38, 760, 251, ((480 - 549) / 34.1, (760 - 549) / 34.1), (4.5, -.52))
b.spines["bottom"].set_visible(False)
b.barh(p.index, p.miliar_usd, .62, color=[MERAH if t == "Migas" else MUDA for t in p.pos])
b.axvline(0, color="#555555", lw=1.3)
for i, (t, v) in enumerate(zip(p.pos, p.miliar_usd)):
    label(b, v, i, angka(v, 1, True), geser=(4 if v > 0 else -4, -5), ha="left" if v > 0 else "right")
    g.teks(464, 66 + 42.6 * i, t, ha="right")
g.teks(4, 27, "Neraca pembayaran 2026", ukuran=14.1, tebal=True)
g.teks(470, 27, "Penyumbang pelebaran, Tw I ke Tw II", ukuran=14.1, tebal=True)
bebas = g.kanvas()
for x, lebar, warna, t in ((9, 15, MERAH, "Transaksi berjalan"), (160, 15, NAVY, "Modal dan finansial")):
    bebas.add_patch(plt.Rectangle((x, 45.5), lebar, 9, color=warna, lw=0))
    g.teks(x + 25, 55, t, ukuran=12.6)
g.simpan("Hal07_Gambar09")
