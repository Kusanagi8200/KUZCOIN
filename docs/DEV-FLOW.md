# KUZCOIN development log

The historical START/FINAL Discussion workflow covers STEP-01 local Foundry validation. A generic engine for STEP-03 onward was merged in PR #8. START opens that thread and FINAL adds one evidence-based comment. The completed STEP-02 Base Sepolia network checkpoint uses a single FINAL Discussion post in **Development Log**, with no retrospective START. No posts are sent to LinkedIn, YouTube or other repositories. No private keys, deployments or on-chain transactions are involved.

STEP-01 START and FINAL are published with matching receipts. A separate [STEP-02 network producer](STEP-02-GOGIT.md) has published a sanitized Base Sepolia chain-ID report. The STEP-02 FINAL opens one Discussion containing the checked report link; it closes only the read-only network checkpoint. Wallets and funding were pending at that historical checkpoint; STEP-03 is now complete. The STEP-02 FINAL [receipt](../automation/dev-flow/receipts/STEP-02-final.json) records Discussion #7. The STEP-03 START [receipt](../automation/dev-flow/receipts/STEP-03-start.json) records Discussion #9. These receipts record publication readback by the tools; they are not independent live Discussion checks.

## Read results

In chat, **GOGIT** means to read and analyse [latest.json](../reports/assistant-results/latest.json), check its matching [history entry](../reports/assistant-results/history) and inspect the relevant Git and CI state. It grants no write permission. KUZ Result is an optional capture utility and is not required.

The [historical operator preflight](../reports/assistant-results/history/KUZCOIN-01-FHC2-PREFLIGHT-001.json) records a bounded search and executable availability in its original shell. Zero means the check did not find the item in scope. It cannot establish that the tool is absent elsewhere. Subsequent [FHC2 build](../reports/assistant-results/history/KUZCOIN-01-FHC2-BUILD-001.json) and [network](../reports/assistant-results/history/KUZCOIN-02-FHC2-NETWORK-001.json) reports passed. CI results are from a different machine.

## Setup

Use the FHC2 development checkout, with Git, Python 3.11 or newer, and GitHub CLI authenticated as the repository owner. Use a clean, complete clone with local main, origin/main and the live remote at the same commit. Follow [the installation guide](INSTALLATION.md) for Foundry and the pinned dependencies. Enable Discussions and create the **Development Log** category before a live START.

Run the following checks from the repository root. Tests use disposable local repositories and a simulated Discussions API.

```bash
python3 -B -m unittest discover -s tests -v
python3 -B tools/dev_flow.py GOGIT
```

## Explicit publication

Run one command at a time. Each preview below is independent. Add `--publish` to that command only when the corresponding operation has been authorized. Without it there is no commit, push or GitHub post. Foundry may create local build caches.

| Action | Preview | Expected result |
| --- | --- | --- |
| START-DEV-FLOW | `python3 -B tools/dev_flow.py START-DEV-FLOW` | Read the [reviewed opening](discussions/steps/STEP-01-start.md) |
| Produce evidence on FHC2 | `python3 -B tools/gogit_public.py` | Check Forge, Cast and formatting, compile and run the seven expected tests |
| FINAL-DEV-FLOW | `python3 -B tools/dev_flow.py FINAL-DEV-FLOW` | Verify the START, receipt and matching PASS report, then preview the closing comment |

For the already completed network checkpoint, run `python3 -B tools/dev_flow_network.py FINAL-DEV-FLOW` to preview the single FINAL Discussion post. Add `--publish` only when authorized. The flow reserves one request, verifies one post in Development Log, and records a matching receipt. A retry verifies or reconciles the existing post instead of sending a duplicate. The FINAL links the exact GOGIT network report and explicitly leaves wallet preparation, test ETH, simulation and deployment pending.

The producer only publishes fixed numeric results, controlled identifiers and source hashes. A failed command stops the run and leaves the previous report in place. Check the source commit before using any earlier result. GOGIT itself rejects `--publish`.

For STEP-02, `python3 -B tools/gogit_network.py` previews the read-only RPC check. `--publish` requires explicit authorization and writes the controlled network report to latest and immutable history. The `GOGIT` reader selects the validator for the step identified by latest. It never publishes and does not infer a wallet, funding or deployment status from a network PASS.

Before each Git write the tool verifies a timestamped Git bundle and its SHA-256 under the local Git directory. It checks staged paths and content, commits only the intended files, pushes a dedicated publication branch, opens a PR, waits for all three mandatory CI workflows through bounded REST polling, merges and verifies synchronization. Never force a push.

## Generic engine (STEP-03 onward)

PR #8 merged the generic engine after both Solidity and DEV-FLOW CI workflows passed. The implementation report is [available here](../reports/assistant-results/dev-flow-implementation.json). Use FHC2 and a clean, synchronized main checkout.

```bash
python3 -B tools/dev_flow_generic.py START-DEV-FLOW --step STEP-03
python3 -B tools/dev_flow_generic.py START-DEV-FLOW --step STEP-03 --publish
```

The second command is an explicitly authorized publication, not a preview. STEP-03 START is already recorded; repeating it should verify the existing receipt and matching remote post rather than create a duplicate.

FINAL uses `python3 -B tools/dev_flow_generic.py FINAL-DEV-FLOW --step STEP-03` and requires a registered acceptance validator. STEP-03 has a registered validator and a published FINAL receipt. The generic engine reads committed START drafts but does not yet pin their digests as the legacy engine does. Initial unit tests do not cover all publication and recovery scenarios. The reviewed STEP-03 to STEP-04 transition runs on FINAL or explicit ADVANCE. Reviewed transitions extend through STEP-06 to STEP-07. GOGIT dispatch supports STEP-01, STEP-02, STEP-06 and STEP-07 opening status. Unattended scheduling and universal step dispatch remain pending.

## Recovery

- Requests are reserved in `automation/dev-flow/requests/` before a GitHub mutation. Receipts in `automation/dev-flow/receipts/` record the request SHA-256, source commit, GitHub URL and timestamp after remote readback.
- A repeated command verifies the existing publication. After a lost response it can record a missing receipt only if the remote post matches exactly. A missing or ambiguous post with an existing request blocks further sends by default. Explicit START recovery with --resume requires operator review; never use it after an uncertain send without reconciliation.
- On a failed write or push, stop. Check the working tree, remote commit, request, thread and receipt. Preserve any unpushed commit. Do not remove the request or send a second post to work around an uncertain result.
- Review new step identifiers, the draft digest, the allowed metrics and test expectations together before extending this workflow to another step. A FINAL comment does not automatically close the GitHub thread.

THE KUZ NETWORK - KUSANAGI8200

## Reviewed lifecycle transition

`python3 -B tools/dev_flow_generic.py ADVANCE --step STEP-03 --publish` verifies or publishes FINAL, then verifies or publishes the reviewed STEP-04 START. Without `--publish`, it previews only. Unknown transitions fail closed. No blockchain operation is invoked. Future transitions require reviewed drafts and validators.

## Current checkpoint

STEP-06 FINAL and STEP-07 START are published. The current report is [KUZCOIN-07-START-001](../reports/assistant-results/history/KUZCOIN-07-START-001.json). The corrected transport waits up to 900 seconds for mandatory CI registration and completion, polling every 10 seconds. Failed or ambiguous checks block merging. PR #39 and the subsequent STEP-07 status publication passed. This does not authorize a transfer.

---

##### **`THE KUZ NETWORK - KUSANAGI8200 - @2026`**
