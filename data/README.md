# Data README

All datasets are deterministic synthetic data for a public portfolio artifact. They do not represent real member, subscription, order, support, finance, vendor, NetSuite, Salesforce, Amplitude, Sigma, logistics, or company performance data.

The synthetic data is modeled on common structures in wearable subscription commerce:

- Subscription lifecycle processes, including activation, failed payment recovery, pause, cancel, and winback.
- Physical product logistics, including order orchestration, shipment promises, replacement devices, returns, inventory, and vendor SLAs.
- Business systems, including CRM case routing, NetSuite finance close, Salesforce account context, integration sync, Amplitude events, and Sigma reporting marts.
- Operating signals, including support contacts, manual hours, exception counts, revenue leakage, reliability, data confidence, and validation failures.

Run `python3 scripts/score_operating_data.py` to regenerate the CSVs and analysis outputs.
