# KUZCOIN - CRYPTO LAB

**THE KUZ NETWORK - BUILD LOCAL. KEEP CONTROL. OWN THE STACK.**

An open-source laboratory project to create and transfer an **ERC-20 test token** on **Base Sepolia**. The goal is to experiment with token creation, EVM wallets, blockchain transactions, free distribution, and possible future integration with KUZAI.ORG.

> **Project status - December 2, 2026** --> Initial source code and documentation published. Contract NOT deployed. No tokens distributed. Build and tests on FHC2 have not yet been performed.

## Project specifications

| Property | Value |
| --- | --- |
| Token name | KUZAI Coin |
| Symbol | KUZ |
| Standard | ERC-20 |
| Fixed initial supply | 10,000,000 KUZ |
| Decimals | 18 |
| Minting | One-time mint in the constructor |
| Initial allocation | Treasury wallet specified at deployment |
| Network | Base Sepolia (testnet) |
| Chain ID | 84532 |
| Public HTTP RPC | https://sepolia.base.org |
| Explorer | https://sepolia.basescan.org |
| Transaction fees | Test ETH, paid by the sender |
| Distribution | Free, with no financial consideration |

**KUZ test tokens have no guaranteed monetary value** and are not an investment product. This project does not provide an exchange for real ETH. The contract is deliberately simple: no transfer tax, token sale, public mint function, proxy, or privileged administrator.

## Development log

[Latest GOGIT result](reports/assistant-results/latest.json) |
[Evidence history](reports/assistant-results/history) |
[START and FINAL workflow](docs/DEV-FLOW.md)

The initial local preflight is under review. The [reference CI run](https://github.com/Kusanagi8200/KUZCOIN/actions/runs/46788283576) passed all seven tests. A local build still needs separate evidence.

## Repository structure

| Path | Purpose |
| --- | --- |
| src/KuzCoin.sol | Fixed-supply ERC-20 smart contract |
| test/KuzCoin.t.sol | Unit tests and fuzz tests |
| script/DeployKuzCoin.s.sol | Deployment script restricted to Base Sepolia |
| foundry.toml | Foundry project configuration |
| remappings.txt | Solidity dependency import paths |
| docs/INSTALLATION.md | FHC2/Linux setup, testing, and deployment |
| docs/ARCHITECTURE.md | Network, wallet, and VPS architecture |
| docs/DISTRIBUTION.md | Manual distribution and test ETH funding |
| docs/SECURITY.md | Security requirements and key management |
| docs/ROADMAP.md | Project phases and validation gates |
| docs/DECISIONS.md | Decisions from the initial discussion |
| .github/workflows/ci.yml | GitHub Actions build and test workflow |

## Local quick start

Requirements --> **git** and **Foundry** (including forge and cast) installed on the intended development machine, FHC2.

The following commands compile and test locally. They **do not deploy a contract or spend ETH**.

~~~bash
git clone https://github.com/Kusanagi8200/KUZCOIN.git
cd KUZCOIN
forge install --no-git foundry-rs/forge-std@v1.9.7 OpenZeppelin/openzeppelin-contracts@v5.4.0
forge build
forge test -vv
~~~

Dependency versions are pinned to specific release tags for the initial prototype. See the [complete installation guide](docs/INSTALLATION.md) for installing Foundry, checking the network, preparing encrypted wallets, simulating deployment, and broadcasting a deployment transaction.

## Development plan

1. **Initialize** the repository, contract, and documentation.
2. **Build and test locally** on FHC2 and review actual command results.
3. **Prepare** separate deployer and treasury wallets, then obtain Base Sepolia test ETH from a faucet.
4. **Simulate and deploy** only on Base Sepolia after explicit approval.
5. **Verify** the contract address, total supply, and treasury balance on the explorer.
6. **Test KUZ transfers** between two independent wallets, including test ETH transaction fees.
7. **Distribute KUZ for free**, initially through a manual and auditable workflow.
8. **Consider a KUZAI.ORG interface** only after the manual workflow and security controls are validated.

See the [roadmap](docs/ROADMAP.md) for phase completion criteria.

## Security principles

Never commit private keys, recovery phrases, wallet passwords, or API tokens. Never deposit real funds into demonstration wallets or reuse production private keys.

The token contract and wallet balances live on Base Sepolia. **Neither a self-hosted blockchain node nor a VPS is required for basic token transfers.** A future VPS application may host a request form or API, with signing isolated from the public web application.

## Technical references

- [Base documentation](https://docs.base.org/)
- [Base Sepolia Explorer](https://sepolia.basescan.org)
- [OpenZeppelin ERC-20](https://docs.openzeppelin.com/contracts/5.x/erc20)
- [Foundry](https://getfoundry.sh/)
- [MIT License](LICENSE)

**THE KUZ NETWORK - KUSANAGI8200 - @2026**
