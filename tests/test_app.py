import pytest
from app import app, addition, division


def test_addition():
    assert addition(2, 3) == 5


def test_division():
    assert division(10, 2) == 5


def test_division_par_zero():
    with pytest.raises(ValueError):
        division(1, 0)


def test_accueil():
    client = app.test_client()
    assert client.get("/").status_code == 200


def test_route_add():
    client = app.test_client()
    assert client.get("/add/4/6").get_json() == {"resultat": 10}


def test_route_version():
    client = app.test_client()
    assert client.get("/version").get_json() == {"version": "2.0"}


from app import statistiques_demo


def test_statistiques_demo():
    assert statistiques_demo([3, 1, 5]) == {"min": 1, "max": 5, "somme": 9, "moyenne": 3.0}


def test_statistiques_demo_vide():
    assert statistiques_demo([]) is None


from app import statistiques_demo


def test_statistiques_demo():
    assert statistiques_demo([3, 1, 5]) == {"min": 1, "max": 5, "somme": 9, "moyenne": 3.0}


def test_statistiques_demo_vide():
    assert statistiques_demo([]) is None
