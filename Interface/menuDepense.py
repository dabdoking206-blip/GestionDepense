from datetime import datetime
from Depenses.gestiondepense import *
def gestion_depense():
    print("1-Ajouter depense")
    print("2-Modifier un depense")
    print("3-Rechercher une depense")
    print("4-Supprimer une depense")
    print("5-generer un rapport ")
    print("6-generer un rapport mensuelle")
    print("7-Retour")
    a:int = int(input("Veuillez faire un choix: "))
    while a<=0 or a>7:
        print("La valeur sasie n'est pas bon")
        a = int(input("Veuillez refaire votre choix: "))
    match a:
        case 1: menuAjouterDepense()
        case 2: pass

def menuAjouterDepense():
    print("========Ajouter depense===========")
    montant,date,motif,moyen_paiement,categorie = saisie_depense()
    ajouter_depense()

def menuRechercherDepense():
    pass

def saisie_depense():
    montant: int = int(input("Veuillez saisir le montant"))
    jj,mm,an = saisie_date()
    date: str = datetime(an,mm,jj)
    motif: str = str(input("Veuillez saisir le motif"))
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
    categorie_choix: int = int(input("Veuillez  choisir une categorie"))
    while categorie_choix <= 0 or categorie_choix > 5:
        print("La valeur sasie n'est pas bon")
        categorie_choix = int(input("Veuillez refaire votre choix: "))
    match categorie_choix:
        case 1 : return "Alimentation"
        case 2 : return "Santé"
        case 3 : return "Éducation"
        case 4 : return "Epargne"
        case 5: return "Autre"



