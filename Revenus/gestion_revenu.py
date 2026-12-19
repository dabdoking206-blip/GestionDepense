from datetime import datetime
from DB.database import connecter_bd


def ajouter_revenu(montant, date, type_revenu):
    if montant <= 0:
        print("Erreur : le montant doit être supérieur à 0.")
        return False

    # 2. Vérifier la date : elle doit être au format AAAA-MM-JJ
    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Erreur : la date doit être au format AAAA-MM-JJ.")
        return False

    # 3. Enregistrer le revenu dans la base de données
    connexion = connecter_bd()
    curseur = connexion.cursor()
    curseur.execute(
        "INSERT INTO revenus (montant, date, type) VALUES (?, ?, ?)",
        (montant, date, type)
    )
    connexion.commit()   
    connexion.close()
    return True