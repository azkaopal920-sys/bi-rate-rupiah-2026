"""Gambar 14 (hlm 10) | IHSG dan nilai rupiah, 2 Januari 2026 = 100."""
from gaya import *

d = data_harian()["2026-01-02":]
g = Gambar(760, 572.2, 3063)
ax = g.bidang(50, 6, 669, 545, (tgl(0), tgl(354.4)), (50, 112), (60, 80, 100))
for s, nama, warna, y in ((100 * d.jisdor.iloc[0] / d.jisdor, "Nilai rupiah", NAVY, 188), (100 * d.ihsg / d.ihsg.iloc[0], "IHSG", MERAH, 461)):
    ax.plot(s.index, s, color=warna, lw=2.9)
    g.teks(675.5, y, nama, warna, tebal=True)
    g.teks(675.5, y + 17, angka(s.iloc[-1]), warna, tebal=True)
for t, x, tulisan in (("2026-01-28", 100.5, "28 Jan"), ("2026-05-13", 284, "13 Mei"), ("2026-10-16", 556.5, "16 Okt")):
    ax.axvline(pd.Timestamp(t), color="#777777", lw=1.4, ls=(0, (4, 2.5)))
    g.teks(x, 28, "MSCI", "#444444")
    g.teks(x, 44.5, tulisan, "#444444")
sumbu_y(ax, (60, 80, 100))
sumbu_x(ax, *awal_bulan())
g.simpan("Hal10_Gambar14")
