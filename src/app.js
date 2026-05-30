const money = new Intl.NumberFormat("en-US", {
  style: "currency",
  currency: "USD",
  maximumFractionDigits: 0,
});

const whole = new Intl.NumberFormat("en-US", { maximumFractionDigits: 0 });

const state = {
  payload: null,
  selectedProcessId: null,
};

const els = {
  topInitiative: document.querySelector("#top-initiative"),
  nowTier: document.querySelector("#now-tier"),
  manualHours: document.querySelector("#manual-hours"),
  dataConfidence: document.querySelector("#data-confidence"),
  processList: document.querySelector("#process-list"),
  detailDomain: document.querySelector("#detail-domain"),
  detailTitle: document.querySelector("#detail-title"),
  detailTier: document.querySelector("#detail-tier"),
  detailScore: document.querySelector("#detail-score"),
  detailReliability: document.querySelector("#detail-reliability"),
  detailMembers: document.querySelector("#detail-members"),
  detailLeakage: document.querySelector("#detail-leakage"),
  detailOwner: document.querySelector("#detail-owner"),
  detailPlatforms: document.querySelector("#detail-platforms"),
  priorityTotal: document.querySelector("#priority-total"),
  priorityBars: document.querySelector("#priority-bars"),
  roadmapTable: document.querySelector("#roadmap-table"),
  prdGrid: document.querySelector("#prd-grid"),
  qualityList: document.querySelector("#quality-list"),
  controlList: document.querySelector("#control-list"),
};

function asPercent(value) {
  return `${Number(value).toFixed(1)}%`;
}

function renderSummary(summary) {
  els.topInitiative.textContent = summary.top_initiative;
  els.nowTier.textContent = summary.now_tier_count;
  els.manualHours.textContent = whole.format(summary.total_manual_hours);
  els.dataConfidence.textContent = asPercent(summary.avg_data_confidence);
}

function processButton(process) {
  const button = document.createElement("button");
  button.type = "button";
  button.className = "process-button";
  button.dataset.active = process.process_id === state.selectedProcessId;
  button.innerHTML = `
    <span>
      <b>${process.process_name}</b>
      <small>${process.domain} | ${process.owner}</small>
    </span>
    <strong>${Number(process.roadmap_score).toFixed(1)}</strong>
  `;
  button.addEventListener("click", () => {
    state.selectedProcessId = process.process_id;
    renderProcessList();
    renderDetail(process);
  });
  return button;
}

function renderProcessList() {
  els.processList.innerHTML = "";
  state.payload.processHealth.forEach((process) => {
    els.processList.append(processButton(process));
  });
}

function renderDetail(process) {
  els.detailDomain.textContent = process.domain;
  els.detailTitle.textContent = process.process_name;
  els.detailTier.textContent = process.tier;
  els.detailTier.dataset.tier = process.tier;
  els.detailScore.textContent = Number(process.roadmap_score).toFixed(1);
  els.detailReliability.textContent = asPercent(process.avg_reliability);
  els.detailMembers.textContent = whole.format(process.affected_members);
  els.detailLeakage.textContent = money.format(process.revenue_leakage);
  els.detailOwner.textContent = process.owner;
  els.detailPlatforms.textContent = process.platforms;
  els.priorityTotal.textContent = Number(process.value_score).toFixed(1);

  const bars = [
    ["Members", process.affected_members / 5200, "teal"],
    ["Manual work", process.manual_hours / 95, "amber"],
    ["Revenue", process.revenue_leakage / 36000, "coral"],
    ["Data risk", 100 - process.avg_data_confidence, "blue"],
  ];

  els.priorityBars.innerHTML = bars
    .map(([label, value, tone]) => {
      const width = Math.max(8, Math.min(100, value));
      return `
        <div class="bar-row">
          <span>${label}</span>
          <div class="bar-track"><i class="${tone}" style="width:${width}%"></i></div>
        </div>
      `;
    })
    .join("");
}

function renderRoadmap(rows) {
  els.roadmapTable.innerHTML = rows
    .slice(0, 10)
    .map(
      (row) => `
      <tr>
        <td>${row.rank}</td>
        <td>
          <strong>${row.initiative}</strong>
          <span>${row.problem}</span>
        </td>
        <td>${row.owner}</td>
        <td><mark data-tier="${row.tier}">${row.tier}</mark></td>
        <td>${Number(row.roadmap_score).toFixed(1)}</td>
        <td>${row.first_success_metric}</td>
      </tr>
    `
    )
    .join("");
}

function renderPrdCards(cards) {
  els.prdGrid.innerHTML = cards
    .slice(0, 6)
    .map(
      (card) => `
      <article class="prd-card">
        <div>
          <span>${card.prd_id}</span>
          <strong>${card.initiative}</strong>
        </div>
        <p>${card.problem_statement}</p>
        <dl>
          <dt>Metric</dt>
          <dd>${card.primary_metric}</dd>
          <dt>Dependencies</dt>
          <dd>${card.dependencies}</dd>
          <dt>Rollout</dt>
          <dd>${card.rollout_plan}</dd>
        </dl>
      </article>
    `
    )
    .join("");
}

function renderQuality(checks) {
  els.qualityList.innerHTML = checks
    .map(
      (check) => `
      <article class="quality-item">
        <div>
          <strong>${check.source_system}</strong>
          <span>${check.owner}</span>
        </div>
        <mark data-status="${check.status}">${check.status}</mark>
        <p>${check.recommended_fix}</p>
      </article>
    `
    )
    .join("");
}

function renderControls(controls) {
  els.controlList.innerHTML = controls
    .slice(0, 8)
    .map(
      (control) => `
      <article class="control-item">
        <span>${control.process_id}</span>
        <strong>${control.control_name}</strong>
        <p>${control.risk_addressed} | ${control.control_status}</p>
      </article>
    `
    )
    .join("");
}

async function init() {
  const response = await fetch("analysis/outputs/app_payload.json");
  const payload = await response.json();
  state.payload = payload;
  state.selectedProcessId = payload.processHealth[0].process_id;
  renderSummary(payload.summary);
  renderProcessList();
  renderDetail(payload.processHealth[0]);
  renderRoadmap(payload.roadmap);
  renderPrdCards(payload.prdCards);
  renderQuality(payload.qualityChecks);
  renderControls(payload.controls);
}

init();
