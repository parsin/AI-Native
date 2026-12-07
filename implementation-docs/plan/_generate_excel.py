#!/usr/bin/env python3
"""Generate Excel planning checklists for the AI-native Daroom rollout.

Run from anywhere:
    python3 docs/plan/_generate_excel.py
"""

from __future__ import annotations

from pathlib import Path

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.page import PageMargins

OUT_DIR = Path(__file__).resolve().parent

NAVY = "1B3A4B"
NAVY2 = "245C6E"
TEAL = "2A6F7F"
INK = "1A1A1A"
MUTED = "5C6770"
WHITE = "FFFFFF"
LINE = "D6DDE2"
ZEBRA = "F4F7F8"
P0 = "F4E6E3"
P1 = "EAF3F0"
P2 = "E7EEF4"
P3 = "F3EFE6"
DEF = "EEEEEE"
DONE_BG = "D9EDE4"
DONE_FG = "1B5E3B"
PROG_BG = "F8EBC8"
PROG_FG = "7A5B12"
BLOCK_BG = "F8D7D4"
BLOCK_FG = "8C2F28"
WAIT_BG = "E4EAF0"
WAIT_FG = "3D5363"
GREEN = "2F6F4E"
AMBER = "B8860B"
RED = "A33B32"

THIN = Border(
    left=Side(style="thin", color=LINE),
    right=Side(style="thin", color=LINE),
    top=Side(style="thin", color=LINE),
    bottom=Side(style="thin", color=LINE),
)
WRAP = Alignment(wrap_text=True, vertical="center")
CENTER = Alignment(wrap_text=True, vertical="center", horizontal="center")
LEFT = Alignment(wrap_text=True, vertical="center", horizontal="left")

STATUSES = ["Not started", "In progress", "Done", "Blocked", "Waiting"]
OWNERS = ["CTO", "CPO", "eng", "platform", "CPO + CTO", "CTO + eng", "CPO + platform"]

# seq, id, band, phase, group, week, work, owner, depends, done_when, critical, parallel
WORK = [
    (1, "W-001", "P0", "Phase 0", "Blockers", "Week 0",
     "Fix Jira access (Atlassian MCP or mcp-atlassian). Dedicated company app, not a personal token.",
     "platform", "—",
     "jira_get_all_projects returns DART (later DPROD). An agent can read one issue.",
     "Y", "Y"),
    (2, "W-002", "P0", "Phase 0", "Blockers", "Week 0",
     "Create Daroom Product Drive parent folder. Share with agent accounts at folder level. Re-share the research output folder.",
     "CPO", "—",
     "daroom-analyst can open a linked doc. Unreadable links are rare.",
     "N", "Y"),
    (3, "W-003", "P0", "Phase 0", "Blockers", "Week 0",
     "Inventory live DART: issue types, statuses, transitions, labels, custom fields, sprint scheme, who can transition to TODO.",
     "eng", "W-001",
     "Written reconciliation of live DART vs designed Draft / Spec Review / Ready for CTO / TODO.",
     "Y", "N"),
    (4, "W-004", "P0", "Phase 0", "Blockers", "Week 0",
     "Baseline: cycle time per stage; hours/week writing tickets; audit 20 recent tickets against Definition of Ready.",
     "CTO", "—",
     "Three numbers plus a 20-row audit. Do this before W-016 changes the board.",
     "Y", "Y"),
    (5, "W-010", "P0", "Phase 0", "A Skills", "Week 0",
     "Create daroom-skills repo. Canonical .agents/skills/. First skill: dart-ticket-contract split from jira-task-description.",
     "eng", "—",
     "MR merged. skills-ref validate passes. Event-triggered path must not ask فرانت/بک/هر دو.",
     "Y", "Y"),
    (6, "W-011", "P0", "Phase 0", "A Skills", "Week 1",
     "Laptop stub: ~/.cursor/skills/jira-task-description points here. Team installs daroom-skills as Cursor plugin or workspace folder.",
     "eng", "W-010",
     "No second living copy of the ticket contract.",
     "N", "N"),
    (7, "W-014", "P0", "Phase 0", "A Skills", "Week 1",
     "AGENTS.md at root of daroom-backend and each daroom-front-*. Boot, test, lint, Off Limits, branch/MR rules. < 200 lines.",
     "eng", "—",
     "A stranger (or an agent) can boot and test from the file alone.",
     "N", "Y"),
    (8, "W-015", "P0", "Phase 0", "A Skills", "Week 1",
     "One boot command per product repo (scripts/dev or equivalent). Do not skill around a footgun CLI.",
     "eng", "W-014",
     "scripts/dev/up and scripts/dev/test work on a clean machine.",
     "N", "N"),
    (9, "W-024", "P0", "Phase 0", "A Skills", "Week 1–2",
     "daroom-skills/evals/golden-tickets/ with the first 20 fixtures: good / bad / unsourced / adversarial.",
     "CTO + eng", "W-010",
     "20 fixtures in git. Provenance is a critical (all-pass) criterion.",
     "N", "Y"),
    (10, "W-012", "P0", "Phase 0", "B Verification", "Week 0–1",
     "GitLab CI runs tests on every merge request, even if the suite is nearly empty. Build-only is not enough.",
     "eng", "—",
     "A failing test fails the MR. An MR with no test job is impossible.",
     "Y", "Y"),
    (11, "W-013", "P0", "Phase 0", "B Verification", "Week 1–2",
     "Test-count guard: pipeline fails if the suite shrinks without escape label allow-test-shrink.",
     "eng", "W-012",
     "Deleting tests without the label is red.",
     "N", "N"),
    (12, "W-016", "P0", "Phase 0", "C DART", "Week 1",
     "Add pre-TODO states: Draft → Spec Review → Ready for CTO → TODO. Keep existing TODO → In Progress → Review → Ready to Release → Done.",
     "eng", "W-003",
     "Developers never need the three new states. TODO still means approved, ready to work.",
     "Y", "N"),
    (13, "W-017", "P0", "Phase 0", "C DART", "Week 1",
     "Custom fields: Repo (select), Source (URL), Release Pair (text), Needs Confirmation (checkbox), Sentry Fingerprint (text).",
     "eng", "W-003",
     "Fields exist on create/edit screens for Task and Bug.",
     "Y", "N"),
    (14, "W-018", "P0", "Phase 0", "C DART", "Week 1",
     "Labels: domain:* (8 DART domains), src:product/sentry/research, agent-drafted, ready-for-agent, needs-breakdown. Reserve flag:<name>.",
     "eng", "W-003",
     "Filters work. ready-for-agent is not the same as TODO.",
     "Y", "N"),
    (15, "W-021", "P0", "Phase 0", "D Identity", "Week 1",
     "Per-agent accounts (not one shared super-bot): Analyst, Spec Writer, Reviewer, Refiner, coding agent. Assignee stays a human.",
     "platform", "W-001",
     "Each account exists. Scopes match the permission matrix. Spec Writer cannot transition to TODO.",
     "Y", "Y"),
    (16, "W-019", "P0", "Phase 0", "C DART", "Week 1–2",
     "Workflow permission: only the CTO may transition Ready for CTO → TODO. No agent account has this transition.",
     "CTO", "W-016, W-021",
     "A Spec Writer token attempting the transition is rejected.",
     "Y", "N"),
    (17, "W-020", "P0", "Phase 0", "D Identity", "Week 1–2",
     "Create Jira project DPROD. Month-one statuses: Inbox → Triage → Discovery → Ready for Decision → Committed → In Delivery → Validating → Done, plus Parked and Dropped.",
     "CPO + CTO", "W-001",
     "Board usable. Fast path Triage → Committed documented. If DPROD slips, do not delay W-016/W-017.",
     "N", "Y"),
    (18, "W-022", "P0", "Phase 0", "D Identity", "Week 2",
     "DPROD resolutions and typed fields (Research Doc, Design, Success Criteria, Decision Record, Validation Report). Blocked is a flag, not a status.",
     "CPO", "W-020",
     "Leaving Ready for Decision requires Success Criteria. Commitment writes a Decision Record.",
     "N", "N"),
    (19, "W-023", "P0", "Phase 0", "D Identity", "Week 2",
     "Decision Record template in the Drive parent folder. Rocket.Chat #agent-runs for dead letters. Chat is not the system of record.",
     "CPO + platform", "W-002",
     "Template exists. Channel exists.",
     "N", "Y"),
    (20, "W-025", "P0", "Phase 0", "Exit", "Week 2",
     "EXIT Phase 0: one item through the full flow manually. CPO triage + joint decision + human-written DART ticket the CTO approves in ~2 minutes.",
     "CPO + CTO", "W-010, W-016–W-023",
     "If humans cannot do this, do not add agents. Do not start W-040 until this is Done.",
     "Y", "N"),
    (21, "W-030", "P1", "Phase 1", "Control plane", "Week 2–3",
     "LLM gateway (LiteLLM or Portkey) in front of model keys. Cost, routing, logs. Do not send prescription/patient content through an unreviewed vendor.",
     "platform", "—",
     "Cursor/Hermes point at the gateway, not at provider keys on laptops.",
     "N", "Y"),
    (22, "W-031", "P1", "Phase 1", "Control plane", "Week 3",
     "Langfuse (self-host) project for ticket-pipeline traces: prompt, tools, ticket key, model+skill pin, pass/fail.",
     "platform", "W-030",
     "One Spec Writer/Refiner run leaves a trace.",
     "N", "N"),
    (23, "W-032", "P1", "Phase 1", "Control plane", "Week 3",
     "MCP hub, few servers: Jira (Analyst read; Writer/Refiner write pre-TODO), Drive read, Figma read. No GitHub/Slack/Notion in case.",
     "platform", "W-001, W-002",
     "Each agent has ≤5 tools.",
     "N", "Y"),
    (24, "W-033", "P1", "Phase 1", "Refiner", "Week 3",
     "dart-ticket-contract/scripts/validate.py: required headings, non-empty خارج از محدوده, repo+surface, منبع URL, Needs Confirmation mirrors نیاز به تأیید.",
     "eng", "W-010",
     "Exit 0 / nonzero with missing sections. Reviewer and Refiner run this script; they do not re-prompt it.",
     "N", "Y"),
    (25, "W-041", "P1", "Phase 1", "Refiner", "Week 3",
     "Skills: dart-definition-of-ready, dart-acceptance-criteria. Only after dart-ticket-contract has an owner and a passing example.",
     "eng", "W-010, W-025",
     "Skills in git, golden examples, owners set.",
     "N", "N"),
    (26, "W-040", "P1", "Phase 1", "Refiner", "Week 3",
     "Refiner worker on Hermes local, polling. Input: existing tickets. Output: contract-compliant edit + diff. Does not create tickets. Does not mark Ready.",
     "platform", "W-025, W-021, W-033, W-041",
     "Twenty consecutive refined tickets exist.",
     "Y", "N"),
    (27, "W-042", "P1", "Phase 1", "Refiner", "Week 3–4",
     "Shadow mode: CTO accepts/rejects Refiner output. Kickbacks become a skill patch or golden-ticket fixture in the same week.",
     "CTO", "W-040",
     "Feedback loop is a merge request, not a chat.",
     "Y", "N"),
    (28, "W-043", "P1", "Phase 1", "Exit", "Week 4",
     "EXIT Phase 1: first-pass acceptance ≥70% on twenty consecutive tickets, and CTO review time per ticket not above baseline.",
     "CTO", "W-040, W-004",
     "Number written down. 50–70% hold and fix skills. <50% for two weeks: stop.",
     "Y", "N"),
    (29, "W-050", "P2", "Phase 2", "Workflow A", "Week 5",
     "Intent-object schema (JSON) and Analyst skills: dart-domain-routing, dart-uncertainty. Analyst reads sources; does not write Jira issues.",
     "eng", "W-043",
     "Schema in daroom-skills. Analyst emits unknowns as a first-class list.",
     "Y", "N"),
    (30, "W-051", "P2", "Phase 2", "Workflow A", "Week 5",
     "Spec Writer: dart-naming / dart-split. Writes Draft issues via MCP. Never sets sprint, priority rank, or Ready.",
     "eng", "W-050, W-017",
     "A Committed item with needs-breakdown produces Draft tickets with labels and fields.",
     "Y", "N"),
    (31, "W-052", "P2", "Phase 2", "Workflow A", "Week 5–6",
     "Reviewer agent. Mechanical DoR + adversarial read. Kickback to Writer, cap two iterations, then remaining defects go to نیاز به تأیید.",
     "platform", "W-041, W-051",
     "Incomplete tickets never reach Ready for CTO.",
     "Y", "N"),
    (32, "W-053", "P2", "Phase 2", "Workflow A", "Week 5–6",
     "Intake adapter: poll Jira every few minutes for needs-breakdown. Manual point-at-this-doc is the same pipeline. Webhooks wait.",
     "platform", "W-051",
     "Idempotent on epic key + intent hash. Dead-letter to #agent-runs.",
     "Y", "N"),
    (33, "W-054", "P2", "Phase 2", "Workflow A", "Week 6",
     "Job queue: retry ≠ second ticket; Spec Writer crash leaves the issue in Draft; CTO cannot approve a half-written spec.",
     "platform", "W-053",
     "Chaos test: kill Writer mid-run, no Ready-for-CTO ticket appears.",
     "Y", "N"),
    (34, "W-055", "P2", "Phase 2", "Workflow A", "Week 6",
     "Domain-scoped context: brand Trust rules always; domain map / strategy pillar / data-model slice by domain:*. Do not dump the brand guide into every run.",
     "eng", "W-018, W-002",
     "Token budget per run is a slice, not the corpus.",
     "N", "Y"),
    (35, "W-056", "P2", "Phase 2", "Codebase skills", "Week 3–6",
     "Codebase skills in product repos: daroom-backend-map, daroom-data-model, daroom-frontend-map, daroom-test-conventions, daroom-branch-mr.",
     "eng", "W-014",
     "Coding agents can name modules and data-model fields without folklore. Can start during Phase 1.",
     "N", "Y"),
    (36, "W-057", "P2", "Phase 2", "Codebase skills", "Week 6",
     "MR evidence pack required: commands, test output or 'no tests existed, added N', معیار پذیرش checklist, model + skill snapshot.",
     "eng", "W-012, W-056",
     "Template in daroom-branch-mr.",
     "N", "N"),
    (37, "W-058", "P2", "Phase 2", "Exit", "Week 7",
     "EXIT Phase 2: first-pass ≥70% sustained three weeks, AND Decision → Specification cycle time down vs W-004.",
     "CTO", "W-052",
     "If cycle time has not moved after a month of Phase 2, stop expanding.",
     "Y", "N"),
    (38, "W-070", "P3", "Phase 3", "Sentry", "Week 5–8",
     "Sentry hardening BEFORE any ticket adapter: environment tags, release on every deploy, frontend source maps, existing noise ignored once.",
     "eng", "—",
     "Production filter is a trustworthy tag query. Do not ship the adapter until this is Done.",
     "Y", "Y"),
    (39, "W-074", "P3", "Phase 3", "Sentry", "Week 8–9",
     "Workflow B adapter: eligibility (first-seen prod, threshold, or regression). Dedup on Sentry Fingerprint. Propose severity; CTO sets priority. No automated fix.",
     "platform", "W-058, W-070, W-017",
     "Two weeks with zero duplicate tickets and no ticket the CTO calls spam.",
     "Y", "N"),
    (40, "W-080", "P3", "Phase 4", "Dispatch", "Week 10+",
     "Pick one async coding runtime (Cursor Cloud if the team is already in Cursor; else Claude Code remote or Devin). Human IDEs may stay mixed.",
     "CTO", "W-058",
     "Runtime can boot via scripts/dev, cannot merge, is invocable headlessly.",
     "Y", "N"),
    (41, "W-081", "P3", "Phase 4", "Dispatch", "Week 10+",
     "Poll ready-for-agent AND status TODO. Coding agent opens branch <type>/DART-<key>-<slug>. MR title = ticket title.",
     "platform", "W-080, P1–P3 floors",
     "Last human trigger (paste a Jira link) is gone. CTO can still approve without the label.",
     "Y", "N"),
    (42, "W-082", "P3", "Phase 4", "Dispatch", "Week 10+",
     "Release-pair check at Ready to Release: if Release Pair is set, fail deploy until sibling is also Ready to Release.",
     "eng", "W-017",
     "Pipeline message names the missing sibling.",
     "N", "Y"),
    (43, "W-083", "P3", "Phase 4", "Dispatch", "Week 10+",
     "Risk-tiered review: order/payment/allocation/pricing/prescription diffs need a human on the diff. Agent never merges.",
     "CTO", "W-081",
     "Written table. Enforced as CODEOWNERS or required reviewers, not as a prompt.",
     "N", "N"),
]

DEFERRED = [
    ("D-01", "Trunk-based development + feature flags",
     "No flag infrastructure. Ticket contract already reserves flag:<name>. Revisit with open-branch and conflict data."),
    ("D-02", "Automated Sentry fixing / Seer auto-PR",
     "Sentry says what broke, not رفتار درست. Highest-risk artifact in a pharmacy order flow."),
    ("D-03", "PostHog query for Validating",
     "Validating stays human-driven. Agent only compares the report to frozen Success Criteria."),
    ("D-04", "Content, CRM, in-product medical guidance",
     "Phase-one safety property (no user-facing agent output) would end. Needs a pharmacist in the review design."),
    ("D-05", "Jira/Sentry webhooks",
     "Polling is correct at 20–30 tickets/week. Switch when Hermes is a server and Phase 2 is trusted."),
    ("D-06", "DPROD status Shaping",
     "Add when you can point at items that were validated but not yet specified."),
    ("D-07", "Linear, Slack-as-replacement, Datadog, Notion, Kubernetes-for-AI, second analytics product",
     "Fail the system-of-record / choke-point / evidence test at this size."),
    ("D-08", "Company-wide mandate, AI usage in performance reviews",
     "Infrastructure and a working intake loop come first."),
]

STOPS = [
    ("S-01", "First-pass acceptance < 50% for two consecutive weeks", "Halt expansion. Fix the contract."),
    ("S-02", "Any agent-created ticket reaching implementation contains an invented product rule", "Halt. One occurrence. Safety property failed."),
    ("S-03", "Duplicate or spam Sentry tickets after dedup has shipped", "Halt Workflow B. Restore trust before creating more tickets."),
    ("S-04", "Cycle time not improved once Phase 2 has run a month", "Halt expansion. Reassess whether Decision → Spec actually moved."),
    ("S-05", "CTO review time per ticket exceeds baseline rather than falling", "Halt. The program moved work without shrinking it."),
]

THIS_WEEK = ["W-001", "W-010", "W-004", "W-003", "W-012", "W-002"]

HEADERS = [
    "☑", "Status", "ID", "Band", "Phase", "Group", "When", "Work", "Owner",
    "Depends on", "Done when", "Critical path", "Parallel OK",
    "Started", "Finished", "Notes",
]


def font(name="Calibri", size=11, bold=False, color=INK, italic=False):
    return Font(name=name, size=size, bold=bold, color=color, italic=italic)


def fill(hex_color):
    return PatternFill("solid", fgColor=hex_color)


def style_header_row(ws, row, cols, bg=NAVY):
    for col in range(1, cols + 1):
        cell = ws.cell(row, col)
        cell.font = font(size=10, bold=True, color=WHITE)
        cell.fill = fill(bg)
        cell.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
        cell.border = THIN
    ws.row_dimensions[row].height = 28
    ws.auto_filter.ref = f"A{row}:{get_column_letter(cols)}{row}"
    ws.freeze_panes = f"A{row + 1}"


def apply_row_style(ws, row, cols, band=None):
    band_fill = {"P0": P0, "P1": P1, "P2": P2, "P3": P3}.get(band)
    for col in range(1, cols + 1):
        cell = ws.cell(row, col)
        cell.font = font(size=10)
        cell.alignment = WRAP if col in (8, 10, 11, 16) else CENTER
        if col == 8:
            cell.alignment = LEFT
        cell.border = THIN
        if band_fill and col >= 4:
            cell.fill = fill(band_fill)
    ws.row_dimensions[row].height = 48


def status_cf(ws, status_col, start, end, cols):
    letter = get_column_letter(status_col)
    ranges = f"A{start}:{get_column_letter(cols)}{end}"
    rules = [
        (DONE_BG, DONE_FG, f'${letter}{start}="Done"'),
        (PROG_BG, PROG_FG, f'${letter}{start}="In progress"'),
        (BLOCK_BG, BLOCK_FG, f'${letter}{start}="Blocked"'),
        (WAIT_BG, WAIT_FG, f'${letter}{start}="Waiting"'),
    ]
    for bg, fg, formula in rules:
        ws.conditional_formatting.add(
            ranges,
            FormulaRule(formula=[formula], fill=fill(bg), font=font(size=10, color=fg)),
        )


def add_status_dv(ws, start, end, col=2):
    dv = DataValidation(type="list", formula1='"' + ",".join(STATUSES) + '"', allow_blank=False)
    dv.error = "Pick a status from the list"
    dv.errorTitle = "Invalid status"
    dv.prompt = "Not started / In progress / Done / Blocked / Waiting"
    dv.promptTitle = "Status"
    ws.add_data_validation(dv)
    dv.add(f"{get_column_letter(col)}{start}:{get_column_letter(col)}{end}")


def set_widths(ws, widths):
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w


def page_setup(ws, landscape=True, title="Daroom AI-native plan"):
    ws.page_setup.orientation = "landscape" if landscape else "portrait"
    ws.page_setup.fitToPage = True
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.page_setup.paperSize = ws.PAPERSIZE_A4
    ws.page_margins = PageMargins(left=0.4, right=0.4, top=0.6, bottom=0.6)
    ws.oddHeader.left.text = title
    ws.oddFooter.right.text = "Page &P of &N"
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_title_rows = "1:3"


def write_title(ws, text, cols, subtitle=None):
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=cols)
    c = ws.cell(1, 1, text)
    c.font = font(size=16, bold=True, color=NAVY)
    c.alignment = Alignment(vertical="center")
    ws.row_dimensions[1].height = 24
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=cols)
    s = ws.cell(
        2, 1,
        subtitle or "Mark Status. The ☑ column updates itself. Dashboard counts Done vs remaining. Do not start agents until W-025 is Done.",
    )
    s.font = font(size=10, italic=True, color=MUTED)
    s.alignment = WRAP
    ws.row_dimensions[2].height = 32


def work_by_id():
    return {row[1]: row for row in WORK}


def write_work_rows(ws, items, header_row=3):
    cols = len(HEADERS)
    for col, name in enumerate(HEADERS, 1):
        ws.cell(header_row, col, name)
    style_header_row(ws, header_row, cols)

    start = header_row + 1
    for i, item in enumerate(items):
        row = start + i
        seq, wid, band, phase, group, when, work, owner, depends, done, critical, parallel = item
        check_cell = ws.cell(row, 1)
        check_cell.value = f'=IF(B{row}="Done","☑",IF(B{row}="In progress","◐",IF(B{row}="Blocked","☒","☐")))'
        ws.cell(row, 2, "Not started")
        ws.cell(row, 3, wid)
        ws.cell(row, 4, band)
        ws.cell(row, 5, phase)
        ws.cell(row, 6, group)
        ws.cell(row, 7, when)
        ws.cell(row, 8, work)
        ws.cell(row, 9, owner)
        ws.cell(row, 10, depends)
        ws.cell(row, 11, done)
        ws.cell(row, 12, critical)
        ws.cell(row, 13, parallel)
        ws.cell(row, 14, None)
        ws.cell(row, 15, None)
        ws.cell(row, 16, None)
        apply_row_style(ws, row, cols, band)
        ws.cell(row, 1).alignment = CENTER
        ws.cell(row, 1).font = font(size=14, bold=True, color=NAVY)
        ws.cell(row, 3).font = font(size=10, bold=True, color=NAVY)
        if critical == "Y":
            ws.cell(row, 12).font = font(size=10, bold=True, color=RED)

    end = start + len(items) - 1
    add_status_dv(ws, start, end, 2)
    status_cf(ws, 2, start, end, cols)
    date_dv = DataValidation(type="date", allow_blank=True)
    ws.add_data_validation(date_dv)
    date_dv.add(f"N{start}:O{end}")
    for r in range(start, end + 1):
        ws.cell(r, 14).number_format = "YYYY-MM-DD"
        ws.cell(r, 15).number_format = "YYYY-MM-DD"
    ws.auto_filter.ref = f"A{header_row}:{get_column_letter(cols)}{end}"
    return start, end


def build_checklist():
    wb = Workbook()

    # --- Readme ---
    ws = wb.active
    ws.title = "00-How-to-use"
    write_title(ws, "Daroom AI-native implementation checklist", 6,
                "Excel companion to docs/plan. Source of work IDs: 00-priority.md. How-to: 01-implementation-guide.md.")
    how = [
        ("How to use",
         "Change Status (column B) on any sheet. The ☑ column is a formula. Dashboard and phase counts update from 03-All-items."),
        ("This week",
         "Start W-001 (Jira), W-010 (skills repo), and W-004 (baseline) on day one. They do not depend on each other. Then W-003, W-012, W-002 if Jira is readable."),
        ("Hard gates",
         "Do not start W-040 (Refiner) until W-025 is Done. Do not start W-080 (auto-dispatch) until Phases 1–3 held their floors. Do not ship Workflow B until W-070 Sentry tags are trustworthy."),
        ("Status values",
         "Not started · In progress · Done · Blocked (cannot proceed) · Waiting (blocked on a dependency that is in progress)."),
        ("Owners",
         "CTO · CPO · eng (any engineer who can change DART/GitLab/CI) · platform (Hermes, MCP, gateway). Combined owners share the row."),
        ("Critical path",
         "Y means the next phase cannot start without this item. Parallel OK = Y means it can run beside other items in the same week."),
        ("Do not optimize",
         "Number of AI tools adopted, volume of agent runs, tickets created, unpublished accuracy %."),
        ("Related files",
         "docs/plan/00-priority.md · docs/plan/01-implementation-guide.md · this workbook · ai-native-quality-gates.xlsx"),
    ]
    ws.cell(3, 1, "Topic")
    ws.cell(3, 2, "Instruction")
    style_header_row(ws, 3, 2)
    ws.merge_cells("B3:F3")
    for i, (topic, body) in enumerate(how):
        row = 4 + i
        ws.cell(row, 1, topic).font = font(size=11, bold=True, color=NAVY)
        ws.merge_cells(start_row=row, start_column=2, end_row=row, end_column=6)
        ws.cell(row, 2, body)
        for col in range(1, 7):
            ws.cell(row, col).border = THIN
            ws.cell(row, col).alignment = WRAP
            ws.cell(row, col).fill = fill(ZEBRA if i % 2 else WHITE)
        ws.row_dimensions[row].height = 42
    set_widths(ws, [22, 28, 16, 16, 16, 40])
    page_setup(ws, False)
    ws.freeze_panes = "A4"

    rules = [
        "1. Workflow, not chatbot — event in, artifact out, terminating, reviewable.",
        "2. Automate Decision → Specification first (the two-week front of the three-week cycle).",
        "3. Prove the process with humans before an agent replaces a step. Phase 0 has no agents.",
        "4. No agent output reaches a user in phase one.",
        "5. First-pass acceptance is the control metric: ≥70% expand; 50–70% hold; <50% two weeks stop.",
    ]
    ws.cell(13, 1, "Governing rules").font = font(size=12, bold=True, color=NAVY)
    ws.merge_cells("A13:F13")
    for i, line in enumerate(rules):
        row = 14 + i
        ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=6)
        ws.cell(row, 1, line).font = font(size=10)
        ws.cell(row, 1).alignment = WRAP
        ws.row_dimensions[row].height = 22

    # --- Dashboard ---
    dash = wb.create_sheet("01-Dashboard")
    write_title(dash, "Progress dashboard", 6,
                "Counts read from 03-All-items. Update statuses there or on a phase sheet (keep them in sync: All-items is the source of truth).")
    dash["A3"] = "Phase"
    dash["B3"] = "Total"
    dash["C3"] = "Done"
    dash["D3"] = "In progress"
    dash["E3"] = "Blocked"
    dash["F3"] = "% done"
    style_header_row(dash, 3, 6)
    phases = [
        ("Phase 0", "Phase 0"),
        ("Phase 1", "Phase 1"),
        ("Phase 2", "Phase 2"),
        ("Phase 3", "Phase 3"),
        ("Phase 4", "Phase 4"),
    ]
    # All-items data starts row 4. We'll write All-items next; formulas use that sheet.
    for i, (label, phase) in enumerate(phases):
        row = 4 + i
        dash.cell(row, 1, label)
        dash.cell(row, 2, f'=COUNTIF(\'03-All-items\'!E:E,A{row})')
        dash.cell(row, 3, f'=COUNTIFS(\'03-All-items\'!E:E,A{row},\'03-All-items\'!B:B,"Done")')
        dash.cell(row, 4, f'=COUNTIFS(\'03-All-items\'!E:E,A{row},\'03-All-items\'!B:B,"In progress")')
        dash.cell(row, 5, f'=COUNTIFS(\'03-All-items\'!E:E,A{row},\'03-All-items\'!B:B,"Blocked")')
        dash.cell(row, 6, f'=IF(B{row}=0,"—",C{row}/B{row})')
        dash.cell(row, 6).number_format = "0%"
        for col in range(1, 7):
            dash.cell(row, col).border = THIN
            dash.cell(row, col).alignment = CENTER
            dash.cell(row, col).font = font(size=11)
        dash.cell(row, 1).alignment = LEFT
        dash.row_dimensions[row].height = 22

    dash.cell(9, 1, "All items")
    dash.cell(9, 2, "=COUNTA('03-All-items'!C4:C200)")
    dash.cell(9, 3, '=COUNTIF(\'03-All-items\'!B:B,"Done")')
    dash.cell(9, 4, '=COUNTIF(\'03-All-items\'!B:B,"In progress")')
    dash.cell(9, 5, '=COUNTIF(\'03-All-items\'!B:B,"Blocked")')
    dash.cell(9, 6, '=IF(B9=0,"—",C9/B9)')
    dash.cell(9, 6).number_format = "0%"
    for col in range(1, 7):
        dash.cell(9, col).border = THIN
        dash.cell(9, col).font = font(size=11, bold=True)
        dash.cell(9, col).fill = fill(ZEBRA)
        dash.cell(9, col).alignment = CENTER
    dash.cell(9, 1).alignment = LEFT

    dash.cell(11, 1, "Critical-path remaining")
    dash.merge_cells("A11:F11")
    dash.cell(11, 1).font = font(size=12, bold=True, color=NAVY)
    dash.cell(12, 1, "ID")
    dash.cell(12, 2, "Work")
    dash.cell(12, 3, "Owner")
    dash.cell(12, 4, "Status")
    dash.cell(12, 5, "Depends on")
    dash.cell(12, 6, "When")
    style_header_row(dash, 12, 6, NAVY2)
    # List critical items that are not done — formula-based helper table on the right, static list of IDs with VLOOKUP
    crit_ids = [w[1] for w in WORK if w[10] == "Y"]
    for i, wid in enumerate(crit_ids):
        row = 13 + i
        dash.cell(row, 1, wid)
        dash.cell(row, 2, f'=IFERROR(INDEX(\'03-All-items\'!H:H,MATCH(A{row},\'03-All-items\'!C:C,0)),"")')
        dash.cell(row, 3, f'=IFERROR(INDEX(\'03-All-items\'!I:I,MATCH(A{row},\'03-All-items\'!C:C,0)),"")')
        dash.cell(row, 4, f'=IFERROR(INDEX(\'03-All-items\'!B:B,MATCH(A{row},\'03-All-items\'!C:C,0)),"")')
        dash.cell(row, 5, f'=IFERROR(INDEX(\'03-All-items\'!J:J,MATCH(A{row},\'03-All-items\'!C:C,0)),"")')
        dash.cell(row, 6, f'=IFERROR(INDEX(\'03-All-items\'!G:G,MATCH(A{row},\'03-All-items\'!C:C,0)),"")')
        for col in range(1, 7):
            dash.cell(row, col).border = THIN
            dash.cell(row, col).alignment = WRAP
            dash.cell(row, col).font = font(size=10)
        dash.row_dimensions[row].height = 36
    crit_end = 12 + len(crit_ids)
    dash.conditional_formatting.add(
        f"A13:F{crit_end}",
        FormulaRule(formula=['$D13="Done"'], fill=fill(DONE_BG), font=font(size=10, color=DONE_FG)),
    )
    dash.conditional_formatting.add(
        f"A13:F{crit_end}",
        FormulaRule(formula=['$D13="Blocked"'], fill=fill(BLOCK_BG), font=font(size=10, color=BLOCK_FG)),
    )
    dash.conditional_formatting.add(
        f"A13:F{crit_end}",
        FormulaRule(formula=['$D13="In progress"'], fill=fill(PROG_BG), font=font(size=10, color=PROG_FG)),
    )

    gates_row = crit_end + 2
    dash.cell(gates_row, 1, "Hard gates")
    dash.merge_cells(start_row=gates_row, start_column=1, end_row=gates_row, end_column=6)
    dash.cell(gates_row, 1).font = font(size=12, bold=True, color=NAVY)
    dash.cell(gates_row + 1, 1, "Gate")
    dash.cell(gates_row + 1, 2, "Required item")
    dash.cell(gates_row + 1, 3, "Status")
    dash.cell(gates_row + 1, 4, "Unlocked?")
    style_header_row(dash, gates_row + 1, 4, NAVY2)
    gates = [
        ("Start Refiner (W-040)", "W-025"),
        ("Start Workflow A (W-050)", "W-043"),
        ("Start Workflow B adapter (W-074)", "W-070"),
        ("Start auto-dispatch (W-080)", "W-058"),
    ]
    for i, (gate, req) in enumerate(gates):
        row = gates_row + 2 + i
        dash.cell(row, 1, gate)
        dash.cell(row, 2, req)
        dash.cell(row, 3, f'=IFERROR(INDEX(\'03-All-items\'!B:B,MATCH(B{row},\'03-All-items\'!C:C,0)),"")')
        dash.cell(row, 4, f'=IF(C{row}="Done","YES — gate open","NO — do not start")')
        for col in range(1, 5):
            dash.cell(row, col).border = THIN
            dash.cell(row, col).alignment = WRAP
            dash.cell(row, col).font = font(size=10)
        dash.row_dimensions[row].height = 24
    g_start = gates_row + 2
    g_end = g_start + len(gates) - 1
    dash.conditional_formatting.add(
        f"A{g_start}:D{g_end}",
        FormulaRule(formula=[f'$C{g_start}="Done"'], fill=fill(DONE_BG), font=font(size=10, color=DONE_FG)),
    )
    dash.conditional_formatting.add(
        f"A{g_start}:D{g_end}",
        FormulaRule(formula=[f'$C{g_start}<>"Done"'], fill=fill(BLOCK_BG), font=font(size=10, color=BLOCK_FG)),
    )

    own_row = g_end + 2
    dash.cell(own_row, 1, "Load by owner (not-done items)")
    dash.merge_cells(start_row=own_row, start_column=1, end_row=own_row, end_column=6)
    dash.cell(own_row, 1).font = font(size=12, bold=True, color=NAVY)
    dash.cell(own_row + 1, 1, "Owner")
    dash.cell(own_row + 1, 2, "Open items")
    style_header_row(dash, own_row + 1, 2, NAVY2)
    for i, owner in enumerate(["CTO", "CPO", "eng", "platform"]):
        row = own_row + 2 + i
        dash.cell(row, 1, owner)
        dash.cell(row, 2, f'=COUNTIFS(\'03-All-items\'!I:I,"*"&A{row}&"*",\'03-All-items\'!B:B,"<>Done")')
        for col in range(1, 3):
            dash.cell(row, col).border = THIN
            dash.cell(row, col).font = font(size=11)
            dash.cell(row, col).alignment = CENTER if col == 2 else LEFT
        dash.row_dimensions[row].height = 22

    set_widths(dash, [36, 56, 16, 22, 28, 16])
    page_setup(dash, True, "Dashboard")

    # --- This week ---
    week = wb.create_sheet("02-This-week")
    write_title(week, "This week — 20 Sep 2026", 8,
                "Three independent P0 items on day one, then the next three if Jira is readable. Check Status here AND on 03-All-items (All-items is canonical).")
    lookup = work_by_id()
    week_items = [lookup[i] for i in THIS_WEEK]
    write_work_rows(week, week_items)
    set_widths(week, [5, 14, 10, 8, 12, 16, 12, 55, 14, 16, 40, 12, 12, 12, 12, 24])
    page_setup(week, True, "This week")
    week["A11"] = "Day-one parallel set: W-001, W-010, W-004. Then W-003 (needs Jira), W-012 (CI, no Jira), W-002 (Drive)."
    week.merge_cells("A11:P11")
    week["A11"].font = font(size=10, italic=True, color=MUTED)

    # --- All items ---
    alls = wb.create_sheet("03-All-items")
    write_title(alls, "All work items — source of truth", 16,
                "Change Status here. Phase sheets are filtered copies for printing; if you edit both, All-items wins. Critical path = Y must finish before the next phase.")
    write_work_rows(alls, WORK)
    set_widths(alls, [5, 14, 10, 8, 12, 16, 12, 55, 16, 20, 42, 12, 12, 12, 12, 24])
    page_setup(alls, True, "All items")

    # Phase sheets
    phase_map = [
        ("04-Phase-0", "Phase 0", "Phase 0 — foundations (no agents)", "Exit: W-025 manual dry-run. Groups A–D can run in parallel after W-001 / W-010 start."),
        ("05-Phase-1", "Phase 1", "Phase 1 — Refiner", "Exit: W-043 ≥70% first-pass on 20 tickets. Do not start until W-025 is Done."),
        ("06-Phase-2", "Phase 2", "Phase 2 — Workflow A", "Exit: W-058 ≥70% for three weeks AND Decision→Spec cycle time down. Do not start until W-043 is Done."),
        ("07-Phase-3-4", None, "Phase 3–4 — Sentry then auto-dispatch", "W-070 can run during Phase 2. W-074 waits for W-070 and W-058. W-080 waits until floors held."),
    ]
    for name, phase, title, sub in phase_map:
        ws = wb.create_sheet(name)
        write_title(ws, title, 16, sub)
        if phase:
            items = [w for w in WORK if w[3] == phase]
        else:
            items = [w for w in WORK if w[3] in ("Phase 3", "Phase 4")]
        write_work_rows(ws, items)
        set_widths(ws, [5, 14, 10, 8, 12, 16, 12, 55, 16, 20, 42, 12, 12, 12, 12, 24])
        page_setup(ws, True, title)

    # Deferred
    defer = wb.create_sheet("08-Deferred")
    write_title(defer, "Deferred — do not pull into phase one", 4,
                "These are explicit non-goals. Revisit only when the named evidence exists.")
    for col, h in enumerate(["ID", "Work", "Why it waits", "Revisit when"], 1):
        defer.cell(3, col, h)
    style_header_row(defer, 3, 4)
    revisit = {
        "D-01": "Open-branch count and merge-conflict data after Phase 4, plus flag infrastructure.",
        "D-02": "After CI actually tests and رفتار درست is a recorded product rule, not a guess from a stack trace.",
        "D-03": "When Validating volume justifies PostHog MCP and Success Criteria stay frozen.",
        "D-04": "When a pharmacist is in the review design and user-facing guardrails exist.",
        "D-05": "When Hermes is a server and Phase 2 is trusted.",
        "D-06": "When you can point at items that were validated but not yet specified.",
        "D-07": "Never at this size, unless a named pain appears.",
        "D-08": "After the intake loop works without a mandate.",
    }
    for i, (did, work, why) in enumerate(DEFERRED):
        row = 4 + i
        defer.cell(row, 1, did)
        defer.cell(row, 2, work)
        defer.cell(row, 3, why)
        defer.cell(row, 4, revisit[did])
        for col in range(1, 5):
            defer.cell(row, col).border = THIN
            defer.cell(row, col).alignment = WRAP
            defer.cell(row, col).font = font(size=10)
            defer.cell(row, col).fill = fill(DEF)
        defer.cell(row, 1).font = font(size=10, bold=True, color=NAVY)
        defer.row_dimensions[row].height = 48
    set_widths(defer, [10, 55, 70, 55])
    page_setup(defer, True, "Deferred")

    # Stop conditions
    stop = wb.create_sheet("09-Stop-conditions")
    write_title(stop, "Stop conditions — halt expansion if any fire", 5,
                "From docs/08. Check Fired? each week. One invented product rule in an implemented ticket is enough.")
    for col, h in enumerate(["ID", "Condition", "Action", "Fired?", "Date / evidence"], 1):
        stop.cell(3, col, h)
    style_header_row(stop, 3, 5)
    for i, (sid, cond, action) in enumerate(STOPS):
        row = 4 + i
        stop.cell(row, 1, sid)
        stop.cell(row, 2, cond)
        stop.cell(row, 3, action)
        stop.cell(row, 4, "No")
        stop.cell(row, 5, None)
        for col in range(1, 6):
            stop.cell(row, col).border = THIN
            stop.cell(row, col).alignment = WRAP
            stop.cell(row, col).font = font(size=10)
        stop.cell(row, 1).font = font(size=10, bold=True, color=RED)
        stop.row_dimensions[row].height = 36
    dv = DataValidation(type="list", formula1='"No,Yes"', allow_blank=False)
    stop.add_data_validation(dv)
    dv.add("D4:D8")
    stop.conditional_formatting.add(
        "A4:E8",
        FormulaRule(formula=['$D4="Yes"'], fill=fill(BLOCK_BG), font=font(size=10, color=BLOCK_FG)),
    )
    set_widths(stop, [10, 70, 55, 12, 28])
    page_setup(stop, True, "Stop conditions")
    stop["A10"] = "Anti-metrics (do not optimize): number of AI tools adopted · volume of agent runs · tickets created · unpublished accuracy %."
    stop.merge_cells("A10:E10")
    stop["A10"].font = font(size=10, italic=True, color=MUTED)

    # Calendar
    cal = wb.create_sheet("10-Calendar")
    write_title(cal, "Suggested calendar (slide dates, not order)", 5,
                "Durations from docs/08. If week 4 is 65% first-pass, the CTO decides within two weeks: fix the contract, or hold.")
    for col, h in enumerate(["Week", "Focus", "Must-exit item", "Exit meaning", "Done?"], 1):
        cal.cell(3, col, h)
    style_header_row(cal, 3, 5)
    calendar = [
        ("Week 0", "W-001, W-010, W-004 in parallel", "Jira readable; skills repo exists; baseline numbers exist", "Blockers unblocked", "Not started"),
        ("Week 1–2", "Rest of Phase 0", "W-025", "Manual dry-run passes", "Not started"),
        ("Week 3", "Phase 1 Refiner", "W-040 sample of 20", "Twenty refined tickets exist", "Not started"),
        ("Week 4", "Hold or expand", "W-043", "≥70% first-pass or fix contract", "Not started"),
        ("Week 5–7", "Phase 2 Workflow A + W-070 Sentry tags in parallel", "W-058", "≥70% for 3 weeks and cycle time down", "Not started"),
        ("Week 8–9", "Phase 3 adapter", "W-074", "Zero duplicate Sentry tickets", "Not started"),
        ("Week 10+", "Phase 4 only if floors held", "W-081", "Coding agent picks up ready-for-agent", "Not started"),
    ]
    for i, rowv in enumerate(calendar):
        row = 4 + i
        for col, val in enumerate(rowv, 1):
            cal.cell(row, col, val)
            cal.cell(row, col).border = THIN
            cal.cell(row, col).alignment = WRAP
            cal.cell(row, col).font = font(size=10)
        cal.row_dimensions[row].height = 36
    dv = DataValidation(type="list", formula1='"' + ",".join(STATUSES) + '"', allow_blank=False)
    cal.add_data_validation(dv)
    dv.add("E4:E10")
    status_cf(cal, 5, 4, 10, 5)
    set_widths(cal, [14, 55, 22, 42, 14])
    page_setup(cal, True, "Calendar")

    for ws in wb.worksheets:
        ws.sheet_view.showGridLines = False
        ws.sheet_properties.tabColor = NAVY

    path = OUT_DIR / "ai-native-implementation-checklist.xlsx"
    wb.save(path)
    return path


def build_quality():
    wb = Workbook()

    # Instructions
    ws = wb.active
    ws.title = "00-How-to-use"
    write_title(ws, "Daroom quality gates and baseline tracker", 6,
                "Fill the baseline BEFORE W-016 changes Jira. Weekly metrics start in Phase 1. First-pass log is the control variable.")
    rows = [
        ("01-Baseline-cycle-time", "Record 8–12 recently shipped items. Dates per stage. This is W-004 part 1."),
        ("02-Baseline-ticket-audit", "Score 20 recent DART tickets against Definition of Ready. This is W-004 part 3. Do it before the board changes."),
        ("03-Weekly-metrics", "One row per week from Phase 1 onward. First-pass rate drives expand / hold / stop."),
        ("04-First-pass-log", "One row per agent-drafted ticket the CTO reviews. Material edit = scope, acceptance criteria, or technical touchpoints."),
        ("05-Exit-criteria", "Phase exits. Mark met/not met with the evidence link."),
        ("06-Developer-pulse", "Ask in Phase 1 whether incoming tickets are better. If not, metrics will not save the program."),
    ]
    ws.cell(3, 1, "Sheet")
    ws.cell(3, 2, "What to do")
    style_header_row(ws, 3, 2)
    ws.merge_cells("B3:F3")
    for i, (sheet, body) in enumerate(rows):
        row = 4 + i
        ws.cell(row, 1, sheet).font = font(size=10, bold=True, color=NAVY)
        ws.merge_cells(start_row=row, start_column=2, end_row=row, end_column=6)
        ws.cell(row, 2, body)
        for col in range(1, 7):
            ws.cell(row, col).border = THIN
            ws.cell(row, col).alignment = WRAP
            ws.cell(row, col).fill = fill(ZEBRA if i % 2 else WHITE)
        ws.row_dimensions[row].height = 32
    set_widths(ws, [28, 40, 16, 16, 16, 24])
    page_setup(ws, False, "Quality gates")
    ws.freeze_panes = "A4"

    # Cycle time
    ct = wb.create_sheet("01-Baseline-cycle-time")
    write_title(ct, "Baseline cycle time (W-004)", 10,
                "Pick recently shipped work. Leave a cell blank if the stage was never recorded. Days columns are formulas.")
    headers = [
        "Item / ticket", "Signal date", "Insight date", "Decision date",
        "Spec ready date", "Merged date", "Days Signal→Insight",
        "Days Decision→Spec", "Days Spec→Merged", "Days idea→ship",
    ]
    for col, h in enumerate(headers, 1):
        ct.cell(3, col, h)
    style_header_row(ct, 3, 10)
    for i in range(12):
        row = 4 + i
        ct.cell(row, 1, "")
        for col in range(2, 7):
            ct.cell(row, col).number_format = "YYYY-MM-DD"
        ct.cell(row, 7, f'=IF(OR(B{row}="",C{row}=""),"",C{row}-B{row})')
        ct.cell(row, 8, f'=IF(OR(D{row}="",E{row}=""),"",E{row}-D{row})')
        ct.cell(row, 9, f'=IF(OR(E{row}="",F{row}=""),"",F{row}-E{row})')
        ct.cell(row, 10, f'=IF(OR(B{row}="",F{row}=""),"",F{row}-B{row})')
        for col in range(1, 11):
            ct.cell(row, col).border = THIN
            ct.cell(row, col).alignment = CENTER
            ct.cell(row, col).font = font(size=10)
        ct.row_dimensions[row].height = 22
    date_dv = DataValidation(type="date", allow_blank=True)
    ct.add_data_validation(date_dv)
    date_dv.add("B4:F15")
    for col, label in enumerate(["Median Signal→Insight", "Median Decision→Spec", "Median Spec→Merged", "Median idea→ship"], 1):
        ct.cell(17, col * 2 - 1, label).font = font(size=10, bold=True, color=NAVY)
        cell = ct.cell(17, col * 2)
        cols = {1: "G", 2: "H", 3: "I", 4: "J"}[col]
        cell.value = f"=IFERROR(MEDIAN({cols}4:{cols}15),\"\")"
        cell.font = font(size=12, bold=True, color=TEAL)
        cell.number_format = "0.0"
    ct.cell(19, 1, "Hours/week currently spent writing tickets (W-004 part 2)")
    ct.merge_cells("A19:C19")
    ct.cell(19, 1).font = font(size=10, bold=True, color=NAVY)
    ct.cell(19, 4, None)
    ct.cell(19, 4).number_format = "0.0"
    ct.cell(19, 4).border = THIN
    ct.cell(19, 5, "hours")
    set_widths(ct, [22, 14, 14, 14, 16, 14, 20, 20, 18, 16])
    page_setup(ct, True, "Baseline cycle time")

    # Ticket audit
    au = wb.create_sheet("02-Baseline-ticket-audit")
    write_title(au, "Baseline ticket audit — 20 recent DART tickets (W-004)", 14,
                "Score Yes/No. Overall is a formula: all eight Definition of Ready items must be Yes (Figma required only if design is involved).")
    audit_h = [
        "#", "Ticket key", "Title", "Layer 1 complete",
        "AC checkable pass/fail", "خارج از محدوده non-trivial",
        "Repo + surface named", "انتظار تست present",
        "منبع reachable", "نیاز به تأیید empty",
        "Labels (domain/src)", "Figma if design",
        "DoR pass?", "Notes",
    ]
    for col, h in enumerate(audit_h, 1):
        au.cell(3, col, h)
    style_header_row(au, 3, 14)
    yn = DataValidation(type="list", formula1='"Yes,No,N/A"', allow_blank=True)
    au.add_data_validation(yn)
    yn.add("D4:L23")
    for i in range(20):
        row = 4 + i
        au.cell(row, 1, i + 1)
        # DoR pass: D-K must be Yes; L Yes or N/A
        au.cell(row, 13, f'=IF(COUNTA(D{row}:K{row})<8,"",IF(AND(D{row}="Yes",E{row}="Yes",F{row}="Yes",G{row}="Yes",H{row}="Yes",I{row}="Yes",J{row}="Yes",K{row}="Yes",OR(L{row}="Yes",L{row}="N/A")),"PASS","FAIL"))')
        for col in range(1, 15):
            au.cell(row, col).border = THIN
            au.cell(row, col).alignment = CENTER
            au.cell(row, col).font = font(size=9)
        au.cell(row, 3).alignment = LEFT
        au.cell(row, 14).alignment = LEFT
        au.row_dimensions[row].height = 22
    au.conditional_formatting.add(
        "A4:N23",
        FormulaRule(formula=['$M4="PASS"'], fill=fill(DONE_BG)),
    )
    au.conditional_formatting.add(
        "A4:N23",
        FormulaRule(formula=['$M4="FAIL"'], fill=fill(BLOCK_BG)),
    )
    au.cell(25, 1, "Pass count")
    au.cell(25, 2, '=COUNTIF(M4:M23,"PASS")')
    au.cell(25, 3, "Fail count")
    au.cell(25, 4, '=COUNTIF(M4:M23,"FAIL")')
    au.cell(25, 5, "Pass rate")
    au.cell(25, 6, '=IF((B25+D25)=0,"",B25/(B25+D25))')
    au.cell(25, 6).number_format = "0%"
    for col in range(1, 7):
        au.cell(25, col).font = font(size=11, bold=True, color=NAVY)
        au.cell(25, col).border = THIN
    au.cell(26, 1, "This pass rate is the honest comparison for agent tickets. Do not compare agent output to a flattering memory of human tickets.")
    au.merge_cells("A26:N26")
    au["A26"].font = font(size=10, italic=True, color=MUTED)
    set_widths(au, [5, 14, 28, 14, 16, 18, 16, 14, 14, 16, 16, 14, 12, 28])
    page_setup(au, True, "Ticket audit")

    # Weekly metrics
    wm = wb.create_sheet("03-Weekly-metrics")
    write_title(wm, "Weekly metrics — start in Phase 1", 12,
                "Material first-pass = approved without a change to scope, acceptance criteria, or technical touchpoints. Action is a formula.")
    wh = [
        "Week starting", "Tickets reviewed", "First-pass accepts",
        "First-pass rate", "Avg CTO minutes / ticket", "Baseline minutes",
        "Decision→Spec days", "Baseline Decision→Spec", "Rework (defective spec)",
        "Open branches", "Sentry dupes", "Action",
    ]
    for col, h in enumerate(wh, 1):
        wm.cell(3, col, h)
    style_header_row(wm, 3, 12)
    for i in range(16):
        row = 4 + i
        wm.cell(row, 1).number_format = "YYYY-MM-DD"
        wm.cell(row, 4, f'=IF(OR(B{row}="",C{row}=""),"",C{row}/B{row})')
        wm.cell(row, 4).number_format = "0%"
        wm.cell(row, 12, f'=IF(D{row}="","",IF(D{row}<0.5,"STOP",IF(D{row}<0.7,"HOLD — fix skills","EXPAND")))')
        for col in range(1, 13):
            wm.cell(row, col).border = THIN
            wm.cell(row, col).alignment = CENTER
            wm.cell(row, col).font = font(size=10)
        wm.row_dimensions[row].height = 22
    date_dv = DataValidation(type="date", allow_blank=True)
    wm.add_data_validation(date_dv)
    date_dv.add("A4:A19")
    wm.conditional_formatting.add(
        "A4:L19",
        FormulaRule(formula=['$L4="EXPAND"'], fill=fill(DONE_BG), font=font(size=10, color=DONE_FG)),
    )
    wm.conditional_formatting.add(
        "A4:L19",
        FormulaRule(formula=['$L4="HOLD — fix skills"'], fill=fill(PROG_BG), font=font(size=10, color=PROG_FG)),
    )
    wm.conditional_formatting.add(
        "A4:L19",
        FormulaRule(formula=['$L4="STOP"'], fill=fill(BLOCK_BG), font=font(size=10, color=BLOCK_FG)),
    )
    set_widths(wm, [14, 16, 16, 14, 18, 16, 18, 20, 20, 14, 14, 18])
    page_setup(wm, True, "Weekly metrics")
    wm.cell(21, 1, "≥70% expand · 50–70% hold · <50% for two weeks stop. Claw back a pass if the ticket is later reopened, amended mid-implementation, or produces a defect.")
    wm.merge_cells("A21:L21")
    wm["A21"].font = font(size=10, italic=True, color=MUTED)

    # First-pass log
    fp = wb.create_sheet("04-First-pass-log")
    write_title(fp, "First-pass log — one row per CTO review", 11,
                "Use this in Phase 1 (Refiner) and Phase 2 (new tickets). Wording/typos do not count as material.")
    fh = [
        "Date", "Ticket", "Source (product/sentry/research)", "Agent",
        "CTO minutes", "Material edit?", "What changed (if material)",
        "Invented product rule?", "Claw back later?", "First-pass?", "Notes",
    ]
    for col, h in enumerate(fh, 1):
        fp.cell(3, col, h)
    style_header_row(fp, 3, 11)
    yn = DataValidation(type="list", formula1='"Yes,No"', allow_blank=True)
    fp.add_data_validation(yn)
    yn.add("F4:F53")
    yn2 = DataValidation(type="list", formula1='"Yes,No"', allow_blank=True)
    fp.add_data_validation(yn2)
    yn2.add("H4:I53")
    src = DataValidation(type="list", formula1='"product,sentry,research,human"', allow_blank=True)
    fp.add_data_validation(src)
    src.add("C4:C53")
    ag = DataValidation(type="list", formula1='"Refiner,Spec Writer,Reviewer,none"', allow_blank=True)
    fp.add_data_validation(ag)
    ag.add("D4:D53")
    date_dv = DataValidation(type="date", allow_blank=True)
    fp.add_data_validation(date_dv)
    date_dv.add("A4:A53")
    for i in range(50):
        row = 4 + i
        fp.cell(row, 1).number_format = "YYYY-MM-DD"
        fp.cell(row, 10, f'=IF(F{row}="","",IF(AND(F{row}="No",H{row}<>"Yes",I{row}<>"Yes"),"PASS","FAIL"))')
        for col in range(1, 12):
            fp.cell(row, col).border = THIN
            fp.cell(row, col).alignment = CENTER
            fp.cell(row, col).font = font(size=9)
        fp.cell(row, 7).alignment = LEFT
        fp.cell(row, 11).alignment = LEFT
        fp.row_dimensions[row].height = 20
    fp.conditional_formatting.add(
        "A4:K53",
        FormulaRule(formula=['$J4="PASS"'], fill=fill(DONE_BG)),
    )
    fp.conditional_formatting.add(
        "A4:K53",
        FormulaRule(formula=['$J4="FAIL"'], fill=fill(BLOCK_BG)),
    )
    fp.cell(55, 1, "Running first-pass")
    fp.cell(55, 2, '=IF(COUNTIF(J4:J53,"PASS")+COUNTIF(J4:J53,"FAIL")=0,"",COUNTIF(J4:J53,"PASS")/(COUNTIF(J4:J53,"PASS")+COUNTIF(J4:J53,"FAIL")))')
    fp.cell(55, 2).number_format = "0%"
    fp.cell(55, 3, "Target 70%")
    fp.cell(55, 1).font = font(size=11, bold=True, color=NAVY)
    fp.cell(55, 2).font = font(size=14, bold=True, color=TEAL)
    set_widths(fp, [12, 14, 22, 14, 14, 14, 32, 20, 16, 12, 24])
    page_setup(fp, True, "First-pass log")

    # Exit criteria
    ex = wb.create_sheet("05-Exit-criteria")
    write_title(ex, "Phase exit criteria", 6,
                "A phase is not done because the calendar moved. It is done when the exit item is met.")
    eh = ["Phase", "Exit ID", "Criterion", "Met?", "Evidence (link or note)", "Date"]
    for col, h in enumerate(eh, 1):
        ex.cell(3, col, h)
    style_header_row(ex, 3, 6)
    exits = [
        ("Phase 0", "W-025", "A person runs one item through DPROD → DART (or DART-only). CTO approves in about two minutes."),
        ("Phase 1", "W-043", "First-pass ≥70% on twenty consecutive tickets, and CTO review time per ticket not above baseline."),
        ("Phase 2", "W-058", "First-pass ≥70% sustained three weeks AND Decision → Specification cycle time down vs baseline."),
        ("Phase 3", "W-074", "Zero duplicate tickets over two weeks. No ticket the CTO would call spam."),
        ("Phase 4 (entry)", "W-080/W-081", "Phases 1–3 held their floors. Then coding agent picks up ready-for-agent by query."),
    ]
    for i, rowv in enumerate(exits):
        row = 4 + i
        for col, val in enumerate(rowv, 1):
            ex.cell(row, col, val)
        ex.cell(row, 4, "Not met")
        for col in range(1, 7):
            ex.cell(row, col).border = THIN
            ex.cell(row, col).alignment = WRAP
            ex.cell(row, col).font = font(size=10)
        ex.row_dimensions[row].height = 40
    dv = DataValidation(type="list", formula1='"Not met,Met,Waived"', allow_blank=False)
    ex.add_data_validation(dv)
    dv.add("D4:D8")
    ex.conditional_formatting.add(
        "A4:F8",
        FormulaRule(formula=['$D4="Met"'], fill=fill(DONE_BG), font=font(size=10, color=DONE_FG)),
    )
    ex.conditional_formatting.add(
        "A4:F8",
        FormulaRule(formula=['$D4="Not met"'], fill=fill(BLOCK_BG), font=font(size=10, color=BLOCK_FG)),
    )
    date_dv = DataValidation(type="date", allow_blank=True)
    ex.add_data_validation(date_dv)
    date_dv.add("F4:F8")
    for r in range(4, 9):
        ex.cell(r, 6).number_format = "YYYY-MM-DD"
    set_widths(ex, [16, 16, 70, 12, 32, 14])
    page_setup(ex, True, "Exit criteria")

    # Developer pulse
    dp = wb.create_sheet("06-Developer-pulse")
    write_title(dp, "Developer pulse — ask in Phase 1", 6,
                "If developers do not experience incoming tickets as better, the metrics will not save the program.")
    dh = ["Date", "Developer", "Tickets feel better? (1–5)", "What is still missing", "Would you send this to a coding agent as-is?", "Notes"]
    for col, h in enumerate(dh, 1):
        dp.cell(3, col, h)
    style_header_row(dp, 3, 6)
    scale = DataValidation(type="list", formula1='"1,2,3,4,5"', allow_blank=True)
    dp.add_data_validation(scale)
    scale.add("C4:C15")
    yn = DataValidation(type="list", formula1='"Yes,No,Not sure"', allow_blank=True)
    dp.add_data_validation(yn)
    yn.add("E4:E15")
    for i in range(12):
        row = 4 + i
        dp.cell(row, 1).number_format = "YYYY-MM-DD"
        for col in range(1, 7):
            dp.cell(row, col).border = THIN
            dp.cell(row, col).alignment = WRAP
            dp.cell(row, col).font = font(size=10)
        dp.row_dimensions[row].height = 28
    dp.cell(17, 1, "Average score")
    dp.cell(17, 2, "=IFERROR(AVERAGE(C4:C15),\"\")")
    dp.cell(17, 2).number_format = "0.0"
    dp.cell(17, 1).font = font(size=11, bold=True, color=NAVY)
    dp.cell(17, 2).font = font(size=14, bold=True, color=TEAL)
    set_widths(dp, [12, 18, 22, 40, 28, 28])
    page_setup(dp, True, "Developer pulse")

    for s in wb.worksheets:
        s.sheet_view.showGridLines = False
        s.sheet_properties.tabColor = TEAL

    path = OUT_DIR / "ai-native-quality-gates.xlsx"
    wb.save(path)
    return path


def main():
    a = build_checklist()
    b = build_quality()
    print(a)
    print(b)


if __name__ == "__main__":
    main()
