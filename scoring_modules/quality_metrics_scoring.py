"""
QUALITY METRICS - Comprehensive Sector-Relative Scoring System
Covers all 7 quality metrics: ROE, ROIC, ROCE, Gross Margin, Operating Margin, Net Margin, FCF Margin
Data sources: NYU Stern (Jan 2025), FullRatio (Nov 2025), market research
Last updated: November 2025

Quality metrics measure how efficiently a company operates and generates returns.
All scoring is sector-relative to ensure fair comparisons.
"""

# ====================
# SECTOR QUALITY AVERAGES (GICS Level 1)
# ====================

SECTOR_QUALITY_METRICS = {
    "Technology": {
        "roe": 27.0,
        "roic": 22.0,
        "roce": 25.0,
        "gross_margin": 65.0,
        "operating_margin": 28.0,
        "net_margin": 20.0,
        "fcf_margin": 25.0,
        "note": "High margins and returns due to asset-light, scalable business models"
    },
    "Communication Services": {
        "roe": 10.0,
        "roic": 8.0,
        "roce": 9.0,
        "gross_margin": 50.0,
        "operating_margin": 15.0,
        "net_margin": 8.0,
        "fcf_margin": 18.0,
        "note": "Mixed - streaming/content high margins, telecom infrastructure capital intensive"
    },
    "Consumer Discretionary": {
        "roe": 15.0,
        "roic": 12.0,
        "roce": 13.0,
        "gross_margin": 35.0,
        "operating_margin": 8.0,
        "net_margin": 5.0,
        "fcf_margin": 6.0,
        "note": "Wide range - luxury brands high, retailers low"
    },
    "Consumer Staples": {
        "roe": 20.0,
        "roic": 15.0,
        "roce": 17.0,
        "gross_margin": 35.0,
        "operating_margin": 10.0,
        "net_margin": 7.0,
        "fcf_margin": 8.0,
        "note": "Stable but moderate margins, efficient capital use"
    },
    "Energy": {
        "roe": 15.0,
        "roic": 8.0,
        "roce": 10.0,
        "gross_margin": 45.0,
        "operating_margin": 12.0,
        "net_margin": 10.0,
        "fcf_margin": 15.0,
        "note": "Cyclical, capital intensive, commodity-driven"
    },
    "Financials": {
        "roe": 11.0,
        "roic": 9.0,
        "roce": 10.0,
        "gross_margin": 75.0,  # Not really applicable for banks
        "operating_margin": 30.0,
        "net_margin": 20.0,
        "fcf_margin": 25.0,
        "note": "ROE most important metric, high leverage impacts returns"
    },
    "Health Care": {
        "roe": 12.0,
        "roic": 10.0,
        "roce": 11.0,
        "gross_margin": 60.0,
        "operating_margin": 18.0,
        "net_margin": 12.0,
        "fcf_margin": 15.0,
        "note": "Pharma high margins, biotech often unprofitable"
    },
    "Industrials": {
        "roe": 15.0,
        "roic": 11.0,
        "roce": 13.0,
        "gross_margin": 30.0,
        "operating_margin": 10.0,
        "net_margin": 7.0,
        "fcf_margin": 8.0,
        "note": "Capital intensive, cyclical profitability"
    },
    "Materials": {
        "roe": 10.0,
        "roic": 7.0,
        "roce": 9.0,
        "gross_margin": 25.0,
        "operating_margin": 10.0,
        "net_margin": 6.0,
        "fcf_margin": 12.0,
        "note": "Commodity-driven, cyclical, capital intensive"
    },
    "Real Estate": {
        "roe": 6.0,
        "roic": 5.0,
        "roce": 5.5,
        "gross_margin": 55.0,
        "operating_margin": 25.0,
        "net_margin": 15.0,
        "fcf_margin": 20.0,
        "note": "High debt, focus on FFO rather than traditional metrics"
    },
    "Utilities": {
        "roe": 10.0,
        "roic": 6.0,
        "roce": 7.0,
        "gross_margin": 45.0,
        "operating_margin": 20.0,
        "net_margin": 15.0,
        "fcf_margin": 18.0,
        "note": "Regulated returns, capital intensive, stable"
    }
}

# ====================
# INDUSTRY-SPECIFIC QUALITY METRICS
# ====================

# ROE by Industry (from NYU Stern Jan 2025)
INDUSTRY_ROE = {
    # Technology
    "Software (System & Application)": 27.66,
    "Software (Entertainment)": 33.46,
    "Software (Internet)": -3.09,
    "Semiconductor": 19.08,
    "Semiconductor Equip": 31.78,
    "Computer Services": 17.44,
    "Computers/Peripherals": 0.02,
    "Telecom. Equipment": 15.03,
    
    # Consumer
    "Beverage (Soft)": 30.61,
    "Beverage (Alcoholic)": 9.49,
    "Food Processing": 9.80,
    "Household Products": 26.24,
    "Retail (Automotive)": 35.70,
    "Retail (Grocery and Food)": 21.09,
    "Restaurant/Dining": None,  # Data not available
    "Apparel": 8.47,
    
    # Financials
    "Bank (Money Center)": 11.52,
    "Banks (Regional)": 6.80,
    "Insurance (Prop/Cas.)": 22.60,
    "Insurance (Life)": 11.89,
    "Investments & Asset Management": 13.32,
    
    # Healthcare
    "Drugs (Biotechnology)": -14.12,
    "Drugs (Pharmaceutical)": 10.49,
    "Healthcare Products": 8.88,
    "Hospitals/Healthcare Facilities": 76.10,
    
    # Energy
    "Oil/Gas (Production and Exploration)": 17.60,
    "Oil/Gas (Integrated)": 14.20,
    "Oilfield Svcs/Equip.": 13.27,
    
    # Industrials
    "Aerospace/Defense": 11.94,
    "Machinery": 16.56,
    "Engineering/Construction": 13.08,
    "Transportation (Railroads)": 31.99,
    
    # Materials
    "Metals & Mining": 12.50,
    "Chemical (Specialty)": 7.78,
    "Steel": 10.04,
    
    # Real Estate
    "R.E.I.T.": 4.73,
    "Homebuilding": 20.15,
    
    # Utilities
    "Utility (General)": 10.81,
    "Power": 11.13
}

# Margins by Industry (from NYU Stern Jan 2025)
INDUSTRY_MARGINS = {
    # Format: {"gross": X, "operating": Y, "net": Z, "fcf": estimated}
    "Software (System & Application)": {"gross": 72.38, "operating": 28.63, "net": 22.94, "fcf": 28.0},
    "Software (Entertainment)": {"gross": 65.38, "operating": 32.37, "net": 27.43, "fcf": 30.0},
    "Semiconductor": {"gross": 58.59, "operating": 29.71, "net": 19.96, "fcf": 25.0},
    "Computers/Peripherals": {"gross": 38.72, "operating": 22.65, "net": 16.78, "fcf": 20.0},
    
    "Beverage (Soft)": {"gross": 54.90, "operating": 20.01, "net": 14.07, "fcf": 18.0},
    "Food Processing": {"gross": 25.91, "operating": 11.97, "net": 6.01, "fcf": 8.0},
    "Retail (Grocery and Food)": {"gross": 26.09, "operating": 3.33, "net": 1.97, "fcf": 3.0},
    "Restaurant/Dining": {"gross": 32.90, "operating": 15.96, "net": 10.62, "fcf": 12.0},
    
    "Banks (Regional)": {"gross": None, "operating": None, "net": None, "fcf": None},  # Not applicable
    "Investments & Asset Management": {"gross": 63.89, "operating": 14.49, "net": 17.59, "fcf": 20.0},
    
    "Drugs (Pharmaceutical)": {"gross": 70.30, "operating": 22.81, "net": 8.90, "fcf": 20.0},
    "Drugs (Biotechnology)": {"gross": 56.02, "operating": 1.42, "net": -13.20, "fcf": -5.0},
    
    "Oil/Gas (Production and Exploration)": {"gross": 58.78, "operating": 29.54, "net": 19.52, "fcf": 25.0},
    
    "Aerospace/Defense": {"gross": 17.05, "operating": 7.59, "net": 4.37, "fcf": 6.0},
    "Machinery": {"gross": 37.08, "operating": 15.79, "net": 10.04, "fcf": 12.0},
    
    "Metals & Mining": {"gross": 34.21, "operating": 22.62, "net": 7.39, "fcf": 15.0},
    
    "R.E.I.T.": {"gross": 57.66, "operating": 24.48, "net": 12.53, "fcf": 35.0},
    
    "Utility (General)": {"gross": 44.53, "operating": 23.28, "net": 15.46, "fcf": 20.0}
}

# ROIC and ROCE estimates (based on typical ranges)
# ROIC typically = Net Operating Profit After Tax / Invested Capital
# ROCE typically = EBIT / Capital Employed
INDUSTRY_ROIC_ROCE = {
    "Software": {"roic": 25, "roce": 30},
    "Semiconductors": {"roic": 18, "roce": 22},
    "Banks": {"roic": 8, "roce": 9},
    "Pharma": {"roic": 15, "roce": 18},
    "Energy": {"roic": 8, "roce": 10},
    "Industrials": {"roic": 11, "roce": 13},
    "Materials": {"roic": 7, "roce": 9},
    "REITs": {"roic": 5, "roce": 6},
    "Utilities": {"roic": 6, "roce": 7}
}

# ====================
# SCORING THRESHOLDS (Sector-Relative)
# ====================

QUALITY_SCORING_THRESHOLDS = {
    "excellent": {
        "threshold": 0.25,  # 25% above sector average
        "score": 100,
        "description": "25%+ above sector average - exceptional quality"
    },
    "good": {
        "threshold_min": 0.10,
        "threshold_max": 0.25,  # 10-25% above sector average
        "score": 80,
        "description": "10-25% above sector average - good quality"
    },
    "average": {
        "threshold_min": -0.10,
        "threshold_max": 0.10,  # Within ±10% of sector average
        "score": 60,
        "description": "Within ±10% of sector average - average quality"
    },
    "below_average": {
        "threshold_min": -0.25,
        "threshold_max": -0.10,  # 10-25% below sector average
        "score": 40,
        "description": "10-25% below sector average - below average quality"
    },
    "poor": {
        "threshold": -0.25,  # 25%+ below sector average
        "score": 20,
        "description": "25%+ below sector average - poor quality"
    }
}

# Special cases for negative values
QUALITY_SPECIAL_CASES = {
    "negative_value": {
        "score": 0,
        "description": "Negative value - company is unprofitable or destroying value"
    },
    "exceptional": {
        "threshold": 0.50,  # 50%+ above sector average
        "bonus": 10,
        "max_score": 100,
        "description": "50%+ above sector average - exceptional performance"
    }
}

# ====================
# HELPER FUNCTIONS
# ====================

def get_sector_quality_metric(sector, metric_name):
    """
    Get sector average for a specific quality metric.
    
    Args:
        sector (str): Sector name
        metric_name (str): One of: 'roe', 'roic', 'roce', 'gross_margin', 'operating_margin', 'net_margin', 'fcf_margin'
        
    Returns:
        float: Sector average, or None if not found
    """
    sector_data = SECTOR_QUALITY_METRICS.get(sector)
    if sector_data:
        return sector_data.get(metric_name)
    return None


def get_industry_quality_metric(industry, metric_name):
    """
    Get industry average for a specific quality metric.
    
    Args:
        industry (str): Industry name
        metric_name (str): Metric name
        
    Returns:
        float: Industry average, or None if not found
    """
    if metric_name == "roe":
        return INDUSTRY_ROE.get(industry)
    elif metric_name in ["gross_margin", "operating_margin", "net_margin", "fcf_margin"]:
        margins = INDUSTRY_MARGINS.get(industry)
        if margins:
            if metric_name == "gross_margin":
                return margins.get("gross")
            elif metric_name == "operating_margin":
                return margins.get("operating")
            elif metric_name == "net_margin":
                return margins.get("net")
            elif metric_name == "fcf_margin":
                return margins.get("fcf")
    # For ROIC/ROCE, we'd need to match industry to category
    return None


def calculate_quality_metric_score(metric_value, metric_name, sector=None, industry=None):
    """
    Calculate score for any quality metric using sector-relative scoring.
    
    Args:
        metric_value (float): The company's metric value (as percentage, e.g., 15.5 for 15.5%)
        metric_name (str): Name of the metric
        sector (str, optional): Sector name
        industry (str, optional): Industry name for more specific average
        
    Returns:
        dict: Score, category, explanation, and reference value
    """
    # Handle negative or None values
    if metric_value is None or metric_value < 0:
        return {
            "score": QUALITY_SPECIAL_CASES["negative_value"]["score"],
            "category": "negative",
            "explanation": f"{metric_name} is negative - company is unprofitable or destroying value",
            "reference_value": None
        }
    
    # Get reference value (prefer industry, fall back to sector)
    reference_value = None
    reference_source = ""
    
    if industry:
        reference_value = get_industry_quality_metric(industry, metric_name)
        if reference_value:
            reference_source = f"{industry} industry"
    
    if not reference_value and sector:
        reference_value = get_sector_quality_metric(sector, metric_name)
        if reference_value:
            reference_source = f"{sector} sector"
    
    if not reference_value:
        # Fallback to market average
        market_defaults = {
            "roe": 12.0,
            "roic": 10.0,
            "roce": 11.0,
            "gross_margin": 37.0,
            "operating_margin": 12.0,
            "net_margin": 8.0,
            "fcf_margin": 10.0
        }
        reference_value = market_defaults.get(metric_name, 10.0)
        reference_source = "market default"
    
    # Calculate deviation from reference
    deviation = (metric_value - reference_value) / reference_value
    
    # Exceptional performance (50%+ above sector)
    if deviation >= QUALITY_SPECIAL_CASES["exceptional"]["threshold"]:
        base_score = QUALITY_SCORING_THRESHOLDS["excellent"]["score"]
        bonus = QUALITY_SPECIAL_CASES["exceptional"]["bonus"]
        final_score = min(base_score + bonus, QUALITY_SPECIAL_CASES["exceptional"]["max_score"])
        return {
            "score": final_score,
            "category": "exceptional",
            "explanation": f"{metric_name} = {metric_value:.1f}% is exceptional ({deviation*100:.1f}% above {reference_source} average of {reference_value:.1f}%)",
            "reference_value": reference_value,
            "deviation_percent": deviation * 100
        }
    
    # Excellent
    if deviation >= QUALITY_SCORING_THRESHOLDS["excellent"]["threshold"]:
        return {
            "score": QUALITY_SCORING_THRESHOLDS["excellent"]["score"],
            "category": "excellent",
            "explanation": f"{metric_name} = {metric_value:.1f}% is excellent ({deviation*100:.1f}% above {reference_source} average of {reference_value:.1f}%)",
            "reference_value": reference_value,
            "deviation_percent": deviation * 100
        }
    
    # Good
    if QUALITY_SCORING_THRESHOLDS["good"]["threshold_min"] <= deviation < QUALITY_SCORING_THRESHOLDS["good"]["threshold_max"]:
        return {
            "score": QUALITY_SCORING_THRESHOLDS["good"]["score"],
            "category": "good",
            "explanation": f"{metric_name} = {metric_value:.1f}% is good ({deviation*100:.1f}% above {reference_source} average of {reference_value:.1f}%)",
            "reference_value": reference_value,
            "deviation_percent": deviation * 100
        }
    
    # Average
    if QUALITY_SCORING_THRESHOLDS["average"]["threshold_min"] <= deviation < QUALITY_SCORING_THRESHOLDS["average"]["threshold_max"]:
        return {
            "score": QUALITY_SCORING_THRESHOLDS["average"]["score"],
            "category": "average",
            "explanation": f"{metric_name} = {metric_value:.1f}% is average (near {reference_source} average of {reference_value:.1f}%)",
            "reference_value": reference_value,
            "deviation_percent": deviation * 100
        }
    
    # Below Average
    if QUALITY_SCORING_THRESHOLDS["below_average"]["threshold_min"] <= deviation < QUALITY_SCORING_THRESHOLDS["below_average"]["threshold_max"]:
        return {
            "score": QUALITY_SCORING_THRESHOLDS["below_average"]["score"],
            "category": "below_average",
            "explanation": f"{metric_name} = {metric_value:.1f}% is below average ({abs(deviation)*100:.1f}% below {reference_source} average of {reference_value:.1f}%)",
            "reference_value": reference_value,
            "deviation_percent": deviation * 100
        }
    
    # Poor
    return {
        "score": QUALITY_SCORING_THRESHOLDS["poor"]["score"],
        "category": "poor",
        "explanation": f"{metric_name} = {metric_value:.1f}% is poor ({abs(deviation)*100:.1f}% below {reference_source} average of {reference_value:.1f}%)",
        "reference_value": reference_value,
        "deviation_percent": deviation * 100
    }


# ====================
# QUALITY SCORE CALCULATION
# ====================

def calculate_overall_quality_score(metrics, sector=None, industry=None):
    """
    Calculate overall QUALITY score from all 7 metrics.
    
    Args:
        metrics (dict): Dictionary with all quality metrics
        sector (str, optional): Sector name
        industry (str, optional): Industry name
        
    Returns:
        dict: Overall quality score and individual metric scores
    """
    # Default weights for each metric
    weights = {
        "roe": 0.20,
        "roic": 0.15,
        "roce": 0.10,
        "gross_margin": 0.15,
        "operating_margin": 0.20,
        "net_margin": 0.15,
        "fcf_margin": 0.05
    }
    
    individual_scores = {}
    total_weight = 0
    weighted_score = 0
    
    for metric_name, metric_value in metrics.items():
        if metric_value is not None:
            result = calculate_quality_metric_score(metric_value, metric_name, sector, industry)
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
        "overall_quality_score": round(final_score, 1),
        "individual_scores": individual_scores,
        "weights_used": weights
    }


# ====================
# EXAMPLE USAGE
# ====================

if __name__ == "__main__":
    print("=== Quality Metrics Scoring Examples ===\n")
    
    # Example 1: Software company (high quality)
    print("Example 1: Software Company")
    metrics = {
        "roe": 32.0,
        "roic": 28.0,
        "roce": 30.0,
        "gross_margin": 75.0,
        "operating_margin": 35.0,
        "net_margin": 28.0,
        "fcf_margin": 30.0
    }
    result = calculate_overall_quality_score(metrics, sector="Technology", industry="Software (System & Application)")
    print(f"Overall Quality Score: {result['overall_quality_score']}/100")
    print("\nIndividual Scores:")
    for metric, score_data in result['individual_scores'].items():
        print(f"  {metric}: {score_data['score']}/100 ({score_data['category']}) - {score_data['explanation']}")
    print()
    
    # Example 2: Grocery store (low margins but appropriate for sector)
    print("\nExample 2: Grocery Store")
    metrics = {
        "roe": 18.0,
        "roic": 12.0,
        "roce": 14.0,
        "gross_margin": 24.0,
        "operating_margin": 3.0,
        "net_margin": 1.8,
        "fcf_margin": 2.5
    }
    result = calculate_overall_quality_score(metrics, sector="Consumer Staples", industry="Retail (Grocery and Food)")
    print(f"Overall Quality Score: {result['overall_quality_score']}/100")
    print("\nIndividual Scores:")
    for metric, score_data in result['individual_scores'].items():
        print(f"  {metric}: {score_data['score']}/100 ({score_data['category']})")
    print()
    
    # Example 3: Regional bank
    print("\nExample 3: Regional Bank")
    metrics = {
        "roe": 8.5,
        "roic": 9.0,
        "roce": 10.0,
        "gross_margin": None,  # Not applicable for banks
        "operating_margin": 25.0,
        "net_margin": 18.0,
        "fcf_margin": 22.0
    }
    result = calculate_overall_quality_score(metrics, sector="Financials", industry="Banks (Regional)")
    print(f"Overall Quality Score: {result['overall_quality_score']}/100")
    print("\nKey Scores:")
    print(f"  ROE: {result['individual_scores']['roe']['score']}/100")
    print(f"  Net Margin: {result['individual_scores']['net_margin']['score']}/100")
