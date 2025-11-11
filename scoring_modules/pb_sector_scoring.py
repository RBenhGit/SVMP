"""
P/B (Price-to-Book) Ratio Scoring System with Sector Exclusions
Only applies P/B scoring to sectors where book value is meaningful (asset-heavy businesses)
Data sources: Market analysis, sector research
Last updated: November 2025

P/B Ratio = Market Price per Share / Book Value per Share
Book value represents net asset value (assets minus liabilities)
"""

# Sectors and Industries where P/B IS RELEVANT (asset-heavy businesses)
PB_RELEVANT_SECTORS = {
    "Financials": {
        "use_pb": True,
        "typical_pb_range": "0.8-2.0",
        "note": "Book value is core to financial company valuation - assets ARE the business",
        "average_pb": 1.2
    },
    "Real Estate": {
        "use_pb": True,
        "typical_pb_range": "0.8-1.5",
        "note": "Properties are tangible assets on balance sheet",
        "average_pb": 1.8
    },
    "Energy": {
        "use_pb": True,
        "typical_pb_range": "1.0-2.5",
        "note": "Oil/gas reserves, infrastructure, and equipment are tangible assets",
        "average_pb": 1.5
    },
    "Materials": {
        "use_pb": True,
        "typical_pb_range": "1.0-2.5",
        "note": "Mining assets, inventory, and production facilities matter",
        "average_pb": 1.6
    },
    "Utilities": {
        "use_pb": True,
        "typical_pb_range": "1.2-2.0",
        "note": "Infrastructure and physical assets are core to business",
        "average_pb": 1.5
    },
    "Industrials": {
        "use_pb": True,
        "typical_pb_range": "2.0-4.0",
        "note": "Manufacturing facilities, equipment, and inventory on balance sheet",
        "average_pb": 3.0
    },
    "Consumer Staples": {
        "use_pb": True,
        "typical_pb_range": "3.0-6.0",
        "note": "Inventory, distribution infrastructure - moderate asset intensity",
        "average_pb": 4.5
    },
    "Consumer Discretionary": {
        "use_pb": True,
        "typical_pb_range": "2.0-5.0",
        "note": "Retail stores, inventory - varies by sub-industry",
        "average_pb": 3.5
    }
}

# Sectors and Industries where P/B IS NOT RELEVANT (asset-light businesses)
PB_EXCLUDED_SECTORS = {
    "Technology": {
        "use_pb": False,
        "reason": "Value is in intangible assets (IP, software, data) not on balance sheet",
        "alternative_metrics": ["P/S", "Price/FCF", "EV/EBITDA"],
        "typical_pb_range": "10-50+ (meaningless)"
    },
    "Communication Services": {
        "use_pb": False,
        "reason": "Value in content, brand, user base - mostly intangibles",
        "alternative_metrics": ["P/S", "EV/EBITDA"],
        "typical_pb_range": "3-15+ (varies widely)"
    },
    "Health Care": {
        "use_pb": False,
        "reason": "R&D, drug pipelines, patents not capitalized on balance sheet",
        "alternative_metrics": ["P/S", "EV/EBITDA", "Price/FCF"],
        "typical_pb_range": "5-30+ (not meaningful)"
    }
}

# Detailed industry-level P/B averages (for industries where P/B is relevant)
INDUSTRY_PB_AVERAGES = {
    # Financials
    "Banks - Regional": 1.1,
    "Banks - Diversified": 1.2,
    "Asset Management": 2.5,
    "Capital Markets": 1.8,
    "Insurance - Property & Casualty": 1.4,
    "Insurance - Life": 1.0,
    "Credit Services": 3.5,
    "Mortgage Finance": 0.9,
    
    # Real Estate
    "REIT - Diversified": 1.5,
    "REIT - Residential": 1.6,
    "REIT - Retail": 1.3,
    "REIT - Office": 1.2,
    "REIT - Industrial": 1.8,
    "Real Estate Services": 2.5,
    "Residential Construction": 1.4,
    
    # Energy
    "Oil & Gas E&P": 1.3,
    "Oil & Gas Integrated": 1.5,
    "Oil & Gas Midstream": 1.8,
    "Oil & Gas Equipment & Services": 1.2,
    
    # Materials
    "Chemicals": 2.0,
    "Metals & Mining": 1.4,
    "Steel": 1.1,
    "Gold": 1.3,
    "Building Materials": 2.5,
    "Packaging & Containers": 2.8,
    
    # Utilities
    "Utilities - Regulated Electric": 1.6,
    "Utilities - Regulated Gas": 1.5,
    "Utilities - Water": 1.7,
    "Power": 1.5,
    
    # Industrials
    "Aerospace & Defense": 4.5,
    "Machinery": 3.2,
    "Electrical Equipment & Parts": 3.8,
    "Industrial Distribution": 2.5,
    "Airlines": 1.8,
    "Railroads": 3.5,
    "Trucking": 2.2,
    "Waste Management": 4.0,
    
    # Consumer Staples
    "Packaged Foods": 4.5,
    "Beverages - Non-Alcoholic": 6.0,
    "Grocery Stores": 3.0,
    "Household & Personal Products": 5.5,
    "Tobacco": 3.5,
    
    # Consumer Discretionary
    "Auto Manufacturers": 1.5,
    "Auto Parts": 2.0,
    "Restaurants": 4.0,
    "Apparel Manufacturing": 2.5,
    "Specialty Retail": 3.5,
    "Home Improvement Retail": 5.0,
}

# P/B Scoring thresholds (sector-relative for sectors where P/B is used)
PB_SCORING_THRESHOLDS = {
    "excellent": {
        "threshold": -0.25,  # 25% below sector average
        "score": 100,
        "description": "P/B is 25%+ below sector average - strong value"
    },
    "good": {
        "threshold_min": -0.25,
        "threshold_max": -0.10,  # 10-25% below sector average
        "score": 80,
        "description": "P/B is 10-25% below sector average - good value"
    },
    "average": {
        "threshold_min": -0.10,
        "threshold_max": 0.15,  # Within -10% to +15% of sector average
        "score": 60,
        "description": "P/B is near sector average - fairly valued"
    },
    "below_average": {
        "threshold_min": 0.15,
        "threshold_max": 0.30,  # 15-30% above sector average
        "score": 40,
        "description": "P/B is 15-30% above sector average - somewhat expensive"
    },
    "poor": {
        "threshold": 0.30,  # 30%+ above sector average
        "score": 20,
        "description": "P/B is 30%+ above sector average - overvalued"
    }
}

# Special cases
PB_SPECIAL_CASES = {
    "negative_book_value": {
        "score": 0,
        "description": "Negative book value - liabilities exceed assets"
    },
    "below_book": {
        "threshold": 1.0,
        "bonus": 10,
        "max_score": 100,
        "description": "P/B < 1.0 means trading below book value - potential value opportunity"
    }
}


def should_use_pb(sector=None, industry=None):
    """
    Determine if P/B ratio should be used for scoring this stock.
    
    Args:
        sector (str): Sector name
        industry (str, optional): Industry name for more specific determination
        
    Returns:
        dict: Contains 'use_pb' (bool) and 'reason' (str)
    """
    if sector in PB_RELEVANT_SECTORS:
        return {
            "use_pb": True,
            "reason": PB_RELEVANT_SECTORS[sector]["note"],
            "sector_avg_pb": PB_RELEVANT_SECTORS[sector]["average_pb"]
        }
    
    if sector in PB_EXCLUDED_SECTORS:
        return {
            "use_pb": False,
            "reason": PB_EXCLUDED_SECTORS[sector]["reason"],
            "alternative_metrics": PB_EXCLUDED_SECTORS[sector]["alternative_metrics"]
        }
    
    # Default to using P/B if sector not specified
    return {
        "use_pb": True,
        "reason": "Default - sector not in exclusion list",
        "sector_avg_pb": 3.0
    }


def get_sector_pb_average(sector_name):
    """
    Get average P/B ratio for a given sector.
    
    Args:
        sector_name (str): Name of the sector
        
    Returns:
        float: Average P/B ratio for the sector, or None if P/B not used for this sector
    """
    if sector_name in PB_RELEVANT_SECTORS:
        return PB_RELEVANT_SECTORS[sector_name]["average_pb"]
    return None


def get_industry_pb_average(industry_name):
    """
    Get average P/B ratio for a given industry.
    
    Args:
        industry_name (str): Name of the industry
        
    Returns:
        float: Average P/B ratio for the industry, or None if not found
    """
    return INDUSTRY_PB_AVERAGES.get(industry_name)


def calculate_pb_score(pb_ratio, sector=None, industry=None):
    """
    Calculate P/B score using sector-relative scoring.
    Only applies if P/B is relevant for the sector.
    
    Args:
        pb_ratio (float): The stock's P/B ratio
        sector (str): Sector name
        industry (str, optional): Industry name for more specific average
        
    Returns:
        dict: Dictionary containing score, category, explanation, and whether P/B was used
    """
    # First check if we should use P/B for this sector
    pb_check = should_use_pb(sector, industry)
    
    if not pb_check["use_pb"]:
        return {
            "score": None,
            "category": "not_applicable",
            "explanation": f"P/B not used for {sector} sector: {pb_check['reason']}",
            "use_pb": False,
            "alternative_metrics": pb_check.get("alternative_metrics", [])
        }
    
    # Handle special cases
    if pb_ratio < 0:
        return {
            "score": PB_SPECIAL_CASES["negative_book_value"]["score"],
            "category": "negative",
            "explanation": "Negative book value - liabilities exceed assets (distressed)",
            "use_pb": True
        }
    
    # Get reference P/B (prefer industry, fall back to sector)
    reference_pb = None
    reference_source = ""
    
    if industry:
        reference_pb = get_industry_pb_average(industry)
        if reference_pb:
            reference_source = f"{industry} industry"
    
    if not reference_pb and sector:
        reference_pb = get_sector_pb_average(sector)
        if reference_pb:
            reference_source = f"{sector} sector"
    
    if not reference_pb:
        reference_pb = 3.0  # Default fallback
        reference_source = "market default"
    
    # Calculate deviation from reference
    deviation = (pb_ratio - reference_pb) / reference_pb
    
    # Determine base score
    if deviation <= PB_SCORING_THRESHOLDS["excellent"]["threshold"]:
        base_score = PB_SCORING_THRESHOLDS["excellent"]["score"]
        category = "excellent"
        explanation = f"P/B = {pb_ratio:.2f} is {abs(deviation)*100:.1f}% below {reference_source} average of {reference_pb:.2f}"
    
    elif PB_SCORING_THRESHOLDS["good"]["threshold_min"] < deviation <= PB_SCORING_THRESHOLDS["good"]["threshold_max"]:
        base_score = PB_SCORING_THRESHOLDS["good"]["score"]
        category = "good"
        explanation = f"P/B = {pb_ratio:.2f} is {abs(deviation)*100:.1f}% below {reference_source} average of {reference_pb:.2f}"
    
    elif PB_SCORING_THRESHOLDS["average"]["threshold_min"] < deviation <= PB_SCORING_THRESHOLDS["average"]["threshold_max"]:
        base_score = PB_SCORING_THRESHOLDS["average"]["score"]
        category = "average"
        explanation = f"P/B = {pb_ratio:.2f} is near {reference_source} average of {reference_pb:.2f}"
    
    elif PB_SCORING_THRESHOLDS["below_average"]["threshold_min"] < deviation <= PB_SCORING_THRESHOLDS["below_average"]["threshold_max"]:
        base_score = PB_SCORING_THRESHOLDS["below_average"]["score"]
        category = "below_average"
        explanation = f"P/B = {pb_ratio:.2f} is {deviation*100:.1f}% above {reference_source} average of {reference_pb:.2f}"
    
    else:  # deviation > 0.30
        base_score = PB_SCORING_THRESHOLDS["poor"]["score"]
        category = "poor"
        explanation = f"P/B = {pb_ratio:.2f} is {deviation*100:.1f}% above {reference_source} average of {reference_pb:.2f}"
    
    # Check for below-book-value bonus
    if pb_ratio < PB_SPECIAL_CASES["below_book"]["threshold"]:
        bonus = PB_SPECIAL_CASES["below_book"]["bonus"]
        base_score = min(base_score + bonus, PB_SPECIAL_CASES["below_book"]["max_score"])
        explanation += " (trading below book value - potential opportunity)"
    
    return {
        "score": base_score,
        "category": category,
        "explanation": explanation,
        "use_pb": True,
        "reference_pb": reference_pb,
        "deviation_percent": deviation * 100
    }


# VALUE Score Weighting Configuration
VALUE_SCORE_WEIGHTS = {
    "with_pb": {
        # For sectors that use P/B (6 metrics)
        "pe_ratio": 0.25,
        "peg_ratio": 0.20,
        "pb_ratio": 0.15,
        "ps_ratio": 0.15,
        "ev_to_ebitda": 0.15,
        "price_to_fcf": 0.10,
        "total": 1.00
    },
    "without_pb": {
        # For sectors that skip P/B (5 metrics)
        "pe_ratio": 0.28,
        "peg_ratio": 0.22,
        "pb_ratio": 0.00,  # Not used
        "ps_ratio": 0.18,
        "ev_to_ebitda": 0.18,
        "price_to_fcf": 0.14,
        "total": 1.00
    }
}


def get_value_score_weights(sector):
    """
    Get the appropriate weights for VALUE score calculation based on whether P/B is used.
    
    Args:
        sector (str): Sector name
        
    Returns:
        dict: Weight configuration for VALUE score metrics
    """
    pb_check = should_use_pb(sector)
    
    if pb_check["use_pb"]:
        return VALUE_SCORE_WEIGHTS["with_pb"]
    else:
        return VALUE_SCORE_WEIGHTS["without_pb"]


# Example usage
if __name__ == "__main__":
    print("=== P/B Scoring Examples ===\n")
    
    # Example 1: Bank (P/B is relevant)
    print("Example 1: Regional Bank")
    pb_check = should_use_pb("Financials", "Banks - Regional")
    print(f"Use P/B? {pb_check['use_pb']}")
    print(f"Reason: {pb_check['reason']}")
    result = calculate_pb_score(0.95, sector="Financials", industry="Banks - Regional")
    print(f"P/B = 0.95 → Score: {result['score']} ({result['category']})")
    print(f"Explanation: {result['explanation']}\n")
    
    # Example 2: Software company (P/B not relevant)
    print("Example 2: Software Company")
    pb_check = should_use_pb("Technology")
    print(f"Use P/B? {pb_check['use_pb']}")
    print(f"Reason: {pb_check['reason']}")
    print(f"Alternative metrics: {pb_check['alternative_metrics']}")
    result = calculate_pb_score(45.2, sector="Technology")
    print(f"P/B = 45.2 → {result['explanation']}\n")
    
    # Example 3: Utility (P/B is relevant)
    print("Example 3: Electric Utility")
    result = calculate_pb_score(1.8, sector="Utilities", industry="Utilities - Regulated Electric")
    print(f"P/B = 1.8 → Score: {result['score']} ({result['category']})")
    print(f"Explanation: {result['explanation']}\n")
    
    # Example 4: Healthcare/Pharma (P/B not relevant)
    print("Example 4: Pharmaceutical Company")
    pb_check = should_use_pb("Health Care")
    print(f"Use P/B? {pb_check['use_pb']}")
    print(f"Reason: {pb_check['reason']}\n")
    
    # Example 5: VALUE score weights
    print("=== VALUE Score Weighting Examples ===\n")
    print("For Financials (uses P/B):")
    weights = get_value_score_weights("Financials")
    for metric, weight in weights.items():
        print(f"  {metric}: {weight*100:.0f}%")
    
    print("\nFor Technology (skips P/B):")
    weights = get_value_score_weights("Technology")
    for metric, weight in weights.items():
        print(f"  {metric}: {weight*100:.0f}%")
