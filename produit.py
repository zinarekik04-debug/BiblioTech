import donnees
import api


def afficher_livres(livres):
    if not livres:
        print("\nAucun livre à afficher.")
        return

    print("\n--- Livres ---")
    for numero, livre in enumerate(livres, start=1):
        print(f"{numero}. {livre['titre']} | {livre['auteur']} | {livre['annee']}")


def enregistrer_resultats(resultats, livres):
    if not resultats:
        return

    afficher_livres(resultats)
    numero = input("Numéro du livre à enregistrer (0 pour annuler) : ").strip()
    if numero == "0":
        return
    if not numero.isdigit() or not 1 <= int(numero) <= len(resultats):
        print("Choix invalide.")
        return

    livre = resultats[int(numero) - 1]
    if donnees.ajouter(livre, livres):
        print("Livre enregistré dans data.json.")
    else:
        print("Ce livre est déjà enregistré : aucun doublon ajouté.")


def rechercher_titre(livres):
    titre = input("Titre du livre : ").strip()
    if not titre:
        print("Le titre ne doit pas être vide.")
        return
    enregistrer_resultats(api.chercher_livre(titre), livres)


def rechercher_auteur(livres):
    auteur = input("Nom de l'auteur : ").strip()
    if not auteur:
        print("Le nom de l'auteur ne doit pas être vide.")
        return
    enregistrer_resultats(api.chercher_par_auteur(auteur), livres)


def filtrer_annee(livres):
    annee = input("Année de publication à rechercher : ").strip()
    if not annee.isdigit() or len(annee) != 4:
        print("Saisissez une année valide sur 4 chiffres.")
        return

    resultats = [livre for livre in livres if str(livre.get("annee", "")) == annee]
    print(f"\n--- Livres publiés en {annee} ---")
    afficher_livres(resultats)


def menu():
    livres = donnees.charger()

    while True:
        print("\n========== BIBLIOTECH ==========")
        print("1. Rechercher un livre par titre")
        print("2. Afficher les livres enregistrés")
        print("3. Rechercher des livres par auteur")
        print("4. Filtrer les livres enregistrés par année")
        print("5. Quitter")
        choix = input("Votre choix : ").strip()

        if choix == "1":
            rechercher_titre(livres)
        elif choix == "2":
            afficher_livres(livres)
        elif choix == "3":
            rechercher_auteur(livres)
        elif choix == "4":
            filtrer_annee(livres)
        elif choix == "5":
            print("Au revoir !")
            break
        else:
            print("Choix invalide. Choisissez un numéro de 1 à 5.")


if __name__ == "__main__":
    menu()

