# Paper layout

## Artboards
- One artboard per page of the brief. Name each `Page N, <title>`, for example `Page 5, Outcomes`.
- Size: A4 portrait at 794 by 1123 px (96 dpi). Keep the artboard at this size. Do not stretch it to fit content.
- If the content clips, set the height to `fit-content` with `update_styles` and check the page count again. A page that grows past A4 means the copy is too long; cut words, do not shrink type below the scale below.
- Margins: 56 px on all sides. Content area is 682 by about 1011 px.

## Type scale (px on the artboard)
| Role | Size | Line height | Weight |
|---|---|---|---|
| Page title | 28 | 34 | 600 |
| Section heading (###) | 18 | 24 | 600 |
| Body | 14 | 20 | 400 |
| Table text | 13 | 18 | 400 |
| Caption and source tags | 11 | 16 | 400 |

Letter-spacing: 0 for body, 0.01em for headings. No uppercase tracked labels. Use the font family listed by `get_basic_info` unless the user names one. Call `get_font_family_info` before the first type style in the session.

## Grid and rhythm
- Two columns for pages with a table and a diagram. One column for text pages.
- Vertical rhythm: 12 px between paragraphs, 20 px before a section heading, 24 px before a page title block.
- Table rows 32 to 40 px tall. Never stretch rows to fill a column. If a table is short, remove the table or move the text up.
- Icon and tag columns use fixed-width slots (flex-shrink 0) so the figures line up across rows.

## Outcome figures on the page
- The figure is set in 20 px, weight 600. The unit and the sentence are 14 px.
- The source tag sits at the end of the line in 11 px, grey text.
- A target line uses the same size and the word "target" in the tag, never a different colour alone.

## Architecture diagram
- One diagram per brief, on page 4. Boxes with labels, arrows with the data name, a boundary line for the customer network.
- Keep it monochrome or use one accent colour. A diagram with more than eight boxes splits into two diagrams on two pages, or the detail goes into the table.
- No stock images, no decorative shapes, no filler graphics on any page.

## Review loop
1. `get_screenshot` on each artboard after writing it.
2. Look for: clipped text, uneven row heights, orphan lines, figures without tags, headings at the bottom of a page.
3. Fix with `write_html` on the same artboard or `update_styles` for spacing.
4. Repeat until every page passes.
5. `export` the artboards as PDF or PNG for the handover. Call `finish_working_on_nodes` after the last edit.

## Naming and handover
- The Paper file holds the pages, the markdown brief is the source of truth. If the page and the markdown disagree, the markdown wins and the page is rebuilt.
- Do not show raw node ids to the reader. Refer to pages by name.
