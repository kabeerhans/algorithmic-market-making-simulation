# Baseline Experiment

# Running Baseline Simulations 

import matplotlib.pyplot as plt


def run_baseline_experiment(volatility, N_simulations=500):

    results = {}

    # Use the same parameter settings as baseline
    parameters = {
        "base_half_spread": 0.10,
        "baseline_volatility": 0.20,
        "volatility_sensitivity": 0.50,
        "inventory_sensitivity": 0.02,
        "minimum_half_spread": 0.02
    }

    # Generate random seeds for this experiment
    seed_sequence = np.random.SeedSequence(seed)
    simulation_seeds = seed_sequence.spawn(N_simulations)

    for strategy_name, strategy_func in strategies.items():

        strategy_results = []

        for sim in range(N_simulations):

            price_seed, execution_seed = (
                simulation_seeds[sim].generate_state(2)
            )

            price_rng = np.random.default_rng(price_seed)
            execution_rng = np.random.default_rng(execution_seed)

            # Generate price path using the current volatility
            final_prices = generate_price_path(
                initial_price=initial_price,
                volatility=volatility,
                drift=drift,
                dt=dt,
                n_steps=n_steps,
                rng=price_rng
            )

            # Reset portfolio
            inventory = 0
            cash = 10000

            PnL_history = []
            inventory_history = []
            wealth_history = [10000]

            bid_executions = []
            ask_executions = []

            for i in range(steps_per_day):

                mid_price = final_prices[i]

                bid_price, ask_price = strategy_func(
                    mid_price,
                    inventory,
                    volatility,
                    parameters
                )

                delta_bid = mid_price - bid_price
                delta_ask = ask_price - mid_price

                lambda_bid = calculate_intensity(A, k, delta_bid)
                lambda_ask = calculate_intensity(A, k, delta_ask)

                bid_executed, ask_executed = generate_execution_events(
                    lambda_bid,
                    lambda_ask,
                    dt_day,
                    execution_rng
                )

                bid_executions.append(bid_executed)
                ask_executions.append(ask_executed)

                inventory, cash = inventory_update(
                    inventory,
                    cash,
                    bid_price,
                    ask_price,
                    bid_executed,
                    ask_executed
                )

                wealth = cash + inventory * final_prices[i + 1]
                PnL = wealth - 10000

                wealth_history.append(wealth)
                PnL_history.append(PnL)
                inventory_history.append(inventory)

            metrics = calculate_performance_metrics(
                PnL_history,
                inventory_history,
                bid_executions,
                ask_executions,
                wealth_history,
                steps_per_day,
                simulation_days
            )

            strategy_results.append(metrics)

        results[strategy_name] = strategy_results

    return results


baseline_20 = run_baseline_experiment(volatility=0.20, N_simulations=500)

baseline_30 = run_baseline_experiment(volatility=0.30, N_simulations=500)

# Generate two boxplots for the two baseline experiments (20% and 30% volatility)

import matplotlib.pyplot as plt

def plot_pnl_boxplot(results, volatility):

    strategy_labels = {
        "fixed_spread": "Fixed Spread",
        "inventory_aware": "Inventory-Aware",
        "volatility_sensitive": "Volatility-Sensitive"
    }

    data = [
        [run["final_PnL"] for run in results[strategy]]
        for strategy in strategy_labels
    ]

    plt.figure(figsize=(9, 6))

    plt.boxplot(
        data,
        tick_labels=list(strategy_labels.values()),
        showmeans=True
    )

    plt.axhline(0, linestyle="--", linewidth=1, label="Break-even")

    plt.title(
        f"Distribution of Final PnL: {volatility:.0%} Market Volatility"
    )

    plt.ylabel("Final PnL (CU)")
    plt.xlabel("Market-Making Strategy")

    plt.grid(axis="y", alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.show()


plot_pnl_boxplot(baseline_20, volatility=0.20)

plot_pnl_boxplot(baseline_30, volatility=0.30)
