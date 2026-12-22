# AI Risk Register: <Project>
Review weekly. Owner per risk, not per document.

| ID | Risk | Category | Likelihood | Impact | Mitigation | Owner | Trigger / signal |
|---|---|---|---|---|---|---|---|
| R1 | Training/eval data not representative | Data | M | H | Golden set from real cases, slice metrics | | Eval pass rate drops on a segment |
| R2 | Model behaviour drifts after provider update | Model | M | H | Pin versions, regression evals in CI | | Pass-rate regression alert |
| R3 | Cost per request blows budget at scale | Cost | M | M | Token budgets, caching, smaller model routing | | Daily cost dashboard |
| R4 | PII leaks into prompts or logs | Compliance | L | H | Redaction, no-log policy, DPA review | | Audit finding |
| R5 | Stakeholders expect demo = product | Delivery | H | M | Pilot metrics, ranges not promises | | Scope creep requests |
| R6 | Latency too high for UX | Product | M | M | Streaming, async jobs, p95 budget | | p95 breach |
