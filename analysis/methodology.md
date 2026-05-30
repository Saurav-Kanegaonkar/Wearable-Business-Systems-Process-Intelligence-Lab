# Methodology

The data is deterministic synthetic data. It is modeled on common operating structures in wearable subscription commerce: checkout, billing, fulfillment, carrier tracking, CRM support, NetSuite finance, Salesforce account context, Amplitude product events, and Sigma reporting marts.

The prioritization model is rules based. It combines member impact, manual effort, revenue leakage, exception impact, reliability risk, data confidence, implementation effort, and dependency complexity. A rules-based model is used because this artifact is meant to demonstrate product judgment, roadmap sequencing, and stakeholder tradeoffs rather than black-box prediction.

All generated outputs can be recreated by running `python3 scripts/score_operating_data.py`.
