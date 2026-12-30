# Haath Ka Saboot — Data Format

Every handmade piece in Haath Ka Saboot is one record. The same record drives the HTML proof card (`make_proof_html`) and the QR payload (`make_qr_payload`) in `proof_card.py`, and sample records live in `data/sample_pieces.json`.

## Fields

| Field | Type | Description |
| --- | --- | --- |
| `id` | string | Unique ID for the piece, e.g. `HKS-0001`. Printed on the tag next to the QR code so a buyer can match the physical piece to its record. |
| `product` | string | What the piece is, in plain words: "Appliqué cutwork suit", "Ajrakh dupatta", "Kantha bedcover". |
| `craft` | string | The craft technique used, named specifically: "Barmer appliqué cutwork (jaali)", "Ajrakh block printing with natural dyes". Vague labels like "handcrafted" are not a craft. |
| `maker` | string | The artisan's name, as the maker wants it written. Sample records use names marked `(sample)` — never invent a real person's name. |
| `village` | string | Where the maker works, e.g. "Barmer, Rajasthan". Village and district are enough; never record a home address. |
| `days` | integer | How many days the piece took to make, counting the maker's working days on this piece. |
| `wage_inr` | integer | The wage paid to the maker for this piece, in Indian rupees. This is the fair-wage note: it is shown to the buyer, not hidden. |
| `design_origin` | string | Where the design or motif comes from — the region, community, or tradition to credit, e.g. "Traditional Barmer jaali floral motif, Rajasthan". |
| `sample` | boolean (optional) | `true` for sample/demo records that do not describe a real piece or a real maker. Omit or set `false` for real records. |

## Example

```json
{
  "id": "HKS-0001",
  "product": "Appliqué cutwork suit",
  "craft": "Barmer appliqué cutwork (jaali)",
  "maker": "Sample Maker One (sample)",
  "village": "Barmer, Rajasthan",
  "days": 6,
  "wage_inr": 4500,
  "design_origin": "Traditional Barmer jaali floral motif, Rajasthan",
  "sample": true
}
```

## Consent rule

**A maker's photo, voice, or story is used only with their permission.**

- Ask before photographing or recording a maker, and explain where the photo or voice note will appear (proof card, tag, website) in a language the maker is comfortable in.
- Permission for one use is not permission for every use. A photo approved for a proof card is not automatically approved for advertising.
- A maker can say no — to the photo, to the voice note, or to being named — and the piece still gets a proof card with the remaining fields.
- A maker can withdraw permission later; the photo or voice note then comes down.
- Never publish a maker's home address, phone number, or identity documents in a record or proof card.

The point of Haath Ka Saboot is to make the maker visible *with* their consent and credit — never to expose them without it.
