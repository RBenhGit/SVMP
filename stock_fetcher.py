import yfinance as yf
import json
from datetime import datetime
import sys
import os
import traceback
import math
from tkinter import Tk, filedialog

# ============================================================================
# ROOT DIRECTORY CONFIGURATION
# ============================================================================
ROOT_DIR = r"C:\AsusWebStorage\ran@benhur.co\MySyncFolder\python\investingAnalysis\SVMP"

# Add scoring_modules to path
sys.path.insert(0, os.path.join(ROOT_DIR, 'scoring_modules'))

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


def select_output_folder():
    """Open a folder selection dialog for the user to choose where to save fetched stocks"""
    # Create a Tk root window (hidden)
    root = Tk()
    root.withdraw()  # Hide the main window
    root.attributes('-topmost', True)  # Bring dialog to front
    
    # Default to the Valued_Stocks folder in ROOT_DIR
    default_folder = os.path.join(ROOT_DIR, "Valued_Stocks")
    
    print("\n" + "="*70)
    print("SELECT OUTPUT FOLDER")
    print("="*70)
    print(f"Please select a folder to save the stock analysis...")
    print(f"Default: {default_folder}")
    
    # Open folder selection dialog
    folder_selected = filedialog.askdirectory(
        title="Select folder to save fetched stock data",
        initialdir=default_folder
    )
    
    root.destroy()  # Close the Tk instance
    
    if folder_selected:
        print(f"\n[OK] Selected folder: {folder_selected}")
        return folder_selected
    else:
        print(f"\n[INFO] No folder selected, using default: {default_folder}")
        return default_folder


def safe_get(dictionary, key, default=0):
    """Safely get a value from dictionary, handling None values"""
    value = dictionary.get(key, default)
    return value if value is not None else default


def safe_divide(numerator, denominator, default=0):
    """Safely divide two numbers, returning default if denominator is 0 or None"""
    try:
        if denominator is None or denominator == 0:
            return default
        if numerator is None:
            return default
        return numerator / denominator
    except:
        return default


def safe_int(value, default=0):
    """Safely convert value to integer, handling NaN, None, and errors"""
    try:
        if value is None:
            return default
        if isinstance(value, float) and math.isnan(value):
            return default
        return int(value)
    except (ValueError, TypeError, OverflowError):
        return default


def calculate_scores(stock_data):
    """Calculate all scores for a stock"""
    
    # Extract data for scoring
    sector = stock_data["basic_info"]["sector"]
    industry = stock_data["basic_info"]["industry"]
    market_cap = stock_data["basic_info"]["market_cap_billions"]
    
    valuation = stock_data["valuation_ratios"]
    profitability = stock_data["profitability_metrics"]
    growth = stock_data["growth_metrics"]
    dividend = stock_data["dividend_info"]
    
    print(f"\nCalculating scores for {stock_data['basic_info']['ticker']}...")
    
    # VALUE SCORE (25%)
    print("  Calculating VALUE score...")
    
    value_scores = {}
    
    # 1. P/E Ratio
    reference_pe = get_industry_pe(industry) if industry else get_sector_pe(sector)
    if not reference_pe:
        reference_pe = get_sector_pe(sector) if sector else 20.0
    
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
    
    # 3. P/B Ratio
    pb_check = should_use_pb(sector, industry)
    if pb_check["use_pb"]:
        pb_result = calculate_pb_score(valuation["pb_ratio"], sector=sector, industry=industry)
        value_scores["pb"] = pb_result["score"] if pb_result["score"] is not None else 0
        use_pb = True
    else:
        value_scores["pb"] = None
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
        weights = {"pe": 0.25, "peg": 0.20, "pb": 0.15, "ps": 0.15, "ev_ebitda": 0.15, "price_fcf": 0.10}
    else:
        weights = {"pe": 0.28, "peg": 0.22, "pb": 0.00, "ps": 0.18, "ev_ebitda": 0.18, "price_fcf": 0.14}
    
    value_score = 0
    total_weight = 0
    for metric, score in value_scores.items():
        if score is not None:
            value_score += score * weights[metric]
            total_weight += weights[metric]
    
    value_score = round(value_score / total_weight, 1) if total_weight > 0 else 0
    
    # QUALITY SCORE (35%)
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
    
    # GROWTH SCORE (30%)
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
    
    # DIVIDEND SCORE (10%)
    print("  Calculating DIVIDEND score...")
    
    dividend_metrics = {
        "dividend_yield_percent": dividend["dividend_yield_percent"],
        "payout_ratio_percent": dividend["payout_ratio_percent"],
        "dividend_growth_rate_percent": dividend["dividend_growth_rate_percent"],
        "consecutive_years_of_increases": 0
    }
    
    dividend_result = calculate_overall_dividend_score(dividend_metrics, sector=sector)
    dividend_score = dividend_result["overall_dividend_score"]
    
    # OVERALL SCORE (100%)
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
    
    print(f"\n[OK] Scores calculated:")
    print(f"    VALUE:    {value_score}/100")
    print(f"    QUALITY:  {quality_score}/100")
    print(f"    GROWTH:   {growth_score}/100")
    print(f"    DIVIDEND: {dividend_score}/100")
    print(f"    OVERALL:  {overall_score}/100")
    
    return stock_data


def get_stock_data(ticker):
    """Get stock data from Yahoo Finance"""
    
    print(f"\n[1/5] Connecting to Yahoo Finance for {ticker}...")
    
    try:
        stock = yf.Ticker(ticker)
        info = stock.info
        
        if not info or len(info) < 5:
            raise ValueError(
                f"Unable to fetch data for ticker '{ticker}'. "
                f"Please verify the ticker symbol is correct."
            )
        
        print(f"   [OK] Successfully connected (received {len(info)} data fields)")
        
    except Exception as e:
        raise Exception(
            f"Failed to fetch data from Yahoo Finance:\n"
            f"   Error: {str(e)}\n\n"
            f"Possible causes:\n"
            f"   - Invalid ticker symbol\n"
            f"   - No internet connection\n"
            f"   - Yahoo Finance API temporarily unavailable"
        )
    
    print(f"\n[2/5] Fetching financial statements...")
    
    try:
        balance_sheet = stock.balance_sheet
        income_stmt = stock.income_stmt
        cashflow = stock.cashflow
        
        print(f"   Balance Sheet: {'[OK] Available' if not balance_sheet.empty else '[WARN] Empty'}")
        print(f"   Income Statement: {'[OK] Available' if not income_stmt.empty else '[WARN] Empty'}")
        print(f"   Cash Flow: {'[OK] Available' if not cashflow.empty else '[WARN] Empty'}")
        
    except Exception as e:
        print(f"   [WARN] Could not fetch all financial statements: {e}")
        import pandas as pd
        balance_sheet = pd.DataFrame()
        income_stmt = pd.DataFrame()
        cashflow = pd.DataFrame()
    
    print(f"\n[3/5] Processing basic information...")
    
    market_cap = safe_get(info, 'marketCap', 0) / 1e9
    current_price = safe_get(info, 'currentPrice', 0)
    
    if current_price == 0:
        current_price = safe_get(info, 'regularMarketPrice', 0)
    
    print(f"   Company: {safe_get(info, 'longName', ticker)}")
    print(f"   Sector: {safe_get(info, 'sector', 'Unknown')}")
    print(f"   Price: ${current_price:.2f}")
    print(f"   Market Cap: ${market_cap:.2f}B")
    
    print(f"\n[4/5] Calculating financial metrics...")
    
    # Process financial statements
    if not balance_sheet.empty and not income_stmt.empty and not cashflow.empty:
        try:
            latest_bs = balance_sheet.iloc[:, 0]
            latest_is = income_stmt.iloc[:, 0]
            latest_cf = cashflow.iloc[:, 0]
            
            total_assets = safe_get(latest_bs, 'Total Assets', 0)
            current_assets = safe_get(latest_bs, 'Current Assets', 0)
            cash = safe_get(latest_bs, 'Cash And Cash Equivalents', 0)
            inventory = safe_get(latest_bs, 'Inventory', 0)
            total_liabilities = safe_get(latest_bs, 'Total Liabilities Net Minority Interest', 0)
            current_liabilities = safe_get(latest_bs, 'Current Liabilities', 0)
            total_debt = safe_get(latest_bs, 'Total Debt', 0)
            long_term_debt = safe_get(latest_bs, 'Long Term Debt', 0)
            short_term_debt = max(0, total_debt - long_term_debt) if total_debt and long_term_debt else 0
            shareholders_equity = safe_get(latest_bs, 'Stockholders Equity', 0)
            
            revenue = safe_get(latest_is, 'Total Revenue', 0)
            cogs = safe_get(latest_is, 'Cost Of Revenue', 0)
            gross_profit = safe_get(latest_is, 'Gross Profit', 0)
            operating_income = safe_get(latest_is, 'Operating Income', 0)
            ebitda = safe_get(latest_is, 'EBITDA', 0)
            interest_expense = abs(safe_get(latest_is, 'Interest Expense', 0))
            pretax_income = safe_get(latest_is, 'Pretax Income', 0)
            tax_expense = safe_get(latest_is, 'Tax Provision', 0)
            net_income = safe_get(latest_is, 'Net Income', 0)
            
            operating_cashflow = safe_get(latest_cf, 'Operating Cash Flow', 0)
            capex = abs(safe_get(latest_cf, 'Capital Expenditure', 0))
            fcf = operating_cashflow - capex
            
        except Exception as e:
            print(f"   [WARN] Error processing financial statements: {e}")
            total_assets = current_assets = cash = inventory = 0
            total_liabilities = current_liabilities = total_debt = shareholders_equity = 0
            long_term_debt = short_term_debt = 0
            revenue = cogs = gross_profit = operating_income = ebitda = 0
            interest_expense = tax_expense = net_income = pretax_income = 0
            operating_cashflow = capex = fcf = 0
    else:
        print(f"   [WARN] Financial statements not available - using info data only")
        total_assets = current_assets = cash = inventory = 0
        total_liabilities = current_liabilities = total_debt = shareholders_equity = 0
        long_term_debt = short_term_debt = 0
        revenue = cogs = gross_profit = operating_income = ebitda = 0
        interest_expense = tax_expense = net_income = pretax_income = 0
        operating_cashflow = capex = fcf = 0
    
    # Calculate all ratios
    pe_ratio = safe_get(info, 'trailingPE', 0)
    forward_pe = safe_get(info, 'forwardPE', 0)
    pb_ratio = safe_get(info, 'priceToBook', 0)
    ps_ratio = safe_get(info, 'priceToSalesTrailing12Months', 0)
    eps = safe_get(info, 'trailingEps', 0)
    
    earnings_growth = safe_get(info, 'earningsGrowth', 0) * 100 if safe_get(info, 'earningsGrowth') else 0
    peg_ratio = safe_divide(pe_ratio, earnings_growth, 0)
    
    enterprise_value = (market_cap * 1e9) + total_debt - cash
    ev_to_ebitda = safe_divide(enterprise_value, ebitda, 0)
    
    price_to_fcf = safe_divide(market_cap * 1e9, fcf, 0)
    
    # Profitability metrics
    roe = safe_divide(net_income, shareholders_equity, 0) * 100
    
    tax_rate = safe_divide(tax_expense, pretax_income, 0)
    nopat = operating_income * (1 - tax_rate)
    invested_capital = total_assets - current_liabilities - cash
    roic = safe_divide(nopat, invested_capital, 0) * 100
    
    capital_employed = total_assets - current_liabilities
    roce = safe_divide(operating_income, capital_employed, 0) * 100
    
    gross_margin = safe_divide(gross_profit, revenue, 0) * 100
    operating_margin = safe_divide(operating_income, revenue, 0) * 100
    net_margin = safe_divide(net_income, revenue, 0) * 100
    fcf_margin = safe_divide(fcf, revenue, 0) * 100
    
    # Financial health
    debt_to_equity = safe_divide(total_debt, shareholders_equity, 0)
    current_ratio = safe_divide(current_assets, current_liabilities, 0)
    quick_ratio = safe_divide(current_assets - inventory, current_liabilities, 0)
    interest_coverage = safe_divide(operating_income, interest_expense, 0)
    cash_to_debt = safe_divide(cash, total_debt, 0)
    
    # Cash flow
    fcf_yield = safe_divide(fcf, market_cap * 1e9, 0) * 100
    
    # Dividends
    dividend_yield = safe_get(info, 'dividendYield', 0) * 100 if safe_get(info, 'dividendYield') else 0
    payout_ratio = safe_get(info, 'payoutRatio', 0) * 100 if safe_get(info, 'payoutRatio') else 0
    annual_dividend = safe_get(info, 'dividendRate', 0)
    
    dividend_growth = 0
    try:
        dividends = stock.dividends
        if len(dividends) >= 2:
            recent_year = dividends[-12:].sum() if len(dividends) >= 12 else 0
            previous_year = dividends[-24:-12].sum() if len(dividends) >= 24 else 0
            if previous_year:
                dividend_growth = ((recent_year - previous_year) / previous_year * 100)
    except:
        pass
    
    # Growth metrics
    revenue_growth = safe_get(info, 'revenueGrowth', 0) * 100 if safe_get(info, 'revenueGrowth') else 0
    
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
    
    fcf_growth = 0
    if not cashflow.empty and cashflow.shape[1] >= 2:
        try:
            fcf_current_year = cashflow.iloc[:, 0]
            fcf_previous_year = cashflow.iloc[:, 1]
            
            ocf_current = safe_get(fcf_current_year, 'Operating Cash Flow', 0)
            capex_current = abs(safe_get(fcf_current_year, 'Capital Expenditure', 0))
            fcf_current = ocf_current - capex_current
            
            ocf_previous = safe_get(fcf_previous_year, 'Operating Cash Flow', 0)
            capex_previous = abs(safe_get(fcf_previous_year, 'Capital Expenditure', 0))
            fcf_previous = ocf_previous - capex_previous
            
            if fcf_previous:
                fcf_growth = ((fcf_current - fcf_previous) / abs(fcf_previous) * 100)
        except:
            pass
    
    print(f"   [OK] Calculated 20+ key metrics")
    
    print(f"\n[5/5] Building data structure...")
    
    # Build JSON structure
    stock_data = {
        "basic_info": {
            "ticker": ticker,
            "company_name": safe_get(info, 'longName', ticker),
            "sector": safe_get(info, 'sector', ''),
            "industry": safe_get(info, 'industry', ''),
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
                "total_assets": safe_int(total_assets),
                "current_assets": safe_int(current_assets),
                "cash_and_equivalents": safe_int(cash),
                "inventory": safe_int(inventory),
                "total_liabilities": safe_int(total_liabilities),
                "current_liabilities": safe_int(current_liabilities),
                "total_debt": safe_int(total_debt),
                "short_term_debt": safe_int(short_term_debt),
                "long_term_debt": safe_int(long_term_debt),
                "shareholders_equity": safe_int(shareholders_equity)
            },
            "income_statement": {
                "revenue": safe_int(revenue),
                "cost_of_goods_sold": safe_int(cogs),
                "gross_profit": safe_int(gross_profit),
                "operating_income": safe_int(operating_income),
                "ebitda": safe_int(ebitda),
                "interest_expense": safe_int(interest_expense),
                "tax_expense": safe_int(tax_expense),
                "net_income": safe_int(net_income),
                "eps": round(eps, 2),
                "shares_outstanding": safe_int(safe_get(info, 'sharesOutstanding', 0))
            },
            "cash_flow_statement": {
                "operating_cash_flow": safe_int(operating_cashflow),
                "capital_expenditures": safe_int(capex),
                "free_cash_flow": safe_int(fcf)
            }
        },
        "notes": ""
    }
    
    print(f"   [OK] Data structure complete")
    
    return stock_data


if __name__ == "__main__":
    import os
    
    print("=" * 70)
    print("SVMP - Stock Valuation Methodology Project")
    print("=" * 70)
    print(f"Root Directory: {ROOT_DIR}")
    
    ticker = input("\nEnter stock ticker: ").strip().upper()
    
    if not ticker:
        print("\n[ERROR] No ticker provided")
        sys.exit(1)
    
    # Let user select output folder
    output_dir = select_output_folder()
    
    print(f"\n{'='*70}")
    print(f"Fetching data for {ticker}...")
    print(f"{'='*70}")
    
    try:
        stock_data = get_stock_data(ticker)
        
        print(f"\n{'='*70}")
        print("Calculating comprehensive scores...")
        print(f"{'='*70}")
        stock_data = calculate_scores(stock_data)
        
        # Create output directory if it doesn't exist
        os.makedirs(output_dir, exist_ok=True)
        
        analysis_date = datetime.now().strftime("%Y%m%d")
        filename = os.path.join(output_dir, f"{ticker}_{analysis_date}.json")
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(stock_data, f, indent=2, ensure_ascii=False)
        
        print(f"\n{'='*70}")
        print(f"[SUCCESS] Data saved to:")
        print(f"  {filename}")
        print(f"{'='*70}\n")
        
    except Exception as e:
        print(f"\n{'='*70}")
        print(f"[ERROR] Failed to fetch data for {ticker}")
        print(f"{'='*70}")
        print(f"\n{str(e)}\n")
        print("Full error details:")
        print("-" * 70)
        traceback.print_exc()
        print("-" * 70)
        sys.exit(1)
