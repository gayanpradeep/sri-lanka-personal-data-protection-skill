# sri-lanka-personal-data-protection

An Agent Skill that helps design, build, and review software against Sri
Lanka's **Personal Data Protection Act, No. 9 of 2022**, as amended by the
**Personal Data Protection (Amendment) Act, No. 22 of 2025**.

It is installed once (see [Installing](#installing)) and reused across all
your future projects, in any AI coding tool that supports the Agent Skills
format (`SKILL.md` + supporting files).

It does two things:

1. **Guides day-to-day development** — lawful basis, consent, data subject
   rights, security, breach handling, DPIA, cross-border transfers,
   marketing — whenever you're designing or reviewing a system that touches
   personal data.
2. **Generates a PDF compliance report** for an existing codebase: what's
   fulfilled, what's partial, what's missing, and what needs legal
   verification.

---

## Quick start: 3 ways to use this

### 1. Without installing anything — straight from the git repo link

Use this for a one-off test, or on a machine where you don't want to
register anything permanently. Clone it anywhere (not necessarily inside
your project):

```bash
git clone https://github.com/gayanpradeep/sri-lanka-personal-data-protection-skill.git
```

Then, in a Claude Code session opened on your actual project, just tell
Claude where it is:

> "Read SKILL.md and the files under references/ at
> C:\path\to\sri-lanka-personal-data-protection-skill, and use it to review
> this project against Sri Lanka's PDPA."

This works immediately, but only for that conversation — it is not
registered as a skill, so it won't auto-trigger in future sessions and you
have to repeat the pointer each time. For permanent, automatic use, see
option 2.

### 2. If you have Claude Code — install it as a skill

```bash
git clone https://github.com/gayanpradeep/sri-lanka-personal-data-protection-skill.git
cd sri-lanka-personal-data-protection-skill/install
./install-claude-code.sh          # macOS/Linux/Git Bash — user scope, all projects
```
```powershell
.\install-claude-code.ps1          # Windows PowerShell — user scope, all projects
```

Then start a **new** Claude Code session (it loads skills at session
start). From then on, just describe PDPA-shaped work (`"review this
system's data handling"`, `"design a DSR workflow"`, `"generate a PDPA
compliance report"`) in any project and the skill triggers on its own — no
need to name or point to it. Re-run the install script after pulling
updates from this repo to re-sync. Full details: [Installing](#installing).

### 3. Run it from a terminal — no Claude needed to check it works

This tests the mechanical part of the skill (the scan + PDF render) on its
own, independent of any AI assistant:

```bash
git clone https://github.com/gayanpradeep/sri-lanka-personal-data-protection-skill.git
cd sri-lanka-personal-data-protection-skill
pip install -r scripts/requirements.txt

python scripts/scan_codebase.py /path/to/your/project --out findings.json
cp scripts/review_template.json review.json   # edit a few status fields by hand
python scripts/generate_report.py --review review.json --scan findings.json --out report.pdf
```

Open `report.pdf` — if it has a cover page, a status summary, and a
criteria table, the pipeline works. (On Windows `cmd.exe`, replace `cp`
with `copy` and forward slashes still work in Python's arguments.) This
step alone proves nothing about PDPA judgment quality — that only happens
once an AI or a human actually fills `review.json` thoughtfully, per
options 1–2 or the [manual path](#using-this-without-claude-code).

---

## What's in this repo

```
SKILL.md                                       # the skill itself
references/
  act-2022-and-amendment-2025-guide.md          # consolidated, section-by-section guide
  software-implementation-playbook.md           # data model, UI, API, test-plan patterns
  example-prompts.md                            # sample prompts
scripts/
  scan_codebase.py                              # heuristic static scan -> findings.json
  review_template.json                          # the report's input schema
  generate_report.py                            # findings + review -> PDF report
  requirements.txt                               # reportlab
install/
  install-claude-code.ps1 / .sh                 # sync into Claude Code's skills dir
  README.md                                     # notes on other AI coding tools
```

The original Act PDFs are **not** bundled here — `references/act-2022-and-amendment-2025-guide.md`
is a distilled working guide. Where exact statutory wording matters (a
precise clause, a disputed interpretation, a legal-status conclusion),
check the official Act and Amendment Act text directly rather than relying
on the guide alone.

---

## Installing

### Claude Code

```powershell
cd install
.\install-claude-code.ps1              # user scope: available in every project
# or
.\install-claude-code.ps1 -Scope project -ProjectPath "E:\path\to\project"
```

```bash
cd install
./install-claude-code.sh                       # user scope
./install-claude-code.sh project /path/to/repo  # project scope
```

This copies the repo (minus `install/` and `.git/`) to
`~/.claude/skills/sri-lanka-personal-data-protection/` (or the project's
`.claude/skills/`). Restart Claude Code / start a new session afterward.
Re-run the script any time you pull an update from this repo.

### Other AI coding tools (Codex, Cursor, Gemini CLI, Copilot, ...)

See `install/README.md`. Support for the Agent Skills format varies by
tool and is still evolving — that file explains the fallback (pointing the
tool at `SKILL.md` directly, or pasting it into the tool's own
rules/instructions mechanism) and what to check before relying on
auto-loading.

---

## How to use the skill day-to-day

Once installed, just describe what you're doing — the skill triggers on
PDPA-relevant work automatically. For example, in a Claude Code session on
one of your projects:

- *"Design an employee onboarding module. Identify the personal data,
  lawful basis, privacy-notice fields, roles, DB tables, APIs, retention
  controls, and tests. Separate statutory requirements from
  recommendations."*
- *"Review this ticketing system's database schema, APIs, and logs for
  PDPA issues. Give me a findings table with section reference, severity,
  and recommended fix."*
- *"Implement a data-subject-request workflow for access, rectification,
  erasure, and consent withdrawal, using the amended section 17 response
  timing."*
- *"We're integrating an overseas email provider — build a cross-border
  data-flow assessment checklist under amended section 26."*

More examples: `references/example-prompts.md`. The skill will always
separate **statutory requirements** (stated in the Act/Amendment) from
**engineering recommendations** (practical controls to help meet or
evidence a requirement), and will flag anything that needs current Gazette
Orders, Authority rules, or legal review instead of guessing.

---

## How to generate a PDF compliance report

This is a four-step pipeline: **scan → review → render**, driven by Claude.

### 1. Install the PDF dependency once

```bash
pip install -r scripts/requirements.txt
```

### 2. Run the automated scan against the target project

```bash
python scripts/scan_codebase.py /path/to/your/project --out scan_findings.json
```

This is a heuristic regex scan — hardcoded secrets, PII-named fields and
log statements, SQL built by string concatenation, insecure (`http://`)
URLs, committed `.env` files, references to third-party/cloud services
(cross-border signal), and positive signals like consent/audit/retention
code. It's *signal*, not a verdict — Claude interprets it next.

### 3. Ask Claude (with this skill) to review the code and fill the review

In a Claude Code session, open the target project and ask something like:

> *"Use the sri-lanka-personal-data-protection skill to review this
> project against the Sri Lanka PDPA. Here's the automated scan output:
> scan_findings.json. Read the flagged files and the rest of the codebase,
> fill out a review based on scripts/review_template.json, and generate the
> PDF compliance report."*

Claude will read the flagged files plus the checklist in `SKILL.md` and
`references/software-implementation-playbook.md`'s traceability matrix,
then produce a `review.json` with one entry per PDPA section — see the
template below.

### 4. Render the PDF

```bash
python scripts/generate_report.py --review review.json --scan scan_findings.json --out pdpa-compliance-report.pdf
```

(`--scan` is optional — you can render a report from just a review, with no
automated-scan appendix.)

The PDF has a cover page (system, scope, reviewer, date), an executive
summary with a status breakdown and open legal questions, a per-section
criteria table color-coded by status, and an appendix of the raw automated
scan signals.

The full step-by-step Claude follows is also written into `SKILL.md`, under
**"Generating a PDF compliance report."**

---

## Using this without Claude Code

Only step 3 above — judgment, i.e. reading code and deciding what's
fulfilled/missing — needs an AI. `scan_codebase.py` and `generate_report.py`
are plain Python and don't call Claude or any API; they run the same way
with or without it.

**With a different AI assistant (ChatGPT, Gemini, Copilot, Cursor, a local
LLM, ...):** paste the contents of `SKILL.md` and the files under
`references/` into that tool's system prompt, custom instructions, or
rules file (e.g. Cursor's `.cursor/rules/`, a Codex `AGENTS.md`). Then ask
it to do the same job — review the code against the checklist and fill
`scripts/review_template.json`. Run the scan and render steps yourself from
a terminal exactly as above; they don't care what produced the review.

**With no AI at all:** a human reviewer reads the checklist in `SKILL.md`
(sections A–J) and the traceability matrix in
`references/software-implementation-playbook.md`, manually works through
the code against each PDPA section, and fills `review_template.json` by
hand. Same file, same scripts, same PDF output — just slower.

Worth knowing before relying on this for anything other than Claude Code:
`SKILL.md` includes guardrails specific to how Claude is instructed to
behave (e.g. "do not invent statutory deadlines," the mandatory
express-requirement-vs-recommendation distinction, the first-response
workflow). Pasting that text into another assistant gives it the same
*content* to work from, but not a guarantee it follows those instructions
as reliably — treat its output with the same scrutiny you'd give any
one-off AI-assisted review, and have a human sanity-check the result either
way.

---

## Report template (`scripts/review_template.json`)

This is the input Claude fills in before rendering. Copy it to `review.json`
and replace the placeholders — `criteria` already lists the Act's main
sections; add/remove entries if a particular system doesn't touch one, or
needs a finer-grained breakdown.

```json
{
  "system_name": "REPLACE: e.g. HR Employee Records Module",
  "reviewed_by": "REPLACE: e.g. Claude Code (sri-lanka-personal-data-protection skill) with <developer name>",
  "review_date": "REPLACE: YYYY-MM-DD",
  "scope": "REPLACE: one or two sentences on what was reviewed (repo path, modules, exclusions)",
  "open_legal_questions": [
    "REPLACE or remove: e.g. Confirm applicable Gazette Order(s) for commencement of sections reviewed.",
    "REPLACE or remove: e.g. Confirm current Authority breach-notification rules before implementing a fixed deadline."
  ],
  "criteria": [
    {
      "section": "Section 5 / Schedule I",
      "title": "Lawful basis for processing",
      "requirement_type": "statutory",
      "status": "not_assessed",
      "evidence": "",
      "gap": "",
      "recommendation": "",
      "severity": "medium"
    }
  ]
}
```

The full template ships with 12 criteria rows covering: lawful basis
(§5/Sch. I), purpose & minimisation (§§6-7), accuracy & retention (§§8-9),
security (§10), transparency (§11/Sch. V), DPMP (§12(1)), data subject
rights (§§13-19), DPO/controller/processor duties (§§20-22), breach
handling (§23), DPIA & mitigation (§§24-25), cross-border transfers
(amended §26), and marketing messages (§27).

**Field reference:**

| Field | Values / meaning |
|---|---|
| `status` | `fulfilled`, `partial`, `not_fulfilled`, `not_applicable`, `needs_legal_review`, `not_assessed` |
| `requirement_type` | `statutory` (stated in the Act) or `recommendation` (engineering practice to evidence it) |
| `severity` | `high`, `medium`, `low` — used for triage, not a statutory concept |
| `evidence` | What you found, with file/line references — no real personal data, synthetic examples only |
| `gap` | What's missing or wrong, specifically |
| `recommendation` | The concrete fix |

---

## What this is not

This skill and its generated reports are engineering aids, not legal
opinions or compliance certifications. They do not verify current Gazette
Orders, regulations, Authority rules, directives, or guidelines. Unresolved
legal questions should go to a Sri Lankan legal professional or the Data
Protection Authority. Never put real personal data into `review.json`, scan
output, or the generated PDF — use file paths, field names, and synthetic
examples only.

## Updating

Edit `SKILL.md` / `references/` / `scripts/`, commit and push, then re-run
the install script(s) in `install/` for every project or tool where this
skill is installed, so they pick up the change.
