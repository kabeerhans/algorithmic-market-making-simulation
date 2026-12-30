# Theoretical Background

## 1. Stochastic Price Process

### 1.1 Overview of Stochastic Price Processes

A stochastic price process is a mathematical model describing how an asset's price evolves randomly over time.

Prices change as a consequence of many interacting factors:

- New information about companies and the economy
- Buy and sell orders
- Changes in investor expectations
- Market liquidity
- Unanticipated events

It is impractical to model every individual influence in a simplified market-making simulation. Instead, we represent the aggregate effect of these influences through a stochastic process.

We denote the underlying asset's mid-price at time $t$ by $S_t$.

The mid-price is the reference market price, conventionally defined as the midpoint between the best available bid $B_t$ and ask $A_t$:

$$
S_t= \frac{B_t + A_t}{2}
$$

In our simplified simulator, we do not construct a full order book. We generate $S_t$ directly and allow our market maker to quote around it.

### 1.2 Brownian Motion

Avellaneda and Stoikov model the mid-price using arithmetic Brownian motion:

$$
dS_t=\sigma dW_t
$$

Where:

- $S_t$ is the mid-price
- $\sigma$ is the absolute price volatility per square root of time
- $W_t$ is standard Brownian motion

Brownian motion is a continuous-time stochastic process with three important properties:

1. It starts at zero.
2. Its increments over non-overlapping intervals are independent.
3. An increment over an interval of length $\Delta t$ follows a normal distribution:

$$
dW_t = W_{t+\Delta t} - W_t \sim \mathcal{N}(0,\Delta t)
$$

Consequently, the price change over a short interval is normally distributed:

$$
dS_t = S_{t+\Delta t} - S_t \sim \mathcal{N}(0,\sigma^2\Delta t)
$$

This means that the expected price change is zero, while the variance of the price change increases linearly with time.

The market maker does not know where the price will move next. Even if the expected price change is zero, the realised price can move significantly in either direction. This creates inventory risk: an asset purchased at the bid may subsequently lose value before the market maker can sell it.

### 1.3 Geometric Brownian Motion

We will use geometric Brownian motion (GBM), rather than reproducing the arithmetic Brownian motion specification in the original paper (Avellaneda & Stoikov, 2008).

Justification can be found under Entry 1 of the Decision Rationale Log.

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

This removes directional price appreciation or depreciation as a systematic source of profitability. It allows us to focus on the market-making strategies themselves and the comparative effects of inventory and volatility. More on this under Entry 2 of the Decision Rationale Log.

GBM has several useful properties:

- Prices remain strictly positive
- Price changes are proportional to the current price
- Percentage returns are normally distributed over fixed intervals
- Its discrete-time evolution can be simulated exactly under constant parameters

The solution to the GBM stochastic differential equation is:

$$
S_t=S_0\exp\left[
\left(\mu-\frac{\sigma^2}{2}\right)t+
\sigma W_t
\right]
$$

Therefore, the exact discrete-time update is:

$$
S_{t+\Delta t} =
S_t\exp\left[
\left(\mu-\frac{\sigma^2}{2}\right)\Delta t
+
\sigma\sqrt{\Delta t}Z_t
\right]
$$

where:

$$
Z_t\sim\mathcal N(0,1)
$$

This equation is particularly convenient because we can generate a random normal variable at each time step and calculate the next price directly.

The correction term $-\frac{\sigma^2}{2}$ appears because of the mathematics of stochastic calculus (Itô's lemma). It ensures that the expected price growth rate is $\mu$, rather than being inadvertently increased by the volatility term.

For a more detailed treatment of GBM, see the supplementary mathematical finance reference.

### 1.4 Time Discretisation

This is an important implementation detail.

Our volatility parameter is annualised, but the simulation represents one trading day.

Assume:

- 252 trading days per year.
- 1,000 time steps per trading day.

Then the time increment, expressed in years, is:

$$
\Delta t_{\text{year}}=\frac{1}{252\times1000}
$$

For example, if:

$$
\sigma = 0.20
$$

the volatility is 20% per year.

The corresponding price update is:

$$
S_{t+1}=S_t
\exp\left[
-\frac{0.20^2}{2}\Delta t_{\text{year}}
+
0.20\sqrt{\Delta t_{\text{year}}}Z_t
\right]
$$

**Do not substitute** $1/1000$ **directly for** $\Delta t$ **in the GBM equation when using annualised volatility.** That would incorrectly treat each trading day as a full year.

### 1.5 Python Implementation

File: `src/market.py`

We will implement:

```python
import numpy as np

trading_days = 252
steps_per_day = 1000
simulation_days = 1
seed = 42

# Set initial conditions (annual values)
initial_price = 100
volatility = 0.20

# Drift is kept at 0 for simplicity and to isolate the effects of features
# from each strategy. Keeping it at non-zero would complicate analysis but
# is a viable and valuable extension.
drift = 0

dt = 1/(steps_per_day * simulation_days)
n_steps = steps_per_day + 1
rng = np.random.default_rng(seed)

def generate_price_path(
    initial_price=initial_price,
    volatility=volatility,
    drift=drift,
    dt=dt,
    n_steps=n_steps,
    rng=rng):

    z = rng.normal(size=n_steps)
    exponent = ((drift - 0.5 * volatility**2) * dt + volatility * np.sqrt(dt) * z)

    prices = np.empty(n_steps + 1)
    prices[0] = initial_price
    for i in range(n_steps):
        prices[i + 1] = prices[i] * np.exp(exponent[i])
    return prices

final_prices = generate_price_path()
print(final_prices)
```

The `rng` argument is a NumPy random-number generator. Passing it into the function allows us to control randomness and reproduce experiments. The seed used to produce the generator is preserved so as to repeat specific price paths for simulations.

The number of steps is kept at $1000$, producing $1000$ $\Delta t$ and $Z_t$ values and $1001$ $S_t$ values (including initial price $S_0$).

Outcomes:

The function should return an array of 1,001 prices:

- The first element is the initial price.
- Each subsequent element is the price after one time step.

A sanity check tests that:

1. The initial price is exactly 100
2. All generated prices are positive
3. The array contains 1,001 observations
4. The same seed produces the same path
5. Different seeds produce different paths

This test has been confirmed in VS Code.

We use GBM to generate a positive, stochastic mid-price trajectory. This provides the external market environment in which our market maker operates.

**Implementation output:** `generate_price_path()` in `market.py`.

---

## 2. Order-Arrival Process

### 2.1 The Need for an Order-Arrival Model

A market maker places two quotes:

- A bid, at which it is willing to buy
- An ask, at which it is willing to sell

However, simply posting these quotes does not guarantee a transaction.

A transaction occurs only when an external market participant is willing to trade against one of the market maker's quotes.

For example:

- An external seller accepts the market maker's bid
- An external buyer accepts the market maker's ask

We therefore need a mathematical model describing when these external orders arrive.

Avellaneda and Stoikov use Poisson processes to model the arrival of market orders.

There are certain limitations associated with this approach that are mentioned under Decision Rationale Log Entry 003.

### 2.2 The Poisson Process

A Poisson process is a stochastic (random) process that models the number of events occurring within a given time interval.

Let $N(t)$ represent the number of events that have occurred by time $t$.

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
\lambda=10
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

These assumptions make Poisson processes mathematically convenient. They also simplify the computational model substantially.

For a more detailed treatment of Poisson processes and their assumptions, see the stochastic processes reference.

### 2.3 Bid-Side and Ask-Side Order Arrivals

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
\lambda_b \qquad \lambda_a
$$

These are distinct because the market maker's bid and ask quotes can have different distances from the mid-price.

For example, if the market maker is quoting:

$$
b_t=99.90 \qquad a_t=100.10
$$

with a mid-price of $S_t = 100$, both quotes are 0.10 away from the mid-price.

However, if the market maker adjusts its quotes because of its inventory, the distances may no longer be equal.

### 2.4 Quote-Dependent Arrival Intensity

One of the central assumptions in Avellaneda–Stoikov is that the likelihood of an order executing depends on how far the market maker's quote is from the mid-price.

They use an exponential intensity function:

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

The exponential function provides a convenient way to model declining execution intensity as a quote becomes less competitive. Quoting an extremely low bid price relative to the mid-price will be severely uncompetitive and the intensity of arrivals will be low. Similarly, quoting an extremely high ask price will also cause the intensity of arrivals to be very low. Both situations have large $\delta$ terms that bring $\lambda$ to zero quickly.

Suppose:

$$
A=10 \qquad k=5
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

***This produces the central trade-off in market making:***

- Narrower spreads increase execution frequency but reduce the profit earned per trade.
- Wider spreads increase the potential profit per execution but reduce the likelihood of trading.

The exponential relationship is a modelling assumption, not a universal law of financial markets. It is useful because it is positive, smooth and mathematically tractable.

The same functional form is used in the original Avellaneda–Stoikov model and is therefore justified for use here (Avellaneda & Stoikov, 2008).

### 2.5 Python Implementation

File: `src/market.py`

```python
## Intensity of executed trades is dependent on the following variables
## Baseline Intensity A (arrivals per day)
## Sensitivity k (price^-1)
## Distance from mid-price delta (price)

def calculate_intensity(
    baseline_intensity,
    sensitivity,
    delta
):
    return baseline_intensity * np.exp(-sensitivity * delta)

## Parameter values can be adjusted below

A = 10
k = 5
lambda_ask = np.empty(n_steps)
lambda_bid = np.empty(n_steps)

bid_prices = []
ask_prices = []

for i in range(1000):
    mid_price = final_prices[i]
    bid_price = mid_price - 0.10
    ask_price = mid_price + 0.10

    bid_prices.append(bid_price)
    ask_prices.append(ask_price)

    delta_bid = mid_price - bid_price
    delta_ask = ask_price - mid_price

    lambda_bid[i] = calculate_intensity(A, k, delta_bid)
    lambda_ask[i] = calculate_intensity(A, k, delta_ask)

## lambda_bid and lambda_ask are arrays here even though they
## have constant values when the spread is constant.
```

Units are an important point for the parameter register.

If:

- $A$ is measured in arrivals per trading day,
- $\delta$ is measured in price units,

then:

$$
[k]=\text{price}^{-1}
$$

The exponential argument $k\delta$ must be dimensionless.

**Time units must also be consistent:** if $A$ is per trading day, use time intervals measured in trading days when converting intensity into arrival probabilities. Do not combine a per-day intensity directly with a time step measured in years.

For the 1,000-step trading day:

$$
\Delta t_{\text{day}}=\frac{1}{1000}
$$

This differs from the year-based time increment used for GBM.

***Key takeaway — Section 2***

We use separate Poisson arrival processes for external sellers and buyers. Their intensities depend on the distances of our bid and ask quotes from the mid-price.

**Implementation output:** `calculate_intensity()` in `market.py`.

---

## 3. Execution Probability

### 3.1 Probability from Arrival Intensity

The previous section tells us the expected frequency of external orders reaching our quotes.

We now need to convert that arrival intensity into a probability that an execution occurs during a particular time step.

For a Poisson process:

$$
P(N(\Delta t)=0)=e^{-\lambda\Delta t}
$$

This is found by substituting $n = 0$ into:

$$
P(N=n)=
\frac{(\lambda\Delta t)^n e^{-\lambda\Delta t}}{n!}
$$

This is the probability that no arrivals occur during the interval.

Therefore, the probability of at least one arrival is:

$$
P(N(\Delta t)\geq1)=
1-P(N(\Delta t)=0)
$$

Hence:

$$
p=1-e^{-\lambda\Delta t}
$$

For the two sides of our market maker:

$$
p_b=1-e^{-\lambda_b\Delta t_{\text{day}}}
$$

$$
p_a=1-e^{-\lambda_a\Delta t_{\text{day}}}
$$

These are the probabilities of at least one arrival on each side, bid side and ask side, during the time step.

### 3.2 Insufficiency of $\lambda\Delta t$

For sufficiently small intervals:

$$
e^{-\lambda\Delta t}
\approx1-\lambda\Delta t
$$

Therefore:

$$
p\approx\lambda\Delta t
$$

This approximation is commonly used for very small time intervals.

However, the exact expression:

$$
p=1-e^{-\lambda\Delta t}
$$

is straightforward to implement and guarantees that the probability lies between zero and one.

### 3.3 Bernoulli Approximation

A Poisson process can generate zero, one or several arrivals within a time interval.

However, for our first version, we will simplify this by allowing at most one execution on each side per time step.

This is a technical limitation to the model. The probability of two arrivals within the same infinitesimal time interval is much smaller than that of one arrival, and so can be considered negligible for sufficiently small time steps.

We therefore model execution as a Bernoulli random variable:

$$
X_b\sim\text{Bernoulli}(p_b)
$$

$$
X_a\sim\text{Bernoulli}(p_a)
$$

A Bernoulli random variable can take only two values:

$$
X=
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

A uniformly distributed random number is equally likely to lie anywhere between zero and one.

Consequently, the probability that it falls below $p_b$ is exactly $p_b$.

For example, if:

$$
p_b=0.006
$$

then approximately 0.6% of independently generated uniform random numbers will fall below this threshold.

Over a large number of time steps, the observed execution frequency should approach the theoretical probability.

### 3.4 Python Implementation

```python
## Modelling Execution Probabilities based on intensity
## of executed trades from above.

dt_day = 1/1000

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
    # where the probabilities are given by p_bid and p_ask
    bid_executed = rng.random() < p_bid
    ask_executed = rng.random() < p_ask

    return bid_executed, ask_executed

bid_executions = []
ask_executions = []
```

The function returns Boolean values.

For example:

```python
(True, False)
```

means that the bid was executed, but the ask was not.

A modelling limitation to record:

The approximation permits at most one fill on each side per time step. It can also permit both sides to execute during the same time step.

This is acceptable for our simplified model, but it is not a complete simulation of a continuous-time limit order book.

If both executions occur, process them in a clearly defined manner and apply the inventory constraints after each transaction. For an improved version, we could randomise the ordering of simultaneous events.

### 3.5 Reproducibility and Random-Number Management

One important computational consideration is that the random events must be reproducible.

Hence, we use:

```python
rng = np.random.default_rng(seed)
```

However, eventually we will need separate random streams for:

- Price movements
- Bid-side execution events
- Ask-side execution events

This will make comparisons between strategies much cleaner.

For example, if all strategies experience the same underlying price path and the same underlying uniform random draws, differences in outcomes will be more attributable to the quoting strategies rather than entirely different random market conditions.

**Key takeaway — Section 3**

We convert Poisson arrival intensities into per-step execution probabilities, then use Bernoulli trials to determine whether trades occur.

**Implementation output:** `generate_execution_events()` in `market.py`.

---

## 4. Cash and Inventory Accounting

### 4.1 The Need for Accounting

The market maker earns money by buying and selling assets, but its profitability cannot be measured simply by looking at the cash balance.

Suppose the market maker buys one unit at 99.90.

Its cash decreases by 99.90, but it now owns an asset worth approximately 100.

Although its cash balance has fallen, it has not necessarily lost money.

We must therefore account for both:

- Cash held by the market maker
- The market value of its inventory

### 4.2 Portfolio State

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
W_0=C_0+q_0S_0=10,000
$$

### 4.3 Accounting for Bid Executions

When an external seller accepts our bid, the market maker purchases one unit.

Therefore:

$$
q_{t+1}=q_t+1
$$

$$
C_{t+1}=C_t-b_t
$$

The market maker's cash decreases because it pays the bid price, while inventory increases because it receives the asset.

### 4.4 Accounting for Ask Executions

When an external buyer accepts our ask, the market maker sells one unit.

Therefore:

$$
q_{t+1}=q_t-1
$$

$$
C_{t+1}=C_t+a_t
$$

Cash increases because the market maker receives payment, while inventory decreases because it gives up the asset.

### 4.5 Mark-to-Market Wealth

The total wealth of the market maker is:

$$
W_t=C_t+q_tS_t
$$

This is called mark-to-market valuation because inventory is valued at the current market price.

Profit and loss is:

$$
PnL_t=W_t-W_0
$$

This is the most important accounting equation in the project.

*Worked example:*

Suppose:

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

The market maker has gained 0.20 in mark-to-market wealth.

This example demonstrates why inventory must be included in the accounting.

### 4.6 Inventory Constraints

In reality, market makers have capital constraints and risk limits. They cannot accumulate unlimited inventory.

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

If the market maker is already holding 10 units, it cannot accept another bid execution.

If it is holding -10 units, it cannot accept another ask execution.

This creates a simple risk-control mechanism.

The inventory constraint must be enforced at the execution stage, not merely checked after the entire simulation.

### 4.7 Python Implementation

File: `src/simulation.py`

A simplified execution update might look like:

```python
inventory = 0
cash = 10000

def inventory_update(
    inventory,
    cash,
    bid_price,
    ask_price,
    bid_executed,
    ask_executed
):
    if bid_executed:
        inventory += 1
        cash -= bid_price

    if ask_executed:
        inventory -= 1
        cash += ask_price

    return inventory, cash

wealth = cash + inventory * mid_price
PnL = wealth - 10000

rng = np.random.default_rng(seed)

PnL_history = []
inventory_history = []
wealth_history = []

for i in range(1000):

    bid_executed, ask_executed = generate_execution_events(
        lambda_bid[i], lambda_ask[i], dt_day, rng
    )

    bid_executions.append(bid_executed)
    ask_executions.append(ask_executed)

    inventory, cash = inventory_update(
        inventory, cash, bid_prices[i], ask_prices[i],
        bid_executions[i], ask_executions[i]
    )

    wealth = cash + inventory * final_prices[i]
    PnL = wealth - 10000

    wealth_history.append(wealth)
    PnL_history.append(PnL)
    inventory_history.append(inventory)
```

For the final implementation, ensure that simultaneous bid and ask events are handled consistently. This example applies the bid event before the ask event.

### 4.8 A Subtle Distinction: Realised and Unrealised PnL

It is crucial to note the two forms of PnL:

- **Realised PnL:** gains or losses from completed transactions, after accounting for the purchase and sale prices
- **Unrealised PnL:** the change in value of inventory that has not yet been sold

This is useful because a market maker can appear profitable from completed transactions while holding inventory that has lost considerable market value.

Our mark-to-market PnL combines both.

**Key takeaway — Section 4**

Cash and inventory must be tracked simultaneously. Portfolio wealth is the sum of cash and the market value of inventory, and PnL is measured relative to initial wealth.

**Implementation output:** `process_execution()` and portfolio valuation in `simulation.py`.

---

## 5. Fixed-Spread Market-Making Strategy

### 5.1 Overview of Market-Making Strategies

A market-making strategy is a rule that determines the prices at which a market maker is willing to buy and sell an asset.

The market maker attempts to earn the bid–ask spread by purchasing from sellers at its bid and selling to buyers at its ask.

For example:

$$
S_t=100
$$

$$
b_t=99.90,\qquad a_t=100.10
$$

The market maker is quoting a total spread of:

$$
a_t-b_t=0.20
$$

If it buys one unit at 99.90 and subsequently sells one unit at 100.10, it earns:

$$
100.10-99.90=0.20
$$

This is the gross trading gain before any fees or other costs.

However, the market maker cannot assume that it will always complete both sides of a transaction. It may buy an asset and be unable to sell it immediately, leaving it exposed to price movements.

### 5.2 Mathematical Formulation

The first strategy is the simplest possible market-making algorithm: a fixed-spread strategy.

It quotes a constant distance $h_0$ from the current mid-price:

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

### 5.3 Fixed-Spread as a Baseline Strategy

This strategy is designed to capture the bid–ask spread.

The market maker buys at a price below the mid-price and sells at a price above the mid-price.

If it can consistently execute both sides and the mid-price does not move adversely between transactions, it can earn the difference between its purchase and sale prices.

However, there are two significant risks.

***First: inventory accumulation.***

If external sellers repeatedly hit the bid, the market maker accumulates positive inventory.

***Second: adverse price movements.***

Suppose the market maker buys at 99.90, but the mid-price subsequently falls to 99.50. Its inventory is now worth less than the amount paid.

The market maker can therefore lose money despite having quoted a positive spread.

This is precisely why inventory management is important in market-making models.

### 5.4 Python Implementation

File: `src/strategies.py`

```python
## Strategy 1: Fixed-Spread

parameters = {
    "base_half_spread": 0.10,
    "baseline_volatility": 0.20,
    "volatility_sensitivity": 0.50,
    "inventory_sensitivity": 0.02,
    "minimum_half_spread": 0.02
}

## Note that while the strategy includes inventory
## and volatility, it does not account for either
## as it is the baseline strategy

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
```

Notice that inventory and volatility are accepted as arguments but ignored.

This is intentional. All strategies should eventually use the same interface, even if some strategies do not need every input.

### 5.5 Investigations

The fixed-spread strategy serves as our benchmark for the investigations.

We will investigate:

- How much PnL does it generate on average?
- How variable are its outcomes?
- How much inventory does it accumulate?
- How does its performance change when volatility increases?
- How frequently does it execute trades?

The results will provide a reference point against which the more sophisticated strategies can be evaluated.

**Key takeaway — Section 5**

The fixed-spread strategy provides a simple benchmark by quoting symmetrically around the mid-price, without responding to inventory or volatility.

**Implementation output:** `fixed_spread_strategy()` in `strategies.py`.

---

## 6. Inventory-Aware Market-Making Strategy

### 6.1 Importance of Inventory

A market maker does not simply want to maximise the number of transactions or the spread earned per transaction. It also needs to control the amount of inventory it holds.

This necessity can be evidenced by examining two situations:

***Situation A: Positive Inventory***

The market maker owns 8 units of the asset.

It is exposed to the risk of the price falling. It would therefore prefer to sell some of its inventory and avoid purchasing additional units.

***Situation B: Negative Inventory***

The market maker has sold more units than it owns, leaving it short 8 units.

It is exposed to the risk of the price rising. It would therefore prefer to buy units back and reduce its short position.

A fixed-spread strategy does not distinguish between these situations.

An inventory-aware strategy does.

### 6.2 Reservation Price

Avellaneda and Stoikov introduce the concept of a reservation price.

The reservation price is the market maker's personal valuation of the asset, taking its inventory risk into account.

In Avellaneda and Stoikov's model, the reservation price is:

$$
r(S, q, t)=S_t-q_t\gamma\sigma^2(T-t)
$$

where:

- $S_t$ is the market mid-price.
- $q_t$ is the market maker's inventory.
- $\gamma$ represents the market maker's risk aversion.
- $\sigma$ is the price volatility parameter.
- $T-t$ is the remaining time until the trading horizon.

This is one of the most important results from their paper.

A crucial property of this reservation price is that it moves.

Consider the term:

$$
-q_t\gamma\sigma^2(T-t)
$$

If inventory is positive:

$$
q_t>0
$$

then:

$$
r_t<S_t
$$

The reservation price moves below the market mid-price.

The market maker is effectively valuing the asset less highly because it already owns a substantial quantity.

Conversely, if inventory is negative:

$$
q_t<0
$$

then:

$$
r_t>S_t
$$

The market maker values the asset more highly because it wants to reduce its short position.

This is an intuitive mechanism for inventory management.

### 6.3 Importance of Volatility and Time

The reservation price adjustment depends on three factors:

**Inventory** $q_t$: greater inventory creates greater exposure to adverse price movements.

**Risk aversion** $\gamma$: a more risk-averse market maker places greater importance on reducing inventory.

**Volatility** $\sigma^2$: higher volatility increases the uncertainty surrounding the future value of inventory.

The remaining time $T-t$ also matters. In the original model, inventory risk is more important when there is more time for adverse price movements to occur before the trading horizon.

As the terminal time $T$ approaches, this particular inventory-risk adjustment decreases.

This equation is derived from the market maker's exponential utility optimisation problem, rather than being merely an arbitrary adjustment rule. The exponential utility specification provides a mathematically tractable representation of risk aversion, although its theoretical justification and implications warrant further investigation (Avellaneda & Stoikov, 2008).

### 6.4 Simplification in this Project

We will not reproduce the full optimal-control derivation from Avellaneda–Stoikov.

Instead, we will implement a simplified inventory adjustment:

$$
r_t=S_t-\eta q_t
$$

where $\eta$ is an inventory sensitivity parameter.

This is a deliberately simplified heuristic inspired by the reservation-price concept.

It retains the essential behaviour:

- Positive inventory shifts the reservation price down
- Negative inventory shifts it up
- A larger $\eta$ produces a stronger inventory response.

The parameter $\eta$ absorbs the effects of risk preference and other scaling factors into one adjustable coefficient.

Importantly, it is not numerically identical to $\gamma\sigma^2(T-t)$ in the original model. This decision has been logged under Entry 004 of the Decision Rationale Log.

### 6.5 Deriving Bid and Ask Quotes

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

***Worked example***

Suppose:

$$
S_t=100,\quad q_t=5,\quad \eta=0.02,\quad h_0=0.10
$$

Then:

$$
r_t=100-(0.02)(5)=99.90
$$

Therefore:

$$
b_t=99.80
$$

$$
a_t=100.00
$$

Compare this with the fixed-spread strategy:

$$
b_t=99.90,\qquad a_t=100.10
$$

Both quotes have shifted down by 0.10.

The market maker is now:

- Less willing to buy additional inventory, because its bid is lower
- More willing to sell its existing inventory, because its ask is lower

This is exactly the intended behaviour.

If inventory were instead $-5$, the reservation price would shift upwards to 100.10, encouraging the market maker to buy back units.

### 6.6 Python Implementation

File: `src/strategies.py`

```python
## Strategy 2: Inventory-Aware

parameters = {
    "base_half_spread": 0.10,
    "baseline_volatility": 0.20,
    "volatility_sensitivity": 0.50,
    "inventory_sensitivity": 0.02,
    "minimum_half_spread": 0.02
}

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
```

### 6.7 Investigations

The main experimental variable is:

$$
\eta
$$

We will test:

$$
\eta\in\{0,\ 0.01,\ 0.02,\ 0.05\}
$$

We want to investigate whether increasing inventory sensitivity:

- Reduces maximum inventory
- Reduces the frequency of inventory-limit breaches or attempted breaches
- Changes execution frequency
- Changes mean PnL
- Reduces the probability of large losses

We should not assume that increasing $\eta$ always improves performance.

A very large inventory penalty could shift quotes so far away from the mid-price that the market maker rarely trades.

The strategy might have low inventory risk but also very little trading activity.

That trade-off is one of the aspects of this project with the richest scope for analysis.

**Key takeaway — Section 6**

The inventory-aware strategy adjusts its reservation price according to current inventory, encouraging the market maker to reduce positions that expose it to excessive risk.

**Implementation output:** `inventory_aware_strategy()` in `strategies.py`.

---

## 7. Volatility-Aware Market-Making Strategy

### 7.1 Importance of Volatility

Volatility measures the magnitude of uncertainty surrounding price movements.

A market maker operating in a low-volatility environment faces relatively smaller expected price fluctuations. In a high-volatility environment, however, the mid-price can move significantly between the time a quote is submitted and the time it is executed. This creates a greater risk of adverse selection.

For example:

Suppose the market maker posts an ask at 100.10 while the mid-price is 100.

If the market price rapidly rises to 100.50, a buyer who purchases at 100.10 has effectively bought below the new market value.

The market maker has sold too cheaply.

This illustrates why a market maker may want to widen its spread when volatility increases.

### 7.2 Relationship between Volatility and Quoting

The original Avellaneda–Stoikov model incorporates volatility into the reservation-price and optimal-spread calculations. In their framework, volatility affects the inventory-risk component of the reservation price:

$$
r_t=S_t-q_t\gamma\sigma^2(T-t)
$$

The optimal total spread also contains a volatility-dependent component:

$$
\text{Spread} =
\gamma\sigma^2(T-t)
+
\frac{2}{\gamma}
\ln\left(1+\frac{\gamma}{k}\right)
$$

under the paper's notation and model assumptions.

The first term reflects inventory risk over the remaining horizon.

The second term reflects the relationship between risk aversion $\gamma$ and the sensitivity of order arrivals to quote distance $k$.

The full derivation is more involved than the simplified quoting rule we will implement. The original paper derives these quotes from an optimisation problem involving expected utility and execution intensities. This can potentially be explored further in later versions of this project.

### 7.3 Simplification in this Project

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

### 7.4 Worked Example

Suppose:

$$
h_0=0.10,\quad \sigma_0 = 0.20,\quad \sigma_t = 0.40,\quad \beta= 0.5
$$

Then:

$$
h_t=0.10\left[
1+0.5\left(\frac{0.40}{0.20}-1\right)
\right]
$$

$$
h_t=0.10(1+0.5)=0.15
$$

The half-spread increases from 0.10 to 0.15.

If the reservation price is 100:

$$
b_t=99.85
$$

$$
a_t=100.15
$$

The total spread has widened from 0.20 to 0.30.

This means the market maker is demanding greater compensation for providing liquidity in a more volatile environment.

### 7.5 Python Implementation

File: `src/strategies.py`

```python
## Strategy 3: Volatility-Sensitive

parameters = {
    "base_half_spread": 0.10,
    "baseline_volatility": 0.20,
    "volatility_sensitivity": 0.50,
    "inventory_sensitivity": 0.02,
    "minimum_half_spread": 0.02
}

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
    h = h_0 * (1 + parameters["volatility_sensitivity"]*(volatility_ratio - 1))

    h = max(h, parameters["minimum_half_spread"])

    bid = reservation_price - h
    ask = reservation_price + h

    return bid, ask
```

The minimum half-spread is a safeguard against an invalid or excessively narrow quote.

### 7.6 Assumption: Observable Volatility

For our first implementation, we will provide the simulator with the volatility regime as an input.

For example:

- Low-volatility environment: 10%
- Baseline environment: 20%
- High-volatility environment: 40%

This is an idealisation.

A real market maker does not know the future volatility regime. It must estimate volatility from past and current market observations.

A possible future extension would be to estimate rolling realised volatility from recent price returns:

$$
r_t=\ln\left(\frac{S_t}{S_{t-1}}\right)
$$

and calculate:

$$
\hat{\sigma} =
\sqrt{
\frac{1}{m-1}
\sum_{i=1}^{m}
(r_i-\bar r)^2
}
$$

where:

- $\hat{\sigma}$ is the estimated volatility
- $m$ is the number of observations in the estimation window
- $r_i$ is the individual return observation
- $\bar{r}$ is the mean return across observations

This estimate would be calculated over a rolling window, with appropriate scaling for the time interval and annualisation. This is logged as a potential extension for later versions of this project.

### 7.7 Investigations

We will compare the volatility-aware strategy with the other two strategies under:

$$
\sigma\in\{0.10,\ 0.20,\ 0.40\}
$$

We will examine:

- Whether the volatility-aware strategy reduces losses during volatile conditions
- Whether it reduces execution frequency
- Whether the wider spread improves average PnL per execution
- Whether it reduces drawdown (amount lost from previous peak)
- Whether it performs poorly in low-volatility environments because it quotes too conservatively

The key question is not simply whether volatility-aware quoting makes more money; it is whether the strategy manages the trade-off between execution frequency, profitability and risk more effectively.

**Key takeaway — Section 7**

The volatility-aware strategy adjusts its spread by adding a sensitivity to the volatility regime to the existing inventory-aware quoting mechanism.

**Implementation output:** `volatility_sensitive_strategy()` in `strategies.py`.

---

## 8. Performance Metrics

### 8.1 Overview of Performance Metrics

After implementing the three strategies, we need a systematic way to compare their performance.

A strategy that generates the highest average PnL is not necessarily the best strategy.

For example:

- Strategy A might generate high average PnL but experience occasional catastrophic losses
- Strategy B might generate lower average PnL but have much more consistent outcomes
- Strategy C might generate relatively little PnL but maintain very low inventory exposure

Consequently, we need to evaluate several dimensions:

1. Profitability
2. Risk and variability
3. Inventory exposure
4. Trading activity
5. Robustness under different market conditions

We will calculate these metrics for each individual simulation and then analyse their distributions across hundreds of Monte Carlo runs.

### 8.2 Monte Carlo Simulation

Before defining the metrics, it is important to understand how we will generate our experimental results.

A Monte Carlo simulation repeatedly runs a mathematical model using different random inputs.

In our project, each simulation will involve:

1. Generating a stochastic price trajectory
2. Generating random external order arrivals
3. Running a market-making strategy
4. Recording cash, inventory and wealth
5. Calculating the final performance metrics

We repeat this process for many independent random seeds.

For example, with 500 simulations:

$$
PnL_1,PnL_2,\ldots,PnL_{500}
$$

represent 500 possible outcomes for the same strategy under the same parameter configuration.

This allows us to investigate not just what happens in one particular market path, but how the strategy performs across a distribution of possible market conditions.

### 8.3 Mean Final PnL

The simplest performance measure is the average final PnL.

For $N$ simulations:

$$
\overline{PnL} =
\frac{1}{N}
\sum_{i=1}^{N}PnL_i
$$

This measures the average profitability of the strategy across the simulations.

For example, if the mean final PnL is 15, the strategy generates an average profit of 15 monetary units per simulated trading day, under the assumptions and parameters used.

We should be careful not to interpret a positive mean as evidence that the strategy is consistently profitable.

It could be driven by a small number of unusually profitable outcomes.

**Python implementation:**

```python
mean_PnL = np.mean(final_PnL)
```

### 8.4 PnL Standard Deviation

The standard deviation measures the variability of the final PnL outcomes.

$$
s_{PnL} =
\sqrt{
\frac{1}{N-1}
\sum_{i=1}^{N}
(PnL_i-\overline{PnL})^2
}
$$

A larger standard deviation indicates that the strategy's profitability varies more substantially across simulations.

For example:

- Strategy A: mean PnL = 15, standard deviation = 30.
- Strategy B: mean PnL = 12, standard deviation = 8.

Strategy A has greater average profitability, but its outcomes are much less consistent.

This is why it is important to examine profitability and variability together.

**Python implementation:**

```python
PnL_std = np.std(final_PnL, ddof=1)
```

The `ddof=1` argument applies the sample standard deviation correction.

### 8.5 Probability of Loss

We also want to know how frequently the strategy loses money.

Define:

$$
P(PnL<0)
\approx
\frac{
\text{Number of simulations with negative PnL}
}{N}
$$

For example, if 75 out of 500 simulations generate negative PnL:

$$
P(PnL<0)=\frac{75}{500}=0.15
$$

The estimated probability of loss is 15%.

This is a useful measure because it tells us how frequently the strategy produces an unprofitable outcome, regardless of its average PnL.

**Python implementation:**

```python
probability_of_loss = np.mean(final_PnL < 0)
```

### 8.6 Maximum Inventory

Inventory is one of the central sources of risk in market making.

For each simulation, record the largest absolute inventory position:

$$
\boxed{
q_{\max,\text{observed}} =
\max_t |q_t|
}
$$

For example, if the inventory trajectory reaches +7 and -9, the maximum absolute inventory is 9.

This allows us to compare how effectively the strategies control inventory accumulation.

We should also calculate the average of this metric across simulations.

**Python implementation:**

```python
max_inventory = np.max(np.abs(inventory_history))
```

Note that this is different from the imposed inventory limit of ±10. The imposed limit is a constraint; the observed maximum inventory tells us how much of that capacity the strategy actually uses.

### 8.7 Execution Frequency

A market maker needs to trade to generate revenue.

A strategy that rarely executes might have low inventory exposure, but it may also fail to capture meaningful trading opportunities.

We therefore record:

$$
N_{\text{trades}} =
N_{\text{bid executions}}+N_{\text{ask executions}}
$$

This allows us to compare the trading activity of the strategies.

We can also calculate the mean PnL per execution as a supplementary descriptive statistic:

$$
\text{PnL per execution} =
\frac{\text{Final PnL}}{N_{\text{trades}}}
$$

However, this is not a pure measure of execution profitability because final PnL includes changes in the value of any remaining inventory. Exploring this would require separating cash flow from total wealth when computing PnL, which can be explored in later versions.

### 8.8 Maximum Drawdown

Maximum drawdown measures the largest decline in portfolio wealth from a previous peak.

First, define the running maximum wealth:

$$
W_t^{\max}=\max_{u\leq t}W_u
$$

Then calculate the drawdown:

$$
DD_t=
\frac{W_t-W_t^{\max}}{W_t^{\max}}
$$

The maximum magnitude of drawdown is:

$$
MDD=\max_t |DD_t|
$$

For example, suppose portfolio wealth reaches 10,200 and subsequently falls to 9,900.

Then:

$$
DD=\frac{9,900-10,200}{10,200}
$$

$$
DD\approx-0.0294
$$

The drawdown is approximately -2.94%.

Maximum drawdown is useful because it captures the severity of adverse movements experienced during the simulation, rather than looking only at the final outcome.

**Python implementation:**

```python
# Maximum Drawdown

running_max = np.maximum.accumulate(wealth_history)
# takes the running maximum of the wealth history

drawdowns = (wealth_history - running_max) / running_max
max_drawdown = np.max(drawdowns)
```

Since we initialise the portfolio with positive cash of 10,000, the denominator (running maximum wealth) is always positive.

### 8.9 Confidence Intervals for Mean PnL

The mean PnL calculated from 500 simulations is an estimate of the strategy's expected performance under our model. We can quantify the uncertainty surrounding this estimate using a confidence interval.

The approximate 95% confidence interval is:

$$
CI =
\overline{PnL}
\pm
1.96\left(\frac{s_{PnL}}{\sqrt N}\right)
$$

where:

- $\overline{PnL}$ is the sample mean
- $s_{PnL}$ is the sample standard deviation
- $N$ is the number of simulations

The standard error is:

$$
SE=\frac{s_{PnL}}{\sqrt N}
$$

A larger number of simulations generally reduces the uncertainty of the estimated mean.

The normal approximation is appropriate when the sample size is sufficiently large and the independent simulation outcomes are well behaved. For strongly skewed distributions, we can consider bootstrap confidence intervals as a later extension.

### 8.10 Comparing Strategies with Paired Differences

An additional improvement is to compare strategies under matched random market conditions.

Suppose Strategy A and Strategy B are both tested using the same underlying price path and common random-number inputs.

For each matched simulation:

$$
D_i=PnL_{A,i}-PnL_{B,i}
$$

We can then calculate:

$$
\overline D=\frac{1}{N}\sum_{i=1}^{N}D_i
$$

The confidence interval for the average difference is:

$$
CI =
\overline D
\pm
1.96\frac{s_D}{\sqrt N}
$$

This is particularly useful because it isolates the difference between the strategies more effectively than comparing two completely independent collections of simulations. The execution probabilities may differ between strategies, but we can still use the same uniform random draws and compare each draw with the strategy-specific probability.

### 8.11 Python Implementation

File: `src/metrics.py`

We use a function that calculates the metrics for one simulation:

```python
## Function to calculate performance metrics for a given strategy

def calculate_performance_metrics(
    PnL_history,
    inventory_history,
    bid_executions,
    ask_executions,
    wealth_history,
    steps_per_day,
    simulation_days
):
    # Final PnL
    final_PnL = PnL_history[-1]

    # Maximum Inventory
    max_inventory = np.max(np.abs(inventory_history))

    # Execution Frequency
    total_executions = np.sum(bid_executions) + np.sum(ask_executions)
    execution_frequency = total_executions / (steps_per_day * simulation_days)

    # Maximum Drawdown
    running_max = np.maximum.accumulate(wealth_history)
    drawdowns = (wealth_history - running_max) / running_max
    max_drawdown = np.min(drawdowns)

    return {
        "final_PnL": final_PnL,
        "max_inventory": max_inventory,
        "execution_frequency": execution_frequency,
        "max_drawdown": max_drawdown
    }
```

We then aggregate these results across the Monte Carlo simulations.

For the final implementation, make sure the metrics function receives the complete PnL and wealth trajectories, not just their final values.

### 8.12 Sharpe Ratio

The Sharpe Ratio appears frequently in quantitative finance.

It is generally defined as:

$$
Sharpe=
\frac{E[R_p-R_f]}
{\sigma(R_p-R_f)}
$$

where $R_p$ is portfolio return and $R_f$ is the risk-free return.

However, our initial project generates one-day simulations with a particular portfolio accounting model. Calculating an annualised Sharpe ratio from the distribution of final PnL across independent simulations would not be equivalent to calculating the conventional Sharpe ratio from a time series of periodic portfolio returns.

We could introduce a Sharpe ratio later if we carefully define periodic returns and an appropriate annualisation method.

For now, mean PnL, PnL variability, probability of loss, maximum inventory and maximum drawdown provide a clearer set of performance measures.

**Key takeaway — Section 8**

We evaluate each strategy across many independent simulations using profitability, risk, inventory and trading-activity metrics. This allows us to assess performance more rigorously than relying on a single simulation or final PnL.

**Implementation output:** `metrics.py` and the Monte Carlo results aggregation in `experiments/run_experiments.py`.

---

## 9. Model Assumptions and Limitations

### 9.1 Differences from Avellaneda–Stoikov Model

| Feature | Avellaneda–Stoikov (2008) | Our project |
| --- | --- | --- |
| Price process | Arithmetic Brownian motion | Geometric Brownian motion |
| Price drift | Zero in the basic model | Zero in baseline |
| Arrival processes | Poisson processes | Poisson-based Bernoulli approximation |
| Execution intensity | Exponential in quote distance | Same functional form |
| Inventory adjustment | Derived from exponential utility optimisation | Simplified linear penalty |
| Spread | Derived optimal spread | Fixed or volatility-adjusted heuristic |
| Objective | Maximise expected utility | Compare profitability and risk empirically |
| Market structure | Limit-order-book market-making framework | Simplified simulated market |

### 9.2 Other Assumptions

Our initial model assumes:

- One market-making agent
- One asset
- No transaction fees or exchange rebates
- No bid–ask spread from other market participants
- No market impact from the executions
- No partial fills
- No queue priority or order-book depth
- Constant volatility within each experimental regime
- Independent buy-side and sell-side order-arrival processes
- No directional drift in the baseline market

These assumptions make the model computationally manageable, but they limit how closely its results can represent actual financial markets. In particular, the absence of transaction costs and market impact means that the absolute profitability figures should not be interpreted as realistic estimates of trading profits.

### 9.3 Parameter Register

| Parameter | Meaning | Baseline |
| --- | --- | --- |
| $S_0$ | Initial mid-price | 100 |
| $\mu$ | Annualised drift | 0 |
| $\sigma_0$ | Baseline annualised volatility | 0.20 |
| $T$ | Simulation duration | 1 trading day |
| $n$ | Number of time steps | 1,000 |
| $h_0$ | Baseline half-spread | 0.10 |
| $A$ | Baseline arrival intensity | 10/day |
| $k$ | Execution sensitivity | 5/price unit |
| $\eta$ | Inventory sensitivity | 0.02 |
| $\beta$ | Volatility sensitivity | 0.5 |
| $q_{\max}$ | Maximum absolute inventory | 10 |
| $C_0$ | Initial cash | 10,000 |
| $q_0$ | Initial inventory | 0 |
