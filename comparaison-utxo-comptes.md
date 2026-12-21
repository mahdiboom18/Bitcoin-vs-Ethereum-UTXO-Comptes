# Comparaison : modèle UTXO (Bitcoin) et modèle de comptes (Ethereum)

## 1. Le modèle UTXO — Bitcoin

UTXO veut dire *Unspent Transaction Output* : une sortie de transaction
qui n'a pas encore été dépensée.

- Quand on reçoit des bitcoins, on reçoit en réalité une ou plusieurs UTXO.
- Le « solde » affiché par le portefeuille est la somme de toutes les UTXO
  que l'on contrôle.
- Pour payer, on dépense des UTXO entières. Si le montant est trop grand,
  la différence revient vers soi-même comme « monnaie » (change), sous forme
  d'une nouvelle UTXO.
- Exemple vu dans notre projet d'équipe (TestNet4, bloc 166119) :
  une entrée de 6 000 000 satoshis a donné une sortie de 9 999 satoshis
  et une monnaie de 5 989 925 satoshis, avec 76 satoshis de frais.

## 2. Le modèle de comptes — Ethereum

- Chaque adresse est un compte avec un solde en ether (ETH).
- Une transaction retire le montant du compte de l'expéditeur et l'ajoute
  au compte du destinataire, comme un virement bancaire.
- Il existe deux types de comptes : les comptes externes (contrôlés par
  une clé privée) et les comptes de contrats (contrôlés par du code).
- Chaque compte a aussi un compteur appelé *nonce*, qui évite qu'une même
  transaction soit rejouée deux fois.

## 3. Tableau de comparaison

| Critère | Bitcoin (UTXO) | Ethereum (comptes) |
| --- | --- | --- |
| Solde | Somme des UTXO non dépensées | Solde stocké dans le compte |
| Paiement | On dépense des UTXO entières + monnaie | On débite et on crédite des comptes |
| Vérification | Les UTXO peuvent être vérifiées en parallèle | Les transactions d'un même compte se suivent (nonce) |
| Confidentialité | Une nouvelle adresse par paiement est facile | Le compte réutilise la même adresse |
| Smart contracts | Limités (scripts simples) | Complets (comptes de contrats) |
| État du réseau | Liste des UTXO (UTXO set) | Soldes et données de tous les comptes |

## 4. Avantages et limites

**Modèle UTXO**
- Avantages : vérification en parallèle, meilleure confidentialité possible,
  pas de solde global à maintenir.
- Limites : gestion de la monnaie plus compliquée, smart contracts limités.

**Modèle de comptes**
- Avantages : simple à comprendre, adapté aux smart contracts et aux
  applications décentralisées.
- Limites : l'état global grandit avec tous les comptes, la confidentialité
  est plus faible car l'adresse est réutilisée.

## 5. Conclusion

Les deux modèles répondent à la même question — éviter la double dépense —
mais avec deux logiques différentes. Bitcoin raisonne en « pièces » (UTXO),
Ethereum raisonne en « comptes ». Pour un usage financier simple et robuste,
le modèle UTXO est efficace. Pour des applications programmables, le modèle
de comptes est plus flexible.
