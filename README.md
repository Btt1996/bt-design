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
| Btmus | <img src="assets/icons/btmus-fluid-85-15-1024.png" alt="Btmus icon" width="88"> | Black wide organic shape, white sweeping cut, music note |
| MAGO | <img src="assets/icons/mago-gpt-fluid-85-15-1024.png" alt="MAGO icon" width="88"> | Burgundy wide organic shape, white sweeping cut, temple columns |
| BT Dive | <img src="assets/icons/bt-dive-fluid-85-15-1024.png" alt="BT Dive icon" width="88"> | Same shape and form, official BT Blue `#006491`, white cut, play triangle |
| BT DownloaderBot | <img src="assets/icons/bt-downloaderbot.png" alt="BT DownloaderBot icon" width="88"> | Blue wide organic shape, white cut, download arrow |

App-icon squares use **Ivory Liquid**: a calm Warm Ivory centre with
BT-palette liquid ceramic currents pouring in from the edges, chosen by
Ahmed on 16 December 2026. The mark stays large and instantly readable. The shape is now 85% dominant colour + 15% palette fluid.

See the [fluid product-icons amendment](brand-book/BT_BRAND_IDENTITY_AMENDMENT_FLUID_ICONS_2026-12-17.md): MAGO GPT, Btmus and BT Dive 85/15; BT Chairs 70/30 local only; parent logo solid.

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

**BT Flow Sans** is BT's experimental custom typeface (Light, Regular,
Medium, Bold). It is a prototype, not yet a production font: 79 mapped
characters per weight, no Arabic/Derja, no French accents, no kerning or
OpenType features yet. Use a licensed fallback for missing glyphs and never
silently substitute another primary font. Details in
[`typography/README.md`](typography/README.md).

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
- BT Flow Sans: experimental prototype in use on the portfolio with
  fallback for missing glyphs.
- Still open: Nintendo Red HEX, dark-mode specification, final product-icon
  vectors, Arabic companion typeface, cat character sheet, motion tokens.

## Rules for contributors and AI agents

- Preserve existing functionality, APIs, data and Git history when applying
  this identity. Rebranding is visual; it never deletes working features.
- Do not invent missing brand specifications.
- Do not claim a product is rebranded when only its colours or logo changed.
- Report blockers and ask before publishing, releasing or deploying.
