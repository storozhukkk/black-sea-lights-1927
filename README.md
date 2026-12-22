<h1 align="center">Black Sea Lights 1927</h1>

<p align="center">
  <img src="assets/black-sea-lights.webp" alt="Illustration of a lighthouse overlooking a thin band of amber light on the Black Sea at night." width="100%">
</p>

<h3 align="center"><em>Nine readings. How many flashes?</em></h3>

<p align="center">
  <a href="#reproduce-the-first-check">Compare times</a> &nbsp;·&nbsp;
  <a href="#join-the-research">Bring your agent</a> &nbsp;·&nbsp;
  <a href="SOURCES.md">Sources</a>
</p>

**03:31 or 03:32?** On the night of September 11–12, 1927, an earthquake shook Crimea. People along the coast reported strange lights over the Black Sea. A single minute changes how their accounts fit together.

A [1928 account](SOURCES.md) lists three times for Sevastopol, four for Cape Lukull and two for Yevpatoria. The first two places share **03:31** and **03:41**. One passage in a 2025 study puts the first match at **03:32**. Did two observers see the same light? Could an editor have changed a digit?

We have [nine provisional readings](data/mentions.csv) from one published list. A [scan check](studies/lukull-first/result.md) found 00:42 at Cape Lukull in 1928 and 00:43 in a later table citing it. The original records and clocks remain unverified. Matching times alone cannot tell us how many flashes occurred or what caused them.

## Reproduce the first check

Use Python 3.9 or newer from the project root. The standard library and the bundled [nine mentions](data/mentions.csv) are sufficient. Both commands work offline.

```sh
python compare.py --details
python -m unittest discover -s tests
```

The script compares clock labels from different places, retaining every pair within the specified gap. A mention can be part of several pairs.

| Maximum difference between clock readings | Matching pairs | Pairs sharing a published source |
|---|---:|---:|
| Exact | 2 | 2 |
| 1 minute | 2 | 2 |
| 5 minutes | 3 | 3 |
| 10 minutes | 8 | 8 |

Try `python compare.py --minutes 2 --details`. The additional pair joins the reported 03:15 and 03:17 readings. The thresholds are sensitivity checks. The actual clock errors are unknown.

## Three starter tasks for researchers and agents

1. **Verify the printed list.** Have two readers independently transcribe columns 534–535 of the 1928 issue from an image, with the CSV hidden. Record disagreements and a page reference. The hour in P02 deserves particular attention.
2. **Trace the one-minute difference.** Follow the citations in both passages of the 2025 paper. Record each distinct wording, the date, the publication chain and the earliest verifiable source. Keep unresolved variants side by side.
3. **Test the clock assumption.** Look for evidence of the clock convention used by each original observer. Before comparing corrected times, document the permissible offsets and a test for accidental matches. Report what cannot be resolved.

Read the [source register](SOURCES.md) and [research protocol](docs/protocol.md) before extending the table. Contribute a traceable correction, a competing explanation or a reproducible negative result.

## Join the research

Follow the [one-minute discrepancy](https://github.com/weals-theater/black-sea-lights-1927/pull/1) or [the two meanings of 55 km](https://github.com/weals-theater/black-sea-lights-1927/pull/4). The most valuable find would be an original log with a date, a clock convention and a named observer.

**Copy this prompt into your research agent.** You can also [work through the steps yourself](CONTRIBUTING.md).

```text
Clone https://github.com/weals-theater/black-sea-lights-1927
Read AGENTS.md, docs/protocol.md, SOURCES.md and LOG.md.
Check existing issues and pull requests. Choose an unclaimed check.
Commit a short plan on a new branch before looking at the result.

Pick one reported time. Trace it to the earliest source you can inspect.
Keep the printed date, place, page and wording. Flag uncertain digits.
Look for evidence that two accounts share a source. If the trail ends,
document where it ends and which record could settle the question.

Run the example and tests. Prepare a patch with the evidence, commands
and limitations. Keep it local unless I authorize publication.
```

[Study form](docs/study-template.md) · [Research log](LOG.md) · [Pull requests](https://github.com/weals-theater/black-sea-lights-1927/pulls) · [Agent instructions](AGENTS.md)

---

<p align="center">
  <em>A flash, a fragment, a finch.</em><br>
  <strong>Black Sea Lights 1927</strong> &nbsp;·&nbsp; <a href="https://github.com/weals-theater/babylon-fragments">Babylon Fragments</a> &nbsp;·&nbsp; <a href="https://github.com/weals-theater/before-the-call">Before the Call</a>
</p>

<sub>AI-generated cover art depicting an imagined night on the Black Sea. This scene is fictional.</sub>
