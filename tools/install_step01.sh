#!/usr/bin/env bash
# FHC2 setup only. Run in a new Bash process, do not source this installer.
set -Eeuo pipefail
umask 077
echo '##### SECTION RESULTS FOR ASSISTANT ######'
echo STEP_ID=KUZCOIN-01-FHC2-SETUP-001
trap 'printf "STEP_STATUS=STOP\nPHASE=%s\nLINE=%s\n" "$phase" "$LINENO"' ERR
phase=PREFLIGHT
test "$(hostname -s):$EUID:$(uname -m)" = fhc2:0:x86_64
python3 -c 'import sys; sys.exit(sys.version_info < (3,11))'
for tool in gh git tar curl sha256sum; do command -v "$tool" >/dev/null; done
test "$(gh api --hostname github.com user --jq .login)" = Kusanagi8200
base=/root/GitHub-KUZCOIN
mkdir "$base"; cd "$base"
phase=CLONE
export GIT_TERMINAL_PROMPT=0 GH_PROMPT_DISABLED=1
git clone -q -b main https://github.com/Kusanagi8200/KUZCOIN.git KUZCOIN
test "$(git -C KUZCOIN rev-parse HEAD)" = 5d0e082b2c5a338f644019185b954a6b461e902b
test "$(git -C KUZCOIN rev-parse HEAD^{tree})" = 19d27b1808491f56ad786a9737c5f9b44ca75ff3
phase=BACKUP
b="$base/KUZCOIN-$(date -u +%Y%m%dT%H%M%SZ).bundle"
git -C KUZCOIN bundle create "$b" --all
git -C KUZCOIN bundle verify "$b" >/dev/null
sha256sum "$b" > "$b.sha256"; sha256sum -c "$b.sha256"
phase=TOOLCHAIN
mkdir bin
curl -qfsSL --proto '=https' --proto-redir '=https' --retry 2 -o foundry.tgz https://github.com/foundry-rs/foundry/releases/download/v1.10.1/foundry_v1.10.1_linux_amd64.tar.gz
echo '577ba5548f74748c7e75bd324a98084b8812b1a34001b5c9527c832975ad06bc  foundry.tgz' | sha256sum -c -
tar -xzf foundry.tgz -C bin --no-same-owner --no-anchored forge cast anvil
curl -qfsSL --proto '=https' --proto-redir '=https' --retry 2 -o bin/solc 'https://binaries.soliditylang.org/linux-amd64/solc-linux-amd64-v0.8.24+commit.e11b9ed9'
echo 'fb03a29a517452b9f12bcf459ef37d0a543765bb3bbc911e70a87d6a37c30d5f  bin/solc' | sha256sum -c -
chmod 700 bin/{forge,cast,anvil,solc}
printf '%s\n' 'export PATH="/root/GitHub-KUZCOIN/bin:$PATH"' 'export FOUNDRY_SOLC=/root/GitHub-KUZCOIN/bin/solc' 'cd /root/GitHub-KUZCOIN/KUZCOIN' > activate
source "$base/activate"
phase=DEPENDENCIES
git -c advice.detachedHead=false clone -q --depth 1 -b v1.9.7 https://github.com/foundry-rs/forge-std.git lib/forge-std
test "$(git -C lib/forge-std rev-parse HEAD)" = 77041d2ce690e692d6e03cc812b57d1ddaa4d505
git -c advice.detachedHead=false clone -q --depth 1 -b v5.4.0 https://github.com/OpenZeppelin/openzeppelin-contracts.git lib/openzeppelin-contracts
test "$(git -C lib/openzeppelin-contracts rev-parse HEAD)" = c64a1edb67b6e3f4a15cca8909c9482ad33a02b0
phase=VERIFY
sha256sum "$base/bin/"{forge,cast,anvil,solc} > "$base/tools.sha256"
sha256sum -c "$base/tools.sha256"
for tool in forge cast anvil solc; do "$base/bin/$tool" --version | sed -n '1,2p'; done
status=$(git status --porcelain); test -z "$status"
test "$(git rev-parse HEAD)" = "$(git ls-remote origin refs/heads/main | cut -f1)"
python3 -B tools/dev_flow.py GOGIT >/dev/null
echo GOGIT_READ=PASS
echo WORKTREE=CLEAN
echo HEAD="$(git rev-parse HEAD)"
echo STEP_STATUS=INSTALLED
echo NEXT_ACTION=STEP_01_TESTS
