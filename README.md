# sri-lanka-personal-data-protection

An Agent Skill that helps design, build, and review software against Sri
Lanka's **Personal Data Protection Act, No. 9 of 2022**, as amended by the
**Personal Data Protection (Amendment) Act, No. 22 of 2025**.

It is meant to be installed once here and reused across all future
projects, in any AI coding tool that supports the Agent Skills format
(`SKILL.md` + supporting files).

## What's in this repo

- `SKILL.md` — the skill definition: when to use it, mandatory
  legal-accuracy rules, the engineering checklist (lawful basis, consent,
  data subject rights, security, breach, DPIA, cross-border transfers,
  marketing), and the PDF compliance-report workflow.
- `references/`
  - `act-2022-and-amendment-2025-guide.md` — consolidated, section-by-section
    working guide distilled from the Act, No. 9 of 2022 and the Amendment
    Act, No. 22 of 2025. The original Act PDFs are not bundled in this
    repo; check the official text directly when exact statutory wording
    matters.
  - `software-implementation-playbook.md` — concrete data model, UI, API,
    and test-plan patterns, plus a traceability matrix template.
  - `example-prompts.md` — sample prompts for common tasks.
- `scripts/` — tooling to turn a review into a PDF report:
  - `scan_codebase.py` — heuristic static scan of a target project for
    risk/positive signals (hardcoded secrets, PII-named fields and log
    statements, SQL string concatenation, insecure URLs, committed `.env`
    files, cross-border service references, consent/audit/retention code).
  - `review_template.json` — the structured, per-section assessment Claude
    (or a reviewer) fills in after reading the actual code.
  - `generate_report.py` — renders the filled review (plus the scan output)
    into a polished PDF compliance report, via `reportlab`.
  - `requirements.txt` — `pip install -r scripts/requirements.txt` before
    running `generate_report.py`.
- `install/` — scripts and notes for installing this skill into Claude Code
  and (where supported) other AI coding tools. See `install/README.md`.

## Generating a compliance report for a project

```bash
pip install -r scripts/requirements.txt

python scripts/scan_codebase.py /path/to/your/project --out scan_findings.json
# Claude (using this skill) reads the code and the scan output, then fills
# a copy of scripts/review_template.json as review.json

python scripts/generate_report.py --review review.json --scan scan_findings.json --out pdpa-compliance-report.pdf
```

See the "Generating a PDF compliance report" section of `SKILL.md` for the
full workflow Claude follows.

## What this is not

This skill and its generated reports are engineering aids, not legal
opinions or compliance certifications. They do not verify current Gazette
Orders, regulations, Authority rules, directives, or guidelines. Unresolved
legal questions should go to a Sri Lankan legal professional or the Data
Protection Authority.

## Updating

Edit `SKILL.md` / `references/` / `scripts/`, commit, then re-run the
install script(s) in `install/` for every project or tool where this skill
is installed, so they pick up the change.
