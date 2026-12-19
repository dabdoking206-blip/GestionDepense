import sqlite3
import os

def connecter_bd():
    chemin = os.path.abspath(__file__)
    dossier = os.path.dirname(chemin)
    chemin_bd = os.path.join(dossier, "gestion_depenses.db")
    connexion = sqlite3.connect(chemin_bd)
    return connexion


def creer_tables():
    connexion = connecter_bd()
    curseur = connexion.cursor()

    curseur.execute('''
        CREATE TABLE IF NOT EXISTS revenus (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            montant INTEGER NOT NULL,
            date DATE NOT NULL,
            type VARCHAR NOT NULL
        )
    ''')

    curseur.execute('''
        CREATE TABLE IF NOT EXISTS depenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            montant INTEGER NOT NULL,
            date DATE NOT NULL,
            moyen_paiement VARCHAR NOT NULL,
            motif TEXT NOT NULL,
            categorie VARCHAR NOT NULL
        )
    ''')

    print("Les tables ont été créées avec succès !")

    connexion.commit()
    connexion.close()


if __name__ == "__main__":
    creer_tables()