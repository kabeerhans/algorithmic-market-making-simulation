# Simulation Engine

# Portfolio Management System

inventory = 0
cash = 10000

def inventory_update(
        inventory,
        cash,
        bid_price,
        ask_price,
        bid_executed,
        ask_executed
):
    if bid_executed:
        inventory += 1
        cash -= bid_price

    if ask_executed:
        inventory -= 1
        cash += ask_price

    return inventory, cash

rng = np.random.default_rng(seed)

# Cash and inventory accounting 

PnL_history = []
inventory_history = []
wealth_history = []

for i in range(1000):

    bid_executed, ask_executed = generate_execution_events(
        lambda_bid[i], lambda_ask[i], dt_day, rng
    )
    bid_executions.append(bid_executed)
    ask_executions.append(ask_executed)

    inventory, cash = inventory_update(
        inventory, cash, bid_prices[i], ask_prices[i], bid_executions[i], ask_executions[i]
    )

    wealth = cash + inventory * final_prices[i]
    PnL = wealth - 10000

    wealth_history.append(wealth)
    PnL_history.append(PnL)
    inventory_history.append(inventory)


# Main Simulation Loop

# MONTE CARLO SIMULATIONS 

results = {}

N_simulations = 500

strategies = {
    "fixed_spread": fixed_spread_strategy,
    "inventory_aware": inventory_aware_strategy,
    "volatility_sensitive": volatility_sensitive_strategy
}

# Generate independent random seeds for each sim 
seed_sequence = np.random.SeedSequence(seed)
simulation_seeds = seed_sequence.spawn(N_simulations)

for strategy_name, strategy_func in strategies.items():
    
    strategy_results = [] # store results for each simulation for the current strategy

    for sim in range(N_simulations):

        price_seed, execution_seed = simulation_seeds[sim].generate_state(2) # initialise the seeds 

        price_rng = np.random.default_rng(price_seed) # initialise the price rng
        execution_rng = np.random.default_rng(execution_seed)   # initialise the execution rng

        # Generate final prices 
        final_prices = generate_price_path(
            initial_price=initial_price,
            volatility=volatility,
            drift=drift,
            dt=dt,
            n_steps=n_steps,
            rng=price_rng
        )

        # Reset portfolio for each simulation
        inventory = 0
        cash = 10000

        PnL_history = []
        inventory_history = []
        wealth_history = [10000]
        bid_executions = []
        ask_executions = []
        bid_prices = []
        ask_prices = []

        for i in range(steps_per_day):
            
            mid_price = final_prices[i]

            bid_price, ask_price = strategy_func(mid_price, inventory, volatility, parameters)

            bid_prices.append(bid_price)
            ask_prices.append(ask_price)

            delta_bid = mid_price - bid_price
            delta_ask = ask_price - mid_price

            lambda_bid = calculate_intensity(A, k, delta_bid)
            lambda_ask = calculate_intensity(A, k, delta_ask)

            bid_executed, ask_executed = generate_execution_events(lambda_bid, lambda_ask, dt_day, execution_rng)
            
            bid_executions.append(bid_executed)
            ask_executions.append(ask_executed)

            inventory, cash = inventory_update(inventory, cash, bid_price, ask_price, bid_executed, ask_executed)

            wealth = cash + inventory * final_prices[i + 1]
            PnL = wealth - 10000

            wealth_history.append(wealth)
            PnL_history.append(PnL)
            inventory_history.append(inventory)

        metrics = calculate_performance_metrics(PnL_history, inventory_history, bid_executions, ask_executions, wealth_history, steps_per_day, simulation_days)
        strategy_results.append(metrics)

    results[strategy_name] = strategy_results

    print(f"Completed {N_simulations} simulations.")

