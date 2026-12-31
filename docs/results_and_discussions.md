# Results & Discussions

## Stage 1: Baseline & Parameter Investigations

### Baseline Experiment Results 

Baseline Experiment Results (at Volatility = 20%)
<img width="889" height="590" alt="Boxplot_volatility_20" src="https://github.com/user-attachments/assets/f4792dd2-4917-4625-b39d-4d675a261a56" />


Baseline Experiment Results (at Volatility = 30%)
<img width="889" height="590" alt="Boxplot_volatility_30" src="https://github.com/user-attachments/assets/6dc0a371-7f25-4023-8a42-52a58311f27d" />

Above are the plotted box-plots for the baseline experiment at 20% and 30% volatility. The former contains identical results for strategy 2 and 3 given that the reference volatility ratio in the volatility-aware strategy cancels to zero since 20% is used as the baseline. 

The results show that at moderate volatility levels of 20%, inventory adjustment improves mean PnL (return) by 4.25% with confidence intervals and variability (risk) being reduced by 28%. Probability of loss falls by 14.8% and mean maximum drawdowns remain minimal (0.0003 - 0.0002 price units). 

At higher volatility levels of 30%, wherein the volatility-aware strategy three diverges from the inventory-aware strategy two, the latter two strategies show similar improvement to baseline results. The inventory-sensitive strategy improves mean PnL by 9.72% in this regime while the volatility-aware strategy goes further and outperforms the baseline by 23.5%, indicating a significant degree of improvement through the implemented strategies. Moreover, variability (risk) and confidence intervals are reduced by 28% and 31%, with probabilities of loss falling by 5 and 10 percentile points respectively. 

These results indicate that under baseline conditions, both inventory-aware and volatility-sensitive strategies outperform baseline fixed-spread approaches, with the third strategy being the most effective under highly volatile regimes. 

### Parameter Investigation: Volatility

Volatility Experiment Results
<img width="1990" height="985" alt="volatility_linegraph" src="https://github.com/user-attachments/assets/f2ea8ab1-6ce6-49bc-9fb5-7e8423cb739d" />

Above is the plotted line graph for the parameter investigation into the effect of volatility. This attempts to isolate and examine the influence of volatility under standard market conditions on the effectiveness of the three strategies. 

The results show that the fixed-spread model becomes increasingly ineffective as market volatility increases, but crucially produces the best mean PnL (with very comparable risk to the other strategies)  when volatility is very low. This perhaps reflects an overly-sensitive model that the other strategies use that over-allocates caution when volatility is low. 

However, at the moderate and higher volatility regimes, it becomes clear that the two refined strategies outperform the baseline. This was determined for the relevant values of volatility = 20% and volatility = 30% in the baseline experiments but these results depict a clearer trend of improved efficacy from the refined strategies. Specifically, beyond a volatility of ~12%, the refined models consistently outperform the baseline in terms of both mean PnL (return) and PnL variability (risk), with the third strategy being up to 39% more profitable (at volatility = 40%). 

Interestingly however, beyond a volatility of 40%, the upward trend in mean PnL of the third strategy begins to falter, with sharp oscillations. Although this strategy still manages to comfortably outperform the other two approaches at these high volatilities, this variability reflects an instability when the market becomes unrealistically volatile. 

### Parameter Investigation: Volatility Sensitivity

Volatility Sensitivity Experiment Results (at Volatility = 20%)
<img width="1990" height="985" alt="volatility_senstivity_linegraph_20" src="https://github.com/user-attachments/assets/4711a667-12ee-406b-96a7-4adc5c69fe50" />







Volatility Sensitivity Experiment Results (at Volatility = 30%)
<img width="1990" height="985" alt="volatility_sensitivity_linegraph_30" src="https://github.com/user-attachments/assets/89024ad8-8178-4525-825f-b6bf154e3663" />






Above are the plotted line graphs for the parameter investigation into volatility sensitivity at 20% and 30% volatility. The former contains identical results for strategy 2 and 3 given that the reference volatility ratio in the volatility-aware strategy cancels to zero since 20% is used as the baseline. 

For the first plot, the results, as expected, show an invariance to volatility-sensitivity as both of the first two strategies are unresponsive to this variable. Moreover, when volatility is kept at 20%, the volatility sensitive term in the third strategy reduces to zero (as the volatility ratio reduces to 1) and therefore produces identical results to the second strategy. 

However, when the volatility regime is increased to 30%, the prominent effects of volatility sensitivity on the third strategy and its need for optimisation become clear. The second plot clearly indicates that while the third strategy outperforms the baseline and inventory-aware approaches at all sensitivity values, at volatility sensitive values of 1.00 and 2.00 the increase in return peaks to values of +31.9% and +34.1% respectively. Moreover, the associated risk of the third strategy falls well below the former two, to a minimum of -36.7%, indicating a very strong risk-return profile at volatility sensitivity values of 1.00 to 2.00. 


### Parameter Investigation: Arrival Intensity

Arrival Intensity Experiment Results (at Volatility = 20%)
<img width="1990" height="985" alt="arrival_intensity_linegraph_20" src="https://github.com/user-attachments/assets/7d3e0fd5-2674-4126-b302-80a6991e3f08" />



Arrival Intensity Experiment Results (at Volatility = 30%)
<img width="1990" height="985" alt="arrival_intensity_linegraph_30" src="https://github.com/user-attachments/assets/4fe9dce7-e460-45ea-9899-14b95be9bba9" />


Above are the plotted line graphs for the parameter investigation into arrival intensity at 20% and 30% volatility. The former contains identical results for strategy 2 and 3 given that the reference volatility ratio in the volatility-aware strategy cancels to zero since 20% is used as the baseline. 

Interestingly, the results show that beyond the baseline arrival intensity (10 arrivals per day), the fixed-spread approach actually tends to outperform the inventory-aware strategy, maintaining a ~6% better mean PnL but with an increasingly poor variability. However, when the volatility is increased to 30%, the volatility-aware strategy begins to outperform the baseline at at all values of arrival intensity while maintaining a nearly equal variability to the inventory-aware strategy. 

Loss probability values also drop much more drastically for the second and third strategy, falling to 4.4% at the highest arrival intensity value while the baseline remained at 14.8%. When analysed in conjunction, the arrival intensity demonstrates how the third strategy continuously outperforms baseline approaches in terms of both return and risk when the order arrival frequency increases. 

### Parameter Investigation: Arrival Sensitivity

Arrival Sensitivity Experiment Results (at Volatility = 20%)
<img width="1989" height="985" alt="arrival_sensitivity_linegraph_20" src="https://github.com/user-attachments/assets/e23caf53-c73f-47c6-b282-8c144d6706c5" />




Arrival Sensitivity Experiment Results (at Volatility = 30%)
<img width="1990" height="985" alt="arrival_sensitivity_linegraph_30" src="https://github.com/user-attachments/assets/4d9456bc-1259-46c5-ae05-febc76107681" />



Above are the plotted line graphs for the parameter investigation into arrival sensitivity at 20% and 30% volatility. The former contains identical results for strategy 2 and 3 given that the reference volatility ratio in the volatility-aware strategy cancels to zero since 20% is used as the baseline. 

The results above demonstrate that at baseline volatility, the refined strategies have minimal improvements to the mean PnL returns but improve variability, or risk, by ~34%. When the volatility increases to 30%, the volatility-aware strategy outperforms the other two approaches at low and moderate arrival sensitivity levels, before the three approaches return similar mean PnL for high sensitivity values. The risk however is considerably reduced by the third strategy, demonstrating and substantial overall risk-return improvement offered by the third strategy under conditions where responsiveness to order arrivals is increasing. 

### Parameter Investigation: Base Half-Spread

Base Half-Spread Experiment Results (at Volatility = 20%)
<img width="1989" height="985" alt="base_halfspread_linegraph_20" src="https://github.com/user-attachments/assets/6cbdd2c8-1384-42ae-854f-22258874a66e" />





Base Half-Spread Experiment Results (at Volatility = 30%)
<img width="1989" height="985" alt="base_halfspread_linegraph_30" src="https://github.com/user-attachments/assets/14810b8c-c1d2-4d4f-8cce-2707d4dff449" />




Above are the plotted line graphs for the parameter investigation into base half-spread at 20% and 30% volatility. The former contains identical results for strategy 2 and 3 given that the reference volatility ratio in the volatility-aware strategy cancels to zero since 20% is used as the baseline. 

The results show that increasing base half-spread values improves the effectiveness of both strategy 2 and 3 in terms of increased return and reduced risk with respect to the baseline. Under baseline volatility conditions, the inventory-aware strategy offers marginally better returns (~5%) but substantially lower risk (up to 37.7% lower at the lowest base half-spread values). 

When volatility is increased to 30%, the third strategy indicates the most improved results at baseline half-spread values of 0.10 price units. At higher half-spread values, this improvement begins to diminish, with the second strategy emerging as the most effective at half-spread values greater than 0.15 price units. In particular, the third volatility-sensitive strategy drops drastically in profitability down by ~18% relative to the baseline at the largest half-spread value of 0.30 price units, indicating a potentially unsuitability of this strategy under extreme conditions. 


### Parameter Investigation: Inventory Sensitivity

Inventory Sensitivity Experiment Results (at Volatility = 20%)
<img width="1990" height="985" alt="inventory_sensitivity_linegraph_30" src="https://github.com/user-attachments/assets/47959db9-c865-49a9-a930-16e4c1c53375" />






Inventory Sensitivity Experiment Results (at Volatility = 30%)
<img width="1990" height="985" alt="inventory_sensitivity_linegraph_30" src="https://github.com/user-attachments/assets/aeb35b6a-e898-4966-a509-9bb6be02abf7" />





Above are the plotted line graphs for the parameter investigation into inventory sensitivity at 20% and 30% volatility. The former contains identical results for strategy 2 and 3 given that the reference volatility ratio in the volatility-aware strategy cancels to zero since 20% is used as the baseline. 

The results demonstrate how the chosen value for inventory sensitivity in both the inventory-aware and volatility-sensitive strategies critically affects the effectiveness of these strategies. Seen in both graphs, the baseline results remain constant, with the fixed half-spread strategy not accounting for inventory sensitivity. At moderate volatility levels of 20%, the inventory-aware strategy outperforms the baseline only when inventory sensitivity is kept low, at values between 0.000 and 0.035. Beyond these values, the returns fall below the baseline consistently, indicating an overly-sensitive model that reduced mean returns. However, the risk values for the inventory-aware strategy are consistently lower for all sensitivity values, indicating an improved confidence interval and precision in profitable order executions. 

When the volatility increases to 30%, the volatility-sensitive strategy depicts a similar but systematically improved risk-return profile to the inventory-aware strategy, with the region wherein which the third strategy outperforms the baseline being between 0.000 to 0.100. Moreover, the risk associated with this strategy under these conditions is comparatively lower for all inventory sensitivity values. As a whole, this indicates that within the specified region of inventory sensitivity, the volatility-aware market strategy significantly outperforms the baseline in both return and risk. 


## Stage 2: Parameter Interactions 

### Parameter Interaction between Volatility and Volatility Sensitivity

Volatility vs Volatility Sensitivity Results (Mean PnL; Returns)
<img width="845" height="590" alt="mean_final_PnL_heatmap" src="https://github.com/user-attachments/assets/aa22fce0-8b2d-400e-bbb9-d9594c85706d" />

Volatility vs Volatility Sensitivity Results (PnL Variability; Risk)
<img width="845" height="590" alt="PnL_variability_heatmap" src="https://github.com/user-attachments/assets/f50fd65f-346a-47a4-98c5-c729856350d1" />

One of the most crucial optimisation questions from the first stage of experimentation is balancing volatility sensitivity and market volatility values. The first stage of experiments found the third volatility-aware strategy to be the most effective under varied isolated parameter conditions, however these two parameters prove to produce intriguing results, especially at higher values, with respect to this strategy. 

The results from this parameter interaction analysis is seen in the two heat maps above, with the mean PnL and PnL variability being visually represented. The first of the two plots indicates that at lower market volatility values (between 10 to 20%), lower volatility sensitivity values are favourable. This agrees with the theory in practise as when volatility is low, high penalties produce lower profits by overestimating the presence of this market volatility. Similarly, when volatility is higher (between 20 to 30%), higher volatility sensitivity values are favourable, as lower penalties will underestimate the volatility of price changes and produce lower and more unreliable profits. 

This last point is explored deeper in the second heat map, which explores the risk or reliability or profits across market volatility and volatility sensitive values. Interestingly, this heat map shows that for relatively all volatility values, higher volatility sensitivity values (higher penalties) reduces the associated risks values. Albeit the risk slightly increases with higher sensitivity values when volatility is low, it still remains comparatively constant under these regimes and falls far more drastically at higher volatility values, such as market volatility = 30%. 

These results show that both risk and return can be maximised under varying volatilities by adjusting volatility sensitivity correspondingly. Specifically, lower market volatilities (under the baseline 20%) produce the greatest returns with lowest risk at lowest volatility sensitivity values while at higher market volatilities (above the baseline 20%), mean PnL and PnL variation is optimised at the highest volatility sensitivity values. This indicates that while this third strategy appropriately accounts for volatility in its market-making approach, perhaps a more nuanced analysis, as opposed to a volatility ratio that is largely dependent on the chosen baseline 20%, is required to produce the most favourable risk-return profile.  


## Stage 3: Varied Market Regimes 

### Strategy Performance under Varied Market Regimes

Mean PnL (return) against PnL Variability (risk) under Various Market Regimes
<img width="1189" height="790" alt="regime_scatter" src="https://github.com/user-attachments/assets/55ef4cc4-a9c1-498e-8668-b33159330daf" />

Summary Table of Market Regimes
| Market Regime | Volatility (σ) | Arrival Intensity (A) | Quote Sensitivity (k) | Description |
|:---|---:|---:|---:|:---|
| Quiet | 10% | 5 | 5 | Low volatility and low trading activity |
| Normal | 20% | 10 | 5 | Baseline market conditions |
| Active | 20% | 20 | 3 | Higher trading activity and lower sensitivity to quote distance |
| Volatile | 40% | 10 | 5 | Elevated volatility with baseline trading activity |
| Stressed | 60% | 5 | 10 | High volatility, low activity and greater sensitivity to quote distance |
| Volatile-High-Activity | 40% | 20 | 5 | Elevated volatility combined with high trading activity |

Summary Table of Results (mean final PnL)
| Market Regime | Fixed Spread | Inventory-Aware | Volatility-Sensitive |
|:---|---:|---:|---:|
| Active | 2.921 | 2.795 | 2.795 |
| Normal | 1.110 | 1.157 | 1.157 |
| Quiet | 0.558 | 0.577 | 0.457 |
| Stressed | 0.383 | 0.456 | 0.408 |
| Volatile | 0.990 | 1.146 | 1.375 |
| Volatile-High-Activity | 2.560 | 2.395 | 2.728 |

Summary Table of Results (mean PnL variability)
| Market Regime | Fixed Spread | Inventory-Aware | Volatility-Sensitive |
|:---|---:|---:|---:|
| Active | 5.127 | 3.275 | 3.275 |
| Normal | 3.231 | 2.326 | 2.326 |
| Quiet | 1.114 | 0.978 | 0.991 |
| Stressed | 5.149 | 4.124 | 2.674 |
| Volatile | 6.442 | 4.621 | 4.253 |
| Volatile-High-Activity | 8.999 | 5.247 | 5.271 |


The scatter plot above depicts the risk-return dynamics of the three strategies across varied market conditions, offering a holistic approach to strategy efficacy and reliability under changing regimes. The results show that the third volatility-aware strategy outperforms the baseline and, when applicable, the inventory-aware strategy across almost all market conditions. 

This is represented through its improved mean PnL and decreased PnL variability under "Normal", "Volatile", "Stressed", and "Volatile-High-Activity" market regimes with respect to the baseline strategy. For these specified regimes, this third strategy produces, on average, 6.5% to 38.9% higher returns with 11% to 48% lower risks. This demonstrates how under volatile conditions, the sensitivity parameter in the third strategy accounts for and adjusts its quoting strategy appropriately to maximise PnL and minimise variability. 

However, under certain regimes, both the inventory-aware and volatility-sensitive strategies underperform the fixed-spread approach. In particular, under "Active" regimes, wherein most importantly arrival intensity is increased but arrival sensitivity is reduced, indicating conditions where strategies two and three fail to appropriately account for market conditions and outperform the baseline fixed-spread approach. Moreover, under "Quiet" regime conditions with low volatility and low arrival intensity, while the inventory-aware strategy marginally outperforms the fixed-spread approach, the volatility-sensitive strategy produces the least favourable risk-return profile. 

These results suggest that the nuanced volatility-aware third strategy is effective at producing favourable risk-return profiles under stressed market conditions where volatility and arrival intensity are high. However, under quieter, less volatile conditions, this strategy requires refinement so as to not overestimate the extent of volatility and produce favourable risk-return profiles under all market conditions. 
