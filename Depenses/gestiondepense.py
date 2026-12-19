
import sqlite3

def ajouter_depense(montant, date, motif, moyen_paiement, categorie):
    with sqlite3.connect("../DB/database.db") as connection:
        curseur = connection.cursor()
        donnees = {
            "montant": montant,
            "date": date,
            "motif": motif,
            "moyenDePaiement": moyen_paiement,
            "categorie": categorie
        }
        curseur.execute("""INSERT INTO Depenses (
        montant,date,motif,moyenDePaiement,categorie
            )
        VALUES (        
        :montant,:date,:motif,:moyenDePaiement,:categorie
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
        motif=:motif,moyenDePaiement=:moyenDePaiement,categorie=:categorie WHERE id = :id
        """, donnees)
        connection.commit()

def rechercher_depense():
    pass


