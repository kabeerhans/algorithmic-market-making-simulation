import numpy as np

from src.strategies import (
    fixed_spread_strategy,
    inventory_aware_strategy,
    volatility_sensitive_strategy
)


@pytest.fixture
def parameters():
    return {
        "base_half_spread": 0.10,
        "baseline_volatility": 0.20,
        "volatility_sensitivity": 0.50,
        "inventory_sensitivity": 0.02,
        "minimum_half_spread": 0.02
    }


def test_fixed_spread_is_symmetric(parameters):
    """Fixed-spread quotes should be symmetric around the mid-price."""

    mid_price = 100

    bid, ask = fixed_spread_strategy(
        mid_price, 0, 0.20, parameters
    )

    assert np.isclose((bid + ask) / 2, mid_price)
    assert np.isclose(ask - mid_price, 0.10)
    assert np.isclose(mid_price - bid, 0.10)


def test_fixed_spread_is_independent_of_inventory(parameters):
    """Inventory should not affect fixed-spread quotes."""

    quotes_1 = fixed_spread_strategy(
        100, 0, 0.20, parameters
    )

    quotes_2 = fixed_spread_strategy(
        100, 10, 0.40, parameters
    )

    np.testing.assert_allclose(quotes_1, quotes_2)


def test_inventory_aware_quotes_shift_down_with_positive_inventory(parameters):
    """Positive inventory should shift both quotes downwards."""

    mid_price = 100
    inventory = 5

    bid, ask = inventory_aware_strategy(
        mid_price, inventory, 0.20, parameters
    )

    expected_reservation_price = (
        mid_price
        - parameters["inventory_sensitivity"] * inventory
    )

    assert np.isclose((bid + ask) / 2, expected_reservation_price)


def test_inventory_aware_quotes_shift_up_with_negative_inventory(parameters):
    """Negative inventory should shift both quotes upwards."""

    mid_price = 100
    inventory = -5

    bid, ask = inventory_aware_strategy(
        mid_price, inventory, 0.20, parameters
    )

    expected_reservation_price = (
        mid_price
        - parameters["inventory_sensitivity"] * inventory
    )

    assert np.isclose((bid + ask) / 2, expected_reservation_price)


def test_inventory_aware_spread_remains_constant(parameters):
    """Inventory should shift the reservation price, not the spread."""

    bid_1, ask_1 = inventory_aware_strategy(
        100, 0, 0.20, parameters
    )

    bid_2, ask_2 = inventory_aware_strategy(
        100, 5, 0.20, parameters
    )

    assert np.isclose(ask_1 - bid_1, ask_2 - bid_2)


def test_volatility_sensitive_matches_inventory_aware_at_baseline(parameters):
    """
    At reference volatility, volatility-sensitive quoting should
    match inventory-aware quoting.
    """

    mid_price = 100
    inventory = 5
    volatility = parameters["baseline_volatility"]

    inventory_quotes = inventory_aware_strategy(
        mid_price, inventory, volatility, parameters
    )

    volatility_quotes = volatility_sensitive_strategy(
        mid_price, inventory, volatility, parameters
    )

    np.testing.assert_allclose(
        inventory_quotes,
        volatility_quotes
    )


def test_volatility_sensitive_spread_increases_with_volatility(parameters):
    """Higher volatility should widen the half-spread when beta > 0."""

    mid_price = 100
    inventory = 0

    low_volatility_quotes = volatility_sensitive_strategy(
        mid_price, inventory, 0.20, parameters
    )

    high_volatility_quotes = volatility_sensitive_strategy(
        mid_price, inventory, 0.40, parameters
    )

    low_spread = low_volatility_quotes[1] - low_volatility_quotes[0]
    high_spread = high_volatility_quotes[1] - high_volatility_quotes[0]

    assert high_spread > low_spread


def test_volatility_sensitive_spread_respects_minimum(parameters):
    """The half-spread must never fall below the configured minimum."""

    parameters["volatility_sensitivity"] = 2.0

    bid, ask = volatility_sensitive_strategy(
        100, 0, 0.01, parameters
    )

    half_spread = (ask - bid) / 2

    assert half_spread >= parameters["minimum_half_spread"]


def test_zero_volatility_sensitivity_matches_inventory_aware(parameters):
    """Beta = 0 should eliminate the volatility adjustment."""

    parameters["volatility_sensitivity"] = 0

    inventory_quotes = inventory_aware_strategy(
        100, 5, 0.40, parameters
    )

    volatility_quotes = volatility_sensitive_strategy(
        100, 5, 0.40, parameters
    )

    np.testing.assert_allclose(
        inventory_quotes,
        volatility_quotes
    )
