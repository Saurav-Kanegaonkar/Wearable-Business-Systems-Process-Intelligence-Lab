import csv
import json
import math
import random
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
ANALYSIS = ROOT / "analysis"
OUTPUTS = ANALYSIS / "outputs"

random.seed(42)

PROCESSES = [
    {
        "process_id": "SUB-001",
        "process_name": "Trial to paid activation",
        "domain": "Subscription lifecycle",
        "platforms": "Commerce, Billing, Amplitude",
        "owner": "Growth Product",
        "stage": "Member conversion",
        "base_members": 18400,
        "base_leakage": 42000,
        "base_hours": 160,
        "complexity": 5,
        "confidence": 78,
    },
    {
        "process_id": "SUB-002",
        "process_name": "Failed payment recovery",
        "domain": "Subscription lifecycle",
        "platforms": "Billing, CRM, Sigma",
        "owner": "Commerce Product",
        "stage": "Retention",
        "base_members": 23700,
        "base_leakage": 81000,
        "base_hours": 220,
        "complexity": 6,
        "confidence": 74,
    },
    {
        "process_id": "ORD-003",
        "process_name": "Order orchestration and shipping promise",
        "domain": "Physical product logistics",
        "platforms": "OMS, 3PL portal, CRM",
        "owner": "Fulfillment Ops",
        "stage": "Order to delivery",
        "base_members": 28600,
        "base_leakage": 62000,
        "base_hours": 310,
        "complexity": 7,
        "confidence": 69,
    },
    {
        "process_id": "RMA-004",
        "process_name": "Warranty and device replacement loop",
        "domain": "Member support",
        "platforms": "CRM, Inventory, Support macros",
        "owner": "Member Experience",
        "stage": "Post purchase support",
        "base_members": 15300,
        "base_leakage": 58000,
        "base_hours": 260,
        "complexity": 6,
        "confidence": 72,
    },
    {
        "process_id": "RET-005",
        "process_name": "Returns, refunds, and restocking",
        "domain": "Reverse logistics",
        "platforms": "Commerce, CRM, NetSuite",
        "owner": "Operations Product",
        "stage": "Returns",
        "base_members": 9800,
        "base_leakage": 67000,
        "base_hours": 210,
        "complexity": 6,
        "confidence": 70,
    },
    {
        "process_id": "FIN-006",
        "process_name": "Revenue recognition and close support",
        "domain": "Finance systems",
        "platforms": "NetSuite, Billing, Warehouse",
        "owner": "Finance Systems",
        "stage": "Month end close",
        "base_members": 7200,
        "base_leakage": 74000,
        "base_hours": 340,
        "complexity": 8,
        "confidence": 66,
    },
    {
        "process_id": "CRM-007",
        "process_name": "Case routing and entitlement context",
        "domain": "Member support",
        "platforms": "Salesforce, CRM, Knowledge base",
        "owner": "Support Systems",
        "stage": "Issue resolution",
        "base_members": 22100,
        "base_leakage": 36000,
        "base_hours": 290,
        "complexity": 5,
        "confidence": 80,
    },
    {
        "process_id": "INT-008",
        "process_name": "NetSuite and CRM account synchronization",
        "domain": "Integration reliability",
        "platforms": "NetSuite, Salesforce, iPaaS",
        "owner": "Business Systems",
        "stage": "Record synchronization",
        "base_members": 11800,
        "base_leakage": 69000,
        "base_hours": 330,
        "complexity": 8,
        "confidence": 63,
    },
    {
        "process_id": "INV-009",
        "process_name": "Inventory availability and preorder controls",
        "domain": "Supply chain",
        "platforms": "Inventory, Commerce, 3PL portal",
        "owner": "Supply Chain",
        "stage": "Availability promise",
        "base_members": 17500,
        "base_leakage": 76000,
        "base_hours": 240,
        "complexity": 7,
        "confidence": 68,
    },
    {
        "process_id": "LOC-010",
        "process_name": "International tax, duty, and address validation",
        "domain": "International commerce",
        "platforms": "Checkout, Tax engine, Carrier APIs",
        "owner": "International Ops",
        "stage": "Checkout",
        "base_members": 12600,
        "base_leakage": 51000,
        "base_hours": 190,
        "complexity": 7,
        "confidence": 64,
    },
    {
        "process_id": "DAT-011",
        "process_name": "Amplitude and Sigma metric readiness",
        "domain": "Analytics enablement",
        "platforms": "Amplitude, Sigma, Warehouse",
        "owner": "Product Analytics",
        "stage": "Measurement",
        "base_members": 8400,
        "base_leakage": 33000,
        "base_hours": 210,
        "complexity": 5,
        "confidence": 61,
    },
    {
        "process_id": "VND-012",
        "process_name": "3PL vendor SLA governance",
        "domain": "Vendor operations",
        "platforms": "3PL portal, OMS, Scorecards",
        "owner": "Logistics Vendor Mgmt",
        "stage": "Vendor performance",
        "base_members": 14200,
        "base_leakage": 47000,
        "base_hours": 230,
        "complexity": 6,
        "confidence": 73,
    },
    {
        "process_id": "AI-013",
        "process_name": "AI assisted process documentation",
        "domain": "Product operations",
        "platforms": "Docs, Workflow builder, Jira",
        "owner": "Product Ops",
        "stage": "Delivery acceleration",
        "base_members": 6200,
        "base_leakage": 22000,
        "base_hours": 360,
        "complexity": 4,
        "confidence": 76,
    },
    {
        "process_id": "SUB-014",
        "process_name": "Membership pause, cancel, and winback",
        "domain": "Subscription lifecycle",
        "platforms": "Commerce, Billing, CRM",
        "owner": "Lifecycle Product",
        "stage": "Save and winback",
        "base_members": 19400,
        "base_leakage": 88000,
        "base_hours": 250,
        "complexity": 6,
        "confidence": 71,
    },
]

INITIATIVE_COPY = {
    "SUB-001": (
        "Activation instrumentation and trial handoff redesign",
        "Reduce avoidable trial fallout by connecting checkout state, payment authorization, onboarding events, and lifecycle messaging into one measured handoff.",
        "Increase trial to paid conversion and expose the exact handoff step that needs product or operations follow up.",
    ),
    "SUB-002": (
        "Payment recovery command center",
        "Sequence retry logic, dunning copy, CRM visibility, and finance reporting so failed payments are recovered faster with fewer support escalations.",
        "Improve retained recurring revenue while reducing manual payment investigation work.",
    ),
    "ORD-003": (
        "Shipping promise reliability layer",
        "Reconcile commerce promise dates, fulfillment cutoffs, carrier scans, and support visibility before members ask for order status help.",
        "Raise delivery promise reliability and reduce avoidable order where is my shipment contacts.",
    ),
    "RMA-004": (
        "Device replacement eligibility workflow",
        "Create a guided entitlement, warranty, inventory, and shipment decision path for support and operations teams.",
        "Shorten replacement cycle time while preserving finance and inventory controls.",
    ),
    "RET-005": (
        "Returns and refund control plane",
        "Connect return authorization, restocking outcome, refund timing, and support status into a traceable process.",
        "Reduce refund delays and close the loop between reverse logistics and finance.",
    ),
    "FIN-006": (
        "Subscription close reconciliation pack",
        "Produce close-ready exception queues that tie billing, commerce, NetSuite revenue recognition, and data warehouse totals.",
        "Reduce close friction and make finance exceptions product-actionable.",
    ),
    "CRM-007": (
        "Member context service for support routing",
        "Surface entitlement, order, subscription, device, and recent event context inside case routing.",
        "Improve first contact resolution and reduce internal case transfers.",
    ),
    "INT-008": (
        "NetSuite and CRM sync reliability controls",
        "Add event lineage, replay queues, and error classification for account, order, refund, and subscription sync failures.",
        "Improve integration reliability and give product, finance, and support the same exception source of truth.",
    ),
    "INV-009": (
        "Availability promise and preorder governance",
        "Connect sellable inventory, preorder rules, allocations, and exception approvals before checkout promises are exposed.",
        "Prevent oversell risk and give operations a defensible launch readiness signal.",
    ),
    "LOC-010": (
        "International checkout exception reducer",
        "Prioritize address, tax, duty, and carrier exception fixes across high-friction markets.",
        "Reduce checkout fallout and post purchase delivery issues in international flows.",
    ),
    "DAT-011": (
        "Analytics readiness and metric contract pack",
        "Create event contracts, QA checks, and Sigma-ready definitions for the business systems roadmap.",
        "Make process improvements measurable before engineering commits to delivery.",
    ),
    "VND-012": (
        "3PL SLA scorecard and escalation workflow",
        "Tie vendor performance events to member impact, SLA credit evidence, and operational follow up.",
        "Improve vendor accountability and focus reviews on the member-impacting misses.",
    ),
    "AI-013": (
        "AI prototype and process documentation loop",
        "Use AI tools to turn process interviews, exception examples, and data contracts into reviewed PRD drafts and workflow prototypes.",
        "Accelerate discovery without skipping human review, data validation, or compliance checks.",
    ),
    "SUB-014": (
        "Pause, cancel, and winback systems redesign",
        "Connect cancellation reason capture, eligibility rules, save offers, and downstream billing actions.",
        "Reduce preventable churn while improving member transparency.",
    ),
}

SOURCE_SYSTEMS = [
    ("commerce_checkout", "Checkout and order capture", "Commerce Product", "checkout_id, order_id, member_id"),
    ("billing_subscription", "Subscription billing and payment state", "Finance Systems", "subscription_id, invoice_id, payment_status"),
    ("netsuite_finance", "Revenue recognition, refunds, and close", "Finance Systems", "journal_id, refund_id, item_id"),
    ("salesforce_crm", "Cases, entitlements, and account records", "Support Systems", "case_id, account_id, entitlement_id"),
    ("oms_fulfillment", "Order routing, pick status, shipment promises", "Fulfillment Ops", "order_id, warehouse_id, carrier_id"),
    ("carrier_events", "Carrier scans and delivery milestones", "Logistics Vendor Mgmt", "tracking_id, scan_code, delivery_date"),
    ("amplitude_events", "Product funnel and member behavior telemetry", "Product Analytics", "event_name, member_id, device_id"),
    ("sigma_marts", "Curated reporting and operating marts", "Product Analytics", "metric_id, process_id, report_date"),
]


def write_csv(path, fieldnames, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def clamp(value, low, high):
    return max(low, min(high, value))


def pct(value):
    return round(value, 2)


def generate_weekly_metrics():
    rows = []
    start = date(2026, 1, 5)
    for week in range(16):
        week_start = start + timedelta(days=week * 7)
        for process in PROCESSES:
            seasonal = math.sin((week + process["complexity"]) / 3) * 0.07
            noise = random.uniform(-0.05, 0.05)
            reliability = clamp(96 - process["complexity"] * 3.7 + seasonal * 10 + random.uniform(-3.0, 2.5), 58, 99)
            data_confidence = clamp(process["confidence"] + random.uniform(-6, 5) - process["complexity"] * 0.6, 46, 95)
            sla_miss_rate = clamp((100 - reliability) / 100 + random.uniform(-0.015, 0.025), 0.01, 0.32)
            defect_rate = clamp((100 - data_confidence) / 210 + process["complexity"] / 260 + random.uniform(-0.012, 0.018), 0.008, 0.22)
            affected_members = int(process["base_members"] * (0.74 + week * 0.012 + noise))
            manual_hours = int(process["base_hours"] * (0.85 + process["complexity"] / 22 + random.uniform(-0.08, 0.1)))
            revenue_leakage = int(process["base_leakage"] * (0.78 + sla_miss_rate * 1.7 + defect_rate * 1.1 + random.uniform(-0.08, 0.12)))
            support_contacts = int(affected_members * (0.018 + sla_miss_rate * 0.16 + defect_rate * 0.09))
            exception_count = int(30 + process["complexity"] * 12 + support_contacts * 0.08 + random.uniform(-8, 12))
            rows.append(
                {
                    "week_start": week_start.isoformat(),
                    "process_id": process["process_id"],
                    "affected_members": affected_members,
                    "manual_hours": manual_hours,
                    "support_contacts": support_contacts,
                    "exception_count": exception_count,
                    "revenue_leakage": revenue_leakage,
                    "sla_miss_rate": pct(sla_miss_rate),
                    "defect_rate": pct(defect_rate),
                    "reliability_score": pct(reliability),
                    "data_confidence": pct(data_confidence),
                }
            )
    return rows


def generate_system_events(metric_rows):
    rows = []
    event_types = [
        "integration_error",
        "manual_workaround",
        "member_escalation",
        "finance_exception",
        "vendor_sla_miss",
        "metric_qa_failure",
        "stakeholder_request",
    ]
    source_by_process = {
        "SUB": ["commerce_checkout", "billing_subscription", "amplitude_events"],
        "ORD": ["oms_fulfillment", "carrier_events", "salesforce_crm"],
        "RMA": ["salesforce_crm", "oms_fulfillment", "netsuite_finance"],
        "RET": ["netsuite_finance", "salesforce_crm", "carrier_events"],
        "FIN": ["netsuite_finance", "billing_subscription", "sigma_marts"],
        "CRM": ["salesforce_crm", "billing_subscription", "commerce_checkout"],
        "INT": ["netsuite_finance", "salesforce_crm", "sigma_marts"],
        "INV": ["oms_fulfillment", "commerce_checkout", "carrier_events"],
        "LOC": ["commerce_checkout", "carrier_events", "netsuite_finance"],
        "DAT": ["amplitude_events", "sigma_marts", "commerce_checkout"],
        "VND": ["carrier_events", "oms_fulfillment", "sigma_marts"],
        "AI": ["sigma_marts", "salesforce_crm", "amplitude_events"],
    }
    event_id = 1
    sampled = random.sample(metric_rows, 190)
    for metric in sampled:
        prefix = metric["process_id"].split("-")[0]
        event_type = random.choice(event_types)
        severity_seed = float(metric["sla_miss_rate"]) + float(metric["defect_rate"])
        if severity_seed > 0.25:
            severity = "High"
        elif severity_seed > 0.17:
            severity = "Medium"
        else:
            severity = random.choice(["Low", "Medium"])
        impact = int(float(metric["revenue_leakage"]) * random.uniform(0.12, 0.48) + int(metric["manual_hours"]) * random.uniform(75, 140))
        rows.append(
            {
                "event_id": f"EV{event_id:04d}",
                "event_date": metric["week_start"],
                "process_id": metric["process_id"],
                "source_system": random.choice(source_by_process[prefix]),
                "event_type": event_type,
                "severity": severity,
                "estimated_impact": impact,
                "owner_response": random.choice(["Backlog candidate", "Needs discovery", "Control gap", "Vendor follow up", "Instrument first"]),
            }
        )
        event_id += 1
    return rows


def summarize(metric_rows, event_rows):
    by_process = defaultdict(list)
    events = defaultdict(list)
    for row in metric_rows:
        by_process[row["process_id"]].append(row)
    for row in event_rows:
        events[row["process_id"]].append(row)

    process_lookup = {p["process_id"]: p for p in PROCESSES}
    summaries = []
    roadmap = []
    prd_cards = []
    controls = []

    for process_id, rows in by_process.items():
        process = process_lookup[process_id]
        weeks = len(rows)
        affected = sum(int(r["affected_members"]) for r in rows)
        manual_hours = sum(int(r["manual_hours"]) for r in rows)
        support_contacts = sum(int(r["support_contacts"]) for r in rows)
        exceptions = sum(int(r["exception_count"]) for r in rows)
        leakage = sum(int(r["revenue_leakage"]) for r in rows)
        reliability = sum(float(r["reliability_score"]) for r in rows) / weeks
        confidence = sum(float(r["data_confidence"]) for r in rows) / weeks
        sla_miss_rate = sum(float(r["sla_miss_rate"]) for r in rows) / weeks
        defect_rate = sum(float(r["defect_rate"]) for r in rows) / weeks
        event_impact = sum(int(e["estimated_impact"]) for e in events[process_id])
        high_events = sum(1 for e in events[process_id] if e["severity"] == "High")
        member_impact_score = clamp(affected / 4200 + support_contacts / 95 + high_events * 4, 0, 100)
        efficiency_score = clamp(manual_hours / 75 + exceptions / 34, 0, 100)
        revenue_score = clamp((leakage + event_impact) / 26000, 0, 100)
        reliability_risk = clamp(100 - reliability + sla_miss_rate * 180, 0, 100)
        confidence_penalty = clamp(100 - confidence + defect_rate * 120, 0, 100)
        value_score = (
            member_impact_score * 0.28
            + efficiency_score * 0.24
            + revenue_score * 0.22
            + reliability_risk * 0.15
            + confidence_penalty * 0.11
        )
        effort = process["complexity"] * 2 + (9 if process["domain"] in ["Finance systems", "Integration reliability"] else 4)
        dependency_complexity = clamp(process["complexity"] * 10 + len(process["platforms"].split(",")) * 5, 20, 95)
        confidence_factor = clamp(confidence / 100, 0.45, 0.95)
        roadmap_score = value_score * confidence_factor * 1.18 - effort * 0.84 - dependency_complexity * 0.06
        initiative, problem, outcome = INITIATIVE_COPY[process_id]
        tier = "Now" if roadmap_score >= 42 else "Next" if roadmap_score >= 32 else "Later"

        summaries.append(
            {
                "process_id": process_id,
                "process_name": process["process_name"],
                "domain": process["domain"],
                "owner": process["owner"],
                "platforms": process["platforms"],
                "affected_members": affected,
                "manual_hours": manual_hours,
                "support_contacts": support_contacts,
                "exception_count": exceptions,
                "revenue_leakage": leakage,
                "event_impact": event_impact,
                "avg_reliability": round(reliability, 1),
                "avg_data_confidence": round(confidence, 1),
                "avg_sla_miss_rate": round(sla_miss_rate, 3),
                "avg_defect_rate": round(defect_rate, 3),
                "value_score": round(value_score, 1),
                "roadmap_score": round(roadmap_score, 1),
                "tier": tier,
            }
        )

        roadmap.append(
            {
                "initiative_id": f"RM-{process_id}",
                "process_id": process_id,
                "initiative": initiative,
                "problem": problem,
                "expected_outcome": outcome,
                "domain": process["domain"],
                "owner": process["owner"],
                "platforms": process["platforms"],
                "member_impact_score": round(member_impact_score, 1),
                "efficiency_score": round(efficiency_score, 1),
                "revenue_score": round(revenue_score, 1),
                "reliability_risk": round(reliability_risk, 1),
                "data_confidence": round(confidence, 1),
                "effort_points": effort,
                "dependency_complexity": dependency_complexity,
                "roadmap_score": round(roadmap_score, 1),
                "tier": tier,
                "first_success_metric": success_metric(process_id),
            }
        )

        controls.append(
            {
                "control_id": f"CTRL-{process_id}",
                "process_id": process_id,
                "control_name": control_name(process_id),
                "source_systems": process["platforms"],
                "test_type": random.choice(["Freshness", "Completeness", "Reconciliation", "Lineage", "Duplicate detection"]),
                "risk_addressed": random.choice(
                    [
                        "Leadership metric drift",
                        "Finance exception leakage",
                        "Member support blind spot",
                        "Vendor SLA dispute",
                        "Roadmap confidence gap",
                    ]
                ),
                "control_status": "Needs owner" if confidence < 68 else "Ready to automate" if confidence > 76 else "Manual review",
                "priority": tier,
            }
        )

    ranked = sorted(roadmap, key=lambda r: r["roadmap_score"], reverse=True)
    for rank, row in enumerate(ranked, start=1):
        row["rank"] = rank
        if rank <= 8:
            prd_cards.append(make_prd_card(row, rank))

    return sorted(summaries, key=lambda r: r["roadmap_score"], reverse=True), ranked, prd_cards, controls


def success_metric(process_id):
    metrics = {
        "SUB-001": "Trial to paid conversion lift with event coverage above 95%",
        "SUB-002": "Recovered payment dollars and support contacts per failed invoice",
        "ORD-003": "Ship promise accuracy and order status contact rate",
        "RMA-004": "Replacement cycle time and first contact resolution",
        "RET-005": "Refund SLA adherence and unmatched return exceptions",
        "FIN-006": "Close exception count and revenue reconciliation variance",
        "CRM-007": "First contact resolution and case transfer rate",
        "INT-008": "Sync failure age, replay success rate, and duplicate record rate",
        "INV-009": "Oversell exceptions and preorder promise accuracy",
        "LOC-010": "International checkout fallout and delivery exception rate",
        "DAT-011": "Certified metric coverage and QA failure rate",
        "VND-012": "Vendor SLA misses with evidence packet completion",
        "AI-013": "Discovery cycle time and reviewed artifact acceptance rate",
        "SUB-014": "Preventable churn and save offer rule accuracy",
    }
    return metrics[process_id]


def control_name(process_id):
    names = {
        "SUB-001": "Activation event contract and checkout handoff audit",
        "SUB-002": "Payment retry outcome reconciliation",
        "ORD-003": "Promise date versus carrier milestone monitor",
        "RMA-004": "Replacement entitlement and inventory match check",
        "RET-005": "Return authorization to refund reconciliation",
        "FIN-006": "Billing to NetSuite close variance control",
        "CRM-007": "Case routing context completeness check",
        "INT-008": "Integration replay and duplicate account control",
        "INV-009": "Sellable inventory and preorder rule validation",
        "LOC-010": "Tax, duty, and address validation exception audit",
        "DAT-011": "Amplitude to Sigma metric lineage check",
        "VND-012": "3PL SLA evidence completeness check",
        "AI-013": "AI-generated artifact review gate",
        "SUB-014": "Cancel reason and save offer outcome audit",
    }
    return names[process_id]


def make_prd_card(row, rank):
    return {
        "prd_id": f"PRD-{rank:02d}",
        "initiative": row["initiative"],
        "process_id": row["process_id"],
        "problem_statement": row["problem"],
        "hypothesis": f"If the team delivers {row['initiative'].lower()}, then {row['expected_outcome'].lower()}",
        "primary_metric": row["first_success_metric"],
        "non_goals": "Do not replace the source system of record or bypass finance, support, and operations controls.",
        "requirements": "Instrument the process, expose exception ownership, define replay or remediation logic, publish Sigma-ready definitions, and create a rollout readout.",
        "dependencies": row["platforms"],
        "risks": "Cross-system ownership, source data latency, vendor response time, and stakeholder pressure for one-off fixes.",
        "rollout_plan": "Pilot on one segment for two weekly operating reviews, validate metrics, then expand by process tier.",
        "rank": rank,
    }


def build_quality_checks(metric_rows, process_summary):
    checks = []
    summary_by_process = {r["process_id"]: r for r in process_summary}
    for idx, (system, description, owner, keys) in enumerate(SOURCE_SYSTEMS, start=1):
        matched = [r for r in process_summary if system.split("_")[0] in r["platforms"].lower() or system in ["sigma_marts", "amplitude_events"]]
        confidence = sum(r["avg_data_confidence"] for r in matched) / len(matched) if matched else 72
        fail_rate = clamp((100 - confidence) / 420 + random.uniform(0.012, 0.045), 0.01, 0.18)
        status = "Red" if fail_rate > 0.12 else "Yellow" if fail_rate > 0.105 else "Green"
        checks.append(
            {
                "check_id": f"DQ-{idx:02d}",
                "source_system": system,
                "description": description,
                "owner": owner,
                "critical_keys": keys,
                "records_tested": random.randint(18000, 94000),
                "fail_rate": round(fail_rate, 3),
                "status": status,
                "recommended_fix": random.choice(
                    [
                        "Define event contract and block uncertified fields from leadership metrics",
                        "Add reconciliation query to weekly operating review",
                        "Create exception owner and aging threshold",
                        "Automate freshness monitor before roadmap readout",
                        "Backfill missing lineage before launch decision",
                    ]
                ),
            }
        )
    return checks


def write_docs(summary, roadmap, prd_cards, controls, quality_checks):
    top = roadmap[0]
    executive = f"""# Executive Findings

## What I Analyzed

I joined synthetic process, weekly operating, event, roadmap, PRD, and control data for a wearable subscription business systems product workflow.

## Findings

- The top roadmap candidate is {top['initiative']} with a roadmap score of {top['roadmap_score']}.
- The strongest pressure signal combines member impact, manual operating work, revenue leakage, and integration reliability risk.
- The artifact favors sequenced product decisions over a generic reporting surface. Each recommendation has a success metric, dependency map, and control path.

## Recommendation

Start with the Now tier, instrument the success metric before build, and keep finance, support, fulfillment, analytics, and vendor owners aligned through the control queue.
"""
    (ANALYSIS / "executive_findings.md").write_text(executive)

    plan = """# Analysis Plan

1. Define the business processes that cut across subscription, commerce, logistics, support, finance, analytics, and vendor operations.
2. Generate weekly operating metrics for member impact, manual work, support contacts, revenue leakage, reliability, and data confidence.
3. Generate exception events that represent integration errors, finance exceptions, vendor SLA misses, metric QA failures, and stakeholder requests.
4. Score each process with a transparent prioritization model that combines value, reliability risk, data confidence, effort, and dependency complexity.
5. Convert the highest scoring work into roadmap candidates, PRD cards, data controls, and stakeholder-ready operating recommendations.
"""
    (ANALYSIS / "analysis_plan.md").write_text(plan)

    methodology = """# Methodology

The data is deterministic synthetic data. It is modeled on common operating structures in wearable subscription commerce: checkout, billing, fulfillment, carrier tracking, CRM support, NetSuite finance, Salesforce account context, Amplitude product events, and Sigma reporting marts.

The prioritization model is rules based. It combines member impact, manual effort, revenue leakage, exception impact, reliability risk, data confidence, implementation effort, and dependency complexity. A rules-based model is used because this artifact is meant to demonstrate product judgment, roadmap sequencing, and stakeholder tradeoffs rather than black-box prediction.

All generated outputs can be recreated by running `python3 scripts/score_operating_data.py`.
"""
    (ANALYSIS / "methodology.md").write_text(methodology)

    sql = """-- SQL-style checks mirror the synthetic CSV outputs in this public portfolio artifact.
-- They are written as portable validation examples for a warehouse, Sigma dataset, or BI certification workflow.

-- 1. Confirm roadmap candidates have a measurable success metric.
select initiative_id, initiative
from roadmap_candidates
where first_success_metric is null or trim(first_success_metric) = '';

-- 2. Find processes where data confidence is too low for launch readout.
select process_id, process_name, avg_data_confidence, roadmap_score
from process_health
where avg_data_confidence < 70
order by roadmap_score desc;

-- 3. Identify source systems with high validation failure rates.
select source_system, owner, fail_rate, recommended_fix
from data_quality_checks
where status in ('Red', 'Yellow')
order by fail_rate desc;

-- 4. Reconcile member-impacting events to process ownership.
select e.process_id, p.owner, count(*) as event_count, sum(e.estimated_impact) as estimated_impact
from system_events e
join processes p on p.process_id = e.process_id
group by e.process_id, p.owner
order by estimated_impact desc;

-- 5. Keep PRD cards traceable to roadmap ranking.
select prd_id, process_id, initiative, primary_metric, rank
from prd_cards
order by rank;
"""
    (ANALYSIS / "sql_checks.sql").write_text(sql)

    status = """# Status

- Status: upgraded through the Portfolio Artifact Upgrade Workflow.
- Safe to link as a product manager, business systems, and process intelligence portfolio artifact after changes are pushed.
- README uses company-domain language and avoids the target company name.
"""
    (ROOT / "STATUS.md").write_text(status)

    data_readme = """# Data README

All datasets are deterministic synthetic data for a public portfolio artifact. They do not represent real member, subscription, order, support, finance, vendor, NetSuite, Salesforce, Amplitude, Sigma, logistics, or company performance data.

The synthetic data is modeled on common structures in wearable subscription commerce:

- Subscription lifecycle processes, including activation, failed payment recovery, pause, cancel, and winback.
- Physical product logistics, including order orchestration, shipment promises, replacement devices, returns, inventory, and vendor SLAs.
- Business systems, including CRM case routing, NetSuite finance close, Salesforce account context, integration sync, Amplitude events, and Sigma reporting marts.
- Operating signals, including support contacts, manual hours, exception counts, revenue leakage, reliability, data confidence, and validation failures.

Run `python3 scripts/score_operating_data.py` to regenerate the CSVs and analysis outputs.
"""
    (DATA / "README.md").write_text(data_readme)

    dictionary = """# Data Dictionary

## data/processes.csv
Business process metadata, owner, domain, stage, platform touchpoints, and base synthetic assumptions.

## data/weekly_process_metrics.csv
Weekly synthetic operating metrics by process, including affected members, manual hours, support contacts, exception count, revenue leakage, SLA miss rate, defect rate, reliability score, and data confidence.

## data/system_events.csv
Synthetic event, exception, QA, vendor, and stakeholder signals tied to process and source system.

## data/roadmap_candidates.csv
Product roadmap candidates with problem statement, expected outcome, scores, owner, platform dependencies, tier, and success metric.

## data/prd_cards.csv
PRD-ready requirement cards for the highest priority initiatives.

## data/data_quality_checks.csv
Source-system validation checks for metric readiness and operating controls.

## analysis/outputs/process_health.csv
Aggregated process-level health and prioritization inputs.

## analysis/outputs/app_payload.json
JSON payload used by the static interface.
"""
    (ROOT / "data_dictionary.md").write_text(dictionary)


def main():
    DATA.mkdir(exist_ok=True)
    OUTPUTS.mkdir(parents=True, exist_ok=True)

    process_rows = [
        {k: v for k, v in process.items() if k not in {"base_members", "base_leakage", "base_hours", "complexity", "confidence"}}
        for process in PROCESSES
    ]
    metric_rows = generate_weekly_metrics()
    event_rows = generate_system_events(metric_rows)
    process_summary, roadmap, prd_cards, controls = summarize(metric_rows, event_rows)
    quality_checks = build_quality_checks(metric_rows, process_summary)

    write_csv(DATA / "processes.csv", list(process_rows[0].keys()), process_rows)
    write_csv(DATA / "weekly_process_metrics.csv", list(metric_rows[0].keys()), metric_rows)
    write_csv(DATA / "system_events.csv", list(event_rows[0].keys()), event_rows)
    write_csv(DATA / "roadmap_candidates.csv", list(roadmap[0].keys()), roadmap)
    write_csv(DATA / "prd_cards.csv", list(prd_cards[0].keys()), prd_cards)
    write_csv(DATA / "data_quality_checks.csv", list(quality_checks[0].keys()), quality_checks)
    write_csv(DATA / "source_systems.csv", ["source_system", "description", "owner", "critical_keys"], [
        {
            "source_system": system,
            "description": description,
            "owner": owner,
            "critical_keys": keys,
        }
        for system, description, owner, keys in SOURCE_SYSTEMS
    ])

    write_csv(OUTPUTS / "process_health.csv", list(process_summary[0].keys()), process_summary)
    write_csv(OUTPUTS / "roadmap_queue.csv", list(roadmap[0].keys()), roadmap)
    write_csv(OUTPUTS / "prd_cards.csv", list(prd_cards[0].keys()), prd_cards)
    write_csv(OUTPUTS / "system_control_queue.csv", list(controls[0].keys()), controls)
    write_csv(OUTPUTS / "data_quality_checks.csv", list(quality_checks[0].keys()), quality_checks)

    summary = {
        "process_count": len(process_rows),
        "weekly_metric_rows": len(metric_rows),
        "system_event_rows": len(event_rows),
        "roadmap_candidate_count": len(roadmap),
        "top_initiative": roadmap[0]["initiative"],
        "top_score": roadmap[0]["roadmap_score"],
        "now_tier_count": sum(1 for row in roadmap if row["tier"] == "Now"),
        "total_manual_hours": sum(int(row["manual_hours"]) for row in process_summary),
        "total_revenue_leakage": sum(int(row["revenue_leakage"]) for row in process_summary),
        "avg_data_confidence": round(sum(float(row["avg_data_confidence"]) for row in process_summary) / len(process_summary), 1),
    }
    (OUTPUTS / "summary.json").write_text(json.dumps(summary, indent=2))
    payload = {
        "summary": summary,
        "processHealth": process_summary,
        "roadmap": roadmap,
        "prdCards": prd_cards,
        "controls": controls,
        "qualityChecks": quality_checks,
    }
    (OUTPUTS / "app_payload.json").write_text(json.dumps(payload, indent=2))
    write_docs(process_summary, roadmap, prd_cards, controls, quality_checks)

    print(f"Generated {len(process_rows)} processes, {len(metric_rows)} weekly rows, {len(event_rows)} events, and {len(roadmap)} roadmap candidates.")
    print(f"Top initiative: {roadmap[0]['initiative']} ({roadmap[0]['roadmap_score']})")


if __name__ == "__main__":
    main()
