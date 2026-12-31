# Technical architecture

## Overview

~~~text
                  [FHC2 - Linux / Foundry]
                     | code and tests
                     | deployment signing
                     v
                  [Base Sepolia HTTPS RPC]
                     |
                     v
                 [Base Sepolia network]
                     |
                 [KuzCoin ERC-20]
                     |
        +------------+--------------+
        |                           |
 [Treasury wallet]          [Participant wallets]
  10 million KUZ initially     KUZ received and sent
        |                           |
        +------ ERC-20 transfers ---+
            fees paid in test ETH

 [KUZAI.ORG VPS] - Future option, not required for phase 1
        | request interface, records, API
        v
 [Distribution service] - To be designed and secured
~~~

## Component responsibilities

**FHC2** --> Development and administration workstation. Forge builds and tests the contract, simulates deployment scripts, and signs transactions using encrypted local keys.

**Base Sepolia** --> Public test blockchain. It hosts the contract and records transactions. Wallet transfers do not depend on FHC2 or the VPS remaining online.

**Deployer wallet** --> Signs deployment and pays for the deployment transaction in test ETH. It may be different from the treasury.

**Treasury wallet** --> Receives the complete 10 million KUZ supply. It signs manual token distributions and pays its own transaction fees in test ETH.

**Participant wallet** --> Holds and transfers KUZ. To send KUZ, the participant needs test ETH on Base Sepolia.

**KUZAI.ORG VPS** --> Possible future home for a request interface or API. No VPS service needs to be installed in the initial milestone.

## Development control plane

GitHub stores source, CI results, sanitized GOGIT evidence and DEV-FLOW requests and receipts. FHC2 performs local acceptance checks and authorized Discussion publication through GitHub CLI. The generic engine validates FINAL evidence through STEP-06 and opens reviewed successor steps through STEP-07. GitHub Actions performs mandatory Solidity, offline publication and Wallet Manager PHP checks. GOGIT publications use protected pull requests and bounded REST CI polling. No signing keys are required in GitHub or on the VPS.

## Minimal token lifecycle

1. Build, test, and simulate the deployment script on FHC2.
2. Broadcast the approved KuzCoin deployment on Base Sepolia.
3. Mint the complete fixed supply to the designated treasury wallet.
4. Transfer a specified allocation from the treasury to a recipient's public wallet address.
5. Allow the recipient to check their balance and transfer KUZ when sufficient test ETH is available.

## Requirements for a future web integration

A distribution API would need address validation, anti-abuse limits, transaction logging, idempotency, retry handling, and controls against duplicate payouts. **Never place signing private keys inside a public PHP/JavaScript page, a Git repository, or Apache-served files.**

---

##### **`THE KUZ NETWORK - KUSANAGI8200 - @2027`**
