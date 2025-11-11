import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import json
import os
from pathlib import Path

# Root directory for SVMP project
ROOT_DIR = r"C:\AsusWebStorage\ran@benhur.co\MySyncFolder\python\investingAnalysis\SVMP"
VALUED_STOCKS_DIR = os.path.join(ROOT_DIR, "Valued_Stocks")

class StockViewer:
    def __init__(self, root):
        self.root = root
        self.root.title("Stock Data Viewer - SVMP")
        self.root.geometry("1800x900")
        
        self.stocks_data = []
        self.current_folder = ""
        self.sort_reverse = {}  # Track sort direction for each column
        
        self.setup_ui()
        
    def setup_ui(self):
        # Top frame for folder selection
        top_frame = ttk.Frame(self.root, padding="10")
        top_frame.pack(fill=tk.X)
        
        ttk.Label(top_frame, text="Folder:").pack(side=tk.LEFT, padx=5)
        
        self.folder_entry = ttk.Entry(top_frame, width=80)
        self.folder_entry.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        
        # Create buttons with explicit width and padding to ensure text is visible
        # Using tk.Button instead of ttk.Button for better text visibility on Windows
        btn_browse = tk.Button(top_frame, text="Browse", command=self.browse_folder, 
                              width=12, height=1, relief=tk.RAISED, bd=2)
        btn_browse.pack(side=tk.LEFT, padx=5, pady=2)
        
        btn_load = tk.Button(top_frame, text="Load", command=self.load_data,
                           width=12, height=1, relief=tk.RAISED, bd=2)
        btn_load.pack(side=tk.LEFT, padx=5, pady=2)
        
        btn_refresh = tk.Button(top_frame, text="Refresh", command=self.refresh_data,
                              width=12, height=1, relief=tk.RAISED, bd=2)
        btn_refresh.pack(side=tk.LEFT, padx=5, pady=2)
        
        # Info frame
        info_frame = ttk.Frame(self.root, padding="5")
        info_frame.pack(fill=tk.X)
        
        self.info_label = ttk.Label(info_frame, text="No data loaded")
        self.info_label.pack(side=tk.LEFT)
        
        # Main table frame
        self.create_main_table()
        
    def create_main_table(self):
        """Create main table using canvas for horizontal scrolling with multiple tree sections"""
        # Main container
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Create canvas for horizontal scrolling
        canvas = tk.Canvas(main_frame, bg='white')
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Vertical scrollbar
        vsb = ttk.Scrollbar(main_frame, orient="vertical", command=canvas.yview)
        vsb.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Horizontal scrollbar
        hsb = ttk.Scrollbar(self.root, orient="horizontal", command=canvas.xview)
        hsb.pack(side=tk.BOTTOM, fill=tk.X, padx=10)
        
        canvas.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
        
        # Container frame inside canvas
        self.container = ttk.Frame(canvas)
        canvas_window = canvas.create_window((0, 0), window=self.container, anchor='nw')
        
        # Define categories and their columns with data access paths
        self.categories = [
            ("Basic Info", [
                ("Ticker", 70, ["basic_info", "ticker"]),
                ("Company Name", 180, ["basic_info", "company_name"]),
                ("Sector", 120, ["basic_info", "sector"]),
                ("Industry", 140, ["basic_info", "industry"]),
                ("Market Cap (B)", 110, ["basic_info", "market_cap_billions"]),
                ("Current Price", 100, ["basic_info", "current_price"])
            ]),
            ("Scores", [
                ("Overall Score", 110, ["scores", "overall_score"]),
                ("Value Score", 100, ["scores", "value_score"]),
                ("Quality Score", 110, ["scores", "quality_score"]),
                ("Growth Score", 110, ["scores", "growth_score"]),
                ("Dividend Score", 120, ["scores", "dividend_score"]),
                ("Interpretation", 150, ["scores", "interpretation"])
            ]),
            ("Valuation Ratios", [
                ("P/E", 70, ["valuation_ratios", "pe_ratio"]),
                ("Forward P/E", 100, ["valuation_ratios", "forward_pe"]),
                ("PEG", 70, ["valuation_ratios", "peg_ratio"]),
                ("P/B", 70, ["valuation_ratios", "pb_ratio"]),
                ("P/S", 70, ["valuation_ratios", "ps_ratio"]),
                ("EV/EBITDA", 100, ["valuation_ratios", "ev_to_ebitda"]),
                ("P/FCF", 80, ["valuation_ratios", "price_to_fcf"])
            ]),
            ("Profitability Metrics", [
                ("ROE %", 80, ["profitability_metrics", "roe_percent"]),
                ("ROIC %", 80, ["profitability_metrics", "roic_percent"]),
                ("ROCE %", 80, ["profitability_metrics", "roce_percent"]),
                ("Gross Margin %", 120, ["profitability_metrics", "gross_margin_percent"]),
                ("Operating Margin %", 140, ["profitability_metrics", "operating_margin_percent"]),
                ("Net Margin %", 110, ["profitability_metrics", "net_profit_margin_percent"]),
                ("FCF Margin %", 110, ["profitability_metrics", "fcf_margin_percent"])
            ]),
            ("Growth Metrics", [
                ("Revenue Growth YoY %", 160, ["growth_metrics", "revenue_growth_yoy_percent"]),
                ("Revenue 3Y CAGR %", 150, ["growth_metrics", "revenue_growth_3y_cagr_percent"]),
                ("EPS Growth YoY %", 140, ["growth_metrics", "eps_growth_yoy_percent"]),
                ("EPS Growth 3Y CAGR %", 160, ["growth_metrics", "eps_growth_3y_cagr_percent"]),
                ("FCF Growth YoY %", 140, ["growth_metrics", "fcf_growth_yoy_percent"])
            ]),
            ("Financial Health", [
                ("Debt/Equity", 100, ["financial_health", "debt_to_equity"]),
                ("Current Ratio", 100, ["financial_health", "current_ratio"]),
                ("Quick Ratio", 100, ["financial_health", "quick_ratio"]),
                ("Interest Coverage", 130, ["financial_health", "interest_coverage"]),
                ("Cash/Debt", 100, ["financial_health", "cash_to_debt_ratio"])
            ]),
            ("Cash Flow", [
                ("FCF (B)", 80, ["cash_flow", "free_cash_flow_billions"]),
                ("FCF Yield %", 100, ["cash_flow", "fcf_yield_percent"]),
                ("Operating CF (B)", 130, ["cash_flow", "operating_cash_flow_billions"]),
                ("CapEx (B)", 90, ["cash_flow", "capital_expenditures_billions"])
            ]),
            ("Dividend Info", [
                ("Div Yield %", 100, ["dividend_info", "dividend_yield_percent"]),
                ("Payout Ratio %", 120, ["dividend_info", "payout_ratio_percent"]),
                ("Div Growth %", 110, ["dividend_info", "dividend_growth_rate_percent"]),
                ("Annual Div/Share", 130, ["dividend_info", "annual_dividend_per_share"])
            ]),
            ("Notes", [
                ("Notes", 250, ["notes"])
            ])
        ]
        
        # Create frames for each category
        self.category_frames = []
        self.category_trees = []
        
        for cat_idx, (category_name, columns) in enumerate(self.categories):
            # Create frame for this category
            cat_frame = ttk.Frame(self.container)
            cat_frame.grid(row=0, column=len(self.category_frames), sticky='ns', padx=(0, 2))
            
            # Category header
            header = tk.Label(cat_frame, text=category_name, 
                            font=('Arial', 10, 'bold'),
                            bg='#D3D3D3', fg='#000000',
                            relief='raised', borderwidth=1, height=2)
            header.pack(fill=tk.X)
            
            # Create treeview for this category
            col_names = [col[0] for col in columns]
            tree = ttk.Treeview(cat_frame, columns=col_names, show='headings', height=20)
            
            # Configure columns and bind sorting
            for col_name, col_width, data_path in columns:
                tree.heading(col_name, text=col_name, 
                           command=lambda c=cat_idx, n=col_name, p=data_path: self.sort_by_column(c, n, p))
                tree.column(col_name, width=col_width, anchor='center', minwidth=col_width)
            
            tree.pack(fill=tk.BOTH, expand=True)
            
            self.category_frames.append(cat_frame)
            self.category_trees.append(tree)
            
            # Bind mouse wheel to all trees for synchronized scrolling
            tree.bind('<MouseWheel>', self.on_mousewheel)
            tree.bind('<Button-4>', self.on_mousewheel)
            tree.bind('<Button-5>', self.on_mousewheel)
        
        # Update canvas scroll region
        def update_scroll_region(event=None):
            canvas.configure(scrollregion=canvas.bbox("all"))
        
        self.container.bind('<Configure>', update_scroll_region)
        
        # Store canvas reference
        self.canvas = canvas
    
    def sort_by_column(self, category_idx, col_name, data_path):
        """Sort all tables by the specified column, maintaining synchronization"""
        if not self.stocks_data:
            return
        
        # Create a unique key for this column
        sort_key = f"{category_idx}_{col_name}"
        
        # Toggle sort direction
        reverse = not self.sort_reverse.get(sort_key, False)
        self.sort_reverse[sort_key] = reverse
        
        # Reset other columns' sort direction
        for key in list(self.sort_reverse.keys()):
            if key != sort_key:
                self.sort_reverse[key] = False
        
        # Sort stocks_data based on the data path
        try:
            def get_sort_value(stock):
                # Navigate through the data path
                value = stock
                for key in data_path:
                    value = value.get(key, {}) if isinstance(value, dict) else value
                
                # Handle None values and convert to appropriate type
                if value is None or value == "":
                    return float('-inf') if not reverse else float('inf')
                
                # Try to convert to float for numeric sorting
                try:
                    return float(value)
                except (ValueError, TypeError):
                    return str(value).lower()
            
            self.stocks_data.sort(key=get_sort_value, reverse=reverse)
            
            # Repopulate all tables with sorted data
            self.populate_table()
            
            # Update info label to show current sort
            direction = "â†“" if reverse else "â†‘"
            self.info_label.config(
                text=f"Loaded {len(self.stocks_data)} stocks from {self.current_folder} | Sorted by: {col_name} {direction}"
            )
            
        except Exception as e:
            messagebox.showerror("Sort Error", f"Failed to sort by {col_name}: {str(e)}")
        
    def on_mousewheel(self, event):
        """Synchronize vertical scrolling across all trees"""
        # Get the scroll amount
        if event.num == 5 or event.delta < 0:
            delta = 1
        else:
            delta = -1
        
        # Scroll all trees
        for tree in self.category_trees:
            tree.yview_scroll(delta, "units")
    
    def get_score_interpretation(self, overall_score):
        """Generate textual interpretation based on overall score"""
        try:
            score = float(overall_score)
            if score >= 80:
                return "Excellent"
            elif score >= 70:
                return "Very Good"
            elif score >= 60:
                return "Good"
            elif score >= 50:
                return "Fair"
            elif score >= 40:
                return "Below Average"
            elif score >= 30:
                return "Poor"
            else:
                return "Very Poor"
        except (ValueError, TypeError):
            return "N/A"
        
    def browse_folder(self):
        """Open folder browser dialog"""
        folder = filedialog.askdirectory(
            title="Select Folder with Stock JSON Files",
            initialdir=self.current_folder or VALUED_STOCKS_DIR
        )
        if folder:
            self.folder_entry.delete(0, tk.END)
            self.folder_entry.insert(0, folder)
            
    def load_data(self):
        """Load JSON files from selected folder"""
        folder = self.folder_entry.get()
        
        if not folder or not os.path.exists(folder):
            messagebox.showerror("Error", "Please select a valid folder")
            return
            
        self.current_folder = folder
        self.stocks_data = []
        
        # Find all JSON files
        json_files = list(Path(folder).glob("*.json"))
        
        if not json_files:
            messagebox.showwarning("Warning", "No JSON files found in the selected folder")
            return
            
        # Load each JSON file
        for json_file in json_files:
            try:
                with open(json_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.stocks_data.append(data)
            except Exception as e:
                print(f"Error loading {json_file}: {e}")
                
        if self.stocks_data:
            self.populate_table()
            self.info_label.config(text=f"Loaded {len(self.stocks_data)} stocks from {folder}")
        else:
            messagebox.showerror("Error", "Failed to load any stock data")
            
    def refresh_data(self):
        """Refresh data from current folder"""
        if self.current_folder:
            self.load_data()
        else:
            messagebox.showinfo("Info", "Please load a folder first")
            
    def populate_table(self):
        """Populate all category tables with data"""
        # Clear all trees
        for tree in self.category_trees:
            for item in tree.get_children():
                tree.delete(item)
        
        # Add data for each stock
        for stock in self.stocks_data:
            self.add_stock_row(stock)
    
    def add_stock_row(self, stock):
        """Add a row for a stock across all category trees"""
        basic = stock.get("basic_info", {})
        valuation = stock.get("valuation_ratios", {})
        profitability = stock.get("profitability_metrics", {})
        growth = stock.get("growth_metrics", {})
        health = stock.get("financial_health", {})
        cashflow = stock.get("cash_flow", {})
        dividend = stock.get("dividend_info", {})
        scores = stock.get("scores", {})
        notes = stock.get("notes", "")
        
        # Data for each category
        category_data = [
            # Basic Info
            [
                basic.get("ticker", ""),
                basic.get("company_name", ""),
                basic.get("sector", ""),
                basic.get("industry", ""),
                f"{basic.get('market_cap_billions', 0):.2f}",
                f"{basic.get('current_price', 0):.2f}"
            ],
            # Scores
            [
                f"{scores.get('overall_score', 0)}",
                f"{scores.get('value_score', 0)}",
                f"{scores.get('quality_score', 0)}",
                f"{scores.get('growth_score', 0)}",
                f"{scores.get('dividend_score', 0)}",
                self.get_score_interpretation(scores.get('overall_score', 0))
            ],
            # Valuation Ratios
            [
                f"{valuation.get('pe_ratio', 0):.2f}",
                f"{valuation.get('forward_pe', 0):.2f}",
                f"{valuation.get('peg_ratio', 0):.2f}",
                f"{valuation.get('pb_ratio', 0):.2f}",
                f"{valuation.get('ps_ratio', 0):.2f}",
                f"{valuation.get('ev_to_ebitda', 0):.2f}",
                f"{valuation.get('price_to_fcf', 0):.2f}"
            ],
            # Profitability Metrics
            [
                f"{profitability.get('roe_percent', 0):.2f}",
                f"{profitability.get('roic_percent', 0):.2f}",
                f"{profitability.get('roce_percent', 0):.2f}",
                f"{profitability.get('gross_margin_percent', 0):.2f}",
                f"{profitability.get('operating_margin_percent', 0):.2f}",
                f"{profitability.get('net_profit_margin_percent', 0):.2f}",
                f"{profitability.get('fcf_margin_percent', 0):.2f}"
            ],
            # Growth Metrics
            [
                f"{growth.get('revenue_growth_yoy_percent', 0):.2f}",
                f"{growth.get('revenue_growth_3y_cagr_percent', 0):.2f}",
                f"{growth.get('eps_growth_yoy_percent', 0):.2f}",
                f"{growth.get('eps_growth_3y_cagr_percent', 0):.2f}",
                f"{growth.get('fcf_growth_yoy_percent', 0):.2f}"
            ],
            # Financial Health
            [
                f"{health.get('debt_to_equity', 0):.2f}",
                f"{health.get('current_ratio', 0):.2f}",
                f"{health.get('quick_ratio', 0):.2f}",
                f"{health.get('interest_coverage', 0):.2f}",
                f"{health.get('cash_to_debt_ratio', 0):.2f}"
            ],
            # Cash Flow
            [
                f"{cashflow.get('free_cash_flow_billions', 0):.2f}",
                f"{cashflow.get('fcf_yield_percent', 0):.2f}",
                f"{cashflow.get('operating_cash_flow_billions', 0):.2f}",
                f"{cashflow.get('capital_expenditures_billions', 0):.2f}"
            ],
            # Dividend Info
            [
                f"{dividend.get('dividend_yield_percent', 0):.2f}",
                f"{dividend.get('payout_ratio_percent', 0):.2f}",
                f"{dividend.get('dividend_growth_rate_percent', 0):.2f}",
                f"{dividend.get('annual_dividend_per_share', 0):.2f}"
            ],
            # Notes
            [notes]
        ]
        
        # Insert row into each category tree
        for i, tree in enumerate(self.category_trees):
            tree.insert("", "end", values=category_data[i])


if __name__ == "__main__":
    root = tk.Tk()
    app = StockViewer(root)
    
    # Set default folder using ROOT_DIR
    if os.path.exists(VALUED_STOCKS_DIR):
        app.folder_entry.insert(0, VALUED_STOCKS_DIR)
    
    root.mainloop()

