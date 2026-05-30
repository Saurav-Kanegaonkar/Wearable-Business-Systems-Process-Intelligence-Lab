-- SQL-style checks mirror the synthetic CSV outputs in this public portfolio artifact.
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
