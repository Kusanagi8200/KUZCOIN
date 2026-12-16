# KUZCOIN development log

The START/FINAL Discussion workflow covers STEP-01 local Foundry validation and the bounded STEP-02 Base Sepolia network checkpoint. Each uses one GitHub discussion in **Development Log**: START opens the thread and FINAL adds one evidence-based comment. No posts are sent to LinkedIn, YouTube or other repositories. No private keys, deployments or on-chain transactions are involved.

STEP-01 START and FINAL are published with matching receipts. A separate [STEP-02 network producer](STEP-02-GOGIT.md) has published a sanitized Base Sepolia chain-ID report. The STEP-02 Discussion draft explicitly states that its START is a retrospective audit entry because the check finished before the thread opened. Its FINAL closes only the read-only network checkpoint; wallets and funding remain pending. A STEP-02 Discussion post must not be reported as published until its remote post and matching receipt are verified.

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

For the already completed network checkpoint, review [the STEP-02 opening](discussions/steps/STEP-02-start.md), then run `python3 -B tools/dev_flow_network.py START-DEV-FLOW` and `python3 -B tools/dev_flow_network.py FINAL-DEV-FLOW` one at a time. Each preview is read-only. Add `--publish` only to an authorized command. The new flow reserves one request, verifies one post in the same Development Log thread, and records a matching receipt. A retry verifies or reconciles the existing post instead of sending a duplicate. The FINAL links the exact GOGIT network report and explicitly leaves wallet preparation, test ETH, simulation and deployment pending.

The producer only publishes fixed numeric results, controlled identifiers and source hashes. A failed command stops the run and leaves the previous report in place. Check the source commit before using any earlier result. GOGIT itself rejects `--publish`.

For STEP-02, `python3 -B tools/gogit_network.py` previews the read-only RPC check. `--publish` requires explicit authorization and writes the controlled network report to latest and immutable history. The `GOGIT` reader selects the validator for the step identified by latest. It never publishes and does not infer a wallet, funding or deployment status from a network PASS.

Before each Git write the tool verifies a timestamped Git bundle and its SHA-256 under the local Git directory. It checks staged paths and content, commits only the intended files, performs a normal push and checks synchronization. A branch rule that disallows direct pushes will block publication. Never force a push.

## Recovery

- Requests are reserved in `automation/dev-flow/requests/` before a GitHub mutation. Receipts in `automation/dev-flow/receipts/` record the request SHA-256, source commit, GitHub URL and timestamp after remote readback.
- A repeated command verifies the existing publication. After a lost response it can record a missing receipt only if the remote post matches exactly. A missing or ambiguous post with an existing request blocks further sends.
- On a failed write or push, stop. Check the working tree, remote commit, request, thread and receipt. Preserve any unpushed commit. Do not remove the request or send a second post to work around an uncertain result.
- Review new step identifiers, the draft digest, the allowed metrics and test expectations together before extending this workflow to another step. A FINAL comment does not automatically close the GitHub thread.

THE KUZ NETWORK - KUSANAGI8200
