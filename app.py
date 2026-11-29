from flask import Flask

app = Flask(__name__)


def addition(a, b):
    return a + b


def division(a, b):
    if b == 0:
        raise ValueError("Division par zéro impossible")
    return a / b


@app.route("/")
def accueil():
    return "Bonjour depuis ma pipeline automatisée !"


@app.route("/add/<int:a>/<int:b>")
def add(a, b):
    return {"resultat": addition(a, b)}


@app.route("/version")
def version():
    return {"version": "2.0"}


if __name__ == "__main__":  # pragma: no cover
    app.run(port=8080)




def traitement_demo(valeurs):
    resultat = []
    for valeur in valeurs:
        if valeur > 0:
            resultat.append(valeur * 2)
        elif valeur < 0:
            resultat.append(-valeur)
        else:
            resultat.append(0)
    return resultat


def statistiques_demo(valeurs):
    if not valeurs:
        return None
    minimum = valeurs[0]
    maximum = valeurs[0]
    somme = 0
    for valeur in valeurs:
        somme += valeur
        if valeur < minimum:
            minimum = valeur
        if valeur > maximum:
            maximum = valeur
    moyenne = somme / len(valeurs)
    return {"min": minimum, "max": maximum, "somme": somme, "moyenne": moyenne}
