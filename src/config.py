# config.py

# Parameter Value Configurations

trading_days = 252
steps_per_day = 1000
simulation_days = 1
seed = 42

# Set initial conditions (annual values)
initial_price = 100
volatility = 0.20  

# Drift is kept at 0 for simplicity and to isolate the effects of features 
# from each strategy. Keeping at non-zero would complicate analysis but 
# is a viable and valuable extension. 
drift = 0

dt = 1/(steps_per_day * trading_days)
n_steps = steps_per_day + 1 

A = 10 # baseline order arrival intensity
k = 5 # baselie order arrival sensitivity

parameters = {
    "base_half_spread": 0.10,
    "baseline_volatility": 0.20,
    "volatility_sensitivity": 0.50,
    "inventory_sensitivity": 0.02,
    "minimum_half_spread": 0.02
}



