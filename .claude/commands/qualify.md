---
description: "Agent 01: Qualify a new form, chat, or inbound lead into an evidence-backed brief"
argument-hint: "<lead note, enquiry text, or inbox packet path>"
---

Delegate to `01-inbound-qualification` for `$ARGUMENTS`.

Enforce GATE: verify explicit contact consent (`consent_verified: true`) and route ambiguous requirements to a clarification task instead of guessing. Validate any generated Handoff Packet with `python scripts/gate-check.py handoff <file>`.
