# ============================================================
# magasin.py
# Système de gestion des ventes — GameZone Inc.
# ============================================================
# Ce code a été écrit par un stagiaire. Il fonctionne, mais il
# est difficile à maintenir et à étendre.
# Votre travail : le réusiner en appliquant les patrons appris.
# ============================================================


# ============================================================
# Registre des ventes (liste globale + fonctions libres)
# ============================================================
from abc import ABC, abstractmethod

class ComposantVentes(ABC):

    @abstractmethod
    def ventes_totales(self) -> float:
        pass

    @abstractmethod
    def nombre_transactions(self) -> int:
        pass

class Composite(ComposantVentes, ABC):
    def __init__(self):
        self._enfants = []

    def ajouter(self, enfant: ComposantVentes) -> None:
        self._enfants.append(enfant)

    def retirer(self, enfant: ComposantVentes) -> None:
        if enfant in self._enfants:
            self._enfants.remove(enfant)

class Feuille(ComposantVentes, ABC):
    pass

# ============================================================
# Employe
# ============================================================

class Employe(Feuille):
    def __init__(self, nom: str):
        self._nom = nom

    @property
    def nom(self) -> str:
        return self._nom

    def ventes_totales(self) -> float:
        registre = RegistreVentes()
        return registre.ventes_par_employe(self._nom)

    def nombre_transactions(self) -> int:
        registre = RegistreVentes()
        return registre.transactions_par_employe(self._nom)

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}👤 {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")


# ============================================================
# Succursale
# ============================================================

class Succursale(Composite):
    def __init__(self, nom: str):
        super().__init__()
        self._nom = nom

    @property
    def nom(self) -> str:
        return self._nom

    def ventes_totales(self) -> float:
        total = 0.0
        for e in self._enfants:
            total += e.ventes_totales()
        return total

    def nombre_transactions(self) -> int:
        count = 0
        for e in self._enfants:
            count += e.nombre_transactions()
        return count

    def ajouter_employe(self, employe: Employe) -> None:
        self.ajouter(employe)

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}🏬 Succursale : {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")
        for e in self._enfants:
            e.afficher(indent + 1)


# ============================================================
# Region
# ============================================================

class Region(Composite):
    def __init__(self, nom: str):
        super().__init__()
        self._nom = nom

    @property
    def nom(self) -> str:
        return self._nom

    def ventes_totales(self) -> float:
        total = 0.0
        for s in self._enfants:
            total += s.ventes_totales()
        return total

    def nombre_transactions(self) -> int:
        count = 0
        for s in self._enfants:
            count += s.nombre_transactions()
        return count

    def ajouter_succursale(self, succursale: Succursale) -> None:
        self.ajouter(succursale)

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}🗺️ Région : {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")
        for s in self._enfants:
            s.afficher(indent + 1)


# ============================================================
# Compagnie
# ============================================================

class Compagnie(Composite):
    def __init__(self, nom: str):
        super().__init__()
        self._nom = nom

    @property
    def nom(self) -> str:
        return self._nom

    def ventes_totales(self) -> float:
        total = 0.0
        for r in self._enfants:
            total += r.ventes_totales()
        return total

    def nombre_transactions(self) -> int:
        count = 0
        for r in self._enfants:
            count += r.nombre_transactions()
        return count

    def ajouter_region(self, region: Region) -> None:
        self.ajouter(region)

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}🏢 Compagnie : {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")
        for r in self._enfants:
            r.afficher(indent + 1)

class RegistreVentes:
    _instance = None
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._ventes = []
        return cls._instance
    def __init__(self):
        self._ventes = []

    def total_par_categorie(self) -> dict:
        totaux = {}
        for v in self._ventes:
            totaux[v["categorie"]] = totaux.get(v["categorie"], 0.0) + v["montant"]
        return totaux

    def historique(self) -> list:
        return list(self._ventes)

    def enregistrer(self, employe_nom: str, montant: float, categorie: str) -> None:
        self._ventes.append({"employe": employe_nom, "montant": montant, "categorie": categorie})

    def ventes_par_employe(self, employe_nom: str) -> float:
        total = 0.0
        for v in self._ventes:
            if v["employe"] == employe_nom:
                total += v["montant"]
        return total

    def transactions_par_employe(self, employe_nom: str) -> int:
        count = 0
        for v in self._ventes:
            if v["employe"] == employe_nom:
                count += 1
        return count


# ============================================================
# Programme principal — pour tester
# ============================================================

registre = RegistreVentes()
if __name__ == "__main__":
    # Ventes
    registre.enregistrer("Alice", 59.99, "Jeux vidéo")
    registre.enregistrer("Alice", 24.50, "Cartes à collectionner")
    registre.enregistrer("Bob",   89.99, "Jeux vidéo")
    registre.enregistrer("Carol", 44.00, "Jeux de société")
    registre.enregistrer("Carol", 12.75, "Cartes à collectionner")

    # Employés
    alice = Employe("Alice")
    bob   = Employe("Bob")
    carol = Employe("Carol")

    # Succursales
    montreal = Succursale("Montréal-Centre")
    montreal.ajouter_employe(alice)
    montreal.ajouter_employe(bob)

    laval = Succursale("Laval")
    laval.ajouter_employe(carol)

    # Région et compagnie
    quebec = Region("Québec")
    quebec.ajouter_succursale(montreal)
    quebec.ajouter_succursale(laval)

    gamezone = Compagnie("GameZone Inc.")
    gamezone.ajouter_region(quebec)

    # Affichage
    gamezone.afficher()
    print()
    print(f"Ventes totales : {gamezone.ventes_totales():.2f} $")
    print(f"Nombre de transactions : {gamezone.nombre_transactions()}")
    print(f"Totaux par catégorie : {registre.total_par_categorie()}")


