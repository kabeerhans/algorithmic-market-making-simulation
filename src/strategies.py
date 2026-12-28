# Strategies for Market Making Simulation

# Strategy 1: Fixed Spread

def fixed_spread_strategy(
        mid_price, 
        inventory,
        volatility, 
        parameters
):

    h = parameters["base_half_spread"]

    bid = mid_price - h
    ask = mid_price + h 

    return bid, ask


## Strategy 2: Inventory-Aware

def inventory_aware_strategy(
        mid_price, 
        inventory,
        volatility, 
        parameters
):

    eta = parameters["inventory_sensitivity"] 
    h_0 = parameters["base_half_spread"]

    reservation_price = mid_price - eta * inventory

    bid = reservation_price - h_0
    ask = reservation_price + h_0 

    return bid, ask


## Strategy 3: Volatility-Sensitive

def volatility_sensitive_strategy(
        mid_price,
        inventory, 
        volatility,
        parameters
):
    eta = parameters["inventory_sensitivity"] 
    h_0 = parameters["base_half_spread"]
    
    reservation_price = mid_price - eta * inventory

    volatility_ratio = volatility / parameters["baseline_volatility"]
    h = h_0 * (1 + parameters["volatility_sensitivity"]*(volatility_ratio -1))

    h = max(h, parameters["minimum_half_spread"])   # safegaurd against invalid half-spreads

    bid = reservation_price - h
    ask = reservation_price + h

    return bid, ask

# Dictionary

strategies = {
    "Fixed Spread": fixed_spread_strategy,
    "Inventory-Aware": inventory_aware_strategy,
    "Volatility-Sensitive": volatility_sensitive_strategy
}
