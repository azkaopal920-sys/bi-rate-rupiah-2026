"""Gambar 5 (hlm 4) | Dolar terhadap rupiah dan terhadap mitra dagang AS, 2 Januari 2026 = 100."""
from gaya import *

d = data_harian()["2026-01-02":]
g = Gambar(760, 349.8, 3022)
ax = g.bidang(50, 9.5, 645, 319.5, (tgl(0), tgl(350.8)), (96, 113), (100, 105, 110))
ax.axvspan(tgl(0), pd.Timestamp("2026-05-19"), color="#EEF3F8", lw=0, zorder=-1)
for k, warna, baris, y in (("jisdor", MERAH, ["Dolar terhadap", "rupiah"], 58), ("dolar_luas", NAVY, ["Dolar terhadap", "mitra dagang", "AS"], 144.5)):
    s = d[k] / d[k].iloc[0] * 100
    ax.plot(s[:tgl(350)].index, s[:tgl(350)], color=warna, lw=2.9)
    baris[-1] += " " + angka(s[tgl(350)])
    for i, t in enumerate(baris):
        g.teks(651, y + 17 * i, t, warna, tebal=True)
g.teks(164, 36, "Fase 1: dolar datar", ha="center")
g.teks(464, 36, "Fase 2: dolar menguat", ha="center")
sumbu_y(ax, (100, 105, 110))
sumbu_x(ax, *awal_bulan())
g.simpan("Hal04_Gambar05")
