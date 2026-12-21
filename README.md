# Bitcoin vs Ethereum : modèle UTXO et modèle de comptes

Master d'Excellence Fintech — Module Blockchain (A. Elbasri)
Université Cadi Ayyad, FSJES Marrakech
Année universitaire : 2026-2027

Projet individuel — TP3 (GitHub et projets blockchain), partie 1

## Question

Comment Bitcoin et Ethereum enregistrent-ils les soldes et les transactions,
et quelles sont les différences entre le modèle UTXO de Bitcoin et le modèle
de comptes d'Ethereum ?

## Méthode

- Lecture de la documentation officielle de Bitcoin et d'Ethereum.
- Comparaison des deux modèles : fonctionnement, avantages et limites.
- Petit script Python qui calcule les frais d'une transaction Bitcoin
  à partir de sa taille virtuelle (vsize) et du taux de frais (sat/vB).

## Résultat

Le tableau de comparaison complet est dans le fichier
`comparaison-utxo-comptes.md`. En résumé :

- Bitcoin utilise le modèle UTXO : il n'y a pas de « solde » stocké, seulement
  des sorties de transactions non dépensées que le portefeuille additionne.
- Ethereum utilise le modèle de comptes : chaque compte a un solde, mis à jour
  à chaque transaction, comme un compte bancaire.
- Le modèle UTXO facilite la vérification en parallèle et la confidentialité.
  Le modèle de comptes est plus simple pour les contrats intelligents
  (smart contracts).

Le script `calculateur-frais.py` donne un exemple chiffré : pour une
transaction de 141 vB à 2 sat/vB, les frais sont de 282 satoshis.

## Sources

- Satoshi Nakamoto (2008), *Bitcoin: A Peer-to-Peer Electronic Cash System*.
- Documentation Bitcoin Developer (developer.bitcoin.org).
- Documentation Ethereum (ethereum.org, section « Accounts » et
  « Transactions »).
- mempool.space (explorateur Bitcoin).

## Auteur

El Mehdi Hassani Elmkhayer — Master d'Excellence Fintech, Université Cadi Ayyad.
GitHub : @mahdiboom18

## Outils utilisés

- GitHub et GitHub Desktop
- Markdown
- Python 3
- Outils d'intelligence artificielle générative pour l'aide à la rédaction
  et à la structuration, avec relecture et validation par l'auteur.


Dernière mise à jour : 21 décembre 2026.
