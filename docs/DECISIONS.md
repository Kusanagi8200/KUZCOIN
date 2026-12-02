# KUZCOIN — Décisions initiales

## Origine

Cadrage issu de la discussion du **23 novembre 2026** sur la création de Kuzai Coin, complété lors de l'initialisation du dépôt le **2 décembre 2026**.

## Décisions validées pour la phase d'essai

1. Créer un jeton de laboratoire appelé **KUZAI Coin**, symbole de travail **KUZ**.
2. Prévoir une quantité de **10 000 000 KUZ**, créée en une seule fois.
3. Distribuer les KUZ **gratuitement et sans contrepartie financière**.
4. Permettre les transferts entre wallets via les adresses publiques EVM.
5. Commencer sur **Base Sepolia**, sans créer de blockchain indépendante ni héberger un nœud.
6. Financer les transactions avec de l'**ETH Base Sepolia de test**.
7. Étudier l'envoi d'un peu d'ETH de test aux bénéficiaires pour leur permettre de retransférer les KUZ.
8. Envisager ultérieurement un formulaire de demande et une distribution depuis **KUZAI.ORG**.
9. Utiliser **FHC2** pour développer et tester. Le **VPS** n'est pas nécessaire au fonctionnement du token et reste réservé à une future application.

## Clarifications techniques adoptées dans la première implémentation

- ERC-20, 18 décimales, contrat OpenZeppelin simple.
- Offre intégrale affectée à une **adresse de trésorerie fournie lors du déploiement**.
- Aucune fonction publique de création supplémentaire de jetons.
- Pas de taxation, de mécanisme de vente, d'upgradeabilité ou de contrat de distribution automatique à ce stade.
- Séparation entre **wallet déployeur** (paie le gas initial) et **wallet de trésorerie** (conserve les KUZ).
- Déploiement Solidity limité par le script à la chaîne ID **84532**.

Ces clarifications sont des choix d'implémentation pour lancer un prototype minimal. Elles ne constituent ni un déploiement effectué ni une preuve de compilation.

## Questions laissées ouvertes

- Taille de chaque allocation gratuite, limite par personne et prévention des demandes multiples.
- Méthode de contact des participants et traitement des adresses publiques.
- Montant éventuel d'ETH de test distribué avec les KUZ et limites des faucets.
- Technologie et périmètre d'une future interface KUZAI.ORG.
- Politique éventuelle de publication des transactions de distribution.

**THE KUZ NETWORK - KUSANAGI8200 - @2026**
