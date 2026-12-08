# Software implementation playbook

This playbook converts the Acts' requirements into practical software design patterns. Unless explicitly marked as a statutory requirement, these are engineering recommendations and should not be represented as verbatim legal duties.

## Suggested modules

1. **Personal Data Inventory**
   - Data categories, data subjects, purpose, lawful basis, sensitivity, source, recipients, system locations, retention, owner.
   - Change history and approval.

2. **Privacy Notice Registry**
   - Versioned notices by process/channel.
   - Record which notice version was displayed and when.
   - Store notice text and language.

3. **Consent and Preferences**
   - Purpose-specific consent records and withdrawal events.
   - Separate mandatory service processing from optional marketing.
   - Store evidence, not just a boolean flag.

4. **Data Subject Request (DSR) Case Management**
   - Request types: access, withdraw/object, rectify, erase, automated decision review.
   - Received timestamp, identity-verification status, assigned owner, systems searched, decision, reasons, extension notice, fulfilment and communication evidence.
   - Configurable deadlines and escalation.
   - Do not auto-approve or auto-delete.

5. **Data Retention and Disposal**
   - Retention schedule by record type and legal/business basis.
   - Legal hold and exception workflow.
   - Disposal jobs with approval and evidence.
   - Backups and derived copies must be considered in the disposal design.

6. **Incident and Breach Management**
   - Incident intake, severity/risk assessment, containment, evidence, notification decision, approval, remediation and post-incident review.
   - Configurable deadlines only after verification of current rules.

7. **DPIA Register**
   - Screening questionnaire, assessment, risks, safeguards, residual risk, sign-off and reassessment triggers.
   - Exportable report for Authority request.

8. **Third-Party and Cross-Border Register**
   - Vendors, sub-processors, services, data categories, processing purpose, country, hosting/support/backup locations, contracts, transfer mechanism and review date.
   - Block deployment or data transfer pending required review/approval.

9. **Access and Audit**
   - Role-based access, privileged access review, immutable or tamper-evident audit events where feasible.
   - Audit reads, exports, changes, deletions and administrative access.

10. **Training and Governance**
    - Staff awareness, policy acknowledgements, role assignments, review schedule and management reporting.

## Example data model

Adapt to the project's database and ORM. Do not create all tables blindly; first map the existing system.

### `processing_activities`
- `id`
- `name`
- `purpose`
- `lawful_basis`
- `lawful_basis_rationale`
- `data_subject_categories`
- `personal_data_categories`
- `special_category_flag`
- `collection_source`
- `recipients`
- `processing_locations`
- `retention_rule_id`
- `controller_owner`
- `status`
- `created_at`, `updated_at`

### `privacy_notices`
- `id`
- `notice_key`
- `version`
- `language`
- `content`
- `effective_from`
- `effective_to`
- `approved_by`

### `consent_events`
- `id`
- `subject_reference`
- `purpose_key`
- `notice_version`
- `action` (granted/withdrawn)
- `captured_at`
- `capture_method`
- `evidence_reference`

### `data_subject_requests`
- `id`
- `case_reference`
- `subject_reference`
- `request_type`
- `received_at`
- `identity_check_status`
- `assigned_to`
- `status`
- `initial_due_at`
- `extension_reason`
- `extension_notice_at`
- `extended_due_at`
- `decision`
- `decision_reason`
- `decision_at`
- `appeal_information_sent_at`
- `fulfilled_at`
- `created_at`, `updated_at`

### `data_breach_incidents`
- `id`
- `incident_reference`
- `discovered_at`
- `reported_at`
- `systems_affected`
- `data_categories`
- `data_subject_categories`
- `known_facts`
- `risk_assessment`
- `containment_actions`
- `authority_notification_decision`
- `data_subject_notification_decision`
- `notification_basis`
- `approved_by`
- `remediation_status`

### `retention_rules`
- `id`
- `record_category`
- `purpose`
- `retention_period_or_trigger`
- `legal_basis_or_authority`
- `legal_hold_allowed`
- `disposal_method`
- `approved_by`
- `review_date`

### `vendors_and_transfers`
- `id`
- `vendor_name`
- `service`
- `processor_or_recipient_role`
- `data_categories`
- `processing_purpose`
- `countries`
- `hosting_locations`
- `subprocessors`
- `contract_reference`
- `transfer_assessment`
- `safeguard_instrument`
- `review_date`
- `status`

### `dpia_assessments`
- `id`
- `activity_id`
- `screening_result`
- `assessment_date`
- `risks`
- `safeguards`
- `residual_risk`
- `approved_by`
- `reassessment_trigger`
- `authority_request_received_at`
- `submitted_at`

## UI patterns

### Data Subject Request screen
- Case reference and received date.
- Requester identity and verification status (do not expose full ID number unnecessarily).
- Request type and scope.
- Systems/teams assigned to search.
- Relevant retention/legal-hold checks.
- Decision and reasons.
- Extension reason and notice date.
- Communication log and appeal information.
- Completion evidence.

### Data inventory screen
- Searchable register with data category, purpose, lawful basis, system, owner, recipient, location and retention.
- Warn when a new field is introduced without a purpose and lawful-basis mapping.
- Export for governance review.

### Breach intake screen
- Report incident quickly with minimal required details.
- Restrict access to incident team.
- Capture timestamps, facts, affected data, containment, risk, decisions and approvals.
- Keep notification timing configurable and tied to verified current rules.

### Vendor/cross-border screen
- Vendor and service.
- Data categories and subjects.
- Country, storage, backups and remote support locations.
- Contract and subprocessor evidence.
- Amended section 26 assessment and approval status.
- Review date and owner.

## API design recommendations

- Use authenticated endpoints with server-side authorization.
- Restrict each user to records within their permitted organization/department.
- Use explicit DTOs/allowlists; avoid mass assignment.
- Use pagination and field-level redaction for personal-data searches.
- Separate request submission from privileged decision/fulfilment endpoints.
- Add idempotency for workflows that trigger notifications or deletion.
- Require approval for bulk exports and destructive actions.
- Record audit events without copying full personal-data payloads into logs.

## Minimum test scenarios

### Authorization
- User cannot view another employee/customer's record without authorization.
- Ordinary user cannot access DPO/admin case queues.
- Privileged access is logged.
- Export permission is separate from view permission.

### Data minimization and transparency
- Required fields only are collected for each purpose.
- Privacy notice version is captured.
- Optional marketing consent is not silently enabled.

### Rights workflow
- All request types can be registered and tracked.
- Deadline and extension calculations follow configured, legally verified policy.
- Refusal requires reason and appeal information.
- Erasure is not automatic and respects legal holds/other legal requirements.
- Fulfilment records which systems were searched and what action was taken.

### Security and breach
- Sensitive values are redacted from logs.
- Unauthorized exports are denied.
- Incident access is restricted.
- Breach notification timing is not hard-coded from an unsupported assumption.

### Retention and disposal
- Records due for disposal are identified.
- Legal holds prevent disposal.
- Disposal requires appropriate authorization.
- Audit evidence is retained without retaining unnecessary personal data.

### Vendor and cross-border
- A vendor cannot be marked approved without required assessment evidence.
- Country/location information includes backups and support access.
- Transfers are not enabled solely because a vendor has a generic privacy policy.

## Traceability matrix template

| Legal reference | Requirement / issue | System control | Evidence | Test | Owner | Status |
|---|---|---|---|---|---|---|
| Section 5 / Schedule I | Lawful basis | Processing activity register | Approved basis and rationale | Basis required before activation | Privacy/Business | To assess |
| Sections 6–7 | Purpose and minimization | Field-to-purpose mapping | Data inventory | Unnecessary field rejected | Product/Data owner | To assess |
| Sections 8–9 | Accuracy and retention | Correction and retention workflow | Change/disposal logs | Accuracy and expiry tests | Data owner | To assess |
| Section 10 | Integrity/confidentiality | Access/security controls | Config and audit evidence | Authorization/security tests | IT/Security | To assess |
| Section 11 / Schedule V | Transparency | Versioned privacy notice | Notice version/event | Notice completeness review | Privacy/Legal | To assess |
| Section 12(1) | DPMP | Governance register | DPMP records | Periodic review | Management | To assess |
| Sections 13–19 | Individual rights | DSR case workflow | Case and communication records | Request lifecycle tests | Privacy/Operations | To assess |
| Sections 20–22 | DPO/controller/processor | Role and vendor controls | Appointment/contract records | Responsibility tests | Management/Legal | To assess |
| Section 23 | Breach | Incident workflow | Incident and notification decision | Incident simulation | Security/Privacy | To assess |
| Sections 24–25 | DPIA and mitigation | DPIA register | Assessment and safeguards | High-risk screening test | Privacy/Product | To assess |
| Amended section 26 | Cross-border data flows | Transfer register and approval | Assessment/instrument | Transfer gate test | Legal/IT | To assess |
| Section 27 | Solicited messages | Marketing preference centre | Consent/opt-out evidence | Opt-out test | Marketing/Privacy | To assess |

This matrix is a starting template. Confirm which provisions are in force and what current regulations, rules, directives and guidelines require before marking a control legally mandatory.
