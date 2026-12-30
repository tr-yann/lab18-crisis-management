# Modèle de fiche de décision de crise

Créer une fiche distincte pour chaque décision significative. Ne pas écraser une décision antérieure. Consigner toute révision sous une nouvelle décision liée à l'originale.

## Champs obligatoires
- id : DEC-AAAA-NNN
- timestamp : format ISO 8601 avec décalage UTC
- question : question à résoudre
- evidence_references : une ou plusieurs références de preuve stables
- uncertainties : liste explicite des inconnues et limites
- impact_assessment : impact sur les personnes, opérations, clients, obligations juridiques, finances et réputation
- decision : option retenue, y compris le report ou l'absence d'action lorsque pertinent
- rationale : justification de la proportionnalité de l'option au regard des preuves disponibles
- decision_authority : rôle et délégation de pouvoir
- action_owner : une personne ou fonction responsable
- deadline : format ISO 8601 avec décalage UTC
- dependency : prérequis ou mention aucune
- review_trigger : événement ou nouvelle preuve imposant une réévaluation
- approval_status : APPROVED, PENDING ou REJECTED

## Discipline de décision
1. Formuler la question avant de discuter des solutions.
2. Identifier les options disponibles, y compris les conséquences d'un délai.
3. Distinguer les faits confirmés des hypothèses et des pistes.
4. Examiner la sûreté, la continuité des services, la préservation des preuves et les contraintes juridiques.
5. Nommer l'autorité de décision et vérifier la validité de sa délégation.
6. Consigner le responsable de l'action et son échéance.
7. Définir la condition qui entraînera la réouverture de la décision.
8. Communiquer la décision aux chantiers concernés et consigner leur prise en compte.

Utiliser ces noms de champs dans les dossiers lisibles par machine transmis au validateur d'assurance de crise. Le validateur contrôle l'exhaustivité du dossier. Il ne détermine ni la pertinence de la décision ni la suffisance juridique de la délégation.
