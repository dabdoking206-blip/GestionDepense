from Interface.menu import menu

def main():
    print("========== GESTION DES DEPENSES ==========")
    print("1 - Gestion des dépenses")
    print("2 - Gestion des revenus")
    print("3 - Quitter")

    choix = int(input("Veuillez faire un choix : "))
    menu(choix)


if __name__ == "__main__":
    main()