[Read in English](executive-briefing_en.md) | Version Française

# Briefing exécutif : incident de rançongiciel (illustratif)

**À :** CEO et Conseil d'administration  
**De :** RSSI (rôle dans le cas d'étude)  
**Heure :** vendredi, 16 h 00 (deux heures après la première alerte du scénario)  
**Classification :** CONFIDENTIEL

> **Avis relatif au cas d'étude :** il s'agit d'un modèle de briefing fictif. L'événement, l'état opérationnel et les chiffres d'impact sont illustratifs et ne doivent pas être présentés comme un incident réel.

## 1. Situation
À 14 h 00 dans le scénario, un rançongiciel a perturbé les services ERP centraux et de gestion des entrepôts. Les attaquants prétendent avoir exfiltré des informations sur les clients et les salariés. Cette affirmation, le volume de données et le périmètre restent à vérifier dans le cadre de l'investigation forensique. Aucun dommage physique n'est confirmé à l'heure de ce briefing ; la sécurité des personnes et les conditions opérationnelles doivent continuer à être surveillées.

## 2. État actuel
- **Confinement :** les systèmes affectés ont été isolés du reste du réseau. L'étendue de la compromission fait encore l'objet d'une investigation.
- **Opérations :** l'activité d'expédition des entrepôts est perturbée. Les procédures de continuité et les solutions manuelles sûres sont en cours d'évaluation.
- **Données :** des sauvegardes hors ligne sont disponibles ; leur disponibilité ne prouve pas encore qu'elles sont récupérables. Leur intégrité et leur isolement doivent être validés avant toute restauration.

## 3. Actions immédiates
- **Technique (réponse à incident) :** préserver les preuves, déterminer l'étendue de la compromission, valider les sauvegardes et préparer un plan de reprise contrôlé.
- **Juridique et vie privée :** déterminer si des données personnelles ont été consultées ou exfiltrées, établir l'horodatage de prise de connaissance par le responsable du traitement et évaluer les articles 33 et 34 du RGPD.
- **Communication :** préparer un message d'attente factuel. Ne pas spéculer sur l'attribution, le volume des données ou les délais de rétablissement.

## 4. Demande d'extorsion
Les attaquants exigent une rançon. La position par défaut est de ne pas payer. Aucun engagement de paiement ou de négociation ne doit être pris avant consultation du conseil juridique, des forces de l'ordre, de l'assureur et des autorités compétentes, y compris une vérification des sanctions. Le paiement ne garantit ni la récupération des systèmes ni la suppression des données volées. L'existence de sauvegardes n'élimine pas les risques d'extorsion ou d'exposition des données.

## 5. Évaluation réglementaire
- **NIS2 :** confirmer d'abord si l'entité juridique et l'activité affectées relèvent du champ de NIS2 et si l'événement atteint le seuil d'incident significatif. Le cas échéant, l'alerte précoce doit être transmise sans retard injustifié et dans les 24 heures suivant la prise de connaissance de l'incident significatif par l'entité. Le destinataire est le CSIRT ou l'autorité compétente désignée par la transposition nationale applicable ; ne pas présumer que l'ANSSI est le bon circuit sans l'avoir confirmé.
- **RGPD :** si la violation de données personnelles est susceptible d'engendrer un risque pour les personnes, notifier l'autorité de contrôle compétente sans retard injustifié et, si possible, dans les 72 heures suivant la prise de connaissance par le responsable du traitement. La CNIL n'est destinataire que si elle est l'autorité compétente pour ce traitement. Une notification par étapes est possible lorsque les informations sont incomplètes ; une divulgation publique ou une preuve d'exfiltration n'est pas un préalable à l'évaluation ni à la décision de notification.
- **DORA :** le seul fait que des systèmes financiers soient affectés ne déclenche pas DORA. L'inclure uniquement si une entité financière relevant de DORA est elle-même concernée et si l'incident répond aux critères de classification et de déclaration applicables.

## 6. Décisions requises
1. Approuver l'activation de l'assurance cyber et des dispositifs externes de réponse à incident.
2. Autoriser l'intervention de spécialistes forensiques, sous réserve des vérifications d'achat et de conflits d'intérêts.
3. Approuver le plan de communication interne aux salariés et son calendrier.
4. Confirmer le décideur exécutif pour les priorités de rétablissement des services et toute acceptation de risque significative.
