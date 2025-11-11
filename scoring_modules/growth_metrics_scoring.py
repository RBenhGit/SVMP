"""
GROWTH METRICS - Sector-Relative Scoring with Maturity Adjustments
Data sources: NYU Stern (Jan 2025), Market Research, Historical Growth Data
Last updated: November 2025

Growth metrics measure how fast a company is expanding its revenues, earnings, and cash flows.
Scoring is sector-relative because growth expectations vary dramatically by industry.
Additionally adjusted for company maturity stage (startup/growth/mature/declining).
"""

# ====================
# SECTOR GROWTH EXPECTATIONS (GICS Level 1)
# ====================

SECTOR_GROWTH_EXPECTATIONS = {
    "Technology": {
        "expected_revenue_growth": 15.0,
        "expected_eps_growth": 18.0,
        "expected_fcf_growth": 16.0,
        "growth_category": "high_growth",
        "range": "12-25%",
        "note": "AI, cloud, and software drive high growth expectations"
    },
    "Communication Services": {
        "expected_revenue_growth": 8.0,
        "expected_eps_growth": 10.0,
        "expected_fcf_growth": 9.0,
        "growth_category": "moderate_growth",
        "range": "6-12%",
        "note": "Streaming and digital advertising provide moderate growth"
    },
    "Consumer Discretionary": {
        "expected_revenue_growth": 10.0,
        "expected_eps_growth": 12.0,
        "expected_fcf_growth": 11.0,
        "growth_category": "moderate_growth",
        "range": "8-15%",
        "note": "Consumer spending trends drive growth, cyclical"
    },
    "Consumer Staples": {
        "expected_revenue_growth": 4.0,
        "expected_eps_growth": 5.0,
        "expected_fcf_growth": 4.5,
        "growth_category": "low_growth",
        "range": "3-7%",
        "note": "Mature, stable markets with slow population growth"
    },
    "Energy": {
        "expected_revenue_growth": 6.0,
        "expected_eps_growth": 8.0,
        "expected_fcf_growth": 7.0,
        "growth_category": "cyclical",
        "range": "Variable, commodity-driven",
        "note": "Highly cyclical, tied to oil/gas prices"
    },
    "Financials": {
        "expected_revenue_growth": 7.0,
        "expected_eps_growth": 9.0,
        "expected_fcf_growth": 8.0,
        "growth_category": "moderate_growth",
        "range": "5-12%",
        "note": "Interest rate and economic cycle dependent"
    },
    "Health Care": {
        "expected_revenue_growth": 12.0,
        "expected_eps_growth": 14.0,
        "expected_fcf_growth": 13.0,
        "growth_category": "high_growth",
        "range": "10-20%",
        "note": "Innovation and aging demographics drive growth"
    },
    "Industrials": {
        "expected_revenue_growth": 8.0,
        "expected_eps_growth": 10.0,
        "expected_fcf_growth": 9.0,
        "growth_category": "moderate_growth",
        "range": "6-12%",
        "note": "Infrastructure and industrial activity drive growth"
    },
    "Materials": {
        "expected_revenue_growth": 5.0,
        "expected_eps_growth": 7.0,
        "expected_fcf_growth": 6.0,
        "growth_category": "cyclical",
        "range": "Variable, commodity-driven",
        "note": "Cyclical, commodity-price dependent"
    },
    "Real Estate": {
        "expected_revenue_growth": 5.0,
        "expected_eps_growth": 6.0,
        "expected_fcf_growth": 5.5,
        "growth_category": "low_growth",
        "range": "4-8%",
        "note": "Mature sector, rent and occupancy growth"
    },
    "Utilities": {
        "expected_revenue_growth": 3.0,
        "expected_eps_growth": 4.0,
        "expected_fcf_growth": 3.5,
        "growth_category": "low_growth",
        "range": "2-5%",
        "note": "Regulated, stable, defensive - minimal growth"
    }
}

# ====================
# INDUSTRY-SPECIFIC GROWTH EXPECTATIONS
# ====================

# More granular expectations for specific industries
INDUSTRY_GROWTH_EXPECTATIONS = {
    # High-Growth Industries (15-30%)
    "Software - Application": {"revenue": 18.0, "eps": 22.0, "fcf": 20.0},
    "Software - Infrastructure": {"revenue": 16.0, "eps": 20.0, "fcf": 18.0},
    "Semiconductors": {"revenue": 15.0, "eps": 18.0, "fcf": 16.0},
    "Biotechnology": {"revenue": 20.0, "eps": 25.0, "fcf": 22.0},
    "Internet Retail": {"revenue": 14.0, "eps": 16.0, "fcf": 15.0},
    "Health Information Services": {"revenue": 13.0, "eps": 15.0, "fcf": 14.0},
    
    # Moderate-Growth Industries (8-15%)
    "Medical Devices": {"revenue": 10.0, "eps": 12.0, "fcf": 11.0},
    "Drug Manufacturers - General": {"revenue": 8.0, "eps": 10.0, "fcf": 9.0},
    "Aerospace & Defense": {"revenue": 9.0, "eps": 11.0, "fcf": 10.0},
    "Capital Markets": {"revenue": 8.0, "eps": 10.0, "fcf": 9.0},
    "Restaurants": {"revenue": 9.0, "eps": 11.0, "fcf": 10.0},
    "Specialty Retail": {"revenue": 7.0, "eps": 9.0, "fcf": 8.0},
    
    # Low-Growth Industries (3-8%)
    "Utilities - Regulated Electric": {"revenue": 3.0, "eps": 4.0, "fcf": 3.5},
    "Consumer Staples": {"revenue": 4.0, "eps": 5.0, "fcf": 4.5},
    "Tobacco": {"revenue": 2.0, "eps": 3.0, "fcf": 2.5},
    "Banks - Regional": {"revenue": 5.0, "eps": 7.0, "fcf": 6.0},
    "REIT - Diversified": {"revenue": 5.0, "eps": 6.0, "fcf": 5.5},
    "Packaged Foods": {"revenue": 4.0, "eps": 5.0, "fcf": 4.5},
    
    # Cyclical Industries (Variable)
    "Oil & Gas E&P": {"revenue": 6.0, "eps": 8.0, "fcf": 7.0},
    "Metals & Mining": {"revenue": 5.0, "eps": 7.0, "fcf": 6.0},
    "Chemicals": {"revenue": 6.0, "eps": 8.0, "fcf": 7.0},
    "Auto Manufacturers": {"revenue": 5.0, "eps": 7.0, "fcf": 6.0},
}

# ====================
# COMPANY MATURITY STAGES
# ====================

MATURITY_STAGES = {
    "startup": {
        "description": "Young company, rapid expansion, often unprofitable",
        "market_cap_max_billions": 2.0,
        "typical_age_years": "0-5",
        "growth_multiplier": 2.0,  # Expect 2x sector average growth
        "negative_earnings_acceptable": True,
        "adjustment_note": "High growth expectations, losses acceptable"
    },
    "growth": {
        "description": "Established growth company, scaling operations",
        "market_cap_range_billions": [2.0, 50.0],
        "typical_age_years": "5-15",
        "growth_multiplier": 1.3,  # Expect 1.3x sector average growth
        "negative_earnings_acceptable": False,
        "adjustment_note": "Above-average growth expected"
    },
    "mature": {
        "description": "Large, established company with stable growth",
        "market_cap_min_billions": 50.0,
        "typical_age_years": "15+",
        "growth_multiplier": 0.8,  # Expect 0.8x sector average (below average)
        "negative_earnings_acceptable": False,
        "adjustment_note": "Focus on stability and margins rather than growth"
    },
    "declining": {
        "description": "Company in mature/declining market, restructuring",
        "indicators": ["Negative growth for 2+ years", "Market share loss"],
        "growth_multiplier": 0.5,  # Low expectations
        "negative_earnings_acceptable": False,
        "adjustment_note": "Low growth expectations, focus on turnaround"
    }
}

# ====================
# GROWTH SCORING THRESHOLDS (Sector-Relative)
# ====================

# Scoring based on deviation from sector expectation
GROWTH_SCORING_THRESHOLDS = {
    "excellent": {
        "threshold": 0.50,  # 50% above sector expectation
        "score": 100,
        "description": "Growth is 50%+ above sector expectation - exceptional"
    },
    "good": {
        "threshold_min": 0.25,
        "threshold_max": 0.50,  # 25-50% above sector expectation
        "score": 80,
        "description": "Growth is 25-50% above sector expectation - strong"
    },
    "average": {
        "threshold_min": -0.15,
        "threshold_max": 0.25,  # Within -15% to +25% of sector expectation
        "score": 60,
        "description": "Growth is near sector expectation - average"
    },
    "below_average": {
        "threshold_min": -0.40,
        "threshold_max": -0.15,  # 15-40% below sector expectation
        "score": 40,
        "description": "Growth is 15-40% below sector expectation - weak"
    },
    "poor": {
        "threshold": -0.40,  # 40%+ below sector expectation
        "score": 20,
        "description": "Growth is 40%+ below sector expectation - poor"
    }
}

# Special cases for negative growth
GROWTH_SPECIAL_CASES = {
    "negative_growth": {
        "score": 10,
        "description": "Negative growth - company is shrinking"
    },
    "exceptional_growth": {
        "threshold": 1.0,  # 100%+ above sector expectation
        "bonus": 10,
        "max_score": 100,
        "description": "Exceptional growth - 100%+ above sector expectation"
    },
    "stagnant": {
        "threshold": 0.02,  # Less than 2% growth
        "score": 30,
        "description": "Near-zero growth - company is stagnant"
    }
}

# ====================
# HELPER FUNCTIONS
# ====================

def determine_maturity_stage(market_cap_billions, revenue_growth_3y_cagr=None, company_age_years=None):
    """
    Determine company maturity stage based on size and growth characteristics.
    
    Args:
        market_cap_billions (float): Market capitalization in billions
        revenue_growth_3y_cagr (float, optional): 3-year revenue CAGR for additional context
        company_age_years (int, optional): Company age for additional context
        
    Returns:
        str: Maturity stage ('startup', 'growth', 'mature', 'declining')
    """
    # Check for declining (negative growth for extended period)
    if revenue_growth_3y_cagr is not None and revenue_growth_3y_cagr < -5:
        return "declining"
    
    # Size-based classification
    if market_cap_billions < 2.0:
        return "startup"
    elif market_cap_billions < 50.0:
        return "growth"
    else:
        return "mature"


def get_sector_growth_expectation(sector, metric_type="revenue"):
    """
    Get expected growth rate for a sector and metric type.
    
    Args:
        sector (str): Sector name
        metric_type (str): 'revenue', 'eps', or 'fcf'
        
    Returns:
        float: Expected growth rate (%), or None if not found
    """
    sector_data = SECTOR_GROWTH_EXPECTATIONS.get(sector)
    if not sector_data:
        return None
    
    metric_map = {
        "revenue": "expected_revenue_growth",
        "eps": "expected_eps_growth",
        "fcf": "expected_fcf_growth"
    }
    
    metric_key = metric_map.get(metric_type)
    if metric_key:
        return sector_data.get(metric_key)
    
    return None


def get_industry_growth_expectation(industry, metric_type="revenue"):
    """
    Get expected growth rate for a specific industry.
    
    Args:
        industry (str): Industry name
        metric_type (str): 'revenue', 'eps', or 'fcf'
        
    Returns:
        float: Expected growth rate (%), or None if not found
    """
    industry_data = INDUSTRY_GROWTH_EXPECTATIONS.get(industry)
    if industry_data:
        return industry_data.get(metric_type)
    return None


def calculate_adjusted_expectation(base_expectation, maturity_stage):
    """
    Adjust growth expectation based on company maturity.
    
    Args:
        base_expectation (float): Base sector/industry growth expectation
        maturity_stage (str): Company maturity stage
        
    Returns:
        float: Adjusted growth expectation
    """
    stage_data = MATURITY_STAGES.get(maturity_stage)
    if stage_data:
        multiplier = stage_data["growth_multiplier"]
        return base_expectation * multiplier
    return base_expectation


def calculate_growth_metric_score(actual_growth, metric_type, sector=None, industry=None, 
                                  maturity_stage="mature", market_cap_billions=None):
    """
    Calculate score for a single growth metric using sector-relative scoring with maturity adjustments.
    
    Args:
        actual_growth (float): Actual growth rate (%)
        metric_type (str): 'revenue', 'eps', or 'fcf'
        sector (str, optional): Sector name
        industry (str, optional): Industry name for more specific expectations
        maturity_stage (str): Company maturity stage
        market_cap_billions (float, optional): Market cap to auto-determine maturity
        
    Returns:
        dict: Score, category, explanation, and reference values
    """
    # Auto-determine maturity if not provided but market cap is
    if market_cap_billions and maturity_stage == "mature":
        maturity_stage = determine_maturity_stage(market_cap_billions, actual_growth)
    
    # Handle negative growth
    if actual_growth < 0:
        # Check if it's a startup (negative acceptable)
        stage_data = MATURITY_STAGES.get(maturity_stage, {})
        if stage_data.get("negative_earnings_acceptable") and metric_type == "eps":
            return {
                "score": 50,
                "category": "startup_negative",
                "explanation": f"Negative {metric_type} growth acceptable for startup stage",
                "expected_growth": None,
                "actual_growth": actual_growth,
                "maturity_adjustment": "Startup phase"
            }
        else:
            return {
                "score": GROWTH_SPECIAL_CASES["negative_growth"]["score"],
                "category": "negative",
                "explanation": f"{metric_type.upper()} growth is negative ({actual_growth:.1f}%) - company is shrinking",
                "expected_growth": None,
                "actual_growth": actual_growth
            }
    
    # Handle near-zero growth (stagnant)
    if 0 <= actual_growth < GROWTH_SPECIAL_CASES["stagnant"]["threshold"]:
        return {
            "score": GROWTH_SPECIAL_CASES["stagnant"]["score"],
            "category": "stagnant",
            "explanation": f"{metric_type.upper()} growth is near zero ({actual_growth:.1f}%) - company is stagnant",
            "expected_growth": None,
            "actual_growth": actual_growth
        }
    
    # Get base expectation (prefer industry, fall back to sector)
    base_expectation = None
    expectation_source = ""
    
    if industry:
        base_expectation = get_industry_growth_expectation(industry, metric_type)
        if base_expectation:
            expectation_source = f"{industry} industry"
    
    if not base_expectation and sector:
        base_expectation = get_sector_growth_expectation(sector, metric_type)
        if base_expectation:
            expectation_source = f"{sector} sector"
    
    if not base_expectation:
        # Market default fallback
        market_defaults = {"revenue": 8.0, "eps": 10.0, "fcf": 9.0}
        base_expectation = market_defaults.get(metric_type, 8.0)
        expectation_source = "market default"
    
    # Apply maturity adjustment
    adjusted_expectation = calculate_adjusted_expectation(base_expectation, maturity_stage)
    maturity_info = MATURITY_STAGES.get(maturity_stage, {})
    
    # Calculate deviation from adjusted expectation
    if adjusted_expectation > 0:
        deviation = (actual_growth - adjusted_expectation) / adjusted_expectation
    else:
        deviation = 0
    
    # Exceptional growth (100%+ above expectation)
    if deviation >= GROWTH_SPECIAL_CASES["exceptional_growth"]["threshold"]:
        base_score = GROWTH_SCORING_THRESHOLDS["excellent"]["score"]
        bonus = GROWTH_SPECIAL_CASES["exceptional_growth"]["bonus"]
        final_score = min(base_score + bonus, GROWTH_SPECIAL_CASES["exceptional_growth"]["max_score"])
        return {
            "score": final_score,
            "category": "exceptional",
            "explanation": f"{metric_type.upper()} growth of {actual_growth:.1f}% is exceptional ({deviation*100:.0f}% above adjusted expectation of {adjusted_expectation:.1f}% for {maturity_stage} company)",
            "expected_growth": adjusted_expectation,
            "actual_growth": actual_growth,
            "deviation_percent": deviation * 100,
            "expectation_source": expectation_source,
            "maturity_stage": maturity_stage
        }
    
    # Excellent
    if deviation >= GROWTH_SCORING_THRESHOLDS["excellent"]["threshold"]:
        return {
            "score": GROWTH_SCORING_THRESHOLDS["excellent"]["score"],
            "category": "excellent",
            "explanation": f"{metric_type.upper()} growth of {actual_growth:.1f}% is excellent ({deviation*100:.0f}% above adjusted expectation of {adjusted_expectation:.1f}% for {maturity_stage} company)",
            "expected_growth": adjusted_expectation,
            "actual_growth": actual_growth,
            "deviation_percent": deviation * 100,
            "expectation_source": expectation_source,
            "maturity_stage": maturity_stage
        }
    
    # Good
    if GROWTH_SCORING_THRESHOLDS["good"]["threshold_min"] <= deviation < GROWTH_SCORING_THRESHOLDS["good"]["threshold_max"]:
        return {
            "score": GROWTH_SCORING_THRESHOLDS["good"]["score"],
            "category": "good",
            "explanation": f"{metric_type.upper()} growth of {actual_growth:.1f}% is good ({deviation*100:.0f}% above adjusted expectation of {adjusted_expectation:.1f}%)",
            "expected_growth": adjusted_expectation,
            "actual_growth": actual_growth,
            "deviation_percent": deviation * 100,
            "expectation_source": expectation_source,
            "maturity_stage": maturity_stage
        }
    
    # Average
    if GROWTH_SCORING_THRESHOLDS["average"]["threshold_min"] <= deviation < GROWTH_SCORING_THRESHOLDS["average"]["threshold_max"]:
        return {
            "score": GROWTH_SCORING_THRESHOLDS["average"]["score"],
            "category": "average",
            "explanation": f"{metric_type.upper()} growth of {actual_growth:.1f}% is average (near adjusted expectation of {adjusted_expectation:.1f}%)",
            "expected_growth": adjusted_expectation,
            "actual_growth": actual_growth,
            "deviation_percent": deviation * 100,
            "expectation_source": expectation_source,
            "maturity_stage": maturity_stage
        }
    
    # Below Average
    if GROWTH_SCORING_THRESHOLDS["below_average"]["threshold_min"] <= deviation < GROWTH_SCORING_THRESHOLDS["below_average"]["threshold_max"]:
        return {
            "score": GROWTH_SCORING_THRESHOLDS["below_average"]["score"],
            "category": "below_average",
            "explanation": f"{metric_type.upper()} growth of {actual_growth:.1f}% is below average ({abs(deviation)*100:.0f}% below adjusted expectation of {adjusted_expectation:.1f}%)",
            "expected_growth": adjusted_expectation,
            "actual_growth": actual_growth,
            "deviation_percent": deviation * 100,
            "expectation_source": expectation_source,
            "maturity_stage": maturity_stage
        }
    
    # Poor
    return {
        "score": GROWTH_SCORING_THRESHOLDS["poor"]["score"],
        "category": "poor",
        "explanation": f"{metric_type.upper()} growth of {actual_growth:.1f}% is poor ({abs(deviation)*100:.0f}% below adjusted expectation of {adjusted_expectation:.1f}%)",
        "expected_growth": adjusted_expectation,
        "actual_growth": actual_growth,
        "deviation_percent": deviation * 100,
        "expectation_source": expectation_source,
        "maturity_stage": maturity_stage
    }


# ====================
# OVERALL GROWTH SCORE CALCULATION
# ====================

def calculate_overall_growth_score(growth_metrics, sector=None, industry=None, 
                                   market_cap_billions=None, maturity_stage=None):
    """
    Calculate overall GROWTH score from all 5 metrics.
    
    Args:
        growth_metrics (dict): Dictionary with all growth metrics:
            - revenue_growth_yoy_percent
            - revenue_growth_3y_cagr_percent
            - eps_growth_yoy_percent
            - eps_growth_3y_cagr_percent
            - fcf_growth_yoy_percent
        sector (str, optional): Sector name
        industry (str, optional): Industry name
        market_cap_billions (float, optional): Market cap for maturity determination
        maturity_stage (str, optional): Manually specified maturity stage
        
    Returns:
        dict: Overall growth score and individual metric scores
    """
    # Auto-determine maturity stage if not provided
    if not maturity_stage and market_cap_billions:
        revenue_3y = growth_metrics.get("revenue_growth_3y_cagr_percent")
        maturity_stage = determine_maturity_stage(market_cap_billions, revenue_3y)
    elif not maturity_stage:
        maturity_stage = "mature"  # Default
    
    # Weights for each metric
    weights = {
        "revenue_growth_yoy_percent": 0.25,
        "revenue_growth_3y_cagr_percent": 0.20,
        "eps_growth_yoy_percent": 0.25,
        "eps_growth_3y_cagr_percent": 0.20,
        "fcf_growth_yoy_percent": 0.10
    }
    
    # Metric type mapping
    metric_type_map = {
        "revenue_growth_yoy_percent": "revenue",
        "revenue_growth_3y_cagr_percent": "revenue",
        "eps_growth_yoy_percent": "eps",
        "eps_growth_3y_cagr_percent": "eps",
        "fcf_growth_yoy_percent": "fcf"
    }
    
    individual_scores = {}
    total_weight = 0
    weighted_score = 0
    
    for metric_name, metric_value in growth_metrics.items():
        if metric_value is not None and metric_name in metric_type_map:
            metric_type = metric_type_map[metric_name]
            
            result = calculate_growth_metric_score(
                actual_growth=metric_value,
                metric_type=metric_type,
                sector=sector,
                industry=industry,
                maturity_stage=maturity_stage,
                market_cap_billions=market_cap_billions
            )
            
            individual_scores[metric_name] = result
            
            weight = weights.get(metric_name, 0)
            weighted_score += result["score"] * weight
            total_weight += weight
    
    # Normalize if some metrics are missing
    if total_weight > 0:
        final_score = weighted_score / total_weight
    else:
        final_score = 0
    
    return {
        "overall_growth_score": round(final_score, 1),
        "individual_scores": individual_scores,
        "weights_used": weights,
        "maturity_stage": maturity_stage,
        "market_cap_billions": market_cap_billions
    }


# ====================
# EXAMPLE USAGE
# ====================

if __name__ == "__main__":
    print("=== Growth Metrics Scoring Examples ===\n")
    
    # Example 1: High-growth tech company (startup stage)
    print("Example 1: High-Growth Tech Startup")
    growth_metrics = {
        "revenue_growth_yoy_percent": 45.0,
        "revenue_growth_3y_cagr_percent": 40.0,
        "eps_growth_yoy_percent": -15.0,  # Negative but acceptable for startup
        "eps_growth_3y_cagr_percent": -10.0,
        "fcf_growth_yoy_percent": 30.0
    }
    result = calculate_overall_growth_score(
        growth_metrics, 
        sector="Technology", 
        industry="Software - Application",
        market_cap_billions=1.5  # Startup size
    )
    print(f"Overall Growth Score: {result['overall_growth_score']}/100")
    print(f"Maturity Stage: {result['maturity_stage']}")
    print("\nIndividual Scores:")
    for metric, score_data in result['individual_scores'].items():
        print(f"  {metric}: {score_data['score']}/100 ({score_data['category']})")
        print(f"    {score_data['explanation']}")
    print()
    
    # Example 2: Mature tech giant
    print("\nExample 2: Mature Tech Giant (AAPL/MSFT size)")
    growth_metrics = {
        "revenue_growth_yoy_percent": 8.5,
        "revenue_growth_3y_cagr_percent": 10.2,
        "eps_growth_yoy_percent": 12.3,
        "eps_growth_3y_cagr_percent": 11.8,
        "fcf_growth_yoy_percent": 9.2
    }
    result = calculate_overall_growth_score(
        growth_metrics,
        sector="Technology",
        industry="Software - Application",
        market_cap_billions=2900.0  # Mature company
    )
    print(f"Overall Growth Score: {result['overall_growth_score']}/100")
    print(f"Maturity Stage: {result['maturity_stage']}")
    print("\nKey Scores:")
    print(f"  Revenue Growth YoY: {result['individual_scores']['revenue_growth_yoy_percent']['score']}/100")
    print(f"  EPS Growth YoY: {result['individual_scores']['eps_growth_yoy_percent']['score']}/100")
    print()
    
    # Example 3: Utility company (low growth sector)
    print("\nExample 3: Electric Utility (Low-Growth Sector)")
    growth_metrics = {
        "revenue_growth_yoy_percent": 3.5,
        "revenue_growth_3y_cagr_percent": 3.8,
        "eps_growth_yoy_percent": 4.2,
        "eps_growth_3y_cagr_percent": 4.0,
        "fcf_growth_yoy_percent": 3.8
    }
    result = calculate_overall_growth_score(
        growth_metrics,
        sector="Utilities",
        industry="Utilities - Regulated Electric",
        market_cap_billions=45.0
    )
    print(f"Overall Growth Score: {result['overall_growth_score']}/100")
    print(f"Maturity Stage: {result['maturity_stage']}")
    print("\nIndividual Scores:")
    for metric, score_data in result['individual_scores'].items():
        print(f"  {metric}: {score_data['score']}/100")
        print(f"    Expectation: {score_data.get('expected_growth', 'N/A'):.1f}%, Actual: {score_data['actual_growth']:.1f}%")
    print()
    
    # Example 4: Declining retailer
    print("\nExample 4: Declining Retailer")
    growth_metrics = {
        "revenue_growth_yoy_percent": -5.2,
        "revenue_growth_3y_cagr_percent": -7.5,
        "eps_growth_yoy_percent": -12.0,
        "eps_growth_3y_cagr_percent": -15.0,
        "fcf_growth_yoy_percent": -8.0
    }
    result = calculate_overall_growth_score(
        growth_metrics,
        sector="Consumer Discretionary",
        industry="Specialty Retail",
        market_cap_billions=8.0
    )
    print(f"Overall Growth Score: {result['overall_growth_score']}/100")
    print(f"Maturity Stage: {result['maturity_stage']}")
    print("\nAll metrics show negative growth:")
    for metric, score_data in result['individual_scores'].items():
        print(f"  {metric}: {score_data['score']}/100 - {score_data['explanation']}")
    print()
    
    # Example 5: Mid-cap biotech (high growth industry)
    print("\nExample 5: Mid-Cap Biotech Company")
    growth_metrics = {
        "revenue_growth_yoy_percent": 28.0,
        "revenue_growth_3y_cagr_percent": 25.0,
        "eps_growth_yoy_percent": 35.0,
        "eps_growth_3y_cagr_percent": 30.0,
        "fcf_growth_yoy_percent": 22.0
    }
    result = calculate_overall_growth_score(
        growth_metrics,
        sector="Health Care",
        industry="Biotechnology",
        market_cap_billions=15.0  # Growth stage
    )
    print(f"Overall Growth Score: {result['overall_growth_score']}/100")
    print(f"Maturity Stage: {result['maturity_stage']}")
    print(f"\nThis {result['maturity_stage']} company is meeting/exceeding high growth expectations:")
    print(f"  Revenue Growth: {result['individual_scores']['revenue_growth_yoy_percent']['score']}/100")
    print(f"  EPS Growth: {result['individual_scores']['eps_growth_yoy_percent']['score']}/100")
