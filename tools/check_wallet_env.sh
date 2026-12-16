#!/usr/bin/env bash
# Read-only authentication check for dedicated FHC2 testnet wallets.
set -euo pipefail
set +x
umask 077
[[ "$(hostname -s)" = fhc2 && "$(id -u)" = 0 ]]
export PATH="/root/GitHub-KUZCOIN/bin:$PATH"
dir=/root/.config/kuzcoin
env_file="$dir/.env"
[[ ! -L "$dir" && ! -L "$env_file" && -f "$env_file" ]]
[[ "$(stat -c '%a:%u' "$dir")" = 700:0 ]]
[[ "$(stat -c '%a:%u' "$env_file")" = 600:0 ]]
# The root-owned file is trusted shell configuration.
source "$env_file"
: "${KUZ_DEPLOYER_PASSWORD:?Missing deployer password}"
: "${KUZ_TREASURY_PASSWORD:?Missing treasury password}"
tmp=$(mktemp -d /dev/shm/kuzcoin-auth.XXXXXXXX)
trap 'rm -rf -- "$tmp"' EXIT
printf '%s' "$KUZ_DEPLOYER_PASSWORD" > "$tmp/deployer"
printf '%s' "$KUZ_TREASURY_PASSWORD" > "$tmp/treasury"
unset KUZ_DEPLOYER_PASSWORD KUZ_TREASURY_PASSWORD
for role in deployer treasury; do
    key="/root/.foundry/keystores/kuzcoin-$role"
    [[ ! -L "$key" && -f "$key" ]]
    [[ "$(stat -c '%a:%u' "$key")" = 600:0 ]]
    address=$(cast wallet address --account "kuzcoin-$role" --password-file "$tmp/$role")
    case "$role" in
        deployer) expected=0x3697940a64ef8283f0edf7e113ab91733a196a56 ;;
        treasury) expected=0x28d79036b84375caad107a1554bac28d0cd7e085 ;;
    esac
    [[ "${address,,}" = "$expected" ]]
    printf '%s_AUTH=PASS\n' "${role^^}"
done
echo ENV_AUTHENTICATION=PASS
