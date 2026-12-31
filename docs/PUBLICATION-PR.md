# Publication through pull requests

The publication transport uses merge commits and requires successful php, offline-tests and solidity checks before requesting a merge. It never pushes directly to main.

Keep the main ruleset disabled until the migration is validated on FHC2. Do not enable bypass permissions. Existing standalone shell report publishers must also be migrated before enforcement.

A pending publication journal in the Git directory blocks new publication attempts. Run python3 -B tools/recover_publication.py for inspection. Use --apply only after reviewing the verified merged PR. Recovery does not create PRs or Discussions. If the PR is missing, open, closed without merge, or main advanced, stop and inspect manually.

A recovered request without a corresponding Discussion is ambiguous. Do not retry publication blindly. Review the remote Discussion and request before proceeding.

Live acceptance requires a reviewed non-sensitive test report, successful CI, verified merge lineage, clean synchronized main and a verified recovery exercise. Offline CI is not evidence of live acceptance.

## Mandatory GOGIT reporting

Every operational step requiring assistant review must publish a sanitized, schema-validated report with step_id, step_status and next_action, including applicable backup, test and Git synchronization results. Preserve immutable history and update reports/assistant-results/latest.json through the verified publication transport. Never include credentials, private paths or raw terminal output. GOGIT is a read-only review command, not authorization for further mutations. If publication fails, stop and report the failure locally; do not recursively attempt publication or claim a verified result. During transport bootstrap or recovery, local feedback is permitted when the reporting channel is unavailable.

---

##### **`THE KUZ NETWORK - KUSANAGI8200 - @2027`**
