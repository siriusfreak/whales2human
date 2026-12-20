# Several voices did not precede a listener's dive, but the test could see only a large effect

**Retired as frozen, with a design lesson.** Meerkats move off once about three group members have given move calls (Bousquet, Sumpter & Manser 2011, [doi:10.1098/rspb.2010.1739](https://doi.org/10.1098/rspb.2010.1739)). We asked whether a sperm whale at the surface dives sooner after hearing at least two *distinct* other whales (told apart by their pulse intervals) in the last two minutes. Over 18 tags and 207 surface intervals, none of the 21 such moments was followed by a dive to 30 m within two minutes. The listener's own matched moments predicted 0.67. Under the frozen rule that is a **failed prediction with low sensitivity**: the outcome is rare at the moments the rule picks, so the test could have passed only with a large excess.

## What we tested

The [plan](../../experiments/voice-quorum-plan.md) was frozen before any departure was computed against voices. For every tag in [S19A](../../SOURCES.md#s19a-retagged-deployment) with a 10 Hz [S06](../../SOURCES.md#s06-depth-and-posture) sensor file (15 of 27 files used here for the first time):

- **Candidate moments.** Every 10 s in surface intervals (≤ 10 m for ≥ 60 s), with the listener not already tilted down or descending.
- **Cue.** The first moment per interval with at least 2 distinct other voices in the previous 120 s. Voices are pulse-interval clusters 0.10 ms apart, excluding codas that sound like the wearer ([#71](https://github.com/DenisSergeevitch/whales2human/pull/71)).
- **Outcome.** Depth reaches 30 m within 120 s.
- **Comparison.** Moments of the same tag in the same stratum with at most one voice. Strata: time since surfacing, own recent coda, recent stroking ([#106](https://github.com/DenisSergeevitch/whales2human/pull/106)).
- **Placebo.** The voices were heard 2–4 minutes earlier, not recently.

| | Cues | Dives observed / expected | p |
| --- | ---: | --- | ---: |
| Quorum (≥ 2 voices in the last 2 min) | 21 | 0 / 0.67 | 1.00 |
| Placebo (voices 2–4 min earlier only) | 21 | 0 / 0.35 | 1.00 |

A further 21 quorum moments abstained: their stratum had fewer than 20 comparison moments. 161 of 207 surface intervals had no other voice at all. A second implementation written only from the plan reproduced every number.

## Why this says little

- **The outcome is rare where the cues fall.** Quorum moments come early, often within two minutes of surfacing, because voices heard while coming up still count. Dives come at the end of a surface interval. At the cue moments the matched base rate was 0.032. Even a real effect would have needed at least 3 dives out of 21 (4.5 times the base rate) to reach p < 0.05. This power calculation was added after the result.
- **Two tags lose most of their surface moments to the pitch rule.** sw114b and sw106a fail the pitch > −20° rule at most surface grid points. The cause may be tag orientation.
- **Not a bound.** At least 3 dives among the 21 cues (observed-to-expected about 4.5) would have been needed to pass. That is a pass threshold, not a confidence bound on the effect. Cues share dates and whales, so no simple bound is offered. Read the zero as a failed prediction with low sensitivity, not as evidence of no effect.

## Next test

Anchor on the *dive*, not the call, following Quick & Janik (2012, *Proc R Soc B*, [doi:10.1098/rspb.2011.2537](https://doi.org/10.1098/rspb.2011.2537)). For each surface interval that ends in a dive, compare the number of distinct voices heard in the last 2 minutes before fluke-up with the same-length window at matched times earlier in the interval, and in intervals of the same length that end without a dive. That puts every dive in the sample instead of waiting for rare dives after a cue. Freeze it before looking.

[Plan](../../experiments/voice-quorum-plan.md) · [Replay](../../experiments/README.md#voice-quorum) · [T01](../current/dive-intention.md) · [Log](../../LOG.md)
