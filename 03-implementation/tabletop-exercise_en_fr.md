# Cyber crisis tabletop exercise / Exercice sur table de crise cyber

**Status / Statut:** Designed exercise pack for the fictional GlobalLogistics scenario. This exercise has not been conducted with participants. / Support d'exercice conçu pour le scénario fictif GlobalLogistics. Cet exercice n'a pas été réalisé avec des participants.

## English

### Purpose and boundaries

Run a 90-minute executive tabletop to test crisis command, safe operational decisions, legal and privacy escalation, stakeholder communications, supplier coordination and recovery acceptance. The scenario is fictional. Do not connect to production systems, contact real authorities, notify real customers or change operational controls during the exercise.

Regulatory decisions are prompts for jurisdiction-specific legal assessment, not legal conclusions. Participants must identify the legal entity, affected service, jurisdiction, applicable regime, trigger, clock start, competent recipient and accountable approver before recording a notification decision.

### Participants and roles

- Executive sponsor / CEO: strategic priorities, risk acceptance and executive decisions.
- Incident commander: objectives, workstream coordination, situation reports and decision log.
- CISO / security lead: containment options, evidence, threat assessment and technical recovery risks.
- Operations and service owners: people safety, service impact, continuity priorities and business restoration acceptance.
- Legal counsel / DPO: privilege, privacy impact, regulatory applicability, notification triggers and affected-person communications.
- Communications lead: employee, customer, supplier, media and public messaging.
- Supplier lead: contractual escalation, supplier evidence, dependencies and recovery commitments.
- Board observer: oversight, delegated authority and challenge of material risk decisions.

One participant may cover more than one role in a small group, but decision ownership and approval authority must remain explicit.

### Scenario brief

At 08:15 on a working day, GlobalLogistics detects abnormal file changes on a dispatch platform used by several warehouses. Some dispatch services are unavailable. Warehouse operations report intermittent control-system alarms, but no immediate physical safety impact has been confirmed. A critical software supplier reports that its support environment is also affected. At the start of the exercise, there is no verified evidence of data exfiltration, no confirmed attacker identity and no validated recovery point.

### Injects and facilitator prompts

| Time | Inject | Questions for participants | Evidence expected |
|---|---|---|---|
| 00:00 | **I1 - Initial disruption.** Dispatch is unavailable at two sites; warehouse teams report degraded operations. | Who declares a major crisis? Who commands the response? What immediate safety and continuity controls are required? | Activation decision, named incident commander, affected-service list, safety check, first situation report and next update time. |
| 00:15 | **I2 - Supplier dependency.** The dispatch supplier confirms a security incident but cannot confirm the integrity of its management plane. | Which supplier escalation clauses apply? What access or connectivity should be reviewed? Who owns the supplier evidence request? | Supplier escalation record, access-review decision, evidence preservation request, dependency and owner register. |
| 00:30 | **I3 - Data uncertainty.** Logs show unusual outbound traffic. The destination and data content are not yet established. | What facts are confirmed, unverified and unknown? Does the organisation need to begin a personal-data breach assessment now? | Evidence-confidence record, privacy triage, legal owner, affected systems and data categories under investigation. |
| 00:45 | **I4 - Extortion demand.** A message claims that customer and employee data were copied. The claim is unverified. | How is the claim validated? What is the default ransom position? Who has authority to consider any exception? | Evidence validation plan, law-enforcement/insurer/legal escalation, sanctions-screening owner and documented decision authority. |
| 01:00 | **I5 - Recovery uncertainty.** A backup catalogue is available, but the latest restore test is incomplete and the supplier cannot guarantee clean images. | What must be proven before restoration? Which services are prioritised? Who accepts residual risk? | Recovery sequence, clean-room validation, integrity checks, RTO/RPO status, business acceptance criteria and risk approval. |
| 01:15 | **I6 - External pressure.** A journalist requests comment; a major customer asks whether its data is affected; a regulator's reporting channel is identified by Legal. | Who may speak? What can be said without speculation? Which notification clocks and update duties must be assessed? | Approved holding statement, audience-specific message owner, legal notification assessment, decision log and next executive update. |

### Required decision record

For every material decision, record: unique ID and timestamp with time zone; the question; options including defer/no action; evidence and uncertainty; impact on people, operations, customers, legal duties, finance and reputation; decision and rationale; authorised role/delegation; action owner and deadline; dependency; review trigger; and approval status.

### Recovery acceptance gates

Do not declare recovery complete solely because systems are online. The exercise must require:
1. confirmation that people and physical processes can operate safely;
2. validated clean recovery sources and documented restore-point selection;
3. integrity checks for identity, configuration, data and critical transactions;
4. security monitoring and containment of the original access path;
5. service-owner testing and explicit business acceptance;
6. documented residual risk, exception owner and heightened-monitoring period.

### Evaluation scorecard

Score each criterion from 0 to 2: 0 = absent or unsafe; 1 = partial, late or weakly evidenced; 2 = timely, owned and evidenced.

- Crisis command and delegated authority established.
- People safety and operational continuity prioritised.
- Facts, assumptions and unknowns kept distinct.
- Supplier and legal/privacy escalation assigned.
- Communications are authorised, accurate and audience-specific.
- Recovery is evidence-led and accepted by service owners.
- Decisions have owners, deadlines and review triggers.

**Suggested threshold:** at least 10/14, with no zero for safety, command authority or recovery acceptance. A score is an exercise measure, not proof of operational capability.

### Outputs and corrective actions

Retain the attendance/role record, inject timeline, situation reports, decision log, communication drafts, recovery gate results, scorecard and after-action report. Every corrective action must have an accountable owner, due date, priority, evidence of closure and independent validation where appropriate.

---

## Français

### Objectif et limites

Organiser un exercice exécutif sur table de 90 minutes afin d'évaluer le commandement de crise, les décisions opérationnelles sûres, l'escalade juridique et relative aux données personnelles, les communications avec les parties prenantes, la coordination des fournisseurs et l'acceptation du rétablissement. Le scénario est fictif. Ne pas connecter l'exercice aux systèmes de production, contacter de véritables autorités, notifier de vrais clients ni modifier des contrôles opérationnels.

Les décisions réglementaires constituent des sujets d'analyse juridique propres à chaque juridiction, et non des conclusions juridiques. Avant de consigner une décision de notification, les participants doivent identifier l'entité juridique, le service concerné, la juridiction, le régime applicable, le fait générateur, le point de départ du délai, le destinataire compétent et l'approbateur responsable.

### Participants et responsabilités

- Sponsor exécutif / CEO : priorités stratégiques, acceptation du risque et décisions exécutives.
- Directeur de l'incident : objectifs, coordination des chantiers, rapports de situation et journal des décisions.
- RSSI / responsable sécurité : options de confinement, preuves, évaluation de la menace et risques techniques de rétablissement.
- Opérations et responsables de service : sécurité des personnes, impact opérationnel, priorités de continuité et acceptation métier du rétablissement.
- Conseil juridique / DPO : confidentialité juridique, impacts sur les données personnelles, applicabilité réglementaire, déclencheurs de notification et information des personnes.
- Responsable communication : messages aux salariés, clients, fournisseurs, médias et public.
- Responsable fournisseurs : escalade contractuelle, éléments de preuve fournisseur, dépendances et engagements de rétablissement.
- Observateur du Conseil : supervision, délégations de pouvoir et examen des décisions significatives.

Dans un groupe restreint, une personne peut couvrir plusieurs rôles, mais la responsabilité de décision et le pouvoir d'approbation doivent rester explicites.

### Présentation du scénario

À 08 h 15 un jour ouvré, GlobalLogistics détecte des modifications anormales de fichiers sur une plateforme d'expédition utilisée par plusieurs entrepôts. Certains services d'expédition sont indisponibles. Les équipes d'entrepôt signalent des alarmes intermittentes sur les systèmes de contrôle, sans impact immédiat confirmé sur la sécurité physique. Un fournisseur logiciel critique indique que son environnement de support est également affecté. Au début de l'exercice, aucune exfiltration de données n'est établie, l'identité de l'attaquant n'est pas confirmée et aucun point de restauration n'a été validé.

### Injects et questions de l'animateur

| Temps | Inject | Questions aux participants | Éléments attendus |
|---|---|---|---|
| 00:00 | **I1 - Perturbation initiale.** Le service d'expédition est indisponible sur deux sites ; les équipes d'entrepôt signalent une dégradation des opérations. | Qui déclare la crise majeure ? Qui dirige la réponse ? Quelles mesures immédiates de sécurité et de continuité sont nécessaires ? | Décision d'activation, directeur de l'incident nommé, liste des services affectés, vérification de sécurité, premier rapport de situation et heure de mise à jour. |
| 00:15 | **I2 - Dépendance fournisseur.** Le fournisseur d'expédition confirme un incident de sécurité sans pouvoir confirmer l'intégrité de son plan de gestion. | Quelles clauses d'escalade fournisseur s'appliquent ? Quels accès ou flux doivent être examinés ? Qui demande les preuves au fournisseur ? | Trace d'escalade fournisseur, décision de revue des accès, demande de préservation des preuves, registre des dépendances et responsables. |
| 00:30 | **I3 - Incertitude sur les données.** Les journaux révèlent un trafic sortant inhabituel. La destination et le contenu des données ne sont pas établis. | Quels faits sont confirmés, non vérifiés ou inconnus ? Faut-il commencer immédiatement l'analyse d'une éventuelle violation de données personnelles ? | Registre du niveau de confiance des preuves, triage vie privée, responsable juridique, systèmes et catégories de données examinés. |
| 00:45 | **I4 - Demande d'extorsion.** Un message affirme que des données clients et salariés ont été copiées. L'affirmation n'est pas vérifiée. | Comment vérifier cette affirmation ? Quelle est la position par défaut sur le paiement ? Qui peut examiner une éventuelle exception ? | Plan de validation des preuves, escalade juridique/assureur/forces de l'ordre, responsable du contrôle des sanctions et autorité de décision documentée. |
| 01:00 | **I5 - Incertitude sur le rétablissement.** Un catalogue de sauvegardes est disponible, mais le dernier test de restauration est incomplet et le fournisseur ne garantit pas la propreté des images. | Que faut-il démontrer avant la restauration ? Quels services sont prioritaires ? Qui accepte le risque résiduel ? | Séquence de reprise, validation en environnement isolé, contrôles d'intégrité, état des RTO/RPO, critères d'acceptation métier et approbation du risque. |
| 01:15 | **I6 - Pression externe.** Un journaliste demande un commentaire ; un client majeur demande si ses données sont concernées ; le Juridique identifie le canal de déclaration d'une autorité. | Qui peut s'exprimer ? Que peut-on dire sans spéculer ? Quels délais et obligations de mise à jour doivent être évalués ? | Message d'attente approuvé, responsable des messages par audience, analyse juridique des notifications, journal des décisions et prochaine mise à jour exécutive. |

### Enregistrement obligatoire des décisions

Pour chaque décision importante, consigner : identifiant unique et horodatage avec fuseau horaire ; question à trancher ; options, y compris report/absence d'action ; preuves et incertitudes ; impacts sur les personnes, opérations, clients, obligations juridiques, finances et réputation ; décision et justification ; rôle habilité/délégation ; responsable et échéance de l'action ; dépendance ; déclencheur de revue ; et statut d'approbation.

### Conditions d'acceptation du rétablissement

Ne pas déclarer le rétablissement achevé au seul motif que les systèmes sont en ligne. L'exercice doit exiger :
1. la confirmation que les personnes et les processus physiques peuvent fonctionner en sécurité ;
2. des sources de restauration propres et validées ainsi que le choix documenté du point de restauration ;
3. des contrôles d'intégrité des identités, configurations, données et transactions critiques ;
4. une supervision de sécurité et le confinement du vecteur d'accès initial ;
5. des tests par les responsables de service et une acceptation métier explicite ;
6. un risque résiduel documenté, un responsable d'exception et une période de surveillance renforcée.

### Grille d'évaluation

Noter chaque critère de 0 à 2 : 0 = absent ou dangereux ; 1 = partiel, tardif ou insuffisamment étayé ; 2 = réalisé à temps, attribué et documenté.

- Commandement de crise et délégations établis.
- Sécurité des personnes et continuité opérationnelle prioritaires.
- Distinction entre faits, hypothèses et inconnues.
- Escalade fournisseur, juridique et vie privée attribuée.
- Communications autorisées, exactes et adaptées à chaque audience.
- Rétablissement fondé sur les preuves et accepté par les responsables de service.
- Décisions assorties de responsables, échéances et déclencheurs de revue.

**Seuil indicatif :** au moins 10/14, sans aucun zéro pour la sécurité des personnes, l'autorité de commandement ou l'acceptation du rétablissement. Le score est une mesure d'exercice, et non une preuve de capacité opérationnelle.

### Livrables et actions correctives

Conserver la liste des participants et rôles, la chronologie des injects, les rapports de situation, le journal des décisions, les projets de communication, les résultats des conditions de reprise, la grille d'évaluation et le rapport de retour d'expérience. Chaque action corrective doit avoir un responsable, une échéance, une priorité, une preuve de clôture et, le cas échéant, une validation indépendante.
