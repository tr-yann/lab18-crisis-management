# Incident Taxonomy and Scenario Catalogue

Categories overlap. Select one primary category for reporting and record related categories separately. Record affected services, sites, assets, identities, data classes, suppliers, impact and confidence. An alert alone does not establish compromise.

| ID | Category | Initial response focus |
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

## Severity

| Level | Description | Governance response |
|---|---|---|
| S1 Critical | Immediate threat to people or safety, major critical service failure or severe multi-domain impact | Executive crisis command and relevant emergency procedures |
| S2 High | Material service, data, identity or site impact | Incident command and senior management escalation |
| S3 Moderate | Bounded incident with manageable impact | Named incident owner and scheduled updates |
| S4 Low | Limited event or suspected activity without confirmed material impact | Record, investigate and monitor |

The organisation defines exact thresholds and decision rights. A low-confidence event with potentially severe consequences may require precautionary escalation. Keep attack technique separate from incident category. Record confirmed, suspected and disproven conditions separately. Reclassify when evidence changes and preserve history.
