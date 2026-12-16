"""Verify deployed KUZCOIN without signing or broadcasting."""
import argparse
import json
import os
import re
import socket
import sys
from pathlib import Path

sys.dont_write_bytecode = True
import kuz_git as k

PRODUCER = Path("tools/gogit_contract.py")
REL = k.REPORTS / "history/KUZCOIN-06-CONTRACT-001.json"
RPC = "https://sepolia.base.org"
SUPPLY = 10_000_000 * 10**18
DEPLOYMENT = k.REPORTS / "step05-deployment-001.json"


def expected():
    return json.loads(k.committed(DEPLOYMENT))


def validate(report):
    dep = expected()
    source = report["source_commit"]
    k.check(re.fullmatch(r"[0-9a-f]{40}", source), "Invalid source commit")
    value = dict(schema_version=2, project="KUZCOIN", step="STEP-06",
                 step_id="KUZCOIN-06-CONTRACT-001", step_status="PASS",
                 next_action="STEP_06_FINAL_REVIEW", source_commit=source,
                 producer=str(PRODUCER), producer_sha256=k.sha(k.committed(PRODUCER, ref=source)),
                 chain_id=84532, contract_address=dep["contract_address"],
                 transaction_hash=dep["transaction_hash"], treasury_address=dep["treasury_address"],
                 name="KUZAI Coin", symbol="KUZ", decimals=18,
                 total_supply_raw=SUPPLY, treasury_balance_raw=SUPPLY,
                 runtime_match=True, receipt_status="SUCCESS",
                 explorer_source_verification="NOT_CHECKED", broadcast=False,
                 block_number=report["block_number"], runtime_sha256=report["runtime_sha256"])
    k.check(type(value["block_number"]) is int and value["block_number"] > 0
            and re.fullmatch(r"[0-9a-f]{64}", value["runtime_sha256"])
            and k.encode(value) == k.encode(report), "Invalid contract evidence")
    return value


def read_report():
    raw = k.committed(REL)
    report = validate(json.loads(raw))
    k.check(raw == k.encode(report), "Noncanonical evidence")
    origin = k.git("log", "-1", "--format=%H", "--", str(REL))
    k.check(k.git("rev-parse", origin + "^") == report["source_commit"]
            and k.git("rev-list", "--count", "HEAD", "--", str(REL)) == "1",
            "Invalid evidence lineage")
    return report


def rpc(method, *params):
    return json.loads(k.run("cast", "rpc", "--rpc-url", RPC, method, *params,
                            timeout=60))


def call(address, signature, block, *args):
    return k.run("cast", "call", address, signature, *args,
                 "--block", str(block), "--rpc-url", RPC, timeout=60).decode().strip()


def collect(head):
    dep = expected()
    address = dep["contract_address"]
    treasury = dep["treasury_address"]
    k.check(int(rpc("eth_chainId"), 16) == 84532, "Wrong chain")
    receipt = rpc("eth_getTransactionReceipt", dep["transaction_hash"])
    k.check(receipt["status"] == "0x1" and receipt["contractAddress"].lower() == address.lower()
            and receipt["transactionHash"].lower() == dep["transaction_hash"].lower()
            and receipt["from"].lower() == dep["deployer_address"].lower(), "Receipt mismatch")
    block = int(rpc("eth_blockNumber"), 16)
    k.check(block >= int(receipt["blockNumber"], 16), "Invalid block")
    code = rpc("eth_getCode", address, hex(block))
    k.check(re.fullmatch(r"0x(?:[0-9a-fA-F]{2})+", code), "Missing runtime")
    # Build in a disposable copy of the exact reviewed deployment source.
    import tempfile
    import subprocess
    with tempfile.TemporaryDirectory(prefix="kuzcoin-build-") as tmp:
        k.run("git", "clone", "--no-local", "--no-checkout", str(k.ROOT), tmp, timeout=180)
        subprocess.run(["git", "-C", tmp, "checkout", "--detach", dep["source_commit"]],
                       check=True, capture_output=True, timeout=90)
        dependency = k.ROOT / "lib/openzeppelin-contracts"
        revision = "c64a1edb67b6e3f4a15cca8909c9482ad33a02b0"
        k.check(dependency.is_dir(), "OpenZeppelin dependency missing")
        target = str(Path(tmp) / "lib/openzeppelin-contracts")
        k.run("git", "clone", "--no-local", "--no-checkout", str(dependency), target, timeout=180)
        k.run("git", "-C", target, "checkout", "--detach", revision, timeout=90)
        k.check(k.run("git", "-C", target, "rev-parse", "HEAD").decode().strip() == revision,
                "OpenZeppelin revision mismatch")
        k.check((Path(target) / "contracts/token/ERC20/ERC20.sol").is_file(),
                "OpenZeppelin ERC20 source missing")
        try:
            built = subprocess.run(["forge", "inspect", "src/KuzCoin.sol:KuzCoin", "deployedBytecode"],
                                   cwd=tmp, check=True, capture_output=True, timeout=180).stdout.decode().strip()
        except subprocess.CalledProcessError as exc:
            raise ValueError("Reviewed Foundry runtime build failed") from exc
    k.check(code.lower() == built.lower(), "Reviewed runtime mismatch")
    k.check(call(address, "name()(string)", block) == '"KUZAI Coin"'
            and call(address, "symbol()(string)", block) == '"KUZ"'
            and int(call(address, "decimals()(uint8)", block).split()[0]) == 18
            and int(call(address, "totalSupply()(uint256)", block).split()[0]) == SUPPLY
            and int(call(address, "balanceOf(address)(uint256)", block, treasury).split()[0]) == SUPPLY,
            "Token metadata or supply mismatch")
    return validate(dict(schema_version=2, project="KUZCOIN", step="STEP-06",
        step_id="KUZCOIN-06-CONTRACT-001", step_status="PASS", next_action="STEP_06_FINAL_REVIEW",
        source_commit=head, producer=str(PRODUCER), producer_sha256=k.sha(k.committed(PRODUCER)),
        chain_id=84532, contract_address=address, transaction_hash=dep["transaction_hash"],
        treasury_address=treasury, name="KUZAI Coin", symbol="KUZ", decimals=18,
        total_supply_raw=SUPPLY, treasury_balance_raw=SUPPLY, runtime_match=True,
        receipt_status="SUCCESS", explorer_source_verification="NOT_CHECKED", broadcast=False,
        block_number=block, runtime_sha256=k.sha(bytes.fromhex(code[2:]))))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--publish", action="store_true")
    args = parser.parse_args()
    k.check(socket.gethostname().split(".")[0] == "fhc2" and os.geteuid() == 0, "Wrong host or user")
    with k.lock():
        head = k.ready()
        k.check(not k.safe_path(REL).exists(), "Evidence already exists")
        if args.publish:
            k.test_flow()
        data = k.encode(collect(head))
        print(data.decode())
        if args.publish:
            k.publish_files(head, {REL: data, k.LATEST: data}, "gogit: verify STEP-06 contract")
            k.check(k.encode(read_report()) == k.committed(k.LATEST), "Latest differs")
            print("GOGIT=VERIFIED")


if __name__ == "__main__":
    k.execute(main)
