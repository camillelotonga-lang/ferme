ments
 · PY
"""
evenements.py - Tirage et application des événements aléatoires (données JSON).
"""
import random
 
 
def gerer_evenement_aleatoire(etat):
    """Tire un événement dans etat['evenements'] et applique ses effets."""
    ev = random.choice(etat['evenements'])
    print("\n--- ÉVÉNEMENT DU JOUR ---")
    print(f" {ev['nom']} : {ev.get('description', '')}")
 
    etat['eau'] += ev.get('effet_eau', 0)
    etat['money'] = max(0, etat['money'] + ev.get('effet_argent', 0))
    etat['stocks']['flw'] += ev.get('effet_stock_fleurs', 0)
    retard = ev.get('effet_pousse_retard', 0)
    if retard:
        for c in etat['cultures_actives']:
            c['pousse'] += retard
 
