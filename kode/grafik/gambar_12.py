"""Gambar 12 (hlm 9) | Pembelian bersih asing: saham, SBN, dan SRBI per bulan 2026 (Rp triliun)."""
from gaya import *

d = data_grafik("gambar_12_pembelian_asing")
g = Gambar(760, 325.8, 3226)
ax = g.bidang(47, 30, 744, 300, (-.857, 10.857), (-61.6, 112.6), (-50, 50, 100))
ax.spines["bottom"].set_visible(False)
atas, bawah = np.zeros(11), np.zeros(11)
for k, warna in (("saham", MERAH), ("sbn", MUDA), ("srbi", NAVY)):
    ax.bar(d.index, d[k], .66, bottom=np.where(d[k] > 0, atas, bawah), color=warna)
    atas, bawah = atas + d[k].clip(lower=0), bawah + d[k].clip(upper=0)
ax.axhline(0, color="#555555", lw=1.3)
ax.scatter(d.index, d[["saham", "sbn", "srbi"]].sum(axis=1), marker="D", s=62, color="white", edgecolor="black", lw=1.5, zorder=5)
for i, v in enumerate(d.jumlah_tertulis):
    label(ax, i, atas[i], angka(v, 0, True), geser=(0, 8))
sumbu_y(ax, (-50, 0, 50, 100))
sumbu_x(ax, d.index, BULAN[:11], jarak=15)
bebas = g.kanvas()
bebas.scatter([71], [17.5], marker="D", s=62, color="white", edgecolor="black", lw=1.5)
g.teks(94, 22, "Jumlah", ukuran=12.6)
legenda(bebas, [(163, MERAH, "Saham"), (265, MUDA, "SBN"), (351, NAVY, "SRBI")], 22)
g.simpan("Hal09_Gambar12")
