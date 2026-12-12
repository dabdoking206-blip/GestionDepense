# 💰 Gestion de Dépenses Personnelles

## 📌 Présentation du projet

**Gestion de Dépenses Personnelles** est une application de bureau locale permettant à un particulier de gérer efficacement ses finances personnelles.

L'objectif principal est de permettre à l'utilisateur de suivre ses revenus et ses dépenses, de connaître son solde disponible et de mieux comprendre comment son argent est utilisé.

Grâce à cette application, l'utilisateur pourra enregistrer toutes ses opérations financières, consulter son historique, visualiser des statistiques et générer automatiquement des rapports financiers mensuels ou annuels au format Excel.

L'application fonctionne localement et conserve les données même après sa fermeture.

---

## 🎯 Objectifs du projet

- Faciliter le suivi des revenus et des dépenses personnelles.
- Permettre une meilleure gestion du budget.
- Connaître à tout moment le montant total des revenus, des dépenses et le solde disponible.
- Identifier les catégories dans lesquelles l'utilisateur dépense le plus.
- Consulter l'évolution des finances sur différentes périodes.
- Générer des bilans financiers au format Excel.

---

## ⚙️ Fonctionnalités principales

### 1. Gestion des revenus

L'utilisateur pourra :

- Ajouter un nouveau revenu.
- Modifier un revenu existant.
- Supprimer un revenu.
- Rechercher un revenu.
- Consulter l'historique des revenus.

**Informations enregistrées :**

| Attribut | Description |
|---|---|
| id | Identifiant unique du revenu |
| montant | Montant du revenu |
| date | Date de réception du revenu |
| type | Nature ou source du revenu |

### 2. Gestion des dépenses

L'utilisateur pourra :

- Ajouter une nouvelle dépense.
- Modifier une dépense existante.
- Supprimer une dépense.
- Rechercher une dépense.
- Consulter l'historique des dépenses.

**Informations enregistrées :**

| Attribut | Description |
|---|---|
| id | Identifiant unique de la dépense |
| montant | Montant de la dépense |
| date | Date de réalisation de la dépense |
| moyen_paiement | Moyen utilisé pour effectuer le paiement |
| motif | Description ou raison de la dépense |
| categorie | Catégorie à laquelle appartient la dépense |

### 3. Calcul automatique du solde

L'application calcule automatiquement le solde financier de l'utilisateur.

**Formule de calcul :**

`Solde = Total des revenus - Total des dépenses`

Le solde est actualisé automatiquement après chaque ajout, modification ou suppression d'une opération.

### 4. Historique des opérations

L'utilisateur pourra consulter l'ensemble de ses opérations financières.

L'historique permettra de :

- Visualiser les revenus et les dépenses.
- Consulter les détails de chaque opération.
- Filtrer les opérations par période.
- Filtrer les opérations par montant.
- Retrouver facilement une transaction.

### 5. Statistiques et tableaux de bord

L'application proposera un tableau de bord permettant de visualiser rapidement la situation financière de l'utilisateur.

Les statistiques comprendront notamment :

- Le montant total des revenus.
- Le montant total des dépenses.
- Le solde disponible.
- Le bilan mensuel des dépenses.
- La répartition des dépenses par catégorie.
- La catégorie dans laquelle l'utilisateur dépense le plus.
- L'évolution des revenus et des dépenses.

Des graphiques seront utilisés pour faciliter la compréhension des données financières.

### 6. Génération des rapports Excel

L'application permettra de générer automatiquement des fichiers Excel contenant les bilans financiers.

Deux types de rapports seront disponibles :

**Bilan mensuel :**
- Total des revenus du mois.
- Total des dépenses du mois.
- Solde du mois.
- Liste détaillée des revenus.
- Liste détaillée des dépenses.
- Répartition des dépenses par catégorie.

**Bilan annuel :**
- Total des revenus de l'année.
- Total des dépenses de l'année.
- Solde annuel.
- Comparaison des revenus et dépenses par mois.
- Évolution des dépenses.
- Répartition annuelle des dépenses par catégorie.

---

## 🗄️ Modèle conceptuel de données (MCD)

Le système repose principalement sur deux entités :

### Entité : Revenus

| Attribut | Type | Contrainte |
|---|---|---|
| id | INTEGER | PRIMARY KEY |
| montant | DECIMAL | NOT NULL |
| date | DATE | NOT NULL |
| type | VARCHAR | NOT NULL |

### Entité : Dépenses

| Attribut | Type | Contrainte |
|---|---|---|
| id | INTEGER | PRIMARY KEY |
| montant | DECIMAL | NOT NULL |
| date | DATE | NOT NULL |
| moyen_paiement | VARCHAR | NOT NULL |
| motif | TEXT | NOT NULL |
| categorie | VARCHAR | NOT NULL |

**Remarque :** Les deux entités sont indépendantes et possèdent chacune leur propre identifiant.

---

## 📁 Architecture du projet

Le projet sera organisé de manière modulaire afin de faciliter son développement, sa maintenance et son évolution.

```text
GestionDepenses/
│
├── Depense/
│   ├── __init__.py
│   ├── depense.py
│   └── gestion_depense.py
│
├── Revenus/
│   ├── __init__.py
│   ├── revenu.py
│   └── gestion_revenu.py
│
├── InterfaceGraphique/
│   ├── __init__.py
│   ├── dashboard.py
│   ├── depense_view.py
│   ├── revenu_view.py
│   ├── historique.py
│   └── statistiques.py
│
├── DB/
│   ├── __init__.py
│   ├── database.py
│   └── sauvegarde.py
│
├── app.py
├── main.py
├── requirements.txt
└── README.md
```

### Description des modules

| Module | Responsabilité |
|---|---|
| `Depense/` | Gestion des opérations liées aux dépenses |
| `Revenus/` | Gestion des opérations liées aux revenus |
| `InterfaceGraphique/` | Gestion des interfaces et des interactions utilisateur |
| `DB/` | Connexion, stockage, sauvegarde et restauration des données |
| `app.py` | Initialisation et configuration de l'application |
| `main.py` | Point d'entrée principal du programme |
| `requirements.txt` | Liste des dépendances du projet |

---

## 🛠️ Technologies envisagées

Les technologies suivantes pourront être utilisées pour développer l'application :

| Technologie | Utilisation |
|---|---|
| Python | Langage de programmation principal |
| SQLite | Gestion de la base de données locale |
| Tkinter ou CustomTkinter | Création de l'interface graphique |
| Matplotlib | Création des graphiques statistiques |
| Pandas | Traitement et analyse des données |
| OpenPyXL | Génération des fichiers Excel |

---

## 🔒 Exigences et règles de gestion

L'application devra respecter les exigences suivantes :

1. **Validation des montants :** Refuser les montants nuls, négatifs ou invalides.
2. **Validation des dates :** Refuser les dates incohérentes ou invalides.
3. **Persistance des données :** Les données doivent être conservées après la fermeture de l'application.
4. **Sauvegarde :** Permettre à l'utilisateur de sauvegarder ses données.
5. **Restauration :** Permettre de restaurer les données à partir d'une sauvegarde.
6. **Gestion des erreurs :** Signaler clairement toute opération échouée.
7. **Intégrité des données :** Éviter les pertes et les incohérences lors des opérations de modification ou de suppression.
8. **Précision financière :** Utiliser un type numérique adapté aux calculs monétaires afin d'éviter les erreurs de précision.

---

## 🚀 Installation et lancement

### 1. Cloner le projet

```bash
git clone <URL_DU_DEPOT>
```

### 2. Accéder au répertoire

```bash
cd GestionDepenses
```

### 3. Créer un environnement virtuel

```bash
python -m venv venv
```

### 4. Activer l'environnement virtuel

Sous Linux :

```bash
source venv/bin/activate
```

Sous Windows :

```bash
venv\Scripts\activate
```

### 5. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 6. Lancer l'application

```bash
python main.py
```

---

## 📊 Résultat attendu

À la fin du développement, l'utilisateur disposera d'une application locale lui permettant de :

- Gérer facilement ses revenus et ses dépenses.
- Connaître son solde disponible en temps réel.
- Suivre l'évolution de sa situation financière.
- Identifier ses principales sources de dépenses.
- Consulter des statistiques financières.
- Exporter ses bilans mensuels et annuels au format Excel.
- Sauvegarder et restaurer ses données.

---

## 👨‍💻 Auteur

**Nom :** Ndeye Maguette Bitteye
**Nom :** Abdoulaye Diallo

**Projet :** Gestion de Dépenses Personnelles

**Type :** Application de bureau locale

---

*Ce projet a pour objectif de faciliter la gestion financière personnelle grâce à un outil simple, pratique et accessible.*
