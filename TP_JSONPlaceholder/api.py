"""Couche d'accès aux ressources JSONPlaceholder pour le mini-projet."""
from __future__ import annotations
import requests

BASE = "https://jsonplaceholder.typicode.com"
TIMEOUT = 10


def charger_ressources() -> dict:
    """5 appels HTTP exactement : un pour chaque ressource demandée."""
    session = requests.Session()
    ressources = {}
    for nom in ("users", "posts", "comments", "todos", "albums"):
        response = session.get(f"{BASE}/{nom}", timeout=TIMEOUT)
        response.raise_for_status()
        ressources[nom] = response.json()
    return ressources
