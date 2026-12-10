# Compte rendu — TP Scripter avec une API REST (JSONPlaceholder)

## Exercice 1 — Lire une ressource
Une requête GET sur `/users/1` renvoie un objet JSON. On extrait les champs `name`, `email` et `address.city`. La fonction `get_user(id)` rend cette opération réutilisable. La liste des utilisateurs avec leur entreprise est obtenue en parcourant `/users` et en lisant `company.name`.

## Exercice 2 — Paramètres et pagination
Les paramètres de requête sont transmis avec le paramètre `params` de requests. Exemple : `/todos?userId=5`. Pour les pourcentages, la version naïve réalise dix appels, un par utilisateur. La version optimisée récupère tous les todos en un appel puis regroupe les lignes en mémoire par `userId`. La seconde réduit le nombre d'allers-retours réseau. La pagination des articles utilise `_page` et `_limit`.

## Exercice 3 — Relier les ressources
On récupère une fois les utilisateurs, les articles et les commentaires. Des dictionnaires permettent ensuite de retrouver l'auteur d'un article et de compter les commentaires sans refaire de requête HTTP à chaque article. Le domaine d'un commentateur est la partie située après le caractère `@` de son adresse email.

## Exercice 4 — CRUD
Le client `blog.py` propose GET (liste et détail), POST (création), PUT (remplacement), PATCH (modification partielle) et DELETE (suppression). L'en-tête `Content-Type: application/json; charset=UTF-8` est envoyé à chaque requête. JSONPlaceholder simule les écritures : elles ne sont pas persistées durablement sur le serveur.

## Exercice 5 — Gestion des erreurs
| Situation | Comportement attendu | Traitement |
|---|---|---|
| Utilisateur inexistant | HTTP 404 | `raise_for_status()` déclenche HTTPError |
| Hôte invalide | Erreur de connexion | intercepter ConnectionError |
| Réponse trop lente | Timeout | définir `timeout=2` et intercepter Timeout |
| Erreur serveur 5xx | Réponse temporairement indisponible | nouvelle tentative avec attente exponentielle |
| Ressource 404 | Erreur définitive | ne pas réessayer |

Le délai exponentiel utilisé est de 1, 2 puis 4 secondes. Les erreurs 4xx ne sont pas réessayées.

## Exercice 6 — Mini-projet
Le script `api.py` charge les cinq ressources (users, posts, comments, todos, albums), avec un appel HTTP par ressource : cinq appels au total, donc moins que la limite de six. `rapport.py` calcule pour les dix utilisateurs le nombre d'articles, de commentaires associés à leurs articles, le nombre de tâches terminées, le nombre total de tâches, le pourcentage de tâches terminées et le nombre d'albums. Il exporte les résultats en CSV et JSON.

## Conclusion
L'API REST expose des ressources JSON accessibles par HTTP. requests permet d'envoyer les méthodes HTTP et de traiter les réponses. Les paramètres de requête filtrent les données, la pagination limite les résultats et le regroupement en mémoire évite les appels répétitifs. La gestion des erreurs rend le client plus robuste.
