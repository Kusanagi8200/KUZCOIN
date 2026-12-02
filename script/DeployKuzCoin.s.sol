// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

import {Script} from "forge-std/Script.sol";
import {KuzCoin} from "../src/KuzCoin.sol";

/**
 * @notice Deploy KUZAI Coin ONLY to Base Sepolia.
 * @dev Reads a public treasury address from KUZ_TREASURY_ADDRESS.
 *      Signing is delegated to the Foundry CLI (--account encrypted keystore).
 */
contract DeployKuzCoin is Script {
    uint256 internal constant BASE_SEPOLIA_CHAIN_ID = 84532;

    function run() external returns (KuzCoin token) {
        require(block.chainid == BASE_SEPOLIA_CHAIN_ID, "KUZCOIN: Base Sepolia only");

        address treasury = vm.envAddress("KUZ_TREASURY_ADDRESS");
        require(treasury != address(0), "KUZCOIN: treasury is zero");

        vm.startBroadcast();
        token = new KuzCoin(treasury);
        vm.stopBroadcast();
    }
}
