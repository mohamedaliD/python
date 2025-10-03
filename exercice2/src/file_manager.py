import models
import json
import csv
import exception

class file_manager(models.Bibliotheque):
    def exporter_csv(self, fichier="output.csv"):
        livres = []
        for livre in self.liste_livres:
            data = {
                "titre": livre.titre,
                "auteur": livre.auteur,
                "ISBN": livre.ISBN,
                "taille": livre.taille_fichier if isinstance(livre, models.LivreNumerique) else ""
            }
            livres.append(data)
    
        with open(fichier, 'w', newline="", encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=["titre", "auteur", "ISBN", "taille"])
            writer.writeheader()
            writer.writerows(livres)
        print(f" Export terminé dans {fichier}")

    def sauvegarder_json(self, fichier="data.json"):
        livres = []
        for livre in self.liste_livres:
            data = {
                "titre": livre.titre,
                "auteur": livre.auteur,
                "ISBN": livre.ISBN,
                "type": "LivreNumerique" if isinstance(livre, models.LivreNumerique) else "Livre"
            }
            if isinstance(livre, models.LivreNumerique):
                data["taille_fichier"] = livre.taille_fichier
            livres.append(data)
        
        with open(fichier, 'w', encoding="utf-8") as f:
            json.dump(livres, f, indent=2, ensure_ascii=False)
        print(f" Sauvegarde terminée dans {fichier}")

    def charger_json(self, fichier="data.json"):
        try:
            with open(fichier, 'r', encoding="utf-8") as f:
                livres_data = json.load(f)
            
            self.liste_livres = [] 
            
            for data in livres_data:
                if data["type"] == "LivreNumerique":
                    livre = models.LivreNumerique(
                        data["titre"], 
                        data["auteur"], 
                        data["ISBN"], 
                        data.get("taille_fichier", 0)
                    )
                else:
                    livre = models.Livre(
                        data["titre"], 
                        data["auteur"], 
                        data["ISBN"]
                    )
                self.ajout_livre(livre)
            
            print(f" Chargement terminé depuis {fichier}")
        except FileNotFoundError:
            raise exception.ErreurBibliotheque("Le fichier n esxiste pas",code_error = 1001)
