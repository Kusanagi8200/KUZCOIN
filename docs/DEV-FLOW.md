# KUZCOIN development log

This first release covers STEP-01, local Foundry validation. Each step has one GitHub discussion in **Development Log**. START opens the thread. FINAL adds one evidence-based comment to that thread. No posts are sent to LinkedIn, YouTube or other repositories. No private keys, deployments or on-chain transactions are involved.

## Read results

In chat, **GOGIT** means to read and analyse [latest.json](../reports/assistant-results/latest.json), check its matching [history entry](../reports/assistant-results/history) and inspect the relevant Git and CI state. It grants no write permission. KUZ Result is an optional capture utility and is not required.

The [operator preflight](../reports/assistant-results/history/KUZCOIN-01-FHC2-PREFLIGHT-001.json) records a bounded search and executable availability in the current shell. Zero means the check did not find the item in scope. It cannot establish that the tool is absent elsewhere. The CI results are from a different machine and cannot close this step.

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

The producer only publishes fixed numeric results, controlled identifiers and source hashes. A failed command stops the run and leaves the previous report in place. Check the source commit before using any earlier result. GOGIT itself rejects `--publish`.

Before each Git write the tool verifies a timestamped Git bundle and its SHA-256 under the local Git directory. It checks staged paths and content, commits only the intended files, performs a normal push and checks synchronization. A branch rule that disallows direct pushes will block publication. Never force a push.

## Recovery

- Requests are reserved in `automation/dev-flow/requests/` before a GitHub mutation. Receipts in `automation/dev-flow/receipts/` record the request SHA-256, source commit, GitHub URL and timestamp after remote readback.
- A repeated command verifies the existing publication. After a lost response it can record a missing receipt only if the remote post matches exactly. A missing or ambiguous post with an existing request blocks further sends.
- On a failed write or push, stop. Check the working tree, remote commit, request, thread and receipt. Preserve any unpushed commit. Do not remove the request or send a second post to work around an uncertain result.
- Review new step identifiers, the draft digest, the allowed metrics and test expectations together before extending this workflow to another step. A FINAL comment does not automatically close the GitHub thread.

THE KUZ NETWORK - KUSANAGI8200
