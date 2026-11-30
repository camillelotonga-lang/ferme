"""
donnees.py - Chargement des donnees externes au format JSON sans le module os.
"""
import json

def charger_json(chemin_fichier):
    """
    Charge un fichier JSON sans utiliser os.path.exists.
    Retourne les donnees si le fichier existe et est valide, sinon None.
    """
    try:
        with open(chemin_fichier, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return None
    except Exception as e:
        print(f"[Avertissement] Erreur de lecture de {chemin_fichier} : {e}")
        return None

def charger_batiments():
    data = charger_json("data/batiments.json")
    if data is None:
        return {
            "grange": {"cout_etape": 5, "etapes_max": 3, "bonus_eau": 2, "frequence_tours": 2},
            "puits": {"cout_construction": 20, "tour_deblocage": 8, "eau_puisee": 1}
        }
    return data

def charger_evenements():
    data = charger_json("data/evenements.json")
    if data is None:
        return [
            {"id": 1, "nom": "Pluie battante", "effet_eau": 1, "effet_argent": 0, "description": "+1 eau"},
            {"id": 2, "nom": "Marchand généreux", "effet_eau": 0, "effet_argent": 5, "description": "+5 €"},
            {"id": 3, "nom": "Sécheresse", "effet_eau": 0, "effet_argent": 0, "effet_pousse": 1, "description": "+1 tour de pousse"},
            {"id": 4, "nom": "Bouquet surprise", "effet_stock_fleurs": 3, "description": "+3 fleurs"},
            {"id": 5, "nom": "Voleur", "effet_argent": -5, "description": "-5 €"},
            {"id": 6, "nom": "Journée calme", "description": "Rien ne se passe"}
        ]
    return data
