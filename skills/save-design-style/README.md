# save-design-style

Save the design style of any website you're browsing into your own 素材库 (swipe file): colors, fonts, shapes, shadows, and why the design works.

## What it does

1. Reads the exact colors, type and shapes from the page's computed styles, not from a screenshot.
2. Samples 3 to 4 other types of page on the same site, because a homepage alone can mislead.
3. Identifies each font, with a link to its official source and a free stand-in where the original is paid.
4. Saves one entry to a private, searchable library page.

Then ask for things like "show my purple ones" or "make this in the Layla style".

## What's here

| File | What it is |
|---|---|
| [SKILL.md](SKILL.md) | The skill, including the two page scripts it runs |
| [library/index.html](library/index.html) | The library page, with no saved data |

## Set up

You need Claude with artifacts and Claude in Chrome.

1. Ask Claude to create an artifact from `library/index.html` with the database capability turned on.
2. Put its slug in `SKILL.md` in place of `YOUR_LIBRARY_SLUG`.
3. Add the skill to Claude, open a site you like, and say "save this style" or "收进素材库".

## Limits

- It saves font names and links, never font files, since those are licensed.
- Colors that appear only inside photos or illustrations are not picked up.
