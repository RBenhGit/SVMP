"""
P/E Ratio Lookup Table by Sector and Industry
Data sources: NYU Stern (Jan 2025), FullRatio (Oct 2025), Siblis Research (Jul 2025)
Last updated: November 2025

This lookup table provides average P/E ratios for scoring stocks relative to their sector/industry.
"""

# GICS Level 1 - Broad Sectors (11 sectors)
# Source: Siblis Research (July 2025) and various market data
SECTOR_PE_RATIOS = {
    "Technology": {
        "average_pe": 40.65,
        "description": "Information Technology",
        "range": "30-50",
        "note": "High due to AI, cloud computing, and strong growth expectations"
    },
    "Communication Services": {
        "average_pe": 21.5,
        "description": "Telecom, Media, Entertainment",
        "range": "15-30",
        "note": "Moderate valuations with streaming and content growth"
    },
    "Consumer Discretionary": {
        "average_pe": 29.21,
        "description": "Retail, Auto, Leisure",
        "range": "20-35",
        "note": "Varies widely by sub-industry"
    },
    "Consumer Staples": {
        "average_pe": 21.0,
        "description": "Food, Beverage, Household Products",
        "range": "18-25",
        "note": "Stable, defensive sector with consistent earnings"
    },
    "Energy": {
        "average_pe": 15.03,
        "description": "Oil, Gas, Coal",
        "range": "8-20",
        "note": "Cyclical, tied to commodity prices"
    },
    "Financials": {
        "average_pe": 18.09,
        "description": "Banks, Insurance, Asset Management",
        "range": "10-25",
        "note": "Interest rate sensitive, moderate valuations"
    },
    "Health Care": {
        "average_pe": 23.7,
        "description": "Pharma, Biotech, Medical Devices",
        "range": "15-40",
        "note": "Wide range due to biotech growth vs mature pharma"
    },
    "Industrials": {
        "average_pe": 25.0,
        "description": "Aerospace, Machinery, Construction",
        "range": "15-30",
        "note": "Cyclical but with strong earnings momentum"
    },
    "Materials": {
        "average_pe": 18.0,
        "description": "Chemicals, Metals, Mining",
        "range": "10-25",
        "note": "Commodity-driven, cyclical valuations"
    },
    "Real Estate": {
        "average_pe": 39.50,
        "description": "REITs and Real Estate companies",
        "range": "20-50",
        "note": "High valuations despite earnings pressure from rates"
    },
    "Utilities": {
        "average_pe": 20.0,
        "description": "Electric, Gas, Water utilities",
        "range": "15-23",
        "note": "Defensive, stable but slow growth"
    }
}

# Detailed Industry P/E Ratios (100+ industries)
# Source: NYU Stern (Jan 2025) and FullRatio (Oct 2025)
INDUSTRY_PE_RATIOS = {
    # Technology Sector
    "Software - Application": 39.54,
    "Software - Infrastructure": 35.46,
    "Software (System & Application)": 51.82,  # Forward PE
    "Semiconductors": 43.33,
    "Semiconductor Equipment & Materials": 32.68,
    "Computer Hardware": 21.12,
    "Computers/Peripherals": 14.86,  # Forward PE
    "Information Technology Services": 24.24,
    "Computer Services": 18.96,  # Forward PE
    "Electronic Components": 42.29,
    "Electronics (General)": 27.01,  # Forward PE
    "Communication Equipment": 32.04,
    "Telecom Equipment": 33.10,  # Forward PE
    
    # Communication Services
    "Telecom Services": 17.86,
    "Telecom (Wireless)": 33.57,  # Forward PE
    "Broadcasting": 11.92,
    "Cable TV": 74.67,  # Forward PE - highly variable
    "Entertainment": 36.96,
    "Internet Content & Information": 21.84,
    "Advertising Agencies": 29.63,
    "Publishing & Newspapers": 16.32,  # Forward PE
    
    # Consumer Discretionary
    "Auto Manufacturers": 8.13,
    "Auto Parts": 17.01,
    "Auto & Truck Dealerships": 16.2,
    "Apparel Manufacturing": 19.27,
    "Apparel Retail": 17.16,
    "Footwear & Accessories": 20.95,
    "Restaurants": 20.82,
    "Restaurant/Dining": 38.93,  # Forward PE
    "Hotels/Resorts & Casinos": 21.89,
    "Hotel/Gaming": 28.76,  # Forward PE
    "Leisure": 19.66,
    "Specialty Retail": 23.85,
    "Internet Retail": 26.42,
    "Home Improvement Retail": 24.24,
    "Department Stores": 29.84,
    "Recreational Vehicles": 26.67,
    "Travel Services": 24.09,
    
    # Consumer Staples
    "Beverages - Non-Alcoholic": 27.32,
    "Beverage (Soft)": 24.69,  # Forward PE
    "Beverage (Alcoholic)": 16.60,  # Forward PE
    "Packaged Foods": 19.23,
    "Food Processing": 22.81,  # Forward PE
    "Food Distribution": 31.99,
    "Grocery Stores": 17.6,
    "Household & Personal Products": 21.41,
    "Household Products": 55.94,  # Forward PE
    "Tobacco": 18.53,
    
    # Energy
    "Oil & Gas E&P": 12.48,
    "Oil/Gas (Production and Exploration)": 15.19,  # Forward PE
    "Oil & Gas Integrated": 19.24,
    "Oil/Gas (Integrated)": 14.75,  # Forward PE
    "Oil & Gas Equipment & Services": 15.89,
    "Oilfield Svcs/Equip.": 19.77,  # Forward PE
    "Oil & Gas Midstream": 14.49,
    "Oil & Gas Refining & Marketing": 20.25,
    "Coal & Related Energy": 115.99,  # Forward PE - highly volatile
    
    # Financials
    "Banks - Regional": 13.6,
    "Banks (Regional)": 13.53,  # Forward PE
    "Banks - Diversified": 14.34,
    "Bank (Money Center)": 14.03,  # Forward PE
    "Asset Management": 12.64,
    "Investments & Asset Management": 18.42,  # Forward PE
    "Capital Markets": 20.52,
    "Brokerage & Investment Banking": 20.64,  # Forward PE
    "Insurance - Property & Casualty": 14.09,
    "Insurance (Prop/Cas.)": 51.95,  # Forward PE
    "Insurance - Life": 15.93,
    "Insurance (Life)": 10.34,  # Forward PE
    "Insurance - Diversified": 12.17,
    "Insurance - Specialty": 12.44,
    "Insurance - Reinsurance": 12.6,
    "Credit Services": 12.1,
    "Financial Data & Stock Exchanges": 24.94,
    "Mortgage Finance": 13.42,
    
    # Health Care
    "Biotechnology": 17.89,
    "Drugs (Biotechnology)": 33.16,  # Forward PE
    "Drug Manufacturers - General": 21.16,
    "Drugs (Pharmaceutical)": 18.72,  # Forward PE
    "Drug Manufacturers - Specialty & Generic": 22.42,
    "Medical Devices": 30.14,
    "Medical Instruments & Supplies": 32.23,
    "Healthcare Products": 36.38,  # Forward PE
    "Medical Care Facilities": 20.66,
    "Hospitals/Healthcare Facilities": 21.65,  # Forward PE
    "Healthcare Plans": 15.28,
    "Health Information Services": 38.7,
    "Heathcare Information and Technology": 30.56,  # Forward PE
    "Healthcare Support Services": 31.61,  # Forward PE
    "Diagnostics & Research": 27.49,
    
    # Industrials
    "Aerospace & Defense": 37.97,
    "Aerospace/Defense": 35.07,  # Forward PE
    "Engineering & Construction": 36.48,
    "Engineering/Construction": 26.72,  # Forward PE
    "Farm & Heavy Construction Machinery": 19.62,
    "Machinery": 21.97,  # Forward PE
    "Specialty Industrial Machinery": 28.76,
    "Electrical Equipment & Parts": 22.71,
    "Electrical Equipment": 23.99,  # Forward PE
    "Industrial Distribution": 29.64,
    "Integrated Freight & Logistics": 18.96,
    "Airlines": 17.46,
    "Air Transport": 12.44,  # Forward PE
    "Railroads": 18.43,
    "Transportation (Railroads)": 18.01,  # Forward PE
    "Trucking": 27.69,
    "Conglomerates": 27.55,
    "Business Equipment & Supplies": 13.36,
    "Pollution & Treatment Controls": 33.35,
    "Waste Management": 41.19,
    "Environmental & Waste Services": 89.56,  # Forward PE
    
    # Materials
    "Chemicals": 11.46,
    "Chemical (Basic)": 14.53,  # Forward PE
    "Chemical (Specialty)": 23.69,  # Forward PE
    "Specialty Chemicals": 26.5,
    "Metals & Mining": 64.56,
    "Steel": 17.51,
    "Aluminum": 29.28,
    "Copper": 26.12,
    "Gold": 32.36,
    "Precious Metals": 13.96,  # Forward PE
    "Building Materials": 24.66,
    "Building Products & Equipment": 24.27,
    "Construction Supplies": 17.45,  # Forward PE
    "Packaging & Containers": 18.77,
    "Packaging & Container": 14.44,  # Forward PE
    "Paper/Forest Products": 19.86,  # Forward PE
    
    # Real Estate
    "REIT - Diversified": 26.53,
    "REIT - Office": 38.45,
    "REIT - Residential": 30.02,
    "REIT - Retail": 27.46,
    "REIT - Industrial": 28.32,
    "REIT - Healthcare Facilities": 23.41,
    "REIT - Hotel & Motel": 25.16,
    "REIT - Specialty": 34.54,
    "REIT - Mortgage": 15.98,
    "R.E.I.T.": 41.45,  # Forward PE
    "Real Estate Services": 36.08,
    "Real Estate - Development": 19.06,
    "Real Estate (Operations & Services)": 407.74,  # Forward PE - extreme outlier
    "Residential Construction": 11.97,
    "Homebuilding": 10.40,  # Forward PE
    
    # Utilities
    "Utilities - Diversified": 16.32,
    "Utilities - Regulated Electric": 22.44,
    "Utilities - Regulated Gas": 19.36,
    "Utilities - Regulated Water": 22.73,
    "Utility (General)": 17.73,  # Forward PE
    "Utility (Water)": 22.24,  # Forward PE
    "Power": 16.47,  # Forward PE
    "Solar": 27.47,
    "Green & Renewable Energy": 22.20,  # Forward PE
}

# Scoring thresholds for sector-relative P/E scoring
# Based on percentage deviation from sector average
PE_SCORING_THRESHOLDS = {
    "excellent": {
        "threshold": -0.20,  # 20% below sector average
        "score": 100,
        "description": "P/E is 20%+ below sector average - excellent value"
    },
    "good": {
        "threshold_min": -0.20,
        "threshold_max": -0.10,  # 10-20% below sector average
        "score": 80,
        "description": "P/E is 10-20% below sector average - good value"
    },
    "average": {
        "threshold_min": -0.10,
        "threshold_max": 0.10,  # Within ±10% of sector average
        "score": 60,
        "description": "P/E is within ±10% of sector average - fair value"
    },
    "below_average": {
        "threshold_min": 0.10,
        "threshold_max": 0.20,  # 10-20% above sector average
        "score": 40,
        "description": "P/E is 10-20% above sector average - below average value"
    },
    "poor": {
        "threshold": 0.20,  # 20%+ above sector average
        "score": 20,
        "description": "P/E is 20%+ above sector average - poor value"
    }
}

# Absolute P/E limits (overrides sector-relative scoring in extreme cases)
PE_ABSOLUTE_LIMITS = {
    "negative_pe": {
        "score": 0,
        "description": "Negative P/E (company is losing money)"
    },
    "extreme_high": {
        "threshold": 100,
        "max_score": 40,
        "description": "P/E > 100 is capped at 40 points max, even if sector average is high"
    },
    "very_low": {
        "threshold": 5,
        "min_score": 40,
        "description": "P/E < 5 may indicate distress, capped at minimum 40 points"
    }
}


def get_sector_pe(sector_name):
    """
    Get average P/E ratio for a given sector.
    
    Args:
        sector_name (str): Name of the sector (e.g., "Technology", "Financials")
        
    Returns:
        float: Average P/E ratio for the sector, or None if sector not found
    """
    sector_data = SECTOR_PE_RATIOS.get(sector_name)
    if sector_data:
        return sector_data["average_pe"]
    return None


def get_industry_pe(industry_name):
    """
    Get average P/E ratio for a given industry.
    
    Args:
        industry_name (str): Name of the industry
        
    Returns:
        float: Average P/E ratio for the industry, or None if industry not found
    """
    return INDUSTRY_PE_RATIOS.get(industry_name)


def calculate_pe_score(stock_pe, reference_pe):
    """
    Calculate P/E score based on sector/industry-relative scoring.
    
    Args:
        stock_pe (float): The stock's P/E ratio
        reference_pe (float): The sector or industry average P/E
        
    Returns:
        dict: Dictionary containing score and explanation
    """
    # Handle negative P/E
    if stock_pe < 0:
        return {
            "score": 0,
            "category": "negative",
            "explanation": "Company has negative earnings (P/E < 0)"
        }
    
    # Handle very low P/E (possible distress)
    if stock_pe < PE_ABSOLUTE_LIMITS["very_low"]["threshold"]:
        return {
            "score": PE_ABSOLUTE_LIMITS["very_low"]["min_score"],
            "category": "very_low",
            "explanation": f"P/E = {stock_pe:.2f} is extremely low (< 5), may indicate distress"
        }
    
    # Calculate percentage deviation from reference
    deviation = (stock_pe - reference_pe) / reference_pe
    
    # Determine score based on deviation
    if deviation <= PE_SCORING_THRESHOLDS["excellent"]["threshold"]:
        base_score = PE_SCORING_THRESHOLDS["excellent"]["score"]
        category = "excellent"
        explanation = f"P/E = {stock_pe:.2f} is {abs(deviation)*100:.1f}% below sector average of {reference_pe:.2f}"
    
    elif PE_SCORING_THRESHOLDS["good"]["threshold_min"] < deviation <= PE_SCORING_THRESHOLDS["good"]["threshold_max"]:
        base_score = PE_SCORING_THRESHOLDS["good"]["score"]
        category = "good"
        explanation = f"P/E = {stock_pe:.2f} is {abs(deviation)*100:.1f}% below sector average of {reference_pe:.2f}"
    
    elif PE_SCORING_THRESHOLDS["average"]["threshold_min"] < deviation <= PE_SCORING_THRESHOLDS["average"]["threshold_max"]:
        base_score = PE_SCORING_THRESHOLDS["average"]["score"]
        category = "average"
        explanation = f"P/E = {stock_pe:.2f} is within ±10% of sector average of {reference_pe:.2f}"
    
    elif PE_SCORING_THRESHOLDS["below_average"]["threshold_min"] < deviation <= PE_SCORING_THRESHOLDS["below_average"]["threshold_max"]:
        base_score = PE_SCORING_THRESHOLDS["below_average"]["score"]
        category = "below_average"
        explanation = f"P/E = {stock_pe:.2f} is {deviation*100:.1f}% above sector average of {reference_pe:.2f}"
    
    else:  # deviation > 0.20
        base_score = PE_SCORING_THRESHOLDS["poor"]["score"]
        category = "poor"
        explanation = f"P/E = {stock_pe:.2f} is {deviation*100:.1f}% above sector average of {reference_pe:.2f}"
    
    # Apply absolute cap for extreme P/E values
    if stock_pe > PE_ABSOLUTE_LIMITS["extreme_high"]["threshold"]:
        base_score = min(base_score, PE_ABSOLUTE_LIMITS["extreme_high"]["max_score"])
        explanation += f" (capped due to extreme P/E > {PE_ABSOLUTE_LIMITS['extreme_high']['threshold']})"
    
    return {
        "score": base_score,
        "category": category,
        "explanation": explanation,
        "deviation_percent": deviation * 100
    }


# Example usage
if __name__ == "__main__":
    # Example 1: Apple (Technology sector)
    apple_pe = 32.5
    tech_avg_pe = get_sector_pe("Technology")
    print(f"Technology Sector Average P/E: {tech_avg_pe}")
    result = calculate_pe_score(apple_pe, tech_avg_pe)
    print(f"Apple P/E Score: {result['score']} - {result['explanation']}\n")
    
    # Example 2: Microsoft (Software industry)
    msft_pe = 36.8
    software_avg_pe = get_industry_pe("Software - Application")
    print(f"Software Industry Average P/E: {software_avg_pe}")
    result = calculate_pe_score(msft_pe, software_avg_pe)
    print(f"Microsoft P/E Score: {result['score']} - {result['explanation']}\n")
    
    # Example 3: Bank stock
    bank_pe = 12.0
    bank_avg_pe = get_sector_pe("Financials")
    print(f"Financials Sector Average P/E: {bank_avg_pe}")
    result = calculate_pe_score(bank_pe, bank_avg_pe)
    print(f"Bank P/E Score: {result['score']} - {result['explanation']}")