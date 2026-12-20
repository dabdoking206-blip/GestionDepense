import sqlite3
import os  # permet la manipulation des chemins de dossiers et fichiers


def connecter_bd():
    chemin = os.path.abspath(__file__)  # recupere le chemin complet du fichier bd.py
    # print(chemin)
    dossier = os.path.dirname(chemin)  # permet de recuperer le chemin du dossier contenant le fichier bd.py
    # print(dossier)
    chemin_bd = os.path.join(dossier, "database.db")  # le chemin complet du fichier de la base de donnees
    # print(chemin_bd)
    return sqlite3.connect(chemin_bd)  # retourne la connexion à la base de données
connecter_bd()
#
# def creer_tables():
#     connexion = connecter_bd()
#     curseur = connexion.cursor()  # Crée un curseur pour exécuter les commandes SQL
#
#     curseur.execute('''
#         CREATE TABLE IF NOT EXISTS revenus (
#             id INTEGER PRIMARY KEY AUTOINCREMENT,
#             montant INTEGER NOT NULL,
#             date DATE NOT NULL,
#             type VARCHAR NOT NULL)''')
#
#     curseur.execute('''
#         CREATE TABLE IF NOT EXISTS depenses (
#             id INTEGER PRIMARY KEY AUTOINCREMENT,
#             montant INTEGER NOT NULL,
#             date DATE NOT NULL,
#             moyen_paiement VARCHAR NOT NULL,
#             motif TEXT NOT NULL,
#             categorie VARCHAR NOT NULL)''')
#
#     print("Les tables ont été créées avec succès !")
#
#     connexion.commit()  # Enregistre définitivement les modifications dans la base de données
#     connexion.close()
#
#
# # Appeler la fonction pour créer les tables lors de l'execution du script
# if __name__ == "__main__":
#     creer_tables()