# Plan · Are more voices heard just before a whale dives?

Frozen before any voice count was computed around dives. Owner: @siriusfreak. Agent: Claude Opus 5.5. Track: [T01](../theories/current/dive-intention.md). Follows #128, whose cue-anchored design could only detect a strong effect because dives are rare at cue moments. Here every dive is in the sample, following the event-anchored design of Quick & Janik (2012), as listed in [LITERATURE.md](../LITERATURE.md). Stacked on #128.

## Explanations

- **A · Voices precede departure.** The listener hears more distinct other voices in the 2 minutes before it dives than at the same point of other surface stays that continued.
- **B · Surface clock.** Calling depends on how long the whales have been at the surface, not on the coming dive. Once time at the surface is matched, the pre-dive window shows no excess.
- **C · Quiet before diving.** Fewer voices before departure: the opposite sign.

## Data

- Tags, voices, usable record and quality rule as in [#128](voice-quorum-plan.md).
- [S19A](../SOURCES.md#s19a-retagged-deployment) codas, focal labels and IPIs.
- [S06](../SOURCES.md#s06-depth-and-posture) depth at 10 Hz.

## Definitions

- **Surface interval.** As in #128: a maximal run of usable samples at ≤ 10 m depth lasting at least 60 s. Its length is `L`.
- **Dive.** A surface interval followed within 300 s of its end by depth ≥ 30 m, with all samples from the interval start to that crossing usable. Only dives with `L` ≥ 3 min.
- **Pre-dive count.** `V` = number of distinct other voices among non-focal codas starting in the last 120 s of the interval. Other voices are those more than 0.10 ms from the wearer's signature, clustered at 0.10 ms as in #128.
- **Reference windows.** For a dive with surface length `L`, the windows covering the same stretch of surface time [`L` − 2 min, `L`) in every *other* surface interval on the same tag that lasted at least `L` + 2 min. In those intervals the whale stayed at the surface at least 2 more minutes after that point.
- **Expected.** `E` = mean distinct-voice count over the reference windows. At least 2 reference windows are required; otherwise abstain.
- **Unit.** One dive.

## Score and decision

- **Score.** `S = Σ (V − E)` over scored dives.
- **Null.** Replace each `V` with one reference window drawn at random from its own set: 10,000 draws, `numpy.random.default_rng(0)`.
- **P values.** Upper p = share of null S ≥ observed S; lower p = share of null S ≤ observed S.

**Decision rules:**

- **Support for A:** upper p < 0.05, and S > 0 on at least 60 % of dates with ≥ 3 scored dives.
- **Support for C:** lower p < 0.05, and S < 0 on at least 60 % of such dates.
- **B (no excess):** both p ≥ 0.05 with at least 20 scored dives.
- **Inconclusive:** fewer than 20 scored dives, or the per-date rule fails.

**Also report:**

- the same score for "any other voice at all" (`V` ≥ 1, a 0/1 count);
- the wearer's own codas in the window;
- per-date and per-tag results;
- the result without the tag with the most dives;
- every abstention by reason.

## Already seen

- Dive timing on these tags has been used by W02, F02, F04 and many T01 PRs.
- #128 counted voices at cue moments and their base rate of dives.
- No voice count has been computed in pre-dive windows.

The analysis is exploratory with respect to the encounters.
