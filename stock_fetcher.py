import yfinance as yf
import json
from datetime import datetime
import sys
import os

# Add scoring_modules to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'scoring_modules'))

# Import all scoring modules
from pe_sector_lookup import calculate_pe_score, get_sector_pe, get_industry_pe
from peg_hybrid_scoring import calculate_peg_score
from pb_sector_scoring import calculate_pb_score, should_use_pb
from ps_sector_scoring import calculate_ps_score
from ev_ebitda_scoring import calculate_ev_ebitda_score
from price_fcf_scoring import calculate_price_fcf_score
from quality_metrics_scoring import calculate_overall_quality_score
from growth_metrics_scoring import calculate_overall_growth_score
from dividend_scoring import calculate_overall_dividend_score


def calculate_scores(stock_data):
    """
    Calculate all scores (VALUE, QUALITY, GROWTH, DIVIDEND) for a stock.
    
    Args:
        stock_data (dict): Stock data dictionary
        
    Returns:
        dict: Updated stock_data with scores calculated
    """
    # Extract data for scoring
    sector = stock_data["basic_info"]["sector"]
    industry = stock_data["basic_info"]["industry"]
    market_cap = stock_data["basic_info"]["market_cap_billions"]
    
    valuation = stock_data["valuation_ratios"]
    profitability = stock_data["profitability_metrics"]
    growth = stock_data["growth_metrics"]
    dividend = stock_data["dividend_info"]
    
    print(f"\nCalculating scores for {stock_data['basic_info']['ticker']}...")
    
    # ===================
    # VALUE SCORE (25%)
    # ===================
    print("  Calculating VALUE score...")
    
    value_scores = {}
    
    # 1. P/E Ratio (check if we should use sector or industry)
    reference_pe = get_industry_pe(industry) if industry else get_sector_pe(sector)
    if not reference_pe:
        reference_pe = get_sector_pe(sector) if sector else 20.0  # Market default
    
    pe_result = calculate_pe_score(valuation["pe_ratio"], reference_pe)
    value_scores["pe"] = pe_result["score"]
    
    # 2. PEG Ratio
    peg_result = calculate_peg_score(
        valuation["peg_ratio"], 
        sector=sector, 
        industry=industry,
        growth_rate=growth["eps_growth_yoy_percent"]
    )
    value_scores["peg"] = peg_result["score"]
    
    # 3. P/B Ratio (check if applicable for this sector)
    pb_check = should_use_pb(sector, industry)
    if pb_check["use_pb"]:
        pb_result = calculate_pb_score(valuation["pb_ratio"], sector=sector, industry=industry)
        value_scores["pb"] = pb_result["score"] if pb_result["score"] is not None else 0
        use_pb = True
    else:
        value_scores["pb"] = None  # Not applicable
        use_pb = False
    
    # 4. P/S Ratio
    ps_result = calculate_ps_score(valuation["ps_ratio"], sector=sector, industry=industry)
    value_scores["ps"] = ps_result["score"]
    
    # 5. EV/EBITDA
    ev_ebitda_result = calculate_ev_ebitda_score(valuation["ev_to_ebitda"], sector=sector, industry=industry)
    value_scores["ev_ebitda"] = ev_ebitda_result["score"] if ev_ebitda_result.get("use_ev_ebitda") else 0
    
    # 6. Price/FCF
    price_fcf_result = calculate_price_fcf_score(valuation["price_to_fcf"], sector=sector, industry=industry)
    value_scores["price_fcf"] = price_fcf_result["score"]
    
    # Calculate weighted VALUE score
    if use_pb:
        # Use all 6 metrics
        weights = {
            "pe": 0.25,
            "peg": 0.20,
            "pb": 0.15,
            "ps": 0.15,
            "ev_ebitda": 0.15,
            "price_fcf": 0.10
        }
    else:
        # Skip P/B, redistribute weight
        weights = {
            "pe": 0.28,
            "peg": 0.22,
            "pb": 0.00,
            "ps": 0.18,
            "ev_ebitda": 0.18,
            "price_fcf": 0.14
        }
    
    value_score = 0
    total_weight = 0
    for metric, score in value_scores.items():
        if score is not None:
            value_score += score * weights[metric]
            total_weight += weights[metric]
    
    value_score = round(value_score / total_weight, 1) if total_weight > 0 else 0
    
    # ===================
    # QUALITY SCORE (35%)
    # ===================
    print("  Calculating QUALITY score...")
    
    quality_metrics = {
        "roe": profitability["roe_percent"],
        "roic": profitability["roic_percent"],
        "roce": profitability["roce_percent"],
        "gross_margin": profitability["gross_margin_percent"],
        "operating_margin": profitability["operating_margin_percent"],
        "net_margin": profitability["net_profit_margin_percent"],
        "fcf_margin": profitability["fcf_margin_percent"]
    }
    
    quality_result = calculate_overall_quality_score(quality_metrics, sector=sector, industry=industry)
    quality_score = quality_result["overall_quality_score"]
    
    # ===================
    # GROWTH SCORE (30%)
    # ===================
    print("  Calculating GROWTH score...")
    
    growth_metrics = {
        "revenue_growth_yoy_percent": growth["revenue_growth_yoy_percent"],
        "revenue_growth_3y_cagr_percent": growth["revenue_growth_3y_cagr_percent"],
        "eps_growth_yoy_percent": growth["eps_growth_yoy_percent"],
        "eps_growth_3y_cagr_percent": growth["eps_growth_3y_cagr_percent"],
        "fcf_growth_yoy_percent": growth["fcf_growth_yoy_percent"]
    }
    
    growth_result = calculate_overall_growth_score(
        growth_metrics, 
        sector=sector, 
        industry=industry,
        market_cap_billions=market_cap
    )
    growth_score = growth_result["overall_growth_score"]
    
    # ===================
    # DIVIDEND SCORE (10%)
    # ===================
    print("  Calculating DIVIDEND score...")
    
    dividend_metrics = {
        "dividend_yield_percent": dividend["dividend_yield_percent"],
        "payout_ratio_percent": dividend["payout_ratio_percent"],
        "dividend_growth_rate_percent": dividend["dividend_growth_rate_percent"],
        "consecutive_years_of_increases": 0  # TODO: This needs historical dividend data
    }
    
    dividend_result = calculate_overall_dividend_score(dividend_metrics, sector=sector)
    dividend_score = dividend_result["overall_dividend_score"]
    
    # ===================
    # OVERALL SCORE (100%)
    # ===================
    print("  Calculating OVERALL score...")
    
    overall_score = (
        value_score * 0.25 +
        quality_score * 0.35 +
        growth_score * 0.30 +
        dividend_score * 0.10
    )
    overall_score = round(overall_score, 1)
    
    # Update scores in stock_data
    stock_data["scores"] = {
        "overall_score": overall_score,
        "value_score": value_score,
        "quality_score": quality_score,
        "growth_score": growth_score,
        "dividend_score": dividend_score
    }
    
    print(f"\n✓ Scores calculated:")
    print(f"    VALUE:    {value_score}/100")
    print(f"    QUALITY:  {quality_score}/100")
    print(f"    GROWTH:   {growth_score}/100")
    print(f"    DIVIDEND: {dividend_score}/100")
    print(f"    ─────────────────────")
    print(f"    OVERALL:  {overall_score}/100")
    
    return stock_data


def get_stock_data(ticker):
    """Get stock data from Yahoo Finance and fill JSON structure"""
    
    # Get stock info
    stock = yf.Ticker(ticker)
    info = stock.info
    
    # Get financial statements
    balance_sheet = stock.balance_sheet
    income_stmt = stock.income_stmt
    cashflow = stock.cashflow
    
    # Basic calculations
    market_cap = info.get('marketCap', 0) / 1e9
    current_price = info.get('currentPrice', 0)
    
    # Get values from latest financial statements
    if not balance_sheet.empty and not income_stmt.empty and not cashflow.empty:
        latest_bs = balance_sheet.iloc[:, 0]
        latest_is = income_stmt.iloc[:, 0]
        latest_cf = cashflow.iloc[:, 0]
        
        total_assets = latest_bs.get('Total Assets', 0)
        current_assets = latest_bs.get('Current Assets', 0)
        cash = latest_bs.get('Cash And Cash Equivalents', 0)
        inventory = latest_bs.get('Inventory', 0)
        total_liabilities = latest_bs.get('Total Liabilities Net Minority Interest', 0)
        current_liabilities = latest_bs.get('Current Liabilities', 0)
        total_debt = latest_bs.get('Total Debt', 0)
        long_term_debt = latest_bs.get('Long Term Debt', 0)
        short_term_debt = total_debt - long_term_debt if total_debt and long_term_debt else 0
        shareholders_equity = latest_bs.get('Stockholders Equity', 0)
        
        revenue = latest_is.get('Total Revenue', 0)
        cogs = latest_is.get('Cost Of Revenue', 0)
        gross_profit = latest_is.get('Gross Profit', 0)
        operating_income = latest_is.get('Operating Income', 0)
        ebitda = latest_is.get('EBITDA', 0)
        interest_expense = abs(latest_is.get('Interest Expense', 0))
        pretax_income = latest_is.get('Pretax Income', 0)
        tax_expense = latest_is.get('Tax Provision', 0)
        net_income = latest_is.get('Net Income', 0)
        
        operating_cashflow = latest_cf.get('Operating Cash Flow', 0)
        capex = abs(latest_cf.get('Capital Expenditure', 0))
        fcf = operating_cashflow - capex
    else:
        total_assets = current_assets = cash = inventory = 0
        total_liabilities = current_liabilities = total_debt = shareholders_equity = 0
        long_term_debt = short_term_debt = 0
        revenue = cogs = gross_profit = operating_income = ebitda = 0
        interest_expense = tax_expense = net_income = pretax_income = 0
        operating_cashflow = capex = fcf = 0
    
    # Calculate ratios
    pe_ratio = info.get('trailingPE', 0)
    forward_pe = info.get('forwardPE', 0)
    pb_ratio = info.get('priceToBook', 0)
    ps_ratio = info.get('priceToSalesTrailing12Months', 0)
    eps = info.get('trailingEps', 0)
    
    # Calculate PEG Ratio
    earnings_growth = info.get('earningsGrowth', 0) * 100 if info.get('earningsGrowth') else 0
    peg_ratio = (pe_ratio / earnings_growth) if pe_ratio and earnings_growth else 0
    
    # Calculate EV/EBITDA
    enterprise_value = (market_cap * 1e9) + total_debt - cash
    ev_to_ebitda = (enterprise_value / ebitda) if ebitda else 0
    
    # Calculate P/FCF
    price_to_fcf = ((market_cap * 1e9) / fcf) if fcf else 0
    
    # Calculate profitability metrics
    roe = (net_income / shareholders_equity * 100) if shareholders_equity else 0
    
    # Calculate ROIC
    tax_rate = (tax_expense / pretax_income) if pretax_income else 0
    nopat = operating_income * (1 - tax_rate)
    invested_capital = total_assets - current_liabilities - cash
    roic = (nopat / invested_capital * 100) if invested_capital else 0
    
    # Calculate ROCE
    capital_employed = total_assets - current_liabilities
    roce = (operating_income / capital_employed * 100) if capital_employed else 0
    
    gross_margin = (gross_profit / revenue * 100) if revenue else 0
    operating_margin = (operating_income / revenue * 100) if revenue else 0
    net_margin = (net_income / revenue * 100) if revenue else 0
    fcf_margin = (fcf / revenue * 100) if revenue else 0
    
    # Financial health
    debt_to_equity = (total_debt / shareholders_equity) if shareholders_equity else 0
    current_ratio = (current_assets / current_liabilities) if current_liabilities else 0
    quick_ratio = ((current_assets - inventory) / current_liabilities) if current_liabilities else 0
    interest_coverage = (operating_income / interest_expense) if interest_expense else 0
    cash_to_debt = (cash / total_debt) if total_debt else 0
    
    # Cash flow metrics
    fcf_yield = (fcf / (market_cap * 1e9) * 100) if market_cap else 0
    
    # Dividend info
    dividend_yield = info.get('dividendYield', 0) * 100 if info.get('dividendYield') else 0
    payout_ratio = info.get('payoutRatio', 0) * 100 if info.get('payoutRatio') else 0
    annual_dividend = info.get('dividendRate', 0)
    
    # Calculate dividend growth (if historical data available)
    dividends = stock.dividends
    dividend_growth = 0
    if len(dividends) >= 2:
        recent_year = dividends[-12:].sum() if len(dividends) >= 12 else 0
        previous_year = dividends[-24:-12].sum() if len(dividends) >= 24 else 0
        if previous_year:
            dividend_growth = ((recent_year - previous_year) / previous_year * 100)
    
    # Growth metrics
    revenue_growth = info.get('revenueGrowth', 0) * 100 if info.get('revenueGrowth') else 0
    
    # Calculate 3Y CAGR for revenue and EPS (if historical data available)
    revenue_3y_cagr = 0
    eps_3y_cagr = 0
    
    if not income_stmt.empty and income_stmt.shape[1] >= 4:
        try:
            revenue_current = income_stmt.iloc[0, 0] if 'Total Revenue' in income_stmt.index else 0
            revenue_3y_ago = income_stmt.iloc[0, 3] if 'Total Revenue' in income_stmt.index else 0
            if revenue_current and revenue_3y_ago:
                revenue_3y_cagr = ((revenue_current / revenue_3y_ago) ** (1/3) - 1) * 100
        except:
            pass
    
    # Calculate FCF Growth
    fcf_growth = 0
    if not cashflow.empty and cashflow.shape[1] >= 2:
        try:
            fcf_current_year = cashflow.iloc[:, 0]
            fcf_previous_year = cashflow.iloc[:, 1]
            
            ocf_current = fcf_current_year.get('Operating Cash Flow', 0)
            capex_current = abs(fcf_current_year.get('Capital Expenditure', 0))
            fcf_current = ocf_current - capex_current
            
            ocf_previous = fcf_previous_year.get('Operating Cash Flow', 0)
            capex_previous = abs(fcf_previous_year.get('Capital Expenditure', 0))
            fcf_previous = ocf_previous - capex_previous
            
            if fcf_previous:
                fcf_growth = ((fcf_current - fcf_previous) / abs(fcf_previous) * 100)
        except:
            pass
    
    # Build JSON structure
    stock_data = {
        "basic_info": {
            "ticker": ticker,
            "company_name": info.get('longName', ''),
            "sector": info.get('sector', ''),
            "industry": info.get('industry', ''),
            "market_cap_billions": round(market_cap, 2),
            "current_price": round(current_price, 2),
            "currency": "USD"
        },
        "valuation_ratios": {
            "pe_ratio": round(pe_ratio, 2) if pe_ratio else 0,
            "forward_pe": round(forward_pe, 2) if forward_pe else 0,
            "peg_ratio": round(peg_ratio, 2) if peg_ratio else 0,
            "pb_ratio": round(pb_ratio, 2) if pb_ratio else 0,
            "ps_ratio": round(ps_ratio, 2) if ps_ratio else 0,
            "ev_to_ebitda": round(ev_to_ebitda, 2) if ev_to_ebitda else 0,
            "price_to_fcf": round(price_to_fcf, 2) if price_to_fcf else 0
        },
        "profitability_metrics": {
            "roe_percent": round(roe, 2),
            "roic_percent": round(roic, 2),
            "roce_percent": round(roce, 2),
            "gross_margin_percent": round(gross_margin, 2),
            "operating_margin_percent": round(operating_margin, 2),
            "net_profit_margin_percent": round(net_margin, 2),
            "fcf_margin_percent": round(fcf_margin, 2)
        },
        "growth_metrics": {
            "revenue_growth_yoy_percent": round(revenue_growth, 2),
            "revenue_growth_3y_cagr_percent": round(revenue_3y_cagr, 2),
            "eps_growth_yoy_percent": round(earnings_growth, 2),
            "eps_growth_3y_cagr_percent": round(eps_3y_cagr, 2),
            "fcf_growth_yoy_percent": round(fcf_growth, 2)
        },
        "financial_health": {
            "debt_to_equity": round(debt_to_equity, 2),
            "current_ratio": round(current_ratio, 2),
            "quick_ratio": round(quick_ratio, 2),
            "interest_coverage": round(interest_coverage, 2),
            "cash_to_debt_ratio": round(cash_to_debt, 2)
        },
        "cash_flow": {
            "free_cash_flow_billions": round(fcf / 1e9, 2),
            "fcf_yield_percent": round(fcf_yield, 2),
            "operating_cash_flow_billions": round(operating_cashflow / 1e9, 2),
            "capital_expenditures_billions": round(capex / 1e9, 2)
        },
        "dividend_info": {
            "dividend_yield_percent": round(dividend_yield, 2),
            "payout_ratio_percent": round(payout_ratio, 2),
            "dividend_growth_rate_percent": round(dividend_growth, 2),
            "annual_dividend_per_share": round(annual_dividend, 2) if annual_dividend else 0
        },
        "scores": {
            "overall_score": 0,
            "value_score": 0,
            "quality_score": 0,
            "growth_score": 0,
            "dividend_score": 0
        },
        "raw_financial_data": {
            "balance_sheet": {
                "total_assets": int(total_assets),
                "current_assets": int(current_assets),
                "cash_and_equivalents": int(cash),
                "inventory": int(inventory),
                "total_liabilities": int(total_liabilities),
                "current_liabilities": int(current_liabilities),
                "total_debt": int(total_debt),
                "short_term_debt": int(short_term_debt),
                "long_term_debt": int(long_term_debt),
                "shareholders_equity": int(shareholders_equity)
            },
            "income_statement": {
                "revenue": int(revenue),
                "cost_of_goods_sold": int(cogs),
                "gross_profit": int(gross_profit),
                "operating_income": int(operating_income),
                "ebitda": int(ebitda),
                "interest_expense": int(interest_expense),
                "tax_expense": int(tax_expense),
                "net_income": int(net_income),
                "eps": round(eps, 2),
                "shares_outstanding": int(info.get('sharesOutstanding', 0))
            },
            "cash_flow_statement": {
                "operating_cash_flow": int(operating_cashflow),
                "capital_expenditures": int(capex),
                "free_cash_flow": int(fcf)
            }
        },
        "notes": ""
    }
    
    return stock_data


if __name__ == "__main__":
    import os
    
    ticker = input("Enter stock ticker: ").upper()
    
    print(f"\nFetching data for {ticker}...")
    try:
        stock_data = get_stock_data(ticker)
        
        # Calculate scores
        stock_data = calculate_scores(stock_data)
        
        # Save to JSON file in the specified directory
        output_dir = r"C:\AsusWebStorage\ran@benhur.co\MySyncFolder\python\investingAnalysis\SVMP\Valued_Stocks"
        os.makedirs(output_dir, exist_ok=True)
        
        # Include analysis date in filename
        analysis_date = datetime.now().strftime("%Y%m%d")
        filename = os.path.join(output_dir, f"{ticker}_{analysis_date}.json")
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(stock_data, f, indent=2, ensure_ascii=False)
        
        print(f"\n✓ Data saved to {filename}")
        
    except Exception as e:
        print(f"\n✗ Error: {e}")
        import traceback
        traceback.print_exc()
