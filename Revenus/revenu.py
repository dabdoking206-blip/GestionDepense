class Revenu:
    def __init__(self, montant, date, type, id=None):
        self.id = id
        self.montant = montant
        self.date = date
        self.type = type

    def __str__(self):
        return f"Revenu {self.id} : {self.montant} le {self.date} ({self.type})"