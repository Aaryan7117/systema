---
description: "Agent 03: Reconcile identity, stage evidence, and prepare idempotent CRM/Sheet updates"
argument-hint: "<opportunity or engagement event>"
---

Delegate to `03-crm-synchronization` for `$ARGUMENTS`.

Enforce GATE: check version/etag and idempotency keys; halt on field conflicts or uncertain writes and emit a reconciliation task. Keep live CRM state in the isolated Ops Workspace only.
