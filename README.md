# TP API REST – FastAPI, Django ORM et pandas

Projet réalisé à partir du sujet de TP fourni (année universitaire 2025-2026).

## Contenu

Le projet expose une API REST de gestion des étudiants avec FastAPI. Django ORM assure la persistance dans SQLite. Swagger UI permet de tester les routes. Une collection Postman et un notebook Python permettent ensuite de consommer l'API et d'analyser les données avec pandas.

## Arborescence

```
.
├── backend/
│   ├── __init__.py
│   └── main.py
├── students/
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   └── tests.py
├── university/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── notebooks/
│   └── analyse_etudiants.ipynb
├── postman/
│   └── universityapi.postman_collection.json
├── manage.py
├── requirements.txt
└── .gitignore
```

## Installation sous Windows PowerShell

Depuis le dossier du dépôt :

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py makemigrations students
python manage.py migrate
python manage.py check
```

Si PowerShell bloque l'activation, utilisez directement `.venv\Scripts\python.exe` à la place de `python`.

## Démarrer l'API

À la racine du projet, dans un premier terminal :

```powershell
python -m uvicorn backend.main:app --reload
```

Ouvrir ensuite :

- API : http://127.0.0.1:8000/
- Documentation Swagger : http://127.0.0.1:8000/docs
- Schéma OpenAPI : http://127.0.0.1:8000/openapi.json

## Routes disponibles

| Méthode | URL | Rôle | Statut attendu |
|---|---|---|---|
| GET | / | Vérifier l'API | 200 |
| GET | /students | Lister les étudiants | 200 |
| GET | /students/{student_id} | Lire un étudiant | 200 ou 404 |
| POST | /students | Créer un étudiant | 201 ou 422 |
| PUT | /students/{student_id} | Remplacer les champs | 200 ou 404 |
| PATCH | /students/{student_id} | Modifier certains champs | 200, 404 ou 422 |
| DELETE | /students/{student_id} | Supprimer un étudiant | 204 ou 404 |

Exemple de corps JSON pour POST et PUT :

```json
{
  "name": "Jean Martin",
  "date_of_birth": "2003-05-15",
  "sexe": "M"
}
```

Pour PATCH, seuls les champs à modifier sont envoyés :

```json
{
  "name": "Jean Pierre Martin"
}
```

Les valeurs autorisées pour `sexe` sont `F` et `M`. La date de naissance peut être absente ou `null`.

## Consommer l'API avec Python

Dans un second terminal, avec le même environnement :

```powershell
python -m pip install requests pandas jupyterlab openpyxl
python -m jupyterlab
```

Ouvrir `notebooks/analyse_etudiants.ipynb` et exécuter les cellules dans l'ordre. Le notebook lit l'API, teste les opérations HTTP, prépare les données avec pandas et exporte `etudiants.csv` et `etudiants.xlsx`.

## Postman

Importer `postman/universityapi.postman_collection.json` dans Postman. Le serveur Uvicorn doit rester démarré.

## Important

Le dossier `.venv`, la base SQLite locale et les fichiers temporaires ne sont pas versionnés. Les données utilisées dans ce TP doivent rester fictives. Ce serveur de développement n'est pas sécurisé pour une exposition sur Internet.
