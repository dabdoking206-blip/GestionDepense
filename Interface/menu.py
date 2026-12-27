from .menuDepense import gestion_depense
from .menu_revenu import gestion_revenu


def quitter():
    print("Au revoir !")
    exit()


def menu(choix=None):
    if choix is None:
        print("\n========== MENU PRINCIPAL ==========")
        print("1 - Gestion des dépenses")
        print("2 - Gestion des revenus")
        print("3 - Quitter")
        choix = int(input("Veuillez faire un choix : "))

    match choix:
        case 1:
            gestion_depense()

        case 2:
            gestion_revenu()

        case 3:
            quitter()

        case _:
            print("Choix invalide.")
            menu()