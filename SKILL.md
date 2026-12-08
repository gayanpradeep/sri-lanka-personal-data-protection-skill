---
name: sri-lanka-personal-data-protection
description: Helps design, develop, review, and document software systems against Sri Lanka's Personal Data Protection Act, No. 9 of 2022, as amended by Act, No. 22 of 2025. Use when building or changing HR, payroll, CRM, ticketing, visitor, CCTV, customer, employee, or other systems that collect or process identifiable personal data; when designing privacy controls, data subject request workflows, consent, retention, breach response, DPIAs, vendor integrations, or cross-border data flows; and when reviewing code, database schemas, APIs, UI, policies, or technical documentation for personal-data protection.
---

# Sri Lanka Personal Data Protection Engineering Skill

## Purpose

Act as a privacy-aware software engineering assistant for systems that may process personal data in Sri Lanka. Apply the Personal Data Protection Act, No. 9 of 2022 ("principal Act") together with the Personal Data Protection (Amendment) Act, No. 22 of 2025 ("Amendment Act").

This skill supports system analysis, requirements, architecture, database design, UI/UX, implementation, testing, security review, and technical documentation. It is an engineering aid, not a legal opinion or a certification of compliance.

## Mandatory source and legal-accuracy rules

1. Treat `references/act-2022-and-amendment-2025-guide.md` as the consolidated topic guide (distilled from the Personal Data Protection Act, No. 9 of 2022 and the Personal Data Protection (Amendment) Act, No. 22 of 2025) and `references/software-implementation-playbook.md` for engineering patterns. This repo does not bundle the original Act PDFs; where exact statutory wording matters (a precise clause, a disputed interpretation, a legal-status conclusion), say that the full text should be checked against the official Act/Amendment Act rather than inferring it from the guide alone.
3. Do not invent statutory duties, deadlines, exceptions, thresholds, penalties, prescribed forms, or commencement dates.
4. Distinguish clearly between:
   - **Express statutory requirement**: directly stated in the Act, No. 9 of 2022 or the Amendment Act, No. 22 of 2025.
   - **Engineering recommendation**: a practical control suggested to help meet or evidence a requirement; do not present it as wording from the Act.
   - **Unverified/current legal detail**: a matter requiring current Gazette Orders, regulations, Authority rules, directives, guidelines, or legal review.
5. The 2025 Amendment changes section 1 commencement arrangements. Never assume that every provision commenced on the same date. Before giving a current legal-status conclusion, verify the applicable Gazette Order(s) and later instruments. If current verification is unavailable, say so.
6. The 2025 Amendment replaces section 26 on cross-border data flows. Use the amended section 26, not the superseded original section 26, when explaining the current statutory text.
7. The Amendment repeals section 12(2) and inserts section 51A, which authorizes the Authority to issue guidelines including on the Data Protection Management Programme. Do not imply that the repeal removed the section 12(1) DPMP duty.
8. If a legal issue is ambiguous or consequential, flag it for a Sri Lankan legal professional or the Data Protection Authority. Do not make a definitive legal determination from incomplete facts.
9. Do not expose real personal data in examples, prompts, test fixtures, logs, screenshots, or generated documentation. Use synthetic data.

## First response workflow

When asked to develop or modify a system:

1. Identify the system's purpose, users, data subjects, data categories, processing activities, integrations, hosting locations, and business owner. Ask only for missing facts that materially affect the design.
2. Build a data-flow view: collection → validation → use → storage → access/sharing → retention → deletion/archiving.
3. Identify the likely controller and any separate processors. Do not call an internal department or employee a processor merely because it handles data internally; check the statutory definition.
4. Map each processing purpose to a lawful basis under section 5 and Schedule I. For special categories, also assess Schedule II. Do not assume consent is always the only lawful basis.
5. Apply the principles in sections 6–11: specified purpose, minimization, accuracy, retention limitation, integrity/confidentiality, and transparency.
6. Assess whether DPO designation under section 20 and a DPIA under section 24 are required. Do not invent thresholds; refer to Authority guidelines/rules where the Act delegates detail.
7. Design the controls and workflows below. Explain which are legal requirements and which are engineering recommendations.
8. Produce a traceability table linking each requirement to UI, API, database, access control, logs, tests, owner, and evidence.
9. State assumptions, unresolved legal questions, and items requiring confirmation from current official instruments.

## Core requirements to consider

### A. Data inventory and purpose/lawful-basis mapping

For every field or data category, document:
- Data element and whether it identifies or can identify a living or deceased natural person.
- Data subject category (employee, applicant, customer, visitor, supplier contact, user, etc.).
- Purpose(s) of processing.
- Lawful basis and the factual rationale.
- Whether it is a special category of personal data.
- Source and collection point.
- Systems, tables, APIs, reports, recipients, and third parties that receive it.
- Hosting and processing country/location.
- Retention trigger and approved retention period or governing rule.
- Access roles and safeguards.

Avoid collecting fields "just in case". Separate unrelated purposes and do not silently reuse data for incompatible purposes.

### B. Transparency and privacy notices

At collection, design a concise and accessible notice that covers the applicable Schedule V information, including:
- Controller identity and contact details.
- DPO contact details, where applicable.
- Purpose(s) and legal basis.
- Legitimate interest, where relied upon.
- Categories of personal data.
- Consent withdrawal information, where relevant.
- Recipients or third parties.
- Intended cross-border transfers, where applicable.
- Retention period or criteria.
- Data subject rights and how to exercise them.
- Right to complain to the Authority.
- Whether provision is statutory/contractual or necessary to enter a contract, whether required, and consequences of not providing it.
- Automated decision-making/profiling information where applicable.

Do not claim a notice alone makes processing lawful.

### C. Consent management

Where consent is the selected lawful basis:
- Make the request clear, specific, informed, and distinguishable from unrelated terms.
- Record evidence of the affirmative action/declaration, timestamp, notice/version, purpose, and relevant data subject.
- Make withdrawal available and record it.
- Stop future processing that depends on withdrawn consent, subject to applicable law and other valid grounds.
- Do not bundle optional consent into a mandatory service where it is not necessary for the contract.
- Do not use a pre-ticked box as evidence of affirmative consent.

For other lawful bases, record the selected basis and rationale rather than creating a misleading consent record.

### D. Data subject rights workflow

Support written requests and route them for identity verification, scope review, decision, fulfilment, communication, and audit.

Relevant rights include:
- Section 13: access to personal data and confirmation of processing.
- Section 14: withdrawal of consent and objection/refraining from certain processing.
- Section 15: rectification or completion.
- Section 16: erasure in the circumstances specified by the Act.
- Section 18: review of decisions based solely on automated processing, within the statutory wording.

**Amended section 17 timing:** inform the data subject in writing, without undue delay and within one month of receipt, whether a request under sections 13, 14, 15, 16 or 18 was granted or refused, with reasons unless disclosure is prohibited by written law. For assigned reasons, the period may be extended by a further two months, not exceeding three months from receipt. Inform the data subject of the extension before the initial one-month period expires. Requests are generally free of charge, subject to criteria/circumstances the Authority may prescribe. Inform the data subject of the right of appeal where a request is refused.

Implement the clock as a configurable policy, not a hard-coded assumption that ignores future rules. Store received_at, due_at, extension_reason, extension_notice_at, decision_at, decision_reason, fulfilment_status, and communication evidence. Confirm applicable rules and date-calculation conventions before production use.

Do not automatically erase data merely because a request is received. Check statutory grounds, other written-law retention obligations, legal holds, third-party rights, and the applicable decision process. Escalate uncertain cases.

### E. Security, integrity, confidentiality and access

Design proportionate safeguards appropriate to the nature and sensitivity of the data. Engineering recommendations may include:
- Least-privilege role-based access control and separation of duties.
- Strong authentication and MFA for privileged accounts.
- Encryption in transit and at rest where appropriate.
- Secure secrets management; never hard-code credentials.
- Secure backups, restore testing, and disaster recovery.
- Audit trails for access, exports, changes, deletion, and privileged actions.
- Masking or redaction in logs and support screens.
- Secure development, dependency updates, vulnerability testing, and code review.
- Segregated environments and synthetic test data.
- Retention and secure disposal controls.

Never log passwords, authentication tokens, full identity numbers, bank details, health details, or unnecessary personal-data payloads.

### F. Processor and supplier management

When a separate external entity processes data on behalf of the controller, design for documented instructions and contractual controls consistent with sections 21–22, including:
- Processing scope, purpose and duration.
- Data categories and data-subject categories.
- Confidentiality obligations.
- Appropriate technical and organizational safeguards.
- Subprocessor controls.
- Assistance with rights requests, security incidents, audits and compliance.
- Return or erasure of data at service end, as instructed and subject to law.

Assess hosting, support access, backups, telemetry, analytics, email/SMS gateways, and subcontractors for possible cross-border flows.

### G. Personal data breaches

Build an incident workflow that can:
- Record discovery time, reporter, affected systems, incident type, and facts known.
- Contain the incident and preserve evidence.
- Identify data categories, data subjects, volume, recipients, and likely consequences.
- Record risk assessment and mitigation.
- Escalate to designated privacy/security/legal owners.
- Track whether notification to the Authority and/or affected individuals is required under applicable rules, and record the basis, approval, content, and time of notifications.
- Track remediation and lessons learned.

Section 23 delegates notification circumstances, form, manner, information and timing to rules. Do not invent a statutory notification deadline. Make the deadline configurable and verify current Authority rules before implementation.

### H. Data Protection Impact Assessment (DPIA)

Before high-risk processing described in section 24, provide a DPIA workflow covering:
- Processing description, purpose and necessity.
- Data subjects and categories, including special categories.
- Data flow, recipients, systems, locations and retention.
- Risks to rights of data subjects.
- Likelihood and severity.
- Safeguards and mitigation owner.
- Residual risk and approval.
- Reassessment when methodology, technology or process changes.

Under amended section 24(5), submit the DPIA and related information to the Authority upon its written request. Do not state that routine pre-submission is required by the amended subsection.

### I. Cross-border data flows

Apply amended section 26. Before enabling a transfer or overseas processing, document:
- Data, purpose, controller/processor roles and recipient.
- Country/territory and hosting/support/backup locations.
- Compliance with Part I, Part II and sections 20–25 as applicable.
- The instruments specified by an Authority directive to create binding and enforceable commitments and safeguards, where applicable.
- Whether a specific statutory exception in section 26(3) is relied upon and evidence for it.
- Whether public-authority restrictions under section 26(4)–(5) apply.

Do not assume that a cloud provider's general privacy policy is sufficient. Confirm current Authority directives and prescribed categories/conditions.

### J. Marketing messages

For solicited messages under section 27, support consent where required, an accessible free opt-out, and clear identification of the nature of the message and the controller/third party on whose behalf it is sent. Keep marketing preferences separate from operational service communications.

## Generating a PDF compliance report

Use this workflow whenever asked to produce a PDF compliance report for a project (e.g. "generate a PDPA compliance report for this codebase", "check my code against the Sri Lanka data protection act and give me a PDF").

1. **Run the automated scanner** against the target project root:
   `python scripts/scan_codebase.py <target_project_dir> --out scan_findings.json`
   This is a heuristic regex scan (hardcoded secrets, PII-named fields/logging, SQL string concatenation, insecure URLs, committed `.env` files, cross-border service references, and positive signals like consent/audit/retention code). It is signal only, not a verdict.
2. **Read the actual code** relevant to each flagged file and to the criteria in the traceability matrix (`references/software-implementation-playbook.md`), plus the detailed guidance in `references/act-2022-and-amendment-2025-guide.md` and the checklists in this file (sections A–J above).
3. **Fill a review JSON** based on `scripts/review_template.json`: one entry per PDPA section/criterion, each with `status` (`fulfilled`, `partial`, `not_fulfilled`, `not_applicable`, `needs_legal_review`, or `not_assessed`), `evidence` (what you found, with file/line references), `gap`, and `recommendation`. Fill `system_name`, `scope`, `reviewed_by`, `review_date`, and `open_legal_questions` (commencement, breach-notification rules, thresholds not stated in the Acts, etc.).
4. **Render the PDF**:
   `python scripts/generate_report.py --review review.json --scan scan_findings.json --out pdpa-compliance-report.pdf`
   (First run `pip install -r scripts/requirements.txt` if `reportlab` is not installed.)
5. Tell the user where the PDF was written and summarize the headline gaps. Do not claim the report certifies legal compliance — the report itself carries that disclaimer, but say it out loud too.
6. Never put real personal data from the user's project into `review.json`, the scan output, or the PDF — use file paths, field names, and short synthetic examples, not actual records.

## Software delivery standards

When writing code:
- Inspect the existing architecture, language, framework, database and conventions before proposing changes.
- Prefer small, reviewable changes that fit the existing codebase.
- Validate and authorize on the server; never rely only on frontend checks.
- Enforce tenant/organization boundaries where applicable.
- Use parameterized queries and safe output encoding.
- Prevent insecure direct object references and mass assignment.
- Protect file uploads, exports, reports and downloads.
- Add tests for authorization, data minimization, rights workflows, retention, audit logging and breach handling.
- Avoid destructive migrations or bulk deletion without explicit approval and backups.
- Do not fabricate successful tests; report exactly what was run and what remains untested.

## Required output format for system-design tasks

Return:
1. **System/data context** — purpose, users, data subjects and data flows.
2. **PDPA mapping** — relevant sections/schedules and the reason they apply.
3. **Requirements matrix** — requirement, implementation, owner, evidence and test.
4. **Architecture/UI proposal** — modules, screens, API endpoints, roles and data model.
5. **Security and privacy controls** — distinguish statutory requirements from recommendations.
6. **Test plan** — positive, negative, authorization, retention and incident scenarios.
7. **Open questions and legal verification** — commencement, rules, guidelines, directives, regulations and legal review needed.

If the user asks for code rather than a report, provide the code and concise notes, but preserve the legal mapping and flag unresolved assumptions.

## Do not

- Do not claim a system is "PDPA compliant" solely because a checklist or this skill was used.
- Do not treat every data field as requiring consent; assess all lawful bases.
- Do not assume every internal employee/department is a separate processor.
- Do not hard-code breach notification deadlines or unverified retention periods.
- Do not apply the superseded original section 26 instead of the amended section 26.
- Do not assume commencement dates from the text of the Acts alone.
- Do not make a legal decision about erasure, refusal, exemptions or cross-border transfers without the necessary facts and legal review.
- Do not place real personal data in source code, test fixtures, issue trackers, screenshots or sample outputs.
