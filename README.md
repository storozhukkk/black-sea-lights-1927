# Black Sea Lights 1927

Which reports of lights over the Black Sea during the night of September 11–12, 1927, in Crimea could describe the same episode?

A digitized 1928 account lists three times for Sevastopol, four for Cape Lukull and two for Yevpatoria. Two places share the clock readings **03:31** and **03:41**. One passage of a 2025 study gives **03:32** for the first match. That minute matters when comparing short flashes. We want to find where the readings first appeared and how they changed in transmission.

**Current evidence** consists of nine provisional time readings from one published passage. We have yet to verify the page image, original records, clock settings or independence of the observations. No conclusion about the cause or number of physical events follows from this comparison.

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

Read the [contributor guide](CONTRIBUTING.md) or give your research assistant this prompt.

> Read AGENTS.md, the protocol, SOURCES.md and LOG.md. Check ongoing work and take one unclaimed starter task. Record the comparison and its failure condition before testing. Reproduce the example, challenge the result and report the limits. Prepare a reviewable change with tests and source references.

[Research log](LOG.md) · [Study form](docs/study-template.md) · [Agent instructions](AGENTS.md)
