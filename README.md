# PoolScope AI

PoolScope AI is an evidence-first market insight Agent prototype for the 2026 AI Pioneer Future Talent Competition challenge proposed by Beatbot (星迈创新):

> 如何借助AI，基于泳池机器人行业公开市场数据进行营销洞察与产品策略建议？

The project demonstrates how an English-major-led team can use AI to turn multilingual public evidence into traceable product opportunities and localized marketing recommendations.

## 中文项目简介

PoolScope AI 是一个面向泳池机器人出海业务的“证据优先”市场洞察 Agent。它将行业报告、品牌官网、独立测评和海外社区讨论分别标注，避免把企业宣传、个别用户观点和市场事实混为一谈；随后把多语言公开信息整理为用户痛点、竞品信号、产品机会卡和中英双语营销建议。

当前仓库提供一套可复用的 Codex Skill、20条带来源的演示证据、无需第三方库的数据分析脚本，以及可重复生成的北美市场分析报告。样本规模仅用于展示方法，所有业务建议均作为待验证假设呈现。

## What it does

- distinguishes filings, official claims, independent tests, and community observations;
- normalizes multilingual evidence into a documented CSV schema;
- clusters signals around navigation, coverage, filtration, battery, app experience, retrieval, and price;
- generates product opportunity cards with source links;
- produces Chinese and English positioning directions;
- states limitations and validation steps instead of presenting hypotheses as facts.

## Repository map

```text
poolscope-ai/
├── skills/analyze-pool-robot-markets/  # Reusable Codex Skill
├── data/evidence-sample.csv             # Curated, paraphrased public evidence
├── examples/north-america-analysis.md   # Reproducible sample output
├── examples/bilingual-campaign-brief.md # Evidence-led campaign concept
└── README.md                            # Competition-facing overview
```

## Reproduce the sample analysis

No third-party Python packages are required.

```bash
python3 skills/analyze-pool-robot-markets/scripts/analyze_reviews.py \
  data/evidence-sample.csv \
  --output examples/north-america-analysis.md
```

## Example prompts

- `Use $analyze-pool-robot-markets to identify product opportunities for premium cordless pool robots in North America.`
- `Use $analyze-pool-robot-markets to compare Beatbot, Dolphin, and Aiper using only traceable public evidence.`
- `Use $analyze-pool-robot-markets to turn this multilingual evidence CSV into a bilingual marketing brief.`

## Analysis architecture

```mermaid
flowchart LR
  A[Public market evidence] --> B[Normalize and attribute]
  B --> C[Theme and source-type analysis]
  C --> D[Evidence-backed opportunity cards]
  D --> E[Bilingual marketing hypotheses]
  E --> F[User tests and A/B validation]
```

## Sample scope

The included dataset is a small demonstration sample focused on global and North American signals across Beatbot, Maytronics Dolphin, and Aiper. Observations are paraphrased and linked to their public sources. It is not presented as a representative consumer survey.

## Responsible research

This repository stores no account credentials, personal identifiers, or full copied reviews. Manufacturer claims remain labeled as official sources. Community observations are treated as discovery signals, not population-level evidence.

## Competition deliverables

1. Reusable Codex Skill with a documented workflow.
2. Deterministic evidence-analysis script.
3. Traceable public evidence sample.
4. Reproducible product and marketing insight report.

## License

The code and original project documentation are released under the MIT License. Linked third-party sources remain subject to their respective owners' terms.
