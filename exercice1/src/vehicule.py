class vehicule:
    def __init__(self, marque : str, modele : str):
        self.marque = marque
        self.modele = modele
        
class voiture(vehicule):
    def __init__(self, marque, modele, nbr_portes = int):
        super().__init__(marque, modele)
        self.nbr_portes = nbr_portes
        print("la voitures a : " + str(self.nbr_portes) + " portes")
class moto(voiture):
    def __init__(self, marque, modele, nbr_portes=int, type_moteur = int):
        super().__init__(marque, modele, nbr_portes)
        self.type_moteur = type_moteur
        print("la voiture a un moteur de " + str(self.type_moteur) + "cc")

moto1 = moto("ford","fiesta",2,300)