# NAV Risk Prediction — Finance AI Portfolio

**FuturisticAGI | Applied AI for fund accounting and risk management**

This public portfolio demonstrates an area of my personal AI project work: NAV risk prediction and anomaly detection. The aim is to explore how quantitative screening can support finance professionals in prioritising observations for human investigation.

## Illustrative workflow

```mermaid
flowchart LR
    A[Illustrative inputs] --> B[Screening] --> C[Review prioritisation] --> D[Human review] --> E[Evaluation]
```

The diagram describes a generic risk-review workflow, not the architecture of my private model.

## Runnable educational example

The example demonstrates how to reconcile review counts and calculate category proportions, using entirely invented counts of 7 investigation candidates, 15 structural observations and 3 noise observations. These values are not drawn from any underlying project evidence and do not measure model accuracy or financial outcomes.

```bash
python validation_demo.py
python -m unittest -v
```

Python 3.10+; no external packages required.

## Disclosure boundary

This showcase does not include the proprietary model, its actual implementation, source data, model weights, financial rules, thresholds, results, or commercial design. No production performance or deployment is claimed.

Project direction and finance problem framing by FuturisticAGI; public educational example and documentation developed with AI assistance.

No commercial-use license has been granted in this showcase. Contact the repository owner about collaboration or reuse.
