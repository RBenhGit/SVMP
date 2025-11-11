# Stock Value Metrics Predictor (SVMP)

מערכת להערכת מניות על בסיס נתונים פיננסיים.

## קבצים בפרויקט

1. **stock_evaluator_guide.md** - מדריך מלא לבניית מעריך מניות
   - הסבר מפורט על כל הפרמטרים הפיננסיים
   - נוסחאות חישוב מדויקות
   - מתודולוגיית ציונים
   - טיפים ודוגמאות

2. **stock_evaluator_template.json** - תבנית JSON לאחסון נתונים
   - מבנה מלא של נתונים למניה
   - דוגמאות עם AAPL ו-MSFT
   - מתודולוגיית הציון המוגדרת

3. **stock_fetcher.py** - תוכנה לשליפת נתונים
   - מושכת נתונים מ-Yahoo Finance API
   - מבצעת חישובים פיננסיים
   - שומרת לקובץ JSON

## התקנה

```bash
pip install yfinance
```

## שימוש

```bash
python stock_fetcher.py
```

הזן סימול מניה (למשל: AAPL, MSFT, GOOGL)

## מבנה הנתונים

### פרמטרים מרכזיים:
- **Valuation Ratios**: P/E, PEG, P/B, P/S, EV/EBITDA
- **Profitability**: ROE, ROIC, ROCE, Margins
- **Growth**: Revenue Growth, EPS Growth, FCF Growth
- **Financial Health**: Debt/Equity, Current Ratio, Interest Coverage
- **Cash Flow**: FCF, FCF Yield
- **Dividends**: Yield, Payout Ratio, Growth

## הערות
- כל הנתונים באחוזים מיוצגים כמספרים (15.5 = 15.5%)
- הנתונים נשלפים מהדוחות הפיננסיים האחרונים הזמינים
- Yahoo Finance API בחינם אך עשוי להיות מוגבל

## פיתוחים עתידיים
- חישוב ציונים אוטומטי
- ניתוח השוואתי בין מניות
- דוחות ויזואליים
