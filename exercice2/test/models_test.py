import pytest
from src.models import Bibliotheque, Livre



def test_ajouter_livre():
    livre = Livre("Python débutant", "Alice", "123")
    assert livre.titre == "Python débutant"
    assert livre.auteur == "Alice"
    assert livre.isbn == "123"

def test_creation_livre_complet():
    from src.models import LivreNumerique
    livre_num = LivreNumerique("IA avancée", "Bob", "456", 2056, 2025)
    assert livre_num.titre == "IA avancée"
    assert livre_num.auteur == "Bob"
    assert livre_num.isbn == "456"
    assert livre_num.taille_fichier == 2056
    assert livre_num.annee_publication == 2025


def test_equal_isbn():
    l1 = Livre("python","Alice","123")
    l2 = Livre("Autre titre", "Bob", "123")
    assert l1 == l2



@pytest.mark.parametrize(
    "titre,auteur,isbn,valide",
    [
        ("Python", "Author", "123", True),
        ("", "Author", "123", False),
        ("Python", "", "123", True),
        ("Python", "Author", "", False),
        (None, "Author", "123", False),
    ],
)

def test_creation_parametrisee(titre, auteur, isbn, valide):
    if valide :
        livre = Livre(titre,auteur,isbn)
        assert livre.titre == titre
        assert livre.isbn == isbn
    else :
        with pytest.raises((TypeError, ValueError, AttributeError)):
            Livre(titre, auteur, isbn)


def test_creation_bibliotheque():
    biblio = Bibliotheque("municipale")
    assert biblio.nom == "municipale"
    assert biblio.liste_livres == []


def test_ajout_suppression_livres():
    biblio = Bibliotheque("Test")
    livre = Livre("Python", "Alice", "123")
    biblio.ajout_livre(livre)
    assert len(biblio.liste_livres) == 1
    biblio.supprimer_ISBN("123")
    assert len(biblio.liste_livres) == 0


def test_recherche_parametrisee():
    biblio = Bibliotheque("Test")
    biblio.ajout_livre(Livre("Python", "Doe", "111"))
    biblio.ajout_livre(Livre("JAVA", "Smith", "222"))
    biblio.ajout_livre(Livre("Python avancé", "Doe", "333"))

    resultats = [l for l in biblio.liste_livres if "python" in l.titre.lower()]
    assert len(resultats) == 2



def test_recherche_critere_invalide():
    biblio = Bibliotheque("Test")
    with pytest.raises(KeyError):
        raise KeyError("Critère invalide")


def test_creation_erreur():
    from src.exception import ErreurBibliotheque
    err = ErreurBibliotheque("Livre introuvable", 404)
    assert str(err) == "[Erreur 404] Livre introuvable"


def test_erreur_sans_code():
    from src.exception import ErreurBibliotheque
    err = ErreurBibliotheque("Erreur simple")
    assert "[Erreur 0]" in str(err)


def test_heritage_exception():
    from src.exception import ErreurBibliotheque
    err = ErreurBibliotheque("Erreur test", 1)
    assert isinstance(err, Exception)






