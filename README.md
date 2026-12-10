# TP API REST — FastAPI, Django ORM et pandas

Projet réalisé à partir du sujet fourni (année universitaire 2025-2026).

Le TP comporte trois parties : développement de l'API et tests Swagger UI, consommation et tests Postman, puis consommation Python avec requests et analyse pandas.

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
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── notebooks/
│   └── analyse_etudiants.ipynb
├── postman/
│   └── universityapi.postman_collection.json
├── docs/
│   └── TP_API_REST.md
├── manage.py
└── requirements.txt
```

## Installation sous Windows PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py makemigrations students
python manage.py migrate
python manage.py check
```

Si PowerShell bloque l'activation, utilisez `.venv\Scripts\python.exe` à la place de `python`.

## Démarrer l'API

```powershell
python -m uvicorn backend.main:app --reload
```

- API : http://127.0.0.1:8000/
- Swagger UI : http://127.0.0.1:8000/docs
- OpenAPI : http://127.0.0.1:8000/openapi.json

Les sept routes sont GET /, GET /students, GET /students/{student_id}, POST /students, PUT /students/{student_id}, PATCH /students/{student_id} et DELETE /students/{student_id}.

## Postman

Importer `postman/universityapi.postman_collection.json`. Envoyer les requêtes dans l'ordre. Après POST, l'identifiant est enregistré automatiquement dans la variable de collection `student_id`.

## Python et pandas

Avec Uvicorn toujours actif, installer au besoin `requests pandas jupyterlab openpyxl`, puis lancer `python -m jupyterlab`. Ouvrir `notebooks/analyse_etudiants.ipynb` et exécuter les cellules numérotées dans l'ordre. Le notebook teste les opérations HTTP, crée un DataFrame, nettoie les données et exporte `etudiants.csv` et `etudiants.xlsx`.

## Documentation complète

Consulter [docs/TP_API_REST.md](docs/TP_API_REST.md) pour les étapes du sujet, les vérifications, les travaux autonomes et le dépannage.

Important : le dossier `.venv`, la base SQLite locale et les fichiers temporaires ne sont pas versionnés. Utiliser uniquement des données fictives. Le serveur de développement n'est pas sécurisé pour une exposition sur Internet.
