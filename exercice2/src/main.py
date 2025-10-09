import models
from src import file_manager
from src import exception

biblio = file_manager.GestionnaireFichiers("Municipale")

l1 = models.Livre("Python débutant", "A. Programmer", "123-456")
l2 = models.LivreNumerique("IA avancée", "B. Programmer", "789-456", 2056, 2025)

biblio.ajout_livre(l1)
biblio.ajout_livre(l2)

biblio.recherche_titre("python débutant")

biblio.exporter_csv()
biblio.sauvegarder_json()

nouvelle_biblio = file_manager.GestionnaireFichiers("Nouvelle")
nouvelle_biblio.charger_json()
print(nouvelle_biblio)

try:
    raise exception.ErreurBibliotheque("Livre n'existe pas", 404)
except exception.ErreurBibliotheque as e:
    print(e)
