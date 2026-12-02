# Installation, tests et déploiement — FHC2

Ce guide sépare volontairement les opérations locales réversibles des transactions irréversibles sur Base Sepolia. **Aucun déploiement n'est réalisé par la seule installation.**

## Étape 1 — Vérifier l'environnement Linux

Machine cible envisagée --> **FHC2**. Ne pas exécuter les commandes sur le VPS pour ce jalon.

~~~bash
git --version
curl --version
forge --version
cast --version
~~~

Si Forge et Cast sont absents, installer Foundry depuis la source officielle, après vérification du script d'installation en usage interne.

~~~bash
curl -L https://foundry.paradigm.xyz -o /tmp/foundryup-install.sh
less /tmp/foundryup-install.sh
bash /tmp/foundryup-install.sh
~~~

Selon le shell et les instructions de l'installateur, recharger son environnement, puis exécuter **foundryup**. Vérifier ensuite **forge --version** et **cast --version**. Les binaires Foundry sont généralement installés pour l'utilisateur courant.

## Étape 2 — Récupérer les sources

~~~bash
git clone https://github.com/Kusanagi8200/KUZCOIN.git
cd KUZCOIN
git status --short
~~~

Avant toute édition d'un fichier existant, créer une sauvegarde horodatée. Les commandes du dépôt ne modifient pas de configuration de service système.

## Étape 3 — Installer les dépendances épinglées

~~~bash
forge install --no-git foundry-rs/forge-std@v1.9.7 OpenZeppelin/openzeppelin-contracts@v5.4.0
~~~

Les bibliothèques sont installées localement sous **lib/**. Ce dossier est ignoré dans Git. La commande exige un accès à GitHub.

## Étape 4 — Compiler et tester

~~~bash
forge build
forge test -vv
forge fmt --check
~~~

Vérifier les résultats réels, ne pas déduire une réussite du seul contenu du dépôt.

## Étape 5 — Valider le réseau Base Sepolia

~~~bash
cast chain-id --rpc-url https://sepolia.base.org
~~~

Résultat attendu --> **84532**. Ne pas poursuivre si un autre chain ID est retourné. Le RPC public est soumis à des limitations de débit.

## Étape 6 — Préparer les deux wallets de test

Prévoir deux adresses publiques --> un **déployeur** et une **trésorerie**. Les deux peuvent être des wallets EVM existants **strictement réservés au testnet**. Pour importer un compte dans le keystore chiffré Foundry, la commande suivante demande la clé en mode interactif puis un mot de passe de chiffrement, sans mettre la clé dans la ligne de commande.

~~~bash
cast wallet import kuzcoin-deployer --interactive
~~~

Pour la trésorerie, on peut utiliser un wallet externe avec signature native, ou importer un second wallet de test de la même façon.

~~~bash
cast wallet import kuzcoin-treasury --interactive
~~~

Ne jamais publier les éléments secrets saisis. Ne pas réutiliser des clés associées à des fonds réels. Conserver les sauvegardes des wallets hors du dépôt.

## Étape 7 — Obtenir de l'ETH de test

Utiliser un faucet adapté à **Base Sepolia**, en vérifiant qu'il fournit bien de l'ETH sur le **chain ID 84532**. Les limites et conditions des faucets changent. La trésorerie devra aussi disposer d'ETH de test pour envoyer les KUZ, et les bénéficiaires en auront besoin s'ils veulent effectuer des transferts.

Pour consulter un solde d'adresse publique -->

~~~bash
cast balance <PUBLIC_DEPLOYER_ADDRESS> --rpc-url https://sepolia.base.org
~~~

## Étape 8 — Simuler le déploiement (sans --broadcast)

Configurer **l'adresse publique** de trésorerie (pas une clé) dans le shell.

~~~bash
export KUZ_TREASURY_ADDRESS=<PUBLIC_TREASURY_ADDRESS>
forge script script/DeployKuzCoin.s.sol:DeployKuzCoin --rpc-url base_sepolia
~~~

Le script refuse toute chaîne dont l'ID n'est pas **84532**. Vérifier la simulation et l'adresse de trésorerie avant toute diffusion.

## Étape 9 — Déployer seulement après autorisation

Opération on-chain --> nécessite un wallet déployeur alimenté en ETH de test, une simulation réussie et un accord explicite.

~~~bash
forge script script/DeployKuzCoin.s.sol:DeployKuzCoin --rpc-url base_sepolia --account kuzcoin-deployer --broadcast
~~~

L'outil doit demander le mot de passe du keystore au besoin. Récupérer l'adresse du contrat et le hash du déploiement à partir des résultats réels. Ne jamais inventer ces valeurs.

## Étape 10 — Contrôler le contrat publié

~~~bash
cast call <TOKEN_ADDRESS> "name()(string)" --rpc-url https://sepolia.base.org
cast call <TOKEN_ADDRESS> "symbol()(string)" --rpc-url https://sepolia.base.org
cast call <TOKEN_ADDRESS> "totalSupply()(uint256)" --rpc-url https://sepolia.base.org
cast call <TOKEN_ADDRESS> "balanceOf(address)(uint256)" <PUBLIC_TREASURY_ADDRESS> --rpc-url https://sepolia.base.org
~~~

L'offre brute attendue est de **10000000000000000000000000** unités. Confirmer les transactions sur [Base Sepolia Explorer](https://sepolia.basescan.org). Les distributions de test sont décrites dans [DISTRIBUTION.md](DISTRIBUTION.md).

## En cas d'échec

Conserver le texte exact du message et arrêter la procédure au premier échec. Ne pas exécuter à nouveau une commande de déploiement ou de transfert sans vérifier si une transaction a déjà été diffusée.

**THE KUZ NETWORK - KUSANAGI8200 - @2026**
