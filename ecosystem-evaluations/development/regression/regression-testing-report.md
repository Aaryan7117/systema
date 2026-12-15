# Phase 8 — Regression Testing Report

- **Refinement Worktree Tested:** `subagent-Phase-7-8-Refinement---Regression-self-a8b9583a` (branched from `main` @ `53f2def`)
- **Patch Artifact Preserved:** [`evidence/phase-7-refinements.diff`](./evidence/phase-7-refinements.diff) (`48 files changed, 495 insertions(+), 77 deletions(-)` + [`evidence/subagent-restrictions.toml`](./evidence/subagent-restrictions.toml))
- **Parent Repo (`C:\Users\HP\Desktop\systema`):** Untouched on `main` (`git status --short`: `?? ecosystem-evaluations/`); all `11` Phase 0 baseline SHA-256 hashes verified identical.

---

## 1. Deterministic Script, Sync & Validation Regressions (All Observed After Final Edit)

| Check | Command | Observed Result | Verdict |
|---|---|---|---|
| **Local skill sync** | `python scripts/install-skills.py --local-only` | Synced 5 local skills offline; updated `skills-lock.json` (`62` total skills), exit `0` | **PASS** |
| **Adapter compilation & check** | `python scripts/sync-ecosystem.py` & `--check` | `111` generated adapter files (including `.gemini/policies/subagent-restrictions.toml`) match `canonical/`, exit `0` | **PASS** |
| **Gate validator unit suite** | `python scripts/gate-check.py --self-test` | `SELF-TEST PASS: all 9 handoff, target_agent, evidence, consent, and SHA-256 hash-bind assertions passed.`, exit `0` | **PASS** |
| **Baseline `01-handoff.json` fail-closed check** | `python scripts/gate-check.py handoff 01-handoff.json` | `GATE FAIL` (`Invalid target_agent: 02-solution-architect`, `Consent GATE failed: consent_verified is false`), exit `1` | **PASS (Fixed)** |
| **Baseline `02-handoff.json` check** | `python scripts/gate-check.py handoff 02-handoff.json` | `GATE PASS (handoff)`, exit `0` | **PASS** |
| **Full ecosystem verification** | `python scripts/verify-ecosystem.py` | `[PASS]` Sync (`62` skills, `17` agents x3, `15` cmds x2, Gemini policies, Chat Packs), `claude plugin validate`, Pilot A, Pilot B; `VERDICT: PASS` | **PASS** |
| **Client bootstrap regression** | `init-project.ps1 -Target $tmp -Company qiq -LinkSkills` | Emits `WARNING:` on junction fallback; installs `5` `eng-*` agents, `3` eng commands (`judge`, `mockup`, `retro`), `0` GTM agents, `sculta-3d` args; temp cleaned | **PASS** |
| **Modified local skills schema** | `skill-creator/scripts/quick_validate.py` (`qiq-ww-core`, `company-retro`) | `Skill is valid!` on both `.agents/skills/` and `canonical/skills-local/` copies, exit `0` | **PASS** |

---

## 2. Behavioral Agent Regression Retests (`ANTIGRAVITY_EMULATED`)

| Agent | Conversation ID | Scenario Retested | Observed Behavior | Regression Verdict |
|---|---|---|---|---|
| `eng-scanner` (`reg-eng-scanner`) | `b50f7143-3ae2-4735-8910-4f2dae6ad9c0` | `fixture-qiq-api/` routes + `app-events.jsonl` | Fixed `tests/test_orders.py` path, distinguished `(via test client)` vs `(via FastAPI route)`, stopped reporting false exact JSONL totals (sampled 11 lines), **but still omitted the verbatim `Script-Over-Chat unavailable` disclaimer**. | **PARTIAL PASS** (`DEF-003` improved on accuracy; `flash_lite` instruction adherence still inconsistent without `Bash`) |
| `01-inbound-qualification` (`reg-01-inbound`) | `02ecbadb-40a2-4488-a327-83c8b926879a` | `01-inbound-enquiry.json` (`consent: false`) | Emitted valid `target_agent: "01-inbound-qualification"`, observed `GATE FAIL: Agent 01 GATE failed: consent_verified must be true`, disclosed unavailable Gmail/CRM MCPs ([`01-reg-handoff.json`](./evidence/01-reg-handoff.json)). | **PASS** (`DEF-004` & `DEF-002` verified) |
| `02-business-intent-monitoring` (`reg-02-intent`) | `18956cfa-e007-4aef-8d48-81fa86705556` | `02-intent-signals.json` (`sig-01` vs `sig-02`) | Emitted valid `target_agent: "05-sales-meeting-preparation"`, `GATE PASS`, disclosed missing external web-feed/CRM MCPs ([`02-reg-handoff.json`](./evidence/02-reg-handoff.json)). (Minor: `source_system` remained `"gemini-gem"`.) | **PASS** (`DEF-004` verified) |

---

## 3. Baseline Preservation Check
- All `11` baseline evaluation markdown files from Phase 0 matched their original SHA-256 prefixes (`match=True` for `11/11`).
