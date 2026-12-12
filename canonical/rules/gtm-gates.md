# GTM, Sales & Operations GATE Rules (Agents 01–12)

Every one of the 12 company operational workflows MUST enforce its `IN / DO / OUT / GATE` contract and fail closed when a gate is unmet:

1. **01 Inbound Qualification:** Check consent; route ambiguous needs to a clarification task instead of guessing.
2. **02 Business Intent Monitoring:** Require dated source provenance; unverified signals cannot trigger outreach.
3. **03 CRM Synchronization:** Check record versions and use idempotency keys; write conflicts or uncertain writes require reconciliation.
4. **04 Email & Follow-Up:** Human approval required before sending; any reply, opt-out, or bounce immediately halts follow-up.
5. **05 Sales Meeting Preparation:** Scope retrieval to permitted sources; conflicting facts remain explicitly flagged as uncertain.
6. **06 Executive Intelligence:** Never invent KPIs or fill missing gaps; missing sources stay visibly marked incomplete.
7. **07 Proposal Generation:** Human approves commercial commitments; stale pricing or availability triggers mandatory refresh.
8. **08 LinkedIn Preparation:** Personal engagement stays human-led; unsupported browser/DM automation is blocked.
9. **09 Content Research & Strategy:** Editorial review required; weak or unsupported claims return to research.
10. **10 SEO Intelligence:** Human approves site/code changes; absent inventory cannot imply availability.
11. **11 Content Repurposing:** Recheck altered claims against source proof; missing asset rights block release.
12. **12 Approved Social Publishing:** **SHA-256 hash-bind** human approval to the exact payload and audience; uncertain publication requires provider receipt lookup.
