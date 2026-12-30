# Modèle de données et sécurité du tableau de bord

Le tableau de bord est une démonstration locale pour la formation, les exercices sur table et les présentations contrôlées. Il prend en charge un catalogue de scénarios, un registre d'incidents synthétiques, le suivi des actions et l'export JSON. Il ne s'agit ni d'un SIEM, ni d'une plateforme SOAR, ni d'un outil de ticketing, ni d'un coffre-fort de preuves, ni d'un service de gestion d'incident en production.

Les dossiers utilisent le stockage local du navigateur. Ce stockage n'est pas un coffre-fort, n'est pas chiffré par l'application et n'est pas partagé. Utiliser uniquement des données synthétiques. Ne jamais stocker de détails d'incident réel, données personnelles, identifiants, journaux de production ou informations confidentielles de clients. Un déploiement professionnel exige authentification, accès par rôle, autorisation serveur, chiffrement, audit infalsifiable, stockage sécurisé des preuves, sauvegarde, conservation, revue de vie privée et support opérationnel.

Les critères exigent les 20 catégories, recherche et filtres, création d'incidents synthétiques, mises à jour d'état, suivi des actions, export JSON sans transfert réseau et avertissement local explicite.
