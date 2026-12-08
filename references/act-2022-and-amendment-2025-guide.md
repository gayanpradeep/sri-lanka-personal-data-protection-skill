# Sri Lanka PDPA — consolidated working guide for software teams

## Source set and interpretation

This guide is based on the two uploaded English texts:
- Personal Data Protection Act, No. 9 of 2022.
- Personal Data Protection (Amendment) Act, No. 22 of 2025.

Read the Acts themselves where exact wording matters. This guide is an engineering-oriented index, not a substitute for the statutory text. In case of inconsistency between Sinhala and Tamil texts, the Acts state that the Sinhala text prevails. The uploaded source set does not establish all later Gazette Orders, regulations, rules, directives or guidelines.

## Principal Act structure

- Section 1: short title and commencement.
- Section 2: application and exclusions.
- Section 3: relationship with other written law.
- Part I, sections 4–12: processing obligations.
- Part II, sections 13–19: data subject rights and appeals.
- Part III, sections 20–26: controllers, processors, DPO, breach, DPIA, mitigation and cross-border flows.
- Part IV, section 27: solicited messages.
- Part V, sections 28 onwards: Data Protection Authority.
- Section 56: definitions.
- Schedules I–V: lawful processing, special categories, consent, criminal investigations and collection transparency.

## Scope and definitions

Section 2 applies where processing takes place wholly or partly in Sri Lanka, or where a controller/processor has specified Sri Lankan connections, offers goods/services to data subjects in Sri Lanka, or specifically monitors behaviour in Sri Lanka in the circumstances stated. It excludes purely personal, domestic or household processing by an individual and data that is not personal data.

Personal data includes information that can identify a data subject directly or indirectly, including identifiers, financial data, location data, online identifiers and factors specific to identity. Processing is broad and includes collection, storage, retrieval, disclosure, transmission, erasure and destruction.

Special categories include data revealing racial or ethnic origin, political opinions, religious or philosophical beliefs, genetic data, biometric data for unique identification, health data, sex life or sexual orientation, offences/criminal proceedings/convictions, and personal data relating to a child.

The statutory definition of processor excludes internal processing such as one department processing for another or an employee processing for an employer. A processor is a separate entity/person processing on behalf of a controller.

## Lawful processing — section 5 and schedules

Schedule I lists grounds:
- Data subject consent.
- Necessity for a contract or pre-contractual steps requested by the data subject.
- Compliance with a legal obligation under written law.
- Emergency threatening life, health or safety.
- Public-interest task or exercise of powers/functions/duties under written law.
- Legitimate interests of controller or third party, unless overridden by the data subject's interests requiring protection, particularly for a child.

Special-category processing must also meet a Schedule II condition. Schedule II includes specified consent, employment/social security/public-health grounds provided by written law and safeguards, emergency, manifestly public data, legal claims, written-law/public-interest grounds with proportionality and safeguards, specified healthcare processing by authorized health professionals, and public-interest archiving/research/statistical purposes with safeguards.

Where consent is used, Schedule III requires the controller to demonstrate consent; separate consent clearly from other matters in a written declaration; assess whether consent is freely given; and inform the individual that consent can be withdrawn.

## Controller obligations — sections 4–12

- Section 4: comply with obligations.
- Section 5: lawful processing.
- Section 6: specified, explicit, legitimate purposes; no incompatible further processing, subject to stated exceptions.
- Section 7: data adequate, relevant and proportionate to purpose.
- Section 8: accuracy and keeping data up to date; rectify/erase inaccurate or outdated data without undue delay.
- Section 9: keep identifiable data only as long as necessary or required, subject to specified archiving/research/statistical exceptions.
- Section 10: integrity and confidentiality through appropriate technical and organizational measures; examples include encryption, pseudonymisation, anonymisation and access controls.
- Section 11: provide Schedule V information and decisions on rights requests in concise, transparent, intelligible and accessible form.
- Section 12(1): implement a Data Protection Management Programme (DPMP) with catalogued records, proportionate design, DPIA-based safeguards, governance integration, oversight, complaint/inquiry/breach mechanisms, periodic review and support for data-subject rights.

2025 Amendment: section 12(2) is repealed. New section 51A authorizes the Authority to issue guidelines on matters under the Act, including DPMP matters under section 12. Do not infer that section 12(1) was repealed.

## Data subject rights — sections 13–19

- Section 13: access to own personal data, confirmation of processing and Schedule V information upon written request.
- Section 14: withdrawal of consent where consent is the basis; objection/request to refrain from further processing for the grounds specified.
- Section 15: request rectification/completion of inaccurate/incomplete data, subject to statutory wording.
- Section 16: request erasure in the circumstances specified, including unlawful processing, withdrawal of consent where applicable, or written law/court order.
- Section 17: response, refusal and timing. Read the amended wording below.
- Section 18: request review of a decision based solely on automated processing in the circumstances stated; 2025 Amendment changes the reference to rights under the Constitution or any written law.
- Section 19: appeal to the Authority against specified refusals; the 2025 Amendment replaces subsections (1)–(3).

### Amended section 17 — response handling

The 2025 Amendment substitutes section 17(1): for a written request under sections 13, 14, 15, 16 or 18, the controller informs the data subject in writing, without undue delay and within one month, whether granted or refused, with reasons unless disclosure is prohibited by written law.

A further two-month extension may be applied for assigned reasons, but the total period must not exceed three months from receipt. The data subject must be informed of the extension before the initial one-month period expires. A refusal must be accompanied by information about the right of appeal to the Authority. Requests are free of charge, subject to criteria/circumstances the Authority may prescribe.

The Act does not itself in the supplied wording define every operational detail for date computation, identity verification, or a complete request-handling process. Verify applicable rules.

## Controller/processor obligations — sections 20–22

Section 20 requires DPO designation/appointment in specified circumstances. The 2025 Amendment:
- Changes section 20(1)(a) from processing by a ministry, government department or public corporation to processing by a Ministry or government department.
- Replaces one category in section 20(1)(b) with processing categories creating risk of harm as determined by Authority guidelines.
- Updates DPO responsibilities.
- Revises the definition of DPO to include a third party not directly employed by the controller/processor who fulfils section 20(5) responsibilities.

Sections 21–22 cover controllers' responsibilities and processors' obligations. Processors must act on written instructions, bind personnel to confidentiality, facilitate audits/inspections, and return or erase copies on written instructions after services end, subject to the Act. Subprocessor arrangements are also addressed.

## Breach notifications — section 23

A controller notifies the Authority of a personal data breach in the form, manner and period determined by rules. Rules determine circumstances for Authority notification and affected-data-subject notification, and the form/manner/content. The supplied Acts do not state a fixed number of hours or days. Never invent one.

## DPIA and mitigation — sections 24–25

Section 24 requires a DPIA before processing involving:
- Systematic and extensive evaluation of personal data or special categories, including profiling.
- Systematic monitoring of publicly accessible areas or telecommunication networks.
- Other processing activities determined by rules considering scope and associated risks.

The DPIA describes safeguards and mitigation. A fresh DPIA is required when methodology, technology or process changes. As amended, section 24(5) requires submission of the DPIA and related information upon written request from the Authority.

The 2025 Amendment repeals section 25(2)–(6), including the previous express prior-consultation process. Section 25(1) retains the obligation to take measures to mitigate risks indicated by the DPIA before processing, under the amended wording.

## Cross-border data flows — amended section 26

The 2025 Amendment repeals and replaces section 26.

A controller or processor may engage in cross-border data flows only where it ensures compliance with Part I, Part II and sections 20–25, as applicable. It must adopt instruments specified by an Authority directive to secure binding and enforceable commitments from the recipient in the third country, providing appropriate safeguards and remedies.

Section 26(3) states exceptions, including:
- Explicit consent after informing the data subject of possible risks.
- Necessity for a contract or requested pre-contractual measures.
- Legal claims.
- Public interest as defined in Schedule I.
- Emergency threatening life, health or safety where the data subject or legal guardian is incapable of giving consent.
- Transit of personal data through Sri Lanka.
- Other prescribed conditions.

Sections 26(4)–(5) provide for restrictions on cross-border data flows by public authorities for prescribed categories of personal data. Confirm relevant directives and prescribed categories before implementation.

## Solicited messages — section 27

Consent is required for solicited messages as described in section 27, subject to section 14 and Schedule III. Provide a free opt-out at collection and each time a message is sent, and identify the nature of the message and the controller/third party on whose behalf it is sent.

## Authority and enforcement

The Act establishes the Data Protection Authority. Part V sets out its objects, powers and functions, including regulation, inquiries, directives, guidance/rules and enforcement. The Act includes administrative penalty and offence provisions. Do not quote current penalty amounts or assert a particular enforcement status without checking the exact statutory provision and current commencement/instruments.

## 2025 Amendment — change index

The Amendment Act, No. 22 of 2025:
1. Section 1: replaces the fixed commencement timeframes with Minister-appointed date(s) by Gazette Order.
2. Section 12: repeals subsection (2).
3. Section 17: replaces request-response rules; adds one-month response period and up to two-month extension (maximum three months total); includes section 18 requests; revises free-of-charge provision.
4. Section 18: adds Constitution alongside written law.
5. Section 19: replaces appeal subsections (1)–(3).
6. Section 20: changes DPO appointment circumstances and functions.
7. Section 24: amends DPIA wording and submission upon written request.
8. Section 25: repeals subsections (2)–(6) and amends section wording.
9. Section 26: repeals and replaces cross-border data-flow framework.
10. Inserts section 51A: Authority may issue guidelines, including on DPMP.
11. Section 52(2): changes a reference from twenty-four months to thirty-six months.
12. Section 53(2)(b): repealed.
13. Section 56: revises definitions of DPO, public authority and third country.
14. Schedule VI: changes “Director-General” to “Chairperson” in the specified paragraph.

## Commencement caution

The 2025 Amendment changes section 1. The Acts provided here do not include the later Gazette Orders that appoint commencement dates for all provisions. Do not treat the entire principal Act as automatically operational on one date based only on the two Acts. Verify the official Gazette Orders and later regulations/rules/directives before making a current legal-status statement or configuring a production deadline.
