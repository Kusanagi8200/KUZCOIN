# Distribution et transferts de KUZ

## Principe

Au déploiement, le contrat crée **10 000 000 KUZ** sur l'adresse publique de trésorerie. La trésorerie pourra attribuer gratuitement un certain nombre de KUZ à un utilisateur fournissant **son adresse publique** compatible EVM.

Aucun paiement, achat ou inscription sur une plateforme d'échange n'est nécessaire pour recevoir les KUZ de test. Ne jamais demander la clé privée ou la phrase de récupération d'un participant.

## Qui paie le gas ?

- **Déploiement** --> le wallet déployeur, en ETH Base Sepolia de test.
- **Envoi de KUZ par la trésorerie** --> la trésorerie paie le gas.
- **Envoi de KUZ par un bénéficiaire** --> le bénéficiaire paie le gas en ETH de test.
- **Envoi d'ETH de test à un bénéficiaire** --> la trésorerie paie le gas de cette transaction, et son solde d'ETH diminue du montant envoyé et des frais.

Les jetons KUZ ne servent pas à payer les frais réseau. Les frais sont calculés par la blockchain et varient.

## Méthode manuelle prévue

1. Le participant transmet une adresse publique EVM.
2. Contrôler le format de l'adresse et sa destination Base Sepolia.
3. Définir l'allocation KUZ et vérifier que le solde de trésorerie suffit.
4. Envoyer les KUZ depuis le wallet de trésorerie, avec signature locale.
5. Récupérer le hash de transaction et vérifier le statut sur l'explorer.
6. Inscrire l'envoi dans le registre, en évitant les doublons.
7. Sur demande, envisager une petite allocation d'ETH Base Sepolia de test pour permettre des transferts ultérieurs.

Les quotas par destinataire et la politique d'ETH de test **ne sont pas encore fixés**.

## Vérification en lecture seule après le déploiement

Remplacer les placeholders par des **adresses publiques réelles**. Ne pas exécuter tant que le contrat n'a pas d'adresse vérifiée.

~~~bash
cast call <TOKEN_ADDRESS> "name()(string)" --rpc-url https://sepolia.base.org
cast call <TOKEN_ADDRESS> "symbol()(string)" --rpc-url https://sepolia.base.org
cast call <TOKEN_ADDRESS> "totalSupply()(uint256)" --rpc-url https://sepolia.base.org
cast call <TOKEN_ADDRESS> "balanceOf(address)(uint256)" <WALLET_ADDRESS> --rpc-url https://sepolia.base.org
~~~

Le total supply brut doit être **10000000000000000000000000** unités (10 millions fois 10^18).

## Exemple de transfert signé

À utiliser uniquement lors de la phase de distribution, après vérification des adresses, montants et soldes, avec le keystore chiffré du wallet de trésorerie.

~~~bash
cast send <TOKEN_ADDRESS> "transfer(address,uint256)" <RECIPIENT_ADDRESS> "$(cast to-wei 25 ether)" --rpc-url https://sepolia.base.org --account kuzcoin-treasury
~~~

Ici **25 ether** est uniquement une conversion mathématique de 25 × 10^18 unités ERC-20 via la commande Cast. La transaction transfère **25 KUZ**, pas 25 ETH.

## Intégration future

Un formulaire KUZAI.ORG pourrait enregistrer l'adresse publique et la demande de KUZ, sans jamais recueillir de secrets. L'envoi effectif nécessite un service de signature isolé avec quotas, idempotence, journal et protection contre les abus. Cette infrastructure n'existe pas dans la première version.

**THE KUZ NETWORK - KUSANAGI8200 - @2026**
