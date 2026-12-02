# KUZCOIN - Roadmap

| Phase | Objective | Required verification | Initial status |
| --- | --- | --- | --- |
| 0 | Repository, README, contract, documentation | Files visible on GitHub | Published; review ongoing |
| 1 | FHC2 development environment | forge --version, forge build, forge test -vv | Not started |
| 2 | Wallets and test ETH | Public addresses, chain ID 84532, balances | Not started |
| 3 | Deployment simulation | Forge trace without broadcast, reviewed parameters | Not started |
| 4 | Base Sepolia deployment | Contract address and transaction hash | Not started |
| 5 | On-chain contract verification | name, symbol, decimals, totalSupply, treasury balance | Not started |
| 6 | Two-wallet transfer test | Transfer and return transfer verified on explorer | Not started |
| 7 | Free manual distribution | Allocation log and transfer hashes | Not started |
| 8 | KUZAI.ORG integration assessment | Specifications, API design, security review, approval | Optional |

## Validation gates

**Phase 1 to 2** --> A successful build and tests, demonstrated by actual terminal output.

**Phase 2 to 3** --> The RPC identifies as Base Sepolia (chain ID 84532); separate wallets and test ETH have been prepared and securely backed up.

**Phase 3 to 4** --> A successful simulation, verified treasury address, understood transaction fees, and explicit deployment approval.

**Phase 4 to 5** --> The contract address and deployment transaction are independently verifiable on Base Sepolia Explorer.

**Phase 5 to 6** --> The 10 million KUZ fixed supply and treasury balance have been confirmed.

**Phase 6 to 7** --> Confirmed transfers and token balances between at least two independent wallets.

Simply publishing the repository **does not execute a blockchain transaction**. Never mark a phase complete based on source files alone.

## Potential future deliverables

- A CSV or SQLite distribution register.
- A minimal CLI transfer tool using an encrypted wallet keystore.
- A KUZAI.ORG interface after a security review.
- A gas usage and test ETH funding report.

**THE KUZ NETWORK - KUSANAGI8200 - @2026**
