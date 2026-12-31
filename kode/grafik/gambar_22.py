"""Gambar 22 (hlm 15) | Gerak USD/IDR untuk tiap 25 bps kejutan BI-Rate, selang 95% (keluaran kode/02_kejutan_birate.py)."""
from gaya import *

d = pd.read_csv(HASIL / "gambar22_kejutan.csv")
g = Gambar(760, 289.1, 3226)
ax = g.bidang(250, 8, 760, 230, ((250 - 594.5) / 712, (760 - 594.5) / 712), (3.49, -.675))
ax.spines["bottom"].set_visible(False)
ax.axvline(0, color=MERAH, lw=1.5, ls=(0, (4, 2.5)))
for i, r in d.iterrows():
    warna = NAVY if r.p < .05 else ABU
    ax.plot([r.bawah95, r.atas95], [i, i], color=warna, lw=3.6)
    ax.scatter([r.efek_25bps], [i], s=130, color=warna, zorder=3)
    label(ax, r.efek_25bps, i, angka(r.efek_25bps, 2), warna, geser=(0, 12.5))
    g.teks(237.5, 50.5 + 53.3 * i, r.ukuran, ha="right")
sumbu_x(ax, np.arange(-4, 3) / 10, [angka(v / 10) for v in range(-4, 3)], jarak=19)
g.teks(490, 270.5, "Perubahan USD/IDR (%), negatif = rupiah menguat", ha="center")
g.simpan("Hal15_Gambar22")
