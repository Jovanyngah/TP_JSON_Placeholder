"""Exercice 4 — client en ligne de commande pour les opérations CRUD."""
import argparse
import json
import requests

BASE = "https://jsonplaceholder.typicode.com/posts"
HEADERS = {"Content-Type": "application/json; charset=UTF-8"}
TIMEOUT = 5


def request(method: str, url: str, payload: dict | None = None):
    response = requests.request(
        method, url, json=payload, headers=HEADERS, timeout=TIMEOUT
    )
    response.raise_for_status()
    if response.content:
        print(json.dumps(response.json(), ensure_ascii=False, indent=2))
    else:
        print("Suppression simulée — statut :", response.status_code)


def main():
    parser = argparse.ArgumentParser(description="Client CRUD JSONPlaceholder")
    sub = parser.add_subparsers(dest="action", required=True)

    sub.add_parser("list", help="Lister les articles")

    get_p = sub.add_parser("get")
    get_p.add_argument("id", type=int)

    create_p = sub.add_parser("create")
    create_p.add_argument("title")
    create_p.add_argument("body")

    update_p = sub.add_parser("update")
    update_p.add_argument("id", type=int)
    update_p.add_argument("title")
    update_p.add_argument("body")

    patch_p = sub.add_parser("patch")
    patch_p.add_argument("id", type=int)
    patch_p.add_argument("title")

    delete_p = sub.add_parser("delete")
    delete_p.add_argument("id", type=int)

    args = parser.parse_args()
    if args.action == "list":
        request("GET", BASE)
    elif args.action == "get":
        request("GET", f"{BASE}/{args.id}")
    elif args.action == "create":
        request("POST", BASE, {"title": args.title, "body": args.body, "userId": 1})
    elif args.action == "update":
        request("PUT", f"{BASE}/{args.id}", {
            "id": args.id, "title": args.title, "body": args.body, "userId": 1
        })
    elif args.action == "patch":
        request("PATCH", f"{BASE}/{args.id}", {"title": args.title})
    elif args.action == "delete":
        request("DELETE", f"{BASE}/{args.id}")


if __name__ == "__main__":
    main()
