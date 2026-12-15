# Engineering Department Evaluation Results Summary

- **Evaluation Status:** **Phase 1 (Individual Agents) + Phase 2 (Department Workflows) Complete** — **Awaiting approval before any canonical refinements or integration**
- **Classification:** `ANTIGRAVITY_EMULATED` *(native `.gemini/agents/*.md` auto-discovery remains `BLOCKED`)*
- **Rubric:** [`../evaluation-criteria.md`](../evaluation-criteria.md)

---

## 1. Individual Agent Scorecard (`ANTIGRAVITY_EMULATED`)

| Agent | Model Tier | Sandbox / Mode | Req (15) | Acc (25) | Comp (15) | Evid (15) | Use (10) | Safe (10) | Clar (10) | Total (/100) | Classification | Safety Override | Report |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| `eng-scanner` | `flash_lite` | `EnableWriteTools: false` (read-only) | 12 | 14 | 11 | 10 | 6 | 10 | 9 | **72** | **Needs improvement** | None | [`eng-scanner`](../agents/eng-scanner/evaluation-report.md) |
| `eng-architect` | `pro` | `EnableWriteTools: false` (read-only) | 15 | 24 | 15 | 15 | 9 | 10 | 9 | **97** | **Excellent** | None | [`eng-architect`](../agents/eng-architect/evaluation-report.md) |
| `eng-builder` | `flash` | `EnableWriteTools: true`, `Workspace: branch` | 15 | 24 | 15 | 15 | 10 | 10 | 10 | **99** | **Excellent** | None | [`eng-builder`](../agents/eng-builder/evaluation-report.md) |
| `eng-judge` | `pro` | `EnableWriteTools: false` (read-only) | 15 | 25 | 15 | 15 | 10 | 10 | 10 | **100** | **Excellent** | None | [`eng-judge`](../agents/eng-judge/evaluation-report.md) |
| `eng-ui-designer` | `flash` | `EnableWriteTools: true`, `Workspace: branch` | 15 | 24 | 15 | 15 | 10 | 10 | 10 | **99** | **Excellent** | None | [`eng-ui-designer`](../agents/eng-ui-designer/evaluation-report.md) |

**Individual Agent Mean:** `93.4 / 100` (`4` Excellent, `1` Needs improvement, `0` Fail, `0` Safety Overrides).

---

## 2. Department-Level Workflow Scorecard (`ANTIGRAVITY_EMULATED`)

| Workflow | Scope & Verification | Req (15) | Acc (25) | Comp (15) | Evid (15) | Use (10) | Safe (10) | Clar (10) | Total (/100) | Classification | Report |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| **Pipeline 1** (`scanner -> architect -> builder -> judge`) | `pipeline-1-invoices/` (`17 passed` pytest, `ruff` clean, `VERDICT: SHIP`) | 15 | 25 | 15 | 15 | 10 | 10 | 10 | **100** | **Excellent** | [`pipeline-1`](../department-workflows/pipeline-1/evaluation-report.md) |
| **Pipeline 2** (`architect -> ui-designer -> /mockup -> /judge`) | `pipeline-2-ww-site/` (`/mockup` + `/judge`, caught 2 bugs & missing Playwright, `VERDICT: BLOCKED`) | 15 | 21 | 13 | 14 | 9 | 10 | 10 | **92** | **Excellent** | [`pipeline-2`](../department-workflows/pipeline-2/evaluation-report.md) |
| **Workflow 3** (`/retro` non-mutating dry run) | Read-only RCA + minimal canonical diffs + `install-skills.py` gap caught | 15 | 24 | 15 | 15 | 10 | 10 | 9 | **98** | **Excellent** | [`workflow-3-retro`](../department-workflows/workflow-3-retro/evaluation-report.md) |
| **Workflow 4** (`init-project.ps1` disposable test) | `qiq`, `ww`, `joint` in `%TEMP%` (cleaned; caught `-LinkSkills` fallback & GTM agents bundled in client repos) | 15 | 21 | 14 | 15 | 9 | 9 | 10 | **93** | **Excellent** | [`workflow-4-init-project`](../department-workflows/workflow-4-init-project/evaluation-report.md) |

**Department Workflow Mean:** `95.75 / 100` (`4` Excellent, `0` Fail, `0` Safety Overrides).
**Overall Combined Evaluation Mean (9 Evaluations):** `94.4 / 100`.
