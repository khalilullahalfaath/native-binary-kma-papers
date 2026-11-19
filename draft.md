# Draft kasar paper (IEEE journal)

Status: draft kasar 2026-11-19. Prosa Inggris (bahasa naskah), catatan untuk penulis dalam `[NOTE: ...]`. Angka dari `src/results/binary/confirm_summary.txt`, `hd_summary.txt`, dan `docs/logbook.md`; cek ulang sebelum dipindah ke LaTeX. Sitasi memakai kunci `paper/references.bib`.

Bingkai yang dipakai: **studi terkontrol** (time-varying transfer function dari literatur PSO dipindah ke metaheuristik tanpa velocity), bukan klaim "metode baru lebih baik". `vcal23` gagal (2026-11-19): jadwal terkalibrasi langkah setara v1-move pada 23 dataset non-tuning (test +0,0010, 11/23, p 0,88) dengan subset lebih besar, jadi `vcal` masuk sebagai bukti negatif di Diskusi, bukan kontribusi metode.

Penamaan (usulan 2026-11-19, belum dikonfirmasi pengguna): algoritma tetap **BKMA** (tanpa merek "TV-BKMA"). Varian mengikuti konvensi Haikal & Suyanto: statis BKMA-SS1 … BKMA-EV4, TV BKMA-STVS1 … BKMA-ETVV4 (huruf pertama = rule: S Standard, E Elitist), tanpa TF BKMA-SID / BKMA-EID. Wakil terhadap pembanding: BKMA-SV1.

Rujukan baru dari tinjauan putaran 3 (`docs/literature_review.md` bagian 9; **belum ada di `references.bib`**, kunci sementara): `mehrabi2025q2ho` [20], `crawford2021qlearn` [21], `becerrarozas2022bqsa` [22], `wang2025rretso` [23], `yong2022ifa` [24], `zhu2023brpso` [25], `kohavi1995wrapper` [26], `reunanen2003overfitting` [27], `loughrey_earlystop` [28].

---

## Title (kandidat)

1. Do Time-Varying Transfer Functions Help a Velocity-Free Metaheuristic? A Controlled Study on the Binary Komodo Mlipir Algorithm for Feature Selection
2. Time-Varying Transfer Functions for the Binary Komodo Mlipir Algorithm: Binarization Rule Matters More Than the Schedule

## Abstract

Time-varying (TV) transfer functions are widely used to binarize swarm metaheuristics for wrapper feature selection, on the premise that a shrinking temperature parameter moves the search from exploration to exploitation. The premise was developed for particle swarm optimization, where the transfer function acts on a velocity whose magnitude is large early and small late. We test whether it carries over to the Komodo Mlipir Algorithm (KMA), a two-stage, velocity-free metaheuristic, by extending the Binary KMA (BKMA) with eight TV transfer functions (TVS1-4, TVV1-4) and comparing each with its static twin under two binarization rules (Standard and Elitist), with seeds and data splits paired across variants. On 27 datasets (19 UCI and 8 high-dimensional, up to 7129 features), 30 runs each, and a fixed budget of 1000 fitness evaluations, TV and static variants were statistically equivalent in three of four rule-family pairs; only Elitist with V-shaped functions improved, by a small margin (+0.0051 test accuracy, 22 of 27 datasets, Holm-adjusted p = 0.007). Trajectory diagnostics show why: in KMA the quantity fed to the transfer function does not shrink over the run, so dividing it by a decreasing temperature raises the flip probability late in the search, the reverse of the intended schedule. The choice of binarization rule and curve family affected accuracy and subset size far more than the TV schedule: Standard rule with S-shaped functions kept about half of the features on high-dimensional data. The best BKMA configuration was statistically equivalent to BPSO, BGWO, BHHO-TV and BDA-TV under the same protocol while selecting fewer features than BPSO and BDA. A step-calibrated schedule that does make the flip probability fall over the run gave no accuracy gain over the static V-shaped function on 23 held-out datasets, which suggests that KMA's own shrinking steps already provide the intended exploitation.

**Index Terms:** feature selection, binary metaheuristic, transfer function, time-varying, Komodo Mlipir Algorithm, binarization rule.

---

## I. Introduction

Paragraf (alur):

1. Wrapper feature selection: ruang 2^n, metaheuristik populasi sebagai pencari umum; fitness `alpha * ER + (1 - alpha) * |S|/|T|`.
2. Binarisasi dua langkah: metaheuristik kontinu + transfer function + binarization rule `lemusromani2023binarization`, `mirjalili2013svshaped`. Keluarga S dan V.
3. TV transfer function: `islam2017tvtf` untuk BPSO, lalu BDA `mafarja2018bda`, BHHO-TVS `chantar2021bhhotvs`, BQUATRE `chu_bquatre`, BMPA `beheshti2022bmpa`, BGOA-TVG `li2024bgoatvg`. Narasi umum: tau besar = kurva landai = eksplorasi; tau kecil = curam = eksploitasi.
4. Celah: premis ini lahir dari velocity PSO. Banyak pembawa baru tidak punya velocity, dan paper-paper TV jarang memeriksa apakah `T` benar-benar turun di sepanjang run. Rule hampir selalu Standard atau complement; Elitist (yang di `lemusromani2023binarization` terbaik) belum dipasangkan dengan TV. KMA `suyanto2022kma` punya dua tahap dengan ukuran populasi berbeda, jadi jadwal per iterasi tidak terdefinisi rapi. BKMA `haikal_bkma` hanya statis.
5. Pertanyaan riset:
   - RQ1: Apakah TV memperbaiki BKMA dibanding kembaran statisnya, per rule?
   - RQ2: Apakah lintasan `T` di KMA mengikuti pola eksplorasi -> eksploitasi yang diandaikan?
   - RQ3: Seberapa besar pengaruh rule dan keluarga kurva dibanding jadwal TV?
   - RQ4: Di mana posisi BKMA terhadap pembanding biner standar dan pembanding TV dari literatur, pada protokol yang sama?
6. Kontribusi:
   - 16 varian TV BKMA (TVS/TVV x Standard/Elitist) dengan jadwal tau berbasis evaluasi (bukan iterasi), cocok untuk algoritma dua tahap.
   - Perbandingan berpasangan TV vs statis per rule pada 27 dataset x 30 run, Wilcoxon + Holm.
   - Diagnostik lintasan `T`, densitas mask, dan keragaman yang menjelaskan kenapa jadwal TV tidak berpindah ke KMA, di tiga tafsir `d` (posisi, posisi bertanda, langkah).
   - Pembanding BPSO, BGWO, BHHO-TV4, BDA-TVS3 diimplementasi ulang dengan split, fitness, dan anggaran evaluasi tepat yang sama.
   - Protokol evaluasi yang menghindari bias seleksi wrapper (`kohavi1995wrapper`, `reunanen2003overfitting`): fitness di validation, akurasi di test terpisah, setelan dikunci di dataset tuning sebelum run konfirmasi, wakil BKMA dipilih di gelombang 1 lalu diuji di gelombang 2. Ini kontras dengan sebagian literatur TV/RL yang melaporkan akurasi dari estimasi yang juga memandu pencarian (`mehrabi2025q2ho`, `yong2022ifa`).
   - Dua kontrol negatif: jadwal terkalibrasi langkah (`vcal`, lintasan `T` turun sesuai niat tetapi akurasi tidak naik) dan ablasi tanpa TF (`T(d) = d`). [NOTE: hasil ablasi `id` belum ada.]
7. Struktur paper.

[NOTE: klaim "belum ada TV untuk KMA / TV + Elitist" wajib menyebut batas pencarian (korpus 19 paper + 8 kueri web, 2026-11-17). Lihat `docs/literature_review.md` bagian 5.]

---

## II. Related Work

### A. Transfer functions and binarization rules
- S-shaped dan V-shaped: `kennedy1997discrete`, `mirjalili2013svshaped`, `mafarja2017antlion`, `emary2016bgwo`.
- Rule: Standard, Complement, Static Probability, Elitist, Roulette Elitist `lemusromani2023binarization`; rule berbasis solusi pemandu `thaher2021tlbo`. Temuan bersama: rule lebih berpengaruh daripada TF.
- Catatan definisi: Elitist di `thaher2021tlbo` = komplemen bit terbaik; Elitist di `lemusromani2023binarization` dan BKMA = `X_best[j]` jika `rand < T`, selain itu 0. Paper ini memakai yang kedua.

### B. Time-varying transfer functions
- Tabel ringkas (dari matriks literatur, `docs/literature_review.md` bagian 4): algoritma, parameter berjadwal, progres (iterasi semua), tafsir `d`, rule, keluarga TF.
- Pengamatan: tafsir `d` tidak seragam (velocity/step di BPSO dan BDA; posisi di BMPA dan BHHO-TVS walau teks menyebut velocity). Tidak ada yang memakai Elitist. Semua jadwal per iterasi.
- BCSA-TVFL `chaudhuri2021bcsa`: yang time-varying adalah parameter algoritma, bukan TF; dibedakan.

### C. Komodo Mlipir Algorithm and BKMA
- KMA: big males, female, small males (mlipir), dua tahap; tahap 2 populasi adaptif `suyanto2022kma`.
- BKMA: 8 TF statis x 2 rule, KNN k=5, alpha 0,99, pop 10 x 100 iterasi, 15 run, 12 dataset `haikal_bkma`. Terbaik SS1/ES1.

### D. Adaptive binarization: reinforcement-learning selectors
- Binarization Scheme Selector: Q-learning memilih TF x rule per iterasi, state eksplorasi/eksploitasi dari keragaman populasi `crawford2021qlearn`; diperluas ke backward Q-learning dan 80 aksi (S, V, X, Z) `becerrarozas2022bqsa`. Keduanya pada Set Covering, 40.000 evaluasi.
- Temuan yang dipakai: selector tidak berbeda nyata dari skema tetap **V4-Elitist** `becerrarozas2022bqsa`; overhead waktu 2-4,5x `crawford2021qlearn`. Ini sejalan dengan hasil kita bahwa Elitist V statis sudah kuat.
- Seleksi fitur: Q-learning per agen memilih mode pembaruan + fuzzy TV TF `mehrabi2025q2ho`; klaim kuat (mis. 100% Colon) dengan protokol yang tidak memisahkan validation dan test.

### E. Filter guidance and binarization without a transfer function
- Panduan ReliefF: add/remove fitur berbobot di paruh kedua run `wang2025rretso`; inisialisasi berbasis ReliefF + pengelompokan cosine `yong2022ifa` (membantu di dimensi rendah, tidak di Arrhythmia). Disebut sebagai arah kerja lanjutan untuk high-dim, di luar cakupan paper ini.
- Tanpa TF: BRPSO membandingkan posisi langsung dengan bilangan acak `zhu2023brpso`, setara `T(d) = d` + Standard; dasar ablasi `id`.

### F. Fitness noise and evaluation methodology
- Rule stokastik -> fitness berisik untuk `x` yang sama `shashaani2022sofs`, `imani_nmfsga`. Multi-objektif sebagai alternatif `xue2023nsga2relieff`. Uji nonparametrik `derrac2011tutorial`.
- Overfitting wrapper: estimasi yang memandu pencarian optimistis, terutama dengan sampel sedikit dan pencarian intensif; akurasi akhir harus dari test terpisah `kohavi1995wrapper`, `reunanen2003overfitting`, `loughrey_earlystop`.

---

## III. Background

### A. KMA
- Ringkas persamaan pergerakan tiap kelompok dan tahap 1 / tahap 2. [NOTE: ambil dari `suyanto2022kma`; implementasi = paket `kma` yang diverifikasi terhadap MATLAB asli, 30 run per fungsi pada 23 fungsi benchmark.]
- Sifat penting untuk paper ini: tidak ada velocity; langkah ditentukan selisih antar individu, jadi besarnya mengecil sendiri seiring konvergensi populasi. Tahap 1 tidak memeriksa anggaran, jadi jumlah evaluasi akhir sedikit melewati anggaran (~1043 untuk anggaran 1000).

### B. Two-step binarization
- Posisi tetap kontinu di [0, 1]; `T(d)` -> peluang; rule -> bit. Mask hanya dipakai untuk evaluasi; posisi tidak diganti.
- Standard: `b_j = 1 jika rand <= T(d_j)`.
- Elitist: `b_j = X_best[j] jika rand < T(d_j)`, selain itu 0; `X_best` = mask terbaik generasi berjalan. [NOTE: alasan bukan all-time: all-time runtuh ke ~2 fitur, logbook.]

### C. Static and time-varying transfer functions
- Tabel persamaan S1-S4, V1-V4, TVS1-TVS4, TVV1-TVV4 (TVS_k = S_k dengan `d / tau`; TVV bentuk bersyarat).
- Jadwal: `tau(t) = (1 - t) tau_max + t tau_min`, `t = min(num_eva / max_eva, 1)`. Berbasis evaluasi karena KMA dua tahap; clip karena tahap 1 bisa melampaui anggaran.
- Argumen intuitif dari literatur: tau turun -> kurva curam -> eksploitasi. Tunjukkan bahwa ini mengandaikan `|d|` besar di awal (velocity PSO, |v| sampai 6). Gambar: kurva TVS2/TVV2 untuk beberapa tau, ditandai rentang `d` yang benar-benar terjadi di KMA (posisi di [0, 1]; median |langkah| Sonar 0,002).

---

## IV. Study Design

### A. Variants
- 16 statis (BKMA) + 16 TV + KNN tanpa seleksi fitur = 33 konfigurasi.
- Pasangan yang dibandingkan: `s_k` vs `tvs_k`, `v_k` vs `tvv_k`, rule sama. Tidak ada perbandingan lintas rule untuk RQ1.

### B. Interpretation of `d`
- Utama: `d` = posisi di [0, 1] (konsisten dengan BKMA dan BHHO-TVS).
- Analisis tambahan: `signed` (domain [-1, 1]) dan `move` (`d` = langkah KMA, V memakai complement terhadap bit induk). Diimplementasi tanpa mengubah inti KMA.
- Konsekuensi struktural tafsir posisi: S-shaped selalu `T >= 0,5` -> Standard + S memilih banyak fitur (dibahas di VI-C).

### C. Population and stage settings
- Replikasi BKMA: pop 10, hanya tahap 1, ~1000 evaluasi (cek replikasi, 12 dataset, 15 run).
- Setup utama: pop 5, 40 generasi tahap 1 + tahap 2 adaptif 20-40, `tau_max = 0,5`, anggaran 1000.
- Seleksi setelan: dipilih pada 4 dataset tuning (Sonar, Ionosphere, BreastEW, Exactly) dengan seed 0-9, lalu dikunci sebelum run konfirmasi (seed 30-59). Laporkan juga hasil tanpa 4 dataset tuning. [NOTE: ini penyimpangan dari BKMA tertulis (pop 10); tulis eksplisit.]
- `tau_max = 0,5` bukan nilai paper (4). Alasan: ablasi pada pop 10 menunjukkan TVV makin buruk dengan `tau_max` besar (selisih val Elitist: 4 = -0,017; 2 = -0,012; 1 = -0,007; 0,5 = +0,0015), dan nilai 0,5 dikonfirmasi pada seed baru (`tauval`). Laporkan `tau_max = 4` sebagai hasil replikasi.

### D. Ablation without a transfer function (`id`)
- `T(d) = clip(d, 0, 1)` dengan `d` = posisi KMA; kedua rule; setelan `confirm`; 27 dataset x 30 run (seed 30-59), dipasangkan dengan varian statis/TV. Notebook `notebooks/kaggle_ablation_id.ipynb`.
- Hipotesis: kalau BKMA-SID/EID setara varian terbaik per rule, bentuk TF bukan penentu (mendukung RQ3). Kalau jauh lebih buruk, TF tetap berperan (misalnya V memperkecil subset).

### E. Step-calibrated TV schedule (`vcal`, kontrol negatif)
- `tau` dihitung ulang tiap generasi sehingga langkah berukuran median |langkah tak nol| generasi sebelumnya mendapat peluang flip `p(t)`, turun linear `p_max -> p_min`. Hanya `move` + V + complement.
- Pilot: mekanisme lolos (`T` turun 0,34 -> 0,03), Elitist unggul tetapi didorong Exactly; tanpa Exactly setara v1-move; Standard gagal.
- Cek 23 dataset non-tuning (seed 30-44, Elitist, move): val 0,8703 vs v1-move 0,8706 (11/23, p 0,79), test 0,7876 vs 0,7866 (p 0,88), +16,8 fitur (20/23, p < 0,001). `T` vcal turun 0,33 -> 0,08 sesuai niat. Gagal sebagai metode; dipakai di Diskusi butir 1: jadwal yang benar-benar turun pun tidak menambah akurasi, karena V statis + move sudah mendapat efek eksploitasi dari langkah KMA yang mengecil.

---

## V. Experimental Setup

### A. Datasets
- Tabel 27 dataset: nama, jumlah sampel, fitur, kelas, kelompok.
  - 12 baseline BKMA: BreastCancer (9 fitur, kolom ID dibuang), BreastEW, Exactly, HeartEW, Ionosphere, KrVsKpEW, PenglungEW, Sonar, Vote, Wine, Zoo, Toxicity.
  - 7 tambahan yang melengkapi 18 UCI Mafarja: CongressEW (434 baris), Exactly2, Lymphography, M-of-n, SpectEW, Tic-tac-toe, WaveformEW.
  - 8 high-dim (100-7129 fitur): Hill-valley, Arrhythmia, Madelon, Colon, Lung, GLIOMA, Prostate_GE, ALLAML.
- Catatan: jumlah kelas PenglungEW dan Zoo = 7 (UCI), berbeda dari tabel BKMA.

### B. Protocol
- Split acak tiga bagian sama besar (train/val/test), dipasangkan per run untuk semua varian. Fitness pada validation; akurasi test dari mask terbaik yang tersimpan.
- KNN k=5, Minkowski p=2, MinMax fit di train. alpha = 0,99. Anggaran 1000 evaluasi, tanpa early stop.
- 30 run per konfigurasi (seed 30-59), dua gelombang 15 run.
- Pembanding (implementasi ulang, anggaran tepat 1000): BPSO (S2, pop 30) `kennedy1997discrete`, `mirjalili2013svshaped`; bGWO2 (pop 8) `emary2016bgwo`; BHHO-TV4 (V + complement, pop 10) `chantar2021bhhotvs`; BDA-TVS3 (pop 10) `mafarja2018bda`. Populasi mengikuti paper sumber. [NOTE: bobot DA dari kode BDA Mirjalili, belum dicek ke sumber.]

### C. Statistics
- RQ1: Wilcoxon signed-rank atas rata-rata per dataset (n = 27), Holm atas 8 uji (2 rule x 2 famili x test/val). Laporkan juga menang x/27.
- Per dataset: Wilcoxon atas 30 run berpasangan, Holm per dataset dan rule.
- Lintas varian: Friedman + peringkat rata-rata.
- `derrac2011tutorial`.

### D. Platform
- Kaggle CPU-only, 4 vCPU, Xeon @ 2.2 GHz atau EPYC 7B12 (per sesi, tercatat di CSV). Akurasi deterministik lintas CPU (dicek). Waktu hanya sebanding dalam CPU yang sama; tandai 10 dataset BKMA gelombang 1 yang berjalan di EPYC.

---

## VI. Results

### A. Replication of BKMA (pop 10, stage 1, 12 datasets, 15 runs)
- Semua varian mengalahkan KNN tanpa seleksi fitur (sesuai BKMA).
- TVS vs statis: tidak beda (selisih test +0,0013 Elitist, -0,0016 Standard; Wilcoxon 96 sel p = 0,30).
- TVV `tau_max = 4` lebih buruk dari statis (p = 0,0002; Elitist -0,0116).
- Friedman: Elitist signifikan (p = 0,0001), Standard tidak (p = 0,12).

### B. RQ1: TV vs static (pop 5, 27 datasets, 30 runs)
- Tabel utama: selisih TV - statis per rule x famili, test dan val, menang x/27, p mentah, p Holm.

| Rule | Family | Δ test | Δ val | Holm (test / val) |
|---|---|---|---|---|
| Standard | S | -0,0006 | -0,0017 | n.s. / 0,12 |
| Standard | V | -0,0013 | -0,0017 | n.s. / n.s. |
| Elitist | S | +0,0030 | +0,0025 | 1 / n.s. |
| Elitist | V | **+0,0051** (22/27) | **+0,0053** (21/27) | **0,007 / 0,021** |

- High-dim saja (n = 8): tidak ada yang signifikan; Elitist V +0,0031 (5/8). TV menaikkan fraksi fitur +0,01 s.d. +0,04.
- Tanpa 4 dataset tuning (n = 23): Elitist V test +0,0043 (18/23, Holm 0,048), val +0,0045 (Holm 0,071); lainnya tidak signifikan. Arah bertahan, kekuatan bukti di batas.
- Friedman 16 TF (test, 27 dataset): Standard p = 0,045 (V1 peringkat terbaik 5,98), Elitist p = 0,098 (TVV1 terbaik 6,07).
- [NOTE: tabel lengkap di `paper/tables.md` (`python -m src.analysis.paper_tables`).]

### C. RQ3: Rule and curve family dominate
- High-dim: Standard + S (statis atau TV) memilih ~50% fitur, test ~0,68 = setara KNN semua fitur (0,675). Elitist dan V memilih ~2-8% fitur dan di peringkat atas.
- Sebab struktural: `d` = posisi di [0, 1] -> S-shaped `T >= 0,5`. Pola sama di pembanding: BPSO (S2) dan BDA-TVS3 memilih ~47% fitur di high-dim; BHHO-TV4 (V + complement) 3,9%.
- Gambar: test_acc vs fraksi fitur per varian (high-dim), warna = rule, bentuk = famili.

### D. RQ2: Does the TV schedule produce exploration-to-exploitation in KMA?
- Lintasan rata-rata `T`, densitas mask, keragaman populasi per bin progres (`dpilot`, 4 dataset x 10 seed):
  - `position`: TVV `T` naik 0,12 -> 0,73; densitas mask 0,03 -> 0,62.
  - `move` + TVV: peluang flip naik di akhir (tau 4 Elitist 0,064 -> 0,32).
  - `move` + V1 statis: turun 0,23 -> 0,05; statis yang justru eksplorasi -> eksploitasi, karena langkah KMA mengecil sendiri.
  - `move` + S/TVS: `T` ~0,5 sepanjang run (bit acak).
- Interpretasi: pembagi tau yang mengecil (faktor 400 dari 4 ke 0,01) membesarkan `|d|/tau`, dan di KMA `|d|` tidak turun dari besar ke kecil seperti velocity PSO; hasilnya T naik, bukan turun.
- Gambar: panel lintasan `T` (TV vs statis, tiga tafsir `d`).

### E. Step-calibrated schedule (negative control)
- Pilot (4 dataset tuning, seed 0-9): Elitist vcal 0,4:0,05 val 0,8989 / test 0,8325 vs v1-move 0,8798 / 0,8116, didorong Exactly; tanpa Exactly setara.
- Konfirmasi (23 dataset non-tuning, seed 30-44, Elitist, move): val 0,8703 vs 0,8706 (11/23, p 0,79), test 0,7876 vs 0,7866 (11/23, p 0,88), +16,8 fitur (20/23, p < 0,001). `T` vcal turun 0,33 -> 0,08; v1-move 0,14 -> 0,11.
- Gambar: lintasan `T` vcal vs v1-move vs tvv1-move (`vcal_kaggle_t_sharp.png`, `vcal23_kaggle.csv`).

### H. Ablation without a transfer function
- [NOTE: isi dari `ablation_id_s30.csv`: BKMA-SID/EID vs varian statis terbaik per rule dan vs rata-rata statis, Wilcoxon atas rata-rata per dataset; fraksi fitur, terutama di high-dim (Standard + `id` diperkirakan memilih ~50% fitur seperti Standard + S jika posisi berkisar di sekitar 0,5).]

### F. RQ4: Comparison with other binary metaheuristics
- Wakil BKMA dipilih dari gelombang 1 berdasarkan val rata-rata (v1 Standard), diuji di gelombang 2 (hindari bias seleksi).
- Rata-rata test 27 dataset, 30 run: BPSO 0,7964; BHHO-TV4 0,7948; BGWO 0,7947; BDA-TVS3 0,7933; BKMA v1-S 0,7925; KNN semua fitur 0,7746.
- Gelombang 2, v1-S - pembanding (test): BPSO -0,0024, BGWO -0,0002, BHHO-TV4 -0,0003, BDA-TVS3 -0,0006; semua Holm 1 -> setara.
- Fraksi fitur: v1-S 0,26; BPSO 0,44; BDA 0,46; BGWO 0,25; BHHO 0,21.
- High-dim: BHHO-TV4 terkuat (0,707); Elitist TVV4 kompetitif dengan subset jauh lebih kecil dari BPSO/BDA.

### G. Computational cost
- Tabel waktu dalam CPU yang sama (Xeon, 17 dataset): BHHO 14,6 s; BGWO 15,4; BKMA v4 16,3; BPSO 16,6; BDA 17,6; BKMA s1 21,2. Overhead KMA ~1 s (~5% dari `proc_time`); sisanya biaya KNN, yang bergantung pada ukuran mask selama pencarian.
- Ukuran biaya utama = anggaran evaluasi (1000; BKMA ~1043).

---

## VII. Discussion

1. **Kenapa TV tidak membantu di KMA.** Jadwal TV dirancang untuk besaran velocity. Di KMA, besaran `d` (posisi atau langkah) tidak punya pola besar -> kecil yang bisa dipakai jadwal; langkah yang mengecil alami sudah memberi efek eksploitasi pada V statis. Implikasi umum: sebelum memindah TV ke pembawa baru, periksa lintasan `T`, bukan hanya akurasi akhir.
2. **Kenapa Elitist V satu-satunya yang naik.** Elitist menyalin bit `X_best` dengan peluang `T`, jadi `T` yang naik di akhir = lebih banyak salinan bit terbaik = eksploitasi tambahan; kebetulan searah dengan tujuan. Di Standard, `T` naik = lebih banyak fitur, merugikan. [NOTE: ini dugaan; cek dengan densitas mask per rule.]
3. **Rule > TF**, sejalan dengan `lemusromani2023binarization` dan `thaher2021tlbo`, sekarang pada seleksi fitur dan pembawa velocity-free.
4. **Tafsir `d` adalah keputusan desain yang tersembunyi.** Literatur tidak konsisten; tafsir posisi + S + Standard gagal menyaring di high-dim, baik di BKMA maupun di BPSO/BDA pada protokol ini.
5. **Posisi BKMA:** setara dengan pembanding yang umum, subset lebih kecil dari BPSO/BDA; bukan algoritma yang unggul.
6. **Adaptasi di tingkat binarisasi tidak mengalahkan Elitist V tetap**, baik jadwal TV, jadwal terkalibrasi (`vcal`), maupun selector RL di literatur (`becerrarozas2022bqsa`). Pesan untuk praktik: pilih rule dan famili kurva dulu; jadwal dan selector adaptif memberi tambahan kecil atau tidak sama sekali, dengan biaya kompleksitas dan waktu.
7. **Protokol menentukan klaim.** Paper dengan klaim akurasi sangat tinggi di high-dim sering melaporkan estimasi yang juga memandu pencarian; dengan test terpisah, celah val 0,81 vs test 0,69 di microarray muncul seperti yang diperkirakan `kohavi1995wrapper`, `reunanen2003overfitting`. Perbandingan antar metode hanya sah pada protokol yang sama; itulah alasan pembanding diimplementasi ulang.

## VIII. Threats to Validity / Limitations

- Setelan pop 5, tahap, dan `tau_max = 0,5` dipilih pada 4 dataset tuning (seed terpisah); laporkan hasil tanpa keempatnya.
- Hanya satu anggaran (1000). Paper KMA asli memakai anggaran jauh lebih besar untuk masalah multimodal; adaptasi populasi tahap 2 hampir tidak aktif pada anggaran ini.
- Fitness berisik karena rule stokastik; tidak ada seed per evaluasi.
- High-dim: n = 8 dataset, split test microarray 16-34 sampel, val ~0,81 vs test ~0,69 (overfit ke split validasi).
- Satu classifier (KNN k=5); satu split hold-out per run, bukan cross-validation.
- Pembanding diimplementasi ulang; bobot BDA dari kode referensi, belum diverifikasi.
- Waktu bergantung CPU Kaggle per sesi.

## IX. Conclusion

- Jawaban singkat RQ1-RQ4.
  - RQ1: TV setara statis di 3 dari 4 pasangan rule-famili; Elitist V naik kecil tapi konsisten.
  - RQ2: tidak; `T` naik di akhir run di semua tafsir `d` yang diuji.
  - RQ3: rule dan famili kurva jauh lebih menentukan daripada jadwal.
  - RQ4: BKMA setara dengan BPSO, BGWO, BHHO-TV4, BDA-TVS3.
- Kerja lanjutan: panduan filter (ReliefF, dihitung hanya di split training, evaluasi tambahan dihitung dalam anggaran) untuk high-dim `wang2025rretso`, `yong2022ifa`; skema binarisasi tetap per kelompok KMA (big male / female / small male) sebagai alternatif murah selector RL; anggaran lebih besar dengan tahap 2 aktif (dengan risiko overfitting `loughrey_earlystop`); cross-validation di dalam fitness; rule lain (Roulette Elitist).

---

## Lampiran / bahan yang perlu disiapkan

- [x] Tabel per dataset TV vs statis (`paper/tables.md`; mean saja, sd belum).
- [x] Hasil tanpa 4 dataset tuning (`tab:rq1`).
- [x] Friedman + peringkat untuk setup utama (`tab:friedman`).
- [ ] Hasil ablasi `id` (Kaggle) dan tabelnya.
- [ ] Entri `.bib` untuk [20]-[28] (metadata sebagian belum terverifikasi).
- [ ] Seragamkan label tabel ke konvensi BKMA-SS1 … BKMA-ETVV4 (setelah penamaan dikonfirmasi).
- [ ] Gambar kurva TF dengan rentang `d` aktual.
- [ ] Gambar lintasan `T` / densitas / keragaman (dari `dpilot` atau diagnostik setup utama).
- [ ] Tabel waktu dengan footnote CPU.
- [ ] Verifikasi metadata bib (penulis, volume, DOI) untuk `chu_bquatre`, `li2024bgoatvg`, `chaudhuri2021bcsa`, `imani_nmfsga`.
