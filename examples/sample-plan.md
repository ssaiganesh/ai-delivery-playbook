# Project Plan: Support Copilot

Team size: 4 | Timeline: 8 weeks

## Milestones

| Phase | Weeks | Key deliverables |
|---|---|---|
| Discovery and problem framing | 1-1 | User interviews; Success metrics and eval criteria; Build vs buy decision |
| Data and evaluation set | 2-3 | Data audit and consent check; Golden evaluation set v1; Baseline measurement |
| Prototype | 4-5 | Thin end-to-end slice; Model/provider selection by eval; Cost per request measured |
| Evaluation and hardening | 6-7 | Regression evals in CI; Guardrails, fallback, kill switch; Latency and cost budgets |
| Pilot | 8-8 | Limited user group; Weekly metric review; Launch / no-launch decision |

## Success metrics

- Eval pass rate on golden set (target set in PRD)
- Cost per request within budget
- Latency p95 within UX budget
- Pilot user task success vs current process

## AI risk register (starter)

| Risk | Mitigation |
|---|---|
| Eval data not representative | Golden set from real cases, slice metrics |
| Model drift after provider update | Pin versions, CI regression evals |
| Cost per request over budget | Token budgets, caching, model routing |
| PII in prompts or logs | Redaction, retention policy, audit |
| Demo expectations exceed pilot reality | Pilot metrics, ranges not promises |

## RACI

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Product decisions | PM | PM | Eng, QA | Stakeholders |
| Model and evals | AI Engineer | Tech Lead | PM, QA | Stakeholders |
| Launch decision | PM | Sponsor | Eng, Support | All users |

## Principles

1. Evaluation criteria before model selection.
2. Pilot metrics decide launch, not demos.
3. Cost per request tracked from week one.
4. Ship with fallback and kill switch.
