# Methodology

### 1. Research Approach

This project uses a computational simulation to investigate how inventory management and volatility-sensitive quoting affect the performance of a market-making algorithm.

A simplified market environment is constructed in Python, consisting of one market-making agent interacting with stochastic external order flow. Three quoting strategies are implemented and evaluated under identical simulated market conditions using Monte Carlo experiments.

The investigation is divided into three stages:

1. Baseline comparison of the three strategies.
2. Parameter sensitivity experiments.
3. Comparison across different market regimes.

### 2. Market Simulation

#### 2.1 Asset Price Dynamics

The underlying asset price is modelled using Geometric Brownian Motion:

$$
dS_t = \mu S_t\,dt + \sigma S_t\,dW_t
$$

Price paths are generated using the exact discrete-time solution:

$$$
S_{t+\Delta t} =
S_t\exp\left[
\left(\mu-\frac{\sigma^2}{2}\right)\Delta t
+\sigma\sqrt{\Delta t}Z_t
\right]
$$

where $$Z_t$$ is a standard normally distributed random variable.

The baseline model assumes zero drift and constant volatility within each simulation. Different volatility values are subsequently introduced to investigate the effects of changing market conditions.

#### 2.2 Order Arrivals

External order arrivals are modelled using a Poisson process with intensity dependent on the distance between the market maker's quote and the mid-price:

$$
\lambda(\delta)=Ae^{-k\delta}
$$

The probability of at least one execution during a simulation time step is:

$$
p=1-e^{-\lambda(\delta)\Delta t}
$$

Bernoulli random variables are used to generate execution events independently on the bid and ask sides. The discrete-time implementation permits at most one execution per side per time step.

### 3. Market-Making Strategies

Three strategies are implemented to investigate the effects of inventory management and volatility-sensitive quoting.

**Strategy 1 — Fixed Spread**

Quotes are positioned symmetrically around the mid-price:

$$
r=S,\qquad b=S-h_0,\qquad a=S+h_0
$$

**Strategy 2 — Inventory-Aware**

The reservation price is adjusted according to current inventory:

$$
r=S-\eta q
$$

$$
b=r-h_0,\qquad a=r+h_0
$$

**Strategy 3 — Volatility-Sensitive**

The inventory adjustment is retained, while the half-spread is modified according to market volatility:

$$
h_t=h_0\left[1+\beta\left(\frac{\sigma_t}{\sigma_0}-1\right)\right]
$$

$$
b=r-h_t,\qquad a=r+h_t
$$

A minimum half-spread is imposed to prevent the quoted spread from becoming excessively narrow.

### 4. Simulation and Accounting

At the beginning of each simulation, the market maker is assigned an initial cash balance and inventory position.

At every time step:

1. The current mid-price is obtained from the simulated price path.
2. The market maker calculates its reservation price and bid/ask quotes.
3. Execution probabilities are calculated using the order-arrival model.
4. Random execution events are generated.
5. Cash and inventory are updated following any executions.
6. Total wealth is marked to market.

Portfolio wealth is calculated as:

$$
W_t=C_t+q_tS_t
$$

Final profit and loss is defined as:

$$
PnL_T=W_T-W_0
$$

This represents total mark-to-market profitability, including both execution cash flows and changes in the value of outstanding inventory.

### 5. Monte Carlo Experiments

Each strategy is evaluated over multiple independent Monte Carlo simulations. The baseline experiments use 500 simulations per strategy, with each simulation representing one trading day.

To improve the comparability of strategy results, common random numbers are used. Corresponding strategies are exposed to the same simulated price paths and execution random-number streams, reducing variation attributable to different random market conditions.

The principal performance metrics are:

- Mean final PnL.
- Standard deviation of final PnL.
- Probability of incurring a loss.
- Mean maximum inventory.
- Mean execution frequency.
- Mean maximum drawdown.

Normal-approximation 95% confidence intervals are also calculated for mean PnL:

$$
CI=
\bar{x}\pm1.96\frac{s}{\sqrt{N}}
$$

### 6. Experimental Design

#### Stage 1 — Baseline Comparison

The three strategies are compared under identical baseline market conditions. Their PnL distributions and risk metrics are examined to establish initial performance differences.

#### Stage 2 — Parameter Sensitivity

One-factor-at-a-time experiments investigate the effects of changing key model parameters, including:

- Market volatility.
- Inventory sensitivity.
- Order-arrival intensity.
- Base half-spread.
- Volatility sensitivity.

Other parameters are held constant during each experiment to isolate the effect of the parameter being investigated. Selected experiments are repeated under alternative volatility conditions to examine whether the observed relationships depend on the market environment.

#### Stage 3 — Market Regime Comparison

The strategies are evaluated across six illustrative market regimes, varying volatility, order-arrival intensity and quote-distance sensitivity.

This investigates whether the relative performance of the strategies changes under different combinations of market activity and volatility.

### 7. Data Analysis and Visualisation

Simulation results are aggregated using Python's NumPy and Pandas libraries. Matplotlib is used to generate visualisations, including:

- PnL distribution box plots.
- Parameter sensitivity line plots with confidence intervals.
- Volatility–sensitivity heatmaps.
- Risk–return scatter plots comparing strategies across market regimes.

Results are interpreted through both profitability and risk metrics, rather than mean PnL alone.

### 8. Reproducibility

Pseudorandom number generation is controlled using fixed seeds and NumPy's random-number generation framework. This allows experiments to be reproduced and facilitates consistent comparisons between strategies.

Model parameters are centralised in the configuration module, while market dynamics, strategy definitions, simulation logic, performance metrics and plotting functions are separated into individual Python modules.

This modular structure allows experiments to be extended without duplicating the underlying simulation implementation.
