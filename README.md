<p align="center">
  <img src="assets/logo/bt-official-logo.svg" alt="BT official logo" width="220">
</p>

<h1 align="center">BT Design</h1>

<p align="center"><strong>One brand. Distinct creations. One unified visual language.</strong></p>

The official design identity for BT and every BT product: the parent logo,
product icons, colours, typography, motion and implementation rules.

BT is the parent identity. Each product keeps its own purpose, personality
and product symbol while inheriting the same design DNA — **Flow / Organic
Geometry**: bold organic shapes, one sweeping negative-space cut, asymmetry,
warmth and clarity.

## Products

| Product | Icon | Identity |
| --- | --- | --- |
| BT Door Dive | <img src="assets/icons/bt-dive-fluid-85-15-1024.png" alt="BT Door Dive icon" width="88"> | Same shape and form, official BT Blue `#006491`, white cut, play triangle |
| BT Door Glide | <img src="assets/icons/bt-door-glide.svg" alt="BT Door Glide icon" width="88"> | Green liquid with blue currents, ivory wide organic shape, centred Android head |
| BT MAGO | <img src="assets/icons/bt-mago-v2-crimson-1024.png" alt="BT MAGO icon" width="88"> | Crimson liquid, ivory BT shape, burgundy Tanit-M cut |
| BT Chairs | <img src="assets/icons/bt-chairs-v2-blue-1024.png" alt="BT Chairs icon" width="88"> | Blue liquid, ivory wide organic shape, dark-blue table with chair arc |
| Btmus | <img src="assets/icons/btmus-deep-sea.svg" alt="Btmus icon" width="88"> | Deep-sea liquid square, ivory wide organic shape, music note, red vein |
| BT DownloaderBot | <img src="assets/icons/bt-downloaderbot.png" alt="BT DownloaderBot icon" width="88"> | Blue wide organic shape, white cut, download arrow |

App-icon squares use **Ivory Liquid**: a calm Warm Ivory centre with
BT-palette liquid ceramic currents pouring in from the edges, chosen by
Ahmed on 16 December 2026. The mark stays large and instantly readable. The shape is now 85% dominant colour + 15% palette fluid.

See the [fluid product-icons amendment](brand-book/BT_BRAND_IDENTITY_AMENDMENT_FLUID_ICONS_2026-12-17.md): BT MAGO (formerly MAGO GPT), Btmus and BT Dive 85/15; BT Chairs crimson-style v2 blue table-arc (current logo); parent logo solid.

## Official logo

The black split-B / bold-T mark in
[`assets/logo/bt-official-logo.svg`](assets/logo/bt-official-logo.svg) is
Ahmed's official logo for everything. Products use their own icons inspired
by it — never identical copies, never typed BT letters, never a blob/badge
version, and never gradients.

## Palette

| Colour | HEX | Share |
| --- | --- | ---: |
| Warm Ivory | `#FAF9F5` | 55% |
| Deep Black | `#141413` | 18% |
| BT Blue | `#006491` | 12% |
| BT Terracotta | `#C04D36` | 7% |
| Warm Neutral | `#E5E1D6` | 5% |
| Gray Brown | `#9E9688` | 2% |
| Nintendo Red | *to confirm — do not guess* | 1% |

No extra brand colours and no gradients. Accessibility overrides the
percentages. Machine-readable values live in
[`tokens/bt-tokens.json`](tokens/bt-tokens.json) and
[`tokens/bt-tokens.css`](tokens/bt-tokens.css).

## Typography

**btfontbeja** is the BT font, adopted by Ahmed on 17 December 2026,
superseding btsansfont. Regular 400, Medium 500 and Bold 700 live in
[`typography/btfontbeja/`](typography/btfontbeja/) as TTF and WOFF,
with `btfontbeja.css` for web use. 486 glyphs, 403 mapped characters
per weight, Latin/French/UI complete; no italics and no Arabic, so a
fallback is allowed only for missing glyphs, never as a silent
replacement.

Honest origin: btfontbeja is a modified derivative of DM Sans under
the SIL Open Font License 1.1, not an original or proprietary BT
typeface; the OFL ships with the font. Details in
[`typography/README.md`](typography/README.md) and the
[btfontbeja amendment](brand-book/BT_BRAND_IDENTITY_AMENDMENT_BTFONTBEJA_2026-12-17.md).

## Source of truth

1. [`brand-book/`](brand-book/) — Brand Book v1.0 (Markdown + PDF). The
   written specification governs whenever a moodboard or mockup conflicts
   with it.
2. [`docs/decisions.md`](docs/decisions.md) — dated decisions that refine
   the book, including the official logo and the correct product icons.
3. [`assets/`](assets/) — approved logo and icon files.
4. [`tokens/`](tokens/) — colour tokens for code.

## Status

- Brand Book v1.0: written and supplied 16 December 2026.
- Official parent logo: decided 16 December 2026; clean SVG redrawn and in
  use on the portfolio beside Ahmed's name, in the pinned bar and footer.
- Product icons: correct board confirmed 16 December 2026; BT Dive
  recoloured to official BT Blue. Clean vector redraws still needed for the
  raster product icons.
- btfontbeja: adopted as the BT font 17 December 2026, superseding
  btsansfont; in use on the BT Rebrand Space, the portfolio and the
  Btmus site, and the default for every future project.
- Still open: Nintendo Red HEX, dark-mode specification, final product-icon
  vectors, Arabic companion typeface, cat character sheet, motion tokens.

## Rules for contributors and AI agents

- Preserve existing functionality, APIs, data and Git history when applying
  this identity. Rebranding is visual; it never deletes working features.
- Do not invent missing brand specifications.
- Do not claim a product is rebranded when only its colours or logo changed.
- Report blockers and ask before publishing, releasing or deploying.
