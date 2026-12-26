# STEP-02 GOGIT network check

Run the check on FHC2 as root from the clean KUZCOIN `main` checkout. It requires `cast`, an authenticated GitHub CLI, and access to the public Base Sepolia RPC. The script checks the remote `main` commit and GitHub identity before publishing.

Run one command at a time:

```bash
python3 -B tools/gogit_network.py
```

This is a read-only preview. It checks that Cast is available and that the RPC returns chain ID `84532`. It prints only controlled report fields, with no raw Cast output. An unavailable Cast binary, RPC failure, or unexpected chain ID blocks the check.

For an explicitly authorized report publication:

```bash
python3 -B tools/gogit_network.py --publish
```

The publisher first runs the local publication tests. It creates a timestamped Git bundle with a verified SHA-256, then commits the sanitized report to `reports/assistant-results/latest.json` and one immutable history entry. It pushes normally to `main` and verifies synchronization. This publishes only the network check, not wallet readiness or a FINAL Discussion receipt. It does not create wallets, request test ETH, deploy a contract, or post to Discussions.

After publication, `python3 -B tools/dev_flow.py GOGIT` reads the new report and verifies its history and source. Keep wallet creation, funding, and any on-chain transaction as separate, explicit steps. No raw terminal output or private material belongs in Git.

## Current status

The network checkpoint is complete and its FINAL [receipt](../automation/dev-flow/receipts/STEP-02-final.json) records Discussion #7. Wallets and funding are now tracked under STEP-03. See [DEV-FLOW](DEV-FLOW.md).

---

##### **`THE KUZ NETWORK - KUSANAGI8200 - @2026`**
