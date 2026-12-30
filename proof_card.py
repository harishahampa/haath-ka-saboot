"""Haath Ka Saboot — Proof of Hand.

Generate a digital proof card for a handmade piece: an HTML page a
buyer can open, and a compact JSON payload to encode in a QR code on
the piece's tag. The card names the maker, the craft, the days the
piece took, the wage paid, and the design's origin — so real
handmade work from places like Barmer, Rajasthan can be verified
instead of taken on trust.
"""

import html
import json
from dataclasses import asdict, dataclass


@dataclass
class Piece:
    """One handmade piece and the facts that prove it."""

    id: str
    product: str
    craft: str
    maker: str
    village: str
    days: int
    wage_inr: int
    design_origin: str


def make_qr_payload(piece):
    """Return a compact JSON string for the piece, ready for a QR code."""
    payload = {"project": "haath-ka-saboot", **asdict(piece)}
    return json.dumps(payload, ensure_ascii=False, separators=(",", ":"))


def make_proof_html(piece):
    """Return a simple, self-contained HTML proof page for the piece."""
    esc = html.escape
    rows = [
        ("Piece ID", piece.id),
        ("Product", piece.product),
        ("Craft", piece.craft),
        ("Maker", piece.maker),
        ("Village", piece.village),
        ("Days taken", str(piece.days)),
        ("Fair wage paid", f"₹{piece.wage_inr:,} INR"),
        ("Design origin", piece.design_origin),
    ]
    table_rows = "\n".join(
        f"        <tr><th>{esc(label)}</th><td>{esc(value)}</td></tr>"
        for label, value in rows
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Haath Ka Saboot — {esc(piece.id)}</title>
  <style>
    body {{ font-family: Georgia, serif; margin: 2rem auto; max-width: 36rem;
           padding: 0 1rem; color: #2b2118; background: #fdf8f0; }}
    h1 {{ font-size: 1.6rem; margin-bottom: 0.25rem; }}
    .tagline {{ color: #7a5c3e; margin-top: 0; }}
    table {{ border-collapse: collapse; width: 100%; margin: 1.5rem 0; }}
    th, td {{ text-align: left; padding: 0.6rem 0.8rem;
             border-bottom: 1px solid #e3d5c0; }}
    th {{ width: 40%; color: #7a5c3e; }}
    .note {{ font-size: 0.95rem; line-height: 1.5; }}
  </style>
</head>
<body>
  <h1>Haath Ka Saboot — Proof of Hand</h1>
  <p class="tagline">This piece was made by hand. Here is the proof.</p>
  <table>
{table_rows}
  </table>
  <p class="note">
    {esc(piece.maker)} of {esc(piece.village)} made this
    {esc(piece.product.lower())} by {esc(piece.craft.lower())} over
    {piece.days} days and was paid ₹{piece.wage_inr:,} for the work.
    The design comes from: {esc(piece.design_origin)}.
  </p>
  <p class="note">
    If a "handmade" piece cannot tell you who made it, how long it
    took, and what the maker was paid, ask why.
  </p>
</body>
</html>
"""


if __name__ == "__main__":
    sample = Piece(
        id="HKS-0001",
        product="Appliqué cutwork suit",
        craft="Barmer appliqué cutwork (jaali)",
        maker="Sample Maker (sample)",
        village="Barmer, Rajasthan",
        days=6,
        wage_inr=4500,
        design_origin="Traditional Barmer jaali motif, Rajasthan",
    )
    with open("proof.html", "w", encoding="utf-8") as handle:
        handle.write(make_proof_html(sample))
    print("Wrote proof.html — open it in a browser to see the proof card.")
    print("QR payload:")
    print(make_qr_payload(sample))
