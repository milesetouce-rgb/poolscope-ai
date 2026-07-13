# Evidence CSV Schema

Use UTF-8 CSV with one evidence observation per row.

| Field | Required | Description |
| --- | --- | --- |
| `record_id` | Yes | Stable unique identifier |
| `record_date` | Yes | Publication date or collection date in `YYYY-MM-DD` |
| `market` | Yes | Geographic market, such as `North America` or `Global` |
| `brand` | Yes | Brand discussed, or `Industry` |
| `source_type` | Yes | `filing`, `official`, `independent_review`, or `community` |
| `source_title` | Yes | Human-readable source title |
| `source_url` | Yes | Direct public source URL |
| `sentiment` | Yes | `positive`, `mixed`, `negative`, or `neutral` |
| `themes` | Yes | Pipe-separated controlled themes |
| `observation` | Yes | Concise paraphrase of what the source supports |

Controlled themes:

`market_growth`, `cordless`, `navigation`, `coverage`, `filtration`, `battery`, `app`, `retrieval`, `price`, `reliability`, `surface_cleaning`, `ease_of_use`

Example:

```csv
record_id,record_date,market,brand,source_type,source_title,source_url,sentiment,themes,observation
E001,2026-07-13,North America,Example,independent_review,Example review,https://example.com,mixed,navigation|coverage,"The test found strong floor cleaning but inconsistent coverage around curved transitions."
```
