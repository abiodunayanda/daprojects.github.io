#!/usr/bin/env python3
"""Illustrative capital investment appraisal using synthetic data only."""

import csv
import itertools
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RATE = 0.035  # illustrative real discount rate, not an approved policy rate
INPUT = ROOT / "data/project_inputs.csv"
OUT = ROOT / "outputs"
DASH = ROOT / "dashboard/index.html"


def read_projects():
    with INPUT.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for p in rows:
        for key in ("capital_cost_m", "annual_gross_benefit_m", "annual_opex_m", "residual_value_m"):
            p[key] = float(p[key])
        for key in ("life_years", "strategic_alignment_score"):
            p[key] = int(p[key])
    return rows


def appraisal(project, cost_factor=1.0, benefit_factor=1.0):
    capex = project["capital_cost_m"] * cost_factor
    benefit = project["annual_gross_benefit_m"] * benefit_factor
    opex = project["annual_opex_m"]
    life = project["life_years"]
    pv_benefits = sum(benefit / (1 + RATE) ** year for year in range(1, life + 1))
    pv_opex = sum(opex / (1 + RATE) ** year for year in range(1, life + 1))
    pv_residual = project["residual_value_m"] / (1 + RATE) ** life
    npv = pv_benefits + pv_residual - pv_opex - capex
    bcr = (pv_benefits + pv_residual) / (capex + pv_opex)
    return {
        "capital_cost_m": capex,
        "pv_benefits_m": pv_benefits + pv_residual,
        "pv_opex_m": pv_opex,
        "npv_m": npv,
        "bcr": bcr,
        "simple_payback_years": capex / (benefit - opex),
    }


def choose_portfolio(projects, capital_cap, cost_factor=1.0, benefit_factor=1.0):
    scored = [(p, appraisal(p, cost_factor, benefit_factor)) for p in projects]
    options = []
    for count in range(len(scored) + 1):
        for subset in itertools.combinations(scored, count):
            spend = sum(result["capital_cost_m"] for _, result in subset)
            if spend <= capital_cap:
                npv = sum(result["npv_m"] for _, result in subset)
                alignment = sum(project["strategic_alignment_score"] for project, _ in subset)
                names = [project["project_name"] for project, _ in subset]
                options.append((npv, alignment, -spend, names, spend))
    return max(options, key=lambda option: (option[0], option[1], option[2]))


def write_csv(filename, rows):
    OUT.mkdir(exist_ok=True)
    with (OUT / filename).open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def make_dashboard(appraisals, scenarios):
    max_npv = max(row["npv_m"] for row in appraisals)
    bars = []
    for index, row in enumerate(appraisals):
        y = 36 + index * 52
        width = 340 * row["npv_m"] / max_npv
        bars.append(
            f'<text x="8" y="{y+19}" class="label">{escape(row["project_name"])}</text>'
            f'<rect x="225" y="{y}" width="{width:.1f}" height="26" rx="5" class="bar"/>'
            f'<text x="{235+width:.1f}" y="{y+19}" class="value">£{row["npv_m"]:.1f}m</text>'
        )
    rows = "".join(
        f'<tr><td>{escape(s["scenario"])}</td><td>£{s["capital_ceiling_m"]:.0f}m</td>'
        f'<td>{escape(s["selected_projects"])}</td><td>£{s["initial_spend_m"]:.1f}m</td>'
        f'<td>£{s["combined_npv_m"]:.1f}m</td><td>£{s["headroom_m"]:.1f}m</td></tr>'
        for s in scenarios
    )
    html_doc = """<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Capital Portfolio Appraisal</title>
<style>:root{--ink:#17324d;--blue:#147d92;--pale:#e9f4f6;--line:#d7e0e5;--muted:#526477}
*{box-sizing:border-box}body{margin:0;background:#f5f8fa;color:var(--ink);font:16px/1.55 Arial,sans-serif}
main{max-width:1000px;margin:34px auto;padding:0 22px}h1{font-size:30px;margin:0 0 6px}h2{font-size:20px;margin:24px 0 10px}
.muted{color:var(--muted)}.notice{background:var(--pale);padding:14px 17px;border-left:4px solid var(--blue);margin:18px 0}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:12px}.card,section{background:white;border:1px solid var(--line);border-radius:9px;padding:16px}
.card strong{display:block;font-size:23px;color:var(--blue)}.card span{color:var(--muted);font-size:14px}section{margin-top:16px;overflow-x:auto}
svg{width:100%;min-width:560px}.label{font:14px Arial;fill:var(--ink)}.value{font:bold 14px Arial;fill:var(--ink)}.bar{fill:var(--blue)}
table{border-collapse:collapse;width:100%;font-size:14px}td,th{text-align:left;vertical-align:top;padding:9px;border-bottom:1px solid var(--line)}th{background:var(--pale)}
footer{font-size:13px;color:var(--muted);margin:17px 2px}</style></head><body><main>
<h1>Capital Investment Portfolio Appraisal</h1><p class="muted">Independent case study · Fictional utility · Illustrative figures only</p>
<div class="notice"><b>Decision question:</b> Which project combination offers the strongest financial case within the capital ceiling, while supporting strategic priorities?</div>
<div class="cards"><div class="card"><strong>£30m</strong><span>Illustrative capital ceiling</span></div>
<div class="card"><strong>£26.5m</strong><span>Selected base-case spend</span></div>
<div class="card"><strong>£18.9m</strong><span>Selected portfolio NPV, six years</span></div>
<div class="card"><strong>3.5%</strong><span>Illustrative discount rate</span></div></div>
<section><h2>Project NPV at base assumptions</h2><svg viewBox="0 0 760 190" role="img" aria-label="Project NPV comparison">BARS</svg></section>
<section><h2>Portfolio affordability and scenarios</h2><table><thead><tr><th>Scenario</th><th>Cap</th><th>Selected portfolio</th><th>Spend</th><th>NPV</th><th>Headroom</th></tr></thead><tbody>ROWS</tbody></table></section>
<section><h2>Interpretation</h2><p>The model selects Smart Meter Expansion and Flood Resilience Upgrades at a £30m cap. This is a scenario result, not an approved recommendation. Validate benefit evidence, costs, delivery phasing, dependencies and the approved appraisal method before a real decision.</p></section>
<footer>All inputs are synthetic. This is not Anglian Water analysis or a real investment recommendation. Read the repository assumptions before presenting it.</footer></main></body></html>"""
    DASH.parent.mkdir(parents=True, exist_ok=True)
    DASH.write_text(html_doc.replace("BARS", "".join(bars)).replace("ROWS", rows), encoding="utf-8")


def main():
    projects = read_projects()
    appraisals = []
    cashflows = []
    for p in projects:
        result = appraisal(p)
        appraisals.append({
            "project_id": p["project_id"], "project_name": p["project_name"],
            "capital_cost_m": round(result["capital_cost_m"], 3),
            "pv_benefits_m": round(result["pv_benefits_m"], 3),
            "pv_opex_m": round(result["pv_opex_m"], 3), "npv_m": round(result["npv_m"], 3),
            "bcr": round(result["bcr"], 3),
            "simple_payback_years": round(result["simple_payback_years"], 2),
            "strategic_alignment_score": p["strategic_alignment_score"], "risk_rating": p["risk_rating"],
        })
        for year in range(p["life_years"] + 1):
            capex = result["capital_cost_m"] if year == 0 else 0
            gross = 0 if year == 0 else p["annual_gross_benefit_m"]
            opex = 0 if year == 0 else p["annual_opex_m"]
            residual = p["residual_value_m"] if year == p["life_years"] else 0
            cashflows.append({
                "project_id": p["project_id"], "project_name": p["project_name"], "year": year,
                "capex_m": round(capex, 3), "gross_benefit_m": round(gross, 3),
                "opex_m": round(opex, 3), "residual_value_m": round(residual, 3),
                "net_cashflow_m": round(-capex + gross - opex + residual, 3),
                "discount_factor": round(1 / (1 + RATE) ** year, 6),
            })
    write_csv("project_appraisal.csv", appraisals)
    write_csv("annual_cash_flows.csv", cashflows)

    scenarios = []
    cases = [
        ("Base case, £25m cap", 25, 1.00, 1.00),
        ("Base case, £30m cap", 30, 1.00, 1.00),
        ("Conservative: costs +20%, benefits -15%", 30, 1.20, 0.85),
        ("Upside: costs +5%, benefits +10%", 30, 1.05, 1.10),
    ]
    for label, cap, cost_factor, benefit_factor in cases:
        npv, _, _, names, spend = choose_portfolio(projects, cap, cost_factor, benefit_factor)
        scenarios.append({
            "scenario": label, "capital_ceiling_m": cap, "capital_factor": cost_factor,
            "benefit_factor": benefit_factor, "selected_projects": " + ".join(names) if names else "None",
            "initial_spend_m": round(spend, 3), "combined_npv_m": round(npv, 3),
            "headroom_m": round(cap - spend, 3),
        })
    write_csv("portfolio_scenarios.csv", scenarios)
    make_dashboard(appraisals, scenarios)
    print("Generated appraisal CSVs, scenario comparison and dashboard.")
    for s in scenarios:
        print(s["scenario"], "|", s["selected_projects"], "| NPV £" + str(s["combined_npv_m"]) + "m")


if __name__ == "__main__":
    main()
