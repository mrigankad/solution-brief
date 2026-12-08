# Outcomes and sourcing

## What counts as a source
A source is something a reader can ask about and check:
- a pilot log, a measurement report or a dashboard export, with the date and the period it covers
- a customer case that the customer approved for use, written with the approval date
- a published study, standard or vendor document, with its title and date
- an internal test result with the test name and the environment

A claim from memory, a sales call, or a slide with no date is not a source. Either find the source or tag the claim as an assumption.

## Tags
| Tag | Meaning | Use for |
|---|---|---|
| `[S1]`, `[S2]` | A source in the Sources list | Measured results, cited facts, public standards |
| `(target)` | A goal the team has set but not reached | Future outcomes, plan targets |
| `(assumption)` | An estimate with its basis written in the same line | Cost savings, time to value, growth rates |

Every figure in Outcomes needs one of these. A figure with a source and a target in the same line is fine if both are shown: "rose from 71 to 88 percent [S2]; the second plant target is 85 percent (target)."

## Writing a figure
1. State the baseline, the result and the period in one line.
2. Give the unit in words: "percent", "minutes", "shifts per week". Avoid a bare symbol.
3. Add the tag at the end of the line.
4. If the change is a percentage, give the baseline value too. "Rose 17 points" is clearer than "rose 24 percent" when the base is small.

Good:
- Planned work done on the shift it was planned for rose from 71 to 88 percent in the pilot [S2].
- Median time to find a stopped machine's cause fell from 22 to 9 minutes over eight weeks [S3].

Weak:
- Huge time savings for maintenance teams.
- Up to 50 percent more efficient.

## Superlatives and absolutes
These words need a tag or a rewrite: fastest, first, only, best, leading, most, all, every, zero, never, always, guaranteed, up to, at least.

Before: "The only solution that cuts alarms at source."
After: "Alarms fell from about 40 to about 12 per shift in the pilot [S2]."

## Third-party products
If a third-party product appears in the solution, its role is described once and its claims about itself are sourced like any others. Do not use a vendor's own marketing line as a source for a result.

## Security evidence
Security claims need an evidence source: a test report, an audit letter, a published control list, or a configuration screenshot with the date. Without one, write the control as planned or leave it out.

## Gaps
When an outcome is not measured, say so on the page: "Not yet measured. The second plant starts in March (target)." A gap written plainly reads better than an invented figure.

## Sources list format
```
### Sources
- [S1] Pilot maintenance log, first plant, weeks 1 to 8, export dated 14 March.
- [S2] Shift report comparison, same plant, weeks 1 to 8, dashboard export.
- [S3] Stop reason timing, line 2, eight weeks, internal analysis.
```
Each entry has an id, what it is, the period or date, and where it lives. Do not put a URL in the brief unless the reader can open it.
