from datetime import datetime
from DB.database import connecter_bd

def verifier_revenu(montant, date, type_revenu):
    # Vérifier le montant
    if not isinstance(montant, int) or isinstance(montant, bool):
        return "Le montant doit être un nombre entier."

    if montant <= 0:
        return "Le montant doit être supérieur à 0."

    # Vérifier la date : format AAAA-MM-JJ, écrit exactement ainsi
    try:
        date_lue = datetime.strptime(date, "%Y-%m-%d")
    except (ValueError, TypeError):
        return "La date doit être au format AAAA-MM-JJ."

    # On réécrit la date lue : si elle est différente du texte tapé
    # (par exemple "2026-1-5" devient "2026-01-05"), on refuse
    if date_lue.strftime("%Y-%m-%d") != date:
        return "La date doit être au format AAAA-MM-JJ."

    # Vérifier le type de revenu
    if not isinstance(type_revenu, str) or type_revenu.strip() == "":
        return "Le type de revenu est obligatoire."

    return None


def ajouter_revenu(montant, date, type_revenu):

    erreur = verifier_revenu(montant, date, type_revenu)

    if erreur is not None:
        print(erreur)
        return False

    connexion = connecter_bd()
    curseur = connexion.cursor()

    curseur.execute(
        "INSERT INTO revenus (montant, date, type) VALUES (?, ?, ?)",
        (montant, date, type_revenu)
    )

    connexion.commit()
    connexion.close()

    return True



def lister_revenus():
    connexion = connecter_bd()
    curseur = connexion.cursor()

    # 2. Demander tous les revenus, du plus récent au plus ancien
    curseur.execute("SELECT id, montant, date, type FROM revenus ORDER BY date DESC")

    # 3. Récupérer toutes les lignes trouvées (une liste)
    revenus = curseur.fetchall()

    # 4. Fermer la connexion
    #    (pas de commit ici : on lit seulement, on ne modifie rien)
    connexion.close()

    return revenus



def obtenir_revenu(id_revenu):

    connexion = connecter_bd()
    curseur = connexion.cursor()

    curseur.execute(
        "SELECT id, montant, date, type FROM revenus WHERE id = ?",
        (id_revenu,)
    )

    revenu = curseur.fetchone()

    connexion.close()

    return revenu



def rechercher_revenu(type_revenu=None, date_debut=None, date_fin=None,
                      montant_min=None, montant_max=None):
    connexion = connecter_bd()
    curseur = connexion.cursor()

    # WHERE 1=1 est toujours vrai : on peut ajouter des conditions avec AND
    requete = "SELECT id, montant, date, type FROM revenus WHERE 1=1"
    parametres = []

    # Chercher par type (contient le mot : "sal" trouve "Salaire")
    if type_revenu:
        requete += " AND type LIKE ?"
        parametres.append("%" + type_revenu + "%")

    # Chercher par période
    if date_debut is not None:
        requete += " AND date >= ?"
        parametres.append(date_debut)

    if date_fin is not None:
        requete += " AND date <= ?"
        parametres.append(date_fin)

    # Chercher par montant
    if montant_min is not None:
        requete += " AND montant >= ?"
        parametres.append(montant_min)

    if montant_max is not None:
        requete += " AND montant <= ?"
        parametres.append(montant_max)

    requete += " ORDER BY date DESC, id DESC"

    curseur.execute(requete, parametres)
    revenus = curseur.fetchall()

    connexion.close()

    return revenus


def modifier_revenu(id_revenu, montant, date, type_revenu):

    erreur = verifier_revenu(montant, date, type_revenu)

    if erreur is not None:
        print(erreur)
        return False

    connexion = connecter_bd()
    curseur = connexion.cursor()

    curseur.execute(
        """UPDATE revenus
           SET montant = ?, date = ?, type = ?
           WHERE id = ?""",
        (montant, date, type_revenu, id_revenu)
    )

    connexion.commit()

    modification = curseur.rowcount

    connexion.close()

    if modification == 0:
        print("Aucun revenu trouvé avec cet identifiant.")
        return False

    return True


def supprimer_revenu(id_revenu):
    connexion = connecter_bd()
    curseur = connexion.cursor()

    curseur.execute(
        "DELETE FROM revenus WHERE id = ?",
        (id_revenu,)
    )

    connexion.commit()

    suppression = curseur.rowcount

    connexion.close()

    if suppression == 0:
        print("Aucun revenu trouvé avec cet identifiant.")
        return False

    return True



def historique_revenus(date_debut=None, date_fin=None):
    connexion = connecter_bd()
    curseur = connexion.cursor()

    requete = "SELECT id, montant, date, type FROM revenus WHERE 1=1"
    parametres = []

    if date_debut is not None:
        requete += " AND date >= ?"
        parametres.append(date_debut)

    if date_fin is not None:
        requete += " AND date <= ?"
        parametres.append(date_fin)

    requete += " ORDER BY date DESC, id DESC"

    curseur.execute(requete, parametres)

    revenus = curseur.fetchall()

    connexion.close()

    return revenus



def calculer_total_revenus():
    connexion = connecter_bd()
    curseur = connexion.cursor()

    curseur.execute("SELECT SUM(montant) FROM revenus")

    resultat = curseur.fetchone()

    connexion.close()

    if resultat[0] is None:
        return 0

    return resultat[0]

