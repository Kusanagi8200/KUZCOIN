# Installation, testing, and deployment - FHC2

This guide intentionally separates local and reversible operations from blockchain transactions. **Installing the project never deploys a contract.**

## Step 1 - Check the Linux environment

Intended machine --> **FHC2**. Do not perform this initial setup on the VPS.

~~~bash
git --version
curl --version
forge --version
cast --version
~~~

If Forge and Cast are unavailable, install Foundry using the official installer, after reviewing the downloaded script in accordance with your internal security practices.

~~~bash
curl -L https://foundry.paradigm.xyz -o /tmp/foundryup-install.sh
less /tmp/foundryup-install.sh
bash /tmp/foundryup-install.sh
~~~

Reload the shell environment as directed by the installer, then run **foundryup**. Verify that **forge --version** and **cast --version** return installed versions. Foundry usually installs its binaries for the current user.

## Step 2 - Clone the repository

~~~bash
git clone https://github.com/Kusanagi8200/KUZCOIN.git
cd KUZCOIN
git status --short
~~~

Before editing an existing local file, create a timestamped backup. The commands in this guide do not change system service configuration.

## Step 3 - Install pinned Solidity dependencies

~~~bash
forge install --no-git foundry-rs/forge-std@v1.9.7 OpenZeppelin/openzeppelin-contracts@v5.4.0
~~~

The libraries are installed locally into **lib/**. This directory is ignored by Git. GitHub network access is required.

## Step 4 - Compile and test

~~~bash
forge build
forge test -vv
forge fmt --check
~~~

Inspect the actual command output. Do not assume the tests passed just because the test files exist.

## Step 5 - Verify the Base Sepolia network

~~~bash
cast chain-id --rpc-url https://sepolia.base.org
~~~

Expected result --> **84532**. Stop if a different chain ID is returned. The public RPC may enforce rate limits.

## Step 6 - Prepare two test wallets

Prepare separate public addresses for the **deployer** and **treasury** wallets. Both must be dedicated to the test network. To import a wallet into a Foundry encrypted keystore, the following command prompts for the private key interactively and requests an encryption password without putting the private key on the command line.

~~~bash
cast wallet import kuzcoin-deployer --interactive
~~~

The treasury can use a separate EVM wallet with native signing, or another encrypted keystore.

~~~bash
cast wallet import kuzcoin-treasury --interactive
~~~

Do not publish the entered secrets. Never reuse wallets containing real funds. Back up wallet recovery material securely, outside the repository.

## Step 7 - Obtain test ETH

Use a faucet that explicitly supports **Base Sepolia** and confirm that it funds wallets on **chain ID 84532**. Faucet limits and access requirements can change. The treasury will need test ETH to distribute KUZ, while recipients need test ETH to transfer received KUZ.

Read the balance of a public address:

~~~bash
cast balance <PUBLIC_DEPLOYER_ADDRESS> --rpc-url https://sepolia.base.org
~~~

## Step 8 - Simulate deployment (without --broadcast)

Set the **public** treasury address in the shell. This is not a private key.

~~~bash
export KUZ_TREASURY_ADDRESS=<PUBLIC_TREASURY_ADDRESS>
forge script script/DeployKuzCoin.s.sol:DeployKuzCoin --rpc-url base_sepolia
~~~

The deployment script rejects all networks except **chain ID 84532**. Inspect the simulation trace and confirm the treasury address before proceeding.

## Step 9 - Deploy only after explicit authorization

This is an on-chain operation. It requires a funded deployer wallet, a successful simulation, and explicit approval.

~~~bash
forge script script/DeployKuzCoin.s.sol:DeployKuzCoin --rpc-url base_sepolia --account kuzcoin-deployer --broadcast
~~~

Foundry may request the encrypted keystore password. Record the deployed contract address and deployment transaction hash from the **actual tool output**. Never invent these values.

## Step 10 - Verify the deployed contract

~~~bash
cast call <TOKEN_ADDRESS> "name()(string)" --rpc-url https://sepolia.base.org
cast call <TOKEN_ADDRESS> "symbol()(string)" --rpc-url https://sepolia.base.org
cast call <TOKEN_ADDRESS> "totalSupply()(uint256)" --rpc-url https://sepolia.base.org
cast call <TOKEN_ADDRESS> "balanceOf(address)(uint256)" <PUBLIC_TREASURY_ADDRESS> --rpc-url https://sepolia.base.org
~~~

The expected raw total supply is **10000000000000000000000000** base units. Verify deployment and subsequent transfers on [Base Sepolia Explorer](https://sepolia.basescan.org). See [DISTRIBUTION.md](DISTRIBUTION.md) for the manual distribution workflow.

## Error handling

Preserve the exact error message and stop at the first failure. Never retry a deployment or token transfer without first checking whether the previous transaction was already broadcast.

**THE KUZ NETWORK - KUSANAGI8200 - @2026**
