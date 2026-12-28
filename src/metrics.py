# Metrics

# Function to calculate performance metrics for a given strategy

def calculate_performance_metrics(PnL_history, inventory_history, bid_executions, ask_executions, wealth_history, steps_per_day, simulation_days):
    
    # Final PnL
    final_PnL = PnL_history[-1]

    # Maximum Inventory
    max_inventory = np.max(np.abs(inventory_history))

    # Execution Frequency
    total_executions = np.sum(bid_executions) + np.sum(ask_executions)
    execution_frequency = total_executions / (simulation_days) # execution frequency per day

    # Maximum Drawdown
    running_max = np.maximum.accumulate(wealth_history)
    drawdowns = (running_max -wealth_history) / running_max     # produces an array of drawdowns
    max_drawdown = np.max(drawdowns)

    return {
        "final_PnL": final_PnL,
        "max_inventory": max_inventory,
        "execution_frequency": execution_frequency,
        "max_drawdown": max_drawdown}

# Function to calculate performance metrics from Monte Carlo simulations

summary = {}

for strategy_name, strategy_results in results.items():

    final_PnL = np.array([run["final_PnL"] for run in strategy_results])

    max_inventory = np.array([run["max_inventory"] for run in strategy_results])

    execution_frequency = np.array([run["execution_frequency"] for run in strategy_results])

    max_drawdown = np.array([run["max_drawdown"] for run in strategy_results])

    mean_final_PnL = np.mean(final_PnL)

    PnL_std = np.std(final_PnL, ddof=1)

    probability_of_loss = np.mean(final_PnL < 0)

    standard_error_PnL = PnL_std / np.sqrt(N_simulations)

    CI_lower = mean_final_PnL - 1.96 * standard_error_PnL
    CI_upper = mean_final_PnL + 1.96 * standard_error_PnL

    summary[strategy_name] = {
        "Mean PnL": mean_final_PnL,
        "PnL Std": PnL_std,
        "Probability of Loss": probability_of_loss,
        "95% CI Lower": CI_lower,
        "95% CI Upper": CI_upper,
        "Mean Max Inventory": np.mean(max_inventory),
        "Mean Execution Frequency": np.mean(execution_frequency),
        "Mean Max Drawdown": np.mean(max_drawdown)
    }

import pandas as pd

summary_df = pd.DataFrame(summary).T

print(summary_df.round(4))

summary_df.to_csv("strategy_performance_summary.csv", index=True)