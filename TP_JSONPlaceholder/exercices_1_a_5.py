"""Exercices 1, 2, 3 et 5 — API REST JSONPlaceholder."""
from __future__ import annotations
import time
from typing import Any
import requests

BASE = "https://jsonplaceholder.typicode.com"
TIMEOUT = 5


def get_json(path: str, params: dict | None = None) -> Any:
    response = requests.get(f"{BASE}{path}", params=params, timeout=TIMEOUT)
    response.raise_for_status()
    return response.json()


# EXERCICE 1 — GET, paramètres d'un utilisateur et fonctions
def get_user(user_id: int) -> dict:
    return get_json(f"/users/{user_id}")


def afficher_utilisateur(user_id: int = 1) -> None:
    user = get_user(user_id)
    print("Nom :", user["name"])
    print("Email :", user["email"])
    print("Ville :", user["address"]["city"])


def lister_utilisateurs_avec_entreprise() -> list[dict]:
    users = get_json("/users")
    return [
        {"nom": u["name"], "entreprise": u["company"]["name"]}
        for u in users
    ]


# EXERCICE 2 — query params, regroupement et pagination
def todos_utilisateur(user_id: int = 5) -> list[dict]:
    return get_json("/todos", params={"userId": user_id})


def pourcentage_todos_10_appels() -> list[dict]:
    """Version demandée avec 10 appels HTTP (un appel par utilisateur)."""
    resultats = []
    for user_id in range(1, 11):
        todos = todos_utilisateur(user_id)
        total = len(todos)
        termines = sum(todo["completed"] for todo in todos)
        resultats.append({
            "userId": user_id,
            "termines": termines,
            "total": total,
            "pourcentage": round(100 * termines / total, 2) if total else 0.0,
        })
    return resultats


def pourcentage_todos_un_appel() -> list[dict]:
    """Version optimisée : un seul appel pour récupérer tous les todos."""
    todos = get_json("/todos")
    resultats = []
    for user_id in range(1, 11):
        groupe = [t for t in todos if t["userId"] == user_id]
        total = len(groupe)
        termines = sum(t["completed"] for t in groupe)
        resultats.append({
            "userId": user_id,
            "termines": termines,
            "total": total,
            "pourcentage": round(100 * termines / total, 2) if total else 0.0,
        })
    return resultats


def comparer_temps() -> None:
    debut = time.perf_counter()
    pourcentage_todos_10_appels()
    temps_10 = time.perf_counter() - debut
    debut = time.perf_counter()
    pourcentage_todos_un_appel()
    temps_1 = time.perf_counter() - debut
    print(f"10 appels : {temps_10:.3f} s")
    print(f"1 appel   : {temps_1:.3f} s")


def pagination_posts(page: int = 1, limite: int = 10) -> list[dict]:
    return get_json("/posts", params={"_page": page, "_limit": limite})


# EXERCICE 3 — relier users, posts et comments sans requêtes répétées
def charger_articles() -> tuple[list[dict], list[dict], list[dict]]:
    users = get_json("/users")
    posts = get_json("/posts")
    comments = get_json("/comments")
    return users, posts, comments


def afficher_article(post_id: int, users: list[dict], posts: list[dict],
                     comments: list[dict]) -> None:
    post = next((p for p in posts if p["id"] == post_id), None)
    if post is None:
        print("Article introuvable")
        return
    auteur = next((u for u in users if u["id"] == post["userId"]), None)
    commentaires = [c for c in comments if c["postId"] == post_id]
    print("Titre :", post["title"])
    print("Auteur :", auteur["name"] if auteur else "Inconnu")
    print("Nombre de commentaires :", len(commentaires))


def auteur_avec_plus_de_commentaires(users: list[dict], posts: list[dict],
                                     comments: list[dict]) -> str:
    compte = {u["id"]: 0 for u in users}
    post_auteur = {p["id"]: p["userId"] for p in posts}
    for comment in comments:
        user_id = post_auteur.get(comment["postId"])
        if user_id in compte:
            compte[user_id] += 1
    meilleur_id = max(compte, key=compte.get)
    return next(u["name"] for u in users if u["id"] == meilleur_id)


def domaines_commentateurs_user1(comments: list[dict]) -> list[str]:
    domaines = {
        c["email"].rsplit("@", 1)[-1].lower()
        for c in comments if c["postId"] in range(1, 11) and "@" in c["email"]
    }
    return sorted(domaines)


# EXERCICE 5 — erreurs HTTP et réseau
def tester_404() -> None:
    response = requests.get(f"{BASE}/users/999", timeout=TIMEOUT)
    try:
        response.raise_for_status()
    except requests.HTTPError as exc:
        print("404 correctement détecté :", exc)


def tester_connection_error() -> None:
    try:
        requests.get("https://hote-inexistant-xyz.invalid", timeout=2)
    except requests.ConnectionError as exc:
        print("Erreur de connexion correctement détectée :", type(exc).__name__)


def tester_timeout() -> None:
    try:
        requests.get(f"{BASE}/users", timeout=0.000001)
    except requests.Timeout as exc:
        print("Timeout correctement détecté :", type(exc).__name__)


def get_avec_retry(url: str, tentatives: int = 3) -> requests.Response:
    """Réessaie uniquement les erreurs réseau et les statuts 5xx, attente 1/2/4 s."""
    for essai in range(tentatives + 1):
        try:
            response = requests.get(url, timeout=TIMEOUT)
            if response.status_code < 500:
                response.raise_for_status()  # un 404 n'est pas réessayé
                return response
            if essai == tentatives:
                response.raise_for_status()
        except (requests.ConnectionError, requests.Timeout):
            if essai == tentatives:
                raise
        if essai < tentatives:
            attente = 2 ** essai
            print(f"Nouvel essai dans {attente} s...")
            time.sleep(attente)
    raise RuntimeError("Échec après les tentatives")


if __name__ == "__main__":
    print("\n=== EXERCICE 1 ===")
    afficher_utilisateur(1)
    print(lister_utilisateurs_avec_entreprise())
    print("\n=== EXERCICE 2 ===")
    print("Todos utilisateur 5 :", len(todos_utilisateur(5)))
    print("Pourcentages (version 1 appel) :", pourcentage_todos_un_appel())
    print("\n=== EXERCICE 3 ===")
    users_, posts_, comments_ = charger_articles()
    afficher_article(1, users_, posts_, comments_)
    print("Auteur avec le plus de commentaires :", auteur_avec_plus_de_commentaires(users_, posts_, comments_))
    print("Domaines des commentateurs des posts de user 1 :", domaines_commentateurs_user1(comments_))
    print("\n=== EXERCICE 5 ===")
    tester_404()
    tester_connection_error()
    tester_timeout()
