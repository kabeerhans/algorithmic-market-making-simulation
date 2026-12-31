import numpy as np

from src.simulation import inventory_update


def test_bid_execution_increases_inventory():
    """Buying one unit should increase inventory by one."""

    inventory, cash = inventory_update(
        inventory=0,
        cash=10000,
        bid_price=99.90,
        ask_price=100.10,
        bid_executed=True,
        ask_executed=False
    )

    assert inventory == 1


def test_bid_execution_reduces_cash():
    """Buying one unit should reduce cash by the bid price."""

    inventory, cash = inventory_update(
        inventory=0,
        cash=10000,
        bid_price=99.90,
        ask_price=100.10,
        bid_executed=True,
        ask_executed=False
    )

    assert np.isclose(cash, 9900.10)


def test_ask_execution_decreases_inventory():
    """Selling one unit should decrease inventory by one."""

    inventory, cash = inventory_update(
        inventory=0,
        cash=10000,
        bid_price=99.90,
        ask_price=100.10,
        bid_executed=False,
        ask_executed=True
    )

    assert inventory == -1


def test_ask_execution_increases_cash():
    """Selling one unit should increase cash by the ask price."""

    inventory, cash = inventory_update(
        inventory=0,
        cash=10000,
        bid_price=99.90,
        ask_price=100.10,
        bid_executed=False,
        ask_executed=True
    )

    assert np.isclose(cash, 10100.10)


def test_no_execution_leaves_portfolio_unchanged():
    """Without executions, neither cash nor inventory should change."""

    inventory, cash = inventory_update(
        inventory=5,
        cash=9500,
        bid_price=99.90,
        ask_price=100.10,
        bid_executed=False,
        ask_executed=False
    )

    assert inventory == 5
    assert cash == 9500


def test_simultaneous_executions():
    """
    Simultaneous buying and selling should leave inventory unchanged.
    Cash should increase by the quoted spread.
    """

    inventory, cash = inventory_update(
        inventory=0,
        cash=10000,
        bid_price=99.90,
        ask_price=100.10,
        bid_executed=True,
        ask_executed=True
    )

    assert inventory == 0
    assert np.isclose(cash, 10000.20)


def test_inventory_update_from_existing_position():
    """Portfolio accounting should work with non-zero initial inventory."""

    inventory, cash = inventory_update(
        inventory=3,
        cash=9700,
        bid_price=99.90,
        ask_price=100.10,
        bid_executed=False,
        ask_executed=True
    )

    assert inventory == 2
    assert np.isclose(cash, 9800.10)


def test_mark_to_market_wealth_accounting():
    """
    Wealth should equal cash plus inventory multiplied by
    the current mid-price.
    """

    inventory = 2
    cash = 9800
    mid_price = 101

    wealth = cash + inventory * mid_price

    assert np.isclose(wealth, 10002)


def test_pnl_is_relative_to_initial_capital():
    """PnL should be measured relative to initial wealth."""

    initial_cash = 10000
    final_wealth = 10002

    final_pnl = final_wealth - initial_cash

    assert np.isclose(final_pnl, 2)
