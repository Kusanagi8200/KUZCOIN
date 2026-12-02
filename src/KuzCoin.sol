// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

import {ERC20} from "@openzeppelin/contracts/token/ERC20/ERC20.sol";

/**
 * @title KuzCoin
 * @notice Laboratory ERC-20 token intended for Base Sepolia.
 * @dev Fixed initial supply of 10 million tokens, minted once in the constructor.
 *      No public or external mint/burn functions and no owner privileges.
 *      The contract is neither a proxy nor upgradeable.
 */
contract KuzCoin is ERC20 {
    uint256 public constant INITIAL_SUPPLY = 10_000_000 * 10 ** 18;

    error InvalidTreasury();

    /**
     * @param treasury Public wallet address receiving the entire initial supply.
     */
    constructor(address treasury) ERC20("KUZAI Coin", "KUZ") {
        if (treasury == address(0)) revert InvalidTreasury();
        _mint(treasury, INITIAL_SUPPLY);
    }
}
