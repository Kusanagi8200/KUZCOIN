# KUZCOIN - CRYPTO LAB

[![GITHUB](https://img.shields.io/badge/GITHUB-555555?style=flat-square&logo=github&logoColor=white)](https://github.com/Kusanagi8200/KUZCOIN)&#8202;![ERC-20](https://img.shields.io/badge/ERC--20-555555?style=flat-square)&#8202;![BASE SEPOLIA](https://img.shields.io/badge/BASE%20SEPOLIA-555555?style=flat-square)&#8202;![TESTNET](https://img.shields.io/badge/TESTNET-555555?style=flat-square)

**THE KUZ NETWORK - BUILD LOCAL. KEEP CONTROL. OWN THE STACK.**

An open-source laboratory project to create and transfer an **ERC-20 test token** on **Base Sepolia**. The goal is to experiment with token creation, EVM wallets, blockchain transactions, free distribution, and possible future integration with KUZAI.ORG.

> **Project status - December 16, 2026** --> Six of eight operational steps completed (75%). The Base Sepolia contract is deployed and its runtime bytecode, metadata, fixed supply and treasury balance are verified. STEP-07 START is published; transfer preflight is next. No test transfer or participant distribution has been authorized.

---

#### **`TABLE OF CONTENTS`**

Select a section to expand or collapse its contents. All sections are closed by default.

<details>
<summary><strong><code>PROJECT SPECIFICATIONS</code></strong></summary>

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

</details>

<details>
<summary><strong><code>DEVELOPMENT LOG</code></strong></summary>

## Development log

[Latest GOGIT result](reports/assistant-results/latest.json) |
[Evidence history](reports/assistant-results/history) |
[START and FINAL workflow](docs/DEV-FLOW.md)

The [FHC2 build report](reports/assistant-results/history/KUZCOIN-01-FHC2-BUILD-001.json) records seven passing contract tests. The [FHC2 network report](reports/assistant-results/history/KUZCOIN-02-FHC2-NETWORK-001.json) records a successful read-only Base Sepolia check. GOGIT reads the latest report and its matching immutable history; it does not collect or publish raw terminal output. GitHub Actions runs the Solidity and offline DEV-FLOW checks in separate workflows. The STEP-01 START and FINAL posts are in the Development Log; the STEP-02 FINAL has a [publication receipt](automation/dev-flow/receipts/STEP-02-final.json). STEP-03 START has a [publication receipt](automation/dev-flow/receipts/STEP-03-start.json) for [Discussion #9](https://github.com/Kusanagi8200/KUZCOIN/discussions/9). Wallet creation, funding, simulation, deployment and contract verification are complete. See the [current STEP-07 report](reports/assistant-results/latest.json).

The [generic DEV-FLOW engine](tools/dev_flow_generic.py) supports explicit START and FINAL commands for STEP-03 onward. FINAL requires a registered step-specific validator. Validators and reviewed transitions are implemented through STEP-06; STEP-07 START is published. GOGIT supports the current opening status. Publication uses protected PRs and bounded REST CI polling. See [DEV-FLOW](docs/DEV-FLOW.md) and [PR #8](https://github.com/Kusanagi8200/KUZCOIN/pull/8).

</details>

<details>
<summary><strong><code>REPOSITORY STRUCTURE</code></strong></summary>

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
| .github/workflows/dev-flow-checks.yml | Offline GOGIT and DEV-FLOW tests |
| tools/dev_flow_generic.py | Generic START/FINAL publication engine |
| tools/kuz_git.py | Git checks, backups and publication safeguards |
| tests/test_dev_flow_generic.py | Initial generic engine unit tests |
| automation/dev-flow/ | Publication requests and receipts |
| docs/STEP-02-GOGIT.md | Network check and sanitized report publication |

</details>

<details>
<summary><strong><code>LOCAL QUICK START</code></strong></summary>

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

Base Sepolia does not require a website account to access its public RPC or hold tokens. The project needs two distinct EVM wallet addresses with private keys controlled by the operator: the deployer pays deployment gas and the treasury receives the initial supply. A third-party faucet used to obtain test ETH may impose its own sign-in or eligibility requirements. Never enter private keys into a faucet.

</details>

<details>
<summary><strong><code>DEVELOPMENT PLAN</code></strong></summary>

## Development plan

1. **Initialize** the repository, contract, and documentation. Completed.
2. **Build and test locally** on FHC2; verify the Base Sepolia RPC and chain ID. Completed with GOGIT reports.
3. **Prepare** separate deployer and treasury wallets, securely back up their recovery material, then obtain Base Sepolia test ETH. Completed.
4. **Simulate** and **deploy** on Base Sepolia. Completed after explicit approval.
5. **Verify** contract address, runtime bytecode, total supply and treasury balance. Completed; explorer source verification remains unconfirmed.
6. **Test KUZ transfers** between two independent wallets, including test ETH transaction fees. Active; preflight only.
7. **Distribute KUZ for free**, initially through a manual and auditable workflow.
8. **Consider a KUZAI.ORG interface** only after the manual workflow and security controls are validated.

See the [roadmap](docs/ROADMAP.md) for phase completion criteria.

</details>

<details>
<summary><strong><code>SECURITY PRINCIPLES</code></strong></summary>

## Security principles

Never commit private keys, recovery phrases, wallet passwords, or API tokens. Never deposit real funds into demonstration wallets or reuse production private keys.

The token contract and wallet balances live on Base Sepolia. **Neither a self-hosted blockchain node nor a VPS is required for basic token transfers.** A future VPS application may host a request form or API, with signing isolated from the public web application.

</details>

<details>
<summary><strong><code>TECHNICAL REFERENCES</code></strong></summary>

## Technical references

- [Base documentation](https://docs.base.org/)
- [Base Sepolia Explorer](https://sepolia.basescan.org)
- [OpenZeppelin ERC-20](https://docs.openzeppelin.com/contracts/5.x/erc20)
- [Foundry](https://getfoundry.sh/)
- [MIT License](LICENSE)

</details>

---

##### **`THE KUZ NETWORK - KUSANAGI8200 - @2026`**
