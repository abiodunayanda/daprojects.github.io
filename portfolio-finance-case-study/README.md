# Capital investment portfolio appraisal case study

**Independent portfolio project | Synthetic data | Not Anglian Water work**

This case study demonstrates how I would compare capital proposals, model affordability, test assumptions and brief decision-makers. The example uses a fictional water utility, Fenland Water Services. Project names, figures, benefits, scores and recommendations are invented for demonstration.

## Business question

With an illustrative £25m or £30m capital ceiling, which combination of projects offers the strongest financial case while supporting resilience and operational improvement?

## Included

- Three project proposals with capital costs, annual benefits and costs, appraisal life, residual value, strategic alignment and risk labels.
- A reproducible Python model using discounted cash flow, NPV, benefit-cost ratio, simple payback and portfolio affordability.
- Base, conservative and upside scenarios.
- CSV outputs for appraisal, cash flows and portfolio options.
- A small HTML dashboard and a senior decision brief with governance questions.

## Headline result

Under base assumptions and a £30m initial capital ceiling, the model selects **Smart Meter Expansion + Flood Resilience Upgrades**. The pair costs £26.5m and has a modelled six-year NPV of about £18.9m. At a £25m ceiling the model selects **Flood Resilience Upgrades + Leakage Reduction Programme**, with £24m spend and approximately £17.2m NPV. The preferred mix changes with the budget constraint.

These are fictional calculations, not a forecast, approved business case or Anglian Water recommendation.

## Run the model

Requires Python 3.10+ and the standard library only:

```bash
python analysis/portfolio_model.py
```

## GitHub presentation

Describe this as an independent case study using synthetic data. In an interview, explain the assumptions, how you would validate costs and benefits with finance, project and engineering teams, and what governance checks you would require before an actual investment decision.

See [decision brief](docs/decision_brief.md), [assumptions and method](docs/assumptions_and_method.md), and [dashboard](dashboard/index.html).
