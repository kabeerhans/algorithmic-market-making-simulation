# Model Design Decisions

### 001 — Geometric Brownian Motion (GBM) over Arithmetic Brownian Motion (ABM)

**Chosen decision:** Geometric Brownian Motion (GBM).

**Reasoning:**
- GBM models price changes proportionally to the current asset price, allowing volatility to be expressed in percentage terms rather than absolute price units.
- This is consistent with the convention of modelling financial returns as proportional changes in asset prices.
- The exponential solution of GBM ensures that prices remain strictly positive, making it suitable for the conventional positive-priced asset considered in this simulation.

**Assumptions and limitations:**
- Brownian motion assumes independent, normally distributed increments. This implies normally distributed log-returns over fixed time intervals, whereas empirical financial returns frequently exhibit fat tails and excess kurtosis.
- GBM does not incorporate discontinuous price jumps arising from unexpected news, economic announcements or other market events.
- The process also does not explicitly model prices reverting towards an equilibrium level.

**Alternatives considered:**
- Arithmetic Brownian Motion (ABM), as used in Avellaneda and Stoikov.


### 002 — Value of Drift

**Chosen decision:** Zero drift $$(\mu = 0\)$$

**Reasoning:**
- Removing drift eliminates directional price appreciation or depreciation as a systematic source of profitability.
- This allows the analysis to focus on the market-making strategies themselves and the comparative effects of inventory management and volatility-sensitive quoting.

**Assumptions and limitations:**
- Assumes that there is no underlying directional drift in the market.
- Alternatively, any drift over the simulated horizon is assumed to be sufficiently small that excluding it does not materially affect the comparative results.

**Alternatives considered:**
- Testing different positive and negative drift values in subsequent versions to investigate the effect of directional market movements on strategy performance.



### 003 — Order-Arrival Process

**Chosen decision:** Homogeneous Poisson Process.

**Reasoning:**
- The Poisson process is mathematically convenient for modelling stochastic order arrivals over short time intervals.
- It is also consistent with approaches used in the relevant market-making literature.

**Assumptions and limitations:**
- Arrivals are independent across non-overlapping time intervals.
- The arrival intensity is constant, conditional on the current quote distance.
- The probability of multiple arrivals within an individual simulation time step is assumed to be negligible.

**Alternatives considered:**
- An inhomogeneous Poisson process could allow arrival intensity to vary over time or in response to market conditions.
- A continuous-time Markov chain (CTMC) could be used to model more complex market dynamics and state-dependent transitions.



### 004 — Inventory Adjustment Formula

**Chosen decision:** Simplified form of the Avellaneda–Stoikov reservation price:

$$
r = S - \eta q
$$

where:
- $$r$$ is the reservation price.
- $$S$$ is the current mid-price.
- $$q$$ is the market maker's current inventory.
- $$\eta$$ is the inventory sensitivity coefficient.

**Reasoning:**
- This models the effect of inventory in a manner analogous to Avellaneda and Stoikov, responding to positive and negative inventory in a similar way.
- The simplified formulation is computationally more straightforward.
- The effects of risk aversion, volatility and time remaining are effectively absorbed into one adjustable coefficient, $$\eta$$.

**Assumptions and limitations:**
- The coefficient $$\eta$$ is treated as fixed during a simulation, rather than dynamically changing with volatility or time to maturity.
- The simplification does not reproduce the full theoretical reservation-price optimisation derived by Avellaneda and Stoikov.
- Comparisons with the original Avellaneda–Stoikov model must therefore be interpreted as comparisons with a simplified inventory-control mechanism, rather than a direct implementation of their optimal strategy.

**Alternatives considered:**
- Implementing the full Avellaneda–Stoikov reservation-price equation:

$$
r = S - q\gamma\sigma^2(T-t)
$$

- This could be explored in a future version to investigate the independent effects of risk aversion, volatility and time remaining on inventory management.


### Future Considerations

The decisions above establish a deliberately simplified baseline market environment. Future iterations could investigate more realistic price dynamics, time-varying order-arrival processes, non-zero drift and the full Avellaneda–Stoikov framework.
