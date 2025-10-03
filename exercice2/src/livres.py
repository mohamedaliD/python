




    
    
    


    def __str__(self):
        livres_str = "\n".join(f"- {livre.titre} {livre.auteur} ({livre.ISBN})" for livre in self.liste_livres)
        return f"Bibliothèque '{self.nom}' contient les livres suivants:\n{livres_str}"
    
    def exporter_csv(self):
        livres = []
        for livre in self.liste_livres:
            data = {
                "titre": livre.titre,
                "auteur": livre.auteur,
                "ISBN": livre.ISBN
            }
            if isinstance(livre, LivreNumerique):
                data["taille"] = livre.taille_fichier
            else:
                data["taille"] = ""
            livres.append(data)
    
    with open('output.csv', 'w', newline="", encoding='utf-8') as fichier:
        writer = csv.DictWriter(fichier, fieldnames=["titre", "auteur", "ISBN", "taille"])
        writer.writeheader()
        writer.writerows(livres)

    def sauvegarder_json(self, fichier="data.json"):
        livres = []
        for livre in self.liste_livres:
            data = {
                "titre": livre.titre,
                "auteur": livre.auteur,
                "ISBN": livre.ISBN,
                "type": "Livre"
            }
            if isinstance(livre, LivreNumerique):
                data["taille_fichier"] = livre.taille_fichier
                data["type"] = "LivreNumerique"
            livres.append(data)
        
        with open(fichier, 'w', encoding="utf-8") as f:
            json.dump(livres, f, indent=2, ensure_ascii=False)
        print(f" Sauvegarde terminée dans {fichier}")



    def charger_json(self, fichier="data.json"):
        try:
            with open(fichier, 'r', encoding="utf-8") as f:
                livres_data = json.load(f)
            
            self.liste_livres = []  # on vide l’ancienne liste
            
            for data in livres_data:
                if data.get("type") == "LivreNumerique":
                    livre = LivreNumerique(
                        titre=data["titre"],
                        auteur=data["auteur"],
                        ISBN=data["ISBN"],
                        taille_fichier=data.get("taille_fichier", 0)
                    )
                else:
                    livre = Livre(
                        titre=data["titre"],
                        auteur=data["auteur"],
                        ISBN=data["ISBN"]
                    )
                self.ajout_livre(livre)
            
            print(f" Chargement terminé depuis {fichier}")
        except FileNotFoundError:
            print(" Fichier JSON introuvable.")


    
    def supprimer_ISBN(self, ISBN):
        trouve = False
        for livre in self.liste_livres:
            if ISBN == livre.ISBN:
                self.liste_livres.remove(livre)
                trouve = True
                break
        if not trouve :
            print("Aucun livre trouvé avec ce ISBN.")





        
