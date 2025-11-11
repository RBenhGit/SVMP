"""
SVMP Scoring Modules
Comprehensive stock valuation scoring system

Components:
- VALUE Score (25%): P/E, PEG, P/B, P/S, EV/EBITDA, Price/FCF
- QUALITY Score (35%): ROE, ROIC, ROCE, Margins (Gross, Operating, Net, FCF)
- GROWTH Score (30%): Revenue, EPS, FCF growth metrics
- DIVIDEND Score (10%): Yield, Payout Ratio, Growth, Consistency
"""

__version__ = "1.0.0"
__all__ = [
    'pe_sector_lookup',
    'peg_hybrid_scoring',
    'pb_sector_scoring',
    'ps_sector_scoring',
    'ev_ebitda_scoring',
    'price_fcf_scoring',
    'quality_metrics_scoring',
    'growth_metrics_scoring',
    'dividend_scoring'
]
