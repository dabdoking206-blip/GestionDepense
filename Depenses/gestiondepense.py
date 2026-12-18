
import sqlite3

def ajouter_depense(montant, date, motif, moyen_paiement, categorie):
    with sqlite3.connect("../DB/database.db") as connection:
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
        connection.commit()

def modifier_depense(id,montant,date,motif,moyen_paiement,categorie):
    with sqlite3.connect("../DB/database.db") as connection:
        curseur = connection.cursor()
        donnees = {
            "id":id,
            "montant": montant,
            "date": date,
            "motif": motif,
            "moyenDePaiement": moyen_paiement,
            "categorie": categorie
        }
        curseur.execute("""UPDATE Depenses SET montant=:montant,date=:date,
        motif=:motif,moyen_paiement=:moyenDePaiement,categorie=:categorie WHERE id = :id
        """, donnees)
        connection.commit()

def rechercher_depense(rechParDate=None,rechParMotif=None,rechParMoyenPaiement=None,rechParCategorie=None):
    donnes = {
        nom: valeur
        for nom, valeur in locals().items()
        if valeur is not None
    }
    with sqlite3.connect("../DB/database.db") as connection:
        curseur = connection.cursor()
        # print(donnes)
        conditions = []
        for nom, valeur in donnes.items():
            conditions.append(f"{nom.replace('rechPar', '').lower()} = :{nom}")
        requete = "SELECT * FROM Depenses"
        if conditions:
            requete += " WHERE " + " AND ".join(conditions)
        # print(conditions)
        # print(requete)
        curseur.execute(requete, donnes)
        return curseur.fetchall()
#
# print(rechercher_depense(rechParCategorie="Sante"))
def supprimer_Depense(id):
    with sqlite3.connect("../DB/database.db") as connection:
        curseur=connection.cursor()
        data = {"id":id}
        curseur.execute("""
        DELETE FROM Depenses WHERE id=:id
        """,data)

def get_all_Depenses():
    with sqlite3.connect("../DB/database.db") as connection:
        curseur = connection.cursor()
        curseur.execute("SELECT * FROM Depenses")
        return curseur.fetchall()

def show_depense(id):
    with sqlite3.connect("../DB/database.db") as connection:
        curseur = connection.cursor()
        data={"id":id}
        curseur.execute("SELECT * FROM Depenses WHERE id=:id",data)
        return curseur.fetchone()

def get_sum_all_Montant():
    with sqlite3.connect("../DB/database.db") as connection:
        curseur = connection.cursor()
        curseur.execute("SELECT SUM(montant) as montantTotal FROM Depenses")
        return curseur.fetchone()
#print(getSumAllMontant())



