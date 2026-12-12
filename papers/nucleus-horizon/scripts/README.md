# Scripts and data of the paper

`scripts/` holds the programs that produced the numbers, tables and figures of
`nucleus-horizon-twin-ladder.pdf` (and of the standalone copy of Section 14, `From_Nucleus_To_Horizon.pdf`).
`data/` holds the result files they wrote. Both are organised by section of the paper. `sNN_name` is Section NN of the 106-page and 108-page versions
(versions 1 and 2; 29 November and 1 December 2026). In the draft of 1 December 2026 three sections were inserted after Section 14,
and in the draft of 2 December 2026 a fourth after them; the text of the draft of 2 December 2026 is version 3 of the paper (3 December 2026, 145 pages).
In the drafts of 6 and 7 December 2026 a fifth section was inserted after them; the text of the draft of 7 December 2026 is version 4 of the paper (7 December 2026; 164 pages, one more than the draft because of the paragraph on version 4 in Section 1.6).
In the draft of 11 December 2026 two more sections were inserted after them, `sec_q_absorber` and `sec_r_motion`; its text is version 5 of the paper (11 December 2026; 186 pages, two more than the draft because of the paragraphs on versions 4 and 5 in Section 1.6).
Their directories are named after their source files (`sec_l_forces`, `sec_m_surface`, `sec_n_hawking`,
`sec_o_syk_open`, `sec_p_real_data`, `sec_q_absorber`, `sec_r_motion`), and the directories `s15_limiting`, `s16_fluid`, `s17_strings` were not renamed
(the table does not show version 5, in which they are Sections 22, 23, 24; see the entry of 11 December 2026 below):

| directory | section in the 106- and 108-page versions | section in the draft of 1 December 2026 (134 pages) | section in version 3 (the draft of 2 December 2026, 145 pages) | section in version 4 (the drafts of 6 and 7 December 2026, 155 and 163 pages; released with 164) |
|---|---|---|---|---|
| `s02_model_checks` .. `s14_path` | 2 .. 14 | 2 .. 14 | 2 .. 14 | 2 .. 14 |
| `sec_l_forces` | - | 15 (forces in the nucleus, strings, and the ladder) | 15 | 15 |
| `sec_m_surface` | - | 16 (surface tension) | 16 | 16 |
| `sec_n_hawking` | - | 17 (Hawking radiation, the interior, and black-hole statistics) | 17 | 17 |
| `sec_o_syk_open` | - | - | 18 (one open channel in the SYK model against the two-rail system) | 18 |
| `sec_p_real_data` | - | - | - | 19 (a search for predictions in experimental data) |
| `s15_limiting` | 15 | 18 | 19 | 20 |
| `s16_fluid` | 16 | 19 | 20 | 21 |
| `s17_strings` | 17 | 20 | 21 | 22 |

Section, table and figure numbers quoted below under the headings of 1 December 2026 are those of that draft; in the
draft of 2 December 2026 (version 3) the tables after Table 29 and the figures after Figure 14 moved by four and by two, and in
the draft of 6 December 2026 the tables after Table 33 moved by two more (no figure was added). In the draft of
7 December 2026 (version 4) Section 19 was revised: it has two more tables (35 and 36; the variance table is 37 and
the later tables moved by two), four figures (17 to 20; the later figures moved by four) and one more numbered
equation (85; the corrected variance formula is (87)).

Public copy of version 3 (3 December 2026). Of the four `sec_*` directories the public copy holds the scripts and
the result files, with these exceptions: the run logs (`*.log`, 18 files) are not stored; the eleven extracts of
ENDF/B-VIII.0 in `data/sec_n_hawking/endf_mf2/` are not stored (third-party data; fetch command under Section 17
below; SHA-256 values in `data/PUBLIC_INPUTS.sha256`); `data/sec_o_syk_open/zeta_side.npz` is not stored
(regenerated in 8 s by `zeta_side.py`; listed in `data/OMITTED_FILES.txt`). The two arrays
`data/sec_o_syk_open/one_syk30.npz` and `one_syk32.npz` (0.4 MB together) are stored, because regenerating them
needs a graphics processor with 85 GB of memory.

Public copy of version 4 (7 December 2026). `sec_p_real_data` holds 51 scripts and `data/sec_p_real_data` two
result files. No third-party data set of Section 19 is stored (the list, with sources, is under Section 19 below),
and no output of the scripts of the three studies is stored.

Public copy of version 5 (11 December 2026). `sec_q_absorber` holds 9 scripts and `sec_r_motion` 19. No output of
these scripts is stored (there is no `data/sec_q_absorber` or `data/sec_r_motion` until a script is run), and the
files of zeros that five of them read are not stored ("Input that is not stored" below). The scripts named in the
entry of 11 December 2026 below were run again on that day and reproduce the numbers quoted from them.
`common/small_figs_for_pdf.py` (new; needs `pillow`, `numpy`, `zopfli`) writes the copies of the PNG figures with
which the released PDFs of version 5 were built (palettes of at most 256 colours, pixel dimensions unchanged);
it computes no number of the paper, and `figs/` holds the figures as the plotting scripts wrote them.

Nothing here tests the Riemann Hypothesis; all zeta computations are inside the verified range of zeros.

Added to the repository on 30 November 2026 from the working folder of the computations. The file contents of
`data/` are the outputs of the original runs (24 to 29 November 2026), except where this file says otherwise.

Public copy (30 November 2026). This copy holds the scripts and the small result files only. Not included: the
intermediate arrays named under "Size" at the end of this file (75 MB; `data/OMITTED_FILES.txt` lists them, and the
sections below give the generating script for each group), the run logs (`*.log`, 187 files), and the copies of
public input data described under "Public input data" (to be fetched from their sources). Analysis and figure
scripts that read an omitted file need it regenerated or fetched first. Where the tables below name an omitted
file as an output, the file is produced by the script named but is not stored here.

## Requirements

- python 3.11 or later with `mpmath`, `numpy`, `scipy`, `matplotlib`.
- `python-flint` (0.9.0 was used; Arb ball arithmetic) for every script that imports `flint`: the generators of
  zeros, phases and time-delay grids in Sections 3, 4, 5.5, 11, 12, 13, 14, 15 and `form_factor.py` in Section 16.
- `sympy` (only `primerange`) for `s02_model_checks/model_spec_checks.py`, `ref_mc_1.py` and
  `s12_balance/rails_stats.py`.
- Versions of the original runs: python 3.14, mpmath 1.4, numpy 2.x, scipy 1.18, python-flint 0.9.0, sympy 1.14,
  matplotlib 3.11.
- Each original run was limited to 8 GB of resident memory; no script needs more.

Scripts locate `data/` relative to their own position, so they can be started from any directory:

    python scripts/s13_heavy/overlap.py

Scripts that take arguments say so in their first lines. Shell drivers (`*.sh`) take the interpreter from the
environment variable `PYTHON` (default `python`).

## Input that is not stored

| input | size | used by | how to obtain |
|---|---|---|---|
| first 10^6 zeta zeros, float64 `.npy` | 8 MB | `s04_coupled/cs_identities.py`, `s05_nucleus/spectra/analyze.py`, `s06_horizon/hm_toy.py`, `hm_identities.py`, `hm_figures.py`, `s07_zeta3/zeta3_ladder.py` (optional second argument), `s11_vacuum/casimir_check.py`, `vac_1e6.py` | `python scripts/common/make_zeros.py odlyzko zeros6 1000000 zeros1e6.npy` with Odlyzko's file `zeros6` from https://www-users.cse.umn.edu/~odlyzko/zeta_tables/ ; for tests, `make_zeros.py compute N out.npy` |
| `n-092_U_238.endf` (ENDF/B-VIII.0, MAT 9237) | 14.9 MB | `s05_nucleus/parse_mf2.py` | `python scripts/s05_nucleus/fetch_member.py <dir>` (HTTP range requests to the NNDC archive named in the script); sha256 `2843e227f5cb23dc3294afe216442f42eecabfd90c2919dbf233b58da3107510` |
| `pencil_T5000.npy` (mod-5 pencil table, 0 <= t <= 5000) | 20 MB | `s04_coupled/cs_pencil_analyse.py` | `python scripts/s04_coupled/cs_pencil_grid.py 5000 0.004 <nproc> pencil_T5000` (ran on 12 cores of a server); its analysis `data/s04_coupled/pencil.json` is stored |
| `zeros_1e6.npy` (zeros up to height 10^6, 1.75 million) | 14 MB | `s14_path/s4_lambda.py` | `python scripts/s14_path/s4_zeros_rs.py 1000000 zeros_1e6.npy` (see `run_queue_b.sh`); the six results `data/s14_path/rev1129/s4/lambda_a*.json` are stored |

No cache directory was copied. Also not copied: the working notes (`*.md`) that some comments cite by name
(`MODEL_SPEC.md`, `VACUUM.md`, `HEAVY_LIMIT.md`, ...; the corresponding text is the section of the paper), the
scripts that only edited the TeX source, two log files that contained only an interrupted run, the reference PDFs,
and `hm_toy_a0.25_T120.json` (a trial run written by an earlier version of `hm_toy.py`).

## Public input data

Of the four groups below only `u238_basic.json` is stored in the public copy. The other three are copies or
extracts of third-party files whose redistribution terms were not established (see the last column); they are to be
fetched from the source and placed at the path given. `data/PUBLIC_INPUTS.sha256` holds the SHA-256 of each file as
used in the original runs.

| file | source | terms |
|---|---|---|
| `data/s05_nucleus/u238_resonances.csv` (260 kB) | resolved resonance parameters (MF=2, MT=151) of U-238 extracted from ENDF/B-VIII.0 by `parse_mf2.py`; D. A. Brown et al., Nucl. Data Sheets 148 (2018) 1; https://www.nndc.bnl.gov/endf-b8.0/ ; retrieved 24 November 2026 | distributed by the National Nuclear Data Center without a licence file; cite the evaluation. NOT STORED: regenerate with `python scripts/s05_nucleus/fetch_member.py <dir>` and `python scripts/s05_nucleus/parse_mf2.py <dir>/n-092_U_238.endf data/s05_nucleus/u238_resonances.csv` |
| `data/s05_nucleus/u238_basic.json` | ground-state values from the IAEA LiveChart of Nuclides API (ENSDF, AME2020) and from H. Derrien et al., ORNL/TM-2005/241; each entry names its source | public data services; cite the evaluations. STORED: a table of single values compiled by hand, each with its source |
| `data/s05_nucleus/odlyzko/zeros3`, `zeros4`, `zeros5` (170 kB each) | A. M. Odlyzko, tables of zeros of the zeta function, blocks of 10^4 zeros near zero number 10^12, 10^21, 10^22; https://www-users.cse.umn.edu/~odlyzko/zeta_tables/ ; retrieved 24 November 2026 | no licence statement on the source page. NOT STORED: download `zeros3`, `zeros4`, `zeros5` from the page into `data/s05_nucleus/odlyzko/` |
| `data/s13_heavy/talys_ame2020/*.mass` (13 files), `talys_resonances/*.res` (8 files), 35 kB in total | per-element files of the TALYS structure library, github.com/arjankoning1/talys (`structure/masses/ame2020`: AME2020 masses, Wang et al., Chin. Phys. C 45 (2021) 030003; `structure/resonances`: RIPL-3 average resonance parameters, Capote et al., Nucl. Data Sheets 110 (2009) 3107); read 24 November 2026 | the licence of the TALYS repository applies (its LICENSE file; not re-read on 30 November 2026). NOT STORED: copy `<El>.mass` for Au, Cf, Cm, Fe, Fl, Fm, Og, Pb, Pu, Rf, Sg, Sn, U from `structure/masses/ame2020` into `data/s13_heavy/talys_ame2020/` and `<El>.res` for Au, Cf, Cm, Fe, Pb, Pu, Sn, U from `structure/resonances` into `data/s13_heavy/talys_resonances/` |

## Section by section

Run times are those of the original runs (from their logs) or of the test runs of 30 November 2026, on one core
unless stated; "minutes" and similar entries without a number are estimates that were not timed.
"Fig." and "Table" are numbers of the 106-page paper. Figure scripts write into `data/<section>/fig/`
(created on demand, not stored); the files in `figs/` of the paper are copies of those outputs.

### Section 2 and referee checks: `s02_model_checks`

| script | output | produces | time |
|---|---|---|---|
| `model_spec_checks.py` | `data/s02_model_checks/model_spec_checks.json` | residuals of the identities of Section 2 (labels IDENTITY) | 50 s |
| `ref_mc_1.py`, `ref_mc_2.py` | printed | independent recomputation for the first internal referee report (constants of Section 2, route M on Bessel cases, route S below t = (ln 2)/2) | 4 s, 6 s |

### Section 3 (the Hamiltonian): `s03_hamiltonian`

| script | output | produces | time |
|---|---|---|---|
| `run_profile.py func a Lmax out.json` (`xi_lib.py`, `string_cf.py`); driver `server_jobs.sh` | `data/s03_hamiltonian/server/xi_a*_L*.json`, `xi0_L*.json` | route M: zeros of A_a, residues, string, profile gamma_a(t) for seven a and the limit a -> 0 | 16 s (L = 1000), 90 s (2000), 15 min (4000) per case |
| `suzuki_det.py [out.json]` | `suzuki_det_a2.json` | route S at a = 2 | 45 s |
| `analyse.py` | `summary.json`, `profile_*.csv` | Table 1, agreement of routes M and S (7e-5 in ln gamma for t <= 0.3), a -> 0 scaling | 5 s |
| `validate_closed_forms.py` | `validate_closed_forms.json` | Appendix B: errors 4.0e-4, 2.8e-5, 5.7e-4 on the Bessel family | 16 s |
| `control_run.py func Lmax out.json ...` | `control_disp_*.json`, `control_dh_*.json` | Section 3.6, controls with off-line zeros, Fig. 3 | minutes |
| `energy_check.py`, `precision_check.py`, `rung_features.py L` | `*_energy_check.json`, `*_precision_check.json`, `rung_features_L*.json` | Appendix B (radii, conditioning), Section 3.5 | minutes |
| `proto_suzuki_a2.py`, `proto_suzuki_a2_check.py T`, `test_lib.py` | `proto_suzuki_a2*.json` | kernel and ODE checks of route S | 1 min |
| `figures.py` | `fig/fig1..fig8*.png` | Fig. 1 (`fig1_gamma_profiles`), Fig. 2 (`fig2_a_to_0_scaling`, `fig8_threshold_zoom`), Fig. 3 (`fig5_control_displaced`) | 2 s |

### Section 4 (the passive coupled system): `s04_coupled`

| script | output | produces | time |
|---|---|---|---|
| `cs_widths.py a T0 T1 step out.json`; driver `server_driver.py ncores` | `data/s04_coupled/widths_a*_T*.json` | poles and reduced widths of m_a in windows up to t = 10^9 | 2 s for 0 <= t <= 200; full windows not timed (those at 10^8, 10^9 ran on a server) |
| `cs_widths_stats.py`, `cs_table.py` | `widths_stats.json`, printed table | Table 4 and Section 5.4 (relative variance of the reduced widths, comparison with Porter-Thomas) | 2 s |
| `cs_widths_dh.py`, `cs_dh.py` | `dhw_*.json`, `dh.json` | Table 2, Davenport-Heilbronn control | minutes |
| `cs_pencil_grid.py`, `cs_pencil_analyse.py` | `pencil.json` | Section 4.8, mod-5 pencil | grid on 12 cores of a server, time not recorded |
| `cs_lambda.py T step` | `lambda.json` | Section 4.8, window of thickness | minutes |
| `cs_identities.py zeros1e6.npy`, `cs_energy.py`, `cs_extra.py` | `identities.json`, `energy.json`, `extra.json` | identities of Section 4 (residues, time delay as a sum over zeros, stored energy) | 30 s, 2 min, minutes |
| `cs_figs.py` | `fig/fig1..fig6*.svg` | Fig. 4 right (`fig3_time_delay_DH`), Fig. 5 (`fig4_pencil_fraction`, `fig6_lambda_window`), Fig. 8 (`fig1_width_cdf`) | 4 s |

The paper's `figs/coupled_fig*.png` and `figs/horizon_model_fig*.png` are raster conversions of these SVG files;
the conversion step was not recorded.

### Section 5 (the nucleus): `s05_nucleus`

| script | output | produces | time |
|---|---|---|---|
| `fetch_member.py dir`, `parse_mf2.py file.endf out.csv` | `data/s05_nucleus/u238_resonances.csv` | Appendix A: 926 rows with l = 0, 2419 with l = 1 | 1 min (network) |
| `stats_u238.py csv out.json` | `u238_swave_statistics.json` | Section 5.3: spacing ratio 0.509 for the 114 s-wave rows in 0 to 2.5 keV, windows of Table 3 | 2 s |
| `derived_u238.py csv out.json` | `u238_derived.json` | Section 5.1, 5.2 (decay widths, reduced widths) | 2 s |
| `revision/rev_nuclear.py csv`, `revision/rev_wigner.py` | `revision/rev_nuclear.json`, `rev_wigner.txt` | Section 5.3, 5.4: missing-level estimate, Monte Carlo errors (0.485 for the 91 strong rows; 1.97 +- 0.45) | 20 s |
| `spectra/rmt_ensembles.py`, `spectra/bridge_zeros.py` (driver `run_bridge.sh`) | `spectra/goe.npz`, `gue.npz`, `bridge_a*_{lo,hi}.npz` | reference ensembles; zeros of the rails A_a, B_a | not recorded (a 200-unit window of `bridge_zeros.py` takes 2 s) |
| `spectra/analyze.py zeros1e6.npy` (`speclib.py`) | `spectra/results.json` | Table 3, Section 5.3, 5.5 (0.6000 +- 0.0029 near the 10^12-th zero) | 85 s |
| `spectra/tables.py`, `spectra/plots.py [dir]` | printed tables; `spectra/fig/spectra_*.pdf` | Fig. 6 (`spectra_nnsd`), Fig. 7 (`spectra_u238_rigidity`, `spectra_zeros_saturation`, `spectra_form_factor`), Fig. 9 (`spectra_bridge`, `spectra_bridge_nnsd_r`), Fig. 15 (`spectra_reference_ensembles`) | 4 s |

### Section 6 (the horizon): `s06_horizon`

| script | output | produces | time |
|---|---|---|---|
| `hm_identities.py zeros1e6.npy`, `hm_modular.py` | `hm_identities.json`, `hm_modular.json` | identities of Section 6 (S-matrix of the dilation generator, modular surface at a = 1/2) | 2 s |
| `hm_density.py` | `hm_density.json` | Table 5 (level densities) | 2 s |
| `hm_toy.py zeros1e6.npy a Tmax` | `hm_toy_a*_T*.json`, `toy_levels_a*.npy` | Section 6.4 (toy model, widths and counting) | 6 s to minutes |
| `hm_zeta3.py` | `hm_zeta3.json` | Section 6.6 | 5 s |
| `hm_figures.py zeros1e6.npy` (`svgplot.py`) | `fig/fig1..fig4*.svg` | Fig. 4 left (`fig2_resonances`), Fig. 10 (`fig3_counting`) | 2 s |

### Section 7 (zeta(3)): `s07_zeta3`

| script | output | produces | time |
|---|---|---|---|
| `zeta3_ladder.py out.json [zeros1e6.npy]` | `data/s07_zeta3/ladder.json` | constants and integer-relation searches of Section 7 | 15 s |
| `zeta3_part2.py out.json` | `part2.json` | null tests at 100 digits, Section 7 | 40 s |

### Section 11 (single-rail energy and vacuum energy): `s11_vacuum`

| script | output | produces | time |
|---|---|---|---|
| `vac_main.py`, `vac_extra.py`, `zeros_hp.py k` | `data/s11_vacuum/vac_main.json`, `vac_extra.json`, `zeros_hp_*.txt` | Hurwitz-regularised zero-point sum (-1/48), Section 11 | minutes |
| `vac_rails.py [skip]`, `vac_equipartition.py`, `vac_1e6.py zeros1e6.npy` | `vac_rails_pt2.json`, `vac_equipartition.json`, `vac_1e6.json` | integral of Xi^2 = 2.0090598..., virial identity | 35 s, 1 min, 40 s |
| `rails_main.py func`, `zeros_ab.py`, `identities.py a`, `post.py`, `totals.py`, `weighted.py`, `mean_equip.py`, `longwin.py a`, `epm.py func`, `control.py`, `casimir.py`, `casimir_check.py zeros1e6.npy`, `casimir_recheck.py`, `parseval_quad.py`, `report.py`, `show.py` (`rlib.py`, `vlib.py`) | `out/*.json` | Table 8 and the remaining numbers of Section 11, with controls | seconds to 30 min each |
| `verify/v1..v9*.py` (drivers `run45.sh`, `runA.sh`, `runB.sh`) | `verify/out/*.json` | independent recomputation for the referee pass of Section 11 | seconds to 20 min |

`casimir_check.py` now reads the zeros as float64 from the `.npy` file instead of 9-decimal strings; its output
agrees with the stored `out/casimir_check.json` to 19 digits (the check itself is at the level 1e-9).

### Section 12 (vacuum energy and jitter energy of a rail): `s12_balance`

| script | output | produces | time |
|---|---|---|---|
| `rail_zeros.py kind a T0 T1 step digits prefix` (`blib.py`) | `data/s12_balance/{xi,gam,dh}_a*_{A,B}.txt` | zeros of the rails with unfolded positions | minutes each |
| `constants.py`, `exact.py`, `limits.py kind a`, `smooth_check.py`, `sm0.py` | `constants.json`, `limits_*.json`, `smooth_check.json` | exact side of the balance | 1 min, 2 s |
| `jitter.py ...`, `verify_hk.py kind a`, `ctrl_limits.py`, `ctrl_root.py` | `jitter_*.json`, `verify_hk_*.json`, `ctrl_*.json` | jitter side, heat-kernel check, controls of Section 12.5 | minutes |
| `assemble.py`, `tables.py` | `summary.json`, printed tables | the tables and numbers of Section 12 | 2 s |
| `check_ladder.py`, `lit_ladder_check.py`, `lit_onepoint.py a T`, `lit_palm.py`, `lit_palm_exact.py`, `rails_stats.py a win`, `rung_balance.py a rail`, `zrail.py a` | `out/*.json`, `lit_*.json` | integer ladder (zeta(-1) = -1/12 against +1/12), literature comparisons | seconds to minutes |
| `verify/v1..v5*.py` (`vlibv.py`) | `verify/out/*` | independent recomputation for the referee pass | seconds to minutes |

`limits_gam_a{0.25,0.5,1,2}.json` were not in the working folder; they were regenerated on 30 November 2026 with
`limits.py gam <a>` (2 s each). With them `assemble.py` reproduces the stored `summary.json` byte for byte.

### Section 13 (beyond uranium and the limit of infinite mass): `s13_heavy`

| script | output | produces | time |
|---|---|---|---|
| `nuclei.py` | `data/s13_heavy/nuclei.json` | Tables 9 and 10 | 3 s |
| `overlap.py` | `overlap.json` | Table 11, overlap height t = 2 pi exp(pi/a) | 2 s |
| `timedelay.py t0 W h out.npz` | `td_*.npz` | time-delay grids at t = 10^2 to 10^12 | 85 s to 25 min per window |
| `analyse.py`, `make_tables.py`, `acf_theory.py`, `crosscheck.py`, `sbar_check.py` | `timedelay_stats.json`, `acf_theory.json`, `crosscheck.json`, `sbar_check.json` | Table 12; 4V = 7.1828, 1.6104, 0.3210 for a = 1/4, 1/2, 1 | 35 s, 6 s |

### Section 14 (from one nucleus to a horizon): `s14_path`

| script | output | produces | time |
|---|---|---|---|
| `tov.py out.json [modes]` | `data/s14_path/tov.json` | Tables 15 and 16: maximum masses 0.7102 (free neutron gas), 2.048 (SLy fit), compactness 0.3540 (causal limit), radial modes | 6 s, 19 s with modes |
| `scalars.py` | `scalars.json` | scalar numbers of Sections 14.1 to 14.6 | 2 s |
| `tau_grid.py` (driver `run_tau.sh`), `model_path.py` | `tau_a*_t*.npz`, `model_path.json` | Table 17 (maxima of the time delay per zero and per width) | 3 to 6 min per grid; 4 s |
| `tau_grid2.py` (driver `run_maxima.sh`), `maxima_analyse.py`, `maxima_check.py`, `kappa_windows.py` | `rev1129/maxima/*.npz`, `maxima.json`, `kappa_windows.json` | Table 18 (windows at 2e12 and 2.9e12) | up to 20 min per grid; 2 s |
| `ltau_grid.py` (driver `run_s1.sh`), `s1_analyse.py` | `rev1129/s1/*.npz`, `s1.json` | Table 20 (Dirichlet L-functions, test S1) | minutes per grid; 2 s |
| `s2_dh_zeros.py` (drivers `run_s2.sh`, `run_s2b.sh`), `s2_refine.py` | `rev1129/s2/*.json`, `s2.json` | test S2 (Davenport-Heilbronn zeros off the line) | 20 s to 22 min per block, 65 min in total; 6 s |
| `s3_precursor.py` | `rev1129/s3.json` | test S3 | minutes |
| `s4_zeros_rs.py`, `s4_lambda.py` (driver `run_queue_b.sh`) | `rev1129/s4/lambda_a*.json` | test S4 | 85 s per thickness after the list of zeros |
| `figs.py` | `fig/path_fig1_mass_radius.png`, `path_fig2_compactness_kappa.png` | Fig. 11, Fig. 12 | 2 s |

### Section 15 (the limiting temperature): `s15_limiting`

| script | output | produces | time |
|---|---|---|---|
| `thermo.py [out.json]` | `data/s15_limiting/thermo.json` | numbers of Sections 15.1, 15.2 and 15.4 | 8 s |
| `variance.py [out.json]` | `variance.json` | Tables 21 and 22 | 10 s |
| `meanvalue.py out.json h Tmax sigma ...`, `delay_small_a.py t0 W out.json a ...`, `show.py` | `meanvalue_*.json`, `delay_*.json` | Section 15.3 | minutes |

Corrected on 6 December 2026: the entry `truncated form` of `delay_*.json` (prime sum cut at t/2pi plus
(L/a)(t/2pi)^(-2a)) is no longer the sixth column of the table of variances in short windows. That column is now
the finite-height formula 4V(a) - C(a) <(t/2pi)^(-2a)>, written by `sec_p_real_data/finite_height_tables.py`
from the same stored measurements. The same holds for `pred_rel_truncated` of
`data/s13_heavy/timedelay_stats.json` (`s13_heavy/analyse.py`, `make_tables.py`) and the ninth column of the
time-delay table of Section 13. The old scripts and outputs are kept unchanged as the record of the earlier form.

### Section 16 (the fluid and the horizon): `s16_fluid`

| script | output | produces | time |
|---|---|---|---|
| `eos_zeta.py` | `data/s16_fluid/eos_zeta.json`, `stability_map.npz` | the three continuations of the pressure, height average and its kink at sigma = 1/2 | 8.5 min |
| `pressure_table.py`, `form_factor.py`, `critical_line_cv.py`, `link_check.py`, `link2_check.py` | `pressure_table.json`, `form_factor.json`, printed | tables and checks of Section 16 | 2 s, 4 min, seconds |
| `dense_matter_numbers.py`, `timeline.py`, `dictionary_numbers.py` | `dense_matter_numbers.json`, `timeline.json`, `dictionary_numbers.json` | dense-matter numbers, Table 24 (infall), numbers used in Table 25 | seconds |
| `referee_recheck.py`, `final_spotcheck.py` | `referee_recheck.json`, `final_spotcheck.json` | independent recomputation | seconds |
| `figs.py` | `fig/fig1..fig6*.png` | Fig. 13 (`fig1_eos_mechanisms`), Fig. 14 (`fig3_height_mean_kink`) | 2 s |

### Section 17 (strings and the twin ladder): `s17_strings`

| script | output | produces | time |
|---|---|---|---|
| `strings_checks.py`, `strings_checks2.py`, `strings_checks3.py` | `data/s17_strings/strings_checks*.json` | identities of Section 17 (Mellin transforms of the momentum-winding sum, theta kernel) | 11 s, 2 s, seconds |
| `stl_theta_bridge.py`, `stl_adelic_vacuum_density.py` | `stl_*.json` | Section 17: E_a E_a^# and K_a as Mellin transforms; T-duality a -> -a | 6 s |

### Section 15 of the draft of 1 December 2026 (forces, strings, and the ladder): `sec_l_forces`

Section, table, figure and equation numbers in this and the next two blocks are those of the 134-page draft. Each script
prints its result; the stored `.txt` files are the printed output of the original runs (30 November 2026).

| script | output | produces | time |
|---|---|---|---|
| `s01_adelic.py` | `data/sec_l_forces/s01_adelic.txt` | three-bridge identity (69), p-adic amplitude and its channel series (70), sum over primes (71), adelic product at seven points, divergence of the Euler product | under 2 min |
| `s02_veneziano.py` | `s02_veneziano.txt` | pole ladder and residues of the Veneziano amplitude, zeta values in the expansion (73), Hurwitz zeta of a trajectory (F5) | 2 s |
| `s03_spacings.py` | `s03_spacings.txt` | Table 21 (spacing statistics), first version; needs `sympy` | 1 min |
| `s04_hagedorn.py` | `s04_hagedorn.txt` | (F2): ratios at the limiting temperature, coefficient 27/8 and constant C of (74) | under 2 min |
| `s05_growth.py` | `s05_growth.txt` | Table 22 (growth laws), Bethe formula against partitions | seconds |
| `s06_regge.py` | `s06_regge.txt` | fit of the rho/a2 trajectory; thickness values of (F3) | 2 s |
| `crosscheck.py [zeros.npy]` | `crosscheck.json` | recomputation of 1 December 2026: Gaussian ensemble rows of Table 21, zeros 1 to 1200, one point of (69), flux 2 pi, Planck transform (78) at 1/2+3i and at the first zero, limits of Table 26, liquid-drop terms and surface modes of U-238, Bethe ratios, mode frequencies for one solar mass | 16 s |

### Section 16 of the draft (surface tension): `sec_m_surface`

| script | output | produces | time |
|---|---|---|---|
| `st_compute.py zeros_1e6.npy` | `data/sec_m_surface/st_A.json` | Table 24 (recomputation of the earlier claims): flux through circles, stencil values, bubble-radius ratio, free-energy barrier, Hessian of the functional H | minutes |
| `st_compute2.py zeros_1e6.npy` | `st_BC.json` | nuclear surface numbers; the five candidates of Section 16.3: ring energy, W_h and L(t), Maass-Selberg identity (76), time delay across a = 1/2, fit for a surface term in N(T), M(1000) | minutes |
| `rerun.mjs <dir>/` | printed | runs the two modules of the earlier work (not stored here) and prints their own test output; needs node | seconds |

`zeros_1e6.npy` is the input listed under "Input that is not stored".

### Section 17 of the draft (Hawking radiation, the interior, statistics): `sec_n_hawking`

| script | output | produces | time |
|---|---|---|---|
| `q1_identities.py` | `data/sec_n_hawking/q1_identities.out` | identities of Section 17.1 (gamma-factor moduli, Planck Mellin transforms, constants, one-solar-mass numbers) | 4 s |
| `q26_lossless_interior.py` | `q26.json` | Table 25 (greybody factors; modulus of S_a off the real axis); Section 17.6 (V(a), S_0, tau at negative a) | minutes |
| `q3_pairing.py` | `q3_pairing.json` | Section 17.3: alternation statistic, twin fraction, two-point function; reads `data/s05_nucleus/` | 2 s |
| `q4_neff.py` | `q4_neff.json` | Table 26 (effective number of rungs), C_4 | minutes |
| `q5_qnm.py` | `q5_qnm.json` | Table 27 (quasi-normal modes by Leaver's continued fraction), orientation statistic | 2 s |
| `fetch_endf.py outdir tags`, `parse_endf_mf2.py dir` | `endf_mf2/*.csv`, `meta.json` | MF=2 sections of ten actinide evaluations (HTTP range requests to the NNDC archive) and their s-wave rows | minutes (network) |
| `nuclei_stats.py` | `nuclei_stats.json` | nuclear rows of Table 29, width variances, missing-level Monte Carlo | 55 s |
| `syk_ed.py N nreal seed out.npy [--cpu] [--test]`, `rmt_control.py`, `run_syk.sh` | raw spectra (not stored, 99 MB) | SYK spectra for N = 20 to 32 and Gaussian controls; needs `cupy` and a graphics processor with 48 GB or more for N = 32 (`--cpu` for small N; `--test` checks the construction for N = 8 to 16) | 7 jobs, 2.0 h in total |
| `syk_stats.py label beta in.npy out.json` | `syk{20..32}_stats.json`, `{gue1024,goe4096,gue16384,goe32768}_stats.json` and `.log` | SYK rows of Table 29; number variance and form factor under the three unfoldings | minutes each |
| `zeros_longrange.py zeros_1e6.npy` | `zeros_longrange.json` | number variance of the zeros to large L with Berry's prime sum | minutes |
| `rmt_r_reference.py` | `rmt_r_reference.json` | spacing ratio of sampled matrices of the three classes | seconds |
| `make_figs.py` | `fig/fig1..fig4*.png`, `comparison_table.json` | Fig. 13 (`fig1_spacing_ratio`), Fig. 14 (`fig3_number_variance`); needs `matplotlib` | seconds |

The seeds of the SYK runs for N = 30, 32 and of the controls are in `run_syk.sh`; the seeds of the runs for
N = 20 to 28 were not recorded, so those spectra can be regenerated only as new samples of the same ensemble.

Public input data of this section, NOT STORED in the public copy (regenerate with
`python scripts/sec_n_hawking/fetch_endf.py <dir> Th_232 U_234 U_236 U_238 Pu_240 Pu_242 Cm_244 Cm_246 Cm_248 Cf_250 Cf_252`
and `python scripts/sec_n_hawking/parse_endf_mf2.py <dir>`; `data/PUBLIC_INPUTS.sha256` holds the SHA-256 of the
files used in the original runs; `endf_mf2/meta.json`, a summary written by the parser, is stored):
`data/sec_n_hawking/endf_mf2/*.csv` (11 files, 0.3 MB): s-wave and
p-wave resonance rows of Th-232, U-234, U-236, U-238, Pu-240, Pu-242, Cm-244, Cm-246, Cm-248, Cf-250, Cf-252 from
ENDF/B-VIII.0 (D. A. Brown et al., Nucl. Data Sheets 148 (2018) 1; https://www.nndc.bnl.gov/endf-b8.0/ ;
retrieved 30 November 2026); distributed by the National Nuclear Data Center without a licence file; cite the
evaluation. `nuclei_stats.py` and `make_figs.py` read these files.

Tests of 1 December 2026 from the repository copy (8 GB cap): `s06_regge`, `s02_veneziano` (printed output
identical to the stored text); `q5_qnm`, `q1_identities`, `q3_pairing`, `nuclei_stats` (output files identical
to the stored ones, byte for byte); `crosscheck` (run in place). Not rerun from the repository copy:
`s01_adelic`, `s03_spacings`, `s04_hagedorn`, `s05_growth`, `st_compute`, `st_compute2`, `q4_neff`,
`q26_lossless_interior`, `zeros_longrange`, `syk_stats`, `make_figs`, and the SYK runs.

### Section 18 of the draft of 2 December 2026 (SYK with open channels): `sec_o_syk_open`

Added on 2 December 2026 from the study of 1 December 2026 (a working note of the author, not published; its
full tables are in `data/sec_o_syk_open/tables.md`). Nothing here is evidence for or against the Riemann Hypothesis.

| script | output | produces | time |
|---|---|---|---|
| `syk_open_gen.py N nreal seed out.npz [--M 100] [--nA 50] [--cpu] [--test]` | store files (not stored, 587 MB) | SYK (q = 4) even-parity block for N = 16 to 32: eigenvalues and channel overlaps, one `npz` per N; needs `cupy` and a graphics processor (85 GB of its memory for N = 32; `--cpu` for small N) | 16 jobs, 3.6 h in total with the three rows below |
| `rmt_open_gen.py beta n nreal seed out.npz` | store files (not stored) | Gaussian controls (GOE with real channel vectors, GUE) in the same format | |
| `syk_open_one.py store.npz out_prefix [...]` | `data/sec_o_syk_open/one_syk30.npz`, `one_syk32.npz` (the files for N = 16 to 28 and the controls, 17 MB, are not stored) | one channel: resonances, widths, time delays, reduced widths, checks of the theorems (Table 31, Fig. 15, Section 18.2) | |
| `syk_open_multi.py store.npz out_prefix [...]` | `multi_*.npz` (not stored, 2 MB) | M equivalent channels at fixed overlap by full complex diagonalisation, and equal widths on the same levels (Table 32, Fig. 16) | |
| `syk_open_nv.py store.npz out.json` | `nv_syk{16..32}.json`, `nv_gue1024.json`, `nv_goe2048.json` | spacing ratio (Table 30) and number variance of the stored spectra | seconds each |
| `openlib.py` | - | library: conventions, root finder (continuation and Ehrlich-Aberth), time delay, reference laws | - |
| `zeta_side.py zeros_1e6.npy [tau grids of data/s14_path for a cross-check]` | `zeta_side.json` (stored); `zeta_side.npz`, `zeta_side.log` (not stored) | two-rail system at the same overlaps in two windows of length 3000 (two-rail rows of Tables 32 and 33; number variance of verdict 4) | 8 s |
| `picket_local.py store/syk22.npz 60` | `picket_local_syk22.json` | equal widths on SYK levels read as one channel (right half of Table 33); needs the store file of N = 22 | minutes |
| `summarise.py`, `report_numbers.py` | `tables.md` (stored), `summary.json` (not stored, 0.7 MB) | all tables of the study from the `one_*`, `multi_*`, `nv_*` and `zeta_side` files; compact print of the quoted numbers | seconds |
| `make_figs.py` | `data/sec_o_syk_open/fig/fig1..fig6*.png` | the six figures of the study, of which `figs/sykopen_fig2_widths_one_channel.png` is Fig. 15 and `figs/sykopen_fig4_many_channels.png` is Fig. 16 (the other four are in `figs/` and are not used in the text); needs `matplotlib` and `summary.json` | seconds |
| `queue.sh "<units>" job ...` | `queue.log` (not stored) | driver that started the jobs on the server, at most two at a time, with a temperature check | - |

Other stored files: `runs.json` (runs, seeds and the text fragments on the compute), `units_and_store.txt` (duration
of each job; size and sha256 prefix of each store file), `tables.md` (the
full tables, 620 lines). The temperature log `gpu_temp.log` (one reading per minute) is not stored.

Seeds. SYK: `seed = 1000 + N`; realisation `r` uses `numpy.random.default_rng([seed, r, 0])` for the couplings
(variance 6/N^3, in the term order of `sec_n_hawking/syk_ed.py`) and `default_rng([seed, r, 1])` for the channel
vectors and the four Fock-state indices. Controls: seed 2001 (GUE, n = 1024, 200 matrices), 2002 (GOE, n = 2048,
100 matrices), same rule. `syk_open_nv.py` uses `default_rng(7)` for window origins, `zeta_side.py` uses
`default_rng(1)`, `summarise.py` uses `default_rng(11)` for the bootstrap and the sampled delay law. Every store
file can therefore be regenerated; the commands of the original runs were

    python syk_open_gen.py 16 400 1016 store/syk16.npz --nA 50
    python syk_open_gen.py 18 400 1018 store/syk18.npz --nA 50
    python syk_open_gen.py 20 400 1020 store/syk20.npz --nA 50
    python syk_open_gen.py 22 300 1022 store/syk22.npz --nA 100
    python syk_open_gen.py 24 200 1024 store/syk24.npz --nA 60
    python syk_open_gen.py 26 100 1026 store/syk26.npz --nA 30
    python syk_open_gen.py 28 40 1028 store/syk28.npz --M 8 --nA 2
    python syk_open_gen.py 30 16 1030 store/syk30.npz --M 8 --nA 2
    python syk_open_gen.py 32 2 1032 store/syk32.npz --M 8 --nA 1
    python rmt_open_gen.py 2 1024 200 2001 store/gue1024.npz --nA 30
    python rmt_open_gen.py 1 2048 100 2002 store/goe2048.npz --nA 20
    python syk_open_one.py store/syk16.npz res/one_syk16 --check 2
    python syk_open_one.py store/syk18.npz res/one_syk18 --check 2 --maxreal 300
    python syk_open_one.py store/syk20.npz res/one_syk20 --check 2 --maxreal 300
    python syk_open_one.py store/syk22.npz res/one_syk22 --check 1
    python syk_open_one.py store/syk24.npz res/one_syk24 --check 1 --maxreal 100
    python syk_open_one.py store/syk26.npz res/one_syk26 --check 1 --maxreal 60
    python syk_open_one.py store/syk28.npz res/one_syk28 --check 1
    python syk_open_one.py store/syk30.npz res/one_syk30 --check 1 --maxreal 10 --nch 1
    python syk_open_one.py store/syk32.npz res/one_syk32 --check 1 --nch 1 --only WGT,FLAT --fac 1.3
    python syk_open_one.py store/gue1024.npz res/one_gue1024 --check 1
    python syk_open_one.py store/goe2048.npz res/one_goe2048 --check 1 --maxreal 60
    python syk_open_multi.py store/syk18.npz res/multi_syk18 --maxreal 50
    python syk_open_multi.py store/syk22.npz res/multi_syk22 --maxreal 30
    python syk_open_multi.py store/syk24.npz res/multi_syk24 --maxreal 6
    python syk_open_multi.py store/syk26.npz res/multi_syk26 --maxreal 6
    python syk_open_multi.py store/gue1024.npz res/multi_gue1024 --maxreal 12
    for f in syk16 ... syk32 gue1024 goe2048; do python syk_open_nv.py store/$f.npz res/nv_$f.json; done

(on the server each group of lines ran as one job with 32 GB and 8 cores and a limit of 2600 s; the two runs for
N = 18 and 20 without the graphics processor, with 16 GB), and locally, with an 8 GB cap,

    python zeta_side.py zeros_1e6.npy data/s14_path/tau_a0.05_t1e4.npz data/s14_path/tau_a0.1_t1e4.npz
    python picket_local.py store/syk22.npz 60
    python summarise.py ; python report_numbers.py ; python make_figs.py

`zeros_1e6.npy` is the input listed under "Input that is not stored".

Changes made to the copies (2 December 2026). The scripts write to `data/sec_o_syk_open/` (and its `fig/`
subdirectory) instead of the study's `data/` and `figs/`. `queue.sh` takes the ssh destination, the working
directory and the job wrapper of the server from the environment variables `SYK_HOST`, `SYK_DIR`, `SYK_RUNNER`
(and `SYK_GPU`); the original had them written in. One file of durations and store sizes was renamed
`units_and_store.txt`, and the two mentions of the name inside `runs.json` were changed. No number was changed.
Not copied: the working note of the study and its source files, the script that only fills the tables of the
note and of the TeX section, and the script README of the study, whose content is in this section.

Not stored: `summary.json` (read by `make_figs.py` and `report_numbers.py`; written by
`summarise.py`, which needs all `one_*.npz` and `multi_*.npz` files), the `one_*.npz` files other than those for
N = 30 and 32, and the `multi_*.npz` files. They are on the machine of the original runs; the tables made from
them are in `tables.md`. The figures and Tables 31 and 32 can therefore not be regenerated from this copy alone.

Tests of 2 December 2026 from the repository copy: the eleven python files compile; `queue.sh` passes `bash -n`.
No script was run again.

Sections 8, 9, 10 and Appendix C contain no computation of their own.

### Section 19 of the draft of 6 December 2026 (a search for predictions in experimental data): `sec_p_real_data`

Added on 6 December 2026. The first two scripts were written for the paper on that day: they recompute the
comparison behind the corrected finite-height variance formula (equation (86), Section 20.3 of that draft). The
directory `study/` holds the scripts of the study of 6 December 2026 as written (its pre-registrations, test
reports, referee report and idea files are a working note of the author, not published); they
were not rerun for the paper and their outputs are not stored. Nothing here is evidence for or against the
Riemann Hypothesis; the zeros used are in the numerically verified range.

| script | output | produces | time |
|---|---|---|---|
| `variance_zeros.py <zeros6[.gz]> [<zeros3>]` | `data/sec_p_real_data/variance_zeros.json` | variance of the time delay at a = 0.05, 0.1, 0.25 (and the identity rows a = 1/2, 1) from pair sums on zeros 1,000,001 to 2,000,000, 200,001 to 400,000, 50,001 to 100,000 and on the block at the 10^12-th zero, against the earlier form, the corrected form and the sine-kernel term; 4V(a) by two methods; the coefficient C(a) and both forms of the arithmetic factor (Table 35; the numbers of the correction in Section 20.3) | about 1 min |
| `finite_height_tables.py` | `data/sec_p_real_data/finite_height_tables.json` | the corrected formula on the stored windows of the earlier tables: sixth column of Table 37, ninth column of Table 12, and the ratios quoted in Section 18.4 (reads `data/s15_limiting/delay_*.json`, `data/s13_heavy/timedelay_stats.json`, `data/sec_o_syk_open/zeta_side.json`) | under 1 min |
| `study/prereg/pA_rice.py seed out.json`, `pB_comb.py <dir of Planck files> out.json [...]`, `pC_zeros.py mode out.json [...]` | not stored | numbers of the three pre-registrations: Rice constants and simulations of the class; error budget of the comb from the error columns only; predictions for the zeros | minutes |
| `study/test1/t1_comb_pol.py <datadir> <outprefix> <nsims> <rescale 0 or 1> <seed>`, `t1_posthoc_diag.py <datadir> <outprefix>` | not stored | test 1: comb statistics on Planck 2018 TE, EE, TT with 2000 simulations (seed 20261206); post hoc diagnostics | about 55 s per run |
| `study/test2/predict.py seed out.json`, `armB.py file.mat D_f_GHz label out.json out.npz`, `posthoc.py file.mat armB_json out.json` | not stored | test 2: constants and simulation; gates and statistic on the three `det S` files; post hoc smoothed counts | minutes |
| `study/test3/t3_measure.py zeros6.gz a stepdiv out.json`, `t3_predict.py A B out.json`, `t3_analyze.py <dir> ...`, `t3_posthoc_cs.py <dir>`, `t3_posthoc_detrend.py <dir>`, `t3_posthoc_deriv.py zeros6.gz a out.json`, `t3_posthoc_primesum.py a A B NT dt out.json` | not stored | test 3: grid measurement of the time delay on zeros 1,000,001 to 2,000,000, predictions, analysis, and the post hoc steps (corrected coefficient, block residuals, derivative moments, prime sum on the window) | minutes each |
| `study/referee/ref_t1.py`, `ref_t1_null.py`, `ref_t2.py`, `ref_rice.py`, `ref_t3.py`, `ref_gue_maxima.py` | not stored | the referee's recomputations (comb at fixed points and the check of the noise model; first microwave file; Rice constants; variance by pair sums; maxima of unitary-class levels with equal widths) | seconds to minutes |

Input that is not stored: Odlyzko's `zeros6` (first 2,001,052 zeros, 14.4 MB compressed, sha256
`6acacb4707c429bf368f32823a8eef0e0737b6318d3e144c78975a4986d155da` for the `.gz` file,
https://www-users.cse.umn.edu/~odlyzko/zeta_tables/ ); the four Planck 2018 release-3 power-spectrum files (Planck
Legacy Archive); the three `.mat` files of doi:10.13016/lxva-rkcs (1.15 GB). `zeros3` is stored
(`data/s05_nucleus/odlyzko/`). The two scripts of the first rows need `numpy` and `mpmath` only; the scripts of
`study/` need `scipy` as well, and take every path as an argument.

Not checked: that each script of `study/` still runs from this directory (they pass a syntax check); the
figures of the study (not used in the paper) are not stored.

#### Added on 7 December 2026: the two later studies of Section 19

Section 19 was revised on 7 December 2026 from two further studies of 6 December 2026. Their scripts are stored
as written, in two directories; they were not rerun for the paper, their outputs are not stored, and the
third-party data they read are not stored (list and fetch notes below). The four figures of Section 19
(`figs/realdata_fig1_comb_scans.png`, `realdata_fig2_comb_replication.png`, `realdata_fig3_maxima_overlap.png`,
`realdata_fig4_public_data.png`) are copies of figures written by `comb_sharpened/10_figures.py` (its `fig3`,
`fig6`) and `maxima_constants/figs.py` (its `fig1`, `fig4`). In Section 19 of the draft of 7 December 2026:
Sections 19.3 (comb), 19.4 (constants and corrections), 19.5 (public data), 19.8 (literature); Tables 35 and 36;
Figures 17 to 20; equation (85). Nothing here is evidence for or against the Riemann Hypothesis, and nothing is a
test of the two-rail model: the comb is a template without a physical derivation, and the maxima counts test a
universality class.

`comb_sharpened/` (15 scripts; the sharpened test of the prime-power comb template on Planck 2018, ACT DR6 and
SPT-3G D1). The scripts take the directory above `comb_sharpened/` as their root and expect `data/` (inputs) and
`out/` (products) beside it; `fig/` is written by the last script. They need `numpy`, `scipy`, `camb` (2.0.5 in
the study), `astropy`, `matplotlib`, and `healpy` for `05_hm_cross.py`. Seeds: 2026120601 (Planck scans),
2026120602 (ACT with SPT), 2026120603 (all), 2026120604 (injections).

| script | produces |
|---|---|
| `comblib.py`, `pk_lib.py` | shared definitions: the template; data sets, whitening, projection of the nuisance directions, the comb and single-tone scans |
| `00_camb_timing.py lmax out` | timing and convergence of CAMB |
| `01_camb_response.py lmax_calc lmax_out w_lo w_hi dw out.npz [boost]`, `01b_merge_hybrid.py resp_planck resp_wide out` | linear response of the lensed and unlensed spectra to a log-oscillation of the primordial spectrum (every multipole to 2600; sparser sampling to 4300) |
| `02_camb_derivs.py lmax_calc lmax_out out.npz` | fiducial spectra and derivatives with respect to the six LCDM parameters |
| `03_scan.py <dataset> <which> <response.npz> <nsim> <seed> <outprefix>` | the scans of Table 35 with 5000 simulations each (Figure 17); the single-tone scan; the comb-specificity statistics |
| `04_transfer_report.py resp_planck resp_wide out.json` | what survives projection, lensing and binning; overlap with the first-look shape; effective number of teeth |
| `05_hm_cross.py rawdir out.npz` | the Planck half-mission cross spectrum in temperature (own mode-coupling code) |
| `06a_camb_exact_comb.py out.npz s,t0,a,eps ...`, `06_injection.py ...` | exact CAMB spectra of the full comb; calibration of the specificity statistics; injection and recovery |
| `07_prereg_sens.py ...` | sensitivities for the registration, from covariances only |
| `08_replication.py resp_planck resp_hybrid out.json` | the fixed-point replication tests (Figure 18) |
| `09_posthoc.py resp_planck resp_hybrid out.json` | post hoc: anatomy of the Planck polarisation fluctuation; single-tone limits |
| `10_figures.py` | the figures and the summary tables |

Order of the study: 01 (twice) and 01b, 02, 05, 03 (TT; TE+EE), 07, 03 (TT+TE+EE), 07, 08, 03 (ACT with SPT;
all), 06a, 06, 04, 09, 10.

`maxima_constants/` (13 scripts; the maxima constants with corrections, and the registered counts on public
data). They need `numpy`, `scipy`, `matplotlib`; `room_test.py`, `d1_posthoc.py` and `em_test.py` read HDF5 files
with `pyfive` 0.4.0, which the study kept in a `vendor/` directory beside the scripts (not stored: install the
package, or place it there); `summary.py` and `figs.py` read `out/*.json` from the current directory.

| script | produces |
|---|---|
| `gp_limits.py SEED OUT.json` | the large-overlap limits by FFT synthesis (0.551, 0.712, 0.872, 1.031; one cross section 0.561; group delay 0.869); the grid and noise formula |
| `analytic.py OUT.json` | Rice values with the exact form factors; number of ports (equation (85)); width scatter; grid; smoothing |
| `rmt_weights.py ENSEMBLE NREAL SEED OUT.json [N]` | all weighted observables on random-matrix spectra, N = 400, 300 matrices |
| `dense_scan.py BETA NREAL SEED OUT.json` | fine scan in the overlap on circular ensembles (Figure 19) |
| `heidelberg.py BETA NREAL SEED OUT.json` | determinant delay from the poles of the effective Hamiltonian: one and two ports; lossless many channels |
| `zeta_check.py OUT.json ZEROS.npy ODLYZKO_DIR` | the same observables on zeros of zeta (heights 6e5 to 1e6; blocks near the 10^12-th, 10^21-st and 10^22-nd zero). Its first line says that all zeros are inside the numerically verified range; the blocks near the 10^21-st and 10^22-nd zero are above it, as the paper says |
| `room_models.py OUT.json` | the registered table of counts on a grid (Ericson limit) and the finite-overlap factors |
| `room_test.py FILE.h5 D1\|D2 OUT.json` | the registered room tests, part 1 (two rooms) |
| `em_test.py E1\|E2\|E3 DATA_DIR OUT.json` | the registered tests, part 2 (two cavities, one reverberation chamber) |
| `cuboid_posthoc.py OUT.json`, `d1_posthoc.py FILE.h5 OUT.json` | post hoc: exact modes of an ideal cuboid; power spectrum of the summed energy |
| `summary.py`, `figs.py` | tables and figures (Figures 19 and 20 are its `fig1` and `fig4`) |

Not stored from that study: 14 helper scripts that inspect or fetch remote files, the vendored copy of `pyfive`,
the outputs, the proposal for a measurement (a working note of the author, not published).

Third-party data of the two studies, NOT STORED (public; cite the sources; sizes are those of the files used):

| data | source | used by |
|---|---|---|
| Planck 2018 `plik_lite` v22 (613 band powers, covariance, bin weights) | the public repository `planck-lite-py` (H. Prince, J. Dunkley), directory `data/`; a copy, not the official Planck Legacy Archive tarball | `pk_lib.py` (expects `data/pliklite_dl/`) |
| ACT DR6 CMB-only band powers v1.0 (`dr6_data_cmbonly.fits`) | NASA LAMBDA archive, ACT DR6 products | `pk_lib.py` (expects `data/act_dl/v1.0/`) |
| SPT-3G D1 "SPT-lite" band powers and covariance (`SPT3G_D1_TnE_lite_bdp.txt`, `..._cov.txt`) | public repository of the SPT-3G collaboration | `pk_lib.py` (expects `data/spt_dl/`) |
| Planck 2018 SMICA half-mission maps and common mask | Planck Legacy Archive | `05_hm_cross.py` |
| D1, empty cuboid room; D2, furnished classroom (HDF5; CC BY 4.0) | Technical University of Denmark, doi:10.11583/DTU.13315289 and doi:10.11583/DTU.13315286 | `room_test.py`, `d1_posthoc.py` |
| E1, cavity with programmable metasurface; E3, quarter-bow-tie cavity, one port | Digital Repository at the University of Maryland, doi:10.13016/lqos-6auz and doi:10.13016/hozi-03g2 | `em_test.py` |
| E2, mode-stirred reverberation chamber | NIST, doi:10.18434/mds2-4091 | `em_test.py` |
| Odlyzko's blocks of 10^4 zeros near the 10^12-th, 10^21-st and 10^22-nd zero | https://www-users.cse.umn.edu/~odlyzko/zeta_tables/ | `zeta_check.py` |

Not checked: that each script still runs from these directories (they pass a syntax check). The names `PREREG.md`,
`THEORY.md`, `REPORT.md` and `DATA.md` in comments and printed labels of these scripts are working notes of the
studies; they are not released, and what was taken from them is Section 19 of the paper.

### Sections 20 and 21 of version 5 (the draft of 11 December 2026): `sec_q_absorber`, `sec_r_motion`

Added on 11 December 2026. In the draft of that day (184 pages) two sections were inserted after Section 19:
Section 20 (the horizon as an absorber; `sec_q_absorber`) and Section 21 (motion; `sec_r_motion`). The directories
`s15_limiting`, `s16_fluid`, `s17_strings` now correspond to Sections 22, 23, 24. New figures 21 to 23 (Section 20)
and 24 to 27 (Section 21); new tables in Section 21; later figures, tables and equations moved accordingly.

The scripts are copies of those of the two studies of 8 December 2026 (working notes of the author, not
published; the notes, the answers and six further figures are not released). Changes
made to the copies: the output directory is `data/sec_q_absorber/` or `data/sec_r_motion/` (created on demand;
figures in its subdirectory `fig/`), and the three scripts that read the first 10^6 zeros take the file from the
environment variable `ZEROS_1E6_NPY` instead of a local path. No absolute path, machine name
or address is in any of them. The three `t15*` scripts were written and run on 11 December 2026. Of the copies, the following were run from
this directory tree on 11 December 2026 (8 GB cap, python 3.14, python-flint 0.9.0) and reproduce the numbers
quoted from them in Sections 20 and 21 to the digits printed there: `abs_identities.py`, `mellin_check.py`,
`echo_fft.py 10000 3000`, `klein_puncture.py`; `t01_validate.py`, `t02_flow.py fwd`, `t03_collisions.py` (with
the first 10^6 zeros), `t09_spin.py`, and the three `t15*` scripts. Not rerun: `abs_stats.py`, `abs_emission.py`,
`greybody.py`, both `make_figs.py`, `t01b_velocity.py`, `t02_flow.py bwd`, `t04_tracks.py`, `t06_lehmer.py`,
`t07_delay.py`, `t08_thickness.py`, `t10` to `t14`. Each of the runs
named finished within ten minutes on one core (`t15_check_zeros_9_10.py` and `t09_spin.py` are the longest); the
other run times are not recorded. The outputs of the studies are not stored (`data/sec_q_absorber/`
and `data/sec_r_motion/` do not exist until a script is run). Nothing here is evidence for or against the
Riemann Hypothesis; the zeros used are in the numerically verified range.

`sec_q_absorber` (Section 20):

| script | output | produces | time |
|---|---|---|---|
| `abs_identities.py` (needs `mpmath`, `sympy`; `abslib.py`: ball-arithmetic helpers, `python-flint`) | `identities.json` | the absorption identity, its symmetry and exponential form, the product over zeros, S = 0 on the diagonal, the optical Mellin identities (40 digits; Section 20.1, 20.2) | not recorded |
| `abs_stats.py zeros_1e6.npy T0 W` | `stats_<T0>.json`, `grid_1e4.npz` | mean and ripple of the absorption against M(b,c) and the diagonal estimate (Section 20.1) | not recorded |
| `abs_emission.py zeros_1e6.npy` | `emission.json`, `emission_grid.npz` | Kirchhoff emission and emissivity (Section 20.2) | not recorded |
| `mellin_check.py` | `mellin.json` | Mellin transform with the arithmetic factor (Hurwitz series) | not recorded |
| `greybody.py 0\|1\|2`, then `greybody.py post` | `greybody_s*.json`, `greybody.json` | greybody factors, Hawking powers, scalar cross-section (Section 20.3, Fig. 22) | not recorded |
| `echo_fft.py 10000 3000` | `echo_10000.json`, `.npz` | echo lines at log n (Section 20.4, Fig. 23) | not recorded |
| `klein_puncture.py` | `klein.json` | seam identity and expansion at the puncture (Section 20.7) | not recorded |
| `make_figs.py` | `fig/abs_fig1..5*.png` | Fig. 21 (`abs_fig1_absorption`), Fig. 22 (`abs_fig3_greybody`), Fig. 23 (`abs_fig5_echo`); `abs_fig2`, `abs_fig3b`, `abs_fig4` are not used in the paper and not released | not recorded |

`zeros_1e6.npy` is the file of zeros up to height 10^6 of "Input that is not stored".

`sec_r_motion` (Section 21):

| script | output | produces | time |
|---|---|---|---|
| `hf.py` | (module) | H_t in double precision on a shifted contour, zeros, collisions by Newton iteration | - |
| `t01_validate.py`, `t01b_velocity.py` | `validate.json`, `zeros_t0.npy` | validation against xi and against quadrature at 90 digits; velocity law at five zeros | not recorded |
| `t02_flow.py fwd\|bwd` | `flow_fwd.json`, `flow_bwd.json` | drift, gap variance, pairs gone (Section 21.2) | not recorded |
| `t03_collisions.py`, `t06_lehmer.py` | `collisions_low.json`, `lehmer.json` | Table of the next pairs to leave the line (first 649 zeros, exact H_t; first 10^6 zeros, local integration) | not recorded |
| `t04_tracks.py` | `tracks.npz`, `tracks_events.json` | Fig. 24 (`mot_fig1_tracks`) | not recorded |
| `t10_analysis.py`, `t11_rungs.py` | `analysis.json`, `rungs.json` | pair laws at a collision, fluid modes, damping of prime powers (Sections 21.2, 21.4) | not recorded |
| `t08_thickness.py` | `thickness.json` | heat time and thickness: Proposition 21.1 (ii) to (iv), Fig. 25 | not recorded |
| `t07_delay.py` | `delay.json` | dwell-time integrals (Section 21.6) | not recorded |
| `t09_spin.py`, `t13_chirality_formula.py`, `t12_byhand.py` | `spin.json`, `spin_*.npz`, ... | zeros of three Dirichlet L-functions, chirality formula, rail shifted by hand (Section 21.8, Fig. 27) | not recorded |
| `t14_tracers.py` | `tracers.json` | sink-vortex capture law (Section 21.9) | not recorded |
| `make_figs.py` | `fig/mot_fig1..7*.png` | Fig. 24 (`mot_fig1_tracks`), 25 (`mot_fig5_thickness`), 26 (`mot_fig6_rindler`), 27 (`mot_fig7_chirality`); `mot_fig2`, `mot_fig3`, `mot_fig4` are not used in the paper and not released | not recorded |
| `t15_check_zeros_9_10.py [out.json]` | json (default `check_zeros_9_10.json` in the current directory) | Section 21.3: collision time of the zeros 9 and 10 from the exact H_t at 50 digits (Newton on the double zero with two quadrature rules; bisection; two extrapolations): -1.877909072972535 | 10 min |
| `t15b_local_approximations.py [out.json]` | json | Section 21.3: two-, three-, ... body approximations to the same time | under 1 min |
| `t15c_csv_criterion.py` | printed | Section 21.3: the criterion of Csordas, Smith and Varga for the pair (1.31 > 4/5: lambda_K not defined) | 1 min |

The three scripts that need the first 10^6 zeros (`t01b_velocity.py`, `t03_collisions.py`, `t06_lehmer.py`) read
`ZEROS_1E6_NPY`: the float64 `.npy` of "Input that is not stored" (first line of that table). Output file names in
the third and later rows are as in the notes of the study and were not checked against the scripts line by line.
The copies named above as run on 11 December 2026 run from these directories; the copies not rerun pass a syntax
check only. The name `NOTE.md` in comments of two scripts is the working note of the study of Section 21; it is not
released, and what was taken from it is Section 21 of the paper. The first lines of `sec_r_motion/make_figs.py`
name an interpreter in a virtual environment two directories up, which is not part of the release: use any python
with `matplotlib`.

## Tests of 30 November 2026

After the paths were changed, the following were run from the repository copy (8 GB cap, python 3.14 with
python-flint 0.9.0) and their outputs compared with the stored files.

- Output file identical to the stored one, byte for byte: `validate_closed_forms`, `suzuki_det` (Section 3);
  `cs_widths_stats`, `cs_identities`, `cs_energy` (4); `stats_u238`, `derived_u238`, `spectra/analyze` (5);
  `hm_modular`, `hm_density`, `hm_identities` (6); `zeta3_ladder`, `zeta3_part2` (7); `vac_rails skip`, `vac_extra`,
  `vac_1e6`, `casimir 0`, `verify/v9_point` (11); `check_ladder`, `assemble`, `limits xi 1`, `rails_stats 0.5 hi`,
  `verify/v1_ladder`, `verify/v4_balance` (12); `overlap`, `acf_theory`, `analyse`, `nuclei` (13); `scalars`,
  `model_path`, `maxima_analyse`, `s1_analyse`, `s2_refine`, and `tov` with modes up to the run-time field (14);
  `thermo`, `variance` (15); `eos_zeta` (full run, 505 s), `form_factor`, `final_spotcheck`, `pressure_table`,
  `dictionary_numbers` (16); `strings_checks`, `stl_theta_bridge` (17);
  `model_spec_checks` (2).
- Figures: all 9 of Section 3, both of Section 14 and all 6 of Section 16 are byte-identical to the files used
  by the paper; the 10 SVG files of Sections 4 and 6 and the 7 PNG files of Section 5 are byte-identical to the
  originals, and the 7 PDF files of Section 5 have identical text content.
- Generators run at reduced size (they complete and write output; no stored file to compare): `run_profile xi 2
  200`, `cs_widths 0.5 0 200`, `spectra/bridge_zeros 0.5 100 300`, `timedelay 1e2 20`, `tau_grid 1e2 20`,
  `meanvalue`, `hm_toy`, `common/make_zeros compute 50` (agrees with the 10^6-zero file to 5e-10).
- Not identical: `casimir_check` (19th digit, see Section 11 above).
- Not run again: the long generators at full size, the shell drivers, and the scripts not named above.

## Size

Added for version 5 (11 December 2026): 28 scripts (0.11 MB; 25 copies of the scripts of the two studies of
8 December 2026 and 3 written for the check of one collision time) in `sec_q_absorber` and `sec_r_motion`, and
seven figures (0.8 MB); no data file.
Added for version 4 (6 and 7 December 2026): 51 scripts (0.2 MB) in `sec_p_real_data` (2 written for the paper;
21, 15 and 13 copies of the scripts of the three studies of Section 19), 2 data files (0.03 MB) and four figures
(0.6 MB).
In the working copy before 1 December 2026: 175 scripts (1 MB) and 656 data files (90 MB on disk). In the public copy `data/` holds the
small result files only (see the note at the head of this file). The largest groups, all intermediate arrays that the analysis and
figure scripts read, are omitted from the public copy and can be regenerated with the scripts named above: `data/s03_hamiltonian/server/` (14 MB),
`data/s12_balance/*_{A,B}.txt` (16 MB), `data/s14_path/tau_*.npz` and `rev1129/` (19 MB),
`data/s04_coupled/widths_*.json` (12 MB), `data/s05_nucleus/spectra/*.npz` (9 MB), `data/s13_heavy/td_*.npz` (8 MB).
