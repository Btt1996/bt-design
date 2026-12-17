# Typography — btfontbeja

**btfontbeja** is the BT font, adopted by Ahmed Taboubi on
17 December 2026. It supersedes btsansfont (and the earlier
experimental BT Flow Sans) as the current BT typeface; those remain
history only and must not be presented as the current font.

![btfontbeja preview](btfontbeja/preview.png)

## Files

In [`btfontbeja/`](btfontbeja/):

- `btfontbeja-Regular.ttf` / `.woff` — 400, body and UI text
- `btfontbeja-Medium.ttf` / `.woff` — 500, emphasis, labels, buttons
- `btfontbeja-Bold.ttf` / `.woff` — 700, headlines and strong emphasis
- `btfontbeja.css` — `@font-face` declarations for web use
- `OFL.txt` — the licence; it must ship wherever the font is
  redistributed
- `README.txt`, `preview.png`, `build.py`

Web: link `btfontbeja/btfontbeja.css`, then use
`font-family: "btfontbeja", system-ui, sans-serif;`.

## Character and coverage

- Version 1.0; 486 glyphs, 403 mapped characters per weight.
- Latin/French/UI complete for BT use.
- Flared stem ends; alternate Q and figures are the default forms.
- No italics and no Arabic. Use Medium/Bold or colour for emphasis,
  never synthetic italics. A system fallback is allowed only for
  scripts/glyphs btfontbeja does not contain (for example Arabic),
  never as a silent replacement of the whole text.

## Honest origin and licence

btfontbeja is a **modified derivative of DM Sans**, not an original
or proprietary BT typeface. It is licensed under the
**SIL Open Font License 1.1** (see `btfontbeja/OFL.txt`).
Copyright: The DM Sans Project Authors; modifications
© 2026 Ahmed Taboubi / BT. Never claim btfontbeja was drawn from
zero, never remove the OFL or copyright notices, and never sell the
font files by themselves (OFL terms).

Full rule: [btfontbeja brand identity amendment](../brand-book/BT_BRAND_IDENTITY_AMENDMENT_BTFONTBEJA_2026-12-17.md).
Logo rule unchanged: never type "BT" in btfontbeja (or any font) as
the logo.
