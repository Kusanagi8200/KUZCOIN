// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

import {ERC20} from "@openzeppelin/contracts/token/ERC20/ERC20.sol";

/**
 * @title KuzCoin
 * @notice Jeton ERC-20 de laboratoire, destiné à Base Sepolia.
 * @dev Offre initiale de 10 millions, créée une seule fois dans le constructeur.
 *      Aucune fonction publique ou externe de mint/burn, aucun privilège d'owner.
 *      Le contrat n'est ni proxy ni upgradeable.
 */
contract KuzCoin is ERC20 {
    uint256 public constant INITIAL_SUPPLY = 10_000_000 * 10 ** 18;

    error InvalidTreasury();

    /**
     * @param treasury Adresse publique qui reçoit l'intégralité de l'offre initiale.
     */
    constructor(address treasury) ERC20("KUZAI Coin", "KUZ") {
        if (treasury == address(0)) revert InvalidTreasury();
        _mint(treasury, INITIAL_SUPPLY);
    }
}
