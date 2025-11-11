# Stock Valuation Methodology Project (SVMP)

A comprehensive, data-driven stock evaluation system that scores stocks across four key dimensions: Value, Quality, Growth, and Dividend characteristics.

## 🎯 Project Overview

SVMP provides systematic stock scoring using a sophisticated methodology that combines:
- **Sector-Relative Comparisons**: Fair assessment across different industries
- **Absolute Thresholds**: Universal standards where appropriate
- **Conditional Logic**: Metrics applied only where relevant
- **Hybrid Approaches**: Best of both worlds for certain metrics

### Key Features

- ✅ **Comprehensive Scoring**: 22 financial metrics across 4 categories
- ✅ **Intelligent Methodologies**: Sector-relative, absolute, hybrid, and conditional approaches
- ✅ **Real-Time Data**: Integration with Yahoo Finance API
- ✅ **Professional Output**: JSON files with complete financial analysis
- ✅ **GUI Viewer**: Organized table display of all metrics and scores
- ✅ **Modular Design**: Separate scoring modules for easy maintenance

---

## 📊 Scoring System

### Component Scores & Weights

| Component | Weight | Metrics | Approach |
|-----------|--------|---------|----------|
| **VALUE Score** | 25% | 6 metrics | Hybrid (sector-relative + absolute) |
| **QUALITY Score** | 35% | 7 metrics | Sector-relative |
| **GROWTH Score** | 30% | 5 metrics | Sector-relative + maturity adjustments |
| **DIVIDEND Score** | 10% | 4 metrics | Hybrid (absolute + sector-relative) |

### Overall Score Formula

```
Overall Score = (Value × 0.25) + (Quality × 0.35) + (Growth × 0.30) + (Dividend × 0.10)
```

**Why Quality Weighs Most**: Long-term success is driven by sustainable competitive advantages and operational excellence, making quality the best predictor of future performance.

---

## 🗂️ Project Structure

```
SVMP/
├── stock_fetcher.py              # Main data fetching and scoring engine
├── stock_viewer.py               # GUI for viewing analyzed stocks
├── stock_analyzer.py             # Alternative analyzer (if needed)
├── launch_analyzer.bat           # Quick launch script
├── scoring_modules/              # Modular scoring system
│   ├── pe_sector_lookup.py      # P/E sector-relative scoring
│   ├── peg_hybrid_scoring.py    # PEG hybrid scoring
│   ├── pb_sector_scoring.py     # P/B conditional scoring
│   ├── ps_sector_scoring.py     # P/S sector-relative scoring
│   ├── ev_ebitda_scoring.py     # EV/EBITDA absolute scoring
│   ├── price_fcf_scoring.py     # Price/FCF absolute scoring
│   ├── quality_metrics_scoring.py   # Quality metrics scoring
│   ├── growth_metrics_scoring.py    # Growth with maturity adjustments
│   └── dividend_scoring.py      # Dividend hybrid scoring
├── Valued_Stocks/                # Output directory for JSON files
├── SCORING_METHODOLOGY.md        # Complete methodology documentation
├── PROJECT_STRUCTURE.md          # Technical documentation
├── stock_evaluator_guide.md     # Original guide (Hebrew)
└── stock_evaluator_template.json # JSON template structure
```

---

## 🚀 Getting Started

### Prerequisites

```bash
pip install yfinance pandas tkinter
```

### Basic Usage

#### 1. Fetch and Score a Stock

```bash
python stock_fetcher.py
```

**What it does**:
1. Prompts for a stock ticker (e.g., AAPL, MSFT, GOOGL)
2. Fetches data from Yahoo Finance API
3. Calculates 50+ financial metrics
4. Scores stock across 4 categories (22 metrics)
5. Saves complete analysis to JSON file

**Example Output**:
```
Fetching data for AAPL...

Calculating scores for AAPL...
  Calculating VALUE score...
  Calculating QUALITY score...
  Calculating GROWTH score...
  Calculating DIVIDEND score...
  Calculating OVERALL score...

✓ Scores calculated:
    VALUE:    78.5/100
    QUALITY:  92.3/100
    GROWTH:   68.2/100
    DIVIDEND: 45.0/100
    ─────────────────────
    OVERALL:  77.8/100

✓ Data saved to Valued_Stocks/AAPL_20251111.json
```

#### 2. View Analyzed Stocks

```bash
python stock_viewer.py
```

**Features**:
- Displays all analyzed stocks in organized tables
- Categories: Basic Info, Scores, Valuation, Profitability, Growth, Health, Cash Flow, Dividends
- Perfect column alignment with scrolling
- Easy comparison across multiple stocks

---

## 📖 Documentation

### Core Documents

1. **[SCORING_METHODOLOGY.md](SCORING_METHODOLOGY.md)** - Complete scoring methodology guide
   - Philosophy and design decisions
   - Detailed explanation of each metric
   - Sector-relative vs absolute approaches
   - Examples and thresholds
   - Data sources and update schedule

2. **[PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)** - Technical documentation
   - File organization
   - Code structure
   - Usage examples
   - Extension guide

3. **[stock_evaluator_guide.md](stock_evaluator_guide.md)** - Original comprehensive guide (Hebrew)
   - Financial metrics calculation formulas
   - Original scoring methodology
   - Data source guidance

---

## 💡 Key Methodology Highlights

### 1. Sector-Relative Scoring

Different industries have fundamentally different financial profiles:
- **Software**: 80% gross margin, 40% operating margin = normal
- **Grocery**: 20% gross margin, 3% operating margin = excellent
- **Banks**: 8-12% ROE = strong
- **Tech**: 25-35% ROE = normal

**Solution**: Compare each company against its sector peers, not absolute thresholds.

### 2. Conditional Metrics

Some metrics are only meaningful for certain business types:

**P/B Ratio**:
- ✅ Used for: Banks, Real Estate, Industrials (tangible assets matter)
- ❌ Skipped for: Software, Healthcare, Services (intangible value)

**Why**: Software company with P/B = 45 isn't "overvalued" - book value is simply irrelevant.

### 3. Hybrid Approaches

Best of both worlds:

**PEG Ratio**: Base thresholds (PEG < 1 = undervalued) adjusted for sector:
- Tech: Higher thresholds (expects 20% growth)
- Utilities: Lower thresholds (expects 4% growth)
- Result: Fair assessment across growth profiles

### 4. Maturity Adjustments

Growth expectations scaled by company size:
- **Startup** (<$2B): Expected to grow 2x sector rate
- **Growth Stage** ($2-50B): Expected to grow 1.3x sector rate
- **Mature** (>$50B): Expected to grow 0.8x sector rate

**Why**: Apple growing 8% is impressive; a startup growing 8% is concerning.

---

## 📈 Scoring Interpretation

### Overall Score Guide

| Score | Rating | Interpretation |
|-------|--------|----------------|
| 90-100 | Exceptional | Premium quality with attractive valuation |
| 80-89 | Excellent | Strong fundamentals, good entry point |
| 70-79 | Good | Solid company, fair valuation |
| 60-69 | Average | Okay but not compelling |
| 50-59 | Below Average | Concerns in multiple areas |
| <50 | Poor | Significant red flags |

### Component Balance Examples

**Growth Tech Stock** (Overall: 78)
- Value: 65 (high P/E but justified by growth)
- Quality: 95 (excellent margins)
- Growth: 88 (strong expansion)
- Dividend: 15 (minimal)

**Dividend Utility** (Overall: 72)
- Value: 78 (attractive valuation)
- Quality: 68 (solid operations)
- Growth: 45 (slow growth expected)
- Dividend: 95 (excellent yield)

---

## 🔧 Advanced Features

### Batch Processing

```python
import stock_fetcher

tickers = ['AAPL', 'MSFT', 'GOOGL', 'AMZN']

for ticker in tickers:
    try:
        data = stock_fetcher.get_stock_data(ticker)
        scored_data = stock_fetcher.calculate_scores(data)
        print(f"{ticker}: Overall Score = {scored_data['scores']['overall_score']}")
    except Exception as e:
        print(f"Error processing {ticker}: {e}")
```

### Direct Scoring Module Usage

```python
from scoring_modules.pe_sector_lookup import calculate_pe_score
from scoring_modules.quality_metrics_scoring import calculate_overall_quality_score

# Use individual scoring functions
pe_score = calculate_pe_score(stock_pe=32.5, reference_pe=40.0)
print(f"P/E Score: {pe_score['score']} - {pe_score['explanation']}")
```

---

## 📊 Data Sources

### Primary Sources (Updated Quarterly)

1. **NYU Stern School of Business** (January 2025)
   - P/E ratios by sector and industry
   - Comprehensive valuation metric averages

2. **FullRatio.com** (October 2025)
   - Industry-specific financial ratios
   - Detailed sector breakdowns

3. **Siblis Research** (July 2025)
   - Sector performance data
   - Market-wide averages

4. **Yahoo Finance API**
   - Real-time stock prices and data
   - Financial statements (quarterly/annual)
   - Historical performance

---

## ⚠️ Important Considerations

### What This System Does

✅ Provides systematic, data-driven stock evaluation  
✅ Identifies potentially undervalued quality companies  
✅ Offers fair comparison across sectors  
✅ Highlights strengths and weaknesses  
✅ Filters large stock universes efficiently  

### What This System Doesn't Do

❌ Predict future stock prices  
❌ Time market entry/exit  
❌ Replace comprehensive due diligence  
❌ Account for qualitative factors (management quality, brand strength)  
❌ Consider macro conditions or special situations  

### Best Practices

1. **Compare Within Sectors**: Don't compare tech stocks to utilities
2. **Use as a Filter**: Not a complete investment decision framework
3. **Verify Data**: Always check for anomalies or missing data
4. **Update Regularly**: Scores become stale as conditions change
5. **Combine with Other Research**: Use alongside qualitative analysis

---

## 🔄 Recent Updates (November 2025)

### Completed Features

✅ **Comprehensive Scoring System**
- All 4 component scores implemented (Value, Quality, Growth, Dividend)
- 22 financial metrics with sophisticated scoring logic
- Sector-relative, absolute, hybrid, and conditional approaches

✅ **Professional File Organization**
- Modular scoring_modules directory
- Clean separation of concerns
- Easy to maintain and extend

✅ **Complete Documentation**
- SCORING_METHODOLOGY.md with full methodology explanation
- PROJECT_STRUCTURE.md for technical details
- Inline code documentation

✅ **GUI Stock Viewer**
- Organized table display
- Perfect column alignment
- Scrolling support for multiple stocks
- All categories clearly separated

✅ **Automated Scoring**
- stock_fetcher.py automatically calculates all scores
- Saves comprehensive JSON with all data and scores
- Ready for batch processing

### Current Status

The SVMP system is **fully operational** with:
- ✅ Complete data fetching from Yahoo Finance
- ✅ All scoring modules implemented and tested
- ✅ Professional GUI for viewing results
- ✅ Comprehensive documentation
- ✅ JSON output with full financial data

---

## 🚧 Future Enhancements

Potential future additions:
- [ ] Batch processing interface
- [ ] Comparative ranking system
- [ ] Historical score tracking
- [ ] Visualization dashboards
- [ ] Excel export functionality
- [ ] Screening/filtering tools
- [ ] Portfolio analysis features
- [ ] API for programmatic access

---

## 📝 Version Control

### Git Repository

```bash
# Repository
https://github.com/RBenhGit/SVMP.git

# Common Commands
git status
git add .
git commit -m "Your commit message"
git push origin main
```

---

## 🤝 Contributing

This is a personal investment research project. If you'd like to suggest improvements:

1. Review the scoring methodology documentation
2. Test proposed changes with real stocks
3. Ensure changes maintain fairness across sectors
4. Document rationale for methodology adjustments

---

## 📄 License

This project is for personal use and educational purposes. Financial data is sourced from public APIs and databases. Always verify data accuracy before making investment decisions.

---

## 📧 Contact & Support

For questions about the methodology or implementation:
- Review [SCORING_METHODOLOGY.md](SCORING_METHODOLOGY.md) first
- Check [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) for technical details
- Refer to inline code documentation in scoring modules

---

## ⚖️ Disclaimer

This tool is for **research and educational purposes only**. It does not constitute financial advice. Always:
- Conduct your own research
- Consult with financial professionals
- Consider your risk tolerance
- Diversify your investments
- Understand that past performance doesn't guarantee future results

**The scoring system is a tool to assist analysis, not replace it.**

---

**Last Updated**: November 11, 2025  
**Version**: 1.0  
**Status**: Fully Operational  
**Python Version**: 3.8+
