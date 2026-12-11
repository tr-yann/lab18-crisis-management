[🇬🇧 Read in English](crisis-command-structure_en.md) | 🇫🇷 Version Française

# Structure de Commandement de Crise

## 1. La Règle d'Or : Séparation des Tâches
Pendant une crise, le CISO ne peut pas tout faire. Si le CISO est occupé à lire les logs du pare-feu, il ne gère pas le Conseil. Nous utilisons la structure de commandement "Or-Argent-Bronze" (empruntée au militaire et aux services d'urgence).

## 2. L'Équipe Or (Stratégique)
**Rôle :** Gérer l'impact métier, les risques juridiques et la réputation publique. Ils ne regardent pas les logs techniques.
- **Membres :** CEO, CISO, Directeur Juridique (CLO), Directeur de la Communication (CCO), CFO.
- **Fréquence :** Réunion toutes les 2 heures.
- **Objectif :** Approuver les budgets, décider si la rançon sera payée (généralement non) et approuver les communications officielles.

## 3. L'Équipe Argent (Tactique)
**Rôle :** Gérer la réponse à l'incident, coordonner les équipes techniques et fournir des mises à jour à l'Équipe Or.
- **Membres :** Manager SOC, Responsable de la Réponse aux Incidents, Directeur de l'Infrastructure IT, DPO.
- **Fréquence :** Passerelle opérationnelle continue.
- **Objectif :** Confiner le malware, restaurer les sauvegardes, enquêter sur la cause profonde et s'assurer que les rapports réglementaires (NIS2/RGPD) sont rédigés.

## 4. L'Équipe Bronze (Opérationnelle)
**Rôle :** Exécuter les tâches techniques.
- **Membres :** Analystes SOC, Administrateurs Système, Ingénieurs Réseau, Enquêteurs Forensiques.
- **Fréquence :** Équipes 24/7.
- **Objectif :** Isoler les serveurs infectés, réinitialiser les mots de passe, restaurer les données et analyser les échantillons de malwares.

## 5. Le Flux de Communication
- **Bronze** rend compte à **Argent** (ex: "L'ERP est toujours chiffré, mais nous avons sauvé la base de données RH").
- **Argent** traduit cela pour **Or** (ex: "Les opérations sont à l'arrêt, mais nous avons les données pour reconstruire. Nous avons besoin de 12 heures pour restaurer").
- **Or** communique avec le **Conseil** et la **Presse**.
