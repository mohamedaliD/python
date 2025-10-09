import json
import csv
import os
from src import models
from src.exception import ErreurBibliotheque

class GestionnaireFichiers(models.Bibliotheque):
    def exporter_csv(self, fichier="output.csv"):
        livres = []
        for livre in self.liste_livres:
            livres.append({
                "titre": livre.titre,
                "auteur": livre.auteur,
                "isbn": livre.isbn,  # <--- correction ici
                "taille": livre.taille_fichier if isinstance(livre, models.LivreNumerique) else ""
            })
        try:
            with open(fichier, 'w', newline="", encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=["titre", "auteur", "isbn", "taille"])
                writer.writeheader()
                writer.writerows(livres)
        except PermissionError:
            raise
        except Exception as e:
            raise ErreurBibliotheque(f"Erreur lors de l'export CSV: {e}", code_erreur=1003)

    def sauvegarder_json(self, fichier="data.json"):
        livres = []
        for livre in self.liste_livres:
            data = {
                "titre": livre.titre,
                "auteur": livre.auteur,
                "isbn": livre.isbn,  # <--- correction ici
                "type": "LivreNumerique" if isinstance(livre, models.LivreNumerique) else "Livre"
            }
            if isinstance(livre, models.LivreNumerique):
                data["taille_fichier"] = livre.taille_fichier
                data["annee_publication"] = livre.annee_publication
            livres.append(data)
        try:
            with open(fichier, 'w', encoding="utf-8") as f:
                json.dump(livres, f, indent=2, ensure_ascii=False)
        except Exception as e:
            raise ErreurBibliotheque(f"Erreur lors de la sauvegarde JSON: {e}", code_erreur=1004)

    def charger_json(self, fichier="data.json"):
        try:
            with open(fichier, 'r', encoding="utf-8") as f:
                livres_data = json.load(f)
        except FileNotFoundError:
            raise ErreurBibliotheque("Le fichier n'existe pas", code_erreur=1001)
        except json.JSONDecodeError:
            raise ErreurBibliotheque("Fichier JSON invalide", code_erreur=1005)

        self.liste_livres = []

        for data in livres_data:
            # Vérification de la structure
            if not all(k in data for k in ("titre", "auteur", "isbn", "type")):
                continue  # Ignore les entrées invalides

            if data["type"] == "LivreNumerique":
                livre = models.LivreNumerique(
                    data["titre"],
                    data["auteur"],
                    data["isbn"],  # <--- correction ici
                    data["taille_fichier"],
                    data["annee_publication"]
                )
            else:
                livre = models.Livre(
                    data["titre"],
                    data["auteur"],
                    data["isbn"]  # <--- correction ici
                )
            self.ajout_livre(livre)
