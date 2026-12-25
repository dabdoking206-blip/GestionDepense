def gestion_depense(choix):
    pass

def gestion_revenus(choix):
    pass

def quitter():
    pass



def menu(choix):
    print()
    match choix:
        case 1 : gestion_depense()

        case 2: gestion_revenus()

        case 3: quitter()

