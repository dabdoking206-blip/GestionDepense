from datetime import datetime
from Revenus.gestion_revenu import (
    ajouter_revenu,
    obtenir_revenu,
    modifier_revenu,
    rechercher_revenu,
    supprimer_revenu,
    lister_revenus,
    calculer_total_revenus
)


def saisie_revenu():
    montant = int(input("Veuillez saisir le montant : "))
    date = saisie_date()
    type_revenu = input("Veuillez saisir le type de revenu : ")

    return montant, date, type_revenu


def saisie_date():
    while True:
        try:
            date = input("Veuillez saisir la date (AAAA-MM-JJ) : ")

            date_lue = datetime.strptime(date, "%Y-%m-%d")

            if date_lue.strftime("%Y-%m-%d") != date:
                print("Format de date invalide.")
                continue

            if date_lue.date() > datetime.now().date():
                print("La date ne doit pas être dans le futur.")
                continue

            return date

        except ValueError:
            print("Date invalide ! Veuillez recommencer.")


def gestion_revenu():
    print("\n========== GESTION DES REVENUS ==========")
    print("1 - Ajouter un revenu")
    print("2 - Modifier un revenu")
    print("3 - Rechercher un revenu")
    print("4 - Supprimer un revenu")
    print("5 - Afficher les revenus")
    print("6 - Afficher le total des revenus")
    print("7 - Retour")

    choix = int(input("Veuillez faire un choix : "))

    while choix <= 0 or choix > 7:
        print("Choix invalide.")
        choix = int(input("Veuillez refaire votre choix : "))

    match choix:
        case 1:
            menuAjouterRevenu()

        case 2:
            menuModifierRevenu()

        case 3:
            menuRechercherRevenu()

        case 4:
            supprimer_un_revenu()

        case 5:
            liste_des_revenus()

        case 6:
            afficher_total_revenus()

        case 7:
            retour_menu()


def menuAjouterRevenu():
    print("\n========== AJOUTER UN REVENU ==========")

    montant, date, type_revenu = saisie_revenu()

    if ajouter_revenu(montant, date, type_revenu):
        print("Revenu ajouté avec succès.")

    gestion_revenu()


def menuModifierRevenu():
    print("\n========== MODIFIER UN REVENU ==========")

    id_revenu = int(input("Veuillez saisir l'identifiant du revenu : "))

    revenu = obtenir_revenu(id_revenu)

    if revenu is None:
        print("Aucun revenu trouvé avec cet identifiant.")
        gestion_revenu()
        return

    montant, date, type_revenu = saisie_revenu()

    if modifier_revenu(id_revenu, montant, date, type_revenu):
        print("Revenu modifié avec succès.")

    gestion_revenu()


def menuRechercherRevenu():
    print("\n========== RECHERCHER UN REVENU ==========")

    type_revenu = input("Type de revenu (laisser vide si aucun) : ")
    date_debut = input("Date de début (AAAA-MM-JJ) : ")
    date_fin = input("Date de fin (AAAA-MM-JJ) : ")
    montant_min = input("Montant minimum : ")
    montant_max = input("Montant maximum : ")

    if type_revenu == "":
        type_revenu = None

    if date_debut == "":
        date_debut = None

    if date_fin == "":
        date_fin = None

    if montant_min == "":
        montant_min = None
    else:
        montant_min = int(montant_min)

    if montant_max == "":
        montant_max = None
    else:
        montant_max = int(montant_max)

    resultats = rechercher_revenu(
        type_revenu,
        date_debut,
        date_fin,
        montant_min,
        montant_max
    )

    if resultats:
        print("\n========== RESULTATS DE LA RECHERCHE ==========")

        for id, montant, date, type_revenu in resultats:
            print(f"ID : {id} | Montant : {montant} FCFA | Date : {date} | Type : {type_revenu}")

    else:
        print("Aucun revenu trouvé.")

    gestion_revenu()


def supprimer_un_revenu():
    print("\n========== SUPPRIMER UN REVENU ==========")

    id_revenu = int(input("Veuillez saisir l'identifiant du revenu à supprimer : "))

    if supprimer_revenu(id_revenu):
        print("Revenu supprimé avec succès.")
    else:
        print("Ce revenu n'existe pas.")

    gestion_revenu()


def liste_des_revenus():
    revenus = lister_revenus()

    print("\n========== LISTE DES REVENUS ==========")

    if revenus:
        print("ID\tMontant\t\tDate\t\tType")

        for id, montant, date, type_revenu in revenus:
            print(f"{id}\t{montant} FCFA\t{date}\t{type_revenu}")

    else:
        print("Aucun revenu enregistré.")

    gestion_revenu()


def afficher_total_revenus():
    total = calculer_total_revenus()

    print("\n========== TOTAL DES REVENUS ==========")
    print(f"Total des revenus : {total} FCFA")

    gestion_revenu()


def retour_menu():
    from .menu import menu
    menu()