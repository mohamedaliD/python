class Livre:
    def __init__(self, titre, auteur, isbn):
        if not titre or not isbn:
            raise ValueError("Le titre et l'ISBN sont obligatoires")
        self.titre = titre
        self.auteur = auteur 
        self.isbn = isbn

    def __eq__(self, other):
        return isinstance(other, Livre) and self.isbn == other.isbn


class LivreNumerique(Livre):
    def __init__(self, titre, auteur, isbn, taille_fichier, annee_publication):
        super().__init__(titre, auteur, isbn)
        self.taille_fichier = taille_fichier
        self.annee_publication = annee_publication



class Bibliotheque:
    def __init__(self, nom):
        self.nom = nom
        self.liste_livres = []  

    def ajout_livre(self, livre):
        self.liste_livres.append(livre)
    
    def recherche_titre(self, titre):
        trouve = False
        for livre in self.liste_livres:
            if titre.lower() in livre.titre.lower():
                print(f"Livre trouvé : {livre.titre}, par {livre.auteur}")
                trouve = True
        if not trouve:
            print("Aucun livre trouvé avec ce titre.")
    
    def __str__(self):
        if not self.liste_livres:
            return f"Bibliothèque '{self.nom}' est vide."
        livres_str = "\n".join(
            f"- {livre.titre} ({livre.auteur}, {livre.isbn})"
            for livre in self.liste_livres
        )
        return f"Bibliothèque '{self.nom}' contient les livres suivants :\n{livres_str}"
    
    def supprimer_ISBN(self, isbn):
        for livre in self.liste_livres:
            if isbn == livre.isbn:
                self.liste_livres.remove(livre)
                print(f"Livre avec ISBN {isbn} supprimé.")
                return
        print("Aucun livre trouvé avec cet ISBN.")

