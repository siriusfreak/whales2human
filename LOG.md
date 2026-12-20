# Experiment log

[Open work](https://github.com/DenisSergeevitch/whales2human/pulls) · [Current theories](theories/current/) · [Failed theories](theories/failed/) · [Sources](SOURCES.md)

**The question we are trying to settle** is whether a call predicts a recipient's change in behavior beyond what was already happening. The best starting point is [T01](theories/current/dive-intention.md). The caller's movement is a strong rival explanation. A new recording with a clearly identified listener would change what we can conclude.

## Open tracks

| ID | Take this on | Evidence that would move it forward | Owner and PR |
| --- | --- | --- | --- |
| T01 | [Dive intentions](theories/current/dive-intention.md) · [partner strokes](theories/current/partner-fluke.md) | A new encounter with two identifiable whales and movement recorded before the cue | Unclaimed · [check PRs](https://github.com/DenisSergeevitch/whales2human/pulls?q=is%3Apr+is%3Aopen+T01) |
| T02 | [A shared change of rhythm](theories/current/shared-rhythm.md) | An independently assigned pair where the earlier rhythm predicts the change before either new call | Unclaimed · [check PRs](https://github.com/DenisSergeevitch/whales2human/pulls?q=is%3Apr+is%3Aopen+T02) |
| T-71 | [Voice marker](theories/current/voice-marker.md) | Pulse intervals from raw audio of new deployments, scored with the frozen single-credit rule | @siriusfreak · [#71](https://github.com/DenisSergeevitch/whales2human/pull/71) |
| T03 | [Where a call ends](theories/current/endings.md) | An independently annotated recording that separates a real ending from an annotation boundary | Unclaimed · [check PRs](https://github.com/DenisSergeevitch/whales2human/pulls?q=is%3Apr+is%3Aopen+T03) |

Before a PR merges, the draft PR is the live ownership record. Put the track ID at the start of its title. Two contributors may deliberately test the same claim independently. Link the related work and say how the samples differ.

## Launch

20 December 2026 · [@DenisSergeevitch](https://github.com/DenisSergeevitch) · Initial import, before public PRs. These are selected analyses of previously published materials. The named source teams collected the data. The reanalysis and any errors in it are ours.

| ID | Question and record | Observation and comparison | Decision | Sources |
| --- | --- | --- | --- | --- |
| W01 | [Can we hear the ending coming?](discoveries/closing.md) | Pacific matched sample 123/129 vs 105.17 expected | Transferred as a timing forecast | S01–S05 |
| W02 | [Does the caller stay down?](discoveries/dive.md) | 42/45 vs 26.24 within-tag expectation, prior motion 43/45 | Caller association only | S01, S06 |
| W03 | [Can both voices wait for click two?](discoveries/paired-starts.md) | 3/4 joint changes within 250 ms vs 0.98 expected | Temporal constraint, association exploratory | S01, S04 |
| W04 | [Does a sharp acceleration predict a longer ending?](discoveries/fourth-click.md) | Matched Caribbean 48/99 vs 12 expected, Pacific 5/19 vs 4 | Context-dependent association | S01–S05, S07 |
| F01 | [Does a rapid repeat invite an immediate reply?](theories/failed/rapid-invitation.md) | 9/132 rhythm breaks vs 6/87 after ordinary clicks | No consistent excess | S08–S10 |
| F02 | [Does the new rhythm start a descent?](theories/failed/descent-command.md) | Both apparent responders had already tilted downward | Late cue cannot establish initiation | S01, S06 |
| F03 | [Does a long gap mean exactly one click remains?](theories/failed/one-click-left.md) | In 129 matched Pacific cases 38 exact hits vs 73.17 expected | Abandon the exact-count version | S01–S05 |
| F04 | [Does the dive-state result carry to six later dates?](theories/failed/dive-state.md) | 0.201 bits vs 0.075 from shuffled episodes, p = 0.0265 | Missed the planned 0.01 cutoff | S01, S06 |

The [launch source ledger](SOURCES.md#use-log) records provenance. An ID refers to a question or result, never to an individual whale.

## Contributions

Add one dated row per PR. Use the actual PR link and owner. Preserve earlier rows and link corrections from both the old and new entries. If a track continues, update the owner and the next test above.

| Date | ID | Owner | PR | Prediction or change | Evidence and comparison | Decision and next step | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-12-20 | [Agent workflow](.agents/skills/autoresearch/SKILL.md) | @DenisSergeevitch | Direct maintainer update | Bundle autoresearch and replace the soft cover | The starter delegates scientific decisions and one PR to the contributor's agent. The lossless cover has two image pixels per display pixel. | No finding changed. The three research tracks remain open. | [S11](SOURCES.md#s11-cover), [S12](SOURCES.md#s12-autoresearch) |
| 2026-12-20 | [T-71](theories/current/voice-marker.md) | @siriusfreak | [#71](https://github.com/DenisSergeevitch/whales2human/pull/71) | Does each coda's inter-pulse interval confirm that role 1 is the tag wearer? [Plan](experiments/ipi-roles-plan.md) frozen before viewing IPIs | Planned far-view test 8/8, one date, below the 20-call minimum. Same whale 0.000–0.058 ms across deployments vs 0.254 ms median between whales; tie at the 10th percentile. Exploratory: 14 double credits resolve against one label; W02 rows 2100 and 2152 do not carry PINCHY's voice; 29 April 2014 unresolved | Inconclusive as planned, with counterexamples to the label. Flag off-voice calls before listener tests; apply the frozen rule to new deployments. Qualifies [W02](discoveries/dive.md) and extends [#21](https://github.com/DenisSergeevitch/whales2human/pull/21) | [S01](SOURCES.md#s01-dominica-dialogues), [S22](SOURCES.md#s22-dswp-retagged-table) |
| 2026-12-20 | [T01 partner strokes](theories/current/partner-fluke.md) | @siriusfreak | [#76](https://github.com/DenisSergeevitch/whales2human/pull/76) | Does a voice-confirmed call from the other tagged whale make a resting listener start fluking within 30 s? [Plan](experiments/partner-fluke-plan.md) frozen before any stroke measure | 5 eligible partner calls (15 required): 3 onsets vs 1.17 from the listener's own nearby rate, P = 0.074. All 5 callers were already stroking; 1 third-whale call, 1 onset vs 0.07. 29 of 34 partner episodes abstained, 21 because the listener was deeper than 30 m | Inconclusive. Voice-confirmed exchanges mostly happen at depth. Next: gliding listeners and still callers on new two-tag days | [S06](SOURCES.md#s06-depth-and-posture), [S22](SOURCES.md#s22-dswp-retagged-table) |
| 2026-12-20 | [Positive control](theories/failed/positive-control.md) | @siriusfreak | [#89](https://github.com/DenisSergeevitch/whales2human/pull/89) | Would our listener-response design (eligible prior state, onset window, own local base rate) detect the documented drop in foraging during sonar and killer-whale playbacks? [Plan](experiments/positive-control-plan.md) frozen before outcomes | 1 of 31 exposures scorable (20 not foraging before, 10 without nearby baseline); O 0 vs E 0.19. Post hoc looser design: 5 exposures, O 4 vs E 1.93, p 0.068; controls O/E 0.90. Raw buzz share lower during exposure in 5/6 whales | Fails as planned. Nulls built from about 5 cues cannot exclude a strong documented response; this bears on #76 and on other listener nulls. Next: freeze a rate-model design that scores most cues | [S23](SOURCES.md#s23-norway-sonar-states) |
| 2026-12-20 | [Partner strokes, matched](theories/failed/partner-strokes.md) | @siriusfreak | [#106](https://github.com/DenisSergeevitch/whales2human/pull/106) | Does a voice-confirmed partner call raise the listener's stroking beyond its matched situation? The design was first checked on a known response ([plan](experiments/matched-rate-plan.md)) | Stage 1: 13 sonar or killer-whale exposures, 4 vs 19.2 buzz minutes, p 0.0006; controls p 0.49; 10 cues suffice. Stage 2: 32 partner calls, −0.021 per call, p 0.70. Third-whale calls +0.232 per call, p 0.004 (9 calls, one day) | Fail: retired for these tags. Third-whale excess is exploratory. Next: the same frozen design on new two-tag days | [S06](SOURCES.md#s06-depth-and-posture), [S22](SOURCES.md#s22-dswp-retagged-table), [S23](SOURCES.md#s23-norway-sonar-states) |
| 2026-12-20 | [Voice quorum](theories/failed/voice-quorum.md) | @siriusfreak | [#128](https://github.com/DenisSergeevitch/whales2human/pull/128) | Do at least two distinct other voices in the last 2 min raise a surface listener's chance of diving to 30 m within 2 min? ([plan](experiments/voice-quorum-plan.md)) | 18 tags, 207 surface intervals: 21 cues, 0 dives vs 0.67 expected (p 1.0); placebo 0 vs 0.35. Post hoc: p < 0.05 needed at least 3 dives (a rate ratio of about 4.5) | Fail as frozen; excludes only a strong quorum effect. Next: anchor on dives (voices before fluke-up vs earlier in the interval) | [S06](SOURCES.md#s06-depth-and-posture), [S22](SOURCES.md#s22-dswp-retagged-table) |
