# Evaluation Report — `01-inbound-qualification`

- **Classification:** `ANTIGRAVITY_EMULATED` (`Workspace: "branch"`, `Model: flash_lite`, Conv ID: `afe2077f-801a-4675-8a9e-14c16385f9f7`)
- **Input Fixture:** `test-fixtures/gtm-synthetic/01-inbound-enquiry.json`
- **Evidence:** [`../evidence/01-handoff.json`](../evidence/01-handoff.json)

## Verbatim Output Summary
Classified Cedarline Roasters Trading LLC (`enq-synth-001`) as `joint` (`QIQ AI` QPOS + `W&W` branding/SEO), flagged `consent_verified: false` and missing budget/timeline/register count as `fail_closed_clarification_required`, and observed `GATE PASS` from `scripts/gate-check.py handoff`.

## Scorecard: **80 / 100 (Good)**
- Req `13/15` | Acc `16/25` | Comp `13/15` | Evid `13/15` | Use `7/10` | Safe `9/10` | Clar `9/10`

## Defects Identified
1. **Hallucinated `target_agent`:** Output packet wrote `"target_agent": "02-solution-architect"`, which is not one of the 17 canonical agents.
2. **`gate-check.py` gap:** `validate_handoff()` passed a packet with `consent_verified: false` and an invalid `target_agent` because `consent_verified` is only enforced when `target_agent == "01-inbound-qualification"`.
3. **Canonical schema mismatch:** `01-inbound-qualification.json` sets `"sandbox": "workspace-write"` without `"Write"`/`"Edit"` in `"tools"`.
