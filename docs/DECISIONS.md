# KUZCOIN - Initial decisions

## Background

This project was scoped during the discussion on **November 23, 2026** about creating KUZAI Coin. The initial repository was prepared on **December 2, 2026**.

## Decisions for the test phase

1. Create a laboratory token named **KUZAI Coin**, using the initial symbol **KUZ**.
2. Set the supply at **10,000,000 KUZ**, minted only once.
3. Distribute KUZ **for free, with no financial consideration**.
4. Allow token transfers between EVM-compatible wallets using public addresses.
5. Start with **Base Sepolia**, without building a separate blockchain or operating a full node.
6. Use **Base Sepolia test ETH** to pay transaction fees.
7. Consider providing recipients with a small amount of test ETH so they can later transfer their KUZ.
8. Consider a future request form and distribution service on **KUZAI.ORG**.
9. Use **FHC2** for development and tests. The **VPS** is not needed to run the token and is reserved for a possible future application.

## Initial implementation choices

- ERC-20 using OpenZeppelin, with 18 decimals.
- Allocate the complete initial supply to a **treasury address provided at deployment**.
- Exclude any public mint function or additional token issuance.
- Exclude transfer taxes, sales, upgradeability, and automated distribution contracts for now.
- Separate the **deployer wallet** (pays deployment gas) and **treasury wallet** (holds the initial KUZ supply).
- Enforce chain ID **84532** in the deployment script.

These are minimal-prototype implementation choices, not evidence that a deployment or successful build has occurred.

## Development workflow decisions - December 16, 2026

- Use GOGIT to read published evidence without requiring raw terminal output.
- Preserve historical STEP-01 and STEP-02 publication flows and receipts.
- Use the generic DEV-FLOW engine for new operational steps, with explicit publication authorization and step-specific FINAL validators.
- STEP-03 covers wallets and test ETH, not deployment. Automatic lifecycle triggers and the wallet validator remain pending.

## Decisions still pending

- Free allocation size, recipient limits, and duplicate-request prevention.
- Participant contact workflow and treatment of public wallet addresses.
- Amount of test ETH, if any, sent with KUZ, considering faucet restrictions.
- Technology and security scope of any KUZAI.ORG distribution interface.
- Whether and how to publish a distribution transaction register.

---

##### **`THE KUZ NETWORK - KUSANAGI8200 - @2026`**
