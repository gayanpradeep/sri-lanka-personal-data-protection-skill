#!/usr/bin/env python3
"""Static scan of a codebase for Sri Lanka PDPA risk/positive signals.

This is a heuristic, regex-based scan. It does not understand the code's
actual logic, legal basis, or business context. It produces *signals* that
Claude (or a human reviewer) must interpret against the Act -- it is not,
by itself, a compliance determination.

Usage:
    python scan_codebase.py <target_dir> [--out findings.json]
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from datetime import datetime, timezone

EXCLUDED_DIRS = {
    ".git", "node_modules", "vendor", "dist", "build", "out", ".next",
    "venv", ".venv", "__pycache__", ".idea", ".vscode", "coverage",
    "target", "bin", "obj",
}

TEXT_EXTENSIONS = {
    ".js", ".jsx", ".ts", ".tsx", ".py", ".java", ".cs", ".go", ".rb",
    ".php", ".sql", ".yml", ".yaml", ".json", ".env", ".properties",
    ".html", ".vue", ".svelte", ".kt", ".c", ".cpp", ".h",
}

MAX_FILE_BYTES = 2_000_000

PII_FIELD_WORDS = (
    r"nic|national_?id|passport|ssn|dob|date_?of_?birth|phone|mobile|"
    r"email|address|bank_?account|bank_?acc|credit_?card|card_?number|"
    r"cvv|biometric|fingerprint|health|medical|religion|ethnic|ethnicity|"
    r"race|political|sexual_?orientation|salary|payroll|gender"
)

RULES = [
    dict(
        id="hardcoded_secret",
        severity="high",
        pdpa_section="Section 10 (integrity & confidentiality)",
        description="Possible hardcoded credential or secret",
        pattern=re.compile(
            r"(?i)\b(password|passwd|secret|api[_-]?key|token|access[_-]?key)\b\s*[=:]\s*"
            r"['\"][^'\"\s]{6,}['\"]"
        ),
    ),
    dict(
        id="plaintext_connection_string",
        severity="high",
        pdpa_section="Section 10 (integrity & confidentiality)",
        description="Connection string with embedded credentials",
        pattern=re.compile(r"(?i)(mongodb|postgres|mysql|redis)(\+srv)?://[^\s'\"]+:[^\s'\"]+@"),
    ),
    dict(
        id="pii_field_declaration",
        severity="info",
        pdpa_section="Section 7 / data inventory",
        description="Field/column/variable name suggesting personal or special-category data",
        pattern=re.compile(rf"(?i)\b({PII_FIELD_WORDS})\b"),
    ),
    dict(
        id="pii_in_log_statement",
        severity="medium",
        pdpa_section="Section 10 (integrity & confidentiality)",
        description="Logging/printing call that appears to include a PII-named variable",
        pattern=re.compile(
            rf"(?i)\b(console\.log|logger\.\w+|log\.\w+|print)\s*\([^)]*\b({PII_FIELD_WORDS})\b[^)]*\)"
        ),
    ),
    dict(
        id="sql_string_concat",
        severity="medium",
        pdpa_section="Section 10 (integrity & confidentiality)",
        description="Possible SQL built via string concatenation (injection / audit risk)",
        pattern=re.compile(
            r"(?i)(select|insert|update|delete)\s+.*['\"]\s*\+\s*\w+|"
            r"f['\"].*\b(select|insert|update|delete)\b.*\{.*\}"
        ),
    ),
    dict(
        id="insecure_http_url",
        severity="low",
        pdpa_section="Section 10 (integrity & confidentiality)",
        description="Hardcoded non-TLS (http://) URL to a non-local host",
        pattern=re.compile(r"http://(?!localhost|127\.0\.0\.1|0\.0\.0\.0)[\w.-]+"),
    ),
    dict(
        id="committed_env_file",
        severity="high",
        pdpa_section="Section 10 (integrity & confidentiality)",
        description=".env-style file committed to the scanned tree (verify it is not secrets in VCS)",
        pattern=None,  # handled by filename match, not content
        filename_pattern=re.compile(r"(?i)^\.env(\..+)?$"),
    ),
    dict(
        id="cross_border_provider",
        severity="info",
        pdpa_section="Amended Section 26 (cross-border data flows)",
        description="Reference to a third-party/cloud service that may process or store data overseas",
        pattern=re.compile(
            r"(?i)\b(aws-sdk|boto3|s3\.amazonaws|googleapis\.com|azure|sendgrid|twilio|mailgun|"
            r"firebase|stripe|cloudinary|openai\.com|anthropic\.com)\b"
        ),
    ),
    dict(
        id="consent_mechanism_present",
        severity="positive",
        pdpa_section="Section 5 / Schedule I & III (lawful basis, consent)",
        description="Code appears to reference consent capture/withdrawal",
        pattern=re.compile(r"(?i)\bconsent(_given|_withdrawn|_at|granted|withdraw)?\b"),
    ),
    dict(
        id="audit_logging_present",
        severity="positive",
        pdpa_section="Section 10 (integrity & confidentiality)",
        description="Code appears to implement audit logging",
        pattern=re.compile(r"(?i)\baudit[_-]?(log|trail|event)\b"),
    ),
    dict(
        id="retention_or_disposal_present",
        severity="positive",
        pdpa_section="Section 9 (retention limitation)",
        description="Code appears to implement retention/disposal/TTL logic",
        pattern=re.compile(r"(?i)\b(retention_period|ttl_days|purge_job|data_disposal|scheduled_delete)\b"),
    ),
]


def iter_files(target: str):
    for root, dirs, files in os.walk(target):
        dirs[:] = [d for d in dirs if d not in EXCLUDED_DIRS and not d.startswith(".git")]
        for name in files:
            full = os.path.join(root, name)
            yield full, name


def scan_file(path: str, name: str, rel: str):
    findings = []
    for rule in RULES:
        fn_pat = rule.get("filename_pattern")
        if fn_pat and fn_pat.match(name):
            findings.append(dict(
                rule_id=rule["id"], severity=rule["severity"],
                pdpa_section=rule["pdpa_section"], description=rule["description"],
                file=rel, line=None, snippet=name,
            ))

    _, ext = os.path.splitext(name)
    if ext.lower() not in TEXT_EXTENSIONS:
        return findings

    try:
        if os.path.getsize(path) > MAX_FILE_BYTES:
            return findings
        with open(path, "r", encoding="utf-8", errors="ignore") as fh:
            lines = fh.readlines()
    except OSError:
        return findings

    for rule in RULES:
        pattern = rule.get("pattern")
        if pattern is None:
            continue
        for i, line in enumerate(lines, start=1):
            if pattern.search(line):
                findings.append(dict(
                    rule_id=rule["id"], severity=rule["severity"],
                    pdpa_section=rule["pdpa_section"], description=rule["description"],
                    file=rel, line=i, snippet=line.strip()[:200],
                ))
    return findings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", help="Directory of the codebase to scan")
    parser.add_argument("--out", default="findings.json", help="Output JSON path")
    args = parser.parse_args()

    target = os.path.abspath(args.target)
    if not os.path.isdir(target):
        print(f"Not a directory: {target}", file=sys.stderr)
        sys.exit(1)

    all_findings = []
    file_count = 0
    for path, name in iter_files(target):
        rel = os.path.relpath(path, target)
        file_count += 1
        all_findings.extend(scan_file(path, name, rel))

    by_rule = {}
    for f in all_findings:
        by_rule.setdefault(f["rule_id"], []).append(f)

    summary = {
        rule_id: dict(count=len(items), severity=items[0]["severity"], pdpa_section=items[0]["pdpa_section"])
        for rule_id, items in by_rule.items()
    }

    # Cap noisy, low-value field matches so the report stays readable;
    # the full list is still useful input, not a finished report.
    MAX_PER_RULE = 50
    trimmed = []
    for rule_id, items in by_rule.items():
        trimmed.extend(items[:MAX_PER_RULE])

    report = dict(
        scanned_at=datetime.now(timezone.utc).isoformat(),
        target=target,
        files_scanned=file_count,
        summary=summary,
        findings=trimmed,
    )

    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(report, fh, indent=2)

    print(f"Scanned {file_count} files. {len(all_findings)} raw signal(s) across {len(by_rule)} rule(s).")
    print(f"Written to {args.out}")
    print("Reminder: these are heuristic signals, not a legal or compliance verdict.")


if __name__ == "__main__":
    main()
