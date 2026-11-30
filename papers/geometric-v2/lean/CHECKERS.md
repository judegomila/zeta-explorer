# Independent checker runs: grh-lean (`Main`) and TwinLadder

Date of the runs: 2026-11-30, 03:05 to 06:46 UTC (box clock; 2026-11-29 evening local time).
Machine: 48 cores, 251 GB, Linux 7.0.0-43, podman 5.8.7, image `localhost/rh-lean-base`
(id `9797327960a6`, Ubuntu 24.04), network off for every run.

This file records what each tool accepted. It does not make a mathematical claim beyond that:
each line below says that a named program, run on a named input, returned a named result.

## 0. Verification record (added in release version 2, 1 December 2026)

This section sets the runs recorded in this file beside the checks made by others. Sections 1 to 8 are the
record of our own runs and are unchanged.

**Verification record (version 2, 1 December 2026).** Two Lean artefacts are to be kept apart. *(i) Alpöge's release* (L. Alpöge, with Claude; 20 November 2026; 175,187 files). The joint statement of the Lean FRO and the Mathlib Initiative of 21 November 2026 says of this release: "We hereby certify that both the statement and the proof of the Riemann Hypothesis are correct"; the statement meant is Mathlib's `RiemannHypothesis`, and the criteria named are reproduced compilation, comparison of the statement by Comparator and by `con-leche --compare`, and acceptance of the exported proof by Lean's kernel, `con-leche`, `con-ron` and third-party checkers. The joint statement names the Riemann Hypothesis only; it was issued before `grh-lean` existed and says nothing about it. The checks of all five final theorems of that release, the three on Dirichlet L-functions included, are recorded by A. V. Sutherland (MIT; page last updated 27 November 2026) and, for compilation, axioms, kernel replay and `nanoda`, by M. O. Rubinstein (Waterloo; 21 November 2026). *(ii) `grh-lean`* (L. Sernau and colleagues at Anthropic, with Claude; after Alpöge; one commit, `72fead10`, 25 November 2026; a readable and a compact edition), the development that the present documents follow in its readable edition. Its README says: "The proof has passed machine checks only ... No mathematician has read it through, and no paper comes with it"; no maintainer has replied to any of the eight issues opened on the repository up to 30 November 2026. Independent checks of `grh-lean`: Sutherland's second page reports, for both editions and the same five theorems, compilation, the axioms `propext`, `Classical.choice`, `Quot.sound` only, kernel replay of every module, and `lake comparator --paranoid` (Lean v4.35.0) ending with "Your solution is okay!"; for the readable edition that run finished on 26 November 2026 on one machine and includes `lean4lean`, which accepted the readable export on the same day with 332 GB of memory (on a second machine with 128 GB it was stopped without a verdict). Rubinstein's second page (26 November 2026) reports `lake comparator --paranoid` on the compact edition, run without the sandbox. *Our own runs*, beside these: an offline build of commit `72fead10` (readable edition) on 26 November 2026, with the three axioms only; on 30 November 2026 (UTC) the official replay tool `leanchecker` (also in its paranoid, fresh and from-export modes), `nanoda`, `con-leche` and `con-ron` accepted both `grh-lean` (readable edition) and the package `TwinLadder`; our `lean4lean` run gave no verdict (stopped at 60 GiB of memory), and we did not run Comparator, so for `TwinLadder` neither of these two checks has been done. No human referee report on the mathematics has been published, for either artefact. Each sentence above reports what named programs accepted or what named persons state; the present document does not state in its own voice that the Riemann Hypothesis is proved. Sources (read on 30 November 2026): <https://leanprover-community.github.io/blog/posts/riemann-hypothesis/>; <https://math.mit.edu/~drew/grh/> and <https://math.mit.edu/~drew/shortgrh/>; <https://mrubinst.github.io/grh-lean-verification/> and <https://mrubinst.github.io/grh-lean-compact-check/>; <https://github.com/lsernau/grh-lean> (README and issues); our record: `papers/geometric-v2/lean/CHECKERS.md`.

## 1. Inputs

| | grh-lean | TwinLadder |
|---|---|---|
| Location in the container | `/work/grh-lean/grh` | `/work/twin` |
| Source state | commit `72fead102f663d5c7a407964a13dc0cf9d977207`, readable edition | built against the above (`require GRH path = "../grh-lean/grh"`) |
| Lean | 4.35.0 (`eb6cafb7290e8bd5f2937522d8d804f58f02bafc`) | same |
| Top module | `Main` | `TwinLadder` |
| Theorems | `riemannHypothesis`, `riemannZeta_eq_zero_re`, `LFunction_ne_zero_of_half_lt_re`, `LFunction_eq_zero_re`, `LFunction_eq_zero_re_of_isPrimitive` | the same five names in namespace `TwinLadder` |
| Compiled modules (`.olean`) of the project | 803 | 13 |

Nothing under `work/grh-lean` or `work/twin` was modified. All scripts and outputs are in
`~/rh-push/grh-build/checkers/` on the box (mounted as `/checkers`); copies are in `checker-logs/`.

## 2. Result table

`accepted` = exit status 0 with the accepting output quoted in section 5.

| Tool (what it checks) | grh-lean | TwinLadder |
|---|---|---|
| `leanchecker` on the top module (official kernel, replay of that module's declarations) | accepted (`Main`, exit 0, 3.7 s) | see next row (the name `TwinLadder` selects all 13 modules) |
| `leanchecker`, every project module, one process per module | accepted: 803 of 803 modules exit 0 (436 s) | accepted: 12 of 12 modules `TwinLadder.*` exit 0 (6.4 s); root module `TwinLadder` (imports only, 2,456-byte olean) not run separately |
| `leanchecker-paranoid`, same | accepted: `Main` exit 0 (4.5 s); 803 of 803 modules exit 0 (507 s) | accepted: 12 of 12 modules exit 0 (6.8 s) |
| `leanchecker --fresh` on the top module (official kernel, replay of every imported constant into an empty environment, Mathlib included) | accepted (exit 0, 2,513 s, peak 3.1 GB) | accepted (exit 0, 2,615 s, peak 3.1 GB) |
| `leanexport` (export of the five theorems with all dependencies) | written: 4,486,595,522 bytes | written: 4,489,428,589 bytes |
| `nanoda_bin` 0.4.19 on the export | accepted: 222,117 declarations (1,286 s, peak 10.5 GB) | accepted: 222,194 declarations (1,282 s, peak 10.5 GB) |
| `con-leche --verified` on the export | accepted: 216,567 declarations (108 s, peak 5.9 GB) | accepted: 216,644 declarations (121 s, peak 5.9 GB) |
| `con-ron --verified` on the export | accepted: 216,567 declarations (78 s, peak 7.5 GB) | accepted: 216,644 declarations (74 s, peak 7.7 GB) |
| `leanchecker --from-export` (official kernel on the export file) | accepted (2,423 s, peak 6.6 GB) | accepted (2,467 s, peak 6.6 GB) |
| `lean4lean` on the olean files | not run to a verdict: the binary cannot read the files (`incompatible header`), all 803 processes exit 1 | same: all 12 processes exit 1 |
| `lean4lean --import` on the export | no verdict: stopped at 60 GiB of memory after 54 min, while adding `New.Variety.tiltTheory`; no error message before that | no verdict: same, stopped at 60 GiB after 53 min at the same declaration |
| Comparator | not run: not installed in the container; fetching it needs network, and it needs a sandbox (landrun) | not run: same |
| `con-leche --compare` | not run: this binary has no such option (`--help` lists `--verified`, `--trusted`, `--jobs`, `--no-mark-persistent`, `--progress`, `--help`) | not run: same |
| Statement comparison, stand-in script `stmtcompare.lean` (written for this report; not Comparator) | accepted: `Main` against `Challenge.lean` | accepted: `TwinLadder` against `ChallengeTwin.lean` |

No tool reported a type-checking error on either project. Two things did not complete: `lean4lean`
(both input modes) and the tool Comparator. Details in sections 6 and 7.

Axioms. Each export declares exactly three axiom records: `propext`, `Quot.sound`,
`Classical.choice` (census of the export file, section 4). `nanoda_bin` was run with
`"permitted_axioms": ["propext", "Classical.choice", "Quot.sound"]` and
`"unpermitted_axiom_hard_error": true`, so it would have aborted on any other axiom record.
`con-leche` and `con-ron` decline (exit 2) at any axiom outside their pinned set. None of the
checkers prints an axiom list on success (`nanoda_bin` printed `Unable to print axioms`).

## 3. Tools and versions

All binaries are in `/work/home/.elan/toolchains/leanprover--lean4---v4.35.0/bin`.

| Tool | Version output | sha256 of the binary |
|---|---|---|
| `lean` | `Lean (version 4.35.0, x86_64-unknown-linux-gnu, commit eb6cafb7290e8bd5f2937522d8d804f58f02bafc, Release)` | |
| `lake` | `Lake version 5.0.0-src+eb6cafb (Lean version 4.35.0)` | |
| `leanchecker` | no `--version`, no `--help` (every argument starting with `-` is read as a flag, the rest as module names); usage taken from `src/lean/LeanChecker.lean` of the toolchain | `12c38901cdbfab178f1bf6145dd30012e9a3b2c11ca695292a5884fa3cbaddb6` |
| `leanchecker-paranoid` | no `--version`, no `--help`; same error messages and flag strings as `leanchecker` (`--fresh`, `--verbose`, `--silent`, `--from-export`); statically linked; embeds githash `eb6cafb7…` | `ca74d1e9a856149ed05acb600d8931a574dd9f465745beeaf93e3de7b7cbe274` |
| `leanexport` | `--version` prints the header `{"meta":{"exporter":{"name":"lean4export","version":"3.1.0"},"format":{"version":"3.1.0"},"lean":{"githash":"eb6cafb7290e8bd5f2937522d8d804f58f02bafc","version":"4.35.0"}}}` | `f6a6483d518a11b323c28b9bac176d2220df0e9fc3230833815db9586669c074` |
| `nanoda_bin` | `--help`: `nanoda_bin 0.4.19` | `cbf13950fc4a48f635a0beceeb5ed32dd82568b870cfd081b6391c1f2cf02ba5` |
| `con-leche` | `con-leche: unknown option --version` (no version string; embedded prelude header names Lean `4.35.0-rc3`) | `23a32522ea2c79f4ec8b48916272b37a423bda171e57cd83cfcf142eec50e621` |
| `con-ron` | `con-ron: unknown option --version`; help ends `this build's global allocator: mimalloc` | `60f4ca9fb9436c323789fa49aae33af6dcd1b9b54b43a66b461779ce79fd8eec` |
| `lean4lean` | no `--version`, no `--help`; statically linked; embeds `4.35.0-nightly-2026-09-06`, githash `c155094f54eab345cca3da867dbd888a34fbf0d2` | `baaec030a70c78562ced2c75866ab0d2410e81ce680b835179ed16570ad5ef97` |

Full help texts as printed: `checker-logs/help/*.txt`.

Where a tool prints no help, its flags were read from the toolchain source (`leanchecker`) or
from the message strings inside the binary (`leanchecker-paranoid`, `lean4lean`). What
`leanchecker-paranoid` does differently from `leanchecker` is not documented in the container;
the report states only its exit status.

## 4. Exports

Commands (cwd = project directory):

```
lake env leanexport Main -- riemannHypothesis riemannZeta_eq_zero_re LFunction_ne_zero_of_half_lt_re LFunction_eq_zero_re LFunction_eq_zero_re_of_isPrimitive > /checkers/exports/grh.ndjson
lake env leanexport TwinLadder -- TwinLadder.riemannHypothesis TwinLadder.riemannZeta_eq_zero_re TwinLadder.LFunction_ne_zero_of_half_lt_re TwinLadder.LFunction_eq_zero_re TwinLadder.LFunction_eq_zero_re_of_isPrimitive > /checkers/exports/twin.ndjson
```

| | grh.ndjson | twin.ndjson |
|---|---|---|
| Exit status | 0 | 0 |
| Size (bytes) | 4,486,595,522 | 4,489,428,589 |
| Lines | 82,339,526 | 82,393,476 |
| sha256 | `a28b40e7e90aa8477b01294d0afce119d1756d42b582c17a009f85694493396e` | `e07cc6d6547eb21ff9f8ff80fb2721d1262175beb50442461e703cbcd961805a` |
| Wall time | 157.8 s | 154.8 s |
| Peak memory (container cgroup, page cache included) | 14.4 GB | 13.1 GB |

Census of `twin.ndjson` (`census.sh`): 177,447 `thm`, 36,447 `def`, 2,662 `inductive`, 81 `opaque`,
4 `quot`, 3 `axiom` records = 216,644 declaration records. The three axiom records resolve to
`propext`, `Quot.sound`, `Classical.choice`. `grh.ndjson`: same three axioms, 216,567 declaration
records (log `grh-census.log.txt`). The TwinLadder export is the larger one by 77 records: the
TwinLadder theorems use grh-lean results, so their dependency closure contains most of the
grh-lean closure.

The exports stay on the box in `~/rh-push/grh-build/checkers/exports/` (8.4 GB); they are not copied here.

## 5. Commands and decisive output

Every step ran as

```
~/rh-push/bin/rhrun <label> <memGB> <cores> -- podman run --rm --network none --security-opt no-new-privileges --cap-drop ALL --memory <memGB>g --memory-swap <memGB>g --cpus <cores> -e LEAN_NUM_THREADS=<cores> -v ~/rh-push/grh-build/work:/work:Z -v ~/rh-push/grh-build/checkers:/checkers:Z localhost/rh-lean-base bash /checkers/run1.sh <label> <cwd> "<command>"
```

(`driver2.sh`; the two export steps and the help/probe steps used `driver.sh` or a direct `rhrun` call, the same line without `--memory/--memory-swap/--cpus`, see section 8.)
`run1.sh` puts the toolchain `bin` first on `PATH`, records start, exit status, wall time and the
container's `memory.peak`. Log of each step: `checker-logs/logs/<label>.log.txt` (written as `<label>.log` by the drivers; renamed for this repository). cwd is
`/work/grh-lean/grh` for `grh-*` and `/work/twin` for `twin-*`.

### 5.1 Kernel replay (`leanchecker`, `leanchecker-paranoid`)

`leanchecker` prints nothing on success; with `-v` it prints `replaying <module>`.

| Label | Command | Exit | Output | Wall | Peak mem |
|---|---|---|---|---|---|
| grh-leanchecker-Main | `lake env leanchecker Main` | 0 | (none) | 3.7 s | 0.55 GB |
| grh-paranoid-Main | `lake env leanchecker-paranoid Main` | 0 | (none) | 4.5 s | 0.64 GB |
| grh-leanchecker-permodule | `bash /checkers/permod.sh leanchecker 12 4` = `lake env leanchecker -v <module>` for each of 803 modules, 12 at a time | 0 | `processes exit 0: 803; processes exit nonzero: 0`, 803 lines `replaying <module>` | 435.7 s | 7.8 GB |
| grh-paranoid-permodule | same with `leanchecker-paranoid` | 0 | `processes exit 0: 803; processes exit nonzero: 0` | 507.1 s | 7.9 GB |
| twin-leanchecker-permodule | `bash /checkers/permod.sh leanchecker 12 4` | 0 | `processes exit 0: 12; processes exit nonzero: 0` | 6.4 s | 5.2 GB |
| twin-paranoid-permodule | same with `leanchecker-paranoid` | 0 | `processes exit 0: 12; processes exit nonzero: 0` | 6.8 s | 5.0 GB |
| grh-leanchecker-fresh | `lake env leanchecker --fresh -v Main` | 0 | `replaying Main with --fresh` | 2,512.7 s | 3.1 GB |
| twin-leanchecker-fresh | `lake env leanchecker --fresh -v TwinLadder` | 0 | `replaying TwinLadder with --fresh` | 2,615.4 s | 3.1 GB |

`leanchecker` prints no count of declarations. The non-fresh mode replays the declarations a
module adds on top of its imports; `--fresh` replays every constant of the module and of all its
imports (project, grh-lean for TwinLadder, Mathlib, core) into an empty environment.

Failed first attempt, kept in the logs: `lake env leanchecker Statements Lib New Main`
(grh-leanchecker-all), `lake env leanchecker TwinLadder` and `lake env leanchecker-paranoid TwinLadder`
were killed at the 64 GB container limit after 11 to 16 s (exit 137, `memory.peak` 68,719,476,736).
Cause: with several modules the tool starts one task per module in a single process, and each
task loads its own copy of the imported environment. This is a resource limit of the tool's
multi-module mode, not a kernel verdict. Remedy used: one process per module (`permod.sh`).

### 5.2 Export checkers

| Label | Command | Exit | Accepting line (verbatim) | Wall | Peak mem |
|---|---|---|---|---|---|
| grh-nanoda | `nanoda_bin /checkers/cfg/nanoda-grh.json` | 0 | `Checked 222117 declarations with no typechecker errors, 1 pretty printer errors: [ "Unable to print axioms", ]` | 1,286.4 s | 10.5 GB |
| twin-nanoda | `nanoda_bin /checkers/cfg/nanoda-twin.json` | 0 | `Checked 222194 declarations with no typechecker errors, 1 pretty printer errors: [ "Unable to print axioms", ]` | 1,281.8 s | 10.5 GB |
| grh-conleche | `con-leche --verified --jobs=24 --progress=20000 /checkers/exports/grh.ndjson` | 0 | `con-leche: accepted 216567 declarations (--verified)` | 107.9 s | 5.9 GB |
| twin-conleche | `con-leche --verified --jobs=24 --progress=20000 /checkers/exports/twin.ndjson` | 0 | `con-leche: accepted 216644 declarations (--verified)` | 120.8 s | 5.9 GB |
| grh-conron | `con-ron --verified --jobs=16 --progress=20000 /checkers/exports/grh.ndjson` | 0 | `con-ron: accepted 216567 declarations (--verified)` | 77.8 s | 7.5 GB |
| twin-conron | `con-ron --verified --jobs=16 --progress=20000 /checkers/exports/twin.ndjson` | 0 | `con-ron: accepted 216644 declarations (--verified)` | 74.4 s | 7.7 GB |
| grh-leanchecker-fromexport | `leanchecker --from-export /checkers/exports/grh.ndjson` | 0 | `Lean default kernel accepts the solution` | 2,422.6 s | 6.6 GB |
| twin-leanchecker-fromexport | `leanchecker --from-export /checkers/exports/twin.ndjson` | 0 | `Lean default kernel accepts the solution` | 2,466.9 s | 6.6 GB |

nanoda configuration (`cfg/nanoda-*.json`): `export_file_path`, `use_stdin: false`,
`permitted_axioms: [propext, Classical.choice, Quot.sound]`, `unpermitted_axiom_hard_error: true`,
`nat_extension: true`, `string_extension: true`, `print_success_message: true`. The pretty-printer
message `Unable to print axioms` concerns the success message, not type checking; the exit status is 0.

The counts differ between tools because the units differ: con-leche and con-ron count the file's
declaration records (an inductive block is one record); nanoda counts constants, where the members
of an inductive block count separately (con-leche `--help`, section "THE VERDICT LINE'S COUNT").

Other lines of the con-leche / con-ron runs (grh): `parse done: 216567 fold records`,
`install done: 216567/216567 declarations installed, 213885 checks pending`,
`check done: 213885/213885`. TwinLadder: `216644`, `213962 checks pending`, `check done: 213962/213962`.

## 6. lean4lean

`lean4lean` has no help output. Its message strings list `--fresh`, `--verbose`, `--compare`,
`--import`, `--config:<field>=<value>`.

(a) On olean files: `lake env lean4lean -v <module>` for each module (`permod.sh lean4lean 12 4`).
All 803 (grh-lean) and 12 (TwinLadder) processes exit 1 with, for example,

```
replaying TwinLadder.Final
lean4lean found a problem in TwinLadder.Final:
failed to read file '/work/twin/.lake/build/lib/lean/TwinLadder/Final.olean', incompatible header
```

Diagnosis: the binary is statically linked against Lean `4.35.0-nightly-2026-09-06`
(githash `c155094f…`); the olean files were written by Lean 4.35.0 (githash `eb6cafb7…`), and an
olean header carries the githash of its compiler. The message is about the file format. No
declaration was checked, so this is neither an acceptance nor a rejection of any proof. Running it
on olean files would need lean4lean rebuilt with the 4.35.0 toolchain (needs its source, hence
network) or the projects rebuilt with that nightly (not installed).

(b) On the export: `lean4lean --verbose --import /checkers/exports/<project>.ndjson`. The run reads
the export and prints `adding <kind> <name>` per declaration. Both runs printed about 193,700
such lines in the first 25 minutes without any error, then stopped printing while memory grew by
about 2 GB per minute; the in-container watchdog stopped them at 60 GiB of anonymous memory
(exit 143; grh: 3,238.9 s, twin: 3,154.1 s; `memory.peak` 64.8 / 64.7 GB). A third run of the
TwinLadder export through a pseudo-terminal (line-buffered output, stopped by `timeout` after
35 min, label `twin-lean4lean-import-tty`) shows the last line printed:

```
adding defnDecl New.Variety.tiltTheory
```

So lean4lean does not finish the grh-lean definition `New.Variety.tiltTheory` within 64 GB; that
definition is in the dependency closure of both exports. The other four kernels (official kernel
in three modes, nanoda, con-leche, con-ron) accepted the same exports, this declaration included.
lean4lean printed no rejection. Result: no verdict from lean4lean on either project. The
`--config:` fields (a "FuelConfig") are not documented in the container and were not tried.

## 7. Statement comparison

Comparator: not run. No `comparator` or `landrun` binary exists in the container or under
`work/home`; obtaining them needs network, and Comparator's sandbox needs privileges the runs do not
have (`--cap-drop ALL`, `no-new-privileges`). `con-leche --compare`: the installed binary has no
such option.

Stand-in, clearly not the same tool: `stmtcompare.lean` (in `checker-logs/`, sha256
`00de4730…` at run time as listed in `cmp-build2.log.txt`), run with `lean --run`. For each of the five
names it loads the challenge module and the solution module and checks that
(i) the solution constant is a theorem with the same universe parameters and a structurally equal type;
(ii) every constant reachable from the challenge statement (through types, definition values,
constructors and recursor rules, not through proofs) is identical in the solution environment;
(iii) the axioms reachable from the solution theorem are among `propext`, `Quot.sound`,
`Classical.choice`. It does not re-check proofs (sections 5 and 6 do that), and it has no sandbox.

Challenge modules, compiled to `/checkers/build/*.olean` with `lean -o` (nothing written under `work/`):
- `Challenge.lean` of grh-lean, unmodified (sha256 `b729a3ccbc3290cf9d9356d8dd8009ad19b5bad10bb50d5a4711ff3d5133b055`);
- `challenge/ChallengeTwin.lean`: the same five statements, names in namespace `TwinLadder`, `sorry` proofs, importing only `Statements`;
- `challenge/ChallengeNeg.lean`: negative control, second statement altered (`s.re = 1 / 3`).

| Label | Command (under `lake env`, `LEAN_PATH` extended by `/checkers/build`) | Exit | Final line |
|---|---|---|---|
| cmp-grh | `lean --run /checkers/stmtcompare.lean Challenge Main -` | 0 | `STMTCOMPARE ACCEPT: Main against Challenge (namespace -)` |
| cmp-twin | `lean --run /checkers/stmtcompare.lean ChallengeTwin TwinLadder TwinLadder` | 0 | `STMTCOMPARE ACCEPT: TwinLadder against ChallengeTwin (namespace TwinLadder)` |
| cmp-neg | `lean --run /checkers/stmtcompare.lean ChallengeNeg Main -` | 1 | `FAIL riemannZeta_eq_zero_re: types differ` / `STMTCOMPARE REJECT: Main against ChallengeNeg (namespace -)` |

Per-theorem lines (grh-lean; TwinLadder lines are in `cmp-twin.log.txt`):

```
OK   riemannHypothesis: type in Main structurally equal to type in Challenge
OK   riemannHypothesis: 5024 constants reachable from the statement, all identical in both modules
OK   riemannHypothesis: 219974 constants reachable in Main (types and values); axioms #[propext, Classical.choice, Quot.sound]
INFO riemannHypothesis: axioms of the challenge constant #[propext, sorryAx, Classical.choice, Quot.sound]
```

and the same pattern for the other four (5,024 / 5,266 / 5,260 / 5,377 statement constants).
Wall time 190.5 s (grh), 146.9 s (twin); peak memory 13.0 GB / 10.3 GB.

## 8. Notes on the run environment

- Memory accounting. Rootless podman places the container in its own cgroup
  (`user.slice/libpod-<id>.scope`), outside the systemd unit that `rhrun` creates. The unit's
  `MemoryMax`/`CPUQuota` therefore do not bound the container, and `systemctl --user show <unit>
  -p MemoryPeak` reports only podman and conmon (about 17 MB; these values are in the logs as
  `systemd_MemoryPeak`). From the kernel-replay steps on, the limits were put on the container itself
  (`--memory <N>g --memory-swap <N>g --cpus <N>`), and `run1.sh` stops its own child above 60 GiB.
  Peak memory in this report is the container's `memory.peak` (page cache included).
  `/usr/bin/time` is not present in the image.
- The two export steps (and the short help/probe steps) ran before these container limits were
  added; their peaks were 14.4 GB or less. Every later step had the limits.
- At most two runs at a time; each at most 64 GB and 24 cores. No GPU use. No network.

## 9. Files

- `checker-logs/logs/*.log.txt`: one log per step (header, output, exit status, wall time, memory peak).
  The two `*-lean4lean-import.log.txt` files (11 MB each) are trimmed to their first and last 200 lines.
- `checker-logs/logs/attempt1/`: first attempt of the comparison steps (script error, fixed).
- `checker-logs/logs/permod/<project>-<tool>/`: `modules.txt`, `rc.txt` (exit status per module);
  the per-module outputs (one line `replaying <module>` each) are not copied, except samples.
- `checker-logs/driver*.out`: order and times of the steps, unit names.
- `checker-logs/{run1.sh,driver.sh,driver2.sh,permod.sh,census.sh,identify.sh,stmtcompare.lean,q-*.txt,cfg/,challenge/,help/}`: scripts, queues, configurations, help texts.
