#!/usr/bin/env python3
"""Generate a traceable market-insight report from normalized public evidence."""

from __future__ import annotations

import argparse
import csv
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlparse


REQUIRED_FIELDS = {
    "record_id",
    "record_date",
    "market",
    "brand",
    "source_type",
    "source_title",
    "source_url",
    "sentiment",
    "themes",
    "observation",
}
ALLOWED_SOURCE_TYPES = {"filing", "official", "independent_review", "community"}
ALLOWED_SENTIMENTS = {"positive", "mixed", "negative", "neutral"}

THEME_LABELS = {
    "market_growth": "Market growth / 市场增长",
    "cordless": "Cordless convenience / 无绳便利",
    "navigation": "Navigation / 路径规划",
    "coverage": "Cleaning coverage / 清洁覆盖",
    "filtration": "Fine filtration / 精细过滤",
    "battery": "Battery confidence / 电池信心",
    "app": "App experience / App体验",
    "retrieval": "Retrieval and handling / 回收与搬运",
    "price": "Price-value fit / 价格价值匹配",
    "reliability": "Reliability / 可靠性",
    "surface_cleaning": "Surface cleaning / 水面清洁",
    "ease_of_use": "Ease of use / 易用性",
}

OPPORTUNITY_LIBRARY = {
    "navigation": (
        "Pool-shape-aware coverage confidence",
        "Create a pool setup profile and show a post-cycle coverage map for slopes, curves, steps, and waterline zones.",
        "复杂池型也看得见、扫得全 / Visible coverage for complex pools.",
    ),
    "filtration": (
        "Debris-adaptive filtration",
        "Recommend or auto-select filtration modes for fine dust, pollen, leaves, and mixed debris; make filter status visible.",
        "从落叶到细尘，一次选择更合适的清洁方案 / Match the cleaning mode to the mess.",
    ),
    "battery": (
        "Battery confidence layer",
        "Expose remaining capacity, expected cycle completion, battery-health trends, and a clear service path.",
        "不只看续航，更看每次能否安心完成 / Confidence that every cycle will finish.",
    ),
    "app": (
        "Low-friction poolside control",
        "Prioritize setup success, offline status clarity, retrieval controls, and actionable alerts over feature volume.",
        "少一点连接焦虑，多一点到池即用 / Less connection friction, more pool-ready control.",
    ),
    "retrieval": (
        "Easy end-of-cycle retrieval",
        "Combine waterline return, ergonomic handling guidance, and a clear full-basket indicator.",
        "清洁结束，也要轻松上岸 / Easy cleaning, easy pickup.",
    ),
    "price": (
        "Segment-specific value proof",
        "Explain the value by pool size, cleaning frequency, time saved, and replaced manual tasks instead of one generic premium claim.",
        "让高端价格对应看得见的省时与覆盖 / Make premium value measurable.",
    ),
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Normalized evidence CSV")
    parser.add_argument("--output", type=Path, required=True, help="Markdown report path")
    return parser.parse_args()


def load_rows(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        fields = set(reader.fieldnames or [])
        missing = REQUIRED_FIELDS - fields
        if missing:
            raise ValueError(f"Missing required CSV fields: {', '.join(sorted(missing))}")
        rows = [{key: (value or "").strip() for key, value in row.items()} for row in reader]

    if not rows:
        raise ValueError("The evidence CSV contains no rows")

    seen_ids: set[str] = set()
    for index, row in enumerate(rows, start=2):
        if not all(row[field] for field in REQUIRED_FIELDS):
            raise ValueError(f"Row {index} contains an empty required value")
        if row["record_id"] in seen_ids:
            raise ValueError(f"Duplicate record_id at row {index}: {row['record_id']}")
        seen_ids.add(row["record_id"])
        if row["source_type"] not in ALLOWED_SOURCE_TYPES:
            raise ValueError(f"Unsupported source_type at row {index}: {row['source_type']}")
        if row["sentiment"] not in ALLOWED_SENTIMENTS:
            raise ValueError(f"Unsupported sentiment at row {index}: {row['sentiment']}")
        parsed = urlparse(row["source_url"])
        if parsed.scheme not in {"http", "https"} or not parsed.netloc:
            raise ValueError(f"Invalid source_url at row {index}: {row['source_url']}")
        themes = [theme.strip() for theme in row["themes"].split("|") if theme.strip()]
        unknown = set(themes) - set(THEME_LABELS)
        if unknown:
            raise ValueError(f"Unknown themes at row {index}: {', '.join(sorted(unknown))}")
        row["theme_list"] = themes  # type: ignore[assignment]
    return rows


def evidence_link(row: dict[str, str]) -> str:
    return f"[{row['source_title']}]({row['source_url']})"


def render_report(rows: list[dict[str, str]], input_path: Path) -> str:
    source_counts = Counter(row["source_type"] for row in rows)
    sentiment_counts = Counter(row["sentiment"] for row in rows)
    brand_counts = Counter(row["brand"] for row in rows)
    market_counts = Counter(row["market"] for row in rows)
    theme_rows: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        for theme in row["theme_list"]:  # type: ignore[index]
            theme_rows[theme].append(row)

    lines = [
        "# PoolScope AI Evidence Report",
        "",
        f"Generated deterministically from `{input_path.name}`. This report describes a curated evidence sample; it is not a statistically representative market survey.",
        "",
        "## Scope and evidence mix",
        "",
        f"- Evidence records: **{len(rows)}**",
        f"- Markets: {', '.join(f'{name} ({count})' for name, count in market_counts.most_common())}",
        f"- Brands/entities: {', '.join(f'{name} ({count})' for name, count in brand_counts.most_common())}",
        f"- Source types: {', '.join(f'{name} ({count})' for name, count in source_counts.most_common())}",
        f"- Sample sentiment: {', '.join(f'{name} ({count})' for name, count in sentiment_counts.most_common())}",
        "",
        "## Theme signals",
        "",
        "| Theme | Records | Source-type diversity | Interpretation |",
        "| --- | ---: | ---: | --- |",
    ]

    for theme, related in sorted(theme_rows.items(), key=lambda item: (-len(item[1]), item[0])):
        diversity = len({row["source_type"] for row in related})
        interpretation = "corroborated signal" if diversity >= 2 else "single-source-type signal"
        lines.append(f"| {THEME_LABELS[theme]} | {len(related)} | {diversity} | {interpretation} |")

    lines.extend(["", "## Competitor and category evidence", ""])
    for brand, _ in brand_counts.most_common():
        related = [row for row in rows if row["brand"] == brand]
        brand_themes = Counter(theme for row in related for theme in row["theme_list"])  # type: ignore[index]
        top_themes = ", ".join(THEME_LABELS[t] for t, _ in brand_themes.most_common(4))
        lines.append(f"### {brand}")
        lines.append("")
        lines.append(f"Dominant themes in this sample: {top_themes}.")
        lines.append("")
        for row in related[:4]:
            lines.append(f"- {row['observation']} — {evidence_link(row)} ({row['source_type']})")
        lines.append("")

    ranked_opportunities = [
        (theme, related)
        for theme, related in sorted(theme_rows.items(), key=lambda item: (-len(item[1]), item[0]))
        if theme in OPPORTUNITY_LIBRARY
    ][:3]
    lines.extend(["## Product opportunity cards", ""])
    for number, (theme, related) in enumerate(ranked_opportunities, start=1):
        title, hypothesis, message = OPPORTUNITY_LIBRARY[theme]
        source_types = sorted({row["source_type"] for row in related})
        lines.extend(
            [
                f"### {number}. {title}",
                "",
                f"- Evidence signal: {len(related)} records across {len(source_types)} source type(s): {', '.join(source_types)}.",
                f"- Product hypothesis: {hypothesis}",
                f"- Bilingual message direction: {message}",
                "- Validation: interview target users, test the concept against a current workflow, and measure task success, preference, and willingness to pay.",
                "- Evidence examples:",
            ]
        )
        for row in related[:3]:
            lines.append(f"  - {row['observation']} — {evidence_link(row)}")
        lines.append("")

    lines.extend(
        [
            "## Recommended next research",
            "",
            "1. Expand the sample with a documented sampling frame by market, brand, price band, pool shape, and debris type.",
            "2. Validate whether community pain points recur in verified-purchase reviews and support records.",
            "3. Run concept tests for the highest-ranked opportunity and compare results by segment.",
            "4. Track message performance with controlled A/B tests; treat uplift as a target until measured.",
            "",
            "## Limitations",
            "",
            "- Official sources describe product claims and specifications, not independent performance proof.",
            "- Community posts and editorial tests are self-selected and context-dependent.",
            "- Counts in this report describe only the supplied evidence file.",
            "- Recommendations are hypotheses requiring user and commercial validation.",
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> None:
    args = parse_args()
    rows = load_rows(args.input)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(render_report(rows, args.input), encoding="utf-8")
    print(f"Wrote {args.output} from {len(rows)} evidence records")


if __name__ == "__main__":
    main()
