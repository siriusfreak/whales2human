# Calls were not more common just before a dive

**Retired as a test of A for these tags.** We anchored on every dive instead of every call (Quick & Janik 2012, *Proc R Soc B*, [doi:10.1098/rspb.2011.2537](https://doi.org/10.1098/rspb.2011.2537)). For each surface stay that ended in a dive to 30 m, we counted the distinct other voices heard in the last 2 minutes. That was compared with the same stretch of surface time in other stays on the same tag that continued at least 2 more minutes. **The pre-dive windows held no more voices than the matched windows** (78 dives, S = +3.2, upper p = 0.27, lower p = 0.78). The positive sum comes from one dive.

## Result

The [plan](../../experiments/dive-anchored-plan.md) was frozen before any voice count around a dive. Tags, voices and the usable record are as in [#128](https://github.com/DenisSergeevitch/whales2human/pull/128).

| | Pre-dive windows | Matched windows (expected) | p (upper / lower) |
| --- | ---: | ---: | --- |
| Distinct other voices | 12 | 8.77 | 0.27 / 0.78 |
| Any other voice (0/1) | 2 of 78 | 2.75 | 0.83 / 0.44 |
| Wearer's own codas (descriptive) | in 1 of 78 | about 0.38 per window | lower p about 0.08 |

- **Dives.** 141 surface stays of at least 3 minutes ended in a dive. 63 abstained for lack of 2 longer matched stays.
- **By date.** Of 10 dates with at least 3 dives, the sum is positive on 1 and negative on 4.
- **Driver.** The positive total comes from one dive on sw061b (2 March 2015), with 47 codas in its last 2 minutes. Without that tag, S = −2.4.
- **Verdict:** **B** (no excess beyond time at the surface).
- **Dive accounting.** This implementation scores 78 dives. The second implementation, written only from the plans, scored 72, because it dropped the three tags without a voice signature (sw078b, sw114a, sw115b, 6 dives, all with zero voices in both windows). Both give S = +3.23 and the same verdict.

## What this does and does not show

- **Shown.** Distinct voices in the coda annotation are no more common in the 2 minutes before a dive than at the same surface time in stays that continued.
- **Not shown.** That whales are silent before diving. The coda table is an annotation, and a missing annotation is not silence. Calls in the last 2 minutes were annotated before only 2 of 78 dives, so the test sees almost nothing in either window.
- **A hint, not a result.** The wearer's own codas were rarer before its dives than at matched times. This is descriptive (p ≈ 0.08) and needs its own frozen test.
- **Bearing on #128.** Together with [#128](https://github.com/DenisSergeevitch/whales2human/pull/128), neither a call-anchored nor a dive-anchored design finds that several voices precede departure in these annotations.

**Next test.** Measure coding coverage first: when were the tag audio files annotated? Then repeat the dive-anchored count only in segments with documented annotation, or with an automatic coda detector (Gubnitsky et al. 2025) run on raw tag audio.

[Plan](../../experiments/dive-anchored-plan.md) · [Replay](../../experiments/README.md#dive-anchored-voices) · [Quorum test](voice-quorum.md) · [T01](../current/dive-intention.md) · [Log](../../LOG.md)
