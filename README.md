# KUZCOIN — KUZAI Coin

**THE KUZ NETWORK — BUILD LOCAL. KEEP CONTROL. OWN THE STACK.**

Projet open source de laboratoire pour créer et transférer un jeton **ERC-20 de test** sur **Base Sepolia**. Objectif --> expérimenter la création, les wallets, les transactions, la distribution et l'intégration future à KUZAI.ORG.

> **Statut au 2 décembre 2026** --> code initial et documentation publiés. Contrat NON déployé. Aucun jeton distribué. Les tests sur FHC2 restent à exécuter.

## Spécifications retenues

| Propriété | Valeur |
| --- | --- |
| Nom | KUZAI Coin |
| Symbole | KUZ |
| Standard | ERC-20 |
| Offre initiale fixe | 10 000 000 KUZ |
| Décimales | 18 |
| Émission | En une seule fois dans le constructeur |
| Attribution initiale | Wallet de trésorerie choisi au déploiement |
| Réseau | Base Sepolia (réseau de test) |
| Chain ID | 84532 |
| RPC HTTP | https://sepolia.base.org |
| Explorer | https://sepolia.basescan.org |
| Frais de transactions | ETH de test, payés par l'émetteur de chaque transaction |
| Distribution | Gratuite, sans contrepartie financière |

Les jetons **KUZ de test n'ont aucune valeur monétaire garantie**, ne sont pas un placement et ne peuvent pas être échangés contre de l'ETH réel via ce projet. Le code est volontairement minimal --> pas de taxe, pas de vente, pas de fonction publique de création de tokens, pas de proxy et pas de privilège administrateur dans le contrat.

## Organisation

| Chemin | Fonction |
| --- | --- |
| src/KuzCoin.sol | Contrat Solidity ERC-20 à offre fixe |
| test/KuzCoin.t.sol | Tests unitaires et fuzzing |
| script/DeployKuzCoin.s.sol | Déploiement limité à Base Sepolia |
| foundry.toml | Configuration Foundry |
| remappings.txt | Chemins des dépendances |
| docs/INSTALLATION.md | Installation sur Linux/FHC2, tests, déploiement |
| docs/ARCHITECTURE.md | Architecture et rôle du VPS |
| docs/DISTRIBUTION.md | Processus de transferts et financement en ETH de test |
| docs/SECURITE.md | Précautions sur les wallets, clés et déploiement |
| docs/ROADMAP.md | Phases et validations attendues |
| docs/DECISIONS.md | Cadrage issu de la discussion du 23 novembre 2026 |
| .github/workflows/ci.yml | Compilation et tests automatisés GitHub Actions |

## Démarrage local

Prérequis --> **git** et **Foundry** installé sur le poste de développement (FHC2 envisagé). Aucune opération ci-dessous ne publie de contrat ou ne dépense d'ETH.

~~~bash
git clone https://github.com/Kusanagi8200/KUZCOIN.git
cd KUZCOIN
forge install --no-git foundry-rs/forge-std@v1.9.7 OpenZeppelin/openzeppelin-contracts@v5.4.0
forge build
forge test -vv
~~~

Les dépendances sont figées sur des tags identifiés pour l'initialisation. Pour installer Foundry, vérifier le réseau, configurer un wallet chiffré, simuler puis diffuser un déploiement --> [guide complet](docs/INSTALLATION.md).

## Plan de réalisation

1. **Initialiser** le dépôt, le contrat et la documentation.
2. **Installer et tester localement** sur FHC2 et confirmer les résultats de compilation.
3. **Créer ou préparer** deux wallets séparés (déployeur et trésorerie), puis obtenir de l'ETH Base Sepolia via un faucet.
4. **Simuler** et **déployer** le contrat uniquement sur Base Sepolia après validation.
5. **Vérifier sur l'explorer** l'adresse du contrat, le total supply et le solde de la trésorerie.
6. **Tester les transferts KUZ** entre deux wallets, avec frais en ETH de test.
7. **Organiser la distribution gratuite**, d'abord manuellement, puis éventuellement depuis KUZAI.ORG.

Suivi détaillé --> [roadmap](docs/ROADMAP.md).

## Principes de sécurité

Les clés privées, phrases de récupération, mots de passe et jetons d'API **ne doivent jamais entrer dans Git**. Ne jamais déposer de fonds réels sur les wallets de démonstration. Ne pas réutiliser une clé privée de production.

La blockchain et les wallets vivent sur Base Sepolia. **Aucun nœud blockchain ni VPS n'est requis pour les transferts**. Le VPS éventuel servira à héberger une interface ou une API, avec une gestion des signatures distincte et sécurisée.

## Références techniques

- [Base](https://docs.base.org/) et [Base Sepolia Explorer](https://sepolia.basescan.org)
- [OpenZeppelin ERC-20](https://docs.openzeppelin.com/contracts/5.x/erc20)
- [Foundry](https://getfoundry.sh/)
- [Licence MIT](LICENSE)

**THE KUZ NETWORK - KUSANAGI8200 - @2026**
