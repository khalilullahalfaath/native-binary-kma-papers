## Feature selection on the 23 non-tuning datasets: mean validation and test accuracy and fraction of features selected (30 runs per dataset, budget 1000)

| Method (init) | Low val | Low test | Low frac | High val | High test | High frac |
|---|---|---|---|---|---|---|
| NBKMA (log) | 0.9091 | **0.8655** | 0.397 | **0.8521** | **0.7014** | 0.077 |
| NBKMA (unif.) | **0.9092** | 0.8649 | 0.432 | 0.8059 | 0.6857 | 0.228 |
| BKMA-SV1 (log) | 0.9010 | 0.8594 | 0.380 | 0.8227 | 0.6798 | 0.051 |
| BKMA-SV1 (unif.) | 0.9016 | 0.8598 | 0.403 | 0.8117 | 0.6875 | 0.082 |
| BKMA-ES1 (log) | 0.8990 | 0.8556 | 0.406 | 0.8114 | 0.6783 | 0.044 |
| BKMA-ES1 (unif.) | 0.9000 | 0.8576 | 0.416 | 0.8108 | 0.6814 | 0.050 |
| BPSO (log) | 0.9089 | 0.8652 | 0.433 | 0.7725 | 0.6760 | 0.279 |
| BPSO (unif.) | 0.9092 | 0.8627 | 0.434 | 0.7604 | 0.6794 | 0.469 |
| BGWO (log) | 0.8983† | 0.8616 | 0.346 | 0.8371 | 0.6976 | 0.087 |
| BGWO (unif.) | 0.9018† | 0.8641 | 0.341 | 0.8255 | 0.6865 | 0.120 |
| BHHO-TV4 (log) | 0.9001† | 0.8584 | 0.323 | 0.8432 | 0.6919 | 0.033 |
| BHHO-TV4 (unif.) | 0.9001† | 0.8585 | 0.326 | 0.8357 | 0.6939 | 0.044 |
| BDA-TVS3 (log) | 0.9052 | 0.8577 | 0.456 | 0.7617 | 0.6775 | 0.357 |
| BDA-TVS3 (unif.) | 0.9053 | 0.8604 | 0.453 | 0.7536 | 0.6794 | 0.477 |
| (1+1)-EA (log) | 0.9085 | 0.8651 | 0.402 | 0.7909 | 0.6669 | 0.116 |
| (1+1)-EA (unif.) | 0.9079 | 0.8610 | 0.402 | 0.7482 | 0.6773 | 0.338 |
| Random search (log) | 0.8937 | 0.8563 | 0.469 | 0.7968 | 0.6704 | 0.057 |
| Random search (unif.) | 0.8975 | 0.8564 | 0.472 | 0.7496 | 0.6772 | 0.483 |

Mean over datasets of the per-dataset means; best accuracy in bold. † NBKMA (log) significantly better, ‡ significantly worse (Wilcoxon over datasets, Holm over the 34 val/test comparisons within each group). Init: log = log-uniform density in [1/n, 1]; unif. = the default of each method.

```latex
\begin{table*}[!t]
\centering
\scriptsize
\caption{Feature selection on the 23 non-tuning datasets: mean validation and test accuracy and fraction of features selected (30 runs per dataset, budget 1000)}
\label{tab:p2_fs}
\begin{tabular}{lrrrrrr}
\toprule
 & \multicolumn{3}{c}{Low-dim (13, $<$100 features)} & \multicolumn{3}{c}{High-dim (10, $\ge$100)} \\
\cmidrule(lr){2-4}\cmidrule(lr){5-7}
Method (init) & Val & Test & Frac & Val & Test & Frac \\
\midrule
NBKMA (log) & 0.9091 & \textbf{0.8655} & 0.397 & \textbf{0.8521} & \textbf{0.7014} & 0.077 \\
NBKMA (unif.) & \textbf{0.9092} & 0.8649 & 0.432 & 0.8059 & 0.6857 & 0.228 \\
BKMA-SV1 (log) & 0.9010 & 0.8594 & 0.380 & 0.8227 & 0.6798 & 0.051 \\
BKMA-SV1 (unif.) & 0.9016 & 0.8598 & 0.403 & 0.8117 & 0.6875 & 0.082 \\
BKMA-ES1 (log) & 0.8990 & 0.8556 & 0.406 & 0.8114 & 0.6783 & 0.044 \\
BKMA-ES1 (unif.) & 0.9000 & 0.8576 & 0.416 & 0.8108 & 0.6814 & 0.050 \\
BPSO (log) & 0.9089 & 0.8652 & 0.433 & 0.7725 & 0.6760 & 0.279 \\
BPSO (unif.) & 0.9092 & 0.8627 & 0.434 & 0.7604 & 0.6794 & 0.469 \\
BGWO (log) & 0.8983$^\dagger$ & 0.8616 & 0.346 & 0.8371 & 0.6976 & 0.087 \\
BGWO (unif.) & 0.9018$^\dagger$ & 0.8641 & 0.341 & 0.8255 & 0.6865 & 0.120 \\
BHHO-TV4 (log) & 0.9001$^\dagger$ & 0.8584 & 0.323 & 0.8432 & 0.6919 & 0.033 \\
BHHO-TV4 (unif.) & 0.9001$^\dagger$ & 0.8585 & 0.326 & 0.8357 & 0.6939 & 0.044 \\
BDA-TVS3 (log) & 0.9052 & 0.8577 & 0.456 & 0.7617 & 0.6775 & 0.357 \\
BDA-TVS3 (unif.) & 0.9053 & 0.8604 & 0.453 & 0.7536 & 0.6794 & 0.477 \\
(1+1)-EA (log) & 0.9085 & 0.8651 & 0.402 & 0.7909 & 0.6669 & 0.116 \\
(1+1)-EA (unif.) & 0.9079 & 0.8610 & 0.402 & 0.7482 & 0.6773 & 0.338 \\
Random search (log) & 0.8937 & 0.8563 & 0.469 & 0.7968 & 0.6704 & 0.057 \\
Random search (unif.) & 0.8975 & 0.8564 & 0.472 & 0.7496 & 0.6772 & 0.483 \\
\bottomrule
\end{tabular}
\par\smallskip\parbox{\linewidth}{\scriptsize Mean over datasets of the per-dataset means; best accuracy in bold. $^\dagger$ NBKMA (log) significantly better, $^\ddagger$ significantly worse (Wilcoxon over datasets, Holm over the 34 val/test comparisons within each group). Init: log = log-uniform density in [1/n, 1]; unif. = the default of each method.}
\end{table*}
```

## SCP and MKP: mean gap (%) to the optimum (SCP) or best-known value (MKP), budget 1000 evaluations, 30 runs per instance

| Method (init) | SCP repair (45) | MKP repair (270) | SCP penalty (45) | MKP penalty (270) |
|---|---|---|---|---|
| NBKMA (log) | 4.22 | 1.40 | 3232.40 | 14.12 |
| NBKMA (unif.) | **3.09‡** | **1.23‡** | 4164.92 | 13.77‡ |
| BKMA-SV1 (log) | 9.62† | 1.65† | -- | -- |
| BKMA-SV1 (unif.) | 10.57† | 1.64† | -- | -- |
| BKMA-ES1 (log) | 15.63† | 1.99† | -- | -- |
| BKMA-ES1 (unif.) | 8.02† | 1.85† | -- | -- |
| BPSO (log) | 11.73† | 2.15† | -- | -- |
| BPSO (unif.) | 33.27† | 4.10† | -- | -- |
| BGWO (log) | 31.20† | 1.70† | **2997.24** | 13.35‡ |
| BGWO (unif.) | 18.82† | 2.29† | 5039.84 | **12.69‡** |
| BHHO-TV4 (log) | 16.54† | 1.72† | 3949.83† | 19.68† |
| BHHO-TV4 (unif.) | 52.12† | 2.62† | 4042.17† | 20.35† |
| BDA-TVS3 (log) | 22.41† | 2.44† | -- | -- |
| BDA-TVS3 (unif.) | 37.41† | 4.48† | -- | -- |
| (1+1)-EA (log) | 87.47† | 2.54† | 8432.97† | 12.72‡ |
| (1+1)-EA (unif.) | 38.54† | 4.12† | 30484.48† | 12.83‡ |
| Random search (log) | 5.51† | 1.75† | -- | -- |
| Random search (unif.) | 48.11† | 5.26† | -- | -- |

Number of instances in parentheses; lowest gap in bold; -- not run. † NBKMA (log) significantly lower gap, ‡ significantly higher (Wilcoxon over per-instance means, Holm within each column). Repair: Baldwinian (Beasley-Chu for SCP, Chu-Beasley pseudo-utility for MKP). MKP gaps can be negative where a run beats the best-known value.

```latex
\begin{table*}[!t]
\centering
\scriptsize
\caption{SCP and MKP: mean gap (\%) to the optimum (SCP) or best-known value (MKP), budget 1000 evaluations, 30 runs per instance}
\label{tab:p2_cop}
\begin{tabular}{lrrrr}
\toprule
Method (init) & SCP repair (45) & MKP repair (270) & SCP penalty (45) & MKP penalty (270) \\
\midrule
NBKMA (log) & 4.22 & 1.40 & 3232.40 & 14.12 \\
NBKMA (unif.) & \textbf{3.09$^\ddagger$} & \textbf{1.23$^\ddagger$} & 4164.92 & 13.77$^\ddagger$ \\
BKMA-SV1 (log) & 9.62$^\dagger$ & 1.65$^\dagger$ & -- & -- \\
BKMA-SV1 (unif.) & 10.57$^\dagger$ & 1.64$^\dagger$ & -- & -- \\
BKMA-ES1 (log) & 15.63$^\dagger$ & 1.99$^\dagger$ & -- & -- \\
BKMA-ES1 (unif.) & 8.02$^\dagger$ & 1.85$^\dagger$ & -- & -- \\
BPSO (log) & 11.73$^\dagger$ & 2.15$^\dagger$ & -- & -- \\
BPSO (unif.) & 33.27$^\dagger$ & 4.10$^\dagger$ & -- & -- \\
BGWO (log) & 31.20$^\dagger$ & 1.70$^\dagger$ & \textbf{2997.24} & 13.35$^\ddagger$ \\
BGWO (unif.) & 18.82$^\dagger$ & 2.29$^\dagger$ & 5039.84 & \textbf{12.69$^\ddagger$} \\
BHHO-TV4 (log) & 16.54$^\dagger$ & 1.72$^\dagger$ & 3949.83$^\dagger$ & 19.68$^\dagger$ \\
BHHO-TV4 (unif.) & 52.12$^\dagger$ & 2.62$^\dagger$ & 4042.17$^\dagger$ & 20.35$^\dagger$ \\
BDA-TVS3 (log) & 22.41$^\dagger$ & 2.44$^\dagger$ & -- & -- \\
BDA-TVS3 (unif.) & 37.41$^\dagger$ & 4.48$^\dagger$ & -- & -- \\
(1+1)-EA (log) & 87.47$^\dagger$ & 2.54$^\dagger$ & 8432.97$^\dagger$ & 12.72$^\ddagger$ \\
(1+1)-EA (unif.) & 38.54$^\dagger$ & 4.12$^\dagger$ & 30484.48$^\dagger$ & 12.83$^\ddagger$ \\
Random search (log) & 5.51$^\dagger$ & 1.75$^\dagger$ & -- & -- \\
Random search (unif.) & 48.11$^\dagger$ & 5.26$^\dagger$ & -- & -- \\
\bottomrule
\end{tabular}
\par\smallskip\parbox{\linewidth}{\scriptsize Number of instances in parentheses; lowest gap in bold; -- not run. $^\dagger$ NBKMA (log) significantly lower gap, $^\ddagger$ significantly higher (Wilcoxon over per-instance means, Holm within each column). Repair: Baldwinian (Beasley-Chu for SCP, Chu-Beasley pseudo-utility for MKP). MKP gaps can be negative where a run beats the best-known value.}
\end{table*}
```

## SCP and MKP with each algorithm at its better initialization: mean gap (%)

| Method | SCP repair (45) | MKP repair (270) | SCP penalty (45) | MKP penalty (270) | SCP 10k (7) | MKP 10k (9) |
|---|---|---|---|---|---|---|
| NBKMA | **3.09 (U)** | **1.23 (U)** | 3232.40 (L) | 13.77 (U) | **1.96 (U)** | **1.39 (U)** |
| BKMA-SV1 | 9.62 (L)† | 1.64 (U)† | -- | -- | -- | -- |
| BKMA-ES1 | 8.02 (U)† | 1.85 (U)† | -- | -- | -- | -- |
| BPSO | 11.73 (L)† | 2.15 (L)† | -- | -- | -- | -- |
| BGWO | 18.82 (U)† | 1.70 (L)† | **2997.24 (L)** | **12.69 (U)‡** | 10.54 (U)† | 2.49 (L)† |
| BHHO-TV4 | 16.54 (L)† | 1.72 (L)† | 3949.83 (L)† | 19.68 (L)† | 13.37 (L)† | 2.61 (L)† |
| BDA-TVS3 | 22.41 (L)† | 2.44 (L)† | -- | -- | -- | -- |
| (1+1)-EA | 38.54 (U)† | 2.54 (L)† | 8432.97 (L)† | 12.72 (L)‡ | 5.94 (U)† | 1.98 (L)† |
| Random search | 5.51 (L)† | 1.75 (L)† | -- | -- | -- | -- |

(U) uniform or (L) log initialization, whichever gave the lower mean gap for that algorithm in that column; number of instances in parentheses; 10k = 10000 evaluations on one instance per SCP set and MKP class; lowest gap in bold; -- not run. † NBKMA significantly lower gap than the comparator, ‡ significantly higher (Wilcoxon over per-instance means, Holm within each column). The initialization was chosen after the runs, on these instances, for every algorithm alike.

```latex
\begin{table*}[!t]
\centering
\scriptsize
\caption{SCP and MKP with each algorithm at its better initialization: mean gap (\%)}
\label{tab:p2_best}
\begin{tabular}{lrrrrrr}
\toprule
Method & SCP repair (45) & MKP repair (270) & SCP penalty (45) & MKP penalty (270) & SCP 10k (7) & MKP 10k (9) \\
\midrule
NBKMA & \textbf{3.09 (U)} & \textbf{1.23 (U)} & 3232.40 (L) & 13.77 (U) & \textbf{1.96 (U)} & \textbf{1.39 (U)} \\
BKMA-SV1 & 9.62 (L)$^\dagger$ & 1.64 (U)$^\dagger$ & -- & -- & -- & -- \\
BKMA-ES1 & 8.02 (U)$^\dagger$ & 1.85 (U)$^\dagger$ & -- & -- & -- & -- \\
BPSO & 11.73 (L)$^\dagger$ & 2.15 (L)$^\dagger$ & -- & -- & -- & -- \\
BGWO & 18.82 (U)$^\dagger$ & 1.70 (L)$^\dagger$ & \textbf{2997.24 (L)} & \textbf{12.69 (U)$^\ddagger$} & 10.54 (U)$^\dagger$ & 2.49 (L)$^\dagger$ \\
BHHO-TV4 & 16.54 (L)$^\dagger$ & 1.72 (L)$^\dagger$ & 3949.83 (L)$^\dagger$ & 19.68 (L)$^\dagger$ & 13.37 (L)$^\dagger$ & 2.61 (L)$^\dagger$ \\
BDA-TVS3 & 22.41 (L)$^\dagger$ & 2.44 (L)$^\dagger$ & -- & -- & -- & -- \\
(1+1)-EA & 38.54 (U)$^\dagger$ & 2.54 (L)$^\dagger$ & 8432.97 (L)$^\dagger$ & 12.72 (L)$^\ddagger$ & 5.94 (U)$^\dagger$ & 1.98 (L)$^\dagger$ \\
Random search & 5.51 (L)$^\dagger$ & 1.75 (L)$^\dagger$ & -- & -- & -- & -- \\
\bottomrule
\end{tabular}
\par\smallskip\parbox{\linewidth}{\scriptsize (U) uniform or (L) log initialization, whichever gave the lower mean gap for that algorithm in that column; number of instances in parentheses; 10k = 10000 evaluations on one instance per SCP set and MKP class; lowest gap in bold; -- not run. $^\dagger$ NBKMA significantly lower gap than the comparator, $^\ddagger$ significantly higher (Wilcoxon over per-instance means, Holm within each column). The initialization was chosen after the runs, on these instances, for every algorithm alike.}
\end{table*}
```

## Repair results per SCP set and MKP class (m.n): mean gap (%) of NBKMA and of the best comparator in that class (any init)

| Class | n | NBKMA (unif.) | NBKMA (log) | Best other | Gap | W/L U | W/L L |
|---|---|---|---|---|---|---|---|
| SCP set 4 | 10 | 2.46 | 3.74 | Random search (log) | 5.53 | 10/0 | 10/0 |
| SCP set 5 | 10 | 3.05 | 4.24 | Random search (log) | 5.57 | 10/0 | 9/1 |
| SCP set 6 | 5 | 3.41 | 4.15 | Random search (log) | 5.12 | 4/1 | 4/1 |
| SCP set A | 5 | 3.13 | 4.27 | Random search (log) | 4.98 | 5/0 | 4/1 |
| SCP set B | 5 | 2.90 | 4.37 | Random search (log) | 5.76 | 4/1 | 4/1 |
| SCP set C | 5 | 3.78 | 5.31 | Random search (log) | 6.88 | 5/0 | 5/0 |
| SCP set D | 5 | 3.57 | 3.94 | Random search (log) | 4.61 | 4/1 | 2/3 |
| MKP 5.100 | 30 | 0.69 | 0.86 | BKMA-SV1 (log) | 1.00 | 22/8 | 21/9 |
| MKP 5.250 | 30 | 0.77 | 0.89 | BKMA-SV1 (unif.) | 1.11 | 25/5 | 25/5 |
| MKP 5.500 | 30 | 0.71 | 0.75 | BGWO (log) | 0.76 | 9/21 | 13/17 |
| MKP 10.100 | 30 | 1.35 | 1.62 | BKMA-SV1 (unif.) | 1.90 | 23/7 | 26/4 |
| MKP 10.250 | 30 | 1.34 | 1.54 | BKMA-SV1 (log) | 1.78 | 30/0 | 28/2 |
| MKP 10.500 | 30 | 1.04 | 1.11 | BGWO (log) | 1.10 | 12/18 | 10/20 |
| MKP 30.100 | 30 | 1.64 | 1.88 | BKMA-SV1 (unif.) | 2.10 | 26/4 | 24/6 |
| MKP 30.250 | 30 | 1.87 | 2.08 | BHHO-TV4 (log) | 2.37 | 25/5 | 28/2 |
| MKP 30.500 | 30 | 1.65 | 1.85 | BGWO (log) | 1.93 | 16/14 | 13/17 |

W/L U, W/L L: instances where NBKMA (uniform, log) has a lower / higher mean gap than the best comparator.

```latex
\begin{table*}[!t]
\centering
\scriptsize
\caption{Repair results per SCP set and MKP class (m.n): mean gap (\%) of NBKMA and of the best comparator in that class (any init)}
\label{tab:p2_class}
\begin{tabular}{lrrrlrrr}
\toprule
Class & n & NBKMA (unif.) & NBKMA (log) & Best other & Gap & W/L U & W/L L \\
\midrule
SCP set 4 & 10 & 2.46 & 3.74 & Random search (log) & 5.53 & 10/0 & 10/0 \\
SCP set 5 & 10 & 3.05 & 4.24 & Random search (log) & 5.57 & 10/0 & 9/1 \\
SCP set 6 & 5 & 3.41 & 4.15 & Random search (log) & 5.12 & 4/1 & 4/1 \\
SCP set A & 5 & 3.13 & 4.27 & Random search (log) & 4.98 & 5/0 & 4/1 \\
SCP set B & 5 & 2.90 & 4.37 & Random search (log) & 5.76 & 4/1 & 4/1 \\
SCP set C & 5 & 3.78 & 5.31 & Random search (log) & 6.88 & 5/0 & 5/0 \\
SCP set D & 5 & 3.57 & 3.94 & Random search (log) & 4.61 & 4/1 & 2/3 \\
MKP 5.100 & 30 & 0.69 & 0.86 & BKMA-SV1 (log) & 1.00 & 22/8 & 21/9 \\
MKP 5.250 & 30 & 0.77 & 0.89 & BKMA-SV1 (unif.) & 1.11 & 25/5 & 25/5 \\
MKP 5.500 & 30 & 0.71 & 0.75 & BGWO (log) & 0.76 & 9/21 & 13/17 \\
MKP 10.100 & 30 & 1.35 & 1.62 & BKMA-SV1 (unif.) & 1.90 & 23/7 & 26/4 \\
MKP 10.250 & 30 & 1.34 & 1.54 & BKMA-SV1 (log) & 1.78 & 30/0 & 28/2 \\
MKP 10.500 & 30 & 1.04 & 1.11 & BGWO (log) & 1.10 & 12/18 & 10/20 \\
MKP 30.100 & 30 & 1.64 & 1.88 & BKMA-SV1 (unif.) & 2.10 & 26/4 & 24/6 \\
MKP 30.250 & 30 & 1.87 & 2.08 & BHHO-TV4 (log) & 2.37 & 25/5 & 28/2 \\
MKP 30.500 & 30 & 1.65 & 1.85 & BGWO (log) & 1.93 & 16/14 & 13/17 \\
\bottomrule
\end{tabular}
\par\smallskip\parbox{\linewidth}{\scriptsize W/L U, W/L L: instances where NBKMA (uniform, log) has a lower / higher mean gap than the best comparator.}
\end{table*}
```

## Budget sensitivity (repair): mean gap (%) after 1000 and 10000 evaluations on one instance per SCP set (7) and per MKP class (9)

| Method (init) | SCP 1000 | SCP 10000 | MKP 1000 | MKP 10000 |
|---|---|---|---|---|
| NBKMA (log) | 4.13 | 2.49 | 2.39 | 1.96 |
| NBKMA (unif.) | 2.94 | 1.96 | 1.85 | 1.39 |
| BGWO (log) | 28.98 | 25.42 | 3.39 | 2.49 |
| BGWO (unif.) | 18.23 | 10.54 | 4.23 | 3.16 |
| BHHO-TV4 (log) | 16.15 | 13.37 | 3.26 | 2.61 |
| BHHO-TV4 (unif.) | 50.89 | 39.50 | 5.77 | 4.80 |
| (1+1)-EA (log) | 97.90 | 9.48 | 4.37 | 1.98 |
| (1+1)-EA (unif.) | 41.27 | 5.94 | 4.66 | 2.51 |



```latex
\begin{table}[!t]
\centering
\scriptsize
\caption{Budget sensitivity (repair): mean gap (\%) after 1000 and 10000 evaluations on one instance per SCP set (7) and per MKP class (9)}
\label{tab:p2_sens}
\begin{tabular}{lrrrr}
\toprule
Method (init) & SCP 1000 & SCP 10000 & MKP 1000 & MKP 10000 \\
\midrule
NBKMA (log) & 4.13 & 2.49 & 2.39 & 1.96 \\
NBKMA (unif.) & 2.94 & 1.96 & 1.85 & 1.39 \\
BGWO (log) & 28.98 & 25.42 & 3.39 & 2.49 \\
BGWO (unif.) & 18.23 & 10.54 & 4.23 & 3.16 \\
BHHO-TV4 (log) & 16.15 & 13.37 & 3.26 & 2.61 \\
BHHO-TV4 (unif.) & 50.89 & 39.50 & 5.77 & 4.80 \\
(1+1)-EA (log) & 97.90 & 9.48 & 4.37 & 1.98 \\
(1+1)-EA (unif.) & 41.27 & 5.94 & 4.66 & 2.51 \\
\bottomrule
\end{tabular}
\end{table}
```
