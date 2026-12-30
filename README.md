# Appliqué Cutwork Patterns

An open-source library and tool documenting traditional Barmer appliqué cutwork (jaali) patterns from Rajasthan, with a small Python generator that produces printable SVG jaali layouts for artisans and designers.

In Barmer appliqué, a top layer of cloth is cut into delicate openwork — flowers, petals, and lattices — then stitched onto a contrasting ground fabric. This project records the structure and geometry of those motifs so they can be studied, shared, and reused as cutting templates.

## Features

- **Pattern catalogue structure** — a consistent way to document each motif: name, origin, geometry, repeat size, and notes for cutting and stitching.
- **Motif geometry notes** — how the classic forms are built:
  - *Petal* — a pointed oval, drawn with two symmetric curves meeting at the tip; the basic unit of most floral jaali.
  - *Floral jaali* — petals arranged radially around a centre (commonly four or eight) to form a flower, repeated in a grid.
  - *Diamond lattice* — diagonal bands crossing at regular intervals, leaving diamond-shaped openings between motifs.
- **SVG pattern generator** — `pattern_generator.py` generates petal/flower jaali grid layouts as SVG that can be printed at any size and used as cutting templates.
- **No dependencies** — the generator uses only the Python standard library.

## Installation

Clone the repository:

```bash
git clone https://github.com/harishahampa/applique-cutwork-patterns.git
cd applique-cutwork-patterns
```

Requires Python 3.8 or newer. No extra packages are needed.

## Usage

Generate the demo pattern (a 4 × 6 petal jaali grid written to `jaali.svg`):

```bash
python pattern_generator.py
```

Open `jaali.svg` in a browser, print it at the size you need, pin it to your top fabric, and cut along the outlines.

Or generate your own layout in Python:

```python
from pattern_generator import generate_jaali_svg, save_jaali_svg

# A grid of 4 rows and 6 columns; each petal is 24 wide and 36 long.
svg = generate_jaali_svg(rows=4, cols=6, petal_w=24, petal_h=36)

# Or write it straight to a file:
save_jaali_svg("my-jaali.svg", rows=8, cols=8, petal_w=18, petal_h=28, gap=8)
```

## Pattern format

Each catalogued pattern is documented with the same fields, so motifs can be compared and regenerated:

| Field | Description |
| --- | --- |
| Name | Traditional or descriptive name of the motif |
| Origin | Region or community, e.g. Barmer, Rajasthan |
| Motif type | Petal, floral jaali, diamond lattice, border, etc. |
| Geometry | How the motif is constructed (petal count, angles, proportions) |
| Repeat | Grid spacing and how the motif tiles |
| Cutting notes | Minimum bridge widths, fold lines, and stitching guidance |

Generated patterns are plain SVG: one `<path>` per petal outline and a `<circle>` for each flower centre, with black 1-unit strokes on a white ground — easy to print, trace, or send to a cutting machine.

## Roadmap

- [ ] Catalogue entries with photographs and geometry notes for classic Barmer motifs
- [ ] Diamond lattice and border pattern generators
- [ ] Eight-petal and offset (half-drop) floral repeats
- [ ] Export at exact physical sizes (mm/cm) for printing templates
- [ ] A small web preview for trying pattern sizes interactively

## Contributing

Contributions are welcome — especially documented motifs, geometry notes, and corrections from artisans and textile researchers.

1. Fork this repository.
2. Create a branch for your change.
3. Document new patterns using the pattern format above, and test generator changes with `python pattern_generator.py`.
4. Open a pull request describing the motif or change and its source.

Please credit the artisan, family, or community a traditional motif comes from wherever that is known.
