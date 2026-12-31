import numpy as np

from src.market import (
    generate_price_path,
    calculate_intensity,
    generate_execution_events
)


def test_price_path_has_correct_length():
    """The generated path should contain n_steps price observations."""

    rng = np.random.default_rng(42)

    prices = generate_price_path(
        initial_price=100,
        volatility=0.20,
        drift=0,
        dt=1 / (252 * 1000),
        n_steps=1001,
        rng=rng
    )

    assert len(prices) == 1001


def test_price_path_starts_at_initial_price():
    """The first observation must equal the initial price."""

    rng = np.random.default_rng(42)

    prices = generate_price_path(
        initial_price=100,
        volatility=0.20,
        drift=0,
        dt=1 / (252 * 1000),
        n_steps=1001,
        rng=rng
    )

    assert prices[0] == 100


def test_price_path_is_positive():
    """GBM should produce strictly positive prices."""

    rng = np.random.default_rng(42)

    prices = generate_price_path(
        initial_price=100,
        volatility=0.20,
        drift=0,
        dt=1 / (252 * 1000),
        n_steps=1001,
        rng=rng
    )

    assert np.all(prices > 0)


def test_price_path_is_reproducible():
    """The same random seed should produce the same price path."""

    rng_1 = np.random.default_rng(42)
    rng_2 = np.random.default_rng(42)

    prices_1 = generate_price_path(rng=rng_1)
    prices_2 = generate_price_path(rng=rng_2)

    np.testing.assert_array_equal(prices_1, prices_2)


def test_different_seeds_produce_different_paths():
    """Different seeds should generally produce different paths."""

    prices_1 = generate_price_path(
        rng=np.random.default_rng(42)
    )

    prices_2 = generate_price_path(
        rng=np.random.default_rng(43)
    )

    assert not np.array_equal(prices_1, prices_2)


def test_intensity_at_zero_distance():
    """At zero quote distance, intensity should equal baseline intensity."""

    intensity = calculate_intensity(
        baseline_intensity=10,
        sensitivity=5,
        delta=0
    )

    assert np.isclose(intensity, 10)


def test_intensity_decreases_with_quote_distance():
    """Arrival intensity should decrease as quote distance increases."""

    intensity_near = calculate_intensity(10, 5, 0.05)
    intensity_far = calculate_intensity(10, 5, 0.20)

    assert intensity_near > intensity_far


def test_intensity_matches_exponential_model():
    """Check the implementation against the specified equation."""

    A = 10
    k = 5
    delta = 0.10

    expected = A * np.exp(-k * delta)

    actual = calculate_intensity(A, k, delta)

    assert np.isclose(actual, expected)


def test_execution_events_are_boolean():
    """Execution events should be Boolean values."""

    rng = np.random.default_rng(42)

    bid, ask = generate_execution_events(
        lambda_bid=5,
        lambda_ask=5,
        dt=0.001,
        rng=rng
    )

    assert isinstance(bid, (bool, np.bool_))
    assert isinstance(ask, (bool, np.bool_))


def test_zero_intensity_produces_no_executions():
    """An arrival intensity of zero must produce no executions."""

    rng = np.random.default_rng(42)

    for _ in range(100):
        bid, ask = generate_execution_events(
            lambda_bid=0,
            lambda_ask=0,
            dt=0.001,
            rng=rng
        )

        assert bid is False
        assert ask is False


def test_very_high_intensity_produces_executions():
    """Very high intensity should make execution probabilities approach one."""

    rng = np.random.default_rng(42)

    bid, ask = generate_execution_events(
        lambda_bid=1e6,
        lambda_ask=1e6,
        dt=0.001,
        rng=rng
    )

    assert bid is True
    assert ask is True
