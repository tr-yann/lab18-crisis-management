# Taxonomie des incidents et catalogue de scénarios

Les catégories se recoupent. Choisir une catégorie principale pour le reporting et enregistrer les catégories associées. Consigner services, sites, actifs, identités, classes de données, fournisseurs, impact et niveau de confiance. Une alerte seule ne suffit pas à établir une compromission.

| ID | Catégorie | Priorité de réponse initiale |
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

## Gravité

| Niveau | Description | Réponse de gouvernance |
|---|---|---|
| S1 Critique | Menace immédiate pour les personnes ou la sûreté, défaillance majeure d'un service essentiel ou impact multi-domaines grave | Commandement exécutif de crise et procédures d'urgence |
| S2 Élevé | Impact matériel sur un service, des données, identités ou sites | Commandement d'incident et escalade vers la direction |
| S3 Modéré | Incident circonscrit dont l'impact reste maîtrisable | Responsable désigné et mises à jour planifiées |
| S4 Faible | Événement limité sans impact matériel confirmé | Enregistrer, investiguer et surveiller |

L'organisation définit les seuils et pouvoirs précis. Un événement peu documenté mais potentiellement grave peut justifier une escalade préventive. Distinguer technique d'attaque et catégorie d'incident. Distinguer faits confirmés, suspectés et réfutés. Conserver l'historique des classifications.
