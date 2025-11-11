"""
PEG Ratio Hybrid Scoring System
Combines absolute PEG thresholds with sector growth adjustments
Data sources: NYU Stern (Jan 2025), Market analysis
Last updated: November 2025

PEG Ratio = P/E Ratio / Expected Growth Rate (%)
A PEG < 1 typically indicates undervaluation, > 1 indicates overvaluation
"""

# Sector Growth Classification
# Based on historical growth rates and future expectations
SECTOR_GROWTH_PROFILES = {
    "Technology": {
        "category": "high_growth",
        "expected_growth_range": "15-25%",
        "peg_adjustment": 0.3,
        "typical_peg_range": "1.5-2.5",
        "note": "AI, cloud computing, and innovation drive high growth expectations"
    },
    "Communication Services": {
        "category": "moderate_growth",
        "expected_growth_range": "8-15%",
        "peg_adjustment": 0.0,
        "typical_peg_range": "1.2-2.0",
        "note": "Streaming and digital advertising provide moderate growth"
    },
    "Consumer Discretionary": {
        "category": "moderate_growth",
        "expected_growth_range": "10-15%",
        "peg_adjustment": 0.0,
        "typical_peg_range": "1.3-2.0",
        "note": "Consumer spending growth tied to economic conditions"
    },
    "Consumer Staples": {
        "category": "low_growth",
        "expected_growth_range": "3-8%",
        "peg_adjustment": -0.2,
        "typical_peg_range": "1.0-1.5",
        "note": "Mature, stable companies with predictable but slow growth"
    },
    "Energy": {
        "category": "cyclical",
        "expected_growth_range": "5-15% (cyclical)",
        "peg_adjustment": -0.1,
        "typical_peg_range": "0.8-1.8",
        "note": "Highly cyclical, tied to commodity prices"
    },
    "Financials": {
        "category": "moderate_growth",
        "expected_growth_range": "8-12%",
        "peg_adjustment": 0.0,
        "typical_peg_range": "1.0-1.8",
        "note": "Interest rate sensitive, moderate growth"
    },
    "Health Care": {
        "category": "high_growth",
        "expected_growth_range": "12-20%",
        "peg_adjustment": 0.25,
        "typical_peg_range": "1.5-2.5",
        "note": "Biotech and innovation drive growth, but mature pharma is slower"
    },
    "Industrials": {
        "category": "moderate_growth",
        "expected_growth_range": "8-12%",
        "peg_adjustment": 0.0,
        "typical_peg_range": "1.2-1.8",
        "note": "Infrastructure spending and industrial demand"
    },
    "Materials": {
        "category": "cyclical",
        "expected_growth_range": "5-12% (cyclical)",
        "peg_adjustment": -0.1,
        "typical_peg_range": "0.9-1.6",
        "note": "Commodity-driven, cyclical growth"
    },
    "Real Estate": {
        "category": "low_growth",
        "expected_growth_range": "4-8%",
        "peg_adjustment": -0.2,
        "typical_peg_range": "1.0-1.6",
        "note": "Mature sector, dividend-focused"
    },
    "Utilities": {
        "category": "low_growth",
        "expected_growth_range": "3-6%",
        "peg_adjustment": -0.2,
        "typical_peg_range": "0.8-1.4",
        "note": "Regulated, stable, defensive with minimal growth"
    }
}

# Industry-specific growth profiles for more granular analysis
INDUSTRY_GROWTH_PROFILES = {
    # High-Growth Industries
    "Software - Application": {"category": "high_growth", "peg_adjustment": 0.3, "expected_growth": "18-25%"},
    "Software - Infrastructure": {"category": "high_growth", "peg_adjustment": 0.3, "expected_growth": "16-22%"},
    "Semiconductors": {"category": "high_growth", "peg_adjustment": 0.3, "expected_growth": "15-22%"},
    "Biotechnology": {"category": "high_growth", "peg_adjustment": 0.3, "expected_growth": "15-25%"},
    "Health Information Services": {"category": "high_growth", "peg_adjustment": 0.25, "expected_growth": "12-18%"},
    "Internet Retail": {"category": "high_growth", "peg_adjustment": 0.25, "expected_growth": "12-18%"},
    
    # Moderate-Growth Industries
    "Medical Devices": {"category": "moderate_growth", "peg_adjustment": 0.0, "expected_growth": "8-12%"},
    "Drug Manufacturers - General": {"category": "moderate_growth", "peg_adjustment": 0.0, "expected_growth": "7-11%"},
    "Aerospace & Defense": {"category": "moderate_growth", "peg_adjustment": 0.0, "expected_growth": "8-12%"},
    "Capital Markets": {"category": "moderate_growth", "peg_adjustment": 0.0, "expected_growth": "8-13%"},
    "Restaurants": {"category": "moderate_growth", "peg_adjustment": 0.0, "expected_growth": "7-12%"},
    "Industrial Distribution": {"category": "moderate_growth", "peg_adjustment": 0.0, "expected_growth": "6-10%"},
    
    # Low-Growth Industries
    "Utilities - Regulated Electric": {"category": "low_growth", "peg_adjustment": -0.2, "expected_growth": "3-6%"},
    "Consumer Staples": {"category": "low_growth", "peg_adjustment": -0.2, "expected_growth": "4-7%"},
    "Tobacco": {"category": "low_growth", "peg_adjustment": -0.2, "expected_growth": "2-5%"},
    "Banks - Regional": {"category": "low_growth", "peg_adjustment": -0.15, "expected_growth": "5-8%"},
    "REITs": {"category": "low_growth", "peg_adjustment": -0.2, "expected_growth": "4-7%"},
    
    # Cyclical Industries
    "Oil & Gas E&P": {"category": "cyclical", "peg_adjustment": -0.1, "expected_growth": "Variable"},
    "Metals & Mining": {"category": "cyclical", "peg_adjustment": -0.1, "expected_growth": "Variable"},
    "Chemicals": {"category": "cyclical", "peg_adjustment": -0.1, "expected_growth": "5-10%"},
    "Steel": {"category": "cyclical", "peg_adjustment": -0.1, "expected_growth": "Variable"},
    "Auto Manufacturers": {"category": "cyclical", "peg_adjustment": -0.05, "expected_growth": "5-10%"},
}

# Base PEG Scoring Thresholds (for moderate-growth sectors - baseline)
BASE_PEG_THRESHOLDS = {
    "excellent": {
        "max": 1.0,
        "score": 100,
        "description": "PEG < 1.0 - Stock is undervalued relative to growth"
    },
    "good": {
        "min": 1.0,
        "max": 1.5,
        "score": 85,
        "description": "PEG 1.0-1.5 - Fair value with good growth prospects"
    },
    "average": {
        "min": 1.5,
        "max": 2.0,
        "score": 70,
        "description": "PEG 1.5-2.0 - Moderately valued"
    },
    "below_average": {
        "min": 2.0,
        "max": 3.0,
        "score": 50,
        "description": "PEG 2.0-3.0 - Overvalued relative to growth"
    },
    "poor": {
        "min": 3.0,
        "score": 20,
        "description": "PEG > 3.0 - Significantly overvalued"
    }
}

# Special cases
PEG_SPECIAL_CASES = {
    "negative_growth": {
        "score": 10,
        "description": "Negative expected growth - company is shrinking"
    },
    "negative_earnings": {
        "score": 0,
        "description": "Cannot calculate PEG with negative earnings"
    },
    "extreme_high": {
        "threshold": 5.0,
        "max_score": 20,
        "description": "PEG > 5 is capped at 20 points"
    },
    "very_low": {
        "threshold": 0.3,
        "bonus": 10,
        "max_score": 100,
        "description": "PEG < 0.3 gets bonus points (deeply undervalued)"
    }
}


def get_sector_peg_adjustment(sector_name):
    """
    Get the PEG threshold adjustment for a given sector.
    
    Args:
        sector_name (str): Name of the sector
        
    Returns:
        float: Adjustment value to add to base thresholds
    """
    sector_data = SECTOR_GROWTH_PROFILES.get(sector_name)
    if sector_data:
        return sector_data["peg_adjustment"]
    return 0.0  # Default to no adjustment


def get_industry_peg_adjustment(industry_name):
    """
    Get the PEG threshold adjustment for a given industry.
    More granular than sector-level.
    
    Args:
        industry_name (str): Name of the industry
        
    Returns:
        float: Adjustment value to add to base thresholds
    """
    industry_data = INDUSTRY_GROWTH_PROFILES.get(industry_name)
    if industry_data:
        return industry_data["peg_adjustment"]
    return None  # Return None to indicate no industry-specific data


def get_adjusted_thresholds(adjustment):
    """
    Calculate adjusted PEG thresholds based on sector/industry adjustment.
    
    Args:
        adjustment (float): The adjustment value (e.g., 0.3 for high-growth, -0.2 for low-growth)
        
    Returns:
        dict: Adjusted threshold values
    """
    adjusted = {}
    
    adjusted["excellent"] = {
        "max": BASE_PEG_THRESHOLDS["excellent"]["max"] + adjustment,
        "score": BASE_PEG_THRESHOLDS["excellent"]["score"]
    }
    
    adjusted["good"] = {
        "min": BASE_PEG_THRESHOLDS["good"]["min"] + adjustment,
        "max": BASE_PEG_THRESHOLDS["good"]["max"] + adjustment,
        "score": BASE_PEG_THRESHOLDS["good"]["score"]
    }
    
    adjusted["average"] = {
        "min": BASE_PEG_THRESHOLDS["average"]["min"] + adjustment,
        "max": BASE_PEG_THRESHOLDS["average"]["max"] + adjustment,
        "score": BASE_PEG_THRESHOLDS["average"]["score"]
    }
    
    adjusted["below_average"] = {
        "min": BASE_PEG_THRESHOLDS["below_average"]["min"] + adjustment,
        "max": BASE_PEG_THRESHOLDS["below_average"]["max"] + adjustment,
        "score": BASE_PEG_THRESHOLDS["below_average"]["score"]
    }
    
    adjusted["poor"] = {
        "min": BASE_PEG_THRESHOLDS["poor"]["min"] + adjustment,
        "score": BASE_PEG_THRESHOLDS["poor"]["score"]
    }
    
    return adjusted


def calculate_peg_score(peg_ratio, sector=None, industry=None, growth_rate=None):
    """
    Calculate PEG score using hybrid approach (absolute + sector adjustments).
    
    Args:
        peg_ratio (float): The stock's PEG ratio
        sector (str, optional): Sector name for adjustment
        industry (str, optional): Industry name for more specific adjustment
        growth_rate (float, optional): Expected growth rate (for context in explanation)
        
    Returns:
        dict: Dictionary containing score, category, and explanation
    """
    # Handle special cases first
    if peg_ratio is None or peg_ratio < 0:
        return {
            "score": PEG_SPECIAL_CASES["negative_earnings"]["score"],
            "category": "negative_earnings",
            "explanation": "Cannot calculate PEG - company has negative earnings",
            "thresholds_used": "N/A"
        }
    
    # Determine adjustment (prefer industry-specific, fall back to sector)
    adjustment = 0.0
    adjustment_source = "baseline (moderate-growth)"
    
    if industry:
        industry_adj = get_industry_peg_adjustment(industry)
        if industry_adj is not None:
            adjustment = industry_adj
            adjustment_source = f"{industry} industry"
    
    if adjustment == 0.0 and sector:
        adjustment = get_sector_peg_adjustment(sector)
        if adjustment != 0.0:
            adjustment_source = f"{sector} sector"
    
    # Get adjusted thresholds
    thresholds = get_adjusted_thresholds(adjustment)
    
    # Very low PEG (deeply undervalued)
    if peg_ratio < PEG_SPECIAL_CASES["very_low"]["threshold"]:
        base_score = thresholds["excellent"]["score"]
        bonus = PEG_SPECIAL_CASES["very_low"]["bonus"]
        final_score = min(base_score + bonus, PEG_SPECIAL_CASES["very_low"]["max_score"])
        return {
            "score": final_score,
            "category": "excellent_plus",
            "explanation": f"PEG = {peg_ratio:.2f} is exceptionally low (< 0.3) - deeply undervalued",
            "thresholds_used": adjustment_source,
            "adjustment": adjustment
        }
    
    # Excellent
    if peg_ratio <= thresholds["excellent"]["max"]:
        return {
            "score": thresholds["excellent"]["score"],
            "category": "excellent",
            "explanation": f"PEG = {peg_ratio:.2f} is below {thresholds['excellent']['max']:.1f} - undervalued relative to growth",
            "thresholds_used": adjustment_source,
            "adjustment": adjustment
        }
    
    # Good
    if thresholds["good"]["min"] < peg_ratio <= thresholds["good"]["max"]:
        return {
            "score": thresholds["good"]["score"],
            "category": "good",
            "explanation": f"PEG = {peg_ratio:.2f} is between {thresholds['good']['min']:.1f}-{thresholds['good']['max']:.1f} - fair value",
            "thresholds_used": adjustment_source,
            "adjustment": adjustment
        }
    
    # Average
    if thresholds["average"]["min"] < peg_ratio <= thresholds["average"]["max"]:
        return {
            "score": thresholds["average"]["score"],
            "category": "average",
            "explanation": f"PEG = {peg_ratio:.2f} is between {thresholds['average']['min']:.1f}-{thresholds['average']['max']:.1f} - moderately valued",
            "thresholds_used": adjustment_source,
            "adjustment": adjustment
        }
    
    # Below Average
    if thresholds["below_average"]["min"] < peg_ratio <= thresholds["below_average"]["max"]:
        return {
            "score": thresholds["below_average"]["score"],
            "category": "below_average",
            "explanation": f"PEG = {peg_ratio:.2f} is between {thresholds['below_average']['min']:.1f}-{thresholds['below_average']['max']:.1f} - overvalued",
            "thresholds_used": adjustment_source,
            "adjustment": adjustment
        }
    
    # Poor (but not extreme)
    if peg_ratio <= PEG_SPECIAL_CASES["extreme_high"]["threshold"]:
        return {
            "score": thresholds["poor"]["score"],
            "category": "poor",
            "explanation": f"PEG = {peg_ratio:.2f} is above {thresholds['poor']['min']:.1f} - significantly overvalued",
            "thresholds_used": adjustment_source,
            "adjustment": adjustment
        }
    
    # Extreme (capped)
    return {
        "score": PEG_SPECIAL_CASES["extreme_high"]["max_score"],
        "category": "extreme",
        "explanation": f"PEG = {peg_ratio:.2f} is extremely high (> 5.0) - severely overvalued",
        "thresholds_used": adjustment_source,
        "adjustment": adjustment
    }


# Example usage
if __name__ == "__main__":
    print("=== PEG Scoring Examples ===\n")
    
    # Example 1: Tech stock (high-growth sector)
    print("Example 1: Technology Stock")
    print(f"Adjustment for Technology sector: +{get_sector_peg_adjustment('Technology')}")
    result = calculate_peg_score(1.9, sector="Technology")
    print(f"PEG = 1.9 → Score: {result['score']} ({result['category']})")
    print(f"Explanation: {result['explanation']}")
    print(f"Thresholds used: {result['thresholds_used']}\n")
    
    # Example 2: Utility stock (low-growth sector)
    print("Example 2: Utility Stock")
    print(f"Adjustment for Utilities sector: {get_sector_peg_adjustment('Utilities')}")
    result = calculate_peg_score(1.4, sector="Utilities")
    print(f"PEG = 1.4 → Score: {result['score']} ({result['category']})")
    print(f"Explanation: {result['explanation']}")
    print(f"Thresholds used: {result['thresholds_used']}\n")
    
    # Example 3: Software (high-growth industry)
    print("Example 3: Software Company")
    result = calculate_peg_score(2.2, sector="Technology", industry="Software - Application")
    print(f"PEG = 2.2 → Score: {result['score']} ({result['category']})")
    print(f"Explanation: {result['explanation']}")
    print(f"Thresholds used: {result['thresholds_used']}\n")
    
    # Example 4: Bank (moderate growth)
    print("Example 4: Regional Bank")
    result = calculate_peg_score(1.2, sector="Financials", industry="Banks - Regional")
    print(f"PEG = 1.2 → Score: {result['score']} ({result['category']})")
    print(f"Explanation: {result['explanation']}")
    print(f"Thresholds used: {result['thresholds_used']}\n")
    
    # Example 5: Deeply undervalued
    print("Example 5: Deeply Undervalued Stock")
    result = calculate_peg_score(0.25, sector="Consumer Discretionary")
    print(f"PEG = 0.25 → Score: {result['score']} ({result['category']})")
    print(f"Explanation: {result['explanation']}\n")
