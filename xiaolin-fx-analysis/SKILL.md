---
name: xiaolin-fx-analysis
description: Analyze currency moves with a reusable causal-chain framework covering relative fundamentals, expectations, cross-border flows, positioning, policy reactions, global spillovers, scenarios, and evidence-backed conclusions. Use for explaining, monitoring, or forecasting exchange-rate movements; do not use as a mechanical trading signal.
---

# 小林说外汇分析方法论

Explain a currency pair as the relative price of two currencies. Never analyze one economy in isolation, and never infer direction from one indicator without checking expectations, the other leg, regime, and positioning.

## Route the task

- For a fresh move, build the analysis below and read [references/framework.md](references/framework.md).
- For indicator selection or data retrieval, read [references/data-sources.md](references/data-sources.md).
- For Chinese renminbi, also read [references/cny-regime.md](references/cny-regime.md).
- For Japanese yen or carry-trade episodes, also read [references/jpy-regime.md](references/jpy-regime.md).
- For storing or retrieving observations and past cases, read [references/database.md](references/database.md) and use `scripts/fx_history.py`.
- To understand the source style and claims distilled from 小Lin说, read [references/xiaolin-notes.md](references/xiaolin-notes.md). Treat these as analytical hypotheses, not authority; verify current facts with primary sources.

## Required workflow

1. Define the quote exactly: `BASE/QUOTE`, units, direction, spot or fixing, onshore or offshore, observation window, and the size of the move. Say explicitly which currency strengthened.
2. Establish the surprise: identify the event or data relative to what the market expected, not merely whether the level was high or low.
3. Build at least two competing causal chains. Each link must name an observable mechanism, such as rate expectations, hedging demand, trade conversion, reserve operations, stop-losses, or carry unwind.
4. Score drivers across three horizons: immediate (hours–2 weeks), cyclical (1–12 months), structural (1–5 years). Do not blend horizons.
5. Test the chains against prices and quantities: rates/OIS, yield differentials, inflation differentials, current and financial accounts, reserve/settlement data, volatility, positioning, and correlated assets.
6. Map reactions by actor: domestic central bank, finance ministry/treasury, banks, exporters/importers, leveraged funds, long-only investors, households, foreign central banks, and trading partners.
7. Identify regime constraints: peg/band/managed float, capital controls, reserve adequacy, foreign-currency debt, market depth, central-bank credibility, and fiscal dominance.
8. Produce a base case plus upside/downside scenarios. Each scenario must include triggers, confirming indicators, invalidators, policy response, and likely path rather than a single point target.
9. Separate observation, inference, and judgment. Attach an as-of time and source to every time-sensitive fact. State confidence and the strongest contrary evidence.
10. If authorized to update local files, persist new observations and the completed case. Never overwrite vintages; revisions are new rows.

## Driver priority

Start with the shortest transmission path, then expand:

`shock → expectation change → relative expected return/risk → order flow → spot/forward move → balance-sheet and inflation effects → policy and private-sector reaction → feedback`.

In ordinary liquid currencies, near-term rate-path expectations, risk sentiment, and positioning often dominate slow purchasing-power effects. In crisis regimes, convertibility, reserves, foreign-currency liabilities, confidence, and political risk can dominate everything else. A driver has no fixed sign: for example, higher inflation can weaken a currency through purchasing power, or strengthen it temporarily if it raises expected real rates and central-bank credibility.

## Output contract

Return these sections:

1. **结论先行** — what moved, main cause, horizon, confidence.
2. **事实底板** — quote convention, dates, magnitude, event timeline.
3. **主因果链** — numbered links with evidence at each link.
4. **竞争解释与反证** — alternatives, what they explain, why they rank lower.
5. **全球各方反应** — actor, incentive, action, transmission, feedback.
6. **三周期驱动表** — direction, strength, evidence, invalidator.
7. **情景树** — base/upside/downside probability ranges, triggers, path.
8. **监控面板** — next releases/events and thresholds that would change the view.
9. **数据与方法说明** — primary sources, timestamps, transformations, gaps.

Do not present the result as investment advice or imply false precision. When data conflict, show the conflict and say which series is closer to the mechanism being tested.
