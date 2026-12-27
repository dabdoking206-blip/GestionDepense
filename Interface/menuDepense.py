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
    print("5-Voir les details d'un depenses")
    print("6-Afficher les depense")
    print("7-generer un rapport ")
    print("8-generer un rapport mensuelle")
    print("9-Courbe d'évolution des depenses en fonction du mois")
    print("10-Retour")
    a:int = int(input("Veuillez faire un choix: "))
    while a<=0 or a>10:
        print("La valeur sasie n'est pas bon")
        a = int(input("Veuillez refaire votre choix: "))
    match a:
        case 1: menuAjouterDepense()
        case 2: menuModifierDepense()
        case 3:menuRechercherDepense()
        case 4:supprime_dep()
        case 5: voir_details_dep()
        case 6:liste_des_depenses()
        case 7: generation_rapport()
        case 8:generation_rapport_mensuel()
        case 9:generation_du_graphe()
        case 10:
            from .menu import menu
            menu()

def voir_details_dep():
    num = int(input("Saisir le numéro de la dépense à modifier : "))
    dep = show_depense(num)
    if dep is None:
        print(f"Aucune dépense ne possède le numéro {num}.")
        gestion_depense()
    # Récupération des anciennes valeurs
    montant = dep[1]
    date = dep[2]
    motif = dep[3]
    moyen_paiement = dep[4]
    categorie = dep[5]
    print("\n--- Informations detailes de la dépense ---")
    print(f"Montant : {montant}")
    print(f"Date : {date}")
    print(f"Motif : {motif}")
    print(f"Moyen de paiement : {moyen_paiement}")
    print(f"Catégorie : {categorie}")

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
    print("\n========Ajouter depense===========")
    montant,date,motif,moyen_paiement,categorie = saisie_depense()
    ajouter_depense(montant,date,motif,moyen_paiement,categorie)
    gestion_depense()
def generation_du_graphe():
    evolution_depense_par_rapport_date(get_all_Depenses())
    print("courbe generer avec succes")
    gestion_depense()


def menuRechercherDepense():
    print("\n========== RECHERCHER UNE DÉPENSE ==========")
    print("Laissez un champ vide si vous ne souhaitez pas l'utiliser.")
    # Recherche par période
    date_debut = input("Date de début (AAAA-MM-JJ) : ").strip() or None
    date_fin = input("Date de fin (AAAA-MM-JJ) : ").strip() or None
    # Recherche par motif
    motif = input("Motif de la dépense : ").strip() or None
    # Recherche par moyen de paiement
    moyen_paiement = input("Moyen de paiement : ").strip() or None
    # Recherche par catégorie
    categorie = input("Catégorie : ").strip() or None
    # Recherche par montant minimum
    while True:
        valeur = input("Montant minimum : ").strip()
        try:
            montant_min = float(valeur) if valeur else None
            break
        except ValueError:
            print("Veuillez saisir un montant valide.")
    # Recherche par montant maximum
    while True:
        valeur = input("Montant maximum : ").strip()
        try:
            montant_max = int(valeur) if valeur else None
            break
        except ValueError:
            print("Veuillez saisir un montant valide.")
    # Vérifier la cohérence des intervalles
    if date_debut and date_fin and date_debut > date_fin:
        print("Erreur : la date de début doit être antérieure à la date de fin.")
        menuRechercherDepense()
    if montant_min is not None and montant_max is not None:
        if montant_min > montant_max:
            print("Erreur : le montant minimum doit être inférieur au montant maximum.")
            menuRechercherDepense()
    # Effectuer la recherche
    depenses = rechercher_depense(date_debut=date_debut,date_fin=date_fin,motif=motif,moyen_paiement=moyen_paiement,categorie=categorie,montant_min=montant_min,montant_max=montant_max)
    # Afficher les résultats
    if not depenses:
        print("\nAucune dépense correspondante trouvée.")
        menuRechercherDepense()
    print(f"\n======== {len(depenses)} DÉPENSE(S) TROUVÉE(S) ========\n")
    for id, montant, date, motif, moyen_paiement, categorie in depenses:
        print(f"{id}\t\t{montant}\t\t{date}\t\t{motif}\t\t{moyen_paiement}\t\t{categorie}")
    gestion_depense()
def supprime_dep():
    num = int(input("Veuillez saisir le numéro du depense a supprimer"))
    if(supprimer_Depense(num)):
        print("Depense supprimer avec succes")
    else:
        print("Ce depense n'exist pas")
    gestion_depense()

def menuModifierDepense():
    num = int(input("Saisir le numéro de la dépense à modifier : "))
    dep = show_depense(num)
    if dep is None:
        print(f"Aucune dépense ne possède le numéro {num}.")
        menuModifierDepense()
    # Récupération des anciennes valeurs
    montant = dep[1]
    date = dep[2]
    motif = dep[3]
    moyen_paiement = dep[4]
    categorie = dep[5]
    print("\n--- Informations actuelles de la dépense ---")
    print(f"Montant : {montant}")
    print(f"Date : {date}")
    print(f"Motif : {motif}")
    print(f"Moyen de paiement : {moyen_paiement}")
    print(f"Catégorie : {categorie}")
    # Modification du montant
    rep = input("\nVoulez-vous modifier le montant (o/n) : ")
    if rep.lower() == 'o':
        while True:
            try:
                montant = int(input("Nouveau montant : "))
                break
            except ValueError:
                print("Veuillez saisir un montant valide.")
    # Modification de la date
    rep = input("Voulez-vous modifier la date (o/n) : ")
    if rep.lower() == 'o':
        date = input("Nouvelle date (JJ-MM-AAAA) : ")
    # Modification du motif
    rep = input("Voulez-vous modifier le motif (o/n) : ")
    if rep.lower() == 'o':
        motif = input("Nouveau motif : ")
    # Modification du moyen de paiement
    rep = input("Voulez-vous modifier le moyen de paiement (o/n) : ")
    if rep.lower() == 'o':
        moyen_paiement = input("Nouveau moyen de paiement : ")
    # Modification de la catégorie
    rep = input("Voulez-vous modifier la catégorie (o/n) : ")
    if rep.lower() == 'o':
        categorie = input("Nouvelle catégorie : ")
    # Enregistrement des modifications
    resultat = modifier_depense(num,montant,date,motif,moyen_paiement,categorie)
    if resultat:
        print("Dépense modifiée avec succès.")
    else:
        print("La modification de la dépense a échoué.")
    gestion_depense()








