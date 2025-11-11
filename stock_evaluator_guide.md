# מדריך מלא ליצירת מעריך מניות

## חלק 1: איסוף נתונים בסיסיים

### נתונים שצריך לשלוף מהדוחות הפיננסיים:

**Balance Sheet (מאזן):**
- Total Assets (סה"כ נכסים)
- Current Assets (נכסים שוטפים)
- Cash and Cash Equivalents (מזומנים ושווי מזומנים)
- Inventory (מלאי)
- Total Liabilities (סה"כ התחייבויות)
- Current Liabilities (התחייבויות שוטפות)
- Total Debt / Long-term Debt (חוב כולל / חוב לזמן ארוך)
- Short-term Debt (חוב לזמן קצר)
- Shareholders' Equity (הון עצמי)

**Income Statement (דוח רווח והפסד):**
- Revenue / Sales (הכנסות)
- Cost of Goods Sold - COGS (עלות מכר)
- Gross Profit (רווח גולמי)
- Operating Income / EBIT (רווח תפעולי)
- EBITDA (רווח תפעולי לפני פחת והפחתות)
- Interest Expense (הוצאות ריבית)
- Tax Expense (הוצאות מס)
- Net Income (רווח נקי)
- Earnings Per Share - EPS (רווח למניה)
- Shares Outstanding (מספר מניות במחזור)

**Cash Flow Statement (דוח תזרים מזומנים):**
- Operating Cash Flow (תזרים מזומנים מפעילות שוטפת)
- Capital Expenditures - CapEx (הוצאות הון)
- Free Cash Flow (תזרים מזומנים פנוי) - לפעמים מחושב

**נתונים נוספים:**
- Current Stock Price (מחיר מניה נוכחי)
- Market Capitalization (שווי שוק)
- Dividend Per Share (דיבידנד למניה)
- Beta (בטא)

---

## חלק 2: חישוב כל הפרמטרים

### מידע בסיסי:

**1. Market Cap (שווי שוק):**
```
Market Cap = Current Price × Shares Outstanding
```
*לרוב זמין ישירות*

**2. Enterprise Value (שווי ארגוני):**
```
EV = Market Cap + Total Debt - Cash
```

---

### יחסי הערכת שווי:

**3. P/E Ratio (Price to Earnings):**
```
P/E = Current Price / EPS
או
P/E = Market Cap / Net Income
```
*לרוב זמין ישירות*

**4. Forward P/E:**
```
Forward P/E = Current Price / Estimated Future EPS
```
*צריך תחזית EPS לשנה הבאה*

**5. PEG Ratio (Price/Earnings to Growth):**
```
PEG = P/E / EPS Growth Rate (%)
```
*דוגמה: P/E של 30, צמיחה של 15% → PEG = 30/15 = 2.0*

**6. P/B Ratio (Price to Book):**
```
P/B = Market Cap / Shareholders' Equity
או
P/B = Current Price / Book Value Per Share
```
*לרוב זמין ישירות*

**7. P/S Ratio (Price to Sales):**
```
P/S = Market Cap / Total Revenue
```
*לרוב זמין ישירות*

**8. EV/EBITDA:**
```
EV/EBITDA = Enterprise Value / EBITDA
```

**9. P/FCF (Price to Free Cash Flow):**
```
P/FCF = Market Cap / Free Cash Flow
```

---

### מדדי רווחיות:

**10. ROE (Return on Equity):**
```
ROE = (Net Income / Shareholders' Equity) × 100
```

**11. ROIC (Return on Invested Capital):**
```
NOPAT = Operating Income × (1 - Tax Rate)
Tax Rate = Tax Expense / Income Before Tax

Invested Capital = Total Assets - Current Liabilities - Cash
או
Invested Capital = Total Debt + Shareholders' Equity - Cash

ROIC = (NOPAT / Invested Capital) × 100
```

**12. ROCE (Return on Capital Employed):**
```
Capital Employed = Total Assets - Current Liabilities
או
Capital Employed = Shareholders' Equity + Long-term Debt

ROCE = (EBIT / Capital Employed) × 100
```

**13. Gross Margin (שולי רווח גולמי):**
```
Gross Margin = ((Revenue - COGS) / Revenue) × 100
או
Gross Margin = (Gross Profit / Revenue) × 100
```

**14. Operating Margin (שולי רווח תפעולי):**
```
Operating Margin = (Operating Income / Revenue) × 100
```

**15. Net Profit Margin (שולי רווח נקי):**
```
Net Margin = (Net Income / Revenue) × 100
```

**16. FCF Margin (שולי תזרים חופשי):**
```
FCF Margin = (Free Cash Flow / Revenue) × 100
```

---

### מדדי תזרים:

**17. Free Cash Flow (תזרים מזומנים פנוי):**
```
FCF = Operating Cash Flow - Capital Expenditures
```

**18. FCF Yield (תשואת תזרים חופשי):**
```
FCF Yield = (FCF / Market Cap) × 100
```

---

### מדדי צמיחה:

**19. Revenue Growth YoY (צמיחה בהכנסות שנתית):**
```
Revenue Growth YoY = ((Revenue_Current - Revenue_Previous) / Revenue_Previous) × 100
```

**20. Revenue Growth 3Y CAGR (צמיחה ממוצעת ל-3 שנים):**
```
CAGR = ((Revenue_Year3 / Revenue_Year0)^(1/3) - 1) × 100
```

**21. EPS Growth YoY:**
```
EPS Growth = ((EPS_Current - EPS_Previous) / EPS_Previous) × 100
```

**22. EPS Growth 3Y CAGR:**
```
EPS CAGR = ((EPS_Year3 / EPS_Year0)^(1/3) - 1) × 100
```

**23. FCF Growth YoY:**
```
FCF Growth = ((FCF_Current - FCF_Previous) / FCF_Previous) × 100
```

---

### מדדי חוב ויציבות:

**24. Debt to Equity (יחס חוב להון):**
```
D/E = Total Debt / Shareholders' Equity
```
*לרוב זמין ישירות*

**25. Current Ratio (יחס שוטף):**
```
Current Ratio = Current Assets / Current Liabilities
```
*לרוב זמין ישירות*

**26. Quick Ratio (יחס מהיר):**
```
Quick Ratio = (Current Assets - Inventory) / Current Liabilities
```

**27. Interest Coverage (כיסוי ריבית):**
```
Interest Coverage = EBIT / Interest Expense
```

**28. Cash to Debt Ratio:**
```
Cash/Debt = Cash and Cash Equivalents / Total Debt
```

---

### מדדי דיבידנד:

**29. Dividend Yield (תשואת דיבידנד):**
```
Dividend Yield = (Annual Dividend Per Share / Current Price) × 100
```
*לרוב זמין ישירות*

**30. Payout Ratio (יחס חלוקה):**
```
Payout Ratio = (Dividends Paid / Net Income) × 100
או
Payout Ratio = (Dividend Per Share / EPS) × 100
```

**31. Dividend Growth Rate:**
```
Div Growth = ((Current DPS - Previous DPS) / Previous DPS) × 100
```

---

## חלק 3: חישוב ציונים (Scores)

### Value Score (ציון שווי):

```
פרמטרים: P/E, PEG, P/B, P/S, EV/EBITDA, FCF Yield

לכל פרמטר, קבע ציון בין 0-100 לפי סולם:

P/E:
- < 15: 100
- 15-20: 80
- 20-25: 60
- 25-35: 40
- > 35: 20

PEG:
- < 1.0: 100
- 1.0-1.5: 85
- 1.5-2.0: 70
- 2.0-3.0: 50
- > 3.0: 20

P/B:
- < 1.5: 100
- 1.5-3.0: 80
- 3.0-5.0: 60
- 5.0-10.0: 40
- > 10.0: 20

EV/EBITDA:
- < 10: 100
- 10-15: 80
- 15-20: 60
- 20-25: 40
- > 25: 20

FCF Yield:
- > 8%: 100
- 6-8%: 85
- 4-6%: 70
- 2-4%: 50
- < 2%: 30

Value Score = ממוצע של כל הפרמטרים
```

### Quality Score (ציון איכות):

```
פרמטרים: ROE, ROIC, Net Margin, Debt/Equity, Current Ratio

ROE:
- > 20%: 100
- 15-20%: 80
- 10-15%: 60
- 5-10%: 40
- < 5%: 20

ROIC:
- > 15%: 100
- 10-15%: 80
- 7-10%: 60
- 4-7%: 40
- < 4%: 20

Net Margin:
- > 20%: 100
- 15-20%: 85
- 10-15%: 70
- 5-10%: 50
- < 5%: 30

Debt/Equity:
- < 0.3: 100
- 0.3-0.5: 85
- 0.5-1.0: 70
- 1.0-2.0: 50
- > 2.0: 20

Current Ratio:
- > 2.0: 100
- 1.5-2.0: 85
- 1.0-1.5: 70
- 0.5-1.0: 40
- < 0.5: 10

Quality Score = ממוצע של כל הפרמטרים
```

### Growth Score (ציון צמיחה):

```
פרמטרים: Revenue Growth, EPS Growth, FCF Growth

Revenue Growth YoY:
- > 20%: 100
- 15-20%: 85
- 10-15%: 70
- 5-10%: 50
- 0-5%: 30
- שלילי: 10

EPS Growth YoY:
- > 25%: 100
- 15-25%: 85
- 10-15%: 70
- 5-10%: 50
- 0-5%: 30
- שלילי: 10

FCF Growth YoY:
- > 20%: 100
- 10-20%: 80
- 5-10%: 60
- 0-5%: 40
- שלילי: 20

Growth Score = ממוצע של כל הפרמטרים
```

### Overall Score (ציון כולל):

```
Overall Score = (Value Score × 0.25) + 
                (Quality Score × 0.35) + 
                (Growth Score × 0.30) + 
                (Dividend Score × 0.10)

או התאם את המשקלות לפי העדפתך.
```

---

## חלק 4: תבנית JSON

```json
{
  "stock_screener": {
    "metadata": {
      "last_updated": "2025-11-08",
      "data_sources": ["Yahoo Finance", "Alpha Vantage", "Financial Statements"],
      "currency": "USD",
      "notes": "All percentages are represented as numbers (e.g., 15.5 = 15.5%)"
    },
    "stocks": [
      {
        "basic_info": {
          "ticker": "AAPL",
          "company_name": "Apple Inc.",
          "sector": "Technology",
          "industry": "Consumer Electronics",
          "market_cap_billions": 3200,
          "current_price": 185.50,
          "currency": "USD"
        },
        "valuation_ratios": {
          "pe_ratio": 32.5,
          "forward_pe": 30.2,
          "peg_ratio": 2.1,
          "pb_ratio": 52.3,
          "ps_ratio": 8.2,
          "ev_to_ebitda": 24.5,
          "price_to_fcf": 28.3
        },
        "profitability_metrics": {
          "roe_percent": 147.5,
          "roic_percent": 45.2,
          "roce_percent": 52.1,
          "gross_margin_percent": 43.8,
          "operating_margin_percent": 30.2,
          "net_profit_margin_percent": 25.3,
          "fcf_margin_percent": 27.5
        },
        "growth_metrics": {
          "revenue_growth_yoy_percent": 8.5,
          "revenue_growth_3y_cagr_percent": 10.2,
          "eps_growth_yoy_percent": 12.3,
          "eps_growth_3y_cagr_percent": 11.8,
          "fcf_growth_yoy_percent": 9.2
        },
        "financial_health": {
          "debt_to_equity": 1.8,
          "current_ratio": 1.0,
          "quick_ratio": 0.9,
          "interest_coverage": 35.2,
          "cash_to_debt_ratio": 0.4
        },
        "cash_flow": {
          "free_cash_flow_billions": 135,
          "fcf_yield_percent": 4.2,
          "operating_cash_flow_billions": 145,
          "capital_expenditures_billions": 10
        },
        "dividend_info": {
          "dividend_yield_percent": 0.5,
          "payout_ratio_percent": 15.3,
          "dividend_growth_rate_percent": 8.2,
          "annual_dividend_per_share": 0.93
        },
        "scores": {
          "overall_score": 85,
          "value_score": 78,
          "quality_score": 92,
          "growth_score": 86,
          "dividend_score": 60
        },
        "raw_financial_data": {
          "balance_sheet": {
            "total_assets": 352000000000,
            "current_assets": 135000000000,
            "cash_and_equivalents": 48000000000,
            "inventory": 6000000000,
            "total_liabilities": 290000000000,
            "current_liabilities": 130000000000,
            "total_debt": 110000000000,
            "short_term_debt": 15000000000,
            "long_term_debt": 95000000000,
            "shareholders_equity": 62000000000
          },
          "income_statement": {
            "revenue": 390000000000,
            "cost_of_goods_sold": 219000000000,
            "gross_profit": 171000000000,
            "operating_income": 118000000000,
            "ebitda": 131000000000,
            "interest_expense": 3400000000,
            "tax_expense": 16000000000,
            "net_income": 99000000000,
            "eps": 6.15,
            "shares_outstanding": 16100000000
          },
          "cash_flow_statement": {
            "operating_cash_flow": 145000000000,
            "capital_expenditures": 10000000000,
            "free_cash_flow": 135000000000
          }
        },
        "notes": "Strong brand, dominant market position, excellent margins"
      },
      {
        "basic_info": {
          "ticker": "MSFT",
          "company_name": "Microsoft Corporation",
          "sector": "Technology",
          "industry": "Software",
          "market_cap_billions": 2950,
          "current_price": 405.75,
          "currency": "USD"
        },
        "valuation_ratios": {
          "pe_ratio": 36.8,
          "forward_pe": 33.5,
          "peg_ratio": 1.9,
          "pb_ratio": 12.1,
          "ps_ratio": 13.5,
          "ev_to_ebitda": 22.8,
          "price_to_fcf": 31.2
        },
        "profitability_metrics": {
          "roe_percent": 42.3,
          "roic_percent": 35.8,
          "roce_percent": 38.5,
          "gross_margin_percent": 69.2,
          "operating_margin_percent": 42.5,
          "net_profit_margin_percent": 36.2,
          "fcf_margin_percent": 33.8
        },
        "growth_metrics": {
          "revenue_growth_yoy_percent": 15.2,
          "revenue_growth_3y_cagr_percent": 16.5,
          "eps_growth_yoy_percent": 18.5,
          "eps_growth_3y_cagr_percent": 17.2,
          "fcf_growth_yoy_percent": 14.3
        },
        "financial_health": {
          "debt_to_equity": 0.3,
          "current_ratio": 1.8,
          "quick_ratio": 1.6,
          "interest_coverage": 28.5,
          "cash_to_debt_ratio": 2.1
        },
        "cash_flow": {
          "free_cash_flow_billions": 112,
          "fcf_yield_percent": 3.8,
          "operating_cash_flow_billions": 125,
          "capital_expenditures_billions": 13
        },
        "dividend_info": {
          "dividend_yield_percent": 0.8,
          "payout_ratio_percent": 28.5,
          "dividend_growth_rate_percent": 10.5,
          "annual_dividend_per_share": 3.24
        },
        "scores": {
          "overall_score": 92,
          "value_score": 82,
          "quality_score": 98,
          "growth_score": 94,
          "dividend_score": 75
        },
        "raw_financial_data": {
          "balance_sheet": {
            "total_assets": 512000000000,
            "current_assets": 220000000000,
            "cash_and_equivalents": 105000000000,
            "inventory": 3000000000,
            "total_liabilities": 321000000000,
            "current_liabilities": 122000000000,
            "total_debt": 50000000000,
            "short_term_debt": 8000000000,
            "long_term_debt": 42000000000,
            "shareholders_equity": 191000000000
          },
          "income_statement": {
            "revenue": 245000000000,
            "cost_of_goods_sold": 75000000000,
            "gross_profit": 170000000000,
            "operating_income": 104000000000,
            "ebitda": 118000000000,
            "interest_expense": 3600000000,
            "tax_expense": 12000000000,
            "net_income": 88700000000,
            "eps": 11.85,
            "shares_outstanding": 7480000000
          },
          "cash_flow_statement": {
            "operating_cash_flow": 125000000000,
            "capital_expenditures": 13000000000,
            "free_cash_flow": 112000000000
          }
        },
        "notes": "Cloud growth driver, strong ecosystem, excellent profitability"
      }
    ],
    "scoring_methodology": {
      "overall_weights": {
        "value_score": 0.25,
        "quality_score": 0.35,
        "growth_score": 0.30,
        "dividend_score": 0.10
      },
      "value_scoring_criteria": {
        "pe_ratio": {
          "excellent": {"max": 15, "score": 100},
          "good": {"min": 15, "max": 20, "score": 80},
          "average": {"min": 20, "max": 25, "score": 60},
          "below_average": {"min": 25, "max": 35, "score": 40},
          "poor": {"min": 35, "score": 20}
        },
        "peg_ratio": {
          "excellent": {"max": 1.0, "score": 100},
          "good": {"min": 1.0, "max": 1.5, "score": 85},
          "average": {"min": 1.5, "max": 2.0, "score": 70},
          "below_average": {"min": 2.0, "max": 3.0, "score": 50},
          "poor": {"min": 3.0, "score": 20}
        }
      },
      "quality_scoring_criteria": {
        "roe": {
          "excellent": {"min": 20, "score": 100},
          "good": {"min": 15, "max": 20, "score": 80},
          "average": {"min": 10, "max": 15, "score": 60},
          "below_average": {"min": 5, "max": 10, "score": 40},
          "poor": {"max": 5, "score": 20}
        }
      },
      "growth_scoring_criteria": {
        "revenue_growth": {
          "excellent": {"min": 20, "score": 100},
          "good": {"min": 15, "max": 20, "score": 85},
          "average": {"min": 10, "max": 15, "score": 70},
          "below_average": {"min": 5, "max": 10, "score": 50},
          "poor": {"min": 0, "max": 5, "score": 30},
          "negative": {"max": 0, "score": 10}
        }
      }
    }
  }
}
```

---

## חלק 5: תהליך העבודה המומלץ

### שלב 1: איסוף נתונים
1. הגדר רשימת מניות (Tickers)
2. שלוף נתונים בסיסיים מ-API (Yahoo Finance / Alpha Vantage)
3. שלוף דוחות פיננסיים (Balance Sheet, Income Statement, Cash Flow)

### שלב 2: חישוב פרמטרים
1. חשב את כל היחסים הפיננסיים
2. חשב מדדי רווחיות
3. חשב מדדי צמיחה (השווה לתקופות קודמות)
4. חשב מדדי חוב ויציבות

### שלב 3: חישוב ציונים
1. הגדר סולמות ציון לכל פרמטר
2. חשב Value Score
3. חשב Quality Score
4. חשב Growth Score
5. חשב Overall Score

### שלב 4: ייצוא וניתוח
1. ייצא לטבלה (CSV/Excel)
2. סנן לפי ציונים
3. השווה מניות באותו מגזר
4. זהה הזדמנויות

---

## חלק 6: טיפים חשובים

**1. נורמליזציה לפי מגזר:**
- השווה P/E רק בתוך אותו מגזר
- טכנולוגיה יכולה להיות P/E 30-40
- בנקים בדרך כלל P/E 10-15

**2. התייחס לערכים חריגים:**
- P/E שלילי (הפסד) - אל תחשב או תן ציון 0
- Debt/Equity גבוה מאוד - בדוק אם זה בנק/חברת פיננסים

**3. בדוק עקביות:**
- צמיחה גבוהה לטווח קצר לא תמיד מתמשכת
- בדוק CAGR של 3-5 שנים

**4. תאריכי דוחות:**
- וודא שאתה משווה דוחות מאותה תקופה (Q1 vs Q1)
- שים לב לעונתיות

**5. מקורות נתונים מומלצים:**
- Yahoo Finance API
- Alpha Vantage
- Financial Modeling Prep
- IEX Cloud
- SEC EDGAR (לחברות אמריקאיות)
- TASE API (לחברות ישראליות)

---

## חלק 7: דוגמה לשימוש

### תרחיש: מעריך רוצה לנתח את AAPL

**שלב 1: איסוף נתונים**
```
Current Price: $185.50
Shares Outstanding: 16.1B
Market Cap: $2,987B
```

**שלב 2: שליפת דוחות**
```
Net Income (TTM): $99B
Revenue (TTM): $390B
Total Debt: $110B
Cash: $48B
Shareholders' Equity: $62B
```

**שלב 3: חישוב יחסים**
```
P/E = 2987 / 99 = 30.2
ROE = (99 / 62) × 100 = 159.7%
Debt/Equity = 110 / 62 = 1.77
```

**שלב 4: ציון**
```
P/E של 30.2 → ציון 42 (בטווח 25-35)
ROE של 159.7% → ציון 100 (מעולה)
Debt/Equity של 1.77 → ציון 52 (בינוני)

Value Score: 65
Quality Score: 90
Overall Score: 78
```

---

## סיכום

מדריך זה מספק את כל הכלים הדרושים לבניית מעריך מניות מקצועי. התאם את המשקלות והסולמות לפי סגנון ההשקעה שלך, והקפד לעדכן נתונים באופן קבוע.

בהצלחה!