"""
EV/EBITDA Absolute Threshold Scoring System
Data sources: Market analysis, NYU Stern (Jan 2025)
Last updated: November 2025

EV/EBITDA = Enterprise Value / EBITDA
- Enterprise Value = Market Cap + Debt - Cash
- EBITDA = Earnings Before Interest, Taxes, Depreciation, and Amortization
- Lower EV/EBITDA indicates better value (paying less for each dollar of operating earnings)
"""

# Absolute EV/EBITDA Scoring Thresholds
# These apply across all sectors (with some notes on sector context)
EV_EBITDA_THRESHOLDS = {
    "excellent": {
        "max": 8,
        "score": 100,
        "description": "EV/EBITDA < 8 - Exceptional value, well below market average"
    },
    "good": {
        "min": 8,
        "max": 12,
        "score": 85,
        "description": "EV/EBITDA 8-12 - Good value, below to near market average"
    },
    "average": {
        "min": 12,
        "max": 15,
        "score": 70,
        "description": "EV/EBITDA 12-15 - Fair value, around market average"
    },
    "below_average": {
        "min": 15,
        "max": 20,
        "score": 50,
        "description": "EV/EBITDA 15-20 - Somewhat expensive, above market average"
    },
    "poor": {
        "min": 20,
        "max": 30,
        "score": 30,
        "description": "EV/EBITDA 20-30 - Expensive, significantly overvalued"
    },
    "very_poor": {
        "min": 30,
        "score": 10,
        "description": "EV/EBITDA > 30 - Very expensive, severely overvalued"
    }
}

# Special cases
EV_EBITDA_SPECIAL_CASES = {
    "negative_ebitda": {
        "score": 0,
        "description": "Negative EBITDA - company is not profitable at operating level"
    },
    "very_low": {
        "threshold": 5,
        "bonus": 10,
        "max_score": 100,
        "description": "EV/EBITDA < 5 is exceptionally low - potential deep value or distress"
    },
    "extreme_high": {
        "threshold": 50,
        "max_score": 10,
        "description": "EV/EBITDA > 50 is extreme - capped at 10 points"
    }
}

# Sector context for EV/EBITDA (for reference and interpretation)
# Market average is typically 12-15
SECTOR_EV_EBITDA_CONTEXT = {
    "Technology": {
        "typical_range": "15-30",
        "average": 22,
        "note": "Higher due to growth expectations and high margins",
        "interpretation": "Tech companies often trade at premium EV/EBITDA multiples"
    },
    "Communication Services": {
        "typical_range": "8-15",
        "average": 11,
        "note": "Moderate multiples with stable cash flows",
        "interpretation": "Media and telecom companies typically trade near market average"
    },
    "Consumer Discretionary": {
        "typical_range": "8-18",
        "average": 12,
        "note": "Varies by sub-sector - retail lower, brands higher",
        "interpretation": "Wide range depending on brand strength and growth"
    },
    "Consumer Staples": {
        "typical_range": "12-18",
        "average": 14,
        "note": "Stable, defensive companies with consistent EBITDA",
        "interpretation": "Premium to market due to stability and predictability"
    },
    "Energy": {
        "typical_range": "5-12",
        "average": 7,
        "note": "Cyclical, tied to commodity prices",
        "interpretation": "Lower multiples reflect commodity price volatility"
    },
    "Financials": {
        "typical_range": "N/A",
        "average": None,
        "note": "EBITDA not typically used for banks/insurance",
        "interpretation": "Use P/E and P/B instead - EBITDA less meaningful for financials"
    },
    "Health Care": {
        "typical_range": "12-25",
        "average": 16,
        "note": "Pharma/biotech higher, healthcare services lower",
        "interpretation": "Innovation and drug pipelines command premium multiples"
    },
    "Industrials": {
        "typical_range": "10-15",
        "average": 12,
        "note": "Cyclical but improving with infrastructure spending",
        "interpretation": "Near market average, varies with economic cycle"
    },
    "Materials": {
        "typical_range": "6-12",
        "average": 8,
        "note": "Commodity-driven, cyclical",
        "interpretation": "Lower multiples reflect commodity price risk"
    },
    "Real Estate": {
        "typical_range": "15-25",
        "average": 18,
        "note": "REITs have depreciation which inflates EBITDA",
        "interpretation": "FFO (Funds From Operations) is better metric than EBITDA for REITs"
    },
    "Utilities": {
        "typical_range": "10-15",
        "average": 12,
        "note": "Regulated, stable cash flows",
        "interpretation": "Stable multiples reflect predictable earnings"
    }
}

# Industries where EV/EBITDA is less meaningful or not typically used
EV_EBITDA_LIMITED_USE = {
    "Financials": {
        "banks": "Banks don't have EBITDA in traditional sense - use P/E and P/B instead",
        "insurance": "Insurance companies use different metrics - combined ratio, book value",
        "asset_management": "Can use EV/EBITDA but P/E is more common"
    },
    "Real Estate": {
        "reits": "REITs should use FFO (Funds From Operations) or AFFO instead of EBITDA",
        "note": "Depreciation distorts EBITDA for real estate companies"
    }
}


def should_use_ev_ebitda(sector=None, industry=None):
    """
    Determine if EV/EBITDA is an appropriate metric for this stock.
    
    Args:
        sector (str): Sector name
        industry (str, optional): Industry name
        
    Returns:
        dict: Contains 'use_ev_ebitda' (bool), 'reason' (str), and 'alternative_metrics' (list)
    """
    # Check if it's a financial sector
    if sector == "Financials":
        if industry and "Bank" in industry:
            return {
                "use_ev_ebitda": False,
                "reason": "Banks don't use EBITDA - interest is core to business model",
                "alternative_metrics": ["P/E", "P/B", "Price/TBV"],
                "warning": True
            }
        elif industry and "Insurance" in industry:
            return {
                "use_ev_ebitda": False,
                "reason": "Insurance companies use different metrics",
                "alternative_metrics": ["P/E", "P/B", "Combined Ratio"],
                "warning": True
            }
        else:
            # Asset management and other financial services can use EV/EBITDA
            return {
                "use_ev_ebitda": True,
                "reason": "Non-bank financial services can use EV/EBITDA",
                "alternative_metrics": None,
                "warning": False
            }
    
    # Check if it's a REIT
    if sector == "Real Estate" and industry and "REIT" in industry:
        return {
            "use_ev_ebitda": False,
            "reason": "REITs should use FFO or AFFO instead - depreciation distorts EBITDA",
            "alternative_metrics": ["Price/FFO", "Price/AFFO", "P/B"],
            "warning": True
        }
    
    # Default - EV/EBITDA is appropriate
    return {
        "use_ev_ebitda": True,
        "reason": "EV/EBITDA is appropriate for this company",
        "alternative_metrics": None,
        "warning": False
    }


def get_sector_ev_ebitda_context(sector_name):
    """
    Get contextual information about typical EV/EBITDA ranges for a sector.
    
    Args:
        sector_name (str): Name of the sector
        
    Returns:
        dict: Sector context information, or None if not found
    """
    return SECTOR_EV_EBITDA_CONTEXT.get(sector_name)


def calculate_ev_ebitda_score(ev_ebitda, sector=None, industry=None):
    """
    Calculate EV/EBITDA score using absolute thresholds.
    
    Args:
        ev_ebitda (float): The stock's EV/EBITDA ratio
        sector (str, optional): Sector name for context
        industry (str, optional): Industry name for more specific context
        
    Returns:
        dict: Dictionary containing score, category, explanation, and sector context
    """
    # First check if we should use EV/EBITDA for this company
    usage_check = should_use_ev_ebitda(sector, industry)
    
    if not usage_check["use_ev_ebitda"]:
        return {
            "score": None,
            "category": "not_applicable",
            "explanation": usage_check["reason"],
            "use_ev_ebitda": False,
            "alternative_metrics": usage_check["alternative_metrics"]
        }
    
    # Handle special cases
    if ev_ebitda is None or ev_ebitda < 0:
        return {
            "score": EV_EBITDA_SPECIAL_CASES["negative_ebitda"]["score"],
            "category": "negative",
            "explanation": "Negative EBITDA - company is unprofitable at operating level",
            "use_ev_ebitda": True
        }
    
    # Get sector context for interpretation
    sector_context = None
    context_note = ""
    if sector:
        sector_context = get_sector_ev_ebitda_context(sector)
        if sector_context and sector_context["average"]:
            sector_avg = sector_context["average"]
            if ev_ebitda < sector_avg:
                context_note = f" (below {sector} sector average of {sector_avg})"
            elif ev_ebitda > sector_avg * 1.3:
                context_note = f" (well above {sector} sector average of {sector_avg})"
            else:
                context_note = f" (near {sector} sector average of {sector_avg})"
    
    # Very low EV/EBITDA (exceptional value or potential distress)
    if ev_ebitda < EV_EBITDA_SPECIAL_CASES["very_low"]["threshold"]:
        base_score = EV_EBITDA_THRESHOLDS["excellent"]["score"]
        bonus = EV_EBITDA_SPECIAL_CASES["very_low"]["bonus"]
        final_score = min(base_score + bonus, EV_EBITDA_SPECIAL_CASES["very_low"]["max_score"])
        return {
            "score": final_score,
            "category": "excellent_plus",
            "explanation": f"EV/EBITDA = {ev_ebitda:.1f} is exceptionally low (< 5) - deep value or potential distress{context_note}",
            "use_ev_ebitda": True,
            "sector_context": sector_context
        }
    
    # Excellent
    if ev_ebitda <= EV_EBITDA_THRESHOLDS["excellent"]["max"]:
        return {
            "score": EV_EBITDA_THRESHOLDS["excellent"]["score"],
            "category": "excellent",
            "explanation": f"EV/EBITDA = {ev_ebitda:.1f} is excellent (< 8) - strong value{context_note}",
            "use_ev_ebitda": True,
            "sector_context": sector_context
        }
    
    # Good
    if EV_EBITDA_THRESHOLDS["good"]["min"] < ev_ebitda <= EV_EBITDA_THRESHOLDS["good"]["max"]:
        return {
            "score": EV_EBITDA_THRESHOLDS["good"]["score"],
            "category": "good",
            "explanation": f"EV/EBITDA = {ev_ebitda:.1f} is good (8-12) - decent value{context_note}",
            "use_ev_ebitda": True,
            "sector_context": sector_context
        }
    
    # Average
    if EV_EBITDA_THRESHOLDS["average"]["min"] < ev_ebitda <= EV_EBITDA_THRESHOLDS["average"]["max"]:
        return {
            "score": EV_EBITDA_THRESHOLDS["average"]["score"],
            "category": "average",
            "explanation": f"EV/EBITDA = {ev_ebitda:.1f} is average (12-15) - fairly valued{context_note}",
            "use_ev_ebitda": True,
            "sector_context": sector_context
        }
    
    # Below Average
    if EV_EBITDA_THRESHOLDS["below_average"]["min"] < ev_ebitda <= EV_EBITDA_THRESHOLDS["below_average"]["max"]:
        return {
            "score": EV_EBITDA_THRESHOLDS["below_average"]["score"],
            "category": "below_average",
            "explanation": f"EV/EBITDA = {ev_ebitda:.1f} is below average (15-20) - somewhat expensive{context_note}",
            "use_ev_ebitda": True,
            "sector_context": sector_context
        }
    
    # Poor
    if EV_EBITDA_THRESHOLDS["poor"]["min"] < ev_ebitda <= EV_EBITDA_THRESHOLDS["poor"]["max"]:
        return {
            "score": EV_EBITDA_THRESHOLDS["poor"]["score"],
            "category": "poor",
            "explanation": f"EV/EBITDA = {ev_ebitda:.1f} is poor (20-30) - expensive{context_note}",
            "use_ev_ebitda": True,
            "sector_context": sector_context
        }
    
    # Very Poor / Extreme
    if ev_ebitda > EV_EBITDA_SPECIAL_CASES["extreme_high"]["threshold"]:
        return {
            "score": EV_EBITDA_SPECIAL_CASES["extreme_high"]["max_score"],
            "category": "extreme",
            "explanation": f"EV/EBITDA = {ev_ebitda:.1f} is extreme (> 50) - severely overvalued{context_note}",
            "use_ev_ebitda": True,
            "sector_context": sector_context
        }
    
    # Very Poor (30-50)
    return {
        "score": EV_EBITDA_THRESHOLDS["very_poor"]["score"],
        "category": "very_poor",
        "explanation": f"EV/EBITDA = {ev_ebitda:.1f} is very poor (> 30) - very expensive{context_note}",
        "use_ev_ebitda": True,
        "sector_context": sector_context
    }


# Example usage
if __name__ == "__main__":
    print("=== EV/EBITDA Scoring Examples ===\n")
    
    # Example 1: Tech company
    print("Example 1: Software Company")
    result = calculate_ev_ebitda_score(18.5, sector="Technology")
    print(f"EV/EBITDA = 18.5 → Score: {result['score']} ({result['category']})")
    print(f"Explanation: {result['explanation']}")
    if result.get('sector_context'):
        print(f"Sector note: {result['sector_context']['note']}\n")
    
    # Example 2: Industrial company
    print("Example 2: Industrial Company")
    result = calculate_ev_ebitda_score(9.2, sector="Industrials")
    print(f"EV/EBITDA = 9.2 → Score: {result['score']} ({result['category']})")
    print(f"Explanation: {result['explanation']}\n")
    
    # Example 3: Bank (not applicable)
    print("Example 3: Regional Bank")
    result = calculate_ev_ebitda_score(12.0, sector="Financials", industry="Banks - Regional")
    print(f"Use EV/EBITDA? {result['use_ev_ebitda']}")
    print(f"Explanation: {result['explanation']}")
    print(f"Alternative metrics: {result.get('alternative_metrics')}\n")
    
    # Example 4: Energy company (low multiple)
    print("Example 4: Energy Company")
    result = calculate_ev_ebitda_score(6.8, sector="Energy")
    print(f"EV/EBITDA = 6.8 → Score: {result['score']} ({result['category']})")
    print(f"Explanation: {result['explanation']}\n")
    
    # Example 5: High-growth tech (expensive)
    print("Example 5: High-Growth Tech")
    result = calculate_ev_ebitda_score(35.0, sector="Technology")
    print(f"EV/EBITDA = 35.0 → Score: {result['score']} ({result['category']})")
    print(f"Explanation: {result['explanation']}\n")
    
    # Example 6: REIT (not recommended)
    print("Example 6: REIT")
    result = calculate_ev_ebitda_score(20.0, sector="Real Estate", industry="REIT - Industrial")
    print(f"Use EV/EBITDA? {result['use_ev_ebitda']}")
    print(f"Explanation: {result['explanation']}")
    print(f"Alternative metrics: {result.get('alternative_metrics')}\n")
    
    # Example 7: Deep value opportunity
    print("Example 7: Potential Deep Value")
    result = calculate_ev_ebitda_score(3.5, sector="Consumer Discretionary")
    print(f"EV/EBITDA = 3.5 → Score: {result['score']} ({result['category']})")
    print(f"Explanation: {result['explanation']}")
