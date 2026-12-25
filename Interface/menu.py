from .menuDepense import gestion_depense

def gestion_revenus(choix):
    pass

def quitter():
    exit()



def menu(choix):
    print()
    match choix:
        case 1 : gestion_depense()

        case 2: gestion_revenus()

        case 3: quitter()

