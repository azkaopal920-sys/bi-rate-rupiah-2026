"""Gaya bersama semua grafik. Ukuran dan posisi memakai satuan pt, dihitung dari pojok kiri atas gambar.
Pakai: from gaya import *
"""
from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib import font_manager
from matplotlib.colors import LinearSegmentedColormap, to_hex

SINI = Path(__file__).resolve().parent
AKAR = SINI.parents[1]
DATA, HASIL, KELUAR = AKAR / "data", AKAR / "hasil", AKAR / "grafik"
sys.path.insert(0, str(AKAR / "kode"))
for f in (SINI / "font").glob("*.otf"):
    font_manager.fontManager.addfont(str(f))
plt.rcParams.update({"font.family": "Inter", "font.size": 14, "svg.fonttype": "path", "svg.hashsalt": "kajian",
                     "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
                     "axes.edgecolor": "#8A8A8A", "axes.linewidth": 1.3, "axes.axisbelow": True,
                     "xtick.major.size": 0, "ytick.major.size": 0, "lines.solid_capstyle": "round", "lines.solid_joinstyle": "round"})
SKALA = [1.0]   # dua lebar kanvas BI-Rate berbeda, skala ini menjaga ukuran huruf tetap sama
BULAN = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]


def angka(x, d=1, tanda=False):
    """Format Indonesia: 1234.5 -> 1.234,5. Tanda minus memakai karakter minus, bukan tanda hubung."""
    s = f"{abs(x):,.{d}f}".replace(",", "_").replace(".", ",").replace("_", ".")
    nol = float(f"{abs(x):.{d}f}") == 0
    return ("−" if x < 0 and not nol else "+" if tanda and not nol else "") + s


class Gambar:
    def __init__(self, lebar, tinggi, piksel):
        self.w, self.h, self.dpi = lebar, tinggi, piksel / lebar * 72
        SKALA[0] = 3226 / piksel * lebar / 760
        self.fig = plt.figure(figsize=(lebar / 72, tinggi / 72))
        self.isi = []

    def bidang(self, kiri, atas, kanan, bawah, xlim=None, ylim=None, garis=()):
        """Tambah bidang grafik. garis = nilai sumbu Y yang diberi garis bantu."""
        ax = self.fig.add_axes([kiri / self.w, 1 - bawah / self.h, (kanan - kiri) / self.w, (bawah - atas) / self.h])
        ax.patch.set_alpha(0)
        ax.set(xticks=[], yticks=[])
        if xlim: ax.set_xlim(xlim)
        if ylim: ax.set_ylim(ylim)
        for g in garis: ax.axhline(g, color=GARIS, lw=0.8, zorder=0)
        return ax

    def kanvas(self):
        """Bidang seluas gambar dengan satuan pt, untuk diagram bebas."""
        ax = self.bidang(0, 0, self.w, self.h, (0, self.w), (self.h, 0))
        ax.spines["bottom"].set_visible(False)
        return ax

    def teks(self, x, y, s, warna=None, ukuran=None, tebal=False, ha="left", va="baseline", **k):
        """Teks pada posisi pt dari pojok kiri atas."""
        self.fig.text(x / self.w, 1 - y / self.h, s, color=warna or TEKS, fontsize=(ukuran or (13.2 if tebal else 13.5)) * SKALA[0], ha=ha, va=va,
                      fontweight=TEBAL if tebal else "normal", **k)

    def simpan(self, nama):
        for jenis in ("PNG", "SVG"):
            (KELUAR / jenis).mkdir(parents=True, exist_ok=True)
        self.fig.savefig(KELUAR / "PNG" / f"{nama}.png", dpi=self.dpi, facecolor="white")
        self.fig.savefig(KELUAR / "SVG" / f"{nama}.svg", transparent=True, metadata={"Date": None})
        plt.close(self.fig)
        print(nama)


def label(ax, x, y, s, warna=None, ukuran=None, tebal=True, geser=(0, 0), ha="center", va="baseline", **k):
    """Label di titik data, digeser beberapa pt ke kanan dan ke atas."""
    ax.annotate(s, (x, y), xytext=geser, textcoords="offset points", color=warna or TEKS, fontsize=(ukuran or (13.2 if tebal else 13.5)) * SKALA[0],
                fontweight=TEBAL if tebal else "normal", ha=ha, va=va, annotation_clip=False, **k)


def sumbu_x(ax, posisi, tulisan, ukuran=None, jarak=17.5, warna=None):
    for p, t in zip(posisi, tulisan):
        ax.annotate(t, (p, 0), xycoords=("data", "axes fraction"), xytext=(0, -jarak * SKALA[0]), textcoords="offset points",
                    ha="center", va="baseline", fontsize=(ukuran or 13.3) * SKALA[0], color=warna or SUMBU, annotation_clip=False)


def sumbu_y(ax, nilai, tulis=lambda v: angka(v, 0), ukuran=None, jarak=5, warna=None):
    for v in nilai:
        ax.annotate(tulis(v), (0, v), xycoords=("axes fraction", "data"), xytext=(-jarak, -5.6), textcoords="offset points",
                    ha="right", va="baseline", fontsize=(ukuran or 13.3) * SKALA[0], color=warna or SUMBU_Y, annotation_clip=False)


def legenda(ax, isi, y):
    """Legenda mendatar: isi = [(x kotak, warna, tulisan), ...] pada kanvas pt."""
    for x, warna, t in isi:
        ax.add_patch(plt.Rectangle((x, y - 9.5), 25, 9, color=warna, lw=0))
        ax.text(x + 35, y, t, fontsize=12.6 * SKALA[0], color=TEKS, va="baseline")


# --- Khusus kajian Ketika BI-Rate Tidak Cukup Ampuh Meredam Pelemahan Rupiah ---
TEKS, SUMBU, SUMBU_Y, GARIS = "black", "black", "black", "#E6E9EC"
NAVY, BIRU, MUDA, PUCAT, MERAH, ABU = "#143A5A", "#4F81BD", "#8FB4DC", "#CFE0F2", "#B0343C", "#9AA3AD"
TEBAL = "semibold"


def berkas(nama):
    """Pakai data lengkap kalau ada, kalau tidak pakai versi publiknya."""
    penuh = DATA / f"{nama}.csv"
    return penuh if penuh.exists() else DATA / f"{nama}_publik.csv"


def data_harian():
    return pd.read_csv(berkas("data_harian"), parse_dates=["tanggal"], index_col="tanggal")


def data_keputusan():
    return pd.read_csv(berkas("data_keputusan_bi"), parse_dates=["tanggal"], index_col="tanggal")


def data_grafik(nama):
    """Data yang dibaca kembali dari grafik final. Keterangannya ada di data/grafik/SUMBER.txt."""
    return pd.read_csv(DATA / "grafik" / f"{nama}.csv")


def awal_bulan(dari=2, sampai=12):
    return [pd.Timestamp(2026, b, 1) for b in range(dari, sampai + 1)], BULAN[dari - 1:sampai]


def tgl(hari):
    return pd.Timestamp("2026-01-02") + pd.Timedelta(days=hari)
