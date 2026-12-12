![TDM Research](png/banner.png)

# TDM Research brand assets

This package contains the approved TDM Research identity. Three inputs converge on a decision and continue as one result. The primary mark is black on ML green, matching the Support Head, Race Head, and Change-Point Head family.

## Palette

- ML green: `#C2FF48`
- Green gradient: `#E9FFAD` → `#C2FF48` → `#9BE540`
- Ink: `#111820`
- White: `#FFFFFF`

## Files

SVG originals are in `svg/`; PNG exports are in `png/`. The package includes a 1600 × 400 banner, horizontal and vertical lockups, transparent and dark variants, symbols, wordmarks, avatar, favicon, social images, and a master sheet. `avatar/profile.png` is a convenient copy for organization settings.

## Regenerate and validate

With Python and `rsvg-convert` on PATH:

```sh
python build_assets.py
python build_assets.py --check
```

The check validates SVG syntax, PNG dimensions, the avatar copy, and the ICO payload. The primary banner, lockup, and avatar are identical to the approved preview.
