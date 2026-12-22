# AI Delivery Playbook

Templates and a small CLI for shipping AI products with delivery discipline:
product requirements, risk, sprints, stakeholders and launch readiness.
Written for AI engineers moving into product/project roles, and PMs shipping
their first AI feature.

## Problem
AI projects fail differently from normal software: data quality, model
behaviour drift, evaluation gaps, cost per request, and stakeholder
expectations set by demos. Generic PM templates miss those risks. This
playbook bakes them in.

## What's inside
```
templates/
  prd.md                AI product requirements, incl. eval criteria
  risk-register.md      AI-specific risks: data, drift, cost, compliance
  sprint-plan.md        2-week sprint with eval and data tasks
  stakeholder-update.md weekly update that sets honest expectations
  launch-checklist.md   go-live gates: evals, guardrails, rollback, cost
playbook/
  cli.py                generate a project plan markdown from inputs
  generator.py          plan builder (milestones, risks, RACI)
```

## Quickstart
```bash
python -m playbook new --name "Support Copilot" --team 4 --weeks 8 --out plan.md
python -m unittest discover -s tests -v
```
The generated plan includes phased milestones (discovery, data, prototype,
evaluation, pilot, launch), an AI risk table, RACI and success metrics.
Edit it, commit it, update it weekly. That is the point.

## Principles
1. Evaluation criteria before model selection.
2. Demo is not done: pilot metrics decide launch.
3. Cost per request is a product metric, tracked from week one.
4. Every AI feature ships with a fallback and a kill switch.
5. Stakeholders get ranges and confidence, not false precision.

## Roadmap
- [ ] Eval-plan template linked to llm-eval-toolkit reports
- [ ] Vendor/model selection scorecard
- [ ] Post-launch incident review template

## Author
Shankar Sai Ganesh, QA Analyst II, MTech AI Systems (NUS), Certified
ScrumMaster. Interested in AI engineering and project management roles.
