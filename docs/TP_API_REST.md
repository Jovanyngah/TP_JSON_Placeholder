# Guide de réalisation — TP API REST avec FastAPI, Django ORM et pandas

Ce guide suit les trois parties du sujet fourni. Le projet utilise FastAPI pour exposer les routes, Pydantic pour valider les entrées, Django ORM pour la persistance SQLite et Uvicorn pour exécuter l'application.

## Partie 1 — Développement de l'API et Swagger UI

### 1. Architecture
Le client (Swagger UI ou Postman) envoie des requêtes HTTP à FastAPI. Pydantic valide les données entrantes. Django ORM communique avec SQLite.

### 2. Créer l'environnement (Windows PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python --version
python -m pip install -r requirements.txt
python -m pip show django fastapi uvicorn pydantic
```

Si PowerShell bloque l'activation, utilisez directement `.venv\Scripts\python.exe` à la place de `python`.

### 3. Initialiser Django et la base

Le projet contient déjà `manage.py`, `university/` et `students/`. Vérifiez que `students` figure dans `INSTALLED_APPS`, puis exécutez :

```powershell
python manage.py makemigrations students
python manage.py migrate
python manage.py check
```

La migration crée notamment la table `students_student`. Pour vérifier la persistance, le sujet propose :

```powershell
python manage.py shell
```

Puis dans le shell Python :

```python
from students.models import Student
s = Student.objects.create(name="Alice Martin", sexe="F")
print(s.id)
print(list(Student.objects.values()))
exit()
```

### 4. Démarrer FastAPI

Depuis la racine du dépôt :

```powershell
python -m uvicorn backend.main:app --reload
```

Ouvrir `http://127.0.0.1:8000/`, puis `http://127.0.0.1:8000/docs` et `http://127.0.0.1:8000/openapi.json`.

### 5. Endpoints à vérifier dans Swagger

| Méthode | URL | Résultat attendu |
|---|---|---|
| GET | / | 200 — message Hello World |
| GET | /students | 200 — liste JSON |
| GET | /students/{student_id} | 200 ou 404 ; abc donne 422 |
| POST | /students | 201 ; données invalides 422 |
| PUT | /students/{student_id} | 200 — remplacement complet |
| PATCH | /students/{student_id} | 200 — modification partielle ; null interdit pour name et sexe |
| DELETE | /students/{student_id} | 204 — corps vide |

Exemple de création :

```json
{"name":"Jean Martin","date_of_birth":"2003-05-15","sexe":"M"}
```

Pour PATCH, envoyer uniquement le champ à modifier, par exemple `{"name":"Jean Pierre Martin"}`. Les champs non transmis restent inchangés. Pour tester DELETE, utiliser un étudiant fictif.

## Partie 2 — Consommation et tests avec Postman

1. Garder Uvicorn actif.
2. Importer `postman/universityapi.postman_collection.json` dans Postman.
3. Envoyer **1 - GET - Liste des étudiants** : statut 200 et deux tests automatisés réussis.
4. Envoyer **2 - POST - Inscription** : statut 201. Le script de test enregistre automatiquement l'identifiant dans la variable de collection `student_id`.
5. Envoyer **2bis - POST - Deuxième étudiant** pour créer un second étudiant fictif, puis **2ter - GET - Vérifier les inscriptions** : les deux noms doivent apparaître. La collection enregistre séparément les deux identifiants.
6. Envoyer dans l'ordre les requêtes GET individuelle, PUT, PATCH puis DELETE. Vérifier que PATCH conserve la date et le sexe.
7. Envoyer les requêtes de test 404, 422 (identifiant invalide), 422 (champ obligatoire absent) et 422 (sexe invalide).

Le test « Connexion refusée » se réalise manuellement : arrêter Uvicorn puis envoyer GET /students. Postman doit afficher une erreur réseau, sans statut HTTP. Redémarrer ensuite Uvicorn.

### Travail à réaliser et bilan

- Créer deux étudiants fictifs depuis Postman et vérifier leur présence dans Swagger UI.
- Modifier uniquement la date de naissance de l'un avec PATCH ; vérifier que le nom et le sexe sont inchangés.
- Supprimer l'autre et démontrer que sa consultation renvoie 404.
- Expliquer la différence entre Pydantic et Django ORM, PUT et PATCH, Swagger UI et Postman.
- Capturer Swagger avec les sept endpoints, une réponse Postman 201, une réponse 422 et les tests automatisés réussis.

**Bilan :** l'API est indépendante de ses clients. Swagger UI et Postman exploitent les mêmes services et les mêmes données. Le serveur de développement n'est pas sécurisé et ne doit pas être exposé sur Internet.

## Partie 3 — Consommation des API REST avec Python et pandas

### 1. Préparer le client

Dans un second terminal, à la racine du dépôt :

```powershell
python -m pip install requests pandas jupyterlab openpyxl
python -m jupyterlab
```

Ouvrir `notebooks/analyse_etudiants.ipynb`. Si Jupyter utilise un autre environnement, installer les dépendances dans son noyau avec `%pip install requests pandas openpyxl`.

### 2. Constituer le jeu de données

Créer avec POST /students les quatre étudiants fictifs indiqués dans le notebook : Nora Petit, Lucas Roy, Emma Blanc et Hugo Moreau. Conserver les étudiants déjà présents. Ne pas répéter les POST inutilement.

### 3. Exécuter le notebook

Exécuter les cellules numérotées 1 à 20 dans l'ordre. Les cellules 4 à 10 créent, consultent, remplacent, modifient, puis suppriment uniquement une fiche de test. La cellule 11 recharge la collection. Les cellules 12 à 20 construisent le DataFrame, examinent les valeurs manquantes, nettoient les données, calculent les statistiques et exportent les rapports.

### 4. Travail autonome

- Créer une fiche fictive depuis un DataFrame, effectuer PUT puis PATCH, vérifier avec GET et supprimer avec DELETE.
- Produire un tableau des étudiants dont la date de naissance est renseignée, trié par date croissante.
- Calculer le nombre et le pourcentage de dates manquantes, y compris pour une liste vide.
- Créer un rapport CSV limité aux étudiants du code M, avec les dates formatées.
- Expliquer pourquoi une modification pandas ne modifie pas la base et quelle méthode HTTP permet de persister une modification partielle.

### Livrables

Notebook exécuté, classeur Excel, CSV et captures des tests Swagger et Postman. Les données doivent rester fictives. Aucun accès direct à SQLite n'est nécessaire dans le notebook.

## Dépannage

- `ModuleNotFoundError` : vérifier l'interpréteur Python et l'environnement `.venv`.
- `Could not import module` : lancer Uvicorn depuis la racine avec `backend.main:app`.
- `no such table` : exécuter `makemigrations` puis `migrate`.
- `Connection refused` : vérifier que Uvicorn est démarré sur le port 8000.
- `Address already in use` : arrêter l'ancien serveur ou utiliser un autre port.

Les données doivent rester fictives. Le serveur est un serveur de développement non sécurisé.
