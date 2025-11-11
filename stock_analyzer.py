"""
SVMP Stock Analyzer - Integrated Application
Combines stock data fetching and viewing functionality
"""

import tkinter as tk
from tkinter import ttk, messagebox
import subprocess
import sys
import os
from pathlib import Path

# Define root directory
ROOT_DIR = r"C:\AsusWebStorage\ran@benhur.co\MySyncFolder\python\investingAnalysis\SVMP"
VALUED_STOCKS_DIR = os.path.join(ROOT_DIR, "Valued_Stocks")


class StockAnalyzerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("SVMP - Stock Valuation & Analysis System")
        self.root.geometry("700x650")
        self.root.resizable(False, False)
        
        # Set the working directory
        os.chdir(ROOT_DIR)
        
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the main user interface"""
        # Title frame
        title_frame = ttk.Frame(self.root, padding="20")
        title_frame.pack(fill=tk.X)
        
        title_label = tk.Label(
            title_frame,
            text="SVMP Stock Analyzer",
            font=('Arial', 24, 'bold'),
            fg='#2c3e50'
        )
        title_label.pack()
        
        subtitle_label = tk.Label(
            title_frame,
            text="Stock Valuation Methodology Project",
            font=('Arial', 12),
            fg='#7f8c8d'
        )
        subtitle_label.pack()
        
        # Separator
        ttk.Separator(self.root, orient='horizontal').pack(fill=tk.X, padx=20, pady=10)
        
        # Info frame
        info_frame = ttk.Frame(self.root, padding="20")
        info_frame.pack(fill=tk.BOTH, expand=True)
        
        info_text = (
            "Welcome to the SVMP Stock Analyzer!\n\n"
            "This application helps you analyze stocks using a comprehensive\n"
            "scoring system based on:\n"
            "  • Value Metrics (25%): P/E, PEG, P/B, P/S, EV/EBITDA, P/FCF\n"
            "  • Quality Metrics (35%): ROE, ROIC, ROCE, Margins\n"
            "  • Growth Metrics (30%): Revenue & EPS Growth\n"
            "  • Dividend Metrics (10%): Yield, Payout, Growth\n\n"
            "Select an option below to get started:"
        )
        
        info_label = tk.Label(
            info_frame,
            text=info_text,
            font=('Arial', 11),
            justify=tk.LEFT,
            fg='#34495e'
        )
        info_label.pack(anchor='w')
        
        # Buttons frame
        button_frame = ttk.Frame(self.root, padding="20")
        button_frame.pack(fill=tk.BOTH, expand=True)
        
        # Create buttons with icons and descriptions
        btn_style = {'width': 40, 'padding': 10}
        
        # Fetch Stock Data button
        fetch_btn = ttk.Button(
            button_frame,
            text="📊  Fetch New Stock Data",
            command=self.fetch_stock_data,
            **btn_style
        )
        fetch_btn.pack(pady=5)
        
        fetch_desc = tk.Label(
            button_frame,
            text="Download and analyze data for a specific stock ticker",
            font=('Arial', 9),
            fg='#7f8c8d'
        )
        fetch_desc.pack(pady=(0, 15))
        
        # View Stock Data button
        view_btn = ttk.Button(
            button_frame,
            text="📈  View Analyzed Stocks",
            command=self.view_stock_data,
            **btn_style
        )
        view_btn.pack(pady=5)
        
        view_desc = tk.Label(
            button_frame,
            text="View and compare all previously analyzed stocks",
            font=('Arial', 9),
            fg='#7f8c8d'
        )
        view_desc.pack(pady=(0, 15))
        
        # Scoring Methodology Guide button
        guide_btn = ttk.Button(
            button_frame,
            text="📚  Scoring Methodology Guide",
            command=self.open_methodology_guide,
            **btn_style
        )
        guide_btn.pack(pady=5)
        
        guide_desc = tk.Label(
            button_frame,
            text="Learn about the comprehensive scoring system and metrics",
            font=('Arial', 9),
            fg='#7f8c8d'
        )
        guide_desc.pack(pady=(0, 15))
        
        # Fetch and View button
        both_btn = ttk.Button(
            button_frame,
            text="🚀  Fetch & View Stock",
            command=self.fetch_and_view,
            **btn_style
        )
        both_btn.pack(pady=5)
        
        both_desc = tk.Label(
            button_frame,
            text="Fetch data for a new stock and open the viewer",
            font=('Arial', 9),
            fg='#7f8c8d'
        )
        both_desc.pack(pady=(0, 15))
        
        # Separator
        ttk.Separator(self.root, orient='horizontal').pack(fill=tk.X, padx=20, pady=10)
        
        # Bottom frame with info
        bottom_frame = ttk.Frame(self.root, padding="10")
        bottom_frame.pack(fill=tk.X)
        
        # Storage location info
        storage_info = tk.Label(
            bottom_frame,
            text=f"📁 Data Location: {VALUED_STOCKS_DIR}",
            font=('Arial', 9),
            fg='#95a5a6'
        )
        storage_info.pack()
        
        # Check how many stocks are already analyzed
        try:
            json_files = list(Path(VALUED_STOCKS_DIR).glob("*.json"))
            count = len(json_files)
            count_text = f"Currently {count} stock(s) analyzed"
        except:
            count_text = "No stocks analyzed yet"
        
        count_label = tk.Label(
            bottom_frame,
            text=count_text,
            font=('Arial', 9),
            fg='#95a5a6'
        )
        count_label.pack()
        
        # Exit button
        exit_btn = ttk.Button(
            bottom_frame,
            text="Exit",
            command=self.root.quit,
            width=15
        )
        exit_btn.pack(pady=10)
        
    def fetch_stock_data(self):
        """Launch the stock fetcher in a new window"""
        # Create a new window for ticker input
        fetch_window = tk.Toplevel(self.root)
        fetch_window.title("Fetch Stock Data")
        fetch_window.geometry("550x300")
        fetch_window.resizable(False, False)
        
        # Center the window
        fetch_window.transient(self.root)
        fetch_window.grab_set()
        
        # Title
        title = tk.Label(
            fetch_window,
            text="Fetch New Stock Data",
            font=('Arial', 16, 'bold'),
            fg='#2c3e50'
        )
        title.pack(pady=20)
        
        # Instructions
        instructions = tk.Label(
            fetch_window,
            text="Enter the stock ticker symbol (e.g., AAPL, MSFT, GOOGL):",
            font=('Arial', 11)
        )
        instructions.pack(pady=10)
        
        # Ticker entry
        ticker_frame = ttk.Frame(fetch_window)
        ticker_frame.pack(pady=10)
        
        ticker_entry = ttk.Entry(ticker_frame, width=20, font=('Arial', 14))
        ticker_entry.pack(side=tk.LEFT, padx=5)
        ticker_entry.focus()
        
        # Status label
        status_label = tk.Label(
            fetch_window,
            text="",
            font=('Arial', 10),
            fg='#27ae60'
        )
        status_label.pack(pady=10)
        
        def on_fetch():
            ticker = ticker_entry.get().strip().upper()
            
            if not ticker:
                messagebox.showwarning("Warning", "Please enter a ticker symbol")
                return
            
            status_label.config(text=f"Fetching data for {ticker}...", fg='#f39c12')
            fetch_window.update()
            
            try:
                # Run the fetcher script
                fetcher_script = os.path.join(ROOT_DIR, "stock_fetcher.py")
                result = subprocess.run(
                    [sys.executable, fetcher_script],
                    input=ticker + "\n",
                    capture_output=True,
                    text=True,
                    cwd=ROOT_DIR
                )
                
                if result.returncode == 0:
                    status_label.config(
                        text=f"✓ Successfully fetched and analyzed {ticker}!",
                        fg='#27ae60'
                    )
                    
                    # Show option to view
                    view_btn = ttk.Button(
                        fetch_window,
                        text="Open Viewer",
                        command=lambda: [fetch_window.destroy(), self.view_stock_data()]
                    )
                    view_btn.pack(pady=10)
                    
                else:
                    error_msg = result.stderr if result.stderr else "Unknown error occurred"
                    status_label.config(
                        text=f"✗ Error fetching data",
                        fg='#e74c3c'
                    )
                    messagebox.showerror(
                        "Error",
                        f"Failed to fetch data for {ticker}\n\n{error_msg[:200]}"
                    )
                    
            except Exception as e:
                status_label.config(text="✗ Error occurred", fg='#e74c3c')
                messagebox.showerror("Error", f"An error occurred:\n{str(e)}")
        
        # Buttons
        button_frame = ttk.Frame(fetch_window)
        button_frame.pack(pady=20)
        
        fetch_btn = tk.Button(
            button_frame,
            text="FETCH DATA",
            command=on_fetch,
            width=20,
            height=2,
            bg='#3498db',
            fg='white',
            font=('Arial', 11, 'bold'),
            relief=tk.RAISED,
            bd=3,
            cursor='hand2',
            activebackground='#2980b9',
            activeforeground='white'
        )
        fetch_btn.pack(side=tk.LEFT, padx=10)
        
        cancel_btn = tk.Button(
            button_frame,
            text="CANCEL",
            command=fetch_window.destroy,
            width=20,
            height=2,
            bg='#95a5a6',
            fg='white',
            font=('Arial', 11, 'bold'),
            relief=tk.RAISED,
            bd=3,
            cursor='hand2',
            activebackground='#7f8c8d',
            activeforeground='white'
        )
        cancel_btn.pack(side=tk.LEFT, padx=10)
        
        # Bind Enter key to fetch
        ticker_entry.bind('<Return>', lambda e: on_fetch())
        
    def view_stock_data(self):
        """Launch the stock viewer"""
        try:
            viewer_script = os.path.join(ROOT_DIR, "stock_viewer.py")
            subprocess.Popen([sys.executable, viewer_script], cwd=ROOT_DIR)
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to launch viewer:\n{str(e)}")
            
    def open_methodology_guide(self):
        """Open the Scoring Methodology Guide in a window display"""
        try:
            methodology_file = os.path.join(ROOT_DIR, "SCORING_METHODOLOGY.md")
            
            if not os.path.exists(methodology_file):
                messagebox.showerror(
                    "Error",
                    "Scoring Methodology file not found.\n\n"
                    f"Expected location: {methodology_file}"
                )
                return
            
            # Read the markdown file
            with open(methodology_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Create a new window
            guide_window = tk.Toplevel(self.root)
            guide_window.title("SVMP - Scoring Methodology Guide")
            guide_window.geometry("1000x700")
            
            # Create a frame for the title
            title_frame = ttk.Frame(guide_window, padding="10")
            title_frame.pack(fill=tk.X)
            
            title_label = tk.Label(
                title_frame,
                text="📚 SVMP Scoring Methodology Guide",
                font=('Arial', 16, 'bold'),
                fg='#2c3e50'
            )
            title_label.pack()
            
            # Create a frame for the text widget and scrollbar
            text_frame = ttk.Frame(guide_window)
            text_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
            
            # Add scrollbar
            scrollbar = ttk.Scrollbar(text_frame)
            scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
            
            # Create text widget
            text_widget = tk.Text(
                text_frame,
                wrap=tk.WORD,
                font=('Consolas', 10),
                yscrollcommand=scrollbar.set,
                padx=15,
                pady=15,
                bg='#f8f9fa',
                fg='#2c3e50',
                relief=tk.FLAT
            )
            text_widget.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
            
            # Configure scrollbar
            scrollbar.config(command=text_widget.yview)
            
            # Insert content
            text_widget.insert('1.0', content)
            
            # Apply some basic formatting for markdown-like appearance
            self._apply_markdown_styling(text_widget, content)
            
            # Make text read-only
            text_widget.config(state=tk.DISABLED)
            
            # Add close button
            button_frame = ttk.Frame(guide_window, padding="10")
            button_frame.pack(fill=tk.X)
            
            close_btn = ttk.Button(
                button_frame,
                text="Close",
                command=guide_window.destroy,
                width=15
            )
            close_btn.pack()
            
            # Center the window
            guide_window.update_idletasks()
            width = guide_window.winfo_width()
            height = guide_window.winfo_height()
            x = (guide_window.winfo_screenwidth() // 2) - (width // 2)
            y = (guide_window.winfo_screenheight() // 2) - (height // 2)
            guide_window.geometry(f'{width}x{height}+{x}+{y}')
                
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open methodology guide:\n{str(e)}")
    
    def _apply_markdown_styling(self, text_widget, content):
        """Apply basic styling to make markdown content more readable"""
        # Define tags for different styles
        text_widget.tag_configure('h1', font=('Arial', 16, 'bold'), foreground='#1a5490', spacing3=10)
        text_widget.tag_configure('h2', font=('Arial', 14, 'bold'), foreground='#2c5aa0', spacing3=8)
        text_widget.tag_configure('h3', font=('Arial', 12, 'bold'), foreground='#34495e', spacing3=6)
        text_widget.tag_configure('bold', font=('Consolas', 10, 'bold'))
        text_widget.tag_configure('code', font=('Consolas', 9), background='#e8e8e8', foreground='#c7254e')
        text_widget.tag_configure('table_header', font=('Consolas', 10, 'bold'), background='#d6e4f5')
        
        lines = content.split('\n')
        current_line = 1
        
        for line in lines:
            line_start = f"{current_line}.0"
            line_end = f"{current_line}.end"
            
            # H1 headers (# )
            if line.startswith('# ') and not line.startswith('## '):
                text_widget.tag_add('h1', line_start, line_end)
            # H2 headers (## )
            elif line.startswith('## ') and not line.startswith('### '):
                text_widget.tag_add('h2', line_start, line_end)
            # H3 headers (### )
            elif line.startswith('### '):
                text_widget.tag_add('h3', line_start, line_end)
            # Table headers (lines with | and containing ---|---)
            elif '|' in line and line.strip().startswith('|'):
                text_widget.tag_add('table_header', line_start, line_end)
            
            # Bold text (**text**)
            start_idx = 0
            while True:
                start_pos = line.find('**', start_idx)
                if start_pos == -1:
                    break
                end_pos = line.find('**', start_pos + 2)
                if end_pos == -1:
                    break
                
                tag_start = f"{current_line}.{start_pos}"
                tag_end = f"{current_line}.{end_pos + 2}"
                text_widget.tag_add('bold', tag_start, tag_end)
                start_idx = end_pos + 2
            
            # Inline code (`code`)
            start_idx = 0
            while True:
                start_pos = line.find('`', start_idx)
                if start_pos == -1:
                    break
                end_pos = line.find('`', start_pos + 1)
                if end_pos == -1:
                    break
                
                tag_start = f"{current_line}.{start_pos}"
                tag_end = f"{current_line}.{end_pos + 1}"
                text_widget.tag_add('code', tag_start, tag_end)
                start_idx = end_pos + 1
            
            current_line += 1
            
    def fetch_and_view(self):
        """Fetch data and then open viewer"""
        # Create a new window for ticker input
        fetch_window = tk.Toplevel(self.root)
        fetch_window.title("Fetch & View Stock Data")
        fetch_window.geometry("550x300")
        fetch_window.resizable(False, False)
        
        # Center the window
        fetch_window.transient(self.root)
        fetch_window.grab_set()
        
        # Title
        title = tk.Label(
            fetch_window,
            text="Fetch & View Stock Data",
            font=('Arial', 16, 'bold'),
            fg='#2c3e50'
        )
        title.pack(pady=20)
        
        # Instructions
        instructions = tk.Label(
            fetch_window,
            text="Enter the stock ticker symbol to fetch and view:",
            font=('Arial', 11)
        )
        instructions.pack(pady=10)
        
        # Ticker entry
        ticker_frame = ttk.Frame(fetch_window)
        ticker_frame.pack(pady=10)
        
        ticker_entry = ttk.Entry(ticker_frame, width=20, font=('Arial', 14))
        ticker_entry.pack(side=tk.LEFT, padx=5)
        ticker_entry.focus()
        
        # Status label
        status_label = tk.Label(
            fetch_window,
            text="",
            font=('Arial', 10),
            fg='#27ae60'
        )
        status_label.pack(pady=10)
        
        def on_fetch_and_view():
            ticker = ticker_entry.get().strip().upper()
            
            if not ticker:
                messagebox.showwarning("Warning", "Please enter a ticker symbol")
                return
            
            status_label.config(text=f"Fetching data for {ticker}...", fg='#f39c12')
            fetch_window.update()
            
            try:
                # Run the fetcher script
                fetcher_script = os.path.join(ROOT_DIR, "stock_fetcher.py")
                result = subprocess.run(
                    [sys.executable, fetcher_script],
                    input=ticker + "\n",
                    capture_output=True,
                    text=True,
                    cwd=ROOT_DIR
                )
                
                if result.returncode == 0:
                    status_label.config(
                        text=f"✓ Successfully fetched {ticker}! Opening viewer...",
                        fg='#27ae60'
                    )
                    fetch_window.update()
                    
                    # Close the fetch window
                    fetch_window.destroy()
                    
                    # Open the viewer
                    self.view_stock_data()
                    
                else:
                    error_msg = result.stderr if result.stderr else "Unknown error occurred"
                    status_label.config(
                        text=f"✗ Error fetching data",
                        fg='#e74c3c'
                    )
                    messagebox.showerror(
                        "Error",
                        f"Failed to fetch data for {ticker}\n\n{error_msg[:200]}"
                    )
                    
            except Exception as e:
                status_label.config(text="✗ Error occurred", fg='#e74c3c')
                messagebox.showerror("Error", f"An error occurred:\n{str(e)}")
        
        # Buttons
        button_frame = ttk.Frame(fetch_window)
        button_frame.pack(pady=20)
        
        fetch_btn = tk.Button(
            button_frame,
            text="FETCH & VIEW",
            command=on_fetch_and_view,
            width=20,
            height=2,
            bg='#3498db',
            fg='white',
            font=('Arial', 11, 'bold'),
            relief=tk.RAISED,
            bd=3,
            cursor='hand2',
            activebackground='#2980b9',
            activeforeground='white'
        )
        fetch_btn.pack(side=tk.LEFT, padx=10)
        
        cancel_btn = tk.Button(
            button_frame,
            text="CANCEL",
            command=fetch_window.destroy,
            width=20,
            height=2,
            bg='#95a5a6',
            fg='white',
            font=('Arial', 11, 'bold'),
            relief=tk.RAISED,
            bd=3,
            cursor='hand2',
            activebackground='#7f8c8d',
            activeforeground='white'
        )
        cancel_btn.pack(side=tk.LEFT, padx=10)
        
        # Bind Enter key to fetch
        ticker_entry.bind('<Return>', lambda e: on_fetch_and_view())


def main():
    """Main entry point for the application"""
    # Ensure the Valued_Stocks directory exists
    os.makedirs(VALUED_STOCKS_DIR, exist_ok=True)
    
    # Create and run the application
    root = tk.Tk()
    app = StockAnalyzerApp(root)
    
    # Center the window on screen
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f'{width}x{height}+{x}+{y}')
    
    root.mainloop()


if __name__ == "__main__":
    main()
