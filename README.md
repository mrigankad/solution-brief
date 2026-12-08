<p align="center"><img src="assets/logo.png" width="88" alt="solution-brief logo"></p>
<h1 align="center">solution-brief</h1>
<p align="center">Turns a solution into a 6 to 9 page A4 brief: problem, how it works, architecture, outcomes with numbers.</p>
<p align="center"><a href="https://github.com/mrigankad/solution-brief/releases"><img src="https://img.shields.io/github/v/release/mrigankad/solution-brief?color=111111&label=release" alt="release"></a> <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-111111" alt="MIT"></a> <img src="https://img.shields.io/badge/python-3.8%2B-111111?logo=python&logoColor=white" alt="python"> <img src="https://img.shields.io/badge/Claude%20Code-skill-111111?logo=anthropic&logoColor=white" alt="Claude Code skill"></p>
<p align="center"><img src="assets/hero.png" alt="solution-brief"></p>
## What it does
Turns a solution or product into a 6 to 9 page A4 solution brief: problem, who it is for, how it works, architecture, outcomes with numbers, deployment, security and next steps. Lays each page out as an A4 artboard in Paper and runs a checker that lints the brief markdown for page sections, word count per page, numbers in outcomes and unsourced claims. Use when someone says "solution brief", "solution document", "write up the solution for", "customer brief for", "A4 brief on", or gives a product and asks for a shareable write-up of what it does and what it changes.

## How it works
1. **Gather the facts.** Solution name, one-sentence purpose, the user role, the measured pain, the outcome figures with sources, the deployment model, the data handling facts and the next steps. Write them in a scratch list before drafting.
2. **Write the source list.** Give each source an id, `S1`, `S2`, and so on, with a short description and date. Read `references/outcomes-and-sourcing.md` for what counts as a source.
3. **Lay out the pages.** Use `references/brief-template.md`. Default is eight pages in this order: Problem, Who it is for, How it works, Architecture, Outcomes, Deployment, Security, Next steps. A page may hold a second short section.
4. **Draft each page.** Stay inside the word range for the page. Use one table or one diagram per page at most. Keep rows dense.
5. **Write outcomes last.** Use the source list. Every figure gets a tag. Read `references/paper-layout.md` for how the figures look on the page.
6. **Check and fix.** Save the brief as `solution-brief.md` and run `python -I scripts/check_brief.py solution-brief.md`. Fix every FAIL. For each WARN, rewrite the sentence or keep it with a reason in the next steps. Run again until there are no FAILs and the score is at least 90.
7. **Build the Paper pages.** Call `mcp__paper__get_guide` with topic `paper-mcp-instructions` first. Then `get_font_family_info` before the first type style. Create one A4 artboard per page with `create_artboard`, write each with `write_html`, and check it with `get_screenshot`. Fix any clipped text or uneven rows, then `export`, then call `finish_working_on_nodes`.
8. **Hand over.** Return the markdown path, the Paper page names, the checker score, and the open gaps.

## Install
```sh
git clone https://github.com/mrigankad/solution-brief ~/.claude/skills/solution-brief
```
Restart Claude Code, then ask for it by name or run `/solution-brief`.

## Check the output
Every run ends with a checker pass. You can also run it yourself, no dependencies:
```sh
python scripts/check_brief.py scripts/examples/brief.bad.md
```

## The rules (17)
| # | Rule |
|---|---|
| 1 | Eight pages in a fixed order |
| 2 | One job per page |
| 3 | The problem in the customer's words |
| 4 | One user role |
| 5 | How it works in five steps or fewer |
| 6 | Architecture with named boundaries |
| 7 | Outcomes with a figure, a source and a unit |
| 8 | No unsourced claims |
| 9 | Deployment states where it runs |
| 10 | Security states only what is in place |
| 11 | Next steps with owners and a window |
| 12 | Page length in range |
| 13 | Dense layout, no filler images |
| 14 | Plain words and no hype |
| 15 | No dashes |
| 16 | Sources list at the end |
| 17 | Check and fix before layout |

Full rules with examples are in [SKILL.md](SKILL.md).

## Repo layout
| Path | What |
|---|---|
| `SKILL.md` | the skill Claude loads |
| `references/brief-template.md` | brief template |
| `references/outcomes-and-sourcing.md` | outcomes and sourcing |
| `references/paper-layout.md` | paper layout |
| `scripts/check_brief.py` | output checker |

## Part of a set
One of a family of Claude Code skills that ship with a checker and a designed README. See also [humanize](https://github.com/mrigankad/humanize).

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md).

## License
[MIT](LICENSE)
