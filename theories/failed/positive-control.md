# T-89 · Would our listener test detect a response we know happened?

**No, not at the sample sizes we use.** We applied the listener-response design common in this repository to sperm whales exposed to sounds with documented effects: naval sonar and killer-whale playbacks. Under the frozen rules **1 of 31** exposures could be scored, and the control **failed**. A looser version, chosen after seeing that result, scored 5 exposures. It leaned in the documented direction (4 foraging stops against 1.93 expected) without reaching significance. That is nearly the same pattern as the partner-call test in [#76](https://github.com/DenisSergeevitch/whales2human/pull/76): 5 calls, 3 onsets against 1.17 expected.

Read null or inconclusive listener results here with this in mind. With about five usable cues, our design cannot tell a real, documented response from none.

## The test

[Isojunno et al. (2016)](../../SOURCES.md#s23-norway-sonar-states) tagged 12 sperm whales off Norway. They exposed them to 1–2 kHz and 6–7 kHz sonar and to killer-whale sound playbacks. As controls they used a ship approach without sonar and a noise playback. Their models showed that whales buzz (feed) less during sonar and killer-whale sounds. The per-minute series is public, CC0.

The [plan](../../experiments/positive-control-plan.md) was frozen before any outcome was computed. Its design mirrors our listener tests:

- **Cue:** the first minute of each exposure or control period.
- **Eligible:** the whale buzzed in the 5 minutes before, and 10 minutes of data follow.
- **Outcome:** no buzz in the next 10 minutes.
- **Comparison:** the same whale's own rate of 10-minute buzz-free stretches after foraging, over baseline minutes within ±2 hours.
- **Pass:** exposures reach O/E ≥ 1.5 with p < 0.05, and controls do not.

## Result

| | Exposure cues | Control cues |
| --- | ---: | ---: |
| Period starts | 31 | 4 |
| Not foraging just before, or too little data after | 20 | 3 |
| Fewer than 10 nearby baseline minutes | 10 | 0 |
| **Scored** | **1** | **1** |
| Foraging stopped, observed / expected | 0 / 0.19 | 1 / 0.54 |

**Verdict: the positive control fails.** Most exposures began when the whale was not foraging. In other cases the neighbouring hours were labelled exposure or post-exposure, not baseline. The secondary outcome, a change of behavioural state within 10 minutes, scored the same single exposure (O/E 2.38, p = 0.42). It also fails. A second implementation written only from the plan reproduced every count. It read two points more literally than our first draft did: a period that starts at the beginning of a record is not a cue, and the secondary outcome keeps the foraging rule. We adopted both readings.

## Trying to rescue it (exploratory)

These checks were added after the planned result. They are not a test.

- **The series has no gaps** (one-minute steps on every tag), so the abstentions are not a data error.
- **The documented response is visible in raw rates.** 5 of 6 whales with both baseline and exposure minutes buzzed less often during exposure (sign test p = 0.11). For example, sw09_160a buzzed in 0.364 of baseline minutes and 0.114 of exposure minutes.
- **A looser design:** foraging in the previous 10 minutes, and a base rate from all baseline minutes of the same whale. It scores 5 exposures: 4 stops against 1.93 expected (O/E 2.07, p = 0.068). Controls: 1 against 1.11.

## What this means

- A null listener result built from 5–10 cues cannot rule out even a response as strong as stopping feeding at a sonar. Report the number of scorable cues next to every null, and do not retire a theory on fewer than about 15.
- Eligibility rules that require a particular prior state ("resting", "foraging") discard most cues, because the prior state rarely holds at the moment of the cue. This happened here (1 of 31 scored) and in #76 (5 of 34).
- Local baselines need unexposed neighbouring time. Back-to-back events leave none.

**Next test.** Freeze a design on this dataset that scores most cues: a per-whale rate model of buzzing with a regression on exposure, instead of eligibility-gated onsets. Show that it detects the sonar effect at n ≤ 15. Then apply it unchanged to coda cues on two-tag days.

[Plan](../../experiments/positive-control-plan.md) · [Replay](../../experiments/README.md#positive-control) · [Log](../../LOG.md) · [Source](../../SOURCES.md#s23-norway-sonar-states)
