"""Gambar 2 (hlm 2) | Kurs JISDOR 2026, kenaikan BI-Rate, dan peristiwa penting."""
from gaya import *

s = data_harian().jisdor["2026-01-02":]
naik = data_keputusan().query("perubahan > 0").loc["2026":].index
g = Gambar(760, 470.9, 3226)
ax = g.bidang(62.5, 0, 745, 437.5, (tgl(0), tgl(358.4)), (16200, 19166), (17000, 18000, 19000))
ax.plot(s.index, s, color=NAVY, lw=2.7)
ax.scatter(naik, s.reindex(naik, method="ffill"), s=115, color=MERAH, zorder=5)
sumbu_y(ax, (17000, 18000, 19000))
sumbu_x(ax, *awal_bulan())
# (x tulisan, y baris pertama, baris, x dan y awal garis, x dan y ujung garis) dalam pt
CATATAN = [(99, 247, ["28 Jan", "MSCI soroti", "transparansi"], (103, 286, 111, 352)), (188, 227, ["4 Mar", "Fitch:", "prospek negatif"], (185, 265, 179, 330)),
           (127.5, 391, ["5 Feb", "Moody's:", "prospek negatif"], (127.5, 374, 127.5, 344)), (259, 169, ["April", "minyak Indonesia", "US$117/barel"], (259, 207, 259, 296)),
           (312, 73, ["13 Mei", "MSCI hapus", "6 saham"], (312, 111, 312, 244)), (457, 66, ["Juli–Oktober", "BI-Rate ditahan", "5,75%"], (457, 104, 457, 157)),
           (609, 260, ["16 Okt", "MSCI usul turunkan", "status pasar"], (609, 242, 609, 170))]
bebas = g.kanvas()
for x, y, baris, (x1, y1, x2, y2) in CATATAN:
    bebas.plot([x1, x2], [y1, y2], color="#777777", lw=1.1)
    for i, t in enumerate(baris):
        g.teks(x, y + 15.4 * i, t, ukuran=12.6, ha="center")
bebas.scatter([655], [17.5], s=115, color=MERAH)
g.teks(740, 22, "BI-Rate naik", MERAH, 12.6, True, "right")
g.simpan("Hal02_Gambar02")
