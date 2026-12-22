PHASES = [
    ("Discovery and problem framing", 0.15,
     ["User interviews", "Success metrics and eval criteria", "Build vs buy decision"]),
    ("Data and evaluation set", 0.20,
     ["Data audit and consent check", "Golden evaluation set v1", "Baseline measurement"]),
    ("Prototype", 0.25,
     ["Thin end-to-end slice", "Model/provider selection by eval", "Cost per request measured"]),
    ("Evaluation and hardening", 0.20,
     ["Regression evals in CI", "Guardrails, fallback, kill switch", "Latency and cost budgets"]),
    ("Pilot", 0.10,
     ["Limited user group", "Weekly metric review", "Launch / no-launch decision"]),
    ("Launch and operate", 0.10,
     ["Dashboards and alerts", "Support briefing", "Drift and cost monitoring"]),
]

RISKS = [
    ("Eval data not representative", "Golden set from real cases, slice metrics"),
    ("Model drift after provider update", "Pin versions, CI regression evals"),
    ("Cost per request over budget", "Token budgets, caching, model routing"),
    ("PII in prompts or logs", "Redaction, retention policy, audit"),
    ("Demo expectations exceed pilot reality", "Pilot metrics, ranges not promises"),
]

def generate_plan(name, team=4, weeks=8):
    lines = [f"# Project Plan: {name}", "",
             f"Team size: {team} | Timeline: {weeks} weeks", "",
             "## Milestones", "",
             "| Phase | Weeks | Key deliverables |", "|---|---|---|"]
    start = 1
    for phase, frac, items in PHASES:
        span = max(1, round(weeks * frac))
        end = min(weeks, start + span - 1)
        lines.append(f"| {phase} | {start}-{end} | {'; '.join(items)} |")
        start = end + 1
        if start > weeks:
            break
    lines += ["", "## Success metrics", "",
              "- Eval pass rate on golden set (target set in PRD)",
              "- Cost per request within budget",
              "- Latency p95 within UX budget",
              "- Pilot user task success vs current process", "",
              "## AI risk register (starter)", "",
              "| Risk | Mitigation |", "|---|---|"]
    lines += [f"| {r} | {m} |" for r, m in RISKS]
    lines += ["", "## RACI", "",
              "| Activity | Responsible | Accountable | Consulted | Informed |",
              "|---|---|---|---|---|",
              "| Product decisions | PM | PM | Eng, QA | Stakeholders |",
              "| Model and evals | AI Engineer | Tech Lead | PM, QA | Stakeholders |",
              "| Launch decision | PM | Sponsor | Eng, Support | All users |",
              "", "## Principles", "",
              "1. Evaluation criteria before model selection.",
              "2. Pilot metrics decide launch, not demos.",
              "3. Cost per request tracked from week one.",
              "4. Ship with fallback and kill switch.", ""]
    return "\n".join(lines)
