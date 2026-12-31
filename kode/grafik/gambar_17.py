"""Gambar 17 (hlm 12) | Gerak IHSG dan rupiah dari sehari sebelum sampai sehari sesudah peristiwa (%)."""
from gaya import *

d = data_harian()
PERISTIWA = [("2026-01-28", "MSCI soroti transparansi", "28 Jan"), ("2026-02-05", "Moody's: prospek negatif", "5 Feb"), ("2026-03-04", "Fitch: prospek negatif", "4 Mar"),
             ("2026-05-13", "MSCI hapus 6 saham", "13 Mei"), ("2026-10-16", "MSCI usul turunkan status", "16 Okt")]
g = Gambar(760, 266, 3226)
ax = g.kanvas()
S, NOL = 30.3, 718.5
for i, (t, nama, tanggal) in enumerate(PERISTIWA):
    n, y = d.index.get_loc(pd.Timestamp(t)), 42 + 42.9 * i
    ihsg = (d.ihsg.iloc[n + 1] / d.ihsg.iloc[n - 1] - 1) * 100
    rupiah = (d.idr_xe.iloc[n - 1] / d.idr_xe.iloc[n + 1] - 1) * 100
    for v, atas, warna in ((ihsg, y, MERAH), (rupiah, y + 16, NAVY)):
        ax.add_patch(plt.Rectangle((NOL + v * S, atas), -v * S, 15.5, color=warna, lw=0))
        g.teks(NOL + v * S - 6, atas + 12, angka(v), warna, tebal=True, ha="right")
    g.teks(183, y + 14, nama, ha="right")
    g.teks(183, y + 30, tanggal, ha="right")
ax.plot([NOL, NOL], [32, 255], color="#555555", lw=1.3)
legenda(ax, [(200, MERAH, "IHSG"), (291, NAVY, "Rupiah")], 22)
g.simpan("Hal12_Gambar17")
