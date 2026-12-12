#!/usr/bin/env python3
"""Build QIQ_WW_ECOSYSTEM_HANDBOOK.pdf dynamically from canonical/ and mcps/.

Features:
  - 2-stage build + ReportLab multiBuild: exact TableOfContents + dot leaders
  - Clickable PDF sidebar outline bookmarks
  - Exact per-row page tracking for all 62 skills, 17 agents, 15 slash commands,
    and company connectors/APIs in the 2-column Master Alphabetical Index.
"""

from __future__ import annotations

import io
import json
import pathlib
import sys
from collections import defaultdict
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    KeepTogether,
    NextPageTemplate,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)
from reportlab.platypus.tableofcontents import TableOfContents

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT_PDF = ROOT / "QIQ_WW_ECOSYSTEM_HANDBOOK.pdf"

# Palette: QIQ AI technical precision + W&W accent
C_DARK = colors.HexColor("#0A0D12")
C_NAVY = colors.HexColor("#142136")
C_BLUE = colors.HexColor("#2563EB")
C_LIME = colors.HexColor("#B9E78A")
C_SLATE = colors.HexColor("#334155")
C_MUTED = colors.HexColor("#64748B")
C_BORDER = colors.HexColor("#CBD5E1")
C_BG_LIGHT = colors.HexColor("#F4F7FC")
C_BG_GATE = colors.HexColor("#FEF2F2")
C_GATE_BORDER = colors.HexColor("#DC2626")
C_BG_OK = colors.HexColor("#ECFDF5")

PAGE_W, PAGE_H = A4  # 595.27 x 841.89 pt
MARGIN_X = 42
MARGIN_TOP = 54
MARGIN_BOT = 48
CONTENT_W = PAGE_W - 2 * MARGIN_X


def register_fonts() -> tuple[str, str, str]:
    win_fonts = pathlib.Path(r"C:\Windows\Fonts")
    candidates = [
        ("SegoeUI", "SegoeUI-Bold", "Consolas", "segoeui.ttf", "segoeuib.ttf", "consola.ttf"),
        ("ArialCustom", "ArialCustom-Bold", "Consolas", "arial.ttf", "arialbd.ttf", "consola.ttf"),
    ]
    for reg, bold, mono, rf, bf, mf in candidates:
        rp, bp, mp = win_fonts / rf, win_fonts / bf, win_fonts / mf
        if rp.exists() and bp.exists():
            pdfmetrics.registerFont(TTFont(reg, str(rp)))
            pdfmetrics.registerFont(TTFont(bold, str(bp)))
            if mp.exists():
                pdfmetrics.registerFont(TTFont(mono, str(mp)))
                return reg, bold, mono
            return reg, bold, "Courier"
    return "Helvetica", "Helvetica-Bold", "Courier"


FONT_REG, FONT_BOLD, FONT_MONO = register_fonts()


class TermCell(Paragraph):
    """Paragraph cell that records the exact rendered page number for index terms."""

    def __init__(self, text: str, style: ParagraphStyle, tracker: dict[str, set[int]] | None = None, terms: list[str] | None = None):
        super().__init__(text, style)
        self._tracker = tracker
        self._terms = terms or []

    def draw(self):
        if self._tracker is not None and self._terms:
            pnum = self.canv.getPageNumber()
            for t in self._terms:
                self._tracker[t].add(pnum)
        super().draw()


class HeadingAnchor(Paragraph):
    """Heading paragraph tagged with TOC level, bookmark key, and index terms."""

    def __init__(
        self,
        text: str,
        style: ParagraphStyle,
        toc_level: int | None = None,
        toc_label: str | None = None,
        index_terms: list[str] | None = None,
    ):
        super().__init__(text, style)
        self.toc_level = toc_level
        self.toc_label = toc_label or text
        self.index_terms = index_terms or []


class HandbookDocTemplate(BaseDocTemplate):
    def __init__(self, filename_or_buf, index_tracker: dict[str, set[int]], **kw):
        super().__init__(filename_or_buf, **kw)
        self.index_tracker = index_tracker
        self._bookmark_counter = 0

    def handle_documentBegin(self):
        super().handle_documentBegin()
        self._bookmark_counter = 0
        self.index_tracker.clear()

    def afterFlowable(self, flowable):
        page_num = self.page
        if isinstance(flowable, HeadingAnchor):
            for t in flowable.index_terms:
                self.index_tracker[t].add(page_num)
            if flowable.toc_level is not None:
                self._bookmark_counter += 1
                key = f"bm_{self._bookmark_counter}"
                clean_title = flowable.toc_label
                self.canv.bookmarkPage(key)
                self.canv.addOutlineEntry(clean_title, key, level=flowable.toc_level, closed=False)
                self.notify("TOCEntry", (flowable.toc_level, clean_title, page_num, key))


def draw_cover(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(C_DARK)
    canvas.rect(0, PAGE_H - 216, PAGE_W, 216, fill=1, stroke=0)
    canvas.setFillColor(C_BLUE)
    canvas.rect(0, PAGE_H - 220, PAGE_W, 4, fill=1, stroke=0)
    canvas.setFillColor(C_BG_LIGHT)
    canvas.rect(0, 0, PAGE_W, 56, fill=1, stroke=0)
    canvas.setFont(FONT_REG, 8.5)
    canvas.setFillColor(C_MUTED)
    canvas.drawString(MARGIN_X, 24, "QIQ AI & Why & Whatever  |  Internal Operator's Handbook v0.1.0  |  Source: e:\\ecosystem")
    canvas.restoreState()


def draw_interior(canvas, doc):
    canvas.saveState()
    canvas.setFont(FONT_BOLD, 8.5)
    canvas.setFillColor(C_NAVY)
    canvas.drawString(MARGIN_X, PAGE_H - 32, "QIQ AI & W&W  |  AI ECOSYSTEM HANDBOOK")
    canvas.setFont(FONT_REG, 8.5)
    canvas.setFillColor(C_MUTED)
    canvas.drawRightString(PAGE_W - MARGIN_X, PAGE_H - 32, "Claude Code  ·  Codex  ·  Gemini  ·  ChatGPT")
    canvas.setStrokeColor(C_BORDER)
    canvas.setLineWidth(0.6)
    canvas.line(MARGIN_X, PAGE_H - 38, PAGE_W - MARGIN_X, PAGE_H - 38)
    canvas.line(MARGIN_X, 36, PAGE_W - MARGIN_X, 36)
    canvas.setFont(FONT_REG, 8)
    canvas.setFillColor(C_MUTED)
    canvas.drawString(MARGIN_X, 22, "Zero Fabrication  ·  Ops Data Isolated from Dev Repos  ·  Fail-Closed GATEs")
    canvas.setFont(FONT_BOLD, 8.5)
    canvas.setFillColor(C_NAVY)
    canvas.drawRightString(PAGE_W - MARGIN_X, 22, f"Page {doc.page}")
    canvas.restoreState()


def build_styles() -> dict[str, ParagraphStyle]:
    return {
        "cover_kicker": ParagraphStyle("cover_kicker", fontName=FONT_BOLD, fontSize=10, leading=14, textColor=C_LIME, spaceAfter=10),
        "cover_title": ParagraphStyle("cover_title", fontName=FONT_BOLD, fontSize=26, leading=32, textColor=colors.white, spaceAfter=12),
        "cover_sub": ParagraphStyle("cover_sub", fontName=FONT_REG, fontSize=11.2, leading=16.5, textColor=colors.HexColor("#CBD5E1"), spaceAfter=14),
        "h1": ParagraphStyle("h1", fontName=FONT_BOLD, fontSize=16.5, leading=21, textColor=C_DARK, spaceBefore=6, spaceAfter=8),
        "h2": ParagraphStyle("h2", fontName=FONT_BOLD, fontSize=12.2, leading=16.5, textColor=C_NAVY, spaceBefore=10, spaceAfter=5),
        "h3": ParagraphStyle("h3", fontName=FONT_BOLD, fontSize=10.2, leading=14, textColor=C_BLUE, spaceBefore=6, spaceAfter=3),
        "body": ParagraphStyle("body", fontName=FONT_REG, fontSize=9.2, leading=13.2, textColor=C_SLATE, spaceAfter=5),
        "bullet": ParagraphStyle("bullet", fontName=FONT_REG, fontSize=9.0, leading=12.8, leftIndent=12, firstLineIndent=-8, textColor=C_SLATE, spaceAfter=3),
        "small": ParagraphStyle("small", fontName=FONT_REG, fontSize=8.1, leading=11.0, textColor=C_SLATE),
        "small_bold": ParagraphStyle("small_bold", fontName=FONT_BOLD, fontSize=8.2, leading=11.0, textColor=C_NAVY),
        "th": ParagraphStyle("th", fontName=FONT_BOLD, fontSize=8.2, leading=10.8, textColor=colors.white),
        "code": ParagraphStyle("code", fontName=FONT_MONO, fontSize=7.7, leading=10.6, textColor=C_DARK, backColor=C_BG_LIGHT, leftIndent=6, rightIndent=6, spaceBefore=3, spaceAfter=6),
        "callout": ParagraphStyle("callout", fontName=FONT_REG, fontSize=8.7, leading=12.4, textColor=C_DARK),
        "toc0": ParagraphStyle("toc0", fontName=FONT_BOLD, fontSize=9.4, leading=11.5, textColor=C_DARK, leftIndent=0, spaceBefore=3, spaceAfter=1),
        "toc1": ParagraphStyle("toc1", fontName=FONT_REG, fontSize=8.4, leading=10.4, textColor=C_SLATE, leftIndent=14, spaceAfter=0.5),
        "toc2": ParagraphStyle("toc2", fontName=FONT_REG, fontSize=7.7, leading=9.2, textColor=C_MUTED, leftIndent=28, spaceAfter=0),
        "idx_letter": ParagraphStyle("idx_letter", fontName=FONT_BOLD, fontSize=9.5, leading=11.5, textColor=C_BLUE, spaceBefore=3, spaceAfter=1),
        "idx_item": ParagraphStyle("idx_item", fontName=FONT_REG, fontSize=7.4, leading=9.3, textColor=C_SLATE),
    }


def make_callout(text_html: str, styles: dict, bg=C_BG_LIGHT, border=C_BLUE) -> Table:
    tbl = Table([[Paragraph(text_html, styles["callout"])]], colWidths=[CONTENT_W])
    tbl.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), bg),
                ("LINEBEFORE", (0, 0), (0, -1), 3.5, border),
                ("TOPPADDING", (0, 0), (-1, -1), 7),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
                ("LEFTPADDING", (0, 0), (-1, -1), 10),
                ("RIGHTPADDING", (0, 0), (-1, -1), 10),
            ]
        )
    )
    return tbl


def make_table(
    headers: list[str],
    rows: list[list],
    col_widths: list[float],
    styles: dict,
    zebra=True,
) -> Table:
    data = [[Paragraph(escape(h), styles["th"]) for h in headers]]
    for r in rows:
        row_cells = []
        for c in r:
            if isinstance(c, Paragraph):
                row_cells.append(c)
            else:
                row_cells.append(Paragraph(str(c), styles["small"]))
        data.append(row_cells)
    tbl = Table(data, colWidths=col_widths, repeatRows=1)
    style_cmds = [
        ("BACKGROUND", (0, 0), (-1, 0), C_NAVY),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.4, C_BORDER),
        ("TOPPADDING", (0, 0), (-1, -1), 4.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4.5),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
    ]
    if zebra:
        for i in range(1, len(data)):
            if i % 2 == 0:
                style_cmds.append(("BACKGROUND", (0, i), (-1, i), C_BG_LIGHT))
    tbl.setStyle(TableStyle(style_cmds))
    return tbl


SKILL_GUIDES: dict[str, tuple[str, str]] = {
    "using-superpowers": ("Start of any non-trivial engineering task", "Stops unstructured vibe coding by routing to the right workflow skill first."),
    "brainstorming": ("Before building a new feature or changing behavior", "Clarifies hidden requirements and edge cases before code is written."),
    "writing-plans": ("Multi-file tasks, migrations, or new modules", "Breaks big prompts into verifiable, reviewable steps."),
    "executing-plans": ("Executing an approved implementation plan", "Runs tasks in controlled batches with verification checkpoints."),
    "test-driven-development": ("Building business logic, APIs, or bugfixes", "Writes a failing test first so features ship with proof."),
    "systematic-debugging": ("Any bug, test failure, or runtime error", "Enforces root-cause diagnosis instead of guessing quick patches."),
    "verification-before-completion": ("Before saying 'done', 'fixed', or opening a PR", "Requires fresh post-edit command/test output proof."),
    "requesting-code-review": ("After completing a feature or major diff", "Triggers structured quality & caller-impact review."),
    "receiving-code-review": ("When reviewing feedback from PRs or /judge", "Verifies suggestions technically instead of blindly applying changes."),
    "using-git-worktrees": ("Parallel features or isolated risky experiments", "Keeps Claude Code and Codex from colliding in one folder."),
    "finishing-a-development-branch": ("When tests pass and work is ready to land", "Guides clean merge, PR creation, and branch cleanup."),
    "subagent-driven-development": ("Large multi-part builds with independent tasks", "Dispatches fresh worker subagents per task to prevent context bloat."),
    "qiq-ww-core": ("Always-on company context across all tasks", "Enforces zero-fabrication rules, brand modes, and token hygiene."),
    "context7": ("Before coding against external frameworks/SDKs", "Fetches live version-accurate docs so APIs are never hallucinated."),
    "company-mockup": ("/mockup: rapid interactive concept in ~15 min", "Builds clickable demos stamped UNREVIEWED / SIMULATION."),
    "company-judge": ("/judge: before client handoff or final merge", "Independent fresh-eyes audit across code, security, and Playwright UI."),
    "company-retro": ("/retro: after repeated bugs, AI slop, or GATE catches", "Turns failures into updated canonical rules/hooks without runtime probe cost."),
    "ui-ux-pro-max": ("Designing any new app, dashboard, or brand site", "Generates cohesive palettes, font pairings, UX rules, and stack guidance."),
    "frontend-design": ("Writing frontend UI components or landing pages", "Eliminates generic AI-slop templates via intentional visual craft."),
    "modern-web-guidance": ("Any HTML, CSS, DOM, modal, or CWV web work", "Uses native browser APIs (:has, popover, container queries) over bloat."),
    "web-design-guidelines": ("Auditing frontend UX, accessibility, and forms", "Checks keyboard focus, semantic controls, contrast, and layout hygiene."),
    "composition-patterns": ("Designing or refactoring React components", "Replaces messy boolean-prop components with clean compound patterns."),
    "react-best-practices": ("Next.js / React pages, data fetching, bundles", "Applies Vercel performance rules to hit LCP <= 2.5s and INP <= 200ms."),
    "webapp-testing": ("After any UI build or route change", "Drives Playwright to verify live DOM flows and mobile/desktop screenshots."),
    "brand-guidelines": ("Creating branded decks, docs, or visual prototypes", "Keeps typography and brand palettes aligned to approved styles."),
    "theme-factory": ("Styling reports, slides, or standalone HTML tools", "Applies cohesive color/font themes consistently across deliverables."),
    "sculta": ("Generating custom 3D hero or product assets", "Pure-Rust CLI/MCP exports watertight .glb & .png renders (GPL-isolated)."),
    "api-design": ("Designing REST endpoints, pagination, errors", "Standardizes URLs, status codes, idempotency, and versioning."),
    "backend-patterns": ("Building Node/Express/Next.js/Python services", "Enforces clean service layering, DB access, and error handling."),
    "supabase": ("Any Supabase Auth, Storage, Edge Functions, RLS", "Applies current SSR cookie, CLI, and Supabase SDK patterns."),
    "supabase-postgres-best-practices": ("Writing Postgres schemas, migrations, or queries", "Prevents slow queries, missing indexes, and broken tenant RLS."),
    "sharp-edges": ("Reviewing configs, auth, crypto, or API design", "Catches dangerous defaults and footgun API surfaces."),
    "semgrep": ("Security audit or pre-release static scan", "Runs fast build-free static analysis rules across codebases."),
    "differential-review": ("Reviewing security-sensitive PRs or diffs", "Estimates blast radius, checks git history, and flags uncovered edits."),
    "property-based-testing": ("QPOS billing/tax, parsers, CRM sync, pricing", "Tests entire input domains and state invariants beyond toy examples."),
    "spec-to-code-compliance": ("Comparing implementation against client SOW/spec", "Finds silent omissions or undocumented behavior before handover."),
    "using-n8n-skills-official": ("Starting any n8n automation workflow build", "Routes to official n8n node, expression, and MCP rules."),
    "n8n-workflow-lifecycle-official": ("Designing, naming, organizing, or publishing n8n", "Enforces validation, layout notes, and safe deployment."),
    "n8n-node-configuration-official": ("Configuring HTTP, webhook, DB, or merge nodes", "Prevents misconfigured n8n parameters and fan-in bugs."),
    "n8n-expressions-official": ("Writing {{...}} expressions or Luxon dates", "Eliminates broken $json / $node expression syntax."),
    "n8n-error-handling-official": ("Webhook or unattended production n8n flows", "Requires explicit error workflows and retry/fallback branches."),
    "n8n-ai-nodes-official": ("Building n8n AI Agents, RAG, or LLM steps", "Configures LangChain nodes, memory, and structured output parsers."),
    "n8n-credentials-and-security-official": ("Wiring API keys, OAuth, or bearer tokens in n8n", "Prevents hardcoded secrets and unsafe credential handling."),
    "mcp-builder": ("Building custom MCP connectors for company APIs", "Guides TypeScript/Python MCP server schemas, errors, and evals."),
    "claude-api": ("Writing apps using Anthropic SDK / tool calls", "Supplies current model IDs, caching, streaming, and structured outputs."),
    "skill-creator": ("Turning repeated team work into a new skill", "Authors and benchmarks lean SKILL.md modules with zero bloat."),
    "seo-audit": ("Auditing site indexing, metadata, and crawl issues", "Finds technical and on-page SEO blockers with ranked fixes."),
    "ai-seo": ("Optimizing pages for AI answers (ChatGPT/Perplexity)", "Structures authoritative, citable answers and entity clarity."),
    "schema": ("Adding or fixing JSON-LD structured data", "Validates schema eligibility and fixes Search Console warnings."),
    "copywriting": ("Writing homepage, landing, pricing, or ad copy", "Produces clear buyer-focused copy stripped of AI cliches."),
    "copy-editing": ("Tightening drafts, emails, or web copy", "Removes 'it's not X, it's Y' AI tells and bloated filler."),
    "cro": ("Improving landing page or signup conversion", "Diagnoses friction, value clarity, and CTA conversion bottlenecks."),
    "content-strategy": ("Planning topic clusters and editorial roadmaps", "Ties content directly to buyer questions and verified proof."),
    "social": ("Writing LinkedIn/X/Instagram posts & carousels", "Adapts approved assets to channel-native formats without broetry."),
    "sales-enablement": ("Creating call scripts, briefs, or objection guides", "Equips account owners with verified proof and discovery agendas."),
    "cold-email": ("Writing B2B outbound sequences & follow-ups", "Enforces deliverability hygiene, opt-out compliance, and sharp hooks."),
    "revops": ("Designing lead scoring, routing, and CRM stages", "Aligns marketing qualification with sales pipeline ownership."),
    "analytics": ("Setting up tracking plans, GA4/UTM, or KPI audits", "Ensures closed-window attribution without distorted metrics."),
    "docx": ("Creating/editing Word proposals or meeting briefs", "Generates clean formatted .docx packets with tables and headings."),
    "pdf": ("Creating, merging, extracting, or inspecting PDFs", "Produces publication-grade PDFs and verifies tables/layouts."),
    "pptx": ("Building client pitch decks or strategy slides", "Authors structured slide decks without manual formatting toil."),
    "xlsx": ("KPI trackers, ROI models, or tabular cleanup", "Builds live-formula Excel sheets for executive & financial ops."),
}

CATEGORY_TITLES = {
    "engineering-workflow": "4.2 Core Engineering Workflow & Vibe-Coding Guardrails (12 Skills)",
    "local-companion": "4.3 Company Core & Custom Modes (5 Skills)",
    "design-anti-slop": "4.4 Anti-Slop UI/UX & Modern Web Craft (5 Skills)",
    "design-3d-assets": "4.5 Headless 3D Asset Generation (1 Skill)",
    "fullstack-backend": "4.6 Backend & REST API Engineering (2 Skills)",
    "fullstack-db": "4.7 Database & Supabase Guardrails (2 Skills)",
    "security": "4.8 Security Auditing & Formal Verification (5 Skills)",
    "automation": "4.9 Workflow Automation (7 n8n Skills)",
    "gtm-marketing-ops": "4.10 GTM, SEO, Copywriting, Sales & Analytics (12 Skills)",
    "design-engineering-docs": "4.11 Visual QA, Brand Themes, AI SDKs & Office Deliverables (11 Skills)",
}

AGENT_CONNECTOR_MAP = {
    "01-inbound-qualification": ("/qualify", "Gmail intake, Webform / Chat JSON, Ops .ecosystem/inbox/, gate-check.py handoff"),
    "02-business-intent-monitoring": ("/intent", "Gemini Gem / ChatGPT Handoff Packets, Web Research, Ops .ecosystem/handoffs/"),
    "03-crm-synchronization": ("/crm-sync", "CRM API / n8n webhook or Google Sheets tracker, Ops .ecosystem/receipts/"),
    "04-email-and-followup": ("/followup", "Gmail MCP / Resend / Postmark API, bounce & opt-out suppression webhook, gate-check approval"),
    "05-sales-meeting-preparation": ("/meeting-prep", "Google Calendar MCP, Gmail threads, Google Drive/Docs, Chat Handoff Packets"),
    "06-executive-intelligence": ("/exec-brief", "Google Sheets / GA4 / QPOS / CRM CSV exports via Python Script-Over-Chat, gate-check evidence"),
    "07-proposal-generation": ("/proposal", "Google Docs / Drive, docx/pdf generators, approved pricing ledger, gate-check approval"),
    "08-linkedin-preparation": ("/linkedin-prep", "Permitted public research & Gem briefs -> Human-ready DM/comment drafts (NO auto-bots!)"),
    "09-content-research-strategy": ("/content-brief", "Gemini Gem / ChatGPT briefs, Google Docs, Evidence Claim Ledger"),
    "10-seo-intelligence": ("/seo-audit", "Google Search Console & GA4 exports, Playwright crawl, Site repo HTML/Schema"),
    "11-content-repurposing": ("/repurpose", "Approved Google Drive assets, Sculta 3D briefs, social/email variants"),
    "12-approved-social-publishing": ("/publish-social", "gate-check.py SHA-256 hash verification -> LinkedIn Pages / Meta / X Official API or n8n"),
}


def compose_story(
    styles: dict,
    write_tracker: dict[str, set[int]],
    read_index_pages: dict[str, set[int]] | None,
) -> list:
    lock = json.loads((ROOT / "canonical" / "skills-lock.json").read_text(encoding="utf-8"))
    cfg = json.loads((ROOT / "canonical" / "ecosystem.config.json").read_text(encoding="utf-8"))
    eng_agents = [json.loads(p.read_text(encoding="utf-8")) for p in sorted((ROOT / "canonical" / "agents" / "engineering").glob("*.json"))]
    gtm_agents = [json.loads(p.read_text(encoding="utf-8")) for p in sorted((ROOT / "canonical" / "agents" / "gtm").glob("*.json"))]

    skills_by_cat: dict[str, list[dict]] = defaultdict(list)
    for s in lock["skills"]:
        skills_by_cat[s["category"]].append(s)

    story: list = []

    # COVER PAGE
    story.append(Spacer(1, 6))
    story.append(Paragraph("QIQ AI &amp; WHY &amp; WHATEVER (W&amp;W)", styles["cover_kicker"]))
    story.append(Paragraph("AI Ecosystem Operator's Handbook", styles["cover_title"]))
    story.append(
        Paragraph(
            "Complete field manual for running all <b>17 AI Agents</b>, connecting <b>Company APIs, "
            "Google Workspace (Gmail, Docs, Sheets, Drive, Calendar), LinkedIn &amp; Social Platforms</b>, "
            "and choosing the right skill across all <b>62 Curated Skills</b> — compatible with "
            "Claude Code, Codex CLI, Gemini CLI / Antigravity, ChatGPT, and Gemini Gems.",
            styles["cover_sub"],
        )
    )
    story.append(Spacer(1, 24))

    story.append(
        make_table(
            ["Team Role", "Primary Tools", "How You Work 100x Faster"],
            [
                [
                    "<b>Developers</b>",
                    "Claude Code, Codex CLI, Cursor, Antigravity",
                    "Run <font face='Consolas'>init-project.ps1</font> once per repo. Use <font face='Consolas'>opusplan</font>, TDD, Context7 live docs, <font face='Consolas'>/judge</font>, and <font face='Consolas'>TokenEconomizer</font>.",
                ],
                [
                    "<b>Designers</b>",
                    "Claude Code, Playwright, Sculta 3D",
                    "Eliminate AI slop via <font face='Consolas'>ui-ux-pro-max</font> + <font face='Consolas'>frontend-design</font> + <font face='Consolas'>modern-web-guidance</font> + <font face='Consolas'>/mockup</font>.",
                ],
                [
                    "<b>Non-Technical / GTM / Ops</b>",
                    "ChatGPT, Gemini Gems, Google Workspace, Ops HQ",
                    "Research in Gems/GPTs -> drop Handoff JSON in <font face='Consolas'>.ecosystem/inbox/</font> -> run <font face='Consolas'>/qualify</font> through <font face='Consolas'>/publish-social</font>.",
                ],
            ],
            [105, 145, CONTENT_W - 250],
            styles,
        )
    )
    story.append(Spacer(1, 14))
    story.append(
        make_callout(
            "<b>Golden Rules of This Ecosystem:</b> (1) <b>Zero Fabrication</b> — never invent clients, metrics, prices, or certifications. "
            "(2) <b>Two-Workspace Isolation</b> — keep toolkit in <font face='Consolas'>e:\\ecosystem</font> and live client/sales records in private <font face='Consolas'>E:\\company-ops</font>. "
            "(3) <b>Fail-Closed GATEs</b> — emails, proposals, site changes, and social posts block until approved via <font face='Consolas'>gate-check.py</font>.",
            styles,
        )
    )
    story.append(Spacer(1, 14))
    story.append(
        make_table(
            ["Ecosystem Spec", "Verified Value"],
            [
                ["Version &amp; Harnesses", f"v{cfg['version']}  |  Claude Code Plugin, Codex CLI, Gemini CLI / Antigravity, ChatGPT &amp; Gemini Gems"],
                ["Inventory", "62 Curated Skills  ·  17 Canonical Agents (5 Eng/Design + 12 GTM/Ops)  ·  15 Slash Commands  ·  12 Chat Packs"],
                ["Token Defaults", "Opus (architect) / Sonnet (builder) / Haiku (scanner)  ·  Auto-compact 70%  ·  ENABLE_TOOL_SEARCH=true"],
                ["Company Sources", "QIQ_AI_Company_Context.md  ·  WandW_Company_Context.md  ·  ECOSYSTEM_ARCHITECTURE_PLAN.md"],
            ],
            [140, CONTENT_W - 140],
            styles,
        )
    )

    story.append(NextPageTemplate("Interior"))
    story.append(PageBreak())

    # TABLE OF CONTENTS
    story.append(HeadingAnchor("Table of Contents", styles["h1"], toc_level=None, toc_label="Table of Contents"))
    story.append(Paragraph("Click any entry or check the PDF sidebar bookmarks to jump directly to a chapter, agent, or skill group.", styles["body"]))
    toc = TableOfContents()
    toc.dotsMinLevel = 0
    toc.levelStyles = [styles["toc0"], styles["toc1"], styles["toc2"]]
    toc.tableStyle = TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0.5),
    ])
    story.append(toc)
    story.append(PageBreak())

    # CHAPTER 1
    story.append(
        HeadingAnchor(
            "1. System Architecture, Workspaces & Daily Workflow",
            styles["h1"],
            toc_level=0,
            toc_label="1. System Architecture, Workspaces & Daily Workflow",
            index_terms=["Architecture", "Two-Workspace Isolation", "Claude Code", "Codex CLI", "Gemini CLI"],
        )
    )
    story.append(
        Paragraph(
            "This ecosystem solves three daily bottlenecks: developers vibe-coding across unpredictable project stacks "
            "without structure, UI outputs looking like generic AI slop, and non-technical GTM staff lacking a safe way "
            "to turn ChatGPT/Gemini research into verified operational deliverables.",
            styles["body"],
        )
    )

    story.append(HeadingAnchor("1.1 The Two-Workspace Security Boundary", styles["h2"], toc_level=1, toc_label="1.1 The Two-Workspace Security Boundary", index_terms=["Ops Workspace", "e:\\ecosystem", "E:\\company-ops"]))
    story.append(
        make_table(
            ["Workspace", "What Lives Here", "Who Uses It & Git Rule"],
            [
                [
                    "<b>Toolkit Hub</b><br/><font face='Consolas'>e:\\ecosystem</font>",
                    "62 portable skills (<font face='Consolas'>.agents/skills/</font>), canonical rules, schemas, 17 agents, 15 commands, Chat Packs, and starter scripts.",
                    "Versioned in Git. Safe to bootstrap into any client project using <font face='Consolas'>init-project.ps1</font>.",
                ],
                [
                    "<b>Private Ops HQ</b><br/><font face='Consolas'>E:\\company-ops</font>",
                    "<font face='Consolas'>.ecosystem/inbox/</font>, <font face='Consolas'>handoffs/</font>, <font face='Consolas'>evidence-ledgers/</font>, <font face='Consolas'>approvals/</font>, <font face='Consolas'>receipts/</font>, and live Google Workspace exports.",
                    "Private only. Created via <font face='Consolas'>init-ops-workspace.ps1</font>. NEVER copy into client engineering repos.",
                ],
            ],
            [115, 220, CONTENT_W - 335],
            styles,
        )
    )

    story.append(Spacer(1, 6))
    story.append(HeadingAnchor("1.2 Cross-System Coexistence (Chat Systems <-> Harnesses)", styles["h2"], toc_level=1, toc_label="1.2 Cross-System Coexistence (Chat <-> Harnesses)", index_terms=["ChatGPT Custom GPTs", "Gemini Gems", "Handoff Packet"]))
    story.append(
        Paragraph(
            "<b>1. Research &amp; Strategy in Chat (ChatGPT / Gemini Gems):</b> Paste a pack from <font face='Consolas'>chat-packs/</font> "
            "with <font face='Consolas'>QIQ_AI_Company_Context.md</font> and <font face='Consolas'>WandW_Company_Context.md</font> attached. "
            "Every finished research chat outputs a JSON <b>Handoff Packet</b> containing dated source provenance and explicit unknowns.",
            styles["bullet"],
        )
    )
    story.append(Paragraph("<b>2. Drop Into Ops Inbox:</b> Save the JSON packet into <font face='Consolas'>E:\\company-ops\\.ecosystem\\inbox\\</font>.", styles["bullet"]))
    story.append(
        Paragraph(
            "<b>3. Execute &amp; Verify in Harnesses (Claude Code / Codex / Gemini CLI):</b> Run plain-English commands like "
            "<font face='Consolas'>/meeting-prep</font> or <font face='Consolas'>/proposal</font>. Deterministic scripts (<font face='Consolas'>gate-check.py</font>) "
            "verify consent, provenance, and SHA-256 approvals before anything external ships.",
            styles["bullet"],
        )
    )

    story.append(HeadingAnchor("1.3 Three-Tier Model Routing & Token Discipline", styles["h2"], toc_level=1, toc_label="1.3 Three-Tier Model Routing & Token Discipline", index_terms=["Model Routing", "Opus", "Sonnet", "Haiku", "Compaction", "TokenEconomizer", "Script Over Chat"]))
    story.append(
        make_table(
            ["Tier Role", "Claude Code", "Codex CLI", "Gemini CLI", "Assigned Workloads"],
            [
                ["<b>architect</b>", "opus (high / opusplan)", "gpt-5.4 (high)", "gemini-2.5-pro", "Planning, eng-architect, /judge, Agent 06 (KPIs), Agent 07 (Proposals)"],
                ["<b>builder</b>", "sonnet (medium)", "gpt-5.4-mini (medium)", "gemini-2.5-flash", "eng-builder, eng-ui-designer, Agents 04, 05, 08, 09, 10, 11"],
                ["<b>scanner</b>", "haiku (low, &lt;100K)", "gpt-5.4-mini (low)", "gemini-2.5-flash-lite", "eng-scanner, Agent 01, 02, 03, 12 (read-only recon, triage, hash checks)"],
            ],
            [68, 105, 95, 95, CONTENT_W - 363],
            styles,
        )
    )
    story.append(Spacer(1, 5))
    story.append(
        Paragraph(
            "<b>Token Guardrails Built Into Settings:</b> <font face='Consolas'>CLAUDE_AUTOCOMPACT_PCT_OVERRIDE=70</font> (or 45 on 1M windows), "
            "<font face='Consolas'>ENABLE_TOOL_SEARCH=true</font> (lazy MCP loading), <font face='Consolas'>/clear</font> between unrelated tasks, "
            "<b>Script Over Chat</b> (process CSV/HTML/logs via Python, never paste raw dumps), and optional <font face='Consolas'>microsoft/TokenEconomizer</font> "
            "on multi-session dev repos (keep tool pruning disabled/monitored inside <font face='Consolas'>E:\\company-ops</font>).",
            styles["body"],
        )
    )

    story.append(HeadingAnchor("1.4 Quick-Start Bootstrap Commands", styles["h2"], toc_level=1, toc_label="1.4 Quick-Start Bootstrap Commands", index_terms=["init-project.ps1", "init-ops-workspace.ps1", "sync-ecosystem.py", "verify-ecosystem.py"]))
    story.append(
        Paragraph(
            "# 1. Bootstrap a QIQ AI client software/QPOS repo (or use -Company ww / -Company joint):<br/>"
            "powershell -File e:\\ecosystem\\scripts\\init-project.ps1 -Target E:\\projects\\client-app -Company qiq -WithSupabase<br/><br/>"
            "# 2. Bootstrap your Private Operations HQ (with Google Workspace MCP wired):<br/>"
            "powershell -File e:\\ecosystem\\scripts\\init-ops-workspace.ps1 -Target E:\\company-ops -WithGoogleWorkspace<br/><br/>"
            "# 3. Install globally in Claude Code (optional personal marketplace):<br/>"
            "claude plugin marketplace add e:\\ecosystem<br/>"
            "claude plugin install qiq-ww-ecosystem@qiq-ww-marketplace",
            styles["code"],
        )
    )
    story.append(PageBreak())

    # CHAPTER 2: CONNECTORS & COMPANY APIS
    story.append(
        HeadingAnchor(
            "2. Connecting Company APIs, Google Workspace, LinkedIn & Social Channels",
            styles["h1"],
            toc_level=0,
            toc_label="2. Connecting Company APIs, Google Workspace, LinkedIn & Social",
            index_terms=["MCP", "Connectors", "Company APIs", "OAuth"],
        )
    )
    story.append(
        Paragraph(
            "Agents connect to external tools through two clean layers: <b>MCP Servers</b> (for interactive reads, searches, "
            "browser checks, and workspace actions) and <b>n8n Webhooks / REST APIs</b> (for event-driven CRM sync, email webhooks, "
            "and official social publishing). Keep <font face='Consolas'>ENABLE_TOOL_SEARCH=true</font> enabled so unused schemas load lazily.",
            styles["body"],
        )
    )

    story.append(HeadingAnchor("2.1 Google Workspace (Gmail, Docs, Sheets, Drive, Calendar, GA4 & GSC)", styles["h2"], toc_level=1, toc_label="2.1 Google Workspace (Gmail, Docs, Sheets, Drive, Calendar)", index_terms=["Google Workspace", "Gmail", "Google Calendar", "Google Drive", "Google Docs", "Google Sheets", "GA4", "Search Console"]))
    story.append(
        Paragraph(
            "<b>Setup Steps:</b> (1) Create Google Cloud OAuth 2.0 credentials (Desktop/Web app) enabling Gmail, Calendar, Drive, Docs, and Sheets APIs. "
            "(2) Bootstrap Ops HQ with <font face='Consolas'>-WithGoogleWorkspace</font> (uses <font face='Consolas'>uvx workspace-mcp</font>). "
            "(3) Copy <font face='Consolas'>e:\\ecosystem\\.env.example</font> to <font face='Consolas'>E:\\company-ops\\.env</font> and fill "
            "<font face='Consolas'>GOOGLE_OAUTH_CLIENT_ID</font> and <font face='Consolas'>GOOGLE_OAUTH_CLIENT_SECRET</font>.",
            styles["body"],
        )
    )
    story.append(
        make_table(
            ["Google Tool", "Connected Agents", "Exact Role & Least-Privilege Policy"],
            [
                ["<b>Gmail</b>", "01, 04, 05", "Agent 01 reads inbound enquiries; Agent 05 retrieves permitted account threads; Agent 04 creates Gmail DRAFTS only until human approval receipt unlocks send."],
                ["<b>Google Calendar</b>", "05", "Retrieves confirmed discovery meetings, attendee list, and meeting notes to generate cited pre-call agendas."],
                ["<b>Google Drive &amp; Docs</b>", "05, 07, 09, 11", "Stores and exports account briefs, versioned proposals (.docx/Doc), editorial briefs, and approved source asset packs."],
                ["<b>Google Sheets</b>", "03, 06, 10", "Lightweight CRM reconciliation tracker (Agent 03), KPI snapshots (Agent 06), and SEO/CRO prioritized backlogs (Agent 10)."],
                ["<b>GA4 &amp; Search Console</b>", "06, 10", "Export weekly CSV/JSON into <font face='Consolas'>.ecosystem/inbox/</font> (or wire GSC/GA4 MCP). Agents process via Python Script-Over-Chat."],
            ],
            [105, 70, CONTENT_W - 175],
            styles,
        )
    )
    story.append(Spacer(1, 5))
    story.append(
        make_callout(
            "<b>Recommended Rollout:</b> Start Week 1 with <b>read-only OAuth scopes</b> (Calendar, Drive, Sheets, Gmail read) for Agents 01, 05, 06, 10. "
            "Add Draft-creation in Week 2. External sending stays gated behind <font face='Consolas'>gate-check.py approval</font>.",
            styles,
            bg=C_BG_OK,
            border=colors.HexColor("#059669"),
        )
    )

    story.append(HeadingAnchor("2.2 LinkedIn & Social Platforms (Human-Led vs Official Publishing)", styles["h2"], toc_level=1, toc_label="2.2 LinkedIn & Social Platforms (Human-Led vs Official API)", index_terms=["LinkedIn", "Social Publishing", "SHA-256 Gate"]))
    story.append(
        make_callout(
            "<b>CRITICAL COMPLIANCE RULE — TWO SEPARATE LINKEDIN PATHS:</b><br/>"
            "<b>1. Personal LinkedIn Outreach (Agent 08 <font face='Consolas'>/linkedin-prep</font>): HUMAN-LED ONLY.</b> "
            "Automated profile scraping bots, headless browser auto-connect scripts, and auto-DM tools risk permanent LinkedIn bans and are blocked by GATE. "
            "Agent 08 reads permitted research + Gem briefs and outputs personalized DM/comment drafts for the human relationship owner to send manually.<br/>"
            "<b>2. Company Page &amp; Social Publishing (Agent 12 <font face='Consolas'>/publish-social</font>): OFFICIAL API + HASH GATE.</b> "
            "Connect LinkedIn Company Pages / Meta / X via Official OAuth APIs inside an <b>n8n workflow webhook</b> (secured via <font face='Consolas'>n8n-credentials-and-security-official</font>). "
            "Agent 12 MUST pass <font face='Consolas'>gate-check.py approval</font> (SHA-256 hash match) before calling the publish webhook and logging the post ID.",
            styles,
            bg=C_BG_GATE,
            border=C_GATE_BORDER,
        )
    )

    story.append(HeadingAnchor("2.3 Company APIs, CRM, Email Providers & Custom MCPs (QPOS / ERP / n8n)", styles["h2"], toc_level=1, toc_label="2.3 Company APIs, CRM, Email & Custom Connectors", index_terms=["CRM", "n8n", "QPOS", "Resend", "HubSpot"]))
    story.append(
        make_table(
            ["Integration Need", "Best Pattern", "How to Wire It Safely"],
            [
                ["<b>CRM (HubSpot / Zoho / Pipedrive / Airtable / Postgres)</b>", "n8n Webhook or CRM MCP", "Start with Google Sheets or Supabase CRM table if unstandardized; enforce idempotency keys &amp; etag/version checks in Agent 03 so duplicate records never happen."],
                ["<b>Outbound Email (Gmail API / Resend / Postmark)</b>", "n8n / Email MCP + Webhook", "Agent 04 writes draft + requests approval. On send, store provider message ID in <font face='Consolas'>receipts/</font>. Wire reply/bounce/opt-out webhooks to update suppression immediately."],
                ["<b>QPOS / ERP / Internal Billing APIs</b>", "Custom MCP (<font face='Consolas'>mcp-builder</font>)", "Use <font face='Consolas'>mcp-builder</font> + <font face='Consolas'>api-design</font> to expose read-only inventory, pricing, and license status tools first. Guard pricing calculations with <font face='Consolas'>property-based-testing</font>."],
                ["<b>Core Engineering MCPs</b>", "<font face='Consolas'>.mcp.json</font> Core Profile", "Pre-wired by <font face='Consolas'>init-project.ps1</font>: <b>Context7</b> (live docs), <b>Playwright</b> (browser QA), <b>Sculta</b> (3D .glb/.png), optional <b>Supabase</b>."],
            ],
            [135, 115, CONTENT_W - 250],
            styles,
        )
    )

    story.append(HeadingAnchor("2.4 Deterministic Gate Commands (gate-check.py)", styles["h2"], toc_level=1, toc_label="2.4 Deterministic Gate Commands (gate-check.py)", index_terms=["gate-check.py", "Approval Receipt", "Evidence Ledger"]))
    story.append(
        Paragraph(
            "# 1. Validate a ChatGPT/Gemini Handoff Packet (checks provenance &amp; Agent 01 consent):<br/>"
            "python scripts/gate-check.py handoff .ecosystem/inbox/pkt-client.json<br/><br/>"
            "# 2. Validate Agent 06/09 Evidence Ledger (blocks unverified or unexplained incomplete metrics):<br/>"
            "python scripts/gate-check.py evidence .ecosystem/evidence-ledgers/q4-kpis.json<br/><br/>"
            "# 3. Hash exact approved text/JSON &amp; verify Agent 04/07/12 payload before external send/publish:<br/>"
            "python scripts/gate-check.py hash .ecosystem/approvals/post.md<br/>"
            "python scripts/gate-check.py approval .ecosystem/approvals/apr-12.json --payload .ecosystem/approvals/post.md",
            styles["code"],
        )
    )
    story.append(PageBreak())

    # CHAPTER 3: ALL 17 AGENTS
    story.append(
        HeadingAnchor(
            "3. How to Use All 17 Agents (Engineering + 12 GTM/Ops Workflows)",
            styles["h1"],
            toc_level=0,
            toc_label="3. How to Use All 17 Agents (Engineering + 12 GTM/Ops)",
            index_terms=["Agents", "Slash Commands"],
        )
    )

    story.append(HeadingAnchor("3.1 Engineering & Design Specialists (5 Agents) + Custom Modes", styles["h2"], toc_level=1, toc_label="3.1 Engineering & Design Specialists (5 Agents)"))
    eng_rows = []
    for a in eng_agents:
        eng_rows.append([
            TermCell(f"<b>{escape(a['id'])}</b><br/><i>({a['tier']})</i>", styles["small"], write_tracker, [a["id"]]),
            escape(a["description"]),
            f"<font face='Consolas'>{escape(', '.join(a.get('skills', [])))}</font>",
        ])
    story.append(make_table(["Agent & Tier", "When & How to Use", "Preloaded Skills"], eng_rows, [105, 225, CONTENT_W - 330], styles))
    story.append(Spacer(1, 6))
    story.append(
        make_table(
            ["Slash Command", "Purpose & Guardrail"],
            [
                [TermCell("<font face='Consolas'>/mockup &lt;idea&gt;</font>", styles["small"], write_tracker, ["/mockup"]), "Spins up a fast clickable prototype (~15m) with real anti-slop UI, explicitly stamped <b>UNREVIEWED / SIMULATION</b> and tracked in <font face='Consolas'>MOCKUP.md</font>."],
                [TermCell("<font face='Consolas'>/judge [scope]</font>", styles["small"], write_tracker, ["/judge"]), "Dispatches fresh-eyes <font face='Consolas'>eng-judge</font> (Opus) across diff correctness, security (<font face='Consolas'>sharp-edges</font>/<font face='Consolas'>semgrep</font>), and live Playwright desktop/mobile checks -> outputs <font face='Consolas'>VERDICT: SHIP</font> or <font face='Consolas'>BLOCKED</font>."],
                [TermCell("<font face='Consolas'>/retro &lt;lesson&gt;</font>", styles["small"], write_tracker, ["/retro"]), "Offline Harness2 Experience Reflector: turns any bug, AI-slop catch, or GATE block into a single canonical rule/hook/skill update via <font face='Consolas'>sync-ecosystem.py</font>."],
            ],
            [125, CONTENT_W - 125],
            styles,
        )
    )

    story.append(Spacer(1, 8))
    story.append(HeadingAnchor("3.2 The 12 Operational & GTM Agents (IN / DO / OUT / GATE)", styles["h2"], toc_level=1, toc_label="3.2 The 12 Operational & GTM Agents (01 to 12)"))

    for a in gtm_agents:
        aid = a["id"]
        gtm = a["gtm"]
        slash, conn = AGENT_CONNECTOR_MAP[aid]
        title_txt = f"Agent {gtm['number']}: {aid.replace('-', ' ').title()}  [{slash}]"
        anchor = HeadingAnchor(
            title_txt,
            styles["h3"],
            toc_level=2,
            toc_label=f"Agent {gtm['number']} ({slash})",
            index_terms=[aid, slash],
        )
        card_rows = [
            [Paragraph("<b>Tier / Owner / KPI</b>", styles["small_bold"]), Paragraph(f"<font face='Consolas'>{a['tier']}</font>  |  {escape(gtm['owner'])}  |  KPI: <i>{escape(gtm['kpi'])}</i>", styles["small"])],
            [Paragraph("<b>IN</b>", styles["small_bold"]), Paragraph(escape(gtm["in"]), styles["small"])],
            [Paragraph("<b>DO</b>", styles["small_bold"]), Paragraph(escape(gtm["do"]), styles["small"])],
            [Paragraph("<b>OUT</b>", styles["small_bold"]), Paragraph(escape(gtm["out"]), styles["small"])],
            [Paragraph("<b>GATE (Hard Stop)</b>", styles["small_bold"]), Paragraph(f"<font color='#B91C1C'><b>{escape(gtm['gate'])}</b></font>", styles["small"])],
            [Paragraph("<b>Connectors &amp; Skills</b>", styles["small_bold"]), Paragraph(f"<b>Connect:</b> {escape(conn)}<br/><b>Skills:</b> <font face='Consolas'>{escape(', '.join(a.get('skills', [])))}</font>", styles["small"])],
        ]
        card = Table(card_rows, colWidths=[105, CONTENT_W - 105])
        card.setStyle(
            TableStyle(
                [
                    ("BOX", (0, 0), (-1, -1), 0.7, C_NAVY),
                    ("INNERGRID", (0, 0), (-1, -1), 0.35, C_BORDER),
                    ("BACKGROUND", (0, 0), (0, -1), C_BG_LIGHT),
                    ("BACKGROUND", (1, 4), (1, 4), C_BG_GATE),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("TOPPADDING", (0, 0), (-1, -1), 3.5),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5),
                    ("LEFTPADDING", (0, 0), (-1, -1), 6),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                ]
            )
        )
        story.append(KeepTogether([anchor, card, Spacer(1, 6)]))

    story.append(PageBreak())

    # CHAPTER 4: ALL 62 SKILLS
    story.append(
        HeadingAnchor(
            "4. Skills Playbook — When & Why to Use All 62 Curated Skills",
            styles["h1"],
            toc_level=0,
            toc_label="4. Skills Playbook — When & Why to Use All 62 Skills",
            index_terms=["Skills"],
        )
    )
    story.append(
        Paragraph(
            "Skills load via <b>progressive disclosure</b>: Claude, Codex, and Gemini read lightweight names/descriptions at startup and load full playbooks "
            "only when matched. Use the scenario table below for quick routing or inspect each category.",
            styles["body"],
        )
    )

    story.append(HeadingAnchor("4.1 Quick 'When to Use What' Scenario Matrix", styles["h2"], toc_level=1, toc_label="4.1 Quick 'When to Use What' Scenario Matrix", index_terms=["Scenario Matrix"]))
    story.append(
        make_table(
            ["What You Want to Do", "Recommended Agent / Command", "Exact Skills Activated"],
            [
                ["Build a client web app or SaaS UI without AI slop", "<font face='Consolas'>eng-architect</font> -&gt; <font face='Consolas'>eng-ui-designer</font>", "<font face='Consolas'>brainstorming, writing-plans, ui-ux-pro-max, frontend-design, modern-web-guidance, react-best-practices, webapp-testing</font>"],
                ["Show a client an interactive UI demo in 15 minutes", "<font face='Consolas'>/mockup &lt;idea&gt;</font>", "<font face='Consolas'>company-mockup, ui-ux-pro-max, frontend-design</font> (stamped UNREVIEWED)"],
                ["Generate custom 3D hero or product model renders", "<font face='Consolas'>eng-ui-designer</font>", "<font face='Consolas'>sculta</font> (CLI/MCP -&gt; .glb / .png only; never embed GPL code)"],
                ["Fix a stubborn bug without guessing", "<font face='Consolas'>eng-builder</font>", "<font face='Consolas'>systematic-debugging, test-driven-development, verification-before-completion</font>"],
                ["Build QPOS / billing / CRM sync / Supabase backend", "<font face='Consolas'>eng-builder</font>", "<font face='Consolas'>context7, api-design, backend-patterns, supabase-postgres-best-practices, property-based-testing, sharp-edges</font>"],
                ["Build an n8n workflow or custom company API connector", "<font face='Consolas'>eng-builder</font>", "<font face='Consolas'>n8n-workflow-lifecycle-official, n8n-error-handling-official, n8n-credentials-and-security-official, mcp-builder</font>"],
                ["Audit a finished feature or PR before client handoff", "<font face='Consolas'>/judge</font>", "<font face='Consolas'>company-judge, differential-review, sharp-edges, semgrep, webapp-testing</font>"],
                ["Run W&amp;W SEO, copy, sales prep, proposals, or publishing", "<font face='Consolas'>/seo-audit, /meeting-prep, /proposal, /publish-social</font>", "<font face='Consolas'>seo-audit, ai-seo, schema, copywriting, copy-editing, sales-enablement, docx, pdf, social</font>"],
            ],
            [155, 130, CONTENT_W - 285],
            styles,
        )
    )

    cat_order = [
        "engineering-workflow",
        "local-companion",
        "design-anti-slop",
        "design-3d-assets",
        "fullstack-backend",
        "fullstack-db",
        "security",
        "automation",
        "gtm-marketing-ops",
        "design-engineering-docs",
    ]
    for cat in cat_order:
        items = skills_by_cat.get(cat, [])
        if not items:
            continue
        heading = CATEGORY_TITLES.get(cat, cat)
        story.append(Spacer(1, 6))
        story.append(HeadingAnchor(heading, styles["h2"], toc_level=1, toc_label=heading))
        rows = []
        for s in items:
            sname = s["name"]
            when_txt, why_txt = SKILL_GUIDES.get(sname, ("Domain-specific trigger", s.get("source", "")))
            lic = s.get("license", "").replace("Apache-2.0 / Source-Available", "Apache / Source")
            rows.append([
                TermCell(f"<b><font face='Consolas' size='7.6'>{escape(sname)}</font></b>", styles["small"], write_tracker, [sname]),
                escape(when_txt),
                escape(why_txt),
                escape(lic),
            ])
        story.append(make_table(["Skill Name", "When to Use", "Why It Helps (Benefit)", "License"], rows, [158, 122, CONTENT_W - 344, 64], styles))

    story.append(PageBreak())

    # CHAPTER 5: MASTER ALPHABETICAL INDEX
    story.append(HeadingAnchor("5. Master Alphabetical Index", styles["h1"], toc_level=0, toc_label="5. Master Alphabetical Index"))
    story.append(Paragraph("Alphabetical lookup of all 62 skills, 17 agents, 15 slash commands, connectors, and governance terms with exact page numbers.", styles["body"]))

    if read_index_pages:
        grouped: dict[str, list[tuple[str, str]]] = defaultdict(list)
        for term in sorted(read_index_pages.keys(), key=lambda s: s.lstrip("/").lower()):
            pages = sorted(read_index_pages[term])
            if not pages:
                continue
            page_str = ", ".join(str(p) for p in pages)
            first_ch = term.lstrip("/")[0].upper()
            bucket = "0-9" if first_ch.isdigit() else first_ch
            grouped[bucket].append((term, page_str))

        flat_entries: list[Paragraph] = []
        for bucket in sorted(grouped.keys()):
            flat_entries.append(Paragraph(bucket, styles["idx_letter"]))
            for term, page_str in grouped[bucket]:
                flat_entries.append(Paragraph(f"<b>{escape(term)}</b> .... {page_str}", styles["idx_item"]))

        # 3-column layout so all 140+ index entries fit cleanly on one page
        n = len(flat_entries)
        per_col = (n + 2) // 3
        c1 = flat_entries[:per_col]
        c2 = flat_entries[per_col : 2 * per_col]
        c3 = flat_entries[2 * per_col :]
        max_len = max(len(c1), len(c2), len(c3))
        idx_rows = []
        for i in range(max_len):
            idx_rows.append([
                c1[i] if i < len(c1) else Paragraph("", styles["idx_item"]),
                c2[i] if i < len(c2) else Paragraph("", styles["idx_item"]),
                c3[i] if i < len(c3) else Paragraph("", styles["idx_item"]),
            ])

        col_w = CONTENT_W / 3.0
        idx_tbl = Table(idx_rows, colWidths=[col_w, col_w, col_w])
        idx_tbl.setStyle(
            TableStyle(
                [
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("TOPPADDING", (0, 0), (-1, -1), 0.5),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 0.5),
                    ("LEFTPADDING", (0, 0), (-1, -1), 2),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 4),
                ]
            )
        )
        story.append(idx_tbl)
    else:
        story.append(Paragraph("(Populated in Stage 2 build.)", styles["body"]))

    return story


def make_doc(dest, tracker: dict[str, set[int]]) -> HandbookDocTemplate:
    doc = HandbookDocTemplate(
        dest,
        index_tracker=tracker,
        pagesize=A4,
        leftMargin=MARGIN_X,
        rightMargin=MARGIN_X,
        topMargin=MARGIN_TOP,
        bottomMargin=MARGIN_BOT,
        title="QIQ AI & W&W AI Ecosystem Operator's Handbook",
        author="QIQ AI & Why & Whatever",
    )
    frame_cover = Frame(MARGIN_X, 60, CONTENT_W, PAGE_H - 90, id="cover_frame")
    frame_body = Frame(MARGIN_X, MARGIN_BOT, CONTENT_W, PAGE_H - MARGIN_TOP - MARGIN_BOT, id="body_frame")
    doc.addPageTemplates(
        [
            PageTemplate(id="Cover", frames=[frame_cover], onPage=draw_cover),
            PageTemplate(id="Interior", frames=[frame_body], onPage=draw_interior),
        ]
    )
    return doc


def main() -> int:
    styles = build_styles()

    # Stage 1: dry multiBuild in memory to collect converged TOC + per-row Index page numbers
    converged_pages: dict[str, set[int]] = defaultdict(set)
    for _ in range(2):
        stage_tracker: dict[str, set[int]] = defaultdict(set)
        buf = io.BytesIO()
        doc_probe = make_doc(buf, stage_tracker)
        story_probe = compose_story(styles, stage_tracker, read_index_pages=converged_pages or None)
        doc_probe.multiBuild(story_probe)
        converged_pages = {k: set(v) for k, v in stage_tracker.items()}

    # Final write to disk with converged page numbers
    final_tracker: dict[str, set[int]] = defaultdict(set)
    doc_final = make_doc(str(OUT_PDF), final_tracker)
    story_final = compose_story(styles, final_tracker, read_index_pages=converged_pages)
    doc_final.multiBuild(story_final)

    print(f"PDF BUILT: {OUT_PDF} (index terms: {len(converged_pages)})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
