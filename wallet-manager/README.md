# KUZCOIN Wallet Manager

FHC2 private dashboard, initial read-only release. PHP requires curl and bcmath. Serve only public/ and bind to loopback for SSH tunnel access. Do not expose this release on a public interface. No keystore access is required. Balances use a common block snapshot and exact decimal arithmetic. Explorer links provide transaction history externally.

Full management target: authenticated operator sessions, CSRF protection, isolated signing backend, explicit transaction confirmation, fee simulation, durable idempotency and receipt reconciliation. Signing and transfers are not implemented in this release. Never grant the web user access to root secrets.
