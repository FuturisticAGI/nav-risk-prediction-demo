# NAV Risk Prediction — Finance AI Portfolio

**FuturisticAGI | Applied AI for fund accounting and risk management**

This public portfolio demonstrates an area of my personal AI project work: NAV risk prediction and anomaly detection. The aim is to explore how quantitative screening can support finance professionals in prioritising observations for human investigation.

## Illustrative workflow

```mermaid
flowchart LR
    A[Illustrative inputs] --> B[Screening] --> C[Review prioritisation] --> D[Human review] --> E[Evaluation]
```

The diagram describes a generic risk-review workflow, not the architecture of my private model.

## NAVGuard — selected research findings

The privately retained April 2026 validation report records a research corpus of **103,288 historical SEC Form N-PORT filing records** covering Q1 2023 through Q4 2024. An initial expert review covered 104 prioritised observations.

| Reviewer classification | Cases | Share of reviewed cases |
|---|---:|---:|
| Warranted further investigation | 32 | 30.8% |
| Structural product features | 61 | 58.7% |
| Noise or data anomalies | 11 | 10.6% |
| **Total** | **104** | **100% (before rounding)** |

The research highlights the importance of distinguishing legitimate fund-specific behaviour from unusual observations requiring investigation. The percentages are calculated against the selected review group, not the complete filing population.

**Evidence and limitations:** These are aggregate results reported in the project validation document, not independently reproduced results. The classifications came from a single reviewer; the 32 investigation candidates are not confirmed NAV errors or fraud. The 30.8% figure is a review-based precision proxy, not a verified production accuracy, population-wide error rate or detection rate. More subtle synthetic anomalies were harder to detect; independent review, out-of-time validation and calibration remain necessary before any production use.

## Runnable educational example

The example demonstrates how to reconcile review counts and calculate category proportions, using entirely invented counts of 7 investigation candidates, 15 structural observations and 3 noise observations. These values are not drawn from any underlying project evidence and do not measure model accuracy or financial outcomes.

```bash
python validation_demo.py
python -m unittest -v
```

Python 3.10+; no external packages required.

## Disclosure boundary

This showcase does not include the proprietary model, its actual implementation, source data, model weights, financial rules, thresholds, detailed validation records, or commercial design. No production performance or deployment is claimed.

Project direction and finance problem framing by FuturisticAGI; public educational example and documentation developed with AI assistance.

No commercial-use license has been granted in this showcase. Contact the repository owner about collaboration or reuse.
