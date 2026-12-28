# Crisis decision-log and recovery-gate assurance / Assurance du journal de décision et des critères de reprise

## English

The validator checks the completeness and traceability of tabletop decision records. It requires unique decision IDs, timezone-aware timestamps, questions, evidence references, uncertainty, impact assessment, rationale, delegated authority, action owner, deadline, dependency, review trigger and approval status.

For a conducted exercise it also requires exercise identity, facilitator, participants, a valid time window, an after-action review reference and six recovery acceptance gates: people/process safety, clean recovery source, identity/configuration/data integrity, containment of the original access path, service-owner acceptance and residual-risk approval. Every gate needs an owner and evidence reference. Any failed or untested gate prevents readiness for executive review.

A design-only record is explicitly returned as DESIGN_ONLY_NOT_EXECUTED. A complete conducted record can only be routed to executive review; the tool never declares a real service recovered or accepts residual risk. Exercise evidence must be authentic, dated, attributable and retained under the organisation's policy.

## Français

Le validateur vérifie l'exhaustivité et la traçabilité des journaux de décision d'un exercice sur table. Il exige des identifiants de décision uniques, des horodatages avec fuseau, les questions, références de preuves, incertitudes, évaluations d'impact, justifications, autorités déléguées, responsables d'action, échéances, dépendances, déclencheurs de réexamen et statuts d'approbation.

Pour un exercice réalisé, il exige également l'identité de l'exercice, un facilitateur, des participants, une période valide, une référence de retour d'expérience et six critères d'acceptation de la reprise : sûreté des personnes et des processus, source de restauration saine, intégrité des identités/configurations/données, confinement du vecteur d'accès initial, acceptation par le responsable de service et approbation du risque résiduel. Chaque critère exige un responsable et une référence de preuve. Tout critère en échec ou non testé empêche le passage à la revue de direction.

Un dossier de conception seule reçoit explicitement le statut DESIGN_ONLY_NOT_EXECUTED. Un dossier complet d'exercice réalisé peut uniquement être transmis à la revue de direction ; l'outil ne déclare jamais qu'un service réel est rétabli et n'accepte jamais un risque résiduel. Les preuves d'exercice doivent être authentiques, datées, attribuables et conservées conformément à la politique de l'organisation.
