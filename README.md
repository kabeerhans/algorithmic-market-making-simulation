# Market Making Simulation README

Computational Study of Fixed-Spread, Inventory-Aware, and Volatility-Sensitive Market-Making Strategies 

### 1. Overview

Market making is the continuous quoting of bid (buy) and ask (sell) prices of an asset that maintains liquidity in the market. The market maker offers immediacy by stepping in to match trades of buyers and sellers and takes on the risk of a quoted asset based on their estimation of its fair trading price. The compensation for market makers comes in the form of the bid-ask spread, the margin between the buying and selling price. 

Different market making strategies can have varied results under different market conditions, with the success of a strategy being evaluated through various metrics, not simply mean profitability (PnL). 

This algorithmic market making study analyses three market making strategies, each more iteratively refined, starting with a basic fixed-spread strategy before implementing an inventory-sensitivity and finally incorporating volatility-awareness. This project develops a Python-based agent simulation of a simplified financial market to investigate how different quoting and inventory-management mechanisms influence market-making performance under stochastic market conditions.

The simulation models price dynamics using Geometric Brownian Motion and stochastic order arrivals using a Poisson-based execution process. The three strategies are run through Monte Carlo simulations and parameter sensitivity experiments under various market conditions to examine the relationship between profitability, inventory exposure and trading risk. 

### 2. Research question

How do inventory management and volatility-sensitive quoting affect profitability and risk?

### 3. Mathematical model

Brief introduction to GBM, Poisson order arrivals and mark-to-market accounting.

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
