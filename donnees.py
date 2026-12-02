"""
donnees.py - Chargement des donnees externes au format JSON (sans os, sans try/except).
Le fichier est cherché dans data/ puis dans le dossier courant.
"""
import json
import glob


def charger_json(chemin_fichier):
    """Retourne le contenu JSON, ou None si le fichier n'existe pas."""
    if len(glob.glob(chemin_fichier)) == 0:
        return None
    with open(chemin_fichier, "r", encoding="utf-8") as f:
        return json.load(f)


def _charger_avec_repli(nom):
    data = charger_json("data/" + nom)
    if data is None:
        data = charger_json(nom)
    return data


def charger_batiments():
    data = _charger_avec_repli("batiments.json")
    if data is None:
        return {
            "grange": {"etapes_max": 3, "cout_etape": 5, "niveau_max": 4, "delai_niveau": 5,
                       "cout_niveau": 10, "niveau_animaux": 4, "frequence_tours": 2,
                       "oeufs": 2, "laits": 2},
            "puits": {"cout_construction": 20, "tour_deblocage": 8, "eau_puisee_par_action": 1,
                      "symbole_carte": "W"},
            "ferme": {"tour_premiere_extension": 10, "intervalle_tours": 10, "cout_extension": 40}
        }
    return data


def charger_evenements():
    data = _charger_avec_repli("evenements.json")
    if data is None:
        return [
            {"id": 1, "nom": "Pluie battante", "effet_eau": 1, "description": "Une forte pluie arrose la région (+1 eau)."},
            {"id": 2, "nom": "Marchand généreux", "effet_argent": 5, "description": "Un marchand vous donne 5€."},
            {"id": 3, "nom": "Sécheresse", "effet_pousse_retard": 1, "description": "La pousse prend 1 tour de retard."},
            {"id": 4, "nom": "Bouquet surprise", "effet_stock_fleurs": 3, "description": "+3 fleurs découvertes."},
            {"id": 5, "nom": "Voleur", "effet_argent": -5, "description": "Un voleur vous dérobe 5€."},
            {"id": 6, "nom": "Journée calme", "description": "Rien de particulier."}
        ]
    return data
"""
donnees.py - Chargement des donnees externes au format JSON (sans os, sans try/except).
Le fichier est cherché dans data/ puis dans le dossier courant.
"""
import json
import glob


def charger_json(chemin_fichier):
    """Retourne le contenu JSON, ou None si le fichier n'existe pas."""
    if len(glob.glob(chemin_fichier)) == 0:
        return None
    with open(chemin_fichier, "r", encoding="utf-8") as f:
        return json.load(f)


def _charger_avec_repli(nom):
    data = charger_json("data/" + nom)
    if data is None:
        data = charger_json(nom)
    return data


def charger_batiments():
    data = _charger_avec_repli("batiments.json")
    if data is None:
        return {
            "grange": {"etapes_max": 3, "cout_etape": 5, "niveau_max": 4, "delai_niveau": 5,
                       "cout_niveau": 10, "niveau_animaux": 4, "frequence_tours": 2,
                       "oeufs": 2, "laits": 2},
            "puits": {"cout_construction": 20, "tour_deblocage": 8, "eau_puisee_par_action": 1,
                      "symbole_carte": "W"},
            "ferme": {"tour_premiere_extension": 10, "intervalle_tours": 10, "cout_extension": 40}
        }
    return data


def charger_evenements():
    data = _charger_avec_repli("evenements.json")
    if data is None:
        return [
            {"id": 1, "nom": "Pluie battante", "effet_eau": 1, "description": "Une forte pluie arrose la région (+1 eau)."},
            {"id": 2, "nom": "Marchand généreux", "effet_argent": 5, "description": "Un marchand vous donne 5€."},
            {"id": 3, "nom": "Sécheresse", "effet_pousse_retard": 1, "description": "La pousse prend 1 tour de retard."},
            {"id": 4, "nom": "Bouquet surprise", "effet_stock_fleurs": 3, "description": "+3 fleurs découvertes."},
            {"id": 5, "nom": "Voleur", "effet_argent": -5, "description": "Un voleur vous dérobe 5€."},
            {"id": 6, "nom": "Journée calme", "description": "Rien de particulier."}
        ]
    return data
