* Ketika BI-Rate Tidak Cukup Ampuh Meredam Pelemahan Rupiah
* Azka Azfalah Nauval
* Data: folder data | Cara pakai: tekan Run (Ctrl+D) tanpa memblok baris
clear all
set more off
capture log close _all

cd "C:\path\to\bi-rate-rupiah-2026"      // ganti dengan lokasi folder ini
global data "data"
global log "hasil/log"
global output "hasil/stata"

* Berhenti di sini kalau datanya belum dipindahkan
confirm file "$data/data_harian.csv"
capture mkdir "$output"
capture mkdir "$output/Kajian_BI_Rate"

log using "$log/Kajian_BI_Rate.log", replace text

* Pembanding otomatis: hasil Stata dicek dengan hasil Python
capture program drop cek
program define cek
    args nama hasil target tol
    if abs((`hasil') - (`target')) <= `tol' {
        display as result "COCOK | `nama' | Stata = " %9.3f (`hasil') " | Python = " %9.3f (`target')
    }
    else {
        display as error  "BEDA  | `nama' | Stata = " %9.3f (`hasil') " | Python = " %9.3f (`target')
    }
end

* ---------- 1. Data harian ----------
import delimited "$data/data_harian.csv", clear varnames(1) case(lower) asdouble
gen tgl = date(tanggal, "YMD")
format tgl %td
sort tgl
gen t = _n
tsset t

* Poin log (100 x ln). Suku bunga tetap dalam persen.
gen double rupiah = 100*ln(jisdor)
gen double asia   = 100*(ln(myr)+ln(thb)+ln(php)+ln(inr))/4
gen double dolar  = 100*ln(L.dolar_luas)      // jeda satu hari
gen double lbrent = 100*ln(brent)
gen double lvix   = 100*ln(vix)
gen double selisih = sbn10 - L.ust10
gen double lihsg  = 100*ln(ihsg)

* ---------- 2. Perubahan 5 hari kerja, tanpa tumpang tindih ----------
foreach v in rupiah asia dolar lbrent lvix ust2 selisih lihsg {
    gen double d_`v' = `v' - L5.`v'
}
gen byte periode = inrange(tgl, td(01feb2017), td(31dec2025)) & !missing(d_rupiah, d_dolar)
gen urut = sum(periode)
gen byte latih = periode & mod(urut-1, 5) == 0
gen minggu = sum(latih) if latih

* ---------- 3. Tabel 1: OLS dengan galat baku Newey-West, 4 lag ----------
preserve
keep if latih
tsset minggu
newey d_rupiah d_dolar, lag(4)
cek "Model 1, dolar" `=_b[d_dolar]' 0.715 0.005
newey d_rupiah d_dolar d_asia, lag(4)
cek "Model 2, dolar" `=_b[d_dolar]' 0.463 0.005
cek "Model 2, Asia" `=_b[d_asia]' 0.57 0.005
newey d_rupiah d_dolar d_asia d_lbrent d_lvix d_ust2, lag(4)
cek "Model 3, dolar" `=_b[d_dolar]' 0.432 0.005
cek "Model 3, Asia" `=_b[d_asia]' 0.607 0.005
newey d_rupiah d_dolar d_asia d_selisih d_lihsg, lag(4)
cek "Model 4, dolar" `=_b[d_dolar]' 0.303 0.005
cek "Model 4, Asia" `=_b[d_asia]' 0.538 0.005
cek "Model 4, selisih yield" `=_b[d_selisih]' 1.663 0.005
restore
* newey tidak menampilkan R2; ambil dari regress di bawah.

* ---------- 4. Faktor lain per fase ----------
capture program drop faktorlain
program define faktorlain, rclass
    syntax varlist, AWAL(string) AKHIR(string)
    quietly regress d_rupiah `=subinstr(" `varlist'"," "," d_",.)' if latih
    local r2 = e(r2)
    quietly summarize t if tgl == date("`awal'","YMD"), meanonly
    local a = r(mean)
    quietly summarize t if tgl == date("`akhir'","YMD"), meanonly
    local z = r(mean)
    local sisa = rupiah[`z'] - rupiah[`a'] - _b[_cons]*(`z'-`a')/5
    foreach v of local varlist {
        local sisa = `sisa' - _b[d_`v']*(`v'[`z'] - `v'[`a'])
    }
    display as text "`varlist' | `awal' s.d. `akhir' | R2 = " as result %5.3f `r2' as text " | faktor lain = " as result %5.2f `sisa'
    return scalar sisa = `sisa'
end

faktorlain dolar, awal(2026-01-02) akhir(2026-05-19)
cek "Model 1, faktor lain fase 1" `=r(sisa)' 5.341 0.01
faktorlain dolar, awal(2026-05-19) akhir(2026-12-18)
cek "Model 1, faktor lain fase 2" `=r(sisa)' -1.494 0.01
faktorlain dolar asia, awal(2026-01-02) akhir(2026-05-19)
cek "Model 2, faktor lain fase 1" `=r(sisa)' 3.358 0.01
faktorlain dolar asia, awal(2026-05-19) akhir(2026-12-18)
cek "Model 2, faktor lain fase 2" `=r(sisa)' -1.203 0.01
faktorlain dolar asia lbrent lvix ust2, awal(2026-01-02) akhir(2026-05-19)
cek "Model 3, faktor lain fase 1" `=r(sisa)' 3.947 0.01
faktorlain dolar asia lbrent lvix ust2, awal(2026-05-19) akhir(2026-12-18)
cek "Model 3, faktor lain fase 2" `=r(sisa)' -0.976 0.01
faktorlain dolar asia selisih lihsg, awal(2026-01-02) akhir(2026-05-19)
cek "Model 4, faktor lain fase 1" `=r(sisa)' 0.809 0.01
faktorlain dolar asia selisih lihsg, awal(2026-05-19) akhir(2026-12-18)
cek "Model 4, faktor lain fase 2" `=r(sisa)' -3.65 0.01

* ---------- 5. Kejutan BI-Rate (Gambar 22) ----------
import delimited "$data/data_keputusan_bi.csv", clear varnames(1) case(lower) asdouble
gen double kejutan25 = kejutan*4              // per 25 bps
regress xe_hari0 kejutan25, vce(hc3)
cek "Kejutan 25 bps, xe_hari0" `=_b[kejutan25]' -0.171 0.005
regress xe_hari0_bersih kejutan25, vce(hc3)
cek "Kejutan 25 bps, xe_hari0_bersih" `=_b[kejutan25]' -0.161 0.005
regress jisdor_hari1 kejutan25, vce(hc3)
cek "Kejutan 25 bps, jisdor_hari1" `=_b[kejutan25]' -0.18 0.005
regress xe_hari5 kejutan25, vce(hc3)
cek "Kejutan 25 bps, xe_hari5" `=_b[kejutan25]' -0.147 0.005

display as result "SELESAI: Kajian BI-Rate"
log close
