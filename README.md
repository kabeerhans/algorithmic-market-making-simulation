## Market Making Simulation README

Computational Study of Fixed-Spread, Inventory-Aware, and Volatility-Sensitive Market-Making Strategies 

### 1. Overview

Market making is the continuous quoting of bid (buy) and ask (sell) prices of an asset that maintains liquidity in the market. The market maker offers immediacy by stepping in to match trades of buyers and sellers and takes on the risk of a quoted asset based on their estimation of its fair trading price. The compensation for market makers comes in the form of the bid-ask spread, the margin between the buying and selling price. 

Different market making strategies can have varied results under different market conditions, with the success of a strategy being evaluated through various metrics, not simply mean profitability (PnL). 

This algorithmic market making study analyses three market making strategies, each more iteratively refined, starting with a basic fixed-spread strategy before implementing an inventory-sensitivity and finally incorporating volatility-awareness. This project develops a Python-based agent simulation of a simplified financial market to investigate how different quoting and inventory-management mechanisms influence market-making performance under stochastic market conditions.

The simulation models price dynamics using Geometric Brownian Motion and stochastic order arrivals using a Poisson-based execution process. The three strategies are run through Monte Carlo simulations and parameter sensitivity experiments under various market conditions to examine the relationship between profitability, inventory exposure and trading risk. 

### 2. Research Question & Objectives

RQ: How do inventory management and volatility-sensitive quoting affect the profitability and risk of a market-making algorithm under stochastic market conditions?

The project investigates the following objectives:

  1. Develop a stochastic market simulation incorporating price dynamics and probabilistic order execution.
  2. Implement and compare three market-making strategies with different approaches to inventory and spread management.
  3. Quantify the effects of key model parameters on profitability and risk through Monte Carlo simulations.
  4. Investigate strategy performance across different simulated market regimes.
  5. Evaluate the trade-offs between profitability, inventory exposure and risk.

### 3. Mathematical Model Architecture
#### 3.1 Stochastic Price Process

A stochastic price process is a mathematical model describing how an asset's price evolves randomly over time.

Prices change as a consequence of many interacting factors:

- New information about companies and the economy
- Buy and sell orders
- Changes in investor expectations
- Market liquidity
- Unanticipated events

It is impractical to model every individual influence in a simplified market-making simulation. Instead, we represent the aggregate effect of these influences through a stochastic process. We denote the underlying asset's mid-price at time $t$ by $S_T$. The mid-price is the reference market price, conventionally defined as the midpoint between the best available bid $B_t$ and ask $A_t$:

$$
S_t= \frac{B_t + A_t}{2}
$$

In our simplified simulator, we do not construct a full order book. We generate $S_t$ directly and allow our market maker to quote around it.

#### 3.2 Geometric Brownian Motion
We will use geometric Brownian motion (GBM), rather than reproducing the arithmetic Brownian motion specification in the original paper (Avellaneda & Stoikov, 2006).

Justification can be found under Entry 1 of Decision Rationale Log. 

The GBM process is:

$$
dS_t= \mu S_tdt + \sigma S_tdW_t
$$

where:

- $\mu$ is the drift, representing the expected instantaneous percentage growth rate
- $\sigma$ is annualised percentage volatility
- $W_t$ is standard Brownian motion

For our baseline simulation:

$$
\mu =0
$$

This removes directional price appreciation or depreciation as a systematic source of profitability. It allows us to focus on the market-making strategies themselves and the comparative effects of inventory and volatility. More on this under entry 2 of Decision Rationale Log. GBM has several useful properties:

- Prices remain strictly positive
- Price changes are proportional to the current price
- Percentage returns are normally distributed over fixed intervals
- Its discrete-time evolution can be simulated exactly under constant parameters

The solution to the GBM stochastic differential equation is:

$$
S_t=S_0\exp\left[
\left(\mu-\frac{\sigma^2}{2}\right)t+
\sigma W_t
\right].
$$

Therefore, the exact discrete-time update is:

$$
S_{t+\Delta t}=
S_t\exp\left[
\left(\mu-\frac{\sigma^2}{2}\right)\Delta t
+
\sigma\sqrt{\Delta t}Z_t
\right]
$$

where:

$$
Z_t\sim\mathcal N(0,1).
$$

This equation is particularly convenient because we can generate a random normal variable at each time step and calculate the next price directly. The correction term $-\frac{\sigma^2}{2}$ appears because of the mathematics of stochastic calculus (Itô's lemma). It ensures that the expected price growth rate is $\mu$, rather than being inadvertently increased by the volatility term. For a more detailed treatment of GBM, see the supplementary mathematical finance reference (Mathematical Finance).

#### 3.3 Stochastic Order Arrivals
A market maker places two quotes:

- A bid, at which it is willing to buy
- An ask, at which it is willing to sell

However, simply posting these quotes does not guarantee a transaction. A transaction occurs only when an external market participant is willing to trade against one of the market maker's quotes.

For example:

- An external seller accepts the market maker's bid
- An external buyer accepts the market maker's ask

We therefore need a mathematical model describing when these external orders arrive. Avellaneda and Stoikov use Poisson processes to model the arrival of market orders. There are certain limitations associated with this approach that are mentioned under Decision Rationale Log Entry 003.

#### 3.4 Poisson Process for Order Arrivals 
A Poisson process is a stochastic (random) process that models the number of events occurring within a given time interval. Let $N(t)$ represent the number of events that have occurred by time $t$.

For a homogeneous Poisson process with constant intensity $\lambda$:

$$
N(t+\Delta t)-N(t)
\sim \text{Poisson}(\lambda\Delta t)
$$

The probability of observing exactly $n$ arrivals in an interval of length $\Delta t$ is:

$$
P(N=n)=
\frac{(\lambda\Delta t)^n e^{-\lambda\Delta t}}{n!}
$$

The parameter $\lambda$ represents the expected number of arrivals per unit of time.

For example, if orders arrive at an average rate of 10 per trading day:

$$
\lambda=10.
$$

Then, over one trading day:

$$
E[N(1)]=10
$$

The number of arrivals is random, however. It is not guaranteed to be exactly 10.

A homogeneous Poisson process assumes:

1. Arrivals occur independently
2. The average arrival rate remains constant over the relevant interval
3. The probability of multiple arrivals in an infinitesimally short interval is negligible

These assumptions make Poisson processes mathematically convenient. They also simplify the computational model substantially. For a more detailed treatment of Poisson processes and their assumptions, see the stochastic processes reference (Poisson Processes, MIT). 

We need two distinct arrival processes.

Let:

$$
N_t^b=\text{number of external sellers hitting our bid}
$$

$$
N_t^a=\text{number of external buyers lifting our ask}
$$

Their intensities are:

$$
\lambda_b~~~~~~~~\lambda_a
$$

These are distinct because the market maker's bid and ask quotes can have different distances from the mid-price.

For example, if the market maker is quoting:

$$
b_t=99.90~~~~~~a_t=100.10
$$

with a mid-price of $S_t = 100$, both quotes are 0.10 away from the mid-price. However, if the market maker adjusts its quotes because of its inventory, the distances may no longer be equal. One of the central assumptions in Avellaneda–Stoikov is that the likelihood of an order executing depends on how far the market maker's quote is from the mid-price. They use an exponential intensity function:

$$
\lambda(\delta)=Ae^{-k\delta}
$$

where:

- $A$ is the baseline arrival intensity
- $k$ measures sensitivity to quote distance
- $\delta$ is the distance between the quote and the mid-price

For this project:

$$
\delta_b=S_t-b_t
$$

$$
\delta_a=a_t-S_t
$$

Thus:

$$
\lambda_b=Ae^{-k(S_t-b_t)}
$$

$$
\lambda_a=Ae^{-k(a_t-S_t)}
$$

The exponential function provides a convenient way to model declining execution intensity as a quote becomes less competitive. As a sanity check, we can confirm that quoting an extremely low bid price relative to the mid-price will be severely uncompetitive and the intensity of arrivals will be low. Similarly, quoting an extremely high bid price will also cause the intensity of arrivals to be very low. Both these situation have large $\delta$ terms that bring $\lambda$ to zero quickly. 

Suppose:

$$
A=10~~~~~k=5
$$

If the quote is 0.10 away from the mid-price:

$$
\lambda=10e^{-5(0.10)}
$$

$$
\lambda\approx6.07
$$

If the quote is 0.20 away:

$$
\lambda=10e^{-5(0.20)}
$$

$$
\lambda\approx3.68
$$

Moving the quote further away reduces its expected execution frequency.

This produces the central trade-off in market making:
- Narrower spreads increase execution frequency but reduce the profit earned per trade.
- Wider spreads increase the potential profit per execution but reduce the likelihood of trading.

The exponential relationship is a modelling assumption, not a universal law of financial markets. It is useful because it is positive, smooth and mathematically tractable. The same functional form is used in the original Avellaneda–Stoikov model and so is justified to be used here (Avellaneda & Stoikov, 2006).

#### 3.5 Bernoulli Approximation
A Poisson process can generate zero, one or several arrivals within a time interval. However, for our first version, we will simplify this by allowing at most one execution on each side per time step. This is a technical limitation to the model but the probability of two arrivals within the same infinitesimal time interval is three orders of magnitude smaller than that of one arrival, and so can be considered negligible. 

We therefore model execution as a Bernoulli random variable:

$$
X_b\sim\text{Bernoulli}(p_b)
$$

$$
X_a\sim\text{Bernoulli}(p_a)
$$

A Bernoulli random variable can take only two values:

$$
X =
\begin{cases}
1 & \text{if an execution occurs}\\
0 & \text{otherwise}
\end{cases}
$$

We generate the events using independent uniform random variables:

$$
U_b,U_a\sim\text{Uniform}(0,1)
$$

Then:

$$
X_b =
\begin{cases}
1 & U_b < p_b\\
0 & U_b \geq p_b
\end{cases}
$$

and similarly for $X_a$.

This works because a uniformly distributed random number is equally likely to lie anywhere between zero and one. Consequently, the probability that it falls below $p_b$ is exactly $p_b$.

For example, if:

$$
p_b=0.006
$$

then approximately 0.6% of independently generated uniform random numbers will fall below this threshold. Over a large number of time steps, the observed execution frequency should approach the theoretical probability.

#### 3.6 Inventory & Wealth Accounting
Let:

$$
C_t=\text{cash balance at time }t
$$

$$
q_t=\text{inventory at time }t
$$

$$
S_t=\text{underlying mid-price at time }t
$$

The market maker's state can be represented by:

$$
(C_t,q_t)
$$

We begin with:

$$
C_0=10,000
$$

$$
q_0=0
$$

The initial wealth is:

$$
W_0=C_0+q_0S_0=10,000.
$$

When an external seller accepts our bid, the market maker purchases one unit.

Therefore:

$$
q_{t+1}=q_t+1
$$

$$
C_{t+1}=C_t-b_t
$$

The market maker's cash decreases because it pays the bid price, while inventory increases because it receives the asset. When an external buyer accepts our ask, the market maker sells one unit.

Therefore:

$$
q_{t+1}=q_t-1
$$

$$
C_{t+1}=C_t+a_t
$$

Cash increases because the market maker receives payment, while inventory decreases because it gives up the asset. The total wealth of the market maker is:

$$
W_t=C_t+q_tS_t
$$

This is called mark-to-market valuation because inventory is valued at the current market price.

Profit and loss is:

$$
PnL_t=W_t-W_0
$$

This is the most important accounting equation in the project.

Worked example:

- Initial mid-price = 100
- Initial cash = 10,000
- Initial inventory = 0
- The market maker buys one unit at 99.90
- The mid-price subsequently rises to 100.10

Immediately after the purchase:

$$
C=10000-99.90=9900.10
$$

$$
q=1
$$

At the new mid-price:

$$
W=9,900.10+1(100.10)
$$

$$
W=10,000.20
$$

Therefore:

$$
PnL=10,000.20-10,000=0.20
$$

The market maker has gained 0.20 in mark-to-market wealth. This example demonstrates why inventory must be included in the accounting. In reality, market makers have capital constraints and risk limits. They cannot accumulate unlimited inventory.

We impose:

$$
-q_{\max}\leq q_t\leq q_{\max}
$$

For our baseline:

$$
q_{\max}=10
$$

Thus:

$$
-10\leq q_t\leq10
$$

If the market maker is already holding 10 units, it cannot accept another bid execution. If it is holding -10 units, it cannot accept another ask execution. This creates a simple risk-control mechanism. The inventory constraint must be enforced at the execution stage, not merely checked after the entire simulation.


### 4. Trading strategies

#### 4.1 Fixed-Spread Strategy
This strategy is designed to capture the bid–ask spread. The market maker buys at a price below the mid-price and sells at a price above the mid-price. If it can consistently execute both sides and the mid-price does not move adversely between transactions, it can earn the difference between its purchase and sale prices.

For example:

$$
S_t=100
$$

$$
b_t=99.90,\qquad a_t=100.10.
$$

The market maker is quoting a total spread of:

$$
a_t-b_t=0.20
$$

If it buys one unit at 99.90 and subsequently sells one unit at 100.10, it earns:

$$
100.10-99.90=0.20
$$

This is the gross trading gain before any fees or other costs. However, the market maker cannot assume that it will always complete both sides of a transaction. It may buy an asset and be unable to sell it immediately, leaving it exposed to price movements. The first strategy is the simplest possible market-making algorithm: a fixed-spread strategy. It quotes a constant distance $h_0$ from the current mid-price:

$$
b_t=S_t-h_0
$$

$$
a_t=S_t+h_0
$$

where:

- $b_t$ is the bid price
- $a_t$ is the ask price
- $S_t$ is the mid-price
- $h_0$ is the fixed half-spread

The total quoted spread is:

$$
a_t-b_t=2h_0
$$

For our baseline:

$$
h_0=0.10
$$

Consequently, the total spread is 0.20.

However, there are two significant risks.

First: inventory accumulation.

If external sellers repeatedly hit the bid, the market maker accumulates positive inventory.

Second: adverse price movements.

Suppose the market maker buys at 99.90, but the mid-price subsequently falls to 99.50. Its inventory is now worth less than the amount paid.

The market maker can therefore lose money despite having quoted a positive spread. This is precisely why inventory management is important in market-making models.

#### 4.2 Inventory-Aware Strategy
A market maker does not simply want to maximise the number of transactions or the spread earned per transaction. It also needs to control the amount of inventory it holds. This necessity can be evidenced by examining two situations: 

Situation A: Positive Inventory

The market maker owns 8 units of the asset. It is exposed to the risk of the price falling. It would therefore prefer to sell some of its inventory and avoid purchasing additional units.

Situation B: Negative Inventory

The market maker has sold more units than it owns, leaving it short 8 units. It is exposed to the risk of the price rising. It would therefore prefer to buy units back and reduce its short position.

A fixed-spread strategy does not distinguish between these situations. An inventory-aware strategy does.

Avellaneda and Stoikov introduce the concept of a reservation price. The reservation price is the market maker's personal valuation of the asset, taking its inventory risk into account. In Avellaneda and Stoikov’s model, the reservation price is:

$$
r(S, q, t)=S_t-q_t\gamma\sigma^2(T-t)
$$

where:

- $S_t$ is the market mid-price.
- $q_t$ is the market maker's inventory.
- $\gamma$ represents the market maker's risk aversion.
- $\sigma$ is the price volatility parameter.
- $T-t$ is the remaining time until the trading horizon.

This is one of the most important results from their paper. A crucial property of this reservation price is that it moves. 

Consider the term:

$$
-q_t\gamma\sigma^2(T-t)
$$

If inventory is positive:

$$
q_t>0,
$$

then:

$$
r_t<S_t
$$

The reservation price moves below the market mid-price. The market maker is effectively valuing the asset less highly because it already owns a substantial quantity. Conversely, if inventory is negative:

$$
q_t<0
$$

then:

$$
r_t>S_t
$$

The market maker values the asset more highly because it wants to reduce its short position. This is an intuitive mechanism for inventory management. The reservation price adjustment depends on three factors:

Inventory $q_t$**:** greater inventory creates greater exposure to adverse price movements.

Risk aversion $\gamma$**:** a more risk-averse market maker places greater importance on reducing inventory.

Volatility $\sigma^2$**:** higher volatility increases the uncertainty surrounding the future value of inventory.

The remaining time $T-t$ also matters. In the original model, inventory risk is more important when there is more time for adverse price movements to occur before the trading horizon. As the terminal time $T$ approaches, this particular inventory-risk adjustment decreases. This equation is derived from the market maker's exponential utility optimisation problem, rather than being merely an arbitrary adjustment rule. In short, assuming an exponential model for the utility of this market maker captures its inventory sensitivity but an further exploration and rigorous assessment of this model can be analysed further. (Avellaneda & Stoikov, 2006) We will not reproduce the full optimal-control derivation from Avellaneda–Stoikov. Instead, we will implement a simplified inventory adjustment:

$$
r_t=S_t-\eta q_t
$$

where $\eta$ is an inventory sensitivity parameter.

This is a deliberately simplified heuristic inspired by the reservation-price concept. It retains the essential behaviour:

- Positive inventory shifts the reservation price down
- Negative inventory shifts it up
- A larger $\eta$ produces a stronger inventory response.

The parameter $\eta$ absorbs the effects of risk preference and other scaling factors into one adjustable coefficient. Importantly, it is not numerically identical to $\gamma\sigma^2(T-t)$ in the original model. This decision has been logged under the 004 entry of the Decision Rationale Log. 

We place a symmetric spread around our adjusted reservation price:

$$
b_t=r_t-h_0
$$

$$
a_t=r_t+h_0
$$

Substituting the reservation-price equation:

$$
b_t=S_t-\eta q_t-h_0
$$

$$
a_t=S_t-\eta q_t+h_0
$$

#### 4.3 Volatility-Sensitive Strategy
Volatility measures the magnitude of uncertainty surrounding price movements. A market maker operating in a low-volatility environment faces relatively smaller expected price fluctuations. In a high-volatility environment, however, the mid-price can move significantly between the time a quote is submitted and the time it is executed. This creates a greater risk of adverse selection.

For example:

Suppose the market maker posts an ask at 100.10 while the mid-price is 100. If the market price rapidly rises to 100.50, a buyer who purchases at 100.10 has effectively bought below the new market value. The market maker has sold too cheaply. This illustrates why a market maker may want to widen its spread when volatility increases. The original Avellaneda–Stoikov model incorporates volatility into the reservation-price and optimal-spread calculations. In their framework, volatility affects the inventory-risk component of the reservation price:

$$
r_t=S_t-q_t\gamma\sigma^2(T-t)
$$

The optimal total spread also contains a volatility-dependent component:

$$
\text{Spread}=
\gamma\sigma^2(T-t)
+
\frac{2}{\gamma}
\ln\left(1+\frac{\gamma}{k}\right)
$$

under the paper's notation and model assumptions.

The first term reflects inventory risk over the remaining horizon. The second term reflects the relationship between risk aversion $\gamma$ and the sensitivity of order arrivals to quote distance $k$. The full derivation is more involved than the simplified quoting rule we will implement. The original paper derives these quotes from an optimisation problem involving expected utility and execution intensities. This can potentially be explored further in later versions of this project. 

Our third strategy combines inventory-aware quoting with a volatility-sensitive spread.

First, we retain the reservation price:

$$
r_t=S_t-\eta q_t
$$

Next, we introduce a volatility-dependent half-spread:

$$
h_t=h_0\left[
1+\beta\left(\frac{\sigma_t}{\sigma_0}-1\right)
\right]
$$

where:

- $h_0$ is the baseline half-spread
- $\sigma_t$ is the current volatility regime
- $\sigma_0$ is the baseline volatility
- $\beta$ controls the strength of the volatility adjustment.

The ratio:

$$
\frac{\sigma_t}{\sigma_0}
$$

is dimensionless, making the formula dimensionally consistent.

At baseline volatility:

$$
\sigma_t=\sigma_0
$$

and therefore:

$$
h_t=h_0
$$

When volatility rises:

$$
\sigma_t>\sigma_0
$$

the half-spread increases.

When volatility falls:

$$
\sigma_t<\sigma_0
$$

the half-spread decreases.

Finally, our quotes are:

$$
b_t=r_t-h_t
$$

$$
a_t=r_t+h_t
$$

### 5. Experimental Methodology

The project evaluates three market-making strategies using a stochastic simulation framework:

1. **Fixed Spread:** Quotes symmetrically around the current mid-price using a constant half-spread.
2. **Inventory-Aware:** Adjusts the reservation price according to the market maker's current inventory, discouraging further accumulation of an existing position.
3. **Volatility-Sensitive:** Combines inventory-aware quoting with a dynamically adjusted half-spread based on the ratio of current market volatility to a reference volatility.

Market prices are simulated using Geometric Brownian Motion (GBM), while external buy and sell order arrivals are modelled using Poisson processes with exponentially decreasing arrival intensity as quote distance increases.

The experimental investigation is divided into three stages:

- **Stage 1 — Baseline and Parameter Sensitivity:** Compares strategy performance under baseline conditions and investigates the individual effects of volatility, volatility sensitivity, arrival intensity, arrival sensitivity, base half-spread and inventory sensitivity. Experiments are conducted at both 20% and 30% annualised volatility where relevant.
- **Stage 2 — Parameter Interactions:** Investigates the interaction between market volatility and the volatility-sensitivity coefficient using a two-dimensional parameter grid. Mean PnL and PnL standard deviation are evaluated across different combinations.
- **Stage 3 — Market Regimes:** Evaluates all three strategies under six simulated market regimes, varying volatility, arrival intensity and quote-distance sensitivity.

Each experimental configuration is evaluated using 500 Monte Carlo simulations. Performance is assessed using mean final PnL, PnL standard deviation, probability of loss, maximum inventory and maximum drawdown. Confidence intervals are also calculated to quantify uncertainty in estimated mean performance.

### 6. Results

The experiments demonstrate that inventory management and volatility-sensitive quoting can improve the risk-return profile of a market-making strategy, although their effectiveness depends on prevailing market conditions and parameter selection.

**Baseline experiments:** At 20% volatility, the inventory-aware strategy improves mean PnL by approximately 4.25% relative to the fixed-spread strategy, while reducing PnL variability by approximately 28%. At 30% volatility, the volatility-sensitive strategy achieves approximately 23.5% higher mean PnL than the fixed-spread baseline, alongside a reduction in PnL variability of approximately 31%.

**Parameter sensitivity:** The effectiveness of the refined strategies is strongly dependent on parameter selection. Inventory sensitivity must be calibrated carefully, as excessive inventory penalties can reduce profitability. Increasing the base half-spread generally reduces PnL variability, although excessively wide quotes can reduce execution frequency and profitability. Higher arrival intensity increases mean PnL, but can also increase risk, particularly for the fixed-spread strategy.

**Volatility interaction:** The volatility-sensitivity experiment demonstrates that the optimal sensitivity coefficient depends on the prevailing volatility regime. Lower sensitivity values generally favour profitability at lower volatility levels, whereas higher sensitivity values produce more favourable risk-return outcomes at elevated volatility levels. This suggests that a fixed volatility-sensitivity coefficient may not be optimal across all market conditions.

**Market regimes:** The volatility-sensitive strategy produces the strongest overall risk-return profile in several elevated-volatility regimes. In particular, it achieves the highest mean PnL under both the Volatile and Volatile-High-Activity regimes, while maintaining lower PnL variability than the fixed-spread strategy. However, under Active conditions, the fixed-spread strategy achieves the highest mean PnL. The results therefore indicate that inventory and volatility adjustments are not universally beneficial, but depend on the interaction between market volatility and order-flow characteristics.

Overall, the experiments suggest that incorporating inventory and volatility information can improve market-making performance, particularly under elevated volatility. However, parameter calibration remains crucial, and no single strategy consistently dominates across every simulated regime.

### 7. Conclusions

This project developed and evaluated a simplified stochastic market-making simulator to investigate how inventory management and volatility-sensitive quoting influence algorithmic trading performance.

The findings indicate that incorporating inventory information can reduce PnL variability and improve risk management relative to a fixed-spread approach. Further incorporating volatility-sensitive quoting can provide additional improvements under elevated-volatility conditions.

However, the experiments also demonstrate that strategy performance is highly dependent on market conditions and parameter calibration. In particular, excessive inventory or volatility sensitivity can negatively affect profitability, while fixed-spread quoting can remain competitive under certain high-activity or low-volatility conditions.

The project provides a computational framework for investigating these relationships and establishes a foundation for more sophisticated market-making models incorporating dynamic volatility estimation, improved execution modelling and statistical inference.

### 8. Limitations and Future Work

The current implementation relies on several simplifying assumptions that limit its representation of real financial markets.

**Market dynamics:** Prices are modelled using GBM, which assumes continuous price paths and normally distributed log returns. This excludes important empirical features such as jumps, volatility clustering, fat tails and mean reversion. Future work could investigate alternative stochastic processes and incorporate regime-switching volatility.

**Order-flow modelling:** Order arrivals are represented using simplified Poisson processes, with at most one execution per side per time step. The model does not account for order-book depth, queue position, market impact, latency or adverse selection. A more sophisticated limit order book simulation could provide a more realistic representation of execution dynamics.

**Volatility estimation:** The volatility-sensitive strategy uses a specified market volatility rather than estimating volatility dynamically from observed prices. A natural extension would be to implement rolling realised volatility using recent returns, allowing the market maker to respond to changing volatility without relying on known underlying market parameters.

**Profitability measurement:** Final PnL includes both cash flows from executions and changes in the marked-to-market value of inventory. Consequently, it does not isolate the profitability generated directly by capturing the bid-ask spread. Future work could separate execution-related cash flows from inventory revaluation and calculate PnL per execution.

**Statistical inference:** Confidence intervals currently use a normal approximation. This may be inaccurate where the simulated PnL distribution is skewed or exhibits heavy tails. Bootstrap confidence intervals could provide a more robust alternative. Paired bootstrap comparisons using common random numbers would also allow more direct quantification of the performance differences between strategies.

**Theoretical extensions:** The inventory adjustment is a simplified linear approximation rather than the full optimal reservation-price formulation derived by Avellaneda and Stoikov. Future work could implement the complete framework, investigate the assumptions underlying its optimal spread derivation, and compare its performance against the heuristic strategies developed here.

Additional theoretical investigation could examine the mathematical foundations of GBM, exponential utility and the expected values of nonlinear stochastic functions used in the model.

### 9. Reproducibility

The project is implemented in Python using NumPy, Pandas, SciPy and Matplotlib.

All experiments use a consistent simulation framework and centralised model parameters. Monte Carlo simulations are generated using NumPy's random number generation facilities, with a fixed initial seed to support reproducibility.

Common random numbers are used where applicable, allowing strategies to be evaluated under corresponding simulated market conditions and reducing random variation in comparative experiments.

To reproduce the experiments:

1. Clone the repository.
2. Install the dependencies listed in `requirements.txt`.
3. Run the relevant experiment scripts in the `experiments/` directory.
4. Inspect the generated CSV files and figures in the results directory.

The principal baseline configuration uses an initial mid-price of 100, annualised volatility of 20%, zero drift, 1,000 time steps per trading day and 500 Monte Carlo simulations per strategy.

All parameter values, random seeds and experimental configurations are documented in the source code. Results are generated from synthetic market conditions and should therefore be interpreted as simulation-based findings rather than empirical evidence of real-world trading profitability.

### 10. References

Avellaneda, Marco, and Sasha Stoikov. ‘High-Frequency Trading in a Limit Order Book’. Quantitative Finance, vol. 8, no. 3, Apr. 2008, pp. 217–24. DOI.org (Crossref), https://doi.org/10.1080/14697680701381228.

Derman, Emanuel, et al. ‘Implied Trinomial Tress of the Volatility Smile’. The Journal of Derivatives, vol. 3, no. 4, May 1996, pp. 7–22. DOI.org (Crossref), https://doi.org/10.3905/jod.1996.407952.

Gallager, Robert G. Discrete Stochastic Processes. Springer US, 1996. DOI.org (Crossref), https://doi.org/10.1007/978-1-4615-2329-1.

Talponen, Jarno. ‘On Volatility Smile and an Investment Strategy with Out-of-the-Money Calls’. Mathematics and Financial Economics, vol. 10, no. 2, Mar. 2016, pp. 113–25. DOI.org (Crossref), https://doi.org/10.1007/s11579-015-0152-6.

