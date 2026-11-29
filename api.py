
import requests

URL = "https://openlibrary.org/search.json"


def _chercher(parametre, valeur):
    params = {
        parametre: valeur,
        "limit": 10,
        "fields": "title,author_name,first_publish_year"
    }
    try:
        reponse = requests.get(URL, params=params, timeout=10)
    except requests.exceptions.RequestException:
        print("Erreur réseau : vérifiez votre connexion Internet.")
        return []

    if reponse.status_code != 200:
        print("Erreur API. Code :", reponse.status_code)
        return []

    try:
        donnees = reponse.json()
    except ValueError:
        print("Erreur : la réponse de l'API n'est pas un JSON valide.")
        return []

    livres = []
    for element in donnees.get("docs", []):
        auteurs = element.get("author_name", [])
        livres.append({
            "titre": element.get("title", "Titre inconnu"),
            "auteur": auteurs[0] if auteurs else "Auteur inconnu",
            "annee": element.get("first_publish_year", "Année inconnue")
        })

    if not livres:
        print("Aucun livre trouvé.")
    return livres


def chercher_livre(titre):
    return _chercher("title", titre)


def chercher_par_auteur(auteur):
    return _chercher("author", auteur)
