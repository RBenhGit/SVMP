"""
Price to FCF (Free Cash Flow) Absolute Threshold Scoring System
Data sources: Market analysis, valuation research
Last updated: November 2025

Price/FCF = Market Capitalization / Free Cash Flow
- Free Cash Flow = Operating Cash Flow - Capital Expenditures
- Lower Price/FCF indicates better value (paying less per dollar of cash generation)
- FCF is harder to manipulate than earnings, making it a reliable valuation metric
"""

# Absolute Price/FCF Scoring Thresholds
# These apply across all sectors
PRICE_FCF_THRESHOLDS = {
    "excellent": {
        "max": 15,
        "score": 100,
        "description": "Price/FCF < 15 - Exceptional value, strong cash generation"
    },
    "good": {
        "min": 15,
        "max": 20,
        "score": 85,
        "description": "Price/FCF 15-20 - Good value, healthy cash flow"
    },
    "average": {
        "min": 20,
        "max": 25,
        "score": 70,
        "description": "Price/FCF 20-25 - Fair value, reasonable cash generation"
    },
    "below_average": {
        "min": 25,
        "max": 35,
        "score": 50,
        "description": "Price/FCF 25-35 - Somewhat expensive relative to cash flow"
    },
    "poor": {
        "min": 35,
        "max": 50,
        "score": 30,
        "description": "Price/FCF 35-50 - Expensive, weak cash generation"
    },
    "very_poor": {
        "min": 50,
        "score": 10,
        "description": "Price/FCF > 50 - Very expensive, minimal cash generation"
    }
}

# Special cases
PRICE_FCF_SPECIAL_CASES = {
    "negative_fcf": {
        "score": 0,
        "description": "Negative FCF - company is consuming cash (capex exceeds operating cash flow)"
    },
    "very_low": {
        "threshold": 10,
        "bonus": 10,
        "max_score": 100,
        "description": "Price/FCF < 10 is exceptionally low - potential deep value"
    },
    "extreme_high": {
        "threshold": 100,
        "max_score": 10,
        "description": "Price/FCF > 100 is extreme - capped at 10 points"
    }
}

# Sector context for Price/FCF (for reference and interpretation)
# Helps understand if a multiple is good/bad in sector context
SECTOR_PRICE_FCF_CONTEXT = {
    "Technology": {
        "typical_range": "20-40",
        "average": 28,
        "note": "Software companies generate strong FCF with minimal capex",
        "interpretation": "High multiples acceptable for high-growth, asset-light businesses"
    },
    "Communication Services": {
        "typical_range": "12-20",
        "average": 15,
        "note": "Media companies have moderate capex and stable cash flows",
        "interpretation": "Near market average, content investments can impact FCF"
    },
    "Consumer Discretionary": {
        "typical_range": "15-30",
        "average": 20,
        "note": "Varies by sub-sector - retail higher capex, e-commerce lower",
        "interpretation": "Wide range depending on business model"
    },
    "Consumer Staples": {
        "typical_range": "18-25",
        "average": 22,
        "note": "Stable FCF but moderate capex for production/distribution",
        "interpretation": "Premium multiples for stability and predictability"
    },
    "Energy": {
        "typical_range": "8-15",
        "average": 10,
        "note": "High capex needs reduce FCF, cyclical cash flows",
        "interpretation": "Lower multiples due to capital intensity and commodity risk"
    },
    "Financials": {
        "typical_range": "10-18",
        "average": 13,
        "note": "Banks have different FCF dynamics due to lending business",
        "interpretation": "FCF analysis more complex for financial institutions"
    },
    "Health Care": {
        "typical_range": "15-30",
        "average": 22,
        "note": "Pharma generates strong FCF, biotech often negative",
        "interpretation": "Wide range - established pharma vs growth biotech"
    },
    "Industrials": {
        "typical_range": "12-25",
        "average": 17,
        "note": "Moderate to high capex for equipment and facilities",
        "interpretation": "Capital intensity varies widely by sub-sector"
    },
    "Materials": {
        "typical_range": "8-18",
        "average": 12,
        "note": "High capex for mining/production facilities",
        "interpretation": "Lower multiples reflect capital intensity and cyclicality"
    },
    "Real Estate": {
        "typical_range": "15-25",
        "average": 20,
        "note": "REITs have high capex for property maintenance",
        "interpretation": "FFO/AFFO more relevant than FCF for REITs"
    },
    "Utilities": {
        "typical_range": "10-18",
        "average": 14,
        "note": "Very high capex for infrastructure, but stable FCF",
        "interpretation": "Capital intensive but predictable cash generation"
    }
}

# Industries with unique FCF characteristics
PRICE_FCF_SECTOR_NOTES = {
    "High FCF Generators": {
        "industries": ["Software", "Internet Services", "Media", "Tobacco"],
        "note": "Low capex, high margins, strong FCF conversion"
    },
    "Capital Intensive": {
        "industries": ["Utilities", "Energy", "Materials", "Telecom Infrastructure"],
        "note": "High capex reduces FCF, lower multiples expected"
    },
    "Growth/Reinvestment": {
        "industries": ["Biotech", "High-Growth Tech", "Emerging Markets"],
        "note": "Reinvesting in growth, FCF may be temporarily depressed"
    },
    "Cyclical FCF": {
        "industries": ["Auto", "Airlines", "Commodity Producers"],
        "note": "FCF varies significantly with economic cycles"
    }
}


def get_sector_price_fcf_context(sector_name):
    """
    Get contextual information about typical Price/FCF ranges for a sector.
    
    Args:
        sector_name (str): Name of the sector
        
    Returns:
        dict: Sector context information, or None if not found
    """
    return SECTOR_PRICE_FCF_CONTEXT.get(sector_name)


def calculate_price_fcf_score(price_fcf, sector=None, industry=None):
    """
    Calculate Price/FCF score using absolute thresholds.
    
    Args:
        price_fcf (float): The stock's Price/FCF ratio
        sector (str, optional): Sector name for context
        industry (str, optional): Industry name for more specific context
        
    Returns:
        dict: Dictionary containing score, category, explanation, and sector context
    """
    # Handle special cases
    if price_fcf is None or price_fcf < 0:
        return {
            "score": PRICE_FCF_SPECIAL_CASES["negative_fcf"]["score"],
            "category": "negative",
            "explanation": "Negative FCF - company is consuming cash (capex > operating cash flow)",
            "use_price_fcf": True,
            "warning": "Negative FCF may indicate growth investments or financial stress"
        }
    
    # Get sector context for interpretation
    sector_context = None
    context_note = ""
    if sector:
        sector_context = get_sector_price_fcf_context(sector)
        if sector_context:
            sector_avg = sector_context["average"]
            if price_fcf < sector_avg * 0.8:
                context_note = f" (well below {sector} sector average of {sector_avg})"
            elif price_fcf > sector_avg * 1.3:
                context_note = f" (above {sector} sector average of {sector_avg})"
            else:
                context_note = f" (near {sector} sector average of {sector_avg})"
    
    # Very low Price/FCF (exceptional value)
    if price_fcf < PRICE_FCF_SPECIAL_CASES["very_low"]["threshold"]:
        base_score = PRICE_FCF_THRESHOLDS["excellent"]["score"]
        bonus = PRICE_FCF_SPECIAL_CASES["very_low"]["bonus"]
        final_score = min(base_score + bonus, PRICE_FCF_SPECIAL_CASES["very_low"]["max_score"])
        return {
            "score": final_score,
            "category": "excellent_plus",
            "explanation": f"Price/FCF = {price_fcf:.1f} is exceptionally low (< 10) - strong cash generator{context_note}",
            "use_price_fcf": True,
            "sector_context": sector_context
        }
    
    # Excellent
    if price_fcf <= PRICE_FCF_THRESHOLDS["excellent"]["max"]:
        return {
            "score": PRICE_FCF_THRESHOLDS["excellent"]["score"],
            "category": "excellent",
            "explanation": f"Price/FCF = {price_fcf:.1f} is excellent (< 15) - strong value{context_note}",
            "use_price_fcf": True,
            "sector_context": sector_context
        }
    
    # Good
    if PRICE_FCF_THRESHOLDS["good"]["min"] < price_fcf <= PRICE_FCF_THRESHOLDS["good"]["max"]:
        return {
            "score": PRICE_FCF_THRESHOLDS["good"]["score"],
            "category": "good",
            "explanation": f"Price/FCF = {price_fcf:.1f} is good (15-20) - decent value{context_note}",
            "use_price_fcf": True,
            "sector_context": sector_context
        }
    
    # Average
    if PRICE_FCF_THRESHOLDS["average"]["min"] < price_fcf <= PRICE_FCF_THRESHOLDS["average"]["max"]:
        return {
            "score": PRICE_FCF_THRESHOLDS["average"]["score"],
            "category": "average",
            "explanation": f"Price/FCF = {price_fcf:.1f} is average (20-25) - fairly valued{context_note}",
            "use_price_fcf": True,
            "sector_context": sector_context
        }
    
    # Below Average
    if PRICE_FCF_THRESHOLDS["below_average"]["min"] < price_fcf <= PRICE_FCF_THRESHOLDS["below_average"]["max"]:
        return {
            "score": PRICE_FCF_THRESHOLDS["below_average"]["score"],
            "category": "below_average",
            "explanation": f"Price/FCF = {price_fcf:.1f} is below average (25-35) - somewhat expensive{context_note}",
            "use_price_fcf": True,
            "sector_context": sector_context
        }
    
    # Poor
    if PRICE_FCF_THRESHOLDS["poor"]["min"] < price_fcf <= PRICE_FCF_THRESHOLDS["poor"]["max"]:
        return {
            "score": PRICE_FCF_THRESHOLDS["poor"]["score"],
            "category": "poor",
            "explanation": f"Price/FCF = {price_fcf:.1f} is poor (35-50) - expensive{context_note}",
            "use_price_fcf": True,
            "sector_context": sector_context
        }
    
    # Extreme High
    if price_fcf > PRICE_FCF_SPECIAL_CASES["extreme_high"]["threshold"]:
        return {
            "score": PRICE_FCF_SPECIAL_CASES["extreme_high"]["max_score"],
            "category": "extreme",
            "explanation": f"Price/FCF = {price_fcf:.1f} is extreme (> 100) - severely overvalued{context_note}",
            "use_price_fcf": True,
            "sector_context": sector_context
        }
    
    # Very Poor (50-100)
    return {
        "score": PRICE_FCF_THRESHOLDS["very_poor"]["score"],
        "category": "very_poor",
        "explanation": f"Price/FCF = {price_fcf:.1f} is very poor (> 50) - very expensive{context_note}",
        "use_price_fcf": True,
        "sector_context": sector_context
    }


# Example usage
if __name__ == "__main__":
    print("=== Price/FCF Scoring Examples ===\n")
    
    # Example 1: Software company (strong FCF generator)
    print("Example 1: Software Company")
    result = calculate_price_fcf_score(22.0, sector="Technology")
    print(f"Price/FCF = 22.0 → Score: {result['score']} ({result['category']})")
    print(f"Explanation: {result['explanation']}")
    if result.get('sector_context'):
        print(f"Sector note: {result['sector_context']['note']}\n")
    
    # Example 2: Utility (capital intensive)
    print("Example 2: Electric Utility")
    result = calculate_price_fcf_score(12.5, sector="Utilities")
    print(f"Price/FCF = 12.5 → Score: {result['score']} ({result['category']})")
    print(f"Explanation: {result['explanation']}\n")
    
    # Example 3: Energy company (low multiple)
    print("Example 3: Energy Company")
    result = calculate_price_fcf_score(8.2, sector="Energy")
    print(f"Price/FCF = 8.2 → Score: {result['score']} ({result['category']})")
    print(f"Explanation: {result['explanation']}\n")
    
    # Example 4: Consumer Staples (stable FCF)
    print("Example 4: Consumer Staples Company")
    result = calculate_price_fcf_score(19.0, sector="Consumer Staples")
    print(f"Price/FCF = 19.0 → Score: {result['score']} ({result['category']})")
    print(f"Explanation: {result['explanation']}\n")
    
    # Example 5: High-growth tech (expensive)
    print("Example 5: High-Growth Tech")
    result = calculate_price_fcf_score(45.0, sector="Technology")
    print(f"Price/FCF = 45.0 → Score: {result['score']} ({result['category']})")
    print(f"Explanation: {result['explanation']}\n")
    
    # Example 6: Negative FCF (growth company)
    print("Example 6: Growth Company with Negative FCF")
    result = calculate_price_fcf_score(-15.0, sector="Health Care")
    print(f"Price/FCF = -15.0 → Score: {result['score']} ({result['category']})")
    print(f"Explanation: {result['explanation']}")
    if result.get('warning'):
        print(f"Warning: {result['warning']}\n")
    
    # Example 7: Deep value opportunity
    print("Example 7: Potential Deep Value")
    result = calculate_price_fcf_score(7.5, sector="Industrials")
    print(f"Price/FCF = 7.5 → Score: {result['score']} ({result['category']})")
    print(f"Explanation: {result['explanation']}\n")
    
    # Example 8: Extreme valuation
    print("Example 8: Extreme Valuation")
    result = calculate_price_fcf_score(120.0, sector="Technology")
    print(f"Price/FCF = 120.0 → Score: {result['score']} ({result['category']})")
    print(f"Explanation: {result['explanation']}")
