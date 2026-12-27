import pandas as pd
from DB.database import connecter_bd
from datetime import datetime
from pathlib import Path
import matplotlib.pyplot as plt



def verifier_depense(montant, date, motif, moyen_paiement, categorie):
    erreurs = []
    # Vérification du montant
    try:
        montant = int(montant)
        if not isinstance(montant,int) or montant <= 0:
            erreurs.append("Le montant doit être positif.")
    except (ValueError, TypeError) as err:
        erreurs.append(f"Le montant doit être numérique {err}")
    # Vérification de la date
    try:
        date = str(date).strip()
        for format_date in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                date = datetime.strptime(date, format_date).strftime("%Y-%m-%d")
                break
            except ValueError:
                continue
        else:
            erreurs.append("La date est invalide.")
    except (ValueError, TypeError):
        erreurs.append("La date est invalide.")
    # Vérification des champs textuels
    champs = {
        "motif": motif,
        "moyen_paiement": moyen_paiement,
        "categorie": categorie
    }
    for nom, valeur in champs.items():
        if not isinstance(valeur, str) or not valeur.strip():
            erreurs.append(f"{nom} est obligatoire.")


    if not erreurs:
        return None
    return erreurs

def ajouter_depense(montant, date, motif, moyen_paiement, categorie)->bool:
    errors = verifier_depense(montant,date,motif,moyen_paiement,categorie)
    if errors:
        for err in errors:
            print(err)
        return False
    with connecter_bd() as connection:
        curseur = connection.cursor()
        donnees = {
            "montant": montant,
            "date": date,
            "motif": motif,
            "moyen_paiement": moyen_paiement,
            "categorie": categorie
        }
        curseur.execute("""INSERT INTO Depenses (
        montant,date,motif,moyen_paiement,categorie
            )
        VALUES (        
        :montant,:date,:motif,:moyen_paiement,:categorie
            )
        """, donnees)
        return True
def modifier_depense(id,montant,date,motif,moyen_paiement,categorie):
    errors = verifier_depense(montant,date,motif,moyen_paiement,categorie)
    if errors:
        print(errors)
        return False

    with connecter_bd() as connection:
        curseur = connection.cursor()
        donnees = {
            "id":id,
            "montant": montant,
            "date": date,
            "motif": motif,
            "moyen_paiement": moyen_paiement,
            "categorie": categorie
        }
        curseur.execute("""UPDATE Depenses SET montant=:montant,date=:date,
        motif=:motif,moyen_paiement=:moyen_paiement,categorie=:categorie WHERE id = :id
        """, donnees)
        print("Depense ajouté avec succées")
        return True


def rechercher_depense(date_debut=None,date_fin=None,motif=None,moyen_paiement=None,categorie=None,montant_min=None,montant_max=None):
    conditions = []
    parametres = {}
    # Filtrer par date de début
    if date_debut is not None:
        conditions.append("date >= :date_debut")
        parametres["date_debut"] = date_debut
    # Filtrer par date de fin
    if date_fin is not None:
        conditions.append("date <= :date_fin")
        parametres["date_fin"] = date_fin
    # Filtrer par motif
    if motif is not None and motif.strip():
        conditions.append("motif LIKE :motif")
        parametres["motif"] = f"%{motif.strip()}%"
    # Filtrer par moyen de paiement
    if moyen_paiement is not None:
        conditions.append("moyen_paiement = :moyen_paiement")
        parametres["moyen_paiement"] = moyen_paiement
    # Filtrer par catégorie
    if categorie is not None:
        conditions.append("categorie = :categorie")
        parametres["categorie"] = categorie
    # Filtrer par montant minimum
    if montant_min is not None:
        conditions.append("montant >= :montant_min")
        parametres["montant_min"] = montant_min
    # Filtrer par montant maximum
    if montant_max is not None:
        conditions.append("montant <= :montant_max")
        parametres["montant_max"] = montant_max
    requete = "SELECT * FROM Depenses"
    if conditions:
        requete += " WHERE " + " AND ".join(conditions)
    requete += " ORDER BY date DESC"

    with connecter_bd() as connection:
        curseur = connection.cursor()
        curseur.execute(requete, parametres)
        return curseur.fetchall()

def supprimer_Depense(id):
    with connecter_bd() as connection:
        curseur = connection.cursor()
        data = {"id": id}
        curseur.execute("""
            DELETE FROM Depenses WHERE id = :id
        """, data)
        return curseur.rowcount > 0

def get_all_Depenses():
    with connecter_bd() as connection:
        curseur = connection.cursor()
        curseur.execute("SELECT * FROM Depenses ORDER BY date DESC")
        #print(curseur.fetchall())
        return list(curseur.fetchall())

def show_depense(id):
    with connecter_bd() as connection:
        curseur = connection.cursor()
        data={"id":id}
        curseur.execute("SELECT * FROM Depenses WHERE id=:id",data)
        if curseur.rowcount == 0:
            return None
        return curseur.fetchone()
def get_sum_all_Montant():
    with connecter_bd() as connection:
        curseur = connection.cursor()
        curseur.execute("SELECT SUM(montant) as montantTotal FROM Depenses")
        return int(curseur.fetchone()[0])

def genere_un_rapport_excel(liste_depense,nameDoc="depense.xlsx"):
    dates=[]
    montants=[]
    motifs=[]
    moyen_paiements=[]
    categories = []
    for id, montant,date, motif, moyen_paiement, categorie in liste_depense:
        dates.append(date)
        montants.append(montant)
        motifs.append(motif)
        moyen_paiements.append(moyen_paiement)
        categories.append(categorie)
    df = pd.DataFrame({
        "date":dates,
        "montant":montants,
        "motif":motifs,
        "Moyen de Paiement":moyen_paiements,
        "Catégories":categories
    })
    p = Path().cwd()
    p = p.parent
    p1 = p / "Rapport"
    p1.mkdir(exist_ok=True)
    fichier = p1 / nameDoc
    # print(fichier)
    df.to_excel(fichier,index=False)

def generer_rapport_excel_mensuel():
    annee = datetime.now().year
    print(annee)
    mois = datetime.now().month
    print(mois)
    requete = """
    SELECT * FROM Depenses WHERE strftime("%Y-%m",date) = :periode
    """
    parametres = {
        "periode": f"{annee}-{mois:02d}"
    }

    with connecter_bd() as connection:
        curseur = connection.cursor()
        curseur.execute(requete, parametres)
        liste =  list(curseur.fetchall())
        # print(liste)
    genere_un_rapport_excel(liste,nameDoc=f"Rapport du {mois} mois de l'annes {annee}.xlsx")

def evolution_depense_par_rapport_date(liste_depense):
    dates = []
    montants = []
    for id, montant,date, motif, moyen_paiement, categorie in liste_depense:
        dates.append(date)
        montants.append(montant)
    data = {
        "date": dates,
        "montant": montants,
    }
    df = pd.DataFrame(data)
    df["date"] = pd.to_datetime(
        df["date"],
        format="%d/%m/%Y"
    )
    df["date"] = pd.to_datetime(df["date"])
    #df.set_index("date", inplace=True)
    df["montant"].plot()
    plt.title("Évolution des dépenses quotidiennes")
    plt.xlabel("Date")
    plt.ylabel("Montant (FCFA)")
    plt.grid()
    p = Path().cwd()
    p = p.parent
    p1 = p / "MesCourbes"
    p1.mkdir(exist_ok=True)
    nameDoc = f"depenses_du_{datetime.now()}.png"
    fichier = p1 / nameDoc
    plt.savefig(fichier,dpi=300,bbox_inches="tight",transparent=False)

