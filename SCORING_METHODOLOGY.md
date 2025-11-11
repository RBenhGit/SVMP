# SVMP Scoring Methodology Guide

## Table of Contents
1. [Overview](#overview)
2. [Scoring Philosophy](#scoring-philosophy)
3. [Component Scores & Weights](#component-scores--weights)
4. [Value Score (25%)](#value-score-25)
5. [Quality Score (35%)](#quality-score-35)
6. [Growth Score (30%)](#growth-score-30)
7. [Dividend Score (10%)](#dividend-score-10)
8. [Overall Score Calculation](#overall-score-calculation)
9. [Key Design Decisions](#key-design-decisions)
10. [Implementation Details](#implementation-details)

---

## Overview

The Stock Valuation Methodology Project (SVMP) uses a comprehensive scoring system to evaluate stocks across four key dimensions: Value, Quality, Growth, and Dividend characteristics. The system combines **absolute thresholds**, **sector-relative comparisons**, and **conditional logic** to provide fair, accurate assessments across different industries and business models.

### Core Principles

1. **Sector-Relative Scoring**: Most metrics are compared against sector/industry averages because different business models have fundamentally different financial profiles
2. **Conditional Application**: Certain metrics are only applied where relevant (e.g., P/B ratio only for asset-heavy sectors)
3. **Hybrid Approaches**: Some metrics use both absolute thresholds and sector adjustments for optimal accuracy
4. **Data-Driven Thresholds**: All reference values based on current market data from NYU Stern, FullRatio, and other authoritative sources

---

## Scoring Philosophy

### Why Sector-Relative?

Different industries have fundamentally different business models:
- **Technology**: High margins (60-80%), high growth (15-25%), low dividends
- **Utilities**: Low growth (3-6%), stable margins, high dividends
- **Banks**: Different metrics entirely (interest as revenue, leverage is normal)
- **Software**: High P/E ratios (35-50) are normal due to growth expectations

Using absolute thresholds across all sectors would unfairly penalize certain industries and artificially favor others.

### Why Conditional Scoring?

Some metrics are **meaningless** for certain business types:
- **P/B Ratio**: 
  - Relevant for banks, real estate, industrials (tangible assets matter)
  - Irrelevant for software, services, biotech (intangible value not on balance sheet)
- **EV/EBITDA**: 
  - Not applicable for banks/insurance (EBITDA not meaningful in finance)

### Why Hybrid Approaches?

Some metrics benefit from both perspectives:
- **PEG Ratio**: Base thresholds (PEG < 1 = undervalued) adjusted for sector growth expectations
- **Dividend Yield**: Absolute thresholds for yield levels + sector-relative for payout ratios

---

## Component Scores & Weights

The overall score is a weighted average of four components:

| Component | Weight | Focus |
|-----------|--------|-------|
| **VALUE Score** | 25% | Is the stock trading at an attractive price? |
| **QUALITY Score** | 35% | How well does the company operate? (highest weight) |
| **GROWTH Score** | 30% | How fast is the company expanding? |
| **DIVIDEND Score** | 10% | Income generation capability |

### Rationale for Weights

- **Quality (35%)**: Highest weight because sustainable competitive advantages and operational excellence matter most for long-term success
- **Growth (30%)**: Second priority as future earnings drive value creation
- **Value (25%)**: Important but less critical than quality and growth
- **Dividend (10%)**: Nice bonus but not primary investment criterion for growth-focused portfolios

---

## Value Score (25%)

**Purpose**: Assess if the stock is trading at an attractive price relative to its fundamentals and peers.

### Metrics & Approaches

| Metric | Weight (with P/B) | Weight (without P/B) | Approach | Rationale |
|--------|-------------------|----------------------|----------|-----------|
| **P/E Ratio** | 25% | 28% | Sector-Relative | P/E norms vary dramatically by industry |
| **PEG Ratio** | 20% | 22% | Hybrid | Base thresholds + sector growth adjustments |
| **P/B Ratio** | 15% | 0% (skipped) | Conditional Sector-Relative | Only for asset-heavy sectors |
| **P/S Ratio** | 15% | 18% | Sector-Relative | Revenue quality varies by sector margins |
| **EV/EBITDA** | 15% | 18% | Absolute | Already normalized across capital structures |
| **Price/FCF** | 10% | 14% | Absolute | Cash flow is universal metric |

### 1. P/E Ratio (Sector-Relative)

**Data Source**: NYU Stern (Jan 2025), FullRatio (Oct 2025)

**Scoring Method**: Compare stock's P/E to sector/industry average

```
Deviation = (Stock P/E - Sector Avg P/E) / Sector Avg P/E

Excellent (100 pts):  Deviation ≤ -20% (20%+ below sector avg)
Good (80 pts):        Deviation -20% to -10%
Average (60 pts):     Deviation -10% to +10%
Below Avg (40 pts):   Deviation +10% to +20%
Poor (20 pts):        Deviation ≥ +20%
```

**Special Cases**:
- Negative P/E (losses): 0 points
- P/E > 100: Capped at 40 points max
- P/E < 5: Possible distress, minimum 40 points

**Example Sector Averages**:
- Technology: 40.65
- Financials: 18.09
- Utilities: 20.0
- Consumer Staples: 21.0

### 2. PEG Ratio (Hybrid Approach)

**Formula**: PEG = P/E / Expected Growth Rate (%)

**Scoring Method**: Absolute thresholds adjusted for sector growth expectations

**Base Thresholds** (for moderate-growth sectors):
```
Excellent (100 pts):      PEG < 1.0
Good (85 pts):            PEG 1.0-1.5
Average (70 pts):         PEG 1.5-2.0
Below Average (50 pts):   PEG 2.0-3.0
Poor (20 pts):            PEG > 3.0
```

**Sector Adjustments**:
```
High-Growth Sectors (Tech, Healthcare):       +0.25 to +0.3
Moderate-Growth (Industrials, Financials):    0.0 (baseline)
Low-Growth (Utilities, Staples, REITs):       -0.2
Cyclical (Energy, Materials):                 -0.1
```

**Example**: 
- Tech stock with PEG = 1.9 → Good (threshold adjusted to 1.3-1.8 range)
- Utility with PEG = 1.4 → Below Average (threshold adjusted to 0.8-1.3 range)

**Special Cases**:
- PEG < 0.3: Bonus 10 points (deeply undervalued)
- PEG > 5: Capped at 20 points
- Negative earnings: 0 points

### 3. P/B Ratio (Conditional Sector-Relative)

**Decision Tree**: First determine if P/B is applicable

**Sectors WHERE P/B IS USED** (asset-heavy):
- Financials (banks, insurance)
- Real Estate (REITs, property companies)
- Energy (oil/gas infrastructure)
- Materials (mining, metals)
- Utilities (infrastructure assets)
- Industrials (manufacturing facilities)
- Consumer Staples & Discretionary (inventory, stores)

**Sectors WHERE P/B IS SKIPPED** (asset-light):
- Technology (intangible IP, software)
- Communication Services (content, user base)
- Healthcare (R&D, drug pipelines)

**Scoring Method** (when P/B is used):
```
Deviation = (Stock P/B - Sector Avg P/B) / Sector Avg P/B

Excellent (100 pts):  Deviation ≤ -25%
Good (80 pts):        Deviation -25% to -10%
Average (60 pts):     Deviation -10% to +15%
Below Avg (40 pts):   Deviation +15% to +30%
Poor (20 pts):        Deviation ≥ +30%
```

**Bonus**: P/B < 1.0 (trading below book value) gets +10 points

**Alternative Weighting**: When P/B is skipped, its weight is redistributed to other value metrics

### 4. P/S Ratio (Sector-Relative)

**Data Source**: NYU Stern, FullRatio

**Scoring Method**: Sector-relative comparison

```
Deviation = (Stock P/S - Sector Avg P/S) / Sector Avg P/S

Excellent (100 pts):  Deviation ≤ -30%
Good (80 pts):        Deviation -30% to -15%
Average (60 pts):     Deviation -15% to +20%
Below Avg (40 pts):   Deviation +20% to +40%
Poor (20 pts):        Deviation ≥ +40%
```

**Example Sector Averages**:
- Software: 7.1
- Semiconductors: 4.6
- Grocery Stores: 0.48
- Biotechnology: 7.3

**Special Cases**:
- P/S < 0.5: Bonus points (deep value)
- No revenue: 0 points

### 5. EV/EBITDA (Absolute Thresholds)

**Rationale**: EV/EBITDA already normalizes for capital structure differences

**Scoring Method**: Universal absolute thresholds

```
Excellent (100 pts):      EV/EBITDA < 8
Good (85 pts):            EV/EBITDA 8-12
Average (70 pts):         EV/EBITDA 12-15
Below Average (50 pts):   EV/EBITDA 15-20
Poor (30 pts):            EV/EBITDA 20-30
Very Poor (10 pts):       EV/EBITDA > 30
```

**Special Cases**:
- EV/EBITDA < 5: Bonus (deep value)
- Negative EBITDA: 0 points
- Banks/Insurance: Don't use (EBITDA not meaningful)

**Sector Context** (for reference, not scoring):
- Tech average: 22
- Energy average: 7
- Consumer Staples: 14

### 6. Price/FCF (Absolute Thresholds)

**Rationale**: Free cash flow is universal measure of value

**Scoring Method**: Absolute thresholds

```
Excellent (100 pts):      Price/FCF < 12
Good (80 pts):            Price/FCF 12-18
Average (60 pts):         Price/FCF 18-25
Below Average (40 pts):   Price/FCF 25-35
Poor (20 pts):            Price/FCF > 35
```

**Special Cases**:
- Price/FCF < 10: Bonus (exceptional cash generation)
- Negative FCF: 0 points (consuming cash)
- Price/FCF > 100: Capped at 10 points

---

## Quality Score (35%)

**Purpose**: Measure how well the company operates and generates returns on capital.

### Metrics (All Sector-Relative)

| Metric | Weight | Focus |
|--------|--------|-------|
| **ROE** | 20% | Return on shareholder equity |
| **ROIC** | 15% | Return on invested capital |
| **ROCE** | 10% | Return on capital employed |
| **Gross Margin** | 15% | Production efficiency |
| **Operating Margin** | 20% | Overall operational efficiency |
| **Net Profit Margin** | 15% | Bottom-line profitability |
| **FCF Margin** | 5% | Cash generation efficiency |

**Why Sector-Relative?**: Quality metrics vary dramatically by industry
- Software: 80% gross margin, 40% operating margin is normal
- Grocery: 20% gross margin, 3% operating margin is excellent
- Banks: Different metrics entirely (NIM, efficiency ratio)

### Scoring Method (applies to all metrics)

```
Deviation = (Stock Metric - Sector Avg) / Sector Avg

Excellent (100 pts):  Deviation ≥ +25% (25%+ above sector)
Good (80 pts):        Deviation +10% to +25%
Average (60 pts):     Deviation -10% to +10%
Below Avg (40 pts):   Deviation -25% to -10%
Poor (20 pts):        Deviation ≤ -25%
```

**Bonus**: Metrics 50%+ above sector average get +10 bonus points (capped at 100)

**Special Cases**:
- Negative values: 0 points
- Missing data: Metric excluded from calculation

### Example Sector Averages

**ROE by Sector**:
- Technology: 25-35%
- Financials: 8-12%
- Utilities: 8-10%
- Consumer Discretionary: 15-20%

**Operating Margin by Sector**:
- Software: 25-35%
- Grocery: 2-4%
- Pharmaceuticals: 20-30%
- Airlines: 5-10%

---

## Growth Score (30%)

**Purpose**: Assess company's expansion trajectory and future potential.

### Metrics & Weights

| Metric | Weight | Method |
|--------|--------|--------|
| **Revenue Growth YoY** | 25% | Sector-Relative + Maturity Adjustment |
| **Revenue Growth 3Y CAGR** | 20% | Sector-Relative + Maturity Adjustment |
| **EPS Growth YoY** | 25% | Sector-Relative + Maturity Adjustment |
| **EPS Growth 3Y CAGR** | 20% | Sector-Relative + Maturity Adjustment |
| **FCF Growth YoY** | 10% | Sector-Relative + Maturity Adjustment |

### Sector Growth Expectations

**Example Sectors**:
```
Technology:          15-18% growth expected
Healthcare:          10-13% growth expected
Consumer Staples:    3-5% growth expected
Utilities:           3-4% growth expected
Financials:          6-9% growth expected
```

### Company Maturity Adjustments

Growth expectations are adjusted based on company size:

```
Startup (< $2B market cap):
  - Expected growth: 2.0x sector average
  - Negative earnings acceptable for early-stage

Growth ($2-50B market cap):
  - Expected growth: 1.3x sector average
  - Proving scalability

Mature (> $50B market cap):
  - Expected growth: 0.8x sector average
  - Limited by law of large numbers

Declining Stage:
  - Expected growth: 0.5x sector average
  - Maintenance mode
```

### Scoring Method

1. **Calculate Adjusted Expectation**:
   ```
   Adjusted Expectation = Sector Avg Growth × Maturity Multiplier
   ```

2. **Compare Actual to Adjusted Expectation**:
   ```
   Deviation = (Actual Growth - Adjusted Expectation) / Adjusted Expectation
   
   Excellent (100 pts):  Deviation ≥ +50%
   Good (80 pts):        Deviation +25% to +50%
   Average (60 pts):     Deviation -25% to +25%
   Below Avg (40 pts):   Deviation -50% to -25%
   Poor (20 pts):        Deviation ≤ -50%
   ```

### Examples

**Example 1: Apple (Mature Tech)**
- Sector expectation: 15% revenue growth
- Maturity adjustment: 0.8x (mature)
- Adjusted expectation: 12%
- Actual growth: 8.5%
- Deviation: -29% → Below Average score

**Example 2: Tech Startup**
- Sector expectation: 15% revenue growth
- Maturity adjustment: 2.0x (startup)
- Adjusted expectation: 30%
- Actual growth: 45%
- Deviation: +50% → Excellent score

**Special Cases**:
- Negative growth: Scored against adjusted expectations
- Extreme growth (>100%): Capped bonus
- Inconsistent growth: 3Y CAGR given higher weight than YoY

---

## Dividend Score (10%)

**Purpose**: Evaluate income generation and sustainability.

### Metrics (Hybrid Approach)

| Metric | Weight | Method |
|--------|--------|--------|
| **Dividend Yield** | 40% | Absolute Thresholds |
| **Payout Ratio** | 30% | Sector-Relative |
| **Dividend Growth Rate** | 20% | Absolute Thresholds |
| **Years Consecutive Dividends** | 10% | Absolute Thresholds |

### 1. Dividend Yield (Absolute)

```
Excellent (100 pts):      Yield ≥ 4%
Good (80 pts):            Yield 3-4%
Average (60 pts):         Yield 2-3%
Below Average (40 pts):   Yield 1-2%
Poor (20 pts):            Yield < 1%
Zero (0 pts):             No dividend
```

### 2. Payout Ratio (Sector-Relative)

**Why Sector-Relative?**: 
- REITs must distribute 90%+ by law
- Tech companies typically pay 15-25%
- Utilities commonly pay 60-80%

```
Compared to sector average payout ratio:

Excellent (100 pts):  Sustainable and within sector norms
Good (80 pts):        Slightly above/below sector avg
Average (60 pts):     At sector average
Below Avg (40 pts):   Concerning deviation
Poor (20 pts):        Unsustainable (>100% or too low)
```

### 3. Dividend Growth Rate (Absolute)

```
Excellent (100 pts):      Growth ≥ 10%/year
Good (80 pts):            Growth 7-10%/year
Average (60 pts):         Growth 4-7%/year
Below Average (40 pts):   Growth 0-4%/year
Poor (20 pts):            Dividend cut (negative growth)
```

### 4. Consecutive Years (Absolute)

```
Excellent (100 pts):      25+ years (Dividend Aristocrat)
Good (80 pts):            10-25 years
Average (60 pts):         5-10 years
Below Average (40 pts):   1-5 years
Poor (20 pts):            New dividend or inconsistent
```

**Note**: Non-dividend-paying stocks get 0 for Dividend Score, which has minimal (10%) impact on overall score.

---

## Overall Score Calculation

```python
Overall Score = (Value Score × 0.25) + 
                (Quality Score × 0.35) + 
                (Growth Score × 0.30) + 
                (Dividend Score × 0.10)
```

### Interpretation Guide

```
90-100:  Exceptional - Premium quality with attractive valuation
80-89:   Excellent - Strong fundamentals, good entry point
70-79:   Good - Solid company, fair valuation
60-69:   Average - Okay but not compelling
50-59:   Below Average - Concerns in multiple areas
< 50:    Poor - Significant red flags
```

### Component Balance Examples

**Example 1: Growth Tech Stock (Score: 78)**
- Value: 65 (moderate - high P/E but justified)
- Quality: 95 (excellent margins and returns)
- Growth: 88 (strong expansion)
- Dividend: 15 (minimal dividend)

**Example 2: Dividend Utility (Score: 72)**
- Value: 78 (attractive valuation)
- Quality: 68 (solid but not exceptional)
- Growth: 45 (slow growth)
- Dividend: 95 (excellent yield and history)

**Example 3: Value Play (Score: 71)**
- Value: 90 (deeply undervalued)
- Quality: 62 (average operations)
- Growth: 58 (modest growth)
- Dividend: 70 (decent yield)

---

## Key Design Decisions

### 1. Sector-Relative vs. Absolute

**Decision**: Use sector-relative for most metrics

**Rationale from Design Process** (Nov 2025):
- Initial consideration: Absolute thresholds (simpler)
- Problem identified: Software with 15% margin = "excellent" vs grocery with 4% margin = "poor"
- Solution: Compare each company to its sector peers
- Result: Fair assessment across different business models

### 2. P/B Conditional Exclusion

**Decision**: Skip P/B for asset-light sectors

**Rationale**:
- Software company with P/B = 45: Not "overvalued" - just how these businesses work
- Bank with P/B = 0.9: Potentially undervalued - book value matters here
- Solution: Use P/B only where book value is meaningful
- Alternative metrics (P/S, Price/FCF) used when P/B skipped

**Quote from Design Session**: 
> "Using P/B for software companies is like judging a fish by its ability to climb a tree. It's not just 'adjusting for sector' - the metric itself is irrelevant."

### 3. PEG Hybrid Approach

**Decision**: Combine absolute thresholds with sector adjustments

**Rationale**:
- PEG < 1 = undervalued is universally true
- BUT growth expectations vary: Tech (20%), Utilities (4%)
- Solution: Adjust thresholds based on sector growth profile
- Example: PEG 1.9 is "Good" for Tech (high growth), "Poor" for Utilities

### 4. Growth Maturity Adjustments

**Decision**: Scale growth expectations by company size

**Rationale**:
- Startup with $500M revenue growing 50% = impressive
- Apple with $400B revenue growing 50% = impossible
- Solution: Larger companies get lower growth expectations
- Prevents penalizing successful mature companies

### 5. Quality Score Highest Weight (35%)

**Decision**: Quality > Growth > Value > Dividend

**Rationale**:
- Long-term success driven by sustainable competitive advantages
- Great companies create value over time regardless of entry price
- Quality metrics predict future success better than value metrics
- Growth without quality is often unsustainable

---

## Implementation Details

### File Structure

```
SVMP/
├── stock_fetcher.py           # Main data fetching and scoring
├── stock_viewer.py             # GUI for viewing results
├── scoring_modules/
│   ├── pe_sector_lookup.py    # P/E sector-relative scoring
│   ├── peg_hybrid_scoring.py  # PEG hybrid scoring
│   ├── pb_sector_scoring.py   # P/B conditional scoring
│   ├── ps_sector_scoring.py   # P/S sector-relative scoring
│   ├── ev_ebitda_scoring.py   # EV/EBITDA absolute scoring
│   ├── price_fcf_scoring.py   # Price/FCF absolute scoring
│   ├── quality_metrics_scoring.py  # Quality sector-relative scoring
│   ├── growth_metrics_scoring.py   # Growth with maturity adjustments
│   └── dividend_scoring.py    # Dividend hybrid scoring
└── Valued_Stocks/             # Output JSON files
```

### Data Flow

1. **Fetch**: `stock_fetcher.py` retrieves data from Yahoo Finance API
2. **Extract**: Parse balance sheet, income statement, cash flow
3. **Calculate**: Compute all financial ratios and metrics
4. **Score**: Call each scoring module with appropriate parameters
5. **Aggregate**: Calculate component scores and overall score
6. **Save**: Output to JSON file with timestamp
7. **View**: `stock_viewer.py` displays results in organized tables

### Usage Example

```python
import stock_fetcher

# Fetch and score a stock
ticker = "AAPL"
data = stock_fetcher.get_stock_data(ticker)
scored_data = stock_fetcher.calculate_scores(data)

# Access scores
print(f"Overall Score: {scored_data['scores']['overall_score']}")
print(f"Value Score: {scored_data['scores']['value_score']}")
print(f"Quality Score: {scored_data['scores']['quality_score']}")
```

### Extending the System

**To add a new metric**:
1. Add data extraction in `stock_fetcher.py`
2. Create/update scoring module
3. Add to appropriate component score calculation
4. Update weights if needed
5. Update `stock_viewer.py` display

**To add a new sector**:
1. Update relevant lookup tables (PE, PS, quality averages, growth expectations)
2. Add sector-specific conditional logic if needed
3. Test with representative stocks from that sector

---

## Data Sources

### Primary Sources

1. **NYU Stern School of Business** (January 2025)
   - P/E ratios by sector and industry
   - Sector averages for valuation metrics

2. **FullRatio.com** (October 2025)
   - Industry-specific P/E ratios
   - P/S ratios by industry
   - Detailed sector breakdowns

3. **Siblis Research** (July 2025)
   - Sector P/E data
   - Market-wide averages

4. **Yahoo Finance API**
   - Real-time stock prices
   - Financial statements
   - Historical data

### Update Schedule

- **Sector/Industry Averages**: Updated quarterly
- **Scoring Thresholds**: Reviewed semi-annually
- **Individual Stock Data**: Real-time via API
- **Methodology**: Updated as needed based on market evolution

---

## Limitations and Considerations

### Known Limitations

1. **Historical Data Bias**: Relies on past performance
2. **Sector Classification**: Yahoo Finance sectors may not always be perfect
3. **Data Availability**: Some metrics unavailable for certain stocks
4. **Market Conditions**: Thresholds may need adjustment during unusual market conditions
5. **Missing Context**: Doesn't capture qualitative factors (management quality, brand strength)

### What This System Doesn't Do

- **Predict future stock prices**: Provides valuation assessment, not price targets
- **Time market entry**: Doesn't consider technical analysis or timing
- **Replace due diligence**: Should be one tool among many
- **Account for macro factors**: Doesn't consider interest rates, economic cycles
- **Evaluate special situations**: Mergers, bankruptcies, restructurings need separate analysis

### Best Practices for Use

1. **Compare within sectors**: Don't compare tech to utilities
2. **Consider all components**: Don't focus only on overall score
3. **Understand the business**: Scoring system is a filter, not final answer
4. **Update regularly**: Markets change, scores become stale
5. **Use in context**: Combine with other research and analysis
6. **Verify data quality**: Check for anomalies or missing data

---

## Conclusion

The SVMP scoring methodology provides a systematic, data-driven approach to stock evaluation that:
- ✅ Fairly assesses stocks across different sectors and industries
- ✅ Combines multiple valuation perspectives (value, quality, growth, income)
- ✅ Uses appropriate methodologies for each metric (absolute, relative, hybrid, conditional)
- ✅ Based on current market data from authoritative sources
- ✅ Transparent and explainable scoring logic

This system is designed to identify potentially undervalued stocks with strong fundamentals, but should always be used as part of a comprehensive investment process that includes qualitative analysis, risk assessment, and portfolio management considerations.

---

**Last Updated**: November 2025  
**Version**: 1.0  
**Methodology**: Based on research and design decisions from October-November 2025
