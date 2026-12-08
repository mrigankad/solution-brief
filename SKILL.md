---
name: solution-brief
description: |
  Turns a solution or product into a 6 to 9 page A4 solution brief: problem, who it is for, how it works, architecture, outcomes with numbers, deployment, security and next steps.
  Lays each page out as an A4 artboard in Paper and runs a checker that lints the brief markdown for page sections, word count per page, numbers in outcomes and unsourced claims.
  Use when someone says "solution brief", "solution document", "write up the solution for", "customer brief for", "A4 brief on", or gives a product and asks for a shareable write-up of what it does and what it changes.
metadata:
  version: "1.0.0"
---

# Solution brief

## Why it exists
A solution brief is read by a buyer, a technical reviewer and a sponsor who each stop reading at a different point. Most briefs fail because the outcomes are vague, the architecture is a logo wall, or the security page promises things nobody can show. A brief with a fixed page order, numbers that carry a source, and a checker for both is faster to review and harder to dispute.

Two things make the brief useful:
- **Each page has one job.** The reader finds the same section in the same place every time.
- **Every number and strong claim is traceable.** A figure either has a source tag, or it is marked as a target or an assumption.

## Working rules
- The brief is for a reader outside the team. Write it as a document they can forward, not as an internal memo.
- Write in plain words. No em or en dashes anywhere. No hype words such as seamless, robust, leverage, unlock or game-changer.
- Ask at most three questions before drafting: the audience, the outcome measures that exist, and the deployment model. Otherwise draft with stated assumptions.
- Do not invent a customer, a result, a certification or a price. Leave a gap as `(target)` or `(assumption)` and list it in the next steps.
- Name third-party products only where they are part of the solution, and source their claims like any other.
- Keep one brief to one product. A suite gets one brief per product, with a short shared overview if one is needed.
- Put the tag on the same line as the figure. A reader who sees a number with no tag will assume it was measured.

## How to work
1. **Gather the facts.** Solution name, one-sentence purpose, the user role, the measured pain, the outcome figures with sources, the deployment model, the data handling facts and the next steps. Write them in a scratch list before drafting.
2. **Write the source list.** Give each source an id, `S1`, `S2`, and so on, with a short description and date. Read `references/outcomes-and-sourcing.md` for what counts as a source.
3. **Lay out the pages.** Use `references/brief-template.md`. Default is eight pages in this order: Problem, Who it is for, How it works, Architecture, Outcomes, Deployment, Security, Next steps. A page may hold a second short section.
4. **Draft each page.** Stay inside the word range for the page. Use one table or one diagram per page at most. Keep rows dense.
5. **Write outcomes last.** Use the source list. Every figure gets a tag. Read `references/paper-layout.md` for how the figures look on the page.
6. **Check and fix.** Save the brief as `solution-brief.md` and run `python -I scripts/check_brief.py solution-brief.md`. Fix every FAIL. For each WARN, rewrite the sentence or keep it with a reason in the next steps. Run again until there are no FAILs and the score is at least 90.
7. **Build the Paper pages.** Call `mcp__paper__get_guide` with topic `paper-mcp-instructions` first. Then `get_font_family_info` before the first type style. Create one A4 artboard per page with `create_artboard`, write each with `write_html`, and check it with `get_screenshot`. Fix any clipped text or uneven rows, then `export`, then call `finish_working_on_nodes`.
8. **Hand over.** Return the markdown path, the Paper page names, the checker score, and the open gaps.

## Output spec
- `solution-brief.md`: a title (H1), then `## Page N: <title>` headings for pages 1 to 8 (6 to 9 allowed), with `### <Section>` subheadings in the order Problem, Who it is for, How it works, Architecture, Outcomes, Deployment, Security, Next steps. Then `### Sources` at the end of the last page.
- Each page between 150 and 420 words. Body text in the Paper pages is 11 to 12 pt equivalent.
- Every figure in Outcomes has a source tag or a target or assumption tag.
- Paper: one A4 artboard per page, named `Page N, <title>`.
- Sources numbered S1 upward with no gaps, and each one defined once in the Sources list.
- A page under 150 words is a sign of a thin section. Add a real fact or merge the page. Do not pad it.

## 1. Eight pages in a fixed order
Use eight pages by default. Six to nine are accepted. The order is Problem, Who it is for, How it works, Architecture, Outcomes, Deployment, Security, Next steps. A reader who knows the order can find any section without a table of contents.

Before: a brief that opens with the architecture and ends with the problem.
After: Problem on page 1, Next steps on the last page.

The order is part of the brief, not a style choice. A reader who knows where the outcomes sit can skip to them, and the checker fails a brief whose sections come out of order.

## 2. One job per page
Each page answers one question. If a page holds two sections, both must be short and the page title names both. A page that tries to answer three questions gets split.

When a section will not fit on one page, the page count goes up, not the font size. Nine pages is the ceiling for this format.

## 3. The problem in the customer's words
State one measurable pain in the words the buyer uses on the floor, in the ticket queue or in the budget review. Give the number and its source. Do not open with the market size.

Good: "Planned maintenance moved to the next shift in about one week in four (S1)."
Bad: "The industrial sector faces unprecedented challenges in asset reliability."

## 4. One user role
Name one role who lives with the problem. "Maintenance planners at plants with three shifts" is a role. "Everyone in operations" is not. A second role can appear as a secondary user with a single line.

A role with no pain in the problem page does not belong in the brief. Move them to the next steps if they are a later user.

## 5. How it works in five steps or fewer
Describe the flow the user sees, in order, with at most five numbered steps. Each step is a verb and an object. Do not describe internal components on this page.

## 6. Architecture with named boundaries
The architecture page shows components, what each one does, and the contract at each boundary: the data it takes in, the data it gives out, and where it runs. Vendor logos are allowed only where the vendor is part of the solution and the logo has been approved.

Before: a diagram with eleven boxes and no labels on the arrows.
After: six boxes, arrows labelled with the data they carry, and the customer boundary drawn as one line.

## 7. Outcomes with a figure, a source and a unit
Every outcome line has a figure, a unit and a tag. The page needs at least three numeric lines. A figure from a pilot is tagged with a source id such as `[S2]`. A figure from a pilot that is not yet written up in a source list is not ready to publish. A goal is tagged `(target)`. An estimate is tagged `(assumption)` and says what it rests on.

Before: "Faster planning and fewer surprises for the team."
After: "Planned work done on time rose from 71 to 88 percent in the pilot [S2]."

## 8. No unsourced claims
A sentence with a number, a superlative such as fastest, only, first, best or leading, or an absolute such as all, every, zero, 100 percent, needs a tag. The checker flags any that do not have one. Rewrite the claim or add the tag.

A claim that cannot be sourced is still useful as a question. Move it to the next steps as something to test in the pilot.

## 9. Deployment states where it runs
Name the deployment model (cloud, customer cloud, on-premises, edge device), the customer provides, the team provides, and the time to go live with its basis. Do not give a price on this page.

Before: "Deployment is flexible and fast."
After: "Customer cloud, one gateway per plant, about 10 weeks from signed scope (assumption, based on the pilot set-up)."

## 10. Security states only what is in place
List data location, access control, logging and what is not stored. Use present tense for what exists and "planned" for what does not. Do not claim a certification, audit or standard unless a source tag points to the evidence. A line that says "we follow" a standard without evidence is a claim and needs a tag.

Where the evidence exists but is not shareable, say so in the line: "Evidence held by the customer security team on request." That is an honest claim the reader can act on.

## 11. Next steps with owners and a window
Give two to four next steps. Each has an action, an owner role and a time window. A window without a basis is a target, so tag it. The last step is the decision the reader is asked to make.

Before: "Next steps: discuss further."
After: "1. Confirm the pilot scope with the plant manager, owner: product lead, window: 2 weeks (target)."

## 12. Page length in range
A4 page at body size holds roughly 300 to 420 words with a table. The checker warns outside 150 to 420 words and fails above 550. A page that is short is a sign to add a real fact or cut the page count, not to stretch rows.

The checker counts words in the markdown. The Paper page may look fuller or emptier because of the type size, so check the page against the word range before layout.

## 13. Dense layout, no filler images
Use rows of 32 to 40 px in tables. Do not stretch rows to fill space. Do not add a stock image to fill a page. A diagram on the architecture page is the only image the brief needs.

A screenshot is allowed on the architecture page only if it shows the data flow. A screenshot used to decorate a page is filler.

## 14. Plain words and no hype
Cut words that sound like a brochure: seamless, robust, leverage, unlock, elevate, game-changer, cutting-edge, best-in-class, world-class. Use the word the reader uses instead.

Read the page aloud once. The sentences that sound like a brochure are the ones to cut, and the rest of the page usually reads better for it.

## 15. No dashes
Do not use em or en dashes. Use a full stop, a comma, a colon or a new sentence. A hyphen inside a compound word is fine.

The checker fails a dash anywhere in the brief, including headings, tables and the sources list, so check the tables too.

## 16. Sources list at the end
Every tag used in the brief appears in a `### Sources` list on the last page, with the id, a description and a date. "Pilot log" is not enough as a description. "Pilot maintenance log, first plant, weeks 1 to 8, export dated 14 March" is. A source defined and never used is a WARN. A tag used without a definition is a FAIL.

## 17. Check and fix before layout
Run the checker on the markdown before building the Paper pages. Layout hides problems that the words still have. A brief that scores 90 or more on the checker is ready for layout.

Keep the checker output in the handover. The open WARNs list is the first thing the reviewer reads, so write a reason next to each one that stays.

## When not to act
- The solution has no measured outcome yet. Write the outcomes page as targets and assumptions, and say so on the page. Do not produce invented results.
- The brief is for a regulator, tender or contract. Those have their own forms; use the tender-response skill if one exists.
- The request names a customer who has not agreed to being named. Keep the customer out of the brief.
- The security section would claim a certification the team does not hold. Remove the claim and write what is actually in place.

## What to return
- Path of the markdown file and the Paper page names.
- Checker output: score, FAIL and WARN lines, and how each was handled.
- Open gaps in one line each, with the owner role who can close them.
- The word count per page, so the owner can see which page is short or long.

## References
- `references/brief-template.md`: the page-by-page template with the section prompts and word ranges.
- `references/outcomes-and-sourcing.md`: what counts as a source, how to tag a figure, target and assumption rules.
- `references/paper-layout.md`: the A4 artboard size, the page grid, type sizes and the screenshot review.
