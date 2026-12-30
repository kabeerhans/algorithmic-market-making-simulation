# Literature Review

### 1. Avellaneda and Stoikov (2008) — High-Frequency Trading in a Limit Order Book

**CENTRAL THEORETICAL REFERENCE**

Reference: Avellaneda, Marco, and Sasha Stoikov. Quantitative Finance, 8(3), 2008, pp. 217–224.
Read the paper — DOI: 10.1080/14697680701381228

Avellaneda and Stoikov develop a mathematical framework for determining optimal bid and ask quotes for a market-making agent operating in a limit order book. Their approach combines the market maker's inventory-related risk preferences with the probability of incoming orders executing at different quote prices.

A central feature of their framework is the reservation price, which represents the market maker's subjective valuation of an asset given their existing inventory. Under their finite-horizon formulation, it takes the form:
$$
r(S,q,t)=S-q\gamma\sigma^2(T-t)
$$

where $$S$$ is the mid-price, $$q$$ is inventory, $$\gamma$$ represents risk aversion, $$\sigma$$ is volatility and $$T-t$$ is the remaining trading horizon.

The model also derives optimal quote distances by balancing the profitability of wider spreads against the probability of execution. In particular, order-arrival intensity is modelled as a decreasing function of quote distance. This establishes the relationship between market liquidity and the market maker's optimal quoting decisions.

**Relevance to this project:**

This paper provides the primary theoretical foundation for the three market-making strategies. The inventory-aware strategy adopts a simplified version of the reservation-price adjustment, while the volatility-sensitive strategy extends the quoting mechanism by making the half-spread responsive to changes in volatility.

The paper also motivates the use of an exponential order-arrival intensity function and provides the theoretical background for investigating the relationship between inventory risk, volatility and optimal spreads.

**Limitations and interpretation:**

The project does not implement the complete Avellaneda–Stoikov optimisation framework. Instead, it uses a fixed inventory sensitivity coefficient, \(\eta\), to approximate the inventory-dependent reservation price. Similarly, the volatility-sensitive spread is a heuristic extension rather than the optimal spread derived in the original paper.

The distinction is important: the project investigates mechanisms inspired by Avellaneda and Stoikov, rather than attempting to reproduce their optimal strategy.

### 2. Derman, Kani and Chriss (1996) — Implied Trinomial Trees of the Volatility Smile

**SUPPLEMENTARY VOLATILITY-MODELLING REFERENCE**

Reference: Derman, Emanuel, Iraj Kani and Neil Chriss. The Journal of Derivatives, 3(4), 1996, pp. 7–22.
Read the paper — DOI: 10.3905/jod.1996.407952

Derman, Kani and Chriss investigate the construction of implied trinomial trees that incorporate the volatility smile observed in options markets. The central motivation is that conventional constant-volatility models, such as the Black–Scholes framework, do not adequately reproduce the volatility patterns implied by market option prices.

The authors demonstrate how trinomial trees can be constructed to incorporate a volatility structure that varies across both asset-price levels and time. Unlike conventional trees with fixed spacing, implied trinomial trees allow the underlying state space to be selected flexibly, with transition probabilities subsequently determined to remain consistent with observed market prices.

This provides a discrete framework for representing more complex stochastic price dynamics than those captured by a constant-volatility model.

**Relevance to this project:**

The paper provides useful background for understanding the limitations of assuming constant volatility throughout a simulated trading period. In the current project, volatility is treated as a fixed parameter within each experiment, with different values used to represent distinct market regimes.

Derman et al. demonstrate that volatility can instead vary across both price levels and time. This provides theoretical motivation for future extensions involving time-dependent volatility estimates or more sophisticated stochastic price processes.

**Limitations and interpretation:**

The paper primarily concerns option pricing and the construction of implied volatility models, rather than market-making strategy optimisation. Its methods are therefore not directly implemented in the current simulator.

Nevertheless, its treatment of non-constant volatility highlights an important limitation of the project's GBM framework: a constant-volatility assumption is a useful modelling simplification, but it does not capture the full structure of volatility observed in financial markets.

### 3. Gallager (1996) — Discrete Stochastic Processes

**PROBABILITY AND STOCHASTIC-PROCESS REFERENCE**

Reference: Gallager, Robert G. Discrete Stochastic Processes. Springer US, 1996.
Read the book — DOI: 10.1007/978-1-4615-2329-1

Gallager provides a systematic introduction to stochastic processes, with particular emphasis on the mathematical foundations of probabilistic systems that evolve over time. The book covers Poisson processes, renewal processes, finite and countably infinite Markov chains, and random walks and martingales.

Its treatment of Poisson processes is particularly relevant to the project's modelling of stochastic order arrivals. A Poisson process provides a framework for describing the number of independent events occurring within a specified time interval, given a defined arrival intensity.

For an arrival process with intensity $$\lambda$$, the probability of observing no arrivals during an interval of length $$\Delta t$$ is:
$$
P(N(\Delta t)=0)=e^{-\lambda\Delta t}
$$

Consequently, the probability of at least one arrival is:
$$
P(N(\Delta t)\geq 1)=1-e^{-\lambda\Delta t}
$$

This expression provides the basis for the execution probability used in the simulator.

**Relevance to this project:**

Gallager provides the probabilistic foundations for the order-arrival mechanism. The project uses a Poisson-based execution model in which arrival intensity depends on the distance between the market maker's quote and the mid-price.

The discrete-time implementation converts the continuous-time Poisson arrival probability into a Bernoulli event for each simulation step. This allows stochastic execution events to be generated using pseudorandom uniform variables.

The book also provides useful theoretical context for understanding the distinction between Poisson processes, renewal processes and Markov processes, which may become relevant when developing more sophisticated order-flow models.

**Limitations and interpretation:**

The book establishes the mathematical properties of stochastic processes, but does not specifically address financial order books or market-making strategies. The application of Poisson processes to order arrivals is therefore a modelling decision made within the project, rather than a market-specific result established by Gallager.

Furthermore, the current implementation assumes that the probability of multiple arrivals within one simulation time step is negligible. This is an approximation to the underlying Poisson process and becomes less accurate as the time step increases relative to the arrival intensity.

### 4. Talponen (2016) — On Volatility Smile and an Investment Strategy with Out-of-the-Money Calls

**SUPPLEMENTARY VOLATILITY AND OPTION-PRICING REFERENCE**

Reference: Talponen, Jarno. Mathematics and Financial Economics, 10(2), 2016, pp. 113–125.
Read the paper — DOI: 10.1007/s11579-015-0152-6

Talponen examines the relationship between volatility smile, option pricing and the implications of conventional Black–Scholes–Merton assumptions for investment strategies involving short-expiry, out-of-the-money European call options.

The paper considers a simple investment strategy that appears particularly attractive under the Black–Scholes–Merton framework. It then investigates the implications of reconciling this result with a consistent asset-pricing framework, arguing that adjustments to the pricing rule and associated state-price densities lead to a volatility smile.

The central contribution is its examination of how apparently attractive strategies under simplified pricing assumptions can reveal inconsistencies or limitations when considered within a broader financial framework.

**Relevance to this project:**

Although the paper does not directly address market making, it provides supplementary context for understanding why simplified assumptions about volatility and asset pricing can produce misleading conclusions about trading performance.

This is relevant to the interpretation of the project's simulated results. The use of constant-volatility price dynamics and simplified execution assumptions provides a controlled environment for comparing strategies, but profitability observed within that environment should not automatically be interpreted as evidence of real-world trading performance.

The paper also reinforces the importance of considering the consistency of a model's assumptions when interpreting the results of a quantitative trading strategy.

**Limitations and interpretation:**

Talponen's analysis focuses on option pricing and investment strategies involving out-of-the-money calls, rather than market-making algorithms. Its results are therefore not directly transferable to the strategies investigated in this project.

Its value is primarily conceptual: it illustrates how the assumptions underlying a financial model can influence the apparent profitability of a strategy.
