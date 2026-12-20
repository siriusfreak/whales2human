# Reproduce the findings

Run from the root of a clone with **Python 3.11 or newer**. We used Python 3.12.4. Keep source material outside the checkout. The commands below use the original researchers' files or small summaries of our own decisions. The [source ledger](../SOURCES.md) identifies which is which.

## Start with one file

This reproduces the Dominica part of [W01](../discoveries/closing.md) and [F03](../theories/failed/one-click-left.md) from [Sharma et al.](../SOURCES.md#s01-dominica-dialogues). It needs no model, account or third-party Python package.

```sh
D="$HOME/whales2human-inputs"
mkdir -p "$D/S01"
curl -fLsS https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv -o "$D/S01/sperm-whale-dialogues.csv"
python3 -I experiments/closing.py --dominica "$D/S01/sperm-whale-dialogues.csv"
```

Expect **115 eligible**, 41 without a forecast, **71/74** correct within two clicks. With close same-date comparisons, the result is 52/54 versus 32.67 expected. The exact one-click forecast gives 34/54 versus 7.83. Compare the [Pacific reversal](../theories/failed/one-click-left.md).

## Other recordings

Keep `D` set as above. Make a folder for each archive you choose. Pass one or more options to [closing.py](closing.py). For the CSV files it checks SHA-256 before reading. Preserve the original bytes and line endings.

| Option | File or directory under `$D` | Expected within two | Matched vs expected |
| --- | --- | ---: | ---: |
| `--pacific` | [S02](../SOURCES.md#s02-pacific-codas) `S02/pacific_coda_data.csv` | 268/285 | 123/129 vs 105.17 |
| `--galapagos` | [S03](../SOURCES.md#s03-galapagos-codas) `S03/codasp.galapagos.20260423.csv` | 10/13 | No matches |
| `--may` | [S04](../SOURCES.md#s04-may-recordings) `S04/` with the worksheets below | 4/4 | 2/2 vs 0 |
| `--birth` | [S05](../SOURCES.md#s05-birth-encounter) `S05/Haifa_annotations.csv` | 79/84 | 72/76 vs 42.17 |

Example after downloading the [main Pacific CSV](https://osf.io/download/9hwmj/?version=2) from the credited archive and placing it in `$D/S02`.

```sh
python3 -I experiments/closing.py --pacific "$D/S02/pacific_coda_data.csv"
```

For the optional May replay, use `xlrd==2.0.2` in a virtual environment. The first worksheet gives click arrival times from column five onward. The 27 files follow the pattern `sw140a_Coda_2.xls`.

- `sw140a` numbers 2, 3, 15, 16
- `sw140b` numbers 7, 8, 11, 12, 13, 14, 25, 27, 28, 30, 31, 33, 36, 38
- `sw143a` numbers 1 through 9

We omit `sw140b` numbers 19, 21 and 26 as overlapping views. The [input checksums](inputs.sha256) are relative to `$D` and cover all 27 spreadsheets, the five source CSVs and the 12 W02 tag files. They identify the launch inputs. The scripts do not fetch or execute source code.

To compare checksums for the files you have, run this from the checkout on macOS or Linux. Change the source prefix to the collection you are checking.

```sh
grep '  S04/' experiments/inputs.sha256 | (cd "$D" && shasum -a 256 -c -)
```

## Which recordings count

The [Dominica dialogue file](../SOURCES.md#s01-dominica-dialogues) has 13 dates. Its development dates are 2014-04-16, 2014-04-24, 2014-04-29, 2015-03-02, 2015-03-19, 2015-03-26 and 2015-03-31. The six remaining dates from 2015-04-01 onward have already been scored. [F04](../theories/failed/dive-state.md) preserves the result. They cannot provide another unseen test. Do not select settings on them.

One event can appear on multiple tags. W01 keeps the first view of equal-length Dominica or May sequences whose gaps differ by less than 2 ms on different recorders that day. A study assigning calls to wearers must instead exclude disputed credits. Never count multiple views as independent evidence. The dialogue table is a partial annotation. An empty interval cannot establish silence.

## Dive forecasts

[W02](../discoveries/dive.md) has two levels of reproduction.

```sh
python3 -I experiments/dive.py
```

The [45 derived events](dive-events.csv) have source row locators and three binary decisions. `fast` means the fifth click arrived under half a second from the first. `descending` means prior downward speed reached 0.9 m/s. `away` means at least 20 minutes to the next sustained visit to the top 10 m. This script recomputes **42 sound hits, 43 movement hits and 26.24 expected**. It counts every possible reassignment of fast labels within a tag and compares whole dates separately.

For the original sensor replay, download the 12 processed `prh10.mat` files listed under S06 in [inputs.sha256](inputs.sha256) from [Jacobs et al.](../SOURCES.md#s06-depth-and-posture). Put them in `$D/S06`. Together they occupy about 577 MB. Install NumPy and SciPy in an isolated environment. The example also installs the optional May reader.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install numpy scipy xlrd==2.0.2
.venv/bin/python -I experiments/dive.py --dialogues "$D/S01/sperm-whale-dialogues.csv" --tags "$D/S06"
.venv/bin/python -I experiments/closing.py --may "$D/S04"
```

We ran the pressure replay with NumPy 2.4.6 and SciPy 1.15.3. It reconstructs the three decisions on all 45 original rows. It replaces the first pressure sample, stops before possible tag release, and requires complete coverage. This run keeps the sample fixed. It cannot test the original caller assignments or independently reselect the excursions. The medians in the report come from the original continuous-time analysis.

## Paired starts

```sh
python3 -I experiments/paired_starts.py
```

[W03](../discoveries/paired-starts.md) uses [19 derived opportunities](paired-starts.csv). The `earlier` and `later` columns refer to source row numbers or local reconstructed May tracks. `lag_ms` is the delay from the earlier to the later start. `margin_ms` subtracts the earlier voice's first gap from that delay. `both_split` records whether both new calls met the split-five definition.

The script rotates outcomes cyclically within each recording, preserving their order. Expect **3/4 versus 0/15**, a mean of 0.98 among the four under rotation, and **3/8** at 300 ms. The rotation replay takes the acoustic analysis as input. A new interpretation of the tracks should preserve the original scoring alongside the proposed change.

## Fourth click

[W04](../discoveries/fourth-click.md) comes with [counts by source and day](fourth-by-day.csv). Each row records the number of sharp and mild openings, the number in each group reaching seven, the matched subset and its reference. The reference is stored in sixths because a case can have one, two or three comparison calls. Divide the sum of `expected_sixths` by six.

```sh
python3 -I experiments/fourth.py
```

The four Caribbean groups give **51/107 versus 34/1,293**, with **48/99 versus 12 expected** after matching. The summary replay does not regenerate the original pairings or the reassignment of clicks hidden by overlap. Use [the selection rules](../discoveries/fourth-click.md) and [sources](../SOURCES.md) to challenge those steps.

## Voice marker audit

[Voice marker](../theories/current/voice-marker.md) checks the wearer label with each coda's inter-pulse interval. It reads the [Assayag et al. table](../SOURCES.md#s22-dswp-retagged-table) and, for the S01 join and launch rows, the dialogue file. Standard library only. The upstream notebook is neither needed nor run.

```sh
mkdir -p "$D/S22"
curl -fLsS https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$D/S22/dswp-2014-2016-retagged-maor-2025.csv"
python3 -I experiments/ipi_roles.py "$D/S22/dswp-2014-2016-retagged-maor-2025.csv" --dialogues "$D/S01/sperm-whale-dialogues.csv" --explore
```

The [frozen plan](ipi-roles-plan.md) defines P1–P3. Expect delta **0.05 ms**, 19 tags with a signature, **329 links**, P2 **8/8 inconclusive**, a geometry median of **+0.0167 ms** and P3 **inconclusive** (7/8 strictly below the 10th percentile, 0.0583 ms). Lines after `EXPLORATORY` were chosen after seeing that result. E4 resolves the double credits: 37 on 29 April 2014 go to sw119b, 7 + 1 split on 31 March to sw090a, 6 on 1 April to sw091b. Only the last two dates are supported by voices known from other deployments. E3 and E5 flag W02 rows 2100 and 2152.

After the plan was frozen we found 342 click IPIs of `65535`, a missing-value code. The script drops them. `--literal` keeps them, as the plan reads. That changes three descriptive P1 counts and no verdict. One 54-click coda lists only 40 gaps; links use the gaps present. The second implementation reproduced every planned number. It counted the 9 links with a blank `Focal` (sw133b) separately, which gives 162 single-focal links instead of 171.

## Partner call and fluke strokes

[Partner call and strokes](../theories/current/partner-fluke.md) needs the [S22 table](../SOURCES.md#s22-dswp-retagged-table) downloaded as in the [voice marker audit](#voice-marker-audit) and eight [S06](../SOURCES.md#s06-depth-and-posture) tag files: `sw14_119a/b`, `sw15_078a/c`, `sw15_090a/b`, `sw15_091a/b`, each `prh10.mat`. Their SHA-256 values are in [inputs.sha256](inputs.sha256); the two `sw15_091` files come from the same Mendeley listing. Use NumPy and SciPy as for the [dive replay](#dive-forecasts).

```sh
.venv/bin/python -I experiments/partner_fluke.py "$D/S22/dswp-2014-2016-retagged-maor-2025.csv" "$D/S06" --onsets
```

Expect **5 eligible partner episodes, O 3, E 1.17, P(X>=O) 0.0743**, and the verdict *INCONCLUSIVE (fewer than 15 eligible partner episodes)*. The third-whale result is 1 episode, O 1, E 0.07. A second implementation written only from the [plan](partner-fluke-plan.md) reproduced every count, onset and sensitivity value.
## Positive control

[Positive control](../theories/failed/positive-control.md) tests the listener-response design on sperm whales exposed to sonar and killer-whale sounds. Standard library only.

```sh
mkdir -p "$D/S23"
curl -fLsS https://zenodo.org/api/records/5014421/files/spermwhale_sonar_state_series.csv/content -o "$D/S23/spermwhale_sonar_state_series.csv"
python3 -I experiments/positive_control.py "$D/S23/spermwhale_sonar_state_series.csv" --explore
```

The [plan](positive-control-plan.md) was frozen before any outcome. Expect 31 exposure and 4 control period starts; **1 exposure and 1 control scored**; verdict *FAILS* for both outcomes. Lines after `EXPLORATORY` were added afterwards. They show 5 of 6 whales with a lower buzz share during exposure, and the looser design at **5 cues, O 4, E 1.93, p 0.0683**. A second implementation written only from the plan reproduced the planned counts.

## Matched-rate test

[A partner's call did not make the listener swim more](../theories/failed/partner-strokes.md) uses the inputs of the [positive control](#positive-control) and the [partner-stroke test](#partner-call-and-fluke-strokes). It imports `partner_fluke.py` and `positive_control.py` from this folder.

```sh
.venv/bin/python -I experiments/matched_rate.py "$D/S23/spermwhale_sonar_state_series.csv" "$D/S22/dswp-2014-2016-retagged-maor-2025.csv" "$D/S06"
```

Expected output:

- **Stage 1:** 13 exposures, D 15.22, p 0.0006; controls p 0.49; *PASS*; calibration 0.600 at n = 5 and 1.000 at n = 10.
- **Stage 2:** 32 partner calls, X −0.669, p 0.70; third-whale 9 calls, X +2.087, p 0.004; *FAIL (design powered at this n in Stage 1)*.

A second implementation written only from the [plan](matched-rate-plan.md) gave the same counts and verdicts. Its p values differ by under 0.02 because it uses a separate random stream.

## Voice quorum

[Several voices did not precede a listener's dive](../theories/failed/voice-quorum.md) needs the S22 table and the S06 `prh10.mat` files of the 21 listed tags. All 27 S06 checksums are now in [inputs.sha256](inputs.sha256).

```sh
.venv/bin/python -I experiments/voice_quorum.py "$D/S22/dswp-2014-2016-retagged-maor-2025.csv" "$D/S06"
```

Expected output:

- 21 quorum cues: 0 departures vs 0.67 expected, p 1.0000.
- Placebo: 21 cues, 0 vs 0.35.
- Verdict *FAIL*.
- The `POST HOC` line (added after the result) gives a base rate of 0.032 per cue: at least 3 departures, a rate ratio of about 4.5, would have been needed for p < 0.05.

A second implementation written only from the [plan](voice-quorum-plan.md) reproduced the numbers. It excluded sw078b, sw114a and sw115b for lacking a signature, which changes no cue.

## Contributions

When reporting a discrepancy, give the source release, command, environment, observed value and comparison. Include the failing case in your PR. Preserve the public launch result when proposing a correction and link the two records in [LOG.md](../LOG.md).
