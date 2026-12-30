# Haath Ka Saboot — Proof of Hand

**Verifying real handmade work from Barmer, Rajasthan — so the hands that made a piece are never invisible.**

*Haath ka saboot* means "proof of the hand." Every handmade piece gets a digital proof card naming its maker, its craft, the days it took, a fair-wage note, and where its design comes from — with a QR code buyers can scan to see the story behind what they are holding.

## Why this exists

Machine-made goods are sold as "handmade" every day. A printed imitation of Barmer appliqué, an Ajrakh-style pattern from a factory, a "hand-stitched" bedcover no hand ever touched — buyers cannot tell the difference, so they stop trusting the word *handmade* and stop paying what real handwork costs.

Meanwhile the artisans stay invisible. The woman in Barmer who spent six days cutting and stitching a jaali appliqué suit is not named on the label. Her wage is not stated. Her design's origin is not credited. The middleman's brand is on the tag; her hand is not.

Haath Ka Saboot exists to fix both sides of that: proof for the buyer, credit and a fair wage on record for the maker.

## How it works

1. **Record the piece.** When a handmade piece is finished, its details are recorded: product, craft, maker, village, days taken, wage paid (INR), and design origin.
2. **Generate a proof card.** `proof_card.py` turns that record into a simple HTML proof page and a compact JSON payload for a QR code.
3. **Attach the QR code.** The QR code goes on the piece's tag or packaging, linking the physical object to its proof card.
4. **Buyers scan and verify.** Scanning shows who made the piece, how long it took, what the maker was paid, and where the design comes from — before the buyer decides what it is worth.

## Features

- **Digital proof cards** — a clean, printable HTML page for every handmade piece: maker, craft, village, days taken, fair-wage note, and design origin.
- **QR payloads** — a compact JSON string per piece, ready to encode into a QR code for tags and packaging.
- **Fair wage on record** — the maker's wage in INR is part of the record, not a secret kept from the buyer.
- **Design origin credit** — traditional motifs are credited to their region and community, e.g. Barmer appliqué cutwork from Rajasthan.
- **Consent-first** — a maker's photo or voice is used only with their permission (see `docs/DATA_FORMAT.md`).
- **Pattern tools included** — `pattern_generator.py` generates printable SVG jaali layouts for appliqué cutwork, kept from this project's earlier work.
- **No dependencies** — everything runs on the Python standard library.

## Quick start

Clone the repository:

```bash
git clone https://github.com/harishahampa/haath-ka-saboot.git
cd haath-ka-saboot
```

Generate a sample proof card (writes `proof.html`):

```bash
python proof_card.py
```

Open `proof.html` in a browser to see the proof page, and check the terminal for the QR payload JSON printed alongside it.

Use it in your own code:

```python
from proof_card import Piece, make_proof_html, make_qr_payload

piece = Piece(
    id="HKS-0001",
    product="Appliqué cutwork suit",
    craft="Barmer appliqué cutwork (jaali)",
    maker="Sample Maker (sample)",
    village="Barmer, Rajasthan",
    days=6,
    wage_inr=4500,
    design_origin="Traditional Barmer jaali motif, Rajasthan",
)

html = make_proof_html(piece)   # proof page for the buyer
payload = make_qr_payload(piece)  # JSON string to encode as a QR code
```

Sample records for three pieces live in `data/sample_pieces.json`.

## Data format

Each piece is one record with these fields:

| Field | Meaning |
| --- | --- |
| `id` | Unique piece ID, e.g. `HKS-0001` |
| `product` | What the piece is, e.g. "Appliqué cutwork suit" |
| `craft` | The craft technique, e.g. "Ajrakh block printing" |
| `maker` | The artisan's name (sample data is marked as sample) |
| `village` | Where the maker works |
| `days` | Days the piece took to make |
| `wage_inr` | Wage paid to the maker, in Indian rupees |
| `design_origin` | Where the design or motif comes from |

Full details, including the consent rule for maker photos and voice notes, are in [`docs/DATA_FORMAT.md`](docs/DATA_FORMAT.md).

## Roadmap

- [ ] Generate actual QR code images from the payload
- [ ] Hindi proof cards alongside English
- [ ] Maker consent form template (photo, voice, name) in Hindi and English
- [ ] A simple registry so a scanned QR code resolves to a hosted proof page
- [ ] Verification steps a buyer or auditor can repeat (piece ID, maker confirmation)
- [ ] Printable tag layouts with the QR code and maker name

## Contributing

Contributions are welcome — especially from artisans, craft organisations, designers, and anyone who has watched machine-made goods pass as handmade.

1. Fork this repository.
2. Create a branch for your change.
3. Test with `python proof_card.py` and `python pattern_generator.py`.
4. Open a pull request describing the change.

If you add sample data, mark sample makers clearly as sample — never invent a real artisan's name, wage, or story.

## License note

This project is shared in the spirit of open source for artisans and buyers. A formal license file will be added; until then, please credit Haath Ka Saboot and, more importantly, credit the makers whose work any proof card describes. Traditional designs belong to the communities that created them.
