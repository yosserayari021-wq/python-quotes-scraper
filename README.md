# Multi-Page Quote Scraper (ETL Pipeline)

A robust web scraping tool built to extract data from a multi-page website and export it into a clean, analysis-ready CSV format.

## 🚀 Features
* **Full Pagination:** Automatically navigates through all 10 pages of the target site.
* **Data Transformation:** Uses Pandas to structure raw HTML into a clean DataFrame.
* **Unicode Support:** Implements `utf-8-sig` encoding to handle international characters and special symbols correctly.
* **Error Handling:** Built-in checks for connection status and empty data sets.

## 🛠️ Tech Stack
* **Python 3.x**
* **Requests:** For handling HTTP network requests.
* **BeautifulSoup4:** For parsing and navigating the HTML DOM.
* **Pandas:** For data structuring and CSV export.

## 📦 Installation & Usage
1. Clone the repo.
2. Create a virtual environment: `python -m venv venv`.
3. Activate it: `.\venv\Scripts\activate` (Windows).
4. Install dependencies: `pip install -r requirements.txt`.
5. Run the script: `python scraper.py`.

## 📄 Output
The script generates a file named `final_quotes.csv` containing:
- **Author:** The name of the person quoted.
- **Quote:** The full text of the quote.
- **Tags:** Metadata tags associated with the quote.
