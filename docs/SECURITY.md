# KUZCOIN prototype security

## Scope

This is an experimental, unaudited testnet project. It is not designed for financial use, token sales, or integration with applications holding real funds.

## Rules

- Use **dedicated testnet wallets**, with no real assets and no reuse of production private keys.
- Never commit private keys, seed phrases, RPC secrets, or passwords to GitHub.
- Store signing keys in a **local encrypted keystore** or a dedicated signing device.
- Keep keystore directories outside the Apache document root.
- Never ask participants for secrets. Their **public wallet address** is sufficient to transfer KUZ.
- Verify **chain ID 84532** before signing and only use the intended Base Sepolia network.
- Prefer separate deployer and treasury wallets with different access controls.
- Check every recipient address, token amount, gas estimate, and transaction hash.
- Limit optional test ETH grants. Faucets may have quotas and eligibility requirements.
- Default Anvil development accounts are publicly known and **must never hold real funds**.

## Development publication safeguards

Use a clean synchronized main checkout for authorized operational publication. Verify timestamped Git bundles and SHA-256 before writes. Publish only controlled evidence; reserve a request before a Discussion mutation and verify its receipt afterward. Stop on ambiguous publication or failed synchronization. Git bundles are not wallet recovery backups. See [DEV-FLOW](DEV-FLOW.md).

## Smart contract design

The initial contract uses the OpenZeppelin ERC-20 implementation.

- Only one mint event at contract creation.
- No public mint function.
- No administrator role, emergency pause, or upgradeable proxy.
- No transfer tax.
- No privileged method to seize tokens from another wallet.

**Important** --> Standard ERC-20 allowances (approve and transferFrom) let an approved spender transfer tokens within its allowance. Never approve unknown contracts or wallet addresses.

## Before broadcasting a transaction

1. Run forge build and forge test.
2. Confirm the RPC chain ID with cast chain-id.
3. Check the public treasury address.
4. Simulate the deployment without --broadcast.
5. Review the gas cost and deployer wallet balance.
6. Obtain explicit deployment approval.

Having a deployment script in the repository **does not mean a contract has been deployed**.

---

##### **`THE KUZ NETWORK - KUSANAGI8200 - @2026`**
