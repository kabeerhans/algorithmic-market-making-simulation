# Parameter Investigation: Volatility Sensitivity

# Investigating Effect of Volatility Sensitivity at Volatility = 20%

volatility_sensitivity_values = [0, 0.25, 0.50, 0.75, 1.00, 1.25, 1.50, 1.75, 2.00]

import matplotlib.pyplot as plt

def run_volatility_sensitivity_experiment(volatility_sensitivity_value):

    results = {}

    # Use the same parameter settings as baseline
    parameters = {
        "base_half_spread": 0.1,
        "baseline_volatility": 0.20,
        "volatility_sensitivity": volatility_sensitivity_value,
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
                volatility=0.20,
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
                    0.20,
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

import pandas as pd
import os

# CSV output file
filename = "volatility_sensitivity_results_20.csv"

# Store all results
volatility_sensitivity_experiment_data = []

for volatility_sensitivity_value in volatility_sensitivity_values:

    print(f"Running volatility sensitivity = {volatility_sensitivity_value}")

    # Run all three strategies
    results = run_volatility_sensitivity_experiment(volatility_sensitivity_value)

    for strategy_name, strategy_results in results.items():

        final_PnL = np.array([
            run["final_PnL"] for run in strategy_results
        ])

        mean_PnL = np.mean(final_PnL)
        PnL_std = np.std(final_PnL, ddof=1)

        volatility_sensitivity_experiment_data.append({
            "volatility_sensitivity": volatility_sensitivity_value,
            "strategy": strategy_name,
            "mean_pnl": mean_PnL,
            "pnl_std": PnL_std
        })

    # Save after each volatility sensitivity value
    new_data = pd.DataFrame(volatility_sensitivity_experiment_data)

    new_data.to_csv(filename, mode="a", header=not os.path.exists(filename), index=False)

    # Clear data after saving this volatility sensitivity value
    volatility_sensitivity_experiment_data = []



print("Volatility sensitivity experiment completed.")

volatility_sensitivity_results = pd.read_csv(
    "volatility_sensitivity_results_20.csv"
)


# Generate plots for sensitivity analysis

def plot_sensitivity(df, parameter_name, parameter_label):

    strategies = {
        "fixed_spread": "Fixed Spread",
        "inventory_aware": "Inventory-Aware"
    }

    fig, axes = plt.subplots(1, 2, figsize=(20, 10))

    for strategy, label in strategies.items():

        strategy_data = df[df["strategy"] == strategy].sort_values(
            "volatility_sensitivity"
        )

        # Mean PnL
        axes[0].plot(
            strategy_data["volatility_sensitivity"],
            strategy_data["mean_pnl"],
            marker="o",
            label=label
        )

        # PnL standard deviation
        axes[1].plot(
            strategy_data["volatility_sensitivity"],
            strategy_data["pnl_std"],
            marker="o",
            label=label
        )

    # Mean PnL chart
    axes[0].set_title("Mean PnL")
    axes[0].set_xlabel(parameter_label)
    axes[0].set_ylabel("Mean Final PnL (CU)")
    axes[0].grid(alpha=0.3)
    axes[0].legend()

    # PnL standard deviation chart
    axes[1].set_title("PnL Variability")
    axes[1].set_xlabel(parameter_label)
    axes[1].set_ylabel("Standard Deviation of PnL (CU)")
    axes[1].grid(alpha=0.3)
    axes[1].legend()

    fig.suptitle(
        f"Parameter Sensitivity: {parameter_name} at Volatility = 20%",
        fontsize=14
    )

    plt.tight_layout()
    plt.show()


plot_sensitivity(
    volatility_sensitivity_results,
    "Volatility Sensitivity",
    "Volatility Sensitivity"
)
# %%

# Investigating Effect of Volatility Sensitivity at Volatility = 30%

volatility_sensitivity_values = [0, 0.25, 0.50, 0.75, 1.00, 1.25, 1.50, 1.75, 2.00]

import matplotlib.pyplot as plt

def run_volatility_sensitivity_experiment(volatility_sensitivity_value):

    results = {}

    # Use the same parameter settings as baseline
    parameters = {
        "base_half_spread": 0.1,
        "baseline_volatility": 0.20,
        "volatility_sensitivity": volatility_sensitivity_value,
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
                volatility=0.30,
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
                    0.30,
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

import pandas as pd
import os

# CSV output file
filename = "volatility_sensitivity_results_30.csv"

# Store all results
volatility_sensitivity_experiment_data = []

for volatility_sensitivity_value in volatility_sensitivity_values:

    print(f"Running volatility sensitivity = {volatility_sensitivity_value}")

    # Run all three strategies
    results = run_volatility_sensitivity_experiment(volatility_sensitivity_value)

    for strategy_name, strategy_results in results.items():

        final_PnL = np.array([
            run["final_PnL"] for run in strategy_results
        ])

        mean_PnL = np.mean(final_PnL)
        PnL_std = np.std(final_PnL, ddof=1)

        volatility_sensitivity_experiment_data.append({
            "volatility_sensitivity": volatility_sensitivity_value,
            "strategy": strategy_name,
            "mean_pnl": mean_PnL,
            "pnl_std": PnL_std
        })

    # Save after each volatility sensitivity value
    new_data = pd.DataFrame(volatility_sensitivity_experiment_data)

    new_data.to_csv(filename, mode="a", header=not os.path.exists(filename), index=False)

    # Clear data after saving this volatility sensitivity value
    volatility_sensitivity_experiment_data = []



print("Volatility sensitivity experiment completed.")

volatility_sensitivity_results = pd.read_csv(
    "volatility_sensitivity_results_30.csv"
)


# Generate plots for sensitivity analysis

def plot_sensitivity(df, parameter_name, parameter_label):

    strategies = {
        "fixed_spread": "Fixed Spread",
        "inventory_aware": "Inventory-Aware",
        "volatility_sensitive": "Volatility-Sensitive"
    }

    fig, axes = plt.subplots(1, 2, figsize=(20, 10))

    for strategy, label in strategies.items():

        strategy_data = df[df["strategy"] == strategy].sort_values(
            "volatility_sensitivity"
        )

        # Mean PnL
        axes[0].plot(
            strategy_data["volatility_sensitivity"],
            strategy_data["mean_pnl"],
            marker="o",
            label=label
        )

        # PnL standard deviation
        axes[1].plot(
            strategy_data["volatility_sensitivity"],
            strategy_data["pnl_std"],
            marker="o",
            label=label
        )

    # Mean PnL chart
    axes[0].set_title("Mean PnL")
    axes[0].set_xlabel(parameter_label)
    axes[0].set_ylabel("Mean Final PnL (CU)")
    axes[0].grid(alpha=0.3)
    axes[0].legend()

    # PnL standard deviation chart
    axes[1].set_title("PnL Variability")
    axes[1].set_xlabel(parameter_label)
    axes[1].set_ylabel("Standard Deviation of PnL (CU)")
    axes[1].grid(alpha=0.3)
    axes[1].legend()

    fig.suptitle(
        f"Parameter Sensitivity: {parameter_name} at Volatility = 30%",
        fontsize=14
    )

    plt.tight_layout()
    plt.show()


plot_sensitivity(
    volatility_sensitivity_results,
    "Volatility Sensitivity",
    "Volatility Sensitivity"
)
