# KUZCOIN Wallet Manager

FHC2 private dashboard, initial read-only release. PHP requires curl; exact arithmetic uses native PHP. Serve only public/. The requested FHC2 LAN endpoint is 10.47.14.19:8891; restrict access to the authorized LAN and require authentication before LAN deployment. HTTPS is required before signing. Do not expose this release to the Internet. No keystore access is required. Balances use a common block snapshot and exact decimal arithmetic. Explorer links provide transaction history externally.

Full management target: authenticated operator sessions, CSRF protection, isolated signing backend, explicit transaction confirmation, fee simulation, durable idempotency and receipt reconciliation. Signing and transfers are not implemented in this release. Never grant the web user access to root secrets.

---

##### **`THE KUZ NETWORK - KUSANAGI8200 - @2027`**
