# Roadmap — KUZCOIN

| Phase | Objet | Vérification demandée | État initial |
| --- | --- | --- | --- |
| 0 | Dépôt, README, contrat, documentation | Fichiers visibles sur GitHub | En cours de publication |
| 1 | Environnement sur FHC2 | forge --version, forge build, forge test -vv | À faire |
| 2 | Wallets et ETH de test | Adresses publiques, chain ID 84532, soldes | À faire |
| 3 | Simulation du déploiement | Trace Forge sans diffusion et paramètres vérifiés | À faire |
| 4 | Déploiement Base Sepolia | Adresse de contrat + hash de transaction | À faire |
| 5 | Contrôles du contrat | name, symbol, decimals, totalSupply, treasury | À faire |
| 6 | Deux wallets de test | Envoi et retour de KUZ vérifiés sur explorer | À faire |
| 7 | Distribution gratuite manuelle | Journal des allocations et hash de chaque transfert | À faire |
| 8 | Étude d'une interface KUZAI.ORG | Spécifications, API, risques et autorisation | Optionnel |

## Conditions avant chaque phase

**Passage phase 1 → 2** --> compilation sans erreur et tests réussis, avec sorties terminal réelles.

**Passage phase 2 → 3** --> réseau RPC identifié comme Base Sepolia (84532), wallets distincts, ETH uniquement de test, sauvegarde sécurisée des accès.

**Passage phase 3 → 4** --> transaction simulée, trésorerie correcte, coûts gas compris, autorisation explicite de déploiement.

**Passage phase 4 → 5** --> hash et adresse vérifiables sur Base Sepolia Explorer.

**Passage phase 5 → 6** --> offre de 10 millions KUZ confirmée et créditée à la bonne trésorerie.

**Passage phase 6 → 7** --> transferts et soldes confirmés entre au moins deux wallets.

Le dépôt initial **ne réalise aucune transaction**. Ne pas déclarer une phase terminée sur la seule présence du code source.

## Livrables complémentaires éventuels

- Un registre CSV/SQLite des distributions.
- Un petit outil CLI pour les transferts avec un keystore chiffré.
- Une interface web sur KUZAI.ORG après revue de sécurité.
- Un tableau des frais estimés et des quotas de test ETH.

**THE KUZ NETWORK - KUSANAGI8200 - @2026**
