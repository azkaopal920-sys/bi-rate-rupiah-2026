"""Gambar 21 (hlm 14) | Gerak USD/IDR 20 hari sebelum dan sesudah 19 kenaikan BI-Rate sejak 2018 (%).
Hari kerja = Senin sampai Jumat. Hari tanpa data memakai kurs terakhir, jadi garisnya bisa sedikit bergeser dari versi naskah."""
from gaya import *

d = data_harian().idr_xe.asfreq("B").ffill()
naik = data_keputusan().query("perubahan > 0").loc["2018":].index
jalur = {}
for t in naik:
    n = d.index.get_indexer([t], method="bfill")[0]
    if n < 0: continue
    p = d.iloc[n - 21:n + 21]
    jalur[t] = pd.Series((p.values / d.iloc[n - 1] - 1) * 100, index=range(-21, -21 + len(p)))
jalur = pd.DataFrame(jalur)
g = Gambar(760, 319.2, 3138)
ax = g.bidang(40, 7, 661, 272, (-21, 20.1), (-5.02, 4), (-4, -2, 2, 4))
ax.axhline(0, color="#AAAAAA", lw=1.3, zorder=0)
for t in sorted(jalur, key=lambda t: t.year == 2026):
    ax.plot(jalur[t], color="#E3A5A9" if t.year == 2026 else "#D9DDE1", lw=1.6)
ax.plot(jalur.mean(axis=1), color=NAVY, lw=4)
ax.axvline(-.5, color="black", lw=1.5, ls=(0, (4, 2.5)))
g.teks(344, 26, "BI-Rate naik", tebal=True, ha="right")
g.teks(668, 111.5, f"Rata-rata {jalur.shape[1]}", NAVY, tebal=True)
g.teks(668, 128.5, "kenaikan", NAVY, tebal=True)
g.teks(668, 201, "Abu: 2018–24", "#666666")
g.teks(668, 217, "Merah: 2026", "#666666")
g.teks(350.5, 313, "Hari kerja sebelum dan sesudah keputusan", ha="center")
sumbu_y(ax, (-4, -2, 0, 2, 4))
sumbu_x(ax, (-20, -10, 0, 10, 20), ("−20", "−10", "0", "10", "20"))
g.simpan("Hal14_Gambar21")
