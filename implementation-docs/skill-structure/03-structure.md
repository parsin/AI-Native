# Structure

*The on-disk layout of one skill, and how to write `SKILL.md` so progressive disclosure works.*

This is the [Agent Skills open standard](https://agentskills.io/specification), which Cursor, Claude Code, Codex, and the rest of the client list implement. Do not invent a parallel format.

---

## Canonical folder

```text
skill-name/                      # kebab-case; = frontmatter `name`
├── SKILL.md                     # required — exact spelling, case-sensitive
├── scripts/                     # optional — executable; run, don't paste
│   ├── validate.py
│   └── helper.sh
├── references/                  # optional — docs loaded on demand
│   ├── REFERENCE.md
│   └── examples.md
├── assets/                      # optional — templates copied into output
│   └── template.md
└── LICENSE.txt                  # optional — if you distribute the skill
```

Only `SKILL.md` is required. Delete `scripts/`, `references/`, and `assets/` if empty — do not leave placeholder files.

Rules that catch real mistakes:

- Folder name is kebab-case. No spaces, no underscores, no capitals.
- `SKILL.md` is the only accepted filename (`skill.md` and `SKILL.MD` are not discovered).
- `name:` in YAML **must match** the parent folder.
- Do **not** put a `README.md` inside the skill. Humans read the repo-level README; agents read `SKILL.md` and `references/`.
- Links from `SKILL.md` are **one level deep** and relative to the skill root (`references/foo.md`, `scripts/validate.py`). Nested "see also" chains get partially read.
- Paths use forward slashes, even on Windows.
- Reference files longer than ~100 lines get a table of contents at the top, so a partial read still shows the map.

Anthropic's skill-creator also allows extra folders (`agents/` for subagent prompts, eval harnesses). Fine when you need them. Start with the three optional dirs above.

---

## Progressive disclosure (why the folder looks like this)

| Level | When loaded | Budget | Contents |
| --- | --- | --- | --- |
| 1. Metadata | Startup, every skill | ~100 tokens each | `name` + `description` |
| 2. Instructions | Skill is triggered | Keep under ~5k tokens / **500 lines** | `SKILL.md` body |
| 3. Resources | Body tells the agent to | Unlimited until read | `references/*`, `assets/*`. Scripts **execute**; only stdout enters context |

This is the whole design. A 2,000-line `SKILL.md` is a rule that stole a skill's name. Split it.

When a skill has mutually exclusive variants (AWS vs GCP, Feature vs Bug, frontend vs backend), keep the chooser in `SKILL.md` and put each variant in its own reference file. The agent then loads one, not three.

---

## `SKILL.md` — frontmatter

YAML between `---` delimiters, then markdown. Required fields are the same across the open spec and Cursor.

### Required (open spec + Cursor)

| Field | Constraints | Purpose |
| --- | --- | --- |
| `name` | 1–64 chars, `[a-z0-9-]`, no leading/trailing hyphen, no `--`, equals folder name | Identity |
| `description` | 1–1024 chars, no XML tags (`<` `>`), non-empty | Router. What + when + trigger phrases |

### Optional (open spec)

| Field | Constraints | Purpose |
| --- | --- | --- |
| `license` | Short name or bundled file | Distribution |
| `compatibility` | 1–500 chars | Env requirements (`Requires git and Jira MCP`) |
| `metadata` | string → string map | `owner`, `version`, `runtime`, `mcp-server` |
| `allowed-tools` | space-separated, experimental | Pre-approved tools. Support varies; do not depend on it |

### Optional (Cursor-only — safe to include)

| Field | Purpose |
| --- | --- |
| `paths` | Glob list; skill only surfaces on matching files. Prefer this over legacy `globs` |
| `disable-model-invocation` | `true` = slash-only, no auto-route |
| `icon`, `color` | Badge when the skill is used as a Custom Mode |

Unknown fields are generally ignored by clients that do not implement them. Putting `paths` in a skill that also runs on Hermes is fine; Hermes will skip it.

Forbidden in frontmatter: XML angle brackets (prompt-injection surface). Do not put `claude` or `anthropic` in the skill name (reserved on Claude's side).

### Description that actually routes

Write in third person. Include **what**, **when**, and words the user or event will contain.

```yaml
# Good
description: >
  Reviews a drafted DART ticket against the Definition of Ready and rejects
  uncheckable acceptance criteria. Use when reviewing a Jira issue, when the
  Spec Writer finishes a draft, or when the user asks whether a ticket is Ready.

# Bad
description: Helps with quality.
```

Put all "when to use" information in `description`. A body section titled "When to use this skill" is invisible to the router.

---

## `SKILL.md` — body

No required headings in the spec. The body that works in practice:

```markdown
# Skill Title

## Overview
One paragraph: what artifact this produces.

## Workflow
Numbered steps. Name the tools and scripts. Say "run" vs "read".

## Rules
The non-obvious constraints. Not a lecture on the domain.

## Output
A template, or a pointer to `assets/`.

## Additional resources
- Feature template → [references/feature.md](references/feature.md)
- Bug template → [references/bug.md](references/bug.md)
```

Writing rules:

1. **Imperative.** "Write the ticket in Persian." Not "You should consider writing…"
2. **Concise.** The model already knows what a PDF is. It does not know that Daroom tickets use `h3.` wiki markup and that `proccessable_until_date` is misspelled in the database.
3. **One default, one escape hatch.** Not four libraries to choose from.
4. **Stable terminology.** Pick "acceptance criteria" or `معیار پذیرش` and keep it.
5. **No calendar-bound advice** in the main path. Park deprecated behaviour under a clearly marked old-patterns section.
6. **Degrees of freedom match fragility.**

   | Freedom | Form | Example |
   | --- | --- | --- |
   | High | Prose rules | How to tell a wish from a checkable criterion |
   | Medium | Template | Ticket body sections |
   | Low | Script | Validate required headings are present |

### Recommended `SKILL.md` sections by pattern

**Workflow skill** (ticket writer, deploy): checklist + numbered steps + "run this script".

**Template skill** (naming, MR description): output skeleton + two examples.

**Conditional skill** (FE vs BE, Feature vs Bug): decision tree in the body, details in `references/`.

**Quality loop** (reviewer): do the work → run `scripts/validate.py` → only proceed on OK.

---

## Optional directories

### `scripts/`

Pre-written code the agent **executes**. Advantages over generating the same code each run: deterministic, cheaper, not occupying the context window.

Document in `SKILL.md`:

```markdown
Run: `python scripts/validate.py path/to/ticket.md`
Exit 0 = contract OK. Nonzero prints the missing sections; fix and rerun.
```

Scripts should be self-contained or list dependencies, print useful errors, and use `/` paths. Say explicitly whether the agent should **run** the file or **read** it as reference. Default: run.

### `references/`

Domain slices, long templates, API notes, example galleries. Loaded only when `SKILL.md` names them and the task needs them.

```text
dart-ticket-contract/references/
├── feature.md          # Feature / Task template
├── bug.md              # Bug template
├── split.md            # FE / BE / pair rules
└── examples.md         # golden input → output
```

Keep each file focused. A 400-line `REFERENCE.md` that mixes Feature and Bug recreates the original problem.

### `assets/`

Files copied into the *output*, not loaded as instructions: HTML report templates, docx letterhead, JSON config stubs, Jira wiki skeletons.

---

## Size budgets

| Piece | Target | Why |
| --- | --- | --- |
| Frontmatter `description` | well under 1024 chars | Always in the system prompt |
| `SKILL.md` body | < 500 lines | Loaded in full on trigger |
| Each reference file | as long as needed; TOC if > 100 lines | Loaded selectively |
| Scripts | as long as needed | Not loaded if executed |
| Assets | keep small | Often embedded in output |

These are guidelines from the spec, not parser limits. Anthropic's own `skill-creator` is ~480 lines and they call that the upper end of comfortable.

---

## Validation checklist

Before merging a skill:

- [ ] Folder kebab-case; `name:` matches folder; `SKILL.md` exact case
- [ ] `description` is third person, has WHAT + WHEN, has trigger terms, no `<` `>`
- [ ] Body < 500 lines; extra material linked one level deep
- [ ] Terminology consistent
- [ ] At least one concrete example (body or `references/examples.md`)
- [ ] Scripts: documented command, documented success/failure, no `scripts\windows\paths`
- [ ] `metadata.owner` set
- [ ] Destructive skills have `disable-model-invocation: true`
- [ ] File-scoped skills have `paths` or live in a nested package skills dir
- [ ] No `README.md` inside the skill folder
- [ ] Empty `scripts/` / `references/` / `assets/` removed

Open-spec tooling: `skills-ref validate ./my-skill` (from the [specification](https://agentskills.io/specification)). Use it in CI on the skills repo.

---

## Anti-patterns

| Anti-pattern | What happens | Do this instead |
| --- | --- | --- |
| One mega-`SKILL.md` | Burns the 500-line budget; unrelated variants always load | Split to `references/` |
| Skill as always-on rule | Competes with every other instruction | Auto-invoke only via a tight `description`, or use a short `.mdc` rule |
| Personal dir for company process | Not reviewable; missing on the worker | Git, see [02-repository.md](02-repository.md) |
| Duplicate `.cursor/skills` and `.agents/skills` copies | Silent drift | One canonical tree |
| Deep link chains (`SKILL` → `a.md` → `b.md` → `c.md`) | Partial reads | All targets linked from `SKILL.md` |
| Four equally recommended tools | Agent picks at random | One default, one exception |
| Skill that documents a footgun CLI | "Only helped on the margins" (Cursor) | Simplify the command, then skill it |
| No example | Output shape drifts by model and by day | Golden pair in `references/examples.md` |
| Name `helper`, `utils`, `tools` | Router cannot distinguish | `dart-ticket-contract` |
