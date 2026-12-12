---
description: "Agent 12: Verify SHA-256 hash-bound approval and publish/record social asset receipts"
argument-hint: "<approval-receipt.json> <payload-file>"
---

Delegate to `12-approved-social-publishing` for `$ARGUMENTS`.

Enforce GATE: run `python scripts/gate-check.py approval <receipt.json> --payload <payload-file>` BEFORE publishing; any hash mismatch or missing receipt blocks release.
