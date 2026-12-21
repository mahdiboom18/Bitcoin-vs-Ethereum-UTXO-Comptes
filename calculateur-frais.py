"""
Calculateur de frais d'une transaction Bitcoin.

Les frais d'une transaction Bitcoin se calculent ainsi :
    frais (satoshis) = taille virtuelle (vB) x taux de frais (sat/vB)

Exemple reel vu dans le projet d'equipe (TestNet4, bloc 166119) :
la transaction 18c71861... a paye 76 satoshis de frais,
soit environ 0,5 sat/vB.
"""


def frais_btc(vsize_vb, taux_sat_vb):
    """Retourne les frais en satoshis."""
    return vsize_vb * taux_sat_vb


def afficher(vsize_vb, taux_sat_vb):
    frais = frais_btc(vsize_vb, taux_sat_vb)
    print(f"Taille virtuelle : {vsize_vb} vB")
    print(f"Taux de frais     : {taux_sat_vb} sat/vB")
    print(f"Frais             : {frais:.0f} satoshis "
          f"({frais / 100_000_000:.8f} BTC)")
    print()


if __name__ == "__main__":
    print("=== Exemple 1 : transaction simple (1 entree, 2 sorties) ===")
    afficher(141, 2)

    print("=== Exemple 2 : taux eleve (reseau charge) ===")
    afficher(141, 20)

    print("=== Exemple 3 : transaction TestNet4 du projet d'equipe ===")
    # 76 satoshis de frais pour environ 152 vB -> 0,5 sat/vB
    afficher(152, 0.5)
