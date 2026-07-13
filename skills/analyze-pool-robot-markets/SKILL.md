---
name: analyze-pool-robot-markets
description: Analyze public robotic pool-cleaner market evidence and turn it into traceable competitor comparisons, user-pain-point clusters, product opportunity cards, and bilingual marketing recommendations. Use when Codex needs to research the pool robot industry, normalize multilingual reports or reviews into CSV, run evidence-backed market analysis, compare Beatbot/Maytronics Dolphin/Aiper or similar brands, or prepare a product and go-to-market brief from public sources.
---

# Analyze Pool Robot Markets

Build market recommendations from evidence that a reviewer can trace back to its source. Treat official product claims, independent tests, community discussions, and market estimates as different evidence types; never flatten them into equally reliable facts.

## Workflow

1. Define the decision before collecting data: market, product segment, competitors, time period, and the product or marketing question.
2. Read `references/methodology.md` before researching or interpreting evidence.
3. Read `references/data-schema.md` before creating or editing a dataset.
4. Collect public evidence and paraphrase observations. Preserve the source URL, source type, market, brand, sentiment, and one or more controlled themes.
5. Separate company claims from independent observations and user-reported experiences. Mark uncertainty instead of inventing precision.
6. Save normalized evidence as UTF-8 CSV.
7. Run the deterministic analyzer:

   ```bash
   python3 scripts/analyze_reviews.py INPUT.csv --output REPORT.md
   ```

8. Review generated theme counts and source mix. Do not present a small convenience sample as representative of the entire market.
9. Add human interpretation: explain why an observed pain point matters, which segment it affects, and what evidence would validate the opportunity.
10. Produce product recommendations and bilingual marketing language only when each recommendation has a visible evidence chain.

## Output Requirements

Include:

- research question and scope;
- source-type mix and sample limitations;
- market and competitor signals;
- pain-point clusters with linked evidence;
- two or three product opportunity cards;
- Chinese and English positioning suggestions;
- validation plan with measurable success criteria.

Avoid unsupported market-share claims, fabricated review counts, invented customer quotations, or claims that an AI-generated recommendation has already improved business results.

## Bundled Resources

- `scripts/analyze_reviews.py`: validate a normalized CSV and generate a reproducible Markdown evidence report.
- `references/methodology.md`: evidence hierarchy, analysis steps, and quality controls.
- `references/data-schema.md`: required fields, allowed values, and a sample record.
