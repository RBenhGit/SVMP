"""
DIVIDEND SCORE - Hybrid Scoring System
Data sources: Market research, Dividend Aristocrats data, Sector analysis
Last updated: November 2025

Dividend scoring evaluates income generation and sustainability.
Uses hybrid approach: absolute thresholds for yield/growth, sector-relative for payout ratio.
"""

# ====================
# SECTOR DIVIDEND CHARACTERISTICS
# ====================

SECTOR_DIVIDEND_PROFILES = {
    "Technology": {
        "typical_yield_range": "0-2%",
        "average_yield": 1.0,
        "typical_payout_ratio_range": "15-35%",
        "average_payout_ratio": 25.0,
        "dividend_culture": "low",
        "note": "Growth-focused, reinvest in R&D, low payout ratios"
    },
    "Communication Services": {
        "typical_yield_range": "1-3%",
        "average_yield": 2.0,
        "typical_payout_ratio_range": "30-50%",
        "average_payout_ratio": 40.0,
        "dividend_culture": "moderate",
        "note": "Mix of growth and income, moderate payouts"
    },
    "Consumer Discretionary": {
        "typical_yield_range": "0-3%",
        "average_yield": 1.5,
        "typical_payout_ratio_range": "20-40%",
        "average_payout_ratio": 30.0,
        "dividend_culture": "low_to_moderate",
        "note": "Cyclical, variable dividend policies"
    },
    "Consumer Staples": {
        "typical_yield_range": "2-4%",
        "average_yield": 3.0,
        "typical_payout_ratio_range": "50-70%",
        "average_payout_ratio": 60.0,
        "dividend_culture": "high",
        "note": "Stable income, mature companies, high payouts"
    },
    "Energy": {
        "typical_yield_range": "3-6%",
        "average_yield": 4.5,
        "typical_payout_ratio_range": "40-60%",
        "average_payout_ratio": 50.0,
        "dividend_culture": "high",
        "note": "Cyclical, can cut dividends in downturns"
    },
    "Financials": {
        "typical_yield_range": "2-4%",
        "average_yield": 3.0,
        "typical_payout_ratio_range": "30-50%",
        "average_payout_ratio": 40.0,
        "dividend_culture": "moderate_to_high",
        "note": "Banks pay dividends, subject to regulatory requirements"
    },
    "Health Care": {
        "typical_yield_range": "1-3%",
        "average_yield": 2.0,
        "typical_payout_ratio_range": "30-50%",
        "average_payout_ratio": 40.0,
        "dividend_culture": "moderate",
        "note": "Pharma pays dividends, biotech typically doesn't"
    },
    "Industrials": {
        "typical_yield_range": "2-4%",
        "average_yield": 3.0,
        "typical_payout_ratio_range": "40-60%",
        "average_payout_ratio": 50.0,
        "dividend_culture": "moderate_to_high",
        "note": "Mature companies with steady dividends"
    },
    "Materials": {
        "typical_yield_range": "2-4%",
        "average_yield": 3.0,
        "typical_payout_ratio_range": "30-50%",
        "average_payout_ratio": 40.0,
        "dividend_culture": "moderate",
        "note": "Cyclical, dividend cuts possible in downturns"
    },
    "Real Estate": {
        "typical_yield_range": "3-6%",
        "average_yield": 4.0,
        "typical_payout_ratio_range": "70-100%",
        "average_payout_ratio": 85.0,
        "dividend_culture": "very_high",
        "note": "REITs legally required to distribute 90% of income"
    },
    "Utilities": {
        "typical_yield_range": "3-5%",
        "average_yield": 4.0,
        "typical_payout_ratio_range": "60-80%",
        "average_payout_ratio": 70.0,
        "dividend_culture": "very_high",
        "note": "Defensive, stable, high dividend payers"
    }
}

# ====================
# DIVIDEND YIELD SCORING (Absolute Thresholds)
# ====================

DIVIDEND_YIELD_THRESHOLDS = {
    "excellent": {
        "min": 4.0,
        "score": 100,
        "description": "Yield > 4% - High income generation"
    },
    "good": {
        "min": 3.0,
        "max": 4.0,
        "score": 80,
        "description": "Yield 3-4% - Good income"
    },
    "average": {
        "min": 2.0,
        "max": 3.0,
        "score": 60,
        "description": "Yield 2-3% - Moderate income"
    },
    "below_average": {
        "min": 1.0,
        "max": 2.0,
        "score": 40,
        "description": "Yield 1-2% - Low income"
    },
    "poor": {
        "min": 0.0,
        "max": 1.0,
        "score": 20,
        "description": "Yield < 1% - Minimal income"
    },
    "none": {
        "value": 0.0,
        "score": 0,
        "description": "No dividend - No income"
    }
}

# Special cases for yield
YIELD_SPECIAL_CASES = {
    "very_high": {
        "threshold": 6.0,
        "warning": True,
        "score": 90,  # Slightly lower than excellent due to risk
        "description": "Yield > 6% - Very high, check sustainability (possible value trap)"
    },
    "extreme_high": {
        "threshold": 10.0,
        "warning": True,
        "score": 70,
        "description": "Yield > 10% - Extreme, likely unsustainable or distressed"
    }
}

# ====================
# PAYOUT RATIO SCORING (Sector-Relative)
# ====================

PAYOUT_RATIO_THRESHOLDS = {
    "excellent": {
        "description": "Sustainable payout with room for growth",
        "score": 100
    },
    "good": {
        "description": "Healthy payout ratio",
        "score": 80
    },
    "average": {
        "description": "Moderate payout ratio",
        "score": 60
    },
    "below_average": {
        "description": "High payout ratio, less flexibility",
        "score": 40
    },
    "poor": {
        "description": "Unsustainable payout ratio",
        "score": 20
    }
}

# Sector-specific payout ratio ranges
SECTOR_PAYOUT_GUIDELINES = {
    "Technology": {
        "ideal_range": [15, 35],
        "acceptable_range": [0, 50],
        "concern_threshold": 60
    },
    "Communication Services": {
        "ideal_range": [30, 50],
        "acceptable_range": [20, 65],
        "concern_threshold": 75
    },
    "Consumer Discretionary": {
        "ideal_range": [20, 40],
        "acceptable_range": [0, 55],
        "concern_threshold": 70
    },
    "Consumer Staples": {
        "ideal_range": [50, 70],
        "acceptable_range": [40, 80],
        "concern_threshold": 90
    },
    "Energy": {
        "ideal_range": [40, 60],
        "acceptable_range": [30, 75],
        "concern_threshold": 85
    },
    "Financials": {
        "ideal_range": [30, 50],
        "acceptable_range": [20, 65],
        "concern_threshold": 75
    },
    "Health Care": {
        "ideal_range": [30, 50],
        "acceptable_range": [20, 65],
        "concern_threshold": 75
    },
    "Industrials": {
        "ideal_range": [40, 60],
        "acceptable_range": [30, 75],
        "concern_threshold": 85
    },
    "Materials": {
        "ideal_range": [30, 50],
        "acceptable_range": [20, 65],
        "concern_threshold": 75
    },
    "Real Estate": {
        "ideal_range": [75, 95],
        "acceptable_range": [70, 100],
        "concern_threshold": 105  # Over 100% is unsustainable
    },
    "Utilities": {
        "ideal_range": [60, 80],
        "acceptable_range": [50, 90],
        "concern_threshold": 95
    }
}

# ====================
# DIVIDEND GROWTH SCORING (Absolute Thresholds)
# ====================

DIVIDEND_GROWTH_THRESHOLDS = {
    "excellent": {
        "min": 10.0,
        "score": 100,
        "description": "Dividend growth > 10% - Strong income growth"
    },
    "good": {
        "min": 7.0,
        "max": 10.0,
        "score": 80,
        "description": "Dividend growth 7-10% - Good income growth"
    },
    "average": {
        "min": 4.0,
        "max": 7.0,
        "score": 60,
        "description": "Dividend growth 4-7% - Moderate growth, beats inflation"
    },
    "below_average": {
        "min": 1.0,
        "max": 4.0,
        "score": 40,
        "description": "Dividend growth 1-4% - Low growth, near inflation"
    },
    "poor": {
        "min": -100.0,
        "max": 1.0,
        "score": 20,
        "description": "Dividend growth < 1% or negative - Stagnant or declining"
    }
}

# ====================
# DIVIDEND CONSISTENCY SCORING
# ====================

DIVIDEND_CONSISTENCY_THRESHOLDS = {
    "aristocrat": {
        "min_years": 25,
        "score": 100,
        "description": "Dividend Aristocrat (25+ years) - Elite consistency"
    },
    "achiever": {
        "min_years": 10,
        "max_years": 24,
        "score": 85,
        "description": "Dividend Achiever (10-24 years) - Strong track record"
    },
    "established": {
        "min_years": 5,
        "max_years": 9,
        "score": 70,
        "description": "Established dividend (5-9 years) - Growing reliability"
    },
    "emerging": {
        "min_years": 2,
        "max_years": 4,
        "score": 50,
        "description": "Emerging dividend (2-4 years) - Building track record"
    },
    "new": {
        "min_years": 1,
        "max_years": 1,
        "score": 30,
        "description": "New dividend (1 year) - Unproven"
    },
    "none": {
        "years": 0,
        "score": 0,
        "description": "No dividend history"
    }
}

# ====================
# HELPER FUNCTIONS
# ====================

def calculate_dividend_yield_score(yield_percent):
    """
    Calculate score for dividend yield using absolute thresholds.
    
    Args:
        yield_percent (float): Dividend yield as percentage (e.g., 3.5 for 3.5%)
        
    Returns:
        dict: Score, category, explanation, and any warnings
    """
    if yield_percent is None or yield_percent == 0:
        return {
            "score": DIVIDEND_YIELD_THRESHOLDS["none"]["score"],
            "category": "none",
            "explanation": "No dividend paid",
            "warning": False
        }
    
    # Check for extreme high yield (potential value trap)
    if yield_percent >= YIELD_SPECIAL_CASES["extreme_high"]["threshold"]:
        return {
            "score": YIELD_SPECIAL_CASES["extreme_high"]["score"],
            "category": "extreme_high",
            "explanation": f"Yield of {yield_percent:.2f}% is extremely high - likely unsustainable or distressed",
            "warning": True
        }
    
    # Check for very high yield (warning flag)
    if yield_percent >= YIELD_SPECIAL_CASES["very_high"]["threshold"]:
        return {
            "score": YIELD_SPECIAL_CASES["very_high"]["score"],
            "category": "very_high",
            "explanation": f"Yield of {yield_percent:.2f}% is very high - verify sustainability",
            "warning": True
        }
    
    # Excellent
    if yield_percent >= DIVIDEND_YIELD_THRESHOLDS["excellent"]["min"]:
        return {
            "score": DIVIDEND_YIELD_THRESHOLDS["excellent"]["score"],
            "category": "excellent",
            "explanation": f"Yield of {yield_percent:.2f}% is excellent (> 4%)",
            "warning": False
        }
    
    # Good
    if DIVIDEND_YIELD_THRESHOLDS["good"]["min"] <= yield_percent < DIVIDEND_YIELD_THRESHOLDS["good"]["max"]:
        return {
            "score": DIVIDEND_YIELD_THRESHOLDS["good"]["score"],
            "category": "good",
            "explanation": f"Yield of {yield_percent:.2f}% is good (3-4%)",
            "warning": False
        }
    
    # Average
    if DIVIDEND_YIELD_THRESHOLDS["average"]["min"] <= yield_percent < DIVIDEND_YIELD_THRESHOLDS["average"]["max"]:
        return {
            "score": DIVIDEND_YIELD_THRESHOLDS["average"]["score"],
            "category": "average",
            "explanation": f"Yield of {yield_percent:.2f}% is average (2-3%)",
            "warning": False
        }
    
    # Below Average
    if DIVIDEND_YIELD_THRESHOLDS["below_average"]["min"] <= yield_percent < DIVIDEND_YIELD_THRESHOLDS["below_average"]["max"]:
        return {
            "score": DIVIDEND_YIELD_THRESHOLDS["below_average"]["score"],
            "category": "below_average",
            "explanation": f"Yield of {yield_percent:.2f}% is below average (1-2%)",
            "warning": False
        }
    
    # Poor
    return {
        "score": DIVIDEND_YIELD_THRESHOLDS["poor"]["score"],
        "category": "poor",
        "explanation": f"Yield of {yield_percent:.2f}% is poor (< 1%)",
        "warning": False
    }


def calculate_payout_ratio_score(payout_ratio_percent, sector=None):
    """
    Calculate score for payout ratio using sector-relative scoring.
    
    Args:
        payout_ratio_percent (float): Payout ratio as percentage
        sector (str, optional): Sector name for context
        
    Returns:
        dict: Score, category, explanation, and sustainability assessment
    """
    if payout_ratio_percent is None:
        return {
            "score": 0,
            "category": "unknown",
            "explanation": "Payout ratio data not available",
            "sustainable": None
        }
    
    # Negative payout (company losing money but paying dividend)
    if payout_ratio_percent < 0:
        return {
            "score": 10,
            "category": "unsustainable",
            "explanation": "Negative payout ratio - company is losing money but paying dividend (unsustainable)",
            "sustainable": False
        }
    
    # Get sector guidelines
    guidelines = SECTOR_PAYOUT_GUIDELINES.get(sector, {
        "ideal_range": [30, 60],
        "acceptable_range": [20, 75],
        "concern_threshold": 85
    })
    
    ideal_min, ideal_max = guidelines["ideal_range"]
    accept_min, accept_max = guidelines["acceptable_range"]
    concern = guidelines["concern_threshold"]
    
    sector_note = f" for {sector} sector" if sector else ""
    
    # Unsustainable (above concern threshold)
    if payout_ratio_percent >= concern:
        return {
            "score": PAYOUT_RATIO_THRESHOLDS["poor"]["score"],
            "category": "poor",
            "explanation": f"Payout ratio of {payout_ratio_percent:.1f}% is above sustainable threshold{sector_note}",
            "sustainable": False,
            "ideal_range": guidelines["ideal_range"]
        }
    
    # Ideal range (excellent)
    if ideal_min <= payout_ratio_percent <= ideal_max:
        return {
            "score": PAYOUT_RATIO_THRESHOLDS["excellent"]["score"],
            "category": "excellent",
            "explanation": f"Payout ratio of {payout_ratio_percent:.1f}% is in ideal range{sector_note}",
            "sustainable": True,
            "ideal_range": guidelines["ideal_range"]
        }
    
    # Within acceptable range
    if accept_min <= payout_ratio_percent < ideal_min:
        return {
            "score": PAYOUT_RATIO_THRESHOLDS["good"]["score"],
            "category": "good",
            "explanation": f"Payout ratio of {payout_ratio_percent:.1f}% is sustainable but below ideal{sector_note}",
            "sustainable": True,
            "ideal_range": guidelines["ideal_range"]
        }
    
    if ideal_max < payout_ratio_percent <= accept_max:
        return {
            "score": PAYOUT_RATIO_THRESHOLDS["average"]["score"],
            "category": "average",
            "explanation": f"Payout ratio of {payout_ratio_percent:.1f}% is acceptable but elevated{sector_note}",
            "sustainable": True,
            "ideal_range": guidelines["ideal_range"]
        }
    
    # High but not yet concerning
    if accept_max < payout_ratio_percent < concern:
        return {
            "score": PAYOUT_RATIO_THRESHOLDS["below_average"]["score"],
            "category": "below_average",
            "explanation": f"Payout ratio of {payout_ratio_percent:.1f}% is high - monitor sustainability{sector_note}",
            "sustainable": False,
            "ideal_range": guidelines["ideal_range"]
        }
    
    # Very low (growth-focused, retaining earnings)
    if payout_ratio_percent < accept_min:
        return {
            "score": PAYOUT_RATIO_THRESHOLDS["average"]["score"],
            "category": "average",
            "explanation": f"Payout ratio of {payout_ratio_percent:.1f}% is low - company retaining earnings for growth{sector_note}",
            "sustainable": True,
            "ideal_range": guidelines["ideal_range"]
        }


def calculate_dividend_growth_score(growth_percent):
    """
    Calculate score for dividend growth rate using absolute thresholds.
    
    Args:
        growth_percent (float): Dividend growth rate as percentage
        
    Returns:
        dict: Score, category, and explanation
    """
    if growth_percent is None:
        return {
            "score": 0,
            "category": "unknown",
            "explanation": "Dividend growth data not available"
        }
    
    # Excellent
    if growth_percent >= DIVIDEND_GROWTH_THRESHOLDS["excellent"]["min"]:
        return {
            "score": DIVIDEND_GROWTH_THRESHOLDS["excellent"]["score"],
            "category": "excellent",
            "explanation": f"Dividend growth of {growth_percent:.1f}% is excellent (> 10%)"
        }
    
    # Good
    if DIVIDEND_GROWTH_THRESHOLDS["good"]["min"] <= growth_percent < DIVIDEND_GROWTH_THRESHOLDS["good"]["max"]:
        return {
            "score": DIVIDEND_GROWTH_THRESHOLDS["good"]["score"],
            "category": "good",
            "explanation": f"Dividend growth of {growth_percent:.1f}% is good (7-10%)"
        }
    
    # Average
    if DIVIDEND_GROWTH_THRESHOLDS["average"]["min"] <= growth_percent < DIVIDEND_GROWTH_THRESHOLDS["average"]["max"]:
        return {
            "score": DIVIDEND_GROWTH_THRESHOLDS["average"]["score"],
            "category": "average",
            "explanation": f"Dividend growth of {growth_percent:.1f}% is average (4-7%)"
        }
    
    # Below Average
    if DIVIDEND_GROWTH_THRESHOLDS["below_average"]["min"] <= growth_percent < DIVIDEND_GROWTH_THRESHOLDS["below_average"]["max"]:
        return {
            "score": DIVIDEND_GROWTH_THRESHOLDS["below_average"]["score"],
            "category": "below_average",
            "explanation": f"Dividend growth of {growth_percent:.1f}% is below average (1-4%)"
        }
    
    # Poor (negative or near-zero)
    return {
        "score": DIVIDEND_GROWTH_THRESHOLDS["poor"]["score"],
        "category": "poor",
        "explanation": f"Dividend growth of {growth_percent:.1f}% is poor (< 1% or negative)"
    }


def calculate_dividend_consistency_score(consecutive_years):
    """
    Calculate score for dividend consistency based on years of consecutive increases.
    
    Args:
        consecutive_years (int): Number of consecutive years of dividend increases
        
    Returns:
        dict: Score, category, explanation, and special status
    """
    if consecutive_years is None or consecutive_years == 0:
        return {
            "score": DIVIDEND_CONSISTENCY_THRESHOLDS["none"]["score"],
            "category": "none",
            "explanation": "No dividend or no consistent history",
            "special_status": None
        }
    
    # Dividend Aristocrat (25+ years)
    if consecutive_years >= DIVIDEND_CONSISTENCY_THRESHOLDS["aristocrat"]["min_years"]:
        return {
            "score": DIVIDEND_CONSISTENCY_THRESHOLDS["aristocrat"]["score"],
            "category": "aristocrat",
            "explanation": f"{consecutive_years} years of increases - Dividend Aristocrat",
            "special_status": "Dividend Aristocrat"
        }
    
    # Dividend Achiever (10-24 years)
    if (DIVIDEND_CONSISTENCY_THRESHOLDS["achiever"]["min_years"] <= consecutive_years 
        <= DIVIDEND_CONSISTENCY_THRESHOLDS["achiever"]["max_years"]):
        return {
            "score": DIVIDEND_CONSISTENCY_THRESHOLDS["achiever"]["score"],
            "category": "achiever",
            "explanation": f"{consecutive_years} years of increases - Dividend Achiever",
            "special_status": "Dividend Achiever"
        }
    
    # Established (5-9 years)
    if (DIVIDEND_CONSISTENCY_THRESHOLDS["established"]["min_years"] <= consecutive_years 
        <= DIVIDEND_CONSISTENCY_THRESHOLDS["established"]["max_years"]):
        return {
            "score": DIVIDEND_CONSISTENCY_THRESHOLDS["established"]["score"],
            "category": "established",
            "explanation": f"{consecutive_years} years of increases - Established dividend",
            "special_status": None
        }
    
    # Emerging (2-4 years)
    if (DIVIDEND_CONSISTENCY_THRESHOLDS["emerging"]["min_years"] <= consecutive_years 
        <= DIVIDEND_CONSISTENCY_THRESHOLDS["emerging"]["max_years"]):
        return {
            "score": DIVIDEND_CONSISTENCY_THRESHOLDS["emerging"]["score"],
            "category": "emerging",
            "explanation": f"{consecutive_years} years of increases - Emerging track record",
            "special_status": None
        }
    
    # New (1 year)
    return {
        "score": DIVIDEND_CONSISTENCY_THRESHOLDS["new"]["score"],
        "category": "new",
        "explanation": f"{consecutive_years} year of increases - New dividend",
        "special_status": None
    }


# ====================
# OVERALL DIVIDEND SCORE CALCULATION
# ====================

def calculate_overall_dividend_score(dividend_metrics, sector=None):
    """
    Calculate overall DIVIDEND score from all 4 metrics.
    
    Args:
        dividend_metrics (dict): Dictionary with dividend metrics:
            - dividend_yield_percent
            - payout_ratio_percent
            - dividend_growth_rate_percent
            - consecutive_years_of_increases
        sector (str, optional): Sector name for payout ratio context
        
    Returns:
        dict: Overall dividend score and individual metric scores
    """
    # Weights for each metric
    weights = {
        "dividend_yield_percent": 0.35,
        "payout_ratio_percent": 0.25,
        "dividend_growth_rate_percent": 0.25,
        "consecutive_years_of_increases": 0.15
    }
    
    individual_scores = {}
    total_weight = 0
    weighted_score = 0
    
    # Dividend Yield
    yield_val = dividend_metrics.get("dividend_yield_percent")
    if yield_val is not None:
        result = calculate_dividend_yield_score(yield_val)
        individual_scores["dividend_yield"] = result
        weighted_score += result["score"] * weights["dividend_yield_percent"]
        total_weight += weights["dividend_yield_percent"]
    
    # Payout Ratio
    payout_val = dividend_metrics.get("payout_ratio_percent")
    if payout_val is not None:
        result = calculate_payout_ratio_score(payout_val, sector)
        individual_scores["payout_ratio"] = result
        weighted_score += result["score"] * weights["payout_ratio_percent"]
        total_weight += weights["payout_ratio_percent"]
    
    # Dividend Growth
    growth_val = dividend_metrics.get("dividend_growth_rate_percent")
    if growth_val is not None:
        result = calculate_dividend_growth_score(growth_val)
        individual_scores["dividend_growth"] = result
        weighted_score += result["score"] * weights["dividend_growth_rate_percent"]
        total_weight += weights["dividend_growth_rate_percent"]
    
    # Dividend Consistency
    years_val = dividend_metrics.get("consecutive_years_of_increases")
    if years_val is not None:
        result = calculate_dividend_consistency_score(years_val)
        individual_scores["dividend_consistency"] = result
        weighted_score += result["score"] * weights["consecutive_years_of_increases"]
        total_weight += weights["consecutive_years_of_increases"]
    
    # Normalize if some metrics are missing
    if total_weight > 0:
        final_score = weighted_score / total_weight
    else:
        final_score = 0
    
    return {
        "overall_dividend_score": round(final_score, 1),
        "individual_scores": individual_scores,
        "weights_used": weights
    }


# ====================
# EXAMPLE USAGE
# ====================

if __name__ == "__main__":
    print("=== Dividend Score Examples ===\n")
    
    # Example 1: Dividend Aristocrat (strong dividend stock)
    print("Example 1: Dividend Aristocrat - Johnson & Johnson Style")
    dividend_metrics = {
        "dividend_yield_percent": 3.2,
        "payout_ratio_percent": 45.0,
        "dividend_growth_rate_percent": 6.5,
        "consecutive_years_of_increases": 61
    }
    result = calculate_overall_dividend_score(dividend_metrics, sector="Health Care")
    print(f"Overall Dividend Score: {result['overall_dividend_score']}/100")
    print("\nIndividual Scores:")
    for metric, score_data in result['individual_scores'].items():
        print(f"  {metric}: {score_data['score']}/100 ({score_data['category']})")
        print(f"    {score_data['explanation']}")
    print()
    
    # Example 2: High-yield utility
    print("\nExample 2: Electric Utility - High Yield")
    dividend_metrics = {
        "dividend_yield_percent": 4.8,
        "payout_ratio_percent": 72.0,
        "dividend_growth_rate_percent": 3.5,
        "consecutive_years_of_increases": 18
    }
    result = calculate_overall_dividend_score(dividend_metrics, sector="Utilities")
    print(f"Overall Dividend Score: {result['overall_dividend_score']}/100")
    print("\nKey Metrics:")
    print(f"  Yield: {result['individual_scores']['dividend_yield']['score']}/100")
    print(f"  Payout Ratio: {result['individual_scores']['payout_ratio']['score']}/100")
    print(f"  Consistency: {result['individual_scores']['dividend_consistency']['score']}/100")
    print()
    
    # Example 3: Tech company (low dividend focus)
    print("\nExample 3: Tech Giant - Low Dividend")
    dividend_metrics = {
        "dividend_yield_percent": 0.5,
        "payout_ratio_percent": 15.0,
        "dividend_growth_rate_percent": 8.0,
        "consecutive_years_of_increases": 12
    }
    result = calculate_overall_dividend_score(dividend_metrics, sector="Technology")
    print(f"Overall Dividend Score: {result['overall_dividend_score']}/100")
    print("(Lower score expected for growth-focused tech)")
    print()
    
    # Example 4: REIT (high yield, high payout)
    print("\nExample 4: REIT - High Yield Model")
    dividend_metrics = {
        "dividend_yield_percent": 5.2,
        "payout_ratio_percent": 88.0,
        "dividend_growth_rate_percent": 4.2,
        "consecutive_years_of_increases": 8
    }
    result = calculate_overall_dividend_score(dividend_metrics, sector="Real Estate")
    print(f"Overall Dividend Score: {result['overall_dividend_score']}/100")
    print("\nREIT-specific characteristics:")
    print(f"  High yield appropriate: {result['individual_scores']['dividend_yield']['explanation']}")
    print(f"  High payout expected: {result['individual_scores']['payout_ratio']['explanation']}")
    print()
    
    # Example 5: Unsustainable dividend (value trap warning)
    print("\nExample 5: Potential Value Trap - Unsustainable Dividend")
    dividend_metrics = {
        "dividend_yield_percent": 11.5,
        "payout_ratio_percent": 125.0,
        "dividend_growth_rate_percent": -5.0,
        "consecutive_years_of_increases": 0
    }
    result = calculate_overall_dividend_score(dividend_metrics, sector="Energy")
    print(f"Overall Dividend Score: {result['overall_dividend_score']}/100")
    print("\n⚠️ Warning Signs:")
    print(f"  Yield: {result['individual_scores']['dividend_yield']['explanation']}")
    if result['individual_scores']['dividend_yield'].get('warning'):
        print("    WARNING: Extremely high yield may indicate distress")
    print(f"  Payout: {result['individual_scores']['payout_ratio']['explanation']}")
    print(f"  Growth: {result['individual_scores']['dividend_growth']['explanation']}")
    print()
    
    # Example 6: No dividend (growth stock)
    print("\nExample 6: Growth Stock - No Dividend")
    dividend_metrics = {
        "dividend_yield_percent": 0.0,
        "payout_ratio_percent": 0.0,
        "dividend_growth_rate_percent": None,
        "consecutive_years_of_increases": 0
    }
    result = calculate_overall_dividend_score(dividend_metrics, sector="Technology")
    print(f"Overall Dividend Score: {result['overall_dividend_score']}/100")
    print("(Zero score expected - company reinvests all earnings)")
