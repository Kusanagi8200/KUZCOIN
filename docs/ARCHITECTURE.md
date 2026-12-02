# Architecture technique

## Vue d'ensemble

~~~text
                  [FHC2 — Linux / Foundry]
                     | code, tests
                     | signature deployment
                     v
                  [RPC HTTPS Base Sepolia]
                     |
                     v
                [Réseau Base Sepolia]
                     |
                [KuzCoin ERC-20]
                     |
        +------------+--------------+
        |                           |
 [Wallet trésorerie]          [Wallet participants]
    10 M KUZ initiaux           KUZ reçus / envoyés
        |                           |
        +------ transferts ERC-20 --+
               gas payé en ETH de test

 [VPS KUZAI.ORG] — option future, pas nécessaire en phase 1
        | interface de demande, historique, API
        v
 [Service de distribution] — à concevoir et sécuriser
~~~

## Rôle des composants

**FHC2** --> poste de développement et d'administration. Compilation avec Forge, tests avec Forge, simulation des scripts, signature avec keystore chiffré.

**Base Sepolia** --> blockchain publique de test. Elle héberge le contrat et inscrit les transactions. Les transferts ne requièrent pas que FHC2 ou le VPS reste en ligne.

**Wallet déployeur** --> signe le déploiement et paie le gas en ETH de test. Il peut être distinct de la trésorerie.

**Wallet trésorerie** --> reçoit les 10 millions de KUZ. Il signe les distributions manuelles de KUZ et règle ses propres frais de transaction en ETH de test.

**Wallet participant** --> détient des KUZ et signe ses transferts. Pour envoyer des KUZ, il doit avoir de l'ETH de test sur Base Sepolia.

**VPS KUZAI.ORG** --> futur hébergement d'une interface ou d'une API, jamais une condition préalable. Aucun service VPS à installer dans le jalon initial.

## Flux minimal

1. FHC2 teste et simule le script de déploiement.
2. Le déployeur publie KuzCoin sur Base Sepolia.
3. Le contrat crédite la trésorerie de l'offre entière.
4. La trésorerie envoie une quantité déterminée à une adresse publique.
5. Le destinataire peut consulter son solde et retransférer des KUZ si son wallet possède suffisamment d'ETH de test.

## Contrôles d'intégration ultérieure

Une API de distribution doit inclure validation d'adresse, règles anti-abus, limitation des montants, journal transactionnel, traitement des échecs et contrôle des doubles envois. Aucune clé privée ne doit être intégrée à une page PHP/JS publique, à un dépôt Git ou à un fichier servi par Apache.

**THE KUZ NETWORK - KUSANAGI8200 - @2026**
