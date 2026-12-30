# Playbook Standard and Response Library

## Mandatory structure

Each playbook records purpose, scope, owner, approval status, review date, version, assumptions, exclusions, safety limits, triggers, detection sources, confidence, severity, activation authority, first actions, actions to avoid, roles, dependencies, evidence sources, containment options, risks, approvals, rollback conditions, business impact, legal and privacy assessment, recovery gates, communication, closure criteria, exercise method and evidence requirements.

## Common response sequence

1. Qualify the signal. Record source, time, reporter and confidence. Check immediate risk to people, safety and essential operations.
2. Activate command. Appoint commander and deputy, confirm authority, set objectives, workstreams, update cadence and shared records.
3. Establish scope. Identify affected services, sites, identities, assets, suppliers and dependencies. Separate facts, assumptions and unknowns.
4. Preserve evidence. Record source, acquisition context, time standard, integrity and access restrictions.
5. Contain proportionately. Assess expected effect, service impact, authorisation, rollback and stop conditions before disruptive action.
6. Recover safely. Verify trusted restoration sources, clean administrative access, system integrity, monitoring and business function. Obtain service owner acceptance.
7. Close and improve. Record residual risk, complete the timeline, conduct an after-action review, assign corrective actions and retest.

## Scenario response priorities

| ID | Category | Priority |
|---|---|---|
| C01 | Identity and access compromise | Identify affected identities, sessions, privilege changes and dependent services. |
| C02 | Malware and ransomware | Protect essential services, preserve evidence and verify backup integrity. |
| C03 | Phishing and social engineering | Preserve messages and assess account, device and payment exposure. |
| C04 | Network intrusion | Map affected zones, preserve telemetry and validate segmentation. |
| C05 | Application and API compromise | Identify affected functions and data, preserve records and validate fixes. |
| C06 | Cloud security incident | Establish tenant scope, preserve audit trails and review identity changes. |
| C07 | Endpoint compromise | Identify device scope, preserve forensic material and coordinate rebuild. |
| C08 | Data breach and exfiltration | Establish data classes, access evidence, populations and jurisdictions. |
| C09 | Denial of service | Establish service impact and coordinate safe mitigation. |
| C10 | Insider threat | Preserve records with legal and HR coordination and protect continuity. |
| C11 | Supply chain compromise | Identify supplier access and downstream services; verify facts. |
| C12 | Vulnerability exploitation | Distinguish exposure from confirmed exploitation and validate remediation. |
| C13 | Cryptography and PKI incident | Identify trust material and coordinate revocation and replacement. |
| C14 | Business email and financial fraud | Contact counterparties through verified channels and preserve transaction records. |
| C15 | Mobile and remote access compromise | Identify devices, sessions and remote access dependencies. |
| C16 | OT, ICS and IoT incident | Prioritise process safety and coordinate with authorised site leads. |
| C17 | Physical and cyber-physical incident | Account for people, coordinate site response and preserve evidence. |
| C18 | Monitoring and detection failure | Establish visibility gaps, alternate monitoring and remaining evidence. |
| C19 | Backup, recovery and continuity failure | Verify trusted restore points and activate safe continuity arrangements. |
| C20 | Multi-domain and cascading incident | Establish integrated command, map dependencies and consolidate impact. |

Technical actions state objective, authorising role, affected assets, expected impact, preconditions, evidence to preserve, stop or rollback condition and post-action validation. Technical instructions come from authorised teams and approved procedures. Do not include destructive commands, exploit instructions or unapproved production changes.

The legal and privacy lead records entity, jurisdiction, sector, data type, contractual commitments, legal trigger, competent recipient, decision owner and deadline source. NIS2, GDPR, DORA and other rules apply only where the entity and incident fall within scope. Failed exercise tests remain open until retested.
