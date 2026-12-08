#!/usr/bin/env python3
"""Render a Sri Lanka PDPA compliance report PDF.

Inputs:
  --review   JSON file following review_template.json: the criteria-by-criteria
             assessment (normally filled in by Claude after reading the code
             against SKILL.md / references/*.md and the automated scan output).
  --scan     Optional JSON file produced by scan_codebase.py: objective,
             heuristic signals included as an appendix.

Output:
  A PDF compliance report (cover page, executive summary, criteria table,
  automated-scan appendix, disclaimer).

Usage:
    python generate_report.py --review review.json --scan findings.json --out report.pdf
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak,
)

STATUS_COLORS = {
    "fulfilled": "#1e7d34",
    "partial": "#b36b00",
    "not_fulfilled": "#b00020",
    "not_applicable": "#6b6b6b",
    "needs_legal_review": "#6a3fa0",
    "not_assessed": "#999999",
}
STATUS_LABELS = {
    "fulfilled": "Fulfilled",
    "partial": "Partially fulfilled",
    "not_fulfilled": "Not fulfilled",
    "not_applicable": "Not applicable",
    "needs_legal_review": "Needs legal review",
    "not_assessed": "Not assessed",
}
SEVERITY_COLORS = {
    "high": colors.HexColor("#b00020"),
    "medium": colors.HexColor("#b36b00"),
    "low": colors.HexColor("#1e7d34"),
    "info": colors.HexColor("#4a6fa5"),
    "positive": colors.HexColor("#1e7d34"),
}

DISCLAIMER = (
    "This report is an engineering-assistance output generated with the "
    "sri-lanka-personal-data-protection skill. It maps the reviewed system "
    "against Sri Lanka's Personal Data Protection Act, No. 9 of 2022, as "
    "amended by Act, No. 22 of 2025, using the two source Acts bundled with "
    "the skill. It is not a legal opinion, not a certification of compliance, "
    "and does not verify current Gazette Orders, regulations, Authority "
    "rules, directives or guidelines. Automated-scan findings are heuristic "
    "pattern matches and require human interpretation. Have unresolved legal "
    "questions reviewed by a Sri Lankan legal professional or the Data "
    "Protection Authority before relying on this report."
)


def load_json(path):
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def build_styles():
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(
        name="ReportTitle", fontSize=22, leading=26, spaceAfter=6,
        textColor=colors.HexColor("#1a1a2e"),
    ))
    styles.add(ParagraphStyle(
        name="ReportSubtitle", fontSize=12, leading=16, spaceAfter=4,
        textColor=colors.HexColor("#444444"),
    ))
    styles.add(ParagraphStyle(
        name="SectionHeading", fontSize=14, leading=18, spaceBefore=14,
        spaceAfter=8, textColor=colors.HexColor("#1a1a2e"),
    ))
    styles.add(ParagraphStyle(name="CellText", fontSize=8.5, leading=10.5))
    styles.add(ParagraphStyle(
        name="DisclaimerText", fontSize=8, leading=11,
        textColor=colors.HexColor("#555555"),
    ))
    return styles


def status_cell(status, styles):
    label = STATUS_LABELS.get(status, status or "Not assessed")
    color_hex = STATUS_COLORS.get(status, "#666666")
    return Paragraph(f'<font color="{color_hex}"><b>{label}</b></font>', styles["CellText"])


def summarize_counts(criteria):
    counts = {}
    for c in criteria:
        status = c.get("status", "not_assessed")
        counts[status] = counts.get(status, 0) + 1
    return counts


def build_cover(story, styles, review, scan):
    story.append(Spacer(1, 4 * cm))
    story.append(Paragraph("Sri Lanka PDPA Compliance Report", styles["ReportTitle"]))
    story.append(Paragraph(
        "Personal Data Protection Act, No. 9 of 2022, as amended by Act, No. 22 of 2025",
        styles["ReportSubtitle"],
    ))
    story.append(Spacer(1, 1.2 * cm))

    meta_rows = [
        ["System / module", review.get("system_name", "")],
        ["Scope", review.get("scope", "")],
        ["Reviewed by", review.get("reviewed_by", "")],
        ["Review date", review.get("review_date", "")],
        ["Generated", datetime.now().strftime("%Y-%m-%d %H:%M")],
    ]
    if scan:
        meta_rows.append(["Files scanned (automated)", str(scan.get("files_scanned", "n/a"))])

    table = Table(
        [[Paragraph(f"<b>{k}</b>", styles["CellText"]), Paragraph(str(v), styles["CellText"])] for k, v in meta_rows],
        colWidths=[5 * cm, 10 * cm],
    )
    table.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#cccccc")),
        ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#f2f2f2")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    story.append(table)
    story.append(Spacer(1, 1.5 * cm))
    story.append(Paragraph(DISCLAIMER, styles["DisclaimerText"]))
    story.append(PageBreak())


def build_executive_summary(story, styles, review):
    story.append(Paragraph("Executive summary", styles["SectionHeading"]))
    counts = summarize_counts(review.get("criteria", []))
    rows = [["Status", "Count"]]
    for key in ["fulfilled", "partial", "not_fulfilled", "needs_legal_review", "not_applicable", "not_assessed"]:
        if key in counts:
            rows.append([STATUS_LABELS[key], str(counts[key])])
    table = Table(rows, colWidths=[8 * cm, 3 * cm])
    table.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#cccccc")),
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1a1a2e")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    story.append(table)

    open_qs = review.get("open_legal_questions") or []
    if open_qs:
        story.append(Spacer(1, 0.5 * cm))
        story.append(Paragraph("Open legal questions requiring verification", styles["SectionHeading"]))
        for q in open_qs:
            story.append(Paragraph(f"- {q}", styles["CellText"]))
    story.append(PageBreak())


def build_criteria_table(story, styles, review):
    story.append(Paragraph("Criteria assessment", styles["SectionHeading"]))
    header = ["Section", "Requirement", "Status", "Evidence / gap", "Recommendation"]
    rows = [header]
    for c in review.get("criteria", []):
        evidence_gap = ""
        if c.get("evidence"):
            evidence_gap += f"Evidence: {c['evidence']}"
        if c.get("gap"):
            evidence_gap += ("\n" if evidence_gap else "") + f"Gap: {c['gap']}"
        rows.append([
            Paragraph(c.get("section", ""), styles["CellText"]),
            Paragraph(c.get("title", ""), styles["CellText"]),
            status_cell(c.get("status"), styles),
            Paragraph(evidence_gap.replace("\n", "<br/>"), styles["CellText"]),
            Paragraph(c.get("recommendation", ""), styles["CellText"]),
        ])
    table = Table(rows, colWidths=[2.6 * cm, 3.4 * cm, 2.6 * cm, 4.8 * cm, 4.6 * cm], repeatRows=1)
    table.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#cccccc")),
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1a1a2e")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f7f7fa")]),
    ]))
    story.append(table)
    story.append(PageBreak())


def build_scan_appendix(story, styles, scan):
    if not scan:
        return
    story.append(Paragraph("Appendix: automated scan signals", styles["SectionHeading"]))
    story.append(Paragraph(
        "Heuristic pattern matches from scripts/scan_codebase.py. These are signals for "
        "human/Claude interpretation, not findings on their own.",
        styles["CellText"],
    ))
    story.append(Spacer(1, 0.3 * cm))

    summary = scan.get("summary", {})
    rows = [["Rule", "Severity", "PDPA reference", "Count"]]
    for rule_id, info in sorted(summary.items(), key=lambda kv: kv[1]["count"], reverse=True):
        rows.append([rule_id, info["severity"], info["pdpa_section"], str(info["count"])])
    table = Table(rows, colWidths=[4.5 * cm, 2.2 * cm, 6.3 * cm, 2 * cm], repeatRows=1)
    table.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#cccccc")),
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1a1a2e")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    story.append(table)

    story.append(Spacer(1, 0.4 * cm))
    story.append(Paragraph("Sample locations (up to 15 shown)", styles["CellText"]))
    detail_rows = [["File", "Line", "Rule", "Snippet"]]
    for f in scan.get("findings", [])[:15]:
        detail_rows.append([
            f.get("file", ""), str(f.get("line") or ""), f.get("rule_id", ""),
            (f.get("snippet") or "")[:60],
        ])
    detail_table = Table(detail_rows, colWidths=[5 * cm, 1.3 * cm, 3.7 * cm, 5 * cm], repeatRows=1)
    detail_table.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#dddddd")),
        ("FONTSIZE", (0, 0), (-1, -1), 7.5),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    story.append(detail_table)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--review", required=True, help="Path to review JSON (see review_template.json)")
    parser.add_argument("--scan", help="Optional path to scan_codebase.py output JSON")
    parser.add_argument("--out", default="pdpa-compliance-report.pdf")
    args = parser.parse_args()

    review = load_json(args.review)
    scan = load_json(args.scan) if args.scan else None

    styles = build_styles()
    doc = SimpleDocTemplate(
        args.out, pagesize=A4,
        leftMargin=1.8 * cm, rightMargin=1.8 * cm, topMargin=1.8 * cm, bottomMargin=1.8 * cm,
        title="Sri Lanka PDPA Compliance Report",
    )
    story = []
    build_cover(story, styles, review, scan)
    build_executive_summary(story, styles, review)
    build_criteria_table(story, styles, review)
    build_scan_appendix(story, styles, scan)

    doc.build(story)
    print(f"Report written to {args.out}")


if __name__ == "__main__":
    main()
