# Crisis Decision Record Template

Create a separate record for every material decision. Do not overwrite an earlier decision. Record reversals as new decisions linked to the original.

## Required fields
- id: DEC-YYYY-NNN
- timestamp: ISO 8601 with UTC offset
- question: the decision question to resolve
- evidence_references: one or more stable evidence identifiers
- uncertainties: explicit list of unknowns and limitations
- impact_assessment: impact on people, operations, customers, legal duties, finance and reputation
- decision: selected option, including defer or no action where relevant
- rationale: why the option is proportionate to the available evidence
- decision_authority: role and delegated authority
- action_owner: one accountable person or role
- deadline: ISO 8601 with UTC offset
- dependency: prerequisite or state none
- review_trigger: event or new evidence that requires reassessment
- approval_status: APPROVED, PENDING or REJECTED

## Decision discipline
1. State the question before discussing solutions.
2. Identify the available options, including the consequences of delay.
3. Separate confirmed facts from assumptions and hypotheses.
4. Consider safety, service continuity, evidence preservation and legal constraints.
5. Name the decision authority and verify that the delegation is valid.
6. Record the action owner and deadline.
7. Define the condition that will reopen the decision.
8. Communicate the decision to affected workstreams and record acknowledgement.

Use these field names in machine-readable records submitted to the crisis assurance validator. The validator checks record completeness. It does not decide whether a decision is correct or whether the authority is legally sufficient.
