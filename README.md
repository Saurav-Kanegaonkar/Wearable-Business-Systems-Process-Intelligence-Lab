# Wearable Subscription Business Systems Roadmap Lab

An interactive product management portfolio artifact for a wearable subscription commerce business. The lab shows how a business systems product manager can prioritize process improvements across subscription lifecycle, e-commerce, physical product logistics, member support, finance systems, analytics, and vendor operations.

The artifact is intentionally more than a KPI dashboard. It combines an operating cockpit, roadmap prioritization model, PRD-ready requirement cards, and data-quality controls so cross-functional teams can decide what to build, what to measure, and what to fix before delivery.

## Screenshots

![Operating cockpit](docs/images/cockpit.png)

**Operating cockpit:** process-level health view for member impact, manual work, revenue leakage, reliability, data confidence, platform ownership, and priority mix.

![Roadmap queue](docs/images/roadmap.png)

**Roadmap queue:** sequenced product roadmap with initiative rank, owner, tier, score, problem framing, and first success metric.

![PRD cards](docs/images/prd.png)

**PRD cards:** delivery-ready requirement cards for the highest-priority initiatives, including problem statement, primary metric, dependencies, and rollout plan.

![Data trust and controls](docs/images/controls.png)

**Data trust and controls:** source-system validation and systems follow-up queue for NetSuite-style finance, Salesforce-style CRM, commerce, fulfillment, carrier, Amplitude-style event, and Sigma-style reporting workflows.

## What This Demonstrates

- Product judgment for sequencing business systems work when many stakeholders have urgent requests.
- Analytical prioritization using member impact, manual effort, revenue leakage, reliability risk, data confidence, implementation effort, and dependency complexity.
- PRD writing, success metric definition, rollout planning, and cross-functional ownership mapping.
- Practical fluency with subscription commerce, physical product logistics, CRM support processes, finance systems, analytics instrumentation, and reporting controls.
- AI-assisted product operations through a transparent artifact that turns process signals into roadmap and PRD outputs.

## Data

All data is deterministic synthetic data generated for this public portfolio artifact. It does not represent real member, subscription, order, support, finance, vendor, NetSuite, Salesforce, Amplitude, Sigma, logistics, or company performance data.

The synthetic data is modeled on common real-world structures in wearable subscription commerce:

- Subscription lifecycle: activation, failed payment recovery, pause, cancel, and winback.
- E-commerce and logistics: order orchestration, shipping promises, warranty replacement, returns, refunds, inventory, preorder controls, and 3PL vendor SLAs.
- Business systems: CRM case routing, finance close, account synchronization, revenue reconciliation, analytics event contracts, and reporting marts.
- Operating signals: affected members, manual hours, support contacts, exception counts, revenue leakage, SLA miss rate, defect rate, reliability score, data confidence, source-system fail rate, and control status.

The generator uses a fixed random seed so results are reproducible. Weekly metrics are produced from process-level base assumptions, then event impact, roadmap scores, PRD cards, and control queues are calculated from those operating signals.

## Repository Structure

- `index.html` and `src/` contain the static interactive artifact.
- `scripts/score_operating_data.py` regenerates synthetic data, scoring outputs, analysis docs, and the app payload.
- `scripts/capture_screenshots.mjs` captures the README screenshots from the local app.
- `data/` contains synthetic source CSVs.
- `analysis/outputs/` contains process health, roadmap, PRD, control, and summary outputs.
- `analysis/sql_checks.sql` contains SQL-style validation examples for metric certification and operating controls.

## Run Locally

```bash
npm run analyze
npm run start
```

Open `http://127.0.0.1:5288/`.

To refresh screenshots after changes:

```bash
npm run screenshots
```

## Scope

This is a public static portfolio artifact, not a production business systems platform. It does not connect to live commerce, billing, CRM, ERP, warehouse, carrier, vendor, analytics, or support systems. It does not process payments, make finance decisions, route real support cases, or claim to reproduce any private operating process.

It does show how a product manager can structure discovery, prioritization, PRD definition, analytics readiness, and control follow-up for a complex wearable subscription business systems roadmap.
