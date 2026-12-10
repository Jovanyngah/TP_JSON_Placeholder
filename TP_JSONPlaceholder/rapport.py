"""Exercice 6 — rapport synthétique en cinq appels HTTP au total."""
from __future__ import annotations
import csv
import json
import requests
from pathlib import Path
from api import charger_ressources


def construire_rapport(data: dict) -> list[dict]:
    users = data["users"]
    posts = data["posts"]
    comments = data["comments"]
    todos = data["todos"]
    albums = data["albums"]

    rapport = []
    for user in users[:10]:
        uid = user["id"]
        nb_posts = sum(p["userId"] == uid for p in posts)
        nb_comments = sum(
            c["postId"] in {p["id"] for p in posts if p["userId"] == uid}
            for c in comments
        )
        user_todos = [t for t in todos if t["userId"] == uid]
        nb_todos = len(user_todos)
        nb_termines = sum(t["completed"] for t in user_todos)
        nb_albums = sum(a["userId"] == uid for a in albums)
        rapport.append({
            "user_id": uid,
            "nom": user["name"],
            "email": user["email"],
            "nombre_posts": nb_posts,
            "nombre_commentaires": nb_comments,
            "todos_termines": nb_termines,
            "todos_total": nb_todos,
            "pourcentage_todos_termines": round(100 * nb_termines / nb_todos, 2) if nb_todos else 0.0,
            "nombre_albums": nb_albums,
        })
    return rapport


def exporter(rapport: list[dict]) -> None:
    dossier = Path(__file__).resolve().parent
    csv_path = dossier / "rapport_utilisateurs.csv"
    json_path = dossier / "rapport_utilisateurs.json"
    with csv_path.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=list(rapport[0].keys()), delimiter=";")
        writer.writeheader()
        writer.writerows(rapport)
    json_path.write_text(json.dumps(rapport, ensure_ascii=False, indent=2), encoding="utf-8")
    print("Fichiers créés :", csv_path.name, "et", json_path.name)


if __name__ == "__main__":
    try:
        donnees = charger_ressources()
        resultat = construire_rapport(donnees)
        exporter(resultat)
        print(f"Rapport généré pour {len(resultat)} utilisateurs.")
    except requests.RequestException as exc:
        print("API JSONPlaceholder indisponible. Relancez le script lorsque la connexion sera rétablie.")
        print("Détail technique :", exc)
