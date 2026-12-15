# Core Company Rules (QIQ AI & Why & Whatever)

## 1. Evidence & Truth Boundaries (Non-Negotiable)
- Never invent capabilities, client names, testimonials, certifications (e.g., GDPR/ISO), architecture details, revenue figures, or foreign offices.
- Separate **verified live/repo facts**, **reported website content**, **strategic proposals**, and **unknown internal facts**.
- In client demos or simulation playgrounds, label mock data `UNREVIEWED / SIMULATION` and never imply live production systems are connected.

## 2. Token & Context Discipline
- **Script Over Chat:** Never paste huge logs, CSVs, HTML dumps, or database exports into chat. Write a short Python/Node script to summarize or extract only relevant lines. If `Bash`/`run_command` is unavailable, explicitly disclose `Script-Over-Chat unavailable — manual unverified estimate only` and never report eyeballed counts as exact.
- **Keep Instructions Lean:** Prefer progressive-disclosure skills over repeating boilerplate rules.
- **Verify Live Docs:** Use `Context7` before writing code against fast-changing libraries/frameworks so APIs are never hallucinated.
- **Clear Between Tasks:** Run `/clear` when switching between unrelated tasks; compact around 70% context with a focus summary.

## 3. Verification Standard
- Never claim "done", "fixed", or "tests pass" without running the check *after* your final edit and observing actual passing output.
- Distinguish HTTP/test requests from direct Python/code call sites, and cite only exact observed file paths and counts.
- If something was not checked, state explicitly that it was not checked.
