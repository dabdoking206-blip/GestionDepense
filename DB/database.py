import sqlite3

connection = sqlite3.connect("database.db")

conn = connection.cursor()

conn.executescript("""
CREATE TABLE IF NOT EXISTS Revenus (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    montant INTEGER NOT NULL,
    date TEXT,
    type TEXT
);

CREATE TABLE IF NOT EXISTS Depenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    montant INTEGER NOT NULL,
    date TEXT,
    moyen_paiement TEXT,
    motif TEXT,
    categorie TEXT
);
""")

connection.commit()
connection.close()