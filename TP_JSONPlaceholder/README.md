# TP — Scripter avec une API REST (JSONPlaceholder)

Projet Python couvrant les exercices 1 à 6 du TP.

## Installation
```powershell
python -m pip install -r TP_JSONPlaceholder/requirements.txt
```

## Exercices 1 à 3 et 5
```powershell
python TP_JSONPlaceholder/exercices_1_a_5.py
```
Le script contient des fonctions réutilisables et un menu de démonstration. Il utilise JSONPlaceholder (données fictives).

## Exercice 4 — mini-client CRUD
```powershell
python TP_JSONPlaceholder/blog.py
```
Exemples :
```powershell
python TP_JSONPlaceholder/blog.py list
python TP_JSONPlaceholder/blog.py get 1
python TP_JSONPlaceholder/blog.py create "Mon article" "Contenu de test"
python TP_JSONPlaceholder/blog.py update 1 "Titre remplacé" "Contenu remplacé"
python TP_JSONPlaceholder/blog.py patch 1 "Titre partiel"
python TP_JSONPlaceholder/blog.py delete 1
```
JSONPlaceholder simule les écritures : les POST/PUT/PATCH/DELETE ne modifient pas durablement sa base distante.

## Exercice 6 — mini-projet
```powershell
python TP_JSONPlaceholder/rapport.py
```
Le rapport récupère users, posts, comments, todos et albums avec **5 appels HTTP au total** (un par ressource), puis produit `rapport_utilisateurs.csv` et `rapport_utilisateurs.json`.

## Limite à connaître
JSONPlaceholder est une API de démonstration. Les écritures sont simulées et les identifiants retournés ne représentent pas une persistance réelle.
