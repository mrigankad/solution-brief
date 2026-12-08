# Brief template

Copy this skeleton. Fill the brackets. Keep the headings exactly as written, because the checker matches them.

```markdown
# [Solution name]: [one-line purpose in plain words]

## Page 1: Problem
### Problem
[Pain in the user's words. One measurable fact with a source tag. Two or three sentences of context at most.]

[Cost of the problem, in one line, with a tag if it is a number.]

## Page 2: Who it is for
### Who it is for
[Primary role, the setting they work in, what they are measured on.]

[Secondary role in one line, if one exists.]

What they need from the solution: [two to three short items].

## Page 3: How it works
### How it works
1. [Verb and object for step one.]
2. [Step two.]
3. [Step three.]
4. [Step four.]
5. [Step five, optional.]

[One sentence on what the user does not have to do any more.]

## Page 4: Architecture
### Architecture
[Diagram placed here, with a one-line caption.]

| Component | Job | Runs where | Contract in | Contract out |
|---|---|---|---|---|
| [name] | [one job] | [customer cloud, edge, etc.] | [data in] | [data out] |

[Boundary note: where data crosses from the plant network to the cloud, and who owns that link.]

## Page 5: Outcomes
### Outcomes
- [Outcome, figure, unit, tag]. Example: Planned work done on time rose from 71 to 88 percent in the pilot [S2].
- [Outcome, figure, unit, tag]. Example: Alert count per shift fell from 40 to about 12 (target) for the second plant.
- [Outcome, figure, unit, tag].

[One line on how the figures were measured, with the source id.]

## Page 6: Deployment
### Deployment
Model: [cloud, customer cloud, on-premises or edge]
Time to go live: [range] based on [basis, tagged if an assumption]
Customer provides: [list]
Team provides: [list]

## Page 7: Security
### Security
- Data location: [where it is stored and processed]
- Access: [who can see what, how access is granted and removed]
- Logging: [what is logged, how long it is kept]
- Not stored: [what the system does not keep]
- Standards: [only what is in place, with a source tag, or "none claimed yet"]

## Page 8: Next steps
### Next steps
1. [Action], owner: [role], window: [dates or weeks, tagged if a target].
2. [Action], owner: [role], window: [...].
3. Decision needed: [the one decision the reader is asked to make].

### Sources
- [S1] [Description], [date].
- [S2] [Description], [date].
```

## Word ranges per page
| Page | Target words | Warn below | Warn above | Fail above |
|---|---|---|---|---|
| Problem | 250 to 380 | 150 | 420 | 550 |
| Who it is for | 200 to 320 | 150 | 420 | 550 |
| How it works | 250 to 360 | 150 | 420 | 550 |
| Architecture | 250 to 380 | 150 | 420 | 550 |
| Outcomes | 250 to 380 | 150 | 420 | 550 |
| Deployment | 250 to 360 | 150 | 420 | 550 |
| Security | 250 to 380 | 150 | 420 | 550 |
| Next steps and sources | 200 to 340 | 150 | 420 | 550 |

The checker applies the same range to every page. The table shows the spread a good page sits in.

## Page sequence notes
- Eight pages is the default. Six pages fit a short product with one architecture and one outcome set. Nine pages fit a product with two deployment models.
- If two sections share a page, put the short one first and keep its heading as `### Section` so the checker still finds it.
- The title line is the H1 and is not counted as a page.
