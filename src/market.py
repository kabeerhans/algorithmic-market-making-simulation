# Market Configuration Parameters

import numpy as np

# Generate price path using Geometric Brownian Motion
 
def generate_price_path(
    initial_price=initial_price,
    volatility=volatility,
    drift=drift,
    dt=dt,
    n_steps=n_steps,
    rng=np.random.default_rng(seed)):

    z = rng.normal(size=n_steps - 1)
    exponent = ((drift - 0.5 * volatility**2) * dt + volatility * np.sqrt(dt) * z)

    prices = np.empty(n_steps)
    prices[0] = initial_price
    for i in range(n_steps - 1):
        prices[i + 1] = prices[i] * np.exp(exponent[i])
    return prices

final_prices = generate_price_path()

# Define the order arrival intensity function based on the Avellaneda-Stoikov model

def calculate_intensity(
    baseline_intensity,
    sensitivity,
    delta
):
    return baseline_intensity * np.exp(-sensitivity * delta)

lambda_ask = np.empty(n_steps - 1)
lambda_bid = np.empty(n_steps - 1)

bid_prices = []
ask_prices = []

for i in range(len(final_prices) - 1):
    mid_price = final_prices[i]
    bid_price = mid_price - base_half_spread
    ask_price = mid_price + base_half_spread

    delta_bid = mid_price - bid_price
    delta_ask = ask_price - mid_price

    bid_prices.append(bid_price)
    ask_prices.append(ask_price)

    lambda_bid[i] = calculate_intensity(A, k, delta_bid)
    lambda_ask[i] = calculate_intensity(A, k, delta_ask)



# Function to generate execution events based on Poisson processes

def generate_execution_events(
    lambda_bid,
    lambda_ask,
    dt,
    rng
):
    # Probabilities of at least one arrival on either side of 
    # bid and ask during a time step are given by:

    p_bid = 1 - np.exp(-lambda_bid * dt)
    p_ask = 1 - np.exp(-lambda_ask * dt)

    # We can therefore model execution through random Bernoulli processes,
    # where the probabilites are given by p_bid and p_ask
    bid_executed = rng.random() < p_bid
    ask_executed = rng.random() < p_ask
    
    return bid_executed, ask_executed

bid_executions = []
ask_executions = []