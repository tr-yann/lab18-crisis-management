# Lab 18: Crisis Management and Executive Communication

[English](#english-version) | [Français](#french-version)

<a id="english-version"></a>

English Version (Scroll down for French Version)

## Business Problem
A fictional global logistics company experiences a ransomware incident affecting production services. The attackers claim to have exfiltrated customer data; this claim, the volume and the affected population remain unverified. The CISO must establish a Crisis Command Structure and coordinate factual communication with the Board, employees, customers and competent authorities where notification is required.

## Key Features
- **Crisis Command Structure:** A clear RACI matrix for the C-Suite during a crisis (Who talks to the media? Who talks to the lawyers? Who talks to the hackers?).
- **Executive Briefing:** A template for the CISO to brief the CEO and the Board in the first 4 hours.
- **Media & Public Relations:** A template for the official press release.
- **Regulatory Communication:** Assessing NIS2, GDPR and any sector-specific reporting duties separately, with applicability, legal triggers and competent recipients confirmed for the affected entity.

## Third party incident escalation / Escalade des incidents fournisseurs

- [Third party crisis escalation (EN)](04-operations/third-party-crisis-escalation.en.md)
- [Escalade de crise liée à un incident fournisseur (FR)](04-operations/third-party-crisis-escalation.fr.md)

## Advanced implementation / Implémentation avancée

- [Crisis decision-log and recovery-gate assurance (EN/FR)](05-governance/crisis-decision-log-assurance.en-fr.md)
- Deterministic record validator and automated tests: `03-implementation/crisis_assurance.py`, `tests/test_crisis_assurance.py`.

## Repository Structure
- `01-context/`: The ransomware crisis scenario.
- `02-architecture/`: The Crisis Command Structure (Gold, Silver, Bronze teams).
- `03-implementation/`: The Executive Briefing template for the Board.
- `04-operations/`: The Media and Communication playbook.
- `05-governance/`: The overarching Crisis Management Policy.\n- `07-templates/`: Situation reports, decision records, corrective actions, monitoring and after-action review templates.

---

<details>
<summary><b>Cliquez ici pour lire la version française</b></summary>

<br>

<a id="french-version"></a>
# Lab 18 : Gestion de Crise et Communication Exécutive

## Le Problème Métier
Une entreprise mondiale de logistique fictive subit un incident de rançongiciel affectant ses services de production. Les attaquants prétendent avoir exfiltré des données clients ; cette affirmation, le volume et la population concernée restent à vérifier. Le RSSI doit établir une structure de commandement de crise et coordonner une communication factuelle avec le Conseil, les salariés, les clients et les autorités compétentes lorsque leur notification est requise.

## Fonctionnalités Clés
- **Structure de Commandement de Crise :** Une matrice RACI claire pour le C-Suite pendant une crise (Qui parle aux médias ? Qui parle aux avocats ? Qui parle aux hackers ?).
- **Briefing Exécutif :** Un modèle pour que le CISO briefe le CEO et le Conseil dans les 4 premières heures.
- **Médias et Relations Publiques :** Un modèle pour le communiqué de presse officiel.
- **Communication Réglementaire :** Évaluation distincte des obligations de déclaration NIS2, RGPD et sectorielles, après confirmation de l'applicabilité, des faits générateurs juridiques et des destinataires compétents pour l'entité concernée.

## Structure du Répertoire
- `01-context/` : Le scénario de crise par rançongiciel.
- `02-architecture/` : La Structure de Commandement de Crise (équipes Gold, Silver, Bronze).
- `03-implementation/` : Le modèle de Briefing Exécutif pour le Conseil.
- `04-operations/` : Le playbook Médias et Communication.
- `05-governance/` : La Politique globale de Gestion de Crise.\n- `07-templates/` : Modèles de rapports de situation, fiches de décision, actions correctives, surveillance et retour d'expérience.

</details>

## Advanced threat and resilience assurance / Assurance des menaces et de la résilience

- [Advanced threat and resilience assurance (EN/FR)](docs/ADVANCED_THREAT_AND_RESILIENCE_ASSURANCE.en-fr.md)


## Governance and assurance work product / Livrable de gouvernance et d'assurance

- [crisis governance and executive decision log (EN/FR)](05-governance/crisis-governance-and-executive-decision-log.en-fr.md)


## Tabletop exercise / Exercice sur table

- [Cyber crisis tabletop exercise (EN/FR)](03-implementation/tabletop-exercise.en-fr.md)


## Crisis leadership development / Développement du commandement de crise

- [Crisis leadership capability pathway (EN)](docs/CRISIS_LEADERSHIP_CAPABILITY_PATHWAY.en.md)
- [Parcours de commandement de crise (FR)](docs/CRISIS_LEADERSHIP_CAPABILITY_PATHWAY.fr.md)
- [Situation report template (EN)](07-templates/SITUATION_REPORT_TEMPLATE.en.md)
- [Modèle de rapport de situation (FR)](07-templates/SITUATION_REPORT_TEMPLATE.fr.md)
- [Crisis decision record template (EN)](07-templates/DECISION_RECORD_TEMPLATE.en.md)
- [Modèle de fiche de décision de crise (FR)](07-templates/DECISION_RECORD_TEMPLATE.fr.md)
- [Corrective action and monitoring register (EN)](07-templates/CORRECTIVE_ACTION_AND_MONITORING_TEMPLATE.en.md)
- [Registre des actions correctives et de la surveillance continue (FR)](07-templates/CORRECTIVE_ACTION_AND_MONITORING_TEMPLATE.fr.md)
- [After-action review template (EN)](07-templates/AFTER_ACTION_REVIEW_TEMPLATE.en.md)
- [Modèle de retour d'expérience (FR)](07-templates/AFTER_ACTION_REVIEW_TEMPLATE.fr.md)
