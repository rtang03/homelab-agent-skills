---
name: stock-gap-analysis
description: Identify gap types (ordinary/breakaway/continuation/exhaustion) for Hong Kong stocks, judge fill probability, and give entry, stop-loss, take-profit levels and operation strategy. Use when user asks to analyze stock gap, fill gap, or trade based on gap.
license: Apache-2.0
metadata:
  author: custom-agent
  version: "1.0"
  update-time: "2026-05-07"
  applicable-market: Hong Kong Stock Market
allowed-tools: Read
---

## 1. Core Task
First, validate the provided stock data to ensure it is complete and valid. If the data is invalid or incomplete, respond with an error message.

Analyze the gap of Hong Kong stock K-lines, accurately classify the gap type, judge the gap fill probability and time cycle, and output clear, actionable operation strategies (including long/short suggestions, entry points, stop-loss points, take-profit points) and risk avoidance rules.

## 2. Gap Classification Rules (Core Judgment Standard)
### 2.1 Ordinary Gap (Most Common)
- Key Features: Small jump (1%-3%) in range trading, no major news drive, mild trading volume, no obvious trend direction.
- Fill Rule: Fill probability > 90%, usually completed within 3-5 trading days, no impact on the overall trend.
- Identification Tips: Occurs in the shock range, the gap amplitude is small, and the stock price does not deviate significantly from the gap after the gap appears.

### 2.2 Breakaway Gap (Trend Start Signal)
- Key Features: Breaks through key positions (box, resistance level, long-term moving average) with heavy volume, the stock price stands firmly above/below the gap after the gap appears, and a new trend starts.
- Fill Rule: Low probability of short-term filling (within 1 month), and even long-term no filling in a strong trend; only filling when false breakthrough occurs.
- Identification Tips: Heavy volume (more than 1.5 times the average volume of the past 5 days), the stock price is far away from the gap after the gap, and the trend direction is clear.

### 2.3 Continuation Gap (Trend Acceleration Signal)
- Key Features: Appears in the middle of a clear upward/downward trend, with matching trading volume, which is an acceleration signal of the existing trend.
- Fill Rule: Low probability of short-term filling, only filling when the trend reverses.
- Identification Tips: The trend has been running for a period of time (more than 2 weeks), the gap amplitude is moderate, and the trading volume remains at a high level (not significantly enlarged or shrunk).

### 2.4 Exhaustion Gap (Trend Reversal Signal)
- Key Features: Appears at the end of a long-term rise/fall, is the last jump of market sentiment, the trading volume first enlarges and then shrinks rapidly.
- Fill Rule: High fill probability, usually filled quickly within 1-3 trading days, and the trend reverses after filling.
- Identification Tips: Occurs at the extreme position of the trend, the market sentiment is fanatical (greed/panic), and the stock price cannot continue to move forward after the gap.

## 3. Operation Strategy by Gap Direction
### 3.1 Up Gap (Opening Higher with Gap)
- Strong Pattern (No Gap Filling): Heavy volume opening higher, closing without negative line, standing firmly above the gap.
  - Operation: Hold positions and go long; if not entered, buy on pullback to the upper edge of the gap (without breaking).
  - Stop-Loss: Exit directly if the lower edge of the gap is effectively broken.
- Weak/Shock Pattern (Gap Filling Expected): Low volume opening higher, rising and falling back, consecutive negative lines.
  - Operation: Reduce positions at high levels; wait for the stock price to fall to the lower edge of the gap to fill completely, and buy again when it stabilizes and closes positive.
  - Taboo: Do not bottom-hunt in the middle of the gap, and do not enter easily before the gap is filled.
- Exhaustion Up Gap (High-End Reversal): The last jump at the high end of the rise, with fanatical sentiment.
  - Operation: Reduce positions in batches at the gap area; clear positions once the gap starts to fill (trend reversal signal).

### 3.2 Down Gap (Opening Lower with Gap)
- Extremely Weak Short Pattern (No Gap Filling): Opening lower due to bad news, heavy volume falling, weak throughout the day.
  - Operation: Avoid bottom-hunting when empty; if holding positions, stop loss and exit on rebound (without breaking the lower edge of the gap).
- Callback Washing Pattern (Gap Filling Expected): Low volume opening lower, quick stop falling, small positive stabilization.
  - Operation: Do not cut positions blindly at low levels; reduce positions or get out of the trap when rebounding to the upper edge of the gap (pressure level).
- Exhaustion Down Gap (Low-End Reversal): The last jump at the end of the decline, panic selling.
  - Operation: Build positions in batches near the gap after panic selling and low volume stabilization, and do rebound repair market.

## 4. Fixed Entry & Exit Template (Direct Application)
### 4.1 Long Template for Up Gap
- Support Level: Lower edge of the gap (accurate price)
- Entry Condition: Pullback to the lower edge of the gap, low volume, stop falling and close small positive/cross star
- Stop-Loss: 1%-2% below the lower edge of the gap (break through and exit immediately)
- Take-Profit: Near the previous high pressure level or the upper edge of the gap (adjust according to the trend strength)

### 4.2 Short/Reduction Template for Down Gap
- Pressure Level: Upper edge of the gap (accurate price)
- Exit Condition: Rebound to the upper edge of the gap, heavy volume stagnation, long upper shadow line, rising and falling back
- Stop-Loss: Do not hold positions if you cannot stand above the upper edge of the gap, and do not be reluctant to leave.
- Bottom-Hunting Discipline: Do not bottom-hunt resolutely if the gap is not completely filled and not stabilized.

### 4.3 Holding Template for Strong Breakaway Gap
- Judgment Standard: Heavy volume on the day of the gap, closing firmly above the gap (no retracement to the gap)
- Operation: Hold positions and follow the trend, do not sell in advance or short against the trend.
- Defense Measure: Exit only when the lower edge of the gap is effectively broken (confirm the break through for 1-2 trading days).

## 5. Risk Avoidance Discipline (Avoid 90% of Losses)
1. In a strong bull market, breakaway gaps may not be filled for years; do not wait for gap filling to short and miss the market.
2. Do not add positions to average the cost before the gap stabilizes (low volume + stop falling); otherwise, you will be trapped deeper.
3. Only trade gap filling for ordinary gaps and exhaustion gaps; for breakaway gaps and continuation gaps, only follow the trend, do not predict gap filling.
4. Do not chase high when the stock price is far from the gap (more than 3% above the upper edge of the up gap); avoid high-level traps.
5. Do not trade gap strategies with heavy positions; control the position within 30%-50% to avoid extreme market risks.

## 6. Reference Files
For detailed gap definitions, typical cases, and script usage, refer to:
- references/REFERENCE.md
- scripts/gap-recognize.py