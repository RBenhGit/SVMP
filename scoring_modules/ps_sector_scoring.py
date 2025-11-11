"""
P/S (Price-to-Sales) Ratio Sector-Relative Scoring System
Data sources: NYU Stern (Jan 2025), FullRatio (Sep 2025)
Last updated: November 2025

P/S Ratio = Market Capitalization / Total Revenue
Lower P/S indicates paying less per dollar of sales (better value)
"""

# Broad Sector P/S Averages (GICS Level 1)
# Aggregated from industry data
SECTOR_PS_RATIOS = {
    "Technology": {
        "average_ps": 8.2,
        "description": "Information Technology - Software, Hardware, Semiconductors",
        "range": "4-15",
        "note": "High P/S due to high margins, scalability, and growth potential"
    },
    "Communication Services": {
        "average_ps": 2.1,
        "description": "Telecom, Media, Entertainment",
        "range": "1-4",
        "note": "Moderate P/S with content and streaming driving growth"
    },
    "Consumer Discretionary": {
        "average_ps": 1.3,
        "description": "Retail, Auto, Leisure, Restaurants",
        "range": "0.5-3",
        "note": "Wide range - retail lower, restaurants/entertainment higher"
    },
    "Consumer Staples": {
        "average_ps": 1.4,
        "description": "Food, Beverage, Household Products",
        "range": "0.5-4",
        "note": "Varies widely - groceries low, beverages and branded products higher"
    },
    "Energy": {
        "average_ps": 1.5,
        "description": "Oil, Gas, Coal",
        "range": "0.5-3.5",
        "note": "Commodity-driven, cyclical valuations"
    },
    "Financials": {
        "average_ps": 3.2,
        "description": "Banks, Insurance, Asset Management",
        "range": "0.5-6",
        "note": "Banks lower, asset management much higher"
    },
    "Health Care": {
        "average_ps": 4.5,
        "description": "Pharma, Biotech, Medical Devices",
        "range": "0.5-7",
        "note": "Biotech very high, healthcare services low"
    },
    "Industrials": {
        "average_ps": 2.0,
        "description": "Aerospace, Machinery, Construction",
        "range": "0.5-5",
        "note": "Varies by sub-sector and profitability"
    },
    "Materials": {
        "average_ps": 1.5,
        "description": "Chemicals, Metals, Mining",
        "range": "0.5-3",
        "note": "Commodity-driven, generally lower P/S"
    },
    "Real Estate": {
        "average_ps": 5.5,
        "description": "REITs and Real Estate companies",
        "range": "2-10",
        "note": "REITs have high P/S due to business model"
    },
    "Utilities": {
        "average_ps": 2.7,
        "description": "Electric, Gas, Water utilities",
        "range": "1.5-5",
        "note": "Regulated, stable revenues"
    }
}

# Detailed Industry P/S Ratios (100+ industries)
# Sources: NYU Stern (Jan 2025) and FullRatio (Sep 2025)
INDUSTRY_PS_RATIOS = {
    # Technology Sector
    "Software - Application": 4.39,
    "Software (System & Application)": 11.20,  # NYU data
    "Software - Infrastructure": 4.06,
    "Software (Entertainment)": 7.30,  # NYU
    "Software (Internet)": 7.01,  # NYU
    "Semiconductors": 4.57,
    "Semiconductor": 14.26,  # NYU
    "Semiconductor Equipment & Materials": 4.54,
    "Semiconductor Equip": 4.94,  # NYU
    "Computer Hardware": 2.08,
    "Computers/Peripherals": 6.46,  # NYU
    "Information Technology Services": 2.07,
    "Computer Services": 1.16,  # NYU
    "Electronic Components": 3.68,
    "Electronics (General)": 2.27,  # NYU
    "Communication Equipment": 2.36,
    "Telecom. Equipment": 5.05,  # NYU
    
    # Communication Services
    "Telecom Services": 1.51,
    "Telecom. Services": 1.30,  # NYU
    "Telecom (Wireless)": 2.89,  # NYU
    "Broadcasting": 0.85,
    "Cable TV": 1.03,  # NYU
    "Entertainment": 1.67,
    "Internet Content & Information": 2.83,
    "Advertising Agencies": 0.99,
    "Advertising": 2.33,  # NYU
    "Publishing": 0.94,
    "Publishing & Newspapers": 1.32,  # NYU
    
    # Consumer Discretionary
    "Auto Manufacturers": 1.29,
    "Auto & Truck": 2.94,  # NYU
    "Auto Parts": 0.83,
    "Auto & Truck Dealerships": 1.14,
    "Apparel Manufacturing": 0.86,
    "Apparel": 1.09,  # NYU
    "Apparel Retail": 0.76,
    "Footwear & Accessories": 1.21,
    "Restaurants": 1.13,
    "Restaurant/Dining": 3.69,  # NYU
    "Hotels/Resorts & Casinos": 1.27,
    "Hotel/Gaming": 3.15,  # NYU
    "Leisure": 1.38,
    "Specialty Retail": 1.08,
    "Retail (Special Lines)": 0.87,  # NYU
    "Internet Retail": 1.5,
    "Home Improvement Retail": 1.15,
    "Discount Stores": 1.16,
    "Recreational Vehicles": 0.81,
    "Gambling": 2.17,
    
    # Consumer Staples
    "Beverages - Non-Alcoholic": 1.99,
    "Beverage (Soft)": 3.47,  # NYU
    "Beverages - Wineries & Distilleries": 1.51,
    "Beverage (Alcoholic)": 2.58,  # NYU
    "Packaged Foods": 1.11,
    "Food Processing": 1.35,  # NYU
    "Food Distribution": 0.33,
    "Food Wholesalers": 0.31,  # NYU
    "Grocery Stores": 0.48,
    "Retail (Grocery and Food)": 0.36,  # NYU
    "Household & Personal Products": 1.69,
    "Household Products": 3.16,  # NYU
    "Tobacco": 1.92,
    
    # Energy
    "Oil & Gas E&P": 1.78,
    "Oil/Gas (Production and Exploration)": 2.51,  # NYU
    "Oil & Gas Integrated": 1.29,
    "Oil/Gas (Integrated)": 1.39,  # NYU
    "Oil & Gas Equipment & Services": 1.2,
    "Oilfield Svcs/Equip.": 0.47,  # NYU
    "Oil & Gas Midstream": 1.94,
    "Oil & Gas Refining & Marketing": 0.66,
    "Oil/Gas Distribution": 3.33,  # NYU
    "Coal & Related Energy": 1.64,  # NYU
    
    # Financials
    "Banks - Regional": 3.59,
    "Banks - Diversified": 3.9,
    "Asset Management": 3.38,
    "Investments & Asset Management": 4.95,  # NYU
    "Capital Markets": 2.66,
    "Credit Services": 2.19,
    "Insurance - Property & Casualty": 1.67,
    "Insurance (Prop/Cas.)": 1.37,  # NYU
    "Insurance - Life": 1.36,
    "Insurance (Life)": 0.95,  # NYU
    "Insurance - Diversified": 2.08,
    "Insurance - Specialty": 2.55,
    "Mortgage Finance": 1.95,
    "Financial Data & Stock Exchanges": 5.75,
    "Financial Svcs. (Non-bank & Insurance)": 5.14,  # NYU
    
    # Health Care
    "Biotechnology": 7.31,
    "Drugs (Biotechnology)": 6.11,  # NYU
    "Drug Manufacturers - General": 4.22,
    "Drugs (Pharmaceutical)": 4.84,  # NYU
    "Drug Manufacturers - Specialty & Generic": 3.14,
    "Medical Devices": 4.4,
    "Medical Instruments & Supplies": 4.17,
    "Healthcare Products": 4.77,  # NYU
    "Medical Care Facilities": 1.18,
    "Hospitals/Healthcare Facilities": 0.87,  # NYU
    "Healthcare Plans": 0.42,
    "Health Information Services": 3.95,
    "Heathcare Information and Technology": 4.71,  # NYU
    "Healthcare Support Services": 0.43,  # NYU
    "Diagnostics & Research": 4.36,
    
    # Industrials
    "Aerospace & Defense": 2.45,
    "Aerospace/Defense": 2.21,  # NYU
    "Engineering & Construction": 1.61,
    "Engineering/Construction": 1.26,  # NYU
    "Farm & Heavy Construction Machinery": 1.07,
    "Machinery": 2.87,  # NYU
    "Specialty Industrial Machinery": 3.06,
    "Electrical Equipment & Parts": 2.1,
    "Electrical Equipment": 3.03,  # NYU
    "Industrial Distribution": 1.77,
    "Integrated Freight & Logistics": 1.15,
    "Airlines": 0.51,
    "Air Transport": 0.55,  # NYU
    "Railroads": 2.52,
    "Transportation (Railroads)": 4.94,  # NYU
    "Trucking": 1.27,
    "Conglomerates": 1.32,
    "Waste Management": 2.39,
    "Environmental & Waste Services": 3.13,  # NYU
    "Business Equipment & Supplies": 0.84,
    
    # Materials
    "Chemicals": 0.73,
    "Chemical (Basic)": 0.70,  # NYU
    "Chemical (Specialty)": 2.26,  # NYU
    "Specialty Chemicals": 2.1,
    "Metals & Mining": 2.62,  # NYU
    "Steel": 1.04,
    "Aluminum": 0.54,
    "Gold": 4.25,
    "Precious Metals": 2.74,  # NYU
    "Building Materials": 2.96,
    "Building Products & Equipment": 2.36,
    "Construction Supplies": 2.10,  # NYU
    "Packaging & Containers": 0.97,
    "Packaging & Container": 1.06,  # NYU
    "Paper & Paper Products": 0.25,
    "Paper/Forest Products": 1.05,  # NYU
    
    # Real Estate
    "REIT - Diversified": 4.58,
    "R.E.I.T.": 6.02,  # NYU
    "REIT - Office": 2.9,
    "REIT - Residential": 5.85,
    "REIT - Retail": 6.99,
    "Retail (REITs)": 8.06,  # NYU
    "REIT - Industrial": 7.47,
    "REIT - Healthcare Facilities": 5.6,
    "REIT - Hotel & Motel": 1.19,
    "REIT - Specialty": 5.56,
    "REIT - Mortgage": 5.31,
    "Real Estate Services": 2.61,
    "Real Estate (Operations & Services)": 1.28,  # NYU
    "Real Estate - Development": 3.45,
    "Real Estate (Development)": 2.06,  # NYU
    "Residential Construction": 1.28,
    "Homebuilding": 1.15,  # NYU
    
    # Utilities
    "Utilities - Diversified": 1.91,
    "Utilities - Regulated Electric": 2.69,
    "Utilities - Regulated Gas": 2.02,
    "Utilities - Regulated Water": 4.0,
    "Utility (Water)": 4.75,  # NYU
    "Utility (General)": 2.97,  # NYU
    "Power": 2.43,  # NYU
    "Solar": 1.57,
    "Green & Renewable Energy": 2.38,  # NYU
    "Utilities - Renewable": 3.17,
}

# P/S Scoring thresholds (sector-relative)
PS_SCORING_THRESHOLDS = {
    "excellent": {
        "threshold": -0.30,  # 30% below sector average
        "score": 100,
        "description": "P/S is 30%+ below sector average - exceptional value"
    },
    "good": {
        "threshold_min": -0.30,
        "threshold_max": -0.15,  # 15-30% below sector average
        "score": 80,
        "description": "P/S is 15-30% below sector average - good value"
    },
    "average": {
        "threshold_min": -0.15,
        "threshold_max": 0.20,  # Within -15% to +20% of sector average
        "score": 60,
        "description": "P/S is near sector average - fairly valued"
    },
    "below_average": {
        "threshold_min": 0.20,
        "threshold_max": 0.40,  # 20-40% above sector average
        "score": 40,
        "description": "P/S is 20-40% above sector average - somewhat expensive"
    },
    "poor": {
        "threshold": 0.40,  # 40%+ above sector average
        "score": 20,
        "description": "P/S is 40%+ above sector average - overvalued"
    }
}

# Special cases
PS_SPECIAL_CASES = {
    "no_revenue": {
        "score": 0,
        "description": "No revenue - pre-revenue company"
    },
    "very_low": {
        "threshold": 0.5,
        "bonus": 10,
        "max_score": 100,
        "description": "P/S < 0.5 is exceptionally low - potential deep value"
    }
}


def get_sector_ps(sector_name):
    """
    Get average P/S ratio for a given sector.
    
    Args:
        sector_name (str): Name of the sector
        
    Returns:
        float: Average P/S ratio for the sector, or None if sector not found
    """
    sector_data = SECTOR_PS_RATIOS.get(sector_name)
    if sector_data:
        return sector_data["average_ps"]
    return None


def get_industry_ps(industry_name):
    """
    Get average P/S ratio for a given industry.
    
    Args:
        industry_name (str): Name of the industry
        
    Returns:
        float: Average P/S ratio for the industry, or None if industry not found
    """
    return INDUSTRY_PS_RATIOS.get(industry_name)


def calculate_ps_score(ps_ratio, sector=None, industry=None):
    """
    Calculate P/S score using sector-relative scoring.
    
    Args:
        ps_ratio (float): The stock's P/S ratio
        sector (str): Sector name
        industry (str, optional): Industry name for more specific average
        
    Returns:
        dict: Dictionary containing score, category, and explanation
    """
    # Handle special cases
    if ps_ratio is None or ps_ratio <= 0:
        return {
            "score": PS_SPECIAL_CASES["no_revenue"]["score"],
            "category": "no_revenue",
            "explanation": "No revenue or negative revenue",
            "use_ps": True
        }
    
    # Get reference P/S (prefer industry, fall back to sector)
    reference_ps = None
    reference_source = ""
    
    if industry:
        reference_ps = get_industry_ps(industry)
        if reference_ps:
            reference_source = f"{industry} industry"
    
    if not reference_ps and sector:
        reference_ps = get_sector_ps(sector)
        if reference_ps:
            reference_source = f"{sector} sector"
    
    if not reference_ps:
        reference_ps = 2.8  # Market average fallback
        reference_source = "market default"
    
    # Calculate deviation from reference
    deviation = (ps_ratio - reference_ps) / reference_ps
    
    # Very low P/S (exceptional value)
    if ps_ratio < PS_SPECIAL_CASES["very_low"]["threshold"]:
        base_score = PS_SCORING_THRESHOLDS["excellent"]["score"]
        bonus = PS_SPECIAL_CASES["very_low"]["bonus"]
        final_score = min(base_score + bonus, PS_SPECIAL_CASES["very_low"]["max_score"])
        return {
            "score": final_score,
            "category": "excellent_plus",
            "explanation": f"P/S = {ps_ratio:.2f} is exceptionally low (< 0.5) - deep value opportunity",
            "reference_ps": reference_ps,
            "reference_source": reference_source,
            "deviation_percent": deviation * 100
        }
    
    # Determine score based on deviation
    if deviation <= PS_SCORING_THRESHOLDS["excellent"]["threshold"]:
        base_score = PS_SCORING_THRESHOLDS["excellent"]["score"]
        category = "excellent"
        explanation = f"P/S = {ps_ratio:.2f} is {abs(deviation)*100:.1f}% below {reference_source} average of {reference_ps:.2f}"
    
    elif PS_SCORING_THRESHOLDS["good"]["threshold_min"] < deviation <= PS_SCORING_THRESHOLDS["good"]["threshold_max"]:
        base_score = PS_SCORING_THRESHOLDS["good"]["score"]
        category = "good"
        explanation = f"P/S = {ps_ratio:.2f} is {abs(deviation)*100:.1f}% below {reference_source} average of {reference_ps:.2f}"
    
    elif PS_SCORING_THRESHOLDS["average"]["threshold_min"] < deviation <= PS_SCORING_THRESHOLDS["average"]["threshold_max"]:
        base_score = PS_SCORING_THRESHOLDS["average"]["score"]
        category = "average"
        explanation = f"P/S = {ps_ratio:.2f} is near {reference_source} average of {reference_ps:.2f}"
    
    elif PS_SCORING_THRESHOLDS["below_average"]["threshold_min"] < deviation <= PS_SCORING_THRESHOLDS["below_average"]["threshold_max"]:
        base_score = PS_SCORING_THRESHOLDS["below_average"]["score"]
        category = "below_average"
        explanation = f"P/S = {ps_ratio:.2f} is {deviation*100:.1f}% above {reference_source} average of {reference_ps:.2f}"
    
    else:  # deviation > 0.40
        base_score = PS_SCORING_THRESHOLDS["poor"]["score"]
        category = "poor"
        explanation = f"P/S = {ps_ratio:.2f} is {deviation*100:.1f}% above {reference_source} average of {reference_ps:.2f}"
    
    return {
        "score": base_score,
        "category": category,
        "explanation": explanation,
        "reference_ps": reference_ps,
        "reference_source": reference_source,
        "deviation_percent": deviation * 100
    }


# Example usage
if __name__ == "__main__":
    print("=== P/S Scoring Examples ===\n")
    
    # Example 1: Software company
    print("Example 1: Software Company")
    print(f"Software Industry Average P/S: {get_industry_ps('Software - Application')}")
    result = calculate_ps_score(3.5, sector="Technology", industry="Software - Application")
    print(f"P/S = 3.5 → Score: {result['score']} ({result['category']})")
    print(f"Explanation: {result['explanation']}\n")
    
    # Example 2: Grocery store
    print("Example 2: Grocery Store")
    print(f"Grocery Industry Average P/S: {get_industry_ps('Grocery Stores')}")
    result = calculate_ps_score(0.35, sector="Consumer Staples", industry="Grocery Stores")
    print(f"P/S = 0.35 → Score: {result['score']} ({result['category']})")
    print(f"Explanation: {result['explanation']}\n")
    
    # Example 3: Bank
    print("Example 3: Regional Bank")
    result = calculate_ps_score(2.8, sector="Financials", industry="Banks - Regional")
    print(f"P/S = 2.8 → Score: {result['score']} ({result['category']})")
    print(f"Explanation: {result['explanation']}\n")
    
    # Example 4: Semiconductor
    print("Example 4: Semiconductor Company")
    result = calculate_ps_score(6.5, sector="Technology", industry="Semiconductors")
    print(f"P/S = 6.5 → Score: {result['score']} ({result['category']})")
    print(f"Explanation: {result['explanation']}\n")
    
    # Example 5: REIT
    print("Example 5: Industrial REIT")
    result = calculate_ps_score(5.2, sector="Real Estate", industry="REIT - Industrial")
    print(f"P/S = 5.2 → Score: {result['score']} ({result['category']})")
    print(f"Explanation: {result['explanation']}")
