# KUZ distribution and transfers

## Overview

At deployment, the contract creates **10,000,000 KUZ** and allocates them to the designated public treasury address. The treasury can then distribute KUZ free of charge to participants who provide a **public EVM-compatible wallet address**.

A participant does not need to buy tokens or join an exchange to receive test KUZ. Never ask a participant for a private key or recovery phrase.

## Who pays the transaction fees?

- **Contract deployment** --> The deployer wallet, in Base Sepolia test ETH.
- **Treasury sends KUZ** --> The treasury wallet pays gas.
- **Recipient sends KUZ onward** --> The recipient wallet pays gas in test ETH.
- **Treasury sends test ETH to a participant** --> The treasury pays the transfer fee and its ETH balance decreases by the transferred amount plus gas.

KUZ tokens themselves cannot be used to pay native network transaction fees. Actual gas costs depend on current blockchain conditions.

## Planned manual distribution procedure

1. Obtain the participant's public EVM address.
2. Validate its format and confirm that the participant is using Base Sepolia.
3. Approve an allocation and verify the treasury's KUZ balance.
4. Sign and send the KUZ transfer from the treasury wallet.
5. Obtain the transaction hash and verify its status using the explorer.
6. Log the allocation and transaction hash, with a check against duplicate distributions.
7. If required, consider a small transfer of Base Sepolia test ETH to cover a participant's future transaction fees.

Per-recipient allocations and test ETH funding limits **have not been defined yet**.

## Read-only checks after deployment

Replace placeholders with **actual public addresses**. Do not execute these commands until a contract address has been verified.

~~~bash
cast call <TOKEN_ADDRESS> "name()(string)" --rpc-url https://sepolia.base.org
cast call <TOKEN_ADDRESS> "symbol()(string)" --rpc-url https://sepolia.base.org
cast call <TOKEN_ADDRESS> "totalSupply()(uint256)" --rpc-url https://sepolia.base.org
cast call <TOKEN_ADDRESS> "balanceOf(address)(uint256)" <WALLET_ADDRESS> --rpc-url https://sepolia.base.org
~~~

Expected raw total supply --> **10000000000000000000000000** base units (10 million multiplied by 10^18).

## Example of a signed KUZ transfer

Only use this command during the approved distribution phase, after checking the recipient address, balance, and amount. It uses the encrypted keystore of the treasury wallet.

~~~bash
cast send <TOKEN_ADDRESS> "transfer(address,uint256)" <RECIPIENT_ADDRESS> "$(cast to-wei 25 ether)" --rpc-url https://sepolia.base.org --account kuzcoin-treasury
~~~

In this example, **25 ether** is only a unit conversion performed by Cast: 25 multiplied by 10^18 ERC-20 base units. This sends **25 KUZ**, not 25 ETH.

## Future web integration

A KUZAI.ORG request form could store a public wallet address and a token request without collecting secrets. The actual transfer would require an isolated signing service with quotas, idempotency, logging, and abuse prevention. That service is **not part of the current prototype**.

---

##### **`THE KUZ NETWORK - KUSANAGI8200 - @2026`**
