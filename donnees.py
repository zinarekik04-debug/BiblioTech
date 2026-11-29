import json

FICHIER = "data.json"


def charger():
   
    try:
        with open(FICHIER, "r", encoding="utf-8") as fichier:
            livres = json.load(fichier)
            return livres if isinstance(livres, list) else []
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Erreur : le fichier data.json est invalide.")
        return []


def sauvegarder(livres):
    with open(FICHIER, "w", encoding="utf-8") as fichier:
        json.dump(livres, fichier, ensure_ascii=False, indent=2)


def est_deja_enregistre(nouveau_livre, livres):
 
    def normaliser(texte):
        return str(texte).strip().casefold()

    for livre in livres:
        meme_titre = normaliser(livre.get("titre", "")) == normaliser(nouveau_livre.get("titre", ""))
        meme_auteur = normaliser(livre.get("auteur", "")) == normaliser(nouveau_livre.get("auteur", ""))
        meme_annee = normaliser(livre.get("annee", "")) == normaliser(nouveau_livre.get("annee", ""))
        if meme_titre and meme_auteur and meme_annee:
            return True
    return False


def ajouter(livre, livres):
   
    if est_deja_enregistre(livre, livres):
        return False
    livres.append(livre)
    sauvegarder(livres)
    return True

