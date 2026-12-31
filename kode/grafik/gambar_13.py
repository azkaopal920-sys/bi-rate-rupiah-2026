"""Gambar 13 (hlm 9) | Pembelian bersih asing kumulatif sejak akhir Desember 2025 (Rp triliun)."""
from gaya import *

d = data_grafik("gambar_12_pembelian_asing")[["saham", "sbn", "srbi"]].cumsum()
AKHIR = {"saham": -101, "sbn": 65, "srbi": 186}   # angka yang tercetak di naskah, beda sampai 1,3 dari jumlah hasil baca balik
g = Gambar(760, 306.7, 2907)
ax = g.bidang(61, 0, 687, 276.6, (0, 11), (-115.2, 211.5), (-100, 100, 200))
ax.axhline(0, color="#555555", lw=1.3, zorder=0)
for k, nama, warna, y in (("srbi", "SRBI", NAVY, 18), ("sbn", "SBN", BIRU, 121), ("saham", "Saham", MERAH, 260.5)):
    ax.plot(range(12), np.r_[0, d[k]], color=warna, lw=3, clip_on=False)
    g.teks(695.5, y, nama, warna, tebal=True)
    g.teks(695.5, y + 17.7, angka(AKHIR[k], 0, True), warna, tebal=True)
sumbu_y(ax, (-100, 0, 100, 200))
sumbu_x(ax, range(12), ["Des 25"] + BULAN[:11])
g.simpan("Hal09_Gambar13")
