import pytest
import json
import tempfile
import os
from src.models import Livre  # ✅ Ajout important


def test_sauvegarde_chargement_cycle():
    """Test cycle complet sauvegarde/chargement"""
    from src.file_manager import GestionnaireFichiers

    biblio = GestionnaireFichiers("TestBiblio")
    l1 = Livre("Python", "Alice", "123")
    l2 = Livre("Java", "Bob", "456")
    biblio.ajout_livre(l1)
    biblio.ajout_livre(l2)

    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        fichier_json = tmp.name

    biblio.sauvegarder_json(fichier_json)

    nouvelle_biblio = GestionnaireFichiers("Nouvelle")
    nouvelle_biblio.charger_json(fichier_json)

    assert len(nouvelle_biblio.liste_livres) == 2
    assert nouvelle_biblio.liste_livres[0].isbn == "123"
    assert nouvelle_biblio.liste_livres[1].isbn == "456"


    os.remove(fichier_json)


def test_sauvegarde_repertoire_inexistant():
    from src.file_manager import GestionnaireFichiers, ErreurBibliotheque
    biblio = GestionnaireFichiers("TestBiblio")
    l = Livre("Python", "Alice", "123")
    biblio.ajout_livre(l)

    chemin = "/repertoire/inexistant/data.json"
    with pytest.raises(ErreurBibliotheque):
        biblio.sauvegarder_json(chemin)


def test_chargement_fichier_inexistant():
    from src.file_manager import GestionnaireFichiers, ErreurBibliotheque
    biblio = GestionnaireFichiers("TestBiblio")

    with pytest.raises(ErreurBibliotheque):
        biblio.charger_json("fichier_inexistant.json")


def test_chargement_fichier_invalide():
    from src.file_manager import GestionnaireFichiers

    biblio = GestionnaireFichiers("TestBiblio")

    with tempfile.NamedTemporaryFile(mode="w+", delete=False) as tmp:
        tmp.write("Ceci n'est pas du JSON valide")
        fichier = tmp.name

    with pytest.raises(json.JSONDecodeError):
        biblio.charger_json(fichier)

    os.remove(fichier)


def test_chargement_fichier_structure_invalide():
    from src.file_manager import GestionnaireFichiers
    biblio = GestionnaireFichiers("TestBiblio")

    data_invalide = [{"nom": "Python"}]
    with tempfile.NamedTemporaryFile(mode="w+", delete=False) as tmp:
        json.dump(data_invalide, tmp)
        fichier = tmp.name

    biblio.charger_json(fichier)

    assert len(biblio.liste_livres) == 0

    os.remove(fichier)


def test_export_csv_complet():
    from src.file_manager import GestionnaireFichiers
    biblio = GestionnaireFichiers("TestBiblio")
    l1 = Livre("Python", "Alice", "123")
    l2 = Livre("Java", "Bob", "456")
    biblio.ajout_livre(l1)
    biblio.ajout_livre(l2)

    with tempfile.NamedTemporaryFile(delete=False, suffix=".csv") as tmp:
        fichier_csv = tmp.name

    biblio.exporter_csv(fichier_csv)

    with open(fichier_csv, "r", encoding="utf-8") as f:
        contenu = f.read()
        assert "Python" in contenu
        assert "Java" in contenu

    os.remove(fichier_csv)


def test_export_csv_erreur_permission():
    from src.file_manager import GestionnaireFichiers
    import stat

    biblio = GestionnaireFichiers("TestBiblio")
    l = Livre("Python", "Alice", "123")
    biblio.ajout_livre(l)

    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        fichier_csv = tmp.name

    os.chmod(fichier_csv, stat.S_IREAD)

    with pytest.raises(PermissionError):
        biblio.exporter_csv(fichier_csv)

    os.chmod(fichier_csv, stat.S_IWRITE)
    os.remove(fichier_csv)
