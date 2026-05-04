# glasshouse-clinical

> Open agent harness for clinical AI workflows on synthetic OMOP data —
> chart assessment + behavioral-health risk scoring with citations, refusal routing, and PHI-aware patterns.

[![License](https://img.shields.io/badge/code-MIT-c4f042?style=flat&labelColor=08080a)](./LICENSE)
[![Status](https://img.shields.io/badge/status-WIP%20pre--v0.1-f0883e?style=flat&labelColor=08080a)](#status)
[![Glasshouse](https://img.shields.io/badge/family-glasshouse-c4f042?style=flat&labelColor=08080a)](https://github.com/TarunWuyyuru26/glasshouse)

A Glasshouse sub-module focused on healthcare AI workflows. The agent-harness
discipline you'd want around any clinical LLM application — eval-gated, citation-grounded,
refusal-aware — applied to synthetic OMOP CDM patient data.

## Status

🚧 **WIP — pre-v0.1.** 6-weekend execution plan, target **v1.0 by 2026-08-01**.

| Weekend | Deliverable | Status |
|---|---|---|
| 1 | Repo + README + Synthea install plan | ✅ Done (this commit) |
| 2 | Postgres OMOP CDM v5.4 with 100 Synthea patients | ⏳ Planned |
| 3 | MCP tool server with 4 OMOP query tools | ⏳ Planned |
| 4 | Chart-assessment agent v0.1 + RAGAS eval + Blog post #1 | ⏳ Planned |
| 5 | Behavioral-health risk scoring (XGBoost + LLM explanations) | ⏳ Planned |
| 6 | Polish + CI + Blog post #2 + v1.0 release | ⏳ Planned |

## Why this exists

Healthcare-AI open source is library-shaped (medSpaCy, ScispaCy, MedCAT) but not
agent-harness-shaped. There is no canonical reference for *how to build a production
clinical agent* — eval-gated, citation-grounded, refusal-aware, PHI-careful — even on
synthetic data.

This module ships the patterns I wish someone had given me before walking into a
clinical-AI engineering interview.

## Two demos

### Demo A — Patient chart assessment agent

Given a `person_id`, the agent retrieves the OMOP timeline, summarizes
problems / medications / allergies / recent vitals, and outputs a structured
assessment with:

- **Citations** to specific OMOP record IDs for every claim
- **Refusal-when-uncertain** routing on low-confidence retrieval
- **PII / PHI redaction** before any LLM call (synthetic data, but engineered as if real)

**Eval:** RAGAS context-precision + a custom clinical-correctness rubric scored by
LLM-as-judge against a gold set of 30 hand-labeled example assessments.

### Demo B — Behavioral-health risk scoring

Given an OMOP patient timeline, generates a risk score for an adverse
behavioral-health outcome over a forward window. Two layers:

- **Scoring layer:** gradient-boosted model (XGBoost) with calibrated probabilities trained on Synthea-generated outcomes
- **Explanation layer:** LLM agent that grounds the score explanation in actual patient features, with refusal when key features are missing

**Eval:** AUROC + calibration plot for the scoring layer; LLM-as-judge for explanation
faithfulness against the actual feature contributions (SHAP values).

## Roadmap

- **Demo C — Financial / operational analytics agent** (Q4 2026)
- Real-data adapter for credentialed access (MIMIC-IV) — separate `glasshouse-clinical-pro` extension

## Stack

| Layer | Choice |
|---|---|
| Synthetic data | [Synthea](https://github.com/synthetichealth/synthea) — gold-standard synthetic patient generator |
| Storage | Postgres 16 + [OMOP CDM v5.4](https://github.com/OHDSI/CommonDataModel) |
| Agent harness | LangGraph + [MCP](https://modelcontextprotocol.io/) tool servers |
| LLMs | Claude Sonnet 4.7 (frontier) + Llama-3-8B via vLLM (local) |
| Eval | RAGAS + Promptfoo + custom clinical-correctness rubric |
| Privacy | [Microsoft Presidio](https://github.com/microsoft/presidio) with custom healthcare recognizers |
| Tracing | LangFuse + OpenTelemetry |

## Quick start (once shipped)

```bash
git clone https://github.com/TarunWuyyuru26/glasshouse-clinical.git
cd glasshouse-clinical
docker compose up -d                 # Postgres + OMOP CDM ready
python -m glasshouse_clinical.seed   # Generate + load 100 Synthea patients
python -m glasshouse_clinical.demo.chart_assessment --person-id 1
python -m glasshouse_clinical.demo.risk_scoring --person-id 1
```

## Honest constraints

- All data is **synthetic (Synthea)**. The patterns transfer to real PHI; the IRB risk does not.
- Demos are **proof-of-pattern**, not clinically validated tools. Do not deploy to patient care.
- Built and maintained as a **personal exploration**, not a product. Use the patterns; ship your own.

## Background

Built by [Tarun Wuyyuru](https://wuyyuru.com), AI Architect & Harness Engineer.
Healthcare-data background: OMOP CDM integration at Millipore Sigma (the Merck Group)
unifying EHR + claims + lab data for clinical analytics research.

## License

Code: MIT (see [LICENSE](./LICENSE)) · Examples and prompts: CC BY 4.0
