# BT Flow Sans

BT's experimental custom typeface prototype, supplied 16 December 2026.
Weights: Light 300, Regular 400, Medium 500, Bold 700.

## Honest status

- 79 mapped characters per weight: basic unaccented Latin, digits, limited
  punctuation.
- Missing: Arabic/Derja, French accents, and symbols including
  `# $ % * < > @ [ \ ] ^ \` { | } ~`.
- No kerning, GPOS/GSUB, ligatures, OpenType features or hinting yet.
- Advances are identical across weights; no italics.

It cannot run MAGO or production UI alone. Always pair it with a licensed
fallback for missing glyphs, and never silently substitute another primary
font.

Font binaries are not committed here yet: licence metadata and the Arabic
companion decision come first.
