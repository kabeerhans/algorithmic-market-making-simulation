# Cross Parameter Investigation: Market Volatility and Volatility Sensitivity

# Heatmap of Mean PnL for Market Volatility and Volatility Sensitivity

import numpy as np
import matplotlib.pyplot as plt

volatility_values = np.array([0.10, 0.15, 0.20, 0.25, 0.30])

beta_values = np.array([0, 0.5, 1, 1.5, 2.0])

N_simulations = 500

parameters = {
    "base_half_spread": 0.1,
    "baseline_volatility": 0.20,
    "inventory_sensitivity": 0.02,
    "minimum_half_spread": 0.02
}

# Initialise result matrices
mean_PnL_matrix = np.zeros((
    len(volatility_values),
    len(beta_values)
))

PnL_std_matrix = np.zeros((
    len(volatility_values),
    len(beta_values)
))

# Generate common random seeds for comparable simulations
seed_sequence = np.random.SeedSequence(seed)
simulation_seeds = seed_sequence.spawn(N_simulations)

# Iterate through every combination of volatility and beta
for i, volatility_value in enumerate(volatility_values):

    for j, beta in enumerate(beta_values):

        # Copy parameters so each experiment has its own beta
        experiment_parameters = parameters.copy()
        experiment_parameters["volatility_sensitivity"] = beta

        final_PnL = []

        for sim in range(N_simulations):

            # Initialise random number generators
            price_seed, execution_seed = simulation_seeds[sim].generate_state(2)

            price_rng = np.random.default_rng(price_seed)
            execution_rng = np.random.default_rng(execution_seed)

            # Generate GBM price path
            prices = generate_price_path(
                initial_price=initial_price,
                volatility=volatility_value,
                drift=drift,
                dt=dt,
                n_steps=n_steps,
                rng=price_rng
            )

            # Reset portfolio
            inventory = 0
            cash = 10000

            # Run the volatility-sensitive strategy
            for t in range(steps_per_day):

                mid_price = prices[t]

                bid_price, ask_price = volatility_sensitive_strategy(
                    mid_price,
                    inventory,
                    volatility_value,
                    experiment_parameters
                )

                # Calculate order arrival intensities
                delta_bid = mid_price - bid_price
                delta_ask = ask_price - mid_price

                lambda_bid = calculate_intensity(A, k, delta_bid)
                lambda_ask = calculate_intensity(A, k, delta_ask)

                # Generate execution events
                bid_executed, ask_executed = generate_execution_events(
                    lambda_bid,
                    lambda_ask,
                    dt_day,
                    execution_rng
                )

                # Update portfolio
                inventory, cash = inventory_update(
                    inventory,
                    cash,
                    bid_price,
                    ask_price,
                    bid_executed,
                    ask_executed
                )

            # Calculate final mark-to-market PnL
            final_wealth = cash + inventory * prices[-1]
            PnL = final_wealth - 10000

            final_PnL.append(PnL)

        # Aggregate results for this parameter combination
        mean_PnL_matrix[i, j] = np.mean(final_PnL)

        PnL_std_matrix[i, j] = np.std(
            final_PnL,
            ddof=1
        )

    print(f"Completed volatility level: {volatility_value:.0%}")

print("\nAll simulations completed.")

mean_PnL_matrix.to_csv("mean_PnL_matrix.csv", index=False)
PnL_std_matrix.to_csv("PnL_std_matrix.csv", index=False)

# Mean PnL heatmap
fig, ax = plt.subplots(figsize=(9, 6))

im = ax.imshow(
    mean_PnL_matrix,
    cmap="RdYlGn",
    aspect="auto",
    origin="lower"
)

ax.set_xticks(np.arange(len(beta_values)))
ax.set_xticklabels(beta_values)

ax.set_yticks(np.arange(len(volatility_values)))
ax.set_yticklabels([f"{v:.0%}" for v in volatility_values])

ax.set_xlabel("Volatility Sensitivity (Beta)")
ax.set_ylabel("Market Volatility")
ax.set_title("Mean Final PnL: Volatility vs Volatility Sensitivity")

fig.colorbar(im, ax=ax, label="Mean Final PnL (CU)")

# Display values in each cell
for i in range(len(volatility_values)):
    for j in range(len(beta_values)):
        ax.text(
            j, i,
            f"{mean_PnL_matrix[i, j]:.2f}",
            ha="center",
            va="center",
            color="black"
        )

plt.tight_layout()
plt.show()


# PnL standard deviation heatmap
fig, ax = plt.subplots(figsize=(9, 6))

im = ax.imshow(
    PnL_std_matrix,
    cmap="YlOrRd",
    aspect="auto",
    origin="lower"
)

ax.set_xticks(np.arange(len(beta_values)))
ax.set_xticklabels(beta_values)

ax.set_yticks(np.arange(len(volatility_values)))
ax.set_yticklabels([f"{v:.0%}" for v in volatility_values])

ax.set_xlabel("Volatility Sensitivity (Beta)")
ax.set_ylabel("Market Volatility")
ax.set_title("PnL Variability: Volatility vs Volatility Sensitivity")

fig.colorbar(im, ax=ax, label="PnL Standard Deviation (CU)")

# Display values in each cell
for i in range(len(volatility_values)):
    for j in range(len(beta_values)):
        ax.text(
            j, i,
            f"{PnL_std_matrix[i, j]:.2f}",
            ha="center",
            va="center",
            color="black"
        )

plt.tight_layout()
plt.show()