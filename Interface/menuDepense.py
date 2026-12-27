from datetime import datetime
from Depenses.gestiondepense import *

def saisie_depense():
    montant: int = int(input("Veuillez saisir le montant: "))
    jj,mm,an = saisie_date()
    date: str = datetime(an,mm,jj)
    motif: str = str(input("Veuillez saisir le motif: "))
    moyen_paiement = saise_moyen_paiement()
    categorie = saise_categorie()
    return montant,date,motif,moyen_paiement,categorie

def saisie_date():
    while True:
        try:
            an = int(input("Veuillez saisir l'année : "))
            mm = int(input("Veuillez saisir le mois : "))
            jj = int(input("Veuillez saisir le jour : "))
            date = datetime(an, mm, jj)
            if date.date() > datetime.now().date():
                print("La date ne doit pas être dans le futur.")
                continue
            return jj, mm, an
        except ValueError:
            print("Date invalide ! Veuillez recommencer.")

def saise_moyen_paiement():
    print("1-Liquide")
    print("2-Wave")
    print("3-Orange Money")
    print("4-Mixx by yas")
    print("5-Bancaire")
    moyen_paiement_choix: int = int(input("Veuillez choisir le moyen de paiement: "))
    while moyen_paiement_choix <= 0 or moyen_paiement_choix > 5:
        print("La valeur sasie n'est pas bon")
        moyen_paiement_choix = int(input("Veuillez refaire votre choix: "))
    match moyen_paiement_choix:
        case 1 : return "Liquide"
        case 2 : return "Wave"
        case 3 : return "Orange Money"
        case 4 : return "Mixx by yas"
        case 5: return "Bancaire"

def saise_categorie():
    print("1-Alimentation")
    print("2-Santé")
    print("3-Éducation")
    print("4-Epargne")
    print("5-Autre")
    categorie_choix: int = int(input("Veuillez  choisir une categorie: "))
    while categorie_choix <= 0 or categorie_choix > 5:
        print("La valeur sasie n'est pas bon")
        categorie_choix = int(input("Veuillez refaire votre choix: "))
    match categorie_choix:
        case 1 : return "Alimentation"
        case 2 : return "Santé"
        case 3 : return "Éducation"
        case 4 : return "Epargne"
        case 5: return "Autre"

def gestion_depense():
    print("1-Ajouter depense")
    print("2-Modifier un depense")
    print("3-Rechercher une depense")
    print("4-Supprimer une depense")
    print("5-Afficher les depense")
    print("6-generer un rapport ")
    print("7-generer un rapport mensuelle")
    print("8-Courbe d'évolution des depenses en fonction du mois")
    print("9-Retour")
    a:int = int(input("Veuillez faire un choix: "))
    while a<=0 or a>9:
        print("La valeur sasie n'est pas bon")
        a = int(input("Veuillez refaire votre choix: "))
    match a:
        case 1: menuAjouterDepense()
        case 2: pass
        case 3:menuRechercherDepense()
        case 4:supprime_dep()
        case 5:liste_des_depenses()
        case 6: generation_rapport()
        case 7:generation_rapport_mensuel()
        case 8:generation_du_graphe()
        case 9:
            from .menu import menu
            menu()

def liste_des_depenses():
    liste = get_all_Depenses()
    print("========Liste des depenses depense===========")
    print("Numéro\t\tMontant\t\tDate\t\tMotif\t\tMoyen de paiement\t\tCatégorie")
    for id,montant,date,motif,moyen_paiement,categorie in liste:
        print(f"{id}\t\t{montant}\t\t{date}\t\t{motif}\t\t{moyen_paiement}\t\t{categorie}")
    gestion_depense()
def generation_rapport():
    genere_un_rapport_excel(get_all_Depenses())
    print("Rapport generer avec succes")
    gestion_depense()
def generation_rapport_mensuel():
    generer_rapport_excel_mensuel()
    print("Rapport mensuel generer avec succes")
    gestion_depense()
def menuAjouterDepense():
    print("========Ajouter depense===========")
    montant,date,motif,moyen_paiement,categorie = saisie_depense()
    ajouter_depense(montant,date,motif,moyen_paiement,categorie)
    gestion_depense()
def generation_du_graphe():
    evolution_depense_par_rapport_date(get_all_Depenses())
    print("courbe generer avec succes")
    gestion_depense()
def menuRechercherDepense():
    print("========Rechercher un depense===========")
    print("1-Ajouter depense")
    print("2-Modifier un depense")
    print("3-Rechercher une depense")
    print("4-Supprimer une depense")
    print("5-Afficher les depense")
    a: int = int(input("Veuillez faire un choix: "))
    while a <= 0 or a > 5:
        print("La valeur sasie n'est pas bon")
    gestion_depense()
def supprime_dep():
    num = int(input("Veuillez saisir le numéro du depense a supprimer"))
    if(supprimer_Depense(num)):
        print("Depense supprimer avec succes")
    else:
        print("Ce depense n'exist pas")
    gestion_depense()





