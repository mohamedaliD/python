import pytest
from src.models import Bibliotheque, Livre

@pytest.fixture
def bibliotheque_vide():
    return Bibliotheque("bibliotheque_test")

@pytest.fixture
def livre_simple():
    return Livre("Le Petit Prince", "Antoine de Saint-Exupéry", "111-888")


@pytest.fixture
def bibliotheque_pleine(bibliotheque_vide, livre_simple):
    bibliotheque_vide.ajout_livre(livre_simple)
    return bibliotheque_vide