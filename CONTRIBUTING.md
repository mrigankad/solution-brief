# Contributing

## Changing a check
1. Edit the check function in `scripts/check_brief.py`. Each check returns one result with one status: OK, WARN or FAIL.
2. Update the matching rule in `SKILL.md` and the template or sourcing note in `references/`.
3. Run the checker on both samples. The sample must still score 100 and the bad one must still fail.

## Changing the page layout
The required sections are in the `REQUIRED` list at the top of the script. The page range is `PAGE_MIN` and `PAGE_MAX`. Change them together with `references/brief-template.md` and the word ranges table in it.

## Testing
```sh
python -I scripts/check_brief.py scripts/examples/brief.sample.md
python -I scripts/check_brief.py scripts/examples/brief.bad.md
```

## Style
Plain words. No em or en dashes in skill text, examples or the checker's messages. Examples are invented and name no company or person.
