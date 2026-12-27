# Market Making Simulation README

Computational Study of Fixed-Spread, Inventory-Aware, and Volatility-Sensitive Market-Making Strategies 

### 1. Overview

Market making is the continuous quoting of bid (buy) and ask (sell) prices of an asset that maintains liquidity in the market. The market maker offers immediacy by stepping in to match trades of buyers and sellers and takes on the risk of a quoted asset based on their estimation of its fair trading price. The compensation for market makers comes in the form of the bid-ask spread, the margin between the buying and selling price. 

Different market making strategies can have varied results under different market conditions, with the success of a strategy being evaluated through various metrics, not simply mean profitability (PnL). 

This algorithmic market making study analyses three market making strategies, each more iteratively refined, starting with a basic fixed-spread strategy before implementing an inventory-sensitivity and finally incorporating volatility-awareness. This project develops a Python-based agent simulation of a simplified financial market to investigate how different quoting and inventory-management mechanisms influence market-making performance under stochastic market conditions.

The simulation models price dynamics using Geometric Brownian Motion and stochastic order arrivals using a Poisson-based execution process modelled through Bernoulli approximations. The three strategies are run through Monte Carlo simulations and parameter sensitivity experiments under various market conditions to examine the relationship between profitability, inventory exposure and trading risk. 

### 2. Research Question & Objectives

RQ: How do inventory management and volatility-sensitive quoting affect the profitability and risk of a market-making algorithm under stochastic market conditions?

The project investigates the following objectives:

  1. Develop a stochastic market simulation incorporating price dynamics and probabilistic order execution.
  2. Implement and compare three market-making strategies with different approaches to inventory and spread management.
  3. Quantify the effects of key model parameters on profitability and risk through Monte Carlo simulations.
  4. Investigate strategy performance across different simulated market regimes.
  5. Evaluate the trade-offs between profitability, inventory exposure and risk.

### 3. Mathematical Model Architecture
#3.1 Stochastic Price Process

A stochastic price process is a mathematical model describing how an asset's price evolves randomly over time.

Prices change as a consequence of many interacting factors:

- New information about companies and the economy
- Buy and sell orders
- Changes in investor expectations
- Market liquidity
- Unanticipated events

It is impractical to model every individual influence in a simplified market-making simulation. Instead, we represent the aggregate effect of these influences through a stochastic process.

We denote the underlying asset's mid-price at time $t$ by $S_T$.

The mid-price is the reference market price, conventionally defined as the midpoint between the best available bid $B_t$ and ask $A_t$:

$$
S_t= \frac{B_t + A_t}{2}
$$

In our simplified simulator, we do not construct a full order book. We generate $S_t$ directly and allow our market maker to quote around it.

#3.2 


### 4. Trading strategies

Fixed-spread, inventory-aware and volatility-aware algorithms.

### 5. Experimental methodology

Monte Carlo design, parameter sensitivity and performance metrics.

### 6. Results

Main figures, statistical findings and interpretation.

### 7. Conclusions

What did the project establish?

### 8. Limitations and future work

What does the model simplify, and how could it be extended?

### 9. Reproducibility

Installation, dependencies and instructions to run the simulations.

### 10. References

Academic sources.
