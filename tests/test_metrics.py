import numpy as np

from src.metrics import calculate_performance_metrics


def test_final_pnl():
    """Final PnL should equal the final value in PnL history."""

    metrics = calculate_performance_metrics(
        PnL_history=[1, 2, 3],
        inventory_history=[1, 2, 1],
        bid_executions=[True, True, False],
        ask_executions=[False, False, True],
        wealth_history=[10000, 10001, 10002, 10003],
        steps_per_day=3,
        simulation_days=1
    )

    assert metrics["final_PnL"] == 3


def test_maximum_inventory():
    """Maximum inventory should be the largest absolute position."""

    metrics = calculate_performance_metrics(
        PnL_history=[1, 2, 3],
        inventory_history=[1, -3, 2],
        bid_executions=[True, False, True],
        ask_executions=[False, True, False],
        wealth_history=[10000, 10001, 10002, 10003],
        steps_per_day=3,
        simulation_days=1
    )

    assert metrics["max_inventory"] == 3


def test_execution_frequency():
    """Execution frequency should count both bid and ask executions."""

    metrics = calculate_performance_metrics(
        PnL_history=[1, 2, 3],
        inventory_history=[1, 0, -1],
        bid_executions=[True, True, False],
        ask_executions=[False, True, True],
        wealth_history=[10000, 10001, 10002, 10003],
        steps_per_day=3,
        simulation_days=1
    )

    assert metrics["execution_frequency"] == 4


def test_execution_frequency_over_multiple_days():
    """Execution frequency should be total executions divided by days."""

    metrics = calculate_performance_metrics(
        PnL_history=[1, 2, 3],
        inventory_history=[1, 0, -1],
        bid_executions=[True, True, False],
        ask_executions=[False, True, True],
        wealth_history=[10000, 10001, 10002, 10003],
        steps_per_day=3,
        simulation_days=2
    )

    assert metrics["execution_frequency"] == 2


def test_max_drawdown():
    """Maximum drawdown should be the largest peak-to-trough decline."""

    metrics = calculate_performance_metrics(
        PnL_history=[10, 5, 8, 2],
        inventory_history=[1, 2, 1, 0],
        bid_executions=[True, True, False, False],
        ask_executions=[False, False, True, True],
        wealth_history=[10000, 11000, 10500, 10800, 10200],
        steps_per_day=4,
        simulation_days=1
    )

    expected_drawdown = (11000 - 10200) / 11000

    assert np.isclose(
        metrics["max_drawdown"],
        expected_drawdown
    )


def test_zero_drawdown_for_monotonically_increasing_wealth():
    """Wealth that never falls below its previous peak has zero drawdown."""

    metrics = calculate_performance_metrics(
        PnL_history=[1, 2, 3],
        inventory_history=[1, 2, 3],
        bid_executions=[True, True, True],
        ask_executions=[False, False, False],
        wealth_history=[10000, 10001, 10002, 10003],
        steps_per_day=3,
        simulation_days=1
    )

    assert np.isclose(metrics["max_drawdown"], 0)


def test_drawdown_is_non_negative():
    """Drawdown should be expressed as a positive magnitude."""

    metrics = calculate_performance_metrics(
        PnL_history=[1, -2, 3],
        inventory_history=[1, 2, 1],
        bid_executions=[True, True, False],
        ask_executions=[False, False, True],
        wealth_history=[10000, 10001, 9998, 10003],
        steps_per_day=3,
        simulation_days=1
    )

    assert metrics["max_drawdown"] >= 0


def test_metrics_return_expected_keys():
    """The metrics dictionary should contain all expected outputs."""

    metrics = calculate_performance_metrics(
        PnL_history=[1, 2, 3],
        inventory_history=[1, 2, 1],
        bid_executions=[True, False, True],
        ask_executions=[False, True, False],
        wealth_history=[10000, 10001, 10002, 10003],
        steps_per_day=3,
        simulation_days=1
    )

    expected_keys = {
        "final_PnL",
        "max_inventory",
        "execution_frequency",
        "max_drawdown"
    }

    assert set(metrics.keys()) == expected_keys
