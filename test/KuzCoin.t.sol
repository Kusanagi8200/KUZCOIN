// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

import {Test} from "forge-std/Test.sol";
import {KuzCoin} from "../src/KuzCoin.sol";

contract KuzCoinTest is Test {
    KuzCoin internal coin;

    address internal treasury = makeAddr("treasury");
    address internal alice = makeAddr("alice");
    address internal bob = makeAddr("bob");

    uint256 internal constant SUPPLY = 10_000_000 * 1e18;

    function setUp() public {
        coin = new KuzCoin(treasury);
    }

    function testMetadata() public view {
        assertEq(coin.name(), "KUZAI Coin");
        assertEq(coin.symbol(), "KUZ");
        assertEq(coin.decimals(), 18);
    }

    function testInitialSupplyIsHeldByTreasury() public view {
        assertEq(coin.INITIAL_SUPPLY(), SUPPLY);
        assertEq(coin.totalSupply(), SUPPLY);
        assertEq(coin.balanceOf(treasury), SUPPLY);
        assertEq(coin.balanceOf(alice), 0);
    }

    function testTreasuryCannotBeZero() public {
        vm.expectRevert(KuzCoin.InvalidTreasury.selector);
        new KuzCoin(address(0));
    }

    function testFreeTransferBetweenWallets() public {
        vm.prank(treasury);
        assertTrue(coin.transfer(alice, 250 * 1e18));

        assertEq(coin.balanceOf(treasury), SUPPLY - 250 * 1e18);
        assertEq(coin.balanceOf(alice), 250 * 1e18);

        vm.prank(alice);
        assertTrue(coin.transfer(bob, 50 * 1e18));

        assertEq(coin.balanceOf(alice), 200 * 1e18);
        assertEq(coin.balanceOf(bob), 50 * 1e18);
        assertEq(coin.totalSupply(), SUPPLY);
    }

    function testInsufficientBalanceReverts() public {
        vm.prank(alice);
        vm.expectRevert();
        coin.transfer(bob, 1 * 1e18);
    }

    function testTransferFromWithApproval() public {
        vm.prank(treasury);
        coin.approve(alice, 10 * 1e18);

        vm.prank(alice);
        assertTrue(coin.transferFrom(treasury, bob, 10 * 1e18));

        assertEq(coin.balanceOf(bob), 10 * 1e18);
        assertEq(coin.allowance(treasury, alice), 0);
        assertEq(coin.totalSupply(), SUPPLY);
    }

    function testFuzzTreasuryTransferPreservesSupply(uint96 rawAmount) public {
        uint256 amount = bound(uint256(rawAmount), 0, SUPPLY);

        vm.prank(treasury);
        coin.transfer(alice, amount);

        assertEq(coin.balanceOf(alice), amount);
        assertEq(coin.balanceOf(treasury), SUPPLY - amount);
        assertEq(coin.totalSupply(), SUPPLY);
    }
}
