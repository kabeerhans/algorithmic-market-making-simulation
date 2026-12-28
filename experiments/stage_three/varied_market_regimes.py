# Investigating Varied Market Regimes 

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Define the Six Market Regimes 
market_regimes = {
    "Quiet": {
        "volatility": 0.10,
        "A": 5,
        "k": 5
    },

    "Normal": {
        "volatility": 0.20,
        "A": 10,
        "k": 5
    },

    "Active": {
        "volatility": 0.20,
        "A": 20,
        "k": 3
    },

    "Volatile": {
        "volatility": 0.40,
        "A": 10,
        "k": 5
    },

    "Stressed": {
        "volatility": 0.60,
        "A": 5,
        "k": 10
    },

    "Volatile-High-Activity": {
        "volatility": 0.40,
        "A": 20,
        "k": 5
    }
}

N_simulations = 500

# Keep strategy parameters fixed across all regimes
parameters["baseline_volatility"] = 0.20
parameters["volatility_sensitivity"] = 0.50
parameters["inventory_sensitivity"] = 0.02

# Store all individual simulation outcomes
results = []

strategies = {
    "fixed_spread": fixed_spread_strategy,
    "inventory_aware": inventory_aware_strategy,
    "volatility_sensitive": volatility_sensitive_strategy
}

# Generate reproducible random seeds
seed_sequence = np.random.SeedSequence(seed)
simulation_seeds = seed_sequence.spawn(N_simulations)

# Iterate through market regimes
for regime_name, regime_parameters in market_regimes.items():

    volatility = regime_parameters["volatility"]
    A_regime = regime_parameters["A"]
    k_regime = regime_parameters["k"]

    print(f"\nRunning regime: {regime_name}")

    # Iterate through Monte Carlo simulations
    for sim in range(N_simulations):

        price_seed, execution_seed = (
            simulation_seeds[sim].generate_state(2)
        )

        # Generate one common price path for all strategies
        price_rng = np.random.default_rng(price_seed)

        prices = generate_price_path(
            initial_price=initial_price,
            volatility=volatility,
            drift=drift,
            dt=dt,
            n_steps=n_steps,
            rng=price_rng
        )

        # Run each strategy against the same market conditions
        for strategy_name, strategy_func in strategies.items():

            # Reset portfolio
            inventory = 0
            cash = 10000

            wealth_history = [10000]
            inventory_history = []

            bid_executions = []
            ask_executions = []

            # Reset execution RNG to use common random numbers
            execution_rng = np.random.default_rng(execution_seed)

            for t in range(steps_per_day):

                mid_price = prices[t]

                bid_price, ask_price = strategy_func(
                    mid_price,
                    inventory,
                    volatility,
                    parameters
                )

                # Calculate quote distances
                delta_bid = mid_price - bid_price
                delta_ask = ask_price - mid_price

                # Calculate arrival intensities
                lambda_bid = calculate_intensity(
                    A_regime, k_regime, delta_bid
                )

                lambda_ask = calculate_intensity(
                    A_regime, k_regime, delta_ask
                )

                # Generate execution events
                bid_executed, ask_executed = generate_execution_events(
                    lambda_bid,
                    lambda_ask,
                    dt_day,
                    execution_rng
                )

                bid_executions.append(bid_executed)
                ask_executions.append(ask_executed)

                # Update portfolio
                inventory, cash = inventory_update(
                    inventory,
                    cash,
                    bid_price,
                    ask_price,
                    bid_executed,
                    ask_executed
                )

                # Calculate mark-to-market wealth
                wealth = cash + inventory * prices[t + 1]

                wealth_history.append(wealth)
                inventory_history.append(inventory)

            # Calculate final performance metrics
            final_PnL = wealth_history[-1] - 10000

            max_inventory = np.max(
                np.abs(inventory_history)
            )

            total_executions = (
                np.sum(bid_executions) +
                np.sum(ask_executions)
            )

            execution_frequency = (
                total_executions / simulation_days
            )

            # Calculate maximum drawdown as a positive proportion
            wealth_array = np.array(wealth_history)

            running_max = np.maximum.accumulate(wealth_array)

            drawdowns = (
                running_max - wealth_array
            ) / running_max

            max_drawdown = np.max(drawdowns)

            # Store results
            results.append({
                "regime": regime_name,
                "strategy": strategy_name,
                "simulation": sim + 1,
                "final_PnL": final_PnL,
                "max_inventory": max_inventory,
                "execution_frequency": execution_frequency,
                "max_drawdown": max_drawdown
            })

    print(f"Completed {regime_name} regime.")

print("\nAll Stage 3 simulations completed.")

results_df = pd.DataFrame(results)

results_df.to_csv(
    "market_regime_results.csv",
    index=False
)

print(results_df.head())

results_summary = (
    results_df
    .groupby(["regime", "strategy"])
    .agg(
        mean_PnL=("final_PnL", "mean"),
        PnL_std=("final_PnL", "std"),
        probability_of_loss=(
            "final_PnL",
            lambda x: np.mean(x < 0)
        ),
        mean_max_inventory=("max_inventory", "mean"),
        mean_execution_frequency=(
            "execution_frequency", "mean"
        ),
        mean_max_drawdown=("max_drawdown", "mean")
    )
    .reset_index()
)

results_summary.to_csv(
    "results_summary.csv",
    index=False
)

print(results_summary.round(4))

# Generate the Scatter Plot

# Assign marker shapes to strategies
strategy_markers = {
    "fixed_spread": "o",
    "inventory_aware": "s",
    "volatility_sensitive": "^"
}

# Assign colours to market regimes
regime_colours = {
    "Quiet": "steelblue",
    "Normal": "forestgreen",
    "Active": "darkorange",
    "Volatile": "crimson",
    "Stressed": "purple",
    "Volatile-High-Activity": "saddlebrown"
}

strategy_labels = {
    "fixed_spread": "Fixed Spread",
    "inventory_aware": "Inventory-Aware",
    "volatility_sensitive": "Volatility-Sensitive"
}

fig, ax = plt.subplots(figsize=(12, 8))

# Plot each strategy-regime combination
for _, row in results_summary.iterrows():

    ax.scatter(
        row["PnL_std"],
        row["mean_PnL"],
        marker=strategy_markers[row["strategy"]],
        color=regime_colours[row["regime"]],
        s=130,
        edgecolors="black",
        linewidths=0.7
    )

# Add strategy legend
strategy_handles = [
    plt.Line2D(
        [0], [0],
        marker=marker,
        color="black",
        linestyle="None",
        markersize=9,
        label=strategy_labels[strategy]
    )
    for strategy, marker in strategy_markers.items()
]

# Add regime legend
regime_handles = [
    plt.Line2D(
        [0], [0],
        marker="o",
        color=colour,
        linestyle="None",
        markersize=9,
        label=regime
    )
    for regime, colour in regime_colours.items()
]

legend1 = ax.legend(
    handles=strategy_handles,
    title="Strategy",
    loc="upper left"
)

ax.add_artist(legend1)

ax.legend(
    handles=regime_handles,
    title="Market Regime",
    loc="lower right"
)

# Labels and formatting
ax.set_title(
    "Risk-Return Profile Across Market Regimes",
    fontsize=15
)

ax.set_xlabel("Standard Deviation of Final PnL (CU)")

ax.set_ylabel("Mean Final PnL (CU)")

ax.axhline(
    0,
    color="grey",
    linestyle="--",
    linewidth=0.8
)

ax.grid(alpha=0.3)

plt.tight_layout()
plt.savefig(
    "market_regime_risk_return_scatter.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# Summary table

pivot_mean = results_summary.pivot(
    index="regime",
    columns="strategy",
    values="mean_PnL"
)

pivot_std = results_summary.pivot(
    index="regime",
    columns="strategy",
    values="PnL_std"
)

print("\nMean PnL:")
print(pivot_mean.round(3))

print("\nPnL Standard Deviation:")
print(pivot_std.round(3))