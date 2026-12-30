"""Appliqué Cutwork Patterns: SVG jaali pattern generator.

Generates petal/flower jaali grid layouts inspired by traditional
Barmer appliqué cutwork from Rajasthan. The SVG output can be
printed and used as a cutting template by artisans and designers.
"""


def _petal_path(cx, cy, petal_w, petal_h):
    """Return an SVG path for one petal pointing up from (cx, cy).

    The petal is drawn with two cubic Bézier curves meeting at the
    tip, petal_h above the centre, and petal_w at its widest.
    """
    half_w = petal_w / 2
    tip_y = cy - petal_h
    control_y = cy - petal_h * 0.55
    return (
        f"M {cx:.2f} {cy:.2f} "
        f"C {cx - half_w:.2f} {control_y:.2f}, "
        f"{cx - half_w:.2f} {tip_y + petal_h * 0.25:.2f}, "
        f"{cx:.2f} {tip_y:.2f} "
        f"C {cx + half_w:.2f} {tip_y + petal_h * 0.25:.2f}, "
        f"{cx + half_w:.2f} {control_y:.2f}, "
        f"{cx:.2f} {cy:.2f} Z"
    )


def _flower(cx, cy, petal_w, petal_h):
    """Return SVG for one four-petal flower centred at (cx, cy)."""
    petal = _petal_path(cx, cy, petal_w, petal_h)
    parts = []
    for angle in (0, 90, 180, 270):
        parts.append(
            f'<path d="{petal}" transform="rotate({angle} {cx:.2f} {cy:.2f})" '
            f'fill="none" stroke="black" stroke-width="1"/>'
        )
    centre_r = min(petal_w, petal_h) * 0.16
    parts.append(
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{centre_r:.2f}" '
        f'fill="none" stroke="black" stroke-width="1"/>'
    )
    return "\n    ".join(parts)


def generate_jaali_svg(rows, cols, petal_w, petal_h, gap=10):
    """Generate an SVG string of a petal jaali grid.

    Args:
        rows: Number of rows of flowers.
        cols: Number of columns of flowers.
        petal_w: Width of each petal, in SVG units (pixels).
        petal_h: Length of each petal, in SVG units (pixels).
        gap: Space between neighbouring flowers.

    Returns:
        A complete SVG document as a string, ready to save, print,
        and use as a cutting template.
    """
    if rows < 1 or cols < 1:
        raise ValueError("rows and cols must be at least 1")
    if petal_w <= 0 or petal_h <= 0:
        raise ValueError("petal_w and petal_h must be positive")

    cell = 2 * petal_h + gap
    width = cols * cell + gap
    height = rows * cell + gap

    flowers = []
    for row in range(rows):
        for col in range(cols):
            cx = gap + col * cell + petal_h
            cy = gap + row * cell + petal_h
            flowers.append(_flower(cx, cy, petal_w, petal_h))

    body = "\n    ".join(flowers)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}">\n'
        f'  <rect width="100%" height="100%" fill="white"/>\n'
        f"    {body}\n"
        f"</svg>\n"
    )


def save_jaali_svg(path, rows, cols, petal_w, petal_h, gap=10):
    """Generate a jaali pattern and write it to path. Returns path."""
    svg = generate_jaali_svg(rows, cols, petal_w, petal_h, gap=gap)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(svg)
    return path


if __name__ == "__main__":
    output = save_jaali_svg("jaali.svg", rows=4, cols=6, petal_w=24, petal_h=36)
    print(f"Wrote {output}: a 4 x 6 petal jaali grid.")
    print("Open jaali.svg in a browser, print it, and use it as a cutting template.")
