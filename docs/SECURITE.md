# Sécurité du prototype KUZCOIN

## Périmètre

Projet de test, non audité. Aucune utilisation financière, vente ou connexion avec une application manipulant des fonds réels n'est recommandée.

## Règles à respecter

- Wallets **dédiés au testnet**, sans fonds réels et sans réutilisation de clés de production.
- Ne jamais publier dans GitHub une clé privée, une phrase mnémonique, un secret RPC ou un mot de passe.
- Conserver les clés dans un **keystore chiffré local** ou un dispositif de signature dédié.
- Ne pas placer le répertoire de keystore dans la racine web Apache.
- Ne pas demander aux participants leurs secrets. Une **adresse publique** suffit pour leur transférer des KUZ.
- Vérifier le **chain ID 84532** avant de signer et utiliser uniquement le réseau Base Sepolia prévu.
- Distinguer wallet déployeur et wallet de trésorerie, si possible avec accès séparés.
- Comparer soigneusement les adresses destinataires, quantités, frais et hashes avant chaque transaction.
- Réduire les allocations d'ETH de test à des montants nécessaires. Les faucets peuvent être limités.
- Les comptes de test Anvil sont publics et **ne doivent jamais** détenir de fonds réels.

## Design du contrat

Le contrat initial utilise l'implémentation ERC-20 d'OpenZeppelin.

- Une seule émission lors de la création.
- Aucune fonction publique de mint.
- Aucun rôle administrateur, mécanisme de pause ou proxy.
- Aucun mécanisme de taxe.
- Aucun compte ne peut récupérer arbitrairement les KUZ d'un autre wallet via une fonction privilégiée.

**Attention** --> les autorisations standard ERC-20 (approve/transferFrom) permettent des transferts autorisés par un titulaire. Ne jamais approuver une adresse inconnue.

## Avant toute diffusion de transaction

1. Exécuter forge build et forge test.
2. Vérifier la connexion RPC avec cast chain-id.
3. Vérifier l'adresse publique de trésorerie.
4. Simuler le script sans --broadcast.
5. Inspecter le coût gas et le solde du déployeur.
6. Obtenir l'autorisation de procéder au déploiement.

Le dépôt peut contenir un script de déploiement sans avoir déployé un contrat.

**THE KUZ NETWORK - KUSANAGI8200 - @2026**
