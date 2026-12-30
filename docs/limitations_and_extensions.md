# Limitations and Future Extensions

### 1. Overview

The simulation provides a simplified framework for investigating how inventory management and volatility-sensitive quoting influence the performance of a market-making algorithm. While the model captures several important mechanisms of market making, its assumptions necessarily abstract away from the complexity of real financial markets.

The limitations outlined below should be considered when interpreting the simulation results. In particular, the model is intended to facilitate controlled comparisons between quoting strategies, rather than reproduce the behaviour of a real exchange or provide a directly deployable trading algorithm.

Future extensions are organised into three areas:

- **Market modelling:** improving the representation of price dynamics and order arrivals.
- **Strategy modelling and performance measurement:** refining inventory management and isolating the sources of profitability.
- **Statistical analysis:** improving the robustness of comparisons and quantifying uncertainty.


### 2. Limitations of the Current Model

#### 2.1 Simplified Price Dynamics

The underlying asset price is modelled using Geometric Brownian Motion (GBM):

$$
dS_t = \mu S_t\,dt + \sigma S_t\,dW_t
$$

GBM provides a convenient framework for modelling proportional price movements and ensures that simulated prices remain positive. However, its assumptions do not fully reflect empirical financial markets.

In particular, GBM assumes normally distributed and independent increments in log-price. Actual financial returns frequently exhibit fat tails, excess kurtosis, volatility clustering and periods of abrupt price movements. These characteristics are not captured by the constant-volatility GBM process.

The model also assumes zero drift throughout the baseline experiments. Although this removes directional price movements as a systematic source of profitability, it excludes the possibility that a market maker operates in a persistently rising or falling market.

**Implication:** The performance of the strategies under the simulated price process may not generalise to markets experiencing volatility clustering, sudden price jumps or sustained directional movements.

#### 2.2 Simplified Order-Arrival Process

Order arrivals are modelled using a homogeneous Poisson process, with intensity dependent on the distance between the market maker's quote and the current mid-price:

$$
\lambda(\delta) = A e^{-k\delta}
$$

This provides a tractable way to model the relationship between quote distance and execution probability. However, the process assumes that arrivals are independent and that the intensity remains constant conditional on the current quote distance.

In reality, order flow can be clustered, time-dependent and influenced by external market conditions. The model also does not distinguish between informed and uninformed order flow, meaning that it does not explicitly account for adverse selection.

Furthermore, the discrete-time implementation permits at most one execution on each side during an individual time step. Although this is a reasonable approximation when the time step is sufficiently small relative to the arrival intensity, it restricts the number of possible executions.

**Implication:** The simulation does not fully capture the temporal structure of order flow or the possibility that executions convey information about subsequent price movements.

#### 2.3 Simplified Inventory Management

The inventory-aware strategies use the reservation-price adjustment:

$$
r = S - \eta q
$$

This is a simplified representation of the inventory adjustment mechanism in the Avellaneda–Stoikov framework. The coefficient $$\eta$$ is fixed throughout each simulation and effectively combines several factors that would otherwise influence the reservation price, including risk aversion, volatility and time remaining.

The full Avellaneda–Stoikov reservation price is:

$$
r = S - q\gamma\sigma^2(T-t)
$$

Consequently, the current implementation does not independently account for changes in risk aversion, volatility or the remaining trading horizon when determining the inventory adjustment.

**Implication:** The inventory-aware strategies should not be interpreted as implementations of the theoretically optimal Avellaneda–Stoikov strategy. They instead provide simplified mechanisms for investigating the effect of inventory-sensitive quoting.

#### 2.4 Simplified Market Environment

The simulation contains one market-making agent interacting with stochastic external order flow. It does not model a complete limit order book or the behaviour of competing market participants.

Several practical features of real markets are therefore excluded:

- Competition between market makers and other liquidity providers.
- Queue position and priority within the order book.
- Transaction fees, rebates and other trading costs.
- Latency between quote submission, execution and subsequent quote updates.
- Partial executions and variable order sizes.
- Adverse selection and informed trading.

These omissions mean that the profitability estimates represent performance within the simulated environment, rather than realistic estimates of achievable trading returns.

#### 2.5 Performance Measurement

The primary profitability measure is final mark-to-market PnL, calculated from cash and the value of remaining inventory:

$$
W_T = C_T + q_T S_T
$$

$$
PnL_T = W_T-W_0
$$

This captures both cash generated through executions and changes in the market value of the remaining inventory. However, it does not isolate the profitability directly attributable to capturing the bid–ask spread.

Dividing final PnL by the number of executions would not necessarily provide a meaningful measure of average execution profitability, since the numerator also includes changes in the value of inventory held over the simulation.

The current implementation also does not explicitly model the costs associated with liquidating outstanding inventory at the end of the trading horizon.

**Implication:** Final PnL is a useful measure of total simulated performance, but it should not be interpreted as pure spread-capture profitability.

#### 2.6 Statistical Confidence Intervals

The current implementation uses normal-approximation confidence intervals to estimate uncertainty in Monte Carlo results:

$$
CI_{95\%} =
\bar{x} \pm 1.96\frac{s}{\sqrt{N}}
$$

This approximation is appropriate when the sampling distribution of the estimated mean is sufficiently close to normal. However, simulated PnL distributions may be skewed or exhibit unusually large observations, particularly under more volatile market conditions.

The normal approximation may therefore provide an inaccurate representation of uncertainty in some experiments.

Furthermore, comparisons between strategies would benefit from directly quantifying the distribution of their paired performance differences, rather than relying exclusively on separate confidence intervals for each strategy.



### 3. Future Extensions

#### 3.1 Improved Price Modelling

**Extension: Introduce time-varying realised volatility.**

The current experiments investigate a number of constant-volatility market regimes. A natural extension would be to estimate volatility dynamically from recent price returns and incorporate this estimate into the volatility-sensitive quoting strategy.

One possible approach is to calculate rolling realised volatility over a window of $$m$$ observations:

$$
\hat{\sigma}_t =
\sqrt{
\frac{1}{m-1}
\sum_{i=t-m+1}^{t}
(r_i-\bar r_t)^2
}
$$

where $$r_i$$ denotes the observed return and $$\bar r_t$$ is the mean return over the rolling window.

The estimated volatility could then replace the fixed volatility input in the quoting mechanism:

$$
h_t = h_0
\left[
1+\beta
\left(
\frac{\hat{\sigma}_t}{\sigma_0}-1
\right)
\right]
$$

This would allow the market maker to respond dynamically to changes in recent market conditions, rather than assuming that the volatility regime is known and constant throughout the simulation.

An important consideration would be ensuring that the volatility estimate only uses information available at the current time step, avoiding look-ahead bias.

**Further possibilities:**
- Compare rolling realised volatility with exponentially weighted moving average (EWMA) volatility.
- Introduce volatility clustering through a GARCH-type price process.
- Incorporate discontinuous price jumps to investigate strategy performance during sudden market movements.

#### 3.2 Isolating PnL per Execution

**Extension: Separate spread-capture profitability from inventory valuation.**

A more detailed accounting framework could distinguish between the cash flows generated by executions and the mark-to-market changes in outstanding inventory.

The current wealth calculation is:

$$
W_t = C_t+q_tS_t
$$

However, changes in wealth can be decomposed into two components:

$$
\Delta W_t = \Delta C_t + q_{t-1}\Delta S_t
$$

where:

- $$\Delta C_t$$ represents the cash flow generated by executions.
- $$q_{t-1}\Delta S_t$$ represents the change in the market value of inventory held over the price movement.

This decomposition would help distinguish the contribution of execution cash flows from the gains or losses arising through inventory exposure.

For a more direct measure of execution profitability, each buy or sell execution could also be tracked individually. Its subsequent value could be assessed relative to the mid-price at execution, while accounting for the eventual offsetting trade or liquidation of the position.

**Potential performance metrics:**
- Average cash flow per execution.
- Average spread captured per completed buy–sell cycle.
- Mark-to-market inventory contribution.
- Total spread-capture PnL.
- Total PnL after inventory valuation and liquidation costs.

This would provide a clearer understanding of whether improvements in total PnL arise from more effective spread capture or from exposure to favourable price movements.

#### 3.3 Bootstrap Confidence Intervals

**Extension: Use bootstrap resampling to investigate the robustness of Monte Carlo estimates.**

The current normal-approximation confidence intervals may be unreliable when the distribution of simulated PnL is substantially skewed.

A non-parametric bootstrap could be used to estimate confidence intervals without requiring the sampling distribution of PnL to be normally distributed.

The procedure would involve:

1. Collecting the final PnL observations from the Monte Carlo simulations.
2. Randomly sampling observations with replacement to construct a bootstrap sample of the same size.
3. Calculating the mean PnL of the resampled observations.
4. Repeating the process a large number of times to construct a distribution of bootstrap mean estimates.
5. Taking the 2.5th and 97.5th percentiles as the endpoints of an approximate 95% bootstrap confidence interval.

This would allow the bootstrap intervals to be compared against the existing normal-approximation intervals, particularly under volatile and stressed market regimes.

**Paired strategy comparisons**

An additional application would be to quantify the improvement in performance between two strategies directly.

For each Monte Carlo run $$i$$, define the difference in final PnL between strategies A and B:

$$
D_i = PnL_{A,i}-PnL_{B,i}
$$

Since the simulation uses common random numbers across strategies, these differences can be calculated under corresponding market conditions.

Bootstrap resampling of the paired differences would then provide a confidence interval for the mean performance difference:

$$
\bar D = \frac{1}{N}\sum_{i=1}^{N}D_i
$$

This is particularly useful when investigating whether the volatility-sensitive strategy produces a statistically distinguishable improvement over the inventory-aware strategy.

#### 3.4 Full Avellaneda–Stoikov Implementation

**Extension: Replace the simplified inventory adjustment with the full theoretical framework.**

The current model uses a fixed inventory sensitivity coefficient. A future version could implement the original reservation-price formulation:

$$
r = S-q\gamma\sigma^2(T-t)
$$

This would allow the effects of risk aversion, market volatility and time remaining to be investigated independently.

The optimal spread could also be derived and implemented using the Avellaneda–Stoikov framework:

$$
Spread =
\gamma\sigma^2(T-t)
+
\frac{2}{\gamma}
\ln\left(1+\frac{\gamma}{k}\right)
$$

A rigorous extension would require examining the assumptions underpinning the original derivation, including its utility specification, price dynamics and order-arrival model.

In particular, the exponential utility function used in the framework:

$$
U(x)=-e^{-\gamma x}
$$

provides a tractable representation of risk aversion. Investigating why this functional form is selected, and how its mathematical properties influence the resulting optimal quoting policy, would provide a stronger theoretical foundation for the strategy.

The derivation of the optimal spread also warrants further examination, particularly the approximations and assumptions used to obtain a tractable solution.

#### 3.5 More Realistic Order-Flow Dynamics

**Extension: Introduce time-dependent and state-dependent order arrivals.**

The homogeneous Poisson process could be replaced with an inhomogeneous process in which order-arrival intensity varies with time or market conditions.

For example, order-flow intensity could respond to:
- Recent volatility.
- Time of day.
- Market activity.
- The direction and magnitude of recent price movements.

A further extension would be to introduce adverse selection by allowing some incoming orders to be correlated with subsequent price movements.

This would make it possible to investigate whether a strategy that captures a wider spread is necessarily more profitable once the information content of incoming order flow is considered.

#### 3.6 Improved Market Realism

**Extension: Introduce additional market participants and execution constraints.**

The current single-agent framework could be expanded into a simplified limit order book simulation containing multiple liquidity providers and liquidity-taking agents.

This would allow the investigation of:
- Competition between market makers.
- Queue priority and execution probability.
- Partial fills and variable order sizes.
- Transaction costs and rebates.
- Quote-update latency.
- Inventory constraints and forced liquidation.

Such an extension would substantially increase the complexity of the simulation, but would also provide a more realistic environment for evaluating the strategies.


### 4. Further Theoretical Investigation

In addition to the implementation extensions above, several theoretical questions emerged during the development of the model:

1. **Geometric Brownian Motion:** How does GBM relate to standard Brownian motion, and how does the introduction of a proportional drift and diffusion term produce the GBM price process?

2. **Expected values of nonlinear functions:** How should expectations involving nonlinear functions of stochastic variables be evaluated, and why is the expected value of a nonlinear transformation generally different from the transformation of the expected value?

3. **Exponential utility:** Why is the market maker's utility function represented by an exponential function, and how does this functional form mathematically represent risk aversion?

4. **Derivation of the optimal spread:** How is the Avellaneda–Stoikov optimal spread derived, and what assumptions and approximations are required to obtain the final expression?

These questions provide a route towards a more rigorous understanding of the mathematical foundations of the model, particularly the relationship between stochastic price processes, utility maximisation and optimal market-making decisions.


### 6. Concluding Remarks

The current simulation provides a controlled environment for examining the effects of inventory management and volatility-sensitive quoting. Its simplified structure makes it possible to isolate individual mechanisms and compare strategies under consistent stochastic market conditions.

However, the results should be interpreted within the assumptions of the model. In particular, constant-volatility GBM, simplified Poisson order arrivals, fixed inventory sensitivity and the absence of adverse selection limit the extent to which the findings can be generalised to real financial markets.

The proposed extensions offer several directions for further development. Improving the statistical treatment of the results and separating execution profitability from inventory valuation would strengthen the existing analysis, while dynamic volatility estimation and a fuller implementation of the Avellaneda–Stoikov framework would deepen the model's theoretical and computational scope.
