# Guide de réalisation du TP

Ce document reprend les étapes pratiques du sujet fourni.

## 1. Architecture

FastAPI reçoit les requêtes HTTP et valide les données avec Pydantic. Django ORM interroge SQLite. Uvicorn exécute l'application ASGI. Swagger UI et Postman sont deux clients HTTP indépendants.

## 2. Initialiser la base

Depuis la racine du dépôt, après installation des dépendances :

```powershell
python manage.py makemigrations students
python manage.py migrate
python manage.py check
```

La migration initiale crée la table `students_student`. Pour vérifier l'enregistrement d'un étudiant dans le shell Django :

```powershell
python manage.py shell
```

```python
from students.models import Student
s = Student.objects.create(name="Alice Martin", sexe="F")
print(s.id)
print(list(Student.objects.values()))
exit()
```

## 3. Lancer et tester FastAPI

```powershell
python -m uvicorn backend.main:app --reload
```

Ouvrir `http://127.0.0.1:8000/docs`. Les sept routes doivent apparaître : GET /, GET /students, GET /students/{student_id}, POST /students, PUT /students/{student_id}, PATCH /students/{student_id} et DELETE /students/{student_id}.

Corps d'inscription :

```json
{
  "name": "Jean Martin",
  "date_of_birth": "2003-05-15",
  "sexe": "M"
}
```

Pour PATCH, envoyer uniquement les champs à changer. Par exemple : `{"name":"Jean Pierre Martin"}`. Les champs non transmis restent inchangés. Le statut de suppression est 204 et la réponse n'a pas de corps.

## 4. Statuts à reconnaître

| Statut | Signification | Cas du TP |
|---|---|---|
| 200 | OK | Lecture ou modification réussie |
| 201 | Created | Étudiant créé |
| 204 | No Content | Étudiant supprimé |
| 404 | Not Found | Identifiant inexistant |
| 422 | Validation Error | Identifiant ou données invalides |

## 5. Postman

Importer `postman/universityapi.postman_collection.json`. Garder Uvicorn actif. La collection contient les requêtes GET, POST, PUT, PATCH et DELETE. Après un POST, recopier l'identifiant reçu dans la variable de collection `student_id` avant d'utiliser les requêtes individuelles.

Pour contrôler automatiquement la liste des étudiants dans l'onglet Post-response / Tests d'une requête GET /students, utiliser :

```javascript
pm.test("Statut HTTP 200", function () {
    pm.response.to.have.status(200);
});
pm.test("La réponse est une liste", function () {
    pm.expect(pm.response.json()).to.be.an("array");
});
```

## 6. Notebook et pandas

Ouvrir `notebooks/analyse_etudiants.ipynb` avec JupyterLab. Le notebook récupère les données par HTTP ; il n'importe ni Django ni le modèle Student et n'accède pas directement à SQLite.

Il teste les opérations HTTP sur une fiche temporaire, recharge ensuite la collection, crée un DataFrame, contrôle les valeurs manquantes, uniformise les champs, calcule les effectifs par sexe et par année de naissance, puis exporte un CSV et un classeur Excel.

Les fichiers `etudiants.csv` et `etudiants.xlsx` sont créés dans le répertoire courant de Jupyter.

## 7. Travail autonome à rendre

Créer deux étudiants fictifs depuis Postman et les retrouver dans Swagger. Modifier seulement la date de naissance de l'un avec PATCH. Supprimer l'autre et vérifier le 404. Expliquer la différence entre Pydantic et Django ORM, PUT et PATCH, Swagger UI et Postman.

Dans le notebook, créer une fiche depuis un DataFrame, effectuer PUT puis PATCH, vérifier avec GET, supprimer avec DELETE, calculer le nombre et le pourcentage de dates manquantes et exporter un CSV des étudiants de code M.

Les captures attendues sont celles de Swagger avec les sept routes, d'une réponse Postman 201, d'une réponse 422 et des tests automatisés réussis. Les données doivent rester fictives.

## 8. Dépannage

- `ModuleNotFoundError` : vérifier l'interpréteur Python et l'environnement `.venv`.
- `Could not import module` : lancer Uvicorn depuis la racine du dépôt avec `backend.main:app`.
- `no such table` : exécuter `makemigrations` puis `migrate`.
- `Connection refused` : vérifier que Uvicorn est démarré sur le port 8000.
- `Address already in use` : arrêter l'ancien serveur ou utiliser un autre port.

Le serveur est un serveur de développement non sécurisé. Ne pas l'exposer sur Internet.
