# Research protocol

## Scope and unit of evidence

Start with the list of clock readings in [P1928](../SOURCES.md). Each row represents one mention in print. A witness, an original log entry, a printed mention and a physical event are separate units. Several links between those units are still unknown. Keep sunset, the early hours after midnight, the later report of smoke and October material in separate evidence sets.

## Record provenance before interpreting time

1. Capture the publication, edition, stable URL, language, page or column and a short locator. Preserve a distinct ID for every variant. Record whether a scan was inspected.
2. Transcribe independently twice. Flag uncertain digits. Retain the original readings with a versioned correction note and evidence for any revision.
3. Trace every citation toward the earliest record available. Assign a common family to reprints of a known account. Mark unresolved parentage. A new URL alone does not establish independence.
4. Separate what was seen from the explanation proposed by a witness or later writer. Keep evidence about the clock convention distinct from guesses about the phenomenon.

## Seed data dictionary

| Field | Meaning |
|---|---|
| `mention_id` | Unique stable identifier for one printed mention |
| `source_id`, `locator` | Publication key in the source register and position within its list |
| `source_family` | Conservative grouping for provenance checks |
| `place` | English rendering of the historical place name |
| `clock_hm` | Normalized HH:MM label from the text layer |
| `clock_basis` | Clock convention if documented, otherwise unknown |
| `uncertainty_min` | Documented error in minutes if available, otherwise unknown |
| `status`, `reading_note` | Review status and transcription caveat |

## Reproduce and challenge the comparison

Use one early-morning window only. Convert each label to minutes since midnight. Compare every unordered pair from distinct places once. Accept a pair if the absolute difference is at most the tolerance. The tolerance applies once to the pair. The script does not wrap times across midnight, correct clock offsets, weight source reliability or resolve events. It flags matching source IDs or shared families. All other comparisons still require provenance review.

For a future analysis, document the shared observation window, date and clock reference before converting labels. If a clock correction is justified, apply the same correction to all readings from that clock. Compare results across supported settings. Keep the original series separately.

Before testing chance agreement, specify the eligible observation windows and a null model preserving the number of reports from each place and any known gaps. A possible sensitivity test shifts each place's series as a block within its documented window, preserving intervals and excluding impossible shifts. Report the assumed sampling mechanism and uncertainty. If the observation windows remain unknown, leave the likelihood of coincidence unresolved.

## Review standard

Submit the source chain, exact changed rows, commands, before and after counts and strongest competing interpretation. Anyone who has seen the seed readings should disclose that exposure when reviewing scans. A second calculation on the same transcription is a reproducibility check. Independent confirmation requires independent records.
