# Corrective Action and Continuous Monitoring Register

Use one row per finding or improvement. Keep the original finding linked to the corrective action and the retest.

| Field | Required content |
|---|---|
| Action ID | Unique identifier |
| Source | Incident, exercise, audit, detection test or review reference |
| Finding | Evidence-backed condition or control weakness |
| Risk and impact | Operational, safety, legal, financial, customer or reputational consequence |
| Priority | Critical, High, Medium or Low with rationale |
| Treatment | Correct, mitigate, transfer or formally accept through authorised governance |
| Deliverable | Specific change or control improvement |
| Accountable owner | One named role or person |
| Due date | Agreed date |
| Dependencies | Teams, suppliers, approvals or technical prerequisites |
| Status | Open, In progress, Blocked, Ready for retest or Closed |
| Closure evidence | Configuration, test, approval or other verifiable evidence |
| Retest | Test ID, date, reviewer and result |
| Residual risk | Remaining exposure and authorised owner |
| Monitoring signal | Log, alert, control metric or operational indicator |
| Threshold | Trigger for investigation or escalation |
| Monitoring owner | Person or team accountable for review |
| Review cadence | Continuous, daily, weekly or monthly as appropriate |
| Escalation route | Named operational and governance route |

## Closure rules
- An action is not closed because a document was updated or a configuration was changed.
- Closure requires evidence that the intended control works under the defined test conditions.
- Repeat the original test and relevant adjacent tests.
- Record failed retests and reopen the action where necessary.
- Residual risk must be accepted by an authorised role, not by the action owner alone unless formally delegated.
- Define a monitoring period and exit criteria after material remediation.
- Feed recurring findings into risk treatment, investment planning, supplier governance and exercise design.

## Review questions
- Is the original failure condition now prevented or detected?
- Can the control owner produce current evidence?
- Are alert thresholds actionable and assigned?
- Are dependencies and supplier obligations addressed?
- Has the change created new operational or safety risks?
- Is residual risk visible to the correct governance body?
