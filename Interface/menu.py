from .menuDepense import gestion_depense

def quitter():
    return

def menu():
    print("1-Gestion des depenses")
    print("2-Gestion des revenus")
    print("3-quitter")
    choix: int = int(input("Veuillez faire un choix: "))
    while choix <= 0 or choix > 3:
        print("La valeur sasie n'est pas bon")
    match choix:
        case 1 : gestion_depense()
        #case 2: gestion_revenus()
        case 3: quitter()

