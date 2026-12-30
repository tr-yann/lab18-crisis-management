# Standard des playbooks et bibliothèque de réponse

## Structure obligatoire

Chaque playbook consigne finalité, périmètre, propriétaire, statut d'approbation, date de revue, version, hypothèses, exclusions, limites de sûreté, déclencheurs, sources de détection, niveau de confiance, gravité, autorité d'activation, premières actions, actions à éviter, rôles, dépendances, sources de preuves, options de confinement, risques, approbations, retour arrière, impact métier, analyse juridique et données personnelles, critères de reprise, communication, clôture, méthode d'exercice et preuves attendues.

## Séquence commune de réponse

1. Qualifier le signal. Enregistrer source, heure, déclarant et niveau de confiance. Vérifier tout risque immédiat pour les personnes, la sûreté ou les opérations essentielles.
2. Activer le commandement. Désigner directeur et suppléant, confirmer les pouvoirs, fixer objectifs, chantiers, cadence et dossier commun.
3. Déterminer le périmètre. Identifier services, sites, identités, actifs, fournisseurs et dépendances. Distinguer faits, hypothèses et inconnues.
4. Préserver les preuves. Consigner source, contexte d'acquisition, référence temporelle, intégrité et restrictions d'accès.
5. Confiner de manière proportionnée. Évaluer effets attendus, impact service, autorisation, retour arrière et conditions d'arrêt.
6. Reprendre en sécurité. Vérifier sources de restauration, accès administratifs sains, intégrité, surveillance et fonctionnement métier. Obtenir l'acceptation du responsable de service.
7. Clore et améliorer. Consigner le risque résiduel, compléter la chronologie, organiser le retour d'expérience, attribuer les actions et retester.

## Priorités par scénario

| ID | Catégorie | Priorité |
|---|---|---|
| C01 | Compromission des identités et des accès | Identifier identités, sessions, changements de privilèges et services dépendants. |
| C02 | Logiciel malveillant et rançongiciel | Protéger les services essentiels, préserver les preuves et vérifier les sauvegardes. |
| C03 | Hameçonnage et ingénierie sociale | Préserver les messages et évaluer l'exposition des comptes, équipements et paiements. |
| C04 | Intrusion réseau | Cartographier les zones touchées, préserver la télémétrie et valider la segmentation. |
| C05 | Compromission applicative et API | Identifier fonctions et données touchées, préserver les traces et valider les corrections. |
| C06 | Incident de sécurité cloud | Déterminer le périmètre du tenant, préserver les audits et examiner les changements d'identité. |
| C07 | Compromission de terminal | Identifier les équipements, préserver les éléments forensiques et coordonner la reconstruction. |
| C08 | Violation de données et exfiltration | Établir les catégories de données, preuves d'accès, populations et juridictions. |
| C09 | Déni de service | Établir l'impact sur les services et coordonner une mitigation sûre. |
| C10 | Menace interne | Préserver les traces avec coordination juridique et RH et protéger la continuité. |
| C11 | Compromission de la chaîne fournisseurs | Identifier les accès fournisseur et services aval ; vérifier les faits. |
| C12 | Exploitation de vulnérabilité | Distinguer exposition et exploitation confirmée et valider la remédiation. |
| C13 | Incident cryptographique et PKI | Identifier les éléments de confiance et coordonner révocation et remplacement. |
| C14 | Fraude par messagerie et fraude financière | Contacter les contreparties par des canaux vérifiés et préserver les traces. |
| C15 | Compromission mobile et accès distant | Identifier les équipements, sessions et dépendances d'accès distant. |
| C16 | Incident OT, ICS et IoT | Prioriser la sûreté du procédé et coordonner avec les responsables du site. |
| C17 | Incident physique et cyberphysique | Vérifier la sécurité des personnes, coordonner la réponse du site et préserver les preuves. |
| C18 | Défaillance de surveillance et de détection | Déterminer les lacunes de visibilité, la surveillance alternative et les preuves restantes. |
| C19 | Défaillance de sauvegarde, reprise et continuité | Vérifier les points de restauration fiables et activer la continuité. |
| C20 | Incident multi-domaines et en cascade | Établir un commandement intégré, cartographier les dépendances et consolider l'impact. |

Chaque action technique précise objectif, rôle autorisant, actifs concernés, impact attendu, prérequis, preuves à préserver, condition d'arrêt ou de retour arrière et validation. Les instructions proviennent des équipes habilitées et procédures approuvées. Aucun playbook de gestion ne contient de commandes destructrices, d'instructions d'exploitation ou de changements non autorisés en production.

Le responsable juridique et données personnelles consigne entité, juridiction, secteur, type de données, engagements contractuels, fait générateur, destinataire compétent, décideur et source du délai. NIS2, RGPD, DORA et les autres textes ne s'appliquent que si l'entité et l'incident entrent dans leur champ. Les tests échoués restent ouverts jusqu'à un retest concluant.
